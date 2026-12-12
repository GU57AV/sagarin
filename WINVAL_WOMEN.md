# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-10. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 10 Thursday, 1715 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 81+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.84      374  |   +5.80    2 |   +4.04    2 |  +53.18    3 |  LSU
   2  JuJu Watkins              =  +9.40      317  |   +4.86   15 |   +4.54    1 |  +37.88   43 |  Southern California
   3  Jada Williams             =  +8.43      372  |   +4.89   14 |   +3.54   11 |  +50.51    4 |  LSU
   4  Olivia Olson              =  +8.27      306  |   +4.91   12 |   +3.36   17 |  +45.51   12 |  Michigan
   5  Ajsa Sivka                =  +8.19      293  |   +4.69   16 |   +3.50   13 |  +43.10   22 |  Kentucky
   6  Syla Swords               =  +8.15      313  |   +5.04   10 |   +3.11   26 |  +44.60   14 |  Michigan
   7  Dallas Loughridge         =  +8.02      304  |   +5.46    3 |   +2.56   73 |  +44.18   16 |  Michigan
   8  Zamareya Jones            =  +7.98      359  |   +4.91   13 |   +3.07   28 |  +35.77   58 |  Louisville
   9  Aubrey Galvan             =  +7.82      384  |   +5.31    6 |   +2.50   79 |  +34.18   75 |  Vanderbilt
  10  Grace Knox                =  +7.80      286  |   +4.01   37 |   +3.80    5 |  +56.11    1 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jayda Clark               =  +7.68      307  |   +4.43   27 |   +3.25   21 |  +39.00   39 |  Texas
  12  Tessa Johnson             =  +7.50      338  |   +4.58   17 |   +2.91   41 |  +28.77  154 |  South Carolina
  13  Madison Booker            =  +7.46      325  |   +4.56   18 |   +2.90   44 |  +37.71   45 |  Texas
  14  Breya Cunningham          =  +7.39      247  |   +5.45    4 |   +1.94  213 |  +44.71   13 |  Texas
  15  ZaKiyah Johnson           =  +7.13      296  |   +3.93   41 |   +3.20   24 |  +54.18    2 |  LSU
  16  Bryanna Preston           =  +7.11      266  |   +5.05    9 |   +2.05  175 |  +39.08   38 |  Texas
  17  Te'Yala Delfosse          =  +7.09      292  |   +4.94   11 |   +2.15  138 |  +43.67   20 |  Michigan
  18  Jadyn Wooten              =  +7.06      380  |   +4.52   21 |   +2.54   75 |  +34.56   72 |  TCU
  19  Berry Wallace             =  +7.01      270  |   +5.95    1 |   +1.06  597 |  +40.30   31 |  Illinois
  20  Jenica Lewis              =  +6.93      301  |   +5.32    5 |   +1.61  323 |  +31.07  115 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Saniyah Hall              =  +6.92      286  |   +4.05   34 |   +2.88   47 |  +35.71   60 |  Southern California
  22  Hannah Hidalgo            =  +6.92      378  |   +4.56   19 |   +2.36  103 |  +28.87  151 |  Notre Dame
  23  Tianna Thompson           =  +6.82      306  |   +4.47   25 |   +2.35  107 |  +39.45   36 |  Baylor
  24  Jaloni Cambridge          =  +6.76      326  |   +4.41   29 |   +2.35  106 |  +26.46  207 |  Ohio St.
  25  Jazzy Davidson            =  +6.74      310  |   +5.25    8 |   +1.49  370 |  +34.04   78 |  Southern California
  26  Tajianna Roberts          =  +6.69      359  |   +4.50   22 |   +2.19  131 |  +31.55  110 |  Louisville
  27  Joyce Edwards             =  +6.67      284  |   +3.95   39 |   +2.71   63 |  +30.04  133 |  South Carolina
  28  Laila Reynolds            =  +6.65      262  |   +3.07  101 |   +3.58    9 |  +49.80    6 |  LSU
  29  Monique Bobongie          =  +6.61      282  |   +3.30   78 |   +3.32   19 |  +36.25   57 |  Michigan St.
  30  Sarah Strong              =  +6.57      358  |   +3.54   64 |   +3.03   32 |  +15.45  504 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Clara Strack              =  +6.56      256  |   +3.32   74 |   +3.24   22 |  +43.16   21 |  Kentucky
  32  Yuting Deng               =  +6.54      292  |   +5.30    7 |   +1.24  492 |  +30.07  132 |  Oklahoma St.
  33  Avery Howell              =  +6.53      294  |   +4.29   30 |   +2.24  120 |  +31.92  105 |  Washington
  34  Gal Raviv                 =  +6.50      358  |   +3.73   53 |   +2.78   53 |  +29.53  142 |  Miami (FL)
  35  Imari Berry               =  +6.45      315  |   +4.53   20 |   +1.92  219 |  +35.01   68 |  Louisville
  36  Sienna Betts              =  +6.32      243  |   +2.56  163 |   +3.77    7 |  +30.43  122 |  UCLA
  37  Kendall Dudley            =  +6.29      258  |   +3.89   45 |   +2.40   95 |  +43.83   17 |  Michigan
  38  Donovyn Hunter            =  +6.26      278  |   +3.24   84 |   +3.03   33 |  +27.97  169 |  UCLA
  39  Gabby Minus               =  +6.24      249  |   +3.36   72 |   +2.89   45 |  +38.17   41 |  Tennessee
  40  Amiah Hargrove            =  +6.22      215  |   +2.36  201 |   +3.86    4 |  +41.12   29 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kaylene Smikle            =  +6.16      309  |   +3.74   52 |   +2.42   92 |  +32.57   98 |  Tennessee
  42  Agot Makeer               =  +6.16      280  |   +4.47   24 |   +1.69  304 |  +25.70  220 |  South Carolina
  43  Sahara Williams           =  +6.12      349  |   +3.27   81 |   +2.85   50 |  +28.80  153 |  Oklahoma
  44  Kate Koval                =  +6.07      309  |   +4.03   36 |   +2.04  179 |  +36.61   55 |  Baylor
  45  Trinity Turner            =  +6.06      354  |   +3.93   42 |   +2.13  146 |  +34.57   71 |  Baylor
  46  Chloe Kitts               =  +6.05      239  |   +3.24   83 |   +2.81   52 |  +28.56  159 |  South Carolina
  47  Mikayla Blakes            =  +6.04      402  |   +3.65   56 |   +2.38  100 |  +30.31  129 |  Vanderbilt
  48  KK Arnold                 =  +6.02      306  |   +3.29   80 |   +2.73   62 |  +17.19  451 |  UConn
  49  Kennedy Smith             =  +5.98      298  |   +3.95   40 |   +2.02  184 |  +31.95  104 |  Southern California
  50  Ashlynn Shade             =  +5.90      322  |   +4.24   31 |   +1.66  313 |  +16.03  485 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Samyha Suffren            =  +5.78      285  |   +3.81   48 |   +1.97  202 |  +29.21  148 |  Virginia Tech
  52  MiLaysia Fulwiley         =  +5.77      248  |   +2.34  209 |   +3.44   15 |  +49.90    5 |  LSU
  53  Addy Nyemchek             =  +5.77      327  |   +4.09   33 |   +1.68  307 |  +26.67  198 |  Indiana
  54  LeeLee Bell               =  +5.77      304  |   +2.43  184 |   +3.34   18 |  +29.70  138 |  Oklahoma
  55  Jovana Popovic            =  +5.70      355  |   +2.94  109 |   +2.76   56 |  +13.65  572 |  UConn
  56  Mackenly Randolph         =  +5.67      229  |   +4.48   23 |   +1.18  528 |  +33.84   83 |  Louisville
  57  Grace Grocholski          =  +5.66      333  |   +3.26   82 |   +2.41   94 |  +24.75  242 |  Minnesota
  58  Diana Collins             =  +5.65      255  |   +2.58  155 |   +3.07   29 |  +39.57   35 |  Kentucky
  59  Emely Rodriguez           =  +5.64      269  |   +1.84  351 |   +3.80    6 |  +21.24  334 |  Syracuse
  60  Kylee Kitts               =  +5.59      263  |   +2.71  138 |   +2.88   46 |  +27.81  172 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jerzy Robinson            =  +5.57      221  |   +3.56   61 |   +2.01  188 |  +30.74  117 |  South Carolina
  62  Jade Tillman              =  +5.57      194  |   +3.52   66 |   +2.05  177 |  +33.57   85 |  Ole Miss
  63  Asia Boone                =  +5.56      278  |   +3.32   73 |   +2.24  124 |  +38.12   42 |  Kentucky
  64  Britt Prince              =  +5.55      280  |   +3.31   77 |   +2.24  123 |  +34.50   73 |  Nebraska
  65  Chazadi Wright            =  +5.54      368  |   +3.30   79 |   +2.24  121 |  +22.18  306 |  Iowa
  66  Kennedy Blair             =  +5.53      310  |   +3.22   86 |   +2.30  111 |  +32.11  103 |  Michigan St.
  67  Destiny Jackson           =  +5.51      151  |   +3.62   58 |   +1.88  231 |  +49.71    7 |  Illinois
  68  Sayvia Sellers            =  +5.48      281  |   +4.03   35 |   +1.45  385 |  +30.31  127 |  Washington
  69  Gretchen Dolan            =  +5.48      219  |   +3.85   47 |   +1.62  321 |  +39.88   33 |  Illinois
  70  Tara Daye                 =  +5.47      374  |   +3.77   50 |   +1.70  300 |  +24.21  257 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Taylor Stremlow           =  +5.45      235  |   +3.58   60 |   +1.87  236 |  +27.43  183 |  Iowa
  72  Milou van Vliet           =  +5.44      156  |   +2.86  121 |   +2.59   69 |  +29.25  147 |  Fairfield
  73  Clara Bielefeld           =  +5.43      244  |   +2.12  269 |   +3.30   20 |  +37.31   48 |  TCU
  74  Jordyn Jackson            =  +5.42      179  |   +3.11   98 |   +2.31  110 |  +35.15   65 |  Maryland
  75  Favour Nwaedozi           =  +5.42      262  |   +3.38   70 |   +2.04  181 |  +28.56  158 |  Mississippi St.
  76  Jessica Dimaro            =  +5.37      260  |   +2.41  189 |   +2.96   37 |  +30.49  120 |  Virginia Tech
  77  Talaysia Cooper           =  +5.35      251  |   +1.66  427 |   +3.69    8 |  +27.59  179 |  Ole Miss
  78  Riley Nelson              =  +5.28      211  |   +1.90  329 |   +3.38   16 |  +24.21  258 |  Duke
  79  Taliyah Henderson         =  +5.28      263  |   +2.22  237 |   +3.06   30 |  +27.05  190 |  Clemson
  80  Tilda Trygger             =  +5.27      237  |   +3.20   88 |   +2.07  167 |  +32.30  101 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Kathy-Emma Otto           =  +5.26      200  |   +2.34  207 |   +2.92   40 |  +36.92   53 |  Michigan St.
  82  Naomi White               =  +5.26      279  |   +3.41   68 |   +1.85  244 |  +29.37  146 |  Tennessee
  83  Savannah Swords           =  +5.25      257  |   +3.32   75 |   +1.94  215 |  +36.28   56 |  Kentucky
  84  Aaliyah Crump             =  +5.25      227  |   +2.40  193 |   +2.85   49 |  +23.24  278 |  Duke
  85  Liv McGill                =  +5.24      265  |   +3.16   95 |   +2.08  166 |  +30.33  126 |  Oklahoma St.
  86  Madison St. Rose          =  +5.21      325  |   +4.42   28 |   +0.79  788 |  +27.86  171 |  Notre Dame
  87  Addi Mack                 =  +5.19      291  |   +2.73  135 |   +2.45   88 |  +25.47  228 |  Maryland
  88  Tamar Singer              =  +5.17      399  |   +1.16  651 |   +4.01    3 |  +26.94  192 |  Butler
  89  Leila Wells               =  +5.13      316  |   +2.39  198 |   +2.74   58 |  +26.70  197 |  Virginia Tech
  90  Gisella Maul              =  +5.10      283  |   +2.84  126 |   +2.26  117 |  +26.41  209 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Alayna West               =  +5.09      300  |   +3.02  104 |   +2.07  169 |  +32.59   97 |  Alabama
  92  Elif Istanbulluoglu       =  +5.08      238  |   +2.17  248 |   +2.91   42 |  +34.60   70 |  Louisville
  93  Amarachi Kimpson          =  +5.08      328  |   +2.54  166 |   +2.54   76 |  +28.32  162 |  Miami (FL)
  94  Theryn Hallock            =  +5.08      276  |   +2.58  159 |   +2.50   80 |  +31.83  107 |  Michigan St.
  95  Kate Sears                =  +5.07      271  |   +2.83  127 |   +2.24  122 |  +28.05  167 |  Virginia Tech
  96  Jacy Abii                 =  +5.07      309  |   +2.85  122 |   +2.22  129 |  +28.00  168 |  Notre Dame
  97  Sara Sambolic             =  +5.07      138  |   +2.60  152 |   +2.47   84 |  +44.57   15 |  Michigan St.
  98  Jessie-May Hall           =  +5.06      279  |   +4.44   26 |   +0.62  939 |  +31.85  106 |  TCU
  99  Courtney Ogden            =  +5.06      194  |   +1.93  314 |   +3.12   25 |  +43.76   19 |  Michigan
 100  Libby Fandel              =  +5.05      357  |   +3.17   93 |   +1.88  228 |  +14.42  542 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  McKenna Woliczko          =  +5.05      286  |   +4.14   32 |   +0.91  693 |  +25.07  236 |  Iowa
 102  Uche Izoje                =  +5.02      321  |   +2.41  191 |   +2.62   68 |  +19.24  388 |  Syracuse
 103  Kate Harpring             =  +5.02      348  |   +2.54  167 |   +2.48   83 |  +14.46  536 |  North Carolina
 104  Shaila Nde                =  +4.99      382  |   +2.61  146 |   +2.38  101 |  +19.88  368 |  Kansas St.
 105  Rashunda Jones            =  +4.99      308  |   +2.89  117 |   +2.10  158 |  +28.40  160 |  Arizona St.
 106  Oluchi Okananwa           =  +4.99      255  |   +3.38   69 |   +1.61  325 |  +25.25  231 |  Maryland
 107  Zya Vann                  =  +4.95      227  |   +3.19   91 |   +1.77  270 |  +37.16   50 |  Texas
 108  Clara Silva               =  +4.94      316  |   +2.68  140 |   +2.26  119 |  +31.80  108 |  TCU
 109  Amari Whiting             =  +4.94      280  |   +1.73  395 |   +3.20   23 |  +24.22  255 |  Iowa
 110  Ahnay Adams               =  +4.77      319  |   +2.49  179 |   +2.29  114 |  +27.55  181 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ava Heiden                =  +4.76      276  |   +1.72  399 |   +3.04   31 |  +24.37  254 |  Iowa
 112  Laci Steele               =  +4.76      241  |   +1.31  575 |   +3.44   14 |  +24.62  246 |  Wisconsin
 113  Fadima Tall               =  +4.75      377  |   +3.47   67 |   +1.28  466 |  +11.87  643 |  Princeton
 114  Devin Coppinger           =  +4.71      279  |   +3.68   55 |   +1.03  617 |  +28.26  163 |  Washington
 115  Anovia Sheals             =  +4.70      420  |   +2.96  108 |   +1.74  286 |  +10.62  700 |  George Mason
 116  Zahirah Walton            =  +4.69      282  |   +2.34  210 |   +2.36  104 |  +19.48  379 |  West Virginia
 117  KK Bransford              =  +4.69      243  |   +2.17  247 |   +2.52   78 |  +25.08  235 |  UCLA
 118  Brihanna Crittendon       =  +4.67      170  |   +1.16  648 |   +3.52   12 |  +39.61   34 |  Texas
 119  Desiree Wooten            =  +4.66      396  |   +2.71  139 |   +1.95  208 |  +14.87  519 |  NC State
 120  Solè Williams             =  +4.63      305  |   +3.13   96 |   +1.50  366 |  +20.09  363 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Lety Vasconcelos          =  +4.62      136  |   +1.98  303 |   +2.64   66 |  +46.15   11 |  Illinois
 122  Jada Eads                 =  +4.55      249  |   +2.08  276 |   +2.47   85 |  +27.59  180 |  Tennessee
 123  Toby Fournier             =  +4.55      198  |   +2.39  199 |   +2.16  136 |  +22.40  299 |  Duke
 124  Jordan Lee                =  +4.54      313  |   +2.43  185 |   +2.11  157 |  +23.79  263 |  South Carolina
 125  Gia Cooke                 =  +4.52      318  |   +3.13   97 |   +1.39  413 |  +18.47  406 |  West Virginia
 126  Lanie Grant               =  +4.51      324  |   +3.74   51 |   +0.77  805 |  +29.84  137 |  TCU
 127  Jess-Mine Zodia           =  +4.50      184  |   +2.41  190 |   +2.08  163 |  +34.13   76 |  Miami (FL)
 128  Aniya Trent               =  +4.48      269  |   +2.32  214 |   +2.16  134 |  +26.83  194 |  Virginia Tech
 129  Timea Gardiner            =  +4.47      223  |   +2.58  154 |   +1.89  226 |  +26.60  202 |  UCLA
 130  Aaliyah Chavez            =  +4.46      283  |   +1.72  398 |   +2.74   61 |  +21.72  317 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brooklyn Meyer            =  +4.44      250  |   +3.99   38 |   +0.45 1103 |   +8.91  799 |  South Dakota St.
 132  Daniela Abies             =  +4.42      301  |   +2.58  156 |   +1.84  247 |  +18.48  405 |  St. John's (NY)
 133  Brooklyn Stewart          =  +4.41      247  |   +2.46  182 |   +1.95  206 |  +30.31  128 |  Oklahoma
 134  McKinna Brackens          =  +4.39      288  |   +3.22   87 |   +1.17  537 |  +27.78  173 |  Arizona St.
 135  Karlee White              =  +4.38      386  |   +3.32   76 |   +1.06  592 |   +8.31  827 |  Harvard
 136  Lena Girardi              =  +4.37      292  |   +3.04  102 |   +1.34  441 |  +21.53  326 |  Utah
 137  Sienna Harvey             =  +4.37      343  |   +2.14  260 |   +2.24  126 |  +19.61  375 |  Iowa St.
 138  Aaliyah Moore             =  +4.33      209  |   +2.16  249 |   +2.16  135 |  +30.04  134 |  Tennessee
 139  Lara Somfai               =  +4.32      293  |   +2.35  205 |   +1.97  200 |  +32.57   99 |  TCU
 140  Mykelle Richards          =  +4.29      183  |   +1.33  567 |   +2.96   35 |  +37.05   51 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Blanca Quinonez           =  +4.29      259  |   +1.18  635 |   +3.10   27 |  +13.32  583 |  UConn
 142  Maddi Stewart             =  +4.26      150  |   +1.32  573 |   +2.94   38 |  +41.53   28 |  Nebraska
 143  Zakiya Stephenson         =  +4.23      316  |   +1.47  502 |   +2.76   55 |  +14.23  547 |  James Madison
 144  Taissa Queiroz            =  +4.23      228  |   +1.67  425 |   +2.56   74 |  +20.19  361 |  North Carolina
 145  Reese Beaty               =  +4.21      303  |   +2.51  175 |   +1.70  298 |  +23.28  274 |  Mississippi St.
 146  Reese Ross                =  +4.21      305  |   +2.27  224 |   +1.94  214 |  +34.04   79 |  Baylor
 147  Allison Weidner           =  +4.20      199  |   +2.07  283 |   +2.13  148 |  +35.37   61 |  Nebraska
 148  Ashlyn Watkins            =  +4.18      213  |   +2.32  213 |   +1.86  241 |  +26.91  193 |  South Carolina
 149  Mia Woolfolk              =  +4.15      315  |   +2.09  275 |   +2.06  173 |  +29.39  144 |  Vanderbilt
 150  Alicia Tournebize         =  +4.14      108  |   +1.64  434 |   +2.50   81 |  +42.22   25 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jada Richard              =  +4.14      278  |   +1.79  375 |   +2.35  105 |  +23.30  273 |  Ole Miss
 152  Chloe Briggs              =  +4.13      319  |   +2.14  259 |   +2.00  193 |  +14.46  538 |  California Baptist
 153  Brinley Cannon            =  +4.13      298  |   +2.42  186 |   +1.71  296 |  +20.52  355 |  BYU
 154  Sara Okeke                =  +4.12      223  |   +3.90   44 |   +0.22 1313 |  +33.87   81 |  Southern California
 155  Lucia Yenes               =  +4.11      210  |   +2.87  119 |   +1.24  493 |  +19.29  385 |  San Francisco
 156  Adriana Díaz              =  +4.09      172  |   +3.93   43 |   +0.16 1383 |  +28.82  152 |  Ohio St.
 157  Maddie Webber             =  +4.08      189  |   +2.92  114 |   +1.15  549 |  +37.04   52 |  Illinois
 158  Taylor Feldman            =  +4.08      158  |   +2.13  263 |   +1.95  211 |  +25.58  224 |  High Point
 159  Camille Williams          =  +4.07      110  |   +3.09   99 |   +0.98  642 |  +48.50    8 |  TCU
 160  Aaliyah Guyton            =  +4.07      210  |   +3.37   71 |   +0.69  861 |  +35.71   59 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Kailey Woolston           =  +4.06      324  |   +2.00  300 |   +2.06  174 |  +19.56  377 |  BYU
 162  Rylie Theuerkauf          =  +4.04      268  |   +2.26  227 |   +1.78  265 |  +29.55  140 |  Tennessee
 163  Meredith Venner           =  +4.04      171  |   +2.94  111 |   +1.10  570 |  +37.83   44 |  Pittsburgh
 164  Skye Belker               =  +4.04      372  |   +1.48  498 |   +2.56   72 |  +11.33  662 |  Princeton
 165  Saniya Jackson            =  +4.04      337  |   +1.91  328 |   +2.13  144 |  +26.07  215 |  Butler
 166  Edina Strausz             =  +4.04      252  |   +1.92  322 |   +2.12  154 |  +24.54  247 |  Tulane
 167  Naomi Jones               =  +4.03      243  |   +2.58  158 |   +1.45  389 |  +28.98  149 |  Alabama
 168  Kennedy Simpson           =  +4.01      169  |   +2.15  253 |   +1.86  240 |  +34.06   77 |  Tulane
 169  Laila Hull                =  +4.01      211  |   +2.05  286 |   +1.96  205 |  +20.18  362 |  North Carolina
 170  Elodie Lutbert            =  +4.01      279  |   +2.93  113 |   +1.08  586 |  +24.69  245 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Madison Greene            =  +4.01      248  |   +1.92  319 |   +2.08  165 |  +31.12  114 |  Vanderbilt
 172  Judit Valero              =  +4.00      331  |   +1.05  718 |   +2.96   36 |  +27.25  184 |  Butler
 173  Maya Makalusky            =  +3.98      254  |   +2.54  168 |   +1.44  392 |  +28.34  161 |  Indiana
 174  Meredith Mayes            =  +3.98      154  |   +2.39  197 |   +1.59  328 |  +24.73  244 |  Abilene Christian
 175  Malia Samuels             =  +3.96      332  |   +2.13  261 |   +1.83  248 |  +23.41  269 |  Indiana
 176  Taliah Scott              =  +3.96      356  |   +3.20   89 |   +0.77  803 |  +30.30  130 |  Baylor
 177  Ace Austin                =  +3.96      394  |   +2.66  141 |   +1.30  458 |  +25.62  222 |  Alabama
 178  Tori Oehrlein             =  +3.96      197  |   +3.54   65 |   +0.42 1144 |  +27.68  177 |  Minnesota
 179  Alana Obianozie           =  +3.96      256  |   +1.88  336 |   +2.07  168 |  +21.16  338 |  Louisiana Tech
 180  Taryn Barbot              =  +3.94      339  |   +2.72  136 |   +1.22  508 |  +27.16  186 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Chyra Evans               =  +3.94      257  |   +2.31  216 |   +1.63  320 |  +21.79  312 |  Utah
 182  Kiyomi McMiller           =  +3.94      283  |   +2.39  196 |   +1.55  346 |  +12.64  612 |  Florida
 183  Tjasa Turnsek             =  +3.93      306  |   +1.88  337 |   +2.05  178 |  +19.99  366 |  Iowa St.
 184  Julia Scott               =  +3.91      150  |   +2.05  287 |   +1.87  238 |  +33.20   90 |  Clemson
 185  Alexia Weaver             =  +3.91      308  |   +1.93  318 |   +1.99  195 |  +17.67  435 |  Louisiana Tech
 186  Marta Llompart            =  +3.89      343  |   +2.52  174 |   +1.38  421 |  +21.72  318 |  Houston
 187  Tianna Chambers           =  +3.88      285  |   +2.12  271 |   +1.77  269 |  +29.53  141 |  Alabama
 188  Qadence Samuels           =  +3.88      359  |   +3.02  105 |   +0.86  733 |  +13.48  576 |  NC State
 189  Lola Lampley              =  +3.88      187  |   +1.77  383 |   +2.12  155 |  +43.81   18 |  LSU
 190  Delaney Thomas            =  +3.88      195  |   +1.78  377 |   +2.10  159 |  +21.55  325 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Nunu Agara                =  +3.87      253  |   +1.68  422 |   +2.20  130 |  +23.25  276 |  Maryland
 192  Janeya Grant              =  +3.86      285  |   +1.34  559 |   +2.52   77 |  +18.44  408 |  St. John's (NY)
 193  Cearah Parchment          =  +3.86      166  |   +2.50  176 |   +1.35  434 |  +38.31   40 |  Illinois
 194  Me'Arah O'Neal            =  +3.83      242  |   +1.43  517 |   +2.40   96 |  +37.26   49 |  Kentucky
 195  Nene Ndiaye               =  +3.82      333  |   +2.84  125 |   +0.98  644 |  +23.20  281 |  Oklahoma St.
 196  Jana Sallman              =  +3.81      217  |   +1.87  342 |   +1.95  212 |  +14.88  518 |  Grand Canyon
 197  Rainey Welson             =  +3.81      198  |   +1.35  553 |   +2.46   87 |  +27.69  176 |  Maryland
 198  Khamil Pierre             =  +3.80      367  |   +2.80  129 |   +1.00  634 |  +13.86  561 |  NC State
 199  Natalie Potts             =  +3.80      205  |   +2.35  206 |   +1.45  387 |  +34.03   80 |  Nebraska
 200  Ashlyn Koupal             =  +3.79      205  |   +2.56  164 |   +1.24  494 |  +33.32   89 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Mackenzie Nelson          =  +3.79      334  |   +0.23 1303 |   +3.56   10 |  +20.71  347 |  Clemson
 202  Jordan Marshall           =  +3.79      284  |   +1.21  624 |   +2.58   71 |  +19.16  390 |  Louisiana Tech
 203  Isimenme Ozzy-Momodu      =  +3.78      196  |   +2.53  171 |   +1.25  485 |  +29.39  145 |  Oklahoma
 204  Taryn Sides               =  +3.77      425  |   +1.01  743 |   +2.77   54 |  +17.13  454 |  Kansas St.
 205  Vernell Atamah            =  +3.77      193  |   +2.00  299 |   +1.77  267 |  +37.68   46 |  Vanderbilt
 206  Giselle Janowski          =  +3.77      196  |   +1.53  470 |   +2.24  125 |  +22.87  290 |  Wisconsin
 207  Audi Crooks               =  +3.76      296  |   +2.60  150 |   +1.16  543 |  +24.47  250 |  Oklahoma St.
 208  Madison Francis           =  +3.75      281  |   +2.77  132 |   +0.98  646 |  +22.88  289 |  Mississippi St.
 209  Alex-Anne Bessette        =  +3.72      218  |   +2.86  120 |   +0.86  731 |  +22.37  302 |  Iowa St.
 210  Ryann Bennett             =  +3.72      186  |   +2.99  107 |   +0.73  838 |  +31.22  112 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ashley Sofilkanich        =  +3.70      166  |   +1.91  327 |   +1.80  261 |  +43.04   24 |  Michigan
 212  Autumn Fleary             =  +3.70      210  |   +1.89  332 |   +1.81  256 |  +19.46  380 |  Duke
 213  Avary Cain                =  +3.70      308  |   +3.07  100 |   +0.63  927 |  +18.02  423 |  Oregon
 214  Melissa Guillet           =  +3.69      221  |   +2.94  110 |   +0.75  816 |  +24.47  251 |  Mississippi St.
 215  Lizzy Spaight             =  +3.69      133  |   +1.93  315 |   +1.76  273 |  +39.97   32 |  Texas
 216  Natalie Kussow            =  +3.68      319  |   +2.88  118 |   +0.80  784 |  +21.82  311 |  Minnesota
 217  Kymora Johnson            =  +3.68      386  |   +3.56   62 |   +0.12 1432 |  +11.62  653 |  Virginia
 218  Sophia Vital              =  +3.67      337  |   +2.13  262 |   +1.54  349 |  +11.81  644 |  Rhode Island
 219  Trinity Jones             =  +3.67      227  |   +1.68  417 |   +1.98  198 |  +22.88  288 |  Maryland
 220  Bella Hines               =  +3.66      236  |   +2.18  245 |   +1.48  378 |  +33.08   91 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Ava Watson                =  +3.64      290  |   +1.49  491 |   +2.15  139 |  +19.70  374 |  Ohio St.
 222  Mara Braun                =  +3.64      326  |   +2.56  161 |   +1.08  582 |  +21.33  330 |  Minnesota
 223  Mary Moses Amaniyo        =  +3.63      225  |   +1.18  637 |   +2.45   89 |  +13.83  562 |  UTEP
 224  Ari Long                  =  +3.63      368  |   +2.56  160 |   +1.07  590 |  +15.75  494 |  Oregon
 225  Kennedy Fauntleroy        =  +3.63      290  |   +2.78  131 |   +0.85  743 |  +25.29  230 |  Tennessee
 226  Kennedy Sanders           =  +3.62      236  |   +1.77  380 |   +1.84  245 |  +18.79  398 |  Colorado
 227  Achol Akot                =  +3.61      269  |   +2.02  294 |   +1.59  327 |  +14.72  526 |  North Carolina
 228  Ruby Whitehorn            =  +3.61      281  |   +1.82  361 |   +1.79  262 |  +26.64  200 |  Arizona St.
 229  Olivia Hutcherson         =  +3.59      336  |   +1.30  579 |   +2.29  115 |   +9.84  743 |  Princeton
 230  Diawna Carter-Hartley     =  +3.59      233  |   +2.60  151 |   +0.99  637 |  +14.39  544 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Nikki Kerstein            =  +3.59      173  |   +1.52  475 |   +2.06  172 |  +27.90  170 |  Wisconsin
 232  Divine Tumba              =  +3.57      174  |   +2.07  282 |   +1.50  368 |  +23.15  282 |  West Virginia
 233  Jordan Speiser            =  +3.56      316  |   +2.19  240 |   +1.37  426 |  +23.44  268 |  Oklahoma
 234  Leah Macy                 =  +3.56      350  |   +2.00  301 |   +1.56  339 |  +23.35  271 |  Notre Dame
 235  Filipa Barros             =  +3.55      309  |   +2.31  215 |   +1.24  488 |  +18.29  415 |  Utah
 236  Kenzie Hare               =  +3.55      357  |   +2.29  219 |   +1.27  475 |  +22.05  308 |  Indiana
 237  Nevaeh Jackson            =  +3.55      373  |   +1.52  479 |   +2.04  180 |  +25.18  232 |  Butler
 238  Shawnee Nordstrom         =  +3.55      281  |   +2.36  202 |   +1.19  521 |  +12.74  608 |  LMU (CA)
 239  Trista Fayta              =  +3.54      316  |   +2.33  211 |   +1.21  510 |  +18.37  413 |  Illinois St.
 240  Kylie Torrence            =  +3.53      243  |   +1.31  576 |   +2.22  128 |  +30.41  124 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Emilee Fox                =  +3.53      245  |   +3.70   54 |   -0.17 1762 |   +7.70  866 |  South Dakota St.
 242  Claire O'Connor           =  +3.52      176  |   +1.94  312 |   +1.57  333 |  +22.73  295 |  Colorado
 243  Anna Minaeva              =  +3.52      199  |   +2.00  297 |   +1.52  359 |  +42.03   26 |  LSU
 244  Olivia Vukosa             =  +3.51      168  |   +0.77  890 |   +2.74   60 |  +16.77  464 |  UConn
 245  Laia Conesa               =  +3.49      262  |   +2.63  145 |   +0.86  734 |  +20.05  365 |  Utah
 246  Mia Pauldo                =  +3.48      444  |   +2.90  116 |   +0.59  972 |  +18.40  410 |  Rutgers
 247  Kennedy Cambridge         =  +3.48      314  |   +0.49 1101 |   +2.99   34 |  +19.29  384 |  Ohio St.
 248  Ja'Mia Harris             =  +3.47      276  |   +1.17  640 |   +2.30  112 |  +14.64  533 |  Auburn
 249  Claire Johnson            =  +3.44      250  |   +1.90  331 |   +1.55  347 |  +14.71  527 |  Murray St.
 250  Carys Baker               =  +3.44      265  |   +1.87  341 |   +1.57  336 |  +30.44  121 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jade Weathersby           =  +3.44      205  |   +2.05  285 |   +1.38  415 |  +13.35  582 |  Florida
 252  Hilke Feldrappe           =  +3.43      325  |   +0.69  951 |   +2.74   59 |   +9.24  781 |  Columbia
 253  Erin Woodson              =  +3.43      214  |   +2.58  157 |   +0.85  740 |  +17.54  437 |  Abilene Christian
 254  Addison Baxter            =  +3.41      246  |   +0.97  758 |   +2.44   90 |  +19.17  389 |  Miami (OH)
 255  Kennedy Klick             =  +3.41      160  |   +2.52  172 |   +0.89  709 |  +28.05  166 |  Minnesota
 256  Anaya Hardy               =  +3.41      280  |   +1.39  528 |   +2.02  187 |  +24.76  241 |  Notre Dame
 257  Amori Jarrett             =  +3.40      215  |   +1.65  432 |   +1.75  276 |  +15.50  503 |  Rhode Island
 258  Sofia Ceppellotti         =  +3.40      318  |   +2.08  281 |   +1.32  451 |  +23.38  270 |  Texas St.
 259  Rusne Augustinaite        =  +3.38      236  |   +1.36  548 |   +2.02  185 |  +23.68  265 |  Clemson
 260  Meeyah Green              =  +3.37      151  |   +1.86  344 |   +1.51  360 |  +30.02  135 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Macie Phifer              =  +3.37      222  |   +1.24  611 |   +2.13  150 |  +21.58  324 |  Mississippi St.
 262  Bri McDaniel              =  +3.35      218  |   +1.98  304 |   +1.37  425 |  +18.37  412 |  Maryland
 263  Kennadi Williams          =  +3.33      198  |   +0.84  839 |   +2.49   82 |  +32.21  102 |  Nebraska
 264  Lulu Twidale              =  +3.33      330  |   +2.10  273 |   +1.22  502 |  +20.62  351 |  California
 265  Kalysta Martin            =  +3.33      169  |   +1.64  435 |   +1.68  306 |  +14.26  546 |  North Texas
 266  Jessica Peterson          =  +3.32      281  |   +0.91  792 |   +2.41   93 |  +14.22  548 |  Auburn
 267  Kennedie Shuler           =  +3.32      294  |   +2.41  188 |   +0.91  695 |   +7.91  854 |  Oregon St.
 268  Danyella Mporokoso        =  +3.32      281  |   +3.55   63 |   -0.23 1819 |  +18.92  397 |  Illinois St.
 269  Ehis Etute                =  +3.32      349  |   +3.65   57 |   -0.33 1935 |  +15.99  488 |  Oregon
 270  Gina Garcia               =  +3.32      375  |   +2.34  208 |   +0.98  647 |  +17.12  455 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Tzoana Tampakou           =  +3.32      218  |   +1.31  574 |   +2.00  192 |  +21.71  319 |  Kansas St.
 272  Tatum Greene              =  +3.31      256  |   +1.44  513 |   +1.88  233 |  +20.62  352 |  Florida St.
 273  Ambrosia Cole             =  +3.30      328  |   +0.94  774 |   +2.37  102 |  +15.98  489 |  Texas Tech
 274  Keanna Salave'a           =  +3.30      194  |   +1.17  642 |   +2.13  145 |  +20.57  354 |  Idaho
 275  Savannah Catalon          =  +3.29      408  |   +1.16  646 |   +2.13  149 |   +3.69 1163 |  Seton Hall
 276  Lainie Douglas            =  +3.28      245  |   +1.69  413 |   +1.59  329 |  +12.14  630 |  Missouri St.
 277  Nuria Jurjo               =  +3.28      214  |   +1.36  549 |   +1.92  220 |  +21.96  309 |  Miami (OH)
 278  Ruby Perkins              =  +3.28      317  |   +1.10  674 |   +2.17  132 |  +21.04  341 |  California
 279  Ellie Muller              =  +3.27      215  |   +3.17   94 |   +0.11 1457 |  +17.11  456 |  Missouri
 280  Madison Morson            =  +3.27      210  |   +1.30  584 |   +1.97  201 |  +26.59  203 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Nya Smith                 =  +3.25      335  |   +1.78  378 |   +1.47  380 |  +16.16  479 |  Georgia
 282  Ella Uriarte              =  +3.25      249  |   +1.70  408 |   +1.55  344 |  +17.52  440 |  Idaho
 283  Fatou Diakite             =  +3.25      273  |   +2.59  153 |   +0.65  902 |  +15.01  512 |  South Fla.
 284  Brooke Quarles-Daniels    =  +3.25       86  |   +1.37  542 |   +1.87  234 |  +40.43   30 |  South Carolina
 285  Elsa Lemmilä              =  +3.24      253  |   +0.40 1172 |   +2.84   51 |  +20.44  356 |  Ohio St.
 286  Jacy Weisbrod             =  +3.22      118  |   +1.29  588 |   +1.93  218 |  +32.62   96 |  Butler
 287  Gianna Corbitt            =  +3.22      234  |   +1.50  490 |   +1.72  293 |  +26.58  205 |  Miami (FL)
 288  Meghan Andersen           =  +3.21      289  |   +1.67  423 |   +1.53  352 |  +10.52  707 |  Fairfield
 289  Ayanna-Sarai Darrington   =  +3.20      165  |   +1.93  313 |   +1.27  472 |  +30.20  131 |  Arizona St.
 290  Katie Collins             =  +3.19      311  |   +2.64  144 |   +0.55  998 |  +10.29  715 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Keziah Lofton             =  +3.18       99  |   +1.06  710 |   +2.12  152 |  +46.55   10 |  Oklahoma
 292  Ny'Ceara Pryor            =  +3.17      348  |   +1.80  367 |   +1.37  424 |  +14.98  514 |  St. John's (NY)
 293  Hope Hassmann             =  +3.17      246  |   +2.22  236 |   +0.96  657 |  +17.41  443 |  Idaho
 294  Mecailin Marshall         =  +3.17      219  |   +1.38  530 |   +1.79  264 |  +18.10  420 |  Colorado
 295  Macie Arzner              =  +3.15      174  |   +1.68  420 |   +1.47  381 |  +30.68  119 |  Pittsburgh
 296  Rachel Thatcher           =  +3.14      315  |   +2.19  241 |   +0.95  659 |  +10.53  706 |  Penn
 297  Olivia Jones              =  +3.14      378  |   +2.39  195 |   +0.75  822 |   +6.99  917 |  Harvard
 298  Shania James              =  +3.13      326  |   +1.00  747 |   +2.13  143 |  +10.92  686 |  SMU
 299  Adaline Sheplee           =  +3.12      286  |   +2.45  183 |   +0.68  877 |  +16.98  461 |  Wisconsin
 300  Fliss Henderson           =  +3.12      295  |   +1.54  463 |   +1.58  331 |   +7.62  873 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Cali Smallwood            =  +3.12      165  |   +2.65  142 |   +0.47 1087 |  +27.22  185 |  Mississippi St.
 302  Logan Nissley             =  +3.12      144  |   +2.23  231 |   +0.89  713 |  +31.73  109 |  Nebraska
 303  Jasmine Brown-Hagger      =  +3.11      192  |   +2.29  218 |   +0.82  765 |  +34.47   74 |  Illinois
 304  Kelsey Joens              =  +3.11      310  |   +1.54  459 |   +1.56  338 |   +4.64 1088 |  Villanova
 305  Hannah Chicken            =  +3.10      273  |   +1.21  625 |   +1.90  224 |  +18.46  407 |  Illinois St.
 306  Saniyah Craig             =  +3.10      293  |   +1.85  346 |   +1.24  490 |  +11.12  675 |  Temple
 307  Fatmata Janneh            =  +3.09      244  |   +2.18  246 |   +0.91  690 |  +26.28  213 |  Tennessee
 308  Pania Davis               =  +3.08      117  |   +2.27  225 |   +0.81  771 |  +36.64   54 |  Southern California
 309  Erica Gribble             =  +3.07       92  |   +2.22  235 |   +0.85  741 |  +33.40   87 |  Virginia
 310  Shannon Dowell            =  +3.07      281  |   +1.88  339 |   +1.19  513 |  +20.37  358 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jana El Alfy              =  +3.06      129  |   +1.30  583 |   +1.76  275 |  +21.18  337 |  UConn
 312  Milan Brown               =  +3.04      320  |   +0.11 1414 |   +2.93   39 |  +15.11  510 |  Georgia
 313  Albina Syla               =  +3.02      211  |   +1.75  392 |   +1.28  467 |  +25.61  223 |  California
 314  Taylor Barbot             =  +3.02      297  |   +2.30  217 |   +0.73  839 |  +26.66  199 |  Pittsburgh
 315  Mya Babbitt               =  +3.02      259  |   +2.26  226 |   +0.75  814 |  +19.84  370 |  Iowa St.
 316  Ariyana Cradle            =  +3.02      198  |   +1.29  586 |   +1.72  291 |  +28.57  156 |  Louisville
 317  Cassie Gallagher          =  +3.01      288  |   +2.25  229 |   +0.76  813 |   +5.45 1022 |  Marshall
 318  Anya McKenzie             =  +3.00      159  |   +1.82  363 |   +1.18  526 |  +19.39  382 |  New Hampshire
 319  Isi Etute                 =  +2.98      199  |   +1.79  370 |   +1.19  520 |  +30.72  118 |  Texas
 320  Nevaeh Thomas             =  +2.98      319  |   +2.08  279 |   +0.90  697 |  +16.67  467 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Arisa Ihara               =  +2.98      298  |   +2.32  212 |   +0.66  901 |  +16.52  469 |  Richmond
 322  Clare Coyle               =  +2.98      328  |   +1.23  617 |   +1.74  280 |  +13.15  589 |  Furman
 323  Lay Fantroy               =  +2.96      270  |   +1.16  647 |   +1.80  260 |  +23.23  279 |  Texas St.
 324  Lili Krasovec             =  +2.94      284  |   +0.80  872 |   +2.14  141 |  +25.68  221 |  Butler
 325  Samantha Voll             =  +2.94      195  |   +1.45  509 |   +1.49  371 |  +10.41  711 |  St. Thomas (MN)
 326  Stailee Heard             =  +2.93      340  |   +2.38  200 |   +0.55 1001 |  +21.19  336 |  Oklahoma St.
 327  Zennia Thomas             =  +2.93      243  |   +2.25  230 |   +0.68  868 |  +23.24  277 |  Rutgers
 328  Addison Deal              =  +2.93      295  |   +3.19   90 |   -0.27 1864 |  +17.37  445 |  Wisconsin
 329  Anete Adler               =  +2.93      106  |   +1.91  326 |   +1.02  624 |  +27.08  189 |  Colorado
 330  Zoe Borter                =  +2.91      246  |   +1.21  623 |   +1.70  299 |  +14.03  553 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Madalena Amaro            =  +2.91      292  |   +0.62 1005 |   +2.29  113 |  +11.93  639 |  Monmouth
 332  Ky'She Lunan              =  +2.91      298  |   +0.97  757 |   +1.93  217 |  +15.25  507 |  NC State
 333  Marya Boiko               =  +2.90      108  |   +1.13  658 |   +1.77  268 |  +35.24   63 |  Maryland
 334  Aiyana Mitchell           =  +2.90      223  |   +1.51  485 |   +1.39  412 |  +28.17  165 |  Vanderbilt
 335  Shay Bollin               =  +2.90      200  |   +1.64  436 |   +1.26  481 |  +21.11  339 |  Wisconsin
 336  Josephine Fontana         =  +2.89      264  |   +1.79  372 |   +1.10  574 |  +18.08  421 |  Richmond
 337  Amber Tretter             =  +2.89      196  |   +0.91  796 |   +1.99  194 |  +22.29  303 |  Miami (OH)
 338  Kaylah Turner             =  +2.89      303  |   +2.76  133 |   +0.13 1430 |  +10.02  728 |  Temple
 339  Milena Lund               =  +2.88      151  |   +1.83  354 |   +1.05  610 |  +19.15  391 |  UMass Lowell
 340  Rhyan Mogel               =  +2.87      217  |   +1.02  739 |   +1.86  243 |  +15.99  487 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Katie Fiso                =  +2.87      407  |   +3.87   46 |   -1.01 2542 |  +13.62  573 |  Oregon
 342  Mailien Rolf              =  +2.86      306  |   +1.63  439 |   +1.24  496 |  +10.61  702 |  SMU
 343  Jill Jekot                =  +2.86      263  |   +2.14  256 |   +0.72  844 |   +1.81 1323 |  Saint Joseph's
 344  Phoenix Stotijn           =  +2.86      259  |   +1.05  716 |   +1.81  255 |  +14.68  530 |  Auburn
 345  Ciara Byars               =  +2.86       84  |   +1.44  512 |   +1.42  400 |  +47.38    9 |  Michigan
 346  Zoe Best                  =  +2.85      277  |   +0.97  759 |   +1.88  229 |   +4.10 1135 |  Charlotte
 347  Gigi Bower                =  +2.85      123  |   +1.55  457 |   +1.30  457 |  +13.93  557 |  Ohio
 348  Taylor Barnes             =  +2.85      320  |   +1.59  446 |   +1.27  474 |  +20.65  350 |  California
 349  Jacey Boesel              =  +2.84      174  |   +1.29  585 |   +1.55  343 |  +19.24  387 |  Idaho
 350  Nevaeh Foster             =  +2.83      276  |   +1.50  489 |   +1.33  446 |  +11.18  673 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  EJ Bender                 =  +2.83      168  |   +2.78  130 |   +0.05 1516 |   +9.12  788 |  Villanova
 352  Khady Leye                =  +2.83      287  |   +3.80   49 |   -0.96 2510 |  +12.83  605 |  NC State
 353  Savannah Henderson        =  +2.83      254  |   +2.65  143 |   +0.18 1364 |  +19.51  378 |  Florida St.
 354  Aga Makurat               =  +2.81      320  |   +1.84  353 |   +0.98  643 |  +16.47  470 |  Florida St.
 355  Kyndal Walker             =  +2.80      143  |   +1.49  495 |   +1.32  452 |   +6.41  954 |  Georgia Tech
 356  Lauren Olsen              =  +2.80      294  |   +2.91  115 |   -0.11 1695 |  +11.56  654 |  California Baptist
 357  Grace McCallop            =  +2.79      199  |   +0.84  834 |   +1.95  210 |  +21.64  322 |  Arkansas
 358  Mafalda Monteiro          =  +2.78      174  |   +0.80  873 |   +1.98  197 |  +13.01  595 |  Bowling Green
 359  Emma Broliron             =  +2.77      145  |   +0.71  936 |   +2.07  170 |  +29.48  143 |  Michigan St.
 360  Lola Donez                =  +2.77      217  |   +0.81  868 |   +1.97  203 |  +16.10  481 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Saniya Burks              =  +2.77      313  |   +1.68  416 |   +1.08  578 |  +22.20  305 |  Texas St.
 362  Candy Edokpaigbe          =  +2.76      317  |   +1.06  711 |   +1.71  297 |  +11.91  642 |  San Francisco
 363  Delaney Gibb              =  +2.76      298  |   +2.12  268 |   +0.64  917 |  +18.57  402 |  BYU
 364  Natassja Kolff            =  +2.76       83  |   +1.07  695 |   +1.69  303 |  +39.14   37 |  Rutgers
 365  Adeang Ring               =  +2.76      173  |   +1.69  414 |   +1.07  588 |  +15.86  490 |  Virginia
 366  Journey Houston           =  +2.76      209  |   +2.15  250 |   +0.60  951 |  +20.33  359 |  Iowa
 367  Maya Foz                  =  +2.76      267  |   +1.52  474 |   +1.23  498 |   +9.41  771 |  Grand Canyon
 368  Emily Fisher              =  +2.74      150  |   +0.71  934 |   +2.03  183 |  +31.29  111 |  Nebraska
 369  Halle Vice                =  +2.73       98  |   +1.24  606 |   +1.49  374 |  +25.92  216 |  Marquette
 370  Aneisha Scott             =  +2.73      350  |   +2.52  173 |   +0.21 1337 |  +14.64  532 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Aurora Sørbye             =  +2.69      287  |   +2.42  187 |   +0.27 1264 |  +13.67  570 |  Wake Forest
 372  Natasa Tausova            =  +2.69      172  |   +1.88  338 |   +0.81  772 |  +17.16  453 |  San Francisco
 373  Laura Williams            =  +2.69      154  |   +0.86  825 |   +1.82  250 |  +27.73  175 |  Southern California
 374  Lilly Williams            =  +2.68      116  |   +1.63  438 |   +1.05  608 |  +33.84   82 |  Michigan St.
 375  Bree Robinson             =  +2.68      365  |   +0.56 1054 |   +2.13  151 |   +9.79  747 |  James Madison
 376  Mary Ashley Stevenson     =  +2.68      298  |   +0.93  779 |   +1.75  278 |   +8.22  834 |  Columbia
 377  Evalyse Cole              =  +2.68      259  |   +0.61 1008 |   +2.06  171 |   +5.21 1045 |  Toledo
 378  Kassie Ingram             =  +2.68      235  |   +0.72  926 |   +1.95  207 |   +7.47  883 |  Marshall
 379  Camdyn Nelson             =  +2.68      337  |   +2.40  192 |   +0.28 1260 |   +6.31  962 |  Northwestern
 380  Addison Bjorn             =  +2.67      160  |   +2.55  165 |   +0.12 1439 |  +32.70   94 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Zoey Ward                 =  +2.67      420  |   +2.15  254 |   +0.52 1025 |   +8.57  817 |  DePaul
 382  Lourdes Da Silva Costa    =  +2.66      339  |   +0.80  870 |   +1.86  242 |   +9.21  783 |  George Mason
 383  Ellie Brueggemann         =  +2.66      174  |   +3.18   92 |   -0.52 2117 |  +24.20  259 |  Oklahoma St.
 384  Jasmine Bascoe            =  +2.66      401  |   +2.14  258 |   +0.52 1028 |   +2.91 1228 |  Villanova
 385  Maysen Hill               =  +2.66      240  |   +2.08  277 |   +0.58  984 |  +28.57  157 |  Pittsburgh
 386  Sydney Benally            =  +2.66      288  |   +1.30  582 |   +1.36  430 |  +18.42  409 |  BYU
 387  Jocelyn Faison            =  +2.65      180  |   +0.83  846 |   +1.82  252 |  +21.01  343 |  Iowa
 388  Jhai Johnson              =  +2.65      192  |   +1.27  597 |   +1.38  418 |  +30.41  123 |  Vanderbilt
 389  Aaliyah Roberson          =  +2.65      277  |   +2.53  170 |   +0.12 1445 |  +26.29  212 |  Alabama
 390  Zawadi Ogot               =  +2.64      183  |   +0.91  782 |   +1.73  288 |  +17.53  439 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Sitaya Fagan              =  +2.64      149  |   +2.15  251 |   +0.49 1064 |  +32.47  100 |  Southern California
 392  Lainey Spear              =  +2.64      180  |   +1.65  431 |   +0.99  639 |  +17.40  444 |  Portland
 393  Reychel Douglas           =  +2.63      142  |   +0.91  795 |   +1.73  290 |  +22.72  296 |  Rice
 394  Tori Schlagel             =  +2.63      263  |   +1.21  619 |   +1.42  398 |   +9.91  735 |  South Dakota
 395  Kaniya Boyd               =  +2.63      277  |   +0.94  773 |   +1.69  301 |  +14.80  523 |  Texas A&M
 396  Addison Harris            =  +2.63      158  |   -0.07 1585 |   +2.70   64 |   +7.25  901 |  Montana St.
 397  Mariam Traore             =  +2.63      121  |   +2.18  244 |   +0.45 1102 |  +26.46  208 |  BYU
 398  Brynn McGaughy            =  +2.63      242  |   +1.82  362 |   +0.81  770 |  +25.82  217 |  Washington
 399  Cyanne Coe                =  +2.63      222  |   +0.82  849 |   +1.80  259 |  +11.92  641 |  Fairfield
 400  Maddyn Greenway           =  +2.62      172  |   +1.33  565 |   +1.29  462 |  +35.29   62 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Sophie Burrows            =  +2.62      208  |   +2.99  106 |   -0.37 1984 |  +16.55  468 |  North Carolina
 402  Jayda Brown               =  +2.62      211  |   -0.04 1561 |   +2.66   65 |  +24.87  239 |  Tulane
 403  Charnelle Hoof            =  +2.61      232  |   +0.52 1080 |   +2.09  161 |   +4.80 1076 |  Nicholls
 404  LA Sneed                  =  +2.61      206  |   +2.71  137 |   -0.10 1676 |  +26.96  191 |  Oklahoma St.
 405  Dakota Howard             =  +2.61      220  |   +0.45 1127 |   +2.16  137 |  +17.69  431 |  Georgia
 406  Grace Ezebilo             =  +2.61      365  |   +0.74  913 |   +1.87  235 |   +8.25  830 |  SMU
 407  Brooke Coffey             =  +2.61      103  |   +0.49 1098 |   +2.11  156 |  +41.68   27 |  Alabama
 408  Olivia Jones              =  +2.60      315  |   +1.68  419 |   +0.92  675 |  +25.05  237 |  Vanderbilt
 409  Bonnie Deas               =  +2.60      186  |   +0.63 1000 |   +1.98  199 |  +21.24  335 |  UCLA
 410  Mataya Gayle              =  +2.60      308  |   +2.61  147 |   -0.01 1587 |   +9.01  795 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Destiny Agubata           =  +2.60      344  |   +2.61  148 |   -0.01 1586 |   +7.44  885 |  Georgetown
 412  Kambree Taylor            =  +2.59      217  |   +1.19  632 |   +1.40  409 |  +18.98  393 |  BYU
 413  Blessing Adebanjo         =  +2.59      173  |   +0.19 1329 |   +2.40   99 |  +19.85  369 |  Georgia
 414  Saniyah King              =  +2.59      287  |   +0.12 1400 |   +2.47   86 |   +5.01 1057 |  Seton Hall
 415  Clarence Djuela           =  +2.59      100  |   +0.75  903 |   +1.84  246 |  +25.17  234 |  Georgetown
 416  Riley Makalusky           =  +2.58      168  |   +1.44  511 |   +1.14  557 |  +26.14  214 |  Tennessee
 417  Niamya Holloway           =  +2.58      210  |   +0.18 1339 |   +2.40   98 |   +8.89  801 |  Creighton
 418  Ines Goryanova            =  +2.57      169  |   +1.97  309 |   +0.60  957 |  +34.76   69 |  Baylor
 419  Ahrray Young              =  +2.56      201  |   +0.83  840 |   +1.73  289 |   +9.62  759 |  UC Irvine
 420  Alisa Williams            =  +2.56      182  |   +1.71  406 |   +0.85  739 |  +24.40  253 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Maggie Mendelson          =  +2.56      240  |   -0.03 1547 |   +2.58   70 |   +7.25  902 |  Pepperdine
 422  Sophie Glancey            =  +2.55      276  |   +2.74  134 |   -0.19 1776 |   +9.84  742 |  Santa Clara
 423  Ja'Kyah Smith             =  +2.55      248  |   +0.75  901 |   +1.80  258 |  +22.82  291 |  Tulane
 424  Aliyahna Morris           =  +2.55      285  |   +1.59  445 |   +0.96  653 |   +6.45  951 |  Arizona
 425  Callin Hake               =  +2.55      263  |   +0.98  753 |   +1.56  337 |  +20.92  344 |  Oklahoma St.
 426  Mia Moore                 =  +2.54      318  |   +1.02  737 |   +1.53  356 |  +17.18  452 |  Clemson
 427  Ines Noguero              =  +2.54      241  |   +1.73  396 |   +0.81  767 |   +7.75  864 |  Georgia Tech
 428  Bralyah Miller            =  +2.54       92  |   +1.92  323 |   +0.62  940 |  +21.28  332 |  North Texas
 429  Esmeralda Enriquez        =  +2.53      327  |   +2.15  252 |   +0.38 1167 |  +19.83  371 |  Houston
 430  Maya Hernandez            =  +2.53      267  |   +1.48  499 |   +1.05  605 |  +10.41  710 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Gracie Grzesk             =  +2.53      175  |   +2.81  128 |   -0.28 1876 |  +10.28  716 |  Green Bay
 432  Ally Sweeney              =  +2.53      376  |   +2.53  169 |   -0.00 1576 |  +13.72  568 |  Richmond
 433  Ana Pinheiro              =  +2.51      205  |   +1.52  478 |   +1.00  631 |  +18.20  418 |  Idaho
 434  Shailyn Pinkney           =  +2.51      117  |   +0.88  813 |   +1.63  319 |  +13.79  566 |  Seton Hall
 435  Amayah Garcia             =  +2.51      194  |   +1.85  347 |   +0.66  899 |  +25.17  233 |  Washington
 436  Tayla Thomas              =  +2.51      182  |   +1.87  343 |   +0.64  913 |  +23.20  280 |  Minnesota
 437  Alyssa Ervin              =  +2.50      332  |   +1.82  357 |   +0.68  870 |  +12.39  623 |  Furman
 438  Olivia Anderson           =  +2.50      139  |   +0.59 1021 |   +1.91  221 |  +18.68  400 |  UC Santa Barbara
 439  Reniya Kelly              =  +2.50      292  |   +1.83  355 |   +0.67  883 |  +10.25  717 |  North Carolina
 440  Jamison Philip            =  +2.49      153  |   +0.67  971 |   +1.82  253 |   +8.68  812 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Amiya Joyner              =  +2.48      191  |   +1.97  308 |   +0.51 1037 |  +28.67  155 |  Louisville
 442  Rhema Collins             =  +2.48      193  |   +1.71  404 |   +0.77  804 |  +16.06  482 |  Texas Tech
 443  Vittoria Blasigh          =  +2.48      450  |   +2.13  265 |   +0.35 1191 |  +11.18  672 |  UCF
 444  Alancia Ramsey            =  +2.48      251  |   +1.69  411 |   +0.78  792 |  +25.48  227 |  Pittsburgh
 445  Bella Flemings            =  +2.47      193  |   +1.47  500 |   +1.00  633 |  +15.80  492 |  Duke
 446  Emilee Skinner            =  +2.47      163  |   +1.18  638 |   +1.29  460 |  +17.26  446 |  Duke
 447  Kayla Nelms               =  +2.47      176  |   +2.48  180 |   -0.02 1592 |  +31.18  113 |  Baylor
 448  Emily McDonald            =  +2.47      168  |   +2.29  220 |   +0.18 1366 |  +33.84   84 |  Kentucky
 449  Shayla Smith              =  +2.46      306  |   +1.09  683 |   +1.37  423 |   +9.80  745 |  Temple
 450  Stefanie Ingram           =  +2.46      337  |   +1.82  358 |   +0.64  915 |  +12.00  636 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Jadyn Donovan             =  +2.46       95  |   +0.58 1030 |   +1.88  230 |  +25.54  225 |  Duke
 452  Kimora Fields             =  +2.45      166  |   +1.33  566 |   +1.12  562 |  +24.21  256 |  Clemson
 453  Martina Anyango           =  +2.45      194  |   +1.71  405 |   +0.74  828 |  +17.08  458 |  Texas Tech
 454  Gabby Grantham-Medley     =  +2.44      257  |   +2.50  177 |   -0.06 1635 |  +11.05  679 |  Duquesne
 455  Tiara Thompson            =  +2.44      154  |   +0.22 1312 |   +2.23  127 |  +17.81  429 |  UNCW
 456  Alicia Newell             =  +2.43      302  |   +1.53  467 |   +0.90  700 |   +5.95  984 |  George Washington
 457  Gracie Merkle             =  +2.43      195  |   +1.53  469 |   +0.90  698 |  +22.81  292 |  Minnesota
 458  Logyn Greer               =  +2.43      230  |   +1.08  692 |   +1.35  435 |  +16.04  484 |  Colorado
 459  Zania Socka-Nguemen       =  +2.42      259  |   +0.98  755 |   +1.44  390 |  +22.21  304 |  Indiana
 460  Maggie Warpus             =  +2.42      169  |   +0.68  963 |   +1.75  279 |  +10.67  698 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Lauren Whittaker          =  +2.42      319  |   +1.26  601 |   +1.16  539 |   +6.77  928 |  Gonzaga
 462  LaNae' Corbett            =  +2.41      200  |   +0.01 1511 |   +2.40   97 |   +8.98  797 |  Elon
 463  Mary Carter               =  +2.40      329  |   +1.52  477 |   +0.89  712 |  +10.19  720 |  Wake Forest
 464  Kendall Bennett           =  +2.40      400  |   +1.69  412 |   +0.71  854 |   +1.83 1321 |  Binghamton
 465  Talexa Weeter             =  +2.40      152  |   +0.44 1134 |   +1.95  209 |  +27.46  182 |  Oklahoma St.
 466  Grace Kingery             =  +2.40      364  |   +1.09  684 |   +1.31  454 |   -1.93 1627 |  Ball St.
 467  Addy Brown                =  +2.39      206  |   +1.35  555 |   +1.05  613 |  +19.07  392 |  UCLA
 468  Maya Anderson             =  +2.37      102  |   +0.29 1259 |   +2.08  162 |  +30.02  136 |  Ole Miss
 469  Kylee Fox                 =  +2.37      249  |   +2.84  124 |   -0.47 2068 |  +10.61  701 |  Santa Clara
 470  Kierra Morrow             =  +2.36      200  |   +0.31 1239 |   +2.05  176 |   +6.74  930 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jailyn Banks              =  +2.36      231  |   +0.26 1281 |   +2.09  160 |  +14.41  543 |  Georgia
 472  Emily McElmurry           =  +2.36      238  |   +1.76  387 |   +0.60  956 |   +6.55  942 |  Eastern Wash.
 473  Dionna Gray               =  +2.35      157  |   -0.56 2075 |   +2.91   43 |  +12.96  600 |  Arizona
 474  Tiffany Barbosa           =  +2.35      113  |   +2.03  292 |   +0.33 1218 |  +22.38  301 |  Portland
 475  Meadow Roland             =  +2.35      248  |   +1.31  577 |   +1.04  616 |   +2.54 1250 |  UNLV
 476  Maia Jones                =  +2.35      250  |   +3.24   85 |   -0.89 2440 |  +10.21  718 |  Santa Clara
 477  Johanna Potter            =  +2.34      191  |   +0.02 1505 |   +2.32  109 |  +10.85  693 |  Stony Brook
 478  Chloe Sotell              =  +2.33       95  |   +1.51  484 |   +0.82  762 |  +35.17   64 |  Maryland
 479  Alicia Courthiau          =  +2.33      287  |   +2.03  291 |   +0.30 1241 |  +14.85  520 |  Wisconsin
 480  Jillian Huerter           =  +2.33      235  |   +1.51  488 |   +0.83  760 |   +9.37  772 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Chrysta Narcisse          =  +2.33      251  |   +0.34 1211 |   +1.99  196 |  +14.04  552 |  Southern Miss.
 482  Skylar Forbes             =  +2.33      286  |   +1.74  393 |   +0.59  967 |  +15.02  511 |  West Virginia
 483  Leah Harmon               =  +2.32      226  |   +1.51  482 |   +0.81  778 |  +21.75  315 |  Minnesota
 484  Jaeden Pratt              =  +2.32      217  |   +1.21  622 |   +1.11  568 |  +18.54  403 |  Illinois St.
 485  Morgan Stewart            =  +2.31      279  |   +1.85  350 |   +0.47 1084 |  +17.20  450 |  Florida St.
 486  Dora Toman                =  +2.31      254  |   +1.35  551 |   +0.96  655 |  +17.45  442 |  Tulsa
 487  Danielle Osho             =  +2.31      263  |   +1.11  668 |   +1.19  515 |  +12.35  624 |  Auburn
 488  Aina Cargol               =  +2.30      329  |   +0.62 1004 |   +1.68  305 |  +11.36  660 |  San Francisco
 489  Alexa Kinas               =  +2.30      329  |   +0.67  969 |   +1.63  317 |  +16.84  463 |  Tulsa
 490  Dyani Ananiev             =  +2.29      196  |   +1.18  636 |   +1.11  566 |  +13.35  581 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Deb Okechukwu             =  +2.29       95  |   +1.57  452 |   +0.72  843 |  +19.96  367 |  Stony Brook
 492  Sintija Aukštikalnytė     =  +2.27      165  |   +1.67  426 |   +0.60  952 |  +17.68  433 |  Virginia
 493  Delanie Hill              =  +2.27      307  |   +2.23  232 |   +0.04 1523 |   +9.86  739 |  Rhode Island
 494  Evelina Otto              =  +2.26      158  |   +1.78  376 |   +0.48 1072 |  +19.28  386 |  Utah
 495  Payton Hull               =  +2.26      210  |   +1.23  613 |   +1.02  623 |  +14.84  521 |  Abilene Christian
 496  Madison O'Connor          =  +2.26      124  |   +0.29 1258 |   +1.96  204 |   +8.52  819 |  Montana St.
 497  Aryss Macktoon            =  +2.25      158  |   +0.84  836 |   +1.41  403 |  +22.50  298 |  Mississippi St.
 498  Raina Tomasicka           =  +2.25      240  |   +0.36 1196 |   +1.89  225 |  +12.77  607 |  New Mexico St.
 499  Gabby Spink               =  +2.25      184  |   +0.51 1091 |   +1.74  283 |  +13.04  591 |  Saint Louis
 500  Leah Brooks               =  +2.24      144  |   +0.47 1112 |   +1.76  271 |  +32.64   95 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Aniah Smith               =  +2.24      179  |   +2.56  162 |   -0.32 1925 |   +2.21 1282 |  Jacksonville
 502  Peyton Gerdes             =  +2.24      308  |   +0.91  790 |   +1.33  448 |  +11.67  651 |  High Point
 503  Grace Oliver              =  +2.22      272  |   +1.55  456 |   +0.67  886 |   +7.37  893 |  Boston College
 504  Aubrey Beckham            =  +2.22      244  |   +0.13 1388 |   +2.08  164 |  +17.24  449 |  Georgia
 505  Ksenija Scepanovic        =  +2.21      303  |   +0.45 1128 |   +1.76  272 |   +5.27 1038 |  Seton Hall
 506  Ja'Quoia Jones-Brown      =  +2.21      203  |   +1.34  558 |   +0.87  724 |  +13.79  565 |  James Madison
 507  Sophie Swanson            =  +2.21      305  |   +2.36  203 |   -0.14 1733 |   +4.31 1111 |  Dayton
 508  Olivia Tucker             =  +2.21       93  |   +1.30  581 |   +0.91  694 |  +27.65  178 |  St. John's (NY)
 509  Crystal Henderson         =  +2.21      329  |   +1.57  450 |   +0.64  920 |  +20.71  348 |  Texas St.
 510  Tanja Valancic            =  +2.20      272  |   +1.54  464 |   +0.67  889 |   -0.47 1506 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Khyala Ngodu              =  +2.20      237  |   +0.56 1056 |   +1.65  316 |  +15.67  496 |  West Virginia
 512  Caliyah DeVillasee        =  +2.20      327  |   +1.51  483 |   +0.69  865 |   +6.34  960 |  Cincinnati
 513  Mekhia Chase              =  +2.20      239  |   +1.75  390 |   +0.45 1105 |  +13.91  558 |  Fresno St.
 514  Doneelah Washington       =  +2.19      212  |   +0.94  776 |   +1.26  480 |  +21.75  314 |  Ole Miss
 515  Olivia Hamlin             =  +2.19      329  |   +2.23  234 |   -0.04 1612 |  +16.41  474 |  BYU
 516  Jaylah Lampley            =  +2.19      344  |   +1.09  685 |   +1.10  572 |  +18.51  404 |  Rutgers
 517  Kennedy Austin            =  +2.19      255  |   +1.43  518 |   +0.76  810 |  +11.69  650 |  UMBC
 518  S'Mya Nichols             =  +2.18      317  |   +1.31  578 |   +0.88  718 |   +9.64  756 |  Kansas
 519  Thalia Shepard            =  +2.18      230  |   +0.04 1487 |   +2.14  142 |   +1.96 1306 |  Towson
 520  Jordin Blackmon           =  +2.18      235  |   +0.97  762 |   +1.21  509 |  +17.59  436 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Breona Hurd               =  +2.18      312  |   +1.98  306 |   +0.20 1346 |   +9.64  757 |  Virginia
 522  Hila Karsh                =  +2.17      158  |   +1.49  494 |   +0.68  874 |  +12.61  613 |  Xavier
 523  Jess Ross                 =  +2.16      228  |   +1.25  604 |   +0.91  687 |   +2.76 1235 |  Massachusetts
 524  Nylah Wilson              =  +2.16      151  |   +0.91  784 |   +1.25  487 |  +18.98  394 |  West Virginia
 525  Hailey Adams              =  +2.15      331  |   -0.11 1623 |   +2.26  118 |  +14.03  554 |  Rice
 526  Kailyn Fields             =  +2.15      233  |   +1.04  721 |   +1.11  567 |   +4.29 1114 |  Radford
 527  Jalynn Bristow            =  +2.15      310  |   +0.15 1379 |   +2.00  191 |  +12.88  604 |  Texas Tech
 528  Rylee Little              =  +2.15      189  |   +1.42  523 |   +0.73  837 |  +20.92  345 |  Utah
 529  Ayanna Patterson          =  +2.14       84  |   +1.55  458 |   +0.60  963 |  +43.08   23 |  Kentucky
 530  Natalia Chavez            =  +2.14      117  |   +1.56  455 |   +0.58  980 |  +18.14  419 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Mariah Clayton            =  +2.13      235  |   +1.62  440 |   +0.51 1040 |  +14.43  541 |  Southern Miss.
 532  Johnea Donahue            =  +2.13      340  |   +2.48  181 |   -0.35 1960 |   +6.71  933 |  Georgetown
 533  Brooke Moore              =  +2.12      160  |   +0.87  822 |   +1.25  484 |  +20.08  364 |  St. John's (NY)
 534  Carter McCray             =  +2.12      103  |   +1.03  727 |   +1.08  580 |  +33.35   88 |  Michigan St.
 535  Leia Edwards              =  +2.12      207  |   +1.56  454 |   +0.55  999 |   +1.07 1381 |  Lehigh
 536  Rachael Okokoh            =  +2.11      142  |   -0.23 1749 |   +2.35  108 |  +25.76  218 |  Ole Miss
 537  Marley Washenitz          =  +2.11      194  |   +1.98  305 |   +0.14 1420 |   +4.70 1081 |  UNLV
 538  Aniah Alexis              =  +2.11      317  |   +0.56 1051 |   +1.55  342 |  +14.46  537 |  Rice
 539  Nyadieng Yiech            =  +2.11      340  |   +1.39  529 |   +0.72  842 |   +6.73  931 |  Grand Canyon
 540  Allie Turner              =  +2.11      387  |   +0.76  896 |   +1.35  433 |   +5.29 1036 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jasia Ross                =  +2.10      130  |   -0.18 1686 |   +2.28  116 |  +18.30  414 |  Austin Peay
 542  Kaelyn Hamilton           =  +2.10      260  |   +2.09  274 |   +0.01 1559 |  +18.96  396 |  Houston
 543  Emma Troxell              =  +2.10      140  |   +1.18  639 |   +0.92  679 |  +17.09  457 |  Abilene Christian
 544  Alexia Bujold             =  +2.09      304  |   +1.19  629 |   +0.90  701 |   +7.40  887 |  UAlbany
 545  Eve Alexander             =  +2.09      143  |   +0.91  785 |   +1.18  529 |   +7.51  880 |  FGCU
 546  Alisha Peavy              =  +2.09      252  |   +0.86  831 |   +1.24  495 |  +17.46  441 |  Tulsa
 547  Laniah Wills              =  +2.09      170  |   +2.61  149 |   -0.52 2119 |  +23.94  262 |  Butler
 548  Maddie Cox                =  +2.08       90  |   +0.57 1043 |   +1.51  361 |  +24.14  260 |  NC State
 549  Sharni Reisinger          =  +2.08      224  |   +0.41 1162 |   +1.68  309 |   +8.07  840 |  Davidson
 550  Elisabeth Aegisdottir     =  +2.08      182  |   +0.95  768 |   +1.13  560 |   +2.71 1240 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Libby Hutton              =  +2.08      238  |   +2.49  178 |   -0.41 2021 |   +7.04  912 |  Boise St.
 552  Jenessa Cotton            =  +2.07      130  |   +0.07 1456 |   +2.01  190 |  +14.72  524 |  Sacramento St.
 553  Leah Philpotts            =  +2.07      198  |   -0.80 2300 |   +2.88   48 |  +10.67  697 |  Stony Brook
 554  Safi Kolliegbo            =  +2.07      253  |   +1.37  547 |   +0.70  857 |   +3.61 1175 |  Delaware
 555  Journee Hampton           =  +2.07      211  |   +1.15  652 |   +0.91  688 |   +6.32  961 |  UT Arlington
 556  Natalie Wetzel            =  +2.07      170  |   +1.54  460 |   +0.52 1026 |  +26.47  206 |  Miami (FL)
 557  Kendall Puryear           =  +2.06      277  |   +0.80  871 |   +1.26  483 |  +10.12  722 |  South Fla.
 558  Heidi Williams            =  +2.05      286  |   +0.89  809 |   +1.16  542 |  +10.39  712 |  UMBC
 559  Ashley Knox               =  +2.05       89  |   +1.60  444 |   +0.45 1099 |  +21.26  333 |  Auburn
 560  Kaety L'Amoreaux          =  +2.05      336  |   +1.60  443 |   +0.45 1100 |   +7.55  878 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tutu Clayton              =  +2.05      295  |   +1.12  665 |   +0.93  673 |   +9.33  775 |  UIC
 562  Mary-Anna Asare           =  +2.04      383  |   +2.11  272 |   -0.07 1645 |   +8.70  811 |  Virginia
 563  Gina Davorija             =  +2.04      312  |   +3.60   59 |   -1.56 2862 |   +9.88  736 |  DePaul
 564  Ashanti Fox               =  +2.04      295  |   +1.52  476 |   +0.52 1034 |   +3.86 1152 |  Elon
 565  Kamora Pruitt             =  +2.03      201  |   +0.28 1269 |   +1.75  277 |  +12.20  627 |  NC State
 566  Adja Kane                 =  +2.03      327  |   +1.52  472 |   +0.51 1043 |   +9.26  780 |  SMU
 567  Averie Lower              =  +2.03      165  |   +1.12  666 |   +0.91  692 |  +24.81  240 |  Arizona St.
 568  Dani Carnegie             =  +2.03      286  |   +1.37  540 |   +0.66  897 |  +17.80  430 |  Iowa
 569  Adora Nwude               =  +2.02      179  |   +0.48 1106 |   +1.53  353 |  +13.00  597 |  Wake Forest
 570  Channah Gannon            =  +2.01      148  |   +0.27 1274 |   +1.74  284 |   -3.28 1722 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kristina Ouimette         =  +2.01      221  |   +2.14  257 |   -0.13 1723 |   +5.79  997 |  Green Bay
 572  Brittani Wells            =  +2.01      311  |   +1.24  612 |   +0.77  802 |  +14.70  529 |  Louisiana Tech
 573  Laura Vilcinskas          =  +2.00      129  |   +1.82  360 |   +0.18 1365 |  +33.50   86 |  TCU
 574  Divine Dibula             =  +1.99      252  |   +1.38  538 |   +0.62  938 |   +9.74  751 |  Monmouth
 575  Blair Baugus              =  +1.99      348  |   +0.33 1220 |   +1.67  312 |   +6.10  977 |  Middle Tenn.
 576  Alice Veilleux            =  +1.99      319  |   +1.47  501 |   +0.51 1036 |   +2.17 1286 |  Bradley
 577  Brooklynn Haywood         =  +1.98      249  |   +1.85  348 |   +0.13 1425 |  +13.97  556 |  Oregon
 578  Yu Han Lin                =  +1.98      296  |   +1.51  486 |   +0.48 1074 |   +1.93 1312 |  Marquette
 579  Júlia Garcia Roig         =  +1.98      282  |   +0.47 1115 |   +1.51  362 |   +6.50  946 |  Drexel
 580  Tootie Lockett            =  +1.97      229  |   +1.08  689 |   +0.89  706 |  +18.04  422 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kejia Ran                 =  +1.96      181  |   +0.27 1275 |   +1.69  302 |  +12.68  611 |  Xavier
 582  Martina Borrellas         =  +1.96      252  |   +1.57  453 |   +0.39 1161 |   +9.94  732 |  Rhode Island
 583  Knisha Godfrey            =  +1.96      153  |   +0.78  887 |   +1.18  532 |  +26.63  201 |  Ole Miss
 584  Breanna Williams          =  +1.96      164  |   +2.27  223 |   -0.31 1920 |  +10.96  684 |  Arizona
 585  Jianna Morris             =  +1.96      346  |   +2.39  194 |   -0.44 2036 |  +12.60  615 |  Arkansas
 586  McKenzie Mathurin         =  +1.95      352  |   +3.03  103 |   -1.07 2594 |   +9.09  791 |  Missouri
 587  Taylee Chirrick           =  +1.95      207  |   +0.57 1045 |   +1.38  416 |   +3.21 1207 |  Montana St.
 588  Jamisyn Stinson           =  +1.95      205  |   +1.77  381 |   +0.17 1371 |   +4.14 1131 |  North Florida
 589  Katie Vasecka             =  +1.95      253  |   +2.18  243 |   -0.23 1831 |   +2.54 1249 |  South Dakota St.
 590  Daniela López             =  +1.94      246  |   +0.20 1319 |   +1.74  282 |   +6.18  972 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Marley Bell               =  +1.94      129  |   +1.76  384 |   +0.17 1377 |   +9.42  770 |  Bethune-Cookman
 592  Addison Carr              =  +1.93      118  |   +1.05  717 |   +0.89  708 |  +26.82  196 |  Texas St.
 593  Clare Valentine           =  +1.93      245  |   +0.37 1183 |   +1.56  340 |   +7.29  898 |  Idaho St.
 594  Tateyoina Harris          =  +1.93      204  |   +1.34  557 |   +0.59  973 |   +4.82 1071 |  Coastal Carolina
 595  Abigail Wright            =  +1.93      350  |   +1.03  728 |   +0.89  705 |   +5.08 1052 |  Harvard
 596  Lani Smallwood            =  +1.93      115  |   +0.70  941 |   +1.23  500 |  +25.31  229 |  Mississippi St.
 597  Florence Dallow           =  +1.93      144  |   +0.58 1033 |   +1.35  436 |  +17.83  427 |  Portland
 598  Madison Naro              =  +1.93      236  |   +0.78  886 |   +1.15  551 |  +11.53  655 |  UC Santa Barbara
 599  Alyssa Jackson            =  +1.92      187  |   +1.43  520 |   +0.50 1050 |   +9.46  767 |  San Diego St.
 600  Amaya Stewart             =  +1.92      242  |   +1.64  437 |   +0.29 1255 |   +9.70  754 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Jordan Hunter             =  +1.92      267  |   +1.15  657 |   +0.77  796 |   +3.85 1153 |  Memphis
 602  Allison Heathcock         =  +1.91      257  |   +0.11 1409 |   +1.81  257 |   +5.38 1031 |  Creighton
 603  Sa'Myah Smith             =  +1.91      230  |   +1.43  516 |   +0.48 1071 |  +22.96  286 |  Oklahoma
 604  Louann Battiston          =  +1.91      340  |   +0.04 1484 |   +1.87  237 |  +13.48  577 |  Rice
 605  Khia Miller               =  +1.91      356  |   +1.82  359 |   +0.09 1480 |   +7.19  905 |  Georgetown
 606  Gianna Smith              =  +1.90       98  |   +1.38  536 |   +0.52 1024 |  +21.68  320 |  Colorado St.
 607  Ella Weaver               =  +1.90      282  |   +0.52 1083 |   +1.38  420 |   +3.63 1173 |  Toledo
 608  GiGi Battle               =  +1.89      160  |   +1.70  410 |   +0.19 1354 |  +25.05  238 |  Indiana
 609  Emma Briggs               =  +1.89      303  |   +0.71  937 |   +1.19  523 |  +12.82  606 |  Furman
 610  Eva Ruse                  =  +1.89      280  |   +2.20  239 |   -0.31 1912 |   +6.57  941 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  London Weaver             =  +1.89      153  |   +0.34 1212 |   +1.55  345 |  +15.66  498 |  Chattanooga
 612  Brooke Zartman            =  +1.89      137  |   -0.12 1627 |   +2.01  189 |  +23.15  283 |  Miami (OH)
 613  Molly Lavin               =  +1.88      216  |   +0.93  777 |   +0.95  662 |   +8.06  841 |  Drexel
 614  Ayanna Franks             =  +1.88      279  |   +1.33  564 |   +0.55 1002 |   +2.04 1298 |  Massachusetts
 615  MacKenzie Givens          =  +1.88      271  |   +1.93  317 |   -0.05 1627 |   +3.69 1165 |  Marquette
 616  Taylor Young              =  +1.87      287  |   +1.87  340 |   -0.00 1578 |   +4.64 1089 |  Oregon St.
 617  Latazia Williamson        =  +1.87      239  |   +0.98  754 |   +0.88  714 |   +9.00  796 |  South Dakota
 618  Emilija Dakic             =  +1.86      115  |   +0.89  811 |   +0.97  651 |  +22.39  300 |  Iowa St.
 619  Alli Zajac                =  +1.86      136  |   +1.92  320 |   -0.07 1642 |   -3.83 1768 |  Eastern Mich.
 620  Lauryn Madsen             =  +1.86      204  |   +0.82  850 |   +1.03  620 |   +6.36  956 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Rachel Wirts              =  +1.85       92  |   +0.44 1140 |   +1.42  402 |  +11.52  656 |  Villanova
 622  Divine Bourrage           =  +1.85       86  |   +0.82  853 |   +1.03  618 |  +37.57   47 |  Illinois
 623  Tyreona Sibley            =  +1.85      187  |   +1.27  599 |   +0.59  975 |  +17.03  460 |  Georgia
 624  Julianna LaMendola        =  +1.85      232  |   +1.49  493 |   +0.36 1182 |  +16.02  486 |  Miami (OH)
 625  Emma Risch                =  +1.85      228  |   +1.68  421 |   +0.17 1376 |  +14.56  535 |  Florida St.
 626  Marie Outlay              =  +1.85      288  |   +0.69  949 |   +1.16  547 |   +4.19 1124 |  Detroit Mercy
 627  Alyssa Sand               =  +1.85      217  |   +0.63 1002 |   +1.22  504 |   +6.52  943 |  St. Thomas (MN)
 628  Dymonique Maxie           =  +1.85      179  |   +1.09  680 |   +0.75  815 |   +7.90  855 |  UC San Diego
 629  Anna Shreeve              =  +1.84      204  |   -0.58 2096 |   +2.42   91 |   +7.86  858 |  Utah Valley
 630  Tabitha Betson            =  +1.84      194  |   +0.97  763 |   +0.88  721 |  +27.75  174 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Halli Poock               =  +1.84      326  |   +2.93  112 |   -1.09 2604 |   +9.04  794 |  Murray St.
 632  Rebecca Donnelly          =  +1.84      249  |   +1.99  302 |   -0.15 1739 |   +4.67 1083 |  UC Davis
 633  Alexis Bordas             =  +1.83      103  |   +0.42 1153 |   +1.41  404 |  +27.09  188 |  West Virginia
 634  Kate Hollifield           =  +1.83      218  |   +0.91  789 |   +0.92  678 |  +12.93  601 |  Western Caro.
 635  Asani Ceaser              =  +1.82      205  |   +1.36  550 |   +0.46 1088 |   +6.08  978 |  Harvard
 636  Ja'Kahla Craft            =  +1.82      351  |   +0.81  864 |   +1.01  625 |   +2.81 1232 |  Seton Hall
 637  Ivana Krajina             =  +1.82      105  |   +0.33 1221 |   +1.49  372 |  +21.08  340 |  LMU (CA)
 638  Jaliya Davis              =  +1.82      328  |   +1.58  447 |   +0.24 1299 |  +10.18  721 |  Kansas
 639  Karina Bystry             =  +1.81      210  |   +0.74  912 |   +1.07  589 |  +21.83  310 |  Butler
 640  Eva Hamlil                =  +1.81      184  |   +0.90  801 |   +0.91  691 |  +11.93  640 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Abbey Schreacke           =  +1.81      160  |   +1.73  394 |   +0.08 1493 |  +13.48  575 |  Missouri
 642  Kaylinn Bethea            =  +1.81      198  |   +2.06  284 |   -0.25 1847 |   +0.43 1437 |  Saint Joseph's
 643  Taylor Wilson             =  +1.81      291  |   +0.54 1062 |   +1.27  470 |   +4.90 1063 |  Army West Point
 644  Sarah Rambus              =  +1.81      270  |   +1.02  735 |   +0.78  790 |  +13.65  571 |  Syracuse
 645  Mallory Heyer             =  +1.81      319  |   +1.91  325 |   -0.10 1684 |  +14.16  551 |  Oregon
 646  Brilee Price              =  +1.80      125  |   +0.74  904 |   +1.06  603 |  +17.03  459 |  Austin Peay
 647  Juliann Woodard           =  +1.80      368  |   +0.37 1192 |   +1.43  395 |   +9.45  768 |  High Point
 648  Lauren Johnson            =  +1.79      227  |   -0.03 1554 |   +1.82  251 |   +5.02 1056 |  Utah Valley
 649  Chelby Jordan             =  +1.79      299  |   +1.88  335 |   -0.09 1670 |   -5.22 1869 |  Belmont
 650  Ella Riggs                =  +1.79      132  |   +0.87  823 |   +0.92  680 |   -2.02 1637 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Whitley Rogers            =  +1.78      232  |   +1.88  334 |   -0.10 1679 |  +13.44  580 |  Arkansas
 652  Lala Woods                =  +1.78      171  |   +1.29  589 |   +0.49 1063 |   +6.99  916 |  Maine
 653  Alana Reddy               =  +1.78      218  |   +0.11 1411 |   +1.67  311 |   -0.37 1501 |  Lehigh
 654  Leyre Urdiain             =  +1.78       87  |   +0.86  829 |   +0.92  683 |  +25.75  219 |  Georgia Tech
 655  Caitlin Kramer            =  +1.77      300  |   +1.11  672 |   +0.67  888 |  +14.97  516 |  Colorado St.
 656  Allison Kaminski          =  +1.77       96  |   +1.57  451 |   +0.20 1350 |   -2.01 1633 |  FDU
 657  Mady Cartwright           =  +1.77      267  |   +0.78  885 |   +0.99  638 |  +16.33  477 |  Tulsa
 658  Daejah Richmond           =  +1.77      261  |   +0.69  950 |   +1.08  587 |   +5.13 1048 |  Memphis
 659  Kyla Abraham              =  +1.77      127  |   +0.54 1064 |   +1.22  503 |  +29.55  139 |  Baylor
 660  Sina Höllerl              =  +1.77      152  |   +1.07  697 |   +0.69  863 |  +28.20  164 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Kinley Asp                =  +1.76      344  |   +1.70  409 |   +0.05 1509 |   +1.65 1335 |  Marquette
 662  Paloma Garcia Rosado      =  +1.75      199  |   +0.18 1337 |   +1.57  334 |   +2.82 1231 |  Hofstra
 663  Heather Baymon            =  +1.75      218  |   +1.67  424 |   +0.08 1492 |   +0.32 1450 |  Northern Colo.
 664  Olivia Klanac             =  +1.75      232  |   +2.85  123 |   -1.10 2611 |   +3.44 1185 |  Coastal Carolina
 665  Makena Christian          =  +1.75      120  |   +0.70  944 |   +1.05  607 |  +25.53  226 |  Minnesota
 666  Harissoum Coulibaly       =  +1.75      197  |   +1.24  609 |   +0.51 1042 |  +22.11  307 |  Tennessee
 667  GiGi Gamble               =  +1.74      316  |   +1.37  545 |   +0.38 1175 |   +8.06  842 |  Monmouth
 668  Riley Grohman             =  +1.74      156  |   +1.08  690 |   +0.66  892 |  +13.09  590 |  Abilene Christian
 669  Nyla Brooks               =  +1.74      362  |   +2.15  255 |   -0.40 2016 |   +8.95  798 |  North Carolina
 670  Chloe Spreen              =  +1.74      135  |   +0.54 1072 |   +1.21  511 |  +16.41  473 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Lauryn Swann              =  +1.74      143  |   +0.23 1304 |   +1.51  364 |  +26.83  195 |  Rutgers
 672  Riley Weiss               =  +1.74      369  |   +1.96  310 |   -0.22 1817 |   +5.36 1035 |  Columbia
 673  Julia Dalan               =  +1.74      172  |   +0.48 1110 |   +1.26  476 |  +15.27  506 |  Portland
 674  Caitlyn Kramer            =  +1.74      285  |   +0.93  778 |   +0.81  773 |   +1.80 1325 |  Brown
 675  Edessa Noyan              =  +1.74      121  |   +1.79  373 |   -0.05 1631 |  +30.80  116 |  Nebraska
 676  Lily Zeinstra             =  +1.74      321  |   +1.38  533 |   +0.35 1189 |   -0.22 1488 |  FGCU
 677  Mya Pauldo                =  +1.73      238  |   +0.05 1470 |   +1.68  308 |  +17.69  432 |  Rutgers
 678  Maddy Skorupski           =  +1.72      320  |   +2.01  295 |   -0.28 1885 |   +3.75 1160 |  Green Bay
 679  Zoe Brooks                =  +1.72      222  |   +1.28  593 |   +0.44 1110 |  +11.21  669 |  NC State
 680  Brianna McDermott         =  +1.72      193  |   +0.97  765 |   +0.75  818 |   +0.73 1411 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Amy Terrian               =  +1.71      224  |   +0.19 1333 |   +1.53  355 |  +22.81  293 |  Michigan St.
 682  Savi Mi                   =  +1.71      166  |   +1.47  504 |   +0.24 1296 |  +13.22  586 |  San Francisco
 683  Ava Uhrich                =  +1.71      294  |   +1.20  628 |   +0.51 1039 |   +1.56 1342 |  Southern Utah
 684  Dally Moreno              =  +1.70      115  |   +1.15  655 |   +0.56  996 |   +9.78  749 |  Howard
 685  Skylar Jones              =  +1.70      209  |   +1.86  345 |   -0.16 1751 |  +24.50  249 |  Baylor
 686  Blanca Thomas             =  +1.69      146  |   +0.82  852 |   +0.87  723 |  +13.87  559 |  North Carolina
 687  Lydia Chatira             =  +1.69      375  |   +1.40  525 |   +0.29 1251 |   +4.80 1075 |  Harvard
 688  Isaline Alexander         =  +1.69       91  |   +0.82  851 |   +0.87  727 |  +35.06   67 |  Michigan St.
 689  Caya Smith                =  +1.69      257  |   +1.39  527 |   +0.29 1247 |  +23.78  264 |  Oklahoma
 690  Aniya Hooker              =  +1.68      260  |   +2.12  267 |   -0.44 2039 |   +8.61  815 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  NYA.ROBERTSON             =  +1.68      145  |   +1.15  654 |   +0.53 1014 |  +26.32  211 |  Tennessee
 692  Hayleigh Breland          =  +1.68      292  |   +1.54  461 |   +0.14 1419 |  +11.79  645 |  Southern Miss.
 693  Jaleesa Molina            =  +1.68      199  |   +0.40 1171 |   +1.28  468 |  +12.60  614 |  Syracuse
 694  Emma Schoen               =  +1.67      145  |   +1.71  403 |   -0.04 1614 |  +18.24  417 |  Richmond
 695  Alaina Williams           =  +1.67      197  |   +1.05  720 |   +0.63  928 |  +13.00  596 |  UMBC
 696  Kylie Buckley             =  +1.67      182  |   +1.07  703 |   +0.60  950 |   +8.27  829 |  St. Bonaventure
 697  Laine McGurk              =  +1.67      288  |   +0.41 1159 |   +1.26  477 |   +5.39 1030 |  Drexel
 698  Taliyah Logwood           =  +1.67      171  |   +1.78  379 |   -0.11 1690 |  +11.69  649 |  Temple
 699  Mikaia Litza              =  +1.67      431  |   +2.27  221 |   -0.61 2202 |   +7.50  882 |  DePaul
 700  Desrae Kyles              =  +1.67      143  |   +0.53 1076 |   +1.14  556 |  +18.96  395 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  TaTianna Stovall          =  +1.66      173  |   +1.35  552 |   +0.31 1233 |  +11.97  638 |  Chattanooga
 702  Ella Bobe                 =  +1.66      144  |   +1.10  675 |   +0.56  993 |   -3.88 1771 |  Southern Ind.
 703  Mya Moore                 =  +1.66      266  |   +0.81  867 |   +0.85  736 |   +5.09 1051 |  Creighton
 704  Kierra Merchant           =  +1.66      195  |   +0.53 1077 |   +1.13  558 |   +0.75 1405 |  UTSA
 705  Kaleo Anderson            =  +1.66      192  |   +0.15 1372 |   +1.51  365 |  +19.57  376 |  Virginia Tech
 706  Moriah Murray             =  +1.66      286  |   +1.65  428 |   +0.00 1575 |   +6.72  932 |  Florida
 707  Tyi Skinner               =  +1.65      242  |   +1.20  626 |   +0.45 1101 |  +13.03  593 |  Syracuse
 708  Landon Forbes             =  +1.65      166  |   +1.35  554 |   +0.30 1239 |  +11.22  668 |  Missouri St.
 709  Sylvie Jackson            =  +1.65      101  |   +0.16 1364 |   +1.49  373 |  +12.43  622 |  Davidson
 710  Yohana Fami               =  +1.65      146  |   -0.08 1587 |   +1.72  292 |  +17.82  428 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Koko Akridge              =  +1.63      320  |   -0.27 1781 |   +1.90  223 |   +7.37  892 |  Sacramento St.
 712  Sa'Mya Wyatt              =  +1.63      259  |   +1.53  468 |   +0.10 1471 |  +14.71  528 |  St. John's (NY)
 713  Jayda McNabb              =  +1.63      340  |   +0.71  932 |   +0.92  684 |   +5.24 1043 |  Air Force
 714  Jasmyn Cooper-Derba       =  +1.63      336  |   +2.35  204 |   -0.72 2308 |   +4.52 1094 |  Northwestern
 715  Kayla King                =  +1.63      174  |   +0.50 1096 |   +1.13  559 |  +16.73  465 |  Houston
 716  Cristina Parrella         =  +1.62      128  |   +0.19 1327 |   +1.43  396 |  +11.21  670 |  Princeton
 717  Alonya Waldon             =  +1.62      136  |   +2.08  280 |   -0.46 2055 |   +5.88  988 |  North Florida
 718  Lucile Jerome             =  +1.62      338  |   +2.26  228 |   -0.64 2228 |   +6.26  965 |  Xavier
 719  Syvannah Dawson           =  +1.61      205  |   +1.54  465 |   +0.07 1495 |  +14.44  539 |  St. John's (NY)
 720  Rhian Stokes              =  +1.61      127  |   -0.11 1615 |   +1.72  295 |   +2.27 1277 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kyiah Prestridge          =  +1.61      231  |   +1.79  371 |   -0.18 1772 |  +14.83  522 |  Arkansas
 722  Alyssa Latham             =  +1.61      206  |   +1.10  676 |   +0.51 1041 |  +17.88  426 |  Virginia Tech
 723  Kyla Bryant               =  +1.61      213  |   +0.66  978 |   +0.95  666 |   +7.37  891 |  Ga. Southern
 724  Kathy Kersaint            =  +1.60      278  |   +0.67  967 |   +0.93  670 |   +7.82  860 |  Monmouth
 725  Molly Rullo               =  +1.60      290  |   +1.03  729 |   +0.57  990 |   +4.95 1060 |  Drexel
 726  Baylee Lowder             =  +1.60      179  |   +0.86  827 |   +0.74  827 |   +4.22 1122 |  Coastal Carolina
 727  Michaela Fairwell         =  +1.60      118  |   +1.95  311 |   -0.35 1959 |  +14.18  550 |  UC San Diego
 728  Samirah Mamoudou          =  +1.60      198  |   +1.69  415 |   -0.09 1666 |   -1.42 1593 |  Jacksonville
 729  Maya Braxton-Young        =  +1.60      264  |   +0.60 1015 |   +0.99  635 |   +9.18  784 |  New Hampshire
 730  Camryn Runner             =  +1.60      294  |   +1.33  569 |   +0.27 1270 |  +13.78  567 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Queen Ikhiuwu             =  +1.59      175  |   +0.13 1393 |   +1.46  383 |  +11.79  646 |  Rhode Island
 732  Lily Carmody              =  +1.59      323  |   +1.37  539 |   +0.22 1320 |   +5.10 1049 |  Northwestern
 733  Deborah Davenport         =  +1.59      134  |   -0.54 2053 |   +2.13  147 |  +23.67  266 |  Arizona St.
 734  Bryn Martin               =  +1.59      131  |   +1.13  662 |   +0.46 1094 |  +22.73  294 |  Ohio St.
 735  Ann Zachariah             =  +1.59      256  |   +1.19  634 |   +0.40 1153 |  +11.20  671 |  VCU
 736  Taylor Henderson          =  +1.59      326  |   +2.04  289 |   -0.46 2056 |   +6.99  915 |  Purdue
 737  Mary Hollensteiner        =  +1.59      165  |   +0.52 1084 |   +1.06  594 |   +8.66  814 |  Harvard
 738  Inia Jones                =  +1.58      262  |   +2.02  293 |   -0.44 2040 |   +5.08 1053 |  Bradley
 739  Hannah Wickstrom          =  +1.58      368  |   +1.85  349 |   -0.26 1863 |   +7.17  907 |  Purdue
 740  Taya Ellis                =  +1.58      210  |   -0.01 1530 |   +1.59  330 |  +21.50  327 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Daniah Trammell           =  +1.58      193  |   +0.17 1355 |   +1.40  408 |  +15.14  509 |  Arkansas
 742  Aaliyah Blanchard         =  +1.57      289  |   +0.26 1287 |   +1.32  453 |   +5.60 1010 |  Middle Tenn.
 743  Teigh Yeast               =  +1.56      333  |   +0.36 1195 |   +1.20  512 |   +4.20 1123 |  Robert Morris
 744  Macie Mays                =  +1.56      249  |   +0.74  906 |   +0.81  768 |   +7.63  871 |  Missouri St.
 745  Myanna Hatchette          =  +1.56      317  |   +0.47 1111 |   +1.08  581 |   +5.63 1006 |  Siena
 746  Ramiah Augurson           =  +1.55      185  |   -0.07 1579 |   +1.62  322 |  +13.80  564 |  Southern Miss.
 747  Erin Condron              =  +1.55      218  |   +0.29 1255 |   +1.26  479 |   +3.74 1161 |  UC San Diego
 748  Joy Egbuna                =  +1.55       91  |   +0.91  786 |   +0.64  919 |  +24.51  248 |  Florida St.
 749  Elisa Mevius              =  +1.55      303  |   +1.34  560 |   +0.20 1341 |   +3.55 1177 |  Green Bay
 750  Prasayus Notoa            =  +1.54      258  |   +1.28  591 |   +0.27 1274 |  +15.63  501 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Dani Ceseretti            =  +1.54      341  |   +2.00  298 |   -0.46 2057 |   +2.11 1295 |  Villanova
 752  Vanessa McManus           =  +1.54      189  |   +1.23  615 |   +0.31 1236 |  +10.69  696 |  Monmouth
 753  Ariel Little              =  +1.54      228  |   +0.20 1325 |   +1.34  440 |   +7.88  857 |  Stony Brook
 754  Katie Donovan             =  +1.53      276  |   +0.35 1204 |   +1.18  531 |   +1.37 1358 |  Davidson
 755  Taliyah Parker            =  +1.52      141  |   +0.28 1266 |   +1.24  491 |   +8.25  832 |  Florida
 756  Manuella Alves            =  +1.52      107  |   +0.64  987 |   +0.88  715 |  +32.92   92 |  Illinois
 757  Miyah Verse               =  +1.52      265  |   +0.49 1100 |   +1.03  619 |  +12.92  603 |  Texas A&M
 758  Zachara Perkins           =  +1.52      385  |   +1.51  480 |   +0.01 1565 |  +14.97  515 |  Rutgers
 759  Jami Hill                 =  +1.52      156  |   +1.54  462 |   -0.02 1593 |  +26.33  210 |  Pittsburgh
 760  Karisma Flores            =  +1.52      163  |   +0.23 1305 |   +1.29  461 |  +11.98  637 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Lilyana Fontcha           =  +1.52      162  |   +0.04 1490 |   +1.48  376 |  +12.44  621 |  New Mexico St.
 762  Jocelyn Land              =  +1.51      151  |   +1.38  537 |   +0.14 1414 |   +2.15 1290 |  Montana
 763  Kortney Doman             =  +1.51      306  |   +0.28 1271 |   +1.23  497 |   +1.06 1382 |  Southern Utah
 764  Kate Clarke               =  +1.51      411  |   +1.03  731 |   +0.48 1068 |   +7.88  856 |  DePaul
 765  Harmonie Ware             =  +1.51      141  |   +0.44 1133 |   +1.06  593 |  +16.20  478 |  Georgia
 766  Ja'naya Meyers            =  +1.50      176  |   +1.43  519 |   +0.07 1494 |  -12.69 2395 |  Morgan St.
 767  Stella Lockhart           =  +1.50      146  |   +0.58 1029 |   +0.92  677 |   +8.04  844 |  Georgetown
 768  Malia Ruud                =  +1.50      185  |   -0.03 1551 |   +1.53  354 |   -0.49 1509 |  Washington St.
 769  Awa Fane                  =  +1.50      133  |   +0.36 1200 |   +1.14  554 |  +10.89  691 |  Stony Brook
 770  Jaecy Eggers              =  +1.50      272  |   +1.89  333 |   -0.39 1999 |   +3.38 1190 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ainaya Williams           =  +1.50      198  |   +0.43 1146 |   +1.06  596 |   +4.82 1073 |  Memphis
 772  Raegan McCowan            =  +1.50      356  |   +2.04  290 |   -0.54 2143 |  +16.04  483 |  Houston
 773  Brooklynn Renn            =  +1.49      217  |   +1.19  633 |   +0.31 1237 |   +9.79  748 |  Kansas
 774  Destiny Thomas            =  +1.49      123  |   +2.08  278 |   -0.59 2185 |  +15.18  508 |  Murray St.
 775  Jordan Ode                =  +1.49      312  |   +1.72  402 |   -0.23 1823 |   +4.99 1059 |  Georgia Tech
 776  Idara Udo                 =  +1.49      227  |   +0.18 1342 |   +1.30  456 |   -0.81 1539 |  UTSA
 777  Darrionna Howard          =  +1.48      159  |   +1.08  694 |   +0.41 1150 |   -4.65 1829 |  N.C. A&T
 778  Nadia Moore               =  +1.48      312  |   +1.37  546 |   +0.12 1441 |   +9.10  790 |  Duquesne
 779  Carleigh Wenzel           =  +1.48      197  |   +0.53 1078 |   +0.95  658 |  +23.59  267 |  Virginia Tech
 780  Brooke Carlson            =  +1.48      153  |   +0.85  832 |   +0.62  934 |  +24.07  261 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Magdalena Winter          =  +1.48      193  |   -0.10 1608 |   +1.58  332 |   +9.65  755 |  UIC
 782  Ashlinn James             =  +1.47      153  |   +0.85  833 |   +0.62  932 |  +22.69  297 |  Indiana
 783  Natalya Hodge             =  +1.47      233  |   -0.18 1689 |   +1.66  314 |  +11.77  647 |  Missouri
 784  Evie Bruce                =  +1.47      104  |   +0.71  933 |   +0.76  809 |  +17.67  434 |  Chattanooga
 785  Angelica Velez            =  +1.47      165  |   +0.88  815 |   +0.59  966 |  +14.64  531 |  Syracuse
 786  McKenna Johnson           =  +1.47      222  |   +1.44  514 |   +0.03 1538 |   +4.32 1108 |  Green Bay
 787  Daniele Paunksnyte        =  +1.47      367  |   +0.91  783 |   +0.56  995 |   +5.47 1021 |  Boston College
 788  Avery Wagner              =  +1.47      252  |   +0.52 1082 |   +0.94  667 |   +3.39 1187 |  Purdue Fort Wayne
 789  Dominique Nesland         =  +1.46      177  |   +1.58  448 |   -0.12 1701 |   +0.45 1434 |  Montana
 790  Cassidy Geddes            =  +1.46      225  |   -0.47 1988 |   +1.94  216 |   +6.46  950 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Orlagh Gormley            =  +1.46      362  |   +1.71  407 |   -0.25 1845 |   -3.64 1756 |  Providence
 792  Layla Davis               =  +1.46       91  |   +1.04  722 |   +0.42 1135 |   -5.40 1886 |  Northern Ariz.
 793  Marissa Gingrich          =  +1.44      114  |   +0.05 1481 |   +1.40  410 |  +15.54  502 |  NJIT
 794  Key Roseby                =  +1.44      350  |   +1.81  365 |   -0.36 1968 |  +11.09  678 |  UCF
 795  Brooke Walker             =  +1.43      117  |   +0.68  962 |   +0.76  812 |  +18.73  399 |  Colorado
 796  La'Nya Foster             =  +1.43      259  |   +2.27  222 |   -0.84 2405 |   +9.27  779 |  Georgia Tech
 797  Anne Bair                 =  +1.43      264  |   +1.03  732 |   +0.40 1154 |   +4.38 1104 |  George Washington
 798  Raevin Washington         =  +1.42      248  |   +1.42  522 |   +0.00 1571 |   +9.97  730 |  Duquesne
 799  Saroiya Ajomale           =  +1.42      292  |   +1.34  562 |   +0.09 1481 |   +4.65 1086 |  Indiana St.
 800  Hadley Thul               =  +1.42      230  |   +2.18  242 |   -0.76 2346 |   +0.74 1408 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Gift Ezekiel              =  +1.42      117  |   +1.04  723 |   +0.38 1172 |  +21.65  321 |  Iowa St.
 802  Caitlyn Martin            =  +1.42      145  |   -0.42 1933 |   +1.83  249 |  +11.43  659 |  Fordham
 803  Keslyn Secrist            =  +1.41      280  |   +1.64  433 |   -0.24 1835 |   +9.29  777 |  Murray St.
 804  Brooke Bender             =  +1.41       97  |   +0.54 1065 |   +0.87  730 |  +10.80  695 |  Villanova
 805  Sinai Douglas             =  +1.40      229  |   +1.51  481 |   -0.11 1692 |   -1.63 1605 |  FGCU
 806  Ivona Djikanovic          =  +1.40      254  |   +1.06  709 |   +0.34 1202 |   +5.51 1019 |  St. Bonaventure
 807  Lilly Taulelei            =  +1.40      160  |   +0.67  975 |   +0.73  834 |  +15.77  493 |  Rice
 808  Sammie Wagner             =  +1.40      260  |   +2.00  296 |   -0.61 2203 |   +5.39 1029 |  San Diego
 809  Meri Kanerva              =  +1.40      359  |   +0.55 1057 |   +0.85  742 |   +6.12  975 |  Xavier
 810  Trystan James             =  +1.39      218  |   +1.72  400 |   -0.32 1926 |   +0.31 1454 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Ava Miles                 =  +1.39      129  |   +1.05  719 |   +0.35 1197 |  +28.94  150 |  Nebraska
 812  Jailynn Brill             =  +1.39      207  |   +0.44 1143 |   +0.95  660 |   +0.69 1414 |  East Texas A&M
 813  Paris Gilmore             =  +1.39      105  |   +0.67  965 |   +0.71  850 |   +8.05  843 |  Marshall
 814  Rayna Williams            =  +1.38      152  |   -0.79 2285 |   +2.17  133 |   -3.00 1705 |  A&M-Corpus Christi
 815  Maddy Potts               =  +1.38      174  |   +0.20 1317 |   +1.18  535 |   -1.80 1616 |  Saint Joseph's
 816  Candace Kpetikou          =  +1.37      313  |   +0.90  805 |   +0.48 1076 |  +11.45  658 |  UCF
 817  Kamie Ellis               =  +1.37      138  |   +1.45  507 |   -0.08 1660 |   +5.83  992 |  Ohio
 818  Kennedy Henry             =  +1.37      390  |   +2.13  264 |   -0.76 2343 |   +0.62 1420 |  Villanova
 819  Tish Blackwood            =  +1.37      159  |   -0.31 1825 |   +1.67  310 |  +12.98  599 |  Austin Peay
 820  Dee Alexander             =  +1.36      208  |   +1.46  506 |   -0.10 1673 |   +7.29  899 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Xamiya Walton             =  +1.36      180  |   +1.32  570 |   +0.04 1525 |   +5.28 1037 |  Northwestern
 822  Bri Robinson              =  +1.36      194  |   +0.77  891 |   +0.59  969 |  +10.85  692 |  South Dakota
 823  Camryn Tade               =  +1.36      337  |   +1.12  664 |   +0.23 1304 |   +3.94 1146 |  Army West Point
 824  Arianna Roberson          =  +1.35      156  |   +0.71  939 |   +0.65  910 |  +12.92  602 |  Duke
 825  Ni'Kiah Chesterfield      =  +1.35      192  |   +1.20  627 |   +0.15 1398 |   +7.10  910 |  Marshall
 826  Reganne Reardon           =  +1.34      234  |   +1.23  614 |   +0.11 1456 |   +4.17 1127 |  Army West Point
 827  Loghan Johnson            =  +1.34      171  |   +0.64  990 |   +0.70  860 |  +12.74  609 |  UNCW
 828  Jada Kendrick             =  +1.33      183  |   -0.55 2070 |   +1.89  227 |   +5.61 1007 |  Howard
 829  Paulina Hernandez         =  +1.33      191  |   +1.06  706 |   +0.27 1267 |   +4.64 1087 |  Youngstown St.
 830  Carmen Morales Romero     =  +1.33      175  |   +1.52  473 |   -0.19 1780 |  +11.73  648 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Sara Mangan               =  +1.33      220  |   +1.62  441 |   -0.29 1888 |   +9.83  744 |  Portland
 832  Michelle Ugwah            =  +1.32      161  |   -0.05 1563 |   +1.37  428 |   +5.82  994 |  Eastern Ky.
 833  Louis Volker              =  +1.32      361  |   +1.76  385 |   -0.44 2042 |   +8.41  823 |  DePaul
 834  Destiny Bynum-Johnson     =  +1.32      236  |   +1.00  745 |   +0.32 1231 |   +0.20 1458 |  Howard
 835  Olivia Downs              =  +1.31      232  |   +0.54 1066 |   +0.77  797 |   +7.55  877 |  South Dakota
 836  De'Naya Rippey            =  +1.31      204  |   +1.65  429 |   -0.34 1949 |  +10.39  713 |  Duquesne
 837  McKenna Murphy            =  +1.31      283  |   +1.27  600 |   +0.04 1520 |  +13.03  592 |  Colorado St.
 838  Aubrey Shaw               =  +1.30      173  |   +0.03 1497 |   +1.27  469 |   +6.49  947 |  Harvard
 839  Shelley Duchemin          =  +1.30      167  |   -0.06 1573 |   +1.36  431 |   +2.15 1289 |  Seattle U
 840  Trinity Moore             =  +1.30      257  |   +0.58 1038 |   +0.72  841 |   +7.68  868 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Taija Sta. Maria          =  +1.30      262  |   -0.27 1785 |   +1.57  335 |   +3.04 1218 |  Pepperdine
 842  Kennedy Umeh              =  +1.30       94  |   +0.10 1416 |   +1.19  516 |   +3.48 1181 |  Stanford
 843  Lauren Bailey             =  +1.29      129  |   +0.04 1483 |   +1.25  486 |  +17.53  438 |  Furman
 844  Kinley Lewis              =  +1.29      156  |   -0.08 1589 |   +1.37  427 |   +9.60  761 |  James Madison
 845  Asha Sra                  =  +1.29      167  |   -0.62 2126 |   +1.90  222 |  +19.41  381 |  Tulane
 846  McKinley Willardson       =  +1.29      188  |   -0.86 2328 |   +2.14  140 |   +9.63  758 |  California Baptist
 847  Addie Biel                =  +1.28      153  |   +1.05  715 |   +0.23 1308 |   +4.77 1078 |  App State
 848  Lucía Martínez López      =  +1.28      160  |   +0.69  953 |   +0.59  964 |  +15.64  499 |  Miami (OH)
 849  Carmen Richardson         =  +1.28      211  |   -1.36 2677 |   +2.63   67 |   +5.01 1058 |  ETSU
 850  Eva Agba                  =  +1.28      245  |   +0.83  843 |   +0.45 1108 |   +9.36  773 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Devin Cosgriff            =  +1.28       82  |   +0.99  750 |   +0.29 1253 |  +35.06   66 |  Michigan
 852  Viki Matulevicius         =  +1.28      133  |   +0.69  945 |   +0.58  979 |   +3.01 1223 |  Towson
 853  Emily Robinson            =  +1.28      378  |   +1.29  587 |   -0.02 1591 |  +11.28  665 |  Arkansas
 854  Ashleigh Battle           =  +1.27      200  |   -0.26 1777 |   +1.54  351 |   -7.43 2042 |  Charleston So.
 855  Elina Aarnisalo           =  +1.27      183  |   +1.51  487 |   -0.23 1833 |  +13.19  588 |  UCLA
 856  Kylie Ray                 =  +1.26      340  |   +1.44  515 |   -0.18 1763 |   +4.24 1118 |  San Diego
 857  Jasmyn Lott               =  +1.26      283  |   +0.88  816 |   +0.38 1171 |   -1.03 1561 |  UNLV
 858  Amanda Muse               =  +1.26       88  |   +0.56 1053 |   +0.70  859 |  +21.59  323 |  UCLA
 859  Torin Rogers              =  +1.26      218  |   -0.15 1658 |   +1.41  406 |   +0.33 1449 |  App State
 860  Kendall Hendrix           =  +1.26      210  |   +0.15 1369 |   +1.10  573 |   -1.84 1621 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Anna Liepina              =  +1.25      135  |   +0.91  788 |   +0.34 1203 |  +23.27  275 |  Miami (FL)
 862  Courtenay Lee             =  +1.25      103  |   +0.07 1457 |   +1.18  527 |   -7.52 2049 |  Southeast Mo. St.
 863  Lynn Peters               =  +1.25      103  |   +1.03  725 |   +0.21 1326 |   +5.87  989 |  Liberty
 864  Natalie Picton            =  +1.24      323  |   -0.09 1596 |   +1.33  447 |   +6.69  936 |  Sacramento St.
 865  Emilie Bessell            =  +1.24      232  |   +0.81  859 |   +0.43 1127 |   +5.43 1025 |  Davidson
 866  Maggie Hutka              =  +1.24      204  |   +0.37 1186 |   +0.87  729 |   +5.25 1042 |  Idaho St.
 867  Karina Gordon             =  +1.24      194  |   +0.90  802 |   +0.34 1206 |   +1.62 1339 |  FGCU
 868  Elena Alvarez Castellanos =  +1.23      240  |   +0.19 1334 |   +1.05  611 |   +3.29 1197 |  Davidson
 869  Jessica Petrie            =  +1.23      188  |   +0.46 1120 |   +0.77  800 |  +15.67  497 |  Indiana
 870  Gerda Raulusaityte        =  +1.23      215  |   +0.56 1050 |   +0.67  887 |   +3.49 1180 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Talayah Walker            =  +1.23      323  |   +1.33  563 |   -0.11 1686 |   +4.81 1074 |  Georgia Tech
 872  Lyriq Mastin              =  +1.22      174  |   +0.08 1439 |   +1.14  553 |   +2.29 1276 |  Tennessee Tech
 873  Ella Johnson              =  +1.22      140  |   -0.28 1790 |   +1.50  369 |   +1.53 1344 |  Montana St.
 874  Amandine Amorich          =  +1.22      201  |   -0.43 1947 |   +1.65  315 |   +3.66 1171 |  Loyola Maryland
 875  Natalia Martinez          =  +1.22      354  |   +0.44 1137 |   +0.78  794 |   +3.53 1178 |  San Diego St.
 876  Claudia Acin              =  +1.22      113  |   +1.92  321 |   -0.70 2298 |   +2.47 1256 |  Liberty
 877  Zara Russell              =  +1.22      164  |   +1.01  741 |   +0.21 1332 |  +16.87  462 |  California
 878  London Caldwell           =  +1.21      142  |   +1.10  677 |   +0.12 1443 |   +4.32 1109 |  Delaware
 879  Amber Bullard             =  +1.21      222  |   +0.36 1193 |   +0.85  746 |   +5.51 1018 |  Cincinnati
 880  Ashlyn Rean               =  +1.21      198  |   +0.56 1049 |   +0.64  912 |  +12.54  617 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Hodaya Kabada             =  +1.21      119  |   +0.64  994 |   +0.57  988 |   +4.12 1133 |  CSUN
 882  Jasleen Green             =  +1.21      254  |   +1.97  307 |   -0.76 2347 |   +4.06 1138 |  Arizona
 883  Sienna Wolfe              =  +1.20      143  |   +1.65  430 |   -0.45 2051 |   +2.79 1234 |  Wofford
 884  Keiara Curtis             =  +1.20      158  |   +0.48 1104 |   +0.71  851 |   +1.11 1378 |  New Mexico
 885  Kayla Cooper              =  +1.20      354  |   +1.09  686 |   +0.11 1454 |   +7.38  889 |  Southern Ill.
 886  Grace McDonough           =  +1.19      254  |   +0.90  807 |   +0.29 1249 |   +8.70  810 |  James Madison
 887  Kynnedi Davis             =  +1.18      267  |   +1.37  544 |   -0.18 1770 |   +7.58  875 |  Southern Ill.
 888  Keira Lindemans           =  +1.18      107  |   +1.21  621 |   -0.03 1599 |   +5.23 1044 |  Oregon St.
 889  Jordana Codio             =  +1.18      189  |   +0.29 1263 |   +0.90  704 |  +14.44  540 |  Georgia
 890  Brooke Wilson             =  +1.18      266  |   -0.13 1634 |   +1.31  455 |   +4.41 1100 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Nasi Simmons              =  +1.18      162  |   +0.44 1135 |   +0.74  832 |   +7.12  909 |  Columbia
 892  Marta Guilera             =  +1.18      179  |   -0.01 1534 |   +1.19  522 |   +0.36 1447 |  Winthrop
 893  Imani Lester              =  +1.18      183  |   -0.28 1799 |   +1.46  384 |  +15.84  491 |  Rutgers
 894  Aniss Tagayi              =  +1.17      253  |   +0.90  800 |   +0.27 1271 |   -2.34 1659 |  Ball St.
 895  Atlee Vanesko             =  +1.17       98  |   +0.91  787 |   +0.26 1278 |  +26.59  204 |  Ohio St.
 896  Amiya Moses               =  +1.17      183  |   +0.39 1178 |   +0.78  793 |   -2.61 1681 |  La Salle
 897  Grace Ndubueze            =  +1.16      105  |   -0.34 1849 |   +1.50  367 |  +21.32  331 |  Mississippi St.
 898  Trynce Taylor             =  +1.16      188  |   -0.96 2414 |   +2.12  153 |  +11.00  681 |  James Madison
 899  Emmie Streams-Stevens     =  +1.16      204  |   +1.06  707 |   +0.10 1470 |   -3.08 1714 |  Maine
 900  Tessa Grady               =  +1.16      231  |   +1.53  471 |   -0.37 1980 |   +1.92 1313 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Maliyah Meeks             =  +1.16      126  |   +0.67  968 |   +0.48 1067 |   -0.49 1508 |  Troy
 902  Kailyn Gilbert            =  +1.16      353  |   +0.08 1441 |   +1.08  584 |  +12.17  628 |  Texas A&M
 903  Oshauna Holland           =  +1.15      241  |   +1.90  330 |   -0.75 2339 |   +8.78  808 |  Wake Forest
 904  Maren Westin              =  +1.14      126  |   +0.46 1125 |   +0.69  866 |   +7.77  861 |  Green Bay
 905  McKynnlie Dalan           =  +1.14      184  |   +0.61 1013 |   +0.54 1007 |   +6.34  959 |  Gonzaga
 906  Stephanie Okechukwu       =  +1.14      160  |   -0.20 1706 |   +1.34  439 |  +15.69  495 |  Texas Tech
 907  Rylie Hite                =  +1.14      186  |   +1.27  594 |   -0.14 1727 |   -2.01 1635 |  East Carolina
 908  Toby Nweke                =  +1.14       95  |   -0.19 1692 |   +1.32  449 |  +12.09  633 |  Princeton
 909  Ava Leroux                =  +1.13      203  |   +1.08  688 |   +0.05 1515 |   +4.33 1107 |  Robert Morris
 910  Gabriella Kelley          =  +1.13      127  |   +0.63  998 |   +0.50 1046 |   +9.54  762 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Kaliyah Sain              =  +1.13      303  |   +1.09  679 |   +0.04 1526 |   -3.97 1778 |  Maine
 912  Jahda Denis               =  +1.13      346  |   +1.68  418 |   -0.55 2150 |   +7.02  913 |  Saint Louis
 913  Summer Yancy              =  +1.13      335  |   +0.29 1257 |   +0.84  750 |   +4.87 1065 |  George Mason
 914  Grace Mbugua              =  +1.13      123  |   +0.73  917 |   +0.39 1157 |  +27.13  187 |  Louisville
 915  Ella Trinkaus             =  +1.13      159  |   +0.07 1455 |   +1.06  599 |   +6.12  976 |  St. Bonaventure
 916  Katie Reed                =  +1.12      146  |   +0.90  798 |   +0.22 1316 |  +13.45  579 |  Murray St.
 917  Amiyah Reynolds           =  +1.12      129  |   +0.81  863 |   +0.31 1234 |   +2.41 1262 |  UT Arlington
 918  Kate Novik                =  +1.12      256  |   +0.16 1361 |   +0.96  656 |  +10.43  709 |  South Fla.
 919  Nohealani Stores          =  +1.12       92  |   -0.10 1606 |   +1.22  506 |  +11.65  652 |  UC Irvine
 920  Emma Leon                 =  +1.12      108  |   +0.99  749 |   +0.13 1426 |   +3.43 1186 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Lilah Moore               =  +1.12      120  |   +0.03 1493 |   +1.08  577 |   +0.37 1446 |  Northern Colo.
 922  Kristen McMillan          =  +1.12      237  |   +0.36 1201 |   +0.76  807 |   +5.56 1014 |  Indiana St.
 923  Gabbie Grooms             =  +1.12      198  |   +0.73  924 |   +0.39 1162 |  +10.97  682 |  Chattanooga
 924  Tierney Madigan           =  +1.11      295  |   +1.80  368 |   -0.68 2271 |   -3.02 1707 |  Milwaukee
 925  Heloisa Carrera           =  +1.11      213  |   +0.31 1244 |   +0.80  780 |  +21.75  313 |  Arizona St.
 926  Ellie McDermid            =  +1.11      352  |   +0.05 1472 |   +1.06  595 |   +1.04 1386 |  Bradley
 927  Kendall Carruthers        =  +1.11      222  |   +0.04 1491 |   +1.08  585 |   +0.99 1389 |  Toledo
 928  Olivia Johnston           =  +1.11      217  |   -0.11 1619 |   +1.22  507 |   -0.92 1545 |  Lehigh
 929  Theresa Hagans            =  +1.11      401  |   -0.11 1621 |   +1.22  505 |   +5.80  996 |  SMU
 930  Jade Jones                =  +1.11      255  |   -0.50 2020 |   +1.61  324 |   +6.25  966 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Quanirah Montague         =  +1.11      191  |   +0.26 1283 |   +0.85  745 |   +8.01  849 |  Auburn
 932  Ava Schmidt               =  +1.10      109  |   +0.58 1035 |   +0.52 1023 |  +16.43  472 |  Santa Clara
 933  Alexis Cortez             =  +1.10      301  |   +0.87  820 |   +0.23 1310 |   +4.59 1091 |  Air Force
 934  Camryn Collins            =  +1.10      217  |   +0.57 1046 |   +0.53 1010 |   +4.45 1098 |  Northeastern
 935  Ashlynn Brooke            =  +1.10      191  |   +0.94  775 |   +0.16 1384 |   +1.93 1311 |  NIU
 936  Reyleigh Hess             =  +1.10      228  |   +0.86  824 |   +0.24 1302 |  +10.08  725 |  California Baptist
 937  Sophia Gregory            =  +1.10      200  |   -0.69 2205 |   +1.79  263 |   -0.60 1520 |  Liberty
 938  Tessa Liggio              =  +1.09      267  |   +1.38  534 |   -0.29 1890 |   +2.51 1252 |  Bucknell
 939  Laylah Reese              =  +1.09      232  |   -0.25 1764 |   +1.34  438 |   -2.59 1677 |  Central Ark.
 940  Alyssa Koerkenmeier       =  +1.09      270  |   -0.02 1543 |   +1.11  565 |   +7.76  863 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Brooke McLeod             =  +1.09      249  |   -0.09 1597 |   +1.18  536 |   +2.30 1274 |  Dayton
 942  Teryn Gardner             =  +1.08      316  |   +2.12  270 |   -1.03 2558 |   +3.95 1145 |  Gonzaga
 943  Izzie Harms               =  +1.08       89  |   -0.14 1648 |   +1.23  501 |  +11.24  667 |  Boise St.
 944  Amelia Pfeiffer           =  +1.08      125  |   +0.36 1199 |   +0.73  840 |   +6.29  964 |  Tennessee Tech
 945  Elli Guiney               =  +1.08      310  |   -0.32 1830 |   +1.40  411 |   +1.36 1359 |  Pepperdine
 946  Zyanna Walker             =  +1.08      249  |   +0.09 1426 |   +0.98  640 |  +12.47  620 |  Colorado
 947  Trinity Holsinger         =  +1.07       94  |   +1.23  616 |   -0.16 1750 |   +5.93  986 |  Liberty
 948  Hannah Kohn               =  +1.07      313  |   +1.05  712 |   +0.02 1553 |  +10.08  726 |  South Fla.
 949  Danae Powell              =  +1.06      234  |   -1.69 2859 |   +2.75   57 |   +6.61  940 |  LMU (CA)
 950  Raiane Dos Santos         =  +1.06      158  |   +0.83  848 |   +0.24 1301 |   +4.87 1064 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Elyn Bowers               =  +1.06      270  |   +1.75  391 |   -0.69 2277 |   +2.66 1242 |  Eastern Wash.
 952  Ayala Oren                =  +1.06      327  |   +0.68  959 |   +0.38 1169 |   +8.35  825 |  Duquesne
 953  Kobe Johnson              =  +1.06      112  |   +0.69  946 |   +0.37 1180 |   +5.45 1023 |  UTEP
 954  Noa Morro                 =  +1.05      149  |   -0.33 1841 |   +1.38  417 |  +32.70   93 |  LSU
 955  Jaida Civil               =  +1.05      236  |   +0.17 1351 |   +0.88  716 |  +16.71  466 |  Ole Miss
 956  Eleonora Villa            =  +1.05      301  |   -0.02 1542 |   +1.07  591 |   -4.43 1811 |  Washington St.
 957  Bergan Kinnebrew          =  +1.05      221  |   +0.48 1105 |   +0.57  992 |   -1.45 1594 |  UNLV
 958  Chloe Dix                 =  +1.05      142  |   +0.97  760 |   +0.08 1490 |   +5.68 1003 |  Columbia
 959  Nile Muguira Orbe         =  +1.04      108  |   +0.27 1279 |   +0.77  798 |   +2.65 1243 |  Western Mich.
 960  Shannon Blacher           =  +1.04      210  |   +0.11 1412 |   +0.93  672 |   -9.49 2194 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Yasmeen Schmidt           =  +1.04      178  |   +0.72  927 |   +0.31 1232 |   +8.55  818 |  Grand Canyon
 962  Haven Ford                =  +1.03      288  |   +2.22  238 |   -1.18 2663 |   +7.63  872 |  Murray St.
 963  Ines Garcia Monje         =  +1.03      145  |   +0.29 1264 |   +0.75  824 |   +5.43 1026 |  Davidson
 964  Tiara Bellamy             =  +1.03      211  |   +0.43 1150 |   +0.60  954 |  +10.11  723 |  UMBC
 965  Dany Diaz                 =  +1.03      184  |   -0.15 1656 |   +1.18  534 |   +8.68  813 |  Siena
 966  Marisa Frost              =  +1.03      247  |   +1.92  324 |   -0.89 2446 |   -1.21 1579 |  North Dakota St.
 967  Nicole Torresani          =  +1.02      328  |   +0.13 1387 |   +0.89  707 |   +7.85  859 |  VCU
 968  Fiona Hastick             =  +1.02      306  |   +0.40 1170 |   +0.63  930 |   +3.30 1196 |  Army West Point
 969  Aima Ofunrein             =  +1.02      246  |   +1.32  572 |   -0.30 1904 |   +1.34 1361 |  Brown
 970  Sophie Hawkinson          =  +1.02      201  |   +0.81  860 |   +0.21 1338 |   -0.98 1552 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Terrayah McCoy            =  +1.02      197  |   +1.77  382 |   -0.75 2342 |   -2.08 1645 |  East Texas A&M
 972  Caitlin Staley            =  +1.02      116  |   +1.15  656 |   -0.13 1716 |  +30.34  125 |  Alabama
 973  Angela Williams           =  +1.02      220  |   +0.68  955 |   +0.33 1210 |   +8.49  821 |  UMBC
 974  Nastja Claessens          =  +1.01      417  |   -0.40 1917 |   +1.41  405 |  +12.99  598 |  Kansas St.
 975  Kaitlin Cassidy           =  +1.01      175  |   +0.94  770 |   +0.07 1499 |   -2.06 1643 |  SIUE
 976  Ava Andrews               =  +1.01      224  |   +0.81  862 |   +0.20 1347 |   +0.17 1461 |  Delaware
 977  Monet Dance               =  +1.01      175  |   +0.36 1198 |   +0.65  903 |   +6.24  969 |  William & Mary
 978  Anaiah Jenkins            =  +1.01      118  |   +0.06 1461 |   +0.95  663 |   +2.03 1299 |  Radford
 979  Alayna Rocco              =  +1.01      151  |   +0.30 1253 |   +0.71  848 |   +5.36 1033 |  Harvard
 980  Rieyan DeSouze            =  +1.01      154  |   +0.09 1429 |   +0.92  682 |  +14.72  525 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Lauren Jacobs             =  +1.01      146  |   +0.35 1209 |   +0.66  895 |  +19.82  372 |  Ole Miss
 982  Izzy Sullivan             =  +1.01      133  |   +0.54 1068 |   +0.47 1086 |   -3.05 1710 |  Nevada
 983  Aimee Michel              =  +1.01      304  |   +0.73  923 |   +0.28 1259 |   +7.65  869 |  New Mexico St.
 984  Vanessa Harris            =  +1.00      289  |   +0.32 1229 |   +0.68  869 |   +4.83 1069 |  Florida
 985  Kayla Mount               =  +1.00      158  |   +0.84  837 |   +0.16 1387 |  +11.34  661 |  Western Caro.
 986  Ashleigh Connor           =  +1.00      287  |   +0.64  988 |   +0.35 1190 |  +12.48  619 |  Iowa St.
 987  Jayden McBride            =  +1.00      144  |   +1.13  663 |   -0.13 1715 |   +3.06 1216 |  App State
 988  Naomy Zonzon-Huyghe       =  +0.99      174  |   -0.41 1929 |   +1.40  407 |   +8.32  826 |  UC Santa Barbara
 989  Anala Nelson              =  +0.99      251  |   +0.16 1363 |   +0.83  759 |   +4.65 1085 |  ETSU
 990  Olivia Schmitt            =  +0.99       97  |   +0.28 1272 |   +0.71  853 |  +17.94  425 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Edie Clarke               =  +0.99      224  |   -0.55 2072 |   +1.54  348 |  +13.47  578 |  Clemson
 992  Tahira Muhammad           =  +0.99      141  |   +0.74  905 |   +0.24 1292 |   +6.97  918 |  Dartmouth
 993  Nataliyah Gray            =  +0.98      170  |   -0.10 1613 |   +1.09  576 |  +17.25  448 |  Tulane
 994  Aspen Caldwell            =  +0.98      314  |   +0.30 1249 |   +0.68  872 |   +4.31 1112 |  Idaho St.
 995  Xiao Zhang                =  +0.98      157  |   +0.45 1131 |   +0.53 1009 |  +14.99  513 |  Iowa St.
 996  Lana McCarthy             =  +0.98      146  |   +0.09 1435 |   +0.90  703 |   +7.52  879 |  Fairfield
 997  Jada Hunter               =  +0.98      193  |   -0.46 1974 |   +1.44  391 |   +9.93  733 |  Fresno St.
 998  Jalayah Ingram            =  +0.98      154  |   +1.24  607 |   -0.27 1868 |  +14.38  545 |  Texas Tech
 999  J'Niya Weaver             =  +0.97      167  |   +1.19  631 |   -0.22 1810 |   -1.41 1592 |  Jacksonville
1000  Francie Morris            =  +0.97      212  |   +0.25 1288 |   +0.72  845 |   -5.83 1924 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Lydia Ledford             =  +0.97      181  |   -0.75 2244 |   +1.72  294 |  +10.91  688 |  Chattanooga
1002  Amaia Jackson             =  +0.97       91  |   +1.19  630 |   -0.22 1813 |  +20.60  353 |  Clemson
1003  Sara Caetano              =  +0.97      214  |   +1.13  661 |   -0.16 1747 |   +3.69 1166 |  Bowling Green
1004  Jada Gay                  =  +0.97      170  |   -0.22 1729 |   +1.19  518 |  +10.96  683 |  Southern Miss.
1005  Gabby White               =  +0.97      224  |   +1.02  734 |   -0.05 1630 |  +10.66  699 |  North Carolina
1006  Julia Coleman             =  +0.97      257  |   +1.61  442 |   -0.64 2230 |   +8.00  850 |  UIC
1007  Princess Okafor Nweze     =  +0.97      142  |   +0.63  996 |   +0.34 1209 |   +0.80 1399 |  CSUN
1008  Believe Tshibangu         =  +0.97      169  |   +0.52 1081 |   +0.44 1114 |   -7.52 2047 |  Eastern Mich.
1009  Asha Nightingale          =  +0.96      130  |   +0.42 1152 |   +0.54 1006 |   +6.63  938 |  Davidson
1010  Abby Tuttle               =  +0.96      243  |   +0.92  781 |   +0.04 1519 |  -11.86 2346 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Gina Nikola Pirjak        =  +0.96      224  |   -0.60 2115 |   +1.55  341 |  +15.63  500 |  Tulsa
1012  Evyn Carrier              =  +0.94      143  |   +1.17  641 |   -0.23 1825 |   +9.86  738 |  UIC
1013  Brittany Harshaw          =  +0.94      304  |   +0.53 1075 |   +0.41 1146 |   +9.87  737 |  Kansas
1014  Spela Brecelj             =  +0.94      267  |   +0.73  922 |   +0.21 1330 |   +9.18  785 |  California Baptist
1015  Athena Tomlinson          =  +0.94      406  |   +0.30 1247 |   +0.63  923 |   +4.73 1079 |  Boston College
1016  Stella Szabo              =  +0.94      169  |   +1.24  610 |   -0.30 1909 |   -5.30 1876 |  Pacific
1017  Ella Ryan                 =  +0.93      128  |   -0.15 1653 |   +1.08  583 |  +23.01  285 |  Arizona St.
1018  Jazzy Wilkerson           =  +0.93      193  |   -0.41 1926 |   +1.34  437 |   +5.09 1050 |  Idaho St.
1019  Khloe Ford                =  +0.93      270  |   +1.45  510 |   -0.51 2111 |   +6.36  957 |  Missouri
1020  Vivian Iwuchukwu          =  +0.93      269  |   +1.38  531 |   -0.45 2052 |   +3.93 1148 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Mikayla Werner            =  +0.93      221  |   -0.67 2181 |   +1.60  326 |   +3.83 1156 |  St. Thomas (MN)
1022  Tanyuel Welch             =  +0.93      257  |   +1.72  397 |   -0.79 2375 |   +6.67  937 |  Missouri
1023  Kennedy Langham           =  +0.93      106  |   -0.41 1928 |   +1.34  443 |   +3.03 1222 |  Southern Miss.
1024  Sofia Munoz               =  +0.93      141  |   +1.13  660 |   -0.21 1801 |  +11.10  677 |  Georgia Tech
1025  Kayl Petersen             =  +0.92      280  |   +1.07  702 |   -0.15 1738 |   +1.86 1320 |  Marquette
1026  Martina Boba              =  +0.92      229  |   +0.46 1122 |   +0.46 1096 |   +6.83  925 |  Bryant
1027  Sela Klein                =  +0.92       83  |   +0.19 1335 |   +0.73  836 |   +3.66 1170 |  Brown
1028  Nila Giraud               =  +0.92      134  |   +0.34 1215 |   +0.58  981 |   +8.30  828 |  Siena
1029  Brianna Mead              =  +0.92      189  |   +0.90  804 |   +0.02 1548 |   +1.12 1377 |  North Florida
1030  Gabriela Escorial Ferrero =  +0.92      145  |   +0.17 1348 |   +0.74  826 |   +4.66 1084 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Hayven Smith              =  +0.91      191  |   +1.25  605 |   -0.33 1937 |   +3.14 1211 |  Western Ky.
1032  Piper Engelby             =  +0.91      292  |   -0.25 1765 |   +1.16  541 |   +5.73 1000 |  NJIT
1033  Sydney Bass               =  +0.91      199  |   +0.07 1447 |   +0.83  753 |   +3.09 1214 |  Loyola Maryland
1034  Deniya Prawl              =  +0.91      127  |   -0.35 1864 |   +1.26  478 |  +22.91  287 |  Louisville
1035  Regan Williams            =  +0.90      144  |   +0.68  956 |   +0.22 1317 |   +8.13  837 |  Kansas
1036  Anna Foley                =  +0.90      191  |   +0.58 1040 |   +0.32 1227 |   +2.32 1271 |  Villanova
1037  Maria Konstantinidou      =  +0.89      100  |   +0.30 1252 |   +0.59  965 |   +5.87  990 |  San Diego St.
1038  Nicole Ogun               =  +0.89      255  |   +0.24 1296 |   +0.65  906 |   -9.09 2168 |  Utah St.
1039  Kiera Pemberton           =  +0.89      244  |   +0.74  915 |   +0.15 1399 |   +5.72 1001 |  San Diego
1040  Joanie Quinn              =  +0.89      237  |   +0.32 1234 |   +0.57  989 |   -5.20 1865 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Alicia Mitchell           =  +0.88      100  |   +0.68  954 |   +0.20 1345 |   +8.85  803 |  Columbia
1042  Grace Slaughter           =  +0.88      395  |   +2.13  266 |   -1.24 2697 |   +6.76  929 |  Missouri
1043  Heidur Karlsdottir        =  +0.88      156  |   +0.83  845 |   +0.05 1511 |  +14.57  534 |  Colorado St.
1044  Ashley Redd               =  +0.88      208  |   -0.55 2066 |   +1.43  397 |   +1.61 1340 |  Binghamton
1045  Madison Howard            =  +0.88      185  |   +1.17  643 |   -0.29 1901 |   +9.08  792 |  Syracuse
1046  Caterina Piatti           =  +0.88      298  |   +1.34  561 |   -0.46 2059 |   +8.10  838 |  Virginia
1047  Kloe Froebe               =  +0.87      292  |   +1.11  670 |   -0.23 1834 |  +13.25  585 |  Colorado St.
1048  Cerina Rolle              =  +0.87      294  |   +0.94  772 |   -0.06 1641 |   -1.11 1569 |  FGCU
1049  Hilary Behrens            =  +0.87       95  |   +1.40  526 |   -0.52 2123 |   +3.37 1191 |  South Dakota St.
1050  Haeli Tart                =  +0.87      108  |   -0.17 1681 |   +1.04  615 |   +8.81  805 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jadyn Atchison            =  +0.87      200  |   +1.42  524 |   -0.55 2146 |   -1.23 1581 |  App State
1052  Kam Herring               =  +0.86      106  |   +1.00  746 |   -0.14 1726 |   +6.08  980 |  Marquette
1053  Delilah Soltys            =  +0.86      253  |   -0.33 1845 |   +1.19  514 |   +6.50  945 |  James Madison
1054  Casey Harter              =  +0.86      355  |   +2.05  288 |   -1.19 2666 |   +2.46 1258 |  Northwestern
1055  Jenna Lawrence            =  +0.86       89  |   +0.87  818 |   -0.01 1584 |  +18.38  411 |  Clemson
1056  Vivien Nejašmić           =  +0.86      211  |   -0.58 2097 |   +1.44  393 |   -2.38 1662 |  La Salle
1057  Mauriana Hashemian-Orr    =  +0.86       90  |   +0.23 1308 |   +0.63  924 |  +14.03  555 |  UC Santa Barbara
1058  Courtney Smith            =  +0.85      156  |   +1.01  740 |   -0.16 1746 |   -5.17 1862 |  Morehead St.
1059  Sofia Alonso              =  +0.85      318  |   +1.93  316 |   -1.08 2595 |   +8.02  846 |  California Baptist
1060  J'Adore Young             =  +0.85      309  |   +1.06  705 |   -0.22 1806 |   -4.31 1805 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Kate Wernli               =  +0.85      191  |   +0.84  838 |   +0.01 1564 |   -0.99 1554 |  New Mexico
1062  Tamya Smith               =  +0.85      197  |   +1.75  389 |   -0.90 2452 |   +1.22 1370 |  Memphis
1063  Krista Lukasevica         =  +0.85      160  |   +0.24 1294 |   +0.60  953 |   +4.86 1067 |  UTEP
1064  Stella Sakalas            =  +0.85      101  |   +1.58  449 |   -0.73 2315 |  +18.28  416 |  BYU
1065  Maggie Taylor             =  +0.84      104  |   +0.40 1164 |   +0.44 1118 |   -3.08 1712 |  Drake
1066  Kate Amelotte             =  +0.84      134  |   -0.63 2135 |   +1.47  382 |   +3.69 1164 |  Creighton
1067  Ashley Singhateh          =  +0.84      314  |   +0.80  874 |   +0.04 1531 |   +1.80 1324 |  Indiana St.
1068  Ines Bettencourt          =  +0.84      332  |   -0.14 1644 |   +0.97  648 |   +3.04 1221 |  Gonzaga
1069  E'Marriha Johnson         =  +0.83      149  |   +1.54  466 |   -0.70 2296 |  +12.11  632 |  Louisiana Tech
1070  Praise Egharevba          =  +0.83      126  |   +0.37 1190 |   +0.46 1090 |   +2.92 1226 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Shakira Gresham           =  +0.83      156  |   -0.22 1723 |   +1.05  609 |   -2.19 1647 |  Longwood
1072  Pien Steenbergen          =  +0.83      156  |   -0.03 1548 |   +0.85  737 |  +11.27  666 |  Texas A&M
1073  Amirah Anderson           =  +0.83      278  |   +1.81  364 |   -0.99 2524 |  +21.03  342 |  Alabama
1074  CJ Latta                  =  +0.82      173  |   +0.97  764 |   -0.15 1734 |   +3.46 1182 |  Boise St.
1075  Simone Pelish             =  +0.82      197  |   +1.27  598 |   -0.45 2045 |   +3.23 1205 |  Villanova
1076  Tristen Taylor            =  +0.82      265  |   +0.50 1095 |   +0.32 1229 |   +6.84  924 |  Temple
1077  Tatum West                =  +0.82      201  |   +0.38 1181 |   +0.44 1115 |   -2.19 1648 |  Northern Colo.
1078  Janessa Kelley            =  +0.82      136  |   -0.02 1541 |   +0.83  756 |   -9.18 2177 |  Alabama A&M
1079  Justice Tramble           =  +0.81      184  |   +1.35  556 |   -0.53 2135 |   +4.86 1066 |  Northeastern
1080  Natalie Fox               =  +0.81      189  |   -0.67 2184 |   +1.48  375 |   +4.84 1068 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Brianne Bailey            =  +0.81      100  |   +0.44 1145 |   +0.38 1176 |   -0.67 1527 |  Montana St.
1082  Naya Ojukwu               =  +0.81      133  |   +0.70  940 |   +0.11 1455 |  +16.12  480 |  California
1083  Alannah Nerocker          =  +0.81      140  |   -1.05 2473 |   +1.86  239 |   -0.46 1504 |  Bethune-Cookman
1084  Jocelyn Schiller          =  +0.81      229  |   +0.58 1036 |   +0.23 1312 |   -0.96 1551 |  North Dakota St.
1085  Shakara McCline           =  +0.80      211  |   -0.15 1654 |   +0.95  661 |   +8.25  833 |  Southern Ill.
1086  Jelena Bulajic            =  +0.80      339  |   +1.27  596 |   -0.47 2066 |   +6.25  968 |  Purdue
1087  Tyonna Bailey             =  +0.80      333  |   +0.61 1010 |   +0.19 1357 |   +6.47  948 |  Saint Louis
1088  Amourie Porter            =  +0.80      268  |   +0.65  985 |   +0.15 1393 |   +8.02  845 |  South Fla.
1089  Molly Ladwig              =  +0.80      159  |   +0.06 1459 |   +0.73  833 |   +8.51  820 |  Arizona
1090  Josie Agnew               =  +0.79      272  |   -0.40 1919 |   +1.19  519 |   +6.97  919 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Bella Hasan               =  +0.79      142  |   +0.74  914 |   +0.05 1513 |   +1.25 1368 |  Southern Utah
1092  Francesca Baldassarre     =  +0.79       84  |   +0.13 1389 |   +0.66  898 |  +24.46  252 |  Virginia Tech
1093  Jovi Lefotu               =  +0.79      208  |   -0.63 2131 |   +1.42  399 |   -3.46 1742 |  Hawaii
1094  Reagan Wilson             =  +0.79      151  |   +0.70  942 |   +0.09 1479 |   +2.59 1247 |  Toledo
1095  Sarah Owona               =  +0.79      224  |   +0.64  991 |   +0.15 1402 |   +8.89  800 |  Chattanooga
1096  Kya Hurt                  =  +0.78      119  |   +1.09  678 |   -0.31 1914 |  +13.81  563 |  UCF
1097  Jim'Miyah Branton         =  +0.78      187  |   -0.48 2002 |   +1.27  471 |   +9.91  734 |  Austin Peay
1098  Jessica Ajayi             =  +0.78      135  |   +0.73  916 |   +0.04 1518 |   +8.00  851 |  San Diego
1099  Brooke Winchester         =  +0.78      145  |   +0.42 1154 |   +0.36 1185 |   +1.36 1360 |  North Florida
1100  Kendall Perry             =  +0.78      119  |   -0.22 1731 |   +1.00  632 |  +12.11  631 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Adriana Robles            =  +0.77      248  |   +0.11 1407 |   +0.66  894 |   -2.59 1679 |  UTSA
1102  Macy Spencer              =  +0.77      360  |   -0.39 1903 |   +1.16  546 |   +6.69  935 |  VCU
1103  Kyra Anderson             =  +0.77      193  |   +0.79  878 |   -0.02 1594 |  +19.30  383 |  Texas St.
1104  Tatum Woodson             =  +0.77      173  |   -0.00 1527 |   +0.77  801 |   -6.16 1948 |  Belmont
1105  Angeliki Ziaka            =  +0.76      268  |   -0.39 1914 |   +1.16  544 |   +1.51 1347 |  UC Davis
1106  Juliana Rodger            =  +0.76      166  |   +1.83  356 |   -1.06 2588 |   -1.93 1628 |  Morehead St.
1107  Yakiya Milton             =  +0.76       89  |   +0.44 1141 |   +0.32 1223 |  +18.01  424 |  Clemson
1108  Salma Khedr               =  +0.76      222  |   -0.42 1942 |   +1.19  524 |   +7.25  903 |  UIC
1109  Shadasia Brackens         =  +0.76      234  |   +0.74  910 |   +0.02 1552 |   -1.49 1598 |  Old Dominion
1110  Savanna Creal             =  +0.76      212  |   +0.65  980 |   +0.10 1464 |   +1.91 1314 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Miriley Simon             =  +0.75      183  |   +0.78  883 |   -0.03 1606 |   -0.66 1524 |  North Dakota St.
1112  McKayla Hosley            =  +0.75      165  |   +0.69  952 |   +0.06 1506 |   -2.61 1680 |  Longwood
1113  Lilli Onnela              =  +0.74      228  |   +0.21 1313 |   +0.53 1019 |   -1.84 1620 |  Davidson
1114  Melicia Nelson            =  +0.74      156  |   +0.24 1292 |   +0.50 1051 |   +0.76 1404 |  Southern Utah
1115  Amani Jenkins             =  +0.74       89  |   +0.17 1359 |   +0.57  986 |  +23.33  272 |  Virginia Tech
1116  Rebecca Osei-Owusu        =  +0.74      273  |   +0.52 1085 |   +0.22 1318 |   -7.94 2078 |  FDU
1117  Neleigh Gessert           =  +0.74      206  |   +0.60 1018 |   +0.14 1413 |   +1.53 1343 |  Creighton
1118  JaNyla Bush               =  +0.74      192  |   -1.00 2441 |   +1.74  285 |   +5.67 1004 |  Missouri St.
1119  Peris Smith               =  +0.74      140  |   +0.09 1432 |   +0.65  904 |   -3.46 1741 |  Campbell
1120  Jayci Rath                =  +0.74      147  |   -0.20 1699 |   +0.93  669 |   +5.57 1013 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Belle Ratliff             =  +0.73      172  |   +0.38 1180 |   +0.35 1192 |   -0.23 1489 |  North Florida
1122  Allie Daniels             =  +0.73      196  |   +1.38  535 |   -0.65 2240 |   -8.79 2138 |  Wright St.
1123  Ashna Tambe               =  +0.72       82  |   +0.35 1210 |   +0.38 1173 |   +8.20  835 |  Penn
1124  Payton Muma               =  +0.72      165  |   +1.33  568 |   -0.61 2211 |   -6.31 1955 |  Wyoming
1125  Taylah Murtagh            =  +0.72      200  |   +0.08 1442 |   +0.65  909 |   -2.05 1640 |  Manhattan
1126  Mia Kalich                =  +0.72      209  |   +0.33 1219 |   +0.39 1163 |   +3.71 1162 |  Youngstown St.
1127  Kyndal Graham             =  +0.72      141  |   +0.35 1203 |   +0.37 1181 |   +6.41  953 |  North Texas
1128  Lia Anderson              =  +0.72      131  |   +0.31 1246 |   +0.41 1149 |   +6.41  955 |  Ga. Southern
1129  TeSani Green              =  +0.71       85  |   +0.13 1392 |   +0.58  977 |   -0.67 1526 |  Lamar University
1130  Kaemyn Bekemeier          =  +0.71      294  |   -0.72 2231 |   +1.44  394 |   +4.83 1070 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Morgan Trigueiro          =  +0.71      145  |   +0.43 1149 |   +0.29 1256 |   +3.13 1213 |  Southern Utah
1132  Maria Burliga             =  +0.71      234  |   -0.53 2045 |   +1.24  489 |   +9.48  765 |  San Francisco
1133  Claire Fraser             =  +0.71      278  |   +0.83  847 |   -0.11 1696 |   +0.75 1407 |  Seattle U
1134  Janae Kent                =  +0.71      286  |   +0.03 1492 |   +0.67  881 |  +10.58  705 |  Texas A&M
1135  Jorey Buwalda             =  +0.70      151  |   +0.68  958 |   +0.03 1543 |   +2.40 1266 |  Green Bay
1136  Delaney White             =  +0.70      160  |   -0.40 1922 |   +1.11  569 |   +4.24 1119 |  UC Irvine
1137  Saniya Jackson            =  +0.70      182  |   +1.37  541 |   -0.67 2255 |   -7.60 2054 |  Troy
1138  Shay Ijiwoye              =  +0.70      379  |   +0.88  814 |   -0.18 1764 |   -3.27 1721 |  Stanford
1139  Anyla Herbert             =  +0.70      262  |   +0.83  842 |   -0.13 1721 |   -0.07 1475 |  Iona
1140  Reese Zemitis             =  +0.70      290  |   +0.89  810 |   -0.20 1783 |   +1.00 1388 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Emmah McAmis              =  +0.69      255  |   +1.11  671 |   -0.42 2022 |   +3.28 1198 |  ETSU
1142  Ariella Henigan           =  +0.69      291  |   -0.46 1971 |   +1.15  550 |   -0.16 1485 |  Howard
1143  Jordan Barnes             =  +0.68       96  |   +0.82  854 |   -0.13 1725 |   +5.53 1017 |  Rider
1144  Mya Kone                  =  +0.68      299  |   -0.79 2288 |   +1.48  379 |   +2.44 1259 |  Middle Tenn.
1145  Marta Moscarella          =  +0.68      142  |   +0.82  855 |   -0.14 1729 |   +8.40  824 |  Xavier
1146  Julia Corsentino          =  +0.68      186  |   +1.02  738 |   -0.34 1944 |   -1.05 1564 |  Marist
1147  Mia Broom                 =  +0.68      350  |   +0.48 1109 |   +0.20 1348 |   +4.09 1137 |  Columbia
1148  Olivia Olson              =  +0.68      267  |   +0.32 1225 |   +0.35 1188 |   +1.68 1333 |  Marshall
1149  Meghan Schultz            =  +0.68      158  |   -0.20 1702 |   +0.88  720 |   +3.90 1150 |  Green Bay
1150  Olivia O'Meally           =  +0.67      115  |   -0.39 1900 |   +1.06  598 |   +6.91  922 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Nevaeh Parrish            =  +0.67      109  |   +1.07  696 |   -0.40 2009 |   +4.40 1102 |  Eastern Wash.
1152  Chloe Mann                =  +0.67      281  |   +0.26 1285 |   +0.41 1145 |   +3.24 1204 |  Grand Canyon
1153  Kimora Hughes             =  +0.67      157  |   -1.21 2575 |   +1.88  232 |   -2.40 1667 |  Troy
1154  Millie Pearson            =  +0.67      121  |   +0.63 1001 |   +0.04 1529 |   -6.96 2001 |  Morehead St.
1155  Tahys Da Silva            =  +0.67      238  |   -0.38 1894 |   +1.04  614 |  +10.43  708 |  Texas Tech
1156  Xai Whitfield             =  +0.67      206  |   +0.00 1519 |   +0.66  893 |   +2.44 1260 |  Middle Tenn.
1157  Isla Juffermans           =  +0.66      168  |   +0.24 1293 |   +0.42 1137 |   -1.82 1619 |  Col. of Charleston
1158  Kennedy Harris            =  +0.66      213  |   +0.32 1228 |   +0.34 1205 |  +12.17  629 |  West Virginia
1159  Layla Hays                =  +0.66       84  |   -0.24 1761 |   +0.91  696 |  +20.39  357 |  Iowa
1160  Kirston Verhulst          =  +0.66      273  |   +0.24 1297 |   +0.42 1133 |   +1.67 1334 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Macey Fegan               =  +0.66      272  |   +1.05  713 |   -0.40 2008 |   -8.55 2125 |  Akron
1162  Allie Ziebell             =  +0.66      146  |   +0.82  857 |   -0.16 1754 |   +7.38  890 |  UConn
1163  Morgan Hawkins            =  +0.65      148  |   +0.77  892 |   -0.12 1699 |  -17.11 2612 |  Northern Ariz.
1164  Shelby Bowman             =  +0.65      170  |   +0.68  957 |   -0.03 1598 |   -2.52 1673 |  Western Ill.
1165  Megan Hollingsworth       =  +0.65      313  |   -0.35 1862 |   +1.00  628 |   +4.03 1140 |  Boston College
1166  Destinee Hooks            =  +0.65      287  |   +0.07 1450 |   +0.58  983 |  +10.90  690 |  Texas Tech
1167  Karolina Padilla          =  +0.65      134  |   -0.74 2240 |   +1.39  414 |   -9.37 2187 |  Denver
1168  Eris Lester               =  +0.64       99  |   +0.81  869 |   -0.16 1753 |  +14.88  517 |  Virginia
1169  Ally Hollifield           =  +0.64      239  |   -0.28 1794 |   +0.92  676 |   +9.23  782 |  Western Caro.
1170  Raven Preston             =  +0.64      196  |   +0.83  844 |   -0.19 1773 |   -0.17 1486 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Dakota Nap                =  +0.64      151  |   -0.28 1793 |   +0.92  681 |   +6.21  970 |  Weber St.
1172  Antonicia Moultrie        =  +0.64      143  |   -0.21 1717 |   +0.85  738 |   -0.46 1505 |  Ohio
1173  Anastasija Veljovic       =  +0.64      260  |   -1.39 2699 |   +2.03  182 |   +1.91 1315 |  Fordham
1174  Jordin Richardson         =  +0.64      130  |   -0.41 1930 |   +1.05  606 |   -2.27 1654 |  Radford
1175  Milana Nenadic            =  +0.64      108  |   +1.29  590 |   -0.65 2239 |   +0.72 1412 |  Seattle U
1176  Kamryn Doty               =  +0.64      220  |   -0.55 2064 |   +1.18  530 |   +0.31 1451 |  Elon
1177  Mackenzie Wright-Rawls    =  +0.64      233  |   -0.24 1753 |   +0.87  725 |   +5.91  987 |  NJIT
1178  Gia Vukona                =  +0.63      107  |   -0.18 1682 |   +0.81  769 |   +3.44 1183 |  Idaho St.
1179  Amit Arieli               =  +0.63      169  |   +0.76  898 |   -0.12 1709 |   -4.93 1848 |  Campbell
1180  Luisa Vydrova             =  +0.62      252  |   -0.43 1952 |   +1.06  600 |   +2.63 1245 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Katie Diao                =  +0.62      132  |   +0.61 1012 |   +0.01 1562 |   +4.48 1097 |  Yale
1182  Trinity Rowe              =  +0.62      236  |   +1.21  620 |   -0.60 2196 |   +2.53 1251 |  Western Ky.
1183  Mahli Abdouch             =  +0.61      242  |   +1.10  673 |   -0.49 2089 |   -1.00 1555 |  South Dakota St.
1184  Kameryn Dorsey            =  +0.61      253  |   -0.22 1727 |   +0.83  754 |   +0.60 1423 |  Binghamton
1185  Taliah Cornish            =  +0.61       87  |   +0.36 1194 |   +0.25 1284 |   +3.15 1210 |  Charlotte
1186  Aubree Hupp               =  +0.61      217  |   -0.19 1695 |   +0.80  782 |   -1.41 1591 |  Canisius
1187  Gabby Casey               =  +0.61      302  |   +0.89  812 |   -0.28 1877 |   -3.86 1769 |  Saint Joseph's
1188  Aolani Woldai             =  +0.61      201  |   -0.68 2191 |   +1.28  463 |   +5.54 1016 |  UTEP
1189  Ava Sawi                  =  +0.61      182  |   -0.27 1782 |   +0.88  719 |  +10.20  719 |  Furman
1190  Avery Sussex              =  +0.60      290  |   +0.67  966 |   -0.07 1649 |   +1.10 1379 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Mariyah Noel              =  +0.60      182  |   -0.82 2310 |   +1.42  401 |   +5.42 1027 |  Kansas
1192  Greta Ramon               =  +0.60      143  |   -0.39 1916 |   +0.99  636 |   -2.38 1661 |  North Ala.
1193  Sophia Mindermann         =  +0.60      195  |   -0.07 1586 |   +0.67  880 |   -5.74 1918 |  Pacific
1194  Justice Zimmerman         =  +0.60      100  |   -0.57 2083 |   +1.17  538 |  +12.54  616 |  Western Caro.
1195  Madisyn Jordan            =  +0.60      113  |   -0.07 1580 |   +0.67  885 |   +9.14  787 |  Wake Forest
1196  Shorna Preston            =  +0.60      112  |   -1.14 2531 |   +1.73  287 |   +5.78  998 |  FIU
1197  Jaidyn Gunter             =  +0.60      125  |   -0.16 1667 |   +0.76  811 |   +6.25  967 |  Cincinnati
1198  Addisen Mastriano         =  +0.60       94  |   +0.20 1318 |   +0.39 1159 |   -2.02 1636 |  Detroit Mercy
1199  Mearah Whitehead          =  +0.59      271  |   +0.79  879 |   -0.20 1784 |   -3.55 1746 |  Wofford
1200  Sadie Sin                 =  +0.59      212  |   +1.07  700 |   -0.48 2076 |   +4.16 1130 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Angelina Hodgens          =  +0.59       95  |   -0.23 1746 |   +0.82  764 |   -8.36 2112 |  Sacred Heart
1202  Jyah LoVett               =  +0.59      253  |   +0.13 1390 |   +0.46 1093 |   +0.05 1468 |  Toledo
1203  Mason Quinn               =  +0.59      229  |   +1.42  521 |   -0.83 2394 |   +4.19 1125 |  Boise St.
1204  Kimmie Hicks              =  +0.59      131  |   +0.56 1055 |   +0.03 1533 |  +11.33  663 |  UNCW
1205  Alex Couch                =  +0.59       81  |   +0.87  821 |   -0.28 1874 |   -0.96 1550 |  Drake
1206  Cambree Blackham          =  +0.59      262  |   -0.69 2204 |   +1.28  464 |   +0.10 1466 |  Utah Valley
1207  Laia Crespin Pastor       =  +0.59      295  |   +0.81  866 |   -0.22 1807 |   +5.70 1002 |  VCU
1208  Camryn O'Neil             =  +0.59      162  |   +0.17 1350 |   +0.42 1142 |   -6.56 1968 |  Jackson St.
1209  Erica Moon                =  +0.59      262  |   +0.17 1356 |   +0.42 1143 |   +3.91 1149 |  Georgia Tech
1210  Sienna Dauer              =  +0.59      181  |   -0.39 1907 |   +0.97  649 |   +9.06  793 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Sharnecce Currie-Jelks    =  +0.59      281  |   +1.12  667 |   -0.53 2136 |   +6.70  934 |  Murray St.
1212  PATIENCE JOHN             =  +0.58      113  |   +0.37 1184 |   +0.21 1327 |  -11.17 2297 |  UMES
1213  Kaitlyn Duhon             =  +0.58      245  |   +0.66  977 |   -0.08 1656 |   +7.39  888 |  Auburn
1214  Reagan Hurst              =  +0.58      187  |   +1.21  618 |   -0.63 2223 |   +1.32 1362 |  Massachusetts
1215  Jocelyne Grier            =  +0.58      417  |   +0.35 1208 |   +0.23 1307 |   +3.95 1144 |  Boston College
1216  Arianna Jackson           =  +0.58      304  |   +0.00 1525 |   +0.58  982 |  +12.35  625 |  Iowa St.
1217  Aiyanna Perkins           =  +0.58      254  |   -0.37 1885 |   +0.95  664 |   -0.71 1531 |  Massachusetts
1218  Whitney Hart              =  +0.58      165  |   +0.84  835 |   -0.27 1865 |   +8.80  806 |  Southern Miss.
1219  Neenah George             =  +0.57      208  |   +1.09  681 |   -0.51 2112 |   -4.76 1839 |  Northern Colo.
1220  Caroline Dotsey           =  +0.57      244  |   +0.91  794 |   -0.33 1936 |   -0.94 1548 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Maya Aguilar              =  +0.57      122  |   +0.33 1218 |   +0.24 1293 |   -1.65 1608 |  Mercyhurst
1222  Kyra Bruyndoncx           =  +0.57      256  |   +0.10 1423 |   +0.48 1075 |   -0.11 1480 |  Davidson
1223  Vienna Murray             =  +0.57      102  |   +0.77  889 |   -0.20 1791 |  +24.73  243 |  Oklahoma
1224  Brecken Snotherly         =  +0.57      359  |   +0.13 1386 |   +0.44 1117 |   +7.72  865 |  High Point
1225  Mahogany Chandler-Roberts =  +0.57      433  |   +1.37  543 |   -0.80 2377 |   +8.02  847 |  UCF
1226  Aryelle Stevens           =  +0.57      165  |   +0.90  806 |   -0.33 1931 |  -11.08 2290 |  Georgia St.
1227  Bella Pucci               =  +0.57      424  |   +0.07 1445 |   +0.49 1060 |   -0.94 1547 |  Binghamton
1228  Hailee Swain              =  +0.56      396  |   +0.42 1156 |   +0.14 1409 |   -3.60 1752 |  Stanford
1229  Paige Kohler              =  +0.56      209  |   -0.77 2269 |   +1.33  444 |   +4.36 1106 |  Fairfield
1230  Zoe Shaw                  =  +0.56       85  |   +0.26 1280 |   +0.30 1246 |  +16.38  476 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Chaney Spencer            =  +0.56      167  |   +0.05 1468 |   +0.50 1044 |  +16.39  475 |  Texas A&M
1232  Alyse Aby                 =  +0.55      174  |   +0.01 1515 |   +0.54 1003 |   +1.97 1303 |  Eastern Wash.
1233  Kamille Brown             =  +0.55      200  |   +1.48  496 |   -0.93 2473 |   +1.79 1326 |  Western Ky.
1234  Soma Okolo                =  +0.55      100  |   +0.18 1341 |   +0.37 1177 |  +23.03  284 |  Miami (FL)
1235  Ariana Meriedy            =  +0.55      142  |   +0.77  888 |   -0.23 1824 |   +5.05 1055 |  Temple
1236  Mackenzie Pettinelli      =  +0.55      226  |   +0.37 1187 |   +0.17 1370 |   +4.10 1136 |  St. Bonaventure
1237  Ada Toribio               =  +0.54      349  |   +0.49 1099 |   +0.05 1514 |   +7.42  886 |  VCU
1238  Lea Bartelme              =  +0.54      192  |   +0.10 1424 |   +0.45 1106 |  +10.60  703 |  Maryland
1239  Addy Horsley              =  +0.54      119  |   -0.08 1590 |   +0.62  935 |   -2.69 1685 |  Utah St.
1240  Theresa Biladi            =  +0.54      268  |   +0.65  986 |   -0.11 1688 |   -7.28 2029 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Ande'a Cherisier          =  +0.54       92  |   +0.28 1265 |   +0.26 1281 |  +21.49  328 |  Pittsburgh
1242  Shamira Morton            =  +0.54      157  |   +1.30  580 |   -0.77 2354 |   -0.33 1498 |  Seton Hall
1243  Rose Simpson              =  +0.53      185  |   +0.73  921 |   -0.20 1787 |   +0.19 1460 |  UNC Greensboro
1244  Chelsea Bishop            =  +0.53      148  |   +0.64  992 |   -0.11 1689 |   +1.18 1371 |  UT Arlington
1245  Keiara Gregory            =  +0.53      112  |   -0.65 2157 |   +1.18  525 |   +3.78 1158 |  Bethune-Cookman
1246  Naylee Cortes             =  +0.53      141  |   -0.10 1609 |   +0.63  931 |   +9.72  752 |  UNCW
1247  Aurora Almón              =  +0.52       96  |   -0.32 1834 |   +0.85  744 |   +9.86  741 |  Florida
1248  Kira Reynolds             =  +0.52      145  |   -0.39 1910 |   +0.91  686 |  +12.04  634 |  Colorado
1249  E'Zaria Adams             =  +0.52      166  |   +1.80  366 |   -1.28 2718 |   +0.42 1439 |  IU Indy
1250  Miyah Brown               =  +0.52      261  |   +0.35 1205 |   +0.17 1373 |   +6.88  923 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Nia Scott                 =  +0.52      279  |   -0.08 1594 |   +0.60  949 |   +5.59 1011 |  Bryant
1252  Talia Maxwell             =  +0.52      180  |   +1.72  401 |   -1.20 2674 |   -0.69 1529 |  Cal St. Fullerton
1253  Komari Booker             =  +0.52       91  |   +0.72  925 |   -0.21 1803 |   +4.29 1115 |  NIU
1254  Evelyn Shane              =  +0.51      187  |   +0.67  970 |   -0.16 1752 |   +6.78  927 |  Saint Louis
1255  Kayleigh Heckel           =  +0.50       84  |   -0.29 1804 |   +0.79  786 |   +2.50 1253 |  UConn
1256  Carmaya Bowman            =  +0.50      117  |   -0.20 1710 |   +0.71  856 |   -1.03 1559 |  Mercyhurst
1257  Hillary Dawson            =  +0.50      159  |   -0.02 1544 |   +0.53 1020 |  +12.49  618 |  Louisiana Tech
1258  Cyriah Griffin            =  +0.50      217  |   -0.56 2076 |   +1.06  602 |   +6.94  920 |  VCU
1259  Krystal Arnason           =  +0.50      217  |   -0.10 1611 |   +0.60  960 |   +2.91 1227 |  Idaho St.
1260  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  756 |   -0.48 2081 |   -4.15 1795 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Amya Moody                =  +0.50       99  |   +0.31 1241 |   +0.19 1360 |   -1.65 1607 |  CSUN
1262  Taia McMechan             =  +0.50      153  |   +0.86  830 |   -0.36 1969 |   -1.81 1617 |  Sacred Heart
1263  Abbey Vallance            =  +0.49      153  |   -1.53 2780 |   +2.02  186 |   +2.32 1272 |  St. Thomas (MN)
1264  Raina McGowens            =  +0.49      289  |   +0.01 1516 |   +0.49 1065 |   +8.83  804 |  Furman
1265  Danni Scully              =  +0.49      103  |   +0.98  752 |   -0.49 2092 |   +3.05 1217 |  Ohio
1266  Samara Morrow             =  +0.49      145  |   +1.48  497 |   -0.99 2526 |  +10.81  694 |  Abilene Christian
1267  Chloe Oliver              =  +0.49      263  |   +0.73  918 |   -0.24 1837 |   +2.86 1230 |  Cleveland St.
1268  Karrington Asp            =  +0.49      230  |   +0.34 1214 |   +0.15 1400 |   -2.68 1684 |  North Dakota St.
1269  Imani Daniel              =  +0.49      273  |   +0.07 1451 |   +0.42 1134 |   +1.03 1387 |  Louisiana
1270  Destiny Thomas            =  +0.49      217  |   +0.59 1026 |   -0.10 1674 |   +1.47 1353 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Cora Horvath              =  +0.49      208  |   +0.76  897 |   -0.27 1869 |   -2.31 1655 |  East Texas A&M
1272  Marta Fernandez           =  +0.49      191  |   +0.31 1238 |   +0.18 1369 |   +2.95 1225 |  Cincinnati
1273  Zoe Stewart               =  +0.49      352  |   +0.09 1427 |   +0.40 1156 |   +0.14 1464 |  Howard
1274  Taelar Felton             =  +0.49      134  |   -0.04 1560 |   +0.53 1017 |  -22.90 2838 |  Southern U.
1275  Alexis Leyva              =  +0.48      303  |   -0.27 1778 |   +0.75  819 |   -2.92 1700 |  Wichita St.
1276  Cate Carlson              =  +0.48      216  |   +0.06 1460 |   +0.42 1131 |   -1.29 1586 |  Radford
1277  Aili Tanke                =  +0.48      295  |   -0.20 1704 |   +0.68  871 |   -8.08 2089 |  Nevada
1278  Abby Krzewinski           =  +0.48       89  |   -0.60 2119 |   +1.08  579 |   -0.55 1515 |  North Dakota St.
1279  Ivy Brown                 =  +0.48      191  |   -0.28 1801 |   +0.76  806 |   +9.43  769 |  Fresno St.
1280  Jala Wilson               =  +0.48      179  |   -0.64 2143 |   +1.12  564 |   +5.13 1047 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Dorja Zaja                =  +0.48      125  |   -0.20 1703 |   +0.68  876 |  +11.47  657 |  Wisconsin
1282  Quinn Vice                =  +0.48      230  |   +0.77  894 |   -0.29 1898 |   -5.47 1893 |  Drake
1283  Jeriyah Baines            =  +0.47       88  |   +0.51 1093 |   -0.03 1605 |   -4.53 1818 |  East Texas A&M
1284  Ericka Huggins            =  +0.47      107  |   +1.03  726 |   -0.56 2163 |   -0.75 1535 |  Northern Colo.
1285  Kanija Daniel             =  +0.47      217  |   +0.12 1396 |   +0.34 1199 |  +16.46  471 |  Tulane
1286  Kyra Perkins              =  +0.47      162  |   +0.53 1074 |   -0.06 1640 |   +4.93 1062 |  Ga. Southern
1287  Meredith Tippner          =  +0.47      337  |   -0.15 1659 |   +0.62  937 |   +7.01  914 |  High Point
1288  Mable Doumbia             =  +0.47      150  |   -0.06 1574 |   +0.53 1013 |   +1.51 1346 |  FIU
1289  Hannah Linthacum          =  +0.46      195  |   +0.48 1108 |   -0.02 1588 |   +5.37 1032 |  Missouri St.
1290  Claire Sheppard           =  +0.46      158  |   -0.07 1578 |   +0.53 1011 |   -0.72 1533 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Mary-Kate Tshibuabua      =  +0.46      262  |   +0.75  900 |   -0.29 1895 |   +4.13 1132 |  George Mason
1292  Jayla Hearp               =  +0.46      228  |   +0.79  877 |   -0.34 1941 |   -3.21 1718 |  East Carolina
1293  Ariadna Termis            =  +0.45      265  |   +0.19 1326 |   +0.26 1280 |   +2.41 1263 |  Georgia Tech
1294  Vera Söderblom            =  +0.45      147  |   -0.10 1607 |   +0.55 1000 |   +1.46 1355 |  USC Upstate
1295  Gracyn Lovette            =  +0.45      343  |   +0.35 1206 |   +0.10 1462 |   -4.62 1827 |  Lehigh
1296  Saniya Jones              =  +0.45       85  |   +0.31 1237 |   +0.14 1417 |   +1.44 1356 |  Howard
1297  Grace Galbavy             =  +0.45      222  |   -1.33 2654 |   +1.77  266 |   +6.46  949 |  Wake Forest
1298  Stella Mavuanga           =  +0.44      148  |   +0.23 1300 |   +0.21 1329 |   +5.97  983 |  Xavier
1299  Isabella Wesley           =  +0.44      265  |   +0.55 1058 |   -0.11 1691 |   -0.90 1544 |  Brown
1300  Kamari Sims               =  +0.44      225  |   +0.72  928 |   -0.28 1880 |   +3.17 1209 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Akeelah Lafleur           =  +0.44       92  |   -0.30 1811 |   +0.74  831 |   +0.74 1409 |  Towson
1302  Markayla Holland          =  +0.44      274  |   -0.43 1949 |   +0.87  726 |   +2.25 1279 |  Ga. Southern
1303  Diamond Watters           =  +0.44      134  |   +0.79  880 |   -0.35 1955 |   -0.66 1522 |  Towson
1304  Anna Stromberg            =  +0.44      110  |   +0.55 1059 |   -0.11 1693 |   -1.81 1618 |  NIU
1305  Jordyn DeVaughn           =  +0.44      302  |   +0.57 1044 |   -0.13 1719 |   +2.81 1233 |  Air Force
1306  Caroline Mullins          =  +0.43      170  |   +1.00  744 |   -0.57 2168 |   +0.94 1392 |  Coastal Carolina
1307  Tristan Rickenbacker      =  +0.43      143  |   +0.44 1142 |   -0.01 1582 |   -3.38 1731 |  East Carolina
1308  Sydney White              =  +0.43      204  |   -0.11 1622 |   +0.54 1004 |   +3.99 1142 |  Weber St.
1309  Lizzy Gruber              =  +0.43      270  |   +1.16  649 |   -0.73 2309 |   -2.82 1695 |  Maine
1310  Elisha Dykstra            =  +0.43      105  |   -0.38 1888 |   +0.81  777 |   -3.81 1767 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Haven Joseph              =  +0.43      134  |   -0.55 2065 |   +0.98  645 |  -14.98 2516 |  Oral Roberts
1312  Brianna Byars             =  +0.42      399  |   +1.17  645 |   -0.74 2335 |   +2.40 1265 |  Georgetown
1313  Jaelynn Housey            =  +0.42      254  |   -0.45 1961 |   +0.87  728 |   -3.35 1726 |  Fla. Atlantic
1314  Opal Bird                 =  +0.42      282  |   -0.22 1730 |   +0.64  916 |   +6.13  974 |  Wake Forest
1315  Grace Sundback            =  +0.41      165  |   -0.18 1688 |   +0.60  961 |   +4.41 1101 |  Siena
1316  Anna Kunzwiler            =  +0.41      203  |   -0.08 1593 |   +0.50 1053 |   +0.67 1417 |  Bucknell
1317  Breauna Ware              =  +0.41      273  |   -0.11 1616 |   +0.52 1035 |   +6.02  981 |  Wake Forest
1318  Solenne Olenga            =  +0.40      187  |   +0.53 1073 |   -0.13 1714 |   -6.01 1936 |  Lamar University
1319  Autumn McCall             =  +0.40      163  |   -0.07 1577 |   +0.47 1081 |   +1.97 1304 |  St. Thomas (MN)
1320  Celeste Harper            =  +0.40      185  |   +0.07 1454 |   +0.33 1217 |   -1.48 1596 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Kaylah Thornton           =  +0.40      205  |   -0.10 1604 |   +0.49 1059 |   -9.67 2205 |  Akron
1322  Alexandra Cummins         =  +0.39      190  |   +0.54 1069 |   -0.14 1732 |   +2.14 1291 |  UC San Diego
1323  Natalie Ramsey            =  +0.39       85  |   -0.22 1732 |   +0.62  942 |   +7.30  897 |  South Dakota
1324  Diann Jackson             =  +0.39      198  |   +0.52 1088 |   -0.12 1710 |   -5.70 1914 |  Buffalo
1325  Layla-J Cameron           =  +0.39       94  |   +0.15 1377 |   +0.24 1294 |   -4.08 1788 |  Central Ark.
1326  Jestiny Dixon             =  +0.39      176  |   -1.12 2516 |   +1.51  363 |  -23.71 2857 |  Southern U.
1327  Emma Blair                =  +0.39      160  |   -0.24 1755 |   +0.63  925 |   +0.86 1396 |  USC Upstate
1328  Cherie Spencer            =  +0.39      224  |   +0.11 1405 |   +0.28 1258 |   +5.81  995 |  North Texas
1329  Sophia Askew-Goncalves    =  +0.39      115  |   +0.59 1025 |   -0.20 1795 |  -11.01 2285 |  Grambling
1330  Elizabeth Gentry          =  +0.38      236  |   -1.43 2723 |   +1.81  254 |   +1.18 1373 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Ari Woodard               =  +0.38      251  |   +1.03  730 |   -0.65 2244 |   -0.09 1476 |  Seton Hall
1332  Teagan Mallegni           =  +0.38      279  |   +0.37 1182 |   +0.01 1566 |  +11.28  664 |  Wisconsin
1333  Lamiracle Lebon           =  +0.38      145  |   -0.12 1631 |   +0.50 1054 |   -4.99 1850 |  Pacific
1334  Taryn Campbell            =  +0.38      227  |   +0.58 1039 |   -0.20 1786 |   -6.71 1980 |  Central Conn. St.
1335  Jaeda Murphy              =  +0.37      292  |   -0.34 1853 |   +0.71  849 |   -4.02 1783 |  Milwaukee
1336  Dayana Mendes             =  +0.37      149  |   +0.63  997 |   -0.26 1857 |  +20.68  349 |  Miami (FL)
1337  Jada Williams             =  +0.36      168  |   +0.74  911 |   -0.38 1990 |   -6.46 1966 |  Milwaukee
1338  Morgan Maldonado          =  +0.36      207  |   +0.62 1003 |   -0.26 1860 |   +4.28 1116 |  Boise St.
1339  Chauncey Andersen         =  +0.36      160  |   -0.48 1997 |   +0.84  751 |   +8.86  802 |  UC Santa Barbara
1340  Reagan Bender             =  +0.36      113  |   +0.17 1354 |   +0.19 1359 |  +19.77  373 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Grace Foster              =  +0.35      208  |   +0.37 1189 |   -0.02 1590 |   +4.23 1121 |  Boise St.
1342  Sumayah Sugapong          =  +0.35      287  |   +0.40 1167 |   -0.05 1622 |   +3.37 1192 |  Arizona
1343  Micah O'Dell              =  +0.35      264  |   -1.10 2503 |   +1.45  386 |   +3.26 1200 |  Mercer
1344  Sanaa Tripp               =  +0.35      135  |   -0.47 1976 |   +0.82  766 |  +12.25  626 |  St. John's (NY)
1345  Makayla Presser-Palmer    =  +0.35      234  |   -0.05 1565 |   +0.40 1155 |   +0.89 1394 |  Arizona
1346  Ilse de Vries             =  +0.34      155  |   +0.19 1332 |   +0.15 1394 |   -1.94 1629 |  Stanford
1347  Monajah Ford              =  +0.34      272  |   -0.56 2078 |   +0.90  699 |   -2.94 1702 |  South Carolina St.
1348  Macie Taylor              =  +0.34      280  |   +0.68  960 |   -0.34 1939 |   +2.47 1257 |  Cleveland St.
1349  Brooke Suttle             =  +0.34      311  |   +0.54 1063 |   -0.20 1790 |   +4.50 1095 |  Penn
1350  Hilary Fuller             =  +0.34      118  |   -0.67 2174 |   +1.00  627 |  +11.01  680 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Lucia France              =  +0.34      153  |   +0.21 1316 |   +0.13 1429 |   +3.04 1219 |  ETSU
1352  Caitie Gingras            =  +0.34       93  |   +1.07  701 |   -0.73 2318 |   -1.76 1614 |  Eastern Wash.
1353  Anna Wypych               =  +0.34      103  |   -0.18 1687 |   +0.52 1030 |  +20.23  360 |  Michigan St.
1354  Emily Eadie               =  +0.34      198  |   +0.20 1320 |   +0.13 1421 |   +3.14 1212 |  Princeton
1355  Fanta Kone                =  +0.33      198  |   -0.47 1986 |   +0.81  775 |   -2.75 1689 |  Sam Houston
1356  Seleh Harmon              =  +0.33      244  |   +1.08  687 |   -0.75 2341 |   +1.04 1385 |  Pepperdine
1357  Olivia Leung              =  +0.33      329  |   +0.45 1130 |   -0.12 1702 |   +0.84 1398 |  Dayton
1358  Emmy Stout                =  +0.33      199  |   -0.67 2180 |   +1.00  630 |   -3.61 1753 |  Liberty
1359  Anna Gooden               =  +0.33      234  |   +0.27 1276 |   +0.06 1505 |   +7.56  876 |  Kansas
1360  Indiah Hutchinson         =  +0.33       89  |   +0.58 1028 |   -0.25 1842 |   -0.86 1540 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Jaidyn Harper             =  +0.33       87  |   -0.73 2232 |   +1.06  604 |   +4.24 1120 |  ETSU
1362  Ines Zounia               =  +0.33      123  |   +0.69  948 |   -0.36 1966 |   +3.25 1202 |  Grand Canyon
1363  Claudia Clement Marsan    =  +0.33       86  |   +0.69  947 |   -0.37 1977 |   -0.06 1474 |  Marist
1364  Madison Lepley            =  +0.32      131  |   -0.19 1698 |   +0.52 1032 |   -2.02 1638 |  Purdue Fort Wayne
1365  Keira Scott               =  +0.32      190  |   -0.33 1842 |   +0.65  907 |  +12.01  635 |  Syracuse
1366  Georgia Simonsen          =  +0.32      200  |   -0.17 1677 |   +0.49 1061 |   -1.87 1623 |  Radford
1367  Chinenye Odenigbo         =  +0.32      200  |   +0.23 1298 |   +0.08 1488 |   -0.09 1477 |  Massachusetts
1368  Grace Booth               =  +0.31      247  |   +0.36 1202 |   -0.04 1616 |   +0.86 1397 |  USC Upstate
1369  Avery Mier                =  +0.31       99  |   -0.71 2224 |   +1.03  622 |   -1.86 1622 |  Central Ark.
1370  Karissa Antoine           =  +0.31      208  |   +0.41 1160 |   -0.09 1669 |   +3.68 1168 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Tamia Watkins             =  +0.31      251  |   +0.40 1165 |   -0.09 1668 |   -0.31 1497 |  Elon
1372  Mackenzie Shivers         =  +0.31      106  |   +0.12 1399 |   +0.19 1353 |   +7.69  867 |  Oregon St.
1373  Amor Harris               =  +0.31      155  |   +0.31 1242 |   +0.00 1572 |   +2.87 1229 |  George Washington
1374  Jasmynne Gibson           =  +0.31      221  |   +0.51 1090 |   -0.20 1796 |   +9.97  731 |  UCF
1375  Anisa Akinola             =  +0.31      181  |   -1.45 2736 |   +1.76  274 |   -2.97 1703 |  Queens (NC)
1376  Amaya Williams            =  +0.31      129  |   -0.28 1792 |   +0.58  976 |  +18.60  401 |  Arizona St.
1377  Shirel Nahum              =  +0.31      199  |   +0.44 1139 |   -0.13 1720 |   +3.09 1215 |  UC Irvine
1378  Angelina Pelayo           =  +0.31      126  |   -0.26 1771 |   +0.56  994 |   -4.02 1784 |  Wofford
1379  Jasmine Timmerson         =  +0.30      134  |   +0.08 1443 |   +0.23 1311 |   +2.59 1248 |  Davidson
1380  Anjanae Richardson        =  +0.30      272  |   +0.91  791 |   -0.61 2201 |   +0.31 1452 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  AVERY.HURST               =  +0.30      255  |   +0.67  974 |   -0.37 1975 |   -9.71 2209 |  Kansas City
1382  Esther Rodellar           =  +0.30      166  |   +0.18 1345 |   +0.12 1434 |   -3.72 1762 |  Sam Houston
1383  Bailey Timmons            =  +0.30      227  |   -0.58 2093 |   +0.88  717 |   +1.15 1375 |  Louisiana
1384  Delainey Miller           =  +0.30      217  |   +0.58 1037 |   -0.28 1879 |   +3.87 1151 |  Santa Clara
1385  Ella Wigal                =  +0.30      162  |   -1.18 2558 |   +1.48  377 |   -5.20 1866 |  Winthrop
1386  Alexis Hess               =  +0.30      156  |   -0.48 1990 |   +0.77  799 |   +5.49 1020 |  Sacramento St.
1387  Cate MacDonald            =  +0.30      243  |   +0.57 1041 |   -0.28 1878 |   +1.96 1308 |  Dartmouth
1388  Adrianna Gonzalez         =  +0.29      292  |   +1.16  650 |   -0.87 2423 |   -0.38 1502 |  Iona
1389  Carrington Jones          =  +0.29      291  |   +0.40 1163 |   -0.12 1698 |  -14.98 2517 |  Southeast Mo. St.
1390  Stanislava Kabernick      =  +0.29       90  |   +0.26 1286 |   +0.03 1537 |   +3.80 1157 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Nilah Rivera              =  +0.28       90  |   +0.02 1501 |   +0.26 1275 |   -3.92 1776 |  Hampton
1392  Mia James                 =  +0.28      170  |   +0.23 1306 |   +0.05 1510 |   -3.59 1751 |  Col. of Charleston
1393  Alyvia McCorkle           =  +0.28      230  |   +1.07  704 |   -0.79 2367 |  +12.68  610 |  Houston
1394  Silvia Gonzalez           =  +0.28      220  |   +1.07  699 |   -0.79 2371 |   +3.77 1159 |  Cleveland St.
1395  Maja Rohkohl              =  +0.28      127  |   -0.02 1538 |   +0.30 1245 |   +7.92  853 |  Duquesne
1396  Timberlynn Yeast          =  +0.28      103  |   +0.68  961 |   -0.40 2011 |   +2.31 1273 |  Robert Morris
1397  Jovana Jevtovic           =  +0.27      115  |   +0.46 1123 |   -0.18 1771 |  +14.21  549 |  California
1398  Zaniyah Williams          =  +0.27       97  |   -0.15 1657 |   +0.42 1132 |   +4.39 1103 |  Auburn
1399  Adama Badjie Coly         =  +0.27      133  |   +0.28 1267 |   -0.01 1585 |   -0.26 1495 |  FIU
1400  Liv Collins               =  +0.27       96  |   +0.24 1295 |   +0.03 1544 |   -8.69 2131 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Evelyn McKnight           =  +0.27      204  |   +0.62 1006 |   -0.35 1957 |   +1.98 1302 |  Youngstown St.
1402  Rayne Wright              =  +0.27      184  |   +1.84  352 |   -1.57 2866 |   +9.12  789 |  Richmond
1403  Whitney Stafford          =  +0.27      255  |   -0.17 1674 |   +0.43 1120 |  -11.03 2287 |  Kent St.
1404  Avory DeCoite             =  +0.26       82  |   +0.15 1378 |   +0.12 1447 |   +0.37 1443 |  Montana
1405  Aubrey Hishaw             =  +0.26      168  |   +0.02 1510 |   +0.25 1288 |  -12.99 2412 |  Oral Roberts
1406  Khadee Hession            =  +0.26      210  |   +0.20 1322 |   +0.06 1504 |  +15.27  505 |  Tulane
1407  Abigail Casper            =  +0.26      163  |   +0.00 1524 |   +0.26 1276 |   -3.22 1719 |  Holy Cross
1408  Veronaye Charlton         =  +0.26      160  |   -0.48 2000 |   +0.74  825 |   +6.35  958 |  Austin Peay
1409  Sara Schmerbach           =  +0.26      137  |   +0.73  919 |   -0.48 2072 |   +2.64 1244 |  Santa Clara
1410  Jayla Constant            =  +0.25      260  |   +0.02 1508 |   +0.23 1306 |   -3.73 1763 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jorah Eppley              =  +0.25      224  |   +0.01 1513 |   +0.24 1298 |  -10.95 2281 |  Stetson
1412  Lev Feiman                =  +0.25      221  |   -0.37 1880 |   +0.62  941 |   +3.67 1169 |  UC San Diego
1413  Ally Timm                 =  +0.24      371  |   +1.09  682 |   -0.84 2407 |   +5.26 1039 |  DePaul
1414  Lanaijha Johnson          =  +0.24      165  |   -0.17 1671 |   +0.41 1147 |   -4.74 1836 |  Sam Houston
1415  Larissa Hubbard           =  +0.24      102  |   -1.13 2529 |   +1.38  419 |   +0.56 1427 |  Lamar University
1416  Izzy McPherson            =  +0.24      244  |   -0.25 1767 |   +0.49 1058 |   +7.30  896 |  Chattanooga
1417  Grace Hintz               =  +0.24      203  |   +0.82  856 |   -0.58 2176 |   +1.99 1301 |  Weber St.
1418  Jazmyne Jackson           =  +0.24      269  |   +1.28  592 |   -1.04 2564 |   +0.20 1456 |  Louisiana
1419  Paris Santacaterina       =  +0.24      149  |   -0.82 2308 |   +1.06  601 |   -4.10 1790 |  Central Ark.
1420  Sydney Huber              =  +0.24      237  |   +1.80  369 |   -1.56 2861 |   +7.35  894 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Nevaeh Lucious            =  +0.23      153  |   -0.65 2154 |   +0.89  711 |   +4.01 1141 |  Missouri St.
1422  Shay Shippen              =  +0.23      129  |   +0.58 1032 |   -0.34 1951 |   -4.30 1804 |  Montana
1423  Rylee Bess                =  +0.23      268  |   -1.40 2706 |   +1.63  318 |   +7.17  906 |  High Point
1424  Jordan Jones              =  +0.23      145  |   -0.34 1851 |   +0.57  991 |   +5.94  985 |  Florida
1425  Madison Eddings           =  +0.23      117  |   +0.21 1315 |   +0.02 1550 |   -6.74 1986 |  Jackson St.
1426  Marta Forsline            =  +0.23      249  |   +0.32 1223 |   -0.10 1672 |   +0.20 1459 |  UC Davis
1427  Skye Owen                 =  +0.22      133  |   +0.11 1410 |   +0.12 1442 |   +2.76 1236 |  Florida
1428  Madison Austin            =  +0.22      117  |   +0.97  761 |   -0.74 2332 |  +10.59  704 |  Illinois St.
1429  Kylie Diaz                =  +0.22      157  |   +0.06 1464 |   +0.17 1378 |   +3.31 1195 |  UMass Lowell
1430  Ava Card                  =  +0.22      130  |   +0.81  865 |   -0.59 2183 |   +9.86  740 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Avery Waddington          =  +0.22      194  |   +0.93  780 |   -0.70 2297 |   -5.78 1919 |  Montana
1432  Makenzie Luehring         =  +0.22      225  |   +0.74  907 |   -0.52 2118 |   -6.75 1988 |  Oakland
1433  Savannah Curry            =  +0.22      177  |   -0.36 1869 |   +0.58  985 |   +9.28  778 |  South Fla.
1434  D'Myjah Bolds             =  +0.21      294  |   +1.47  503 |   -1.25 2706 |   +5.58 1012 |  Saint Louis
1435  Averi Aaron               =  +0.21      264  |   +0.46 1119 |   -0.25 1843 |   +5.61 1008 |  Purdue
1436  Eva Levingston            =  +0.21      160  |   +0.39 1175 |   -0.18 1769 |   -0.23 1491 |  Robert Morris
1437  Bailey Flavell            =  +0.21      305  |   +0.14 1384 |   +0.07 1497 |   -5.36 1882 |  Hawaii
1438  Geren Hawthorne           =  +0.21       86  |   -0.38 1889 |   +0.59  970 |   -6.57 1969 |  Jacksonville
1439  Isabella Casey            =  +0.21      207  |   +1.13  659 |   -0.92 2468 |   +1.96 1307 |  Bucknell
1440  Cori Allen                =  +0.21      192  |   +0.30 1251 |   -0.09 1667 |   -0.11 1478 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Maya Linton               =  +0.21      117  |   +0.05 1473 |   +0.16 1388 |   -2.69 1686 |  UTSA
1442  Ayse Melek Demirer        =  +0.21       84  |   -0.38 1890 |   +0.59  974 |  +20.85  346 |  Louisville
1443  Alden Yergey              =  +0.21      179  |   +0.58 1027 |   -0.37 1982 |   +6.92  921 |  UMBC
1444  Joniyah Bland-Fitzpatrick =  +0.21      211  |   -0.26 1773 |   +0.46 1091 |   +2.06 1297 |  Bowling Green
1445  Jade Rucker               =  +0.21      142  |   -1.09 2500 |   +1.30  459 |   +9.47  766 |  Austin Peay
1446  Dionne Madjo              =  +0.20      189  |   +0.28 1273 |   -0.07 1650 |   +4.38 1105 |  San Diego St.
1447  Kennedy Holman            =  +0.20      114  |   -1.13 2521 |   +1.33  445 |  +10.91  687 |  Oregon
1448  Maggie Cavanaugh          =  +0.20      332  |   -0.23 1737 |   +0.43 1126 |   +5.17 1046 |  New Hampshire
1449  Johanna Flores            =  +0.20      182  |   -0.15 1651 |   +0.35 1198 |   -3.43 1738 |  Iona
1450  Marisa Chapman            =  +0.20      241  |   -1.34 2660 |   +1.54  350 |   +1.69 1332 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Aubrie Kierscht           =  +0.20      148  |   -0.70 2212 |   +0.90  702 |   +3.44 1184 |  USC Upstate
1452  Grace O'Sullivan          =  +0.20      297  |   +0.87  819 |   -0.67 2258 |   +4.17 1128 |  Princeton
1453  Kennedy Lee               =  +0.20      187  |   -0.45 1960 |   +0.64  914 |   +1.96 1309 |  San Diego St.
1454  Madison Roman             =  +0.19      273  |   +0.19 1328 |   +0.00 1574 |   +4.25 1117 |  UAlbany
1455  Julia Leach               =  +0.19      216  |   -0.93 2388 |   +1.12  563 |   +2.25 1278 |  Air Force
1456  Emma Haan                 =  +0.19      281  |   +1.45  508 |   -1.26 2711 |   -0.15 1483 |  Vermont
1457  Filippa Tilliander        =  +0.19       88  |   -1.34 2664 |   +1.53  357 |   +8.09  839 |  Oregon
1458  Savannah Stricker         =  +0.19      133  |   +0.07 1448 |   +0.11 1451 |   -3.03 1709 |  New Mexico
1459  Yanniah Boyd              =  +0.18      378  |   +0.98  751 |   -0.80 2379 |   -1.95 1631 |  Binghamton
1460  SaBreya Monsanto          =  +0.18      141  |   -1.27 2617 |   +1.45  388 |   -0.29 1496 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Ava Persichetti           =  +0.18      315  |   +1.08  691 |   -0.90 2448 |   +9.79  746 |  Richmond
1462  Audrey Shindelar          =  +0.18      197  |   +0.40 1173 |   -0.21 1805 |   -2.24 1650 |  South Dakota St.
1463  Alexandra Eschmeyer       =  +0.18      291  |   -0.04 1559 |   +0.22 1315 |   -3.86 1770 |  Stanford
1464  Julia Karpell             =  +0.18      118  |   +0.41 1161 |   -0.23 1821 |   +2.07 1296 |  Rider
1465  Brynn Lusby               =  +0.18      119  |   -0.25 1762 |   +0.42 1129 |   -3.99 1781 |  North Ala.
1466  Daria Shishkina           =  +0.17      268  |   -0.19 1696 |   +0.37 1178 |   +2.24 1280 |  UAlbany
1467  Julia Wilson              =  +0.17      114  |   +1.25  603 |   -1.08 2598 |   +4.58 1092 |  Gonzaga
1468  Maria Sánchez Pitarch     =  +0.17      248  |   -0.15 1660 |   +0.33 1221 |   -4.18 1798 |  Canisius
1469  Ellie Richardson          =  +0.17      205  |   +0.23 1307 |   -0.06 1633 |   +9.32  776 |  Western Caro.
1470  Amaya Redd                =  +0.17      183  |   -0.44 1955 |   +0.61  947 |   -0.47 1507 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Zhen Craft                =  +0.17      141  |   -0.05 1568 |   +0.22 1323 |  +21.42  329 |  Tennessee
1472  Pahlyss Hokianga          =  +0.16      144  |   +0.03 1494 |   +0.13 1422 |   +7.77  862 |  Portland
1473  Torri James               =  +0.16      188  |   +0.90  803 |   -0.73 2320 |   +1.70 1330 |  Western Ky.
1474  Zoli Khalil               =  +0.16      217  |   -0.11 1618 |   +0.27 1272 |   -3.76 1765 |  Towson
1475  Ruke Ogbevire             =  +0.16      100  |   +0.06 1467 |   +0.11 1460 |   -3.66 1758 |  Sam Houston
1476  Ava Raymond               =  +0.16      187  |   +0.06 1462 |   +0.10 1469 |   +1.23 1369 |  UT Arlington
1477  Norah Gessert             =  +0.16      172  |   -0.36 1875 |   +0.52 1029 |   +2.16 1288 |  Creighton
1478  Kassidy Thompson          =  +0.16      192  |   -0.12 1625 |   +0.27 1263 |   +6.00  982 |  New Hampshire
1479  Kayla Jones               =  +0.16      266  |   +0.03 1498 |   +0.13 1431 |   +4.69 1082 |  LMU (CA)
1480  Lara Alonso               =  +0.15      196  |   +0.01 1518 |   +0.15 1404 |   +0.88 1395 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Sania Richardson          =  +0.15      247  |   -0.99 2433 |   +1.14  555 |   +5.54 1015 |  Auburn
1482  Madison Huhn              =  +0.15      106  |   +0.77  893 |   -0.62 2218 |  -11.22 2302 |  UTRGV
1483  Nayli Padilla             =  +0.15      240  |   +0.10 1421 |   +0.05 1517 |   +1.46 1354 |  San Diego St.
1484  Ava Zediker               =  +0.15      300  |   +0.46 1124 |   -0.31 1917 |   +1.50 1348 |  Creighton
1485  Emilia Coleman            =  +0.14      201  |   -0.47 1989 |   +0.62  936 |   -6.43 1964 |  La Salle
1486  Zeryhia Aokuso            =  +0.14      232  |   +0.52 1086 |   -0.38 1989 |   +2.40 1264 |  Gonzaga
1487  Mariah Cross              =  +0.14      178  |   +0.56 1048 |   -0.42 2029 |   +3.59 1176 |  Temple
1488  Mia Bergstrom             =  +0.14      287  |   +0.00 1523 |   +0.14 1415 |   +4.72 1080 |  Saint Louis
1489  Claudia Lazaro            =  +0.14      234  |   -0.33 1848 |   +0.47 1078 |   -5.25 1872 |  New Haven
1490  Rubi Gray                 =  +0.14      188  |   -0.30 1822 |   +0.44 1112 |   +9.35  774 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Nicole Steiner            =  +0.13      154  |   +0.45 1132 |   -0.31 1919 |   +7.65  870 |  UC Santa Barbara
1492  Olivia Medford            =  +0.13      178  |   -0.78 2276 |   +0.91  689 |   -7.93 2077 |  Tarleton St.
1493  Eleecia Carter            =  +0.13      170  |   +0.17 1352 |   -0.04 1619 |   +0.45 1435 |  UAB
1494  Lizzie Holder             =  +0.13      177  |   +0.03 1499 |   +0.10 1467 |   -5.09 1858 |  Navy
1495  Kate Schat                =  +0.12      161  |   +0.60 1019 |   -0.48 2071 |   +3.97 1143 |  Santa Clara
1496  Tierney Kelsey            =  +0.12      247  |   +1.05  714 |   -0.93 2472 |   +0.15 1463 |  Memphis
1497  Olivia Ostoni             =  +0.12      164  |   -0.10 1602 |   +0.22 1322 |   -4.70 1832 |  La Salle
1498  Lilli Barnes              =  +0.12      293  |   +0.81  861 |   -0.69 2283 |   -5.16 1861 |  Ball St.
1499  Ema Rychtecka             =  +0.12      175  |   +0.91  793 |   -0.79 2366 |   -2.06 1642 |  Delaware
1500  Cail Jahnke               =  +0.12       84  |   -0.29 1810 |   +0.41 1148 |  +13.86  560 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Emma Lizotte              =  +0.12       90  |   -0.55 2069 |   +0.67  884 |   -1.94 1630 |  Holy Cross
1502  Alyssa Berry              =  +0.11      158  |   +0.65  984 |   -0.53 2132 |   -0.25 1492 |  Purdue Fort Wayne
1503  Jamila Ray                =  +0.11       98  |   +0.17 1349 |   -0.06 1638 |   -1.71 1610 |  Western Ky.
1504  Yana Karamfilova          =  +0.11      147  |   -0.23 1742 |   +0.34 1207 |   -6.72 1983 |  Pacific
1505  Kenley McCarn             =  +0.11      307  |   +0.42 1157 |   -0.31 1916 |   -8.95 2155 |  Belmont
1506  Denza Allen               =  +0.10      209  |   +0.11 1402 |   -0.01 1583 |   -7.21 2025 |  Valparaiso
1507  Kayla Cleaveland          =  +0.10      288  |   -0.23 1739 |   +0.33 1216 |   +1.53 1345 |  Ga. Southern
1508  Elizabeth Johnson         =  +0.10      136  |   -0.66 2162 |   +0.76  808 |   -8.16 2095 |  CSU Bakersfield
1509  Sophie Nascimento         =  +0.10      243  |   -0.14 1646 |   +0.24 1295 |   -7.52 2048 |  Sacred Heart
1510  Makayla Jackson           =  +0.09      348  |   -0.70 2209 |   +0.79  789 |   -1.34 1588 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jahzara Green             =  +0.09       93  |   -0.66 2167 |   +0.75  820 |   -5.28 1875 |  Saint Joseph's
1512  Gabby Reynolds            =  +0.08      278  |   +0.55 1060 |   -0.46 2060 |   +1.87 1318 |  George Washington
1513  Ritorya Tamilo            =  +0.08      265  |   -0.16 1664 |   +0.24 1300 |   -6.03 1939 |  Hawaii
1514  Crystal Hardy             =  +0.08      103  |   -0.73 2235 |   +0.81  774 |   -8.37 2113 |  N.C. A&T
1515  Mary Amoateng             =  +0.08      413  |   -0.11 1624 |   +0.19 1352 |   +3.38 1189 |  George Mason
1516  Kya Smith                 =  +0.08      296  |   -0.22 1724 |   +0.29 1248 |   +1.65 1337 |  Army West Point
1517  Sara Lewis                =  +0.07      292  |   +0.44 1144 |   -0.37 1973 |   +1.69 1331 |  George Washington
1518  Mya Nicholson             =  +0.07      173  |   -0.68 2190 |   +0.75  823 |  -13.81 2450 |  UNI
1519  Chelsy Singleton          =  +0.07      139  |   -0.35 1860 |   +0.42 1139 |   -6.06 1942 |  A&M-Corpus Christi
1520  Abby Jegede               =  +0.07      152  |   -0.88 2345 |   +0.95  665 |   -2.32 1657 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Mackenzie Chatfield       =  +0.07      327  |   +0.74  909 |   -0.67 2259 |   -5.13 1859 |  Washington St.
1522  Kylee Hunt                =  +0.07      253  |   -1.09 2501 |   +1.16  545 |   -4.28 1803 |  ULM
1523  Jordan Thomas             =  +0.07      133  |   +0.05 1475 |   +0.02 1556 |  +10.30  714 |  Georgia
1524  NaTallia Urlacher         =  +0.06      227  |   -0.78 2271 |   +0.84  747 |   -9.09 2169 |  Saint Mary's (CA)
1525  Grace Nelson              =  +0.06      174  |   -0.13 1637 |   +0.19 1355 |   +9.52  763 |  Illinois St.
1526  Morgan Sieper             =  +0.06      255  |   +0.32 1230 |   -0.26 1853 |   -5.46 1892 |  Tennessee Tech
1527  Julianna Almeida          =  +0.06      280  |   +1.75  388 |   -1.69 2916 |   -4.13 1794 |  Navy
1528  Erica King                =  +0.06      213  |   +0.11 1408 |   -0.05 1624 |   +0.80 1401 |  Youngstown St.
1529  Kayte-Madison Bjornstad   =  +0.06      212  |   +0.72  931 |   -0.66 2246 |   -9.33 2186 |  Samford
1530  Aleah Snead               =  +0.06      233  |   +0.18 1343 |   -0.12 1708 |   -5.21 1867 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Brynn Smith               =  +0.06      114  |   -0.27 1787 |   +0.33 1213 |   +9.49  764 |  Portland
1532  Da'Brya Clark             =  +0.05      196  |   -0.19 1694 |   +0.25 1289 |   -1.34 1587 |  Charlotte
1533  Olivia Brown              =  +0.05      228  |   +0.66  976 |   -0.61 2208 |  -11.42 2311 |  Wright St.
1534  Carletta Bennett          =  +0.05      316  |   +0.39 1176 |   -0.34 1948 |   -1.18 1577 |  Binghamton
1535  Holland Harris            =  +0.05      135  |   -0.44 1957 |   +0.49 1062 |  +10.90  689 |  Clemson
1536  Emma Hart                 =  +0.05      162  |   -0.63 2137 |   +0.68  873 |  -14.46 2487 |  Denver
1537  Jenna Villa               =  +0.05      287  |   +0.54 1070 |   -0.49 2095 |   +0.75 1406 |  Oregon St.
1538  Savannah Scott            =  +0.04      104  |   +0.27 1278 |   -0.22 1814 |   +5.41 1028 |  Auburn
1539  Taliah Lee                =  +0.04      177  |   +0.60 1020 |   -0.56 2159 |   -9.76 2214 |  Lipscomb
1540  Maeva GAUFFRENET          =  +0.04      157  |   -0.23 1750 |   +0.28 1261 |   +1.49 1349 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Maria Messling            =  +0.04      172  |   +0.34 1213 |   -0.30 1906 |   -3.10 1715 |  Western Ill.
1542  Norah Clark               =  +0.04      252  |   -0.59 2109 |   +0.63  929 |  -10.16 2238 |  Wyoming
1543  Emma Zuccon               =  +0.04      151  |   +0.52 1087 |   -0.48 2086 |   -1.76 1615 |  UAlbany
1544  Ashley Chea               =  +0.03      344  |   +1.49  492 |   -1.46 2814 |   +3.61 1174 |  Princeton
1545  Oralye Kiefer             =  +0.03      212  |   +0.23 1299 |   -0.20 1793 |   -6.08 1943 |  Sacred Heart
1546  Brynna Pukis              =  +0.03      166  |   -1.23 2594 |   +1.27  473 |   +8.74  809 |  Idaho
1547  Alanna Benoit             =  +0.03      159  |   -0.39 1915 |   +0.42 1128 |   -5.88 1930 |  Quinnipiac
1548  Jorynn Ross               =  +0.03      118  |   +0.13 1394 |   -0.10 1681 |  +13.02  594 |  Houston
1549  Jordyn Dyer               =  +0.02      216  |   -0.45 1964 |   +0.47 1077 |   -6.71 1981 |  Pacific
1550  Summah Hanson             =  +0.02      157  |   -0.69 2206 |   +0.72  847 |   +2.37 1269 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Cortney Howell            =  +0.02      132  |   -0.72 2229 |   +0.74  830 |   -3.36 1728 |  Manhattan
1552  Anna Habra                =  +0.01      247  |   -0.79 2282 |   +0.80  783 |  -12.05 2357 |  Eastern Mich.
1553  Taja Bennett              =  +0.01      108  |   +0.05 1480 |   -0.03 1604 |   -2.33 1658 |  SFA
1554  Mya Moore                 =  +0.01      123  |   -0.67 2177 |   +0.68  875 |   +3.38 1188 |  Xavier
1555  Janyah Bohanon            =  +0.01      310  |   +0.57 1042 |   -0.56 2162 |  -12.72 2396 |  Eastern Ill.
1556  Amani Williams            =  +0.01       92  |   -0.03 1555 |   +0.04 1522 |   -6.75 1987 |  ULM
1557  Teagan Erickson           =  +0.00       96  |   +0.40 1169 |   -0.40 2007 |   -5.84 1926 |  Montana St.
1558  Emani Bennett             =  -0.00      340  |   +1.11  669 |   -1.11 2624 |   -8.09 2092 |  Kansas City
1559  Aniyah Riddell            =  -0.00      100  |   +0.49 1097 |   -0.50 2100 |   +7.20  904 |  Idaho
1560  Neso Anisiobi             =  -0.01      205  |   +0.32 1233 |   -0.33 1930 |   -8.97 2156 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Halle Dolliver            =  -0.02      280  |   +0.78  882 |   -0.80 2376 |   -4.74 1837 |  Omaha
1562  Zuri Ransom               =  -0.02      179  |   -0.84 2322 |   +0.82  763 |   -2.13 1646 |  Western Mich.
1563  Frances Ulysse            =  -0.02      205  |   +1.24  608 |   -1.26 2709 |   -1.75 1613 |  Delaware
1564  Olivia McGhee             =  -0.02      160  |   -0.38 1896 |   +0.36 1183 |   +6.31  963 |  Virginia
1565  Idaysia Mercer            =  -0.02      139  |   -0.16 1669 |   +0.14 1412 |   -3.67 1759 |  Longwood
1566  Caia Rose                 =  -0.03      184  |   -0.30 1815 |   +0.27 1269 |  +10.95  685 |  Wisconsin
1567  Luna Ueda                 =  -0.03      275  |   -0.53 2040 |   +0.50 1057 |   +0.27 1455 |  Eastern Ky.
1568  Helen Holley              =  -0.03      166  |   -0.05 1567 |   +0.02 1551 |   -7.41 2040 |  Ball St.
1569  Janna Vogelaar            =  -0.03      205  |   +0.12 1397 |   -0.16 1744 |   -3.76 1764 |  Col. of Charleston
1570  Aicha Bah                 =  -0.04      192  |   -0.18 1685 |   +0.14 1410 |   -5.21 1868 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Carol Silva               =  -0.04      225  |   -0.00 1526 |   -0.04 1618 |   +1.89 1316 |  Bowling Green
1572  Lucia Sotelo Miguez       =  -0.04       87  |   -0.63 2136 |   +0.59  968 |   +0.61 1421 |  VCU
1573  Aliyah Green              =  -0.04      137  |   -0.51 2030 |   +0.47 1083 |  -10.04 2232 |  North Dakota
1574  Layla Gold                =  -0.05      194  |   -0.42 1941 |   +0.38 1174 |   -8.81 2142 |  Oakland
1575  KaMyra Barber             =  -0.05      191  |   +0.02 1502 |   -0.07 1646 |   +2.69 1241 |  North Texas
1576  Cherish Haywood           =  -0.06      192  |   -0.59 2103 |   +0.53 1015 |   -1.61 1604 |  Radford
1577  Gianna Angiolet           =  -0.06      198  |   +0.05 1478 |   -0.11 1685 |   -9.71 2210 |  UTRGV
1578  Kyndall Hunter            =  -0.06      342  |   +0.64  989 |   -0.70 2295 |   +5.26 1040 |  Purdue
1579  Laura Hauge               =  -0.06      175  |   -0.19 1697 |   +0.13 1423 |   +0.96 1390 |  St. Thomas (MN)
1580  Marina Radocaj            =  -0.06       98  |   -0.66 2169 |   +0.60  959 |   -8.68 2130 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Olivia Stephens           =  -0.06      106  |   +0.14 1382 |   -0.20 1798 |   +0.55 1428 |  Utah Valley
1582  Sophie Lentfer            =  -0.06      199  |   -0.80 2294 |   +0.73  835 |   -0.56 1516 |  UC Davis
1583  Madison Fitzgibbon        =  -0.07      279  |   +0.54 1071 |   -0.60 2200 |   -4.75 1838 |  Milwaukee
1584  Joy Madison-Key           =  -0.07      236  |   -0.20 1707 |   +0.13 1427 |   +8.59  816 |  Louisiana Tech
1585  Nyla McFadden             =  -0.08      190  |   -0.03 1550 |   -0.04 1621 |   +7.27  900 |  UCF
1586  Giana Hoddinott           =  -0.08      151  |   -0.55 2068 |   +0.47 1082 |   -1.23 1580 |  Rider
1587  Jacklynn Hosier           =  -0.08      263  |   +1.27  595 |   -1.35 2760 |   -0.15 1484 |  Vermont
1588  Mylea Monahan             =  -0.08      279  |   -0.91 2374 |   +0.83  758 |   -5.80 1920 |  Drake
1589  Yahmani McKayle           =  -0.09      311  |   -0.15 1662 |   +0.07 1500 |   -2.83 1697 |  Massachusetts
1590  Kirstine Munk             =  -0.09      194  |   -0.50 2023 |   +0.42 1138 |  -12.51 2387 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Morgan Borgstadt          =  -0.09      227  |   -1.83 2924 |   +1.74  281 |   -6.11 1945 |  UIW
1592  Beautiful Waheed          =  -0.09      209  |   -0.75 2245 |   +0.66  890 |   +7.95  852 |  Arkansas
1593  Sarah Taub                =  -0.09       92  |   -0.80 2290 |   +0.71  855 |  -10.11 2234 |  McNeese
1594  Paula Lopez               =  -0.10      391  |   +0.15 1371 |   -0.25 1846 |   -0.66 1525 |  Detroit Mercy
1595  Toni Smith                =  -0.10       95  |   +0.60 1014 |   -0.70 2293 |   -5.95 1933 |  American
1596  Madyson Elliott           =  -0.10      125  |   +0.16 1365 |   -0.25 1851 |   -7.00 2009 |  Kennesaw St.
1597  Talasia Thomas            =  -0.10      152  |   -0.03 1552 |   -0.07 1647 |   -7.45 2044 |  Kansas City
1598  Mia Hammonds              =  -0.10      239  |   -0.42 1940 |   +0.32 1228 |   -5.00 1851 |  UTSA
1599  Nevaeh Caffey             =  -0.10      388  |   +1.15  653 |   -1.26 2708 |   +4.31 1110 |  Missouri
1600  Anja Ekstrom              =  -0.11      162  |   +1.03  733 |   -1.13 2636 |   -9.12 2172 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Elizabeth Lavoie          =  -0.11      136  |   -0.16 1668 |   +0.05 1512 |   +3.18 1208 |  New Hampshire
1602  Valencia Fontenelle-Posso =  -0.11      251  |   -0.28 1798 |   +0.17 1375 |  -13.58 2443 |  McNeese
1603  Aliyah Duval              =  -0.11      151  |   +0.33 1222 |   -0.44 2037 |  -16.74 2599 |  Oral Roberts
1604  Colleena Bryant           =  -0.11      145  |   +1.47  505 |   -1.58 2868 |   -1.66 1609 |  Detroit Mercy
1605  Mar'Cyah Willis           =  -0.12       89  |   +0.08 1436 |   -0.20 1788 |  -10.50 2256 |  Sam Houston
1606  Winner Bartholomew        =  -0.12      199  |   +0.54 1061 |   -0.66 2249 |   +3.21 1206 |  Georgetown
1607  Magda Freire              =  -0.12      113  |   -0.18 1684 |   +0.07 1503 |   -0.51 1511 |  Dartmouth
1608  Anna Bassett              =  -0.12      175  |   -0.33 1847 |   +0.21 1331 |   -0.78 1536 |  UC Davis
1609  Brooke Nichelson          =  -0.13      132  |   -0.07 1576 |   -0.06 1634 |   +0.37 1445 |  Eastern Ky.
1610  Kiaya Davis               =  -0.13      139  |   +0.59 1022 |   -0.72 2304 |   -7.73 2060 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Maayan Cohen              =  -0.13      199  |   +0.15 1368 |   -0.28 1883 |   +5.06 1054 |  Middle Tenn.
1612  Kennedy Hall              =  -0.13       98  |   -0.33 1846 |   +0.20 1344 |   -7.13 2018 |  Hampton
1613  Hannah Robbins            =  -0.13      193  |   -0.25 1768 |   +0.12 1436 |   +2.33 1270 |  Weber St.
1614  Josie Gilvin              =  -0.14      226  |   -0.22 1721 |   +0.08 1485 |   -0.78 1537 |  Western Ky.
1615  Hope Counts               =  -0.14      185  |   +0.22 1311 |   -0.35 1961 |  -10.84 2277 |  Lipscomb
1616  Desireck Nieves           =  -0.14      241  |   -0.43 1953 |   +0.30 1244 |  -12.61 2393 |  Stetson
1617  Clara Koulibaly           =  -0.14      134  |   -0.22 1725 |   +0.08 1486 |   -3.01 1706 |  Wichita St.
1618  Sidney Quinn              =  -0.14       85  |   -0.40 1921 |   +0.26 1277 |   -4.25 1801 |  Navy
1619  Ella Brow                 =  -0.14       84  |   +0.15 1376 |   -0.29 1897 |  +17.26  447 |  Baylor
1620  Chikae Desdunes           =  -0.14      152  |   -1.13 2519 |   +0.98  641 |  +10.02  729 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Myriam Traore             =  -0.15      238  |   -0.49 2009 |   +0.34 1200 |   -0.23 1490 |  Robert Morris
1622  Kayla Washington          =  -0.15      107  |   +0.83  841 |   -0.98 2523 |   -6.99 2008 |  Longwood
1623  Fatima Ibrahim            =  -0.15      137  |   +0.31 1235 |   -0.46 2061 |   +4.79 1077 |  Dayton
1624  Quinn Boettinger          =  -0.15      174  |   -0.03 1549 |   -0.12 1707 |   -4.58 1825 |  Navy
1625  Shelcie LeBlanc           =  -0.15      139  |   -0.17 1679 |   +0.02 1546 |   +0.06 1467 |  Nicholls
1626  Damara Allen              =  -0.15      199  |   -0.49 2004 |   +0.33 1211 |   -4.27 1802 |  UTSA
1627  Marya Hudgins             =  -0.15      108  |   -0.39 1901 |   +0.24 1303 |  +13.27  584 |  West Virginia
1628  Kobi Barnes               =  -0.15      194  |   +1.07  698 |   -1.22 2688 |   +2.47 1255 |  West Ga.
1629  Destiny Lewis             =  -0.15       87  |   -0.94 2397 |   +0.79  787 |  -19.24 2705 |  Grambling
1630  Ave Odegard               =  -0.15      130  |   +0.40 1166 |   -0.55 2155 |  -10.21 2241 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Daisia Mitchell           =  -0.16      208  |   -1.51 2772 |   +1.36  432 |   -2.59 1678 |  App State
1632  Karis Thomas              =  -0.16      212  |   +0.18 1340 |   -0.34 1945 |   -0.53 1513 |  Purdue Fort Wayne
1633  Kaylee Yarbrough          =  -0.16      220  |   -0.36 1871 |   +0.20 1343 |  -10.23 2242 |  Samford
1634  Kamryn Mafua              =  -0.16       82  |   +0.48 1107 |   -0.64 2233 |   +5.86  991 |  Utah
1635  Leah West                 =  -0.16       84  |   +0.78  881 |   -0.95 2489 |  -11.02 2286 |  Belmont
1636  Lily Graves               =  -0.16      129  |   -0.84 2321 |   +0.67  879 |  -11.79 2343 |  Southern Ind.
1637  Hanna Medina Kajevic      =  -0.17      118  |   -1.29 2637 |   +1.12  561 |   +3.24 1203 |  Cleveland St.
1638  Gabby Mundy               =  -0.17      148  |   +0.22 1310 |   -0.39 2001 |   -5.40 1888 |  Wofford
1639  Miya Giles-Jones          =  -0.17      156  |   -0.02 1540 |   -0.16 1745 |  -10.04 2231 |  Florida A&M
1640  Camri Hobbs               =  -0.17      145  |   +0.31 1245 |   -0.48 2084 |   +7.35  895 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kimora Jenkins            =  -0.17      105  |   +0.14 1381 |   -0.32 1922 |   -2.91 1699 |  Mercer
1642  Inés Sotelo Míguez        =  -0.18      353  |   -0.27 1783 |   +0.09 1478 |   -5.09 1857 |  Stanford
1643  Aliya McIver              =  -0.18      246  |   -0.82 2314 |   +0.64  911 |   -1.11 1570 |  Rider
1644  Kat Righeimer             =  -0.18      144  |   +2.23  233 |   -2.41 3069 |   +0.43 1436 |  Northwestern
1645  Wilma Tuomi               =  -0.18      226  |   -0.47 1980 |   +0.29 1254 |   -0.93 1546 |  Iona
1646  Sienna Papanastasiou-Thom =  -0.18      239  |   +1.25  602 |   -1.44 2800 |   -0.69 1528 |  Vermont
1647  Lanelle Wright            =  -0.18      188  |   -0.01 1531 |   -0.18 1766 |   +1.05 1384 |  Grand Canyon
1648  Brenna Burk               =  -0.18      251  |   -0.54 2050 |   +0.35 1193 |   -9.45 2190 |  Little Rock
1649  Yirsy Quéliz              =  -0.18      243  |   -0.79 2279 |   +0.60  955 |   +0.74 1410 |  Northeastern
1650  Crislyn Rose              =  -0.19      362  |   +0.89  808 |   -1.08 2597 |   -5.65 1908 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Joi Williams              =  -0.19      281  |   +0.72  929 |   -0.90 2454 |   -2.97 1704 |  App State
1652  Mary Copple               =  -0.19       98  |   -1.23 2593 |   +1.05  612 |   -5.00 1852 |  Canisius
1653  Nevaeh Scott              =  -0.19      244  |   -0.13 1635 |   -0.06 1636 |   -3.89 1774 |  ULM
1654  Emma Zuniga               =  -0.19      232  |   +0.88  817 |   -1.06 2589 |  -11.89 2349 |  Portland St.
1655  Shariah Gailes            =  -0.19      190  |   +1.08  693 |   -1.27 2714 |   -5.25 1873 |  Canisius
1656  Angelina Nice             =  -0.19      249  |   -0.89 2356 |   +0.70  858 |   -4.01 1782 |  Radford
1657  Jelena Savic              =  -0.19      205  |   -0.59 2105 |   +0.39 1160 |   +4.56 1093 |  Sacramento St.
1658  Charia Smith              =  -0.20      327  |   +0.80  875 |   -0.99 2528 |   +0.16 1462 |  Bradley
1659  Rita Nazario              =  -0.20      196  |   +0.05 1482 |   -0.24 1839 |   -5.07 1856 |  CSUN
1660  Alana Rouser              =  -0.20      150  |   +0.03 1495 |   -0.23 1827 |   -3.18 1717 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Peyton Jones              =  -0.20      203  |   +0.06 1458 |   -0.26 1861 |   +9.71  753 |  Utah
1662  Celena Grant              =  -0.20      173  |   +0.37 1191 |   -0.57 2166 |   -5.39 1884 |  Canisius
1663  Kyraha Parnell            =  -0.20      125  |   +0.07 1444 |   -0.28 1875 |   +7.06  911 |  Furman
1664  Mary Carden               =  -0.21       90  |   -0.24 1758 |   +0.03 1539 |   -0.54 1514 |  Cincinnati
1665  Deja Evans                =  -0.21      241  |   +0.08 1440 |   -0.29 1891 |   -5.86 1929 |  Saint Joseph's
1666  Savannah White            =  -0.21      265  |   -0.10 1605 |   -0.11 1697 |  -13.07 2418 |  Penn St.
1667  Maria Serrano             =  -0.21      149  |   -0.68 2200 |   +0.47 1079 |  -13.94 2453 |  Evansville
1668  Kendal Brueggen           =  -0.21      164  |   -0.24 1754 |   +0.03 1545 |   +2.14 1292 |  Missouri St.
1669  Francesca Schiro          =  -0.21      363  |   +0.08 1438 |   -0.29 1899 |   +0.20 1457 |  Siena
1670  Georgi Buzzetti           =  -0.21      101  |   -0.02 1545 |   -0.19 1777 |   -3.99 1780 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Keelie O'Hollaren         =  -0.22      326  |   -0.04 1557 |   -0.18 1767 |   +1.65 1336 |  Air Force
1672  Angel Jones               =  -0.22      246  |   -1.50 2763 |   +1.28  465 |   -3.39 1734 |  Hofstra
1673  Tiani Ellison             =  -0.22      141  |   -0.14 1645 |   -0.08 1658 |   -5.50 1895 |  Central Ark.
1674  Kiarra McElrath           =  -0.22      243  |   -1.60 2825 |   +1.37  422 |   -6.67 1978 |  Hampton
1675  Mia Mancini               =  -0.23      302  |   -0.24 1759 |   +0.02 1554 |   +3.84 1154 |  Bryant
1676  Isabel Joao               =  -0.23      235  |   -0.58 2098 |   +0.36 1187 |   +1.87 1317 |  UTEP
1677  Na'Kayjah Holman          =  -0.23       84  |   -0.00 1529 |   -0.23 1822 |   -5.73 1917 |  UT Martin
1678  Klarissa Goode            =  -0.23      135  |   +0.75  902 |   -0.98 2520 |   -3.35 1727 |  Binghamton
1679  Madilyn Dogs              =  -0.24      236  |   -1.09 2502 |   +0.86  735 |   +2.22 1281 |  NJIT
1680  Katlin Kangur             =  -0.24       92  |   +0.37 1188 |   -0.61 2207 |   +5.61 1009 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Cristina Osazuwa          =  -0.24      162  |   -0.16 1666 |   -0.08 1657 |   +8.44  822 |  Kansas St.
1682  Carla Viegas              =  -0.24      316  |   +0.61 1011 |   -0.85 2412 |   +4.19 1126 |  Duquesne
1683  Eanae Dagons              =  -0.24      240  |   -0.88 2344 |   +0.64  918 |   +0.78 1403 |  Indiana St.
1684  Caitlin Frost             =  -0.24      191  |   -0.11 1617 |   -0.13 1722 |   +1.87 1319 |  Stony Brook
1685  Peyton White              =  -0.24       99  |   -0.69 2203 |   +0.45 1104 |   -5.50 1897 |  Towson
1686  ZaRihanna Rudolph         =  -0.24      184  |   +0.47 1117 |   -0.71 2301 |   -4.80 1842 |  Jacksonville
1687  Skylie Barker             =  -0.24       83  |   +0.73  920 |   -0.98 2517 |   -3.43 1737 |  Idaho St.
1688  Sarah Deng                =  -0.24      211  |   -1.18 2554 |   +0.93  671 |   +1.28 1366 |  LMU (CA)
1689  Caroline Lyles            =  -0.25      185  |   -0.86 2329 |   +0.61  945 |   -9.77 2216 |  Tarleton St.
1690  Amber Scalia              =  -0.25      187  |   -0.72 2226 |   +0.47 1085 |   +9.78  750 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Samantha Serrano          =  -0.25      145  |   -0.67 2176 |   +0.42 1141 |   -7.81 2065 |  East Texas A&M
1692  Dora Kastl                =  -0.25      174  |   +0.07 1446 |   -0.32 1927 |   +0.60 1424 |  Yale
1693  Maya Woodson              =  -0.25      159  |   -0.75 2249 |   +0.50 1047 |   -7.60 2053 |  Hampton
1694  Kenleigh Woods            =  -0.26      276  |   -0.66 2166 |   +0.40 1152 |   -0.73 1534 |  Eastern Ky.
1695  Mya Wardle                =  -0.26      383  |   -1.08 2492 |   +0.83  761 |   -1.27 1585 |  Bradley
1696  Eva Wilkerson             =  -0.26      202  |   -1.27 2618 |   +1.01  626 |   -4.55 1821 |  Towson
1697  Joi Johnson               =  -0.26       94  |   +0.02 1507 |   -0.28 1886 |  -11.30 2308 |  Jackson St.
1698  Liv Yergensen             =  -0.26      127  |   -1.23 2586 |   +0.96  652 |   -6.91 1999 |  Pacific
1699  Izzy Adams                =  -0.26      256  |   -0.30 1820 |   +0.04 1528 |   +3.93 1147 |  Bryant
1700  Maya Thompson             =  -0.27      132  |   +1.79  374 |   -2.05 3006 |   -6.27 1953 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Clearia Peterson          =  -0.27      131  |   -1.07 2480 |   +0.79  785 |   +5.25 1041 |  Austin Peay
1702  Maren Schmotzer           =  -0.27      168  |   -0.73 2233 |   +0.45 1097 |  -12.56 2391 |  UNI
1703  Audrey Annee              =  -0.27      108  |   -0.47 1985 |   +0.20 1351 |   +0.69 1413 |  Army West Point
1704  Morgan Matthews           =  -0.28      229  |   -0.20 1705 |   -0.07 1653 |   +0.53 1429 |  Northeastern
1705  Paris Lauro               =  -0.28      115  |   +0.44 1136 |   -0.72 2305 |   +1.05 1383 |  Weber St.
1706  Olivia Fleming            =  -0.28      271  |   -0.54 2058 |   +0.27 1273 |   -5.70 1915 |  Lehigh
1707  Braxcynn Baker            =  -0.28      284  |   -0.76 2254 |   +0.48 1070 |   +3.66 1172 |  Southern Ill.
1708  JaKayla Thompson          =  -0.28      173  |   -1.46 2746 |   +1.18  533 |   -6.01 1935 |  Liberty
1709  Isobel Bunyan             =  -0.28      100  |   -0.81 2305 |   +0.53 1018 |   -5.92 1931 |  Montana St.
1710  Alexis Eberz              =  -0.28      200  |   +0.90  797 |   -1.19 2668 |   -1.02 1557 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Celaine Ricco             =  -0.28      115  |   -0.80 2291 |   +0.51 1038 |  +11.12  676 |  Syracuse
1712  Tina Njike                =  -0.28      262  |   -0.46 1967 |   +0.17 1372 |   +2.37 1267 |  Penn
1713  Chloe Vasquez             =  -0.28      314  |   -0.38 1891 |   +0.09 1476 |   -1.71 1611 |  Iona
1714  Ella Wickstrom            =  -0.29      225  |   +0.04 1486 |   -0.33 1929 |   -6.22 1950 |  Buffalo
1715  Sydney-James Desroches    =  -0.29      215  |   -0.90 2366 |   +0.61  944 |   -0.20 1487 |  ETSU
1716  Quinn Eubank              =  -0.29      289  |   -0.25 1769 |   -0.04 1610 |   -9.53 2196 |  Belmont
1717  Jayla McClinton           =  -0.29      174  |   +0.61 1007 |   -0.91 2457 |   -8.28 2103 |  SIUE
1718  Emerie Bohanon            =  -0.29       96  |   -0.02 1546 |   -0.27 1867 |   -2.26 1653 |  Central Ark.
1719  Princess Moody            =  -0.29      327  |   -1.55 2797 |   +1.26  482 |   -5.72 1916 |  Providence
1720  Lydia Cajuste             =  -0.30      160  |   -0.10 1612 |   -0.19 1781 |   -7.30 2034 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Alaina Dadzie             =  -0.30      106  |   +0.99  748 |   -1.29 2723 |   -0.36 1500 |  Bucknell
1722  Shakirah Edwards          =  -0.30      222  |   -0.74 2242 |   +0.45 1107 |   -7.88 2072 |  Troy
1723  Mya Skoff                 =  -0.30      303  |   +0.47 1114 |   -0.77 2353 |   -3.57 1748 |  Omaha
1724  Blayke Brackens           =  -0.30      114  |   -0.48 2001 |   +0.18 1362 |   -7.02 2011 |  East Texas A&M
1725  Makayla Johnson           =  -0.30      248  |   -1.19 2561 |   +0.89  710 |   +1.29 1364 |  George Mason
1726  Naia Tanuvasa             =  -0.30      195  |   -0.61 2121 |   +0.30 1240 |   -0.12 1481 |  Utah Valley
1727  Hayden Hearst             =  -0.31       99  |   +0.50 1094 |   -0.81 2387 |  +13.59  574 |  Texas St.
1728  Jocelyn Tate              =  -0.31      180  |   -0.66 2171 |   +0.35 1195 |  -25.54 2927 |  Southern U.
1729  Jalyn Brown               =  -0.31      223  |   +0.90  799 |   -1.22 2685 |   -1.73 1612 |  UT Arlington
1730  Paige Engels              =  -0.32      156  |   -0.20 1701 |   -0.12 1705 |   -6.22 1951 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Stacy Chovino             =  -0.32      235  |   -0.41 1932 |   +0.09 1474 |   +4.10 1134 |  New Mexico St.
1732  Gabby Wilke               =  -0.32      158  |   -0.57 2082 |   +0.24 1291 |   -7.32 2035 |  Loyola Chicago
1733  Carolina Williams         =  -0.32      248  |   -0.49 2010 |   +0.17 1380 |   +4.03 1139 |  New Hampshire
1734  Shyla Montgomery          =  -0.33      300  |   -0.93 2385 |   +0.60  958 |   +1.77 1327 |  UAlbany
1735  Rosa Smith                =  -0.33      176  |   -0.85 2325 |   +0.52 1031 |   +0.68 1415 |  UC San Diego
1736  Emma Deste                =  -0.33      113  |   -0.81 2302 |   +0.48 1069 |  -15.26 2532 |  North Ala.
1737  Kendall Barnes            =  -0.33      110  |   -0.30 1819 |   -0.02 1597 |   -5.49 1894 |  Milwaukee
1738  Trinity Massenberg        =  -0.33      190  |   +0.00 1520 |   -0.33 1933 |   +0.05 1469 |  George Mason
1739  Sydney Mobley             =  -0.33      150  |   -0.10 1610 |   -0.23 1829 |  +13.21  587 |  Ohio St.
1740  Rezia Castillo            =  -0.33      232  |   -0.30 1818 |   -0.03 1602 |   -4.52 1817 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Aoibhe Gormley            =  -0.33      146  |   +0.17 1357 |   -0.50 2104 |   -4.20 1799 |  Boston U.
1742  Aniyah Ruddock            =  -0.33      194  |   +0.09 1425 |   -0.43 2032 |   -6.98 2005 |  Arkansas St.
1743  Lorena Awou               =  -0.33      116  |   +0.09 1431 |   -0.42 2027 |  +21.74  316 |  Baylor
1744  Johlana Tatum             =  -0.34      143  |   -0.95 2408 |   +0.62  943 |  -13.15 2423 |  Grambling
1745  Khloe Lemon               =  -0.34      194  |   -0.49 2013 |   +0.16 1392 |   +4.93 1061 |  High Point
1746  Olivia Rodrigues          =  -0.34      228  |   -0.54 2056 |   +0.20 1342 |   -6.72 1984 |  Providence
1747  Mary Gibbons              =  -0.34      243  |   -0.59 2114 |   +0.25 1283 |   -5.86 1928 |  Navy
1748  Milagros Morell           =  -0.34      176  |   +0.36 1197 |   -0.70 2294 |   -7.07 2013 |  Oakland
1749  Doyinsola Modesayor Lijir =  -0.35      218  |   +1.76  386 |   -2.10 3017 |   +3.35 1193 |  DePaul
1750  Claudia Fiel              =  -0.35      231  |   -0.86 2332 |   +0.52 1033 |   +0.79 1402 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  McKenna Johnson           =  -0.35       96  |   -0.48 1995 |   +0.13 1428 |   -4.93 1849 |  North Dakota St.
1752  Sam Wills                 =  -0.35      110  |   +0.03 1496 |   -0.38 1992 |   -4.68 1831 |  Harvard
1753  Katelyn Field             =  -0.35       90  |   +0.23 1301 |   -0.59 2181 |   +2.20 1284 |  Oregon St.
1754  Paula Pique               =  -0.35      303  |   -0.04 1562 |   -0.31 1915 |   +1.47 1352 |  Cleveland St.
1755  Charlotte Tuhy            =  -0.36      117  |   +0.12 1401 |   -0.47 2069 |   -5.66 1910 |  Stanford
1756  Sanai Tyler               =  -0.36      100  |   -0.33 1840 |   -0.03 1603 |   +0.80 1400 |  Monmouth
1757  Destinee Salgado          =  -0.36      119  |   +0.29 1260 |   -0.65 2241 |   -3.39 1735 |  Charlotte
1758  Sofia Vitucci             =  -0.36      252  |   +1.06  708 |   -1.42 2796 |   -4.54 1820 |  Canisius
1759  Addison Rhodes            =  -0.36      176  |   -0.53 2047 |   +0.17 1379 |   +2.44 1261 |  Fairfield
1760  Grace Carstensen          =  -0.37      122  |   -1.23 2588 |   +0.86  732 |   -8.03 2086 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Jamiria Jones             =  -0.37      205  |   -0.90 2363 |   +0.53 1012 |   +0.48 1433 |  Ga. Southern
1762  Keyarah Rainey            =  -0.37       88  |   +0.63  999 |   -1.00 2534 |   -3.68 1760 |  Towson
1763  Carla Ramirez             =  -0.38      339  |   -1.03 2457 |   +0.66  900 |   -6.83 1994 |  New Haven
1764  Bolanle Yussuf            =  -0.38      108  |   -0.68 2196 |   +0.30 1238 |  +11.16  674 |  BYU
1765  Maddie Heiss              =  -0.38      280  |   +0.17 1353 |   -0.55 2151 |   -7.28 2031 |  Wofford
1766  Chloe Escanillas          =  -0.38      170  |   +0.42 1155 |   -0.80 2378 |   -5.18 1863 |  Marist
1767  Karsen Marshall           =  -0.38      199  |   -0.88 2342 |   +0.50 1056 |   +0.40 1442 |  Indiana St.
1768  Emily Bratton             =  -0.38      189  |   +0.25 1290 |   -0.63 2224 |   -2.40 1668 |  Marshall
1769  Karis Finley              =  -0.38      159  |   -0.73 2234 |   +0.35 1196 |   -5.51 1898 |  Drake
1770  AISSATOU.KEITA            =  -0.38       87  |   -0.68 2193 |   +0.30 1243 |   +2.62 1246 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Carsyn Swaney             =  -0.39      170  |   -0.37 1881 |   -0.02 1589 |   -3.45 1739 |  Middle Tenn.
1772  Jing Xuan Zheng           =  -0.39      310  |   -0.77 2270 |   +0.39 1165 |  -11.16 2295 |  Tennessee St.
1773  Alexandra Eldredge        =  -0.39      148  |   -1.62 2833 |   +1.23  499 |   +0.37 1444 |  Dartmouth
1774  Emma Najjuma              =  -0.39      133  |   -0.34 1852 |   -0.05 1628 |   +1.15 1374 |  Santa Clara
1775  Mikayla Johnson           =  -0.39      127  |   +0.17 1358 |   -0.56 2160 |   +9.15  786 |  UCF
1776  Yaiza Paredes Diaz        =  -0.39      138  |   -0.55 2067 |   +0.16 1390 |   +4.82 1072 |  Southern Ill.
1777  D'Asia Thomas-Harris      =  -0.39      221  |   -0.22 1728 |   -0.17 1761 |   +8.78  807 |  Arkansas
1778  Audreonia Benson          =  -0.39      180  |   -1.42 2718 |   +1.03  621 |   -7.63 2056 |  Arkansas St.
1779  Olivia Shaughnessy        =  -0.39      143  |   -1.73 2879 |   +1.34  442 |   -0.58 1518 |  Loyola Maryland
1780  Aurelie Vanderstraeten    =  -0.39      151  |   -0.64 2147 |   +0.25 1287 |   -2.24 1651 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Logan Luebbers Palmer     =  -0.40      167  |   -0.04 1558 |   -0.36 1965 |   -5.07 1855 |  Radford
1782  Denver Carlton            =  -0.40      174  |   -0.21 1713 |   -0.19 1782 |   +1.25 1367 |  William & Mary
1783  Aidan Langley             =  -0.40      201  |   -0.30 1817 |   -0.10 1683 |   -1.49 1597 |  Loyola Maryland
1784  Elizabeth Abiara          =  -0.40      172  |   +0.43 1151 |   -0.83 2399 |   +3.35 1194 |  Sacramento St.
1785  Ella Mahaffey             =  -0.40      198  |   +0.09 1428 |   -0.50 2098 |   -5.50 1896 |  Colgate
1786  Jaeda Wilson              =  -0.41      192  |   -0.14 1643 |   -0.27 1870 |   -1.19 1578 |  George Washington
1787  Kiara Croskey             =  -0.41      189  |   -1.55 2799 |   +1.15  552 |   +5.73  999 |  Austin Peay
1788  Drew Jordon               =  -0.41      144  |   -1.41 2710 |   +1.00  629 |   -7.18 2022 |  New Mexico
1789  Arynn Finley              =  -0.41      188  |   -1.56 2802 |   +1.15  548 |   -1.92 1626 |  Arizona
1790  Caylee Simpson            =  -0.41      139  |   -1.07 2482 |   +0.66  896 |  -13.51 2442 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Tegan Young               =  -0.41      122  |   -0.13 1640 |   -0.28 1884 |   -3.64 1755 |  UC Davis
1792  Fernanda Ovalle           =  -0.41      270  |   -0.23 1743 |   -0.19 1775 |  -13.46 2440 |  Eastern Mich.
1793  Nina Horvath              =  -0.42      109  |   -0.82 2313 |   +0.41 1151 |   -4.71 1833 |  East Texas A&M
1794  Amiyah Buchanan           =  -0.42      160  |   +0.25 1291 |   -0.66 2254 |  -14.30 2470 |  Southern Ind.
1795  Olivia Kulyk              =  -0.42      191  |   -1.34 2666 |   +0.93  674 |   -2.39 1664 |  Fordham
1796  Lina Falk                 =  -0.42      272  |   -0.89 2355 |   +0.47 1080 |   -1.35 1589 |  Pepperdine
1797  Kiyoko Proctor            =  -0.42      311  |   -0.75 2246 |   +0.33 1215 |   -7.11 2015 |  SIUE
1798  Malaya Jones              =  -0.42      315  |   -1.13 2525 |   +0.71  852 |   -1.12 1572 |  Louisiana
1799  Angela Carroll            =  -0.42      196  |   +0.06 1466 |   -0.48 2074 |   -6.66 1977 |  Arkansas St.
1800  Laura Silva               =  -0.42      227  |   -1.20 2568 |   +0.78  795 |   -5.69 1911 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Aisha Dabo                =  -0.43      133  |   -0.53 2043 |   +0.10 1463 |   -1.45 1595 |  Drexel
1802  Alayna Kraus              =  -0.43      177  |   -0.39 1911 |   -0.04 1611 |   -0.14 1482 |  San Diego St.
1803  Mallory McQuietor         =  -0.43      222  |   -0.23 1747 |   -0.20 1789 |  -12.73 2397 |  Denver
1804  Jada Kennedy              =  -0.43      117  |   +0.96  767 |   -1.39 2782 |   +6.18  973 |  Portland
1805  Erica Finney              =  -0.43      178  |   +1.02  736 |   -1.45 2810 |   +0.48 1432 |  LMU (CA)
1806  Tamar Bargal              =  -0.44       87  |   -0.15 1655 |   -0.29 1892 |   -7.78 2063 |  San Jose St.
1807  Briana Rivera             =  -0.44      262  |   -0.59 2108 |   +0.15 1396 |  -10.36 2247 |  Samford
1808  Asa Wolfram               =  -0.44      147  |   -0.32 1833 |   -0.12 1704 |   +1.48 1350 |  Idaho St.
1809  Kodee Williams-Sefo       =  -0.45      148  |   -0.56 2077 |   +0.11 1450 |   +2.12 1294 |  Xavier
1810  Jaida Mcdonald            =  -0.45      137  |   -1.08 2486 |   +0.63  926 |   -8.28 2102 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Anika Hyland              =  -0.45      128  |   -0.64 2145 |   +0.19 1358 |   -9.85 2218 |  SFA
1812  Liz Freihofer             =  -0.45      316  |   -0.66 2161 |   +0.20 1340 |   -0.66 1523 |  Eastern Ky.
1813  Charish Thompson          =  -0.46      190  |   -0.52 2034 |   +0.06 1507 |   -3.40 1736 |  Charlotte
1814  Emerald Parker            =  -0.46      223  |   -0.58 2094 |   +0.12 1435 |  +10.08  724 |  Texas A&M
1815  Sarah Miller              =  -0.46      147  |   -0.96 2416 |   +0.50 1048 |   -1.11 1571 |  UC Irvine
1816  Chanel Ndi                =  -0.46       98  |   -0.10 1603 |   -0.36 1971 |   -8.39 2115 |  Col. of Charleston
1817  Sophia Loden              =  -0.46      194  |   +0.20 1324 |   -0.66 2248 |  -15.30 2534 |  Southern Ind.
1818  Tyana Walker              =  -0.46      233  |   -0.20 1709 |   -0.26 1856 |   +1.28 1365 |  Elon
1819  Destini Craig             =  -0.46      257  |   +1.01  742 |   -1.47 2823 |   -1.89 1624 |  IU Indy
1820  Emory Klatt               =  -0.47      202  |   +0.71  935 |   -1.18 2661 |  -11.81 2344 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Abigail Holtman           =  -0.47      244  |   -0.57 2084 |   +0.10 1465 |   +1.18 1372 |  Mercer
1822  Lexi Carlsen              =  -0.47      192  |   +0.70  943 |   -1.17 2655 |   -8.23 2098 |  Drake
1823  Ofek Talker               =  -0.47      129  |   +0.19 1336 |   -0.66 2245 |   +5.64 1005 |  DePaul
1824  Alex Pirog                =  -0.47      130  |   -0.56 2073 |   +0.08 1482 |   -8.24 2099 |  Northern Colo.
1825  Peyton Hoblock            =  -0.47      137  |   -0.91 2370 |   +0.44 1116 |   -0.26 1494 |  Dartmouth
1826  Zaniah Zellous            =  -0.47       86  |   -0.39 1905 |   -0.09 1664 |   -8.83 2146 |  East Carolina
1827  Finley van Bree           =  -0.47      115  |   -0.31 1823 |   -0.17 1760 |   +4.62 1090 |  Western Caro.
1828  Maria Mejia               =  -0.47      101  |   -0.48 1993 |   +0.00 1573 |  -12.96 2411 |  UC Riverside
1829  Nalyce Dudley             =  -0.48      253  |   -1.16 2543 |   +0.68  878 |   -9.04 2164 |  Sacred Heart
1830  Madison Carlton           =  -0.48      176  |   +0.13 1385 |   -0.62 2216 |  +10.03  727 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Aniya Palmer              =  -0.48      127  |   -1.46 2745 |   +0.97  650 |   -9.45 2191 |  Alabama A&M
1832  Jada Graves               =  -0.49      141  |   -1.27 2621 |   +0.78  791 |  -11.45 2315 |  Lamar University
1833  Antil Snoddy              =  -0.49      109  |   -0.52 2035 |   +0.03 1536 |   +2.73 1237 |  Missouri St.
1834  Vanessa Sepulveda         =  -0.49      149  |   -0.66 2170 |   +0.18 1368 |   -6.97 2003 |  Old Dominion
1835  JoJo Nworie               =  -0.49      164  |   -0.26 1774 |   -0.23 1828 |  -11.63 2329 |  Pacific
1836  Gracie Gallegos           =  -0.49      243  |   -0.49 2011 |   -0.00 1580 |   +0.31 1453 |  UC Irvine
1837  Allyson Ferguson          =  -0.49      148  |   -1.16 2541 |   +0.66  891 |   -7.95 2079 |  Arkansas St.
1838  Zoe Shanahan              =  -0.49       95  |   -0.19 1691 |   -0.31 1913 |   -5.38 1883 |  Pepperdine
1839  Da’Nae Jefferson          =  -0.49       93  |   -0.41 1927 |   -0.08 1663 |   -9.08 2167 |  Northern Colo.
1840  Sophia LeGoullon          =  -0.50       84  |   -0.63 2141 |   +0.14 1416 |   -2.41 1669 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Abbie Boutilier           =  -0.50      204  |   -1.86 2936 |   +1.37  429 |  -14.76 2504 |  Eastern Ill.
1842  Maya Chocano              =  -0.50      145  |   -0.66 2173 |   +0.17 1382 |   -6.98 2006 |  Arkansas St.
1843  Jacei Denley              =  -0.50      227  |   -0.63 2134 |   +0.13 1424 |   -7.88 2073 |  Lamar University
1844  Esther Kursite            =  -0.50      171  |   -0.67 2175 |   +0.16 1386 |   -8.66 2129 |  South Alabama
1845  Maddie Rice               =  -0.51      229  |   +0.49 1103 |   -0.99 2530 |   +4.30 1113 |  UMass Lowell
1846  Precious Omoshola         =  -0.51      159  |   -0.47 1987 |   -0.04 1609 |   -1.26 1584 |  Fordham
1847  Hannah Coons              =  -0.51      148  |   +0.66  979 |   -1.17 2658 |  -17.52 2629 |  Oral Roberts
1848  Kirsten Lewis-Williams    =  -0.51      272  |   -0.36 1866 |   -0.16 1748 |   -1.00 1556 |  Eastern Ky.
1849  Helena Danielewicz        =  -0.52      181  |   -0.03 1553 |   -0.49 2087 |   +4.49 1096 |  Wake Forest
1850  Linda Amaning             =  -0.52      144  |   -0.53 2049 |   +0.01 1557 |   -6.12 1946 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Ava Markowski             =  -0.52      215  |   -0.35 1865 |   -0.17 1759 |   -5.94 1932 |  Omaha
1852  Olivia Moore              =  -0.52      171  |   +0.35 1207 |   -0.87 2430 |  -16.87 2607 |  Northern Ariz.
1853  Amy Kurkowski             =  -0.53      235  |   -0.78 2275 |   +0.25 1282 |   -6.96 2000 |  North Ala.
1854  KK Brodie                 =  -0.53      206  |   -0.81 2303 |   +0.28 1257 |  -11.45 2316 |  Belmont
1855  Elise Horne               =  -0.53       97  |   +0.07 1449 |   -0.60 2197 |  -13.98 2455 |  UTRGV
1856  Dagny Slomack             =  -0.53      167  |   -0.00 1528 |   -0.53 2127 |   +6.81  926 |  UMBC
1857  Jarahle Daniels           =  -0.53      188  |   -0.92 2376 |   +0.38 1168 |   -1.15 1574 |  Bethune-Cookman
1858  Madison Ruff              =  -0.53      211  |   -0.84 2324 |   +0.31 1235 |   -6.60 1973 |  Winthrop
1859  Savannah McGowan          =  -0.53      106  |   -0.29 1803 |   -0.25 1844 |   -4.37 1808 |  St. Thomas (MN)
1860  Hannah Griffin            =  -0.54      280  |   +0.79  876 |   -1.33 2745 |   -6.72 1982 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Casey Vyverman            =  -0.54      172  |   -0.98 2429 |   +0.44 1111 |   -3.11 1716 |  Western Mich.
1862  Kaleigh Thompson          =  -0.54      167  |   +0.20 1323 |   -0.74 2323 |   +7.50  881 |  Louisiana Tech
1863  Vivian Onugha             =  -0.54      175  |   -0.66 2160 |   +0.12 1444 |   -7.12 2016 |  Fla. Atlantic
1864  Kylie Marshall            =  -0.54      158  |   -1.13 2522 |   +0.58  978 |   +7.13  908 |  Southern Miss.
1865  Myka Perry                =  -0.54      236  |   -0.39 1913 |   -0.15 1740 |   -8.76 2136 |  SFA
1866  Millie Perry              =  -0.55      122  |   +0.05 1474 |   -0.59 2192 |   -2.72 1688 |  Rider
1867  Noelle Anthon             =  -0.55       82  |   -0.63 2130 |   +0.08 1491 |   +0.43 1438 |  Marquette
1868  Jessie Joaquim            =  -0.55      251  |   -1.08 2489 |   +0.53 1016 |   -9.61 2199 |  Akron
1869  Eunicia Salgado           =  -0.55      323  |   +0.02 1500 |   -0.58 2174 |   +1.76 1328 |  Boston College
1870  Erin Sellers              =  -0.55      145  |   -0.17 1676 |   -0.38 1995 |   -4.82 1843 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Kaiya Rain Tucker         =  -0.55      325  |   -0.71 2219 |   +0.15 1395 |   +1.32 1363 |  Siena
1872  Addison Godby             =  -0.56      191  |   -1.36 2681 |   +0.81  776 |  -13.11 2421 |  Stetson
1873  Karsyn Norman             =  -0.56      334  |   +0.60 1016 |   -1.16 2649 |   -8.78 2137 |  Ball St.
1874  Deborah Orianegbena       =  -0.56      258  |   +0.60 1017 |   -1.16 2648 |   -9.07 2165 |  South Alabama
1875  Kate Holmquist            =  -0.56       86  |   -0.76 2257 |   +0.21 1339 |   -8.46 2122 |  Montana
1876  Emilie Brzoňová           =  -0.56      126  |   -0.27 1779 |   -0.29 1900 |   -1.53 1600 |  Virginia
1877  Giselle Grant             =  -0.56      154  |   -1.40 2705 |   +0.84  749 |   -4.17 1797 |  Iona
1878  Britiya Curtis            =  -0.56      296  |   -0.57 2086 |   +0.01 1560 |   -2.77 1691 |  Nicholls
1879  Alena Fusetti             =  -0.56      177  |   -0.32 1829 |   -0.25 1840 |   -6.21 1949 |  Mercyhurst
1880  Jada Leonard              =  -0.56      142  |   -0.42 1936 |   -0.14 1731 |   -1.15 1575 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Elyse Mitchell            =  -0.56      151  |   -0.92 2378 |   +0.36 1186 |  -11.99 2355 |  CSU Bakersfield
1882  Tatiana Collazo           =  -0.57      132  |   -1.26 2613 |   +0.69  862 |   -2.05 1639 |  UTEP
1883  Sophi Hutchison           =  -0.57      104  |   -1.10 2509 |   +0.54 1008 |   -7.89 2075 |  La Salle
1884  Elle Blatchford           =  -0.57      187  |   +0.31 1243 |   -0.88 2433 |   -3.96 1777 |  North Florida
1885  Dylan Philip              =  -0.57      111  |   -0.71 2223 |   +0.15 1407 |  -10.15 2237 |  Montana St.
1886  Ma'Riya Vincent           =  -0.57      250  |   -0.48 2003 |   -0.08 1662 |   -5.61 1905 |  Wichita St.
1887  Felicia Jacobs            =  -0.57      163  |   -1.53 2784 |   +0.96  654 |   -5.05 1853 |  Hofstra
1888  Indya Davis               =  -0.57      247  |   -1.06 2474 |   +0.48 1066 |  -19.33 2711 |  Central Mich.
1889  Isabella Miljkovic        =  -0.57       82  |   -0.48 1998 |   -0.09 1671 |   -5.30 1877 |  Western Mich.
1890  Gabby Scott               =  -0.58      101  |   +0.77  895 |   -1.34 2753 |   +1.10 1380 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Alex Newson               =  -0.58      230  |   +0.04 1489 |   -0.62 2213 |   +3.04 1220 |  Rhode Island
1892  Cora Olsen                =  -0.58      158  |   -1.17 2550 |   +0.59  971 |   -5.43 1889 |  Omaha
1893  Noa Lopez Tallon          =  -0.58      201  |   -0.35 1859 |   -0.23 1832 |   -2.49 1672 |  UAlbany
1894  Elizabeth Archer          =  -0.59      163  |   +0.53 1079 |   -1.11 2622 |   -9.88 2222 |  American
1895  Jadeah Marshall           =  -0.59      115  |   -0.38 1898 |   -0.20 1792 |   -7.53 2050 |  Buffalo
1896  Kyaija Stewart            =  -0.59      113  |   -0.54 2054 |   -0.05 1623 |  -14.27 2468 |  Presbyterian
1897  Colleen Phiri             =  -0.59      253  |   -0.77 2265 |   +0.18 1363 |   -6.45 1965 |  Holy Cross
1898  Jaety Mandaquit           =  -0.59      121  |   -0.68 2195 |   +0.09 1475 |   +0.66 1418 |  Sacramento St.
1899  Laila Abdurraqib          =  -0.59      190  |   +0.46 1121 |   -1.05 2573 |   -7.66 2057 |  New Mexico
1900  Tessa Towers              =  -0.59      251  |   +0.51 1089 |   -1.10 2615 |   -7.12 2017 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Elyse MacDonough          =  -0.59      241  |   -0.91 2373 |   +0.32 1225 |   +0.59 1425 |  St. Bonaventure
1902  Meghan Murray             =  -0.59      214  |   +0.86  828 |   -1.45 2809 |   +0.40 1441 |  Robert Morris
1903  Peyton Hill               =  -0.59      316  |   +0.54 1067 |   -1.13 2634 |  -13.39 2434 |  Eastern Mich.
1904  Jaidyn Elam               =  -0.59       91  |   -1.04 2463 |   +0.45 1109 |   -8.99 2158 |  Arkansas St.
1905  Promise Njoku             =  -0.60      103  |   -1.79 2904 |   +1.19  517 |   +2.72 1238 |  UNCW
1906  Kimora Smith              =  -0.60       85  |   -0.68 2197 |   +0.08 1484 |  -11.46 2320 |  South Carolina St.
1907  Brooklyn Hall             =  -0.60      250  |   -0.07 1584 |   -0.53 2128 |   -2.55 1674 |  Marquette
1908  Justine Mouyokolo         =  -0.60      102  |   +0.18 1338 |   -0.79 2364 |   +3.26 1201 |  New Mexico St.
1909  Deena Holmes              =  -0.60       84  |   -0.09 1600 |   -0.51 2110 |  -23.81 2865 |  Southeastern La.
1910  Erica Carr                =  -0.60      177  |   -0.12 1633 |   -0.48 2077 |  -19.54 2723 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Erin Rodgers              =  -0.60      178  |   -0.56 2081 |   -0.04 1615 |   -6.39 1960 |  Fla. Atlantic
1912  Mia Galbraith             =  -0.60      148  |   -0.09 1601 |   -0.51 2109 |   -8.13 2093 |  Northern Colo.
1913  Anja Djukic               =  -0.61      181  |   -0.63 2138 |   +0.03 1541 |   -4.50 1815 |  Coastal Carolina
1914  Katie Fox                 =  -0.61      138  |   -0.81 2307 |   +0.21 1333 |   -8.79 2139 |  SFA
1915  Lianna Baxter             =  -0.61      164  |   -1.04 2460 |   +0.43 1122 |   -4.03 1785 |  Oakland
1916  Alanna Tatum              =  -0.61      115  |   -1.41 2716 |   +0.80  781 |   -4.36 1807 |  ETSU
1917  Nora Arozena              =  -0.61       94  |   -0.94 2400 |   +0.33 1214 |   -1.64 1606 |  Boston College
1918  Denver Anderson           =  -0.61      191  |   -1.37 2684 |   +0.75  817 |   -4.79 1841 |  Southern Utah
1919  Tkiyah Nelson             =  -0.61      301  |   +0.21 1314 |   -0.83 2389 |   +4.17 1129 |  Southern Ill.
1920  Mia Gaines                =  -0.61      116  |   -0.65 2155 |   +0.04 1530 |   -0.11 1479 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  T'yana Todd               =  -0.62      278  |   +0.28 1268 |   -0.90 2447 |   +1.62 1338 |  Grand Canyon
1922  Shanaii Gamble            =  -0.62      220  |   -0.66 2164 |   +0.04 1524 |  -18.21 2662 |  Coppin St.
1923  Aaryn Battle              =  -0.62      214  |   -1.45 2737 |   +0.83  755 |   -9.07 2166 |  Hampton
1924  Nuria Mucongo             =  -0.62       96  |   -0.97 2419 |   +0.34 1201 |  -11.69 2334 |  ULM
1925  Caitlyn Jones             =  -0.62      434  |   +0.58 1031 |   -1.20 2673 |   +6.62  939 |  UCF
1926  London Harvey             =  -0.62      163  |   -1.46 2743 |   +0.83  752 |   -6.98 2007 |  Longwood
1927  Janie Bachmann            =  -0.62      247  |   -0.74 2237 |   +0.11 1449 |   -7.35 2037 |  Holy Cross
1928  Makiah Asidanya           =  -0.62      110  |   -0.87 2338 |   +0.25 1285 |   -3.59 1749 |  UC Irvine
1929  Myah Hazelton             =  -0.62      130  |   -1.36 2679 |   +0.74  829 |   +8.25  831 |  Rice
1930  Lexi Sepulveda            =  -0.62      166  |   -0.40 1920 |   -0.23 1818 |  -14.56 2491 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Mia Moore                 =  -0.63      158  |   -2.15 3020 |   +1.52  358 |   -9.87 2220 |  Queens (NC)
1932  Madison Ohm               =  -0.63      283  |   +0.12 1398 |   -0.75 2340 |   -6.04 1940 |  Marist
1933  Ineivi Plata              =  -0.63      209  |   -0.46 1973 |   -0.17 1758 |  -17.72 2638 |  Saint Peter's
1934  Jasmine Nivar             =  -0.63      156  |   -0.70 2211 |   +0.07 1501 |   +3.84 1155 |  Florida St.
1935  Trinity Jones             =  -0.63      125  |   +0.32 1227 |   -0.96 2499 |   +0.13 1465 |  Cornell
1936  Sahnya Jah                =  -0.63      155  |   -0.61 2125 |   -0.02 1595 |   -3.06 1711 |  Cincinnati
1937  Dylan Mogel               =  -0.64       83  |   -0.14 1650 |   -0.49 2094 |   -0.90 1542 |  Seattle U
1938  Tyler Edwards             =  -0.64      172  |   -0.36 1868 |   -0.28 1881 |   -2.44 1671 |  Loyola Maryland
1939  Cha Gardner               =  -0.64      152  |   -0.79 2281 |   +0.15 1405 |   -9.85 2219 |  SFA
1940  Sa'lah Hemingway          =  -0.64      188  |   -0.05 1566 |   -0.59 2190 |   -2.34 1660 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Nuria Ausaverri           =  -0.64      107  |   +0.10 1422 |   -0.74 2326 |   +1.94 1310 |  Boston College
1942  Natalia Hall-Rosa         =  -0.64       82  |   +0.39 1177 |   -1.03 2560 |   +0.01 1471 |  Boston College
1943  Anilys Rolon              =  -0.64      172  |   -0.66 2168 |   +0.02 1555 |   -5.70 1913 |  Col. of Charleston
1944  Amy Jakpa                 =  -0.65      140  |   -1.03 2454 |   +0.38 1170 |   -8.27 2101 |  UNC Greensboro
1945  Reagan Sipla              =  -0.65      263  |   -0.15 1652 |   -0.50 2101 |   -3.50 1744 |  IU Indy
1946  Melissa Odom              =  -0.65      125  |   -0.31 1827 |   -0.34 1942 |   +5.36 1034 |  Florida St.
1947  Ava Locklear              =  -0.65      293  |   -1.25 2607 |   +0.60  948 |   +2.37 1268 |  NJIT
1948  Kearra Jones              =  -0.65      172  |   -0.50 2021 |   -0.15 1735 |   -2.65 1683 |  Howard
1949  Keke Butler               =  -0.65      184  |   -0.80 2295 |   +0.15 1403 |   -7.29 2033 |  Fla. Atlantic
1950  Maia Rhay                 =  -0.65      103  |   -0.24 1756 |   -0.42 2023 |  -11.61 2327 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kyara Champagne           =  -0.66      141  |   +0.09 1434 |   -0.74 2329 |  -23.77 2861 |  Chicago St.
1952  Nia Coleman               =  -0.66      253  |   +0.30 1250 |   -0.96 2501 |  -11.88 2348 |  West Florida
1953  Alli Carlson              =  -0.66      208  |   -1.82 2919 |   +1.16  540 |   -3.89 1772 |  Western Mich.
1954  Terryauna Griffin         =  -0.66       86  |   -0.50 2022 |   -0.16 1749 |   -4.50 1816 |  UAB
1955  Rachel Kaus               =  -0.66      264  |   -0.17 1678 |   -0.49 2088 |   -5.57 1902 |  Cornell
1956  Meghan Gentile            =  -0.66      232  |   +0.44 1138 |   -1.10 2613 |   +1.43 1357 |  West Ga.
1957  Elizaveta Filchagina      =  -0.66       91  |   +0.27 1277 |   -0.93 2474 |  -10.99 2284 |  Washington St.
1958  Sophie Sene               =  -0.66      120  |   -1.09 2499 |   +0.43 1125 |   +6.42  952 |  Colorado St.
1959  Shaine Parker             =  -0.67      151  |   -1.50 2767 |   +0.83  757 |  -22.80 2833 |  Southeastern La.
1960  Justus Fitzgerald         =  -0.67      111  |   -0.79 2280 |   +0.12 1438 |   -7.82 2067 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Anaya Karriem             =  -0.67      138  |   -0.63 2129 |   -0.04 1620 |  -14.26 2466 |  N.C. A&T
1962  Grace Koepke              =  -0.67      149  |   -0.99 2437 |   +0.32 1224 |  -11.57 2325 |  American
1963  Savanna Jones             =  -0.67      150  |   -0.33 1843 |   -0.34 1952 |   -0.34 1499 |  Seton Hall
1964  Arionna Patterson         =  -0.67      141  |   -0.30 1821 |   -0.37 1981 |   -3.59 1750 |  Louisiana
1965  Mackenzie Blackford       =  -0.68      260  |   -0.47 1979 |   -0.21 1802 |   -1.53 1599 |  Robert Morris
1966  Isa Grant                 =  -0.68      113  |   +0.63  995 |   -1.31 2738 |   -8.51 2123 |  Navy
1967  Rose Azmoudeh             =  -0.68      255  |   +0.01 1514 |   -0.69 2280 |   -6.59 1972 |  Boston U.
1968  Ariana Williams           =  -0.68       88  |   -0.23 1744 |   -0.45 2048 |   -8.99 2160 |  IU Indy
1969  Rachael Chilicki          =  -0.68      157  |   +0.20 1321 |   -0.88 2436 |  -17.41 2621 |  Mount St. Mary's
1970  Grace O'Gara              =  -0.68      308  |   +0.43 1148 |   -1.11 2620 |   +2.16 1287 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Chloe Parker              =  -0.68      127  |   -0.28 1791 |   -0.40 2015 |   -1.03 1560 |  Air Force
1972  Kayden Clark              =  -0.68      187  |   +0.23 1302 |   -0.92 2463 |  -12.40 2378 |  Le Moyne
1973  N'na Konate               =  -0.69      130  |   -0.54 2051 |   -0.15 1737 |   -2.23 1649 |  George Washington
1974  Channing Williams         =  -0.69      187  |   -0.92 2380 |   +0.24 1297 |  -17.18 2615 |  Delaware St.
1975  Cristina Sánchez Cerqueir =  -0.69      209  |   -1.34 2662 |   +0.65  905 |  -11.45 2317 |  San Jose St.
1976  Kailah Correa             =  -0.69      123  |   -0.79 2284 |   +0.10 1468 |   -0.25 1493 |  Monmouth
1977  Avery Cooper              =  -0.69       83  |   +0.32 1232 |   -1.00 2540 |   -5.33 1880 |  Creighton
1978  Jasmine Jordan            =  -0.69       89  |   -0.11 1614 |   -0.58 2179 |  -12.08 2361 |  Arkansas St.
1979  Zaviyana Madison          =  -0.69      174  |   -0.91 2369 |   +0.21 1325 |   -8.80 2140 |  UIW
1980  Kinley Paterson           =  -0.70      127  |   -0.17 1672 |   -0.53 2133 |   -2.39 1666 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Ella Kreuzer              =  -0.70      210  |   +0.05 1479 |   -0.75 2338 |   -3.78 1766 |  Bucknell
1982  Skyla Tuthill             =  -0.70      273  |   -0.14 1647 |   -0.56 2161 |   -6.83 1993 |  Fla. Atlantic
1983  Kali Barrett              =  -0.70       94  |   -1.20 2569 |   +0.50 1052 |   -1.04 1563 |  Cincinnati
1984  Nicole Melious            =  -0.70      382  |   +0.97  766 |   -1.67 2906 |   +2.02 1300 |  Siena
1985  Cheyanne Kemp             =  -0.71      139  |   -0.37 1879 |   -0.34 1947 |   -5.15 1860 |  Central Ark.
1986  Olivia Tredrea            =  -0.71      132  |   -0.30 1814 |   -0.41 2018 |   -6.82 1992 |  North Ala.
1987  Carly Sweazie             =  -0.71      112  |   -0.56 2074 |   -0.15 1741 |   -2.01 1634 |  NJIT
1988  Alisha Murray             =  -0.71      156  |   -1.14 2532 |   +0.43 1124 |  -13.41 2435 |  Alabama A&M
1989  Karma Wynn                =  -0.71      159  |   -0.36 1867 |   -0.36 1962 |  -17.89 2646 |  Northwestern St.
1990  Miriam Diala              =  -0.71       88  |   +0.58 1034 |   -1.29 2726 |   -9.58 2198 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Nia Chima                 =  -0.71      218  |   -0.83 2319 |   +0.12 1440 |   +1.96 1305 |  UMass Lowell
1992  Maiesha Washington        =  -0.71      195  |   -1.11 2511 |   +0.39 1158 |   -0.58 1519 |  Missouri St.
1993  Isabella Ragone           =  -0.71       91  |   -0.07 1581 |   -0.64 2237 |  +13.69  569 |  Notre Dame
1994  Micaela Carter            =  -0.71      330  |   +0.47 1118 |   -1.18 2662 |   -9.68 2206 |  Kansas City
1995  Jade Crook                =  -0.72      169  |   -0.37 1884 |   -0.35 1953 |   +8.02  848 |  Colorado
1996  Samari Bankhead           =  -0.72      227  |   +1.38  532 |   -2.10 3016 |   -5.86 1927 |  Seton Hall
1997  Diamond Hunter            =  -0.72      114  |   -1.27 2624 |   +0.55  997 |  -31.60 3036 |  Southern U.
1998  Kamryn Kitchen            =  -0.72      219  |   +0.65  983 |   -1.37 2766 |   -2.76 1690 |  Coastal Carolina
1999  Zoey Rixter               =  -0.72      165  |   -1.25 2605 |   +0.53 1021 |  -10.31 2245 |  Hampton
2000  Izzy Pugh                 =  -0.73      228  |   +0.13 1391 |   -0.86 2415 |   -7.41 2041 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Breah Franks              =  -0.73       97  |   -1.00 2440 |   +0.27 1268 |  -11.99 2354 |  Queens (NC)
2002  Sophia Dignadice          =  -0.73       91  |   +0.41 1158 |   -1.14 2641 |  -12.29 2373 |  CSUN
2003  A'Maya Holton             =  -0.73      199  |   -0.50 2018 |   -0.23 1826 |   -9.76 2213 |  UIW
2004  Alexis Riggs              =  -0.73      136  |   -0.59 2113 |   -0.13 1724 |   -2.58 1676 |  VCU
2005  Christa Ramos             =  -0.73       89  |   -0.35 1858 |   -0.39 1998 |  -14.41 2480 |  Central Conn. St.
2006  Sira Diarra               =  -0.73       92  |   -0.95 2405 |   +0.21 1324 |   -2.82 1696 |  Robert Morris
2007  Alena Cofield             =  -0.74      129  |   -0.31 1828 |   -0.42 2026 |   -4.37 1809 |  Rider
2008  Cloe Vecina               =  -0.74      284  |   +0.18 1346 |   -0.91 2461 |   -0.06 1473 |  Yale
2009  Arly Zapata               =  -0.74      130  |   -0.47 1983 |   -0.27 1871 |  -18.75 2682 |  Coppin St.
2010  MELONEY.THAMES            =  -0.74      191  |   +0.04 1485 |   -0.78 2362 |   +6.08  979 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alanna Neale              =  -0.74      291  |   +0.00 1522 |   -0.74 2334 |   -2.38 1663 |  Seattle U
2012  Sophia Pearl              =  -0.75      290  |   +0.67  973 |   -1.42 2793 |   +6.52  944 |  Furman
2013  Brooklyn Fely             =  -0.75      246  |   -0.28 1797 |   -0.47 2064 |   -3.91 1775 |  Southern Utah
2014  Aubrey Cook               =  -0.75       92  |   -1.07 2483 |   +0.32 1230 |  -14.43 2483 |  Utah Tech
2015  Molly O'Riordan           =  -0.75      251  |   -0.90 2365 |   +0.15 1401 |   -2.64 1682 |  Dayton
2016  Kadidia Toure             =  -0.76       93  |   +0.46 1126 |   -1.21 2680 |   +2.13 1293 |  Wisconsin
2017  Leah Crosby               =  -0.76      326  |   -0.76 2250 |   -0.00 1577 |  -11.42 2312 |  FDU
2018  Malvina Haziri            =  -0.76      123  |   -0.38 1895 |   -0.38 1986 |   -9.89 2223 |  Washington St.
2019  Mame Kane                 =  -0.76      135  |   -0.86 2333 |   +0.10 1461 |  -30.35 3022 |  Texas Southern
2020  Danielle Bennett          =  -0.76      127  |   -0.49 2008 |   -0.27 1872 |   -4.22 1800 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Maeve McErlane            =  -0.76       91  |   -0.38 1899 |   -0.38 1987 |   +4.45 1099 |  Colorado
2022  Camille Wiley             =  -0.76      118  |   -1.10 2507 |   +0.34 1208 |  -24.20 2880 |  LIU
2023  Allie Roden               =  -0.77       88  |   -0.12 1628 |   -0.65 2242 |   +3.52 1179 |  Colorado St.
2024  LaReesha Cawthorn         =  -0.77      198  |   +0.31 1240 |   -1.08 2596 |   -8.90 2150 |  Tennessee Tech
2025  Nora Ezike                =  -0.77      278  |   +0.19 1331 |   -0.96 2508 |   -6.64 1975 |  Stanford
2026  Cam Ward                  =  -0.77      170  |   +0.57 1047 |   -1.34 2751 |  -10.04 2230 |  Jacksonville St.
2027  Ny'Keria Flowers          =  -0.78      103  |   +0.18 1344 |   -0.95 2498 |  -14.88 2511 |  Alabama St.
2028  Mariah Sain               =  -0.78      259  |   -0.39 1906 |   -0.39 2002 |   -3.48 1743 |  Charlotte
2029  Mia Gestosani             =  -0.78      310  |   -1.32 2652 |   +0.54 1005 |   +2.71 1239 |  NJIT
2030  SAMIAH.PUCKETT            =  -0.78       99  |   -0.48 1996 |   -0.31 1910 |  -10.68 2267 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Taylor Derkack            =  -0.79      128  |   +0.16 1366 |   -0.94 2486 |   -6.51 1967 |  Massachusetts
2032  Aysia Hinton              =  -0.79      219  |   -0.67 2186 |   -0.12 1700 |  -24.26 2882 |  N.C. Central
2033  Maria Anais Rodriguez     =  -0.79      197  |   -0.68 2189 |   -0.11 1694 |   -0.39 1503 |  Xavier
2034  Aniya Hubbard             =  -0.79      253  |   -0.32 1832 |   -0.47 2065 |   -9.25 2180 |  Troy
2035  Kali Fortson              =  -0.79       89  |   -2.11 3006 |   +1.32  450 |   -7.16 2020 |  Bradley
2036  Eva DeChent               =  -0.79      283  |   -0.54 2057 |   -0.25 1848 |   -0.49 1510 |  San Diego St.
2037  Zamyra Goode              =  -0.80       96  |   -0.32 1836 |   -0.48 2073 |   -8.09 2090 |  North Ala.
2038  Jaida Redwine             =  -0.80      240  |   -1.26 2614 |   +0.46 1089 |   -9.55 2197 |  South Alabama
2039  Rylie Whitehair           =  -0.80      133  |   +0.30 1248 |   -1.10 2614 |  -14.46 2489 |  UTRGV
2040  Kaylea Lacey              =  -0.80      238  |   -0.23 1745 |   -0.57 2172 |   -5.34 1881 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  MORGAN.COCHRAN            =  -0.80      124  |   -1.89 2942 |   +1.09  575 |   -6.85 1996 |  South Carolina St.
2042  Lucia Moreno              =  -0.81       96  |   -0.90 2364 |   +0.10 1472 |  -15.90 2554 |  UC Riverside
2043  Tracey Bershers           =  -0.81      158  |   -0.12 1632 |   -0.69 2274 |  -10.02 2228 |  Kennesaw St.
2044  Gabriella Morales         =  -0.81      114  |   -0.53 2041 |   -0.28 1882 |  -10.81 2275 |  Jacksonville St.
2045  CJ Wilson                 =  -0.81      305  |   -0.84 2323 |   +0.03 1540 |   -8.99 2159 |  South Alabama
2046  Jana Falsdottir           =  -0.81      218  |   -0.05 1570 |   -0.76 2345 |   -6.42 1963 |  Cal St. Fullerton
2047  Rita Gomes                =  -0.82      106  |   -0.09 1595 |   -0.73 2313 |  -10.85 2278 |  Milwaukee
2048  Amiyah Donaldson          =  -0.82      114  |   -1.47 2751 |   +0.65  908 |   -8.88 2148 |  Hampton
2049  Reagan Jackson            =  -0.82      166  |   -0.68 2192 |   -0.14 1730 |   -1.02 1558 |  Cincinnati
2050  Marley Long               =  -0.82      134  |   -0.31 1824 |   -0.52 2115 |   -3.02 1708 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Otaifo Esenabhalu         =  -0.83      184  |   -0.83 2317 |   +0.00 1567 |   +1.60 1341 |  North Texas
2052  Viktoria Ranisavljevic    =  -0.83      189  |   -0.80 2293 |   -0.03 1601 |   -5.52 1899 |  UAB
2053  Colleen Besachio          =  -0.83      131  |   -0.39 1909 |   -0.44 2035 |   -4.57 1823 |  Rider
2054  Catherine Gilwee          =  -0.83      287  |   +1.32  571 |   -2.15 3026 |   -2.39 1665 |  Vermont
2055  Avery Gordon              =  -0.84      163  |   -0.41 1931 |   -0.42 2031 |   +1.48 1351 |  Purdue
2056  Osadebamwen Igbinedion Om =  -0.84      197  |   -0.94 2395 |   +0.09 1473 |  -11.24 2305 |  Valparaiso
2057  Sa'Mahn Johnson           =  -0.84      207  |   +0.65  982 |   -1.50 2827 |   -5.44 1890 |  NIU
2058  Zeynep Ozel               =  -0.85      258  |   -0.67 2185 |   -0.18 1765 |   -0.95 1549 |  Dartmouth
2059  Laura Molnárová           =  -0.85      119  |   +0.11 1415 |   -0.95 2496 |  -18.95 2697 |  LIU
2060  Ava Marr                  =  -0.85      188  |   -0.19 1693 |   -0.66 2253 |   +5.45 1024 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Hannah Moss               =  -0.85      147  |   +0.02 1503 |   -0.87 2428 |   +3.28 1199 |  Western Caro.
2062  Kayanna Cox               =  -0.85      198  |   -0.24 1760 |   -0.61 2209 |   -8.26 2100 |  UIW
2063  Kira-May Filemu           =  -0.85      217  |   -0.53 2048 |   -0.32 1923 |   -6.70 1979 |  CSUN
2064  Jayla Williams            =  -0.85      122  |   -1.13 2523 |   +0.28 1262 |   -6.03 1938 |  Creighton
2065  Nyaluak Dak               =  -0.86      128  |   -0.45 1963 |   -0.40 2017 |   -9.74 2212 |  Omaha
2066  Aiyanna Culver            =  -0.86      114  |   +0.01 1512 |   -0.87 2426 |   -8.36 2111 |  ULM
2067  Jadyn Fife                =  -0.86      172  |   -0.55 2063 |   -0.31 1918 |   -6.15 1947 |  East Texas A&M
2068  Jailah Pelly              =  -0.86      246  |   +0.16 1362 |   -1.02 2550 |  -17.41 2623 |  Ark.-Pine Bluff
2069  Ari Turla                 =  -0.86       98  |   +0.05 1477 |   -0.91 2458 |  -10.61 2266 |  FGCU
2070  Taylor Smith              =  -0.86      303  |   -0.06 1571 |   -0.81 2384 |   -0.70 1530 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jada Cook                 =  -0.87      170  |   +0.14 1383 |   -1.01 2541 |   -2.89 1698 |  Stony Brook
2072  Stephie Salumu            =  -0.87      195  |   -1.13 2520 |   +0.26 1279 |  -20.36 2755 |  Northwestern St.
2073  Leyocha Marigney          =  -0.87      126  |   -1.34 2667 |   +0.48 1073 |   -8.28 2104 |  Marshall
2074  Parris Parham             =  -0.87      272  |   -0.89 2354 |   +0.02 1547 |   +1.83 1322 |  West Ga.
2075  Allison Schwertner        =  -0.87      217  |   -0.32 1837 |   -0.55 2149 |   -6.78 1990 |  Boston U.
2076  Genevive Wedemeyer        =  -0.87      212  |   -0.39 1912 |   -0.48 2079 |   +1.13 1376 |  Bryant
2077  Anaya Harris              =  -0.87      141  |   -0.01 1537 |   -0.86 2420 |   -7.04 2012 |  Marshall
2078  Jasmine Mckay             =  -0.88      248  |   -0.99 2436 |   +0.11 1453 |   -9.97 2226 |  New Haven
2079  Bailey Barnhard           =  -0.88      284  |   -0.52 2032 |   -0.37 1978 |   -0.98 1553 |  San Diego St.
2080  Lexi Blue                 =  -0.89      230  |   -0.01 1535 |   -0.88 2434 |   +0.35 1448 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Enjulina Gonzalez         =  -0.89      299  |   +0.82  858 |   -1.71 2920 |  -15.10 2521 |  Penn St.
2082  Christina Liggio          =  -0.89      153  |   -1.01 2447 |   +0.12 1433 |   -6.40 1961 |  Navy
2083  Amina Gray                =  -0.89      344  |   -0.93 2382 |   +0.03 1534 |   -7.00 2010 |  Arkansas St.
2084  Maeva Fotsa               =  -0.89       99  |   -0.07 1575 |   -0.83 2392 |   -7.28 2030 |  Robert Morris
2085  Skylar Durley             =  -0.89      194  |   -0.37 1882 |   -0.52 2124 |  -14.46 2488 |  Penn St.
2086  Cameron McNamara          =  -0.90      251  |   -0.40 1923 |   -0.50 2097 |   +2.30 1275 |  Bryant
2087  Achol Agok                =  -0.90      268  |   -1.19 2565 |   +0.29 1250 |   +0.96 1391 |  UMass Lowell
2088  Nadia Bernard             =  -0.90      155  |   -0.77 2268 |   -0.13 1713 |   -7.75 2061 |  CSUN
2089  Olivia Flynn              =  -0.90      199  |   +0.16 1367 |   -1.06 2577 |   -3.99 1779 |  IU Indy
2090  Nika Lokica               =  -0.90      299  |   +0.72  930 |   -1.62 2888 |   -2.80 1694 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Teyahna Bond              =  -0.91      155  |   +0.05 1476 |   -0.95 2497 |  -12.44 2384 |  Hawaii
2092  Ayianna Johnson           =  -0.91      148  |   -0.21 1716 |   -0.70 2289 |   +5.83  993 |  Arkansas
2093  Jenna Cook                =  -0.91       82  |   -0.52 2037 |   -0.38 1997 |  -14.22 2464 |  Central Ark.
2094  Inieye Oruh               =  -0.91      141  |   -1.33 2657 |   +0.42 1130 |   -6.09 1944 |  Seton Hall
2095  Takeira Ramey             =  -0.91      143  |   -1.24 2597 |   +0.32 1226 |   -5.81 1921 |  Loyola Maryland
2096  Rory Conboy               =  -0.92      112  |   -0.66 2158 |   -0.26 1862 |  -12.94 2409 |  SIUE
2097  Dylan Tse                 =  -0.92       82  |   -1.52 2774 |   +0.60  962 |  -15.03 2520 |  UC Riverside
2098  Zy Thompson               =  -0.92      128  |   -0.05 1569 |   -0.87 2429 |   -5.83 1923 |  McNeese
2099  Ali'a Matavao             =  -0.92      116  |   -1.43 2721 |   +0.50 1045 |   -3.33 1725 |  LMU (CA)
2100  Danielle Cameron          =  -0.93      249  |   -0.29 1805 |   -0.64 2235 |   -1.04 1562 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Brianna Hill              =  -0.93      125  |   -1.29 2633 |   +0.36 1184 |  -24.61 2895 |  Chicago St.
2102  Teriyah McFadden          =  -0.93      287  |   -1.87 2937 |   +0.94  668 |  -12.06 2359 |  LIU
2103  Alex Covill               =  -0.93      206  |   -0.48 1992 |   -0.45 2053 |   -9.15 2174 |  Washington St.
2104  Keshia Vitalicio          =  -0.93      113  |   -0.41 1924 |   -0.52 2122 |   -7.21 2026 |  Lehigh
2105  Breasia Coit              =  -0.93       86  |   -0.06 1572 |   -0.87 2432 |  -18.13 2657 |  Florida A&M
2106  Hayden Kaut               =  -0.93      101  |   +0.26 1282 |   -1.19 2669 |   -9.09 2170 |  Montana
2107  Elauni Bennett            =  -0.94      253  |   +0.10 1418 |   -1.04 2565 |  -10.55 2261 |  Kansas City
2108  Sierra Carson             =  -0.94      170  |   -1.28 2630 |   +0.34 1204 |   -1.37 1590 |  Dartmouth
2109  Maxine Sutisna            =  -0.94       91  |   +0.10 1417 |   -1.05 2568 |   -8.38 2114 |  Cal St. Fullerton
2110  Emilie Beggs              =  -0.94       99  |   +0.45 1129 |   -1.39 2781 |   +0.41 1440 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Tali Fa'i                 =  -0.94      127  |   -1.06 2477 |   +0.12 1437 |   -0.58 1517 |  Sacramento St.
2112  Cece McNair               =  -0.94      167  |   -0.20 1700 |   -0.75 2337 |   -8.62 2127 |  Milwaukee
2113  Kennedy Herrig            =  -0.94      102  |   -0.20 1712 |   -0.74 2327 |  -12.57 2392 |  Western Ill.
2114  Mirembe Twehamye Montanan =  -0.94      227  |   +0.40 1168 |   -1.34 2754 |  -17.23 2617 |  Utah St.
2115  Aina Grane Torres         =  -0.95      184  |   -1.22 2579 |   +0.27 1266 |   -8.42 2119 |  Boston U.
2116  Ema Karim                 =  -0.95      205  |   -0.26 1772 |   -0.69 2282 |   -4.12 1791 |  Hofstra
2117  Tiarna Chambers-Desmond   =  -0.95      142  |   -1.03 2456 |   +0.08 1483 |   -6.30 1954 |  UNC Greensboro
2118  Ashlynn Chlarson          =  -0.95      146  |   -0.70 2208 |   -0.25 1849 |   -0.78 1538 |  Grand Canyon
2119  Ellery Minch              =  -0.95       89  |   -0.21 1719 |   -0.73 2319 |   -8.54 2124 |  Western Ky.
2120  Emma Bryant               =  -0.95      118  |   -2.05 2991 |   +1.10  571 |   -4.59 1826 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Ada Anamekwe              =  -0.95      229  |   -0.97 2421 |   +0.02 1549 |   -0.52 1512 |  Mercer
2122  Azalia Hoover             =  -0.95       89  |   -0.59 2104 |   -0.37 1974 |  -21.61 2796 |  Grambling
2123  Lucy Aherne               =  -0.96      133  |   -0.62 2128 |   -0.33 1938 |  -14.39 2478 |  Saint Mary's (CA)
2124  Jasmine Matthews          =  -0.96      187  |   +0.06 1463 |   -1.02 2548 |   -4.43 1812 |  Nicholls
2125  Helena Keane              =  -0.96      140  |   -0.90 2360 |   -0.06 1639 |   -1.59 1602 |  Yale
2126  Unique Horton             =  -0.96      184  |   -0.71 2215 |   -0.25 1850 |   -3.37 1729 |  Ga. Southern
2127  Gwendlyn McGrew           =  -0.96      227  |   -0.27 1788 |   -0.69 2273 |   -8.89 2149 |  UIW
2128  Lucia Navarro             =  -0.96      111  |   -0.91 2372 |   -0.05 1625 |  -15.66 2549 |  Tarleton St.
2129  Nal'La Bennett            =  -0.97      225  |   -1.77 2897 |   +0.81  779 |   -8.03 2085 |  Longwood
2130  Zyriah Price              =  -0.97      137  |   -0.43 1946 |   -0.54 2141 |   -8.82 2143 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Tyja Beans                =  -0.97      115  |   -0.16 1665 |   -0.81 2386 |  -10.54 2260 |  Col. of Charleston
2132  Justine Henry             =  -0.97      314  |   +0.31 1236 |   -1.29 2722 |   -6.96 2002 |  Marist
2133  Camille Nesmith           =  -0.97      127  |   -0.95 2403 |   -0.03 1600 |   +2.21 1283 |  SMU
2134  Lauren Wright             =  -0.98      184  |   -0.79 2286 |   -0.19 1774 |   -9.66 2204 |  American
2135  Bailey Tabeling           =  -0.98      187  |   -0.39 1908 |   -0.59 2188 |   -6.76 1989 |  Ohio
2136  Ari Mercado               =  -0.98       96  |   -1.31 2645 |   +0.33 1222 |   -5.20 1864 |  William & Mary
2137  Jessica Wangolo           =  -0.99      119  |   -0.37 1883 |   -0.62 2215 |  -15.20 2527 |  Le Moyne
2138  Stephany Goncalves        =  -1.00      161  |   -0.93 2383 |   -0.07 1648 |  -12.88 2406 |  Tarleton St.
2139  Ally Pape                 =  -1.00      156  |   -1.15 2538 |   +0.15 1397 |   -8.46 2121 |  Cornell
2140  Mia Davis                 =  -1.00      243  |   -0.22 1734 |   -0.77 2357 |   -6.73 1985 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Akilah Shelton            =  -1.00      182  |   -1.44 2730 |   +0.44 1113 |   -5.05 1854 |  Bethune-Cookman
2142  Ava Gugliuzza             =  -1.00      305  |   -0.14 1649 |   -0.86 2417 |   -8.09 2091 |  SIUE
2143  Naomi Benson              =  -1.00       90  |   -0.87 2336 |   -0.13 1718 |   -1.60 1603 |  Cincinnati
2144  Bria Watkins              =  -1.00      248  |   -0.58 2092 |   -0.42 2030 |   -0.65 1521 |  Drexel
2145  Jayda Holiman             =  -1.00       88  |   -0.41 1925 |   -0.60 2193 |  -14.79 2505 |  East Carolina
2146  Audrey Bhesania           =  -1.01      154  |   -0.49 2012 |   -0.52 2116 |  -13.04 2417 |  Saint Mary's (CA)
2147  Ruth Banjoko              =  -1.01      171  |   +0.11 1403 |   -1.12 2629 |  -20.40 2757 |  Ark.-Pine Bluff
2148  Shaena Brew               =  -1.01      296  |   +0.29 1261 |   -1.30 2735 |  -12.49 2385 |  Akron
2149  Sidni Middleton           =  -1.02      229  |   -0.76 2252 |   -0.26 1854 |  -10.77 2272 |  UT Martin
2150  Tea Cleante               =  -1.02      177  |   -1.45 2735 |   +0.43 1121 |   +8.20  836 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Maya Layton               =  -1.02      183  |   -1.54 2789 |   +0.52 1022 |  -24.22 2881 |  Northern Ky.
2152  Clarke Jackson            =  -1.02      269  |   -0.44 1959 |   -0.58 2173 |   -6.02 1937 |  Cornell
2153  Mikayla Parks             =  -1.02      247  |   +0.29 1256 |   -1.31 2740 |   +7.47  884 |  Kansas St.
2154  Lilly Thomas              =  -1.02      211  |   +0.78  884 |   -1.80 2947 |  -10.37 2248 |  Quinnipiac
2155  Mimi Moon                 =  -1.02       91  |   -0.54 2061 |   -0.48 2078 |  -10.49 2253 |  Cal St. Fullerton
2156  Madison Hall              =  -1.02       90  |   +0.09 1430 |   -1.11 2625 |   -9.30 2184 |  Vermont
2157  Mya Jones                 =  -1.03      171  |   +0.29 1262 |   -1.31 2739 |   -0.71 1532 |  West Ga.
2158  Jade Clack                =  -1.03      220  |   -0.50 2019 |   -0.53 2125 |   +9.61  760 |  Tulsa
2159  Milly Sharp               =  -1.03      120  |   -0.12 1630 |   -0.91 2459 |   -2.01 1632 |  Boise St.
2160  April Edwards             =  -1.03      206  |   -0.35 1857 |   -0.68 2270 |   -4.72 1834 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Tayla Barros              =  -1.03      182  |   -1.04 2466 |   +0.01 1563 |  -10.25 2243 |  Troy
2162  Zia-Daye Anderson         =  -1.03      253  |   +0.51 1092 |   -1.54 2852 |   -1.57 1601 |  Boise St.
2163  Zanai Barnett-Gay         =  -1.04      333  |   -0.16 1663 |   -0.88 2438 |   -5.96 1934 |  Navy
2164  Taler Thornton            =  -1.04      174  |   -0.30 1813 |   -0.74 2328 |  -12.77 2400 |  Jackson St.
2165  Madison Ayers             =  -1.04      249  |   -0.07 1583 |   -0.97 2512 |  -16.47 2586 |  Southeast Mo. St.
2166  Sara Barhoum              =  -1.04      206  |   -0.35 1856 |   -0.69 2286 |  -15.32 2535 |  Portland St.
2167  Victoria Rivera           =  -1.04      209  |   -1.13 2524 |   +0.09 1477 |  -11.26 2307 |  Pacific
2168  Jasmine Fearne            =  -1.04      136  |   +0.65  981 |   -1.70 2918 |  -11.47 2322 |  Wright St.
2169  Sravya Janapati           =  -1.04      154  |   -0.38 1887 |   -0.67 2256 |   -7.35 2038 |  Brown
2170  Jada Mills                =  -1.05      137  |   -0.94 2401 |   -0.10 1680 |  -19.29 2708 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Khloe Miller              =  -1.05      142  |   -0.66 2159 |   -0.39 2005 |   -2.32 1656 |  Temple
2172  Alyssa Bartlett           =  -1.05      162  |   -1.13 2526 |   +0.08 1487 |   -3.30 1723 |  South Dakota
2173  Dekyra Mitchell           =  -1.05       98  |   -0.22 1733 |   -0.83 2396 |  -24.87 2906 |  Alcorn
2174  Va'Nyah Otey              =  -1.06      181  |   -0.48 1991 |   -0.59 2182 |  -12.31 2374 |  Central Conn. St.
2175  Madison Williams          =  -1.06      147  |   +0.01 1517 |   -1.07 2590 |  -10.53 2258 |  UIW
2176  Jayda Queeley             =  -1.06       98  |   -0.64 2150 |   -0.42 2025 |   -1.17 1576 |  San Francisco
2177  Ciniya Moore              =  -1.07      217  |   +0.07 1453 |   -1.14 2639 |   -1.11 1567 |  Yale
2178  Rissi Smith               =  -1.07       97  |   -0.12 1626 |   -0.95 2493 |  -19.50 2721 |  Stonehill
2179  Fabiana Poindujour        =  -1.07      267  |   -0.51 2029 |   -0.56 2156 |   -8.33 2107 |  LIU
2180  Audrey Shields            =  -1.07      143  |   -0.60 2116 |   -0.47 2067 |   -8.21 2097 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jizelle James             =  -1.07      122  |   -1.70 2864 |   +0.62  933 |  -11.46 2318 |  Norfolk St.
2182  KP Parr                   =  -1.07       99  |   -0.46 1970 |   -0.61 2212 |  -31.36 3031 |  Northwestern St.
2183  Maraja Pass               =  -1.07      151  |   -0.54 2055 |   -0.53 2134 |  -15.79 2553 |  N.C. A&T
2184  Tatum Brown               =  -1.08      192  |   +0.09 1433 |   -1.16 2652 |   -7.51 2046 |  Jacksonville
2185  Mackenzie Mori            =  -1.08       87  |   -0.83 2315 |   -0.26 1852 |  -16.98 2610 |  Maine
2186  Bailey Hape               =  -1.08      110  |   -1.19 2564 |   +0.11 1458 |  -18.07 2654 |  Samford
2187  Mari Milton               =  -1.08      319  |   -1.06 2476 |   -0.02 1596 |   -6.63 1974 |  Wichita St.
2188  Jenna Twedt               =  -1.08      189  |   +0.32 1231 |   -1.40 2787 |  -20.05 2745 |  UNI
2189  Kendall Scott             =  -1.09      136  |   -0.51 2031 |   -0.57 2171 |  -15.70 2550 |  Delaware
2190  Aina Perez Mesquida       =  -1.09      174  |   -0.93 2394 |   -0.15 1743 |   -3.63 1754 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Skyler Walker             =  -1.09      131  |   -1.48 2754 |   +0.39 1164 |  -16.84 2604 |  Stonehill
2192  Anna McCarn               =  -1.10      129  |   -1.24 2600 |   +0.14 1408 |  -16.32 2577 |  Lindenwood
2193  Kamryn Corporan           =  -1.10      205  |   -0.21 1715 |   -0.89 2443 |   -9.20 2178 |  Jacksonville St.
2194  Amelia Hobson             =  -1.10      211  |   +0.47 1113 |   -1.57 2865 |   -7.18 2021 |  FGCU
2195  Zahra King                =  -1.10      268  |   -0.65 2156 |   -0.45 2047 |   +0.93 1393 |  SMU
2196  Reese Downey              =  -1.10      362  |   -1.52 2778 |   +0.42 1140 |  -11.34 2309 |  FDU
2197  Savannah Robinson-Holmes  =  -1.11      184  |   -1.35 2675 |   +0.25 1290 |   -6.05 1941 |  UNC Greensboro
2198  Mya Hamilton              =  -1.11      167  |   -0.65 2152 |   -0.47 2062 |   -7.85 2068 |  Winthrop
2199  Dani Guedet               =  -1.12      227  |   -0.32 1835 |   -0.79 2373 |  -11.10 2291 |  Valparaiso
2200  Yves Cox                  =  -1.12      123  |   -0.49 2007 |   -0.63 2222 |  -15.93 2555 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Maddison Krug             =  -1.12      116  |   -1.49 2760 |   +0.37 1179 |  -10.54 2259 |  Lafayette
2202  Ryann Jennings            =  -1.13      307  |   +0.11 1404 |   -1.24 2694 |   -7.29 2032 |  Lehigh
2203  Kam'Ren Rhodes            =  -1.13      104  |   -0.01 1532 |   -1.12 2627 |  -18.02 2651 |  Akron
2204  Olivia Owens              =  -1.13      199  |   -0.27 1784 |   -0.86 2418 |   -2.25 1652 |  San Diego
2205  Anica Skrivan             =  -1.13       91  |   -0.60 2118 |   -0.53 2126 |  -29.13 3000 |  Charleston So.
2206  Deborah Ogayemi           =  -1.13      200  |   -1.35 2670 |   +0.22 1319 |   -7.76 2062 |  Sam Houston
2207  Delaney Arredondo         =  -1.13      134  |   -0.91 2371 |   -0.22 1815 |  -11.74 2339 |  Nevada
2208  Destiny Robinson          =  -1.14      146  |   -0.36 1874 |   -0.78 2359 |   -6.85 1995 |  Toledo
2209  Anya George               =  -1.14      231  |   -1.46 2749 |   +0.33 1220 |  -19.47 2719 |  Coppin St.
2210  Juliana Aragon            =  -1.14      232  |   +1.17  644 |   -2.31 3055 |   -6.37 1959 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Angela Le Faou            =  -1.14      173  |   -0.46 1969 |   -0.68 2264 |  -11.98 2353 |  Loyola Chicago
2212  Trinity Vance             =  -1.14      271  |   +0.32 1226 |   -1.46 2816 |   -6.33 1956 |  Old Dominion
2213  Ify Nwaobi                =  -1.14      201  |   -1.00 2442 |   -0.14 1728 |   -7.25 2027 |  Liberty
2214  Kennedy Younkin           =  -1.14      158  |   -1.83 2925 |   +0.69  864 |  -22.47 2825 |  Northern Ky.
2215  Kailee Beaudion-Foliaki   =  -1.14      184  |   +0.22 1309 |   -1.36 2765 |   -2.77 1692 |  Northeastern
2216  Molly Mescall             =  -1.14      127  |   -1.61 2828 |   +0.46 1092 |   -8.83 2145 |  Canisius
2217  Kelyn Johnson             =  -1.14      115  |   -0.22 1726 |   -0.92 2469 |  -18.78 2685 |  Evansville
2218  Wesleigh Fergsuon         =  -1.14      141  |   +0.04 1488 |   -1.18 2665 |  -18.13 2656 |  Mount St. Mary's
2219  Maddie Fitzpatrick        =  -1.14      361  |   -0.74 2243 |   -0.40 2010 |   -7.81 2066 |  Maine
2220  Aikaterini Sotiria Yfanto =  -1.15       98  |   -0.70 2213 |   -0.44 2043 |  -26.57 2949 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Hildur Gunnsteinsdóttir   =  -1.15      210  |   -0.78 2277 |   -0.37 1976 |   -7.87 2070 |  Boston U.
2222  Kamryn Wilson             =  -1.15      251  |   -0.77 2266 |   -0.38 1991 |   -9.16 2175 |  Lamar University
2223  Carys Roy                 =  -1.15      179  |   -0.32 1838 |   -0.83 2397 |  -17.16 2614 |  Saint Peter's
2224  Tiana Thompson            =  -1.15      235  |   -0.20 1711 |   -0.95 2494 |   -9.78 2217 |  La Salle
2225  Naomi Wilson              =  -1.15       95  |   -2.07 2995 |   +0.91  685 |  -25.88 2936 |  Merrimack
2226  Jermesha Frierson         =  -1.16      284  |   -1.35 2669 |   +0.19 1356 |   -8.06 2088 |  Arkansas St.
2227  Tess Wiczek               =  -1.16      185  |   +0.37 1185 |   -1.53 2848 |  -14.72 2502 |  Lipscomb
2228  Olivia Smith              =  -1.16      282  |   -1.08 2488 |   -0.08 1654 |   -4.87 1845 |  IU Indy
2229  Mildred Dibua             =  -1.16      227  |   -0.48 1999 |   -0.68 2268 |   -6.88 1997 |  East Carolina
2230  Erin Edmonds              =  -1.16      246  |   -0.89 2350 |   -0.28 1873 |   +2.19 1285 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Keileen Thompson-Edwards  =  -1.17      105  |   -1.38 2693 |   +0.22 1321 |  -33.75 3055 |  N.C. Central
2232  MADDIE.LEACH              =  -1.17      149  |   -0.62 2127 |   -0.55 2145 |   +1.70 1329 |  James Madison
2233  Alma Rashelbach           =  -1.17      129  |   -1.80 2906 |   +0.63  922 |  -24.53 2892 |  Northern Ky.
2234  Tia Bryant                =  -1.17      100  |   -0.44 1956 |   -0.73 2312 |  -22.71 2831 |  Gardner-Webb
2235  Nikola Zdenkova           =  -1.17      111  |   -0.33 1844 |   -0.84 2403 |  -19.37 2714 |  Saint Peter's
2236  Maya Robinson             =  -1.17       97  |   -0.81 2304 |   -0.36 1964 |  -12.41 2382 |  Winthrop
2237  Lilah Turnbull            =  -1.17      208  |   -2.01 2977 |   +0.84  748 |  -22.13 2806 |  Central Mich.
2238  Taylor Ross               =  -1.18      157  |   +0.59 1023 |   -1.77 2939 |   -9.38 2188 |  UTSA
2239  Ashley Garner             =  -1.18      185  |   -1.38 2694 |   +0.21 1335 |   -6.59 1970 |  UAB
2240  Lucy Hood                 =  -1.18      131  |   -0.17 1680 |   -1.00 2538 |   -4.34 1806 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jameela James             =  -1.18      119  |   -0.73 2236 |   -0.45 2049 |   -4.77 1840 |  Saint Louis
2242  Alexica Murphy            =  -1.18      201  |   +0.11 1406 |   -1.29 2730 |   -9.62 2200 |  South Carolina St.
2243  Brooklyn Vaughn           =  -1.18      258  |   +0.10 1419 |   -1.28 2720 |   -9.48 2192 |  Loyola Chicago
2244  Taylor Barner             =  -1.19      168  |   -0.28 1802 |   -0.90 2450 |   -9.28 2183 |  Providence
2245  Amaya Williams            =  -1.19      113  |   -0.50 2017 |   -0.69 2278 |   -5.64 1907 |  UT Arlington
2246  Breaunna Ward             =  -1.19      131  |   -1.48 2753 |   +0.29 1252 |   -8.43 2120 |  FIU
2247  Mya Zaccagnini            =  -1.19      119  |   +0.75  899 |   -1.94 2984 |  -14.84 2507 |  Iona
2248  Amiyah Ferguson           =  -1.19      137  |   -1.34 2663 |   +0.15 1406 |   -3.45 1740 |  Bethune-Cookman
2249  Ella Corry                =  -1.19      306  |   +0.17 1347 |   -1.37 2767 |   -8.93 2154 |  Buffalo
2250  Sydne Tolbert             =  -1.19      274  |   -0.28 1796 |   -0.92 2462 |   +0.60 1422 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Mia Nicastro              =  -1.19      263  |   +0.05 1471 |   -1.25 2700 |   -8.41 2117 |  Western Ill.
2252  Faith Acker               =  -1.20      145  |   -0.34 1854 |   -0.86 2414 |  -12.21 2371 |  SFA
2253  Mariyah Brown             =  -1.20       86  |   -0.07 1582 |   -1.13 2637 |  -19.13 2700 |  Jacksonville
2254  Malia Tharpe              =  -1.21      122  |   +0.56 1052 |   -1.77 2941 |   -4.89 1847 |  FIU
2255  Siena Guttadauro          =  -1.21      156  |   +0.64  993 |   -1.85 2955 |   -4.09 1789 |  Weber St.
2256  Tabi Clark                =  -1.21      134  |   -1.73 2880 |   +0.52 1027 |   -5.45 1891 |  Utah Valley
2257  Amaya Robinson            =  -1.22      132  |   +0.95  769 |   -2.17 3032 |   -3.89 1773 |  Duquesne
2258  Kiyah Lewis               =  -1.22       84  |   -0.78 2272 |   -0.45 2044 |   -4.58 1824 |  Ga. Southern
2259  Jasmine Davis             =  -1.22      239  |   -0.59 2106 |   -0.64 2227 |  -19.73 2733 |  Ark.-Pine Bluff
2260  Faith McCallop            =  -1.23      130  |   -1.01 2443 |   -0.22 1812 |  -11.25 2306 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Lili Harrison             =  -1.23      101  |   -1.69 2861 |   +0.46 1095 |  -13.45 2439 |  Wichita St.
2262  Meegan Fahy               =  -1.23      230  |   -0.46 1968 |   -0.77 2355 |   -3.65 1757 |  Purdue Fort Wayne
2263  Cassidy Gladney           =  -1.23      159  |   -0.45 1966 |   -0.78 2360 |  -14.32 2472 |  Jackson St.
2264  Eve Blagrove              =  -1.23      188  |   -0.31 1826 |   -0.92 2465 |  -14.70 2500 |  San Jose St.
2265  Mylee Guinn               =  -1.23      132  |   -1.53 2785 |   +0.30 1242 |   +6.19  971 |  Rice
2266  Amijah Price              =  -1.23      209  |   -0.19 1690 |   -1.05 2570 |   -3.37 1730 |  Louisiana
2267  Evelyn Martyn             =  -1.23       89  |   -0.20 1708 |   -1.03 2559 |  -11.63 2330 |  Pepperdine
2268  Lexi Carnegie             =  -1.23      143  |   -0.65 2151 |   -0.59 2184 |   -2.56 1675 |  Monmouth
2269  Ryiah Wilson              =  -1.24      136  |   -1.35 2672 |   +0.11 1448 |  -10.97 2282 |  Winthrop
2270  Meioshe Mason             =  -1.24      181  |   -0.24 1751 |   -1.00 2536 |  -15.33 2536 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Ellie Taylor              =  -1.24      126  |   -0.22 1720 |   -1.03 2554 |  -16.54 2591 |  Utah Tech
2272  Lara Langermann           =  -1.24      325  |   -0.74 2241 |   -0.50 2102 |   -0.90 1543 |  UAlbany
2273  Chloe Chard Peloquin      =  -1.24      142  |   -0.76 2256 |   -0.48 2082 |  -19.87 2742 |  UT Martin
2274  Susan Fahnbulleh          =  -1.24      186  |   -0.80 2297 |   -0.44 2041 |  -24.81 2905 |  Southeastern La.
2275  Destiny Macharia          =  -1.25      109  |   -0.50 2024 |   -0.74 2331 |   +7.60  874 |  Butler
2276  Nya Burns                 =  -1.25      214  |   -1.04 2467 |   -0.21 1800 |   -5.59 1904 |  UAB
2277  Asianae Nicholson         =  -1.25      160  |   -0.61 2123 |   -0.64 2234 |  -22.91 2839 |  Alabama A&M
2278  Charlotte Abraham         =  -1.25      262  |   -0.76 2253 |   -0.49 2093 |   -8.28 2105 |  Washington St.
2279  Kiera Neal                =  -1.25      103  |   -1.52 2779 |   +0.27 1265 |   -7.81 2064 |  Bethune-Cookman
2280  Lena Walz                 =  -1.26      239  |   -1.43 2722 |   +0.17 1374 |   -7.07 2014 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Aminata Sowe              =  -1.26      269  |   -0.69 2201 |   -0.57 2170 |   -3.38 1732 |  Louisiana
2282  Emilie Sorensen           =  -1.26      257  |   -0.86 2327 |   -0.40 2012 |   -4.73 1835 |  NIU
2283  Kensley Feltner           =  -1.26      343  |   +0.00 1521 |   -1.26 2712 |  -12.78 2401 |  Morehead St.
2284  Callie Levin              =  -1.27      279  |   +0.71  938 |   -1.97 2987 |  -16.20 2571 |  UNI
2285  Taryn Bond                =  -1.27      149  |   -1.23 2591 |   -0.03 1607 |  -12.38 2377 |  Hawaii
2286  Julia Hall                =  -1.27      248  |   -0.21 1714 |   -1.06 2583 |   -5.52 1900 |  IU Indy
2287  Mikaylah Manley           =  -1.27      111  |   -0.57 2085 |   -0.70 2290 |   -8.34 2110 |  Louisiana
2288  Sofia Wilson              =  -1.27      217  |   -0.80 2299 |   -0.47 2063 |   -8.14 2094 |  Mercyhurst
2289  Angel Wilkinson           =  -1.27      225  |   -2.02 2980 |   +0.75  821 |  -13.21 2425 |  Grambling
2290  Malohni Warren            =  -1.28      160  |   -0.89 2358 |   -0.38 1994 |  -14.88 2510 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Molly Driscoll            =  -1.28      258  |   -0.27 1786 |   -1.00 2539 |  -10.44 2250 |  American
2292  Caydence Hadley           =  -1.28      326  |   +0.49 1102 |   -1.77 2940 |   +0.48 1431 |  Siena
2293  Laila Tull                =  -1.28      177  |   -1.13 2527 |   -0.15 1736 |  -17.37 2620 |  Gardner-Webb
2294  Kourtney Grossman         =  -1.28      188  |   -0.34 1850 |   -0.95 2490 |   -2.93 1701 |  Eastern Wash.
2295  Alejandra Rioja           =  -1.28      146  |   +0.30 1254 |   -1.58 2867 |  -22.85 2835 |  Niagara
2296  Kendall Eddy              =  -1.29      279  |   -0.51 2027 |   -0.78 2361 |   -8.01 2083 |  Holy Cross
2297  Samiya Jones              =  -1.29      133  |   -0.29 1806 |   -1.00 2535 |  -12.10 2365 |  Belmont
2298  Bojana Radnjic            =  -1.30      220  |   -1.72 2876 |   +0.43 1123 |   -1.11 1568 |  Idaho St.
2299  Tylissa Henderson         =  -1.30      220  |   -0.09 1598 |   -1.21 2679 |  -16.40 2583 |  Grambling
2300  Lea Vukic                 =  -1.30      204  |   -1.69 2862 |   +0.39 1166 |   -1.08 1565 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jenna Hopp                =  -1.30      149  |   -1.09 2494 |   -0.22 1809 |   -3.08 1713 |  South Dakota
2302  Cire Worley               =  -1.31      210  |   -1.26 2615 |   -0.04 1617 |  -14.33 2474 |  Norfolk St.
2303  Violet McNece             =  -1.31      248  |   -1.76 2892 |   +0.45 1098 |  -12.42 2383 |  Lindenwood
2304  Abby Duchscherer          =  -1.31      102  |   -0.42 1937 |   -0.89 2442 |  -19.85 2741 |  North Dakota
2305  Bailey Breen              =  -1.31      127  |   -1.19 2560 |   -0.12 1712 |  -17.97 2650 |  Maine
2306  Maci Rhoades              =  -1.31      172  |   -0.58 2100 |   -0.73 2311 |  -15.34 2537 |  Valparaiso
2307  Ne'vaeh Buntley           =  -1.32      169  |   +0.08 1437 |   -1.40 2784 |  -14.03 2457 |  Jackson St.
2308  NyAsia McKelvey           =  -1.32      205  |   -1.99 2970 |   +0.67  882 |  -11.67 2333 |  Central Conn. St.
2309  Faith Walker              =  -1.32      173  |   -0.23 1735 |   -1.09 2606 |   -9.91 2225 |  Ball St.
2310  Kitali Youmans            =  -1.32      133  |   -1.24 2598 |   -0.08 1661 |  -18.45 2668 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Laryn Scott               =  -1.32      220  |   -0.82 2311 |   -0.50 2106 |   -4.12 1793 |  Nicholls
2312  Sanyiah Littlejohn        =  -1.32      128  |   +0.13 1395 |   -1.45 2808 |  -12.53 2388 |  Delaware
2313  Lisa Thompson             =  -1.32      212  |   -0.23 1748 |   -1.09 2605 |  -16.54 2589 |  Utah St.
2314  Taylor Spencer            =  -1.33       90  |   -0.03 1556 |   -1.29 2734 |  -13.23 2426 |  Sam Houston
2315  Giselle Eke               =  -1.33      102  |   +0.40 1174 |   -1.72 2924 |  -18.80 2688 |  West Florida
2316  Katarina Knezevic         =  -1.33       93  |   -0.77 2260 |   -0.57 2167 |   +0.57 1426 |  VCU
2317  Kristian Hieskill         =  -1.33      116  |   -0.23 1738 |   -1.11 2617 |  -17.78 2641 |  Tarleton St.
2318  Jordanna Schrecker        =  -1.34      217  |   -1.91 2948 |   +0.57  987 |  -11.74 2338 |  Sacred Heart
2319  Kasey Bretones            =  -1.34      254  |   -0.23 1741 |   -1.11 2623 |   -7.53 2051 |  Marist
2320  Milee Smith               =  -1.34      132  |   -1.09 2493 |   -0.26 1855 |   -4.04 1786 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Amanda Ajobiewe           =  -1.34      237  |   -0.76 2259 |   -0.58 2177 |   +0.66 1419 |  Georgetown
2322  Payton Dulin              =  -1.35      173  |   -0.11 1620 |   -1.24 2696 |  -12.40 2380 |  Quinnipiac
2323  Fantasia James            =  -1.35      163  |   -1.41 2715 |   +0.07 1502 |  -10.29 2244 |  FIU
2324  Zhen Verburgt             =  -1.35      226  |   -0.97 2422 |   -0.38 1993 |  -10.73 2270 |  Ball St.
2325  Erika Mace                =  -1.35      298  |   -0.52 2038 |   -0.83 2393 |  -11.71 2336 |  San Jose St.
2326  Ongolea Afu               =  -1.35      151  |   -0.02 1539 |   -1.34 2749 |   -1.25 1583 |  West Ga.
2327  Naiya Carney              =  -1.35      151  |   -1.52 2775 |   +0.16 1385 |  -17.07 2611 |  A&M-Corpus Christi
2328  Laia Izquierdo Altimira   =  -1.36      177  |   -1.56 2803 |   +0.21 1336 |   -7.87 2071 |  Manhattan
2329  Alahnna Simpson           =  -1.36      182  |   -0.17 1675 |   -1.19 2667 |  -17.24 2618 |  Eastern Ill.
2330  Maliyah Lofton            =  -1.36      170  |   -1.57 2809 |   +0.21 1334 |   -0.89 1541 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Rania Curry               =  -1.36      123  |   -0.26 1775 |   -1.10 2609 |  -18.44 2667 |  N.C. A&T
2332  Payton Rechlicz           =  -1.36      346  |   -0.49 2014 |   -0.87 2427 |   -7.89 2076 |  Milwaukee
2333  Emma Heaney               =  -1.37      129  |   -1.41 2712 |   +0.04 1527 |  -10.17 2239 |  Lafayette
2334  Laura Frances Willis      =  -1.37      161  |   -1.31 2642 |   -0.07 1644 |  -15.21 2528 |  A&M-Corpus Christi
2335  Karris Allen              =  -1.38      286  |   +0.15 1380 |   -1.52 2846 |  -17.54 2630 |  Southeast Mo. St.
2336  Kaylen Reed               =  -1.38      285  |   +0.02 1509 |   -1.40 2783 |   -8.72 2134 |  Western Ill.
2337  Joya Crawford             =  -1.38      214  |   +0.15 1374 |   -1.53 2851 |   -2.06 1641 |  Cincinnati
2338  Matilde Motta             =  -1.39      185  |   -1.47 2750 |   +0.08 1489 |  -16.11 2564 |  McNeese
2339  Preslee Hartsock          =  -1.39      216  |   -0.42 1935 |   -0.97 2515 |  -18.29 2664 |  Oral Roberts
2340  Teaira Kelley             =  -1.39      326  |   -0.43 1950 |   -0.96 2504 |  -10.72 2269 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Tiauna King               =  -1.40      176  |   -1.16 2540 |   -0.24 1838 |  -10.80 2274 |  Troy
2342  Riley Milausnic           =  -1.40      113  |   -1.54 2788 |   +0.14 1411 |  -18.16 2659 |  UNC Asheville
2343  Kayla Lorenz              =  -1.40      198  |   -0.66 2163 |   -0.74 2330 |  -12.88 2405 |  San Jose St.
2344  Leah Middleton            =  -1.40      308  |   +0.28 1270 |   -1.68 2912 |   -5.40 1887 |  NIU
2345  My'Asia Young             =  -1.40      165  |   -0.67 2183 |   -0.74 2321 |   +2.48 1254 |  Western Caro.
2346  Amina Traore              =  -1.40      268  |   -0.15 1661 |   -1.25 2704 |   -4.88 1846 |  Marquette
2347  Noelia Mourino            =  -1.41      137  |   -0.71 2222 |   -0.69 2287 |   -1.09 1566 |  San Francisco
2348  Averie Harding            =  -1.41      152  |   -0.14 1641 |   -1.27 2715 |   -2.43 1670 |  New Hampshire
2349  McKenna Hoyt              =  -1.41       86  |   -0.45 1962 |   -0.96 2507 |  -16.18 2570 |  Longwood
2350  Aeris Macon               =  -1.41      173  |   -1.11 2514 |   -0.30 1907 |  -17.55 2633 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Elana Weisman             =  -1.42      267  |   -0.63 2132 |   -0.79 2365 |   -4.07 1787 |  Bucknell
2352  Olivia Austin             =  -1.42      195  |   -2.10 3002 |   +0.68  867 |   -3.24 1720 |  Dartmouth
2353  MD Ntambue                =  -1.42      306  |   -1.26 2609 |   -0.17 1757 |  -10.50 2255 |  Loyola Chicago
2354  Finley Kennedy            =  -1.42      243  |   -0.37 1886 |   -1.05 2574 |  -14.38 2477 |  West Florida
2355  Gloria Tony               =  -1.43      215  |   -1.13 2528 |   -0.29 1896 |   -6.90 1998 |  UNC Greensboro
2356  Chania Price              =  -1.43      214  |   -0.44 1954 |   -0.99 2529 |   +0.02 1470 |  North Texas
2357  Chrishawn Coleman         =  -1.43      269  |   -0.56 2079 |   -0.87 2425 |  -12.50 2386 |  Kansas City
2358  Maddie Moody              =  -1.43      167  |   +0.15 1373 |   -1.58 2871 |   -8.85 2147 |  Marshall
2359  Keira Hudson              =  -1.43      187  |   -1.54 2790 |   +0.11 1452 |   -5.55 1901 |  USC Upstate
2360  Kayla Lee                 =  -1.43       89  |   -1.06 2479 |   -0.37 1979 |  -13.35 2432 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Kaylyn Lelie              =  -1.44       97  |   -1.18 2555 |   -0.26 1858 |  -31.72 3037 |  Bellarmine
2362  Juju Leroux               =  -1.44      238  |   -1.25 2603 |   -0.19 1779 |   -8.92 2153 |  Fla. Atlantic
2363  Alex Brown                =  -1.44      121  |   -1.24 2601 |   -0.20 1785 |   -5.24 1871 |  Stony Brook
2364  Riley Smith               =  -1.44       96  |   -1.67 2853 |   +0.22 1314 |  -27.21 2958 |  Central Mich.
2365  Mya Alston                =  -1.44      128  |   -0.51 2025 |   -0.94 2479 |  -13.15 2422 |  Quinnipiac
2366  Riley Stack               =  -1.44      262  |   +0.86  826 |   -2.31 3054 |   -8.40 2116 |  Old Dominion
2367  Raven Sims                =  -1.44      232  |   +0.94  771 |   -2.39 3067 |  -13.44 2438 |  UT Martin
2368  Jordan Meulemans          =  -1.45      300  |   -0.09 1599 |   -1.36 2763 |   -5.32 1879 |  Marquette
2369  Ni'Rah Clark              =  -1.45      148  |   -0.51 2028 |   -0.94 2483 |  -14.80 2506 |  Eastern Mich.
2370  Sarah Baker               =  -1.45      160  |   -0.95 2404 |   -0.50 2107 |   -4.54 1819 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Kaila Francis             =  -1.45      127  |   -1.66 2852 |   +0.21 1328 |  -12.07 2360 |  Colgate
2372  Leyla Minor               =  -1.45      216  |   -1.16 2542 |   -0.30 1903 |   -6.66 1976 |  UNC Greensboro
2373  Kelian Cedano             =  -1.46      204  |   -0.43 1944 |   -1.03 2557 |   -7.86 2069 |  Hofstra
2374  Anna Lassan               =  -1.46      127  |   -0.63 2139 |   -0.83 2391 |  -10.14 2236 |  Detroit Mercy
2375  Emily Monson              =  -1.46      194  |   -0.52 2039 |   -0.94 2480 |  -10.56 2263 |  Jacksonville St.
2376  Jolie Mantz               =  -1.47      174  |   -1.38 2689 |   -0.09 1665 |  -12.40 2381 |  South Alabama
2377  Emma Kirby                =  -1.47      226  |   -1.09 2498 |   -0.38 1988 |  -10.95 2280 |  Sacred Heart
2378  Liana Salamone            =  -1.47      287  |   -1.01 2448 |   -0.45 2054 |  -10.72 2268 |  Central Conn. St.
2379  Carley Hamilton           =  -1.47      132  |   -0.13 1639 |   -1.34 2747 |  -21.53 2791 |  McNeese
2380  Kamrah Banks              =  -1.47      118  |   -1.50 2768 |   +0.03 1542 |  -21.35 2788 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Nevaeh Wingate            =  -1.47      142  |   -2.19 3034 |   +0.72  846 |  -10.88 2279 |  NIU
2382  Addison Klosterbuer       =  -1.48      160  |   -0.81 2306 |   -0.66 2251 |  -15.21 2530 |  North Dakota
2383  Norah Moo                 =  -1.48      228  |   -0.71 2221 |   -0.77 2352 |   -8.92 2151 |  UNLV
2384  Feryal Defne Atli         =  -1.48      203  |   +0.32 1224 |   -1.80 2946 |   -8.80 2141 |  App State
2385  Janette Aarnio            =  -1.49      325  |   +0.34 1217 |   -1.82 2950 |  -14.29 2469 |  UTRGV
2386  Kendall Lacoste           =  -1.49      117  |   -0.92 2377 |   -0.57 2165 |  -17.88 2645 |  West Florida
2387  Tyra Robinson             =  -1.49      151  |   -1.28 2631 |   -0.20 1794 |  -11.49 2323 |  SIUE
2388  Sophia Rampulla           =  -1.49      113  |   -0.38 1893 |   -1.11 2621 |  -14.32 2473 |  Milwaukee
2389  Tasha Chudy               =  -1.49      163  |   +0.26 1284 |   -1.75 2930 |  -14.06 2459 |  Lafayette
2390  Alli Harness              =  -1.49      104  |   -1.16 2544 |   -0.33 1934 |  -11.16 2294 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Da'Naya Ross              =  -1.49      314  |   +0.59 1024 |   -2.08 3010 |  -17.46 2624 |  Grambling
2392  Emmanuelle Kaldjob        =  -1.49      147  |   -0.87 2340 |   -0.62 2214 |  -24.48 2890 |  Chicago St.
2393  Shariah Baynes            =  -1.49      199  |   -0.94 2396 |   -0.55 2153 |   +0.68 1416 |  UMBC
2394  Evelyn Freeman            =  -1.50      176  |   -0.42 1938 |   -1.08 2599 |  -10.76 2271 |  Tennessee Tech
2395  Evangelia Paulk           =  -1.51      104  |   -0.22 1722 |   -1.29 2729 |   -0.01 1472 |  Iowa St.
2396  Meg Lucas                 =  -1.51      346  |   -0.54 2060 |   -0.96 2509 |   -9.26 2181 |  Buffalo
2397  Yolanda Floyd             =  -1.51      204  |   -0.57 2088 |   -0.94 2478 |  -16.55 2593 |  Presbyterian
2398  Jazlyn Powell             =  -1.51       88  |   -0.63 2142 |   -0.88 2435 |  -21.42 2789 |  Lindenwood
2399  Makayla Minshall          =  -1.51      162  |   -0.56 2080 |   -0.95 2492 |  -18.21 2660 |  Queens (NC)
2400  Breayah Jefferson         =  -1.51      118  |   -0.47 1981 |   -1.05 2569 |  -24.02 2873 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Hailey Smith              =  -1.52      187  |   -0.97 2424 |   -0.55 2144 |   -9.43 2189 |  IU Indy
2402  Anyra Wilson              =  -1.52      286  |   -1.08 2490 |   -0.43 2034 |   -4.83 1844 |  Nicholls
2403  Braylee Winfrey           =  -1.52      232  |   -0.53 2046 |   -0.99 2527 |  -11.73 2337 |  SFA
2404  Autumn Simon              =  -1.52      132  |   -1.69 2860 |   +0.17 1381 |  -24.29 2884 |  Delaware St.
2405  Morane Dossou             =  -1.52      175  |   -0.17 1673 |   -1.35 2759 |   -6.59 1971 |  UT Arlington
2406  Amany Lopez               =  -1.52      130  |   -1.57 2808 |   +0.04 1521 |  -17.51 2628 |  UNC Asheville
2407  Mariah Knight             =  -1.52      129  |   -0.92 2379 |   -0.60 2198 |  -26.60 2952 |  Georgia St.
2408  Monica Williams           =  -1.53      160  |   -2.40 3068 |   +0.87  722 |   -8.97 2157 |  Ohio
2409  Katie Duncan              =  -1.53      184  |   -0.67 2182 |   -0.86 2419 |  -11.13 2292 |  New Mexico
2410  Summer Faleafa            =  -1.53      226  |   -1.53 2786 |   +0.00 1570 |  -10.08 2233 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Jovana Spasovski          =  -1.53      118  |   -1.53 2782 |   -0.00 1581 |  -19.59 2727 |  Tarleton St.
2412  Graecyn Parahi            =  -1.54      205  |   -1.20 2570 |   -0.34 1940 |  -14.92 2512 |  UC Riverside
2413  Kennedi Alexander         =  -1.54      205  |   -0.25 1766 |   -1.29 2725 |  -12.79 2402 |  Lamar University
2414  Chelsea Dike              =  -1.54       83  |   -0.96 2413 |   -0.58 2175 |  -18.38 2666 |  East Carolina
2415  Ashari Cassell            =  -1.54      148  |   -0.47 1977 |   -1.07 2593 |  -11.03 2288 |  Cal St. Fullerton
2416  Nevaeh Williams           =  -1.54      190  |   -1.55 2793 |   +0.00 1568 |  -20.92 2773 |  Central Mich.
2417  Carlotta Cocuzza          =  -1.54      163  |   -0.60 2117 |   -0.94 2487 |   -9.77 2215 |  CSUN
2418  Kayla Stidham             =  -1.55      119  |   -0.87 2337 |   -0.68 2260 |   -5.64 1906 |  Bowling Green
2419  Brenae Jones-Grant        =  -1.55      175  |   -1.54 2791 |   -0.00 1579 |  -14.46 2486 |  Queens (NC)
2420  Kristina Rakotobe         =  -1.55      201  |   -0.94 2398 |   -0.61 2205 |   -7.37 2039 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Allison Clarke            =  -1.55      253  |   +0.61 1009 |   -2.16 3030 |   -1.12 1573 |  LMU (CA)
2422  Genesis Harris            =  -1.55      173  |   -1.65 2848 |   +0.10 1466 |  -16.15 2566 |  Tennessee St.
2423  Ella Averill              =  -1.55      161  |   -1.59 2816 |   +0.03 1535 |   -6.81 1991 |  Fordham
2424  Avery Knapp               =  -1.56      101  |   -0.95 2406 |   -0.61 2206 |  -26.19 2945 |  Cal Poly
2425  Haya Abdel Aal            =  -1.56      120  |   -1.33 2656 |   -0.23 1820 |  -28.08 2981 |  Bellarmine
2426  Savannah Stoker           =  -1.56      222  |   +0.67  972 |   -2.23 3041 |  -14.92 2513 |  Utah Tech
2427  Mya Cotto                 =  -1.56      280  |   -1.63 2841 |   +0.07 1496 |  -13.01 2415 |  Little Rock
2428  Elise Hill                =  -1.57      182  |   -2.06 2994 |   +0.50 1055 |   -3.57 1747 |  SMU
2429  Stella Sgro               =  -1.57      104  |   -1.33 2658 |   -0.23 1830 |  -28.47 2985 |  Wagner
2430  Peyton Bradley            =  -1.57      186  |   -0.51 2026 |   -1.06 2581 |   -8.02 2084 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jesstynie Scott           =  -1.57      215  |   -1.15 2539 |   -0.41 2020 |   -9.14 2173 |  Longwood
2432  Klea Kaci                 =  -1.57      102  |   -1.32 2653 |   -0.25 1841 |  -13.10 2420 |  Wichita St.
2433  Hailee Brennen            =  -1.57       94  |   -0.93 2393 |   -0.64 2229 |  -11.21 2301 |  IU Indy
2434  Valerie Norwood           =  -1.57      114  |   -1.29 2636 |   -0.28 1887 |  -13.41 2436 |  New Mexico
2435  Keandra Koorits           =  -1.57      166  |   -0.49 2005 |   -1.09 2600 |   -5.39 1885 |  Pepperdine
2436  Desi Taylor               =  -1.57      205  |   -1.02 2453 |   -0.55 2152 |  -20.42 2758 |  UMES
2437  Ari Mason                 =  -1.58       97  |   -1.08 2491 |   -0.49 2096 |  -23.77 2862 |  LSU New Orleans
2438  Maleyni Tolliver          =  -1.58      162  |   -0.58 2095 |   -1.00 2532 |  -17.56 2634 |  San Jose St.
2439  Ysabella Von Seipler      =  -1.58      121  |   -0.48 1994 |   -1.10 2616 |  -27.76 2976 |  Cal Poly
2440  Stephanie Utomi           =  -1.58      276  |   -1.38 2692 |   -0.20 1797 |   -4.55 1822 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  LAKIARA ALEXANDER         =  -1.59      254  |   -0.89 2349 |   -0.70 2288 |  -13.37 2433 |  Tennessee St.
2442  Inés Monteagudo           =  -1.59      104  |   -0.08 1591 |   -1.51 2833 |  -15.42 2540 |  Boston U.
2443  Paris Bass                =  -1.59      112  |   -1.77 2895 |   +0.18 1361 |  -20.74 2764 |  Chicago St.
2444  Laynee Torres-Kahapea     =  -1.59      298  |   -0.87 2334 |   -0.72 2306 |  -15.77 2552 |  Portland St.
2445  Audrey Chen               =  -1.59      196  |   -0.64 2144 |   -0.95 2495 |   -9.99 2227 |  Cornell
2446  Presly Samz               =  -1.59      138  |   -1.29 2639 |   -0.30 1905 |  -18.83 2690 |  Lipscomb
2447  Jenna Van Schaik          =  -1.59       82  |   -0.80 2296 |   -0.79 2368 |   -1.91 1625 |  Illinois St.
2448  Kailey Starks             =  -1.59      200  |   -0.43 1943 |   -1.17 2654 |   -7.73 2059 |  Western Mich.
2449  Talia Kemp                =  -1.59      262  |   -0.82 2309 |   -0.77 2358 |  -13.74 2447 |  Little Rock
2450  NiYonna Asbelle           =  -1.59      282  |   -1.06 2475 |   -0.53 2137 |  -15.61 2547 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Na-kyah Williams          =  -1.59      188  |   -1.94 2959 |   +0.35 1194 |  -13.09 2419 |  Central Conn. St.
2452  Carley Voce               =  -1.60       95  |   -1.39 2701 |   -0.21 1799 |  -17.83 2644 |  Lafayette
2453  Amarah Streiff            =  -1.60      205  |   -0.63 2133 |   -0.97 2513 |   -9.63 2201 |  Colgate
2454  Lilly Amor                =  -1.60      235  |   +0.74  908 |   -2.34 3058 |   -2.72 1687 |  San Diego
2455  Molly Joyce               =  -1.60      296  |   -1.21 2577 |   -0.39 2000 |   +0.51 1430 |  South Dakota
2456  Lexi Primus               =  -1.60      225  |   -0.35 1861 |   -1.25 2703 |  -16.05 2560 |  Lipscomb
2457  MG Talle                  =  -1.60      243  |   -1.53 2781 |   -0.07 1652 |   -4.48 1814 |  Dayton
2458  Macy Wike                 =  -1.60      102  |   -0.01 1533 |   -1.60 2879 |   -8.41 2118 |  USC Upstate
2459  Dakota Alston             =  -1.60       96  |   -1.12 2515 |   -0.48 2085 |  -29.50 3008 |  Morgan St.
2460  Anise Geiger              =  -1.60      133  |   +0.67  964 |   -2.28 3047 |  -30.44 3023 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Ashley Buragas            =  -1.61      224  |   -0.64 2146 |   -0.97 2511 |  -15.21 2529 |  Le Moyne
2462  Ana Zesati                =  -1.61      178  |   -0.61 2122 |   -1.00 2537 |  -10.18 2240 |  Manhattan
2463  Laniah Davis              =  -1.61      134  |   -1.27 2620 |   -0.34 1950 |  -11.43 2314 |  NIU
2464  Madison Bob               =  -1.61      211  |   -0.24 1752 |   -1.38 2773 |   -3.69 1761 |  George Mason
2465  Kayla Solomon             =  -1.62      262  |   -0.93 2387 |   -0.69 2279 |   -1.25 1582 |  UMass Lowell
2466  Evelini Smith             =  -1.62      145  |   +0.43 1147 |   -2.05 3004 |   -6.34 1957 |  Oregon St.
2467  Mani Piljevic             =  -1.62      223  |   -0.89 2346 |   -0.73 2316 |   -9.00 2161 |  Fla. Atlantic
2468  Shiloh Kalenga            =  -1.63      213  |   -0.25 1770 |   -1.38 2775 |  -14.42 2482 |  Kansas City
2469  Constanza Aravena         =  -1.64      162  |   -1.10 2508 |   -0.54 2138 |  -13.70 2446 |  Valparaiso
2470  Shaneka Campbell          =  -1.65       91  |   -0.13 1638 |   -1.52 2841 |   -5.65 1909 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Caroline Thiel            =  -1.65       83  |   -0.72 2227 |   -0.93 2475 |  -15.03 2519 |  Charlotte
2472  Jolie Bonderer            =  -1.65      198  |   -1.85 2930 |   +0.20 1349 |  -21.08 2777 |  Southeast Mo. St.
2473  Grecia Ferrer Leal        =  -1.65      266  |   -2.29 3058 |   +0.64  921 |   -5.59 1903 |  FIU
2474  Ava Miller                =  -1.65      104  |   -2.15 3026 |   +0.50 1049 |   -7.20 2024 |  South Dakota
2475  Sydnie Rodriguez          =  -1.65      230  |   -0.79 2283 |   -0.87 2424 |  -13.03 2416 |  San Jose St.
2476  N'Kiyah Burge             =  -1.66      108  |   -0.97 2420 |   -0.69 2281 |  -18.06 2653 |  UIW
2477  Maddie Kiper              =  -1.66       89  |   -1.50 2765 |   -0.16 1756 |  -23.27 2847 |  Kent St.
2478  Devyn Quigley             =  -1.66      333  |   +0.11 1413 |   -1.77 2938 |  -16.83 2603 |  Penn St.
2479  Eva Love                  =  -1.67      152  |   -1.18 2559 |   -0.48 2080 |   -4.39 1810 |  Air Force
2480  Taylor Johnson            =  -1.67      134  |   -1.02 2451 |   -0.65 2238 |  -23.79 2863 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kaylani Polk              =  -1.67      195  |   -0.71 2220 |   -0.96 2503 |  -16.00 2557 |  UC Riverside
2482  Alanah Pooler             =  -1.67      161  |   -0.99 2438 |   -0.68 2262 |  -17.65 2636 |  Alabama St.
2483  Jessica Borders           =  -1.67       98  |   -0.83 2316 |   -0.84 2406 |  -22.37 2819 |  UTRGV
2484  Ryan Oldaker              =  -1.68      199  |   -1.54 2792 |   -0.13 1717 |   -9.71 2208 |  Marist
2485  Lily Espelet              =  -1.68      248  |   -0.58 2099 |   -1.10 2608 |  -13.43 2437 |  UT Martin
2486  Cristina Jones            =  -1.68      322  |   -0.25 1763 |   -1.44 2801 |   -3.51 1745 |  Seattle U
2487  Nandinkhusel Nyamjav      =  -1.68      280  |   +0.07 1452 |   -1.76 2934 |  -15.15 2524 |  Tennessee St.
2488  Sini Luukkonen            =  -1.69      238  |   -0.27 1780 |   -1.42 2797 |  -15.61 2546 |  Kent St.
2489  Skylar White              =  -1.70       81  |   -1.21 2578 |   -0.49 2090 |  -31.75 3038 |  Alabama A&M
2490  Amber Furch               =  -1.70      124  |   -0.68 2194 |   -1.02 2551 |  -24.11 2876 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Lexi Castator             =  -1.70      181  |   -0.67 2179 |   -1.03 2562 |   -5.84 1925 |  USC Upstate
2492  Olivia Grgicevich Lassey  =  -1.70      257  |   -1.19 2563 |   -0.52 2114 |   -8.71 2133 |  Manhattan
2493  Kimora Berry              =  -1.71      122  |   -0.66 2165 |   -1.05 2575 |  -20.89 2771 |  Niagara
2494  Denika Lightbourne        =  -1.71      233  |   -0.59 2110 |   -1.12 2631 |   -9.17 2176 |  FGCU
2495  Dylan Swindle             =  -1.72      239  |   +0.25 1289 |   -1.98 2988 |   -8.04 2087 |  Cal St. Fullerton
2496  Karson Martin             =  -1.72      349  |   -0.37 1877 |   -1.36 2762 |   -7.47 2045 |  Tennessee Tech
2497  Jana Nogues               =  -1.73      308  |   -1.39 2698 |   -0.34 1946 |  -11.75 2340 |  Valparaiso
2498  Mahaila Harrison          =  -1.73      266  |   -0.05 1564 |   -1.68 2911 |  -12.88 2407 |  Nevada
2499  Makylah Moore             =  -1.73      289  |   -0.39 1904 |   -1.34 2752 |  -18.86 2692 |  UMES
2500  Jayci Allen               =  -1.73      270  |   -0.32 1831 |   -1.41 2792 |   -3.33 1724 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Senoj Jones               =  -1.73      279  |   -1.77 2894 |   +0.04 1532 |  -12.53 2390 |  Little Rock
2502  Kate McGinnis             =  -1.74      155  |   +0.15 1370 |   -1.89 2971 |  -14.15 2461 |  Belmont
2503  Leila Nunez               =  -1.74      342  |   -1.17 2552 |   -0.57 2164 |  -11.91 2350 |  LIU
2504  Tuana Coskun              =  -1.74      248  |   -1.16 2547 |   -0.58 2178 |   -8.18 2096 |  East Carolina
2505  Alexa Hocevar             =  -1.75      243  |   -0.38 1892 |   -1.37 2768 |   -2.78 1693 |  Cleveland St.
2506  Paulina Reichenauer       =  -1.75       95  |   -1.11 2512 |   -0.64 2236 |  -19.22 2704 |  Queens (NC)
2507  Kendall Sneed             =  -1.75      216  |   -0.99 2432 |   -0.77 2348 |   -9.87 2221 |  East Carolina
2508  Diana Szakolczi           =  -1.76      210  |   -0.83 2318 |   -0.93 2471 |  -24.33 2886 |  Southeastern La.
2509  Emmanuelle Broude         =  -1.76      141  |   -1.41 2711 |   -0.35 1956 |  -14.70 2499 |  Wofford
2510  Brooke Murrell            =  -1.77      233  |   -1.04 2459 |   -0.73 2317 |  -17.41 2622 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Zoe Richardson            =  -1.77      100  |   -1.73 2881 |   -0.03 1608 |  -13.97 2454 |  USC Upstate
2512  MADDIE.PENNEY             =  -1.77      231  |   -0.67 2178 |   -1.10 2610 |  -14.41 2479 |  UT Martin
2513  Mathis Dritz              =  -1.78       89  |   -0.93 2390 |   -0.85 2410 |  -12.53 2389 |  Columbia
2514  Chazlyn Dettor            =  -1.78      158  |   -1.09 2497 |   -0.69 2284 |  -16.55 2592 |  UTRGV
2515  Kenaya Klintman           =  -1.78      255  |   -0.77 2262 |   -1.02 2547 |  -17.74 2639 |  Georgia St.
2516  Yasmine Djibril           =  -1.78      224  |   -1.90 2945 |   +0.12 1446 |   -9.04 2163 |  Canisius
2517  Ava Lamonica              =  -1.78      378  |   -1.46 2744 |   -0.33 1928 |   -9.73 2211 |  Buffalo
2518  Trista Whitney            =  -1.79       96  |   -0.29 1808 |   -1.50 2829 |  -23.31 2848 |  UMES
2519  Maya Summerville          =  -1.79      120  |   -1.75 2887 |   -0.04 1613 |  -10.14 2235 |  Northeastern
2520  Kennedy Horton            =  -1.79      137  |   -0.53 2042 |   -1.27 2713 |  -20.11 2748 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Rylie Beers               =  -1.79      116  |   -1.61 2830 |   -0.18 1768 |  -19.33 2710 |  Belmont
2522  Missy Nuku                =  -1.79      196  |   -2.23 3043 |   +0.44 1119 |  -13.65 2445 |  Sacred Heart
2523  Elise Jaeger              =  -1.79      241  |   -0.67 2188 |   -1.12 2630 |  -18.93 2696 |  UNI
2524  Katie Criswell            =  -1.80      218  |   -1.05 2470 |   -0.74 2336 |  -13.00 2414 |  Belmont
2525  Rebecca Moors             =  -1.80      231  |   -0.36 1870 |   -1.44 2806 |  -11.24 2304 |  Hawaii
2526  Katie Ledden              =  -1.80       81  |   -1.65 2846 |   -0.15 1742 |  -20.01 2744 |  Sacred Heart
2527  Saniah Tyler              =  -1.81      225  |   -1.71 2869 |   -0.10 1675 |  -14.43 2484 |  Lindenwood
2528  Lana Korićanac            =  -1.81      113  |   -1.15 2536 |   -0.66 2250 |  -17.80 2642 |  Eastern Ill.
2529  Dru Carlton               =  -1.81      265  |   +1.04  724 |   -2.85 3108 |  -23.08 2841 |  Morgan St.
2530  Monet Witherspoon         =  -1.81       87  |   -1.09 2495 |   -0.73 2310 |  -14.68 2498 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Cece Bonner               =  -1.81      228  |   -0.46 1975 |   -1.35 2756 |  -12.13 2367 |  Oakland
2532  Arissa Jenkins            =  -1.81       88  |   -0.71 2218 |   -1.11 2619 |  -19.85 2739 |  Kennesaw St.
2533  Rachel Griffin            =  -1.82      111  |   -1.48 2756 |   -0.34 1943 |  -23.62 2855 |  Alabama St.
2534  Cici Hernandez            =  -1.82      236  |   -0.23 1740 |   -1.59 2876 |   -8.83 2144 |  Mercyhurst
2535  Anistan Leu               =  -1.82      158  |   -1.23 2587 |   -0.59 2186 |  -12.32 2376 |  Omaha
2536  Liv Blomkvist             =  -1.82      180  |   -0.91 2375 |   -0.90 2453 |  -16.23 2574 |  Wyoming
2537  Imani Warren              =  -1.82      224  |   -1.72 2871 |   -0.11 1687 |   -2.08 1644 |  UTEP
2538  Petra Bozan               =  -1.82      301  |   -0.01 1536 |   -1.81 2949 |  -16.47 2585 |  Penn St.
2539  Angie Smith               =  -1.82      205  |   -1.45 2734 |   -0.37 1985 |  -13.89 2451 |  Oakland
2540  Marckalia Celestine       =  -1.83      145  |   -1.71 2867 |   -0.12 1706 |   -7.98 2081 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Braelynn Barnett          =  -1.83      109  |   -1.28 2629 |   -0.55 2148 |   -8.33 2108 |  San Diego
2542  Jayden Terry              =  -1.83      252  |   +0.47 1116 |   -2.30 3053 |  -16.04 2558 |  Wright St.
2543  Mya Crawford              =  -1.84      236  |   -0.95 2407 |   -0.89 2439 |  -12.99 2413 |  Drake
2544  Fleur Gamal               =  -1.84      166  |   -1.46 2748 |   -0.37 1983 |  -11.95 2351 |  Colgate
2545  Nykira Arrington          =  -1.84      115  |   -1.44 2727 |   -0.40 2013 |  -18.77 2684 |  Queens (NC)
2546  Zoe Mesuch                =  -1.84      358  |   +0.15 1375 |   -1.99 2989 |   -7.26 2028 |  Navy
2547  Jade Brown                =  -1.84      184  |   -2.17 3030 |   +0.33 1212 |  -10.98 2283 |  Omaha
2548  Pearson McVay             =  -1.84      114  |   -1.74 2885 |   -0.10 1682 |  -22.23 2813 |  Little Rock
2549  Danijela Kujovic          =  -1.85      158  |   -0.43 1945 |   -1.42 2794 |  -22.34 2817 |  Long Beach St.
2550  Brooklin Dailey           =  -1.85      231  |   -1.38 2690 |   -0.47 2070 |  -10.42 2249 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Madison Johnson           =  -1.86      173  |   -2.03 2984 |   +0.18 1367 |  -19.79 2737 |  CSU Bakersfield
2552  Page Greenburg            =  -1.86      148  |   -0.64 2149 |   -1.21 2682 |   -7.16 2019 |  Robert Morris
2553  Charlotte Adams-Lopez     =  -1.86      323  |   -0.34 1855 |   -1.52 2843 |   -6.35 1958 |  Brown
2554  Madeline Gibbs            =  -1.86      130  |   +0.34 1216 |   -2.20 3038 |   -8.33 2109 |  Eastern Wash.
2555  Alondra Lizama            =  -1.87       90  |   -0.28 1800 |   -1.58 2870 |  -29.31 3004 |  Northern Ariz.
2556  Emily VanTimmeren         =  -1.87      136  |   -1.04 2465 |   -0.83 2390 |  -12.00 2356 |  Western Mich.
2557  Liem Bastekar             =  -1.87       88  |   -1.23 2585 |   -0.64 2232 |  -29.77 3012 |  Niagara
2558  Rhianna Battles           =  -1.87      110  |   -1.31 2648 |   -0.55 2154 |  -20.81 2766 |  Jackson St.
2559  Ugne Sirtautaite          =  -1.87      214  |   -1.22 2581 |   -0.65 2243 |   -8.00 2082 |  Fordham
2560  Hayley Johnson            =  -1.87       86  |   -1.45 2738 |   -0.42 2024 |  -21.53 2792 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kaylin Jackson            =  -1.87      168  |   -1.75 2890 |   -0.12 1703 |   -4.12 1792 |  SMU
2562  Hailey Jackson            =  -1.87      229  |   -0.70 2214 |   -1.17 2656 |   -6.42 1962 |  UAB
2563  Olivia Young              =  -1.87      376  |   -1.59 2818 |   -0.29 1893 |   -5.69 1912 |  Brown
2564  Anna Becker               =  -1.88      252  |   -1.27 2626 |   -0.60 2199 |  -10.45 2251 |  Drake
2565  Carla Baguda              =  -1.88      113  |   -1.83 2921 |   -0.05 1629 |  -22.44 2823 |  Samford
2566  Rosalie Mercille          =  -1.89      287  |   -0.13 1636 |   -1.76 2935 |  -12.08 2362 |  Loyola Chicago
2567  Arlisha Boston            =  -1.89       99  |   -1.18 2557 |   -0.71 2300 |  -18.34 2665 |  Hampton
2568  Alexis Davis              =  -1.89      149  |   -2.14 3014 |   +0.25 1286 |  -17.55 2632 |  Norfolk St.
2569  Madison Davis             =  -1.89      241  |   -0.36 1873 |   -1.53 2847 |   -9.50 2195 |  Western Ill.
2570  Avani Tella               =  -1.89      138  |   -2.50 3077 |   +0.61  946 |   -6.23 1952 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Kateri Poole              =  -1.89      151  |   -1.35 2674 |   -0.54 2139 |   +2.97 1224 |  Arkansas
2572  Kennedy Moore             =  -1.89       96  |   -0.93 2386 |   -0.96 2505 |  -22.28 2816 |  Montana
2573  Mydrea Moore              =  -1.89      210  |   -1.63 2836 |   -0.27 1866 |  -16.62 2595 |  CSU Bakersfield
2574  Karly Fischer             =  -1.89      196  |   -1.57 2814 |   -0.32 1924 |  -11.17 2296 |  Marist
2575  Kamryn Grant              =  -1.90      205  |   -1.35 2671 |   -0.55 2147 |  -16.84 2605 |  Florida A&M
2576  Hannah Smith              =  -1.90      224  |   -0.43 1951 |   -1.47 2818 |  -14.03 2458 |  Troy
2577  Hana Predojevic           =  -1.90      249  |   +0.39 1179 |   -2.28 3048 |  -15.70 2551 |  Campbell
2578  Maya Zilbershlag          =  -1.90      139  |   -1.31 2641 |   -0.60 2194 |   -4.16 1796 |  Purdue
2579  Taliah Martin             =  -1.90       87  |   -1.55 2794 |   -0.36 1963 |  -23.72 2858 |  Troy
2580  Kailani Merrell           =  -1.90      120  |   -1.74 2884 |   -0.16 1755 |   -8.92 2152 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Ashanti Dias              =  -1.90      173  |   -0.95 2410 |   -0.95 2491 |  -22.54 2827 |  Long Beach St.
2582  Brenna Rucker             =  -1.91      260  |   -1.72 2872 |   -0.19 1778 |  -14.33 2475 |  Lindenwood
2583  Ophir Weintraub           =  -1.91      145  |   -1.83 2923 |   -0.08 1655 |  -25.06 2913 |  FDU
2584  Megan Campbell            =  -1.91      115  |   +0.10 1420 |   -2.01 2991 |  -16.40 2581 |  Wright St.
2585  Aaliyah Gayles            =  -1.91      278  |   -0.23 1736 |   -1.68 2913 |  -19.27 2707 |  Utah St.
2586  Ciona Wells               =  -1.91      179  |   -1.92 2953 |   +0.01 1558 |  -16.08 2562 |  North Dakota
2587  Isis Johnson-Musah        =  -1.92      175  |   -1.09 2496 |   -0.83 2398 |   -9.89 2224 |  Charlotte
2588  Abby Eller                =  -1.92      101  |   -1.50 2764 |   -0.42 2028 |  -17.22 2616 |  Wofford
2589  Dresha Moore              =  -1.92      227  |   -0.86 2331 |   -1.06 2585 |  -16.22 2572 |  CSU Bakersfield
2590  Eszter Turi               =  -1.92      127  |   -0.90 2362 |   -1.02 2552 |  -28.96 2997 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Amaya Harris              =  -1.93      227  |   -0.99 2431 |   -0.94 2482 |  -24.38 2888 |  N.C. Central
2592  Hannah Richardson         =  -1.93      110  |   -0.43 1948 |   -1.50 2828 |  -23.84 2868 |  Lipscomb
2593  Jessica Woods             =  -1.93      297  |   -0.69 2202 |   -1.24 2695 |  -14.01 2456 |  Campbell
2594  Niylia Wilkins            =  -1.93       96  |   -1.05 2469 |   -0.88 2437 |  -25.12 2915 |  Norfolk St.
2595  Dylande Innocent          =  -1.93      106  |   -0.14 1642 |   -1.80 2945 |  -23.81 2866 |  Presbyterian
2596  Kayla Hopson              =  -1.94      234  |   -0.89 2359 |   -1.04 2566 |  -11.79 2342 |  Quinnipiac
2597  Shayla Cordis             =  -1.94      124  |   -1.14 2533 |   -0.80 2381 |  -24.99 2908 |  Northern Ariz.
2598  Mariah Jones              =  -1.94       96  |   -1.40 2707 |   -0.54 2142 |  -25.95 2938 |  Delaware St.
2599  Paige Lofing              =  -1.94      166  |   -0.57 2087 |   -1.37 2771 |  -13.77 2448 |  Montana
2600  Keiryn McGuff             =  -1.95       87  |   -0.97 2418 |   -0.98 2522 |   -7.63 2055 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Makayla Roberson          =  -1.95      238  |   -1.26 2616 |   -0.69 2272 |  -14.35 2476 |  Samford
2602  Zoe Guice                 =  -1.95      240  |   -0.66 2172 |   -1.29 2727 |  -18.45 2669 |  Eastern Mich.
2603  Maya Anderson             =  -1.95      236  |   -1.27 2623 |   -0.68 2267 |   -8.57 2126 |  Detroit Mercy
2604  Lexi Salazar              =  -1.96      221  |   -0.37 1878 |   -1.59 2878 |  -11.46 2319 |  American
2605  Natiah Nelson             =  -1.96      218  |   -1.45 2740 |   -0.51 2108 |   -8.32 2106 |  Toledo
2606  Shaila Forman             =  -1.96      220  |   -0.81 2301 |   -1.15 2645 |  -16.09 2563 |  Lamar University
2607  London Gamble             =  -1.96      194  |   -1.29 2638 |   -0.67 2257 |  -16.77 2600 |  UC Riverside
2608  Kylie Morris              =  -1.97      162  |   -0.74 2238 |   -1.23 2691 |  -16.53 2588 |  LIU
2609  Raimi McCrary             =  -1.97       84  |   +0.16 1360 |   -2.13 3024 |   -9.48 2193 |  Abilene Christian
2610  Ebba Zalamans             =  -1.97      162  |   -0.76 2255 |   -1.21 2678 |  -18.61 2673 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Kelsey Langston           =  -1.97      230  |   -2.20 3038 |   +0.23 1305 |  -11.70 2335 |  Cornell
2612  Sol Depetris              =  -1.97      138  |   -0.17 1670 |   -1.81 2948 |   -9.28 2182 |  Bowling Green
2613  Olivia Johnson            =  -1.97      133  |   -1.68 2856 |   -0.29 1902 |  -19.75 2735 |  UNC Asheville
2614  Samaria Taylor            =  -1.97       94  |   -1.48 2759 |   -0.49 2091 |  -29.27 3003 |  Morehead St.
2615  Yonta Vaughn              =  -1.97      280  |   -0.46 1972 |   -1.51 2838 |  -29.06 2998 |  Morgan St.
2616  Audia Young               =  -1.98       86  |   -0.44 1958 |   -1.53 2849 |  -19.15 2702 |  Charlotte
2617  Kailani Lindsey           =  -1.98      173  |   -1.10 2510 |   -0.87 2431 |   -7.19 2023 |  Eastern Ky.
2618  Londyn Walker             =  -1.98      186  |   -1.35 2673 |   -0.63 2221 |  -18.92 2695 |  Alabama St.
2619  Kyra Taylor               =  -1.98       98  |   -1.91 2949 |   -0.07 1643 |  -16.56 2594 |  Winthrop
2620  Kylani Rookstool          =  -1.98      332  |   -0.58 2090 |   -1.40 2786 |  -18.03 2652 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Atreonia Garner           =  -1.98      110  |   -1.63 2839 |   -0.35 1958 |  -22.15 2809 |  Little Rock
2622  Azjah Reeves              =  -1.98      175  |   -0.88 2341 |   -1.10 2612 |  -19.84 2738 |  Presbyterian
2623  Sara Menendez             =  -1.98      103  |   -0.65 2153 |   -1.33 2744 |  -22.81 2834 |  Gardner-Webb
2624  Dalanna Carter            =  -1.98      289  |   -0.47 1984 |   -1.51 2837 |   -8.64 2128 |  Old Dominion
2625  Jesslynn Jalomo           =  -1.98      165  |   -0.93 2391 |   -1.05 2572 |  -14.85 2508 |  UTRGV
2626  Jah'Naesia Spiers         =  -1.99       82  |   -1.46 2741 |   -0.53 2130 |  -18.83 2689 |  Mercer
2627  Amaris Timmons            =  -1.99       98  |   -1.25 2606 |   -0.74 2322 |  -14.26 2467 |  Purdue Fort Wayne
2628  Riley Rismiller           =  -1.99      181  |   -1.29 2635 |   -0.71 2299 |  -20.06 2747 |  Kent St.
2629  Savannah Rowland          =  -2.00      158  |   -1.59 2817 |   -0.41 2019 |  -31.42 3033 |  Bellarmine
2630  Kyla Hayes                =  -2.00      207  |   +0.02 1504 |   -2.02 2994 |   -4.66 1830 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Lila Posthuma             =  -2.00      205  |   -0.78 2273 |   -1.22 2689 |   -7.43 2043 |  Bradley
2632  Yasmeen Brightwell        =  -2.01      119  |   -0.99 2439 |   -1.01 2544 |  -24.07 2874 |  Presbyterian
2633  Reneyia Pickering         =  -2.01      223  |   -0.58 2091 |   -1.43 2799 |  -11.20 2300 |  Lafayette
2634  Janavia Gage              =  -2.01      118  |   -1.96 2963 |   -0.06 1632 |  -14.18 2462 |  Charlotte
2635  Ana Oliveira Dias         =  -2.01      166  |   -0.36 1872 |   -1.65 2899 |  -21.70 2797 |  Georgia St.
2636  Riley Stoker              =  -2.01       96  |   -0.47 1982 |   -1.55 2856 |  -14.23 2465 |  App State
2637  Adriana Blazquez          =  -2.02      271  |   -0.80 2292 |   -1.22 2686 |  -10.55 2262 |  SIUE
2638  Charlese McClendon        =  -2.02      167  |   -1.31 2643 |   -0.71 2302 |  -19.63 2728 |  Alabama St.
2639  Ta'Niyah Davis            =  -2.02       98  |   -0.52 2036 |   -1.50 2831 |  -23.80 2864 |  Arkansas St.
2640  Claudia Crespo Sanchez    =  -2.02      161  |   -1.17 2549 |   -0.86 2416 |  -25.47 2925 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Paula Acin                =  -2.03      126  |   -2.04 2986 |   +0.01 1561 |  -12.73 2398 |  FIU
2642  Laura Di Stefano          =  -2.03      141  |   -2.03 2983 |   +0.00 1569 |   +3.68 1167 |  Tulsa
2643  Jaela Smith               =  -2.03      133  |   -0.96 2415 |   -1.07 2591 |  -29.54 3009 |  Alcorn
2644  Jarius Powers             =  -2.04      211  |   -1.91 2950 |   -0.12 1711 |  -14.60 2494 |  Lindenwood
2645  Nyah Hardy                =  -2.04      145  |   -1.78 2900 |   -0.26 1859 |  -21.13 2779 |  Eastern Ill.
2646  Sidney Smith              =  -2.04      128  |   -0.26 1776 |   -1.78 2943 |  -16.14 2565 |  Elon
2647  Jalei Pillow              =  -2.04      196  |   -0.18 1683 |   -1.86 2960 |  -12.88 2404 |  FGCU
2648  Elliott Jessup            =  -2.04      130  |   -1.38 2691 |   -0.66 2252 |  -20.37 2756 |  Alabama St.
2649  Anna Campanelli           =  -2.04      153  |   -1.99 2971 |   -0.05 1626 |  -21.48 2790 |  Kent St.
2650  Lanae Riley               =  -2.05      269  |   -0.30 1812 |   -1.75 2933 |  -15.96 2556 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Amerie Flowers            =  -2.05      170  |   -0.90 2361 |   -1.15 2643 |   -8.71 2132 |  Indiana St.
2652  Alia Cordone              =  -2.05       99  |   -1.95 2962 |   -0.10 1677 |   -9.64 2203 |  New Hampshire
2653  Kylah Silver              =  -2.05      207  |   -1.59 2822 |   -0.46 2058 |   -9.01 2162 |  Providence
2654  Ashley Childers           =  -2.05      175  |   -0.99 2435 |   -1.06 2587 |  -11.07 2289 |  Cornell
2655  Gia Powell                =  -2.05      284  |   -1.31 2647 |   -0.74 2325 |   -7.72 2058 |  Brown
2656  Brooke Paquette           =  -2.06      247  |   -1.12 2518 |   -0.93 2476 |  -18.57 2672 |  Stonehill
2657  Ava Sollenne              =  -2.06      103  |   -1.17 2551 |   -0.89 2444 |  -17.50 2627 |  Quinnipiac
2658  Kaitlyn Adams             =  -2.06      239  |   -1.38 2688 |   -0.69 2275 |  -34.88 3070 |  Texas Southern
2659  Nalah Smith               =  -2.06      189  |   -1.78 2901 |   -0.29 1889 |  -12.06 2358 |  Brown
2660  Julia Webster             =  -2.07      178  |   -1.28 2628 |   -0.79 2363 |  -20.29 2753 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Lily Esparza              =  -2.07      101  |   -1.22 2584 |   -0.85 2409 |  -27.88 2978 |  Denver
2662  Ava Stoller               =  -2.07      348  |   -0.87 2335 |   -1.20 2675 |  -16.49 2587 |  Eastern Ill.
2663  Jawelle Daquin            =  -2.07      155  |   -1.85 2932 |   -0.22 1811 |  -27.38 2963 |  Central Mich.
2664  Hannah Wallace            =  -2.07      127  |   -1.44 2726 |   -0.63 2225 |  -16.67 2598 |  Sam Houston
2665  Carla Subirats            =  -2.08      209  |   -1.86 2934 |   -0.22 1808 |   -6.97 2004 |  UMass Lowell
2666  Sumer Lee                 =  -2.08      168  |   -0.88 2343 |   -1.20 2676 |  -22.86 2836 |  Cal Poly
2667  Aaliyah Broadus           =  -2.08      160  |   -1.18 2556 |   -0.90 2456 |  -11.20 2299 |  Wichita St.
2668  Saoirse Smart             =  -2.08       99  |   -1.41 2709 |   -0.68 2263 |  -25.36 2923 |  Presbyterian
2669  Terren Coffil             =  -2.08      283  |   -0.45 1965 |   -1.63 2894 |  -13.27 2430 |  South Alabama
2670  Kamryn McLaurin           =  -2.09      201  |   -1.72 2877 |   -0.36 1972 |  -19.24 2706 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Lauren Gerken             =  -2.09      275  |   -0.71 2217 |   -1.39 2778 |   -3.38 1733 |  Bowling Green
2672  Kaliya Perry              =  -2.09      266  |   -0.89 2352 |   -1.20 2677 |  -20.94 2774 |  UMES
2673  Skyla Mastronardi         =  -2.09      127  |   -1.23 2589 |   -0.86 2421 |  -10.03 2229 |  William & Mary
2674  Jayden Sonnenberg         =  -2.10       90  |   -1.01 2445 |   -1.09 2601 |  -24.78 2902 |  North Dakota
2675  Gentry Baldwin            =  -2.10      320  |   -0.52 2033 |   -1.59 2874 |  -20.16 2751 |  Oral Roberts
2676  Ava Black                 =  -2.10      294  |   -0.98 2430 |   -1.12 2628 |  -16.36 2578 |  Penn St.
2677  Jasmine Perry             =  -2.11      187  |   -0.24 1757 |   -1.87 2964 |  -15.22 2531 |  Loyola Chicago
2678  Acacia Hayes              =  -2.11      218  |   -1.43 2719 |   -0.69 2276 |  -22.49 2826 |  Utah St.
2679  Kenedie Haruna            =  -2.11      196  |   -1.44 2725 |   -0.68 2261 |  -19.73 2734 |  Niagara
2680  Mylee Stiefel             =  -2.12      124  |   -1.31 2644 |   -0.81 2382 |  -18.73 2680 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Karen Nimo                =  -2.12      267  |   -1.17 2553 |   -0.94 2488 |  -21.22 2783 |  Coppin St.
2682  Olivia Smith              =  -2.12      333  |   -0.49 2015 |   -1.63 2893 |  -14.59 2493 |  UT Martin
2683  Shun'teria Anumele        =  -2.13      117  |   -1.36 2680 |   -0.77 2350 |  -24.61 2894 |  Alabama A&M
2684  Ashantay Noble            =  -2.13      193  |   -2.19 3033 |   +0.06 1508 |  -17.48 2626 |  Queens (NC)
2685  Kyra Webb                 =  -2.13      152  |   -1.84 2927 |   -0.29 1894 |  -12.40 2379 |  Hawaii
2686  Aaliyah Grant             =  -2.13      241  |   -1.80 2909 |   -0.33 1932 |  -26.64 2953 |  N.C. Central
2687  Arene Iyekekpolor         =  -2.13      110  |   -1.10 2504 |   -1.04 2563 |  -30.75 3025 |  Alcorn
2688  London Harris             =  -2.14      146  |   -1.24 2596 |   -0.90 2451 |  -17.96 2648 |  North Dakota
2689  Kristen Johnson           =  -2.14      183  |   -0.89 2353 |   -1.25 2702 |  -18.78 2686 |  Florida A&M
2690  Draya Wacker              =  -2.14      111  |   -0.27 1789 |   -1.86 2962 |  -11.58 2326 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Nevaeh Dickman            =  -2.14      377  |   -0.80 2289 |   -1.35 2755 |  -16.23 2573 |  Eastern Ill.
2692  Olivia Poulivaati         =  -2.15      251  |   -0.54 2062 |   -1.60 2884 |  -14.96 2515 |  Nevada
2693  Ava Thomas                =  -2.15      199  |   -0.53 2044 |   -1.62 2891 |  -13.48 2441 |  Quinnipiac
2694  Madisyn Moore-Nicholson   =  -2.15      158  |   -1.25 2608 |   -0.90 2449 |  -15.11 2523 |  American
2695  Gemma Wichmann            =  -2.16      208  |   -1.62 2835 |   -0.53 2131 |  -14.72 2501 |  Loyola Chicago
2696  Riley Talbert             =  -2.16      214  |   -0.50 2016 |   -1.66 2902 |  -15.56 2544 |  Kennesaw St.
2697  Gianna Nichols            =  -2.16      254  |   -0.32 1839 |   -1.83 2951 |  -16.38 2580 |  Le Moyne
2698  Delora Pricop             =  -2.16       97  |   -0.75 2247 |   -1.41 2789 |  -36.10 3078 |  Northwestern St.
2699  Alyssa Bowen              =  -2.16      143  |   -0.67 2187 |   -1.49 2826 |  -19.58 2726 |  Utah Tech
2700  Kellyn Hunter             =  -2.17       92  |   -1.32 2650 |   -0.85 2411 |  -35.49 3073 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kyera Thornsbury          =  -2.17      201  |   -0.59 2101 |   -1.58 2873 |  -12.76 2399 |  Jacksonville St.
2702  Madison Watts             =  -2.17      195  |   -1.58 2815 |   -0.59 2189 |  -24.34 2887 |  Northern Ariz.
2703  Teresa Kiewiet            =  -2.17      170  |   -1.64 2843 |   -0.54 2140 |  -15.19 2526 |  Lafayette
2704  Zala Srot                 =  -2.17      214  |   -0.82 2312 |   -1.36 2761 |   -9.63 2202 |  Fordham
2705  Jordyn Coleman            =  -2.18      113  |   -1.44 2728 |   -0.74 2333 |  -18.79 2687 |  Delaware
2706  Mecca Alexander           =  -2.18      109  |   -0.90 2367 |   -1.28 2717 |  -28.09 2982 |  Cal Poly
2707  Kamora Morgan             =  -2.18      222  |   -1.14 2530 |   -1.05 2571 |  -17.76 2640 |  Morehead St.
2708  Meja Jägerskog            =  -2.18      101  |   +0.02 1506 |   -2.20 3039 |  -12.80 2403 |  Vermont
2709  Payton Dunbar             =  -2.19      200  |   -0.47 1978 |   -1.72 2923 |  -11.66 2332 |  Providence
2710  Nisaa Muhammad            =  -2.19      101  |   -1.57 2811 |   -0.62 2217 |  -14.62 2495 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Asiah Baxter              =  -2.19      160  |   -1.28 2627 |   -0.92 2464 |  -12.65 2394 |  Ohio
2712  Falon Bedke               =  -2.20       82  |   -2.53 3080 |   +0.33 1219 |   -9.10 2171 |  Chattanooga
2713  Cadence Dykstra           =  -2.20      277  |   -2.14 3016 |   -0.06 1637 |  -14.57 2492 |  Lindenwood
2714  Ane Valle                 =  -2.20      284  |   -1.80 2910 |   -0.40 2014 |  -12.09 2363 |  FDU
2715  Kendall Dykstra           =  -2.20      166  |   -1.03 2458 |   -1.17 2657 |  -19.10 2699 |  Utah Tech
2716  Laura Vera Ramirez        =  -2.21      321  |   -1.55 2798 |   -0.66 2247 |   -9.69 2207 |  New Haven
2717  Corniya Clay              =  -2.21      184  |   -1.21 2574 |   -1.00 2533 |  -11.23 2303 |  Canisius
2718  Claire Gregwer            =  -2.21      323  |   -0.71 2216 |   -1.51 2835 |   -5.31 1878 |  Purdue Fort Wayne
2719  Emma Dasovich             =  -2.22      192  |   -1.27 2625 |   -0.94 2484 |  -25.03 2910 |  Northern Ariz.
2720  Nyodie Guerard            =  -2.22      262  |   -2.15 3021 |   -0.07 1651 |  -22.39 2821 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Mason Borcherding         =  -2.22      119  |   -1.26 2612 |   -0.96 2506 |  -11.37 2310 |  Boise St.
2722  McKayla Miller            =  -2.22      252  |   -1.21 2576 |   -1.01 2543 |  -17.68 2637 |  Lipscomb
2723  Frode Flos van der Schans =  -2.22      109  |   -1.92 2951 |   -0.30 1908 |  -18.85 2691 |  FIU
2724  Summer Henderson          =  -2.22       96  |   -1.70 2865 |   -0.52 2121 |  -20.86 2769 |  Winthrop
2725  Persais Williams          =  -2.22      182  |   -1.46 2742 |   -0.77 2351 |  -20.47 2759 |  Florida A&M
2726  Bella Edwards             =  -2.23       89  |   -0.77 2264 |   -1.46 2815 |  -22.75 2832 |  Kansas City
2727  Sophie Alexander          =  -2.23       91  |   -1.85 2929 |   -0.38 1996 |  -13.24 2427 |  Bowling Green
2728  Chasity Wilson            =  -2.24      191  |   -1.39 2703 |   -0.85 2408 |  -25.16 2920 |  UMES
2729  Claudia Marina Gonzalez   =  -2.24      218  |   -0.93 2392 |   -1.31 2736 |  -20.77 2765 |  Merrimack
2730  Mia Jordan                =  -2.25      167  |   -1.81 2914 |   -0.44 2038 |  -13.15 2424 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Lina Fimbo                =  -2.25      222  |   -1.22 2582 |   -1.03 2555 |  -19.41 2715 |  UTRGV
2732  Mariah Hardy              =  -2.25      154  |   -1.57 2810 |   -0.68 2269 |  -10.84 2276 |  Bucknell
2733  Comari Mitchell           =  -2.26      132  |   -2.49 3076 |   +0.23 1309 |  -12.32 2375 |  Hofstra
2734  Kayla Sullivan            =  -2.26       96  |   -0.72 2225 |   -1.54 2853 |  -23.72 2859 |  Kennesaw St.
2735  ALEX.CROUSE               =  -2.26      202  |   -0.79 2287 |   -1.47 2821 |  -14.41 2481 |  SFA
2736  Venla Ulander             =  -2.26      186  |   -1.63 2838 |   -0.63 2226 |  -15.11 2522 |  North Ala.
2737  Sumayah McIntosh          =  -2.27      117  |   -2.06 2992 |   -0.21 1804 |  -23.98 2872 |  Alabama A&M
2738  Sophie Chard Peloquin     =  -2.27       92  |   -0.21 1718 |   -2.06 3008 |  -26.33 2947 |  UT Martin
2739  Jakyra Jackson            =  -2.27      208  |   -0.80 2298 |   -1.46 2817 |  -24.15 2878 |  Ark.-Pine Bluff
2740  Dianna Blake              =  -2.27      169  |   -1.76 2891 |   -0.52 2113 |  -34.97 3071 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Kendal Robinson           =  -2.28      146  |   -1.20 2571 |   -1.07 2592 |  -12.12 2366 |  Wichita St.
2742  Mariah Reed-Jones         =  -2.28      139  |   -1.44 2729 |   -0.84 2402 |  -25.82 2935 |  Mississippi Val.
2743  Josefine Enander          =  -2.28      197  |   -0.83 2320 |   -1.44 2805 |  -13.27 2429 |  McNeese
2744  Hillary Offing            =  -2.28      152  |   -0.76 2258 |   -1.51 2839 |  -16.82 2602 |  Valparaiso
2745  Ryan Davis                =  -2.28      164  |   -0.95 2402 |   -1.34 2750 |  -19.36 2713 |  Queens (NC)
2746  Niveya Henley             =  -2.29      172  |   +0.05 1469 |   -2.34 3057 |  -19.56 2724 |  Saint Mary's (CA)
2747  Alexa Washington          =  -2.29      213  |   -1.29 2640 |   -1.00 2531 |   -7.97 2080 |  North Florida
2748  Miracle Akpotayobo        =  -2.29       87  |   -1.73 2882 |   -0.56 2157 |  -31.19 3030 |  Alabama A&M
2749  Kyleigh Brown             =  -2.29      326  |   -0.38 1897 |   -1.91 2976 |  -17.15 2613 |  Portland St.
2750  Rayne Durant              =  -2.29      233  |   -1.34 2661 |   -0.96 2502 |   -7.89 2074 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kyori Lloyd               =  -2.30      113  |   -1.50 2769 |   -0.79 2374 |  -23.23 2846 |  UC Riverside
2752  Kimora Fagan              =  -2.30       92  |   -0.42 1934 |   -1.88 2969 |  -22.23 2814 |  Kansas City
2753  Sophie Buzzard            =  -2.30      237  |   -1.20 2572 |   -1.10 2607 |   -5.23 1870 |  Seattle U
2754  Jaida Cameron             =  -2.30      180  |   -1.05 2471 |   -1.25 2701 |  -22.64 2829 |  UMES
2755  Dezuray McGill            =  -2.30      157  |   -1.68 2857 |   -0.62 2220 |  -12.21 2372 |  North Florida
2756  Erica Hall                =  -2.30      225  |   -0.40 1918 |   -1.91 2975 |  -12.94 2408 |  Mercyhurst
2757  Avery Simmons             =  -2.31      105  |   -0.76 2251 |   -1.55 2859 |  -14.32 2471 |  Loyola Maryland
2758  Danyelle London           =  -2.31       89  |   -1.28 2632 |   -1.03 2553 |   -9.33 2185 |  UIC
2759  Simran Williams           =  -2.32      108  |   -1.75 2889 |   -0.57 2169 |  -37.45 3085 |  Morgan St.
2760  Celina Vilcinskas         =  -2.32      172  |   -2.48 3074 |   +0.16 1389 |  -26.12 2942 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jayda Maves               =  -2.32      228  |   -1.82 2920 |   -0.50 2099 |  -16.27 2576 |  North Dakota
2762  Sille-Liis Mölder         =  -2.32      152  |   -1.56 2804 |   -0.76 2344 |  -17.90 2647 |  A&M-Corpus Christi
2763  Yazmin Edwards            =  -2.32      141  |   -2.43 3069 |   +0.11 1459 |  -10.47 2252 |  UMass Lowell
2764  Avril Smith               =  -2.33      241  |   -0.30 1816 |   -2.04 2999 |  -11.62 2328 |  Omaha
2765  Hailey Buckman            =  -2.34      325  |   -0.72 2228 |   -1.62 2890 |  -20.83 2768 |  Southeast Mo. St.
2766  Kailey Kalet              =  -2.34      172  |   -0.99 2434 |   -1.35 2757 |   -8.75 2135 |  Loyola Maryland
2767  Chloe Donnell             =  -2.34      174  |   -0.89 2357 |   -1.45 2807 |  -30.10 3019 |  Northwestern St.
2768  Caroline Eaglin           =  -2.34      175  |   -1.66 2851 |   -0.68 2265 |  -25.57 2928 |  Northern Ky.
2769  Ava Smith                 =  -2.34      204  |   -0.97 2423 |   -1.38 2772 |  -17.47 2625 |  Utah Tech
2770  Taniya Lawson             =  -2.35      187  |   -2.11 3005 |   -0.24 1836 |  -33.96 3059 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ana Conde                 =  -2.36      133  |   -0.74 2239 |   -1.62 2887 |  -25.14 2918 |  Denver
2772  Tyla Heard                =  -2.36      284  |   -1.52 2777 |   -0.84 2404 |  -15.44 2542 |  Akron
2773  Dariasia Pitts            =  -2.36      192  |   -2.52 3079 |   +0.16 1391 |  -19.17 2703 |  UNC Asheville
2774  Irene Asensio Mañosa      =  -2.36      116  |   -1.45 2739 |   -0.91 2460 |  -17.57 2635 |  Ohio
2775  Simone Lewis              =  -2.37      118  |   -1.05 2468 |   -1.32 2741 |  -19.13 2701 |  Holy Cross
2776  Tanavia Turpin            =  -2.37      303  |   -2.00 2973 |   -0.36 1970 |  -11.79 2341 |  New Haven
2777  Kate Donovan              =  -2.37      203  |   -1.45 2732 |   -0.92 2470 |   -4.65 1828 |  NJIT
2778  Haley Poser               =  -2.37      251  |   -1.24 2602 |   -1.13 2635 |  -12.09 2364 |  Lafayette
2779  Eryn McKinzie             =  -2.37      204  |   -1.08 2487 |   -1.29 2733 |  -29.20 3002 |  Southeastern La.
2780  Liz Udeze                 =  -2.38      138  |   -0.12 1629 |   -2.26 3043 |  -17.35 2619 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Sana'a Garrett            =  -2.38      183  |   -1.36 2678 |   -1.02 2549 |  -19.92 2743 |  Norfolk St.
2782  TRINITY.BUTLER            =  -2.38      163  |   -1.34 2665 |   -1.04 2567 |  -11.63 2331 |  South Carolina St.
2783  Heidi Smith               =  -2.38      317  |   -1.55 2796 |   -0.84 2401 |  -15.39 2539 |  Morehead St.
2784  Jayleen Jones             =  -2.39      201  |   -0.29 1807 |   -2.10 3015 |  -22.71 2830 |  Coppin St.
2785  Elle Snyder               =  -2.39      253  |   -2.29 3057 |   -0.10 1678 |  -12.20 2370 |  Quinnipiac
2786  Haylie Adamski            =  -2.39      272  |   -1.80 2908 |   -0.59 2191 |  -11.97 2352 |  Lafayette
2787  Jaida Helm                =  -2.40      193  |   -1.23 2592 |   -1.16 2651 |  -24.64 2898 |  Delaware St.
2788  Naima Diawara             =  -2.41      255  |   -1.19 2566 |   -1.21 2683 |   -7.34 2036 |  Detroit Mercy
2789  Iriona Gravley            =  -2.41      157  |   -0.94 2399 |   -1.47 2819 |  -24.69 2899 |  FDU
2790  Kiyla Fowler              =  -2.41      189  |   -1.07 2484 |   -1.34 2748 |  -22.41 2822 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Voldie Basana             =  -2.41      138  |   -1.83 2922 |   -0.58 2180 |  -16.84 2606 |  Providence
2792  Sydney Pettis             =  -2.42      106  |   -1.62 2831 |   -0.80 2380 |  -43.18 3116 |  Texas Southern
2793  Oliwia Pelka              =  -2.42      237  |   -0.63 2140 |   -1.78 2944 |  -18.74 2681 |  Eastern Mich.
2794  Kiara Williams            =  -2.42      191  |   -1.60 2827 |   -0.82 2388 |  -15.44 2541 |  La Salle
2795  Peyton Wohlford           =  -2.43      120  |   -1.62 2832 |   -0.81 2385 |  -20.96 2775 |  Wyoming
2796  Aretha Linger             =  -2.43      226  |   -0.95 2409 |   -1.48 2824 |  -20.06 2746 |  Presbyterian
2797  Savannah Davis            =  -2.43      305  |   +0.19 1330 |   -2.62 3091 |  -10.49 2254 |  Tennessee Tech
2798  Kaylee Ward               =  -2.43      156  |   -0.59 2107 |   -1.84 2952 |  -26.49 2948 |  Oral Roberts
2799  Sydney Piekny             =  -2.43      199  |   -0.89 2351 |   -1.55 2855 |  -18.65 2675 |  North Dakota
2800  Lily Deng Lual            =  -2.45      104  |   -1.94 2958 |   -0.50 2105 |  -36.59 3081 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Addison Melton            =  -2.45      282  |   -0.08 1588 |   -2.37 3064 |  -15.66 2548 |  Tennessee St.
2802  Carlota Rey Martinez      =  -2.46      103  |   -1.93 2955 |   -0.53 2129 |  -14.43 2485 |  Bradley
2803  Layke Fields              =  -2.46      116  |   -2.59 3089 |   +0.14 1418 |  -16.04 2559 |  Mercyhurst
2804  Taylor Swanson            =  -2.47      173  |   -1.78 2903 |   -0.68 2266 |  -19.70 2731 |  UC Riverside
2805  Tre'Miyah Berry           =  -2.47      139  |   -1.75 2888 |   -0.72 2307 |  -21.16 2781 |  UNC Asheville
2806  Madison Butcher           =  -2.47      116  |   -1.49 2762 |   -0.98 2521 |  -29.82 3013 |  Cal Poly
2807  Olivia Borsutzki          =  -2.48      240  |   -2.13 3012 |   -0.35 1954 |  -22.06 2802 |  Merrimack
2808  Kaelyn Flowers            =  -2.49      218  |   -0.55 2071 |   -1.93 2982 |  -14.88 2509 |  Kennesaw St.
2809  Tahjae Hawes              =  -2.49      141  |   -0.90 2368 |   -1.58 2869 |  -13.25 2428 |  Bethune-Cookman
2810  Raegan Starks             =  -2.49      228  |   -0.93 2384 |   -1.56 2863 |  -16.40 2582 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Ana Milanovic             =  -2.49      122  |   -1.89 2940 |   -0.61 2204 |  -13.59 2444 |  LMU (CA)
2812  Gracie Kelsey             =  -2.50      204  |   -0.08 1592 |   -2.42 3070 |  -12.95 2410 |  New Mexico
2813  Giselle Dogan             =  -2.50      132  |   -1.01 2449 |   -1.48 2825 |  -19.35 2712 |  SIUE
2814  Kailee Bransford          =  -2.50      169  |   -1.60 2823 |   -0.90 2455 |  -19.33 2709 |  Akron
2815  Isys Dunphy               =  -2.50      114  |   -1.45 2733 |   -1.05 2576 |  -22.95 2840 |  Central Conn. St.
2816  Adlee Blacklock           =  -2.52      289  |   -0.78 2278 |   -1.74 2927 |  -14.47 2490 |  San Jose St.
2817  Somah Kamara              =  -2.53      340  |   -0.60 2120 |   -1.92 2980 |  -16.54 2590 |  Tennessee St.
2818  Tove Caesar               =  -2.53      229  |   -0.93 2389 |   -1.60 2880 |  -23.94 2871 |  Houston Christian
2819  Alexis Swillis            =  -2.53      262  |   -1.37 2686 |   -1.16 2650 |  -15.54 2543 |  Nevada
2820  Dalayja Hurt-Floyd        =  -2.53      160  |   -1.94 2957 |   -0.60 2195 |  -38.84 3093 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jailyn Williams           =  -2.54      230  |   -1.74 2886 |   -0.79 2372 |   -5.82 1922 |  Ga. Southern
2822  Tyler Jones               =  -2.54      175  |   -1.02 2450 |   -1.52 2844 |  -24.27 2883 |  UT Martin
2823  Simone Pugh-Greaves       =  -2.54      100  |   -2.31 3063 |   -0.22 1816 |  -24.62 2896 |  New Haven
2824  Anja Bukvic               =  -2.54      136  |   -1.03 2455 |   -1.51 2836 |  -11.19 2298 |  Northeastern
2825  Tyra Taylor               =  -2.55      222  |   -1.39 2702 |   -1.15 2646 |  -23.35 2849 |  Ark.-Pine Bluff
2826  Teagan Colvin             =  -2.55      319  |   -1.32 2649 |   -1.23 2692 |  -18.09 2655 |  Portland St.
2827  Natalia Williams          =  -2.55      158  |   -0.29 1809 |   -2.26 3045 |  -12.14 2368 |  Indiana St.
2828  Myla Benton               =  -2.56      125  |   -0.96 2411 |   -1.60 2882 |  -10.53 2257 |  Temple
2829  Armanda Sindalawa         =  -2.56      205  |   -1.50 2771 |   -1.06 2580 |   -7.57 2052 |  UTEP
2830  Mireia Mustaros           =  -2.57      263  |   -1.19 2562 |   -1.38 2776 |  -19.51 2722 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Hana Abdel Aal            =  -2.57      149  |   -1.20 2567 |   -1.37 2770 |  -33.85 3057 |  Bellarmine
2832  Ella Meabon               =  -2.57      253  |   -1.81 2912 |   -0.77 2349 |  -11.42 2313 |  Colgate
2833  Teniesha Clarke           =  -2.59      182  |   -1.04 2464 |   -1.55 2858 |  -19.02 2698 |  Akron
2834  Selenay Tanik             =  -2.60      299  |   -0.57 2089 |   -2.03 2997 |  -21.10 2778 |  Charleston So.
2835  Iva Medugorac             =  -2.61      302  |   -1.64 2842 |   -0.97 2514 |  -21.28 2786 |  Charleston So.
2836  Peyton Olufson            =  -2.61      116  |   -0.68 2199 |   -1.93 2981 |  -10.35 2246 |  Saint Louis
2837  CC Quigley                =  -2.62       99  |   -2.16 3028 |   -0.45 2050 |  -26.02 2940 |  Lipscomb
2838  Ella Wedin                =  -2.63      163  |   -1.04 2462 |   -1.59 2877 |  -21.97 2800 |  Saint Mary's (CA)
2839  Remy Hearn                =  -2.63      194  |   -1.48 2757 |   -1.15 2642 |  -27.46 2967 |  Houston Christian
2840  Aliyah Collins            =  -2.64      270  |   -0.78 2274 |   -1.86 2958 |  -25.78 2932 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Chloe Gannon              =  -2.64      163  |   -0.97 2426 |   -1.67 2907 |  -23.71 2856 |  Southern Ind.
2842  Lakresha Edwards          =  -2.65      331  |   -1.71 2870 |   -0.94 2477 |   -5.26 1874 |  Fordham
2843  Kendal Moxey              =  -2.65      215  |   -0.77 2267 |   -1.87 2966 |  -19.42 2717 |  Le Moyne
2844  Johari Hall               =  -2.65      127  |   -0.96 2417 |   -1.68 2914 |  -20.61 2763 |  Lafayette
2845  Madison Bush-Lewis        =  -2.65      246  |   -2.57 3087 |   -0.08 1659 |  -11.47 2321 |  Winthrop
2846  Amira Ofunniyin           =  -2.65      154  |   -2.15 3022 |   -0.50 2103 |  -21.33 2787 |  Gardner-Webb
2847  Aloni Oliver              =  -2.66      126  |   -0.54 2059 |   -2.12 3018 |  -25.12 2916 |  CSU Bakersfield
2848  Praise Matthews           =  -2.66      120  |   -2.27 3053 |   -0.39 2003 |  -25.53 2926 |  Le Moyne
2849  Kayla Martin              =  -2.66      205  |   -2.14 3017 |   -0.52 2120 |  -20.35 2754 |  Gardner-Webb
2850  Maddie Vejsicky           =  -2.68      217  |   -1.44 2731 |   -1.23 2693 |  -16.81 2601 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Diamond Fields            =  -2.68      145  |   -1.48 2758 |   -1.19 2670 |  -10.78 2273 |  St. Bonaventure
2852  Mya Mayberry              =  -2.68      110  |   -1.24 2599 |   -1.44 2804 |  -19.43 2718 |  North Florida
2853  Jayla Koser               =  -2.68      227  |   -1.55 2795 |   -1.14 2638 |  -25.46 2924 |  Mount St. Mary's
2854  Keanna Coburn             =  -2.72      137  |   -1.59 2820 |   -1.12 2632 |  -29.50 3007 |  Mississippi Val.
2855  Victoria Baker            =  -2.72      306  |   -0.87 2339 |   -1.85 2954 |  -18.15 2658 |  Denver
2856  Anna Hamilton             =  -2.72      221  |   -1.48 2755 |   -1.25 2699 |  -26.57 2950 |  Northern Ky.
2857  Mireia Jurado             =  -2.73      208  |   -1.02 2452 |   -1.70 2919 |  -14.99 2518 |  Loyola Chicago
2858  Candela Garcia-Escribano  =  -2.73      265  |   -2.80 3099 |   +0.07 1498 |  -19.47 2720 |  Stetson
2859  Samari Taylor             =  -2.73      278  |   -1.01 2446 |   -1.72 2922 |  -23.86 2869 |  Coppin St.
2860  Konstantina Mantziori     =  -2.73      189  |   -1.42 2717 |   -1.31 2737 |  -18.49 2671 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Safiyah Sugapong          =  -2.74       96  |   -1.84 2928 |   -0.89 2445 |  -28.81 2996 |  Denver
2862  Kyla Cantey               =  -2.74       81  |   -1.41 2713 |   -1.33 2743 |  -27.65 2974 |  UNC Greensboro
2863  Summer Davis              =  -2.74      289  |   -1.82 2916 |   -0.92 2467 |  -23.81 2867 |  Central Mich.
2864  Ebony Taylor-Smith        =  -2.74      192  |   -0.70 2210 |   -2.04 3002 |  -24.14 2877 |  Long Beach St.
2865  Cristen Carter            =  -2.74      208  |   -2.27 3051 |   -0.48 2075 |  -22.08 2803 |  Penn St.
2866  Hannah Fields             =  -2.75      241  |   -2.05 2990 |   -0.70 2292 |  -25.00 2909 |  Houston Christian
2867  Aaliyah Smith             =  -2.76      219  |   -0.69 2207 |   -2.06 3009 |  -24.33 2885 |  Northern Ariz.
2868  Evelyn Tounkara           =  -2.76      307  |   -1.26 2611 |   -1.50 2832 |  -16.25 2575 |  Saint Mary's (CA)
2869  Anna Rodgers              =  -2.77      207  |   -1.65 2847 |   -1.12 2626 |  -29.36 3005 |  Bellarmine
2870  Merit Innocent            =  -2.77      266  |   -0.28 1795 |   -2.49 3077 |  -25.88 2937 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Avary Brewer              =  -2.78       92  |   -1.81 2913 |   -0.97 2516 |  -30.99 3029 |  Samford
2872  Sophia Georgiades         =  -2.78      284  |   -1.66 2849 |   -1.12 2633 |  -10.57 2264 |  Boston U.
2873  Maren McKenna             =  -2.78       97  |   -1.72 2875 |   -1.06 2582 |  -20.57 2762 |  Utah Valley
2874  Dallas Pierce             =  -2.79       98  |   -1.56 2807 |   -1.23 2690 |  -30.83 3027 |  Delaware St.
2875  Olivia Alvarez            =  -2.79      358  |   -1.63 2840 |   -1.16 2653 |  -11.56 2324 |  Maine
2876  Kristen Kelly             =  -2.79      284  |   -2.00 2974 |   -0.79 2369 |  -20.82 2767 |  Merrimack
2877  Laura Martinez            =  -2.79      206  |   -0.42 1939 |   -2.37 3063 |  -22.17 2811 |  McNeese
2878  Rylan Buschell            =  -2.80      224  |   -2.44 3070 |   -0.36 1967 |  -27.44 2966 |  Central Mich.
2879  Avery Blue                =  -2.82      113  |   -2.08 2997 |   -0.74 2324 |  -36.21 3079 |  Wagner
2880  Jada Bates                =  -2.82      212  |   -1.36 2682 |   -1.46 2813 |  -18.89 2693 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Chloe Sisco               =  -2.83      165  |   -1.89 2941 |   -0.94 2481 |  -27.59 2972 |  Chicago St.
2882  Nseije Ortiz              =  -2.84      201  |   -1.64 2844 |   -1.20 2672 |  -18.89 2694 |  CSU Bakersfield
2883  Eli Clark                 =  -2.85      259  |   -1.10 2506 |   -1.75 2931 |  -17.96 2649 |  Le Moyne
2884  Yasmyn Palmer             =  -2.85      221  |   -1.34 2659 |   -1.52 2842 |  -24.42 2889 |  Ark.-Pine Bluff
2885  Mikayla Taborn            =  -2.85      130  |   -1.88 2938 |   -0.98 2518 |  -22.87 2837 |  Campbell
2886  Kambili Nelson            =  -2.86      115  |   -1.57 2812 |   -1.29 2724 |  -29.92 3015 |  Mississippi Val.
2887  Katarina Veljovic         =  -2.86      216  |   -1.53 2783 |   -1.33 2746 |  -27.41 2964 |  Niagara
2888  Jasmine Felton            =  -2.87      334  |   -0.77 2263 |   -2.10 3014 |  -15.15 2525 |  Campbell
2889  Emerson Thompson          =  -2.87      215  |   -1.01 2444 |   -1.86 2961 |  -18.66 2676 |  Campbell
2890  LeAire Nicks              =  -2.88      125  |   -2.14 3019 |   -0.73 2314 |  -25.68 2929 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Demya Porter              =  -2.88      168  |   -1.82 2917 |   -1.06 2578 |  -34.23 3064 |  Southern U.
2892  Morgan Boyd               =  -2.88      151  |   -0.37 1876 |   -2.51 3079 |  -24.80 2904 |  McNeese
2893  Sydney Postell            =  -2.88       93  |   -1.23 2590 |   -1.65 2896 |  -34.11 3062 |  Le Moyne
2894  Noemi Arvai               =  -2.89      256  |   -1.72 2874 |   -1.17 2659 |  -23.45 2850 |  Long Beach St.
2895  Abby Price                =  -2.90      199  |   -2.01 2975 |   -0.89 2441 |  -18.63 2674 |  Maine
2896  Dasia Hyams               =  -2.90      284  |   -1.14 2534 |   -1.76 2937 |  -23.49 2851 |  Houston Christian
2897  ADENA.WEBSTER             =  -2.90      335  |   -1.35 2676 |   -1.54 2854 |  -11.84 2345 |  South Carolina St.
2898  Maria Kealy               =  -2.90      170  |   -0.59 2102 |   -2.32 3056 |  -16.47 2584 |  Quinnipiac
2899  Payton Miller             =  -2.91      235  |   -1.59 2819 |   -1.32 2742 |  -25.75 2931 |  Northwestern St.
2900  Ebere Egbirika            =  -2.91      165  |   -1.27 2622 |   -1.64 2895 |  -27.63 2973 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Princess Anderson         =  -2.92      291  |   -1.86 2935 |   -1.06 2579 |  -22.13 2805 |  Grambling
2902  Kalise Hill               =  -2.94      255  |   -0.49 2006 |   -2.45 3071 |  -23.56 2852 |  UMES
2903  Lauren Nelson             =  -2.94      125  |   -1.27 2619 |   -1.67 2905 |  -35.42 3072 |  Alcorn
2904  Janiya Murphy             =  -2.94      132  |   -1.92 2952 |   -1.02 2546 |  -33.79 3056 |  Prairie View
2905  Stella Allison            =  -2.94      222  |   -2.14 3015 |   -0.81 2383 |  -28.51 2988 |  Northwestern St.
2906  Paris Locke               =  -2.96      200  |   -1.57 2813 |   -1.39 2777 |  -20.15 2749 |  N.C. A&T
2907  Lea Nadolny               =  -2.96      227  |   -2.65 3093 |   -0.31 1911 |  -16.17 2569 |  ULM
2908  Tacko Sy                  =  -2.97      114  |   -1.69 2858 |   -1.28 2721 |  -39.90 3099 |  Bellarmine
2909  Anaja Hall                =  -2.97      117  |   -2.11 3004 |   -0.86 2422 |  -47.38 3127 |  Southern U.
2910  Laia Monclova             =  -2.97      321  |   -1.39 2696 |   -1.59 2875 |  -18.25 2663 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Favour Anyaele            =  -2.98      182  |   -2.53 3081 |   -0.45 2046 |  -23.10 2842 |  Stetson
2912  JADORE.HAYES.HAYES        =  -2.98      186  |   -1.10 2505 |   -1.88 2968 |  -15.38 2538 |  South Carolina St.
2913  Mercy Lasu                =  -2.98      110  |   -2.00 2972 |   -0.98 2519 |  -38.31 3089 |  Morgan St.
2914  Deniya Thornton           =  -2.98      188  |   -2.21 3039 |   -0.77 2356 |  -36.80 3083 |  Southern U.
2915  Solene Jackson            =  -2.98      119  |   -2.34 3065 |   -0.64 2231 |  -22.19 2812 |  Jacksonville St.
2916  Annika Corcoran           =  -2.98      151  |   -1.95 2960 |   -1.03 2561 |  -12.14 2369 |  Cleveland St.
2917  Camryn Golston            =  -2.99      231  |   +0.06 1465 |   -3.04 3119 |  -16.64 2597 |  South Alabama
2918  Allia von Schlegell       =  -2.99      313  |   -1.29 2634 |   -1.71 2921 |  -13.80 2449 |  Valparaiso
2919  Kayten Donley             =  -3.00      347  |   -0.97 2425 |   -2.02 2995 |  -21.19 2782 |  Oral Roberts
2920  Elena Bertrand            =  -3.00      153  |   -2.14 3018 |   -0.85 2413 |  -21.23 2785 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Grace Okih                =  -3.00      122  |   -0.98 2428 |   -2.02 2992 |  -29.10 2999 |  Wright St.
2922  Nikki Stanic              =  -3.01      162  |   -1.49 2761 |   -1.52 2840 |  -25.14 2917 |  Houston Christian
2923  Karrell Greene            =  -3.02       82  |   -1.40 2708 |   -1.62 2889 |  -35.69 3076 |  Alabama St.
2924  Sara Basaran              =  -3.04      246  |   -1.15 2537 |   -1.89 2972 |  -27.33 2962 |  Northern Ky.
2925  Corynne Hauser            =  -3.05      156  |   -0.85 2326 |   -2.20 3034 |  -18.66 2677 |  Kent St.
2926  Erin Maguire              =  -3.05      149  |   -1.51 2773 |   -1.53 2850 |  -25.81 2933 |  UTRGV
2927  Nahia Esnaola             =  -3.05      152  |   -1.38 2695 |   -1.66 2903 |  -33.33 3053 |  Wagner
2928  Sydney Huskey             =  -3.05       83  |   -1.39 2697 |   -1.67 2904 |  -41.32 3106 |  LIU
2929  Talia Zurinskas           =  -3.06       93  |   -1.37 2683 |   -1.69 2917 |  -26.59 2951 |  Lafayette
2930  Daniella Matus            =  -3.07      130  |   -1.12 2517 |   -1.94 2985 |  -20.51 2760 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Aaliyah Youngblood        =  -3.08      310  |   -0.59 2111 |   -2.48 3075 |   -4.47 1813 |  Indiana St.
2932  Tocarra Johnson           =  -3.08      105  |   -2.02 2978 |   -1.06 2584 |  -22.24 2815 |  Winthrop
2933  Kati Ollilainen           =  -3.09      275  |   -2.26 3047 |   -0.83 2395 |  -16.38 2579 |  Wyoming
2934  Ella Pelletier            =  -3.09      268  |   -0.89 2347 |   -2.20 3037 |  -21.03 2776 |  Stonehill
2935  Leah Bullard              =  -3.09      127  |   -2.10 3001 |   -0.99 2525 |  -30.84 3028 |  Northern Ariz.
2936  Phoena Dadson             =  -3.09      111  |   -1.82 2915 |   -1.28 2716 |  -35.68 3075 |  Stonehill
2937  Valentina Vrcan           =  -3.09      245  |   -1.25 2604 |   -1.85 2953 |  -14.67 2497 |  Central Conn. St.
2938  Jailynn Clayton           =  -3.10      265  |   -2.27 3050 |   -0.83 2400 |  -23.20 2845 |  UMES
2939  Lauren Walker             =  -3.10      119  |   -1.69 2863 |   -1.41 2790 |  -28.63 2992 |  UNI
2940  Nicole Willardson         =  -3.10      179  |   -1.56 2801 |   -1.55 2857 |   -9.24 2179 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kenadi Banks              =  -3.12      137  |   -1.20 2573 |   -1.92 2979 |  -42.01 3113 |  N.C. Central
2942  Janessa Williams          =  -3.12      321  |   -1.67 2854 |   -1.45 2812 |  -14.95 2514 |  LIU
2943  Dejah Morris              =  -3.13      165  |   -1.62 2834 |   -1.51 2834 |  -41.81 3111 |  Texas Southern
2944  Jade Campbell             =  -3.13      130  |   -1.68 2855 |   -1.45 2811 |  -36.64 3082 |  Niagara
2945  Amber Howard              =  -3.13      187  |   -1.46 2747 |   -1.67 2909 |  -25.14 2919 |  Coppin St.
2946  Hedda Hakanson            =  -3.14      121  |   -2.12 3009 |   -1.01 2545 |  -14.64 2496 |  UMass Lowell
2947  Jade Hamilton-Gill        =  -3.15      143  |   -1.47 2752 |   -1.67 2908 |  -34.82 3069 |  Chicago St.
2948  Asha Walker               =  -3.15      101  |   -2.12 3007 |   -1.03 2556 |  -30.83 3026 |  A&M-Corpus Christi
2949  Sophia Priestley          =  -3.15      155  |   -2.09 2999 |   -1.06 2586 |  -31.87 3039 |  Wagner
2950  Maddy Tauro               =  -3.15       85  |   -2.04 2989 |   -1.11 2618 |  -45.51 3122 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Avery Kelley              =  -3.15      319  |   -1.26 2610 |   -1.89 2973 |  -19.66 2729 |  Evansville
2952  Alecia Doyle              =  -3.16      216  |   -1.90 2946 |   -1.26 2707 |  -11.87 2347 |  NIU
2953  Ruzgar Christina Boyle    =  -3.16      113  |   -1.91 2947 |   -1.25 2705 |  -20.91 2772 |  Manhattan
2954  Aliza Murray              =  -3.16      152  |   -2.57 3086 |   -0.59 2187 |  -29.92 3014 |  UMES
2955  Lenora Nkangwen           =  -3.16      155  |   -1.80 2907 |   -1.36 2764 |  -31.60 3035 |  Mount St. Mary's
2956  Megan Sias                =  -3.16      185  |   -0.64 2148 |   -2.52 3081 |  -27.26 2959 |  Stonehill
2957  Amaya Shaw                =  -3.18      192  |   -1.95 2961 |   -1.22 2687 |  -22.57 2828 |  UNC Asheville
2958  Taylor Donaldson          =  -3.19      212  |   -1.43 2720 |   -1.76 2936 |  -19.78 2736 |  Wyoming
2959  Raven LeXander            =  -3.19      149  |   -2.47 3073 |   -0.71 2303 |  -24.53 2891 |  Stetson
2960  Jamie Kent                =  -3.19      284  |   -1.06 2478 |   -2.13 3022 |  -21.54 2794 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Amy Pateman               =  -3.20       98  |   -1.59 2821 |   -1.60 2883 |  -30.46 3024 |  UC Riverside
2962  Olivia Hilliard           =  -3.20      154  |   -1.16 2546 |   -2.04 3000 |  -16.63 2596 |  East Carolina
2963  CHASE.THOMAS              =  -3.20      348  |   -2.11 3003 |   -1.09 2602 |  -10.59 2265 |  South Carolina St.
2964  Reese Roggenburk          =  -3.20      202  |   -2.03 2982 |   -1.17 2660 |  -24.72 2901 |  Stonehill
2965  Jamaria Freeman           =  -3.21      262  |   -2.28 3056 |   -0.92 2466 |  -18.68 2679 |  UNC Asheville
2966  Sophia Zufelt             =  -3.21      201  |   -1.31 2646 |   -1.90 2974 |  -20.54 2761 |  Utah Tech
2967  Kaylynn Janes             =  -3.22      146  |   -2.60 3090 |   -0.62 2219 |  -27.07 2956 |  UNI
2968  Lena Most                 =  -3.24       87  |   -0.75 2248 |   -2.48 3074 |  -38.44 3090 |  Cal Poly
2969  Michaela Bogans           =  -3.25      264  |   -2.93 3104 |   -0.31 1921 |  -37.48 3086 |  Texas Southern
2970  Kara Bartels              =  -3.25      215  |   -2.55 3082 |   -0.70 2291 |  -28.21 2983 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Grace Lanier              =  -3.25      296  |   -0.96 2412 |   -2.29 3049 |  -22.15 2810 |  Georgia St.
2972  Marley Jeffers            =  -3.25      216  |   -2.86 3101 |   -0.39 2004 |  -28.68 2993 |  UMES
2973  Gabrielle Edo             =  -3.26      191  |   -1.80 2905 |   -1.47 2822 |  -34.18 3063 |  LSU New Orleans
2974  Laila Hankerson           =  -3.27      191  |   -1.90 2943 |   -1.37 2769 |  -16.90 2608 |  Colgate
2975  Mariam Alowonle           =  -3.27      123  |   -2.13 3011 |   -1.14 2640 |  -38.15 3088 |  Grambling
2976  Telynn Lee-Rose           =  -3.29      259  |   -1.85 2933 |   -1.44 2802 |  -26.10 2941 |  Mississippi Val.
2977  Lucia Chico Fernandez     =  -3.31      102  |   -1.39 2704 |   -1.91 2978 |  -39.33 3097 |  Long Beach St.
2978  Tajenae Gooden            =  -3.31      238  |   -0.39 1902 |   -2.92 3114 |  -34.53 3065 |  LSU New Orleans
2979  Cadence Johnson           =  -3.33      147  |   -1.78 2898 |   -1.55 2860 |  -19.85 2740 |  UAlbany
2980  Lihi Azouri               =  -3.34      183  |   -1.14 2535 |   -2.20 3035 |  -21.53 2793 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Katie Leonard             =  -3.35      223  |   -1.60 2824 |   -1.75 2932 |  -14.20 2463 |  Cornell
2982  Janae Tyler               =  -3.35      105  |   -1.97 2967 |   -1.38 2774 |  -35.93 3077 |  Kent St.
2983  Faye Williams             =  -3.35      208  |   -2.06 2993 |   -1.29 2731 |  -28.58 2990 |  Southeast Mo. St.
2984  Krystal Haddock           =  -3.35      227  |   -2.14 3013 |   -1.21 2684 |  -22.35 2818 |  Presbyterian
2985  Annarose Tyre             =  -3.35      290  |   -0.54 2052 |   -2.81 3105 |  -17.54 2631 |  West Florida
2986  Marianah Achol            =  -3.35      226  |   -2.20 3037 |   -1.15 2644 |  -40.12 3100 |  Texas Southern
2987  Jah'Nae Stevens           =  -3.36      107  |   -1.07 2481 |   -2.30 3051 |  -28.01 2980 |  Central Conn. St.
2988  Avari Berry               =  -3.37      356  |   -1.07 2485 |   -2.29 3050 |  -16.16 2568 |  McNeese
2989  Jadaya Branch             =  -3.38      248  |   -0.77 2261 |   -2.61 3087 |  -29.69 3011 |  LSU New Orleans
2990  Shaniyah McCarthy         =  -3.38      152  |   -0.86 2330 |   -2.52 3080 |  -27.68 2975 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Mahogany Cottingham       =  -3.38      178  |   -3.80 3127 |   +0.42 1136 |  -27.83 2977 |  Delaware St.
2992  Julieta Ceja              =  -3.39      318  |   -2.95 3105 |   -0.43 2033 |  -14.75 2503 |  South Alabama
2993  Neta Mayshar              =  -3.40      111  |   -1.66 2850 |   -1.74 2928 |  -18.76 2683 |  Vermont
2994  Shania Nichols            =  -3.41      182  |   -1.54 2787 |   -1.87 2963 |  -18.68 2678 |  Kennesaw St.
2995  Marina Artero             =  -3.42      336  |   -2.22 3042 |   -1.20 2671 |  -19.71 2732 |  Evansville
2996  Triniti Ralston           =  -3.44      184  |   -2.26 3049 |   -1.18 2664 |  -34.61 3067 |  Bellarmine
2997  Layla Mapp                =  -3.45      102  |   -1.50 2766 |   -1.96 2986 |  -40.36 3101 |  Wagner
2998  Kate Allard               =  -3.46      316  |   -0.72 2230 |   -2.73 3102 |  -11.13 2293 |  Boston U.
2999  Breana Delaney            =  -3.46      215  |   -1.74 2883 |   -1.73 2925 |  -24.79 2903 |  Stonehill
3000  Taziya Harris             =  -3.46      140  |   -1.17 2548 |   -2.30 3052 |  -28.60 2991 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Karmen McDuffie           =  -3.50       92  |   -1.64 2845 |   -1.85 2956 |  -41.55 3108 |  Mount St. Mary's
3002  Maya McCorkle             =  -3.52      265  |   -3.03 3110 |   -0.48 2083 |  -24.56 2893 |  Delaware St.
3003  Makayla Legette           =  -3.53      249  |   -1.96 2964 |   -1.57 2864 |  -21.14 2780 |  Gardner-Webb
3004  Talia Harris              =  -3.54      211  |   -2.01 2976 |   -1.52 2845 |  -23.73 2860 |  Kent St.
3005  Danaeja Romero- Ah Sam    =  -3.54      258  |   -1.85 2931 |   -1.68 2915 |  -26.89 2954 |  Georgia St.
3006  Dessirae Ulmer            =  -3.54       97  |   -1.52 2776 |   -2.02 2993 |  -41.67 3109 |  Cal Poly
3007  Lillian Merow             =  -3.55      103  |   -0.68 2198 |   -2.87 3112 |  -46.26 3124 |  Southeastern La.
3008  Vanessa Wimberly          =  -3.55      223  |   -1.77 2896 |   -1.78 2942 |  -22.39 2820 |  Alabama A&M
3009  Asia Wilson               =  -3.56      305  |   -1.37 2685 |   -2.19 3033 |  -13.33 2431 |  Buffalo
3010  Sidney Skrobot            =  -3.56      124  |   -3.16 3116 |   -0.40 2006 |  -27.53 2969 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Asia Keels                =  -3.56      172  |   -2.28 3055 |   -1.28 2719 |  -23.92 2870 |  Norfolk St.
3012  Jordan Brooks             =  -3.56      158  |   -1.96 2965 |   -1.60 2881 |  -25.99 2939 |  Gardner-Webb
3013  Zoe Newland               =  -3.57      282  |   -1.71 2866 |   -1.86 2959 |  -24.17 2879 |  Southeast Mo. St.
3014  Nicora Patrick            =  -3.58      135  |   -1.93 2956 |   -1.65 2897 |  -23.13 2844 |  Central Conn. St.
3015  Erin Henry                =  -3.61      232  |   -2.25 3046 |   -1.35 2758 |  -18.46 2670 |  ULM
3016  Joy Osigwe                =  -3.61      126  |   -1.22 2583 |   -2.39 3068 |  -25.08 2914 |  Fordham
3017  Sophie Locatelli          =  -3.61      287  |   -3.06 3112 |   -0.56 2158 |  -19.67 2730 |  Stetson
3018  Clara Glad                =  -3.61      356  |   -1.96 2966 |   -1.65 2900 |  -19.58 2725 |  Eastern Ill.
3019  Briana Young              =  -3.62      181  |   -2.20 3036 |   -1.42 2795 |  -18.21 2661 |  Buffalo
3020  Kailyn Berry              =  -3.62      213  |   -1.56 2805 |   -2.06 3007 |  -27.15 2957 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Kennedy Coles             =  -3.62      188  |   -1.90 2944 |   -1.73 2926 |  -28.44 2984 |  Niagara
3022  Aaliyah Baldwin           =  -3.63      253  |   -2.04 2987 |   -1.58 2872 |  -24.64 2897 |  Georgia St.
3023  Taryn Thompson            =  -3.63      143  |   -2.34 3066 |   -1.29 2732 |  -27.48 2968 |  Gardner-Webb
3024  Alana Shields             =  -3.63      120  |   -0.98 2427 |   -2.65 3094 |  -41.80 3110 |  Prairie View
3025  Natalie Huff              =  -3.64      244  |   -0.92 2381 |   -2.71 3101 |  -28.56 2989 |  Southeastern La.
3026  Delaney Cooper            =  -3.65      162  |   -2.04 2988 |   -1.61 2885 |  -30.25 3020 |  Coppin St.
3027  Gianna Ericksen           =  -3.66      203  |   -2.25 3045 |   -1.41 2791 |  -35.54 3074 |  LSU New Orleans
3028  Keelie Kronberger         =  -3.67      231  |   -1.39 2700 |   -2.27 3046 |  -24.95 2907 |  Oral Roberts
3029  Yar Manyiel               =  -3.69      134  |   -2.73 3094 |   -0.96 2500 |  -31.96 3042 |  Southeast Mo. St.
3030  Jordan Jackson            =  -3.70      275  |   -1.04 2461 |   -2.67 3096 |  -25.03 2911 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Gabby Sweeney             =  -3.73      174  |   -2.79 3098 |   -0.94 2485 |  -15.56 2545 |  Rider
3032  Rosie Akot                =  -3.75      138  |   -3.06 3111 |   -0.69 2285 |  -34.61 3068 |  Long Beach St.
3033  Indiya Bowen              =  -3.75      281  |   -1.63 2837 |   -2.12 3020 |  -24.70 2900 |  Ark.-Pine Bluff
3034  Jada Landers              =  -3.77      187  |   -2.61 3091 |   -1.16 2647 |  -38.57 3092 |  Texas Southern
3035  Blessing Teamer           =  -3.77      131  |   -2.30 3061 |   -1.47 2820 |  -29.37 3006 |  Little Rock
3036  Izabella Asp              =  -3.78      150  |   -1.33 2655 |   -2.45 3072 |  -16.16 2567 |  UMass Lowell
3037  Molly Masingale           =  -3.79      287  |   -2.17 3029 |   -1.62 2892 |  -14.10 2460 |  Wofford
3038  Mackenzie Joseph          =  -3.82      116  |   -2.55 3083 |   -1.26 2710 |  -42.95 3115 |  LSU New Orleans
3039  Maja Dilen                =  -3.82      172  |   -1.72 2878 |   -2.09 3013 |  -26.12 2943 |  Wright St.
3040  Mia Smith                 =  -3.85      136  |   -1.50 2770 |   -2.34 3059 |  -32.29 3047 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Bailey Burns              =  -3.86      190  |   -2.57 3088 |   -1.29 2728 |  -43.79 3117 |  Texas Southern
3042  Bray'ana Miles            =  -3.86      367  |   -2.21 3041 |   -1.65 2898 |  -23.60 2853 |  Coppin St.
3043  Laura Ring                =  -3.87      198  |   -1.32 2651 |   -2.55 3084 |  -16.05 2561 |  Manhattan
3044  Leigha Acoff              =  -3.89      158  |   -2.02 2979 |   -1.88 2967 |  -38.49 3091 |  Bellarmine
3045  Noelle Hubert             =  -3.90      278  |   -2.16 3027 |   -1.74 2929 |  -28.70 2994 |  Northern Ky.
3046  Niah Rhodes               =  -3.90      243  |   -0.35 1863 |   -3.55 3129 |  -22.02 2801 |  Florida A&M
3047  Jazlyn Johnson            =  -3.91       84  |   -1.71 2868 |   -2.20 3036 |  -50.03 3130 |  Alcorn
3048  Gaia Castelli             =  -3.92      245  |   -1.78 2899 |   -2.14 3025 |  -29.64 3010 |  Northern Ky.
3049  Payton Futch              =  -3.93      188  |   -2.27 3054 |   -1.66 2901 |  -23.60 2854 |  Little Rock
3050  Sophia Ross               =  -3.95      107  |   -2.45 3071 |   -1.50 2830 |  -32.21 3044 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Mihjae Hayes              =  -3.96      353  |   -1.60 2826 |   -2.36 3061 |  -27.42 2965 |  Morgan St.
3052  Kayla Lindsey             =  -3.97      214  |   -2.75 3096 |   -1.21 2681 |  -20.16 2750 |  ULM
3053  Madison Holden            =  -3.97      287  |   -1.16 2545 |   -2.81 3104 |  -22.14 2808 |  Grambling
3054  Alana Powell              =  -3.97      289  |   -1.88 2939 |   -2.08 3011 |  -25.05 2912 |  Mount St. Mary's
3055  Nina Višnjevac            =  -3.97      181  |   -0.59 2112 |   -3.38 3127 |  -22.13 2804 |  American
3056  Chrishunti Walker         =  -3.99       89  |   -2.08 2996 |   -1.91 2977 |  -49.18 3129 |  Alcorn
3057  Eva Andrews               =  -4.00      249  |   -1.84 2926 |   -2.16 3029 |  -26.21 2946 |  Mount St. Mary's
3058  Nihoa Dunn                =  -4.01      268  |   -1.05 2472 |   -2.95 3115 |  -21.93 2799 |  Portland St.
3059  DeAvion Wilson            =  -4.03      304  |   -1.41 2714 |   -2.61 3088 |  -36.37 3080 |  Texas Southern
3060  Zainab Olalekan           =  -4.04      143  |   -1.56 2800 |   -2.48 3073 |  -19.41 2716 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Ahmani Klabunde           =  -4.05      199  |   -1.35 2668 |   -2.70 3099 |  -21.74 2798 |  Queens (NC)
3062  Natalie Barnes            =  -4.05      197  |   -1.92 2954 |   -2.13 3021 |  -24.10 2875 |  Samford
3063  Jayden Scott              =  -4.05      349  |   -1.43 2724 |   -2.62 3090 |  -20.26 2752 |  Evansville
3064  Lamaria Estridge          =  -4.07      213  |   -1.22 2580 |   -2.85 3110 |  -26.12 2944 |  Saint Peter's
3065  Sarah Hurley              =  -4.07      188  |   -1.11 2513 |   -2.96 3116 |  -15.28 2533 |  Cleveland St.
3066  Rylee Sagester            =  -4.08      251  |   -0.89 2348 |   -3.19 3125 |  -22.14 2807 |  Wright St.
3067  Janai Jordan              =  -4.10      217  |   -2.25 3044 |   -1.85 2957 |  -22.47 2824 |  West Florida
3068  Aunyai' Deere             =  -4.12      248  |   -2.03 2985 |   -2.09 3012 |  -27.31 2961 |  Chicago St.
3069  LaNicia Parker            =  -4.13      266  |   -2.09 3000 |   -2.04 3001 |  -21.55 2795 |  UNC Asheville
3070  Chloe Crawford            =  -4.13      164  |   -1.97 2969 |   -2.16 3028 |  -41.23 3105 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Jacque Giron              =  -4.17      118  |   -2.56 3085 |   -1.61 2886 |  -45.33 3121 |  Prairie View
3072  Amanda Baumgarte          =  -4.19      269  |   -2.31 3062 |   -1.87 2965 |  -13.90 2452 |  Manhattan
3073  Genesis Schneeberg        =  -4.20      215  |   -2.03 2981 |   -2.17 3031 |  -23.12 2843 |  Campbell
3074  Zara Sestan               =  -4.20      342  |   -3.41 3122 |   -0.79 2370 |  -25.30 2922 |  Charleston So.
3075  Jada Johnson              =  -4.24       93  |   -0.61 2124 |   -3.62 3130 |  -47.04 3126 |  Wagner
3076  Zaria Hurston             =  -4.26      214  |   -3.02 3109 |   -1.24 2698 |  -41.33 3107 |  Southern U.
3077  Ja'la Douglas             =  -4.27      231  |   -1.78 2902 |   -2.49 3076 |  -30.30 3021 |  Mississippi Val.
3078  Dzenifera Rieksta         =  -4.28      216  |   -2.15 3025 |   -2.13 3023 |  -33.28 3052 |  Northern Ky.
3079  Sierra Chambers           =  -4.32      279  |   -2.27 3052 |   -2.05 3003 |  -17.80 2643 |  Nevada
3080  Skye Pepp                 =  -4.32      289  |   -2.93 3103 |   -1.39 2779 |  -25.81 2934 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Janna Dauer               =  -4.37      115  |   -2.33 3064 |   -2.03 2998 |  -44.57 3119 |  Wagner
3082  Joi Williams              =  -4.40      256  |   -3.31 3121 |   -1.09 2603 |  -25.27 2921 |  Merrimack
3083  Jahzara Leamon            =  -4.42      112  |   -2.18 3031 |   -2.24 3042 |  -48.26 3128 |  Morgan St.
3084  Jailenn Green             =  -4.42      216  |   -1.82 2918 |   -2.60 3086 |  -31.90 3040 |  Central Mich.
3085  Keona McGee               =  -4.44      280  |   -1.61 2829 |   -2.83 3106 |  -28.49 2987 |  Chicago St.
3086  Sydnei Marshall           =  -4.46      271  |   -1.77 2893 |   -2.69 3098 |  -30.02 3018 |  Mississippi Val.
3087  Kaylie Carr               =  -4.46      154  |   -2.47 3072 |   -1.99 2990 |  -38.99 3095 |  Prairie View
3088  Alivia Landy              =  -4.48      216  |   -3.87 3129 |   -0.61 2210 |  -32.80 3051 |  Wagner
3089  Mazzy O'Brien             =  -4.49      189  |   -3.10 3114 |   -1.39 2780 |  -31.40 3032 |  Chicago St.
3090  Dacarra Ward              =  -4.51      250  |   -1.97 2968 |   -2.54 3083 |  -27.54 2970 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Micah Cooper              =  -4.52      239  |   -1.24 2595 |   -3.28 3126 |  -32.76 3050 |  Southeastern La.
3092  Abigail Shoff             =  -4.53      280  |   -2.37 3067 |   -2.16 3027 |  -21.22 2784 |  Saint Mary's (CA)
3093  Destinie Gordon           =  -4.53      276  |   -1.56 2806 |   -2.96 3117 |  -32.24 3045 |  LSU New Orleans
3094  Jayla Cornelius           =  -4.55      258  |   -2.19 3035 |   -2.36 3060 |  -41.95 3112 |  Texas Southern
3095  Violeta Rojas             =  -4.56      227  |   -2.89 3102 |   -1.68 2910 |  -31.51 3034 |  Niagara
3096  Coumba Keita              =  -4.58      153  |   -3.18 3117 |   -1.40 2785 |  -42.45 3114 |  Bellarmine
3097  Taylor Crawford           =  -4.59      110  |   -1.72 2873 |   -2.88 3113 |  -41.14 3104 |  Mississippi Val.
3098  Shiriah Harris            =  -4.62      157  |   -2.73 3095 |   -1.89 2970 |  -29.98 3017 |  Gardner-Webb
3099  Jillian Dingler           =  -4.65      342  |   -3.21 3118 |   -1.44 2803 |  -16.95 2609 |  Central Conn. St.
3100  Iva Cholakoska            =  -4.67      226  |   -2.30 3059 |   -2.37 3062 |  -32.26 3046 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ixana Winters             =  -4.68      320  |   -2.30 3060 |   -2.38 3065 |  -27.28 2960 |  Mississippi Val.
3102  Kayce Hyman               =  -4.72      204  |   -2.78 3097 |   -1.94 2983 |  -37.53 3087 |  Bellarmine
3103  Kaiden Kreinhagen         =  -4.74      362  |   -2.12 3008 |   -2.62 3089 |  -20.87 2770 |  Evansville
3104  Jada Morgan               =  -4.77      117  |   -2.64 3092 |   -2.12 3019 |  -45.97 3123 |  Alcorn
3105  Alyssa Febres             =  -4.78      218  |   -2.15 3024 |   -2.63 3092 |  -26.93 2955 |  Presbyterian
3106  Courtney Swider           =  -4.79      176  |   -2.26 3048 |   -2.52 3082 |  -25.74 2930 |  Wofford
3107  Lauren Cummings           =  -4.79      215  |   -2.15 3023 |   -2.64 3093 |  -33.97 3060 |  Charleston So.
3108  Becca Milon               =  -4.79      201  |   -2.13 3010 |   -2.67 3097 |  -33.91 3058 |  Northwestern St.
3109  Shrouq Amer               =  -4.88      332  |   -2.50 3078 |   -2.38 3066 |  -34.09 3061 |  N.C. Central
3110  Skylah Kemp               =  -4.89      223  |   -1.81 2911 |   -3.08 3121 |  -32.05 3043 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Alisha Nunley             =  -4.91      197  |   -3.51 3124 |   -1.40 2788 |  -43.93 3118 |  Southern U.
3112  Agatha Agba               =  -4.98      170  |   -2.19 3032 |   -2.80 3103 |  -38.87 3094 |  Wagner
3113  Valentina Saric           =  -5.04      258  |   -3.62 3125 |   -1.42 2798 |  -29.18 3001 |  Mount St. Mary's
3114  Sami Mancini              =  -5.05      215  |   -2.21 3040 |   -2.84 3107 |  -32.30 3048 |  Utah St.
3115  Jalyn Moore               =  -5.05      300  |   -2.48 3075 |   -2.57 3085 |  -27.58 2971 |  Niagara
3116  Rhian Comery              =  -5.09      283  |   -1.37 2687 |   -3.72 3131 |  -33.56 3054 |  LSU New Orleans
3117  Saray White               =  -5.17      153  |   -2.08 2998 |   -3.09 3122 |  -27.92 2979 |  CSUN
3118  Sophia Edwin              =  -5.21      309  |   -2.56 3084 |   -2.66 3095 |  -31.94 3041 |  LSU New Orleans
3119  Kenya Ramsey              =  -5.29      114  |   -3.07 3113 |   -2.22 3040 |  -55.71 3131 |  Morgan St.
3120  Bryana Block              =  -5.34      325  |   -3.29 3120 |   -2.05 3005 |  -28.70 2995 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Sierra Patricio           =  -5.56      253  |   -2.85 3100 |   -2.71 3100 |  -29.97 3016 |  Saint Peter's
3122  Mia Carter                =  -5.72      234  |   -3.46 3123 |   -2.26 3044 |  -32.37 3049 |  Chicago St.
3123  Sofia Ekh                 =  -5.82      359  |   -2.97 3107 |   -2.85 3109 |  -28.47 2986 |  Charleston So.
3124  Jisca Bila                =  -6.04      193  |   -2.96 3106 |   -3.08 3120 |  -40.60 3103 |  Niagara
3125  Chardae Rumph             =  -6.09      161  |   -3.11 3115 |   -2.98 3118 |  -46.99 3125 |  Morgan St.
3126  Victoria Morris           =  -6.09      395  |   -3.23 3119 |   -2.86 3111 |  -34.59 3066 |  N.C. Central
3127  Joyce Mulumba             =  -6.11      188  |   -2.99 3108 |   -3.12 3123 |  -40.45 3102 |  Mississippi Val.
3128  Grace Strickland          =  -6.34      248  |   -3.83 3128 |   -2.51 3078 |  -45.33 3120 |  Texas Southern
3129  Eboni Clay                =  -6.52      314  |   -4.49 3131 |   -2.03 2996 |  -39.06 3096 |  N.C. Central
3130  Marisa Gant               =  -7.09      251  |   -3.70 3126 |   -3.38 3128 |  -37.35 3084 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Lana Beslic               =  -7.18      237  |   -4.04 3130 |   -3.13 3124 |  -39.89 3098 |  Wagner
```
