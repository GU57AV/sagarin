# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-19. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 19 Saturday, 1985 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 91+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.35      436  |   +6.00    2 |   +4.36    2 |  +53.26    2 |  LSU
   2  JuJu Watkins              =  +9.67      389  |   +4.74   26 |   +4.92    1 |  +35.71   62 |  Southern California
   3  Jada Williams             =  +9.59      435  |   +5.30   11 |   +4.29    3 |  +51.81    4 |  LSU
   4  Syla Swords               =  +9.15      350  |   +5.52    8 |   +3.63   16 |  +44.55   17 |  Michigan
   5  Ajsa Sivka                =  +9.01      315  |   +5.18   14 |   +3.83    9 |  +45.56   13 |  Kentucky
   6  Olivia Olson              =  +8.80      341  |   +5.14   15 |   +3.66   15 |  +44.65   16 |  Michigan
   7  Tessa Johnson             =  +8.60      381  |   +5.86    3 |   +2.74   70 |  +33.82   82 |  South Carolina
   8  Jayda Clark               =  +8.54      360  |   +5.11   16 |   +3.43   24 |  +42.31   27 |  Texas
   9  Te'Yala Delfosse          =  +8.26      332  |   +5.39    9 |   +2.87   57 |  +43.56   23 |  Michigan
  10  Breya Cunningham          =  +8.18      297  |   +6.03    1 |   +2.15  182 |  +47.41    9 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Aubrey Galvan             =  +8.14      412  |   +5.59    5 |   +2.55   99 |  +34.51   74 |  Vanderbilt
  12  Grace Knox                =  +8.11      336  |   +4.24   37 |   +3.88    8 |  +55.39    1 |  LSU
  13  Zamareya Jones            =  +7.98      394  |   +5.11   17 |   +2.87   55 |  +34.60   72 |  Louisville
  14  Madison Booker            =  +7.87      384  |   +5.23   13 |   +2.64   84 |  +40.07   35 |  Texas
  15  Hannah Hidalgo            =  +7.74      411  |   +5.26   12 |   +2.48  104 |  +30.83  124 |  Notre Dame
  16  Saniyah Hall              =  +7.74      339  |   +4.50   33 |   +3.24   30 |  +35.61   63 |  Southern California
  17  Joyce Edwards             =  +7.41      325  |   +4.67   28 |   +2.74   71 |  +34.72   70 |  South Carolina
  18  Kendall Dudley            =  +7.39      295  |   +4.61   30 |   +2.78   66 |  +43.68   22 |  Michigan
  19  Bryanna Preston           =  +7.29      298  |   +4.89   22 |   +2.40  117 |  +40.88   29 |  Texas
  20  Tajianna Roberts          =  +7.29      422  |   +4.70   27 |   +2.59   95 |  +32.25   99 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallas Loughridge         =  +7.24      304  |   +4.95   21 |   +2.29  142 |  +44.14   20 |  Michigan
  22  Yuting Deng               =  +7.24      344  |   +5.74    4 |   +1.50  406 |  +28.71  149 |  Oklahoma St.
  23  Jazzy Davidson            =  +7.16      379  |   +4.87   23 |   +2.28  146 |  +32.83   89 |  Southern California
  24  Jaloni Cambridge          =  +7.10      396  |   +5.31   10 |   +1.79  292 |  +27.44  171 |  Ohio St.
  25  Clara Strack              =  +7.09      277  |   +3.36   91 |   +3.72   13 |  +45.18   15 |  Kentucky
  26  Sarah Strong              =  +7.08      427  |   +3.78   57 |   +3.29   29 |  +16.12  488 |  UConn
  27  Agot Makeer               =  +7.07      328  |   +5.57    7 |   +1.50  401 |  +31.25  114 |  South Carolina
  28  Chloe Kitts               =  +7.06      284  |   +3.62   73 |   +3.44   23 |  +34.28   76 |  South Carolina
  29  Avery Howell              =  +7.00      354  |   +4.76   25 |   +2.24  156 |  +32.63   93 |  Washington
  30  MiLaysia Fulwiley         =  +6.88      303  |   +3.09  113 |   +3.79   11 |  +51.21    5 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jadyn Wooten              =  +6.86      403  |   +4.42   34 |   +2.44  111 |  +33.83   80 |  TCU
  32  Jenica Lewis              =  +6.84      331  |   +4.99   19 |   +1.85  273 |  +31.21  116 |  Notre Dame
  33  Berry Wallace             =  +6.82      296  |   +5.57    6 |   +1.25  522 |  +40.68   32 |  Illinois
  34  Mikayla Blakes            =  +6.76      433  |   +3.94   46 |   +2.82   63 |  +31.25  115 |  Vanderbilt
  35  Grace Grocholski          =  +6.73      380  |   +3.84   51 |   +2.90   51 |  +28.10  161 |  Minnesota
  36  Imari Berry               =  +6.72      357  |   +4.61   29 |   +2.11  194 |  +35.89   59 |  Louisville
  37  Jerzy Robinson            =  +6.62      265  |   +3.94   45 |   +2.68   78 |  +35.41   64 |  South Carolina
  38  Tianna Thompson           =  +6.54      323  |   +4.10   41 |   +2.44  112 |  +37.03   51 |  Baylor
  39  Ashlynn Shade             =  +6.54      383  |   +4.98   20 |   +1.56  377 |  +17.14  457 |  UConn
  40  Gabby Minus               =  +6.52      319  |   +3.79   56 |   +2.73   73 |  +32.44   96 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kylee Kitts               =  +6.49      323  |   +4.16   39 |   +2.33  132 |  +29.69  136 |  Ohio St.
  42  Donovyn Hunter            =  +6.47      344  |   +3.32   95 |   +3.16   36 |  +26.31  194 |  UCLA
  43  Trinity Turner            =  +6.46      395  |   +4.58   31 |   +1.88  262 |  +31.41  109 |  Baylor
  44  Samyha Suffren            =  +6.43      311  |   +3.99   43 |   +2.44  110 |  +31.20  117 |  Virginia Tech
  45  Jovana Popovic            =  +6.33      421  |   +3.10  111 |   +3.23   31 |  +15.02  524 |  UConn
  46  Riley Nelson              =  +6.30      232  |   +2.18  290 |   +4.12    4 |  +24.80  233 |  Duke
  47  Gal Raviv                 =  +6.29      438  |   +3.40   86 |   +2.89   52 |  +20.95  335 |  Miami (FL)
  48  Destiny Jackson           =  +6.27      209  |   +3.77   59 |   +2.50  102 |  +48.99    6 |  Illinois
  49  Mackenly Randolph         =  +6.24      279  |   +5.02   18 |   +1.22  544 |  +34.86   68 |  Louisville
  50  Kathy-Emma Otto           =  +6.24      232  |   +2.84  146 |   +3.39   25 |  +37.06   50 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Sayvia Sellers            =  +6.23      338  |   +4.27   36 |   +1.96  244 |  +31.95  100 |  Washington
  52  ZaKiyah Johnson           =  +6.20      334  |   +3.57   75 |   +2.62   87 |  +52.52    3 |  LSU
  53  Sienna Betts              =  +6.19      300  |   +2.56  205 |   +3.63   17 |  +27.22  177 |  UCLA
  54  Elif Istanbulluoglu       =  +6.17      295  |   +2.60  193 |   +3.58   18 |  +35.81   60 |  Louisville
  55  Monique Bobongie          =  +6.17      299  |   +3.00  121 |   +3.17   34 |  +34.45   75 |  Michigan St.
  56  KK Arnold                 =  +6.09      360  |   +3.04  116 |   +3.06   40 |  +17.33  451 |  UConn
  57  LeeLee Bell               =  +6.00      359  |   +2.93  132 |   +3.07   39 |  +27.80  163 |  Oklahoma
  58  Addy Nyemchek             =  +6.00      363  |   +3.98   44 |   +2.02  225 |  +25.65  205 |  Indiana
  59  Kennedy Smith             =  +5.99      353  |   +3.37   89 |   +2.62   90 |  +30.91  122 |  Southern California
  60  Sahara Williams           =  +5.97      399  |   +3.36   92 |   +2.62   91 |  +27.39  174 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Kaylene Smikle            =  +5.97      385  |   +3.83   53 |   +2.14  183 |  +28.12  159 |  Tennessee
  62  Laci Steele               =  +5.94      257  |   +2.05  325 |   +3.89    7 |  +29.58  137 |  Wisconsin
  63  Diana Collins             =  +5.93      276  |   +2.44  231 |   +3.49   20 |  +41.19   28 |  Kentucky
  64  Liv McGill                =  +5.92      338  |   +4.16   40 |   +1.76  299 |  +27.19  178 |  Oklahoma St.
  65  Laila Reynolds            =  +5.89      299  |   +2.23  274 |   +3.66   14 |  +46.69   10 |  LSU
  66  Kennedy Blair             =  +5.88      348  |   +3.52   79 |   +2.35  124 |  +31.28  113 |  Michigan St.
  67  Amiah Hargrove            =  +5.83      228  |   +2.01  339 |   +3.81   10 |  +40.53   34 |  Nebraska
  68  Kate Koval                =  +5.82      339  |   +3.87   50 |   +1.95  245 |  +32.85   88 |  Baylor
  69  Tilda Trygger             =  +5.81      292  |   +3.16  101 |   +2.65   82 |  +33.02   87 |  Washington
  70  Gretchen Dolan            =  +5.81      270  |   +3.56   76 |   +2.24  157 |  +40.69   31 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jade Tillman              =  +5.76      221  |   +3.74   62 |   +2.02  224 |  +34.89   67 |  Ole Miss
  72  Jordyn Jackson            =  +5.74      244  |   +3.63   72 |   +2.12  191 |  +31.73  104 |  Maryland
  73  Clara Bielefeld           =  +5.74      261  |   +2.21  277 |   +3.53   19 |  +37.49   48 |  TCU
  74  Zahirah Walton            =  +5.72      343  |   +3.02  118 |   +2.70   76 |  +21.72  308 |  West Virginia
  75  Jacy Abii                 =  +5.72      337  |   +3.50   80 |   +2.22  165 |  +30.03  132 |  Notre Dame
  76  Chazadi Wright            =  +5.70      396  |   +3.40   85 |   +2.29  143 |  +23.04  274 |  Iowa
  77  Addi Mack                 =  +5.64      365  |   +2.93  130 |   +2.71   74 |  +23.90  255 |  Maryland
  78  Leila Wells               =  +5.64      343  |   +2.73  161 |   +2.91   50 |  +28.45  154 |  Virginia Tech
  79  Alicia Tournebize         =  +5.63      146  |   +2.98  125 |   +2.66   81 |  +48.21    7 |  South Carolina
  80  Britt Prince              =  +5.60      300  |   +3.35   93 |   +2.25  154 |  +35.24   65 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Uche Izoje                =  +5.60      376  |   +2.74  157 |   +2.86   59 |  +20.22  358 |  Syracuse
  82  Asia Boone                =  +5.58      302  |   +3.14  104 |   +2.44  109 |  +39.21   39 |  Kentucky
  83  Favour Nwaedozi           =  +5.54      312  |   +3.56   77 |   +1.98  235 |  +28.34  155 |  Mississippi St.
  84  Anovia Sheals             =  +5.51      451  |   +3.16  100 |   +2.35  126 |  +11.93  641 |  George Mason
  85  Taylor Stremlow           =  +5.51      256  |   +3.73   63 |   +1.77  295 |  +27.65  166 |  Iowa
  86  Alayna West               =  +5.48      343  |   +3.02  117 |   +2.46  105 |  +34.03   78 |  Alabama
  87  Emely Rodriguez           =  +5.47      313  |   +1.74  420 |   +3.74   12 |  +20.82  341 |  Syracuse
  88  Solè Williams             =  +5.41      362  |   +3.70   65 |   +1.70  315 |  +21.64  311 |  Florida St.
  89  Courtney Ogden            =  +5.40      220  |   +2.04  330 |   +3.37   26 |  +42.35   26 |  Michigan
  90  Libby Fandel              =  +5.39      422  |   +3.47   81 |   +1.92  251 |  +14.51  540 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Milou van Vliet           =  +5.38      216  |   +3.42   84 |   +1.96  243 |  +22.75  282 |  Fairfield
  92  Zya Vann                  =  +5.35      269  |   +3.00  119 |   +2.35  127 |  +39.96   36 |  Texas
  93  Amarachi Kimpson          =  +5.34      396  |   +2.73  159 |   +2.61   92 |  +21.11  329 |  Miami (FL)
  94  KK Bransford              =  +5.34      298  |   +2.32  250 |   +3.02   41 |  +25.20  219 |  UCLA
  95  Taliyah Henderson         =  +5.33      308  |   +2.15  297 |   +3.19   33 |  +26.39  192 |  Clemson
  96  Gia Cooke                 =  +5.33      371  |   +3.81   54 |   +1.52  389 |  +20.58  347 |  West Virginia
  97  Madison St. Rose          =  +5.32      351  |   +4.77   24 |   +0.55 1056 |  +28.95  147 |  Notre Dame
  98  Fadima Tall               =  +5.31      409  |   +3.93   49 |   +1.39  457 |  +12.32  627 |  Princeton
  99  Kate Harpring             =  +5.31      376  |   +2.97  126 |   +2.33  131 |  +16.17  486 |  North Carolina
 100  Talaysia Cooper           =  +5.27      308  |   +1.80  400 |   +3.47   22 |  +28.71  148 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jessie-May Hall           =  +5.26      279  |   +4.53   32 |   +0.73  875 |  +31.83  101 |  TCU
 102  Tamar Singer              =  +5.25      428  |   +1.29  620 |   +3.96    6 |  +26.47  190 |  Butler
 103  Allison Weidner           =  +5.25      219  |   +2.87  141 |   +2.38  121 |  +38.78   40 |  Nebraska
 104  McKinna Brackens          =  +5.24      385  |   +3.77   60 |   +1.47  408 |  +26.24  195 |  Arizona St.
 105  Jessica Dimaro            =  +5.23      260  |   +2.24  269 |   +3.00   44 |  +30.47  127 |  Virginia Tech
 106  Aaliyah Crump             =  +5.19      259  |   +2.31  253 |   +2.88   53 |  +19.89  366 |  Duke
 107  Jada Eads                 =  +5.11      339  |   +2.80  151 |   +2.30  138 |  +24.67  238 |  Tennessee
 108  Brooklyn Stewart          =  +5.06      300  |   +2.94  129 |   +2.12  192 |  +29.24  141 |  Oklahoma
 109  Amari Whiting             =  +5.05      298  |   +1.72  425 |   +3.32   28 |  +24.87  229 |  Iowa
 110  Sara Sambolic             =  +5.03      163  |   +2.79  153 |   +2.24  160 |  +40.73   30 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Clara Silva               =  +5.03      339  |   +2.86  144 |   +2.17  176 |  +31.69  105 |  TCU
 112  Toby Fournier             =  +5.02      222  |   +2.45  227 |   +2.58   97 |  +21.09  331 |  Duke
 113  Theryn Hallock            =  +5.02      277  |   +2.53  214 |   +2.49  103 |  +31.81  102 |  Michigan St.
 114  Alana Obianozie           =  +5.02      308  |   +2.07  320 |   +2.94   47 |  +23.60  258 |  Louisiana Tech
 115  Jordan Lee                =  +4.99      364  |   +2.67  175 |   +2.32  134 |  +28.58  151 |  South Carolina
 116  Lizzy Spaight             =  +4.98      157  |   +2.62  186 |   +2.35  125 |  +45.98   12 |  Texas
 117  Devin Coppinger           =  +4.96      337  |   +3.81   55 |   +1.15  580 |  +29.11  145 |  Washington
 118  Ava Watson                =  +4.94      360  |   +2.53  213 |   +2.41  115 |  +23.68  257 |  Ohio St.
 119  Ava Heiden                =  +4.91      293  |   +1.90  367 |   +3.01   43 |  +25.18  220 |  Iowa
 120  Gisella Maul              =  +4.91      308  |   +3.12  107 |   +1.79  291 |  +25.14  225 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Savannah Swords           =  +4.90      272  |   +3.22   98 |   +1.69  323 |  +36.06   57 |  Kentucky
 122  McKenna Woliczko          =  +4.90      310  |   +4.17   38 |   +0.72  887 |  +25.35  216 |  Iowa
 123  Zakiya Stephenson         =  +4.90      341  |   +1.96  347 |   +2.93   49 |  +16.94  462 |  James Madison
 124  Ahnay Adams               =  +4.87      381  |   +2.63  184 |   +2.24  159 |  +20.70  345 |  Miami (FL)
 125  Natalie Kussow            =  +4.85      371  |   +3.73   64 |   +1.12  602 |  +25.66  204 |  Minnesota
 126  Tara Daye                 =  +4.81      395  |   +3.19   99 |   +1.62  351 |  +23.42  263 |  Rutgers
 127  Brihanna Crittendon       =  +4.79      197  |   +1.31  610 |   +3.48   21 |  +39.95   37 |  Texas
 128  Taissa Queiroz            =  +4.77      274  |   +1.83  389 |   +2.94   48 |  +21.02  333 |  North Carolina
 129  Shaila Nde                =  +4.77      410  |   +2.45  224 |   +2.32  135 |  +18.37  418 |  Kansas St.
 130  Laila Hull                =  +4.77      249  |   +2.50  218 |   +2.27  148 |  +22.03  300 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Moore             =  +4.76      283  |   +2.55  207 |   +2.21  167 |  +26.17  196 |  Tennessee
 132  Naomi Jones               =  +4.76      265  |   +2.93  133 |   +1.83  282 |  +32.66   91 |  Alabama
 133  Me'Arah O'Neal            =  +4.75      266  |   +1.89  371 |   +2.85   60 |  +40.57   33 |  Kentucky
 134  Lety Vasconcelos          =  +4.74      173  |   +1.75  418 |   +2.99   45 |  +45.45   14 |  Illinois
 135  Daniela Abies             =  +4.72      356  |   +3.12  106 |   +1.60  362 |  +20.23  357 |  St. John's (NY)
 136  Aaliyah Chavez            =  +4.71      354  |   +2.14  300 |   +2.57   98 |  +20.74  344 |  Oklahoma
 137  Madison Morson            =  +4.66      306  |   +1.71  431 |   +2.95   46 |  +25.95  199 |  Arizona St.
 138  Natalie Potts             =  +4.64      231  |   +3.13  105 |   +1.51  395 |  +36.46   55 |  Nebraska
 139  Jada Richard              =  +4.63      332  |   +2.36  242 |   +2.27  149 |  +26.34  193 |  Ole Miss
 140  Aaliyah Guyton            =  +4.63      254  |   +3.83   52 |   +0.79  831 |  +36.83   54 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Timea Gardiner            =  +4.62      278  |   +2.60  191 |   +2.02  222 |  +25.37  213 |  UCLA
 142  Lena Girardi              =  +4.62      357  |   +2.82  150 |   +1.79  290 |  +20.79  342 |  Utah
 143  Maddie Webber             =  +4.61      244  |   +3.36   90 |   +1.25  519 |  +37.77   45 |  Illinois
 144  Karlee White              =  +4.57      386  |   +3.37   88 |   +1.19  560 |   +8.30  837 |  Harvard
 145  Aniya Trent               =  +4.51      293  |   +2.66  177 |   +1.85  274 |  +27.81  162 |  Virginia Tech
 146  Skye Belker               =  +4.50      402  |   +1.67  446 |   +2.83   62 |  +11.59  656 |  Princeton
 147  Desiree Wooten            =  +4.49      458  |   +2.77  155 |   +1.72  312 |  +11.27  669 |  NC State
 148  Naomi White               =  +4.48      345  |   +2.61  189 |   +1.87  265 |  +23.33  266 |  Tennessee
 149  Maya Makalusky            =  +4.48      289  |   +2.87  142 |   +1.61  358 |  +27.68  165 |  Indiana
 150  Ashlyn Watkins            =  +4.48      247  |   +2.50  217 |   +1.98  236 |  +30.44  128 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Lanie Grant               =  +4.47      350  |   +3.93   48 |   +0.54 1059 |  +29.52  139 |  TCU
 152  Kate Sears                =  +4.46      300  |   +2.63  185 |   +1.83  284 |  +27.49  170 |  Virginia Tech
 153  Madison Francis           =  +4.45      338  |   +3.66   68 |   +0.79  835 |  +24.51  242 |  Mississippi St.
 154  Sophia Vital              =  +4.44      396  |   +2.34  247 |   +2.10  197 |  +15.31  510 |  Rhode Island
 155  Anna Minaeva              =  +4.44      232  |   +2.11  307 |   +2.33  133 |  +44.37   18 |  LSU
 156  Ayla McDowell             =  +4.41      106  |   +1.96  350 |   +2.45  107 |  +47.90    8 |  South Carolina
 157  Tianna Chambers           =  +4.41      333  |   +2.39  237 |   +2.01  227 |  +31.35  111 |  Alabama
 158  Edina Strausz             =  +4.36      288  |   +2.14  299 |   +2.22  164 |  +24.07  248 |  Tulane
 159  Ari Long                  =  +4.36      426  |   +2.90  136 |   +1.46  419 |  +16.25  483 |  Oregon
 160  Ace Austin                =  +4.35      461  |   +3.39   87 |   +0.96  719 |  +27.43  172 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Mackenzie Nelson          =  +4.32      386  |   +0.27 1315 |   +4.05    5 |  +21.84  304 |  Clemson
 162  Blanca Quinonez           =  +4.31      303  |   +1.30  615 |   +3.01   42 |  +13.60  572 |  UConn
 163  Bri McDaniel              =  +4.31      286  |   +1.97  346 |   +2.34  129 |  +19.70  373 |  Maryland
 164  Amori Jarrett             =  +4.30      248  |   +2.22  276 |   +2.08  201 |  +19.58  376 |  Rhode Island
 165  Nunu Agara                =  +4.28      330  |   +1.40  559 |   +2.88   54 |  +21.23  327 |  Maryland
 166  Chyra Evans               =  +4.24      306  |   +2.18  288 |   +2.06  210 |  +21.55  315 |  Utah
 167  Reese Beaty               =  +4.24      361  |   +2.66  176 |   +1.58  371 |  +23.38  265 |  Mississippi St.
 168  Kennedy Fauntleroy        =  +4.22      367  |   +2.95  128 |   +1.27  516 |  +22.09  299 |  Tennessee
 169  Kennedy Cambridge         =  +4.20      381  |   +1.04  751 |   +3.16   35 |  +22.18  298 |  Ohio St.
 170  Rashunda Jones            =  +4.19      396  |   +2.57  202 |   +1.62  353 |  +24.12  247 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Claire Johnson            =  +4.18      330  |   +2.65  181 |   +1.53  385 |  +17.35  449 |  Murray St.
 172  Isimenme Ozzy-Momodu      =  +4.17      225  |   +2.62  187 |   +1.55  380 |  +29.91  135 |  Oklahoma
 173  Chloe Briggs              =  +4.16      385  |   +1.97  345 |   +2.19  172 |  +11.38  665 |  California Baptist
 174  Mia Woolfolk              =  +4.15      336  |   +2.13  301 |   +2.01  228 |  +29.34  140 |  Vanderbilt
 175  Kailey Woolston           =  +4.15      378  |   +2.62  188 |   +1.53  384 |  +20.77  343 |  BYU
 176  Ashley Sofilkanich        =  +4.15      184  |   +1.91  364 |   +2.23  162 |  +42.81   24 |  Michigan
 177  Kennedie Shuler           =  +4.14      363  |   +2.99  123 |   +1.15  579 |   +9.28  776 |  Oregon St.
 178  Jess-Mine Zodia           =  +4.12      241  |   +1.76  415 |   +2.36  122 |  +21.64  310 |  Miami (FL)
 179  Brooklyn Meyer            =  +4.12      278  |   +3.93   47 |   +0.19 1401 |   +5.44 1048 |  South Dakota St.
 180  Madison Greene            =  +4.12      257  |   +1.83  391 |   +2.29  145 |  +31.79  103 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Leah Macy                 =  +4.11      383  |   +2.46  221 |   +1.65  338 |  +25.41  212 |  Notre Dame
 182  Brinley Cannon            =  +4.10      337  |   +2.45  226 |   +1.65  340 |  +21.45  318 |  BYU
 183  Audi Crooks               =  +4.08      348  |   +2.56  204 |   +1.52  393 |  +22.87  280 |  Oklahoma St.
 184  Judit Valero              =  +4.07      350  |   +0.85  871 |   +3.21   32 |  +26.90  183 |  Butler
 185  Mykelle Richards          =  +4.06      183  |   +1.22  654 |   +2.84   61 |  +37.02   52 |  Alabama
 186  Autumn Fleary             =  +4.06      235  |   +2.03  333 |   +2.03  220 |  +18.15  428 |  Duke
 187  Lara Somfai               =  +4.06      311  |   +2.10  310 |   +1.96  242 |  +31.64  106 |  TCU
 188  Rylie Theuerkauf          =  +4.04      294  |   +2.18  287 |   +1.86  269 |  +27.06  180 |  Tennessee
 189  Reese Ross                =  +4.04      339  |   +2.68  172 |   +1.36  468 |  +30.08  130 |  Baylor
 190  Malia Samuels             =  +4.04      368  |   +1.94  357 |   +2.10  199 |  +22.51  291 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Hilke Feldrappe           =  +4.03      391  |   +1.41  550 |   +2.62   89 |   +9.54  756 |  Columbia
 192  Taylor Feldman            =  +4.03      158  |   +1.95  354 |   +2.07  207 |  +25.56  207 |  High Point
 193  Qadence Samuels           =  +4.02      425  |   +2.67  173 |   +1.35  471 |  +10.17  723 |  NC State
 194  Ja'Mia Harris             =  +4.02      308  |   +1.15  683 |   +2.87   56 |  +16.83  464 |  Auburn
 195  Ryann Bennett             =  +4.01      222  |   +2.96  127 |   +1.05  648 |  +30.23  129 |  Southern California
 196  Julia Scott               =  +4.00      194  |   +2.59  195 |   +1.41  444 |  +29.56  138 |  Clemson
 197  Kennadi Williams          =  +4.00      214  |   +1.21  659 |   +2.79   64 |  +34.97   66 |  Nebraska
 198  Ayanna-Sarai Darrington   =  +4.00      194  |   +2.16  293 |   +1.83  280 |  +31.16  118 |  Arizona St.
 199  Sara Okeke                =  +3.98      262  |   +3.78   58 |   +0.20 1390 |  +32.61   94 |  Southern California
 200  Avary Cain                =  +3.98      383  |   +3.24   97 |   +0.74  871 |  +16.80  468 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Giselle Janowski          =  +3.98      213  |   +1.78  410 |   +2.20  170 |  +25.57  206 |  Wisconsin
 202  Cassie Gallagher          =  +3.97      366  |   +2.54  210 |   +1.43  434 |   +8.12  853 |  Marshall
 203  Meredith Venner           =  +3.97      230  |   +3.00  120 |   +0.97  710 |  +31.35  110 |  Pittsburgh
 204  Delaney Thomas            =  +3.97      216  |   +1.67  441 |   +2.29  144 |  +19.23  388 |  Duke
 205  Melissa Guillet           =  +3.95      274  |   +3.53   78 |   +0.42 1171 |  +24.83  231 |  Mississippi St.
 206  Ambrosia Cole             =  +3.91      394  |   +1.47  523 |   +2.44  108 |  +14.41  546 |  Texas Tech
 207  Tzoana Tampakou           =  +3.91      239  |   +1.78  409 |   +2.13  189 |  +21.80  306 |  Kansas St.
 208  Sienna Harvey             =  +3.89      374  |   +1.92  363 |   +1.98  237 |  +19.04  393 |  Iowa St.
 209  Diawna Carter-Hartley     =  +3.89      245  |   +2.65  180 |   +1.24  535 |  +12.99  601 |  Xavier
 210  Logan Nissley             =  +3.88      162  |   +2.90  134 |   +0.98  701 |  +34.20   77 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Carys Baker               =  +3.88      315  |   +1.80  397 |   +2.08  206 |  +31.30  112 |  Louisville
 212  Sydney Benally            =  +3.87      345  |   +2.23  270 |   +1.63  346 |  +22.23  296 |  BYU
 213  Saniya Jackson            =  +3.85      377  |   +1.72  430 |   +2.13  186 |  +25.16  223 |  Butler
 214  Mara Braun                =  +3.84      381  |   +2.90  135 |   +0.94  737 |  +23.59  259 |  Minnesota
 215  Alexia Weaver             =  +3.83      365  |   +2.06  323 |   +1.78  293 |  +18.05  432 |  Louisiana Tech
 216  Caliyah DeVillasee        =  +3.83      390  |   +2.54  212 |   +1.30  499 |  +11.30  668 |  Cincinnati
 217  Elsa Lemmilä              =  +3.83      308  |   +1.08  727 |   +2.75   68 |  +23.56  261 |  Ohio St.
 218  Bella Hines               =  +3.83      259  |   +1.77  412 |   +2.06  212 |  +33.24   85 |  TCU
 219  Justine Loubens           =  +3.82      101  |   +1.68  440 |   +2.14  184 |  +44.02   21 |  South Carolina
 220  Olivia Hutcherson         =  +3.82      373  |   +1.59  481 |   +2.23  163 |   +9.93  736 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Tjasa Turnsek             =  +3.81      325  |   +1.74  421 |   +2.07  208 |  +19.73  372 |  Iowa St.
 222  Meredith Mayes            =  +3.81      154  |   +2.21  279 |   +1.60  364 |  +24.71  236 |  Abilene Christian
 223  Kylie Torrence            =  +3.80      291  |   +1.10  717 |   +2.70   77 |  +31.58  107 |  Alabama
 224  Jordan Marshall           =  +3.78      349  |   +1.03  755 |   +2.75   69 |  +19.60  375 |  Louisiana Tech
 225  Lola Lampley              =  +3.77      210  |   +1.79  404 |   +1.98  234 |  +42.80   25 |  LSU
 226  Mecailin Marshall         =  +3.77      266  |   +2.21  280 |   +1.56  376 |  +18.80  407 |  Colorado
 227  Shawnee Nordstrom         =  +3.76      311  |   +2.54  211 |   +1.22  546 |  +13.56  574 |  LMU (CA)
 228  Khamil Pierre             =  +3.76      433  |   +3.09  112 |   +0.66  943 |  +10.18  721 |  NC State
 229  Lucia Yenes               =  +3.75      278  |   +2.98  124 |   +0.78  849 |  +13.35  583 |  San Francisco
 230  Alex-Anne Bessette        =  +3.75      234  |   +2.83  149 |   +0.92  742 |  +22.55  289 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Kennedy Simpson           =  +3.74      198  |   +2.17  292 |   +1.57  374 |  +30.85  123 |  Tulane
 232  Shay Bollin               =  +3.73      218  |   +2.09  312 |   +1.65  339 |  +25.99  198 |  Wisconsin
 233  Tanja Valancic            =  +3.73      359  |   +2.41  233 |   +1.32  489 |   +2.76 1266 |  Washington St.
 234  Sophie Burrows            =  +3.73      269  |   +3.65   71 |   +0.09 1508 |  +18.90  398 |  North Carolina
 235  Fliss Henderson           =  +3.73      358  |   +2.27  261 |   +1.45  422 |   +7.95  864 |  Columbia
 236  Jana Sallman              =  +3.73      217  |   +1.82  393 |   +1.90  257 |  +14.86  527 |  Grand Canyon
 237  Lola Donez                =  +3.72      275  |   +1.40  556 |   +2.31  137 |  +19.38  383 |  Fresno St.
 238  Lay Fantroy               =  +3.71      329  |   +1.37  571 |   +2.34  128 |  +24.06  249 |  Texas St.
 239  Jasmine Brown-Hagger      =  +3.71      240  |   +2.13  303 |   +1.58  370 |  +36.99   53 |  Illinois
 240  Kennedy Klick             =  +3.70      191  |   +2.99  122 |   +0.71  897 |  +28.49  153 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Gianna Corbitt            =  +3.70      288  |   +1.40  558 |   +2.30  140 |  +20.06  363 |  Miami (FL)
 242  Fatou Diakite             =  +3.70      299  |   +2.78  154 |   +0.92  745 |  +17.47  446 |  South Fla.
 243  Ny'Ceara Pryor            =  +3.70      411  |   +2.38  240 |   +1.32  490 |  +17.54  443 |  St. John's (NY)
 244  Cearah Parchment          =  +3.69      166  |   +2.65  182 |   +1.05  649 |  +38.28   43 |  Illinois
 245  Laia Conesa               =  +3.69      310  |   +2.61  190 |   +1.09  622 |  +19.88  367 |  Utah
 246  Kiyomi McMiller           =  +3.69      283  |   +2.05  326 |   +1.64  343 |  +12.63  613 |  Florida
 247  Olivia Vukosa             =  +3.69      203  |   +0.55 1087 |   +3.14   37 |  +16.80  467 |  UConn
 248  Adriana Díaz              =  +3.69      198  |   +3.66   66 |   +0.02 1572 |  +26.52  189 |  Ohio St.
 249  Taliah Scott              =  +3.68      382  |   +3.11  109 |   +0.57 1023 |  +27.52  169 |  Baylor
 250  Mia Pauldo                =  +3.68      480  |   +2.73  160 |   +0.95  725 |  +19.37  385 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Claire O'Connor           =  +3.68      193  |   +2.22  275 |   +1.45  421 |  +22.33  295 |  Colorado
 252  Tori Oehrlein             =  +3.67      231  |   +3.42   83 |   +0.26 1337 |  +26.55  188 |  Minnesota
 253  Hannah Chicken            =  +3.67      301  |   +1.73  422 |   +1.93  250 |  +17.06  461 |  Illinois St.
 254  Camille Williams          =  +3.66      128  |   +2.83  148 |   +0.83  798 |  +44.32   19 |  TCU
 255  Kymora Johnson            =  +3.66      420  |   +3.59   74 |   +0.06 1532 |  +11.34  666 |  Virginia
 256  Gina Garcia               =  +3.66      404  |   +2.74  158 |   +0.92  747 |  +16.69  470 |  Kansas St.
 257  Kennedy Sanders           =  +3.65      280  |   +2.11  306 |   +1.54  382 |  +18.31  422 |  Colorado
 258  Maddi Stewart             =  +3.64      163  |   +0.99  775 |   +2.65   83 |  +37.88   44 |  Nebraska
 259  Stailee Heard             =  +3.64      400  |   +2.70  167 |   +0.94  729 |  +20.58  348 |  Oklahoma St.
 260  Mary Moses Amaniyo        =  +3.63      273  |   +1.24  646 |   +2.40  118 |   +9.95  735 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Nya Smith                 =  +3.63      397  |   +2.25  266 |   +1.38  461 |  +18.49  415 |  Georgia
 262  Taryn Barbot              =  +3.63      417  |   +2.64  183 |   +0.99  692 |  +23.10  273 |  Pittsburgh
 263  Ariyana Cradle            =  +3.63      217  |   +1.80  399 |   +1.83  283 |  +31.10  119 |  Louisville
 264  Danyella Mporokoso        =  +3.62      306  |   +3.66   69 |   -0.04 1627 |  +17.36  448 |  Illinois St.
 265  Nevaeh Jackson            =  +3.62      402  |   +1.50  512 |   +2.12  190 |  +24.68  237 |  Butler
 266  Jordan Speiser            =  +3.61      360  |   +2.30  255 |   +1.31  494 |  +22.37  293 |  Oklahoma
 267  Trinity Jones             =  +3.59      296  |   +0.88  858 |   +2.71   75 |  +20.37  354 |  Maryland
 268  Savannah Catalon          =  +3.58      439  |   +1.33  597 |   +2.25  155 |   +2.79 1263 |  Seton Hall
 269  Ashlyn Koupal             =  +3.57      219  |   +2.60  192 |   +0.97  704 |  +32.25   98 |  Nebraska
 270  Vernell Atamah            =  +3.56      196  |   +1.92  360 |   +1.64  345 |  +37.75   46 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Kenzie Hare               =  +3.56      385  |   +2.20  283 |   +1.36  467 |  +21.41  319 |  Indiana
 272  Evalyse Cole              =  +3.55      287  |   +0.92  831 |   +2.63   86 |   +7.86  869 |  Toledo
 273  Addison Bjorn             =  +3.55      196  |   +3.15  103 |   +0.40 1186 |  +37.52   47 |  Texas
 274  Divine Tumba              =  +3.53      202  |   +1.96  351 |   +1.57  375 |  +22.90  279 |  West Virginia
 275  Oluchi Okananwa           =  +3.51      324  |   +2.93  131 |   +0.58 1009 |  +18.85  403 |  Maryland
 276  Jhai Johnson              =  +3.51      213  |   +1.85  384 |   +1.66  337 |  +33.07   86 |  Vanderbilt
 277  Camdyn Nelson             =  +3.49      438  |   +2.88  139 |   +0.61  988 |   +8.14  847 |  Northwestern
 278  Rachael Okokoh            =  +3.48      176  |   +0.81  900 |   +2.66   80 |  +32.76   90 |  Ole Miss
 279  Ruby Perkins              =  +3.47      342  |   +1.01  767 |   +2.46  106 |  +21.10  330 |  California
 280  Filipa Barros             =  +3.47      363  |   +2.55  209 |   +0.92  744 |  +17.64  440 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Zoe Best                  =  +3.46      299  |   +1.40  554 |   +2.06  211 |   +7.38  902 |  Charlotte
 282  Rusne Augustinaite        =  +3.46      248  |   +1.21  661 |   +2.25  153 |  +24.80  232 |  Clemson
 283  Marta Llompart            =  +3.46      405  |   +2.21  278 |   +1.25  524 |  +13.20  593 |  Houston
 284  Nevaeh Foster             =  +3.45      329  |   +1.34  592 |   +2.10  196 |  +12.59  614 |  UIC
 285  Marya Boiko               =  +3.44      146  |   +1.36  576 |   +2.08  204 |  +35.99   58 |  Maryland
 286  Addison Baxter            =  +3.44      318  |   +1.53  503 |   +1.91  254 |  +13.15  594 |  Miami (OH)
 287  Tatum Greene              =  +3.44      323  |   +1.35  587 |   +2.09  200 |  +20.06  362 |  Florida St.
 288  Katie Fiso                =  +3.41      489  |   +4.30   35 |   -0.89 2467 |  +13.54  575 |  Oregon
 289  Savannah Henderson        =  +3.41      305  |   +2.84  147 |   +0.57 1024 |  +20.82  340 |  Florida St.
 290  Shania James              =  +3.39      352  |   +1.23  650 |   +2.17  177 |  +12.69  611 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Brooke Moore              =  +3.39      205  |   +1.42  548 |   +1.97  238 |  +24.49  243 |  St. John's (NY)
 292  Janeya Grant              =  +3.39      319  |   +0.99  776 |   +2.39  120 |  +18.83  404 |  St. John's (NY)
 293  Milan Brown               =  +3.38      350  |   +0.64 1019 |   +2.74   72 |  +17.25  454 |  Georgia
 294  Nevaeh Thomas             =  +3.38      342  |   +2.30  256 |   +1.08  623 |  +15.54  502 |  Illinois St.
 295  Dionna Gray               =  +3.37      213  |   +0.03 1539 |   +3.35   27 |  +18.20  427 |  Arizona
 296  Anaya Hardy               =  +3.34      304  |   +1.63  464 |   +1.71  314 |  +25.53  208 |  Notre Dame
 297  Brooke Quarles-Daniels    =  +3.33      106  |   +1.49  519 |   +1.84  277 |  +39.21   38 |  South Carolina
 298  Jessica Peterson          =  +3.33      301  |   +0.75  939 |   +2.58   96 |  +15.21  515 |  Auburn
 299  Ellie Brueggemann         =  +3.33      212  |   +4.00   42 |   -0.67 2281 |  +23.26  268 |  Oklahoma St.
 300  Rhyan Mogel               =  +3.32      276  |   +1.30  614 |   +2.02  223 |  +10.98  685 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Emma Risch                =  +3.32      278  |   +2.16  296 |   +1.16  577 |  +19.56  377 |  Florida St.
 302  Brynn McGaughy            =  +3.32      290  |   +2.48  219 |   +0.84  790 |  +28.12  160 |  Washington
 303  Taryn Sides               =  +3.31      457  |   +0.71  969 |   +2.60   93 |  +15.42  508 |  Kansas St.
 304  Elodie Lutbert            =  +3.30      335  |   +2.19  284 |   +1.11  608 |  +14.68  534 |  Houston
 305  Jade Weathersby           =  +3.30      205  |   +1.83  390 |   +1.47  415 |  +13.34  584 |  Florida
 306  Sofia Ceppellotti         =  +3.29      372  |   +2.08  317 |   +1.22  548 |  +22.94  277 |  Texas St.
 307  Erica Gribble             =  +3.28       99  |   +2.18  289 |   +1.11  609 |  +33.51   84 |  Virginia
 308  Madison O'Connor          =  +3.28      145  |   +0.60 1042 |   +2.68   79 |  +14.86  528 |  Montana St.
 309  Talexa Weeter             =  +3.28      176  |   +1.27  632 |   +2.00  231 |  +28.33  156 |  Oklahoma St.
 310  Zennia Thomas             =  +3.27      271  |   +2.41  232 |   +0.86  778 |  +24.72  235 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Olivia Jones              =  +3.27      379  |   +2.46  223 |   +0.81  817 |   +6.98  937 |  Harvard
 312  Lainie Douglas            =  +3.27      298  |   +2.30  254 |   +0.97  706 |  +11.20  672 |  Missouri St.
 313  Trista Fayta              =  +3.25      352  |   +2.07  322 |   +1.18  569 |  +14.65  535 |  Illinois St.
 314  Jailyn Banks              =  +3.24      290  |   +1.31  612 |   +1.94  249 |  +18.81  406 |  Georgia
 315  Ehis Etute                =  +3.24      414  |   +3.66   67 |   -0.42 2037 |  +14.91  526 |  Oregon
 316  Alicia Newell             =  +3.23      353  |   +1.83  386 |   +1.39  453 |   +7.15  916 |  George Washington
 317  Jana El Alfy              =  +3.23      152  |   +1.54  501 |   +1.68  324 |  +21.69  309 |  UConn
 318  Kierra Morrow             =  +3.22      249  |   +0.88  856 |   +2.33  130 |  +10.48  706 |  Elon
 319  Aneisha Scott             =  +3.21      385  |   +2.87  143 |   +0.34 1238 |  +15.27  511 |  Richmond
 320  Aryss Macktoon            =  +3.20      177  |   +1.44  538 |   +1.76  296 |  +26.65  186 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Dakota Howard             =  +3.19      270  |   +1.05  742 |   +2.14  185 |  +20.99  334 |  Georgia
 322  Kalysta Martin            =  +3.18      223  |   +1.51  509 |   +1.67  331 |  +10.85  690 |  North Texas
 323  Khyala Ngodu              =  +3.18      287  |   +1.57  489 |   +1.61  355 |  +18.64  409 |  West Virginia
 324  Meeyah Green              =  +3.18      179  |   +2.16  294 |   +1.02  670 |  +27.29  176 |  Clemson
 325  Keziah Lofton             =  +3.18      100  |   +0.98  788 |   +2.20  168 |  +46.51   11 |  Oklahoma
 326  Kassie Ingram             =  +3.17      292  |   +1.34  593 |   +1.83  281 |   +9.30  773 |  Marshall
 327  Payton Hull               =  +3.17      240  |   +1.85  385 |   +1.32  486 |  +18.34  420 |  Abilene Christian
 328  Fatmata Janneh            =  +3.17      313  |   +2.44  230 |   +0.73  876 |  +22.83  281 |  Tennessee
 329  Erin Woodson              =  +3.16      214  |   +2.34  248 |   +0.83  799 |  +17.53  444 |  Abilene Christian
 330  Macie Phifer              =  +3.14      262  |   +1.01  766 |   +2.13  187 |  +20.90  338 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Aiyana Mitchell           =  +3.14      235  |   +1.50  513 |   +1.64  344 |  +29.07  146 |  Vanderbilt
 332  Katie Collins             =  +3.14      343  |   +2.38  238 |   +0.76  860 |  +10.16  724 |  Penn
 333  Olivia Hamlin             =  +3.14      385  |   +2.69  169 |   +0.45 1143 |  +19.42  381 |  BYU
 334  Arisa Ihara               =  +3.13      331  |   +2.68  171 |   +0.45 1135 |  +16.58  474 |  Richmond
 335  Ruby Whitehorn            =  +3.13      373  |   +1.79  402 |   +1.34  476 |  +22.92  278 |  Arizona St.
 336  Anya McKenzie             =  +3.13      190  |   +1.72  426 |   +1.41  447 |  +16.67  472 |  New Hampshire
 337  Achol Akot                =  +3.11      270  |   +1.81  394 |   +1.31  495 |  +14.71  533 |  North Carolina
 338  Chloe Sotell              =  +3.11      144  |   +1.82  392 |   +1.29  510 |  +37.16   49 |  Maryland
 339  Rainey Welson             =  +3.11      229  |   +1.19  665 |   +1.92  253 |  +20.10  360 |  Maryland
 340  Nikki Kerstein            =  +3.11      184  |   +1.35  586 |   +1.75  301 |  +27.54  168 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Edie Clarke               =  +3.11      272  |   +0.83  890 |   +2.28  147 |  +19.37  384 |  Clemson
 342  Aliyahna Morris           =  +3.11      332  |   +2.08  316 |   +1.03  661 |  +10.36  714 |  Arizona
 343  Emilee Fox                =  +3.10      277  |   +3.75   61 |   -0.64 2256 |   +4.09 1155 |  South Dakota St.
 344  Jordin Blackmon           =  +3.09      282  |   +1.39  560 |   +1.69  319 |  +17.98  434 |  Rice
 345  Marley Washenitz          =  +3.09      240  |   +2.72  163 |   +0.36 1220 |   +6.96  939 |  UNLV
 346  Alisa Williams            =  +3.08      213  |   +1.58  485 |   +1.50  400 |  +24.64  240 |  Indiana
 347  Rylee Little              =  +3.08      227  |   +1.92  361 |   +1.16  576 |  +23.23  270 |  Utah
 348  Adaline Sheplee           =  +3.08      304  |   +2.40  234 |   +0.68  933 |  +18.57  411 |  Wisconsin
 349  Taylor Barbot             =  +3.07      375  |   +2.35  246 |   +0.73  880 |  +23.04  275 |  Pittsburgh
 350  Grace Oliver              =  +3.06      293  |   +2.25  265 |   +0.81  813 |  +10.68  697 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Addison Harris            =  +3.06      180  |   -0.04 1602 |   +3.10   38 |  +10.72  694 |  Montana St.
 352  Ellie Muller              =  +3.05      267  |   +3.15  102 |   -0.10 1677 |  +16.67  471 |  Missouri
 353  Nuria Jurjo               =  +3.04      265  |   +1.14  691 |   +1.90  258 |  +16.07  489 |  Miami (OH)
 354  Reychel Douglas           =  +3.02      166  |   +1.02  762 |   +2.01  229 |  +21.90  303 |  Rice
 355  Ahrray Young              =  +3.02      278  |   +1.05  743 |   +1.97  239 |   +9.25  779 |  UC Irvine
 356  Nene Ndiaye               =  +3.02      393  |   +2.48  220 |   +0.54 1060 |  +20.06  361 |  Oklahoma St.
 357  Keanna Salave'a           =  +3.01      249  |   +1.15  680 |   +1.87  268 |  +17.74  439 |  Idaho
 358  Reniya Kelly              =  +3.01      348  |   +1.71  432 |   +1.30  496 |  +12.15  633 |  North Carolina
 359  Jill Jekot                =  +3.00      263  |   +2.23  271 |   +0.77  855 |   +1.81 1330 |  Saint Joseph's
 360  Gigi Bower                =  +3.00      164  |   +1.58  487 |   +1.42  437 |  +11.32  667 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jamison Philip            =  +3.00      176  |   +0.69  984 |   +2.30  139 |  +12.46  620 |  Montana St.
 362  Bralyah Miller            =  +2.99      119  |   +2.24  268 |   +0.75  864 |  +18.41  416 |  North Texas
 363  Ashley Knox               =  +2.98      111  |   +2.11  309 |   +0.87  775 |  +26.60  187 |  Auburn
 364  Clare Coyle               =  +2.98      369  |   +1.05  740 |   +1.92  252 |  +12.77  606 |  Furman
 365  Stefanie Ingram           =  +2.97      365  |   +2.21  281 |   +0.77  856 |  +14.60  538 |  South Fla.
 366  Emma Broliron             =  +2.97      171  |   +1.39  565 |   +1.58  369 |  +28.22  158 |  Michigan St.
 367  Journey Houston           =  +2.97      227  |   +2.31  252 |   +0.66  946 |  +21.35  321 |  Iowa
 368  Lainey Spear              =  +2.96      231  |   +1.87  379 |   +1.09  617 |  +11.83  644 |  Portland
 369  Lili Krasovec             =  +2.96      310  |   +0.80  908 |   +2.16  179 |  +25.35  215 |  Butler
 370  Leah Harmon               =  +2.96      275  |   +1.95  352 |   +1.00  682 |  +25.27  217 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Josephine Fontana         =  +2.96      287  |   +1.61  468 |   +1.34  473 |  +18.02  433 |  Richmond
 372  Bonnie Deas               =  +2.94      219  |   +1.00  772 |   +1.94  246 |  +23.94  253 |  UCLA
 373  Addison Deal              =  +2.94      320  |   +3.06  115 |   -0.12 1699 |  +19.49  380 |  Wisconsin
 374  Albina Syla               =  +2.93      235  |   +1.86  382 |   +1.07  635 |  +24.65  239 |  California
 375  Aga Makurat               =  +2.92      377  |   +1.60  471 |   +1.31  491 |  +17.26  453 |  Florida St.
 376  Bree Robinson             =  +2.91      386  |   +0.56 1076 |   +2.36  123 |  +11.83  645 |  James Madison
 377  Mailien Rolf              =  +2.91      325  |   +1.50  514 |   +1.41  442 |  +11.90  642 |  SMU
 378  Kendall Puryear           =  +2.91      297  |   +1.39  564 |   +1.52  388 |  +13.74  567 |  South Fla.
 379  Hope Hassmann             =  +2.90      313  |   +2.56  203 |   +0.34 1237 |  +15.22  514 |  Idaho
 380  Khady Leye                =  +2.90      354  |   +3.33   94 |   -0.43 2043 |   +8.93  806 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Breanna Williams          =  +2.90      206  |   +2.85  145 |   +0.04 1547 |  +16.50  476 |  Arizona
 382  Taylor Barnes             =  +2.89      357  |   +1.43  541 |   +1.47  416 |  +20.27  356 |  California
 383  Shannon Dowell            =  +2.89      304  |   +1.22  652 |   +1.67  330 |  +19.52  379 |  California
 384  Maysen Hill               =  +2.88      280  |   +1.89  375 |   +0.99  691 |  +27.13  179 |  Pittsburgh
 385  Jayda Brown               =  +2.87      240  |   +0.25 1338 |   +2.62   88 |  +24.56  241 |  Tulane
 386  Grace McCallop            =  +2.86      199  |   +0.81  898 |   +2.05  215 |  +21.62  312 |  Arkansas
 387  Ines Noguero              =  +2.86      303  |   +1.92  362 |   +0.94  732 |   +4.46 1121 |  Georgia Tech
 388  Anete Adler               =  +2.85      107  |   +1.80  396 |   +1.05  650 |  +27.06  181 |  Colorado
 389  Gracie Merkle             =  +2.85      231  |   +2.08  314 |   +0.77  858 |  +25.27  218 |  Minnesota
 390  Ashanti Fox               =  +2.83      363  |   +1.69  438 |   +1.15  582 |   +7.00  933 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Laura Williams            =  +2.83      192  |   +0.19 1395 |   +2.64   85 |  +26.71  185 |  Southern California
 392  Meghan Andersen           =  +2.82      355  |   +1.76  414 |   +1.06  641 |   +8.78  811 |  Fairfield
 393  Prasayus Notoa            =  +2.81      305  |   +1.71  433 |   +1.11  607 |  +20.18  359 |  BYU
 394  Samantha Voll             =  +2.81      258  |   +1.36  580 |   +1.45  423 |   +7.40  900 |  St. Thomas (MN)
 395  Mia Moore                 =  +2.81      370  |   +1.31  609 |   +1.50  402 |  +18.50  414 |  Clemson
 396  Maddyn Greenway           =  +2.81      190  |   +1.56  493 |   +1.24  528 |  +35.80   61 |  Kentucky
 397  Maya Hernandez            =  +2.81      293  |   +1.26  639 |   +1.55  378 |  +11.68  652 |  LMU (CA)
 398  Mataya Gayle              =  +2.80      340  |   +2.71  166 |   +0.10 1498 |   +9.46  762 |  Penn
 399  Mya Babbitt               =  +2.80      279  |   +2.11  308 |   +0.69  916 |  +19.56  378 |  Iowa St.
 400  Emily Fisher              =  +2.80      167  |   +0.85  873 |   +1.94  247 |  +30.91  121 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Candy Edokpaigbe          =  +2.79      399  |   +1.27  630 |   +1.52  391 |   +8.93  805 |  San Francisco
 402  Pania Davis               =  +2.79      131  |   +1.95  355 |   +0.84  787 |  +34.78   69 |  Southern California
 403  Callin Hake               =  +2.79      312  |   +1.65  457 |   +1.14  586 |  +19.22  389 |  Oklahoma St.
 404  Rhema Collins             =  +2.79      250  |   +1.90  370 |   +0.89  760 |  +13.38  581 |  Texas Tech
 405  Maggie Mendelson          =  +2.79      281  |   +0.38 1219 |   +2.41  116 |   +9.77  742 |  Pepperdine
 406  Syvannah Dawson           =  +2.77      261  |   +2.36  244 |   +0.41 1182 |  +19.01  394 |  St. John's (NY)
 407  Lulu Twidale              =  +2.76      365  |   +1.83  387 |   +0.93  739 |  +19.32  386 |  California
 408  Nyla Brooks               =  +2.75      426  |   +2.29  257 |   +0.46 1128 |  +11.84  643 |  North Carolina
 409  Aurora Sørbye             =  +2.75      336  |   +2.74  156 |   +0.01 1584 |  +13.24  592 |  Wake Forest
 410  Cali Smallwood            =  +2.75      194  |   +2.58  199 |   +0.17 1421 |  +25.14  226 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jacey Boesel              =  +2.75      230  |   +1.65  458 |   +1.10  614 |  +16.72  469 |  Idaho
 412  Johnea Donahue            =  +2.74      393  |   +3.07  114 |   -0.32 1927 |   +8.14  848 |  Georgetown
 413  Ally Sweeney              =  +2.74      414  |   +2.72  164 |   +0.02 1573 |  +14.02  558 |  Richmond
 414  Ayanna Franks             =  +2.74      296  |   +1.89  373 |   +0.85  786 |   +5.82 1019 |  Massachusetts
 415  Jaya McClure              =  +2.73       98  |   +0.99  781 |   +1.75  302 |  +22.33  294 |  Miami (OH)
 416  Alicia Courthiau          =  +2.73      306  |   +2.09  311 |   +0.63  963 |  +17.33  452 |  Wisconsin
 417  EJ Bender                 =  +2.73      179  |   +2.66  178 |   +0.07 1523 |   +6.98  938 |  Villanova
 418  Skylar Forbes             =  +2.72      343  |   +2.18  291 |   +0.54 1062 |  +16.49  477 |  West Virginia
 419  Dora Toman                =  +2.71      274  |   +1.53  504 |   +1.18  565 |  +19.08  392 |  Tulsa
 420  Raina Tomasicka           =  +2.71      291  |   +0.66 1015 |   +2.05  213 |  +14.16  555 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Delanie Hill              =  +2.71      359  |   +2.00  341 |   +0.71  894 |  +13.11  597 |  Rhode Island
 422  Moriah Murray             =  +2.70      348  |   +2.67  174 |   +0.04 1558 |  +11.51  660 |  Florida
 423  Halle Vice                =  +2.70       98  |   +1.26  637 |   +1.44  428 |  +25.90  200 |  Marquette
 424  Kayla Nelms               =  +2.70      192  |   +3.12  108 |   -0.42 2036 |  +29.15  144 |  Baylor
 425  Mekhia Chase              =  +2.69      307  |   +2.27  260 |   +0.42 1167 |  +16.27  482 |  Fresno St.
 426  Riley Makalusky           =  +2.68      197  |   +1.34  595 |   +1.34  477 |  +23.99  252 |  Tennessee
 427  Blessing Adebanjo         =  +2.66      219  |   +0.36 1234 |   +2.30  141 |  +21.35  322 |  Georgia
 428  Emily McElmurry           =  +2.65      286  |   +1.99  344 |   +0.66  945 |  +10.07  731 |  Eastern Wash.
 429  Jocelyn Faison            =  +2.65      196  |   +0.81  904 |   +1.84  275 |  +21.56  314 |  Iowa
 430  Ines Garcia Monje         =  +2.65      189  |   +0.87  863 |   +1.78  294 |  +12.48  618 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Kaylah Turner             =  +2.65      335  |   +2.60  194 |   +0.05 1540 |   +6.21  991 |  Temple
 432  Maya Foz                  =  +2.64      267  |   +1.46  529 |   +1.19  563 |   +9.41  767 |  Grand Canyon
 433  Caitlin Kramer            =  +2.64      367  |   +1.39  562 |   +1.25  526 |  +15.07  522 |  Colorado St.
 434  Saniyah Craig             =  +2.64      321  |   +2.03  334 |   +0.60  989 |   +6.88  947 |  Temple
 435  Adeang Ring               =  +2.63      180  |   +1.42  546 |   +1.21  552 |  +14.81  532 |  Virginia
 436  Amayah Garcia             =  +2.63      221  |   +2.08  315 |   +0.55 1054 |  +25.77  203 |  Washington
 437  Kyra Bruyndoncx           =  +2.63      316  |   +1.16  675 |   +1.47  409 |   +6.41  980 |  Davidson
 438  Ines Goryanova            =  +2.63      173  |   +2.02  336 |   +0.61  983 |  +34.57   73 |  Baylor
 439  Vittoria Blasigh          =  +2.63      482  |   +2.12  305 |   +0.51 1086 |  +11.44  663 |  UCF
 440  Jasia Ross                =  +2.63      181  |   +0.11 1462 |   +2.52  101 |  +15.75  496 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Destiny Agubata           =  +2.62      417  |   +2.35  245 |   +0.27 1317 |   +7.76  873 |  Georgetown
 442  Zoe Borter                =  +2.61      280  |   +0.94  822 |   +1.67  329 |  +11.22  670 |  UC Santa Barbara
 443  Grace Ezebilo             =  +2.61      390  |   +0.79  922 |   +1.82  287 |   +9.56  753 |  SMU
 444  Bergan Kinnebrew          =  +2.60      274  |   +1.31  608 |   +1.29  506 |   +2.67 1271 |  UNLV
 445  Julianna LaMendola        =  +2.60      291  |   +1.80  401 |   +0.80  825 |  +12.76  608 |  Miami (OH)
 446  Heather Baymon            =  +2.60      280  |   +2.04  328 |   +0.56 1040 |   +2.83 1257 |  Northern Colo.
 447  Emma Troxell              =  +2.60      174  |   +1.70  435 |   +0.90  759 |  +19.76  369 |  Abilene Christian
 448  Isi Etute                 =  +2.59      233  |   +1.78  407 |   +0.81  808 |  +30.77  125 |  Texas
 449  Sitaya Fagan              =  +2.59      186  |   +1.65  455 |   +0.94  733 |  +29.93  134 |  Southern California
 450  Ky'She Lunan              =  +2.59      348  |   +0.84  884 |   +1.75  300 |  +11.13  677 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Lily Carmody              =  +2.58      420  |   +1.93  359 |   +0.66  950 |   +7.53  888 |  Northwestern
 452  Tori Schlagel             =  +2.58      295  |   +1.47  522 |   +1.11  604 |   +8.79  810 |  South Dakota
 453  Maya Anderson             =  +2.58      117  |   +0.42 1181 |   +2.16  180 |  +32.53   95 |  Ole Miss
 454  Sophie Swanson            =  +2.58      335  |   +2.59  197 |   -0.01 1603 |   +7.63  880 |  Dayton
 455  Chrysta Narcisse          =  +2.58      316  |   +0.04 1529 |   +2.53  100 |  +13.13  596 |  Southern Miss.
 456  Alancia Ramsey            =  +2.57      290  |   +1.50  516 |   +1.08  626 |  +22.19  297 |  Pittsburgh
 457  Amber Tretter             =  +2.57      262  |   +1.19  667 |   +1.38  459 |  +14.18  553 |  Miami (OH)
 458  Zawadi Ogot               =  +2.57      225  |   +0.92  828 |   +1.64  342 |  +17.95  435 |  Fresno St.
 459  Kristina Ouimette         =  +2.56      260  |   +2.18  286 |   +0.38 1204 |   +6.14  997 |  Green Bay
 460  Tayla Thomas              =  +2.56      219  |   +2.04  331 |   +0.52 1078 |  +24.88  228 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Emilee Skinner            =  +2.55      164  |   +1.22  651 |   +1.33  485 |  +17.25  455 |  Duke
 462  Macie Arzner              =  +2.55      199  |   +1.13  694 |   +1.41  441 |  +25.52  209 |  Pittsburgh
 463  Kimora Fields             =  +2.53      210  |   +1.94  356 |   +0.58 1005 |  +22.98  276 |  Clemson
 464  Martina Borrellas         =  +2.53      305  |   +1.89  372 |   +0.64  961 |  +13.86  564 |  Rhode Island
 465  Ja'Quoia Jones-Brown      =  +2.52      228  |   +1.73  424 |   +0.79  834 |  +15.86  492 |  James Madison
 466  Keira Lindemans           =  +2.51      142  |   +2.01  340 |   +0.51 1089 |  +10.96  686 |  Oregon St.
 467  Lourdes Da Silva Costa    =  +2.51      372  |   +0.92  830 |   +1.59  366 |   +9.00  794 |  George Mason
 468  Rachel Thatcher           =  +2.50      344  |   +1.89  377 |   +0.62  977 |   +9.29  774 |  Penn
 469  Tiffany Barbosa           =  +2.49      152  |   +2.32  251 |   +0.18 1417 |  +14.19  552 |  Portland
 470  Ksenija Scepanovic        =  +2.49      330  |   +0.50 1123 |   +1.99  232 |   +4.46 1122 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jaylah Lampley            =  +2.49      371  |   +1.36  577 |   +1.12  597 |  +19.64  374 |  Rutgers
 472  Dee Alexander             =  +2.49      247  |   +2.28  259 |   +0.20 1389 |  +12.22  629 |  Cincinnati
 473  Louann Battiston          =  +2.48      412  |   +0.07 1504 |   +2.42  114 |  +13.08  598 |  Rice
 474  Queen Ikhiuwu             =  +2.48      211  |   +0.66 1014 |   +1.82  288 |  +17.21  456 |  Rhode Island
 475  Taylor Henderson          =  +2.48      362  |   +2.36  243 |   +0.12 1473 |  +10.71  695 |  Purdue
 476  Gabby Grantham-Medley     =  +2.48      307  |   +1.95  353 |   +0.52 1075 |  +10.41  712 |  Duquesne
 477  Cyanne Coe                =  +2.48      232  |   +0.38 1224 |   +2.10  198 |  +10.87  687 |  Fairfield
 478  Mariah Clayton            =  +2.48      280  |   +1.59  477 |   +0.88  770 |  +14.48  541 |  Southern Miss.
 479  Martina Anyango           =  +2.47      229  |   +1.52  505 |   +0.95  724 |  +15.56  501 |  Texas Tech
 480  Mariam Traore             =  +2.47      155  |   +2.24  267 |   +0.23 1364 |  +24.78  234 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Jaecy Eggers              =  +2.46      329  |   +2.65  179 |   -0.19 1771 |   +8.40  829 |  Eastern Wash.
 482  Kambree Taylor            =  +2.46      261  |   +0.96  806 |   +1.50  398 |  +19.93  365 |  BYU
 483  Mafalda Monteiro          =  +2.46      222  |   +0.70  975 |   +1.76  298 |   +7.47  894 |  Bowling Green
 484  Jadyn Donovan             =  +2.46       95  |   +0.60 1046 |   +1.86  270 |  +25.52  210 |  Duke
 485  Sa'Mya Wyatt              =  +2.45      307  |   +1.90  368 |   +0.55 1055 |  +17.88  437 |  St. John's (NY)
 486  LA Sneed                  =  +2.45      216  |   +2.29  258 |   +0.17 1428 |  +26.11  197 |  Oklahoma St.
 487  Marie Outlay              =  +2.45      318  |   +0.78  923 |   +1.67  332 |   +4.67 1100 |  Detroit Mercy
 488  Lauren Whittaker          =  +2.45      319  |   +1.26  640 |   +1.19  561 |   +6.76  959 |  Gonzaga
 489  Caya Smith                =  +2.44      305  |   +1.74  419 |   +0.70  900 |  +25.15  224 |  Oklahoma
 490  Aaliyah Roberson          =  +2.44      329  |   +2.90  137 |   -0.45 2066 |  +26.98  182 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Sharni Reisinger          =  +2.44      284  |   +0.40 1203 |   +2.04  218 |   +9.28  775 |  Davidson
 492  Sa'Myah Smith             =  +2.43      268  |   +1.78  406 |   +0.65  955 |  +23.16  272 |  Oklahoma
 493  Leah Philpotts            =  +2.43      228  |   -0.43 1980 |   +2.86   58 |  +11.75  650 |  Stony Brook
 494  Kelsey Joens              =  +2.43      341  |   +1.32  606 |   +1.10  610 |   +1.63 1347 |  Villanova
 495  BO.FROST                  =  +2.43       98  |   +1.19  668 |   +1.24  531 |  +24.86  230 |  Georgetown
 496  Leah Brooks               =  +2.42      180  |   +0.85  877 |   +1.58  372 |  +33.52   83 |  Alabama
 497  Lilly Williams            =  +2.42      119  |   +1.36  578 |   +1.06  643 |  +32.36   97 |  Michigan St.
 498  Grace Kingery             =  +2.42      402  |   +1.12  702 |   +1.29  504 |   -1.44 1587 |  Ball St.
 499  Tiara Thompson            =  +2.42      191  |   +0.38 1222 |   +2.04  219 |  +15.45  506 |  UNCW
 500  Aniah Smith               =  +2.41      220  |   +2.72  162 |   -0.31 1911 |   -0.37 1497 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Lauryn Madsen             =  +2.41      292  |   +1.11  707 |   +1.29  503 |   +7.05  927 |  UC Irvine
 502  Olivia Jones              =  +2.40      338  |   +1.46  527 |   +0.94  731 |  +25.16  221 |  Vanderbilt
 503  Danielle Osho             =  +2.40      284  |   +0.98  784 |   +1.42  439 |  +13.56  573 |  Auburn
 504  Jordan Hunter             =  +2.40      324  |   +1.07  730 |   +1.33  481 |   +6.99  935 |  Memphis
 505  Saniyah King              =  +2.40      307  |   +0.20 1386 |   +2.20  171 |   +3.28 1222 |  Seton Hall
 506  Lauren Olsen              =  +2.39      356  |   +2.57  200 |   -0.18 1762 |   +8.18  845 |  California Baptist
 507  Aniah Alexis              =  +2.39      388  |   +0.42 1182 |   +1.97  240 |  +13.31  587 |  Rice
 508  Mary Ashley Stevenson     =  +2.38      354  |   +0.95  815 |   +1.44  431 |   +7.25  911 |  Columbia
 509  Olivia Anderson           =  +2.38      159  |   +0.75  937 |   +1.63  350 |  +15.87  491 |  UC Santa Barbara
 510  Jess Ross                 =  +2.38      246  |   +1.60  472 |   +0.77  852 |   +4.97 1079 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Kyndal Walker             =  +2.38      196  |   +0.98  783 |   +1.39  451 |   +0.19 1457 |  Georgia Tech
 512  Mary-Anna Asare           =  +2.38      383  |   +2.04  327 |   +0.33 1248 |   +8.70  815 |  Virginia
 513  Lucía Martínez López      =  +2.37      196  |   +1.02  760 |   +1.35  472 |  +15.20  516 |  Miami (OH)
 514  Emily McDonald            =  +2.37      192  |   +2.04  329 |   +0.33 1256 |  +33.83   81 |  Kentucky
 515  Kendall Bennett           =  +2.36      401  |   +1.68  439 |   +0.68  926 |   +1.83 1324 |  Binghamton
 516  Jasmine Bascoe            =  +2.35      433  |   +1.96  349 |   +0.39 1195 |   +1.21 1376 |  Villanova
 517  Ella Bobe                 =  +2.34      161  |   +1.86  383 |   +0.48 1106 |   -0.04 1473 |  Southern Ind.
 518  S'Mya Nichols             =  +2.34      377  |   +1.42  549 |   +0.93  741 |  +10.23  719 |  Kansas
 519  MacKenzie Givens          =  +2.34      300  |   +1.88  378 |   +0.46 1127 |   +8.11  854 |  Marquette
 520  Blanca Thomas             =  +2.34      192  |   +0.83  887 |   +1.51  396 |  +15.68  498 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Addy Brown                =  +2.33      256  |   +1.33  602 |   +1.01  680 |  +18.08  430 |  UCLA
 522  Tutu Clayton              =  +2.33      355  |   +1.52  507 |   +0.82  804 |  +10.32  716 |  UIC
 523  Allison Heathcock         =  +2.33      309  |   +0.86  866 |   +1.47  411 |   +2.39 1283 |  Creighton
 524  Alexa Kinas               =  +2.33      355  |   +0.31 1274 |   +2.02  226 |  +17.79  438 |  Tulsa
 525  Deniya Prawl              =  +2.33      150  |   +0.25 1336 |   +2.08  205 |  +30.07  131 |  Louisville
 526  Lilah Moore               =  +2.32      182  |   +0.34 1257 |   +1.99  233 |   +3.76 1181 |  Northern Colo.
 527  Bella Flemings            =  +2.32      217  |   +1.16  673 |   +1.16  575 |  +13.42  579 |  Duke
 528  Lilli Onnela              =  +2.31      284  |   +0.70  974 |   +1.61  354 |   +4.05 1160 |  Davidson
 529  Gabby Spink               =  +2.31      235  |   +0.79  916 |   +1.52  387 |   +8.96  799 |  Saint Louis
 530  Charnelle Hoof            =  +2.31      261  |   +0.41 1188 |   +1.91  256 |   +3.70 1186 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Knisha Godfrey            =  +2.31      191  |   +1.10  719 |   +1.21  550 |  +29.21  142 |  Ole Miss
 532  Meadow Roland             =  +2.31      249  |   +1.10  718 |   +1.21  553 |   +2.54 1277 |  UNLV
 533  Halli Poock               =  +2.30      417  |   +3.65   70 |   -1.35 2775 |  +11.82  646 |  Murray St.
 534  Riley Weiss               =  +2.30      438  |   +2.46  222 |   -0.16 1738 |   +6.16  995 |  Columbia
 535  Katie Vasecka             =  +2.29      276  |   +1.99  343 |   +0.30 1294 |   +1.32 1366 |  South Dakota St.
 536  Tatum West                =  +2.29      259  |   +1.15  679 |   +1.14  589 |   +1.87 1321 |  Northern Colo.
 537  Alexia Bujold             =  +2.28      372  |   +1.09  723 |   +1.19  558 |   +1.73 1340 |  UAlbany
 538  Logyn Greer               =  +2.28      289  |   +0.99  774 |   +1.29  513 |  +15.27  512 |  Colorado
 539  Sara Caetano              =  +2.28      269  |   +1.65  452 |   +0.62  969 |   +4.26 1138 |  Bowling Green
 540  Peyton Gerdes             =  +2.27      364  |   +1.09  722 |   +1.18  567 |   +9.52  759 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Hannah Wickstrom          =  +2.27      403  |   +2.07  319 |   +0.20 1396 |  +10.24  718 |  Purdue
 542  Lilyana Fontcha           =  +2.27      212  |   +0.01 1558 |   +2.26  151 |  +14.51  539 |  New Mexico St.
 543  Brooke Coffey             =  +2.26      131  |   +0.38 1223 |   +1.88  263 |  +38.56   42 |  Alabama
 544  Amiya Joyner              =  +2.26      192  |   +1.81  395 |   +0.45 1140 |  +28.64  150 |  Louisville
 545  Taylee Chirrick           =  +2.25      236  |   +0.81  901 |   +1.44  427 |   +6.43  976 |  Montana St.
 546  Madalena Amaro            =  +2.25      324  |   +0.40 1202 |   +1.86  272 |  +10.15  726 |  Monmouth
 547  Carter McCray             =  +2.25      127  |   +1.59  482 |   +0.67  938 |  +30.94  120 |  Michigan St.
 548  Maggie Warpus             =  +2.24      218  |   +0.63 1026 |   +1.61  356 |   +8.93  803 |  Oregon St.
 549  Brooke Walker             =  +2.24      150  |   +1.44  536 |   +0.80  829 |  +21.81  305 |  Colorado
 550  Sophie Glancey            =  +2.23      338  |   +2.71  165 |   -0.48 2092 |   +4.59 1106 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Ja'Kyah Smith             =  +2.23      269  |   +0.49 1129 |   +1.74  306 |  +21.30  325 |  Tulane
 552  Milena Lund               =  +2.22      192  |   +1.67  445 |   +0.56 1046 |  +10.05  732 |  UMass Lowell
 553  Brittani Wells            =  +2.22      367  |   +1.11  706 |   +1.11  605 |  +16.16  487 |  Louisiana Tech
 554  Alexis Bordas             =  +2.22      121  |   +0.83  888 |   +1.39  456 |  +29.21  143 |  West Virginia
 555  Anna Shreeve              =  +2.22      257  |   -0.57 2089 |   +2.78   65 |   +7.24  912 |  Utah Valley
 556  Lily Zeinstra             =  +2.22      387  |   +1.65  453 |   +0.56 1030 |   -0.16 1481 |  FGCU
 557  Gracie Grzesk             =  +2.21      183  |   +2.80  152 |   -0.59 2191 |   +8.94  802 |  Green Bay
 558  Joy Egbuna                =  +2.20      106  |   +1.43  544 |   +0.78  851 |  +28.24  157 |  Florida St.
 559  Crystal Henderson         =  +2.19      398  |   +1.12  705 |   +1.07  629 |  +20.47  350 |  Texas St.
 560  Divine Dibula             =  +2.18      252  |   +1.49  518 |   +0.70  906 |   +9.73  746 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Ella Weaver               =  +2.18      311  |   +0.68  999 |   +1.50  399 |   +5.12 1064 |  Toledo
 562  Tyreona Sibley            =  +2.18      214  |   +1.13  696 |   +1.05  646 |  +19.23  387 |  Georgia
 563  Kendall Alexander         =  +2.18      103  |   -0.00 1562 |   +2.18  175 |   +0.99 1395 |  N.C. Central
 564  Ella Uriarte              =  +2.18      311  |   +1.13  700 |   +1.05  644 |  +13.96  560 |  Idaho
 565  Ana Pinheiro              =  +2.18      256  |   +0.85  875 |   +1.33  483 |  +15.82  494 |  Idaho
 566  Mady Cartwright           =  +2.18      295  |   +0.77  931 |   +1.40  449 |  +18.09  429 |  Tulsa
 567  Brooke Zartman            =  +2.18      160  |   -0.13 1675 |   +2.31  136 |  +20.40  351 |  Miami (OH)
 568  Allie Turner              =  +2.17      387  |   +0.80  911 |   +1.38  462 |   +5.29 1057 |  Gonzaga
 569  Shayla Smith              =  +2.17      336  |   +1.19  663 |   +0.97  703 |   +6.06 1002 |  Temple
 570  Cristina Parrella         =  +2.17      140  |   +0.58 1063 |   +1.59  368 |  +13.66  569 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Alisha Peavy              =  +2.16      260  |   +0.83  891 |   +1.34  478 |  +18.34  419 |  Tulsa
 572  Kaleo Anderson            =  +2.15      220  |   +0.65 1018 |   +1.50  397 |  +22.70  284 |  Virginia Tech
 573  Delaney Gibb              =  +2.15      298  |   +1.60  473 |   +0.55 1057 |  +18.56  412 |  BYU
 574  Eva Hamlil                =  +2.15      209  |   +1.00  771 |   +1.15  583 |  +14.34  547 |  New Mexico St.
 575  Jacy Weisbrod             =  +2.15      147  |   +0.91  843 |   +1.24  534 |  +25.16  222 |  Butler
 576  Nylah Wilson              =  +2.15      194  |   +0.52 1106 |   +1.63  349 |  +18.07  431 |  West Virginia
 577  Maya Braxton-Young        =  +2.15      298  |   +0.85  876 |   +1.30  497 |   +9.35  769 |  New Hampshire
 578  Trystan James             =  +2.15      285  |   +2.55  206 |   -0.41 2015 |   +2.35 1284 |  UNLV
 579  Clarence Djuela           =  +2.14      102  |   +0.69  994 |   +1.45  425 |  +22.63  286 |  Georgetown
 580  JBionna Robinson          =  +2.13       97  |   +0.26 1328 |   +1.87  264 |  +20.68  346 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Shailyn Pinkney           =  +2.12      124  |   +0.38 1225 |   +1.74  304 |  +10.10  730 |  Seton Hall
 582  Kennedy Austin            =  +2.12      270  |   +1.34  596 |   +0.78  842 |   +9.69  747 |  UMBC
 583  Thalia Shepard            =  +2.12      230  |   +0.02 1547 |   +2.10  195 |   +1.96 1311 |  Towson
 584  Jianna Morris             =  +2.12      385  |   +2.58  198 |   -0.46 2074 |  +12.15  632 |  Arkansas
 585  Zania Socka-Nguemen       =  +2.10      267  |   +1.04  748 |   +1.07  634 |  +20.95  336 |  Indiana
 586  Maddy Skorupski           =  +2.10      360  |   +2.14  298 |   -0.04 1628 |   +3.98 1162 |  Green Bay
 587  Alyssa Ervin              =  +2.10      364  |   +1.59  480 |   +0.51 1087 |  +11.49  662 |  Furman
 588  Tahys Da Silva            =  +2.10      275  |   +0.50 1127 |   +1.60  360 |  +13.33  585 |  Texas Tech
 589  Leia Edwards              =  +2.10      207  |   +1.59  476 |   +0.50 1092 |   +1.07 1387 |  Lehigh
 590  Dani Carnegie             =  +2.09      313  |   +1.48  520 |   +0.61  979 |  +19.00  397 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Nadia Moore               =  +2.09      372  |   +1.67  443 |   +0.42 1175 |   +9.89  737 |  Duquesne
 592  Abigail Wright            =  +2.09      350  |   +1.10  713 |   +0.98  696 |   +5.08 1070 |  Harvard
 593  Kailyn Fields             =  +2.09      269  |   +1.06  739 |   +1.03  657 |   +1.93 1313 |  Radford
 594  Saniya Burks              =  +2.08      359  |   +1.33  599 |   +0.75  865 |  +20.39  352 |  Texas St.
 595  McKenzie Mathurin         =  +2.08      417  |   +3.43   82 |   -1.35 2779 |  +10.55  703 |  Missouri
 596  Arianna Roberson          =  +2.07      186  |   +0.91  841 |   +1.17  572 |  +12.93  602 |  Duke
 597  Dymonique Maxie           =  +2.07      216  |   +1.46  528 |   +0.61  982 |   +9.12  788 |  UC San Diego
 598  Avery Wagner              =  +2.06      315  |   +0.74  948 |   +1.33  484 |   +5.09 1068 |  Purdue Fort Wayne
 599  Hailey Adams              =  +2.06      398  |   -0.20 1744 |   +2.26  150 |  +12.49  617 |  Rice
 600  Natalya Hodge             =  +2.06      279  |   +0.61 1036 |   +1.45  426 |  +13.65  570 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Blair Baugus              =  +2.05      424  |   +0.28 1303 |   +1.76  297 |   +4.50 1118 |  Middle Tenn.
 602  Jamisyn Stinson           =  +2.05      226  |   +2.25  264 |   -0.21 1792 |   +2.49 1280 |  North Florida
 603  Addison Carr              =  +2.04      129  |   +0.80  906 |   +1.24  533 |  +26.81  184 |  Texas St.
 604  Kaety L'Amoreaux          =  +2.04      410  |   +2.07  318 |   -0.03 1620 |   +7.04  930 |  Fairfield
 605  Koko Akridge              =  +2.04      357  |   -0.04 1604 |   +2.08  202 |   +7.61  885 |  Sacramento St.
 606  Nyadieng Yiech            =  +2.02      340  |   +1.34  594 |   +0.68  928 |   +6.72  961 |  Grand Canyon
 607  Edessa Noyan              =  +2.02      138  |   +2.23  273 |   -0.20 1790 |  +31.50  108 |  Nebraska
 608  Kylee Fox                 =  +2.02      309  |   +2.89  138 |   -0.88 2460 |   +5.20 1061 |  Santa Clara
 609  Molly Lavin               =  +2.01      235  |   +0.88  857 |   +1.14  591 |   +6.92  944 |  Drexel
 610  Doneelah Washington       =  +2.01      262  |   +0.92  834 |   +1.09  615 |  +23.92  254 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  McKenna Johnson           =  +2.01      251  |   +1.66  450 |   +0.35 1231 |   +5.26 1059 |  Green Bay
 612  Yu Han Lin                =  +2.00      321  |   +1.23  648 |   +0.77  854 |   +5.04 1075 |  Marquette
 613  Macie Mays                =  +2.00      282  |   +0.87  861 |   +1.13  595 |   +8.61  819 |  Missouri St.
 614  Phoenix Stotijn           =  +2.00      272  |   +0.37 1232 |   +1.63  347 |  +13.44  578 |  Auburn
 615  Olivia Tucker             =  +2.00       93  |   +1.19  666 |   +0.81  815 |  +27.63  167 |  St. John's (NY)
 616  Somto Okafor              =  +1.99       95  |   +0.83  892 |   +1.17  573 |  +24.44  244 |  UCLA
 617  Keslyn Secrist            =  +1.99      360  |   +2.40  235 |   -0.41 2024 |  +12.43  621 |  Murray St.
 618  Johanna Potter            =  +1.99      218  |   -0.05 1615 |   +2.04  216 |   +9.87  738 |  Stony Brook
 619  Brooke Carlson            =  +1.99      185  |   +1.11  710 |   +0.88  771 |  +25.14  227 |  Washington
 620  Gina Davorija             =  +1.99      374  |   +3.30   96 |   -1.31 2759 |   +8.20  844 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Divine Bourrage           =  +1.98      126  |   +1.03  753 |   +0.96  720 |  +36.39   56 |  Illinois
 622  Makayla Presser-Palmer    =  +1.98      301  |   +0.56 1075 |   +1.43  435 |   +9.14  786 |  Arizona
 623  Jaida Civil               =  +1.98      287  |   +1.06  736 |   +0.92  743 |  +22.51  290 |  Ole Miss
 624  Kierra Merchant           =  +1.98      224  |   +0.59 1053 |   +1.39  455 |   +0.51 1428 |  UTSA
 625  Júlia Garcia Roig         =  +1.98      313  |   +0.38 1220 |   +1.60  361 |   +4.98 1078 |  Drexel
 626  Elyn Bowers               =  +1.98      328  |   +2.59  196 |   -0.61 2216 |   +7.93  866 |  Eastern Wash.
 627  Journee Hampton           =  +1.98      264  |   +0.97  791 |   +1.01  679 |   +4.45 1123 |  UT Arlington
 628  Libby Hutton              =  +1.97      301  |   +2.40  236 |   -0.43 2042 |   +4.25 1140 |  Boise St.
 629  Laniah Wills              =  +1.97      186  |   +2.53  215 |   -0.56 2163 |  +22.59  287 |  Butler
 630  Katie Reed                =  +1.95      182  |   +1.87  381 |   +0.08 1519 |  +18.27  423 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  GiGi Battle               =  +1.95      180  |   +1.51  508 |   +0.43 1157 |  +23.78  256 |  Indiana
 632  Haven Ford                =  +1.95      373  |   +2.68  170 |   -0.74 2338 |  +11.68  653 |  Murray St.
 633  Savi Mi                   =  +1.94      185  |   +1.67  442 |   +0.26 1324 |  +12.13  635 |  San Francisco
 634  Caitlyn Martin            =  +1.94      173  |   -0.15 1686 |   +2.08  203 |  +15.84  493 |  Fordham
 635  Tyi Skinner               =  +1.93      304  |   +0.92  838 |   +1.02  671 |  +14.83  531 |  Syracuse
 636  Maddie Cox                =  +1.93       92  |   +0.48 1136 |   +1.45  424 |  +21.36  320 |  NC State
 637  Alyssa Jackson            =  +1.93      209  |   +1.10  716 |   +0.82  801 |   +9.08  791 |  San Diego St.
 638  Heidi Williams            =  +1.93      315  |   +0.81  896 |   +1.11  603 |   +7.23  913 |  UMBC
 639  Jasleen Green             =  +1.92      308  |   +2.87  140 |   -0.95 2520 |   +8.96  800 |  Arizona
 640  Jaeden Pratt              =  +1.92      243  |   +0.87  860 |   +1.04  652 |  +14.62  537 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Asha Sra                  =  +1.91      182  |   +0.04 1531 |   +1.87  266 |  +21.26  326 |  Tulane
 642  Elisa Mevius              =  +1.91      344  |   +1.46  526 |   +0.45 1142 |   +3.82 1176 |  Green Bay
 643  Shelley Duchemin          =  +1.91      181  |   +0.05 1519 |   +1.86  271 |   +5.72 1030 |  Seattle U
 644  Tateyoina Harris          =  +1.91      261  |   +0.76  936 |   +1.14  584 |   +4.67 1101 |  Coastal Carolina
 645  Laura Vilcinskas          =  +1.91      137  |   +1.54  500 |   +0.36 1219 |  +32.64   92 |  TCU
 646  Kaylinn Bethea            =  +1.91      198  |   +2.12  304 |   -0.22 1804 |   +0.43 1439 |  Saint Joseph's
 647  Michelle Ugwah            =  +1.90      177  |   +0.29 1294 |   +1.61  357 |   +8.37  832 |  Eastern Ky.
 648  Skye Owen                 =  +1.90      209  |   +0.91  844 |   +0.99  689 |  +13.99  559 |  Florida
 649  Daniah Trammell           =  +1.90      212  |   +0.40 1200 |   +1.50  404 |  +15.45  507 |  Arkansas
 650  Lydia Chatira             =  +1.90      376  |   +1.49  517 |   +0.40 1185 |   +4.80 1090 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Alyssa Latham             =  +1.89      236  |   +1.58  483 |   +0.31 1272 |  +20.90  339 |  Virginia Tech
 652  Lala Woods                =  +1.89      171  |   +1.43  540 |   +0.46 1126 |   +6.99  934 |  Maine
 653  Magdalena Winter          =  +1.89      241  |   -0.27 1808 |   +2.17  178 |  +11.10  678 |  UIC
 654  Sintija Aukštikalnytė     =  +1.89      196  |   +1.80  398 |   +0.09 1504 |  +15.50  505 |  Virginia
 655  Karina Bystry             =  +1.89      223  |   +0.90  848 |   +0.99  690 |  +21.31  323 |  Butler
 656  Riley Grohman             =  +1.89      192  |   +1.15  678 |   +0.74  872 |  +15.16  517 |  Abilene Christian
 657  Grace McDonough           =  +1.89      278  |   +1.62  466 |   +0.27 1314 |  +12.11  636 |  James Madison
 658  Dally Moreno              =  +1.89      153  |   +1.60  475 |   +0.29 1300 |   +6.52  972 |  Howard
 659  Aina Cargol               =  +1.88      415  |   +0.57 1065 |   +1.31  493 |   +7.74  875 |  San Francisco
 660  Khia Miller               =  +1.88      409  |   +1.46  525 |   +0.41 1177 |   +7.45  897 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Taylor Wilson             =  +1.88      291  |   +0.54 1094 |   +1.34  479 |   +4.90 1084 |  Army West Point
 662  Natalia Chavez            =  +1.87      139  |   +2.04  332 |   -0.16 1742 |  +17.53  445 |  Abilene Christian
 663  Asani Ceaser              =  +1.86      205  |   +1.35  591 |   +0.52 1079 |   +6.07 1001 |  Harvard
 664  Amor Harris               =  +1.86      194  |   +1.02  758 |   +0.84  791 |   +8.89  808 |  George Washington
 665  Ashlyn Rean               =  +1.86      266  |   +0.79  921 |   +1.07  633 |  +15.33  509 |  Fresno St.
 666  Zoey Ward                 =  +1.85      489  |   +2.03  335 |   -0.18 1751 |   +5.81 1020 |  DePaul
 667  Lilly Taulelei            =  +1.85      201  |   +0.82  894 |   +1.03  658 |  +15.16  518 |  Rice
 668  Key Roseby                =  +1.85      390  |   +2.07  321 |   -0.22 1806 |  +11.81  647 |  UCF
 669  Kinley Asp                =  +1.84      373  |   +1.78  408 |   +0.06 1533 |   +4.84 1087 |  Marquette
 670  Camryn Runner             =  +1.84      356  |   +1.57  491 |   +0.28 1307 |  +13.31  588 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Brianna McDermott         =  +1.84      218  |   +1.21  662 |   +0.63  964 |   +1.91 1315 |  Holy Cross
 672  Ella Riggs                =  +1.84      162  |   +0.95  811 |   +0.88  768 |   -4.88 1881 |  Oakland
 673  Kyla Abraham              =  +1.83      133  |   +0.50 1120 |   +1.33  480 |  +28.50  152 |  Baylor
 674  Breona Hurd               =  +1.83      341  |   +1.72  428 |   +0.11 1476 |   +8.93  804 |  Virginia
 675  Maya Aguilar              =  +1.83      218  |   +0.94  818 |   +0.89  766 |   -2.86 1707 |  Mercyhurst
 676  Brooklynn Haywood         =  +1.83      293  |   +1.24  645 |   +0.59 1001 |  +12.43  622 |  Oregon
 677  Caitlyn Kramer            =  +1.82      285  |   +0.98  787 |   +0.85  784 |   +1.80 1331 |  Brown
 678  McKenna Murphy            =  +1.82      332  |   +1.39  561 |   +0.43 1156 |  +13.86  563 |  Colorado St.
 679  LaNae' Corbett            =  +1.82      244  |   -0.39 1949 |   +2.21  166 |   +8.13  851 |  Elon
 680  Lauryn Swann              =  +1.81      154  |   +0.08 1489 |   +1.73  307 |  +27.40  173 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Allison Kaminski          =  +1.81       96  |   +1.55  498 |   +0.26 1325 |   -2.01 1642 |  FDU
 682  Raegan McCowan            =  +1.81      419  |   +2.33  249 |   -0.53 2139 |   +9.55  755 |  Houston
 683  Alana Reddy               =  +1.81      218  |   +0.08 1492 |   +1.73  310 |   -0.37 1496 |  Lehigh
 684  Louis Volker              =  +1.80      417  |   +1.65  456 |   +0.15 1437 |   +8.05  859 |  DePaul
 685  Ella Johnson              =  +1.80      160  |   -0.24 1777 |   +2.04  217 |   +6.62  964 |  Montana St.
 686  Manuella Alves            =  +1.80      150  |   +0.72  963 |   +1.08  625 |  +33.92   79 |  Illinois
 687  Trynce Taylor             =  +1.80      206  |   -0.46 2000 |   +2.26  152 |  +14.42  544 |  James Madison
 688  Kate Novik                =  +1.79      278  |   +0.40 1201 |   +1.39  452 |  +13.87  562 |  South Fla.
 689  Jillian Huerter           =  +1.79      278  |   +1.39  566 |   +0.40 1191 |   +7.36  904 |  Fairfield
 690  Lauren Jacobs             =  +1.78      173  |   +0.72  964 |   +1.06  638 |  +25.46  211 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Keiara Curtis             =  +1.78      191  |   +1.15  682 |   +0.63  965 |   +2.98 1246 |  New Mexico
 692  Erica Moon                =  +1.77      308  |   +0.67 1003 |   +1.10  611 |   +3.68 1189 |  Georgia Tech
 693  Tabitha Betson            =  +1.77      194  |   +0.91  846 |   +0.87  776 |  +27.72  164 |  Michigan St.
 694  Lea Bartelme              =  +1.77      270  |   +0.68 1000 |   +1.09  618 |  +15.61  500 |  Maryland
 695  Ivana Krajina             =  +1.77      105  |   +0.28 1307 |   +1.50  405 |  +21.06  332 |  LMU (CA)
 696  Jalynn Bristow            =  +1.77      366  |   +0.11 1463 |   +1.66  336 |  +10.49  705 |  Texas Tech
 697  Destiny Thomas            =  +1.77      173  |   +2.45  228 |   -0.68 2289 |  +17.37  447 |  Murray St.
 698  Taliyah Parker            =  +1.77      183  |   -0.10 1652 |   +1.87  267 |  +12.37  624 |  Florida
 699  Alyssa Sand               =  +1.77      278  |   +0.52 1107 |   +1.25  525 |   +4.71 1097 |  St. Thomas (MN)
 700  Theresa Hagans            =  +1.77      434  |   +0.47 1139 |   +1.29  505 |   +8.24  842 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Mya Pauldo                =  +1.76      257  |   -0.35 1889 |   +2.11  193 |  +18.86  402 |  Rutgers
 702  Eva Ruse                  =  +1.76      331  |   +1.83  388 |   -0.07 1659 |   +4.69 1098 |  San Diego
 703  Baylee Lowder             =  +1.76      179  |   +1.13  699 |   +0.63  962 |   +4.22 1144 |  Coastal Carolina
 704  Elli Guiney               =  +1.76      369  |   +0.07 1501 |   +1.69  322 |   +5.30 1056 |  Pepperdine
 705  Desrae Kyles              =  +1.76      186  |   +0.37 1228 |   +1.38  460 |  +21.94  301 |  Ole Miss
 706  Whitley Rogers            =  +1.75      261  |   +1.91  366 |   -0.15 1734 |  +12.08  638 |  Arkansas
 707  Gabby White               =  +1.75      271  |   +1.61  469 |   +0.14 1446 |  +13.67  568 |  North Carolina
 708  Mallory Heyer             =  +1.75      357  |   +1.59  478 |   +0.16 1433 |  +13.33  586 |  Oregon
 709  Kayla King                =  +1.75      180  |   +0.84  881 |   +0.91  750 |  +14.63  536 |  Houston
 710  Evelina Otto              =  +1.75      186  |   +1.40  557 |   +0.34 1235 |  +16.18  485 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Sarah Rambus              =  +1.74      321  |   +0.96  807 |   +0.79  837 |  +14.22  551 |  Syracuse
 712  Dani Ceseretti            =  +1.74      372  |   +2.05  324 |   -0.31 1903 |   +1.18 1383 |  Villanova
 713  Kaniya Boyd               =  +1.74      370  |   +0.52 1105 |   +1.22  547 |   +6.90  946 |  Texas A&M
 714  Niamya Holloway           =  +1.74      245  |   +0.06 1513 |   +1.68  325 |   +2.34 1285 |  Creighton
 715  Kathy Kersaint            =  +1.74      301  |   +0.51 1114 |   +1.23  543 |   +7.87  868 |  Monmouth
 716  Mary Hollensteiner        =  +1.74      165  |   +0.60 1045 |   +1.14  590 |   +8.66  818 |  Harvard
 717  Rhian Stokes              =  +1.74      127  |   -0.00 1570 |   +1.74  305 |   +2.27 1289 |  Saint Joseph's
 718  Morgan Stewart            =  +1.73      301  |   +1.63  461 |   +0.10 1491 |  +15.82  495 |  Florida St.
 719  Ann Zachariah             =  +1.73      256  |   +1.23  649 |   +0.50 1095 |  +11.19  673 |  VCU
 720  Mimi Thiero               =  +1.73      107  |   +0.61 1037 |   +1.12  599 |  +30.68  126 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Ayanna Patterson          =  +1.73       94  |   +1.27  636 |   +0.46 1129 |  +38.70   41 |  Kentucky
 722  Vanessa Harris            =  +1.73      350  |   +1.07  733 |   +0.66  947 |   +9.21  782 |  Florida
 723  Aaliyah Blanchard         =  +1.72      365  |   +0.28 1306 |   +1.44  430 |   +3.84 1174 |  Middle Tenn.
 724  Vanessa McManus           =  +1.72      190  |   +1.35  590 |   +0.38 1206 |  +10.68  698 |  Monmouth
 725  Amber Bullard             =  +1.71      258  |   +0.55 1085 |   +1.17  571 |   +9.65  750 |  Cincinnati
 726  Inia Jones                =  +1.71      262  |   +2.08  313 |   -0.37 1970 |   +5.07 1071 |  Bradley
 727  Alice Veilleux            =  +1.71      351  |   +1.45  531 |   +0.26 1333 |   +0.85 1405 |  Bradley
 728  Hila Karsh                =  +1.70      178  |   +1.15  685 |   +0.56 1043 |   +8.21  843 |  Xavier
 729  Sinai Douglas             =  +1.70      229  |   +1.38  569 |   +0.32 1268 |   -1.63 1619 |  FGCU
 730  Candace Kpetikou          =  +1.70      333  |   +1.11  712 |   +0.59  996 |  +12.33  626 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Averie Lower              =  +1.69      183  |   +1.01  768 |   +0.68  923 |  +23.24  269 |  Arizona St.
 732  Brooklynn Renn            =  +1.69      248  |   +1.27  633 |   +0.42 1168 |  +11.15  675 |  Kansas
 733  Elena Alvarez Castellanos =  +1.69      293  |   +0.47 1144 |   +1.22  545 |   +6.16  994 |  Davidson
 734  Izzie Harms               =  +1.69      122  |   +0.03 1537 |   +1.66  335 |  +11.03  682 |  Boise St.
 735  Taliyah Logwood           =  +1.69      193  |   +1.37  574 |   +0.32 1263 |   +7.62  884 |  Temple
 736  Alaina Williams           =  +1.68      221  |   +1.02  759 |   +0.66  951 |   +9.39  768 |  UMBC
 737  London Weaver             =  +1.68      200  |   +0.46 1149 |   +1.21  549 |  +12.68  612 |  Chattanooga
 738  Vivian Iwuchukwu          =  +1.68      333  |   +2.01  338 |   -0.34 1940 |   +9.05  792 |  Florida
 739  Jasmyn Cooper-Derba       =  +1.67      433  |   +2.38  239 |   -0.71 2317 |   +5.72 1031 |  Northwestern
 740  Diana Sorrondo            =  +1.67       93  |   +0.15 1428 |   +1.52  392 |  +12.16  631 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Quanirah Montague         =  +1.67      210  |   +0.57 1068 |   +1.10  612 |  +11.60  655 |  Auburn
 742  Neenah George             =  +1.67      259  |   +1.60  474 |   +0.07 1525 |   -0.88 1546 |  Northern Colo.
 743  Karisma Flores            =  +1.67      192  |   +0.51 1116 |   +1.16  578 |  +10.42  711 |  UC Santa Barbara
 744  Ja'Kahla Craft            =  +1.67      384  |   +0.95  813 |   +0.72  890 |   +1.21 1375 |  Seton Hall
 745  Juliann Woodard           =  +1.67      434  |   +0.70  978 |   +0.97  709 |   +7.51  891 |  High Point
 746  Alonya Waldon             =  +1.67      149  |   +2.23  272 |   -0.56 2164 |   +4.29 1133 |  North Florida
 747  Gift Ezekiel              =  +1.66      130  |   +1.32  604 |   +0.34 1241 |  +23.43  262 |  Iowa St.
 748  Daniela López             =  +1.66      292  |   -0.01 1577 |   +1.68  328 |   +5.76 1024 |  ETSU
 749  Lani Smallwood            =  +1.66      121  |   +0.68 1002 |   +0.98  695 |  +24.02  251 |  Mississippi St.
 750  Daniele Paunksnyte        =  +1.66      389  |   +1.36  585 |   +0.30 1285 |   +6.92  942 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Orlagh Gormley            =  +1.66      394  |   +1.59  479 |   +0.06 1531 |   -2.82 1704 |  Providence
 752  Adja Kane                 =  +1.66      351  |   +1.24  644 |   +0.41 1176 |   +9.69  748 |  SMU
 753  Yohana Fami               =  +1.65      176  |   -0.58 2102 |   +2.23  161 |  +19.00  396 |  St. John's (NY)
 754  Hayleigh Breland          =  +1.64      366  |   +1.55  497 |   +0.08 1510 |  +10.87  688 |  Southern Miss.
 755  Maia Jones                =  +1.64      306  |   +3.10  110 |   -1.46 2830 |   +4.12 1153 |  Santa Clara
 756  Athena Tomlinson          =  +1.63      441  |   +0.58 1058 |   +1.05  647 |   +7.07  922 |  Boston College
 757  Deb Okechukwu             =  +1.63      104  |   +1.04  747 |   +0.59  998 |  +15.24  513 |  Stony Brook
 758  Cassidy Geddes            =  +1.63      262  |   -0.26 1792 |   +1.89  260 |   +4.49 1119 |  William & Mary
 759  Grace Ndubueze            =  +1.62      121  |   -0.04 1606 |   +1.67  333 |  +23.42  264 |  Mississippi St.
 760  Taylor Young              =  +1.62      351  |   +1.76  417 |   -0.14 1725 |   +4.59 1107 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kam Herring               =  +1.62      124  |   +1.41  552 |   +0.21 1385 |  +14.28  550 |  Marquette
 762  Ainaya Williams           =  +1.62      245  |   +0.15 1431 |   +1.47  414 |   +7.02  931 |  Memphis
 763  Layla Davis               =  +1.62       91  |   +1.06  735 |   +0.55 1048 |   -5.40 1924 |  Northern Ariz.
 764  Neleigh Gessert           =  +1.62      233  |   +0.81  902 |   +0.80  821 |   +3.03 1239 |  Creighton
 765  Lara Alonso               =  +1.61      231  |   +0.49 1130 |   +1.12  598 |   +5.98 1008 |  Oregon St.
 766  Nastja Claessens          =  +1.61      449  |   -0.01 1575 |   +1.62  352 |  +13.06  600 |  Kansas St.
 767  Ava Uhrich                =  +1.61      371  |   +1.02  763 |   +0.59  997 |   +1.89 1318 |  Southern Utah
 768  Teigh Yeast               =  +1.61      366  |   +0.18 1402 |   +1.42  436 |   +1.52 1353 |  Robert Morris
 769  London Caldwell           =  +1.61      155  |   +1.14  690 |   +0.47 1125 |   +4.78 1093 |  Delaware
 770  Jordana Codio             =  +1.61      231  |   -0.08 1637 |   +1.69  321 |  +17.08  459 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Skylar Jones              =  +1.60      223  |   +2.00  342 |   -0.40 2002 |  +22.55  288 |  Baylor
 772  Jenessa Cotton            =  +1.60      142  |   -0.09 1644 |   +1.70  317 |  +11.51  659 |  Sacramento St.
 773  JaNyla Bush               =  +1.60      240  |   -0.31 1839 |   +1.91  255 |   +8.34  835 |  Missouri St.
 774  Meghan Schultz            =  +1.60      182  |   -0.07 1628 |   +1.68  327 |   +6.57  967 |  Green Bay
 775  Amaya Stewart             =  +1.60      275  |   +1.42  547 |   +0.18 1411 |  +11.00  684 |  Rhode Island
 776  Kaelyn Hamilton           =  +1.60      313  |   +1.79  405 |   -0.19 1775 |  +10.14  727 |  Houston
 777  Kamie Ellis               =  +1.60      171  |   +1.64  460 |   -0.04 1635 |   +5.82 1018 |  Ohio
 778  Zyanna Walker             =  +1.59      303  |   +0.20 1384 |   +1.39  454 |  +13.84  565 |  Colorado
 779  Marisa Frost              =  +1.59      281  |   +2.44  229 |   -0.85 2432 |   +0.20 1453 |  North Dakota St.
 780  Bella Toomey              =  +1.59      103  |   +0.19 1396 |   +1.41  448 |  +18.61  410 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Natasa Tausova            =  +1.59      237  |   +1.73  423 |   -0.14 1724 |   +9.09  789 |  San Francisco
 782  Rachel Wirts              =  +1.59      111  |   +0.47 1147 |   +1.12  600 |   +6.30  986 |  Villanova
 783  Taija Sta. Maria          =  +1.59      308  |   +0.08 1493 |   +1.51  394 |   +6.14  998 |  Pepperdine
 784  Grace Slaughter           =  +1.59      455  |   +2.69  168 |   -1.11 2633 |   +8.98  796 |  Missouri
 785  Gianna Smith              =  +1.58      113  |   +1.26  638 |   +0.33 1257 |  +18.25  426 |  Colorado St.
 786  Natalie Picton            =  +1.58      358  |   -0.01 1580 |   +1.60  363 |   +6.95  940 |  Sacramento St.
 787  Alyse Aby                 =  +1.58      202  |   +0.18 1408 |   +1.40  450 |   +8.40  828 |  Eastern Wash.
 788  Amandine Amorich          =  +1.58      201  |   -0.22 1758 |   +1.80  289 |   +3.66 1193 |  Loyola Maryland
 789  Chelby Jordan             =  +1.58      359  |   +1.43  543 |   +0.15 1436 |   -6.46 2012 |  Belmont
 790  Kylie Buckley             =  +1.58      196  |   +0.95  810 |   +0.62  970 |   +7.85  870 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Emmy Ersdala              =  +1.58      100  |   +0.54 1097 |   +1.04  654 |   +9.79  740 |  UC Davis
 792  Oshauna Holland           =  +1.57      294  |   +2.55  208 |   -0.97 2539 |   +8.96  801 |  Wake Forest
 793  Michaela Fairwell         =  +1.57      133  |   +1.89  374 |   -0.31 1914 |  +14.42  545 |  UC San Diego
 794  Aimee Michel              =  +1.57      358  |   +1.28  628 |   +0.29 1297 |   +9.59  752 |  New Mexico St.
 795  Tootie Lockett            =  +1.57      261  |   +1.15  681 |   +0.42 1172 |  +17.34  450 |  Mississippi St.
 796  Aniss Tagayi              =  +1.56      273  |   +1.52  506 |   +0.04 1551 |   -0.96 1552 |  Ball St.
 797  Ja'naya Meyers            =  +1.56      199  |   +1.62  465 |   -0.06 1649 |  -13.04 2467 |  Morgan St.
 798  Bryn Martin               =  +1.56      131  |   +0.84  882 |   +0.72  885 |  +22.72  283 |  Ohio St.
 799  Latazia Williamson        =  +1.56      260  |   +0.62 1030 |   +0.94  730 |   +7.53  889 |  South Dakota
 800  Jaliya Davis              =  +1.56      388  |   +1.67  449 |   -0.11 1692 |  +10.05  733 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Emma Schoen               =  +1.56      150  |   +1.56  492 |   -0.01 1601 |  +17.58  442 |  Richmond
 802  Julia Coleman             =  +1.55      327  |   +1.55  496 |   +0.00 1592 |   +9.68  749 |  UIC
 803  Aubrey Beckham            =  +1.55      283  |   -0.63 2142 |   +2.19  173 |  +16.35  479 |  Georgia
 804  Amy Terrian               =  +1.55      231  |   -0.18 1727 |   +1.73  309 |  +22.43  292 |  Michigan St.
 805  Ashley Singhateh          =  +1.55      385  |   +1.48  521 |   +0.07 1524 |   -0.30 1487 |  Indiana St.
 806  Kennedy Henry             =  +1.55      420  |   +2.45  225 |   -0.91 2482 |   -0.37 1498 |  Villanova
 807  GiGi Gamble               =  +1.55      348  |   +1.50  515 |   +0.05 1543 |   +7.45  896 |  Monmouth
 808  Kendall Carruthers        =  +1.54      247  |   +0.55 1077 |   +0.98  699 |   +3.21 1228 |  Toledo
 809  Channah Gannon            =  +1.53      162  |   +0.12 1448 |   +1.41  443 |   -4.44 1842 |  Southern Ind.
 810  Paloma Garcia Rosado      =  +1.53      227  |   +0.06 1506 |   +1.47  412 |   +2.64 1273 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Paulina Hernandez         =  +1.53      222  |   +0.97  794 |   +0.56 1035 |   -0.54 1512 |  Youngstown St.
 812  Maddy Potts               =  +1.53      174  |   +0.29 1297 |   +1.24  530 |   -1.80 1628 |  Saint Joseph's
 813  Daejah Richmond           =  +1.52      337  |   +0.31 1279 |   +1.21  551 |   +7.49  893 |  Memphis
 814  Florence Dallow           =  +1.52      196  |   +0.56 1074 |   +0.96  715 |   +8.76  812 |  Portland
 815  Myanna Hatchette          =  +1.51      317  |   +0.43 1172 |   +1.08  624 |   +5.63 1037 |  Siena
 816  Ella Trinkaus             =  +1.51      175  |   +0.26 1325 |   +1.25  523 |   +7.13  919 |  St. Bonaventure
 817  Sina Höllerl              =  +1.50      179  |   +0.92  833 |   +0.58 1010 |  +25.87  201 |  Oklahoma
 818  Natalie Wetzel            =  +1.50      193  |   +1.39  567 |   +0.11 1478 |  +18.73  408 |  Miami (FL)
 819  Sofia Munoz               =  +1.49      170  |   +1.19  664 |   +0.30 1283 |   +9.18  785 |  Georgia Tech
 820  Addie Biel                =  +1.49      190  |   +1.10  714 |   +0.39 1198 |   +4.06 1157 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Chelsea Bishop            =  +1.49      188  |   +1.41  551 |   +0.08 1516 |   +3.89 1170 |  UT Arlington
 822  Maggie Hutka              =  +1.48      225  |   +0.43 1168 |   +1.05  645 |   +3.81 1177 |  Idaho St.
 823  Brooke Bender             =  +1.48       97  |   +0.54 1091 |   +0.94  735 |  +10.79  691 |  Villanova
 824  De'Naya Rippey            =  +1.48      252  |   +1.93  358 |   -0.45 2062 |  +10.46  707 |  Duquesne
 825  La'Nya Foster             =  +1.48      318  |   +2.20  282 |   -0.72 2325 |   +5.54 1044 |  Georgia Tech
 826  Eva Agba                  =  +1.47      269  |   +0.50 1124 |   +0.97  702 |  +11.40  664 |  New Mexico St.
 827  Mikaia Litza              =  +1.47      506  |   +2.36  241 |   -0.89 2469 |   +5.75 1025 |  DePaul
 828  Natalia Martinez          =  +1.47      381  |   +0.67 1005 |   +0.80  830 |   +4.26 1139 |  San Diego St.
 829  Kloe Froebe               =  +1.47      358  |   +1.61  467 |   -0.15 1730 |  +13.36  582 |  Colorado St.
 830  Emilija Dakic             =  +1.46      136  |   +0.72  962 |   +0.74  869 |  +21.30  324 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Safi Kolliegbo            =  +1.46      282  |   +1.19  669 |   +0.28 1309 |   +0.97 1397 |  Delaware
 832  Janessa Kelley            =  +1.46      153  |   +0.22 1371 |   +1.24  532 |   -9.50 2248 |  Alabama A&M
 833  Savanna Creal             =  +1.46      235  |   +1.13  698 |   +0.33 1251 |   +4.61 1105 |  Vermont
 834  Jade Jones                =  +1.46      290  |   -0.57 2093 |   +2.03  221 |   +9.08  790 |  Cincinnati
 835  Nicole Ogun               =  +1.46      322  |   +0.77  935 |   +0.69  913 |   -7.47 2084 |  Utah St.
 836  Clare Valentine           =  +1.45      259  |   +0.11 1461 |   +1.34  474 |   +3.75 1182 |  Idaho St.
 837  McKinley Willardson       =  +1.45      233  |   -0.74 2241 |   +2.19  174 |   +7.79  871 |  California Baptist
 838  Camryn Tade               =  +1.45      337  |   +1.13  697 |   +0.32 1266 |   +3.94 1168 |  Army West Point
 839  Kayla Cooper              =  +1.44      379  |   +1.36  581 |   +0.08 1515 |   +7.96  863 |  Southern Ill.
 840  Serenity Lancaster        =  +1.44       93  |   +1.43  539 |   +0.01 1582 |  +20.30  355 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Raiane Dos Santos         =  +1.44      175  |   +0.84  880 |   +0.60  991 |   +7.15  918 |  Stony Brook
 842  Rebecca Donnelly          =  +1.43      310  |   +1.91  365 |   -0.47 2088 |   +2.20 1293 |  UC Davis
 843  Emma Briggs               =  +1.43      336  |   +0.31 1276 |   +1.12  601 |  +11.76  649 |  Furman
 844  Mackenzie Shivers         =  +1.43      123  |   +0.72  959 |   +0.71  895 |  +14.45  542 |  Oregon St.
 845  Payton Muma               =  +1.43      193  |   +1.57  488 |   -0.14 1728 |   -4.39 1837 |  Wyoming
 846  Kamora Pruitt             =  +1.42      232  |   +0.05 1521 |   +1.37  465 |   +7.52  890 |  NC State
 847  Reganne Reardon           =  +1.42      234  |   +1.22  653 |   +0.20 1397 |   +4.17 1147 |  Army West Point
 848  Sarah Owona               =  +1.41      308  |   +0.60 1048 |   +0.82  802 |   +9.80  739 |  Chattanooga
 849  Kira Reynolds             =  +1.41      180  |   +0.10 1470 |   +1.31  492 |  +16.83  465 |  Colorado
 850  Tessa Liggio              =  +1.40      298  |   +1.76  416 |   -0.35 1955 |   +1.31 1368 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Chloe Spreen              =  +1.40      152  |   +0.44 1166 |   +0.96  712 |  +11.20  671 |  Illinois St.
 852  Harissoum Coulibaly       =  +1.40      245  |   +0.74  947 |   +0.66  948 |  +17.07  460 |  Tennessee
 853  Esmeralda Enriquez        =  +1.40      383  |   +1.21  655 |   +0.18 1408 |  +11.08  680 |  Houston
 854  Jelena Bulajic            =  +1.40      363  |   +1.37  572 |   +0.03 1562 |   +9.24  780 |  Purdue
 855  Destiny Bynum-Johnson     =  +1.39      316  |   +1.07  729 |   +0.32 1264 |   -1.26 1574 |  Howard
 856  Nasi Simmons              =  +1.39      188  |   +0.54 1089 |   +0.84  789 |   +7.41  899 |  Columbia
 857  Ashlinn James             =  +1.39      153  |   +0.83  886 |   +0.55 1052 |  +22.67  285 |  Indiana
 858  Ashna Tambe               =  +1.38       97  |   +0.82  893 |   +0.56 1039 |  +12.76  607 |  Penn
 859  Noa Morro                 =  +1.38      172  |   -0.45 1993 |   +1.84  279 |  +34.64   71 |  LSU
 860  Gina Nikola Pirjak        =  +1.38      249  |   -0.46 2001 |   +1.84  278 |  +17.63  441 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Carmen Morales Romero     =  +1.37      201  |   +1.89  376 |   -0.51 2131 |  +11.57  658 |  Southern Ill.
 862  Xamiya Walton             =  +1.37      252  |   +1.39  563 |   -0.02 1610 |   +5.84 1017 |  Northwestern
 863  Alyssa Koerkenmeier       =  +1.37      281  |   -0.32 1865 |   +1.69  320 |   +6.75  960 |  Saint Louis
 864  Yakiya Milton             =  +1.36      108  |   +0.57 1069 |   +0.79  833 |  +20.94  337 |  Clemson
 865  Ariel Little              =  +1.36      261  |   +0.35 1250 |   +1.01  675 |   +7.99  860 |  Stony Brook
 866  Anna Liepina              =  +1.36      149  |   +0.70  972 |   +0.65  952 |  +19.21  390 |  Miami (FL)
 867  Carleigh Wenzel           =  +1.36      197  |   +0.33 1259 |   +1.02  665 |  +23.57  260 |  Virginia Tech
 868  Whitney Hart              =  +1.36      217  |   +0.94  820 |   +0.42 1173 |  +10.69  696 |  Southern Miss.
 869  Julia Dalan               =  +1.36      202  |   +0.55 1088 |   +0.81  811 |   +9.55  754 |  Portland
 870  Chloe Dix                 =  +1.35      154  |   +0.92  837 |   +0.44 1152 |   +7.07  923 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Miriley Simon             =  +1.35      207  |   +1.02  761 |   +0.33 1245 |   +1.54 1351 |  North Dakota St.
 872  Raevin Washington         =  +1.35      249  |   +1.51  511 |   -0.16 1735 |   +9.96  734 |  Duquesne
 873  Hannah Kohn               =  +1.35      341  |   +1.38  568 |   -0.03 1622 |  +12.39  623 |  South Fla.
 874  Alicia Mitchell           =  +1.35      117  |   +1.10  720 |   +0.25 1340 |  +11.59  657 |  Columbia
 875  Kyla Bryant               =  +1.34      250  |   +0.33 1261 |   +1.01  676 |   +6.53  970 |  Ga. Southern
 876  Samira Khalil             =  +1.34      107  |   +2.02  337 |   -0.68 2285 |   +7.89  867 |  Elon
 877  Izzy Sullivan             =  +1.34      164  |   +0.78  928 |   +0.56 1038 |   -1.22 1570 |  Nevada
 878  Marissa Gingrich          =  +1.34      114  |   +0.05 1525 |   +1.29  508 |  +15.52  504 |  NJIT
 879  Emily Eadie               =  +1.33      222  |   +0.68  997 |   +0.65  954 |   +6.58  965 |  Princeton
 880  Kylee Hunt                =  +1.33      291  |   -0.20 1740 |   +1.53  383 |   -0.48 1508 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  TaTianna Stovall          =  +1.33      245  |   +1.07  734 |   +0.26 1323 |  +10.12  729 |  Chattanooga
 882  Amaya Williams            =  +1.33      160  |   +0.29 1300 |   +1.04  653 |  +21.91  302 |  Arizona St.
 883  J'Niya Weaver             =  +1.32      179  |   +1.23  647 |   +0.09 1505 |   -0.88 1543 |  Jacksonville
 884  Mikayla Werner            =  +1.32      286  |   -0.56 2081 |   +1.88  261 |   +3.54 1203 |  St. Thomas (MN)
 885  Reyleigh Hess             =  +1.32      279  |   +1.30  618 |   +0.02 1570 |   +8.26  839 |  California Baptist
 886  Mackenzie Pettinelli      =  +1.32      247  |   +0.69  986 |   +0.63  968 |   +6.18  992 |  St. Bonaventure
 887  Lauren Johnson            =  +1.32      271  |   -0.12 1665 |   +1.44  429 |   +3.01 1243 |  Utah Valley
 888  Loghan Johnson            =  +1.32      171  |   +0.51 1113 |   +0.80  822 |  +12.73  609 |  UNCW
 889  Gerda Raulusaityte        =  +1.32      259  |   +0.67 1004 |   +0.64  957 |   +6.80  957 |  Arizona
 890  Courtenay Lee             =  +1.32      107  |   +0.03 1536 |   +1.29  512 |   -6.98 2056 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jada Kendrick             =  +1.32      216  |   -0.92 2390 |   +2.24  158 |   +2.66 1272 |  Howard
 892  Amanda Muse               =  +1.32      110  |   +0.89  855 |   +0.43 1158 |  +23.27  267 |  UCLA
 893  Tiara Bellamy             =  +1.31      240  |   +0.77  934 |   +0.55 1058 |   +7.04  928 |  UMBC
 894  Aubrey Shaw               =  +1.31      173  |   +0.04 1535 |   +1.27  515 |   +6.48  975 |  Harvard
 895  Ally Hollifield           =  +1.31      290  |   +0.23 1356 |   +1.07  628 |   +6.86  952 |  Western Caro.
 896  Lauren Bailey             =  +1.31      153  |   -0.39 1942 |   +1.70  316 |  +16.80  466 |  Furman
 897  Harmonie Ware             =  +1.31      177  |   +0.23 1355 |   +1.07  631 |  +16.33  480 |  Georgia
 898  Kobe Johnson              =  +1.30      126  |   +0.60 1041 |   +0.70  903 |   +4.18 1146 |  UTEP
 899  Ava Schmidt               =  +1.30      109  |   +0.60 1049 |   +0.71  899 |  +16.41  478 |  Santa Clara
 900  Kejia Ran                 =  +1.30      206  |   +0.29 1292 |   +1.00  685 |   +7.30  907 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jaleesa Molina            =  +1.29      232  |   -0.29 1827 |   +1.59  367 |  +11.74  651 |  Syracuse
 902  Paris Gilmore             =  +1.29      147  |   +0.95  816 |   +0.34 1243 |   +8.13  850 |  Marshall
 903  Anastasija Veljovic       =  +1.28      282  |   -1.12 2539 |   +2.39  119 |   +6.43  977 |  Fordham
 904  Kinley Lewis              =  +1.28      171  |   +0.25 1334 |   +1.03  663 |  +10.87  689 |  James Madison
 905  Claire Fraser             =  +1.27      315  |   +1.53  502 |   -0.26 1848 |   +3.95 1165 |  Seattle U
 906  Chinenye Odenigbo         =  +1.27      225  |   +0.80  909 |   +0.47 1123 |   +5.56 1043 |  Massachusetts
 907  Sarah Taub                =  +1.27      120  |   -0.80 2297 |   +2.06  209 |   -2.13 1650 |  McNeese
 908  Kristen McMillan          =  +1.26      271  |   +0.01 1550 |   +1.25  520 |   +2.81 1259 |  Indiana St.
 909  Viki Matulevicius         =  +1.26      133  |   +0.70  980 |   +0.57 1028 |   +3.01 1244 |  Towson
 910  Idara Udo                 =  +1.26      257  |   -0.03 1599 |   +1.30  501 |   -2.28 1661 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Danae Powell              =  +1.26      267  |   -1.50 2772 |   +2.76   67 |   +8.24  841 |  LMU (CA)
 912  Shannon Blacher           =  +1.26      235  |   +0.37 1230 |   +0.89  764 |   -7.49 2087 |  Southern Ind.
 913  Imani Lester              =  +1.26      196  |   -0.15 1693 |   +1.41  446 |  +16.88  463 |  Rutgers
 914  Gabbie Grooms             =  +1.26      282  |   +0.32 1266 |   +0.93  738 |  +10.13  728 |  Chattanooga
 915  Jessica Petrie            =  +1.25      188  |   +0.47 1142 |   +0.78  841 |  +15.66  499 |  Indiana
 916  Kate Clarke               =  +1.25      474  |   +0.80  912 |   +0.46 1130 |   +5.75 1026 |  DePaul
 917  Ramiyah Byrd              =  +1.25      104  |   +0.59 1051 |   +0.66  949 |  +18.31  421 |  Wake Forest
 918  Solenne Olenga            =  +1.25      229  |   +0.31 1281 |   +0.94  734 |   -0.48 1506 |  Lamar University
 919  Taya Ellis                =  +1.25      224  |   -0.25 1786 |   +1.50  403 |  +19.73  371 |  Butler
 920  Mary Carter               =  +1.25      376  |   +1.28  625 |   -0.03 1624 |   +7.44  898 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Trinity Moore             =  +1.24      280  |   +0.57 1067 |   +0.67  936 |   +9.30  772 |  James Madison
 922  Jayda McNabb              =  +1.24      374  |   +0.71  970 |   +0.53 1069 |   +3.05 1236 |  Air Force
 923  Laylah Reese              =  +1.24      261  |   -0.34 1882 |   +1.58  373 |   -3.19 1735 |  Central Ark.
 924  Brilee Price              =  +1.24      173  |   +0.43 1175 |   +0.81  818 |  +10.54  704 |  Austin Peay
 925  NYA.ROBERTSON             =  +1.23      200  |   +1.12  703 |   +0.11 1480 |  +19.81  368 |  Tennessee
 926  Emily Robinson            =  +1.22      418  |   +1.40  555 |   -0.18 1754 |  +10.59  702 |  Arkansas
 927  Stella Lockhart           =  +1.22      162  |   +0.23 1365 |   +1.00  687 |   +7.04  929 |  Georgetown
 928  Jadyn Atchison            =  +1.22      246  |   +1.64  459 |   -0.42 2026 |   -1.13 1564 |  App State
 929  Brooke Wilson             =  +1.22      266  |   -0.13 1672 |   +1.35  470 |   +4.41 1126 |  Army West Point
 930  Fiona Madigan             =  +1.22      105  |   +0.33 1263 |   +0.89  765 |   +4.13 1148 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Kynnedi Davis             =  +1.21      299  |   +1.31  611 |   -0.10 1676 |   +7.73  877 |  Southern Ill.
 932  Naomy Zonzon-Huyghe       =  +1.21      174  |   -0.51 2038 |   +1.72  311 |   +8.31  836 |  UC Santa Barbara
 933  Sophia Gregory            =  +1.21      226  |   -0.43 1983 |   +1.64  341 |   -2.13 1651 |  Liberty
 934  Marley Bell               =  +1.21      146  |   +1.25  641 |   -0.05 1638 |   +3.57 1201 |  Bethune-Cookman
 935  Malia Ruud                =  +1.21      253  |   -0.13 1671 |   +1.34  475 |   -1.60 1617 |  Washington St.
 936  Summer Yancy              =  +1.20      360  |   +0.48 1134 |   +0.72  888 |   +5.52 1045 |  George Mason
 937  Zara Russell              =  +1.20      170  |   +1.06  737 |   +0.14 1445 |  +16.31  481 |  California
 938  Molly Rullo               =  +1.20      319  |   +1.01  769 |   +0.20 1400 |   +2.88 1253 |  Drexel
 939  Kate Hollifield           =  +1.20      265  |   +1.08  726 |   +0.12 1465 |   +7.74  876 |  Western Caro.
 940  Carmaya Bowman            =  +1.20      156  |   +0.19 1397 |   +1.02  673 |   -1.96 1638 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Praise Egharevba          =  +1.20      142  |   +0.39 1208 |   +0.81  819 |   +3.48 1209 |  UTSA
 942  Elisabeth Aegisdottir     =  +1.20      198  |   +0.55 1081 |   +0.65  956 |   -1.93 1635 |  Liberty
 943  Jayden McBride            =  +1.20      181  |   +1.04  749 |   +0.16 1430 |   +2.02 1309 |  App State
 944  Dyani Ananiev             =  +1.19      257  |   +0.97  799 |   +0.23 1361 |   +4.13 1150 |  Portland
 945  Eve Alexander             =  +1.19      160  |   +0.32 1270 |   +0.87  773 |   +2.02 1307 |  FGCU
 946  Hodaya Kabada             =  +1.19      119  |   +0.62 1031 |   +0.58 1012 |   +4.12 1152 |  CSUN
 947  AVERY.HURST               =  +1.19      314  |   +1.33  598 |   -0.14 1726 |   -6.76 2042 |  Kansas City
 948  Awa Fane                  =  +1.19      150  |   -0.29 1822 |   +1.48  407 |   +9.45  764 |  Stony Brook
 949  Esther Rodellar           =  +1.18      194  |   +0.66 1011 |   +0.52 1077 |   -0.57 1517 |  Sam Houston
 950  Zoe Brooks                =  +1.18      301  |   +0.61 1035 |   +0.57 1025 |   +4.94 1083 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Darrionna Howard          =  +1.18      215  |   +0.81  903 |   +0.37 1217 |   -2.01 1643 |  N.C. A&T
 952  Toby Nweke                =  +1.18       95  |   -0.18 1729 |   +1.36  469 |  +12.08  639 |  Princeton
 953  Reagan Hurst              =  +1.17      210  |   +1.27  631 |   -0.10 1683 |   +5.57 1042 |  Massachusetts
 954  Aniya Hooker              =  +1.17      318  |   +1.69  437 |   -0.52 2134 |   +3.53 1205 |  Santa Clara
 955  Alannah Nerocker          =  +1.17      195  |   -1.42 2724 |   +2.59   94 |   +2.16 1298 |  Bethune-Cookman
 956  Kyiah Prestridge          =  +1.16      260  |   +1.58  486 |   -0.41 2022 |  +12.70  610 |  Arkansas
 957  Grace Galbavy             =  +1.16      243  |   -0.97 2425 |   +2.13  188 |   +8.08  856 |  Wake Forest
 958  Angelica Velez            =  +1.16      206  |   +0.71  968 |   +0.45 1137 |  +14.30  549 |  Syracuse
 959  Trinity Holsinger         =  +1.16       94  |   +1.27  634 |   -0.11 1694 |   +5.93 1013 |  Liberty
 960  Erin Condron              =  +1.15      236  |   +0.28 1305 |   +0.87  774 |   +3.60 1200 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Laine McGurk              =  +1.15      317  |   -0.08 1633 |   +1.23  539 |   +3.02 1242 |  Drexel
 962  Teryn Gardner             =  +1.15      317  |   +2.13  302 |   -0.98 2544 |   +3.95 1166 |  Gonzaga
 963  Camila De Pool            =  +1.15      100  |   +0.13 1444 |   +1.02  672 |   +4.31 1132 |  Col. of Charleston
 964  Casey Harter              =  +1.14      464  |   +2.27  263 |   -1.13 2645 |   +4.22 1143 |  Northwestern
 965  Cori Allen                =  +1.13      212  |   +0.96  801 |   +0.17 1425 |   +5.79 1021 |  Dayton
 966  Seleh Harmon              =  +1.12      290  |   +1.46  530 |   -0.33 1932 |   +5.69 1032 |  Pepperdine
 967  Filippa Tilliander        =  +1.12      126  |   -0.42 1973 |   +1.55  379 |  +13.29  590 |  Oregon
 968  Olivia Johnston           =  +1.12      218  |   -0.10 1653 |   +1.23  541 |   -0.92 1549 |  Lehigh
 969  Kortney Doman             =  +1.12      377  |   +0.11 1464 |   +1.01  674 |   +1.07 1388 |  Southern Utah
 970  Kayl Petersen             =  +1.12      307  |   +0.75  940 |   +0.37 1211 |   +5.34 1054 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  McKynnlie Dalan           =  +1.12      184  |   +0.60 1043 |   +0.51 1083 |   +6.34  984 |  Gonzaga
 972  Hillary Dawson            =  +1.11      193  |   +0.42 1180 |   +0.69  911 |  +16.54  475 |  Louisiana Tech
 973  McKayla Hosley            =  +1.11      166  |   +0.78  924 |   +0.33 1253 |   -2.61 1685 |  Longwood
 974  Ivona Djikanovic          =  +1.11      281  |   +0.79  917 |   +0.32 1259 |   +4.83 1088 |  St. Bonaventure
 975  Jocelyne Grier            =  +1.11      454  |   +0.74  942 |   +0.36 1218 |   +6.10  999 |  Boston College
 976  Sammie Wagner             =  +1.11      276  |   +1.61  470 |   -0.50 2110 |   +3.48 1207 |  San Diego
 977  Alayna Rocco              =  +1.11      151  |   +0.33 1258 |   +0.77  853 |   +5.35 1053 |  Harvard
 978  Mia Kalich                =  +1.11      236  |   +0.44 1161 |   +0.67  941 |   +0.55 1422 |  Youngstown St.
 979  Jada Maples               =  +1.11       98  |   +1.05  744 |   +0.06 1536 |  +18.26  424 |  Missouri
 980  Gabriella Kelley          =  +1.11      127  |   +0.55 1078 |   +0.55 1053 |   +9.53  758 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Caterina Piatti           =  +1.11      322  |   +1.70  434 |   -0.60 2201 |   +8.58  821 |  Virginia
 982  Fiona Hastick             =  +1.10      307  |   +0.40 1189 |   +0.70  909 |   +3.30 1219 |  Army West Point
 983  Marta Fernandez           =  +1.10      228  |   +0.98  782 |   +0.12 1472 |   +7.76  874 |  Cincinnati
 984  Amirah Anderson           =  +1.10      341  |   +1.56  494 |   -0.46 2071 |  +24.05  250 |  Alabama
 985  Kennedy Umeh              =  +1.10      131  |   +0.13 1442 |   +0.96  713 |   -2.72 1694 |  Stanford
 986  Bri Robinson              =  +1.09      214  |   +0.49 1133 |   +0.61  987 |   +9.26  778 |  South Dakota
 987  Adama Badjie Coly         =  +1.09      186  |   +0.83  885 |   +0.26 1326 |   +5.58 1041 |  FIU
 988  Lucia France              =  +1.09      173  |   +0.77  932 |   +0.32 1269 |   +6.87  948 |  ETSU
 989  Ava Andrews               =  +1.08      248  |   +0.68  998 |   +0.40 1193 |   -0.66 1523 |  Delaware
 990  Caitlin Staley            =  +1.07      128  |   +0.87  862 |   +0.20 1395 |  +29.97  133 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Kaliyah Sain              =  +1.07      328  |   +1.09  724 |   -0.02 1606 |   -5.61 1939 |  Maine
 992  Nicole Torresani          =  +1.07      369  |   +0.15 1432 |   +0.92  746 |   +6.87  950 |  VCU
 993  Meri Kanerva              =  +1.06      393  |   +0.44 1160 |   +0.62  972 |   +3.26 1223 |  Xavier
 994  Aima Ofunrein             =  +1.06      246  |   +1.35  588 |   -0.29 1880 |   +1.34 1363 |  Brown
 995  Rubi Gray                 =  +1.06      246  |   -0.14 1680 |   +1.20  557 |  +13.50  577 |  Fresno St.
 996  Allie Ziebell             =  +1.06      173  |   +1.16  674 |   -0.10 1684 |   +9.60  751 |  UConn
 997  Paige Kohler              =  +1.05      233  |   -0.68 2193 |   +1.73  308 |   +5.60 1040 |  Fairfield
 998  Jessica Ajayi             =  +1.05      135  |   +0.83  889 |   +0.22 1368 |   +7.99  861 |  San Diego
 999  Destiny Thomas            =  +1.05      252  |   +0.84  883 |   +0.21 1382 |   +5.06 1074 |  Memphis
1000  Delilah Soltys            =  +1.05      272  |   -0.01 1576 |   +1.06  637 |   +8.53  824 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Maren Westin              =  +1.05      126  |   +0.47 1143 |   +0.58 1011 |   +7.76  872 |  Green Bay
1002  Kendall Hendrix           =  +1.05      245  |   -0.08 1638 |   +1.13  593 |   -2.92 1715 |  Loyola Chicago
1003  Lyriq Mastin              =  +1.05      217  |   -0.05 1612 |   +1.09  619 |   +3.34 1217 |  Tennessee Tech
1004  Brynna Pukis              =  +1.05      215  |   -0.32 1855 |   +1.37  466 |  +12.48  619 |  Idaho
1005  Savannah Curry            =  +1.04      201  |   +0.24 1348 |   +0.80  823 |  +13.80  566 |  South Fla.
1006  Maggie Taylor             =  +1.04      140  |   +0.25 1340 |   +0.79  838 |   +2.11 1301 |  Drake
1007  Evie Bruce                =  +1.03      138  |   +0.80  907 |   +0.23 1356 |  +13.26  591 |  Chattanooga
1008  Mariyah Noel              =  +1.03      220  |   -1.39 2701 |   +2.42  113 |   +7.94  865 |  Kansas
1009  Eris Lester               =  +1.03      125  |   +1.14  692 |   -0.11 1690 |  +16.64  473 |  Virginia
1010  Monet Dance               =  +1.02      205  |   +0.35 1243 |   +0.67  934 |   +3.77 1180 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Kaitlin Cassidy           =  +1.02      175  |   +0.91  845 |   +0.12 1475 |   -2.06 1646 |  SIUE
1012  Keonni Lewis              =  +1.02       93  |   +1.32  605 |   -0.30 1902 |   +5.61 1038 |  UNLV
1013  Hadley Thul               =  +1.02      253  |   +1.87  380 |   -0.85 2435 |   -2.30 1665 |  South Dakota St.
1014  Abbey Schreacke           =  +1.02      183  |   +1.45  533 |   -0.43 2045 |  +10.73  692 |  Missouri
1015  Tierney Madigan           =  +1.01      315  |   +1.66  451 |   -0.64 2254 |   -3.21 1736 |  Milwaukee
1016  Keira Scott               =  +1.01      223  |   -0.17 1713 |   +1.18  568 |  +15.10  521 |  Syracuse
1017  Alyssa Berry              =  +1.01      189  |   +0.97  792 |   +0.04 1553 |   +4.23 1141 |  Purdue Fort Wayne
1018  Melicia Nelson            =  +1.01      186  |   +0.04 1532 |   +0.97  707 |   +2.52 1278 |  Southern Utah
1019  Yasmeen Schmidt           =  +1.01      178  |   +0.74  943 |   +0.26 1327 |   +8.55  822 |  Grand Canyon
1020  Brianne Bailey            =  +1.01      116  |   +0.78  927 |   +0.22 1367 |   +2.16 1297 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Brianna Mead              =  +1.00      215  |   +1.08  728 |   -0.07 1661 |   -0.72 1531 |  North Florida
1022  Anne Bair                 =  +1.00      308  |   +0.86  869 |   +0.14 1447 |   +3.51 1206 |  George Washington
1023  Lucile Jerome             =  +1.00      376  |   +1.96  348 |   -0.96 2530 |   +2.87 1255 |  Xavier
1024  Maliyah Meeks             =  +1.00      162  |   +0.95  814 |   +0.05 1545 |   -2.60 1684 |  Troy
1025  Zachara Perkins           =  +1.00      412  |   +1.02  765 |   -0.02 1608 |  +14.83  530 |  Rutgers
1026  Morgan Hawkins            =  +1.00      148  |   +0.89  853 |   +0.11 1485 |  -17.10 2664 |  Northern Ariz.
1027  Olivia Schmitt            =  +0.99       97  |   +0.31 1275 |   +0.68  931 |  +17.93  436 |  Syracuse
1028  Regan Williams            =  +0.99      144  |   +0.52 1110 |   +0.47 1120 |   +8.12  852 |  Kansas
1029  Ayala Oren                =  +0.99      402  |   +0.47 1148 |   +0.52 1076 |   +8.09  855 |  Duquesne
1030  Caroline Dotsey           =  +0.99      261  |   +0.68 1001 |   +0.31 1278 |   +2.19 1296 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Anala Nelson              =  +0.99      292  |   -0.31 1840 |   +1.30  500 |   +5.38 1051 |  ETSU
1032  Martina Boba              =  +0.99      252  |   +0.23 1357 |   +0.75  862 |   +8.99  795 |  Bryant
1033  Asha Nightingale          =  +0.98      169  |   +0.17 1416 |   +0.81  807 |   +7.18  915 |  Davidson
1034  Ellie McDermid            =  +0.98      386  |   +0.00 1561 |   +0.98  698 |   +0.12 1463 |  Bradley
1035  Mya Moore                 =  +0.98      324  |   +0.73  952 |   +0.25 1344 |   -0.29 1486 |  Creighton
1036  Kaylea Lacey              =  +0.98      286  |   +0.91  839 |   +0.06 1530 |   +3.10 1234 |  Wichita St.
1037  Ashleigh Battle           =  +0.97      200  |   -0.32 1864 |   +1.30  498 |   -7.42 2081 |  Charleston So.
1038  Rylie Hite                =  +0.97      217  |   +0.94  817 |   +0.03 1565 |   -0.33 1491 |  East Carolina
1039  Samirah Mamoudou          =  +0.97      215  |   +1.63  463 |   -0.66 2271 |   -4.10 1817 |  Jacksonville
1040  Isaline Alexander         =  +0.97      117  |   +0.44 1163 |   +0.52 1073 |  +27.33  175 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Nia Scott                 =  +0.97      308  |   +0.27 1318 |   +0.70  902 |   +8.70  814 |  Bryant
1042  Avery Sussex              =  +0.96      350  |   +0.68  996 |   +0.28 1303 |   +0.69 1417 |  UC Davis
1043  Jenna Lawrence            =  +0.96       96  |   +0.94  821 |   +0.03 1566 |  +19.18  391 |  Clemson
1044  Hannah Linthacum          =  +0.96      228  |   +0.81  899 |   +0.15 1438 |   +7.05  926 |  Missouri St.
1045  Pinja Paananen            =  +0.96      101  |   +0.30 1289 |   +0.67  937 |  +10.65  699 |  Sacramento St.
1046  Ashleigh Connor           =  +0.96      322  |   +0.69  987 |   +0.27 1316 |  +13.61  571 |  Iowa St.
1047  Landon Forbes             =  +0.96      197  |   +0.79  920 |   +0.17 1424 |   +7.62  882 |  Missouri St.
1048  Destinee Hooks            =  +0.95      339  |   +0.50 1125 |   +0.45 1134 |   +9.48  761 |  Texas Tech
1049  Shay Ijiwoye              =  +0.95      456  |   +0.93  827 |   +0.02 1574 |   -5.02 1892 |  Stanford
1050  Amelia Pfeiffer           =  +0.95      151  |   +0.39 1213 |   +0.56 1029 |   +6.25  990 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Avory DeCoite             =  +0.95      110  |   +0.23 1367 |   +0.72  884 |   +1.24 1371 |  Montana
1052  Piper Engelby             =  +0.95      330  |   -0.34 1879 |   +1.29  511 |   +6.26  988 |  NJIT
1053  Mia Broom                 =  +0.95      419  |   +1.07  731 |   -0.12 1708 |   +4.51 1114 |  Columbia
1054  Kate Wernli               =  +0.94      212  |   +0.61 1033 |   +0.33 1250 |   -0.67 1526 |  New Mexico
1055  Jazmyne Jackson           =  +0.94      313  |   +1.55  495 |   -0.61 2219 |   -0.59 1520 |  Louisiana
1056  Kennedy Harris            =  +0.94      252  |   +0.44 1164 |   +0.50 1091 |  +13.93  561 |  West Virginia
1057  Jyah LoVett               =  +0.94      265  |   +0.39 1216 |   +0.55 1047 |   +1.69 1343 |  Toledo
1058  Sophie Hawkinson          =  +0.94      229  |   +0.97  790 |   -0.03 1626 |   -0.83 1538 |  North Dakota St.
1059  Mable Doumbia             =  +0.93      202  |   -0.02 1584 |   +0.95  721 |   +4.66 1102 |  FIU
1060  Adriana Robles            =  +0.92      280  |   -0.03 1591 |   +0.95  723 |   -2.89 1712 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Yahmani McKayle           =  +0.92      334  |   +0.18 1411 |   +0.74  870 |   +1.42 1358 |  Massachusetts
1062  Macy Spencer              =  +0.91      397  |   -0.29 1819 |   +1.20  555 |   +6.05 1003 |  VCU
1063  Rieyan DeSouze            =  +0.91      217  |   +0.23 1363 |   +0.69  918 |   +8.34  834 |  Texas A&M
1064  Lynn Peters               =  +0.91      116  |   +0.70  973 |   +0.21 1386 |   +1.36 1362 |  Liberty
1065  Cerina Rolle              =  +0.91      351  |   +1.05  741 |   -0.15 1732 |   -1.60 1618 |  FGCU
1066  Karrington Asp            =  +0.90      264  |   +0.73  954 |   +0.18 1416 |   -1.28 1575 |  North Dakota St.
1067  Kiera Pemberton           =  +0.90      283  |   +0.99  777 |   -0.09 1673 |   +4.36 1130 |  San Diego
1068  Grace Mbugua              =  +0.90      138  |   +0.57 1066 |   +0.33 1254 |  +26.40  191 |  Louisville
1069  Kate Amelotte             =  +0.90      173  |   -0.17 1724 |   +1.07  632 |   +0.35 1445 |  Creighton
1070  Krista Lukasevica         =  +0.90      167  |   +0.17 1420 |   +0.73  877 |   +3.47 1210 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Sylvie Jackson            =  +0.90      113  |   -0.01 1573 |   +0.91  753 |   +8.39  830 |  Davidson
1072  Dany Diaz                 =  +0.90      185  |   -0.16 1711 |   +1.06  639 |   +8.67  817 |  Siena
1073  Tamya Smith               =  +0.89      238  |   +1.79  403 |   -0.90 2478 |   +3.84 1175 |  Memphis
1074  Stephanie Okechukwu       =  +0.89      191  |   -0.01 1574 |   +0.90  755 |  +12.53  616 |  Texas Tech
1075  Anyla Herbert             =  +0.89      297  |   +0.85  874 |   +0.04 1555 |   +1.43 1356 |  Iona
1076  Arianna Jackson           =  +0.89      304  |   +0.21 1380 |   +0.68  929 |  +12.34  625 |  Iowa St.
1077  Ashley Redd               =  +0.89      208  |   -0.54 2068 |   +1.43  432 |   +1.61 1350 |  Binghamton
1078  Kayleigh Heckel           =  +0.89      124  |   +0.21 1381 |   +0.68  932 |   +7.62  883 |  UConn
1079  Princess Okafor Nweze     =  +0.89      142  |   +0.58 1062 |   +0.31 1275 |   +0.80 1406 |  CSUN
1080  Evyn Carrier              =  +0.88      171  |   +1.33  600 |   -0.45 2056 |   +9.44  766 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Natalie Fox               =  +0.88      215  |   -0.32 1862 |   +1.21  554 |   +3.17 1231 |  William & Mary
1082  Miyah Verse               =  +0.88      345  |   +0.27 1310 |   +0.61  986 |   +6.14  996 |  Texas A&M
1083  Lana McCarthy             =  +0.88      202  |   +0.81  905 |   +0.07 1526 |   +6.77  958 |  Fairfield
1084  Ramiah Augurson           =  +0.88      214  |   -0.64 2157 |   +1.52  390 |  +11.13  676 |  Southern Miss.
1085  Jasmyn Lott               =  +0.88      341  |   +1.15  676 |   -0.28 1874 |   -1.46 1592 |  UNLV
1086  Raven Preston             =  +0.87      196  |   +0.95  809 |   -0.08 1664 |   -0.17 1482 |  App State
1087  Jaelynn Scott             =  +0.87       99  |   +0.26 1330 |   +0.62  974 |  +21.11  328 |  Tulsa
1088  Madison Naro              =  +0.87      264  |   +0.36 1235 |   +0.51 1090 |   +7.25  908 |  UC Santa Barbara
1089  Alexis Cortez             =  +0.87      333  |   +0.99  778 |   -0.12 1709 |   +2.59 1275 |  Air Force
1090  Shariah Gailes            =  +0.87      217  |   +1.31  607 |   -0.44 2055 |   -1.44 1588 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ines Bettencourt          =  +0.87      332  |   -0.11 1662 |   +0.98  700 |   +3.03 1238 |  Gonzaga
1092  Mauriana Hashemian-Orr    =  +0.86       95  |   -0.09 1639 |   +0.95  726 |  +12.90  603 |  UC Santa Barbara
1093  Shadasia Brackens         =  +0.86      235  |   +0.80  910 |   +0.06 1529 |   -1.49 1595 |  Old Dominion
1094  Veronaye Charlton         =  +0.86      224  |   +0.29 1301 |   +0.58 1018 |   +5.96 1009 |  Austin Peay
1095  Kennedy Langham           =  +0.86      163  |   -0.67 2183 |   +1.53  386 |   +3.39 1213 |  Southern Miss.
1096  Sania Richardson          =  +0.86      274  |   -0.55 2073 |   +1.41  445 |   +9.45  763 |  Auburn
1097  Ni'Kiah Chesterfield      =  +0.86      232  |   +1.14  687 |   -0.29 1883 |   +6.38  981 |  Marshall
1098  Jeriyah Baines            =  +0.86       95  |   +0.53 1103 |   +0.33 1249 |   -3.05 1722 |  East Texas A&M
1099  Gia Vukona                =  +0.86      121  |   +0.00 1560 |   +0.85  781 |   +3.13 1232 |  Idaho St.
1100  Amaia Jackson             =  +0.85       94  |   +1.16  672 |   -0.31 1909 |  +20.05  364 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Ava Leroux                =  +0.85      213  |   +1.14  689 |   -0.29 1887 |   +1.51 1354 |  Robert Morris
1102  Heloisa Carrera           =  +0.85      291  |   +0.15 1434 |   +0.70  901 |  +19.01  395 |  Arizona St.
1103  E'Marriha Johnson         =  +0.85      180  |   +1.72  427 |   -0.87 2454 |  +12.88  604 |  Louisiana Tech
1104  Tamia Watkins             =  +0.85      311  |   +0.32 1267 |   +0.52 1074 |   +3.36 1214 |  Elon
1105  Tatum Woodson             =  +0.85      234  |   -0.15 1697 |   +1.00  686 |   -7.47 2085 |  Belmont
1106  Jovi Lefotu               =  +0.84      208  |   -0.63 2137 |   +1.47  413 |   -3.46 1760 |  Hawaii
1107  Olivia Klanac             =  +0.84      296  |   +2.57  201 |   -1.73 2946 |   +1.76 1337 |  Coastal Carolina
1108  Emmah McAmis              =  +0.84      299  |   +1.28  627 |   -0.44 2052 |   +4.26 1137 |  ETSU
1109  Anaiah Jenkins            =  +0.83      140  |   +0.26 1327 |   +0.57 1019 |   -0.85 1541 |  Radford
1110  Molly Ladwig              =  +0.83      212  |   -0.31 1844 |   +1.14  587 |  +11.94  640 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Mallory Miller            =  +0.83      118  |   +0.96  803 |   -0.13 1718 |  +15.54  503 |  Florida
1112  Francesca Baldassarre     =  +0.83       99  |   +0.25 1332 |   +0.58 1016 |  +25.86  202 |  Virginia Tech
1113  Angela Williams           =  +0.83      247  |   +0.71  966 |   +0.12 1474 |   +4.79 1091 |  UMBC
1114  Winner Bartholomew        =  +0.83      246  |   +0.56 1073 |   +0.27 1318 |   +6.80  956 |  Georgetown
1115  Mia Mancini               =  +0.83      337  |   +0.26 1320 |   +0.56 1037 |   +8.07  857 |  Bryant
1116  Ajong Lual                =  +0.82      100  |   -0.01 1572 |   +0.83  795 |   +9.32  771 |  Sacramento St.
1117  Katie Donovan             =  +0.82      276  |   +0.18 1404 |   +0.64  958 |   +1.37 1360 |  Davidson
1118  Amani Jenkins             =  +0.82       93  |   -0.00 1568 |   +0.83  800 |  +24.30  245 |  Virginia Tech
1119  Jocelyn Land              =  +0.82      206  |   +1.21  658 |   -0.39 1983 |   -4.05 1809 |  Montana
1120  Kaemyn Bekemeier          =  +0.82      353  |   -0.60 2111 |   +1.42  440 |   +5.11 1065 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Breauna Ware              =  +0.82      325  |   +0.24 1349 |   +0.58 1008 |   +6.92  943 |  Wake Forest
1122  Nila Giraud               =  +0.81      134  |   +0.30 1287 |   +0.52 1082 |   +8.29  838 |  Siena
1123  Deborah Davenport         =  +0.81      152  |   -1.01 2461 |   +1.82  286 |  +18.39  417 |  Arizona St.
1124  Macey Fegan               =  +0.81      332  |   +1.09  725 |   -0.27 1866 |   -6.14 1981 |  Akron
1125  Lydia Ledford             =  +0.81      237  |   -0.32 1859 |   +1.13  594 |   +9.32  770 |  Chattanooga
1126  J'Adore Young             =  +0.81      344  |   +1.02  757 |   -0.22 1801 |   -3.70 1778 |  Providence
1127  Brooke McLeod             =  +0.80      279  |   -0.23 1761 |   +1.03  660 |   +4.81 1089 |  Dayton
1128  Gabby Casey               =  +0.80      303  |   +1.02  764 |   -0.21 1799 |   -3.86 1790 |  Saint Joseph's
1129  Mackenzie Chatfield       =  +0.80      421  |   +0.63 1027 |   +0.17 1420 |   -3.13 1732 |  Washington St.
1130  Mya Kone                  =  +0.80      370  |   -0.95 2408 |   +1.75  303 |   +1.75 1339 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Millie Pearson            =  +0.80      123  |   +0.69  989 |   +0.11 1483 |   -7.48 2086 |  Morehead St.
1132  Olivia Leung              =  +0.79      356  |   +0.74  950 |   +0.06 1537 |   +4.05 1159 |  Dayton
1133  Kennedy Holman            =  +0.79      133  |   -0.63 2140 |   +1.42  438 |  +13.08  599 |  Oregon
1134  Anna Foley                =  +0.79      201  |   +0.54 1090 |   +0.24 1351 |   +1.00 1394 |  Villanova
1135  Sharnecce Currie-Jelks    =  +0.78      361  |   +1.37  570 |   -0.59 2195 |   +9.44  765 |  Murray St.
1136  Talia Maxwell             =  +0.78      236  |   +1.77  411 |   -0.99 2557 |   -0.34 1494 |  Cal St. Fullerton
1137  Elise Horne               =  +0.78      118  |   +0.95  808 |   -0.18 1752 |   -7.75 2112 |  UTRGV
1138  Jania Akins               =  +0.78      104  |   +0.35 1249 |   +0.43 1162 |   -4.16 1823 |  Canisius
1139  Reese Zemitis             =  +0.77      319  |   +1.21  657 |   -0.44 2046 |   -0.23 1484 |  Bucknell
1140  Adrianna Gonzalez         =  +0.77      327  |   +1.15  684 |   -0.37 1972 |   +1.64 1346 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  KaMyra Barber             =  +0.77      223  |   +0.20 1390 |   +0.58 1014 |   +5.00 1077 |  North Texas
1142  Believe Tshibangu         =  +0.77      207  |   +0.29 1295 |   +0.48 1112 |   -6.16 1983 |  Eastern Mich.
1143  Larissa Hubbard           =  +0.77      136  |   -1.24 2625 |   +2.00  230 |   +5.34 1055 |  Lamar University
1144  Soma Okolo                =  +0.77      113  |   +0.79  918 |   -0.02 1613 |  +19.74  370 |  Miami (FL)
1145  Gabriela Escorial Ferrero =  +0.77      162  |   +0.39 1210 |   +0.38 1203 |   +5.65 1035 |  Seattle U
1146  Carmen Richardson         =  +0.76      263  |   -1.29 2651 |   +2.05  214 |   +4.75 1095 |  ETSU
1147  Krystal Arnason           =  +0.76      238  |   -0.19 1735 |   +0.96  718 |   +2.06 1303 |  Idaho St.
1148  Talayah Walker            =  +0.76      391  |   +1.51  510 |   -0.75 2352 |   +0.92 1401 |  Georgia Tech
1149  Francie Morris            =  +0.76      262  |   +0.37 1229 |   +0.38 1199 |   -7.67 2102 |  Samford
1150  Jasmine Timmerson         =  +0.75      166  |   -0.34 1886 |   +1.10  613 |   +5.78 1023 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Erica Carr                =  +0.75      232  |   +0.58 1060 |   +0.17 1422 |  -10.29 2300 |  Northwestern St.
1152  Madisyn Jordan            =  +0.75      145  |   -0.08 1635 |   +0.83  793 |  +11.03  681 |  Wake Forest
1153  Samara Morrow             =  +0.75      161  |   +1.36  579 |   -0.61 2222 |  +13.14  595 |  Abilene Christian
1154  KK Brodie                 =  +0.74      245  |   -0.06 1618 |   +0.80  828 |   -7.53 2092 |  Belmont
1155  Sofia Alonso              =  +0.74      383  |   +2.50  216 |   -1.76 2962 |   +5.94 1011 |  California Baptist
1156  Kirston Verhulst          =  +0.74      320  |   +0.23 1362 |   +0.51 1085 |   +1.05 1390 |  Middle Tenn.
1157  Olivia Downs              =  +0.74      256  |   +0.26 1322 |   +0.48 1113 |   +5.42 1050 |  South Dakota
1158  Elina Aarnisalo           =  +0.73      212  |   +1.17  671 |   -0.44 2054 |   +9.53  757 |  UCLA
1159  Ivy Brown                 =  +0.73      243  |   -0.34 1881 |   +1.06  636 |  +12.29  628 |  Fresno St.
1160  Stella Sakalas            =  +0.72      116  |   +1.03  754 |   -0.30 1900 |  +18.89  399 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Salma Khedr               =  +0.72      269  |   -0.40 1954 |   +1.13  596 |   +7.35  905 |  UIC
1162  Saroiya Ajomale           =  +0.72      343  |   +1.42  545 |   -0.70 2307 |   +0.46 1437 |  Indiana St.
1163  Rebecca Osei-Owusu        =  +0.72      273  |   +0.48 1137 |   +0.24 1352 |   -7.93 2125 |  FDU
1164  Cail Jahnke               =  +0.72      107  |   -0.17 1717 |   +0.89  763 |  +18.25  425 |  Colorado
1165  Amiyah Buchanan           =  +0.71      185  |   +1.10  715 |   -0.39 1986 |   -8.27 2162 |  Southern Ind.
1166  Caroline Mullins          =  +0.71      227  |   +1.30  619 |   -0.58 2186 |   +2.28 1288 |  Coastal Carolina
1167  Marisa Chapman            =  +0.71      273  |   -0.88 2367 |   +1.59  365 |   +4.55 1111 |  Yale
1168  Janae Kent                =  +0.71      313  |   +0.78  929 |   -0.07 1657 |   +5.06 1073 |  Texas A&M
1169  Laia Crespin Pastor       =  +0.70      330  |   +0.92  836 |   -0.22 1803 |   +5.09 1067 |  VCU
1170  Olivia Ostoni             =  +0.70      188  |   -0.12 1663 |   +0.82  805 |   -2.88 1711 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Nile Muguira Orbe         =  +0.69      130  |   -0.09 1645 |   +0.79  840 |   -1.81 1630 |  Western Mich.
1172  Sara Mangan               =  +0.69      279  |   +1.67  444 |   -0.98 2541 |   +3.03 1241 |  Portland
1173  Kylie Ray                 =  +0.69      398  |   +1.15  677 |   -0.46 2075 |   +1.82 1325 |  San Diego
1174  Eleonora Villa            =  +0.69      319  |   -0.09 1641 |   +0.78  847 |   -3.69 1777 |  Washington St.
1175  Emma Leon                 =  +0.69      129  |   +0.96  805 |   -0.27 1865 |   -2.13 1649 |  Liberty
1176  Amit Arieli               =  +0.69      201  |   +0.96  800 |   -0.28 1871 |   -7.97 2129 |  Campbell
1177  Emmie Streams-Stevens     =  +0.68      228  |   +0.59 1055 |   +0.09 1503 |   -6.63 2031 |  Maine
1178  Fanta Kone                =  +0.68      233  |   -0.20 1741 |   +0.88  769 |   -1.54 1606 |  Sam Houston
1179  Jocelyn Schiller          =  +0.68      259  |   +0.97  789 |   -0.29 1892 |   -1.08 1561 |  North Dakota St.
1180  Jing Xuan Zheng           =  +0.67      375  |   -0.41 1961 |   +1.09  621 |   -8.29 2164 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kendall Perry             =  +0.67      119  |   -0.22 1752 |   +0.89  761 |  +12.10  637 |  Georgetown
1182  Aicha Bah                 =  +0.67      270  |   +0.40 1197 |   +0.27 1315 |   -2.83 1705 |  Washington St.
1183  Tish Blackwood            =  +0.67      206  |   -0.35 1898 |   +1.02  667 |   +8.07  858 |  Austin Peay
1184  Brittany Harshaw          =  +0.67      360  |   +0.96  804 |   -0.29 1888 |   +9.78  741 |  Kansas
1185  Tristan Rickenbacker      =  +0.67      159  |   +0.48 1135 |   +0.19 1406 |   -1.15 1565 |  East Carolina
1186  Aurora Almón              =  +0.67      105  |   -0.29 1823 |   +0.96  714 |  +11.67  654 |  Florida
1187  Sanaa Tripp               =  +0.67      158  |   -0.80 2298 |   +1.46  417 |  +14.43  543 |  St. John's (NY)
1188  Hilary Behrens            =  +0.67      110  |   +1.63  462 |   -0.96 2528 |   +0.06 1465 |  South Dakota St.
1189  Helen Holley              =  +0.66      191  |   +0.39 1211 |   +0.28 1311 |   -3.94 1797 |  Ball St.
1190  Joanie Quinn              =  +0.66      266  |   +0.26 1323 |   +0.40 1184 |   -5.84 1956 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Aniyah Ruddock            =  +0.66      223  |   +0.89  851 |   -0.23 1815 |   +1.78 1333 |  Arkansas St.
1192  Greta Ramon               =  +0.66      143  |   -0.42 1969 |   +1.07  630 |   -2.37 1671 |  North Ala.
1193  Ava Sawi                  =  +0.65      194  |   -0.24 1771 |   +0.89  767 |  +10.44  709 |  Furman
1194  Naya Ojukwu               =  +0.65      145  |   +0.52 1112 |   +0.13 1454 |  +15.05  523 |  California
1195  Shakira Gresham           =  +0.65      175  |   -0.13 1674 |   +0.78  845 |   -5.90 1962 |  Longwood
1196  Angelina Hodgens          =  +0.64      110  |   -0.31 1848 |   +0.96  716 |   -6.74 2041 |  Sacred Heart
1197  Sarah Miller              =  +0.64      209  |   -0.44 1987 |   +1.09  620 |   +3.74 1184 |  UC Irvine
1198  Vivien Nejašmić           =  +0.64      232  |   -0.82 2315 |   +1.46  420 |   -3.34 1743 |  La Salle
1199  Ava Miles                 =  +0.64      141  |   +0.73  956 |   -0.09 1671 |  +25.36  214 |  Nebraska
1200  Belle Ratliff             =  +0.64      194  |   +0.23 1366 |   +0.41 1179 |   -3.12 1731 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Torin Rogers              =  +0.63      273  |   -0.33 1870 |   +0.96  711 |   -2.32 1667 |  App State
1202  Lizzy Gruber              =  +0.63      297  |   +0.98  786 |   -0.35 1946 |   -4.05 1810 |  Maine
1203  Cherie Spencer            =  +0.63      285  |   -0.08 1631 |   +0.71  896 |   +4.64 1104 |  North Texas
1204  Amiya Moses               =  +0.63      200  |   -0.10 1650 |   +0.73  879 |   -4.73 1870 |  La Salle
1205  Kimmie Hicks              =  +0.62      162  |   +0.49 1132 |   +0.14 1450 |  +10.45  708 |  UNCW
1206  Sadie Sin                 =  +0.62      247  |   +1.25  642 |   -0.63 2242 |   +5.68 1033 |  UC San Diego
1207  Shy Hawkins               =  +0.62      112  |   -0.76 2263 |   +1.37  464 |  +17.13  458 |  Syracuse
1208  Meredith Tippner          =  +0.62      337  |   -0.53 2050 |   +1.14  585 |   +7.01  932 |  High Point
1209  Bella Pucci               =  +0.61      424  |   +0.11 1467 |   +0.51 1088 |   -0.93 1550 |  Binghamton
1210  TeSani Green              =  +0.61      116  |   +0.61 1039 |   +0.01 1583 |   +0.93 1399 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jaeda Murphy              =  +0.61      318  |   -0.08 1632 |   +0.69  915 |   -3.42 1753 |  Milwaukee
1212  Elizabeth Gentry          =  +0.61      285  |   -1.36 2678 |   +1.96  241 |   +1.43 1355 |  Utah Valley
1213  Dominique Nesland         =  +0.60      227  |   +1.41  553 |   -0.80 2395 |   -5.28 1914 |  Montana
1214  Anna Gooden               =  +0.60      286  |   +0.98  785 |   -0.38 1975 |   +8.97  798 |  Kansas
1215  Sophia Askew-Goncalves    =  +0.60      115  |   +0.66 1016 |   -0.06 1646 |  -11.00 2340 |  Grambling
1216  Angelina Nice             =  +0.60      306  |   -1.22 2615 |   +1.82  285 |   -3.99 1803 |  Radford
1217  Antonicia Moultrie        =  +0.60      195  |   +0.22 1372 |   +0.38 1202 |   -1.37 1578 |  Ohio
1218  Tessa Grady               =  +0.60      290  |   +1.07  732 |   -0.47 2081 |   +1.15 1385 |  Coastal Carolina
1219  Sydney Huber              =  +0.60      297  |   +2.27  262 |   -1.68 2926 |  +10.44  710 |  Murray St.
1220  Jada Hunter               =  +0.60      244  |   -1.25 2632 |   +1.84  276 |  +10.63  700 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Ma'Riya Vincent           =  +0.60      314  |   +0.47 1146 |   +0.13 1456 |   +1.91 1316 |  Wichita St.
1222  Cambree Blackham          =  +0.59      325  |   -0.61 2116 |   +1.20  556 |   -0.15 1480 |  Utah Valley
1223  Emmy Stout                =  +0.59      224  |   -0.35 1895 |   +0.94  727 |   -4.38 1835 |  Liberty
1224  Kyra Anderson             =  +0.59      252  |   +0.49 1131 |   +0.10 1487 |  +18.87  401 |  Texas St.
1225  CJ Latta                  =  +0.59      198  |   +0.79  914 |   -0.20 1789 |   +1.81 1328 |  Boise St.
1226  Maria Konstantinidou      =  +0.59      107  |   +0.12 1457 |   +0.48 1116 |   +4.31 1131 |  San Diego St.
1227  Ayse Melek Demirer        =  +0.59       94  |   -0.13 1670 |   +0.72  886 |  +24.14  246 |  Louisville
1228  Claudia Acin              =  +0.59      133  |   +1.90  369 |   -1.31 2758 |   -3.02 1720 |  Liberty
1229  Nevaeh Caffey             =  +0.58      462  |   +1.47  524 |   -0.88 2465 |   +7.06  924 |  Missouri
1230  Olivia O'Meally           =  +0.58      123  |   -0.65 2165 |   +1.23  540 |   +6.49  974 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Amourie Porter            =  +0.58      285  |   +0.60 1040 |   -0.03 1617 |   +8.98  797 |  South Fla.
1232  Kearra Jones              =  +0.57      219  |   -0.03 1590 |   +0.60  990 |   -0.32 1490 |  Howard
1233  Allie Daniels             =  +0.57      213  |   +1.54  499 |   -0.97 2537 |   -9.56 2254 |  Wright St.
1234  PATIENCE JOHN             =  +0.57      113  |   +0.42 1183 |   +0.15 1435 |  -11.17 2358 |  UMES
1235  Lilli Barnes              =  +0.57      326  |   +1.06  738 |   -0.49 2096 |   -3.67 1775 |  Ball St.
1236  Sienna Wolfe              =  +0.57      168  |   +1.30  617 |   -0.73 2333 |   -5.25 1911 |  Wofford
1237  Ava Raymond               =  +0.57      236  |   +0.32 1272 |   +0.25 1347 |   +1.85 1322 |  UT Arlington
1238  Stella Szabo              =  +0.56      266  |   +1.69  436 |   -1.13 2648 |   -4.42 1839 |  Pacific
1239  Ande'a Cherisier          =  +0.56       92  |   +0.30 1291 |   +0.27 1320 |  +21.48  316 |  Pittsburgh
1240  Jordyn DeVaughn           =  +0.56      302  |   +0.43 1176 |   +0.13 1453 |   +2.81 1260 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Tyonna Bailey             =  +0.56      401  |   +0.79  915 |   -0.23 1820 |   +3.88 1171 |  Saint Louis
1242  Naylee Cortes             =  +0.56      173  |   +0.07 1505 |   +0.49 1101 |   +8.89  807 |  UNCW
1243  Madison Howard            =  +0.56      210  |   +1.35  589 |   -0.79 2376 |   +8.42  827 |  Syracuse
1244  Addisen Mastriano         =  +0.56       97  |   +0.24 1346 |   +0.31 1270 |   -2.75 1696 |  Detroit Mercy
1245  Alli Zajac                =  +0.55      186  |   +1.57  490 |   -1.01 2574 |   -7.09 2061 |  Eastern Mich.
1246  KLEIGHONNA.GRABLE         =  +0.55      120  |   -1.05 2497 |   +1.61  359 |   -6.51 2018 |  South Carolina St.
1247  Chloe Mann                =  +0.55      281  |   +0.18 1400 |   +0.37 1212 |   +3.24 1226 |  Grand Canyon
1248  Kamari Sims               =  +0.55      263  |   +1.03  756 |   -0.47 2087 |   +3.63 1196 |  George Washington
1249  Indiah Hutchinson         =  +0.55      107  |   +0.55 1080 |   -0.00 1594 |   -0.71 1528 |  Howard
1250  Brooke Nichelson          =  +0.55      140  |   -0.01 1579 |   +0.56 1032 |   +4.53 1113 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Keiara Gregory            =  +0.55      112  |   -0.64 2158 |   +1.19  559 |   +3.78 1179 |  Bethune-Cookman
1252  Milana Nenadic            =  +0.55      108  |   +1.09  721 |   -0.55 2153 |   +0.72 1413 |  Seattle U
1253  Abby Krzewinski           =  +0.54      114  |   -0.59 2106 |   +1.13  592 |   -0.81 1537 |  North Dakota St.
1254  Kayla Cleaveland          =  +0.54      350  |   +0.04 1534 |   +0.50 1093 |   +3.03 1240 |  Ga. Southern
1255  Cyriah Griffin            =  +0.54      236  |   -0.64 2154 |   +1.18  566 |   +6.25  989 |  VCU
1256  Quinn Vice                =  +0.54      289  |   +0.66 1008 |   -0.12 1711 |   -2.29 1664 |  Drake
1257  Reagan Wilson             =  +0.54      171  |   +0.70  981 |   -0.16 1737 |   +2.76 1265 |  Toledo
1258  Grace Booth               =  +0.54      301  |   +0.89  852 |   -0.35 1954 |   +2.05 1304 |  USC Upstate
1259  Hailee Swain              =  +0.54      396  |   +0.45 1158 |   +0.09 1506 |   -3.60 1771 |  Stanford
1260  Kameryn Dorsey            =  +0.53      253  |   -0.25 1781 |   +0.78  846 |   +0.60 1420 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Rose Simpson              =  +0.53      185  |   +0.70  977 |   -0.16 1744 |   +0.19 1454 |  UNC Greensboro
1262  Savannah Stricker         =  +0.53      138  |   -0.03 1593 |   +0.56 1034 |   -1.45 1590 |  New Mexico
1263  Mahli Abdouch             =  +0.53      261  |   +0.73  951 |   -0.20 1788 |   -3.07 1726 |  South Dakota St.
1264  Vivian Onugha             =  +0.53      198  |   +0.05 1522 |   +0.48 1109 |   -3.90 1794 |  Fla. Atlantic
1265  Dora Kastl                =  +0.51      196  |   +0.87  865 |   -0.35 1957 |   +4.87 1085 |  Yale
1266  Maeva GAUFFRENET          =  +0.51      174  |   +0.28 1302 |   +0.23 1362 |   +1.81 1329 |  Idaho St.
1267  Kadidia Toure             =  +0.51      117  |   +1.14  688 |   -0.63 2246 |  +16.03  490 |  Wisconsin
1268  Angela Carroll            =  +0.51      217  |   +0.59 1050 |   -0.09 1669 |   +1.16 1384 |  Arkansas St.
1269  Ofir Parpara              =  +0.51      121  |   +0.18 1406 |   +0.33 1255 |   -2.25 1659 |  Akron
1270  Theresa Biladi            =  +0.51      269  |   +0.60 1047 |   -0.09 1672 |   -7.27 2071 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Shorna Preston            =  +0.50      115  |   -1.17 2582 |   +1.68  326 |   +5.98 1007 |  FIU
1272  Vera Söderblom            =  +0.50      193  |   +0.10 1471 |   +0.40 1190 |   +2.20 1294 |  USC Upstate
1273  Grace Hintz               =  +0.50      258  |   +1.36  582 |   -0.86 2444 |   +0.17 1460 |  Weber St.
1274  Haeli Tart                =  +0.50      126  |   -0.53 2047 |   +1.03  664 |   +6.65  962 |  Southern Ill.
1275  Anjanae Richardson        =  +0.50      316  |   +0.97  798 |   -0.47 2079 |   +2.93 1250 |  Memphis
1276  Amiyah Reynolds           =  +0.50      168  |   +0.24 1345 |   +0.25 1339 |   -1.04 1559 |  UT Arlington
1277  Kyndall Hunter            =  +0.49      378  |   +0.89  854 |   -0.39 1998 |   +8.68  816 |  Purdue
1278  Pien Steenbergen          =  +0.49      193  |   -0.41 1962 |   +0.91  752 |   +5.49 1047 |  Texas A&M
1279  Marta Forsline            =  +0.49      300  |   +0.47 1141 |   +0.02 1575 |   -0.48 1507 |  UC Davis
1280  Layla-J Cameron           =  +0.49      124  |   +0.33 1262 |   +0.16 1431 |   -4.10 1818 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Akeelah Lafleur           =  +0.48       92  |   -0.25 1780 |   +0.73  878 |   +0.74 1411 |  Towson
1282  Caitlin Frost             =  +0.48      217  |   +0.27 1312 |   +0.21 1384 |   +5.28 1058 |  Stony Brook
1283  Lia Anderson              =  +0.48      142  |   +0.18 1407 |   +0.30 1288 |   +5.52 1046 |  Ga. Southern
1284  Shakara McCline           =  +0.48      224  |   -0.26 1791 |   +0.73  873 |   +7.25  909 |  Southern Ill.
1285  Mary Amoateng             =  +0.48      451  |   +0.35 1241 |   +0.13 1459 |   +4.41 1127 |  George Mason
1286  Emilie Bessell            =  +0.48      271  |   +0.22 1374 |   +0.26 1330 |   +4.58 1108 |  Davidson
1287  Jordin Richardson         =  +0.47      151  |   -0.33 1874 |   +0.81  816 |   -4.50 1846 |  Radford
1288  Raina McGowens            =  +0.47      318  |   +0.03 1538 |   +0.44 1149 |   +8.88  809 |  Furman
1289  Gracyn Lovette            =  +0.47      343  |   +0.35 1244 |   +0.12 1468 |   -4.62 1859 |  Lehigh
1290  Tahira Muhammad           =  +0.47      183  |   +0.54 1099 |   -0.07 1656 |   +0.79 1407 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Kayla Greyvensteyn        =  +0.46       97  |   +0.97  796 |   -0.51 2123 |   -4.15 1822 |  American
1292  Jayci Rath                =  +0.45      196  |   -0.24 1774 |   +0.69  912 |   +3.30 1220 |  St. Thomas (MN)
1293  Nataliyah Gray            =  +0.45      180  |   -0.36 1905 |   +0.81  814 |  +14.94  525 |  Tulane
1294  Cate MacDonald            =  +0.45      334  |   +0.79  919 |   -0.34 1941 |   -1.78 1627 |  Dartmouth
1295  Abby Tuttle               =  +0.45      262  |   +0.57 1064 |   -0.13 1712 |  -13.76 2501 |  UNI
1296  Ruke Ogbevire             =  +0.45      111  |   +0.27 1316 |   +0.18 1412 |   -1.52 1600 |  Sam Houston
1297  Eva Levingston            =  +0.44      188  |   +0.69  991 |   -0.24 1835 |   -3.61 1772 |  Robert Morris
1298  Chikae Desdunes           =  +0.44      172  |   -0.82 2318 |   +1.26  518 |  +14.15  556 |  Rutgers
1299  Addy Horsley              =  +0.44      175  |   +0.69  990 |   -0.25 1837 |   -4.57 1853 |  Utah St.
1300  Cortney Howell            =  +0.44      150  |   -0.17 1720 |   +0.61  981 |   +0.17 1458 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jailynn Brill             =  +0.43      262  |   -0.19 1731 |   +0.63  967 |   -3.68 1776 |  East Texas A&M
1302  Isabella Wesley           =  +0.43      266  |   +0.55 1084 |   -0.11 1697 |   -0.90 1548 |  Brown
1303  Kamryn Doty               =  +0.43      277  |   -0.71 2222 |   +1.14  588 |   +2.42 1281 |  Elon
1304  Morgan Maldonado          =  +0.43      260  |   +0.99  780 |   -0.56 2160 |   +2.62 1274 |  Boise St.
1305  Julia Leach               =  +0.43      231  |   -0.66 2178 |   +1.09  616 |   +2.03 1306 |  Air Force
1306  Ava Persichetti           =  +0.43      351  |   +1.28  624 |   -0.86 2440 |  +10.60  701 |  Richmond
1307  Layla Hays                =  +0.43       96  |   -0.49 2023 |   +0.91  749 |  +20.37  353 |  Iowa
1308  Kayla Jones               =  +0.43      287  |   +0.39 1217 |   +0.04 1552 |   +6.29  987 |  LMU (CA)
1309  Ada Toribio               =  +0.42      381  |   +0.40 1204 |   +0.03 1564 |   +6.58  966 |  VCU
1310  Georgi Buzzetti           =  +0.42      118  |   +0.55 1079 |   -0.13 1716 |   -2.02 1644 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Luisa Vydrova             =  +0.42      275  |   -0.56 2088 |   +0.99  693 |   +3.98 1163 |  Yale
1312  Damara Allen              =  +0.42      218  |   -0.23 1767 |   +0.65  953 |   -2.98 1718 |  UTSA
1313  Atlee Vanesko             =  +0.42      126  |   +0.58 1061 |   -0.16 1736 |  +21.46  317 |  Ohio St.
1314  Dakota Nap                =  +0.42      209  |   -0.37 1920 |   +0.79  832 |   +0.97 1396 |  Weber St.
1315  Kayla Mount               =  +0.42      206  |   +1.28  626 |   -0.86 2449 |   +4.05 1158 |  Western Caro.
1316  Jacklynn Hosier           =  +0.41      293  |   +1.32  603 |   -0.91 2491 |   +1.78 1335 |  Vermont
1317  Brooke Winchester         =  +0.41      173  |   +0.05 1518 |   +0.36 1225 |   -2.88 1709 |  North Florida
1318  Rayna Williams            =  +0.41      206  |   -1.79 2914 |   +2.20  169 |   -7.93 2124 |  A&M-Corpus Christi
1319  Jacei Denley              =  +0.41      286  |   -0.65 2164 |   +1.06  640 |   -2.14 1652 |  Lamar University
1320  Kaitlyn Duhon             =  +0.40      245  |   +0.70  979 |   -0.29 1891 |   +7.39  901 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Xiao Zhang                =  +0.40      173  |   +0.19 1392 |   +0.21 1383 |  +13.40  580 |  Iowa St.
1322  Tristen Taylor            =  +0.40      288  |   +0.42 1178 |   -0.02 1609 |   +2.95 1248 |  Temple
1323  Diamond Watters           =  +0.40      134  |   +0.77  930 |   -0.38 1976 |   -0.66 1524 |  Towson
1324  Khloe Ford                =  +0.40      320  |   +1.36  575 |   -0.97 2532 |   +6.35  983 |  Missouri
1325  Shamira Morton            =  +0.39      162  |   +1.19  670 |   -0.79 2384 |   -1.54 1604 |  Seton Hall
1326  Amya Moody                =  +0.39       99  |   +0.27 1319 |   +0.12 1461 |   -1.64 1622 |  CSUN
1327  Alexandra Eschmeyer       =  +0.39      362  |   +0.09 1479 |   +0.30 1291 |   -5.65 1945 |  Stanford
1328  Quinn Boettinger          =  +0.39      192  |   +0.08 1490 |   +0.31 1274 |   -3.55 1768 |  Navy
1329  Ariana Meriedy            =  +0.38      157  |   +0.20 1383 |   +0.18 1409 |   +1.78 1334 |  Temple
1330  Stella Mavuanga           =  +0.38      157  |   +0.40 1190 |   -0.02 1611 |   +3.85 1173 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Trinity Rowe              =  +0.38      299  |   +1.14  686 |   -0.76 2362 |   -0.40 1500 |  Western Ky.
1332  Kylie Diaz                =  +0.38      207  |   -0.30 1834 |   +0.68  924 |   +0.25 1451 |  UMass Lowell
1333  Zhen Craft                =  +0.38      147  |   +0.16 1423 |   +0.22 1380 |  +21.61  313 |  Tennessee
1334  Abigail Casper            =  +0.38      177  |   +0.12 1456 |   +0.26 1329 |   -1.86 1631 |  Holy Cross
1335  Alexis Leyva              =  +0.38      320  |   -0.64 2151 |   +1.02  669 |   -0.02 1471 |  Wichita St.
1336  Aubrey Hishaw             =  +0.38      192  |   -0.36 1906 |   +0.73  874 |  -10.67 2323 |  Oral Roberts
1337  Camryn Collins            =  +0.37      250  |   +0.54 1098 |   -0.16 1741 |   +0.48 1434 |  Northeastern
1338  Abbey Vallance            =  +0.37      178  |   -1.52 2779 |   +1.90  259 |   +1.04 1391 |  St. Thomas (MN)
1339  Saniya Jones              =  +0.37       92  |   +0.43 1167 |   -0.06 1653 |   +0.02 1468 |  Howard
1340  Reagan Bender             =  +0.37      124  |   +0.23 1369 |   +0.15 1443 |  +20.56  349 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Nuria Mucongo             =  +0.37      109  |   -0.17 1715 |   +0.54 1064 |   -4.39 1838 |  ULM
1342  Jade Rucker               =  +0.37      192  |   -0.88 2363 |   +1.25  527 |   +7.97  862 |  Austin Peay
1343  Jamila Ray                =  +0.37      151  |   +0.16 1421 |   +0.20 1388 |   -1.64 1621 |  Western Ky.
1344  Ella Ryan                 =  +0.37      144  |   -0.33 1871 |   +0.70  904 |  +18.52  413 |  Arizona St.
1345  Taia McMechan             =  +0.37      198  |   +0.11 1468 |   +0.26 1328 |   -1.55 1608 |  Sacred Heart
1346  Brooke Suttle             =  +0.37      339  |   +0.94  819 |   -0.58 2180 |   +4.95 1082 |  Penn
1347  Teagan Erickson           =  +0.36      112  |   +0.73  953 |   -0.37 1969 |   -1.46 1593 |  Montana St.
1348  Simone Pelish             =  +0.36      216  |   +0.99  779 |   -0.63 2241 |   +0.36 1444 |  Villanova
1349  Chauncey Andersen         =  +0.36      180  |   -0.11 1659 |   +0.47 1121 |   +7.67  878 |  UC Santa Barbara
1350  Chaney Spencer            =  +0.36      204  |   +0.23 1359 |   +0.13 1460 |  +10.21  720 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Madison Lepley            =  +0.35      143  |   -0.33 1869 |   +0.68  922 |   -1.00 1556 |  Purdue Fort Wayne
1352  Madison Eddings           =  +0.35      153  |   -0.12 1666 |   +0.47 1117 |   -9.62 2260 |  Jackson St.
1353  Olivia Olson              =  +0.35      333  |   +0.09 1480 |   +0.26 1334 |   +2.79 1262 |  Marshall
1354  Adora Nwude               =  +0.35      203  |   -0.02 1582 |   +0.37 1216 |   +6.87  951 |  Wake Forest
1355  Savannah Scott            =  +0.34      118  |   +0.60 1044 |   -0.26 1849 |   +9.21  783 |  Auburn
1356  Diann Jackson             =  +0.34      198  |   +0.47 1140 |   -0.13 1720 |   -5.69 1947 |  Buffalo
1357  Timberlynn Yeast          =  +0.34      103  |   +0.69  988 |   -0.35 1953 |   +2.31 1286 |  Robert Morris
1358  Emerie Bohanon            =  +0.34      122  |   +0.55 1083 |   -0.21 1796 |   +0.17 1459 |  Central Ark.
1359  Lexi Carlsen              =  +0.34      258  |   +1.11  708 |   -0.77 2367 |   -1.44 1589 |  Drake
1360  Avery Mier                =  +0.34      108  |   -0.70 2212 |   +1.03  655 |   -2.50 1676 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Avery Watkins             =  +0.34      117  |   -0.22 1755 |   +0.56 1041 |  +14.31  548 |  Pittsburgh
1362  Ashley Chea               =  +0.33      383  |   +1.72  429 |   -1.38 2794 |   +4.50 1116 |  Princeton
1363  Mia Galbraith             =  +0.33      204  |   +0.51 1115 |   -0.18 1756 |   -3.57 1769 |  Northern Colo.
1364  Jami Hill                 =  +0.33      189  |   +1.03  752 |   -0.70 2303 |  +18.87  400 |  Pittsburgh
1365  Katie Diao                =  +0.33      140  |   +0.70  976 |   -0.37 1966 |   +4.48 1120 |  Yale
1366  Morgan Trigueiro          =  +0.33      173  |   -0.15 1688 |   +0.48 1111 |   +2.50 1279 |  Southern Utah
1367  Reagan Jackson            =  +0.33      211  |   -0.25 1789 |   +0.58 1003 |   +6.53  971 |  Cincinnati
1368  Emma Haan                 =  +0.33      310  |   +1.36  583 |   -1.03 2588 |   +1.03 1392 |  Vermont
1369  Imani Daniel              =  +0.33      310  |   +0.36 1236 |   -0.03 1625 |   -1.57 1611 |  Louisiana
1370  Zoe Stewart               =  +0.33      444  |   +0.45 1157 |   -0.12 1706 |   -2.17 1653 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Cora Olsen                =  +0.33      214  |   -0.99 2446 |   +1.32  488 |   -4.68 1864 |  Omaha
1372  Anna Wypych               =  +0.33      128  |   +0.29 1299 |   +0.04 1557 |  +19.40  382 |  Michigan St.
1373  Quinn Eubank              =  +0.32      341  |   +0.05 1520 |   +0.27 1312 |   -8.05 2135 |  Belmont
1374  Luna Ueda                 =  +0.32      315  |   -0.25 1787 |   +0.57 1020 |   +1.33 1365 |  Eastern Ky.
1375  Izzy Adams                =  +0.32      286  |   +0.23 1364 |   +0.10 1499 |   +7.46  895 |  Bryant
1376  Brecken Snotherly         =  +0.32      421  |   +0.71  967 |   -0.39 1989 |   +5.74 1027 |  High Point
1377  Tanyuel Welch             =  +0.32      282  |   +1.43  542 |   -1.11 2630 |   +5.92 1015 |  Missouri
1378  Ella Wigal                =  +0.32      186  |   -1.62 2833 |   +1.94  248 |   -6.79 2044 |  Winthrop
1379  Heidur Karlsdottir        =  +0.32      162  |   +0.64 1023 |   -0.32 1919 |  +13.53  576 |  Colorado St.
1380  Ava Card                  =  +0.32      210  |   +0.19 1394 |   +0.12 1462 |   +9.51  760 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Ilse de Vries             =  +0.31      162  |   +0.09 1476 |   +0.22 1377 |   -2.86 1708 |  Stanford
1382  Aolani Woldai             =  +0.31      235  |   -0.91 2381 |   +1.23  542 |   +2.88 1254 |  UTEP
1383  Emma Blair                =  +0.31      188  |   -0.16 1704 |   +0.47 1119 |   +1.20 1380 |  USC Upstate
1384  Crislyn Rose              =  +0.31      390  |   +1.21  660 |   -0.89 2471 |   -0.72 1530 |  Arkansas St.
1385  Jalayah Ingram            =  +0.31      181  |   +1.30  616 |   -0.99 2551 |   +9.74  745 |  Texas Tech
1386  Beautiful Waheed          =  +0.31      221  |   -0.68 2198 |   +1.00  688 |   +8.75  813 |  Arkansas
1387  Emma Zuniga               =  +0.31      250  |   +1.44  535 |   -1.13 2650 |  -11.38 2375 |  Portland St.
1388  Juliana Rodger            =  +0.31      199  |   +1.27  635 |   -0.96 2526 |   -2.81 1703 |  Morehead St.
1389  Charish Thompson          =  +0.31      220  |   -0.84 2335 |   +1.15  581 |   +1.75 1338 |  Charlotte
1390  Anisa Akinola             =  +0.31      216  |   -1.23 2622 |   +1.54  381 |   -3.22 1737 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Elisha Dykstra            =  +0.31      131  |   -0.37 1923 |   +0.68  920 |   -7.68 2104 |  Lindenwood
1392  Sahnya Jah                =  +0.30      193  |   -0.26 1796 |   +0.56 1033 |   +4.42 1125 |  Cincinnati
1393  Justice Tramble           =  +0.30      212  |   +1.11  709 |   -0.81 2403 |   +1.20 1378 |  Northeastern
1394  Makayla Jackson           =  +0.30      387  |   -0.64 2150 |   +0.94  736 |   -1.59 1614 |  Detroit Mercy
1395  Marta Guilera             =  +0.30      205  |   -0.71 2229 |   +1.01  678 |   -4.72 1867 |  Winthrop
1396  Carrington Jones          =  +0.30      291  |   +0.42 1179 |   -0.13 1713 |  -14.97 2565 |  Southeast Mo. St.
1397  Grace Sundback            =  +0.30      166  |   -0.22 1754 |   +0.52 1081 |   +4.41 1128 |  Siena
1398  Mia James                 =  +0.29      232  |   -0.01 1578 |   +0.31 1279 |   -3.98 1798 |  Col. of Charleston
1399  Alanna Benoit             =  +0.29      159  |   -0.32 1854 |   +0.61  980 |   -5.88 1961 |  Quinnipiac
1400  Tannika Leger-Walker      =  +0.29       99  |   -0.19 1733 |   +0.49 1103 |   -8.51 2183 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Lev Feiman                =  +0.29      230  |   -0.38 1930 |   +0.67  935 |   +4.76 1094 |  UC San Diego
1402  Nayli Padilla             =  +0.29      260  |   +0.05 1514 |   +0.24 1355 |   +2.26 1291 |  San Diego St.
1403  Jorey Buwalda             =  +0.29      158  |   +0.59 1054 |   -0.30 1896 |   +0.52 1427 |  Green Bay
1404  Terrayah McCoy            =  +0.29      238  |   +1.25  643 |   -0.96 2524 |   -6.33 1997 |  East Texas A&M
1405  Emma Pique                =  +0.29      112  |   -0.88 2361 |   +1.16  574 |  +16.22  484 |  Texas St.
1406  Taja Bennett              =  +0.29      130  |   +0.40 1194 |   -0.12 1702 |   +0.46 1436 |  SFA
1407  Kaylah Thornton           =  +0.29      205  |   -0.28 1812 |   +0.56 1036 |   -9.67 2264 |  Akron
1408  Giana Hoddinott           =  +0.29      152  |   -0.39 1950 |   +0.68  925 |   -1.23 1571 |  Rider
1409  Addison Rhodes            =  +0.28      219  |   +0.22 1375 |   +0.07 1527 |   +4.13 1151 |  Fairfield
1410  Alexandra Cummins         =  +0.28      222  |   +0.71  971 |   -0.42 2038 |   +3.25 1224 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Karissa Antoine           =  +0.28      209  |   +0.40 1193 |   -0.12 1710 |   +3.68 1190 |  Siena
1412  Myka Perry                =  +0.28      259  |   -0.23 1768 |   +0.51 1084 |   -4.88 1880 |  SFA
1413  Spela Brecelj             =  +0.28      310  |   +0.28 1304 |   -0.01 1599 |   +6.08 1000 |  California Baptist
1414  Jaidyn Gunter             =  +0.28      138  |   -0.43 1979 |   +0.71  898 |   +7.08  920 |  Cincinnati
1415  Komari Booker             =  +0.28       96  |   +0.78  926 |   -0.50 2118 |   +0.28 1448 |  NIU
1416  Erica King                =  +0.27      235  |   +0.25 1339 |   +0.02 1569 |   -2.54 1678 |  Youngstown St.
1417  Josie Gilvin              =  +0.27      263  |   +0.25 1331 |   +0.02 1577 |   -1.58 1613 |  Western Ky.
1418  Stanislava Kabernick      =  +0.27       91  |   +0.21 1379 |   +0.06 1538 |   +3.70 1187 |  Middle Tenn.
1419  Alex Couch                =  +0.27       95  |   +0.92  835 |   -0.65 2262 |   -1.25 1572 |  Drake
1420  Bailey Timmons            =  +0.27      265  |   -0.45 1988 |   +0.71  892 |   -1.53 1602 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Alden Yergey              =  +0.27      179  |   +0.66 1010 |   -0.40 1999 |   +6.91  945 |  UMBC
1422  NaTallia Urlacher         =  +0.27      227  |   -0.52 2044 |   +0.79  836 |   -9.09 2217 |  Saint Mary's (CA)
1423  Ari Woodard               =  +0.26      275  |   +0.65 1017 |   -0.39 1990 |   -1.54 1603 |  Seton Hall
1424  Zoe Shaw                  =  +0.26      107  |   +0.50 1122 |   -0.24 1830 |  +11.50  661 |  UC Santa Barbara
1425  Daisia Mitchell           =  +0.26      268  |   -1.45 2736 |   +1.71  313 |   -2.22 1656 |  App State
1426  Dorja Zaja                =  +0.26      131  |   -0.22 1757 |   +0.48 1110 |  +12.14  634 |  Wisconsin
1427  Shelby Bowman             =  +0.26      212  |   +0.07 1503 |   +0.19 1405 |   -5.61 1940 |  Western Ill.
1428  Caia Rose                 =  +0.26      200  |   -0.19 1732 |   +0.45 1138 |  +14.85  529 |  Wisconsin
1429  Vienna Murray             =  +0.25      107  |   +0.50 1121 |   -0.25 1838 |  +23.21  271 |  Oklahoma
1430  Hanna Medina Kajevic      =  +0.25      134  |   -1.38 2694 |   +1.63  348 |   +3.67 1192 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Blayke Brackens           =  +0.25      162  |   -0.77 2277 |   +1.03  662 |   -4.14 1821 |  East Texas A&M
1432  Alisha Murray             =  +0.24      190  |   -0.99 2442 |   +1.23  538 |  -13.96 2510 |  Alabama A&M
1433  Aurelie Vanderstraeten    =  +0.24      201  |   -0.15 1692 |   +0.39 1196 |   -2.70 1693 |  Bowling Green
1434  Bailey Flavell            =  +0.24      305  |   +0.12 1452 |   +0.12 1469 |   -5.35 1921 |  Hawaii
1435  Yanniah Boyd              =  +0.24      379  |   +1.00  773 |   -0.76 2357 |   -1.95 1637 |  Binghamton
1436  Mary-Kate Tshibuabua      =  +0.24      281  |   +1.04  750 |   -0.80 2389 |   +4.13 1149 |  George Mason
1437  Jordan Ode                =  +0.24      362  |   +1.12  704 |   -0.88 2462 |   -0.56 1515 |  Georgia Tech
1438  Ines Zounia               =  +0.24      123  |   +0.64 1022 |   -0.40 2009 |   +3.24 1225 |  Grand Canyon
1439  Avery Waddington          =  +0.23      249  |   +0.34 1253 |   -0.11 1686 |   -7.74 2108 |  Montana
1440  Dionne Madjo              =  +0.23      211  |   +0.30 1286 |   -0.07 1658 |   +4.72 1096 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Evelyn McKnight           =  +0.23      237  |   +0.34 1255 |   -0.11 1688 |   -2.91 1713 |  Youngstown St.
1442  Emani Bennett             =  +0.23      400  |   +1.29  621 |   -1.06 2605 |   -8.18 2151 |  Kansas City
1443  Caroline Lyles            =  +0.23      256  |   -0.50 2031 |   +0.73  883 |   -4.56 1851 |  Tarleton St.
1444  Amaya Redd                =  +0.22      232  |   -0.96 2421 |   +1.19  564 |   +1.90 1317 |  Tennessee Tech
1445  Aroa Mangas               =  +0.22      109  |   -0.53 2046 |   +0.75  867 |   -8.26 2157 |  South Alabama
1446  Mariah Cross              =  +0.22      200  |   +0.45 1156 |   -0.24 1826 |   +1.20 1377 |  Temple
1447  Morgan Sieper             =  +0.21      320  |   +0.03 1540 |   +0.19 1407 |   -2.00 1641 |  Tennessee Tech
1448  Makena Christian          =  +0.21      157  |   +0.31 1278 |   -0.10 1681 |  +18.82  405 |  Minnesota
1449  Olivia Kulyk              =  +0.21      220  |   -0.82 2313 |   +1.03  656 |   +3.94 1167 |  Fordham
1450  Noelle Anthon             =  +0.21       97  |   -0.15 1689 |   +0.36 1224 |  +11.01  683 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Taylah Murtagh            =  +0.21      225  |   -0.53 2061 |   +0.75  866 |   -2.37 1670 |  Manhattan
1452  Maja Rohkohl              =  +0.21      165  |   +0.34 1256 |   -0.13 1714 |   +7.49  892 |  Duquesne
1453  Kanija Daniel             =  +0.21      247  |   +0.14 1440 |   +0.07 1522 |  +15.70  497 |  Tulane
1454  Gabby Wilke               =  +0.21      188  |   -0.49 2026 |   +0.70  907 |   -5.02 1893 |  Loyola Chicago
1455  Aili Tanke                =  +0.21      354  |   -0.42 1968 |   +0.62  971 |   -7.30 2075 |  Nevada
1456  Sidney Quinn              =  +0.20       93  |   -0.16 1703 |   +0.36 1221 |   -2.65 1687 |  Navy
1457  Anna Kunzwiler            =  +0.20      226  |   -0.35 1899 |   +0.56 1045 |   -1.56 1609 |  Bucknell
1458  Mari Milton               =  +0.20      388  |   +0.12 1450 |   +0.08 1513 |   +0.14 1461 |  Wichita St.
1459  Jada Gay                  =  +0.20      203  |   -0.61 2120 |   +0.81  809 |   +8.13  849 |  Southern Miss.
1460  Ariella Henigan           =  +0.20      374  |   -0.53 2048 |   +0.73  881 |   -3.40 1750 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Olivia Rodrigues          =  +0.20      254  |   -0.27 1802 |   +0.47 1122 |   -4.11 1819 |  Providence
1462  Natalie Ramsey            =  +0.20      105  |   -0.53 2049 |   +0.73  882 |   +5.15 1063 |  South Dakota
1463  Ally Timm                 =  +0.20      423  |   +0.69  992 |   -0.49 2100 |   +4.54 1112 |  DePaul
1464  Peris Smith               =  +0.20      162  |   -0.15 1687 |   +0.34 1239 |   -8.76 2197 |  Campbell
1465  Bella Hasan               =  +0.20      192  |   +0.63 1024 |   -0.44 2048 |   -0.10 1477 |  Southern Utah
1466  Brynn Lusby               =  +0.20      119  |   -0.22 1756 |   +0.42 1174 |   -3.99 1802 |  North Ala.
1467  D'Myjah Bolds             =  +0.19      362  |   +1.76  413 |   -1.57 2887 |   +3.21 1229 |  Saint Louis
1468  Megan Hollingsworth       =  +0.19      329  |   -0.61 2118 |   +0.80  824 |   +4.20 1145 |  Boston College
1469  Rayne Wright              =  +0.19      197  |   +1.67  448 |   -1.48 2835 |   +9.13  787 |  Richmond
1470  Taryn Campbell            =  +0.19      275  |   +0.69  993 |   -0.50 2112 |   -8.29 2165 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Zoli Khalil               =  +0.18      217  |   -0.07 1627 |   +0.26 1336 |   -3.75 1784 |  Towson
1472  Yana Karamfilova          =  +0.18      176  |   -0.03 1589 |   +0.21 1387 |   -5.65 1944 |  Pacific
1473  Riana Callihan            =  +0.18       93  |   -0.08 1634 |   +0.26 1335 |   -8.37 2175 |  Troy
1474  Maya Thompson             =  +0.17      159  |   +2.16  295 |   -1.99 3027 |   -3.50 1764 |  New Mexico
1475  Aniyah Riddell            =  +0.17      124  |   +0.69  995 |   -0.51 2128 |   +8.37  833 |  Idaho
1476  Mackenzie Wright-Rawls    =  +0.17      258  |   -0.74 2242 |   +0.91  751 |   +5.22 1060 |  NJIT
1477  Lily Graves               =  +0.17      141  |   -0.61 2123 |   +0.78  843 |   -9.08 2216 |  Southern Ind.
1478  Hannah Robbins            =  +0.17      264  |   -0.05 1617 |   +0.22 1375 |   -0.52 1510 |  Weber St.
1479  Sienna Dauer              =  +0.16      196  |   -0.65 2162 |   +0.81  810 |   +7.60  886 |  UNCW
1480  Aleah Snead               =  +0.16      233  |   +0.28 1308 |   -0.11 1695 |   -5.20 1904 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Johanna Flores            =  +0.16      182  |   -0.14 1677 |   +0.30 1292 |   -3.43 1755 |  Iona
1482  Jahzara Green             =  +0.16       93  |   -0.60 2113 |   +0.76  859 |   -5.28 1916 |  Saint Joseph's
1483  Brooklyn Hall             =  +0.16      275  |   +0.35 1246 |   -0.19 1776 |   +3.35 1215 |  Marquette
1484  Delainey Miller           =  +0.16      270  |   +0.81  897 |   -0.66 2270 |   +0.45 1438 |  Santa Clara
1485  Lamiracle Lebon           =  +0.16      197  |   -0.07 1624 |   +0.23 1360 |   -4.03 1807 |  Pacific
1486  Maggie Cavanaugh          =  +0.15      369  |   -0.33 1873 |   +0.49 1100 |   +4.57 1110 |  New Hampshire
1487  Jim'Miyah Branton         =  +0.15      244  |   -0.44 1985 |   +0.59  995 |   +5.85 1016 |  Austin Peay
1488  Bailey Tabeling           =  +0.15      254  |   +0.11 1466 |   +0.04 1548 |   -2.96 1716 |  Ohio
1489  Apostolia Zormpala        =  +0.15       98  |   +1.11  711 |   -0.96 2521 |   -3.59 1770 |  UTEP
1490  Danni Scully              =  +0.15      144  |   +0.97  797 |   -0.82 2406 |   +0.50 1431 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Zaniyah Williams          =  +0.15       97  |   -0.17 1721 |   +0.32 1260 |   +4.38 1129 |  Auburn
1492  Emma Lizotte              =  +0.15       97  |   -0.43 1977 |   +0.58 1015 |   -0.53 1511 |  Holy Cross
1493  Myriam Traore             =  +0.15      238  |   -0.46 2002 |   +0.61  984 |   -0.23 1485 |  Robert Morris
1494  Teagan Mallegni           =  +0.14      299  |   +0.27 1313 |   -0.13 1715 |  +12.82  605 |  Wisconsin
1495  Kya Smith                 =  +0.14      297  |   -0.19 1736 |   +0.34 1244 |   +1.64 1345 |  Army West Point
1496  Gabby Mundy               =  +0.14      148  |   +0.43 1173 |   -0.29 1890 |   -5.40 1925 |  Wofford
1497  Joy Madison-Key           =  +0.14      285  |   -0.29 1825 |   +0.43 1159 |  +10.73  693 |  Louisiana Tech
1498  Frances Ulysse            =  +0.13      222  |   +1.36  584 |   -1.22 2709 |   -1.97 1639 |  Delaware
1499  Zeryhia Aokuso            =  +0.13      232  |   +0.50 1119 |   -0.37 1973 |   +2.40 1282 |  Gonzaga
1500  Ritorya Tamilo            =  +0.13      265  |   -0.17 1719 |   +0.30 1287 |   -6.03 1970 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aliyah Green              =  +0.13      156  |   -0.43 1974 |   +0.55 1049 |   -8.65 2194 |  North Dakota
1502  Julia Wilson              =  +0.13      114  |   +1.21  656 |   -1.09 2625 |   +4.58 1109 |  Gonzaga
1503  Tiani Ellison             =  +0.12      171  |   +0.18 1405 |   -0.06 1647 |   -4.71 1866 |  Central Ark.
1504  Whitney Stafford          =  +0.12      287  |   +0.01 1548 |   +0.11 1481 |  -11.30 2367 |  Kent St.
1505  Carletta Bennett          =  +0.12      316  |   +0.44 1162 |   -0.32 1918 |   -1.18 1568 |  Binghamton
1506  Emma Zuccon               =  +0.12      184  |   +0.62 1029 |   -0.50 2116 |   -6.87 2052 |  UAlbany
1507  Lizzie Holder             =  +0.12      208  |   +0.23 1352 |   -0.11 1698 |   -6.60 2027 |  Navy
1508  Jahda Denis               =  +0.12      417  |   +1.45  532 |   -1.33 2769 |   +2.87 1256 |  Saint Louis
1509  Cora Horvath              =  +0.12      268  |   +0.21 1377 |   -0.10 1679 |   -5.01 1890 |  East Texas A&M
1510  Maayan Cohen              =  +0.11      235  |   +0.12 1458 |   -0.00 1595 |   +4.23 1142 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Macie Taylor              =  +0.11      335  |   +0.75  941 |   -0.64 2247 |   -0.07 1475 |  Cleveland St.
1512  Julianna Almeida          =  +0.11      312  |   +1.67  447 |   -1.56 2882 |   -5.12 1900 |  Navy
1513  Karsyn Norman             =  +0.11      376  |   +0.93  826 |   -0.82 2417 |   -6.72 2037 |  Ball St.
1514  Delaney White             =  +0.10      223  |   -0.74 2246 |   +0.85  785 |   +2.72 1268 |  UC Irvine
1515  Jayla Constant            =  +0.10      308  |   -0.05 1609 |   +0.15 1441 |   -3.41 1752 |  UNLV
1516  Nohealani Stores          =  +0.10      117  |   -0.87 2356 |   +0.97  705 |   +5.43 1049 |  UC Irvine
1517  Mahogany Chandler-Roberts =  +0.10      460  |   +1.29  622 |   -1.18 2682 |   +7.55  887 |  UCF
1518  Abbie Boutilier           =  +0.10      245  |   -2.05 3009 |   +2.16  181 |  -13.97 2511 |  Eastern Ill.
1519  Madison Huhn              =  +0.10      114  |   +0.73  955 |   -0.63 2239 |  -13.63 2495 |  UTRGV
1520  Nevaeh Scott              =  +0.10      278  |   +0.13 1445 |   -0.03 1618 |   -2.35 1668 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  D'Asia Thomas-Harris      =  +0.10      231  |   -0.32 1858 |   +0.42 1170 |   +9.77  743 |  Arkansas
1522  Maria Messling            =  +0.10      214  |   +0.04 1527 |   +0.05 1539 |   -4.80 1873 |  Western Ill.
1523  Alana Rouser              =  +0.10      161  |   +0.12 1454 |   -0.02 1614 |   +0.28 1450 |  Charlotte
1524  Xai Whitfield             =  +0.09      271  |   +0.05 1523 |   +0.05 1542 |   -0.09 1476 |  Middle Tenn.
1525  Hayven Smith              =  +0.09      219  |   +0.74  944 |   -0.65 2261 |   -1.25 1573 |  Western Ky.
1526  Sara Schmerbach           =  +0.09      160  |   +0.47 1138 |   -0.38 1980 |   -1.00 1554 |  Santa Clara
1527  Taelar Felton             =  +0.09      155  |   -0.08 1630 |   +0.17 1426 |  -26.18 2998 |  Southern U.
1528  Kennedy Lee               =  +0.09      192  |   -0.58 2097 |   +0.67  939 |   +2.08 1302 |  San Diego St.
1529  Maria Burliga             =  +0.09      290  |   -0.40 1953 |   +0.48 1105 |   +6.00 1006 |  San Francisco
1530  Sydney Bass               =  +0.09      230  |   -0.45 1991 |   +0.54 1065 |   -2.63 1686 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Miriam Diala              =  +0.09      108  |   +1.44  537 |   -1.35 2778 |   -1.86 1632 |  Toledo
1532  Cloe Vecina               =  +0.09      314  |   +0.66 1009 |   -0.58 2181 |   +3.67 1191 |  Yale
1533  Aryelle Stevens           =  +0.08      208  |   +0.72  960 |   -0.64 2249 |  -11.28 2365 |  Georgia St.
1534  Jorah Eppley              =  +0.08      274  |   +0.58 1059 |   -0.50 2113 |  -12.61 2444 |  Stetson
1535  Helena Danielewicz        =  +0.08      220  |   +0.42 1177 |   -0.34 1944 |   +6.81  955 |  Wake Forest
1536  Liv Collins               =  +0.08      112  |   +0.08 1495 |   +0.00 1588 |  -10.65 2319 |  Portland St.
1537  Marina Radocaj            =  +0.08      159  |   -0.50 2035 |   +0.58 1007 |   -4.68 1865 |  Pacific
1538  Kiara Croskey             =  +0.07      254  |   -1.22 2612 |   +1.29  509 |   +5.92 1014 |  Austin Peay
1539  Destiny Lewis             =  +0.07      101  |   -0.37 1924 |   +0.45 1139 |  -19.27 2757 |  Grambling
1540  Sophia Mindermann         =  +0.07      285  |   +0.19 1393 |   -0.12 1707 |   -5.94 1965 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ariadna Termis            =  +0.07      294  |   +0.24 1350 |   -0.17 1746 |   -0.98 1553 |  Georgia Tech
1542  Kyndal Graham             =  +0.07      189  |   +0.01 1557 |   +0.06 1534 |   +3.48 1208 |  North Texas
1543  Georgia Simonsen          =  +0.07      257  |   -0.78 2278 |   +0.84  788 |   -4.80 1871 |  Radford
1544  Ella Brow                 =  +0.06      111  |   +0.97  795 |   -0.90 2479 |  +13.30  589 |  Baylor
1545  Anna Habra                =  +0.06      289  |   -0.84 2334 |   +0.90  754 |   -9.30 2232 |  Eastern Mich.
1546  Jordan Thomas             =  +0.06      157  |   +0.29 1293 |   -0.24 1827 |  +12.16  630 |  Georgia
1547  Desireck Nieves           =  +0.06      301  |   -0.40 1951 |   +0.45 1136 |  -12.81 2455 |  Stetson
1548  Jasmine Nivar             =  +0.05      185  |   -0.39 1941 |   +0.44 1146 |   +8.39  831 |  Florida St.
1549  Olivia Brown              =  +0.05      248  |   +0.78  925 |   -0.73 2332 |  -11.30 2368 |  Wright St.
1550  Maren Schmotzer           =  +0.05      179  |   -0.78 2287 |   +0.83  796 |  -11.30 2369 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Elizabeth Lavoie          =  +0.05      173  |   +0.08 1486 |   -0.03 1623 |   +2.76 1267 |  New Hampshire
1552  Kya Hurt                  =  +0.04      131  |   +0.66 1013 |   -0.62 2225 |   +9.76  744 |  UCF
1553  Ave Odegard               =  +0.04      142  |   +0.39 1215 |   -0.34 1943 |  -10.23 2297 |  Saint Mary's (CA)
1554  Jordan Jones              =  +0.04      145  |   -0.54 2064 |   +0.58 1004 |   +5.94 1010 |  Florida
1555  Justice Zimmerman         =  +0.04      122  |   -0.62 2130 |   +0.67  940 |   +5.73 1029 |  Western Caro.
1556  Jordan Barnes             =  +0.04      104  |   +0.44 1159 |   -0.40 2008 |   -1.06 1560 |  Rider
1557  Julia Corsentino          =  +0.04      216  |   +0.31 1284 |   -0.27 1859 |   -3.48 1762 |  Marist
1558  Kamille Brown             =  +0.04      239  |   +0.69  983 |   -0.65 2268 |   -1.49 1597 |  Western Ky.
1559  Jaety Mandaquit           =  +0.03      153  |   -0.23 1762 |   +0.26 1331 |   +3.70 1188 |  Sacramento St.
1560  Kassidy Thompson          =  +0.03      210  |   -0.26 1794 |   +0.29 1298 |   +5.10 1066 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Claudia Lazaro            =  +0.02      235  |   -0.34 1876 |   +0.36 1223 |   -5.24 1910 |  New Haven
1562  Denza Allen               =  +0.02      235  |   +0.23 1358 |   -0.21 1795 |   -7.44 2082 |  Valparaiso
1563  Lili Harrison             =  +0.02      125  |   -0.64 2156 |   +0.66  942 |   -0.34 1493 |  Wichita St.
1564  Claudia Clement Marsan    =  +0.02      115  |   +0.64 1020 |   -0.62 2235 |   -1.80 1629 |  Marist
1565  Brynn Smith               =  +0.02      127  |   -0.16 1705 |   +0.18 1413 |   +6.93  941 |  Portland
1566  Marta Moscarella          =  +0.02      161  |   +0.77  933 |   -0.75 2350 |   +3.72 1185 |  Xavier
1567  Stacy Chovino             =  +0.02      269  |   -0.18 1728 |   +0.20 1399 |   +6.43  979 |  New Mexico St.
1568  Kate Holmquist            =  +0.01      112  |   -0.71 2220 |   +0.72  889 |   -6.29 1993 |  Montana
1569  Chloe Vasquez             =  +0.01      348  |   -0.11 1658 |   +0.12 1463 |   -0.04 1472 |  Iona
1570  Joniyah Bland-Fitzpatrick =  +0.01      274  |   +0.54 1093 |   -0.53 2141 |   -1.34 1577 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Rosa Smith                =  +0.01      211  |   -0.57 2092 |   +0.58 1017 |   +3.60 1198 |  UC San Diego
1572  CJ Wilson                 =  +0.01      305  |   -0.28 1810 |   +0.28 1302 |   -8.98 2210 |  South Alabama
1573  Clearia Peterson          =  +0.01      153  |   -0.95 2407 |   +0.95  722 |   +5.67 1034 |  Austin Peay
1574  Kenley McCarn             =  +0.00      366  |   +0.35 1245 |   -0.35 1948 |   -9.35 2236 |  Belmont
1575  Paula Tirado              =  +0.00      101  |   -0.35 1902 |   +0.35 1228 |   +6.36  982 |  San Francisco
1576  Justine Mouyokolo         =  +0.00      148  |   +0.10 1473 |   -0.10 1682 |   +7.08  921 |  New Mexico St.
1577  Khadee Hession            =  +0.00      231  |   -0.04 1601 |   +0.04 1554 |  +14.03  557 |  Tulane
1578  Kailyn Gilbert            =  +0.00      428  |   -0.81 2308 |   +0.81  806 |   +6.02 1005 |  Texas A&M
1579  Rylee Bess                =  -0.00      326  |   -1.28 2648 |   +1.28  514 |   +4.85 1086 |  High Point
1580  Sumayah Sugapong          =  -0.00      340  |   +0.50 1128 |   -0.50 2108 |   +6.04 1004 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Isla Juffermans           =  -0.00      234  |   -0.14 1678 |   +0.13 1451 |   -4.63 1860 |  Col. of Charleston
1582  Karina Gordon             =  -0.00      247  |   +0.52 1109 |   -0.52 2135 |   -2.77 1700 |  FGCU
1583  Dayana Mendes             =  -0.01      172  |   +0.17 1413 |   -0.18 1753 |  +14.17  554 |  Miami (FL)
1584  Izzy Pugh                 =  -0.01      251  |   +0.63 1025 |   -0.64 2250 |   -4.51 1847 |  Milwaukee
1585  Geren Hawthorne           =  -0.01      107  |   -0.38 1938 |   +0.38 1205 |   -9.50 2249 |  Jacksonville
1586  Jasmynne Gibson           =  -0.01      227  |   +0.33 1264 |   -0.34 1937 |   +9.02  793 |  UCF
1587  Chelsy Singleton          =  -0.01      185  |   -0.41 1963 |   +0.40 1183 |   -7.62 2098 |  A&M-Corpus Christi
1588  Markayla Holland          =  -0.01      345  |   -0.78 2282 |   +0.77  857 |   +2.04 1305 |  Ga. Southern
1589  Nyla McFadden             =  -0.01      213  |   +0.07 1499 |   -0.09 1668 |   +7.62  881 |  UCF
1590  Taliah Cornish            =  -0.02      105  |   +0.02 1545 |   -0.04 1634 |   +1.43 1357 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Amina Gray                =  -0.02      375  |   -0.55 2076 |   +0.53 1067 |   -1.10 1563 |  Arkansas St.
1592  Mary Copple               =  -0.02      111  |   -1.31 2659 |   +1.29  507 |   -6.07 1978 |  Canisius
1593  Oralye Kiefer             =  -0.02      267  |   -0.10 1651 |   +0.08 1514 |   -4.94 1886 |  Sacred Heart
1594  Ava Zediker               =  -0.02      371  |   +0.88  859 |   -0.90 2476 |   -2.24 1657 |  Creighton
1595  Chloe Oliver              =  -0.02      304  |   +0.97  793 |   -0.99 2558 |   -0.32 1489 |  Cleveland St.
1596  Shay Shippen              =  -0.03      178  |   +0.14 1439 |   -0.16 1740 |   -7.61 2096 |  Montana
1597  Mariah Sain               =  -0.03      287  |   -0.62 2126 |   +0.59  999 |   +0.94 1398 |  Charlotte
1598  Isabella Casey            =  -0.03      217  |   +1.04  746 |   -1.07 2610 |   +0.75 1410 |  Bucknell
1599  Ellie Richardson          =  -0.03      259  |   +0.35 1247 |   -0.38 1979 |   +5.08 1069 |  Western Caro.
1600  Sophia Loden              =  -0.03      223  |   +0.61 1032 |   -0.65 2260 |  -11.68 2395 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  SaBreya Monsanto          =  -0.04      155  |   -1.14 2560 |   +1.11  606 |   -0.40 1501 |  ETSU
1602  Haven Joseph              =  -0.04      185  |   -0.64 2147 |   +0.60  993 |  -13.71 2497 |  Oral Roberts
1603  Kimora Jenkins            =  -0.04      105  |   +0.14 1438 |   -0.18 1755 |   -2.91 1714 |  Mercer
1604  Isabel Joao               =  -0.04      288  |   -0.94 2399 |   +0.90  758 |   +0.79 1408 |  UTEP
1605  Karolina Padilla          =  -0.04      199  |   -1.42 2720 |   +1.38  463 |  -10.60 2316 |  Denver
1606  Tina Njike                =  -0.04      293  |   -0.49 2025 |   +0.45 1145 |   +3.65 1194 |  Penn
1607  Ciniya Moore              =  -0.04      249  |   +0.75  938 |   -0.79 2383 |   +3.53 1204 |  Yale
1608  Taylor Rietveld           =  -0.04      117  |   +0.10 1472 |   -0.15 1729 |   -1.93 1634 |  North Texas
1609  Savannah White            =  -0.05      281  |   -0.29 1829 |   +0.25 1343 |  -13.74 2499 |  Penn St.
1610  Opal Bird                 =  -0.05      329  |   -0.13 1669 |   +0.08 1518 |   +5.36 1052 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Madilyn Dogs              =  -0.05      272  |   -1.06 2501 |   +1.01  677 |   +3.39 1212 |  NJIT
1612  Kennedy Hall              =  -0.05      124  |   +0.15 1430 |   -0.20 1787 |   -3.71 1779 |  Hampton
1613  Maria Sánchez Pitarch     =  -0.05      299  |   -0.04 1607 |   -0.01 1600 |   -6.26 1991 |  Canisius
1614  Wilma Tuomi               =  -0.05      259  |   -0.23 1765 |   +0.18 1415 |   +0.74 1412 |  Iona
1615  Miyah Brown               =  -0.05      307  |   +0.25 1333 |   -0.31 1905 |   +6.43  978 |  UIC
1616  Yirsy Quéliz              =  -0.06      271  |   -0.67 2181 |   +0.61  985 |   -0.77 1533 |  Northeastern
1617  N'na Konate               =  -0.06      158  |   -0.03 1586 |   -0.03 1621 |   +2.20 1295 |  George Washington
1618  Celeste Harper            =  -0.06      216  |   -0.16 1706 |   +0.10 1494 |   -1.64 1620 |  Manhattan
1619  Mia Hammonds              =  -0.06      270  |   -0.63 2139 |   +0.57 1022 |   -5.36 1922 |  UTSA
1620  Aubrie Kierscht           =  -0.06      198  |   -0.50 2029 |   +0.44 1153 |   +2.80 1261 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Nevaeh Lucious            =  -0.07      197  |   -0.90 2376 |   +0.83  794 |   +3.19 1230 |  Missouri St.
1622  Sofia Wilson              =  -0.07      298  |   +0.06 1509 |   -0.13 1719 |   -6.60 2026 |  Mercyhurst
1623  Abby Jegede               =  -0.07      228  |   -0.90 2378 |   +0.83  797 |   -3.43 1754 |  Col. of Charleston
1624  Camryn O'Neil             =  -0.07      207  |   -0.39 1943 |   +0.32 1267 |  -12.34 2425 |  Jackson St.
1625  Izzy McPherson            =  -0.07      339  |   -0.97 2431 |   +0.90  757 |   +6.63  963 |  Chattanooga
1626  Mary Gibbons              =  -0.08      278  |   -0.23 1759 |   +0.15 1442 |   -6.40 2005 |  Navy
1627  Deja Evans                =  -0.08      241  |   +0.17 1418 |   -0.25 1836 |   -5.86 1960 |  Saint Joseph's
1628  Mikayla Johnson           =  -0.08      150  |   +0.74  946 |   -0.82 2414 |  +10.39  713 |  UCF
1629  Lydia Cajuste             =  -0.08      185  |   +0.24 1344 |   -0.33 1928 |   -3.89 1792 |  SFA
1630  Silvia Gonzalez           =  -0.08      270  |   +0.87  864 |   -0.95 2516 |   +0.71 1414 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Ellery Minch              =  -0.09      118  |   +0.17 1414 |   -0.26 1850 |   -3.36 1747 |  Western Ky.
1632  Aiyanna Perkins           =  -0.09      277  |   -0.62 2129 |   +0.53 1068 |   -0.35 1495 |  Massachusetts
1633  Hilary Fuller             =  -0.09      128  |   -0.63 2134 |   +0.53 1066 |   +8.47  826 |  Oregon
1634  Aidan Langley             =  -0.10      226  |   -0.20 1745 |   +0.11 1482 |   -3.40 1749 |  Loyola Maryland
1635  Aspen Caldwell            =  -0.10      343  |   -0.09 1643 |   -0.00 1597 |   +0.05 1466 |  Idaho St.
1636  Jayla Hearp               =  -0.10      279  |   +0.39 1212 |   -0.49 2102 |   -1.68 1623 |  East Carolina
1637  Nevaeh Parrish            =  -0.10      150  |   -0.05 1610 |   -0.06 1650 |   +4.26 1136 |  Eastern Wash.
1638  Jaelynn Housey            =  -0.10      275  |   -0.60 2108 |   +0.49 1099 |   -5.28 1915 |  Fla. Atlantic
1639  Laila Abdurraqib          =  -0.11      218  |   +0.35 1242 |   -0.46 2069 |   -5.24 1909 |  New Mexico
1640  Samantha Serrano          =  -0.11      183  |   -0.96 2422 |   +0.85  780 |   -7.04 2058 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Logan Luebbers Palmer     =  -0.11      217  |   +0.08 1497 |   -0.18 1767 |   -5.48 1931 |  Radford
1642  Sara Lewis                =  -0.11      336  |   +0.20 1388 |   -0.31 1904 |   +1.71 1341 |  George Washington
1643  Melissa Odom              =  -0.11      157  |   +0.08 1496 |   -0.19 1772 |  +10.16  725 |  Florida St.
1644  Nalyce Dudley             =  -0.11      301  |   -1.44 2731 |   +1.33  482 |   -6.59 2024 |  Sacred Heart
1645  Princess Moody            =  -0.11      349  |   -1.78 2904 |   +1.66  334 |   -5.04 1896 |  Providence
1646  Colleen Phiri             =  -0.12      283  |   -0.80 2304 |   +0.68  919 |   -3.98 1799 |  Holy Cross
1647  Skyla Tuthill             =  -0.12      310  |   +0.34 1252 |   -0.46 2072 |   -6.15 1982 |  Fla. Atlantic
1648  Liz Freihofer             =  -0.12      356  |   -0.43 1976 |   +0.31 1280 |   +0.39 1442 |  Eastern Ky.
1649  Tierney Kelsey            =  -0.12      315  |   +0.89  850 |   -1.02 2580 |   +2.88 1252 |  Memphis
1650  Elyse Mitchell            =  -0.13      186  |   -0.41 1959 |   +0.28 1305 |  -11.36 2373 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Jada Williams             =  -0.13      193  |   +0.27 1314 |   -0.40 2000 |   -7.90 2123 |  Milwaukee
1652  Evelyn Shane              =  -0.13      256  |   +1.30  613 |   -1.43 2816 |   +1.87 1320 |  Saint Louis
1653  Katlin Kangur             =  -0.13       93  |   +0.38 1227 |   -0.50 2119 |   +5.60 1039 |  Idaho
1654  Cheyanne Kemp             =  -0.13      168  |   +0.18 1409 |   -0.31 1907 |   -3.94 1796 |  Central Ark.
1655  Brenna Burk               =  -0.13      268  |   -0.51 2036 |   +0.38 1207 |  -11.41 2377 |  Little Rock
1656  Abigail Holtman           =  -0.13      282  |   -0.50 2032 |   +0.37 1214 |   +1.92 1314 |  Mercer
1657  Laura Silva               =  -0.14      258  |   -1.19 2595 |   +1.06  642 |   -6.49 2014 |  Winthrop
1658  Audrey Shindelar          =  -0.14      223  |   +0.43 1171 |   -0.57 2172 |   -4.85 1877 |  South Dakota St.
1659  Maya Linton               =  -0.14      123  |   -0.27 1804 |   +0.13 1457 |   -4.89 1882 |  UTSA
1660  Lucia Navarro             =  -0.14      155  |   -0.56 2086 |   +0.42 1169 |   -7.51 2089 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Claire Sheppard           =  -0.14      176  |   -0.15 1690 |   +0.00 1587 |   -4.72 1868 |  South Dakota St.
1662  Jada Graves               =  -0.15      176  |   -1.05 2492 |   +0.90  756 |   -5.85 1958 |  Lamar University
1663  Olivia McGhee             =  -0.15      173  |   -0.31 1841 |   +0.16 1432 |   +6.31  985 |  Virginia
1664  Toni Smith                =  -0.15       95  |   +0.54 1095 |   -0.69 2297 |   -5.94 1964 |  American
1665  Olivia Stephens           =  -0.15      142  |   -0.20 1747 |   +0.05 1541 |   -0.86 1542 |  Utah Valley
1666  Meghan Gentile            =  -0.16      265  |   +0.46 1151 |   -0.62 2228 |   +0.66 1419 |  West Ga.
1667  Madison Roman             =  -0.16      325  |   +0.23 1354 |   -0.39 1988 |   -0.88 1545 |  UAlbany
1668  Eleecia Carter            =  -0.16      226  |   +0.42 1184 |   -0.57 2177 |   +0.33 1446 |  UAB
1669  Jaidyn Harper             =  -0.16      116  |   -0.71 2228 |   +0.55 1050 |   +2.29 1287 |  ETSU
1670  Jala Wilson               =  -0.16      223  |   -0.61 2114 |   +0.45 1144 |   +1.23 1373 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Francesca Schiro          =  -0.16      363  |   +0.07 1502 |   -0.23 1822 |   +0.20 1452 |  Siena
1672  Alexis Eberz              =  -0.16      211  |   +0.86  868 |   -1.02 2586 |   -1.72 1625 |  Villanova
1673  Paula Lopez               =  -0.17      432  |   +0.10 1474 |   -0.26 1852 |   -1.32 1576 |  Detroit Mercy
1674  Ashlynn Brooke            =  -0.17      262  |   +0.09 1477 |   -0.26 1847 |   -4.20 1824 |  NIU
1675  Kamryn Mafua              =  -0.17       92  |   +0.57 1070 |   -0.74 2336 |   +6.51  973 |  Utah
1676  Courtney Smith            =  -0.17      175  |   +0.12 1453 |   -0.29 1885 |   -9.24 2225 |  Morehead St.
1677  Sydney Mobley             =  -0.17      178  |   -0.20 1739 |   +0.03 1563 |  +15.11  520 |  Ohio St.
1678  Jaeda Wilson              =  -0.17      231  |   +0.01 1549 |   -0.18 1765 |   +0.53 1425 |  George Washington
1679  Mason Quinn               =  -0.17      290  |   +0.93  823 |   -1.11 2632 |   +0.55 1423 |  Boise St.
1680  Eanae Dagons              =  -0.17      318  |   -0.48 2016 |   +0.31 1277 |   -3.29 1741 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Klarissa Goode            =  -0.17      135  |   +0.79  913 |   -0.97 2535 |   -3.35 1745 |  Binghamton
1682  Nicole Steiner            =  -0.18      174  |   +0.10 1469 |   -0.28 1877 |   +4.96 1080 |  UC Santa Barbara
1683  Katka Sediva              =  -0.18       97  |   -0.40 1956 |   +0.23 1363 |   +8.54  823 |  Purdue
1684  Miya Giles-Jones          =  -0.18      156  |   -0.08 1636 |   -0.10 1678 |  -10.03 2286 |  Florida A&M
1685  Kobi Barnes               =  -0.19      214  |   +1.28  623 |   -1.47 2833 |   +0.93 1400 |  West Ga.
1686  Madison Hurta             =  -0.19      114  |   +1.14  693 |   -1.32 2763 |   -7.74 2110 |  Houston Christian
1687  Alexandra Eldredge        =  -0.19      148  |   -1.62 2828 |   +1.43  433 |   +0.37 1443 |  Dartmouth
1688  Sophie Nascimento         =  -0.19      296  |   -0.14 1682 |   -0.05 1641 |   -6.84 2049 |  Sacred Heart
1689  Caylee Simpson            =  -0.19      170  |   -0.68 2192 |   +0.49 1102 |  -10.12 2291 |  Alabama St.
1690  Jada Kennedy              =  -0.20      139  |   +0.74  945 |   -0.94 2508 |   +3.46 1211 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Alex Newson               =  -0.20      273  |   +0.36 1233 |   -0.56 2166 |   +7.37  903 |  Rhode Island
1692  Aliya McIver              =  -0.20      269  |   -0.74 2245 |   +0.54 1061 |   -3.50 1765 |  Rider
1693  Ana Beatriz Passos Alves  =  -0.20       92  |   +0.09 1478 |   -0.29 1893 |   +9.27  777 |  Idaho
1694  Madison Ohm               =  -0.20      337  |   +0.06 1508 |   -0.27 1858 |   -4.48 1844 |  Marist
1695  Kyra Perkins              =  -0.20      215  |   +0.18 1398 |   -0.39 1985 |   +2.67 1269 |  Ga. Southern
1696  Averi Aaron               =  -0.21      287  |   -0.03 1588 |   -0.18 1761 |   +6.82  953 |  Purdue
1697  Gabby Reynolds            =  -0.21      337  |   +0.39 1207 |   -0.60 2203 |   +1.33 1364 |  George Washington
1698  Bailey Hape               =  -0.21      141  |   -0.79 2292 |   +0.58 1006 |  -13.05 2468 |  Samford
1699  Precious Omoshola         =  -0.21      184  |   -0.03 1587 |   -0.19 1768 |   +2.96 1247 |  Fordham
1700  Braxcynn Baker            =  -0.21      318  |   -0.66 2169 |   +0.44 1147 |   +4.42 1124 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Mary Carden               =  -0.21       92  |   -0.17 1718 |   -0.04 1633 |   +1.66 1344 |  Cincinnati
1702  Eva Bradshaw              =  -0.22      108  |   +0.23 1360 |   -0.45 2060 |   -7.15 2065 |  Stetson
1703  Malia Tharpe              =  -0.22      183  |   +0.63 1028 |   -0.85 2434 |   +2.67 1270 |  FIU
1704  Sam Wills                 =  -0.22      110  |   +0.06 1507 |   -0.29 1882 |   -4.68 1863 |  Harvard
1705  Tamar Bargal              =  -0.23      105  |   -0.32 1867 |   +0.10 1495 |   -5.27 1912 |  San Jose St.
1706  Holland Harris            =  -0.23      145  |   -0.75 2255 |   +0.53 1072 |  +10.35  715 |  Clemson
1707  Felicia Jacobs            =  -0.23      182  |   -1.46 2742 |   +1.23  537 |   -2.41 1673 |  Hofstra
1708  Aubree Hupp               =  -0.23      269  |   +0.07 1500 |   -0.30 1897 |   -6.34 2001 |  Canisius
1709  Drew Jordon               =  -0.23      153  |   -1.48 2757 |   +1.25  521 |   -6.33 1998 |  New Mexico
1710  Norah Clark               =  -0.24      287  |   -0.59 2105 |   +0.35 1230 |  -10.47 2309 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kyraha Parnell            =  -0.24      125  |   +0.18 1410 |   -0.42 2029 |   +7.06  925 |  Furman
1712  Kat Righeimer             =  -0.24      159  |   +2.18  285 |   -2.43 3119 |   +1.80 1332 |  Northwestern
1713  Audrey Annee              =  -0.25      108  |   -0.47 2008 |   +0.22 1378 |   +0.69 1416 |  Army West Point
1714  Allyson Ferguson          =  -0.25      161  |   -0.94 2403 |   +0.70  910 |   -3.05 1723 |  Arkansas St.
1715  Taylor Spencer            =  -0.25      117  |   +0.40 1196 |   -0.65 2266 |   -4.67 1862 |  Sam Houston
1716  Peyton White              =  -0.25       99  |   -0.69 2205 |   +0.44 1154 |   -5.50 1933 |  Towson
1717  Ella Wickstrom            =  -0.25      225  |   +0.03 1541 |   -0.28 1876 |   -6.21 1985 |  Buffalo
1718  ZaRihanna Rudolph         =  -0.25      225  |   +0.69  985 |   -0.95 2511 |   -6.79 2045 |  Jacksonville
1719  Angel Jones               =  -0.25      279  |   -1.57 2806 |   +1.32  487 |   -2.19 1654 |  Hofstra
1720  Karma Wynn                =  -0.26      205  |   +0.05 1515 |   -0.31 1913 |  -11.77 2400 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Autumn McCall             =  -0.26      206  |   -0.56 2087 |   +0.30 1282 |   -1.16 1566 |  St. Thomas (MN)
1722  Sa'Mahn Johnson           =  -0.26      273  |   +0.31 1280 |   -0.57 2174 |   -5.06 1897 |  NIU
1723  Makenzie Luehring         =  -0.26      260  |   +0.39 1218 |   -0.65 2258 |   -9.38 2241 |  Oakland
1724  Josie Agnew               =  -0.26      316  |   -0.94 2402 |   +0.68  927 |   +2.57 1276 |  California Baptist
1725  Jessie Joaquim            =  -0.26      305  |   -0.70 2215 |   +0.44 1150 |   -6.71 2036 |  Akron
1726  Eva Wilkerson             =  -0.26      202  |   -1.24 2628 |   +0.98  697 |   -4.54 1850 |  Towson
1727  Stephie Salumu            =  -0.26      234  |   -1.11 2537 |   +0.85  783 |  -14.60 2543 |  Northwestern St.
1728  Destini Craig             =  -0.26      279  |   +0.95  812 |   -1.22 2702 |   -3.77 1786 |  IU Indy
1729  Alayna Kraus              =  -0.26      188  |   -0.04 1603 |   -0.22 1811 |   +0.91 1403 |  San Diego St.
1730  Naomi Benson              =  -0.27      126  |   -0.37 1918 |   +0.11 1484 |   +5.79 1022 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Katelyn Field             =  -0.27      121  |   +0.12 1449 |   -0.39 1984 |   +3.65 1195 |  Oregon St.
1732  Emma Deste                =  -0.27      113  |   -0.83 2330 |   +0.57 1026 |  -15.25 2581 |  North Ala.
1733  Jenna Villa               =  -0.27      340  |   +0.32 1265 |   -0.59 2196 |   +1.23 1372 |  Oregon St.
1734  Cate Carlson              =  -0.27      272  |   -0.46 2004 |   +0.20 1398 |   -5.23 1908 |  Radford
1735  Audreonia Benson          =  -0.27      199  |   -1.05 2493 |   +0.78  844 |   -3.07 1725 |  Arkansas St.
1736  Alexis Hess               =  -0.27      163  |   -0.83 2327 |   +0.56 1031 |   +3.54 1202 |  Sacramento St.
1737  Carsyn Swaney             =  -0.27      170  |   -0.25 1784 |   -0.02 1616 |   -3.45 1757 |  Middle Tenn.
1738  Jovana Jevtovic           =  -0.27      119  |   +0.15 1435 |   -0.42 2034 |  +11.09  679 |  California
1739  Zaviyana Madison          =  -0.28      189  |   -0.54 2062 |   +0.26 1322 |   -4.13 1820 |  UIW
1740  Aliyah Duval              =  -0.28      160  |   +0.02 1543 |   -0.30 1901 |  -16.45 2634 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Celena Grant              =  -0.28      212  |   +0.38 1221 |   -0.66 2274 |   -8.58 2187 |  Canisius
1742  Briana Rivera             =  -0.28      320  |   -0.31 1838 |   +0.02 1571 |  -10.90 2333 |  Samford
1743  Mar'Cyah Willis           =  -0.29      110  |   -0.07 1621 |   -0.22 1807 |   -9.60 2259 |  Sam Houston
1744  Zy Thompson               =  -0.29      160  |   -0.24 1776 |   -0.05 1639 |   -2.57 1681 |  McNeese
1745  Caitie Gingras            =  -0.29      129  |   +0.17 1419 |   -0.45 2065 |   +1.23 1374 |  Eastern Wash.
1746  Jazzy Wilkerson           =  -0.29      217  |   -1.00 2448 |   +0.71  893 |   -1.40 1583 |  Idaho St.
1747  Charia Smith              =  -0.29      358  |   +0.91  842 |   -1.20 2693 |   -0.52 1509 |  Bradley
1748  Evelyn Martyn             =  -0.29      113  |   +0.54 1092 |   -0.83 2422 |   -1.40 1584 |  Pepperdine
1749  MELONEY.THAMES            =  -0.29      252  |   -0.20 1737 |   -0.09 1675 |   +7.33  906 |  Southern Miss.
1750  Anna Stromberg            =  -0.29      175  |   -0.07 1622 |   -0.22 1810 |   -6.07 1976 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kayte-Madison Bjornstad   =  -0.29      258  |   +0.13 1447 |   -0.42 2031 |  -11.13 2355 |  Samford
1752  Gracie Gallegos           =  -0.29      308  |   -0.75 2252 |   +0.46 1131 |   +1.82 1326 |  UC Irvine
1753  Tayla Barros              =  -0.30      205  |   -1.22 2616 |   +0.93  740 |   -8.19 2153 |  Troy
1754  Marya Hudgins             =  -0.30      126  |   -0.54 2069 |   +0.25 1350 |  +12.58  615 |  West Virginia
1755  Ada Anamekwe              =  -0.30      233  |   -0.77 2276 |   +0.48 1115 |   +0.54 1424 |  Mercer
1756  Lanelle Wright            =  -0.30      188  |   -0.06 1620 |   -0.24 1831 |   +1.05 1389 |  Grand Canyon
1757  JaKayla Thompson          =  -0.30      196  |   -1.49 2764 |   +1.19  562 |   -7.30 2074 |  Liberty
1758  Myah Hazelton             =  -0.30      154  |   -1.26 2637 |   +0.96  717 |   +9.23  781 |  Rice
1759  Olivia Fleming            =  -0.30      271  |   -0.58 2099 |   +0.28 1306 |   -5.70 1948 |  Lehigh
1760  Rita Gomes                =  -0.30      116  |   +0.67 1007 |   -0.97 2534 |   -7.56 2093 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Rezia Castillo            =  -0.30      289  |   -0.84 2337 |   +0.54 1063 |   -6.23 1988 |  East Texas A&M
1762  Britiya Curtis            =  -0.31      296  |   -0.61 2119 |   +0.30 1281 |   -2.77 1699 |  Nicholls
1763  Chanel Ndi                =  -0.31      120  |   +0.15 1433 |   -0.46 2067 |   -6.85 2050 |  Col. of Charleston
1764  Jestiny Dixon             =  -0.31      230  |   -2.00 2996 |   +1.69  318 |  -29.31 3063 |  Southern U.
1765  Emma Najjuma              =  -0.31      159  |   -0.05 1611 |   -0.26 1854 |   -1.54 1605 |  Santa Clara
1766  Rita Nazario              =  -0.31      197  |   -0.03 1598 |   -0.28 1873 |   -5.07 1899 |  CSUN
1767  Mia Bergstrom             =  -0.31      354  |   +0.18 1403 |   -0.49 2105 |   +1.81 1327 |  Saint Louis
1768  Amani Williams            =  -0.31       99  |   -0.53 2059 |   +0.22 1373 |   -7.98 2131 |  ULM
1769  Emilia Coleman            =  -0.31      232  |   -0.66 2179 |   +0.35 1229 |   -7.81 2118 |  La Salle
1770  Neso Anisiobi             =  -0.31      227  |   -0.06 1619 |   -0.26 1845 |  -13.62 2493 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Lina Falk                 =  -0.32      328  |   -0.31 1842 |   -0.01 1598 |   +2.14 1299 |  Pepperdine
1772  Jayla McClinton           =  -0.32      174  |   +0.56 1072 |   -0.88 2461 |   -8.27 2161 |  SIUE
1773  Kiaya Davis               =  -0.32      167  |   +0.41 1187 |   -0.73 2331 |  -11.91 2406 |  Campbell
1774  E'Zaria Adams             =  -0.32      185  |   +1.58  484 |   -1.90 3013 |   -5.03 1895 |  IU Indy
1775  Ariana Williams           =  -0.32       95  |   -0.09 1640 |   -0.23 1824 |   -7.96 2128 |  IU Indy
1776  Zuri Ransom               =  -0.32      205  |   -0.95 2416 |   +0.63  966 |   -4.73 1869 |  Western Mich.
1777  Tatum Boettjer            =  -0.33      105  |   +0.02 1544 |   -0.35 1950 |   -3.08 1727 |  Western Ky.
1778  Charlotte Tuhy            =  -0.33      118  |   +0.03 1542 |   -0.35 1956 |   -5.57 1937 |  Stanford
1779  Shirel Nahum              =  -0.33      272  |   +0.20 1385 |   -0.53 2140 |   +2.02 1308 |  UC Irvine
1780  Ava Locklear              =  -0.33      328  |   -1.13 2547 |   +0.80  827 |   +3.78 1178 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Anja Ekstrom              =  -0.34      164  |   +1.00  770 |   -1.34 2773 |   -9.02 2212 |  McNeese
1782  Antil Snoddy              =  -0.34      152  |   -0.50 2034 |   +0.17 1427 |   +3.93 1169 |  Missouri St.
1783  Daria Shishkina           =  -0.34      319  |   -0.29 1820 |   -0.05 1642 |   -3.51 1766 |  UAlbany
1784  Alyvia McCorkle           =  -0.34      275  |   +0.43 1174 |   -0.77 2364 |   +4.09 1154 |  Houston
1785  Ny'Keria Flowers          =  -0.34      170  |   +0.07 1498 |   -0.42 2027 |   -7.06 2060 |  Alabama St.
1786  Janie Bachmann            =  -0.34      274  |   -0.37 1917 |   +0.02 1568 |   -5.30 1917 |  Holy Cross
1787  Elizabeth Abiara          =  -0.35      172  |   +0.46 1153 |   -0.81 2399 |   +3.34 1216 |  Sacramento St.
1788  Paige Engels              =  -0.35      156  |   -0.20 1738 |   -0.15 1731 |   -6.22 1986 |  Cornell
1789  Kirstine Munk             =  -0.35      211  |   -0.76 2260 |   +0.41 1180 |  -14.16 2522 |  Portland St.
1790  Zoe Shanahan              =  -0.35      122  |   -0.34 1887 |   -0.00 1596 |   -0.57 1516 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Fatima Ibrahim            =  -0.35      137  |   +0.12 1455 |   -0.47 2078 |   +4.78 1092 |  Dayton
1792  Sophie Sene               =  -0.35      166  |   -0.78 2286 |   +0.43 1163 |   +7.20  914 |  Colorado St.
1793  Jorynn Ross               =  -0.35      137  |   +0.00 1559 |   -0.36 1961 |   +5.06 1072 |  Houston
1794  Zaniah Zellous            =  -0.36      137  |   -0.69 2208 |   +0.33 1247 |   -0.84 1540 |  East Carolina
1795  Cristina Osazuwa          =  -0.36      168  |   -0.29 1824 |   -0.06 1655 |   +6.98  936 |  Kansas St.
1796  Kaleigh Thompson          =  -0.36      184  |   +0.35 1248 |   -0.71 2318 |   +9.20  784 |  Louisiana Tech
1797  Gianna Angiolet           =  -0.36      247  |   -0.24 1772 |   -0.12 1705 |  -13.19 2475 |  UTRGV
1798  Magda Freire              =  -0.36      206  |   +0.33 1260 |   -0.69 2295 |   -6.74 2040 |  Dartmouth
1799  Sydney White              =  -0.37      261  |   -0.28 1816 |   -0.08 1667 |   -1.39 1582 |  Weber St.
1800  Maya Woodson              =  -0.37      187  |   -0.70 2216 |   +0.33 1246 |   -6.26 1990 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Lorena Awou               =  -0.37      116  |   -0.02 1581 |   -0.36 1958 |  +21.72  307 |  Baylor
1802  Arly Zapata               =  -0.37      161  |   -0.27 1800 |   -0.11 1687 |  -17.39 2678 |  Coppin St.
1803  Colleena Bryant           =  -0.37      166  |   +1.45  534 |   -1.83 2990 |   -3.61 1773 |  Detroit Mercy
1804  Indya Davis               =  -0.38      247  |   -0.97 2433 |   +0.60  992 |  -19.32 2768 |  Central Mich.
1805  Katarina Knezevic         =  -0.38      113  |   -0.17 1716 |   -0.21 1791 |   +6.56  968 |  VCU
1806  LaReesha Cawthorn         =  -0.38      242  |   +0.20 1389 |   -0.57 2178 |   -4.44 1841 |  Tennessee Tech
1807  Madison Austin            =  -0.38      134  |   +0.43 1170 |   -0.81 2401 |   +3.87 1172 |  Illinois St.
1808  Casey Vyverman            =  -0.38      172  |   -0.90 2375 |   +0.52 1080 |   -3.10 1728 |  Western Mich.
1809  Naia Tanuvasa             =  -0.38      229  |   -0.64 2148 |   +0.26 1332 |   -0.38 1499 |  Utah Valley
1810  Camille Nesmith           =  -0.38      146  |   -0.85 2343 |   +0.47 1124 |   +7.64  879 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Bailey Barnhard           =  -0.38      309  |   -0.16 1698 |   -0.23 1814 |   +0.58 1421 |  San Diego St.
1812  Jaida Mcdonald            =  -0.38      137  |   -1.07 2505 |   +0.68  921 |   -8.27 2160 |  Old Dominion
1813  Alaina Dadzie             =  -0.38      113  |   +0.86  870 |   -1.24 2728 |   -1.76 1626 |  Bucknell
1814  Morgan Matthews           =  -0.39      243  |   -0.61 2121 |   +0.23 1365 |   -1.48 1594 |  Northeastern
1815  Maia Rhay                 =  -0.39      122  |   -0.35 1896 |   -0.04 1629 |   -8.17 2148 |  Utah Tech
1816  Peyton Hill               =  -0.39      381  |   +0.84  878 |   -1.23 2718 |  -10.86 2329 |  Eastern Mich.
1817  Brianna Byars             =  -0.40      462  |   +0.51 1118 |   -0.90 2480 |   +1.88 1319 |  Georgetown
1818  Olivia Medford            =  -0.40      229  |   -0.53 2051 |   +0.13 1455 |   -6.05 1973 |  Tarleton St.
1819  Grace Carstensen          =  -0.40      122  |   -1.34 2672 |   +0.94  728 |   -8.03 2133 |  Fla. Atlantic
1820  Kenleigh Woods            =  -0.40      310  |   -0.49 2022 |   +0.09 1509 |   -0.65 1522 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Tianna Knighton           =  -0.40      108  |   +0.40 1198 |   -0.80 2393 |  -24.11 2942 |  Northern Ariz.
1822  Trinity Massenberg        =  -0.41      202  |   +0.24 1347 |   -0.65 2264 |   +0.68 1418 |  George Mason
1823  Maya Chocano              =  -0.41      162  |   -0.63 2136 |   +0.21 1381 |   -2.25 1658 |  Arkansas St.
1824  Vanessa Sepulveda         =  -0.41      149  |   -0.64 2145 |   +0.22 1372 |   -6.97 2055 |  Old Dominion
1825  Ericka Huggins            =  -0.41      133  |   +0.67 1006 |   -1.08 2621 |   -2.11 1648 |  Northern Colo.
1826  Sienna Papanastasiou-Thom =  -0.42      258  |   +0.93  824 |   -1.35 2780 |   -0.47 1505 |  Vermont
1827  Mylea Monahan             =  -0.42      361  |   -0.73 2235 |   +0.31 1276 |   -2.75 1697 |  Drake
1828  Cha Gardner               =  -0.42      174  |   -0.85 2344 |   +0.43 1160 |   -6.72 2038 |  SFA
1829  Ongolea Afu               =  -0.42      175  |   +0.61 1038 |   -1.03 2590 |   +0.49 1432 |  West Ga.
1830  Emma Hart                 =  -0.43      199  |   -0.82 2322 |   +0.40 1192 |  -14.67 2547 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Emory Klatt               =  -0.43      218  |   +0.72  957 |   -1.15 2662 |  -11.49 2383 |  Kent St.
1832  Shakirah Edwards          =  -0.43      284  |   -0.78 2288 |   +0.36 1226 |   -7.85 2121 |  Troy
1833  Amelia Raidaveta          =  -0.43      101  |   -0.16 1708 |   -0.27 1863 |   -6.38 2004 |  Nevada
1834  Aysia Hinton              =  -0.43      293  |   -0.02 1583 |   -0.41 2013 |  -18.39 2718 |  N.C. Central
1835  Makayla Johnson           =  -0.43      249  |   -1.48 2751 |   +1.04  651 |   +1.28 1369 |  George Mason
1836  Carla Ramirez             =  -0.43      339  |   -1.05 2496 |   +0.62  973 |   -6.83 2048 |  New Haven
1837  Sanai Tyler               =  -0.43      115  |   -0.67 2190 |   +0.24 1354 |   +0.70 1415 |  Monmouth
1838  Chloe Escanillas          =  -0.43      209  |   +0.16 1427 |   -0.59 2192 |   -4.44 1840 |  Marist
1839  Kirsten Lewis-Williams    =  -0.44      310  |   -0.17 1723 |   -0.26 1855 |   -0.40 1502 |  Eastern Ky.
1840  Caitlyn Jones             =  -0.44      473  |   +0.84  879 |   -1.28 2741 |   +7.25  910 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Mia Moore                 =  -0.44      192  |   -1.68 2867 |   +1.24  529 |   -8.17 2147 |  Queens (NC)
1842  Ofek Talker               =  -0.44      129  |   +0.31 1283 |   -0.75 2345 |   +5.64 1036 |  DePaul
1843  Madison Fitzgibbon        =  -0.44      292  |   +0.36 1237 |   -0.80 2392 |   -5.76 1951 |  Milwaukee
1844  Keelie O'Hollaren         =  -0.45      357  |   -0.10 1648 |   -0.35 1951 |   -0.05 1474 |  Air Force
1845  ReRe Jennings             =  -0.45       94  |   -0.02 1585 |   -0.42 2033 |   -4.82 1875 |  Ohio
1846  Paris Lauro               =  -0.45      148  |   +0.72  958 |   -1.17 2677 |   -2.44 1674 |  Weber St.
1847  Gwendlyn McGrew           =  -0.46      254  |   +0.29 1298 |   -0.75 2343 |   -3.90 1793 |  UIW
1848  Emilie Brzoňová           =  -0.46      126  |   -0.35 1893 |   -0.11 1689 |   -1.53 1601 |  Virginia
1849  Janyah Bohanon            =  -0.46      360  |   +0.40 1206 |   -0.86 2439 |  -14.88 2556 |  Eastern Ill.
1850  Emily Bratton             =  -0.46      228  |   +0.16 1422 |   -0.62 2230 |   -0.46 1504 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Kamryn Corporan           =  -0.46      276  |   +0.46 1154 |   -0.92 2493 |   -8.11 2146 |  Jacksonville St.
1852  Olivia Vick               =  -0.47      106  |   +1.13  695 |   -1.60 2896 |  -12.04 2411 |  Merrimack
1853  Nora Arozena              =  -0.47      118  |   -0.96 2424 |   +0.49 1097 |   +1.84 1323 |  Boston College
1854  Doyinsola Modesayor Lijir =  -0.47      253  |   +1.65  454 |   -2.12 3064 |   +1.77 1336 |  DePaul
1855  Deborah Ogayemi           =  -0.47      237  |   -1.16 2574 |   +0.69  917 |   -4.96 1888 |  Sam Houston
1856  Mya Nicholson             =  -0.47      198  |   -1.00 2453 |   +0.53 1071 |  -15.56 2597 |  UNI
1857  Kiyoko Proctor            =  -0.47      311  |   -0.84 2331 |   +0.36 1222 |   -7.10 2062 |  SIUE
1858  Camri Hobbs               =  -0.47      181  |   +0.12 1451 |   -0.59 2198 |   +2.11 1300 |  Western Caro.
1859  Destinee Salgado          =  -0.48      134  |   -0.00 1566 |   -0.47 2083 |   -0.67 1525 |  Charlotte
1860  Kennedy Younkin           =  -0.48      201  |   -1.71 2881 |   +1.24  536 |  -20.43 2809 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Aoibhe Gormley            =  -0.48      146  |   +0.05 1524 |   -0.52 2136 |   -4.20 1825 |  Boston U.
1862  Kendall Eddy              =  -0.48      310  |   -0.12 1664 |   -0.36 1962 |   -4.91 1883 |  Holy Cross
1863  Mya Moore                 =  -0.48      141  |   -0.77 2267 |   +0.29 1299 |   -1.38 1581 |  Xavier
1864  Jade Crook                =  -0.48      216  |   -0.26 1795 |   -0.22 1808 |  +10.18  722 |  Colorado
1865  Ema Rychtecka             =  -0.48      183  |   +0.74  949 |   -1.22 2704 |   -4.60 1857 |  Delaware
1866  Natalia Hall-Rosa         =  -0.48      100  |   +0.37 1231 |   -0.85 2437 |   +3.23 1227 |  Boston College
1867  Summah Hanson             =  -0.49      195  |   -1.11 2534 |   +0.62  975 |   +1.53 1352 |  UC Irvine
1868  Maya Layton               =  -0.49      219  |   -1.49 2767 |   +1.00  683 |  -21.35 2847 |  Northern Ky.
1869  Kiarra McElrath           =  -0.49      281  |   -1.41 2710 |   +0.92  748 |   -5.83 1955 |  Hampton
1870  Kate Schat                =  -0.49      200  |   +0.40 1191 |   -0.90 2474 |   -1.59 1616 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Karsen Marshall           =  -0.49      208  |   -1.09 2520 |   +0.59  994 |   -0.81 1536 |  Indiana St.
1872  Hildur Gunnsteinsdóttir   =  -0.50      230  |   -0.31 1847 |   -0.18 1760 |   -5.32 1919 |  Boston U.
1873  Talasia Thomas            =  -0.50      178  |   -0.72 2232 |   +0.22 1379 |   -8.87 2202 |  Kansas City
1874  Na'Kayjah Holman          =  -0.50      101  |   -0.14 1681 |   -0.36 1960 |  -10.27 2299 |  UT Martin
1875  Claudia Fiel              =  -0.50      252  |   -0.85 2342 |   +0.35 1232 |   +1.38 1359 |  Iona
1876  My'Asia Young             =  -0.50      204  |   -0.38 1934 |   -0.12 1704 |   +3.30 1218 |  Western Caro.
1877  Elyse MacDonough          =  -0.50      268  |   -0.82 2312 |   +0.31 1271 |   +1.12 1386 |  St. Bonaventure
1878  Peyton Jones              =  -0.51      246  |   -0.14 1683 |   -0.37 1965 |   +8.50  825 |  Utah
1879  Joi Williams              =  -0.51      351  |   +0.20 1387 |   -0.71 2315 |   -4.07 1812 |  App State
1880  Khloe Lemon               =  -0.51      245  |   -0.13 1676 |   -0.38 1977 |   +2.93 1249 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Yaiza Paredes Diaz        =  -0.51      146  |   -0.75 2254 |   +0.24 1353 |   +4.50 1115 |  Southern Ill.
1882  Kayden Clark              =  -0.51      221  |   +0.40 1205 |   -0.91 2486 |  -15.26 2582 |  Le Moyne
1883  Jada Leonard              =  -0.51      165  |   -0.53 2052 |   +0.01 1580 |   -5.81 1953 |  Youngstown St.
1884  Julia Karpell             =  -0.51      147  |   +0.04 1533 |   -0.55 2157 |   -4.86 1878 |  Rider
1885  Ari Mercado               =  -0.52      118  |   -0.87 2350 |   +0.34 1236 |   -3.73 1782 |  William & Mary
1886  Haley Walker              =  -0.52       91  |   -0.42 1966 |   -0.11 1691 |   -6.40 2006 |  Fla. Atlantic
1887  Amy Kurkowski             =  -0.53      235  |   -0.78 2283 |   +0.25 1342 |   -6.95 2054 |  North Ala.
1888  Nora Ezike                =  -0.53      324  |   +0.01 1554 |   -0.53 2146 |   -7.33 2076 |  Stanford
1889  Sarah Deng                =  -0.53      224  |   -1.01 2464 |   +0.48 1107 |   +1.01 1393 |  LMU (CA)
1890  Bolanle Yussuf            =  -0.53      108  |   -0.87 2354 |   +0.34 1242 |  +11.15  674 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Carolina Williams         =  -0.53      248  |   -0.61 2122 |   +0.08 1517 |   +4.03 1161 |  New Hampshire
1892  Angeliki Ziaka            =  -0.53      321  |   -1.09 2519 |   +0.56 1044 |   -2.36 1669 |  UC Davis
1893  SAMIAH.PUCKETT            =  -0.53      100  |   -0.37 1915 |   -0.17 1745 |  -10.68 2324 |  South Carolina St.
1894  Roge'Ne' Hillard          =  -0.53      102  |   -0.93 2396 |   +0.40 1188 |  -10.25 2298 |  ULM
1895  Maiesha Washington        =  -0.53      216  |   -1.56 2798 |   +1.02  666 |   +0.19 1456 |  Missouri St.
1896  Elle Blatchford           =  -0.53      210  |   +0.41 1185 |   -0.95 2514 |   -5.45 1927 |  North Florida
1897  Rosalie Esser             =  -0.54      115  |   -0.56 2080 |   +0.01 1581 |   +0.50 1430 |  San Diego
1898  Amaya Williams            =  -0.55      157  |   +0.05 1517 |   -0.60 2200 |   -2.28 1662 |  UT Arlington
1899  Mia Gaines                =  -0.55      121  |   -0.74 2240 |   +0.19 1402 |   +0.53 1426 |  Southern Ill.
1900  Valencia Fontenelle-Posso =  -0.55      251  |   -0.34 1883 |   -0.21 1794 |  -13.57 2491 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Faith McCallop            =  -0.55      161  |   -0.37 1916 |   -0.18 1759 |   -7.70 2106 |  Central Ark.
1902  Denver Carlton            =  -0.55      204  |   -0.47 2013 |   -0.08 1662 |   -0.89 1547 |  William & Mary
1903  Katie Fox                 =  -0.55      153  |   -0.96 2423 |   +0.41 1178 |   -6.71 2035 |  SFA
1904  Jadeah Marshall           =  -0.55      115  |   -0.36 1911 |   -0.19 1773 |   -7.52 2090 |  Buffalo
1905  Kaylee Yarbrough          =  -0.55      270  |   -0.49 2027 |   -0.06 1652 |  -12.02 2409 |  Samford
1906  Elizabeth Archer          =  -0.56      163  |   +0.53 1102 |   -1.09 2624 |   -9.87 2276 |  American
1907  Denver Anderson           =  -0.56      250  |   -1.03 2485 |   +0.48 1114 |   -2.72 1695 |  Southern Utah
1908  Inés Sotelo Míguez        =  -0.56      412  |   -0.56 2085 |   +0.00 1586 |   -7.19 2067 |  Stanford
1909  Kendall Barnes            =  -0.56      129  |   -0.37 1914 |   -0.19 1777 |   -6.51 2021 |  Milwaukee
1910  Aina Grane Torres         =  -0.56      195  |   -1.12 2541 |   +0.56 1042 |   -6.59 2023 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Anaya Harris              =  -0.57      162  |   -0.11 1661 |   -0.45 2061 |   -3.77 1785 |  Marshall
1912  Isabella Miljkovic        =  -0.57       95  |   -0.47 2014 |   -0.09 1674 |   -6.23 1989 |  Western Mich.
1913  Milagros Morell           =  -0.57      195  |   +0.22 1370 |   -0.79 2377 |   -8.91 2204 |  Oakland
1914  Justine Henry             =  -0.57      376  |   +0.39 1209 |   -0.96 2522 |   -5.45 1928 |  Marist
1915  Crystal Hardy             =  -0.57      121  |   -1.33 2666 |   +0.76  861 |   -8.97 2209 |  N.C. A&T
1916  Maria Serrano             =  -0.57      204  |   -1.14 2559 |   +0.57 1021 |  -19.97 2795 |  Evansville
1917  Tkiyah Nelson             =  -0.58      340  |   +0.27 1311 |   -0.85 2436 |   +4.65 1103 |  Southern Ill.
1918  Preslee Hartsock          =  -0.58      273  |   +0.26 1324 |   -0.84 2426 |  -13.29 2481 |  Oral Roberts
1919  MADDIE.LEACH              =  -0.58      171  |   -0.00 1565 |   -0.58 2185 |   +6.17  993 |  James Madison
1920  Lucia Moreno              =  -0.59       96  |   -0.75 2258 |   +0.17 1423 |  -15.89 2615 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kaiya Rain Tucker         =  -0.59      325  |   -0.71 2226 |   +0.12 1464 |   +1.31 1367 |  Siena
1922  Mirembe Twehamye Montanan =  -0.59      286  |   +0.90  849 |   -1.49 2841 |  -14.52 2541 |  Utah St.
1923  Mya Jones                 =  -0.59      187  |   +0.82  895 |   -1.41 2804 |   -0.01 1470 |  West Ga.
1924  Avery Gordon              =  -0.59      179  |   -0.27 1803 |   -0.32 1925 |   +5.16 1062 |  Purdue
1925  N'Kiyah Burge             =  -0.60      133  |   -0.27 1799 |   -0.33 1933 |   -5.00 1889 |  UIW
1926  Alex Pirog                =  -0.60      178  |   -0.97 2429 |   +0.37 1210 |   -7.57 2094 |  Northern Colo.
1927  Amy Jakpa                 =  -0.60      140  |   -1.06 2498 |   +0.46 1132 |   -8.26 2158 |  UNC Greensboro
1928  Nya Burns                 =  -0.60      256  |   -0.71 2230 |   +0.11 1477 |   -3.47 1761 |  UAB
1929  Johlana Tatum             =  -0.60      153  |   -1.24 2627 |   +0.64  960 |  -16.08 2624 |  Grambling
1930  Mya Wardle                =  -0.61      420  |   -1.20 2597 |   +0.59 1002 |   -2.29 1663 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Fernanda Ovalle           =  -0.61      347  |   -0.22 1753 |   -0.39 1991 |  -10.61 2317 |  Eastern Mich.
1932  Alex Covill               =  -0.61      229  |   -0.15 1694 |   -0.46 2073 |   -6.32 1995 |  Washington St.
1933  Jordyn Dyer               =  -0.61      270  |   -0.30 1835 |   -0.31 1910 |   -7.12 2063 |  Pacific
1934  Kayanna Cox               =  -0.61      219  |   +0.09 1482 |   -0.70 2304 |   -3.92 1795 |  UIW
1935  Keke Butler               =  -0.62      209  |   -0.85 2340 |   +0.23 1358 |   -7.44 2083 |  Fla. Atlantic
1936  Terryauna Griffin         =  -0.62       92  |   -0.75 2256 |   +0.14 1448 |   -4.80 1872 |  UAB
1937  Taliah Lee                =  -0.62      212  |   +0.15 1429 |   -0.77 2365 |  -10.94 2335 |  Lipscomb
1938  Aniya Palmer              =  -0.62      151  |   -1.69 2872 |   +1.07  627 |  -14.13 2521 |  Alabama A&M
1939  Lianna Baxter             =  -0.62      164  |   -0.89 2373 |   +0.27 1313 |   -4.02 1805 |  Oakland
1940  Paris Santacaterina       =  -0.62      162  |   -1.44 2729 |   +0.82  803 |   -8.37 2176 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Monajah Ford              =  -0.62      408  |   -1.59 2811 |   +0.97  708 |   -7.84 2120 |  South Carolina St.
1942  Diamond Hunter            =  -0.62      114  |   -1.24 2626 |   +0.61  978 |  -31.57 3095 |  Southern U.
1943  Grace Nelson              =  -0.63      193  |   -0.90 2374 |   +0.27 1319 |   +4.28 1134 |  Illinois St.
1944  Mahaila Harrison          =  -0.63      329  |   +0.28 1309 |   -0.91 2483 |   -8.04 2134 |  Nevada
1945  Morgan Borgstadt          =  -0.63      236  |   -2.10 3023 |   +1.47  410 |   -5.85 1957 |  UIW
1946  Sofia Vitucci             =  -0.63      307  |   +1.37  573 |   -2.00 3032 |   -6.86 2051 |  Canisius
1947  Keandra Koorits           =  -0.63      197  |   +0.21 1376 |   -0.85 2433 |   +1.20 1379 |  Pepperdine
1948  Lea Vukic                 =  -0.64      232  |   -1.42 2717 |   +0.78  848 |   +2.81 1258 |  Yale
1949  Sophie Lentfer            =  -0.65      231  |   -0.97 2426 |   +0.32 1261 |   -3.40 1751 |  UC Davis
1950  Payton Montgomery         =  -0.65      100  |   -0.35 1892 |   -0.29 1894 |   -7.68 2103 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kodee Williams-Sefo       =  -0.65      157  |   -1.00 2454 |   +0.35 1227 |   -0.30 1488 |  Xavier
1952  Pahlyss Hokianga          =  -0.65      171  |   -0.16 1699 |   -0.49 2106 |   +0.47 1435 |  Portland
1953  Shaena Brew               =  -0.65      323  |   +0.52 1104 |   -1.17 2676 |   -9.87 2277 |  Akron
1954  Yves Cox                  =  -0.65      152  |   -0.27 1807 |   -0.38 1981 |   -9.07 2215 |  N.C. A&T
1955  T'yana Todd               =  -0.66      278  |   +0.26 1321 |   -0.92 2492 |   +1.62 1349 |  Grand Canyon
1956  Karis Finley              =  -0.66      193  |   -1.00 2455 |   +0.35 1234 |   -3.66 1774 |  Drake
1957  Alexica Murphy            =  -0.66      231  |   +0.52 1111 |   -1.17 2678 |   -8.21 2155 |  South Carolina St.
1958  Stephany Goncalves        =  -0.66      221  |   -0.70 2217 |   +0.04 1549 |   -6.50 2015 |  Tarleton St.
1959  Mearah Whitehead          =  -0.66      311  |   +0.40 1195 |   -1.06 2606 |  -11.32 2370 |  Wofford
1960  Jelena Savic              =  -0.66      213  |   -0.92 2386 |   +0.25 1338 |   +3.08 1235 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Da’Nae Jefferson          =  -0.66       93  |   -0.47 2007 |   -0.20 1782 |   -9.07 2214 |  Northern Colo.
1962  Eunicia Salgado           =  -0.66      344  |   +0.15 1436 |   -0.81 2402 |   +3.29 1221 |  Boston College
1963  McKenna Johnson           =  -0.66      102  |   -1.03 2486 |   +0.37 1213 |   -6.61 2029 |  North Dakota St.
1964  Leyocha Marigney          =  -0.67      147  |   -1.09 2523 |   +0.43 1161 |   -4.95 1887 |  Marshall
1965  Maxine Sutisna            =  -0.67      118  |   +0.11 1460 |   -0.78 2370 |   -5.07 1898 |  Cal St. Fullerton
1966  Enjulina Gonzalez         =  -0.67      322  |   +0.55 1086 |   -1.22 2701 |  -15.87 2614 |  Penn St.
1967  Christina Liggio          =  -0.67      159  |   -0.94 2405 |   +0.28 1308 |   -5.64 1943 |  Navy
1968  Mia Gestosani             =  -0.67      337  |   -1.38 2697 |   +0.72  891 |   +3.60 1199 |  NJIT
1969  Grace Koepke              =  -0.67      149  |   -0.99 2447 |   +0.32 1265 |  -11.56 2389 |  American
1970  Carla Viegas              =  -0.67      374  |   +0.26 1329 |   -0.93 2501 |   +3.96 1164 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  NiYonna Asbelle           =  -0.67      351  |   -0.50 2033 |   -0.17 1747 |  -13.63 2494 |  UNC Asheville
1972  Kam'Ren Rhodes            =  -0.68      144  |   +0.22 1373 |   -0.89 2472 |  -11.01 2341 |  Akron
1973  Unique Horton             =  -0.68      242  |   -0.80 2301 |   +0.12 1466 |   -0.76 1532 |  Ga. Southern
1974  Alexis Riggs              =  -0.68      138  |   -0.64 2146 |   -0.04 1637 |   -3.11 1729 |  VCU
1975  Olivia Moore              =  -0.68      194  |   +0.27 1317 |   -0.95 2515 |  -18.97 2744 |  Northern Ariz.
1976  Jermesha Frierson         =  -0.69      313  |   -0.77 2270 |   +0.08 1512 |   -2.22 1655 |  Arkansas St.
1977  Hannah Griffin            =  -0.69      313  |   +0.31 1277 |   -1.00 2563 |   -5.51 1935 |  Holy Cross
1978  Faith Carson              =  -0.69       92  |   -0.46 1998 |   -0.23 1819 |   -5.36 1923 |  UT Arlington
1979  Sierra Carson             =  -0.69      170  |   -1.26 2639 |   +0.57 1027 |   -1.37 1580 |  Dartmouth
1980  Rachel Kaus               =  -0.70      265  |   -0.22 1750 |   -0.48 2093 |   -5.56 1936 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Genevive Wedemeyer        =  -0.70      235  |   -0.38 1929 |   -0.32 1921 |   +4.06 1156 |  Bryant
1982  Ineivi Plata              =  -0.70      209  |   -0.45 1990 |   -0.25 1839 |  -17.71 2693 |  Saint Peter's
1983  Malaya Jones              =  -0.70      352  |   -1.15 2567 |   +0.45 1141 |   -3.46 1759 |  Louisiana
1984  Joya Crawford             =  -0.71      253  |   +0.23 1351 |   -0.94 2507 |   +2.99 1245 |  Cincinnati
1985  Arynn Finley              =  -0.71      206  |   -2.09 3017 |   +1.38  458 |   -0.55 1514 |  Arizona
1986  Jaidyn Elam               =  -0.71      107  |   -0.67 2180 |   -0.04 1632 |   -3.83 1788 |  Arkansas St.
1987  Carol Silva               =  -0.71      273  |   -0.23 1766 |   -0.48 2089 |   -2.55 1680 |  Bowling Green
1988  Kayla Washington          =  -0.71      129  |   +0.59 1056 |   -1.29 2750 |  -12.32 2424 |  Longwood
1989  Sophi Hutchison           =  -0.71      115  |   -1.08 2514 |   +0.37 1208 |   -8.59 2188 |  La Salle
1990  Shelcie LeBlanc           =  -0.71      170  |   -0.38 1925 |   -0.33 1935 |   -1.46 1591 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Danielle Bennett          =  -0.71      148  |   -0.71 2227 |   +0.00 1593 |   -2.79 1702 |  Nicholls
1992  Channing Williams         =  -0.71      211  |   -1.01 2460 |   +0.29 1296 |  -20.95 2830 |  Delaware St.
1993  Aisha Dabo                =  -0.71      144  |   -0.53 2053 |   -0.18 1766 |   -3.34 1744 |  Drexel
1994  Brooklin Dailey           =  -0.71      317  |   -0.76 2259 |   +0.04 1550 |   -3.05 1724 |  Drake
1995  Erica Finney              =  -0.72      188  |   +0.92  829 |   -1.64 2915 |   +0.03 1467 |  LMU (CA)
1996  Finley van Bree           =  -0.72      150  |   -0.39 1947 |   -0.33 1929 |   -0.58 1519 |  Western Caro.
1997  Kenaya Klintman           =  -0.72      329  |   -0.68 2197 |   -0.04 1630 |  -13.23 2478 |  Georgia St.
1998  Trinity Jones             =  -0.72      125  |   +0.35 1240 |   -1.07 2612 |   +0.13 1462 |  Cornell
1999  Leah West                 =  -0.72       99  |   +0.52 1108 |   -1.24 2725 |  -15.31 2585 |  Belmont
2000  Grace Foster              =  -0.72      232  |   -0.29 1826 |   -0.43 2041 |   -0.34 1492 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jocelyn Tate              =  -0.72      222  |   -1.02 2471 |   +0.29 1295 |  -29.77 3069 |  Southern U.
2002  Sydney-James Desroches    =  -0.73      263  |   -1.11 2535 |   +0.38 1201 |   -0.14 1479 |  ETSU
2003  Cristina Sánchez Cerqueir =  -0.73      225  |   -1.54 2789 |   +0.81  812 |  -11.20 2360 |  San Jose St.
2004  Aniya Hubbard             =  -0.73      332  |   -0.30 1832 |   -0.44 2047 |   -8.17 2149 |  Troy
2005  Tessa Towers              =  -0.74      272  |   +0.43 1169 |   -1.17 2670 |   -7.01 2057 |  Ball St.
2006  Kinley Paterson           =  -0.74      170  |   +0.08 1488 |   -0.82 2409 |   -0.84 1539 |  USC Upstate
2007  Erin Sellers              =  -0.74      145  |   -0.39 1939 |   -0.35 1949 |   -4.81 1874 |  Seattle U
2008  Malvina Haziri            =  -0.74      191  |   -0.25 1783 |   -0.49 2103 |   -8.07 2140 |  Washington St.
2009  Victoria Rivera           =  -0.74      212  |   -1.32 2661 |   +0.58 1013 |  -10.96 2336 |  Pacific
2010  Cherish Haywood           =  -0.74      251  |   -1.11 2536 |   +0.37 1209 |   -5.78 1952 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Catherine Gilwee          =  -0.74      315  |   +1.33  601 |   -2.07 3047 |   -1.02 1557 |  Vermont
2012  Ava Marr                  =  -0.75      240  |   -0.15 1691 |   -0.61 2208 |   +8.25  840 |  Fresno St.
2013  Anika Hyland              =  -0.75      148  |   -0.88 2362 |   +0.12 1467 |   -8.81 2200 |  SFA
2014  Angel Wilkinson           =  -0.76      225  |   -1.78 2903 |   +1.02  668 |  -13.20 2476 |  Grambling
2015  Skylar Durley             =  -0.76      219  |   -0.47 2005 |   -0.29 1889 |  -15.94 2618 |  Penn St.
2016  Laura Hauge               =  -0.76      211  |   -0.25 1782 |   -0.51 2121 |   -2.03 1645 |  St. Thomas (MN)
2017  Michaela Hodge            =  -0.76       96  |   -0.29 1817 |   -0.47 2082 |   -6.27 1992 |  Hofstra
2018  Dylan Philip              =  -0.76      127  |   -0.64 2155 |   -0.11 1696 |   -8.26 2159 |  Montana St.
2019  Gabriella Morales         =  -0.76      120  |   -0.27 1805 |   -0.49 2098 |  -10.36 2304 |  Jacksonville St.
2020  Camille Wiley             =  -0.76      118  |   -1.06 2499 |   +0.30 1289 |  -24.18 2943 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Promise Njoku             =  -0.76      139  |   -1.62 2836 |   +0.86  777 |   +3.05 1237 |  UNCW
2022  Leah Crosby               =  -0.76      326  |   -0.84 2333 |   +0.08 1521 |  -11.41 2376 |  FDU
2023  Zeynep Ozel               =  -0.76      350  |   -0.23 1763 |   -0.53 2145 |   -3.88 1791 |  Dartmouth
2024  Liv Yergensen             =  -0.77      207  |   -1.60 2818 |   +0.83  792 |   -6.46 2011 |  Pacific
2025  Sophia Dignadice          =  -0.77       91  |   +0.40 1199 |   -1.17 2671 |  -12.28 2422 |  CSUN
2026  Jamiria Jones             =  -0.77      259  |   -0.95 2406 |   +0.17 1418 |   +0.33 1447 |  Ga. Southern
2027  Maeva Fotsa               =  -0.77      118  |   -0.29 1821 |   -0.48 2094 |   -9.49 2247 |  Robert Morris
2028  Olivia Tredrea            =  -0.77      133  |   -0.29 1818 |   -0.49 2095 |   -6.81 2047 |  North Ala.
2029  Amelia Hobson             =  -0.78      263  |   +0.90  847 |   -1.68 2929 |   -6.07 1977 |  FGCU
2030  Jada Cook                 =  -0.78      190  |   +0.02 1546 |   -0.80 2394 |   -1.17 1567 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Karris Allen              =  -0.78      318  |   +0.25 1337 |   -1.03 2591 |  -14.76 2553 |  Southeast Mo. St.
2032  Sophia Pearl              =  -0.79      329  |   +0.36 1239 |   -1.14 2659 |   +6.81  954 |  Furman
2033  Layla Gold                =  -0.79      215  |   -0.67 2188 |   -0.12 1700 |  -12.04 2410 |  Oakland
2034  Akilah Shelton            =  -0.79      219  |   -1.54 2792 |   +0.75  863 |   -3.16 1734 |  Bethune-Cookman
2035  Grace O'Gara              =  -0.79      346  |   +0.46 1155 |   -1.25 2730 |   +0.43 1440 |  West Ga.
2036  Jade Clack                =  -0.79      248  |   -0.58 2096 |   -0.22 1805 |  +11.79  648 |  Tulsa
2037  Norah Gessert             =  -0.79      205  |   -0.39 1948 |   -0.40 2004 |   -4.54 1849 |  Creighton
2038  Nicole Melious            =  -0.79      382  |   +0.91  840 |   -1.70 2941 |   +2.02 1310 |  Siena
2039  Taylor Derkack            =  -0.81      144  |   +0.08 1484 |   -0.89 2468 |   -4.08 1816 |  Massachusetts
2040  Angelina Pelayo           =  -0.81      148  |   -0.43 1982 |   -0.37 1974 |  -14.52 2540 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Maeve McErlane            =  -0.81      109  |   -0.89 2371 |   +0.08 1520 |   +5.94 1012 |  Colorado
2042  Giselle Grant             =  -0.81      156  |   -1.62 2831 |   +0.81  820 |   -4.67 1861 |  Iona
2043  Avery Cooper              =  -0.81      106  |   -0.11 1656 |   -0.71 2314 |   -8.01 2132 |  Creighton
2044  Tyja Beans                =  -0.82      140  |   +0.21 1378 |   -1.03 2589 |   -9.56 2253 |  Col. of Charleston
2045  Isabella Ragone           =  -0.82      106  |   -0.08 1629 |   -0.74 2339 |  +15.15  519 |  Notre Dame
2046  A'Maya Holton             =  -0.82      205  |   -0.40 1955 |   -0.42 2025 |   -8.46 2180 |  UIW
2047  Millie Perry              =  -0.82      140  |   +0.01 1553 |   -0.83 2421 |   -6.41 2008 |  Rider
2048  Madison Bob               =  -0.82      238  |   +0.25 1341 |   -1.07 2607 |   -0.45 1503 |  George Mason
2049  Otaifo Esenabhalu         =  -0.82      220  |   -0.98 2437 |   +0.17 1429 |   +1.19 1381 |  North Texas
2050  Eva DeChent               =  -0.82      300  |   -0.48 2015 |   -0.35 1947 |   +0.11 1464 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Taylor Smith              =  -0.82      303  |   -0.03 1596 |   -0.79 2379 |   -0.70 1527 |  Gonzaga
2052  Idaysia Mercer            =  -0.83      165  |   -0.30 1833 |   -0.53 2143 |  -10.50 2311 |  Longwood
2053  Alena Fusetti             =  -0.84      231  |   -0.37 1919 |   -0.46 2077 |   -7.60 2095 |  Mercyhurst
2054  Laila Tull                =  -0.84      177  |   -0.94 2400 |   +0.10 1489 |  -17.35 2676 |  Gardner-Webb
2055  Savannah McGowan          =  -0.84      133  |   -0.34 1885 |   -0.50 2109 |   -5.62 1941 |  St. Thomas (MN)
2056  Dahni Suggs               =  -0.84      123  |   -0.81 2307 |   -0.03 1619 |  -16.44 2632 |  Norfolk St.
2057  Anja Djukic               =  -0.84      220  |   -0.57 2090 |   -0.27 1868 |   -4.21 1826 |  Coastal Carolina
2058  Laura Molnárová           =  -0.84      119  |   +0.14 1441 |   -0.98 2543 |  -18.93 2742 |  LIU
2059  Lanaijha Johnson          =  -0.85      180  |   -0.75 2249 |   -0.10 1680 |   -7.85 2122 |  Sam Houston
2060  Drew Alexander            =  -0.85      113  |   -0.20 1743 |   -0.64 2255 |  -12.75 2452 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Destiny Robinson          =  -0.85      159  |   -0.47 2006 |   -0.39 1987 |   -4.21 1827 |  Toledo
2062  Breah Franks              =  -0.86      116  |   -0.60 2112 |   -0.25 1841 |  -11.62 2392 |  Queens (NC)
2063  Reagan Sipla              =  -0.86      292  |   -0.47 2010 |   -0.38 1982 |   -6.18 1984 |  IU Indy
2064  Madyson Elliott           =  -0.86      166  |   -0.00 1563 |   -0.86 2441 |  -10.63 2318 |  Kennesaw St.
2065  Kennedy Moore             =  -0.86      131  |   -0.66 2174 |   -0.20 1780 |  -14.92 2560 |  Montana
2066  Ava Markowski             =  -0.86      265  |   -0.32 1857 |   -0.54 2148 |   -9.37 2239 |  Omaha
2067  Gabby Scott               =  -0.86      121  |   +0.47 1145 |   -1.33 2767 |   -4.26 1829 |  UMBC
2068  Emma Bryant               =  -0.86      118  |   -2.03 3005 |   +1.17  570 |   -4.58 1855 |  Idaho St.
2069  Camiah Muldrow            =  -0.86      115  |   +0.16 1426 |   -1.02 2583 |   -7.25 2070 |  App State
2070  Emilie Beggs              =  -0.86      100  |   +0.38 1226 |   -1.24 2724 |   +0.41 1441 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Clara Koulibaly           =  -0.86      139  |   -0.67 2189 |   -0.19 1774 |   -3.49 1763 |  Wichita St.
2072  Cam Ward                  =  -0.86      240  |   +0.51 1117 |   -1.37 2788 |  -10.68 2325 |  Jacksonville St.
2073  Nia Chima                 =  -0.86      259  |   -1.09 2516 |   +0.22 1370 |   -1.37 1579 |  UMass Lowell
2074  Nevaeh Wingate            =  -0.86      185  |   -2.33 3078 |   +1.46  418 |   -8.34 2171 |  NIU
2075  Nuria Ausaverri           =  -0.87      112  |   -0.26 1797 |   -0.60 2204 |   +1.18 1382 |  Boston College
2076  Zamyra Goode              =  -0.87       96  |   -0.30 1836 |   -0.57 2169 |   -8.08 2142 |  North Ala.
2077  Anna Bassett              =  -0.87      214  |   -1.06 2500 |   +0.19 1403 |   -3.98 1801 |  UC Davis
2078  Rania Curry               =  -0.87      160  |   -0.53 2058 |   -0.34 1942 |   -9.78 2273 |  N.C. A&T
2079  Kennedi Alexander         =  -0.88      264  |   -0.07 1623 |   -0.81 2398 |   -6.34 2002 |  Lamar University
2080  Hayden Hearst             =  -0.88      112  |   +0.25 1335 |   -1.13 2649 |  +10.28  717 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Anaya Karriem             =  -0.88      184  |   -0.80 2303 |   -0.08 1665 |   -9.56 2255 |  N.C. A&T
2082  Micaela Carter            =  -0.88      393  |   +0.31 1282 |   -1.19 2688 |   -9.57 2256 |  Kansas City
2083  Alanna Tatum              =  -0.88      138  |   -0.72 2233 |   -0.16 1739 |   -4.38 1836 |  ETSU
2084  Maria Anais Rodriguez     =  -0.89      219  |   -0.68 2199 |   -0.20 1786 |   -2.68 1692 |  Xavier
2085  LAKIARA ALEXANDER         =  -0.89      302  |   -0.34 1878 |   -0.55 2152 |  -10.46 2307 |  Tennessee St.
2086  Shaine Parker             =  -0.89      195  |   -1.77 2899 |   +0.88  772 |  -18.16 2713 |  Southeastern La.
2087  Brianna Hill              =  -0.89      165  |   -1.14 2550 |   +0.25 1346 |  -24.69 2959 |  Chicago St.
2088  Micah O'Dell              =  -0.89      338  |   -1.53 2785 |   +0.64  959 |   -0.88 1544 |  Mercer
2089  Inieye Oruh               =  -0.89      147  |   -1.21 2611 |   +0.32 1258 |   -6.63 2030 |  Seton Hall
2090  Janna Vogelaar            =  -0.89      281  |   -0.40 1957 |   -0.49 2097 |   -6.04 1971 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jasmine Mckay             =  -0.89      248  |   -0.99 2443 |   +0.10 1502 |   -9.96 2281 |  New Haven
2092  Dani Guedet               =  -0.90      259  |   -0.18 1726 |   -0.72 2323 |  -10.04 2287 |  Valparaiso
2093  Madison Ayers             =  -0.90      266  |   -0.26 1793 |   -0.64 2252 |  -14.99 2567 |  Southeast Mo. St.
2094  Kendal Brueggen           =  -0.90      196  |   -0.48 2017 |   -0.42 2032 |   +0.28 1449 |  Missouri St.
2095  Mame Kane                 =  -0.90      141  |   -1.03 2479 |   +0.13 1458 |  -30.23 3078 |  Texas Southern
2096  Mia Davis                 =  -0.90      243  |   -0.16 1702 |   -0.75 2347 |   -6.73 2039 |  Old Dominion
2097  Breaunna Ward             =  -0.91      141  |   -1.14 2551 |   +0.23 1359 |   -4.30 1831 |  FIU
2098  Mallory McQuietor         =  -0.91      268  |   -0.11 1660 |   -0.80 2388 |  -13.34 2483 |  Denver
2099  Zyriah Price              =  -0.91      137  |   -0.44 1986 |   -0.47 2080 |   -8.81 2201 |  Hawaii
2100  Teyahna Bond              =  -0.92      155  |   +0.01 1555 |   -0.92 2495 |  -12.43 2430 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Ari Turla                 =  -0.92      101  |   +0.04 1526 |   -0.96 2527 |  -11.10 2352 |  FGCU
2102  Celaine Ricco             =  -0.92      127  |   -1.02 2472 |   +0.10 1493 |   +8.58  820 |  Syracuse
2103  Mariah Knight             =  -0.92      178  |   -0.80 2305 |   -0.12 1703 |  -19.01 2749 |  Georgia St.
2104  Sira Diarra               =  -0.92      103  |   -0.98 2436 |   +0.06 1535 |   -6.02 1969 |  Robert Morris
2105  Brooke Murrell            =  -0.93      269  |   -0.94 2404 |   +0.02 1578 |  -14.35 2530 |  Denver
2106  Aiyanna Culver            =  -0.93      114  |   -0.05 1608 |   -0.88 2463 |   -8.36 2174 |  ULM
2107  April Edwards             =  -0.93      208  |   -0.38 1932 |   -0.55 2151 |   -4.51 1848 |  Howard
2108  JoJo Nworie               =  -0.93      218  |   -0.69 2207 |   -0.24 1834 |  -11.66 2393 |  Pacific
2109  Kamryn Kitchen            =  -0.93      285  |   +0.18 1399 |   -1.12 2636 |   -1.43 1586 |  Coastal Carolina
2110  Audrey Shields            =  -0.93      146  |   -0.52 2043 |   -0.41 2019 |   -8.06 2139 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Hope Counts               =  -0.93      231  |   +0.05 1516 |   -0.99 2552 |  -12.12 2416 |  Lipscomb
2112  Brooklyn Vaughn           =  -0.94      319  |   +0.08 1485 |   -1.02 2581 |   -8.65 2193 |  Loyola Chicago
2113  Isobel Bunyan             =  -0.94      103  |   -1.03 2483 |   +0.10 1497 |   -8.17 2150 |  Montana St.
2114  Lucy Aherne               =  -0.94      133  |   -0.56 2082 |   -0.38 1978 |  -14.38 2531 |  Saint Mary's (CA)
2115  Ashlynn Chlarson          =  -0.94      146  |   -0.65 2168 |   -0.29 1881 |   -0.78 1534 |  Grand Canyon
2116  Colleen Besachio          =  -0.94      152  |   -0.71 2224 |   -0.23 1817 |   -7.20 2068 |  Rider
2117  Maddie Fitzpatrick        =  -0.94      383  |   -0.67 2184 |   -0.27 1869 |   -8.60 2190 |  Maine
2118  Alex Brown                =  -0.94      137  |   -1.17 2585 |   +0.23 1357 |   -1.03 1558 |  Stony Brook
2119  Chloe Parker              =  -0.94      144  |   -0.39 1945 |   -0.55 2156 |   -3.45 1758 |  Air Force
2120  Amiyah Donaldson          =  -0.95      131  |   -1.61 2824 |   +0.66  944 |   -8.19 2152 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Parris Parham             =  -0.95      303  |   -1.15 2566 |   +0.20 1394 |   +0.19 1455 |  West Ga.
2122  Addison Godby             =  -0.95      232  |   -1.73 2884 |   +0.78  850 |  -15.04 2571 |  Stetson
2123  Nika Lokica               =  -0.95      365  |   +0.66 1012 |   -1.61 2898 |   -1.41 1585 |  Purdue Fort Wayne
2124  Sa'lah Hemingway          =  -0.95      256  |   -0.22 1751 |   -0.74 2335 |   -5.51 1934 |  Howard
2125  Jayla Williams            =  -0.95      149  |   -1.65 2853 |   +0.70  905 |   -7.69 2105 |  Creighton
2126  Lucia Sotelo Miguez       =  -0.96      106  |   -1.16 2573 |   +0.20 1391 |   -5.60 1938 |  VCU
2127  Eve Blagrove              =  -0.96      205  |   -0.30 1830 |   -0.66 2273 |  -12.73 2451 |  San Jose St.
2128  Saniya Jackson            =  -0.96      298  |   +0.86  867 |   -1.82 2988 |  -10.16 2293 |  Troy
2129  Carly Sweazie             =  -0.96      119  |   -0.53 2054 |   -0.43 2044 |   -2.85 1706 |  NJIT
2130  Marley Long               =  -0.97      166  |   -0.56 2084 |   -0.40 2010 |   -4.59 1856 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Evangelia Paulk           =  -0.97      122  |   +0.30 1290 |   -1.26 2734 |   +6.53  969 |  Iowa St.
2132  Brooklyn Fely             =  -0.97      296  |   -0.15 1696 |   -0.82 2408 |   -3.37 1748 |  Southern Utah
2133  Ella Kreuzer              =  -0.97      228  |   -0.07 1626 |   -0.90 2475 |   -5.40 1926 |  Bucknell
2134  Kailah Correa             =  -0.97      131  |   -0.72 2231 |   -0.25 1842 |   -1.50 1598 |  Monmouth
2135  Anilys Rolon              =  -0.97      230  |   -0.64 2143 |   -0.34 1938 |   -6.79 2046 |  Col. of Charleston
2136  Rory Conboy               =  -0.97      112  |   -0.68 2201 |   -0.29 1884 |  -12.93 2460 |  SIUE
2137  Alena Cofield             =  -0.97      139  |   -0.27 1801 |   -0.71 2313 |   -7.28 2072 |  Rider
2138  Na-kyah Williams          =  -0.97      239  |   -1.16 2577 |   +0.19 1404 |  -11.08 2350 |  Central Conn. St.
2139  Ema Karim                 =  -0.98      240  |   -0.34 1884 |   -0.64 2248 |   -2.76 1698 |  Hofstra
2140  Jovana Spasovski          =  -0.98      179  |   -0.92 2385 |   -0.06 1651 |   -9.25 2226 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Sydne Tolbert             =  -0.98      311  |   -0.23 1764 |   -0.75 2349 |   -0.79 1535 |  West Ga.
2142  Peyton Hoblock            =  -0.98      187  |   -1.01 2463 |   +0.03 1561 |   -5.34 1920 |  Dartmouth
2143  Osadebamwen Igbinedion Om =  -0.98      216  |   -1.28 2646 |   +0.30 1290 |  -11.04 2343 |  Valparaiso
2144  Jasmine Jordan            =  -0.98      104  |   +0.01 1552 |   -0.99 2559 |   -8.07 2141 |  Arkansas St.
2145  Teriyah McFadden          =  -0.99      287  |   -1.84 2944 |   +0.85  782 |  -12.05 2413 |  LIU
2146  Keshia Vitalicio          =  -0.99      113  |   -0.41 1965 |   -0.58 2183 |   -7.21 2069 |  Lehigh
2147  Va'Nyah Otey              =  -1.00      205  |   -0.59 2107 |   -0.40 2005 |  -12.62 2445 |  Central Conn. St.
2148  Hannah Coons              =  -1.00      184  |   +0.55 1082 |   -1.55 2871 |  -16.52 2636 |  Oral Roberts
2149  Klea Kaci                 =  -1.00      151  |   -0.55 2077 |   -0.44 2053 |   -2.26 1660 |  Wichita St.
2150  Sravya Janapati           =  -1.00      154  |   -0.35 1903 |   -0.65 2259 |   -7.35 2077 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Taylor Barner             =  -1.00      200  |   -0.32 1866 |   -0.68 2284 |   -6.42 2009 |  Providence
2152  Alanna Neale              =  -1.00      317  |   +0.34 1254 |   -1.34 2772 |   -0.71 1529 |  Seattle U
2153  Grace O'Sullivan          =  -1.01      318  |   +0.36 1238 |   -1.36 2785 |   +1.63 1348 |  Princeton
2154  Naomi Wilson              =  -1.01       95  |   -2.01 2999 |   +1.00  684 |  -25.85 2989 |  Merrimack
2155  Tiarna Chambers-Desmond   =  -1.01      142  |   -1.10 2531 |   +0.10 1496 |   -6.29 1994 |  UNC Greensboro
2156  Kelian Cedano             =  -1.01      235  |   -0.32 1852 |   -0.69 2296 |   -4.62 1858 |  Hofstra
2157  Alanah Pooler             =  -1.01      223  |   -0.73 2236 |   -0.28 1878 |  -11.16 2357 |  Alabama St.
2158  Kira-May Filemu           =  -1.01      217  |   -0.61 2115 |   -0.41 2012 |   -6.70 2034 |  CSUN
2159  Nadia Bernard             =  -1.01      155  |   -0.81 2306 |   -0.21 1793 |   -7.75 2111 |  CSUN
2160  Fantasia James            =  -1.01      197  |   -1.13 2548 |   +0.12 1470 |   -5.02 1891 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Esther Kursite            =  -1.01      216  |   -1.03 2480 |   +0.02 1579 |  -14.51 2539 |  South Alabama
2162  Mariyah Brown             =  -1.02      120  |   -0.14 1679 |   -0.88 2459 |  -17.05 2661 |  Jacksonville
2163  Karis Thomas              =  -1.02      258  |   -0.16 1701 |   -0.86 2446 |   -2.00 1640 |  Purdue Fort Wayne
2164  Taylor Ross               =  -1.02      179  |   +0.54 1100 |   -1.56 2879 |   -8.92 2206 |  UTSA
2165  Da'Brya Clark             =  -1.03      216  |   -1.03 2482 |   +0.00 1590 |   -2.67 1690 |  Charlotte
2166  Rose Azmoudeh             =  -1.03      275  |   -0.32 1850 |   -0.71 2320 |   -7.14 2064 |  Boston U.
2167  Frances Anyakudo          =  -1.03       98  |   -0.79 2295 |   -0.24 1828 |  -30.69 3081 |  Alcorn
2168  Elauni Bennett            =  -1.04      302  |   +0.31 1285 |   -1.34 2774 |  -11.12 2354 |  Kansas City
2169  Ally Pape                 =  -1.04      156  |   -1.18 2593 |   +0.15 1444 |   -8.46 2179 |  Cornell
2170  Trinity Vance             =  -1.04      271  |   +0.39 1214 |   -1.43 2814 |   -6.33 1999 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Ava Gugliuzza             =  -1.04      305  |   -0.22 1749 |   -0.83 2419 |   -8.08 2143 |  SIUE
2172  Nina Horvath              =  -1.04      140  |   -1.09 2521 |   +0.05 1544 |   -8.81 2199 |  East Texas A&M
2173  Ruth Banjoko              =  -1.04      195  |   +0.04 1530 |   -1.09 2623 |  -18.91 2737 |  Ark.-Pine Bluff
2174  Grecia Ferrer Leal        =  -1.04      345  |   -2.31 3076 |   +1.27  517 |   -1.00 1555 |  FIU
2175  Jalyn Brown               =  -1.04      253  |   +0.54 1096 |   -1.58 2891 |   -2.60 1683 |  UT Arlington
2176  Kali Fortson              =  -1.05       95  |   -2.35 3088 |   +1.30  502 |   -9.27 2230 |  Bradley
2177  Dagny Slomack             =  -1.05      181  |   -0.38 1931 |   -0.67 2279 |   +2.77 1264 |  UMBC
2178  Sanyiah Littlejohn        =  -1.05      141  |   -0.35 1891 |   -0.70 2308 |  -11.27 2364 |  Delaware
2179  Jada Mills                =  -1.05      137  |   -0.92 2389 |   -0.13 1722 |  -19.27 2758 |  Saint Peter's
2180  Elizabeth Johnson         =  -1.06      185  |   -1.39 2700 |   +0.33 1252 |  -15.05 2572 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Tea Cleante               =  -1.06      187  |   -1.61 2825 |   +0.55 1051 |   +6.87  949 |  Kansas St.
2182  Ify Nwaobi                =  -1.06      218  |   -1.10 2525 |   +0.04 1556 |   -8.32 2168 |  Liberty
2183  Clarke Jackson            =  -1.06      270  |   -0.45 1996 |   -0.61 2211 |   -6.02 1968 |  Cornell
2184  Lauren Wright             =  -1.06      185  |   -0.82 2317 |   -0.24 1833 |   -9.66 2262 |  American
2185  Tatiana Collazo           =  -1.07      178  |   -1.54 2790 |   +0.47 1118 |   -5.48 1930 |  UTEP
2186  Ella Mahaffey             =  -1.07      221  |   -0.17 1722 |   -0.90 2473 |  -10.00 2283 |  Colgate
2187  Maria Mejia               =  -1.07      121  |   -0.99 2439 |   -0.09 1670 |  -17.02 2658 |  UC Riverside
2188  Kennedy Herrig            =  -1.07      137  |   -0.11 1655 |   -0.96 2529 |  -12.89 2459 |  Western Ill.
2189  Kali Barrett              =  -1.07       97  |   -1.46 2739 |   +0.38 1200 |   -1.49 1596 |  Cincinnati
2190  Shanaii Gamble            =  -1.08      292  |   -0.68 2196 |   -0.39 1996 |  -19.70 2780 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lilah Turnbull            =  -1.08      208  |   -1.97 2980 |   +0.89  762 |  -22.11 2881 |  Central Mich.
2192  Kourtney Grossman         =  -1.08      249  |   -0.39 1940 |   -0.69 2292 |   +3.11 1233 |  Eastern Wash.
2193  Anna Becker               =  -1.08      343  |   -1.08 2513 |   +0.00 1591 |   -3.98 1800 |  Drake
2194  Kylie Marshall            =  -1.08      180  |   -1.39 2703 |   +0.31 1273 |   +4.96 1081 |  Southern Miss.
2195  Mya Skoff                 =  -1.08      383  |   -0.00 1567 |   -1.08 2618 |   -7.64 2100 |  Omaha
2196  Jaida Redwine             =  -1.08      286  |   -1.57 2802 |   +0.48 1108 |  -13.82 2505 |  South Alabama
2197  Madison Hall              =  -1.09       91  |   -0.05 1613 |   -1.04 2596 |   -9.18 2224 |  Vermont
2198  Helena Keane              =  -1.09      142  |   -1.07 2506 |   -0.02 1604 |   -0.20 1483 |  Yale
2199  Jasmine Fearne            =  -1.09      150  |   +0.29 1296 |   -1.38 2790 |  -10.97 2338 |  Wright St.
2200  Amaya Harris              =  -1.09      283  |   -0.40 1952 |   -0.69 2293 |  -18.48 2723 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Molly Mescall             =  -1.09      157  |   -1.78 2905 |   +0.69  914 |   -9.16 2221 |  Canisius
2202  Cameron McNamara          =  -1.09      277  |   -0.64 2149 |   -0.45 2063 |   +4.28 1135 |  Bryant
2203  Chloe Chard Peloquin      =  -1.09      142  |   -0.65 2166 |   -0.44 2050 |  -19.85 2787 |  UT Martin
2204  Cristina Jones            =  -1.09      354  |   +0.24 1342 |   -1.34 2770 |   -0.13 1478 |  Seattle U
2205  Fabiana Poindujour        =  -1.09      268  |   -0.55 2074 |   -0.54 2149 |   -8.32 2167 |  LIU
2206  KP Parr                   =  -1.09       99  |   -0.35 1894 |   -0.74 2341 |  -31.34 3090 |  Northwestern St.
2207  Aaryn Battle              =  -1.09      249  |   -1.59 2816 |   +0.50 1094 |   -8.44 2178 |  Hampton
2208  Ni'Rah Clark              =  -1.10      168  |   -0.70 2211 |   -0.40 2003 |  -11.10 2351 |  Eastern Mich.
2209  Reese Downey              =  -1.10      362  |   -1.59 2814 |   +0.49 1098 |  -11.33 2371 |  FDU
2210  Lexi Primus               =  -1.10      285  |   -0.03 1597 |   -1.07 2608 |  -12.76 2454 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Zhen Verburgt             =  -1.10      261  |   -0.89 2369 |   -0.22 1800 |   -8.71 2195 |  Ball St.
2212  Braylee Winfrey           =  -1.10      261  |   -0.34 1888 |   -0.76 2361 |   -8.30 2166 |  SFA
2213  Nikola Zdenkova           =  -1.11      111  |   -0.29 1828 |   -0.81 2404 |  -19.35 2771 |  Saint Peter's
2214  Monica Williams           =  -1.11      199  |   -2.09 3020 |   +0.99  694 |   -6.64 2032 |  Ohio
2215  Isa Grant                 =  -1.11      128  |   +0.56 1071 |   -1.67 2925 |  -11.24 2362 |  Navy
2216  Ayianna Johnson           =  -1.11      157  |   -0.24 1778 |   -0.87 2452 |   +4.69 1099 |  Arkansas
2217  Milee Smith               =  -1.11      165  |   -0.28 1815 |   -0.83 2424 |   +2.90 1251 |  Dayton
2218  Ali'a Matavao             =  -1.11      121  |   -1.51 2777 |   +0.40 1187 |   -4.25 1828 |  LMU (CA)
2219  Sophia LeGoullon          =  -1.12       96  |   -0.88 2365 |   -0.24 1825 |   -7.67 2101 |  William & Mary
2220  Faith Walker              =  -1.12      188  |   -0.32 1849 |   -0.80 2391 |   -8.49 2181 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Aubrey Cook               =  -1.12      106  |   -1.53 2780 |   +0.41 1181 |  -18.06 2708 |  Utah Tech
2222  Faith Acker               =  -1.12      160  |   -0.13 1673 |   -0.98 2547 |   -9.30 2233 |  SFA
2223  Maddie Heiss              =  -1.12      314  |   +0.08 1487 |   -1.20 2696 |  -13.11 2472 |  Wofford
2224  Mackenzie Blackford       =  -1.12      290  |   -0.43 1978 |   -0.69 2294 |   -5.21 1905 |  Robert Morris
2225  Savannah Robinson-Holmes  =  -1.12      184  |   -1.40 2706 |   +0.28 1304 |   -6.04 1972 |  UNC Greensboro
2226  Rissi Smith               =  -1.12      101  |   -0.00 1564 |   -1.12 2640 |  -21.74 2868 |  Stonehill
2227  Jasmine Davis             =  -1.13      261  |   -0.50 2028 |   -0.63 2237 |  -18.20 2715 |  Ark.-Pine Bluff
2228  Delaney Arredondo         =  -1.13      145  |   -1.16 2575 |   +0.03 1560 |  -10.31 2302 |  Nevada
2229  Olivia Shaughnessy        =  -1.13      165  |   -2.13 3033 |   +1.01  681 |   -6.50 2016 |  Loyola Maryland
2230  Ryann Jennings            =  -1.13      307  |   +0.11 1459 |   -1.24 2729 |   -7.28 2073 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Maddison Krug             =  -1.13      116  |   -1.48 2753 |   +0.35 1233 |  -10.53 2313 |  Lafayette
2232  Amijah Price              =  -1.13      270  |   +0.18 1401 |   -1.32 2761 |   -6.60 2025 |  Louisiana
2233  London Harvey             =  -1.14      177  |   -1.73 2883 |   +0.59 1000 |  -11.06 2345 |  Longwood
2234  Mildred Dibua             =  -1.14      294  |   -1.23 2619 |   +0.09 1507 |   -2.88 1710 |  East Carolina
2235  Jalei Pillow              =  -1.14      260  |   +0.92  832 |   -2.06 3046 |   -8.28 2163 |  FGCU
2236  Asia Patin                =  -1.14      101  |   -1.54 2787 |   +0.39 1194 |   -4.86 1879 |  Coastal Carolina
2237  Rylie Whitehair           =  -1.15      147  |   +0.09 1475 |   -1.24 2722 |  -17.72 2695 |  UTRGV
2238  Justus Fitzgerald         =  -1.15      124  |   -1.25 2633 |   +0.10 1488 |   -9.29 2231 |  Hampton
2239  Samari Bankhead           =  -1.15      236  |   +1.28  629 |   -2.42 3118 |   -7.81 2116 |  Seton Hall
2240  Shaneka Campbell          =  -1.15      100  |   +0.34 1251 |   -1.49 2843 |   -1.55 1607 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Dunja Zecevic             =  -1.15       94  |   -0.67 2187 |   -0.48 2091 |   -3.00 1719 |  Duquesne
2242  Jayda Queeley             =  -1.15      104  |   -0.73 2234 |   -0.42 2035 |   -2.58 1682 |  San Francisco
2243  Bria Watkins              =  -1.15      277  |   -0.83 2326 |   -0.32 1926 |   -1.86 1633 |  Drexel
2244  Skyler Walker             =  -1.15      152  |   -1.42 2719 |   +0.26 1321 |  -21.56 2858 |  Stonehill
2245  Molly O'Riordan           =  -1.15      270  |   -0.75 2248 |   -0.41 2018 |   -1.09 1562 |  Dayton
2246  Tyler Edwards             =  -1.16      202  |   -0.66 2177 |   -0.50 2107 |   -7.05 2059 |  Loyola Maryland
2247  Lexi Sepulveda            =  -1.16      186  |   -0.45 1994 |   -0.70 2311 |  -14.68 2550 |  Southern Ind.
2248  Jordanna Schrecker        =  -1.16      254  |   -1.66 2855 |   +0.50 1096 |   -9.69 2266 |  Sacred Heart
2249  Makiah Asidanya           =  -1.16      133  |   -1.14 2553 |   -0.02 1605 |   -4.06 1811 |  UC Irvine
2250  Rhianna Battles           =  -1.17      143  |   -1.10 2524 |   -0.07 1660 |  -15.46 2593 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ella Corry                =  -1.17      306  |   +0.16 1425 |   -1.33 2766 |   -8.93 2208 |  Buffalo
2252  Zanai Barnett-Gay         =  -1.17      333  |   -0.38 1933 |   -0.79 2373 |   -5.96 1967 |  Navy
2253  Christa Ramos             =  -1.17      100  |   -0.77 2275 |   -0.40 2001 |  -17.57 2689 |  Central Conn. St.
2254  Kaylani Polk              =  -1.18      195  |   -0.36 1909 |   -0.81 2405 |  -15.99 2620 |  UC Riverside
2255  Olivia Grgicevich Lassey  =  -1.18      279  |   -0.43 1981 |   -0.75 2348 |   -6.07 1975 |  Manhattan
2256  Talia Kemp                =  -1.18      289  |   -0.82 2310 |   -0.37 1967 |  -16.22 2627 |  Little Rock
2257  Kasey Bretones            =  -1.18      306  |   +0.01 1556 |   -1.19 2685 |   -6.23 1987 |  Marist
2258  Madison Carlton           =  -1.18      200  |   -0.17 1714 |   -1.02 2576 |   +2.22 1292 |  Houston
2259  Jailah Pelly              =  -1.19      274  |   -0.01 1571 |   -1.18 2680 |  -16.86 2652 |  Ark.-Pine Bluff
2260  Viktoria Ranisavljevic    =  -1.19      232  |   -0.77 2269 |   -0.42 2028 |   -5.46 1929 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  MD Ntambue                =  -1.19      357  |   -1.01 2465 |   -0.18 1750 |   -9.78 2274 |  Loyola Chicago
2262  Evelini Smith             =  -1.19      166  |   +0.61 1034 |   -1.80 2978 |   -2.66 1688 |  Oregon St.
2263  Tracey Bershers           =  -1.19      206  |   +0.04 1528 |   -1.24 2720 |  -11.28 2366 |  Kennesaw St.
2264  Isis Johnson-Musah        =  -1.20      201  |   -1.33 2667 |   +0.13 1452 |   -4.05 1808 |  Charlotte
2265  Chania Price              =  -1.20      265  |   -0.69 2204 |   -0.51 2126 |   +0.51 1429 |  North Texas
2266  Tiana Thompson            =  -1.20      263  |   -0.48 2019 |   -0.72 2322 |   -9.51 2250 |  La Salle
2267  Jarahle Daniels           =  -1.20      256  |   -1.37 2690 |   +0.17 1419 |   -1.94 1636 |  Bethune-Cookman
2268  Josefine Enander          =  -1.20      229  |   -0.75 2253 |   -0.45 2058 |   -8.53 2185 |  McNeese
2269  Amber Scalia              =  -1.20      211  |   -0.97 2432 |   -0.23 1816 |   +5.01 1076 |  Miami (OH)
2270  Carys Roy                 =  -1.21      179  |   -0.33 1872 |   -0.88 2457 |  -17.14 2669 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Asianae Nicholson         =  -1.21      189  |   -0.98 2438 |   -0.22 1812 |  -24.99 2965 |  Alabama A&M
2272  Raven Sims                =  -1.21      232  |   +1.12  701 |   -2.34 3098 |  -13.43 2488 |  UT Martin
2273  Ryiah Wilson              =  -1.21      157  |   -1.63 2842 |   +0.42 1165 |  -11.89 2403 |  Winthrop
2274  Lisa Thompson             =  -1.21      212  |   -0.41 1964 |   -0.80 2387 |  -16.53 2637 |  Utah St.
2275  Kristian Hieskill         =  -1.22      142  |   -0.52 2041 |   -0.70 2300 |  -13.07 2470 |  Tarleton St.
2276  Alli Carlson              =  -1.22      235  |   -2.24 3059 |   +1.03  659 |   -6.60 2028 |  Western Mich.
2277  Jenna Hopp                =  -1.22      162  |   -1.17 2581 |   -0.05 1640 |   -2.54 1679 |  South Dakota
2278  Kaylen Reed               =  -1.22      358  |   -0.05 1614 |   -1.17 2672 |   -8.52 2184 |  Western Ill.
2279  Linda Amaning             =  -1.22      155  |   -1.02 2477 |   -0.20 1781 |   -9.72 2268 |  Central Ark.
2280  Danielle Cameron          =  -1.22      272  |   -0.54 2067 |   -0.68 2288 |   -4.92 1885 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Taryn Bond                =  -1.23      149  |   -1.23 2621 |   +0.01 1585 |  -12.37 2426 |  Hawaii
2282  Lexi Blue                 =  -1.23      289  |   -0.52 2042 |   -0.70 2310 |   +1.24 1370 |  Northwestern
2283  Alyssa Bartlett           =  -1.23      182  |   -1.17 2583 |   -0.06 1648 |   -3.83 1789 |  South Dakota
2284  Ugne Sirtautaite          =  -1.23      231  |   -1.21 2607 |   -0.02 1612 |   -3.26 1739 |  Fordham
2285  Savanna Jones             =  -1.23      165  |   -0.73 2238 |   -0.50 2114 |   -3.73 1783 |  Seton Hall
2286  MG Talle                  =  -1.24      280  |   -0.92 2387 |   -0.32 1920 |   +0.90 1404 |  Dayton
2287  Tabi Clark                =  -1.24      166  |   -1.66 2858 |   +0.42 1166 |   -5.22 1907 |  Utah Valley
2288  Tatum Brown               =  -1.24      223  |   -0.00 1569 |   -1.23 2719 |   -9.16 2220 |  Jacksonville
2289  Milly Sharp               =  -1.24      150  |   -0.36 1908 |   -0.88 2458 |   -2.67 1691 |  Boise St.
2290  Norah Moo                 =  -1.24      289  |   -0.52 2040 |   -0.73 2330 |   -6.32 1996 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Tess Wiczek               =  -1.25      245  |   +0.16 1424 |   -1.41 2802 |  -12.45 2431 |  Lipscomb
2292  Dylan Swindle             =  -1.25      291  |   +0.46 1150 |   -1.72 2943 |   -6.06 1974 |  Cal St. Fullerton
2293  Rachael Chilicki          =  -1.26      189  |   -0.17 1712 |   -1.09 2626 |  -24.11 2941 |  Mount St. Mary's
2294  Shyla Montgomery          =  -1.26      366  |   -1.14 2554 |   -0.12 1701 |   -4.91 1884 |  UAlbany
2295  Presly Samz               =  -1.26      172  |   -0.82 2311 |   -0.44 2051 |  -15.10 2573 |  Lipscomb
2296  Juju Leroux               =  -1.26      273  |   -1.00 2451 |   -0.26 1851 |   -8.91 2203 |  Fla. Atlantic
2297  Ellie Taylor              =  -1.26      170  |   -0.12 1667 |   -1.14 2653 |  -15.55 2595 |  Utah Tech
2298  Mani Piljevic             =  -1.26      244  |   -0.46 1999 |   -0.81 2397 |   -8.20 2154 |  Fla. Atlantic
2299  Maddie Rice               =  -1.27      272  |   -0.04 1605 |   -1.22 2710 |   -0.60 1521 |  UMass Lowell
2300  Kimora Hughes             =  -1.27      212  |   -2.13 3032 |   +0.86  779 |   -9.73 2270 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Kyara Champagne           =  -1.27      188  |   -0.09 1642 |   -1.18 2683 |  -25.71 2982 |  Chicago St.
2302  Halle Dolliver            =  -1.27      349  |   -0.05 1616 |   -1.22 2705 |   -9.80 2275 |  Omaha
2303  Madison Davis             =  -1.27      307  |   -0.13 1668 |   -1.15 2661 |   -7.76 2113 |  Western Ill.
2304  Gracyn Gilliard           =  -1.28      125  |   -0.97 2427 |   -0.31 1908 |  -18.54 2725 |  Stanford
2305  Amanda Ajobiewe           =  -1.28      281  |   -0.71 2223 |   -0.57 2175 |   +1.93 1312 |  Georgetown
2306  Destiny Macharia          =  -1.28      116  |   -0.58 2101 |   -0.70 2309 |   +7.15  917 |  Butler
2307  Elana Weisman             =  -1.28      298  |   -0.60 2109 |   -0.69 2290 |   -5.12 1901 |  Bucknell
2308  Jayda Holiman             =  -1.29       97  |   -0.76 2265 |   -0.53 2138 |  -14.08 2516 |  East Carolina
2309  Emerald Parker            =  -1.29      300  |   -1.16 2570 |   -0.13 1723 |   +3.63 1197 |  Texas A&M
2310  Diana Szakolczi           =  -1.29      249  |   -0.68 2195 |   -0.61 2214 |  -19.29 2760 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  MORGAN.COCHRAN            =  -1.29      174  |   -1.97 2984 |   +0.68  930 |  -14.17 2524 |  South Carolina St.
2312  Jana Falsdottir           =  -1.29      285  |   -0.73 2237 |   -0.56 2162 |   -6.45 2010 |  Cal St. Fullerton
2313  Ashley Garner             =  -1.30      238  |   -1.11 2538 |   -0.18 1763 |   -5.03 1894 |  UAB
2314  Alejandra Rioja           =  -1.30      146  |   +0.32 1273 |   -1.61 2899 |  -22.83 2914 |  Niagara
2315  Madison Williams          =  -1.30      158  |   -0.03 1595 |   -1.26 2736 |   -8.75 2196 |  UIW
2316  Genesis Harris            =  -1.30      204  |   -1.91 2967 |   +0.62  976 |  -13.76 2500 |  Tennessee St.
2317  Ari Mason                 =  -1.30      167  |   -0.17 1725 |   -1.12 2642 |  -19.98 2796 |  LSU New Orleans
2318  Tyana Walker              =  -1.30      300  |   -0.70 2210 |   -0.60 2205 |   +2.26 1290 |  Elon
2319  Takeira Ramey             =  -1.30      172  |   -1.55 2793 |   +0.25 1348 |  -10.06 2288 |  Loyola Maryland
2320  Riley Stack               =  -1.30      262  |   +0.93  825 |   -2.23 3084 |   -8.40 2177 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Allison Clarke            =  -1.30      289  |   +0.59 1057 |   -1.89 3009 |   +1.36 1361 |  LMU (CA)
2322  Payton Dulin              =  -1.30      195  |   -0.30 1831 |   -1.00 2567 |  -12.61 2443 |  Quinnipiac
2323  Jessica Wangolo           =  -1.30      142  |   -0.45 1989 |   -0.86 2443 |  -19.96 2793 |  Le Moyne
2324  Azalia Hoover             =  -1.30      103  |   -0.55 2071 |   -0.76 2358 |  -24.49 2950 |  Grambling
2325  Zoey Rixter               =  -1.31      200  |   -1.18 2587 |   -0.13 1717 |   -9.27 2229 |  Hampton
2326  Lexi Carnegie             =  -1.31      166  |   -0.71 2219 |   -0.60 2206 |   -1.70 1624 |  Monmouth
2327  Emmanuelle Kaldjob        =  -1.31      169  |   -0.80 2300 |   -0.51 2127 |  -23.50 2928 |  Chicago St.
2328  Molly Driscoll            =  -1.31      258  |   -0.31 1843 |   -1.00 2561 |  -10.44 2305 |  American
2329  Allie Roden               =  -1.31       92  |   -0.24 1769 |   -1.08 2614 |   +0.78 1409 |  Colorado St.
2330  Erin Rodgers              =  -1.32      209  |   -0.78 2284 |   -0.54 2147 |   -9.36 2237 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kaylyn Lelie              =  -1.32      137  |   -1.01 2468 |   -0.30 1898 |  -25.85 2988 |  Bellarmine
2332  Autumn Simon              =  -1.32      133  |   -1.68 2868 |   +0.37 1215 |  -25.39 2976 |  Delaware St.
2333  Torri James               =  -1.32      231  |   +0.11 1465 |   -1.43 2813 |   -4.50 1845 |  Western Ky.
2334  Maraja Pass               =  -1.32      190  |   -0.19 1730 |   -1.13 2647 |  -11.71 2398 |  N.C. A&T
2335  Maddie Moody              =  -1.32      211  |   +0.32 1268 |   -1.64 2913 |   -4.57 1852 |  Marshall
2336  Raimi McCrary             =  -1.32      101  |   +0.17 1415 |   -1.49 2844 |   +0.01 1469 |  Abilene Christian
2337  Erica Hall                =  -1.32      281  |   +0.23 1353 |   -1.56 2877 |  -10.65 2320 |  Mercyhurst
2338  Niylia Wilkins            =  -1.32      172  |   -0.63 2135 |   -0.70 2301 |  -18.92 2740 |  Norfolk St.
2339  Callie Levin              =  -1.33      294  |   +0.72  961 |   -2.05 3042 |  -16.75 2645 |  UNI
2340  Kyaija Stewart            =  -1.33      140  |   -1.10 2526 |   -0.23 1818 |  -18.09 2709 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Nina Klep                 =  -1.33       98  |   -0.70 2218 |   -0.63 2240 |  -16.76 2647 |  Saint Mary's (CA)
2342  Kiyah Lewis               =  -1.34      118  |   -0.82 2320 |   -0.51 2129 |   -3.03 1721 |  Ga. Southern
2343  Emma Heaney               =  -1.34      129  |   -1.38 2698 |   +0.05 1546 |  -10.17 2294 |  Lafayette
2344  Khloe Miller              =  -1.34      163  |   -0.55 2072 |   -0.79 2380 |   -5.94 1966 |  Temple
2345  Mya Hamilton              =  -1.34      178  |   -0.64 2153 |   -0.70 2305 |   -9.57 2257 |  Winthrop
2346  Ta'Niyah Davis            =  -1.35      121  |   +0.20 1382 |   -1.56 2878 |  -10.96 2337 |  Arkansas St.
2347  Meghan Murray             =  -1.36      235  |   +0.85  872 |   -2.21 3079 |   -4.07 1815 |  Robert Morris
2348  Mylee Guinn               =  -1.36      135  |   -1.63 2840 |   +0.28 1310 |   +5.73 1028 |  Rice
2349  Cire Worley               =  -1.36      326  |   -1.07 2510 |   -0.28 1879 |  -15.77 2606 |  Norfolk St.
2350  Olivia Owens              =  -1.36      247  |   -0.28 1814 |   -1.08 2619 |   -3.12 1730 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Aikaterini Sotiria Yfanto =  -1.36      108  |   -1.00 2456 |   -0.36 1963 |  -24.77 2962 |  Georgia St.
2352  Averie Harding            =  -1.36      160  |   +0.06 1512 |   -1.42 2811 |   -2.08 1647 |  New Hampshire
2353  Sidni Middleton           =  -1.36      247  |   -1.03 2484 |   -0.33 1931 |  -13.02 2466 |  UT Martin
2354  Valerie Norwood           =  -1.37      123  |   -1.51 2776 |   +0.15 1440 |  -11.74 2399 |  New Mexico
2355  Noa Lopez Tallon          =  -1.37      232  |   -1.10 2532 |   -0.27 1857 |   -7.61 2097 |  UAlbany
2356  Kimora Smith              =  -1.37      124  |   -0.98 2435 |   -0.39 1992 |  -16.76 2646 |  South Carolina St.
2357  Kendall Scott             =  -1.37      144  |   -0.65 2161 |   -0.72 2326 |  -17.00 2656 |  Delaware
2358  Elise Hill                =  -1.37      198  |   -2.07 3013 |   +0.70  908 |   -0.94 1551 |  SMU
2359  Arionna Patterson         =  -1.37      203  |   -0.38 1935 |   -0.99 2554 |  -10.12 2290 |  Louisiana
2360  Tia Bryant                =  -1.37      107  |   -0.51 2037 |   -0.86 2448 |  -24.22 2945 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Keira Hudson              =  -1.38      219  |   -1.46 2740 |   +0.08 1511 |   -4.07 1814 |  USC Upstate
2362  Caydence Hadley           =  -1.38      326  |   +0.44 1165 |   -1.81 2984 |   +0.48 1433 |  Siena
2363  Giselle Eke               =  -1.38      113  |   +0.08 1494 |   -1.46 2828 |  -16.69 2644 |  West Florida
2364  Amany Lopez               =  -1.38      166  |   -2.13 3029 |   +0.74  868 |  -15.23 2580 |  UNC Asheville
2365  Asa Wolfram               =  -1.39      162  |   -0.66 2171 |   -0.73 2328 |   -4.29 1830 |  Idaho St.
2366  Siena Guttadauro          =  -1.39      215  |   +0.64 1021 |   -2.03 3038 |   -6.50 2017 |  Weber St.
2367  Carrington Davis          =  -1.39       96  |   -0.77 2272 |   -0.62 2227 |   -9.65 2261 |  UC Davis
2368  Allison Schwertner        =  -1.39      244  |   -0.64 2160 |   -0.75 2346 |   -7.82 2119 |  Boston U.
2369  Anna McCarn               =  -1.39      146  |   -1.21 2606 |   -0.18 1764 |  -18.82 2733 |  Lindenwood
2370  Olivia Flynn              =  -1.39      215  |   -0.15 1695 |   -1.24 2726 |   -7.41 2080 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Kitali Youmans            =  -1.40      148  |   -1.07 2503 |   -0.33 1930 |  -18.97 2745 |  Chicago St.
2372  Riley Smith               =  -1.40       96  |   -1.70 2878 |   +0.30 1293 |  -27.19 3012 |  Central Mich.
2373  Nia Coleman               =  -1.40      291  |   -0.43 1975 |   -0.98 2540 |  -11.03 2342 |  West Florida
2374  Amaya Robinson            =  -1.41      162  |   +0.96  802 |   -2.37 3108 |   -2.97 1717 |  Duquesne
2375  Maci Rhoades              =  -1.42      172  |   -0.67 2185 |   -0.75 2344 |  -15.33 2586 |  Valparaiso
2376  Paula Pique               =  -1.42      362  |   -0.42 1971 |   -1.00 2560 |   -2.30 1666 |  Cleveland St.
2377  Kaila Francis             =  -1.42      135  |   -1.65 2847 |   +0.23 1366 |  -13.46 2489 |  Colgate
2378  Teaira Kelley             =  -1.42      327  |   -0.46 2003 |   -0.96 2523 |  -10.72 2326 |  New Haven
2379  Ella Averill              =  -1.44      174  |   -1.41 2714 |   -0.02 1615 |   -3.83 1787 |  Fordham
2380  Erika Mace                =  -1.44      331  |   -0.87 2358 |   -0.57 2171 |  -11.00 2339 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Tali Fa'i                 =  -1.44      132  |   -1.36 2682 |   -0.08 1663 |   -2.79 1701 |  Sacramento St.
2382  Laura Di Stefano          =  -1.44      158  |   -1.59 2812 |   +0.15 1439 |   +8.16  846 |  Tulsa
2383  Falon Bedke               =  -1.44      117  |   -2.23 3053 |   +0.79  839 |   -1.20 1569 |  Chattanooga
2384  Tegan Young               =  -1.44      156  |   -0.94 2398 |   -0.51 2120 |   -9.02 2213 |  UC Davis
2385  Wesleigh Fergsuon         =  -1.45      147  |   -0.16 1700 |   -1.29 2749 |  -21.49 2854 |  Mount St. Mary's
2386  Gloria Tony               =  -1.45      216  |   -1.21 2604 |   -0.24 1829 |   -6.89 2053 |  UNC Greensboro
2387  Mya Zaccagnini            =  -1.45      148  |   +0.23 1361 |   -1.68 2927 |  -12.14 2418 |  Iona
2388  Constanza Aravena         =  -1.46      179  |   -1.14 2556 |   -0.32 1915 |  -12.68 2448 |  Valparaiso
2389  Tasha Chudy               =  -1.46      164  |   +0.32 1269 |   -1.78 2970 |  -14.05 2515 |  Lafayette
2390  Macy Wike                 =  -1.46      122  |   +0.30 1288 |   -1.76 2963 |   -5.93 1963 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Alahnna Simpson           =  -1.47      233  |   -1.12 2543 |   -0.34 1945 |  -18.40 2720 |  Eastern Ill.
2392  Emma Kirby                =  -1.47      270  |   -1.67 2860 |   +0.20 1392 |   -8.92 2207 |  Sacred Heart
2393  Nal'La Bennett            =  -1.47      261  |   -1.79 2912 |   +0.32 1262 |  -11.67 2394 |  Longwood
2394  Nevaeh Williams           =  -1.47      190  |   -1.54 2786 |   +0.07 1528 |  -20.90 2827 |  Central Mich.
2395  Meg Lucas                 =  -1.47      347  |   -0.53 2055 |   -0.94 2506 |   -9.25 2227 |  Buffalo
2396  Joi Johnson               =  -1.47      128  |   -0.83 2328 |   -0.64 2253 |  -18.82 2734 |  Jackson St.
2397  Alondra Lizama            =  -1.47      102  |   -0.10 1649 |   -1.38 2789 |  -26.53 3004 |  Northern Ariz.
2398  Shaila Forman             =  -1.48      274  |   -0.32 1861 |   -1.15 2664 |   -9.66 2263 |  Lamar University
2399  Denika Lightbourne        =  -1.48      285  |   -0.19 1734 |   -1.29 2747 |   -7.74 2109 |  FGCU
2400  Ashari Cassell            =  -1.48      193  |   -0.53 2057 |   -0.95 2518 |   -9.72 2267 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Kendall Lacoste           =  -1.49      130  |   -0.83 2324 |   -0.67 2276 |  -15.39 2588 |  West Florida
2402  Keiryn McGuff             =  -1.50      112  |   -0.87 2351 |   -0.63 2245 |   -3.35 1746 |  San Francisco
2403  Katie Duncan              =  -1.50      194  |   -0.31 1845 |   -1.19 2686 |  -10.52 2312 |  New Mexico
2404  Maleyni Tolliver          =  -1.50      180  |   -0.53 2060 |   -0.97 2533 |  -15.81 2609 |  San Jose St.
2405  Zahra King                =  -1.50      289  |   -0.71 2221 |   -0.80 2390 |   +1.71 1342 |  SMU
2406  Malohni Warren            =  -1.51      167  |   -1.07 2507 |   -0.44 2049 |  -17.16 2671 |  CSU Bakersfield
2407  Jessica Borders           =  -1.51      100  |   -0.79 2290 |   -0.72 2327 |  -21.70 2867 |  UTRGV
2408  Ebba Zalamans             =  -1.51      178  |   -0.32 1853 |   -1.19 2692 |  -14.61 2544 |  West Florida
2409  Karson Martin             =  -1.52      417  |   -0.32 1856 |   -1.20 2694 |   -4.31 1832 |  Tennessee Tech
2410  Dylan Tse                 =  -1.52       95  |   -1.86 2954 |   +0.34 1240 |  -19.47 2775 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Mimi Moon                 =  -1.52      108  |   -0.92 2393 |   -0.60 2202 |  -11.12 2353 |  Cal St. Fullerton
2412  Leyla Minor               =  -1.53      216  |   -1.25 2635 |   -0.28 1870 |   -6.65 2033 |  UNC Greensboro
2413  Shiloh Kalenga            =  -1.53      258  |   -0.10 1647 |   -1.43 2815 |  -13.92 2508 |  Kansas City
2414  Amiyah Ferguson           =  -1.53      186  |   -2.33 3080 |   +0.80  826 |   -2.45 1675 |  Bethune-Cookman
2415  Liz Murphy                =  -1.53      106  |   -0.34 1875 |   -1.19 2690 |   -9.33 2234 |  UT Arlington
2416  Aminata Sowe              =  -1.53      311  |   -0.78 2280 |   -0.75 2354 |   -5.74 1950 |  Louisiana
2417  Tyra Robinson             =  -1.53      151  |   -1.32 2660 |   -0.21 1798 |  -11.48 2382 |  SIUE
2418  Devyn Quigley             =  -1.53      360  |   +0.32 1271 |   -1.85 2995 |  -17.78 2697 |  Penn St.
2419  Sydnie Rodriguez          =  -1.53      255  |   -0.83 2329 |   -0.70 2306 |  -11.61 2391 |  San Jose St.
2420  Desi Taylor               =  -1.54      205  |   -0.95 2413 |   -0.59 2189 |  -20.40 2808 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Mackenzie Mori            =  -1.54       95  |   -1.02 2473 |   -0.52 2133 |  -20.74 2818 |  Maine
2422  Carley Voce               =  -1.54       95  |   -1.34 2673 |   -0.19 1778 |  -17.81 2698 |  Lafayette
2423  Noelia Mourino            =  -1.54      151  |   -1.14 2549 |   -0.40 2011 |   -2.53 1677 |  San Francisco
2424  Anna Hamilton             =  -1.54      285  |   -1.04 2490 |   -0.50 2111 |  -22.72 2908 |  Northern Ky.
2425  Mia Nicastro              =  -1.54      331  |   -0.36 1907 |   -1.18 2681 |   -9.01 2211 |  Western Ill.
2426  Angela Le Faou            =  -1.55      214  |   -0.53 2056 |   -1.02 2577 |  -12.84 2458 |  Loyola Chicago
2427  Hannah Wallace            =  -1.55      156  |   -1.46 2744 |   -0.08 1666 |  -11.93 2407 |  Sam Houston
2428  Lauren Gerken             =  -1.55      331  |   -0.04 1600 |   -1.51 2854 |   -3.29 1740 |  Bowling Green
2429  Keileen Thompson-Edwards  =  -1.55      108  |   -1.69 2870 |   +0.14 1449 |  -35.23 3129 |  N.C. Central
2430  Riley Milausnic           =  -1.55      116  |   -1.66 2854 |   +0.10 1492 |  -18.40 2719 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Nisaa Muhammad            =  -1.55      148  |   -1.14 2555 |   -0.41 2021 |   -7.81 2117 |  UT Arlington
2432  Audrey Bhesania           =  -1.55      186  |   -1.23 2623 |   -0.32 1922 |  -14.83 2555 |  Saint Mary's (CA)
2433  Sara Barhoum              =  -1.56      236  |   -0.45 1995 |   -1.11 2631 |  -17.15 2670 |  Portland St.
2434  Anna Lassan               =  -1.56      136  |   -0.70 2213 |   -0.86 2447 |  -10.65 2321 |  Detroit Mercy
2435  Mya Cotto                 =  -1.56      312  |   -1.54 2791 |   -0.02 1607 |  -16.58 2638 |  Little Rock
2436  Cece Bonner               =  -1.56      264  |   -0.35 1890 |   -1.22 2703 |  -12.47 2433 |  Oakland
2437  Jenna Twedt               =  -1.56      209  |   +0.24 1343 |   -1.81 2982 |  -21.20 2839 |  UNI
2438  Inés Monteagudo           =  -1.57      133  |   +0.06 1511 |   -1.63 2905 |  -12.60 2442 |  Boston U.
2439  Caroline Thiel            =  -1.57      103  |   -0.86 2346 |   -0.70 2312 |   -9.58 2258 |  Charlotte
2440  Lucy Hood                 =  -1.57      147  |   -0.35 1897 |   -1.22 2707 |   -4.38 1834 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Finley Kennedy            =  -1.57      268  |   -0.79 2289 |   -0.79 2374 |  -12.58 2439 |  West Florida
2442  Chelsea Dike              =  -1.57      100  |   -0.99 2444 |   -0.58 2187 |  -13.69 2496 |  East Carolina
2443  Abby Duchscherer          =  -1.58      120  |   -0.45 1992 |   -1.12 2643 |  -19.12 2752 |  North Dakota
2444  Kristina Rakotobe         =  -1.58      202  |   -1.01 2467 |   -0.57 2168 |   -7.37 2079 |  UNC Greensboro
2445  Mecca Alexander           =  -1.58      121  |   -1.00 2449 |   -0.59 2188 |  -23.79 2937 |  Cal Poly
2446  Petra Bozan               =  -1.59      323  |   -0.32 1860 |   -1.26 2735 |  -17.04 2660 |  Penn St.
2447  Laia Izquierdo Altimira   =  -1.59      204  |   -1.79 2910 |   +0.20 1393 |   -6.33 2000 |  Manhattan
2448  Amina Traore              =  -1.59      292  |   -0.55 2078 |   -1.03 2592 |   -1.58 1612 |  Marquette
2449  Gentry Baldwin            =  -1.59      383  |   -0.24 1775 |   -1.35 2781 |  -16.61 2639 |  Oral Roberts
2450  Makayla Minshall          =  -1.59      189  |   -0.66 2173 |   -0.93 2502 |  -16.88 2653 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Emily Monson              =  -1.60      272  |   -0.48 2020 |   -1.11 2634 |  -10.93 2334 |  Jacksonville St.
2452  Kamora Morgan             =  -1.60      244  |   -1.03 2478 |   -0.57 2170 |  -15.84 2610 |  Morehead St.
2453  Mathis Dritz              =  -1.60      104  |   -0.92 2392 |   -0.67 2283 |  -10.00 2284 |  Columbia
2454  Lilly Thomas              =  -1.60      240  |   +0.41 1186 |   -2.01 3034 |  -12.96 2462 |  Quinnipiac
2455  Brenae Jones-Grant        =  -1.60      215  |   -1.37 2691 |   -0.23 1813 |  -12.97 2463 |  Queens (NC)
2456  Hailee Brennen            =  -1.60       99  |   -0.82 2321 |   -0.78 2372 |  -13.11 2471 |  IU Indy
2457  Meegan Fahy               =  -1.61      300  |   -0.62 2133 |   -0.98 2545 |   -2.41 1672 |  Purdue Fort Wayne
2458  Amerie Flowers            =  -1.61      232  |   -0.24 1770 |   -1.37 2786 |   -9.34 2235 |  Indiana St.
2459  Cici Hernandez            =  -1.61      305  |   -0.21 1748 |   -1.40 2799 |   -8.22 2156 |  Mercyhurst
2460  Rosalie Mercille          =  -1.61      344  |   -0.16 1710 |   -1.45 2820 |  -10.87 2331 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Audrey Chen               =  -1.61      196  |   -0.68 2194 |   -0.93 2500 |   -9.98 2282 |  Cornell
2462  Matilde Motta             =  -1.61      197  |   -1.56 2801 |   -0.05 1644 |  -15.29 2583 |  McNeese
2463  Nykira Arrington          =  -1.62      126  |   -1.42 2716 |   -0.20 1785 |  -16.63 2642 |  Queens (NC)
2464  Kayla Lee                 =  -1.62      117  |   -0.79 2294 |   -0.82 2415 |  -10.29 2301 |  Bethune-Cookman
2465  Jazlyn Powell             =  -1.62      101  |   -0.63 2138 |   -0.99 2553 |  -22.69 2907 |  Lindenwood
2466  Elizaveta Filchagina      =  -1.62      106  |   -0.51 2039 |   -1.10 2628 |  -16.04 2623 |  Washington St.
2467  Taylor Johnson            =  -1.62      134  |   -1.00 2457 |   -0.61 2221 |  -23.77 2936 |  Central Mich.
2468  Hailey Jackson            =  -1.62      302  |   -0.16 1709 |   -1.46 2829 |   -4.45 1843 |  UAB
2469  Jolie Bonderer            =  -1.62      203  |   -1.84 2946 |   +0.22 1374 |  -20.54 2813 |  Southeast Mo. St.
2470  Erin Edmonds              =  -1.63      280  |   -1.03 2481 |   -0.60 2199 |   +0.91 1402 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Addison Klosterbuer       =  -1.63      174  |   -1.01 2459 |   -0.62 2234 |  -14.90 2557 |  North Dakota
2472  Chrishawn Coleman         =  -1.63      314  |   -0.48 2018 |   -1.15 2660 |  -12.75 2453 |  Kansas City
2473  Hana Abdel Aal            =  -1.63      204  |   -0.66 2170 |   -0.97 2538 |  -24.55 2951 |  Bellarmine
2474  Kiera Neal                =  -1.63      143  |   -1.18 2588 |   -0.46 2068 |   -7.18 2066 |  Bethune-Cookman
2475  Liv Blomkvist             =  -1.64      192  |   -1.15 2564 |   -0.49 2099 |  -14.81 2554 |  Wyoming
2476  Olivia Smith              =  -1.64      308  |   -1.24 2629 |   -0.39 1994 |   -8.08 2144 |  IU Indy
2477  Zoe Mesuch                =  -1.65      393  |   +0.40 1192 |   -2.05 3044 |   -7.52 2091 |  Navy
2478  Anna Campanelli           =  -1.65      176  |   -2.10 3024 |   +0.46 1133 |  -18.76 2730 |  Kent St.
2479  Kimora Berry              =  -1.65      122  |   -0.64 2152 |   -1.01 2570 |  -20.88 2826 |  Niagara
2480  Sini Luukkonen            =  -1.65      277  |   -0.35 1901 |   -1.30 2751 |  -15.01 2569 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Somah Kamara              =  -1.65      385  |   -0.70 2214 |   -0.95 2517 |  -13.38 2484 |  Tennessee St.
2482  Zia-Daye Anderson         =  -1.65      311  |   +0.14 1437 |   -1.80 2974 |   -3.72 1780 |  Boise St.
2483  Megan Campbell            =  -1.66      140  |   +0.46 1152 |   -2.12 3062 |  -13.41 2485 |  Wright St.
2484  Carlotta Cocuzza          =  -1.66      164  |   -0.66 2172 |   -1.00 2562 |   -9.76 2271 |  CSUN
2485  Jasmine Matthews          =  -1.66      214  |   +0.06 1510 |   -1.72 2944 |   -5.63 1942 |  Nicholls
2486  Deborah Orianegbena       =  -1.66      291  |   +0.09 1483 |   -1.75 2952 |  -15.19 2578 |  South Alabama
2487  Kelyn Johnson             =  -1.67      140  |   -0.58 2103 |   -1.08 2620 |  -20.96 2831 |  Evansville
2488  Jasmine Perry             =  -1.67      236  |   +0.09 1481 |   -1.75 2957 |  -12.52 2436 |  Loyola Chicago
2489  Rylie Beers               =  -1.67      133  |   -1.48 2755 |   -0.19 1770 |  -17.38 2677 |  Belmont
2490  Madison Ruff              =  -1.67      246  |   -1.85 2948 |   +0.18 1414 |  -10.87 2330 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Carley Hamilton           =  -1.67      145  |   -0.28 1811 |   -1.40 2801 |  -20.69 2816 |  McNeese
2492  Evelyn Freeman            =  -1.67      176  |   -0.39 1946 |   -1.28 2743 |  -10.75 2327 |  Tennessee Tech
2493  Hannah Moss               =  -1.68      179  |   -0.46 1997 |   -1.22 2706 |   -2.66 1689 |  Western Caro.
2494  Saoirse Smart             =  -1.68      114  |   -1.09 2517 |   -0.59 2197 |  -22.55 2903 |  Presbyterian
2495  Saniah Tyler              =  -1.68      225  |   -1.79 2911 |   +0.11 1486 |  -14.42 2534 |  Lindenwood
2496  Mason Borcherding         =  -1.69      134  |   -0.87 2355 |   -0.82 2412 |   -8.34 2172 |  Boise St.
2497  Haya Abdel Aal            =  -1.69      122  |   -1.45 2732 |   -0.24 1832 |  -28.65 3050 |  Bellarmine
2498  Karen Nimo                =  -1.70      331  |   -1.23 2617 |   -0.47 2085 |  -20.39 2807 |  Coppin St.
2499  Payton Rechlicz           =  -1.70      379  |   -0.69 2209 |   -1.01 2571 |   -7.94 2126 |  Milwaukee
2500  Susan Fahnbulleh          =  -1.70      226  |   -1.07 2509 |   -0.63 2243 |  -21.52 2856 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Achol Agok                =  -1.71      322  |   -2.13 3031 |   +0.43 1164 |   -3.34 1742 |  UMass Lowell
2502  Samaria Taylor            =  -1.71       94  |   -1.37 2685 |   -0.34 1939 |  -29.25 3062 |  Morehead St.
2503  Kamrah Banks              =  -1.71      129  |   -1.51 2774 |   -0.20 1783 |  -23.56 2932 |  Penn St.
2504  Julia Hall                =  -1.71      270  |   -0.47 2009 |   -1.24 2723 |   -8.62 2191 |  IU Indy
2505  Feryal Defne Atli         =  -1.71      242  |   +0.18 1412 |   -1.89 3008 |   -9.38 2240 |  App State
2506  Zoe Richardson            =  -1.71      129  |   -1.81 2924 |   +0.10 1500 |  -10.01 2285 |  USC Upstate
2507  Mylee Stiefel             =  -1.72      166  |   -1.15 2562 |   -0.57 2173 |  -14.94 2564 |  Western Ill.
2508  Makylah Moore             =  -1.72      289  |   -0.33 1868 |   -1.39 2798 |  -18.84 2735 |  UMES
2509  Anyra Wilson              =  -1.72      325  |   -1.16 2569 |   -0.56 2167 |   -4.58 1854 |  Nicholls
2510  Stephanie Utomi           =  -1.72      299  |   -1.46 2741 |   -0.26 1856 |   -5.28 1913 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Audia Young               =  -1.72      100  |   -0.40 1958 |   -1.32 2762 |  -12.12 2417 |  Charlotte
2512  Peyton Bradley            =  -1.72      247  |   -0.24 1779 |   -1.48 2837 |   -6.47 2013 |  UAB
2513  Tuana Coskun              =  -1.73      293  |   -1.55 2795 |   -0.17 1749 |   -5.15 1902 |  East Carolina
2514  Sophie Buzzard            =  -1.73      272  |   -0.38 1927 |   -1.35 2777 |   -0.58 1518 |  Seattle U
2515  Kateri Poole              =  -1.73      172  |   -0.98 2434 |   -0.76 2359 |   +3.74 1183 |  Arkansas
2516  Kayla Stidham             =  -1.74      133  |   -1.23 2618 |   -0.51 2125 |   -6.56 2022 |  Bowling Green
2517  Chloe Donnell             =  -1.74      214  |   -0.74 2239 |   -1.00 2565 |  -22.80 2912 |  Northwestern St.
2518  Jordan Meulemans          =  -1.74      301  |   +0.01 1551 |   -1.75 2954 |   -5.31 1918 |  Marquette
2519  Zoe Guice                 =  -1.74      240  |   -0.53 2045 |   -1.21 2700 |  -18.43 2722 |  Eastern Mich.
2520  Juliana Aragon            =  -1.74      308  |   +0.70  982 |   -2.44 3121 |   -6.51 2020 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Carla Baguda              =  -1.74      130  |   -1.30 2656 |   -0.45 2059 |  -21.65 2863 |  Samford
2522  Pearson McVay             =  -1.75      114  |   -1.73 2887 |   -0.01 1602 |  -22.21 2889 |  Little Rock
2523  Maya Robinson             =  -1.75      103  |   -1.08 2512 |   -0.67 2277 |  -16.83 2651 |  Winthrop
2524  Kailey Starks             =  -1.75      230  |   -0.56 2083 |   -1.19 2684 |   -9.09 2218 |  Western Mich.
2525  Katie Criswell            =  -1.76      218  |   -0.99 2441 |   -0.77 2366 |  -12.99 2465 |  Belmont
2526  Sophie Alexander          =  -1.76      104  |   -1.85 2950 |   +0.10 1501 |   -9.94 2279 |  Bowling Green
2527  Shariah Baynes            =  -1.76      235  |   -1.15 2563 |   -0.61 2223 |   -3.52 1767 |  UMBC
2528  Ashanti Dias              =  -1.76      189  |   -0.69 2202 |   -1.08 2616 |  -21.02 2835 |  Long Beach St.
2529  Maya Zilbershlag          =  -1.76      148  |   -1.04 2489 |   -0.72 2324 |   -1.52 1599 |  Purdue
2530  Lena Walz                 =  -1.76      308  |   -1.45 2733 |   -0.32 1916 |   -8.77 2198 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Liana Salamone            =  -1.76      326  |   -1.35 2677 |   -0.41 2017 |  -12.23 2421 |  Central Conn. St.
2532  Zoie Lofton               =  -1.77       94  |   -1.28 2644 |   -0.49 2101 |  -28.25 3039 |  Stetson
2533  Yonta Vaughn              =  -1.77      282  |   -0.48 2021 |   -1.28 2745 |  -29.38 3065 |  Morgan St.
2534  Paulina Reichenauer       =  -1.77      102  |   -1.26 2636 |   -0.51 2130 |  -18.86 2736 |  Queens (NC)
2535  Kendall Mosley            =  -1.77      109  |   -1.46 2738 |   -0.31 1912 |   -8.59 2189 |  North Texas
2536  Lara Langermann           =  -1.77      388  |   -0.78 2285 |   -0.99 2556 |   -5.83 1954 |  UAlbany
2537  Aina Perez Mesquida       =  -1.77      198  |   -1.32 2665 |   -0.45 2057 |   -8.06 2138 |  Rider
2538  Kaylin Jackson            =  -1.77      183  |   -1.59 2809 |   -0.19 1769 |   -1.56 1610 |  SMU
2539  Hannah Richardson         =  -1.77      137  |   -0.38 1937 |   -1.39 2797 |  -19.45 2773 |  Lipscomb
2540  Rebecca Moors             =  -1.78      231  |   -0.36 1904 |   -1.42 2809 |  -11.23 2361 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Aeris Macon               =  -1.78      198  |   -0.91 2382 |   -0.87 2453 |  -20.22 2802 |  Grambling
2542  Leila Nunez               =  -1.78      343  |   -1.18 2589 |   -0.61 2210 |  -11.90 2404 |  LIU
2543  Charlotte Abraham         =  -1.78      344  |   -1.17 2584 |   -0.61 2215 |   -7.64 2099 |  Washington St.
2544  Taniya Lawson             =  -1.79      240  |   -1.65 2850 |   -0.13 1721 |  -32.46 3108 |  Southern U.
2545  Chloe Gannon              =  -1.79      183  |   -0.36 1910 |   -1.42 2812 |  -17.91 2702 |  Southern Ind.
2546  Tyla Heard                =  -1.80      353  |   -1.16 2571 |   -0.64 2251 |  -11.07 2348 |  Akron
2547  Ophir Weintraub           =  -1.80      145  |   -1.82 2930 |   +0.03 1567 |  -25.03 2967 |  FDU
2548  Tiauna King               =  -1.80      237  |   -0.87 2360 |   -0.93 2496 |  -10.46 2308 |  Troy
2549  Charlotte Adams-Lopez     =  -1.80      323  |   -0.30 1837 |   -1.50 2847 |   -6.34 2003 |  Brown
2550  Eva Love                  =  -1.81      157  |   -1.38 2696 |   -0.42 2039 |   -5.48 1932 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Page Greenburg            =  -1.81      168  |   -0.79 2291 |   -1.02 2578 |   -9.18 2223 |  Robert Morris
2552  Lana Korićanac            =  -1.81      144  |   -1.20 2599 |   -0.61 2212 |  -18.36 2717 |  Eastern Ill.
2553  Kamryn McLaurin           =  -1.81      240  |   -1.76 2896 |   -0.05 1645 |  -18.91 2738 |  UTRGV
2554  Marckalia Celestine       =  -1.81      145  |   -1.65 2848 |   -0.16 1743 |   -7.98 2130 |  North Ala.
2555  Breayah Jefferson         =  -1.81      140  |   -0.89 2368 |   -0.93 2499 |  -22.35 2896 |  Morehead St.
2556  Senoj Jones               =  -1.81      314  |   -1.64 2845 |   -0.17 1748 |  -16.12 2625 |  Little Rock
2557  Elliott Jessup            =  -1.82      172  |   -1.16 2578 |   -0.65 2263 |  -14.63 2545 |  Alabama St.
2558  Jana Nogues               =  -1.82      343  |   -1.39 2702 |   -0.43 2040 |  -11.36 2374 |  Valparaiso
2559  Trista Whitney            =  -1.82       96  |   -0.27 1806 |   -1.55 2869 |  -23.29 2925 |  UMES
2560  Claudia Crespo Sanchez    =  -1.82      161  |   -1.11 2533 |   -0.71 2321 |  -25.45 2978 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Ava Lamonica              =  -1.82      379  |   -1.50 2771 |   -0.32 1924 |   -9.72 2269 |  Buffalo
2562  Bailey Breen              =  -1.82      133  |   -1.27 2643 |   -0.55 2154 |  -21.35 2848 |  Maine
2563  Lexi Castator             =  -1.83      240  |   -0.42 1970 |   -1.41 2805 |   -3.72 1781 |  USC Upstate
2564  Olivia Young              =  -1.83      376  |   -1.55 2796 |   -0.28 1875 |   -5.69 1946 |  Brown
2565  Avril Smith               =  -1.83      301  |   -0.03 1594 |   -1.80 2979 |  -11.47 2381 |  Omaha
2566  Alexis Davis              =  -1.83      228  |   -1.34 2671 |   -0.49 2104 |  -17.58 2690 |  Norfolk St.
2567  Dylan Mogel               =  -1.83       97  |   -0.76 2262 |   -1.08 2613 |   -6.12 1980 |  Seattle U
2568  Bojana Radnjic            =  -1.83      246  |   -1.99 2988 |   +0.15 1434 |   -4.37 1833 |  Idaho St.
2569  Rayne Durant              =  -1.84      293  |   -1.38 2695 |   -0.46 2070 |   -7.77 2114 |  Howard
2570  Kensley Feltner           =  -1.84      372  |   -0.35 1900 |   -1.48 2840 |  -13.71 2498 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dru Carlton               =  -1.84      289  |   +1.05  745 |   -2.88 3158 |  -22.99 2916 |  Morgan St.
2572  Kayla Lorenz              =  -1.84      221  |   -0.89 2372 |   -0.95 2513 |  -13.14 2474 |  San Jose St.
2573  Dalanna Carter            =  -1.85      290  |   -0.41 1960 |   -1.44 2818 |   -8.63 2192 |  Old Dominion
2574  Kyra Taylor               =  -1.85      113  |   -1.96 2978 |   +0.11 1479 |  -15.98 2619 |  Winthrop
2575  Violet McNece             =  -1.86      273  |   -1.62 2834 |   -0.23 1823 |  -15.00 2568 |  Lindenwood
2576  Paris Bass                =  -1.86      140  |   -2.34 3087 |   +0.49 1104 |  -22.25 2891 |  Chicago St.
2577  Eszter Turi               =  -1.86      127  |   -0.84 2336 |   -1.02 2582 |  -28.93 3055 |  Saint Peter's
2578  Samiya Jones              =  -1.86      154  |   -1.02 2476 |   -0.84 2428 |  -15.11 2576 |  Belmont
2579  Avery Knapp               =  -1.86      126  |   -0.86 2347 |   -1.00 2566 |  -25.00 2966 |  Cal Poly
2580  Maliyah Lofton            =  -1.87      238  |   -1.57 2803 |   -0.30 1895 |   -3.15 1733 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  MADDIE.PENNEY             =  -1.87      255  |   -0.86 2348 |   -1.00 2564 |  -15.62 2601 |  UT Martin
2582  Lily Espelet              =  -1.87      267  |   -0.85 2341 |   -1.02 2584 |  -14.69 2551 |  UT Martin
2583  Jameela James             =  -1.87      132  |   -1.10 2527 |   -0.78 2368 |   -9.14 2219 |  Saint Louis
2584  Asiah Baxter              =  -1.88      203  |   -1.27 2641 |   -0.61 2213 |   -9.47 2245 |  Ohio
2585  NyAsia McKelvey           =  -1.89      261  |   -2.33 3083 |   +0.44 1148 |  -13.79 2504 |  Central Conn. St.
2586  Atreonia Garner           =  -1.89      110  |   -1.63 2839 |   -0.26 1846 |  -22.13 2882 |  Little Rock
2587  Tylissa Henderson         =  -1.89      247  |   -0.54 2066 |   -1.35 2776 |  -19.85 2788 |  Grambling
2588  Rachel Griffin            =  -1.89      158  |   -1.57 2807 |   -0.32 1917 |  -17.25 2673 |  Alabama St.
2589  Janette Aarnio            =  -1.89      396  |   +0.50 1126 |   -2.39 3110 |  -16.97 2655 |  UTRGV
2590  Kaylee Ward               =  -1.89      181  |   -0.20 1742 |   -1.69 2934 |  -20.93 2829 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Jada Bates                =  -1.90      256  |   -0.77 2274 |   -1.12 2639 |  -11.71 2397 |  N.C. A&T
2592  Ana Oliveira Dias         =  -1.90      241  |   -0.85 2338 |   -1.05 2599 |  -17.07 2663 |  Georgia St.
2593  Hayden Kaut               =  -1.90      117  |   +0.13 1443 |   -2.03 3039 |  -15.77 2607 |  Montana
2594  Gracie Kelsey             =  -1.90      222  |   +0.26 1326 |   -2.16 3073 |  -10.12 2292 |  New Mexico
2595  Alli Harness              =  -1.90      117  |   -1.51 2775 |   -0.39 1993 |  -13.78 2503 |  Western Mich.
2596  Katie Ledden              =  -1.90       95  |   -1.58 2808 |   -0.32 1923 |  -18.70 2728 |  Sacred Heart
2597  Riley Rismiller           =  -1.91      202  |   -0.77 2273 |   -1.14 2651 |  -18.80 2732 |  Kent St.
2598  Cassidy Gladney           =  -1.91      222  |   -0.92 2388 |   -0.99 2555 |  -17.48 2683 |  Jackson St.
2599  Amber Furch               =  -1.91      159  |   -0.62 2132 |   -1.29 2746 |  -22.54 2901 |  Long Beach St.
2600  Sophia Rampulla           =  -1.91      125  |   -0.76 2264 |   -1.15 2663 |  -15.84 2611 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Kamryn Grant              =  -1.91      206  |   -1.44 2727 |   -0.47 2086 |  -16.83 2650 |  Florida A&M
2602  Ana Zesati                =  -1.91      182  |   -0.78 2279 |   -1.14 2654 |  -10.75 2328 |  Manhattan
2603  Makayla Roberson          =  -1.92      289  |   -0.69 2203 |   -1.23 2716 |  -14.94 2563 |  Samford
2604  Jadyn Fife                =  -1.92      195  |   -0.66 2176 |   -1.26 2732 |  -11.55 2388 |  East Texas A&M
2605  Savannah Rowland          =  -1.92      159  |   -1.56 2800 |   -0.36 1959 |  -31.40 3091 |  Bellarmine
2606  Danijela Kujovic          =  -1.92      176  |   -0.59 2104 |   -1.33 2768 |  -21.37 2849 |  Long Beach St.
2607  Cadence Dykstra           =  -1.92      277  |   -2.20 3046 |   +0.29 1301 |  -14.56 2542 |  Lindenwood
2608  Mydrea Moore              =  -1.92      253  |   -1.59 2810 |   -0.33 1934 |  -17.03 2659 |  CSU Bakersfield
2609  Jayleen Jones             =  -1.93      287  |   -0.47 2012 |   -1.45 2824 |  -20.97 2832 |  Coppin St.
2610  Dakota Alston             =  -1.93      111  |   -1.65 2849 |   -0.28 1872 |  -29.95 3075 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Tove Caesar               =  -1.93      287  |   -0.25 1785 |   -1.68 2928 |  -18.03 2706 |  Houston Christian
2612  Anya George               =  -1.93      289  |   -1.88 2960 |   -0.05 1643 |  -21.43 2850 |  Coppin St.
2613  Alyssa Bowen              =  -1.93      143  |   -0.71 2225 |   -1.22 2708 |  -19.57 2777 |  Utah Tech
2614  Graecyn Parahi            =  -1.94      216  |   -1.35 2674 |   -0.59 2193 |  -17.14 2668 |  UC Riverside
2615  Taliah Martin             =  -1.94      111  |   -0.88 2366 |   -1.05 2600 |  -20.84 2823 |  Troy
2616  Mikayla Parks             =  -1.94      268  |   -0.07 1625 |   -1.87 3003 |   +4.50 1117 |  Kansas St.
2617  Taler Thornton            =  -1.94      229  |   -1.42 2723 |   -0.52 2132 |  -16.78 2648 |  Jackson St.
2618  Sidney Smith              =  -1.94      164  |   -0.32 1863 |   -1.62 2901 |   -9.44 2243 |  Elon
2619  LeAire Nicks              =  -1.94      149  |   -1.73 2885 |   -0.21 1797 |  -21.61 2861 |  Norfolk St.
2620  Yolanda Floyd             =  -1.94      235  |   -0.83 2325 |   -1.12 2637 |  -18.09 2711 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Alma Rashelbach           =  -1.95      141  |   -2.39 3098 |   +0.43 1155 |  -27.59 3023 |  Northern Ky.
2622  Sarah Baker               =  -1.95      178  |   -1.34 2670 |   -0.61 2217 |   -9.90 2278 |  Youngstown St.
2623  Kennedy Horton            =  -1.96      154  |   -0.95 2410 |   -1.01 2569 |  -21.59 2859 |  UT Martin
2624  Kendall Sneed             =  -1.96      276  |   -1.29 2650 |   -0.67 2280 |   -5.85 1959 |  East Carolina
2625  Acacia Hayes              =  -1.97      218  |   -1.61 2821 |   -0.36 1964 |  -22.48 2898 |  Utah St.
2626  Cece McNair               =  -1.97      182  |   -0.61 2124 |   -1.36 2783 |  -12.70 2449 |  Milwaukee
2627  Emily VanTimmeren         =  -1.97      164  |   -1.13 2545 |   -0.84 2429 |  -13.07 2469 |  Western Mich.
2628  Carla Subirats            =  -1.97      243  |   -2.20 3043 |   +0.22 1369 |   -7.77 2115 |  UMass Lowell
2629  Ryan Oldaker              =  -1.97      231  |   -1.75 2893 |   -0.22 1809 |   -9.78 2272 |  Marist
2630  Avery Simmons             =  -1.98      122  |   -0.68 2191 |   -1.30 2757 |  -14.17 2523 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Irene Asensio Mañosa      =  -1.99      153  |   -1.10 2528 |   -0.89 2466 |  -12.59 2440 |  Ohio
2632  Elle Snyder               =  -1.99      253  |   -2.24 3056 |   +0.25 1345 |  -12.19 2420 |  Quinnipiac
2633  Kelsey Langston           =  -1.99      230  |   -2.24 3057 |   +0.25 1349 |  -11.69 2396 |  Cornell
2634  Kylie Morris              =  -1.99      162  |   -0.74 2243 |   -1.26 2731 |  -16.52 2635 |  LIU
2635  Reneyia Pickering         =  -1.99      223  |   -0.55 2070 |   -1.45 2821 |  -11.19 2359 |  Lafayette
2636  Molly Joyce               =  -1.99      318  |   -1.49 2759 |   -0.51 2122 |   -0.55 1513 |  South Dakota
2637  Ciona Wells               =  -2.00      199  |   -1.78 2906 |   -0.22 1802 |  -15.42 2591 |  North Dakota
2638  Morane Dossou             =  -2.00      225  |   +0.08 1491 |   -2.08 3051 |   -6.76 2043 |  UT Arlington
2639  Nalah Smith               =  -2.00      189  |   -1.74 2889 |   -0.26 1844 |  -12.05 2412 |  Brown
2640  Jayden Sonnenberg         =  -2.00       93  |   -0.92 2391 |   -1.08 2615 |  -23.67 2935 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jayden Terry              =  -2.01      279  |   +0.59 1052 |   -2.60 3139 |  -15.92 2616 |  Wright St.
2642  Kambili Nelson            =  -2.01      155  |   -1.18 2592 |   -0.83 2420 |  -23.81 2939 |  Mississippi Val.
2643  Da'Naya Ross              =  -2.01      351  |   +0.19 1391 |   -2.20 3078 |  -20.06 2799 |  Grambling
2644  Riley Talbert             =  -2.01      284  |   -0.37 1922 |   -1.64 2909 |  -14.02 2514 |  Kennesaw St.
2645  Maggie Hartwig            =  -2.01       92  |   -0.85 2339 |   -1.16 2667 |  -19.26 2756 |  South Dakota St.
2646  Lexi Salazar              =  -2.01      221  |   -0.42 1967 |   -1.59 2895 |  -11.45 2379 |  American
2647  Gia Powell                =  -2.01      284  |   -1.28 2647 |   -0.73 2334 |   -7.72 2107 |  Brown
2648  Jawelle Daquin            =  -2.02      155  |   -1.84 2940 |   -0.18 1758 |  -27.36 3015 |  Central Mich.
2649  Mikaylah Manley           =  -2.02      130  |   -0.86 2345 |   -1.16 2668 |  -13.92 2507 |  Louisiana
2650  Ashantay Noble            =  -2.02      193  |   -2.25 3060 |   +0.22 1376 |  -17.46 2682 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  McKenna Hoyt              =  -2.02       96  |   -0.82 2319 |   -1.20 2697 |  -21.45 2852 |  Longwood
2652  Draya Wacker              =  -2.03      111  |   -0.37 1913 |   -1.66 2922 |  -11.57 2390 |  Weber St.
2653  Meioshe Mason             =  -2.04      199  |   -0.81 2309 |   -1.23 2712 |  -19.29 2761 |  Eastern Ill.
2654  Kate McGinnis             =  -2.05      176  |   -0.20 1746 |   -1.84 2991 |  -14.92 2559 |  Belmont
2655  Ava Miller                =  -2.05      120  |   -2.45 3110 |   +0.40 1189 |   -8.36 2173 |  South Dakota
2656  Dalayja Hurt-Floyd        =  -2.05      186  |   -1.99 2987 |   -0.06 1654 |  -36.54 3142 |  Southern U.
2657  Laryn Scott               =  -2.05      235  |   -1.15 2561 |   -0.91 2490 |   -6.09 1979 |  Nicholls
2658  Missy Nuku                =  -2.06      238  |   -2.49 3119 |   +0.44 1151 |  -12.19 2419 |  Sacred Heart
2659  Riley Stoker              =  -2.06      113  |   -0.42 1972 |   -1.63 2907 |  -12.83 2457 |  App State
2660  Kyra Webb                 =  -2.06      152  |   -1.81 2922 |   -0.25 1840 |  -12.39 2427 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Jizelle James             =  -2.06      146  |   -2.10 3021 |   +0.04 1559 |  -16.44 2633 |  Norfolk St.
2662  Jayci Allen               =  -2.07      329  |   -0.79 2296 |   -1.27 2738 |   -6.51 2019 |  Indiana St.
2663  Londyn Walker             =  -2.07      252  |   -1.83 2938 |   -0.23 1821 |  -14.28 2527 |  Alabama St.
2664  Laniah Davis              =  -2.07      154  |   -1.41 2709 |   -0.66 2272 |  -13.13 2473 |  NIU
2665  Ndeye Sokhna Konteye      =  -2.07       96  |   -1.57 2804 |   -0.50 2115 |  -17.71 2694 |  Bethune-Cookman
2666  Ava Stoller               =  -2.07      410  |   -1.50 2770 |   -0.57 2179 |  -17.43 2681 |  Eastern Ill.
2667  McKayla Miller            =  -2.08      327  |   -1.21 2610 |   -0.87 2451 |  -14.67 2549 |  Lipscomb
2668  Hannah Fields             =  -2.08      292  |   -1.43 2726 |   -0.65 2267 |  -19.31 2766 |  Houston Christian
2669  Comari Mitchell           =  -2.09      149  |   -2.39 3100 |   +0.30 1284 |   -9.39 2242 |  Hofstra
2670  Brooke Paquette           =  -2.09      277  |   -1.46 2743 |   -0.63 2236 |  -22.19 2887 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Jarius Powers             =  -2.09      227  |   -1.79 2913 |   -0.30 1899 |  -15.56 2596 |  Lindenwood
2672  Gianna Nichols            =  -2.10      311  |   -0.54 2065 |   -1.55 2872 |  -19.31 2765 |  Le Moyne
2673  Ashley Childers           =  -2.10      175  |   -0.97 2430 |   -1.13 2644 |  -11.06 2346 |  Cornell
2674  Kristen Johnson           =  -2.10      183  |   -0.91 2379 |   -1.19 2687 |  -18.77 2731 |  Florida A&M
2675  Abby Eller                =  -2.10      119  |   -1.69 2871 |   -0.41 2023 |  -21.44 2851 |  Wofford
2676  Fleur Gamal               =  -2.11      195  |   -1.53 2784 |   -0.58 2182 |  -15.01 2570 |  Colgate
2677  Adriana Blazquez          =  -2.11      271  |   -0.87 2352 |   -1.24 2727 |  -10.54 2314 |  SIUE
2678  Simone Lewis              =  -2.11      137  |   -1.36 2679 |   -0.76 2356 |  -14.91 2558 |  Holy Cross
2679  Jesstynie Scott           =  -2.11      246  |   -1.32 2662 |   -0.79 2385 |  -12.96 2461 |  Longwood
2680  Maddie Kiper              =  -2.12      105  |   -2.23 3054 |   +0.12 1471 |  -24.26 2947 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kenedie Haruna            =  -2.13      196  |   -1.42 2722 |   -0.71 2316 |  -19.71 2782 |  Niagara
2682  Olivia Johnson            =  -2.13      150  |   -2.38 3097 |   +0.25 1341 |  -18.74 2729 |  UNC Asheville
2683  Ava Black                 =  -2.13      316  |   -1.01 2470 |   -1.12 2638 |  -17.50 2684 |  Penn St.
2684  Maddie Vejsicky           =  -2.13      242  |   -0.76 2261 |   -1.38 2791 |  -14.42 2533 |  Valparaiso
2685  Angie Smith               =  -2.13      226  |   -1.83 2931 |   -0.31 1906 |  -15.40 2590 |  Oakland
2686  Elise Jaeger              =  -2.14      268  |   -0.60 2110 |   -1.54 2864 |  -19.60 2778 |  UNI
2687  Mariah Hardy              =  -2.15      183  |   -1.33 2669 |   -0.82 2411 |  -11.34 2372 |  Bucknell
2688  Mya Alston                =  -2.16      162  |   -0.57 2095 |   -1.59 2892 |  -15.69 2602 |  Quinnipiac
2689  Aniya Finger              =  -2.16       93  |   -1.32 2664 |   -0.84 2427 |  -17.24 2672 |  Troy
2690  Raegan Starks             =  -2.16      283  |   -1.15 2568 |   -1.01 2572 |  -13.50 2490 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Jesslynn Jalomo           =  -2.17      173  |   -1.13 2546 |   -1.03 2593 |  -17.11 2666 |  UTRGV
2692  Kaliya Perry              =  -2.17      266  |   -0.87 2353 |   -1.30 2752 |  -20.92 2828 |  UMES
2693  Maddy Rendall             =  -2.17       97  |   -0.14 1684 |   -2.02 3036 |  -17.39 2679 |  West Florida
2694  Adlee Blacklock           =  -2.17      321  |   -0.78 2281 |   -1.40 2800 |  -12.63 2446 |  San Jose St.
2695  Celina Vilcinskas         =  -2.18      188  |   -2.06 3012 |   -0.11 1693 |  -24.83 2964 |  Charleston So.
2696  Nicole Willardson         =  -2.18      236  |   -1.00 2458 |   -1.17 2675 |   -7.36 2078 |  Weber St.
2697  Ana Conde                 =  -2.18      181  |   -1.21 2608 |   -0.97 2536 |  -20.49 2812 |  Denver
2698  Kylani Rookstool          =  -2.18      404  |   +0.17 1417 |   -2.35 3103 |  -16.63 2643 |  Utah St.
2699  Laura Martinez            =  -2.18      237  |   -0.26 1790 |   -1.93 3016 |  -17.96 2704 |  McNeese
2700  Mya Crawford              =  -2.18      292  |   -1.33 2668 |   -0.85 2438 |   -9.53 2251 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jessica Woods             =  -2.19      350  |   -1.01 2466 |   -1.17 2673 |  -17.31 2674 |  Campbell
2702  Hailey Smith              =  -2.19      218  |   -1.40 2705 |   -0.79 2375 |  -13.76 2502 |  IU Indy
2703  Voldie Basana             =  -2.19      143  |   -1.92 2970 |   -0.27 1862 |  -15.49 2594 |  Providence
2704  Hana Predojevic           =  -2.20      310  |   +0.23 1368 |   -2.42 3117 |  -18.53 2724 |  Campbell
2705  Imani Warren              =  -2.20      266  |   -1.80 2918 |   -0.40 2006 |   -4.02 1804 |  UTEP
2706  Kyera Thornsbury          =  -2.20      275  |   -0.34 1880 |   -1.86 3002 |  -12.40 2428 |  Jacksonville St.
2707  Savannah Stoker           =  -2.21      284  |   +0.72  965 |   -2.92 3161 |  -16.04 2622 |  Utah Tech
2708  Kristen Kelly             =  -2.21      312  |   -1.59 2815 |   -0.62 2226 |  -19.29 2762 |  Merrimack
2709  Chasity Wilson            =  -2.21      192  |   -1.38 2699 |   -0.83 2418 |  -25.13 2971 |  UMES
2710  Persais Williams          =  -2.22      182  |   -1.48 2750 |   -0.74 2340 |  -20.45 2810 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Claire Gregwer            =  -2.22      394  |   -0.77 2271 |   -1.45 2822 |   -3.45 1756 |  Purdue Fort Wayne
2712  Janavia Gage              =  -2.22      133  |   -1.95 2975 |   -0.27 1867 |  -11.42 2378 |  Charlotte
2713  Kayla Solomon             =  -2.22      325  |   -1.83 2935 |   -0.39 1997 |   -4.84 1876 |  UMass Lowell
2714  Olivia Smith              =  -2.22      358  |   -0.68 2200 |   -1.54 2863 |  -15.76 2604 |  UT Martin
2715  Skyla Mastronardi         =  -2.23      128  |   -1.15 2565 |   -1.08 2617 |  -10.89 2332 |  William & Mary
2716  Aaliyah Gayles            =  -2.23      295  |   -0.44 1984 |   -1.79 2972 |  -20.26 2804 |  Utah St.
2717  Jaida Cameron             =  -2.23      181  |   -1.00 2450 |   -1.23 2713 |  -22.63 2904 |  UMES
2718  Madisyn Moore-Nicholson   =  -2.23      158  |   -1.31 2658 |   -0.93 2497 |  -15.10 2575 |  American
2719  Anna Rodgers              =  -2.24      250  |   -1.97 2981 |   -0.27 1860 |  -24.69 2960 |  Bellarmine
2720  Mariah Reed-Jones         =  -2.24      223  |   -1.55 2794 |   -0.69 2291 |  -24.24 2946 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Alia Cordone              =  -2.24      101  |   -2.08 3016 |   -0.15 1733 |  -10.21 2296 |  New Hampshire
2722  Jakyra Jackson            =  -2.24      244  |   -0.57 2094 |   -1.67 2923 |  -21.60 2860 |  Ark.-Pine Bluff
2723  Jayda Maves               =  -2.24      261  |   -1.77 2900 |   -0.48 2090 |  -14.67 2548 |  North Dakota
2724  Karly Fischer             =  -2.25      226  |   -1.84 2941 |   -0.41 2016 |  -11.24 2363 |  Marist
2725  Nyaluak Dak               =  -2.25      176  |   -0.89 2370 |   -1.36 2784 |  -15.87 2613 |  Omaha
2726  Kiara Williams            =  -2.25      215  |   -1.29 2649 |   -0.96 2531 |  -14.09 2519 |  La Salle
2727  Kimora Fagan              =  -2.25      118  |   -0.55 2075 |   -1.70 2937 |  -18.06 2707 |  Kansas City
2728  Regan Juenemann           =  -2.25       94  |   -1.63 2841 |   -0.62 2231 |  -23.11 2921 |  Omaha
2729  Maya Summerville          =  -2.25      128  |   -1.75 2894 |   -0.50 2117 |  -13.43 2487 |  Northeastern
2730  Venla Ulander             =  -2.26      186  |   -1.64 2844 |   -0.61 2220 |  -15.10 2574 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Laura Frances Willis      =  -2.26      212  |   -1.86 2955 |   -0.39 1995 |  -17.11 2665 |  A&M-Corpus Christi
2732  Miracle Akpotayobo        =  -2.26       92  |   -1.48 2756 |   -0.78 2369 |  -31.79 3100 |  Alabama A&M
2733  Ne'vaeh Buntley           =  -2.26      233  |   -0.64 2144 |   -1.62 2904 |  -17.53 2687 |  Jackson St.
2734  Azjah Reeves              =  -2.26      212  |   -1.05 2494 |   -1.21 2698 |  -20.38 2806 |  Presbyterian
2735  Laura Vera Ramirez        =  -2.26      321  |   -1.53 2781 |   -0.74 2337 |   -9.68 2265 |  New Haven
2736  Kyleigh Brown             =  -2.26      361  |   -0.16 1707 |   -2.10 3058 |  -17.52 2686 |  Portland St.
2737  Ane Valle                 =  -2.27      284  |   -1.90 2962 |   -0.37 1971 |  -12.08 2414 |  FDU
2738  Lakresha Edwards          =  -2.27      357  |   -1.41 2707 |   -0.87 2450 |   -1.59 1615 |  Fordham
2739  Arissa Jenkins            =  -2.27       97  |   -1.01 2469 |   -1.26 2733 |  -22.13 2883 |  Kennesaw St.
2740  Brenna Rucker             =  -2.28      295  |   -1.65 2851 |   -0.62 2233 |  -16.32 2629 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Gemma Wichmann            =  -2.28      208  |   -1.66 2856 |   -0.62 2229 |  -14.71 2552 |  Loyola Chicago
2742  Paris Locke               =  -2.28      268  |   -1.52 2778 |   -0.76 2363 |  -11.47 2380 |  N.C. A&T
2743  Summer Henderson          =  -2.28      102  |   -1.86 2953 |   -0.42 2030 |  -21.66 2864 |  Winthrop
2744  Madison Watts             =  -2.28      236  |   -1.30 2657 |   -0.98 2549 |  -25.36 2975 |  Northern Ariz.
2745  ALEX.CROUSE               =  -2.28      218  |   -0.87 2357 |   -1.41 2807 |  -12.40 2429 |  SFA
2746  Chazlyn Dettor            =  -2.28      214  |   -0.91 2380 |   -1.37 2787 |  -19.89 2789 |  UTRGV
2747  Dresha Moore              =  -2.28      291  |   -1.12 2540 |   -1.17 2669 |  -17.82 2699 |  CSU Bakersfield
2748  Teresa Kiewiet            =  -2.29      170  |   -1.68 2864 |   -0.61 2218 |  -15.18 2577 |  Lafayette
2749  Layke Fields              =  -2.29      150  |   -2.51 3122 |   +0.22 1371 |  -12.46 2432 |  Mercyhurst
2750  Anise Geiger              =  -2.29      167  |   +0.13 1446 |   -2.42 3116 |  -34.04 3121 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Charlese McClendon        =  -2.31      212  |   -1.67 2862 |   -0.63 2244 |  -15.99 2621 |  Alabama St.
2752  Cristen Carter            =  -2.31      230  |   -1.83 2937 |   -0.47 2084 |  -22.04 2879 |  Penn St.
2753  Stella Sgro               =  -2.31      128  |   -1.90 2964 |   -0.41 2014 |  -33.40 3116 |  Wagner
2754  Kailee Beaudion-Foliaki   =  -2.31      201  |   -0.27 1798 |   -2.04 3041 |   -8.10 2145 |  Northeastern
2755  Arlisha Boston            =  -2.31      105  |   -1.49 2766 |   -0.82 2413 |  -19.91 2790 |  Hampton
2756  Kailani Lindsey           =  -2.31      197  |   -1.29 2653 |   -1.02 2587 |   -7.50 2088 |  Eastern Ky.
2757  Jailyn Williams           =  -2.32      288  |   -1.75 2892 |   -0.57 2176 |   -3.24 1738 |  Ga. Southern
2758  Frode Flos van der Schans =  -2.32      127  |   -1.98 2986 |   -0.33 1936 |  -14.40 2532 |  FIU
2759  Laia Monclova             =  -2.32      385  |   -1.37 2687 |   -0.95 2510 |  -15.85 2612 |  Denver
2760  Madison Butcher           =  -2.32      116  |   -1.41 2715 |   -0.90 2481 |  -29.79 3071 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Candela Garcia-Escribano  =  -2.32      329  |   -2.71 3137 |   +0.39 1197 |  -18.13 2712 |  Stetson
2762  Molly Corcoran            =  -2.32      105  |   -0.58 2100 |   -1.74 2950 |  -20.03 2797 |  Colgate
2763  Kendra Kitchen            =  -2.32       93  |   -1.26 2640 |   -1.06 2604 |  -19.71 2781 |  Utah Valley
2764  Natiah Nelson             =  -2.32      233  |   -1.51 2773 |   -0.82 2407 |   -7.95 2127 |  Toledo
2765  Julia Webster             =  -2.32      206  |   -1.44 2730 |   -0.88 2464 |  -25.69 2981 |  Stonehill
2766  Simran Williams           =  -2.33      124  |   -1.80 2916 |   -0.53 2144 |  -35.76 3135 |  Morgan St.
2767  Madeline Gibbs            =  -2.33      169  |   -0.74 2244 |   -1.59 2894 |   -4.03 1806 |  Eastern Wash.
2768  Liz Udeze                 =  -2.34      138  |   -0.11 1657 |   -2.23 3083 |  -17.34 2675 |  Hawaii
2769  Ysabella Von Seipler      =  -2.34      148  |   -0.82 2314 |   -1.52 2855 |  -28.64 3049 |  Cal Poly
2770  Sumer Lee                 =  -2.34      199  |   -1.21 2609 |   -1.13 2646 |  -22.17 2886 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Iriona Gravley            =  -2.34      157  |   -0.95 2415 |   -1.39 2796 |  -24.67 2957 |  FDU
2772  Kailani Merrell           =  -2.35      130  |   -1.55 2797 |   -0.80 2386 |  -10.44 2306 |  George Mason
2773  Nandinkhusel Nyamjav      =  -2.35      324  |   -0.03 1592 |   -2.32 3096 |  -15.43 2592 |  Tennessee St.
2774  Paula Acin                =  -2.36      156  |   -2.54 3126 |   +0.18 1410 |  -10.10 2289 |  FIU
2775  Dekyra Mitchell           =  -2.36      160  |   -1.09 2515 |   -1.27 2740 |  -34.05 3122 |  Alcorn
2776  Tanavia Turpin            =  -2.36      303  |   -2.01 2998 |   -0.35 1952 |  -11.78 2401 |  New Haven
2777  Peyton Wohlford           =  -2.36      140  |   -1.49 2762 |   -0.87 2455 |  -19.25 2755 |  Wyoming
2778  Braelynn Barnett          =  -2.36      125  |   -1.42 2721 |   -0.94 2509 |  -11.05 2344 |  San Diego
2779  Lily Deng Lual            =  -2.37      104  |   -1.92 2968 |   -0.45 2064 |  -36.56 3143 |  Niagara
2780  Nevaeh Dickman            =  -2.37      441  |   -1.36 2681 |   -1.01 2575 |  -17.59 2691 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Tahjae Hawes              =  -2.37      141  |   -0.77 2266 |   -1.61 2897 |  -13.24 2479 |  Bethune-Cookman
2782  Naiya Carney              =  -2.38      200  |   -2.91 3154 |   +0.53 1070 |  -19.17 2754 |  A&M-Corpus Christi
2783  Dianna Blake              =  -2.38      213  |   -1.79 2915 |   -0.59 2190 |  -28.71 3052 |  N.C. Central
2784  Ryan Davis                =  -2.38      174  |   -1.25 2631 |   -1.14 2652 |  -19.11 2751 |  Queens (NC)
2785  Suzane Wembandjonga       =  -2.38       92  |   -1.47 2749 |   -0.91 2489 |  -26.02 2994 |  Canisius
2786  Savannah Davis            =  -2.39      378  |   -0.11 1654 |   -2.28 3092 |   -6.40 2007 |  Tennessee Tech
2787  Madison Johnson           =  -2.39      231  |   -2.35 3089 |   -0.04 1636 |  -20.78 2821 |  CSU Bakersfield
2788  Hedda Hakanson            =  -2.40      135  |   -1.41 2712 |   -0.98 2546 |  -11.08 2349 |  UMass Lowell
2789  Kayla Lindsey             =  -2.40      244  |   -2.00 2992 |   -0.40 2007 |  -13.28 2480 |  ULM
2790  Kayla Hopson              =  -2.40      260  |   -0.66 2175 |   -1.74 2949 |  -13.93 2509 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Alexa Washington          =  -2.40      227  |   -1.57 2805 |   -0.83 2423 |   -9.56 2252 |  North Florida
2792  Haylie Adamski            =  -2.41      272  |   -1.74 2890 |   -0.66 2275 |  -11.96 2408 |  Lafayette
2793  Payton Dunbar             =  -2.41      214  |   -0.62 2125 |   -1.79 2973 |  -11.87 2402 |  Providence
2794  Yasmine Djibril           =  -2.41      269  |   -1.59 2813 |   -0.82 2410 |  -12.60 2441 |  Canisius
2795  Kyla Hayes                =  -2.41      230  |   -0.36 1912 |   -2.05 3043 |   -5.22 1906 |  St. Bonaventure
2796  Kamryn Wilson             =  -2.41      280  |   -1.19 2594 |   -1.23 2714 |   -9.17 2222 |  Lamar University
2797  Haley Poser               =  -2.42      251  |   -1.21 2602 |   -1.21 2699 |  -12.08 2415 |  Lafayette
2798  Kaitlyn Adams             =  -2.42      258  |   -1.48 2754 |   -0.94 2505 |  -34.08 3124 |  Texas Southern
2799  Aaliyah Grant             =  -2.42      255  |   -2.01 2997 |   -0.41 2020 |  -25.79 2985 |  N.C. Central
2800  Erin Maguire              =  -2.43      204  |   -0.65 2167 |   -1.77 2967 |  -23.17 2923 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Mia Jordan                =  -2.43      180  |   -1.81 2923 |   -0.62 2232 |  -14.26 2526 |  Fla. Atlantic
2802  Lily Esparza              =  -2.43      128  |   -1.49 2760 |   -0.95 2512 |  -26.26 3001 |  Denver
2803  Peyton Olufson            =  -2.44      116  |   -0.75 2250 |   -1.70 2935 |  -10.34 2303 |  Saint Louis
2804  Amarah Streiff            =  -2.45      225  |   -0.94 2397 |   -1.51 2851 |  -14.31 2528 |  Colgate
2805  Shayla Cordis             =  -2.45      139  |   -1.12 2542 |   -1.32 2765 |  -28.44 3044 |  Northern Ariz.
2806  Yasmeen Brightwell        =  -2.45      123  |   -1.25 2634 |   -1.20 2695 |  -26.77 3009 |  Presbyterian
2807  Kate Donovan              =  -2.45      216  |   -1.50 2769 |   -0.95 2519 |   -4.07 1813 |  NJIT
2808  Lauren Hillesheim         =  -2.45       96  |   -0.37 1921 |   -2.08 3052 |  -25.71 2983 |  North Dakota
2809  Lilly Amor                =  -2.46      279  |   +0.53 1101 |   -2.99 3162 |   -5.16 1903 |  San Diego
2810  Emilie Sorensen           =  -2.46      353  |   -1.78 2908 |   -0.68 2286 |   -8.05 2137 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Sara Menendez             =  -2.47      117  |   -0.93 2395 |   -1.54 2862 |  -25.16 2973 |  Gardner-Webb
2812  Mireia Mustaros           =  -2.47      321  |   -1.49 2765 |   -0.98 2542 |  -21.34 2846 |  Evansville
2813  Lanae Riley               =  -2.47      289  |   -0.38 1926 |   -2.09 3054 |  -17.07 2662 |  Morehead St.
2814  Merit Innocent            =  -2.47      294  |   -0.25 1788 |   -2.22 3081 |  -24.76 2961 |  Morgan St.
2815  Dylande Innocent          =  -2.47      129  |   -0.62 2127 |   -1.86 2997 |  -25.43 2977 |  Presbyterian
2816  Jordyn Coleman            =  -2.48      119  |   -1.42 2718 |   -1.06 2602 |  -20.48 2811 |  Delaware
2817  Myla Benton               =  -2.48      138  |   -0.97 2428 |   -1.51 2852 |  -11.54 2387 |  Temple
2818  Taylor Donaldson          =  -2.48      241  |   -1.21 2605 |   -1.27 2739 |  -16.63 2641 |  Wyoming
2819  Keanna Coburn             =  -2.49      160  |   -1.45 2735 |   -1.04 2595 |  -26.08 2995 |  Mississippi Val.
2820  Kylah Silver              =  -2.49      222  |   -1.96 2976 |   -0.53 2142 |   -9.96 2280 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Sydney Pettis             =  -2.49      109  |   -1.70 2877 |   -0.79 2382 |  -42.81 3173 |  Texas Southern
2822  Lila Posthuma             =  -2.49      228  |   -0.75 2251 |   -1.74 2951 |   -8.56 2186 |  Bradley
2823  Tyra Taylor               =  -2.50      239  |   -1.20 2601 |   -1.30 2755 |  -21.92 2874 |  Ark.-Pine Bluff
2824  Kyori Lloyd               =  -2.51      123  |   -1.80 2917 |   -0.71 2319 |  -24.59 2953 |  UC Riverside
2825  Summer Faleafa            =  -2.51      238  |   -1.97 2983 |   -0.54 2150 |  -11.53 2386 |  ULM
2826  Hannah Smith              =  -2.51      304  |   -0.49 2024 |   -2.03 3037 |  -13.89 2506 |  Troy
2827  Taylor Swanson            =  -2.52      196  |   -2.34 3086 |   -0.18 1757 |  -20.30 2805 |  UC Riverside
2828  Olivia Austin             =  -2.53      269  |   -2.63 3133 |   +0.10 1490 |   -9.37 2238 |  Dartmouth
2829  Nyodie Guerard            =  -2.53      294  |   -2.53 3124 |   +0.00 1589 |  -26.53 3003 |  Mount St. Mary's
2830  Emmanuelle Broude         =  -2.53      154  |   -1.41 2713 |   -1.11 2635 |  -21.08 2836 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Simone Pugh-Greaves       =  -2.53      100  |   -2.33 3085 |   -0.20 1784 |  -24.60 2954 |  New Haven
2832  Hillary Offing            =  -2.54      170  |   -1.10 2530 |   -1.43 2817 |  -16.81 2649 |  Valparaiso
2833  London Harris             =  -2.54      167  |   -1.48 2752 |   -1.06 2603 |  -17.64 2692 |  North Dakota
2834  Natalia Williams          =  -2.54      182  |   -0.14 1685 |   -2.39 3112 |  -12.73 2450 |  Indiana St.
2835  Ashley Buragas            =  -2.54      267  |   -1.38 2693 |   -1.16 2666 |  -20.72 2817 |  Le Moyne
2836  Teniesha Clarke           =  -2.54      219  |   -1.06 2502 |   -1.48 2836 |  -15.31 2584 |  Akron
2837  Ana Milanovic             =  -2.54      138  |   -1.80 2919 |   -0.74 2342 |  -11.07 2347 |  LMU (CA)
2838  Olivia Poulivaati         =  -2.55      285  |   -0.58 2098 |   -1.98 3025 |  -14.45 2537 |  Nevada
2839  Danyelle London           =  -2.56      106  |   -1.80 2921 |   -0.75 2351 |   -8.05 2136 |  UIC
2840  Summer Davis              =  -2.56      289  |   -1.75 2895 |   -0.81 2396 |  -23.79 2938 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Delora Pricop             =  -2.57      104  |   -0.77 2268 |   -1.80 2981 |  -36.67 3147 |  Northwestern St.
2842  Giselle Dogan             =  -2.58      132  |   -1.09 2522 |   -1.48 2839 |  -19.33 2769 |  SIUE
2843  Victoria Baker            =  -2.58      379  |   -0.90 2377 |   -1.68 2931 |  -16.22 2628 |  Denver
2844  Alexa Hocevar             =  -2.59      300  |   -0.74 2247 |   -1.85 2996 |   -5.71 1949 |  Cleveland St.
2845  Paige Lofing              =  -2.59      213  |   -0.65 2163 |   -1.94 3019 |  -16.16 2626 |  Montana
2846  Kailee Bransford          =  -2.60      169  |   -1.69 2869 |   -0.91 2488 |  -19.31 2767 |  Akron
2847  Avary Brewer              =  -2.60      116  |   -1.85 2949 |   -0.75 2353 |  -27.90 3030 |  Samford
2848  Peyton Dincher            =  -2.61      101  |   -1.70 2879 |   -0.91 2487 |  -35.87 3137 |  Le Moyne
2849  Amaris Timmons            =  -2.61      114  |   -1.61 2822 |   -1.01 2568 |  -15.19 2579 |  Purdue Fort Wayne
2850  Lea Nadolny               =  -2.61      256  |   -2.42 3103 |   -0.20 1779 |  -13.42 2486 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Kendal Moxey              =  -2.62      274  |   -0.91 2383 |   -1.70 2938 |  -21.86 2871 |  Le Moyne
2852  Ruzgar Christina Boyle    =  -2.62      125  |   -2.11 3025 |   -0.51 2124 |  -15.40 2589 |  Manhattan
2853  Sydney Piekny             =  -2.62      231  |   -0.82 2316 |   -1.80 2975 |  -17.13 2667 |  North Dakota
2854  Aliyah Collins            =  -2.62      341  |   -0.80 2302 |   -1.82 2987 |  -20.07 2800 |  Southeastern La.
2855  Yasmyn Palmer             =  -2.62      252  |   -1.17 2579 |   -1.45 2825 |  -21.46 2853 |  Ark.-Pine Bluff
2856  Johari Hall               =  -2.62      128  |   -0.94 2401 |   -1.69 2932 |  -20.60 2814 |  Lafayette
2857  Niveya Henley             =  -2.63      202  |   -0.31 1846 |   -2.31 3094 |  -19.62 2779 |  Saint Mary's (CA)
2858  ADENA.WEBSTER             =  -2.63      481  |   -1.49 2761 |   -1.14 2656 |  -12.55 2438 |  South Carolina St.
2859  Dasia Hyams               =  -2.63      355  |   -0.99 2445 |   -1.64 2912 |  -18.40 2721 |  Houston Christian
2860  Yazmin Edwards            =  -2.63      163  |   -2.36 3095 |   -0.27 1864 |  -12.31 2423 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Arene Iyekekpolor         =  -2.63      153  |   -1.08 2511 |   -1.56 2876 |  -35.59 3132 |  Alcorn
2862  Safiyah Sugapong          =  -2.63      101  |   -1.91 2966 |   -0.73 2329 |  -27.94 3031 |  Denver
2863  Maria Kealy               =  -2.64      197  |   -0.28 1813 |   -2.36 3105 |  -15.81 2608 |  Quinnipiac
2864  Lauren Walker             =  -2.65      134  |   -1.18 2591 |   -1.47 2831 |  -25.15 2972 |  UNI
2865  Carlota Rey Martinez      =  -2.65      108  |   -2.09 3019 |   -0.56 2159 |  -15.61 2599 |  Bradley
2866  Rylan Buschell            =  -2.66      224  |   -2.40 3101 |   -0.26 1843 |  -27.42 3018 |  Central Mich.
2867  Ava Thomas                =  -2.66      209  |   -0.80 2299 |   -1.86 3001 |  -15.59 2598 |  Quinnipiac
2868  Lina Fimbo                =  -2.67      277  |   -1.41 2708 |   -1.27 2737 |  -22.04 2878 |  UTRGV
2869  Sol Depetris              =  -2.69      172  |   -0.24 1773 |   -2.45 3125 |  -13.99 2513 |  Bowling Green
2870  Allia von Schlegell       =  -2.69      348  |   -0.99 2440 |   -1.71 2942 |  -12.54 2437 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Tre'Miyah Berry           =  -2.69      174  |   -1.47 2746 |   -1.23 2711 |  -21.49 2855 |  UNC Asheville
2872  London Gamble             =  -2.70      217  |   -1.94 2972 |   -0.76 2360 |  -19.78 2784 |  UC Riverside
2873  Leah Middleton            =  -2.70      412  |   -0.92 2394 |   -1.78 2969 |   -8.33 2170 |  NIU
2874  Claudia Marina Gonzalez   =  -2.71      230  |   -1.14 2557 |   -1.56 2884 |  -22.15 2884 |  Merrimack
2875  Kailey Kalet              =  -2.71      194  |   -0.96 2419 |   -1.75 2956 |  -11.91 2405 |  Loyola Maryland
2876  Meja Jägerskog            =  -2.72      111  |   -0.54 2063 |   -2.18 3075 |  -14.08 2517 |  Vermont
2877  Jade Hamilton-Gill        =  -2.72      175  |   -1.20 2600 |   -1.52 2857 |  -31.62 3096 |  Chicago St.
2878  Iva Medugorac             =  -2.73      329  |   -1.74 2891 |   -0.98 2548 |  -21.27 2843 |  Charleston So.
2879  Morgan Boyd               =  -2.73      158  |   -0.23 1760 |   -2.51 3132 |  -22.81 2913 |  McNeese
2880  Kaelyn Flowers            =  -2.73      291  |   -0.63 2141 |   -2.10 3057 |  -14.32 2529 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Maya Anderson             =  -2.74      245  |   -1.62 2827 |   -1.12 2641 |  -11.14 2356 |  Detroit Mercy
2882  Aaliyah Baldwin           =  -2.74      314  |   -2.05 3007 |   -0.69 2299 |  -19.29 2759 |  Georgia St.
2883  Avery Blue                =  -2.74      130  |   -1.97 2979 |   -0.78 2371 |  -36.12 3139 |  Wagner
2884  Evelyn Tounkara           =  -2.75      334  |   -1.19 2596 |   -1.55 2873 |  -16.39 2630 |  Saint Mary's (CA)
2885  Favour Anyaele            =  -2.75      232  |   -2.71 3136 |   -0.04 1631 |  -21.01 2834 |  Stetson
2886  Anistan Leu               =  -2.75      203  |   -2.19 3041 |   -0.56 2165 |  -16.89 2654 |  Omaha
2887  Ella Pelletier            =  -2.75      295  |   -0.79 2293 |   -1.96 3024 |  -23.45 2927 |  Stonehill
2888  Shun'teria Anumele        =  -2.76      144  |   -1.83 2933 |   -0.93 2498 |  -29.33 3064 |  Alabama A&M
2889  Deniya Thornton           =  -2.76      248  |   -2.39 3099 |   -0.37 1968 |  -35.45 3130 |  Southern U.
2890  Kendall Dykstra           =  -2.76      217  |   -0.67 2182 |   -2.09 3053 |  -19.78 2785 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Mimi Lazarevic            =  -2.77       99  |   -0.95 2412 |   -1.82 2985 |  -28.08 3032 |  UT Martin
2892  Lily Ba                   =  -2.77      106  |   -1.63 2838 |   -1.14 2658 |  -20.23 2803 |  Wichita St.
2893  Remy Hearn                =  -2.77      195  |   -1.87 2956 |   -0.91 2484 |  -26.73 3008 |  Houston Christian
2894  Aretha Linger             =  -2.78      263  |   -1.16 2576 |   -1.62 2903 |  -20.76 2819 |  Presbyterian
2895  Katarina Veljovic         =  -2.79      216  |   -1.46 2737 |   -1.34 2771 |  -27.39 3017 |  Niagara
2896  Avari Berry               =  -2.80      391  |   -0.95 2411 |   -1.85 2994 |  -13.61 2492 |  McNeese
2897  Naima Diawara             =  -2.80      285  |   -1.22 2613 |   -1.58 2890 |   -8.33 2169 |  Detroit Mercy
2898  Olivia Borsutzki          =  -2.80      252  |   -2.33 3082 |   -0.46 2076 |  -23.14 2922 |  Merrimack
2899  Mireia Jurado             =  -2.80      208  |   -1.04 2488 |   -1.76 2961 |  -14.98 2566 |  Loyola Chicago
2900  CC Quigley                =  -2.81      112  |   -2.12 3026 |   -0.69 2298 |  -24.08 2940 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Eryn McKinzie             =  -2.81      270  |   -1.53 2783 |   -1.28 2744 |  -22.86 2915 |  Southeastern La.
2902  Daniella Matus            =  -2.82      154  |   -0.95 2417 |   -1.86 3000 |  -17.86 2700 |  Delaware
2903  Zala Srot                 =  -2.82      223  |   -1.37 2689 |   -1.45 2823 |   -9.49 2246 |  Fordham
2904  Kalise Hill               =  -2.83      255  |   -0.38 1936 |   -2.45 3123 |  -23.54 2930 |  UMES
2905  Alexis Swillis            =  -2.83      306  |   -1.64 2843 |   -1.19 2689 |  -14.43 2536 |  Nevada
2906  Grace Lanier              =  -2.84      380  |   -1.29 2654 |   -1.54 2866 |  -18.09 2710 |  Georgia St.
2907  Mercy Lasu                =  -2.84      110  |   -1.94 2974 |   -0.90 2477 |  -38.28 3156 |  Morgan St.
2908  Anja Bukvic               =  -2.85      154  |   -1.02 2474 |   -1.83 2989 |  -12.48 2435 |  Northeastern
2909  Anaja Hall                =  -2.85      117  |   -2.06 3011 |   -0.79 2378 |  -47.34 3182 |  Southern U.
2910  Dariasia Pitts            =  -2.85      231  |   -2.33 3079 |   -0.52 2137 |  -19.97 2794 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Olivia Hilliard           =  -2.85      192  |   -1.37 2686 |   -1.48 2838 |  -10.47 2310 |  East Carolina
2912  Selenay Tanik             =  -2.86      320  |   -0.92 2384 |   -1.94 3017 |  -21.22 2841 |  Charleston So.
2913  Bella Edwards             =  -2.87      103  |   -1.32 2663 |   -1.55 2867 |  -23.57 2933 |  Kansas City
2914  Ebere Egbirika            =  -2.87      165  |   -1.23 2620 |   -1.64 2911 |  -27.61 3024 |  Saint Peter's
2915  Stella Allison            =  -2.87      290  |   -2.73 3139 |   -0.14 1727 |  -21.55 2857 |  Northwestern St.
2916  Amber Howard              =  -2.87      242  |   -1.24 2630 |   -1.63 2906 |  -22.65 2905 |  Coppin St.
2917  Oliwia Pelka              =  -2.87      301  |   -1.00 2452 |   -1.87 3006 |  -15.76 2605 |  Eastern Mich.
2918  Mya Mayberry              =  -2.88      126  |   -1.18 2586 |   -1.70 2940 |  -21.24 2842 |  North Florida
2919  Nyah Hardy                =  -2.88      167  |   -1.92 2971 |   -0.96 2525 |  -24.61 2955 |  Eastern Ill.
2920  Grace Okih                =  -2.88      141  |   -1.13 2544 |   -1.76 2960 |  -25.84 2987 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Raven LeXander            =  -2.88      175  |   -1.98 2985 |   -0.91 2485 |  -22.21 2888 |  Stetson
2922  Janiya Murphy             =  -2.89      132  |   -1.70 2874 |   -1.19 2691 |  -33.76 3118 |  Prairie View
2923  Aloni Oliver              =  -2.89      148  |   -0.67 2186 |   -2.22 3082 |  -26.08 2996 |  CSU Bakersfield
2924  Kellyn Hunter             =  -2.89      159  |   -1.43 2725 |   -1.47 2832 |  -28.99 3057 |  Bellarmine
2925  Jolie Mantz               =  -2.90      221  |   -2.29 3071 |   -0.60 2207 |  -20.64 2815 |  South Alabama
2926  Ebony Taylor-Smith        =  -2.90      226  |   -0.56 2079 |   -2.34 3099 |  -23.00 2917 |  Long Beach St.
2927  Avery Kelley              =  -2.90      348  |   -0.95 2409 |   -1.95 3021 |  -19.30 2764 |  Evansville
2928  Teagan Colvin             =  -2.90      350  |   -1.37 2692 |   -1.53 2858 |  -19.10 2750 |  Portland St.
2929  Tyler Jones               =  -2.91      203  |   -1.27 2642 |   -1.64 2910 |  -25.27 2974 |  UT Martin
2930  Hailey Buckman            =  -2.91      344  |   -0.84 2332 |   -2.08 3050 |  -21.17 2837 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Sophia Priestley          =  -2.91      155  |   -1.83 2932 |   -1.08 2622 |  -31.84 3102 |  Wagner
2932  Sara Basaran              =  -2.92      298  |   -1.35 2675 |   -1.57 2886 |  -25.92 2991 |  Northern Ky.
2933  Aaliyah Broadus           =  -2.92      175  |   -1.87 2958 |   -1.05 2598 |  -10.67 2322 |  Wichita St.
2934  Tocarra Johnson           =  -2.93      122  |   -2.12 3027 |   -0.81 2400 |  -20.17 2801 |  Winthrop
2935  Krystal Haddock           =  -2.93      227  |   -2.00 2991 |   -0.93 2503 |  -22.33 2893 |  Presbyterian
2936  Konstantina Mantziori     =  -2.93      218  |   -1.29 2652 |   -1.64 2916 |  -19.95 2792 |  Lindenwood
2937  Abby Price                =  -2.94      221  |   -2.02 3001 |   -0.92 2494 |  -19.44 2772 |  Maine
2938  Ella Wedin                =  -2.94      190  |   -1.41 2711 |   -1.53 2859 |  -22.28 2892 |  Saint Mary's (CA)
2939  Aitana Rosello Lopez      =  -2.94       93  |   -1.66 2859 |   -1.28 2742 |  -32.40 3107 |  Utah St.
2940  Laynee Torres-Kahapea     =  -2.95      328  |   -1.20 2598 |   -1.75 2958 |  -18.99 2748 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kayla Sullivan            =  -2.96      133  |   -1.09 2518 |   -1.87 3004 |  -23.08 2918 |  Kennesaw St.
2942  Dallas Pierce             =  -2.98      106  |   -1.92 2969 |   -1.06 2601 |  -33.43 3117 |  Delaware St.
2943  Aaliyah Smith             =  -2.98      256  |   -0.57 2091 |   -2.41 3114 |  -25.49 2980 |  Northern Ariz.
2944  Emma Dasovich             =  -3.00      223  |   -1.49 2763 |   -1.51 2853 |  -27.90 3029 |  Northern Ariz.
2945  Lillian Merow             =  -3.00      137  |   -0.75 2257 |   -2.24 3087 |  -31.55 3094 |  Southeastern La.
2946  Kayten Donley             =  -3.00      415  |   -0.69 2206 |   -2.31 3095 |  -18.20 2714 |  Oral Roberts
2947  Kiyla Fowler              =  -3.03      208  |   -1.05 2495 |   -1.98 3026 |  -27.22 3014 |  Mount St. Mary's
2948  Isys Dunphy               =  -3.03      133  |   -1.61 2823 |   -1.42 2810 |  -25.08 2969 |  Central Conn. St.
2949  Phoena Dadson             =  -3.03      111  |   -1.74 2888 |   -1.29 2748 |  -35.65 3134 |  Stonehill
2950  Asia Keels                =  -3.04      261  |   -1.48 2758 |   -1.55 2875 |  -20.84 2824 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ella Meabon               =  -3.04      273  |   -2.21 3049 |   -0.82 2416 |  -14.66 2546 |  Colgate
2952  Annika Corcoran           =  -3.04      173  |   -2.20 3045 |   -0.84 2431 |  -12.68 2447 |  Cleveland St.
2953  Olivia Alvarez            =  -3.04      386  |   -2.00 2993 |   -1.05 2597 |  -12.98 2464 |  Maine
2954  Sophie Chard Peloquin     =  -3.06      114  |   -0.47 2011 |   -2.58 3137 |  -29.78 3070 |  UT Martin
2955  Jailynn Clayton           =  -3.06      265  |   -2.27 3067 |   -0.79 2381 |  -23.18 2924 |  UMES
2956  Marley Jeffers            =  -3.06      216  |   -2.80 3143 |   -0.26 1853 |  -28.66 3051 |  UMES
2957  Madison Bush-Lewis        =  -3.07      280  |   -3.37 3174 |   +0.30 1286 |  -13.23 2477 |  Winthrop
2958  Kati Ollilainen           =  -3.07      301  |   -2.78 3142 |   -0.29 1886 |  -15.62 2600 |  Wyoming
2959  Avani Tella               =  -3.07      209  |   -2.97 3158 |   -0.10 1685 |   -9.26 2228 |  Mercer
2960  Praise Matthews           =  -3.08      131  |   -2.45 3109 |   -0.63 2238 |  -29.24 3060 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Marianah Achol            =  -3.08      248  |   -1.54 2788 |   -1.55 2868 |  -36.90 3148 |  Texas Southern
2962  Corniya Clay              =  -3.08      219  |   -1.36 2680 |   -1.73 2945 |  -15.93 2617 |  Canisius
2963  Molly Masingale           =  -3.09      287  |   -1.86 2952 |   -1.23 2715 |  -14.08 2518 |  Wofford
2964  Jade Campbell             =  -3.10      131  |   -1.60 2820 |   -1.49 2842 |  -36.61 3145 |  Niagara
2965  Aliza Murray              =  -3.10      152  |   -2.54 3127 |   -0.56 2161 |  -29.89 3073 |  UMES
2966  Noemi Arvai               =  -3.11      296  |   -1.73 2882 |   -1.38 2795 |  -22.45 2897 |  Long Beach St.
2967  Kara Bartels              =  -3.11      215  |   -2.49 3117 |   -0.61 2224 |  -28.19 3035 |  Central Mich.
2968  Keelie Kronberger         =  -3.11      266  |   -1.01 2462 |   -2.10 3055 |  -20.80 2822 |  Oral Roberts
2969  Jamaria Freeman           =  -3.11      323  |   -2.26 3065 |   -0.86 2442 |  -17.74 2696 |  UNC Asheville
2970  Sophia Georgiades         =  -3.12      315  |   -1.80 2920 |   -1.31 2760 |  -10.55 2315 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Reese Roggenburk          =  -3.12      219  |   -2.26 3064 |   -0.86 2445 |  -26.53 3002 |  Stonehill
2972  Nikki Stanic              =  -3.12      202  |   -1.05 2491 |   -2.07 3049 |  -21.20 2838 |  Houston Christian
2973  Leekaya Burke Perryman    =  -3.12      119  |   -1.35 2676 |   -1.77 2964 |  -28.58 3047 |  Omaha
2974  Solene Jackson            =  -3.12      164  |   -2.42 3105 |   -0.70 2302 |  -19.35 2770 |  Jacksonville St.
2975  Taziya Harris             =  -3.13      172  |   -1.14 2552 |   -1.99 3028 |  -28.61 3048 |  Alabama A&M
2976  Kendal Robinson           =  -3.13      191  |   -1.47 2748 |   -1.66 2921 |   -8.91 2205 |  Wichita St.
2977  Caroline Eaglin           =  -3.13      209  |   -2.03 3003 |   -1.10 2629 |  -28.20 3036 |  Northern Ky.
2978  Corynne Hauser            =  -3.14      156  |   -0.95 2414 |   -2.18 3077 |  -18.64 2726 |  Kent St.
2979  Leah Bullard              =  -3.14      149  |   -2.30 3074 |   -0.84 2430 |  -30.78 3083 |  Northern Ariz.
2980  Camryn Golston            =  -3.16      293  |   -0.32 1851 |   -2.84 3155 |  -19.52 2776 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Janessa Williams          =  -3.16      322  |   -1.65 2852 |   -1.51 2850 |  -14.94 2562 |  LIU
2982  Elena Bertrand            =  -3.16      190  |   -2.49 3116 |   -0.67 2282 |  -19.30 2763 |  Lipscomb
2983  Alecia Doyle              =  -3.16      268  |   -2.33 3081 |   -0.83 2425 |  -12.48 2434 |  NIU
2984  Michaela Bogans           =  -3.17      295  |   -2.62 3132 |   -0.56 2158 |  -34.65 3127 |  Texas Southern
2985  Jayla Koser               =  -3.17      257  |   -2.00 2995 |   -1.17 2674 |  -29.84 3072 |  Mount St. Mary's
2986  Heidi Smith               =  -3.17      348  |   -1.94 2973 |   -1.23 2717 |  -16.41 2631 |  Morehead St.
2987  Indiya Bowen              =  -3.17      313  |   -1.07 2504 |   -2.11 3059 |  -21.68 2865 |  Ark.-Pine Bluff
2988  Talia Zurinskas           =  -3.18       93  |   -1.39 2704 |   -1.79 2971 |  -26.56 3005 |  Lafayette
2989  Addison Melton            =  -3.18      332  |   -0.82 2323 |   -2.36 3107 |  -15.72 2603 |  Tennessee St.
2990  Kenadi Banks              =  -3.18      137  |   -1.37 2683 |   -1.82 2986 |  -41.98 3171 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Yar Manyiel               =  -3.19      164  |   -2.51 3121 |   -0.68 2287 |  -25.04 2968 |  Southeast Mo. St.
2992  Gianna Ericksen           =  -3.19      247  |   -1.83 2936 |   -1.35 2782 |  -31.17 3087 |  LSU New Orleans
2993  Neta Mayshar              =  -3.20      116  |   -1.64 2846 |   -1.55 2874 |  -16.62 2640 |  Vermont
2994  Shania Nichols            =  -3.20      182  |   -1.45 2734 |   -1.75 2953 |  -18.66 2727 |  Kennesaw St.
2995  Sumayah McIntosh          =  -3.20      126  |   -2.53 3125 |   -0.67 2278 |  -30.16 3077 |  Alabama A&M
2996  Bray'ana Miles            =  -3.21      464  |   -1.97 2982 |   -1.24 2721 |  -21.91 2873 |  Coppin St.
2997  Amaya Shaw                =  -3.22      252  |   -1.37 2688 |   -1.85 2993 |  -21.30 2845 |  UNC Asheville
2998  Chloe Sisco               =  -3.23      198  |   -2.33 3084 |   -0.89 2470 |  -28.30 3040 |  Chicago St.
2999  Kayla Martin              =  -3.23      219  |   -2.59 3131 |   -0.64 2257 |  -22.52 2899 |  Gardner-Webb
3000  Payton Miller             =  -3.24      297  |   -2.22 3051 |   -1.02 2585 |  -20.85 2825 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Erin Henry                =  -3.26      257  |   -2.25 3062 |   -1.01 2573 |  -15.35 2587 |  ULM
3002  Mariah Jones              =  -3.27      157  |   -1.37 2684 |   -1.90 3012 |  -33.82 3119 |  Delaware St.
3003  Terren Coffil             =  -3.29      332  |   -1.14 2558 |   -2.15 3071 |  -18.93 2741 |  South Alabama
3004  Armanda Sindalawa         =  -3.31      262  |   -2.13 3030 |   -1.18 2679 |   -9.46 2244 |  UTEP
3005  Megan Sias                =  -3.31      215  |   -0.62 2131 |   -2.68 3145 |  -31.26 3089 |  Stonehill
3006  Nahia Esnaola             =  -3.32      174  |   -1.76 2897 |   -1.56 2883 |  -34.76 3128 |  Wagner
3007  Jasmine Felton            =  -3.32      393  |   -0.96 2420 |   -2.36 3106 |  -17.98 2705 |  Campbell
3008  Janae Tyler               =  -3.32      136  |   -1.83 2934 |   -1.49 2845 |  -30.56 3080 |  Kent St.
3009  Shaniyah McCarthy         =  -3.33      152  |   -0.86 2349 |   -2.46 3126 |  -27.66 3025 |  Florida A&M
3010  Princess Anderson         =  -3.33      318  |   -2.03 3006 |   -1.30 2753 |  -24.41 2949 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Natalie Huff              =  -3.34      294  |   -1.10 2529 |   -2.23 3085 |  -22.77 2911 |  Southeastern La.
3012  Amira Ofunniyin           =  -3.36      174  |   -2.29 3070 |   -1.07 2609 |  -24.30 2948 |  Gardner-Webb
3013  Jamie Kent                =  -3.38      316  |   -1.04 2487 |   -2.34 3100 |  -21.29 2844 |  Merrimack
3014  Julieta Ceja              =  -3.39      385  |   -3.40 3176 |   +0.02 1576 |  -17.51 2685 |  South Alabama
3015  Kate Allard               =  -3.39      346  |   -0.50 2030 |   -2.89 3160 |  -10.19 2295 |  Boston U.
3016  Zaria Hurston             =  -3.39      246  |   -2.23 3052 |   -1.16 2665 |  -38.99 3158 |  Southern U.
3017  Maya McCorkle             =  -3.39      332  |   -2.74 3140 |   -0.66 2269 |  -27.44 3019 |  Delaware St.
3018  Diamond Fields            =  -3.40      158  |   -1.86 2951 |   -1.54 2861 |  -12.83 2456 |  St. Bonaventure
3019  Sydney Postell            =  -3.40      127  |   -1.90 2963 |   -1.50 2849 |  -34.39 3126 |  Le Moyne
3020  Katie Leonard             =  -3.40      223  |   -1.62 2837 |   -1.78 2968 |  -14.19 2525 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jordan Jackson            =  -3.41      348  |   -0.34 1877 |   -3.07 3165 |  -19.45 2774 |  Houston Christian
3022  Lihi Azouri               =  -3.41      193  |   -1.07 2508 |   -2.35 3101 |  -21.98 2876 |  Saint Mary's (CA)
3023  Izabella Asp              =  -3.42      165  |   -0.87 2359 |   -2.55 3133 |  -14.48 2538 |  UMass Lowell
3024  Zoe Newland               =  -3.43      308  |   -1.69 2873 |   -1.74 2947 |  -22.34 2895 |  Southeast Mo. St.
3025  Amy Pateman               =  -3.44      107  |   -1.85 2947 |   -1.59 2893 |  -31.62 3097 |  UC Riverside
3026  Ava Sollenne              =  -3.44      135  |   -1.50 2768 |   -1.94 3018 |  -22.76 2910 |  Quinnipiac
3027  Mikayla Taborn            =  -3.44      159  |   -2.37 3096 |   -1.07 2611 |  -25.89 2990 |  Campbell
3028  Sana'a Garrett            =  -3.45      277  |   -1.78 2902 |   -1.67 2924 |  -21.89 2872 |  Norfolk St.
3029  Dezuray McGill            =  -3.46      169  |   -2.05 3008 |   -1.41 2803 |  -17.95 2703 |  North Florida
3030  Dessirae Ulmer            =  -3.47      119  |   -1.77 2901 |   -1.70 2936 |  -36.39 3140 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jade Brown                =  -3.48      229  |   -3.21 3172 |   -0.27 1861 |  -17.89 2701 |  Omaha
3032  Mia Brockmeyer            =  -3.48       94  |   -1.60 2817 |   -1.88 3007 |  -31.71 3098 |  Colgate
3033  Clara Glad                =  -3.49      417  |   -1.87 2959 |   -1.61 2900 |  -19.80 2786 |  Eastern Ill.
3034  Samari Taylor             =  -3.49      346  |   -1.67 2863 |   -1.81 2983 |  -25.46 2979 |  Coppin St.
3035  Cadence Johnson           =  -3.49      159  |   -2.35 3090 |   -1.14 2657 |  -21.74 2869 |  UAlbany
3036  Joy Osigwe                =  -3.51      136  |   -1.24 2624 |   -2.27 3090 |  -21.21 2840 |  Fordham
3037  Asia Wilson               =  -3.51      305  |   -1.29 2655 |   -2.21 3080 |  -13.32 2482 |  Buffalo
3038  Maren McKenna             =  -3.53      119  |   -2.21 3048 |   -1.32 2764 |  -21.83 2870 |  Utah Valley
3039  Jaela Smith               =  -3.54      192  |   -2.17 3039 |   -1.38 2792 |  -37.57 3151 |  Alcorn
3040  Mariam Alowonle           =  -3.55      135  |   -1.90 2965 |   -1.64 2914 |  -39.66 3162 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Laila Hankerson           =  -3.57      214  |   -2.03 3004 |   -1.54 2865 |  -18.96 2743 |  Colgate
3042  Faye Williams             =  -3.57      235  |   -2.56 3128 |   -1.02 2579 |  -26.77 3010 |  Southeast Mo. St.
3043  Kennedy Coles             =  -3.58      188  |   -1.84 2942 |   -1.74 2948 |  -28.41 3043 |  Niagara
3044  Alana Shields             =  -3.59      154  |   -1.21 2603 |   -2.38 3109 |  -38.03 3154 |  Prairie View
3045  Vanessa Wimberly          =  -3.61      260  |   -1.81 2925 |   -1.80 2977 |  -24.61 2956 |  Alabama A&M
3046  Dejah Morris              =  -3.61      190  |   -1.47 2747 |   -2.14 3070 |  -39.17 3159 |  Texas Southern
3047  Lenora Nkangwen           =  -3.62      169  |   -2.20 3044 |   -1.42 2808 |  -35.89 3138 |  Mount St. Mary's
3048  Emerson Thompson          =  -3.63      264  |   -1.67 2861 |   -1.96 3023 |  -22.16 2885 |  Campbell
3049  Jadaya Branch             =  -3.64      338  |   -1.87 2957 |   -1.77 2965 |  -26.91 3011 |  LSU New Orleans
3050  Laura Ring                =  -3.65      235  |   -1.47 2745 |   -2.18 3076 |  -11.50 2384 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Kaylynn Janes             =  -3.65      160  |   -3.04 3163 |   -0.61 2209 |  -27.45 3020 |  UNI
3052  Briana Young              =  -3.65      181  |   -2.19 3042 |   -1.46 2826 |  -18.20 2716 |  Buffalo
3053  Karmen McDuffie           =  -3.67      101  |   -1.81 2926 |   -1.86 2998 |  -43.47 3176 |  Mount St. Mary's
3054  Jaida Helm                =  -3.68      247  |   -1.26 2638 |   -2.41 3115 |  -30.85 3084 |  Delaware St.
3055  Aunyai' Deere             =  -3.70      285  |   -1.62 2835 |   -2.07 3048 |  -25.82 2986 |  Chicago St.
3056  Ava Smith                 =  -3.70      270  |   -1.84 2943 |   -1.86 2999 |  -19.77 2783 |  Utah Tech
3057  Tajenae Gooden            =  -3.71      325  |   -0.27 1809 |   -3.44 3177 |  -31.74 3099 |  LSU New Orleans
3058  Noelle Hubert             =  -3.72      335  |   -2.26 3066 |   -1.46 2827 |  -26.66 3007 |  Northern Ky.
3059  Annarose Tyre             =  -3.73      333  |   -0.64 2159 |   -3.08 3168 |  -14.93 2561 |  West Florida
3060  Sidney Skrobot            =  -3.73      147  |   -3.18 3169 |   -0.55 2155 |  -26.21 2999 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Demya Porter              =  -3.74      219  |   -2.24 3058 |   -1.50 2846 |  -37.63 3152 |  Southern U.
3062  Nihoa Dunn                =  -3.74      290  |   -0.61 2117 |   -3.13 3170 |  -21.64 2862 |  Portland St.
3063  Sarah Hurley              =  -3.75      216  |   -1.28 2645 |   -2.47 3128 |  -14.43 2535 |  Cleveland St.
3064  Nicora Patrick            =  -3.75      143  |   -2.00 2994 |   -1.75 2955 |  -24.55 2952 |  Central Conn. St.
3065  Bailey Burns              =  -3.76      190  |   -2.66 3134 |   -1.10 2627 |  -43.76 3177 |  Texas Southern
3066  Mia Smith                 =  -3.76      156  |   -1.76 2898 |   -2.00 3033 |  -28.96 3056 |  Lipscomb
3067  Leigha Acoff              =  -3.76      192  |   -2.06 3010 |   -1.70 2939 |  -34.07 3123 |  Bellarmine
3068  Rosie Akot                =  -3.77      143  |   -3.01 3160 |   -0.75 2355 |  -33.92 3120 |  Long Beach St.
3069  Gaia Castelli             =  -3.77      261  |   -1.61 2826 |   -2.16 3072 |  -27.49 3021 |  Northern Ky.
3070  Layla Mapp                =  -3.77      113  |   -1.53 2782 |   -2.25 3088 |  -42.29 3172 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  TRINITY.BUTLER            =  -3.78      259  |   -2.24 3055 |   -1.55 2870 |  -17.41 2680 |  South Carolina St.
3072  Payton Futch              =  -3.79      188  |   -2.29 3069 |   -1.50 2848 |  -23.58 2934 |  Little Rock
3073  Triniti Ralston           =  -3.79      252  |   -2.35 3092 |   -1.44 2819 |  -29.04 3058 |  Bellarmine
3074  Kailyn Berry              =  -3.80      236  |   -1.68 2866 |   -2.12 3063 |  -26.25 3000 |  Long Beach St.
3075  Jayden Scott              =  -3.80      363  |   -1.02 2475 |   -2.78 3152 |  -20.03 2798 |  Evansville
3076  Jada Landers              =  -3.81      194  |   -2.88 3150 |   -0.94 2504 |  -37.82 3153 |  Texas Southern
3077  Maja Dilen                =  -3.82      201  |   -1.68 2865 |   -2.14 3069 |  -23.45 2926 |  Wright St.
3078  Eli Clark                 =  -3.82      318  |   -2.30 3073 |   -1.52 2856 |  -22.66 2906 |  Le Moyne
3079  Niah Rhodes               =  -3.85      244  |   -0.39 1944 |   -3.46 3179 |  -22.01 2877 |  Florida A&M
3080  Danaeja Romero- Ah Sam    =  -3.86      267  |   -1.73 2886 |   -2.12 3065 |  -26.02 2993 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Lucia Chico Fernandez     =  -3.86      128  |   -1.70 2875 |   -2.16 3074 |  -36.48 3141 |  Long Beach St.
3082  Sophia Ross               =  -3.86      146  |   -2.56 3129 |   -1.30 2754 |  -27.85 3027 |  UNC Asheville
3083  Marina Artero             =  -3.88      405  |   -2.50 3120 |   -1.38 2793 |  -22.21 2890 |  Evansville
3084  Alaina Nettles            =  -3.90      100  |   -1.62 2830 |   -2.28 3093 |  -40.92 3167 |  Charleston So.
3085  Talia Harris              =  -3.91      248  |   -1.96 2977 |   -1.95 3020 |  -23.08 2919 |  Kent St.
3086  Jah'Nae Stevens           =  -3.91      131  |   -1.56 2799 |   -2.35 3104 |  -28.25 3038 |  Central Conn. St.
3087  Lauren Nelson             =  -3.93      190  |   -1.81 2927 |   -2.12 3061 |  -39.67 3163 |  Alcorn
3088  Taryn Thompson            =  -3.95      162  |   -2.42 3102 |   -1.53 2860 |  -28.35 3041 |  Gardner-Webb
3089  Chrishunti Walker         =  -3.96      116  |   -2.48 3115 |   -1.47 2834 |  -47.46 3183 |  Alcorn
3090  Mackenzie Joseph          =  -3.99      160  |   -2.21 3050 |   -1.77 2966 |  -36.66 3146 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Blessing Teamer           =  -3.99      162  |   -2.42 3107 |   -1.57 2885 |  -33.22 3113 |  Little Rock
3092  Sophie Locatelli          =  -4.00      353  |   -2.97 3157 |   -1.04 2594 |  -19.91 2791 |  Stetson
3093  Rhian Comery              =  -4.01      374  |   -0.09 1646 |   -3.91 3184 |  -27.75 3026 |  LSU New Orleans
3094  Jazlyn Johnson            =  -4.01      119  |   -1.62 2829 |   -2.39 3111 |  -47.12 3180 |  Alcorn
3095  Ixana Winters             =  -4.02      357  |   -2.12 3028 |   -1.89 3011 |  -25.09 2970 |  Mississippi Val.
3096  Valentina Vrcan           =  -4.02      296  |   -2.07 3014 |   -1.95 3022 |  -17.00 2657 |  Central Conn. St.
3097  Natalie Barnes            =  -4.02      229  |   -2.18 3040 |   -1.85 2992 |  -23.08 2920 |  Samford
3098  Breana Delaney            =  -4.03      237  |   -1.89 2961 |   -2.13 3068 |  -29.25 3061 |  Stonehill
3099  Nina Višnjevac            =  -4.03      181  |   -0.62 2128 |   -3.41 3176 |  -22.11 2880 |  American
3100  Lamaria Estridge          =  -4.03      213  |   -1.18 2590 |   -2.85 3156 |  -26.10 2997 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Delaney Cooper            =  -4.03      194  |   -2.16 3037 |   -1.87 3005 |  -30.76 3082 |  Coppin St.
3102  Madison Holden            =  -4.04      322  |   -0.88 2364 |   -3.16 3172 |  -23.56 2931 |  Grambling
3103  Mazzy O'Brien             =  -4.04      213  |   -2.74 3141 |   -1.30 2756 |  -29.13 3059 |  Chicago St.
3104  Makayla Legette           =  -4.05      275  |   -2.48 3113 |   -1.57 2889 |  -22.73 2909 |  Gardner-Webb
3105  Sille-Liis Mölder         =  -4.07      195  |   -2.42 3106 |   -1.65 2917 |  -22.53 2900 |  A&M-Corpus Christi
3106  Tacko Sy                  =  -4.07      130  |   -2.07 3015 |   -2.00 3031 |  -43.12 3174 |  Bellarmine
3107  Coumba Keita              =  -4.08      204  |   -3.20 3171 |   -0.88 2456 |  -32.91 3110 |  Bellarmine
3108  Sierra Chambers           =  -4.11      345  |   -2.31 3077 |   -1.80 2976 |  -13.98 2512 |  Nevada
3109  Dacarra Ward              =  -4.12      270  |   -1.99 2990 |   -2.12 3066 |  -24.68 2958 |  Southeast Mo. St.
3110  Sophia Zufelt             =  -4.12      256  |   -1.44 2728 |   -2.68 3144 |  -21.70 2866 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Janai Jordan              =  -4.13      245  |   -2.09 3018 |   -2.04 3040 |  -18.98 2747 |  West Florida
3112  Jacque Giron              =  -4.13      155  |   -2.99 3159 |   -1.14 2655 |  -40.61 3166 |  Prairie View
3113  Asha Walker               =  -4.14      132  |   -2.49 3118 |   -1.65 2918 |  -31.54 3093 |  A&M-Corpus Christi
3114  Jordan Brooks             =  -4.15      181  |   -2.02 3000 |   -2.13 3067 |  -27.21 3013 |  Gardner-Webb
3115  Amanda Baumgarte          =  -4.15      299  |   -2.35 3093 |   -1.80 2980 |  -11.50 2385 |  Manhattan
3116  JADORE.HAYES.HAYES        =  -4.17      289  |   -1.60 2819 |   -2.57 3136 |  -19.13 2753 |  South Carolina St.
3117  Aaliyah Youngblood        =  -4.17      367  |   -0.38 1928 |   -3.80 3182 |   -8.49 2182 |  Indiana St.
3118  Lena Most                 =  -4.20      105  |   -1.16 2572 |   -3.04 3163 |  -40.08 3164 |  Cal Poly
3119  Kayce Hyman               =  -4.21      268  |   -2.57 3130 |   -1.64 2908 |  -30.12 3076 |  Bellarmine
3120  Ahmani Klabunde           =  -4.22      207  |   -1.66 2857 |   -2.56 3135 |  -21.93 2875 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  CHASE.THOMAS              =  -4.23      497  |   -2.21 3047 |   -2.02 3035 |  -14.13 2520 |  South Carolina St.
3122  LaNicia Parker            =  -4.25      325  |   -1.79 2909 |   -2.47 3127 |  -20.99 2833 |  UNC Asheville
3123  Jailenn Green             =  -4.26      216  |   -1.81 2928 |   -2.44 3122 |  -31.87 3103 |  Central Mich.
3124  Nseije Ortiz              =  -4.27      247  |   -2.51 3123 |   -1.76 2959 |  -22.54 2902 |  CSU Bakersfield
3125  Zara Sestan               =  -4.27      372  |   -3.68 3179 |   -0.59 2194 |  -24.82 2963 |  Charleston So.
3126  Keona McGee               =  -4.31      344  |   -1.70 2876 |   -2.62 3140 |  -27.37 3016 |  Chicago St.
3127  Genesis Schneeberg        =  -4.35      263  |   -2.25 3061 |   -2.10 3056 |  -24.20 2944 |  Campbell
3128  DeAvion Wilson            =  -4.35      322  |   -2.03 3002 |   -2.32 3097 |  -35.52 3131 |  Texas Southern
3129  Jayla Cornelius           =  -4.39      287  |   -1.84 2939 |   -2.55 3134 |  -38.65 3157 |  Texas Southern
3130  Alana Powell              =  -4.40      321  |   -2.48 3112 |   -1.92 3015 |  -28.90 3054 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Gabby Sweeney             =  -4.40      184  |   -2.84 3148 |   -1.56 2881 |  -18.92 2739 |  Rider
3132  Jahzara Leamon            =  -4.40      119  |   -2.35 3094 |   -2.05 3045 |  -47.31 3181 |  Morgan St.
3133  Courtney Swider           =  -4.44      176  |   -2.17 3038 |   -2.27 3091 |  -25.72 2984 |  Wofford
3134  Abigail Shoff             =  -4.44      308  |   -2.45 3111 |   -1.99 3029 |  -20.76 2820 |  Saint Mary's (CA)
3135  Skye Pepp                 =  -4.44      357  |   -2.87 3149 |   -1.57 2888 |  -28.77 3053 |  Delaware St.
3136  Gabrielle Edo             =  -4.44      228  |   -2.82 3146 |   -1.62 2902 |  -35.79 3136 |  LSU New Orleans
3137  Zainab Olalekan           =  -4.45      187  |   -1.62 2832 |   -2.83 3154 |  -18.97 2746 |  UTEP
3138  Micah Cooper              =  -4.46      240  |   -1.17 2580 |   -3.29 3175 |  -32.73 3109 |  Southeastern La.
3139  Dzenifera Rieksta         =  -4.49      240  |   -2.14 3034 |   -2.35 3102 |  -31.95 3104 |  Northern Ky.
3140  Violeta Rojas             =  -4.49      227  |   -2.83 3147 |   -1.66 2920 |  -31.49 3092 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Becca Milon               =  -4.50      247  |   -2.26 3063 |   -2.24 3086 |  -26.58 3006 |  Northwestern St.
3142  Mahogany Cottingham       =  -4.52      245  |   -3.94 3182 |   -0.58 2184 |  -33.01 3111 |  Delaware St.
3143  Taylor Crawford           =  -4.59      138  |   -1.71 2880 |   -2.89 3159 |  -37.12 3149 |  Mississippi Val.
3144  Mihjae Hayes              =  -4.64      378  |   -1.82 2929 |   -2.82 3153 |  -28.39 3042 |  Morgan St.
3145  Rylee Sagester            =  -4.68      279  |   -1.22 2614 |   -3.46 3178 |  -22.34 2894 |  Wright St.
3146  Jada Johnson              =  -4.70      102  |   -0.96 2418 |   -3.74 3181 |  -49.92 3184 |  Wagner
3147  Valentina Saric           =  -4.70      283  |   -3.72 3181 |   -0.99 2550 |  -30.87 3085 |  Mount St. Mary's
3148  Lauren Cummings           =  -4.73      224  |   -2.10 3022 |   -2.63 3141 |  -33.31 3114 |  Charleston So.
3149  Alisha Nunley             =  -4.74      226  |   -3.33 3173 |   -1.41 2806 |  -43.32 3175 |  Southern U.
3150  Chloe Crawford            =  -4.76      173  |   -2.28 3068 |   -2.48 3131 |  -41.19 3168 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Iva Cholakoska            =  -4.77      230  |   -2.30 3072 |   -2.47 3129 |  -32.33 3106 |  Charleston So.
3152  Kaylie Carr               =  -4.79      193  |   -2.90 3152 |   -1.89 3010 |  -37.34 3150 |  Prairie View
3153  Alivia Landy              =  -4.79      248  |   -4.14 3183 |   -0.65 2265 |  -34.35 3125 |  Wagner
3154  Telynn Lee-Rose           =  -4.84      360  |   -2.91 3155 |   -1.92 3014 |  -28.14 3034 |  Mississippi Val.
3155  Eva Andrews               =  -4.88      277  |   -2.15 3036 |   -2.73 3149 |  -31.18 3088 |  Mount St. Mary's
3156  Agatha Agba               =  -4.95      185  |   -2.48 3114 |   -2.47 3130 |  -39.27 3160 |  Wagner
3157  Janna Dauer               =  -5.00      136  |   -2.88 3151 |   -2.12 3060 |  -46.56 3179 |  Wagner
3158  Jalyn Moore               =  -5.01      301  |   -2.42 3104 |   -2.59 3138 |  -27.56 3022 |  Niagara
3159  Shiriah Harris            =  -5.02      178  |   -3.03 3161 |   -1.99 3030 |  -30.52 3079 |  Gardner-Webb
3160  Ja'la Douglas             =  -5.08      317  |   -2.43 3108 |   -2.65 3142 |  -31.03 3086 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jillian Dingler           =  -5.08      411  |   -3.39 3175 |   -1.69 2933 |  -17.54 2688 |  Central Conn. St.
3162  Destinie Gordon           =  -5.08      367  |   -2.31 3075 |   -2.77 3151 |  -29.52 3067 |  LSU New Orleans
3163  Joi Williams              =  -5.25      288  |   -3.69 3180 |   -1.56 2880 |  -26.00 2992 |  Merrimack
3164  Eboni Clay                =  -5.28      369  |   -3.60 3177 |   -1.68 2930 |  -31.79 3101 |  N.C. Central
3165  Bryana Block              =  -5.31      412  |   -3.65 3178 |   -1.65 2919 |  -28.48 3046 |  Mississippi Val.
3166  Saray White               =  -5.31      154  |   -2.14 3035 |   -3.17 3174 |  -27.89 3028 |  CSUN
3167  Sophia Edwin              =  -5.37      418  |   -2.94 3156 |   -2.44 3120 |  -28.47 3045 |  LSU New Orleans
3168  Kenya Ramsey              =  -5.41      127  |   -3.16 3168 |   -2.26 3089 |  -53.57 3185 |  Morgan St.
3169  Kaiden Kreinhagen         =  -5.41      435  |   -2.69 3135 |   -2.72 3148 |  -23.50 2929 |  Evansville
3170  Sydnei Marshall           =  -5.46      383  |   -1.84 2945 |   -3.62 3180 |  -29.52 3066 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Alyssa Febres             =  -5.49      246  |   -2.35 3091 |   -3.14 3171 |  -28.24 3037 |  Presbyterian
3172  Shrouq Amer               =  -5.49      349  |   -3.09 3165 |   -2.40 3113 |  -33.34 3115 |  N.C. Central
3173  Sierra Patricio           =  -5.53      253  |   -2.81 3144 |   -2.72 3147 |  -29.95 3074 |  Saint Peter's
3174  Grace Strickland          =  -5.54      263  |   -3.10 3167 |   -2.45 3124 |  -41.57 3169 |  Texas Southern
3175  Sami Mancini              =  -5.65      233  |   -1.78 2907 |   -3.87 3183 |  -33.05 3112 |  Utah St.
3176  Jada Morgan               =  -5.68      178  |   -2.82 3145 |   -2.86 3157 |  -45.79 3178 |  Alcorn
3177  Victoria Morris           =  -5.80      466  |   -2.72 3138 |   -3.08 3166 |  -29.53 3068 |  N.C. Central
3178  Sofia Ekh                 =  -5.93      387  |   -3.18 3170 |   -2.75 3150 |  -28.09 3033 |  Charleston So.
3179  Jisca Bila                =  -5.99      193  |   -2.90 3153 |   -3.08 3167 |  -40.56 3165 |  Niagara
3180  Mia Carter                =  -6.14      266  |   -3.09 3166 |   -3.04 3164 |  -32.26 3105 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Chardae Rumph             =  -6.16      198  |   -3.04 3162 |   -3.12 3169 |  -41.96 3170 |  Morgan St.
3182  Joyce Mulumba             =  -6.22      254  |   -3.06 3164 |   -3.16 3173 |  -38.14 3155 |  Mississippi Val.
3183  Skylah Kemp               =  -6.30      273  |   -1.99 2989 |   -4.31 3185 |  -36.59 3144 |  Delaware St.
3184  Lana Beslic               =  -6.91      266  |   -4.24 3184 |   -2.67 3143 |  -39.44 3161 |  Wagner
3185  Marisa Gant               =  -7.18      291  |   -4.47 3185 |   -2.70 3146 |  -35.64 3133 |  Chicago St.
```
