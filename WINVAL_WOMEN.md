# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-17. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 17 Thursday, 1958 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 91+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.37      436  |   +6.00    2 |   +4.37    2 |  +53.27    2 |  LSU
   2  JuJu Watkins              =  +9.67      389  |   +4.76   25 |   +4.91    1 |  +35.72   63 |  Southern California
   3  Jada Williams             =  +9.61      435  |   +5.30   11 |   +4.31    3 |  +51.83    4 |  LSU
   4  Syla Swords               =  +9.14      350  |   +5.51    7 |   +3.63   16 |  +44.56   17 |  Michigan
   5  Ajsa Sivka                =  +9.01      315  |   +5.18   14 |   +3.84    9 |  +45.57   13 |  Kentucky
   6  Olivia Olson              =  +8.79      341  |   +5.13   15 |   +3.66   15 |  +44.67   16 |  Michigan
   7  Tessa Johnson             =  +8.59      381  |   +5.85    3 |   +2.75   71 |  +33.83   86 |  South Carolina
   8  Jayda Clark               =  +8.54      360  |   +5.11   16 |   +3.43   24 |  +42.32   27 |  Texas
   9  Te'Yala Delfosse          =  +8.25      332  |   +5.38    8 |   +2.87   56 |  +43.57   23 |  Michigan
  10  Breya Cunningham          =  +8.17      297  |   +6.02    1 |   +2.15  174 |  +47.43    9 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +8.13      336  |   +4.24   37 |   +3.89    7 |  +55.41    1 |  LSU
  12  Zamareya Jones            =  +7.94      394  |   +5.10   17 |   +2.84   60 |  +34.61   75 |  Louisville
  13  Aubrey Galvan             =  +7.89      384  |   +5.37    9 |   +2.52  101 |  +34.16   81 |  Vanderbilt
  14  Madison Booker            =  +7.87      384  |   +5.22   13 |   +2.64   82 |  +40.08   36 |  Texas
  15  Saniyah Hall              =  +7.75      339  |   +4.51   32 |   +3.23   30 |  +35.62   64 |  Southern California
  16  Hannah Hidalgo            =  +7.72      411  |   +5.25   12 |   +2.47  105 |  +30.84  124 |  Notre Dame
  17  Joyce Edwards             =  +7.41      325  |   +4.66   28 |   +2.75   72 |  +34.73   73 |  South Carolina
  18  Kendall Dudley            =  +7.39      295  |   +4.60   30 |   +2.78   67 |  +43.69   22 |  Michigan
  19  Bryanna Preston           =  +7.29      298  |   +4.89   22 |   +2.40  116 |  +40.89   30 |  Texas
  20  Dallas Loughridge         =  +7.24      304  |   +4.95   21 |   +2.29  138 |  +44.15   20 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Yuting Deng               =  +7.23      344  |   +5.73    4 |   +1.50  390 |  +28.72  152 |  Oklahoma St.
  22  Tajianna Roberts          =  +7.22      422  |   +4.68   27 |   +2.54   97 |  +32.25  100 |  Louisville
  23  Jazzy Davidson            =  +7.16      379  |   +4.88   23 |   +2.28  143 |  +32.84   91 |  Southern California
  24  Jaloni Cambridge          =  +7.11      396  |   +5.31   10 |   +1.79  290 |  +27.45  172 |  Ohio St.
  25  Clara Strack              =  +7.09      277  |   +3.36   90 |   +3.73   13 |  +45.19   14 |  Kentucky
  26  Agot Makeer               =  +7.07      328  |   +5.57    6 |   +1.50  395 |  +31.26  113 |  South Carolina
  27  Sarah Strong              =  +7.06      427  |   +3.79   56 |   +3.27   29 |  +16.12  488 |  UConn
  28  Berry Wallace             =  +7.06      295  |   +5.60    5 |   +1.46  418 |  +40.70   32 |  Illinois
  29  Chloe Kitts               =  +7.05      283  |   +3.61   71 |   +3.44   23 |  +34.29   79 |  South Carolina
  30  Avery Howell              =  +7.00      354  |   +4.76   24 |   +2.24  156 |  +32.64   95 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  MiLaysia Fulwiley         =  +6.88      303  |   +3.09  113 |   +3.80   11 |  +51.22    5 |  LSU
  32  Jadyn Wooten              =  +6.86      403  |   +4.42   34 |   +2.44  110 |  +33.84   84 |  TCU
  33  Jenica Lewis              =  +6.82      330  |   +4.98   20 |   +1.84  275 |  +31.22  114 |  Notre Dame
  34  Grace Grocholski          =  +6.73      380  |   +3.83   52 |   +2.90   51 |  +28.11  163 |  Minnesota
  35  Tianna Thompson           =  +6.70      306  |   +4.47   33 |   +2.22  161 |  +39.42   39 |  Baylor
  36  Imari Berry               =  +6.69      357  |   +4.61   29 |   +2.08  196 |  +35.90   60 |  Louisville
  37  Jerzy Robinson            =  +6.61      264  |   +3.92   48 |   +2.69   76 |  +35.42   65 |  South Carolina
  38  Ashlynn Shade             =  +6.52      383  |   +4.98   19 |   +1.54  375 |  +17.14  455 |  UConn
  39  Kylee Kitts               =  +6.49      323  |   +4.16   39 |   +2.34  130 |  +29.70  138 |  Ohio St.
  40  Donovyn Hunter            =  +6.47      344  |   +3.32   93 |   +3.14   36 |  +26.31  196 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Samyha Suffren            =  +6.42      311  |   +4.00   43 |   +2.42  114 |  +31.21  115 |  Virginia Tech
  42  Jovana Popovic            =  +6.32      421  |   +3.10  110 |   +3.22   32 |  +15.02  523 |  UConn
  43  Riley Nelson              =  +6.29      232  |   +2.17  283 |   +4.12    4 |  +24.80  236 |  Duke
  44  Gal Raviv                 =  +6.26      437  |   +3.38   87 |   +2.88   53 |  +20.96  336 |  Miami (FL)
  45  Sayvia Sellers            =  +6.22      338  |   +4.27   36 |   +1.95  239 |  +31.96  102 |  Washington
  46  Kathy-Emma Otto           =  +6.22      231  |   +2.83  145 |   +3.39   25 |  +37.07   53 |  Michigan St.
  47  ZaKiyah Johnson           =  +6.21      334  |   +3.58   73 |   +2.63   83 |  +52.54    3 |  LSU
  48  Mackenly Randolph         =  +6.21      279  |   +5.02   18 |   +1.19  552 |  +34.87   70 |  Louisville
  49  Sienna Betts              =  +6.19      300  |   +2.56  197 |   +3.63   17 |  +27.23  178 |  UCLA
  50  Monique Bobongie          =  +6.17      299  |   +2.99  121 |   +3.18   34 |  +34.46   77 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Mikayla Blakes            =  +6.16      402  |   +3.74   61 |   +2.42  113 |  +30.29  129 |  Vanderbilt
  52  Kaylene Smikle            =  +6.15      363  |   +3.89   51 |   +2.25  151 |  +29.69  139 |  Tennessee
  53  Elif Istanbulluoglu       =  +6.13      295  |   +2.60  186 |   +3.53   18 |  +35.82   61 |  Louisville
  54  Gabby Minus               =  +6.09      290  |   +3.28   95 |   +2.82   62 |  +34.41   78 |  Tennessee
  55  KK Arnold                 =  +6.08      360  |   +3.04  116 |   +3.05   40 |  +17.34  450 |  UConn
  56  Trinity Turner            =  +6.07      354  |   +4.02   42 |   +2.05  207 |  +34.55   76 |  Baylor
  57  Kate Koval                =  +6.02      309  |   +4.08   41 |   +1.94  245 |  +36.59   55 |  Baylor
  58  LeeLee Bell               =  +6.01      359  |   +2.93  128 |   +3.07   39 |  +27.81  165 |  Oklahoma
  59  Kennedy Smith             =  +6.00      353  |   +3.39   84 |   +2.60   90 |  +30.92  122 |  Southern California
  60  Addy Nyemchek             =  +5.98      363  |   +3.98   45 |   +2.01  226 |  +25.65  208 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Sahara Williams           =  +5.98      399  |   +3.36   89 |   +2.62   87 |  +27.40  175 |  Oklahoma
  62  Laci Steele               =  +5.94      257  |   +2.05  322 |   +3.89    8 |  +29.59  140 |  Wisconsin
  63  Destiny Jackson           =  +5.94      180  |   +3.67   65 |   +2.26  148 |  +49.71    6 |  Illinois
  64  Diana Collins             =  +5.92      276  |   +2.43  225 |   +3.49   20 |  +41.21   28 |  Kentucky
  65  Liv McGill                =  +5.91      338  |   +4.14   40 |   +1.77  294 |  +27.20  179 |  Oklahoma St.
  66  Laila Reynolds            =  +5.90      299  |   +2.22  269 |   +3.67   14 |  +46.70   10 |  LSU
  67  Kennedy Blair             =  +5.89      347  |   +3.52   76 |   +2.37  122 |  +31.29  112 |  Michigan St.
  68  Amiah Hargrove            =  +5.82      228  |   +2.00  340 |   +3.82   10 |  +40.54   34 |  Nebraska
  69  Tilda Trygger             =  +5.80      292  |   +3.16  102 |   +2.65   81 |  +33.03   90 |  Washington
  70  Addi Mack                 =  +5.77      337  |   +2.80  147 |   +2.97   45 |  +24.21  249 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jade Tillman              =  +5.76      221  |   +3.74   60 |   +2.03  215 |  +34.90   69 |  Ole Miss
  72  Jordyn Jackson            =  +5.75      227  |   +3.82   53 |   +1.92  248 |  +32.23  101 |  Maryland
  73  Clara Bielefeld           =  +5.74      261  |   +2.21  275 |   +3.53   19 |  +37.51   52 |  TCU
  74  Zahirah Walton            =  +5.71      343  |   +3.01  118 |   +2.70   75 |  +21.72  308 |  West Virginia
  75  Jacy Abii                 =  +5.70      337  |   +3.49   78 |   +2.21  164 |  +30.04  134 |  Notre Dame
  76  Chazadi Wright            =  +5.67      396  |   +3.39   85 |   +2.28  142 |  +23.05  277 |  Iowa
  77  Alicia Tournebize         =  +5.63      146  |   +2.97  125 |   +2.66   80 |  +48.22    7 |  South Carolina
  78  Leila Wells               =  +5.62      343  |   +2.75  153 |   +2.87   55 |  +28.46  156 |  Virginia Tech
  79  Britt Prince              =  +5.60      300  |   +3.34   91 |   +2.26  150 |  +35.25   66 |  Nebraska
  80  Asia Boone                =  +5.59      302  |   +3.14  104 |   +2.45  109 |  +39.22   41 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Emely Rodriguez           =  +5.58      289  |   +1.86  383 |   +3.73   12 |  +21.23  327 |  Syracuse
  82  Favour Nwaedozi           =  +5.54      312  |   +3.56   74 |   +1.98  233 |  +28.35  157 |  Mississippi St.
  83  Anovia Sheals             =  +5.51      451  |   +3.16  101 |   +2.35  124 |  +11.94  635 |  George Mason
  84  Gretchen Dolan            =  +5.49      243  |   +3.49   79 |   +2.01  222 |  +40.25   35 |  Illinois
  85  Alayna West               =  +5.49      343  |   +3.02  117 |   +2.47  106 |  +34.04   82 |  Alabama
  86  Taylor Stremlow           =  +5.49      256  |   +3.72   63 |   +1.77  295 |  +27.66  168 |  Iowa
  87  Solè Williams             =  +5.41      362  |   +3.71   64 |   +1.70  315 |  +21.64  311 |  Florida St.
  88  Courtney Ogden            =  +5.40      220  |   +2.03  335 |   +3.37   26 |  +42.36   26 |  Michigan
  89  Libby Fandel              =  +5.37      422  |   +3.46   80 |   +1.92  253 |  +14.51  540 |  Kansas
  90  Milou van Vliet           =  +5.35      216  |   +3.41   83 |   +1.94  244 |  +22.75  284 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Zya Vann                  =  +5.34      269  |   +3.00  120 |   +2.35  127 |  +39.97   37 |  Texas
  92  Uche Izoje                =  +5.34      344  |   +2.44  224 |   +2.90   50 |  +19.95  365 |  Syracuse
  93  KK Bransford              =  +5.34      298  |   +2.33  240 |   +3.00   41 |  +25.21  222 |  UCLA
  94  Taliyah Henderson         =  +5.33      308  |   +2.14  295 |   +3.19   33 |  +26.40  194 |  Clemson
  95  Gia Cooke                 =  +5.32      371  |   +3.80   55 |   +1.51  388 |  +20.59  347 |  West Virginia
  96  Amarachi Kimpson          =  +5.31      396  |   +2.72  157 |   +2.59   93 |  +21.11  330 |  Miami (FL)
  97  Kate Harpring             =  +5.31      375  |   +2.98  124 |   +2.33  131 |  +16.18  485 |  North Carolina
  98  Fadima Tall               =  +5.30      408  |   +3.92   49 |   +1.38  459 |  +12.32  621 |  Princeton
  99  Madison St. Rose          =  +5.30      351  |   +4.75   26 |   +0.54 1044 |  +28.96  149 |  Notre Dame
 100  Talaysia Cooper           =  +5.28      308  |   +1.80  396 |   +3.48   21 |  +28.72  151 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tamar Singer              =  +5.27      428  |   +1.31  598 |   +3.96    6 |  +26.47  192 |  Butler
 102  Jessie-May Hall           =  +5.27      279  |   +4.53   31 |   +0.73  874 |  +31.84  103 |  TCU
 103  Allison Weidner           =  +5.25      219  |   +2.86  138 |   +2.39  119 |  +38.79   42 |  Nebraska
 104  McKinna Brackens          =  +5.25      385  |   +3.77   58 |   +1.48  405 |  +26.25  198 |  Arizona St.
 105  Jessica Dimaro            =  +5.23      260  |   +2.23  265 |   +3.00   43 |  +30.48  126 |  Virginia Tech
 106  Aaliyah Crump             =  +5.19      259  |   +2.31  247 |   +2.89   52 |  +19.90  367 |  Duke
 107  Aaliyah Moore             =  +5.11      261  |   +2.60  184 |   +2.50  103 |  +28.94  150 |  Tennessee
 108  Brooklyn Stewart          =  +5.07      300  |   +2.95  127 |   +2.12  181 |  +29.25  145 |  Oklahoma
 109  Sara Sambolic             =  +5.04      163  |   +2.78  149 |   +2.26  149 |  +40.74   31 |  Michigan St.
 110  Theryn Hallock            =  +5.03      276  |   +2.52  208 |   +2.51  102 |  +31.82  104 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Clara Silva               =  +5.03      339  |   +2.86  139 |   +2.17  171 |  +31.70  105 |  TCU
 112  Amari Whiting             =  +5.02      298  |   +1.71  426 |   +3.31   28 |  +24.88  232 |  Iowa
 113  Toby Fournier             =  +5.02      222  |   +2.45  221 |   +2.58   95 |  +21.09  332 |  Duke
 114  Alana Obianozie           =  +5.01      308  |   +2.07  316 |   +2.94   48 |  +23.60  261 |  Louisiana Tech
 115  Naomi White               =  +5.00      324  |   +2.92  130 |   +2.08  195 |  +25.94  202 |  Tennessee
 116  Jordan Lee                =  +4.97      364  |   +2.65  172 |   +2.32  132 |  +28.59  154 |  South Carolina
 117  Lizzy Spaight             =  +4.97      157  |   +2.62  177 |   +2.35  126 |  +45.99   12 |  Texas
 118  Devin Coppinger           =  +4.95      337  |   +3.80   54 |   +1.15  576 |  +29.11  148 |  Washington
 119  Ava Watson                =  +4.95      360  |   +2.53  204 |   +2.42  115 |  +23.69  260 |  Ohio St.
 120  Gisella Maul              =  +4.92      308  |   +3.13  107 |   +1.80  289 |  +25.15  227 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Savannah Swords           =  +4.90      271  |   +3.21  100 |   +1.69  322 |  +36.07   59 |  Kentucky
 122  McKenna Woliczko          =  +4.90      309  |   +4.17   38 |   +0.73  881 |  +25.35  219 |  Iowa
 123  Jada Eads                 =  +4.89      308  |   +2.35  238 |   +2.54   99 |  +26.27  197 |  Tennessee
 124  Zakiya Stephenson         =  +4.89      341  |   +1.96  348 |   +2.92   49 |  +16.95  458 |  James Madison
 125  Ava Heiden                =  +4.88      293  |   +1.88  372 |   +2.99   44 |  +25.19  223 |  Iowa
 126  Ahnay Adams               =  +4.85      381  |   +2.62  178 |   +2.23  160 |  +20.71  345 |  Miami (FL)
 127  Natalie Kussow            =  +4.84      371  |   +3.73   62 |   +1.12  597 |  +25.67  207 |  Minnesota
 128  Tara Daye                 =  +4.84      395  |   +3.23   99 |   +1.61  353 |  +23.43  266 |  Rutgers
 129  Brihanna Crittendon       =  +4.78      197  |   +1.31  605 |   +3.48   22 |  +39.96   38 |  Texas
 130  Taissa Queiroz            =  +4.78      274  |   +1.83  388 |   +2.94   47 |  +21.03  334 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Laila Hull                =  +4.77      249  |   +2.50  210 |   +2.27  146 |  +22.04  300 |  North Carolina
 132  Naomi Jones               =  +4.77      265  |   +2.92  129 |   +1.84  274 |  +32.67   93 |  Alabama
 133  Shaila Nde                =  +4.76      410  |   +2.45  219 |   +2.31  135 |  +18.37  417 |  Kansas St.
 134  Me'Arah O'Neal            =  +4.75      266  |   +1.90  368 |   +2.86   59 |  +40.58   33 |  Kentucky
 135  Daniela Abies             =  +4.72      356  |   +3.12  108 |   +1.60  359 |  +20.24  358 |  St. John's (NY)
 136  Aaliyah Chavez            =  +4.70      354  |   +2.15  293 |   +2.55   96 |  +20.74  344 |  Oklahoma
 137  Aaliyah Guyton            =  +4.70      231  |   +3.96   46 |   +0.73  876 |  +37.64   49 |  Illinois
 138  Madison Morson            =  +4.66      306  |   +1.71  425 |   +2.95   46 |  +25.96  201 |  Arizona St.
 139  Natalie Potts             =  +4.64      231  |   +3.13  106 |   +1.51  387 |  +36.47   56 |  Nebraska
 140  Jada Richard              =  +4.64      332  |   +2.36  236 |   +2.28  144 |  +26.34  195 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Timea Gardiner            =  +4.62      278  |   +2.60  188 |   +2.02  219 |  +25.38  216 |  UCLA
 142  Lena Girardi              =  +4.60      356  |   +2.81  146 |   +1.79  291 |  +20.79  342 |  Utah
 143  Karlee White              =  +4.57      386  |   +3.38   88 |   +1.19  558 |   +8.30  829 |  Harvard
 144  Desiree Wooten            =  +4.49      458  |   +2.77  150 |   +1.72  312 |  +11.27  661 |  NC State
 145  Aniya Trent               =  +4.49      293  |   +2.68  166 |   +1.82  285 |  +27.82  164 |  Virginia Tech
 146  Maya Makalusky            =  +4.48      289  |   +2.87  137 |   +1.61  352 |  +27.69  167 |  Indiana
 147  Ashlyn Watkins            =  +4.47      247  |   +2.49  211 |   +1.98  234 |  +30.44  127 |  South Carolina
 148  Lanie Grant               =  +4.47      349  |   +3.92   50 |   +0.55 1038 |  +29.53  143 |  TCU
 149  Skye Belker               =  +4.47      402  |   +1.67  436 |   +2.79   65 |  +11.60  648 |  Princeton
 150  Madison Francis           =  +4.45      338  |   +3.66   67 |   +0.79  831 |  +24.52  244 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Kate Sears                =  +4.45      300  |   +2.65  173 |   +1.81  287 |  +27.50  171 |  Virginia Tech
 152  Anna Minaeva              =  +4.45      231  |   +2.11  302 |   +2.34  128 |  +44.38   18 |  LSU
 153  Ayla McDowell             =  +4.41      106  |   +1.95  350 |   +2.46  107 |  +47.91    8 |  South Carolina
 154  Tianna Chambers           =  +4.41      333  |   +2.39  230 |   +2.02  217 |  +31.36  110 |  Alabama
 155  Lety Vasconcelos          =  +4.39      154  |   +1.52  502 |   +2.87   58 |  +44.94   15 |  Illinois
 156  Edina Strausz             =  +4.37      288  |   +2.14  294 |   +2.23  159 |  +24.08  252 |  Tulane
 157  Ace Austin                =  +4.35      461  |   +3.38   86 |   +0.97  707 |  +27.44  173 |  Alabama
 158  Sophia Vital              =  +4.35      365  |   +2.31  246 |   +2.04  212 |  +13.85  563 |  Rhode Island
 159  Ari Long                  =  +4.35      426  |   +2.90  131 |   +1.44  428 |  +16.25  482 |  Oregon
 160  Mackenzie Nelson          =  +4.32      386  |   +0.27 1314 |   +4.05    5 |  +21.85  304 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Blanca Quinonez           =  +4.30      303  |   +1.30  612 |   +3.00   42 |  +13.61  571 |  UConn
 162  Nunu Agara                =  +4.28      307  |   +1.48  515 |   +2.81   63 |  +21.13  328 |  Maryland
 163  Maddie Webber             =  +4.28      209  |   +3.26   97 |   +1.01  673 |  +37.61   50 |  Illinois
 164  Mia Woolfolk              =  +4.27      315  |   +2.15  292 |   +2.11  188 |  +29.37  144 |  Vanderbilt
 165  Reese Beaty               =  +4.24      361  |   +2.66  168 |   +1.58  367 |  +23.38  268 |  Mississippi St.
 166  Chyra Evans               =  +4.22      306  |   +2.16  288 |   +2.06  203 |  +21.56  314 |  Utah
 167  Kennedy Cambridge         =  +4.20      381  |   +1.04  747 |   +3.16   35 |  +22.19  299 |  Ohio St.
 168  Rashunda Jones            =  +4.19      396  |   +2.57  195 |   +1.62  347 |  +24.13  251 |  Arizona St.
 169  Reese Ross                =  +4.19      305  |   +2.32  243 |   +1.86  266 |  +34.02   83 |  Baylor
 170  Isimenme Ozzy-Momodu      =  +4.18      225  |   +2.62  180 |   +1.56  374 |  +29.92  137 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kailey Woolston           =  +4.17      378  |   +2.63  174 |   +1.54  379 |  +20.78  343 |  BYU
 172  Rylie Theuerkauf          =  +4.16      294  |   +2.46  216 |   +1.70  317 |  +27.07  181 |  Tennessee
 173  Ashley Sofilkanich        =  +4.14      184  |   +1.91  363 |   +2.23  157 |  +42.82   24 |  Michigan
 174  Brooklyn Meyer            =  +4.12      278  |   +3.93   47 |   +0.19 1401 |   +5.44 1041 |  South Dakota St.
 175  Jess-Mine Zodia           =  +4.11      241  |   +1.75  415 |   +2.36  123 |  +21.64  310 |  Miami (FL)
 176  Leah Macy                 =  +4.09      382  |   +2.45  220 |   +1.64  340 |  +25.42  215 |  Notre Dame
 177  Bri McDaniel              =  +4.08      256  |   +1.83  389 |   +2.25  154 |  +18.91  398 |  Maryland
 178  Judit Valero              =  +4.08      350  |   +0.86  872 |   +3.22   31 |  +26.90  184 |  Butler
 179  Brinley Cannon            =  +4.07      337  |   +2.44  222 |   +1.63  343 |  +21.45  318 |  BYU
 180  Audi Crooks               =  +4.06      348  |   +2.55  200 |   +1.51  389 |  +22.87  283 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Lucia Yenes               =  +4.06      245  |   +3.10  109 |   +0.96  714 |  +16.15  487 |  San Francisco
 182  Lara Somfai               =  +4.06      311  |   +2.10  306 |   +1.96  236 |  +31.65  106 |  TCU
 183  Autumn Fleary             =  +4.06      235  |   +2.03  333 |   +2.03  214 |  +18.16  427 |  Duke
 184  Mykelle Richards          =  +4.05      183  |   +1.22  648 |   +2.83   61 |  +37.03   54 |  Alabama
 185  Madison Greene            =  +4.04      249  |   +2.00  341 |   +2.04  210 |  +31.10  119 |  Vanderbilt
 186  Malia Samuels             =  +4.03      368  |   +1.94  357 |   +2.09  190 |  +22.52  292 |  Indiana
 187  Taylor Feldman            =  +4.02      158  |   +1.98  343 |   +2.04  211 |  +25.57  210 |  High Point
 188  Qadence Samuels           =  +4.02      425  |   +2.67  167 |   +1.35  473 |  +10.18  722 |  NC State
 189  Ryann Bennett             =  +4.02      222  |   +2.98  123 |   +1.03  650 |  +30.24  132 |  Southern California
 190  Ja'Mia Harris             =  +4.01      308  |   +1.14  685 |   +2.87   57 |  +16.84  461 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Hilke Feldrappe           =  +4.01      391  |   +1.40  555 |   +2.61   88 |   +9.54  751 |  Columbia
 192  Julia Scott               =  +4.00      194  |   +2.59  190 |   +1.41  443 |  +29.57  141 |  Clemson
 193  Ayanna-Sarai Darrington   =  +4.00      194  |   +2.16  287 |   +1.84  277 |  +31.17  117 |  Arizona St.
 194  Kennadi Williams          =  +4.00      214  |   +1.20  654 |   +2.80   64 |  +34.98   68 |  Nebraska
 195  Sara Okeke                =  +3.99      262  |   +3.78   57 |   +0.20 1385 |  +32.62   96 |  Southern California
 196  Giselle Janowski          =  +3.97      212  |   +1.78  405 |   +2.19  168 |  +25.57  209 |  Wisconsin
 197  Cassie Gallagher          =  +3.97      366  |   +2.54  203 |   +1.43  433 |   +8.12  845 |  Marshall
 198  Meredith Venner           =  +3.97      229  |   +3.00  119 |   +0.97  704 |  +31.36  109 |  Pittsburgh
 199  Delaney Thomas            =  +3.96      216  |   +1.67  437 |   +2.29  139 |  +19.23  386 |  Duke
 200  Claire Johnson            =  +3.96      298  |   +2.04  327 |   +1.92  249 |  +16.61  472 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Melissa Guillet           =  +3.95      274  |   +3.53   75 |   +0.42 1169 |  +24.84  234 |  Mississippi St.
 202  Avary Cain                =  +3.94      383  |   +3.24   98 |   +0.71  894 |  +16.80  465 |  Oregon
 203  Ambrosia Cole             =  +3.92      394  |   +1.48  516 |   +2.44  111 |  +14.42  546 |  Texas Tech
 204  Taliah Scott              =  +3.92      357  |   +3.27   96 |   +0.65  948 |  +30.28  130 |  Baylor
 205  Sienna Harvey             =  +3.92      374  |   +1.92  360 |   +2.00  227 |  +19.05  392 |  Iowa St.
 206  Tzoana Tampakou           =  +3.90      239  |   +1.77  407 |   +2.12  182 |  +21.80  306 |  Kansas St.
 207  Diawna Carter-Hartley     =  +3.89      245  |   +2.66  169 |   +1.23  531 |  +12.99  598 |  Xavier
 208  Saniya Jackson            =  +3.88      377  |   +1.76  412 |   +2.12  187 |  +25.16  225 |  Butler
 209  Sydney Benally            =  +3.87      345  |   +2.24  262 |   +1.63  342 |  +22.24  297 |  BYU
 210  Logan Nissley             =  +3.87      162  |   +2.90  132 |   +0.97  699 |  +34.21   80 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Carys Baker               =  +3.85      315  |   +1.79  402 |   +2.06  200 |  +31.31  111 |  Louisville
 212  Alexia Weaver             =  +3.83      365  |   +2.06  321 |   +1.78  292 |  +18.05  431 |  Louisiana Tech
 213  Mara Braun                =  +3.83      381  |   +2.90  133 |   +0.94  736 |  +23.60  262 |  Minnesota
 214  Elsa Lemmilä              =  +3.83      308  |   +1.08  720 |   +2.75   69 |  +23.57  264 |  Ohio St.
 215  Kennedy Fauntleroy        =  +3.83      344  |   +2.63  176 |   +1.20  548 |  +23.15  275 |  Tennessee
 216  Bella Hines               =  +3.83      259  |   +1.77  408 |   +2.06  201 |  +33.25   89 |  TCU
 217  Justine Loubens           =  +3.82      101  |   +1.68  434 |   +2.15  176 |  +44.03   21 |  South Carolina
 218  Tjasa Turnsek             =  +3.81      325  |   +1.73  418 |   +2.08  197 |  +19.73  372 |  Iowa St.
 219  Kylie Torrence            =  +3.81      291  |   +1.10  710 |   +2.71   74 |  +31.59  107 |  Alabama
 220  Caliyah DeVillasee        =  +3.81      390  |   +2.53  206 |   +1.28  508 |  +11.31  660 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Meredith Mayes            =  +3.80      154  |   +2.21  277 |   +1.59  362 |  +24.72  239 |  Abilene Christian
 222  Mecailin Marshall         =  +3.80      266  |   +2.23  268 |   +1.57  370 |  +18.80  406 |  Colorado
 223  Olivia Hutcherson         =  +3.80      373  |   +1.59  476 |   +2.21  165 |   +9.93  734 |  Princeton
 224  Shawnee Nordstrom         =  +3.79      311  |   +2.56  198 |   +1.23  527 |  +13.56  573 |  LMU (CA)
 225  Lola Lampley              =  +3.79      210  |   +1.79  399 |   +1.99  228 |  +42.81   25 |  LSU
 226  Alex-Anne Bessette        =  +3.78      234  |   +2.84  141 |   +0.94  729 |  +22.55  290 |  Iowa St.
 227  Jordan Marshall           =  +3.78      349  |   +1.03  754 |   +2.75   70 |  +19.61  374 |  Louisiana Tech
 228  Khamil Pierre             =  +3.76      433  |   +3.09  112 |   +0.66  938 |  +10.19  720 |  NC State
 229  Cearah Parchment          =  +3.75      166  |   +2.63  175 |   +1.12  595 |  +38.29   46 |  Illinois
 230  Kennedy Simpson           =  +3.75      198  |   +2.17  285 |   +1.58  366 |  +30.86  123 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jana Sallman              =  +3.75      217  |   +1.83  387 |   +1.91  254 |  +14.87  526 |  Grand Canyon
 232  Shay Bollin               =  +3.74      218  |   +2.09  307 |   +1.65  338 |  +26.00  200 |  Wisconsin
 233  Tanja Valancic            =  +3.74      359  |   +2.42  226 |   +1.32  487 |   +2.76 1264 |  Washington St.
 234  Sophie Burrows            =  +3.73      269  |   +3.64   70 |   +0.09 1498 |  +18.91  397 |  North Carolina
 235  Fliss Henderson           =  +3.73      358  |   +2.27  257 |   +1.46  417 |   +7.95  857 |  Columbia
 236  Lay Fantroy               =  +3.72      328  |   +1.38  565 |   +2.34  129 |  +24.07  253 |  Texas St.
 237  Lola Donez                =  +3.71      275  |   +1.39  557 |   +2.32  134 |  +19.38  381 |  Fresno St.
 238  Ny'Ceara Pryor            =  +3.71      411  |   +2.39  229 |   +1.32  483 |  +17.55  444 |  St. John's (NY)
 239  Mia Pauldo                =  +3.71      480  |   +2.77  152 |   +0.94  726 |  +19.37  383 |  Rutgers
 240  Kennedy Klick             =  +3.70      191  |   +2.99  122 |   +0.71  895 |  +28.50  155 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Claire O'Connor           =  +3.69      193  |   +2.22  271 |   +1.47  410 |  +22.33  296 |  Colorado
 242  Olivia Vukosa             =  +3.69      203  |   +0.55 1079 |   +3.14   37 |  +16.80  464 |  UConn
 243  Adriana Díaz              =  +3.69      198  |   +3.66   66 |   +0.02 1570 |  +26.53  191 |  Ohio St.
 244  Kiyomi McMiller           =  +3.69      283  |   +2.05  324 |   +1.64  341 |  +12.63  607 |  Florida
 245  Laia Conesa               =  +3.69      310  |   +2.60  187 |   +1.09  617 |  +19.88  368 |  Utah
 246  Amori Jarrett             =  +3.69      231  |   +1.93  358 |   +1.76  299 |  +16.88  459 |  Rhode Island
 247  Gianna Corbitt            =  +3.68      288  |   +1.39  558 |   +2.29  141 |  +20.06  363 |  Miami (FL)
 248  Fatou Diakite             =  +3.68      299  |   +2.77  151 |   +0.91  748 |  +17.47  447 |  South Fla.
 249  Trinity Jones             =  +3.68      277  |   +1.07  723 |   +2.60   89 |  +20.33  355 |  Maryland
 250  Hannah Chicken            =  +3.67      301  |   +1.73  419 |   +1.94  242 |  +17.07  457 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Tori Oehrlein             =  +3.67      231  |   +3.42   82 |   +0.25 1338 |  +26.56  190 |  Minnesota
 252  Camille Williams          =  +3.67      128  |   +2.84  143 |   +0.83  794 |  +44.34   19 |  TCU
 253  Vernell Atamah            =  +3.65      193  |   +1.97  344 |   +1.68  323 |  +37.66   48 |  Vanderbilt
 254  Kennedy Sanders           =  +3.65      280  |   +2.12  299 |   +1.54  380 |  +18.32  421 |  Colorado
 255  Maddi Stewart             =  +3.65      163  |   +0.99  772 |   +2.66   79 |  +37.89   47 |  Nebraska
 256  Kymora Johnson            =  +3.65      420  |   +3.59   72 |   +0.06 1538 |  +11.34  658 |  Virginia
 257  Mary Moses Amaniyo        =  +3.65      273  |   +1.25  635 |   +2.40  117 |   +9.95  733 |  UTEP
 258  Gina Garcia               =  +3.64      404  |   +2.73  156 |   +0.91  747 |  +16.70  468 |  Kansas St.
 259  Nevaeh Jackson            =  +3.64      402  |   +1.52  503 |   +2.12  184 |  +24.68  240 |  Butler
 260  Stailee Heard             =  +3.63      400  |   +2.68  165 |   +0.94  725 |  +20.58  348 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Danyella Mporokoso        =  +3.63      306  |   +3.66   68 |   -0.03 1625 |  +17.36  448 |  Illinois St.
 262  Taryn Barbot              =  +3.63      417  |   +2.62  181 |   +1.01  679 |  +23.11  276 |  Pittsburgh
 263  Nya Smith                 =  +3.63      397  |   +2.25  260 |   +1.38  461 |  +18.50  415 |  Georgia
 264  Ariyana Cradle            =  +3.62      217  |   +1.80  394 |   +1.82  284 |  +31.11  118 |  Louisville
 265  Chloe Briggs              =  +3.62      350  |   +1.79  401 |   +1.83  281 |  +10.09  728 |  California Baptist
 266  Jordan Speiser            =  +3.61      360  |   +2.30  248 |   +1.31  495 |  +22.38  294 |  Oklahoma
 267  Ashlyn Koupal             =  +3.59      219  |   +2.60  185 |   +0.99  685 |  +32.26   99 |  Nebraska
 268  Savannah Catalon          =  +3.58      439  |   +1.35  582 |   +2.23  158 |   +2.79 1262 |  Seton Hall
 269  Kenzie Hare               =  +3.55      385  |   +2.20  280 |   +1.35  470 |  +21.41  319 |  Indiana
 270  Addison Bjorn             =  +3.55      196  |   +3.15  103 |   +0.40 1184 |  +37.53   51 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Evalyse Cole              =  +3.55      287  |   +0.92  827 |   +2.62   86 |   +7.86  861 |  Toledo
 272  Divine Tumba              =  +3.54      202  |   +1.97  345 |   +1.58  369 |  +22.91  282 |  West Virginia
 273  Rachael Okokoh            =  +3.48      176  |   +0.81  904 |   +2.68   77 |  +32.77   92 |  Ole Miss
 274  Ruby Perkins              =  +3.48      342  |   +1.02  756 |   +2.46  108 |  +21.11  331 |  California
 275  Jasmine Brown-Hagger      =  +3.48      217  |   +2.16  291 |   +1.32  489 |  +36.44   57 |  Illinois
 276  Marta Llompart            =  +3.48      405  |   +2.25  261 |   +1.23  528 |  +13.20  590 |  Houston
 277  Zoe Best                  =  +3.46      299  |   +1.40  553 |   +2.06  202 |   +7.38  896 |  Charlotte
 278  Rusne Augustinaite        =  +3.46      248  |   +1.20  653 |   +2.25  153 |  +24.80  235 |  Clemson
 279  Nevaeh Foster             =  +3.45      329  |   +1.34  589 |   +2.12  186 |  +12.59  608 |  UIC
 280  Filipa Barros             =  +3.45      363  |   +2.53  207 |   +0.92  742 |  +17.64  440 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Addison Baxter            =  +3.44      318  |   +1.53  499 |   +1.91  256 |  +13.15  591 |  Miami (OH)
 282  Tatum Greene              =  +3.43      323  |   +1.35  583 |   +2.08  194 |  +20.07  362 |  Florida St.
 283  Kennedie Shuler           =  +3.41      332  |   +2.53  205 |   +0.89  766 |   +7.02  924 |  Oregon St.
 284  Brooke Moore              =  +3.41      205  |   +1.43  540 |   +1.98  235 |  +24.50  245 |  St. John's (NY)
 285  Savannah Henderson        =  +3.40      305  |   +2.83  144 |   +0.57 1006 |  +20.83  341 |  Florida St.
 286  Dionna Gray               =  +3.40      212  |   +0.04 1516 |   +3.36   27 |  +18.21  425 |  Arizona
 287  Katie Fiso                =  +3.38      489  |   +4.30   35 |   -0.92 2478 |  +13.54  574 |  Oregon
 288  Janeya Grant              =  +3.38      319  |   +0.99  774 |   +2.39  118 |  +18.84  403 |  St. John's (NY)
 289  Milan Brown               =  +3.38      350  |   +0.64 1019 |   +2.74   73 |  +17.26  453 |  Georgia
 290  Nevaeh Thomas             =  +3.37      342  |   +2.29  254 |   +1.08  619 |  +15.55  503 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Oluchi Okananwa           =  +3.36      302  |   +2.96  126 |   +0.40 1188 |  +18.17  426 |  Maryland
 292  Rhyan Mogel               =  +3.34      276  |   +1.31  602 |   +2.02  216 |  +10.98  678 |  Portland
 293  Brooke Quarles-Daniels    =  +3.33      106  |   +1.48  513 |   +1.85  273 |  +39.22   40 |  South Carolina
 294  Jessica Peterson          =  +3.33      301  |   +0.75  945 |   +2.58   94 |  +15.21  515 |  Auburn
 295  Anaya Hardy               =  +3.33      304  |   +1.62  462 |   +1.71  314 |  +25.53  211 |  Notre Dame
 296  Ellie Brueggemann         =  +3.33      212  |   +3.99   44 |   -0.66 2260 |  +23.27  270 |  Oklahoma St.
 297  Emma Risch                =  +3.32      278  |   +2.16  289 |   +1.16  571 |  +19.56  375 |  Florida St.
 298  Brynn McGaughy            =  +3.31      290  |   +2.47  213 |   +0.84  789 |  +28.12  162 |  Washington
 299  Elodie Lutbert            =  +3.31      335  |   +2.21  276 |   +1.10  607 |  +14.68  532 |  Houston
 300  Sofia Ceppellotti         =  +3.30      372  |   +2.09  310 |   +1.22  537 |  +22.94  280 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Taryn Sides               =  +3.30      457  |   +0.70  973 |   +2.60   91 |  +15.43  509 |  Kansas St.
 302  Talexa Weeter             =  +3.30      176  |   +1.28  623 |   +2.02  218 |  +28.34  158 |  Oklahoma St.
 303  Jade Weathersby           =  +3.29      205  |   +1.83  390 |   +1.46  413 |  +13.34  583 |  Florida
 304  Erica Gribble             =  +3.29       99  |   +2.19  281 |   +1.11  602 |  +33.52   88 |  Virginia
 305  Zennia Thomas             =  +3.28      271  |   +2.42  227 |   +0.87  775 |  +24.73  238 |  Rutgers
 306  Madison O'Connor          =  +3.28      145  |   +0.60 1041 |   +2.68   78 |  +14.86  527 |  Montana St.
 307  Lainie Douglas            =  +3.27      297  |   +2.30  250 |   +0.97  700 |  +11.20  666 |  Missouri St.
 308  Olivia Jones              =  +3.27      378  |   +2.47  212 |   +0.79  827 |   +6.98  930 |  Harvard
 309  Chloe Sotell              =  +3.26      118  |   +1.87  377 |   +1.38  458 |  +41.09   29 |  Maryland
 310  Jailyn Banks              =  +3.25      290  |   +1.31  604 |   +1.94  243 |  +18.82  405 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Trista Fayta              =  +3.24      352  |   +2.06  319 |   +1.18  561 |  +14.65  534 |  Illinois St.
 312  Jana El Alfy              =  +3.23      152  |   +1.55  496 |   +1.68  324 |  +21.70  309 |  UConn
 313  Aneisha Scott             =  +3.21      385  |   +2.87  136 |   +0.34 1238 |  +15.28  511 |  Richmond
 314  Ehis Etute                =  +3.21      414  |   +3.66   69 |   -0.45 2055 |  +14.92  525 |  Oregon
 315  Kierra Morrow             =  +3.20      249  |   +0.88  855 |   +2.32  133 |  +10.48  703 |  Elon
 316  Marya Boiko               =  +3.20      131  |   +1.19  661 |   +2.02  220 |  +36.15   58 |  Maryland
 317  Aryss Macktoon            =  +3.20      177  |   +1.44  534 |   +1.76  297 |  +26.66  187 |  Mississippi St.
 318  Keziah Lofton             =  +3.19      100  |   +0.97  783 |   +2.22  163 |  +46.52   11 |  Oklahoma
 319  Dakota Howard             =  +3.18      270  |   +1.05  738 |   +2.13  177 |  +20.99  335 |  Georgia
 320  Kassie Ingram             =  +3.18      292  |   +1.34  585 |   +1.84  279 |   +9.30  768 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Meeyah Green              =  +3.17      179  |   +2.16  290 |   +1.02  665 |  +27.29  177 |  Clemson
 322  Rainey Welson             =  +3.17      229  |   +1.18  662 |   +1.98  231 |  +20.11  360 |  Maryland
 323  Katie Collins             =  +3.17      311  |   +2.61  182 |   +0.56 1022 |  +10.28  715 |  Penn
 324  Payton Hull               =  +3.16      240  |   +1.85  385 |   +1.31  493 |  +18.35  419 |  Abilene Christian
 325  Erin Woodson              =  +3.15      214  |   +2.33  241 |   +0.82  799 |  +17.53  445 |  Abilene Christian
 326  Khyala Ngodu              =  +3.15      287  |   +1.55  494 |   +1.60  358 |  +18.65  408 |  West Virginia
 327  Macie Phifer              =  +3.14      262  |   +1.01  761 |   +2.13  178 |  +20.91  339 |  Mississippi St.
 328  Arisa Ihara               =  +3.14      330  |   +2.69  163 |   +0.45 1122 |  +16.59  473 |  Richmond
 329  Anya McKenzie             =  +3.14      190  |   +1.73  420 |   +1.41  444 |  +16.67  470 |  New Hampshire
 330  Ruby Whitehorn            =  +3.13      373  |   +1.79  397 |   +1.34  478 |  +22.93  281 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Rachel Thatcher           =  +3.13      315  |   +2.17  286 |   +0.97  703 |  +10.52  701 |  Penn
 332  Nikki Kerstein            =  +3.12      184  |   +1.37  571 |   +1.75  300 |  +27.54  170 |  Wisconsin
 333  Olivia Hamlin             =  +3.12      385  |   +2.69  164 |   +0.43 1157 |  +19.43  379 |  BYU
 334  Shania James              =  +3.11      326  |   +1.04  741 |   +2.07  198 |  +10.91  679 |  SMU
 335  Achol Akot                =  +3.11      269  |   +1.81  391 |   +1.30  501 |  +14.71  531 |  North Carolina
 336  Emilee Fox                =  +3.10      277  |   +3.75   59 |   -0.65 2247 |   +4.09 1157 |  South Dakota St.
 337  Edie Clarke               =  +3.10      272  |   +0.83  890 |   +2.27  145 |  +19.37  382 |  Clemson
 338  Marley Washenitz          =  +3.09      240  |   +2.72  159 |   +0.37 1218 |   +6.96  932 |  UNLV
 339  Candy Edokpaigbe          =  +3.08      356  |   +1.41  548 |   +1.67  330 |  +10.81  684 |  San Francisco
 340  Alisa Williams            =  +3.08      213  |   +1.58  481 |   +1.50  398 |  +24.64  242 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Rylee Little              =  +3.07      227  |   +1.91  362 |   +1.16  570 |  +23.23  272 |  Utah
 342  Bralyah Miller            =  +3.07      107  |   +2.08  311 |   +0.99  688 |  +17.87  437 |  North Texas
 343  Taylor Barbot             =  +3.07      375  |   +2.33  242 |   +0.75  866 |  +23.05  278 |  Pittsburgh
 344  Adaline Sheplee           =  +3.07      304  |   +2.41  228 |   +0.66  937 |  +18.57  410 |  Wisconsin
 345  Grace Oliver              =  +3.06      293  |   +2.25  259 |   +0.81  814 |  +10.69  692 |  Boston College
 346  Jordin Blackmon           =  +3.06      282  |   +1.40  556 |   +1.66  333 |  +17.98  433 |  Rice
 347  Nuria Jurjo               =  +3.05      265  |   +1.16  670 |   +1.89  260 |  +16.08  489 |  Miami (OH)
 348  Camdyn Nelson             =  +3.05      403  |   +2.74  154 |   +0.31 1272 |   +7.08  915 |  Northwestern
 349  Addison Harris            =  +3.05      180  |   -0.04 1594 |   +3.10   38 |  +10.73  689 |  Montana St.
 350  Aliyahna Morris           =  +3.04      332  |   +2.04  328 |   +1.01  676 |  +10.36  711 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Ellie Muller              =  +3.03      267  |   +3.13  105 |   -0.10 1678 |  +16.68  469 |  Missouri
 352  Nene Ndiaye               =  +3.02      393  |   +2.47  214 |   +0.55 1033 |  +20.07  361 |  Oklahoma St.
 353  Reychel Douglas           =  +3.01      166  |   +1.03  755 |   +1.99  230 |  +21.90  303 |  Rice
 354  Reniya Kelly              =  +3.01      348  |   +1.71  424 |   +1.30  498 |  +12.15  626 |  North Carolina
 355  Keanna Salave'a           =  +3.01      249  |   +1.15  676 |   +1.85  269 |  +17.75  439 |  Idaho
 356  Gigi Bower                =  +3.01      164  |   +1.58  480 |   +1.43  436 |  +11.32  659 |  Ohio
 357  Jamison Philip            =  +3.00      176  |   +0.69  981 |   +2.30  137 |  +12.47  615 |  Montana St.
 358  Aiyana Mitchell           =  +3.00      223  |   +1.55  492 |   +1.44  429 |  +28.15  161 |  Vanderbilt
 359  Emma Broliron             =  +2.99      171  |   +1.41  549 |   +1.58  365 |  +28.22  160 |  Michigan St.
 360  Jill Jekot                =  +2.98      263  |   +2.22  272 |   +0.76  862 |   +1.81 1324 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Stefanie Ingram           =  +2.98      365  |   +2.20  278 |   +0.77  850 |  +14.61  538 |  South Fla.
 362  Lainey Spear              =  +2.98      231  |   +1.88  375 |   +1.09  610 |  +11.83  637 |  Portland
 363  Ashley Knox               =  +2.97      111  |   +2.10  305 |   +0.87  772 |  +26.61  188 |  Auburn
 364  Lili Krasovec             =  +2.97      309  |   +0.82  892 |   +2.15  175 |  +25.35  218 |  Butler
 365  Clare Coyle               =  +2.97      369  |   +1.05  737 |   +1.92  251 |  +12.77  603 |  Furman
 366  Ahrray Young              =  +2.97      246  |   +1.12  699 |   +1.85  271 |  +10.76  686 |  UC Irvine
 367  Josephine Fontana         =  +2.96      287  |   +1.62  464 |   +1.34  475 |  +18.03  432 |  Richmond
 368  Leah Harmon               =  +2.96      275  |   +1.95  352 |   +1.01  678 |  +25.28  220 |  Minnesota
 369  Bonnie Deas               =  +2.96      219  |   +1.01  763 |   +1.95  241 |  +23.94  256 |  UCLA
 370  Journey Houston           =  +2.94      227  |   +2.29  253 |   +0.64  950 |  +21.36  321 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Addison Deal              =  +2.94      320  |   +3.06  115 |   -0.12 1705 |  +19.50  378 |  Wisconsin
 372  Fatmata Janneh            =  +2.92      296  |   +2.22  273 |   +0.70  898 |  +23.71  259 |  Tennessee
 373  Albina Syla               =  +2.92      235  |   +1.86  382 |   +1.06  633 |  +24.65  241 |  California
 374  Hope Hassmann             =  +2.92      313  |   +2.59  189 |   +0.33 1252 |  +15.22  514 |  Idaho
 375  Aga Makurat               =  +2.92      377  |   +1.60  471 |   +1.31  492 |  +17.27  452 |  Florida St.
 376  Bree Robinson             =  +2.91      386  |   +0.56 1076 |   +2.35  125 |  +11.83  638 |  James Madison
 377  Shannon Dowell            =  +2.90      304  |   +1.23  644 |   +1.68  327 |  +19.53  377 |  California
 378  Taylor Barnes             =  +2.90      357  |   +1.43  539 |   +1.47  409 |  +20.28  357 |  California
 379  Khady Leye                =  +2.90      354  |   +3.33   92 |   -0.43 2040 |   +8.93  799 |  NC State
 380  Kendall Puryear           =  +2.89      297  |   +1.38  568 |   +1.52  386 |  +13.74  566 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Riley Makalusky           =  +2.89      185  |   +1.43  538 |   +1.45  422 |  +26.57  189 |  Tennessee
 382  Jayda Brown               =  +2.88      240  |   +0.25 1328 |   +2.63   85 |  +24.57  243 |  Tulane
 383  Breanna Williams          =  +2.88      206  |   +2.84  140 |   +0.04 1553 |  +16.50  475 |  Arizona
 384  Maysen Hill               =  +2.87      280  |   +1.87  378 |   +1.00  680 |  +27.14  180 |  Pittsburgh
 385  Grace McCallop            =  +2.86      199  |   +0.81  897 |   +2.05  206 |  +21.63  312 |  Arkansas
 386  Ines Noguero              =  +2.85      303  |   +1.92  361 |   +0.94  734 |   +4.46 1122 |  Georgia Tech
 387  Gracie Merkle             =  +2.85      231  |   +2.08  315 |   +0.77  857 |  +25.28  221 |  Minnesota
 388  Maya Hernandez            =  +2.84      293  |   +1.28  621 |   +1.56  371 |  +11.68  643 |  LMU (CA)
 389  Mailien Rolf              =  +2.84      306  |   +1.67  439 |   +1.17  563 |  +10.60  697 |  SMU
 390  Anete Adler               =  +2.83      107  |   +1.79  398 |   +1.04  644 |  +27.07  182 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Laura Williams            =  +2.83      192  |   +0.20 1382 |   +2.63   84 |  +26.71  186 |  Southern California
 392  Natasa Tausova            =  +2.83      207  |   +2.12  298 |   +0.70  901 |  +14.44  542 |  San Francisco
 393  Maggie Mendelson          =  +2.82      256  |   +0.29 1285 |   +2.53  100 |   +9.43  761 |  Pepperdine
 394  Mya Babbitt               =  +2.82      279  |   +2.11  304 |   +0.71  891 |  +19.56  376 |  Iowa St.
 395  Syvannah Dawson           =  +2.81      261  |   +2.38  231 |   +0.43 1152 |  +19.02  393 |  St. John's (NY)
 396  Ashanti Fox               =  +2.81      363  |   +1.69  431 |   +1.12  594 |   +7.01  926 |  Elon
 397  Maddyn Greenway           =  +2.81      190  |   +1.56  487 |   +1.25  517 |  +35.81   62 |  Kentucky
 398  Emily Fisher              =  +2.81      167  |   +0.85  875 |   +1.96  237 |  +30.92  121 |  Nebraska
 399  Mia Moore                 =  +2.81      370  |   +1.31  601 |   +1.50  399 |  +18.51  414 |  Clemson
 400  Samantha Voll             =  +2.81      258  |   +1.36  574 |   +1.45  427 |   +7.40  894 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Callin Hake               =  +2.80      312  |   +1.66  447 |   +1.15  577 |  +19.22  388 |  Oklahoma St.
 402  Rhema Collins             =  +2.80      250  |   +1.91  364 |   +0.89  762 |  +13.39  580 |  Texas Tech
 403  Pania Davis               =  +2.80      131  |   +1.95  353 |   +0.85  786 |  +34.79   71 |  Southern California
 404  Meghan Andersen           =  +2.79      355  |   +1.75  413 |   +1.04  649 |   +8.79  803 |  Fairfield
 405  Lulu Twidale              =  +2.78      365  |   +1.85  384 |   +0.94  733 |  +19.33  384 |  California
 406  Prasayus Notoa            =  +2.77      305  |   +1.70  430 |   +1.08  620 |  +20.19  359 |  BYU
 407  Jaya McClure              =  +2.76       98  |   +1.02  757 |   +1.74  305 |  +22.33  295 |  Miami (OH)
 408  Nyla Brooks               =  +2.76      426  |   +2.30  249 |   +0.46 1120 |  +11.84  636 |  North Carolina
 409  Johnea Donahue            =  +2.75      393  |   +3.07  114 |   -0.32 1925 |   +8.14  840 |  Georgetown
 410  Jacey Boesel              =  +2.75      229  |   +1.66  444 |   +1.09  615 |  +16.72  467 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Cali Smallwood            =  +2.75      194  |   +2.57  193 |   +0.17 1417 |  +25.14  228 |  Mississippi St.
 412  Aurora Sørbye             =  +2.74      336  |   +2.74  155 |   +0.01 1586 |  +13.24  589 |  Wake Forest
 413  Ally Sweeney              =  +2.74      414  |   +2.72  158 |   +0.02 1571 |  +14.02  557 |  Richmond
 414  Ayanna Franks             =  +2.74      296  |   +1.89  369 |   +0.84  788 |   +5.82 1013 |  Massachusetts
 415  Raina Tomasicka           =  +2.73      290  |   +0.68  997 |   +2.06  204 |  +14.17  553 |  New Mexico St.
 416  EJ Bender                 =  +2.72      179  |   +2.65  171 |   +0.07 1528 |   +6.98  931 |  Villanova
 417  Alicia Courthiau          =  +2.72      306  |   +2.09  308 |   +0.63  961 |  +17.34  451 |  Wisconsin
 418  Skylar Forbes             =  +2.71      342  |   +2.17  284 |   +0.53 1049 |  +16.49  476 |  West Virginia
 419  Dora Toman                =  +2.70      274  |   +1.53  501 |   +1.17  562 |  +19.08  391 |  Tulsa
 420  Moriah Murray             =  +2.70      348  |   +2.66  170 |   +0.04 1551 |  +11.51  653 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mekhia Chase              =  +2.70      307  |   +2.27  256 |   +0.43 1160 |  +16.27  481 |  Fresno St.
 422  Halle Vice                =  +2.70       98  |   +1.26  632 |   +1.44  431 |  +25.91  203 |  Marquette
 423  Jhai Johnson              =  +2.66      192  |   +1.31  600 |   +1.35  472 |  +30.40  128 |  Vanderbilt
 424  Maya Foz                  =  +2.66      267  |   +1.46  521 |   +1.19  550 |   +9.41  762 |  Grand Canyon
 425  Blessing Adebanjo         =  +2.65      219  |   +0.36 1235 |   +2.29  140 |  +21.35  322 |  Georgia
 426  Emily McElmurry           =  +2.65      262  |   +2.08  312 |   +0.57 1012 |   +8.24  834 |  Eastern Wash.
 427  Alicia Newell             =  +2.65      322  |   +1.63  457 |   +1.01  670 |   +7.72  868 |  George Washington
 428  Destiny Agubata           =  +2.64      417  |   +2.36  235 |   +0.28 1304 |   +7.76  864 |  Georgetown
 429  Ines Garcia Monje         =  +2.64      189  |   +0.87  864 |   +1.77  293 |  +12.48  612 |  Davidson
 430  Kaylah Turner             =  +2.64      335  |   +2.60  183 |   +0.03 1560 |   +6.21  990 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jocelyn Faison            =  +2.64      196  |   +0.80  910 |   +1.84  276 |  +21.57  313 |  Iowa
 432  Caitlin Kramer            =  +2.64      367  |   +1.39  559 |   +1.25  515 |  +15.07  521 |  Colorado St.
 433  Adeang Ring               =  +2.63      180  |   +1.43  542 |   +1.21  544 |  +14.82  530 |  Virginia
 434  Amayah Garcia             =  +2.63      221  |   +2.08  314 |   +0.55 1032 |  +25.77  206 |  Washington
 435  Vittoria Blasigh          =  +2.63      482  |   +2.12  301 |   +0.51 1072 |  +11.44  656 |  UCF
 436  Grace Ezebilo             =  +2.62      365  |   +0.79  915 |   +1.83  280 |   +8.25  832 |  SMU
 437  Kyra Bruyndoncx           =  +2.62      316  |   +1.15  678 |   +1.47  411 |   +6.41  978 |  Davidson
 438  Tori Schlagel             =  +2.61      295  |   +1.48  514 |   +1.13  589 |   +8.80  802 |  South Dakota
 439  Zoe Borter                =  +2.61      280  |   +0.99  775 |   +1.62  348 |  +11.23  663 |  UC Santa Barbara
 440  Saniyah Craig             =  +2.61      321  |   +2.03  332 |   +0.58 1001 |   +6.88  941 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jasia Ross                =  +2.61      181  |   +0.10 1458 |   +2.50  104 |  +15.76  497 |  Austin Peay
 442  Bergan Kinnebrew          =  +2.60      274  |   +1.31  607 |   +1.30  502 |   +2.67 1267 |  UNLV
 443  Kalysta Martin            =  +2.60      194  |   +1.18  663 |   +1.42  439 |   +6.47  972 |  North Texas
 444  Julianna LaMendola        =  +2.60      291  |   +1.80  395 |   +0.80  825 |  +12.76  604 |  Miami (OH)
 445  Isi Etute                 =  +2.59      233  |   +1.78  404 |   +0.81  809 |  +30.78  125 |  Texas
 446  Sitaya Fagan              =  +2.59      186  |   +1.65  450 |   +0.94  728 |  +29.94  136 |  Southern California
 447  Ky'She Lunan              =  +2.59      348  |   +0.84  883 |   +1.75  301 |  +11.13  671 |  NC State
 448  Sophie Swanson            =  +2.59      335  |   +2.59  191 |   -0.00 1596 |   +7.63  871 |  Dayton
 449  Emma Troxell              =  +2.59      174  |   +1.70  428 |   +0.89  760 |  +19.77  369 |  Abilene Christian
 450  Chrysta Narcisse          =  +2.58      316  |   +0.04 1511 |   +2.54   98 |  +13.13  593 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Maya Anderson             =  +2.58      117  |   +0.42 1184 |   +2.16  173 |  +32.53   97 |  Ole Miss
 452  Amber Tretter             =  +2.58      262  |   +1.20  655 |   +1.38  460 |  +14.19  551 |  Miami (OH)
 453  Olivia Jones              =  +2.58      315  |   +1.62  460 |   +0.95  716 |  +25.04  230 |  Vanderbilt
 454  Alancia Ramsey            =  +2.57      290  |   +1.48  512 |   +1.09  614 |  +22.20  298 |  Pittsburgh
 455  Heather Baymon            =  +2.56      280  |   +2.01  338 |   +0.56 1024 |   +2.83 1257 |  Northern Colo.
 456  Zawadi Ogot               =  +2.56      224  |   +0.91  833 |   +1.65  337 |  +17.96  434 |  Fresno St.
 457  Kristina Ouimette         =  +2.56      260  |   +2.18  282 |   +0.37 1209 |   +6.14  996 |  Green Bay
 458  Tayla Thomas              =  +2.55      219  |   +2.03  329 |   +0.52 1068 |  +24.88  231 |  Minnesota
 459  Macie Arzner              =  +2.55      198  |   +1.13  693 |   +1.43  435 |  +25.53  212 |  Pittsburgh
 460  Mataya Gayle              =  +2.55      308  |   +2.58  192 |   -0.03 1617 |   +9.00  788 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Emilee Skinner            =  +2.55      164  |   +1.22  646 |   +1.32  485 |  +17.25  454 |  Duke
 462  Kimora Fields             =  +2.53      210  |   +1.94  356 |   +0.58  991 |  +22.99  279 |  Clemson
 463  Tiffany Barbosa           =  +2.52      152  |   +2.35  239 |   +0.17 1424 |  +14.19  550 |  Portland
 464  Ja'Quoia Jones-Brown      =  +2.52      228  |   +1.73  417 |   +0.78  839 |  +15.86  493 |  James Madison
 465  Jaylah Lampley            =  +2.52      371  |   +1.40  552 |   +1.11  598 |  +19.64  373 |  Rutgers
 466  Ines Goryanova            =  +2.51      169  |   +1.96  347 |   +0.55 1036 |  +34.74   72 |  Baylor
 467  Lourdes Da Silva Costa    =  +2.51      372  |   +0.92  829 |   +1.59  363 |   +9.01  787 |  George Mason
 468  Gabby Grantham-Medley     =  +2.50      307  |   +1.95  351 |   +0.55 1031 |  +10.41  708 |  Duquesne
 469  Ksenija Scepanovic        =  +2.50      330  |   +0.52 1115 |   +1.98  232 |   +4.46 1123 |  Seton Hall
 470  Mariah Clayton            =  +2.48      280  |   +1.60  472 |   +0.89  764 |  +14.48  541 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Maggie Warpus             =  +2.48      201  |   +0.68  999 |   +1.80  288 |   +8.77  804 |  Oregon St.
 472  Martina Anyango           =  +2.48      229  |   +1.53  500 |   +0.95  722 |  +15.57  502 |  Texas Tech
 473  Queen Ikhiuwu             =  +2.47      192  |   +0.55 1088 |   +1.92  250 |  +15.92  491 |  Rhode Island
 474  LA Sneed                  =  +2.47      216  |   +2.30  252 |   +0.17 1419 |  +26.12  199 |  Oklahoma St.
 475  Dee Alexander             =  +2.47      247  |   +2.28  255 |   +0.19 1397 |  +12.22  623 |  Cincinnati
 476  Mafalda Monteiro          =  +2.46      222  |   +0.70  979 |   +1.76  298 |   +7.47  887 |  Bowling Green
 477  Jadyn Donovan             =  +2.46       95  |   +0.60 1043 |   +1.86  267 |  +25.52  213 |  Duke
 478  Louann Battiston          =  +2.46      412  |   +0.07 1486 |   +2.38  121 |  +13.08  594 |  Rice
 479  Cyanne Coe                =  +2.45      232  |   +0.37 1227 |   +2.09  191 |  +10.88  680 |  Fairfield
 480  Mariam Traore             =  +2.45      155  |   +2.24  263 |   +0.21 1375 |  +24.79  237 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Caya Smith                =  +2.45      305  |   +1.75  416 |   +0.71  897 |  +25.16  226 |  Oklahoma
 482  Kambree Taylor            =  +2.45      261  |   +0.96  799 |   +1.49  401 |  +19.94  366 |  BYU
 483  Taylor Henderson          =  +2.45      362  |   +2.37  232 |   +0.08 1519 |  +10.72  690 |  Purdue
 484  Grace Kingery             =  +2.45      364  |   +1.08  719 |   +1.37  464 |   -1.93 1622 |  Ball St.
 485  Delanie Hill              =  +2.45      335  |   +2.02  336 |   +0.43 1154 |  +11.21  664 |  Rhode Island
 486  Aaliyah Roberson          =  +2.44      329  |   +2.89  135 |   -0.44 2049 |  +26.99  183 |  Alabama
 487  Kayla Nelms               =  +2.44      176  |   +2.52  209 |   -0.08 1662 |  +31.17  116 |  Baylor
 488  BO.FROST                  =  +2.44       98  |   +1.19  659 |   +1.25  516 |  +24.87  233 |  Georgetown
 489  Lauren Whittaker          =  +2.44      319  |   +1.25  636 |   +1.19  554 |   +6.76  954 |  Gonzaga
 490  Leah Philpotts            =  +2.44      228  |   -0.44 1973 |   +2.88   54 |  +11.75  642 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Sa'Myah Smith             =  +2.43      268  |   +1.78  403 |   +0.65  944 |  +23.17  274 |  Oklahoma
 492  Lilly Williams            =  +2.43      119  |   +1.35  580 |   +1.08  622 |  +32.37   98 |  Michigan St.
 493  Sa'Mya Wyatt              =  +2.43      307  |   +1.89  370 |   +0.54 1047 |  +17.89  436 |  St. John's (NY)
 494  Leah Brooks               =  +2.43      179  |   +0.84  881 |   +1.59  364 |  +33.53   87 |  Alabama
 495  Kelsey Joens              =  +2.42      341  |   +1.32  597 |   +1.10  603 |   +1.63 1341 |  Villanova
 496  Marie Outlay              =  +2.42      318  |   +0.73  953 |   +1.69  321 |   +4.67 1098 |  Detroit Mercy
 497  Sharni Reisinger          =  +2.41      284  |   +0.38 1221 |   +2.03  213 |   +9.28  770 |  Davidson
 498  Martina Borrellas         =  +2.41      278  |   +1.88  373 |   +0.52 1067 |  +12.14  627 |  Rhode Island
 499  Saniyah King              =  +2.41      307  |   +0.21 1370 |   +2.19  169 |   +3.28 1221 |  Seton Hall
 500  Danielle Osho             =  +2.40      284  |   +0.98  779 |   +1.42  438 |  +13.57  572 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Aniah Smith               =  +2.40      220  |   +2.72  160 |   -0.32 1924 |   -0.37 1495 |  Jacksonville
 502  Lauren Olsen              =  +2.40      320  |   +2.62  179 |   -0.22 1808 |   +7.60  878 |  California Baptist
 503  Tiara Thompson            =  +2.39      191  |   +0.38 1220 |   +2.01  221 |  +15.45  507 |  UNCW
 504  Lily Carmody              =  +2.39      388  |   +1.65  452 |   +0.74  867 |   +6.71  957 |  Northwestern
 505  Jordan Hunter             =  +2.39      324  |   +1.06  728 |   +1.32  484 |   +6.99  928 |  Memphis
 506  Lucía Martínez López      =  +2.38      196  |   +1.04  744 |   +1.35  474 |  +15.20  516 |  Miami (OH)
 507  Jess Ross                 =  +2.38      246  |   +1.61  468 |   +0.77  849 |   +4.97 1075 |  Massachusetts
 508  Kyndal Walker             =  +2.38      196  |   +0.99  776 |   +1.39  453 |   +0.19 1457 |  Georgia Tech
 509  Mary-Anna Asare           =  +2.38      383  |   +2.05  325 |   +0.33 1256 |   +8.70  808 |  Virginia
 510  Olivia Anderson           =  +2.38      159  |   +0.78  925 |   +1.60  360 |  +15.87  492 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Emily McDonald            =  +2.37      192  |   +2.04  326 |   +0.33 1254 |  +33.83   85 |  Kentucky
 512  Kendall Bennett           =  +2.37      401  |   +1.67  438 |   +0.70  905 |   +1.83 1320 |  Binghamton
 513  Mary Ashley Stevenson     =  +2.37      354  |   +0.94  817 |   +1.43  432 |   +7.25  906 |  Columbia
 514  Aniah Alexis              =  +2.35      387  |   +0.42 1185 |   +1.93  247 |  +13.32  586 |  Rice
 515  Jasmine Bascoe            =  +2.34      432  |   +1.95  349 |   +0.39 1195 |   +1.21 1370 |  Villanova
 516  Blanca Thomas             =  +2.33      192  |   +0.83  884 |   +1.50  396 |  +15.68  500 |  North Carolina
 517  Deniya Prawl              =  +2.33      150  |   +0.24 1334 |   +2.09  189 |  +30.08  133 |  Louisville
 518  Logyn Greer               =  +2.33      288  |   +1.03  753 |   +1.30  497 |  +15.28  512 |  Colorado
 519  Addy Brown                =  +2.33      255  |   +1.33  590 |   +1.00  682 |  +18.08  429 |  UCLA
 520  Ella Bobe                 =  +2.33      161  |   +1.86  381 |   +0.46 1114 |   -0.04 1474 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  MacKenzie Givens          =  +2.32      300  |   +1.87  376 |   +0.45 1126 |   +8.12  846 |  Marquette
 522  Alexa Kinas               =  +2.32      355  |   +0.31 1272 |   +2.01  225 |  +17.79  438 |  Tulsa
 523  Bella Flemings            =  +2.32      217  |   +1.16  673 |   +1.16  567 |  +13.43  578 |  Duke
 524  S'Mya Nichols             =  +2.32      377  |   +1.41  551 |   +0.91  746 |  +10.23  718 |  Kansas
 525  Tutu Clayton              =  +2.32      355  |   +1.50  508 |   +0.81  806 |  +10.33  713 |  UIC
 526  Knisha Godfrey            =  +2.31      191  |   +1.09  714 |   +1.22  536 |  +29.22  146 |  Ole Miss
 527  Allison Heathcock         =  +2.31      309  |   +0.85  878 |   +1.46  415 |   +2.39 1276 |  Creighton
 528  Meadow Roland             =  +2.31      249  |   +1.10  713 |   +1.21  542 |   +2.54 1270 |  UNLV
 529  Charnelle Hoof            =  +2.31      261  |   +0.41 1196 |   +1.90  257 |   +3.70 1187 |  Nicholls
 530  Lilah Moore               =  +2.30      182  |   +0.31 1275 |   +1.99  229 |   +3.76 1184 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Gabby Spink               =  +2.30      235  |   +0.78  921 |   +1.52  384 |   +8.96  793 |  Saint Louis
 532  Riley Weiss               =  +2.29      438  |   +2.46  217 |   -0.16 1738 |   +6.16  994 |  Columbia
 533  Katie Vasecka             =  +2.29      276  |   +1.99  342 |   +0.30 1293 |   +1.32 1361 |  South Dakota St.
 534  Alexia Bujold             =  +2.29      372  |   +1.10  712 |   +1.19  556 |   +1.73 1334 |  UAlbany
 535  Lauryn Madsen             =  +2.28      255  |   +1.07  724 |   +1.21  540 |   +8.18  838 |  UC Irvine
 536  Lilli Onnela              =  +2.28      284  |   +0.68  991 |   +1.60  355 |   +4.05 1162 |  Davidson
 537  Lilyana Fontcha           =  +2.28      212  |   +0.01 1550 |   +2.27  147 |  +14.52  539 |  New Mexico St.
 538  Madalena Amaro            =  +2.27      323  |   +0.40 1200 |   +1.87  264 |  +10.16  724 |  Monmouth
 539  Sara Caetano              =  +2.27      269  |   +1.65  451 |   +0.62  965 |   +4.26 1141 |  Bowling Green
 540  Brooke Walker             =  +2.27      150  |   +1.46  522 |   +0.81  815 |  +21.82  305 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Brooke Coffey             =  +2.27      131  |   +0.38 1218 |   +1.89  261 |  +38.57   45 |  Alabama
 542  Milena Lund               =  +2.27      192  |   +1.70  429 |   +0.57 1004 |  +10.06  729 |  UMass Lowell
 543  Carter McCray             =  +2.26      127  |   +1.58  479 |   +0.68  920 |  +30.95  120 |  Michigan St.
 544  Tatum West                =  +2.26      259  |   +1.13  690 |   +1.13  584 |   +1.87 1316 |  Northern Colo.
 545  Peyton Gerdes             =  +2.25      364  |   +1.10  709 |   +1.15  573 |   +9.52  755 |  High Point
 546  Taylee Chirrick           =  +2.25      236  |   +0.81  902 |   +1.45  424 |   +6.43  974 |  Montana St.
 547  Hannah Wickstrom          =  +2.25      403  |   +2.09  309 |   +0.16 1426 |  +10.25  716 |  Purdue
 548  Anna Shreeve              =  +2.24      257  |   -0.54 2050 |   +2.78   66 |   +7.24  907 |  Utah Valley
 549  Ja'Kyah Smith             =  +2.24      269  |   +0.50 1131 |   +1.74  304 |  +21.31  325 |  Tulane
 550  Amiya Joyner              =  +2.24      191  |   +1.80  393 |   +0.44 1139 |  +28.65  153 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Sophie Glancey            =  +2.23      338  |   +2.71  161 |   -0.47 2082 |   +4.60 1106 |  Santa Clara
 552  Alexis Bordas             =  +2.23      121  |   +0.83  886 |   +1.40  450 |  +29.21  147 |  West Virginia
 553  Brittani Wells            =  +2.22      367  |   +1.11  701 |   +1.11  599 |  +16.16  486 |  Louisiana Tech
 554  Ana Pinheiro              =  +2.22      256  |   +0.90  848 |   +1.32  488 |  +15.83  495 |  Idaho
 555  Lily Zeinstra             =  +2.21      387  |   +1.67  442 |   +0.54 1043 |   -0.16 1481 |  FGCU
 556  Gracie Grzesk             =  +2.21      183  |   +2.80  148 |   -0.59 2186 |   +8.94  797 |  Green Bay
 557  Joy Egbuna                =  +2.20      106  |   +1.43  543 |   +0.78  845 |  +28.25  159 |  Florida St.
 558  Ella Uriarte              =  +2.20      311  |   +1.15  677 |   +1.05  639 |  +13.96  559 |  Idaho
 559  Crystal Henderson         =  +2.20      397  |   +1.12  698 |   +1.07  624 |  +20.47  350 |  Texas St.
 560  Brooke Zartman            =  +2.19      160  |   -0.12 1650 |   +2.31  136 |  +20.41  352 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Kennedy Austin            =  +2.18      255  |   +1.47  520 |   +0.71  888 |  +11.68  644 |  UMBC
 562  Ella Weaver               =  +2.18      311  |   +0.68  988 |   +1.50  392 |   +5.12 1059 |  Toledo
 563  Divine Dibula             =  +2.18      252  |   +1.48  517 |   +0.71  896 |   +9.73  743 |  Monmouth
 564  Tyreona Sibley            =  +2.17      214  |   +1.13  689 |   +1.04  642 |  +19.24  385 |  Georgia
 565  Cristina Parrella         =  +2.17      140  |   +0.60 1045 |   +1.58  368 |  +13.66  568 |  Princeton
 566  Aina Cargol               =  +2.17      370  |   +0.68  990 |   +1.49  403 |   +9.53  754 |  San Francisco
 567  Jacy Weisbrod             =  +2.17      147  |   +0.95  806 |   +1.21  538 |  +25.17  224 |  Butler
 568  Mady Cartwright           =  +2.17      295  |   +0.77  932 |   +1.40  451 |  +18.09  428 |  Tulsa
 569  Allie Turner              =  +2.16      387  |   +0.78  929 |   +1.39  455 |   +5.29 1049 |  Gonzaga
 570  Alisha Peavy              =  +2.16      260  |   +0.83  887 |   +1.33  481 |  +18.35  418 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Eva Hamlil                =  +2.16      209  |   +1.02  760 |   +1.14  580 |  +14.34  547 |  New Mexico St.
 572  Nylah Wilson              =  +2.15      194  |   +0.52 1107 |   +1.63  346 |  +18.07  430 |  West Virginia
 573  Trystan James             =  +2.15      285  |   +2.55  202 |   -0.40 2001 |   +2.35 1278 |  UNLV
 574  Clarence Djuela           =  +2.15      102  |   +0.69  983 |   +1.46  421 |  +22.63  288 |  Georgetown
 575  Shayla Smith              =  +2.14      335  |   +1.19  656 |   +0.95  721 |   +6.06  999 |  Temple
 576  Maya Braxton-Young        =  +2.14      298  |   +0.85  879 |   +1.29  505 |   +9.35  763 |  New Hampshire
 577  Kaleo Anderson            =  +2.14      220  |   +0.66 1011 |   +1.48  406 |  +22.71  286 |  Virginia Tech
 578  Divine Bourrage           =  +2.13      106  |   +1.15  680 |   +0.99  694 |  +38.72   43 |  Illinois
 579  Thalia Shepard            =  +2.13      230  |   +0.01 1543 |   +2.12  185 |   +1.96 1306 |  Towson
 580  JBionna Robinson          =  +2.13       97  |   +0.26 1322 |   +1.88  263 |  +20.68  346 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Delaney Gibb              =  +2.13      298  |   +1.59  474 |   +0.54 1048 |  +18.56  411 |  BYU
 582  Shailyn Pinkney           =  +2.12      124  |   +0.38 1219 |   +1.74  303 |  +10.10  726 |  Seton Hall
 583  Nadia Moore               =  +2.12      372  |   +1.67  440 |   +0.45 1128 |   +9.89  735 |  Duquesne
 584  Halli Poock               =  +2.11      383  |   +3.49   77 |   -1.37 2778 |  +10.83  683 |  Murray St.
 585  Dymonique Maxie           =  +2.11      216  |   +1.52  504 |   +0.60  983 |   +9.13  782 |  UC San Diego
 586  Jianna Morris             =  +2.11      385  |   +2.57  194 |   -0.46 2071 |  +12.15  625 |  Arkansas
 587  Dani Carnegie             =  +2.11      313  |   +1.49  511 |   +0.62  966 |  +19.00  396 |  Iowa
 588  Tahys Da Silva            =  +2.10      275  |   +0.51 1124 |   +1.60  361 |  +13.34  584 |  Texas Tech
 589  Leia Edwards              =  +2.10      207  |   +1.59  473 |   +0.51 1076 |   +1.07 1381 |  Lehigh
 590  Maddy Skorupski           =  +2.10      360  |   +2.14  296 |   -0.04 1629 |   +3.98 1166 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Saniya Burks              =  +2.10      359  |   +1.34  588 |   +0.76  860 |  +20.39  353 |  Texas St.
 592  Alyssa Ervin              =  +2.10      364  |   +1.59  477 |   +0.51 1074 |  +11.50  655 |  Furman
 593  Zania Socka-Nguemen       =  +2.10      267  |   +1.04  746 |   +1.06  635 |  +20.95  337 |  Indiana
 594  Abigail Wright            =  +2.09      350  |   +1.11  702 |   +0.98  697 |   +5.08 1065 |  Harvard
 595  Kailyn Fields             =  +2.08      269  |   +1.07  725 |   +1.02  667 |   +1.93 1309 |  Radford
 596  McKenzie Mathurin         =  +2.08      417  |   +3.43   81 |   -1.35 2764 |  +10.55  699 |  Missouri
 597  Arianna Roberson          =  +2.07      186  |   +0.91  841 |   +1.17  566 |  +12.93  599 |  Duke
 598  Koko Akridge              =  +2.06      357  |   -0.02 1576 |   +2.09  192 |   +7.61  876 |  Sacramento St.
 599  Keira Lindemans           =  +2.06      130  |   +1.77  410 |   +0.29 1300 |   +7.99  853 |  Oregon St.
 600  Taylor Young              =  +2.05      326  |   +1.94  355 |   +0.11 1483 |   +4.20 1147 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Natalya Hodge             =  +2.05      279  |   +0.60 1039 |   +1.45  426 |  +13.65  569 |  Missouri
 602  Jamisyn Stinson           =  +2.05      226  |   +2.25  258 |   -0.21 1791 |   +2.49 1272 |  North Florida
 603  Jaecy Eggers              =  +2.05      301  |   +2.22  274 |   -0.17 1748 |   +5.71 1025 |  Eastern Wash.
 604  Blair Baugus              =  +2.05      424  |   +0.28 1295 |   +1.76  296 |   +4.50 1118 |  Middle Tenn.
 605  Addison Carr              =  +2.04      129  |   +0.80  911 |   +1.24  521 |  +26.82  185 |  Texas St.
 606  Nyadieng Yiech            =  +2.04      340  |   +1.35  581 |   +0.69  919 |   +6.72  956 |  Grand Canyon
 607  Adja Kane                 =  +2.03      327  |   +1.56  490 |   +0.47 1099 |   +9.26  773 |  SMU
 608  Edessa Noyan              =  +2.02      138  |   +2.22  270 |   -0.20 1781 |  +31.51  108 |  Nebraska
 609  Katie Reed                =  +2.02      168  |   +1.60  469 |   +0.42 1168 |  +18.54  412 |  Murray St.
 610  Hailey Adams              =  +2.02      398  |   -0.20 1725 |   +2.22  162 |  +12.49  611 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kylee Fox                 =  +2.02      309  |   +2.89  134 |   -0.87 2440 |   +5.20 1055 |  Santa Clara
 612  Molly Lavin               =  +2.02      235  |   +0.87  863 |   +1.15  578 |   +6.92  938 |  Drexel
 613  Libby Hutton              =  +2.02      301  |   +2.46  215 |   -0.44 2045 |   +4.25 1143 |  Boise St.
 614  Yu Han Lin                =  +2.02      321  |   +1.23  643 |   +0.79  837 |   +5.04 1070 |  Marquette
 615  Doneelah Washington       =  +2.02      262  |   +0.92  832 |   +1.10  604 |  +23.93  257 |  Ole Miss
 616  Heidi Williams            =  +2.01      286  |   +0.91  835 |   +1.09  609 |  +10.39  710 |  UMBC
 617  McKenna Johnson           =  +2.00      251  |   +1.66  446 |   +0.35 1235 |   +5.26 1051 |  Green Bay
 618  Kaety L'Amoreaux          =  +2.00      410  |   +2.06  320 |   -0.06 1648 |   +7.04  922 |  Fairfield
 619  Macie Mays                =  +2.00      282  |   +0.87  860 |   +1.13  591 |   +8.61  812 |  Missouri St.
 620  Gina Davorija             =  +2.00      374  |   +3.30   94 |   -1.30 2740 |   +8.20  837 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Somto Okafor              =  +2.00       94  |   +0.83  889 |   +1.17  564 |  +24.45  247 |  UCLA
 622  Phoenix Stotijn           =  +2.00      271  |   +0.37 1229 |   +1.63  345 |  +13.44  577 |  Auburn
 623  Johanna Potter            =  +1.99      217  |   -0.05 1605 |   +2.05  208 |   +9.87  736 |  Stony Brook
 624  Júlia Garcia Roig         =  +1.99      313  |   +0.37 1222 |   +1.62  350 |   +4.98 1074 |  Drexel
 625  Sarah Rambus              =  +1.99      301  |   +0.90  849 |   +1.10  608 |  +14.63  536 |  Syracuse
 626  Jaida Civil               =  +1.99      287  |   +1.06  734 |   +0.93  737 |  +22.52  291 |  Ole Miss
 627  Brooke Carlson            =  +1.99      185  |   +1.11  704 |   +0.87  770 |  +25.14  229 |  Washington
 628  Kierra Merchant           =  +1.98      224  |   +0.60 1046 |   +1.39  454 |   +0.51 1430 |  UTSA
 629  Laniah Wills              =  +1.98      186  |   +2.55  199 |   -0.57 2164 |  +22.60  289 |  Butler
 630  Journee Hampton           =  +1.98      264  |   +0.97  787 |   +1.01  672 |   +4.45 1124 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Tyi Skinner               =  +1.98      277  |   +0.94  811 |   +1.04  646 |  +14.68  533 |  Syracuse
 632  Dally Moreno              =  +1.97      141  |   +1.45  530 |   +0.52 1065 |   +8.23  835 |  Howard
 633  Olivia Tucker             =  +1.97       93  |   +1.18  665 |   +0.79  829 |  +27.64  169 |  St. John's (NY)
 634  GiGi Battle               =  +1.94      179  |   +1.51  506 |   +0.43 1156 |  +23.78  258 |  Indiana
 635  Caitlyn Martin            =  +1.94      172  |   -0.15 1676 |   +2.08  193 |  +15.85  494 |  Fordham
 636  Makayla Presser-Palmer    =  +1.93      301  |   +0.53 1104 |   +1.40  447 |   +9.15  780 |  Arizona
 637  Maddie Cox                =  +1.93       92  |   +0.48 1143 |   +1.45  423 |  +21.36  320 |  NC State
 638  Alyssa Latham             =  +1.92      236  |   +1.60  470 |   +0.31 1271 |  +20.91  340 |  Virginia Tech
 639  Jaeden Pratt              =  +1.92      243  |   +0.87  862 |   +1.04  641 |  +14.62  537 |  Illinois St.
 640  Lala Woods                =  +1.91      171  |   +1.43  537 |   +0.48 1095 |   +6.99  927 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Asha Sra                  =  +1.91      182  |   +0.04 1520 |   +1.87  265 |  +21.26  326 |  Tulane
 642  Laura Vilcinskas          =  +1.91      137  |   +1.54  497 |   +0.37 1220 |  +32.65   94 |  TCU
 643  Elisa Mevius              =  +1.91      344  |   +1.46  524 |   +0.45 1132 |   +3.82 1181 |  Green Bay
 644  Tateyoina Harris          =  +1.90      261  |   +0.76  936 |   +1.14  581 |   +4.67 1099 |  Coastal Carolina
 645  Alyssa Jackson            =  +1.90      209  |   +1.09  715 |   +0.81  811 |   +9.08  784 |  San Diego St.
 646  Karina Bystry             =  +1.90      223  |   +0.91  836 |   +0.99  691 |  +21.32  323 |  Butler
 647  Skye Owen                 =  +1.90      209  |   +0.90  842 |   +0.99  686 |  +14.00  558 |  Florida
 648  Daniah Trammell           =  +1.90      212  |   +0.40 1208 |   +1.50  391 |  +15.45  508 |  Arkansas
 649  Sintija Aukštikalnytė     =  +1.89      196  |   +1.80  392 |   +0.09 1500 |  +15.51  506 |  Virginia
 650  Lydia Chatira             =  +1.89      375  |   +1.50  509 |   +0.39 1193 |   +4.80 1088 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Clare Valentine           =  +1.89      245  |   +0.35 1241 |   +1.54  377 |   +7.29  902 |  Idaho St.
 652  Kaylinn Bethea            =  +1.89      198  |   +2.12  300 |   -0.23 1814 |   +0.43 1439 |  Saint Joseph's
 653  Michelle Ugwah            =  +1.89      177  |   +0.29 1291 |   +1.60  356 |   +8.37  823 |  Eastern Ky.
 654  Manuella Alves            =  +1.89      129  |   +0.94  813 |   +0.95  719 |  +35.06   67 |  Illinois
 655  Taylor Wilson             =  +1.88      291  |   +0.55 1086 |   +1.33  480 |   +4.90 1080 |  Army West Point
 656  Magdalena Winter          =  +1.88      241  |   -0.28 1805 |   +2.16  172 |  +11.10  672 |  UIC
 657  Riley Grohman             =  +1.88      192  |   +1.15  683 |   +0.74  873 |  +15.16  517 |  Abilene Christian
 658  Khia Miller               =  +1.88      408  |   +1.46  523 |   +0.42 1167 |   +7.45  890 |  Georgetown
 659  Grace McDonough           =  +1.88      278  |   +1.62  461 |   +0.26 1337 |  +12.12  629 |  James Madison
 660  Asani Ceaser              =  +1.87      205  |   +1.34  587 |   +0.52 1066 |   +6.08  998 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Natalia Chavez            =  +1.86      139  |   +2.03  331 |   -0.17 1747 |  +17.53  446 |  Abilene Christian
 662  Zoey Ward                 =  +1.86      489  |   +2.03  334 |   -0.17 1749 |   +5.81 1014 |  DePaul
 663  Jasleen Green             =  +1.86      307  |   +2.84  142 |   -0.98 2538 |   +8.96  794 |  Arizona
 664  Ashlyn Rean               =  +1.86      266  |   +0.78  919 |   +1.07  625 |  +15.33  510 |  Fresno St.
 665  Kinley Asp                =  +1.85      373  |   +1.78  406 |   +0.08 1520 |   +4.84 1083 |  Marquette
 666  Key Roseby                =  +1.85      390  |   +2.07  317 |   -0.22 1804 |  +11.81  639 |  UCF
 667  Lilly Taulelei            =  +1.85      201  |   +0.82  893 |   +1.02  656 |  +15.16  518 |  Rice
 668  Brianna McDermott         =  +1.84      218  |   +1.21  652 |   +0.63  958 |   +1.92 1311 |  Holy Cross
 669  Lauryn Swann              =  +1.84      153  |   +0.12 1446 |   +1.72  311 |  +27.40  174 |  Rutgers
 670  Caitlyn Kramer            =  +1.84      285  |   +0.98  782 |   +0.87  777 |   +1.80 1325 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Camryn Runner             =  +1.84      356  |   +1.56  488 |   +0.28 1307 |  +13.31  587 |  Colorado St.
 672  Ella Riggs                =  +1.84      162  |   +0.96  801 |   +0.88  769 |   -4.88 1865 |  Oakland
 673  Breona Hurd               =  +1.83      341  |   +1.72  421 |   +0.11 1481 |   +8.93  798 |  Virginia
 674  Maya Aguilar              =  +1.83      218  |   +0.95  808 |   +0.88  767 |   -2.86 1697 |  Mercyhurst
 675  Raegan McCowan            =  +1.83      418  |   +2.37  234 |   -0.54 2143 |   +9.55  750 |  Houston
 676  McKenna Murphy            =  +1.82      332  |   +1.39  560 |   +0.43 1145 |  +13.86  562 |  Colorado St.
 677  Eva Ruse                  =  +1.81      331  |   +1.89  371 |   -0.07 1659 |   +4.70 1096 |  San Diego
 678  Allison Kaminski          =  +1.81       96  |   +1.56  489 |   +0.25 1341 |   -2.01 1631 |  FDU
 679  LaNae' Corbett            =  +1.80      243  |   -0.39 1931 |   +2.19  167 |   +8.13  843 |  Elon
 680  Ella Johnson              =  +1.80      160  |   -0.24 1769 |   +2.04  209 |   +6.63  960 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Brooklynn Haywood         =  +1.80      293  |   +1.24  638 |   +0.55 1029 |  +12.44  616 |  Oregon
 682  Alana Reddy               =  +1.80      218  |   +0.07 1493 |   +1.73  310 |   -0.37 1494 |  Lehigh
 683  Trynce Taylor             =  +1.79      206  |   -0.46 1992 |   +2.25  152 |  +14.42  544 |  James Madison
 684  Kate Novik                =  +1.79      278  |   +0.40 1201 |   +1.39  452 |  +13.87  561 |  South Fla.
 685  Louis Volker              =  +1.79      417  |   +1.64  456 |   +0.15 1435 |   +8.05  851 |  DePaul
 686  Chelby Jordan             =  +1.79      330  |   +1.77  409 |   +0.02 1576 |   -3.86 1779 |  Belmont
 687  Lauren Jacobs             =  +1.78      173  |   +0.71  965 |   +1.07  631 |  +25.47  214 |  Ole Miss
 688  Tabitha Betson            =  +1.78      194  |   +0.89  851 |   +0.89  763 |  +27.73  166 |  Michigan St.
 689  Jalynn Bristow            =  +1.77      366  |   +0.12 1447 |   +1.66  334 |  +10.50  702 |  Texas Tech
 690  Ivana Krajina             =  +1.77      105  |   +0.27 1304 |   +1.50  394 |  +21.07  333 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Erica Moon                =  +1.77      308  |   +0.67 1006 |   +1.10  605 |   +3.68 1190 |  Georgia Tech
 692  Taliyah Parker            =  +1.76      183  |   -0.10 1637 |   +1.86  268 |  +12.38  618 |  Florida
 693  Alyssa Sand               =  +1.76      278  |   +0.51 1117 |   +1.25  519 |   +4.71 1094 |  St. Thomas (MN)
 694  Baylee Lowder             =  +1.76      179  |   +1.13  696 |   +0.63  960 |   +4.22 1145 |  Coastal Carolina
 695  Evelina Otto              =  +1.76      186  |   +1.41  550 |   +0.35 1231 |  +16.19  484 |  Utah
 696  Kathy Kersaint            =  +1.76      301  |   +0.52 1111 |   +1.24  524 |   +7.87  860 |  Monmouth
 697  Mya Pauldo                =  +1.76      257  |   -0.36 1897 |   +2.12  183 |  +18.86  402 |  Rutgers
 698  Xamiya Walton             =  +1.75      231  |   +1.44  532 |   +0.31 1273 |   +6.38  980 |  Northwestern
 699  Gabby White               =  +1.75      271  |   +1.61  465 |   +0.14 1447 |  +13.67  567 |  North Carolina
 700  Whitley Rogers            =  +1.75      261  |   +1.90  365 |   -0.15 1735 |  +12.09  631 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Avery Wagner              =  +1.75      284  |   +0.51 1119 |   +1.24  525 |   +3.99 1165 |  Purdue Fort Wayne
 702  Desrae Kyles              =  +1.75      186  |   +0.37 1223 |   +1.38  462 |  +21.94  301 |  Ole Miss
 703  Kayla King                =  +1.75      180  |   +0.85  874 |   +0.89  757 |  +14.63  535 |  Houston
 704  Jillian Huerter           =  +1.75      278  |   +1.37  569 |   +0.37 1210 |   +7.37  897 |  Fairfield
 705  Kyla Abraham              =  +1.74      127  |   +0.57 1075 |   +1.18  559 |  +29.54  142 |  Baylor
 706  Ann Zachariah             =  +1.74      256  |   +1.24  639 |   +0.50 1081 |  +11.19  667 |  VCU
 707  Kaniya Boyd               =  +1.74      370  |   +0.52 1110 |   +1.22  534 |   +6.90  940 |  Texas A&M
 708  Dani Ceseretti            =  +1.74      372  |   +2.05  323 |   -0.31 1918 |   +1.18 1375 |  Villanova
 709  Mary Hollensteiner        =  +1.74      165  |   +0.60 1038 |   +1.13  585 |   +8.66  811 |  Harvard
 710  Morgan Stewart            =  +1.74      301  |   +1.63  458 |   +0.10 1486 |  +15.82  496 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ayanna Patterson          =  +1.73       94  |   +1.27  630 |   +0.46 1115 |  +38.71   44 |  Kentucky
 712  Niamya Holloway           =  +1.72      245  |   +0.05 1508 |   +1.68  326 |   +2.34 1279 |  Creighton
 713  Vanessa Harris            =  +1.72      350  |   +1.06  730 |   +0.66  940 |   +9.22  776 |  Florida
 714  Rhian Stokes              =  +1.72      127  |   -0.01 1565 |   +1.73  309 |   +2.27 1283 |  Saint Joseph's
 715  Alice Veilleux            =  +1.72      351  |   +1.45  526 |   +0.27 1321 |   +0.85 1400 |  Bradley
 716  Aaliyah Blanchard         =  +1.72      365  |   +0.28 1296 |   +1.44  430 |   +3.84 1179 |  Middle Tenn.
 717  Mallory Heyer             =  +1.72      357  |   +1.59  475 |   +0.13 1455 |  +13.33  585 |  Oregon
 718  Inia Jones                =  +1.72      262  |   +2.08  313 |   -0.36 1963 |   +5.07 1066 |  Bradley
 719  Amber Bullard             =  +1.71      257  |   +0.55 1091 |   +1.16  568 |   +9.65  745 |  Cincinnati
 720  Vanessa McManus           =  +1.71      190  |   +1.31  603 |   +0.40 1185 |  +10.68  693 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Hila Karsh                =  +1.71      178  |   +1.16  672 |   +0.55 1039 |   +8.21  836 |  Xavier
 722  Brooklynn Renn            =  +1.70      248  |   +1.27  626 |   +0.43 1149 |  +11.15  669 |  Kansas
 723  Candace Kpetikou          =  +1.70      333  |   +1.10  707 |   +0.60  982 |  +12.33  620 |  UCF
 724  Harissoum Coulibaly       =  +1.70      232  |   +0.89  850 |   +0.81  817 |  +19.22  387 |  Tennessee
 725  Averie Lower              =  +1.70      183  |   +1.01  764 |   +0.69  917 |  +23.24  271 |  Arizona St.
 726  Keslyn Secrist            =  +1.69      327  |   +2.03  330 |   -0.34 1946 |  +11.26  662 |  Murray St.
 727  Sinai Douglas             =  +1.69      229  |   +1.38  567 |   +0.31 1276 |   -1.63 1606 |  FGCU
 728  Ja'Kahla Craft            =  +1.69      384  |   +0.97  790 |   +0.72  887 |   +1.21 1369 |  Seton Hall
 729  Izzie Harms               =  +1.68      122  |   +0.03 1527 |   +1.65  336 |  +11.03  676 |  Boise St.
 730  Yohana Fami               =  +1.67      176  |   -0.57 2078 |   +2.24  155 |  +19.01  395 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Vivian Iwuchukwu          =  +1.67      333  |   +2.01  339 |   -0.33 1939 |   +9.06  785 |  Florida
 732  Karisma Flores            =  +1.67      192  |   +0.54 1099 |   +1.13  583 |  +10.42  707 |  UC Santa Barbara
 733  Skylar Jones              =  +1.67      209  |   +1.87  379 |   -0.20 1780 |  +24.48  246 |  Baylor
 734  Gift Ezekiel              =  +1.67      130  |   +1.32  596 |   +0.35 1234 |  +23.44  265 |  Iowa St.
 735  Quanirah Montague         =  +1.67      210  |   +0.57 1068 |   +1.10  606 |  +11.61  647 |  Auburn
 736  Alonya Waldon             =  +1.67      149  |   +2.23  267 |   -0.56 2159 |   +4.29 1137 |  North Florida
 737  Elena Alvarez Castellanos =  +1.66      293  |   +0.45 1162 |   +1.21  539 |   +6.17  993 |  Davidson
 738  Lani Smallwood            =  +1.66      121  |   +0.68  998 |   +0.98  695 |  +24.02  255 |  Mississippi St.
 739  Alaina Williams           =  +1.66      197  |   +1.06  731 |   +0.60  981 |  +12.99  597 |  UMBC
 740  Taliyah Logwood           =  +1.66      193  |   +1.36  573 |   +0.30 1290 |   +7.62  875 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Daniele Paunksnyte        =  +1.66      389  |   +1.36  578 |   +0.30 1282 |   +6.93  935 |  Boston College
 742  Daniela López             =  +1.66      292  |   -0.02 1570 |   +1.67  328 |   +5.76 1019 |  ETSU
 743  Destiny Thomas            =  +1.65      155  |   +2.24  264 |   -0.58 2178 |  +16.77  466 |  Murray St.
 744  Juliann Woodard           =  +1.65      434  |   +0.71  972 |   +0.94  724 |   +7.51  882 |  High Point
 745  Ava Uhrich                =  +1.65      331  |   +0.99  771 |   +0.66  943 |   +1.25 1366 |  Southern Utah
 746  Orlagh Gormley            =  +1.64      394  |   +1.59  478 |   +0.06 1540 |   -2.82 1694 |  Providence
 747  Hayleigh Breland          =  +1.64      366  |   +1.55  491 |   +0.09 1504 |  +10.88  681 |  Southern Miss.
 748  Maia Jones                =  +1.64      306  |   +3.10  111 |   -1.46 2818 |   +4.12 1155 |  Santa Clara
 749  Layla Davis               =  +1.64       91  |   +1.07  726 |   +0.57 1009 |   -5.40 1910 |  Northern Ariz.
 750  Athena Tomlinson          =  +1.63      441  |   +0.59 1055 |   +1.05  637 |   +7.07  916 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Deb Okechukwu             =  +1.63      104  |   +1.04  743 |   +0.59  984 |  +15.25  513 |  Stony Brook
 752  London Caldwell           =  +1.63      155  |   +1.16  669 |   +0.46 1113 |   +4.79 1090 |  Delaware
 753  Jasmyn Cooper-Derba       =  +1.63      396  |   +2.30  251 |   -0.67 2271 |   +5.04 1071 |  Northwestern
 754  Neenah George             =  +1.62      259  |   +1.57  485 |   +0.06 1539 |   -0.88 1541 |  Northern Colo.
 755  Kam Herring               =  +1.62      124  |   +1.41  547 |   +0.21 1378 |  +14.29  549 |  Marquette
 756  Grace Ndubueze            =  +1.62      120  |   -0.05 1595 |   +1.67  331 |  +23.42  267 |  Mississippi St.
 757  Zyanna Walker             =  +1.62      303  |   +0.22 1362 |   +1.40  449 |  +13.84  564 |  Colorado
 758  Ainaya Williams           =  +1.62      245  |   +0.15 1422 |   +1.46  414 |   +7.02  923 |  Memphis
 759  Jayda McNabb              =  +1.62      340  |   +0.70  977 |   +0.92  744 |   +5.24 1053 |  Air Force
 760  Jordana Codio             =  +1.61      231  |   -0.08 1625 |   +1.69  319 |  +17.08  456 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Natalie Picton            =  +1.61      358  |   +0.01 1549 |   +1.60  357 |   +6.95  933 |  Sacramento St.
 762  Neleigh Gessert           =  +1.61      233  |   +0.80  907 |   +0.81  820 |   +3.03 1239 |  Creighton
 763  Jenessa Cotton            =  +1.61      142  |   -0.09 1632 |   +1.70  316 |  +11.51  652 |  Sacramento St.
 764  Teigh Yeast               =  +1.60      366  |   +0.19 1391 |   +1.41  441 |   +1.52 1346 |  Robert Morris
 765  Nastja Claessens          =  +1.60      449  |   -0.02 1572 |   +1.62  349 |  +13.06  596 |  Kansas St.
 766  JaNyla Bush               =  +1.60      240  |   -0.31 1834 |   +1.91  255 |   +8.34  827 |  Missouri St.
 767  Kamie Ellis               =  +1.60      171  |   +1.64  454 |   -0.04 1633 |   +5.82 1012 |  Ohio
 768  Meghan Schultz            =  +1.60      182  |   -0.08 1618 |   +1.67  329 |   +6.57  963 |  Green Bay
 769  Amandine Amorich          =  +1.59      201  |   -0.21 1742 |   +1.81  286 |   +3.66 1195 |  Loyola Maryland
 770  Michaela Fairwell         =  +1.59      133  |   +1.92  359 |   -0.33 1938 |  +14.42  545 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Aimee Michel              =  +1.59      358  |   +1.30  610 |   +0.29 1297 |   +9.60  747 |  New Mexico St.
 772  Rachel Wirts              =  +1.59      111  |   +0.47 1150 |   +1.12  593 |   +6.30  984 |  Villanova
 773  Marisa Frost              =  +1.59      281  |   +2.44  223 |   -0.85 2417 |   +0.20 1453 |  North Dakota St.
 774  Grace Slaughter           =  +1.59      455  |   +2.69  162 |   -1.11 2625 |   +8.98  790 |  Missouri
 775  Amaya Stewart             =  +1.59      256  |   +1.45  527 |   +0.13 1454 |   +9.47  757 |  Rhode Island
 776  Gianna Smith              =  +1.58      113  |   +1.26  633 |   +0.33 1258 |  +18.26  424 |  Colorado St.
 777  Latazia Williamson        =  +1.58      260  |   +0.62 1028 |   +0.96  713 |   +7.53  880 |  South Dakota
 778  Kylie Buckley             =  +1.58      196  |   +0.93  818 |   +0.64  953 |   +7.85  862 |  St. Bonaventure
 779  Emmy Ersdala              =  +1.57      100  |   +0.54 1100 |   +1.04  647 |   +9.79  738 |  UC Davis
 780  Bella Toomey              =  +1.57      103  |   +0.19 1394 |   +1.39  456 |  +18.61  409 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kaelyn Hamilton           =  +1.57      313  |   +1.76  411 |   -0.19 1773 |  +10.14  725 |  Houston
 782  GiGi Gamble               =  +1.57      347  |   +1.49  510 |   +0.08 1509 |   +7.45  889 |  Monmouth
 783  Oshauna Holland           =  +1.57      294  |   +2.55  201 |   -0.98 2533 |   +8.96  795 |  Wake Forest
 784  Tootie Lockett            =  +1.57      261  |   +1.15  681 |   +0.42 1171 |  +17.35  449 |  Mississippi St.
 785  Emma Schoen               =  +1.56      150  |   +1.56  486 |   +0.00 1593 |  +17.59  443 |  Richmond
 786  Mimi Thiero               =  +1.56       98  |   +0.73  956 |   +0.84  791 |  +30.27  131 |  Maryland
 787  Bryn Martin               =  +1.56      131  |   +0.84  880 |   +0.72  885 |  +22.72  285 |  Ohio St.
 788  Amy Terrian               =  +1.56      231  |   -0.19 1717 |   +1.75  302 |  +22.43  293 |  Michigan St.
 789  Paloma Garcia Rosado      =  +1.54      227  |   +0.07 1492 |   +1.47  407 |   +2.64 1268 |  Hofstra
 790  Savi Mi                   =  +1.54      178  |   +1.27  627 |   +0.27 1323 |  +11.67  646 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kennedy Henry             =  +1.54      420  |   +2.45  218 |   -0.91 2473 |   -0.37 1496 |  Villanova
 792  Aubrey Beckham            =  +1.54      283  |   -0.64 2144 |   +2.18  170 |  +16.36  478 |  Georgia
 793  Kendall Carruthers        =  +1.54      247  |   +0.55 1080 |   +0.98  696 |   +3.21 1229 |  Toledo
 794  Jaliya Davis              =  +1.53      388  |   +1.65  448 |   -0.12 1701 |  +10.05  730 |  Kansas
 795  Florence Dallow           =  +1.53      196  |   +0.58 1059 |   +0.95  715 |   +8.76  805 |  Portland
 796  Paulina Hernandez         =  +1.53      222  |   +0.97  792 |   +0.56 1015 |   -0.54 1511 |  Youngstown St.
 797  Daejah Richmond           =  +1.53      337  |   +0.32 1268 |   +1.21  541 |   +7.49  885 |  Memphis
 798  Julia Coleman             =  +1.53      327  |   +1.54  498 |   -0.00 1599 |   +9.68  744 |  UIC
 799  Myanna Hatchette          =  +1.52      317  |   +0.44 1164 |   +1.08  621 |   +5.63 1029 |  Siena
 800  Channah Gannon            =  +1.51      162  |   +0.13 1441 |   +1.39  457 |   -4.44 1826 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Ella Trinkaus             =  +1.51      175  |   +0.25 1326 |   +1.26  513 |   +7.13  912 |  St. Bonaventure
 802  London Weaver             =  +1.51      185  |   +0.14 1433 |   +1.37  466 |  +11.98  633 |  Chattanooga
 803  Sina Höllerl              =  +1.51      179  |   +0.92  830 |   +0.59  987 |  +25.88  204 |  Oklahoma
 804  De'Naya Rippey            =  +1.51      252  |   +1.95  354 |   -0.44 2047 |  +10.46  704 |  Duquesne
 805  Nicole Ogun               =  +1.50      322  |   +0.78  922 |   +0.72  883 |   -7.47 2069 |  Utah St.
 806  Tatum Woodson             =  +1.50      204  |   +0.20 1384 |   +1.31  496 |   -2.24 1648 |  Belmont
 807  Lea Bartelme              =  +1.49      244  |   +0.58 1064 |   +0.92  743 |  +14.15  555 |  Maryland
 808  Addie Biel                =  +1.49      190  |   +1.10  708 |   +0.39 1192 |   +4.06 1159 |  App State
 809  Emilija Dakic             =  +1.49      136  |   +0.72  960 |   +0.77  852 |  +21.31  324 |  Iowa St.
 810  Safi Kolliegbo            =  +1.49      281  |   +1.22  647 |   +0.27 1319 |   +0.97 1390 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Maddy Potts               =  +1.49      174  |   +0.27 1312 |   +1.23  532 |   -1.80 1613 |  Saint Joseph's
 812  Chelsea Bishop            =  +1.49      188  |   +1.41  546 |   +0.08 1514 |   +3.89 1173 |  UT Arlington
 813  Sofia Munoz               =  +1.49      170  |   +1.19  658 |   +0.30 1287 |   +9.18  779 |  Georgia Tech
 814  Cassidy Geddes            =  +1.49      225  |   -0.45 1989 |   +1.94  246 |   +6.46  973 |  William & Mary
 815  Ja'naya Meyers            =  +1.48      176  |   +1.42  545 |   +0.07 1532 |  -12.68 2438 |  Morgan St.
 816  Brooke Bender             =  +1.48       97  |   +0.54 1093 |   +0.94  732 |  +10.80  685 |  Villanova
 817  Natalie Wetzel            =  +1.48      193  |   +1.38  563 |   +0.10 1488 |  +18.74  407 |  Miami (FL)
 818  Mikaia Litza              =  +1.47      506  |   +2.36  237 |   -0.88 2448 |   +5.75 1020 |  DePaul
 819  La'Nya Foster             =  +1.47      318  |   +2.20  279 |   -0.73 2314 |   +5.54 1036 |  Georgia Tech
 820  Serenity Lancaster        =  +1.47       93  |   +1.45  529 |   +0.02 1573 |  +20.30  356 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Kloe Froebe               =  +1.47      358  |   +1.61  466 |   -0.15 1728 |  +13.36  582 |  Colorado St.
 822  Eva Agba                  =  +1.46      269  |   +0.49 1137 |   +0.97  701 |  +11.40  657 |  New Mexico St.
 823  Camryn Tade               =  +1.46      337  |   +1.14  688 |   +0.32 1262 |   +3.94 1171 |  Army West Point
 824  Savanna Creal             =  +1.46      235  |   +1.13  695 |   +0.33 1253 |   +4.61 1104 |  Vermont
 825  Janessa Kelley            =  +1.45      153  |   +0.23 1348 |   +1.22  533 |   -9.50 2233 |  Alabama A&M
 826  Natalia Martinez          =  +1.45      381  |   +0.66 1016 |   +0.79  828 |   +4.26 1142 |  San Diego St.
 827  Raiane Dos Santos         =  +1.44      175  |   +0.82  891 |   +0.61  974 |   +7.15  911 |  Stony Brook
 828  Shelley Duchemin          =  +1.44      167  |   -0.02 1579 |   +1.46  419 |   +2.15 1296 |  Seattle U
 829  Kayla Cooper              =  +1.43      378  |   +1.36  576 |   +0.08 1518 |   +7.97  856 |  Southern Ill.
 830  Jade Jones                =  +1.43      290  |   -0.58 2086 |   +2.01  223 |   +9.08  783 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Reganne Reardon           =  +1.43      234  |   +1.23  642 |   +0.20 1386 |   +4.17 1150 |  Army West Point
 832  Payton Muma               =  +1.43      193  |   +1.57  484 |   -0.14 1724 |   -4.39 1823 |  Wyoming
 833  Rebecca Donnelly          =  +1.43      310  |   +1.90  367 |   -0.47 2074 |   +2.21 1290 |  UC Davis
 834  Emma Briggs               =  +1.43      336  |   +0.31 1277 |   +1.12  596 |  +11.76  641 |  Furman
 835  Haven Ford                =  +1.42      336  |   +2.32  244 |   -0.89 2460 |   +9.99  731 |  Murray St.
 836  Kamora Pruitt             =  +1.42      231  |   +0.05 1507 |   +1.37  463 |   +7.52  881 |  NC State
 837  Esmeralda Enriquez        =  +1.41      382  |   +1.24  640 |   +0.18 1408 |  +11.09  674 |  Houston
 838  Kira Reynolds             =  +1.41      180  |   +0.09 1465 |   +1.31  491 |  +16.83  462 |  Colorado
 839  Saroiya Ajomale           =  +1.40      307  |   +1.47  519 |   -0.07 1657 |   +3.88 1174 |  Indiana St.
 840  Noa Morro                 =  +1.40      172  |   -0.45 1988 |   +1.85  272 |  +34.65   74 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Chloe Spreen              =  +1.39      152  |   +0.43 1175 |   +0.97  706 |  +11.21  665 |  Illinois St.
 842  Nasi Simmons              =  +1.39      188  |   +0.54 1096 |   +0.85  787 |   +7.41  893 |  Columbia
 843  Ashlinn James             =  +1.39      153  |   +0.83  888 |   +0.56 1023 |  +22.68  287 |  Indiana
 844  Julia Dalan               =  +1.38      202  |   +0.57 1072 |   +0.81  813 |   +9.55  749 |  Portland
 845  Gina Nikola Pirjak        =  +1.37      249  |   -0.46 1996 |   +1.84  278 |  +17.64  441 |  Tulsa
 846  Raevin Washington         =  +1.37      249  |   +1.51  507 |   -0.13 1720 |   +9.97  732 |  Duquesne
 847  Jelena Bulajic            =  +1.37      363  |   +1.37  570 |   -0.00 1595 |   +9.25  774 |  Purdue
 848  Carmen Morales Romero     =  +1.37      201  |   +1.88  374 |   -0.51 2125 |  +11.57  650 |  Southern Ill.
 849  Lauren Johnson            =  +1.36      271  |   -0.09 1636 |   +1.46  420 |   +3.01 1243 |  Utah Valley
 850  Whitney Hart              =  +1.36      217  |   +0.94  812 |   +0.42 1161 |  +10.69  691 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Ariel Little              =  +1.36      261  |   +0.32 1265 |   +1.04  645 |   +8.00  852 |  Stony Brook
 852  Yakiya Milton             =  +1.36      108  |   +0.57 1071 |   +0.79  830 |  +20.95  338 |  Clemson
 853  Alyssa Koerkenmeier       =  +1.36      281  |   -0.33 1865 |   +1.69  320 |   +6.75  955 |  Saint Louis
 854  Elli Guiney               =  +1.36      340  |   -0.16 1691 |   +1.52  385 |   +3.85 1178 |  Pepperdine
 855  Miriley Simon             =  +1.35      207  |   +1.02  759 |   +0.33 1248 |   +1.54 1345 |  North Dakota St.
 856  Anna Liepina              =  +1.35      149  |   +0.70  976 |   +0.65  945 |  +19.22  389 |  Miami (FL)
 857  Hannah Kohn               =  +1.35      341  |   +1.38  562 |   -0.03 1623 |  +12.40  617 |  South Fla.
 858  Kortney Doman             =  +1.35      337  |   +0.17 1405 |   +1.18  560 |   +0.58 1423 |  Southern Utah
 859  Marissa Gingrich          =  +1.35      114  |   +0.03 1526 |   +1.32  490 |  +15.53  505 |  NJIT
 860  Keiara Curtis             =  +1.34      158  |   +0.53 1106 |   +0.82  802 |   +1.11 1379 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jaleesa Molina            =  +1.34      214  |   +0.03 1525 |   +1.31  494 |  +11.57  651 |  Syracuse
 862  Alicia Mitchell           =  +1.34      117  |   +1.09  716 |   +0.25 1339 |  +11.60  649 |  Columbia
 863  Chloe Dix                 =  +1.34      154  |   +0.91  840 |   +0.43 1142 |   +7.07  917 |  Columbia
 864  Izzy Sullivan             =  +1.34      144  |   +0.99  770 |   +0.35 1233 |   -0.28 1485 |  Nevada
 865  Elyn Bowers               =  +1.34      302  |   +2.07  318 |   -0.73 2322 |   +4.63 1103 |  Eastern Wash.
 866  Carleigh Wenzel           =  +1.34      197  |   +0.33 1262 |   +1.01  674 |  +23.58  263 |  Virginia Tech
 867  Kyla Bryant               =  +1.33      250  |   +0.32 1264 |   +1.01  675 |   +6.53  966 |  Ga. Southern
 868  Amaya Williams            =  +1.33      160  |   +0.28 1293 |   +1.05  638 |  +21.92  302 |  Arizona St.
 869  Amanda Muse               =  +1.33      110  |   +0.90  847 |   +0.43 1144 |  +23.28  269 |  UCLA
 870  Samira Khalil             =  +1.33      107  |   +2.01  337 |   -0.69 2281 |   +7.89  859 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Taija Sta. Maria          =  +1.32      284  |   -0.17 1698 |   +1.49  400 |   +4.80 1087 |  Pepperdine
 872  Kylee Hunt                =  +1.32      290  |   -0.20 1732 |   +1.53  382 |   -0.48 1507 |  ULM
 873  Emily Eadie               =  +1.32      222  |   +0.69  984 |   +0.63  959 |   +6.59  961 |  Princeton
 874  Mackenzie Pettinelli      =  +1.32      247  |   +0.67 1002 |   +0.65  949 |   +6.18  991 |  St. Bonaventure
 875  Mikayla Werner            =  +1.32      286  |   -0.56 2067 |   +1.88  262 |   +3.54 1202 |  St. Thomas (MN)
 876  Kristen McMillan          =  +1.31      259  |   +0.09 1467 |   +1.22  535 |   +4.19 1148 |  Indiana St.
 877  Aubrey Shaw               =  +1.31      173  |   +0.04 1514 |   +1.27  511 |   +6.48  971 |  Harvard
 878  Kobe Johnson              =  +1.31      126  |   +0.60 1036 |   +0.70  902 |   +4.18 1149 |  UTEP
 879  Courtenay Lee             =  +1.31      107  |   +0.02 1538 |   +1.29  507 |   -6.98 2038 |  Southeast Mo. St.
 880  Ava Schmidt               =  +1.30      109  |   +0.60 1044 |   +0.71  892 |  +16.42  477 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Loghan Johnson            =  +1.30      171  |   +0.52 1114 |   +0.79  835 |  +12.73  605 |  UNCW
 882  Lauren Bailey             =  +1.30      153  |   -0.39 1933 |   +1.70  318 |  +16.81  463 |  Furman
 883  Ally Hollifield           =  +1.30      290  |   +0.23 1352 |   +1.07  627 |   +6.86  946 |  Western Caro.
 884  Harmonie Ware             =  +1.30      177  |   +0.23 1355 |   +1.07  629 |  +16.33  479 |  Georgia
 885  Sarah Owona               =  +1.30      282  |   +0.74  950 |   +0.55 1026 |   +9.32  766 |  Chattanooga
 886  Paris Gilmore             =  +1.28      147  |   +0.95  809 |   +0.34 1241 |   +8.13  842 |  Marshall
 887  Danae Powell              =  +1.28      267  |   -1.49 2763 |   +2.77   68 |   +8.24  833 |  LMU (CA)
 888  Kinley Lewis              =  +1.28      171  |   +0.25 1325 |   +1.03  654 |  +10.87  682 |  James Madison
 889  J'Niya Weaver             =  +1.28      179  |   +1.21  651 |   +0.07 1527 |   -0.88 1538 |  Jacksonville
 890  Kejia Ran                 =  +1.28      205  |   +0.29 1289 |   +0.99  687 |   +7.31  901 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Anastasija Veljovic       =  +1.28      282  |   -1.11 2526 |   +2.38  120 |   +6.43  975 |  Fordham
 892  Gerda Raulusaityte        =  +1.27      259  |   +0.66 1014 |   +0.62  970 |   +6.80  952 |  Arizona
 893  Chinenye Odenigbo         =  +1.27      225  |   +0.80  906 |   +0.47 1106 |   +5.57 1035 |  Massachusetts
 894  Viki Matulevicius         =  +1.27      133  |   +0.69  982 |   +0.58  996 |   +3.01 1244 |  Towson
 895  Sarah Taub                =  +1.27      120  |   -0.80 2288 |   +2.06  199 |   -2.13 1640 |  McNeese
 896  Idara Udo                 =  +1.26      257  |   -0.02 1571 |   +1.28  509 |   -2.28 1652 |  UTSA
 897  Taya Ellis                =  +1.26      224  |   -0.24 1766 |   +1.50  393 |  +19.74  371 |  Butler
 898  Aniss Tagayi              =  +1.26      253  |   +0.92  826 |   +0.33 1249 |   -2.33 1658 |  Ball St.
 899  Ramiyah Byrd              =  +1.25      104  |   +0.59 1048 |   +0.66  942 |  +18.32  420 |  Wake Forest
 900  Kate Clarke               =  +1.25      474  |   +0.79  912 |   +0.46 1119 |   +5.75 1021 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Solenne Olenga            =  +1.25      229  |   +0.31 1280 |   +0.94  730 |   -0.48 1505 |  Lamar University
 902  Jessica Petrie            =  +1.25      188  |   +0.47 1151 |   +0.78  843 |  +15.66  501 |  Indiana
 903  Imani Lester              =  +1.25      196  |   -0.17 1699 |   +1.41  442 |  +16.88  460 |  Rutgers
 904  Mary Carter               =  +1.24      376  |   +1.28  624 |   -0.03 1627 |   +7.44  891 |  Wake Forest
 905  Ashley Singhateh          =  +1.24      351  |   +1.05  739 |   +0.19 1396 |   +0.70 1411 |  Indiana St.
 906  Shannon Blacher           =  +1.24      235  |   +0.37 1225 |   +0.87  771 |   -7.50 2071 |  Southern Ind.
 907  Trinity Moore             =  +1.24      280  |   +0.57 1073 |   +0.68  927 |   +9.30  767 |  James Madison
 908  Laylah Reese              =  +1.23      261  |   -0.33 1856 |   +1.56  373 |   -3.19 1728 |  Central Ark.
 909  Brooke Wilson             =  +1.23      266  |   -0.13 1656 |   +1.35  468 |   +4.41 1127 |  Army West Point
 910  Stella Lockhart           =  +1.23      162  |   +0.23 1349 |   +1.00  683 |   +7.04  921 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jadyn Atchison            =  +1.23      246  |   +1.64  455 |   -0.41 2015 |   -1.13 1561 |  App State
 912  Emily Robinson            =  +1.22      418  |   +1.40  554 |   -0.18 1756 |  +10.59  698 |  Arkansas
 913  Maggie Hutka              =  +1.22      204  |   +0.36 1232 |   +0.86  780 |   +5.24 1052 |  Idaho St.
 914  Brilee Price              =  +1.22      173  |   +0.43 1172 |   +0.78  842 |  +10.55  700 |  Austin Peay
 915  Molly Rullo               =  +1.21      319  |   +1.00  768 |   +0.21 1377 |   +2.88 1253 |  Drexel
 916  Marley Bell               =  +1.21      146  |   +1.26  634 |   -0.04 1635 |   +3.57 1200 |  Bethune-Cookman
 917  Zara Russell              =  +1.21      170  |   +1.06  727 |   +0.15 1441 |  +16.31  480 |  California
 918  Kynnedi Davis             =  +1.21      299  |   +1.31  606 |   -0.10 1680 |   +7.73  867 |  Southern Ill.
 919  Malia Ruud                =  +1.21      253  |   -0.14 1663 |   +1.34  476 |   -1.60 1604 |  Washington St.
 920  Sophia Gregory            =  +1.21      226  |   -0.44 1972 |   +1.64  339 |   -2.13 1641 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Naomy Zonzon-Huyghe       =  +1.20      174  |   -0.45 1986 |   +1.65  335 |   +8.32  828 |  UC Santa Barbara
 922  AVERY.HURST               =  +1.20      314  |   +1.34  586 |   -0.14 1725 |   -6.76 2024 |  Kansas City
 923  Praise Egharevba          =  +1.20      142  |   +0.40 1206 |   +0.80  821 |   +3.48 1207 |  UTSA
 924  Carmaya Bowman            =  +1.20      156  |   +0.19 1393 |   +1.01  669 |   -1.96 1626 |  Mercyhurst
 925  Keira Scott               =  +1.20      214  |   -0.23 1754 |   +1.43  434 |  +15.74  498 |  Syracuse
 926  Jayden McBride            =  +1.20      181  |   +1.03  749 |   +0.16 1429 |   +2.02 1304 |  App State
 927  Summer Yancy              =  +1.20      360  |   +0.47 1149 |   +0.72  882 |   +5.52 1037 |  George Mason
 928  Elisabeth Aegisdottir     =  +1.20      198  |   +0.55 1084 |   +0.64  951 |   -1.93 1623 |  Liberty
 929  Kate Hollifield           =  +1.19      265  |   +1.07  722 |   +0.12 1467 |   +7.74  866 |  Western Caro.
 930  Gabbie Grooms             =  +1.19      260  |   +0.50 1134 |   +0.70  908 |   +9.82  737 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jada Kendrick             =  +1.19      205  |   -0.71 2220 |   +1.90  258 |   +3.12 1234 |  Howard
 932  Eve Alexander             =  +1.19      160  |   +0.32 1263 |   +0.87  776 |   +2.03 1303 |  FGCU
 933  Hodaya Kabada             =  +1.19      119  |   +0.61 1029 |   +0.58  999 |   +4.12 1154 |  CSUN
 934  Awa Fane                  =  +1.19      150  |   -0.30 1827 |   +1.49  402 |   +9.46  759 |  Stony Brook
 935  Dyani Ananiev             =  +1.19      257  |   +0.95  805 |   +0.23 1355 |   +4.13 1152 |  Portland
 936  Reagan Hurst              =  +1.18      210  |   +1.28  622 |   -0.10 1683 |   +5.57 1034 |  Massachusetts
 937  Spela Brecelj             =  +1.18      283  |   +0.77  931 |   +0.40 1182 |   +7.50  883 |  California Baptist
 938  Aniya Hooker              =  +1.18      318  |   +1.69  432 |   -0.51 2123 |   +3.53 1204 |  Santa Clara
 939  Anne Bair                 =  +1.17      284  |   +1.01  762 |   +0.16 1430 |   +5.20 1056 |  George Washington
 940  Zoe Brooks                =  +1.17      301  |   +0.61 1032 |   +0.56 1016 |   +4.95 1079 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Esther Rodellar           =  +1.17      194  |   +0.66 1007 |   +0.51 1077 |   -0.57 1515 |  Sam Houston
 942  Sammie Wagner             =  +1.17      276  |   +1.67  441 |   -0.50 2106 |   +3.48 1206 |  San Diego
 943  Alannah Nerocker          =  +1.17      195  |   -1.42 2720 |   +2.59   92 |   +2.16 1295 |  Bethune-Cookman
 944  Erin Condron              =  +1.17      236  |   +0.27 1302 |   +0.89  761 |   +3.60 1199 |  UC San Diego
 945  TaTianna Stovall          =  +1.16      223  |   +1.13  691 |   +0.04 1558 |   +9.32  765 |  Chattanooga
 946  Grace Galbavy             =  +1.16      243  |   -0.97 2420 |   +2.13  180 |   +8.08  848 |  Wake Forest
 947  Kyiah Prestridge          =  +1.16      260  |   +1.57  483 |   -0.41 2016 |  +12.71  606 |  Arkansas
 948  Toby Nweke                =  +1.16       95  |   -0.21 1739 |   +1.37  465 |  +12.08  632 |  Princeton
 949  Laine McGurk              =  +1.16      317  |   -0.09 1628 |   +1.25  518 |   +3.02 1242 |  Drexel
 950  Alyssa Berry              =  +1.16      176  |   +1.04  742 |   +0.12 1468 |   +4.31 1134 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Destiny Bynum-Johnson     =  +1.16      287  |   +0.99  769 |   +0.16 1427 |   -0.84 1534 |  Howard
 952  Trinity Holsinger         =  +1.16       94  |   +1.27  629 |   -0.11 1695 |   +5.93 1008 |  Liberty
 953  Camila De Pool            =  +1.14      100  |   +0.13 1440 |   +1.01  671 |   +4.31 1135 |  Col. of Charleston
 954  Cori Allen                =  +1.14      212  |   +0.97  791 |   +0.17 1415 |   +5.80 1016 |  Dayton
 955  Darrionna Howard          =  +1.14      215  |   +0.81  900 |   +0.33 1255 |   -2.01 1632 |  N.C. A&T
 956  Filippa Tilliander        =  +1.14      126  |   -0.42 1963 |   +1.56  372 |  +13.29  588 |  Oregon
 957  Bri Robinson              =  +1.13      214  |   +0.50 1129 |   +0.63  957 |   +9.26  772 |  South Dakota
 958  Teryn Gardner             =  +1.13      316  |   +2.11  303 |   -0.98 2537 |   +3.95 1169 |  Gonzaga
 959  Kayl Petersen             =  +1.13      307  |   +0.75  943 |   +0.38 1207 |   +5.35 1046 |  Marquette
 960  McKayla Hosley            =  +1.12      165  |   +0.79  914 |   +0.33 1251 |   -2.61 1676 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  McKynnlie Dalan           =  +1.12      184  |   +0.59 1051 |   +0.53 1058 |   +6.34  982 |  Gonzaga
 962  Olivia Johnston           =  +1.12      217  |   -0.11 1643 |   +1.23  530 |   -0.92 1543 |  Lehigh
 963  Theresa Hagans            =  +1.11      402  |   -0.05 1601 |   +1.16  569 |   +5.80 1015 |  SMU
 964  Hillary Dawson            =  +1.11      193  |   +0.42 1183 |   +0.69  912 |  +16.54  474 |  Louisiana Tech
 965  Ivona Djikanovic          =  +1.11      281  |   +0.78  927 |   +0.34 1246 |   +4.84 1085 |  St. Bonaventure
 966  Fiona Hastick             =  +1.11      307  |   +0.42 1187 |   +0.70  909 |   +3.30 1218 |  Army West Point
 967  Caterina Piatti           =  +1.11      322  |   +1.71  427 |   -0.60 2192 |   +8.58  813 |  Virginia
 968  Jocelyne Grier            =  +1.11      454  |   +0.75  947 |   +0.36 1223 |   +6.10  997 |  Boston College
 969  Jada Maples               =  +1.11       98  |   +1.04  740 |   +0.06 1533 |  +18.27  422 |  Missouri
 970  Mia Kalich                =  +1.11      236  |   +0.44 1166 |   +0.67  933 |   +0.55 1424 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Alayna Rocco              =  +1.11      151  |   +0.33 1257 |   +0.78  847 |   +5.35 1045 |  Harvard
 972  Amirah Anderson           =  +1.11      341  |   +1.55  495 |   -0.44 2050 |  +24.06  254 |  Alabama
 973  Ava Andrews               =  +1.10      248  |   +0.71  968 |   +0.39 1194 |   -0.66 1520 |  Delaware
 974  Kennedy Umeh              =  +1.10      131  |   +0.13 1437 |   +0.96  708 |   -2.72 1685 |  Stanford
 975  Marta Fernandez           =  +1.09      228  |   +0.98  780 |   +0.11 1475 |   +7.76  865 |  Cincinnati
 976  Aima Ofunrein             =  +1.09      246  |   +1.34  584 |   -0.26 1855 |   +1.34 1359 |  Brown
 977  Nicole Torresani          =  +1.09      369  |   +0.16 1413 |   +0.92  741 |   +6.87  944 |  VCU
 978  Gabriella Kelley          =  +1.08      127  |   +0.59 1054 |   +0.50 1085 |   +9.53  753 |  Penn
 979  Tessa Liggio              =  +1.08      267  |   +1.37  572 |   -0.28 1888 |   +2.50 1271 |  Bucknell
 980  Lucia France              =  +1.08      173  |   +0.77  933 |   +0.32 1268 |   +6.88  942 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jessica Ajayi             =  +1.08      135  |   +0.87  859 |   +0.21 1383 |   +7.99  854 |  San Diego
 982  Angelina Hodgens          =  +1.08      101  |   +0.16 1417 |   +0.92  740 |   -5.23 1894 |  Sacred Heart
 983  Alexis Cortez             =  +1.08      302  |   +0.81  901 |   +0.27 1312 |   +4.58 1107 |  Air Force
 984  McKinley Willardson       =  +1.07      206  |   -0.85 2337 |   +1.92  252 |   +5.62 1030 |  California Baptist
 985  Brynna Pukis              =  +1.07      215  |   -0.29 1818 |   +1.36  467 |  +12.48  613 |  Idaho
 986  Paige Kohler              =  +1.07      233  |   -0.68 2188 |   +1.74  306 |   +5.60 1033 |  Fairfield
 987  Caitlin Staley            =  +1.06      128  |   +0.87  865 |   +0.20 1392 |  +29.98  135 |  Alabama
 988  Reyleigh Hess             =  +1.06      252  |   +1.17  666 |   -0.11 1694 |   +6.92  937 |  California Baptist
 989  Kaliyah Sain              =  +1.06      328  |   +1.08  718 |   -0.02 1613 |   -5.61 1923 |  Maine
 990  Rubi Gray                 =  +1.06      246  |   -0.14 1673 |   +1.20  547 |  +13.50  576 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Savannah Curry            =  +1.06      201  |   +0.24 1337 |   +0.82  801 |  +13.81  565 |  South Fla.
 992  Monet Dance               =  +1.06      175  |   +0.40 1203 |   +0.66  941 |   +6.24  989 |  William & Mary
 993  Quinn Vice                =  +1.06      273  |   +0.90  844 |   +0.16 1432 |   -2.13 1642 |  Drake
 994  Delilah Soltys            =  +1.05      272  |   -0.01 1567 |   +1.06  634 |   +8.54  816 |  James Madison
 995  Allie Ziebell             =  +1.05      173  |   +1.16  675 |   -0.11 1688 |   +9.60  746 |  UConn
 996  Maren Westin              =  +1.05      126  |   +0.47 1152 |   +0.58  994 |   +7.77  863 |  Green Bay
 997  Destiny Thomas            =  +1.05      252  |   +0.83  885 |   +0.21 1379 |   +5.06 1069 |  Memphis
 998  Kendall Hendrix           =  +1.05      245  |   -0.09 1627 |   +1.13  587 |   -2.92 1705 |  Loyola Chicago
 999  Lyriq Mastin              =  +1.05      217  |   -0.05 1600 |   +1.09  611 |   +3.35 1216 |  Tennessee Tech
1000  Kaitlin Cassidy           =  +1.04      175  |   +0.94  815 |   +0.10 1487 |   -2.06 1636 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Mariyah Noel              =  +1.04      220  |   -1.38 2695 |   +2.42  112 |   +7.94  858 |  Kansas
1002  Meri Kanerva              =  +1.04      393  |   +0.43 1178 |   +0.61  975 |   +3.26 1223 |  Xavier
1003  Eris Lester               =  +1.03      125  |   +1.14  686 |   -0.11 1690 |  +16.65  471 |  Virginia
1004  Tiara Bellamy             =  +1.03      212  |   +0.47 1148 |   +0.56 1025 |  +10.10  727 |  UMBC
1005  Abbey Schreacke           =  +1.02      183  |   +1.45  528 |   -0.43 2034 |  +10.73  687 |  Missouri
1006  Keonni Lewis              =  +1.02       93  |   +1.32  594 |   -0.30 1904 |   +5.62 1031 |  UNLV
1007  Yasmeen Schmidt           =  +1.02      178  |   +0.76  941 |   +0.26 1325 |   +8.55  814 |  Grand Canyon
1008  Morgan Hawkins            =  +1.02      148  |   +0.90  845 |   +0.12 1470 |  -17.10 2656 |  Northern Ariz.
1009  Kate Wernli               =  +1.02      191  |   +0.91  837 |   +0.11 1482 |   -0.98 1547 |  New Mexico
1010  Hadley Thul               =  +1.02      253  |   +1.87  380 |   -0.85 2423 |   -2.30 1655 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Pinja Paananen            =  +1.02      101  |   +0.33 1258 |   +0.69  916 |  +10.66  694 |  Sacramento St.
1012  Zachara Perkins           =  +1.01      412  |   +1.03  751 |   -0.02 1605 |  +14.84  529 |  Rutgers
1013  Ayala Oren                =  +1.01      401  |   +0.46 1155 |   +0.55 1037 |   +8.09  847 |  Duquesne
1014  Brianne Bailey            =  +1.01      116  |   +0.78  923 |   +0.23 1364 |   +2.16 1293 |  Montana St.
1015  Tierney Madigan           =  +1.00      314  |   +1.65  449 |   -0.65 2248 |   -3.21 1729 |  Milwaukee
1016  Brianna Mead              =  +1.00      215  |   +1.08  721 |   -0.07 1660 |   -0.72 1525 |  North Florida
1017  Angelica Velez            =  +1.00      181  |   +0.62 1027 |   +0.38 1205 |  +13.36  581 |  Syracuse
1018  Maliyah Meeks             =  +1.00      162  |   +0.95  807 |   +0.05 1544 |   -2.60 1675 |  Troy
1019  Ellie McDermid            =  +0.99      386  |   +0.00 1552 |   +0.99  693 |   +0.12 1464 |  Bradley
1020  Caroline Dotsey           =  +0.99      261  |   +0.68  989 |   +0.31 1280 |   +2.19 1292 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Martina Boba              =  +0.99      252  |   +0.22 1367 |   +0.77  851 |   +9.00  789 |  Bryant
1022  Asha Nightingale          =  +0.99      169  |   +0.18 1403 |   +0.81  808 |   +7.18  909 |  Davidson
1023  Angela Williams           =  +0.99      220  |   +0.71  969 |   +0.28 1308 |   +8.48  819 |  UMBC
1024  Seleh Harmon              =  +0.99      267  |   +1.45  531 |   -0.46 2069 |   +4.71 1095 |  Pepperdine
1025  Lucile Jerome             =  +0.99      376  |   +1.97  346 |   -0.98 2539 |   +2.87 1255 |  Xavier
1026  Piper Engelby             =  +0.98      330  |   -0.35 1886 |   +1.33  479 |   +6.26  986 |  NJIT
1027  Isaline Alexander         =  +0.98      117  |   +0.45 1159 |   +0.53 1062 |  +27.34  176 |  Michigan St.
1028  Anala Nelson              =  +0.98      292  |   -0.32 1848 |   +1.30  504 |   +5.38 1043 |  ETSU
1029  Ashleigh Connor           =  +0.98      322  |   +0.68  986 |   +0.29 1296 |  +13.61  570 |  Iowa St.
1030  Kaylea Lacey              =  +0.98      286  |   +0.91  839 |   +0.07 1530 |   +3.11 1235 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Ashleigh Battle           =  +0.98      200  |   -0.32 1850 |   +1.30  503 |   -7.42 2065 |  Charleston So.
1032  Nia Scott                 =  +0.97      308  |   +0.27 1306 |   +0.70  903 |   +8.70  807 |  Bryant
1033  Rylie Hite                =  +0.97      217  |   +0.94  814 |   +0.03 1566 |   -0.33 1489 |  East Carolina
1034  Amor Harris               =  +0.97      172  |   +0.60 1040 |   +0.37 1219 |   +7.43  892 |  George Washington
1035  Regan Williams            =  +0.96      144  |   +0.50 1133 |   +0.47 1107 |   +8.13  844 |  Kansas
1036  Hannah Linthacum          =  +0.96      228  |   +0.81  898 |   +0.15 1440 |   +7.06  920 |  Missouri St.
1037  Olivia Schmitt            =  +0.96       97  |   +0.32 1271 |   +0.65  947 |  +17.93  435 |  Syracuse
1038  Jenna Lawrence            =  +0.96       96  |   +0.94  816 |   +0.03 1569 |  +19.18  390 |  Clemson
1039  Destinee Hooks            =  +0.96      339  |   +0.51 1125 |   +0.45 1123 |   +9.49  756 |  Texas Tech
1040  Aspen Caldwell            =  +0.96      314  |   +0.29 1290 |   +0.67  929 |   +4.30 1136 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Casey Harter              =  +0.96      426  |   +2.13  297 |   -1.18 2669 |   +3.27 1222 |  Northwestern
1042  Landon Forbes             =  +0.96      197  |   +0.79  917 |   +0.17 1423 |   +7.62  873 |  Missouri St.
1043  Mya Moore                 =  +0.96      324  |   +0.71  971 |   +0.25 1345 |   -0.29 1486 |  Creighton
1044  Mia Broom                 =  +0.95      419  |   +1.06  729 |   -0.12 1698 |   +4.52 1114 |  Columbia
1045  Amelia Pfeiffer           =  +0.95      151  |   +0.39 1215 |   +0.56 1020 |   +6.25  988 |  Tennessee Tech
1046  Shay Ijiwoye              =  +0.94      456  |   +0.93  823 |   +0.02 1579 |   -5.02 1875 |  Stanford
1047  Jazmyne Jackson           =  +0.94      313  |   +1.55  493 |   -0.61 2211 |   -0.59 1517 |  Louisiana
1048  Sophie Hawkinson          =  +0.94      229  |   +0.97  789 |   -0.03 1622 |   -0.83 1532 |  North Dakota St.
1049  Kiera Pemberton           =  +0.94      283  |   +1.04  748 |   -0.10 1677 |   +4.36 1132 |  San Diego
1050  Jyah LoVett               =  +0.94      265  |   +0.39 1212 |   +0.55 1035 |   +1.69 1336 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Kennedy Harris            =  +0.93      252  |   +0.44 1171 |   +0.50 1082 |  +13.93  560 |  West Virginia
1052  Avery Sussex              =  +0.93      349  |   +0.66 1012 |   +0.28 1310 |   +0.69 1415 |  UC Davis
1053  Samirah Mamoudou          =  +0.93      215  |   +1.61  467 |   -0.68 2276 |   -4.10 1804 |  Jacksonville
1054  Anyla Herbert             =  +0.93      297  |   +0.88  858 |   +0.05 1543 |   +1.43 1352 |  Iona
1055  Believe Tshibangu         =  +0.93      188  |   +0.49 1138 |   +0.43 1146 |   -5.45 1913 |  Eastern Mich.
1056  Adriana Robles            =  +0.92      280  |   -0.01 1564 |   +0.93  738 |   -2.90 1702 |  UTSA
1057  Macy Spencer              =  +0.92      397  |   -0.28 1811 |   +1.21  543 |   +6.05 1000 |  VCU
1058  Yahmani McKayle           =  +0.92      334  |   +0.18 1400 |   +0.74  868 |   +1.42 1354 |  Massachusetts
1059  Rieyan DeSouze            =  +0.91      217  |   +0.23 1353 |   +0.69  915 |   +8.35  826 |  Texas A&M
1060  Avory DeCoite             =  +0.91      110  |   +0.25 1331 |   +0.67  931 |   +1.24 1367 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jazzy Wilkerson           =  +0.91      193  |   -0.44 1974 |   +1.35  471 |   +5.09 1063 |  Idaho St.
1062  Lynn Peters               =  +0.91      116  |   +0.70  974 |   +0.21 1384 |   +1.36 1358 |  Liberty
1063  Shirel Nahum              =  +0.90      243  |   +0.50 1128 |   +0.40 1180 |   +6.05 1001 |  UC Irvine
1064  Evie Bruce                =  +0.90      123  |   +0.50 1136 |   +0.41 1178 |  +12.47  614 |  Chattanooga
1065  Grace Mbugua              =  +0.90      138  |   +0.57 1074 |   +0.34 1242 |  +26.40  193 |  Louisville
1066  Dany Diaz                 =  +0.90      184  |   -0.17 1705 |   +1.07  626 |   +8.67  810 |  Siena
1067  Karrington Asp            =  +0.90      264  |   +0.73  958 |   +0.17 1413 |   -1.28 1569 |  North Dakota St.
1068  Alyse Aby                 =  +0.90      191  |   -0.05 1602 |   +0.95  720 |   +4.49 1120 |  Eastern Wash.
1069  Cerina Rolle              =  +0.90      351  |   +1.06  732 |   -0.16 1740 |   -1.60 1605 |  FGCU
1070  Kate Amelotte             =  +0.90      173  |   -0.18 1710 |   +1.07  623 |   +0.35 1446 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Princess Okafor Nweze     =  +0.89      142  |   +0.58 1065 |   +0.32 1267 |   +0.80 1402 |  CSUN
1072  Ashley Redd               =  +0.89      208  |   -0.56 2063 |   +1.45  425 |   +1.61 1344 |  Binghamton
1073  Stephanie Okechukwu       =  +0.89      191  |   -0.01 1560 |   +0.90  754 |  +12.54  610 |  Texas Tech
1074  NYA.ROBERTSON             =  +0.89      181  |   +0.51 1120 |   +0.38 1206 |  +20.46  351 |  Tennessee
1075  Krista Lukasevica         =  +0.89      167  |   +0.17 1412 |   +0.72  884 |   +3.47 1208 |  UTEP
1076  Evyn Carrier              =  +0.89      171  |   +1.32  595 |   -0.43 2037 |   +9.44  760 |  UIC
1077  Kayleigh Heckel           =  +0.89      124  |   +0.22 1366 |   +0.67  930 |   +7.62  874 |  UConn
1078  Arianna Jackson           =  +0.88      304  |   +0.21 1374 |   +0.67  928 |  +12.34  619 |  Iowa St.
1079  Miyah Verse               =  +0.88      345  |   +0.28 1301 |   +0.61  976 |   +6.14  995 |  Texas A&M
1080  Tamya Smith               =  +0.88      238  |   +1.79  400 |   -0.91 2469 |   +3.84 1180 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Sylvie Jackson            =  +0.88      113  |   -0.02 1573 |   +0.90  751 |   +8.39  821 |  Davidson
1082  Ramiah Augurson           =  +0.88      214  |   -0.64 2149 |   +1.52  383 |  +11.14  670 |  Southern Miss.
1083  Cate MacDonald            =  +0.87      305  |   +1.13  692 |   -0.25 1849 |   +1.75 1333 |  Dartmouth
1084  Raven Preston             =  +0.87      196  |   +0.96  803 |   -0.08 1664 |   -0.17 1482 |  App State
1085  Madison Naro              =  +0.87      264  |   +0.42 1188 |   +0.46 1118 |   +7.25  903 |  UC Santa Barbara
1086  Jasmyn Lott               =  +0.87      340  |   +1.14  684 |   -0.27 1872 |   -1.46 1581 |  UNLV
1087  Ajong Lual                =  +0.87      100  |   +0.02 1537 |   +0.85  782 |   +9.33  764 |  Sacramento St.
1088  Shariah Gailes            =  +0.87      217  |   +1.32  592 |   -0.45 2059 |   -1.44 1579 |  Canisius
1089  Jaelynn Scott             =  +0.87       99  |   +0.26 1324 |   +0.62  973 |  +21.12  329 |  Tulsa
1090  Shadasia Brackens         =  +0.87      235  |   +0.80  908 |   +0.07 1531 |   -1.49 1585 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Kennedy Langham           =  +0.86      163  |   -0.67 2179 |   +1.53  381 |   +3.39 1212 |  Southern Miss.
1092  Gabriela Escorial Ferrero =  +0.86      145  |   +0.15 1423 |   +0.71  893 |   +4.66 1101 |  Seattle U
1093  Lana McCarthy             =  +0.86      202  |   +0.81  903 |   +0.05 1542 |   +6.77  953 |  Fairfield
1094  Ni'Kiah Chesterfield      =  +0.86      232  |   +1.14  687 |   -0.28 1886 |   +6.38  979 |  Marshall
1095  Sania Richardson          =  +0.86      274  |   -0.55 2062 |   +1.41  445 |   +9.46  758 |  Auburn
1096  Natalie Fox               =  +0.85      189  |   -0.65 2153 |   +1.50  397 |   +4.84 1084 |  William & Mary
1097  Amaia Jackson             =  +0.85       94  |   +1.16  671 |   -0.31 1917 |  +20.05  364 |  Clemson
1098  Heloisa Carrera           =  +0.85      290  |   +0.15 1426 |   +0.70  900 |  +19.01  394 |  Arizona St.
1099  Ines Bettencourt          =  +0.85      332  |   -0.14 1668 |   +0.99  692 |   +3.04 1238 |  Gonzaga
1100  Jovi Lefotu               =  +0.85      208  |   -0.62 2126 |   +1.47  408 |   -3.46 1749 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Molly Ladwig              =  +0.85      212  |   -0.31 1833 |   +1.15  572 |  +11.95  634 |  Arizona
1102  E'Marriha Johnson         =  +0.85      180  |   +1.72  422 |   -0.87 2438 |  +12.89  601 |  Louisiana Tech
1103  Ava Leroux                =  +0.85      213  |   +1.15  679 |   -0.30 1906 |   +1.51 1347 |  Robert Morris
1104  Katie Donovan             =  +0.84      276  |   +0.20 1386 |   +0.65  946 |   +1.37 1356 |  Davidson
1105  Alli Zajac                =  +0.84      156  |   +1.64  453 |   -0.81 2386 |   -6.14 1965 |  Eastern Mich.
1106  Adama Badjie Coly         =  +0.84      161  |   +0.64 1018 |   +0.20 1389 |   +2.09 1299 |  FIU
1107  Mia Mancini               =  +0.83      337  |   +0.26 1323 |   +0.58  997 |   +8.07  849 |  Bryant
1108  Olivia Klanac             =  +0.83      295  |   +2.57  196 |   -1.74 2942 |   +1.76 1330 |  Coastal Carolina
1109  Emmah McAmis              =  +0.83      299  |   +1.28  625 |   -0.44 2052 |   +4.26 1140 |  ETSU
1110  Mallory Miller            =  +0.83      118  |   +0.96  798 |   -0.13 1716 |  +15.55  504 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Tamia Watkins             =  +0.83      311  |   +0.33 1260 |   +0.50 1078 |   +3.36 1213 |  Elon
1112  Anaiah Jenkins            =  +0.83      140  |   +0.27 1316 |   +0.56 1014 |   -0.86 1536 |  Radford
1113  Nila Giraud               =  +0.83      134  |   +0.31 1278 |   +0.52 1069 |   +8.30  830 |  Siena
1114  Mauriana Hashemian-Orr    =  +0.83       95  |   -0.07 1616 |   +0.90  750 |  +12.90  600 |  UC Santa Barbara
1115  Jeriyah Baines            =  +0.83       94  |   +0.51 1123 |   +0.32 1263 |   -3.05 1714 |  East Texas A&M
1116  Veronaye Charlton         =  +0.83      224  |   +0.28 1292 |   +0.54 1045 |   +5.96 1005 |  Austin Peay
1117  Winner Bartholomew        =  +0.82      246  |   +0.55 1078 |   +0.27 1317 |   +6.80  951 |  Georgetown
1118  Francesca Baldassarre     =  +0.82       99  |   +0.25 1327 |   +0.57 1005 |  +25.87  205 |  Virginia Tech
1119  Kaemyn Bekemeier          =  +0.82      353  |   -0.60 2104 |   +1.42  440 |   +5.11 1060 |  Missouri St.
1120  Deborah Davenport         =  +0.81      152  |   -1.01 2455 |   +1.82  283 |  +18.40  416 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Macey Fegan               =  +0.81      332  |   +1.09  717 |   -0.27 1877 |   -6.15 1966 |  Akron
1122  Breauna Ware              =  +0.81      325  |   +0.23 1343 |   +0.58  998 |   +6.93  936 |  Wake Forest
1123  Amani Jenkins             =  +0.81       93  |   -0.00 1557 |   +0.81  805 |  +24.31  248 |  Virginia Tech
1124  Lydia Ledford             =  +0.81      219  |   -0.59 2098 |   +1.41  446 |   +8.96  796 |  Chattanooga
1125  Brooke McLeod             =  +0.81      279  |   -0.23 1749 |   +1.03  651 |   +4.81 1086 |  Dayton
1126  Olivia Leung              =  +0.80      356  |   +0.74  951 |   +0.07 1529 |   +4.05 1161 |  Dayton
1127  Mya Kone                  =  +0.80      370  |   -0.94 2397 |   +1.74  307 |   +1.75 1332 |  Middle Tenn.
1128  Mackenzie Chatfield       =  +0.80      421  |   +0.63 1026 |   +0.17 1418 |   -3.13 1724 |  Washington St.
1129  J'Adore Young             =  +0.80      344  |   +1.02  758 |   -0.22 1807 |   -3.70 1765 |  Providence
1130  Adrianna Gonzalez         =  +0.79      327  |   +1.17  668 |   -0.37 1975 |   +1.64 1340 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jocelyn Land              =  +0.79      206  |   +1.23  641 |   -0.44 2044 |   -4.05 1795 |  Montana
1132  Kennedy Holman            =  +0.79      133  |   -0.63 2135 |   +1.42  437 |  +13.08  595 |  Oregon
1133  Anna Foley                =  +0.78      201  |   +0.54 1094 |   +0.24 1347 |   +1.00 1388 |  Villanova
1134  Jania Akins               =  +0.78      104  |   +0.36 1234 |   +0.42 1162 |   -4.16 1811 |  Canisius
1135  Elise Horne               =  +0.78      118  |   +0.96  802 |   -0.18 1757 |   -7.75 2098 |  UTRGV
1136  Claire Fraser             =  +0.78      278  |   +0.85  877 |   -0.07 1658 |   +0.75 1406 |  Seattle U
1137  Lara Alonso               =  +0.78      217  |   +0.28 1297 |   +0.50 1084 |   +2.48 1273 |  Oregon St.
1138  Mable Doumbia             =  +0.78      182  |   -0.18 1707 |   +0.95  717 |   +2.16 1294 |  FIU
1139  Gabby Casey               =  +0.77      302  |   +1.00  767 |   -0.23 1818 |   -3.86 1778 |  Saint Joseph's
1140  Bella Hasan               =  +0.77      169  |   +0.76  938 |   +0.02 1581 |   +1.30 1363 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Larissa Hubbard           =  +0.77      136  |   -1.24 2616 |   +2.01  224 |   +5.34 1047 |  Lamar University
1142  Millie Pearson            =  +0.77      123  |   +0.68  994 |   +0.09 1499 |   -7.48 2070 |  Morehead St.
1143  Sharnecce Currie-Jelks    =  +0.77      330  |   +1.27  628 |   -0.51 2114 |   +8.49  818 |  Murray St.
1144  Soma Okolo                =  +0.76      113  |   +0.79  918 |   -0.02 1612 |  +19.75  370 |  Miami (FL)
1145  Olivia Downs              =  +0.76      256  |   +0.26 1317 |   +0.50 1083 |   +5.42 1042 |  South Dakota
1146  Talayah Walker            =  +0.76      391  |   +1.51  505 |   -0.76 2348 |   +0.92 1395 |  Georgia Tech
1147  Carmen Richardson         =  +0.75      262  |   -1.30 2650 |   +2.05  205 |   +4.75 1092 |  ETSU
1148  Erica Carr                =  +0.75      232  |   +0.58 1057 |   +0.17 1420 |  -10.29 2286 |  Northwestern St.
1149  Francie Morris            =  +0.75      262  |   +0.37 1226 |   +0.38 1197 |   -7.67 2087 |  Samford
1150  Madisyn Jordan            =  +0.75      145  |   -0.08 1622 |   +0.83  793 |  +11.04  675 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Kylie Ray                 =  +0.75      398  |   +1.21  650 |   -0.46 2072 |   +1.82 1321 |  San Diego
1152  Tahira Muhammad           =  +0.75      167  |   +0.71  966 |   +0.03 1561 |   +4.99 1073 |  Dartmouth
1153  Elina Aarnisalo           =  +0.74      212  |   +1.19  657 |   -0.45 2060 |   +9.54  752 |  UCLA
1154  Eleonora Villa            =  +0.74      319  |   -0.05 1603 |   +0.79  834 |   -3.70 1764 |  Washington St.
1155  Cail Jahnke               =  +0.74      107  |   -0.16 1688 |   +0.90  752 |  +18.26  423 |  Colorado
1156  Samara Morrow             =  +0.74      161  |   +1.36  575 |   -0.62 2224 |  +13.15  592 |  Abilene Christian
1157  Stella Sakalas            =  +0.74      116  |   +1.04  745 |   -0.30 1901 |  +18.89  399 |  BYU
1158  Jasmine Timmerson         =  +0.74      165  |   -0.36 1891 |   +1.09  612 |   +5.78 1018 |  Davidson
1159  Ivy Brown                 =  +0.73      243  |   -0.34 1873 |   +1.07  628 |  +12.29  622 |  Fresno St.
1160  Sara Lewis                =  +0.73      312  |   +0.81  896 |   -0.09 1665 |   +4.66 1100 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Rebecca Osei-Owusu        =  +0.73      273  |   +0.49 1139 |   +0.23 1353 |   -7.93 2111 |  FDU
1162  Salma Khedr               =  +0.72      269  |   -0.41 1952 |   +1.13  582 |   +7.35  899 |  UIC
1163  Marisa Chapman            =  +0.72      273  |   -0.90 2364 |   +1.61  351 |   +4.55 1111 |  Yale
1164  Kamari Sims               =  +0.72      239  |   +0.78  924 |   -0.06 1651 |   +5.50 1039 |  George Washington
1165  Caroline Mullins          =  +0.71      227  |   +1.29  614 |   -0.58 2182 |   +2.28 1282 |  Coastal Carolina
1166  Janae Kent                =  +0.71      313  |   +0.78  926 |   -0.07 1655 |   +5.06 1068 |  Texas A&M
1167  Indiah Hutchinson         =  +0.71      103  |   +0.61 1031 |   +0.10 1494 |   +0.84 1401 |  Howard
1168  Laia Crespin Pastor       =  +0.71      330  |   +0.92  828 |   -0.21 1795 |   +5.09 1062 |  VCU
1169  Sara Mangan               =  +0.70      279  |   +1.68  433 |   -0.98 2536 |   +3.03 1241 |  Portland
1170  Olivia Ostoni             =  +0.70      188  |   -0.12 1649 |   +0.82  800 |   -2.88 1701 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Nile Muguira Orbe         =  +0.70      130  |   -0.09 1633 |   +0.79  833 |   -1.81 1614 |  Western Mich.
1172  Morgan Trigueiro          =  +0.69      158  |   +0.23 1350 |   +0.46 1116 |   +3.19 1231 |  Southern Utah
1173  Amiyah Buchanan           =  +0.69      184  |   +1.11  706 |   -0.42 2024 |   -8.27 2148 |  Southern Ind.
1174  Kirston Verhulst          =  +0.69      320  |   +0.22 1360 |   +0.46 1112 |   +1.05 1383 |  Middle Tenn.
1175  Emma Leon                 =  +0.69      129  |   +0.96  804 |   -0.27 1869 |   -2.13 1639 |  Liberty
1176  Amit Arieli               =  +0.68      201  |   +0.96  797 |   -0.28 1878 |   -7.97 2116 |  Campbell
1177  Shy Hawkins               =  +0.68       99  |   -0.85 2340 |   +1.54  378 |  +17.59  442 |  Syracuse
1178  Jocelyn Schiller          =  +0.68      259  |   +0.97  784 |   -0.29 1894 |   -1.08 1555 |  North Dakota St.
1179  Milana Nenadic            =  +0.68      108  |   +1.28  617 |   -0.61 2201 |   +0.72 1409 |  Seattle U
1180  Greta Ramon               =  +0.68      143  |   -0.41 1953 |   +1.09  616 |   -2.38 1662 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kendall Perry             =  +0.67      119  |   -0.22 1746 |   +0.89  756 |  +12.11  630 |  Georgetown
1182  Joanie Quinn              =  +0.67      266  |   +0.26 1321 |   +0.41 1177 |   -5.84 1942 |  La Salle
1183  Aurora Almón              =  +0.67      105  |   -0.28 1812 |   +0.95  718 |  +11.67  645 |  Florida
1184  Kenley McCarn             =  +0.66      337  |   +0.58 1063 |   +0.09 1507 |   -6.22 1971 |  Belmont
1185  Hilary Behrens            =  +0.66      110  |   +1.63  459 |   -0.97 2519 |   +0.06 1466 |  South Dakota St.
1186  Tristan Rickenbacker      =  +0.66      159  |   +0.47 1145 |   +0.19 1398 |   -1.15 1562 |  East Carolina
1187  Sanaa Tripp               =  +0.66      158  |   -0.80 2289 |   +1.46  416 |  +14.43  543 |  St. John's (NY)
1188  Nevaeh Parrish            =  +0.66      127  |   +0.92  825 |   -0.26 1861 |   +5.33 1048 |  Eastern Wash.
1189  Tish Blackwood            =  +0.66      205  |   -0.35 1875 |   +1.01  677 |   +8.07  850 |  Austin Peay
1190  Fanta Kone                =  +0.66      233  |   -0.20 1731 |   +0.86  778 |   -1.54 1596 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  CJ Latta                  =  +0.66      198  |   +0.87  861 |   -0.21 1802 |   +1.81 1323 |  Boise St.
1192  Melicia Nelson            =  +0.66      169  |   -0.01 1563 |   +0.67  935 |   +0.16 1461 |  Southern Utah
1193  Emmie Streams-Stevens     =  +0.65      228  |   +0.58 1061 |   +0.07 1522 |   -6.64 2013 |  Maine
1194  Shakira Gresham           =  +0.65      175  |   -0.12 1652 |   +0.78  844 |   -5.90 1949 |  Longwood
1195  Aniyah Ruddock            =  +0.65      223  |   +0.88  857 |   -0.22 1809 |   +1.78 1326 |  Arkansas St.
1196  Naya Ojukwu               =  +0.65      145  |   +0.52 1113 |   +0.13 1452 |  +15.06  522 |  California
1197  Sadie Sin                 =  +0.65      247  |   +1.31  599 |   -0.66 2259 |   +5.68 1026 |  UC San Diego
1198  Ava Miles                 =  +0.65      141  |   +0.73  955 |   -0.08 1663 |  +25.36  217 |  Nebraska
1199  Brittany Harshaw          =  +0.65      360  |   +0.94  810 |   -0.30 1897 |   +9.79  739 |  Kansas
1200  Ava Sawi                  =  +0.65      194  |   -0.24 1760 |   +0.89  765 |  +10.44  706 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Vivien Nejašmić           =  +0.65      232  |   -0.82 2303 |   +1.46  412 |   -3.34 1736 |  La Salle
1202  Aicha Bah                 =  +0.65      270  |   +0.38 1217 |   +0.26 1327 |   -2.83 1695 |  Washington St.
1203  Sofia Alonso              =  +0.65      346  |   +2.31  245 |   -1.66 2913 |   +4.95 1078 |  California Baptist
1204  Cherie Spencer            =  +0.65      257  |   +0.28 1298 |   +0.37 1216 |   +2.14 1297 |  North Texas
1205  Cambree Blackham          =  +0.64      325  |   -0.57 2077 |   +1.21  546 |   -0.15 1480 |  Utah Valley
1206  Belle Ratliff             =  +0.64      194  |   +0.23 1359 |   +0.41 1173 |   -3.12 1723 |  North Florida
1207  Ava Card                  =  +0.63      184  |   +0.54 1095 |   +0.09 1497 |  +10.23  717 |  Chattanooga
1208  Torin Rogers              =  +0.63      273  |   -0.33 1863 |   +0.97  705 |   -2.32 1657 |  App State
1209  Meredith Tippner          =  +0.63      337  |   -0.51 2031 |   +1.14  579 |   +7.01  925 |  High Point
1210  Amiya Moses               =  +0.63      200  |   -0.10 1638 |   +0.73  877 |   -4.73 1854 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Shorna Preston            =  +0.63      115  |   -1.11 2524 |   +1.73  308 |   +5.98 1004 |  FIU
1212  Reese Zemitis             =  +0.62      290  |   +0.85  876 |   -0.23 1819 |   +1.00 1387 |  Bucknell
1213  Bella Pucci               =  +0.62      424  |   +0.09 1468 |   +0.53 1057 |   -0.94 1544 |  Binghamton
1214  Lizzy Gruber              =  +0.62      297  |   +0.97  788 |   -0.35 1954 |   -4.05 1796 |  Maine
1215  TeSani Green              =  +0.61      116  |   +0.60 1037 |   +0.01 1585 |   +0.93 1393 |  Lamar University
1216  Kimmie Hicks              =  +0.61      162  |   +0.49 1141 |   +0.12 1466 |  +10.46  705 |  UNCW
1217  Kyra Anderson             =  +0.61      252  |   +0.50 1135 |   +0.11 1476 |  +18.87  401 |  Texas St.
1218  Anna Gooden               =  +0.60      286  |   +0.98  781 |   -0.37 1974 |   +8.97  792 |  Kansas
1219  Sophia Askew-Goncalves    =  +0.60      115  |   +0.66 1010 |   -0.05 1644 |  -11.00 2330 |  Grambling
1220  Elizabeth Gentry          =  +0.60      285  |   -1.35 2678 |   +1.96  238 |   +1.43 1351 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Angelina Nice             =  +0.60      306  |   -1.22 2609 |   +1.83  282 |   -4.00 1791 |  Radford
1222  Antonicia Moultrie        =  +0.60      195  |   +0.22 1365 |   +0.38 1201 |   -1.37 1572 |  Ohio
1223  Olivia O'Meally           =  +0.60      123  |   -0.64 2150 |   +1.25  520 |   +6.49  970 |  NJIT
1224  Gia Vukona                =  +0.60      107  |   -0.21 1737 |   +0.81  818 |   +3.44 1210 |  Idaho St.
1225  Jaeda Murphy              =  +0.60      318  |   -0.08 1624 |   +0.68  922 |   -3.42 1743 |  Milwaukee
1226  Maria Konstantinidou      =  +0.59      107  |   +0.12 1445 |   +0.47 1104 |   +4.31 1133 |  San Diego St.
1227  Jada Hunter               =  +0.59      244  |   -1.25 2628 |   +1.85  270 |  +10.64  695 |  Fresno St.
1228  Emmy Stout                =  +0.59      224  |   -0.35 1887 |   +0.94  727 |   -4.38 1820 |  Liberty
1229  Claudia Acin              =  +0.59      133  |   +1.90  366 |   -1.31 2748 |   -3.02 1710 |  Liberty
1230  Tessa Grady               =  +0.59      290  |   +1.06  733 |   -0.47 2081 |   +1.15 1377 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Ayse Melek Demirer        =  +0.58       94  |   -0.14 1665 |   +0.72  886 |  +24.15  250 |  Louisville
1232  Allie Daniels             =  +0.58      213  |   +1.57  482 |   -0.99 2549 |   -9.56 2238 |  Wright St.
1233  Chloe Mann                =  +0.58      281  |   +0.20 1380 |   +0.38 1203 |   +3.24 1226 |  Grand Canyon
1234  Ma'Riya Vincent           =  +0.58      314  |   +0.45 1157 |   +0.13 1457 |   +1.91 1312 |  Wichita St.
1235  Nevaeh Caffey             =  +0.57      462  |   +1.46  525 |   -0.88 2447 |   +7.06  918 |  Missouri
1236  PATIENCE JOHN             =  +0.57      113  |   +0.42 1180 |   +0.15 1438 |  -11.17 2349 |  UMES
1237  Amourie Porter            =  +0.57      285  |   +0.59 1050 |   -0.02 1608 |   +8.98  791 |  South Fla.
1238  Ava Raymond               =  +0.57      236  |   +0.32 1270 |   +0.25 1342 |   +1.85 1317 |  UT Arlington
1239  Sienna Wolfe              =  +0.57      168  |   +1.30  609 |   -0.74 2325 |   -5.25 1897 |  Wofford
1240  Dominique Nesland         =  +0.56      227  |   +1.44  536 |   -0.87 2439 |   -5.28 1900 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Ariella Henigan           =  +0.56      342  |   -0.41 1955 |   +0.97  698 |   -1.87 1620 |  Howard
1242  Cyriah Griffin            =  +0.56      236  |   -0.63 2134 |   +1.19  551 |   +6.26  987 |  VCU
1243  Ande'a Cherisier          =  +0.56       92  |   +0.29 1288 |   +0.27 1315 |  +21.48  315 |  Pittsburgh
1244  Zoe Stewart               =  +0.56      413  |   +0.33 1256 |   +0.22 1366 |   -1.08 1556 |  Howard
1245  Keiara Gregory            =  +0.55      112  |   -0.64 2145 |   +1.20  549 |   +3.78 1183 |  Bethune-Cookman
1246  Tyonna Bailey             =  +0.55      401  |   +0.78  920 |   -0.23 1817 |   +3.88 1175 |  Saint Louis
1247  KLEIGHONNA.GRABLE         =  +0.55      120  |   -1.05 2483 |   +1.61  354 |   -6.51 2003 |  South Carolina St.
1248  Kameryn Dorsey            =  +0.54      253  |   -0.26 1784 |   +0.80  826 |   +0.60 1421 |  Binghamton
1249  Brooke Nichelson          =  +0.54      140  |   -0.02 1574 |   +0.56 1021 |   +4.53 1113 |  Eastern Ky.
1250  Reagan Wilson             =  +0.54      171  |   +0.70  980 |   -0.16 1737 |   +2.77 1263 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Abby Krzewinski           =  +0.54      114  |   -0.60 2100 |   +1.13  588 |   -0.81 1530 |  North Dakota St.
1252  Naylee Cortes             =  +0.54      173  |   +0.07 1491 |   +0.47 1109 |   +8.90  800 |  UNCW
1253  Kayla Cleaveland          =  +0.53      349  |   +0.03 1522 |   +0.50 1079 |   +3.03 1240 |  Ga. Southern
1254  Mahli Abdouch             =  +0.53      261  |   +0.73  952 |   -0.20 1786 |   -3.07 1717 |  South Dakota St.
1255  Julia Corsentino          =  +0.53      196  |   +0.97  786 |   -0.44 2043 |   -1.43 1578 |  Marist
1256  Grace Booth               =  +0.53      301  |   +0.89  854 |   -0.36 1960 |   +2.06 1301 |  USC Upstate
1257  Yana Karamfilova          =  +0.53      167  |   +0.29 1286 |   +0.24 1352 |   -5.22 1891 |  Pacific
1258  Hailee Swain              =  +0.52      396  |   +0.44 1165 |   +0.08 1511 |   -3.60 1760 |  Stanford
1259  Addisen Mastriano         =  +0.52       97  |   +0.20 1378 |   +0.32 1261 |   -2.75 1687 |  Detroit Mercy
1260  Rose Simpson              =  +0.52      185  |   +0.70  978 |   -0.18 1754 |   +0.19 1454 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Vivian Onugha             =  +0.52      198  |   +0.04 1512 |   +0.48 1097 |   -3.90 1783 |  Fla. Atlantic
1262  Aili Tanke                =  +0.52      323  |   -0.33 1862 |   +0.85  783 |   -6.25 1975 |  Nevada
1263  Dora Kastl                =  +0.52      196  |   +0.86  867 |   -0.34 1948 |   +4.88 1081 |  Yale
1264  Theresa Biladi            =  +0.51      269  |   +0.61 1035 |   -0.09 1672 |   -7.28 2053 |  FDU
1265  Ofir Parpara              =  +0.51      120  |   +0.18 1395 |   +0.33 1257 |   -2.25 1650 |  Akron
1266  Kadidia Toure             =  +0.51      117  |   +1.16  674 |   -0.65 2249 |  +16.04  490 |  Wisconsin
1267  Delaney White             =  +0.50      195  |   -0.65 2154 |   +1.15  574 |   +4.61 1105 |  UC Irvine
1268  Kyndall Hunter            =  +0.50      378  |   +0.89  853 |   -0.39 1986 |   +8.68  809 |  Purdue
1269  Caitie Gingras            =  +0.50      105  |   +1.05  736 |   -0.55 2154 |   +1.51 1348 |  Eastern Wash.
1270  Haeli Tart                =  +0.50      126  |   -0.53 2038 |   +1.03  653 |   +6.65  959 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Amiyah Reynolds           =  +0.50      168  |   +0.24 1339 |   +0.26 1330 |   -1.04 1553 |  UT Arlington
1272  Angela Carroll            =  +0.50      217  |   +0.59 1053 |   -0.09 1668 |   +1.16 1376 |  Arkansas St.
1273  Vera Söderblom            =  +0.50      193  |   +0.10 1463 |   +0.39 1189 |   +2.20 1291 |  USC Upstate
1274  Pien Steenbergen          =  +0.49      193  |   -0.41 1954 |   +0.91  749 |   +5.50 1040 |  Texas A&M
1275  Akeelah Lafleur           =  +0.49       92  |   -0.25 1781 |   +0.74  869 |   +0.74 1407 |  Towson
1276  Sydney Huber              =  +0.49      278  |   +2.23  266 |   -1.74 2948 |   +9.56  748 |  Murray St.
1277  Layla-J Cameron           =  +0.49      124  |   +0.33 1253 |   +0.15 1436 |   -4.11 1805 |  Central Ark.
1278  Anjanae Richardson        =  +0.48      316  |   +0.96  800 |   -0.48 2084 |   +2.93 1249 |  Memphis
1279  Grace Hintz               =  +0.48      258  |   +1.38  561 |   -0.90 2467 |   +0.17 1460 |  Weber St.
1280  Lia Anderson              =  +0.48      142  |   +0.18 1397 |   +0.30 1288 |   +5.52 1038 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Caitlin Frost             =  +0.48      217  |   +0.25 1329 |   +0.23 1357 |   +5.28 1050 |  Stony Brook
1282  Shakara McCline           =  +0.48      224  |   -0.26 1787 |   +0.74  872 |   +7.25  904 |  Southern Ill.
1283  Mary Amoateng             =  +0.48      451  |   +0.35 1242 |   +0.13 1459 |   +4.41 1128 |  George Mason
1284  Raina McGowens            =  +0.47      318  |   +0.03 1529 |   +0.44 1136 |   +8.89  801 |  Furman
1285  Chikae Desdunes           =  +0.47      172  |   -0.80 2287 |   +1.26  512 |  +14.16  554 |  Rutgers
1286  Jordin Richardson         =  +0.46      151  |   -0.32 1847 |   +0.78  841 |   -4.51 1831 |  Radford
1287  Gracyn Lovette            =  +0.46      343  |   +0.34 1248 |   +0.12 1465 |   -4.62 1844 |  Lehigh
1288  Krystal Arnason           =  +0.46      217  |   -0.12 1655 |   +0.59  989 |   +2.91 1250 |  Idaho St.
1289  Kayla Greyvensteyn        =  +0.46       97  |   +0.97  794 |   -0.51 2118 |   -4.15 1810 |  American
1290  Jayci Rath                =  +0.46      196  |   -0.24 1758 |   +0.69  913 |   +3.30 1219 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Dakota Nap                =  +0.45      209  |   -0.35 1876 |   +0.80  823 |   +0.97 1389 |  Weber St.
1292  Emilie Bessell            =  +0.45      271  |   +0.19 1387 |   +0.26 1336 |   +4.58 1108 |  Davidson
1293  Nataliyah Gray            =  +0.45      179  |   -0.36 1893 |   +0.81  816 |  +14.94  524 |  Tulane
1294  Isabella Wesley           =  +0.45      266  |   +0.55 1083 |   -0.10 1681 |   -0.90 1542 |  Brown
1295  Ada Toribio               =  +0.45      381  |   +0.41 1192 |   +0.04 1555 |   +6.58  962 |  VCU
1296  Marta Forsline            =  +0.45      300  |   +0.45 1160 |   -0.00 1597 |   -0.48 1506 |  UC Davis
1297  Abby Tuttle               =  +0.45      262  |   +0.57 1066 |   -0.13 1713 |  -13.76 2494 |  UNI
1298  Cortney Howell            =  +0.44      150  |   -0.17 1706 |   +0.62  972 |   +0.17 1458 |  Manhattan
1299  Ruke Ogbevire             =  +0.44      111  |   +0.27 1315 |   +0.17 1416 |   -1.52 1590 |  Sam Houston
1300  Luisa Vydrova             =  +0.44      275  |   -0.58 2091 |   +1.02  663 |   +3.98 1167 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Addy Horsley              =  +0.44      175  |   +0.68 1000 |   -0.24 1836 |   -4.57 1838 |  Utah St.
1302  Jing Xuan Zheng           =  +0.43      342  |   -0.40 1936 |   +0.83  796 |   -8.30 2152 |  Tennessee St.
1303  Layla Hays                =  +0.43       96  |   -0.48 2012 |   +0.92  745 |  +20.38  354 |  Iowa
1304  Kayla Jones               =  +0.43      287  |   +0.39 1211 |   +0.04 1552 |   +6.29  985 |  LMU (CA)
1305  Ava Persichetti           =  +0.43      351  |   +1.28  619 |   -0.85 2421 |  +10.61  696 |  Richmond
1306  Morgan Maldonado          =  +0.42      260  |   +1.01  765 |   -0.58 2181 |   +2.62 1269 |  Boise St.
1307  Atlee Vanesko             =  +0.42      126  |   +0.58 1060 |   -0.16 1736 |  +21.47  316 |  Ohio St.
1308  Damara Allen              =  +0.42      218  |   -0.22 1744 |   +0.64  954 |   -2.98 1708 |  UTSA
1309  Xiao Zhang                =  +0.42      173  |   +0.20 1385 |   +0.23 1362 |  +13.40  579 |  Iowa St.
1310  Georgi Buzzetti           =  +0.42      118  |   +0.55 1082 |   -0.13 1714 |   -2.02 1633 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jailynn Brill             =  +0.42      262  |   -0.20 1734 |   +0.62  964 |   -3.68 1763 |  East Texas A&M
1312  KK Brodie                 =  +0.42      228  |   -0.20 1726 |   +0.62  971 |   -6.67 2017 |  Belmont
1313  Kamryn Doty               =  +0.42      276  |   -0.71 2218 |   +1.12  592 |   +2.42 1274 |  Elon
1314  Kayla Mount               =  +0.42      206  |   +1.28  620 |   -0.87 2434 |   +4.05 1160 |  Western Caro.
1315  Eva Levingston            =  +0.41      188  |   +0.68  993 |   -0.27 1866 |   -3.61 1761 |  Robert Morris
1316  Rayna Williams            =  +0.41      206  |   -1.79 2908 |   +2.20  166 |   -7.93 2110 |  A&M-Corpus Christi
1317  Brooke Winchester         =  +0.41      172  |   +0.05 1505 |   +0.36 1225 |   -2.88 1699 |  North Florida
1318  Jacklynn Hosier           =  +0.41      293  |   +1.32  593 |   -0.91 2476 |   +1.78 1328 |  Vermont
1319  Kylie Diaz                =  +0.41      207  |   -0.29 1815 |   +0.70  910 |   +0.25 1451 |  UMass Lowell
1320  Diamond Watters           =  +0.41      134  |   +0.78  928 |   -0.37 1968 |   -0.66 1521 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Kaitlyn Duhon             =  +0.41      245  |   +0.70  975 |   -0.29 1893 |   +7.39  895 |  Auburn
1322  Jacei Denley              =  +0.41      286  |   -0.65 2165 |   +1.06  636 |   -2.14 1643 |  Lamar University
1323  Kearra Jones              =  +0.40      204  |   -0.02 1575 |   +0.42 1164 |   -0.10 1477 |  Howard
1324  Stella Mavuanga           =  +0.40      157  |   +0.42 1186 |   -0.02 1604 |   +3.85 1177 |  Xavier
1325  Amya Moody                =  +0.40       99  |   +0.26 1318 |   +0.14 1448 |   -1.64 1609 |  CSUN
1326  Tristen Taylor            =  +0.40      288  |   +0.43 1177 |   -0.03 1619 |   +2.95 1247 |  Temple
1327  Khloe Ford                =  +0.39      320  |   +1.36  577 |   -0.97 2522 |   +6.35  981 |  Missouri
1328  Ariana Meriedy            =  +0.39      157  |   +0.21 1376 |   +0.18 1405 |   +1.78 1327 |  Temple
1329  Jaeda Wilson              =  +0.39      208  |   +0.31 1279 |   +0.08 1513 |   +3.49 1205 |  George Washington
1330  Quinn Boettinger          =  +0.39      192  |   +0.08 1479 |   +0.31 1275 |   -3.55 1755 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Shamira Morton            =  +0.39      162  |   +1.18  664 |   -0.79 2369 |   -1.54 1594 |  Seton Hall
1332  Alexandra Eschmeyer       =  +0.39      362  |   +0.09 1471 |   +0.30 1292 |   -5.65 1929 |  Stanford
1333  Trinity Rowe              =  +0.38      299  |   +1.13  694 |   -0.74 2336 |   -0.40 1498 |  Western Ky.
1334  Camryn Collins            =  +0.38      250  |   +0.52 1108 |   -0.15 1729 |   +0.48 1435 |  Northeastern
1335  Marina Radocaj            =  +0.38      136  |   -0.52 2032 |   +0.89  759 |   -6.03 1957 |  Pacific
1336  Aubrey Hishaw             =  +0.38      192  |   -0.36 1890 |   +0.73  875 |  -10.67 2310 |  Oral Roberts
1337  Lev Feiman                =  +0.37      230  |   -0.30 1829 |   +0.68  925 |   +4.76 1091 |  UC San Diego
1338  Nuria Mucongo             =  +0.37      109  |   -0.17 1700 |   +0.54 1046 |   -4.39 1824 |  ULM
1339  Abbey Vallance            =  +0.37      178  |   -1.53 2779 |   +1.90  259 |   +1.04 1384 |  St. Thomas (MN)
1340  Timberlynn Yeast          =  +0.37      103  |   +0.71  970 |   -0.34 1944 |   +2.31 1280 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Alexis Leyva              =  +0.37      320  |   -0.65 2156 |   +1.02  664 |   -0.02 1471 |  Wichita St.
1342  Ella Ryan                 =  +0.37      144  |   -0.34 1866 |   +0.70  899 |  +18.53  413 |  Arizona St.
1343  Madison Howard            =  +0.37      198  |   +0.90  846 |   -0.53 2137 |   +7.48  886 |  Syracuse
1344  Jade Rucker               =  +0.36      191  |   -0.87 2351 |   +1.23  526 |   +7.97  855 |  Austin Peay
1345  Reagan Bender             =  +0.36      124  |   +0.22 1364 |   +0.14 1445 |  +20.56  349 |  Louisville
1346  Teagan Erickson           =  +0.36      112  |   +0.73  957 |   -0.36 1964 |   -1.46 1582 |  Montana St.
1347  Abigail Casper            =  +0.36      177  |   +0.09 1472 |   +0.27 1313 |   -1.86 1617 |  Holy Cross
1348  Jordyn DeVaughn           =  +0.36      302  |   +0.53 1105 |   -0.17 1746 |   +2.81 1259 |  Air Force
1349  Simone Pelish             =  +0.36      216  |   +0.99  773 |   -0.63 2237 |   +0.36 1444 |  Villanova
1350  Chauncey Andersen         =  +0.36      180  |   -0.09 1631 |   +0.45 1130 |   +7.67  870 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Chaney Spencer            =  +0.35      204  |   +0.23 1351 |   +0.12 1461 |  +10.22  719 |  Texas A&M
1352  Olivia Olson              =  +0.35      333  |   +0.09 1473 |   +0.26 1326 |   +2.79 1261 |  Marshall
1353  Madison Eddings           =  +0.35      153  |   -0.12 1654 |   +0.47 1103 |   -9.63 2245 |  Jackson St.
1354  Sarah Miller              =  +0.35      186  |   -0.74 2238 |   +1.09  618 |   +3.67 1194 |  UC Irvine
1355  Katie Diao                =  +0.34      140  |   +0.68 1001 |   -0.33 1937 |   +4.48 1121 |  Yale
1356  Anna Kunzwiler            =  +0.34      203  |   -0.12 1653 |   +0.47 1108 |   +0.67 1418 |  Bucknell
1357  Diann Jackson             =  +0.34      198  |   +0.47 1144 |   -0.13 1718 |   -5.70 1933 |  Buffalo
1358  Adora Nwude               =  +0.34      203  |   -0.02 1580 |   +0.37 1221 |   +6.87  945 |  Wake Forest
1359  Savannah Scott            =  +0.34      118  |   +0.60 1042 |   -0.26 1858 |   +9.21  777 |  Auburn
1360  Alexandra Cummins         =  +0.34      222  |   +0.76  940 |   -0.42 2020 |   +3.25 1224 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Anna Wypych               =  +0.34      127  |   +0.28 1300 |   +0.06 1536 |  +19.41  380 |  Michigan St.
1362  Emerie Bohanon            =  +0.34      122  |   +0.55 1085 |   -0.21 1796 |   +0.17 1459 |  Central Ark.
1363  Avery Mier                =  +0.34      108  |   -0.69 2195 |   +1.02  658 |   -2.50 1669 |  Central Ark.
1364  Brooke Suttle             =  +0.33      311  |   +0.51 1122 |   -0.17 1752 |   +4.49 1119 |  Penn
1365  Grace Sundback            =  +0.33      165  |   -0.20 1723 |   +0.53 1054 |   +4.41 1129 |  Siena
1366  Jami Hill                 =  +0.33      189  |   +1.03  750 |   -0.69 2286 |  +18.88  400 |  Pittsburgh
1367  Jamila Ray                =  +0.33      151  |   +0.15 1427 |   +0.19 1399 |   -1.64 1608 |  Western Ky.
1368  Claudia Clement Marsan    =  +0.33      100  |   +0.58 1058 |   -0.25 1846 |   +0.35 1445 |  Marist
1369  Izzy Adams                =  +0.33      286  |   +0.23 1356 |   +0.11 1485 |   +7.47  888 |  Bryant
1370  Ella Wigal                =  +0.33      186  |   -1.62 2825 |   +1.95  240 |   -6.79 2026 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Juliana Rodger            =  +0.33      199  |   +1.27  631 |   -0.93 2491 |   -2.81 1693 |  Morehead St.
1372  Ashlynn Brooke            =  +0.33      242  |   +0.28 1299 |   +0.05 1541 |   -3.08 1718 |  NIU
1373  Aolani Woldai             =  +0.33      235  |   -0.90 2369 |   +1.23  529 |   +2.88 1254 |  UTEP
1374  Avery Watkins             =  +0.33      117  |   -0.24 1764 |   +0.57 1010 |  +14.31  548 |  Pittsburgh
1375  Imani Daniel              =  +0.33      309  |   +0.36 1236 |   -0.03 1624 |   -1.57 1598 |  Louisiana
1376  Emma Haan                 =  +0.33      310  |   +1.35  579 |   -1.03 2584 |   +1.03 1385 |  Vermont
1377  Carrington Jones          =  +0.32      291  |   +0.44 1169 |   -0.12 1704 |  -14.97 2555 |  Southeast Mo. St.
1378  Heidur Karlsdottir        =  +0.32      162  |   +0.63 1022 |   -0.32 1926 |  +13.53  575 |  Colorado St.
1379  Jalayah Ingram            =  +0.31      181  |   +1.30  608 |   -0.99 2546 |   +9.74  742 |  Texas Tech
1380  Marta Guilera             =  +0.31      205  |   -0.70 2212 |   +1.02  668 |   -4.72 1851 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Elisha Dykstra            =  +0.31      131  |   -0.37 1903 |   +0.68  921 |   -7.68 2089 |  Lindenwood
1382  Charish Thompson          =  +0.31      220  |   -0.84 2329 |   +1.15  575 |   +1.75 1331 |  Charlotte
1383  Ilse de Vries             =  +0.31      162  |   +0.09 1469 |   +0.22 1370 |   -2.86 1698 |  Stanford
1384  Emma Blair                =  +0.31      188  |   -0.16 1695 |   +0.47 1102 |   +1.20 1373 |  USC Upstate
1385  Tanyuel Welch             =  +0.31      282  |   +1.42  544 |   -1.11 2627 |   +5.92 1010 |  Missouri
1386  Sahnya Jah                =  +0.31      193  |   -0.27 1794 |   +0.58 1000 |   +4.42 1126 |  Cincinnati
1387  Luna Ueda                 =  +0.31      315  |   -0.26 1788 |   +0.57 1008 |   +1.33 1360 |  Eastern Ky.
1388  Stella Szabo              =  +0.31      232  |   +1.47  518 |   -1.16 2660 |   -7.31 2058 |  Pacific
1389  Maria Burliga             =  +0.31      253  |   -0.55 2061 |   +0.86  779 |   +7.36  898 |  San Francisco
1390  Beautiful Waheed          =  +0.31      221  |   -0.69 2198 |   +0.99  684 |   +8.76  806 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Talia Maxwell             =  +0.31      205  |   +1.23  645 |   -0.92 2481 |   -0.97 1545 |  Cal St. Fullerton
1392  Anisa Akinola             =  +0.30      216  |   -1.24 2618 |   +1.54  376 |   -3.23 1731 |  Queens (NC)
1393  Ashley Chea               =  +0.30      382  |   +1.71  423 |   -1.41 2793 |   +4.50 1116 |  Princeton
1394  Justice Tramble           =  +0.30      212  |   +1.11  705 |   -0.80 2384 |   +1.20 1372 |  Northeastern
1395  Reagan Jackson            =  +0.30      211  |   -0.27 1793 |   +0.57 1011 |   +6.53  967 |  Cincinnati
1396  Alanna Benoit             =  +0.30      159  |   -0.32 1845 |   +0.62  969 |   -5.88 1947 |  Quinnipiac
1397  Karissa Antoine           =  +0.30      209  |   +0.43 1179 |   -0.13 1712 |   +3.68 1191 |  Siena
1398  Mia Galbraith             =  +0.30      204  |   +0.48 1142 |   -0.19 1767 |   -3.57 1756 |  Northern Colo.
1399  Taja Bennett              =  +0.29      130  |   +0.40 1202 |   -0.10 1682 |   +0.46 1437 |  SFA
1400  Mia James                 =  +0.29      232  |   -0.01 1568 |   +0.30 1281 |   -3.98 1787 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Brecken Snotherly         =  +0.29      421  |   +0.72  963 |   -0.43 2031 |   +5.74 1022 |  High Point
1402  Jorey Buwalda             =  +0.29      158  |   +0.59 1052 |   -0.30 1902 |   +0.52 1429 |  Green Bay
1403  Savannah Stricker         =  +0.29      133  |   +0.10 1460 |   +0.18 1403 |   -3.03 1712 |  New Mexico
1404  Giana Hoddinott           =  +0.28      152  |   -0.39 1929 |   +0.68  926 |   -1.23 1566 |  Rider
1405  Kaylah Thornton           =  +0.28      205  |   -0.28 1807 |   +0.56 1018 |   -9.67 2249 |  Akron
1406  Zoe Shaw                  =  +0.28      107  |   +0.51 1126 |   -0.23 1816 |  +11.50  654 |  UC Santa Barbara
1407  Myka Perry                =  +0.28      259  |   -0.25 1772 |   +0.53 1059 |   -4.88 1864 |  SFA
1408  Makayla Jackson           =  +0.28      387  |   -0.66 2176 |   +0.94  731 |   -1.59 1601 |  Detroit Mercy
1409  Terrayah McCoy            =  +0.28      238  |   +1.24  637 |   -0.97 2521 |   -6.33 1984 |  East Texas A&M
1410  Jaidyn Gunter             =  +0.28      138  |   -0.43 1967 |   +0.71  890 |   +7.08  913 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  NaTallia Urlacher         =  +0.28      227  |   -0.52 2035 |   +0.80  824 |   -9.09 2204 |  Saint Mary's (CA)
1412  Emma Pique                =  +0.28      112  |   -0.89 2363 |   +1.17  565 |  +16.23  483 |  Texas St.
1413  Erica King                =  +0.28      235  |   +0.25 1330 |   +0.03 1568 |   -2.54 1670 |  Youngstown St.
1414  Zhen Craft                =  +0.27      142  |   +0.11 1454 |   +0.16 1431 |  +21.45  317 |  Tennessee
1415  Daisia Mitchell           =  +0.27      268  |   -1.45 2730 |   +1.72  313 |   -2.22 1646 |  App State
1416  Crislyn Rose              =  +0.27      390  |   +1.19  660 |   -0.92 2480 |   -0.72 1524 |  Arkansas St.
1417  Bailey Timmons            =  +0.27      265  |   -0.45 1984 |   +0.71  889 |   -1.53 1592 |  Louisiana
1418  Vienna Murray             =  +0.27      107  |   +0.50 1127 |   -0.23 1828 |  +23.21  273 |  Oklahoma
1419  Ari Woodard               =  +0.27      275  |   +0.67 1004 |   -0.41 2010 |   -1.54 1593 |  Seton Hall
1420  Ines Zounia               =  +0.26      123  |   +0.66 1013 |   -0.39 1995 |   +3.24 1225 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Stanislava Kabernick      =  +0.26       91  |   +0.22 1369 |   +0.04 1550 |   +3.70 1188 |  Middle Tenn.
1422  Liv Collins               =  +0.26       96  |   +0.21 1372 |   +0.05 1546 |   -8.68 2177 |  Portland St.
1423  Komari Booker             =  +0.26       96  |   +0.77  934 |   -0.51 2117 |   +0.70 1412 |  NIU
1424  Bailey Flavell            =  +0.26      305  |   +0.14 1435 |   +0.12 1469 |   -5.35 1906 |  Hawaii
1425  Nayli Padilla             =  +0.26      260  |   +0.02 1532 |   +0.23 1356 |   +2.26 1285 |  San Diego St.
1426  Hanna Medina Kajevic      =  +0.26      134  |   -1.38 2693 |   +1.63  344 |   +3.67 1193 |  Cleveland St.
1427  Taia McMechan             =  +0.25      176  |   +0.49 1140 |   -0.24 1834 |   -3.15 1725 |  Sacred Heart
1428  Josie Gilvin              =  +0.25      262  |   +0.23 1358 |   +0.03 1567 |   -1.58 1600 |  Western Ky.
1429  Caia Rose                 =  +0.25      200  |   -0.20 1733 |   +0.45 1121 |  +14.85  528 |  Wisconsin
1430  Dorja Zaja                =  +0.25      131  |   -0.23 1753 |   +0.48 1096 |  +12.14  628 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Nohealani Stores          =  +0.25      112  |   -0.89 2357 |   +1.13  586 |   +6.67  958 |  UC Irvine
1432  Mackenzie Shivers         =  +0.24      106  |   +0.07 1487 |   +0.17 1421 |   +7.69  869 |  Oregon St.
1433  Addison Rhodes            =  +0.24      219  |   +0.20 1381 |   +0.04 1554 |   +4.13 1153 |  Fairfield
1434  Yanniah Boyd              =  +0.24      378  |   +0.98  778 |   -0.74 2328 |   -1.95 1625 |  Binghamton
1435  Blayke Brackens           =  +0.24      162  |   -0.78 2270 |   +1.02  660 |   -4.14 1809 |  East Texas A&M
1436  Aurelie Vanderstraeten    =  +0.24      201  |   -0.16 1686 |   +0.39 1191 |   -2.70 1684 |  Bowling Green
1437  Emani Bennett             =  +0.24      400  |   +1.30  611 |   -1.06 2604 |   -8.19 2137 |  Kansas City
1438  Alden Yergey              =  +0.23      179  |   +0.61 1034 |   -0.37 1973 |   +6.91  939 |  UMBC
1439  Jordan Ode                =  +0.23      361  |   +1.12  700 |   -0.88 2449 |   -0.56 1514 |  Georgia Tech
1440  Taylah Murtagh            =  +0.23      225  |   -0.54 2048 |   +0.77  855 |   -2.37 1661 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Evelyn McKnight           =  +0.23      237  |   +0.34 1252 |   -0.11 1686 |   -2.91 1703 |  Youngstown St.
1442  Mary-Kate Tshibuabua      =  +0.23      281  |   +1.03  752 |   -0.80 2374 |   +4.13 1151 |  George Mason
1443  Aroa Mangas               =  +0.23      109  |   -0.52 2036 |   +0.75  865 |   -8.27 2143 |  South Alabama
1444  Maja Rohkohl              =  +0.23      165  |   +0.34 1249 |   -0.12 1697 |   +7.50  884 |  Duquesne
1445  Caroline Lyles            =  +0.22      256  |   -0.50 2019 |   +0.73  880 |   -4.56 1836 |  Tarleton St.
1446  Alisha Murray             =  +0.22      190  |   -0.97 2423 |   +1.19  553 |  -13.96 2503 |  Alabama A&M
1447  Lina Falk                 =  +0.22      302  |   -0.40 1937 |   +0.62  968 |   +2.24 1287 |  Pepperdine
1448  Amaya Redd                =  +0.22      231  |   -0.97 2425 |   +1.19  557 |   +1.90 1313 |  Tennessee Tech
1449  Kanija Daniel             =  +0.22      247  |   +0.14 1434 |   +0.08 1516 |  +15.70  499 |  Tulane
1450  Makena Christian          =  +0.21      157  |   +0.31 1274 |   -0.10 1676 |  +18.82  404 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Dionne Madjo              =  +0.21      211  |   +0.28 1294 |   -0.07 1654 |   +4.72 1093 |  San Diego St.
1452  Noelle Anthon             =  +0.21       97  |   -0.14 1674 |   +0.36 1226 |  +11.02  677 |  Marquette
1453  Morgan Sieper             =  +0.21      320  |   +0.02 1541 |   +0.19 1394 |   -2.00 1630 |  Tennessee Tech
1454  Mariah Cross              =  +0.21      200  |   +0.45 1158 |   -0.24 1844 |   +1.20 1371 |  Temple
1455  Olivia Kulyk              =  +0.21      220  |   -0.81 2300 |   +1.02  657 |   +3.95 1170 |  Fordham
1456  Gabby Wilke               =  +0.21      188  |   -0.49 2015 |   +0.70  906 |   -5.02 1876 |  Loyola Chicago
1457  Sidney Quinn              =  +0.21       93  |   -0.16 1685 |   +0.36 1224 |   -2.66 1679 |  Navy
1458  Lilli Barnes              =  +0.20      294  |   +0.82  894 |   -0.62 2221 |   -5.16 1885 |  Ball St.
1459  Jada Gay                  =  +0.20      203  |   -0.61 2113 |   +0.81  810 |   +8.13  841 |  Southern Miss.
1460  Rayne Wright              =  +0.20      197  |   +1.67  443 |   -1.47 2822 |   +9.13  781 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Natalie Ramsey            =  +0.20      105  |   -0.54 2053 |   +0.74  871 |   +5.15 1058 |  South Dakota
1462  Avery Waddington          =  +0.20      249  |   +0.36 1231 |   -0.16 1741 |   -7.74 2094 |  Montana
1463  Ally Timm                 =  +0.20      423  |   +0.69  985 |   -0.49 2095 |   +4.54 1112 |  DePaul
1464  Aniyah Riddell            =  +0.20      124  |   +0.71  967 |   -0.52 2126 |   +8.37  824 |  Idaho
1465  Megan Hollingsworth       =  +0.19      329  |   -0.61 2109 |   +0.80  822 |   +4.20 1146 |  Boston College
1466  Peris Smith               =  +0.19      162  |   -0.15 1678 |   +0.34 1239 |   -8.76 2179 |  Campbell
1467  Olivia Rodrigues          =  +0.19      254  |   -0.27 1798 |   +0.47 1110 |   -4.11 1806 |  Providence
1468  Mari Milton               =  +0.19      388  |   +0.11 1455 |   +0.08 1510 |   +0.14 1462 |  Wichita St.
1469  Mackenzie Wright-Rawls    =  +0.19      258  |   -0.74 2239 |   +0.94  735 |   +5.22 1054 |  NJIT
1470  Zoli Khalil               =  +0.19      217  |   -0.08 1620 |   +0.27 1314 |   -3.76 1771 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Shelby Bowman             =  +0.19      189  |   +0.01 1544 |   +0.18 1410 |   -2.49 1668 |  Western Ill.
1472  Brynn Lusby               =  +0.19      119  |   -0.23 1755 |   +0.42 1165 |   -3.99 1790 |  North Ala.
1473  Maggie Cavanaugh          =  +0.19      369  |   -0.31 1841 |   +0.50 1080 |   +4.57 1110 |  New Hampshire
1474  Taryn Campbell            =  +0.18      275  |   +0.68  996 |   -0.49 2104 |   -8.29 2150 |  Central Conn. St.
1475  Riana Callihan            =  +0.18       93  |   -0.08 1617 |   +0.26 1333 |   -8.37 2159 |  Troy
1476  D'Myjah Bolds             =  +0.18      362  |   +1.75  414 |   -1.57 2881 |   +3.21 1230 |  Saint Louis
1477  Emma Lizotte              =  +0.18       97  |   -0.40 1939 |   +0.58  995 |   -0.53 1510 |  Holy Cross
1478  KaMyra Barber             =  +0.18      204  |   -0.27 1799 |   +0.45 1125 |   +0.76 1405 |  North Texas
1479  Brooklyn Hall             =  +0.17      275  |   +0.35 1244 |   -0.18 1763 |   +3.35 1214 |  Marquette
1480  Hannah Robbins            =  +0.16      264  |   -0.04 1589 |   +0.20 1387 |   -0.52 1509 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Delainey Miller           =  +0.16      270  |   +0.81  899 |   -0.65 2253 |   +0.45 1438 |  Santa Clara
1482  Apostolia Zormpala        =  +0.16       98  |   +1.11  703 |   -0.95 2508 |   -3.59 1759 |  UTEP
1483  Lily Graves               =  +0.16      141  |   -0.61 2115 |   +0.77  856 |   -9.09 2203 |  Southern Ind.
1484  Bailey Tabeling           =  +0.16      254  |   +0.11 1456 |   +0.05 1547 |   -2.96 1706 |  Ohio
1485  Zaniyah Williams          =  +0.15       97  |   -0.16 1693 |   +0.32 1264 |   +4.38 1130 |  Auburn
1486  Kya Smith                 =  +0.15      297  |   -0.18 1712 |   +0.34 1243 |   +1.64 1339 |  Army West Point
1487  Frances Ulysse            =  +0.15      222  |   +1.38  564 |   -1.23 2704 |   -1.97 1628 |  Delaware
1488  Jahzara Green             =  +0.15       93  |   -0.61 2110 |   +0.76  858 |   -5.28 1902 |  Saint Joseph's
1489  Danni Scully              =  +0.15      144  |   +0.97  793 |   -0.82 2398 |   +0.50 1432 |  Ohio
1490  Isabella Casey            =  +0.15      207  |   +1.10  711 |   -0.95 2509 |   +1.96 1307 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Julia Leach               =  +0.15      216  |   -0.98 2438 |   +1.13  590 |   +2.25 1286 |  Air Force
1492  Aleah Snead               =  +0.15      233  |   +0.27 1313 |   -0.12 1708 |   -5.20 1887 |  Saint Joseph's
1493  Paula Tirado              =  +0.14       96  |   +0.01 1548 |   +0.13 1453 |   +8.37  825 |  San Francisco
1494  Sienna Dauer              =  +0.14      196  |   -0.65 2159 |   +0.79  832 |   +7.60  877 |  UNCW
1495  Ritorya Tamilo            =  +0.14      265  |   -0.16 1687 |   +0.30 1289 |   -6.03 1956 |  Hawaii
1496  Maggie Taylor             =  +0.14      121  |   -0.18 1714 |   +0.32 1259 |   -5.50 1918 |  Drake
1497  Teagan Mallegni           =  +0.14      299  |   +0.27 1308 |   -0.13 1717 |  +12.82  602 |  Wisconsin
1498  Jim'Miyah Branton         =  +0.14      244  |   -0.44 1970 |   +0.57 1003 |   +5.85 1011 |  Austin Peay
1499  Joy Madison-Key           =  +0.13      285  |   -0.29 1822 |   +0.43 1153 |  +10.73  688 |  Louisiana Tech
1500  Myriam Traore             =  +0.13      238  |   -0.46 1990 |   +0.59  988 |   -0.23 1484 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Julia Wilson              =  +0.13      114  |   +1.21  649 |   -1.08 2617 |   +4.58 1109 |  Gonzaga
1502  Whitney Stafford          =  +0.13      287  |   +0.02 1542 |   +0.11 1477 |  -11.30 2358 |  Kent St.
1503  Zeryhia Aokuso            =  +0.13      232  |   +0.50 1132 |   -0.37 1970 |   +2.40 1275 |  Gonzaga
1504  Carletta Bennett          =  +0.13      316  |   +0.43 1173 |   -0.31 1914 |   -1.18 1565 |  Binghamton
1505  Tiani Ellison             =  +0.12      171  |   +0.18 1396 |   -0.06 1649 |   -4.71 1850 |  Central Ark.
1506  Johanna Flores            =  +0.12      182  |   -0.14 1667 |   +0.26 1331 |   -3.43 1745 |  Iona
1507  Xai Whitfield             =  +0.12      271  |   +0.06 1497 |   +0.06 1537 |   -0.09 1476 |  Middle Tenn.
1508  Lizzie Holder             =  +0.12      208  |   +0.24 1341 |   -0.11 1693 |   -6.60 2009 |  Navy
1509  Emma Zuccon               =  +0.12      184  |   +0.63 1025 |   -0.50 2112 |   -6.87 2033 |  UAlbany
1510  Aliyah Green              =  +0.12      156  |   -0.43 1968 |   +0.55 1028 |   -8.66 2176 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Kyndal Graham             =  +0.12      161  |   +0.18 1402 |   -0.06 1646 |   -0.13 1478 |  North Texas
1512  Julianna Almeida          =  +0.12      312  |   +1.68  435 |   -1.56 2870 |   -5.12 1882 |  Navy
1513  Izzy McPherson            =  +0.12      310  |   -0.64 2143 |   +0.76  863 |   +6.53  968 |  Chattanooga
1514  Gabby Mundy               =  +0.11      148  |   +0.40 1205 |   -0.28 1887 |   -5.40 1911 |  Wofford
1515  Macie Taylor              =  +0.11      335  |   +0.74  949 |   -0.63 2234 |   -0.07 1475 |  Cleveland St.
1516  Sydney Bass               =  +0.11      230  |   -0.44 1969 |   +0.54 1042 |   -2.64 1678 |  Loyola Maryland
1517  Maayan Cohen              =  +0.10      235  |   +0.11 1457 |   -0.00 1598 |   +4.23 1144 |  Middle Tenn.
1518  Jayla Constant            =  +0.10      308  |   -0.05 1607 |   +0.15 1434 |   -3.41 1742 |  UNLV
1519  Madison Huhn              =  +0.10      114  |   +0.73  954 |   -0.63 2232 |  -13.64 2489 |  UTRGV
1520  Cloe Vecina               =  +0.10      314  |   +0.65 1017 |   -0.55 2151 |   +3.67 1192 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jahda Denis               =  +0.10      417  |   +1.44  533 |   -1.34 2760 |   +2.87 1256 |  Saint Louis
1522  Cora Horvath              =  +0.10      268  |   +0.20 1377 |   -0.11 1687 |   -5.01 1874 |  East Texas A&M
1523  D'Asia Thomas-Harris      =  +0.10      231  |   -0.32 1853 |   +0.42 1166 |   +9.77  740 |  Arkansas
1524  Alana Rouser              =  +0.10      161  |   +0.12 1448 |   -0.02 1610 |   +0.28 1450 |  Charlotte
1525  Aryelle Stevens           =  +0.09      208  |   +0.72  964 |   -0.62 2225 |  -11.28 2355 |  Georgia St.
1526  Sara Schmerbach           =  +0.09      160  |   +0.47 1146 |   -0.38 1984 |   -1.00 1548 |  Santa Clara
1527  Mahogany Chandler-Roberts =  +0.09      460  |   +1.28  618 |   -1.19 2679 |   +7.55  879 |  UCF
1528  Nevaeh Scott              =  +0.08      278  |   +0.13 1443 |   -0.04 1631 |   -2.35 1659 |  ULM
1529  Miriam Diala              =  +0.08      108  |   +1.44  535 |   -1.35 2767 |   -1.86 1618 |  Toledo
1530  Abbie Boutilier           =  +0.08      245  |   -2.05 2999 |   +2.13  179 |  -13.97 2504 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Helena Danielewicz        =  +0.08      220  |   +0.42 1181 |   -0.34 1949 |   +6.81  949 |  Wake Forest
1532  Destiny Lewis             =  +0.08      101  |   -0.37 1909 |   +0.45 1127 |  -19.27 2747 |  Grambling
1533  Hayven Smith              =  +0.08      219  |   +0.72  962 |   -0.64 2246 |   -1.25 1568 |  Western Ky.
1534  Jorah Eppley              =  +0.07      274  |   +0.58 1062 |   -0.51 2115 |  -12.61 2435 |  Stetson
1535  Kennedy Lee               =  +0.07      192  |   -0.59 2096 |   +0.66  939 |   +2.08 1300 |  San Diego St.
1536  Elizabeth Lavoie          =  +0.07      172  |   +0.09 1466 |   -0.02 1615 |   +2.76 1265 |  New Hampshire
1537  Ariadna Termis            =  +0.07      294  |   +0.23 1346 |   -0.17 1745 |   -0.98 1546 |  Georgia Tech
1538  Georgia Simonsen          =  +0.06      257  |   -0.79 2278 |   +0.85  785 |   -4.80 1855 |  Radford
1539  Taelar Felton             =  +0.06      155  |   -0.08 1623 |   +0.15 1444 |  -26.19 2989 |  Southern U.
1540  Kiara Croskey             =  +0.06      254  |   -1.22 2606 |   +1.28  510 |   +5.92 1009 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Olivia Brown              =  +0.06      248  |   +0.80  905 |   -0.75 2337 |  -11.30 2359 |  Wright St.
1542  Jasmine Nivar             =  +0.05      184  |   -0.39 1932 |   +0.44 1134 |   +8.39  822 |  Florida St.
1543  Kya Hurt                  =  +0.05      131  |   +0.66 1008 |   -0.61 2209 |   +9.77  741 |  UCF
1544  Jordan Thomas             =  +0.05      157  |   +0.29 1287 |   -0.24 1833 |  +12.16  624 |  Georgia
1545  Desireck Nieves           =  +0.05      301  |   -0.41 1944 |   +0.45 1124 |  -12.82 2446 |  Stetson
1546  Quinn Eubank              =  +0.05      321  |   -0.13 1657 |   +0.17 1414 |   -6.91 2035 |  Belmont
1547  Maren Schmotzer           =  +0.05      179  |   -0.78 2272 |   +0.83  797 |  -11.31 2360 |  UNI
1548  Kassidy Thompson          =  +0.04      210  |   -0.25 1773 |   +0.29 1298 |   +5.10 1061 |  New Hampshire
1549  Summah Hanson             =  +0.04      184  |   -0.91 2377 |   +0.96  712 |   +3.99 1164 |  UC Irvine
1550  Jaety Mandaquit           =  +0.04      153  |   -0.22 1745 |   +0.26 1328 |   +3.70 1189 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jordan Jones              =  +0.04      145  |   -0.54 2049 |   +0.58  993 |   +5.94 1006 |  Florida
1552  Brynn Smith               =  +0.04      127  |   -0.13 1659 |   +0.17 1422 |   +6.93  934 |  Portland
1553  Justice Zimmerman         =  +0.04      122  |   -0.62 2129 |   +0.66  936 |   +5.73 1024 |  Western Caro.
1554  Jordan Barnes             =  +0.04      104  |   +0.44 1168 |   -0.40 2006 |   -1.06 1554 |  Rider
1555  Chloe Vasquez             =  +0.03      348  |   -0.09 1634 |   +0.13 1458 |   -0.04 1473 |  Iona
1556  Claudia Lazaro            =  +0.03      235  |   -0.35 1883 |   +0.38 1199 |   -5.24 1896 |  New Haven
1557  Marta Moscarella          =  +0.03      161  |   +0.79  916 |   -0.76 2349 |   +3.72 1186 |  Xavier
1558  Kamille Brown             =  +0.03      238  |   +0.68  987 |   -0.65 2254 |   -1.50 1587 |  Western Ky.
1559  Denza Allen               =  +0.03      235  |   +0.24 1338 |   -0.21 1794 |   -7.44 2067 |  Valparaiso
1560  Helen Holley              =  +0.03      166  |   -0.01 1558 |   +0.03 1562 |   -7.41 2063 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Stacy Chovino             =  +0.03      269  |   -0.17 1703 |   +0.20 1390 |   +6.43  977 |  New Mexico St.
1562  Ave Odegard               =  +0.02      142  |   +0.37 1228 |   -0.34 1947 |  -10.23 2282 |  Saint Mary's (CA)
1563  Zoe Shanahan              =  +0.02      112  |   -0.12 1647 |   +0.14 1446 |   +0.54 1427 |  Pepperdine
1564  Eanae Dagons              =  +0.02      279  |   -0.51 2029 |   +0.53 1056 |   -1.03 1552 |  Indiana St.
1565  Lili Harrison             =  +0.02      125  |   -0.65 2160 |   +0.67  934 |   -0.34 1491 |  Wichita St.
1566  Rosa Smith                =  +0.01      211  |   -0.56 2066 |   +0.57 1013 |   +3.61 1197 |  UC San Diego
1567  Justine Mouyokolo         =  +0.01      148  |   +0.10 1461 |   -0.10 1674 |   +7.08  914 |  New Mexico St.
1568  Joniyah Bland-Fitzpatrick =  +0.01      274  |   +0.53 1101 |   -0.53 2135 |   -1.34 1571 |  Bowling Green
1569  Lexi Carlsen              =  +0.00      236  |   +0.88  856 |   -0.88 2444 |   -4.46 1828 |  Drake
1570  Jasmynne Gibson           =  +0.00      227  |   +0.33 1259 |   -0.33 1934 |   +9.02  786 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  CJ Wilson                 =  -0.00      305  |   -0.28 1806 |   +0.28 1305 |   -8.98 2196 |  South Alabama
1572  Kailyn Gilbert            =  -0.00      428  |   -0.81 2301 |   +0.81  812 |   +6.02 1003 |  Texas A&M
1573  Isla Juffermans           =  -0.00      234  |   -0.14 1666 |   +0.13 1451 |   -4.63 1845 |  Col. of Charleston
1574  Clearia Peterson          =  -0.00      153  |   -0.96 2416 |   +0.96  710 |   +5.67 1027 |  Austin Peay
1575  Karina Gordon             =  -0.01      247  |   +0.53 1102 |   -0.54 2144 |   -2.77 1690 |  FGCU
1576  Kate Holmquist            =  -0.01      112  |   -0.70 2207 |   +0.69  914 |   -6.29 1980 |  Montana
1577  Chelsy Singleton          =  -0.01      185  |   -0.40 1942 |   +0.40 1187 |   -7.63 2083 |  A&M-Corpus Christi
1578  Madison Lepley            =  -0.01      136  |   -0.35 1879 |   +0.34 1240 |   -3.46 1747 |  Purdue Fort Wayne
1579  Geren Hawthorne           =  -0.01      107  |   -0.38 1918 |   +0.37 1208 |   -9.50 2234 |  Jacksonville
1580  Khadee Hession            =  -0.01      231  |   -0.04 1592 |   +0.03 1565 |  +14.04  556 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Izzy Pugh                 =  -0.02      250  |   +0.63 1024 |   -0.64 2242 |   -4.51 1832 |  Milwaukee
1582  Markayla Holland          =  -0.02      345  |   -0.78 2273 |   +0.77  854 |   +2.04 1302 |  Ga. Southern
1583  Dayana Mendes             =  -0.02      172  |   +0.17 1411 |   -0.18 1765 |  +14.18  552 |  Miami (FL)
1584  Mary Copple               =  -0.02      111  |   -1.31 2657 |   +1.29  506 |   -6.07 1963 |  Canisius
1585  Taliah Cornish            =  -0.02      105  |   +0.02 1535 |   -0.04 1632 |   +1.43 1353 |  Charlotte
1586  Magda Freire              =  -0.02      173  |   +0.44 1170 |   -0.46 2068 |   -1.96 1627 |  Dartmouth
1587  Chloe Oliver              =  -0.02      304  |   +0.96  796 |   -0.99 2545 |   -0.32 1488 |  Cleveland St.
1588  Sumayah Sugapong          =  -0.02      340  |   +0.47 1147 |   -0.50 2105 |   +6.04 1002 |  Arizona
1589  Mariah Sain               =  -0.03      287  |   -0.62 2121 |   +0.59  985 |   +0.94 1391 |  Charlotte
1590  Nyla McFadden             =  -0.03      212  |   +0.06 1494 |   -0.09 1671 |   +7.62  872 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Wilma Tuomi               =  -0.03      259  |   -0.21 1738 |   +0.18 1407 |   +0.74 1408 |  Iona
1592  Rylee Bess                =  -0.03      326  |   -1.28 2642 |   +1.25  514 |   +4.85 1082 |  High Point
1593  Haven Joseph              =  -0.03      185  |   -0.64 2140 |   +0.60  978 |  -13.71 2491 |  Oral Roberts
1594  Karolina Padilla          =  -0.03      199  |   -1.39 2699 |   +1.35  469 |  -10.61 2303 |  Denver
1595  Ellie Richardson          =  -0.03      259  |   +0.35 1247 |   -0.38 1982 |   +5.08 1064 |  Western Caro.
1596  Maria Sánchez Pitarch     =  -0.04      299  |   -0.03 1584 |   -0.01 1600 |   -6.26 1976 |  Canisius
1597  Kimora Jenkins            =  -0.04      105  |   +0.14 1432 |   -0.18 1762 |   -2.91 1704 |  Mercer
1598  SaBreya Monsanto          =  -0.04      155  |   -1.15 2548 |   +1.11  600 |   -0.40 1499 |  ETSU
1599  Ciniya Moore              =  -0.04      249  |   +0.76  939 |   -0.80 2377 |   +3.53 1203 |  Yale
1600  Shay Shippen              =  -0.04      178  |   +0.15 1421 |   -0.20 1778 |   -7.61 2081 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Isabel Joao               =  -0.04      288  |   -0.94 2395 |   +0.89  758 |   +0.79 1403 |  UTEP
1602  Maeva GAUFFRENET          =  -0.04      157  |   -0.26 1790 |   +0.22 1371 |   +1.49 1349 |  Idaho St.
1603  Amina Gray                =  -0.05      375  |   -0.56 2070 |   +0.51 1070 |   -1.10 1558 |  Arkansas St.
1604  Savannah White            =  -0.05      281  |   -0.28 1808 |   +0.23 1354 |  -13.75 2493 |  Penn St.
1605  Yirsy Quéliz              =  -0.05      271  |   -0.68 2189 |   +0.63  963 |   -0.77 1527 |  Northeastern
1606  Opal Bird                 =  -0.05      329  |   -0.13 1658 |   +0.08 1515 |   +5.36 1044 |  Wake Forest
1607  Ava Zediker               =  -0.05      371  |   +0.86  873 |   -0.91 2470 |   -2.24 1647 |  Creighton
1608  Sophia Loden              =  -0.05      223  |   +0.61 1030 |   -0.66 2262 |  -11.68 2382 |  Southern Ind.
1609  Celeste Harper            =  -0.05      216  |   -0.15 1682 |   +0.10 1493 |   -1.64 1607 |  Manhattan
1610  Mia Hammonds              =  -0.06      270  |   -0.61 2114 |   +0.55 1030 |   -5.36 1907 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Mikayla Johnson           =  -0.06      150  |   +0.75  946 |   -0.81 2395 |  +10.40  709 |  UCF
1612  Nevaeh Lucious            =  -0.07      197  |   -0.90 2367 |   +0.83  792 |   +3.19 1232 |  Missouri St.
1613  Madilyn Dogs              =  -0.07      271  |   -1.10 2519 |   +1.04  648 |   +3.39 1211 |  NJIT
1614  Sofia Wilson              =  -0.07      298  |   +0.06 1495 |   -0.13 1719 |   -6.60 2008 |  Mercyhurst
1615  N'na Konate               =  -0.07      148  |   -0.05 1598 |   -0.02 1611 |   +3.18 1233 |  George Washington
1616  Lydia Cajuste             =  -0.07      185  |   +0.23 1345 |   -0.30 1909 |   -3.89 1781 |  SFA
1617  Aubrie Kierscht           =  -0.07      198  |   -0.50 2023 |   +0.43 1140 |   +2.80 1260 |  USC Upstate
1618  Silvia Gonzalez           =  -0.07      270  |   +0.87  866 |   -0.94 2494 |   +0.71 1410 |  Cleveland St.
1619  Miyah Brown               =  -0.07      307  |   +0.23 1347 |   -0.31 1913 |   +6.43  976 |  UIC
1620  Abby Jegede               =  -0.07      228  |   -0.90 2370 |   +0.83  798 |   -3.43 1744 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Camryn O'Neil             =  -0.07      207  |   -0.39 1926 |   +0.32 1266 |  -12.34 2414 |  Jackson St.
1622  Mary Gibbons              =  -0.08      278  |   -0.22 1747 |   +0.15 1442 |   -6.40 1992 |  Navy
1623  Aidan Langley             =  -0.08      226  |   -0.19 1719 |   +0.11 1478 |   -3.40 1740 |  Loyola Maryland
1624  Gabby Reynolds            =  -0.08      298  |   +0.35 1239 |   -0.43 2038 |   +3.24 1227 |  George Washington
1625  Aiyanna Perkins           =  -0.09      277  |   -0.62 2123 |   +0.53 1053 |   -0.35 1492 |  Massachusetts
1626  Hilary Fuller             =  -0.10      127  |   -0.63 2130 |   +0.53 1055 |   +8.47  820 |  Oregon
1627  Maria Messling            =  -0.10      188  |   +0.12 1450 |   -0.21 1801 |   -1.82 1615 |  Western Ill.
1628  Deja Evans                =  -0.10      241  |   +0.16 1420 |   -0.26 1852 |   -5.86 1946 |  Saint Joseph's
1629  Elyse Mitchell            =  -0.10      186  |   -0.39 1924 |   +0.29 1303 |  -11.36 2363 |  CSU Bakersfield
1630  Jayla Hearp               =  -0.11      279  |   +0.38 1216 |   -0.49 2100 |   -1.68 1610 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Melissa Odom              =  -0.11      157  |   +0.08 1481 |   -0.19 1768 |  +10.16  723 |  Florida St.
1632  Princess Moody            =  -0.11      349  |   -1.77 2900 |   +1.66  332 |   -5.04 1879 |  Providence
1633  Colleen Phiri             =  -0.11      283  |   -0.81 2299 |   +0.70  907 |   -3.98 1788 |  Holy Cross
1634  Logan Luebbers Palmer     =  -0.11      217  |   +0.09 1474 |   -0.20 1784 |   -5.48 1916 |  Radford
1635  Kirstine Munk             =  -0.12      195  |   -0.55 2059 |   +0.43 1143 |  -12.51 2425 |  Portland St.
1636  Ellery Minch              =  -0.12      118  |   +0.16 1415 |   -0.27 1875 |   -3.37 1739 |  Western Ky.
1637  Francesca Schiro          =  -0.12      363  |   +0.10 1459 |   -0.22 1810 |   +0.20 1452 |  Siena
1638  Jaelynn Housey            =  -0.12      275  |   -0.61 2108 |   +0.48 1090 |   -5.28 1901 |  Fla. Atlantic
1639  Laura Silva               =  -0.12      257  |   -1.19 2588 |   +1.07  630 |   -6.49 1999 |  Winthrop
1640  Kat Righeimer             =  -0.13      155  |   +2.37  233 |   -2.50 3119 |   +1.85 1318 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Anna Habra                =  -0.13      289  |   -0.90 2365 |   +0.77  853 |   -9.30 2221 |  Eastern Mich.
1642  Jada Williams             =  -0.13      193  |   +0.27 1310 |   -0.40 2000 |   -7.90 2109 |  Milwaukee
1643  Maya Thompson             =  -0.13      132  |   +1.84  386 |   -1.97 3015 |   -6.27 1978 |  New Mexico
1644  Samantha Serrano          =  -0.13      183  |   -0.97 2427 |   +0.84  790 |   -7.05 2039 |  East Texas A&M
1645  Tierney Kelsey            =  -0.13      315  |   +0.89  852 |   -1.02 2573 |   +2.88 1252 |  Memphis
1646  Abigail Holtman           =  -0.13      281  |   -0.50 2020 |   +0.37 1215 |   +1.92 1310 |  Mercer
1647  Skyla Tuthill             =  -0.13      310  |   +0.33 1254 |   -0.47 2077 |   -6.15 1967 |  Fla. Atlantic
1648  Cheyanne Kemp             =  -0.13      168  |   +0.17 1409 |   -0.30 1910 |   -3.94 1786 |  Central Ark.
1649  Mason Quinn               =  -0.14      290  |   +0.98  777 |   -1.12 2633 |   +0.55 1425 |  Boise St.
1650  Brenna Burk               =  -0.14      268  |   -0.51 2027 |   +0.37 1213 |  -11.42 2366 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Katlin Kangur             =  -0.14       93  |   +0.37 1230 |   -0.50 2113 |   +5.60 1032 |  Idaho
1652  Maya Linton               =  -0.14      123  |   -0.25 1775 |   +0.11 1479 |   -4.90 1866 |  UTSA
1653  Audrey Shindelar          =  -0.14      223  |   +0.43 1174 |   -0.57 2168 |   -4.85 1861 |  South Dakota St.
1654  Lucia Navarro             =  -0.14      155  |   -0.56 2073 |   +0.42 1170 |   -7.51 2073 |  Tarleton St.
1655  Claire Sheppard           =  -0.15      176  |   -0.15 1677 |   +0.00 1591 |   -4.72 1852 |  South Dakota St.
1656  Evelyn Shane              =  -0.15      255  |   +1.29  613 |   -1.44 2813 |   +1.87 1315 |  Saint Louis
1657  Jada Graves               =  -0.15      176  |   -1.05 2481 |   +0.90  753 |   -5.85 1944 |  Lamar University
1658  Liz Freihofer             =  -0.15      356  |   -0.45 1978 |   +0.30 1291 |   +0.39 1442 |  Eastern Ky.
1659  Toni Smith                =  -0.15       95  |   +0.55 1090 |   -0.70 2287 |   -5.94 1951 |  American
1660  Olivia Stephens           =  -0.15      142  |   -0.20 1729 |   +0.05 1548 |   -0.86 1537 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jenna Villa               =  -0.15      321  |   +0.29 1284 |   -0.45 2054 |   +0.05 1467 |  Oregon St.
1662  Olivia McGhee             =  -0.16      173  |   -0.31 1838 |   +0.16 1433 |   +6.31  983 |  Virginia
1663  Meghan Gentile            =  -0.16      264  |   +0.46 1153 |   -0.62 2223 |   +0.66 1419 |  West Ga.
1664  Madison Roman             =  -0.16      325  |   +0.24 1332 |   -0.40 2003 |   -0.88 1540 |  UAlbany
1665  Peyton Hill               =  -0.16      346  |   +0.74  948 |   -0.90 2466 |  -10.67 2308 |  Eastern Mich.
1666  Kamryn Mafua              =  -0.16       92  |   +0.57 1067 |   -0.73 2324 |   +6.51  969 |  Utah
1667  Jala Wilson               =  -0.16      223  |   -0.61 2111 |   +0.45 1131 |   +1.23 1368 |  Mercer
1668  Keelie O'Hollaren         =  -0.16      326  |   -0.04 1591 |   -0.12 1710 |   +1.65 1338 |  Air Force
1669  Jaidyn Harper             =  -0.16      116  |   -0.72 2227 |   +0.55 1027 |   +2.30 1281 |  ETSU
1670  Alexis Eberz              =  -0.17      211  |   +0.86  869 |   -1.02 2579 |   -1.72 1612 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Sydney Mobley             =  -0.17      178  |   -0.20 1727 |   +0.03 1564 |  +15.11  520 |  Ohio St.
1672  Klarissa Goode            =  -0.17      135  |   +0.79  913 |   -0.97 2524 |   -3.35 1738 |  Binghamton
1673  Eleecia Carter            =  -0.17      226  |   +0.41 1194 |   -0.58 2179 |   +0.33 1447 |  UAB
1674  Nicole Steiner            =  -0.18      174  |   +0.14 1430 |   -0.32 1929 |   +4.97 1076 |  UC Santa Barbara
1675  Madison Hurta             =  -0.18      114  |   +1.15  682 |   -1.32 2755 |   -7.74 2096 |  Houston Christian
1676  Miya Giles-Jones          =  -0.18      156  |   -0.09 1626 |   -0.10 1675 |  -10.03 2271 |  Florida A&M
1677  Paula Lopez               =  -0.18      432  |   +0.06 1498 |   -0.25 1845 |   -1.32 1570 |  Detroit Mercy
1678  Kobi Barnes               =  -0.19      214  |   +1.29  616 |   -1.47 2826 |   +0.93 1394 |  West Ga.
1679  Aliya McIver              =  -0.19      269  |   -0.73 2234 |   +0.55 1040 |   -3.50 1752 |  Rider
1680  Caylee Simpson            =  -0.19      170  |   -0.68 2190 |   +0.49 1088 |  -10.12 2276 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Courtney Smith            =  -0.19      175  |   +0.12 1451 |   -0.31 1912 |   -9.24 2216 |  Morehead St.
1682  Ana Beatriz Passos Alves  =  -0.19       92  |   +0.11 1452 |   -0.30 1911 |   +9.27  771 |  Idaho
1683  Jada Kennedy              =  -0.19      139  |   +0.76  937 |   -0.95 2507 |   +3.46 1209 |  Portland
1684  Oralye Kiefer             =  -0.19      240  |   -0.08 1621 |   -0.11 1691 |   -6.69 2018 |  Sacred Heart
1685  Katka Sediva              =  -0.19       97  |   -0.40 1940 |   +0.21 1380 |   +8.54  815 |  Purdue
1686  Sophia Mindermann         =  -0.20      261  |   -0.13 1661 |   -0.07 1653 |   -8.15 2132 |  Pacific
1687  Kennedy Hall              =  -0.20       98  |   -0.36 1899 |   +0.16 1428 |   -7.12 2044 |  Hampton
1688  Precious Omoshola         =  -0.21      184  |   -0.02 1578 |   -0.18 1764 |   +2.96 1246 |  Fordham
1689  Aubree Hupp               =  -0.21      269  |   +0.08 1475 |   -0.29 1895 |   -6.34 1987 |  Canisius
1690  Averi Aaron               =  -0.21      287  |   -0.03 1582 |   -0.19 1766 |   +6.82  947 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Bailey Hape               =  -0.21      141  |   -0.79 2284 |   +0.58  992 |  -13.05 2460 |  Samford
1692  Felicia Jacobs            =  -0.21      182  |   -1.45 2735 |   +1.24  523 |   -2.41 1665 |  Hofstra
1693  Emma Zuniga               =  -0.22      232  |   +0.86  870 |   -1.08 2614 |  -11.89 2390 |  Portland St.
1694  Eva Bradshaw              =  -0.22      108  |   +0.23 1354 |   -0.45 2057 |   -7.15 2046 |  Stetson
1695  Braxcynn Baker            =  -0.22      318  |   -0.66 2170 |   +0.43 1141 |   +4.42 1125 |  Southern Ill.
1696  Kyra Perkins              =  -0.22      215  |   +0.17 1410 |   -0.39 1991 |   +2.67 1266 |  Ga. Southern
1697  Sam Wills                 =  -0.23      110  |   +0.07 1490 |   -0.30 1898 |   -4.68 1848 |  Harvard
1698  Mary Carden               =  -0.23       92  |   -0.18 1709 |   -0.05 1640 |   +1.67 1337 |  Cincinnati
1699  Holland Harris            =  -0.23      145  |   -0.76 2249 |   +0.53 1061 |  +10.35  712 |  Clemson
1700  Norah Clark               =  -0.23      287  |   -0.58 2094 |   +0.35 1229 |  -10.47 2295 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Tamar Bargal              =  -0.23      105  |   -0.33 1859 |   +0.10 1491 |   -5.27 1898 |  San Jose St.
1702  Makenzie Luehring         =  -0.24      260  |   +0.39 1214 |   -0.62 2227 |   -9.39 2226 |  Oakland
1703  Angel Jones               =  -0.24      279  |   -1.57 2802 |   +1.33  482 |   -2.19 1644 |  Hofstra
1704  Kyraha Parnell            =  -0.24      125  |   +0.18 1399 |   -0.42 2027 |   +7.06  919 |  Furman
1705  Audrey Annee              =  -0.24      108  |   -0.47 1999 |   +0.22 1368 |   +0.69 1414 |  Army West Point
1706  Peyton White              =  -0.25       99  |   -0.69 2205 |   +0.44 1135 |   -5.50 1917 |  Towson
1707  Ella Wickstrom            =  -0.25      225  |   +0.03 1531 |   -0.28 1881 |   -6.21 1969 |  Buffalo
1708  Jovana Jevtovic           =  -0.26      119  |   +0.16 1414 |   -0.41 2018 |  +11.09  673 |  California
1709  Eva Wilkerson             =  -0.26      202  |   -1.25 2622 |   +0.99  690 |   -4.55 1835 |  Towson
1710  Drew Jordon               =  -0.26      144  |   -1.35 2677 |   +1.09  613 |   -7.18 2047 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Karma Wynn                =  -0.26      205  |   +0.06 1501 |   -0.32 1922 |  -11.77 2386 |  Northwestern St.
1712  Naomi Benson              =  -0.26      126  |   -0.37 1911 |   +0.11 1474 |   +5.79 1017 |  Cincinnati
1713  Allyson Ferguson          =  -0.26      161  |   -0.95 2400 |   +0.69  918 |   -3.05 1715 |  Arkansas St.
1714  Alexis Hess               =  -0.26      163  |   -0.82 2311 |   +0.56 1019 |   +3.55 1201 |  Sacramento St.
1715  Cate Carlson              =  -0.26      272  |   -0.48 2006 |   +0.21 1376 |   -5.24 1895 |  Radford
1716  Jessie Joaquim            =  -0.26      305  |   -0.70 2213 |   +0.44 1137 |   -6.71 2021 |  Akron
1717  Autumn McCall             =  -0.26      205  |   -0.56 2075 |   +0.30 1285 |   -1.16 1563 |  St. Thomas (MN)
1718  Stephie Salumu            =  -0.26      234  |   -1.11 2529 |   +0.85  784 |  -14.60 2534 |  Northwestern St.
1719  Taylor Spencer            =  -0.26      117  |   +0.40 1199 |   -0.66 2261 |   -4.67 1847 |  Sam Houston
1720  Destini Craig             =  -0.27      279  |   +0.97  785 |   -1.24 2711 |   -3.77 1773 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Celena Grant              =  -0.27      212  |   +0.40 1204 |   -0.67 2266 |   -8.59 2169 |  Canisius
1722  Alayna Kraus              =  -0.27      188  |   -0.05 1606 |   -0.22 1806 |   +0.91 1397 |  San Diego St.
1723  Leah West                 =  -0.27       92  |   +0.63 1021 |   -0.91 2471 |  -10.47 2293 |  Belmont
1724  Charia Smith              =  -0.27      358  |   +0.91  838 |   -1.18 2676 |   -0.52 1508 |  Bradley
1725  Emma Deste                =  -0.28      113  |   -0.84 2327 |   +0.56 1017 |  -15.25 2572 |  North Ala.
1726  Tayla Barros              =  -0.28      205  |   -1.21 2596 |   +0.93  739 |   -8.19 2138 |  Troy
1727  Aliyah Duval              =  -0.28      160  |   +0.02 1533 |   -0.30 1908 |  -16.45 2627 |  Oral Roberts
1728  Mar'Cyah Willis           =  -0.28      110  |   -0.07 1611 |   -0.21 1800 |   -9.60 2244 |  Sam Houston
1729  ZaRihanna Rudolph         =  -0.28      224  |   +0.68  992 |   -0.96 2517 |   -6.79 2027 |  Jacksonville
1730  Briana Rivera             =  -0.29      320  |   -0.31 1835 |   +0.02 1572 |  -10.90 2321 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Zaviyana Madison          =  -0.29      189  |   -0.56 2065 |   +0.27 1316 |   -4.13 1808 |  UIW
1732  MELONEY.THAMES            =  -0.29      252  |   -0.20 1724 |   -0.09 1670 |   +7.33  900 |  Southern Miss.
1733  Audreonia Benson          =  -0.29      199  |   -1.06 2489 |   +0.77  848 |   -3.07 1716 |  Arkansas St.
1734  Jayla McClinton           =  -0.29      174  |   +0.59 1047 |   -0.89 2453 |   -8.27 2147 |  SIUE
1735  Tina Njike                =  -0.29      262  |   -0.48 2005 |   +0.18 1404 |   +2.37 1277 |  Penn
1736  Zy Thompson               =  -0.29      160  |   -0.24 1765 |   -0.05 1641 |   -2.57 1673 |  McNeese
1737  Kayte-Madison Bjornstad   =  -0.29      257  |   +0.13 1442 |   -0.42 2029 |  -11.14 2346 |  Samford
1738  Lanelle Wright            =  -0.30      188  |   -0.05 1608 |   -0.24 1838 |   +1.05 1382 |  Grand Canyon
1739  Cora Olsen                =  -0.30      186  |   -1.26 2629 |   +0.96  711 |   -7.75 2099 |  Omaha
1740  Carsyn Swaney             =  -0.30      170  |   -0.24 1757 |   -0.06 1652 |   -3.45 1746 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Myah Hazelton             =  -0.30      153  |   -1.26 2632 |   +0.96  709 |   +9.23  775 |  Rice
1742  Ada Anamekwe              =  -0.30      233  |   -0.77 2262 |   +0.47 1105 |   +0.54 1426 |  Mercer
1743  E'Zaria Adams             =  -0.30      185  |   +1.62  463 |   -1.92 3002 |   -5.03 1878 |  IU Indy
1744  Marya Hudgins             =  -0.30      126  |   -0.54 2055 |   +0.24 1349 |  +12.58  609 |  West Virginia
1745  JaKayla Thompson          =  -0.30      196  |   -1.49 2762 |   +1.19  555 |   -7.30 2056 |  Liberty
1746  Olivia Fleming            =  -0.30      271  |   -0.58 2092 |   +0.28 1309 |   -5.70 1934 |  Lehigh
1747  Rezia Castillo            =  -0.31      289  |   -0.84 2328 |   +0.53 1050 |   -6.23 1972 |  East Texas A&M
1748  Britiya Curtis            =  -0.31      296  |   -0.62 2118 |   +0.31 1274 |   -2.77 1689 |  Nicholls
1749  Emma Najjuma              =  -0.31      159  |   -0.05 1599 |   -0.26 1860 |   -1.54 1595 |  Santa Clara
1750  Rita Nazario              =  -0.31      197  |   -0.04 1588 |   -0.27 1873 |   -5.07 1880 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Chanel Ndi                =  -0.31      120  |   +0.15 1425 |   -0.46 2067 |   -6.86 2031 |  Col. of Charleston
1752  Malia Tharpe              =  -0.31      158  |   +0.80  909 |   -1.11 2629 |   -0.43 1501 |  FIU
1753  Emilia Coleman            =  -0.31      232  |   -0.66 2177 |   +0.35 1230 |   -7.82 2104 |  La Salle
1754  Jestiny Dixon             =  -0.31      229  |   -1.99 2980 |   +1.68  325 |  -29.32 3052 |  Southern U.
1755  Sophie Nascimento         =  -0.31      272  |   -0.30 1826 |   -0.02 1603 |   -8.45 2163 |  Sacred Heart
1756  Rita Gomes                =  -0.32      116  |   +0.66 1009 |   -0.98 2532 |   -7.56 2077 |  Milwaukee
1757  Maya Woodson              =  -0.32      159  |   -0.83 2315 |   +0.51 1071 |   -7.59 2079 |  Hampton
1758  Amani Williams            =  -0.32       99  |   -0.53 2044 |   +0.22 1374 |   -7.98 2118 |  ULM
1759  Ava Locklear              =  -0.32      328  |   -1.15 2547 |   +0.83  795 |   +3.78 1182 |  NJIT
1760  Neso Anisiobi             =  -0.32      227  |   -0.06 1610 |   -0.26 1859 |  -13.63 2487 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Kiaya Davis               =  -0.32      167  |   +0.41 1193 |   -0.73 2318 |  -11.91 2394 |  Campbell
1762  Mia Bergstrom             =  -0.32      354  |   +0.17 1406 |   -0.49 2101 |   +1.81 1322 |  Saint Louis
1763  Fatima Ibrahim            =  -0.33      137  |   +0.12 1444 |   -0.45 2056 |   +4.79 1089 |  Dayton
1764  Tatum Boettjer            =  -0.33      105  |   +0.02 1536 |   -0.35 1952 |   -3.09 1719 |  Western Ky.
1765  Alaina Dadzie             =  -0.33      106  |   +0.93  824 |   -1.25 2717 |   -0.36 1493 |  Bucknell
1766  Ariana Williams           =  -0.33       95  |   -0.07 1612 |   -0.26 1864 |   -7.96 2114 |  IU Indy
1767  Daria Shishkina           =  -0.33      319  |   -0.28 1809 |   -0.05 1642 |   -3.51 1753 |  UAlbany
1768  Zuri Ransom               =  -0.34      205  |   -0.96 2412 |   +0.62  967 |   -4.73 1853 |  Western Mich.
1769  Charlotte Tuhy            =  -0.34      118  |   +0.02 1534 |   -0.36 1962 |   -5.57 1921 |  Stanford
1770  Anja Ekstrom              =  -0.34      164  |   +1.01  766 |   -1.34 2763 |   -9.02 2197 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Jorynn Ross               =  -0.34      137  |   +0.02 1539 |   -0.36 1957 |   +5.06 1067 |  Houston
1772  Antil Snoddy              =  -0.34      152  |   -0.50 2022 |   +0.17 1425 |   +3.93 1172 |  Missouri St.
1773  Ny'Keria Flowers          =  -0.34      170  |   +0.08 1482 |   -0.41 2019 |   -7.06 2041 |  Alabama St.
1774  Cristina Osazuwa          =  -0.34      168  |   -0.29 1820 |   -0.05 1643 |   +6.99  929 |  Kansas St.
1775  Paige Engels              =  -0.34      156  |   -0.19 1721 |   -0.15 1734 |   -6.22 1970 |  Cornell
1776  Mylea Monahan             =  -0.35      336  |   -0.83 2312 |   +0.48 1094 |   -4.27 1817 |  Drake
1777  Naia Tanuvasa             =  -0.35      229  |   -0.61 2117 |   +0.27 1322 |   -0.38 1497 |  Utah Valley
1778  Sophie Sene               =  -0.35      165  |   -0.78 2268 |   +0.43 1158 |   +7.20  908 |  Colorado St.
1779  Alyvia McCorkle           =  -0.35      275  |   +0.42 1182 |   -0.78 2360 |   +4.09 1156 |  Houston
1780  Kaleigh Thompson          =  -0.36      184  |   +0.35 1243 |   -0.71 2303 |   +9.21  778 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Zaniah Zellous            =  -0.36      137  |   -0.69 2202 |   +0.33 1250 |   -0.84 1535 |  East Carolina
1782  Gianna Angiolet           =  -0.36      247  |   -0.24 1762 |   -0.12 1706 |  -13.19 2468 |  UTRGV
1783  Kiarra McElrath           =  -0.36      243  |   -1.68 2859 |   +1.32  486 |   -6.66 2016 |  Hampton
1784  Katarina Knezevic         =  -0.36      113  |   -0.17 1697 |   -0.20 1779 |   +6.56  964 |  VCU
1785  Janie Bachmann            =  -0.36      274  |   -0.40 1938 |   +0.03 1563 |   -5.30 1903 |  Holy Cross
1786  Maia Rhay                 =  -0.37      122  |   -0.34 1868 |   -0.03 1621 |   -8.17 2134 |  Utah Tech
1787  Madison Austin            =  -0.38      134  |   +0.43 1176 |   -0.80 2382 |   +3.88 1176 |  Illinois St.
1788  Indya Davis               =  -0.38      247  |   -0.98 2430 |   +0.60  980 |  -19.32 2757 |  Central Mich.
1789  Sa'Mahn Johnson           =  -0.38      256  |   +0.68  995 |   -1.06 2599 |   -5.68 1930 |  NIU
1790  Lorena Awou               =  -0.38      116  |   +0.05 1504 |   -0.43 2033 |  +21.73  307 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Sydney White              =  -0.38      261  |   -0.25 1779 |   -0.12 1711 |   -1.39 1576 |  Weber St.
1792  LaReesha Cawthorn         =  -0.38      242  |   +0.19 1389 |   -0.57 2166 |   -4.44 1825 |  Tennessee Tech
1793  Elizabeth Abiara          =  -0.38      172  |   +0.45 1163 |   -0.83 2409 |   +3.35 1215 |  Sacramento St.
1794  Morgan Matthews           =  -0.38      243  |   -0.62 2125 |   +0.24 1351 |   -1.48 1584 |  Northeastern
1795  Brianna Hill              =  -0.38      153  |   -0.92 2380 |   +0.53 1052 |  -22.25 2881 |  Chicago St.
1796  Jaida Mcdonald            =  -0.39      137  |   -1.06 2490 |   +0.68  923 |   -8.27 2146 |  Old Dominion
1797  Brianna Byars             =  -0.39      462  |   +0.51 1121 |   -0.90 2464 |   +1.88 1314 |  Georgetown
1798  Casey Vyverman            =  -0.39      172  |   -0.90 2366 |   +0.51 1075 |   -3.10 1720 |  Western Mich.
1799  Colleena Bryant           =  -0.40      166  |   +1.43  541 |   -1.82 2977 |   -3.61 1762 |  Detroit Mercy
1800  Grace Carstensen          =  -0.40      122  |   -1.34 2672 |   +0.95  723 |   -8.03 2120 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Olivia Medford            =  -0.40      229  |   -0.53 2039 |   +0.13 1456 |   -6.05 1960 |  Tarleton St.
1802  Tianna Knighton           =  -0.40      108  |   +0.40 1197 |   -0.80 2380 |  -24.12 2932 |  Northern Ariz.
1803  Bailey Barnhard           =  -0.40      309  |   -0.17 1704 |   -0.23 1822 |   +0.58 1422 |  San Diego St.
1804  Olivia Vick               =  -0.41      106  |   +1.17  667 |   -1.58 2883 |  -12.05 2399 |  Merrimack
1805  Vanessa Sepulveda         =  -0.41      149  |   -0.63 2133 |   +0.22 1369 |   -6.97 2037 |  Old Dominion
1806  Denver Carlton            =  -0.41      174  |   -0.22 1743 |   -0.20 1777 |   +1.25 1365 |  William & Mary
1807  Maya Chocano              =  -0.41      162  |   -0.62 2124 |   +0.21 1381 |   -2.25 1649 |  Arkansas St.
1808  Alexandra Eldredge        =  -0.41      148  |   -1.71 2874 |   +1.30  500 |   +0.37 1443 |  Dartmouth
1809  Shakirah Edwards          =  -0.41      284  |   -0.78 2267 |   +0.36 1222 |   -7.85 2107 |  Troy
1810  Trinity Massenberg        =  -0.41      202  |   +0.24 1340 |   -0.65 2252 |   +0.68 1417 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Emma Hart                 =  -0.42      199  |   -0.82 2308 |   +0.40 1181 |  -14.67 2538 |  Denver
1812  Sienna Papanastasiou-Thom =  -0.42      258  |   +0.93  819 |   -1.35 2766 |   -0.47 1504 |  Vermont
1813  Lamiracle Lebon           =  -0.42      169  |   -0.38 1919 |   -0.04 1628 |   -8.79 2183 |  Pacific
1814  Ongolea Afu               =  -0.42      175  |   +0.61 1033 |   -1.03 2586 |   +0.49 1433 |  West Ga.
1815  Emory Klatt               =  -0.42      218  |   +0.73  959 |   -1.15 2650 |  -11.49 2371 |  Kent St.
1816  Ericka Huggins            =  -0.42      133  |   +0.66 1015 |   -1.08 2615 |   -2.11 1638 |  Northern Colo.
1817  Karsyn Norman             =  -0.42      334  |   +0.67 1003 |   -1.10 2623 |   -8.77 2181 |  Ball St.
1818  Sanai Tyler               =  -0.43      115  |   -0.68 2191 |   +0.25 1340 |   +0.70 1413 |  Monmouth
1819  Fernanda Ovalle           =  -0.43      309  |   -0.19 1720 |   -0.24 1830 |  -10.61 2304 |  Eastern Mich.
1820  Denver Anderson           =  -0.43      223  |   -1.21 2603 |   +0.79  836 |   -3.58 1758 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Paris Lauro               =  -0.43      148  |   +0.75  944 |   -1.18 2670 |   -2.44 1666 |  Weber St.
1822  Carla Ramirez             =  -0.43      339  |   -1.07 2495 |   +0.64  955 |   -6.83 2030 |  New Haven
1823  Kenleigh Woods            =  -0.43      310  |   -0.51 2026 |   +0.08 1517 |   -0.65 1519 |  Eastern Ky.
1824  Cha Gardner               =  -0.44      174  |   -0.87 2346 |   +0.43 1151 |   -6.72 2022 |  SFA
1825  Caitlyn Jones             =  -0.44      473  |   +0.84  882 |   -1.28 2730 |   +7.25  905 |  UCF
1826  Madison Fitzgibbon        =  -0.44      292  |   +0.36 1237 |   -0.80 2378 |   -5.76 1937 |  Milwaukee
1827  Laila Abdurraqib          =  -0.44      190  |   +0.52 1116 |   -0.96 2514 |   -7.66 2085 |  New Mexico
1828  Makayla Johnson           =  -0.44      249  |   -1.49 2759 |   +1.05  640 |   +1.29 1364 |  George Mason
1829  ReRe Jennings             =  -0.44       94  |   -0.02 1577 |   -0.42 2030 |   -4.82 1859 |  Ohio
1830  Ofek Talker               =  -0.44      129  |   +0.31 1273 |   -0.76 2350 |   +5.64 1028 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Mia Moore                 =  -0.45      192  |   -1.69 2862 |   +1.24  522 |   -8.17 2133 |  Queens (NC)
1832  Maria Serrano             =  -0.45      185  |   -1.18 2571 |   +0.73  879 |  -19.61 2769 |  Evansville
1833  Jade Crook                =  -0.45      216  |   -0.24 1768 |   -0.21 1792 |  +10.18  721 |  Colorado
1834  Kiyoko Proctor            =  -0.45      311  |   -0.80 2290 |   +0.35 1236 |   -7.10 2042 |  SIUE
1835  Maxine Sutisna            =  -0.45      107  |   +0.17 1407 |   -0.63 2229 |   -3.73 1768 |  Cal St. Fullerton
1836  Aoibhe Gormley            =  -0.46      146  |   +0.06 1496 |   -0.52 2130 |   -4.20 1812 |  Boston U.
1837  Emily Bratton             =  -0.46      228  |   +0.16 1416 |   -0.61 2215 |   -0.46 1503 |  Marshall
1838  Doyinsola Modesayor Lijir =  -0.46      253  |   +1.66  445 |   -2.12 3047 |   +1.77 1329 |  DePaul
1839  Ema Rychtecka             =  -0.46      183  |   +0.76  935 |   -1.22 2698 |   -4.61 1842 |  Delaware
1840  Janyah Bohanon            =  -0.46      359  |   +0.41 1195 |   -0.87 2433 |  -14.88 2548 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kamryn Corporan           =  -0.46      276  |   +0.46 1154 |   -0.92 2482 |   -8.11 2130 |  Jacksonville St.
1842  Kirsten Lewis-Williams    =  -0.46      310  |   -0.19 1718 |   -0.27 1871 |   -0.40 1500 |  Eastern Ky.
1843  Chloe Escanillas          =  -0.46      189  |   +0.21 1373 |   -0.68 2273 |   -4.68 1849 |  Marist
1844  Gwendlyn McGrew           =  -0.47      254  |   +0.27 1303 |   -0.74 2327 |   -3.90 1782 |  UIW
1845  Zeynep Ozel               =  -0.47      321  |   -0.32 1844 |   -0.15 1732 |   -0.82 1531 |  Dartmouth
1846  Nora Arozena              =  -0.47      118  |   -0.96 2415 |   +0.50 1086 |   +1.84 1319 |  Boston College
1847  Taylor Rietveld           =  -0.47       99  |   -0.11 1641 |   -0.37 1966 |   -9.94 2263 |  North Texas
1848  Mya Moore                 =  -0.47      141  |   -0.76 2255 |   +0.29 1301 |   -1.38 1575 |  Xavier
1849  Destinee Salgado          =  -0.47      134  |   -0.00 1556 |   -0.47 2078 |   -0.67 1522 |  Charlotte
1850  Emilie Brzoňová           =  -0.47      126  |   -0.36 1892 |   -0.12 1696 |   -1.53 1591 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Maya Layton               =  -0.48      219  |   -1.50 2769 |   +1.02  655 |  -21.35 2836 |  Northern Ky.
1852  Hildur Gunnsteinsdóttir   =  -0.48      230  |   -0.31 1842 |   -0.17 1743 |   -5.32 1905 |  Boston U.
1853  Mya Nicholson             =  -0.48      198  |   -1.00 2449 |   +0.52 1063 |  -15.56 2589 |  UNI
1854  Claudia Fiel              =  -0.48      252  |   -0.83 2322 |   +0.36 1228 |   +1.39 1355 |  Iona
1855  Camri Hobbs               =  -0.48      181  |   +0.12 1449 |   -0.60 2191 |   +2.11 1298 |  Western Caro.
1856  Natalia Hall-Rosa         =  -0.48      100  |   +0.37 1224 |   -0.85 2424 |   +3.23 1228 |  Boston College
1857  Tessa Towers              =  -0.48      251  |   +0.55 1089 |   -1.03 2585 |   -7.12 2043 |  Ball St.
1858  Jordyn Dyer               =  -0.48      247  |   -0.50 2021 |   +0.02 1574 |   -8.60 2171 |  Pacific
1859  Kendall Eddy              =  -0.49      309  |   -0.14 1670 |   -0.35 1951 |   -4.91 1867 |  Holy Cross
1860  Kate Schat                =  -0.49      200  |   +0.40 1198 |   -0.89 2461 |   -1.59 1603 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Deborah Ogayemi           =  -0.49      237  |   -1.16 2558 |   +0.67  932 |   -4.96 1872 |  Sam Houston
1862  Na'Kayjah Holman          =  -0.50      101  |   -0.14 1669 |   -0.36 1959 |  -10.27 2285 |  UT Martin
1863  Elyse MacDonough          =  -0.50      268  |   -0.83 2320 |   +0.34 1244 |   +1.12 1378 |  St. Bonaventure
1864  Julia Karpell             =  -0.50      147  |   +0.05 1506 |   -0.55 2153 |   -4.86 1862 |  Rider
1865  Kennedy Younkin           =  -0.50      201  |   -1.71 2871 |   +1.21  545 |  -20.43 2799 |  Northern Ky.
1866  Talasia Thomas            =  -0.50      178  |   -0.72 2228 |   +0.22 1372 |   -8.87 2187 |  Kansas City
1867  Karsen Marshall           =  -0.50      205  |   -0.93 2391 |   +0.43 1148 |   -0.02 1472 |  Indiana St.
1868  Khloe Lemon               =  -0.50      245  |   -0.12 1651 |   -0.38 1983 |   +2.93 1248 |  High Point
1869  Bolanle Yussuf            =  -0.51      108  |   -0.86 2342 |   +0.35 1232 |  +11.15  668 |  BYU
1870  My'Asia Young             =  -0.51      204  |   -0.39 1920 |   -0.12 1709 |   +3.30 1217 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Karis Finley              =  -0.51      190  |   -0.91 2372 |   +0.40 1183 |   -3.74 1770 |  Drake
1872  Kayden Clark              =  -0.51      221  |   +0.39 1209 |   -0.90 2468 |  -15.26 2573 |  Le Moyne
1873  Carolina Williams         =  -0.51      248  |   -0.60 2102 |   +0.09 1503 |   +4.03 1163 |  New Hampshire
1874  Joi Williams              =  -0.51      351  |   +0.20 1383 |   -0.71 2301 |   -4.07 1797 |  App State
1875  Asa Wolfram               =  -0.51      147  |   -0.37 1902 |   -0.14 1727 |   +1.48 1350 |  Idaho St.
1876  Jada Leonard              =  -0.51      165  |   -0.53 2041 |   +0.02 1580 |   -5.81 1940 |  Youngstown St.
1877  Nalyce Dudley             =  -0.51      269  |   -1.33 2670 |   +0.82  804 |   -9.13 2206 |  Sacred Heart
1878  Yaiza Paredes Diaz        =  -0.51      146  |   -0.76 2253 |   +0.24 1348 |   +4.50 1115 |  Southern Ill.
1879  Peyton Jones              =  -0.52      246  |   -0.16 1689 |   -0.36 1961 |   +8.50  817 |  Utah
1880  Amy Kurkowski             =  -0.52      235  |   -0.78 2274 |   +0.26 1329 |   -6.95 2036 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Erin Sellers              =  -0.53      145  |   -0.13 1662 |   -0.39 1996 |   -4.81 1858 |  Seattle U
1882  Nora Ezike                =  -0.53      324  |   +0.01 1547 |   -0.54 2140 |   -7.33 2059 |  Stanford
1883  Aina Grane Torres         =  -0.53      195  |   -1.10 2521 |   +0.57 1002 |   -6.59 2006 |  Boston U.
1884  SAMIAH.PUCKETT            =  -0.53      100  |   -0.37 1905 |   -0.16 1739 |  -10.68 2311 |  South Carolina St.
1885  Maiesha Washington        =  -0.53      216  |   -1.56 2797 |   +1.02  659 |   +0.19 1456 |  Missouri St.
1886  Elle Blatchford           =  -0.54      210  |   +0.41 1190 |   -0.95 2506 |   -5.45 1912 |  North Florida
1887  Roge'Ne' Hillard          =  -0.54      102  |   -0.93 2394 |   +0.40 1186 |  -10.25 2283 |  ULM
1888  Haley Walker              =  -0.54       91  |   -0.42 1961 |   -0.12 1700 |   -6.40 1993 |  Fla. Atlantic
1889  Amaya Williams            =  -0.54      157  |   +0.05 1503 |   -0.59 2189 |   -2.28 1653 |  UT Arlington
1890  Sarah Deng                =  -0.54      224  |   -1.02 2463 |   +0.47 1100 |   +1.01 1386 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Rosalie Esser             =  -0.54      115  |   -0.56 2074 |   +0.02 1577 |   +0.50 1431 |  San Diego
1892  Valencia Fontenelle-Posso =  -0.55      251  |   -0.34 1867 |   -0.21 1793 |  -13.57 2485 |  McNeese
1893  Mia Gaines                =  -0.55      121  |   -0.74 2237 |   +0.19 1400 |   +0.53 1428 |  Southern Ill.
1894  Katie Fox                 =  -0.55      153  |   -0.96 2417 |   +0.41 1176 |   -6.71 2020 |  SFA
1895  Faith McCallop            =  -0.55      161  |   -0.35 1889 |   -0.20 1782 |   -7.71 2091 |  Central Ark.
1896  Jadeah Marshall           =  -0.56      115  |   -0.37 1900 |   -0.19 1770 |   -7.52 2074 |  Buffalo
1897  Elizabeth Archer          =  -0.56      163  |   +0.53 1103 |   -1.09 2620 |   -9.87 2257 |  American
1898  Kaylee Yarbrough          =  -0.56      270  |   -0.49 2016 |   -0.06 1650 |  -12.02 2397 |  Samford
1899  Mirembe Twehamye Montanan =  -0.56      286  |   +0.91  834 |   -1.47 2824 |  -14.53 2532 |  Utah St.
1900  Inés Sotelo Míguez        =  -0.56      411  |   -0.56 2072 |   +0.00 1590 |   -7.19 2049 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Ava Markowski             =  -0.56      249  |   -0.12 1648 |   -0.44 2046 |   -9.19 2214 |  Omaha
1902  Anaya Harris              =  -0.56      162  |   -0.11 1644 |   -0.45 2062 |   -3.77 1772 |  Marshall
1903  Angeliki Ziaka            =  -0.56      321  |   -1.11 2528 |   +0.55 1034 |   -2.36 1660 |  UC Davis
1904  Milagros Morell           =  -0.57      195  |   +0.22 1368 |   -0.78 2363 |   -8.91 2190 |  Oakland
1905  Isabella Miljkovic        =  -0.57       94  |   -0.47 2002 |   -0.09 1673 |   -6.23 1974 |  Western Mich.
1906  Kendall Barnes            =  -0.57      129  |   -0.37 1910 |   -0.19 1775 |   -6.51 2004 |  Milwaukee
1907  Preslee Hartsock          =  -0.57      273  |   +0.26 1320 |   -0.83 2412 |  -13.30 2475 |  Oral Roberts
1908  Liv Yergensen             =  -0.57      182  |   -1.18 2576 |   +0.61  977 |   -7.96 2115 |  Pacific
1909  Crystal Hardy             =  -0.58      121  |   -1.33 2668 |   +0.75  864 |   -8.97 2195 |  N.C. A&T
1910  MADDIE.LEACH              =  -0.58      171  |   -0.01 1559 |   -0.58 2174 |   +6.18  992 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kaiya Rain Tucker         =  -0.58      325  |   -0.70 2210 |   +0.12 1472 |   +1.31 1362 |  Siena
1912  Evelyn Martyn             =  -0.59      106  |   +0.35 1238 |   -0.94 2500 |   -4.09 1803 |  Pepperdine
1913  Mya Jones                 =  -0.59      187  |   +0.82  895 |   -1.41 2791 |   -0.01 1470 |  West Ga.
1914  Tkiyah Nelson             =  -0.59      340  |   +0.27 1307 |   -0.86 2428 |   +4.65 1102 |  Southern Ill.
1915  Lianna Baxter             =  -0.59      164  |   -0.89 2362 |   +0.30 1284 |   -4.02 1793 |  Oakland
1916  Mya Wardle                =  -0.59      420  |   -1.19 2589 |   +0.60  979 |   -2.29 1654 |  Bradley
1917  Dagny Slomack             =  -0.59      167  |   -0.03 1583 |   -0.56 2160 |   +6.81  950 |  UMBC
1918  Gabby Scott               =  -0.59      101  |   +0.78  930 |   -1.37 2771 |   +1.10 1380 |  UMBC
1919  Lucia Moreno              =  -0.60       96  |   -0.75 2246 |   +0.15 1437 |  -15.89 2606 |  UC Riverside
1920  Johlana Tatum             =  -0.60      153  |   -1.24 2619 |   +0.64  956 |  -16.08 2617 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Anna Stromberg            =  -0.60      149  |   -0.15 1681 |   -0.45 2063 |   -9.04 2199 |  NIU
1922  Avery Gordon              =  -0.60      179  |   -0.26 1791 |   -0.34 1945 |   +5.16 1057 |  Purdue
1923  N'Kiyah Burge             =  -0.61      132  |   -0.28 1810 |   -0.32 1930 |   -5.01 1873 |  UIW
1924  Kayanna Cox               =  -0.61      219  |   +0.08 1477 |   -0.69 2285 |   -3.92 1785 |  UIW
1925  Amy Jakpa                 =  -0.61      140  |   -1.06 2486 |   +0.45 1133 |   -8.27 2144 |  UNC Greensboro
1926  Keke Butler               =  -0.62      209  |   -0.84 2332 |   +0.23 1359 |   -7.44 2068 |  Fla. Atlantic
1927  Paris Santacaterina       =  -0.62      162  |   -1.43 2722 |   +0.81  807 |   -8.38 2160 |  Central Ark.
1928  Sofia Vitucci             =  -0.62      307  |   +1.38  566 |   -2.00 3019 |   -6.86 2032 |  Canisius
1929  Alex Pirog                =  -0.62      178  |   -0.99 2443 |   +0.37 1212 |   -7.57 2078 |  Northern Colo.
1930  Nevaeh Wingate            =  -0.62      171  |   -2.03 2991 |   +1.40  448 |   -8.14 2131 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Alex Newson               =  -0.62      249  |   -0.08 1619 |   -0.55 2149 |   +4.38 1131 |  Rhode Island
1932  Monajah Ford              =  -0.62      408  |   -1.59 2813 |   +0.97  702 |   -7.84 2106 |  South Carolina St.
1933  Josie Agnew               =  -0.63      294  |   -1.16 2556 |   +0.53 1051 |   +0.88 1399 |  California Baptist
1934  Taliah Lee                =  -0.63      212  |   +0.14 1431 |   -0.77 2357 |  -10.95 2323 |  Lipscomb
1935  Alex Covill               =  -0.63      229  |   -0.16 1692 |   -0.47 2076 |   -6.32 1982 |  Washington St.
1936  Grace Nelson              =  -0.63      193  |   -0.90 2368 |   +0.27 1320 |   +4.28 1138 |  Illinois St.
1937  Terryauna Griffin         =  -0.63       92  |   -0.76 2250 |   +0.12 1460 |   -4.80 1856 |  UAB
1938  Pahlyss Hokianga          =  -0.63      171  |   -0.13 1660 |   -0.50 2111 |   +0.47 1436 |  Portland
1939  Aniya Palmer              =  -0.63      151  |   -1.68 2857 |   +1.04  643 |  -14.13 2513 |  Alabama A&M
1940  Morgan Borgstadt          =  -0.64      236  |   -2.12 3020 |   +1.49  404 |   -5.85 1943 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Nya Burns                 =  -0.64      255  |   -0.71 2224 |   +0.07 1523 |   -3.47 1750 |  UAB
1942  Gracie Gallegos           =  -0.64      281  |   -0.64 2146 |   +0.00 1589 |   +1.69 1335 |  UC Irvine
1943  Payton Montgomery         =  -0.64      100  |   -0.34 1871 |   -0.30 1905 |   -7.68 2088 |  Pacific
1944  Lea Vukic                 =  -0.64      232  |   -1.40 2708 |   +0.76  859 |   +2.81 1258 |  Yale
1945  T'yana Todd               =  -0.64      278  |   +0.27 1305 |   -0.92 2479 |   +1.62 1343 |  Grand Canyon
1946  Arly Zapata               =  -0.65      141  |   -0.38 1912 |   -0.27 1870 |  -18.11 2703 |  Coppin St.
1947  Yves Cox                  =  -0.65      152  |   -0.27 1797 |   -0.38 1980 |   -9.07 2202 |  N.C. A&T
1948  Jelena Savic              =  -0.65      213  |   -0.91 2373 |   +0.26 1335 |   +3.08 1236 |  Sacramento St.
1949  Shaena Brew               =  -0.66      323  |   +0.52 1112 |   -1.18 2667 |   -9.88 2258 |  Akron
1950  Da’Nae Jefferson          =  -0.66       93  |   -0.46 1993 |   -0.20 1783 |   -9.07 2201 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kodee Williams-Sefo       =  -0.66      157  |   -1.00 2448 |   +0.34 1237 |   -0.30 1487 |  Xavier
1952  Christina Liggio          =  -0.66      159  |   -0.94 2396 |   +0.28 1306 |   -5.64 1928 |  Navy
1953  Alexica Murphy            =  -0.66      231  |   +0.51 1118 |   -1.17 2665 |   -8.21 2141 |  South Carolina St.
1954  Stephany Goncalves        =  -0.66      221  |   -0.70 2217 |   +0.04 1549 |   -6.50 2000 |  Tarleton St.
1955  Mia Gestosani             =  -0.66      337  |   -1.39 2700 |   +0.73  878 |   +3.60 1198 |  NJIT
1956  Madison Ohm               =  -0.66      310  |   +0.04 1519 |   -0.70 2292 |   -5.37 1909 |  Marist
1957  Carla Viegas              =  -0.66      374  |   +0.26 1319 |   -0.93 2486 |   +3.96 1168 |  Duquesne
1958  Leyocha Marigney          =  -0.66      147  |   -1.09 2512 |   +0.43 1155 |   -4.95 1871 |  Marshall
1959  Kennedy Herrig            =  -0.67      117  |   +0.03 1521 |   -0.70 2291 |   -7.54 2076 |  Western Ill.
1960  Eunicia Salgado           =  -0.67      344  |   +0.14 1428 |   -0.81 2391 |   +3.29 1220 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  McKenna Johnson           =  -0.67      102  |   -1.04 2477 |   +0.37 1214 |   -6.61 2011 |  North Dakota St.
1962  Grace Koepke              =  -0.67      149  |   -0.98 2436 |   +0.31 1269 |  -11.57 2377 |  American
1963  Peyton Hoblock            =  -0.67      172  |   -0.85 2336 |   +0.18 1406 |   -2.04 1635 |  Dartmouth
1964  Enjulina Gonzalez         =  -0.67      322  |   +0.56 1077 |   -1.23 2700 |  -15.88 2605 |  Penn St.
1965  Diamond Hunter            =  -0.67      114  |   -1.26 2630 |   +0.59  990 |  -31.58 3083 |  Southern U.
1966  Olivia Moore              =  -0.67      194  |   +0.27 1309 |   -0.94 2499 |  -18.98 2737 |  Northern Ariz.
1967  Sophie Lentfer            =  -0.67      231  |   -0.98 2437 |   +0.31 1278 |   -3.40 1741 |  UC Davis
1968  Kam'Ren Rhodes            =  -0.68      144  |   +0.22 1363 |   -0.90 2462 |  -11.01 2331 |  Akron
1969  Tannika Leger-Walker      =  -0.68       91  |   -0.69 2197 |   +0.01 1584 |  -15.92 2607 |  Omaha
1970  NiYonna Asbelle           =  -0.68      351  |   -0.51 2024 |   -0.17 1751 |  -13.63 2488 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Mearah Whitehead          =  -0.68      311  |   +0.39 1213 |   -1.07 2606 |  -11.32 2361 |  Wofford
1972  Alexis Riggs              =  -0.68      138  |   -0.64 2141 |   -0.04 1634 |   -3.11 1721 |  VCU
1973  Chloe Parker              =  -0.68      127  |   -0.29 1819 |   -0.40 1997 |   -1.03 1550 |  Air Force
1974  Unique Horton             =  -0.68      242  |   -0.80 2293 |   +0.12 1471 |   -0.76 1526 |  Ga. Southern
1975  Faith Carson              =  -0.69       92  |   -0.46 1991 |   -0.23 1825 |   -5.36 1908 |  UT Arlington
1976  Rachel Kaus               =  -0.69      264  |   -0.21 1740 |   -0.48 2086 |   -5.56 1920 |  Cornell
1977  Genevive Wedemeyer        =  -0.69      235  |   -0.39 1927 |   -0.30 1907 |   +4.06 1158 |  Bryant
1978  Danielle Bennett          =  -0.70      148  |   -0.71 2226 |   +0.02 1578 |   -2.79 1692 |  Nicholls
1979  Ineivi Plata              =  -0.70      209  |   -0.45 1982 |   -0.25 1847 |  -17.71 2683 |  Saint Peter's
1980  Grace Foster              =  -0.70      232  |   -0.26 1785 |   -0.44 2051 |   -0.34 1490 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Kayla Washington          =  -0.70      129  |   +0.59 1049 |   -1.30 2738 |  -12.32 2413 |  Longwood
1982  Shelcie LeBlanc           =  -0.70      170  |   -0.37 1908 |   -0.33 1936 |   -1.46 1580 |  Nicholls
1983  Hannah Griffin            =  -0.70      313  |   +0.29 1283 |   -1.00 2556 |   -5.51 1919 |  Holy Cross
1984  Malaya Jones              =  -0.70      352  |   -1.15 2551 |   +0.45 1129 |   -3.46 1748 |  Louisiana
1985  Aisha Dabo                =  -0.71      144  |   -0.53 2042 |   -0.18 1753 |   -3.34 1737 |  Drexel
1986  Erica Finney              =  -0.71      188  |   +0.93  821 |   -1.64 2906 |   +0.03 1468 |  LMU (CA)
1987  Sophi Hutchison           =  -0.71      115  |   -1.08 2506 |   +0.37 1211 |   -8.59 2170 |  La Salle
1988  Channing Williams         =  -0.71      210  |   -1.00 2450 |   +0.29 1295 |  -20.96 2821 |  Delaware St.
1989  Carol Silva               =  -0.71      273  |   -0.23 1756 |   -0.48 2085 |   -2.55 1672 |  Bowling Green
1990  Jermesha Frierson         =  -0.71      313  |   -0.79 2279 |   +0.08 1521 |   -2.22 1645 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Aniya Hubbard             =  -0.72      332  |   -0.29 1816 |   -0.43 2041 |   -8.18 2135 |  Troy
1992  Victoria Rivera           =  -0.72      212  |   -1.25 2623 |   +0.53 1060 |  -10.96 2324 |  Pacific
1993  Justus Fitzgerald         =  -0.72      111  |   -0.81 2297 |   +0.09 1506 |   -7.81 2103 |  Hampton
1994  Finley van Bree           =  -0.72      150  |   -0.39 1935 |   -0.33 1935 |   -0.58 1516 |  Western Caro.
1995  Jaidyn Elam               =  -0.72      107  |   -0.67 2184 |   -0.05 1637 |   -3.83 1776 |  Arkansas St.
1996  Trinity Jones             =  -0.72      125  |   +0.35 1245 |   -1.07 2611 |   +0.13 1463 |  Cornell
1997  Kenaya Klintman           =  -0.73      329  |   -0.69 2203 |   -0.04 1630 |  -13.24 2471 |  Georgia St.
1998  Ella Kreuzer              =  -0.73      210  |   +0.03 1530 |   -0.76 2353 |   -3.78 1774 |  Bucknell
1999  Gabriella Morales         =  -0.74      120  |   -0.25 1778 |   -0.48 2088 |  -10.36 2290 |  Jacksonville St.
2000  Sydney-James Desroches    =  -0.74      262  |   -1.12 2532 |   +0.38 1202 |   -0.14 1479 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Aaryn Battle              =  -0.74      214  |   -1.52 2778 |   +0.79  838 |   -9.07 2200 |  Hampton
2002  Joya Crawford             =  -0.74      253  |   +0.23 1357 |   -0.97 2520 |   +2.99 1245 |  Cincinnati
2003  Cristina Sánchez Cerqueir =  -0.74      224  |   -1.52 2777 |   +0.78  846 |  -11.20 2351 |  San Jose St.
2004  Justine Henry             =  -0.74      343  |   +0.63 1023 |   -1.37 2775 |   -5.79 1939 |  Marist
2005  Cherish Haywood           =  -0.74      251  |   -1.13 2534 |   +0.38 1198 |   -5.78 1938 |  Radford
2006  Kinley Paterson           =  -0.75      170  |   +0.08 1483 |   -0.82 2401 |   -0.84 1533 |  USC Upstate
2007  Malvina Haziri            =  -0.75      191  |   -0.26 1786 |   -0.49 2097 |   -8.07 2124 |  Washington St.
2008  Catherine Gilwee          =  -0.75      315  |   +1.32  591 |   -2.07 3035 |   -1.02 1549 |  Vermont
2009  Leah Crosby               =  -0.75      326  |   -0.82 2310 |   +0.07 1525 |  -11.41 2365 |  FDU
2010  Skylar Durley             =  -0.75      219  |   -0.47 2003 |   -0.28 1885 |  -15.95 2610 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Anika Hyland              =  -0.76      148  |   -0.88 2355 |   +0.12 1462 |   -8.81 2185 |  SFA
2012  Michaela Hodge            =  -0.76       96  |   -0.29 1814 |   -0.47 2079 |   -6.27 1977 |  Hofstra
2013  Angel Wilkinson           =  -0.76      225  |   -1.78 2902 |   +1.02  661 |  -13.20 2469 |  Grambling
2014  Sophia Dignadice          =  -0.76       91  |   +0.40 1207 |   -1.16 2657 |  -12.28 2411 |  CSUN
2015  Laura Hauge               =  -0.76      211  |   -0.25 1776 |   -0.51 2119 |   -2.03 1634 |  St. Thomas (MN)
2016  Alanna Neale              =  -0.76      291  |   -0.01 1562 |   -0.75 2341 |   -2.38 1663 |  Seattle U
2017  Dylan Philip              =  -0.76      127  |   -0.65 2155 |   -0.11 1692 |   -8.27 2145 |  Montana St.
2018  Ava Marr                  =  -0.76      240  |   -0.15 1684 |   -0.61 2206 |   +8.26  831 |  Fresno St.
2019  Shanaii Gamble            =  -0.77      275  |   -0.75 2242 |   -0.02 1606 |  -18.50 2715 |  Coppin St.
2020  Jocelyn Tate              =  -0.77      222  |   -1.02 2468 |   +0.26 1334 |  -29.78 3058 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Promise Njoku             =  -0.78      139  |   -1.63 2832 |   +0.85  781 |   +3.05 1237 |  UNCW
2022  Jamiria Jones             =  -0.78      259  |   -0.95 2404 |   +0.17 1412 |   +0.33 1448 |  Ga. Southern
2023  Celaine Ricco             =  -0.78      126  |   -1.00 2447 |   +0.22 1367 |   +9.30  769 |  Syracuse
2024  Layla Gold                =  -0.78      215  |   -0.67 2183 |   -0.10 1685 |  -12.04 2398 |  Oakland
2025  Amelia Hobson             =  -0.78      263  |   +0.90  843 |   -1.68 2922 |   -6.07 1962 |  FGCU
2026  Brooklyn Fely             =  -0.78      270  |   -0.25 1774 |   -0.53 2136 |   -3.89 1780 |  Southern Utah
2027  Jada Cook                 =  -0.78      190  |   +0.02 1540 |   -0.80 2381 |   -1.17 1564 |  Stony Brook
2028  Nicole Melious            =  -0.79      382  |   +0.92  831 |   -1.70 2930 |   +2.02 1305 |  Siena
2029  Akilah Shelton            =  -0.79      219  |   -1.54 2788 |   +0.76  861 |   -3.16 1727 |  Bethune-Cookman
2030  Giselle Grant             =  -0.79      156  |   -1.61 2821 |   +0.82  803 |   -4.67 1846 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Grace O'Gara              =  -0.79      346  |   +0.46 1156 |   -1.25 2715 |   +0.43 1440 |  West Ga.
2032  Olivia Tredrea            =  -0.79      132  |   -0.30 1824 |   -0.49 2102 |   -6.81 2029 |  North Ala.
2033  Karris Allen              =  -0.79      318  |   +0.27 1311 |   -1.06 2601 |  -14.77 2544 |  Southeast Mo. St.
2034  Sophia Pearl              =  -0.79      329  |   +0.35 1240 |   -1.14 2649 |   +6.81  948 |  Furman
2035  Maeva Fotsa               =  -0.80      118  |   -0.30 1823 |   -0.50 2108 |   -9.49 2232 |  Robert Morris
2036  Camille Wiley             =  -0.80      118  |   -1.08 2503 |   +0.29 1302 |  -24.19 2933 |  LIU
2037  Angelina Pelayo           =  -0.80      148  |   -0.42 1959 |   -0.38 1978 |  -14.52 2531 |  Wofford
2038  Jade Clack                =  -0.80      248  |   -0.58 2087 |   -0.22 1811 |  +11.79  640 |  Tulsa
2039  Arynn Finley              =  -0.80      206  |   -2.14 3026 |   +1.34  477 |   -0.55 1513 |  Arizona
2040  Taylor Derkack            =  -0.80      144  |   +0.08 1476 |   -0.89 2457 |   -4.08 1802 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Maeve McErlane            =  -0.81      109  |   -0.89 2360 |   +0.08 1512 |   +5.94 1007 |  Colorado
2042  Katelyn Field             =  -0.81      103  |   -0.39 1928 |   -0.42 2023 |   -1.12 1560 |  Oregon St.
2043  Norah Gessert             =  -0.81      205  |   -0.40 1943 |   -0.40 2007 |   -4.54 1834 |  Creighton
2044  Millie Perry              =  -0.81      139  |   +0.01 1546 |   -0.82 2403 |   -6.41 1995 |  Rider
2045  Isabella Ragone           =  -0.81      106  |   -0.07 1614 |   -0.74 2330 |  +15.15  519 |  Notre Dame
2046  Zoey Rixter               =  -0.81      165  |   -1.30 2654 |   +0.49 1087 |  -10.31 2288 |  Hampton
2047  Tyja Beans                =  -0.82      139  |   +0.21 1371 |   -1.03 2583 |   -9.56 2237 |  Col. of Charleston
2048  Avery Cooper              =  -0.82      106  |   -0.11 1645 |   -0.71 2299 |   -8.01 2119 |  Creighton
2049  Marley Long               =  -0.82      134  |   -0.31 1837 |   -0.51 2121 |   -3.02 1711 |  William & Mary
2050  LAKIARA ALEXANDER         =  -0.82      280  |   -0.58 2093 |   -0.24 1837 |  -10.16 2278 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Madison Bob               =  -0.82      238  |   +0.24 1333 |   -1.07 2607 |   -0.45 1502 |  George Mason
2052  A'Maya Holton             =  -0.82      205  |   -0.42 1957 |   -0.41 2009 |   -8.46 2165 |  UIW
2053  Alena Fusetti             =  -0.83      231  |   -0.37 1904 |   -0.46 2070 |   -7.60 2080 |  Mercyhurst
2054  Dahni Suggs               =  -0.83      123  |   -0.80 2294 |   -0.03 1616 |  -16.44 2625 |  Norfolk St.
2055  Savannah McGowan          =  -0.84      133  |   -0.34 1870 |   -0.50 2107 |   -5.62 1925 |  St. Thomas (MN)
2056  Eva DeChent               =  -0.84      300  |   -0.48 2009 |   -0.36 1956 |   +0.11 1465 |  San Diego St.
2057  Idaysia Mercer            =  -0.84      165  |   -0.30 1830 |   -0.53 2138 |  -10.50 2298 |  Longwood
2058  Laila Tull                =  -0.84      177  |   -0.94 2399 |   +0.10 1490 |  -17.36 2668 |  Gardner-Webb
2059  Cam Ward                  =  -0.85      240  |   +0.52 1109 |   -1.37 2773 |  -10.68 2312 |  Jacksonville St.
2060  Taylor Smith              =  -0.85      303  |   -0.05 1609 |   -0.79 2370 |   -0.70 1523 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Anja Djukic               =  -0.85      220  |   -0.57 2082 |   -0.28 1879 |   -4.21 1813 |  Coastal Carolina
2062  Laura Molnárová           =  -0.85      119  |   +0.13 1436 |   -0.98 2543 |  -18.94 2735 |  LIU
2063  Nia Chima                 =  -0.85      259  |   -1.08 2501 |   +0.23 1360 |   -1.37 1573 |  UMass Lowell
2064  Reagan Sipla              =  -0.85      292  |   -0.45 1977 |   -0.41 2011 |   -6.18 1968 |  IU Indy
2065  Breah Franks              =  -0.85      116  |   -0.60 2105 |   -0.25 1848 |  -11.63 2380 |  Queens (NC)
2066  Clara Koulibaly           =  -0.86      139  |   -0.67 2180 |   -0.19 1769 |   -3.49 1751 |  Wichita St.
2067  Destiny Robinson          =  -0.86      158  |   -0.46 1997 |   -0.39 1992 |   -4.21 1814 |  Toledo
2068  Madyson Elliott           =  -0.86      165  |   -0.00 1554 |   -0.86 2426 |  -10.64 2305 |  Kennesaw St.
2069  Lanaijha Johnson          =  -0.86      180  |   -0.75 2247 |   -0.11 1689 |   -7.85 2108 |  Sam Houston
2070  Nuria Ausaverri           =  -0.86      112  |   -0.26 1789 |   -0.60 2196 |   +1.18 1374 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Camiah Muldrow            =  -0.87      115  |   +0.15 1424 |   -1.02 2570 |   -7.25 2052 |  App State
2072  Micaela Carter            =  -0.87      392  |   +0.32 1267 |   -1.19 2680 |   -9.57 2240 |  Kansas City
2073  Sa'lah Hemingway          =  -0.87      233  |   -0.15 1680 |   -0.72 2313 |   -4.48 1829 |  Howard
2074  Amiyah Donaldson          =  -0.87      114  |   -1.51 2771 |   +0.63  962 |   -8.88 2188 |  Hampton
2075  Dani Guedet               =  -0.88      259  |   -0.17 1701 |   -0.71 2302 |  -10.04 2272 |  Valparaiso
2076  Rania Curry               =  -0.88      160  |   -0.53 2043 |   -0.35 1950 |   -9.79 2255 |  N.C. A&T
2077  Kennedi Alexander         =  -0.88      264  |   -0.07 1615 |   -0.81 2385 |   -6.34 1988 |  Lamar University
2078  Zamyra Goode              =  -0.88       96  |   -0.31 1840 |   -0.57 2162 |   -8.08 2126 |  North Ala.
2079  Drew Alexander            =  -0.88      113  |   -0.20 1728 |   -0.68 2278 |  -12.76 2443 |  N.C. A&T
2080  Kennedy Moore             =  -0.88      131  |   -0.65 2157 |   -0.23 1824 |  -14.93 2551 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Hayden Hearst             =  -0.88      112  |   +0.24 1336 |   -1.12 2640 |  +10.29  714 |  Texas St.
2082  Madison Ayers             =  -0.88      266  |   -0.23 1751 |   -0.66 2255 |  -15.00 2557 |  Southeast Mo. St.
2083  Alanna Tatum              =  -0.89      138  |   -0.72 2230 |   -0.16 1742 |   -4.38 1821 |  ETSU
2084  Shaine Parker             =  -0.89      195  |   -1.77 2897 |   +0.88  768 |  -18.17 2705 |  Southeastern La.
2085  Inieye Oruh               =  -0.89      147  |   -1.20 2590 |   +0.31 1279 |   -6.63 2012 |  Seton Hall
2086  Jasmine Mckay             =  -0.89      248  |   -0.98 2432 |   +0.09 1502 |   -9.96 2265 |  New Haven
2087  Anna Bassett              =  -0.89      214  |   -1.09 2508 |   +0.20 1393 |   -3.99 1789 |  UC Davis
2088  Micah O'Dell              =  -0.89      338  |   -1.54 2785 |   +0.64  952 |   -0.88 1539 |  Mercer
2089  Mame Kane                 =  -0.89      141  |   -1.03 2470 |   +0.14 1450 |  -30.24 3068 |  Texas Southern
2090  Janna Vogelaar            =  -0.89      281  |   -0.41 1945 |   -0.49 2094 |   -6.04 1958 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Teyahna Bond              =  -0.90      155  |   +0.03 1528 |   -0.92 2483 |  -12.43 2419 |  Hawaii
2092  Kendal Brueggen           =  -0.90      196  |   -0.48 2011 |   -0.42 2026 |   +0.28 1449 |  Missouri St.
2093  Zyriah Price              =  -0.90      137  |   -0.44 1971 |   -0.47 2075 |   -8.81 2186 |  Hawaii
2094  Mia Davis                 =  -0.90      243  |   -0.16 1690 |   -0.74 2333 |   -6.73 2023 |  Old Dominion
2095  Maria Anais Rodriguez     =  -0.91      219  |   -0.70 2215 |   -0.20 1788 |   -2.68 1683 |  Xavier
2096  Mallory McQuietor         =  -0.91      268  |   -0.10 1640 |   -0.81 2387 |  -13.34 2477 |  Denver
2097  Otaifo Esenabhalu         =  -0.91      202  |   -1.04 2479 |   +0.12 1463 |   -1.47 1583 |  North Texas
2098  Sira Diarra               =  -0.92      103  |   -0.98 2433 |   +0.06 1535 |   -6.02 1955 |  Robert Morris
2099  Lucy Aherne               =  -0.92      133  |   -0.54 2051 |   -0.38 1977 |  -14.38 2523 |  Saint Mary's (CA)
2100  Anaya Karriem             =  -0.92      184  |   -0.80 2292 |   -0.12 1707 |   -9.56 2239 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Ari Turla                 =  -0.92      101  |   +0.04 1518 |   -0.96 2516 |  -11.10 2343 |  FGCU
2102  Hope Counts               =  -0.93      231  |   +0.05 1509 |   -0.97 2531 |  -12.12 2404 |  Lipscomb
2103  Nika Lokica               =  -0.93      331  |   +0.57 1070 |   -1.50 2836 |   -2.40 1664 |  Purdue Fort Wayne
2104  Evangelia Paulk           =  -0.93      122  |   +0.30 1281 |   -1.23 2702 |   +6.53  965 |  Iowa St.
2105  Aiyanna Culver            =  -0.93      114  |   -0.05 1596 |   -0.89 2454 |   -8.36 2158 |  ULM
2106  Audrey Shields            =  -0.93      146  |   -0.52 2034 |   -0.41 2014 |   -8.07 2123 |  Providence
2107  Brooke Murrell            =  -0.93      269  |   -0.93 2393 |   -0.00 1594 |  -14.35 2522 |  Denver
2108  Colleen Besachio          =  -0.94      152  |   -0.71 2221 |   -0.23 1815 |   -7.20 2050 |  Rider
2109  Isobel Bunyan             =  -0.94      103  |   -1.04 2476 |   +0.10 1492 |   -8.18 2136 |  Montana St.
2110  Brooklyn Vaughn           =  -0.94      319  |   +0.08 1478 |   -1.02 2572 |   -8.66 2175 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Carly Sweazie             =  -0.94      119  |   -0.53 2040 |   -0.41 2017 |   -2.85 1696 |  NJIT
2112  Mariah Knight             =  -0.94      178  |   -0.81 2295 |   -0.13 1721 |  -19.02 2740 |  Georgia St.
2113  Ashlynn Chlarson          =  -0.94      146  |   -0.66 2172 |   -0.28 1889 |   -0.78 1528 |  Grand Canyon
2114  Kamryn Kitchen            =  -0.94      285  |   +0.18 1401 |   -1.12 2634 |   -1.43 1577 |  Coastal Carolina
2115  Alex Brown                =  -0.94      137  |   -1.18 2580 |   +0.24 1350 |   -1.03 1551 |  Stony Brook
2116  Sierra Carson             =  -0.94      170  |   -1.37 2687 |   +0.42 1163 |   -1.37 1574 |  Dartmouth
2117  Addison Godby             =  -0.95      232  |   -1.73 2878 |   +0.78  840 |  -15.05 2561 |  Stetson
2118  Parris Parham             =  -0.95      302  |   -1.15 2546 |   +0.20 1388 |   +0.19 1455 |  West Ga.
2119  April Edwards             =  -0.95      208  |   -0.37 1907 |   -0.58 2172 |   -4.51 1833 |  Howard
2120  Kailah Correa             =  -0.95      131  |   -0.71 2219 |   -0.24 1843 |   -1.50 1588 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Maddie Fitzpatrick        =  -0.95      383  |   -0.67 2182 |   -0.28 1883 |   -8.60 2172 |  Maine
2122  Teriyah McFadden          =  -0.95      287  |   -1.82 2926 |   +0.87  773 |  -12.06 2401 |  LIU
2123  Eve Blagrove              =  -0.95      205  |   -0.28 1804 |   -0.68 2272 |  -12.74 2442 |  San Jose St.
2124  Saniya Jackson            =  -0.96      298  |   +0.86  871 |   -1.81 2972 |  -10.16 2277 |  Troy
2125  Ema Karim                 =  -0.96      240  |   -0.33 1860 |   -0.63 2231 |   -2.76 1688 |  Hofstra
2126  Aysia Hinton              =  -0.96      253  |   -0.66 2173 |   -0.30 1900 |  -22.29 2882 |  N.C. Central
2127  Rory Conboy               =  -0.96      112  |   -0.68 2193 |   -0.28 1880 |  -12.94 2450 |  SIUE
2128  Mia Nicastro              =  -0.96      302  |   +0.00 1551 |   -0.97 2526 |   -5.21 1889 |  Western Ill.
2129  Lucia Sotelo Miguez       =  -0.97      106  |   -1.16 2559 |   +0.20 1391 |   -5.60 1922 |  VCU
2130  Jayla Williams            =  -0.97      149  |   -1.67 2851 |   +0.70  904 |   -7.69 2090 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Alena Cofield             =  -0.97      139  |   -0.26 1792 |   -0.70 2297 |   -7.28 2054 |  Rider
2132  Anilys Rolon              =  -0.97      229  |   -0.64 2138 |   -0.34 1942 |   -6.80 2028 |  Col. of Charleston
2133  Na-kyah Williams          =  -0.97      239  |   -1.16 2557 |   +0.18 1402 |  -11.08 2340 |  Central Conn. St.
2134  Jovana Spasovski          =  -0.98      179  |   -0.92 2382 |   -0.06 1647 |   -9.25 2217 |  Tarleton St.
2135  Sydne Tolbert             =  -0.98      311  |   -0.23 1750 |   -0.75 2342 |   -0.79 1529 |  West Ga.
2136  Emma Bryant               =  -0.98      118  |   -2.09 3008 |   +1.11  601 |   -4.58 1840 |  Idaho St.
2137  Osadebamwen Igbinedion Om =  -0.98      216  |   -1.28 2641 |   +0.30 1294 |  -11.04 2333 |  Valparaiso
2138  Amaya Harris              =  -0.99      252  |   -0.57 2079 |   -0.42 2025 |  -20.10 2790 |  N.C. Central
2139  Keshia Vitalicio          =  -0.99      113  |   -0.41 1947 |   -0.58 2177 |   -7.21 2051 |  Lehigh
2140  Ari Mercado               =  -0.99       96  |   -1.31 2660 |   +0.32 1260 |   -5.19 1886 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Hannah Coons              =  -0.99      184  |   +0.55 1081 |   -1.55 2862 |  -16.53 2629 |  Oral Roberts
2142  Va'Nyah Otey              =  -1.00      205  |   -0.61 2107 |   -0.39 1989 |  -12.62 2436 |  Central Conn. St.
2143  Kelian Cedano             =  -1.00      235  |   -0.31 1836 |   -0.69 2283 |   -4.62 1843 |  Hofstra
2144  Sravya Janapati           =  -1.00      154  |   -0.35 1874 |   -0.66 2256 |   -7.35 2060 |  Brown
2145  JoJo Nworie               =  -1.01      207  |   -0.69 2196 |   -0.32 1928 |  -13.07 2461 |  Pacific
2146  Jasmine Jordan            =  -1.01      104  |   -0.00 1555 |   -1.00 2561 |   -8.07 2125 |  Arkansas St.
2147  Kira-May Filemu           =  -1.01      217  |   -0.61 2112 |   -0.40 1999 |   -6.70 2019 |  CSUN
2148  Alanah Pooler             =  -1.01      223  |   -0.73 2232 |   -0.28 1882 |  -11.17 2348 |  Alabama St.
2149  Rose Azmoudeh             =  -1.01      275  |   -0.31 1839 |   -0.70 2293 |   -7.14 2045 |  Boston U.
2150  Nadia Bernard             =  -1.01      155  |   -0.81 2296 |   -0.20 1790 |   -7.75 2097 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Naomi Wilson              =  -1.01       95  |   -2.01 2988 |   +1.00  681 |  -25.86 2978 |  Merrimack
2152  Elauni Bennett            =  -1.02      302  |   +0.33 1261 |   -1.34 2761 |  -11.13 2345 |  Kansas City
2153  Taylor Barner             =  -1.02      200  |   -0.34 1869 |   -0.68 2279 |   -6.42 1997 |  Providence
2154  Emilie Beggs              =  -1.02      100  |   +0.34 1251 |   -1.36 2769 |   +0.41 1441 |  San Francisco
2155  Tiarna Chambers-Desmond   =  -1.02      142  |   -1.11 2525 |   +0.09 1505 |   -6.29 1981 |  UNC Greensboro
2156  Klea Kaci                 =  -1.02      151  |   -0.57 2081 |   -0.45 2061 |   -2.26 1651 |  Wichita St.
2157  Taylor Ross               =  -1.02      179  |   +0.54 1092 |   -1.57 2876 |   -8.92 2192 |  UTSA
2158  Esther Kursite            =  -1.02      216  |   -1.04 2478 |   +0.01 1582 |  -14.51 2530 |  South Alabama
2159  Ava Gugliuzza             =  -1.03      305  |   -0.19 1716 |   -0.84 2414 |   -8.08 2127 |  SIUE
2160  Da'Brya Clark             =  -1.03      216  |   -1.03 2471 |   +0.00 1592 |   -2.67 1681 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Trinity Vance             =  -1.03      271  |   +0.39 1210 |   -1.43 2802 |   -6.33 1985 |  Old Dominion
2162  Mariyah Brown             =  -1.03      120  |   -0.15 1679 |   -0.89 2455 |  -17.05 2653 |  Jacksonville
2163  Grace O'Sullivan          =  -1.03      318  |   +0.36 1233 |   -1.39 2786 |   +1.63 1342 |  Princeton
2164  Nina Horvath              =  -1.04      140  |   -1.08 2504 |   +0.05 1545 |   -8.81 2184 |  East Texas A&M
2165  Ally Pape                 =  -1.04      156  |   -1.18 2578 |   +0.15 1443 |   -8.46 2164 |  Cornell
2166  Sanyiah Littlejohn        =  -1.04      141  |   -0.33 1861 |   -0.71 2305 |  -11.28 2354 |  Delaware
2167  Tea Cleante               =  -1.04      187  |   -1.61 2823 |   +0.57 1007 |   +6.88  943 |  Kansas St.
2168  Jasmine Fearne            =  -1.04      150  |   +0.35 1246 |   -1.39 2782 |  -10.97 2326 |  Wright St.
2169  Jalyn Brown               =  -1.04      253  |   +0.54 1098 |   -1.58 2885 |   -2.60 1674 |  UT Arlington
2170  Kali Fortson              =  -1.05       94  |   -2.35 3079 |   +1.30  499 |   -9.27 2220 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Ruth Banjoko              =  -1.05      195  |   +0.04 1517 |   -1.09 2618 |  -18.91 2730 |  Ark.-Pine Bluff
2172  Camille Nesmith           =  -1.05      127  |   -0.93 2390 |   -0.12 1702 |   +2.21 1289 |  SMU
2173  Jada Mills                =  -1.05      137  |   -0.92 2381 |   -0.14 1723 |  -19.28 2748 |  Saint Peter's
2174  Clarke Jackson            =  -1.05      269  |   -0.45 1981 |   -0.61 2202 |   -6.02 1954 |  Cornell
2175  Elizabeth Johnson         =  -1.06      185  |   -1.39 2702 |   +0.33 1247 |  -15.05 2562 |  CSU Bakersfield
2176  Tatiana Collazo           =  -1.06      178  |   -1.54 2784 |   +0.48 1098 |   -5.48 1915 |  UTEP
2177  Lauren Wright             =  -1.06      184  |   -0.82 2307 |   -0.24 1832 |   -9.66 2247 |  American
2178  Zahra King                =  -1.06      268  |   -0.66 2174 |   -0.40 2005 |   +0.93 1392 |  SMU
2179  Ify Nwaobi                =  -1.06      217  |   -1.10 2520 |   +0.04 1556 |   -8.33 2154 |  Liberty
2180  Sara Barhoum              =  -1.07      207  |   -0.39 1934 |   -0.67 2269 |  -15.31 2575 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Ella Mahaffey             =  -1.07      221  |   -0.17 1702 |   -0.90 2463 |  -10.00 2267 |  Colgate
2182  Lilah Turnbull            =  -1.08      208  |   -1.97 2973 |   +0.90  755 |  -22.12 2871 |  Central Mich.
2183  Helena Keane              =  -1.08      142  |   -1.07 2499 |   -0.01 1601 |   -0.20 1483 |  Yale
2184  Kali Barrett              =  -1.08       97  |   -1.46 2741 |   +0.38 1204 |   -1.49 1586 |  Cincinnati
2185  Chloe Chard Peloquin      =  -1.08      142  |   -0.65 2163 |   -0.43 2036 |  -19.85 2778 |  UT Martin
2186  Molly Mescall             =  -1.08      157  |   -1.78 2901 |   +0.69  911 |   -9.17 2210 |  Canisius
2187  Kylie Marshall            =  -1.08      180  |   -1.39 2704 |   +0.31 1277 |   +4.96 1077 |  Southern Miss.
2188  Cameron McNamara          =  -1.08      276  |   -0.65 2162 |   -0.43 2042 |   +4.28 1139 |  Bryant
2189  Lexi Blue                 =  -1.09      264  |   -0.20 1735 |   -0.88 2451 |   +0.61 1420 |  Northwestern
2190  Madison Hall              =  -1.09       91  |   -0.05 1604 |   -1.04 2588 |   -9.18 2213 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Aubrey Cook               =  -1.09      106  |   -1.52 2776 |   +0.43 1159 |  -18.06 2698 |  Utah Tech
2192  Lexi Primus               =  -1.09      285  |   -0.04 1590 |   -1.05 2597 |  -12.76 2445 |  Lipscomb
2193  Reese Downey              =  -1.09      362  |   -1.58 2808 |   +0.48 1092 |  -11.34 2362 |  FDU
2194  Karis Thomas              =  -1.09      234  |   -0.25 1777 |   -0.84 2416 |   -3.22 1730 |  Purdue Fort Wayne
2195  Fabiana Poindujour        =  -1.10      268  |   -0.56 2064 |   -0.54 2141 |   -8.32 2153 |  LIU
2196  KP Parr                   =  -1.10       99  |   -0.35 1884 |   -0.74 2335 |  -31.35 3078 |  Northwestern St.
2197  Jaida Redwine             =  -1.10      286  |   -1.58 2809 |   +0.48 1091 |  -13.82 2498 |  South Alabama
2198  Brooklin Dailey           =  -1.10      293  |   -0.85 2339 |   -0.24 1841 |   -5.61 1924 |  Drake
2199  Olivia Shaughnessy        =  -1.10      165  |   -2.12 3018 |   +1.02  662 |   -6.50 2001 |  Loyola Maryland
2200  Isa Grant                 =  -1.10      128  |   +0.57 1069 |   -1.67 2916 |  -11.24 2353 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Faith Acker               =  -1.10      160  |   -0.14 1664 |   -0.97 2523 |   -9.31 2222 |  SFA
2202  Nikola Zdenkova           =  -1.10      111  |   -0.29 1821 |   -0.81 2397 |  -19.36 2760 |  Saint Peter's
2203  Kyara Champagne           =  -1.11      161  |   +0.07 1488 |   -1.18 2671 |  -25.76 2975 |  Chicago St.
2204  Monica Williams           =  -1.11      199  |   -2.10 3012 |   +0.99  689 |   -6.64 2014 |  Ohio
2205  Braylee Winfrey           =  -1.11      261  |   -0.36 1895 |   -0.75 2339 |   -8.30 2151 |  SFA
2206  Ayianna Johnson           =  -1.11      157  |   -0.24 1770 |   -0.87 2436 |   +4.69 1097 |  Arkansas
2207  Maria Mejia               =  -1.11      121  |   -1.01 2457 |   -0.10 1684 |  -17.03 2650 |  UC Riverside
2208  Rissi Smith               =  -1.12      101  |   +0.00 1553 |   -1.12 2637 |  -21.74 2857 |  Stonehill
2209  Ali'a Matavao             =  -1.13      121  |   -1.52 2774 |   +0.39 1196 |   -4.25 1816 |  LMU (CA)
2210  Milee Smith               =  -1.13      165  |   -0.29 1817 |   -0.84 2415 |   +2.90 1251 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Maddison Krug             =  -1.13      116  |   -1.48 2757 |   +0.36 1227 |  -10.54 2299 |  Lafayette
2212  Mackenzie Blackford       =  -1.13      290  |   -0.42 1962 |   -0.71 2300 |   -5.21 1888 |  Robert Morris
2213  Ryann Jennings            =  -1.13      307  |   +0.11 1453 |   -1.24 2713 |   -7.28 2055 |  Lehigh
2214  Savannah Robinson-Holmes  =  -1.13      184  |   -1.40 2709 |   +0.27 1311 |   -6.04 1959 |  UNC Greensboro
2215  Jasmine Davis             =  -1.13      261  |   -0.50 2018 |   -0.63 2233 |  -18.20 2707 |  Ark.-Pine Bluff
2216  London Harvey             =  -1.13      177  |   -1.72 2877 |   +0.59  986 |  -11.06 2335 |  Longwood
2217  Jordanna Schrecker        =  -1.13      243  |   -1.62 2826 |   +0.49 1089 |  -10.49 2297 |  Sacred Heart
2218  Tyler Edwards             =  -1.13      202  |   -0.64 2151 |   -0.49 2099 |   -7.05 2040 |  Loyola Maryland
2219  Amijah Price              =  -1.14      270  |   +0.18 1398 |   -1.32 2750 |   -6.60 2007 |  Louisiana
2220  Dunja Zecevic             =  -1.14       94  |   -0.65 2167 |   -0.48 2089 |   -3.00 1709 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Jalei Pillow              =  -1.14      260  |   +0.93  820 |   -2.07 3034 |   -8.28 2149 |  FGCU
2222  Maddie Heiss              =  -1.14      314  |   +0.06 1499 |   -1.20 2684 |  -13.11 2466 |  Wofford
2223  Jayda Queeley             =  -1.14      102  |   -0.77 2263 |   -0.37 1971 |   -1.91 1621 |  San Francisco
2224  Mildred Dibua             =  -1.14      294  |   -1.23 2614 |   +0.09 1501 |   -2.88 1700 |  East Carolina
2225  Rylie Whitehair           =  -1.15      147  |   +0.10 1464 |   -1.24 2712 |  -17.73 2685 |  UTRGV
2226  Molly O'Riordan           =  -1.15      270  |   -0.74 2240 |   -0.40 2004 |   -1.09 1557 |  Dayton
2227  Asia Patin                =  -1.15      101  |   -1.54 2787 |   +0.39 1190 |   -4.86 1863 |  Coastal Carolina
2228  Skyler Walker             =  -1.15      152  |   -1.41 2715 |   +0.27 1324 |  -21.57 2847 |  Stonehill
2229  Shaneka Campbell          =  -1.15      100  |   +0.34 1250 |   -1.49 2830 |   -1.55 1597 |  Richmond
2230  Zanai Barnett-Gay         =  -1.15      333  |   -0.37 1901 |   -0.78 2362 |   -5.96 1953 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Samari Bankhead           =  -1.15      236  |   +1.29  615 |   -2.44 3108 |   -7.81 2101 |  Seton Hall
2232  Bria Watkins              =  -1.15      276  |   -0.83 2323 |   -0.32 1923 |   -1.86 1619 |  Drexel
2233  Kaylen Reed               =  -1.16      326  |   -0.03 1586 |   -1.13 2642 |   -5.68 1931 |  Western Ill.
2234  Kelyn Johnson             =  -1.16      115  |   -0.21 1736 |   -0.95 2512 |  -18.77 2723 |  Evansville
2235  Lexi Sepulveda            =  -1.17      186  |   -0.45 1987 |   -0.72 2308 |  -14.69 2541 |  Southern Ind.
2236  Lisa Thompson             =  -1.17      212  |   -0.39 1925 |   -0.78 2361 |  -16.53 2630 |  Utah St.
2237  Rhianna Battles           =  -1.17      143  |   -1.10 2514 |   -0.07 1656 |  -15.47 2583 |  Jackson St.
2238  Madison Carlton           =  -1.17      200  |   -0.15 1675 |   -1.02 2578 |   +2.23 1288 |  Houston
2239  Olivia Grgicevich Lassey  =  -1.17      279  |   -0.44 1975 |   -0.73 2320 |   -6.07 1961 |  Manhattan
2240  Christa Ramos             =  -1.17      100  |   -0.78 2275 |   -0.39 1988 |  -17.58 2678 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Ella Corry                =  -1.17      306  |   +0.16 1418 |   -1.33 2757 |   -8.93 2193 |  Buffalo
2242  Jenna Hopp                =  -1.17      162  |   -1.15 2544 |   -0.03 1618 |   -2.55 1671 |  South Dakota
2243  Delaney Arredondo         =  -1.19      141  |   -1.22 2605 |   +0.04 1559 |  -10.59 2302 |  Nevada
2244  Kasey Bretones            =  -1.19      280  |   -0.01 1566 |   -1.18 2666 |   -6.38 1990 |  Marist
2245  Talia Kemp                =  -1.19      288  |   -0.82 2302 |   -0.37 1969 |  -16.22 2620 |  Little Rock
2246  Jana Falsdottir           =  -1.19      250  |   -0.51 2025 |   -0.68 2277 |   -6.23 1973 |  Cal St. Fullerton
2247  Jailah Pelly              =  -1.19      274  |   -0.01 1561 |   -1.18 2672 |  -16.86 2645 |  Ark.-Pine Bluff
2248  Kaylani Polk              =  -1.19      195  |   -0.31 1843 |   -0.88 2441 |  -15.99 2612 |  UC Riverside
2249  MD Ntambue                =  -1.19      357  |   -1.01 2458 |   -0.18 1760 |   -9.79 2256 |  Loyola Chicago
2250  Amber Scalia              =  -1.19      211  |   -0.96 2413 |   -0.23 1829 |   +5.01 1072 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ryiah Wilson              =  -1.19      157  |   -1.62 2828 |   +0.43 1150 |  -11.89 2391 |  Winthrop
2252  Isis Johnson-Musah        =  -1.19      201  |   -1.33 2669 |   +0.14 1449 |   -4.05 1794 |  Charlotte
2253  Viktoria Ranisavljevic    =  -1.19      232  |   -0.76 2256 |   -0.43 2035 |   -5.46 1914 |  UAB
2254  Ellie Taylor              =  -1.20      170  |   -0.09 1629 |   -1.11 2626 |  -15.55 2587 |  Utah Tech
2255  Raven Sims                =  -1.20      232  |   +1.12  697 |   -2.32 3089 |  -13.43 2483 |  UT Martin
2256  Tracey Bershers           =  -1.20      205  |   +0.04 1515 |   -1.24 2710 |  -11.28 2356 |  Kennesaw St.
2257  Jarahle Daniels           =  -1.20      256  |   -1.38 2692 |   +0.18 1409 |   -1.94 1624 |  Bethune-Cookman
2258  Tiana Thompson            =  -1.20      263  |   -0.49 2014 |   -0.71 2306 |   -9.51 2235 |  La Salle
2259  Josefine Enander          =  -1.21      229  |   -0.75 2244 |   -0.45 2065 |   -8.53 2167 |  McNeese
2260  Carys Roy                 =  -1.21      179  |   -0.33 1855 |   -0.88 2445 |  -17.15 2662 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ni'Rah Clark              =  -1.21      168  |   -0.73 2231 |   -0.48 2090 |  -11.10 2342 |  Eastern Mich.
2262  Asianae Nicholson         =  -1.21      189  |   -0.97 2426 |   -0.24 1835 |  -25.00 2955 |  Alabama A&M
2263  Savanna Jones             =  -1.22      165  |   -0.71 2223 |   -0.51 2116 |   -3.74 1769 |  Seton Hall
2264  Kristian Hieskill         =  -1.22      142  |   -0.52 2033 |   -0.70 2290 |  -13.08 2463 |  Tarleton St.
2265  Danielle Cameron          =  -1.22      271  |   -0.54 2056 |   -0.68 2275 |   -4.93 1870 |  Youngstown St.
2266  MG Talle                  =  -1.22      280  |   -0.92 2379 |   -0.31 1915 |   +0.90 1398 |  Dayton
2267  Linda Amaning             =  -1.22      155  |   -1.02 2467 |   -0.20 1787 |   -9.72 2251 |  Central Ark.
2268  Taryn Bond                =  -1.23      149  |   -1.23 2613 |   +0.00 1588 |  -12.38 2415 |  Hawaii
2269  Alyssa Bartlett           =  -1.23      182  |   -1.18 2574 |   -0.05 1636 |   -3.83 1777 |  South Dakota
2270  Mahaila Harrison          =  -1.23      302  |   -0.02 1569 |   -1.21 2694 |   -8.93 2194 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Kitali Youmans            =  -1.23      140  |   -1.21 2595 |   -0.02 1609 |  -17.84 2690 |  Chicago St.
2272  Alli Carlson              =  -1.23      235  |   -2.25 3051 |   +1.02  666 |   -6.60 2010 |  Western Mich.
2273  Tabi Clark                =  -1.23      166  |   -1.65 2841 |   +0.42 1172 |   -5.22 1893 |  Utah Valley
2274  Chania Price              =  -1.23      238  |   -0.43 1966 |   -0.81 2388 |   -2.63 1677 |  North Texas
2275  Keandra Koorits           =  -1.24      185  |   -0.23 1752 |   -1.01 2563 |   -1.99 1629 |  Pepperdine
2276  Milly Sharp               =  -1.24      150  |   -0.35 1878 |   -0.89 2459 |   -2.67 1682 |  Boise St.
2277  Ugne Sirtautaite          =  -1.24      231  |   -1.20 2593 |   -0.03 1626 |   -3.26 1733 |  Fordham
2278  Maddie Rice               =  -1.24      272  |   -0.03 1581 |   -1.21 2695 |   -0.60 1518 |  UMass Lowell
2279  Norah Moo                 =  -1.24      289  |   -0.52 2037 |   -0.72 2309 |   -6.33 1983 |  UNLV
2280  Tess Wiczek               =  -1.24      245  |   +0.16 1419 |   -1.40 2787 |  -12.46 2420 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Faith Walker              =  -1.25      174  |   -0.24 1763 |   -1.01 2566 |   -9.90 2260 |  Ball St.
2282  Shyla Montgomery          =  -1.25      366  |   -1.14 2539 |   -0.12 1703 |   -4.92 1868 |  UAlbany
2283  Amanda Ajobiewe           =  -1.26      281  |   -0.70 2206 |   -0.56 2156 |   +1.93 1308 |  Georgetown
2284  Breaunna Ward             =  -1.26      131  |   -1.45 2733 |   +0.19 1395 |   -8.42 2162 |  FIU
2285  Kimora Hughes             =  -1.26      212  |   -2.13 3025 |   +0.87  774 |   -9.74 2253 |  Troy
2286  Rachael Chilicki          =  -1.27      189  |   -0.18 1711 |   -1.09 2621 |  -24.11 2931 |  Mount St. Mary's
2287  Presly Samz               =  -1.28      172  |   -0.83 2318 |   -0.44 2048 |  -15.10 2563 |  Lipscomb
2288  Gracyn Gilliard           =  -1.28      125  |   -0.97 2421 |   -0.31 1916 |  -18.54 2717 |  Stanford
2289  Juju Leroux               =  -1.28      273  |   -1.01 2456 |   -0.27 1867 |   -8.91 2189 |  Fla. Atlantic
2290  Mani Piljevic             =  -1.28      244  |   -0.46 1998 |   -0.81 2396 |   -8.20 2139 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Destiny Macharia          =  -1.28      116  |   -0.57 2083 |   -0.71 2304 |   +7.15  910 |  Butler
2292  Jayda Holiman             =  -1.29       97  |   -0.76 2258 |   -0.52 2131 |  -14.08 2508 |  East Carolina
2293  Tatum Brown               =  -1.29      223  |   -0.03 1585 |   -1.26 2722 |   -9.16 2209 |  Jacksonville
2294  Lexi Carnegie             =  -1.29      166  |   -0.70 2208 |   -0.59 2187 |   -1.70 1611 |  Monmouth
2295  Diana Szakolczi           =  -1.29      249  |   -0.68 2194 |   -0.61 2205 |  -19.29 2750 |  Southeastern La.
2296  MORGAN.COCHRAN            =  -1.29      174  |   -1.97 2971 |   +0.68  924 |  -14.18 2515 |  South Carolina St.
2297  Alejandra Rioja           =  -1.29      146  |   +0.32 1269 |   -1.61 2892 |  -22.83 2904 |  Niagara
2298  Emerald Parker            =  -1.29      300  |   -1.16 2554 |   -0.14 1722 |   +3.63 1196 |  Texas A&M
2299  Ashley Garner             =  -1.30      238  |   -1.13 2535 |   -0.17 1744 |   -5.03 1877 |  UAB
2300  Riley Stack               =  -1.30      262  |   +0.93  822 |   -2.23 3070 |   -8.40 2161 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Takeira Ramey             =  -1.30      172  |   -1.55 2791 |   +0.25 1344 |  -10.06 2274 |  Loyola Maryland
2302  Payton Dulin              =  -1.30      195  |   -0.30 1825 |   -1.00 2557 |  -12.61 2434 |  Quinnipiac
2303  Ari Mason                 =  -1.30      167  |   -0.18 1708 |   -1.12 2639 |  -19.98 2785 |  LSU New Orleans
2304  Azalia Hoover             =  -1.30      103  |   -0.55 2057 |   -0.75 2346 |  -24.50 2940 |  Grambling
2305  Molly Driscoll            =  -1.30      258  |   -0.30 1828 |   -1.00 2562 |  -10.44 2291 |  American
2306  Madison Williams          =  -1.30      158  |   -0.05 1597 |   -1.26 2720 |   -8.75 2178 |  UIW
2307  Jessica Wangolo           =  -1.31      142  |   -0.45 1985 |   -0.86 2427 |  -19.96 2783 |  Le Moyne
2308  Autumn Simon              =  -1.31      132  |   -1.68 2858 |   +0.37 1217 |  -25.40 2967 |  Delaware St.
2309  Rylie Beers               =  -1.31      126  |   -1.13 2537 |   -0.18 1759 |  -14.42 2525 |  Belmont
2310  Allison Clarke            =  -1.31      289  |   +0.59 1056 |   -1.90 2998 |   +1.36 1357 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Allie Roden               =  -1.31       92  |   -0.24 1759 |   -1.08 2613 |   +0.78 1404 |  Colorado St.
2312  Maddie Moody              =  -1.31      211  |   +0.32 1266 |   -1.64 2898 |   -4.57 1837 |  Marshall
2313  Torri James               =  -1.31      231  |   +0.10 1462 |   -1.42 2797 |   -4.50 1830 |  Western Ky.
2314  Erica Hall                =  -1.32      281  |   +0.24 1342 |   -1.56 2868 |  -10.66 2306 |  Mercyhurst
2315  Tyana Walker              =  -1.32      300  |   -0.69 2204 |   -0.63 2236 |   +2.26 1284 |  Elon
2316  Raimi McCrary             =  -1.33      101  |   +0.17 1408 |   -1.50 2834 |   +0.01 1469 |  Abilene Christian
2317  Olivia Owens              =  -1.33      247  |   -0.27 1800 |   -1.05 2596 |   -3.12 1722 |  San Diego
2318  Zhen Verburgt             =  -1.33      226  |   -0.95 2405 |   -0.38 1976 |  -10.73 2314 |  Ball St.
2319  Khloe Miller              =  -1.33      163  |   -0.54 2054 |   -0.78 2364 |   -5.95 1952 |  Temple
2320  Erin Rodgers              =  -1.33      209  |   -0.79 2276 |   -0.54 2146 |   -9.36 2224 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Niylia Wilkins            =  -1.33      172  |   -0.64 2137 |   -0.70 2288 |  -18.93 2733 |  Norfolk St.
2322  Mya Hamilton              =  -1.33      178  |   -0.63 2132 |   -0.70 2295 |   -9.57 2241 |  Winthrop
2323  Callie Levin              =  -1.33      294  |   +0.72  961 |   -2.05 3031 |  -16.75 2638 |  UNI
2324  Kaylyn Lelie              =  -1.33      137  |   -1.00 2446 |   -0.34 1941 |  -25.85 2977 |  Bellarmine
2325  Emma Heaney               =  -1.33      129  |   -1.40 2706 |   +0.06 1534 |  -10.17 2279 |  Lafayette
2326  Kyaija Stewart            =  -1.34      140  |   -1.10 2523 |   -0.23 1827 |  -18.09 2700 |  Presbyterian
2327  Halle Dolliver            =  -1.34      318  |   +0.03 1524 |   -1.37 2772 |  -10.97 2327 |  Omaha
2328  Nina Klep                 =  -1.34       98  |   -0.70 2216 |   -0.63 2239 |  -16.76 2640 |  Saint Mary's (CA)
2329  Bojana Radnjic            =  -1.34      221  |   -1.77 2899 |   +0.43 1147 |   -1.11 1559 |  Idaho St.
2330  Averie Harding            =  -1.34      160  |   +0.07 1489 |   -1.42 2796 |   -2.08 1637 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kiyah Lewis               =  -1.35      118  |   -0.83 2319 |   -0.51 2124 |   -3.03 1713 |  Ga. Southern
2332  Katie Duncan              =  -1.35      184  |   -0.59 2095 |   -0.76 2352 |  -11.12 2344 |  New Mexico
2333  Maraja Pass               =  -1.35      190  |   -0.19 1715 |   -1.16 2659 |  -11.72 2385 |  N.C. A&T
2334  Cire Worley               =  -1.35      326  |   -1.06 2488 |   -0.29 1891 |  -15.77 2597 |  Norfolk St.
2335  Caydence Hadley           =  -1.35      326  |   +0.45 1161 |   -1.80 2970 |   +0.48 1434 |  Siena
2336  Sidni Middleton           =  -1.36      247  |   -1.03 2475 |   -0.32 1931 |  -13.03 2459 |  UT Martin
2337  Mylee Guinn               =  -1.36      135  |   -1.63 2831 |   +0.27 1318 |   +5.73 1023 |  Rice
2338  Aikaterini Sotiria Yfanto =  -1.36      108  |   -0.99 2439 |   -0.38 1979 |  -24.78 2952 |  Georgia St.
2339  Meghan Murray             =  -1.36      235  |   +0.86  868 |   -2.22 3069 |   -4.07 1801 |  Robert Morris
2340  Noa Lopez Tallon          =  -1.36      232  |   -1.10 2515 |   -0.26 1865 |   -7.62 2082 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Ta'Niyah Davis            =  -1.37      120  |   +0.20 1379 |   -1.57 2879 |  -10.96 2325 |  Arkansas St.
2342  Kimora Smith              =  -1.37      124  |   -0.98 2431 |   -0.39 1990 |  -16.76 2639 |  South Carolina St.
2343  Kourtney Grossman         =  -1.37      217  |   -0.45 1980 |   -0.93 2485 |   -1.24 1567 |  Eastern Wash.
2344  Arionna Patterson         =  -1.37      203  |   -0.38 1917 |   -0.99 2548 |  -10.12 2275 |  Louisiana
2345  Tia Bryant                =  -1.37      107  |   -0.51 2030 |   -0.86 2432 |  -24.22 2935 |  Gardner-Webb
2346  Makiah Asidanya           =  -1.38      132  |   -1.18 2579 |   -0.19 1772 |   -4.81 1857 |  UC Irvine
2347  Kendall Scott             =  -1.38      144  |   -0.66 2169 |   -0.72 2311 |  -17.00 2648 |  Delaware
2348  Keira Hudson              =  -1.38      219  |   -1.46 2744 |   +0.08 1508 |   -4.07 1800 |  USC Upstate
2349  Giselle Eke               =  -1.38      113  |   +0.08 1480 |   -1.46 2819 |  -16.69 2637 |  West Florida
2350  Allison Schwertner        =  -1.38      244  |   -0.65 2166 |   -0.73 2321 |   -7.83 2105 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Amany Lopez               =  -1.38      166  |   -2.13 3021 |   +0.74  870 |  -15.23 2571 |  UNC Asheville
2352  Carrington Davis          =  -1.39       96  |   -0.77 2261 |   -0.62 2219 |   -9.65 2246 |  UC Davis
2353  Anna McCarn               =  -1.39      146  |   -1.21 2600 |   -0.18 1761 |  -18.82 2726 |  Lindenwood
2354  Riley Smith               =  -1.40       96  |   -1.70 2869 |   +0.30 1286 |  -27.20 3003 |  Central Mich.
2355  Nia Coleman               =  -1.40      291  |   -0.43 1965 |   -0.98 2534 |  -11.03 2332 |  West Florida
2356  Samiya Jones              =  -1.41      142  |   -0.58 2090 |   -0.83 2405 |  -11.30 2357 |  Belmont
2357  Amaya Robinson            =  -1.41      162  |   +0.97  795 |   -2.37 3098 |   -2.97 1707 |  Duquesne
2358  Valerie Norwood           =  -1.41      114  |   -1.22 2608 |   -0.19 1771 |  -13.41 2479 |  New Mexico
2359  Kaila Francis             =  -1.42      135  |   -1.64 2836 |   +0.23 1363 |  -13.46 2484 |  Colgate
2360  Olivia Flynn              =  -1.42      215  |   -0.15 1683 |   -1.26 2723 |   -7.42 2064 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Paula Pique               =  -1.42      362  |   -0.43 1964 |   -0.99 2550 |   -2.30 1656 |  Cleveland St.
2362  Erika Mace                =  -1.42      331  |   -0.82 2306 |   -0.60 2193 |  -11.00 2329 |  San Jose St.
2363  Siena Guttadauro          =  -1.42      215  |   +0.67 1005 |   -2.09 3037 |   -6.51 2002 |  Weber St.
2364  Mylee Stiefel             =  -1.42      147  |   -0.82 2305 |   -0.60 2195 |  -11.09 2341 |  Western Ill.
2365  Elana Weisman             =  -1.42      267  |   -0.62 2127 |   -0.80 2379 |   -4.07 1798 |  Bucknell
2366  Teaira Kelley             =  -1.43      326  |   -0.44 1976 |   -0.98 2542 |  -10.72 2313 |  New Haven
2367  Amerie Flowers            =  -1.43      199  |   -0.48 2010 |   -0.95 2504 |   -7.67 2086 |  Indiana St.
2368  Maci Rhoades              =  -1.43      172  |   -0.67 2185 |   -0.76 2355 |  -15.33 2577 |  Valparaiso
2369  Ella Averill              =  -1.44      174  |   -1.42 2716 |   -0.02 1607 |   -3.83 1775 |  Fordham
2370  Wesleigh Fergsuon         =  -1.44      147  |   -0.14 1671 |   -1.30 2739 |  -21.49 2843 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Laura Di Stefano          =  -1.44      158  |   -1.59 2811 |   +0.15 1439 |   +8.16  839 |  Tulsa
2372  Mya Zaccagnini            =  -1.44      148  |   +0.23 1344 |   -1.68 2918 |  -12.14 2406 |  Iona
2373  Gloria Tony               =  -1.45      216  |   -1.21 2598 |   -0.24 1839 |   -6.89 2034 |  UNC Greensboro
2374  Tali Fa'i                 =  -1.45      132  |   -1.36 2684 |   -0.09 1666 |   -2.79 1691 |  Sacramento St.
2375  Constanza Aravena         =  -1.46      179  |   -1.14 2541 |   -0.31 1919 |  -12.69 2440 |  Valparaiso
2376  Alahnna Simpson           =  -1.46      233  |   -1.09 2507 |   -0.37 1972 |  -18.41 2712 |  Eastern Ill.
2377  Tasha Chudy               =  -1.46      164  |   +0.31 1276 |   -1.77 2960 |  -14.05 2507 |  Lafayette
2378  Nal'La Bennett            =  -1.47      261  |   -1.78 2904 |   +0.32 1265 |  -11.67 2381 |  Longwood
2379  Maleyni Tolliver          =  -1.47      180  |   -0.49 2013 |   -0.98 2540 |  -15.82 2601 |  San Jose St.
2380  Nevaeh Williams           =  -1.47      190  |   -1.54 2786 |   +0.07 1526 |  -20.91 2818 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Macy Wike                 =  -1.47      122  |   +0.29 1282 |   -1.77 2957 |   -5.93 1950 |  USC Upstate
2382  Joi Johnson               =  -1.47      127  |   -0.83 2317 |   -0.64 2241 |  -18.82 2727 |  Jackson St.
2383  Meg Lucas                 =  -1.47      347  |   -0.53 2046 |   -0.94 2498 |   -9.25 2218 |  Buffalo
2384  Alondra Lizama            =  -1.48      102  |   -0.10 1639 |   -1.37 2777 |  -26.54 2995 |  Northern Ariz.
2385  Shaila Forman             =  -1.48      274  |   -0.32 1854 |   -1.16 2656 |   -9.66 2248 |  Lamar University
2386  Tegan Young               =  -1.48      156  |   -0.95 2409 |   -0.53 2133 |   -9.02 2198 |  UC Davis
2387  Denika Lightbourne        =  -1.49      285  |   -0.18 1713 |   -1.30 2746 |   -7.74 2095 |  FGCU
2388  Kendall Lacoste           =  -1.49      130  |   -0.83 2314 |   -0.67 2264 |  -15.40 2579 |  West Florida
2389  Mya Skoff                 =  -1.49      352  |   -0.19 1722 |   -1.30 2742 |   -9.22 2215 |  Omaha
2390  Emma Kirby                =  -1.49      242  |   -1.27 2635 |   -0.22 1813 |  -10.76 2317 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Keileen Thompson-Edwards  =  -1.49      108  |   -1.61 2822 |   +0.12 1473 |  -35.24 3117 |  N.C. Central
2392  Shariah Baynes            =  -1.50      199  |   -0.92 2386 |   -0.57 2171 |   +0.68 1416 |  UMBC
2393  Malohni Warren            =  -1.50      167  |   -1.07 2498 |   -0.43 2032 |  -17.16 2663 |  CSU Bakersfield
2394  Sydnie Rodriguez          =  -1.51      255  |   -0.78 2269 |   -0.73 2317 |  -11.61 2379 |  San Jose St.
2395  Dylan Tse                 =  -1.51       94  |   -1.84 2940 |   +0.34 1245 |  -19.47 2764 |  UC Riverside
2396  Noelia Mourino            =  -1.51      145  |   -0.97 2422 |   -0.54 2145 |   -1.84 1616 |  San Francisco
2397  Ebba Zalamans             =  -1.51      178  |   -0.32 1849 |   -1.19 2681 |  -14.61 2535 |  West Florida
2398  Jessica Borders           =  -1.52      100  |   -0.79 2281 |   -0.73 2316 |  -21.71 2856 |  UTRGV
2399  Falon Bedke               =  -1.52      107  |   -2.59 3122 |   +1.07  632 |   -2.74 1686 |  Chattanooga
2400  Shiloh Kalenga            =  -1.52      258  |   -0.09 1630 |   -1.43 2808 |  -13.93 2501 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Amiyah Ferguson           =  -1.52      186  |   -2.33 3075 |   +0.81  819 |   -2.45 1667 |  Bethune-Cookman
2402  Karson Martin             =  -1.52      417  |   -0.33 1858 |   -1.20 2682 |   -4.31 1818 |  Tennessee Tech
2403  Liz Murphy                =  -1.52      106  |   -0.34 1872 |   -1.18 2675 |   -9.33 2223 |  UT Arlington
2404  Aminata Sowe              =  -1.53      311  |   -0.78 2266 |   -0.75 2344 |   -5.74 1936 |  Louisiana
2405  Devyn Quigley             =  -1.53      360  |   +0.33 1255 |   -1.87 2991 |  -17.79 2687 |  Penn St.
2406  Tyra Robinson             =  -1.53      151  |   -1.32 2662 |   -0.22 1803 |  -11.48 2370 |  SIUE
2407  Leyla Minor               =  -1.53      216  |   -1.25 2627 |   -0.28 1884 |   -6.66 2015 |  UNC Greensboro
2408  Grecia Ferrer Leal        =  -1.54      311  |   -2.56 3117 |   +1.03  652 |   -4.60 1841 |  FIU
2409  Mimi Moon                 =  -1.54      104  |   -1.00 2444 |   -0.54 2142 |  -11.86 2388 |  Cal St. Fullerton
2410  Desi Taylor               =  -1.54      205  |   -0.95 2408 |   -0.59 2184 |  -20.41 2798 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Carley Voce               =  -1.54       95  |   -1.35 2674 |   -0.19 1776 |  -17.82 2688 |  Lafayette
2412  Mackenzie Mori            =  -1.55       94  |   -1.02 2466 |   -0.53 2139 |  -20.74 2808 |  Maine
2413  Hannah Wallace            =  -1.55      156  |   -1.46 2740 |   -0.09 1669 |  -11.93 2395 |  Sam Houston
2414  Nisaa Muhammad            =  -1.55      148  |   -1.14 2542 |   -0.41 2013 |   -7.81 2102 |  UT Arlington
2415  Lauren Gerken             =  -1.56      331  |   -0.04 1593 |   -1.51 2848 |   -3.29 1734 |  Bowling Green
2416  Cece Bonner               =  -1.56      264  |   -0.35 1882 |   -1.21 2690 |  -12.47 2422 |  Oakland
2417  Riley Milausnic           =  -1.56      116  |   -1.66 2846 |   +0.10 1489 |  -18.41 2711 |  UNC Asheville
2418  Mecca Alexander           =  -1.56      121  |   -0.99 2441 |   -0.57 2163 |  -23.80 2926 |  Cal Poly
2419  Angela Le Faou            =  -1.56      214  |   -0.53 2047 |   -1.03 2581 |  -12.85 2449 |  Loyola Chicago
2420  Emmanuelle Kaldjob        =  -1.56      158  |   -0.82 2309 |   -0.74 2329 |  -24.56 2943 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Ryan Oldaker              =  -1.56      218  |   -1.36 2683 |   -0.20 1785 |   -8.51 2166 |  Marist
2422  Jayci Allen               =  -1.56      303  |   -0.59 2097 |   -0.97 2527 |   -4.25 1815 |  Indiana St.
2423  Caroline Thiel            =  -1.57      103  |   -0.86 2344 |   -0.70 2298 |   -9.58 2242 |  Charlotte
2424  Jenna Twedt               =  -1.57      209  |   +0.24 1335 |   -1.81 2971 |  -21.21 2829 |  UNI
2425  Inés Monteagudo           =  -1.57      133  |   +0.04 1513 |   -1.61 2891 |  -12.61 2433 |  Boston U.
2426  Anna Lassan               =  -1.57      136  |   -0.71 2225 |   -0.85 2422 |  -10.66 2307 |  Detroit Mercy
2427  Amina Traore              =  -1.57      292  |   -0.55 2060 |   -1.02 2571 |   -1.58 1599 |  Marquette
2428  Mya Cotto                 =  -1.57      312  |   -1.55 2790 |   -0.02 1614 |  -16.59 2631 |  Little Rock
2429  Elise Hill                =  -1.57      183  |   -2.05 3002 |   +0.48 1093 |   -3.57 1757 |  SMU
2430  Finley Kennedy            =  -1.57      268  |   -0.79 2277 |   -0.79 2367 |  -12.58 2430 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Chelsea Dike              =  -1.57      100  |   -0.99 2442 |   -0.58 2180 |  -13.70 2490 |  East Carolina
2432  Lucy Hood                 =  -1.58      146  |   -0.35 1888 |   -1.22 2696 |   -4.38 1819 |  ETSU
2433  Anna Hamilton             =  -1.58      285  |   -1.03 2474 |   -0.54 2147 |  -22.73 2898 |  Northern Ky.
2434  Madison Davis             =  -1.58      282  |   -0.35 1877 |   -1.23 2708 |   -5.88 1948 |  Western Ill.
2435  Kristina Rakotobe         =  -1.58      202  |   -1.01 2459 |   -0.57 2167 |   -7.37 2062 |  UNC Greensboro
2436  Laia Izquierdo Altimira   =  -1.59      204  |   -1.79 2910 |   +0.21 1382 |   -6.33 1986 |  Manhattan
2437  Audrey Bhesania           =  -1.59      186  |   -1.25 2625 |   -0.34 1940 |  -14.84 2546 |  Saint Mary's (CA)
2438  Gentry Baldwin            =  -1.59      383  |   -0.24 1761 |   -1.35 2765 |  -16.62 2632 |  Oral Roberts
2439  Emily Monson              =  -1.59      271  |   -0.47 2004 |   -1.11 2631 |  -10.94 2322 |  Jacksonville St.
2440  Lilly Thomas              =  -1.59      240  |   +0.41 1189 |   -2.00 3021 |  -12.96 2454 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Petra Bozan               =  -1.59      323  |   -0.32 1846 |   -1.27 2728 |  -17.05 2652 |  Penn St.
2442  Abby Duchscherer          =  -1.59      120  |   -0.48 2008 |   -1.11 2630 |  -19.13 2742 |  North Dakota
2443  Mathis Dritz              =  -1.59      104  |   -0.93 2388 |   -0.67 2263 |  -10.00 2268 |  Columbia
2444  Fantasia James            =  -1.60      178  |   -1.50 2770 |   -0.09 1667 |  -10.26 2284 |  FIU
2445  Zia-Daye Anderson         =  -1.60      311  |   +0.19 1388 |   -1.79 2966 |   -3.72 1766 |  Boise St.
2446  Laniah Davis              =  -1.60      141  |   -1.31 2658 |   -0.29 1892 |  -12.26 2410 |  NIU
2447  Erin Edmonds              =  -1.60      280  |   -1.02 2461 |   -0.59 2185 |   +0.91 1396 |  New Hampshire
2448  Cici Hernandez            =  -1.60      305  |   -0.21 1741 |   -1.39 2784 |   -8.22 2142 |  Mercyhurst
2449  Brenae Jones-Grant        =  -1.60      215  |   -1.38 2694 |   -0.22 1812 |  -12.98 2455 |  Queens (NC)
2450  Elizaveta Filchagina      =  -1.61      106  |   -0.51 2028 |   -1.10 2622 |  -16.05 2615 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Audrey Chen               =  -1.61      196  |   -0.68 2192 |   -0.93 2488 |   -9.98 2266 |  Cornell
2452  Anya George               =  -1.61      272  |   -1.68 2860 |   +0.07 1524 |  -20.02 2786 |  Coppin St.
2453  Chrishawn Coleman         =  -1.61      314  |   -0.46 1995 |   -1.15 2653 |  -12.76 2444 |  Kansas City
2454  Matilde Motta             =  -1.61      197  |   -1.56 2800 |   -0.05 1639 |  -15.29 2574 |  McNeese
2455  Makayla Minshall          =  -1.61      189  |   -0.67 2186 |   -0.94 2497 |  -16.88 2646 |  Queens (NC)
2456  Rosalie Mercille          =  -1.62      344  |   -0.16 1694 |   -1.45 2815 |  -10.87 2320 |  Loyola Chicago
2457  Kayla Lee                 =  -1.62      117  |   -0.79 2285 |   -0.82 2402 |  -10.29 2287 |  Bethune-Cookman
2458  Jazlyn Powell             =  -1.62      101  |   -0.63 2131 |   -0.99 2547 |  -22.69 2897 |  Lindenwood
2459  Taylor Johnson            =  -1.62      134  |   -1.01 2452 |   -0.62 2217 |  -23.78 2925 |  Central Mich.
2460  Jolie Bonderer            =  -1.62      203  |   -1.85 2941 |   +0.23 1361 |  -20.55 2803 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Addison Klosterbuer       =  -1.63      174  |   -1.02 2464 |   -0.61 2214 |  -14.90 2549 |  North Dakota
2462  Liv Blomkvist             =  -1.63      192  |   -1.15 2543 |   -0.49 2092 |  -14.81 2545 |  Wyoming
2463  Kiera Neal                =  -1.63      143  |   -1.18 2573 |   -0.46 2066 |   -7.19 2048 |  Bethune-Cookman
2464  Dakota Alston             =  -1.63       96  |   -1.15 2545 |   -0.49 2093 |  -29.49 3055 |  Morgan St.
2465  Zoe Mesuch                =  -1.64      393  |   +0.41 1191 |   -2.05 3030 |   -7.52 2075 |  Navy
2466  Hailey Jackson            =  -1.64      302  |   -0.17 1696 |   -1.47 2827 |   -4.45 1827 |  UAB
2467  Hana Abdel Aal            =  -1.64      204  |   -0.64 2148 |   -1.00 2555 |  -24.56 2941 |  Bellarmine
2468  Hailee Brennen            =  -1.64       99  |   -0.83 2321 |   -0.81 2390 |  -13.11 2465 |  IU Indy
2469  Kimora Berry              =  -1.65      122  |   -0.64 2147 |   -1.00 2559 |  -20.88 2817 |  Niagara
2470  Sini Luukkonen            =  -1.65      277  |   -0.35 1885 |   -1.29 2735 |  -15.01 2559 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Anna Campanelli           =  -1.65      176  |   -2.10 3014 |   +0.46 1117 |  -18.77 2722 |  Kent St.
2472  Madison Ruff              =  -1.65      246  |   -1.82 2928 |   +0.18 1411 |  -10.87 2319 |  Winthrop
2473  Kamora Morgan             =  -1.65      244  |   -1.03 2472 |   -0.62 2220 |  -15.84 2602 |  Morehead St.
2474  Carlotta Cocuzza          =  -1.65      164  |   -0.66 2175 |   -0.99 2553 |   -9.76 2254 |  CSUN
2475  Nykira Arrington          =  -1.66      126  |   -1.44 2727 |   -0.21 1798 |  -16.63 2635 |  Queens (NC)
2476  Anna Becker               =  -1.66      314  |   -1.08 2500 |   -0.58 2175 |   -7.31 2057 |  Drake
2477  Laynee Torres-Kahapea     =  -1.66      299  |   -0.92 2378 |   -0.74 2331 |  -15.76 2596 |  Portland St.
2478  Jasmine Matthews          =  -1.66      214  |   +0.06 1500 |   -1.72 2934 |   -5.63 1927 |  Nicholls
2479  Somah Kamara              =  -1.67      378  |   -0.60 2106 |   -1.06 2605 |  -13.40 2478 |  Tennessee St.
2480  Eva Love                  =  -1.67      152  |   -1.19 2582 |   -0.48 2087 |   -4.39 1822 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Mason Borcherding         =  -1.67      134  |   -0.84 2326 |   -0.83 2408 |   -8.34 2156 |  Boise St.
2482  Jasmine Perry             =  -1.67      236  |   +0.09 1470 |   -1.76 2954 |  -12.53 2427 |  Loyola Chicago
2483  Carley Hamilton           =  -1.67      145  |   -0.28 1801 |   -1.39 2785 |  -20.69 2806 |  McNeese
2484  Evelyn Freeman            =  -1.67      176  |   -0.39 1923 |   -1.28 2732 |  -10.75 2315 |  Tennessee Tech
2485  Haya Abdel Aal            =  -1.67      122  |   -1.44 2723 |   -0.24 1831 |  -28.66 3038 |  Bellarmine
2486  Kate McGinnis             =  -1.67      169  |   +0.03 1523 |   -1.70 2929 |  -12.18 2407 |  Belmont
2487  Genesis Harris            =  -1.67      195  |   -2.18 3033 |   +0.51 1073 |  -15.18 2567 |  Tennessee St.
2488  Megan Campbell            =  -1.67      140  |   +0.44 1167 |   -2.11 3045 |  -13.42 2480 |  Wright St.
2489  Achol Agok                =  -1.68      322  |   -2.11 3017 |   +0.44 1138 |   -3.34 1735 |  UMass Lowell
2490  Olivia Smith              =  -1.68      308  |   -1.25 2621 |   -0.43 2039 |   -8.09 2128 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Saniah Tyler              =  -1.68      225  |   -1.79 2907 |   +0.11 1484 |  -14.42 2527 |  Lindenwood
2492  Hannah Moss               =  -1.68      179  |   -0.46 1994 |   -1.22 2697 |   -2.66 1680 |  Western Caro.
2493  Paula Acin                =  -1.68      144  |   -2.16 3029 |   +0.47 1101 |  -10.05 2273 |  FIU
2494  Juliana Aragon            =  -1.68      269  |   +0.55 1087 |   -2.23 3072 |   -6.40 1991 |  Cal St. Fullerton
2495  Deborah Orianegbena       =  -1.68      291  |   +0.07 1485 |   -1.76 2953 |  -15.19 2569 |  South Alabama
2496  Saoirse Smart             =  -1.68      113  |   -1.09 2510 |   -0.59 2188 |  -22.56 2894 |  Presbyterian
2497  Nyaluak Dak               =  -1.69      157  |   -0.84 2325 |   -0.85 2419 |  -15.23 2570 |  Omaha
2498  Cristina Jones            =  -1.70      322  |   -0.25 1780 |   -1.44 2814 |   -3.51 1754 |  Seattle U
2499  Susan Fahnbulleh          =  -1.70      226  |   -1.07 2497 |   -0.63 2238 |  -21.53 2845 |  Southeastern La.
2500  Kendall Mosley            =  -1.71       94  |   -1.06 2491 |   -0.64 2245 |  -12.96 2452 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Meegan Fahy               =  -1.71      266  |   -0.76 2254 |   -0.95 2510 |   -3.91 1784 |  Purdue Fort Wayne
2502  Missy Nuku                =  -1.71      221  |   -2.26 3059 |   +0.54 1041 |  -12.51 2426 |  Sacred Heart
2503  Feryal Defne Atli         =  -1.71      242  |   +0.17 1404 |   -1.89 2995 |   -9.39 2225 |  App State
2504  Kamrah Banks              =  -1.71      129  |   -1.50 2767 |   -0.21 1799 |  -23.56 2921 |  Penn St.
2505  Payton Rechlicz           =  -1.72      379  |   -0.70 2209 |   -1.01 2567 |   -7.94 2112 |  Milwaukee
2506  Makylah Moore             =  -1.72      289  |   -0.32 1851 |   -1.39 2783 |  -18.85 2728 |  UMES
2507  Anyra Wilson              =  -1.72      325  |   -1.16 2553 |   -0.56 2158 |   -4.58 1839 |  Nicholls
2508  Zoe Richardson            =  -1.72      129  |   -1.81 2923 |   +0.09 1496 |  -10.02 2269 |  USC Upstate
2509  Stephanie Utomi           =  -1.72      299  |   -1.46 2739 |   -0.26 1857 |   -5.28 1899 |  Detroit Mercy
2510  Audia Young               =  -1.72      100  |   -0.40 1941 |   -1.32 2752 |  -12.13 2405 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jordan Meulemans          =  -1.72      301  |   +0.01 1545 |   -1.74 2943 |   -5.31 1904 |  Marquette
2512  Julia Hall                =  -1.73      270  |   -0.45 1983 |   -1.28 2731 |   -8.62 2173 |  IU Indy
2513  Ashari Cassell            =  -1.73      164  |   -0.42 1956 |   -1.31 2747 |  -10.98 2328 |  Cal St. Fullerton
2514  Tuana Coskun              =  -1.73      293  |   -1.56 2796 |   -0.17 1750 |   -5.15 1883 |  East Carolina
2515  Chloe Donnell             =  -1.74      214  |   -0.73 2235 |   -1.00 2558 |  -22.81 2902 |  Northwestern St.
2516  Kateri Poole              =  -1.74      172  |   -0.98 2434 |   -0.76 2351 |   +3.74 1185 |  Arkansas
2517  Madeline Gibbs            =  -1.74      148  |   +0.05 1510 |   -1.78 2964 |   -5.12 1881 |  Eastern Wash.
2518  Kayla Stidham             =  -1.74      133  |   -1.23 2612 |   -0.51 2120 |   -6.56 2005 |  Bowling Green
2519  Ashanti Dias              =  -1.74      189  |   -0.67 2181 |   -1.07 2610 |  -21.02 2824 |  Long Beach St.
2520  Peyton Bradley            =  -1.74      247  |   -0.24 1767 |   -1.50 2839 |   -6.47 1998 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Maya Robinson             =  -1.74      103  |   -1.08 2505 |   -0.66 2257 |  -16.84 2644 |  Winthrop
2522  Carla Baguda              =  -1.75      130  |   -1.30 2652 |   -0.45 2058 |  -21.66 2852 |  Samford
2523  Dylan Swindle             =  -1.75      264  |   +0.21 1375 |   -1.96 3010 |   -7.43 2066 |  Cal St. Fullerton
2524  Pearson McVay             =  -1.75      114  |   -1.74 2880 |   -0.01 1602 |  -22.22 2880 |  Little Rock
2525  Liana Salamone            =  -1.75      326  |   -1.36 2679 |   -0.39 1993 |  -12.24 2409 |  Central Conn. St.
2526  Kailey Starks             =  -1.76      230  |   -0.56 2068 |   -1.20 2683 |   -9.10 2205 |  Western Mich.
2527  Sophie Alexander          =  -1.76      104  |   -1.86 2947 |   +0.10 1495 |   -9.94 2262 |  Bowling Green
2528  Lena Walz                 =  -1.76      308  |   -1.45 2728 |   -0.32 1920 |   -8.78 2182 |  Mercyhurst
2529  Samaria Taylor            =  -1.76       94  |   -1.40 2707 |   -0.36 1965 |  -29.26 3051 |  Morehead St.
2530  Aina Perez Mesquida       =  -1.76      198  |   -1.32 2664 |   -0.44 2053 |   -8.06 2122 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Lara Langermann           =  -1.77      388  |   -0.77 2264 |   -0.99 2552 |   -5.83 1941 |  UAlbany
2532  Mya Crawford              =  -1.77      282  |   -1.17 2565 |   -0.60 2190 |   -9.59 2243 |  Drake
2533  Zoie Lofton               =  -1.77       94  |   -1.28 2640 |   -0.49 2096 |  -28.26 3030 |  Stetson
2534  Leila Nunez               =  -1.77      342  |   -1.17 2564 |   -0.60 2194 |  -11.90 2392 |  LIU
2535  Karly Fischer             =  -1.77      213  |   -1.45 2734 |   -0.32 1927 |   -9.88 2259 |  Marist
2536  Maya Zilbershlag          =  -1.77      148  |   -1.03 2473 |   -0.74 2326 |   -1.52 1589 |  Purdue
2537  Rebecca Moors             =  -1.77      231  |   -0.35 1880 |   -1.43 2803 |  -11.23 2352 |  Hawaii
2538  Charlotte Adams-Lopez     =  -1.77      323  |   -0.31 1832 |   -1.47 2823 |   -6.35 1989 |  Brown
2539  Aeris Macon               =  -1.78      198  |   -0.91 2374 |   -0.87 2435 |  -20.22 2792 |  Grambling
2540  Paulina Reichenauer       =  -1.78      102  |   -1.26 2633 |   -0.52 2128 |  -18.86 2729 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Yonta Vaughn              =  -1.78      280  |   -0.41 1948 |   -1.37 2774 |  -29.05 3047 |  Morgan St.
2542  Hannah Richardson         =  -1.79      137  |   -0.39 1921 |   -1.40 2788 |  -19.45 2762 |  Lipscomb
2543  Charlotte Abraham         =  -1.79      344  |   -1.18 2572 |   -0.62 2218 |   -7.64 2084 |  Washington St.
2544  Tiauna King               =  -1.79      237  |   -0.87 2349 |   -0.92 2484 |  -10.47 2294 |  Troy
2545  Ophir Weintraub           =  -1.80      145  |   -1.82 2925 |   +0.02 1575 |  -25.04 2957 |  FDU
2546  Tyla Heard                =  -1.80      353  |   -1.16 2552 |   -0.64 2243 |  -11.07 2338 |  Akron
2547  Keiryn McGuff             =  -1.80       93  |   -0.99 2440 |   -0.81 2394 |   -6.28 1979 |  San Francisco
2548  Lana Korićanac            =  -1.80      144  |   -1.19 2581 |   -0.61 2212 |  -18.37 2710 |  Eastern Ill.
2549  Chloe Gannon              =  -1.80      183  |   -0.36 1898 |   -1.44 2812 |  -17.92 2692 |  Southern Ind.
2550  Olivia Young              =  -1.80      376  |   -1.55 2793 |   -0.25 1850 |   -5.69 1932 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Taniya Lawson             =  -1.81      240  |   -1.66 2847 |   -0.15 1730 |  -32.47 3093 |  Southern U.
2552  Page Greenburg            =  -1.81      168  |   -0.79 2282 |   -1.02 2569 |   -9.18 2212 |  Robert Morris
2553  Jana Nogues               =  -1.81      343  |   -1.39 2697 |   -0.42 2028 |  -11.37 2364 |  Valparaiso
2554  Marckalia Celestine       =  -1.81      145  |   -1.66 2849 |   -0.15 1733 |   -7.98 2117 |  North Ala.
2555  Elliott Jessup            =  -1.81      172  |   -1.16 2560 |   -0.65 2251 |  -14.63 2536 |  Alabama St.
2556  Kamryn McLaurin           =  -1.81      240  |   -1.76 2892 |   -0.06 1645 |  -18.92 2731 |  UTRGV
2557  Alexis Davis              =  -1.82      228  |   -1.32 2667 |   -0.49 2103 |  -17.58 2679 |  Norfolk St.
2558  Trista Whitney            =  -1.82       96  |   -0.27 1795 |   -1.55 2863 |  -23.29 2915 |  UMES
2559  Dru Carlton               =  -1.82      265  |   +1.06  735 |   -2.87 3148 |  -23.07 2907 |  Morgan St.
2560  Bailey Breen              =  -1.82      133  |   -1.27 2637 |   -0.55 2152 |  -21.36 2837 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Senoj Jones               =  -1.82      314  |   -1.65 2838 |   -0.18 1755 |  -16.13 2618 |  Little Rock
2562  Ava Lamonica              =  -1.83      378  |   -1.50 2768 |   -0.33 1933 |   -9.73 2252 |  Buffalo
2563  Kayla Lorenz              =  -1.83      221  |   -0.87 2347 |   -0.96 2518 |  -13.14 2467 |  San Jose St.
2564  Lexi Castator             =  -1.83      240  |   -0.42 1958 |   -1.41 2794 |   -3.72 1767 |  USC Upstate
2565  Claudia Crespo Sanchez    =  -1.84      161  |   -1.11 2530 |   -0.72 2312 |  -25.46 2969 |  Merrimack
2566  Dalanna Carter            =  -1.84      290  |   -0.41 1946 |   -1.44 2810 |   -8.64 2174 |  Old Dominion
2567  Kyra Taylor               =  -1.85      113  |   -1.96 2970 |   +0.11 1480 |  -15.99 2611 |  Winthrop
2568  Kaylin Jackson            =  -1.85      168  |   -1.72 2876 |   -0.13 1715 |   -4.12 1807 |  SMU
2569  Violet McNece             =  -1.85      273  |   -1.62 2830 |   -0.23 1820 |  -15.01 2558 |  Lindenwood
2570  Lily Espelet              =  -1.86      267  |   -0.85 2335 |   -1.01 2564 |  -14.69 2542 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Eszter Turi               =  -1.86      127  |   -0.84 2330 |   -1.02 2568 |  -28.94 3044 |  Saint Peter's
2572  MADDIE.PENNEY             =  -1.86      255  |   -0.87 2350 |   -1.00 2554 |  -15.62 2593 |  UT Martin
2573  Breayah Jefferson         =  -1.86      139  |   -0.89 2361 |   -0.97 2528 |  -22.35 2887 |  Morehead St.
2574  Asiah Baxter              =  -1.87      203  |   -1.26 2634 |   -0.61 2199 |   -9.47 2230 |  Ohio
2575  Maliyah Lofton            =  -1.87      238  |   -1.57 2805 |   -0.29 1896 |   -3.15 1726 |  Mercer
2576  Jameela James             =  -1.87      132  |   -1.10 2513 |   -0.77 2359 |   -9.14 2207 |  Saint Louis
2577  Avery Knapp               =  -1.87      126  |   -0.87 2352 |   -1.00 2560 |  -25.00 2956 |  Cal Poly
2578  NyAsia McKelvey           =  -1.88      261  |   -2.34 3078 |   +0.47 1111 |  -13.80 2497 |  Central Conn. St.
2579  Kensley Feltner           =  -1.88      372  |   -0.37 1906 |   -1.51 2845 |  -13.72 2492 |  Morehead St.
2580  Tylissa Henderson         =  -1.89      247  |   -0.55 2058 |   -1.34 2762 |  -19.86 2779 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Rachel Griffin            =  -1.89      158  |   -1.57 2807 |   -0.32 1921 |  -17.25 2665 |  Alabama St.
2582  Danijela Kujovic          =  -1.89      176  |   -0.57 2084 |   -1.32 2753 |  -21.38 2838 |  Long Beach St.
2583  Kaylee Ward               =  -1.89      181  |   -0.20 1730 |   -1.69 2923 |  -20.94 2820 |  Oral Roberts
2584  Janette Aarnio            =  -1.89      396  |   +0.50 1130 |   -2.39 3101 |  -16.98 2647 |  UTRGV
2585  Atreonia Garner           =  -1.89      110  |   -1.63 2834 |   -0.26 1862 |  -22.14 2872 |  Little Rock
2586  Olivia Austin             =  -1.90      245  |   -2.30 3067 |   +0.41 1179 |   -5.63 1926 |  Dartmouth
2587  Savannah Rowland          =  -1.90      158  |   -1.55 2789 |   -0.35 1955 |  -31.41 3079 |  Bellarmine
2588  Jada Bates                =  -1.90      256  |   -0.77 2265 |   -1.12 2636 |  -11.72 2384 |  N.C. A&T
2589  Katie Ledden              =  -1.90       95  |   -1.65 2843 |   -0.24 1842 |  -18.70 2720 |  Sacred Heart
2590  Riley Rismiller           =  -1.90      202  |   -0.77 2259 |   -1.14 2645 |  -18.80 2725 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  LeAire Nicks              =  -1.91      149  |   -1.69 2864 |   -0.22 1805 |  -21.61 2850 |  Norfolk St.
2592  Sophia Rampulla           =  -1.91      125  |   -0.76 2252 |   -1.15 2654 |  -15.85 2603 |  Milwaukee
2593  Alli Harness              =  -1.91      117  |   -1.52 2775 |   -0.39 1994 |  -13.78 2496 |  Western Mich.
2594  Jadyn Fife                =  -1.91      195  |   -0.65 2168 |   -1.26 2719 |  -11.55 2376 |  East Texas A&M
2595  Cassidy Gladney           =  -1.91      222  |   -0.92 2383 |   -0.99 2551 |  -17.48 2673 |  Jackson St.
2596  Ana Oliveira Dias         =  -1.91      241  |   -0.84 2333 |   -1.07 2609 |  -17.07 2655 |  Georgia St.
2597  Kamryn Grant              =  -1.91      205  |   -1.44 2726 |   -0.47 2083 |  -16.83 2643 |  Florida A&M
2598  Mydrea Moore              =  -1.92      253  |   -1.59 2812 |   -0.32 1932 |  -17.03 2651 |  CSU Bakersfield
2599  Cadence Dykstra           =  -1.92      277  |   -2.21 3041 |   +0.29 1299 |  -14.56 2533 |  Lindenwood
2600  Ana Zesati                =  -1.92      182  |   -0.79 2283 |   -1.13 2643 |  -10.75 2316 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Makayla Roberson          =  -1.92      289  |   -0.69 2200 |   -1.23 2706 |  -14.94 2554 |  Samford
2602  Sidney Smith              =  -1.92      164  |   -0.32 1852 |   -1.60 2889 |   -9.44 2228 |  Elon
2603  Taliah Martin             =  -1.93      111  |   -0.88 2354 |   -1.05 2593 |  -20.84 2814 |  Troy
2604  Graecyn Parahi            =  -1.93      216  |   -1.32 2665 |   -0.61 2208 |  -17.14 2660 |  UC Riverside
2605  Zoe Guice                 =  -1.93      240  |   -0.60 2099 |   -1.34 2759 |  -18.44 2714 |  Eastern Mich.
2606  Mikayla Parks             =  -1.93      268  |   -0.07 1613 |   -1.86 2989 |   +4.50 1117 |  Kansas St.
2607  Tove Caesar               =  -1.93      287  |   -0.25 1782 |   -1.68 2921 |  -18.03 2696 |  Houston Christian
2608  Acacia Hayes              =  -1.93      218  |   -1.58 2810 |   -0.35 1953 |  -22.48 2889 |  Utah St.
2609  Hayden Kaut               =  -1.94      117  |   +0.14 1429 |   -2.08 3036 |  -15.78 2598 |  Montana
2610  Taler Thornton            =  -1.94      229  |   -1.42 2719 |   -0.52 2129 |  -16.78 2641 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Yolanda Floyd             =  -1.95      235  |   -0.83 2316 |   -1.12 2635 |  -18.10 2702 |  Presbyterian
2612  Sarah Baker               =  -1.95      178  |   -1.34 2671 |   -0.61 2207 |   -9.91 2261 |  Youngstown St.
2613  Alma Rashelbach           =  -1.95      141  |   -2.37 3086 |   +0.41 1175 |  -27.60 3014 |  Northern Ky.
2614  Amber Furch               =  -1.96      159  |   -0.64 2142 |   -1.32 2751 |  -22.54 2892 |  Long Beach St.
2615  Alyssa Bowen              =  -1.96      143  |   -0.74 2236 |   -1.22 2699 |  -19.57 2766 |  Utah Tech
2616  Kendall Sneed             =  -1.96      276  |   -1.29 2645 |   -0.67 2267 |   -5.85 1945 |  East Carolina
2617  Kennedy Horton            =  -1.96      154  |   -0.95 2410 |   -1.01 2565 |  -21.59 2848 |  UT Martin
2618  Carla Subirats            =  -1.97      243  |   -2.20 3035 |   +0.23 1358 |   -7.77 2100 |  UMass Lowell
2619  Elle Snyder               =  -1.97      253  |   -2.23 3046 |   +0.26 1332 |  -12.19 2408 |  Quinnipiac
2620  Cece McNair               =  -1.98      182  |   -0.62 2120 |   -1.36 2770 |  -12.71 2441 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Arlisha Boston            =  -1.98       99  |   -1.25 2620 |   -0.73 2323 |  -18.33 2709 |  Hampton
2622  Avery Simmons             =  -1.98      122  |   -0.67 2187 |   -1.30 2745 |  -14.17 2514 |  Loyola Maryland
2623  Molly Joyce               =  -1.98      318  |   -1.48 2753 |   -0.50 2109 |   -0.55 1512 |  South Dakota
2624  Emily VanTimmeren         =  -1.98      164  |   -1.13 2538 |   -0.85 2418 |  -13.07 2462 |  Western Mich.
2625  Irene Asensio Mañosa      =  -1.98      153  |   -1.10 2517 |   -0.88 2450 |  -12.59 2431 |  Ohio
2626  Kelsey Langston           =  -1.99      230  |   -2.24 3047 |   +0.25 1346 |  -11.69 2383 |  Cornell
2627  Kylie Morris              =  -1.99      162  |   -0.73 2233 |   -1.25 2718 |  -16.52 2628 |  LIU
2628  Jayden Terry              =  -1.99      279  |   +0.63 1020 |   -2.62 3130 |  -15.93 2608 |  Wright St.
2629  Reneyia Pickering         =  -1.99      223  |   -0.57 2076 |   -1.43 2804 |  -11.20 2350 |  Lafayette
2630  Rayne Durant              =  -2.00      274  |   -1.29 2648 |   -0.70 2294 |   -7.72 2093 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Morane Dossou             =  -2.00      225  |   +0.08 1484 |   -2.07 3033 |   -6.76 2025 |  UT Arlington
2632  Nalah Smith               =  -2.00      189  |   -1.74 2883 |   -0.26 1856 |  -12.06 2400 |  Brown
2633  Lexi Salazar              =  -2.00      221  |   -0.41 1949 |   -1.59 2888 |  -11.45 2368 |  American
2634  Jayden Sonnenberg         =  -2.01       93  |   -0.92 2385 |   -1.08 2616 |  -23.67 2924 |  North Dakota
2635  Da'Naya Ross              =  -2.01      351  |   +0.19 1390 |   -2.20 3066 |  -20.06 2788 |  Grambling
2636  Maggie Hartwig            =  -2.01       92  |   -0.85 2334 |   -1.16 2663 |  -19.27 2746 |  South Dakota St.
2637  Kambili Nelson            =  -2.01      155  |   -1.19 2584 |   -0.83 2407 |  -23.82 2928 |  Mississippi Val.
2638  Nandinkhusel Nyamjav      =  -2.01      294  |   +0.13 1439 |   -2.15 3054 |  -14.85 2547 |  Tennessee St.
2639  Riley Talbert             =  -2.02      283  |   -0.38 1914 |   -1.64 2904 |  -14.02 2506 |  Kennesaw St.
2640  Jawelle Daquin            =  -2.02      155  |   -1.84 2937 |   -0.18 1758 |  -27.37 3006 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Gia Powell                =  -2.02      284  |   -1.29 2646 |   -0.73 2315 |   -7.72 2092 |  Brown
2642  Mikaylah Manley           =  -2.02      130  |   -0.86 2341 |   -1.16 2662 |  -13.93 2500 |  Louisiana
2643  McKenna Hoyt              =  -2.02       96  |   -0.82 2304 |   -1.20 2689 |  -21.45 2841 |  Longwood
2644  Raegan Starks             =  -2.02      268  |   -0.97 2428 |   -1.05 2594 |  -13.09 2464 |  Tennessee St.
2645  Jizelle James             =  -2.03      146  |   -2.06 3004 |   +0.04 1557 |  -16.45 2626 |  Norfolk St.
2646  Skyla Mastronardi         =  -2.03      127  |   -1.17 2566 |   -0.85 2425 |  -10.02 2270 |  William & Mary
2647  Jayleen Jones             =  -2.03      261  |   -0.60 2101 |   -1.43 2806 |  -21.13 2826 |  Coppin St.
2648  Ciona Wells               =  -2.03      199  |   -1.80 2914 |   -0.23 1821 |  -15.42 2582 |  North Dakota
2649  Meioshe Mason             =  -2.03      199  |   -0.78 2271 |   -1.25 2714 |  -19.30 2751 |  Eastern Ill.
2650  Olivia Poulivaati         =  -2.03      265  |   -0.47 2000 |   -1.56 2872 |  -13.25 2473 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Ava Miller                =  -2.03      120  |   -2.45 3100 |   +0.41 1174 |   -8.36 2157 |  South Dakota
2652  Katie Criswell            =  -2.04      218  |   -1.16 2555 |   -0.88 2443 |  -12.99 2457 |  Belmont
2653  Ashantay Noble            =  -2.04      193  |   -2.25 3056 |   +0.22 1373 |  -17.47 2672 |  Queens (NC)
2654  Laryn Scott               =  -2.04      235  |   -1.15 2549 |   -0.89 2456 |   -6.09 1964 |  Nicholls
2655  Riley Stoker              =  -2.06      113  |   -0.42 1960 |   -1.63 2897 |  -12.84 2448 |  App State
2656  Karen Nimo                =  -2.06      311  |   -1.30 2649 |   -0.76 2356 |  -20.78 2811 |  Coppin St.
2657  Evelini Smith             =  -2.06      151  |   +0.05 1502 |   -2.11 3046 |   -8.21 2140 |  Oregon St.
2658  Londyn Walker             =  -2.07      252  |   -1.83 2933 |   -0.23 1826 |  -14.28 2518 |  Alabama St.
2659  Draya Wacker              =  -2.07      111  |   -0.36 1896 |   -1.71 2931 |  -11.57 2378 |  Weber St.
2660  Dalayja Hurt-Floyd        =  -2.07      186  |   -2.00 2981 |   -0.07 1661 |  -36.55 3129 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Ndeye Sokhna Konteye      =  -2.07       96  |   -1.57 2803 |   -0.50 2110 |  -17.72 2684 |  Bethune-Cookman
2662  Comari Mitchell           =  -2.07      149  |   -2.39 3089 |   +0.31 1270 |   -9.39 2227 |  Hofstra
2663  Kyra Webb                 =  -2.07      152  |   -1.82 2924 |   -0.26 1853 |  -12.40 2416 |  Hawaii
2664  McKayla Miller            =  -2.08      327  |   -1.22 2607 |   -0.86 2430 |  -14.68 2540 |  Lipscomb
2665  Adriana Blazquez          =  -2.08      271  |   -0.85 2338 |   -1.23 2707 |  -10.55 2300 |  SIUE
2666  Brooke Paquette           =  -2.08      277  |   -1.46 2738 |   -0.62 2226 |  -22.19 2878 |  Stonehill
2667  Dekyra Mitchell           =  -2.09      129  |   -0.84 2324 |   -1.25 2716 |  -35.05 3116 |  Alcorn
2668  Ashley Childers           =  -2.09      175  |   -0.97 2419 |   -1.13 2641 |  -11.07 2336 |  Cornell
2669  Jarius Powers             =  -2.09      227  |   -1.79 2909 |   -0.30 1903 |  -15.56 2588 |  Lindenwood
2670  Ava Stoller               =  -2.09      410  |   -1.48 2756 |   -0.61 2203 |  -17.43 2671 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kristen Johnson           =  -2.10      183  |   -0.91 2375 |   -1.19 2678 |  -18.77 2724 |  Florida A&M
2672  Gianna Nichols            =  -2.10      311  |   -0.53 2045 |   -1.57 2877 |  -19.31 2754 |  Le Moyne
2673  Abby Eller                =  -2.10      119  |   -1.69 2863 |   -0.42 2022 |  -21.45 2839 |  Wofford
2674  Fleur Gamal               =  -2.10      195  |   -1.53 2780 |   -0.58 2173 |  -15.02 2560 |  Colgate
2675  Hannah Fields             =  -2.11      292  |   -1.46 2737 |   -0.65 2250 |  -19.31 2755 |  Houston Christian
2676  Jesstynie Scott           =  -2.11      246  |   -1.32 2661 |   -0.80 2372 |  -12.96 2453 |  Longwood
2677  Maddie Kiper              =  -2.12      105  |   -2.24 3048 |   +0.12 1464 |  -24.26 2937 |  Kent St.
2678  Kenedie Haruna            =  -2.12      196  |   -1.42 2717 |   -0.70 2296 |  -19.72 2773 |  Niagara
2679  Anistan Leu               =  -2.12      186  |   -1.55 2792 |   -0.57 2170 |  -15.79 2599 |  Omaha
2680  Maddie Vejsicky           =  -2.13      242  |   -0.75 2245 |   -1.38 2779 |  -14.42 2526 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Olivia Johnson            =  -2.13      150  |   -2.38 3088 |   +0.25 1343 |  -18.75 2721 |  UNC Asheville
2682  Angie Smith               =  -2.13      226  |   -1.83 2932 |   -0.30 1899 |  -15.41 2581 |  Oakland
2683  Kylani Rookstool          =  -2.13      404  |   +0.19 1392 |   -2.32 3088 |  -16.63 2636 |  Utah St.
2684  Ava Black                 =  -2.14      316  |   -1.01 2453 |   -1.13 2644 |  -17.51 2674 |  Penn St.
2685  Savannah Stoker           =  -2.14      284  |   +0.75  942 |   -2.89 3150 |  -16.04 2614 |  Utah Tech
2686  Simone Lewis              =  -2.14      137  |   -1.39 2698 |   -0.75 2340 |  -14.92 2550 |  Holy Cross
2687  Adlee Blacklock           =  -2.14      321  |   -0.72 2229 |   -1.42 2800 |  -12.63 2437 |  San Jose St.
2688  Elise Jaeger              =  -2.14      268  |   -0.60 2103 |   -1.55 2859 |  -19.61 2767 |  UNI
2689  Aaliyah Grant             =  -2.15      252  |   -1.79 2911 |   -0.36 1958 |  -25.71 2972 |  N.C. Central
2690  Kaliya Perry              =  -2.15      266  |   -0.86 2343 |   -1.30 2736 |  -20.93 2819 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Mya Alston                =  -2.16      162  |   -0.57 2085 |   -1.58 2886 |  -15.70 2594 |  Quinnipiac
2692  Jesslynn Jalomo           =  -2.17      173  |   -1.13 2536 |   -1.04 2587 |  -17.12 2658 |  UTRGV
2693  Maddy Rendall             =  -2.17       97  |   -0.14 1672 |   -2.03 3026 |  -17.39 2669 |  West Florida
2694  Aniya Finger              =  -2.17       93  |   -1.32 2663 |   -0.85 2420 |  -17.24 2664 |  Troy
2695  Aaliyah Gayles            =  -2.17      295  |   -0.41 1951 |   -1.76 2956 |  -20.27 2795 |  Utah St.
2696  Kristen Kelly             =  -2.17      312  |   -1.57 2804 |   -0.60 2198 |  -19.30 2752 |  Merrimack
2697  Celina Vilcinskas         =  -2.18      188  |   -2.06 3003 |   -0.12 1699 |  -24.84 2954 |  Charleston So.
2698  Laura Martinez            =  -2.18      236  |   -0.25 1783 |   -1.93 3005 |  -17.97 2694 |  McNeese
2699  Ana Conde                 =  -2.18      181  |   -1.21 2601 |   -0.97 2530 |  -20.50 2802 |  Denver
2700  Nicole Willardson         =  -2.19      236  |   -0.98 2435 |   -1.21 2691 |   -7.36 2061 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kyera Thornsbury          =  -2.19      275  |   -0.33 1857 |   -1.86 2990 |  -12.40 2417 |  Jacksonville St.
2702  Jessica Woods             =  -2.19      350  |   -1.02 2465 |   -1.17 2664 |  -17.32 2666 |  Campbell
2703  Voldie Basana             =  -2.19      143  |   -1.92 2963 |   -0.27 1868 |  -15.50 2585 |  Providence
2704  Kayla Solomon             =  -2.19      325  |   -1.81 2918 |   -0.38 1985 |   -4.84 1860 |  UMass Lowell
2705  Hana Predojevic           =  -2.20      310  |   +0.22 1361 |   -2.42 3104 |  -18.53 2716 |  Campbell
2706  Regan Juenemann           =  -2.20       94  |   -1.64 2835 |   -0.57 2161 |  -23.11 2911 |  Omaha
2707  Imani Warren              =  -2.21      266  |   -1.80 2912 |   -0.41 2012 |   -4.02 1792 |  UTEP
2708  Chasity Wilson            =  -2.21      191  |   -1.39 2696 |   -0.82 2404 |  -25.14 2961 |  UMES
2709  Anna Rodgers              =  -2.21      250  |   -1.94 2965 |   -0.27 1876 |  -24.70 2951 |  Bellarmine
2710  Persais Williams          =  -2.22      182  |   -1.48 2749 |   -0.74 2334 |  -20.46 2800 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Olivia Smith              =  -2.22      358  |   -0.69 2201 |   -1.53 2853 |  -15.76 2595 |  UT Martin
2712  Janavia Gage              =  -2.22      133  |   -1.95 2967 |   -0.27 1874 |  -11.42 2367 |  Charlotte
2713  Jaida Cameron             =  -2.22      181  |   -1.00 2445 |   -1.23 2701 |  -22.63 2895 |  UMES
2714  Mariah Reed-Jones         =  -2.23      223  |   -1.55 2795 |   -0.67 2270 |  -24.25 2936 |  Mississippi Val.
2715  Alia Cordone              =  -2.23      101  |   -2.08 3007 |   -0.15 1731 |  -10.21 2281 |  New Hampshire
2716  Madisyn Moore-Nicholson   =  -2.23      158  |   -1.30 2655 |   -0.93 2487 |  -15.10 2565 |  American
2717  Hailey Smith              =  -2.24      218  |   -1.43 2721 |   -0.81 2393 |  -13.76 2495 |  IU Indy
2718  Maya Summerville          =  -2.25      128  |   -1.76 2893 |   -0.49 2091 |  -13.43 2482 |  Northeastern
2719  Emilie Sorensen           =  -2.25      316  |   -1.36 2680 |   -0.89 2458 |   -8.77 2180 |  NIU
2720  Jakyra Jackson            =  -2.25      244  |   -0.58 2088 |   -1.67 2914 |  -21.61 2849 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Paris Bass                =  -2.25      125  |   -2.01 2986 |   -0.24 1840 |  -24.58 2944 |  Chicago St.
2722  Simran Williams           =  -2.25      108  |   -1.74 2881 |   -0.51 2122 |  -37.43 3139 |  Morgan St.
2723  Kiara Williams            =  -2.25      215  |   -1.29 2644 |   -0.96 2515 |  -14.09 2511 |  La Salle
2724  Laura Frances Willis      =  -2.25      212  |   -1.85 2942 |   -0.40 2002 |  -17.11 2657 |  A&M-Corpus Christi
2725  Kimora Fagan              =  -2.26      118  |   -0.56 2069 |   -1.70 2926 |  -18.06 2697 |  Kansas City
2726  Gemma Wichmann            =  -2.26      208  |   -1.65 2844 |   -0.61 2200 |  -14.71 2543 |  Loyola Chicago
2727  Ne'vaeh Buntley           =  -2.26      233  |   -0.64 2136 |   -1.63 2895 |  -17.53 2676 |  Jackson St.
2728  Ane Valle                 =  -2.26      284  |   -1.88 2951 |   -0.38 1981 |  -12.08 2402 |  FDU
2729  Miracle Akpotayobo        =  -2.26       92  |   -1.48 2752 |   -0.78 2365 |  -31.79 3087 |  Alabama A&M
2730  Azjah Reeves              =  -2.27      212  |   -1.06 2485 |   -1.21 2693 |  -20.39 2797 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Summer Henderson          =  -2.27      102  |   -1.85 2943 |   -0.42 2021 |  -21.66 2853 |  Winthrop
2732  Dresha Moore              =  -2.27      291  |   -1.11 2527 |   -1.16 2658 |  -17.82 2689 |  CSU Bakersfield
2733  Jayda Maves               =  -2.27      261  |   -1.80 2913 |   -0.47 2080 |  -14.67 2539 |  North Dakota
2734  Brenna Rucker             =  -2.27      295  |   -1.65 2842 |   -0.62 2222 |  -16.32 2622 |  Lindenwood
2735  Laura Vera Ramirez        =  -2.27      321  |   -1.56 2799 |   -0.71 2307 |   -9.69 2250 |  New Haven
2736  Lakresha Edwards          =  -2.27      357  |   -1.40 2705 |   -0.88 2442 |   -1.59 1602 |  Fordham
2737  Venla Ulander             =  -2.27      186  |   -1.66 2848 |   -0.61 2216 |  -15.10 2564 |  North Ala.
2738  Mariah Hardy              =  -2.27      154  |   -1.60 2814 |   -0.68 2274 |  -10.83 2318 |  Bucknell
2739  Arissa Jenkins            =  -2.28       97  |   -1.02 2462 |   -1.26 2721 |  -22.14 2873 |  Kennesaw St.
2740  Teresa Kiewiet            =  -2.28      170  |   -1.67 2854 |   -0.60 2197 |  -15.18 2568 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Madison Watts             =  -2.28      236  |   -1.30 2653 |   -0.98 2541 |  -25.36 2966 |  Northern Ariz.
2742  Chazlyn Dettor            =  -2.29      214  |   -0.91 2376 |   -1.37 2776 |  -19.90 2780 |  UTRGV
2743  Layke Fields              =  -2.29      150  |   -2.51 3112 |   +0.23 1365 |  -12.46 2421 |  Mercyhurst
2744  Stella Sgro               =  -2.29      128  |   -1.89 2953 |   -0.40 1998 |  -33.41 3103 |  Wagner
2745  Kendra Kitchen            =  -2.30       93  |   -1.24 2617 |   -1.06 2602 |  -19.72 2772 |  Utah Valley
2746  ALEX.CROUSE               =  -2.30      218  |   -0.89 2359 |   -1.41 2792 |  -12.41 2418 |  SFA
2747  Anise Geiger              =  -2.30      167  |   +0.13 1438 |   -2.43 3106 |  -34.05 3108 |  Delaware St.
2748  Charlese McClendon        =  -2.30      212  |   -1.67 2853 |   -0.63 2235 |  -16.00 2613 |  Alabama St.
2749  Kailee Beaudion-Foliaki   =  -2.30      201  |   -0.28 1802 |   -2.03 3027 |   -8.10 2129 |  Northeastern
2750  Cristen Carter            =  -2.31      229  |   -1.82 2927 |   -0.49 2098 |  -22.05 2869 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Paris Locke               =  -2.31      268  |   -1.51 2773 |   -0.80 2375 |  -11.47 2369 |  N.C. A&T
2752  Madison Butcher           =  -2.31      116  |   -1.36 2682 |   -0.95 2511 |  -29.80 3060 |  Cal Poly
2753  Laia Monclova             =  -2.32      385  |   -1.36 2681 |   -0.96 2513 |  -15.85 2604 |  Denver
2754  Julia Webster             =  -2.32      206  |   -1.44 2725 |   -0.88 2446 |  -25.70 2971 |  Stonehill
2755  Molly Corcoran            =  -2.32      105  |   -0.58 2089 |   -1.74 2947 |  -20.04 2787 |  Colgate
2756  Jade Hamilton-Gill        =  -2.32      160  |   -1.05 2482 |   -1.28 2729 |  -30.08 3065 |  Chicago St.
2757  Natiah Nelson             =  -2.33      233  |   -1.51 2772 |   -0.82 2399 |   -7.95 2113 |  Toledo
2758  Kailani Lindsey           =  -2.33      197  |   -1.31 2656 |   -1.03 2580 |   -7.50 2072 |  Eastern Ky.
2759  Jailyn Williams           =  -2.34      288  |   -1.76 2891 |   -0.58 2176 |   -3.24 1732 |  Ga. Southern
2760  Ysabella Von Seipler      =  -2.34      148  |   -0.83 2313 |   -1.51 2847 |  -28.65 3037 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Liz Udeze                 =  -2.34      138  |   -0.11 1642 |   -2.23 3071 |  -17.34 2667 |  Hawaii
2762  Candela Garcia-Escribano  =  -2.34      329  |   -2.72 3127 |   +0.38 1200 |  -18.14 2704 |  Stetson
2763  Iriona Gravley            =  -2.34      157  |   -0.94 2398 |   -1.40 2789 |  -24.68 2949 |  FDU
2764  Sumer Lee                 =  -2.35      199  |   -1.19 2587 |   -1.15 2655 |  -22.18 2877 |  Cal Poly
2765  Braelynn Barnett          =  -2.35      125  |   -1.41 2710 |   -0.94 2501 |  -11.06 2334 |  San Diego
2766  Tanavia Turpin            =  -2.35      303  |   -2.01 2987 |   -0.34 1943 |  -11.78 2387 |  New Haven
2767  Kailani Merrell           =  -2.35      130  |   -1.55 2794 |   -0.80 2373 |  -10.44 2292 |  George Mason
2768  Gracie Kelsey             =  -2.35      204  |   -0.03 1587 |   -2.32 3086 |  -12.95 2451 |  New Mexico
2769  Peyton Wohlford           =  -2.36      140  |   -1.49 2758 |   -0.87 2437 |  -19.26 2745 |  Wyoming
2770  Madison Johnson           =  -2.36      231  |   -2.33 3073 |   -0.03 1620 |  -20.79 2812 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Oliwia Pelka              =  -2.37      268  |   -0.65 2158 |   -1.72 2935 |  -15.49 2584 |  Eastern Mich.
2772  Lily Deng Lual            =  -2.37      104  |   -1.92 2959 |   -0.45 2064 |  -36.57 3130 |  Niagara
2773  Tahjae Hawes              =  -2.37      141  |   -0.76 2257 |   -1.61 2890 |  -13.24 2472 |  Bethune-Cookman
2774  Kyleigh Brown             =  -2.37      326  |   -0.45 1979 |   -1.93 3003 |  -17.14 2661 |  Portland St.
2775  Naiya Carney              =  -2.37      200  |   -2.90 3142 |   +0.52 1064 |  -19.18 2744 |  A&M-Corpus Christi
2776  Claire Gregwer            =  -2.38      358  |   -0.87 2348 |   -1.51 2842 |   -4.92 1869 |  Purdue Fort Wayne
2777  Suzane Wembandjonga       =  -2.38       92  |   -1.46 2743 |   -0.91 2477 |  -26.03 2985 |  Canisius
2778  Nevaeh Dickman            =  -2.39      441  |   -1.35 2673 |   -1.04 2590 |  -17.59 2680 |  Eastern Ill.
2779  Savannah Davis            =  -2.39      378  |   -0.12 1646 |   -2.27 3079 |   -6.41 1994 |  Tennessee Tech
2780  Yasmine Djibril           =  -2.39      269  |   -1.57 2801 |   -0.83 2406 |  -12.60 2432 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kayla Hopson              =  -2.39      260  |   -0.66 2171 |   -1.74 2945 |  -13.93 2502 |  Quinnipiac
2782  Kayla Lindsey             =  -2.40      244  |   -2.00 2982 |   -0.40 2008 |  -13.29 2474 |  ULM
2783  Haylie Adamski            =  -2.40      272  |   -1.76 2895 |   -0.64 2240 |  -11.96 2396 |  Lafayette
2784  Hedda Hakanson            =  -2.40      135  |   -1.42 2718 |   -0.98 2544 |  -11.08 2339 |  UMass Lowell
2785  Amaris Timmons            =  -2.41      107  |   -1.47 2745 |   -0.94 2492 |  -15.54 2586 |  Purdue Fort Wayne
2786  Alexa Washington          =  -2.41      227  |   -1.57 2806 |   -0.83 2411 |   -9.56 2236 |  North Florida
2787  Sophie Buzzard            =  -2.41      237  |   -1.21 2602 |   -1.20 2685 |   -5.22 1892 |  Seattle U
2788  Payton Dunbar             =  -2.41      214  |   -0.62 2119 |   -1.80 2968 |  -11.87 2389 |  Providence
2789  Haley Poser               =  -2.41      251  |   -1.23 2610 |   -1.19 2677 |  -12.09 2403 |  Lafayette
2790  Kate Donovan              =  -2.41      216  |   -1.48 2750 |   -0.94 2493 |   -4.07 1799 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kamryn Wilson             =  -2.42      280  |   -1.19 2585 |   -1.23 2705 |   -9.17 2211 |  Lamar University
2792  Kaitlyn Adams             =  -2.42      258  |   -1.47 2748 |   -0.95 2505 |  -34.09 3110 |  Texas Southern
2793  Ryan Davis                =  -2.42      174  |   -1.27 2636 |   -1.15 2651 |  -19.12 2741 |  Queens (NC)
2794  Kyla Hayes                =  -2.42      229  |   -0.38 1916 |   -2.04 3029 |   -5.22 1890 |  St. Bonaventure
2795  Erin Maguire              =  -2.43      204  |   -0.65 2164 |   -1.78 2961 |  -23.17 2913 |  UTRGV
2796  Lily Esparza              =  -2.43      128  |   -1.49 2761 |   -0.94 2503 |  -26.27 2991 |  Denver
2797  Mia Jordan                =  -2.44      179  |   -1.81 2922 |   -0.63 2230 |  -14.26 2517 |  Fla. Atlantic
2798  Amarah Streiff            =  -2.44      225  |   -0.93 2392 |   -1.51 2843 |  -14.31 2520 |  Colgate
2799  Lilly Amor                =  -2.45      279  |   +0.54 1097 |   -2.99 3154 |   -5.16 1884 |  San Diego
2800  Shayla Cordis             =  -2.45      139  |   -1.13 2533 |   -1.32 2754 |  -28.45 3033 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Yasmeen Brightwell        =  -2.45      123  |   -1.25 2624 |   -1.20 2688 |  -26.78 3000 |  Presbyterian
2802  Peyton Olufson            =  -2.46      116  |   -0.76 2251 |   -1.70 2928 |  -10.35 2289 |  Saint Louis
2803  Jordyn Coleman            =  -2.47      119  |   -1.41 2712 |   -1.06 2600 |  -20.49 2801 |  Delaware
2804  Sara Menendez             =  -2.47      117  |   -0.93 2389 |   -1.54 2857 |  -25.16 2963 |  Gardner-Webb
2805  Lauren Hillesheim         =  -2.47       96  |   -0.38 1915 |   -2.10 3039 |  -25.72 2973 |  North Dakota
2806  Lila Posthuma             =  -2.48      228  |   -0.75 2243 |   -1.73 2938 |   -8.57 2168 |  Bradley
2807  Dylande Innocent          =  -2.48      129  |   -0.62 2122 |   -1.86 2985 |  -25.44 2968 |  Presbyterian
2808  Taylor Donaldson          =  -2.48      241  |   -1.21 2597 |   -1.27 2727 |  -16.63 2634 |  Wyoming
2809  Myla Benton               =  -2.48      138  |   -0.97 2424 |   -1.51 2846 |  -11.54 2375 |  Temple
2810  Mireia Mustaros           =  -2.49      297  |   -1.46 2742 |   -1.02 2576 |  -21.45 2840 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Kylah Silver              =  -2.49      222  |   -1.96 2968 |   -0.53 2134 |   -9.96 2264 |  Providence
2812  Keanna Coburn             =  -2.49      160  |   -1.45 2731 |   -1.04 2589 |  -26.08 2986 |  Mississippi Val.
2813  Sydney Pettis             =  -2.49      109  |   -1.69 2867 |   -0.80 2376 |  -42.82 3160 |  Texas Southern
2814  Hannah Smith              =  -2.49      304  |   -0.48 2007 |   -2.02 3022 |  -13.90 2499 |  Troy
2815  Lanae Riley               =  -2.50      289  |   -0.38 1913 |   -2.12 3049 |  -17.07 2654 |  Morehead St.
2816  Kyori Lloyd               =  -2.50      123  |   -1.75 2888 |   -0.75 2338 |  -24.60 2945 |  UC Riverside
2817  Tyra Taylor               =  -2.51      239  |   -1.21 2594 |   -1.30 2744 |  -21.92 2864 |  Ark.-Pine Bluff
2818  Nyodie Guerard            =  -2.52      294  |   -2.52 3114 |   +0.01 1587 |  -26.54 2994 |  Mount St. Mary's
2819  Emmanuelle Broude         =  -2.52      153  |   -1.41 2713 |   -1.11 2628 |  -21.09 2825 |  Wofford
2820  Summer Faleafa            =  -2.52      238  |   -1.97 2972 |   -0.55 2155 |  -11.53 2374 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Hillary Offing            =  -2.53      170  |   -1.10 2516 |   -1.43 2805 |  -16.82 2642 |  Valparaiso
2822  Arene Iyekekpolor         =  -2.53      136  |   -1.21 2604 |   -1.32 2749 |  -36.18 3126 |  Alcorn
2823  Simone Pugh-Greaves       =  -2.54      100  |   -2.33 3074 |   -0.21 1797 |  -24.61 2946 |  New Haven
2824  Teniesha Clarke           =  -2.55      219  |   -1.06 2493 |   -1.48 2828 |  -15.32 2576 |  Akron
2825  London Harris             =  -2.55      167  |   -1.49 2765 |   -1.05 2595 |  -17.64 2681 |  North Dakota
2826  Taylor Swanson            =  -2.55      196  |   -2.32 3072 |   -0.23 1823 |  -20.31 2796 |  UC Riverside
2827  Ashley Buragas            =  -2.55      267  |   -1.37 2685 |   -1.18 2673 |  -20.73 2807 |  Le Moyne
2828  Danyelle London           =  -2.55      106  |   -1.81 2915 |   -0.74 2332 |   -8.06 2121 |  UIC
2829  Giselle Dogan             =  -2.55      132  |   -1.06 2492 |   -1.49 2831 |  -19.34 2758 |  SIUE
2830  Summer Davis              =  -2.56      289  |   -1.75 2889 |   -0.80 2383 |  -23.80 2927 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Ana Milanovic             =  -2.57      138  |   -1.81 2921 |   -0.75 2347 |  -11.07 2337 |  LMU (CA)
2832  Frode Flos van der Schans =  -2.57      116  |   -2.18 3032 |   -0.39 1987 |  -19.61 2768 |  FIU
2833  Delora Pricop             =  -2.57      104  |   -0.77 2260 |   -1.80 2969 |  -36.68 3134 |  Northwestern St.
2834  Teagan Colvin             =  -2.57      319  |   -1.37 2689 |   -1.20 2687 |  -18.08 2699 |  Portland St.
2835  Victoria Baker            =  -2.58      379  |   -0.89 2358 |   -1.69 2925 |  -16.23 2621 |  Denver
2836  Alexa Hocevar             =  -2.58      300  |   -0.74 2241 |   -1.84 2979 |   -5.71 1935 |  Cleveland St.
2837  Kailee Bransford          =  -2.60      169  |   -1.69 2865 |   -0.91 2475 |  -19.32 2756 |  Akron
2838  Avary Brewer              =  -2.60      116  |   -1.85 2944 |   -0.75 2345 |  -27.91 3021 |  Samford
2839  Yazmin Edwards            =  -2.61      163  |   -2.35 3081 |   -0.26 1854 |  -12.32 2412 |  UMass Lowell
2840  Paige Lofing              =  -2.61      213  |   -0.65 2161 |   -1.96 3012 |  -16.17 2619 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Peyton Dincher            =  -2.62      101  |   -1.71 2873 |   -0.91 2474 |  -35.88 3122 |  Le Moyne
2842  Aliyah Collins            =  -2.62      341  |   -0.80 2291 |   -1.82 2976 |  -20.08 2789 |  Southeastern La.
2843  Leah Middleton            =  -2.62      375  |   -0.93 2387 |   -1.69 2924 |   -9.16 2208 |  NIU
2844  Lea Nadolny               =  -2.62      256  |   -2.42 3096 |   -0.20 1789 |  -13.42 2481 |  ULM
2845  Niveya Henley             =  -2.62      202  |   -0.30 1831 |   -2.32 3087 |  -19.63 2770 |  Saint Mary's (CA)
2846  Yasmyn Palmer             =  -2.63      252  |   -1.17 2562 |   -1.46 2817 |  -21.46 2842 |  Ark.-Pine Bluff
2847  ADENA.WEBSTER             =  -2.63      481  |   -1.49 2760 |   -1.14 2647 |  -12.55 2429 |  South Carolina St.
2848  Maria Kealy               =  -2.63      197  |   -0.28 1803 |   -2.35 3094 |  -15.81 2600 |  Quinnipiac
2849  Johari Hall               =  -2.63      127  |   -0.95 2407 |   -1.68 2917 |  -20.60 2804 |  Lafayette
2850  Kendal Moxey              =  -2.63      274  |   -0.91 2371 |   -1.72 2936 |  -21.86 2860 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Ruzgar Christina Boyle    =  -2.63      125  |   -2.11 3016 |   -0.52 2127 |  -15.40 2580 |  Manhattan
2852  Safiyah Sugapong          =  -2.63      101  |   -1.90 2955 |   -0.73 2319 |  -27.94 3022 |  Denver
2853  Sydney Piekny             =  -2.63      231  |   -0.84 2331 |   -1.79 2965 |  -17.13 2659 |  North Dakota
2854  Dasia Hyams               =  -2.64      355  |   -1.01 2451 |   -1.64 2899 |  -18.41 2713 |  Houston Christian
2855  Carlota Rey Martinez      =  -2.64      108  |   -2.09 3010 |   -0.55 2150 |  -15.61 2591 |  Bradley
2856  Lauren Walker             =  -2.65      134  |   -1.18 2577 |   -1.47 2825 |  -25.16 2962 |  UNI
2857  Ava Thomas                =  -2.65      209  |   -0.80 2286 |   -1.86 2986 |  -15.60 2590 |  Quinnipiac
2858  Rylan Buschell            =  -2.66      224  |   -2.40 3092 |   -0.26 1851 |  -27.43 3009 |  Central Mich.
2859  Lina Fimbo                =  -2.68      277  |   -1.41 2711 |   -1.27 2726 |  -22.05 2868 |  UTRGV
2860  Amber Howard              =  -2.68      231  |   -1.18 2569 |   -1.51 2844 |  -21.88 2861 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Allia von Schlegell       =  -2.69      348  |   -0.98 2429 |   -1.71 2932 |  -12.54 2428 |  Valparaiso
2862  Sol Depetris              =  -2.70      172  |   -0.24 1771 |   -2.45 3112 |  -14.00 2505 |  Bowling Green
2863  Tre'Miyah Berry           =  -2.70      174  |   -1.47 2746 |   -1.23 2703 |  -21.50 2844 |  UNC Asheville
2864  Kailey Kalet              =  -2.70      194  |   -0.95 2403 |   -1.75 2951 |  -11.91 2393 |  Loyola Maryland
2865  Claudia Marina Gonzalez   =  -2.70      230  |   -1.14 2540 |   -1.56 2874 |  -22.16 2875 |  Merrimack
2866  Meja Jägerskog            =  -2.72      111  |   -0.54 2052 |   -2.18 3063 |  -14.08 2509 |  Vermont
2867  Iva Medugorac             =  -2.72      329  |   -1.75 2887 |   -0.97 2529 |  -21.28 2833 |  Charleston So.
2868  London Gamble             =  -2.73      217  |   -1.92 2960 |   -0.81 2389 |  -19.78 2775 |  UC Riverside
2869  Avril Smith               =  -2.73      273  |   -0.41 1950 |   -2.32 3085 |  -15.14 2566 |  Omaha
2870  Natalia Williams          =  -2.73      172  |   -0.35 1881 |   -2.38 3099 |  -13.01 2458 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Morgan Boyd               =  -2.73      158  |   -0.23 1748 |   -2.51 3120 |  -22.81 2903 |  McNeese
2872  Kaelyn Flowers            =  -2.74      291  |   -0.64 2139 |   -2.10 3043 |  -14.32 2521 |  Kennesaw St.
2873  Evelyn Tounkara           =  -2.75      333  |   -1.19 2586 |   -1.55 2866 |  -16.40 2623 |  Saint Mary's (CA)
2874  Ella Pelletier            =  -2.75      295  |   -0.79 2280 |   -1.96 3013 |  -23.46 2917 |  Stonehill
2875  Shun'teria Anumele        =  -2.75      144  |   -1.81 2917 |   -0.94 2502 |  -29.34 3053 |  Alabama A&M
2876  Merit Innocent            =  -2.76      266  |   -0.29 1813 |   -2.47 3116 |  -25.87 2979 |  Morgan St.
2877  Avery Blue                =  -2.76      130  |   -1.97 2974 |   -0.79 2368 |  -36.13 3125 |  Wagner
2878  Alexis Swillis            =  -2.76      282  |   -1.74 2879 |   -1.03 2582 |  -14.31 2519 |  Nevada
2879  Mimi Lazarevic            =  -2.76       99  |   -0.95 2402 |   -1.81 2974 |  -28.09 3023 |  UT Martin
2880  Favour Anyaele            =  -2.76      232  |   -2.72 3126 |   -0.05 1638 |  -21.02 2823 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Lily Ba                   =  -2.77      106  |   -1.62 2829 |   -1.14 2648 |  -20.24 2793 |  Wichita St.
2882  Deniya Thornton           =  -2.77      248  |   -2.40 3091 |   -0.37 1967 |  -35.46 3118 |  Southern U.
2883  Aaliyah Baldwin           =  -2.77      314  |   -2.05 3000 |   -0.72 2310 |  -19.29 2749 |  Georgia St.
2884  Maya Anderson             =  -2.77      245  |   -1.66 2845 |   -1.12 2632 |  -11.14 2347 |  Detroit Mercy
2885  Mireia Jurado             =  -2.79      208  |   -1.04 2480 |   -1.75 2949 |  -14.98 2556 |  Loyola Chicago
2886  Aretha Linger             =  -2.79      262  |   -1.17 2561 |   -1.62 2894 |  -20.77 2809 |  Presbyterian
2887  Katarina Veljovic         =  -2.79      216  |   -1.46 2736 |   -1.34 2758 |  -27.39 3007 |  Niagara
2888  Olivia Borsutzki          =  -2.80      252  |   -2.33 3077 |   -0.46 2073 |  -23.14 2912 |  Merrimack
2889  Avari Berry               =  -2.80      391  |   -0.95 2401 |   -1.85 2984 |  -13.61 2486 |  McNeese
2890  Kendall Dykstra           =  -2.80      217  |   -0.70 2214 |   -2.10 3040 |  -19.79 2776 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  CC Quigley                =  -2.80      112  |   -2.11 3015 |   -0.69 2282 |  -24.08 2930 |  Lipscomb
2892  Remy Hearn                =  -2.81      195  |   -1.91 2958 |   -0.90 2465 |  -26.74 2999 |  Houston Christian
2893  Eryn McKinzie             =  -2.81      270  |   -1.53 2781 |   -1.29 2733 |  -22.87 2905 |  Southeastern La.
2894  Daniella Matus            =  -2.82      154  |   -0.95 2411 |   -1.86 2987 |  -17.87 2691 |  Delaware
2895  Naima Diawara             =  -2.82      285  |   -1.25 2626 |   -1.57 2875 |   -8.33 2155 |  Detroit Mercy
2896  Zala Srot                 =  -2.82      223  |   -1.37 2688 |   -1.45 2816 |   -9.49 2231 |  Fordham
2897  Kalise Hill               =  -2.83      255  |   -0.39 1922 |   -2.45 3110 |  -23.55 2919 |  UMES
2898  Anja Bukvic               =  -2.84      154  |   -1.02 2469 |   -1.82 2975 |  -12.49 2424 |  Northeastern
2899  Anaja Hall                =  -2.86      117  |   -2.07 3006 |   -0.79 2366 |  -47.36 3168 |  Southern U.
2900  Dariasia Pitts            =  -2.86      231  |   -2.33 3076 |   -0.53 2132 |  -19.97 2784 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Olivia Hilliard           =  -2.86      192  |   -1.37 2691 |   -1.48 2829 |  -10.47 2296 |  East Carolina
2902  Selenay Tanik             =  -2.86      320  |   -0.92 2384 |   -1.94 3008 |  -21.23 2831 |  Charleston So.
2903  Grace Okih                =  -2.86      141  |   -1.10 2522 |   -1.76 2955 |  -25.84 2976 |  Wright St.
2904  Ebere Egbirika            =  -2.87      165  |   -1.23 2611 |   -1.64 2900 |  -27.61 3015 |  Saint Peter's
2905  Bella Edwards             =  -2.87      103  |   -1.32 2666 |   -1.55 2860 |  -23.58 2922 |  Kansas City
2906  Stella Allison            =  -2.87      290  |   -2.73 3128 |   -0.14 1726 |  -21.56 2846 |  Northwestern St.
2907  Grace Lanier              =  -2.88      380  |   -1.31 2659 |   -1.56 2873 |  -18.10 2701 |  Georgia St.
2908  Mya Mayberry              =  -2.88      126  |   -1.18 2570 |   -1.70 2927 |  -21.25 2832 |  North Florida
2909  Aloni Oliver              =  -2.88      148  |   -0.67 2178 |   -2.21 3067 |  -26.09 2987 |  CSU Bakersfield
2910  Janiya Murphy             =  -2.88      132  |   -1.68 2861 |   -1.20 2686 |  -33.77 3105 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Nyah Hardy                =  -2.89      167  |   -1.92 2961 |   -0.97 2525 |  -24.61 2947 |  Eastern Ill.
2912  Leekaya Burke Perryman    =  -2.89      111  |   -1.21 2599 |   -1.68 2920 |  -28.76 3040 |  Omaha
2913  Raven LeXander            =  -2.89      175  |   -1.98 2976 |   -0.91 2472 |  -22.22 2879 |  Stetson
2914  Ebony Taylor-Smith        =  -2.89      226  |   -0.56 2071 |   -2.33 3091 |  -23.00 2906 |  Long Beach St.
2915  Hailey Buckman            =  -2.90      344  |   -0.81 2298 |   -2.09 3038 |  -21.18 2827 |  Southeast Mo. St.
2916  Tocarra Johnson           =  -2.91      122  |   -2.10 3013 |   -0.81 2392 |  -20.18 2791 |  Winthrop
2917  Kellyn Hunter             =  -2.91      159  |   -1.39 2701 |   -1.52 2850 |  -28.99 3046 |  Bellarmine
2918  Aitana Rosello Lopez      =  -2.91       93  |   -1.65 2839 |   -1.27 2724 |  -32.41 3092 |  Utah St.
2919  Samari Taylor             =  -2.91      318  |   -1.48 2755 |   -1.43 2807 |  -24.02 2929 |  Coppin St.
2920  Tyler Jones               =  -2.92      203  |   -1.28 2639 |   -1.64 2902 |  -25.28 2965 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sophia Priestley          =  -2.92      155  |   -1.83 2930 |   -1.09 2619 |  -31.85 3088 |  Wagner
2922  Aaliyah Broadus           =  -2.92      175  |   -1.87 2950 |   -1.05 2592 |  -10.67 2309 |  Wichita St.
2923  Jolie Mantz               =  -2.92      221  |   -2.31 3068 |   -0.61 2210 |  -20.65 2805 |  South Alabama
2924  Mercy Lasu                =  -2.93      110  |   -1.99 2978 |   -0.94 2496 |  -38.29 3145 |  Morgan St.
2925  Krystal Haddock           =  -2.94      227  |   -2.00 2983 |   -0.94 2495 |  -22.34 2884 |  Presbyterian
2926  Sara Basaran              =  -2.94      298  |   -1.35 2675 |   -1.59 2887 |  -25.92 2981 |  Northern Ky.
2927  Konstantina Mantziori     =  -2.94      217  |   -1.29 2647 |   -1.64 2907 |  -19.95 2782 |  Lindenwood
2928  Abby Price                =  -2.96      221  |   -2.03 2994 |   -0.93 2489 |  -19.45 2761 |  Maine
2929  Kayla Sullivan            =  -2.96      133  |   -1.09 2511 |   -1.87 2992 |  -23.08 2908 |  Kennesaw St.
2930  Aaliyah Smith             =  -2.97      256  |   -0.57 2080 |   -2.40 3102 |  -25.50 2970 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Ella Wedin                =  -2.97      190  |   -1.44 2724 |   -1.54 2855 |  -22.29 2883 |  Saint Mary's (CA)
2932  Dallas Pierce             =  -2.98      106  |   -1.92 2962 |   -1.06 2598 |  -33.44 3104 |  Delaware St.
2933  Dianna Blake              =  -2.98      178  |   -2.22 3044 |   -0.76 2354 |  -36.09 3124 |  N.C. Central
2934  Emma Dasovich             =  -3.00      223  |   -1.49 2764 |   -1.50 2841 |  -27.90 3020 |  Northern Ariz.
2935  Lillian Merow             =  -3.00      137  |   -0.75 2248 |   -2.24 3075 |  -31.56 3082 |  Southeastern La.
2936  Kayten Donley             =  -3.00      415  |   -0.69 2199 |   -2.31 3084 |  -18.20 2706 |  Oral Roberts
2937  Kiyla Fowler              =  -3.03      208  |   -1.05 2484 |   -1.97 3014 |  -27.23 3005 |  Mount St. Mary's
2938  Isys Dunphy               =  -3.03      133  |   -1.62 2824 |   -1.41 2795 |  -25.08 2959 |  Central Conn. St.
2939  Ella Meabon               =  -3.03      273  |   -2.21 3042 |   -0.82 2400 |  -14.67 2537 |  Colgate
2940  Asia Keels                =  -3.03      261  |   -1.47 2747 |   -1.56 2871 |  -20.85 2815 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Phoena Dadson             =  -3.04      111  |   -1.74 2884 |   -1.29 2734 |  -35.66 3120 |  Stonehill
2942  Annika Corcoran           =  -3.04      173  |   -2.20 3039 |   -0.84 2413 |  -12.68 2439 |  Cleveland St.
2943  Avery Kelley              =  -3.05      319  |   -1.07 2494 |   -1.98 3016 |  -19.65 2771 |  Evansville
2944  Sophie Chard Peloquin     =  -3.06      114  |   -0.47 2001 |   -2.59 3129 |  -29.79 3059 |  UT Martin
2945  Jailynn Clayton           =  -3.06      265  |   -2.27 3061 |   -0.79 2371 |  -23.19 2914 |  UMES
2946  Madison Bush-Lewis        =  -3.06      280  |   -3.36 3163 |   +0.30 1283 |  -13.23 2470 |  Winthrop
2947  Kati Ollilainen           =  -3.06      301  |   -2.78 3131 |   -0.28 1890 |  -15.62 2592 |  Wyoming
2948  Olivia Alvarez            =  -3.06      386  |   -2.00 2984 |   -1.06 2603 |  -12.99 2456 |  Maine
2949  Marley Jeffers            =  -3.07      216  |   -2.81 3132 |   -0.26 1863 |  -28.67 3039 |  UMES
2950  Avani Tella               =  -3.07      209  |   -2.98 3148 |   -0.10 1679 |   -9.26 2219 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Corniya Clay              =  -3.08      219  |   -1.35 2676 |   -1.73 2940 |  -15.93 2609 |  Canisius
2952  Marianah Achol            =  -3.09      248  |   -1.53 2783 |   -1.55 2865 |  -36.91 3135 |  Texas Southern
2953  Praise Matthews           =  -3.09      131  |   -2.46 3102 |   -0.62 2228 |  -29.24 3049 |  Le Moyne
2954  Noemi Arvai               =  -3.09      296  |   -1.71 2875 |   -1.38 2781 |  -22.45 2888 |  Long Beach St.
2955  Jade Campbell             =  -3.09      131  |   -1.60 2818 |   -1.49 2832 |  -36.62 3132 |  Niagara
2956  Aliza Murray              =  -3.10      152  |   -2.54 3116 |   -0.56 2157 |  -29.90 3062 |  UMES
2957  Kenadi Banks              =  -3.10      137  |   -1.27 2638 |   -1.83 2978 |  -41.99 3157 |  N.C. Central
2958  Keelie Kronberger         =  -3.11      266  |   -1.01 2454 |   -2.10 3041 |  -20.80 2813 |  Oral Roberts
2959  Kara Bartels              =  -3.11      215  |   -2.49 3108 |   -0.61 2213 |  -28.20 3026 |  Central Mich.
2960  Jade Brown                =  -3.11      217  |   -2.92 3144 |   -0.19 1774 |  -17.69 2682 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Sophia Georgiades         =  -3.11      315  |   -1.81 2916 |   -1.30 2741 |  -10.56 2301 |  Boston U.
2962  Jaela Smith               =  -3.11      168  |   -1.70 2868 |   -1.42 2798 |  -37.54 3140 |  Alcorn
2963  Solene Jackson            =  -3.12      164  |   -2.42 3097 |   -0.70 2289 |  -19.36 2759 |  Jacksonville St.
2964  Molly Masingale           =  -3.12      287  |   -1.89 2952 |   -1.23 2709 |  -14.09 2510 |  Wofford
2965  Reese Roggenburk          =  -3.12      219  |   -2.26 3058 |   -0.86 2431 |  -26.53 2993 |  Stonehill
2966  Jamaria Freeman           =  -3.12      323  |   -2.26 3060 |   -0.86 2429 |  -17.75 2686 |  UNC Asheville
2967  Nikki Stanic              =  -3.13      202  |   -1.06 2487 |   -2.07 3032 |  -21.20 2828 |  Houston Christian
2968  Kendal Robinson           =  -3.13      191  |   -1.48 2754 |   -1.65 2909 |   -8.92 2191 |  Wichita St.
2969  Corynne Hauser            =  -3.13      156  |   -0.95 2406 |   -2.18 3064 |  -18.65 2718 |  Kent St.
2970  Taziya Harris             =  -3.14      172  |   -1.12 2531 |   -2.02 3024 |  -28.62 3036 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Leah Bullard              =  -3.14      149  |   -2.31 3070 |   -0.83 2410 |  -30.79 3071 |  Northern Ariz.
2972  Janessa Williams          =  -3.15      321  |   -1.65 2840 |   -1.50 2838 |  -14.94 2553 |  LIU
2973  Caroline Eaglin           =  -3.15      209  |   -2.03 2992 |   -1.12 2638 |  -28.21 3027 |  Northern Ky.
2974  Elena Bertrand            =  -3.17      190  |   -2.50 3109 |   -0.67 2268 |  -19.30 2753 |  Lipscomb
2975  Michaela Bogans           =  -3.17      295  |   -2.62 3124 |   -0.55 2148 |  -34.66 3113 |  Texas Southern
2976  Jayla Koser               =  -3.17      257  |   -2.01 2985 |   -1.16 2661 |  -29.85 3061 |  Mount St. Mary's
2977  Bray'ana Miles            =  -3.18      426  |   -1.74 2882 |   -1.44 2811 |  -21.63 2851 |  Coppin St.
2978  Indiya Bowen              =  -3.18      313  |   -1.07 2496 |   -2.11 3044 |  -21.69 2854 |  Ark.-Pine Bluff
2979  Camryn Golston            =  -3.19      293  |   -0.33 1864 |   -2.85 3145 |  -19.53 2765 |  South Alabama
2980  Talia Zurinskas           =  -3.19       93  |   -1.39 2703 |   -1.79 2967 |  -26.57 2996 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Gianna Ericksen           =  -3.19      247  |   -1.83 2931 |   -1.35 2768 |  -31.18 3075 |  LSU New Orleans
2982  Heidi Smith               =  -3.20      348  |   -1.93 2964 |   -1.27 2725 |  -16.42 2624 |  Morehead St.
2983  Neta Mayshar              =  -3.20      116  |   -1.64 2837 |   -1.56 2867 |  -16.63 2633 |  Vermont
2984  Shania Nichols            =  -3.20      182  |   -1.45 2732 |   -1.75 2952 |  -18.67 2719 |  Kennesaw St.
2985  Yar Manyiel               =  -3.21      164  |   -2.51 3111 |   -0.69 2284 |  -25.04 2958 |  Southeast Mo. St.
2986  Sumayah McIntosh          =  -3.21      126  |   -2.53 3115 |   -0.68 2280 |  -30.17 3067 |  Alabama A&M
2987  Amaya Shaw                =  -3.22      252  |   -1.37 2690 |   -1.85 2982 |  -21.31 2835 |  UNC Asheville
2988  Kayla Martin              =  -3.24      219  |   -2.59 3123 |   -0.64 2244 |  -22.53 2890 |  Gardner-Webb
2989  Payton Miller             =  -3.24      297  |   -2.22 3045 |   -1.02 2577 |  -20.86 2816 |  Northwestern St.
2990  Addison Melton            =  -3.25      300  |   -0.70 2211 |   -2.55 3123 |  -16.07 2616 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Chloe Sisco               =  -3.26      181  |   -2.05 2998 |   -1.21 2692 |  -28.86 3042 |  Chicago St.
2992  Erin Henry                =  -3.27      257  |   -2.25 3053 |   -1.02 2574 |  -15.36 2578 |  ULM
2993  Mariah Jones              =  -3.27      157  |   -1.37 2686 |   -1.90 2999 |  -33.83 3106 |  Delaware St.
2994  Alecia Doyle              =  -3.28      268  |   -2.51 3110 |   -0.77 2358 |  -12.49 2423 |  NIU
2995  Armanda Sindalawa         =  -3.30      262  |   -2.13 3022 |   -1.18 2668 |   -9.46 2229 |  UTEP
2996  Terren Coffil             =  -3.30      332  |   -1.15 2550 |   -2.15 3055 |  -18.93 2734 |  South Alabama
2997  Megan Sias                =  -3.31      215  |   -0.62 2128 |   -2.69 3135 |  -31.27 3077 |  Stonehill
2998  Jasmine Felton            =  -3.32      393  |   -0.96 2418 |   -2.36 3096 |  -17.99 2695 |  Campbell
2999  Janae Tyler               =  -3.33      136  |   -1.83 2929 |   -1.50 2835 |  -30.57 3070 |  Kent St.
3000  Shaniyah McCarthy         =  -3.33      152  |   -0.86 2345 |   -2.46 3113 |  -27.67 3016 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Princess Anderson         =  -3.33      318  |   -2.04 2995 |   -1.30 2737 |  -24.41 2939 |  Grambling
3002  Nahia Esnaola             =  -3.33      174  |   -1.77 2896 |   -1.57 2878 |  -34.77 3114 |  Wagner
3003  Natalie Huff              =  -3.34      294  |   -1.10 2518 |   -2.24 3073 |  -22.77 2901 |  Southeastern La.
3004  Jamie Kent                =  -3.35      316  |   -1.02 2460 |   -2.33 3092 |  -21.30 2834 |  Merrimack
3005  Amira Ofunniyin           =  -3.36      174  |   -2.29 3066 |   -1.07 2608 |  -24.31 2938 |  Gardner-Webb
3006  Kate Allard               =  -3.36      346  |   -0.50 2017 |   -2.87 3147 |  -10.19 2280 |  Boston U.
3007  Maya McCorkle             =  -3.40      332  |   -2.74 3130 |   -0.66 2258 |  -27.44 3010 |  Delaware St.
3008  Diamond Fields            =  -3.40      158  |   -1.86 2948 |   -1.54 2854 |  -12.83 2447 |  St. Bonaventure
3009  Katie Leonard             =  -3.40      223  |   -1.62 2827 |   -1.78 2962 |  -14.19 2516 |  Cornell
3010  Sydney Postell            =  -3.40      127  |   -1.90 2956 |   -1.50 2837 |  -34.40 3112 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Julieta Ceja              =  -3.40      385  |   -3.41 3165 |   +0.01 1583 |  -17.52 2675 |  South Alabama
3012  Izabella Asp              =  -3.42      165  |   -0.88 2353 |   -2.55 3124 |  -14.48 2529 |  UMass Lowell
3013  Sana'a Garrett            =  -3.42      277  |   -1.74 2885 |   -1.68 2919 |  -21.90 2862 |  Norfolk St.
3014  Lihi Azouri               =  -3.43      193  |   -1.08 2502 |   -2.35 3093 |  -21.99 2866 |  Saint Mary's (CA)
3015  Jordan Jackson            =  -3.43      348  |   -0.36 1894 |   -3.07 3156 |  -19.46 2763 |  Houston Christian
3016  Ava Sollenne              =  -3.43      135  |   -1.50 2766 |   -1.93 3006 |  -22.77 2900 |  Quinnipiac
3017  Zaria Hurston             =  -3.43      246  |   -2.25 3054 |   -1.18 2674 |  -39.01 3147 |  Southern U.
3018  Zoe Newland               =  -3.43      308  |   -1.70 2870 |   -1.73 2941 |  -22.34 2886 |  Southeast Mo. St.
3019  Mikayla Taborn            =  -3.44      158  |   -2.37 3087 |   -1.07 2612 |  -25.90 2980 |  Campbell
3020  Dezuray McGill            =  -3.46      169  |   -2.05 3001 |   -1.41 2790 |  -17.96 2693 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Dessirae Ulmer            =  -3.48      119  |   -1.76 2894 |   -1.71 2933 |  -36.40 3127 |  Cal Poly
3022  Amy Pateman               =  -3.48      107  |   -1.84 2936 |   -1.64 2905 |  -31.63 3084 |  UC Riverside
3023  Clara Glad                =  -3.48      417  |   -1.84 2939 |   -1.63 2896 |  -19.81 2777 |  Eastern Ill.
3024  Mia Brockmeyer            =  -3.48       94  |   -1.60 2816 |   -1.88 2993 |  -31.72 3085 |  Colgate
3025  Cadence Johnson           =  -3.48      159  |   -2.35 3080 |   -1.14 2646 |  -21.75 2858 |  UAlbany
3026  Joy Osigwe                =  -3.50      136  |   -1.24 2615 |   -2.27 3078 |  -21.22 2830 |  Fordham
3027  Asia Wilson               =  -3.51      305  |   -1.30 2651 |   -2.21 3068 |  -13.32 2476 |  Buffalo
3028  Maren McKenna             =  -3.53      119  |   -2.20 3038 |   -1.32 2756 |  -21.83 2859 |  Utah Valley
3029  Mariam Alowonle           =  -3.55      135  |   -1.91 2957 |   -1.64 2903 |  -39.67 3151 |  Grambling
3030  Laila Hankerson           =  -3.57      214  |   -2.03 2993 |   -1.54 2856 |  -18.97 2736 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Kennedy Coles             =  -3.58      188  |   -1.84 2938 |   -1.74 2944 |  -28.42 3032 |  Niagara
3032  Alana Shields             =  -3.58      154  |   -1.20 2591 |   -2.38 3100 |  -38.04 3143 |  Prairie View
3033  Dejah Morris              =  -3.60      190  |   -1.45 2729 |   -2.16 3057 |  -39.18 3148 |  Texas Southern
3034  Faye Williams             =  -3.60      235  |   -2.58 3120 |   -1.02 2575 |  -26.78 3001 |  Southeast Mo. St.
3035  Lenora Nkangwen           =  -3.61      169  |   -2.19 3034 |   -1.42 2801 |  -35.90 3123 |  Mount St. Mary's
3036  Emerson Thompson          =  -3.63      264  |   -1.67 2855 |   -1.96 3011 |  -22.17 2876 |  Campbell
3037  Vanessa Wimberly          =  -3.63      260  |   -1.79 2905 |   -1.85 2981 |  -24.62 2948 |  Alabama A&M
3038  Jadaya Branch             =  -3.64      338  |   -1.87 2949 |   -1.77 2958 |  -26.92 3002 |  LSU New Orleans
3039  Laura Ring                =  -3.65      235  |   -1.48 2751 |   -2.17 3061 |  -11.50 2372 |  Manhattan
3040  Kaylynn Janes             =  -3.65      160  |   -3.04 3153 |   -0.61 2204 |  -27.46 3011 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Briana Young              =  -3.66      181  |   -2.20 3036 |   -1.46 2820 |  -18.20 2708 |  Buffalo
3042  Karmen McDuffie           =  -3.68      101  |   -1.81 2919 |   -1.86 2988 |  -43.48 3164 |  Mount St. Mary's
3043  Jaida Helm                =  -3.68      247  |   -1.26 2631 |   -2.42 3103 |  -30.86 3072 |  Delaware St.
3044  Ava Smith                 =  -3.68      269  |   -1.84 2934 |   -1.84 2980 |  -19.78 2774 |  Utah Tech
3045  Aaliyah Youngblood        =  -3.69      335  |   -0.71 2222 |   -2.98 3153 |   -6.41 1996 |  Indiana St.
3046  Keona McGee               =  -3.70      312  |   -1.18 2575 |   -2.52 3122 |  -26.38 2992 |  Chicago St.
3047  Tajenae Gooden            =  -3.71      325  |   -0.27 1796 |   -3.44 3167 |  -31.75 3086 |  LSU New Orleans
3048  Delaney Cooper            =  -3.72      184  |   -2.20 3037 |   -1.52 2849 |  -29.48 3054 |  Coppin St.
3049  Annarose Tyre             =  -3.73      333  |   -0.65 2152 |   -3.08 3158 |  -14.93 2552 |  West Florida
3050  Nicora Patrick            =  -3.73      143  |   -1.99 2979 |   -1.74 2946 |  -24.56 2942 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Noelle Hubert             =  -3.74      335  |   -2.25 3052 |   -1.49 2833 |  -26.67 2998 |  Northern Ky.
3052  Marina Artero             =  -3.74      373  |   -2.36 3084 |   -1.38 2780 |  -22.16 2874 |  Evansville
3053  Bailey Burns              =  -3.75      190  |   -2.65 3125 |   -1.10 2624 |  -43.77 3165 |  Texas Southern
3054  Sarah Hurley              =  -3.76      216  |   -1.29 2643 |   -2.47 3115 |  -14.43 2528 |  Cleveland St.
3055  Leigha Acoff              =  -3.76      192  |   -2.04 2996 |   -1.73 2937 |  -34.08 3109 |  Bellarmine
3056  Mia Smith                 =  -3.76      156  |   -1.77 2898 |   -1.99 3018 |  -28.96 3045 |  Lipscomb
3057  Rosie Akot                =  -3.77      143  |   -3.01 3151 |   -0.75 2343 |  -33.93 3107 |  Long Beach St.
3058  Demya Porter              =  -3.77      219  |   -2.24 3050 |   -1.53 2851 |  -37.64 3141 |  Southern U.
3059  Aunyai' Deere             =  -3.77      269  |   -1.86 2946 |   -1.91 3000 |  -26.02 2983 |  Chicago St.
3060  Layla Mapp                =  -3.78      113  |   -1.53 2782 |   -2.25 3076 |  -42.30 3159 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Gaia Castelli             =  -3.79      261  |   -1.61 2820 |   -2.18 3062 |  -27.50 3012 |  Northern Ky.
3062  TRINITY.BUTLER            =  -3.79      259  |   -2.24 3049 |   -1.55 2864 |  -17.42 2670 |  South Carolina St.
3063  Sidney Skrobot            =  -3.79      134  |   -3.22 3160 |   -0.57 2165 |  -25.25 2964 |  Western Ill.
3064  Payton Futch              =  -3.79      188  |   -2.29 3064 |   -1.50 2840 |  -23.59 2923 |  Little Rock
3065  Kailyn Berry              =  -3.80      236  |   -1.67 2856 |   -2.12 3050 |  -26.26 2990 |  Long Beach St.
3066  Jada Landers              =  -3.81      194  |   -2.88 3139 |   -0.93 2490 |  -37.83 3142 |  Texas Southern
3067  Triniti Ralston           =  -3.82      252  |   -2.36 3083 |   -1.46 2821 |  -29.05 3048 |  Bellarmine
3068  Maja Dilen                =  -3.82      201  |   -1.66 2850 |   -2.16 3059 |  -23.45 2916 |  Wright St.
3069  Eli Clark                 =  -3.83      318  |   -2.28 3062 |   -1.55 2861 |  -22.67 2896 |  Le Moyne
3070  Lucia Chico Fernandez     =  -3.85      128  |   -1.69 2866 |   -2.16 3056 |  -36.49 3128 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Niah Rhodes               =  -3.85      243  |   -0.39 1930 |   -3.46 3168 |  -22.01 2867 |  Florida A&M
3072  Sophia Ross               =  -3.87      146  |   -2.56 3118 |   -1.30 2743 |  -27.86 3018 |  UNC Asheville
3073  Mihjae Hayes              =  -3.90      354  |   -1.60 2815 |   -2.30 3083 |  -27.40 3008 |  Morgan St.
3074  Alaina Nettles            =  -3.90      100  |   -1.63 2833 |   -2.28 3081 |  -40.94 3155 |  Charleston So.
3075  Talia Harris              =  -3.91      248  |   -1.96 2969 |   -1.94 3009 |  -23.09 2909 |  Kent St.
3076  Jah'Nae Stevens           =  -3.91      131  |   -1.56 2798 |   -2.35 3095 |  -28.25 3029 |  Central Conn. St.
3077  Danaeja Romero- Ah Sam    =  -3.91      267  |   -1.75 2890 |   -2.16 3058 |  -26.02 2984 |  Georgia St.
3078  Taryn Thompson            =  -3.95      162  |   -2.42 3094 |   -1.53 2852 |  -28.36 3031 |  Gardner-Webb
3079  Jayden Scott              =  -3.97      349  |   -1.20 2592 |   -2.76 3141 |  -20.24 2794 |  Evansville
3080  Mackenzie Joseph          =  -3.99      160  |   -2.21 3043 |   -1.77 2959 |  -36.67 3133 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Blessing Teamer           =  -4.00      162  |   -2.43 3098 |   -1.57 2880 |  -33.23 3100 |  Little Rock
3082  Valentina Vrcan           =  -4.01      295  |   -2.07 3005 |   -1.94 3007 |  -17.00 2649 |  Central Conn. St.
3083  Rhian Comery              =  -4.01      374  |   -0.09 1635 |   -3.92 3173 |  -27.75 3017 |  LSU New Orleans
3084  Ixana Winters             =  -4.02      357  |   -2.13 3024 |   -1.89 2996 |  -25.10 2960 |  Mississippi Val.
3085  Sophie Locatelli          =  -4.02      352  |   -2.98 3149 |   -1.04 2591 |  -19.92 2781 |  Stetson
3086  Nina Višnjevac            =  -4.02      181  |   -0.61 2116 |   -3.41 3166 |  -22.11 2870 |  American
3087  Breana Delaney            =  -4.03      236  |   -1.89 2954 |   -2.13 3052 |  -29.25 3050 |  Stonehill
3088  Natalie Barnes            =  -4.03      229  |   -2.18 3030 |   -1.85 2983 |  -23.09 2910 |  Samford
3089  Lamaria Estridge          =  -4.03      213  |   -1.17 2567 |   -2.86 3146 |  -26.10 2988 |  Saint Peter's
3090  Madison Holden            =  -4.04      322  |   -0.88 2356 |   -3.16 3161 |  -23.56 2920 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Makayla Legette           =  -4.05      275  |   -2.48 3104 |   -1.57 2882 |  -22.73 2899 |  Gardner-Webb
3092  Nihoa Dunn                =  -4.06      268  |   -1.09 2509 |   -2.97 3152 |  -21.92 2863 |  Portland St.
3093  Tacko Sy                  =  -4.06      130  |   -2.04 2997 |   -2.02 3025 |  -43.13 3161 |  Bellarmine
3094  Sophia Zufelt             =  -4.07      256  |   -1.41 2714 |   -2.65 3133 |  -21.70 2855 |  Utah Tech
3095  Sille-Liis Mölder         =  -4.07      195  |   -2.41 3093 |   -1.65 2910 |  -22.54 2891 |  A&M-Corpus Christi
3096  Coumba Keita              =  -4.07      204  |   -3.19 3158 |   -0.89 2452 |  -32.92 3097 |  Bellarmine
3097  Dacarra Ward              =  -4.12      270  |   -1.98 2975 |   -2.14 3053 |  -24.69 2950 |  Southeast Mo. St.
3098  Jacque Giron              =  -4.12      155  |   -2.97 3147 |   -1.15 2652 |  -40.62 3154 |  Prairie View
3099  Janai Jordan              =  -4.13      245  |   -2.09 3009 |   -2.04 3028 |  -18.98 2739 |  West Florida
3100  Asha Walker               =  -4.14      132  |   -2.48 3105 |   -1.66 2912 |  -31.55 3081 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Amanda Baumgarte          =  -4.15      299  |   -2.37 3085 |   -1.78 2963 |  -11.51 2373 |  Manhattan
3102  Jordan Brooks             =  -4.15      181  |   -2.02 2990 |   -2.13 3051 |  -27.22 3004 |  Gardner-Webb
3103  JADORE.HAYES.HAYES        =  -4.17      289  |   -1.60 2817 |   -2.57 3126 |  -19.13 2743 |  South Carolina St.
3104  Lauren Nelson             =  -4.19      158  |   -1.94 2966 |   -2.25 3077 |  -43.29 3162 |  Alcorn
3105  Sierra Chambers           =  -4.20      314  |   -2.31 3071 |   -1.88 2994 |  -14.39 2524 |  Nevada
3106  Lena Most                 =  -4.21      105  |   -1.19 2583 |   -3.02 3155 |  -40.09 3152 |  Cal Poly
3107  Chrishunti Walker         =  -4.21      101  |   -2.40 3090 |   -1.81 2973 |  -52.28 3172 |  Alcorn
3108  Kayce Hyman               =  -4.22      268  |   -2.57 3119 |   -1.65 2908 |  -30.13 3066 |  Bellarmine
3109  CHASE.THOMAS              =  -4.23      497  |   -2.21 3040 |   -2.02 3023 |  -14.13 2512 |  South Carolina St.
3110  Ahmani Klabunde           =  -4.24      207  |   -1.67 2852 |   -2.57 3127 |  -21.94 2865 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Jailenn Green             =  -4.26      216  |   -1.81 2920 |   -2.44 3109 |  -31.88 3089 |  Central Mich.
3112  LaNicia Parker            =  -4.26      325  |   -1.79 2906 |   -2.47 3114 |  -20.99 2822 |  UNC Asheville
3113  Jazlyn Johnson            =  -4.27      101  |   -1.75 2886 |   -2.51 3121 |  -52.77 3173 |  Alcorn
3114  Nseije Ortiz              =  -4.27      247  |   -2.52 3113 |   -1.75 2950 |  -22.55 2893 |  CSU Bakersfield
3115  Zara Sestan               =  -4.27      372  |   -3.69 3168 |   -0.58 2183 |  -24.83 2953 |  Charleston So.
3116  Mazzy O'Brien             =  -4.29      204  |   -2.87 3138 |   -1.42 2799 |  -30.02 3064 |  Chicago St.
3117  Jahzara Leamon            =  -4.32      112  |   -2.12 3019 |   -2.20 3065 |  -48.23 3169 |  Morgan St.
3118  DeAvion Wilson            =  -4.35      322  |   -2.02 2989 |   -2.33 3090 |  -35.53 3119 |  Texas Southern
3119  Genesis Schneeberg        =  -4.35      263  |   -2.25 3055 |   -2.10 3042 |  -24.20 2934 |  Campbell
3120  Jayla Cornelius           =  -4.38      287  |   -1.84 2935 |   -2.55 3125 |  -38.66 3146 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Alana Powell              =  -4.38      321  |   -2.47 3103 |   -1.92 3001 |  -28.91 3043 |  Mount St. Mary's
3122  Gabby Sweeney             =  -4.40      184  |   -2.84 3136 |   -1.56 2869 |  -18.92 2732 |  Rider
3123  Zainab Olalekan           =  -4.43      186  |   -1.61 2819 |   -2.82 3144 |  -18.98 2738 |  UTEP
3124  Skye Pepp                 =  -4.44      357  |   -2.86 3137 |   -1.58 2884 |  -28.78 3041 |  Delaware St.
3125  Gabrielle Edo             =  -4.44      228  |   -2.82 3134 |   -1.62 2893 |  -35.80 3121 |  LSU New Orleans
3126  Abigail Shoff             =  -4.45      307  |   -2.45 3101 |   -2.00 3020 |  -20.77 2810 |  Saint Mary's (CA)
3127  Courtney Swider           =  -4.45      176  |   -2.18 3031 |   -2.27 3080 |  -25.73 2974 |  Wofford
3128  Micah Cooper              =  -4.46      240  |   -1.17 2563 |   -3.29 3164 |  -32.74 3095 |  Southeastern La.
3129  Violeta Rojas             =  -4.49      227  |   -2.83 3135 |   -1.66 2911 |  -31.50 3080 |  Niagara
3130  Dzenifera Rieksta         =  -4.49      240  |   -2.13 3023 |   -2.36 3097 |  -31.96 3090 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Becca Milon               =  -4.50      247  |   -2.26 3057 |   -2.24 3074 |  -26.59 2997 |  Northwestern St.
3132  Mahogany Cottingham       =  -4.52      245  |   -3.95 3170 |   -0.57 2169 |  -33.02 3098 |  Delaware St.
3133  Chloe Crawford            =  -4.57      166  |   -2.29 3065 |   -2.28 3082 |  -42.10 3158 |  N.C. Central
3134  Taylor Crawford           =  -4.60      138  |   -1.71 2872 |   -2.89 3149 |  -37.13 3136 |  Mississippi Val.
3135  Rylee Sagester            =  -4.65      279  |   -1.17 2568 |   -3.48 3169 |  -22.34 2885 |  Wright St.
3136  Valentina Saric           =  -4.69      283  |   -3.71 3169 |   -0.98 2535 |  -30.88 3073 |  Mount St. Mary's
3137  Jada Johnson              =  -4.71      102  |   -0.96 2414 |   -3.75 3171 |  -49.93 3171 |  Wagner
3138  Lauren Cummings           =  -4.73      224  |   -2.10 3011 |   -2.64 3131 |  -33.32 3101 |  Charleston So.
3139  Iva Cholakoska            =  -4.77      230  |   -2.29 3063 |   -2.48 3117 |  -32.34 3091 |  Charleston So.
3140  Alisha Nunley             =  -4.77      226  |   -3.34 3162 |   -1.44 2809 |  -43.33 3163 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Kaylie Carr               =  -4.78      193  |   -2.89 3140 |   -1.90 2997 |  -37.35 3138 |  Prairie View
3142  Alivia Landy              =  -4.82      248  |   -4.15 3173 |   -0.67 2265 |  -34.36 3111 |  Wagner
3143  Telynn Lee-Rose           =  -4.85      360  |   -2.92 3145 |   -1.93 3004 |  -28.14 3025 |  Mississippi Val.
3144  Eva Andrews               =  -4.88      277  |   -2.15 3028 |   -2.73 3138 |  -31.18 3076 |  Mount St. Mary's
3145  Agatha Agba               =  -4.97      185  |   -2.49 3107 |   -2.48 3118 |  -39.28 3149 |  Wagner
3146  Jalyn Moore               =  -5.00      301  |   -2.42 3095 |   -2.58 3128 |  -27.57 3013 |  Niagara
3147  Janna Dauer               =  -5.01      136  |   -2.89 3141 |   -2.12 3048 |  -46.58 3166 |  Wagner
3148  Shiriah Harris            =  -5.03      178  |   -3.04 3152 |   -1.99 3017 |  -30.53 3069 |  Gardner-Webb
3149  Jillian Dingler           =  -5.07      411  |   -3.40 3164 |   -1.67 2915 |  -17.54 2677 |  Central Conn. St.
3150  Ja'la Douglas             =  -5.07      317  |   -2.44 3099 |   -2.64 3132 |  -31.04 3074 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Destinie Gordon           =  -5.08      367  |   -2.31 3069 |   -2.77 3142 |  -29.53 3057 |  LSU New Orleans
3152  Shrouq Amer               =  -5.16      349  |   -2.73 3129 |   -2.43 3105 |  -33.35 3102 |  N.C. Central
3153  Joi Williams              =  -5.21      288  |   -3.66 3166 |   -1.55 2858 |  -26.01 2982 |  Merrimack
3154  Kenya Ramsey              =  -5.23      114  |   -3.07 3155 |   -2.16 3060 |  -55.68 3174 |  Morgan St.
3155  Jada Morgan               =  -5.29      146  |   -2.59 3121 |   -2.71 3136 |  -48.64 3170 |  Alcorn
3156  Kaiden Kreinhagen         =  -5.29      404  |   -2.49 3106 |   -2.81 3143 |  -23.51 2918 |  Evansville
3157  Bryana Block              =  -5.30      412  |   -3.66 3167 |   -1.64 2901 |  -28.48 3035 |  Mississippi Val.
3158  Saray White               =  -5.31      153  |   -2.14 3027 |   -3.16 3163 |  -27.90 3019 |  CSUN
3159  Sophia Edwin              =  -5.37      418  |   -2.94 3146 |   -2.44 3107 |  -28.47 3034 |  LSU New Orleans
3160  Sydnei Marshall           =  -5.46      383  |   -1.85 2945 |   -3.61 3170 |  -29.53 3056 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Alyssa Febres             =  -5.50      246  |   -2.35 3082 |   -3.14 3159 |  -28.25 3028 |  Presbyterian
3162  Sierra Patricio           =  -5.53      253  |   -2.81 3133 |   -2.72 3137 |  -29.96 3063 |  Saint Peter's
3163  Grace Strickland          =  -5.54      262  |   -3.09 3156 |   -2.45 3111 |  -41.58 3156 |  Texas Southern
3164  Sami Mancini              =  -5.64      233  |   -1.78 2903 |   -3.86 3172 |  -33.06 3099 |  Utah St.
3165  Eboni Clay                =  -5.74      342  |   -4.01 3171 |   -1.73 2939 |  -35.00 3115 |  N.C. Central
3166  Sofia Ekh                 =  -5.94      387  |   -3.19 3159 |   -2.75 3139 |  -28.09 3024 |  Charleston So.
3167  Jisca Bila                =  -5.98      193  |   -2.90 3143 |   -3.08 3157 |  -40.57 3153 |  Niagara
3168  Mia Carter                =  -6.05      246  |   -3.29 3161 |   -2.75 3140 |  -32.91 3096 |  Chicago St.
3169  Chardae Rumph             =  -6.08      161  |   -3.13 3157 |   -2.95 3151 |  -46.96 3167 |  Morgan St.
3170  Victoria Morris           =  -6.14      427  |   -2.99 3150 |   -3.15 3160 |  -32.63 3094 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Joyce Mulumba             =  -6.22      254  |   -3.06 3154 |   -3.16 3162 |  -38.15 3144 |  Mississippi Val.
3172  Skylah Kemp               =  -6.30      273  |   -1.99 2977 |   -4.32 3174 |  -36.60 3131 |  Delaware St.
3173  Lana Beslic               =  -6.94      266  |   -4.26 3174 |   -2.68 3134 |  -39.45 3150 |  Wagner
3174  Marisa Gant               =  -7.41      265  |   -4.03 3172 |   -3.38 3165 |  -37.24 3137 |  Chicago St.
```
