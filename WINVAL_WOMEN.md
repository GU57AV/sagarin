# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-11. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 11 Friday, 1727 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 81+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.85      374  |   +5.82    2 |   +4.04    2 |  +53.17    3 |  LSU
   2  JuJu Watkins              =  +9.39      317  |   +4.86   15 |   +4.53    1 |  +37.87   43 |  Southern California
   3  Syla Swords               =  +8.98      350  |   +5.48    3 |   +3.51   14 |  +44.58   14 |  Michigan
   4  Olivia Olson              =  +8.65      341  |   +5.10   10 |   +3.54   11 |  +44.68   13 |  Michigan
   5  Jada Williams             =  +8.44      372  |   +4.90   14 |   +3.54   10 |  +50.50    4 |  LSU
   6  Ajsa Sivka                =  +8.19      293  |   +4.69   16 |   +3.49   15 |  +43.09   21 |  Kentucky
   7  Te'Yala Delfosse          =  +8.11      331  |   +5.36    5 |   +2.75   62 |  +43.58   19 |  Michigan
   8  Zamareya Jones            =  +7.98      359  |   +4.91   13 |   +3.07   29 |  +35.76   58 |  Louisville
   9  Grace Knox                =  +7.83      286  |   +4.03   37 |   +3.80    6 |  +56.10    1 |  LSU
  10  Aubrey Galvan             =  +7.82      384  |   +5.31    7 |   +2.50   81 |  +34.17   72 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jayda Clark               =  +7.68      307  |   +4.43   28 |   +3.25   24 |  +38.99   39 |  Texas
  12  Tessa Johnson             =  +7.48      338  |   +4.58   18 |   +2.91   43 |  +28.77  155 |  South Carolina
  13  Madison Booker            =  +7.45      325  |   +4.56   19 |   +2.90   44 |  +37.70   45 |  Texas
  14  Breya Cunningham          =  +7.39      247  |   +5.45    4 |   +1.94  213 |  +44.70   12 |  Texas
  15  Kendall Dudley            =  +7.26      295  |   +4.61   17 |   +2.65   68 |  +43.71   18 |  Michigan
  16  Dallas Loughridge         =  +7.19      304  |   +5.03   12 |   +2.16  138 |  +44.17   16 |  Michigan
  17  ZaKiyah Johnson           =  +7.14      296  |   +3.95   41 |   +3.20   27 |  +54.17    2 |  LSU
  18  Bryanna Preston           =  +7.11      266  |   +5.06   11 |   +2.05  180 |  +39.07   38 |  Texas
  19  Jadyn Wooten              =  +7.06      380  |   +4.52   22 |   +2.54   78 |  +34.55   69 |  TCU
  20  Berry Wallace             =  +7.01      270  |   +5.95    1 |   +1.06  600 |  +40.29   31 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Donovyn Hunter            =  +6.93      310  |   +3.59   60 |   +3.34   20 |  +30.80  115 |  UCLA
  22  Jenica Lewis              =  +6.93      301  |   +5.32    6 |   +1.61  327 |  +31.06  114 |  Notre Dame
  23  Saniyah Hall              =  +6.92      286  |   +4.05   35 |   +2.87   48 |  +35.70   60 |  Southern California
  24  Hannah Hidalgo            =  +6.92      378  |   +4.56   20 |   +2.36  105 |  +28.86  152 |  Notre Dame
  25  Tianna Thompson           =  +6.81      306  |   +4.47   25 |   +2.34  111 |  +39.44   36 |  Baylor
  26  Jaloni Cambridge          =  +6.78      326  |   +4.42   29 |   +2.36  107 |  +26.45  207 |  Ohio St.
  27  Jazzy Davidson            =  +6.74      310  |   +5.24    9 |   +1.49  375 |  +34.04   75 |  Southern California
  28  Tajianna Roberts          =  +6.68      359  |   +4.50   23 |   +2.18  134 |  +31.54  109 |  Louisville
  29  Laila Reynolds            =  +6.66      262  |   +3.08   99 |   +3.58    8 |  +49.79    6 |  LSU
  30  Joyce Edwards             =  +6.63      284  |   +3.93   42 |   +2.69   65 |  +30.04  133 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Monique Bobongie          =  +6.61      282  |   +3.30   80 |   +3.32   21 |  +36.24   57 |  Michigan St.
  32  Clara Strack              =  +6.55      256  |   +3.32   74 |   +3.24   25 |  +43.15   20 |  Kentucky
  33  Gal Raviv                 =  +6.55      358  |   +3.75   51 |   +2.80   54 |  +29.52  142 |  Miami (FL)
  34  Sarah Strong              =  +6.54      358  |   +3.53   66 |   +3.01   33 |  +15.45  504 |  UConn
  35  Yuting Deng               =  +6.54      292  |   +5.31    8 |   +1.23  501 |  +30.06  132 |  Oklahoma St.
  36  Avery Howell              =  +6.50      295  |   +4.27   31 |   +2.23  128 |  +31.92  103 |  Washington
  37  Imari Berry               =  +6.45      315  |   +4.53   21 |   +1.92  220 |  +35.01   65 |  Louisville
  38  Sienna Betts              =  +6.28      266  |   +2.77  133 |   +3.51   13 |  +31.70  108 |  UCLA
  39  Gabby Minus               =  +6.24      249  |   +3.35   72 |   +2.88   46 |  +38.16   41 |  Tennessee
  40  Amiah Hargrove            =  +6.21      215  |   +2.35  203 |   +3.86    4 |  +41.12   29 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kaylene Smikle            =  +6.18      309  |   +3.75   52 |   +2.43   93 |  +32.56   96 |  Tennessee
  42  Sahara Williams           =  +6.17      349  |   +3.30   78 |   +2.86   49 |  +28.79  154 |  Oklahoma
  43  Agot Makeer               =  +6.12      280  |   +4.45   26 |   +1.67  310 |  +25.69  220 |  South Carolina
  44  Kate Koval                =  +6.07      309  |   +4.03   36 |   +2.04  184 |  +36.60   55 |  Baylor
  45  Trinity Turner            =  +6.06      354  |   +3.93   44 |   +2.13  150 |  +34.56   68 |  Baylor
  46  Chloe Kitts               =  +6.04      239  |   +3.24   84 |   +2.80   52 |  +28.56  160 |  South Carolina
  47  Mikayla Blakes            =  +6.04      402  |   +3.65   57 |   +2.38  100 |  +30.30  129 |  Vanderbilt
  48  KK Arnold                 =  +6.03      307  |   +3.30   79 |   +2.73   64 |  +17.19  446 |  UConn
  49  Kennedy Smith             =  +5.97      298  |   +3.95   40 |   +2.02  189 |  +31.94  102 |  Southern California
  50  Ashlynn Shade             =  +5.85      322  |   +4.21   32 |   +1.64  321 |  +16.03  482 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +5.80      304  |   +2.45  182 |   +3.35   19 |  +29.69  138 |  Oklahoma
  52  MiLaysia Fulwiley         =  +5.80      248  |   +2.36  200 |   +3.44   17 |  +49.90    5 |  LSU
  53  Samyha Suffren            =  +5.78      285  |   +3.81   48 |   +1.96  205 |  +29.21  149 |  Virginia Tech
  54  Addy Nyemchek             =  +5.77      327  |   +4.09   34 |   +1.68  306 |  +26.66  199 |  Indiana
  55  Jovana Popovic            =  +5.70      355  |   +2.95  108 |   +2.75   61 |  +13.65  571 |  UConn
  56  Mackenly Randolph         =  +5.66      229  |   +4.48   24 |   +1.18  530 |  +33.84   81 |  Louisville
  57  Grace Grocholski          =  +5.66      333  |   +3.26   83 |   +2.41   96 |  +24.75  239 |  Minnesota
  58  Emely Rodriguez           =  +5.65      269  |   +1.85  351 |   +3.80    5 |  +21.24  329 |  Syracuse
  59  Diana Collins             =  +5.65      255  |   +2.58  155 |   +3.06   30 |  +39.56   35 |  Kentucky
  60  Kylee Kitts               =  +5.61      263  |   +2.72  138 |   +2.89   45 |  +27.81  173 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jade Tillman              =  +5.57      194  |   +3.52   67 |   +2.05  182 |  +33.56   83 |  Ole Miss
  62  Asia Boone                =  +5.56      278  |   +3.32   73 |   +2.24  125 |  +38.12   42 |  Kentucky
  63  Britt Prince              =  +5.54      280  |   +3.31   77 |   +2.24  126 |  +34.49   70 |  Nebraska
  64  Jerzy Robinson            =  +5.53      221  |   +3.54   65 |   +1.99  196 |  +30.73  117 |  South Carolina
  65  Chazadi Wright            =  +5.53      368  |   +3.29   81 |   +2.24  122 |  +22.18  303 |  Iowa
  66  Kennedy Blair             =  +5.53      310  |   +3.23   86 |   +2.30  115 |  +32.11  101 |  Michigan St.
  67  Destiny Jackson           =  +5.50      151  |   +3.62   58 |   +1.88  232 |  +49.70    7 |  Illinois
  68  Gretchen Dolan            =  +5.48      219  |   +3.85   47 |   +1.62  324 |  +39.87   33 |  Illinois
  69  Tara Daye                 =  +5.47      374  |   +3.77   50 |   +1.70  298 |  +24.20  254 |  Rutgers
  70  Sayvia Sellers            =  +5.45      281  |   +4.01   38 |   +1.44  394 |  +30.31  127 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Taylor Stremlow           =  +5.45      235  |   +3.58   61 |   +1.87  239 |  +27.42  184 |  Iowa
  72  Milou van Vliet           =  +5.43      156  |   +2.85  120 |   +2.58   74 |  +29.25  148 |  Fairfield
  73  Clara Bielefeld           =  +5.43      244  |   +2.12  269 |   +3.30   22 |  +37.30   48 |  TCU
  74  Favour Nwaedozi           =  +5.41      262  |   +3.38   70 |   +2.03  187 |  +28.56  159 |  Mississippi St.
  75  Jessica Dimaro            =  +5.37      260  |   +2.42  187 |   +2.96   36 |  +30.49  120 |  Virginia Tech
  76  Talaysia Cooper           =  +5.35      251  |   +1.66  428 |   +3.69    7 |  +27.59  179 |  Ole Miss
  77  Courtney Ogden            =  +5.29      220  |   +1.99  301 |   +3.30   23 |  +42.38   24 |  Michigan
  78  Riley Nelson              =  +5.28      211  |   +1.90  331 |   +3.38   18 |  +24.20  255 |  Duke
  79  Taliyah Henderson         =  +5.27      263  |   +2.21  240 |   +3.06   31 |  +27.05  191 |  Clemson
  80  Liv McGill                =  +5.27      265  |   +3.19   90 |   +2.08  171 |  +30.32  126 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kathy-Emma Otto           =  +5.26      200  |   +2.34  209 |   +2.92   40 |  +36.91   53 |  Michigan St.
  82  Naomi White               =  +5.26      279  |   +3.41   69 |   +1.85  241 |  +29.36  147 |  Tennessee
  83  Savannah Swords           =  +5.25      257  |   +3.32   76 |   +1.93  215 |  +36.27   56 |  Kentucky
  84  Aaliyah Crump             =  +5.25      227  |   +2.40  192 |   +2.85   51 |  +23.23  276 |  Duke
  85  Tilda Trygger             =  +5.25      237  |   +3.19   91 |   +2.06  177 |  +32.30   99 |  Washington
  86  Madison St. Rose          =  +5.21      326  |   +4.42   30 |   +0.79  800 |  +27.86  172 |  Notre Dame
  87  Tamar Singer              =  +5.17      399  |   +1.16  652 |   +4.01    3 |  +26.94  193 |  Butler
  88  KK Bransford              =  +5.14      272  |   +2.34  210 |   +2.80   53 |  +27.96  170 |  UCLA
  89  Leila Wells               =  +5.13      316  |   +2.39  196 |   +2.74   63 |  +26.69  198 |  Virginia Tech
  90  Amarachi Kimpson          =  +5.12      328  |   +2.57  161 |   +2.56   76 |  +28.31  163 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Gisella Maul              =  +5.10      283  |   +2.83  126 |   +2.26  119 |  +26.40  209 |  California
  92  Alayna West               =  +5.09      300  |   +3.03  102 |   +2.05  179 |  +32.59   95 |  Alabama
  93  Elif Istanbulluoglu       =  +5.08      238  |   +2.17  249 |   +2.91   42 |  +34.60   67 |  Louisville
  94  Theryn Hallock            =  +5.08      276  |   +2.58  158 |   +2.50   80 |  +31.83  105 |  Michigan St.
  95  Kate Sears                =  +5.07      271  |   +2.83  127 |   +2.24  123 |  +28.05  168 |  Virginia Tech
  96  Jacy Abii                 =  +5.07      309  |   +2.85  121 |   +2.22  130 |  +28.00  169 |  Notre Dame
  97  Sara Sambolic             =  +5.06      138  |   +2.59  152 |   +2.47   88 |  +44.56   15 |  Michigan St.
  98  Jessie-May Hall           =  +5.06      279  |   +4.44   27 |   +0.62  939 |  +31.85  104 |  TCU
  99  Libby Fandel              =  +5.05      357  |   +3.17   94 |   +1.88  233 |  +14.42  544 |  Kansas
 100  McKenna Woliczko          =  +5.04      286  |   +4.14   33 |   +0.90  697 |  +25.06  233 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Uche Izoje                =  +5.03      321  |   +2.41  189 |   +2.62   71 |  +19.24  385 |  Syracuse
 102  Kate Harpring             =  +5.02      348  |   +2.54  168 |   +2.48   85 |  +14.46  540 |  North Carolina
 103  Addi Mack                 =  +5.01      315  |   +2.52  173 |   +2.49   83 |  +20.43  353 |  Maryland
 104  Shaila Nde                =  +4.99      382  |   +2.61  149 |   +2.38  101 |  +19.87  366 |  Kansas St.
 105  Rashunda Jones            =  +4.97      308  |   +2.87  117 |   +2.10  162 |  +28.40  161 |  Arizona St.
 106  Zya Vann                  =  +4.95      227  |   +3.18   92 |   +1.76  270 |  +37.16   50 |  Texas
 107  Clara Silva               =  +4.94      316  |   +2.68  140 |   +2.26  120 |  +31.79  106 |  TCU
 108  Amari Whiting             =  +4.93      280  |   +1.73  399 |   +3.20   26 |  +24.21  252 |  Iowa
 109  Timea Gardiner            =  +4.91      253  |   +2.94  112 |   +1.97  202 |  +29.47  144 |  UCLA
 110  Jordyn Jackson            =  +4.88      199  |   +3.29   82 |   +1.59  332 |  +27.50  182 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Fadima Tall               =  +4.82      377  |   +3.51   68 |   +1.31  455 |  +11.87  643 |  Princeton
 112  Ahnay Adams               =  +4.81      319  |   +2.51  175 |   +2.30  114 |  +27.54  181 |  Miami (FL)
 113  Ava Heiden                =  +4.76      276  |   +1.72  403 |   +3.04   32 |  +24.37  251 |  Iowa
 114  Laci Steele               =  +4.76      241  |   +1.32  577 |   +3.44   16 |  +24.62  243 |  Wisconsin
 115  Zahirah Walton            =  +4.70      283  |   +2.34  208 |   +2.36  106 |  +19.47  376 |  West Virginia
 116  Anovia Sheals             =  +4.70      420  |   +2.96  107 |   +1.73  290 |  +10.62  701 |  George Mason
 117  Devin Coppinger           =  +4.68      279  |   +3.66   55 |   +1.02  628 |  +28.25  164 |  Washington
 118  Brihanna Crittendon       =  +4.67      170  |   +1.16  650 |   +3.52   12 |  +39.61   34 |  Texas
 119  Desiree Wooten            =  +4.66      396  |   +2.71  139 |   +1.95  209 |  +14.86  522 |  NC State
 120  Solè Williams             =  +4.63      305  |   +3.13   97 |   +1.50  370 |  +20.09  361 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Lety Vasconcelos          =  +4.62      136  |   +1.98  305 |   +2.64   69 |  +46.15   11 |  Illinois
 122  Aaliyah Chavez            =  +4.58      283  |   +1.79  379 |   +2.79   55 |  +21.72  314 |  Oklahoma
 123  Jada Eads                 =  +4.56      250  |   +2.08  277 |   +2.48   86 |  +27.58  180 |  Tennessee
 124  Toby Fournier             =  +4.54      198  |   +2.39  199 |   +2.16  142 |  +22.39  296 |  Duke
 125  Gia Cooke                 =  +4.52      319  |   +3.13   96 |   +1.39  418 |  +18.47  402 |  West Virginia
 126  Jess-Mine Zodia           =  +4.51      184  |   +2.42  184 |   +2.09  165 |  +34.13   73 |  Miami (FL)
 127  Lanie Grant               =  +4.51      324  |   +3.75   53 |   +0.76  812 |  +29.83  137 |  TCU
 128  Jordan Lee                =  +4.48      313  |   +2.39  193 |   +2.08  167 |  +23.78  262 |  South Carolina
 129  Aniya Trent               =  +4.48      269  |   +2.32  214 |   +2.16  139 |  +26.82  195 |  Virginia Tech
 130  Brooklyn Stewart          =  +4.47      247  |   +2.49  178 |   +1.98  201 |  +30.30  128 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brooklyn Meyer            =  +4.44      250  |   +3.99   39 |   +0.45 1109 |   +8.91  799 |  South Dakota St.
 132  Daniela Abies             =  +4.44      301  |   +2.59  154 |   +1.85  242 |  +18.48  401 |  St. John's (NY)
 133  Karlee White              =  +4.38      386  |   +3.32   75 |   +1.06  595 |   +8.31  827 |  Harvard
 134  Sienna Harvey             =  +4.37      343  |   +2.13  261 |   +2.24  127 |  +19.61  372 |  Iowa St.
 135  Lena Girardi              =  +4.37      292  |   +3.03  101 |   +1.33  446 |  +21.53  321 |  Utah
 136  McKinna Brackens          =  +4.35      288  |   +3.20   87 |   +1.14  557 |  +27.77  174 |  Arizona St.
 137  Aaliyah Moore             =  +4.33      209  |   +2.16  250 |   +2.16  137 |  +30.03  134 |  Tennessee
 138  Lara Somfai               =  +4.32      293  |   +2.35  205 |   +1.97  203 |  +32.56   97 |  TCU
 139  Blanca Quinonez           =  +4.29      259  |   +1.19  637 |   +3.11   28 |  +13.32  581 |  UConn
 140  Mykelle Richards          =  +4.29      183  |   +1.34  558 |   +2.95   37 |  +37.04   51 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Maddi Stewart             =  +4.26      150  |   +1.32  573 |   +2.94   38 |  +41.52   28 |  Nebraska
 142  Taissa Queiroz            =  +4.23      228  |   +1.67  424 |   +2.56   77 |  +20.18  358 |  North Carolina
 143  Zakiya Stephenson         =  +4.23      316  |   +1.47  503 |   +2.76   57 |  +14.23  550 |  James Madison
 144  Reese Beaty               =  +4.21      303  |   +2.52  174 |   +1.69  300 |  +23.28  273 |  Mississippi St.
 145  Reese Ross                =  +4.20      305  |   +2.26  228 |   +1.94  214 |  +34.04   76 |  Baylor
 146  Allison Weidner           =  +4.19      200  |   +2.07  282 |   +2.13  152 |  +35.36   61 |  Nebraska
 147  Mia Woolfolk              =  +4.15      315  |   +2.09  275 |   +2.06  175 |  +29.38  145 |  Vanderbilt
 148  Alicia Tournebize         =  +4.15      108  |   +1.65  435 |   +2.50   82 |  +42.21   25 |  South Carolina
 149  Jada Richard              =  +4.14      278  |   +1.79  380 |   +2.35  109 |  +23.29  272 |  Ole Miss
 150  Ashlyn Watkins            =  +4.14      213  |   +2.30  218 |   +1.84  248 |  +26.91  194 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Brinley Cannon            =  +4.13      298  |   +2.42  185 |   +1.71  296 |  +20.52  351 |  BYU
 152  Sara Okeke                =  +4.12      223  |   +3.90   45 |   +0.23 1311 |  +33.86   79 |  Southern California
 153  Chloe Briggs              =  +4.11      319  |   +2.12  268 |   +1.99  199 |  +14.46  541 |  California Baptist
 154  Lucia Yenes               =  +4.10      210  |   +2.86  118 |   +1.24  497 |  +19.29  382 |  San Francisco
 155  Adriana Díaz              =  +4.10      172  |   +3.93   43 |   +0.17 1386 |  +28.82  153 |  Ohio St.
 156  Skye Belker               =  +4.08      372  |   +1.50  492 |   +2.58   72 |  +11.33  664 |  Princeton
 157  Ashley Sofilkanich        =  +4.08      184  |   +1.88  336 |   +2.20  132 |  +42.83   23 |  Michigan
 158  Maddie Webber             =  +4.07      189  |   +2.92  113 |   +1.15  552 |  +37.04   52 |  Illinois
 159  Camille Williams          =  +4.07      110  |   +3.09   98 |   +0.98  645 |  +48.49    8 |  TCU
 160  Aaliyah Guyton            =  +4.06      210  |   +3.37   71 |   +0.69  869 |  +35.70   59 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Taylor Feldman            =  +4.06      158  |   +2.14  259 |   +1.91  222 |  +25.58  224 |  High Point
 162  Kailey Woolston           =  +4.06      324  |   +2.00  300 |   +2.06  176 |  +19.56  374 |  BYU
 163  Saniya Jackson            =  +4.04      338  |   +1.91  328 |   +2.14  147 |  +26.07  215 |  Butler
 164  Rylie Theuerkauf          =  +4.04      268  |   +2.26  229 |   +1.78  264 |  +29.54  140 |  Tennessee
 165  Meredith Venner           =  +4.04      171  |   +2.94  111 |   +1.10  578 |  +37.83   44 |  Pittsburgh
 166  Naomi Jones               =  +4.03      243  |   +2.58  156 |   +1.44  392 |  +28.97  150 |  Alabama
 167  Edina Strausz             =  +4.02      252  |   +1.93  315 |   +2.09  163 |  +24.54  244 |  Tulane
 168  Laila Hull                =  +4.01      211  |   +2.05  286 |   +1.96  206 |  +20.18  359 |  North Carolina
 169  Madison Greene            =  +4.01      248  |   +1.93  318 |   +2.08  170 |  +31.11  113 |  Vanderbilt
 170  Judit Valero              =  +4.01      331  |   +1.05  714 |   +2.96   35 |  +27.25  185 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kennedy Simpson           =  +4.01      169  |   +2.16  251 |   +1.85  245 |  +34.05   74 |  Tulane
 172  Meredith Mayes            =  +3.98      154  |   +2.39  197 |   +1.59  333 |  +24.73  241 |  Abilene Christian
 173  Alana Obianozie           =  +3.98      256  |   +1.90  330 |   +2.07  172 |  +21.15  333 |  Louisiana Tech
 174  Maya Makalusky            =  +3.98      254  |   +2.54  169 |   +1.44  395 |  +28.34  162 |  Indiana
 175  Malia Samuels             =  +3.96      332  |   +2.13  264 |   +1.83  250 |  +23.40  268 |  Indiana
 176  Taliah Scott              =  +3.96      357  |   +3.19   88 |   +0.77  811 |  +30.29  130 |  Baylor
 177  Tori Oehrlein             =  +3.96      197  |   +3.54   64 |   +0.42 1142 |  +27.68  177 |  Minnesota
 178  Ace Austin                =  +3.95      394  |   +2.66  141 |   +1.30  459 |  +25.62  222 |  Alabama
 179  Alexia Weaver             =  +3.95      308  |   +1.96  311 |   +1.99  197 |  +17.66  431 |  Louisiana Tech
 180  Taryn Barbot              =  +3.94      339  |   +2.72  137 |   +1.22  510 |  +27.16  187 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kiyomi McMiller           =  +3.93      283  |   +2.39  198 |   +1.54  350 |  +12.64  611 |  Florida
 182  Tjasa Turnsek             =  +3.92      306  |   +1.88  338 |   +2.04  183 |  +19.99  364 |  Iowa St.
 183  Chyra Evans               =  +3.92      257  |   +2.31  216 |   +1.62  326 |  +21.78  309 |  Utah
 184  Julia Scott               =  +3.91      150  |   +2.05  285 |   +1.86  240 |  +33.19   88 |  Clemson
 185  Lola Lampley              =  +3.91      187  |   +1.79  382 |   +2.12  155 |  +43.80   17 |  LSU
 186  Qadence Samuels           =  +3.88      359  |   +3.02  103 |   +0.86  737 |  +13.48  575 |  NC State
 187  Janeya Grant              =  +3.88      285  |   +1.35  553 |   +2.53   79 |  +18.44  404 |  St. John's (NY)
 188  Tianna Chambers           =  +3.88      285  |   +2.13  267 |   +1.75  278 |  +29.53  141 |  Alabama
 189  Delaney Thomas            =  +3.88      195  |   +1.78  383 |   +2.10  161 |  +21.54  320 |  Duke
 190  Cearah Parchment          =  +3.86      166  |   +2.51  176 |   +1.35  434 |  +38.30   40 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Me'Arah O'Neal            =  +3.83      242  |   +1.43  519 |   +2.40   98 |  +37.25   49 |  Kentucky
 192  Nene Ndiaye               =  +3.82      333  |   +2.85  124 |   +0.97  652 |  +23.19  279 |  Oklahoma St.
 193  Isimenme Ozzy-Momodu      =  +3.81      196  |   +2.55  167 |   +1.26  477 |  +29.38  146 |  Oklahoma
 194  Jordan Marshall           =  +3.81      284  |   +1.23  618 |   +2.58   73 |  +19.16  387 |  Louisiana Tech
 195  Khamil Pierre             =  +3.80      367  |   +2.80  129 |   +1.00  633 |  +13.85  561 |  NC State
 196  Natalie Potts             =  +3.79      205  |   +2.35  206 |   +1.45  391 |  +34.02   77 |  Nebraska
 197  Jana Sallman              =  +3.79      217  |   +1.86  343 |   +1.93  218 |  +14.87  521 |  Grand Canyon
 198  Ashlyn Koupal             =  +3.79      205  |   +2.56  165 |   +1.23  499 |  +33.32   87 |  Nebraska
 199  Mackenzie Nelson          =  +3.79      334  |   +0.23 1311 |   +3.56    9 |  +20.71  342 |  Clemson
 200  Audi Crooks               =  +3.78      296  |   +2.62  146 |   +1.16  542 |  +24.47  247 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Taryn Sides               =  +3.77      425  |   +1.01  742 |   +2.77   56 |  +17.13  449 |  Kansas St.
 202  Giselle Janowski          =  +3.77      196  |   +1.53  470 |   +2.24  124 |  +22.87  287 |  Wisconsin
 203  Vernell Atamah            =  +3.77      193  |   +2.00  299 |   +1.77  269 |  +37.67   46 |  Vanderbilt
 204  Madison Francis           =  +3.75      281  |   +2.78  132 |   +0.97  657 |  +22.87  286 |  Mississippi St.
 205  Avary Cain                =  +3.72      308  |   +3.08  100 |   +0.64  914 |  +18.02  419 |  Oregon
 206  Alex-Anne Bessette        =  +3.72      218  |   +2.86  119 |   +0.86  735 |  +22.37  299 |  Iowa St.
 207  Ryann Bennett             =  +3.72      186  |   +2.99  106 |   +0.73  842 |  +31.22  111 |  Southern California
 208  Autumn Fleary             =  +3.70      210  |   +1.89  334 |   +1.81  256 |  +19.46  377 |  Duke
 209  Melissa Guillet           =  +3.69      221  |   +2.95  110 |   +0.75  830 |  +24.47  248 |  Mississippi St.
 210  Kymora Johnson            =  +3.69      386  |   +3.56   62 |   +0.13 1427 |  +11.62  652 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Lizzy Spaight             =  +3.69      133  |   +1.93  314 |   +1.76  273 |  +39.96   32 |  Texas
 212  Natalie Kussow            =  +3.69      319  |   +2.89  116 |   +0.80  793 |  +21.82  308 |  Minnesota
 213  Sophia Vital              =  +3.68      337  |   +2.14  260 |   +1.54  352 |  +11.81  644 |  Rhode Island
 214  Ava Watson                =  +3.67      290  |   +1.51  490 |   +2.16  140 |  +19.69  371 |  Ohio St.
 215  Olivia Hutcherson         =  +3.66      336  |   +1.34  560 |   +2.32  112 |   +9.83  743 |  Princeton
 216  Bella Hines               =  +3.66      236  |   +2.18  246 |   +1.48  381 |  +33.07   89 |  TCU
 217  Kennedy Fauntleroy        =  +3.65      290  |   +2.79  130 |   +0.86  736 |  +25.28  229 |  Tennessee
 218  Ari Long                  =  +3.64      368  |   +2.57  159 |   +1.08  586 |  +15.75  492 |  Oregon
 219  Mara Braun                =  +3.64      326  |   +2.56  163 |   +1.08  583 |  +21.33  325 |  Minnesota
 220  Kennedy Sanders           =  +3.63      236  |   +1.79  381 |   +1.85  246 |  +18.79  394 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mary Moses Amaniyo        =  +3.62      225  |   +1.17  646 |   +2.45   89 |  +13.83  562 |  UTEP
 222  Achol Akot                =  +3.62      269  |   +2.02  292 |   +1.59  331 |  +14.72  529 |  North Carolina
 223  Jordan Speiser            =  +3.61      316  |   +2.21  241 |   +1.39  415 |  +23.44  267 |  Oklahoma
 224  Marta Llompart            =  +3.60      370  |   +2.29  222 |   +1.31  454 |  +18.05  417 |  Houston
 225  Nikki Kerstein            =  +3.59      173  |   +1.52  475 |   +2.07  173 |  +27.90  171 |  Wisconsin
 226  Diawna Carter-Hartley     =  +3.58      233  |   +2.60  151 |   +0.99  643 |  +14.39  547 |  Xavier
 227  Bri McDaniel              =  +3.58      236  |   +1.90  333 |   +1.68  304 |  +14.89  519 |  Maryland
 228  Ruby Whitehorn            =  +3.58      281  |   +1.80  374 |   +1.78  265 |  +26.63  201 |  Arizona St.
 229  Divine Tumba              =  +3.57      174  |   +2.08  279 |   +1.50  371 |  +23.15  280 |  West Virginia
 230  Rainey Welson             =  +3.57      229  |   +1.31  579 |   +2.26  118 |  +20.12  360 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Filipa Barros             =  +3.56      309  |   +2.31  215 |   +1.24  493 |  +18.29  410 |  Utah
 232  Nevaeh Jackson            =  +3.56      373  |   +1.52  479 |   +2.04  185 |  +25.18  230 |  Butler
 233  Leah Macy                 =  +3.56      350  |   +2.00  298 |   +1.56  344 |  +23.34  270 |  Notre Dame
 234  Kenzie Hare               =  +3.55      357  |   +2.29  220 |   +1.26  473 |  +22.04  305 |  Indiana
 235  Shawnee Nordstrom         =  +3.55      281  |   +2.36  201 |   +1.19  517 |  +12.74  607 |  LMU (CA)
 236  Olivia Vukosa             =  +3.55      168  |   +0.79  880 |   +2.76   58 |  +16.77  459 |  UConn
 237  Trista Fayta              =  +3.54      316  |   +2.33  213 |   +1.21  513 |  +18.36  408 |  Illinois St.
 238  Anna Minaeva              =  +3.53      199  |   +2.01  295 |   +1.52  362 |  +42.03   26 |  LSU
 239  Kylie Torrence            =  +3.53      243  |   +1.32  575 |   +2.21  131 |  +30.41  124 |  Alabama
 240  Claire O'Connor           =  +3.53      176  |   +1.96  310 |   +1.57  340 |  +22.72  293 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Emilee Fox                =  +3.52      245  |   +3.70   54 |   -0.17 1764 |   +7.70  864 |  South Dakota St.
 242  Kennedy Cambridge         =  +3.51      314  |   +0.51 1096 |   +3.00   34 |  +19.29  381 |  Ohio St.
 243  Laia Conesa               =  +3.49      262  |   +2.64  145 |   +0.85  741 |  +20.04  363 |  Utah
 244  Mia Pauldo                =  +3.48      445  |   +2.90  115 |   +0.58  982 |  +18.40  406 |  Rutgers
 245  Ja'Mia Harris             =  +3.48      276  |   +1.19  635 |   +2.29  116 |  +14.63  536 |  Auburn
 246  Nunu Agara                =  +3.47      284  |   +1.30  585 |   +2.17  135 |  +16.59  462 |  Maryland
 247  Claire Johnson            =  +3.47      250  |   +1.91  327 |   +1.56  346 |  +14.71  530 |  Murray St.
 248  Hilke Feldrappe           =  +3.45      325  |   +0.69  953 |   +2.75   60 |   +9.24  780 |  Columbia
 249  Jade Weathersby           =  +3.44      205  |   +2.05  284 |   +1.38  422 |  +13.35  580 |  Florida
 250  Carys Baker               =  +3.44      265  |   +1.87  341 |   +1.56  342 |  +30.44  122 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Erin Woodson              =  +3.43      214  |   +2.58  157 |   +0.85  744 |  +17.54  433 |  Abilene Christian
 252  Addison Baxter            =  +3.42      246  |   +0.98  754 |   +2.44   91 |  +19.17  386 |  Miami (OH)
 253  Kennedy Klick             =  +3.41      160  |   +2.53  171 |   +0.89  710 |  +28.05  167 |  Minnesota
 254  Anaya Hardy               =  +3.41      281  |   +1.39  528 |   +2.02  191 |  +24.76  238 |  Notre Dame
 255  Amori Jarrett             =  +3.41      215  |   +1.65  433 |   +1.76  274 |  +15.49  503 |  Rhode Island
 256  Sofia Ceppellotti         =  +3.38      318  |   +2.07  280 |   +1.31  456 |  +23.37  269 |  Texas St.
 257  Rusne Augustinaite        =  +3.38      236  |   +1.36  546 |   +2.02  190 |  +23.68  264 |  Clemson
 258  Meeyah Green              =  +3.37      151  |   +1.86  345 |   +1.51  364 |  +30.02  135 |  Clemson
 259  Macie Phifer              =  +3.36      222  |   +1.24  613 |   +2.12  154 |  +21.57  319 |  Mississippi St.
 260  Ehis Etute                =  +3.34      349  |   +3.66   56 |   -0.32 1926 |  +15.99  485 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kalysta Martin            =  +3.34      169  |   +1.65  434 |   +1.69  302 |  +14.26  549 |  North Texas
 262  Jessica Peterson          =  +3.33      281  |   +0.92  778 |   +2.41   95 |  +14.22  551 |  Auburn
 263  Kennadi Williams          =  +3.33      198  |   +0.84  838 |   +2.49   84 |  +32.21  100 |  Nebraska
 264  Lulu Twidale              =  +3.32      330  |   +2.10  273 |   +1.22  507 |  +20.62  347 |  California
 265  Kennedie Shuler           =  +3.32      295  |   +2.42  186 |   +0.90  698 |   +7.91  851 |  Oregon St.
 266  Danyella Mporokoso        =  +3.32      281  |   +3.55   63 |   -0.23 1827 |  +18.92  393 |  Illinois St.
 267  Elodie Lutbert            =  +3.32      307  |   +2.34  207 |   +0.98  650 |  +19.14  389 |  Houston
 268  Tzoana Tampakou           =  +3.32      218  |   +1.32  576 |   +2.00  195 |  +21.71  315 |  Kansas St.
 269  Oluchi Okananwa           =  +3.32      286  |   +2.84  125 |   +0.47 1083 |  +15.70  493 |  Maryland
 270  Gina Garcia               =  +3.31      375  |   +2.34  211 |   +0.97  653 |  +17.11  450 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Tatum Greene              =  +3.31      256  |   +1.44  514 |   +1.87  237 |  +20.61  348 |  Florida St.
 272  Savannah Catalon          =  +3.31      409  |   +1.17  643 |   +2.14  146 |   +3.69 1166 |  Seton Hall
 273  Ambrosia Cole             =  +3.31      328  |   +0.94  771 |   +2.37  103 |  +15.98  486 |  Texas Tech
 274  Keanna Salave'a           =  +3.30      194  |   +1.17  644 |   +2.13  149 |  +20.57  350 |  Idaho
 275  Trinity Jones             =  +3.29      253  |   +1.38  535 |   +1.92  219 |  +16.48  465 |  Maryland
 276  Madison Morson            =  +3.29      210  |   +1.30  584 |   +1.99  198 |  +26.59  203 |  Arizona St.
 277  Lainie Douglas            =  +3.28      245  |   +1.69  415 |   +1.58  335 |  +12.13  631 |  Missouri St.
 278  Nuria Jurjo               =  +3.28      214  |   +1.36  547 |   +1.91  221 |  +21.95  306 |  Miami (OH)
 279  Ellie Muller              =  +3.28      215  |   +3.17   95 |   +0.11 1456 |  +17.10  451 |  Missouri
 280  Ruby Perkins              =  +3.27      317  |   +1.10  677 |   +2.17  136 |  +21.03  336 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Elsa Lemmilä              =  +3.27      253  |   +0.41 1163 |   +2.86   50 |  +20.44  352 |  Ohio St.
 282  Nya Smith                 =  +3.26      335  |   +1.78  384 |   +1.48  384 |  +16.16  477 |  Georgia
 283  Brooke Quarles-Daniels    =  +3.25       86  |   +1.37  539 |   +1.88  236 |  +40.42   30 |  South Carolina
 284  Ella Uriarte              =  +3.25      249  |   +1.70  411 |   +1.55  349 |  +17.52  435 |  Idaho
 285  Fatou Diakite             =  +3.24      273  |   +2.59  153 |   +0.65  908 |  +15.00  514 |  South Fla.
 286  Gianna Corbitt            =  +3.24      234  |   +1.51  489 |   +1.73  291 |  +26.57  205 |  Miami (FL)
 287  Jacy Weisbrod             =  +3.22      118  |   +1.29  588 |   +1.93  217 |  +32.62   94 |  Butler
 288  Jordin Blackmon           =  +3.22      261  |   +1.58  449 |   +1.65  318 |  +20.68  344 |  Rice
 289  Meghan Andersen           =  +3.21      289  |   +1.68  423 |   +1.53  355 |  +10.52  707 |  Fairfield
 290  Katie Collins             =  +3.21      311  |   +2.64  144 |   +0.57  996 |  +10.28  715 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ny'Ceara Pryor            =  +3.20      348  |   +1.81  368 |   +1.39  419 |  +14.98  516 |  St. John's (NY)
 292  Ayanna-Sarai Darrington   =  +3.19      165  |   +1.93  316 |   +1.26  475 |  +30.20  131 |  Arizona St.
 293  Mecailin Marshall         =  +3.18      219  |   +1.40  526 |   +1.79  263 |  +18.10  415 |  Colorado
 294  Lola Donez                =  +3.17      246  |   +0.72  927 |   +2.45   90 |  +15.94  487 |  Fresno St.
 295  Hope Hassmann             =  +3.17      246  |   +2.22  239 |   +0.95  665 |  +17.41  438 |  Idaho
 296  Keziah Lofton             =  +3.16       99  |   +1.04  722 |   +2.11  158 |  +46.54   10 |  Oklahoma
 297  Rachel Thatcher           =  +3.16      315  |   +2.19  243 |   +0.96  659 |  +10.52  706 |  Penn
 298  Fliss Henderson           =  +3.15      295  |   +1.55  456 |   +1.60  329 |   +7.61  871 |  Columbia
 299  Macie Arzner              =  +3.15      174  |   +1.68  421 |   +1.47  386 |  +30.67  119 |  Pittsburgh
 300  Olivia Jones              =  +3.14      378  |   +2.39  194 |   +0.75  833 |   +6.99  918 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Shania James              =  +3.13      326  |   +1.00  745 |   +2.13  148 |  +10.91  686 |  SMU
 302  Adaline Sheplee           =  +3.13      286  |   +2.45  181 |   +0.68  887 |  +16.97  456 |  Wisconsin
 303  Kelsey Joens              =  +3.11      310  |   +1.55  461 |   +1.57  341 |   +4.64 1092 |  Villanova
 304  Logan Nissley             =  +3.11      144  |   +2.23  236 |   +0.88  716 |  +31.73  107 |  Nebraska
 305  Cali Smallwood            =  +3.11      165  |   +2.65  142 |   +0.46 1100 |  +27.22  186 |  Mississippi St.
 306  Jasmine Brown-Hagger      =  +3.11      193  |   +2.29  219 |   +0.82  772 |  +34.46   71 |  Illinois
 307  Hannah Chicken            =  +3.10      273  |   +1.21  625 |   +1.89  226 |  +18.46  403 |  Illinois St.
 308  Saniyah Craig             =  +3.09      293  |   +1.85  347 |   +1.24  495 |  +11.12  676 |  Temple
 309  Pania Davis               =  +3.08      117  |   +2.27  227 |   +0.81  776 |  +36.64   54 |  Southern California
 310  Fatmata Janneh            =  +3.07      244  |   +2.17  248 |   +0.91  695 |  +26.28  213 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Marya Boiko               =  +3.07      111  |   +1.20  629 |   +1.88  235 |  +33.94   78 |  Maryland
 312  Erica Gribble             =  +3.07       92  |   +2.22  238 |   +0.85  743 |  +33.39   85 |  Virginia
 313  Shannon Dowell            =  +3.07      281  |   +1.88  339 |   +1.19  521 |  +20.37  355 |  California
 314  Jana El Alfy              =  +3.06      129  |   +1.30  581 |   +1.75  277 |  +21.18  332 |  UConn
 315  Milan Brown               =  +3.04      320  |   +0.11 1420 |   +2.93   39 |  +15.11  512 |  Georgia
 316  Ciara Byars               =  +3.04       89  |   +1.80  371 |   +1.24  496 |  +47.10    9 |  Michigan
 317  Taylor Barbot             =  +3.02      297  |   +2.30  217 |   +0.73  845 |  +26.66  200 |  Pittsburgh
 318  Albina Syla               =  +3.02      212  |   +1.75  395 |   +1.28  470 |  +25.61  223 |  California
 319  Mya Babbitt               =  +3.02      259  |   +2.27  226 |   +0.75  824 |  +19.84  368 |  Iowa St.
 320  Ariyana Cradle            =  +3.02      198  |   +1.29  586 |   +1.72  293 |  +28.57  157 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Anya McKenzie             =  +3.01      159  |   +1.82  364 |   +1.19  525 |  +19.39  379 |  New Hampshire
 322  Cassie Gallagher          =  +3.01      288  |   +2.25  231 |   +0.76  818 |   +5.45 1022 |  Marshall
 323  Arisa Ihara               =  +3.00      298  |   +2.34  212 |   +0.66  903 |  +16.52  464 |  Richmond
 324  Isi Etute                 =  +2.98      200  |   +1.79  376 |   +1.19  523 |  +30.72  118 |  Texas
 325  Nevaeh Thomas             =  +2.98      319  |   +2.08  278 |   +0.90  700 |  +16.67  461 |  Illinois St.
 326  Clare Coyle               =  +2.97      328  |   +1.23  619 |   +1.74  283 |  +13.14  588 |  Furman
 327  Anete Adler               =  +2.95      106  |   +1.92  324 |   +1.03  619 |  +27.08  190 |  Colorado
 328  Lili Krasovec             =  +2.95      284  |   +0.80  869 |   +2.15  143 |  +25.68  221 |  Butler
 329  Lay Fantroy               =  +2.95      270  |   +1.16  655 |   +1.79  261 |  +23.23  277 |  Texas St.
 330  Josephine Fontana         =  +2.94      264  |   +1.82  359 |   +1.12  566 |  +18.08  416 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Stailee Heard             =  +2.94      340  |   +2.39  195 |   +0.55 1008 |  +21.19  331 |  Oklahoma St.
 332  Samantha Voll             =  +2.94      195  |   +1.45  509 |   +1.49  378 |  +10.40  711 |  St. Thomas (MN)
 333  Addison Deal              =  +2.93      295  |   +3.19   89 |   -0.27 1869 |  +17.37  440 |  Wisconsin
 334  Zennia Thomas             =  +2.92      243  |   +2.24  233 |   +0.68  880 |  +23.24  275 |  Rutgers
 335  Ky'She Lunan              =  +2.91      298  |   +0.97  756 |   +1.93  216 |  +15.24  508 |  NC State
 336  Aiyana Mitchell           =  +2.90      223  |   +1.51  487 |   +1.39  416 |  +28.16  166 |  Vanderbilt
 337  Shay Bollin               =  +2.90      200  |   +1.64  438 |   +1.26  479 |  +21.11  334 |  Wisconsin
 338  Zoe Borter                =  +2.89      246  |   +1.20  627 |   +1.69  299 |  +14.03  555 |  UC Santa Barbara
 339  Milena Lund               =  +2.89      151  |   +1.84  354 |   +1.05  607 |  +19.15  388 |  UMass Lowell
 340  Amber Tretter             =  +2.89      196  |   +0.91  796 |   +1.99  200 |  +22.29  300 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Katie Fiso                =  +2.89      407  |   +3.88   46 |   -0.99 2535 |  +13.61  572 |  Oregon
 342  Kaylah Turner             =  +2.88      303  |   +2.76  134 |   +0.13 1437 |  +10.02  729 |  Temple
 343  Phoenix Stotijn           =  +2.87      259  |   +1.07  707 |   +1.80  257 |  +14.68  533 |  Auburn
 344  Jill Jekot                =  +2.86      263  |   +2.15  256 |   +0.72  853 |   +1.81 1329 |  Saint Joseph's
 345  Rhyan Mogel               =  +2.86      217  |   +1.02  735 |   +1.85  244 |  +15.99  484 |  Portland
 346  Mailien Rolf              =  +2.86      306  |   +1.63  440 |   +1.24  498 |  +10.60  703 |  SMU
 347  Zoe Best                  =  +2.86      277  |   +0.97  757 |   +1.89  228 |   +4.10 1137 |  Charlotte
 348  Grace McCallop            =  +2.85      199  |   +0.90  802 |   +1.96  207 |  +21.64  318 |  Arkansas
 349  Taylor Barnes             =  +2.85      320  |   +1.59  446 |   +1.26  476 |  +20.65  346 |  California
 350  Gigi Bower                =  +2.85      123  |   +1.55  459 |   +1.30  458 |  +13.93  558 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jacey Boesel              =  +2.84      174  |   +1.29  589 |   +1.55  348 |  +19.24  384 |  Idaho
 352  EJ Bender                 =  +2.84      168  |   +2.79  131 |   +0.05 1519 |   +9.12  787 |  Villanova
 353  Nevaeh Foster             =  +2.83      276  |   +1.51  491 |   +1.33  448 |  +11.17  674 |  UIC
 354  Khady Leye                =  +2.83      287  |   +3.80   49 |   -0.96 2517 |  +12.83  604 |  NC State
 355  Savannah Henderson        =  +2.83      254  |   +2.65  143 |   +0.18 1371 |  +19.51  375 |  Florida St.
 356  Aga Makurat               =  +2.81      321  |   +1.83  356 |   +0.98  647 |  +16.47  466 |  Florida St.
 357  Kyndal Walker             =  +2.81      143  |   +1.49  495 |   +1.32  449 |   +6.41  957 |  Georgia Tech
 358  Lauren Olsen              =  +2.79      294  |   +2.91  114 |   -0.12 1704 |  +11.55  653 |  California Baptist
 359  Aneisha Scott             =  +2.78      350  |   +2.56  164 |   +0.23 1313 |  +14.64  535 |  Richmond
 360  Emma Broliron             =  +2.78      145  |   +0.71  940 |   +2.07  174 |  +29.47  143 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Adeang Ring               =  +2.77      174  |   +1.69  416 |   +1.08  589 |  +15.86  489 |  Virginia
 362  Delaney Gibb              =  +2.77      298  |   +2.13  266 |   +0.64  921 |  +18.57  398 |  BYU
 363  Natassja Kolff            =  +2.76       83  |   +1.07  699 |   +1.69  301 |  +39.13   37 |  Rutgers
 364  Saniya Burks              =  +2.76      314  |   +1.68  420 |   +1.08  588 |  +22.20  302 |  Texas St.
 365  Candy Edokpaigbe          =  +2.75      317  |   +1.05  715 |   +1.70  297 |  +11.91  642 |  San Francisco
 366  Journey Houston           =  +2.75      209  |   +2.15  253 |   +0.60  961 |  +20.32  356 |  Iowa
 367  Halle Vice                =  +2.74       98  |   +1.26  604 |   +1.49  379 |  +25.92  216 |  Marquette
 368  Mafalda Monteiro          =  +2.74      174  |   +0.77  889 |   +1.97  204 |  +13.01  594 |  Bowling Green
 369  Emily Fisher              =  +2.74      150  |   +0.71  939 |   +2.02  188 |  +31.29  110 |  Nebraska
 370  Maya Foz                  =  +2.74      267  |   +1.52  478 |   +1.22  511 |   +9.41  770 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Evalyse Cole              =  +2.72      259  |   +0.63 1003 |   +2.08  168 |   +5.20 1045 |  Toledo
 372  Bonnie Deas               =  +2.70      219  |   +0.82  855 |   +1.88  229 |  +23.95  260 |  UCLA
 373  Mary Ashley Stevenson     =  +2.69      298  |   +0.93  775 |   +1.76  271 |   +8.22  832 |  Columbia
 374  Aurora Sørbye             =  +2.69      287  |   +2.41  188 |   +0.27 1261 |  +13.66  569 |  Wake Forest
 375  Laura Williams            =  +2.69      154  |   +0.86  823 |   +1.82  252 |  +27.72  176 |  Southern California
 376  Bree Robinson             =  +2.69      365  |   +0.56 1054 |   +2.13  151 |   +9.79  748 |  James Madison
 377  Lilly Williams            =  +2.68      116  |   +1.64  439 |   +1.05  613 |  +33.84   80 |  Michigan St.
 378  Kassie Ingram             =  +2.67      235  |   +0.72  930 |   +1.95  208 |   +7.47  883 |  Marshall
 379  Camdyn Nelson             =  +2.67      338  |   +2.40  191 |   +0.27 1260 |   +6.31  965 |  Northwestern
 380  Addison Bjorn             =  +2.67      160  |   +2.55  166 |   +0.12 1447 |  +32.69   92 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Zoey Ward                 =  +2.67      420  |   +2.15  255 |   +0.52 1030 |   +8.57  816 |  DePaul
 382  Jasmine Bascoe            =  +2.67      401  |   +2.14  258 |   +0.52 1032 |   +2.91 1229 |  Villanova
 383  Maysen Hill               =  +2.66      240  |   +2.09  276 |   +0.58  986 |  +28.57  158 |  Pittsburgh
 384  Natasa Tausova            =  +2.66      172  |   +1.86  344 |   +0.80  789 |  +17.15  448 |  San Francisco
 385  Ellie Brueggemann         =  +2.66      174  |   +3.18   93 |   -0.52 2125 |  +24.20  256 |  Oklahoma St.
 386  Sydney Benally            =  +2.66      288  |   +1.30  583 |   +1.36  430 |  +18.42  405 |  BYU
 387  Jhai Johnson              =  +2.65      192  |   +1.27  597 |   +1.38  423 |  +30.41  123 |  Vanderbilt
 388  Lourdes Da Silva Costa    =  +2.65      339  |   +0.80  873 |   +1.85  243 |   +9.21  782 |  George Mason
 389  Jocelyn Faison            =  +2.65      181  |   +0.83  845 |   +1.82  254 |  +21.01  338 |  Iowa
 390  Aaliyah Roberson          =  +2.64      277  |   +2.54  170 |   +0.10 1463 |  +26.29  212 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Sitaya Fagan              =  +2.64      149  |   +2.15  252 |   +0.49 1069 |  +32.46   98 |  Southern California
 392  LA Sneed                  =  +2.64      207  |   +2.73  136 |   -0.09 1674 |  +26.95  192 |  Oklahoma St.
 393  Mariam Traore             =  +2.63      121  |   +2.19  244 |   +0.45 1110 |  +26.45  208 |  BYU
 394  Lainey Spear              =  +2.63      180  |   +1.65  431 |   +0.98  648 |  +17.39  439 |  Portland
 395  Tori Schlagel             =  +2.63      263  |   +1.21  624 |   +1.42  403 |   +9.90  735 |  South Dakota
 396  Kaniya Boyd               =  +2.63      277  |   +0.95  766 |   +1.68  305 |  +14.80  526 |  Texas A&M
 397  Cyanne Coe                =  +2.63      222  |   +0.83  849 |   +1.80  258 |  +11.92  641 |  Fairfield
 398  Sophie Burrows            =  +2.62      208  |   +2.99  105 |   -0.37 1986 |  +16.55  463 |  North Carolina
 399  Maddyn Greenway           =  +2.62      172  |   +1.33  565 |   +1.29  462 |  +35.28   62 |  Kentucky
 400  Charnelle Hoof            =  +2.61      232  |   +0.52 1085 |   +2.09  164 |   +4.80 1078 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Addison Harris            =  +2.61      158  |   -0.08 1596 |   +2.69   66 |   +7.25  901 |  Montana St.
 402  Dakota Howard             =  +2.61      220  |   +0.45 1130 |   +2.16  141 |  +17.69  427 |  Georgia
 403  Jayda Brown               =  +2.61      211  |   -0.04 1565 |   +2.65   67 |  +24.87  236 |  Tulane
 404  Reychel Douglas           =  +2.61      152  |   +0.85  831 |   +1.76  275 |  +22.79  291 |  Rice
 405  Mataya Gayle              =  +2.61      308  |   +2.61  147 |   -0.00 1581 |   +9.01  795 |  Penn
 406  Grace Ezebilo             =  +2.61      365  |   +0.74  916 |   +1.87  238 |   +8.25  829 |  SMU
 407  Brooke Coffey             =  +2.61      103  |   +0.50 1104 |   +2.11  159 |  +41.67   27 |  Alabama
 408  Olivia Jones              =  +2.60      315  |   +1.68  419 |   +0.92  679 |  +25.05  234 |  Vanderbilt
 409  Saniyah King              =  +2.60      287  |   +0.13 1404 |   +2.48   87 |   +5.01 1057 |  Seton Hall
 410  Brynn McGaughy            =  +2.60      242  |   +1.80  375 |   +0.80  792 |  +25.82  217 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Aniah Alexis              =  +2.59      352  |   +0.71  936 |   +1.88  230 |  +16.16  476 |  Rice
 412  Destiny Agubata           =  +2.59      344  |   +2.61  148 |   -0.02 1594 |   +7.44  886 |  Georgetown
 413  Blessing Adebanjo         =  +2.59      173  |   +0.19 1338 |   +2.40   99 |  +19.84  367 |  Georgia
 414  Kambree Taylor            =  +2.59      217  |   +1.19  638 |   +1.40  412 |  +18.98  390 |  BYU
 415  Clarence Djuela           =  +2.59      100  |   +0.75  905 |   +1.84  247 |  +25.16  232 |  Georgetown
 416  Ahrray Young              =  +2.59      201  |   +0.84  835 |   +1.75  280 |   +9.62  760 |  UC Irvine
 417  Chrysta Narcisse          =  +2.59      288  |   +0.22 1317 |   +2.36  104 |  +12.47  619 |  Southern Miss.
 418  Ally Sweeney              =  +2.58      376  |   +2.57  160 |   +0.02 1553 |  +13.72  567 |  Richmond
 419  Riley Makalusky           =  +2.57      168  |   +1.44  512 |   +1.13  563 |  +26.14  214 |  Tennessee
 420  Aliyahna Morris           =  +2.57      285  |   +1.59  445 |   +0.98  651 |   +6.45  953 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Alisa Williams            =  +2.56      182  |   +1.71  408 |   +0.85  742 |  +24.40  250 |  Indiana
 422  Ines Goryanova            =  +2.56      169  |   +1.96  309 |   +0.60  967 |  +34.75   66 |  Baylor
 423  Sophie Glancey            =  +2.56      276  |   +2.74  135 |   -0.19 1777 |   +9.84  742 |  Santa Clara
 424  Niamya Holloway           =  +2.55      210  |   +0.18 1356 |   +2.38  102 |   +8.89  801 |  Creighton
 425  Maggie Mendelson          =  +2.55      240  |   -0.03 1551 |   +2.58   75 |   +7.25  902 |  Pepperdine
 426  Shailyn Pinkney           =  +2.55      117  |   +0.90  803 |   +1.65  317 |  +13.78  565 |  Seton Hall
 427  Callin Hake               =  +2.55      264  |   +0.99  748 |   +1.56  343 |  +20.92  339 |  Oklahoma St.
 428  Ines Noguero              =  +2.54      241  |   +1.73  400 |   +0.82  774 |   +7.75  862 |  Georgia Tech
 429  Ja'Kyah Smith             =  +2.54      248  |   +0.76  898 |   +1.78  266 |  +22.82  288 |  Tulane
 430  Maya Hernandez            =  +2.54      267  |   +1.48  498 |   +1.06  603 |  +10.41  710 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Mia Moore                 =  +2.54      318  |   +1.01  738 |   +1.52  360 |  +17.18  447 |  Clemson
 432  Gracie Grzesk             =  +2.53      175  |   +2.81  128 |   -0.28 1881 |  +10.27  716 |  Green Bay
 433  Bralyah Miller            =  +2.53       92  |   +1.91  326 |   +0.61  945 |  +21.28  327 |  North Texas
 434  Tayla Thomas              =  +2.51      182  |   +1.87  342 |   +0.64  916 |  +23.20  278 |  Minnesota
 435  Ana Pinheiro              =  +2.51      205  |   +1.51  481 |   +1.00  634 |  +18.19  413 |  Idaho
 436  Reniya Kelly              =  +2.50      292  |   +1.83  357 |   +0.67  890 |  +10.25  717 |  North Carolina
 437  Alyssa Ervin              =  +2.50      332  |   +1.82  363 |   +0.68  879 |  +12.39  622 |  Furman
 438  Olivia Anderson           =  +2.49      139  |   +0.59 1031 |   +1.90  224 |  +18.68  396 |  UC Santa Barbara
 439  Amayah Garcia             =  +2.48      194  |   +1.84  353 |   +0.64  917 |  +25.17  231 |  Washington
 440  Vittoria Blasigh          =  +2.48      450  |   +2.13  265 |   +0.35 1188 |  +11.18  673 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Amiya Joyner              =  +2.48      191  |   +1.97  308 |   +0.51 1047 |  +28.66  156 |  Louisville
 442  Rhema Collins             =  +2.48      193  |   +1.71  407 |   +0.77  810 |  +16.05  480 |  Texas Tech
 443  Alancia Ramsey            =  +2.48      251  |   +1.69  413 |   +0.78  801 |  +25.48  227 |  Pittsburgh
 444  Bella Flemings            =  +2.47      193  |   +1.47  499 |   +0.99  638 |  +15.80  491 |  Duke
 445  Emily McDonald            =  +2.47      168  |   +2.29  221 |   +0.18 1375 |  +33.84   82 |  Kentucky
 446  Emilee Skinner            =  +2.46      163  |   +1.18  641 |   +1.29  463 |  +17.26  441 |  Duke
 447  Chloe Sotell              =  +2.46       95  |   +1.54  464 |   +0.92  684 |  +35.17   63 |  Maryland
 448  Jadyn Donovan             =  +2.46       95  |   +0.58 1035 |   +1.88  231 |  +25.53  225 |  Duke
 449  Kayla Nelms               =  +2.46      176  |   +2.48  180 |   -0.02 1599 |  +31.18  112 |  Baylor
 450  Stefanie Ingram           =  +2.46      337  |   +1.82  361 |   +0.64  924 |  +12.00  637 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Shayla Smith              =  +2.46      306  |   +1.09  690 |   +1.37  424 |   +9.80  746 |  Temple
 452  Logyn Greer               =  +2.46      230  |   +1.10  680 |   +1.36  431 |  +16.03  481 |  Colorado
 453  Martina Anyango           =  +2.45      194  |   +1.71  406 |   +0.74  838 |  +17.08  453 |  Texas Tech
 454  Hailey Adams              =  +2.45      361  |   +0.01 1517 |   +2.44   92 |  +15.53  502 |  Rice
 455  Kimora Fields             =  +2.45      166  |   +1.33  566 |   +1.12  565 |  +24.21  253 |  Clemson
 456  Jamison Philip            =  +2.44      153  |   +0.65  984 |   +1.79  259 |   +8.68  811 |  Montana St.
 457  Gabby Grantham-Medley     =  +2.44      257  |   +2.50  177 |   -0.06 1637 |  +11.05  680 |  Duquesne
 458  Louann Battiston          =  +2.44      376  |   +0.19 1341 |   +2.25  121 |  +15.29  505 |  Rice
 459  Tiara Thompson            =  +2.44      154  |   +0.22 1322 |   +2.22  129 |  +17.81  425 |  UNCW
 460  Gracie Merkle             =  +2.43      195  |   +1.53  469 |   +0.90  702 |  +22.81  289 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Alicia Newell             =  +2.42      302  |   +1.53  471 |   +0.89  705 |   +5.95  986 |  George Washington
 462  Zania Socka-Nguemen       =  +2.42      259  |   +0.98  753 |   +1.44  393 |  +22.20  301 |  Indiana
 463  Maggie Warpus             =  +2.42      169  |   +0.68  967 |   +1.75  282 |  +10.66  698 |  Oregon St.
 464  Addy Brown                =  +2.42      229  |   +1.26  602 |   +1.15  547 |  +21.21  330 |  UCLA
 465  Lauren Whittaker          =  +2.42      319  |   +1.26  603 |   +1.16  541 |   +6.77  930 |  Gonzaga
 466  LaNae' Corbett            =  +2.42      200  |   +0.01 1516 |   +2.40   97 |   +8.98  797 |  Elon
 467  Mary Carter               =  +2.40      329  |   +1.52  480 |   +0.89  712 |  +10.19  720 |  Wake Forest
 468  Talexa Weeter             =  +2.40      152  |   +0.45 1132 |   +1.95  211 |  +27.45  183 |  Oklahoma St.
 469  Meadow Roland             =  +2.39      248  |   +1.34  556 |   +1.05  608 |   +2.54 1253 |  UNLV
 470  Kendall Bennett           =  +2.39      400  |   +1.69  414 |   +0.70  864 |   +1.83 1327 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Kylee Fox                 =  +2.38      249  |   +2.85  123 |   -0.47 2076 |  +10.61  702 |  Santa Clara
 472  Maya Anderson             =  +2.37      102  |   +0.29 1262 |   +2.09  166 |  +30.01  136 |  Ole Miss
 473  Dionna Gray               =  +2.37      157  |   -0.55 2071 |   +2.92   41 |  +12.96  599 |  Arizona
 474  Jailyn Banks              =  +2.36      231  |   +0.26 1285 |   +2.10  160 |  +14.41  545 |  Georgia
 475  Kierra Morrow             =  +2.36      200  |   +0.31 1241 |   +2.05  181 |   +6.74  932 |  Elon
 476  Grace Kingery             =  +2.35      364  |   +1.07  703 |   +1.28  465 |   -1.93 1637 |  Ball St.
 477  Tiffany Barbosa           =  +2.35      113  |   +2.03  291 |   +0.32 1222 |  +22.38  298 |  Portland
 478  Emily McElmurry           =  +2.35      238  |   +1.75  391 |   +0.60  965 |   +6.55  944 |  Eastern Wash.
 479  Maia Jones                =  +2.35      250  |   +3.24   85 |   -0.89 2444 |  +10.21  718 |  Santa Clara
 480  Johanna Potter            =  +2.34      191  |   +0.03 1507 |   +2.32  113 |  +10.84  693 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Skylar Forbes             =  +2.34      286  |   +1.74  396 |   +0.59  971 |  +15.01  513 |  West Virginia
 482  Alicia Courthiau          =  +2.33      288  |   +2.03  290 |   +0.30 1242 |  +14.85  523 |  Wisconsin
 483  Jillian Huerter           =  +2.33      235  |   +1.51  488 |   +0.82  767 |   +9.37  771 |  Fairfield
 484  Leah Harmon               =  +2.32      226  |   +1.51  484 |   +0.81  785 |  +21.74  312 |  Minnesota
 485  Jaeden Pratt              =  +2.32      217  |   +1.21  623 |   +1.11  573 |  +18.54  399 |  Illinois St.
 486  Morgan Stewart            =  +2.31      279  |   +1.85  352 |   +0.47 1093 |  +17.20  445 |  Florida St.
 487  Danielle Osho             =  +2.31      263  |   +1.13  665 |   +1.19  524 |  +12.35  623 |  Auburn
 488  Dora Toman                =  +2.31      254  |   +1.35  550 |   +0.96  661 |  +17.45  437 |  Tulsa
 489  Zawadi Ogot               =  +2.30      205  |   +0.63 1006 |   +1.67  309 |  +15.20  509 |  Fresno St.
 490  Mekhia Chase              =  +2.29      269  |   +1.91  329 |   +0.39 1170 |  +13.07  590 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Aina Cargol               =  +2.29      329  |   +0.61 1017 |   +1.68  303 |  +11.36  662 |  San Francisco
 492  Alexa Kinas               =  +2.29      329  |   +0.67  972 |   +1.62  325 |  +16.84  458 |  Tulsa
 493  Deb Okechukwu             =  +2.29       95  |   +1.57  453 |   +0.72  849 |  +19.96  365 |  Stony Brook
 494  Evelina Otto              =  +2.28      158  |   +1.80  373 |   +0.48 1072 |  +19.28  383 |  Utah
 495  Dyani Ananiev             =  +2.28      196  |   +1.18  639 |   +1.10  577 |  +13.35  579 |  Portland
 496  Dally Moreno              =  +2.28      125  |   +1.25  607 |   +1.03  623 |  +12.20  627 |  Howard
 497  Delanie Hill              =  +2.28      307  |   +2.23  234 |   +0.05 1522 |   +9.86  739 |  Rhode Island
 498  Madalena Amaro            =  +2.28      323  |   +0.36 1202 |   +1.91  223 |  +10.16  722 |  Monmouth
 499  Sintija Aukštikalnytė     =  +2.27      165  |   +1.67  426 |   +0.60  954 |  +17.68  429 |  Virginia
 500  Payton Hull               =  +2.26      210  |   +1.24  615 |   +1.02  624 |  +14.84  524 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Aryss Macktoon            =  +2.25      158  |   +0.85  834 |   +1.41  408 |  +22.49  295 |  Mississippi St.
 502  Raina Tomasicka           =  +2.25      240  |   +0.36 1206 |   +1.89  225 |  +12.77  606 |  New Mexico St.
 503  Gabby Spink               =  +2.25      184  |   +0.51 1093 |   +1.73  289 |  +13.04  591 |  Saint Louis
 504  Ksenija Scepanovic        =  +2.24      303  |   +0.47 1120 |   +1.78  267 |   +5.27 1038 |  Seton Hall
 505  Aniah Smith               =  +2.24      179  |   +2.56  162 |   -0.32 1928 |   +2.21 1286 |  Jacksonville
 506  Madison O'Connor          =  +2.23      124  |   +0.28 1270 |   +1.95  210 |   +8.51  818 |  Montana St.
 507  Peyton Gerdes             =  +2.23      308  |   +0.91  788 |   +1.32  451 |  +11.66  650 |  High Point
 508  Leah Brooks               =  +2.23      144  |   +0.48 1113 |   +1.75  281 |  +32.63   93 |  Alabama
 509  Grace Oliver              =  +2.22      272  |   +1.55  458 |   +0.67  895 |   +7.36  893 |  Boston College
 510  Aubrey Beckham            =  +2.22      244  |   +0.13 1401 |   +2.08  169 |  +17.24  444 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Ja'Quoia Jones-Brown      =  +2.22      203  |   +1.34  557 |   +0.87  725 |  +13.78  564 |  James Madison
 512  Sophie Swanson            =  +2.21      305  |   +2.36  202 |   -0.15 1738 |   +4.31 1114 |  Dayton
 513  Khyala Ngodu              =  +2.21      237  |   +0.56 1052 |   +1.65  319 |  +15.67  495 |  West Virginia
 514  Olivia Tucker             =  +2.21       93  |   +1.30  582 |   +0.90  699 |  +27.65  178 |  St. John's (NY)
 515  Tanja Valancic            =  +2.20      272  |   +1.54  466 |   +0.66  897 |   -0.47 1516 |  Washington St.
 516  Caliyah DeVillasee        =  +2.20      327  |   +1.51  483 |   +0.69  872 |   +6.34  963 |  Cincinnati
 517  Crystal Henderson         =  +2.20      329  |   +1.57  452 |   +0.63  932 |  +20.70  343 |  Texas St.
 518  Kennedy Austin            =  +2.20      255  |   +1.44  511 |   +0.75  826 |  +11.68  649 |  UMBC
 519  Olivia Hamlin             =  +2.19      329  |   +2.23  235 |   -0.04 1620 |  +16.40  471 |  BYU
 520  Doneelah Washington       =  +2.19      212  |   +0.93  774 |   +1.26  481 |  +21.74  311 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Mariah Clayton            =  +2.19      258  |   +1.77  388 |   +0.42 1138 |  +13.15  587 |  Southern Miss.
 522  Breona Hurd               =  +2.18      312  |   +1.98  303 |   +0.20 1345 |   +9.63  757 |  Virginia
 523  S'Mya Nichols             =  +2.18      317  |   +1.31  578 |   +0.88  721 |   +9.64  756 |  Kansas
 524  Jaylah Lampley            =  +2.18      344  |   +1.08  692 |   +1.10  579 |  +18.50  400 |  Rutgers
 525  Izzie Harms               =  +2.17      103  |   +0.43 1153 |   +1.74  285 |  +16.16  478 |  Boise St.
 526  Hila Karsh                =  +2.17      158  |   +1.49  494 |   +0.68  884 |  +12.61  612 |  Xavier
 527  Nylah Wilson              =  +2.17      151  |   +0.92  783 |   +1.25  488 |  +18.98  391 |  West Virginia
 528  Jess Ross                 =  +2.16      228  |   +1.25  610 |   +0.91  691 |   +2.76 1236 |  Massachusetts
 529  Jalynn Bristow            =  +2.15      310  |   +0.15 1386 |   +2.00  194 |  +12.88  603 |  Texas Tech
 530  Kailyn Fields             =  +2.15      233  |   +1.04  721 |   +1.11  569 |   +4.29 1117 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Natalia Chavez            =  +2.14      117  |   +1.56  455 |   +0.58  984 |  +18.14  414 |  Abilene Christian
 532  Ayanna Patterson          =  +2.14       84  |   +1.55  460 |   +0.59  972 |  +43.07   22 |  Kentucky
 533  Thalia Shepard            =  +2.14      230  |   +0.02 1513 |   +2.12  157 |   +1.96 1313 |  Towson
 534  Rylee Little              =  +2.13      189  |   +1.41  522 |   +0.72  851 |  +20.91  340 |  Utah
 535  Marley Washenitz          =  +2.13      194  |   +1.99  302 |   +0.14 1418 |   +4.69 1085 |  UNLV
 536  Johnea Donahue            =  +2.12      340  |   +2.48  179 |   -0.36 1966 |   +6.71  935 |  Georgetown
 537  Divine Dibula             =  +2.12      252  |   +1.43  518 |   +0.69  874 |   +9.74  751 |  Monmouth
 538  Rachael Okokoh            =  +2.12      142  |   -0.23 1753 |   +2.35  110 |  +25.75  218 |  Ole Miss
 539  Carter McCray             =  +2.11      103  |   +1.03  727 |   +1.08  585 |  +33.35   86 |  Michigan St.
 540  Brooke Moore              =  +2.11      160  |   +0.86  821 |   +1.25  489 |  +20.08  362 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Allie Turner              =  +2.11      387  |   +0.76  899 |   +1.35  435 |   +5.29 1035 |  Gonzaga
 542  Nyadieng Yiech            =  +2.10      340  |   +1.39  531 |   +0.72  854 |   +6.73  933 |  Grand Canyon
 543  Jasia Ross                =  +2.10      130  |   -0.18 1696 |   +2.28  117 |  +18.30  409 |  Austin Peay
 544  Emma Troxell              =  +2.10      140  |   +1.18  640 |   +0.92  680 |  +17.09  452 |  Abilene Christian
 545  Alexia Bujold             =  +2.10      304  |   +1.20  628 |   +0.90  701 |   +7.40  888 |  UAlbany
 546  Leia Edwards              =  +2.10      207  |   +1.54  462 |   +0.55 1005 |   +1.07 1389 |  Lehigh
 547  Eve Alexander             =  +2.09      143  |   +0.92  782 |   +1.17  538 |   +7.51  879 |  FGCU
 548  Laniah Wills              =  +2.09      170  |   +2.61  150 |   -0.52 2123 |  +23.94  261 |  Butler
 549  Natalie Wetzel            =  +2.09      170  |   +1.55  457 |   +0.53 1019 |  +26.47  206 |  Miami (FL)
 550  Alisha Peavy              =  +2.09      252  |   +0.86  827 |   +1.23  505 |  +17.46  436 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Maddie Cox                =  +2.08       90  |   +0.57 1047 |   +1.51  363 |  +24.13  257 |  NC State
 552  Sharni Reisinger          =  +2.08      224  |   +0.41 1169 |   +1.68  307 |   +8.07  838 |  Davidson
 553  Leah Philpotts            =  +2.08      198  |   -0.80 2299 |   +2.88   47 |  +10.67  697 |  Stony Brook
 554  Elisabeth Aegisdottir     =  +2.08      182  |   +0.95  765 |   +1.13  564 |   +2.71 1242 |  Liberty
 555  Safi Kolliegbo            =  +2.07      253  |   +1.36  545 |   +0.70  862 |   +3.61 1178 |  Delaware
 556  Journee Hampton           =  +2.06      212  |   +1.17  649 |   +0.89  707 |   +6.32  964 |  UT Arlington
 557  Kendall Puryear           =  +2.06      277  |   +0.80  867 |   +1.26  482 |  +10.12  723 |  South Fla.
 558  Heidi Williams            =  +2.06      286  |   +0.91  793 |   +1.15  550 |  +10.39  712 |  UMBC
 559  Ashley Knox               =  +2.06       89  |   +1.60  443 |   +0.45 1105 |  +21.25  328 |  Auburn
 560  Kaety L'Amoreaux          =  +2.05      336  |   +1.60  444 |   +0.45 1108 |   +7.55  877 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tutu Clayton              =  +2.05      295  |   +1.12  668 |   +0.93  677 |   +9.33  773 |  UIC
 562  Mary-Anna Asare           =  +2.05      383  |   +2.11  271 |   -0.06 1642 |   +8.70  810 |  Virginia
 563  Mayenabasi Akpan          =  +2.05       85  |   +1.92  320 |   +0.13 1436 |  +16.41  469 |  San Diego St.
 564  Koko Akridge              =  +2.05      357  |   -0.01 1539 |   +2.06  178 |   +7.61  872 |  Sacramento St.
 565  Ashanti Fox               =  +2.04      295  |   +1.52  474 |   +0.52 1036 |   +3.86 1154 |  Elon
 566  Channah Gannon            =  +2.04      148  |   +0.28 1267 |   +1.76  276 |   -3.28 1730 |  Southern Ind.
 567  Gina Davorija             =  +2.04      312  |   +3.60   59 |   -1.57 2869 |   +9.87  736 |  DePaul
 568  Kamora Pruitt             =  +2.03      201  |   +0.28 1271 |   +1.75  279 |  +12.20  626 |  NC State
 569  Adja Kane                 =  +2.03      327  |   +1.52  476 |   +0.51 1052 |   +9.26  779 |  SMU
 570  Raegan McCowan            =  +2.03      381  |   +2.52  172 |   -0.49 2101 |  +14.39  546 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Dani Carnegie             =  +2.02      286  |   +1.37  543 |   +0.65  906 |  +17.80  426 |  Iowa
 572  Brittani Wells            =  +2.02      311  |   +1.27  600 |   +0.76  816 |  +14.70  532 |  Louisiana Tech
 573  Adora Nwude               =  +2.01      179  |   +0.48 1112 |   +1.53  356 |  +13.00  596 |  Wake Forest
 574  Kristina Ouimette         =  +2.01      221  |   +2.14  257 |   -0.13 1722 |   +5.79  998 |  Green Bay
 575  Laura Vilcinskas          =  +2.00      129  |   +1.82  365 |   +0.18 1372 |  +33.50   84 |  TCU
 576  Blair Baugus              =  +1.99      348  |   +0.33 1225 |   +1.67  313 |   +6.10  980 |  Middle Tenn.
 577  Yu Han Lin                =  +1.98      296  |   +1.51  486 |   +0.47 1087 |   +1.93 1318 |  Marquette
 578  Júlia Garcia Roig         =  +1.98      283  |   +0.48 1115 |   +1.50  367 |   +6.50  948 |  Drexel
 579  Brooklynn Haywood         =  +1.98      249  |   +1.85  349 |   +0.13 1431 |  +13.97  557 |  Oregon
 580  Alice Veilleux            =  +1.98      319  |   +1.47  501 |   +0.51 1049 |   +2.17 1290 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Tootie Lockett            =  +1.97      229  |   +1.09  689 |   +0.89  711 |  +18.04  418 |  Mississippi St.
 582  Alyssa Jackson            =  +1.97      208  |   +1.14  660 |   +0.83  755 |   +9.08  792 |  San Diego St.
 583  Breanna Williams          =  +1.97      164  |   +2.27  224 |   -0.31 1911 |  +10.96  684 |  Arizona
 584  Averie Lower              =  +1.96      165  |   +1.09  685 |   +0.87  727 |  +24.81  237 |  Arizona St.
 585  Martina Borrellas         =  +1.96      252  |   +1.57  451 |   +0.39 1163 |   +9.94  733 |  Rhode Island
 586  Knisha Godfrey            =  +1.95      153  |   +0.77  888 |   +1.18  531 |  +26.63  202 |  Ole Miss
 587  Jianna Morris             =  +1.95      346  |   +2.40  190 |   -0.45 2056 |  +12.59  614 |  Arkansas
 588  Jamisyn Stinson           =  +1.95      205  |   +1.77  386 |   +0.17 1379 |   +4.13 1132 |  North Florida
 589  Daniela López             =  +1.94      246  |   +0.20 1328 |   +1.74  286 |   +6.18  976 |  ETSU
 590  Katie Vasecka             =  +1.94      253  |   +2.18  247 |   -0.24 1841 |   +2.54 1252 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Clare Valentine           =  +1.94      245  |   +0.38 1187 |   +1.56  345 |   +7.29  898 |  Idaho St.
 592  Kejia Ran                 =  +1.93      181  |   +0.26 1289 |   +1.68  308 |  +12.68  610 |  Xavier
 593  Amaya Stewart             =  +1.93      242  |   +1.64  437 |   +0.29 1251 |   +9.70  754 |  Rhode Island
 594  Addison Carr              =  +1.93      118  |   +1.05  718 |   +0.88  714 |  +26.81  197 |  Texas St.
 595  Abigail Wright            =  +1.93      350  |   +1.04  724 |   +0.89  708 |   +5.08 1052 |  Harvard
 596  Tateyoina Harris          =  +1.93      204  |   +1.34  554 |   +0.58  981 |   +4.82 1073 |  Coastal Carolina
 597  Lani Smallwood            =  +1.93      115  |   +0.70  948 |   +1.23  504 |  +25.30  228 |  Mississippi St.
 598  Ella Weaver               =  +1.93      282  |   +0.54 1075 |   +1.39  417 |   +3.63 1176 |  Toledo
 599  McKenzie Mathurin         =  +1.92      352  |   +3.02  104 |   -1.10 2611 |   +9.09  790 |  Missouri
 600  Jordan Hunter             =  +1.92      267  |   +1.15  658 |   +0.77  806 |   +3.85 1155 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Florence Dallow           =  +1.92      144  |   +0.58 1038 |   +1.34  442 |  +17.82  423 |  Portland
 602  Sa'Myah Smith             =  +1.91      231  |   +1.43  515 |   +0.48 1073 |  +22.95  284 |  Oklahoma
 603  Madison Naro              =  +1.91      236  |   +0.77  892 |   +1.14  558 |  +11.53  654 |  UC Santa Barbara
 604  Khia Miller               =  +1.90      356  |   +1.82  362 |   +0.08 1488 |   +7.19  907 |  Georgetown
 605  Gianna Smith              =  +1.90       98  |   +1.39  532 |   +0.52 1043 |  +21.68  316 |  Colorado St.
 606  Allison Heathcock         =  +1.89      257  |   +0.10 1431 |   +1.79  260 |   +5.38 1030 |  Creighton
 607  GiGi Battle               =  +1.89      160  |   +1.70  412 |   +0.19 1357 |  +25.04  235 |  Indiana
 608  Brooke Zartman            =  +1.89      137  |   -0.11 1631 |   +2.01  193 |  +23.14  281 |  Miami (OH)
 609  Emma Briggs               =  +1.89      303  |   +0.70  944 |   +1.19  527 |  +12.81  605 |  Furman
 610  Eva Ruse                  =  +1.89      280  |   +2.21  242 |   -0.32 1924 |   +6.56  943 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Taylee Chirrick           =  +1.89      207  |   +0.55 1060 |   +1.34  443 |   +3.21 1208 |  Montana St.
 612  Molly Lavin               =  +1.89      216  |   +0.94  772 |   +0.95  671 |   +8.06  839 |  Drexel
 613  London Weaver             =  +1.89      153  |   +0.34 1216 |   +1.54  351 |  +15.66  497 |  Chattanooga
 614  Ayanna Franks             =  +1.88      279  |   +1.33  563 |   +0.55 1009 |   +2.04 1305 |  Massachusetts
 615  MacKenzie Givens          =  +1.88      271  |   +1.93  313 |   -0.06 1633 |   +3.69 1168 |  Marquette
 616  Lauryn Madsen             =  +1.87      204  |   +0.83  847 |   +1.05  617 |   +6.36  959 |  UC Irvine
 617  Halli Poock               =  +1.87      326  |   +2.95  109 |   -1.08 2604 |   +9.03  794 |  Murray St.
 618  Taylor Young              =  +1.87      287  |   +1.87  340 |   -0.00 1583 |   +4.64 1093 |  Oregon St.
 619  Latazia Williamson        =  +1.86      239  |   +0.98  751 |   +0.88  715 |   +9.00  796 |  South Dakota
 620  Alli Zajac                =  +1.86      136  |   +1.93  317 |   -0.06 1644 |   -3.83 1776 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Emilija Dakic             =  +1.86      115  |   +0.89  810 |   +0.97  656 |  +22.39  297 |  Iowa St.
 622  Lilly Taulelei            =  +1.86      182  |   +0.71  941 |   +1.15  551 |  +17.63  432 |  Rice
 623  Rachel Wirts              =  +1.85       92  |   +0.44 1140 |   +1.42  405 |  +11.52  655 |  Villanova
 624  Tyreona Sibley            =  +1.85      187  |   +1.27  601 |   +0.59  979 |  +17.02  455 |  Georgia
 625  Divine Bourrage           =  +1.85       86  |   +0.82  852 |   +1.03  621 |  +37.56   47 |  Illinois
 626  Julianna LaMendola        =  +1.85      232  |   +1.49  493 |   +0.36 1184 |  +16.02  483 |  Miami (OH)
 627  Emma Risch                =  +1.85      228  |   +1.68  422 |   +0.17 1381 |  +14.56  538 |  Florida St.
 628  Anna Shreeve              =  +1.85      204  |   -0.58 2095 |   +2.43   94 |   +7.86  856 |  Utah Valley
 629  Marie Outlay              =  +1.85      288  |   +0.69  954 |   +1.16  546 |   +4.19 1126 |  Detroit Mercy
 630  Tabitha Betson            =  +1.85      194  |   +0.97  758 |   +0.88  720 |  +27.74  175 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Alexis Bordas             =  +1.84      103  |   +0.43 1150 |   +1.41  406 |  +27.09  189 |  West Virginia
 632  Alyssa Sand               =  +1.84      217  |   +0.63 1005 |   +1.22  508 |   +6.52  945 |  St. Thomas (MN)
 633  Libby Hutton              =  +1.84      269  |   +2.44  183 |   -0.60 2200 |   +4.76 1081 |  Boise St.
 634  Dymonique Maxie           =  +1.84      179  |   +1.09  684 |   +0.75  829 |   +7.90  852 |  UC San Diego
 635  Kayla King                =  +1.84      178  |   +0.90  804 |   +0.94  673 |  +15.91  488 |  Houston
 636  Ja'Kahla Craft            =  +1.84      351  |   +0.81  859 |   +1.02  627 |   +2.81 1233 |  Seton Hall
 637  Kate Hollifield           =  +1.83      219  |   +0.91  791 |   +0.92  685 |  +12.93  600 |  Western Caro.
 638  Ivana Krajina             =  +1.82      105  |   +0.33 1223 |   +1.49  377 |  +21.08  335 |  LMU (CA)
 639  Asani Ceaser              =  +1.82      205  |   +1.36  548 |   +0.46 1097 |   +6.08  981 |  Harvard
 640  Sarah Rambus              =  +1.82      270  |   +1.03  729 |   +0.79  797 |  +13.65  570 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Mallory Heyer             =  +1.82      319  |   +1.92  325 |   -0.10 1675 |  +14.16  554 |  Oregon
 642  Jaliya Davis              =  +1.82      328  |   +1.58  448 |   +0.24 1303 |  +10.18  721 |  Kansas
 643  Karina Bystry             =  +1.81      210  |   +0.74  913 |   +1.07  591 |  +21.83  307 |  Butler
 644  Whitley Rogers            =  +1.81      232  |   +1.92  322 |   -0.11 1688 |  +13.44  578 |  Arkansas
 645  Kaylinn Bethea            =  +1.81      198  |   +2.06  283 |   -0.25 1852 |   +0.43 1447 |  Saint Joseph's
 646  Eva Hamlil                =  +1.81      184  |   +0.90  800 |   +0.91  692 |  +11.93  640 |  New Mexico St.
 647  Marley Bell               =  +1.81      129  |   +1.84  355 |   -0.03 1609 |   +9.41  769 |  Bethune-Cookman
 648  Taylor Wilson             =  +1.81      291  |   +0.54 1064 |   +1.27  472 |   +4.90 1064 |  Army West Point
 649  Rebecca Donnelly          =  +1.80      249  |   +1.97  307 |   -0.17 1760 |   +4.67 1087 |  UC Davis
 650  Brilee Price              =  +1.80      125  |   +0.74  907 |   +1.05  606 |  +17.03  454 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Chelby Jordan             =  +1.80      299  |   +1.89  335 |   -0.09 1671 |   -5.22 1879 |  Belmont
 652  Juliann Woodard           =  +1.79      368  |   +0.37 1195 |   +1.42  402 |   +9.44  768 |  High Point
 653  Lauren Johnson            =  +1.79      227  |   -0.03 1559 |   +1.82  253 |   +5.02 1056 |  Utah Valley
 654  Ella Riggs                =  +1.79      132  |   +0.87  820 |   +0.92  683 |   -2.02 1646 |  Oakland
 655  Lala Woods                =  +1.79      171  |   +1.29  587 |   +0.49 1064 |   +6.99  917 |  Maine
 656  Abbey Schreacke           =  +1.79      160  |   +1.72  402 |   +0.06 1504 |  +13.48  574 |  Missouri
 657  Leyre Urdiain             =  +1.77       87  |   +0.86  829 |   +0.92  687 |  +25.74  219 |  Georgia Tech
 658  Mady Cartwright           =  +1.77      267  |   +0.78  883 |   +0.99  641 |  +16.32  474 |  Tulsa
 659  Caitlin Kramer            =  +1.77      300  |   +1.12  670 |   +0.65  907 |  +14.97  518 |  Colorado St.
 660  Allison Kaminski          =  +1.77       96  |   +1.57  450 |   +0.20 1350 |   -2.01 1642 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Sina Höllerl              =  +1.77      152  |   +1.07  701 |   +0.70  866 |  +28.19  165 |  Oklahoma
 662  Paloma Garcia Rosado      =  +1.77      199  |   +0.19 1340 |   +1.58  338 |   +2.81 1232 |  Hofstra
 663  Daejah Richmond           =  +1.77      261  |   +0.69  955 |   +1.08  590 |   +5.12 1048 |  Memphis
 664  Harissoum Coulibaly       =  +1.77      197  |   +1.25  608 |   +0.52 1035 |  +22.10  304 |  Tennessee
 665  Riley Weiss               =  +1.76      369  |   +1.98  304 |   -0.22 1814 |   +5.36 1034 |  Columbia
 666  Kinley Asp                =  +1.76      344  |   +1.71  410 |   +0.05 1514 |   +1.65 1343 |  Marquette
 667  Kyla Abraham              =  +1.76      127  |   +0.54 1071 |   +1.22  506 |  +29.55  139 |  Baylor
 668  Kaelyn Hamilton           =  +1.75      290  |   +2.04  289 |   -0.28 1887 |  +14.51  539 |  Houston
 669  Makena Christian          =  +1.75      120  |   +0.70  950 |   +1.05  612 |  +25.53  226 |  Minnesota
 670  Olivia Klanac             =  +1.75      232  |   +2.85  122 |   -1.10 2616 |   +3.44 1187 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Nyla Brooks               =  +1.75      362  |   +2.15  254 |   -0.40 2016 |   +8.95  798 |  North Carolina
 672  Riley Grohman             =  +1.75      156  |   +1.08  693 |   +0.66  900 |  +13.08  589 |  Abilene Christian
 673  Heather Baymon            =  +1.75      218  |   +1.67  425 |   +0.07 1495 |   +0.32 1460 |  Northern Colo.
 674  Ashlyn Rean               =  +1.74      239  |   +0.58 1033 |   +1.16  543 |  +12.74  608 |  Fresno St.
 675  Chloe Spreen              =  +1.74      135  |   +0.54 1074 |   +1.21  514 |  +16.40  470 |  Illinois St.
 676  Esmeralda Enriquez        =  +1.74      361  |   +1.37  538 |   +0.36 1180 |  +14.73  527 |  Houston
 677  Caitlyn Kramer            =  +1.74      285  |   +0.93  776 |   +0.81  782 |   +1.80 1331 |  Brown
 678  Julia Dalan               =  +1.74      172  |   +0.48 1114 |   +1.26  484 |  +15.27  507 |  Portland
 679  Lauryn Swann              =  +1.74      143  |   +0.23 1312 |   +1.51  366 |  +26.82  196 |  Rutgers
 680  Edessa Noyan              =  +1.73      121  |   +1.79  377 |   -0.06 1634 |  +30.79  116 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Maddy Skorupski           =  +1.72      320  |   +2.01  296 |   -0.28 1886 |   +3.75 1161 |  Green Bay
 682  Brianna McDermott         =  +1.72      193  |   +0.97  760 |   +0.75  827 |   +0.73 1420 |  Holy Cross
 683  Zoe Brooks                =  +1.72      222  |   +1.28  592 |   +0.44 1112 |  +11.21  670 |  NC State
 684  Kathy Kersaint            =  +1.72      300  |   +0.47 1118 |   +1.25  490 |   +7.87  855 |  Monmouth
 685  Alana Reddy               =  +1.72      218  |   +0.08 1451 |   +1.64  320 |   -0.37 1511 |  Lehigh
 686  Lily Zeinstra             =  +1.72      321  |   +1.38  534 |   +0.34 1206 |   -0.22 1498 |  FGCU
 687  Amy Terrian               =  +1.72      224  |   +0.19 1342 |   +1.53  358 |  +22.81  290 |  Michigan St.
 688  Hayleigh Breland          =  +1.72      331  |   +1.65  432 |   +0.06 1505 |  +10.10  725 |  Southern Miss.
 689  Mya Pauldo                =  +1.71      238  |   +0.04 1489 |   +1.67  312 |  +17.68  428 |  Rutgers
 690  Caya Smith                =  +1.71      257  |   +1.40  523 |   +0.30 1238 |  +23.77  263 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Ava Uhrich                =  +1.71      294  |   +1.19  632 |   +0.51 1048 |   +1.56 1351 |  Southern Utah
 692  Emma Schoen               =  +1.70      145  |   +1.73  397 |   -0.03 1607 |  +18.24  412 |  Richmond
 693  Savi Mi                   =  +1.69      166  |   +1.46  505 |   +0.24 1302 |  +13.22  584 |  San Francisco
 694  Skylar Jones              =  +1.69      209  |   +1.85  346 |   -0.16 1751 |  +24.49  246 |  Baylor
 695  Lydia Chatira             =  +1.69      375  |   +1.40  524 |   +0.29 1250 |   +4.80 1077 |  Harvard
 696  Aniya Hooker              =  +1.69      260  |   +2.13  262 |   -0.44 2044 |   +8.61  814 |  Santa Clara
 697  Isaline Alexander         =  +1.69       91  |   +0.82  850 |   +0.87  731 |  +35.05   64 |  Michigan St.
 698  Blanca Thomas             =  +1.69      146  |   +0.82  853 |   +0.87  729 |  +13.86  559 |  North Carolina
 699  Kierra Merchant           =  +1.68      195  |   +0.54 1072 |   +1.15  553 |   +0.75 1413 |  UTSA
 700  Jaleesa Molina            =  +1.68      200  |   +0.40 1173 |   +1.28  468 |  +12.60  613 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ella Bobe                 =  +1.68      144  |   +1.11  675 |   +0.57  994 |   -3.88 1779 |  Southern Ind.
 702  Laine McGurk              =  +1.67      288  |   +0.42 1161 |   +1.25  485 |   +5.39 1029 |  Drexel
 703  Desrae Kyles              =  +1.67      143  |   +0.53 1079 |   +1.14  559 |  +18.96  392 |  Ole Miss
 704  Alaina Williams           =  +1.67      197  |   +1.05  712 |   +0.62  943 |  +13.00  595 |  UMBC
 705  TaTianna Stovall          =  +1.67      174  |   +1.36  549 |   +0.31 1231 |  +11.97  639 |  Chattanooga
 706  Mikaia Litza              =  +1.66      431  |   +2.27  225 |   -0.61 2208 |   +7.49  881 |  DePaul
 707  Yohana Fami               =  +1.66      146  |   -0.07 1591 |   +1.74  287 |  +17.82  424 |  St. John's (NY)
 708  Tyi Skinner               =  +1.66      242  |   +1.21  626 |   +0.45 1103 |  +13.03  593 |  Syracuse
 709  Taliyah Logwood           =  +1.66      171  |   +1.77  385 |   -0.11 1693 |  +11.69  648 |  Temple
 710  Kaleo Anderson            =  +1.66      192  |   +0.15 1380 |   +1.50  368 |  +19.56  373 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Moriah Murray             =  +1.66      286  |   +1.66  429 |   +0.00 1574 |   +6.72  934 |  Florida
 712  NYA.ROBERTSON             =  +1.66      145  |   +1.14  659 |   +0.52 1040 |  +26.32  211 |  Tennessee
 713  Landon Forbes             =  +1.65      166  |   +1.35  551 |   +0.30 1240 |  +11.22  669 |  Missouri St.
 714  Sylvie Jackson            =  +1.65      101  |   +0.16 1374 |   +1.49  376 |  +12.43  621 |  Davidson
 715  Sa'Mya Wyatt              =  +1.64      259  |   +1.54  467 |   +0.10 1461 |  +14.70  531 |  St. John's (NY)
 716  Cristina Parrella         =  +1.63      128  |   +0.19 1337 |   +1.44  397 |  +11.21  671 |  Princeton
 717  Kyiah Prestridge          =  +1.63      231  |   +1.83  358 |   -0.20 1793 |  +14.83  525 |  Arkansas
 718  Syvannah Dawson           =  +1.63      205  |   +1.54  463 |   +0.09 1480 |  +14.44  542 |  St. John's (NY)
 719  Jayda McNabb              =  +1.63      340  |   +0.71  934 |   +0.91  689 |   +5.24 1043 |  Air Force
 720  Mya Moore                 =  +1.63      266  |   +0.79  877 |   +0.83  757 |   +5.08 1051 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Jasmyn Cooper-Derba       =  +1.62      336  |   +2.35  204 |   -0.73 2316 |   +4.52 1097 |  Northwestern
 722  Bryn Martin               =  +1.62      131  |   +1.15  657 |   +0.47 1082 |  +22.73  292 |  Ohio St.
 723  Alonya Waldon             =  +1.62      136  |   +2.07  281 |   -0.46 2061 |   +5.87  990 |  North Florida
 724  Rhian Stokes              =  +1.61      127  |   -0.10 1620 |   +1.72  294 |   +2.27 1280 |  Saint Joseph's
 725  Lucile Jerome             =  +1.61      338  |   +2.25  230 |   -0.64 2240 |   +6.26  968 |  Xavier
 726  Alyssa Latham             =  +1.61      206  |   +1.10  678 |   +0.51 1051 |  +17.88  422 |  Virginia Tech
 727  Maya Braxton-Young        =  +1.61      264  |   +0.61 1018 |   +1.00  632 |   +9.18  783 |  New Hampshire
 728  Maya Aguilar              =  +1.60      152  |   +0.79  876 |   +0.81  779 |   +3.71 1164 |  Mercyhurst
 729  Molly Rullo               =  +1.60      290  |   +1.05  719 |   +0.56 1002 |   +4.95 1061 |  Drexel
 730  Baylee Lowder             =  +1.60      179  |   +0.86  825 |   +0.74  837 |   +4.22 1124 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Samirah Mamoudou          =  +1.60      198  |   +1.69  417 |   -0.09 1669 |   -1.42 1600 |  Jacksonville
 732  Kylie Buckley             =  +1.60      196  |   +0.97  759 |   +0.63  929 |   +7.85  858 |  St. Bonaventure
 733  Queen Ikhiuwu             =  +1.60      175  |   +0.13 1399 |   +1.47  387 |  +11.79  645 |  Rhode Island
 734  Vanessa McManus           =  +1.60      189  |   +1.27  599 |   +0.33 1207 |  +10.68  696 |  Monmouth
 735  Natalie Picton            =  +1.60      358  |   +0.03 1504 |   +1.57  339 |   +6.96  921 |  Sacramento St.
 736  Daniah Trammell           =  +1.60      193  |   +0.20 1333 |   +1.40  414 |  +15.14  511 |  Arkansas
 737  Michaela Fairwell         =  +1.60      118  |   +1.95  312 |   -0.35 1961 |  +14.17  553 |  UC San Diego
 738  Camryn Runner             =  +1.59      295  |   +1.33  564 |   +0.26 1276 |  +13.78  566 |  Colorado St.
 739  Ann Zachariah             =  +1.59      256  |   +1.19  634 |   +0.40 1158 |  +11.20  672 |  VCU
 740  Taylor Henderson          =  +1.59      326  |   +2.05  288 |   -0.46 2060 |   +6.99  916 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Lily Carmody              =  +1.59      323  |   +1.37  537 |   +0.22 1325 |   +5.09 1049 |  Northwestern
 742  Hannah Wickstrom          =  +1.59      368  |   +1.85  348 |   -0.26 1862 |   +7.17  909 |  Purdue
 743  Mary Hollensteiner        =  +1.59      165  |   +0.52 1087 |   +1.06  594 |   +8.66  813 |  Harvard
 744  Kyla Bryant               =  +1.58      213  |   +0.65  987 |   +0.94  674 |   +7.37  892 |  Ga. Southern
 745  Taya Ellis                =  +1.58      210  |   -0.01 1536 |   +1.59  334 |  +21.50  322 |  Butler
 746  Myanna Hatchette          =  +1.57      317  |   +0.48 1109 |   +1.09  580 |   +5.63 1008 |  Siena
 747  Jenessa Cotton            =  +1.57      142  |   -0.09 1601 |   +1.66  314 |  +11.52  656 |  Sacramento St.
 748  Aaliyah Blanchard         =  +1.57      289  |   +0.26 1290 |   +1.32  450 |   +5.60 1011 |  Middle Tenn.
 749  Deborah Davenport         =  +1.57      134  |   -0.55 2067 |   +2.12  153 |  +23.67  265 |  Arizona St.
 750  Inia Jones                =  +1.57      262  |   +2.02  293 |   -0.45 2054 |   +5.08 1053 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Teigh Yeast               =  +1.56      333  |   +0.36 1203 |   +1.20  516 |   +4.19 1125 |  Robert Morris
 752  Macie Mays                =  +1.56      249  |   +0.74  909 |   +0.81  775 |   +7.63  869 |  Missouri St.
 753  Erin Condron              =  +1.55      218  |   +0.29 1258 |   +1.26  483 |   +3.74 1162 |  UC San Diego
 754  Joy Egbuna                =  +1.55       91  |   +0.91  790 |   +0.64  925 |  +24.51  245 |  Florida St.
 755  Prasayus Notoa            =  +1.55      258  |   +1.28  591 |   +0.26 1274 |  +15.62  500 |  BYU
 756  Elisa Mevius              =  +1.55      303  |   +1.34  555 |   +0.20 1341 |   +3.55 1180 |  Green Bay
 757  Ariel Little              =  +1.54      228  |   +0.20 1331 |   +1.34  441 |   +7.88  854 |  Stony Brook
 758  Dani Ceseretti            =  +1.54      341  |   +2.00  297 |   -0.46 2063 |   +2.11 1299 |  Villanova
 759  Jada Kendrick             =  +1.54      193  |   -0.65 2154 |   +2.18  133 |   +5.51 1019 |  Howard
 760  Katie Donovan             =  +1.54      276  |   +0.35 1209 |   +1.18  532 |   +1.37 1365 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Taliyah Parker            =  +1.53      141  |   +0.28 1268 |   +1.24  491 |   +8.25  830 |  Florida
 762  Manuella Alves            =  +1.52      107  |   +0.64  991 |   +0.88  719 |  +32.91   90 |  Illinois
 763  Lilyana Fontcha           =  +1.52      162  |   +0.04 1494 |   +1.48  380 |  +12.44  620 |  New Mexico St.
 764  Jami Hill                 =  +1.52      156  |   +1.54  465 |   -0.02 1598 |  +26.33  210 |  Pittsburgh
 765  Miyah Verse               =  +1.52      265  |   +0.50 1101 |   +1.02  626 |  +12.91  602 |  Texas A&M
 766  GiGi Gamble               =  +1.52      347  |   +1.43  517 |   +0.09 1479 |   +7.46  885 |  Monmouth
 767  Ella Trinkaus             =  +1.52      175  |   +0.28 1276 |   +1.24  494 |   +7.13  910 |  St. Bonaventure
 768  Zachara Perkins           =  +1.52      385  |   +1.51  485 |   +0.00 1570 |  +14.97  517 |  Rutgers
 769  Kortney Doman             =  +1.51      306  |   +0.28 1274 |   +1.23  500 |   +1.06 1390 |  Southern Utah
 770  Kate Clarke               =  +1.51      411  |   +1.03  730 |   +0.48 1074 |   +7.88  853 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Harmonie Ware             =  +1.51      141  |   +0.44 1137 |   +1.06  593 |  +16.20  475 |  Georgia
 772  Awa Fane                  =  +1.51      133  |   +0.36 1204 |   +1.15  554 |  +10.89  691 |  Stony Brook
 773  Stella Lockhart           =  +1.50      146  |   +0.58 1034 |   +0.92  681 |   +8.04  841 |  Georgetown
 774  Ja'naya Meyers            =  +1.50      176  |   +1.43  516 |   +0.07 1497 |  -12.68 2402 |  Morgan St.
 775  Destiny Thomas            =  +1.50      124  |   +2.09  274 |   -0.59 2185 |  +15.17  510 |  Murray St.
 776  Malia Ruud                =  +1.50      185  |   -0.03 1556 |   +1.53  357 |   -0.49 1519 |  Washington St.
 777  Idara Udo                 =  +1.50      227  |   +0.18 1347 |   +1.31  453 |   -0.81 1547 |  UTSA
 778  Ainaya Williams           =  +1.50      198  |   +0.44 1145 |   +1.06  596 |   +4.82 1075 |  Memphis
 779  Jocelyn Land              =  +1.49      151  |   +1.37  544 |   +0.13 1434 |   +2.15 1294 |  Montana
 780  Jaecy Eggers              =  +1.49      272  |   +1.88  337 |   -0.39 2006 |   +3.38 1192 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Natalia Martinez          =  +1.49      381  |   +0.68  961 |   +0.81  783 |   +4.26 1119 |  San Diego St.
 782  Karisma Flores            =  +1.49      163  |   +0.21 1325 |   +1.28  467 |  +11.98  638 |  UC Santa Barbara
 783  Brooklynn Renn            =  +1.49      217  |   +1.19  636 |   +0.30 1239 |   +9.79  749 |  Kansas
 784  Jordan Ode                =  +1.49      312  |   +1.72  404 |   -0.23 1831 |   +4.99 1059 |  Georgia Tech
 785  Nadia Moore               =  +1.49      312  |   +1.37  540 |   +0.12 1444 |   +9.10  789 |  Duquesne
 786  Natalya Hodge             =  +1.49      233  |   -0.17 1682 |   +1.66  315 |  +11.77  646 |  Missouri
 787  Carleigh Wenzel           =  +1.48      197  |   +0.53 1082 |   +0.95  663 |  +23.59  266 |  Virginia Tech
 788  Cassidy Geddes            =  +1.48      225  |   -0.47 1982 |   +1.95  212 |   +6.46  952 |  William & Mary
 789  Magdalena Winter          =  +1.48      193  |   -0.10 1612 |   +1.58  337 |   +9.65  755 |  UIC
 790  Darrionna Howard          =  +1.48      159  |   +1.08  698 |   +0.40 1155 |   -4.65 1840 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Angelica Velez            =  +1.48      165  |   +0.88  815 |   +0.60  966 |  +14.64  534 |  Syracuse
 792  Ashlinn James             =  +1.47      153  |   +0.85  833 |   +0.62  933 |  +22.69  294 |  Indiana
 793  McKenna Johnson           =  +1.47      222  |   +1.44  513 |   +0.03 1542 |   +4.32 1110 |  Green Bay
 794  Avery Wagner              =  +1.47      252  |   +0.52 1086 |   +0.95  672 |   +3.39 1189 |  Purdue Fort Wayne
 795  Daniele Paunksnyte        =  +1.47      367  |   +0.91  786 |   +0.56 1004 |   +5.47 1021 |  Boston College
 796  Evie Bruce                =  +1.47      104  |   +0.71  937 |   +0.76  817 |  +17.67  430 |  Chattanooga
 797  Orlagh Gormley            =  +1.46      362  |   +1.71  409 |   -0.25 1851 |   -3.64 1764 |  Providence
 798  Layla Davis               =  +1.46       91  |   +1.04  720 |   +0.41 1144 |   -5.40 1896 |  Northern Ariz.
 799  Brooke Carlson            =  +1.45      153  |   +0.84  837 |   +0.61  946 |  +24.06  258 |  Washington
 800  Marissa Gingrich          =  +1.45      114  |   +0.05 1482 |   +1.40  411 |  +15.53  501 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Key Roseby                =  +1.44      350  |   +1.81  369 |   -0.36 1974 |  +11.09  679 |  UCF
 802  Anne Bair                 =  +1.44      264  |   +1.03  726 |   +0.41 1153 |   +4.38 1107 |  George Washington
 803  Keslyn Secrist            =  +1.43      280  |   +1.66  427 |   -0.23 1826 |   +9.29  776 |  Murray St.
 804  La'Nya Foster             =  +1.43      259  |   +2.27  223 |   -0.84 2408 |   +9.27  778 |  Georgia Tech
 805  Brooke Walker             =  +1.43      117  |   +0.68  966 |   +0.76  821 |  +18.72  395 |  Colorado
 806  Raevin Washington         =  +1.43      248  |   +1.42  520 |   +0.00 1572 |   +9.97  731 |  Duquesne
 807  Dominique Nesland         =  +1.43      177  |   +1.56  454 |   -0.13 1723 |   +0.45 1444 |  Montana
 808  Caitlyn Martin            =  +1.42      145  |   -0.41 1927 |   +1.84  249 |  +11.43  661 |  Fordham
 809  Saroiya Ajomale           =  +1.42      292  |   +1.34  562 |   +0.09 1481 |   +4.65 1090 |  Indiana St.
 810  Hadley Thul               =  +1.42      231  |   +2.18  245 |   -0.76 2355 |   +0.74 1417 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Gift Ezekiel              =  +1.42      117  |   +1.04  723 |   +0.38 1174 |  +21.65  317 |  Iowa St.
 812  Trystan James             =  +1.42      218  |   +1.73  398 |   -0.32 1923 |   +0.31 1464 |  UNLV
 813  Brooke Bender             =  +1.40       97  |   +0.54 1069 |   +0.86  734 |  +10.80  695 |  Villanova
 814  Jailynn Brill             =  +1.39      207  |   +0.44 1139 |   +0.95  662 |   +0.69 1424 |  East Texas A&M
 815  Amanda Muse               =  +1.39      108  |   +0.80  874 |   +0.60  968 |  +24.72  242 |  UCLA
 816  Sammie Wagner             =  +1.39      260  |   +2.01  294 |   -0.62 2222 |   +5.39 1028 |  San Diego
 817  Ava Miles                 =  +1.39      129  |   +1.05  717 |   +0.34 1200 |  +28.93  151 |  Nebraska
 818  Paris Gilmore             =  +1.39      105  |   +0.68  968 |   +0.71  858 |   +8.04  840 |  Marshall
 819  Sinai Douglas             =  +1.39      229  |   +1.53  473 |   -0.14 1730 |   -1.63 1613 |  FGCU
 820  Maddy Potts               =  +1.38      174  |   +0.21 1326 |   +1.18  535 |   -1.80 1626 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Meri Kanerva              =  +1.38      359  |   +0.54 1066 |   +0.84  753 |   +6.12  979 |  Xavier
 822  Kennedy Henry             =  +1.38      390  |   +2.13  263 |   -0.75 2349 |   +0.62 1429 |  Villanova
 823  Candace Kpetikou          =  +1.37      313  |   +0.90  805 |   +0.48 1081 |  +11.45  660 |  UCF
 824  Kamie Ellis               =  +1.37      138  |   +1.45  506 |   -0.08 1663 |   +5.83  993 |  Ohio
 825  Dee Alexander             =  +1.36      208  |   +1.46  504 |   -0.10 1678 |   +7.29  899 |  Cincinnati
 826  Tish Blackwood            =  +1.36      159  |   -0.31 1822 |   +1.67  311 |  +12.98  598 |  Austin Peay
 827  Xamiya Walton             =  +1.36      180  |   +1.32  568 |   +0.04 1526 |   +5.28 1037 |  Northwestern
 828  Bri Robinson              =  +1.36      194  |   +0.77  893 |   +0.59  977 |  +10.85  692 |  South Dakota
 829  Alannah Nerocker          =  +1.36      170  |   -1.00 2443 |   +2.35  108 |   +5.74 1000 |  Bethune-Cookman
 830  Camryn Tade               =  +1.35      337  |   +1.12  667 |   +0.23 1306 |   +3.94 1147 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Rayna Williams            =  +1.35      152  |   -0.79 2290 |   +2.14  144 |   -3.00 1712 |  A&M-Corpus Christi
 832  Mackenzie Pettinelli      =  +1.35      247  |   +0.73  922 |   +0.62  941 |   +6.18  975 |  St. Bonaventure
 833  Arianna Roberson          =  +1.35      156  |   +0.70  942 |   +0.64  920 |  +12.92  601 |  Duke
 834  Ni'Kiah Chesterfield      =  +1.35      192  |   +1.19  631 |   +0.15 1401 |   +7.09  912 |  Marshall
 835  Reganne Reardon           =  +1.34      234  |   +1.23  616 |   +0.11 1459 |   +4.17 1128 |  Army West Point
 836  Paulina Hernandez         =  +1.34      191  |   +1.07  706 |   +0.27 1262 |   +4.64 1091 |  Youngstown St.
 837  Destiny Bynum-Johnson     =  +1.33      265  |   +1.13  664 |   +0.20 1338 |   +0.15 1473 |  Howard
 838  Loghan Johnson            =  +1.33      171  |   +0.64  997 |   +0.69  871 |  +12.74  609 |  UNCW
 839  Carmen Morales Romero     =  +1.33      175  |   +1.52  477 |   -0.19 1786 |  +11.73  647 |  Southern Ill.
 840  Ramiah Augurson           =  +1.33      195  |   -0.49 2016 |   +1.82  251 |  +12.17  628 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Taija Sta. Maria          =  +1.33      262  |   -0.25 1776 |   +1.58  336 |   +3.04 1220 |  Pepperdine
 842  Sara Mangan               =  +1.32      220  |   +1.62  441 |   -0.29 1899 |   +9.82  744 |  Portland
 843  Michelle Ugwah            =  +1.32      161  |   -0.05 1570 |   +1.37  428 |   +5.82  995 |  Eastern Ky.
 844  De'Naya Rippey            =  +1.32      204  |   +1.66  430 |   -0.34 1948 |  +10.39  713 |  Duquesne
 845  Louis Volker              =  +1.32      361  |   +1.76  389 |   -0.45 2045 |   +8.41  823 |  DePaul
 846  Olivia Downs              =  +1.31      232  |   +0.54 1068 |   +0.77  805 |   +7.55  876 |  South Dakota
 847  Jasmyn Lott               =  +1.31      283  |   +0.91  789 |   +0.40 1160 |   -1.03 1568 |  UNLV
 848  McKenna Murphy            =  +1.31      283  |   +1.27  596 |   +0.04 1533 |  +13.03  592 |  Colorado St.
 849  Shelley Duchemin          =  +1.30      167  |   -0.06 1578 |   +1.36  429 |   +2.15 1293 |  Seattle U
 850  Aubrey Shaw               =  +1.30      173  |   +0.03 1501 |   +1.27  471 |   +6.48  949 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Trinity Moore             =  +1.30      257  |   +0.58 1043 |   +0.72  848 |   +7.68  866 |  James Madison
 852  Kennedy Umeh              =  +1.30       94  |   +0.10 1423 |   +1.19  519 |   +3.47 1184 |  Stanford
 853  Kinley Lewis              =  +1.29      156  |   -0.08 1595 |   +1.37  425 |   +9.60  762 |  James Madison
 854  Lauren Bailey             =  +1.29      129  |   +0.04 1488 |   +1.25  487 |  +17.53  434 |  Furman
 855  Emily Robinson            =  +1.29      378  |   +1.32  570 |   -0.03 1608 |  +11.27  667 |  Arkansas
 856  Lucía Martínez López      =  +1.28      160  |   +0.69  957 |   +0.60  969 |  +15.63  498 |  Miami (OH)
 857  Addie Biel                =  +1.28      153  |   +1.05  713 |   +0.23 1305 |   +4.77 1080 |  App State
 858  Anna Liepina              =  +1.28      135  |   +0.92  779 |   +0.36 1185 |  +23.26  274 |  Miami (FL)
 859  Asha Sra                  =  +1.28      167  |   -0.61 2128 |   +1.89  227 |  +19.41  378 |  Tulane
 860  Carmen Richardson         =  +1.28      211  |   -1.35 2681 |   +2.63   70 |   +5.01 1058 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Eva Agba                  =  +1.28      245  |   +0.83  842 |   +0.45 1111 |   +9.36  772 |  New Mexico St.
 862  McKinley Willardson       =  +1.27      188  |   -0.86 2338 |   +2.14  145 |   +9.63  758 |  California Baptist
 863  Ashleigh Battle           =  +1.26      200  |   -0.23 1751 |   +1.50  373 |   -7.43 2051 |  Charleston So.
 864  Kylie Ray                 =  +1.26      340  |   +1.45  507 |   -0.19 1784 |   +4.24 1121 |  San Diego
 865  Kendall Hendrix           =  +1.26      210  |   +0.16 1378 |   +1.10  575 |   -1.84 1631 |  Loyola Chicago
 866  Torin Rogers              =  +1.26      218  |   -0.15 1660 |   +1.41  410 |   +0.33 1459 |  App State
 867  Courtenay Lee             =  +1.25      103  |   +0.07 1464 |   +1.18  529 |   -7.52 2059 |  Southeast Mo. St.
 868  Gerda Raulusaityte        =  +1.25      215  |   +0.57 1049 |   +0.68  882 |   +3.49 1183 |  Arizona
 869  Lynn Peters               =  +1.25      103  |   +1.04  725 |   +0.21 1328 |   +5.87  991 |  Liberty
 870  Emilie Bessell            =  +1.24      232  |   +0.82  856 |   +0.43 1127 |   +5.43 1024 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Maggie Hutka              =  +1.24      204  |   +0.37 1190 |   +0.87  732 |   +5.25 1042 |  Idaho St.
 872  Elena Alvarez Castellanos =  +1.24      240  |   +0.19 1344 |   +1.05  615 |   +3.29 1199 |  Davidson
 873  Talayah Walker            =  +1.23      323  |   +1.34  561 |   -0.10 1683 |   +4.81 1076 |  Georgia Tech
 874  Viki Matulevicius         =  +1.23      133  |   +0.67  974 |   +0.56  997 |   +3.01 1224 |  Towson
 875  Jessica Petrie            =  +1.23      188  |   +0.46 1123 |   +0.77  808 |  +15.67  496 |  Indiana
 876  Karina Gordon             =  +1.23      194  |   +0.89  808 |   +0.34 1205 |   +1.62 1347 |  FGCU
 877  Hodaya Kabada             =  +1.23      119  |   +0.64  993 |   +0.58  983 |   +4.12 1134 |  CSUN
 878  Lyriq Mastin              =  +1.23      174  |   +0.08 1444 |   +1.15  555 |   +2.29 1279 |  Tennessee Tech
 879  Amandine Amorich          =  +1.22      201  |   -0.43 1953 |   +1.65  316 |   +3.66 1174 |  Loyola Maryland
 880  Claudia Acin              =  +1.22      113  |   +1.92  319 |   -0.71 2301 |   +2.47 1260 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Toby Nweke                =  +1.22       95  |   -0.14 1642 |   +1.35  433 |  +12.08  634 |  Princeton
 882  Zara Russell              =  +1.22      164  |   +1.01  739 |   +0.21 1332 |  +16.87  457 |  California
 883  Amber Bullard             =  +1.22      222  |   +0.37 1197 |   +0.85  745 |   +5.51 1020 |  Cincinnati
 884  London Caldwell           =  +1.21      142  |   +1.10  681 |   +0.12 1445 |   +4.32 1111 |  Delaware
 885  Jasleen Green             =  +1.21      254  |   +1.97  306 |   -0.76 2354 |   +4.06 1139 |  Arizona
 886  Nasi Simmons              =  +1.21      162  |   +0.45 1129 |   +0.76  820 |   +7.12  911 |  Columbia
 887  Keiara Curtis             =  +1.20      158  |   +0.48 1108 |   +0.71  855 |   +1.11 1386 |  New Mexico
 888  Sienna Wolfe              =  +1.20      143  |   +1.65  436 |   -0.45 2055 |   +2.79 1235 |  Wofford
 889  Kayla Cooper              =  +1.20      354  |   +1.09  688 |   +0.11 1458 |   +7.38  890 |  Southern Ill.
 890  Ella Johnson              =  +1.19      140  |   -0.29 1806 |   +1.48  382 |   +1.53 1353 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Grace McDonough           =  +1.19      254  |   +0.90  806 |   +0.29 1246 |   +8.70  809 |  James Madison
 892  Marta Guilera             =  +1.19      179  |   -0.00 1533 |   +1.19  518 |   +0.36 1457 |  Winthrop
 893  Keira Lindemans           =  +1.19      107  |   +1.21  621 |   -0.03 1605 |   +5.23 1044 |  Oregon St.
 894  Kynnedi Davis             =  +1.19      267  |   +1.37  541 |   -0.18 1775 |   +7.58  874 |  Southern Ill.
 895  Jordana Codio             =  +1.18      189  |   +0.29 1265 |   +0.90  703 |  +14.44  543 |  Georgia
 896  Brooke Wilson             =  +1.18      266  |   -0.13 1635 |   +1.30  457 |   +4.41 1103 |  Army West Point
 897  Atlee Vanesko             =  +1.18       98  |   +0.91  787 |   +0.26 1270 |  +26.58  204 |  Ohio St.
 898  Imani Lester              =  +1.17      183  |   -0.28 1802 |   +1.46  388 |  +15.84  490 |  Rutgers
 899  Amiya Moses               =  +1.17      183  |   +0.39 1182 |   +0.78  803 |   -2.61 1689 |  La Salle
 900  Grace Ndubueze            =  +1.16      105  |   -0.34 1853 |   +1.50  369 |  +21.31  326 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Kendall Carruthers        =  +1.16      222  |   +0.05 1476 |   +1.11  571 |   +0.99 1397 |  Toledo
 902  Trynce Taylor             =  +1.16      188  |   -0.96 2423 |   +2.12  156 |  +11.00  682 |  James Madison
 903  Maliyah Meeks             =  +1.16      126  |   +0.67  973 |   +0.49 1070 |   -0.49 1518 |  Troy
 904  Emmie Streams-Stevens     =  +1.16      204  |   +1.06  708 |   +0.10 1468 |   -3.08 1721 |  Maine
 905  Tessa Grady               =  +1.16      231  |   +1.53  472 |   -0.37 1984 |   +1.92 1319 |  Coastal Carolina
 906  Oshauna Holland           =  +1.15      241  |   +1.90  332 |   -0.75 2345 |   +8.78  807 |  Wake Forest
 907  Ivona Djikanovic          =  +1.15      281  |   +0.84  839 |   +0.31 1234 |   +4.84 1070 |  St. Bonaventure
 908  Kailyn Gilbert            =  +1.15      353  |   +0.09 1438 |   +1.06  602 |  +12.17  629 |  Texas A&M
 909  Maren Westin              =  +1.14      126  |   +0.46 1126 |   +0.69  875 |   +7.77  859 |  Green Bay
 910  Stephanie Okechukwu       =  +1.14      160  |   -0.20 1711 |   +1.34  438 |  +15.69  494 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Gabriella Kelley          =  +1.14      127  |   +0.64 1001 |   +0.51 1050 |   +9.54  763 |  Penn
 912  McKynnlie Dalan           =  +1.14      184  |   +0.61 1019 |   +0.53 1022 |   +6.34  962 |  Gonzaga
 913  Rylie Hite                =  +1.14      186  |   +1.27  594 |   -0.14 1726 |   -2.01 1644 |  East Carolina
 914  Aniss Tagayi              =  +1.14      253  |   +0.89  811 |   +0.25 1287 |   -2.34 1669 |  Ball St.
 915  Jahda Denis               =  +1.13      346  |   +1.69  418 |   -0.55 2156 |   +7.02  914 |  Saint Louis
 916  Kaliyah Sain              =  +1.13      303  |   +1.09  683 |   +0.04 1528 |   -3.97 1787 |  Maine
 917  Ava Leroux                =  +1.13      203  |   +1.08  691 |   +0.05 1520 |   +4.33 1109 |  Robert Morris
 918  Grace Mbugua              =  +1.13      123  |   +0.73  919 |   +0.39 1161 |  +27.12  188 |  Louisville
 919  Katie Reed                =  +1.12      146  |   +0.90  798 |   +0.22 1319 |  +13.45  577 |  Murray St.
 920  Kristen McMillan          =  +1.12      238  |   +0.36 1208 |   +0.76  813 |   +5.56 1015 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Elli Guiney               =  +1.12      310  |   -0.29 1807 |   +1.41  407 |   +1.36 1366 |  Pepperdine
 922  Kate Novik                =  +1.12      256  |   +0.16 1368 |   +0.96  660 |  +10.43  709 |  South Fla.
 923  Gabbie Grooms             =  +1.12      198  |   +0.73  921 |   +0.39 1168 |  +10.97  683 |  Chattanooga
 924  Emma Leon                 =  +1.12      108  |   +0.99  747 |   +0.13 1430 |   +3.42 1188 |  Liberty
 925  Lilah Moore               =  +1.12      120  |   +0.03 1496 |   +1.08  581 |   +0.37 1456 |  Northern Colo.
 926  Amiyah Reynolds           =  +1.12      129  |   +0.81  861 |   +0.31 1236 |   +2.41 1265 |  UT Arlington
 927  Nohealani Stores          =  +1.12       92  |   -0.10 1614 |   +1.22  512 |  +11.64  651 |  UC Irvine
 928  Tierney Madigan           =  +1.11      295  |   +1.80  372 |   -0.68 2279 |   -3.02 1714 |  Milwaukee
 929  Theresa Hagans            =  +1.11      402  |   -0.11 1627 |   +1.22  509 |   +5.80  997 |  SMU
 930  Jade Jones                =  +1.10      255  |   -0.50 2023 |   +1.61  328 |   +6.25  969 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Quanirah Montague         =  +1.10      191  |   +0.26 1284 |   +0.84  752 |   +8.00  846 |  Auburn
 932  Camryn Collins            =  +1.10      217  |   +0.57 1050 |   +0.53 1021 |   +4.45 1101 |  Northeastern
 933  Ava Schmidt               =  +1.10      109  |   +0.58 1041 |   +0.52 1028 |  +16.42  468 |  Santa Clara
 934  Summer Yancy              =  +1.10      335  |   +0.28 1275 |   +0.82  768 |   +4.87 1066 |  George Mason
 935  Alexis Cortez             =  +1.10      302  |   +0.87  818 |   +0.23 1310 |   +4.59 1095 |  Air Force
 936  Tessa Liggio              =  +1.10      267  |   +1.38  533 |   -0.29 1892 |   +2.51 1255 |  Bucknell
 937  Ellie McDermid            =  +1.10      352  |   +0.05 1486 |   +1.05  611 |   +1.04 1394 |  Bradley
 938  Sophia Gregory            =  +1.09      200  |   -0.69 2205 |   +1.79  262 |   -0.60 1528 |  Liberty
 939  Laylah Reese              =  +1.09      232  |   -0.25 1772 |   +1.34  437 |   -2.59 1685 |  Central Ark.
 940  Zyanna Walker             =  +1.09      249  |   +0.11 1417 |   +0.98  646 |  +12.47  618 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Brooke McLeod             =  +1.09      249  |   -0.09 1602 |   +1.18  536 |   +2.30 1277 |  Dayton
 942  Haven Ford                =  +1.08      288  |   +2.25  232 |   -1.16 2653 |   +7.63  870 |  Murray St.
 943  Shannon Blacher           =  +1.08      210  |   +0.13 1403 |   +0.95  664 |   -9.48 2205 |  Southern Ind.
 944  Alyssa Koerkenmeier       =  +1.08      270  |   -0.02 1548 |   +1.10  574 |   +7.76  861 |  Saint Louis
 945  Amelia Pfeiffer           =  +1.08      125  |   +0.36 1207 |   +0.72  846 |   +6.29  967 |  Tennessee Tech
 946  Teryn Gardner             =  +1.08      316  |   +2.11  270 |   -1.03 2568 |   +3.95 1146 |  Gonzaga
 947  Reyleigh Hess             =  +1.08      228  |   +0.86  830 |   +0.23 1314 |  +10.08  727 |  California Baptist
 948  Bergan Kinnebrew          =  +1.08      221  |   +0.50 1098 |   +0.57  992 |   -1.45 1602 |  UNLV
 949  Heloisa Carrera           =  +1.07      213  |   +0.29 1260 |   +0.78  802 |  +21.74  310 |  Arizona St.
 950  Pinja Paananen            =  +1.07      101  |   +0.38 1186 |   +0.69  868 |  +10.66  700 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Noa Morro                 =  +1.07      149  |   -0.31 1827 |   +1.38  421 |  +32.69   91 |  LSU
 952  Trinity Holsinger         =  +1.07       94  |   +1.23  617 |   -0.16 1753 |   +5.93  988 |  Liberty
 953  Hannah Kohn               =  +1.07      313  |   +1.05  710 |   +0.01 1557 |  +10.07  728 |  South Fla.
 954  Danae Powell              =  +1.07      234  |   -1.69 2861 |   +2.75   59 |   +6.61  942 |  LMU (CA)
 955  Olivia Johnston           =  +1.07      217  |   -0.14 1641 |   +1.20  515 |   -0.92 1552 |  Lehigh
 956  Ayala Oren                =  +1.07      327  |   +0.68  962 |   +0.38 1172 |   +8.35  825 |  Duquesne
 957  Ashlynn Brooke            =  +1.06      191  |   +0.92  780 |   +0.14 1412 |   +1.93 1317 |  NIU
 958  Raiane Dos Santos         =  +1.06      158  |   +0.83  846 |   +0.24 1304 |   +4.87 1065 |  Stony Brook
 959  Kobe Johnson              =  +1.06      112  |   +0.69  958 |   +0.37 1176 |   +5.45 1023 |  UTEP
 960  Elyn Bowers               =  +1.06      270  |   +1.75  394 |   -0.69 2285 |   +2.66 1244 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Jaida Civil               =  +1.05      236  |   +0.17 1361 |   +0.88  717 |  +16.71  460 |  Ole Miss
 962  Kennedy Langham           =  +1.05      136  |   -0.58 2092 |   +1.63  323 |   +1.77 1333 |  Southern Miss.
 963  Eleonora Villa            =  +1.05      301  |   -0.02 1545 |   +1.06  592 |   -4.43 1820 |  Washington St.
 964  Tiara Bellamy             =  +1.04      212  |   +0.44 1146 |   +0.60  955 |  +10.10  724 |  UMBC
 965  Nile Muguira Orbe         =  +1.03      108  |   +0.26 1283 |   +0.77  809 |   +2.64 1245 |  Western Mich.
 966  Ines Garcia Monje         =  +1.03      145  |   +0.29 1264 |   +0.75  831 |   +5.43 1025 |  Davidson
 967  Mimi Thiero               =  +1.03       83  |   +0.30 1253 |   +0.74  840 |  +23.98  259 |  Maryland
 968  Dany Diaz                 =  +1.03      184  |   -0.15 1657 |   +1.18  533 |   +8.68  812 |  Siena
 969  Nicole Torresani          =  +1.03      328  |   +0.14 1396 |   +0.89  709 |   +7.85  857 |  VCU
 970  Marisa Frost              =  +1.03      247  |   +1.92  323 |   -0.89 2448 |   -1.21 1585 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Angela Williams           =  +1.03      220  |   +0.69  952 |   +0.33 1209 |   +8.48  820 |  UMBC
 972  Monet Dance               =  +1.03      175  |   +0.36 1198 |   +0.66  899 |   +6.24  973 |  William & Mary
 973  Yasmeen Schmidt           =  +1.03      178  |   +0.72  929 |   +0.30 1237 |   +8.55  817 |  Grand Canyon
 974  Chloe Dix                 =  +1.02      142  |   +0.96  763 |   +0.07 1501 |   +5.68 1005 |  Columbia
 975  Aima Ofunrein             =  +1.02      246  |   +1.32  571 |   -0.30 1905 |   +1.34 1368 |  Brown
 976  Sophie Hawkinson          =  +1.02      201  |   +0.81  857 |   +0.21 1334 |   -0.98 1560 |  North Dakota St.
 977  Fiona Hastick             =  +1.02      307  |   +0.40 1175 |   +0.62  934 |   +3.30 1198 |  Army West Point
 978  Terrayah McCoy            =  +1.02      197  |   +1.77  387 |   -0.75 2347 |   -2.08 1655 |  East Texas A&M
 979  Kaitlin Cassidy           =  +1.01      175  |   +0.95  769 |   +0.07 1498 |   -2.06 1653 |  SIUE
 980  Caitlin Staley            =  +1.01      116  |   +1.16  654 |   -0.15 1735 |  +30.33  125 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Nastja Claessens          =  +1.01      417  |   -0.39 1919 |   +1.41  409 |  +12.99  597 |  Kansas St.
 982  Ava Andrews               =  +1.01      224  |   +0.81  860 |   +0.20 1346 |   +0.17 1470 |  Delaware
 983  Elina Aarnisalo           =  +1.01      183  |   +1.32  574 |   -0.31 1913 |  +13.19  586 |  UCLA
 984  Anaiah Jenkins            =  +1.01      118  |   +0.06 1469 |   +0.95  668 |   +2.03 1306 |  Radford
 985  Lauren Jacobs             =  +1.01      146  |   +0.35 1214 |   +0.66  901 |  +19.82  369 |  Ole Miss
 986  Alayna Rocco              =  +1.01      151  |   +0.30 1256 |   +0.71  859 |   +5.36 1032 |  Harvard
 987  Vanessa Harris            =  +1.01      289  |   +0.32 1229 |   +0.68  877 |   +4.83 1071 |  Florida
 988  Izzy Sullivan             =  +1.01      133  |   +0.54 1067 |   +0.47 1095 |   -3.05 1717 |  Nevada
 989  Aimee Michel              =  +1.00      304  |   +0.73  925 |   +0.28 1258 |   +7.65  867 |  New Mexico St.
 990  Kayla Mount               =  +1.00      158  |   +0.84  836 |   +0.16 1393 |  +11.34  663 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Rieyan DeSouze            =  +1.00      155  |   +0.10 1424 |   +0.89  706 |  +14.72  528 |  Texas A&M
 992  Jayden McBride            =  +1.00      144  |   +1.12  666 |   -0.13 1714 |   +3.06 1218 |  App State
 993  Ashleigh Connor           =  +0.99      287  |   +0.64  995 |   +0.35 1191 |  +12.48  617 |  Iowa St.
 994  Olivia Schmitt            =  +0.99       97  |   +0.28 1272 |   +0.71  860 |  +17.94  421 |  Syracuse
 995  Anala Nelson              =  +0.99      251  |   +0.16 1369 |   +0.83  763 |   +4.65 1089 |  ETSU
 996  Tahira Muhammad           =  +0.99      141  |   +0.75  906 |   +0.24 1294 |   +6.97  919 |  Dartmouth
 997  Aspen Caldwell            =  +0.99      314  |   +0.31 1245 |   +0.68  881 |   +4.30 1115 |  Idaho St.
 998  Naomy Zonzon-Huyghe       =  +0.99      174  |   -0.42 1935 |   +1.40  413 |   +8.32  826 |  UC Santa Barbara
 999  Edie Clarke               =  +0.98      224  |   -0.56 2077 |   +1.54  353 |  +13.47  576 |  Clemson
1000  Lana McCarthy             =  +0.98      146  |   +0.09 1441 |   +0.90  704 |   +7.52  878 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Xiao Zhang                =  +0.98      157  |   +0.45 1136 |   +0.54 1016 |  +14.99  515 |  Iowa St.
1002  Jalayah Ingram            =  +0.98      154  |   +1.24  612 |   -0.27 1871 |  +14.38  548 |  Texas Tech
1003  Nataliyah Gray            =  +0.98      170  |   -0.10 1615 |   +1.08  587 |  +17.24  443 |  Tulane
1004  J'Niya Weaver             =  +0.98      167  |   +1.19  630 |   -0.22 1816 |   -1.41 1599 |  Jacksonville
1005  Gabby White               =  +0.97      224  |   +1.03  733 |   -0.05 1629 |  +10.66  699 |  North Carolina
1006  Francie Morris            =  +0.97      212  |   +0.25 1293 |   +0.72  850 |   -5.83 1934 |  Samford
1007  Amaia Jackson             =  +0.97       91  |   +1.19  633 |   -0.22 1821 |  +20.60  349 |  Clemson
1008  Julia Coleman             =  +0.97      257  |   +1.61  442 |   -0.64 2238 |   +7.99  847 |  UIC
1009  Believe Tshibangu         =  +0.97      169  |   +0.53 1083 |   +0.44 1114 |   -7.52 2057 |  Eastern Mich.
1010  Lydia Ledford             =  +0.97      181  |   -0.75 2252 |   +1.71  295 |  +10.91  688 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Asha Nightingale          =  +0.96      130  |   +0.42 1156 |   +0.54 1014 |   +6.63  940 |  Davidson
1012  Abby Tuttle               =  +0.96      243  |   +0.92  784 |   +0.04 1525 |  -11.86 2353 |  UNI
1013  Gina Nikola Pirjak        =  +0.95      224  |   -0.60 2114 |   +1.55  347 |  +15.63  499 |  Tulsa
1014  Princess Okafor Nweze     =  +0.95      142  |   +0.62 1011 |   +0.33 1213 |   +0.80 1408 |  CSUN
1015  Evyn Carrier              =  +0.94      143  |   +1.17  645 |   -0.23 1836 |   +9.86  738 |  UIC
1016  Sara Caetano              =  +0.94      214  |   +1.11  673 |   -0.17 1762 |   +3.69 1169 |  Bowling Green
1017  Brittany Harshaw          =  +0.94      304  |   +0.53 1080 |   +0.41 1148 |   +9.87  737 |  Kansas
1018  Athena Tomlinson          =  +0.94      406  |   +0.31 1248 |   +0.63  930 |   +4.73 1082 |  Boston College
1019  Vivian Iwuchukwu          =  +0.94      269  |   +1.39  530 |   -0.45 2052 |   +3.93 1149 |  Florida
1020  Jazzy Wilkerson           =  +0.93      193  |   -0.41 1924 |   +1.34  440 |   +5.09 1050 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Brianna Mead              =  +0.93      189  |   +0.92  777 |   +0.01 1567 |   +1.12 1385 |  North Florida
1022  Mikayla Werner            =  +0.93      221  |   -0.67 2183 |   +1.60  330 |   +3.83 1158 |  St. Thomas (MN)
1023  Sofia Munoz               =  +0.93      141  |   +1.13  663 |   -0.20 1801 |  +11.10  678 |  Georgia Tech
1024  Kayl Petersen             =  +0.92      280  |   +1.08  697 |   -0.15 1744 |   +1.86 1326 |  Marquette
1025  Nila Giraud               =  +0.92      134  |   +0.34 1215 |   +0.58  985 |   +8.30  828 |  Siena
1026  Tanyuel Welch             =  +0.92      257  |   +1.72  401 |   -0.80 2381 |   +6.67  939 |  Missouri
1027  Spela Brecelj             =  +0.92      267  |   +0.72  932 |   +0.21 1336 |   +9.18  784 |  California Baptist
1028  Khloe Ford                =  +0.92      270  |   +1.44  510 |   -0.52 2127 |   +6.36  960 |  Missouri
1029  Martina Boba              =  +0.92      229  |   +0.46 1124 |   +0.46 1102 |   +6.82  927 |  Bryant
1030  Gabriela Escorial Ferrero =  +0.92      145  |   +0.17 1357 |   +0.74  836 |   +4.66 1088 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Sela Klein                =  +0.92       83  |   +0.19 1345 |   +0.73  841 |   +3.66 1173 |  Brown
1032  Hayven Smith              =  +0.91      191  |   +1.25  611 |   -0.33 1943 |   +3.14 1212 |  Western Ky.
1033  Deniya Prawl              =  +0.91      127  |   -0.35 1867 |   +1.26  480 |  +22.90  285 |  Louisville
1034  Sydney Bass               =  +0.91      200  |   +0.07 1455 |   +0.83  759 |   +3.09 1215 |  Loyola Maryland
1035  Piper Engelby             =  +0.90      292  |   -0.26 1782 |   +1.15  548 |   +5.73 1002 |  NJIT
1036  Ella Ryan                 =  +0.90      128  |   -0.16 1673 |   +1.06  597 |  +23.00  283 |  Arizona St.
1037  Nicole Ogun               =  +0.89      255  |   +0.25 1294 |   +0.64  918 |   -9.08 2178 |  Utah St.
1038  Anna Foley                =  +0.89      191  |   +0.58 1044 |   +0.32 1227 |   +2.32 1274 |  Villanova
1039  Regan Williams            =  +0.89      144  |   +0.67  970 |   +0.22 1321 |   +8.13  835 |  Kansas
1040  Ajong Lual                =  +0.89      100  |   +0.06 1470 |   +0.83  762 |   +9.33  774 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Madison Howard            =  +0.88      185  |   +1.17  642 |   -0.29 1897 |   +9.08  791 |  Syracuse
1042  Joanie Quinn              =  +0.88      237  |   +0.32 1236 |   +0.57  995 |   -5.20 1875 |  La Salle
1043  Kiera Pemberton           =  +0.88      244  |   +0.74  912 |   +0.14 1415 |   +5.72 1003 |  San Diego
1044  Heidur Karlsdottir        =  +0.88      156  |   +0.83  843 |   +0.05 1518 |  +14.57  537 |  Colorado St.
1045  Caterina Piatti           =  +0.88      298  |   +1.34  559 |   -0.46 2066 |   +8.10  836 |  Virginia
1046  Kloe Froebe               =  +0.87      292  |   +1.12  669 |   -0.25 1847 |  +13.25  583 |  Colorado St.
1047  Hilary Behrens            =  +0.87       95  |   +1.40  527 |   -0.53 2130 |   +3.37 1193 |  South Dakota St.
1048  Haeli Tart                =  +0.87      108  |   -0.17 1681 |   +1.04  618 |   +8.81  805 |  Southern Ill.
1049  Jadyn Atchison            =  +0.87      200  |   +1.42  521 |   -0.55 2149 |   -1.23 1587 |  App State
1050  Ashley Redd               =  +0.87      208  |   -0.55 2072 |   +1.42  401 |   +1.61 1349 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Kam Herring               =  +0.87      106  |   +1.00  744 |   -0.13 1720 |   +6.07  982 |  Marquette
1052  Mauriana Hashemian-Orr    =  +0.86       90  |   +0.23 1306 |   +0.63  928 |  +14.02  556 |  UC Santa Barbara
1053  Cerina Rolle              =  +0.86      294  |   +0.95  767 |   -0.08 1665 |   -1.11 1576 |  FGCU
1054  Delilah Soltys            =  +0.86      253  |   -0.33 1843 |   +1.19  520 |   +6.50  947 |  James Madison
1055  Casey Harter              =  +0.86      355  |   +2.05  287 |   -1.19 2673 |   +2.45 1261 |  Northwestern
1056  Jenna Lawrence            =  +0.86       89  |   +0.87  817 |   -0.01 1590 |  +18.38  407 |  Clemson
1057  Vivien Nejašmić           =  +0.86      211  |   -0.58 2098 |   +1.44  396 |   -2.38 1671 |  La Salle
1058  Courtney Smith            =  +0.86      156  |   +1.01  740 |   -0.15 1743 |   -5.17 1872 |  Morehead St.
1059  Stella Sakalas            =  +0.85      101  |   +1.59  447 |   -0.73 2326 |  +18.28  411 |  BYU
1060  J'Adore Young             =  +0.85      309  |   +1.07  705 |   -0.22 1815 |   -4.31 1814 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Grace Slaughter           =  +0.85      395  |   +2.11  272 |   -1.26 2718 |   +6.76  931 |  Missouri
1062  Tamya Smith               =  +0.85      197  |   +1.75  393 |   -0.90 2455 |   +1.22 1377 |  Memphis
1063  Jada Gay                  =  +0.84      182  |   -0.39 1906 |   +1.23  503 |   +9.62  759 |  Southern Miss.
1064  Kate Wernli               =  +0.84      191  |   +0.85  832 |   -0.01 1587 |   -0.99 1561 |  New Mexico
1065  Ashley Singhateh          =  +0.84      314  |   +0.80  870 |   +0.04 1532 |   +1.80 1330 |  Indiana St.
1066  Alicia Mitchell           =  +0.84      100  |   +0.66  978 |   +0.18 1376 |   +8.85  803 |  Columbia
1067  Krista Lukasevica         =  +0.84      160  |   +0.24 1301 |   +0.60  964 |   +4.86 1068 |  UTEP
1068  Sofia Alonso              =  +0.84      318  |   +1.92  321 |   -1.09 2607 |   +8.02  843 |  California Baptist
1069  Maggie Taylor             =  +0.84      104  |   +0.40 1171 |   +0.43 1121 |   -3.08 1719 |  Drake
1070  Natalie Fox               =  +0.84      189  |   -0.66 2171 |   +1.50  372 |   +4.84 1069 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Praise Egharevba          =  +0.83      126  |   +0.37 1194 |   +0.47 1096 |   +2.92 1227 |  UTSA
1072  Shakira Gresham           =  +0.83      156  |   -0.22 1725 |   +1.05  614 |   -2.19 1657 |  Longwood
1073  Ines Bettencourt          =  +0.83      332  |   -0.14 1647 |   +0.97  654 |   +3.04 1223 |  Gonzaga
1074  E'Marriha Johnson         =  +0.83      149  |   +1.53  468 |   -0.71 2302 |  +12.11  633 |  Louisiana Tech
1075  Pien Steenbergen          =  +0.82      156  |   -0.02 1549 |   +0.84  750 |  +11.27  668 |  Texas A&M
1076  Simone Pelish             =  +0.82      197  |   +1.27  598 |   -0.45 2046 |   +3.23 1206 |  Villanova
1077  Justice Tramble           =  +0.82      184  |   +1.35  552 |   -0.53 2138 |   +4.86 1067 |  Northeastern
1078  Tristen Taylor            =  +0.81      265  |   +0.50 1102 |   +0.32 1228 |   +6.84  926 |  Temple
1079  Amirah Anderson           =  +0.81      278  |   +1.82  367 |   -1.00 2547 |  +21.02  337 |  Alabama
1080  Janessa Kelley            =  +0.81      136  |   -0.02 1547 |   +0.83  760 |   -9.18 2187 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Tatum West                =  +0.81      201  |   +0.37 1188 |   +0.44 1119 |   -2.19 1658 |  Northern Colo.
1082  Molly Ladwig              =  +0.81      159  |   +0.07 1465 |   +0.75  834 |   +8.51  819 |  Arizona
1083  Naya Ojukwu               =  +0.81      133  |   +0.70  946 |   +0.11 1457 |  +16.12  479 |  California
1084  Kate Amelotte             =  +0.81      134  |   -0.64 2150 |   +1.45  390 |   +3.69 1167 |  Creighton
1085  Jelena Bulajic            =  +0.81      339  |   +1.28  593 |   -0.47 2070 |   +6.25  972 |  Purdue
1086  Jocelyn Schiller          =  +0.81      229  |   +0.58 1040 |   +0.23 1309 |   -0.96 1559 |  North Dakota St.
1087  Shakara McCline           =  +0.80      211  |   -0.15 1656 |   +0.95  666 |   +8.25  831 |  Southern Ill.
1088  Amourie Porter            =  +0.80      268  |   +0.65  985 |   +0.15 1399 |   +8.02  842 |  South Fla.
1089  Jovi Lefotu               =  +0.80      208  |   -0.62 2134 |   +1.42  400 |   -3.46 1750 |  Hawaii
1090  Tyonna Bailey             =  +0.80      333  |   +0.62 1013 |   +0.18 1370 |   +6.47  950 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Reagan Wilson             =  +0.79      151  |   +0.70  949 |   +0.09 1477 |   +2.59 1250 |  Toledo
1092  Bella Hasan               =  +0.79      142  |   +0.74  917 |   +0.05 1517 |   +1.25 1375 |  Southern Utah
1093  Francesca Baldassarre     =  +0.79       84  |   +0.13 1398 |   +0.66  905 |  +24.45  249 |  Virginia Tech
1094  Sarah Owona               =  +0.79      224  |   +0.64  992 |   +0.15 1409 |   +8.89  800 |  Chattanooga
1095  Kya Hurt                  =  +0.79      119  |   +1.10  682 |   -0.31 1920 |  +13.81  563 |  UCF
1096  Brooke Winchester         =  +0.78      145  |   +0.43 1148 |   +0.35 1189 |   +1.36 1367 |  North Florida
1097  Jim'Miyah Branton         =  +0.78      187  |   -0.48 2000 |   +1.26  474 |   +9.91  734 |  Austin Peay
1098  Adriana Robles            =  +0.78      248  |   +0.12 1414 |   +0.66  896 |   -2.59 1687 |  UTSA
1099  Jessica Ajayi             =  +0.77      135  |   +0.73  923 |   +0.05 1521 |   +7.99  848 |  San Diego
1100  Josie Agnew               =  +0.77      272  |   -0.41 1926 |   +1.18  528 |   +6.97  920 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Brianne Bailey            =  +0.77      100  |   +0.42 1159 |   +0.35 1194 |   -0.67 1535 |  Montana St.
1102  Macy Spencer              =  +0.77      360  |   -0.39 1905 |   +1.16  545 |   +6.69  938 |  VCU
1103  Tatum Woodson             =  +0.77      174  |   +0.00 1528 |   +0.77  807 |   -6.16 1961 |  Belmont
1104  Kendall Perry             =  +0.77      119  |   -0.22 1743 |   +0.99  637 |  +12.11  632 |  Georgetown
1105  Allie Daniels             =  +0.77      196  |   +1.40  525 |   -0.63 2227 |   -8.78 2149 |  Wright St.
1106  Kyra Anderson             =  +0.77      193  |   +0.79  882 |   -0.02 1601 |  +19.29  380 |  Texas St.
1107  Shadasia Brackens         =  +0.76      234  |   +0.74  910 |   +0.02 1552 |   -1.49 1606 |  Old Dominion
1108  Salma Khedr               =  +0.76      222  |   -0.42 1944 |   +1.19  526 |   +7.24  903 |  UIC
1109  Juliana Rodger            =  +0.76      166  |   +1.82  360 |   -1.06 2590 |   -1.93 1638 |  Morehead St.
1110  Devin Cosgriff            =  +0.76       88  |   +0.77  896 |   -0.00 1584 |  +30.46  121 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Yakiya Milton             =  +0.76       89  |   +0.44 1144 |   +0.32 1224 |  +18.01  420 |  Clemson
1112  Whitney Hart              =  +0.76      195  |   +0.93  773 |   -0.18 1767 |   +7.48  882 |  Southern Miss.
1113  Savanna Creal             =  +0.76      212  |   +0.65  983 |   +0.10 1465 |   +1.91 1320 |  Vermont
1114  McKayla Hosley            =  +0.75      165  |   +0.69  956 |   +0.06 1509 |   -2.61 1688 |  Longwood
1115  Miriley Simon             =  +0.75      183  |   +0.78  885 |   -0.03 1611 |   -0.66 1532 |  North Dakota St.
1116  Lilli Onnela              =  +0.75      228  |   +0.22 1320 |   +0.53 1026 |   -1.84 1630 |  Davidson
1117  Ashna Tambe               =  +0.74       82  |   +0.35 1210 |   +0.39 1166 |   +8.20  833 |  Penn
1118  Melicia Nelson            =  +0.74      156  |   +0.24 1300 |   +0.50 1057 |   +0.76 1412 |  Southern Utah
1119  Amani Jenkins             =  +0.74       89  |   +0.17 1366 |   +0.57  993 |  +23.32  271 |  Virginia Tech
1120  TeSani Green              =  +0.74       85  |   +0.15 1391 |   +0.59  970 |   -0.67 1534 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Belle Ratliff             =  +0.74      172  |   +0.39 1179 |   +0.35 1195 |   -0.23 1499 |  North Florida
1122  JaNyla Bush               =  +0.74      193  |   -1.00 2442 |   +1.73  288 |   +5.67 1006 |  Missouri St.
1123  Peris Smith               =  +0.74      140  |   +0.09 1440 |   +0.65  909 |   -3.46 1749 |  Campbell
1124  Jayci Rath                =  +0.74      147  |   -0.20 1705 |   +0.93  676 |   +5.57 1014 |  St. Thomas (MN)
1125  Rebecca Osei-Owusu        =  +0.73      273  |   +0.52 1091 |   +0.21 1331 |   -7.94 2087 |  FDU
1126  Mia Kalich                =  +0.72      209  |   +0.33 1220 |   +0.39 1164 |   +3.71 1163 |  Youngstown St.
1127  Taylah Murtagh            =  +0.72      200  |   +0.08 1449 |   +0.65  913 |   -2.05 1650 |  Manhattan
1128  Payton Muma               =  +0.72      165  |   +1.33  567 |   -0.61 2206 |   -6.31 1968 |  Wyoming
1129  Angeliki Ziaka            =  +0.72      269  |   -0.41 1933 |   +1.13  561 |   +1.51 1356 |  UC Davis
1130  CJ Latta                  =  +0.72      185  |   +0.95  768 |   -0.23 1834 |   +2.59 1249 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Maria Burliga             =  +0.72      234  |   -0.53 2044 |   +1.24  492 |   +9.48  766 |  San Francisco
1132  Lia Anderson              =  +0.72      131  |   +0.31 1247 |   +0.41 1147 |   +6.40  958 |  Ga. Southern
1133  Kaemyn Bekemeier          =  +0.71      294  |   -0.72 2231 |   +1.44  398 |   +4.83 1072 |  Missouri St.
1134  Saniya Jackson            =  +0.71      182  |   +1.37  536 |   -0.66 2258 |   -7.60 2064 |  Troy
1135  Delaney White             =  +0.71      160  |   -0.40 1922 |   +1.12  568 |   +4.24 1122 |  UC Irvine
1136  Morgan Trigueiro          =  +0.71      145  |   +0.43 1152 |   +0.29 1256 |   +3.13 1214 |  Southern Utah
1137  Kyndal Graham             =  +0.71      141  |   +0.35 1213 |   +0.36 1181 |   +6.41  956 |  North Texas
1138  Neleigh Gessert           =  +0.71      207  |   +0.59 1028 |   +0.12 1440 |   +1.53 1352 |  Creighton
1139  Claire Fraser             =  +0.71      278  |   +0.83  848 |   -0.11 1695 |   +0.75 1415 |  Seattle U
1140  Shay Ijiwoye              =  +0.71      379  |   +0.88  814 |   -0.17 1761 |   -3.27 1728 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Janae Kent                =  +0.71      286  |   +0.04 1492 |   +0.67  891 |  +10.58  705 |  Texas A&M
1142  Jorey Buwalda             =  +0.70      151  |   +0.68  964 |   +0.03 1547 |   +2.39 1269 |  Green Bay
1143  Anyla Herbert             =  +0.70      262  |   +0.83  841 |   -0.13 1717 |   -0.07 1487 |  Iona
1144  Reese Zemitis             =  +0.70      290  |   +0.89  807 |   -0.20 1790 |   +1.00 1396 |  Bucknell
1145  Mia Broom                 =  +0.70      350  |   +0.49 1107 |   +0.21 1333 |   +4.08 1138 |  Columbia
1146  Emmah McAmis              =  +0.69      255  |   +1.11  674 |   -0.42 2026 |   +3.28 1200 |  ETSU
1147  Jordan Barnes             =  +0.69       96  |   +0.82  851 |   -0.13 1721 |   +5.52 1018 |  Rider
1148  Mya Kone                  =  +0.68      300  |   -0.79 2293 |   +1.48  383 |   +2.44 1262 |  Middle Tenn.
1149  Meghan Schultz            =  +0.68      158  |   -0.20 1707 |   +0.88  722 |   +3.90 1151 |  Green Bay
1150  Olivia Olson              =  +0.67      267  |   +0.32 1232 |   +0.36 1187 |   +1.68 1341 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Nevaeh Parrish            =  +0.67      109  |   +1.07  700 |   -0.40 2013 |   +4.40 1105 |  Eastern Wash.
1152  Kimora Hughes             =  +0.67      157  |   -1.21 2584 |   +1.88  234 |   -2.40 1676 |  Troy
1153  Kennedy Harris            =  +0.67      213  |   +0.33 1227 |   +0.34 1199 |  +12.17  630 |  West Virginia
1154  Tahys Da Silva            =  +0.67      238  |   -0.38 1894 |   +1.05  616 |  +10.43  708 |  Texas Tech
1155  Julia Corsentino          =  +0.67      186  |   +1.01  737 |   -0.34 1956 |   -1.05 1571 |  Marist
1156  Xai Whitfield             =  +0.67      207  |   +0.01 1524 |   +0.66  898 |   +2.44 1263 |  Middle Tenn.
1157  Millie Pearson            =  +0.67      121  |   +0.63 1004 |   +0.04 1527 |   -6.96 2009 |  Morehead St.
1158  Macey Fegan               =  +0.67      272  |   +1.06  709 |   -0.39 2005 |   -8.55 2135 |  Akron
1159  Olivia O'Meally           =  +0.67      115  |   -0.39 1907 |   +1.05  609 |   +6.91  924 |  NJIT
1160  Isla Juffermans           =  +0.66      168  |   +0.24 1298 |   +0.42 1136 |   -1.82 1629 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Layla Hays                =  +0.66       84  |   -0.24 1762 |   +0.91  696 |  +20.38  354 |  Iowa
1162  Marta Moscarella          =  +0.66      142  |   +0.81  863 |   -0.15 1740 |   +8.40  824 |  Xavier
1163  Chloe Mann                =  +0.66      281  |   +0.26 1291 |   +0.40 1154 |   +3.24 1205 |  Grand Canyon
1164  Kirston Verhulst          =  +0.66      273  |   +0.24 1302 |   +0.42 1132 |   +1.67 1342 |  Middle Tenn.
1165  Morgan Hawkins            =  +0.66      148  |   +0.80  872 |   -0.14 1732 |  -17.11 2623 |  Northern Ariz.
1166  Shelby Bowman             =  +0.65      170  |   +0.68  963 |   -0.03 1603 |   -2.52 1682 |  Western Ill.
1167  Destinee Hooks            =  +0.65      287  |   +0.07 1456 |   +0.58  987 |  +10.89  690 |  Texas Tech
1168  Megan Hollingsworth       =  +0.65      314  |   -0.35 1866 |   +1.00  631 |   +4.03 1141 |  Boston College
1169  Anastasija Veljovic       =  +0.65      260  |   -1.39 2705 |   +2.03  186 |   +1.91 1321 |  Fordham
1170  Eris Lester               =  +0.65       99  |   +0.81  864 |   -0.16 1754 |  +14.88  520 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Ally Hollifield           =  +0.64      239  |   -0.28 1797 |   +0.92  682 |   +9.23  781 |  Western Caro.
1172  Raven Preston             =  +0.64      196  |   +0.83  844 |   -0.19 1778 |   -0.17 1496 |  App State
1173  Karolina Padilla          =  +0.64      134  |   -0.74 2246 |   +1.38  420 |   -9.37 2197 |  Denver
1174  Jordin Richardson         =  +0.64      130  |   -0.41 1929 |   +1.05  610 |   -2.27 1664 |  Radford
1175  Dakota Nap                =  +0.64      151  |   -0.28 1799 |   +0.92  686 |   +6.21  974 |  Weber St.
1176  Milana Nenadic            =  +0.64      108  |   +1.29  590 |   -0.65 2251 |   +0.72 1421 |  Seattle U
1177  Antonicia Moultrie        =  +0.63      143  |   -0.21 1722 |   +0.85  746 |   -0.46 1515 |  Ohio
1178  Kamryn Doty               =  +0.63      220  |   -0.54 2057 |   +1.18  534 |   +0.31 1461 |  Elon
1179  Aubree Hupp               =  +0.63      217  |   -0.18 1686 |   +0.81  781 |   -1.41 1598 |  Canisius
1180  Gia Vukona                =  +0.63      107  |   -0.18 1688 |   +0.81  777 |   +3.44 1185 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Amit Arieli               =  +0.63      169  |   +0.76  902 |   -0.12 1708 |   -4.93 1860 |  Campbell
1182  Sharnecce Currie-Jelks    =  +0.63      281  |   +1.15  656 |   -0.51 2117 |   +6.69  937 |  Murray St.
1183  Allie Ziebell             =  +0.63      146  |   +0.81  865 |   -0.18 1768 |   +7.38  891 |  UConn
1184  Luisa Vydrova             =  +0.63      252  |   -0.43 1955 |   +1.06  599 |   +2.63 1247 |  Yale
1185  Greta Ramon               =  +0.62      143  |   -0.39 1914 |   +1.01  629 |   -2.38 1670 |  North Ala.
1186  Jyah LoVett               =  +0.62      253  |   +0.14 1392 |   +0.48 1077 |   +0.05 1479 |  Toledo
1187  Katie Diao                =  +0.62      132  |   +0.61 1016 |   +0.01 1565 |   +4.48 1100 |  Yale
1188  Trinity Rowe              =  +0.62      236  |   +1.21  622 |   -0.60 2196 |   +2.53 1254 |  Western Ky.
1189  Kameryn Dorsey            =  +0.61      253  |   -0.22 1728 |   +0.83  761 |   +0.60 1433 |  Binghamton
1190  Maria Konstantinidou      =  +0.61      107  |   +0.16 1377 |   +0.46 1101 |   +4.31 1112 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Taliah Cornish            =  +0.61       87  |   +0.36 1200 |   +0.25 1283 |   +3.15 1211 |  Charlotte
1192  Mahli Abdouch             =  +0.61      242  |   +1.10  676 |   -0.49 2098 |   -1.00 1562 |  South Dakota St.
1193  Mackenzie Wright-Rawls    =  +0.61      233  |   -0.25 1765 |   +0.86  738 |   +5.91  989 |  NJIT
1194  Gabby Casey               =  +0.61      302  |   +0.89  812 |   -0.28 1880 |   -3.86 1777 |  Saint Joseph's
1195  Ava Sawi                  =  +0.60      182  |   -0.27 1792 |   +0.88  723 |  +10.20  719 |  Furman
1196  Mariyah Noel              =  +0.60      182  |   -0.82 2309 |   +1.42  404 |   +5.42 1026 |  Kansas
1197  Laia Crespin Pastor       =  +0.60      295  |   +0.81  858 |   -0.22 1813 |   +5.70 1004 |  VCU
1198  Cambree Blackham          =  +0.60      262  |   -0.69 2202 |   +1.29  461 |   +0.10 1476 |  Utah Valley
1199  Alex Couch                =  +0.60       81  |   +0.87  816 |   -0.28 1875 |   -0.96 1558 |  Drake
1200  Justice Zimmerman         =  +0.60      100  |   -0.57 2086 |   +1.16  540 |  +12.54  615 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Aolani Woldai             =  +0.60      201  |   -0.68 2197 |   +1.28  469 |   +5.54 1017 |  UTEP
1202  Madisyn Jordan            =  +0.60      113  |   -0.07 1592 |   +0.67  892 |   +9.14  786 |  Wake Forest
1203  Jaidyn Gunter             =  +0.60      125  |   -0.16 1671 |   +0.76  819 |   +6.25  971 |  Cincinnati
1204  Angelina Hodgens          =  +0.60       95  |   -0.23 1748 |   +0.82  770 |   -8.36 2119 |  Sacred Heart
1205  Mearah Whitehead          =  +0.59      271  |   +0.79  881 |   -0.20 1789 |   -3.55 1754 |  Wofford
1206  Erica Moon                =  +0.59      262  |   +0.18 1354 |   +0.42 1140 |   +3.91 1150 |  Georgia Tech
1207  Shorna Preston            =  +0.59      112  |   -1.14 2536 |   +1.73  292 |   +5.78  999 |  FIU
1208  Addisen Mastriano         =  +0.59       94  |   +0.20 1329 |   +0.39 1165 |   -2.02 1645 |  Detroit Mercy
1209  Kimmie Hicks              =  +0.59      131  |   +0.56 1056 |   +0.03 1539 |  +11.33  665 |  UNCW
1210  Stella Szabo              =  +0.59      203  |   +1.03  732 |   -0.44 2039 |   -5.83 1935 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Sadie Sin                 =  +0.59      212  |   +1.07  704 |   -0.48 2083 |   +4.16 1131 |  UC San Diego
1212  Kaitlyn Duhon             =  +0.58      245  |   +0.65  982 |   -0.07 1648 |   +7.39  889 |  Auburn
1213  Sienna Dauer              =  +0.58      181  |   -0.39 1910 |   +0.97  655 |   +9.06  793 |  UNCW
1214  Kayleigh Heckel           =  +0.58       84  |   -0.24 1763 |   +0.83  764 |   +2.50 1256 |  UConn
1215  Macie Taylor              =  +0.58      306  |   +0.66  979 |   -0.08 1657 |   +1.74 1336 |  Cleveland St.
1216  Reagan Hurst              =  +0.58      187  |   +1.21  620 |   -0.63 2230 |   +1.32 1369 |  Massachusetts
1217  Jocelyne Grier            =  +0.58      417  |   +0.35 1212 |   +0.23 1307 |   +3.95 1145 |  Boston College
1218  Vienna Murray             =  +0.58      102  |   +0.78  886 |   -0.20 1794 |  +24.73  240 |  Oklahoma
1219  Kyra Bruyndoncx           =  +0.58      256  |   +0.10 1429 |   +0.48 1080 |   -0.11 1492 |  Davidson
1220  Aryelle Stevens           =  +0.58      165  |   +0.90  799 |   -0.33 1933 |  -11.08 2301 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Arianna Jackson           =  +0.57      304  |   -0.00 1531 |   +0.58  989 |  +12.34  624 |  Iowa St.
1222  Aiyanna Perkins           =  +0.57      254  |   -0.37 1887 |   +0.95  669 |   -0.71 1539 |  Massachusetts
1223  Caroline Dotsey           =  +0.57      245  |   +0.91  794 |   -0.33 1942 |   -0.94 1555 |  Massachusetts
1224  PATIENCE JOHN             =  +0.57      113  |   +0.37 1192 |   +0.20 1344 |  -11.17 2309 |  UMES
1225  Hailee Swain              =  +0.57      396  |   +0.42 1157 |   +0.15 1406 |   -3.60 1760 |  Stanford
1226  Mahogany Chandler-Roberts =  +0.57      433  |   +1.37  542 |   -0.80 2380 |   +8.02  844 |  UCF
1227  Neenah George             =  +0.57      208  |   +1.09  687 |   -0.52 2120 |   -4.76 1850 |  Northern Colo.
1228  Avery Sussex              =  +0.57      290  |   +0.66  980 |   -0.09 1672 |   +1.10 1387 |  UC Davis
1229  Rubi Gray                 =  +0.57      224  |   -0.26 1783 |   +0.83  766 |   +9.82  745 |  Fresno St.
1230  Brecken Snotherly         =  +0.56      359  |   +0.14 1397 |   +0.43 1126 |   +7.72  863 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Paige Kohler              =  +0.56      209  |   -0.77 2272 |   +1.33  445 |   +4.36 1108 |  Fairfield
1232  Bella Pucci               =  +0.56      424  |   +0.08 1452 |   +0.48 1075 |   -0.94 1554 |  Binghamton
1233  Kamille Brown             =  +0.55      200  |   +1.48  496 |   -0.93 2481 |   +1.79 1332 |  Western Ky.
1234  Alyse Aby                 =  +0.55      174  |   +0.01 1519 |   +0.54 1012 |   +1.97 1310 |  Eastern Wash.
1235  Ada Toribio               =  +0.55      349  |   +0.50 1103 |   +0.05 1516 |   +7.42  887 |  VCU
1236  Chaney Spencer            =  +0.55      167  |   +0.07 1459 |   +0.47 1084 |  +16.39  472 |  Texas A&M
1237  Ariana Meriedy            =  +0.54      143  |   +0.77  887 |   -0.23 1838 |   +5.05 1055 |  Temple
1238  Soma Okolo                =  +0.54      100  |   +0.18 1352 |   +0.37 1179 |  +23.02  282 |  Miami (FL)
1239  Addy Horsley              =  +0.54      119  |   -0.08 1597 |   +0.62  937 |   -2.69 1692 |  Utah St.
1240  Ande'a Cherisier          =  +0.54       92  |   +0.28 1266 |   +0.26 1278 |  +21.49  323 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Shamira Morton            =  +0.54      157  |   +1.30  580 |   -0.77 2360 |   -0.33 1508 |  Seton Hall
1242  Rose Simpson              =  +0.54      185  |   +0.73  920 |   -0.20 1791 |   +0.19 1469 |  UNC Greensboro
1243  Theresa Biladi            =  +0.53      269  |   +0.64  994 |   -0.11 1694 |   -7.28 2038 |  FDU
1244  Zoe Shaw                  =  +0.53       85  |   +0.25 1296 |   +0.28 1257 |  +16.38  473 |  UC Santa Barbara
1245  Miyah Brown               =  +0.53      261  |   +0.35 1211 |   +0.17 1377 |   +6.88  925 |  UIC
1246  Aurora Almón              =  +0.52       96  |   -0.32 1837 |   +0.85  749 |   +9.86  741 |  Florida
1247  E'Zaria Adams             =  +0.52      166  |   +1.81  370 |   -1.28 2730 |   +0.42 1449 |  IU Indy
1248  Naylee Cortes             =  +0.52      141  |   -0.10 1613 |   +0.62  936 |   +9.72  752 |  UNCW
1249  Nia Scott                 =  +0.52      279  |   -0.08 1599 |   +0.60  956 |   +5.59 1012 |  Bryant
1250  Kira Reynolds             =  +0.52      145  |   -0.39 1911 |   +0.91  693 |  +12.03  635 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Chelsea Bishop            =  +0.52      148  |   +0.65  989 |   -0.13 1715 |   +1.18 1378 |  UT Arlington
1252  Evelyn Shane              =  +0.51      187  |   +0.67  971 |   -0.16 1750 |   +6.78  929 |  Saint Louis
1253  Komari Booker             =  +0.51       91  |   +0.72  926 |   -0.21 1808 |   +4.29 1118 |  NIU
1254  Indiah Hutchinson         =  +0.51       99  |   +0.53 1078 |   -0.02 1595 |   +0.08 1477 |  Howard
1255  Hillary Dawson            =  +0.51      159  |   -0.01 1538 |   +0.52 1034 |  +12.49  616 |  Louisiana Tech
1256  Cyriah Griffin            =  +0.50      217  |   -0.55 2069 |   +1.06  601 |   +6.94  922 |  VCU
1257  Lea Bartelme              =  +0.50      212  |   +0.18 1353 |   +0.33 1218 |   +6.71  936 |  Maryland
1258  Talia Maxwell             =  +0.50      180  |   +1.71  405 |   -1.21 2685 |   -0.69 1537 |  Cal St. Fullerton
1259  Krystal Arnason           =  +0.50      217  |   -0.10 1611 |   +0.60  963 |   +2.91 1228 |  Idaho St.
1260  Taia McMechan             =  +0.50      153  |   +0.86  826 |   -0.36 1976 |   -1.81 1627 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  752 |   -0.48 2084 |   -4.15 1804 |  American
1262  Imani Daniel              =  +0.50      273  |   +0.09 1439 |   +0.41 1150 |   +1.03 1395 |  Louisiana
1263  Samara Morrow             =  +0.49      145  |   +1.48  497 |   -0.99 2531 |  +10.81  694 |  Abilene Christian
1264  Raina McGowens            =  +0.49      289  |   +0.01 1522 |   +0.49 1071 |   +8.83  804 |  Furman
1265  Cora Horvath              =  +0.49      208  |   +0.76  897 |   -0.27 1870 |   -2.31 1665 |  East Texas A&M
1266  Keiara Gregory            =  +0.49      112  |   -0.61 2129 |   +1.11  572 |   +3.78 1160 |  Bethune-Cookman
1267  Abbey Vallance            =  +0.49      153  |   -1.53 2788 |   +2.02  192 |   +2.32 1275 |  St. Thomas (MN)
1268  Destiny Thomas            =  +0.49      217  |   +0.59 1030 |   -0.10 1679 |   +1.46 1361 |  Memphis
1269  Karrington Asp            =  +0.49      231  |   +0.34 1217 |   +0.15 1403 |   -2.68 1691 |  North Dakota St.
1270  Marta Fernandez           =  +0.49      191  |   +0.31 1238 |   +0.18 1374 |   +2.94 1226 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Danni Scully              =  +0.49      103  |   +0.98  750 |   -0.49 2100 |   +3.05 1219 |  Ohio
1272  Taelar Felton             =  +0.49      134  |   -0.04 1566 |   +0.53 1025 |  -22.89 2852 |  Southern U.
1273  Alexis Leyva              =  +0.48      303  |   -0.27 1790 |   +0.75  823 |   -2.92 1707 |  Wichita St.
1274  Erica Carr                =  +0.48      203  |   +0.43 1151 |   +0.06 1511 |  -11.83 2352 |  Northwestern St.
1275  Cate Carlson              =  +0.48      216  |   +0.06 1467 |   +0.42 1133 |   -1.29 1592 |  Radford
1276  Aili Tanke                =  +0.48      295  |   -0.20 1704 |   +0.68  885 |   -8.08 2098 |  Nevada
1277  Abby Krzewinski           =  +0.48       89  |   -0.60 2120 |   +1.08  582 |   -0.55 1524 |  North Dakota St.
1278  Amya Moody                =  +0.48       99  |   +0.30 1250 |   +0.17 1378 |   -1.64 1615 |  CSUN
1279  Dorja Zaja                =  +0.48      125  |   -0.20 1710 |   +0.68  886 |  +11.47  659 |  Wisconsin
1280  Jala Wilson               =  +0.47      179  |   -0.63 2143 |   +1.11  570 |   +5.13 1047 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Kyra Perkins              =  +0.47      162  |   +0.53 1076 |   -0.06 1639 |   +4.93 1063 |  Ga. Southern
1282  Jeriyah Baines            =  +0.47       88  |   +0.50 1097 |   -0.03 1610 |   -4.53 1829 |  East Texas A&M
1283  Mable Doumbia             =  +0.47      150  |   -0.06 1580 |   +0.53 1024 |   +1.51 1355 |  FIU
1284  Ericka Huggins            =  +0.47      107  |   +1.03  728 |   -0.57 2169 |   -0.75 1543 |  Northern Colo.
1285  Hannah Linthacum          =  +0.46      195  |   +0.48 1111 |   -0.02 1592 |   +5.36 1031 |  Missouri St.
1286  Claire Sheppard           =  +0.46      158  |   -0.07 1590 |   +0.53 1023 |   -0.72 1541 |  South Dakota St.
1287  Meredith Tippner          =  +0.46      337  |   -0.14 1651 |   +0.60  957 |   +7.01  915 |  High Point
1288  Jayla Hearp               =  +0.46      228  |   +0.79  878 |   -0.34 1946 |   -3.21 1725 |  East Carolina
1289  Ariadna Termis            =  +0.45      265  |   +0.20 1336 |   +0.26 1277 |   +2.41 1266 |  Georgia Tech
1290  Quinn Vice                =  +0.45      230  |   +0.76  901 |   -0.30 1909 |   -5.47 1903 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Kanija Daniel             =  +0.45      217  |   +0.13 1400 |   +0.32 1226 |  +16.45  467 |  Tulane
1292  Vera Söderblom            =  +0.45      147  |   -0.10 1609 |   +0.55 1011 |   +1.46 1362 |  USC Upstate
1293  Elisha Dykstra            =  +0.44      105  |   -0.37 1885 |   +0.81  778 |   -3.81 1775 |  Lindenwood
1294  Isabella Wesley           =  +0.44      265  |   +0.55 1057 |   -0.11 1687 |   -0.90 1551 |  Brown
1295  Grace Galbavy             =  +0.44      222  |   -1.33 2666 |   +1.77  268 |   +6.46  951 |  Wake Forest
1296  Saniya Jones              =  +0.44       85  |   +0.31 1246 |   +0.14 1419 |   +1.44 1363 |  Howard
1297  Stella Mavuanga           =  +0.44      148  |   +0.23 1308 |   +0.21 1329 |   +5.97  985 |  Xavier
1298  Diamond Watters           =  +0.44      134  |   +0.79  879 |   -0.36 1965 |   -0.66 1530 |  Towson
1299  Kamari Sims               =  +0.44      225  |   +0.72  928 |   -0.29 1891 |   +3.17 1210 |  George Washington
1300  Haven Joseph              =  +0.43      134  |   -0.55 2061 |   +0.98  644 |  -14.98 2525 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Caroline Mullins          =  +0.43      170  |   +1.00  743 |   -0.57 2173 |   +0.94 1400 |  Coastal Carolina
1302  Jordyn DeVaughn           =  +0.43      302  |   +0.57 1048 |   -0.14 1725 |   +2.81 1234 |  Air Force
1303  Lizzy Gruber              =  +0.43      270  |   +1.16  653 |   -0.73 2312 |   -2.82 1702 |  Maine
1304  Tristan Rickenbacker      =  +0.43      143  |   +0.44 1143 |   -0.00 1585 |   -3.38 1739 |  East Carolina
1305  Sydney White              =  +0.43      204  |   -0.11 1630 |   +0.54 1013 |   +3.99 1143 |  Weber St.
1306  Solenne Olenga            =  +0.42      187  |   +0.55 1062 |   -0.12 1707 |   -6.01 1948 |  Lamar University
1307  Grace Sundback            =  +0.42      165  |   -0.18 1690 |   +0.60  959 |   +4.41 1104 |  Siena
1308  Jaelynn Housey            =  +0.42      254  |   -0.45 1962 |   +0.87  728 |   -3.35 1734 |  Fla. Atlantic
1309  Mary-Kate Tshibuabua      =  +0.42      262  |   +0.73  924 |   -0.31 1915 |   +4.13 1133 |  George Mason
1310  Brianna Byars             =  +0.42      399  |   +1.17  648 |   -0.75 2346 |   +2.40 1268 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Gracyn Lovette            =  +0.42      343  |   +0.33 1224 |   +0.09 1478 |   -4.62 1838 |  Lehigh
1312  Opal Bird                 =  +0.42      282  |   -0.22 1742 |   +0.64  922 |   +6.13  978 |  Wake Forest
1313  Anna Kunzwiler            =  +0.41      203  |   -0.08 1598 |   +0.50 1060 |   +0.67 1427 |  Bucknell
1314  Akeelah Lafleur           =  +0.41       92  |   -0.31 1826 |   +0.72  847 |   +0.74 1418 |  Towson
1315  Ari Woodard               =  +0.41      251  |   +1.05  716 |   -0.64 2234 |   -0.09 1488 |  Seton Hall
1316  Kaylah Thornton           =  +0.41      205  |   -0.09 1604 |   +0.50 1056 |   -9.67 2217 |  Akron
1317  Breauna Ware              =  +0.41      273  |   -0.11 1623 |   +0.52 1039 |   +6.02  983 |  Wake Forest
1318  Markayla Holland          =  +0.41      274  |   -0.45 1961 |   +0.85  740 |   +2.25 1283 |  Ga. Southern
1319  Cherie Spencer            =  +0.41      224  |   +0.12 1411 |   +0.29 1252 |   +5.81  996 |  North Texas
1320  Anna Stromberg            =  +0.40      110  |   +0.53 1077 |   -0.13 1718 |   -1.81 1628 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Autumn McCall             =  +0.40      163  |   -0.07 1587 |   +0.47 1091 |   +1.97 1311 |  St. Thomas (MN)
1322  Diann Jackson             =  +0.40      198  |   +0.52 1088 |   -0.12 1710 |   -5.70 1925 |  Buffalo
1323  Celeste Harper            =  +0.40      185  |   +0.07 1461 |   +0.33 1216 |   -1.48 1604 |  Manhattan
1324  Natalie Ramsey            =  +0.40       85  |   -0.22 1741 |   +0.62  942 |   +7.29  897 |  South Dakota
1325  Jestiny Dixon             =  +0.39      176  |   -1.12 2522 |   +1.51  365 |  -23.71 2871 |  Southern U.
1326  Layla-J Cameron           =  +0.39       94  |   +0.15 1387 |   +0.24 1295 |   -4.08 1797 |  Central Ark.
1327  Sophia Askew-Goncalves    =  +0.39      115  |   +0.59 1026 |   -0.20 1795 |  -11.01 2296 |  Grambling
1328  Alexandra Cummins         =  +0.39      190  |   +0.54 1073 |   -0.15 1737 |   +2.14 1295 |  UC San Diego
1329  Elizabeth Gentry          =  +0.39      236  |   -1.43 2727 |   +1.81  255 |   +1.18 1380 |  Utah Valley
1330  Emma Blair                =  +0.39      160  |   -0.23 1747 |   +0.61  948 |   +0.86 1405 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Emily Eadie               =  +0.38      198  |   +0.23 1313 |   +0.15 1400 |   +3.14 1213 |  Princeton
1332  Teagan Mallegni           =  +0.38      279  |   +0.37 1189 |   +0.01 1569 |  +11.28  666 |  Wisconsin
1333  Taryn Campbell            =  +0.38      227  |   +0.58 1037 |   -0.20 1792 |   -6.71 1993 |  Central Conn. St.
1334  Makayla Presser-Palmer    =  +0.38      234  |   -0.04 1564 |   +0.42 1135 |   +0.89 1403 |  Arizona
1335  Jaeda Murphy              =  +0.38      292  |   -0.34 1849 |   +0.71  856 |   -4.02 1792 |  Milwaukee
1336  Sumayah Sugapong          =  +0.37      287  |   +0.41 1168 |   -0.03 1615 |   +3.37 1194 |  Arizona
1337  Dayana Mendes             =  +0.37      149  |   +0.63 1002 |   -0.26 1863 |  +20.67  345 |  Miami (FL)
1338  Jada Williams             =  +0.37      168  |   +0.74  908 |   -0.38 1989 |   -6.46 1980 |  Milwaukee
1339  Brooke Suttle             =  +0.36      311  |   +0.55 1059 |   -0.18 1772 |   +4.49 1098 |  Penn
1340  Ilse de Vries             =  +0.36      155  |   +0.20 1332 |   +0.16 1391 |   -1.94 1639 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Sanaa Tripp               =  +0.36      135  |   -0.46 1973 |   +0.82  769 |  +12.25  625 |  St. John's (NY)
1342  Reagan Bender             =  +0.36      113  |   +0.17 1362 |   +0.19 1362 |  +19.77  370 |  Louisville
1343  Micah O'Dell              =  +0.35      264  |   -1.08 2503 |   +1.43  399 |   +3.26 1202 |  Mercer
1344  Zoe Stewart               =  +0.35      383  |   +0.17 1360 |   +0.17 1380 |   -0.42 1514 |  Howard
1345  Anna Wypych               =  +0.34      103  |   -0.18 1693 |   +0.52 1033 |  +20.23  357 |  Michigan St.
1346  Lucia France              =  +0.34      153  |   +0.21 1324 |   +0.13 1433 |   +3.04 1221 |  ETSU
1347  Caitie Gingras            =  +0.34       93  |   +1.07  702 |   -0.73 2324 |   -1.76 1623 |  Eastern Wash.
1348  Hilary Fuller             =  +0.34      118  |   -0.67 2178 |   +1.00  630 |  +11.01  681 |  Oregon
1349  Chauncey Andersen         =  +0.33      160  |   -0.49 2015 |   +0.83  765 |   +8.86  802 |  UC Santa Barbara
1350  Bailey Timmons            =  +0.33      227  |   -0.54 2056 |   +0.88  724 |   +1.15 1382 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Olivia Leung              =  +0.33      329  |   +0.45 1133 |   -0.12 1703 |   +0.84 1407 |  Dayton
1352  Jaidyn Harper             =  +0.33       87  |   -0.73 2233 |   +1.05  604 |   +4.24 1123 |  ETSU
1353  Anna Gooden               =  +0.33      234  |   +0.27 1280 |   +0.06 1508 |   +7.56  875 |  Kansas
1354  Emmy Stout                =  +0.33      199  |   -0.67 2182 |   +1.00  635 |   -3.61 1761 |  Liberty
1355  Dionne Madjo              =  +0.33      211  |   +0.29 1261 |   +0.04 1536 |   +4.72 1083 |  San Diego St.
1356  Seleh Harmon              =  +0.32      245  |   +1.08  695 |   -0.76 2350 |   +1.04 1393 |  Pepperdine
1357  Keira Scott               =  +0.32      190  |   -0.33 1840 |   +0.65  911 |  +12.01  636 |  Syracuse
1358  Tamia Watkins             =  +0.32      251  |   +0.41 1167 |   -0.09 1666 |   -0.31 1507 |  Elon
1359  Madison Lepley            =  +0.32      131  |   -0.20 1706 |   +0.52 1042 |   -2.02 1647 |  Purdue Fort Wayne
1360  Georgia Simonsen          =  +0.32      200  |   -0.17 1680 |   +0.49 1066 |   -1.87 1633 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Avery Mier                =  +0.32       99  |   -0.71 2227 |   +1.03  622 |   -1.86 1632 |  Central Ark.
1362  Chinenye Odenigbo         =  +0.31      200  |   +0.23 1305 |   +0.08 1492 |   -0.09 1489 |  Massachusetts
1363  Jada Hunter               =  +0.31      218  |   -0.84 2327 |   +1.15  549 |   +7.23  904 |  Fresno St.
1364  Claudia Clement Marsan    =  +0.31       86  |   +0.69  960 |   -0.37 1987 |   -0.06 1486 |  Marist
1365  Mackenzie Shivers         =  +0.31      106  |   +0.12 1408 |   +0.19 1355 |   +7.69  865 |  Oregon St.
1366  Shirel Nahum              =  +0.31      200  |   +0.44 1141 |   -0.13 1712 |   +3.09 1216 |  UC Irvine
1367  Grace Booth               =  +0.31      247  |   +0.37 1196 |   -0.06 1636 |   +0.86 1406 |  USC Upstate
1368  Marina Radocaj            =  +0.31      117  |   -0.69 2199 |   +1.00  636 |   -5.52 1911 |  Pacific
1369  Anisa Akinola             =  +0.31      181  |   -1.45 2744 |   +1.76  272 |   -2.97 1710 |  Queens (NC)
1370  Yana Karamfilova          =  +0.31      159  |   +0.06 1472 |   +0.25 1284 |   -5.97 1946 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Anjanae Richardson        =  +0.31      272  |   +0.91  792 |   -0.60 2203 |   +0.31 1462 |  Memphis
1372  Jasmynne Gibson           =  +0.31      221  |   +0.51 1092 |   -0.21 1806 |   +9.96  732 |  UCF
1373  Jasmine Timmerson         =  +0.30      134  |   +0.08 1450 |   +0.23 1308 |   +2.59 1251 |  Davidson
1374  Jayla Constant            =  +0.30      260  |   +0.05 1478 |   +0.25 1281 |   -3.73 1771 |  UNLV
1375  Amor Harris               =  +0.30      155  |   +0.31 1249 |   -0.00 1580 |   +2.87 1231 |  George Washington
1376  Angelina Pelayo           =  +0.30      126  |   -0.26 1781 |   +0.56 1001 |   -4.02 1793 |  Wofford
1377  AVERY.HURST               =  +0.30      255  |   +0.67  975 |   -0.36 1978 |   -9.71 2222 |  Kansas City
1378  Ines Zounia               =  +0.30      123  |   +0.69  959 |   -0.38 1999 |   +3.24 1204 |  Grand Canyon
1379  Esther Rodellar           =  +0.30      166  |   +0.17 1358 |   +0.13 1432 |   -3.72 1770 |  Sam Houston
1380  Cate MacDonald            =  +0.30      243  |   +0.58 1039 |   -0.28 1878 |   +1.96 1315 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Karissa Antoine           =  +0.30      208  |   +0.40 1172 |   -0.10 1684 |   +3.68 1171 |  Siena
1382  Delainey Miller           =  +0.30      217  |   +0.58 1036 |   -0.28 1884 |   +3.87 1153 |  Santa Clara
1383  Camryn O'Neil             =  +0.30      178  |   +0.10 1422 |   +0.19 1354 |   -8.67 2140 |  Jackson St.
1384  Ella Wigal                =  +0.30      162  |   -1.18 2562 |   +1.48  385 |   -5.20 1876 |  Winthrop
1385  Nayli Padilla             =  +0.30      260  |   +0.04 1491 |   +0.25 1279 |   +2.26 1281 |  San Diego St.
1386  Adrianna Gonzalez         =  +0.29      292  |   +1.16  651 |   -0.86 2425 |   -0.38 1512 |  Iona
1387  Mason Quinn               =  +0.29      255  |   +1.25  609 |   -0.95 2502 |   +2.05 1304 |  Boise St.
1388  Fanta Kone                =  +0.29      198  |   -0.49 2013 |   +0.79  798 |   -2.75 1696 |  Sam Houston
1389  Carmaya Bowman            =  +0.29      117  |   -0.31 1830 |   +0.60  953 |   -1.03 1566 |  Mercyhurst
1390  Carrington Jones          =  +0.29      291  |   +0.41 1170 |   -0.12 1696 |  -14.98 2526 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Stanislava Kabernick      =  +0.29       90  |   +0.26 1288 |   +0.03 1541 |   +3.80 1159 |  Middle Tenn.
1392  Mia James                 =  +0.28      170  |   +0.23 1309 |   +0.05 1515 |   -3.59 1759 |  Col. of Charleston
1393  Maja Rohkohl              =  +0.28      127  |   -0.01 1542 |   +0.30 1244 |   +7.92  850 |  Duquesne
1394  Nilah Rivera              =  +0.28       90  |   +0.02 1510 |   +0.26 1275 |   -3.92 1785 |  Hampton
1395  Timberlynn Yeast          =  +0.28      103  |   +0.68  965 |   -0.40 2014 |   +2.31 1276 |  Robert Morris
1396  Rayne Wright              =  +0.28      184  |   +1.85  350 |   -1.57 2871 |   +9.11  788 |  Richmond
1397  Liv Collins               =  +0.27       96  |   +0.24 1299 |   +0.03 1544 |   -8.69 2141 |  Portland St.
1398  Jovana Jevtovic           =  +0.27      115  |   +0.46 1125 |   -0.19 1776 |  +14.20  552 |  California
1399  Sydney Huber              =  +0.27      238  |   +1.82  366 |   -1.55 2861 |   +7.34  894 |  Murray St.
1400  Evelyn McKnight           =  +0.27      204  |   +0.62 1009 |   -0.35 1958 |   +1.98 1309 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Whitney Stafford          =  +0.27      255  |   -0.17 1675 |   +0.44 1117 |  -11.03 2298 |  Kent St.
1402  Zaniyah Williams          =  +0.27       97  |   -0.15 1661 |   +0.42 1131 |   +4.39 1106 |  Auburn
1403  Adama Badjie Coly         =  +0.27      133  |   +0.28 1269 |   -0.01 1591 |   -0.26 1504 |  FIU
1404  Amaya Williams            =  +0.27      129  |   -0.30 1815 |   +0.56  998 |  +18.59  397 |  Arizona St.
1405  Jorah Eppley              =  +0.27      224  |   +0.02 1512 |   +0.25 1292 |  -10.94 2292 |  Stetson
1406  Abigail Casper            =  +0.26      163  |   +0.00 1526 |   +0.26 1271 |   -3.22 1726 |  Holy Cross
1407  Morgan Maldonado          =  +0.26      236  |   +0.70  947 |   -0.44 2038 |   +2.73 1238 |  Boise St.
1408  Avory DeCoite             =  +0.26       82  |   +0.15 1390 |   +0.12 1450 |   +0.37 1453 |  Montana
1409  Sara Schmerbach           =  +0.26      137  |   +0.74  911 |   -0.48 2081 |   +2.64 1246 |  Santa Clara
1410  Veronaye Charlton         =  +0.26      160  |   -0.48 2001 |   +0.74  835 |   +6.34  961 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Aubrey Hishaw             =  +0.26      168  |   +0.03 1500 |   +0.22 1315 |  -12.98 2419 |  Oral Roberts
1412  Jazmyne Jackson           =  +0.25      269  |   +1.32  569 |   -1.07 2599 |   +0.20 1466 |  Louisiana
1413  Khadee Hession            =  +0.25      210  |   +0.20 1327 |   +0.04 1524 |  +15.27  506 |  Tulane
1414  Ally Timm                 =  +0.24      371  |   +1.09  686 |   -0.85 2413 |   +5.26 1039 |  DePaul
1415  Paris Santacaterina       =  +0.24      149  |   -0.82 2310 |   +1.06  598 |   -4.10 1799 |  Central Ark.
1416  Lev Feiman                =  +0.24      221  |   -0.37 1886 |   +0.61  947 |   +3.67 1172 |  UC San Diego
1417  Izzy McPherson            =  +0.24      245  |   -0.25 1770 |   +0.49 1067 |   +7.30  896 |  Chattanooga
1418  Bailey Flavell            =  +0.24      305  |   +0.15 1385 |   +0.09 1483 |   -5.36 1892 |  Hawaii
1419  Grace Hintz               =  +0.24      203  |   +0.82  854 |   -0.58 2180 |   +1.99 1308 |  Weber St.
1420  Grace O'Sullivan          =  +0.24      297  |   +0.89  809 |   -0.66 2255 |   +4.17 1129 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Nevaeh Lucious            =  +0.23      153  |   -0.65 2157 |   +0.88  713 |   +4.01 1142 |  Missouri St.
1422  Rylee Bess                =  +0.23      269  |   -1.40 2715 |   +1.63  322 |   +7.17  908 |  High Point
1423  Ava Persichetti           =  +0.23      315  |   +1.11  671 |   -0.88 2443 |   +9.79  747 |  Richmond
1424  Skye Owen                 =  +0.23      133  |   +0.11 1418 |   +0.12 1443 |   +2.76 1237 |  Florida
1425  Kylie Diaz                =  +0.23      157  |   +0.06 1471 |   +0.17 1385 |   +3.31 1197 |  UMass Lowell
1426  Jordan Jones              =  +0.23      145  |   -0.34 1850 |   +0.56  999 |   +5.94  987 |  Florida
1427  Madison Austin            =  +0.22      117  |   +0.97  761 |   -0.74 2338 |  +10.59  704 |  Illinois St.
1428  Lanaijha Johnson          =  +0.22      165  |   -0.18 1684 |   +0.40 1159 |   -4.73 1847 |  Sam Houston
1429  Larissa Hubbard           =  +0.22      102  |   -1.15 2544 |   +1.37  426 |   +0.56 1437 |  Lamar University
1430  Alden Yergey              =  +0.22      179  |   +0.59 1029 |   -0.37 1983 |   +6.92  923 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Makenzie Luehring         =  +0.22      225  |   +0.74  914 |   -0.52 2128 |   -6.74 1998 |  Oakland
1432  Maya Linton               =  +0.22      117  |   +0.05 1479 |   +0.17 1387 |   -2.69 1693 |  UTSA
1433  Ava Card                  =  +0.22      130  |   +0.80  868 |   -0.58 2182 |   +9.86  740 |  Chattanooga
1434  Averi Aaron               =  +0.22      264  |   +0.47 1122 |   -0.25 1848 |   +5.61 1009 |  Purdue
1435  Savannah Curry            =  +0.22      177  |   -0.36 1872 |   +0.57  991 |   +9.28  777 |  South Fla.
1436  Cori Allen                =  +0.21      192  |   +0.30 1251 |   -0.09 1670 |   -0.11 1490 |  Dayton
1437  Geren Hawthorne           =  +0.21       86  |   -0.37 1891 |   +0.59  978 |   -6.57 1982 |  Jacksonville
1438  Isabella Casey            =  +0.21      207  |   +1.14  661 |   -0.92 2471 |   +1.96 1314 |  Bucknell
1439  Maggie Cavanaugh          =  +0.21      332  |   -0.22 1733 |   +0.43 1123 |   +5.16 1046 |  New Hampshire
1440  Ayse Melek Demirer        =  +0.21       84  |   -0.38 1893 |   +0.59  980 |  +20.84  341 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  D'Myjah Bolds             =  +0.21      295  |   +1.47  500 |   -1.26 2717 |   +5.58 1013 |  Saint Louis
1442  Eva Levingston            =  +0.21      160  |   +0.39 1178 |   -0.18 1773 |   -0.23 1501 |  Robert Morris
1443  Kennedy Holman            =  +0.21      114  |   -1.12 2529 |   +1.33  447 |  +10.91  687 |  Oregon
1444  Jade Rucker               =  +0.20      142  |   -1.09 2509 |   +1.29  460 |   +9.47  767 |  Austin Peay
1445  Marta Forsline            =  +0.20      250  |   +0.31 1237 |   -0.11 1692 |   +0.20 1468 |  UC Davis
1446  Johanna Flores            =  +0.20      182  |   -0.14 1653 |   +0.35 1198 |   -3.43 1747 |  Iona
1447  Shay Shippen              =  +0.20      129  |   +0.56 1055 |   -0.36 1967 |   -4.30 1813 |  Montana
1448  Aubrie Kierscht           =  +0.20      148  |   -0.70 2217 |   +0.91  694 |   +3.44 1186 |  USC Upstate
1449  Marisa Chapman            =  +0.20      241  |   -1.33 2669 |   +1.53  354 |   +1.69 1340 |  Yale
1450  Madison Roman             =  +0.20      273  |   +0.20 1335 |   +0.00 1573 |   +4.25 1120 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Maria Sánchez Pitarch     =  +0.20      248  |   -0.14 1646 |   +0.34 1204 |   -4.18 1807 |  Canisius
1452  Avery Waddington          =  +0.20      194  |   +0.91  785 |   -0.72 2308 |   -5.78 1929 |  Montana
1453  Savannah Stricker         =  +0.19      133  |   +0.08 1446 |   +0.11 1452 |   -3.03 1716 |  New Mexico
1454  Alexandra Eschmeyer       =  +0.19      291  |   -0.03 1561 |   +0.23 1312 |   -3.86 1778 |  Stanford
1455  Joniyah Bland-Fitzpatrick =  +0.19      211  |   -0.27 1785 |   +0.45 1104 |   +2.06 1303 |  Bowling Green
1456  Filippa Tilliander        =  +0.19       88  |   -1.34 2673 |   +1.53  359 |   +8.09  837 |  Oregon
1457  Julia Leach               =  +0.19      216  |   -0.93 2392 |   +1.12  567 |   +2.25 1282 |  Air Force
1458  Emma Haan                 =  +0.18      281  |   +1.45  508 |   -1.26 2721 |   -0.15 1494 |  Vermont
1459  SaBreya Monsanto          =  +0.18      141  |   -1.27 2622 |   +1.45  389 |   -0.29 1506 |  ETSU
1460  Audrey Shindelar          =  +0.18      197  |   +0.40 1176 |   -0.21 1811 |   -2.24 1660 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Julia Karpell             =  +0.18      118  |   +0.41 1166 |   -0.23 1825 |   +2.07 1302 |  Rider
1462  Daria Shishkina           =  +0.18      268  |   -0.19 1699 |   +0.37 1177 |   +2.24 1284 |  UAlbany
1463  Yanniah Boyd              =  +0.17      378  |   +0.98  749 |   -0.81 2386 |   -1.95 1641 |  Binghamton
1464  Amaya Redd                =  +0.17      183  |   -0.43 1956 |   +0.61  952 |   -0.47 1517 |  Tennessee Tech
1465  Ellie Richardson          =  +0.17      205  |   +0.23 1310 |   -0.06 1635 |   +9.32  775 |  Western Caro.
1466  Julia Wilson              =  +0.17      114  |   +1.25  606 |   -1.08 2606 |   +4.58 1096 |  Gonzaga
1467  Zhen Craft                =  +0.17      141  |   -0.05 1569 |   +0.22 1323 |  +21.41  324 |  Tennessee
1468  Kassidy Thompson          =  +0.17      193  |   -0.11 1626 |   +0.28 1259 |   +6.00  984 |  New Hampshire
1469  Torri James               =  +0.16      188  |   +0.90  801 |   -0.74 2328 |   +1.70 1338 |  Western Ky.
1470  Pahlyss Hokianga          =  +0.16      144  |   +0.03 1495 |   +0.13 1424 |   +7.77  860 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Kayla Jones               =  +0.16      266  |   +0.03 1502 |   +0.13 1425 |   +4.69 1086 |  LMU (CA)
1472  Ava Raymond               =  +0.16      187  |   +0.08 1445 |   +0.08 1490 |   +1.23 1376 |  UT Arlington
1473  Sania Richardson          =  +0.16      247  |   -0.97 2431 |   +1.13  562 |   +5.54 1016 |  Auburn
1474  Lara Alonso               =  +0.16      196  |   +0.01 1521 |   +0.15 1407 |   +0.88 1404 |  Oregon St.
1475  Norah Gessert             =  +0.15      172  |   -0.36 1881 |   +0.52 1041 |   +2.16 1292 |  Creighton
1476  Brynn Lusby               =  +0.15      119  |   -0.25 1774 |   +0.40 1157 |   -3.99 1790 |  North Ala.
1477  Ruke Ogbevire             =  +0.15      100  |   +0.05 1484 |   +0.10 1469 |   -3.65 1766 |  Sam Houston
1478  Madison Huhn              =  +0.14      106  |   +0.77  895 |   -0.62 2223 |  -11.22 2314 |  UTRGV
1479  Emilia Coleman            =  +0.14      201  |   -0.47 1990 |   +0.62  940 |   -6.43 1978 |  La Salle
1480  Claudia Lazaro            =  +0.14      234  |   -0.33 1847 |   +0.47 1085 |   -5.24 1883 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Mariah Cross              =  +0.14      178  |   +0.56 1051 |   -0.42 2033 |   +3.59 1179 |  Temple
1482  Zoli Khalil               =  +0.14      217  |   -0.11 1625 |   +0.25 1282 |   -3.76 1773 |  Towson
1483  Mia Bergstrom             =  +0.14      288  |   +0.01 1523 |   +0.13 1422 |   +4.72 1084 |  Saint Louis
1484  Zeryhia Aokuso            =  +0.14      232  |   +0.52 1090 |   -0.38 1993 |   +2.40 1267 |  Gonzaga
1485  Kate Schat                =  +0.13      161  |   +0.61 1021 |   -0.47 2075 |   +3.97 1144 |  Santa Clara
1486  Olivia Medford            =  +0.13      178  |   -0.78 2279 |   +0.91  690 |   -7.92 2086 |  Tarleton St.
1487  Tierney Kelsey            =  +0.13      247  |   +1.05  711 |   -0.93 2473 |   +0.15 1472 |  Memphis
1488  Lizzie Holder             =  +0.13      177  |   +0.03 1503 |   +0.10 1467 |   -5.09 1868 |  Navy
1489  Eleecia Carter            =  +0.12      170  |   +0.20 1334 |   -0.07 1649 |   +0.45 1445 |  UAB
1490  Lamiracle Lebon           =  +0.12      152  |   -0.22 1730 |   +0.34 1203 |   -6.35 1972 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Olivia Ostoni             =  +0.12      164  |   -0.10 1608 |   +0.22 1324 |   -4.70 1843 |  La Salle
1492  Ema Rychtecka             =  +0.12      175  |   +0.91  797 |   -0.79 2373 |   -2.06 1652 |  Delaware
1493  Cail Jahnke               =  +0.12       84  |   -0.29 1812 |   +0.41 1146 |  +13.86  560 |  Colorado
1494  Alyssa Berry              =  +0.12      158  |   +0.65  988 |   -0.53 2134 |   -0.25 1502 |  Purdue Fort Wayne
1495  Kenley McCarn             =  +0.12      307  |   +0.42 1160 |   -0.31 1912 |   -8.95 2165 |  Belmont
1496  Emma Lizotte              =  +0.11       90  |   -0.55 2068 |   +0.67  894 |   -1.94 1640 |  Holy Cross
1497  Lilli Barnes              =  +0.11      293  |   +0.81  866 |   -0.69 2289 |   -5.16 1871 |  Ball St.
1498  Jamila Ray                =  +0.11       98  |   +0.17 1359 |   -0.06 1641 |   -1.71 1619 |  Western Ky.
1499  Nicole Steiner            =  +0.11      155  |   +0.43 1149 |   -0.32 1927 |   +7.65  868 |  UC Santa Barbara
1500  Denza Allen               =  +0.11      209  |   +0.12 1413 |   -0.01 1589 |   -7.21 2034 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Sophie Nascimento         =  +0.11      243  |   -0.14 1643 |   +0.24 1296 |   -7.52 2058 |  Sacred Heart
1502  Olivia Brown              =  +0.10      228  |   +0.70  945 |   -0.60 2198 |  -11.41 2321 |  Wright St.
1503  Ava Zediker               =  +0.10      300  |   +0.45 1134 |   -0.34 1954 |   +1.50 1357 |  Creighton
1504  Ritorya Tamilo            =  +0.10      265  |   -0.15 1658 |   +0.25 1286 |   -6.03 1951 |  Hawaii
1505  Ariella Henigan           =  +0.10      310  |   -0.66 2172 |   +0.76  815 |   -1.68 1617 |  Howard
1506  Makayla Jackson           =  +0.09      348  |   -0.69 2208 |   +0.79  799 |   -1.34 1594 |  Detroit Mercy
1507  Jahzara Green             =  +0.09       93  |   -0.66 2170 |   +0.75  828 |   -5.28 1886 |  Saint Joseph's
1508  Kennedy Lee               =  +0.09      192  |   -0.60 2117 |   +0.69  873 |   +2.08 1301 |  San Diego St.
1509  Ashley Chea               =  +0.09      344  |   +1.51  482 |   -1.43 2808 |   +3.61 1177 |  Princeton
1510  Gabby Reynolds            =  +0.08      278  |   +0.55 1058 |   -0.46 2067 |   +1.87 1324 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Sophia Mindermann         =  +0.08      225  |   -0.25 1766 |   +0.33 1215 |   -6.99 2017 |  Pacific
1512  Crystal Hardy             =  +0.08      103  |   -0.73 2236 |   +0.81  786 |   -8.37 2120 |  N.C. A&T
1513  Mary Amoateng             =  +0.07      413  |   -0.11 1628 |   +0.18 1363 |   +3.38 1191 |  George Mason
1514  Kya Smith                 =  +0.07      296  |   -0.22 1732 |   +0.29 1248 |   +1.65 1345 |  Army West Point
1515  Kylee Hunt                =  +0.07      253  |   -1.06 2484 |   +1.13  560 |   -4.28 1812 |  ULM
1516  Monajah Ford              =  +0.07      318  |   -1.01 2451 |   +1.08  584 |   -2.04 1648 |  South Carolina St.
1517  Chelsy Singleton          =  +0.07      139  |   -0.34 1851 |   +0.41 1151 |   -6.06 1954 |  A&M-Corpus Christi
1518  Mya Nicholson             =  +0.07      173  |   -0.68 2190 |   +0.75  832 |  -13.81 2460 |  UNI
1519  Abby Jegede               =  +0.07      152  |   -0.88 2354 |   +0.95  667 |   -2.32 1667 |  Col. of Charleston
1520  Erica King                =  +0.07      213  |   +0.11 1415 |   -0.05 1624 |   +0.80 1409 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jordan Thomas             =  +0.07      133  |   +0.05 1481 |   +0.02 1556 |  +10.29  714 |  Georgia
1522  NaTallia Urlacher         =  +0.07      227  |   -0.77 2271 |   +0.84  754 |   -9.09 2179 |  Saint Mary's (CA)
1523  Sara Lewis                =  +0.07      292  |   +0.44 1142 |   -0.37 1985 |   +1.69 1339 |  George Washington
1524  Kayla Cleaveland          =  +0.06      288  |   -0.25 1764 |   +0.31 1232 |   +1.53 1354 |  Ga. Southern
1525  Grace Nelson              =  +0.06      174  |   -0.13 1638 |   +0.19 1356 |   +9.51  764 |  Illinois St.
1526  Morgan Sieper             =  +0.06      255  |   +0.32 1230 |   -0.26 1857 |   -5.46 1902 |  Tennessee Tech
1527  Julianna Almeida          =  +0.06      281  |   +1.75  392 |   -1.69 2921 |   -4.13 1803 |  Navy
1528  Mackenzie Chatfield       =  +0.06      327  |   +0.74  915 |   -0.68 2269 |   -5.13 1869 |  Washington St.
1529  Aleah Snead               =  +0.06      233  |   +0.18 1351 |   -0.12 1705 |   -5.20 1877 |  Saint Joseph's
1530  Kayte-Madison Bjornstad   =  +0.06      212  |   +0.71  935 |   -0.65 2253 |   -9.33 2196 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Brynn Smith               =  +0.06      114  |   -0.27 1794 |   +0.33 1208 |   +9.49  765 |  Portland
1532  Da'Brya Clark             =  +0.06      196  |   -0.19 1697 |   +0.25 1289 |   -1.34 1593 |  Charlotte
1533  Carletta Bennett          =  +0.06      316  |   +0.40 1174 |   -0.34 1953 |   -1.18 1583 |  Binghamton
1534  Jaety Mandaquit           =  +0.05      153  |   -0.22 1726 |   +0.27 1266 |   +3.70 1165 |  Sacramento St.
1535  Alanna Benoit             =  +0.05      159  |   -0.38 1898 |   +0.43 1124 |   -5.88 1941 |  Quinnipiac
1536  Emma Hart                 =  +0.05      162  |   -0.63 2147 |   +0.68  878 |  -14.46 2495 |  Denver
1537  Holland Harris            =  +0.05      135  |   -0.44 1958 |   +0.49 1068 |  +10.90  689 |  Clemson
1538  Jenna Villa               =  +0.05      287  |   +0.54 1065 |   -0.49 2103 |   +0.75 1414 |  Oregon St.
1539  Taliah Lee                =  +0.04      177  |   +0.60 1023 |   -0.56 2162 |   -9.76 2227 |  Lipscomb
1540  Savannah Scott            =  +0.04      104  |   +0.27 1279 |   -0.22 1824 |   +5.41 1027 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Emma Zuccon               =  +0.04      151  |   +0.52 1084 |   -0.48 2091 |   -1.76 1624 |  UAlbany
1542  Mallory Heise             =  +0.04       82  |   -1.45 2747 |   +1.49  374 |   +0.62 1430 |  St. Bonaventure
1543  Taja Bennett              =  +0.04      108  |   +0.06 1474 |   -0.02 1593 |   -2.33 1668 |  SFA
1544  Madison Eddings           =  +0.04      130  |   -0.20 1708 |   +0.24 1300 |   -8.50 2132 |  Jackson St.
1545  Maria Messling            =  +0.04      172  |   +0.34 1218 |   -0.30 1908 |   -3.10 1722 |  Western Ill.
1546  Maeva GAUFFRENET          =  +0.04      157  |   -0.23 1754 |   +0.27 1263 |   +1.49 1358 |  Idaho St.
1547  Norah Clark               =  +0.04      252  |   -0.59 2109 |   +0.63  931 |  -10.16 2251 |  Wyoming
1548  Oralye Kiefer             =  +0.03      212  |   +0.24 1304 |   -0.20 1799 |   -6.08 1955 |  Sacred Heart
1549  Jorynn Ross               =  +0.03      123  |   +0.27 1278 |   -0.24 1842 |  +11.50  657 |  Houston
1550  Brynna Pukis              =  +0.03      166  |   -1.23 2605 |   +1.26  478 |   +8.74  808 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Summah Hanson             =  +0.02      157  |   -0.70 2214 |   +0.72  852 |   +2.37 1272 |  UC Irvine
1552  Anna Habra                =  +0.02      247  |   -0.78 2283 |   +0.80  790 |  -12.05 2364 |  Eastern Mich.
1553  Cortney Howell            =  +0.02      132  |   -0.72 2228 |   +0.74  839 |   -3.36 1736 |  Manhattan
1554  Amani Williams            =  +0.01       92  |   -0.03 1552 |   +0.04 1529 |   -6.74 1997 |  ULM
1555  Janyah Bohanon            =  +0.01      310  |   +0.57 1046 |   -0.56 2167 |  -12.72 2404 |  Eastern Ill.
1556  Mya Moore                 =  +0.01      123  |   -0.67 2184 |   +0.68  889 |   +3.38 1190 |  Xavier
1557  Emani Bennett             =  -0.00      340  |   +1.11  672 |   -1.11 2626 |   -8.09 2101 |  Kansas City
1558  Aniyah Riddell            =  -0.01      100  |   +0.49 1105 |   -0.50 2107 |   +7.20  906 |  Idaho
1559  Neso Anisiobi             =  -0.01      205  |   +0.31 1239 |   -0.33 1932 |   -8.97 2166 |  Little Rock
1560  Frances Ulysse            =  -0.02      205  |   +1.24  614 |   -1.26 2716 |   -1.75 1622 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Olivia McGhee             =  -0.02      160  |   -0.38 1903 |   +0.36 1183 |   +6.30  966 |  Virginia
1562  Idaysia Mercer            =  -0.02      139  |   -0.16 1672 |   +0.14 1417 |   -3.67 1767 |  Longwood
1563  Zuri Ransom               =  -0.02      179  |   -0.84 2329 |   +0.82  771 |   -2.13 1656 |  Western Mich.
1564  Caia Rose                 =  -0.03      184  |   -0.30 1813 |   +0.27 1268 |  +10.95  685 |  Wisconsin
1565  Teagan Erickson           =  -0.03       96  |   +0.39 1181 |   -0.42 2029 |   -5.84 1937 |  Montana St.
1566  Luna Ueda                 =  -0.03      276  |   -0.53 2042 |   +0.49 1063 |   +0.27 1465 |  Eastern Ky.
1567  Janna Vogelaar            =  -0.03      205  |   +0.12 1407 |   -0.16 1745 |   -3.75 1772 |  Col. of Charleston
1568  KaMyra Barber             =  -0.03      191  |   +0.03 1505 |   -0.06 1640 |   +2.69 1243 |  North Texas
1569  Halle Dolliver            =  -0.04      280  |   +0.77  891 |   -0.81 2387 |   -4.74 1848 |  Omaha
1570  Gianna Angiolet           =  -0.04      198  |   +0.07 1458 |   -0.11 1691 |   -9.71 2223 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Lucia Sotelo Miguez       =  -0.04       87  |   -0.63 2139 |   +0.59  976 |   +0.61 1431 |  VCU
1572  Ivy Brown                 =  -0.04      213  |   -0.63 2148 |   +0.59  973 |   +7.21  905 |  Fresno St.
1573  Aicha Bah                 =  -0.04      192  |   -0.18 1695 |   +0.14 1416 |   -5.21 1878 |  Washington St.
1574  Aliyah Green              =  -0.05      137  |   -0.51 2034 |   +0.47 1092 |  -10.04 2245 |  North Dakota
1575  Layla Gold                =  -0.05      194  |   -0.42 1943 |   +0.38 1175 |   -8.80 2153 |  Oakland
1576  Helen Holley              =  -0.05      166  |   -0.06 1576 |   +0.00 1571 |   -7.41 2049 |  Ball St.
1577  Joy Madison-Key           =  -0.06      236  |   -0.18 1694 |   +0.13 1438 |   +8.59  815 |  Louisiana Tech
1578  Cherish Haywood           =  -0.06      193  |   -0.59 2101 |   +0.53 1027 |   -1.61 1612 |  Radford
1579  Kyndall Hunter            =  -0.06      342  |   +0.64  990 |   -0.70 2299 |   +5.26 1040 |  Purdue
1580  Alena Fusetti             =  -0.06      200  |   -0.14 1649 |   +0.08 1489 |   -2.94 1709 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Hanna Medina Kajevic      =  -0.06      129  |   -1.34 2674 |   +1.28  466 |   +2.48 1257 |  Cleveland St.
1582  Silvia Gonzalez           =  -0.06      240  |   +0.86  824 |   -0.92 2469 |   +1.62 1348 |  Cleveland St.
1583  Madison Fitzgibbon        =  -0.06      279  |   +0.54 1070 |   -0.60 2202 |   -4.75 1849 |  Milwaukee
1584  Beautiful Waheed          =  -0.07      209  |   -0.73 2238 |   +0.67  893 |   +7.95  849 |  Arkansas
1585  Laura Hauge               =  -0.07      175  |   -0.20 1703 |   +0.13 1426 |   +0.96 1398 |  St. Thomas (MN)
1586  Olivia Stephens           =  -0.07      106  |   +0.14 1395 |   -0.21 1807 |   +0.55 1438 |  Utah Valley
1587  Sophie Lentfer            =  -0.07      200  |   -0.80 2300 |   +0.73  844 |   -0.56 1525 |  UC Davis
1588  Nyla McFadden             =  -0.08      190  |   -0.03 1555 |   -0.05 1623 |   +7.27  900 |  UCF
1589  Giana Hoddinott           =  -0.08      151  |   -0.55 2066 |   +0.47 1090 |   -1.23 1586 |  Rider
1590  Sarah Taub                =  -0.08       92  |   -0.80 2295 |   +0.71  857 |  -10.11 2247 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Jacklynn Hosier           =  -0.08      263  |   +1.27  595 |   -1.36 2768 |   -0.15 1495 |  Vermont
1592  Morgan Borgstadt          =  -0.09      227  |   -1.83 2931 |   +1.74  284 |   -6.11 1958 |  UIW
1593  Yahmani McKayle           =  -0.09      311  |   -0.15 1665 |   +0.07 1503 |   -2.83 1704 |  Massachusetts
1594  Kirstine Munk             =  -0.09      194  |   -0.51 2030 |   +0.41 1145 |  -12.51 2394 |  Portland St.
1595  Paula Lopez               =  -0.09      391  |   +0.16 1376 |   -0.25 1850 |   -0.66 1533 |  Detroit Mercy
1596  Toni Smith                =  -0.10       95  |   +0.61 1022 |   -0.70 2296 |   -5.94 1944 |  American
1597  Carol Silva               =  -0.10      225  |   -0.03 1553 |   -0.07 1646 |   +1.89 1322 |  Bowling Green
1598  Talasia Thomas            =  -0.10      152  |   -0.03 1558 |   -0.07 1645 |   -7.45 2053 |  Kansas City
1599  Madyson Elliott           =  -0.10      125  |   +0.16 1372 |   -0.25 1853 |   -7.00 2018 |  Kennesaw St.
1600  Anja Ekstrom              =  -0.11      162  |   +1.03  731 |   -1.13 2644 |   -9.12 2182 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Elizabeth Lavoie          =  -0.11      136  |   -0.16 1670 |   +0.05 1513 |   +3.18 1209 |  New Hampshire
1602  Valencia Fontenelle-Posso =  -0.11      251  |   -0.28 1798 |   +0.17 1384 |  -13.58 2451 |  McNeese
1603  Colleena Bryant           =  -0.11      145  |   +1.47  502 |   -1.58 2874 |   -1.65 1616 |  Detroit Mercy
1604  Mia Hammonds              =  -0.11      239  |   -0.43 1949 |   +0.32 1229 |   -5.00 1862 |  UTSA
1605  Magda Freire              =  -0.11      113  |   -0.18 1689 |   +0.07 1500 |   -0.51 1520 |  Dartmouth
1606  Winner Bartholomew        =  -0.11      199  |   +0.55 1061 |   -0.66 2259 |   +3.21 1207 |  Georgetown
1607  Aliyah Duval              =  -0.12      151  |   +0.33 1222 |   -0.45 2049 |  -16.74 2610 |  Oral Roberts
1608  Maayan Cohen              =  -0.12      200  |   +0.16 1371 |   -0.28 1883 |   +5.06 1054 |  Middle Tenn.
1609  Brooke Nichelson          =  -0.13      132  |   -0.07 1582 |   -0.06 1638 |   +0.37 1455 |  Eastern Ky.
1610  Kiaya Davis               =  -0.13      139  |   +0.59 1027 |   -0.72 2307 |   -7.73 2070 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Damara Allen              =  -0.13      199  |   -0.47 1987 |   +0.35 1196 |   -4.27 1811 |  UTSA
1612  Mylea Monahan             =  -0.13      279  |   -0.94 2401 |   +0.81  780 |   -5.80 1930 |  Drake
1613  Lily Graves               =  -0.13      129  |   -0.82 2316 |   +0.69  870 |  -11.79 2350 |  Southern Ind.
1614  Destiny Lewis             =  -0.13       87  |   -0.93 2388 |   +0.79  795 |  -19.23 2715 |  Grambling
1615  Chikae Desdunes           =  -0.13      152  |   -1.12 2524 |   +0.99  642 |  +10.02  730 |  Rutgers
1616  Hope Counts               =  -0.13      185  |   +0.23 1314 |   -0.36 1969 |  -10.84 2288 |  Lipscomb
1617  Anna Bassett              =  -0.13      175  |   -0.34 1857 |   +0.21 1330 |   -0.78 1544 |  UC Davis
1618  Josie Gilvin              =  -0.14      226  |   -0.22 1727 |   +0.08 1491 |   -0.78 1545 |  Western Ky.
1619  Payton Montgomery         =  -0.14       85  |   -0.17 1679 |   +0.04 1537 |   -3.88 1780 |  Pacific
1620  Clara Koulibaly           =  -0.14      134  |   -0.22 1737 |   +0.08 1485 |   -3.01 1713 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Sidney Quinn              =  -0.14       85  |   -0.40 1921 |   +0.26 1273 |   -4.25 1810 |  Navy
1622  Hannah Robbins            =  -0.14      193  |   -0.26 1780 |   +0.12 1446 |   +2.33 1273 |  Weber St.
1623  Kennedy Hall              =  -0.14       98  |   -0.33 1842 |   +0.19 1358 |   -7.13 2027 |  Hampton
1624  Ella Brow                 =  -0.14       84  |   +0.15 1384 |   -0.29 1900 |  +17.25  442 |  Baylor
1625  Marya Hudgins             =  -0.14      108  |   -0.38 1902 |   +0.24 1298 |  +13.27  582 |  West Virginia
1626  Jordyn Dyer               =  -0.14      226  |   -0.46 1975 |   +0.32 1225 |   -7.47 2054 |  Pacific
1627  Kayla Washington          =  -0.14      107  |   +0.84  840 |   -0.98 2527 |   -6.99 2016 |  Longwood
1628  Nevaeh Caffey             =  -0.15      388  |   +1.13  662 |   -1.28 2727 |   +4.31 1113 |  Missouri
1629  Myriam Traore             =  -0.15      238  |   -0.49 2006 |   +0.34 1201 |   -0.23 1500 |  Robert Morris
1630  Ave Odegard               =  -0.15      130  |   +0.41 1164 |   -0.56 2164 |  -10.21 2254 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Karma Wynn                =  -0.15      181  |   -0.35 1865 |   +0.20 1347 |  -12.20 2376 |  Northwestern St.
1632  Mar'Cyah Willis           =  -0.15       89  |   +0.07 1462 |   -0.22 1818 |  -10.50 2269 |  Sam Houston
1633  Quinn Boettinger          =  -0.15      174  |   -0.03 1554 |   -0.12 1706 |   -4.58 1836 |  Navy
1634  Kamryn Mafua              =  -0.15       82  |   +0.48 1110 |   -0.63 2232 |   +5.86  992 |  Utah
1635  Kobi Barnes               =  -0.15      194  |   +1.08  696 |   -1.23 2694 |   +2.47 1259 |  West Ga.
1636  Shelcie LeBlanc           =  -0.15      139  |   -0.18 1685 |   +0.02 1550 |   +0.06 1478 |  Nicholls
1637  Karis Thomas              =  -0.15      212  |   +0.18 1349 |   -0.34 1944 |   -0.53 1522 |  Purdue Fort Wayne
1638  Fatima Ibrahim            =  -0.15      137  |   +0.31 1240 |   -0.47 2068 |   +4.79 1079 |  Dayton
1639  Daisia Mitchell           =  -0.16      208  |   -1.51 2781 |   +1.36  432 |   -2.59 1686 |  App State
1640  Desireck Nieves           =  -0.16      241  |   -0.44 1959 |   +0.29 1254 |  -12.61 2400 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kaylee Yarbrough          =  -0.16      220  |   -0.36 1876 |   +0.21 1337 |  -10.23 2255 |  Samford
1642  Shariah Gailes            =  -0.16      190  |   +1.10  679 |   -1.26 2714 |   -5.25 1884 |  Canisius
1643  Elizabeth Johnson         =  -0.16      160  |   -0.71 2219 |   +0.55 1010 |  -13.67 2455 |  CSU Bakersfield
1644  Leah West                 =  -0.16       84  |   +0.78  884 |   -0.95 2495 |  -11.02 2297 |  Belmont
1645  Myah Hazelton             =  -0.16      144  |   -1.04 2473 |   +0.87  726 |  +11.48  658 |  Rice
1646  Gabby Mundy               =  -0.16      148  |   +0.22 1319 |   -0.38 1998 |   -5.40 1898 |  Wofford
1647  Inés Sotelo Míguez        =  -0.17      353  |   -0.27 1786 |   +0.10 1470 |   -5.09 1867 |  Stanford
1648  Camri Hobbs               =  -0.17      145  |   +0.31 1244 |   -0.48 2090 |   +7.34  895 |  Western Caro.
1649  Mary Copple               =  -0.17       98  |   -1.23 2598 |   +1.05  605 |   -5.00 1863 |  Canisius
1650  Miya Giles-Jones          =  -0.17      156  |   -0.02 1546 |   -0.16 1747 |  -10.04 2244 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kimora Jenkins            =  -0.18      105  |   +0.14 1393 |   -0.32 1925 |   -2.91 1706 |  Mercer
1652  Aliya McIver              =  -0.18      246  |   -0.82 2315 |   +0.64  915 |   -1.11 1577 |  Rider
1653  Celena Grant              =  -0.18      174  |   +0.38 1185 |   -0.56 2159 |   -5.39 1894 |  Canisius
1654  Wilma Tuomi               =  -0.18      226  |   -0.47 1979 |   +0.29 1253 |   -0.93 1553 |  Iona
1655  Kat Righeimer             =  -0.18      144  |   +2.23  237 |   -2.41 3082 |   +0.43 1446 |  Northwestern
1656  Yirsy Quéliz              =  -0.18      243  |   -0.78 2282 |   +0.60  960 |   +0.74 1419 |  Northeastern
1657  Nevaeh Scott              =  -0.18      244  |   -0.10 1619 |   -0.08 1659 |   -3.89 1783 |  ULM
1658  Peyton Jones              =  -0.18      203  |   +0.08 1448 |   -0.26 1864 |   +9.71  753 |  Utah
1659  Sienna Papanastasiou-Thom =  -0.19      239  |   +1.25  605 |   -1.44 2814 |   -0.69 1536 |  Vermont
1660  Brenna Burk               =  -0.19      251  |   -0.54 2051 |   +0.35 1190 |   -9.45 2201 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Joi Williams              =  -0.19      281  |   +0.72  931 |   -0.90 2459 |   -2.97 1711 |  App State
1662  Francesca Schiro          =  -0.19      363  |   +0.09 1434 |   -0.28 1877 |   +0.20 1467 |  Siena
1663  Angelina Nice             =  -0.19      249  |   -0.89 2362 |   +0.70  865 |   -4.01 1791 |  Radford
1664  Alana Rouser              =  -0.19      150  |   +0.03 1497 |   -0.23 1832 |   -3.18 1724 |  Charlotte
1665  Charia Smith              =  -0.20      327  |   +0.80  875 |   -1.00 2539 |   +0.16 1471 |  Bradley
1666  Emma Zuniga               =  -0.20      232  |   +0.87  819 |   -1.07 2596 |  -11.89 2356 |  Portland St.
1667  Angel Jones               =  -0.20      246  |   -1.49 2769 |   +1.29  464 |   -3.39 1742 |  Hofstra
1668  Kyraha Parnell            =  -0.20      125  |   +0.07 1454 |   -0.28 1879 |   +7.06  913 |  Furman
1669  Georgi Buzzetti           =  -0.21      101  |   -0.02 1544 |   -0.19 1781 |   -3.99 1789 |  North Florida
1670  Lanelle Wright            =  -0.21      188  |   -0.01 1541 |   -0.19 1787 |   +1.05 1392 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Deja Evans                =  -0.21      241  |   +0.08 1447 |   -0.29 1894 |   -5.86 1940 |  Saint Joseph's
1672  Rita Nazario              =  -0.21      196  |   +0.03 1499 |   -0.24 1845 |   -5.07 1866 |  CSUN
1673  Chloe Oliver              =  -0.21      281  |   +0.52 1089 |   -0.73 2322 |   -0.03 1484 |  Cleveland St.
1674  Kendal Brueggen           =  -0.21      164  |   -0.24 1756 |   +0.02 1549 |   +2.14 1296 |  Missouri St.
1675  Mary Carden               =  -0.21       90  |   -0.24 1759 |   +0.03 1545 |   -0.54 1523 |  Cincinnati
1676  Maria Serrano             =  -0.21      149  |   -0.69 2198 |   +0.47 1088 |  -13.94 2463 |  Evansville
1677  Keelie O'Hollaren         =  -0.22      326  |   -0.03 1562 |   -0.18 1771 |   +1.65 1344 |  Air Force
1678  Tiani Ellison             =  -0.22      141  |   -0.14 1652 |   -0.08 1655 |   -5.50 1905 |  Central Ark.
1679  Mia Mancini               =  -0.23      302  |   -0.24 1760 |   +0.02 1555 |   +3.84 1156 |  Bryant
1680  Crislyn Rose              =  -0.23      362  |   +0.88  813 |   -1.11 2625 |   -5.65 1919 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Klarissa Goode            =  -0.23      135  |   +0.75  904 |   -0.98 2525 |   -3.35 1735 |  Binghamton
1682  Na'Kayjah Holman          =  -0.23       84  |   -0.00 1532 |   -0.23 1830 |   -5.73 1928 |  UT Martin
1683  Carla Viegas              =  -0.23      316  |   +0.62 1012 |   -0.85 2414 |   +4.19 1127 |  Duquesne
1684  Caitlin Frost             =  -0.23      191  |   -0.10 1616 |   -0.13 1716 |   +1.86 1325 |  Stony Brook
1685  Savannah White            =  -0.24      265  |   -0.11 1624 |   -0.13 1713 |  -13.07 2425 |  Penn St.
1686  Katlin Kangur             =  -0.24       92  |   +0.37 1193 |   -0.61 2211 |   +5.61 1010 |  Idaho
1687  Cristina Osazuwa          =  -0.24      162  |   -0.16 1668 |   -0.08 1658 |   +8.44  821 |  Kansas St.
1688  ZaRihanna Rudolph         =  -0.24      184  |   +0.47 1119 |   -0.71 2303 |   -4.80 1853 |  Jacksonville
1689  Eanae Dagons              =  -0.24      240  |   -0.88 2353 |   +0.64  923 |   +0.78 1411 |  Indiana St.
1690  Sarah Deng                =  -0.24      211  |   -1.17 2560 |   +0.93  675 |   +1.28 1373 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Skylie Barker             =  -0.24       83  |   +0.73  918 |   -0.98 2522 |   -3.43 1746 |  Idaho St.
1692  Amber Scalia              =  -0.24      187  |   -0.71 2223 |   +0.47 1094 |   +9.77  750 |  Miami (OH)
1693  Caroline Lyles            =  -0.25      185  |   -0.86 2334 |   +0.61  950 |   -9.77 2229 |  Tarleton St.
1694  Isabel Joao               =  -0.25      235  |   -0.59 2110 |   +0.35 1197 |   +1.87 1323 |  UTEP
1695  Dora Kastl                =  -0.25      174  |   +0.07 1453 |   -0.32 1929 |   +0.60 1434 |  Yale
1696  Peyton White              =  -0.25       99  |   -0.69 2204 |   +0.44 1113 |   -5.50 1907 |  Towson
1697  Samantha Serrano          =  -0.25      145  |   -0.67 2179 |   +0.42 1141 |   -7.81 2074 |  East Texas A&M
1698  Kiarra McElrath           =  -0.25      243  |   -1.60 2829 |   +1.35  436 |   -6.67 1991 |  Hampton
1699  Madilyn Dogs              =  -0.26      236  |   -1.10 2515 |   +0.85  747 |   +2.22 1285 |  NJIT
1700  Kenleigh Woods            =  -0.26      276  |   -0.66 2169 |   +0.40 1156 |   -0.73 1542 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Maya Woodson              =  -0.26      159  |   -0.76 2256 |   +0.49 1062 |   -7.60 2063 |  Hampton
1702  Izzy Adams                =  -0.26      257  |   -0.30 1817 |   +0.04 1534 |   +3.93 1148 |  Bryant
1703  Tina Njike                =  -0.26      262  |   -0.45 1965 |   +0.19 1359 |   +2.37 1270 |  Penn
1704  Alexis Hess               =  -0.27      163  |   -0.82 2318 |   +0.56 1003 |   +3.55 1181 |  Sacramento St.
1705  Maya Thompson             =  -0.27      132  |   +1.79  378 |   -2.06 3016 |   -6.27 1966 |  New Mexico
1706  Alayna Kraus              =  -0.27      188  |   -0.04 1567 |   -0.23 1833 |   +0.91 1402 |  San Diego St.
1707  Clearia Peterson          =  -0.27      131  |   -1.06 2489 |   +0.79  796 |   +5.25 1041 |  Austin Peay
1708  Mya Wardle                =  -0.27      383  |   -1.09 2507 |   +0.82  773 |   -1.27 1591 |  Bradley
1709  Eva Wilkerson             =  -0.27      202  |   -1.27 2624 |   +0.99  639 |   -4.55 1832 |  Towson
1710  Morgan Matthews           =  -0.27      229  |   -0.20 1709 |   -0.07 1650 |   +0.52 1439 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Audrey Annee              =  -0.27      108  |   -0.47 1985 |   +0.20 1353 |   +0.69 1423 |  Army West Point
1712  Maren Schmotzer           =  -0.27      168  |   -0.73 2234 |   +0.45 1106 |  -12.56 2398 |  UNI
1713  Braxcynn Baker            =  -0.28      284  |   -0.76 2259 |   +0.48 1076 |   +3.66 1175 |  Southern Ill.
1714  Paris Lauro               =  -0.28      115  |   +0.44 1138 |   -0.72 2309 |   +1.05 1391 |  Weber St.
1715  Chloe Vasquez             =  -0.28      314  |   -0.37 1889 |   +0.09 1474 |   -1.71 1620 |  Iona
1716  Ella Wickstrom            =  -0.28      225  |   +0.04 1487 |   -0.32 1931 |   -6.22 1963 |  Buffalo
1717  Alexis Eberz              =  -0.28      200  |   +0.91  795 |   -1.19 2672 |   -1.02 1564 |  Villanova
1718  Celaine Ricco             =  -0.28      115  |   -0.80 2294 |   +0.51 1045 |  +11.12  677 |  Syracuse
1719  Olivia Fleming            =  -0.28      271  |   -0.55 2065 |   +0.27 1267 |   -5.70 1926 |  Lehigh
1720  Quinn Eubank              =  -0.28      289  |   -0.25 1771 |   -0.03 1613 |   -9.53 2207 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  JaKayla Thompson          =  -0.28      173  |   -1.46 2756 |   +1.18  537 |   -6.00 1947 |  Liberty
1722  Kearra Jones              =  -0.29      187  |   -0.24 1757 |   -0.05 1628 |   -1.42 1601 |  Howard
1723  Emerie Bohanon            =  -0.29       96  |   -0.02 1550 |   -0.26 1867 |   -2.26 1663 |  Central Ark.
1724  Jayla McClinton           =  -0.29      174  |   +0.62 1014 |   -0.91 2460 |   -8.27 2110 |  SIUE
1725  Sydney-James Desroches    =  -0.29      215  |   -0.90 2371 |   +0.61  949 |   -0.20 1497 |  ETSU
1726  Naia Tanuvasa             =  -0.29      195  |   -0.60 2118 |   +0.31 1233 |   -0.12 1493 |  Utah Valley
1727  Lydia Cajuste             =  -0.29      160  |   -0.10 1617 |   -0.19 1783 |   -7.30 2043 |  SFA
1728  Shakirah Edwards          =  -0.29      222  |   -0.74 2247 |   +0.45 1107 |   -7.87 2082 |  Troy
1729  Princess Moody            =  -0.29      327  |   -1.55 2804 |   +1.25  486 |   -5.72 1927 |  Providence
1730  Alaina Dadzie             =  -0.30      106  |   +0.99  746 |   -1.29 2733 |   -0.36 1510 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Isobel Bunyan             =  -0.30      100  |   -0.82 2312 |   +0.52 1031 |   -5.91 1942 |  Montana St.
1732  Blayke Brackens           =  -0.30      114  |   -0.48 1998 |   +0.18 1365 |   -7.02 2020 |  East Texas A&M
1733  Paige Engels              =  -0.31      156  |   -0.19 1698 |   -0.12 1701 |   -6.22 1964 |  Cornell
1734  Jocelyn Tate              =  -0.31      180  |   -0.66 2175 |   +0.35 1192 |  -25.54 2941 |  Southern U.
1735  Hayden Hearst             =  -0.31       99  |   +0.50 1099 |   -0.81 2391 |  +13.59  573 |  Texas St.
1736  Carolina Williams         =  -0.31      248  |   -0.48 2002 |   +0.17 1382 |   +4.03 1140 |  New Hampshire
1737  Jalyn Brown               =  -0.32      223  |   +0.92  781 |   -1.23 2697 |   -1.73 1621 |  UT Arlington
1738  Shyla Montgomery          =  -0.32      300  |   -0.92 2385 |   +0.60  958 |   +1.77 1334 |  UAlbany
1739  Gabby Wilke               =  -0.32      158  |   -0.57 2085 |   +0.25 1291 |   -7.32 2044 |  Loyola Chicago
1740  Sydney Mobley             =  -0.32      150  |   -0.10 1607 |   -0.23 1829 |  +13.21  585 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Sofia Vitucci             =  -0.32      252  |   +1.08  694 |   -1.41 2795 |   -4.54 1831 |  Canisius
1742  Stacy Chovino             =  -0.32      235  |   -0.42 1934 |   +0.09 1476 |   +4.10 1136 |  New Mexico St.
1743  Makayla Johnson           =  -0.32      248  |   -1.20 2582 |   +0.88  718 |   +1.29 1371 |  George Mason
1744  Kendall Barnes            =  -0.33      110  |   -0.30 1816 |   -0.02 1602 |   -5.49 1904 |  Milwaukee
1745  Rosa Smith                =  -0.33      176  |   -0.85 2332 |   +0.52 1037 |   +0.68 1425 |  UC San Diego
1746  Mya Skoff                 =  -0.33      303  |   +0.45 1131 |   -0.78 2368 |   -3.57 1756 |  Omaha
1747  Johlana Tatum             =  -0.33      143  |   -0.95 2409 |   +0.62  944 |  -13.15 2431 |  Grambling
1748  Rezia Castillo            =  -0.33      232  |   -0.30 1818 |   -0.03 1606 |   -4.52 1828 |  East Texas A&M
1749  Aoibhe Gormley            =  -0.33      146  |   +0.17 1364 |   -0.50 2112 |   -4.20 1808 |  Boston U.
1750  Lorena Awou               =  -0.34      116  |   +0.09 1442 |   -0.42 2032 |  +21.74  313 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Khloe Lemon               =  -0.34      194  |   -0.49 2014 |   +0.16 1396 |   +4.93 1062 |  High Point
1752  Olivia Rodrigues          =  -0.34      228  |   -0.54 2053 |   +0.20 1342 |   -6.72 1995 |  Providence
1753  Emma Deste                =  -0.34      113  |   -0.81 2307 |   +0.47 1086 |  -15.26 2543 |  North Ala.
1754  Trinity Massenberg        =  -0.34      190  |   -0.01 1537 |   -0.33 1941 |   +0.05 1480 |  George Mason
1755  Claudia Fiel              =  -0.34      231  |   -0.86 2337 |   +0.52 1038 |   +0.79 1410 |  Iona
1756  Mary Gibbons              =  -0.34      243  |   -0.59 2111 |   +0.25 1280 |   -5.86 1939 |  Navy
1757  Milagros Morell           =  -0.34      176  |   +0.36 1205 |   -0.70 2298 |   -7.07 2022 |  Oakland
1758  Sam Wills                 =  -0.35      110  |   +0.03 1498 |   -0.38 1991 |   -4.68 1842 |  Harvard
1759  Aniyah Ruddock            =  -0.35      194  |   +0.09 1433 |   -0.44 2042 |   -6.98 2013 |  Arkansas St.
1760  McKenna Johnson           =  -0.35       96  |   -0.48 1993 |   +0.13 1428 |   -4.93 1861 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Doyinsola Modesayor Lijir =  -0.35      219  |   +1.76  390 |   -2.11 3027 |   +3.35 1195 |  DePaul
1762  Ella Mahaffey             =  -0.35      198  |   +0.12 1410 |   -0.47 2072 |   -5.50 1906 |  Colgate
1763  Katelyn Field             =  -0.35       90  |   +0.23 1307 |   -0.59 2186 |   +2.20 1288 |  Oregon St.
1764  Charlotte Tuhy            =  -0.36      117  |   +0.12 1412 |   -0.48 2079 |   -5.66 1921 |  Stanford
1765  Destinee Salgado          =  -0.36      119  |   +0.29 1263 |   -0.65 2250 |   -3.39 1743 |  Charlotte
1766  Addison Rhodes            =  -0.36      176  |   -0.53 2045 |   +0.17 1388 |   +2.44 1264 |  Fairfield
1767  Claudia Xaudaro           =  -0.36       87  |   +0.36 1199 |   -0.73 2315 |   -1.40 1597 |  Monmouth
1768  Caylee Simpson            =  -0.36      139  |   -1.03 2464 |   +0.66  902 |  -13.51 2450 |  Alabama St.
1769  Grace Carstensen          =  -0.37      122  |   -1.23 2600 |   +0.86  733 |   -8.03 2095 |  Fla. Atlantic
1770  Alyvia McCorkle           =  -0.37      248  |   +0.62 1010 |   -0.99 2529 |   +8.41  822 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Carla Ramirez             =  -0.37      339  |   -1.03 2465 |   +0.66  904 |   -6.83 2004 |  New Haven
1772  Amiyah Buchanan           =  -0.37      160  |   +0.27 1277 |   -0.65 2247 |  -14.29 2479 |  Southern Ind.
1773  Keyarah Rainey            =  -0.37       88  |   +0.62 1007 |   -1.00 2537 |   -3.68 1768 |  Towson
1774  Maddie Heiss              =  -0.38      280  |   +0.17 1363 |   -0.55 2152 |   -7.28 2040 |  Wofford
1775  D'Asia Thomas-Harris      =  -0.38      221  |   -0.20 1716 |   -0.18 1765 |   +8.78  806 |  Arkansas
1776  Bolanle Yussuf            =  -0.38      108  |   -0.69 2201 |   +0.31 1235 |  +11.16  675 |  BYU
1777  Karsen Marshall           =  -0.38      200  |   -0.87 2351 |   +0.49 1061 |   +0.40 1452 |  Indiana St.
1778  Jing Xuan Zheng           =  -0.38      310  |   -0.77 2267 |   +0.39 1171 |  -11.16 2307 |  Tennessee St.
1779  AISSATOU.KEITA            =  -0.38       87  |   -0.68 2192 |   +0.30 1243 |   +2.62 1248 |  New Mexico St.
1780  Alexandra Eldredge        =  -0.39      148  |   -1.62 2835 |   +1.23  502 |   +0.37 1454 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Arynn Finley              =  -0.39      188  |   -1.56 2808 |   +1.17  539 |   -1.92 1636 |  Arizona
1782  Chloe Escanillas          =  -0.39      170  |   +0.42 1162 |   -0.81 2383 |   -5.18 1873 |  Marist
1783  Emily Bratton             =  -0.39      189  |   +0.25 1297 |   -0.63 2233 |   -2.40 1677 |  Marshall
1784  Emma Najjuma              =  -0.39      133  |   -0.33 1848 |   -0.06 1632 |   +1.15 1381 |  Santa Clara
1785  Mikayla Johnson           =  -0.39      127  |   +0.17 1365 |   -0.56 2163 |   +9.14  785 |  UCF
1786  Yaiza Paredes Diaz        =  -0.39      138  |   -0.55 2062 |   +0.16 1395 |   +4.82 1074 |  Southern Ill.
1787  Shanaii Gamble            =  -0.39      248  |   -0.50 2024 |   +0.11 1453 |  -16.16 2579 |  Coppin St.
1788  Carsyn Swaney             =  -0.39      170  |   -0.37 1888 |   -0.02 1597 |   -3.45 1748 |  Middle Tenn.
1789  Denver Carlton            =  -0.39      174  |   -0.20 1713 |   -0.19 1785 |   +1.25 1374 |  William & Mary
1790  Olivia Shaughnessy        =  -0.40      143  |   -1.73 2881 |   +1.34  444 |   -0.58 1526 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jamiria Jones             =  -0.40      205  |   -0.91 2380 |   +0.52 1044 |   +0.48 1443 |  Ga. Southern
1792  Logan Luebbers Palmer     =  -0.40      167  |   -0.04 1563 |   -0.36 1971 |   -5.07 1865 |  Radford
1793  Audreonia Benson          =  -0.40      180  |   -1.42 2725 |   +1.02  625 |   -7.63 2066 |  Arkansas St.
1794  Drew Jordon               =  -0.40      144  |   -1.39 2709 |   +0.99  640 |   -7.18 2031 |  New Mexico
1795  Aurelie Vanderstraeten    =  -0.40      151  |   -0.65 2155 |   +0.24 1293 |   -2.24 1661 |  Bowling Green
1796  Malaya Jones              =  -0.40      315  |   -1.11 2518 |   +0.71  861 |   -1.12 1579 |  Louisiana
1797  Aidan Langley             =  -0.40      201  |   -0.30 1814 |   -0.11 1686 |   -1.49 1605 |  Loyola Maryland
1798  Lina Falk                 =  -0.40      272  |   -0.88 2356 |   +0.48 1079 |   -1.34 1595 |  Pepperdine
1799  Kiara Croskey             =  -0.41      189  |   -1.55 2806 |   +1.15  556 |   +5.73 1001 |  Austin Peay
1800  Fernanda Ovalle           =  -0.41      270  |   -0.22 1745 |   -0.19 1780 |  -13.46 2448 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Nina Horvath              =  -0.42      109  |   -0.82 2317 |   +0.41 1152 |   -4.70 1844 |  East Texas A&M
1802  Sophia Loden              =  -0.42      194  |   +0.22 1316 |   -0.64 2237 |  -15.30 2544 |  Southern Ind.
1803  Kiyoko Proctor            =  -0.42      311  |   -0.75 2251 |   +0.33 1212 |   -7.10 2024 |  SIUE
1804  Laura Silva               =  -0.42      227  |   -1.18 2563 |   +0.76  814 |   -5.69 1922 |  Winthrop
1805  Elizabeth Abiara          =  -0.42      172  |   +0.42 1158 |   -0.84 2407 |   +3.35 1196 |  Sacramento St.
1806  Jaeda Wilson              =  -0.42      193  |   -0.14 1650 |   -0.28 1882 |   -1.19 1584 |  George Washington
1807  Angela Carroll            =  -0.42      196  |   +0.06 1475 |   -0.48 2078 |   -6.66 1990 |  Arkansas St.
1808  Bailey Barnhard           =  -0.42      309  |   -0.16 1667 |   -0.26 1868 |   +0.59 1435 |  San Diego St.
1809  Olivia Kulyk              =  -0.42      191  |   -1.34 2677 |   +0.92  678 |   -2.39 1673 |  Fordham
1810  Karis Finley              =  -0.42      159  |   -0.75 2253 |   +0.33 1217 |   -5.51 1908 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Tegan Young               =  -0.43      122  |   -0.14 1648 |   -0.29 1890 |   -3.64 1763 |  UC Davis
1812  Aisha Dabo                =  -0.43      133  |   -0.52 2037 |   +0.09 1475 |   -1.45 1603 |  Drexel
1813  Erica Finney              =  -0.43      178  |   +1.02  734 |   -1.45 2819 |   +0.48 1442 |  LMU (CA)
1814  Akilah Shelton            =  -0.43      203  |   -1.29 2644 |   +0.86  739 |   -0.29 1505 |  Bethune-Cookman
1815  Mallory McQuietor         =  -0.43      222  |   -0.23 1750 |   -0.20 1796 |  -12.72 2405 |  Denver
1816  Jada Kennedy              =  -0.43      117  |   +0.96  762 |   -1.39 2788 |   +6.18  977 |  Portland
1817  Jaida Mcdonald            =  -0.44      137  |   -1.07 2492 |   +0.63  927 |   -8.27 2109 |  Old Dominion
1818  Briana Rivera             =  -0.44      262  |   -0.59 2107 |   +0.15 1398 |  -10.36 2260 |  Samford
1819  Anika Hyland              =  -0.44      128  |   -0.62 2133 |   +0.18 1367 |   -9.84 2231 |  SFA
1820  Asa Wolfram               =  -0.44      147  |   -0.32 1834 |   -0.12 1702 |   +1.48 1359 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Tamar Bargal              =  -0.44       87  |   -0.15 1662 |   -0.29 1896 |   -7.78 2073 |  San Jose St.
1822  Sarah Miller              =  -0.45      147  |   -0.96 2418 |   +0.51 1046 |   -1.11 1578 |  UC Irvine
1823  Charish Thompson          =  -0.45      190  |   -0.51 2033 |   +0.06 1506 |   -3.40 1744 |  Charlotte
1824  Liz Freihofer             =  -0.45      316  |   -0.66 2166 |   +0.20 1339 |   -0.66 1531 |  Eastern Ky.
1825  Emory Klatt               =  -0.46      202  |   +0.71  938 |   -1.17 2659 |  -11.81 2351 |  Kent St.
1826  Grace Foster              =  -0.46      220  |   -0.06 1577 |   -0.40 2015 |   +0.75 1416 |  Boise St.
1827  Sanai Tyler               =  -0.46      115  |   -0.70 2215 |   +0.24 1297 |   +0.70 1422 |  Monmouth
1828  Emerald Parker            =  -0.46      223  |   -0.56 2082 |   +0.10 1462 |  +10.08  726 |  Texas A&M
1829  Kodee Williams-Sefo       =  -0.46      148  |   -0.57 2084 |   +0.10 1460 |   +2.12 1298 |  Xavier
1830  Chanel Ndi                =  -0.46       98  |   -0.10 1610 |   -0.36 1977 |   -8.39 2122 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Destini Craig             =  -0.46      257  |   +1.01  741 |   -1.47 2829 |   -1.89 1634 |  IU Indy
1832  Jacei Denley              =  -0.46      227  |   -0.61 2126 |   +0.15 1408 |   -7.88 2083 |  Lamar University
1833  Tyana Walker              =  -0.46      233  |   -0.21 1718 |   -0.26 1854 |   +1.28 1372 |  Elon
1834  Peyton Hoblock            =  -0.47      137  |   -0.91 2373 |   +0.44 1118 |   -0.26 1503 |  Dartmouth
1835  Ofek Talker               =  -0.47      129  |   +0.19 1346 |   -0.66 2256 |   +5.64 1007 |  DePaul
1836  Abigail Holtman           =  -0.47      244  |   -0.56 2078 |   +0.09 1482 |   +1.18 1379 |  Mercer
1837  Alex Pirog                =  -0.47      130  |   -0.56 2074 |   +0.08 1486 |   -8.24 2106 |  Northern Colo.
1838  Lexi Carlsen              =  -0.47      193  |   +0.70  951 |   -1.17 2660 |   -8.23 2105 |  Drake
1839  Finley van Bree           =  -0.47      115  |   -0.30 1821 |   -0.17 1757 |   +4.62 1094 |  Western Caro.
1840  Zaniah Zellous            =  -0.47       86  |   -0.39 1908 |   -0.09 1667 |   -8.83 2156 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Elyse Mitchell            =  -0.48      168  |   -0.66 2173 |   +0.19 1360 |  -14.60 2503 |  CSU Bakersfield
1842  Maria Mejia               =  -0.48      101  |   -0.48 1991 |   -0.00 1577 |  -12.96 2418 |  UC Riverside
1843  Nalyce Dudley             =  -0.48      253  |   -1.15 2548 |   +0.68  888 |   -9.04 2174 |  Sacred Heart
1844  Vanessa Sepulveda         =  -0.48      149  |   -0.66 2167 |   +0.18 1373 |   -6.97 2011 |  Old Dominion
1845  Gracie Gallegos           =  -0.48      243  |   -0.49 2010 |   +0.01 1561 |   +0.31 1463 |  UC Irvine
1846  Amiyah Ferguson           =  -0.48      164  |   -1.82 2924 |   +1.34  439 |   +3.90 1152 |  Bethune-Cookman
1847  Aniya Palmer              =  -0.48      127  |   -1.46 2755 |   +0.98  649 |   -9.45 2202 |  Alabama A&M
1848  Antil Snoddy              =  -0.48      109  |   -0.52 2035 |   +0.03 1543 |   +2.73 1239 |  Missouri St.
1849  Elyse MacDonough          =  -0.49      268  |   -0.79 2285 |   +0.30 1241 |   +1.12 1384 |  St. Bonaventure
1850  Zoe Shanahan              =  -0.49       95  |   -0.18 1691 |   -0.31 1919 |   -5.38 1893 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Sophia LeGoullon          =  -0.49       84  |   -0.63 2144 |   +0.14 1414 |   -2.41 1678 |  William & Mary
1852  Abbie Boutilier           =  -0.49      204  |   -1.86 2943 |   +1.37  427 |  -14.75 2514 |  Eastern Ill.
1853  Jada Graves               =  -0.50      141  |   -1.27 2630 |   +0.78  804 |  -11.45 2325 |  Lamar University
1854  Maddie Rice               =  -0.50      229  |   +0.49 1106 |   -0.99 2534 |   +4.30 1116 |  UMass Lowell
1855  Da’Nae Jefferson          =  -0.50       93  |   -0.41 1928 |   -0.09 1668 |   -9.08 2177 |  Northern Colo.
1856  Esther Kursite            =  -0.50      171  |   -0.65 2161 |   +0.15 1397 |   -8.65 2139 |  South Alabama
1857  Maya Chocano              =  -0.50      145  |   -0.67 2177 |   +0.16 1392 |   -6.98 2014 |  Arkansas St.
1858  Precious Omoshola         =  -0.50      159  |   -0.47 1986 |   -0.03 1612 |   -1.26 1590 |  Fordham
1859  Hannah Coons              =  -0.51      148  |   +0.67  976 |   -1.18 2666 |  -17.52 2641 |  Oral Roberts
1860  Kirsten Lewis-Williams    =  -0.51      272  |   -0.36 1869 |   -0.16 1749 |   -1.00 1563 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Allyson Ferguson          =  -0.52      148  |   -1.16 2552 |   +0.64  919 |   -7.95 2088 |  Arkansas St.
1862  KK Brodie                 =  -0.52      207  |   -0.81 2304 |   +0.29 1255 |  -11.45 2326 |  Belmont
1863  Linda Amaning             =  -0.52      144  |   -0.54 2048 |   +0.01 1558 |   -6.11 1959 |  Central Ark.
1864  Helena Danielewicz        =  -0.52      181  |   -0.03 1560 |   -0.49 2096 |   +4.49 1099 |  Wake Forest
1865  Kaiya Rain Tucker         =  -0.52      325  |   -0.69 2206 |   +0.17 1383 |   +1.31 1370 |  Siena
1866  Olivia Moore              =  -0.53      171  |   +0.36 1201 |   -0.89 2445 |  -16.87 2618 |  Northern Ariz.
1867  Madison Ruff              =  -0.53      212  |   -0.82 2320 |   +0.29 1247 |   -6.60 1986 |  Winthrop
1868  Hannah Griffin            =  -0.53      280  |   +0.80  871 |   -1.33 2753 |   -6.72 1994 |  Holy Cross
1869  Kaleigh Thompson          =  -0.53      167  |   +0.22 1321 |   -0.75 2343 |   +7.50  880 |  Louisiana Tech
1870  Dagny Slomack             =  -0.53      167  |   +0.00 1529 |   -0.53 2137 |   +6.81  928 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Ava Markowski             =  -0.53      215  |   -0.36 1874 |   -0.17 1763 |   -5.93 1943 |  Omaha
1872  Indya Davis               =  -0.53      247  |   -1.04 2474 |   +0.50 1054 |  -19.33 2721 |  Central Mich.
1873  Savannah McGowan          =  -0.53      106  |   -0.28 1804 |   -0.25 1849 |   -4.37 1817 |  St. Thomas (MN)
1874  Myka Perry                =  -0.54      236  |   -0.37 1892 |   -0.16 1752 |   -8.76 2147 |  SFA
1875  Elise Horne               =  -0.54       97  |   +0.07 1460 |   -0.61 2212 |  -13.98 2465 |  UTRGV
1876  Jessie Joaquim            =  -0.54      251  |   -1.08 2495 |   +0.54 1015 |   -9.60 2211 |  Akron
1877  Vivian Onugha             =  -0.54      175  |   -0.66 2164 |   +0.12 1449 |   -7.11 2025 |  Fla. Atlantic
1878  Millie Perry              =  -0.54      122  |   +0.05 1477 |   -0.59 2190 |   -2.72 1695 |  Rider
1879  Casey Vyverman            =  -0.54      172  |   -0.98 2434 |   +0.44 1116 |   -3.11 1723 |  Western Mich.
1880  Noelle Anthon             =  -0.55       82  |   -0.62 2131 |   +0.07 1496 |   +0.43 1448 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Eunicia Salgado           =  -0.55      323  |   +0.03 1506 |   -0.58 2177 |   +1.76 1335 |  Boston College
1882  Deborah Orianegbena       =  -0.55      258  |   +0.61 1020 |   -1.16 2652 |   -9.07 2175 |  South Alabama
1883  Erin Sellers              =  -0.55      145  |   -0.17 1677 |   -0.38 1997 |   -4.82 1854 |  Seattle U
1884  Felicia Jacobs            =  -0.55      163  |   -1.52 2787 |   +0.97  658 |   -5.05 1864 |  Hofstra
1885  Emilie Brzoňová           =  -0.56      126  |   -0.27 1789 |   -0.29 1895 |   -1.53 1609 |  Virginia
1886  Addison Godby             =  -0.56      191  |   -1.36 2691 |   +0.81  784 |  -13.11 2428 |  Stetson
1887  Giselle Grant             =  -0.56      154  |   -1.40 2714 |   +0.84  751 |   -4.16 1806 |  Iona
1888  Elle Blatchford           =  -0.56      187  |   +0.32 1231 |   -0.88 2437 |   -3.96 1786 |  North Florida
1889  Jada Leonard              =  -0.56      142  |   -0.42 1938 |   -0.14 1731 |   -1.15 1581 |  Youngstown St.
1890  Britiya Curtis            =  -0.56      296  |   -0.57 2091 |   +0.01 1559 |   -2.77 1698 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Sophi Hutchison           =  -0.57      104  |   -1.10 2513 |   +0.53 1020 |   -7.89 2084 |  La Salle
1892  Ma'Riya Vincent           =  -0.57      250  |   -0.49 2003 |   -0.08 1661 |   -5.61 1916 |  Wichita St.
1893  Tatiana Collazo           =  -0.57      132  |   -1.26 2621 |   +0.69  867 |   -2.05 1649 |  UTEP
1894  Alex Newson               =  -0.57      230  |   +0.04 1490 |   -0.61 2214 |   +3.04 1222 |  Rhode Island
1895  Kate Holmquist            =  -0.57       86  |   -0.77 2273 |   +0.20 1352 |   -8.46 2131 |  Montana
1896  Gabby Scott               =  -0.58      101  |   +0.77  894 |   -1.34 2759 |   +1.10 1388 |  UMBC
1897  Amy Kurkowski             =  -0.58      235  |   -0.79 2292 |   +0.22 1320 |   -6.95 2008 |  North Ala.
1898  Isabella Miljkovic        =  -0.58       82  |   -0.48 1997 |   -0.10 1676 |   -5.30 1887 |  Western Mich.
1899  Noa Lopez Tallon          =  -0.58      201  |   -0.34 1860 |   -0.23 1840 |   -2.49 1681 |  UAlbany
1900  Elizabeth Archer          =  -0.58      163  |   +0.53 1081 |   -1.11 2623 |   -9.87 2235 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Colleen Phiri             =  -0.58      253  |   -0.77 2270 |   +0.18 1366 |   -6.44 1979 |  Holy Cross
1902  Laila Abdurraqib          =  -0.59      190  |   +0.48 1116 |   -1.06 2588 |   -7.66 2067 |  New Mexico
1903  Peyton Hill               =  -0.59      316  |   +0.54 1063 |   -1.13 2640 |  -13.39 2442 |  Eastern Mich.
1904  Kyaija Stewart            =  -0.59      113  |   -0.54 2052 |   -0.05 1625 |  -14.27 2477 |  Presbyterian
1905  Jadeah Marshall           =  -0.59      115  |   -0.38 1904 |   -0.20 1800 |   -7.52 2060 |  Buffalo
1906  Lexi Sepulveda            =  -0.59      166  |   -0.38 1901 |   -0.21 1804 |  -14.55 2499 |  Southern Ind.
1907  Dylan Philip              =  -0.59      111  |   -0.72 2230 |   +0.13 1429 |  -10.15 2250 |  Montana St.
1908  Meghan Murray             =  -0.59      214  |   +0.86  828 |   -1.45 2821 |   +0.40 1451 |  Robert Morris
1909  Cora Olsen                =  -0.59      158  |   -1.17 2559 |   +0.58  988 |   -5.43 1899 |  Omaha
1910  Karsyn Norman             =  -0.60      334  |   +0.59 1032 |   -1.18 2667 |   -8.78 2148 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Promise Njoku             =  -0.60      103  |   -1.79 2907 |   +1.19  522 |   +2.71 1240 |  UNCW
1912  Brooklyn Hall             =  -0.60      250  |   -0.07 1583 |   -0.53 2136 |   -2.55 1683 |  Marquette
1913  Erin Rodgers              =  -0.60      178  |   -0.56 2081 |   -0.04 1618 |   -6.39 1974 |  Fla. Atlantic
1914  Deena Holmes              =  -0.60       84  |   -0.09 1605 |   -0.51 2114 |  -23.80 2878 |  Southeastern La.
1915  Tessa Towers              =  -0.60      251  |   +0.51 1095 |   -1.11 2622 |   -7.12 2026 |  Ball St.
1916  Justine Mouyokolo         =  -0.60      102  |   +0.18 1348 |   -0.79 2370 |   +3.26 1203 |  New Mexico St.
1917  Makiah Asidanya           =  -0.60      110  |   -0.87 2339 |   +0.26 1272 |   -3.58 1757 |  UC Irvine
1918  Anja Djukic               =  -0.61      181  |   -0.63 2146 |   +0.03 1546 |   -4.50 1825 |  Coastal Carolina
1919  Mia Galbraith             =  -0.61      148  |   -0.10 1606 |   -0.51 2116 |   -8.13 2102 |  Northern Colo.
1920  Nuria Mucongo             =  -0.61       96  |   -0.97 2427 |   +0.36 1186 |  -11.69 2341 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Nora Arozena              =  -0.61       94  |   -0.94 2404 |   +0.33 1210 |   -1.64 1614 |  Boston College
1922  Lianna Baxter             =  -0.61      164  |   -1.04 2472 |   +0.43 1129 |   -4.02 1794 |  Oakland
1923  Alanna Tatum              =  -0.61      115  |   -1.41 2723 |   +0.80  788 |   -4.36 1816 |  ETSU
1924  Tkiyah Nelson             =  -0.61      301  |   +0.21 1323 |   -0.83 2396 |   +4.17 1130 |  Southern Ill.
1925  Mia Gaines                =  -0.61      116  |   -0.65 2158 |   +0.04 1535 |   -0.11 1491 |  Southern Ill.
1926  Denver Anderson           =  -0.61      191  |   -1.37 2694 |   +0.75  825 |   -4.79 1852 |  Southern Utah
1927  Janie Bachmann            =  -0.62      247  |   -0.73 2240 |   +0.12 1448 |   -7.34 2046 |  Holy Cross
1928  London Harvey             =  -0.62      163  |   -1.45 2750 |   +0.83  758 |   -6.98 2015 |  Longwood
1929  Rachel Kaus               =  -0.62      264  |   -0.15 1664 |   -0.47 2073 |   -5.57 1913 |  Cornell
1930  Katie Fox                 =  -0.62      138  |   -0.83 2322 |   +0.20 1340 |   -8.79 2150 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Trinity Jones             =  -0.62      125  |   +0.33 1221 |   -0.96 2508 |   +0.13 1474 |  Cornell
1932  Caitlyn Jones             =  -0.62      434  |   +0.58 1042 |   -1.20 2679 |   +6.62  941 |  UCF
1933  Jaidyn Elam               =  -0.63       91  |   -1.04 2476 |   +0.41 1143 |   -8.98 2168 |  Arkansas St.
1934  Mia Moore                 =  -0.63      158  |   -2.15 3026 |   +1.52  361 |   -9.86 2233 |  Queens (NC)
1935  T'yana Todd               =  -0.63      278  |   +0.28 1273 |   -0.91 2462 |   +1.62 1346 |  Grand Canyon
1936  Ineivi Plata              =  -0.63      209  |   -0.46 1971 |   -0.17 1758 |  -17.72 2650 |  Saint Peter's
1937  Jasmine Nivar             =  -0.63      156  |   -0.70 2209 |   +0.07 1502 |   +3.84 1157 |  Florida St.
1938  Sahnya Jah                =  -0.63      155  |   -0.61 2127 |   -0.02 1600 |   -3.06 1718 |  Cincinnati
1939  Dylan Mogel               =  -0.64       83  |   -0.14 1654 |   -0.49 2102 |   -0.90 1549 |  Seattle U
1940  Cha Gardner               =  -0.64      152  |   -0.77 2275 |   +0.13 1420 |   -9.85 2232 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Madison Ohm               =  -0.64      283  |   +0.12 1409 |   -0.76 2353 |   -6.04 1952 |  Marist
1942  Amy Jakpa                 =  -0.64      140  |   -1.02 2462 |   +0.38 1173 |   -8.27 2108 |  UNC Greensboro
1943  Nuria Ausaverri           =  -0.64      107  |   +0.10 1430 |   -0.74 2334 |   +1.94 1316 |  Boston College
1944  Tyler Edwards             =  -0.64      172  |   -0.36 1873 |   -0.28 1885 |   -2.44 1680 |  Loyola Maryland
1945  Natalia Hall-Rosa         =  -0.64       82  |   +0.39 1180 |   -1.03 2566 |   +0.01 1482 |  Boston College
1946  Anilys Rolon              =  -0.64      172  |   -0.66 2174 |   +0.02 1554 |   -5.70 1924 |  Col. of Charleston
1947  Reagan Sipla              =  -0.65      264  |   -0.14 1655 |   -0.50 2109 |   -3.50 1752 |  IU Indy
1948  Arionna Patterson         =  -0.65      141  |   -0.27 1787 |   -0.38 1994 |   -3.59 1758 |  Louisiana
1949  Kyara Champagne           =  -0.65      141  |   +0.10 1426 |   -0.75 2348 |  -23.76 2875 |  Chicago St.
1950  Melissa Odom              =  -0.65      125  |   -0.31 1829 |   -0.34 1947 |   +5.36 1033 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Keke Butler               =  -0.65      184  |   -0.80 2302 |   +0.15 1402 |   -7.29 2042 |  Fla. Atlantic
1952  Aaryn Battle              =  -0.65      214  |   -1.46 2753 |   +0.80  791 |   -9.07 2176 |  Hampton
1953  Liv Yergensen             =  -0.66      154  |   -1.45 2749 |   +0.80  794 |   -7.87 2080 |  Pacific
1954  Nia Coleman               =  -0.66      253  |   +0.30 1254 |   -0.96 2506 |  -11.88 2355 |  West Florida
1955  Justus Fitzgerald         =  -0.66      111  |   -0.79 2286 |   +0.12 1439 |   -7.82 2076 |  Hampton
1956  Miriam Diala              =  -0.66       88  |   +0.60 1025 |   -1.26 2720 |   -9.57 2210 |  Toledo
1957  Meghan Gentile            =  -0.66      232  |   +0.46 1128 |   -1.12 2631 |   +1.43 1364 |  West Ga.
1958  Elizaveta Filchagina      =  -0.66       91  |   +0.27 1281 |   -0.93 2482 |  -10.99 2295 |  Washington St.
1959  Sophie Sene               =  -0.67      120  |   -1.08 2501 |   +0.42 1134 |   +6.42  954 |  Colorado St.
1960  Shaine Parker             =  -0.67      151  |   -1.50 2776 |   +0.83  756 |  -22.79 2847 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Savanna Jones             =  -0.67      150  |   -0.32 1839 |   -0.34 1955 |   -0.34 1509 |  Seton Hall
1962  Terryauna Griffin         =  -0.67       86  |   -0.50 2021 |   -0.17 1759 |   -4.50 1826 |  UAB
1963  Alli Carlson              =  -0.67      208  |   -1.82 2926 |   +1.16  544 |   -3.89 1781 |  Western Mich.
1964  Maia Rhay                 =  -0.67      103  |   -0.25 1769 |   -0.42 2028 |  -11.61 2336 |  Utah Tech
1965  Ava Locklear              =  -0.67      293  |   -1.26 2619 |   +0.59  975 |   +2.37 1271 |  NJIT
1966  Grace Koepke              =  -0.67      149  |   -0.99 2440 |   +0.32 1221 |  -11.57 2334 |  American
1967  Anaya Karriem             =  -0.67      138  |   -0.63 2136 |   -0.04 1622 |  -14.26 2475 |  N.C. A&T
1968  Kayden Clark              =  -0.67      187  |   +0.24 1303 |   -0.91 2464 |  -12.40 2385 |  Le Moyne
1969  Rose Azmoudeh             =  -0.67      255  |   +0.01 1515 |   -0.69 2284 |   -6.59 1985 |  Boston U.
1970  Mackenzie Blackford       =  -0.68      260  |   -0.47 1978 |   -0.21 1810 |   -1.53 1608 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Isa Grant                 =  -0.68      113  |   +0.64 1000 |   -1.31 2745 |   -8.51 2133 |  Navy
1972  Grace O'Gara              =  -0.68      308  |   +0.45 1135 |   -1.12 2637 |   +2.16 1291 |  West Ga.
1973  Ariana Williams           =  -0.68       88  |   -0.23 1749 |   -0.45 2058 |   -8.99 2170 |  IU Indy
1974  Rachael Chilicki          =  -0.68      157  |   +0.20 1330 |   -0.88 2442 |  -17.40 2633 |  Mount St. Mary's
1975  Chloe Parker              =  -0.68      127  |   -0.28 1796 |   -0.40 2019 |   -1.03 1567 |  Air Force
1976  N'na Konate               =  -0.68      130  |   -0.54 2047 |   -0.15 1736 |   -2.23 1659 |  George Washington
1977  Nicole Melious            =  -0.69      382  |   +0.97  755 |   -1.66 2910 |   +2.02 1307 |  Siena
1978  Channing Williams         =  -0.69      187  |   -0.92 2387 |   +0.24 1301 |  -17.17 2627 |  Delaware St.
1979  Cristina Sánchez Cerqueir =  -0.69      209  |   -1.34 2672 |   +0.65  910 |  -11.45 2327 |  San Jose St.
1980  Stephie Salumu            =  -0.69      216  |   -1.29 2648 |   +0.60  962 |  -16.32 2589 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Jelena Savic              =  -0.69      213  |   -0.91 2377 |   +0.22 1317 |   +3.08 1217 |  Sacramento St.
1982  Zaviyana Madison          =  -0.69      174  |   -0.91 2374 |   +0.21 1327 |   -8.80 2151 |  UIW
1983  Ella Kreuzer              =  -0.70      210  |   +0.05 1483 |   -0.75 2344 |   -3.78 1774 |  Bucknell
1984  Skyla Tuthill             =  -0.70      273  |   -0.14 1644 |   -0.56 2165 |   -6.83 2003 |  Fla. Atlantic
1985  Kinley Paterson           =  -0.70      127  |   -0.16 1674 |   -0.54 2143 |   -2.39 1675 |  USC Upstate
1986  Sophia Dignadice          =  -0.70       91  |   +0.43 1155 |   -1.13 2638 |  -12.28 2380 |  CSUN
1987  Kali Barrett              =  -0.70       94  |   -1.20 2577 |   +0.50 1059 |   -1.04 1570 |  Cincinnati
1988  Cheyanne Kemp             =  -0.70      139  |   -0.37 1884 |   -0.34 1950 |   -5.15 1870 |  Central Ark.
1989  Nia Chima                 =  -0.71      219  |   -0.83 2323 |   +0.12 1442 |   +1.96 1312 |  UMass Lowell
1990  Jasmine Jordan            =  -0.71       89  |   -0.11 1629 |   -0.60 2197 |  -12.08 2368 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Avery Cooper              =  -0.71       83  |   +0.31 1243 |   -1.02 2557 |   -5.33 1890 |  Creighton
1992  Alisha Murray             =  -0.71      156  |   -1.14 2539 |   +0.43 1125 |  -13.41 2443 |  Alabama A&M
1993  Samari Bankhead           =  -0.71      227  |   +1.39  529 |   -2.10 3026 |   -5.85 1938 |  Seton Hall
1994  Maiesha Washington        =  -0.71      195  |   -1.11 2517 |   +0.39 1162 |   -0.58 1527 |  Missouri St.
1995  Carly Sweazie             =  -0.71      112  |   -0.56 2076 |   -0.16 1748 |   -2.01 1643 |  NJIT
1996  Isabella Ragone           =  -0.71       91  |   -0.07 1589 |   -0.64 2244 |  +13.68  568 |  Notre Dame
1997  Micaela Carter            =  -0.72      330  |   +0.47 1121 |   -1.18 2668 |   -9.68 2218 |  Kansas City
1998  Diamond Hunter            =  -0.72      114  |   -1.27 2628 |   +0.55 1006 |  -31.59 3047 |  Southern U.
1999  Kamryn Kitchen            =  -0.72      219  |   +0.65  986 |   -1.37 2776 |   -2.76 1697 |  Coastal Carolina
2000  Jade Crook                =  -0.72      169  |   -0.36 1879 |   -0.36 1968 |   +8.01  845 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Izzy Pugh                 =  -0.72      228  |   +0.13 1402 |   -0.86 2420 |   -7.41 2050 |  Milwaukee
2002  Alexis Riggs              =  -0.72      136  |   -0.59 2104 |   -0.14 1724 |   -2.58 1684 |  VCU
2003  Breah Franks              =  -0.73       97  |   -1.00 2444 |   +0.27 1265 |  -11.99 2362 |  Queens (NC)
2004  Christa Ramos             =  -0.73       89  |   -0.34 1858 |   -0.38 1996 |  -14.40 2488 |  Central Conn. St.
2005  A'Maya Holton             =  -0.73      199  |   -0.50 2022 |   -0.23 1835 |   -9.75 2226 |  UIW
2006  Jarahle Daniels           =  -0.73      220  |   -1.28 2640 |   +0.55 1007 |   +2.09 1300 |  Bethune-Cookman
2007  Sira Diarra               =  -0.73       92  |   -0.95 2411 |   +0.21 1326 |   -2.82 1703 |  Robert Morris
2008  Joi Johnson               =  -0.73      111  |   -0.35 1863 |   -0.39 2000 |  -13.61 2453 |  Jackson St.
2009  Alena Cofield             =  -0.73      129  |   -0.31 1828 |   -0.42 2030 |   -4.37 1818 |  Rider
2010  Cloe Vecina               =  -0.74      284  |   +0.18 1355 |   -0.92 2465 |   -0.06 1485 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alanna Neale              =  -0.75      291  |   +0.00 1527 |   -0.75 2342 |   -2.38 1672 |  Seattle U
2012  Brooklyn Fely             =  -0.75      246  |   -0.28 1800 |   -0.47 2071 |   -3.91 1784 |  Southern Utah
2013  Molly O'Riordan           =  -0.75      251  |   -0.90 2370 |   +0.15 1405 |   -2.64 1690 |  Dayton
2014  Sophia Pearl              =  -0.75      290  |   +0.67  977 |   -1.42 2805 |   +6.52  946 |  Furman
2015  Kadidia Toure             =  -0.75       93  |   +0.46 1127 |   -1.21 2686 |   +2.13 1297 |  Wisconsin
2016  Olivia Tredrea            =  -0.76      132  |   -0.31 1823 |   -0.45 2050 |   -6.82 2002 |  North Ala.
2017  Leah Crosby               =  -0.76      326  |   -0.75 2254 |   -0.00 1582 |  -11.42 2322 |  FDU
2018  Malvina Haziri            =  -0.76      123  |   -0.38 1900 |   -0.38 1992 |   -9.88 2236 |  Washington St.
2019  Danielle Bennett          =  -0.76      127  |   -0.49 2008 |   -0.27 1873 |   -4.22 1809 |  Nicholls
2020  Allie Roden               =  -0.76       88  |   -0.12 1633 |   -0.65 2248 |   +3.52 1182 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Mame Kane                 =  -0.76      135  |   -0.87 2340 |   +0.10 1464 |  -30.35 3032 |  Texas Southern
2022  Zoey Rixter               =  -0.77      165  |   -1.26 2616 |   +0.49 1065 |  -10.31 2258 |  Hampton
2023  Maeve McErlane            =  -0.77       91  |   -0.38 1897 |   -0.39 2002 |   +4.45 1102 |  Colorado
2024  LaReesha Cawthorn         =  -0.77      198  |   +0.31 1242 |   -1.08 2605 |   -8.90 2160 |  Tennessee Tech
2025  Aubrey Cook               =  -0.77       92  |   -1.08 2499 |   +0.31 1230 |  -14.42 2491 |  Utah Tech
2026  Nora Ezike                =  -0.77      278  |   +0.19 1343 |   -0.96 2513 |   -6.64 1988 |  Stanford
2027  Camille Wiley             =  -0.77      118  |   -1.10 2516 |   +0.33 1211 |  -24.20 2894 |  LIU
2028  Cam Ward                  =  -0.77      170  |   +0.57 1045 |   -1.35 2761 |  -10.03 2243 |  Jacksonville St.
2029  Mariah Sain               =  -0.78      259  |   -0.39 1909 |   -0.39 2003 |   -3.48 1751 |  Charlotte
2030  Eva DeChent               =  -0.78      300  |   -0.46 1976 |   -0.31 1922 |   +0.11 1475 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aysia Hinton              =  -0.79      219  |   -0.67 2186 |   -0.12 1698 |  -24.26 2896 |  N.C. Central
2032  Rylie Whitehair           =  -0.79      133  |   +0.32 1235 |   -1.10 2618 |  -14.46 2497 |  UTRGV
2033  Taylor Derkack            =  -0.79      128  |   +0.16 1375 |   -0.94 2494 |   -6.51 1981 |  Massachusetts
2034  Mia Gestosani             =  -0.79      310  |   -1.32 2662 |   +0.54 1018 |   +2.71 1241 |  NJIT
2035  Aniya Hubbard             =  -0.79      253  |   -0.32 1836 |   -0.47 2069 |   -9.25 2190 |  Troy
2036  SAMIAH.PUCKETT            =  -0.79       99  |   -0.43 1946 |   -0.37 1980 |  -10.68 2279 |  South Carolina St.
2037  Maria Anais Rodriguez     =  -0.80      197  |   -0.68 2195 |   -0.12 1700 |   -0.39 1513 |  Xavier
2038  Jaida Redwine             =  -0.80      240  |   -1.26 2617 |   +0.46 1099 |   -9.55 2208 |  South Alabama
2039  Ny'Keria Flowers          =  -0.80      103  |   +0.15 1383 |   -0.95 2504 |  -14.88 2520 |  Alabama St.
2040  Kaylea Lacey              =  -0.80      238  |   -0.23 1752 |   -0.57 2172 |   -5.34 1891 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Kali Fortson              =  -0.80       89  |   -2.12 3015 |   +1.32  452 |   -7.16 2029 |  Bradley
2042  CJ Wilson                 =  -0.81      305  |   -0.84 2326 |   +0.03 1540 |   -8.99 2169 |  South Alabama
2043  Lucia Moreno              =  -0.81       96  |   -0.90 2369 |   +0.09 1473 |  -15.90 2564 |  UC Riverside
2044  Tracey Bershers           =  -0.81      158  |   -0.12 1634 |   -0.69 2282 |  -10.02 2241 |  Kennesaw St.
2045  Gabriella Morales         =  -0.81      114  |   -0.52 2038 |   -0.29 1889 |  -10.81 2286 |  Jacksonville St.
2046  Jana Falsdottir           =  -0.81      218  |   -0.05 1572 |   -0.76 2351 |   -6.42 1977 |  Cal St. Fullerton
2047  Marley Long               =  -0.81      134  |   -0.30 1819 |   -0.51 2113 |   -3.02 1715 |  William & Mary
2048  Otaifo Esenabhalu         =  -0.81      184  |   -0.82 2319 |   +0.01 1562 |   +1.60 1350 |  North Texas
2049  Amiyah Donaldson          =  -0.81      114  |   -1.46 2757 |   +0.65  912 |   -8.88 2158 |  Hampton
2050  Rita Gomes                =  -0.82      106  |   -0.08 1600 |   -0.73 2319 |  -10.85 2289 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  MORGAN.COCHRAN            =  -0.82      129  |   -1.85 2937 |   +1.03  620 |   -6.18 1962 |  South Carolina St.
2052  Colleen Besachio          =  -0.82      131  |   -0.39 1912 |   -0.44 2037 |   -4.57 1834 |  Rider
2053  Reagan Jackson            =  -0.83      166  |   -0.68 2194 |   -0.15 1734 |   -1.02 1565 |  Cincinnati
2054  Viktoria Ranisavljevic    =  -0.83      189  |   -0.78 2277 |   -0.05 1626 |   -5.52 1909 |  UAB
2055  Kimora Smith              =  -0.83      102  |   -0.87 2348 |   +0.04 1523 |   -9.56 2209 |  South Carolina St.
2056  Victoria Rivera           =  -0.83      209  |   -1.03 2468 |   +0.20 1349 |  -11.25 2319 |  Pacific
2057  Avery Gordon              =  -0.84      163  |   -0.41 1930 |   -0.42 2031 |   +1.48 1360 |  Purdue
2058  Osadebamwen Igbinedion Om =  -0.84      197  |   -0.93 2395 |   +0.09 1472 |  -11.24 2317 |  Valparaiso
2059  Catherine Gilwee          =  -0.84      287  |   +1.32  572 |   -2.16 3034 |   -2.39 1674 |  Vermont
2060  Zeynep Ozel               =  -0.84      258  |   -0.67 2181 |   -0.18 1766 |   -0.95 1556 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Hannah Moss               =  -0.85      147  |   +0.02 1509 |   -0.87 2432 |   +3.28 1201 |  Western Caro.
2062  Kayanna Cox               =  -0.85      198  |   -0.24 1761 |   -0.61 2210 |   -8.26 2107 |  UIW
2063  Laura Molnárová           =  -0.85      119  |   +0.10 1421 |   -0.96 2510 |  -18.94 2707 |  LIU
2064  JoJo Nworie               =  -0.85      178  |   -0.56 2079 |   -0.29 1903 |  -12.71 2403 |  Pacific
2065  Jadyn Fife                =  -0.85      172  |   -0.55 2060 |   -0.31 1917 |   -6.15 1960 |  East Texas A&M
2066  Jailah Pelly              =  -0.86      246  |   +0.16 1373 |   -1.01 2553 |  -17.41 2635 |  Ark.-Pine Bluff
2067  Aiyanna Culver            =  -0.86      114  |   +0.02 1508 |   -0.88 2440 |   -8.36 2118 |  ULM
2068  Ari Turla                 =  -0.86       98  |   +0.06 1468 |   -0.93 2477 |  -10.61 2278 |  FGCU
2069  Leyocha Marigney          =  -0.86      126  |   -1.34 2675 |   +0.48 1078 |   -8.28 2111 |  Marshall
2070  Jada Cook                 =  -0.87      170  |   +0.14 1394 |   -1.01 2548 |   -2.89 1705 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Allison Schwertner        =  -0.87      217  |   -0.32 1835 |   -0.55 2148 |   -6.78 2000 |  Boston U.
2072  Taylor Smith              =  -0.87      303  |   -0.06 1575 |   -0.81 2388 |   -0.70 1538 |  Gonzaga
2073  Kylie Marshall            =  -0.87      169  |   -1.43 2732 |   +0.56 1000 |   +5.28 1036 |  Southern Miss.
2074  Sa'Mahn Johnson           =  -0.87      207  |   +0.64  996 |   -1.51 2843 |   -5.44 1900 |  NIU
2075  Zamyra Goode              =  -0.87       96  |   -0.34 1854 |   -0.53 2133 |   -8.09 2099 |  North Ala.
2076  Parris Parham             =  -0.87      272  |   -0.87 2344 |   -0.00 1578 |   +1.83 1328 |  West Ga.
2077  Genevive Wedemeyer        =  -0.87      212  |   -0.39 1915 |   -0.48 2082 |   +1.13 1383 |  Bryant
2078  Kira-May Filemu           =  -0.87      217  |   -0.54 2055 |   -0.33 1936 |   -6.70 1992 |  CSUN
2079  Nyaluak Dak               =  -0.87      128  |   -0.46 1972 |   -0.41 2021 |   -9.74 2225 |  Omaha
2080  Jasmine Mckay             =  -0.87      248  |   -0.99 2436 |   +0.11 1451 |   -9.97 2239 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Anaya Harris              =  -0.87      141  |   -0.02 1543 |   -0.86 2423 |   -7.04 2021 |  Marshall
2082  Jayla Williams            =  -0.88      122  |   -1.14 2540 |   +0.26 1269 |   -6.03 1950 |  Creighton
2083  Lexi Blue                 =  -0.89      231  |   -0.01 1540 |   -0.88 2438 |   +0.35 1458 |  Northwestern
2084  Achol Agok                =  -0.89      269  |   -1.19 2567 |   +0.30 1245 |   +0.96 1399 |  UMass Lowell
2085  Christina Liggio          =  -0.89      153  |   -1.01 2455 |   +0.12 1441 |   -6.40 1975 |  Navy
2086  Cici Hernandez            =  -0.89      267  |   +0.23 1315 |   -1.12 2632 |   -4.68 1841 |  Mercyhurst
2087  MELONEY.THAMES            =  -0.89      226  |   -0.05 1573 |   -0.84 2409 |   +4.12 1135 |  Southern Miss.
2088  Arly Zapata               =  -0.89      130  |   -0.55 2073 |   -0.34 1952 |  -18.74 2693 |  Coppin St.
2089  Maeva Fotsa               =  -0.90       99  |   -0.07 1581 |   -0.83 2399 |   -7.28 2039 |  Robert Morris
2090  Nadia Bernard             =  -0.90      155  |   -0.77 2274 |   -0.12 1711 |   -7.75 2071 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Cameron McNamara          =  -0.90      251  |   -0.40 1923 |   -0.50 2104 |   +2.30 1278 |  Bryant
2092  Nika Lokica               =  -0.90      299  |   +0.72  933 |   -1.62 2895 |   -2.80 1701 |  Purdue Fort Wayne
2093  Ayianna Johnson           =  -0.90      148  |   -0.20 1714 |   -0.70 2293 |   +5.82  994 |  Arkansas
2094  Olivia Flynn              =  -0.90      199  |   +0.15 1381 |   -1.06 2583 |   -3.99 1788 |  IU Indy
2095  Enjulina Gonzalez         =  -0.91      299  |   +0.81  862 |   -1.71 2928 |  -15.09 2532 |  Penn St.
2096  Inieye Oruh               =  -0.91      141  |   -1.33 2665 |   +0.42 1130 |   -6.09 1957 |  Seton Hall
2097  Jenna Cook                =  -0.91       82  |   -0.52 2040 |   -0.38 1995 |  -14.22 2473 |  Central Ark.
2098  Teriyah McFadden          =  -0.91      287  |   -1.85 2940 |   +0.95  670 |  -12.06 2366 |  LIU
2099  Ava Marr                  =  -0.91      213  |   -0.33 1846 |   -0.58 2178 |   +4.98 1060 |  Fresno St.
2100  Teyahna Bond              =  -0.91      155  |   +0.05 1485 |   -0.96 2511 |  -12.43 2391 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Keshia Vitalicio          =  -0.91      113  |   -0.39 1920 |   -0.52 2119 |   -7.21 2035 |  Lehigh
2102  Takeira Ramey             =  -0.91      143  |   -1.23 2603 |   +0.32 1223 |   -5.81 1931 |  Loyola Maryland
2103  Skylar Durley             =  -0.91      194  |   -0.38 1899 |   -0.54 2139 |  -14.46 2496 |  Penn St.
2104  Rory Conboy               =  -0.92      112  |   -0.65 2162 |   -0.26 1865 |  -12.94 2416 |  SIUE
2105  Danielle Cameron          =  -0.92      250  |   -0.28 1801 |   -0.64 2236 |   -1.04 1569 |  Youngstown St.
2106  Ali'a Matavao             =  -0.92      116  |   -1.43 2728 |   +0.51 1053 |   -3.33 1733 |  LMU (CA)
2107  Dylan Tse                 =  -0.92       82  |   -1.52 2785 |   +0.59  974 |  -15.03 2530 |  UC Riverside
2108  Zy Thompson               =  -0.92      128  |   -0.06 1574 |   -0.87 2428 |   -5.83 1933 |  McNeese
2109  Amina Gray                =  -0.93      344  |   -0.93 2396 |   +0.01 1568 |   -7.00 2019 |  Arkansas St.
2110  Madison Carlton           =  -0.93      186  |   +0.01 1518 |   -0.94 2490 |   +6.25  970 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Brianna Hill              =  -0.93      125  |   -1.29 2650 |   +0.36 1182 |  -24.61 2910 |  Chicago St.
2112  Ema Karim                 =  -0.93      205  |   -0.25 1767 |   -0.69 2281 |   -4.12 1800 |  Hofstra
2113  Alex Covill               =  -0.93      206  |   -0.48 1994 |   -0.46 2062 |   -9.14 2184 |  Washington St.
2114  Elauni Bennett            =  -0.93      253  |   +0.10 1427 |   -1.04 2569 |  -10.55 2274 |  Kansas City
2115  Breasia Coit              =  -0.93       86  |   -0.06 1579 |   -0.87 2435 |  -18.13 2669 |  Florida A&M
2116  Mirembe Twehamye Montanan =  -0.94      227  |   +0.41 1165 |   -1.35 2760 |  -17.22 2629 |  Utah St.
2117  Sierra Carson             =  -0.94      170  |   -1.28 2635 |   +0.34 1202 |   -1.37 1596 |  Dartmouth
2118  Cece McNair               =  -0.94      167  |   -0.19 1702 |   -0.75 2341 |   -8.62 2137 |  Milwaukee
2119  Aina Grane Torres         =  -0.94      184  |   -1.22 2588 |   +0.27 1264 |   -8.42 2127 |  Boston U.
2120  Emma Bryant               =  -0.95      118  |   -2.05 2999 |   +1.10  576 |   -4.59 1837 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Tiarna Chambers-Desmond   =  -0.95      142  |   -1.03 2467 |   +0.08 1484 |   -6.30 1967 |  UNC Greensboro
2122  Kennedy Herrig            =  -0.95      102  |   -0.20 1717 |   -0.74 2337 |  -12.57 2399 |  Western Ill.
2123  Ellery Minch              =  -0.95       89  |   -0.21 1723 |   -0.73 2325 |   -8.54 2134 |  Western Ky.
2124  Zyriah Price              =  -0.95      137  |   -0.42 1940 |   -0.53 2131 |   -8.82 2154 |  Hawaii
2125  Hayden Kaut               =  -0.95      101  |   +0.25 1295 |   -1.20 2682 |   -9.09 2180 |  Montana
2126  Ada Anamekwe              =  -0.95      229  |   -0.95 2417 |   +0.00 1575 |   -0.52 1521 |  Mercer
2127  Maxine Sutisna            =  -0.95       91  |   +0.10 1432 |   -1.05 2578 |   -8.38 2121 |  Cal St. Fullerton
2128  Azalia Hoover             =  -0.96       89  |   -0.59 2108 |   -0.36 1979 |  -21.61 2807 |  Grambling
2129  Jasmine Matthews          =  -0.96      187  |   +0.06 1473 |   -1.01 2556 |   -4.43 1821 |  Nicholls
2130  Lucia Navarro             =  -0.96      111  |   -0.91 2376 |   -0.05 1627 |  -15.66 2559 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Ashlynn Chlarson          =  -0.96      146  |   -0.70 2212 |   -0.26 1858 |   -0.78 1546 |  Grand Canyon
2132  Gwendlyn McGrew           =  -0.96      227  |   -0.27 1793 |   -0.69 2280 |   -8.89 2159 |  UIW
2133  Helena Keane              =  -0.96      140  |   -0.89 2365 |   -0.06 1643 |   -1.59 1610 |  Yale
2134  Sa'lah Hemingway          =  -0.96      212  |   -0.34 1861 |   -0.61 2215 |   -3.42 1745 |  Howard
2135  Lucy Aherne               =  -0.96      133  |   -0.63 2141 |   -0.33 1935 |  -14.38 2486 |  Saint Mary's (CA)
2136  Nal'La Bennett            =  -0.96      226  |   -1.77 2896 |   +0.80  787 |   -8.03 2094 |  Longwood
2137  Kailah Correa             =  -0.97      130  |   -0.75 2249 |   -0.22 1820 |   -1.50 1607 |  Monmouth
2138  Tyja Beans                =  -0.97      115  |   -0.16 1669 |   -0.81 2389 |  -10.54 2273 |  Col. of Charleston
2139  Camille Nesmith           =  -0.97      127  |   -0.94 2406 |   -0.03 1604 |   +2.21 1287 |  SMU
2140  Justine Henry             =  -0.97      314  |   +0.32 1234 |   -1.29 2738 |   -6.96 2010 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Ari Mercado               =  -0.98       96  |   -1.31 2653 |   +0.33 1214 |   -5.20 1874 |  William & Mary
2142  Lauren Wright             =  -0.98      184  |   -0.79 2291 |   -0.19 1779 |   -9.66 2216 |  American
2143  Emilie Beggs              =  -0.98       99  |   +0.43 1154 |   -1.41 2798 |   +0.41 1450 |  San Francisco
2144  Jessica Wangolo           =  -0.98      119  |   -0.37 1883 |   -0.61 2216 |  -15.20 2538 |  Le Moyne
2145  Ally Pape                 =  -0.98      156  |   -1.14 2541 |   +0.16 1394 |   -8.46 2130 |  Cornell
2146  Audrey Bhesania           =  -0.99      155  |   -0.48 1996 |   -0.51 2115 |  -13.04 2424 |  Saint Mary's (CA)
2147  Bailey Tabeling           =  -0.99      187  |   -0.39 1918 |   -0.59 2192 |   -6.75 1999 |  Ohio
2148  Clarke Jackson            =  -0.99      269  |   -0.43 1948 |   -0.56 2166 |   -6.02 1949 |  Cornell
2149  Mia Davis                 =  -0.99      243  |   -0.22 1738 |   -0.77 2362 |   -6.73 1996 |  Old Dominion
2150  Maya Layton               =  -0.99      183  |   -1.53 2791 |   +0.54 1017 |  -24.22 2895 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Shaena Brew               =  -0.99      296  |   +0.30 1252 |   -1.29 2736 |  -12.48 2392 |  Akron
2152  Stephany Goncalves        =  -0.99      161  |   -0.93 2389 |   -0.07 1647 |  -12.88 2414 |  Tarleton St.
2153  Ava Gugliuzza             =  -1.00      305  |   -0.14 1645 |   -0.86 2419 |   -8.09 2100 |  SIUE
2154  Bria Watkins              =  -1.00      248  |   -0.57 2089 |   -0.43 2035 |   -0.65 1529 |  Drexel
2155  Ruth Banjoko              =  -1.00      171  |   +0.11 1416 |   -1.11 2627 |  -20.40 2766 |  Ark.-Pine Bluff
2156  Naomi Benson              =  -1.00       90  |   -0.87 2345 |   -0.13 1719 |   -1.60 1611 |  Cincinnati
2157  Jayda Holiman             =  -1.00       88  |   -0.41 1925 |   -0.60 2195 |  -14.79 2515 |  East Carolina
2158  Unique Horton             =  -1.01      184  |   -0.73 2235 |   -0.28 1876 |   -3.36 1737 |  Ga. Southern
2159  Milly Sharp               =  -1.01      135  |   -0.19 1701 |   -0.82 2393 |   -1.78 1625 |  Boise St.
2160  Tea Cleante               =  -1.02      177  |   -1.45 2740 |   +0.43 1122 |   +8.20  834 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Mimi Moon                 =  -1.02       91  |   -0.54 2049 |   -0.48 2088 |  -10.48 2266 |  Cal St. Fullerton
2162  Sidni Middleton           =  -1.02      229  |   -0.76 2260 |   -0.26 1859 |  -10.77 2284 |  UT Martin
2163  Mya Jones                 =  -1.02      171  |   +0.30 1255 |   -1.32 2749 |   -0.71 1540 |  West Ga.
2164  Mikayla Parks             =  -1.02      247  |   +0.29 1257 |   -1.32 2747 |   +7.47  884 |  Kansas St.
2165  Madison Hall              =  -1.03       90  |   +0.09 1437 |   -1.12 2630 |   -9.29 2194 |  Vermont
2166  Zanai Barnett-Gay         =  -1.03      333  |   -0.15 1663 |   -0.88 2439 |   -5.96 1945 |  Navy
2167  Tayla Barros              =  -1.03      182  |   -1.04 2477 |   +0.01 1566 |  -10.25 2256 |  Troy
2168  Paula Pique               =  -1.03      332  |   -0.39 1913 |   -0.64 2241 |   -0.96 1557 |  Cleveland St.
2169  Lilly Thomas              =  -1.03      211  |   +0.77  890 |   -1.81 2957 |  -10.36 2261 |  Quinnipiac
2170  Jade Clack                =  -1.03      220  |   -0.49 2018 |   -0.54 2145 |   +9.61  761 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Madison Ayers             =  -1.04      249  |   -0.07 1588 |   -0.97 2519 |  -16.47 2598 |  Southeast Mo. St.
2172  Sravya Janapati           =  -1.04      154  |   -0.37 1890 |   -0.67 2265 |   -7.35 2047 |  Brown
2173  April Edwards             =  -1.04      208  |   -0.33 1844 |   -0.71 2305 |   -4.51 1827 |  Howard
2174  Jada Mills                =  -1.04      137  |   -0.94 2403 |   -0.10 1682 |  -19.28 2718 |  Saint Peter's
2175  Khloe Miller              =  -1.05      143  |   -0.65 2163 |   -0.40 2008 |   -2.32 1666 |  Temple
2176  Sara Barhoum              =  -1.05      207  |   -0.35 1864 |   -0.70 2297 |  -15.31 2545 |  Portland St.
2177  Dekyra Mitchell           =  -1.05       98  |   -0.22 1739 |   -0.83 2402 |  -24.87 2921 |  Alcorn
2178  Alyssa Bartlett           =  -1.05      162  |   -1.13 2535 |   +0.08 1487 |   -3.30 1731 |  South Dakota
2179  Jayda Queeley             =  -1.05       98  |   -0.64 2153 |   -0.41 2020 |   -1.17 1582 |  San Francisco
2180  Fabiana Poindujour        =  -1.05      267  |   -0.50 2025 |   -0.55 2154 |   -8.33 2114 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Va'Nyah Otey              =  -1.06      181  |   -0.47 1988 |   -0.58 2181 |  -12.31 2381 |  Central Conn. St.
2182  Madison Williams          =  -1.06      147  |   +0.01 1520 |   -1.07 2594 |  -10.53 2271 |  UIW
2183  Jasmine Fearne            =  -1.06      136  |   +0.66  981 |   -1.72 2929 |  -11.47 2331 |  Wright St.
2184  Ciniya Moore              =  -1.07      217  |   +0.07 1457 |   -1.14 2646 |   -1.11 1574 |  Yale
2185  Lena Walz                 =  -1.07      263  |   -1.12 2523 |   +0.05 1512 |   -4.91 1859 |  Mercyhurst
2186  Rissi Smith               =  -1.07       97  |   -0.12 1632 |   -0.95 2500 |  -19.50 2730 |  Stonehill
2187  Tatum Brown               =  -1.07      192  |   +0.09 1436 |   -1.16 2654 |   -7.51 2056 |  Jacksonville
2188  Audrey Shields            =  -1.07      143  |   -0.60 2115 |   -0.47 2077 |   -8.21 2104 |  Providence
2189  Jizelle James             =  -1.08      122  |   -1.70 2868 |   +0.62  935 |  -11.45 2328 |  Norfolk St.
2190  Maraja Pass               =  -1.08      151  |   -0.54 2054 |   -0.54 2142 |  -15.79 2563 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Bailey Hape               =  -1.08      110  |   -1.19 2571 |   +0.11 1455 |  -18.07 2666 |  Samford
2192  Mari Milton               =  -1.08      319  |   -1.06 2486 |   -0.02 1596 |   -6.63 1987 |  Wichita St.
2193  Mackenzie Mori            =  -1.08       87  |   -0.83 2321 |   -0.26 1856 |  -16.98 2621 |  Maine
2194  Aina Perez Mesquida       =  -1.08      174  |   -0.93 2394 |   -0.15 1742 |   -3.63 1762 |  Rider
2195  Kendall Scott             =  -1.08      136  |   -0.51 2032 |   -0.57 2175 |  -15.70 2560 |  Delaware
2196  Jenna Twedt               =  -1.09      189  |   +0.32 1233 |   -1.41 2796 |  -20.04 2754 |  UNI
2197  Skyler Walker             =  -1.09      131  |   -1.48 2763 |   +0.39 1167 |  -16.83 2615 |  Stonehill
2198  Anna McCarn               =  -1.09      129  |   -1.24 2610 |   +0.14 1411 |  -16.31 2588 |  Lindenwood
2199  Mya Hamilton              =  -1.10      167  |   -0.63 2140 |   -0.47 2074 |   -7.85 2077 |  Winthrop
2200  Destiny Robinson          =  -1.10      146  |   -0.34 1859 |   -0.76 2352 |   -6.85 2005 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Kamryn Corporan           =  -1.10      205  |   -0.20 1715 |   -0.90 2453 |   -9.20 2188 |  Jacksonville St.
2202  Zahra King                =  -1.10      268  |   -0.65 2160 |   -0.45 2053 |   +0.93 1401 |  SMU
2203  Savannah Robinson-Holmes  =  -1.11      184  |   -1.35 2680 |   +0.25 1290 |   -6.05 1953 |  UNC Greensboro
2204  Kamryn Wilson             =  -1.11      251  |   -0.75 2248 |   -0.36 1970 |   -9.15 2185 |  Lamar University
2205  Amelia Hobson             =  -1.11      212  |   +0.48 1117 |   -1.58 2876 |   -7.17 2030 |  FGCU
2206  Sofia Wilson              =  -1.11      237  |   -0.81 2305 |   -0.30 1910 |   -6.08 1956 |  Mercyhurst
2207  Dani Guedet               =  -1.11      227  |   -0.32 1832 |   -0.79 2377 |  -11.10 2303 |  Valparaiso
2208  Kam'Ren Rhodes            =  -1.12      104  |   -0.00 1534 |   -1.11 2628 |  -18.02 2663 |  Akron
2209  Reese Downey              =  -1.12      362  |   -1.53 2790 |   +0.41 1149 |  -11.34 2320 |  FDU
2210  Kennedy Younkin           =  -1.12      158  |   -1.82 2923 |   +0.70  863 |  -22.47 2840 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Yves Cox                  =  -1.12      124  |   -0.49 2007 |   -0.63 2228 |  -15.93 2565 |  N.C. A&T
2212  Olivia Owens              =  -1.12      200  |   -0.25 1773 |   -0.87 2430 |   -2.25 1662 |  San Diego
2213  Maddison Krug             =  -1.12      116  |   -1.49 2768 |   +0.37 1178 |  -10.54 2272 |  Lafayette
2214  Molly Mescall             =  -1.12      127  |   -1.59 2827 |   +0.47 1089 |   -8.83 2155 |  Canisius
2215  Anica Skrivan             =  -1.13       91  |   -0.61 2123 |   -0.52 2122 |  -29.12 3015 |  Charleston So.
2216  Trinity Vance             =  -1.13      271  |   +0.33 1226 |   -1.46 2825 |   -6.33 1969 |  Old Dominion
2217  Juliana Aragon            =  -1.14      232  |   +1.17  647 |   -2.30 3068 |   -6.37 1973 |  Cal St. Fullerton
2218  Angela Le Faou            =  -1.14      174  |   -0.46 1969 |   -0.68 2268 |  -11.97 2361 |  Loyola Chicago
2219  Maddie Fitzpatrick        =  -1.14      361  |   -0.74 2244 |   -0.40 2012 |   -7.81 2075 |  Maine
2220  Delaney Arredondo         =  -1.14      134  |   -0.91 2381 |   -0.23 1828 |  -11.74 2346 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kailee Beaudion-Foliaki   =  -1.14      184  |   +0.22 1318 |   -1.36 2774 |   -2.77 1699 |  Northeastern
2222  Ify Nwaobi                =  -1.15      201  |   -1.00 2446 |   -0.14 1733 |   -7.25 2036 |  Liberty
2223  Wesleigh Fergsuon         =  -1.15      141  |   +0.04 1493 |   -1.18 2669 |  -18.13 2668 |  Mount St. Mary's
2224  Kelyn Johnson             =  -1.15      115  |   -0.22 1740 |   -0.93 2474 |  -18.77 2696 |  Evansville
2225  Hildur Gunnsteinsdóttir   =  -1.15      210  |   -0.78 2281 |   -0.37 1981 |   -7.86 2079 |  Boston U.
2226  Aikaterini Sotiria Yfanto =  -1.15       98  |   -0.70 2211 |   -0.45 2057 |  -26.56 2961 |  Georgia St.
2227  Ryann Jennings            =  -1.15      307  |   +0.09 1435 |   -1.24 2704 |   -7.28 2041 |  Lehigh
2228  Alexica Murphy            =  -1.15      201  |   +0.25 1292 |   -1.41 2799 |   -9.62 2212 |  South Carolina St.
2229  Erin Edmonds              =  -1.15      246  |   -0.88 2355 |   -0.27 1874 |   +2.19 1289 |  New Hampshire
2230  Taylor Ross               =  -1.15      157  |   +0.60 1024 |   -1.76 2944 |   -9.37 2198 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Carys Roy                 =  -1.15      179  |   -0.32 1838 |   -0.83 2403 |  -17.16 2625 |  Saint Peter's
2232  Tiana Thompson            =  -1.16      235  |   -0.20 1712 |   -0.95 2503 |   -9.78 2230 |  La Salle
2233  Naomi Wilson              =  -1.16       95  |   -2.07 3004 |   +0.91  688 |  -25.87 2949 |  Merrimack
2234  Lilah Turnbull            =  -1.16      208  |   -2.00 2985 |   +0.85  748 |  -22.13 2821 |  Central Mich.
2235  Tess Wiczek               =  -1.16      185  |   +0.38 1184 |   -1.54 2859 |  -14.72 2512 |  Lipscomb
2236  Olivia Smith              =  -1.16      282  |   -1.08 2496 |   -0.08 1656 |   -4.87 1856 |  IU Indy
2237  Deborah Ogayemi           =  -1.16      200  |   -1.36 2690 |   +0.20 1351 |   -7.76 2072 |  Sam Houston
2238  Maya Robinson             =  -1.16       97  |   -0.80 2296 |   -0.37 1982 |  -12.41 2389 |  Winthrop
2239  Mildred Dibua             =  -1.16      227  |   -0.48 1999 |   -0.68 2271 |   -6.88 2006 |  East Carolina
2240  Keileen Thompson-Edwards  =  -1.17      105  |   -1.38 2702 |   +0.22 1322 |  -33.74 3066 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  MADDIE.LEACH              =  -1.17      149  |   -0.62 2132 |   -0.54 2147 |   +1.70 1337 |  James Madison
2242  Anya George               =  -1.17      255  |   -1.39 2704 |   +0.22 1316 |  -17.94 2659 |  Coppin St.
2243  Tia Bryant                =  -1.17      100  |   -0.44 1957 |   -0.73 2321 |  -22.71 2845 |  Gardner-Webb
2244  Nikola Zdenkova           =  -1.17      111  |   -0.33 1845 |   -0.84 2406 |  -19.36 2724 |  Saint Peter's
2245  Ashley Garner             =  -1.17      185  |   -1.36 2684 |   +0.18 1368 |   -6.59 1983 |  UAB
2246  Brooklyn Vaughn           =  -1.18      258  |   +0.10 1425 |   -1.28 2728 |   -9.48 2203 |  Loyola Chicago
2247  Lucy Hood                 =  -1.18      131  |   -0.17 1683 |   -1.00 2542 |   -4.34 1815 |  ETSU
2248  Jameela James             =  -1.18      119  |   -0.73 2237 |   -0.45 2051 |   -4.76 1851 |  Saint Louis
2249  Taylor Barner             =  -1.18      168  |   -0.28 1803 |   -0.90 2454 |   -9.28 2193 |  Providence
2250  Breaunna Ward             =  -1.19      131  |   -1.48 2762 |   +0.29 1249 |   -8.43 2128 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Mya Zaccagnini            =  -1.19      119  |   +0.76  900 |   -1.94 2992 |  -14.84 2517 |  Iona
2252  Jermesha Frierson         =  -1.19      284  |   -1.36 2683 |   +0.17 1389 |   -8.06 2097 |  Arkansas St.
2253  Ella Corry                =  -1.19      306  |   +0.18 1350 |   -1.37 2777 |   -8.93 2164 |  Buffalo
2254  Alma Rashelbach           =  -1.19      129  |   -1.81 2919 |   +0.62  938 |  -24.53 2907 |  Northern Ky.
2255  Sydne Tolbert             =  -1.19      274  |   -0.27 1788 |   -0.93 2475 |   +0.60 1432 |  West Ga.
2256  Amaya Williams            =  -1.20      113  |   -0.49 2019 |   -0.70 2295 |   -5.64 1918 |  UT Arlington
2257  Mia Nicastro              =  -1.20      263  |   +0.05 1480 |   -1.25 2707 |   -8.41 2125 |  Western Ill.
2258  Mariyah Brown             =  -1.20       86  |   -0.07 1584 |   -1.13 2642 |  -19.12 2710 |  Jacksonville
2259  Evelyn Martyn             =  -1.20       89  |   -0.18 1692 |   -1.02 2558 |  -11.63 2338 |  Pepperdine
2260  Faith Acker               =  -1.20      145  |   -0.34 1855 |   -0.86 2422 |  -12.20 2378 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Malia Tharpe              =  -1.21      122  |   +0.56 1053 |   -1.77 2948 |   -4.88 1858 |  FIU
2262  Tabi Clark                =  -1.21      134  |   -1.73 2883 |   +0.52 1029 |   -5.45 1901 |  Utah Valley
2263  Siena Guttadauro          =  -1.21      156  |   +0.64  999 |   -1.85 2964 |   -4.09 1798 |  Weber St.
2264  Amaya Robinson            =  -1.22      132  |   +0.95  764 |   -2.17 3041 |   -3.89 1782 |  Duquesne
2265  Jasmine Davis             =  -1.22      239  |   -0.59 2102 |   -0.63 2229 |  -19.72 2742 |  Ark.-Pine Bluff
2266  Ryiah Wilson              =  -1.22      136  |   -1.36 2682 |   +0.13 1421 |  -10.97 2293 |  Winthrop
2267  Meegan Fahy               =  -1.23      231  |   -0.46 1968 |   -0.77 2358 |   -3.65 1765 |  Purdue Fort Wayne
2268  Faith McCallop            =  -1.23      130  |   -1.01 2449 |   -0.22 1817 |  -11.25 2318 |  Central Ark.
2269  Lili Harrison             =  -1.23      101  |   -1.69 2862 |   +0.46 1098 |  -13.45 2447 |  Wichita St.
2270  Kiyah Lewis               =  -1.23       84  |   -0.78 2280 |   -0.45 2047 |   -4.58 1835 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Eve Blagrove              =  -1.23      188  |   -0.31 1824 |   -0.92 2467 |  -14.70 2509 |  San Jose St.
2272  Lara Langermann           =  -1.23      325  |   -0.74 2241 |   -0.50 2105 |   -0.90 1550 |  UAlbany
2273  Meioshe Mason             =  -1.24      181  |   -0.24 1758 |   -1.00 2545 |  -15.33 2546 |  Eastern Ill.
2274  Susan Fahnbulleh          =  -1.24      186  |   -0.80 2301 |   -0.44 2043 |  -24.80 2920 |  Southeastern La.
2275  Chloe Chard Peloquin      =  -1.24      142  |   -0.76 2262 |   -0.48 2085 |  -19.86 2750 |  UT Martin
2276  Nya Burns                 =  -1.24      214  |   -1.02 2460 |   -0.22 1822 |   -5.59 1915 |  UAB
2277  Ellie Taylor              =  -1.24      126  |   -0.22 1729 |   -1.03 2565 |  -16.54 2603 |  Utah Tech
2278  Destiny Macharia          =  -1.25      109  |   -0.51 2026 |   -0.74 2336 |   +7.60  873 |  Butler
2279  Charlotte Abraham         =  -1.25      262  |   -0.76 2258 |   -0.49 2099 |   -8.28 2112 |  Washington St.
2280  Asianae Nicholson         =  -1.25      160  |   -0.61 2125 |   -0.64 2239 |  -22.90 2853 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Caydence Hadley           =  -1.25      326  |   +0.50 1100 |   -1.75 2942 |   +0.48 1441 |  Siena
2282  Mikaylah Manley           =  -1.25      111  |   -0.57 2087 |   -0.68 2277 |   -8.34 2117 |  Louisiana
2283  Kensley Feltner           =  -1.26      343  |   +0.00 1525 |   -1.26 2719 |  -12.78 2408 |  Morehead St.
2284  Emilie Sorensen           =  -1.26      257  |   -0.86 2335 |   -0.40 2018 |   -4.73 1846 |  NIU
2285  KP Parr                   =  -1.26       99  |   -0.49 2005 |   -0.77 2364 |  -31.36 3042 |  Northwestern St.
2286  Angel Wilkinson           =  -1.26      225  |   -2.02 2988 |   +0.75  822 |  -13.20 2433 |  Grambling
2287  Amijah Price              =  -1.26      209  |   -0.19 1700 |   -1.07 2595 |   -3.37 1738 |  Louisiana
2288  Julia Hall                =  -1.27      248  |   -0.21 1719 |   -1.06 2589 |   -5.52 1910 |  IU Indy
2289  Callie Levin              =  -1.27      279  |   +0.70  943 |   -1.97 2996 |  -16.20 2583 |  UNI
2290  Taryn Bond                =  -1.27      149  |   -1.23 2602 |   -0.04 1616 |  -12.38 2384 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Molly Driscoll            =  -1.27      258  |   -0.27 1791 |   -1.00 2544 |  -10.44 2263 |  American
2292  Tylissa Henderson         =  -1.27      220  |   -0.07 1593 |   -1.20 2677 |  -16.40 2595 |  Grambling
2293  Laila Tull                =  -1.28      177  |   -1.13 2533 |   -0.15 1739 |  -17.37 2632 |  Gardner-Webb
2294  Kendall Eddy              =  -1.28      279  |   -0.51 2028 |   -0.78 2367 |   -8.01 2092 |  Holy Cross
2295  Alejandra Rioja           =  -1.29      146  |   +0.29 1259 |   -1.58 2873 |  -22.84 2849 |  Niagara
2296  Samiya Jones              =  -1.29      133  |   -0.29 1805 |   -1.00 2541 |  -12.09 2372 |  Belmont
2297  Kourtney Grossman         =  -1.29      188  |   -0.34 1852 |   -0.95 2499 |   -2.93 1708 |  Eastern Wash.
2298  Bojana Radnjic            =  -1.30      220  |   -1.72 2876 |   +0.43 1128 |   -1.11 1575 |  Idaho St.
2299  Lea Vukic                 =  -1.30      204  |   -1.69 2864 |   +0.39 1169 |   -1.08 1572 |  Yale
2300  Aminata Sowe              =  -1.30      269  |   -0.69 2207 |   -0.61 2209 |   -3.38 1740 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  NyAsia McKelvey           =  -1.30      205  |   -1.98 2979 |   +0.68  883 |  -11.67 2340 |  Central Conn. St.
2302  Cire Worley               =  -1.30      210  |   -1.26 2620 |   -0.04 1621 |  -14.33 2482 |  Norfolk St.
2303  Jenna Hopp                =  -1.31      149  |   -1.09 2504 |   -0.22 1819 |   -3.08 1720 |  South Dakota
2304  Faith Walker              =  -1.31      174  |   -0.22 1736 |   -1.09 2608 |   -9.90 2238 |  Ball St.
2305  Bailey Breen              =  -1.31      127  |   -1.19 2566 |   -0.12 1709 |  -17.96 2662 |  Maine
2306  Maci Rhoades              =  -1.31      172  |   -0.58 2097 |   -0.73 2317 |  -15.34 2547 |  Valparaiso
2307  Abby Duchscherer          =  -1.31      102  |   -0.42 1942 |   -0.89 2447 |  -19.85 2749 |  North Dakota
2308  Kitali Youmans            =  -1.31      133  |   -1.22 2594 |   -0.09 1673 |  -18.44 2679 |  Chicago St.
2309  Lisa Thompson             =  -1.32      212  |   -0.22 1734 |   -1.10 2612 |  -16.54 2601 |  Utah St.
2310  Laryn Scott               =  -1.32      220  |   -0.82 2313 |   -0.50 2108 |   -4.12 1802 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Sanyiah Littlejohn        =  -1.33      128  |   +0.13 1406 |   -1.45 2820 |  -12.53 2395 |  Delaware
2312  Katarina Knezevic         =  -1.33       93  |   -0.76 2261 |   -0.57 2174 |   +0.57 1436 |  VCU
2313  Giselle Eke               =  -1.33      102  |   +0.39 1177 |   -1.72 2931 |  -18.79 2699 |  West Florida
2314  Violet McNece             =  -1.33      248  |   -1.77 2899 |   +0.44 1115 |  -12.42 2390 |  Lindenwood
2315  Kristian Hieskill         =  -1.33      116  |   -0.23 1746 |   -1.11 2620 |  -17.78 2653 |  Tarleton St.
2316  Jordanna Schrecker        =  -1.33      217  |   -1.91 2955 |   +0.57  990 |  -11.73 2345 |  Sacred Heart
2317  Ari Mason                 =  -1.34      118  |   -0.41 1931 |   -0.92 2472 |  -22.02 2815 |  LSU New Orleans
2318  Kasey Bretones            =  -1.34      254  |   -0.22 1744 |   -1.11 2629 |   -7.53 2061 |  Marist
2319  Payton Dulin              =  -1.34      173  |   -0.11 1621 |   -1.24 2699 |  -12.40 2387 |  Quinnipiac
2320  Fantasia James            =  -1.34      163  |   -1.41 2719 |   +0.07 1499 |  -10.29 2257 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Taylor Spencer            =  -1.34       90  |   -0.04 1568 |   -1.30 2742 |  -13.23 2435 |  Sam Houston
2322  Lexi Carnegie             =  -1.35      166  |   -0.74 2242 |   -0.61 2213 |   -1.70 1618 |  Monmouth
2323  Amanda Ajobiewe           =  -1.35      238  |   -0.76 2265 |   -0.59 2187 |   +0.66 1428 |  Georgetown
2324  Milee Smith               =  -1.35      132  |   -1.09 2508 |   -0.26 1866 |   -4.04 1795 |  Dayton
2325  Erika Mace                =  -1.35      298  |   -0.52 2041 |   -0.83 2397 |  -11.71 2343 |  San Jose St.
2326  Laia Izquierdo Altimira   =  -1.36      177  |   -1.56 2813 |   +0.21 1335 |   -7.87 2081 |  Manhattan
2327  Alahnna Simpson           =  -1.36      182  |   -0.17 1676 |   -1.19 2674 |  -17.24 2630 |  Eastern Ill.
2328  Ongolea Afu               =  -1.36      151  |   -0.00 1530 |   -1.36 2771 |   -1.25 1589 |  West Ga.
2329  Payton Rechlicz           =  -1.36      346  |   -0.49 2011 |   -0.87 2431 |   -7.89 2085 |  Milwaukee
2330  Rania Curry               =  -1.36      123  |   -0.26 1784 |   -1.10 2614 |  -18.44 2678 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Maliyah Lofton            =  -1.37      170  |   -1.55 2807 |   +0.19 1361 |   -0.89 1548 |  Mercer
2332  Emma Heaney               =  -1.37      129  |   -1.41 2721 |   +0.04 1531 |  -10.17 2252 |  Lafayette
2333  Naiya Carney              =  -1.38      151  |   -1.52 2786 |   +0.14 1413 |  -17.07 2622 |  A&M-Corpus Christi
2334  Zhen Verburgt             =  -1.38      226  |   -0.98 2432 |   -0.40 2011 |  -10.73 2282 |  Ball St.
2335  Karris Allen              =  -1.38      286  |   +0.15 1389 |   -1.53 2853 |  -17.53 2642 |  Southeast Mo. St.
2336  Kaylen Reed               =  -1.38      285  |   +0.02 1514 |   -1.40 2789 |   -8.72 2144 |  Western Ill.
2337  Joya Crawford             =  -1.38      214  |   +0.15 1382 |   -1.54 2858 |   -2.06 1651 |  Cincinnati
2338  Matilde Motta             =  -1.38      185  |   -1.46 2758 |   +0.08 1493 |  -16.10 2574 |  McNeese
2339  Malohni Warren            =  -1.39      167  |   -1.02 2461 |   -0.36 1972 |  -17.17 2626 |  CSU Bakersfield
2340  Teaira Kelley             =  -1.39      326  |   -0.43 1950 |   -0.96 2512 |  -10.72 2281 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Laura Frances Willis      =  -1.39      161  |   -1.31 2654 |   -0.08 1664 |  -15.21 2539 |  A&M-Corpus Christi
2342  Tiauna King               =  -1.40      176  |   -1.15 2549 |   -0.24 1844 |  -10.80 2285 |  Troy
2343  Preslee Hartsock          =  -1.40      216  |   -0.41 1932 |   -0.99 2528 |  -18.29 2675 |  Oral Roberts
2344  Averie Harding            =  -1.40      152  |   -0.13 1639 |   -1.27 2724 |   -2.43 1679 |  New Hampshire
2345  Rhianna Battles           =  -1.40      142  |   -1.14 2542 |   -0.26 1855 |  -15.65 2557 |  Jackson St.
2346  Kayla Lorenz              =  -1.40      198  |   -0.66 2168 |   -0.74 2339 |  -12.88 2413 |  San Jose St.
2347  Riley Milausnic           =  -1.40      113  |   -1.53 2792 |   +0.13 1435 |  -18.16 2671 |  UNC Asheville
2348  My'Asia Young             =  -1.40      165  |   -0.67 2180 |   -0.74 2331 |   +2.48 1258 |  Western Caro.
2349  Amina Traore              =  -1.40      268  |   -0.15 1659 |   -1.26 2713 |   -4.88 1857 |  Marquette
2350  Chania Price              =  -1.41      214  |   -0.43 1951 |   -0.98 2526 |   +0.02 1481 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  McKenna Hoyt              =  -1.41       86  |   -0.45 1963 |   -0.96 2516 |  -16.18 2582 |  Longwood
2352  Elana Weisman             =  -1.41      267  |   -0.63 2137 |   -0.79 2371 |   -4.07 1796 |  Bucknell
2353  Olivia Austin             =  -1.42      195  |   -2.10 3010 |   +0.68  876 |   -3.24 1727 |  Dartmouth
2354  MD Ntambue                =  -1.42      306  |   -1.25 2615 |   -0.16 1755 |  -10.50 2268 |  Loyola Chicago
2355  Gloria Tony               =  -1.42      215  |   -1.13 2534 |   -0.29 1898 |   -6.90 2007 |  UNC Greensboro
2356  Finley Kennedy            =  -1.43      243  |   -0.38 1895 |   -1.05 2576 |  -14.38 2485 |  West Florida
2357  Noelia Mourino            =  -1.43      137  |   -0.72 2232 |   -0.70 2300 |   -1.09 1573 |  San Francisco
2358  Chrishawn Coleman         =  -1.43      269  |   -0.56 2080 |   -0.87 2429 |  -12.50 2393 |  Kansas City
2359  Aeris Macon               =  -1.43      174  |   -1.12 2526 |   -0.31 1918 |  -17.55 2645 |  Grambling
2360  Mylee Guinn               =  -1.43      132  |   -1.61 2833 |   +0.18 1364 |   +6.41  955 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Keira Hudson              =  -1.43      187  |   -1.53 2795 |   +0.10 1466 |   -5.55 1912 |  USC Upstate
2362  Alex Brown                =  -1.43      121  |   -1.24 2609 |   -0.20 1788 |   -5.24 1882 |  Stony Brook
2363  Juju Leroux               =  -1.43      238  |   -1.24 2612 |   -0.19 1782 |   -8.92 2163 |  Fla. Atlantic
2364  Maddie Moody              =  -1.44      167  |   +0.15 1388 |   -1.58 2878 |   -8.85 2157 |  Marshall
2365  Leah Middleton            =  -1.44      308  |   +0.27 1282 |   -1.70 2924 |   -5.40 1897 |  NIU
2366  Riley Stack               =  -1.44      262  |   +0.86  822 |   -2.30 3066 |   -8.40 2124 |  Old Dominion
2367  Kaylyn Lelie              =  -1.44       97  |   -1.18 2561 |   -0.26 1861 |  -31.71 3048 |  Bellarmine
2368  Janette Aarnio            =  -1.44      325  |   +0.37 1191 |   -1.81 2959 |  -14.29 2478 |  UTRGV
2369  Da'Naya Ross              =  -1.44      314  |   +0.62 1008 |   -2.06 3018 |  -17.46 2636 |  Grambling
2370  Ni'Rah Clark              =  -1.45      148  |   -0.51 2029 |   -0.94 2488 |  -14.79 2516 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Raven Sims                =  -1.45      232  |   +0.94  770 |   -2.39 3080 |  -13.44 2446 |  UT Martin
2372  Mya Alston                =  -1.45      128  |   -0.51 2031 |   -0.94 2486 |  -13.15 2430 |  Quinnipiac
2373  Sarah Baker               =  -1.45      160  |   -0.94 2405 |   -0.50 2111 |   -4.54 1830 |  Youngstown St.
2374  Jordan Meulemans          =  -1.45      300  |   -0.09 1603 |   -1.36 2772 |   -5.31 1889 |  Marquette
2375  Riley Smith               =  -1.45       96  |   -1.67 2857 |   +0.22 1318 |  -27.21 2972 |  Central Mich.
2376  Leyla Minor               =  -1.45      216  |   -1.16 2550 |   -0.29 1902 |   -6.66 1989 |  UNC Greensboro
2377  Kelian Cedano             =  -1.45      204  |   -0.43 1947 |   -1.02 2564 |   -7.86 2078 |  Hofstra
2378  Nevaeh Wingate            =  -1.45      142  |   -2.18 3040 |   +0.73  843 |  -10.88 2290 |  NIU
2379  Tamia King                =  -1.45       83  |   -0.21 1720 |   -1.24 2705 |   +2.88 1230 |  Houston
2380  Liana Salamone            =  -1.45      287  |   -1.01 2448 |   -0.45 2048 |  -10.72 2280 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jolie Mantz               =  -1.46      174  |   -1.38 2696 |   -0.08 1662 |  -12.40 2388 |  South Alabama
2382  Anna Lassan               =  -1.46      127  |   -0.63 2145 |   -0.83 2395 |  -10.14 2249 |  Detroit Mercy
2383  Emily Monson              =  -1.46      194  |   -0.52 2036 |   -0.94 2493 |  -10.56 2276 |  Jacksonville St.
2384  Emma Kirby                =  -1.46      226  |   -1.09 2506 |   -0.38 1990 |  -10.94 2291 |  Sacred Heart
2385  Norah Moo                 =  -1.47      228  |   -0.70 2216 |   -0.77 2357 |   -8.92 2161 |  UNLV
2386  Carley Hamilton           =  -1.47      132  |   -0.13 1637 |   -1.34 2758 |  -21.52 2802 |  McNeese
2387  Kaila Francis             =  -1.47      127  |   -1.67 2859 |   +0.20 1343 |  -12.06 2367 |  Colgate
2388  Feryal Defne Atli         =  -1.48      203  |   +0.33 1228 |   -1.80 2956 |   -8.80 2152 |  App State
2389  Addison Klosterbuer       =  -1.48      160  |   -0.81 2308 |   -0.66 2262 |  -15.21 2541 |  North Dakota
2390  Kennedi Alexander         =  -1.48      205  |   -0.22 1731 |   -1.27 2723 |  -12.79 2409 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Kamrah Banks              =  -1.48      118  |   -1.51 2778 |   +0.02 1551 |  -21.34 2799 |  Penn St.
2392  Tyra Robinson             =  -1.48      151  |   -1.28 2639 |   -0.20 1798 |  -11.49 2332 |  SIUE
2393  Tali Fa'i                 =  -1.49      132  |   -1.38 2701 |   -0.11 1685 |   -2.79 1700 |  Sacramento St.
2394  Tasha Chudy               =  -1.49      163  |   +0.26 1286 |   -1.75 2940 |  -14.06 2468 |  Lafayette
2395  Kendall Lacoste           =  -1.49      117  |   -0.92 2386 |   -0.56 2168 |  -17.88 2657 |  West Florida
2396  Emmanuelle Kaldjob        =  -1.49      147  |   -0.87 2342 |   -0.62 2221 |  -24.47 2905 |  Chicago St.
2397  Sophia Rampulla           =  -1.49      113  |   -0.38 1896 |   -1.11 2624 |  -14.32 2481 |  Milwaukee
2398  Zia-Daye Anderson         =  -1.49      279  |   +0.13 1405 |   -1.62 2893 |   -3.28 1729 |  Boise St.
2399  Alli Harness              =  -1.49      104  |   -1.16 2551 |   -0.33 1939 |  -11.16 2306 |  Western Mich.
2400  Shariah Baynes            =  -1.49      199  |   -0.93 2398 |   -0.56 2158 |   +0.68 1426 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Evelyn Freeman            =  -1.50      176  |   -0.42 1941 |   -1.08 2602 |  -10.76 2283 |  Tennessee Tech
2402  Meg Lucas                 =  -1.50      346  |   -0.54 2050 |   -0.97 2518 |   -9.26 2191 |  Buffalo
2403  Jazlyn Powell             =  -1.50       88  |   -0.63 2138 |   -0.87 2433 |  -21.42 2800 |  Lindenwood
2404  Evangelia Paulk           =  -1.51      104  |   -0.21 1724 |   -1.29 2740 |   -0.01 1483 |  Iowa St.
2405  Yolanda Floyd             =  -1.51      204  |   -0.57 2090 |   -0.94 2487 |  -16.55 2605 |  Presbyterian
2406  Breayah Jefferson         =  -1.51      118  |   -0.47 1981 |   -1.05 2572 |  -24.02 2887 |  Morehead St.
2407  Anyra Wilson              =  -1.51      286  |   -1.08 2498 |   -0.43 2036 |   -4.83 1855 |  Nicholls
2408  Makayla Minshall          =  -1.51      162  |   -0.56 2083 |   -0.95 2498 |  -18.21 2672 |  Queens (NC)
2409  Morane Dossou             =  -1.52      175  |   -0.15 1666 |   -1.36 2773 |   -6.59 1984 |  UT Arlington
2410  Mariah Knight             =  -1.52      129  |   -0.92 2384 |   -0.60 2199 |  -26.59 2964 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Hailey Smith              =  -1.52      187  |   -0.97 2429 |   -0.55 2150 |   -9.43 2199 |  IU Indy
2412  Summer Faleafa            =  -1.52      226  |   -1.51 2783 |   -0.01 1588 |  -10.08 2246 |  ULM
2413  Autumn Simon              =  -1.52      132  |   -1.69 2865 |   +0.17 1390 |  -24.28 2898 |  Delaware St.
2414  Kiera Neal                =  -1.52      122  |   -1.34 2676 |   -0.18 1770 |   -4.48 1823 |  Bethune-Cookman
2415  Nevaeh Williams           =  -1.52      190  |   -1.54 2796 |   +0.01 1560 |  -20.92 2783 |  Central Mich.
2416  Amany Lopez               =  -1.53      130  |   -1.55 2805 |   +0.03 1548 |  -17.51 2640 |  UNC Asheville
2417  Katie Duncan              =  -1.53      184  |   -0.65 2159 |   -0.87 2434 |  -11.12 2304 |  New Mexico
2418  Keandra Koorits           =  -1.53      166  |   -0.46 1970 |   -1.07 2593 |   -5.39 1895 |  Pepperdine
2419  Jovana Spasovski          =  -1.53      118  |   -1.53 2793 |   -0.00 1579 |  -19.58 2736 |  Tarleton St.
2420  Monica Williams           =  -1.53      160  |   -2.40 3077 |   +0.87  730 |   -8.97 2167 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Ashari Cassell            =  -1.53      148  |   -0.46 1966 |   -1.08 2601 |  -11.03 2299 |  Cal St. Fullerton
2422  Braylee Winfrey           =  -1.53      232  |   -0.53 2046 |   -1.00 2546 |  -11.73 2344 |  SFA
2423  Avery Knapp               =  -1.54      101  |   -0.95 2408 |   -0.59 2188 |  -26.19 2957 |  Cal Poly
2424  Graecyn Parahi            =  -1.54      205  |   -1.20 2576 |   -0.34 1951 |  -14.91 2521 |  UC Riverside
2425  Chelsea Dike              =  -1.54       83  |   -0.96 2424 |   -0.58 2176 |  -18.37 2677 |  East Carolina
2426  Audrey Chen               =  -1.54      196  |   -0.61 2130 |   -0.93 2476 |   -9.98 2240 |  Cornell
2427  Kristina Rakotobe         =  -1.55      201  |   -0.94 2402 |   -0.60 2204 |   -7.37 2048 |  UNC Greensboro
2428  Brenae Jones-Grant        =  -1.55      175  |   -1.55 2798 |   -0.00 1576 |  -14.45 2494 |  Queens (NC)
2429  Ysabella Von Seipler      =  -1.55      121  |   -0.47 1983 |   -1.08 2603 |  -27.76 2991 |  Cal Poly
2430  Ella Averill              =  -1.55      161  |   -1.58 2821 |   +0.03 1538 |   -6.80 2001 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Carlotta Cocuzza          =  -1.55      163  |   -0.60 2119 |   -0.95 2496 |   -9.77 2228 |  CSUN
2432  Allison Clarke            =  -1.55      253  |   +0.61 1015 |   -2.16 3036 |   -1.12 1580 |  LMU (CA)
2433  Genesis Harris            =  -1.55      173  |   -1.65 2849 |   +0.10 1471 |  -16.15 2576 |  Tennessee St.
2434  Peyton Bradley            =  -1.56      186  |   -0.49 2012 |   -1.06 2591 |   -8.02 2093 |  UAB
2435  Amarah Streiff            =  -1.56      205  |   -0.61 2121 |   -0.95 2497 |   -9.62 2213 |  Colgate
2436  Haya Abdel Aal            =  -1.56      120  |   -1.33 2667 |   -0.23 1837 |  -28.08 2997 |  Bellarmine
2437  Mya Cotto                 =  -1.56      280  |   -1.64 2845 |   +0.07 1494 |  -13.00 2422 |  Little Rock
2438  Elise Hill                =  -1.56      182  |   -2.06 3003 |   +0.50 1058 |   -3.57 1755 |  SMU
2439  Stella Sgro               =  -1.56      104  |   -1.33 2668 |   -0.23 1839 |  -28.46 3002 |  Wagner
2440  Jesstynie Scott           =  -1.57      215  |   -1.15 2546 |   -0.41 2024 |   -9.13 2183 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Klea Kaci                 =  -1.57      102  |   -1.32 2660 |   -0.25 1846 |  -13.09 2427 |  Wichita St.
2442  Desi Taylor               =  -1.57      205  |   -1.02 2458 |   -0.55 2153 |  -20.41 2767 |  UMES
2443  Hailee Brennen            =  -1.57       94  |   -0.93 2399 |   -0.64 2235 |  -11.21 2313 |  IU Indy
2444  Valerie Norwood           =  -1.58      114  |   -1.28 2633 |   -0.30 1904 |  -13.41 2444 |  New Mexico
2445  Maleyni Tolliver          =  -1.58      162  |   -0.58 2096 |   -1.00 2540 |  -17.56 2646 |  San Jose St.
2446  Kayla Stidham             =  -1.58      119  |   -0.89 2361 |   -0.69 2288 |   -5.64 1917 |  Bowling Green
2447  Stephanie Utomi           =  -1.58      276  |   -1.38 2698 |   -0.20 1797 |   -4.55 1833 |  Detroit Mercy
2448  Inés Monteagudo           =  -1.58      104  |   -0.08 1594 |   -1.50 2839 |  -15.42 2549 |  Boston U.
2449  LAKIARA ALEXANDER         =  -1.58      254  |   -0.87 2347 |   -0.71 2306 |  -13.37 2441 |  Tennessee St.
2450  Paris Bass                =  -1.59      112  |   -1.77 2897 |   +0.18 1369 |  -20.74 2774 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Presly Samz               =  -1.59      138  |   -1.28 2636 |   -0.31 1916 |  -18.83 2701 |  Lipscomb
2452  Na-kyah Williams          =  -1.59      188  |   -1.94 2969 |   +0.35 1193 |  -13.09 2426 |  Central Conn. St.
2453  Jenna Van Schaik          =  -1.59       82  |   -0.80 2303 |   -0.79 2374 |   -1.90 1635 |  Illinois St.
2454  Laynee Torres-Kahapea     =  -1.59      298  |   -0.87 2343 |   -0.72 2310 |  -15.77 2562 |  Portland St.
2455  Talia Kemp                =  -1.59      262  |   -0.82 2314 |   -0.77 2366 |  -13.73 2457 |  Little Rock
2456  Kailey Starks             =  -1.59      200  |   -0.43 1945 |   -1.17 2658 |   -7.73 2069 |  Western Mich.
2457  Carley Voce               =  -1.60       95  |   -1.39 2708 |   -0.21 1802 |  -17.82 2656 |  Lafayette
2458  NiYonna Asbelle           =  -1.60      283  |   -1.04 2479 |   -0.55 2155 |  -15.61 2556 |  UNC Asheville
2459  Ashley Buragas            =  -1.60      224  |   -0.64 2149 |   -0.96 2515 |  -15.21 2540 |  Le Moyne
2460  Lilly Amor                =  -1.60      235  |   +0.75  903 |   -2.35 3074 |   -2.72 1694 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Savannah Stoker           =  -1.60      222  |   +0.64  998 |   -2.24 3053 |  -14.91 2522 |  Utah Tech
2462  Molly Joyce               =  -1.60      296  |   -1.21 2586 |   -0.39 2004 |   +0.51 1440 |  South Dakota
2463  Macy Wike                 =  -1.60      102  |   -0.01 1535 |   -1.60 2883 |   -8.41 2126 |  USC Upstate
2464  MG Talle                  =  -1.60      243  |   -1.53 2789 |   -0.08 1652 |   -4.48 1824 |  Dayton
2465  Dakota Alston             =  -1.60       96  |   -1.12 2525 |   -0.48 2092 |  -29.50 3023 |  Morgan St.
2466  Anise Geiger              =  -1.60      133  |   +0.68  969 |   -2.28 3059 |  -30.44 3033 |  Delaware St.
2467  Lexi Primus               =  -1.60      225  |   -0.35 1862 |   -1.26 2715 |  -16.05 2570 |  Lipscomb
2468  Shaneka Campbell          =  -1.61       91  |   -0.10 1618 |   -1.50 2837 |   -5.65 1920 |  Richmond
2469  Kayla Solomon             =  -1.61      262  |   -0.93 2391 |   -0.68 2275 |   -1.25 1588 |  UMass Lowell
2470  Ana Zesati                =  -1.61      178  |   -0.61 2122 |   -1.00 2543 |  -10.18 2253 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Mani Piljevic             =  -1.61      223  |   -0.88 2357 |   -0.73 2318 |   -9.00 2171 |  Fla. Atlantic
2472  Evelini Smith             =  -1.62      145  |   +0.43 1147 |   -2.05 3013 |   -6.34 1970 |  Oregon St.
2473  Alanah Pooler             =  -1.62      161  |   -0.95 2413 |   -0.67 2264 |  -17.64 2648 |  Alabama St.
2474  Constanza Aravena         =  -1.63      162  |   -1.10 2511 |   -0.54 2141 |  -13.69 2456 |  Valparaiso
2475  Shiloh Kalenga            =  -1.63      213  |   -0.25 1778 |   -1.38 2780 |  -14.42 2490 |  Kansas City
2476  Madison Bob               =  -1.64      212  |   -0.25 1775 |   -1.39 2783 |   -3.68 1769 |  George Mason
2477  Caroline Thiel            =  -1.64       83  |   -0.71 2224 |   -0.93 2478 |  -15.03 2529 |  Charlotte
2478  Laniah Davis              =  -1.64      134  |   -1.28 2637 |   -0.36 1973 |  -11.43 2324 |  NIU
2479  Kimora Berry              =  -1.65      122  |   -0.63 2135 |   -1.02 2559 |  -20.89 2781 |  Niagara
2480  Grecia Ferrer Leal        =  -1.65      266  |   -2.28 3067 |   +0.64  926 |   -5.59 1914 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Maddie Kiper              =  -1.65       89  |   -1.49 2770 |   -0.16 1746 |  -23.26 2862 |  Kent St.
2482  Jolie Bonderer            =  -1.65      198  |   -1.85 2938 |   +0.20 1348 |  -21.08 2787 |  Southeast Mo. St.
2483  Ava Miller                =  -1.65      104  |   -2.15 3030 |   +0.50 1055 |   -7.20 2033 |  South Dakota
2484  Sydnie Rodriguez          =  -1.65      231  |   -0.79 2289 |   -0.86 2426 |  -13.03 2423 |  San Jose St.
2485  N'Kiyah Burge             =  -1.66      108  |   -0.97 2428 |   -0.69 2287 |  -18.05 2665 |  UIW
2486  Cassidy Gladney           =  -1.66      189  |   -0.47 1989 |   -1.19 2671 |  -15.07 2531 |  Jackson St.
2487  Sini Luukkonen            =  -1.66      238  |   -0.25 1777 |   -1.41 2802 |  -15.60 2555 |  Kent St.
2488  Taylor Johnson            =  -1.67      134  |   -1.02 2459 |   -0.64 2245 |  -23.79 2876 |  Central Mich.
2489  Eva Love                  =  -1.67      152  |   -1.18 2565 |   -0.48 2086 |   -4.39 1819 |  Air Force
2490  Kaylani Polk              =  -1.67      195  |   -0.71 2218 |   -0.96 2514 |  -16.00 2568 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Devyn Quigley             =  -1.67      333  |   +0.10 1428 |   -1.77 2950 |  -16.83 2614 |  Penn St.
2492  Ryan Oldaker              =  -1.69      199  |   -1.55 2801 |   -0.14 1729 |   -9.71 2221 |  Marist
2493  Lily Espelet              =  -1.69      248  |   -0.58 2099 |   -1.10 2615 |  -13.43 2445 |  UT Martin
2494  Cristina Jones            =  -1.69      322  |   -0.25 1768 |   -1.44 2813 |   -3.51 1753 |  Seattle U
2495  Jessica Borders           =  -1.69       98  |   -0.84 2328 |   -0.85 2415 |  -22.37 2834 |  UTRGV
2496  Nandinkhusel Nyamjav      =  -1.69      280  |   +0.06 1466 |   -1.76 2945 |  -15.15 2535 |  Tennessee St.
2497  Amber Furch               =  -1.70      124  |   -0.68 2191 |   -1.02 2561 |  -24.11 2890 |  Long Beach St.
2498  Skylar White              =  -1.70       81  |   -1.21 2587 |   -0.49 2097 |  -31.74 3049 |  Alabama A&M
2499  Lexi Castator             =  -1.71      181  |   -0.66 2165 |   -1.05 2577 |   -5.83 1936 |  USC Upstate
2500  Olivia Grgicevich Lassey  =  -1.71      257  |   -1.19 2570 |   -0.52 2121 |   -8.71 2143 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Mariah Reed-Jones         =  -1.71      159  |   -1.30 2651 |   -0.42 2025 |  -20.89 2780 |  Mississippi Val.
2502  Dylan Swindle             =  -1.71      239  |   +0.26 1287 |   -1.97 2997 |   -8.04 2096 |  Cal St. Fullerton
2503  Denika Lightbourne        =  -1.72      233  |   -0.60 2113 |   -1.12 2636 |   -9.17 2186 |  FGCU
2504  Jana Nogues               =  -1.72      308  |   -1.38 2703 |   -0.34 1949 |  -11.75 2347 |  Valparaiso
2505  Leila Nunez               =  -1.72      342  |   -1.16 2554 |   -0.56 2161 |  -11.91 2357 |  LIU
2506  Karson Martin             =  -1.72      349  |   -0.36 1882 |   -1.36 2769 |   -7.47 2055 |  Tennessee Tech
2507  Chazlyn Dettor            =  -1.73      158  |   -1.04 2478 |   -0.69 2283 |  -16.55 2604 |  UTRGV
2508  Jayci Allen               =  -1.73      270  |   -0.32 1833 |   -1.41 2801 |   -3.33 1732 |  Indiana St.
2509  Kate McGinnis             =  -1.73      155  |   +0.16 1370 |   -1.89 2980 |  -14.15 2470 |  Belmont
2510  Senoj Jones               =  -1.73      279  |   -1.77 2898 |   +0.04 1530 |  -12.53 2397 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Mahaila Harrison          =  -1.73      266  |   -0.05 1571 |   -1.69 2919 |  -12.88 2415 |  Nevada
2512  Makylah Moore             =  -1.74      289  |   -0.39 1917 |   -1.35 2764 |  -18.86 2703 |  UMES
2513  Tuana Coskun              =  -1.75      248  |   -1.17 2556 |   -0.58 2179 |   -8.18 2103 |  East Carolina
2514  Yasmine Djibril           =  -1.75      224  |   -1.88 2948 |   +0.13 1423 |   -9.04 2173 |  Canisius
2515  Diana Szakolczi           =  -1.75      210  |   -0.83 2324 |   -0.92 2470 |  -24.33 2900 |  Southeastern La.
2516  Paulina Reichenauer       =  -1.75       95  |   -1.11 2519 |   -0.64 2242 |  -19.22 2714 |  Queens (NC)
2517  Kendall Sneed             =  -1.75      216  |   -0.99 2438 |   -0.77 2359 |   -9.86 2234 |  East Carolina
2518  Emmanuelle Broude         =  -1.76      141  |   -1.41 2718 |   -0.35 1960 |  -14.70 2508 |  Wofford
2519  Fleur Gamal               =  -1.76      166  |   -1.43 2729 |   -0.34 1945 |  -11.95 2359 |  Colgate
2520  Brooke Murrell            =  -1.77      233  |   -1.04 2471 |   -0.73 2320 |  -17.41 2634 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Kenaya Klintman           =  -1.77      255  |   -0.76 2255 |   -1.01 2550 |  -17.74 2651 |  Georgia St.
2522  Zoe Richardson            =  -1.77      100  |   -1.73 2880 |   -0.04 1619 |  -13.97 2464 |  USC Upstate
2523  Ava Lamonica              =  -1.77      378  |   -1.45 2742 |   -0.33 1934 |   -9.73 2224 |  Buffalo
2524  MADDIE.PENNEY             =  -1.77      231  |   -0.67 2187 |   -1.10 2619 |  -14.40 2487 |  UT Martin
2525  Rachel Griffin            =  -1.78      111  |   -1.45 2748 |   -0.33 1937 |  -23.62 2869 |  Alabama St.
2526  Mathis Dritz              =  -1.78       89  |   -0.93 2397 |   -0.85 2418 |  -12.53 2396 |  Columbia
2527  Maya Summerville          =  -1.78      120  |   -1.75 2890 |   -0.04 1617 |  -10.13 2248 |  Northeastern
2528  Mason Borcherding         =  -1.79      127  |   -1.00 2445 |   -0.79 2372 |   -8.73 2145 |  Boise St.
2529  Rylie Beers               =  -1.79      116  |   -1.61 2831 |   -0.18 1769 |  -19.32 2720 |  Belmont
2530  Trista Whitney            =  -1.79       96  |   -0.29 1808 |   -1.50 2836 |  -23.30 2863 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Missy Nuku                =  -1.79      196  |   -2.23 3050 |   +0.44 1120 |  -13.65 2454 |  Sacred Heart
2532  Jayden Terry              =  -1.79      252  |   +0.51 1094 |   -2.30 3067 |  -16.03 2569 |  Wright St.
2533  Kennedy Horton            =  -1.79      137  |   -0.53 2043 |   -1.27 2722 |  -20.11 2757 |  UT Martin
2534  Katie Criswell            =  -1.79      218  |   -1.05 2482 |   -0.74 2335 |  -12.99 2421 |  Belmont
2535  Rebecca Moors             =  -1.80      231  |   -0.36 1870 |   -1.44 2815 |  -11.24 2316 |  Hawaii
2536  Elise Jaeger              =  -1.80      241  |   -0.67 2189 |   -1.12 2635 |  -18.92 2706 |  UNI
2537  Katie Ledden              =  -1.80       81  |   -1.65 2848 |   -0.15 1741 |  -20.00 2753 |  Sacred Heart
2538  Lana Korićanac            =  -1.81      113  |   -1.15 2543 |   -0.66 2260 |  -17.80 2654 |  Eastern Ill.
2539  Taler Thornton            =  -1.81      201  |   -1.15 2547 |   -0.66 2257 |  -15.01 2528 |  Jackson St.
2540  Monet Witherspoon         =  -1.81       87  |   -1.08 2500 |   -0.73 2314 |  -14.68 2507 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Arissa Jenkins            =  -1.81       88  |   -0.71 2221 |   -1.11 2621 |  -19.84 2747 |  Kennesaw St.
2542  Cece Bonner               =  -1.82      228  |   -0.46 1974 |   -1.35 2766 |  -12.13 2374 |  Oakland
2543  Liv Blomkvist             =  -1.82      180  |   -0.92 2383 |   -0.90 2456 |  -16.23 2585 |  Wyoming
2544  Layke Fields              =  -1.82      139  |   -2.24 3052 |   +0.42 1137 |   -9.44 2200 |  Mercyhurst
2545  Angie Smith               =  -1.82      205  |   -1.45 2743 |   -0.38 1988 |  -13.89 2461 |  Oakland
2546  Anistan Leu               =  -1.82      158  |   -1.23 2601 |   -0.59 2189 |  -12.32 2383 |  Omaha
2547  Liem Bastekar             =  -1.83       88  |   -1.21 2585 |   -0.62 2219 |  -29.76 3026 |  Niagara
2548  Imani Warren              =  -1.83      224  |   -1.72 2877 |   -0.11 1690 |   -2.08 1654 |  UTEP
2549  Braelynn Barnett          =  -1.83      109  |   -1.28 2631 |   -0.56 2160 |   -8.33 2115 |  San Diego
2550  Zoe Mesuch                =  -1.84      358  |   +0.15 1379 |   -1.99 2998 |   -7.26 2037 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Nykira Arrington          =  -1.84      115  |   -1.44 2737 |   -0.40 2017 |  -18.77 2695 |  Queens (NC)
2552  Pearson McVay             =  -1.84      114  |   -1.74 2888 |   -0.10 1681 |  -22.23 2828 |  Little Rock
2553  Dru Carlton               =  -1.85      265  |   +1.01  736 |   -2.86 3120 |  -23.08 2855 |  Morgan St.
2554  Saniah Tyler              =  -1.85      225  |   -1.73 2879 |   -0.12 1699 |  -14.43 2492 |  Lindenwood
2555  Danijela Kujovic          =  -1.85      158  |   -0.43 1952 |   -1.42 2806 |  -22.33 2832 |  Long Beach St.
2556  Mya Crawford              =  -1.85      236  |   -0.96 2419 |   -0.89 2450 |  -12.99 2420 |  Drake
2557  Kateri Poole              =  -1.85      151  |   -1.32 2657 |   -0.54 2140 |   +2.97 1225 |  Arkansas
2558  Marckalia Celestine       =  -1.85      145  |   -1.72 2874 |   -0.14 1728 |   -7.98 2090 |  North Ala.
2559  Petra Bozan               =  -1.86      301  |   -0.03 1557 |   -1.82 2960 |  -16.47 2597 |  Penn St.
2560  Page Greenburg            =  -1.86      148  |   -0.64 2151 |   -1.21 2688 |   -7.16 2028 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Jade Brown                =  -1.86      184  |   -2.18 3042 |   +0.33 1219 |  -10.98 2294 |  Omaha
2562  Charlotte Adams-Lopez     =  -1.86      323  |   -0.34 1856 |   -1.52 2850 |   -6.35 1971 |  Brown
2563  Ugne Sirtautaite          =  -1.86      214  |   -1.22 2589 |   -0.65 2249 |   -8.00 2091 |  Fordham
2564  Madeline Gibbs            =  -1.87      130  |   +0.34 1219 |   -2.21 3049 |   -8.33 2116 |  Eastern Wash.
2565  Emily VanTimmeren         =  -1.87      136  |   -1.04 2475 |   -0.83 2401 |  -12.00 2363 |  Western Mich.
2566  Hayley Johnson            =  -1.87       86  |   -1.45 2745 |   -0.42 2027 |  -21.53 2803 |  Wyoming
2567  Kaylin Jackson            =  -1.87      168  |   -1.75 2893 |   -0.12 1697 |   -4.12 1801 |  SMU
2568  Olivia Young              =  -1.87      376  |   -1.58 2822 |   -0.29 1893 |   -5.69 1923 |  Brown
2569  Alondra Lizama            =  -1.87       90  |   -0.29 1810 |   -1.58 2877 |  -29.30 3020 |  Northern Ariz.
2570  Hailey Jackson            =  -1.87      229  |   -0.67 2185 |   -1.20 2681 |   -6.41 1976 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Carla Baguda              =  -1.88      113  |   -1.83 2927 |   -0.05 1630 |  -22.44 2838 |  Samford
2572  Rosalie Mercille          =  -1.88      288  |   -0.13 1636 |   -1.75 2943 |  -12.08 2369 |  Loyola Chicago
2573  Brooklin Dailey           =  -1.88      231  |   -1.40 2713 |   -0.49 2094 |  -10.41 2262 |  Drake
2574  Avani Tella               =  -1.89      138  |   -2.49 3088 |   +0.61  951 |   -6.23 1965 |  Mercer
2575  Madison Davis             =  -1.89      241  |   -0.36 1875 |   -1.53 2856 |   -9.50 2206 |  Western Ill.
2576  Alexis Davis              =  -1.89      149  |   -2.14 3022 |   +0.25 1288 |  -17.54 2644 |  Norfolk St.
2577  Hannah Smith              =  -1.89      224  |   -0.43 1954 |   -1.46 2826 |  -14.03 2467 |  Troy
2578  Hana Predojevic           =  -1.90      250  |   +0.39 1183 |   -2.28 3060 |  -15.70 2561 |  Campbell
2579  Kamryn Grant              =  -1.90      205  |   -1.35 2679 |   -0.55 2151 |  -16.84 2616 |  Florida A&M
2580  Maya Zilbershlag          =  -1.90      139  |   -1.30 2652 |   -0.59 2193 |   -4.16 1805 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Taliah Martin             =  -1.90       87  |   -1.55 2799 |   -0.35 1964 |  -23.72 2872 |  Troy
2582  Kayla Lee                 =  -1.90      105  |   -0.85 2333 |   -1.05 2574 |  -11.10 2302 |  Bethune-Cookman
2583  Karly Fischer             =  -1.90      196  |   -1.58 2819 |   -0.32 1930 |  -11.17 2308 |  Marist
2584  Londyn Walker             =  -1.90      186  |   -1.29 2643 |   -0.62 2218 |  -18.91 2705 |  Alabama St.
2585  Anna Becker               =  -1.90      252  |   -1.29 2645 |   -0.62 2217 |  -10.44 2264 |  Drake
2586  Ashanti Dias              =  -1.90      173  |   -0.95 2415 |   -0.95 2501 |  -22.54 2842 |  Long Beach St.
2587  Aaliyah Gayles            =  -1.90      278  |   -0.22 1735 |   -1.69 2918 |  -19.26 2717 |  Utah St.
2588  Ophir Weintraub           =  -1.91      145  |   -1.83 2932 |   -0.08 1653 |  -25.05 2928 |  FDU
2589  Kennedy Moore             =  -1.91       96  |   -0.94 2400 |   -0.97 2521 |  -22.28 2831 |  Montana
2590  Shaila Forman             =  -1.91      220  |   -0.78 2276 |   -1.13 2643 |  -16.09 2573 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ciona Wells               =  -1.91      179  |   -1.92 2960 |   +0.01 1563 |  -16.08 2572 |  North Dakota
2592  Kailani Merrell           =  -1.91      120  |   -1.74 2889 |   -0.17 1756 |   -8.92 2162 |  George Mason
2593  Isis Johnson-Musah        =  -1.91      175  |   -1.08 2502 |   -0.83 2398 |   -9.89 2237 |  Charlotte
2594  Natiah Nelson             =  -1.92      218  |   -1.43 2734 |   -0.48 2087 |   -8.31 2113 |  Toledo
2595  Hannah Richardson         =  -1.92      110  |   -0.42 1936 |   -1.50 2841 |  -23.84 2881 |  Lipscomb
2596  Eszter Turi               =  -1.92      127  |   -0.90 2368 |   -1.02 2562 |  -28.95 3012 |  Saint Peter's
2597  Abby Eller                =  -1.92      101  |   -1.50 2774 |   -0.43 2034 |  -17.22 2628 |  Wofford
2598  Megan Campbell            =  -1.92      115  |   +0.11 1419 |   -2.03 3003 |  -16.39 2593 |  Wright St.
2599  Amaya Harris              =  -1.93      227  |   -0.99 2435 |   -0.94 2489 |  -24.37 2902 |  N.C. Central
2600  Arlisha Boston            =  -1.93       99  |   -1.19 2572 |   -0.74 2330 |  -18.33 2676 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Jessica Woods             =  -1.93      297  |   -0.69 2203 |   -1.24 2702 |  -14.01 2466 |  Campbell
2602  Niylia Wilkins            =  -1.93       96  |   -1.05 2481 |   -0.88 2441 |  -25.11 2931 |  Norfolk St.
2603  Dylande Innocent          =  -1.93      106  |   -0.13 1640 |   -1.80 2955 |  -23.81 2879 |  Presbyterian
2604  Brenna Rucker             =  -1.94      260  |   -1.73 2884 |   -0.21 1803 |  -14.33 2483 |  Lindenwood
2605  Kelsey Langston           =  -1.94      230  |   -2.19 3043 |   +0.25 1285 |  -11.70 2342 |  Cornell
2606  Shayla Cordis             =  -1.94      124  |   -1.11 2520 |   -0.83 2400 |  -24.98 2923 |  Northern Ariz.
2607  Mariah Jones              =  -1.94       96  |   -1.40 2716 |   -0.54 2146 |  -25.95 2951 |  Delaware St.
2608  Makayla Roberson          =  -1.95      238  |   -1.27 2623 |   -0.68 2274 |  -14.35 2484 |  Samford
2609  Lexi Salazar              =  -1.95      221  |   -0.36 1878 |   -1.59 2881 |  -11.46 2329 |  American
2610  Zoe Guice                 =  -1.95      240  |   -0.66 2176 |   -1.29 2735 |  -18.45 2680 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Maya Anderson             =  -1.96      236  |   -1.27 2629 |   -0.68 2278 |   -8.57 2136 |  Detroit Mercy
2612  Kayla Hopson              =  -1.96      234  |   -0.91 2379 |   -1.05 2575 |  -11.79 2349 |  Quinnipiac
2613  Keiryn McGuff             =  -1.96       87  |   -0.97 2430 |   -0.99 2530 |   -7.63 2065 |  San Francisco
2614  Chloe Donnell             =  -1.96      200  |   -0.48 1992 |   -1.49 2833 |  -23.97 2885 |  Northwestern St.
2615  London Gamble             =  -1.97      194  |   -1.29 2646 |   -0.67 2266 |  -16.76 2611 |  UC Riverside
2616  Jesslynn Jalomo           =  -1.97      165  |   -0.91 2372 |   -1.06 2585 |  -14.85 2518 |  UTRGV
2617  Raimi McCrary             =  -1.97       84  |   +0.16 1367 |   -2.13 3032 |   -9.48 2204 |  Abilene Christian
2618  Ebba Zalamans             =  -1.97      162  |   -0.76 2264 |   -1.21 2683 |  -18.61 2684 |  West Florida
2619  Samaria Taylor            =  -1.97       94  |   -1.48 2765 |   -0.49 2095 |  -29.27 3018 |  Morehead St.
2620  Dalanna Carter            =  -1.97      289  |   -0.46 1977 |   -1.51 2842 |   -8.64 2138 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Kylie Morris              =  -1.97      162  |   -0.74 2243 |   -1.23 2695 |  -16.53 2600 |  LIU
2622  Kylani Rookstool          =  -1.97      333  |   -0.57 2088 |   -1.40 2792 |  -18.03 2664 |  Utah St.
2623  Olivia Johnson            =  -1.97      133  |   -1.66 2856 |   -0.31 1921 |  -19.75 2744 |  UNC Asheville
2624  Elliott Jessup            =  -1.98      130  |   -1.32 2661 |   -0.65 2252 |  -20.37 2765 |  Alabama St.
2625  Audia Young               =  -1.98       86  |   -0.44 1960 |   -1.53 2857 |  -19.15 2712 |  Charlotte
2626  Atreonia Garner           =  -1.98      110  |   -1.63 2841 |   -0.35 1959 |  -22.15 2824 |  Little Rock
2627  Kailani Lindsey           =  -1.98      174  |   -1.10 2514 |   -0.87 2436 |   -7.19 2032 |  Eastern Ky.
2628  Azjah Reeves              =  -1.98      175  |   -0.87 2350 |   -1.10 2617 |  -19.84 2746 |  Presbyterian
2629  Sara Menendez             =  -1.98      103  |   -0.65 2156 |   -1.33 2754 |  -22.80 2848 |  Gardner-Webb
2630  Paige Lofing              =  -1.98      166  |   -0.59 2103 |   -1.39 2787 |  -13.77 2458 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Sol Depetris              =  -1.98      138  |   -0.17 1678 |   -1.81 2958 |   -9.28 2192 |  Bowling Green
2632  Amaris Timmons            =  -1.99       98  |   -1.25 2613 |   -0.73 2327 |  -14.26 2476 |  Purdue Fort Wayne
2633  Kyra Taylor               =  -1.99       98  |   -1.91 2956 |   -0.08 1654 |  -16.56 2606 |  Winthrop
2634  Jah'Naesia Spiers         =  -1.99       82  |   -1.46 2759 |   -0.52 2129 |  -18.82 2700 |  Mercer
2635  Ndeye Sokhna Konteye      =  -1.99       87  |   -1.36 2686 |   -0.63 2231 |  -16.17 2581 |  Bethune-Cookman
2636  Riley Rismiller           =  -1.99      181  |   -1.29 2649 |   -0.70 2294 |  -20.06 2756 |  Kent St.
2637  Charlese McClendon        =  -1.99      167  |   -1.28 2641 |   -0.71 2304 |  -19.63 2737 |  Alabama St.
2638  Savannah Rowland          =  -2.00      158  |   -1.59 2823 |   -0.41 2023 |  -31.42 3044 |  Bellarmine
2639  Rayne Durant              =  -2.00      248  |   -1.42 2724 |   -0.59 2184 |   -7.10 2023 |  Howard
2640  Yasmeen Brightwell        =  -2.00      119  |   -0.99 2441 |   -1.01 2549 |  -24.06 2888 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Janavia Gage              =  -2.01      118  |   -1.95 2971 |   -0.05 1631 |  -14.18 2471 |  Charlotte
2642  Reneyia Pickering         =  -2.01      223  |   -0.58 2093 |   -1.43 2811 |  -11.20 2312 |  Lafayette
2643  Riley Stoker              =  -2.01       96  |   -0.47 1984 |   -1.55 2863 |  -14.23 2474 |  App State
2644  Ana Oliveira Dias         =  -2.02      166  |   -0.36 1880 |   -1.65 2906 |  -21.69 2809 |  Georgia St.
2645  Yonta Vaughn              =  -2.02      280  |   -0.49 2004 |   -1.53 2854 |  -29.06 3013 |  Morgan St.
2646  Adriana Blazquez          =  -2.02      271  |   -0.80 2298 |   -1.22 2692 |  -10.55 2275 |  SIUE
2647  Ta'Niyah Davis            =  -2.02       98  |   -0.52 2039 |   -1.50 2835 |  -23.80 2877 |  Arkansas St.
2648  Anna Campanelli           =  -2.02      153  |   -1.99 2980 |   -0.03 1614 |  -21.48 2801 |  Kent St.
2649  Lila Posthuma             =  -2.02      205  |   -0.79 2288 |   -1.24 2701 |   -7.43 2052 |  Bradley
2650  Claudia Crespo Sanchez    =  -2.03      161  |   -1.17 2557 |   -0.86 2421 |  -25.47 2939 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Paula Acin                =  -2.03      126  |   -2.04 2997 |   +0.01 1564 |  -12.73 2406 |  FIU
2652  Jaela Smith               =  -2.03      133  |   -0.96 2422 |   -1.07 2597 |  -29.53 3024 |  Alcorn
2653  Laura Di Stefano          =  -2.03      141  |   -2.03 2994 |   -0.01 1586 |   +3.68 1170 |  Tulsa
2654  Sidney Smith              =  -2.04      128  |   -0.25 1779 |   -1.78 2953 |  -16.14 2575 |  Elon
2655  Ashley Childers           =  -2.04      175  |   -0.98 2433 |   -1.06 2582 |  -11.07 2300 |  Cornell
2656  Nyah Hardy                =  -2.04      145  |   -1.78 2903 |   -0.26 1860 |  -21.13 2790 |  Eastern Ill.
2657  Lanae Riley               =  -2.04      269  |   -0.29 1811 |   -1.75 2941 |  -15.95 2566 |  Morehead St.
2658  Amerie Flowers            =  -2.05      170  |   -0.90 2366 |   -1.15 2650 |   -8.71 2142 |  Indiana St.
2659  Alia Cordone              =  -2.05       99  |   -1.95 2970 |   -0.10 1680 |   -9.64 2215 |  New Hampshire
2660  Jawelle Daquin            =  -2.05      155  |   -1.84 2935 |   -0.21 1809 |  -27.38 2977 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Gia Powell                =  -2.05      284  |   -1.31 2656 |   -0.74 2332 |   -7.72 2068 |  Brown
2662  Kylah Silver              =  -2.05      207  |   -1.59 2826 |   -0.46 2064 |   -9.01 2172 |  Providence
2663  Jalei Pillow              =  -2.05      196  |   -0.18 1687 |   -1.88 2976 |  -12.87 2412 |  FGCU
2664  Brooke Paquette           =  -2.06      247  |   -1.12 2528 |   -0.93 2485 |  -18.57 2683 |  Stonehill
2665  Kaitlyn Adams             =  -2.06      239  |   -1.36 2687 |   -0.70 2292 |  -34.87 3080 |  Texas Southern
2666  Nalah Smith               =  -2.06      189  |   -1.78 2902 |   -0.29 1888 |  -12.06 2365 |  Brown
2667  Jarius Powers             =  -2.06      211  |   -1.92 2963 |   -0.14 1727 |  -14.59 2502 |  Lindenwood
2668  Sumer Lee                 =  -2.06      168  |   -0.87 2346 |   -1.19 2676 |  -22.85 2850 |  Cal Poly
2669  Julia Webster             =  -2.06      178  |   -1.28 2632 |   -0.79 2369 |  -20.29 2762 |  Stonehill
2670  Lily Esparza              =  -2.07      101  |   -1.22 2593 |   -0.84 2412 |  -27.87 2993 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kamryn McLaurin           =  -2.07      201  |   -1.71 2873 |   -0.35 1963 |  -19.24 2716 |  UTRGV
2672  Ava Stoller               =  -2.07      348  |   -0.87 2341 |   -1.20 2680 |  -16.49 2599 |  Eastern Ill.
2673  Carla Subirats            =  -2.07      209  |   -1.86 2942 |   -0.22 1812 |   -6.97 2012 |  UMass Lowell
2674  Skyla Mastronardi         =  -2.07      127  |   -1.22 2596 |   -0.85 2417 |  -10.03 2242 |  William & Mary
2675  Aaliyah Broadus           =  -2.08      160  |   -1.18 2564 |   -0.90 2457 |  -11.20 2311 |  Wichita St.
2676  Saoirse Smart             =  -2.08       99  |   -1.41 2717 |   -0.68 2270 |  -25.35 2937 |  Presbyterian
2677  Terren Coffil             =  -2.08      283  |   -0.45 1964 |   -1.63 2901 |  -13.27 2439 |  South Alabama
2678  Kenedie Haruna            =  -2.09      196  |   -1.42 2726 |   -0.66 2261 |  -19.72 2743 |  Niagara
2679  Mydrea Moore              =  -2.09      228  |   -1.79 2906 |   -0.30 1906 |  -19.57 2733 |  CSU Bakersfield
2680  Hannah Wallace            =  -2.10      127  |   -1.45 2746 |   -0.64 2243 |  -16.67 2609 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kyra Webb                 =  -2.10      152  |   -1.83 2929 |   -0.27 1872 |  -12.40 2386 |  Hawaii
2682  Jayden Sonnenberg         =  -2.10       90  |   -1.01 2453 |   -1.09 2609 |  -24.77 2917 |  North Dakota
2683  Kaliya Perry              =  -2.10      266  |   -0.89 2360 |   -1.21 2684 |  -20.94 2784 |  UMES
2684  Jasmine Perry             =  -2.10      187  |   -0.24 1755 |   -1.87 2972 |  -15.21 2542 |  Loyola Chicago
2685  Acacia Hayes              =  -2.10      218  |   -1.41 2722 |   -0.69 2286 |  -22.49 2841 |  Utah St.
2686  Gentry Baldwin            =  -2.10      320  |   -0.51 2027 |   -1.60 2885 |  -20.16 2760 |  Oral Roberts
2687  Ava Sollenne              =  -2.11      103  |   -1.21 2583 |   -0.91 2461 |  -17.50 2639 |  Quinnipiac
2688  Mylee Stiefel             =  -2.12      124  |   -1.31 2655 |   -0.81 2384 |  -18.73 2691 |  Western Ill.
2689  Shun'teria Anumele        =  -2.12      117  |   -1.36 2688 |   -0.76 2356 |  -24.61 2909 |  Alabama A&M
2690  Olivia Smith              =  -2.13      333  |   -0.50 2020 |   -1.63 2900 |  -14.59 2501 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Ashantay Noble            =  -2.13      193  |   -2.19 3045 |   +0.06 1507 |  -17.48 2638 |  Queens (NC)
2692  Aaliyah Grant             =  -2.13      241  |   -1.80 2912 |   -0.33 1938 |  -26.64 2966 |  N.C. Central
2693  Arene Iyekekpolor         =  -2.14      110  |   -1.10 2512 |   -1.04 2570 |  -30.75 3035 |  Alcorn
2694  Draya Wacker              =  -2.14      111  |   -0.28 1795 |   -1.86 2970 |  -11.58 2335 |  Weber St.
2695  London Harris             =  -2.14      146  |   -1.24 2607 |   -0.90 2458 |  -17.96 2660 |  North Dakota
2696  Kristen Johnson           =  -2.14      183  |   -0.89 2364 |   -1.25 2708 |  -18.78 2697 |  Florida A&M
2697  Lauren Gerken             =  -2.14      275  |   -0.73 2239 |   -1.41 2797 |   -3.38 1741 |  Bowling Green
2698  Nevaeh Dickman            =  -2.15      377  |   -0.80 2297 |   -1.35 2762 |  -16.22 2584 |  Eastern Ill.
2699  Gianna Nichols            =  -2.15      254  |   -0.32 1831 |   -1.83 2961 |  -16.37 2592 |  Le Moyne
2700  Olivia Poulivaati         =  -2.15      251  |   -0.54 2058 |   -1.61 2890 |  -14.95 2524 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Ava Black                 =  -2.15      294  |   -1.01 2452 |   -1.14 2648 |  -16.36 2590 |  Penn St.
2702  Mecca Alexander           =  -2.15      109  |   -0.90 2367 |   -1.25 2711 |  -28.08 2998 |  Cal Poly
2703  Karen Nimo                =  -2.15      281  |   -1.22 2591 |   -0.93 2484 |  -19.95 2752 |  Coppin St.
2704  Riley Talbert             =  -2.15      214  |   -0.49 2017 |   -1.66 2909 |  -15.56 2553 |  Kennesaw St.
2705  Gemma Wichmann            =  -2.15      208  |   -1.62 2838 |   -0.53 2135 |  -14.72 2510 |  Loyola Chicago
2706  Madisyn Moore-Nicholson   =  -2.15      158  |   -1.25 2614 |   -0.90 2452 |  -15.11 2534 |  American
2707  Kellyn Hunter             =  -2.17       92  |   -1.32 2658 |   -0.85 2416 |  -35.49 3083 |  Bellarmine
2708  Zala Srot                 =  -2.17      214  |   -0.82 2311 |   -1.35 2767 |   -9.63 2214 |  Fordham
2709  Kyera Thornsbury          =  -2.17      201  |   -0.58 2094 |   -1.59 2882 |  -12.76 2407 |  Jacksonville St.
2710  Teresa Kiewiet            =  -2.17      170  |   -1.63 2844 |   -0.54 2144 |  -15.19 2537 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Madison Watts             =  -2.18      195  |   -1.56 2810 |   -0.62 2220 |  -24.34 2901 |  Northern Ariz.
2712  Ava Thomas                =  -2.18      200  |   -0.55 2063 |   -1.63 2898 |  -13.48 2449 |  Quinnipiac
2713  Corniya Clay              =  -2.18      184  |   -1.19 2568 |   -0.99 2533 |  -11.23 2315 |  Canisius
2714  Kamora Morgan             =  -2.18      222  |   -1.13 2530 |   -1.05 2573 |  -17.76 2652 |  Morehead St.
2715  Jordyn Coleman            =  -2.18      113  |   -1.44 2736 |   -0.74 2340 |  -18.79 2698 |  Delaware
2716  Meja Jägerskog            =  -2.18      101  |   +0.02 1511 |   -2.20 3048 |  -12.80 2410 |  Vermont
2717  Ne'vaeh Buntley           =  -2.19      204  |   -0.48 1995 |   -1.71 2927 |  -15.99 2567 |  Jackson St.
2718  Payton Dunbar             =  -2.19      200  |   -0.47 1980 |   -1.72 2930 |  -11.66 2339 |  Providence
2719  Nisaa Muhammad            =  -2.19      101  |   -1.57 2816 |   -0.63 2225 |  -14.61 2504 |  UT Arlington
2720  Asiah Baxter              =  -2.20      160  |   -1.28 2634 |   -0.92 2468 |  -12.65 2401 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Laura Vera Ramirez        =  -2.20      321  |   -1.55 2800 |   -0.65 2254 |   -9.69 2219 |  New Haven
2722  Alyssa Bowen              =  -2.20      143  |   -0.70 2213 |   -1.50 2840 |  -19.58 2735 |  Utah Tech
2723  Falon Bedke               =  -2.20       82  |   -2.53 3091 |   +0.32 1220 |   -9.10 2181 |  Chattanooga
2724  Lina Fimbo                =  -2.21      222  |   -1.19 2574 |   -1.01 2555 |  -19.40 2725 |  UTRGV
2725  Claire Gregwer            =  -2.21      323  |   -0.71 2220 |   -1.50 2838 |   -5.31 1888 |  Purdue Fort Wayne
2726  McKayla Miller            =  -2.21      252  |   -1.20 2579 |   -1.01 2551 |  -17.67 2649 |  Lipscomb
2727  Frode Flos van der Schans =  -2.22      109  |   -1.91 2958 |   -0.30 1907 |  -18.84 2702 |  FIU
2728  Jayleen Jones             =  -2.22      225  |   -0.33 1841 |   -1.89 2981 |  -20.44 2768 |  Coppin St.
2729  Nyodie Guerard            =  -2.22      262  |   -2.15 3025 |   -0.07 1651 |  -22.39 2836 |  Mount St. Mary's
2730  Emma Dasovich             =  -2.22      193  |   -1.27 2627 |   -0.96 2505 |  -25.03 2925 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Persais Williams          =  -2.22      182  |   -1.46 2754 |   -0.77 2361 |  -20.47 2769 |  Florida A&M
2732  Ane Valle                 =  -2.22      284  |   -1.81 2920 |   -0.41 2022 |  -12.09 2370 |  FDU
2733  Bella Edwards             =  -2.23       89  |   -0.77 2269 |   -1.46 2823 |  -22.75 2846 |  Kansas City
2734  Summer Henderson          =  -2.23       96  |   -1.71 2871 |   -0.52 2124 |  -20.86 2778 |  Winthrop
2735  Chasity Wilson            =  -2.24      191  |   -1.39 2712 |   -0.84 2411 |  -25.15 2934 |  UMES
2736  Claudia Marina Gonzalez   =  -2.24      218  |   -0.93 2393 |   -1.31 2743 |  -20.76 2775 |  Merrimack
2737  Cadence Dykstra           =  -2.24      277  |   -2.16 3032 |   -0.08 1660 |  -14.57 2500 |  Lindenwood
2738  Comari Mitchell           =  -2.24      132  |   -2.48 3087 |   +0.24 1299 |  -12.32 2382 |  Hofstra
2739  Mia Jordan                =  -2.25      167  |   -1.81 2917 |   -0.44 2040 |  -13.15 2432 |  Fla. Atlantic
2740  Mariah Hardy              =  -2.25      154  |   -1.57 2817 |   -0.68 2273 |  -10.83 2287 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Sophie Alexander          =  -2.25       91  |   -1.86 2941 |   -0.40 2009 |  -13.24 2436 |  Bowling Green
2742  Kendall Dykstra           =  -2.26      166  |   -1.07 2490 |   -1.19 2675 |  -19.10 2709 |  Utah Tech
2743  Kayla Sullivan            =  -2.26       96  |   -0.71 2225 |   -1.54 2860 |  -23.72 2873 |  Kennesaw St.
2744  Jakyra Jackson            =  -2.26      208  |   -0.81 2306 |   -1.45 2822 |  -24.15 2892 |  Ark.-Pine Bluff
2745  ALEX.CROUSE               =  -2.27      202  |   -0.79 2287 |   -1.48 2830 |  -14.41 2489 |  SFA
2746  Sumayah McIntosh          =  -2.27      117  |   -2.06 3002 |   -0.21 1805 |  -23.98 2886 |  Alabama A&M
2747  Niveya Henley             =  -2.27      172  |   +0.08 1443 |   -2.35 3072 |  -19.55 2732 |  Saint Mary's (CA)
2748  Sophie Chard Peloquin     =  -2.27       92  |   -0.21 1721 |   -2.06 3014 |  -26.33 2959 |  UT Martin
2749  Alexa Hocevar             =  -2.27      270  |   -0.67 2188 |   -1.60 2886 |   -4.73 1845 |  Cleveland St.
2750  Dianna Blake              =  -2.27      169  |   -1.76 2894 |   -0.51 2118 |  -34.96 3081 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Josefine Enander          =  -2.27      197  |   -0.84 2325 |   -1.44 2812 |  -13.26 2438 |  McNeese
2752  Hillary Offing            =  -2.27      152  |   -0.76 2263 |   -1.51 2847 |  -16.81 2613 |  Valparaiso
2753  Kendal Robinson           =  -2.27      146  |   -1.20 2580 |   -1.07 2598 |  -12.12 2373 |  Wichita St.
2754  Ryan Davis                =  -2.28      164  |   -0.95 2410 |   -1.34 2756 |  -19.35 2723 |  Queens (NC)
2755  Alexa Washington          =  -2.29      213  |   -1.29 2647 |   -1.00 2538 |   -7.97 2089 |  North Florida
2756  Miracle Akpotayobo        =  -2.29       87  |   -1.74 2885 |   -0.56 2157 |  -31.18 3041 |  Alabama A&M
2757  Kyori Lloyd               =  -2.30      113  |   -1.50 2777 |   -0.79 2379 |  -23.23 2861 |  UC Riverside
2758  Kimora Fagan              =  -2.30       92  |   -0.42 1937 |   -1.88 2978 |  -22.23 2829 |  Kansas City
2759  Sophie Buzzard            =  -2.30      237  |   -1.20 2578 |   -1.10 2613 |   -5.22 1881 |  Seattle U
2760  Venla Ulander             =  -2.30      186  |   -1.64 2846 |   -0.66 2263 |  -15.11 2533 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Dezuray McGill            =  -2.30      157  |   -1.67 2858 |   -0.63 2226 |  -12.21 2379 |  North Florida
2762  Jaida Cameron             =  -2.30      181  |   -1.05 2483 |   -1.25 2709 |  -22.64 2844 |  UMES
2763  Avery Simmons             =  -2.31      105  |   -0.76 2257 |   -1.55 2866 |  -14.31 2480 |  Loyola Maryland
2764  Danyelle London           =  -2.31       89  |   -1.29 2642 |   -1.02 2563 |   -9.33 2195 |  UIC
2765  Kyleigh Brown             =  -2.31      326  |   -0.39 1916 |   -1.92 2988 |  -17.15 2624 |  Portland St.
2766  Yazmin Edwards            =  -2.32      141  |   -2.43 3079 |   +0.11 1454 |  -10.47 2265 |  UMass Lowell
2767  Simran Williams           =  -2.32      108  |   -1.75 2892 |   -0.57 2170 |  -37.45 3094 |  Morgan St.
2768  Jayda Maves               =  -2.32      228  |   -1.83 2928 |   -0.50 2106 |  -16.27 2587 |  North Dakota
2769  Celina Vilcinskas         =  -2.33      172  |   -2.47 3084 |   +0.15 1404 |  -26.11 2954 |  Charleston So.
2770  Sille-Liis Mölder         =  -2.33      152  |   -1.56 2811 |   -0.77 2365 |  -17.90 2658 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Hailey Buckman            =  -2.33      325  |   -0.71 2226 |   -1.62 2896 |  -20.83 2777 |  Southeast Mo. St.
2772  Madison Johnson           =  -2.34      197  |   -2.05 3000 |   -0.29 1901 |  -23.93 2883 |  CSU Bakersfield
2773  Kailey Kalet              =  -2.34      172  |   -0.99 2437 |   -1.35 2765 |   -8.75 2146 |  Loyola Maryland
2774  Tyla Heard                =  -2.34      284  |   -1.51 2782 |   -0.83 2405 |  -15.44 2551 |  Akron
2775  Stella Allison            =  -2.35      257  |   -2.16 3033 |   -0.18 1774 |  -21.96 2812 |  Northwestern St.
2776  Taniya Lawson             =  -2.35      187  |   -2.11 3013 |   -0.24 1843 |  -33.95 3069 |  Southern U.
2777  Avril Smith               =  -2.36      241  |   -0.31 1825 |   -2.05 3012 |  -11.62 2337 |  Omaha
2778  Liz Udeze                 =  -2.36      138  |   -0.11 1622 |   -2.25 3054 |  -17.35 2631 |  Hawaii
2779  Ana Conde                 =  -2.36      133  |   -0.74 2245 |   -1.62 2894 |  -25.14 2933 |  Denver
2780  Dresha Moore              =  -2.36      256  |   -1.14 2538 |   -1.22 2691 |  -20.32 2763 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Simone Lewis              =  -2.36      118  |   -1.04 2480 |   -1.32 2746 |  -19.12 2711 |  Holy Cross
2782  Tanavia Turpin            =  -2.36      303  |   -2.00 2981 |   -0.36 1975 |  -11.79 2348 |  New Haven
2783  Dariasia Pitts            =  -2.37      192  |   -2.51 3090 |   +0.15 1410 |  -19.16 2713 |  UNC Asheville
2784  Caroline Eaglin           =  -2.37      175  |   -1.67 2860 |   -0.69 2290 |  -25.57 2942 |  Northern Ky.
2785  Haley Poser               =  -2.37      251  |   -1.24 2611 |   -1.13 2641 |  -12.09 2371 |  Lafayette
2786  Irene Asensio Mañosa      =  -2.37      116  |   -1.45 2752 |   -0.92 2466 |  -17.57 2647 |  Ohio
2787  Eryn McKinzie             =  -2.38      204  |   -1.08 2497 |   -1.29 2739 |  -29.19 3017 |  Southeastern La.
2788  Kate Donovan              =  -2.38      203  |   -1.45 2741 |   -0.93 2480 |   -4.65 1839 |  NJIT
2789  Sana'a Garrett            =  -2.38      183  |   -1.36 2685 |   -1.02 2560 |  -19.92 2751 |  Norfolk St.
2790  Heidi Smith               =  -2.38      317  |   -1.55 2803 |   -0.83 2404 |  -15.39 2548 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Haylie Adamski            =  -2.39      272  |   -1.80 2910 |   -0.59 2191 |  -11.96 2360 |  Lafayette
2792  Ava Smith                 =  -2.40      204  |   -1.00 2447 |   -1.39 2786 |  -17.46 2637 |  Utah Tech
2793  Jaida Helm                =  -2.40      193  |   -1.23 2604 |   -1.16 2655 |  -24.63 2913 |  Delaware St.
2794  Kambili Nelson            =  -2.40      122  |   -1.09 2505 |   -1.31 2744 |  -25.78 2945 |  Mississippi Val.
2795  Lily Deng Lual            =  -2.40      104  |   -1.92 2959 |   -0.48 2080 |  -36.59 3090 |  Niagara
2796  Kyla Hayes                =  -2.40      229  |   -0.36 1871 |   -2.04 3009 |   -5.22 1880 |  St. Bonaventure
2797  Naima Diawara             =  -2.40      255  |   -1.19 2573 |   -1.21 2687 |   -7.34 2045 |  Detroit Mercy
2798  Sydney Pettis             =  -2.40      106  |   -1.61 2832 |   -0.79 2378 |  -43.17 3125 |  Texas Southern
2799  Iriona Gravley            =  -2.41      157  |   -0.94 2407 |   -1.46 2827 |  -24.69 2914 |  FDU
2800  Voldie Basana             =  -2.41      138  |   -1.82 2925 |   -0.58 2183 |  -16.84 2617 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kiyla Fowler              =  -2.41      189  |   -1.07 2493 |   -1.34 2757 |  -22.41 2837 |  Mount St. Mary's
2802  Elle Snyder               =  -2.41      253  |   -2.30 3070 |   -0.11 1689 |  -12.20 2377 |  Quinnipiac
2803  Oliwia Pelka              =  -2.41      237  |   -0.63 2142 |   -1.78 2954 |  -18.73 2692 |  Eastern Mich.
2804  TRINITY.BUTLER            =  -2.42      199  |   -1.63 2843 |   -0.79 2375 |   -8.40 2123 |  South Carolina St.
2805  Kiara Williams            =  -2.42      191  |   -1.60 2830 |   -0.82 2392 |  -15.44 2550 |  La Salle
2806  Peyton Wohlford           =  -2.43      120  |   -1.62 2836 |   -0.81 2385 |  -20.96 2785 |  Wyoming
2807  Aretha Linger             =  -2.43      226  |   -0.95 2414 |   -1.48 2831 |  -20.05 2755 |  Presbyterian
2808  Savannah Davis            =  -2.43      305  |   +0.19 1339 |   -2.62 3100 |  -10.49 2267 |  Tennessee Tech
2809  Delora Pricop             =  -2.43      102  |   -0.71 2222 |   -1.73 2933 |  -35.58 3084 |  Northwestern St.
2810  Kaylee Ward               =  -2.44      156  |   -0.59 2100 |   -1.85 2967 |  -26.49 2960 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Sydney Piekny             =  -2.44      199  |   -0.89 2363 |   -1.55 2864 |  -18.64 2686 |  North Dakota
2812  Madison Butcher           =  -2.44      116  |   -1.48 2767 |   -0.96 2507 |  -29.81 3028 |  Cal Poly
2813  Addison Melton            =  -2.45      282  |   -0.07 1585 |   -2.38 3078 |  -15.66 2558 |  Tennessee St.
2814  Carlota Rey Martinez      =  -2.46      103  |   -1.93 2965 |   -0.53 2132 |  -14.43 2493 |  Bradley
2815  Taylor Swanson            =  -2.47      174  |   -1.78 2905 |   -0.68 2276 |  -19.69 2740 |  UC Riverside
2816  Tre'Miyah Berry           =  -2.48      139  |   -1.75 2891 |   -0.73 2313 |  -21.16 2792 |  UNC Asheville
2817  Olivia Borsutzki          =  -2.48      240  |   -2.13 3020 |   -0.35 1957 |  -22.06 2816 |  Merrimack
2818  Kailee Bransford          =  -2.48      169  |   -1.59 2824 |   -0.89 2451 |  -19.32 2719 |  Akron
2819  Erica Hall                =  -2.48      234  |   -0.46 1967 |   -2.02 3001 |  -11.93 2358 |  Mercyhurst
2820  Kaelyn Flowers            =  -2.48      218  |   -0.55 2070 |   -1.93 2991 |  -14.87 2519 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Raegan Starks             =  -2.49      228  |   -0.91 2375 |   -1.58 2875 |  -16.40 2594 |  Tennessee St.
2822  Ana Milanovic             =  -2.49      122  |   -1.89 2950 |   -0.60 2205 |  -13.59 2452 |  LMU (CA)
2823  Gracie Kelsey             =  -2.49      204  |   -0.07 1586 |   -2.42 3083 |  -12.95 2417 |  New Mexico
2824  Giselle Dogan             =  -2.50      132  |   -1.01 2454 |   -1.48 2832 |  -19.35 2722 |  SIUE
2825  Isys Dunphy               =  -2.50      114  |   -1.44 2739 |   -1.05 2579 |  -22.95 2854 |  Central Conn. St.
2826  Tove Caesar               =  -2.51      229  |   -0.92 2382 |   -1.60 2884 |  -23.94 2884 |  Houston Christian
2827  Ella Meabon               =  -2.52      253  |   -1.78 2904 |   -0.74 2333 |  -11.42 2323 |  Colgate
2828  Adlee Blacklock           =  -2.52      289  |   -0.78 2284 |   -1.74 2936 |  -14.46 2498 |  San Jose St.
2829  Somah Kamara              =  -2.53      340  |   -0.60 2116 |   -1.93 2990 |  -16.54 2602 |  Tennessee St.
2830  Alexis Swillis            =  -2.53      262  |   -1.37 2695 |   -1.16 2656 |  -15.53 2552 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Dalayja Hurt-Floyd        =  -2.53      160  |   -1.94 2967 |   -0.59 2194 |  -38.83 3104 |  Southern U.
2832  Simone Pugh-Greaves       =  -2.53      100  |   -2.31 3072 |   -0.22 1823 |  -24.62 2911 |  New Haven
2833  Anja Bukvic               =  -2.54      136  |   -1.03 2466 |   -1.51 2845 |  -11.19 2310 |  Northeastern
2834  Tyler Jones               =  -2.54      175  |   -1.02 2457 |   -1.52 2851 |  -24.26 2897 |  UT Martin
2835  Tyra Taylor               =  -2.54      222  |   -1.39 2711 |   -1.15 2649 |  -23.34 2864 |  Ark.-Pine Bluff
2836  Natalia Williams          =  -2.55      158  |   -0.29 1809 |   -2.26 3056 |  -12.14 2375 |  Indiana St.
2837  Myla Benton               =  -2.56      125  |   -0.96 2421 |   -1.60 2888 |  -10.53 2270 |  Temple
2838  Jailyn Williams           =  -2.57      230  |   -1.76 2895 |   -0.81 2382 |   -5.81 1932 |  Ga. Southern
2839  Armanda Sindalawa         =  -2.57      205  |   -1.51 2779 |   -1.06 2584 |   -7.57 2062 |  UTEP
2840  Teagan Colvin             =  -2.57      319  |   -1.33 2664 |   -1.24 2703 |  -18.09 2667 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Mireia Mustaros           =  -2.57      263  |   -1.19 2569 |   -1.38 2781 |  -19.50 2731 |  Evansville
2842  Hana Abdel Aal            =  -2.57      149  |   -1.20 2575 |   -1.37 2778 |  -33.84 3068 |  Bellarmine
2843  Tahjae Hawes              =  -2.58      141  |   -0.84 2330 |   -1.74 2934 |  -13.25 2437 |  Bethune-Cookman
2844  Teniesha Clarke           =  -2.58      182  |   -1.04 2470 |   -1.55 2862 |  -19.02 2708 |  Akron
2845  Peyton Olufson            =  -2.61      116  |   -0.68 2196 |   -1.93 2989 |  -10.35 2259 |  Saint Louis
2846  Iva Medugorac             =  -2.61      302  |   -1.62 2834 |   -0.99 2536 |  -21.28 2797 |  Charleston So.
2847  Selenay Tanik             =  -2.62      299  |   -0.56 2075 |   -2.06 3017 |  -21.09 2788 |  Charleston So.
2848  CC Quigley                =  -2.62       99  |   -2.16 3031 |   -0.46 2065 |  -26.01 2953 |  Lipscomb
2849  Chloe Gannon              =  -2.62      163  |   -0.96 2420 |   -1.66 2912 |  -23.71 2870 |  Southern Ind.
2850  Ella Wedin                =  -2.62      163  |   -1.01 2456 |   -1.61 2892 |  -21.97 2813 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Aliyah Collins            =  -2.63      270  |   -0.78 2278 |   -1.85 2968 |  -25.78 2946 |  Southeastern La.
2852  Lakresha Edwards          =  -2.64      331  |   -1.70 2869 |   -0.93 2483 |   -5.26 1885 |  Fordham
2853  Kendal Moxey              =  -2.64      215  |   -0.77 2266 |   -1.87 2974 |  -19.42 2727 |  Le Moyne
2854  Amber Howard              =  -2.64      212  |   -1.07 2494 |   -1.57 2870 |  -21.21 2794 |  Coppin St.
2855  Johari Hall               =  -2.65      127  |   -0.96 2426 |   -1.68 2917 |  -20.61 2773 |  Lafayette
2856  Madison Bush-Lewis        =  -2.65      246  |   -2.55 3094 |   -0.10 1677 |  -11.47 2330 |  Winthrop
2857  Amira Ofunniyin           =  -2.65      154  |   -2.15 3027 |   -0.50 2110 |  -21.33 2798 |  Gardner-Webb
2858  Praise Matthews           =  -2.66      120  |   -2.27 3060 |   -0.39 2001 |  -25.53 2940 |  Le Moyne
2859  Kayla Martin              =  -2.66      205  |   -2.14 3023 |   -0.52 2126 |  -20.35 2764 |  Gardner-Webb
2860  Remy Hearn                =  -2.67      194  |   -1.49 2771 |   -1.17 2664 |  -27.46 2982 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Mya Mayberry              =  -2.67      110  |   -1.22 2592 |   -1.45 2817 |  -19.43 2728 |  North Florida
2862  Maddie Vejsicky           =  -2.67      217  |   -1.44 2735 |   -1.23 2696 |  -16.81 2612 |  Valparaiso
2863  Jayla Koser               =  -2.69      227  |   -1.55 2802 |   -1.14 2645 |  -25.45 2938 |  Mount St. Mary's
2864  Keanna Coburn             =  -2.69      154  |   -1.51 2784 |   -1.17 2661 |  -26.61 2965 |  Mississippi Val.
2865  Hannah Fields             =  -2.70      241  |   -2.02 2991 |   -0.68 2272 |  -25.00 2924 |  Houston Christian
2866  Summer Davis              =  -2.72      289  |   -1.80 2914 |   -0.91 2463 |  -23.81 2880 |  Central Mich.
2867  Victoria Baker            =  -2.72      306  |   -0.87 2349 |   -1.85 2963 |  -18.15 2670 |  Denver
2868  Mireia Jurado             =  -2.73      208  |   -1.02 2463 |   -1.70 2925 |  -14.99 2527 |  Loyola Chicago
2869  Safiyah Sugapong          =  -2.74       96  |   -1.84 2936 |   -0.89 2449 |  -28.80 3011 |  Denver
2870  Anna Hamilton             =  -2.74      221  |   -1.48 2766 |   -1.25 2712 |  -26.57 2962 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Kyla Cantey               =  -2.74       81  |   -1.41 2720 |   -1.32 2751 |  -27.64 2989 |  UNC Greensboro
2872  Ebony Taylor-Smith        =  -2.74      192  |   -0.70 2210 |   -2.04 3008 |  -24.14 2891 |  Long Beach St.
2873  Aloni Oliver              =  -2.74      137  |   -0.55 2064 |   -2.19 3044 |  -27.26 2974 |  CSU Bakersfield
2874  Evelyn Tounkara           =  -2.74      307  |   -1.23 2599 |   -1.51 2848 |  -16.24 2586 |  Saint Mary's (CA)
2875  Candela Garcia-Escribano  =  -2.75      265  |   -2.80 3109 |   +0.06 1510 |  -19.47 2729 |  Stetson
2876  Katarina Veljovic         =  -2.75      216  |   -1.47 2761 |   -1.28 2729 |  -27.40 2978 |  Niagara
2877  Cristen Carter            =  -2.76      208  |   -2.28 3065 |   -0.48 2089 |  -22.08 2817 |  Penn St.
2878  Aaliyah Smith             =  -2.77      219  |   -0.69 2200 |   -2.08 3020 |  -24.32 2899 |  Northern Ariz.
2879  Konstantina Mantziori     =  -2.77      189  |   -1.44 2738 |   -1.33 2752 |  -18.48 2682 |  Lindenwood
2880  Anna Rodgers              =  -2.77      207  |   -1.65 2850 |   -1.12 2633 |  -29.36 3021 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Sophia Georgiades         =  -2.78      284  |   -1.65 2851 |   -1.12 2634 |  -10.57 2277 |  Boston U.
2882  Avary Brewer              =  -2.78       92  |   -1.81 2916 |   -0.97 2520 |  -30.99 3040 |  Samford
2883  Maren McKenna             =  -2.78       97  |   -1.72 2878 |   -1.06 2586 |  -20.56 2772 |  Utah Valley
2884  Rylan Buschell            =  -2.78      224  |   -2.43 3080 |   -0.35 1962 |  -27.44 2980 |  Central Mich.
2885  Dallas Pierce             =  -2.79       98  |   -1.56 2815 |   -1.23 2693 |  -30.83 3037 |  Delaware St.
2886  Olivia Alvarez            =  -2.79      358  |   -1.63 2840 |   -1.16 2657 |  -11.55 2333 |  Maine
2887  Kristen Kelly             =  -2.79      284  |   -2.00 2984 |   -0.79 2376 |  -20.81 2776 |  Merrimack
2888  Laura Martinez            =  -2.79      206  |   -0.42 1939 |   -2.38 3077 |  -22.16 2826 |  McNeese
2889  Avery Blue                =  -2.81      113  |   -2.08 3006 |   -0.74 2329 |  -36.20 3088 |  Wagner
2890  Merit Innocent            =  -2.81      266  |   -0.30 1820 |   -2.51 3090 |  -25.88 2950 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jada Bates                =  -2.82      212  |   -1.36 2692 |   -1.46 2824 |  -18.88 2704 |  N.C. A&T
2892  Chloe Sisco               =  -2.83      165  |   -1.89 2951 |   -0.94 2491 |  -27.58 2987 |  Chicago St.
2893  Eli Clark                 =  -2.83      259  |   -1.09 2510 |   -1.74 2938 |  -17.96 2661 |  Le Moyne
2894  CHASE.THOMAS              =  -2.84      384  |   -1.83 2930 |   -1.01 2554 |   -8.46 2129 |  South Carolina St.
2895  Yasmyn Palmer             =  -2.85      221  |   -1.34 2670 |   -1.52 2849 |  -24.42 2904 |  Ark.-Pine Bluff
2896  Mikayla Taborn            =  -2.85      130  |   -1.88 2946 |   -0.98 2524 |  -22.87 2851 |  Campbell
2897  Jasmine Felton            =  -2.87      334  |   -0.77 2268 |   -2.10 3025 |  -15.15 2536 |  Campbell
2898  Payton Miller             =  -2.87      261  |   -1.73 2882 |   -1.14 2647 |  -21.68 2808 |  Northwestern St.
2899  Emerson Thompson          =  -2.87      215  |   -1.01 2450 |   -1.86 2971 |  -18.65 2687 |  Campbell
2900  Sydney Postell            =  -2.87       93  |   -1.23 2597 |   -1.65 2905 |  -34.11 3072 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Demya Porter              =  -2.87      168  |   -1.82 2922 |   -1.06 2581 |  -34.22 3073 |  Southern U.
2902  Morgan Boyd               =  -2.88      151  |   -0.36 1877 |   -2.51 3091 |  -24.80 2919 |  McNeese
2903  LeAire Nicks              =  -2.88      125  |   -2.15 3024 |   -0.73 2323 |  -25.68 2943 |  Norfolk St.
2904  Princess Anderson         =  -2.88      291  |   -1.84 2933 |   -1.04 2571 |  -22.13 2820 |  Grambling
2905  Noemi Arvai               =  -2.89      257  |   -1.72 2875 |   -1.18 2665 |  -23.44 2865 |  Long Beach St.
2906  Abby Price                =  -2.90      200  |   -2.01 2987 |   -0.89 2446 |  -18.63 2685 |  Maine
2907  Dasia Hyams               =  -2.91      284  |   -1.13 2532 |   -1.78 2951 |  -23.49 2866 |  Houston Christian
2908  Ebere Egbirika            =  -2.91      165  |   -1.27 2626 |   -1.64 2904 |  -27.62 2988 |  Saint Peter's
2909  Maria Kealy               =  -2.92      170  |   -0.60 2112 |   -2.32 3069 |  -16.46 2596 |  Quinnipiac
2910  Lauren Nelson             =  -2.94      125  |   -1.27 2625 |   -1.67 2915 |  -35.41 3082 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Samari Taylor             =  -2.94      291  |   -1.16 2555 |   -1.77 2949 |  -23.11 2858 |  Coppin St.
2912  ADENA.WEBSTER             =  -2.94      380  |   -1.53 2794 |   -1.40 2794 |   -9.69 2220 |  South Carolina St.
2913  Kalise Hill               =  -2.94      255  |   -0.49 2009 |   -2.45 3085 |  -23.56 2867 |  UMES
2914  Lea Nadolny               =  -2.95      227  |   -2.65 3101 |   -0.31 1914 |  -16.17 2580 |  ULM
2915  Paris Locke               =  -2.96      200  |   -1.57 2818 |   -1.39 2782 |  -20.15 2758 |  N.C. A&T
2916  Grace Okih                =  -2.97      122  |   -0.95 2412 |   -2.02 3000 |  -29.09 3014 |  Wright St.
2917  Janiya Murphy             =  -2.97      132  |   -1.93 2966 |   -1.03 2567 |  -33.79 3067 |  Prairie View
2918  Tacko Sy                  =  -2.97      114  |   -1.69 2863 |   -1.28 2732 |  -39.89 3110 |  Bellarmine
2919  Anaja Hall                =  -2.97      117  |   -2.11 3014 |   -0.86 2424 |  -47.38 3136 |  Southern U.
2920  Laia Monclova             =  -2.98      321  |   -1.39 2706 |   -1.59 2880 |  -18.25 2674 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Mercy Lasu                =  -2.98      110  |   -2.00 2982 |   -0.98 2523 |  -38.30 3099 |  Morgan St.
2922  Deniya Thornton           =  -2.98      188  |   -2.21 3048 |   -0.77 2363 |  -36.79 3092 |  Southern U.
2923  Solene Jackson            =  -2.98      119  |   -2.33 3074 |   -0.65 2246 |  -22.18 2827 |  Jacksonville St.
2924  Favour Anyaele            =  -2.98      182  |   -2.53 3093 |   -0.45 2059 |  -23.10 2856 |  Stetson
2925  Camryn Golston            =  -2.98      231  |   +0.07 1463 |   -3.05 3127 |  -16.63 2608 |  South Alabama
2926  Allia von Schlegell       =  -2.99      313  |   -1.28 2638 |   -1.71 2926 |  -13.80 2459 |  Valparaiso
2927  Karrell Greene            =  -2.99       82  |   -1.38 2700 |   -1.61 2891 |  -35.68 3086 |  Alabama St.
2928  Nikki Stanic              =  -2.99      162  |   -1.48 2764 |   -1.51 2844 |  -25.13 2932 |  Houston Christian
2929  Elena Bertrand            =  -3.00      153  |   -2.13 3019 |   -0.86 2427 |  -21.23 2796 |  Lipscomb
2930  Kayten Donley             =  -3.00      347  |   -0.96 2425 |   -2.04 3007 |  -21.18 2793 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Erin Maguire              =  -3.02      149  |   -1.50 2775 |   -1.53 2852 |  -25.81 2947 |  UTRGV
2932  Nahia Esnaola             =  -3.04      152  |   -1.38 2699 |   -1.66 2911 |  -33.33 3064 |  Wagner
2933  Sara Basaran              =  -3.05      246  |   -1.15 2545 |   -1.90 2983 |  -27.32 2976 |  Northern Ky.
2934  Sydney Huskey             =  -3.06       83  |   -1.39 2707 |   -1.67 2914 |  -41.31 3115 |  LIU
2935  Talia Zurinskas           =  -3.06       93  |   -1.37 2693 |   -1.69 2922 |  -26.58 2963 |  Lafayette
2936  Daniella Matus            =  -3.07      130  |   -1.12 2527 |   -1.95 2994 |  -20.50 2770 |  Delaware
2937  Aaliyah Youngblood        =  -3.07      310  |   -0.59 2105 |   -2.48 3087 |   -4.47 1822 |  Indiana St.
2938  Valentina Vrcan           =  -3.08      245  |   -1.24 2608 |   -1.84 2962 |  -14.67 2506 |  Central Conn. St.
2939  Tocarra Johnson           =  -3.08      105  |   -2.00 2986 |   -1.07 2600 |  -22.24 2830 |  Winthrop
2940  Jade Campbell             =  -3.08      130  |   -1.66 2852 |   -1.43 2809 |  -36.63 3091 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kati Ollilainen           =  -3.09      275  |   -2.26 3056 |   -0.83 2394 |  -16.37 2591 |  Wyoming
2942  Ella Pelletier            =  -3.09      268  |   -0.89 2359 |   -2.20 3046 |  -21.02 2786 |  Stonehill
2943  Phoena Dadson             =  -3.09      111  |   -1.82 2921 |   -1.28 2725 |  -35.67 3085 |  Stonehill
2944  Leah Bullard              =  -3.09      127  |   -2.11 3011 |   -0.99 2532 |  -30.84 3038 |  Northern Ariz.
2945  Corynne Hauser            =  -3.10      156  |   -0.88 2352 |   -2.22 3050 |  -18.65 2688 |  Kent St.
2946  Lauren Walker             =  -3.10      119  |   -1.69 2867 |   -1.41 2803 |  -28.63 3008 |  UNI
2947  Maddy Tauro               =  -3.10       86  |   -2.04 2996 |   -1.07 2592 |  -45.50 3131 |  Cal Poly
2948  Janessa Williams          =  -3.11      321  |   -1.66 2855 |   -1.45 2818 |  -14.95 2523 |  LIU
2949  Nicole Willardson         =  -3.11      179  |   -1.56 2809 |   -1.55 2865 |   -9.24 2189 |  Weber St.
2950  Jailynn Clayton           =  -3.11      265  |   -2.27 3061 |   -0.84 2410 |  -23.19 2860 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Kenadi Banks              =  -3.12      137  |   -1.20 2581 |   -1.92 2987 |  -42.01 3123 |  N.C. Central
2952  Hedda Hakanson            =  -3.14      121  |   -2.12 3017 |   -1.01 2552 |  -14.64 2505 |  UMass Lowell
2953  Sophia Priestley          =  -3.14      155  |   -2.08 3009 |   -1.06 2587 |  -31.86 3052 |  Wagner
2954  Jade Hamilton-Gill        =  -3.14      143  |   -1.47 2760 |   -1.68 2916 |  -34.81 3079 |  Chicago St.
2955  Dejah Morris              =  -3.16      165  |   -1.63 2842 |   -1.53 2855 |  -41.80 3120 |  Texas Southern
2956  Ruzgar Christina Boyle    =  -3.16      113  |   -1.90 2953 |   -1.25 2710 |  -20.90 2782 |  Manhattan
2957  Lenora Nkangwen           =  -3.16      155  |   -1.80 2911 |   -1.36 2770 |  -31.59 3046 |  Mount St. Mary's
2958  Avery Kelley              =  -3.16      319  |   -1.26 2618 |   -1.90 2982 |  -19.66 2738 |  Evansville
2959  Megan Sias                =  -3.16      185  |   -0.64 2152 |   -2.52 3092 |  -27.26 2973 |  Stonehill
2960  Aliza Murray              =  -3.17      152  |   -2.57 3096 |   -0.60 2201 |  -29.91 3029 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Amaya Shaw                =  -3.17      192  |   -1.94 2968 |   -1.24 2698 |  -22.57 2843 |  UNC Asheville
2962  Nseije Ortiz              =  -3.18      219  |   -1.74 2886 |   -1.44 2816 |  -22.09 2818 |  CSU Bakersfield
2963  Asha Walker               =  -3.18      101  |   -2.13 3018 |   -1.06 2580 |  -30.82 3036 |  A&M-Corpus Christi
2964  Taylor Donaldson          =  -3.18      212  |   -1.43 2730 |   -1.76 2946 |  -19.78 2745 |  Wyoming
2965  Annika Corcoran           =  -3.19      164  |   -1.87 2945 |   -1.32 2748 |  -13.14 2429 |  Cleveland St.
2966  Jamie Kent                =  -3.19      284  |   -1.06 2485 |   -2.13 3031 |  -21.54 2805 |  Merrimack
2967  Amy Pateman               =  -3.20       98  |   -1.59 2825 |   -1.60 2889 |  -30.46 3034 |  UC Riverside
2968  Olivia Hilliard           =  -3.20      154  |   -1.16 2553 |   -2.04 3006 |  -16.62 2607 |  East Carolina
2969  Kara Bartels              =  -3.20      215  |   -2.53 3092 |   -0.68 2267 |  -28.21 3000 |  Central Mich.
2970  Reese Roggenburk          =  -3.20      202  |   -2.03 2995 |   -1.17 2662 |  -24.71 2916 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Raven LeXander            =  -3.21      149  |   -2.48 3086 |   -0.72 2311 |  -24.52 2906 |  Stetson
2972  Jamaria Freeman           =  -3.21      262  |   -2.28 3064 |   -0.93 2479 |  -18.67 2690 |  UNC Asheville
2973  Alecia Doyle              =  -3.21      216  |   -1.92 2962 |   -1.29 2734 |  -11.87 2354 |  NIU
2974  Lena Most                 =  -3.21       87  |   -0.75 2250 |   -2.47 3086 |  -38.43 3100 |  Cal Poly
2975  Kaylynn Janes             =  -3.22      146  |   -2.60 3098 |   -0.62 2224 |  -27.06 2970 |  UNI
2976  Mariam Alowonle           =  -3.24      124  |   -2.11 3012 |   -1.13 2639 |  -38.14 3098 |  Grambling
2977  Grace Lanier              =  -3.24      296  |   -0.95 2416 |   -2.29 3061 |  -22.15 2825 |  Georgia St.
2978  Sophia Zufelt             =  -3.24      201  |   -1.34 2671 |   -1.91 2984 |  -20.54 2771 |  Utah Tech
2979  Michaela Bogans           =  -3.24      264  |   -2.91 3113 |   -0.33 1940 |  -37.47 3095 |  Texas Southern
2980  Marley Jeffers            =  -3.25      216  |   -2.85 3112 |   -0.39 2007 |  -28.68 3009 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Gianna Ericksen           =  -3.25      219  |   -1.90 2952 |   -1.35 2763 |  -33.33 3065 |  LSU New Orleans
2982  Laila Hankerson           =  -3.30      191  |   -1.91 2957 |   -1.39 2784 |  -16.90 2619 |  Colgate
2983  Lucia Chico Fernandez     =  -3.31      102  |   -1.39 2710 |   -1.91 2986 |  -39.33 3108 |  Long Beach St.
2984  Katie Leonard             =  -3.32      223  |   -1.58 2820 |   -1.74 2937 |  -14.20 2472 |  Cornell
2985  JADORE.HAYES.HAYES        =  -3.32      219  |   -1.66 2853 |   -1.66 2913 |  -13.22 2434 |  South Carolina St.
2986  Janae Tyler               =  -3.32      105  |   -1.96 2973 |   -1.37 2775 |  -35.92 3087 |  Kent St.
2987  Cadence Johnson           =  -3.33      147  |   -1.77 2900 |   -1.55 2867 |  -19.85 2748 |  UAlbany
2988  Lihi Azouri               =  -3.33      183  |   -1.14 2537 |   -2.20 3045 |  -21.53 2804 |  Saint Mary's (CA)
2989  Faye Williams             =  -3.35      208  |   -2.06 3001 |   -1.29 2737 |  -28.58 3006 |  Southeast Mo. St.
2990  Krystal Haddock           =  -3.35      227  |   -2.14 3021 |   -1.22 2689 |  -22.35 2833 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Annarose Tyre             =  -3.35      290  |   -0.54 2059 |   -2.81 3115 |  -17.54 2643 |  West Florida
2992  Jah'Nae Stevens           =  -3.36      107  |   -1.06 2488 |   -2.30 3065 |  -28.00 2996 |  Central Conn. St.
2993  Marianah Achol            =  -3.36      226  |   -2.19 3044 |   -1.17 2663 |  -40.12 3111 |  Texas Southern
2994  Bray'ana Miles            =  -3.36      398  |   -2.03 2992 |   -1.34 2755 |  -21.11 2789 |  Coppin St.
2995  Diamond Fields            =  -3.36      158  |   -1.81 2918 |   -1.55 2868 |  -12.84 2411 |  St. Bonaventure
2996  Avari Berry               =  -3.37      356  |   -1.07 2491 |   -2.30 3063 |  -16.16 2578 |  McNeese
2997  Shaniyah McCarthy         =  -3.38      152  |   -0.86 2336 |   -2.52 3093 |  -27.68 2990 |  Florida A&M
2998  Mahogany Cottingham       =  -3.38      178  |   -3.80 3136 |   +0.42 1139 |  -27.82 2992 |  Delaware St.
2999  Julieta Ceja              =  -3.38      319  |   -2.94 3115 |   -0.44 2041 |  -14.75 2513 |  South Alabama
3000  Neta Mayshar              =  -3.40      111  |   -1.66 2854 |   -1.74 2939 |  -18.76 2694 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Shania Nichols            =  -3.41      182  |   -1.54 2797 |   -1.87 2973 |  -18.67 2689 |  Kennesaw St.
3002  Marina Artero             =  -3.43      336  |   -2.23 3051 |   -1.20 2678 |  -19.70 2741 |  Evansville
3003  Layla Mapp                =  -3.45      102  |   -1.49 2772 |   -1.95 2995 |  -40.35 3112 |  Wagner
3004  Triniti Ralston           =  -3.45      184  |   -2.26 3058 |   -1.19 2670 |  -34.60 3077 |  Bellarmine
3005  Kate Allard               =  -3.45      316  |   -0.72 2229 |   -2.73 3111 |  -11.13 2305 |  Boston U.
3006  Breana Delaney            =  -3.46      215  |   -1.74 2887 |   -1.72 2932 |  -24.79 2918 |  Stonehill
3007  Taziya Harris             =  -3.46      140  |   -1.17 2558 |   -2.30 3064 |  -28.60 3007 |  Alabama A&M
3008  Telynn Lee-Rose           =  -3.48      295  |   -2.27 3059 |   -1.22 2690 |  -24.40 2903 |  Mississippi Val.
3009  Karmen McDuffie           =  -3.49       92  |   -1.64 2847 |   -1.85 2965 |  -41.54 3117 |  Mount St. Mary's
3010  Dessirae Ulmer            =  -3.51       97  |   -1.51 2780 |   -2.00 2999 |  -41.66 3118 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Talia Harris              =  -3.51      211  |   -2.00 2983 |   -1.51 2846 |  -23.73 2874 |  Kent St.
3012  Maya McCorkle             =  -3.52      265  |   -3.03 3119 |   -0.48 2093 |  -24.56 2908 |  Delaware St.
3013  Makayla Legette           =  -3.53      249  |   -1.96 2972 |   -1.57 2872 |  -21.14 2791 |  Gardner-Webb
3014  Danaeja Romero- Ah Sam    =  -3.54      258  |   -1.85 2939 |   -1.69 2920 |  -26.88 2967 |  Georgia St.
3015  Asia Wilson               =  -3.54      305  |   -1.36 2689 |   -2.18 3043 |  -13.33 2440 |  Buffalo
3016  Lillian Merow             =  -3.55      103  |   -0.68 2193 |   -2.87 3122 |  -46.25 3133 |  Southeastern La.
3017  Vanessa Wimberly          =  -3.55      223  |   -1.78 2901 |   -1.78 2952 |  -22.38 2835 |  Alabama A&M
3018  Asia Keels                =  -3.56      172  |   -2.28 3063 |   -1.28 2731 |  -23.92 2882 |  Norfolk St.
3019  Sidney Skrobot            =  -3.56      124  |   -3.16 3125 |   -0.40 2010 |  -27.53 2984 |  Western Ill.
3020  Nicora Patrick            =  -3.56      135  |   -1.92 2961 |   -1.64 2902 |  -23.13 2859 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jordan Brooks             =  -3.56      158  |   -1.96 2974 |   -1.60 2887 |  -25.98 2952 |  Gardner-Webb
3022  Zoe Newland               =  -3.57      282  |   -1.71 2870 |   -1.86 2969 |  -24.16 2893 |  Southeast Mo. St.
3023  Kennedy Coles             =  -3.57      188  |   -1.87 2944 |   -1.70 2923 |  -28.43 3001 |  Niagara
3024  Erin Henry                =  -3.60      232  |   -2.23 3049 |   -1.38 2779 |  -18.46 2681 |  ULM
3025  Gabrielle Edo             =  -3.60      209  |   -2.28 3066 |   -1.32 2750 |  -34.49 3074 |  LSU New Orleans
3026  Briana Young              =  -3.61      181  |   -2.19 3046 |   -1.42 2804 |  -18.21 2673 |  Buffalo
3027  Joy Osigwe                =  -3.61      126  |   -1.22 2595 |   -2.39 3081 |  -25.08 2929 |  Fordham
3028  Clara Glad                =  -3.62      357  |   -1.96 2975 |   -1.66 2908 |  -19.58 2734 |  Eastern Ill.
3029  Kailyn Berry              =  -3.62      213  |   -1.56 2814 |   -2.06 3015 |  -27.14 2971 |  Long Beach St.
3030  Aaliyah Baldwin           =  -3.62      253  |   -2.04 2998 |   -1.59 2879 |  -24.63 2912 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Sophie Locatelli          =  -3.63      287  |   -3.06 3121 |   -0.57 2171 |  -19.67 2739 |  Stetson
3032  Taryn Thompson            =  -3.63      143  |   -2.34 3075 |   -1.29 2741 |  -27.48 2983 |  Gardner-Webb
3033  Natalie Huff              =  -3.64      244  |   -0.93 2390 |   -2.71 3110 |  -28.55 3005 |  Southeastern La.
3034  Keelie Kronberger         =  -3.67      231  |   -1.38 2697 |   -2.29 3062 |  -24.94 2922 |  Oral Roberts
3035  Alana Shields             =  -3.67      120  |   -0.99 2439 |   -2.68 3107 |  -41.79 3119 |  Prairie View
3036  Yar Manyiel               =  -3.68      134  |   -2.73 3104 |   -0.96 2509 |  -31.95 3054 |  Southeast Mo. St.
3037  Delaney Cooper            =  -3.71      168  |   -1.97 2977 |   -1.74 2935 |  -29.29 3019 |  Coppin St.
3038  Jordan Jackson            =  -3.72      275  |   -1.03 2469 |   -2.68 3106 |  -25.03 2926 |  Houston Christian
3039  Gabby Sweeney             =  -3.73      174  |   -2.79 3108 |   -0.94 2492 |  -15.56 2554 |  Rider
3040  Jadaya Branch             =  -3.73      280  |   -1.45 2751 |   -2.28 3058 |  -29.80 3027 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Indiya Bowen              =  -3.74      281  |   -1.63 2839 |   -2.12 3028 |  -24.70 2915 |  Ark.-Pine Bluff
3042  Rosie Akot                =  -3.75      138  |   -3.05 3120 |   -0.70 2291 |  -34.60 3078 |  Long Beach St.
3043  Jada Landers              =  -3.76      187  |   -2.60 3099 |   -1.15 2651 |  -38.56 3102 |  Texas Southern
3044  Blessing Teamer           =  -3.77      131  |   -2.30 3069 |   -1.47 2828 |  -29.36 3022 |  Little Rock
3045  Izabella Asp              =  -3.78      150  |   -1.33 2663 |   -2.45 3084 |  -16.15 2577 |  UMass Lowell
3046  Maja Dilen                =  -3.78      172  |   -1.69 2866 |   -2.09 3022 |  -26.11 2955 |  Wright St.
3047  Molly Masingale           =  -3.79      287  |   -2.16 3035 |   -1.62 2897 |  -14.09 2469 |  Wofford
3048  Tajenae Gooden            =  -3.81      271  |   -0.88 2358 |   -2.93 3123 |  -34.54 3075 |  LSU New Orleans
3049  Bailey Burns              =  -3.84      190  |   -2.56 3095 |   -1.28 2726 |  -43.79 3126 |  Texas Southern
3050  Mia Smith                 =  -3.84      136  |   -1.50 2773 |   -2.35 3071 |  -32.28 3058 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Mackenzie Joseph          =  -3.85      123  |   -2.44 3081 |   -1.41 2800 |  -41.95 3122 |  LSU New Orleans
3052  Laura Ring                =  -3.87      198  |   -1.32 2659 |   -2.55 3097 |  -16.05 2571 |  Manhattan
3053  Sarah Hurley              =  -3.88      204  |   -0.91 2378 |   -2.97 3125 |  -14.72 2511 |  Cleveland St.
3054  Leigha Acoff              =  -3.90      158  |   -2.02 2989 |   -1.88 2977 |  -38.48 3101 |  Bellarmine
3055  Niah Rhodes               =  -3.91      243  |   -0.35 1868 |   -3.55 3139 |  -22.02 2814 |  Florida A&M
3056  Jazlyn Johnson            =  -3.91       84  |   -1.71 2872 |   -2.20 3047 |  -50.02 3139 |  Alcorn
3057  Madison Holden            =  -3.92      287  |   -1.13 2531 |   -2.79 3113 |  -22.14 2823 |  Grambling
3058  Payton Futch              =  -3.93      188  |   -2.27 3062 |   -1.65 2907 |  -23.60 2868 |  Little Rock
3059  Noelle Hubert             =  -3.94      278  |   -2.18 3039 |   -1.76 2947 |  -28.70 3010 |  Northern Ky.
3060  Sophia Ross               =  -3.95      107  |   -2.45 3083 |   -1.50 2834 |  -32.20 3056 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Gaia Castelli             =  -3.95      245  |   -1.79 2909 |   -2.16 3037 |  -29.64 3025 |  Northern Ky.
3062  Kayla Lindsey             =  -3.96      214  |   -2.72 3103 |   -1.24 2700 |  -20.15 2759 |  ULM
3063  Nina Višnjevac            =  -3.97      181  |   -0.59 2106 |   -3.38 3136 |  -22.12 2819 |  American
3064  Alana Powell              =  -3.97      289  |   -1.88 2949 |   -2.09 3023 |  -25.05 2927 |  Mount St. Mary's
3065  Chrishunti Walker         =  -3.99       89  |   -2.08 3007 |   -1.91 2985 |  -49.17 3138 |  Alcorn
3066  Mihjae Hayes              =  -3.99      353  |   -1.62 2837 |   -2.37 3076 |  -27.41 2979 |  Morgan St.
3067  Eva Andrews               =  -4.00      249  |   -1.84 2934 |   -2.16 3040 |  -26.20 2958 |  Mount St. Mary's
3068  Nihoa Dunn                =  -4.02      268  |   -1.06 2487 |   -2.96 3124 |  -21.93 2811 |  Portland St.
3069  Rylee Sagester            =  -4.03      251  |   -0.85 2331 |   -3.18 3133 |  -22.13 2822 |  Wright St.
3070  Ahmani Klabunde           =  -4.05      200  |   -1.35 2678 |   -2.70 3108 |  -21.74 2810 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Zainab Olalekan           =  -4.05      143  |   -1.56 2812 |   -2.49 3088 |  -19.40 2726 |  UTEP
3072  Natalie Barnes            =  -4.05      197  |   -1.93 2964 |   -2.12 3029 |  -24.09 2889 |  Samford
3073  Jayden Scott              =  -4.06      349  |   -1.43 2733 |   -2.63 3102 |  -20.25 2761 |  Evansville
3074  Lamaria Estridge          =  -4.07      213  |   -1.22 2590 |   -2.85 3118 |  -26.11 2956 |  Saint Peter's
3075  DeAvion Wilson            =  -4.07      304  |   -1.43 2731 |   -2.65 3105 |  -36.36 3089 |  Texas Southern
3076  Janai Jordan              =  -4.10      217  |   -2.25 3053 |   -1.85 2966 |  -22.46 2839 |  West Florida
3077  Aunyai' Deere             =  -4.11      248  |   -2.02 2990 |   -2.10 3024 |  -27.31 2975 |  Chicago St.
3078  LaNicia Parker            =  -4.13      266  |   -2.08 3008 |   -2.05 3010 |  -21.55 2806 |  UNC Asheville
3079  Chloe Crawford            =  -4.13      164  |   -1.97 2978 |   -2.16 3035 |  -41.22 3114 |  N.C. Central
3080  Amanda Baumgarte          =  -4.19      269  |   -2.31 3071 |   -1.88 2975 |  -13.89 2462 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Genesis Schneeberg        =  -4.20      215  |   -2.03 2993 |   -2.17 3042 |  -23.11 2857 |  Campbell
3082  Zara Sestan               =  -4.21      342  |   -3.39 3130 |   -0.81 2390 |  -25.30 2936 |  Charleston So.
3083  Jacque Giron              =  -4.21      118  |   -2.57 3097 |   -1.64 2903 |  -45.32 3130 |  Prairie View
3084  Jada Johnson              =  -4.23       93  |   -0.61 2124 |   -3.62 3140 |  -47.03 3135 |  Wagner
3085  Ja'la Douglas             =  -4.26      258  |   -2.17 3038 |   -2.08 3021 |  -28.13 2999 |  Mississippi Val.
3086  Zaria Hurston             =  -4.26      214  |   -3.02 3118 |   -1.24 2706 |  -41.33 3116 |  Southern U.
3087  Sierra Chambers           =  -4.31      279  |   -2.26 3057 |   -2.05 3011 |  -17.80 2655 |  Nevada
3088  Dzenifera Rieksta         =  -4.31      216  |   -2.16 3034 |   -2.15 3033 |  -33.27 3063 |  Northern Ky.
3089  Skye Pepp                 =  -4.32      289  |   -2.93 3114 |   -1.39 2785 |  -25.81 2948 |  Delaware St.
3090  Janna Dauer               =  -4.36      115  |   -2.33 3073 |   -2.03 3004 |  -44.56 3128 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Jailenn Green             =  -4.38      216  |   -1.80 2913 |   -2.58 3099 |  -31.89 3053 |  Central Mich.
3092  Joi Williams              =  -4.40      256  |   -3.31 3129 |   -1.09 2610 |  -25.26 2935 |  Merrimack
3093  Jahzara Leamon            =  -4.41      112  |   -2.17 3036 |   -2.24 3052 |  -48.25 3137 |  Morgan St.
3094  Becca Milon               =  -4.42      225  |   -2.26 3054 |   -2.16 3039 |  -27.98 2995 |  Northwestern St.
3095  Keona McGee               =  -4.43      280  |   -1.60 2828 |   -2.84 3116 |  -28.48 3004 |  Chicago St.
3096  Sydnei Marshall           =  -4.44      313  |   -1.88 2947 |   -2.56 3098 |  -27.01 2969 |  Mississippi Val.
3097  Violeta Rojas             =  -4.47      227  |   -2.84 3110 |   -1.63 2899 |  -31.51 3045 |  Niagara
3098  Alivia Landy              =  -4.47      216  |   -3.86 3138 |   -0.61 2207 |  -32.79 3062 |  Wagner
3099  Mazzy O'Brien             =  -4.49      189  |   -3.09 3122 |   -1.40 2790 |  -31.39 3043 |  Chicago St.
3100  Abigail Shoff             =  -4.51      280  |   -2.34 3076 |   -2.16 3038 |  -21.22 2795 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Dacarra Ward              =  -4.51      250  |   -1.97 2976 |   -2.54 3096 |  -27.53 2985 |  Southeast Mo. St.
3102  Micah Cooper              =  -4.51      239  |   -1.23 2606 |   -3.28 3134 |  -32.76 3061 |  Southeastern La.
3103  Kaylie Carr               =  -4.51      154  |   -2.48 3085 |   -2.03 3005 |  -38.99 3106 |  Prairie View
3104  Jayla Cornelius           =  -4.52      258  |   -2.17 3037 |   -2.35 3073 |  -41.95 3121 |  Texas Southern
3105  Coumba Keita              =  -4.58      153  |   -3.18 3126 |   -1.40 2793 |  -42.44 3124 |  Bellarmine
3106  Shiriah Harris            =  -4.62      157  |   -2.73 3105 |   -1.89 2979 |  -29.97 3031 |  Gardner-Webb
3107  Rhian Comery              =  -4.63      308  |   -1.12 2521 |   -3.52 3138 |  -31.77 3050 |  LSU New Orleans
3108  Jillian Dingler           =  -4.64      342  |   -3.21 3127 |   -1.43 2810 |  -16.95 2620 |  Central Conn. St.
3109  Iva Cholakoska            =  -4.66      226  |   -2.29 3068 |   -2.37 3075 |  -32.26 3057 |  Charleston So.
3110  Ixana Winters             =  -4.68      357  |   -2.42 3078 |   -2.25 3055 |  -25.11 2930 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Taylor Crawford           =  -4.68      120  |   -1.91 2954 |   -2.77 3112 |  -38.68 3103 |  Mississippi Val.
3112  Kayce Hyman               =  -4.72      204  |   -2.78 3107 |   -1.94 2993 |  -37.53 3096 |  Bellarmine
3113  Kaiden Kreinhagen         =  -4.75      362  |   -2.12 3016 |   -2.63 3101 |  -20.87 2779 |  Evansville
3114  Jada Morgan               =  -4.77      117  |   -2.64 3100 |   -2.12 3030 |  -45.96 3132 |  Alcorn
3115  Alyssa Febres             =  -4.78      218  |   -2.15 3028 |   -2.63 3103 |  -26.93 2968 |  Presbyterian
3116  Lauren Cummings           =  -4.78      215  |   -2.15 3029 |   -2.63 3104 |  -33.97 3070 |  Charleston So.
3117  Courtney Swider           =  -4.79      176  |   -2.26 3055 |   -2.53 3094 |  -25.74 2944 |  Wofford
3118  Destinie Gordon           =  -4.85      314  |   -1.79 2908 |   -3.06 3129 |  -31.82 3051 |  LSU New Orleans
3119  Shrouq Amer               =  -4.88      332  |   -2.50 3089 |   -2.38 3079 |  -34.09 3071 |  N.C. Central
3120  Skylah Kemp               =  -4.89      223  |   -1.81 2915 |   -3.08 3131 |  -32.04 3055 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Alisha Nunley             =  -4.91      197  |   -3.51 3133 |   -1.40 2791 |  -43.92 3127 |  Southern U.
3122  Jalyn Moore               =  -4.97      300  |   -2.44 3082 |   -2.53 3095 |  -27.58 2986 |  Niagara
3123  Agatha Agba               =  -4.98      170  |   -2.18 3041 |   -2.80 3114 |  -38.86 3105 |  Wagner
3124  Sophia Edwin              =  -5.02      340  |   -2.69 3102 |   -2.33 3070 |  -30.90 3039 |  LSU New Orleans
3125  Valentina Saric           =  -5.04      258  |   -3.61 3134 |   -1.42 2807 |  -29.18 3016 |  Mount St. Mary's
3126  Sami Mancini              =  -5.05      215  |   -2.20 3047 |   -2.84 3117 |  -32.29 3059 |  Utah St.
3127  Saray White               =  -5.16      153  |   -2.07 3005 |   -3.08 3130 |  -27.91 2994 |  CSUN
3128  Kenya Ramsey              =  -5.32      114  |   -3.09 3123 |   -2.23 3051 |  -55.70 3140 |  Morgan St.
3129  Bryana Block              =  -5.50      352  |   -3.43 3131 |   -2.07 3019 |  -27.45 2981 |  Mississippi Val.
3130  Sierra Patricio           =  -5.55      253  |   -2.85 3111 |   -2.71 3109 |  -29.97 3030 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 11
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Mia Carter                =  -5.72      234  |   -3.45 3132 |   -2.27 3057 |  -32.36 3060 |  Chicago St.
3132  Sofia Ekh                 =  -5.82      359  |   -2.96 3117 |   -2.86 3121 |  -28.47 3003 |  Charleston So.
3133  Jisca Bila                =  -6.00      193  |   -2.94 3116 |   -3.06 3128 |  -40.59 3113 |  Niagara
3134  Victoria Morris           =  -6.09      395  |   -3.23 3128 |   -2.86 3119 |  -34.58 3076 |  N.C. Central
3135  Chardae Rumph             =  -6.09      161  |   -3.11 3124 |   -2.98 3126 |  -46.98 3134 |  Morgan St.
3136  Joyce Mulumba             =  -6.11      205  |   -2.77 3106 |   -3.33 3135 |  -37.95 3097 |  Mississippi Val.
3137  Grace Strickland          =  -6.32      248  |   -3.82 3137 |   -2.51 3089 |  -45.32 3129 |  Texas Southern
3138  Eboni Clay                =  -6.52      314  |   -4.49 3140 |   -2.03 3002 |  -39.06 3107 |  N.C. Central
3139  Marisa Gant               =  -7.08      251  |   -3.69 3135 |   -3.39 3137 |  -37.35 3093 |  Chicago St.
3140  Lana Beslic               =  -7.17      237  |   -4.04 3139 |   -3.13 3132 |  -39.88 3109 |  Wagner
```
