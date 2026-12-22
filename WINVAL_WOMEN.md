# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-21. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 21 Monday, 2176 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.25      480  |   +6.11    4 |   +4.13    5 |  +49.17    3 |  LSU
   2  Jada Williams             =  +9.91      472  |   +5.42   10 |   +4.49    2 |  +48.96    4 |  LSU
   3  JuJu Watkins              =  +9.17      473  |   +4.43   33 |   +4.73    1 |  +30.31  114 |  Southern California
   4  Olivia Olson              =  +8.94      378  |   +5.18   14 |   +3.76   14 |  +43.92   13 |  Michigan
   5  Aubrey Galvan             =  +8.86      447  |   +6.11    5 |   +2.75   85 |  +37.18   39 |  Vanderbilt
   6  Tessa Johnson             =  +8.82      443  |   +6.35    1 |   +2.47  125 |  +32.32   87 |  South Carolina
   7  Ajsa Sivka                =  +8.81      348  |   +5.13   15 |   +3.68   17 |  +42.27   22 |  Kentucky
   8  Syla Swords               =  +8.65      387  |   +5.03   17 |   +3.61   20 |  +42.81   18 |  Michigan
   9  Saniyah Hall              =  +8.41      415  |   +4.53   28 |   +3.89   11 |  +32.06   90 |  Southern California
  10  Jayda Clark               =  +8.39      407  |   +5.03   16 |   +3.36   30 |  +38.39   34 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +8.31      370  |   +4.29   40 |   +4.02    8 |  +51.67    1 |  LSU
  12  Breya Cunningham          =  +8.30      356  |   +6.20    3 |   +2.10  214 |  +41.54   24 |  Texas
  13  Te'Yala Delfosse          =  +8.20      369  |   +4.83   20 |   +3.36   29 |  +42.57   20 |  Michigan
  14  Zamareya Jones            =  +8.19      418  |   +5.21   13 |   +2.98   56 |  +34.77   61 |  Louisville
  15  Jenica Lewis              =  +7.97      405  |   +5.71    9 |   +2.26  159 |  +24.76  216 |  Notre Dame
  16  Joyce Edwards             =  +7.89      386  |   +5.88    8 |   +2.01  250 |  +33.13   78 |  South Carolina
  17  Tajianna Roberts          =  +7.77      456  |   +4.89   19 |   +2.89   68 |  +32.64   85 |  Louisville
  18  Yuting Deng               =  +7.76      375  |   +6.22    2 |   +1.55  402 |  +28.75  142 |  Oklahoma St.
  19  Madison Booker            =  +7.63      461  |   +4.94   18 |   +2.69   94 |  +34.64   65 |  Texas
  20  Mikayla Blakes            =  +7.57      465  |   +4.33   37 |   +3.24   36 |  +34.20   69 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Sarah Strong              =  +7.53      454  |   +4.07   46 |   +3.46   26 |  +15.16  497 |  UConn
  22  Dallas Loughridge         =  +7.50      305  |   +5.33   11 |   +2.18  185 |  +44.12   10 |  Michigan
  23  Agot Makeer               =  +7.50      386  |   +5.92    6 |   +1.58  392 |  +30.14  117 |  South Carolina
  24  Kendall Dudley            =  +7.46      330  |   +4.57   27 |   +2.90   67 |  +43.00   17 |  Michigan
  25  Jerzy Robinson            =  +7.22      307  |   +4.26   41 |   +2.96   58 |  +34.56   67 |  South Carolina
  26  Gabby Minus               =  +7.17      345  |   +4.23   42 |   +2.94   64 |  +34.95   60 |  Tennessee
  27  Chloe Kitts               =  +7.16      325  |   +3.79   59 |   +3.37   28 |  +32.83   81 |  South Carolina
  28  Bryanna Preston           =  +7.08      356  |   +4.76   23 |   +2.32  147 |  +35.49   53 |  Texas
  29  Donovyn Hunter            =  +7.03      402  |   +3.56   81 |   +3.47   25 |  +21.29  301 |  UCLA
  30  Clara Strack              =  +7.01      310  |   +3.46   92 |   +3.55   23 |  +41.85   23 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Berry Wallace             =  +6.96      296  |   +5.88    7 |   +1.07  663 |  +40.66   26 |  Illinois
  32  Imari Berry               =  +6.96      380  |   +4.59   26 |   +2.37  140 |  +36.13   46 |  Louisville
  33  Avery Howell              =  +6.93      358  |   +4.74   24 |   +2.20  177 |  +33.54   73 |  Washington
  34  Jaloni Cambridge          =  +6.92      431  |   +5.28   12 |   +1.64  368 |  +26.17  197 |  Ohio St.
  35  Jadyn Wooten              =  +6.92      429  |   +4.51   29 |   +2.41  133 |  +32.76   82 |  TCU
  36  Hannah Hidalgo            =  +6.89      490  |   +4.83   22 |   +2.06  227 |  +22.09  282 |  Notre Dame
  37  Jovana Popovic            =  +6.83      462  |   +3.62   77 |   +3.22   39 |  +13.34  573 |  UConn
  38  Kennedy Smith             =  +6.79      433  |   +3.74   66 |   +3.05   50 |  +28.07  152 |  Southern California
  39  Elif Istanbulluoglu       =  +6.70      327  |   +2.89  152 |   +3.81   12 |  +35.93   48 |  Louisville
  40  Grace Grocholski          =  +6.70      403  |   +3.72   67 |   +2.98   57 |  +29.76  125 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Laci Steele               =  +6.70      279  |   +2.35  264 |   +4.34    3 |  +33.02   80 |  Wisconsin
  42  MiLaysia Fulwiley         =  +6.69      343  |   +3.48   85 |   +3.21   40 |  +46.34    6 |  LSU
  43  Samyha Suffren            =  +6.63      375  |   +3.99   53 |   +2.64  100 |  +30.57  109 |  Virginia Tech
  44  Tianna Thompson           =  +6.61      340  |   +4.19   43 |   +2.42  132 |  +35.47   54 |  Baylor
  45  Kathy-Emma Otto           =  +6.60      263  |   +3.01  134 |   +3.59   22 |  +35.53   52 |  Michigan St.
  46  Gal Raviv                 =  +6.60      466  |   +3.44   93 |   +3.15   46 |  +23.28  251 |  Miami (FL)
  47  Jazzy Davidson            =  +6.59      459  |   +4.34   35 |   +2.25  165 |  +28.08  151 |  Southern California
  48  Kate Koval                =  +6.48      366  |   +4.05   47 |   +2.43  131 |  +31.82   93 |  Baylor
  49  Riley Nelson              =  +6.42      272  |   +2.37  257 |   +4.05    7 |  +20.24  336 |  Duke
  50  LeeLee Bell               =  +6.39      388  |   +3.15  119 |   +3.24   37 |  +28.87  141 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Addy Nyemchek             =  +6.28      396  |   +4.03   48 |   +2.25  164 |  +25.71  207 |  Indiana
  52  Sayvia Sellers            =  +6.24      352  |   +4.45   32 |   +1.79  316 |  +33.02   79 |  Washington
  53  Sienna Betts              =  +6.24      356  |   +2.29  275 |   +3.95   10 |  +20.98  315 |  UCLA
  54  Britt Prince              =  +6.24      335  |   +3.67   74 |   +2.57  107 |  +34.98   59 |  Nebraska
  55  Liv McGill                =  +6.22      367  |   +4.29   39 |   +1.92  277 |  +27.03  176 |  Oklahoma St.
  56  Kaylene Smikle            =  +6.19      411  |   +4.00   51 |   +2.19  179 |  +30.11  118 |  Tennessee
  57  Destiny Jackson           =  +6.18      237  |   +3.38  102 |   +2.81   77 |  +46.76    5 |  Illinois
  58  Alana Obianozie           =  +6.17      336  |   +2.95  146 |   +3.22   38 |  +25.82  205 |  Louisiana Tech
  59  KK Arnold                 =  +6.17      398  |   +3.13  123 |   +3.04   51 |  +14.77  508 |  UConn
  60  ZaKiyah Johnson           =  +6.14      360  |   +3.46   91 |   +2.68   98 |  +49.30    2 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Diana Collins             =  +6.12      312  |   +2.50  229 |   +3.62   19 |  +38.59   31 |  Kentucky
  62  Tilda Trygger             =  +6.10      308  |   +3.42   96 |   +2.68   96 |  +34.59   66 |  Washington
  63  Mackenly Randolph         =  +6.09      306  |   +4.83   21 |   +1.26  554 |  +33.88   71 |  Louisville
  64  Trinity Turner            =  +6.09      420  |   +4.49   31 |   +1.60  382 |  +29.05  139 |  Baylor
  65  Ashlynn Shade             =  +6.02      410  |   +4.49   30 |   +1.53  410 |  +14.25  535 |  UConn
  66  Anovia Sheals             =  +6.00      473  |   +3.24  107 |   +2.75   84 |  +13.33  576 |  George Mason
  67  Milou van Vliet           =  +6.00      238  |   +3.60   79 |   +2.39  135 |  +26.83  178 |  Fairfield
  68  Alayna West               =  +5.96      400  |   +3.25  106 |   +2.70   93 |  +32.60   86 |  Alabama
  69  Sahara Williams           =  +5.93      431  |   +3.13  121 |   +2.80   78 |  +27.71  161 |  Oklahoma
  70  Clara Bielefeld           =  +5.89      285  |   +2.35  266 |   +3.54   24 |  +36.35   44 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Taylor Stremlow           =  +5.86      277  |   +4.00   52 |   +1.87  293 |  +28.69  143 |  Iowa
  72  Zya Vann                  =  +5.85      335  |   +3.41   98 |   +2.44  130 |  +35.06   58 |  Texas
  73  Jordyn Jackson            =  +5.81      244  |   +3.68   71 |   +2.12  208 |  +31.71   96 |  Maryland
  74  Jacy Abii                 =  +5.78      405  |   +3.47   88 |   +2.31  150 |  +22.62  269 |  Notre Dame
  75  Chazadi Wright            =  +5.76      420  |   +3.42   95 |   +2.34  144 |  +23.88  234 |  Iowa
  76  Leila Wells               =  +5.76      397  |   +3.00  138 |   +2.76   81 |  +28.35  147 |  Virginia Tech
  77  Aaliyah Crump             =  +5.76      309  |   +2.80  171 |   +2.95   60 |  +16.47  458 |  Duke
  78  Amarachi Kimpson          =  +5.74      418  |   +2.89  153 |   +2.86   71 |  +23.57  243 |  Miami (FL)
  79  Monique Bobongie          =  +5.74      333  |   +2.87  159 |   +2.87   70 |  +31.62   98 |  Michigan St.
  80  Addi Mack                 =  +5.72      365  |   +2.98  142 |   +2.74   88 |  +23.89  233 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Brooklyn Stewart          =  +5.68      328  |   +3.18  117 |   +2.50  116 |  +31.01  103 |  Oklahoma
  82  Jada Eads                 =  +5.68      365  |   +3.19  115 |   +2.49  120 |  +27.53  166 |  Tennessee
  83  Kennedy Blair             =  +5.67      387  |   +3.56   82 |   +2.11  211 |  +29.30  135 |  Michigan St.
  84  Allison Weidner           =  +5.66      236  |   +2.93  149 |   +2.73   89 |  +39.09   30 |  Nebraska
  85  Amiah Hargrove            =  +5.66      250  |   +1.56  511 |   +4.10    6 |  +38.48   32 |  Nebraska
  86  Kylee Kitts               =  +5.62      358  |   +3.89   57 |   +1.73  340 |  +26.81  179 |  Ohio St.
  87  Alicia Tournebize         =  +5.61      166  |   +2.34  270 |   +3.28   35 |  +44.31    8 |  South Carolina
  88  Taissa Queiroz            =  +5.59      289  |   +2.38  250 |   +3.21   42 |  +24.59  219 |  North Carolina
  89  Gretchen Dolan            =  +5.57      296  |   +3.55   83 |   +2.02  242 |  +39.40   29 |  Illinois
  90  Natalie Potts             =  +5.57      257  |   +3.76   63 |   +1.80  310 |  +37.45   38 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tara Daye                 =  +5.56      425  |   +3.76   65 |   +1.80  309 |  +26.65  181 |  Rutgers
  92  Uche Izoje                =  +5.53      376  |   +2.73  187 |   +2.79   80 |  +20.21  338 |  Syracuse
  93  Kate Harpring             =  +5.52      399  |   +3.27  105 |   +2.25  166 |  +18.02  410 |  North Carolina
  94  Zahirah Walton            =  +5.49      376  |   +2.81  168 |   +2.68   97 |  +20.07  341 |  West Virginia
  95  Fadima Tall               =  +5.47      409  |   +4.00   50 |   +1.47  438 |  +12.31  611 |  Princeton
  96  McKenna Woliczko          =  +5.45      335  |   +4.66   25 |   +0.79  881 |  +27.39  172 |  Iowa
  97  Emely Rodriguez           =  +5.44      313  |   +1.70  443 |   +3.74   15 |  +20.81  322 |  Syracuse
  98  Natalie Kussow            =  +5.44      395  |   +4.38   34 |   +1.07  669 |  +28.47  145 |  Minnesota
  99  Amari Whiting             =  +5.42      321  |   +1.81  409 |   +3.61   21 |  +26.27  194 |  Iowa
 100  Asia Boone                =  +5.39      330  |   +3.11  126 |   +2.29  154 |  +36.66   43 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sophia Vital              =  +5.36      424  |   +3.04  131 |   +2.32  149 |  +19.75  348 |  Rhode Island
 102  Laila Reynolds            =  +5.36      329  |   +2.03  349 |   +3.33   32 |  +42.33   21 |  LSU
 103  Ava Heiden                =  +5.30      316  |   +1.99  361 |   +3.32   33 |  +26.77  180 |  Iowa
 104  Tamar Singer              =  +5.30      465  |   +1.53  526 |   +3.77   13 |  +27.51  168 |  Butler
 105  Talaysia Cooper           =  +5.26      366  |   +1.54  520 |   +3.72   16 |  +24.74  217 |  Ole Miss
 106  Devin Coppinger           =  +5.25      357  |   +3.98   54 |   +1.26  551 |  +30.72  107 |  Washington
 107  Jordan Lee                =  +5.25      427  |   +2.85  163 |   +2.40  134 |  +27.55  164 |  South Carolina
 108  Favour Nwaedozi           =  +5.22      341  |   +3.42   97 |   +1.80  311 |  +26.30  190 |  Mississippi St.
 109  Toby Fournier             =  +5.22      271  |   +2.28  279 |   +2.94   63 |  +16.21  464 |  Duke
 110  Daniela Abies             =  +5.21      381  |   +3.61   78 |   +1.60  381 |  +20.88  320 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ashlyn Watkins            =  +5.18      288  |   +2.37  255 |   +2.80   79 |  +30.37  113 |  South Carolina
 112  Ahnay Adams               =  +5.15      405  |   +3.01  132 |   +2.14  204 |  +23.14  252 |  Miami (FL)
 113  McKinna Brackens          =  +5.14      421  |   +3.63   76 |   +1.51  414 |  +24.40  224 |  Arizona St.
 114  Theryn Hallock            =  +5.13      277  |   +2.49  232 |   +2.64  101 |  +31.79   94 |  Michigan St.
 115  Libby Fandel              =  +5.13      459  |   +3.47   89 |   +1.66  362 |  +11.51  642 |  Kansas
 116  Zakiya Stephenson         =  +5.12      372  |   +2.13  317 |   +2.99   53 |  +17.28  437 |  James Madison
 117  Gia Cooke                 =  +5.10      408  |   +3.79   60 |   +1.32  512 |  +19.01  367 |  West Virginia
 118  Laila Hull                =  +5.08      264  |   +2.77  177 |   +2.31  151 |  +24.57  221 |  North Carolina
 119  Jade Tillman              =  +5.08      269  |   +3.09  129 |   +1.99  256 |  +28.09  150 |  Ole Miss
 120  Courtney Ogden            =  +5.08      246  |   +1.44  573 |   +3.64   18 |  +40.60   27 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Solè Williams             =  +5.06      384  |   +3.67   73 |   +1.40  468 |  +18.64  386 |  Florida St.
 122  Lena Girardi              =  +5.04      393  |   +2.83  164 |   +2.21  174 |  +18.65  385 |  Utah
 123  Kailey Woolston           =  +5.03      411  |   +2.88  156 |   +2.15  198 |  +20.80  323 |  BYU
 124  Lanie Grant               =  +5.03      375  |   +3.98   55 |   +1.04  686 |  +29.32  132 |  TCU
 125  Shaila Nde                =  +5.02      427  |   +2.66  195 |   +2.36  142 |  +19.18  361 |  Kansas St.
 126  Jessica Dimaro            =  +5.02      260  |   +2.06  339 |   +2.95   59 |  +30.45  111 |  Virginia Tech
 127  Lizzy Spaight             =  +5.00      164  |   +2.82  167 |   +2.18  182 |  +44.08   11 |  Texas
 128  Maya Makalusky            =  +4.99      324  |   +3.00  137 |   +1.98  258 |  +27.67  162 |  Indiana
 129  Jessie-May Hall           =  +4.98      304  |   +4.30   38 |   +0.68  971 |  +29.95  122 |  TCU
 130  Naomi White               =  +4.95      372  |   +2.91  150 |   +2.04  237 |  +26.06  202 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Chavez            =  +4.92      390  |   +2.23  289 |   +2.69   95 |  +22.11  278 |  Oklahoma
 132  Sara Sambolic             =  +4.91      200  |   +2.75  183 |   +2.16  192 |  +35.89   49 |  Michigan St.
 133  Claire Johnson            =  +4.90      363  |   +2.98  141 |   +1.93  271 |  +19.40  354 |  Murray St.
 134  Karlee White              =  +4.90      386  |   +3.67   72 |   +1.23  565 |   +8.30  810 |  Harvard
 135  KK Bransford              =  +4.87      352  |   +2.37  253 |   +2.50  118 |  +18.35  399 |  UCLA
 136  Me'Arah O'Neal            =  +4.86      294  |   +2.12  321 |   +2.75   86 |  +38.44   33 |  Kentucky
 137  Lety Vasconcelos          =  +4.82      193  |   +1.51  532 |   +3.31   34 |  +44.48    7 |  Illinois
 138  Audi Crooks               =  +4.80      368  |   +2.94  147 |   +1.86  295 |  +24.22  225 |  Oklahoma St.
 139  Taliyah Henderson         =  +4.79      334  |   +1.94  374 |   +2.84   72 |  +21.23  305 |  Clemson
 140  Kennedy Simpson           =  +4.78      249  |   +2.60  206 |   +2.17  187 |  +29.51  129 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Kate Sears                =  +4.77      352  |   +3.09  128 |   +1.68  355 |  +27.97  154 |  Virginia Tech
 142  Madison Francis           =  +4.73      373  |   +3.85   58 |   +0.88  814 |  +23.68  240 |  Mississippi St.
 143  Kennedie Shuler           =  +4.70      393  |   +2.74  185 |   +1.96  263 |  +10.00  717 |  Oregon St.
 144  Gisella Maul              =  +4.68      332  |   +2.60  208 |   +2.08  217 |  +21.05  312 |  California
 145  Ava Watson                =  +4.67      399  |   +2.53  221 |   +2.14  203 |  +22.57  270 |  Ohio St.
 146  Clara Silva               =  +4.66      376  |   +2.63  198 |   +2.03  240 |  +29.54  128 |  TCU
 147  Naomi Jones               =  +4.65      310  |   +3.06  130 |   +1.60  383 |  +30.20  115 |  Alabama
 148  Mia Woolfolk              =  +4.62      359  |   +2.40  244 |   +2.22  169 |  +32.24   88 |  Vanderbilt
 149  Maddie Webber             =  +4.60      270  |   +2.97  144 |   +1.63  369 |  +37.03   41 |  Illinois
 150  Cassie Gallagher          =  +4.60      394  |   +2.53  222 |   +2.07  225 |  +10.37  701 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Skye Belker               =  +4.58      402  |   +1.67  461 |   +2.90   66 |  +11.59  639 |  Princeton
 152  Savannah Swords           =  +4.56      291  |   +3.22  110 |   +1.34  501 |  +33.67   72 |  Kentucky
 153  Blanca Quinonez           =  +4.56      326  |   +1.57  508 |   +2.99   54 |  +12.43  608 |  UConn
 154  Mia Pauldo                =  +4.54      509  |   +3.39  101 |   +1.15  616 |  +22.73  265 |  Rutgers
 155  Alex-Anne Bessette        =  +4.52      241  |   +3.24  108 |   +1.28  534 |  +23.07  257 |  Iowa St.
 156  Sara Okeke                =  +4.51      315  |   +4.12   45 |   +0.39 1225 |  +30.17  116 |  Southern California
 157  Rashunda Jones            =  +4.50      433  |   +2.58  216 |   +1.92  276 |  +23.12  253 |  Arizona St.
 158  Bri McDaniel              =  +4.46      286  |   +2.02  352 |   +2.44  129 |  +19.69  349 |  Maryland
 159  Aaliyah Moore             =  +4.45      283  |   +2.36  260 |   +2.09  215 |  +26.16  198 |  Tennessee
 160  Aniya Trent               =  +4.45      344  |   +2.59  212 |   +1.85  297 |  +27.55  165 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Tzoana Tampakou           =  +4.44      260  |   +1.97  364 |   +2.47  122 |  +23.11  255 |  Kansas St.
 162  Gina Garcia               =  +4.44      432  |   +3.09  127 |   +1.34  500 |  +18.17  406 |  Kansas St.
 163  Diawna Carter-Hartley     =  +4.43      276  |   +2.81  169 |   +1.63  372 |  +13.54  564 |  Xavier
 164  Ashley Sofilkanich        =  +4.43      206  |   +2.04  347 |   +2.39  138 |  +43.10   16 |  Michigan
 165  Kennedy Fauntleroy        =  +4.42      386  |   +3.01  135 |   +1.41  462 |  +24.03  228 |  Tennessee
 166  Reese Beaty               =  +4.39      397  |   +2.94  148 |   +1.45  444 |  +22.50  272 |  Mississippi St.
 167  Anna Minaeva              =  +4.39      237  |   +2.18  301 |   +2.21  171 |  +43.30   15 |  LSU
 168  Jess-Mine Zodia           =  +4.38      259  |   +2.07  334 |   +2.31  152 |  +24.54  222 |  Miami (FL)
 169  Desiree Wooten            =  +4.38      485  |   +2.52  227 |   +1.86  296 |  +12.55  605 |  NC State
 170  Autumn Fleary             =  +4.37      281  |   +2.47  235 |   +1.90  283 |  +14.44  525 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Mykelle Richards          =  +4.36      215  |   +1.36  611 |   +3.00   52 |  +35.34   56 |  Alabama
 172  Brooklyn Meyer            =  +4.36      327  |   +3.66   75 |   +0.70  963 |   +6.97  914 |  South Dakota St.
 173  Tori Oehrlein             =  +4.33      254  |   +3.90   56 |   +0.42 1182 |  +30.38  112 |  Minnesota
 174  Madison Morson            =  +4.33      340  |   +0.95  815 |   +3.37   27 |  +23.40  248 |  Arizona St.
 175  Nunu Agara                =  +4.30      330  |   +1.43  577 |   +2.87   69 |  +21.21  306 |  Maryland
 176  Timea Gardiner            =  +4.30      324  |   +2.63  201 |   +1.67  358 |  +19.23  360 |  UCLA
 177  Ayla McDowell             =  +4.30      115  |   +2.15  311 |   +2.14  202 |  +44.07   12 |  South Carolina
 178  Aaliyah Guyton            =  +4.30      275  |   +3.77   62 |   +0.53 1096 |  +35.45   55 |  Illinois
 179  Meredith Venner           =  +4.28      262  |   +2.77  178 |   +1.52  412 |  +31.33  101 |  Pittsburgh
 180  Shay Bollin               =  +4.27      238  |   +2.24  284 |   +2.02  246 |  +29.41  130 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Hannah Chicken            =  +4.26      335  |   +2.48  234 |   +1.78  321 |  +17.90  413 |  Illinois St.
 182  Isimenme Ozzy-Momodu      =  +4.26      242  |   +2.87  158 |   +1.39  473 |  +29.90  123 |  Oklahoma
 183  Amori Jarrett             =  +4.24      272  |   +2.03  348 |   +2.20  175 |  +22.11  279 |  Rhode Island
 184  Ryann Bennett             =  +4.24      249  |   +3.72   68 |   +0.52 1104 |  +27.79  158 |  Southern California
 185  Jada Richard              =  +4.24      406  |   +2.06  340 |   +2.18  184 |  +21.72  288 |  Ole Miss
 186  Madison St. Rose          =  +4.23      424  |   +4.34   36 |   -0.11 1719 |  +19.47  353 |  Notre Dame
 187  Ari Long                  =  +4.23      455  |   +2.50  230 |   +1.73  338 |  +14.77  509 |  Oregon
 188  Ayanna-Sarai Darrington   =  +4.22      219  |   +1.68  460 |   +2.54  112 |  +29.25  136 |  Arizona St.
 189  Hilke Feldrappe           =  +4.21      391  |   +1.47  550 |   +2.74   87 |   +9.53  747 |  Columbia
 190  Kennedy Cambridge         =  +4.21      413  |   +0.88  869 |   +3.33   31 |  +21.69  290 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Chyra Evans               =  +4.19      337  |   +2.19  296 |   +2.00  254 |  +18.74  382 |  Utah
 192  Logan Nissley             =  +4.19      186  |   +3.11  125 |   +1.07  662 |  +33.15   77 |  Nebraska
 193  Saniya Jackson            =  +4.18      402  |   +1.79  417 |   +2.39  137 |  +27.02  177 |  Butler
 194  Avary Cain                =  +4.18      418  |   +2.96  145 |   +1.22  571 |  +15.61  481 |  Oregon
 195  Kennedy Klick             =  +4.18      208  |   +3.20  114 |   +0.98  731 |  +31.91   92 |  Minnesota
 196  Brinley Cannon            =  +4.18      349  |   +2.38  251 |   +1.80  313 |  +20.88  319 |  BYU
 197  Delaney Thomas            =  +4.17      265  |   +2.13  318 |   +2.05  234 |  +14.36  528 |  Duke
 198  Taryn Barbot              =  +4.17      460  |   +2.83  165 |   +1.34  499 |  +24.09  226 |  Pittsburgh
 199  Tianna Chambers           =  +4.15      375  |   +1.64  479 |   +2.51  115 |  +29.31  133 |  Alabama
 200  Chloe Briggs              =  +4.15      385  |   +1.99  359 |   +2.16  195 |  +11.37  649 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Brihanna Crittendon       =  +4.13      218  |   +0.94  833 |   +3.20   44 |  +34.71   63 |  Texas
 202  Melissa Guillet           =  +4.13      301  |   +3.58   80 |   +0.55 1080 |  +23.94  229 |  Mississippi St.
 203  Taylor Feldman            =  +4.13      158  |   +2.06  341 |   +2.07  224 |  +25.55  209 |  High Point
 204  Gianna Corbitt            =  +4.13      308  |   +1.67  466 |   +2.46  127 |  +22.87  261 |  Miami (FL)
 205  Qadence Samuels           =  +4.11      452  |   +2.63  199 |   +1.48  434 |  +11.86  631 |  NC State
 206  Olivia Vukosa             =  +4.10      225  |   +0.88  864 |   +3.21   43 |  +15.43  488 |  UConn
 207  Meredith Mayes            =  +4.09      175  |   +2.59  215 |   +1.50  419 |  +24.70  218 |  Abilene Christian
 208  Jordan Marshall           =  +4.08      366  |   +1.32  629 |   +2.76   83 |  +20.74  324 |  Louisiana Tech
 209  Judit Valero              =  +4.08      368  |   +0.87  876 |   +3.21   41 |  +28.00  153 |  Butler
 210  Elsa Lemmilä              =  +4.07      336  |   +1.45  564 |   +2.62  104 |  +23.40  249 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Stailee Heard             =  +4.06      436  |   +2.99  139 |   +1.07  661 |  +20.93  316 |  Oklahoma St.
 212  Jordan Speiser            =  +4.05      381  |   +2.44  240 |   +1.61  378 |  +23.62  241 |  Oklahoma
 213  Lola Donez                =  +4.05      294  |   +1.47  551 |   +2.58  105 |  +20.90  317 |  Fresno St.
 214  Malia Samuels             =  +4.05      394  |   +1.90  386 |   +2.15  199 |  +22.43  275 |  Indiana
 215  Mara Braun                =  +4.04      403  |   +3.21  113 |   +0.83  850 |  +25.82  206 |  Minnesota
 216  Claire O'Connor           =  +4.04      209  |   +2.59  213 |   +1.44  447 |  +21.49  295 |  Colorado
 217  Bella Hines               =  +4.04      287  |   +1.96  372 |   +2.08  220 |  +32.18   89 |  TCU
 218  Caliyah DeVillasee        =  +4.03      426  |   +2.64  197 |   +1.40  469 |   +9.03  774 |  Cincinnati
 219  Mackenzie Nelson          =  +4.03      413  |   -0.15 1691 |   +4.17    4 |  +18.25  405 |  Clemson
 220  Khamil Pierre             =  +4.03      460  |   +3.46   90 |   +0.56 1072 |  +12.20  615 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Meghan Andersen           =  +4.03      406  |   +2.72  189 |   +1.30  518 |  +15.29  492 |  Fairfield
 222  Jhai Johnson              =  +4.00      245  |   +2.62  202 |   +1.38  479 |  +35.88   50 |  Vanderbilt
 223  Fliss Henderson           =  +3.99      359  |   +2.37  259 |   +1.63  373 |   +7.95  841 |  Columbia
 224  Olivia Hutcherson         =  +3.99      373  |   +1.63  482 |   +2.36  141 |   +9.92  719 |  Princeton
 225  Shawnee Nordstrom         =  +3.97      343  |   +2.37  258 |   +1.60  384 |  +13.12  583 |  LMU (CA)
 226  Fatmata Janneh            =  +3.96      342  |   +2.89  154 |   +1.07  664 |  +26.51  185 |  Tennessee
 227  Alisa Williams            =  +3.94      228  |   +2.16  310 |   +1.78  320 |  +27.49  169 |  Indiana
 228  Carys Baker               =  +3.93      329  |   +1.91  383 |   +2.02  243 |  +31.47   99 |  Louisville
 229  Ace Austin                =  +3.93      529  |   +3.34  103 |   +0.59 1048 |  +25.59  208 |  Alabama
 230  Ny'Ceara Pryor            =  +3.91      440  |   +2.17  308 |   +1.74  336 |  +17.86  415 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Fatou Diakite             =  +3.90      338  |   +3.23  109 |   +0.67  983 |  +17.16  441 |  South Fla.
 232  Giselle Janowski          =  +3.89      228  |   +1.61  492 |   +2.28  155 |  +27.30  173 |  Wisconsin
 233  Adaline Sheplee           =  +3.89      326  |   +3.12  124 |   +0.76  909 |  +22.11  280 |  Wisconsin
 234  Kymora Johnson            =  +3.86      459  |   +3.78   61 |   +0.08 1533 |   +9.41  755 |  Virginia
 235  Alexia Weaver             =  +3.85      387  |   +2.34  268 |   +1.51  415 |  +18.62  387 |  Louisiana Tech
 236  Julia Scott               =  +3.85      220  |   +2.39  248 |   +1.46  440 |  +23.48  246 |  Clemson
 237  Brooke Moore              =  +3.85      233  |   +1.62  487 |   +2.23  167 |  +24.43  223 |  St. John's (NY)
 238  Sienna Harvey             =  +3.84      407  |   +1.71  441 |   +2.13  206 |  +15.77  477 |  Iowa St.
 239  Lola Lampley              =  +3.84      210  |   +1.74  432 |   +2.10  213 |  +42.78   19 |  LSU
 240  Jasmine Brown-Hagger      =  +3.83      266  |   +1.78  421 |   +2.05  231 |  +36.91   42 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Elodie Lutbert            =  +3.82      371  |   +2.60  207 |   +1.22  570 |  +13.60  561 |  Houston
 242  Tanja Valancic            =  +3.82      391  |   +2.45  239 |   +1.37  487 |   +2.44 1298 |  Washington St.
 243  Milan Brown               =  +3.81      377  |   +0.62 1059 |   +3.19   45 |  +18.66  383 |  Georgia
 244  Maddi Stewart             =  +3.81      170  |   +0.99  793 |   +2.81   76 |  +38.36   35 |  Nebraska
 245  Ambrosia Cole             =  +3.81      428  |   +1.48  547 |   +2.33  146 |  +14.01  545 |  Texas Tech
 246  Rhyan Mogel               =  +3.80      317  |   +1.55  515 |   +2.25  161 |  +13.70  558 |  Portland
 247  Cearah Parchment          =  +3.80      166  |   +2.80  172 |   +1.00  719 |  +38.26   36 |  Illinois
 248  Kayla Nelms               =  +3.80      215  |   +3.47   87 |   +0.33 1272 |  +29.96  121 |  Baylor
 249  Rylie Theuerkauf          =  +3.79      296  |   +2.09  330 |   +1.71  344 |  +27.43  170 |  Tennessee
 250  Adriana Díaz              =  +3.79      198  |   +3.71   69 |   +0.08 1540 |  +26.51  187 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Laia Conesa               =  +3.79      341  |   +2.82  166 |   +0.96  746 |  +17.51  425 |  Utah
 252  Divine Tumba              =  +3.78      219  |   +1.62  489 |   +2.16  191 |  +22.57  271 |  West Virginia
 253  Nevaeh Jackson            =  +3.77      430  |   +1.72  438 |   +2.05  235 |  +26.01  203 |  Butler
 254  Addison Harris            =  +3.76      234  |   -0.19 1732 |   +3.95    9 |  +11.06  658 |  Montana St.
 255  Aliyahna Morris           =  +3.76      363  |   +2.53  223 |   +1.24  563 |  +10.46  692 |  Arizona
 256  Mary Moses Amaniyo        =  +3.75      297  |   +1.28  653 |   +2.47  124 |   +9.81  731 |  UTEP
 257  Kennadi Williams          =  +3.75      231  |   +0.92  843 |   +2.83   73 |  +33.30   76 |  Nebraska
 258  Edina Strausz             =  +3.74      337  |   +1.29  651 |   +2.45  128 |  +21.13  307 |  Tulane
 259  Mecailin Marshall         =  +3.74      299  |   +2.34  267 |   +1.39  470 |  +15.90  474 |  Colorado
 260  Savannah Catalon          =  +3.73      463  |   +1.47  552 |   +2.26  158 |   +5.77 1012 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Camille Williams          =  +3.71      128  |   +2.86  160 |   +0.85  837 |  +44.30    9 |  TCU
 262  Ashlyn Koupal             =  +3.71      235  |   +2.68  194 |   +1.04  690 |  +32.05   91 |  Nebraska
 263  Janeya Grant              =  +3.70      344  |   +1.07  753 |   +2.63  102 |  +19.28  358 |  St. John's (NY)
 264  Ariyana Cradle            =  +3.70      221  |   +1.83  405 |   +1.87  294 |  +31.26  102 |  Louisville
 265  Kiyomi McMiller           =  +3.69      283  |   +1.93  379 |   +1.76  328 |  +12.62  600 |  Florida
 266  Trinity Jones             =  +3.67      297  |   +0.95  817 |   +2.72   90 |  +20.36  333 |  Maryland
 267  Taryn Sides               =  +3.65      491  |   +0.70 1002 |   +2.95   61 |  +15.98  471 |  Kansas St.
 268  Emilee Skinner            =  +3.62      219  |   +2.29  277 |   +1.33  505 |  +13.24  581 |  Duke
 269  Evalyse Cole              =  +3.61      288  |   +0.97  805 |   +2.65   99 |   +7.86  847 |  Toledo
 270  Madison O'Connor          =  +3.61      177  |   +0.51 1142 |   +3.10   49 |  +15.00  502 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Marta Llompart            =  +3.60      440  |   +2.03  351 |   +1.57  393 |  +11.80  632 |  Houston
 272  Camdyn Nelson             =  +3.58      469  |   +2.69  190 |   +0.89  799 |   +8.71  794 |  Northwestern
 273  Jamison Philip            =  +3.58      219  |   +0.75  963 |   +2.83   74 |  +13.07  587 |  Montana St.
 274  Lili Krasovec             =  +3.58      329  |   +1.06  757 |   +2.52  114 |  +27.88  156 |  Butler
 275  Aneisha Scott             =  +3.58      415  |   +3.14  120 |   +0.44 1172 |  +15.32  490 |  Richmond
 276  Justine Loubens           =  +3.58      108  |   +1.80  413 |   +1.77  324 |  +40.45   28 |  South Carolina
 277  Taliah Scott              =  +3.57      418  |   +3.00  136 |   +0.57 1067 |  +25.35  211 |  Baylor
 278  Lainie Douglas            =  +3.57      339  |   +2.62  205 |   +0.95  752 |  +10.55  688 |  Missouri St.
 279  Oluchi Okananwa           =  +3.56      324  |   +2.97  143 |   +0.59 1043 |  +18.84  376 |  Maryland
 280  Brooke Quarles-Daniels    =  +3.56      123  |   +1.48  546 |   +2.08  218 |  +35.83   51 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kennedy Sanders           =  +3.56      312  |   +2.38  249 |   +1.18  598 |  +15.42  489 |  Colorado
 282  Nevaeh Foster             =  +3.56      363  |   +1.30  646 |   +2.26  160 |  +13.43  569 |  UIC
 283  Jill Jekot                =  +3.55      313  |   +2.08  333 |   +1.47  437 |   +4.31 1138 |  Saint Joseph's
 284  Nya Smith                 =  +3.55      422  |   +1.80  416 |   +1.75  329 |  +18.81  377 |  Georgia
 285  Gracie Merkle             =  +3.54      250  |   +2.59  211 |   +0.94  756 |  +29.30  134 |  Minnesota
 286  Jaylah Lampley            =  +3.53      397  |   +2.10  328 |   +1.43  450 |  +23.89  232 |  Rutgers
 287  Zoe Best                  =  +3.51      329  |   +1.59  500 |   +1.92  272 |   +5.89 1003 |  Charlotte
 288  Kristina Ouimette         =  +3.49      291  |   +2.91  151 |   +0.59 1052 |   +9.61  743 |  Green Bay
 289  Sophie Burrows            =  +3.49      285  |   +3.54   84 |   -0.06 1666 |  +19.82  346 |  North Carolina
 290  Martina Borrellas         =  +3.49      327  |   +2.69  191 |   +0.80  878 |  +19.02  366 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Lucia Yenes               =  +3.48      304  |   +2.85  161 |   +0.63 1016 |  +12.33  610 |  San Francisco
 292  Kenzie Hare               =  +3.48      412  |   +2.21  293 |   +1.27  545 |  +21.25  303 |  Indiana
 293  Savannah Henderson        =  +3.47      326  |   +2.76  179 |   +0.71  955 |  +18.54  392 |  Florida St.
 294  Marya Boiko               =  +3.47      146  |   +1.41  590 |   +2.06  229 |  +35.97   47 |  Maryland
 295  Delanie Hill              =  +3.46      382  |   +2.48  233 |   +0.98  730 |  +17.46  429 |  Rhode Island
 296  Arianna Roberson          =  +3.46      240  |   +2.21  292 |   +1.25  560 |  +11.35  651 |  Duke
 297  Taylor Barbot             =  +3.46      414  |   +2.40  245 |   +1.05  678 |  +23.88  235 |  Pittsburgh
 298  Madison Greene            =  +3.45      275  |   +1.33  625 |   +2.11  210 |  +30.99  105 |  Vanderbilt
 299  Rachael Okokoh            =  +3.44      203  |   +0.29 1307 |   +3.14   47 |  +29.19  137 |  Ole Miss
 300  Trista Fayta              =  +3.41      386  |   +2.13  315 |   +1.28  535 |  +14.92  504 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Dora Toman                =  +3.39      338  |   +2.22  290 |   +1.17  604 |  +18.86  375 |  Tulsa
 302  Ja'Mia Harris             =  +3.39      365  |   +1.68  459 |   +1.72  343 |  +11.42  648 |  Auburn
 303  Rusne Augustinaite        =  +3.38      264  |   +1.30  642 |   +2.08  221 |  +21.64  292 |  Clemson
 304  Arisa Ihara               =  +3.37      362  |   +2.87  157 |   +0.50 1116 |  +16.26  463 |  Richmond
 305  Anaya Hardy               =  +3.37      370  |   +1.74  431 |   +1.62  374 |  +18.49  394 |  Notre Dame
 306  Ellie Muller              =  +3.37      286  |   +3.22  111 |   +0.15 1465 |  +17.65  420 |  Missouri
 307  Khyala Ngodu              =  +3.36      324  |   +2.06  342 |   +1.30  517 |  +17.60  421 |  West Virginia
 308  Reese Ross                =  +3.36      361  |   +2.46  236 |   +0.90  793 |  +27.18  174 |  Baylor
 309  Brynn McGaughy            =  +3.36      309  |   +2.38  252 |   +0.98  728 |  +29.40  131 |  Washington
 310  Stefanie Ingram           =  +3.35      433  |   +3.19  116 |   +0.17 1448 |  +14.15  538 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Aiyana Mitchell           =  +3.34      260  |   +1.47  549 |   +1.87  292 |  +31.67   97 |  Vanderbilt
 312  Olivia Jones              =  +3.32      408  |   +2.41  243 |   +0.91  777 |   +6.98  912 |  Harvard
 313  Emilee Fox                =  +3.32      338  |   +3.70   70 |   -0.38 1983 |   +5.12 1067 |  South Dakota St.
 314  Lay Fantroy               =  +3.31      395  |   +1.10  730 |   +2.21  172 |  +20.58  329 |  Texas St.
 315  Cali Smallwood            =  +3.31      213  |   +2.66  196 |   +0.65  995 |  +25.31  212 |  Mississippi St.
 316  Talexa Weeter             =  +3.30      184  |   +1.50  539 |   +1.80  312 |  +27.60  163 |  Oklahoma St.
 317  Erica Gribble             =  +3.30       99  |   +2.18  299 |   +1.12  632 |  +33.50   74 |  Virginia
 318  Sofia Ceppellotti         =  +3.30      409  |   +2.49  231 |   +0.80  872 |  +21.09  309 |  Texas St.
 319  Nene Ndiaye               =  +3.29      411  |   +2.73  188 |   +0.56 1073 |  +20.66  326 |  Oklahoma St.
 320  Ky'She Lunan              =  +3.29      378  |   +1.39  597 |   +1.89  287 |  +14.03  544 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Rylee Little              =  +3.29      251  |   +2.10  326 |   +1.18  595 |  +20.82  321 |  Utah
 322  Brianna McDermott         =  +3.28      262  |   +1.80  412 |   +1.48  430 |   +4.44 1129 |  Holy Cross
 323  Skye Owen                 =  +3.27      245  |   +1.88  393 |   +1.38  475 |  +21.69  289 |  Florida
 324  Katie Fiso                =  +3.26      528  |   +4.02   49 |   -0.77 2341 |  +12.18  616 |  Oregon
 325  Jade Weathersby           =  +3.25      205  |   +1.69  450 |   +1.56  397 |  +13.33  575 |  Florida
 326  Jocelyn Faison            =  +3.25      213  |   +1.23  686 |   +2.02  244 |  +23.90  231 |  Iowa
 327  Nikki Kerstein            =  +3.25      194  |   +1.72  440 |   +1.53  406 |  +29.64  126 |  Wisconsin
 328  Kalysta Martin            =  +3.24      223  |   +1.54  521 |   +1.70  346 |  +10.84  670 |  North Texas
 329  Lara Somfai               =  +3.24      342  |   +1.82  408 |   +1.42  456 |  +28.43  146 |  TCU
 330  Kimora Fields             =  +3.24      230  |   +2.12  319 |   +1.11  638 |  +21.35  297 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Filipa Barros             =  +3.22      391  |   +2.35  265 |   +0.88  817 |  +15.29  493 |  Utah
 332  Jailyn Banks              =  +3.22      307  |   +1.15  719 |   +2.07  222 |  +19.26  359 |  Georgia
 333  Prasayus Notoa            =  +3.19      334  |   +1.82  407 |   +1.37  484 |  +19.28  357 |  BYU
 334  Katie Vasecka             =  +3.19      335  |   +2.19  297 |   +1.00  720 |   +4.17 1142 |  South Dakota St.
 335  Leah Macy                 =  +3.19      461  |   +1.86  395 |   +1.33  506 |  +16.93  450 |  Notre Dame
 336  Zennia Thomas             =  +3.18      291  |   +2.35  263 |   +0.83  854 |  +26.60  183 |  Rutgers
 337  Reniya Kelly              =  +3.17      368  |   +1.90  384 |   +1.27  544 |  +13.78  556 |  North Carolina
 338  Aryss Macktoon            =  +3.17      182  |   +1.38  603 |   +1.79  317 |  +26.20  195 |  Mississippi St.
 339  Johnea Donahue            =  +3.17      393  |   +3.47   86 |   -0.31 1915 |   +8.13  820 |  Georgetown
 340  Dakota Howard             =  +3.16      286  |   +0.90  857 |   +2.27  157 |  +21.32  299 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Ruby Whitehorn            =  +3.16      412  |   +1.67  464 |   +1.49  425 |  +21.45  296 |  Arizona St.
 342  Reychel Douglas           =  +3.16      185  |   +1.08  741 |   +2.07  223 |  +22.81  263 |  Rice
 343  Meeyah Green              =  +3.15      185  |   +2.17  307 |   +0.98  726 |  +26.07  201 |  Clemson
 344  Emma Troxell              =  +3.15      209  |   +2.08  331 |   +1.07  667 |  +20.63  328 |  Abilene Christian
 345  Jess Ross                 =  +3.14      291  |   +1.93  378 |   +1.22  576 |   +6.86  925 |  Massachusetts
 346  Chloe Sotell              =  +3.13      144  |   +1.85  399 |   +1.29  527 |  +37.14   40 |  Maryland
 347  Addison Baxter            =  +3.12      349  |   +1.62  485 |   +1.50  420 |   +9.70  737 |  Miami (OH)
 348  Olivia Hamlin             =  +3.11      417  |   +2.79  175 |   +0.32 1283 |  +18.09  408 |  BYU
 349  Addy Brown                =  +3.11      295  |   +1.97  363 |   +1.13  623 |  +15.27  495 |  UCLA
 350  Marley Washenitz          =  +3.11      240  |   +2.76  181 |   +0.35 1257 |   +6.96  916 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Shannon Dowell            =  +3.11      327  |   +1.45  563 |   +1.65  364 |  +16.79  454 |  California
 352  Allison Heathcock         =  +3.09      341  |   +1.20  697 |   +1.89  290 |   +5.11 1070 |  Creighton
 353  Payton Hull               =  +3.09      271  |   +1.64  480 |   +1.45  443 |  +17.86  414 |  Abilene Christian
 354  Rainey Welson             =  +3.09      229  |   +1.24  681 |   +1.85  301 |  +20.09  340 |  Maryland
 355  Leah Harmon               =  +3.08      298  |   +2.30  274 |   +0.78  890 |  +27.52  167 |  Minnesota
 356  Kaleo Anderson            =  +3.08      270  |   +1.03  777 |   +2.05  232 |  +25.11  213 |  Virginia Tech
 357  Erin Woodson              =  +3.08      215  |   +2.25  282 |   +0.82  856 |  +17.52  424 |  Abilene Christian
 358  Ehis Etute                =  +3.07      453  |   +3.33  104 |   -0.25 1861 |  +13.33  574 |  Oregon
 359  Caitlin Kramer            =  +3.07      402  |   +1.70  447 |   +1.37  485 |  +16.05  470 |  Colorado St.
 360  Maysen Hill               =  +3.06      295  |   +2.00  357 |   +1.06  671 |  +28.11  148 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Lourdes Da Silva Costa    =  +3.06      393  |   +1.25  669 |   +1.81  308 |  +10.84  669 |  George Mason
 362  Lilyana Fontcha           =  +3.06      234  |   +0.35 1254 |   +2.71   92 |  +16.46  459 |  New Mexico St.
 363  Madalena Amaro            =  +3.06      360  |   +0.87  875 |   +2.19  180 |  +12.12  620 |  Monmouth
 364  Ally Sweeney              =  +3.06      444  |   +2.75  184 |   +0.31 1290 |  +14.05  543 |  Richmond
 365  Adeang Ring               =  +3.06      193  |   +1.28  655 |   +1.78  322 |  +14.44  526 |  Virginia
 366  Mataya Gayle              =  +3.06      376  |   +2.80  173 |   +0.26 1346 |   +9.74  733 |  Penn
 367  Kassie Ingram             =  +3.06      313  |   +1.40  596 |   +1.66  363 |  +10.21  705 |  Marshall
 368  Bralyah Miller            =  +3.05      119  |   +2.27  280 |   +0.78  891 |  +18.40  397 |  North Texas
 369  Saniyah King              =  +3.04      330  |   +0.48 1164 |   +2.56  108 |   +7.81  852 |  Seton Hall
 370  Gabby White               =  +3.04      290  |   +2.25  281 |   +0.78  889 |  +18.58  391 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Anya McKenzie             =  +3.03      219  |   +1.57  505 |   +1.45  442 |  +14.12  541 |  New Hampshire
 372  Ellie Brueggemann         =  +3.03      231  |   +3.76   64 |   -0.74 2315 |  +21.32  300 |  Oklahoma St.
 373  Tori Schlagel             =  +3.02      329  |   +2.36  261 |   +0.67  985 |   +8.66  796 |  South Dakota
 374  Grace Oliver              =  +3.02      293  |   +2.22  291 |   +0.80  876 |  +10.68  680 |  Boston College
 375  Kendall Puryear           =  +3.02      330  |   +1.42  581 |   +1.60  385 |  +13.47  568 |  South Fla.
 376  Emma Risch                =  +3.01      300  |   +1.89  392 |   +1.12  629 |  +16.15  466 |  Florida St.
 377  Keira Lindemans           =  +3.01      163  |   +2.37  254 |   +0.63 1011 |  +12.27  612 |  Oregon St.
 378  Gigi Bower                =  +3.01      164  |   +1.60  496 |   +1.41  461 |  +11.31  652 |  Ohio
 379  Kierra Morrow             =  +3.01      281  |   +0.63 1055 |   +2.38  139 |   +9.37  758 |  Elon
 380  Katie Collins             =  +3.00      380  |   +2.10  325 |   +0.90  795 |   +9.69  738 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Shania James              =  +3.00      372  |   +0.99  797 |   +2.01  249 |  +10.72  678 |  SMU
 382  Nevaeh Thomas             =  +3.00      378  |   +2.11  324 |   +0.89  807 |  +14.81  507 |  Illinois St.
 383  Jaecy Eggers              =  +3.00      351  |   +3.13  122 |   -0.13 1746 |   +9.82  730 |  Eastern Wash.
 384  Vernell Atamah            =  +2.99      212  |   +1.70  448 |   +1.30  522 |  +36.26   45 |  Vanderbilt
 385  Tatum Greene              =  +2.99      349  |   +0.95  823 |   +2.04  236 |  +16.31  462 |  Florida St.
 386  Bonnie Deas               =  +2.99      219  |   +1.03  776 |   +1.96  265 |  +23.92  230 |  UCLA
 387  Tjasa Turnsek             =  +2.98      350  |   +1.22  691 |   +1.76  327 |  +14.91  505 |  Iowa St.
 388  Ines Noguero              =  +2.98      336  |   +1.80  411 |   +1.18  600 |   +5.56 1026 |  Georgia Tech
 389  Grace McCallop            =  +2.97      199  |   +0.84  897 |   +2.13  207 |  +21.61  293 |  Arkansas
 390  Keziah Lofton             =  +2.96      113  |   +0.96  808 |   +2.00  255 |  +43.38   14 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Addison Deal              =  +2.96      337  |   +3.17  118 |   -0.21 1825 |  +21.26  302 |  Wisconsin
 392  Leia Edwards              =  +2.96      233  |   +2.10  327 |   +0.86  829 |   +5.63 1024 |  Lehigh
 393  Ruby Perkins              =  +2.95      366  |   +0.68 1018 |   +2.27  156 |  +17.03  448 |  California
 394  Jordin Blackmon           =  +2.95      306  |   +1.25  671 |   +1.69  350 |  +18.94  371 |  Rice
 395  Emma Broliron             =  +2.95      175  |   +1.31  638 |   +1.63  370 |  +27.95  155 |  Michigan St.
 396  Riley Makalusky           =  +2.94      215  |   +1.54  523 |   +1.41  463 |  +26.48  188 |  Tennessee
 397  Ahrray Young              =  +2.94      278  |   +1.01  789 |   +1.94  268 |   +9.24  762 |  UC Irvine
 398  Khady Leye                =  +2.94      382  |   +3.40   99 |   -0.46 2067 |  +10.90  661 |  NC State
 399  Clare Coyle               =  +2.93      370  |   +0.98  802 |   +1.96  264 |  +12.76  597 |  Furman
 400  Albina Syla               =  +2.93      245  |   +1.65  474 |   +1.28  533 |  +22.03  283 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kaety L'Amoreaux          =  +2.93      468  |   +2.41  242 |   +0.51 1109 |  +13.08  586 |  Fairfield
 402  Kelsey Joens              =  +2.93      369  |   +1.51  535 |   +1.42  457 |   +3.02 1242 |  Villanova
 403  Achol Akot                =  +2.92      270  |   +1.58  503 |   +1.35  497 |  +14.70  513 |  North Carolina
 404  Lainey Spear              =  +2.92      285  |   +1.72  436 |   +1.20  586 |  +12.99  590 |  Portland
 405  Anete Adler               =  +2.92      107  |   +1.79  418 |   +1.13  627 |  +27.05  175 |  Colorado
 406  Ayanna Franks             =  +2.91      359  |   +1.89  391 |   +1.02  694 |   +6.12  987 |  Massachusetts
 407  Júlia Garcia Roig         =  +2.91      341  |   +0.85  888 |   +2.06  230 |   +8.06  833 |  Drexel
 408  Taliyah Parker            =  +2.91      212  |   +0.44 1183 |   +2.46  126 |  +19.90  342 |  Florida
 409  EJ Bender                 =  +2.90      193  |   +2.85  162 |   +0.05 1564 |   +8.33  809 |  Villanova
 410  Halli Poock               =  +2.89      450  |   +4.15   44 |   -1.26 2726 |  +13.35  571 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Isi Etute                 =  +2.89      268  |   +1.86  396 |   +1.03  693 |  +28.10  149 |  Texas
 412  Emily Fisher              =  +2.88      185  |   +1.04  770 |   +1.85  300 |  +30.06  120 |  Nebraska
 413  Alyssa Latham             =  +2.88      281  |   +1.84  402 |   +1.05  685 |  +24.07  227 |  Virginia Tech
 414  Macie Arzner              =  +2.88      231  |   +1.19  704 |   +1.70  348 |  +26.13  199 |  Pittsburgh
 415  Mailien Rolf              =  +2.88      349  |   +1.27  661 |   +1.61  377 |  +10.41  699 |  SMU
 416  Keanna Salave'a           =  +2.88      281  |   +1.20  700 |   +1.68  357 |  +16.86  451 |  Idaho
 417  Amayah Garcia             =  +2.88      247  |   +1.96  370 |   +0.91  779 |  +27.75  159 |  Washington
 418  Samantha Voll             =  +2.87      258  |   +1.39  601 |   +1.48  432 |   +7.39  876 |  St. Thomas (MN)
 419  Rhema Collins             =  +2.87      272  |   +1.75  428 |   +1.12  635 |  +13.31  578 |  Texas Tech
 420  Mya Babbitt               =  +2.86      301  |   +2.17  306 |   +0.69  968 |  +17.33  434 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Pania Davis               =  +2.86      131  |   +1.95  373 |   +0.91  785 |  +34.76   62 |  Southern California
 422  Grace Ezebilo             =  +2.85      416  |   +0.79  929 |   +2.06  226 |   +8.70  795 |  SMU
 423  Jana Sallman              =  +2.85      242  |   +1.56  509 |   +1.29  529 |  +11.05  659 |  Grand Canyon
 424  Taylee Chirrick           =  +2.85      309  |   +0.38 1231 |   +2.47  123 |   +6.88  923 |  Montana St.
 425  Jana El Alfy              =  +2.85      163  |   +1.24  679 |   +1.60  380 |  +17.31  435 |  UConn
 426  Shayla Smith              =  +2.84      390  |   +1.52  528 |   +1.32  510 |   +5.50 1031 |  Temple
 427  Bree Robinson             =  +2.83      422  |   +0.73  974 |   +2.10  212 |  +12.05  623 |  James Madison
 428  Ksenija Scepanovic        =  +2.83      348  |   +0.71  995 |   +2.12  209 |   +7.68  859 |  Seton Hall
 429  Blessing Adebanjo         =  +2.82      231  |   +0.25 1334 |   +2.57  106 |  +22.10  281 |  Georgia
 430  Aga Makurat               =  +2.82      408  |   +1.68  456 |   +1.14  622 |  +14.32  530 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Ashanti Fox               =  +2.81      400  |   +2.02  354 |   +0.79  880 |   +6.65  940 |  Elon
 432  Macie Phifer              =  +2.80      284  |   +1.08  748 |   +1.72  341 |  +19.18  362 |  Mississippi St.
 433  Eva Hamlil                =  +2.80      224  |   +1.44  571 |   +1.36  491 |  +16.14  467 |  New Mexico St.
 434  Hope Hassmann             =  +2.80      349  |   +2.55  219 |   +0.25 1352 |  +14.68  514 |  Idaho
 435  Louann Battiston          =  +2.79      441  |   +0.08 1474 |   +2.72   91 |  +14.92  503 |  Rice
 436  Mekhia Chase              =  +2.78      332  |   +2.62  204 |   +0.16 1457 |  +17.34  432 |  Fresno St.
 437  Alicia Courthiau          =  +2.78      321  |   +2.35  262 |   +0.42 1184 |  +19.14  363 |  Wisconsin
 438  Addison Bjorn             =  +2.77      226  |   +2.81  170 |   -0.03 1643 |  +30.93  106 |  Texas
 439  Moriah Murray             =  +2.77      380  |   +2.79  174 |   -0.03 1634 |  +14.00  546 |  Florida
 440  Ashley Knox               =  +2.76      144  |   +2.62  203 |   +0.14 1477 |  +18.65  384 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Tateyoina Harris          =  +2.76      323  |   +1.38  605 |   +1.38  477 |   +3.04 1241 |  Coastal Carolina
 442  Brooke Carlson            =  +2.76      211  |   +1.35  618 |   +1.41  458 |  +29.03  140 |  Washington
 443  Molly Lavin               =  +2.76      262  |   +1.33  626 |   +1.43  452 |  +10.18  708 |  Drexel
 444  Edie Clarke               =  +2.76      301  |   +0.51 1146 |   +2.25  163 |  +14.47  521 |  Clemson
 445  Josephine Fontana         =  +2.76      310  |   +1.54  519 |   +1.21  578 |  +16.96  449 |  Richmond
 446  Sa'Mya Wyatt              =  +2.75      337  |   +1.97  369 |   +0.79  887 |  +18.26  402 |  St. John's (NY)
 447  Sydney Benally            =  +2.75      370  |   +1.75  427 |   +1.00  721 |  +18.79  380 |  BYU
 448  Raina Tomasicka           =  +2.75      323  |   +0.54 1117 |   +2.21  173 |  +13.78  555 |  New Mexico St.
 449  Makayla Presser-Palmer    =  +2.75      323  |   +0.95  822 |   +1.80  314 |   +9.89  722 |  Arizona
 450  Nuria Jurjo               =  +2.74      294  |   +1.25  673 |   +1.49  426 |  +12.04  624 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  GiGi Battle               =  +2.74      197  |   +2.17  305 |   +0.57 1070 |  +26.40  189 |  Indiana
 452  Mariah Clayton            =  +2.73      281  |   +1.60  495 |   +1.13  625 |  +14.47  522 |  Southern Miss.
 453  Mady Cartwright           =  +2.73      360  |   +1.61  490 |   +1.12  634 |  +17.81  416 |  Tulsa
 454  Tatum West                =  +2.73      288  |   +1.32  635 |   +1.41  464 |   +0.85 1426 |  Northern Colo.
 455  Taylor Barnes             =  +2.72      389  |   +1.44  572 |   +1.28  530 |  +16.13  469 |  California
 456  Maya Hernandez            =  +2.72      326  |   +1.27  659 |   +1.45  445 |  +10.86  665 |  LMU (CA)
 457  Syvannah Dawson           =  +2.72      276  |   +2.19  298 |   +0.53 1093 |  +18.98  369 |  St. John's (NY)
 458  Deniya Prawl              =  +2.71      164  |   +0.37 1241 |   +2.34  145 |  +29.84  124 |  Louisville
 459  Mia Moore                 =  +2.70      393  |   +1.34  622 |   +1.36  493 |  +15.53  484 |  Clemson
 460  Danyella Mporokoso        =  +2.70      332  |   +3.21  112 |   -0.51 2120 |  +15.28  494 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Kylie Torrence            =  +2.70      323  |   +0.54 1119 |   +2.16  194 |  +27.79  157 |  Alabama
 462  Maya Foz                  =  +2.69      298  |   +1.65  472 |   +1.04  689 |   +8.85  787 |  Grand Canyon
 463  Mary-Anna Asare           =  +2.69      417  |   +2.33  271 |   +0.36 1247 |   +7.02  906 |  Virginia
 464  Breanna Williams          =  +2.68      227  |   +2.76  180 |   -0.08 1689 |  +14.26  534 |  Arizona
 465  Jacey Boesel              =  +2.68      255  |   +1.58  501 |   +1.10  649 |  +16.14  468 |  Idaho
 466  Aaliyah Roberson          =  +2.67      373  |   +3.01  133 |   -0.34 1948 |  +26.29  191 |  Alabama
 467  Marie Outlay              =  +2.66      353  |   +0.49 1157 |   +2.18  186 |   +1.59 1358 |  Detroit Mercy
 468  Zoe Borter                =  +2.66      309  |   +0.92  841 |   +1.74  335 |  +10.29  703 |  UC Santa Barbara
 469  Lily Zeinstra             =  +2.66      466  |   +1.56  513 |   +1.10  647 |   +0.01 1503 |  FGCU
 470  MacKenzie Givens          =  +2.65      325  |   +1.80  414 |   +0.85  843 |   +6.75  932 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Bergan Kinnebrew          =  +2.63      274  |   +1.35  612 |   +1.28  537 |   +2.67 1274 |  UNLV
 472  Maddyn Greenway           =  +2.63      193  |   +1.34  624 |   +1.30  520 |  +34.70   64 |  Kentucky
 473  Ady Ketterhagen           =  +2.63      100  |   +0.88  867 |   +1.75  331 |  +18.25  404 |  Green Bay
 474  McKenna Johnson           =  +2.60      278  |   +2.12  320 |   +0.48 1144 |   +8.07  829 |  Green Bay
 475  Jasia Ross                =  +2.59      204  |   +0.03 1518 |   +2.56  109 |  +12.13  618 |  Austin Peay
 476  Halle Vice                =  +2.59      121  |   +0.83  907 |   +1.76  326 |  +17.93  411 |  Marquette
 477  Sara Caetano              =  +2.59      302  |   +1.76  425 |   +0.83  855 |   +5.11 1069 |  Bowling Green
 478  Queen Ikhiuwu             =  +2.58      223  |   +0.76  957 |   +1.82  306 |  +20.31  335 |  Rhode Island
 479  Paige Kohler              =  +2.58      272  |   +0.61 1066 |   +1.97  262 |  +14.15  539 |  Fairfield
 480  Ines Goryanova            =  +2.58      173  |   +2.05  343 |   +0.52 1098 |  +34.56   68 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Mafalda Monteiro          =  +2.58      255  |   +0.75  964 |   +1.83  304 |   +7.45  870 |  Bowling Green
 482  Vittoria Blasigh          =  +2.57      520  |   +2.17  303 |   +0.40 1213 |  +10.14  712 |  UCF
 483  Nylah Wilson              =  +2.57      222  |   +1.29  650 |   +1.28  540 |  +18.17  407 |  West Virginia
 484  Callin Hake               =  +2.57      326  |   +1.70  445 |   +0.87  825 |  +18.62  388 |  Oklahoma St.
 485  Elisa Mevius              =  +2.56      377  |   +2.07  335 |   +0.49 1132 |   +6.47  956 |  Green Bay
 486  Leah Philpotts            =  +2.55      228  |   -0.39 1931 |   +2.94   62 |  +11.74  635 |  Stony Brook
 487  Nyla Brooks               =  +2.54      449  |   +2.24  285 |   +0.30 1300 |  +13.09  585 |  North Carolina
 488  Zawadi Ogot               =  +2.53      247  |   +1.37  609 |   +1.17  605 |  +18.81  378 |  Fresno St.
 489  Caya Smith                =  +2.53      332  |   +1.61  491 |   +0.92  770 |  +25.98  204 |  Oklahoma
 490  Libby Hutton              =  +2.53      330  |   +2.68  193 |   -0.15 1769 |   +7.15  889 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Journey Houston           =  +2.53      244  |   +2.17  302 |   +0.35 1256 |  +20.33  334 |  Iowa
 492  Maggie Mendelson          =  +2.52      307  |   +0.61 1069 |   +1.91  280 |   +9.08  772 |  Pepperdine
 493  Daniah Trammell           =  +2.52      236  |   +0.86  884 |   +1.66  361 |  +16.19  465 |  Arkansas
 494  Dionna Gray               =  +2.52      223  |   -0.40 1941 |   +2.92   65 |  +14.44  524 |  Arizona
 495  Asha Sra                  =  +2.51      217  |   -0.11 1651 |   +2.62  103 |  +22.66  267 |  Tulane
 496  Kierra Merchant           =  +2.51      244  |   +0.66 1034 |   +1.85  299 |   +2.39 1303 |  UTSA
 497  Tayla Thomas              =  +2.50      237  |   +2.17  304 |   +0.33 1271 |  +26.51  186 |  Minnesota
 498  Kendall Bennett           =  +2.50      435  |   +1.80  415 |   +0.70  960 |   +1.04 1409 |  Binghamton
 499  Ja'Quoia Jones-Brown      =  +2.50      255  |   +1.97  368 |   +0.53 1092 |  +15.89  475 |  James Madison
 500  Skylar Forbes             =  +2.49      366  |   +2.37  256 |   +0.11 1504 |  +15.29  491 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Mary Ashley Stevenson     =  +2.48      354  |   +1.00  791 |   +1.49  428 |   +7.24  884 |  Columbia
 502  Alicia Newell             =  +2.48      374  |   +1.46  561 |   +1.02  696 |   +6.55  948 |  George Washington
 503  Alexia Bujold             =  +2.47      430  |   +1.55  518 |   +0.93  766 |   +2.03 1322 |  UAlbany
 504  Brittani Wells            =  +2.47      397  |   +1.47  554 |   +1.01  706 |  +17.08  444 |  Louisiana Tech
 505  Ashlyn Rean               =  +2.47      290  |   +0.92  842 |   +1.55  398 |  +17.91  412 |  Fresno St.
 506  Crystal Henderson         =  +2.47      473  |   +1.22  692 |   +1.26  555 |  +18.76  381 |  Texas St.
 507  Tiffany Barbosa           =  +2.47      178  |   +2.29  278 |   +0.18 1436 |  +14.57  520 |  Portland
 508  TaTianna Stovall          =  +2.47      279  |   +1.72  439 |   +0.75  918 |  +10.86  664 |  Chattanooga
 509  Jaya McClure              =  +2.46      107  |   +0.71  996 |   +1.75  332 |  +17.47  428 |  Miami (OH)
 510  Maddy Skorupski           =  +2.46      397  |   +2.55  218 |   -0.09 1703 |   +6.04  993 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Riley Weiss               =  +2.46      438  |   +2.52  225 |   -0.07 1677 |   +6.15  983 |  Columbia
 512  Saniyah Craig             =  +2.45      376  |   +1.86  394 |   +0.59 1053 |   +4.81 1099 |  Temple
 513  Aniah Smith               =  +2.44      220  |   +2.75  182 |   -0.31 1921 |   -0.37 1532 |  Jacksonville
 514  Niamya Holloway           =  +2.44      277  |   +0.41 1206 |   +2.03  238 |   +5.28 1056 |  Creighton
 515  Lauren Olsen              =  +2.43      356  |   +2.63  200 |   -0.20 1815 |   +8.18  818 |  California Baptist
 516  Kambree Taylor            =  +2.43      284  |   +0.92  836 |   +1.50  418 |  +18.26  403 |  BYU
 517  Carter McCray             =  +2.43      144  |   +1.79  419 |   +0.64 1005 |  +30.08  119 |  Michigan St.
 518  Alexa Kinas               =  +2.43      419  |   +0.73  981 |   +1.70  347 |  +17.06  446 |  Tulsa
 519  Lily Carmody              =  +2.42      455  |   +1.77  422 |   +0.65  991 |   +7.92  844 |  Northwestern
 520  Cassidy Geddes            =  +2.42      289  |   +0.10 1451 |   +2.32  148 |   +7.99  836 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Shailyn Pinkney           =  +2.42      134  |   +0.22 1357 |   +2.20  176 |  +14.08  542 |  Seton Hall
 522  Sitaya Fagan              =  +2.42      213  |   +1.64  476 |   +0.78  895 |  +26.28  193 |  Southern California
 523  Destiny Thomas            =  +2.42      187  |   +2.78  176 |   -0.36 1970 |  +20.53  331 |  Murray St.
 524  Jillian Huerter           =  +2.42      312  |   +2.32  273 |   +0.10 1514 |  +12.96  591 |  Fairfield
 525  Sintija Aukštikalnytė     =  +2.41      208  |   +2.15  312 |   +0.26 1350 |  +15.57  483 |  Virginia
 526  Kylie Buckley             =  +2.41      237  |   +1.26  668 |   +1.15  611 |  +10.73  676 |  St. Bonaventure
 527  Jacy Weisbrod             =  +2.41      163  |   +1.44  569 |   +0.97  735 |  +26.55  184 |  Butler
 528  Tiara Thompson            =  +2.40      191  |   +0.38 1232 |   +2.02  241 |  +15.44  487 |  UNCW
 529  Knisha Godfrey            =  +2.39      234  |   +1.24  678 |   +1.15  617 |  +24.88  215 |  Ole Miss
 530  Sophie Swanson            =  +2.39      367  |   +2.25  283 |   +0.14 1480 |   +7.39  877 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jasmine Bascoe            =  +2.39      463  |   +1.89  389 |   +0.49 1123 |   +1.74 1345 |  Villanova
 532  Mya Pauldo                =  +2.38      279  |   +0.20 1376 |   +2.19  181 |  +22.46  273 |  Rutgers
 533  Alisha Peavy              =  +2.38      312  |   +1.31  637 |   +1.06  670 |  +17.43  430 |  Tulsa
 534  Meadow Roland             =  +2.38      249  |   +1.14  721 |   +1.24  561 |   +2.54 1289 |  UNLV
 535  Jaida Civil               =  +2.38      326  |   +1.35  613 |   +1.02  695 |  +20.67  325 |  Ole Miss
 536  Lucía Martínez López      =  +2.37      203  |   +1.05  762 |   +1.32  509 |  +13.54  563 |  Miami (OH)
 537  Grace Kingery             =  +2.37      437  |   +0.98  798 |   +1.39  472 |   -2.14 1683 |  Ball St.
 538  Blanca Thomas             =  +2.37      208  |   +0.92  838 |   +1.45  446 |  +17.04  447 |  North Carolina
 539  Lauryn Madsen             =  +2.37      293  |   +1.08  744 |   +1.29  528 |   +7.04  900 |  UC Irvine
 540  Jordan Hunter             =  +2.37      324  |   +1.06  760 |   +1.31  513 |   +6.98  913 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Julia Coleman             =  +2.37      353  |   +2.14  313 |   +0.22 1386 |  +11.93  626 |  UIC
 542  Nadia Moore               =  +2.36      395  |   +1.40  594 |   +0.96  745 |   +8.08  827 |  Duquesne
 543  Kaylah Turner             =  +2.35      402  |   +2.39  246 |   -0.04 1652 |   +3.89 1166 |  Temple
 544  Jianna Morris             =  +2.35      417  |   +2.73  186 |   -0.39 1990 |  +11.49  644 |  Arkansas
 545  Jaeden Pratt              =  +2.34      275  |   +1.09  736 |   +1.25  559 |  +15.95  473 |  Illinois St.
 546  S'Mya Nichols             =  +2.34      399  |   +1.42  582 |   +0.92  771 |   +8.33  807 |  Kansas
 547  McKenzie Mathurin         =  +2.34      442  |   +3.39  100 |   -1.05 2590 |  +11.60  638 |  Missouri
 548  Candy Edokpaigbe          =  +2.34      424  |   +0.53 1127 |   +1.81  307 |   +8.13  821 |  San Francisco
 549  Maya Anderson             =  +2.33      138  |   +0.37 1244 |   +1.97  261 |  +27.41  171 |  Ole Miss
 550  Amor Harris               =  +2.33      206  |   +1.16  716 |   +1.17  603 |  +10.88  662 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Rachel Thatcher           =  +2.32      376  |   +1.60  494 |   +0.72  949 |   +8.82  789 |  Penn
 552  Ashlinn James             =  +2.32      166  |   +1.42  580 |   +0.89  798 |  +26.29  192 |  Indiana
 553  Kendall Alexander         =  +2.31      134  |   -0.68 2168 |   +2.98   55 |   -2.20 1690 |  N.C. Central
 554  Danielle Osho             =  +2.30      324  |   +1.19  702 |   +1.11  642 |   +9.81  732 |  Auburn
 555  Brooke Coffey             =  +2.30      133  |   +0.32 1283 |   +1.97  260 |  +37.90   37 |  Alabama
 556  Hannah Wickstrom          =  +2.30      445  |   +1.90  385 |   +0.40 1214 |   +8.65  798 |  Purdue
 557  Jessica Peterson          =  +2.29      337  |   +0.46 1173 |   +1.83  303 |   +9.64  740 |  Auburn
 558  Kate Novik                =  +2.28      316  |   +0.59 1082 |   +1.69  351 |  +14.43  527 |  South Fla.
 559  Saniya Burks              =  +2.28      419  |   +1.47  553 |   +0.82  861 |  +18.98  370 |  Texas St.
 560  Riley Grohman             =  +2.28      228  |   +1.34  623 |   +0.94  758 |  +15.96  472 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Clarence Djuela           =  +2.28      104  |   +0.66 1033 |   +1.62  376 |  +22.65  268 |  Georgetown
 562  Peyton Gerdes             =  +2.27      365  |   +1.09  737 |   +1.18  599 |   +9.51  749 |  High Point
 563  LA Sneed                  =  +2.27      218  |   +2.02  353 |   +0.25 1356 |  +25.49  210 |  Oklahoma St.
 564  Ella Weaver               =  +2.26      311  |   +0.71  989 |   +1.55  400 |   +5.12 1068 |  Toledo
 565  Heather Baymon            =  +2.26      319  |   +2.13  316 |   +0.13 1485 |   -0.00 1505 |  Northern Colo.
 566  Thalia Shepard            =  +2.25      278  |   +0.20 1380 |   +2.06  228 |   +3.68 1184 |  Towson
 567  Eva Ruse                  =  +2.25      391  |   +2.06  338 |   +0.19 1426 |   +6.13  986 |  San Diego
 568  Trynce Taylor             =  +2.25      236  |   -0.22 1767 |   +2.47  121 |  +15.82  476 |  James Madison
 569  Mackenzie Pettinelli      =  +2.24      295  |   +1.26  664 |   +0.98  729 |   +9.22  764 |  St. Bonaventure
 570  Alexis Bordas             =  +2.24      121  |   +0.81  917 |   +1.44  449 |  +29.19  138 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Blair Baugus              =  +2.24      483  |   +0.59 1078 |   +1.65  366 |   +3.45 1206 |  Middle Tenn.
 572  Marley Bell               =  +2.24      182  |   +1.74  430 |   +0.49 1121 |   +6.50  951 |  Bethune-Cookman
 573  Tyreona Sibley            =  +2.24      229  |   +1.24  684 |   +1.00  713 |  +19.64  350 |  Georgia
 574  Kennedy Austin            =  +2.24      270  |   +1.46  558 |   +0.77  899 |   +9.69  739 |  UMBC
 575  Ella Johnson              =  +2.23      208  |   -0.87 2322 |   +3.10   48 |   +7.67  860 |  Montana St.
 576  Logyn Greer               =  +2.23      321  |   +1.17  711 |   +1.06  676 |  +12.83  593 |  Colorado
 577  Jayda Brown               =  +2.23      283  |   +0.15 1419 |   +2.09  216 |  +20.99  314 |  Tulane
 578  Ciara Byars               =  +2.22      102  |   +1.18  708 |   +1.05  684 |  +40.80   25 |  Michigan
 579  Edessa Noyan              =  +2.22      152  |   +2.24  288 |   -0.02 1622 |  +31.35  100 |  Nebraska
 580  Sa'Myah Smith             =  +2.21      292  |   +1.62  486 |   +0.59 1050 |  +22.80  264 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  JBionna Robinson          =  +2.21      120  |   +0.03 1519 |   +2.18  183 |  +17.49  427 |  Georgetown
 582  Anna Shreeve              =  +2.21      257  |   -0.55 2067 |   +2.76   82 |   +7.24  885 |  Utah Valley
 583  Charnelle Hoof            =  +2.21      283  |   +0.04 1510 |   +2.17  189 |   +2.84 1259 |  Nicholls
 584  Lilli Onnela              =  +2.21      308  |   +0.71  992 |   +1.50  421 |   +2.51 1294 |  Davidson
 585  Brooke Bender             =  +2.21      119  |   +0.78  937 |   +1.43  453 |  +13.81  554 |  Villanova
 586  Milena Lund               =  +2.20      192  |   +1.70  446 |   +0.50 1115 |  +10.05  714 |  UMass Lowell
 587  Cristina Parrella         =  +2.20      140  |   +0.58 1090 |   +1.62  375 |  +13.65  559 |  Princeton
 588  Destiny Agubata           =  +2.20      456  |   +1.89  387 |   +0.30 1296 |   +6.05  992 |  Georgetown
 589  Marisa Frost              =  +2.20      355  |   +2.52  226 |   -0.32 1931 |   +1.87 1332 |  North Dakota St.
 590  Ebele Mbagwu              =  +2.19      105  |   +1.09  740 |   +1.11  644 |  +11.78  633 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Camryn Runner             =  +2.19      390  |   +1.83  404 |   +0.36 1249 |  +14.31  531 |  Colorado St.
 592  Aurora Sørbye             =  +2.19      362  |   +2.88  155 |   -0.70 2274 |   +9.84  728 |  Wake Forest
 593  Chrysta Narcisse          =  +2.18      353  |   +0.05 1503 |   +2.13  205 |  +10.49  690 |  Southern Miss.
 594  Brooke Walker             =  +2.18      156  |   +1.40  595 |   +0.78  888 |  +20.11  339 |  Colorado
 595  Julianna LaMendola        =  +2.18      322  |   +1.69  452 |   +0.49 1127 |   +8.91  779 |  Miami (OH)
 596  Divine Dibula             =  +2.18      252  |   +1.48  544 |   +0.70  964 |   +9.72  734 |  Monmouth
 597  Delaney Gibb              =  +2.18      325  |   +1.79  420 |   +0.39 1218 |  +17.13  442 |  BYU
 598  Vivian Iwuchukwu          =  +2.17      360  |   +2.46  237 |   -0.29 1903 |  +12.48  607 |  Florida
 599  Amandine Amorich          =  +2.17      201  |   +0.14 1425 |   +2.03  239 |   +3.65 1187 |  Loyola Maryland
 600  Emily McDonald            =  +2.16      206  |   +1.77  423 |   +0.39 1217 |  +31.73   95 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Trystan James             =  +2.16      286  |   +2.59  214 |   -0.43 2038 |   +2.35 1305 |  UNLV
 602  Aniah Alexis              =  +2.16      417  |   +0.23 1349 |   +1.93  270 |  +14.46  523 |  Rice
 603  Latazia Williamson        =  +2.15      291  |   +1.19  703 |   +0.96  747 |   +7.79  853 |  South Dakota
 604  Emily McElmurry           =  +2.15      315  |   +1.66  467 |   +0.48 1134 |   +9.41  756 |  Eastern Wash.
 605  Brooklynn Renn            =  +2.14      264  |   +1.25  672 |   +0.89  805 |  +10.64  684 |  Kansas
 606  Mariam Traore             =  +2.13      167  |   +2.21  294 |   -0.07 1684 |  +21.84  285 |  BYU
 607  Tahys Da Silva            =  +2.13      300  |   +0.70 1001 |   +1.43  451 |  +13.05  588 |  Texas Tech
 608  Meghan Schultz            =  +2.13      212  |   +0.19 1387 |   +1.93  269 |   +9.63  741 |  Green Bay
 609  Olivia Anderson           =  +2.13      179  |   +0.59 1081 |   +1.54  405 |  +13.34  572 |  UC Santa Barbara
 610  Aaliyah Blanchard         =  +2.12      425  |   +0.85  890 |   +1.27  546 |   +3.01 1243 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Alancia Ramsey            =  +2.12      290  |   +1.48  545 |   +0.63 1013 |  +22.18  276 |  Pittsburgh
 612  Mallory Heyer             =  +2.12      357  |   +2.14  314 |   -0.03 1635 |  +13.32  577 |  Oregon
 613  Gabby Spink               =  +2.12      270  |   +0.60 1075 |   +1.52  411 |   +6.21  979 |  Saint Louis
 614  McKenna Murphy            =  +2.11      351  |   +1.44  570 |   +0.68  976 |  +15.06  501 |  Colorado St.
 615  Kyra Bruyndoncx           =  +2.11      343  |   +1.07  755 |   +1.05  683 |   +4.05 1152 |  Davidson
 616  Brooke Zartman            =  +2.11      173  |   -0.03 1575 |   +2.15  201 |  +17.50  426 |  Miami (OH)
 617  Heidi Williams            =  +2.11      347  |   +1.07  754 |   +1.04  688 |   +7.73  857 |  UMBC
 618  Olivia Johnston           =  +2.11      246  |   +0.17 1403 |   +1.94  267 |   +3.93 1164 |  Lehigh
 619  Olivia Jones              =  +2.09      363  |   +1.24  677 |   +0.85  842 |  +26.64  182 |  Vanderbilt
 620  Aina Cargol               =  +2.09      441  |   +0.77  952 |   +1.32  507 |   +8.01  834 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Key Roseby                =  +2.08      424  |   +2.12  322 |   -0.04 1647 |  +10.84  672 |  UCF
 622  Taylor Henderson          =  +2.08      405  |   +1.98  362 |   +0.09 1521 |   +8.21  816 |  Purdue
 623  Lulu Twidale              =  +2.07      394  |   +1.60  497 |   +0.48 1141 |  +14.75  510 |  California
 624  Sharni Reisinger          =  +2.07      312  |   +0.25 1337 |   +1.82  305 |   +6.72  936 |  Davidson
 625  McKynnlie Dalan           =  +2.07      194  |   +1.33  627 |   +0.74  928 |   +9.07  773 |  Gonzaga
 626  Johanna Potter            =  +2.07      218  |   -0.01 1556 |   +2.08  219 |   +9.86  726 |  Stony Brook
 627  Sophie Glancey            =  +2.07      369  |   +2.34  269 |   -0.27 1881 |   +2.60 1283 |  Santa Clara
 628  Ines Garcia Monje         =  +2.06      205  |   +0.59 1086 |   +1.48  433 |   +9.14  769 |  Davidson
 629  Alana Reddy               =  +2.06      245  |   +0.17 1398 |   +1.89  288 |   +2.35 1306 |  Lehigh
 630  Caitlin Staley            =  +2.06      137  |   +1.21  695 |   +0.85  836 |  +34.09   70 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Laura Vilcinskas          =  +2.06      142  |   +1.70  449 |   +0.36 1246 |  +32.66   83 |  TCU
 632  Haven Ford                =  +2.05      406  |   +2.98  140 |   -0.93 2496 |  +12.57  604 |  Murray St.
 633  BO.FROST                  =  +2.05      107  |   +0.87  872 |   +1.18  596 |  +20.66  327 |  Georgetown
 634  Martina Anyango           =  +2.05      250  |   +1.35  619 |   +0.71  957 |  +13.76  557 |  Texas Tech
 635  Nastja Claessens          =  +2.05      480  |   +0.15 1413 |   +1.90  284 |  +13.96  548 |  Kansas St.
 636  Katie Reed                =  +2.04      197  |   +1.71  442 |   +0.33 1273 |  +19.63  351 |  Murray St.
 637  Amiya Joyner              =  +2.03      192  |   +1.70  444 |   +0.33 1266 |  +28.63  144 |  Louisville
 638  Mya Moore                 =  +2.03      361  |   +1.30  645 |   +0.74  933 |   +2.85 1257 |  Creighton
 639  Sarah Owona               =  +2.03      346  |   +0.91  846 |   +1.12  630 |   +9.41  757 |  Chattanooga
 640  Alyse Aby                 =  +2.03      236  |   +0.02 1530 |   +2.01  252 |  +10.21  706 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Dee Alexander             =  +2.02      263  |   +1.94  375 |   +0.09 1528 |   +8.94  778 |  Cincinnati
 642  Leah Brooks               =  +2.02      201  |   +0.83  908 |   +1.19  587 |  +30.57  110 |  Alabama
 643  Lauren Whittaker          =  +2.02      352  |   +0.94  827 |   +1.08  658 |   +3.99 1156 |  Gonzaga
 644  Ja'Kahla Craft            =  +2.02      405  |   +1.02  781 |   +1.00  712 |   +4.53 1120 |  Seton Hall
 645  Hailey Adams              =  +2.02      417  |   -0.23 1774 |   +2.25  162 |  +13.64  560 |  Rice
 646  Alyssa Ervin              =  +2.02      365  |   +1.49  542 |   +0.52 1099 |  +11.49  645 |  Furman
 647  Koko Akridge              =  +2.02      358  |   -0.03 1578 |   +2.05  233 |   +7.60  863 |  Sacramento St.
 648  Nyadieng Yiech            =  +2.02      372  |   +1.66  468 |   +0.36 1253 |   +6.18  982 |  Grand Canyon
 649  Amy Terrian               =  +2.01      245  |   +0.34 1260 |   +1.66  359 |  +23.02  258 |  Michigan St.
 650  Natasa Tausova            =  +2.01      258  |   +2.08  332 |   -0.07 1683 |  +10.02  716 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Sarah Taub                =  +2.00      156  |   -0.29 1833 |   +2.29  153 |   +2.60 1282 |  McNeese
 652  Maggie Warpus             =  +2.00      238  |   +0.81  916 |   +1.19  589 |   +8.19  817 |  Oregon St.
 653  Ella Uriarte              =  +2.00      340  |   +0.94  829 |   +1.06  675 |  +13.48  566 |  Idaho
 654  Alexis Black              =  +1.99      109  |   +0.57 1097 |   +1.42  454 |  +20.23  337 |  Fordham
 655  Tutu Clayton              =  +1.98      382  |   +1.35  614 |   +0.63 1017 |  +10.52  689 |  UIC
 656  Lilly Williams            =  +1.98      122  |   +1.01  782 |   +0.97  741 |  +29.64  127 |  Michigan St.
 657  Amber Tretter             =  +1.98      290  |   +1.05  763 |   +0.92  768 |   +9.85  727 |  Miami (OH)
 658  Baylee Lowder             =  +1.97      179  |   +1.26  666 |   +0.71  953 |   +4.22 1139 |  Coastal Carolina
 659  Maya Braxton-Young        =  +1.96      331  |   +0.91  849 |   +1.05  680 |   +7.91  845 |  New Hampshire
 660  Divine Bourrage           =  +1.96      150  |   +1.10  732 |   +0.86  833 |  +35.22   57 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Imani Lester              =  +1.95      211  |   +0.30 1297 |   +1.65  365 |  +21.77  286 |  Rutgers
 662  Gina Davorija             =  +1.95      413  |   +3.44   94 |   -1.49 2840 |   +6.56  946 |  DePaul
 663  Gabby Grantham-Medley     =  +1.95      338  |   +1.92  380 |   +0.02 1582 |   +6.13  985 |  Duquesne
 664  LaNae' Corbett            =  +1.94      269  |   -0.55 2068 |   +2.50  117 |   +8.09  826 |  Elon
 665  McKayla Hosley            =  +1.94      209  |   +1.41  586 |   +0.53 1095 |   +1.72 1348 |  Longwood
 666  Averie Lower              =  +1.93      190  |   +1.57  504 |   +0.36 1243 |  +23.43  247 |  Arizona St.
 667  Natassja Kolff            =  +1.93      100  |   +0.30 1304 |   +1.63  371 |  +32.65   84 |  Rutgers
 668  Aubrey Shaw               =  +1.93      186  |   +0.17 1402 |   +1.76  325 |   +8.87  785 |  Harvard
 669  Abigail Wright            =  +1.93      373  |   +0.93  835 |   +1.00  711 |   +4.65 1112 |  Harvard
 670  Taylor Wilson             =  +1.92      292  |   +0.59 1084 |   +1.34  503 |   +4.90 1090 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  La'Nya Foster             =  +1.92      347  |   +2.41  241 |   -0.49 2100 |   +7.03  904 |  Georgia Tech
 672  Avery Wagner              =  +1.92      357  |   +0.41 1205 |   +1.52  413 |   +3.49 1201 |  Purdue Fort Wayne
 673  Quanirah Montague         =  +1.92      237  |   +0.55 1114 |   +1.37  482 |   +9.09  771 |  Auburn
 674  Natalya Hodge             =  +1.92      295  |   +0.43 1193 |   +1.49  429 |  +13.88  550 |  Missouri
 675  Elena Alvarez Castellanos =  +1.92      319  |   +0.61 1067 |   +1.30  516 |   +5.25 1058 |  Davidson
 676  Chloe Spreen              =  +1.92      161  |   +0.65 1038 |   +1.26  552 |  +13.02  589 |  Illinois St.
 677  Rebecca Donnelly          =  +1.92      342  |   +1.92  381 |   -0.00 1607 |   +2.13 1315 |  UC Davis
 678  Dyani Ananiev             =  +1.91      316  |   +1.75  429 |   +0.16 1456 |   +7.92  843 |  Portland
 679  Tyi Skinner               =  +1.91      304  |   +0.90  855 |   +1.01  702 |  +14.82  506 |  Syracuse
 680  Zoe Brooks                =  +1.91      337  |   +1.17  715 |   +0.74  926 |   +9.18  766 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Caitlyn Kramer            =  +1.91      299  |   +1.03  773 |   +0.88  816 |   +2.65 1279 |  Brown
 682  Kyndal Walker             =  +1.91      218  |   +0.75  961 |   +1.15  613 |   +0.14 1496 |  Georgia Tech
 683  Erin Martin               =  +1.91      112  |   -0.10 1644 |   +2.01  251 |   -6.76 2077 |  Tennessee St.
 684  Natalia Martinez          =  +1.90      450  |   +0.85  885 |   +1.05  682 |   +5.90 1002 |  San Diego St.
 685  Shelley Duchemin          =  +1.90      211  |   +0.12 1440 |   +1.79  318 |   +3.21 1230 |  Seattle U
 686  Allie Turner              =  +1.89      418  |   +0.69 1011 |   +1.20  583 |   +3.48 1203 |  Gonzaga
 687  Lilly Taulelei            =  +1.89      228  |   +0.93  834 |   +0.97  740 |  +17.31  436 |  Rice
 688  Bella Flemings            =  +1.88      274  |   +0.35 1253 |   +1.53  409 |   +7.16  888 |  Duke
 689  Florence Dallow           =  +1.88      251  |   +1.46  559 |   +0.41 1195 |  +11.30  653 |  Portland
 690  Alyssa Jackson            =  +1.87      254  |   +1.15  717 |   +0.72  946 |   +9.47  750 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Dally Moreno              =  +1.87      170  |   +1.06  759 |   +0.81  866 |   +5.47 1035 |  Howard
 692  JaNyla Bush               =  +1.87      272  |   -0.02 1565 |   +1.89  289 |   +7.46  869 |  Missouri St.
 693  Miriley Simon             =  +1.87      275  |   +1.17  714 |   +0.70  962 |   +3.25 1226 |  North Dakota St.
 694  Amaya Stewart             =  +1.86      293  |   +1.68  458 |   +0.19 1427 |  +14.67  515 |  Rhode Island
 695  Michaela Fairwell         =  +1.86      154  |   +1.89  390 |   -0.03 1638 |  +12.78  594 |  UC San Diego
 696  Lauren Jacobs             =  +1.86      198  |   +0.94  832 |   +0.93  765 |  +22.83  262 |  Ole Miss
 697  Ashley Redd               =  +1.86      234  |   -0.34 1873 |   +2.20  178 |   +3.12 1236 |  Binghamton
 698  Lea Bartelme              =  +1.85      270  |   +0.76  959 |   +1.10  650 |  +15.60  482 |  Maryland
 699  Gift Ezekiel              =  +1.85      137  |   +1.27  660 |   +0.58 1057 |  +23.08  256 |  Iowa St.
 700  Lara Alonso               =  +1.85      260  |   +0.07 1487 |   +1.78  319 |   +6.74  934 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Esmeralda Enriquez        =  +1.85      414  |   +1.32  630 |   +0.52 1097 |  +10.42  698 |  Houston
 702  Jalynn Bristow            =  +1.84      398  |   +0.46 1171 |   +1.39  474 |  +10.62  685 |  Texas Tech
 703  Macie Mays                =  +1.84      305  |   +0.63 1056 |   +1.22  575 |   +7.86  848 |  Missouri St.
 704  Tabitha Betson            =  +1.84      194  |   +0.88  871 |   +0.97  739 |  +27.71  160 |  Michigan St.
 705  Sophia Gregory            =  +1.84      276  |   -0.15 1689 |   +1.99  257 |   -0.65 1559 |  Liberty
 706  Zania Socka-Nguemen       =  +1.83      290  |   +0.80  920 |   +1.03  691 |  +19.85  344 |  Indiana
 707  Raegan McCowan            =  +1.83      440  |   +2.68  192 |   -0.85 2427 |   +8.55  802 |  Houston
 708  Ana Pinheiro              =  +1.83      290  |   +0.67 1027 |   +1.16  607 |  +14.70  512 |  Idaho
 709  Amber Bullard             =  +1.82      269  |   +0.71  997 |   +1.12  633 |   +8.82  788 |  Cincinnati
 710  Kate Hollifield           =  +1.82      296  |   +1.30  647 |   +0.53 1094 |  +10.18  709 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Oshauna Holland           =  +1.82      321  |   +2.52  224 |   -0.70 2286 |   +7.21  886 |  Wake Forest
 712  Karina Bystry             =  +1.82      234  |   +0.79  933 |   +1.03  692 |  +21.34  298 |  Butler
 713  Keiara Curtis             =  +1.81      224  |   +1.69  455 |   +0.13 1489 |   +1.71 1349 |  New Mexico
 714  Erica Moon                =  +1.81      339  |   +0.59 1083 |   +1.23  568 |   +4.75 1106 |  Georgia Tech
 715  Skylar Jones              =  +1.81      252  |   +2.03  350 |   -0.22 1837 |  +21.13  308 |  Baylor
 716  Whitley Rogers            =  +1.81      311  |   +1.99  358 |   -0.19 1795 |  +10.40  700 |  Arkansas
 717  Addison Carr              =  +1.81      161  |   +0.40 1220 |   +1.41  459 |  +22.88  260 |  Texas St.
 718  Alyssa Sand               =  +1.80      278  |   +0.54 1121 |   +1.26  549 |   +4.71 1109 |  St. Thomas (MN)
 719  Lydia Ledford             =  +1.80      264  |   +0.45 1180 |   +1.35  494 |  +10.03  715 |  Chattanooga
 720  Alyssa Berry              =  +1.79      215  |   +1.46  555 |   +0.33 1268 |   +5.96  999 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kayla King                =  +1.79      180  |   +0.86  880 |   +0.93  763 |  +14.62  516 |  Houston
 722  Lana McCarthy             =  +1.79      246  |   +1.28  656 |   +0.51 1108 |  +15.45  486 |  Fairfield
 723  Caitlyn Martin            =  +1.79      201  |   -0.12 1670 |   +1.92  278 |  +13.58  562 |  Fordham
 724  Ella Riggs                =  +1.79      194  |   +0.79  935 |   +1.00  710 |   -5.66 1997 |  Oakland
 725  Grace Ndubueze            =  +1.79      128  |   +0.07 1482 |   +1.72  342 |  +23.11  254 |  Mississippi St.
 726  Gracie Grzesk             =  +1.79      184  |   +2.46  238 |   -0.67 2257 |   +8.25  814 |  Green Bay
 727  Neleigh Gessert           =  +1.79      259  |   +1.07  752 |   +0.72  951 |   +4.09 1150 |  Creighton
 728  Kaniya Boyd               =  +1.78      370  |   +0.55 1108 |   +1.24  562 |   +6.90  922 |  Texas A&M
 729  Sarah Rambus              =  +1.78      321  |   +1.01  787 |   +0.77  898 |  +14.21  536 |  Syracuse
 730  Laylah Reese              =  +1.78      289  |   +0.03 1523 |   +1.75  334 |   -0.04 1508 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Ivana Krajina             =  +1.77      105  |   +0.29 1310 |   +1.48  431 |  +21.05  313 |  LMU (CA)
 732  Kayla Cooper              =  +1.77      414  |   +1.84  403 |   -0.07 1679 |   +8.51  803 |  Southern Ill.
 733  Adrianna Gonzalez         =  +1.77      392  |   +1.57  507 |   +0.20 1412 |   +4.46 1126 |  Iona
 734  Dionne Madjo              =  +1.77      261  |   +1.21  694 |   +0.56 1078 |   +9.89  723 |  San Diego St.
 735  Grace Slaughter           =  +1.77      482  |   +2.54  220 |   -0.77 2350 |   +9.92  720 |  Missouri
 736  Izzie Harms               =  +1.77      142  |   -0.01 1555 |   +1.77  323 |  +12.77  596 |  Boise St.
 737  Kinley Asp                =  +1.76      405  |   +1.34  621 |   +0.42 1188 |   +3.09 1238 |  Marquette
 738  Inia Jones                =  +1.76      262  |   +1.96  371 |   -0.20 1817 |   +5.07 1075 |  Bradley
 739  Aimee Michel              =  +1.76      392  |   +1.41  589 |   +0.35 1261 |   +9.89  724 |  New Mexico St.
 740  Kathy Kersaint            =  +1.75      334  |   +0.49 1155 |   +1.26  550 |   +8.74  793 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Elli Guiney               =  +1.75      401  |   +0.22 1356 |   +1.53  407 |   +5.46 1037 |  Pepperdine
 742  Mimi Thiero               =  +1.75      107  |   +0.63 1053 |   +1.12  631 |  +30.66  108 |  Maryland
 743  Fiona Madigan             =  +1.75      120  |   +0.55 1113 |   +1.20  584 |   +3.34 1215 |  NIU
 744  Gina Nikola Pirjak        =  +1.73      297  |   +0.15 1417 |   +1.58  391 |  +17.41  431 |  Tulsa
 745  Rhian Stokes              =  +1.73      163  |   -0.44 1968 |   +2.17  188 |   +3.66 1185 |  Saint Joseph's
 746  Dani Carnegie             =  +1.73      340  |   +1.26  663 |   +0.46 1156 |  +19.34  355 |  Iowa
 747  Ella Bobe                 =  +1.73      168  |   +1.65  470 |   +0.07 1544 |   -2.19 1689 |  Southern Ind.
 748  Elyn Bowers               =  +1.72      364  |   +1.91  382 |   -0.19 1804 |   +8.00  835 |  Eastern Wash.
 749  NYA.ROBERTSON             =  +1.72      226  |   +1.48  548 |   +0.24 1364 |  +23.77  238 |  Tennessee
 750  Laniah Wills              =  +1.71      201  |   +2.39  247 |   -0.68 2260 |  +21.75  287 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Kylee Fox                 =  +1.71      341  |   +2.24  286 |   -0.53 2136 |   +2.82 1263 |  Santa Clara
 752  Teryn Gardner             =  +1.71      344  |   +2.60  209 |   -0.89 2462 |   +3.64 1188 |  Gonzaga
 753  Vanessa McManus           =  +1.70      190  |   +1.38  606 |   +0.32 1278 |  +10.67  681 |  Monmouth
 754  Natalia Chavez            =  +1.70      165  |   +1.51  531 |   +0.18 1432 |  +15.75  478 |  Abilene Christian
 755  Alonya Waldon             =  +1.70      184  |   +2.05  346 |   -0.35 1956 |   +2.21 1311 |  North Florida
 756  Adriana Robles            =  +1.69      318  |   -0.22 1756 |   +1.91  281 |   -0.78 1569 |  UTSA
 757  Kendall Hendrix           =  +1.69      277  |   +0.32 1279 |   +1.37  486 |   -1.89 1661 |  Loyola Chicago
 758  Shannon Blacher           =  +1.69      272  |   +0.32 1293 |   +1.37  483 |   -3.83 1832 |  Southern Ind.
 759  Jelena Bulajic            =  +1.68      364  |   +1.63  484 |   +0.05 1558 |   +9.24  763 |  Purdue
 760  Tootie Lockett            =  +1.68      273  |   +1.08  749 |   +0.60 1038 |  +17.20  440 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Khia Miller               =  +1.68      448  |   +1.24  680 |   +0.44 1175 |   +6.00  996 |  Georgetown
 762  Trinity Moore             =  +1.67      312  |   +0.82  913 |   +0.86  831 |  +10.69  679 |  James Madison
 763  Juliann Woodard           =  +1.67      434  |   +0.70 1000 |   +0.97  737 |   +7.51  865 |  High Point
 764  Harmonie Ware             =  +1.67      195  |   +0.41 1202 |   +1.26  553 |  +18.07  409 |  Georgia
 765  Dani Ceseretti            =  +1.66      372  |   +2.17  309 |   -0.50 2108 |   +1.18 1391 |  Villanova
 766  Ashna Tambe               =  +1.66      101  |   +1.02  779 |   +0.64 1000 |  +14.17  537 |  Penn
 767  Ava Uhrich                =  +1.66      371  |   +1.10  731 |   +0.56 1075 |   +1.88 1330 |  Southern Utah
 768  Chelby Jordan             =  +1.66      359  |   +1.41  588 |   +0.25 1354 |   -6.46 2053 |  Belmont
 769  Deb Okechukwu             =  +1.66      104  |   +1.03  772 |   +0.62 1022 |  +15.24  496 |  Stony Brook
 770  Lala Woods                =  +1.65      171  |   +1.32  628 |   +0.33 1269 |   +6.98  911 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Evelina Otto              =  +1.65      201  |   +1.08  750 |   +0.58 1059 |  +13.85  551 |  Utah
 772  Jordana Codio             =  +1.65      252  |   -0.27 1809 |   +1.92  279 |  +17.76  418 |  Georgia
 773  Morgan Stewart            =  +1.65      319  |   +1.62  488 |   +0.03 1578 |  +13.28  579 |  Florida St.
 774  Aniss Tagayi              =  +1.64      305  |   +1.23  685 |   +0.41 1202 |   -1.57 1636 |  Ball St.
 775  Journee Hampton           =  +1.64      297  |   +0.36 1247 |   +1.28  538 |   +2.86 1256 |  UT Arlington
 776  Daniele Paunksnyte        =  +1.64      389  |   +1.39  599 |   +0.24 1359 |   +6.92  920 |  Boston College
 777  Jasmyn Cooper-Derba       =  +1.63      466  |   +2.33  272 |   -0.70 2281 |   +6.27  971 |  Northwestern
 778  Mahli Abdouch             =  +1.62      315  |   +0.90  854 |   +0.72  943 |   +0.64 1447 |  South Dakota St.
 779  Emilija Dakic             =  +1.62      140  |   +0.72  982 |   +0.90  792 |  +21.07  311 |  Iowa St.
 780  Ainaya Williams           =  +1.62      245  |   +0.13 1429 |   +1.49  427 |   +7.02  907 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kennedy Henry             =  +1.62      453  |   +2.29  276 |   -0.67 2251 |   +0.35 1474 |  Villanova
 782  Brianne Bailey            =  +1.62      144  |   +0.80  924 |   +0.82  858 |   +4.89 1091 |  Montana St.
 783  Safi Kolliegbo            =  +1.62      312  |   +0.89  862 |   +0.73  940 |   +1.78 1342 |  Delaware
 784  Theresa Hagans            =  +1.61      473  |   +0.03 1527 |   +1.59  387 |   +6.80  928 |  SMU
 785  Sinai Douglas             =  +1.61      229  |   +1.46  562 |   +0.15 1467 |   -1.63 1640 |  FGCU
 786  Mya Johnson               =  +1.61      106  |   +0.85  886 |   +0.75  913 |  +11.58  641 |  Bethune-Cookman
 787  Maya Aguilar              =  +1.61      245  |   +0.72  985 |   +0.88  808 |   -4.14 1858 |  Mercyhurst
 788  Taija Sta. Maria          =  +1.61      341  |   +0.32 1289 |   +1.29  525 |   +6.38  962 |  Pepperdine
 789  Lilah Moore               =  +1.60      195  |   +0.02 1531 |   +1.58  390 |   +0.06 1500 |  Northern Colo.
 790  Harissoum Coulibaly       =  +1.60      261  |   +0.68 1023 |   +0.93  767 |  +19.54  352 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kam Herring               =  +1.60      125  |   +1.32  634 |   +0.28 1325 |  +13.82  553 |  Marquette
 792  Bryn Martin               =  +1.60      131  |   +0.87  874 |   +0.73  937 |  +22.70  266 |  Ohio St.
 793  Athena Tomlinson          =  +1.60      441  |   +0.59 1080 |   +1.01  704 |   +7.06  897 |  Boston College
 794  Cyanne Coe                =  +1.60      232  |   -0.34 1878 |   +1.94  266 |  +10.87  663 |  Fairfield
 795  Kyla Hollier              =  +1.60      104  |   +0.75  962 |   +0.85  844 |  +18.43  395 |  Colorado St.
 796  Anna Liepina              =  +1.60      161  |   +0.83  904 |   +0.76  911 |  +22.16  277 |  Miami (FL)
 797  Kamie Ellis               =  +1.59      171  |   +1.67  462 |   -0.08 1687 |   +5.82 1008 |  Ohio
 798  Somto Okafor              =  +1.59      148  |   +0.51 1147 |   +1.08  655 |   +9.16  768 |  UCLA
 799  Alice Veilleux            =  +1.59      385  |   +1.74  433 |   -0.15 1764 |   -1.11 1594 |  Bradley
 800  Hannah Linthacum          =  +1.59      261  |   +1.24  682 |   +0.35 1258 |   +8.33  808 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Bella Toomey              =  +1.59      104  |   +0.18 1392 |   +1.41  465 |  +18.60  390 |  UNCW
 802  Teigh Yeast               =  +1.58      401  |   +0.12 1439 |   +1.46  439 |   +2.17 1313 |  Robert Morris
 803  Taliyah Logwood           =  +1.58      224  |   +1.25  675 |   +0.33 1270 |   +5.67 1020 |  Temple
 804  Aubrey Beckham            =  +1.57      306  |   -0.65 2151 |   +2.22  168 |  +16.79  453 |  Georgia
 805  Alyssa Koerkenmeier       =  +1.57      281  |   -0.35 1886 |   +1.92  274 |   +6.75  933 |  Saint Louis
 806  Mackenzie Shivers         =  +1.57      127  |   +0.70 1004 |   +0.87  819 |  +14.62  518 |  Oregon St.
 807  Kendall Carruthers        =  +1.57      247  |   +0.55 1109 |   +1.02  697 |   +3.21 1231 |  Toledo
 808  Jenessa Cotton            =  +1.57      142  |   -0.12 1663 |   +1.69  354 |  +11.50  643 |  Sacramento St.
 809  Michelle Ugwah            =  +1.56      225  |   -0.19 1730 |   +1.75  333 |   +8.15  819 |  Eastern Ky.
 810  Phoenix Stotijn           =  +1.56      309  |   +0.04 1507 |   +1.51  416 |   +8.94  777 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jadyn Atchison            =  +1.56      246  |   +1.63  481 |   -0.08 1686 |   -1.13 1597 |  App State
 812  Rachel Wirts              =  +1.55      111  |   +0.49 1161 |   +1.07  665 |   +6.30  969 |  Villanova
 813  Kloe Froebe               =  +1.55      393  |   +1.73  434 |   -0.19 1797 |  +13.90  549 |  Colorado St.
 814  Natalie Picton            =  +1.55      359  |   -0.00 1549 |   +1.55  399 |   +6.95  918 |  Sacramento St.
 815  Jaelynn Housey            =  +1.55      336  |   +0.64 1047 |   +0.91  790 |   +2.10 1318 |  Fla. Atlantic
 816  Aniya Hooker              =  +1.54      344  |   +1.69  454 |   -0.15 1757 |   +2.67 1275 |  Santa Clara
 817  Alayna Rocco              =  +1.54      174  |   +0.53 1126 |   +1.01  703 |   +7.40  875 |  Harvard
 818  Yohana Fami               =  +1.54      187  |   -1.01 2439 |   +2.55  110 |  +18.27  401 |  St. John's (NY)
 819  Lani Smallwood            =  +1.54      123  |   +0.52 1131 |   +1.01  701 |  +23.02  259 |  Mississippi St.
 820  Daejah Richmond           =  +1.54      337  |   +0.28 1315 |   +1.26  556 |   +7.48  866 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Gabby Casey               =  +1.53      362  |   +1.51  533 |   +0.02 1584 |   -0.36 1530 |  Saint Joseph's
 822  Laura Williams            =  +1.53      222  |   -0.38 1920 |   +1.91  282 |  +19.85  345 |  Southern California
 823  Anyla Herbert             =  +1.53      348  |   +1.08  743 |   +0.45 1166 |   +4.01 1155 |  Iona
 824  Caterina Piatti           =  +1.52      353  |   +1.99  360 |   -0.47 2073 |   +7.13  892 |  Virginia
 825  Natalie Wetzel            =  +1.52      211  |   +1.61  493 |   -0.09 1700 |  +21.25  304 |  Miami (FL)
 826  Mary Hollensteiner        =  +1.51      196  |   +0.26 1333 |   +1.25  558 |   +8.11  824 |  Harvard
 827  Emmy Ersdala              =  +1.50      102  |   +0.45 1178 |   +1.05  681 |   +9.19  765 |  UC Davis
 828  Amirah Anderson           =  +1.50      405  |   +2.01  355 |   -0.50 2110 |  +23.86  237 |  Alabama
 829  Joy Egbuna                =  +1.50      112  |   +1.03  774 |   +0.47 1151 |  +21.64  291 |  Florida St.
 830  Praise Egharevba          =  +1.50      153  |   +0.20 1371 |   +1.30  523 |   +5.09 1072 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Solenne Olenga            =  +1.49      259  |   +0.68 1017 |   +0.81  868 |   +0.94 1415 |  Lamar University
 832  London Weaver             =  +1.49      215  |   +0.28 1314 |   +1.21  580 |  +11.10  656 |  Chattanooga
 833  Janessa Kelley            =  +1.49      153  |   +0.22 1352 |   +1.27  547 |   -9.49 2265 |  Alabama A&M
 834  Magdalena Winter          =  +1.49      258  |   -0.51 2036 |   +2.00  253 |  +10.75  675 |  UIC
 835  Anne Bair                 =  +1.48      332  |   +1.56  512 |   -0.07 1681 |   +5.78 1011 |  George Washington
 836  Kaylinn Bethea            =  +1.48      242  |   +1.93  377 |   -0.45 2058 |   +1.14 1395 |  Saint Joseph's
 837  Hannah Kohn               =  +1.48      405  |   +2.09  329 |   -0.62 2207 |  +11.89  627 |  South Fla.
 838  Alaina Williams           =  +1.48      246  |   +0.85  889 |   +0.63 1021 |   +8.87  782 |  UMBC
 839  Jasleen Green             =  +1.48      335  |   +2.59  210 |   -1.12 2633 |   +7.03  905 |  Arizona
 840  Ella Wigal                =  +1.48      222  |   -1.02 2440 |   +2.49  119 |   -1.48 1627 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Anala Nelson              =  +1.48      319  |   +0.37 1243 |   +1.11  643 |   +7.07  896 |  ETSU
 842  Orlagh Gormley            =  +1.47      430  |   +1.29  652 |   +0.19 1421 |   -3.78 1825 |  Providence
 843  Louis Volker              =  +1.47      444  |   +1.27  658 |   +0.20 1411 |   +6.21  978 |  DePaul
 844  Savannah Curry            =  +1.47      250  |   +0.62 1064 |   +0.85  838 |  +13.38  570 |  South Fla.
 845  Camryn Tade               =  +1.47      337  |   +1.17  712 |   +0.29 1314 |   +3.94 1162 |  Army West Point
 846  Raiane Dos Santos         =  +1.46      175  |   +0.87  879 |   +0.60 1040 |   +7.14  891 |  Stony Brook
 847  Gia Vukona                =  +1.46      142  |   +0.57 1093 |   +0.89  801 |   +5.53 1028 |  Idaho St.
 848  Hayleigh Breland          =  +1.46      435  |   +1.40  593 |   +0.06 1554 |   +7.81  851 |  Southern Miss.
 849  Joanie Quinn              =  +1.46      324  |   +0.46 1170 |   +1.00  717 |   -1.71 1650 |  La Salle
 850  Daniela López             =  +1.46      322  |   -0.13 1679 |   +1.59  388 |   +5.86 1005 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Natalie Fox               =  +1.45      232  |   -0.11 1656 |   +1.56  396 |   +6.67  937 |  William & Mary
 852  Brooklynn Haywood         =  +1.45      311  |   +0.88  865 |   +0.57 1068 |  +10.58  687 |  Oregon
 853  Jamisyn Stinson           =  +1.45      251  |   +2.07  336 |   -0.62 2220 |   -0.78 1570 |  North Florida
 854  Vivien Nejašmić           =  +1.44      289  |   -0.58 2094 |   +2.02  247 |   +0.50 1458 |  La Salle
 855  Idara Udo                 =  +1.44      290  |   -0.12 1671 |   +1.56  395 |   -1.35 1612 |  UTSA
 856  Nicole Ogun               =  +1.44      349  |   +0.62 1061 |   +0.82  862 |   -7.15 2107 |  Utah St.
 857  Kyla Abraham              =  +1.43      137  |   +0.25 1338 |   +1.18  594 |  +26.20  196 |  Baylor
 858  McKinley Willardson       =  +1.43      233  |   -0.73 2218 |   +2.16  190 |   +7.78  854 |  California Baptist
 859  Lucia France              =  +1.43      189  |   +1.01  790 |   +0.42 1185 |   +9.03  775 |  ETSU
 860  Nasi Simmons              =  +1.42      188  |   +0.56 1104 |   +0.87  827 |   +7.41  873 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Sofia Munoz               =  +1.42      184  |   +1.08  742 |   +0.34 1264 |   +9.13  770 |  Georgia Tech
 862  Ava Schmidt               =  +1.42      109  |   +0.79  926 |   +0.62 1028 |  +16.40  461 |  Santa Clara
 863  Ariel Little              =  +1.41      261  |   +0.40 1221 |   +1.02  699 |   +7.99  837 |  Stony Brook
 864  Julia Dalan               =  +1.41      250  |   +0.47 1165 |   +0.94  754 |  +11.20  654 |  Portland
 865  Desrae Kyles              =  +1.41      225  |   +0.61 1070 |   +0.80  874 |  +17.54  423 |  Ole Miss
 866  Emily Eadie               =  +1.41      222  |   +0.70  999 |   +0.71  958 |   +6.58  943 |  Princeton
 867  Payton Muma               =  +1.41      205  |   +1.53  524 |   -0.12 1737 |   -6.32 2041 |  Wyoming
 868  Kamora Pruitt             =  +1.41      255  |   -0.10 1646 |   +1.51  417 |   +9.18  767 |  NC State
 869  Landon Forbes             =  +1.40      210  |   +0.78  936 |   +0.62 1032 |   +8.86  786 |  Missouri St.
 870  Lucile Jerome             =  +1.40      415  |   +2.00  356 |   -0.60 2198 |   +3.76 1178 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Kailyn Fields             =  +1.40      287  |   +0.76  960 |   +0.64  998 |   -2.09 1681 |  Radford
 872  Stephanie Okechukwu       =  +1.39      209  |   +0.31 1295 |   +1.08  656 |  +14.13  540 |  Texas Tech
 873  Savi Mi                   =  +1.39      190  |   +1.56  510 |   -0.17 1781 |  +10.14  711 |  San Francisco
 874  Nicole Torresani          =  +1.39      408  |   +0.22 1355 |   +1.17  602 |   +7.27  882 |  VCU
 875  Chloe Dix                 =  +1.39      154  |   +0.92  845 |   +0.47 1148 |   +7.06  898 |  Columbia
 876  Jada Kendrick             =  +1.39      231  |   -1.43 2714 |   +2.82   75 |   +2.57 1287 |  Howard
 877  Eva Agba                  =  +1.39      270  |   +0.45 1175 |   +0.94  761 |  +11.37  650 |  New Mexico St.
 878  Sylvie Jackson            =  +1.39      123  |   +0.07 1488 |   +1.32  508 |   +9.25  761 |  Davidson
 879  Ashley Singhateh          =  +1.39      430  |   +1.31  641 |   +0.08 1537 |   -2.14 1684 |  Indiana St.
 880  Dymonique Maxie           =  +1.38      289  |   +0.79  932 |   +0.59 1041 |   +4.49 1125 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Emma Briggs               =  +1.38      336  |   +0.28 1313 |   +1.10  646 |  +11.75  634 |  Furman
 882  Paloma Garcia Rosado      =  +1.38      248  |   -0.11 1659 |   +1.49  423 |   +4.09 1151 |  Hofstra
 883  Emma Schoen               =  +1.38      163  |   +1.45  565 |   -0.07 1682 |  +15.72  479 |  Richmond
 884  Zoey Ward                 =  +1.38      530  |   +2.07  337 |   -0.69 2269 |   +3.85 1169 |  DePaul
 885  Candace Kpetikou          =  +1.38      352  |   +1.01  783 |   +0.36 1245 |  +10.84  671 |  UCF
 886  Abbey Schreacke           =  +1.37      196  |   +1.49  541 |   -0.12 1735 |  +12.26  613 |  Missouri
 887  Reganne Reardon           =  +1.37      234  |   +1.23  689 |   +0.15 1474 |   +4.17 1145 |  Army West Point
 888  Mariyah Noel              =  +1.37      234  |   -1.02 2443 |   +2.39  136 |   +7.09  894 |  Kansas
 889  Keslyn Secrist            =  +1.37      386  |   +2.18  300 |   -0.81 2388 |  +11.89  628 |  Murray St.
 890  Karrington Asp            =  +1.37      319  |   +1.20  698 |   +0.16 1453 |   +0.34 1477 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Yu Han Lin                =  +1.36      334  |   +1.42  579 |   -0.06 1672 |   +2.55 1288 |  Marquette
 892  Alicia Mitchell           =  +1.36      117  |   +1.09  738 |   +0.27 1334 |  +11.59  640 |  Columbia
 893  Aima Ofunrein             =  +1.36      268  |   +1.18  706 |   +0.18 1433 |   +2.60 1285 |  Brown
 894  Malia Ruud                =  +1.36      283  |   +0.06 1494 |   +1.30  521 |   -1.10 1593 |  Washington St.
 895  Stella Lockhart           =  +1.36      179  |   +0.38 1226 |   +0.97  733 |   +6.86  924 |  Georgetown
 896  London Caldwell           =  +1.36      170  |   +0.91  848 |   +0.45 1163 |   +4.16 1148 |  Delaware
 897  Hila Karsh                =  +1.36      189  |   +0.95  814 |   +0.40 1208 |   +7.09  893 |  Xavier
 898  Shakira Gresham           =  +1.35      227  |   +0.00 1547 |   +1.35  495 |   -1.74 1652 |  Longwood
 899  GiGi Gamble               =  +1.35      380  |   +1.46  557 |   -0.11 1721 |   +7.97  839 |  Monmouth
 900  Lydia Chatira             =  +1.34      399  |   +1.28  654 |   +0.06 1552 |   +3.81 1173 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Chinenye Odenigbo         =  +1.34      280  |   +0.95  818 |   +0.39 1221 |   +5.83 1007 |  Massachusetts
 902  Mikayla Werner            =  +1.34      286  |   -0.53 2053 |   +1.88  291 |   +3.54 1200 |  St. Thomas (MN)
 903  Anastasija Veljovic       =  +1.34      314  |   -0.81 2281 |   +2.15  197 |   +6.23  976 |  Fordham
 904  Clare Valentine           =  +1.34      280  |   -0.58 2100 |   +1.92  273 |   +2.88 1252 |  Idaho St.
 905  J'Niya Weaver             =  +1.34      179  |   +1.25  670 |   +0.08 1529 |   -0.88 1579 |  Jacksonville
 906  Breona Hurd               =  +1.33      363  |   +1.53  527 |   -0.20 1812 |   +6.74  935 |  Virginia
 907  Lauren Johnson            =  +1.33      271  |   -0.08 1629 |   +1.41  460 |   +3.01 1244 |  Utah Valley
 908  Theresa Biladi            =  +1.32      328  |   +0.71  988 |   +0.61 1036 |   -3.78 1824 |  FDU
 909  Lynn Peters               =  +1.32      134  |   +0.74  968 |   +0.59 1054 |   +2.71 1270 |  Liberty
 910  Kayleigh Heckel           =  +1.32      145  |   +0.90  851 |   +0.42 1191 |   +6.83  926 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Reyleigh Hess             =  +1.32      279  |   +1.31  639 |   +0.01 1595 |   +8.26  812 |  California Baptist
 912  Izzy Sullivan             =  +1.32      164  |   +0.77  945 |   +0.55 1081 |   -1.22 1605 |  Nevada
 913  Loghan Johnson            =  +1.32      171  |   +0.52 1136 |   +0.80  877 |  +12.72  598 |  UNCW
 914  Jada Maples               =  +1.31      114  |   +1.08  747 |   +0.24 1371 |  +18.92  372 |  Missouri
 915  Maggie Hutka              =  +1.31      250  |   +0.51 1141 |   +0.80  875 |   +2.88 1255 |  Idaho St.
 916  Marissa Gingrich          =  +1.31      114  |   -0.04 1581 |   +1.35  498 |  +15.51  485 |  NJIT
 917  Sahnya Jah                =  +1.31      213  |   +0.21 1362 |   +1.09  652 |   +5.29 1053 |  Cincinnati
 918  Shadasia Brackens         =  +1.31      266  |   +1.01  786 |   +0.30 1304 |   +0.48 1462 |  Old Dominion
 919  Ja'naya Meyers            =  +1.30      225  |   +2.11  323 |   -0.81 2382 |  -16.14 2637 |  Morgan St.
 920  Brooke McLeod             =  +1.30      295  |   +0.09 1457 |   +1.21  579 |   +6.43  957 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kinley Lewis              =  +1.30      175  |   +0.08 1471 |   +1.22  574 |  +11.06  657 |  James Madison
 922  Karisma Flores            =  +1.30      215  |   +0.33 1269 |   +0.97  738 |   +8.25  813 |  UC Santa Barbara
 923  Grace McDonough           =  +1.30      296  |   +1.41  591 |   -0.11 1717 |  +10.85  666 |  James Madison
 924  Tessa Grady               =  +1.29      308  |   +1.55  516 |   -0.26 1866 |   +1.87 1333 |  Coastal Carolina
 925  Lauren Bailey             =  +1.29      153  |   -0.40 1939 |   +1.69  352 |  +16.80  452 |  Furman
 926  Mable Doumbia             =  +1.29      229  |   -0.01 1557 |   +1.30  519 |   +7.40  874 |  FIU
 927  Mia Mancini               =  +1.29      362  |   +0.47 1166 |   +0.82  859 |   +7.87  846 |  Bryant
 928  Meri Kanerva              =  +1.29      432  |   +0.40 1209 |   +0.88  812 |   +3.88 1168 |  Xavier
 929  Vivian Onugha             =  +1.29      236  |   +0.20 1375 |   +1.08  654 |   +1.30 1379 |  Fla. Atlantic
 930  Hillary Dawson            =  +1.28      209  |   +0.92  839 |   +0.36 1244 |  +17.79  417 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Xamiya Walton             =  +1.28      283  |   +1.49  543 |   -0.21 1824 |   +7.04  902 |  Northwestern
 932  Kynnedi Davis             =  +1.27      326  |   +1.32  633 |   -0.05 1656 |   +7.94  842 |  Southern Ill.
 933  Kaliyah Sain              =  +1.27      328  |   +1.01  784 |   +0.26 1340 |   -5.60 1990 |  Maine
 934  Noa Morro                 =  +1.27      175  |   -0.42 1957 |   +1.69  353 |  +33.35   75 |  LSU
 935  Eris Lester               =  +1.27      157  |   +1.57  506 |   -0.30 1911 |  +10.44  695 |  Virginia
 936  Kobe Johnson              =  +1.27      126  |   +0.68 1015 |   +0.58 1056 |   +4.18 1141 |  UTEP
 937  Maggie Taylor             =  +1.27      161  |   +0.69 1007 |   +0.57 1062 |   +2.60 1284 |  Drake
 938  Jaleesa Molina            =  +1.27      232  |   -0.30 1844 |   +1.56  394 |  +11.73  636 |  Syracuse
 939  Brooke Fatupaito          =  +1.27      112  |   -0.17 1718 |   +1.44  448 |   +5.20 1061 |  Montana St.
 940  Allison Kaminski          =  +1.26      105  |   +1.43  575 |   -0.17 1784 |   -4.44 1893 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jordan Wood               =  +1.26      117  |   +0.64 1049 |   +0.62 1027 |   +9.87  725 |  Duke
 942  Hodaya Kabada             =  +1.25      127  |   +0.84  900 |   +0.41 1196 |   +3.26 1223 |  CSUN
 943  Awa Fane                  =  +1.25      150  |   -0.29 1842 |   +1.54  403 |   +9.45  752 |  Stony Brook
 944  Zyanna Walker             =  +1.24      338  |   -0.04 1589 |   +1.28  536 |  +10.85  667 |  Colorado
 945  Kristen McMillan          =  +1.24      282  |   -0.02 1562 |   +1.25  557 |   +1.86 1334 |  Indiana St.
 946  Danae Powell              =  +1.24      296  |   -1.29 2630 |   +2.53  113 |   +7.86  849 |  LMU (CA)
 947  Kate Clarke               =  +1.24      497  |   +0.76  955 |   +0.48 1143 |   +4.51 1122 |  DePaul
 948  Regan Williams            =  +1.23      144  |   +0.55 1111 |   +0.69  967 |   +8.12  822 |  Kansas
 949  Ava Andrews               =  +1.23      269  |   +0.74  967 |   +0.49 1131 |   +0.25 1483 |  Delaware
 950  Zoli Khalil               =  +1.23      264  |   +0.72  984 |   +0.51 1113 |   +0.91 1421 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  AVERY.HURST               =  +1.22      314  |   +1.35  615 |   -0.13 1742 |   -6.75 2076 |  Kansas City
 952  Raevin Washington         =  +1.22      276  |   +1.39  602 |   -0.17 1783 |   +6.51  950 |  Duquesne
 953  Ashleigh Battle           =  +1.21      200  |   -0.28 1830 |   +1.50  422 |   -7.42 2125 |  Charleston So.
 954  Sophie Hawkinson          =  +1.21      273  |   +0.81  915 |   +0.41 1203 |   +0.47 1465 |  North Dakota St.
 955  Myanna Hatchette          =  +1.21      382  |   +0.14 1423 |   +1.07  666 |   +4.77 1104 |  Siena
 956  Jaliya Davis              =  +1.21      420  |   +1.69  453 |   -0.48 2094 |   +7.27  883 |  Kansas
 957  Stella Mavuanga           =  +1.20      181  |   +0.34 1264 |   +0.86  828 |   +7.09  895 |  Xavier
 958  Manuella Alves            =  +1.20      169  |   +0.56 1105 |   +0.64  997 |  +31.00  104 |  Illinois
 959  Destinee Hooks            =  +1.20      366  |   +0.66 1030 |   +0.54 1089 |  +10.08  713 |  Texas Tech
 960  Saroiya Ajomale           =  +1.20      361  |   +1.51  536 |   -0.31 1920 |   +0.44 1468 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Taylor Young              =  +1.19      379  |   +1.39  598 |   -0.20 1816 |   +3.95 1160 |  Oregon St.
 962  Ava Leroux                =  +1.19      236  |   +1.35  616 |   -0.16 1774 |   +3.24 1227 |  Robert Morris
 963  Brooke Wilson             =  +1.19      267  |   -0.12 1665 |   +1.31  514 |   +4.41 1130 |  Army West Point
 964  E'Marriha Johnson         =  +1.19      203  |   +1.85  397 |   -0.67 2252 |  +14.35  529 |  Louisiana Tech
 965  Lauryn Swann              =  +1.18      164  |   -0.13 1677 |   +1.31  515 |  +26.11  200 |  Rutgers
 966  Carleigh Wenzel           =  +1.18      197  |   +0.27 1320 |   +0.90  791 |  +23.56  245 |  Virginia Tech
 967  Ella Brow                 =  +1.17      139  |   +1.32  631 |   -0.15 1763 |  +16.68  456 |  Baylor
 968  Kyla Bryant               =  +1.17      268  |   +0.76  958 |   +0.41 1201 |   +4.96 1086 |  Ga. Southern
 969  Darrionna Howard          =  +1.17      215  |   +0.86  882 |   +0.31 1294 |   -2.01 1672 |  N.C. A&T
 970  Destiny Bynum-Johnson     =  +1.16      346  |   +1.01  785 |   +0.15 1461 |   -2.18 1688 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Reagan Hurst              =  +1.16      253  |   +1.10  734 |   +0.07 1547 |   +6.08  991 |  Massachusetts
 972  Lizzy Gruber              =  +1.16      322  |   +1.42  583 |   -0.26 1868 |   -3.99 1845 |  Maine
 973  Emma Blair                =  +1.16      206  |   +0.17 1397 |   +0.99  723 |   +5.19 1063 |  USC Upstate
 974  Kyiah Prestridge          =  +1.16      281  |   +1.59  498 |   -0.43 2040 |  +11.46  646 |  Arkansas
 975  De'Naya Rippey            =  +1.16      272  |   +1.64  475 |   -0.48 2091 |   +7.04  901 |  Duquesne
 976  Kortney Doman             =  +1.15      377  |   +0.19 1382 |   +0.96  749 |   +1.07 1404 |  Southern Utah
 977  Zara Russell              =  +1.15      189  |   +1.17  713 |   -0.02 1629 |  +12.78  595 |  California
 978  Fanta Kone                =  +1.15      269  |   -0.53 2050 |   +1.68  356 |   +1.44 1368 |  Sam Houston
 979  Sina Höllerl              =  +1.15      189  |   +0.79  927 |   +0.35 1255 |  +24.58  220 |  Oklahoma
 980  Ramiyah Byrd              =  +1.15      114  |   +0.77  950 |   +0.38 1227 |  +14.62  517 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Emily Robinson            =  +1.15      465  |   +1.43  578 |   -0.28 1889 |   +9.42  753 |  Arkansas
 982  Savannah Stricker         =  +1.14      146  |   +0.14 1427 |   +1.00  708 |   +0.82 1428 |  New Mexico
 983  Brynna Pukis              =  +1.14      241  |   -0.05 1594 |   +1.19  590 |  +12.62  601 |  Idaho
 984  Talayah Walker            =  +1.14      429  |   +1.42  584 |   -0.28 1887 |   +2.70 1272 |  Georgia Tech
 985  Kira Reynolds             =  +1.14      192  |   +0.14 1424 |   +1.00  714 |  +14.29  533 |  Colorado
 986  Angelica Velez            =  +1.13      206  |   +0.74  969 |   +0.40 1215 |  +14.29  532 |  Syracuse
 987  Raven Preston             =  +1.13      196  |   +0.96  813 |   +0.18 1439 |   -0.17 1516 |  App State
 988  Jeriyah Baines            =  +1.13      100  |   +0.66 1035 |   +0.47 1146 |   +0.68 1442 |  East Texas A&M
 989  Addie Biel                =  +1.13      217  |   +1.35  620 |   -0.21 1830 |   +0.10 1498 |  App State
 990  Gabriella Kelley          =  +1.13      127  |   +0.65 1037 |   +0.48 1142 |   +9.53  748 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Grace Galbavy             =  +1.13      243  |   -1.08 2494 |   +2.21  170 |   +8.08  828 |  Wake Forest
 992  Jocelyn Land              =  +1.13      227  |   +1.23  687 |   -0.10 1709 |   -2.80 1739 |  Montana
 993  Nevaeh Caffey             =  +1.12      494  |   +1.64  478 |   -0.52 2122 |   +8.56  801 |  Missouri
 994  Kaylea Lacey              =  +1.12      316  |   +0.84  893 |   +0.27 1333 |   +2.00 1325 |  Wichita St.
 995  Mackenzie Chatfield       =  +1.12      482  |   +0.59 1077 |   +0.52 1101 |   -2.56 1718 |  Washington St.
 996  Jocelyne Grier            =  +1.11      455  |   +0.77  944 |   +0.34 1262 |   +6.10  989 |  Boston College
 997  Mariah Cross              =  +1.11      222  |   +0.92  837 |   +0.19 1422 |   +3.60 1194 |  Temple
 998  Avery Watkins             =  +1.11      133  |   +0.26 1332 |   +0.85  841 |  +19.00  368 |  Pittsburgh
 999  Amaya Williams            =  +1.11      163  |   +0.27 1324 |   +0.85  845 |  +20.55  330 |  Arizona St.
1000  Gabby Robinson            =  +1.11      103  |   +0.33 1267 |   +0.78  896 |   +0.93 1418 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Adama Badjie Coly         =  +1.11      206  |   +0.73  975 |   +0.38 1230 |   +7.01  908 |  FIU
1002  Olivia Leung              =  +1.11      396  |   +0.73  977 |   +0.38 1228 |   +4.87 1094 |  Dayton
1003  Taya Ellis                =  +1.11      242  |   -0.28 1821 |   +1.38  476 |  +19.81  347 |  Butler
1004  Tamia Watkins             =  +1.11      312  |   +0.22 1353 |   +0.89  806 |   +3.36 1212 |  Elon
1005  Sara Mangan               =  +1.11      326  |   +1.97  365 |   -0.86 2439 |   +6.03  994 |  Portland
1006  Elina Aarnisalo           =  +1.11      264  |   +1.51  530 |   -0.41 2015 |   +5.52 1029 |  UCLA
1007  Opal Bird                 =  +1.10      360  |   +0.50 1149 |   +0.60 1039 |   +5.45 1038 |  Wake Forest
1008  Fiona Hastick             =  +1.10      307  |   +0.43 1196 |   +0.67  982 |   +3.30 1218 |  Army West Point
1009  Camila De Pool            =  +1.10      115  |   +0.20 1378 |   +0.91  787 |   +2.82 1262 |  Col. of Charleston
1010  Layla-J Cameron           =  +1.10      145  |   +0.89  863 |   +0.21 1392 |   +1.74 1344 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Macy Spencer              =  +1.10      436  |   -0.28 1827 |   +1.38  478 |   +6.32  966 |  VCU
1012  Kiera Pemberton           =  +1.10      338  |   +0.99  795 |   +0.11 1509 |   +5.32 1051 |  San Diego
1013  Abby Tuttle               =  +1.09      288  |   +0.79  930 |   +0.30 1299 |   -8.53 2202 |  UNI
1014  Adja Kane                 =  +1.09      370  |   +0.77  947 |   +0.32 1282 |   +7.47  868 |  SMU
1015  Bri Robinson              =  +1.09      220  |   +0.09 1455 |   +0.99  722 |   +8.87  783 |  South Dakota
1016  Yasmeen Schmidt           =  +1.09      199  |   +0.82  912 |   +0.27 1335 |   +8.24  815 |  Grand Canyon
1017  Giana Hoddinott           =  +1.08      205  |   +0.32 1292 |   +0.77  904 |   +6.32  967 |  Rider
1018  Mia Broom                 =  +1.08      420  |   +1.11  727 |   -0.03 1636 |   +4.51 1123 |  Columbia
1019  Esther Rodellar           =  +1.08      213  |   +0.40 1218 |   +0.68  972 |   +0.69 1440 |  Sam Houston
1020  Summer Yancy              =  +1.08      360  |   +0.63 1054 |   +0.45 1162 |   +5.52 1030 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Helena Danielewicz        =  +1.08      235  |   +0.85  892 |   +0.23 1379 |   +8.07  831 |  Wake Forest
1022  Doneelah Washington       =  +1.07      290  |   +0.32 1280 |   +0.75  917 |  +19.29  356 |  Ole Miss
1023  Ellie McDermid            =  +1.07      414  |   -0.28 1824 |   +1.35  496 |   -1.06 1590 |  Bradley
1024  Monet Dance               =  +1.07      225  |   +0.33 1276 |   +0.74  925 |   +5.54 1027 |  William & Mary
1025  Angela Carroll            =  +1.07      238  |   +1.17  709 |   -0.11 1712 |   +3.55 1198 |  Arkansas St.
1026  Emmah McAmis              =  +1.07      323  |   +1.15  718 |   -0.08 1696 |   +5.43 1041 |  ETSU
1027  Ines Bettencourt          =  +1.06      363  |   -0.05 1598 |   +1.11  641 |   +1.89 1329 |  Gonzaga
1028  Ally Hollifield           =  +1.06      319  |   +0.06 1491 |   +1.00  716 |   +7.62  862 |  Western Caro.
1029  Emma Haan                 =  +1.06      340  |   +1.97  366 |   -0.91 2483 |   +2.94 1248 |  Vermont
1030  Molly Rullo               =  +1.06      344  |   +0.91  847 |   +0.15 1466 |   +4.17 1144 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Rose Simpson              =  +1.05      210  |   +0.99  792 |   +0.06 1555 |   +1.32 1378 |  UNC Greensboro
1032  Lyriq Mastin              =  +1.05      217  |   -0.04 1582 |   +1.09  653 |   +3.34 1214 |  Tennessee Tech
1033  Tessa Liggio              =  +1.05      320  |   +1.43  574 |   -0.38 1987 |   -0.17 1515 |  Bucknell
1034  Ella Trinkaus             =  +1.05      204  |   +0.15 1412 |   +0.90  796 |   +5.27 1057 |  St. Bonaventure
1035  Delilah Soltys            =  +1.05      285  |   -0.23 1777 |   +1.28  532 |   +8.87  784 |  James Madison
1036  Tiara Bellamy             =  +1.04      271  |   +0.67 1028 |   +0.38 1231 |   +6.78  929 |  UMBC
1037  Yakiya Milton             =  +1.04      118  |   +0.59 1076 |   +0.44 1168 |  +15.14  499 |  Clemson
1038  Maia Jones                =  +1.04      339  |   +2.56  217 |   -1.53 2852 |   +1.16 1393 |  Santa Clara
1039  Gracyn Lovette            =  +1.03      377  |   +0.39 1223 |   +0.64 1007 |   -1.42 1620 |  Lehigh
1040  Heloisa Carrera           =  +1.03      305  |   +0.80  925 |   +0.23 1376 |  +18.43  396 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Destiny Thomas            =  +1.03      253  |   +0.84  895 |   +0.18 1428 |   +5.06 1077 |  Memphis
1042  Chelsea Bishop            =  +1.03      209  |   +1.07  751 |   -0.05 1654 |   +1.58 1361 |  UT Arlington
1043  Rieyan DeSouze            =  +1.03      217  |   +0.29 1308 |   +0.73  936 |   +8.34  806 |  Texas A&M
1044  Laine McGurk              =  +1.02      342  |   +0.04 1511 |   +0.98  727 |   +4.33 1137 |  Drexel
1045  Jing Xuan Zheng           =  +1.02      394  |   -0.39 1926 |   +1.41  466 |  -10.21 2313 |  Tennessee St.
1046  Carmaya Bowman            =  +1.02      178  |   +0.11 1443 |   +0.91  774 |   -3.27 1780 |  Mercyhurst
1047  Samirah Mamoudou          =  +1.02      215  |   +1.65  471 |   -0.64 2234 |   -4.10 1853 |  Jacksonville
1048  Jessica Petrie            =  +1.02      188  |   +0.37 1240 |   +0.65  996 |  +15.65  480 |  Indiana
1049  Brooke Nichelson          =  +1.01      176  |   +0.50 1151 |   +0.51 1110 |   +8.11  825 |  Eastern Ky.
1050  Amari Worsham             =  +1.01      108  |   -0.21 1749 |   +1.23  569 |   +0.51 1456 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Tierney Madigan           =  +1.01      315  |   +1.67  463 |   -0.66 2244 |   -3.21 1777 |  Milwaukee
1052  Melicia Nelson            =  +1.01      186  |   +0.08 1467 |   +0.93  764 |   +2.51 1293 |  Southern Utah
1053  CJ Latta                  =  +1.01      215  |   +1.50  538 |   -0.49 2103 |   +4.83 1098 |  Boise St.
1054  Cori Allen                =  +1.00      233  |   +0.98  799 |   +0.03 1579 |   +5.63 1023 |  Dayton
1055  Malia Lenz                =  +1.00      104  |   +0.84  898 |   +0.16 1452 |  +11.89  629 |  Vermont
1056  Katie Donovan             =  +1.00      276  |   +0.15 1415 |   +0.85  840 |   +1.37 1373 |  Davidson
1057  Nile Muguira Orbe         =  +1.00      157  |   +0.05 1502 |   +0.95  753 |   +1.48 1366 |  Western Mich.
1058  Talia Maxwell             =  +1.00      260  |   +1.68  457 |   -0.69 2264 |   +0.78 1432 |  Cal St. Fullerton
1059  Elise Horne               =  +1.00      130  |   +0.84  896 |   +0.15 1462 |   -6.08 2030 |  UTRGV
1060  Addison Rhodes            =  +0.99      266  |   +1.36  610 |   -0.37 1980 |  +11.02  660 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Pinja Paananen            =  +0.99      101  |   +0.30 1298 |   +0.69  969 |  +10.65  683 |  Sacramento St.
1062  Paris Gilmore             =  +0.99      164  |   +0.77  953 |   +0.22 1384 |   +8.27  811 |  Marshall
1063  Chikae Desdunes           =  +0.99      195  |   +0.07 1480 |   +0.91  773 |  +18.90  373 |  Rutgers
1064  Abigail Casper            =  +0.99      192  |   +0.49 1154 |   +0.49 1119 |   -0.23 1522 |  Holy Cross
1065  Shay Ijiwoye              =  +0.98      484  |   +0.89  860 |   +0.09 1526 |   -5.63 1995 |  Stanford
1066  Gianna Smith              =  +0.98      120  |   +1.06  756 |   -0.08 1692 |  +14.58  519 |  Colorado St.
1067  Jade Jones                =  +0.98      301  |   -0.75 2228 |   +1.73  339 |   +6.92  921 |  Cincinnati
1068  Asani Ceaser              =  +0.98      217  |   +0.85  887 |   +0.13 1493 |   +3.15 1233 |  Harvard
1069  Emma Leon                 =  +0.98      140  |   +0.75  965 |   +0.23 1377 |   -0.75 1565 |  Liberty
1070  Elisha Dykstra            =  +0.97      159  |   -0.12 1674 |   +1.10  648 |   -0.64 1556 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Dora Kastl                =  +0.97      224  |   +1.21  696 |   -0.24 1846 |   +6.43  958 |  Yale
1072  Allie Ziebell             =  +0.97      173  |   +1.03  775 |   -0.06 1667 |   +9.59  745 |  UConn
1073  Kennedy Holman            =  +0.97      147  |   -0.74 2220 |   +1.71  345 |  +12.60  602 |  Oregon
1074  Krystal Arnason           =  +0.97      254  |   +0.05 1500 |   +0.91  778 |   +2.53 1290 |  Idaho St.
1075  Amelia Pfeiffer           =  +0.96      151  |   +0.40 1210 |   +0.56 1074 |   +6.25  973 |  Tennessee Tech
1076  Savanna Creal             =  +0.96      261  |   +0.96  811 |   +0.00 1600 |   +3.85 1170 |  Vermont
1077  Amiyah Buchanan           =  +0.96      207  |   +0.94  826 |   +0.02 1591 |   -5.26 1964 |  Southern Ind.
1078  Miyah Verse               =  +0.95      345  |   +0.33 1274 |   +0.62 1024 |   +6.14  984 |  Texas A&M
1079  Jyah LoVett               =  +0.95      265  |   +0.41 1201 |   +0.54 1086 |   +1.69 1353 |  Toledo
1080  Marta Fernandez           =  +0.95      239  |   +1.10  728 |   -0.15 1768 |   +6.20  980 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Avery Sussex              =  +0.94      377  |   +0.35 1251 |   +0.59 1049 |   +0.03 1501 |  UC Davis
1082  Jazmyne Jackson           =  +0.94      348  |   +1.72  437 |   -0.78 2359 |   -0.64 1558 |  Louisiana
1083  Alannah Nerocker          =  +0.93      258  |   -1.62 2793 |   +2.55  111 |   +0.43 1470 |  Bethune-Cookman
1084  Krista Lukasevica         =  +0.93      183  |   -0.29 1836 |   +1.22  572 |   +3.36 1211 |  UTEP
1085  Laia Crespin Pastor       =  +0.93      348  |   +1.08  746 |   -0.15 1760 |   +5.73 1016 |  VCU
1086  Jessica Ajayi             =  +0.93      135  |   +0.83  903 |   +0.10 1519 |   +7.98  838 |  San Diego
1087  Kaelyn Hamilton           =  +0.93      341  |   +1.59  499 |   -0.66 2246 |   +7.30  880 |  Houston
1088  Erica Carr                =  +0.93      276  |   +0.80  921 |   +0.12 1499 |   -8.98 2229 |  Northwestern St.
1089  Princess Okafor Nweze     =  +0.92      173  |   +0.41 1207 |   +0.52 1106 |   -0.53 1546 |  CSUN
1090  Tatum Woodson             =  +0.92      234  |   -0.17 1722 |   +1.09  651 |   -7.46 2129 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Madison Naro              =  +0.92      294  |   +0.26 1331 |   +0.66  988 |   +6.56  945 |  UC Santa Barbara
1092  Olivia Ostoni             =  +0.92      227  |   -0.22 1764 |   +1.14  620 |   -0.64 1557 |  La Salle
1093  Alexis Cortez             =  +0.92      367  |   +0.90  852 |   +0.02 1588 |   +2.11 1317 |  Air Force
1094  Keira Scott               =  +0.92      223  |   -0.27 1820 |   +1.19  588 |  +15.09  500 |  Syracuse
1095  Allie Daniels             =  +0.92      258  |   +2.05  345 |   -1.13 2642 |  -12.22 2445 |  Wright St.
1096  Jasmyn Lott               =  +0.91      341  |   +1.22  690 |   -0.31 1917 |   -1.46 1624 |  UNLV
1097  Kennedy Harris            =  +0.91      265  |   +0.01 1545 |   +0.91  783 |  +13.28  580 |  West Virginia
1098  Ja'Kyah Smith             =  +0.91      298  |   -0.28 1823 |   +1.19  593 |  +17.34  433 |  Tulane
1099  Paulina Hernandez         =  +0.91      260  |   +0.41 1208 |   +0.51 1112 |   -2.47 1710 |  Youngstown St.
1100  Hadley Thul               =  +0.91      306  |   +1.54  522 |   -0.63 2223 |   -0.77 1567 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Carletta Bennett          =  +0.91      344  |   +0.84  894 |   +0.07 1548 |   -0.50 1541 |  Binghamton
1102  Maren Westin              =  +0.91      126  |   +0.29 1312 |   +0.62 1023 |   +7.76  855 |  Green Bay
1103  Aurelie Vanderstraeten    =  +0.91      236  |   +0.30 1306 |   +0.61 1035 |   +0.22 1487 |  Bowling Green
1104  Millie Pearson            =  +0.91      128  |   +0.63 1052 |   +0.28 1328 |   -8.78 2218 |  Morehead St.
1105  Filippa Tilliander        =  +0.90      151  |   -0.85 2303 |   +1.75  330 |  +10.47  691 |  Oregon
1106  Jayda McNabb              =  +0.90      391  |   +0.53 1124 |   +0.37 1237 |   +2.06 1320 |  Air Force
1107  Elisabeth Aegisdottir     =  +0.89      224  |   +0.68 1020 |   +0.22 1391 |   -3.17 1773 |  Liberty
1108  Ivona Djikanovic          =  +0.89      329  |   +0.96  810 |   -0.07 1675 |   +5.34 1048 |  St. Bonaventure
1109  Channah Gannon            =  +0.89      177  |   -0.18 1727 |   +1.08  659 |   -5.41 1980 |  Southern Ind.
1110  Cerina Rolle              =  +0.89      422  |   +0.95  816 |   -0.06 1671 |   -1.81 1657 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Courtenay Lee             =  +0.89      110  |   -0.22 1765 |   +1.11  637 |   -9.38 2258 |  Southeast Mo. St.
1112  Laterria Green            =  +0.89      103  |   +0.09 1456 |   +0.79  879 |   +1.42 1371 |  Longwood
1113  Mia Kalich                =  +0.88      295  |   +0.48 1163 |   +0.40 1210 |   -0.53 1545 |  Youngstown St.
1114  Eleonora Villa            =  +0.88      384  |   -0.26 1800 |   +1.14  621 |   -2.95 1752 |  Washington St.
1115  Maliyah Meeks             =  +0.88      163  |   +0.76  956 |   +0.12 1500 |   -2.82 1743 |  Troy
1116  Carmen Morales Romero     =  +0.88      219  |   +1.29  649 |   -0.41 2024 |   +9.91  721 |  Southern Ill.
1117  Neenah George             =  +0.87      281  |   +1.46  560 |   -0.59 2185 |   -4.10 1854 |  Northern Colo.
1118  Vanessa Harris            =  +0.87      373  |   +0.57 1094 |   +0.30 1311 |   +9.72  735 |  Florida
1119  Tamya Smith               =  +0.87      238  |   +1.80  410 |   -0.93 2506 |   +3.84 1172 |  Memphis
1120  Greta Ramon               =  +0.87      184  |   -0.28 1828 |   +1.15  615 |   +0.60 1450 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kadidia Toure             =  +0.86      133  |   +1.20  701 |   -0.33 1940 |  +21.08  310 |  Wisconsin
1122  Beautiful Waheed          =  +0.86      250  |   -0.41 1948 |   +1.27  542 |   +9.70  736 |  Arkansas
1123  Evie Bruce                =  +0.86      150  |   +0.73  971 |   +0.13 1492 |  +10.85  668 |  Chattanooga
1124  Sophia Askew-Goncalves    =  +0.86      115  |   +0.73  972 |   +0.12 1496 |  -10.99 2372 |  Grambling
1125  Caia Rose                 =  +0.86      214  |   -0.04 1583 |   +0.89  797 |  +18.80  379 |  Wisconsin
1126  Piper Engelby             =  +0.86      330  |   -0.36 1908 |   +1.22  573 |   +6.26  972 |  NJIT
1127  Asha Nightingale          =  +0.85      196  |   +0.19 1381 |   +0.66  989 |   +4.79 1102 |  Davidson
1128  Gerda Raulusaityte        =  +0.85      273  |   +0.41 1204 |   +0.44 1169 |   +5.11 1071 |  Arizona
1129  Emilie Bessell            =  +0.85      289  |   +0.38 1227 |   +0.47 1152 |   +4.46 1127 |  Davidson
1130  Helen Holley              =  +0.85      208  |   +0.44 1187 |   +0.41 1198 |   -3.84 1833 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Crislyn Rose              =  +0.84      426  |   +1.69  451 |   -0.85 2422 |   +0.92 1419 |  Arkansas St.
1132  Bailey Hape               =  +0.84      161  |   -0.04 1590 |   +0.88  813 |   -3.74 1817 |  Samford
1133  Aniyah Ruddock            =  +0.84      255  |   +1.03  778 |   -0.19 1798 |   +2.67 1277 |  Arkansas St.
1134  Shariah Gailes            =  +0.84      265  |   +0.95  821 |   -0.11 1718 |   -0.97 1581 |  Canisius
1135  Mya Kone                  =  +0.84      428  |   -0.71 2205 |   +1.55  401 |   +0.67 1443 |  Middle Tenn.
1136  Cail Jahnke               =  +0.83      109  |   -0.16 1708 |   +1.00  718 |  +18.33  400 |  Colorado
1137  Lexi Carlsen              =  +0.83      285  |   +1.21  693 |   -0.38 1982 |   -0.43 1539 |  Drake
1138  Ajong Lual                =  +0.83      100  |   -0.01 1552 |   +0.84  848 |   +9.32  759 |  Sacramento St.
1139  Kendall Perry             =  +0.83      119  |   -0.07 1614 |   +0.91  784 |  +12.10  622 |  Georgetown
1140  Tish Blackwood            =  +0.83      206  |   -0.11 1657 |   +0.94  755 |   +8.06  832 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Hilary Behrens            =  +0.83      129  |   +1.85  398 |   -1.02 2572 |   +0.64 1446 |  South Dakota St.
1142  Nataliyah Gray            =  +0.83      223  |   +0.10 1448 |   +0.73  942 |  +14.74  511 |  Tulane
1143  Kirston Verhulst          =  +0.83      377  |   +0.69 1010 |   +0.14 1483 |   -0.20 1519 |  Middle Tenn.
1144  Ava Card                  =  +0.82      236  |   +0.62 1065 |   +0.21 1397 |   +9.46  751 |  Chattanooga
1145  Makena Christian          =  +0.82      179  |   +0.80  922 |   +0.02 1587 |  +23.86  236 |  Minnesota
1146  Ann Zachariah             =  +0.82      272  |   +0.83  902 |   -0.01 1616 |   +8.66  797 |  VCU
1147  Lilli Barnes              =  +0.82      347  |   +1.06  761 |   -0.24 1850 |   -3.56 1808 |  Ball St.
1148  Yahmani McKayle           =  +0.81      410  |   +0.16 1407 |   +0.65  990 |   +2.14 1314 |  Massachusetts
1149  Erin Condron              =  +0.81      313  |   +0.18 1391 |   +0.63 1015 |   +0.94 1416 |  UC San Diego
1150  Zoe Shaw                  =  +0.81      120  |   +0.54 1115 |   +0.26 1338 |  +13.24  582 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Casey Harter              =  +0.80      494  |   +2.24  287 |   -1.43 2809 |   +4.37 1133 |  Northwestern
1152  KaMyra Barber             =  +0.80      223  |   +0.21 1366 |   +0.59 1044 |   +5.00 1081 |  North Texas
1153  Ashleigh Connor           =  +0.80      352  |   +0.50 1153 |   +0.30 1301 |  +10.44  696 |  Iowa St.
1154  Angela Williams           =  +0.80      281  |   +0.32 1288 |   +0.48 1137 |   +5.35 1047 |  UMBC
1155  Sharnecce Currie-Jelks    =  +0.80      390  |   +1.63  483 |   -0.83 2405 |  +10.16  710 |  Murray St.
1156  Gabbie Grooms             =  +0.79      303  |   +0.07 1485 |   +0.73  941 |   +8.62  799 |  Chattanooga
1157  Stella Sakalas            =  +0.78      116  |   +0.99  796 |   -0.21 1822 |  +18.88  374 |  BYU
1158  Deborah Davenport         =  +0.78      152  |   -1.01 2437 |   +1.79  315 |  +18.38  398 |  Arizona St.
1159  Amanda Muse               =  +0.78      119  |   +0.54 1118 |   +0.24 1362 |  +17.24  439 |  UCLA
1160  KK Brodie                 =  +0.78      246  |   -0.06 1604 |   +0.84  846 |   -7.52 2134 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Janae Kent                =  +0.78      313  |   +0.76  954 |   +0.02 1590 |   +5.06 1076 |  Texas A&M
1162  Evyn Carrier              =  +0.77      184  |   +1.43  576 |   -0.66 2245 |   +9.82  729 |  UIC
1163  Emerie Bohanon            =  +0.77      138  |   +0.83  905 |   -0.06 1673 |   +4.54 1119 |  Central Ark.
1164  Samara Morrow             =  +0.76      175  |   +1.38  607 |   -0.62 2206 |  +13.48  567 |  Abilene Christian
1165  Reagan Jackson            =  +0.76      237  |   -0.13 1675 |   +0.89  802 |   +5.15 1066 |  Cincinnati
1166  Ari Woodard               =  +0.76      290  |   +0.88  870 |   -0.12 1728 |   +2.29 1309 |  Seton Hall
1167  Olivia Olson              =  +0.76      365  |   +0.22 1361 |   +0.54 1085 |   +5.18 1064 |  Marshall
1168  Seleh Harmon              =  +0.76      307  |   +1.18  705 |   -0.42 2031 |   +4.98 1084 |  Pepperdine
1169  Macey Fegan               =  +0.76      333  |   +1.10  733 |   -0.34 1945 |   -6.14 2033 |  Akron
1170  Angelina Nice             =  +0.76      334  |   -1.22 2587 |   +1.98  259 |   -6.26 2038 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Madisyn Jordan            =  +0.75      165  |   -0.03 1577 |   +0.79  885 |   +7.28  881 |  Wake Forest
1172  Amya Moody                =  +0.75      117  |   +0.60 1072 |   +0.15 1472 |   -0.39 1536 |  CSUN
1173  Amit Arieli               =  +0.75      201  |   +1.04  768 |   -0.29 1902 |   -7.97 2172 |  Campbell
1174  Kearra Jones              =  +0.75      248  |   -0.35 1896 |   +1.11  645 |   -0.44 1540 |  Howard
1175  Evelyn McKnight           =  +0.75      290  |   +0.45 1181 |   +0.30 1305 |   -1.70 1649 |  Youngstown St.
1176  Kaylee Yarbrough          =  +0.74      294  |   +0.51 1144 |   +0.24 1370 |   -5.21 1956 |  Samford
1177  Juliana Rodger            =  +0.74      199  |   +1.40  592 |   -0.66 2243 |   -2.81 1740 |  Morehead St.
1178  Kyra Anderson             =  +0.74      300  |   +0.74  966 |   -0.00 1609 |  +16.78  455 |  Texas St.
1179  Reese Zemitis             =  +0.74      351  |   +1.17  710 |   -0.44 2043 |   -1.12 1596 |  Bucknell
1180  Aurora Almón              =  +0.74      115  |   -0.32 1868 |   +1.06  673 |  +13.96  547 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Rylie Hite                =  +0.73      234  |   +0.83  901 |   -0.10 1705 |   -0.11 1510 |  East Carolina
1182  Zachara Perkins           =  +0.73      429  |   +0.94  830 |   -0.20 1818 |  +16.67  457 |  Rutgers
1183  Ava Zediker               =  +0.73      413  |   +1.30  648 |   -0.56 2164 |   +0.31 1480 |  Creighton
1184  Tristan Rickenbacker      =  +0.73      170  |   +0.52 1132 |   +0.20 1401 |   +0.34 1476 |  East Carolina
1185  Trinity Rowe              =  +0.72      331  |   +1.41  587 |   -0.69 2266 |   -0.37 1531 |  Western Ky.
1186  Jovi Lefotu               =  +0.72      232  |   -0.55 2070 |   +1.28  539 |   -4.19 1865 |  Hawaii
1187  Olivia Fleming            =  +0.72      301  |   -0.04 1587 |   +0.76  908 |   -1.08 1591 |  Lehigh
1188  Jaelynn Scott             =  +0.72      104  |   -0.01 1558 |   +0.73  934 |  +20.37  332 |  Tulsa
1189  Brianna Mead              =  +0.72      277  |   +1.08  745 |   -0.36 1961 |   -3.29 1782 |  North Florida
1190  J'Adore Young             =  +0.72      376  |   +1.04  771 |   -0.32 1925 |   -4.53 1904 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Believe Tshibangu         =  +0.72      207  |   +0.27 1325 |   +0.45 1159 |   -6.15 2034 |  Eastern Mich.
1192  Cherie Spencer            =  +0.72      285  |   -0.03 1579 |   +0.75  916 |   +4.64 1113 |  North Texas
1193  Julia Karpell             =  +0.72      202  |   +0.52 1137 |   +0.20 1408 |   +5.80 1010 |  Rider
1194  Layla Hays                =  +0.72      107  |   -0.40 1936 |   +1.11  639 |  +22.46  274 |  Iowa
1195  Sofia Alonso              =  +0.72      383  |   +2.50  228 |   -1.79 2941 |   +5.94 1001 |  California Baptist
1196  Maddy Potts               =  +0.71      215  |   -0.11 1648 |   +0.82  863 |   -2.41 1704 |  Saint Joseph's
1197  Meredith Tippner          =  +0.71      338  |   -0.48 2000 |   +1.19  591 |   +7.00  909 |  High Point
1198  Felicia Jacobs            =  +0.70      208  |   -1.14 2535 |   +1.85  298 |   +3.89 1165 |  Hofstra
1199  Anna Foley                =  +0.70      222  |   +0.28 1316 |   +0.42 1181 |   +1.09 1402 |  Villanova
1200  Aolani Woldai             =  +0.69      267  |   -0.84 2299 |   +1.53  408 |   +3.56 1197 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Sammie Wagner             =  +0.69      293  |   +1.51  534 |   -0.82 2400 |   +2.74 1268 |  San Diego
1202  Samantha Serrano          =  +0.68      214  |   -0.23 1771 |   +0.91  775 |   -0.80 1573 |  East Texas A&M
1203  Soma Okolo                =  +0.68      122  |   +0.80  923 |   -0.12 1731 |  +20.89  318 |  Miami (FL)
1204  Larissa Hubbard           =  +0.68      143  |   -1.34 2658 |   +2.02  245 |   +5.07 1074 |  Lamar University
1205  Jayla McClinton           =  +0.68      225  |   +1.39  600 |   -0.71 2290 |   -1.24 1608 |  SIUE
1206  Jordyn DeVaughn           =  +0.68      302  |   +0.68 1022 |   +0.00 1604 |   +2.80 1265 |  Air Force
1207  Sumayah Sugapong          =  +0.67      375  |   +0.78  939 |   -0.10 1711 |   +6.24  975 |  Arizona
1208  Olivia Moore              =  +0.67      231  |   +0.95  820 |   -0.28 1891 |  -10.90 2360 |  Northern Ariz.
1209  Emma Zuccon               =  +0.66      220  |   +0.71  991 |   -0.05 1657 |   -4.48 1899 |  UAlbany
1210  Angelina Hodgens          =  +0.66      112  |   -0.40 1938 |   +1.06  672 |   -6.65 2069 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Shamira Morton            =  +0.66      175  |   +0.92  844 |   -0.26 1862 |   +2.63 1280 |  Seton Hall
1212  Kimmie Hicks              =  +0.66      162  |   +0.49 1158 |   +0.17 1445 |  +10.45  694 |  UNCW
1213  Amourie Porter            =  +0.66      328  |   +0.64 1050 |   +0.02 1586 |   +8.81  791 |  South Fla.
1214  Kaemyn Bekemeier          =  +0.65      403  |   -0.53 2055 |   +1.19  592 |   +4.10 1149 |  Missouri St.
1215  Jocelyn Schiller          =  +0.65      323  |   +0.77  948 |   -0.12 1730 |   -0.35 1528 |  North Dakota St.
1216  Kejia Ran                 =  +0.65      220  |   +0.53 1128 |   +0.12 1497 |   +5.33 1050 |  Xavier
1217  Kennedy Umeh              =  +0.65      144  |   -0.16 1707 |   +0.81  870 |   -5.62 1993 |  Stanford
1218  Lia Anderson              =  +0.64      144  |   +0.34 1256 |   +0.30 1303 |   +5.47 1036 |  Ga. Southern
1219  Jania Akins               =  +0.64      138  |   -0.08 1618 |   +0.72  948 |   -2.26 1695 |  Canisius
1220  Morgan Hawkins            =  +0.64      222  |   +0.40 1219 |   +0.24 1363 |  -12.55 2462 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Francesca Baldassarre     =  +0.64      128  |   +0.22 1360 |   +0.42 1190 |  +23.77  239 |  Virginia Tech
1222  Whitney Hart              =  +0.63      260  |   +0.49 1160 |   +0.15 1471 |   +5.68 1019 |  Southern Miss.
1223  Kylie Ray                 =  +0.63      467  |   +0.95  825 |   -0.31 1924 |   +2.43 1299 |  San Diego
1224  Kayl Petersen             =  +0.63      326  |   +0.82  911 |   -0.19 1799 |   +2.95 1246 |  Marquette
1225  PATIENCE JOHN             =  +0.63      123  |   +0.21 1370 |   +0.42 1183 |  -12.07 2439 |  UMES
1226  Mahliya Wilson            =  +0.62      106  |   +0.20 1372 |   +0.42 1186 |   +1.08 1403 |  Seattle U
1227  Tina Njike                =  +0.62      320  |   -0.02 1563 |   +0.64 1004 |   +5.22 1059 |  Penn
1228  Jaeda Murphy              =  +0.62      319  |   -0.05 1599 |   +0.68  980 |   -3.42 1796 |  Milwaukee
1229  Luna Ueda                 =  +0.62      398  |   -0.12 1672 |   +0.74  920 |   +3.98 1157 |  Eastern Ky.
1230  Ilse de Vries             =  +0.61      178  |   +0.37 1238 |   +0.24 1357 |   -3.33 1786 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Samira Khalil             =  +0.61      122  |   +1.89  388 |   -1.28 2736 |   +3.28 1221 |  Elon
1232  Charlotte Tuhy            =  +0.61      134  |   +0.48 1162 |   +0.13 1488 |   -3.12 1767 |  Stanford
1233  Sarah Miller              =  +0.61      210  |   -0.46 1988 |   +1.08  660 |   +3.74 1179 |  UC Irvine
1234  Stella Szabo              =  +0.61      266  |   +1.72  435 |   -1.11 2630 |   -4.42 1890 |  Pacific
1235  Avory DeCoite             =  +0.61      122  |   +0.14 1421 |   +0.46 1154 |   -0.83 1576 |  Montana
1236  Madison Howard            =  +0.60      210  |   +1.42  585 |   -0.82 2393 |   +8.41  804 |  Syracuse
1237  Daisia Mitchell           =  +0.60      268  |   -1.41 2700 |   +2.01  248 |   -2.22 1691 |  App State
1238  Eva Levingston            =  +0.60      220  |   +0.82  910 |   -0.22 1836 |   -1.66 1643 |  Robert Morris
1239  Antonicia Moultrie        =  +0.60      195  |   +0.24 1344 |   +0.36 1242 |   -1.37 1614 |  Ohio
1240  Zoe Stewart               =  +0.59      474  |   +0.88  866 |   -0.28 1896 |   -2.00 1671 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Jada Hunter               =  +0.59      266  |   -0.90 2343 |   +1.49  424 |  +11.87  630 |  Fresno St.
1242  Reagan Wilson             =  +0.59      171  |   +0.73  976 |   -0.14 1754 |   +2.76 1267 |  Toledo
1243  Ava Sawi                  =  +0.59      194  |   -0.29 1841 |   +0.88  809 |  +10.43  697 |  Furman
1244  Claudia Acin              =  +0.59      164  |   +2.05  344 |   -1.46 2821 |   -3.16 1772 |  Liberty
1245  Mary-Kate Tshibuabua      =  +0.58      294  |   +1.09  735 |   -0.51 2116 |   +6.00  997 |  George Mason
1246  Belle Ratliff             =  +0.58      228  |   +0.10 1453 |   +0.49 1130 |   -4.37 1886 |  North Florida
1247  Shy Hawkins               =  +0.58      112  |   -0.78 2253 |   +1.36  492 |  +17.13  443 |  Syracuse
1248  Elizabeth Gentry          =  +0.58      285  |   -1.32 2648 |   +1.90  286 |   +1.43 1370 |  Utah Valley
1249  Kylee Hunt                =  +0.58      355  |   -0.58 2098 |   +1.16  609 |   -6.65 2068 |  ULM
1250  Emma Lizotte              =  +0.57      124  |   -0.23 1776 |   +0.81  871 |   +0.56 1453 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Cambree Blackham          =  +0.57      325  |   -0.56 2072 |   +1.13  626 |   -0.15 1513 |  Utah Valley
1252  Makayla Jackson           =  +0.57      420  |   -0.48 2005 |   +1.05  679 |   -3.37 1791 |  Detroit Mercy
1253  Kaitlin Cassidy           =  +0.57      191  |   +0.31 1296 |   +0.26 1339 |   -2.30 1699 |  SIUE
1254  Isaline Alexander         =  +0.57      142  |   +0.58 1088 |   -0.01 1614 |  +23.37  250 |  Michigan St.
1255  Denza Allen               =  +0.57      260  |   +0.83  906 |   -0.26 1875 |   -7.01 2093 |  Valparaiso
1256  Akeelah Lafleur           =  +0.56      125  |   -0.20 1742 |   +0.77  903 |   +3.38 1208 |  Towson
1257  Rubi Gray                 =  +0.56      264  |   -0.98 2398 |   +1.54  404 |  +13.49  565 |  Fresno St.
1258  Teagan Erickson           =  +0.56      141  |   +0.32 1286 |   +0.24 1360 |   +0.28 1482 |  Montana St.
1259  Francesca Schiro          =  +0.56      363  |   +0.51 1148 |   +0.06 1556 |   +0.20 1491 |  Siena
1260  Isabella Wesley           =  +0.56      294  |   +0.38 1224 |   +0.17 1443 |   +0.03 1502 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Chauncey Andersen         =  +0.56      196  |   -0.35 1887 |   +0.91  788 |   +7.48  867 |  UC Santa Barbara
1262  Ni'Kiah Chesterfield      =  +0.56      232  |   +1.04  769 |   -0.48 2090 |   +6.37  963 |  Marshall
1263  Marta Forsline            =  +0.55      334  |   +0.43 1197 |   +0.13 1494 |   -1.15 1598 |  UC Davis
1264  Gabby Reynolds            =  +0.55      362  |   +1.13  725 |   -0.57 2174 |   +3.88 1167 |  George Washington
1265  Caitlin Frost             =  +0.55      217  |   +0.31 1294 |   +0.24 1365 |   +5.28 1055 |  Stony Brook
1266  Jacklynn Hosier           =  +0.55      327  |   +1.27  657 |   -0.72 2300 |   +2.69 1273 |  Vermont
1267  Naylee Cortes             =  +0.55      173  |   +0.06 1499 |   +0.49 1124 |   +8.89  780 |  UNCW
1268  Olivia O'Meally           =  +0.55      123  |   -0.69 2176 |   +1.23  564 |   +6.49  954 |  NJIT
1269  Sophie Sene               =  +0.54      177  |   +0.00 1546 |   +0.54 1088 |  +11.69  637 |  Colorado St.
1270  Hanna Medina Kajevic      =  +0.53      201  |   -1.82 2911 |   +2.35  143 |   +3.37 1209 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Naomy Zonzon-Huyghe       =  +0.53      192  |   -1.06 2474 |   +1.59  386 |   +5.17 1065 |  UC Santa Barbara
1272  Nia Scott                 =  +0.53      339  |   -0.24 1779 |   +0.77  902 |   +6.94  919 |  Bryant
1273  Jada Gay                  =  +0.53      237  |   -0.21 1750 |   +0.74  922 |   +7.17  887 |  Southern Miss.
1274  Sanaa Tripp               =  +0.53      168  |   -0.95 2380 |   +1.48  435 |  +13.85  552 |  St. John's (NY)
1275  Pien Steenbergen          =  +0.53      193  |   -0.38 1923 |   +0.92  772 |   +5.49 1033 |  Texas A&M
1276  Grace Booth               =  +0.53      318  |   +1.05  764 |   -0.52 2125 |   +2.95 1247 |  USC Upstate
1277  Danika Galea              =  +0.53      106  |   +0.08 1470 |   +0.45 1164 |   -3.15 1769 |  Utah St.
1278  Terrayah McCoy            =  +0.53      250  |   +1.25  676 |   -0.72 2296 |   -3.81 1827 |  East Texas A&M
1279  Jordan Barnes             =  +0.53      111  |   +0.56 1107 |   -0.03 1640 |   +4.38 1132 |  Rider
1280  Olivia Kulyk              =  +0.53      239  |   -0.42 1953 |   +0.94  757 |   +4.91 1089 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Winner Bartholomew        =  +0.53      264  |   +0.35 1252 |   +0.18 1441 |   +4.97 1085 |  Georgetown
1282  Bailey Barnhard           =  +0.52      370  |   +0.34 1257 |   +0.18 1435 |   +3.74 1180 |  San Diego St.
1283  Eve Alexander             =  +0.52      181  |   -0.29 1838 |   +0.81  865 |   -0.89 1580 |  FGCU
1284  Alden Yergey              =  +0.52      192  |   +0.81  918 |   -0.28 1897 |   +7.97  840 |  UMBC
1285  Amina Gray                =  +0.52      406  |   -0.16 1702 |   +0.68  974 |   +0.62 1449 |  Arkansas St.
1286  Milana Nenadic            =  +0.52      108  |   +1.05  766 |   -0.53 2133 |   +0.72 1436 |  Seattle U
1287  Morgan Maldonado          =  +0.52      287  |   +0.87  877 |   -0.35 1952 |   +4.89 1092 |  Boise St.
1288  Lev Feiman                =  +0.52      259  |   -0.17 1711 |   +0.68  973 |   +3.59 1195 |  UC San Diego
1289  Indiah Hutchinson         =  +0.52      107  |   +0.53 1123 |   -0.02 1621 |   -0.71 1563 |  Howard
1290  Luisa Vydrova             =  +0.51      300  |   -0.36 1906 |   +0.88  815 |   +4.60 1115 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Chaney Spencer            =  +0.51      204  |   +0.32 1291 |   +0.20 1413 |  +10.21  707 |  Texas A&M
1292  Natalie Ramsey            =  +0.51      124  |   +0.10 1452 |   +0.42 1192 |   +5.88 1004 |  South Dakota
1293  Ayala Oren                =  +0.51      435  |   +0.18 1394 |   +0.34 1265 |   +4.80 1100 |  Duquesne
1294  Breauna Ware              =  +0.51      360  |   +0.32 1282 |   +0.19 1419 |   +3.84 1171 |  Wake Forest
1295  Grace Hintz               =  +0.51      258  |   +1.38  604 |   -0.87 2449 |   +0.17 1494 |  Weber St.
1296  Princess Moody            =  +0.51      380  |   -1.65 2819 |   +2.16  193 |   -4.35 1882 |  Providence
1297  Journee Harris            =  +0.51      102  |   +0.15 1414 |   +0.36 1248 |   -5.22 1959 |  Southeast Mo. St.
1298  Addisen Mastriano         =  +0.51      107  |   +0.14 1426 |   +0.37 1238 |   -5.51 1985 |  Detroit Mercy
1299  Alli Zajac                =  +0.51      186  |   +1.55  517 |   -1.05 2587 |   -7.08 2100 |  Eastern Mich.
1300  Veronaye Charlton         =  +0.50      253  |   -0.04 1588 |   +0.55 1083 |   +2.61 1281 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Carrington Jones          =  +0.50      320  |   +0.73  980 |   -0.22 1838 |  -14.24 2542 |  Southeast Mo. St.
1302  Gabriela Escorial Ferrero =  +0.50      186  |   +0.45 1176 |   +0.05 1561 |   +2.53 1292 |  Seattle U
1303  Jacei Denley              =  +0.50      320  |   -0.31 1857 |   +0.81  864 |   -1.03 1588 |  Lamar University
1304  Francie Morris            =  +0.50      279  |   +0.37 1239 |   +0.13 1486 |   -5.04 1939 |  Samford
1305  Aicha Bah                 =  +0.50      290  |   +0.37 1237 |   +0.13 1490 |   -3.09 1761 |  Washington St.
1306  Anjanae Richardson        =  +0.50      316  |   +0.97  807 |   -0.47 2077 |   +2.92 1250 |  Memphis
1307  Bailey Flavell            =  +0.49      333  |   +0.74  970 |   -0.24 1853 |   -5.13 1948 |  Hawaii
1308  Brittany Harshaw          =  +0.49      386  |   +0.97  803 |   -0.48 2088 |   +7.68  858 |  Kansas
1309  Marta Guilera             =  +0.48      246  |   -0.38 1922 |   +0.87  824 |   -2.82 1741 |  Winthrop
1310  Eleecia Carter            =  +0.48      254  |   +0.97  804 |   -0.49 2099 |   +3.62 1191 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Erin Rodgers              =  +0.48      265  |   +0.77  949 |   -0.29 1901 |   +0.63 1448 |  Fla. Atlantic
1312  Brilee Price              =  +0.48      198  |   -0.37 1913 |   +0.84  847 |   +4.99 1083 |  Austin Peay
1313  Jayci Rath                =  +0.48      196  |   -0.20 1741 |   +0.68  975 |   +3.29 1219 |  St. Thomas (MN)
1314  Jordan Ode                =  +0.47      385  |   +1.18  707 |   -0.70 2284 |   +0.83 1427 |  Georgia Tech
1315  Grace Mbugua              =  +0.47      143  |   +0.21 1369 |   +0.27 1336 |  +23.56  244 |  Louisville
1316  Shakara McCline           =  +0.47      235  |   -0.39 1932 |   +0.87  826 |   +7.42  872 |  Southern Ill.
1317  E'Zaria Adams             =  +0.47      235  |   +1.93  376 |   -1.46 2820 |   -3.94 1841 |  IU Indy
1318  Gabby Mundy               =  +0.47      180  |   +0.46 1169 |   +0.01 1597 |   -0.67 1561 |  Wofford
1319  Ashley Chea               =  +0.47      383  |   +1.75  426 |   -1.29 2741 |   +4.50 1124 |  Princeton
1320  Caroline Mullins          =  +0.47      307  |   +0.95  819 |   -0.48 2093 |   -2.48 1712 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Tahira Muhammad           =  +0.47      183  |   +0.55 1112 |   -0.08 1690 |   +0.79 1431 |  Dartmouth
1322  Alexica Murphy            =  +0.46      265  |   +1.06  758 |   -0.60 2192 |   -3.53 1807 |  South Carolina St.
1323  Carmen Richardson         =  +0.46      290  |   -1.18 2564 |   +1.65  367 |   +4.55 1117 |  ETSU
1324  Cora Horvath              =  +0.46      297  |   +0.43 1192 |   +0.03 1577 |   -1.68 1646 |  East Texas A&M
1325  Dominique Nesland         =  +0.46      257  |   +1.67  465 |   -1.20 2688 |   -5.14 1949 |  Montana
1326  Kate Amelotte             =  +0.46      197  |   -0.52 2041 |   +0.98  725 |   -0.84 1577 |  Creighton
1327  Salma Khedr               =  +0.46      293  |   -0.77 2243 |   +1.23  567 |   +7.44  871 |  UIC
1328  Caroline Dotsey           =  +0.46      311  |   +0.05 1506 |   +0.41 1199 |   +1.73 1347 |  Massachusetts
1329  Ofir Parpara              =  +0.46      121  |   +0.21 1367 |   +0.25 1353 |   -2.25 1693 |  Akron
1330  Alyvia McCorkle           =  +0.46      300  |   +0.72  987 |   -0.26 1876 |   +4.54 1118 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Jasmine Timmerson         =  +0.46      178  |   -0.48 2001 |   +0.94  760 |   +3.60 1192 |  Davidson
1332  Kayla Jones               =  +0.45      308  |   +0.29 1311 |   +0.16 1454 |   +6.38  961 |  LMU (CA)
1333  N'na Konate               =  +0.45      171  |   +0.16 1405 |   +0.28 1323 |   +5.76 1013 |  George Washington
1334  Nila Giraud               =  +0.44      145  |   +0.32 1287 |   +0.12 1495 |   +5.50 1032 |  Siena
1335  Jayla Hearp               =  +0.44      307  |   +0.61 1068 |   -0.17 1780 |   +0.68 1441 |  East Carolina
1336  Emmie Streams-Stevens     =  +0.44      258  |   +0.85  891 |   -0.41 2014 |   -8.67 2214 |  Maine
1337  Mauriana Hashemian-Orr    =  +0.44      107  |   -0.34 1874 |   +0.78  894 |   +8.81  790 |  UC Santa Barbara
1338  Ava Raymond               =  +0.44      253  |   +0.43 1190 |   +0.01 1599 |   +0.94 1417 |  UT Arlington
1339  Savannah Scott            =  +0.44      141  |   +0.57 1098 |   -0.13 1744 |   +6.76  930 |  Auburn
1340  Mikayla Johnson           =  +0.44      168  |   +0.62 1063 |   -0.18 1793 |  +10.46  693 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Diann Jackson             =  +0.44      198  |   +0.56 1099 |   -0.13 1741 |   -5.69 1999 |  Buffalo
1342  Molly Ladwig              =  +0.44      229  |   -0.57 2088 |   +1.00  709 |   +9.42  754 |  Arizona
1343  Chloe Emanga              =  +0.43      106  |   -1.04 2459 |   +1.48  436 |  +10.78  673 |  FIU
1344  Keiara Gregory            =  +0.43      112  |   -0.71 2201 |   +1.14  619 |   +3.78 1177 |  Bethune-Cookman
1345  Aubrey Hishaw             =  +0.43      218  |   -0.78 2256 |   +1.21  581 |   -7.06 2096 |  Oral Roberts
1346  Ritorya Tamilo            =  +0.42      286  |   -0.35 1892 |   +0.78  897 |   -5.48 1984 |  Hawaii
1347  Addy Horsley              =  +0.42      199  |   +0.57 1095 |   -0.15 1762 |   -4.26 1871 |  Utah St.
1348  Mary Amoateng             =  +0.42      472  |   +0.24 1341 |   +0.18 1434 |   +5.37 1044 |  George Mason
1349  Ines Zounia               =  +0.42      123  |   +0.69 1008 |   -0.27 1882 |   +3.24 1228 |  Grand Canyon
1350  Cate MacDonald            =  +0.42      334  |   +0.79  934 |   -0.37 1976 |   -1.78 1656 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Tannika Leger-Walker      =  +0.42      112  |   +0.10 1447 |   +0.31 1288 |  -11.15 2386 |  Omaha
1352  Abbey Vallance            =  +0.41      178  |   -1.51 2747 |   +1.92  275 |   +1.04 1407 |  St. Thomas (MN)
1353  Khloe Ford                =  +0.41      343  |   +1.44  567 |   -1.03 2574 |   +6.97  915 |  Missouri
1354  Hailee Swain              =  +0.41      396  |   +0.20 1373 |   +0.21 1396 |   -3.60 1811 |  Stanford
1355  Damara Allen              =  +0.41      246  |   -0.36 1899 |   +0.77  907 |   -2.58 1719 |  UTSA
1356  Zy Thompson               =  +0.41      191  |   +0.13 1430 |   +0.28 1329 |   +1.22 1385 |  McNeese
1357  Dakota Nap                =  +0.41      209  |   -0.36 1910 |   +0.77  901 |   +0.97 1414 |  Weber St.
1358  Claire Fraser             =  +0.41      337  |   +1.14  722 |   -0.73 2307 |   +1.44 1369 |  Seattle U
1359  Viki Matulevicius         =  +0.41      152  |   +0.30 1300 |   +0.11 1508 |   +0.21 1488 |  Towson
1360  Madison Roman             =  +0.41      387  |   +0.24 1340 |   +0.16 1451 |   +0.07 1499 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kamryn Doty               =  +0.41      311  |   -0.38 1921 |   +0.79  884 |   +2.67 1276 |  Elon
1362  Sophia Loden              =  +0.40      264  |   +0.77  942 |   -0.37 1974 |   -7.12 2103 |  Southern Ind.
1363  Shorna Preston            =  +0.40      115  |   -1.21 2580 |   +1.61  379 |   +5.98  998 |  FIU
1364  Mallory Miller            =  +0.40      131  |   +0.66 1032 |   -0.26 1874 |  +17.06  445 |  Florida
1365  Marisa Chapman            =  +0.40      292  |   -1.00 2420 |   +1.39  471 |   +4.17 1143 |  Yale
1366  Blayke Brackens           =  +0.39      180  |   -0.82 2286 |   +1.21  577 |   -1.22 1607 |  East Texas A&M
1367  Maayan Cohen              =  +0.39      285  |   +0.80  919 |   -0.41 2020 |   +3.36 1210 |  Middle Tenn.
1368  Ava Persichetti           =  +0.39      380  |   +1.30  644 |   -0.91 2486 |  +10.33  702 |  Richmond
1369  Wilma Tuomi               =  +0.39      324  |   -0.36 1905 |   +0.75  915 |   +2.98 1245 |  Iona
1370  Mary Carden               =  +0.39      112  |   -0.10 1639 |   +0.49 1129 |   +1.35 1374 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Abbie Boutilier           =  +0.39      264  |   -1.77 2892 |   +2.16  196 |  -12.89 2482 |  Eastern Ill.
1372  Anaiah Jenkins            =  +0.39      159  |   +0.20 1374 |   +0.19 1425 |   -6.02 2020 |  Radford
1373  Anna Kunzwiler            =  +0.38      226  |   -0.09 1632 |   +0.48 1145 |   -1.56 1634 |  Bucknell
1374  Maeva GAUFFRENET          =  +0.38      203  |   +0.44 1185 |   -0.06 1669 |   +1.11 1399 |  Idaho St.
1375  Kate Wernli               =  +0.38      231  |   +0.42 1199 |   -0.04 1649 |   -3.21 1778 |  New Mexico
1376  Emmy Stout                =  +0.38      283  |   -0.32 1864 |   +0.70  965 |   -4.66 1916 |  Liberty
1377  Kayla Greyvensteyn        =  +0.38      102  |   +1.04  767 |   -0.67 2256 |   -4.69 1920 |  American
1378  Mikaia Litza              =  +0.37      547  |   +1.65  473 |   -1.28 2735 |   +3.13 1235 |  DePaul
1379  Raina McGowens            =  +0.37      318  |   -0.08 1620 |   +0.45 1161 |   +8.88  781 |  Furman
1380  Lizzie Holder             =  +0.37      234  |   +0.20 1379 |   +0.18 1440 |   -8.61 2208 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Ava Miles                 =  +0.37      143  |   +0.73  979 |   -0.36 1963 |  +24.94  214 |  Nebraska
1382  Quinn Eubank              =  +0.37      341  |   +0.01 1539 |   +0.36 1250 |   -8.05 2181 |  Belmont
1383  Jailynn Brill             =  +0.37      279  |   -0.13 1680 |   +0.50 1117 |   -2.04 1678 |  East Texas A&M
1384  Braxcynn Baker            =  +0.37      353  |   -0.10 1635 |   +0.46 1155 |   +5.75 1014 |  Southern Ill.
1385  Peyton White              =  +0.37      127  |   -0.30 1843 |   +0.67  986 |   +0.77 1433 |  Towson
1386  Maria Burliga             =  +0.37      318  |   -0.07 1613 |   +0.44 1170 |   +6.49  953 |  San Francisco
1387  Avery Waddington          =  +0.37      282  |   +0.79  928 |   -0.43 2034 |   -6.53 2060 |  Montana
1388  Alisha Murray             =  +0.36      190  |   -0.96 2388 |   +1.32  511 |  -13.95 2526 |  Alabama A&M
1389  Mary Carter               =  +0.36      393  |   +0.69 1013 |   -0.33 1935 |   +4.88 1093 |  Wake Forest
1390  Jaidyn Gunter             =  +0.36      145  |   -0.61 2116 |   +0.96  743 |   +6.18  981 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Alexandra Eschmeyer       =  +0.36      381  |   +0.07 1484 |   +0.29 1319 |   -6.11 2031 |  Stanford
1392  Frances Ulysse            =  +0.35      252  |   +1.10  729 |   -0.75 2329 |   -0.61 1553 |  Delaware
1393  NaTallia Urlacher         =  +0.35      227  |   -0.48 2006 |   +0.83  851 |   -9.08 2237 |  Saint Mary's (CA)
1394  Deja Evans                =  +0.35      294  |   +0.28 1318 |   +0.07 1546 |   -2.09 1680 |  Saint Joseph's
1395  Ella Ryan                 =  +0.34      144  |   -0.33 1872 |   +0.68  979 |  +18.51  393 |  Arizona St.
1396  Ada Toribio               =  +0.34      419  |   +0.16 1409 |   +0.19 1424 |   +6.36  964 |  VCU
1397  Cortney Howell            =  +0.34      173  |   -0.10 1638 |   +0.44 1171 |   -3.37 1790 |  Manhattan
1398  Aubrie Kierscht           =  +0.34      216  |   -0.48 2003 |   +0.82  857 |   +5.00 1082 |  USC Upstate
1399  Meghan Gentile            =  +0.34      326  |   +0.70  998 |   -0.37 1973 |   +0.80 1429 |  West Ga.
1400  Kaylah Thornton           =  +0.33      205  |   -0.28 1822 |   +0.61 1037 |   -9.66 2275 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Charish Thompson          =  +0.33      231  |   -0.84 2300 |   +1.17  601 |   +1.04 1408 |  Charlotte
1402  Myka Perry                =  +0.33      297  |   -0.23 1773 |   +0.56 1077 |   -3.86 1835 |  SFA
1403  Ivy Brown                 =  +0.33      257  |   -0.04 1586 |   +0.37 1239 |  +12.21  614 |  Fresno St.
1404  Ari Mercado               =  +0.33      135  |   -0.51 2031 |   +0.83  852 |   +3.11 1237 |  William & Mary
1405  Anna Gooden               =  +0.32      309  |   +0.96  812 |   -0.63 2231 |   +6.47  955 |  Kansas
1406  Brecken Snotherly         =  +0.32      421  |   +0.71  994 |   -0.39 1995 |   +5.74 1015 |  High Point
1407  Mia James                 =  +0.32      265  |   +0.01 1538 |   +0.30 1297 |   -4.43 1892 |  Col. of Charleston
1408  Camryn Collins            =  +0.31      250  |   +0.50 1152 |   -0.19 1802 |   +0.48 1461 |  Northeastern
1409  Madison Eddings           =  +0.31      170  |   -0.26 1806 |   +0.57 1061 |  -10.41 2331 |  Jackson St.
1410  Shay Shippen              =  +0.31      206  |   +0.73  978 |   -0.42 2027 |   -5.62 1994 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jenna Villa               =  +0.31      373  |   +0.49 1159 |   -0.18 1790 |   +2.53 1291 |  Oregon St.
1412  Morgan Trigueiro          =  +0.31      173  |   -0.12 1662 |   +0.43 1178 |   +2.50 1295 |  Southern Utah
1413  Yanniah Boyd              =  +0.31      403  |   +0.84  899 |   -0.53 2134 |   -2.44 1707 |  Binghamton
1414  Anisa Akinola             =  +0.31      237  |   -1.36 2668 |   +1.66  360 |   -2.60 1720 |  Queens (NC)
1415  JaKayla Thompson          =  +0.30      247  |   -1.60 2786 |   +1.90  285 |   -5.04 1940 |  Liberty
1416  Tyonna Bailey             =  +0.30      465  |   +0.59 1079 |   -0.29 1905 |   +1.90 1328 |  Saint Louis
1417  Alana Rouser              =  +0.30      175  |   +0.13 1435 |   +0.17 1446 |   +0.20 1489 |  Charlotte
1418  Jovana Jevtovic           =  +0.30      124  |   +0.54 1120 |   -0.24 1848 |  +12.53  606 |  California
1419  Channing Williams         =  +0.29      229  |   -0.48 1997 |   +0.77  906 |  -18.13 2728 |  Delaware St.
1420  Ariella Henigan           =  +0.29      386  |   -0.20 1738 |   +0.49 1120 |   -3.39 1794 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kaitlyn Duhon             =  +0.29      289  |   +1.11  726 |   -0.82 2399 |   +3.72 1181 |  Auburn
1422  Vienna Murray             =  +0.29      111  |   +0.50 1150 |   -0.21 1826 |  +23.59  242 |  Oklahoma
1423  Georgia Simonsen          =  +0.29      280  |   -0.85 2306 |   +1.14  618 |   -6.69 2071 |  Radford
1424  Josie Gilvin              =  +0.29      263  |   +0.09 1466 |   +0.20 1406 |   -1.58 1637 |  Western Ky.
1425  Kylie Diaz                =  +0.28      208  |   -0.34 1881 |   +0.63 1018 |   +0.25 1485 |  UMass Lowell
1426  Elyse MacDonough          =  +0.28      322  |   -0.22 1753 |   +0.50 1118 |   +4.16 1147 |  St. Bonaventure
1427  Marta Moscarella          =  +0.28      169  |   +1.23  688 |   -0.95 2514 |   +5.45 1039 |  Xavier
1428  Madison Huhn              =  +0.28      116  |   +0.65 1041 |   -0.38 1981 |  -12.60 2465 |  UTRGV
1429  Zeryhia Aokuso            =  +0.28      255  |   +0.68 1016 |   -0.41 2013 |   +1.24 1382 |  Gonzaga
1430  Caroline Lyles            =  +0.28      257  |   -0.46 1985 |   +0.74  930 |   -4.56 1905 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Jahda Denis               =  +0.27      476  |   +1.64  477 |   -1.36 2777 |   +1.59 1360 |  Saint Louis
1432  Madison Lepley            =  +0.27      149  |   -0.59 2106 |   +0.87  822 |   -1.49 1629 |  Purdue Fort Wayne
1433  Brooke Suttle             =  +0.27      368  |   +0.64 1046 |   -0.37 1971 |   +5.01 1080 |  Penn
1434  Angel Jones               =  +0.27      313  |   -1.00 2426 |   +1.27  541 |   +1.62 1356 |  Hofstra
1435  Nuria Mucongo             =  +0.27      160  |   -0.70 2188 |   +0.96  742 |  -10.96 2368 |  ULM
1436  Simone Pelish             =  +0.27      241  |   +0.86  883 |   -0.59 2187 |   +1.33 1377 |  Villanova
1437  Rezia Castillo            =  +0.27      316  |   -0.61 2115 |   +0.87  821 |   -2.66 1726 |  East Texas A&M
1438  Shelby Bowman             =  +0.27      212  |   +0.09 1459 |   +0.18 1437 |   -5.60 1991 |  Western Ill.
1439  Teagan Mallegni           =  +0.26      313  |   +0.23 1346 |   +0.03 1576 |  +15.15  498 |  Wisconsin
1440  Julia Leach               =  +0.26      253  |   -1.10 2508 |   +1.37  488 |   +1.11 1400 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Kyndall Hunter            =  +0.26      414  |   +0.77  943 |   -0.51 2117 |   +6.96  917 |  Purdue
1442  Eva Wilkerson             =  +0.26      260  |   -0.53 2051 |   +0.79  882 |   -0.39 1535 |  Towson
1443  Jordyn Hollawell          =  +0.25      102  |   -0.56 2077 |   +0.81  867 |   -5.18 1952 |  American
1444  Amiya Moses               =  +0.25      229  |   -0.49 2007 |   +0.74  927 |   -4.19 1863 |  La Salle
1445  Caitie Gingras            =  +0.25      152  |   -0.14 1685 |   +0.39 1222 |   +4.73 1108 |  Eastern Wash.
1446  Brooklyn Hall             =  +0.25      282  |   +0.34 1265 |   -0.09 1698 |   +2.84 1260 |  Marquette
1447  Jaidyn Harper             =  +0.25      132  |   -0.02 1564 |   +0.26 1337 |   +5.28 1054 |  ETSU
1448  Spela Brecelj             =  +0.25      310  |   +0.26 1330 |   -0.02 1619 |   +6.08  990 |  California Baptist
1449  Bella Hasan               =  +0.24      192  |   +0.66 1031 |   -0.42 2032 |   -0.10 1509 |  Southern Utah
1450  Rebecca Osei-Owusu        =  +0.24      316  |   +0.27 1322 |   -0.03 1639 |   -7.13 2105 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Morgan Sieper             =  +0.24      320  |   +0.03 1521 |   +0.21 1398 |   -2.00 1669 |  Tennessee Tech
1452  Justice Tramble           =  +0.24      212  |   +1.09  739 |   -0.85 2428 |   +1.20 1387 |  Northeastern
1453  Timberlynn Yeast          =  +0.23      103  |   +0.67 1025 |   -0.44 2042 |   +2.31 1307 |  Robert Morris
1454  Miyah Brown               =  +0.23      342  |   +0.43 1195 |   -0.20 1813 |   +8.11  823 |  UIC
1455  Ramiah Augurson           =  +0.23      258  |   -1.23 2592 |   +1.46  441 |   +6.59  942 |  Southern Miss.
1456  Sydney Mobley             =  +0.23      196  |   -0.09 1631 |   +0.32 1285 |  +16.44  460 |  Ohio St.
1457  Kennedy Langham           =  +0.23      229  |   -1.06 2479 |   +1.29  524 |   -0.81 1575 |  Southern Miss.
1458  Jalayah Ingram            =  +0.23      192  |   +1.20  699 |   -0.98 2528 |   +9.62  742 |  Texas Tech
1459  Naya Ojukwu               =  +0.22      153  |   +0.24 1339 |   -0.02 1627 |  +10.61  686 |  California
1460  Rayna Williams            =  +0.22      233  |   -1.92 2946 |   +2.15  200 |  -10.26 2318 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Isabel Joao               =  +0.22      321  |   -0.94 2370 |   +1.16  610 |   +1.35 1376 |  UTEP
1462  Emani Bennett             =  +0.22      400  |   +1.30  643 |   -1.08 2610 |   -8.18 2188 |  Kansas City
1463  Isabella Casey            =  +0.22      233  |   +0.96  809 |   -0.74 2322 |   +0.70 1437 |  Bucknell
1464  Sienna Wolfe              =  +0.22      179  |   +0.69 1006 |   -0.48 2085 |   -5.15 1950 |  Wofford
1465  Maggie Cavanaugh          =  +0.22      408  |   -0.49 2013 |   +0.71  959 |   +3.94 1161 |  New Hampshire
1466  Kassidy Thompson          =  +0.21      245  |   -0.57 2093 |   +0.79  886 |   +4.86 1095 |  New Hampshire
1467  Holland Harris            =  +0.21      148  |   -0.52 2042 |   +0.74  932 |  +12.10  621 |  Clemson
1468  Yana Karamfilova          =  +0.21      177  |   +0.01 1541 |   +0.20 1403 |   -5.64 1996 |  Pacific
1469  Kamille Brown             =  +0.21      269  |   +0.90  858 |   -0.69 2268 |   -1.64 1641 |  Western Ky.
1470  Jada Kennedy              =  +0.21      167  |   +1.53  525 |   -1.32 2762 |   +7.15  890 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Aili Tanke                =  +0.20      354  |   -0.44 1967 |   +0.64 1003 |   -7.29 2120 |  Nevada
1472  Alexis Leyva              =  +0.20      355  |   -1.03 2451 |   +1.23  566 |   -1.67 1645 |  Wichita St.
1473  Mia Hammonds              =  +0.20      296  |   -0.92 2354 |   +1.11  640 |   -3.95 1843 |  UTSA
1474  Julia Wilson              =  +0.19      120  |   +1.31  640 |   -1.11 2627 |   +4.34 1136 |  Gonzaga
1475  Whitney Stafford          =  +0.19      342  |   +0.43 1189 |   -0.24 1849 |  -11.93 2431 |  Kent St.
1476  Ruke Ogbevire             =  +0.19      119  |   +0.27 1321 |   -0.08 1688 |   -1.49 1630 |  Sam Houston
1477  Sania Richardson          =  +0.19      326  |   -0.38 1924 |   +0.57 1064 |   +4.84 1097 |  Auburn
1478  Megan Hollingsworth       =  +0.19      330  |   -0.57 2092 |   +0.76  912 |   +4.20 1140 |  Boston College
1479  Jahzara Green             =  +0.18       99  |   -0.82 2288 |   +1.01  707 |   -4.57 1908 |  Saint Joseph's
1480  Aleah Snead               =  +0.18      299  |   +0.17 1399 |   +0.01 1593 |   -1.92 1663 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Aliyah Duval              =  +0.18      182  |   +0.09 1462 |   +0.09 1524 |  -10.62 2343 |  Oral Roberts
1482  Adora Nwude               =  +0.18      222  |   -0.27 1812 |   +0.45 1165 |   +4.53 1121 |  Wake Forest
1483  Paula Tirado              =  +0.18      116  |   -0.31 1858 |   +0.49 1128 |   +6.30  968 |  San Francisco
1484  Isla Juffermans           =  +0.17      257  |   +0.02 1533 |   +0.16 1459 |   -4.45 1896 |  Col. of Charleston
1485  Dayana Mendes             =  +0.17      190  |   +0.65 1043 |   -0.47 2080 |  +17.27  438 |  Miami (FL)
1486  Bailey Tabeling           =  +0.17      254  |   +0.15 1418 |   +0.02 1583 |   -2.96 1753 |  Ohio
1487  Kameryn Dorsey            =  +0.17      259  |   -0.32 1863 |   +0.49 1126 |   -0.79 1571 |  Binghamton
1488  Taia McMechan             =  +0.17      216  |   +0.07 1476 |   +0.09 1525 |   -1.02 1584 |  Sacred Heart
1489  Amaya Redd                =  +0.17      232  |   -0.96 2389 |   +1.12  628 |   +1.90 1327 |  Tennessee Tech
1490  Elizabeth Archer          =  +0.16      186  |   +0.86  881 |   -0.70 2279 |   -7.39 2124 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Torin Rogers              =  +0.16      299  |   -0.57 2091 |   +0.74  931 |   -5.18 1953 |  App State
1492  KLEIGHONNA.GRABLE         =  +0.16      131  |   -1.24 2600 |   +1.40  467 |   -7.00 2092 |  South Carolina St.
1493  Lamiracle Lebon           =  +0.16      197  |   -0.05 1596 |   +0.21 1395 |   -4.03 1848 |  Pacific
1494  Jorah Eppley              =  +0.16      325  |   +0.95  824 |   -0.79 2364 |  -12.16 2443 |  Stetson
1495  Jade Rucker               =  +0.16      217  |   -1.42 2705 |   +1.58  389 |   +4.77 1105 |  Austin Peay
1496  Joy Madison-Key           =  +0.16      294  |   -0.61 2119 |   +0.77  905 |  +11.45  647 |  Louisiana Tech
1497  Sienna Dauer              =  +0.15      196  |   -0.66 2157 |   +0.81  869 |   +7.60  864 |  UNCW
1498  Aspen Caldwell            =  +0.15      381  |   -0.12 1667 |   +0.28 1330 |   +0.14 1497 |  Idaho St.
1499  Danni Scully              =  +0.15      144  |   +0.99  794 |   -0.84 2414 |   +0.50 1459 |  Ohio
1500  Emma Zuniga               =  +0.15      278  |   +1.13  724 |   -0.98 2530 |  -14.41 2553 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Imani Daniel              =  +0.15      326  |   +0.22 1351 |   -0.07 1685 |   -1.88 1660 |  Louisiana
1502  Jayla Constant            =  +0.15      308  |   +0.01 1543 |   +0.14 1478 |   -3.41 1795 |  UNLV
1503  Aliyah Green              =  +0.14      156  |   -0.43 1960 |   +0.57 1069 |   -8.65 2212 |  North Dakota
1504  Hannah Robbins            =  +0.14      264  |   -0.05 1597 |   +0.19 1420 |   -0.52 1544 |  Weber St.
1505  Amani Jenkins             =  +0.14      107  |   -0.53 2046 |   +0.67  984 |  +19.89  343 |  Virginia Tech
1506  Chloe Oliver              =  +0.14      304  |   +1.55  514 |   -1.42 2802 |   -0.32 1527 |  Cleveland St.
1507  Oralye Kiefer             =  +0.14      292  |   -0.19 1736 |   +0.33 1267 |   -3.16 1771 |  Sacred Heart
1508  Aroa Mangas               =  +0.14      124  |   -0.35 1884 |   +0.49 1133 |   -9.28 2249 |  South Alabama
1509  Jayden McBride            =  +0.14      201  |   +0.62 1062 |   -0.48 2089 |   -3.94 1842 |  App State
1510  Miriam Diala              =  +0.14      108  |   +1.50  540 |   -1.37 2779 |   -1.86 1658 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kya Smith                 =  +0.13      297  |   -0.16 1710 |   +0.30 1307 |   +1.64 1354 |  Army West Point
1512  Ciniya Moore              =  +0.13      287  |   +0.98  800 |   -0.85 2418 |   +4.35 1134 |  Yale
1513  Noelle Anthon             =  +0.13      100  |   -0.32 1869 |   +0.45 1160 |   +9.94  718 |  Marquette
1514  Mar'Cyah Willis           =  +0.13      136  |   +0.15 1416 |   -0.02 1624 |   -4.26 1872 |  Sam Houston
1515  Mackenzie Wright-Rawls    =  +0.13      258  |   -0.76 2232 |   +0.88  811 |   +5.21 1060 |  NJIT
1516  Olivia Brown              =  +0.12      312  |   +0.56 1100 |   -0.44 2045 |  -15.00 2592 |  Wright St.
1517  Ema Rychtecka             =  +0.12      203  |   +0.87  873 |   -0.75 2323 |   -1.59 1639 |  Delaware
1518  Aliya McIver              =  +0.12      324  |   -0.45 1973 |   +0.57 1063 |   +1.56 1362 |  Rider
1519  TeSani Green              =  +0.12      125  |   +0.18 1388 |   -0.06 1670 |   -1.39 1617 |  Lamar University
1520  Kailyn Gilbert            =  +0.11      428  |   -0.74 2223 |   +0.86  835 |   +6.01  995 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Kimora Jenkins            =  +0.11      105  |   +0.18 1393 |   -0.07 1676 |   -2.91 1750 |  Mercer
1522  Kyndal Graham             =  +0.11      189  |   +0.03 1526 |   +0.08 1536 |   +3.48 1204 |  North Texas
1523  Elli Porter               =  +0.11      104  |   -0.15 1699 |   +0.26 1345 |   -7.50 2130 |  Wofford
1524  My'Asia Young             =  +0.10      226  |   -0.11 1652 |   +0.21 1394 |   +6.65  939 |  Western Caro.
1525  Bailey Timmons            =  +0.10      278  |   -0.38 1919 |   +0.48 1140 |   -1.93 1665 |  Louisiana
1526  Ally Timm                 =  +0.10      455  |   +0.70 1003 |   -0.60 2196 |   +3.25 1225 |  DePaul
1527  Taja Bennett              =  +0.10      145  |   +0.22 1358 |   -0.12 1733 |   +0.15 1495 |  SFA
1528  Nohealani Stores          =  +0.09      117  |   -0.87 2317 |   +0.96  748 |   +5.43 1040 |  UC Irvine
1529  Aniyah Riddell            =  +0.09      134  |   +0.51 1139 |   -0.42 2030 |   +8.07  830 |  Idaho
1530  Kate Holmquist            =  +0.09      125  |   -0.76 2241 |   +0.86  834 |   -5.29 1966 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Faith McCallop            =  +0.09      186  |   +0.07 1479 |   +0.02 1589 |   -2.15 1686 |  Central Ark.
1532  Quinn Vice                =  +0.09      306  |   +0.23 1348 |   -0.14 1753 |   -3.86 1834 |  Drake
1533  Delaney White             =  +0.09      223  |   -0.77 2245 |   +0.86  830 |   +2.72 1269 |  UC Irvine
1534  Vera Söderblom            =  +0.09      209  |   -0.14 1688 |   +0.23 1374 |   +1.62 1357 |  USC Upstate
1535  Marina Radocaj            =  +0.08      159  |   -0.51 2030 |   +0.59 1046 |   -4.68 1919 |  Pacific
1536  Ave Odegard               =  +0.08      142  |   +0.39 1222 |   -0.31 1919 |  -10.22 2316 |  Saint Mary's (CA)
1537  Kenley McCarn             =  +0.08      366  |   +0.33 1266 |   -0.25 1857 |   -9.34 2255 |  Belmont
1538  Jaety Mandaquit           =  +0.08      153  |   -0.21 1743 |   +0.29 1317 |   +3.69 1183 |  Sacramento St.
1539  Jami Hill                 =  +0.08      209  |   +0.89  859 |   -0.81 2384 |  +18.60  389 |  Pittsburgh
1540  Kamari Sims               =  +0.08      280  |   +0.97  806 |   -0.89 2460 |   +3.27 1222 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Olivia Downs              =  +0.08      281  |   -0.20 1740 |   +0.28 1324 |   +3.19 1232 |  South Dakota
1542  Markayla Holland          =  +0.08      376  |   -0.86 2315 |   +0.94  759 |   +1.35 1375 |  Ga. Southern
1543  Kiara Croskey             =  +0.08      268  |   -1.29 2629 |   +1.36  490 |   +4.40 1131 |  Austin Peay
1544  Maria Konstantinidou      =  +0.07      122  |   -0.15 1695 |   +0.23 1381 |   +2.42 1300 |  San Diego St.
1545  Paula Lopez               =  +0.07      469  |   -0.07 1607 |   +0.14 1479 |   -3.27 1781 |  Detroit Mercy
1546  Apostolia Zormpala        =  +0.07      120  |   +0.90  856 |   -0.82 2401 |   -3.51 1804 |  UTEP
1547  Khloe Miller              =  +0.07      195  |   -0.24 1785 |   +0.32 1284 |   -1.31 1610 |  Temple
1548  Jaeda Wilson              =  +0.07      246  |   -0.22 1766 |   +0.30 1313 |   +2.40 1301 |  George Washington
1549  Taelar Felton             =  +0.07      156  |   -0.10 1645 |   +0.17 1442 |  -26.17 3014 |  Southern U.
1550  Katie Diao                =  +0.07      148  |   +0.40 1215 |   -0.33 1937 |   +3.66 1186 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Zuri Ransom               =  +0.07      240  |   -0.72 2209 |   +0.79  883 |   -1.40 1619 |  Western Mich.
1552  Keyarah Rainey            =  +0.06      125  |   +0.79  931 |   -0.73 2303 |   +1.20 1386 |  Towson
1553  Sophia Mindermann         =  +0.05      285  |   +0.21 1368 |   -0.15 1767 |   -5.94 2012 |  Pacific
1554  Khadee Hession            =  +0.05      296  |   -0.11 1650 |   +0.16 1455 |  +13.09  584 |  Tulane
1555  Kobi Barnes               =  +0.05      264  |   +1.05  765 |   -1.00 2543 |   +0.89 1424 |  West Ga.
1556  Briana Rivera             =  +0.05      341  |   +0.08 1469 |   -0.03 1641 |   -6.80 2080 |  Samford
1557  Tayla Barros              =  +0.05      213  |   -0.95 2381 |   +1.00  715 |   -6.40 2048 |  Troy
1558  Mahogany Chandler-Roberts =  +0.05      496  |   +1.58  502 |   -1.53 2851 |   +6.60  941 |  UCF
1559  Ada Anamekwe              =  +0.05      233  |   -0.69 2183 |   +0.74  923 |   +0.54 1455 |  Mercer
1560  Sam Wills                 =  +0.05      115  |   +0.09 1461 |   -0.04 1650 |   -2.79 1738 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Maren Schmotzer           =  +0.05      187  |   -0.92 2355 |   +0.97  736 |   -8.64 2209 |  UNI
1562  Kayla Mount               =  +0.05      229  |   +0.87  878 |   -0.82 2394 |   +4.02 1154 |  Western Caro.
1563  Maria Messling            =  +0.05      214  |   +0.01 1534 |   +0.03 1575 |   -4.80 1927 |  Western Ill.
1564  Brianna Hill              =  +0.04      186  |   -0.63 2137 |   +0.67  981 |  -19.77 2812 |  Chicago St.
1565  Izzy Pugh                 =  +0.04      251  |   +0.65 1042 |   -0.61 2202 |   -4.50 1902 |  Milwaukee
1566  Xiao Zhang                =  +0.04      183  |   -0.01 1559 |   +0.05 1563 |   +9.61  744 |  Iowa St.
1567  Tiana Thompson            =  +0.04      316  |   -0.18 1728 |   +0.22 1385 |   -4.19 1864 |  La Salle
1568  Mari Milton               =  +0.04      422  |   -0.07 1608 |   +0.10 1511 |   -1.32 1611 |  Wichita St.
1569  Macie Taylor              =  +0.04      403  |   +0.62 1057 |   -0.59 2183 |   -0.43 1538 |  Cleveland St.
1570  Jordan Jones              =  +0.03      145  |   -0.61 2121 |   +0.64 1002 |   +5.94 1000 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Mia Gaines                =  +0.03      132  |   -0.49 2012 |   +0.52 1103 |   +3.81 1174 |  Southern Ill.
1572  Anna Habra                =  +0.03      290  |   -0.86 2313 |   +0.89  804 |   -9.30 2253 |  Eastern Mich.
1573  Cloe Vecina               =  +0.03      352  |   +0.72  986 |   -0.69 2272 |   +3.98 1158 |  Yale
1574  Geren Hawthorne           =  +0.03      107  |   -0.35 1895 |   +0.38 1226 |   -9.50 2266 |  Jacksonville
1575  Rayne Wright              =  +0.03      201  |   +1.51  537 |   -1.48 2832 |   +8.35  805 |  Richmond
1576  Taylor Spencer            =  +0.02      138  |   +0.57 1096 |   -0.55 2146 |   -1.03 1587 |  Sam Houston
1577  Sophia LeGoullon          =  +0.02      123  |   -0.61 2114 |   +0.63 1014 |   +2.07 1319 |  William & Mary
1578  Kiera Healy               =  +0.02      100  |   -0.65 2153 |   +0.68  977 |   +6.43  959 |  Eastern Ky.
1579  Myah Hazelton             =  +0.02      166  |   -1.04 2455 |   +1.06  674 |  +11.99  625 |  Rice
1580  Isobel Bunyan             =  +0.02      133  |   -1.00 2424 |   +1.02  698 |   -1.04 1589 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Brynn Lusby               =  +0.02      152  |   -0.13 1678 |   +0.15 1469 |   -2.66 1727 |  North Ala.
1582  Colleen Besachio          =  +0.02      202  |   +0.04 1512 |   -0.02 1623 |   +1.78 1341 |  Rider
1583  Liz Freihofer             =  +0.02      440  |   -0.38 1917 |   +0.39 1216 |   +2.77 1266 |  Eastern Ky.
1584  Savannah White            =  +0.02      314  |   -0.22 1755 |   +0.24 1372 |  -12.29 2449 |  Penn St.
1585  Atlee Vanesko             =  +0.02      136  |   +0.59 1085 |   -0.57 2168 |  +19.07  364 |  Ohio St.
1586  Zhen Craft                =  +0.02      159  |   +0.10 1444 |   -0.09 1701 |  +21.99  284 |  Tennessee
1587  Martina Boba              =  +0.02      284  |   -0.38 1918 |   +0.39 1219 |   +5.72 1018 |  Bryant
1588  Taylor Rietveld           =  +0.01      117  |   +0.13 1432 |   -0.11 1723 |   -1.93 1664 |  North Texas
1589  Eva Bradshaw              =  +0.01      128  |   +0.32 1290 |   -0.31 1918 |   -6.00 2018 |  Stetson
1590  Jala Wilson               =  +0.01      244  |   -0.61 2117 |   +0.62 1031 |   +0.69 1439 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Sofia Vitucci             =  +0.00      366  |   +1.76  424 |   -1.76 2934 |   -4.31 1878 |  Canisius
1592  Morgan Borgstadt          =  +0.00      258  |   -1.83 2917 |   +1.84  302 |   -2.98 1755 |  UIW
1593  Tamar Bargal              =  +0.00      136  |   -0.10 1637 |   +0.10 1516 |   -3.65 1814 |  San Jose St.
1594  Olivia Rodrigues          =  -0.01      269  |   -0.21 1745 |   +0.20 1402 |   -5.20 1955 |  Providence
1595  Rosalie Esser             =  -0.01      158  |   -0.03 1572 |   +0.02 1581 |   +3.93 1163 |  San Diego
1596  Quinn Boettinger          =  -0.01      215  |   -0.11 1649 |   +0.10 1520 |   -7.84 2164 |  Navy
1597  Aryelle Stevens           =  -0.01      215  |   +0.62 1058 |   -0.63 2225 |  -11.48 2405 |  Georgia St.
1598  Laura Silva               =  -0.01      308  |   -1.07 2482 |   +1.05  677 |   -4.94 1933 |  Winthrop
1599  Ma'Riya Vincent           =  -0.01      338  |   -0.20 1737 |   +0.18 1429 |   -0.61 1555 |  Wichita St.
1600  Desireck Nieves           =  -0.02      352  |   -0.47 1993 |   +0.46 1158 |  -13.15 2493 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Karolina Padilla          =  -0.02      199  |   -1.35 2663 |   +1.33  504 |  -10.60 2341 |  Denver
1602  Celeste Harper            =  -0.02      231  |   -0.11 1654 |   +0.09 1523 |   -3.74 1818 |  Manhattan
1603  Emily Bratton             =  -0.02      253  |   +0.32 1278 |   -0.34 1946 |   +2.91 1251 |  Marshall
1604  Anna Wypych               =  -0.02      131  |   +0.23 1345 |   -0.26 1864 |  +17.68  419 |  Michigan St.
1605  Jorey Buwalda             =  -0.02      162  |   +0.52 1133 |   -0.55 2144 |   +0.49 1460 |  Green Bay
1606  Payton Dulin              =  -0.02      252  |   +1.24  683 |   -1.26 2727 |   -6.04 2023 |  Quinnipiac
1607  Lucia Sotelo Miguez       =  -0.03      131  |   -0.80 2274 |   +0.77  900 |   +1.12 1398 |  VCU
1608  Claudia Fiel              =  -0.03      303  |   -0.50 2023 |   +0.47 1149 |   +3.71 1182 |  Iona
1609  Dany Diaz                 =  -0.03      247  |   -0.94 2372 |   +0.91  786 |   +5.38 1043 |  Siena
1610  Myriam Traore             =  -0.03      238  |   -0.50 2020 |   +0.47 1153 |   -0.23 1521 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Jailah Pelly              =  -0.03      339  |   +0.45 1182 |   -0.48 2087 |  -10.82 2351 |  Ark.-Pine Bluff
1612  Alexis Eberz              =  -0.03      221  |   +0.82  909 |   -0.85 2429 |   -0.72 1564 |  Villanova
1613  Claudia Lazaro            =  -0.03      235  |   -0.34 1877 |   +0.31 1293 |   -5.24 1960 |  New Haven
1614  Haeli Tart                =  -0.03      133  |   -0.94 2374 |   +0.91  789 |   +3.96 1159 |  Southern Ill.
1615  Komari Booker             =  -0.04      105  |   +0.64 1045 |   -0.68 2262 |   -3.51 1805 |  NIU
1616  Rylee Bess                =  -0.04      326  |   -1.30 2637 |   +1.27  548 |   +4.85 1096 |  High Point
1617  Ariadna Termis            =  -0.04      304  |   +0.26 1329 |   -0.30 1910 |   -0.55 1549 |  Georgia Tech
1618  Karsyn Norman             =  -0.04      414  |   +0.56 1102 |   -0.60 2194 |   -7.19 2109 |  Ball St.
1619  Deborah Ogayemi           =  -0.04      276  |   -1.20 2573 |   +1.15  612 |   -1.67 1644 |  Sam Houston
1620  Zynaye Henry              =  -0.04      105  |   -0.45 1972 |   +0.40 1205 |   -5.27 1965 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Aisha Dabo                =  -0.04      160  |   -0.25 1790 |   +0.21 1399 |   +1.41 1372 |  Drexel
1622  Kayla Cleaveland          =  -0.05      384  |   -0.48 1996 |   +0.43 1177 |   +1.03 1410 |  Ga. Southern
1623  Reagan Bender             =  -0.05      127  |   -0.00 1548 |   -0.05 1653 |  +17.57  422 |  Louisville
1624  Taliah Cornish            =  -0.05      107  |   +0.08 1472 |   -0.12 1739 |   +0.66 1445 |  Charlotte
1625  Clearia Peterson          =  -0.05      168  |   -0.78 2257 |   +0.73  939 |   +3.45 1205 |  Austin Peay
1626  Jim'Miyah Branton         =  -0.05      275  |   -0.79 2260 |   +0.74  929 |   +3.14 1234 |  Austin Peay
1627  Karina Gordon             =  -0.06      294  |   -0.15 1698 |   +0.10 1518 |   -2.60 1722 |  FGCU
1628  Sara Schmerbach           =  -0.06      187  |   +0.52 1129 |   -0.59 2181 |   -3.00 1758 |  Santa Clara
1629  Nayli Padilla             =  -0.07      292  |   +0.09 1465 |   -0.15 1766 |   +2.31 1308 |  San Diego St.
1630  Carsyn Swaney             =  -0.07      170  |   -0.29 1832 |   +0.22 1388 |   -3.45 1799 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Justice Zimmerman         =  -0.07      128  |   -0.72 2208 |   +0.65  994 |   +6.11  988 |  Western Caro.
1632  Destiny Whitaker          =  -0.08      111  |   +0.03 1522 |   -0.11 1724 |   +0.36 1473 |  UIW
1633  Klarissa Goode            =  -0.08      146  |   +0.94  828 |   -1.02 2571 |   -3.91 1838 |  Binghamton
1634  Georgi Buzzetti           =  -0.08      125  |   +0.37 1242 |   -0.45 2059 |   -6.03 2022 |  North Florida
1635  Johanna Flores            =  -0.08      182  |   -0.15 1690 |   +0.06 1550 |   -3.43 1797 |  Iona
1636  Julia Corsentino          =  -0.09      244  |   +0.01 1535 |   -0.10 1707 |   -4.36 1885 |  Marist
1637  Nicole Steiner            =  -0.09      189  |   -0.07 1612 |   -0.01 1618 |   +4.59 1116 |  UC Santa Barbara
1638  Sanai Tyler               =  -0.09      139  |   -0.80 2275 |   +0.71  952 |   +5.19 1062 |  Monmouth
1639  Madilyn Dogs              =  -0.09      272  |   -1.04 2460 |   +0.95  751 |   +3.39 1207 |  NJIT
1640  Evelyn Martyn             =  -0.09      124  |   +0.36 1246 |   -0.45 2061 |   +0.32 1479 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Jada Williams             =  -0.09      193  |   +0.30 1302 |   -0.39 2002 |   -7.90 2168 |  Milwaukee
1642  Kanija Daniel             =  -0.10      296  |   +0.17 1396 |   -0.27 1880 |  +12.87  592 |  Tulane
1643  Lucia Navarro             =  -0.10      155  |   -0.53 2054 |   +0.44 1173 |   -7.51 2131 |  Tarleton St.
1644  Emma Deste                =  -0.10      135  |   -1.06 2478 |   +0.96  744 |  -11.16 2388 |  North Ala.
1645  Lanaijha Johnson          =  -0.10      205  |   -0.52 2039 |   +0.42 1189 |   -2.99 1757 |  Sam Houston
1646  Dorja Zaja                =  -0.10      131  |   -0.49 2015 |   +0.39 1223 |  +12.13  617 |  Wisconsin
1647  Macie Brown               =  -0.10      106  |   -0.34 1875 |   +0.23 1373 |   -5.10 1944 |  Utah St.
1648  Jamila Ray                =  -0.11      170  |   -0.02 1569 |   -0.08 1693 |   -3.83 1829 |  Western Ky.
1649  Ava Gugliuzza             =  -0.11      374  |   +0.49 1156 |   -0.60 2195 |   -3.48 1801 |  SIUE
1650  Cora Olsen                =  -0.11      227  |   -1.40 2693 |   +1.28  531 |   -8.10 2186 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Isabella Miljkovic        =  -0.11      105  |   -0.11 1647 |   -0.01 1612 |   -1.43 1621 |  Western Mich.
1652  Brenna Burk               =  -0.11      268  |   -0.49 2016 |   +0.38 1229 |  -11.41 2398 |  Little Rock
1653  Amy Jakpa                 =  -0.12      166  |   -0.71 2200 |   +0.59 1045 |   -5.97 2015 |  UNC Greensboro
1654  Alanna Benoit             =  -0.12      159  |   -0.66 2158 |   +0.54 1087 |   -5.87 2011 |  Quinnipiac
1655  Brooke Winchester         =  -0.12      231  |   -0.22 1762 |   +0.10 1517 |   -5.44 1981 |  North Florida
1656  Lina Falk                 =  -0.12      357  |   -0.31 1852 |   +0.19 1423 |   +2.84 1258 |  Pepperdine
1657  Sadie Sin                 =  -0.12      304  |   +1.15  720 |   -1.27 2730 |   +2.12 1316 |  UC San Diego
1658  Amy Kurkowski             =  -0.12      300  |   -0.36 1901 |   +0.24 1366 |   -3.11 1766 |  North Ala.
1659  Mia Bergstrom             =  -0.12      402  |   +0.35 1255 |   -0.47 2074 |   +0.80 1430 |  Saint Louis
1660  D'Myjah Bolds             =  -0.12      422  |   +1.84  401 |   -1.96 3006 |   +1.14 1396 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Kaelyn Carroll            =  -0.12      100  |   -0.71 2207 |   +0.59 1047 |  +21.59  294 |  Washington
1662  Allyson Ferguson          =  -0.13      174  |   -0.87 2324 |   +0.75  919 |   -1.87 1659 |  Arkansas St.
1663  Peris Smith               =  -0.13      169  |   -0.33 1871 |   +0.20 1404 |  -10.56 2339 |  Campbell
1664  Tierney Kelsey            =  -0.13      315  |   +0.89  861 |   -1.02 2568 |   +2.88 1254 |  Memphis
1665  Stanislava Kabernick      =  -0.13      105  |   -0.08 1616 |   -0.06 1662 |   -0.17 1517 |  Middle Tenn.
1666  Yirsy Quéliz              =  -0.13      271  |   -0.69 2182 |   +0.56 1076 |   -0.77 1568 |  Northeastern
1667  Kiyoko Proctor            =  -0.13      378  |   -0.71 2202 |   +0.58 1060 |   -3.63 1812 |  SIUE
1668  Claudia Clement Marsan    =  -0.13      123  |   +0.78  941 |   -0.91 2487 |   -3.32 1784 |  Marist
1669  Heidur Karlsdottir        =  -0.13      168  |   +0.51 1143 |   -0.64 2237 |  +12.12  619 |  Colorado St.
1670  Elyse Mitchell            =  -0.14      206  |   -0.45 1976 |   +0.31 1287 |  -10.41 2330 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Mya Nicholson             =  -0.14      218  |   -0.88 2331 |   +0.74  924 |  -10.51 2336 |  UNI
1672  Maya Linton               =  -0.14      134  |   -0.25 1794 |   +0.11 1505 |   -4.29 1874 |  UTSA
1673  Sydney Bass               =  -0.14      254  |   -0.78 2255 |   +0.64 1006 |   -4.90 1930 |  Loyola Maryland
1674  Nevaeh Parrish            =  -0.14      161  |   -0.25 1797 |   +0.11 1506 |   +4.73 1107 |  Eastern Wash.
1675  CJ Wilson                 =  -0.15      314  |   -0.35 1889 |   +0.20 1400 |  -10.22 2315 |  South Alabama
1676  Maya Thompson             =  -0.15      163  |   +1.82  406 |   -1.97 3009 |   -5.36 1974 |  New Mexico
1677  Malia Tharpe              =  -0.15      203  |   +0.40 1214 |   -0.55 2152 |   +4.80 1101 |  FIU
1678  Ariana Meriedy            =  -0.15      207  |   +0.13 1433 |   -0.28 1888 |   -1.58 1638 |  Temple
1679  Maya Woodson              =  -0.15      212  |   -0.87 2320 |   +0.72  950 |   -3.44 1798 |  Hampton
1680  Chloe Mann                =  -0.15      305  |   -0.30 1849 |   +0.15 1473 |   +1.27 1381 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Peyton Jones              =  -0.15      266  |   -0.41 1949 |   +0.26 1348 |   +7.74  856 |  Utah
1682  Arianna Jackson           =  -0.16      330  |   -0.56 2082 |   +0.41 1204 |   +7.38  878 |  Iowa St.
1683  Olivia Stephens           =  -0.16      142  |   -0.17 1715 |   +0.01 1594 |   -0.86 1578 |  Utah Valley
1684  Julianna Almeida          =  -0.16      342  |   +1.65  469 |   -1.82 2952 |   -8.18 2190 |  Navy
1685  Jordan Thomas             =  -0.16      174  |   +0.04 1508 |   -0.21 1821 |  +12.41  609 |  Georgia
1686  Ashlynn Brooke            =  -0.16      278  |   +0.26 1327 |   -0.43 2037 |   -5.85 2008 |  NIU
1687  Tristen Taylor            =  -0.16      354  |   -0.03 1571 |   -0.13 1748 |   +0.25 1484 |  Temple
1688  Cate Carlson              =  -0.17      300  |   -0.49 2008 |   +0.32 1277 |   -7.65 2146 |  Radford
1689  Sara Lewis                =  -0.17      360  |   +0.38 1229 |   -0.55 2148 |   +2.71 1271 |  George Washington
1690  Tanyuel Welch             =  -0.17      290  |   +1.25  674 |   -1.42 2805 |   +5.34 1049 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Bella Pucci               =  -0.17      457  |   -0.52 2037 |   +0.35 1260 |   -2.71 1732 |  Binghamton
1692  Hilary Fuller             =  -0.17      130  |   -0.65 2154 |   +0.48 1136 |   +7.35  879 |  Oregon
1693  Jazzy Wilkerson           =  -0.18      246  |   -0.91 2349 |   +0.73  935 |   -1.51 1631 |  Idaho St.
1694  Jasmynne Gibson           =  -0.18      227  |   +0.17 1401 |   -0.34 1949 |   +9.01  776 |  UCF
1695  Diamond Watters           =  -0.18      160  |   +0.68 1019 |   -0.86 2432 |   -1.57 1635 |  Towson
1696  Jasmine Nivar             =  -0.18      199  |   -0.12 1668 |   -0.06 1665 |   +5.38 1042 |  Florida St.
1697  Camri Hobbs               =  -0.18      201  |   +0.21 1364 |   -0.40 2005 |   +4.67 1110 |  Western Caro.
1698  Claire Sheppard           =  -0.19      208  |   -0.18 1725 |   -0.01 1611 |   -4.38 1888 |  South Dakota St.
1699  Sofia Wilson              =  -0.19      328  |   -0.05 1600 |   -0.13 1747 |   -6.94 2090 |  Mercyhurst
1700  Tatum Boettjer            =  -0.19      108  |   +0.04 1509 |   -0.23 1844 |   -1.91 1662 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Abby Jegede               =  -0.19      258  |   -1.05 2462 |   +0.85  839 |   -4.21 1868 |  Col. of Charleston
1702  Jadeah Marshall           =  -0.19      126  |   -0.15 1693 |   -0.05 1655 |   -6.34 2044 |  Buffalo
1703  Sydney Huber              =  -0.20      318  |   +1.97  367 |   -2.16 3052 |   +9.26  760 |  Murray St.
1704  Toni Smith                =  -0.20      113  |   +0.38 1230 |   -0.58 2176 |   -7.54 2135 |  American
1705  Maja Rohkohl              =  -0.20      173  |   -0.18 1726 |   -0.02 1625 |   +4.16 1146 |  Duquesne
1706  Mariah Sain               =  -0.20      316  |   -0.82 2289 |   +0.62 1029 |   -0.54 1547 |  Charlotte
1707  Jana Vesic                =  -0.20      104  |   -0.24 1786 |   +0.04 1569 |   +6.24  974 |  New Mexico St.
1708  Jada Graves               =  -0.21      203  |   -1.12 2522 |   +0.91  781 |   -4.35 1883 |  Lamar University
1709  Emilia Coleman            =  -0.21      266  |   -0.83 2297 |   +0.62 1025 |   -5.82 2007 |  La Salle
1710  Jordin Richardson         =  -0.21      166  |   -0.61 2124 |   +0.40 1209 |   -9.38 2257 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Janie Bachmann            =  -0.21      339  |   -0.25 1791 |   +0.04 1574 |   -5.71 2001 |  Holy Cross
1712  Olivia Klanac             =  -0.22      354  |   +1.84  400 |   -2.06 3031 |   -3.39 1793 |  Coastal Carolina
1713  Alex Newson               =  -0.22      297  |   +0.33 1268 |   -0.55 2156 |  +10.72  677 |  Rhode Island
1714  Mia Galbraith             =  -0.22      238  |   +0.40 1212 |   -0.62 2221 |   -6.59 2066 |  Northern Colo.
1715  Arynn Finley              =  -0.22      230  |   -1.43 2708 |   +1.20  582 |   +0.59 1451 |  Arizona
1716  Ellie Richardson          =  -0.22      259  |   +0.40 1217 |   -0.62 2217 |   +5.08 1073 |  Western Caro.
1717  Abby Krzewinski           =  -0.22      186  |   -1.20 2574 |   +0.97  734 |   -2.13 1682 |  North Dakota St.
1718  Caylee Simpson            =  -0.23      189  |   -0.88 2328 |   +0.65  992 |  -11.61 2413 |  Alabama St.
1719  Rita Nazario              =  -0.23      228  |   -0.19 1735 |   -0.03 1644 |   -5.45 1982 |  CSUN
1720  Alexandra Eldredge        =  -0.23      148  |   -1.61 2789 |   +1.38  480 |   +0.37 1472 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Hayven Smith              =  -0.23      254  |   +0.70 1005 |   -0.93 2501 |   -2.82 1742 |  Western Ky.
1722  Elizabeth Lavoie          =  -0.23      193  |   -0.08 1625 |   -0.15 1761 |   +1.00 1413 |  New Hampshire
1723  Rory Conboy               =  -0.24      140  |   -0.08 1628 |   -0.15 1765 |   -5.48 1983 |  SIUE
1724  Marya Hudgins             =  -0.24      126  |   -0.56 2078 |   +0.32 1281 |  +12.57  603 |  West Virginia
1725  Haven Joseph              =  -0.25      185  |   -0.74 2222 |   +0.49 1122 |  -13.70 2515 |  Oral Roberts
1726  Laila Abdurraqib          =  -0.25      248  |   +0.37 1234 |   -0.62 2216 |   -5.85 2010 |  New Mexico
1727  Audrey Annee              =  -0.25      108  |   -0.44 1970 |   +0.20 1414 |   +0.69 1438 |  Army West Point
1728  Ashley Garner             =  -0.25      260  |   -0.49 2010 |   +0.24 1368 |   -0.12 1511 |  UAB
1729  Lanelle Wright            =  -0.25      208  |   +0.19 1383 |   -0.45 2051 |   +1.14 1394 |  Grand Canyon
1730  Autumn McCall             =  -0.25      206  |   -0.58 2095 |   +0.32 1275 |   -1.16 1599 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Lydia Cajuste             =  -0.26      210  |   +0.17 1404 |   -0.42 2033 |   -3.45 1800 |  SFA
1732  Amiyah Reynolds           =  -0.26      192  |   -0.34 1876 |   +0.08 1532 |   -3.83 1831 |  UT Arlington
1733  ZaRihanna Rudolph         =  -0.26      225  |   +0.72  983 |   -0.98 2531 |   -6.79 2079 |  Jacksonville
1734  Cha Gardner               =  -0.26      203  |   -0.69 2177 |   +0.43 1179 |   -4.79 1926 |  SFA
1735  Tiani Ellison             =  -0.26      191  |   -0.02 1568 |   -0.24 1847 |   -3.59 1810 |  Central Ark.
1736  Sophie Nascimento         =  -0.27      320  |   -0.35 1888 |   +0.08 1531 |   -5.56 1986 |  Sacred Heart
1737  Emma Najjuma              =  -0.27      176  |   +0.16 1406 |   -0.43 2035 |   -2.55 1716 |  Santa Clara
1738  Ella Mahaffey             =  -0.27      250  |   +0.06 1496 |   -0.33 1932 |   -7.58 2138 |  Colgate
1739  Katie Fox                 =  -0.27      176  |   -0.56 2081 |   +0.29 1315 |   -4.40 1889 |  SFA
1740  Caydence Hadley           =  -0.27      354  |   +0.66 1036 |   -0.93 2498 |   +2.36 1304 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Melissa Odom              =  -0.27      172  |   -0.07 1609 |   -0.20 1820 |   +6.50  952 |  Florida St.
1742  Nyla McFadden             =  -0.27      213  |   -0.18 1729 |   -0.09 1702 |   +7.03  903 |  UCF
1743  Jessie Joaquim            =  -0.27      305  |   -0.67 2167 |   +0.40 1211 |   -6.70 2072 |  Akron
1744  Nora Ezike                =  -0.28      352  |   +0.21 1365 |   -0.49 2098 |   -7.76 2156 |  Stanford
1745  Doyinsola Modesayor Lijir =  -0.28      263  |   +1.46  556 |   -1.74 2925 |   +1.59 1359 |  DePaul
1746  Nya Burns                 =  -0.28      276  |   -0.54 2061 |   +0.26 1343 |   -0.77 1566 |  UAB
1747  Caitlyn Jones             =  -0.28      511  |   +0.92  840 |   -1.20 2684 |   +6.40  960 |  UCF
1748  Nalyce Dudley             =  -0.28      330  |   -1.46 2723 |   +1.18  597 |   -5.38 1977 |  Sacred Heart
1749  Jestiny Dixon             =  -0.28      230  |   -2.01 2991 |   +1.73  337 |  -29.29 3073 |  Southern U.
1750  Paige Engels              =  -0.28      174  |   -0.17 1717 |   -0.11 1715 |   -6.87 2083 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Lili Harrison             =  -0.28      139  |   -0.92 2360 |   +0.64 1008 |   -2.86 1747 |  Wichita St.
1752  Izzy McPherson            =  -0.29      361  |   -1.17 2554 |   +0.88  810 |   +6.23  977 |  Chattanooga
1753  Gwendlyn McGrew           =  -0.29      287  |   +0.53 1122 |   -0.82 2395 |   -2.04 1677 |  UIW
1754  Rita Gomes                =  -0.29      116  |   +0.67 1029 |   -0.95 2515 |   -7.55 2137 |  Milwaukee
1755  Alexis Hess               =  -0.29      163  |   -0.82 2285 |   +0.53 1090 |   +3.54 1199 |  Sacramento St.
1756  Cyriah Griffin            =  -0.29      246  |   -0.93 2367 |   +0.64 1001 |   +4.04 1153 |  VCU
1757  Alondra Lizama            =  -0.29      147  |   +0.60 1073 |   -0.90 2470 |  -12.50 2461 |  Northern Ariz.
1758  Leah Crosby               =  -0.29      386  |   -0.53 2044 |   +0.23 1375 |   -8.19 2191 |  FDU
1759  Zaniah Zellous            =  -0.29      165  |   -0.47 1990 |   +0.17 1444 |   +0.89 1423 |  East Carolina
1760  Gracie Gallegos           =  -0.30      308  |   -0.74 2224 |   +0.45 1167 |   +1.82 1339 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Britiya Curtis            =  -0.30      296  |   -0.62 2127 |   +0.32 1280 |   -2.76 1734 |  Nicholls
1762  Grace Foster              =  -0.30      247  |   +0.16 1411 |   -0.46 2066 |   +2.27 1310 |  Boise St.
1763  Magda Freire              =  -0.31      206  |   +0.33 1273 |   -0.64 2235 |   -6.74 2075 |  Dartmouth
1764  Alayna Kraus              =  -0.31      204  |   -0.21 1744 |   -0.10 1708 |   +1.78 1340 |  San Diego St.
1765  Evelyn Shane              =  -0.31      319  |   +1.32  632 |   -1.63 2887 |   -0.38 1533 |  Saint Louis
1766  Mary Copple               =  -0.31      116  |   -1.51 2748 |   +1.20  585 |   -7.15 2108 |  Canisius
1767  Stephie Salumu            =  -0.32      278  |   -1.01 2431 |   +0.69  966 |  -13.17 2495 |  Northwestern St.
1768  Eanae Dagons              =  -0.32      350  |   -0.59 2105 |   +0.27 1331 |   -4.71 1921 |  Indiana St.
1769  Katelyn Field             =  -0.32      124  |   +0.06 1493 |   -0.38 1986 |   +3.58 1196 |  Oregon St.
1770  Averi Aaron               =  -0.32      302  |   -0.39 1929 |   +0.07 1543 |   +5.56 1025 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Colleen Phiri             =  -0.32      344  |   -1.22 2585 |   +0.90  794 |   -5.12 1946 |  Holy Cross
1772  Inieye Oruh               =  -0.32      166  |   -1.07 2481 |   +0.74  921 |   +1.09 1401 |  Seton Hall
1773  Neso Anisiobi             =  -0.32      227  |   -0.04 1591 |   -0.28 1890 |  -13.62 2510 |  Little Rock
1774  Kirsten Lewis-Williams    =  -0.33      373  |   -0.39 1927 |   +0.06 1549 |   +1.77 1343 |  Eastern Ky.
1775  Drew Jordon               =  -0.33      166  |   -1.49 2743 |   +1.16  606 |   -6.74 2074 |  New Mexico
1776  Kat Righeimer             =  -0.33      164  |   +2.19  295 |   -2.52 3116 |   +1.49 1365 |  Northwestern
1777  Alanna Neale              =  -0.33      345  |   +0.52 1134 |   -0.85 2425 |   -0.31 1526 |  Seattle U
1778  Anja Ekstrom              =  -0.33      169  |   +1.02  780 |   -1.35 2770 |   -8.04 2179 |  McNeese
1779  Angel Wilkinson           =  -0.33      225  |   -1.69 2848 |   +1.36  489 |  -13.19 2496 |  Grambling
1780  Josie Agnew               =  -0.33      316  |   -0.97 2397 |   +0.64  999 |   +2.57 1286 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Gabby Wilke               =  -0.33      215  |   -0.85 2311 |   +0.52 1100 |   -7.19 2110 |  Loyola Chicago
1782  Angeliki Ziaka            =  -0.34      346  |   -0.76 2236 |   +0.43 1180 |   -2.40 1703 |  UC Davis
1783  Cheyanne Kemp             =  -0.34      196  |   -0.01 1551 |   -0.33 1939 |   -1.75 1654 |  Central Ark.
1784  Alexandra Cummins         =  -0.34      302  |   +0.28 1319 |   -0.62 2211 |   +0.17 1493 |  UC San Diego
1785  Ava Locklear              =  -0.35      328  |   -1.13 2528 |   +0.78  892 |   +3.78 1176 |  NJIT
1786  Va'Nyah Otey              =  -0.35      224  |   -0.45 1974 |   +0.10 1512 |  -13.36 2502 |  Central Conn. St.
1787  Osadebamwen Igbinedion Om =  -0.35      244  |   -0.91 2352 |   +0.57 1071 |   -9.76 2279 |  Valparaiso
1788  Audreonia Benson          =  -0.35      212  |   -1.28 2623 |   +0.93  762 |   -2.54 1715 |  Arkansas St.
1789  Olivia Medford            =  -0.35      229  |   -0.50 2027 |   +0.15 1464 |   -6.05 2027 |  Tarleton St.
1790  Zoe Shanahan              =  -0.35      156  |   -0.13 1676 |   -0.22 1840 |   +1.83 1338 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Haley Walker              =  -0.35      138  |   +0.32 1285 |   -0.67 2258 |   +0.92 1420 |  Fla. Atlantic
1792  Olivia McGhee             =  -0.35      183  |   -0.50 2025 |   +0.15 1468 |   +4.65 1111 |  Virginia
1793  Colleena Bryant           =  -0.35      185  |   +1.26  665 |   -1.62 2883 |   -6.67 2070 |  Detroit Mercy
1794  Destiny Lewis             =  -0.35      112  |   -0.50 2026 |   +0.15 1470 |  -24.64 2975 |  Grambling
1795  LaReesha Cawthorn         =  -0.35      242  |   +0.22 1354 |   -0.57 2172 |   -4.44 1894 |  Tennessee Tech
1796  Jade Clack                =  -0.36      296  |   +0.03 1520 |   -0.39 1994 |  +12.65  599 |  Tulsa
1797  Izzy Adams                =  -0.36      320  |   -0.36 1900 |   +0.00 1602 |   +5.31 1052 |  Bryant
1798  Kali Barrett              =  -0.36      112  |   -1.25 2609 |   +0.89  800 |   +0.56 1454 |  Cincinnati
1799  Arly Zapata               =  -0.36      161  |   -0.25 1788 |   -0.11 1720 |  -17.38 2697 |  Coppin St.
1800  Emma Pique                =  -0.36      176  |   -1.70 2852 |   +1.34  502 |  +10.67  682 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Amelia Hobson             =  -0.36      344  |   +0.78  940 |   -1.14 2648 |   -4.64 1913 |  FGCU
1802  Dani Guedet               =  -0.36      292  |   -0.10 1642 |   -0.26 1873 |   -9.58 2272 |  Valparaiso
1803  Madison Ohm               =  -0.36      354  |   -0.02 1567 |   -0.34 1947 |   -5.40 1979 |  Marist
1804  Rosa Smith                =  -0.36      280  |   -0.95 2384 |   +0.59 1051 |   +0.89 1422 |  UC San Diego
1805  Destini Craig             =  -0.36      329  |   +0.65 1040 |   -1.02 2563 |   -5.07 1943 |  IU Indy
1806  Danielle Cameron          =  -0.37      328  |   +0.04 1515 |   -0.40 2010 |   -3.14 1768 |  Youngstown St.
1807  Sydney White              =  -0.37      261  |   -0.26 1803 |   -0.11 1713 |   -1.39 1618 |  Weber St.
1808  Malaya Jones              =  -0.37      385  |   -1.09 2498 |   +0.72  947 |   -2.55 1717 |  Louisiana
1809  Joniyah Bland-Fitzpatrick =  -0.37      306  |   +0.34 1258 |   -0.71 2292 |   -1.47 1625 |  Bowling Green
1810  Lea Vukic                 =  -0.37      268  |   -1.25 2607 |   +0.87  818 |   +3.79 1175 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  SaBreya Monsanto          =  -0.37      160  |   -1.24 2601 |   +0.87  823 |   -1.35 1613 |  ETSU
1812  Shirel Nahum              =  -0.37      272  |   +0.19 1384 |   -0.57 2165 |   +2.02 1324 |  UC Irvine
1813  Tkiyah Nelson             =  -0.37      376  |   +0.47 1168 |   -0.84 2415 |   +5.36 1046 |  Southern Ill.
1814  Kyraha Parnell            =  -0.37      125  |   +0.09 1463 |   -0.46 2068 |   +7.05  899 |  Furman
1815  Pahlyss Hokianga          =  -0.38      207  |   +0.47 1167 |   -0.84 2416 |   +3.49 1202 |  Portland
1816  Aiyanna Perkins           =  -0.38      317  |   -1.01 2433 |   +0.63 1012 |   -0.40 1537 |  Massachusetts
1817  Nora Arozena              =  -0.38      118  |   -0.93 2368 |   +0.56 1079 |   +1.84 1337 |  Boston College
1818  Mia Davis                 =  -0.38      279  |   +0.34 1259 |   -0.72 2299 |   -4.00 1846 |  Old Dominion
1819  Chloe Escanillas          =  -0.38      231  |   -0.03 1570 |   -0.35 1957 |   -4.57 1907 |  Marist
1820  Alex Pirog                =  -0.38      191  |   -0.68 2172 |   +0.30 1309 |   -7.89 2167 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Sarah Deng                =  -0.39      233  |   -0.90 2342 |   +0.51 1111 |   +1.48 1367 |  LMU (CA)
1822  Kiaya Davis               =  -0.39      184  |   +0.19 1386 |   -0.58 2179 |  -12.03 2436 |  Campbell
1823  Ny'Keria Flowers          =  -0.39      202  |   -0.81 2279 |   +0.41 1193 |   -9.88 2284 |  Alabama St.
1824  Naia Tanuvasa             =  -0.39      229  |   -0.61 2118 |   +0.22 1390 |   -0.38 1534 |  Utah Valley
1825  Kamryn Corporan           =  -0.40      314  |   +0.41 1200 |   -0.81 2385 |   -5.34 1972 |  Jacksonville St.
1826  Ongolea Afu               =  -0.40      218  |   +1.01  788 |   -1.40 2796 |   +0.20 1490 |  West Ga.
1827  Catherine Gilwee          =  -0.40      347  |   +1.52  529 |   -1.92 2989 |   +0.45 1466 |  Vermont
1828  Kya Hurt                  =  -0.40      137  |   +0.69 1009 |   -1.09 2613 |   +6.76  931 |  UCF
1829  Avery Gordon              =  -0.40      191  |   -0.27 1817 |   -0.13 1745 |   +5.04 1078 |  Purdue
1830  Camille Nesmith           =  -0.40      160  |   -1.11 2511 |   +0.70  961 |   +6.56  944 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Kaleigh Thompson          =  -0.40      194  |   +0.36 1249 |   -0.76 2340 |   +9.54  746 |  Louisiana Tech
1832  Jada Leonard              =  -0.41      222  |   -0.70 2189 |   +0.29 1316 |   -4.66 1915 |  Youngstown St.
1833  Elizabeth Abiara          =  -0.41      172  |   +0.44 1184 |   -0.85 2430 |   +3.34 1213 |  Sacramento St.
1834  Madison Fitzgibbon        =  -0.41      293  |   +0.38 1228 |   -0.79 2367 |   -5.75 2003 |  Milwaukee
1835  Aubree Hupp               =  -0.41      318  |   +0.08 1475 |   -0.49 2097 |   -5.39 1978 |  Canisius
1836  Rachael Chilicki          =  -0.41      220  |   +0.03 1516 |   -0.45 2052 |  -19.27 2786 |  Mount St. Mary's
1837  Ellery Minch              =  -0.41      127  |   +0.05 1504 |   -0.46 2070 |   -5.33 1970 |  Western Ky.
1838  Justine Mouyokolo         =  -0.41      176  |   -0.23 1770 |   -0.19 1796 |   +5.73 1017 |  New Mexico St.
1839  McKenna Johnson           =  -0.41      124  |   -1.33 2651 |   +0.91  780 |   -4.33 1880 |  North Dakota St.
1840  Evangelia Paulk           =  -0.42      128  |   +0.43 1191 |   -0.85 2424 |   +8.75  792 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Vanessa Sepulveda         =  -0.42      161  |   -0.85 2308 |   +0.44 1174 |   -5.98 2017 |  Old Dominion
1842  Katarina Knezevic         =  -0.42      113  |   -0.16 1706 |   -0.26 1867 |   +6.55  947 |  VCU
1843  Precious Omoshola         =  -0.42      204  |   -0.50 2022 |   +0.08 1539 |   +1.90 1326 |  Fordham
1844  Delainey Miller           =  -0.42      304  |   +0.09 1454 |   -0.52 2123 |   -2.38 1702 |  Santa Clara
1845  Linda Amaning             =  -0.42      173  |   -0.74 2225 |   +0.32 1279 |   -4.13 1856 |  Central Ark.
1846  Emma Hart                 =  -0.43      199  |   -0.82 2291 |   +0.40 1212 |  -14.66 2575 |  Denver
1847  Celena Grant              =  -0.43      248  |   +0.14 1422 |   -0.57 2169 |   -7.43 2128 |  Canisius
1848  Fatima Ibrahim            =  -0.43      137  |   +0.15 1420 |   -0.57 2171 |   +4.78 1103 |  Dayton
1849  Sienna Papanastasiou-Thom =  -0.43      279  |   +0.88  868 |   -1.31 2755 |   -0.00 1504 |  Vermont
1850  Amelia Raidaveta          =  -0.43      101  |   -0.17 1719 |   -0.26 1872 |   -6.38 2046 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Avery Mier                =  -0.43      114  |   -1.12 2520 |   +0.69  970 |   -5.11 1945 |  Central Ark.
1852  Grace Sundback            =  -0.44      176  |   -0.58 2097 |   +0.15 1475 |   +1.02 1411 |  Siena
1853  Janyah Bohanon            =  -0.44      376  |   +0.40 1216 |   -0.84 2411 |  -14.44 2557 |  Eastern Ill.
1854  Hannah Coons              =  -0.44      210  |   +0.61 1071 |   -1.05 2588 |  -10.85 2356 |  Oral Roberts
1855  Maiesha Washington        =  -0.44      216  |   -1.52 2752 |   +1.08  657 |   +0.19 1492 |  Missouri St.
1856  Leyocha Marigney          =  -0.45      170  |   -0.99 2419 |   +0.55 1082 |   -0.97 1583 |  Marshall
1857  Taliah Lee                =  -0.45      226  |   +0.01 1540 |   -0.46 2063 |  -10.62 2344 |  Lipscomb
1858  Kylie Marshall            =  -0.45      210  |   -1.11 2515 |   +0.66  987 |   +5.36 1045 |  Southern Miss.
1859  Lily Graves               =  -0.45      159  |   -0.80 2277 |   +0.35 1254 |   -9.82 2282 |  Southern Ind.
1860  Carla Ramirez             =  -0.45      340  |   -1.06 2476 |   +0.61 1034 |   -6.82 2082 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Ofek Talker               =  -0.45      129  |   +0.33 1272 |   -0.78 2362 |   +5.64 1021 |  DePaul
1862  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.10 1446 |   -0.56 2158 |   -8.22 2192 |  Samford
1863  Stacy Chovino             =  -0.45      291  |   -0.35 1894 |   -0.10 1706 |   +5.63 1022 |  New Mexico St.
1864  Natalia Hall-Rosa         =  -0.46      100  |   +0.37 1233 |   -0.83 2409 |   +3.23 1229 |  Boston College
1865  A'Maya Holton             =  -0.46      232  |   -0.30 1847 |   -0.16 1775 |   -5.58 1987 |  UIW
1866  Morgan Matthews           =  -0.46      243  |   -0.63 2134 |   +0.17 1450 |   -1.48 1628 |  Northeastern
1867  Kinley Paterson           =  -0.46      187  |   +0.26 1328 |   -0.73 2304 |   +1.17 1392 |  USC Upstate
1868  Paris Lauro               =  -0.47      148  |   +0.71  990 |   -1.18 2667 |   -2.44 1706 |  Weber St.
1869  Aoibhe Gormley            =  -0.47      146  |   +0.05 1501 |   -0.52 2124 |   -4.19 1866 |  Boston U.
1870  Trinity Massenberg        =  -0.47      218  |   -0.11 1653 |   -0.36 1962 |   +1.86 1335 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Makayla Johnson           =  -0.47      249  |   -1.38 2683 |   +0.91  776 |   +1.28 1380 |  George Mason
1872  Kennedy Younkin           =  -0.48      201  |   -1.75 2879 |   +1.27  543 |  -20.42 2831 |  Northern Ky.
1873  Alaina Dadzie             =  -0.48      122  |   +0.77  951 |   -1.24 2714 |   -2.62 1725 |  Bucknell
1874  Joya Crawford             =  -0.48      276  |   +0.37 1235 |   -0.85 2431 |   +1.87 1331 |  Cincinnati
1875  Madison Hurta             =  -0.48      148  |   +0.73  973 |   -1.21 2695 |   -4.86 1929 |  Houston Christian
1876  Talasia Thomas            =  -0.48      178  |   -0.70 2195 |   +0.22 1387 |   -8.87 2222 |  Kansas City
1877  Raven Sims                =  -0.48      232  |   +1.27  662 |   -1.75 2930 |  -13.42 2506 |  UT Martin
1878  Peyton Hill               =  -0.49      381  |   +0.81  914 |   -1.30 2751 |  -10.86 2357 |  Eastern Mich.
1879  Gianna Angiolet           =  -0.49      284  |   -0.12 1660 |   -0.37 1977 |  -12.42 2455 |  UTRGV
1880  Eva DeChent               =  -0.49      358  |   -0.16 1701 |   -0.33 1936 |   +2.44 1297 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Zaviyana Madison          =  -0.49      207  |   -0.68 2174 |   +0.19 1417 |   -3.73 1816 |  UIW
1882  Mia Moore                 =  -0.49      226  |   -1.48 2734 |   +0.99  724 |   -7.08 2099 |  Queens (NC)
1883  Aina Grane Torres         =  -0.49      196  |   -1.12 2519 |   +0.63 1019 |   -6.58 2064 |  Boston U.
1884  Chelsy Singleton          =  -0.49      198  |   -0.71 2204 |   +0.22 1389 |  -10.38 2329 |  A&M-Corpus Christi
1885  Karris Allen              =  -0.49      347  |   +0.52 1138 |   -1.01 2552 |  -14.09 2533 |  Southeast Mo. St.
1886  Lianna Baxter             =  -0.50      164  |   -0.82 2283 |   +0.32 1276 |   -4.02 1847 |  Oakland
1887  Olivia Tredrea            =  -0.50      179  |   -0.29 1839 |   -0.20 1819 |   -2.30 1697 |  North Ala.
1888  Naomi Benson              =  -0.50      136  |   -0.44 1969 |   -0.06 1663 |   +2.39 1302 |  Cincinnati
1889  Skylar Durley             =  -0.50      250  |   +0.01 1536 |   -0.51 2121 |  -13.46 2507 |  Penn St.
1890  Logan Luebbers Palmer     =  -0.50      237  |   -0.22 1763 |   -0.28 1892 |   -8.87 2223 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Karis Finley              =  -0.50      215  |   -0.78 2250 |   +0.27 1332 |   -3.10 1763 |  Drake
1892  Maria Sánchez Pitarch     =  -0.50      336  |   +0.04 1513 |   -0.54 2142 |   -6.39 2047 |  Canisius
1893  Jalei Pillow              =  -0.50      321  |   +1.35  617 |   -1.85 2969 |   -5.72 2002 |  FGCU
1894  Skyla Tuthill             =  -0.51      360  |   -0.32 1861 |   -0.19 1803 |   -3.30 1783 |  Fla. Atlantic
1895  Emilie Brzoňová           =  -0.51      126  |   -0.40 1935 |   -0.11 1726 |   -1.53 1632 |  Virginia
1896  Maya Layton               =  -0.51      219  |   -1.58 2775 |   +1.07  668 |  -21.33 2862 |  Northern Ky.
1897  Summah Hanson             =  -0.51      195  |   -1.09 2497 |   +0.57 1065 |   +1.53 1363 |  UC Irvine
1898  Brynn Smith               =  -0.52      153  |   +0.17 1400 |   -0.68 2263 |   +5.48 1034 |  Portland
1899  Denver Anderson           =  -0.52      250  |   -0.98 2401 |   +0.46 1157 |   -2.72 1733 |  Southern Utah
1900  Mya Wardle                =  -0.52      450  |   -1.32 2650 |   +0.80  873 |   -3.50 1802 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Taylor Derkack            =  -0.52      172  |   -0.07 1606 |   -0.46 2064 |   -1.70 1648 |  Massachusetts
1902  Kayanna Cox               =  -0.52      250  |   +0.32 1284 |   -0.85 2417 |   -2.14 1685 |  UIW
1903  Grecia Ferrer Leal        =  -0.53      377  |   -2.22 3052 |   +1.70  349 |   +1.70 1350 |  FIU
1904  Casey Vyverman            =  -0.53      187  |   -1.25 2613 |   +0.72  945 |   -2.17 1687 |  Western Mich.
1905  Lorena Awou               =  -0.53      128  |   +0.04 1514 |   -0.57 2166 |  +19.03  365 |  Baylor
1906  Makenzie Luehring         =  -0.53      301  |   +0.06 1489 |   -0.59 2190 |  -10.10 2302 |  Oakland
1907  Inés Sotelo Míguez        =  -0.53      439  |   -0.26 1801 |   -0.27 1884 |   -7.85 2165 |  Stanford
1908  Mary Gibbons              =  -0.53      311  |   -0.41 1947 |   -0.12 1738 |  -10.08 2301 |  Navy
1909  Jaida Mcdonald            =  -0.53      143  |   -1.05 2473 |   +0.52 1102 |   -8.18 2189 |  Old Dominion
1910  Maria Anais Rodriguez     =  -0.54      252  |   -0.78 2258 |   +0.24 1358 |   -1.09 1592 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kate Schat                =  -0.54      228  |   +0.35 1250 |   -0.89 2466 |   -2.99 1756 |  Santa Clara
1912  Kendall Barnes            =  -0.54      130  |   -0.36 1909 |   -0.17 1788 |   -6.51 2059 |  Milwaukee
1913  Mason Quinn               =  -0.54      301  |   +0.64 1048 |   -1.18 2668 |   +1.20 1388 |  Boise St.
1914  Ella Wickstrom            =  -0.54      238  |   -0.36 1907 |   -0.18 1789 |   -7.88 2166 |  Buffalo
1915  Ruth Banjoko              =  -0.54      234  |   +0.20 1377 |   -0.74 2317 |  -13.07 2491 |  Ark.-Pine Bluff
1916  Taryn Campbell            =  -0.54      288  |   +0.51 1140 |   -1.06 2594 |  -12.88 2480 |  Central Conn. St.
1917  Camille Wiley             =  -0.54      118  |   -0.92 2358 |   +0.38 1232 |  -24.17 2960 |  LIU
1918  Grace Koepke              =  -0.55      170  |   -0.73 2214 |   +0.18 1431 |  -11.56 2409 |  American
1919  Aniya Palmer              =  -0.55      151  |   -1.66 2828 |   +1.12  636 |  -14.12 2536 |  Alabama A&M
1920  Taylah Murtagh            =  -0.55      255  |   -0.80 2269 |   +0.25 1355 |   -7.24 2117 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Katka Sediva              =  -0.55      130  |   -0.86 2314 |   +0.31 1289 |   +3.26 1224 |  Purdue
1922  Gracyn Gilliard           =  -0.55      162  |   -0.28 1829 |   -0.27 1879 |  -16.08 2634 |  Stanford
1923  Indya Davis               =  -0.56      276  |   -1.14 2533 |   +0.58 1055 |  -19.58 2800 |  Central Mich.
1924  Khloe Lemon               =  -0.56      246  |   -0.17 1716 |   -0.39 1993 |   +2.93 1249 |  High Point
1925  Laura Molnárová           =  -0.56      122  |   +0.18 1389 |   -0.74 2318 |  -18.56 2747 |  LIU
1926  Hope Counts               =  -0.56      257  |   -0.03 1573 |   -0.53 2135 |  -11.08 2378 |  Lipscomb
1927  Bolanle Yussuf            =  -0.57      109  |   -0.94 2373 |   +0.37 1233 |  +11.14  655 |  BYU
1928  Keelie O'Hollaren         =  -0.57      383  |   -0.50 2019 |   -0.07 1678 |   -0.58 1551 |  Air Force
1929  Norah Gessert             =  -0.57      224  |   -0.31 1856 |   -0.26 1865 |   -2.04 1675 |  Creighton
1930  Malvina Haziri            =  -0.57      237  |   -0.32 1867 |   -0.25 1855 |   -5.98 2016 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Charia Smith              =  -0.57      386  |   +1.13  723 |   -1.70 2908 |   -2.25 1694 |  Bradley
1932  Ana Beatriz Passos Alves  =  -0.57      110  |   -0.27 1813 |   -0.30 1909 |   +7.83  850 |  Idaho
1933  Grace Carstensen          =  -0.57      122  |   -1.49 2744 |   +0.92  769 |   -8.02 2176 |  Fla. Atlantic
1934  Akilah Shelton            =  -0.58      281  |   -1.46 2726 |   +0.89  803 |   -2.61 1724 |  Bethune-Cookman
1935  Erin Sellers              =  -0.58      158  |   -0.40 1937 |   -0.18 1792 |   -4.67 1918 |  Seattle U
1936  Crystal Hardy             =  -0.58      121  |   -1.31 2643 |   +0.73  938 |   -8.96 2226 |  N.C. A&T
1937  Jasmine Davis             =  -0.58      302  |   -0.43 1963 |   -0.14 1756 |  -13.90 2524 |  Ark.-Pine Bluff
1938  Tessa Towers              =  -0.58      291  |   +0.34 1262 |   -0.92 2494 |   -6.95 2091 |  Ball St.
1939  Destinee Salgado          =  -0.58      142  |   +0.08 1468 |   -0.66 2248 |   -1.75 1653 |  Charlotte
1940  Anna Stromberg            =  -0.58      196  |   -0.36 1898 |   -0.23 1842 |   -9.97 2291 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Sydnie Rodriguez          =  -0.58      306  |   -0.21 1752 |   -0.37 1975 |   -7.63 2143 |  San Jose St.
1942  Maeva Fotsa               =  -0.59      126  |   -0.34 1882 |   -0.24 1851 |   -7.64 2145 |  Robert Morris
1943  Maya Chocano              =  -0.59      163  |   -0.70 2193 |   +0.12 1502 |   -2.24 1692 |  Arkansas St.
1944  Alli Carlson              =  -0.59      265  |   -1.63 2807 |   +1.04  687 |   -2.87 1748 |  Western Mich.
1945  Unique Horton             =  -0.59      277  |   -0.69 2184 |   +0.10 1510 |   -1.20 1604 |  Ga. Southern
1946  NiYonna Asbelle           =  -0.59      351  |   -0.53 2052 |   -0.06 1668 |  -13.62 2511 |  UNC Asheville
1947  Ericka Huggins            =  -0.59      146  |   +0.64 1044 |   -1.24 2712 |   -4.38 1887 |  Northern Colo.
1948  Ashlynn Chlarson          =  -0.59      166  |   -0.46 1978 |   -0.14 1752 |   +1.22 1384 |  Grand Canyon
1949  Chloe Vasquez             =  -0.60      409  |   -0.69 2185 |   +0.09 1522 |   +0.47 1464 |  Iona
1950  Amaya Williams            =  -0.60      187  |   -0.01 1561 |   -0.59 2184 |   -2.78 1736 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Diamond Hunter            =  -0.60      114  |   -1.22 2583 |   +0.62 1033 |  -31.56 3104 |  Southern U.
1952  Nevaeh Scott              =  -0.60      361  |   -0.25 1792 |   -0.35 1954 |   -8.99 2230 |  ULM
1953  Liv Collins               =  -0.60      124  |   -0.40 1943 |   -0.20 1808 |  -17.04 2682 |  Portland St.
1954  MELONEY.THAMES            =  -0.60      324  |   -0.24 1784 |   -0.36 1967 |   +3.63 1189 |  Southern Miss.
1955  SAMIAH.PUCKETT            =  -0.60      100  |   -0.44 1965 |   -0.17 1779 |  -10.67 2346 |  South Carolina St.
1956  Shaena Brew               =  -0.61      323  |   +0.56 1103 |   -1.17 2660 |   -9.87 2283 |  Akron
1957  Zanai Barnett-Gay         =  -0.61      333  |   -0.14 1687 |   -0.46 2072 |   -5.96 2014 |  Navy
1958  Rachel Kaus               =  -0.61      295  |   -0.22 1754 |   -0.39 2000 |   -6.47 2055 |  Cornell
1959  Zaniyah Williams          =  -0.61      107  |   -0.38 1925 |   -0.22 1839 |   -1.97 1666 |  Auburn
1960  Jordyn Dyer               =  -0.62      270  |   -0.27 1818 |   -0.34 1942 |   -7.12 2104 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Sidney Quinn              =  -0.62      104  |   -0.47 1991 |   -0.15 1759 |  -10.95 2366 |  Navy
1962  Mahaila Harrison          =  -0.62      329  |   +0.26 1326 |   -0.88 2456 |   -8.03 2178 |  Nevada
1963  Harisa Mehmedovic         =  -0.62       99  |   -0.99 2412 |   +0.36 1241 |  -16.16 2641 |  UC Riverside
1964  Payton Montgomery         =  -0.63      100  |   -0.32 1866 |   -0.30 1914 |   -7.67 2147 |  Pacific
1965  Riley Stack               =  -0.63      296  |   +1.26  667 |   -1.89 2976 |   -5.13 1947 |  Old Dominion
1966  Nina Horvath              =  -0.63      156  |   -1.05 2467 |   +0.41 1194 |   -4.63 1912 |  East Texas A&M
1967  Preslee Hartsock          =  -0.64      292  |   -0.11 1655 |   -0.52 2131 |  -11.05 2375 |  Oral Roberts
1968  Aiyanna Culver            =  -0.64      119  |   +0.33 1270 |   -0.97 2527 |   -7.42 2126 |  ULM
1969  Breaunna Ward             =  -0.64      156  |   -1.35 2665 |   +0.71  956 |   -1.19 1603 |  FIU
1970  Kennedy Hall              =  -0.64      146  |   -0.01 1560 |   -0.63 2229 |   -3.93 1840 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Marley Long               =  -0.64      183  |   -0.29 1835 |   -0.36 1958 |   -1.12 1595 |  William & Mary
1972  Lola Bond                 =  -0.65      104  |   +0.06 1490 |   -0.71 2289 |   -4.23 1870 |  Western Ky.
1973  Sophie Lentfer            =  -0.65      236  |   -0.90 2346 |   +0.25 1351 |   -3.32 1785 |  UC Davis
1974  Ava Marr                  =  -0.65      266  |   +0.37 1245 |   -1.02 2558 |  +10.25  704 |  Fresno St.
1975  Aina Perez Mesquida       =  -0.65      245  |   -0.98 2400 |   +0.33 1274 |   +0.31 1481 |  Rider
1976  Stephany Goncalves        =  -0.65      221  |   -0.67 2165 |   +0.02 1585 |   -6.49 2057 |  Tarleton St.
1977  Yves Cox                  =  -0.66      152  |   -0.24 1780 |   -0.42 2025 |   -9.07 2234 |  N.C. A&T
1978  Juju Leroux               =  -0.66      322  |   -0.27 1810 |   -0.39 1997 |   -3.34 1788 |  Fla. Atlantic
1979  Chloe Chard Peloquin      =  -0.66      142  |   -0.55 2066 |   -0.11 1727 |  -19.84 2814 |  UT Martin
1980  Denver Carlton            =  -0.66      210  |   -0.57 2086 |   -0.09 1704 |   +0.66 1444 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Carla Viegas              =  -0.66      403  |   +0.24 1342 |   -0.90 2474 |   +1.69 1352 |  Duquesne
1982  Hayden Hearst             =  -0.67      126  |   +0.30 1299 |   -0.97 2525 |  +10.76  674 |  Texas St.
1983  Brianna Byars             =  -0.67      502  |   +0.23 1347 |   -0.90 2471 |   +0.85 1425 |  Georgetown
1984  MADDIE.LEACH              =  -0.67      180  |   -0.08 1622 |   -0.59 2182 |   +5.84 1006 |  James Madison
1985  Jada Mills                =  -0.67      157  |   -0.96 2387 |   +0.28 1322 |  -16.52 2655 |  Saint Peter's
1986  Eunicia Salgado           =  -0.68      344  |   +0.14 1428 |   -0.81 2387 |   +3.29 1220 |  Boston College
1987  Kenleigh Woods            =  -0.68      311  |   -0.65 2155 |   -0.02 1628 |   -0.65 1560 |  Eastern Ky.
1988  Fernanda Ovalle           =  -0.68      347  |   -0.24 1783 |   -0.43 2041 |  -10.61 2342 |  Eastern Mich.
1989  Silvia Gonzalez           =  -0.68      334  |   -0.07 1610 |   -0.61 2201 |   -0.79 1572 |  Cleveland St.
1990  Kyra Perkins              =  -0.68      248  |   +0.28 1317 |   -0.96 2520 |   +0.33 1478 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sierra Carson             =  -0.68      170  |   -1.19 2566 |   +0.51 1114 |   -1.37 1616 |  Dartmouth
1992  Saniya Jackson            =  -0.69      340  |   +1.44  568 |   -2.13 3040 |   -8.06 2182 |  Troy
1993  Grace O'Gara              =  -0.69      422  |   +0.53 1125 |   -1.22 2702 |   -0.03 1507 |  West Ga.
1994  Mia Gestosani             =  -0.69      337  |   -1.41 2701 |   +0.72  944 |   +3.60 1193 |  NJIT
1995  Cristina Jones            =  -0.69      390  |   +0.52 1130 |   -1.22 2698 |   -0.52 1543 |  Seattle U
1996  Jada Cook                 =  -0.69      190  |   +0.07 1478 |   -0.77 2345 |   -1.16 1600 |  Stony Brook
1997  Leah West                 =  -0.70       99  |   +0.52 1135 |   -1.22 2701 |  -15.31 2611 |  Belmont
1998  Brooklin Dailey           =  -0.70      347  |   -0.67 2163 |   -0.03 1642 |   -3.26 1779 |  Drake
1999  Idaysia Mercer            =  -0.71      226  |   -0.46 1987 |   -0.24 1854 |   -6.28 2039 |  Longwood
2000  Anaya Harris              =  -0.71      162  |   -0.15 1694 |   -0.56 2159 |   -3.77 1823 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Mirembe Twehamye Montanan =  -0.71      303  |   +0.78  938 |   -1.49 2841 |  -14.37 2550 |  Utah St.
2002  Antil Snoddy              =  -0.71      178  |   -0.48 2002 |   -0.23 1843 |   +1.05 1405 |  Missouri St.
2003  Victoria Rivera           =  -0.71      212  |   -1.29 2632 |   +0.58 1058 |  -10.95 2367 |  Pacific
2004  Jelena Savic              =  -0.71      213  |   -0.93 2362 |   +0.21 1393 |   +3.08 1239 |  Sacramento St.
2005  Da'Brya Clark             =  -0.72      235  |   -0.69 2180 |   -0.03 1637 |   -2.47 1711 |  Charlotte
2006  Madison Williams          =  -0.72      182  |   +0.34 1261 |   -1.06 2598 |   -4.30 1876 |  UIW
2007  Anja Djukic               =  -0.72      265  |   -0.68 2175 |   -0.04 1651 |   -5.58 1988 |  Coastal Carolina
2008  Mylea Monahan             =  -0.72      377  |   -0.99 2408 |   +0.26 1341 |   -3.69 1815 |  Drake
2009  Jocelyn Tate              =  -0.72      222  |   -1.02 2447 |   +0.30 1302 |  -29.75 3083 |  Southern U.
2010  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1350 |   -0.95 2513 |  -11.00 2374 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Maeve McErlane            =  -0.72      111  |   -0.99 2409 |   +0.26 1342 |   +5.82 1009 |  Colorado
2012  D'Asia Thomas-Harris      =  -0.73      257  |   -0.88 2335 |   +0.16 1458 |   +6.27  970 |  Arkansas
2013  Ryiah Wilson              =  -0.73      199  |   -1.56 2766 |   +0.83  853 |   -8.00 2174 |  Winthrop
2014  Anika Hyland              =  -0.73      158  |   -1.10 2506 |   +0.37 1235 |   -8.02 2175 |  SFA
2015  Milee Smith               =  -0.73      194  |   -0.37 1911 |   -0.37 1972 |   +4.46 1128 |  Dayton
2016  Mya Zaccagnini            =  -0.74      203  |   +0.68 1024 |   -1.42 2803 |   -5.05 1941 |  Iona
2017  Keandra Koorits           =  -0.74      201  |   +0.07 1477 |   -0.82 2390 |   +0.58 1452 |  Pepperdine
2018  Layla Gold                =  -0.74      231  |   -0.51 2033 |   -0.23 1845 |  -12.15 2441 |  Oakland
2019  Laura Hauge               =  -0.75      211  |   -0.26 1799 |   -0.49 2101 |   -2.03 1674 |  St. Thomas (MN)
2020  Amaya Lacy                =  -0.75      103  |   -0.79 2262 |   +0.04 1567 |   -5.37 1975 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Audrey Shindelar          =  -0.75      263  |   +0.55 1110 |   -1.30 2748 |   -5.17 1951 |  South Dakota St.
2022  Leyla Minor               =  -0.75      253  |   -0.56 2074 |   -0.19 1807 |   -4.56 1906 |  UNC Greensboro
2023  Tiarna Chambers-Desmond   =  -0.76      159  |   -0.70 2192 |   -0.05 1661 |   -5.34 1973 |  UNC Greensboro
2024  Otaifo Esenabhalu         =  -0.76      220  |   -0.95 2382 |   +0.19 1418 |   +1.19 1389 |  North Texas
2025  Braylee Winfrey           =  -0.76      301  |   +0.06 1492 |   -0.82 2398 |   -6.13 2032 |  SFA
2026  Liv Yergensen             =  -0.76      207  |   -1.58 2777 |   +0.82  860 |   -6.45 2052 |  Pacific
2027  Shaneka Campbell          =  -0.76      111  |   +0.51 1145 |   -1.27 2731 |   +1.12 1397 |  Richmond
2028  Xai Whitfield             =  -0.76      325  |   -0.25 1793 |   -0.51 2115 |   -2.95 1751 |  Middle Tenn.
2029  Savannah McGowan          =  -0.76      133  |   -0.31 1851 |   -0.45 2062 |   -5.61 1992 |  St. Thomas (MN)
2030  Promise Njoku             =  -0.76      139  |   -1.64 2811 |   +0.87  820 |   +3.05 1240 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aniya Hubbard             =  -0.77      364  |   -0.12 1669 |   -0.64 2236 |   -7.24 2115 |  Troy
2032  Gabriella Morales         =  -0.77      120  |   -0.35 1893 |   -0.41 2022 |  -10.36 2328 |  Jacksonville St.
2033  Teyahna Bond              =  -0.77      179  |   +0.22 1359 |   -0.99 2535 |  -11.40 2397 |  Hawaii
2034  Callie Levin              =  -0.77      312  |   +0.98  801 |   -1.75 2928 |  -12.43 2456 |  UNI
2035  Amiyah Donaldson          =  -0.78      161  |   -1.79 2898 |   +1.01  705 |   -3.98 1844 |  Hampton
2036  Denika Lightbourne        =  -0.78      342  |   -0.01 1553 |   -0.78 2353 |   -5.30 1967 |  FGCU
2037  Cristina Sánchez Cerqueir =  -0.78      261  |   -1.92 2944 |   +1.13  624 |   -9.92 2289 |  San Jose St.
2038  Mallory Heise             =  -0.79      105  |   -1.94 2956 |   +1.16  608 |   -4.65 1914 |  St. Bonaventure
2039  Maxine Sutisna            =  -0.79      126  |   -0.07 1611 |   -0.71 2291 |   -4.72 1922 |  Cal St. Fullerton
2040  Kennedi Alexander         =  -0.79      293  |   +0.11 1441 |   -0.90 2472 |   -5.02 1938 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Maddie Fitzpatrick        =  -0.79      414  |   -0.67 2166 |   -0.11 1725 |   -8.94 2224 |  Maine
2042  Lexi Sepulveda            =  -0.79      220  |   -0.09 1630 |   -0.71 2287 |   -9.44 2260 |  Southern Ind.
2043  Elizaveta Filchagina      =  -0.79      120  |   -0.32 1862 |   -0.47 2079 |   -9.33 2254 |  Washington St.
2044  Zeynep Ozel               =  -0.79      350  |   -0.21 1748 |   -0.58 2178 |   -3.88 1837 |  Dartmouth
2045  Mearah Whitehead          =  -0.79      343  |   +0.34 1263 |   -1.13 2645 |   -9.08 2236 |  Wofford
2046  Avery Cooper              =  -0.79      121  |   -0.10 1640 |   -0.70 2275 |   -7.11 2102 |  Creighton
2047  Ava Thomas                =  -0.80      244  |   +0.09 1458 |   -0.89 2459 |   -7.28 2119 |  Quinnipiac
2048  Jorynn Ross               =  -0.80      141  |   -0.40 1942 |   -0.40 2006 |   +2.66 1278 |  Houston
2049  Chanel Ndi                =  -0.80      133  |   -0.43 1962 |   -0.37 1979 |   -9.08 2238 |  Col. of Charleston
2050  Kenaya Klintman           =  -0.80      352  |   -0.50 2021 |   -0.30 1913 |  -12.82 2477 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Destiny Robinson          =  -0.80      159  |   -0.39 1934 |   -0.41 2016 |   -4.21 1867 |  Toledo
2052  Janna Vogelaar            =  -0.81      310  |   -0.22 1760 |   -0.59 2186 |   -6.04 2025 |  Col. of Charleston
2053  Tyja Beans                =  -0.81      149  |   +0.16 1410 |   -0.96 2523 |   -9.21 2245 |  Col. of Charleston
2054  Karma Wynn                =  -0.81      236  |   -0.43 1958 |   -0.38 1989 |  -12.41 2454 |  Northwestern St.
2055  Drew Alexander            =  -0.81      113  |   -0.15 1692 |   -0.66 2247 |  -12.75 2473 |  N.C. A&T
2056  Jenna Hopp                =  -0.81      197  |   -0.31 1853 |   -0.50 2109 |   -0.67 1562 |  South Dakota
2057  Sophia Pearl              =  -0.81      329  |   +0.30 1301 |   -1.11 2626 |   +6.81  927 |  Furman
2058  Savanna Jones             =  -0.81      179  |   -0.60 2107 |   -0.22 1832 |   +1.74 1346 |  Seton Hall
2059  Sa'lah Hemingway          =  -0.81      281  |   +0.06 1495 |   -0.87 2448 |   -5.30 1969 |  Howard
2060  Ineivi Plata              =  -0.82      209  |   -0.26 1804 |   -0.56 2163 |  -17.70 2707 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Madison Austin            =  -0.82      146  |   +0.18 1390 |   -1.00 2550 |   +2.46 1296 |  Illinois St.
2062  Miya Giles-Jones          =  -0.83      187  |   -0.44 1964 |   -0.39 2001 |  -11.37 2395 |  Florida A&M
2063  Laila Tull                =  -0.83      177  |   -0.88 2327 |   +0.05 1565 |  -17.35 2692 |  Gardner-Webb
2064  Jenna Twedt               =  -0.83      231  |   +0.63 1051 |   -1.47 2822 |  -14.42 2555 |  UNI
2065  Dylan Philip              =  -0.84      149  |   -0.89 2338 |   +0.05 1557 |   -7.55 2136 |  Montana St.
2066  Somah Kamara              =  -0.84      386  |   -0.48 1998 |   -0.36 1965 |  -13.37 2503 |  Tennessee St.
2067  Sa'Mahn Johnson           =  -0.84      296  |   -0.12 1664 |   -0.72 2301 |   -8.60 2206 |  NIU
2068  Carolina Williams         =  -0.85      268  |   -1.15 2539 |   +0.31 1295 |   +2.88 1253 |  New Hampshire
2069  Shakirah Edwards          =  -0.85      302  |   -1.11 2510 |   +0.26 1349 |   -8.06 2184 |  Troy
2070  Christina Liggio          =  -0.85      168  |   -1.11 2516 |   +0.26 1344 |   -8.28 2193 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Valencia Fontenelle-Posso =  -0.85      252  |   -0.58 2099 |   -0.27 1877 |  -13.56 2508 |  McNeese
2072  Nuria Ausaverri           =  -0.85      112  |   -0.23 1775 |   -0.62 2214 |   +1.18 1390 |  Boston College
2073  Ari Turla                 =  -0.85      104  |   +0.10 1449 |   -0.95 2516 |  -11.12 2384 |  FGCU
2074  Samari Bankhead           =  -0.86      256  |   +1.44  566 |   -2.30 3088 |   -2.84 1744 |  Seton Hall
2075  Faith Carson              =  -0.86      100  |   -0.82 2290 |   -0.03 1646 |   -6.53 2062 |  UT Arlington
2076  Finley van Bree           =  -0.86      168  |   -0.84 2298 |   -0.02 1633 |   +0.45 1467 |  Western Caro.
2077  Parris Parham             =  -0.86      365  |   -0.83 2294 |   -0.03 1645 |   -0.15 1512 |  West Ga.
2078  Erica Finney              =  -0.87      207  |   +0.90  853 |   -1.77 2936 |   -0.35 1529 |  LMU (CA)
2079  Mame Kane                 =  -0.87      163  |   -1.11 2518 |   +0.24 1361 |  -28.15 3058 |  Texas Southern
2080  Milagros Morell           =  -0.87      218  |   +0.08 1473 |   -0.95 2512 |  -10.16 2310 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Anaya Karriem             =  -0.88      184  |   -0.77 2242 |   -0.11 1716 |   -9.55 2268 |  N.C. A&T
2082  April Edwards             =  -0.88      222  |   -0.57 2085 |   -0.31 1923 |   -4.26 1873 |  Howard
2083  Micaela Carter            =  -0.88      393  |   +0.33 1275 |   -1.21 2692 |   -9.56 2270 |  Kansas City
2084  Lilah Turnbull            =  -0.88      226  |   -1.86 2928 |   +0.98  732 |  -21.41 2866 |  Central Mich.
2085  Aidan Langley             =  -0.89      244  |   -0.80 2272 |   -0.09 1699 |   -7.37 2123 |  Loyola Maryland
2086  Jaidyn Elam               =  -0.89      117  |   -0.87 2325 |   -0.01 1617 |   -3.82 1828 |  Arkansas St.
2087  Yaiza Paredes Diaz        =  -0.89      151  |   -1.17 2553 |   +0.28 1326 |   +3.30 1217 |  Southern Ill.
2088  Monajah Ford              =  -0.89      433  |   -1.75 2880 |   +0.86  832 |   -6.91 2086 |  South Carolina St.
2089  Grace O'Sullivan          =  -0.89      318  |   +0.41 1203 |   -1.30 2749 |   +1.63 1355 |  Princeton
2090  Kodee Williams-Sefo       =  -0.89      157  |   -0.97 2396 |   +0.08 1538 |   -0.30 1525 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Nikola Zdenkova           =  -0.89      129  |   -0.16 1704 |   -0.73 2310 |  -16.97 2677 |  Saint Peter's
2092  Skyler Walker             =  -0.89      191  |   -1.12 2523 |   +0.23 1378 |  -20.13 2822 |  Stonehill
2093  Amani Williams            =  -0.89      118  |   -1.02 2441 |   +0.12 1498 |  -14.14 2538 |  ULM
2094  Johlana Tatum             =  -0.89      166  |   -1.31 2642 |   +0.41 1197 |  -20.17 2825 |  Grambling
2095  Carol Silva               =  -0.90      298  |   -0.35 1883 |   -0.55 2153 |   -2.32 1701 |  Bowling Green
2096  Rania Curry               =  -0.90      161  |   -0.53 2045 |   -0.37 1978 |   -9.78 2280 |  N.C. A&T
2097  Cristina Osazuwa          =  -0.90      174  |   -0.65 2147 |   -0.25 1858 |   +4.96 1087 |  Kansas St.
2098  Gabby Scott               =  -0.90      124  |   +0.40 1211 |   -1.30 2752 |   -4.45 1895 |  UMBC
2099  Esther Kursite            =  -0.90      217  |   -0.88 2332 |   -0.02 1626 |  -14.50 2563 |  South Alabama
2100  Daria Shishkina           =  -0.90      379  |   -0.73 2213 |   -0.17 1787 |   -4.18 1862 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Jasmine Mckay             =  -0.90      248  |   -0.99 2411 |   +0.08 1530 |   -9.96 2290 |  New Haven
2102  Zyriah Price              =  -0.91      151  |   -0.08 1619 |   -0.83 2407 |   -8.77 2217 |  Hawaii
2103  Mya Hamilton              =  -0.91      193  |   -0.29 1834 |   -0.62 2219 |   -7.59 2140 |  Winthrop
2104  Emma Bryant               =  -0.91      118  |   -2.06 3005 |   +1.15  614 |   -4.58 1909 |  Idaho St.
2105  Mallory McQuietor         =  -0.92      268  |   -0.14 1684 |   -0.78 2360 |  -13.33 2500 |  Denver
2106  Nevaeh Lucious            =  -0.92      216  |   -1.39 2692 |   +0.47 1147 |   -0.61 1554 |  Missouri St.
2107  Jalyn Brown               =  -0.92      253  |   +0.77  946 |   -1.69 2905 |   -2.60 1721 |  UT Arlington
2108  Gianna Nichols            =  -0.92      360  |   +0.11 1442 |   -1.03 2582 |  -14.69 2579 |  Le Moyne
2109  Trinity Jones             =  -0.92      147  |   -0.04 1585 |   -0.88 2457 |   -2.89 1749 |  Cornell
2110  Abigail Holtman           =  -0.93      320  |   -0.82 2287 |   -0.10 1710 |   -0.81 1574 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Danielle Bennett          =  -0.93      158  |   -0.49 2011 |   -0.44 2044 |   -4.18 1861 |  Nicholls
2112  Kourtney Grossman         =  -0.93      284  |   -0.88 2334 |   -0.05 1658 |   +4.61 1114 |  Eastern Wash.
2113  Emilie Beggs              =  -0.93      100  |   +0.37 1236 |   -1.31 2756 |   +0.41 1471 |  San Francisco
2114  Lucy Aherne               =  -0.93      133  |   -0.55 2069 |   -0.38 1985 |  -14.37 2549 |  Saint Mary's (CA)
2115  Brooklyn Fely             =  -0.94      297  |   -0.08 1617 |   -0.86 2433 |   -3.37 1789 |  Southern Utah
2116  Alex Brown                =  -0.94      137  |   -1.16 2548 |   +0.23 1383 |   -1.03 1586 |  Stony Brook
2117  Ava Markowski             =  -0.94      283  |   -0.06 1603 |   -0.88 2454 |  -11.80 2424 |  Omaha
2118  JoJo Nworie               =  -0.94      218  |   -0.68 2173 |   -0.26 1870 |  -11.65 2415 |  Pacific
2119  Mariyah Brown             =  -0.94      120  |   -0.08 1626 |   -0.86 2435 |  -17.04 2681 |  Jacksonville
2120  KP Parr                   =  -0.95       99  |   -0.39 1930 |   -0.55 2157 |  -31.32 3102 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Ta'Niyah Davis            =  -0.95      140  |   +0.24 1343 |   -1.19 2673 |   -7.20 2111 |  Arkansas St.
2122  Camryn O'Neil             =  -0.95      225  |   -0.67 2160 |   -0.29 1898 |  -15.24 2605 |  Jackson St.
2123  Lilly Thomas              =  -0.95      299  |   +1.37  608 |   -2.32 3094 |   -8.84 2220 |  Quinnipiac
2124  Celaine Ricco             =  -0.95      127  |   -1.01 2438 |   +0.06 1551 |   +8.57  800 |  Syracuse
2125  Brooke Murrell            =  -0.95      269  |   -0.98 2399 |   +0.02 1580 |  -14.34 2548 |  Denver
2126  Olivia DiFranco           =  -0.95      100  |   -2.33 3075 |   +1.37  481 |   -5.80 2006 |  St. Bonaventure
2127  Zoe Richardson            =  -0.96      149  |   -1.71 2863 |   +0.75  914 |   -3.64 1813 |  USC Upstate
2128  Alexis Riggs              =  -0.96      140  |   -0.71 2203 |   -0.25 1859 |   -4.46 1898 |  VCU
2129  Sira Diarra               =  -0.96      104  |   -1.00 2430 |   +0.04 1571 |   -6.02 2021 |  Robert Morris
2130  Nia Chima                 =  -0.97      260  |   -1.16 2550 |   +0.19 1416 |   -1.37 1615 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Angelina Pelayo           =  -0.97      170  |   -0.61 2125 |   -0.36 1959 |  -11.24 2390 |  Wofford
2132  Petra Bozan               =  -0.97      351  |   +0.05 1505 |   -1.02 2566 |  -14.53 2564 |  Penn St.
2133  Genevive Wedemeyer        =  -0.98      261  |   -0.59 2103 |   -0.39 1991 |   +2.82 1264 |  Bryant
2134  Madyson Elliott           =  -0.98      191  |   -0.16 1705 |   -0.82 2392 |  -11.54 2406 |  Kennesaw St.
2135  Kennedy Lee               =  -0.98      214  |   -1.27 2620 |   +0.29 1318 |   -0.52 1542 |  San Diego St.
2136  Karissa Antoine           =  -0.98      274  |   -0.51 2032 |   -0.47 2078 |   +0.44 1469 |  Siena
2137  Audrey Shields            =  -0.98      146  |   -0.42 1956 |   -0.56 2161 |   -8.06 2183 |  Providence
2138  Christa Ramos             =  -0.98      101  |   -0.73 2216 |   -0.25 1860 |  -17.77 2710 |  Central Conn. St.
2139  Maleyni Tolliver          =  -0.98      214  |   -0.52 2038 |   -0.46 2071 |  -11.69 2417 |  San Jose St.
2140  Mackenzie Blackford       =  -0.99      316  |   -0.57 2084 |   -0.42 2029 |   -3.78 1826 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Carly Sweazie             =  -0.99      119  |   -0.54 2062 |   -0.45 2053 |   -2.85 1746 |  NJIT
2142  LAKIARA ALEXANDER         =  -0.99      327  |   +0.01 1542 |   -1.00 2541 |  -13.69 2513 |  Tennessee St.
2143  Taylor Ross               =  -0.99      207  |   +0.30 1303 |   -1.29 2743 |   -7.51 2133 |  UTSA
2144  Justine Henry             =  -0.99      409  |   -0.10 1643 |   -0.89 2463 |   -6.46 2054 |  Marist
2145  Dagny Slomack             =  -0.99      192  |   -0.31 1859 |   -0.68 2261 |   +2.83 1261 |  UMBC
2146  Mya Jones                 =  -0.99      231  |   +0.02 1528 |   -1.02 2562 |   -1.44 1622 |  West Ga.
2147  Madison Bob               =  -0.99      255  |   -0.04 1584 |   -0.96 2518 |   +0.35 1475 |  George Mason
2148  Ella Corry                =  -0.99      319  |   +0.13 1431 |   -1.12 2636 |   -9.05 2232 |  Buffalo
2149  MG Talle                  =  -1.00      308  |   -0.78 2251 |   -0.22 1835 |   +1.84 1336 |  Dayton
2150  T'yana Todd               =  -1.00      299  |   +0.27 1323 |   -1.27 2729 |   +0.72 1434 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Cam Ward                  =  -1.00      279  |   +0.56 1106 |   -1.56 2865 |   -7.58 2139 |  Jacksonville St.
2152  Taylor Smith              =  -1.00      324  |   -0.15 1696 |   -0.85 2421 |   -2.00 1670 |  Gonzaga
2153  Gentry Baldwin            =  -1.00      417  |   +0.02 1532 |   -1.02 2569 |  -12.67 2469 |  Oral Roberts
2154  Ema Karim                 =  -1.00      269  |   -0.15 1697 |   -0.85 2423 |   -0.15 1514 |  Hofstra
2155  Peyton Hoblock            =  -1.00      187  |   -1.00 2429 |   -0.00 1608 |   -5.33 1971 |  Dartmouth
2156  Fantasia James            =  -1.01      217  |   -1.24 2599 |   +0.23 1380 |   -3.02 1759 |  FIU
2157  Nevaeh Wingate            =  -1.01      211  |   -2.30 3071 |   +1.29  526 |  -11.88 2427 |  NIU
2158  Jazlyn Powell             =  -1.01      118  |   -0.62 2130 |   -0.39 2003 |  -14.07 2531 |  Lindenwood
2159  Jovana Spasovski          =  -1.02      179  |   -0.94 2369 |   -0.09 1697 |   -9.24 2246 |  Tarleton St.
2160  Hildur Gunnsteinsdóttir   =  -1.02      258  |   -0.41 1944 |   -0.62 2210 |   -6.90 2085 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Elauni Bennett            =  -1.02      302  |   +0.32 1281 |   -1.35 2768 |  -11.12 2382 |  Kansas City
2162  Shanaii Gamble            =  -1.02      292  |   -0.71 2197 |   -0.32 1929 |  -19.69 2806 |  Coppin St.
2163  Mya Moore                 =  -1.03      148  |   -0.96 2392 |   -0.06 1674 |   -3.50 1803 |  Xavier
2164  Makayla Roberson          =  -1.04      310  |   +0.07 1483 |   -1.11 2618 |   -9.29 2252 |  Samford
2165  Jermesha Frierson         =  -1.04      341  |   -0.90 2344 |   -0.13 1749 |   -2.03 1673 |  Arkansas St.
2166  Brooklyn Vaughn           =  -1.04      335  |   +0.12 1437 |   -1.16 2656 |   -8.84 2221 |  Loyola Chicago
2167  Ava Renninger             =  -1.04      124  |   +0.69 1012 |   -1.73 2921 |   -5.71 2000 |  Towson
2168  Reese Downey              =  -1.04      419  |   -2.06 3004 |   +1.02  700 |   -9.18 2243 |  FDU
2169  Maria Serrano             =  -1.04      225  |   -1.40 2695 |   +0.36 1252 |  -22.39 2904 |  Evansville
2170  Jesstynie Scott           =  -1.05      308  |   -0.85 2305 |   -0.20 1811 |   -7.23 2114 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Tatiana Collazo           =  -1.05      186  |   -1.67 2833 |   +0.62 1026 |   -4.78 1925 |  UTEP
2172  Kaylani Polk              =  -1.05      195  |   -0.25 1789 |   -0.80 2372 |  -15.98 2630 |  UC Riverside
2173  Lisa Thompson             =  -1.05      212  |   -0.26 1805 |   -0.79 2366 |  -16.52 2654 |  Utah St.
2174  Kayla Washington          =  -1.05      142  |   +0.45 1179 |   -1.50 2842 |  -12.33 2452 |  Longwood
2175  Eve Blagrove              =  -1.05      237  |   -0.29 1840 |   -0.76 2337 |  -10.87 2358 |  San Jose St.
2176  Angela Le Faou            =  -1.05      234  |   -0.16 1709 |   -0.89 2464 |  -11.27 2394 |  Loyola Chicago
2177  Tess Wiczek               =  -1.05      277  |   +0.69 1014 |   -1.74 2926 |  -11.58 2411 |  Lipscomb
2178  Dylan Swindle             =  -1.06      325  |   +0.30 1305 |   -1.35 2771 |   -4.42 1891 |  Cal St. Fullerton
2179  Jamiria Jones             =  -1.06      290  |   -1.44 2718 |   +0.39 1224 |   -0.97 1582 |  Ga. Southern
2180  Jade Crook                =  -1.06      239  |   -0.31 1855 |   -0.75 2325 |   +6.66  938 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Helena Keane              =  -1.06      142  |   -1.06 2480 |   +0.01 1598 |   -0.20 1520 |  Yale
2182  Tegan Young               =  -1.06      180  |   -0.87 2316 |   -0.19 1806 |   -7.78 2158 |  UC Davis
2183  Anilys Rolon              =  -1.06      245  |   -0.79 2263 |   -0.27 1878 |   -7.07 2098 |  Col. of Charleston
2184  Lexi Carnegie             =  -1.06      195  |   -0.18 1724 |   -0.89 2461 |   +2.02 1323 |  Monmouth
2185  Maddie Heiss              =  -1.07      349  |   -0.16 1703 |   -0.91 2484 |  -10.16 2309 |  Wofford
2186  Aaryn Battle              =  -1.07      279  |   -1.72 2869 |   +0.65  993 |   -6.42 2051 |  Hampton
2187  Ella Kreuzer              =  -1.07      254  |   -0.17 1721 |   -0.90 2473 |   -5.95 2013 |  Bucknell
2188  Sanyiah Littlejohn        =  -1.07      142  |   -0.27 1811 |   -0.80 2377 |  -11.27 2392 |  Delaware
2189  Zoey Rixter               =  -1.08      231  |   -1.33 2655 |   +0.26 1347 |   -6.08 2029 |  Hampton
2190  Erica Hall                =  -1.08      296  |   +0.56 1101 |   -1.64 2889 |   -9.97 2292 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kendall Lacoste           =  -1.08      156  |   -0.81 2280 |   -0.27 1883 |  -12.69 2470 |  West Florida
2192  Olivia Flynn              =  -1.09      253  |   +0.02 1529 |   -1.11 2623 |   -6.92 2088 |  IU Indy
2193  Alena Fusetti             =  -1.09      240  |   -0.54 2057 |   -0.56 2160 |   -8.31 2194 |  Mercyhurst
2194  Hannah Griffin            =  -1.10      377  |   -0.36 1902 |   -0.74 2314 |   -6.78 2078 |  Holy Cross
2195  Aminata Sowe              =  -1.10      346  |   -0.60 2111 |   -0.49 2104 |   -4.46 1897 |  Louisiana
2196  Kira-May Filemu           =  -1.10      251  |   -0.60 2109 |   -0.50 2107 |   -7.21 2113 |  CSUN
2197  Molly Mescall             =  -1.10      181  |   -2.01 2987 |   +0.91  782 |   -7.69 2150 |  Canisius
2198  Chania Price              =  -1.10      265  |   -0.65 2150 |   -0.45 2056 |   +0.51 1457 |  North Texas
2199  Joi Williams              =  -1.11      381  |   -0.19 1731 |   -0.92 2493 |   -6.48 2056 |  App State
2200  Jakyra Jackson            =  -1.11      309  |   -0.03 1576 |   -1.08 2608 |  -14.10 2534 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Justus Fitzgerald         =  -1.11      124  |   -1.11 2517 |   +0.00 1603 |   -9.28 2250 |  Hampton
2202  Karis Thomas              =  -1.11      296  |   -0.37 1915 |   -0.74 2316 |   -2.66 1729 |  Purdue Fort Wayne
2203  Ashari Cassell            =  -1.11      224  |   -0.64 2140 |   -0.47 2083 |   -6.81 2081 |  Cal St. Fullerton
2204  Kiarra McElrath           =  -1.12      314  |   -1.74 2876 |   +0.63 1020 |   -5.22 1957 |  Hampton
2205  Addison Godby             =  -1.12      260  |   -1.96 2962 |   +0.84  849 |  -15.63 2622 |  Stetson
2206  Gloria Tony               =  -1.12      251  |   -0.76 2240 |   -0.36 1960 |   -5.85 2009 |  UNC Greensboro
2207  Ophir Weintraub           =  -1.12      198  |   -1.90 2937 |   +0.78  893 |  -15.83 2624 |  FDU
2208  Shyla Montgomery          =  -1.12      433  |   -1.12 2521 |   -0.00 1605 |   -4.16 1860 |  UAlbany
2209  Norah Clark               =  -1.12      311  |   -0.96 2391 |   -0.16 1771 |  -13.81 2518 |  Wyoming
2210  Monica Williams           =  -1.12      199  |   -2.08 3008 |   +0.96  750 |   -6.64 2067 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Kennedy Herrig            =  -1.12      137  |   -0.12 1666 |   -1.00 2548 |  -12.88 2481 |  Western Ill.
2212  Nika Lokica               =  -1.12      399  |   +0.60 1074 |   -1.73 2918 |   -2.30 1700 |  Purdue Fort Wayne
2213  Delaney Arredondo         =  -1.13      145  |   -1.17 2556 |   +0.04 1568 |  -10.30 2322 |  Nevada
2214  Nadia Bernard             =  -1.13      174  |   -0.77 2247 |   -0.36 1966 |   -8.51 2199 |  CSUN
2215  Kendall Scott             =  -1.13      148  |   -0.25 1796 |   -0.88 2455 |  -15.49 2617 |  Delaware
2216  Faith Acker               =  -1.14      174  |   -0.24 1782 |   -0.89 2467 |   -8.58 2204 |  SFA
2217  Talia Kemp                =  -1.14      289  |   -0.80 2266 |   -0.35 1951 |  -16.21 2643 |  Little Rock
2218  Arionna Patterson         =  -1.14      212  |   -0.19 1733 |   -0.96 2517 |   -9.16 2241 |  Louisiana
2219  Makiah Asidanya           =  -1.15      133  |   -1.13 2529 |   -0.02 1630 |   -4.06 1850 |  UC Irvine
2220  Ni'Rah Clark              =  -1.15      168  |   -0.71 2199 |   -0.44 2050 |  -11.09 2381 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Chloe Gannon              =  -1.16      213  |   -0.03 1574 |   -1.12 2638 |  -11.96 2433 |  Southern Ind.
2222  Taliah Martin             =  -1.16      132  |   -0.39 1928 |   -0.77 2347 |  -13.20 2497 |  Troy
2223  Kirstine Munk             =  -1.16      229  |   -1.22 2586 |   +0.06 1553 |  -18.48 2742 |  Portland St.
2224  Kaila Francis             =  -1.16      139  |   -1.52 2751 |   +0.36 1251 |  -11.92 2429 |  Colgate
2225  Breah Franks              =  -1.16      127  |   -0.85 2301 |   -0.32 1928 |  -11.83 2425 |  Queens (NC)
2226  Rose Azmoudeh             =  -1.17      298  |   -0.17 1712 |   -1.00 2545 |   -7.51 2132 |  Boston U.
2227  Jayda Queeley             =  -1.17      109  |   -0.71 2206 |   -0.45 2060 |   -2.46 1708 |  San Francisco
2228  Mya Skoff                 =  -1.17      402  |   +0.10 1445 |   -1.27 2732 |   -9.58 2271 |  Omaha
2229  Audia Young               =  -1.17      114  |   +0.01 1537 |   -1.18 2671 |   -8.97 2228 |  Charlotte
2230  Erica King                =  -1.17      285  |   -0.69 2181 |   -0.48 2092 |   -6.00 2019 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kali Fortson              =  -1.17      109  |   -2.60 3119 |   +1.42  455 |  -11.54 2407 |  Bradley
2232  Lauren Gerken             =  -1.17      370  |   -0.17 1723 |   -1.00 2546 |   -1.76 1655 |  Bowling Green
2233  Asia Patin                =  -1.18      147  |   -1.81 2909 |   +0.64 1009 |   -7.13 2106 |  Coastal Carolina
2234  Asianae Nicholson         =  -1.18      189  |   -0.98 2406 |   -0.20 1809 |  -24.98 2982 |  Alabama A&M
2235  Emerald Parker            =  -1.18      300  |   -1.10 2501 |   -0.08 1695 |   +3.63 1190 |  Texas A&M
2236  Sydney-James Desroches    =  -1.18      282  |   -1.26 2615 |   +0.08 1535 |   -0.55 1548 |  ETSU
2237  Jana Falsdottir           =  -1.18      310  |   -0.70 2194 |   -0.48 2086 |   -5.19 1954 |  Cal St. Fullerton
2238  Ayianna Johnson           =  -1.18      161  |   -0.37 1912 |   -0.82 2389 |   +4.34 1135 |  Arkansas
2239  Chloe Parker              =  -1.18      173  |   -0.79 2264 |   -0.39 1998 |   -4.21 1869 |  Air Force
2240  Nevaeh Williams           =  -1.19      190  |   -1.39 2690 |   +0.20 1405 |  -20.89 2846 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Ugne Sirtautaite          =  -1.19      253  |   -0.83 2293 |   -0.36 1968 |   -2.69 1731 |  Fordham
2242  Deena Holmes              =  -1.19      110  |   -0.43 1959 |   -0.77 2342 |  -24.86 2981 |  Southeastern La.
2243  Lara Langermann           =  -1.19      451  |   -0.59 2102 |   -0.60 2199 |   -4.31 1879 |  UAlbany
2244  Clara Koulibaly           =  -1.19      146  |   -0.69 2179 |   -0.51 2113 |   -5.77 2004 |  Wichita St.
2245  Micah O'Dell              =  -1.20      370  |   -1.37 2677 |   +0.18 1438 |   -2.51 1714 |  Mercer
2246  Roge'Ne' Hillard          =  -1.20      132  |   -1.34 2659 |   +0.14 1482 |  -16.16 2640 |  ULM
2247  Jaida Redwine             =  -1.20      319  |   -1.82 2915 |   +0.62 1030 |  -14.39 2551 |  South Alabama
2248  Enjulina Gonzalez         =  -1.21      354  |   +0.36 1248 |   -1.57 2867 |  -15.54 2619 |  Penn St.
2249  Norah Moo                 =  -1.21      289  |   -0.46 1986 |   -0.74 2321 |   -6.32 2042 |  UNLV
2250  Kaylyn Lelie              =  -1.21      156  |   -1.16 2545 |   -0.05 1659 |  -23.62 2945 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Kristian Hieskill         =  -1.21      142  |   -0.51 2035 |   -0.70 2278 |  -13.07 2490 |  Tarleton St.
2252  Maya Robinson             =  -1.21      112  |   -0.92 2356 |   -0.29 1904 |  -13.00 2486 |  Winthrop
2253  Karsen Marshall           =  -1.21      220  |   -1.38 2681 |   +0.17 1447 |   -3.87 1836 |  Indiana St.
2254  Aikaterini Sotiria Yfanto =  -1.21      108  |   -1.05 2466 |   -0.16 1776 |  -24.76 2978 |  Georgia St.
2255  Emory Klatt               =  -1.21      254  |   +0.19 1385 |   -1.41 2797 |  -14.12 2535 |  Kent St.
2256  Tatum Brown               =  -1.22      223  |   +0.03 1525 |   -1.25 2717 |   -9.16 2240 |  Jacksonville
2257  Faith Walker              =  -1.22      200  |   -0.23 1769 |   -1.00 2542 |   -9.19 2244 |  Ball St.
2258  Tracey Bershers           =  -1.22      225  |   +0.06 1498 |   -1.28 2737 |  -11.92 2430 |  Kennesaw St.
2259  Samaria Taylor            =  -1.22      116  |   -1.05 2472 |   -0.17 1785 |  -28.98 3071 |  Morehead St.
2260  Hannah Moss               =  -1.23      201  |   -0.19 1734 |   -1.03 2581 |   +1.01 1412 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Amaya Harris              =  -1.23      315  |   -0.67 2162 |   -0.56 2162 |  -18.45 2741 |  N.C. Central
2262  Camiah Muldrow            =  -1.23      128  |   +0.45 1174 |   -1.69 2903 |  -10.95 2365 |  App State
2263  Molly O'Riordan           =  -1.23      300  |   -0.86 2312 |   -0.38 1984 |   -0.58 1550 |  Dayton
2264  Paris Santacaterina       =  -1.23      173  |   -1.78 2895 |   +0.54 1084 |   -9.09 2239 |  Central Ark.
2265  Mayla Ham                 =  -1.23      102  |   -0.32 1865 |   -0.91 2489 |   -4.34 1881 |  Bethune-Cookman
2266  Keshia Vitalicio          =  -1.24      113  |   -0.48 1999 |   -0.76 2335 |   -7.21 2112 |  Lehigh
2267  Alyssa Bartlett           =  -1.24      182  |   -1.46 2724 |   +0.23 1382 |   -3.83 1830 |  South Dakota
2268  Jarius Powers             =  -1.24      248  |   -0.89 2339 |   -0.35 1950 |   -9.90 2285 |  Lindenwood
2269  Elle Blatchford           =  -1.24      251  |   -0.02 1566 |   -1.23 2704 |   -8.36 2197 |  North Florida
2270  Alena Cofield             =  -1.24      159  |   -0.17 1720 |   -1.07 2605 |   -4.61 1911 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Sravya Janapati           =  -1.25      154  |   -0.34 1880 |   -0.90 2479 |   -7.35 2121 |  Brown
2272  Aysia Hinton              =  -1.25      319  |   -0.21 1746 |   -1.04 2585 |  -20.04 2821 |  N.C. Central
2273  Giselle Eke               =  -1.25      126  |   -0.17 1714 |   -1.08 2609 |  -15.53 2618 |  West Florida
2274  Kaylen Reed               =  -1.25      358  |   -0.05 1601 |   -1.19 2681 |   -8.52 2201 |  Western Ill.
2275  Amber Scalia              =  -1.25      238  |   -0.72 2211 |   -0.53 2137 |   +2.17 1312 |  Miami (OH)
2276  Zamyra Goode              =  -1.26      130  |   -0.43 1961 |   -0.83 2404 |   -6.59 2065 |  North Ala.
2277  Keira Hudson              =  -1.26      236  |   -1.57 2769 |   +0.31 1291 |   -2.09 1679 |  USC Upstate
2278  Ali'a Matavao             =  -1.26      124  |   -1.75 2881 |   +0.49 1125 |   -4.76 1923 |  LMU (CA)
2279  Na-kyah Williams          =  -1.26      253  |   -1.44 2719 |   +0.18 1430 |  -14.20 2541 |  Central Conn. St.
2280  Elise Hill                =  -1.26      205  |   -1.94 2954 |   +0.68  978 |   -1.22 1606 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Alanah Pooler             =  -1.26      249  |   -1.12 2524 |   -0.14 1755 |  -13.23 2499 |  Alabama St.
2282  Kelian Cedano             =  -1.26      253  |   -0.36 1903 |   -0.90 2478 |   -3.18 1774 |  Hofstra
2283  Reagan Sipla              =  -1.27      340  |   -0.63 2136 |   -0.63 2233 |   -7.75 2152 |  IU Indy
2284  Viktoria Ranisavljevic    =  -1.27      257  |   -1.03 2449 |   -0.24 1852 |   -3.39 1792 |  UAB
2285  Isabella Ragone           =  -1.27      140  |   +0.13 1436 |   -1.40 2793 |   +6.53  949 |  Notre Dame
2286  Asa Wolfram               =  -1.27      177  |   -0.73 2212 |   -0.55 2147 |   -4.08 1852 |  Idaho St.
2287  Rylie Whitehair           =  -1.28      151  |   +0.03 1524 |   -1.31 2758 |  -18.27 2734 |  UTRGV
2288  Autumn Simon              =  -1.28      133  |   -1.68 2836 |   +0.39 1220 |  -25.38 2992 |  Delaware St.
2289  Tuana Coskun              =  -1.28      331  |   -1.01 2432 |   -0.28 1886 |   -2.46 1709 |  East Carolina
2290  Elizabeth Johnson         =  -1.29      204  |   -1.52 2753 |   +0.24 1369 |  -14.61 2573 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Meghan Murray             =  -1.29      259  |   +0.94  831 |   -2.23 3074 |   -2.77 1735 |  Robert Morris
2292  Taryn Bond                =  -1.29      160  |   -1.49 2745 |   +0.20 1409 |  -12.27 2448 |  Hawaii
2293  Desi Taylor               =  -1.29      224  |   -0.89 2340 |   -0.40 2007 |  -19.51 2798 |  UMES
2294  Sydne Tolbert             =  -1.29      383  |   -0.13 1681 |   -1.16 2659 |   -1.53 1633 |  West Ga.
2295  Ify Nwaobi                =  -1.30      271  |   -1.11 2514 |   -0.19 1800 |   -8.04 2180 |  Liberty
2296  Tabi Clark                =  -1.30      166  |   -1.64 2814 |   +0.34 1263 |   -5.22 1958 |  Utah Valley
2297  Yonta Vaughn              =  -1.30      283  |   -0.28 1825 |   -1.02 2573 |  -29.37 3075 |  Morgan St.
2298  Diana Szakolczi           =  -1.30      262  |   -0.53 2043 |   -0.78 2356 |  -19.79 2813 |  Southeastern La.
2299  Torri James               =  -1.30      266  |   +0.12 1438 |   -1.42 2806 |   -4.66 1917 |  Western Ky.
2300  Constanza Aravena         =  -1.30      196  |   -1.06 2475 |   -0.25 1856 |  -12.16 2442 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Sophie Elzina René        =  -1.31      104  |   -0.54 2059 |   -0.77 2346 |  -13.89 2523 |  Binghamton
2302  Kendal Brueggen           =  -1.31      218  |   -0.56 2076 |   -0.75 2326 |   -1.73 1651 |  Missouri St.
2303  Jarahle Daniels           =  -1.31      299  |   -1.94 2955 |   +0.64 1010 |   -2.60 1723 |  Bethune-Cookman
2304  Maraja Pass               =  -1.31      190  |   -0.14 1686 |   -1.17 2662 |  -11.71 2419 |  N.C. A&T
2305  Savannah Robinson-Holmes  =  -1.31      184  |   -1.62 2795 |   +0.30 1298 |   -6.04 2024 |  UNC Greensboro
2306  Presly Samz               =  -1.32      188  |   -1.33 2653 |   +0.01 1596 |  -14.63 2574 |  Lipscomb
2307  Madison Davis             =  -1.32      307  |   -0.13 1683 |   -1.19 2674 |   -7.75 2154 |  Western Ill.
2308  Mariah Knight             =  -1.32      212  |   -0.54 2060 |   -0.78 2363 |  -17.68 2706 |  Georgia St.
2309  Kitali Youmans            =  -1.32      154  |   -1.04 2456 |   -0.28 1895 |  -18.20 2731 |  Chicago St.
2310  N'Kiyah Burge             =  -1.32      143  |   -0.71 2198 |   -0.62 2208 |   -7.68 2149 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Kamrah Banks              =  -1.32      133  |   -1.49 2741 |   +0.17 1449 |  -21.16 2854 |  Penn St.
2312  Michaela Hodge            =  -1.32      106  |   -0.56 2071 |   -0.77 2344 |   -7.60 2142 |  Hofstra
2313  Peyton Bradley            =  -1.33      274  |   +0.09 1460 |   -1.41 2800 |   -3.06 1760 |  UAB
2314  Kailah Correa             =  -1.33      143  |   -1.46 2725 |   +0.13 1484 |   -1.64 1642 |  Monmouth
2315  Amany Lopez               =  -1.33      166  |   -2.09 3012 |   +0.76  910 |  -15.22 2604 |  UNC Asheville
2316  Jasmine Jordan            =  -1.34      120  |   -0.60 2112 |   -0.73 2311 |   -8.65 2211 |  Arkansas St.
2317  Kendall Eddy              =  -1.34      370  |   -0.63 2132 |   -0.71 2293 |   -6.93 2089 |  Holy Cross
2318  Violet McNece             =  -1.34      301  |   -1.28 2625 |   -0.06 1664 |  -10.58 2340 |  Lindenwood
2319  Liz Murphy                =  -1.34      131  |   -0.47 1995 |   -0.87 2445 |   -7.24 2116 |  UT Arlington
2320  Alejandra Rioja           =  -1.35      202  |   +0.43 1194 |   -1.78 2939 |  -19.65 2804 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Madison Ruff              =  -1.35      314  |   -1.39 2685 |   +0.04 1573 |   -7.83 2163 |  Winthrop
2322  Kailey Starks             =  -1.35      267  |   -0.44 1966 |   -0.91 2488 |   -5.30 1968 |  Western Mich.
2323  Grace Nelson              =  -1.35      206  |   -0.96 2390 |   -0.39 1996 |   +2.04 1321 |  Illinois St.
2324  Fabiana Poindujour        =  -1.35      300  |   -0.91 2348 |   -0.44 2049 |  -10.12 2305 |  LIU
2325  Kiyah Lewis               =  -1.36      132  |   -0.23 1768 |   -1.13 2641 |   -3.57 1809 |  Ga. Southern
2326  Alex Covill               =  -1.36      267  |   -0.49 2014 |   -0.87 2446 |   -7.67 2148 |  Washington St.
2327  Katie Duncan              =  -1.36      227  |   +0.18 1395 |   -1.54 2856 |   -9.44 2261 |  New Mexico
2328  Klea Kaci                 =  -1.37      167  |   -0.95 2385 |   -0.42 2028 |   -4.61 1910 |  Wichita St.
2329  Saoirse Smart             =  -1.37      138  |   -0.70 2196 |   -0.67 2253 |  -19.10 2774 |  Presbyterian
2330  Mylee Guinn               =  -1.38      145  |   -1.49 2742 |   +0.12 1501 |   +7.00  910 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Teaira Kelley             =  -1.38      327  |   -0.46 1983 |   -0.92 2492 |  -10.71 2347 |  New Haven
2332  Jayla Williams            =  -1.38      157  |   -1.90 2934 |   +0.52 1105 |   -8.64 2210 |  Creighton
2333  Josefine Enander          =  -1.38      258  |   -0.92 2359 |   -0.46 2065 |   -6.92 2087 |  McNeese
2334  Jasmine Perry             =  -1.38      254  |   +0.16 1408 |   -1.54 2855 |  -11.48 2404 |  Loyola Chicago
2335  Madison Watts             =  -1.38      293  |   -0.61 2122 |   -0.77 2343 |  -17.85 2719 |  Northern Ariz.
2336  Kaiya Rain Tucker         =  -1.38      391  |   -0.88 2326 |   -0.51 2111 |   +0.25 1486 |  Siena
2337  Giselle Grant             =  -1.38      168  |   -1.92 2942 |   +0.53 1091 |   -5.77 2005 |  Iona
2338  Kennedy Moore             =  -1.38      156  |   -0.41 1951 |   -0.97 2526 |  -14.66 2577 |  Montana
2339  Siena Guttadauro          =  -1.39      215  |   +0.65 1039 |   -2.04 3024 |   -6.50 2058 |  Weber St.
2340  Tasha Chudy               =  -1.39      184  |   +0.46 1172 |   -1.85 2968 |  -16.78 2668 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Clarke Jackson            =  -1.39      275  |   -0.72 2210 |   -0.67 2255 |   -7.05 2095 |  Cornell
2342  Tiauna King               =  -1.39      264  |   -0.53 2048 |   -0.86 2442 |   -7.90 2169 |  Troy
2343  Shelcie LeBlanc           =  -1.39      208  |   -0.70 2190 |   -0.69 2273 |   -4.50 1901 |  Nicholls
2344  Carys Roy                 =  -1.40      209  |   -0.82 2284 |   -0.58 2177 |  -16.67 2664 |  Saint Peter's
2345  Mya Alston                =  -1.41      212  |   -0.41 1950 |   -0.99 2537 |   -9.27 2248 |  Quinnipiac
2346  Cire Worley               =  -1.41      352  |   -0.75 2231 |   -0.65 2240 |  -18.23 2732 |  Norfolk St.
2347  Maia Rhay                 =  -1.41      148  |   -0.80 2267 |   -0.61 2205 |  -11.37 2396 |  Utah Tech
2348  Laura Martinez            =  -1.41      272  |   +0.25 1335 |   -1.66 2894 |  -12.67 2467 |  McNeese
2349  Tia Bryant                =  -1.41      124  |   -0.80 2268 |   -0.62 2209 |  -23.51 2939 |  Gardner-Webb
2350  Ellie Taylor              =  -1.42      190  |   -0.31 1854 |   -1.11 2620 |  -14.53 2565 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Lexi Castator             =  -1.42      267  |   -0.42 1955 |   -0.99 2538 |   -1.28 1609 |  USC Upstate
2352  Jordanna Schrecker        =  -1.42      269  |   -1.84 2920 |   +0.42 1187 |   -9.26 2247 |  Sacred Heart
2353  Cici Hernandez            =  -1.42      336  |   -0.08 1624 |   -1.34 2766 |   -7.69 2151 |  Mercyhurst
2354  Lexi Primus               =  -1.43      305  |   -0.35 1890 |   -1.08 2607 |  -13.36 2501 |  Lipscomb
2355  Dahni Suggs               =  -1.43      131  |   -1.22 2584 |   -0.21 1827 |  -21.17 2855 |  Norfolk St.
2356  Kayla Lee                 =  -1.44      133  |   -0.41 1946 |   -1.03 2578 |   -9.29 2251 |  Bethune-Cookman
2357  Alanna Tatum              =  -1.44      147  |   -1.27 2621 |   -0.17 1777 |   -6.04 2026 |  ETSU
2358  Kimora Smith              =  -1.44      129  |   -1.11 2513 |   -0.33 1934 |  -15.91 2628 |  South Carolina St.
2359  Keke Butler               =  -1.44      237  |   -1.04 2454 |   -0.40 2009 |   -7.10 2101 |  Fla. Atlantic
2360  Mani Piljevic             =  -1.44      293  |   -0.05 1593 |   -1.39 2789 |   -4.76 1924 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Paula Pique               =  -1.44      432  |   -0.87 2318 |   -0.58 2175 |   -2.30 1698 |  Cleveland St.
2362  Dalanna Carter            =  -1.44      327  |   -0.05 1595 |   -1.40 2792 |   -6.19 2036 |  Old Dominion
2363  Trinity Vance             =  -1.44      271  |   +0.07 1481 |   -1.51 2848 |   -6.33 2043 |  Old Dominion
2364  Noelia Mourino            =  -1.44      167  |   -1.18 2565 |   -0.26 1869 |   -1.98 1667 |  San Francisco
2365  Lana Korićanac            =  -1.44      165  |   -1.10 2502 |   -0.35 1953 |  -16.58 2660 |  Eastern Ill.
2366  Mason Borcherding         =  -1.44      149  |   -0.45 1975 |   -0.99 2540 |   -4.30 1875 |  Boise St.
2367  Maddie Vejsicky           =  -1.45      265  |   -0.35 1885 |   -1.10 2614 |  -12.84 2479 |  Valparaiso
2368  Jessica Borders           =  -1.45      102  |   -0.65 2149 |   -0.80 2373 |  -21.21 2857 |  UTRGV
2369  Claudia Crespo Sanchez    =  -1.45      161  |   -1.05 2471 |   -0.40 2008 |  -25.44 2994 |  Merrimack
2370  Nykira Arrington          =  -1.45      149  |   -1.13 2531 |   -0.32 1930 |  -13.02 2488 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Skyla Mastronardi         =  -1.46      154  |   -0.76 2234 |   -0.70 2283 |   -3.51 1806 |  William & Mary
2372  Hailey Jackson            =  -1.46      330  |   +0.07 1486 |   -1.53 2853 |   -1.99 1668 |  UAB
2373  Paulina Reichenauer       =  -1.46      113  |   -0.87 2321 |   -0.59 2188 |  -15.16 2600 |  Queens (NC)
2374  Lauren Wright             =  -1.46      196  |   -1.05 2465 |   -0.41 2023 |  -10.98 2371 |  American
2375  Hana Abdel Aal            =  -1.46      225  |   -0.64 2142 |   -0.82 2396 |  -22.61 2918 |  Bellarmine
2376  Takeira Ramey             =  -1.47      187  |   -1.62 2798 |   +0.16 1460 |  -11.96 2432 |  Loyola Maryland
2377  Angela Mirkovic           =  -1.47      100  |   +0.06 1497 |   -1.52 2850 |  -22.49 2912 |  UT Martin
2378  Meg Lucas                 =  -1.47      371  |   -0.56 2079 |   -0.91 2485 |  -10.05 2299 |  Buffalo
2379  Allison Clarke            =  -1.47      318  |   +0.54 1116 |   -2.01 3018 |   +1.24 1383 |  LMU (CA)
2380  Rosalie Mercille          =  -1.48      380  |   +0.33 1271 |   -1.81 2950 |  -10.49 2333 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Anna Becker               =  -1.48      376  |   -0.94 2377 |   -0.53 2138 |   -4.99 1936 |  Drake
2382  Gia Powell                =  -1.48      312  |   -1.20 2576 |   -0.28 1885 |   -5.37 1976 |  Brown
2383  Megan Campbell            =  -1.48      194  |   +1.32  636 |   -2.79 3149 |  -16.94 2675 |  Wright St.
2384  Lexi Blue                 =  -1.48      304  |   -0.64 2141 |   -0.84 2410 |   +1.05 1406 |  Northwestern
2385  Tianna Knighton           =  -1.48      134  |   -0.00 1550 |   -1.48 2833 |  -24.78 2979 |  Northern Ariz.
2386  Emma Kirby                =  -1.48      300  |   -2.00 2984 |   +0.52 1107 |   -6.89 2084 |  Sacred Heart
2387  Tali Fa'i                 =  -1.49      132  |   -1.37 2673 |   -0.12 1729 |   -2.78 1737 |  Sacramento St.
2388  Karson Martin             =  -1.49      417  |   -0.30 1846 |   -1.19 2675 |   -4.30 1877 |  Tennessee Tech
2389  Audrey Bhesania           =  -1.49      186  |   -1.19 2571 |   -0.30 1907 |  -14.82 2584 |  Saint Mary's (CA)
2390  Mildred Dibua             =  -1.49      310  |   -1.16 2544 |   -0.33 1938 |   -2.50 1713 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Anna Bassett              =  -1.49      225  |   -1.31 2644 |   -0.18 1794 |   -6.30 2040 |  UC Davis
2392  Olivia Young              =  -1.49      407  |   -1.38 2679 |   -0.11 1722 |   -4.05 1849 |  Brown
2393  Aubrey Cook               =  -1.49      113  |   -1.69 2846 |   +0.20 1410 |  -19.36 2790 |  Utah Tech
2394  Averie Harding            =  -1.50      173  |   -0.17 1713 |   -1.33 2764 |   -2.85 1745 |  New Hampshire
2395  Maddie Moody              =  -1.50      229  |   +0.13 1434 |   -1.62 2886 |   -3.15 1770 |  Marshall
2396  Maci Rhoades              =  -1.50      172  |   -0.83 2295 |   -0.67 2250 |  -15.32 2612 |  Valparaiso
2397  Isis Johnson-Musah        =  -1.50      220  |   -1.16 2543 |   -0.34 1944 |   -5.68 1998 |  Charlotte
2398  Macy Wike                 =  -1.50      131  |   +0.25 1336 |   -1.75 2929 |   -4.93 1932 |  USC Upstate
2399  Zia-Daye Anderson         =  -1.51      339  |   +0.42 1198 |   -1.93 2993 |   -1.18 1601 |  Boise St.
2400  Shaine Parker             =  -1.51      216  |   -1.94 2953 |   +0.43 1176 |  -20.48 2834 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ally Pape                 =  -1.51      166  |   -1.43 2706 |   -0.08 1691 |  -10.84 2354 |  Cornell
2402  Maddie Rice               =  -1.51      272  |   -0.20 1739 |   -1.31 2754 |   -0.60 1552 |  UMass Lowell
2403  Isa Grant                 =  -1.51      143  |   +0.40 1213 |   -1.91 2986 |  -14.81 2583 |  Navy
2404  Allison Schwertner        =  -1.51      274  |   -0.78 2252 |   -0.73 2312 |   -7.99 2173 |  Boston U.
2405  Courtney Smith            =  -1.51      210  |   -0.41 1945 |   -1.11 2622 |  -18.74 2758 |  Morehead St.
2406  Lucy Hood                 =  -1.52      152  |   -0.40 1940 |   -1.11 2629 |   -3.11 1765 |  ETSU
2407  Comari Mitchell           =  -1.52      175  |   -2.11 3021 |   +0.59 1042 |   -2.66 1728 |  Hofstra
2408  Molly Driscoll            =  -1.52      293  |   -0.74 2219 |   -0.78 2361 |  -11.12 2383 |  American
2409  Mecca Alexander           =  -1.52      124  |   -0.90 2345 |   -0.62 2215 |  -22.51 2914 |  Cal Poly
2410  MD Ntambue                =  -1.52      383  |   -1.67 2832 |   +0.14 1476 |  -10.35 2326 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Milly Sharp               =  -1.52      158  |   -0.73 2215 |   -0.79 2368 |   -2.27 1696 |  Boise St.
2412  Shiloh Kalenga            =  -1.52      258  |   -0.09 1633 |   -1.43 2808 |  -13.92 2525 |  Kansas City
2413  Amina Traore              =  -1.53      319  |   -0.93 2364 |   -0.60 2193 |   -2.68 1730 |  Marquette
2414  Mathis Dritz              =  -1.53      104  |   -0.90 2341 |   -0.63 2226 |   -9.99 2293 |  Columbia
2415  Taylor Barner             =  -1.53      227  |   -0.67 2164 |   -0.86 2436 |   -8.65 2213 |  Providence
2416  Anna Hamilton             =  -1.53      285  |   -1.01 2435 |   -0.52 2126 |  -22.71 2921 |  Northern Ky.
2417  Madison Ayers             =  -1.54      279  |   -0.48 2004 |   -1.05 2591 |  -16.60 2662 |  Southeast Mo. St.
2418  Eszter Turi               =  -1.54      134  |   -0.64 2143 |   -0.90 2469 |  -26.48 3024 |  Saint Peter's
2419  Monet Witherspoon         =  -1.54      100  |   -1.10 2500 |   -0.45 2055 |  -11.27 2391 |  Brown
2420  Sophie Buzzard            =  -1.54      298  |   -0.37 1914 |   -1.17 2666 |   -1.19 1602 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Emma Heaney               =  -1.55      135  |   -1.54 2756 |   -0.01 1613 |  -12.48 2459 |  Lafayette
2422  Mya Cotto                 =  -1.55      312  |   -1.54 2755 |   -0.01 1615 |  -16.57 2658 |  Little Rock
2423  Amber Furch               =  -1.55      186  |   -0.70 2191 |   -0.85 2426 |  -18.40 2739 |  Long Beach St.
2424  Kamryn Grant              =  -1.55      230  |   -1.21 2582 |   -0.34 1943 |  -15.05 2593 |  Florida A&M
2425  Riley Milausnic           =  -1.56      116  |   -1.66 2825 |   +0.10 1513 |  -18.39 2738 |  UNC Asheville
2426  Sarah Baker               =  -1.56      223  |   -1.17 2557 |   -0.38 1988 |   -7.59 2141 |  Youngstown St.
2427  Zhen Verburgt             =  -1.56      282  |   -1.08 2493 |   -0.47 2081 |  -10.03 2297 |  Ball St.
2428  Keileen Thompson-Edwards  =  -1.56      117  |   -1.43 2713 |   -0.13 1740 |  -34.09 3131 |  N.C. Central
2429  Sophi Hutchison           =  -1.56      142  |   -1.66 2831 |   +0.10 1515 |  -10.28 2319 |  La Salle
2430  Kaylin Jackson            =  -1.56      204  |   -1.70 2854 |   +0.14 1481 |   -1.03 1585 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Abby Duchscherer          =  -1.56      120  |   -0.46 1979 |   -1.11 2624 |  -19.11 2776 |  North Dakota
2432  Cherish Haywood           =  -1.57      272  |   -1.41 2699 |   -0.16 1772 |  -10.20 2312 |  Radford
2433  Kasey Bretones            =  -1.57      328  |   -0.24 1781 |   -1.34 2765 |   -7.42 2127 |  Marist
2434  Lena Walz                 =  -1.57      321  |   -1.43 2709 |   -0.15 1758 |   -8.52 2200 |  Mercyhurst
2435  Tea Cleante               =  -1.58      192  |   -1.95 2958 |   +0.37 1236 |   +5.04 1079 |  Kansas St.
2436  Rachel Griffin            =  -1.58      177  |   -1.95 2959 |   +0.37 1234 |  -17.05 2683 |  Alabama St.
2437  Mydrea Moore              =  -1.58      287  |   -1.39 2689 |   -0.19 1805 |  -14.58 2571 |  CSU Bakersfield
2438  Teriyah McFadden          =  -1.59      316  |   -1.99 2975 |   +0.40 1207 |  -14.45 2559 |  LIU
2439  Mia Nicastro              =  -1.59      331  |   -0.36 1904 |   -1.23 2706 |   -9.00 2231 |  Western Ill.
2440  Ava Black                 =  -1.59      338  |   -0.93 2365 |   -0.66 2249 |  -15.29 2609 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Makayla Minshall          =  -1.60      210  |   -0.54 2065 |   -1.05 2589 |  -15.06 2595 |  Queens (NC)
2442  Evelini Smith             =  -1.60      176  |   +0.58 1091 |   -2.18 3057 |   -4.10 1855 |  Oregon St.
2443  Raimi McCrary             =  -1.60      119  |   -0.35 1891 |   -1.25 2720 |   -0.02 1506 |  Abilene Christian
2444  Kimora Berry              =  -1.60      173  |   -0.91 2351 |   -0.69 2270 |  -17.77 2712 |  Niagara
2445  Stephanie Utomi           =  -1.60      326  |   -1.48 2737 |   -0.12 1732 |   -7.06 2097 |  Detroit Mercy
2446  Avril Smith               =  -1.61      304  |   +0.03 1517 |   -1.64 2888 |  -12.26 2446 |  Omaha
2447  Emily Monson              =  -1.61      309  |   -0.23 1772 |   -1.38 2783 |   -8.03 2177 |  Jacksonville St.
2448  Marckalia Celestine       =  -1.61      181  |   -1.66 2827 |   +0.05 1562 |   -3.75 1820 |  North Ala.
2449  Alahnna Simpson           =  -1.61      259  |   -0.88 2333 |   -0.73 2306 |  -18.57 2748 |  Eastern Ill.
2450  Hailee Brennen            =  -1.61      100  |   -0.69 2178 |   -0.93 2497 |  -12.64 2466 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Audrey Chen               =  -1.61      211  |   -0.53 2047 |   -1.08 2612 |  -10.54 2337 |  Cornell
2452  Elle Snyder               =  -1.62      303  |   -1.93 2947 |   +0.31 1292 |   -9.07 2235 |  Quinnipiac
2453  Amanda Ajobiewe           =  -1.62      298  |   -0.89 2337 |   -0.73 2309 |   +0.48 1463 |  Georgetown
2454  Addison Klosterbuer       =  -1.62      174  |   -0.99 2410 |   -0.63 2227 |  -14.89 2588 |  North Dakota
2455  Jasmine Matthews          =  -1.62      250  |   +0.21 1363 |   -1.83 2959 |   -5.60 1989 |  Nicholls
2456  Haya Abdel Aal            =  -1.62      122  |   -1.42 2704 |   -0.20 1810 |  -28.64 3070 |  Bellarmine
2457  Olivia Owens              =  -1.62      314  |   -0.76 2233 |   -0.86 2441 |   -1.69 1647 |  San Diego
2458  Madison Carlton           =  -1.62      227  |   -0.22 1759 |   -1.40 2795 |   -0.18 1518 |  Houston
2459  Chrishawn Coleman         =  -1.62      314  |   -0.44 1971 |   -1.18 2670 |  -12.75 2474 |  Kansas City
2460  Grace Lesko               =  -1.62      110  |   -1.68 2838 |   +0.05 1560 |  -11.85 2426 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Jolie Bonderer            =  -1.63      210  |   -1.78 2897 |   +0.15 1463 |  -20.25 2826 |  Southeast Mo. St.
2462  Carla Baguda              =  -1.64      140  |   -1.19 2569 |   -0.45 2054 |  -16.58 2659 |  Samford
2463  Amiyah Ferguson           =  -1.65      253  |   -1.76 2888 |   +0.12 1503 |   -3.18 1775 |  Bethune-Cookman
2464  Rylie Beers               =  -1.65      133  |   -1.48 2736 |   -0.17 1778 |  -17.37 2695 |  Belmont
2465  Kamryn McLaurin           =  -1.65      241  |   -1.69 2845 |   +0.04 1572 |  -18.90 2766 |  UTRGV
2466  Amerie Flowers            =  -1.66      245  |   -0.46 1981 |   -1.20 2682 |  -10.00 2295 |  Indiana St.
2467  Elana Weisman             =  -1.66      331  |   -1.08 2491 |   -0.57 2173 |   -6.06 2028 |  Bucknell
2468  Ralee Bare                =  -1.66      100  |   -1.70 2855 |   +0.05 1566 |  -21.42 2868 |  Radford
2469  Laryn Scott               =  -1.66      264  |   -0.79 2265 |   -0.86 2438 |   -5.24 1962 |  Nicholls
2470  Halle Dolliver            =  -1.66      361  |   -0.47 1989 |   -1.19 2680 |  -12.21 2444 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Karen Nimo                =  -1.66      331  |   -1.25 2610 |   -0.41 2018 |  -20.38 2829 |  Coppin St.
2472  London Harvey             =  -1.66      212  |   -1.46 2727 |   -0.20 1814 |  -10.07 2300 |  Longwood
2473  Evelyn Freeman            =  -1.67      176  |   -0.42 1952 |   -1.25 2723 |  -10.74 2349 |  Tennessee Tech
2474  Devyn Quigley             =  -1.67      389  |   +0.58 1087 |   -2.25 3080 |  -16.87 2671 |  Penn St.
2475  Taniya Lawson             =  -1.67      240  |   -1.59 2780 |   -0.08 1694 |  -32.44 3113 |  Southern U.
2476  Carley Hamilton           =  -1.67      153  |   -0.30 1850 |   -1.37 2781 |  -18.85 2764 |  McNeese
2477  Brenae Jones-Grant        =  -1.68      230  |   -1.46 2721 |   -0.22 1834 |  -12.03 2438 |  Queens (NC)
2478  Carrington Davis          =  -1.68      118  |   -1.25 2612 |   -0.43 2036 |  -11.73 2420 |  UC Davis
2479  Nal'La Bennett            =  -1.68      324  |   -2.00 2983 |   +0.32 1286 |   -8.95 2225 |  Longwood
2480  Brenna Rucker             =  -1.68      330  |   -1.46 2722 |   -0.22 1841 |  -11.47 2403 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Avary Brewer              =  -1.69      133  |   -1.18 2562 |   -0.51 2114 |  -16.51 2653 |  Samford
2482  Destiny Macharia          =  -1.69      126  |   -0.46 1984 |   -1.23 2709 |   +6.33  965 |  Butler
2483  Mikaylah Manley           =  -1.69      139  |   -0.61 2120 |   -1.08 2611 |  -11.62 2414 |  Louisiana
2484  Danijela Kujovic          =  -1.70      200  |   -0.68 2170 |   -1.02 2560 |  -18.49 2743 |  Long Beach St.
2485  Jordan Meulemans          =  -1.70      330  |   -0.21 1751 |   -1.49 2839 |   -6.53 2061 |  Marquette
2486  Pearson McVay             =  -1.70      114  |   -1.71 2860 |   +0.00 1601 |  -22.20 2895 |  Little Rock
2487  ADENA.WEBSTER             =  -1.71      517  |   -1.16 2547 |   -0.55 2150 |   -9.71 2278 |  South Carolina St.
2488  Bailey Breen              =  -1.71      133  |   -1.31 2638 |   -0.40 2011 |  -21.34 2864 |  Maine
2489  Payton Rechlicz           =  -1.71      379  |   -0.68 2169 |   -1.03 2576 |   -7.93 2170 |  Milwaukee
2490  Mackenzie Mori            =  -1.71      104  |   -1.23 2591 |   -0.49 2096 |  -21.81 2878 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kaylee Ward               =  -1.71      198  |   -0.27 1816 |   -1.44 2811 |  -16.53 2656 |  Oral Roberts
2492  Anna McCarn               =  -1.72      161  |   -1.95 2961 |   +0.24 1367 |  -16.87 2670 |  Lindenwood
2493  Keiryn McGuff             =  -1.72      137  |   -0.80 2273 |   -0.92 2491 |   -4.14 1859 |  San Francisco
2494  Inés Monteagudo           =  -1.72      166  |   +0.10 1450 |   -1.82 2954 |  -12.00 2435 |  Boston U.
2495  Ryann Jennings            =  -1.72      307  |   -0.12 1673 |   -1.60 2878 |   -7.28 2118 |  Lehigh
2496  Katie Criswell            =  -1.72      218  |   -0.98 2405 |   -0.74 2320 |  -12.98 2485 |  Belmont
2497  Elliott Jessup            =  -1.73      185  |   -1.30 2634 |   -0.43 2039 |  -15.25 2606 |  Alabama St.
2498  Kendall Sneed             =  -1.73      301  |   -1.10 2504 |   -0.63 2222 |   -3.77 1821 |  East Carolina
2499  Maria Mejia               =  -1.73      153  |   -0.97 2394 |   -0.76 2338 |  -19.70 2807 |  UC Riverside
2500  Nicole Melious            =  -1.73      405  |   +0.71  993 |   -2.44 3108 |   -0.27 1524 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Juliana Aragon            =  -1.74      344  |   +0.58 1089 |   -2.31 3091 |   -5.24 1961 |  Cal St. Fullerton
2502  Hayden Kaut               =  -1.74      125  |   +0.09 1464 |   -1.82 2956 |  -14.03 2529 |  Montana
2503  Zahra King                =  -1.74      320  |   -1.38 2680 |   -0.36 1964 |   +0.72 1435 |  SMU
2504  Kimora Hughes             =  -1.74      227  |   -2.04 2993 |   +0.30 1312 |  -10.14 2307 |  Troy
2505  Caroline Thiel            =  -1.74      109  |   -1.19 2568 |   -0.55 2155 |  -10.92 2362 |  Charlotte
2506  Kendall Mosley            =  -1.74      109  |   -1.44 2715 |   -0.31 1916 |   -8.59 2205 |  North Texas
2507  Page Greenburg            =  -1.75      175  |   -0.77 2244 |   -0.98 2529 |   -8.11 2187 |  Robert Morris
2508  Niylia Wilkins            =  -1.75      187  |   -0.54 2058 |   -1.21 2694 |  -22.51 2913 |  Norfolk St.
2509  Jasmine Fearne            =  -1.75      199  |   -0.06 1602 |   -1.69 2906 |  -17.87 2720 |  Wright St.
2510  Mylee Stiefel             =  -1.75      166  |   -1.16 2546 |   -0.59 2189 |  -14.93 2590 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Charlotte Adams-Lopez     =  -1.75      356  |   -0.54 2063 |   -1.21 2693 |   -5.26 1963 |  Brown
2512  Dylan Mogel               =  -1.76      108  |   -0.80 2270 |   -0.96 2521 |   -6.24 2037 |  Seattle U
2513  Adlee Blacklock           =  -1.76      380  |   -0.74 2221 |   -1.02 2564 |  -10.15 2308 |  San Jose St.
2514  Eva Love                  =  -1.76      181  |   -1.45 2720 |   -0.31 1922 |   -4.94 1934 |  Air Force
2515  Sophie Alexander          =  -1.76      109  |   -1.71 2862 |   -0.05 1660 |   -9.05 2233 |  Bowling Green
2516  Maddison Krug             =  -1.76      144  |   -1.07 2484 |   -0.69 2267 |  -17.76 2709 |  Lafayette
2517  Gracie Kelsey             =  -1.76      250  |   +0.57 1092 |   -2.33 3096 |   -9.59 2273 |  New Mexico
2518  Tahjae Hawes              =  -1.76      184  |   -0.04 1592 |   -1.72 2914 |   -8.44 2198 |  Bethune-Cookman
2519  Ari Mason                 =  -1.77      194  |   -1.01 2436 |   -0.75 2332 |  -19.98 2820 |  LSU New Orleans
2520  LeAire Nicks              =  -1.77      160  |   -1.55 2763 |   -0.22 1831 |  -22.42 2905 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Maddie Kiper              =  -1.77      113  |   -2.25 3056 |   +0.48 1138 |  -22.42 2906 |  Kent St.
2522  Azalia Hoover             =  -1.77      114  |   -0.57 2083 |   -1.21 2691 |  -29.38 3076 |  Grambling
2523  Ashantay Noble            =  -1.77      218  |   -1.81 2908 |   +0.04 1570 |  -14.54 2566 |  Queens (NC)
2524  Nalah Smith               =  -1.78      206  |   -1.66 2823 |   -0.12 1734 |  -10.05 2298 |  Brown
2525  Taler Thornton            =  -1.78      255  |   -1.66 2824 |   -0.12 1736 |  -16.45 2650 |  Jackson St.
2526  Erika Mace                =  -1.78      392  |   -0.85 2309 |   -0.93 2500 |   -9.99 2294 |  San Jose St.
2527  Zoe Guice                 =  -1.78      240  |   -0.56 2073 |   -1.23 2703 |  -18.43 2740 |  Eastern Mich.
2528  Yasmyn Palmer             =  -1.79      308  |   -0.42 1954 |   -1.37 2780 |  -15.87 2627 |  Ark.-Pine Bluff
2529  Olivia Smith              =  -1.79      376  |   -1.31 2646 |   -0.48 2084 |   -8.97 2227 |  IU Indy
2530  Laura Di Stefano          =  -1.79      161  |   -1.90 2936 |   +0.11 1507 |   +7.62  861 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Shariah Baynes            =  -1.79      269  |   -1.31 2640 |   -0.48 2095 |   -2.04 1676 |  UMBC
2532  Ella Averill              =  -1.79      187  |   -1.26 2618 |   -0.53 2132 |   -5.05 1942 |  Fordham
2533  Teresa Kiewiet            =  -1.79      170  |   -1.64 2813 |   -0.15 1770 |  -15.17 2602 |  Lafayette
2534  Anyra Wilson              =  -1.80      367  |   -1.05 2468 |   -0.75 2327 |   -4.91 1931 |  Nicholls
2535  Samiya Jones              =  -1.80      154  |   -1.03 2448 |   -0.77 2349 |  -15.10 2598 |  Belmont
2536  Kateri Poole              =  -1.80      194  |   -1.10 2507 |   -0.70 2282 |   +3.32 1216 |  Arkansas
2537  Senoj Jones               =  -1.81      314  |   -1.64 2812 |   -0.17 1782 |  -16.11 2635 |  Little Rock
2538  Rebecca Moors             =  -1.81      249  |   -0.65 2148 |   -1.16 2658 |  -11.08 2379 |  Hawaii
2539  Bria Watkins              =  -1.81      299  |   -1.13 2525 |   -0.69 2265 |   -1.47 1626 |  Drexel
2540  Acacia Hayes              =  -1.81      218  |   -1.49 2739 |   -0.33 1933 |  -22.46 2909 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Leila Nunez               =  -1.82      372  |   -1.29 2631 |   -0.52 2128 |  -13.09 2492 |  LIU
2542  Mimi Moon                 =  -1.82      119  |   -0.92 2361 |   -0.90 2468 |  -11.13 2385 |  Cal St. Fullerton
2543  Jayleen Jones             =  -1.82      287  |   -0.46 1982 |   -1.36 2774 |  -20.96 2847 |  Coppin St.
2544  Atreonia Garner           =  -1.82      110  |   -1.62 2797 |   -0.21 1823 |  -22.12 2893 |  Little Rock
2545  Olivia Shaughnessy        =  -1.83      181  |   -2.54 3112 |   +0.71  954 |  -10.30 2321 |  Loyola Maryland
2546  Simran Williams           =  -1.83      162  |   -1.08 2487 |   -0.75 2324 |  -31.64 3106 |  Morgan St.
2547  Joi Johnson               =  -1.83      150  |   -0.96 2393 |   -0.86 2443 |  -19.72 2808 |  Jackson St.
2548  Rayne Durant              =  -1.83      311  |   -0.85 2304 |   -0.99 2533 |   -7.83 2161 |  Howard
2549  Ebba Zalamans             =  -1.84      218  |   -0.39 1933 |   -1.44 2813 |  -15.27 2608 |  West Florida
2550  Sophia Rampulla           =  -1.84      125  |   -0.73 2217 |   -1.11 2621 |  -15.84 2625 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Alyssa Bowen              =  -1.84      143  |   -0.59 2101 |   -1.25 2724 |  -19.56 2799 |  Utah Tech
2552  Mikayla Parks             =  -1.85      292  |   -0.26 1808 |   -1.58 2872 |   +4.95 1088 |  Kansas St.
2553  Tyla Heard                =  -1.85      353  |   -1.13 2526 |   -0.72 2297 |  -11.06 2376 |  Akron
2554  Anya George               =  -1.85      289  |   -1.83 2916 |   -0.02 1620 |  -21.42 2867 |  Coppin St.
2555  Tyler Edwards             =  -1.85      225  |   -0.95 2379 |   -0.90 2477 |  -10.51 2335 |  Loyola Maryland
2556  Deborah Orianegbena       =  -1.85      318  |   -0.04 1580 |   -1.82 2953 |  -16.02 2631 |  South Alabama
2557  Hailey Smith              =  -1.85      281  |   -1.33 2652 |   -0.52 2130 |  -12.75 2476 |  IU Indy
2558  Olivia Grgicevich Lassey  =  -1.85      302  |   -0.62 2131 |   -1.23 2707 |   -9.80 2281 |  Manhattan
2559  Asiah Baxter              =  -1.86      203  |   -1.23 2588 |   -0.63 2232 |   -9.47 2263 |  Ohio
2560  Maggie Hartwig            =  -1.86      122  |   -0.50 2018 |   -1.36 2775 |  -15.08 2596 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Jadyn Fife                =  -1.86      204  |   -0.46 1980 |   -1.41 2798 |   -9.49 2264 |  East Texas A&M
2562  Paris Bass                =  -1.87      140  |   -2.34 3077 |   +0.47 1150 |  -22.23 2898 |  Chicago St.
2563  MORGAN.COCHRAN            =  -1.87      184  |   -2.15 3029 |   +0.28 1320 |  -14.97 2591 |  South Carolina St.
2564  Achol Agok                =  -1.87      322  |   -2.24 3055 |   +0.36 1240 |   -3.34 1787 |  UMass Lowell
2565  Kyaija Stewart            =  -1.87      173  |   -1.24 2602 |   -0.63 2230 |  -18.99 2769 |  Presbyterian
2566  Reneyia Pickering         =  -1.88      250  |   -0.10 1641 |   -1.78 2938 |  -13.58 2509 |  Lafayette
2567  Shaila Forman             =  -1.88      298  |   -0.63 2135 |   -1.25 2716 |   -9.41 2259 |  Lamar University
2568  Millie Perry              =  -1.88      164  |   -0.08 1627 |   -1.80 2943 |   -6.41 2050 |  Rider
2569  Rhianna Battles           =  -1.89      171  |   -1.34 2661 |   -0.55 2145 |  -17.82 2717 |  Jackson St.
2570  Emmanuelle Kaldjob        =  -1.89      185  |   -0.95 2386 |   -0.94 2507 |  -24.44 2966 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jada Bates                =  -1.89      257  |   -0.75 2227 |   -1.14 2650 |  -11.71 2418 |  N.C. A&T
2572  Nia Coleman               =  -1.89      354  |   -0.53 2056 |   -1.36 2772 |  -12.00 2434 |  West Florida
2573  Avery Knapp               =  -1.89      126  |   -0.76 2239 |   -1.13 2643 |  -24.98 2983 |  Cal Poly
2574  Kayden Clark              =  -1.90      250  |   -0.77 2248 |   -1.13 2639 |  -17.36 2694 |  Le Moyne
2575  Hannah Wallace            =  -1.90      177  |   -1.88 2933 |   -0.02 1632 |  -10.29 2320 |  Sam Houston
2576  Janette Aarnio            =  -1.90      427  |   +0.44 1186 |   -2.35 3097 |  -16.19 2642 |  UTRGV
2577  Ashley Childers           =  -1.91      204  |   -0.66 2159 |   -1.25 2721 |  -10.95 2364 |  Cornell
2578  Valerie Norwood           =  -1.91      135  |   -2.00 2982 |   +0.09 1527 |  -14.27 2545 |  New Mexico
2579  Rissi Smith               =  -1.91      116  |   -0.16 1700 |   -1.75 2932 |  -25.55 2999 |  Stonehill
2580  Lea Nadolny               =  -1.91      304  |   -2.26 3059 |   +0.35 1259 |  -14.00 2528 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Amijah Price              =  -1.91      300  |   -0.47 1994 |   -1.44 2812 |   -7.83 2162 |  Louisiana
2582  Paige Lofing              =  -1.92      239  |   -0.06 1605 |   -1.85 2970 |  -12.69 2471 |  Montana
2583  Feryal Defne Atli         =  -1.92      264  |   +0.67 1026 |   -2.59 3130 |  -10.89 2359 |  App State
2584  Yolanda Floyd             =  -1.92      269  |   -0.51 2034 |   -1.41 2801 |  -17.32 2691 |  Presbyterian
2585  Tyana Walker              =  -1.93      340  |   -0.76 2235 |   -1.17 2661 |   +1.50 1364 |  Elon
2586  Liv Blomkvist             =  -1.93      200  |   -1.16 2542 |   -0.78 2354 |  -17.17 2686 |  Wyoming
2587  Breasia Coit              =  -1.93      104  |   -0.65 2144 |   -1.29 2744 |  -22.29 2901 |  Florida A&M
2588  Kayla Stidham             =  -1.94      138  |   -1.13 2527 |   -0.81 2379 |   -6.55 2063 |  Bowling Green
2589  Alma Rashelbach           =  -1.94      141  |   -2.35 3079 |   +0.41 1200 |  -27.57 3048 |  Northern Ky.
2590  Sara Barhoum              =  -1.94      268  |   -0.82 2292 |   -1.11 2631 |  -20.64 2839 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Elise Jaeger              =  -1.95      291  |   -0.47 1992 |   -1.48 2828 |  -15.18 2603 |  UNI
2592  Ne'vaeh Buntley           =  -1.95      247  |   -0.64 2139 |   -1.31 2759 |  -17.21 2687 |  Jackson St.
2593  Lily Deng Lual            =  -1.95      108  |   -1.63 2810 |   -0.32 1926 |  -33.56 3125 |  Niagara
2594  Lexi Salazar              =  -1.95      221  |   -0.27 1815 |   -1.68 2900 |  -11.44 2400 |  American
2595  Kelsey Langston           =  -1.95      248  |   -2.25 3057 |   +0.30 1308 |  -12.03 2437 |  Cornell
2596  Ana Oliveira Dias         =  -1.96      274  |   -0.83 2296 |   -1.12 2637 |  -15.60 2621 |  Georgia St.
2597  Cameron McNamara          =  -1.96      297  |   -1.31 2645 |   -0.65 2238 |   +1.69 1351 |  Bryant
2598  Cece McNair               =  -1.96      182  |   -0.59 2104 |   -1.37 2778 |  -12.70 2472 |  Milwaukee
2599  Ciona Wells               =  -1.96      199  |   -1.74 2875 |   -0.22 1833 |  -15.41 2615 |  North Dakota
2600  Madison Johnson           =  -1.96      250  |   -2.09 3011 |   +0.13 1487 |  -18.54 2746 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Susan Fahnbulleh          =  -1.97      254  |   -1.18 2560 |   -0.79 2369 |  -21.98 2886 |  Southeastern La.
2602  Summer Faleafa            =  -1.98      271  |   -1.68 2841 |   -0.30 1906 |  -12.67 2468 |  ULM
2603  Kiara Williams            =  -1.98      257  |   -1.09 2499 |   -0.89 2465 |   -9.71 2277 |  La Salle
2604  Erin Edmonds              =  -1.98      297  |   -1.29 2628 |   -0.70 2276 |   -0.24 1523 |  New Hampshire
2605  Sidni Middleton           =  -1.98      269  |   -0.92 2357 |   -1.07 2602 |  -16.92 2674 |  UT Martin
2606  Irene Asensio Mañosa      =  -1.99      153  |   -1.09 2495 |   -0.91 2480 |  -12.58 2463 |  Ohio
2607  Adriana Blazquez          =  -2.00      336  |   -0.78 2254 |   -1.22 2699 |   -6.73 2073 |  SIUE
2608  Draya Wacker              =  -2.00      111  |   -0.34 1879 |   -1.66 2892 |  -11.56 2410 |  Weber St.
2609  Matilde Motta             =  -2.00      201  |   -1.65 2817 |   -0.35 1955 |  -15.38 2613 |  McNeese
2610  Hannah Richardson         =  -2.00      154  |   -0.27 1814 |   -1.73 2919 |  -19.20 2780 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Emily VanTimmeren         =  -2.00      196  |   -1.43 2710 |   -0.57 2167 |   -9.51 2267 |  Western Mich.
2612  Lauren Walker             =  -2.00      150  |   -0.97 2395 |   -1.03 2583 |  -17.77 2711 |  UNI
2613  Kate McGinnis             =  -2.01      176  |   -0.21 1747 |   -1.80 2945 |  -14.91 2589 |  Belmont
2614  Ava Stoller               =  -2.01      444  |   -1.40 2694 |   -0.61 2204 |  -17.00 2679 |  Eastern Ill.
2615  Kambili Nelson            =  -2.01      156  |   -1.16 2551 |   -0.85 2420 |  -23.80 2951 |  Mississippi Val.
2616  NyAsia McKelvey           =  -2.01      279  |   -2.14 3028 |   +0.13 1491 |  -16.86 2669 |  Central Conn. St.
2617  Maya Zilbershlag          =  -2.01      158  |   -1.31 2639 |   -0.71 2288 |   -3.19 1776 |  Purdue
2618  Kayla Lorenz              =  -2.02      273  |   -0.88 2329 |   -1.14 2647 |  -11.80 2422 |  San Jose St.
2619  Malohni Warren            =  -2.02      189  |   -0.99 2413 |   -1.03 2577 |  -17.24 2689 |  CSU Bakersfield
2620  Ophelia Powell            =  -2.02      106  |   -0.95 2378 |   -1.07 2606 |  -21.88 2881 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Chloe Donnell             =  -2.02      242  |   -0.99 2416 |   -1.03 2579 |  -22.12 2894 |  Northwestern St.
2622  Dalayja Hurt-Floyd        =  -2.03      186  |   -1.99 2976 |   -0.04 1648 |  -36.52 3144 |  Southern U.
2623  Lilly Amor                =  -2.03      328  |   +0.90  850 |   -2.93 3161 |   -2.43 1705 |  San Diego
2624  Kennedy Horton            =  -2.03      162  |   -0.85 2310 |   -1.17 2665 |  -23.17 2928 |  UT Martin
2625  Ryan Oldaker              =  -2.03      251  |   -1.71 2864 |   -0.32 1927 |   -9.91 2287 |  Marist
2626  Ava Miller                =  -2.03      120  |   -2.60 3120 |   +0.57 1066 |   -8.35 2196 |  South Dakota
2627  Kelyn Johnson             =  -2.04      162  |   -0.94 2371 |   -1.11 2619 |  -23.27 2932 |  Evansville
2628  Arlisha Boston            =  -2.05      125  |   -1.63 2806 |   -0.42 2026 |  -13.64 2512 |  Hampton
2629  Aeris Macon               =  -2.05      215  |   -0.99 2418 |   -1.05 2593 |  -23.35 2934 |  Grambling
2630  Jade Hamilton-Gill        =  -2.05      197  |   -0.93 2366 |   -1.12 2634 |  -26.83 3031 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  McKayla Miller            =  -2.05      361  |   -0.93 2363 |   -1.13 2640 |  -14.28 2546 |  Lipscomb
2632  Charlese McClendon        =  -2.05      225  |   -1.51 2746 |   -0.55 2149 |  -15.97 2629 |  Alabama St.
2633  Kailani Lindsey           =  -2.05      232  |   -0.75 2229 |   -1.30 2753 |   -3.77 1822 |  Eastern Ky.
2634  Cece Bonner               =  -2.06      293  |   -0.22 1761 |   -1.84 2961 |  -13.40 2504 |  Oakland
2635  Voldie Basana             =  -2.06      145  |   -1.77 2893 |   -0.28 1894 |  -15.10 2597 |  Providence
2636  Jayden Terry              =  -2.06      332  |   +0.44 1188 |   -2.49 3114 |  -18.67 2755 |  Wright St.
2637  Ava Lamonica              =  -2.06      412  |   -1.65 2815 |   -0.41 2021 |  -10.96 2370 |  Buffalo
2638  Na'Kayjah Holman          =  -2.06      114  |   -0.78 2249 |   -1.29 2745 |  -21.37 2865 |  UT Martin
2639  Anna Lassan               =  -2.07      147  |   -1.05 2461 |   -1.02 2567 |  -14.25 2543 |  Detroit Mercy
2640  Dasia Hyams               =  -2.07      380  |   -0.75 2226 |   -1.33 2763 |  -16.15 2638 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Kamryn Kitchen            =  -2.07      346  |   -0.30 1848 |   -1.77 2937 |   -6.36 2045 |  Coastal Carolina
2642  Kyara Champagne           =  -2.07      211  |   -0.28 1831 |   -1.79 2942 |  -26.46 3021 |  Chicago St.
2643  Amaya Robinson            =  -2.08      184  |   +0.68 1021 |   -2.76 3145 |   -7.82 2160 |  Duquesne
2644  Saniah Tyler              =  -2.08      225  |   -1.97 2968 |   -0.11 1714 |  -14.41 2552 |  Lindenwood
2645  Laniah Davis              =  -2.08      163  |   -1.25 2611 |   -0.82 2403 |  -14.34 2547 |  NIU
2646  Carla Subirats            =  -2.09      243  |   -2.28 3065 |   +0.19 1415 |   -7.76 2157 |  UMass Lowell
2647  Olivia Johnson            =  -2.10      150  |   -2.40 3088 |   +0.30 1306 |  -18.73 2757 |  UNC Asheville
2648  Meioshe Mason             =  -2.10      215  |   -1.08 2490 |   -1.02 2565 |  -19.39 2793 |  Eastern Ill.
2649  Tylissa Henderson         =  -2.10      268  |   -0.63 2133 |   -1.48 2829 |  -23.00 2926 |  Grambling
2650  Olivia Vick               =  -2.11      176  |   +0.45 1177 |   -2.56 3126 |  -21.34 2863 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Kristina Rakotobe         =  -2.11      210  |   -1.34 2657 |   -0.78 2355 |   -8.57 2203 |  UNC Greensboro
2652  ALEX.CROUSE               =  -2.11      239  |   -1.05 2463 |   -1.07 2603 |  -10.82 2352 |  SFA
2653  Graecyn Parahi            =  -2.12      246  |   -1.39 2687 |   -0.73 2305 |  -17.79 2714 |  UC Riverside
2654  Jana Nogues               =  -2.12      380  |   -1.24 2596 |   -0.88 2451 |  -12.34 2453 |  Valparaiso
2655  Abby Eller                =  -2.12      120  |   -1.76 2883 |   -0.36 1969 |  -21.24 2859 |  Wofford
2656  Kaliya Perry              =  -2.13      292  |   -1.23 2590 |   -0.90 2475 |  -21.05 2851 |  UMES
2657  Anna Rodgers              =  -2.13      263  |   -1.95 2960 |   -0.18 1791 |  -23.57 2943 |  Bellarmine
2658  Danyelle London           =  -2.13      123  |   -1.59 2782 |   -0.54 2140 |   -2.97 1754 |  UIC
2659  Naiya Carney              =  -2.13      224  |   -2.62 3122 |   +0.48 1135 |  -19.05 2772 |  A&M-Corpus Christi
2660  Megan Rullo               =  -2.14      100  |   -1.44 2716 |   -0.70 2280 |  -10.99 2373 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Haylie Adamski            =  -2.14      310  |   -1.33 2654 |   -0.81 2383 |  -14.66 2576 |  Lafayette
2662  Mya Crawford              =  -2.14      315  |   -1.10 2509 |   -1.04 2586 |   -9.45 2262 |  Drake
2663  Morane Dossou             =  -2.15      250  |   -0.26 1802 |   -1.89 2980 |   -7.02 2094 |  UT Arlington
2664  Jawelle Daquin            =  -2.15      161  |   -1.99 2979 |   -0.16 1773 |  -28.63 3069 |  Central Mich.
2665  Ashanti Dias              =  -2.15      229  |   -0.88 2330 |   -1.28 2733 |  -19.23 2782 |  Long Beach St.
2666  Madisyn Moore-Nicholson   =  -2.16      171  |   -1.37 2675 |   -0.79 2365 |  -14.58 2572 |  American
2667  Liz Udeze                 =  -2.16      146  |   -0.08 1623 |   -2.08 3032 |  -16.12 2636 |  Hawaii
2668  Stella Allison            =  -2.16      341  |   -2.22 3046 |   +0.05 1559 |  -18.02 2724 |  Northwestern St.
2669  Hannah Smith              =  -2.17      340  |   -0.11 1658 |   -2.05 3027 |  -11.46 2402 |  Troy
2670  Missy Nuku                =  -2.17      262  |   -2.65 3127 |   +0.48 1139 |  -10.42 2332 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Meja Jägerskog            =  -2.17      126  |   -0.28 1826 |   -1.89 2979 |   -8.60 2207 |  Vermont
2672  Maddy Rendall             =  -2.17      128  |   -0.12 1661 |   -2.05 3028 |  -15.58 2620 |  West Florida
2673  Katie Ledden              =  -2.17      100  |   -1.70 2858 |   -0.47 2075 |  -19.45 2796 |  Sacred Heart
2674  Madison Butcher           =  -2.18      137  |   -1.57 2771 |   -0.61 2203 |  -24.21 2961 |  Cal Poly
2675  Makylah Moore             =  -2.18      300  |   -0.31 1860 |   -1.86 2973 |  -20.29 2828 |  UMES
2676  Riley Rismiller           =  -2.18      241  |   -0.49 2009 |   -1.70 2907 |  -19.04 2771 |  Kent St.
2677  Falon Bedke               =  -2.18      123  |   -2.59 3116 |   +0.40 1206 |   -4.96 1935 |  Chattanooga
2678  Riley Talbert             =  -2.18      317  |   -0.53 2049 |   -1.65 2891 |  -14.83 2585 |  Kennesaw St.
2679  Alli Harness              =  -2.19      119  |   -1.74 2878 |   -0.44 2048 |  -14.19 2540 |  Western Mich.
2680  Frode Flos van der Schans =  -2.19      146  |   -2.06 3003 |   -0.13 1743 |  -10.13 2306 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Alia Cordone              =  -2.19      101  |   -1.98 2969 |   -0.21 1828 |  -10.20 2311 |  New Hampshire
2682  Finley Kennedy            =  -2.19      321  |   -1.21 2579 |   -0.99 2534 |  -13.88 2522 |  West Florida
2683  Nicole Willardson         =  -2.19      236  |   -1.00 2428 |   -1.19 2677 |   -7.35 2122 |  Weber St.
2684  Ana Conde                 =  -2.19      181  |   -1.23 2589 |   -0.97 2524 |  -20.48 2835 |  Denver
2685  Riley Stoker              =  -2.20      133  |   -0.22 1757 |   -1.98 3011 |  -13.82 2519 |  App State
2686  Genesis Harris            =  -2.21      231  |   -2.28 3064 |   +0.08 1541 |  -20.60 2838 |  Tennessee St.
2687  Kyra Webb                 =  -2.21      166  |   -2.04 2992 |   -0.17 1786 |  -12.92 2484 |  Hawaii
2688  Noa Lopez Tallon          =  -2.21      261  |   -1.37 2674 |   -0.84 2412 |   -8.80 2219 |  UAlbany
2689  Jayda Maves               =  -2.22      262  |   -1.74 2877 |   -0.47 2082 |  -14.66 2578 |  North Dakota
2690  Ryan Davis                =  -2.22      181  |   -1.03 2452 |   -1.19 2676 |  -17.48 2699 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Peyton Wohlford           =  -2.23      169  |   -1.29 2633 |   -0.93 2505 |  -19.21 2781 |  Wyoming
2692  Dakota Alston             =  -2.23      135  |   -1.82 2910 |   -0.41 2019 |  -31.05 3098 |  Morgan St.
2693  Emmanuelle Broude         =  -2.23      166  |   -1.48 2731 |   -0.75 2331 |  -17.22 2688 |  Wofford
2694  Kyra Taylor               =  -2.23      151  |   -1.68 2840 |   -0.55 2151 |  -14.77 2582 |  Winthrop
2695  Brooke Paquette           =  -2.23      337  |   -1.42 2703 |   -0.81 2380 |  -22.48 2910 |  Stonehill
2696  Erin Maguire              =  -2.24      243  |   -0.29 1837 |   -1.95 3002 |  -19.47 2797 |  UTRGV
2697  Azjah Reeves              =  -2.24      251  |   -1.00 2427 |   -1.24 2713 |  -19.11 2775 |  Presbyterian
2698  Fleur Gamal               =  -2.25      205  |   -1.60 2784 |   -0.65 2241 |  -15.05 2594 |  Colgate
2699  Kyera Thornsbury          =  -2.25      310  |   -0.22 1758 |   -2.03 3023 |   -9.56 2269 |  Jacksonville St.
2700  Jessica Woods             =  -2.25      376  |   -1.07 2485 |   -1.18 2669 |  -17.38 2696 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kimora Fagan              =  -2.25      118  |   -0.57 2089 |   -1.68 2901 |  -18.05 2726 |  Kansas City
2702  Carlotta Cocuzza          =  -2.26      183  |   -1.19 2570 |   -1.06 2601 |  -11.80 2423 |  CSUN
2703  Maliyah Lofton            =  -2.26      261  |   -1.76 2885 |   -0.50 2106 |   -5.02 1937 |  Mercer
2704  Chasity Wilson            =  -2.26      195  |   -1.38 2684 |   -0.88 2453 |  -25.51 2998 |  UMES
2705  Kylie Morris              =  -2.27      176  |   -1.05 2469 |   -1.22 2697 |  -18.24 2733 |  LIU
2706  Kayla Solomon             =  -2.27      325  |   -1.82 2914 |   -0.45 2057 |   -4.84 1928 |  UMass Lowell
2707  Carley Voce               =  -2.28      116  |   -1.40 2696 |   -0.87 2450 |  -25.39 2993 |  Lafayette
2708  Iriona Gravley            =  -2.28      171  |   -1.02 2446 |   -1.25 2725 |  -22.01 2887 |  FDU
2709  Mariah Reed-Jones         =  -2.28      224  |   -1.56 2765 |   -0.72 2302 |  -24.23 2963 |  Mississippi Val.
2710  Angie Smith               =  -2.28      253  |   -2.30 3068 |   +0.01 1592 |  -15.38 2614 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kiera Neal                =  -2.29      160  |   -1.26 2614 |   -1.03 2575 |  -10.50 2334 |  Bethune-Cookman
2712  Shayla Cordis             =  -2.29      156  |   -0.98 2403 |   -1.31 2757 |  -23.62 2944 |  Northern Ariz.
2713  Nyodie Guerard            =  -2.29      363  |   -2.36 3082 |   +0.07 1545 |  -21.53 2871 |  Mount St. Mary's
2714  Natiah Nelson             =  -2.29      233  |   -1.48 2732 |   -0.81 2381 |   -7.94 2171 |  Toledo
2715  Aaliyah Smith             =  -2.29      342  |   -0.01 1554 |   -2.28 3085 |  -17.36 2693 |  Northern Ariz.
2716  Leah Bullard              =  -2.29      210  |   -1.62 2801 |   -0.67 2254 |  -18.99 2768 |  Northern Ariz.
2717  Zoe Mesuch                =  -2.30      433  |   +0.29 1309 |   -2.59 3129 |  -10.81 2350 |  Navy
2718  Paris Locke               =  -2.30      268  |   -1.48 2733 |   -0.82 2397 |  -11.46 2401 |  N.C. A&T
2719  Maya Summerville          =  -2.30      128  |   -1.77 2894 |   -0.52 2129 |  -13.42 2505 |  Northeastern
2720  India McMahon             =  -2.31      127  |   -1.08 2489 |   -1.23 2705 |  -18.64 2752 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Gemma Wichmann            =  -2.31      208  |   -1.69 2844 |   -0.62 2218 |  -14.70 2580 |  Loyola Chicago
2722  Karly Fischer             =  -2.31      244  |   -2.10 3013 |   -0.21 1829 |  -11.55 2408 |  Marist
2723  Laura Vera Ramirez        =  -2.31      321  |   -1.53 2754 |   -0.78 2358 |   -9.68 2276 |  New Haven
2724  Ysabella Von Seipler      =  -2.32      169  |   -1.02 2445 |   -1.29 2747 |  -24.61 2973 |  Cal Poly
2725  Jesslynn Jalomo           =  -2.32      191  |   -1.07 2483 |   -1.25 2722 |  -16.58 2661 |  UTRGV
2726  Dresha Moore              =  -2.32      314  |   -1.44 2717 |   -0.88 2452 |  -16.91 2673 |  CSU Bakersfield
2727  Jayci Allen               =  -2.32      359  |   -0.94 2375 |   -1.38 2785 |   -7.64 2144 |  Indiana St.
2728  Mariah Hardy              =  -2.33      206  |   -1.68 2837 |   -0.65 2239 |  -11.27 2393 |  Bucknell
2729  Chelsea Dike              =  -2.33      112  |   -1.58 2778 |   -0.75 2328 |  -15.48 2616 |  East Carolina
2730  Laia Monclova             =  -2.33      385  |   -1.40 2697 |   -0.93 2499 |  -15.84 2626 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Natalia Williams          =  -2.33      204  |   -0.13 1682 |   -2.20 3065 |  -12.32 2451 |  Indiana St.
2732  Kayla Lindsey             =  -2.33      262  |   -1.76 2887 |   -0.57 2170 |  -13.88 2521 |  ULM
2733  Sumer Lee                 =  -2.34      232  |   -1.43 2711 |   -0.91 2482 |  -18.51 2744 |  Cal Poly
2734  Tanavia Turpin            =  -2.34      303  |   -2.01 2986 |   -0.34 1941 |  -11.77 2421 |  New Haven
2735  Sydney Postell            =  -2.34      162  |   -1.54 2757 |   -0.80 2376 |  -22.44 2908 |  Le Moyne
2736  McKenna Hoyt              =  -2.34      103  |   -1.20 2578 |   -1.14 2649 |  -21.58 2872 |  Longwood
2737  Hannah Fields             =  -2.34      323  |   -1.63 2805 |   -0.72 2294 |  -17.51 2700 |  Houston Christian
2738  Kylani Rookstool          =  -2.35      433  |   -0.08 1621 |   -2.26 3082 |  -16.15 2639 |  Utah St.
2739  Charlotte Abraham         =  -2.35      404  |   -1.43 2712 |   -0.91 2490 |   -7.79 2159 |  Washington St.
2740  Claire Gregwer            =  -2.35      437  |   -0.75 2230 |   -1.59 2877 |   -3.93 1839 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Heidi Smith               =  -2.35      348  |   -1.72 2868 |   -0.63 2228 |  -16.40 2649 |  Morehead St.
2742  Nevaeh Dickman            =  -2.35      468  |   -1.25 2606 |   -1.10 2616 |  -17.25 2690 |  Eastern Ill.
2743  Savannah Davis            =  -2.35      378  |   -0.10 1636 |   -2.26 3081 |   -6.40 2049 |  Tennessee Tech
2744  Wesleigh Fergsuon         =  -2.35      172  |   -0.51 2029 |   -1.85 2966 |  -22.51 2915 |  Mount St. Mary's
2745  Peyton Olufson            =  -2.36      116  |   -0.77 2246 |   -1.58 2874 |  -10.34 2324 |  Saint Louis
2746  Avari Berry               =  -2.36      427  |   -0.64 2138 |   -1.72 2916 |  -10.83 2353 |  McNeese
2747  Molly Joyce               =  -2.37      348  |   -1.37 2676 |   -0.99 2539 |   -1.46 1623 |  South Dakota
2748  Maria Kealy               =  -2.37      249  |   -0.26 1798 |   -2.12 3039 |  -11.92 2428 |  Quinnipiac
2749  Jessica Wangolo           =  -2.38      161  |   -1.14 2534 |   -1.24 2711 |  -22.07 2892 |  Le Moyne
2750  Konstantina Mantziori     =  -2.38      248  |   -1.10 2503 |   -1.28 2739 |  -14.13 2537 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Dylan Tse                 =  -2.39      119  |   -2.13 3026 |   -0.26 1863 |  -23.25 2931 |  UC Riverside
2752  Laura Frances Willis      =  -2.39      235  |   -1.70 2851 |   -0.69 2271 |  -18.17 2729 |  A&M-Corpus Christi
2753  Claudia Marina Gonzalez   =  -2.39      241  |   -1.24 2604 |   -1.15 2652 |  -22.80 2923 |  Merrimack
2754  Summer Henderson          =  -2.40      104  |   -1.90 2939 |   -0.50 2105 |  -21.69 2874 |  Winthrop
2755  Jaida Cameron             =  -2.40      186  |   -1.11 2512 |   -1.29 2746 |  -23.40 2937 |  UMES
2756  Jameela James             =  -2.40      147  |   -1.28 2624 |   -1.12 2635 |  -11.68 2416 |  Saint Louis
2757  Kailee Beaudion-Foliaki   =  -2.40      201  |   -0.30 1845 |   -2.11 3036 |   -8.09 2185 |  Northeastern
2758  Dekyra Mitchell           =  -2.40      160  |   -1.13 2530 |   -1.28 2734 |  -34.03 3130 |  Alcorn
2759  Myla Benton               =  -2.41      175  |   -1.18 2559 |   -1.23 2708 |  -10.22 2314 |  Temple
2760  Laia Izquierdo Altimira   =  -2.41      225  |   -1.86 2930 |   -0.54 2143 |  -10.92 2361 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Alexa Hocevar             =  -2.42      371  |   -1.23 2594 |   -1.18 2672 |   -4.48 1900 |  Cleveland St.
2762  Cadence Dykstra           =  -2.42      277  |   -2.35 3080 |   -0.07 1680 |  -14.55 2569 |  Lindenwood
2763  Chazlyn Dettor            =  -2.42      240  |   -0.80 2271 |   -1.62 2885 |  -18.73 2756 |  UTRGV
2764  Sara Menendez             =  -2.42      117  |   -0.87 2323 |   -1.55 2862 |  -25.14 2987 |  Gardner-Webb
2765  Jailyn Williams           =  -2.43      322  |   -1.84 2921 |   -0.58 2180 |   -3.75 1819 |  Ga. Southern
2766  Meegan Fahy               =  -2.43      337  |   -0.98 2404 |   -1.45 2816 |   -4.52 1903 |  Purdue Fort Wayne
2767  Dianna Blake              =  -2.43      223  |   -1.83 2918 |   -0.60 2191 |  -28.56 3063 |  N.C. Central
2768  Alexis Davis              =  -2.43      246  |   -1.65 2821 |   -0.78 2352 |  -21.04 2850 |  Norfolk St.
2769  Savannah Stoker           =  -2.43      323  |   +0.62 1060 |   -3.05 3165 |  -14.84 2586 |  Utah Tech
2770  Zoie Lofton               =  -2.43      103  |   -1.57 2772 |   -0.86 2437 |  -31.23 3101 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Amarah Streiff            =  -2.43      257  |   -1.02 2444 |   -1.41 2799 |  -13.15 2494 |  Colgate
2772  Jizelle James             =  -2.43      157  |   -2.43 3097 |   -0.01 1610 |  -19.93 2818 |  Norfolk St.
2773  Julia Hall                =  -2.44      315  |   -1.08 2492 |   -1.36 2773 |  -10.55 2338 |  IU Indy
2774  Ana Zesati                =  -2.44      201  |   -0.99 2417 |   -1.45 2817 |  -14.54 2567 |  Manhattan
2775  Lily Esparza              =  -2.44      128  |   -1.51 2750 |   -0.93 2502 |  -26.25 3017 |  Denver
2776  Aaliyah Gayles            =  -2.44      322  |   -0.56 2075 |   -1.89 2977 |  -19.45 2795 |  Utah St.
2777  Ane Valle                 =  -2.46      332  |   -2.43 3099 |   -0.02 1631 |  -10.12 2304 |  FDU
2778  Mia Jordan                =  -2.46      202  |   -1.99 2977 |   -0.47 2076 |  -10.93 2363 |  Fla. Atlantic
2779  Imani Warren              =  -2.46      286  |   -1.76 2884 |   -0.70 2285 |   -4.13 1857 |  UTEP
2780  Bojana Radnjic            =  -2.46      260  |   -2.20 3041 |   -0.26 1871 |   -6.17 2035 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kylah Silver              =  -2.47      245  |   -2.33 3076 |   -0.14 1751 |   -9.64 2274 |  Providence
2782  Ndeye Sokhna Konteye      =  -2.47      107  |   -1.69 2847 |   -0.77 2351 |  -18.33 2735 |  Bethune-Cookman
2783  MADDIE.PENNEY             =  -2.47      278  |   -1.24 2598 |   -1.24 2710 |  -19.01 2770 |  UT Martin
2784  Sophia Priestley          =  -2.48      155  |   -1.62 2796 |   -0.86 2434 |  -31.82 3109 |  Wagner
2785  Sol Depetris              =  -2.48      199  |   -0.52 2040 |   -1.96 3005 |  -11.09 2380 |  Bowling Green
2786  Arissa Jenkins            =  -2.49       99  |   -1.20 2575 |   -1.29 2740 |  -23.51 2940 |  Kennesaw St.
2787  Avery Simmons             =  -2.49      132  |   -0.89 2336 |   -1.60 2879 |  -17.91 2722 |  Loyola Maryland
2788  Summer Davis              =  -2.49      315  |   -1.76 2886 |   -0.73 2308 |  -23.66 2946 |  Central Mich.
2789  Aaliyah Grant             =  -2.49      256  |   -1.98 2971 |   -0.51 2119 |  -26.14 3013 |  N.C. Central
2790  Olivia Austin             =  -2.50      269  |   -2.58 3114 |   +0.08 1534 |   -9.36 2256 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kamora Morgan             =  -2.50      273  |   -1.02 2442 |   -1.48 2835 |  -21.48 2869 |  Morehead St.
2792  Kensley Feltner           =  -2.50      413  |   -0.60 2110 |   -1.90 2983 |  -18.18 2730 |  Morehead St.
2793  Avery Kelley              =  -2.50      353  |   -0.81 2282 |   -1.69 2904 |  -19.89 2816 |  Evansville
2794  Kaitlyn Adams             =  -2.50      277  |   -1.75 2882 |   -0.75 2333 |  -33.51 3123 |  Texas Southern
2795  Anna Campanelli           =  -2.50      228  |   -1.60 2788 |   -0.90 2476 |  -20.17 2824 |  Kent St.
2796  Jordyn Coleman            =  -2.51      119  |   -1.38 2678 |   -1.13 2644 |  -20.47 2833 |  Delaware
2797  Hana Predojevic           =  -2.51      341  |   +0.01 1544 |   -2.52 3115 |  -18.85 2763 |  Campbell
2798  Kamryn Wilson             =  -2.52      316  |   -0.94 2376 |   -1.58 2870 |   -7.76 2155 |  Lamar University
2799  Hedda Hakanson            =  -2.53      135  |   -1.51 2749 |   -1.02 2559 |  -11.07 2377 |  UMass Lowell
2800  Kalise Hill               =  -2.53      278  |   -0.61 2113 |   -1.93 2994 |  -22.64 2919 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Keanna Coburn             =  -2.53      160  |   -1.47 2729 |   -1.06 2599 |  -26.06 3008 |  Mississippi Val.
2802  Simone Pugh-Greaves       =  -2.53      100  |   -2.35 3078 |   -0.19 1801 |  -24.59 2970 |  New Haven
2803  Kate Donovan              =  -2.54      217  |   -1.55 2762 |   -0.99 2536 |   -4.07 1851 |  NJIT
2804  London Harris             =  -2.54      167  |   -1.48 2735 |   -1.06 2595 |  -17.63 2705 |  North Dakota
2805  Taylor Swanson            =  -2.54      221  |   -2.62 3123 |   +0.08 1542 |  -20.28 2827 |  UC Riverside
2806  Remy Hearn                =  -2.54      195  |   -1.71 2866 |   -0.83 2406 |  -26.72 3029 |  Houston Christian
2807  Tyra Robinson             =  -2.54      173  |   -1.85 2924 |   -0.70 2277 |  -13.02 2487 |  SIUE
2808  CC Quigley                =  -2.55      123  |   -2.15 3030 |   -0.39 2004 |  -21.67 2873 |  Lipscomb
2809  Olivia Poulivaati         =  -2.55      285  |   -0.60 2108 |   -1.95 3004 |  -14.44 2558 |  Nevada
2810  Teniesha Clarke           =  -2.56      219  |   -1.05 2464 |   -1.51 2847 |  -15.30 2610 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Celina Vilcinskas         =  -2.56      220  |   -2.17 3035 |   -0.39 1992 |  -27.41 3044 |  Charleston So.
2812  Kayten Donley             =  -2.57      450  |   -0.36 1897 |   -2.21 3068 |  -14.57 2570 |  Oral Roberts
2813  Venla Ulander             =  -2.57      249  |   -2.04 2995 |   -0.52 2127 |  -10.84 2355 |  North Ala.
2814  Olivia Hilliard           =  -2.57      211  |   -1.20 2577 |   -1.36 2776 |   -7.75 2153 |  East Carolina
2815  Victoria Baker            =  -2.57      379  |   -0.91 2347 |   -1.66 2895 |  -16.21 2644 |  Denver
2816  Sini Luukkonen            =  -2.57      343  |   -0.57 2090 |   -1.99 3013 |  -16.89 2672 |  Kent St.
2817  Kailee Bransford          =  -2.57      169  |   -1.69 2843 |   -0.88 2458 |  -19.30 2788 |  Akron
2818  Kyla Hayes                =  -2.57      269  |   -0.27 1819 |   -2.30 3089 |   -3.11 1764 |  St. Bonaventure
2819  Kellyn Hunter             =  -2.57      185  |   -1.37 2671 |   -1.21 2689 |  -25.33 2991 |  Bellarmine
2820  Lina Fimbo                =  -2.58      318  |   -1.18 2561 |   -1.40 2794 |  -19.61 2801 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Niveya Henley             =  -2.58      202  |   -0.33 1870 |   -2.25 3079 |  -19.61 2802 |  Saint Mary's (CA)
2822  Anise Geiger              =  -2.58      188  |   -0.09 1634 |   -2.49 3112 |  -34.23 3133 |  Delaware St.
2823  Amaris Timmons            =  -2.59      123  |   -1.58 2776 |   -1.01 2554 |  -14.14 2539 |  Purdue Fort Wayne
2824  Nandinkhusel Nyamjav      =  -2.59      352  |   +0.33 1277 |   -2.92 3159 |  -18.65 2753 |  Tennessee St.
2825  Teagan Colvin             =  -2.59      377  |   -1.17 2555 |   -1.42 2807 |  -20.70 2841 |  Portland St.
2826  Kailani Merrell           =  -2.60      147  |   -1.98 2974 |   -0.62 2213 |   -8.72 2216 |  George Mason
2827  Taylor Johnson            =  -2.60      149  |   -1.66 2822 |   -0.95 2511 |  -28.03 3053 |  Central Mich.
2828  Sydney Piekny             =  -2.61      231  |   -0.79 2261 |   -1.81 2951 |  -17.12 2684 |  North Dakota
2829  Payton Dunbar             =  -2.61      229  |   -0.45 1977 |   -2.16 3049 |  -12.26 2447 |  Providence
2830  Peyton Dincher            =  -2.61      133  |   -1.62 2794 |   -1.00 2544 |  -27.56 3047 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Candela Garcia-Escribano  =  -2.62      398  |   -2.62 3121 |   -0.00 1606 |  -17.77 2713 |  Stetson
2832  Marley Jeffers            =  -2.62      236  |   -2.90 3147 |   +0.28 1327 |  -26.71 3028 |  UMES
2833  Janavia Gage              =  -2.62      154  |   -2.11 3017 |   -0.51 2118 |  -12.91 2483 |  Charlotte
2834  Layke Fields              =  -2.63      170  |   -2.92 3148 |   +0.28 1321 |  -13.06 2489 |  Mercyhurst
2835  Evelyn Tounkara           =  -2.64      334  |   -1.15 2537 |   -1.49 2838 |  -16.39 2648 |  Saint Mary's (CA)
2836  Deniya Thornton           =  -2.65      248  |   -2.36 3083 |   -0.29 1900 |  -35.43 3139 |  Southern U.
2837  Ava Sollenne              =  -2.66      185  |   -0.65 2152 |   -2.00 3016 |  -14.07 2530 |  Quinnipiac
2838  Tove Caesar               =  -2.66      313  |   -0.61 2123 |   -2.05 3026 |  -17.80 2715 |  Houston Christian
2839  Delora Pricop             =  -2.66      117  |   -0.69 2186 |   -1.97 3010 |  -34.70 3136 |  Northwestern St.
2840  Tre'Miyah Berry           =  -2.66      174  |   -1.49 2740 |   -1.17 2663 |  -21.48 2870 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Maryan Eniafe             =  -2.66       99  |   -1.71 2861 |   -0.96 2519 |  -22.04 2889 |  Colgate
2842  Safiyah Sugapong          =  -2.67      101  |   -1.95 2957 |   -0.72 2298 |  -27.92 3051 |  Denver
2843  Dru Carlton               =  -2.67      336  |   +0.38 1225 |   -3.05 3166 |  -25.97 3006 |  Morgan St.
2844  Kenedie Haruna            =  -2.67      243  |   -1.08 2486 |   -1.59 2875 |  -19.92 2817 |  Niagara
2845  Lila Posthuma             =  -2.67      249  |   -0.62 2126 |   -2.05 3029 |  -10.10 2303 |  Bradley
2846  Kyori Lloyd               =  -2.67      131  |   -1.92 2943 |   -0.75 2330 |  -25.55 3000 |  UC Riverside
2847  Avery Blue                =  -2.67      145  |   -2.05 2997 |   -0.63 2224 |  -36.74 3148 |  Wagner
2848  Yasmine Djibril           =  -2.68      316  |   -2.14 3027 |   -0.54 2141 |  -11.15 2387 |  Canisius
2849  Nisaa Muhammad            =  -2.68      179  |   -2.22 3045 |   -0.46 2069 |  -10.96 2369 |  UT Arlington
2850  Sidney Smith              =  -2.68      179  |   -0.50 2024 |   -2.18 3058 |  -11.59 2412 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Ana Milanovic             =  -2.68      157  |   -1.57 2774 |   -1.11 2625 |  -10.01 2296 |  LMU (CA)
2852  Mireia Mustaros           =  -2.68      340  |   -1.61 2792 |   -1.07 2604 |  -22.83 2925 |  Evansville
2853  Kara Bartels              =  -2.68      235  |   -2.29 3067 |   -0.39 1999 |  -26.21 3016 |  Central Mich.
2854  Yazmin Edwards            =  -2.69      163  |   -2.41 3090 |   -0.28 1893 |  -12.31 2450 |  UMass Lowell
2855  Kyleigh Brown             =  -2.69      393  |   -0.25 1795 |   -2.43 3106 |  -20.38 2830 |  Portland St.
2856  Anistan Leu               =  -2.70      217  |   -2.19 3039 |   -0.51 2112 |  -18.75 2759 |  Omaha
2857  Savannah Rowland          =  -2.70      171  |   -1.93 2949 |   -0.76 2339 |  -33.33 3120 |  Bellarmine
2858  Isys Dunphy               =  -2.70      139  |   -1.56 2767 |   -1.14 2646 |  -24.81 2980 |  Central Conn. St.
2859  Grace Okih                =  -2.70      177  |   -1.00 2421 |   -1.71 2911 |  -26.46 3022 |  Wright St.
2860  Tyra Taylor               =  -2.71      283  |   -1.27 2619 |   -1.45 2815 |  -18.36 2737 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dylande Innocent          =  -2.71      145  |   -0.79 2259 |   -1.92 2992 |  -25.08 2986 |  Presbyterian
2862  Yasmeen Brightwell        =  -2.72      139  |   -0.99 2414 |   -1.73 2917 |  -26.45 3020 |  Presbyterian
2863  Aaliyah Broadus           =  -2.72      175  |   -1.67 2835 |   -1.05 2592 |  -10.66 2345 |  Wichita St.
2864  London Gamble             =  -2.73      251  |   -1.93 2948 |   -0.80 2374 |  -19.63 2803 |  UC Riverside
2865  Shun'teria Anumele        =  -2.73      144  |   -1.81 2906 |   -0.92 2495 |  -29.32 3074 |  Alabama A&M
2866  Alexa Washington          =  -2.73      283  |   -1.78 2896 |   -0.95 2510 |  -10.24 2317 |  North Florida
2867  Cassidy Gladney           =  -2.74      253  |   -1.15 2541 |   -1.59 2876 |  -19.29 2787 |  Jackson St.
2868  Cristen Carter            =  -2.75      246  |   -1.91 2941 |   -0.84 2413 |  -22.07 2891 |  Penn St.
2869  Arene Iyekekpolor         =  -2.76      153  |   -1.15 2540 |   -1.60 2880 |  -35.57 3140 |  Alcorn
2870  Maya Anderson             =  -2.76      261  |   -1.82 2912 |   -0.94 2509 |  -12.13 2440 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Raven LeXander            =  -2.77      183  |   -2.01 2988 |   -0.76 2334 |  -22.06 2890 |  Stetson
2872  Liana Salamone            =  -2.77      343  |   -1.65 2818 |   -1.12 2632 |  -17.00 2678 |  Central Conn. St.
2873  Leah Middleton            =  -2.77      442  |   -1.04 2457 |   -1.73 2920 |  -10.32 2323 |  NIU
2874  Janiya Murphy             =  -2.78      153  |   -1.62 2799 |   -1.16 2653 |  -33.27 3119 |  Prairie View
2875  Ebony Taylor-Smith        =  -2.78      269  |   -0.58 2096 |   -2.20 3063 |  -19.75 2811 |  Long Beach St.
2876  Sydney Pettis             =  -2.78      121  |   -1.85 2923 |   -0.93 2503 |  -41.74 3175 |  Texas Southern
2877  Krystal Haddock           =  -2.78      227  |   -1.97 2966 |   -0.82 2391 |  -22.32 2902 |  Presbyterian
2878  Naima Diawara             =  -2.78      309  |   -1.17 2558 |   -1.61 2881 |   -9.92 2288 |  Detroit Mercy
2879  Taylor Donaldson          =  -2.80      278  |   -1.41 2698 |   -1.39 2790 |  -18.90 2765 |  Wyoming
2880  Amber Howard              =  -2.81      242  |   -1.26 2616 |   -1.55 2860 |  -22.64 2920 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Madeline Gibbs            =  -2.81      185  |   -1.54 2760 |   -1.26 2728 |   -4.35 1884 |  Eastern Wash.
2882  Tocarra Johnson           =  -2.81      146  |   -1.98 2970 |   -0.83 2408 |  -16.70 2665 |  Winthrop
2883  Anaja Hall                =  -2.81      117  |   -2.07 3006 |   -0.74 2319 |  -47.32 3184 |  Southern U.
2884  Mya Mayberry              =  -2.82      133  |   -1.29 2626 |   -1.53 2854 |  -21.24 2858 |  North Florida
2885  Breayah Jefferson         =  -2.83      163  |   -1.36 2666 |   -1.47 2825 |  -30.03 3085 |  Morehead St.
2886  Jadaya Branch             =  -2.83      366  |   -1.15 2538 |   -1.68 2899 |  -23.84 2954 |  LSU New Orleans
2887  Aaliyah Baldwin           =  -2.83      350  |   -2.06 3002 |   -0.77 2348 |  -18.00 2723 |  Georgia St.
2888  Lillian Merow             =  -2.84      145  |   -0.62 2128 |   -2.22 3070 |  -30.60 3093 |  Southeastern La.
2889  Dariasia Pitts            =  -2.84      231  |   -2.35 3081 |   -0.49 2102 |  -19.96 2819 |  UNC Asheville
2890  Zala Srot                 =  -2.84      239  |   -1.60 2785 |   -1.25 2715 |   -9.16 2242 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Alexis Swillis            =  -2.85      307  |   -1.66 2826 |   -1.19 2678 |  -14.42 2554 |  Nevada
2892  Aloni Oliver              =  -2.86      159  |   -0.62 2129 |   -2.24 3075 |  -24.62 2974 |  CSU Bakersfield
2893  Jahzara Leamon            =  -2.86      146  |   -1.82 2913 |   -1.04 2584 |  -36.27 3141 |  Morgan St.
2894  Anja Bukvic               =  -2.88      154  |   -1.05 2470 |   -1.83 2957 |  -12.48 2458 |  Northeastern
2895  Corynne Hauser            =  -2.88      156  |   -1.04 2458 |   -1.84 2964 |  -18.63 2751 |  Kent St.
2896  Haley Poser               =  -2.88      285  |   -1.08 2488 |   -1.80 2947 |  -16.24 2645 |  Lafayette
2897  Ella Wedin                =  -2.89      190  |   -1.38 2682 |   -1.51 2846 |  -22.27 2900 |  Saint Mary's (CA)
2898  Lily Ba                   =  -2.89      108  |   -1.74 2873 |   -1.16 2655 |  -21.31 2861 |  Wichita St.
2899  Bella Edwards             =  -2.90      103  |   -1.34 2660 |   -1.55 2863 |  -23.56 2941 |  Kansas City
2900  Jolie Mantz               =  -2.90      232  |   -2.50 3107 |   -0.40 2012 |  -20.52 2836 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aretha Linger             =  -2.90      275  |   -1.36 2669 |   -1.54 2858 |  -20.81 2843 |  Presbyterian
2902  Hailey Buckman            =  -2.90      376  |   -0.80 2276 |   -2.10 3035 |  -20.55 2837 |  Southeast Mo. St.
2903  Lily Espelet              =  -2.91      290  |   -0.95 2383 |   -1.95 3003 |  -19.16 2779 |  UT Martin
2904  Ebere Egbirika            =  -2.91      191  |   -1.69 2842 |   -1.22 2700 |  -25.69 3002 |  Saint Peter's
2905  Grace Lanier              =  -2.91      425  |   -1.00 2423 |   -1.91 2987 |  -16.75 2666 |  Georgia St.
2906  Da'Naya Ross              =  -2.93      389  |   -0.07 1615 |   -2.85 3154 |  -24.34 2965 |  Grambling
2907  Londyn Walker             =  -2.93      276  |   -2.49 3106 |   -0.44 2047 |  -17.15 2685 |  Alabama St.
2908  Oliwia Pelka              =  -2.94      302  |   -1.04 2453 |   -1.90 2984 |  -15.75 2623 |  Eastern Mich.
2909  Allia von Schlegell       =  -2.94      379  |   -0.99 2415 |   -1.95 3001 |  -13.21 2498 |  Valparaiso
2910  Raegan Starks             =  -2.94      318  |   -1.39 2686 |   -1.56 2864 |  -18.58 2749 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Dallas Pierce             =  -2.95      106  |   -1.94 2951 |   -1.01 2556 |  -33.42 3121 |  Delaware St.
2912  Sara Basaran              =  -2.95      299  |   -1.39 2688 |   -1.56 2866 |  -25.90 3004 |  Northern Ky.
2913  Kendal Moxey              =  -2.96      311  |   -0.54 2064 |   -2.41 3105 |  -19.75 2810 |  Le Moyne
2914  Gianna Ericksen           =  -2.96      253  |   -1.71 2867 |   -1.25 2719 |  -29.75 3082 |  LSU New Orleans
2915  Morgan Boyd               =  -2.96      166  |   -0.24 1778 |   -2.73 3143 |  -21.96 2884 |  McNeese
2916  Nyah Hardy                =  -2.97      167  |   -1.96 2964 |   -1.01 2551 |  -24.59 2971 |  Eastern Ill.
2917  Jayla Koser               =  -2.97      316  |   -2.16 3033 |   -0.81 2378 |  -24.53 2968 |  Mount St. Mary's
2918  Emilie Sorensen           =  -2.97      383  |   -1.94 2952 |   -1.03 2580 |  -11.17 2389 |  NIU
2919  Ruzgar Christina Boyle    =  -2.98      136  |   -2.12 3023 |   -0.86 2440 |  -18.53 2745 |  Manhattan
2920  Shaniyah McCarthy         =  -2.98      152  |   -0.69 2187 |   -2.29 3086 |  -27.33 3043 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Alecia Doyle              =  -2.98      269  |   -2.19 3038 |   -0.80 2370 |  -12.48 2457 |  NIU
2922  Kaelyn Flowers            =  -2.99      326  |   -1.00 2425 |   -1.98 3012 |  -15.13 2599 |  Kennesaw St.
2923  Braelynn Barnett          =  -3.00      140  |   -1.80 2902 |   -1.20 2687 |  -12.75 2475 |  San Diego
2924  Nikki Stanic              =  -3.00      227  |   -1.16 2552 |   -1.84 2963 |  -17.59 2703 |  Houston Christian
2925  Kayla Martin              =  -3.01      251  |   -2.70 3135 |   -0.30 1912 |  -21.14 2853 |  Gardner-Webb
2926  Kristen Kelly             =  -3.01      382  |   -1.43 2707 |   -1.58 2873 |  -22.20 2896 |  Merrimack
2927  Armanda Sindalawa         =  -3.01      279  |   -2.08 3009 |   -0.93 2504 |   -8.33 2195 |  UTEP
2928  Ashley Buragas            =  -3.01      309  |   -2.01 2990 |   -1.00 2547 |  -18.95 2767 |  Le Moyne
2929  Tyler Jones               =  -3.02      217  |   -1.35 2664 |   -1.67 2896 |  -26.92 3035 |  UT Martin
2930  Dessirae Ulmer            =  -3.02      137  |   -1.54 2759 |   -1.48 2834 |  -29.49 3077 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Giselle Dogan             =  -3.02      142  |   -1.19 2572 |   -1.83 2958 |  -19.36 2791 |  SIUE
2932  Kendall Dykstra           =  -3.03      234  |   -0.81 2278 |   -2.22 3071 |  -19.31 2789 |  Utah Tech
2933  Mercy Lasu                =  -3.03      123  |   -1.92 2945 |   -1.11 2628 |  -38.86 3166 |  Morgan St.
2934  Solene Jackson            =  -3.04      177  |   -1.98 2972 |   -1.06 2597 |  -16.61 2663 |  Jacksonville St.
2935  Kayla Hopson              =  -3.04      298  |   -1.29 2627 |   -1.75 2933 |  -12.84 2478 |  Quinnipiac
2936  Regan Juenemann           =  -3.06      104  |   -1.91 2940 |   -1.16 2654 |  -30.21 3087 |  Omaha
2937  Carlota Rey Martinez      =  -3.06      137  |   -2.05 2999 |   -1.01 2555 |  -17.91 2721 |  Bradley
2938  Selenay Tanik             =  -3.07      355  |   -0.91 2350 |   -2.16 3048 |  -23.22 2930 |  Charleston So.
2939  Taziya Harris             =  -3.07      172  |   -1.10 2505 |   -1.97 3007 |  -28.59 3067 |  Alabama A&M
2940  Noemi Arvai               =  -3.07      297  |   -1.61 2790 |   -1.46 2819 |  -22.43 2907 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Mariah Jones              =  -3.07      183  |   -1.15 2536 |   -1.92 2991 |  -31.76 3108 |  Delaware St.
2942  Erin Henry                =  -3.07      314  |   -2.06 3000 |   -1.02 2557 |  -16.28 2647 |  ULM
2943  Caroline Eaglin           =  -3.07      210  |   -1.97 2967 |   -1.10 2617 |  -28.19 3059 |  Northern Ky.
2944  Indiya Bowen              =  -3.07      369  |   -1.21 2581 |   -1.87 2974 |  -17.51 2701 |  Ark.-Pine Bluff
2945  Olivia Smith              =  -3.09      384  |   -0.87 2319 |   -2.23 3073 |  -19.14 2778 |  UT Martin
2946  Camryn Golston            =  -3.09      321  |   -0.57 2087 |   -2.53 3118 |  -19.40 2794 |  South Alabama
2947  Jamaria Freeman           =  -3.09      323  |   -2.30 3069 |   -0.80 2371 |  -17.73 2708 |  UNC Asheville
2948  Simone Lewis              =  -3.10      161  |   -2.45 3102 |   -0.65 2242 |  -18.75 2760 |  Holy Cross
2949  Kristen Johnson           =  -3.10      214  |   -1.33 2656 |   -1.77 2935 |  -19.75 2809 |  Florida A&M
2950  Molly Masingale           =  -3.11      288  |   -1.79 2900 |   -1.31 2761 |  -14.08 2532 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Bray'ana Miles            =  -3.12      465  |   -1.96 2963 |   -1.16 2657 |  -21.90 2882 |  Coppin St.
2952  Kailey Kalet              =  -3.12      213  |   -1.01 2434 |   -2.11 3037 |  -14.26 2544 |  Loyola Maryland
2953  Sophia Georgiades         =  -3.13      349  |   -1.68 2839 |   -1.45 2814 |  -10.35 2327 |  Boston U.
2954  Keelie Kronberger         =  -3.13      289  |   -0.98 2402 |   -2.15 3046 |  -17.51 2702 |  Oral Roberts
2955  Abby Price                =  -3.13      249  |   -1.69 2849 |   -1.44 2810 |  -19.89 2815 |  Maine
2956  Shania Nichols            =  -3.14      182  |   -1.32 2647 |   -1.82 2955 |  -18.65 2754 |  Kennesaw St.
2957  Elena Bertrand            =  -3.15      206  |   -2.41 3094 |   -0.73 2313 |  -18.35 2736 |  Lipscomb
2958  Lakresha Edwards          =  -3.15      376  |   -2.22 3047 |   -0.94 2508 |   -3.09 1762 |  Fordham
2959  Eryn McKinzie             =  -3.16      288  |   -1.67 2834 |   -1.49 2837 |  -24.21 2962 |  Southeastern La.
2960  Nicora Patrick            =  -3.16      164  |   -1.77 2890 |   -1.39 2787 |  -23.89 2955 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Eli Clark                 =  -3.17      367  |   -1.70 2853 |   -1.47 2827 |  -18.63 2750 |  Le Moyne
2962  Stella Sgro               =  -3.17      151  |   -2.11 3022 |   -1.06 2596 |  -38.35 3161 |  Wagner
2963  Merit Innocent            =  -3.18      348  |   -1.25 2608 |   -1.93 2995 |  -26.88 3032 |  Morgan St.
2964  Amaya Shaw                =  -3.18      253  |   -1.37 2672 |   -1.81 2949 |  -21.29 2860 |  UNC Asheville
2965  Paula Acin                =  -3.18      168  |   -3.05 3158 |   -0.14 1750 |  -11.42 2399 |  FIU
2966  Madison Bush-Lewis        =  -3.18      348  |   -3.48 3176 |   +0.30 1310 |  -10.71 2348 |  Winthrop
2967  Lanae Riley               =  -3.18      330  |   -0.65 2146 |   -2.54 3120 |  -22.23 2897 |  Morehead St.
2968  Sumayah McIntosh          =  -3.19      126  |   -2.52 3111 |   -0.67 2259 |  -30.14 3086 |  Alabama A&M
2969  Daniella Matus            =  -3.19      165  |   -1.16 2549 |   -2.03 3022 |  -17.84 2718 |  Delaware
2970  Yar Manyiel               =  -3.19      179  |   -2.65 3128 |   -0.54 2139 |  -24.16 2959 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Aunyai' Deere             =  -3.20      304  |   -1.23 2595 |   -1.97 3008 |  -23.77 2949 |  Chicago St.
2972  Kati Ollilainen           =  -3.21      324  |   -2.92 3149 |   -0.29 1899 |  -17.38 2698 |  Wyoming
2973  Maya McCorkle             =  -3.21      371  |   -2.38 3085 |   -0.82 2402 |  -26.91 3034 |  Delaware St.
2974  Alexiz Graise             =  -3.21      106  |   -2.41 3092 |   -0.80 2375 |  -38.75 3164 |  Morgan St.
2975  Hillary Offing            =  -3.21      178  |   -1.47 2730 |   -1.74 2923 |  -19.37 2792 |  Valparaiso
2976  Kayla Sullivan            =  -3.22      149  |   -1.47 2728 |   -1.75 2931 |  -23.98 2956 |  Kennesaw St.
2977  Aliza Murray              =  -3.22      156  |   -2.41 3091 |   -0.81 2386 |  -30.31 3090 |  UMES
2978  Mireia Jurado             =  -3.22      218  |   -1.30 2635 |   -1.92 2990 |  -16.25 2646 |  Loyola Chicago
2979  Ella Pelletier            =  -3.23      347  |   -1.28 2622 |   -1.95 2999 |  -24.00 2957 |  Stonehill
2980  Asia Keels                =  -3.24      288  |   -1.60 2787 |   -1.64 2890 |  -23.48 2938 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Natalie Barnes            =  -3.25      246  |   -1.63 2808 |   -1.61 2882 |  -16.77 2667 |  Samford
2982  JADORE.HAYES.HAYES        =  -3.26      319  |   -1.06 2477 |   -2.20 3064 |  -14.73 2581 |  South Carolina St.
2983  Reese Roggenburk          =  -3.27      250  |   -2.40 3089 |   -0.87 2444 |  -26.25 3018 |  Stonehill
2984  Kate Allard               =  -3.27      375  |   -0.50 2017 |   -2.78 3146 |   -9.91 2286 |  Boston U.
2985  Kenadi Banks              =  -3.28      138  |   -1.39 2691 |   -1.89 2978 |  -42.54 3176 |  N.C. Central
2986  Olivia Alvarez            =  -3.28      421  |   -2.00 2981 |   -1.28 2738 |  -13.80 2517 |  Maine
2987  Aliyah Collins            =  -3.30      361  |   -1.00 2422 |   -2.31 3090 |  -21.84 2880 |  Southeastern La.
2988  Neta Mayshar              =  -3.31      121  |   -1.84 2919 |   -1.47 2823 |  -16.54 2657 |  Vermont
2989  Sophie Chard Peloquin     =  -3.31      121  |   -0.76 2237 |   -2.55 3125 |  -32.02 3111 |  UT Martin
2990  Laila Hankerson           =  -3.32      241  |   -2.12 3024 |   -1.20 2683 |  -16.47 2651 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Iva Medugorac             =  -3.32      368  |   -1.85 2925 |   -1.47 2826 |  -24.02 2958 |  Charleston So.
2992  Jailynn Clayton           =  -3.33      288  |   -2.62 3124 |   -0.72 2295 |  -23.82 2952 |  UMES
2993  Molly Corcoran            =  -3.34      114  |   -0.85 2302 |   -2.49 3113 |  -25.28 2989 |  Colgate
2994  Julieta Ceja              =  -3.35      411  |   -3.55 3178 |   +0.20 1407 |  -17.80 2716 |  South Alabama
2995  Lihi Azouri               =  -3.36      194  |   -1.03 2450 |   -2.33 3095 |  -21.97 2885 |  Saint Mary's (CA)
2996  Zaria Hurston             =  -3.36      246  |   -2.22 3048 |   -1.14 2651 |  -38.97 3167 |  Southern U.
2997  Mimi Lazarevic            =  -3.36      121  |   -0.66 2156 |   -2.71 3142 |  -30.48 3092 |  UT Martin
2998  Clara Glad                =  -3.37      441  |   -1.99 2978 |   -1.38 2786 |  -19.25 2784 |  Eastern Ill.
2999  Laynee Torres-Kahapea     =  -3.37      345  |   -1.35 2662 |   -2.03 3020 |  -21.80 2877 |  Portland St.
3000  Karmen McDuffie           =  -3.38      105  |   -1.70 2857 |   -1.67 2897 |  -40.84 3173 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Lenora Nkangwen           =  -3.39      196  |   -2.63 3125 |   -0.76 2336 |  -30.62 3094 |  Mount St. Mary's
3002  Persais Williams          =  -3.39      208  |   -2.04 2994 |   -1.35 2769 |  -22.37 2903 |  Florida A&M
3003  Kendal Robinson           =  -3.39      200  |   -1.49 2738 |   -1.91 2985 |  -10.34 2325 |  Wichita St.
3004  Praise Matthews           =  -3.41      147  |   -2.39 3086 |   -1.02 2561 |  -28.56 3064 |  Le Moyne
3005  Natalie Huff              =  -3.42      315  |   -1.26 2617 |   -2.16 3050 |  -23.21 2929 |  Southeastern La.
3006  Kennedy Coles             =  -3.42      188  |   -1.85 2927 |   -1.57 2869 |  -28.40 3060 |  Niagara
3007  Corniya Clay              =  -3.43      253  |   -1.72 2870 |   -1.71 2910 |  -14.84 2587 |  Canisius
3008  Joy Osigwe                =  -3.44      136  |   -1.24 2603 |   -2.19 3060 |  -21.20 2856 |  Fordham
3009  Kaylynn Janes             =  -3.44      173  |   -3.00 3156 |   -0.44 2046 |  -22.80 2924 |  UNI
3010  Phoena Dadson             =  -3.45      124  |   -1.99 2980 |   -1.45 2818 |  -35.08 3137 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Katie Leonard             =  -3.45      259  |   -1.61 2791 |   -1.84 2960 |  -14.54 2568 |  Cornell
3012  Ahmani Klabunde           =  -3.45      241  |   -0.85 2307 |   -2.60 3131 |  -16.48 2652 |  Queens (NC)
3013  Samari Taylor             =  -3.46      346  |   -1.65 2820 |   -1.80 2948 |  -25.44 2995 |  Coppin St.
3014  Bailey Burns              =  -3.46      190  |   -2.44 3101 |   -1.02 2570 |  -43.74 3180 |  Texas Southern
3015  Emma Dasovich             =  -3.46      268  |   -1.66 2829 |   -1.80 2946 |  -24.29 2964 |  Northern Ariz.
3016  Nyaluak Dak               =  -3.48      194  |   -1.23 2593 |   -2.25 3078 |  -22.61 2917 |  Omaha
3017  Jasmine Felton            =  -3.49      423  |   -1.14 2532 |   -2.35 3098 |  -18.10 2727 |  Campbell
3018  Izabella Asp              =  -3.50      165  |   -0.91 2353 |   -2.58 3128 |  -14.47 2560 |  UMass Lowell
3019  Chloe Sisco               =  -3.50      214  |   -2.44 3100 |   -1.06 2600 |  -27.58 3049 |  Chicago St.
3020  Julia Webster             =  -3.51      269  |   -2.26 3061 |   -1.25 2718 |  -27.10 3038 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Nahia Esnaola             =  -3.52      193  |   -1.63 2803 |   -1.89 2981 |  -36.54 3145 |  Wagner
3022  Nina Višnjevac            =  -3.52      212  |   -0.37 1916 |   -3.15 3169 |  -19.26 2785 |  American
3023  Ava Smith                 =  -3.53      302  |   -1.74 2874 |   -1.79 2940 |  -17.60 2704 |  Utah Tech
3024  Annika Corcoran           =  -3.53      193  |   -2.75 3139 |   -0.78 2357 |  -13.75 2516 |  Cleveland St.
3025  Megan Sias                =  -3.54      270  |   -1.30 2636 |   -2.24 3076 |  -29.69 3080 |  Stonehill
3026  Zoe Newland               =  -3.54      320  |   -1.87 2932 |   -1.67 2898 |  -22.26 2899 |  Southeast Mo. St.
3027  Vanessa Wimberly          =  -3.55      260  |   -1.81 2907 |   -1.74 2924 |  -24.60 2972 |  Alabama A&M
3028  Ella Meabon               =  -3.55      307  |   -2.38 3084 |   -1.17 2664 |  -14.48 2562 |  Colgate
3029  Maren McKenna             =  -3.55      119  |   -2.17 3034 |   -1.38 2782 |  -21.82 2879 |  Utah Valley
3030  Jade Brown                =  -3.56      245  |   -3.26 3170 |   -0.30 1908 |  -19.67 2805 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Rylan Buschell            =  -3.56      257  |   -2.96 3153 |   -0.60 2200 |  -28.56 3065 |  Central Mich.
3032  Lena Most                 =  -3.57      122  |   -0.68 2171 |   -2.88 3156 |  -31.13 3099 |  Cal Poly
3033  Amy Pateman               =  -3.58      124  |   -1.73 2872 |   -1.86 2972 |  -30.88 3096 |  UC Riverside
3034  Alana Shields             =  -3.58      179  |   -1.36 2670 |   -2.22 3072 |  -37.56 3156 |  Prairie View
3035  Cadence Johnson           =  -3.60      159  |   -2.41 3093 |   -1.19 2679 |  -21.73 2875 |  UAlbany
3036  Payton Miller             =  -3.61      357  |   -2.11 3015 |   -1.51 2845 |  -19.13 2777 |  Northwestern St.
3037  Marianah Achol            =  -3.61      265  |   -1.90 2935 |   -1.72 2913 |  -37.54 3154 |  Texas Southern
3038  Triniti Ralston           =  -3.62      285  |   -2.32 3072 |   -1.30 2750 |  -26.62 3025 |  Bellarmine
3039  Talia Harris              =  -3.62      312  |   -1.18 2563 |   -2.44 3107 |  -21.08 2852 |  Kent St.
3040  Danaeja Romero- Ah Sam    =  -3.63      286  |   -1.31 2641 |   -2.32 3093 |  -24.57 2969 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Kailyn Berry              =  -3.63      279  |   -1.62 2802 |   -2.01 3017 |  -22.49 2911 |  Long Beach St.
3042  Janae Tyler               =  -3.63      177  |   -1.59 2781 |   -2.05 3025 |  -27.97 3052 |  Kent St.
3043  Jaela Smith               =  -3.64      192  |   -2.22 3050 |   -1.42 2804 |  -37.55 3155 |  Alcorn
3044  Janessa Williams          =  -3.64      343  |   -1.77 2889 |   -1.87 2975 |  -16.95 2676 |  LIU
3045  Katarina Veljovic         =  -3.64      274  |   -1.94 2950 |   -1.71 2909 |  -26.71 3027 |  Niagara
3046  Dezuray McGill            =  -3.66      225  |   -2.26 3060 |   -1.39 2791 |  -16.06 2633 |  North Florida
3047  Michaela Bogans           =  -3.67      328  |   -3.26 3171 |   -0.41 2017 |  -34.25 3135 |  Texas Southern
3048  Mikayla Taborn            =  -3.68      172  |   -2.67 3132 |   -1.01 2553 |  -25.91 3005 |  Campbell
3049  Noelle Hubert             =  -3.69      335  |   -2.21 3043 |   -1.48 2831 |  -26.64 3026 |  Northern Ky.
3050  Breana Delaney            =  -3.69      284  |   -2.17 3036 |   -1.52 2849 |  -26.97 3037 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Faye Williams             =  -3.70      253  |   -2.59 3117 |   -1.10 2615 |  -26.14 3011 |  Southeast Mo. St.
3052  Sidney Skrobot            =  -3.72      147  |   -3.17 3167 |   -0.55 2154 |  -26.19 3015 |  Western Ill.
3053  DeAvion Wilson            =  -3.72      344  |   -1.79 2899 |   -1.93 2997 |  -33.53 3124 |  Texas Southern
3054  Sophia Zufelt             =  -3.73      287  |   -1.55 2764 |   -2.17 3056 |  -18.81 2761 |  Utah Tech
3055  Jaida Helm                =  -3.74      281  |   -1.19 2567 |   -2.55 3124 |  -30.26 3088 |  Delaware St.
3056  Payton Futch              =  -3.75      188  |   -2.27 3062 |   -1.48 2830 |  -23.57 2942 |  Little Rock
3057  Demya Porter              =  -3.76      219  |   -2.26 3058 |   -1.50 2844 |  -37.61 3157 |  Southern U.
3058  Briana Young              =  -3.77      198  |   -2.22 3053 |   -1.54 2857 |  -19.07 2773 |  Buffalo
3059  Asia Wilson               =  -3.77      325  |   -1.24 2597 |   -2.53 3119 |  -14.47 2561 |  Buffalo
3060  Gaia Castelli             =  -3.77      261  |   -1.62 2800 |   -2.15 3047 |  -27.47 3046 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Princess Anderson         =  -3.78      346  |   -2.16 3032 |   -1.62 2884 |  -27.47 3045 |  Grambling
3062  Sophia Ross               =  -3.79      146  |   -2.58 3115 |   -1.21 2690 |  -27.84 3050 |  UNC Asheville
3063  Amira Ofunniyin           =  -3.80      189  |   -2.59 3118 |   -1.20 2686 |  -25.17 2988 |  Gardner-Webb
3064  TRINITY.BUTLER            =  -3.80      272  |   -2.22 3049 |   -1.58 2871 |  -16.04 2632 |  South Carolina St.
3065  Mackenzie Joseph          =  -3.80      169  |   -2.09 3010 |   -1.72 2915 |  -34.23 3134 |  LSU New Orleans
3066  Sana'a Garrett            =  -3.83      305  |   -1.70 2856 |   -2.13 3041 |  -24.65 2976 |  Norfolk St.
3067  Laura Ring                =  -3.84      258  |   -1.70 2850 |   -2.14 3044 |  -13.84 2520 |  Manhattan
3068  Nihoa Dunn                =  -3.85      314  |   -0.65 2145 |   -3.20 3172 |  -23.83 2953 |  Portland St.
3069  Maja Dilen                =  -3.86      240  |   -1.59 2779 |   -2.27 3083 |  -24.68 2977 |  Wright St.
3070  Kiyla Fowler              =  -3.87      225  |   -1.55 2761 |   -2.32 3092 |  -28.54 3062 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Sarah Hurley              =  -3.90      251  |   -1.66 2830 |   -2.24 3077 |  -13.69 2514 |  Cleveland St.
3072  Taryn Thompson            =  -3.92      187  |   -2.57 3113 |   -1.35 2767 |  -26.95 3036 |  Gardner-Webb
3073  Lucia Chico Fernandez     =  -3.92      128  |   -1.71 2859 |   -2.22 3069 |  -36.46 3143 |  Long Beach St.
3074  Makayla Legette           =  -3.92      300  |   -2.45 3105 |   -1.47 2824 |  -21.91 2883 |  Gardner-Webb
3075  Lamaria Estridge          =  -3.93      245  |   -1.32 2649 |   -2.61 3132 |  -23.74 2948 |  Saint Peter's
3076  Jade Campbell             =  -3.93      146  |   -1.98 2973 |   -1.94 2998 |  -38.79 3165 |  Niagara
3077  Sille-Liis Mölder         =  -3.93      229  |   -2.01 2989 |   -1.92 2988 |  -22.03 2888 |  A&M-Corpus Christi
3078  Aaliyah Youngblood        =  -3.95      390  |   -0.26 1807 |   -3.68 3185 |   -8.70 2215 |  Indiana St.
3079  Favour Anyaele            =  -3.96      282  |   -3.34 3174 |   -0.62 2212 |  -22.74 2922 |  Stetson
3080  Blessing Teamer           =  -3.99      162  |   -2.42 3096 |   -1.57 2868 |  -33.20 3117 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Mia Smith                 =  -4.01      175  |   -1.87 2931 |   -2.14 3043 |  -28.07 3054 |  Lipscomb
3082  Chrishunti Walker         =  -4.01      116  |   -2.51 3110 |   -1.50 2843 |  -47.43 3185 |  Alcorn
3083  Lauren Nelson             =  -4.02      190  |   -1.85 2926 |   -2.16 3051 |  -39.65 3169 |  Alcorn
3084  Delaney Cooper            =  -4.02      194  |   -2.18 3037 |   -1.85 2967 |  -30.74 3095 |  Coppin St.
3085  Jamie Kent                =  -4.04      374  |   -1.60 2783 |   -2.44 3109 |  -23.34 2933 |  Merrimack
3086  Tacko Sy                  =  -4.04      144  |   -1.84 2922 |   -2.20 3062 |  -40.56 3171 |  Bellarmine
3087  Terren Coffil             =  -4.04      359  |   -1.25 2605 |   -2.80 3152 |  -20.42 2832 |  South Alabama
3088  Jazlyn Johnson            =  -4.05      119  |   -1.63 2809 |   -2.41 3103 |  -47.10 3183 |  Alcorn
3089  Dejah Morris              =  -4.05      219  |   -1.90 2938 |   -2.14 3045 |  -37.49 3153 |  Texas Southern
3090  Jordan Jackson            =  -4.05      384  |   -0.56 2080 |   -3.48 3181 |  -18.02 2725 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Asha Walker               =  -4.05      150  |   -2.20 3040 |   -1.85 2965 |  -30.41 3091 |  A&M-Corpus Christi
3092  Madison Holden            =  -4.06      351  |   -0.76 2238 |   -3.29 3177 |  -26.00 3007 |  Grambling
3093  Ixana Winters             =  -4.06      357  |   -2.16 3031 |   -1.89 2982 |  -25.08 2985 |  Mississippi Val.
3094  Leigha Acoff              =  -4.06      211  |   -1.65 2816 |   -2.41 3104 |  -33.24 3118 |  Bellarmine
3095  Mazzy O'Brien             =  -4.12      213  |   -2.81 3143 |   -1.31 2760 |  -29.11 3072 |  Chicago St.
3096  Marina Artero             =  -4.12      436  |   -2.74 3137 |   -1.39 2788 |  -23.67 2947 |  Evansville
3097  Sierra Chambers           =  -4.13      346  |   -2.33 3073 |   -1.80 2944 |  -13.97 2527 |  Nevada
3098  Annarose Tyre             =  -4.13      400  |   -0.98 2407 |   -3.15 3170 |  -15.16 2601 |  West Florida
3099  Genesis Schneeberg        =  -4.14      285  |   -2.05 2998 |   -2.09 3034 |  -23.04 2927 |  Campbell
3100  Violeta Rojas             =  -4.15      279  |   -2.29 3066 |   -1.86 2971 |  -27.13 3040 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Addison Melton            =  -4.15      365  |   -1.36 2667 |   -2.80 3151 |  -20.70 2840 |  Tennessee St.
3102  Micah Cooper              =  -4.16      240  |   -1.09 2496 |   -3.07 3168 |  -32.72 3116 |  Southeastern La.
3103  Jordan Brooks             =  -4.16      209  |   -2.23 3054 |   -1.93 2996 |  -25.86 3003 |  Gardner-Webb
3104  Leekaya Burke Perryman    =  -4.17      137  |   -1.63 2804 |   -2.54 3123 |  -35.36 3138 |  Omaha
3105  LaNicia Parker            =  -4.17      326  |   -1.81 2905 |   -2.36 3100 |  -20.97 2848 |  UNC Asheville
3106  Tajenae Gooden            =  -4.18      350  |   -0.51 2028 |   -3.67 3184 |  -31.17 3100 |  LSU New Orleans
3107  Rosie Akot                =  -4.19      164  |   -3.23 3169 |   -0.96 2522 |  -31.67 3107 |  Long Beach St.
3108  Alana Powell              =  -4.22      399  |   -2.67 3133 |   -1.54 2859 |  -23.79 2950 |  Mount St. Mary's
3109  Keona McGee               =  -4.23      383  |   -1.56 2768 |   -2.66 3140 |  -25.45 2996 |  Chicago St.
3110  Mariam Alowonle           =  -4.24      159  |   -2.07 3007 |   -2.17 3055 |  -43.39 3179 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Becca Milon               =  -4.26      288  |   -2.06 3001 |   -2.20 3066 |  -23.39 2936 |  Northwestern St.
3112  Sylia Vigka               =  -4.27      105  |   -2.11 3016 |   -2.17 3053 |  -50.19 3186 |  Wagner
3113  Layla Mapp                =  -4.29      124  |   -1.71 2865 |   -2.58 3127 |  -46.11 3182 |  Wagner
3114  Coumba Keita              =  -4.29      224  |   -3.69 3184 |   -0.60 2197 |  -31.64 3105 |  Bellarmine
3115  Gabrielle Edo             =  -4.29      241  |   -2.81 3142 |   -1.48 2836 |  -33.97 3129 |  LSU New Orleans
3116  Emerson Thompson          =  -4.31      286  |   -2.10 3014 |   -2.21 3067 |  -23.36 2935 |  Campbell
3117  Nseije Ortiz              =  -4.36      276  |   -3.08 3163 |   -1.29 2742 |  -20.88 2845 |  CSU Bakersfield
3118  CHASE.THOMAS              =  -4.39      534  |   -2.30 3070 |   -2.08 3033 |  -12.59 2464 |  South Carolina St.
3119  Niah Rhodes               =  -4.39      283  |   -0.67 2161 |   -3.72 3186 |  -21.02 2849 |  Florida A&M
3120  Abigail Shoff             =  -4.39      308  |   -2.39 3087 |   -1.99 3014 |  -20.75 2842 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Johari Hall               =  -4.39      156  |   -1.57 2773 |   -2.82 3153 |  -31.53 3103 |  Lafayette
3122  Zara Sestan               =  -4.41      403  |   -3.57 3180 |   -0.85 2419 |  -26.38 3019 |  Charleston So.
3123  Jada Landers              =  -4.41      209  |   -2.86 3145 |   -1.55 2861 |  -38.66 3163 |  Texas Southern
3124  Avani Tella               =  -4.42      246  |   -3.55 3177 |   -0.87 2447 |  -12.50 2460 |  Mercer
3125  Rhian Comery              =  -4.43      401  |   -0.25 1787 |   -4.18 3189 |  -27.12 3039 |  LSU New Orleans
3126  Jah'Nae Stevens           =  -4.44      145  |   -1.80 2901 |   -2.64 3136 |  -32.53 3114 |  Central Conn. St.
3127  Olivia Borsutzki          =  -4.47      294  |   -2.73 3136 |   -1.74 2927 |  -28.11 3056 |  Merrimack
3128  Dacarra Ward              =  -4.48      278  |   -2.11 3020 |   -2.36 3101 |  -25.30 2990 |  Southeast Mo. St.
3129  Dzenifera Rieksta         =  -4.48      240  |   -2.12 3025 |   -2.36 3099 |  -31.93 3110 |  Northern Ky.
3130  Chloe Crawford            =  -4.50      196  |   -2.22 3051 |   -2.28 3084 |  -37.22 3151 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Shiriah Harris            =  -4.52      204  |   -2.83 3144 |   -1.68 2902 |  -27.16 3041 |  Gardner-Webb
3132  Valentina Vrcan           =  -4.55      323  |   -2.00 2985 |   -2.54 3122 |  -20.82 2844 |  Central Conn. St.
3133  Courtney Swider           =  -4.57      179  |   -2.11 3018 |   -2.46 3111 |  -25.51 2997 |  Wofford
3134  Agatha Agba               =  -4.59      191  |   -2.42 3095 |   -2.17 3054 |  -39.66 3170 |  Wagner
3135  Taylor Crawford           =  -4.59      138  |   -1.72 2871 |   -2.87 3155 |  -37.10 3149 |  Mississippi Val.
3136  Jacque Giron              =  -4.60      187  |   -3.62 3181 |   -0.99 2532 |  -40.66 3172 |  Prairie View
3137  Amanda Baumgarte          =  -4.61      326  |   -2.66 3129 |   -1.95 3000 |  -14.43 2556 |  Manhattan
3138  Talia Zurinskas           =  -4.65      118  |   -1.86 2929 |   -2.79 3147 |  -36.62 3146 |  Lafayette
3139  Jayden Scott              =  -4.66      398  |   -1.42 2702 |   -3.25 3174 |  -22.59 2916 |  Evansville
3140  Valentina Saric           =  -4.67      340  |   -3.47 3175 |   -1.20 2685 |  -26.07 3009 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Zainab Olalekan           =  -4.67      192  |   -1.77 2891 |   -2.90 3158 |  -19.24 2783 |  UTEP
3142  Sophie Locatelli          =  -4.67      415  |   -2.96 3154 |   -1.71 2912 |  -20.16 2823 |  Stetson
3143  Alisha Nunley             =  -4.71      226  |   -3.33 3172 |   -1.38 2784 |  -43.30 3178 |  Southern U.
3144  Alaina Nettles            =  -4.72      133  |   -1.80 2903 |   -2.92 3160 |  -43.23 3177 |  Charleston So.
3145  Telynn Lee-Rose           =  -4.76      360  |   -2.92 3150 |   -1.84 2962 |  -28.12 3057 |  Mississippi Val.
3146  Kayce Hyman               =  -4.77      293  |   -2.74 3138 |   -2.03 3019 |  -29.74 3081 |  Bellarmine
3147  Mahogany Cottingham       =  -4.77      280  |   -3.86 3186 |   -0.91 2481 |  -32.60 3115 |  Delaware St.
3148  Eboni Clay                =  -4.77      407  |   -3.56 3179 |   -1.21 2696 |  -29.53 3079 |  N.C. Central
3149  Kaylie Carr               =  -4.78      222  |   -2.64 3126 |   -2.14 3042 |  -37.15 3150 |  Prairie View
3150  Diamond Fields            =  -4.78      188  |   -2.66 3131 |   -2.11 3038 |  -15.27 2607 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jayla Cornelius           =  -4.82      322  |   -2.21 3042 |   -2.62 3133 |  -37.40 3152 |  Texas Southern
3152  Janai Jordan              =  -4.86      313  |   -2.81 3141 |   -2.05 3030 |  -18.82 2762 |  West Florida
3153  Destinie Gordon           =  -4.91      407  |   -2.50 3108 |   -2.41 3102 |  -27.22 3042 |  LSU New Orleans
3154  Rylee Sagester            =  -4.92      336  |   -1.57 2770 |   -3.35 3178 |  -24.50 2967 |  Wright St.
3155  Jailenn Green             =  -4.93      231  |   -2.27 3063 |   -2.66 3138 |  -33.70 3127 |  Central Mich.
3156  Saray White               =  -5.00      171  |   -2.21 3044 |   -2.79 3148 |  -25.00 2984 |  CSUN
3157  Joi Williams              =  -5.06      339  |   -3.33 3173 |   -1.73 2922 |  -26.14 3010 |  Merrimack
3158  Ja'la Douglas             =  -5.07      318  |   -2.45 3104 |   -2.62 3134 |  -31.02 3097 |  Mississippi Val.
3159  Gabby Sweeney             =  -5.10      205  |   -3.07 3161 |   -2.03 3021 |  -17.00 2680 |  Rider
3160  Iva Cholakoska            =  -5.12      239  |   -2.45 3103 |   -2.67 3141 |  -34.16 3132 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Sierra Patricio           =  -5.12      286  |   -2.94 3152 |   -2.18 3059 |  -26.77 3030 |  Saint Peter's
3162  Jada Johnson              =  -5.12      121  |   -1.54 2758 |   -3.58 3183 |  -51.14 3188 |  Wagner
3163  Skye Pepp                 =  -5.17      383  |   -3.16 3166 |   -2.00 3015 |  -30.00 3084 |  Delaware St.
3164  Sophia Edwin              =  -5.20      462  |   -3.00 3157 |   -2.20 3061 |  -26.46 3023 |  LSU New Orleans
3165  Bryana Block              =  -5.33      412  |   -3.67 3182 |   -1.66 2893 |  -28.46 3061 |  Mississippi Val.
3166  Sofia Ekh                 =  -5.36      387  |   -3.07 3162 |   -2.30 3087 |  -28.07 3055 |  Charleston So.
3167  Sydnei Marshall           =  -5.36      383  |   -1.81 2904 |   -3.56 3182 |  -29.50 3078 |  Mississippi Val.
3168  Mihjae Hayes              =  -5.42      435  |   -2.04 2996 |   -3.37 3179 |  -30.27 3089 |  Morgan St.
3169  Grace Strickland          =  -5.52      286  |   -2.99 3155 |   -2.53 3117 |  -39.64 3168 |  Texas Southern
3170  Eva Andrews               =  -5.54      328  |   -2.33 3074 |   -3.22 3173 |  -28.60 3068 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Victoria Morris           =  -5.55      497  |   -2.75 3140 |   -2.80 3150 |  -28.56 3066 |  N.C. Central
3172  Alyssa Febres             =  -5.57      277  |   -2.50 3109 |   -3.07 3167 |  -26.90 3033 |  Presbyterian
3173  Alivia Landy              =  -5.59      279  |   -4.59 3187 |   -1.00 2549 |  -37.76 3158 |  Wagner
3174  Jalyn Moore               =  -5.60      366  |   -2.66 3130 |   -2.94 3162 |  -26.14 3012 |  Niagara
3175  Shrouq Amer               =  -5.66      358  |   -3.21 3168 |   -2.45 3110 |  -33.50 3122 |  N.C. Central
3176  Lauren Cummings           =  -5.68      241  |   -2.43 3098 |   -3.26 3175 |  -36.63 3147 |  Charleston So.
3177  Jada Morgan               =  -5.76      178  |   -2.87 3146 |   -2.89 3157 |  -45.76 3181 |  Alcorn
3178  Kenya Ramsey              =  -5.77      150  |   -3.11 3165 |   -2.66 3139 |  -51.87 3189 |  Morgan St.
3179  Chardae Rumph             =  -5.96      250  |   -2.93 3151 |   -3.03 3164 |  -38.12 3159 |  Morgan St.
3180  Sami Mancini              =  -6.09      242  |   -1.96 2965 |   -4.13 3188 |  -33.73 3128 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Mia Carter                =  -6.11      266  |   -3.09 3164 |   -3.02 3163 |  -32.24 3112 |  Chicago St.
3182  Skylah Kemp               =  -6.12      281  |   -2.11 3019 |   -4.01 3187 |  -36.37 3142 |  Delaware St.
3183  Jisca Bila                =  -6.18      222  |   -2.70 3134 |   -3.48 3180 |  -38.60 3162 |  Niagara
3184  Joyce Mulumba             =  -6.21      254  |   -3.06 3160 |   -3.15 3171 |  -38.12 3160 |  Mississippi Val.
3185  Jillian Dingler           =  -6.23      442  |   -3.69 3183 |   -2.54 3121 |  -21.77 2876 |  Central Conn. St.
3186  Kaiden Kreinhagen         =  -6.33      473  |   -3.06 3159 |   -3.28 3176 |  -25.56 3001 |  Evansville
3187  Janna Dauer               =  -6.43      166  |   -3.69 3185 |   -2.74 3144 |  -50.79 3187 |  Wagner
3188  Lana Beslic               =  -7.27      292  |   -4.61 3188 |   -2.66 3137 |  -41.46 3174 |  Wagner
3189  Marisa Gant               =  -7.33      322  |   -4.70 3189 |   -2.63 3135 |  -33.59 3126 |  Chicago St.
```
