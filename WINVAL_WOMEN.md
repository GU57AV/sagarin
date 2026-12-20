# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-19. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 19 Saturday, 2039 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 95+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.40      436  |   +6.01    3 |   +4.38    2 |  +53.26    2 |  LSU
   2  Jada Williams             =  +9.64      435  |   +5.33   11 |   +4.31    3 |  +51.81    4 |  LSU
   3  Syla Swords               =  +9.16      350  |   +5.51    9 |   +3.64   19 |  +44.55   16 |  Michigan
   4  Jayda Clark               =  +9.16      396  |   +5.54    8 |   +3.61   20 |  +40.34   33 |  Texas
   5  JuJu Watkins              =  +9.07      432  |   +4.09   42 |   +4.98    1 |  +32.26   92 |  Southern California
   6  Ajsa Sivka                =  +9.03      315  |   +5.19   14 |   +3.84    9 |  +45.56   11 |  Kentucky
   7  Olivia Olson              =  +8.80      341  |   +5.13   16 |   +3.68   17 |  +44.66   15 |  Michigan
   8  Tessa Johnson             =  +8.72      415  |   +6.14    1 |   +2.58   92 |  +32.32   91 |  South Carolina
   9  Saniyah Hall              =  +8.64      380  |   +4.82   24 |   +3.82   10 |  +34.43   71 |  Southern California
  10  Te'Yala Delfosse          =  +8.28      332  |   +5.39   10 |   +2.88   58 |  +43.56   22 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.20      336  |   +6.06    2 |   +2.14  192 |  +43.33   23 |  Texas
  12  Aubrey Galvan             =  +8.13      412  |   +5.56    7 |   +2.57   95 |  +34.51   69 |  Vanderbilt
  13  Grace Knox                =  +8.13      336  |   +4.24   35 |   +3.88    8 |  +55.39    1 |  LSU
  14  Zamareya Jones            =  +8.00      394  |   +5.11   17 |   +2.88   57 |  +34.60   67 |  Louisville
  15  Jenica Lewis              =  +7.66      372  |   +5.28   13 |   +2.38  129 |  +28.52  145 |  Notre Dame
  16  Hannah Hidalgo            =  +7.53      454  |   +5.00   20 |   +2.53  100 |  +26.88  178 |  Notre Dame
  17  Madison Booker            =  +7.50      426  |   +4.92   23 |   +2.58   93 |  +36.44   53 |  Texas
  18  Joyce Edwards             =  +7.49      358  |   +5.16   15 |   +2.33  141 |  +32.84   83 |  South Carolina
  19  Kendall Dudley            =  +7.40      295  |   +4.60   30 |   +2.79   69 |  +43.68   21 |  Michigan
  20  Tajianna Roberts          =  +7.29      422  |   +4.69   26 |   +2.60   89 |  +32.25   94 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Dallas Loughridge         =  +7.26      304  |   +4.94   22 |   +2.32  143 |  +44.14   19 |  Michigan
  22  Yuting Deng               =  +7.25      344  |   +5.74    4 |   +1.51  395 |  +28.71  142 |  Oklahoma St.
  23  Jerzy Robinson            =  +7.21      285  |   +4.19   36 |   +3.01   45 |  +35.41   60 |  South Carolina
  24  Jaloni Cambridge          =  +7.11      396  |   +5.32   12 |   +1.79  294 |  +27.44  164 |  Ohio St.
  25  Sarah Strong              =  +7.11      427  |   +3.81   56 |   +3.30   27 |  +16.12  471 |  UConn
  26  Clara Strack              =  +7.11      277  |   +3.37   91 |   +3.73   16 |  +45.18   14 |  Kentucky
  27  Jazzy Davidson            =  +7.01      418  |   +4.58   31 |   +2.43  116 |  +30.55  119 |  Southern California
  28  Avery Howell              =  +6.99      354  |   +4.78   25 |   +2.21  172 |  +32.63   87 |  Washington
  29  Bryanna Preston           =  +6.95      333  |   +4.99   21 |   +1.97  244 |  +36.97   48 |  Texas
  30  Agot Makeer               =  +6.93      356  |   +5.57    6 |   +1.36  464 |  +29.52  130 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Chloe Kitts               =  +6.87      306  |   +3.70   67 |   +3.17   34 |  +32.17   95 |  South Carolina
  32  Jadyn Wooten              =  +6.85      403  |   +4.42   33 |   +2.43  117 |  +33.83   75 |  TCU
  33  Berry Wallace             =  +6.83      296  |   +5.58    5 |   +1.25  530 |  +40.69   30 |  Illinois
  34  MiLaysia Fulwiley         =  +6.81      303  |   +3.07  116 |   +3.75   13 |  +51.21    5 |  LSU
  35  Grace Grocholski          =  +6.76      380  |   +3.87   52 |   +2.89   56 |  +28.10  154 |  Minnesota
  36  Mikayla Blakes            =  +6.75      433  |   +3.91   51 |   +2.84   66 |  +31.25  112 |  Vanderbilt
  37  Donovyn Hunter            =  +6.73      378  |   +3.43   84 |   +3.30   29 |  +23.08  264 |  UCLA
  38  Imari Berry               =  +6.72      357  |   +4.61   29 |   +2.12  197 |  +35.89   57 |  Louisville
  39  Tianna Thompson           =  +6.58      323  |   +4.14   39 |   +2.44  115 |  +37.03   45 |  Baylor
  40  Ashlynn Shade             =  +6.58      383  |   +5.01   18 |   +1.57  378 |  +17.14  443 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Trinity Turner            =  +6.53      395  |   +4.63   28 |   +1.90  265 |  +31.41  107 |  Baylor
  42  Gabby Minus               =  +6.52      319  |   +3.77   60 |   +2.75   74 |  +32.45   89 |  Tennessee
  43  Kylee Kitts               =  +6.50      323  |   +4.17   38 |   +2.33  140 |  +29.69  126 |  Ohio St.
  44  Milou van Vliet           =  +6.46      238  |   +4.06   43 |   +2.40  123 |  +26.85  179 |  Fairfield
  45  Jovana Popovic            =  +6.37      421  |   +3.13  110 |   +3.24   31 |  +15.02  512 |  UConn
  46  Riley Nelson              =  +6.36      252  |   +2.23  270 |   +4.13    4 |  +22.69  274 |  Duke
  47  Gal Raviv                 =  +6.31      438  |   +3.44   83 |   +2.87   61 |  +20.95  324 |  Miami (FL)
  48  Kennedy Smith             =  +6.28      399  |   +3.33   95 |   +2.95   51 |  +28.87  140 |  Southern California
  49  Destiny Jackson           =  +6.27      209  |   +3.77   61 |   +2.50  105 |  +49.00    6 |  Illinois
  50  Sienna Betts              =  +6.24      329  |   +2.35  247 |   +3.89    7 |  +23.70  243 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Mackenly Randolph         =  +6.23      279  |   +5.00   19 |   +1.23  547 |  +34.86   64 |  Louisville
  52  Kathy-Emma Otto           =  +6.22      232  |   +2.84  149 |   +3.38   25 |  +37.06   44 |  Michigan St.
  53  Sayvia Sellers            =  +6.21      338  |   +4.28   34 |   +1.93  257 |  +31.95   96 |  Washington
  54  ZaKiyah Johnson           =  +6.20      334  |   +3.57   76 |   +2.63   85 |  +52.53    3 |  LSU
  55  Elif Istanbulluoglu       =  +6.18      295  |   +2.60  194 |   +3.59   21 |  +35.81   58 |  Louisville
  56  Monique Bobongie          =  +6.16      299  |   +3.00  124 |   +3.16   35 |  +34.45   70 |  Michigan St.
  57  KK Arnold                 =  +6.12      360  |   +3.07  117 |   +3.05   40 |  +17.33  435 |  UConn
  58  Samyha Suffren            =  +6.03      346  |   +3.76   62 |   +2.27  154 |  +28.95  139 |  Virginia Tech
  59  Sahara Williams           =  +6.03      399  |   +3.41   88 |   +2.61   88 |  +27.39  168 |  Oklahoma
  60  LeeLee Bell               =  +6.02      359  |   +2.97  126 |   +3.06   39 |  +27.81  157 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Addy Nyemchek             =  +6.00      363  |   +3.98   45 |   +2.02  238 |  +25.65  202 |  Indiana
  62  Kaylene Smikle            =  +5.97      385  |   +3.79   57 |   +2.17  182 |  +28.12  152 |  Tennessee
  63  Laci Steele               =  +5.95      257  |   +2.06  327 |   +3.90    6 |  +29.58  127 |  Wisconsin
  64  Diana Collins             =  +5.94      276  |   +2.45  225 |   +3.49   23 |  +41.20   27 |  Kentucky
  65  Kate Koval                =  +5.88      339  |   +3.92   50 |   +1.96  249 |  +32.85   82 |  Baylor
  66  Liv McGill                =  +5.87      338  |   +4.10   41 |   +1.77  298 |  +27.20  171 |  Oklahoma St.
  67  Kennedy Blair             =  +5.87      348  |   +3.52   79 |   +2.34  133 |  +31.28  111 |  Michigan St.
  68  Laila Reynolds            =  +5.85      299  |   +2.20  278 |   +3.65   18 |  +46.69    9 |  LSU
  69  Amiah Hargrove            =  +5.84      228  |   +2.02  339 |   +3.82   11 |  +40.53   32 |  Nebraska
  70  Jacy Abii                 =  +5.83      374  |   +3.42   87 |   +2.41  122 |  +26.43  187 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Gretchen Dolan            =  +5.81      270  |   +3.56   77 |   +2.24  163 |  +40.69   29 |  Illinois
  72  Tilda Trygger             =  +5.79      292  |   +3.18  102 |   +2.61   87 |  +33.02   81 |  Washington
  73  Aaliyah Crump             =  +5.77      287  |   +2.79  155 |   +2.97   49 |  +18.52  398 |  Duke
  74  Jade Tillman              =  +5.76      221  |   +3.73   65 |   +2.03  232 |  +34.89   63 |  Ole Miss
  75  Jordyn Jackson            =  +5.75      244  |   +3.62   74 |   +2.13  196 |  +31.73  100 |  Maryland
  76  Leila Wells               =  +5.74      379  |   +2.86  144 |   +2.88   59 |  +27.43  166 |  Virginia Tech
  77  Clara Bielefeld           =  +5.72      261  |   +2.21  277 |   +3.51   22 |  +37.50   42 |  TCU
  78  Zahirah Walton            =  +5.71      343  |   +3.03  119 |   +2.69   80 |  +21.72  298 |  West Virginia
  79  Chazadi Wright            =  +5.69      396  |   +3.44   82 |   +2.25  159 |  +23.05  265 |  Iowa
  80  Addi Mack                 =  +5.67      365  |   +2.94  131 |   +2.73   76 |  +23.90  239 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Britt Prince              =  +5.63      300  |   +3.37   92 |   +2.26  157 |  +35.24   61 |  Nebraska
  82  Asia Boone                =  +5.62      302  |   +3.16  104 |   +2.46  112 |  +39.21   34 |  Kentucky
  83  Alicia Tournebize         =  +5.61      152  |   +2.83  150 |   +2.78   70 |  +47.06    8 |  South Carolina
  84  Uche Izoje                =  +5.59      376  |   +2.74  162 |   +2.85   65 |  +20.22  346 |  Syracuse
  85  Anovia Sheals             =  +5.54      451  |   +3.18  101 |   +2.36  131 |  +11.93  627 |  George Mason
  86  Favour Nwaedozi           =  +5.52      312  |   +3.52   78 |   +2.00  241 |  +28.34  148 |  Mississippi St.
  87  Taylor Stremlow           =  +5.50      256  |   +3.76   64 |   +1.75  305 |  +27.65  160 |  Iowa
  88  Alayna West               =  +5.48      343  |   +3.02  120 |   +2.46  111 |  +34.04   73 |  Alabama
  89  Emely Rodriguez           =  +5.47      313  |   +1.74  433 |   +3.74   15 |  +20.82  330 |  Syracuse
  90  Libby Fandel              =  +5.41      422  |   +3.49   81 |   +1.93  258 |  +14.51  531 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Courtney Ogden            =  +5.40      220  |   +2.02  337 |   +3.37   26 |  +42.35   26 |  Michigan
  92  Solè Williams             =  +5.40      362  |   +3.73   66 |   +1.67  337 |  +21.64  303 |  Florida St.
  93  Amarachi Kimpson          =  +5.36      396  |   +2.77  160 |   +2.59   90 |  +21.11  317 |  Miami (FL)
  94  Fadima Tall               =  +5.36      408  |   +3.95   46 |   +1.41  442 |  +12.32  612 |  Princeton
  95  Taliyah Henderson         =  +5.33      308  |   +2.14  297 |   +3.19   33 |  +26.39  189 |  Clemson
  96  Gia Cooke                 =  +5.33      371  |   +3.82   55 |   +1.51  393 |  +20.59  336 |  West Virginia
  97  Tamar Singer              =  +5.33      464  |   +1.52  518 |   +3.80   12 |  +27.53  162 |  Butler
  98  Jessica Dimaro            =  +5.32      260  |   +2.21  275 |   +3.10   38 |  +30.47  121 |  Virginia Tech
  99  McKinna Brackens          =  +5.30      385  |   +3.79   58 |   +1.50  397 |  +26.24  191 |  Arizona St.
 100  Talaysia Cooper           =  +5.27      308  |   +1.80  411 |   +3.48   24 |  +28.72  141 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Kate Harpring             =  +5.27      376  |   +2.96  128 |   +2.31  145 |  +16.18  469 |  North Carolina
 102  Allison Weidner           =  +5.26      219  |   +2.87  141 |   +2.39  127 |  +38.78   36 |  Nebraska
 103  Zya Vann                  =  +5.25      303  |   +3.17  103 |   +2.07  215 |  +36.52   50 |  Texas
 104  Jessie-May Hall           =  +5.22      279  |   +4.51   32 |   +0.71  902 |  +31.83   97 |  TCU
 105  Zakiya Stephenson         =  +5.15      372  |   +2.15  294 |   +3.00   46 |  +17.29  437 |  James Madison
 106  Jada Eads                 =  +5.13      339  |   +2.81  151 |   +2.32  144 |  +24.67  226 |  Tennessee
 107  Amari Whiting             =  +5.06      298  |   +1.77  427 |   +3.29   30 |  +24.87  220 |  Iowa
 108  Brooklyn Stewart          =  +5.06      300  |   +2.96  127 |   +2.10  202 |  +29.24  132 |  Oklahoma
 109  Toby Fournier             =  +5.03      244  |   +2.01  343 |   +3.02   42 |  +18.54  396 |  Duke
 110  Sara Sambolic             =  +5.03      163  |   +2.79  156 |   +2.23  168 |  +40.73   28 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Alana Obianozie           =  +5.01      308  |   +2.07  323 |   +2.95   52 |  +23.60  245 |  Louisiana Tech
 112  Lizzy Spaight             =  +5.01      159  |   +2.72  169 |   +2.29  149 |  +45.25   13 |  Texas
 113  Clara Silva               =  +5.01      339  |   +2.85  146 |   +2.16  187 |  +31.70  101 |  TCU
 114  Theryn Hallock            =  +5.00      277  |   +2.52  211 |   +2.48  108 |  +31.81   98 |  Michigan St.
 115  Kailey Woolston           =  +4.98      410  |   +2.87  140 |   +2.11  199 |  +20.81  331 |  BYU
 116  Devin Coppinger           =  +4.96      337  |   +3.83   53 |   +1.12  610 |  +29.11  137 |  Washington
 117  Ava Watson                =  +4.94      360  |   +2.53  209 |   +2.41  120 |  +23.68  244 |  Ohio St.
 118  Shaila Nde                =  +4.91      427  |   +2.58  201 |   +2.34  138 |  +19.20  374 |  Kansas St.
 119  Savannah Swords           =  +4.91      271  |   +3.22   99 |   +1.68  328 |  +36.07   55 |  Kentucky
 120  Ava Heiden                =  +4.91      293  |   +1.93  362 |   +2.97   48 |  +25.18  212 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  KK Bransford              =  +4.90      326  |   +2.43  229 |   +2.47  109 |  +20.97  323 |  UCLA
 122  Gisella Maul              =  +4.90      308  |   +3.12  112 |   +1.77  297 |  +25.14  215 |  California
 123  Ahnay Adams               =  +4.89      381  |   +2.65  180 |   +2.23  167 |  +20.70  334 |  Miami (FL)
 124  McKenna Woliczko          =  +4.88      310  |   +4.19   37 |   +0.69  920 |  +25.35  208 |  Iowa
 125  Natalie Kussow            =  +4.87      371  |   +3.76   63 |   +1.11  619 |  +25.66  201 |  Minnesota
 126  Tara Daye                 =  +4.84      395  |   +3.20  100 |   +1.63  351 |  +23.43  251 |  Rutgers
 127  Ashlyn Watkins            =  +4.82      263  |   +2.32  254 |   +2.51  104 |  +30.50  120 |  South Carolina
 128  Madison St. Rose          =  +4.80      391  |   +4.63   27 |   +0.17 1425 |  +24.30  231 |  Notre Dame
 129  Taissa Queiroz            =  +4.79      274  |   +1.84  394 |   +2.95   50 |  +21.02  321 |  North Carolina
 130  Jordan Lee                =  +4.78      395  |   +2.63  187 |   +2.15  188 |  +26.93  177 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Moore             =  +4.78      283  |   +2.56  205 |   +2.22  171 |  +26.17  192 |  Tennessee
 132  Me'Arah O'Neal            =  +4.77      266  |   +1.91  370 |   +2.86   62 |  +40.57   31 |  Kentucky
 133  Laila Hull                =  +4.77      249  |   +2.50  216 |   +2.27  155 |  +22.03  287 |  North Carolina
 134  Lety Vasconcelos          =  +4.75      173  |   +1.75  432 |   +2.99   47 |  +45.45   12 |  Illinois
 135  Madison Morson            =  +4.74      306  |   +1.72  435 |   +3.02   44 |  +25.95  196 |  Arizona St.
 136  Daniela Abies             =  +4.74      356  |   +3.12  111 |   +1.61  355 |  +20.23  345 |  St. John's (NY)
 137  Naomi Jones               =  +4.71      265  |   +2.91  135 |   +1.80  292 |  +32.66   85 |  Alabama
 138  Aaliyah Chavez            =  +4.69      354  |   +2.14  299 |   +2.56   96 |  +20.74  333 |  Oklahoma
 139  Cassie Gallagher          =  +4.68      393  |   +2.62  189 |   +2.06  219 |  +10.38  701 |  Marshall
 140  Natalie Potts             =  +4.65      231  |   +3.13  108 |   +1.51  392 |  +36.46   52 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jada Richard              =  +4.63      332  |   +2.36  244 |   +2.28  152 |  +26.34  190 |  Ole Miss
 142  Aaliyah Guyton            =  +4.62      254  |   +3.83   54 |   +0.79  843 |  +36.83   49 |  Illinois
 143  Lena Girardi              =  +4.61      356  |   +2.80  153 |   +1.81  290 |  +20.79  332 |  Utah
 144  Maddie Webber             =  +4.61      244  |   +3.36   93 |   +1.25  533 |  +37.78   40 |  Illinois
 145  Karlee White              =  +4.60      386  |   +3.40   89 |   +1.21  566 |   +8.30  826 |  Harvard
 146  Sara Okeke                =  +4.56      296  |   +4.11   40 |   +0.45 1133 |  +31.45  106 |  Southern California
 147  Desiree Wooten            =  +4.54      458  |   +2.81  152 |   +1.74  310 |  +11.27  655 |  NC State
 148  Alex-Anne Bessette        =  +4.49      241  |   +3.23   98 |   +1.26  526 |  +23.08  263 |  Iowa St.
 149  Naomi White               =  +4.48      345  |   +2.59  195 |   +1.89  267 |  +23.33  254 |  Tennessee
 150  Lanie Grant               =  +4.48      349  |   +3.93   49 |   +0.55 1054 |  +29.53  129 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Maya Makalusky            =  +4.48      289  |   +2.87  143 |   +1.61  356 |  +27.68  159 |  Indiana
 152  Skye Belker               =  +4.45      402  |   +1.64  474 |   +2.81   67 |  +11.59  642 |  Princeton
 153  Sophia Vital              =  +4.44      396  |   +2.34  251 |   +2.10  200 |  +15.32  498 |  Rhode Island
 154  Madison Francis           =  +4.43      338  |   +3.63   72 |   +0.80  840 |  +24.51  229 |  Mississippi St.
 155  Anna Minaeva              =  +4.42      232  |   +2.11  309 |   +2.31  146 |  +44.37   17 |  LSU
 156  Tianna Chambers           =  +4.41      333  |   +2.37  242 |   +2.04  226 |  +31.35  109 |  Alabama
 157  Tzoana Tampakou           =  +4.39      260  |   +1.93  366 |   +2.46  110 |  +23.12  260 |  Kansas St.
 158  Gina Garcia               =  +4.37      432  |   +3.03  118 |   +1.34  479 |  +18.19  411 |  Kansas St.
 159  Ayla McDowell             =  +4.36      106  |   +1.97  353 |   +2.39  128 |  +47.90    7 |  South Carolina
 160  Ryann Bennett             =  +4.35      237  |   +3.62   73 |   +0.73  891 |  +29.18  135 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Edina Strausz             =  +4.35      317  |   +1.81  405 |   +2.54   97 |  +23.84  240 |  Tulane
 162  Blanca Quinonez           =  +4.35      303  |   +1.32  614 |   +3.02   43 |  +13.60  566 |  UConn
 163  Brihanna Crittendon       =  +4.34      210  |   +1.04  749 |   +3.30   28 |  +36.50   51 |  Texas
 164  Ace Austin                =  +4.33      461  |   +3.39   90 |   +0.95  735 |  +27.43  165 |  Alabama
 165  Mackenzie Nelson          =  +4.33      386  |   +0.28 1289 |   +4.05    5 |  +21.84  293 |  Clemson
 166  Bri McDaniel              =  +4.33      286  |   +1.97  355 |   +2.36  130 |  +19.70  358 |  Maryland
 167  Timea Gardiner            =  +4.32      301  |   +2.79  157 |   +1.53  385 |  +21.77  295 |  UCLA
 168  Kate Sears                =  +4.31      317  |   +2.99  125 |   +1.32  490 |  +26.64  182 |  Virginia Tech
 169  Amori Jarrett             =  +4.29      248  |   +2.21  274 |   +2.08  212 |  +19.58  361 |  Rhode Island
 170  Nunu Agara                =  +4.28      330  |   +1.39  584 |   +2.89   54 |  +21.23  314 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Saniya Jackson            =  +4.28      402  |   +1.83  397 |   +2.45  113 |  +27.04  175 |  Butler
 172  Rashunda Jones            =  +4.24      396  |   +2.58  198 |   +1.66  340 |  +24.12  232 |  Arizona St.
 173  Chyra Evans               =  +4.24      306  |   +2.17  290 |   +2.08  213 |  +21.55  308 |  Utah
 174  Reese Beaty               =  +4.23      361  |   +2.63  186 |   +1.60  366 |  +23.38  253 |  Mississippi St.
 175  Kennedy Fauntleroy        =  +4.22      367  |   +2.93  133 |   +1.29  509 |  +22.09  286 |  Tennessee
 176  Chloe Briggs              =  +4.18      385  |   +2.00  346 |   +2.19  179 |  +11.38  651 |  California Baptist
 177  Isimenme Ozzy-Momodu      =  +4.17      225  |   +2.63  184 |   +1.54  383 |  +29.91  125 |  Oklahoma
 178  Kennedie Shuler           =  +4.17      363  |   +3.01  123 |   +1.16  586 |   +9.28  770 |  Oregon St.
 179  Claire Johnson            =  +4.16      330  |   +2.66  179 |   +1.50  404 |  +17.35  432 |  Murray St.
 180  Brinley Cannon            =  +4.15      348  |   +2.40  236 |   +1.75  303 |  +20.90  328 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kennedy Cambridge         =  +4.15      381  |   +1.00  773 |   +3.15   37 |  +22.18  285 |  Ohio St.
 182  Ashley Sofilkanich        =  +4.14      184  |   +1.90  373 |   +2.24  166 |  +42.81   24 |  Michigan
 183  Mia Woolfolk              =  +4.14      336  |   +2.10  311 |   +2.03  231 |  +29.34  131 |  Vanderbilt
 184  Ari Long                  =  +4.14      455  |   +2.46  223 |   +1.68  330 |  +14.77  520 |  Oregon
 185  Madison Greene            =  +4.13      257  |   +1.80  415 |   +2.34  136 |  +31.79   99 |  Vanderbilt
 186  Brooklyn Meyer            =  +4.12      278  |   +3.95   47 |   +0.18 1415 |   +5.44 1044 |  South Dakota St.
 187  Jess-Mine Zodia           =  +4.12      241  |   +1.78  421 |   +2.34  134 |  +21.64  302 |  Miami (FL)
 188  Hilke Feldrappe           =  +4.12      391  |   +1.45  551 |   +2.68   82 |   +9.54  752 |  Columbia
 189  Judit Valero              =  +4.11      368  |   +0.88  859 |   +3.23   32 |  +28.02  155 |  Butler
 190  Avary Cain                =  +4.09      417  |   +2.95  130 |   +1.14  596 |  +15.62  487 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Audi Crooks               =  +4.09      348  |   +2.57  203 |   +1.52  390 |  +22.87  271 |  Oklahoma St.
 192  Qadence Samuels           =  +4.09      425  |   +2.71  170 |   +1.37  460 |  +10.17  712 |  NC State
 193  Reese Ross                =  +4.08      339  |   +2.72  168 |   +1.36  466 |  +30.08  122 |  Baylor
 194  Lara Somfai               =  +4.07      311  |   +2.11  308 |   +1.96  248 |  +31.64  102 |  TCU
 195  Taylor Feldman            =  +4.07      158  |   +1.98  352 |   +2.09  204 |  +25.56  204 |  High Point
 196  Mykelle Richards          =  +4.06      183  |   +1.21  665 |   +2.85   64 |  +37.02   46 |  Alabama
 197  Malia Samuels             =  +4.04      368  |   +1.94  360 |   +2.09  203 |  +22.51  279 |  Indiana
 198  Rylie Theuerkauf          =  +4.04      294  |   +2.15  295 |   +1.89  268 |  +27.06  173 |  Tennessee
 199  Emilee Skinner            =  +4.02      199  |   +2.16  291 |   +1.86  278 |  +17.16  441 |  Duke
 200  Kennadi Williams          =  +4.02      214  |   +1.21  661 |   +2.80   68 |  +34.97   62 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kennedy Simpson           =  +4.01      218  |   +2.06  328 |   +1.95  250 |  +31.18  113 |  Tulane
 202  Ayanna-Sarai Darrington   =  +4.01      194  |   +2.16  293 |   +1.84  282 |  +31.16  114 |  Arizona St.
 203  Julia Scott               =  +4.00      194  |   +2.61  191 |   +1.40  449 |  +29.56  128 |  Clemson
 204  Aniya Trent               =  +4.00      317  |   +2.50  218 |   +1.50  400 |  +25.89  198 |  Virginia Tech
 205  Meredith Venner           =  +3.99      230  |   +3.01  122 |   +0.97  709 |  +31.36  108 |  Pittsburgh
 206  Giselle Janowski          =  +3.97      212  |   +1.78  418 |   +2.19  178 |  +25.57  203 |  Wisconsin
 207  Ja'Mia Harris             =  +3.95      308  |   +1.10  709 |   +2.85   63 |  +16.83  449 |  Auburn
 208  Delaney Thomas            =  +3.93      238  |   +1.91  368 |   +2.02  237 |  +16.60  457 |  Duke
 209  Melissa Guillet           =  +3.93      274  |   +3.52   80 |   +0.41 1171 |  +24.84  222 |  Mississippi St.
 210  Fliss Henderson           =  +3.90      358  |   +2.34  249 |   +1.55  381 |   +7.95  855 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Diawna Carter-Hartley     =  +3.89      245  |   +2.66  177 |   +1.23  548 |  +12.99  588 |  Xavier
 212  Ambrosia Cole             =  +3.89      394  |   +1.48  536 |   +2.41  121 |  +14.41  537 |  Texas Tech
 213  Logan Nissley             =  +3.88      162  |   +2.89  136 |   +0.99  699 |  +34.20   72 |  Nebraska
 214  Carys Baker               =  +3.87      315  |   +1.80  407 |   +2.07  216 |  +31.31  110 |  Louisville
 215  Olivia Hutcherson         =  +3.87      373  |   +1.61  488 |   +2.26  156 |   +9.93  726 |  Princeton
 216  Caliyah DeVillasee        =  +3.86      390  |   +2.55  207 |   +1.32  493 |  +11.30  654 |  Cincinnati
 217  Alexia Weaver             =  +3.86      365  |   +2.07  324 |   +1.79  293 |  +18.05  415 |  Louisiana Tech
 218  Autumn Fleary             =  +3.85      249  |   +2.18  288 |   +1.68  331 |  +16.30  465 |  Duke
 219  Mara Braun                =  +3.85      381  |   +2.92  134 |   +0.93  749 |  +23.60  246 |  Minnesota
 220  Jordan Marshall           =  +3.81      349  |   +1.04  746 |   +2.77   71 |  +19.60  360 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Kylie Torrence            =  +3.81      291  |   +1.12  697 |   +2.69   79 |  +31.58  103 |  Alabama
 222  Khamil Pierre             =  +3.81      433  |   +3.13  109 |   +0.68  927 |  +10.18  709 |  NC State
 223  Bella Hines               =  +3.81      259  |   +1.77  426 |   +2.04  229 |  +33.25   79 |  TCU
 224  Elsa Lemmilä              =  +3.80      308  |   +1.05  744 |   +2.75   75 |  +23.56  249 |  Ohio St.
 225  Shawnee Nordstrom         =  +3.79      311  |   +2.57  204 |   +1.22  557 |  +13.56  568 |  LMU (CA)
 226  Meredith Mayes            =  +3.79      154  |   +2.20  281 |   +1.59  368 |  +24.71  225 |  Abilene Christian
 227  Nevaeh Jackson            =  +3.79      430  |   +1.71  447 |   +2.08  209 |  +26.02  194 |  Butler
 228  Sienna Harvey             =  +3.78      407  |   +1.69  450 |   +2.08  207 |  +15.78  482 |  Iowa St.
 229  Justine Loubens           =  +3.78      101  |   +1.70  448 |   +2.08  211 |  +44.02   20 |  South Carolina
 230  Tanja Valancic            =  +3.77      359  |   +2.45  227 |   +1.33  486 |   +2.76 1262 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sophie Burrows            =  +3.77      269  |   +3.65   71 |   +0.11 1482 |  +18.90  381 |  North Carolina
 232  Mary Moses Amaniyo        =  +3.75      297  |   +1.27  637 |   +2.49  107 |   +9.82  732 |  UTEP
 233  Taliah Scott              =  +3.75      382  |   +3.16  105 |   +0.59 1008 |  +27.52  163 |  Baylor
 234  Lola Donez                =  +3.74      275  |   +1.40  574 |   +2.34  135 |  +19.38  366 |  Fresno St.
 235  Lola Lampley              =  +3.74      210  |   +1.77  425 |   +1.97  245 |  +42.80   25 |  LSU
 236  Shay Bollin               =  +3.73      218  |   +2.10  314 |   +1.64  350 |  +25.99  195 |  Wisconsin
 237  Mia Pauldo                =  +3.73      480  |   +2.76  161 |   +0.97  717 |  +19.37  368 |  Rutgers
 238  Mecailin Marshall         =  +3.73      266  |   +2.23  271 |   +1.50  399 |  +18.80  391 |  Colorado
 239  Kennedy Klick             =  +3.73      191  |   +3.02  121 |   +0.70  908 |  +28.49  147 |  Minnesota
 240  Lay Fantroy               =  +3.73      329  |   +1.39  585 |   +2.34  137 |  +24.06  233 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ny'Ceara Pryor            =  +3.72      411  |   +2.38  237 |   +1.34  476 |  +17.54  426 |  St. John's (NY)
 242  Fatou Diakite             =  +3.72      299  |   +2.80  154 |   +0.93  753 |  +17.47  429 |  South Fla.
 243  Lucia Yenes               =  +3.72      278  |   +2.95  129 |   +0.77  866 |  +13.35  572 |  San Francisco
 244  Aliyahna Morris           =  +3.71      363  |   +2.50  215 |   +1.21  565 |  +10.47  693 |  Arizona
 245  Kymora Johnson            =  +3.71      420  |   +3.61   75 |   +0.10 1493 |  +11.34  652 |  Virginia
 246  Jasmine Brown-Hagger      =  +3.70      240  |   +2.12  301 |   +1.58  375 |  +36.99   47 |  Illinois
 247  Hannah Chicken            =  +3.70      301  |   +1.77  424 |   +1.93  256 |  +17.06  447 |  Illinois St.
 248  Olivia Vukosa             =  +3.70      203  |   +0.55 1086 |   +3.15   36 |  +16.80  452 |  UConn
 249  Meghan Andersen           =  +3.70      378  |   +2.52  213 |   +1.18  578 |  +12.27  614 |  Fairfield
 250  Cearah Parchment          =  +3.69      166  |   +2.65  181 |   +1.05  652 |  +38.28   38 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Laia Conesa               =  +3.69      310  |   +2.59  196 |   +1.10  624 |  +19.88  352 |  Utah
 252  Kiyomi McMiller           =  +3.69      283  |   +2.05  330 |   +1.64  348 |  +12.63  598 |  Florida
 253  Gianna Corbitt            =  +3.69      288  |   +1.41  566 |   +2.27  153 |  +20.06  350 |  Miami (FL)
 254  Adriana Díaz              =  +3.68      198  |   +3.66   70 |   +0.02 1558 |  +26.52  186 |  Ohio St.
 255  Tori Oehrlein             =  +3.68      231  |   +3.42   86 |   +0.25 1336 |  +26.55  185 |  Minnesota
 256  Camille Williams          =  +3.67      128  |   +2.84  148 |   +0.83  811 |  +44.33   18 |  TCU
 257  Stailee Heard             =  +3.67      400  |   +2.72  167 |   +0.95  736 |  +20.58  337 |  Oklahoma St.
 258  Savannah Catalon          =  +3.67      463  |   +1.49  530 |   +2.17  183 |   +5.77 1021 |  Seton Hall
 259  Leah Macy                 =  +3.65      420  |   +2.12  303 |   +1.53  388 |  +21.63  304 |  Notre Dame
 260  Maddi Stewart             =  +3.64      163  |   +0.99  781 |   +2.65   84 |  +37.88   39 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Lili Krasovec             =  +3.64      329  |   +1.10  713 |   +2.54   98 |  +27.90  156 |  Butler
 262  Danyella Mporokoso        =  +3.64      306  |   +3.69   68 |   -0.05 1631 |  +17.36  431 |  Illinois St.
 263  Nya Smith                 =  +3.63      397  |   +2.27  262 |   +1.37  463 |  +18.49  400 |  Georgia
 264  Jordan Speiser            =  +3.63      360  |   +2.33  252 |   +1.31  499 |  +22.37  281 |  Oklahoma
 265  Claire O'Connor           =  +3.63      193  |   +2.21  276 |   +1.42  433 |  +22.33  283 |  Colorado
 266  Ariyana Cradle            =  +3.62      217  |   +1.80  410 |   +1.82  286 |  +31.10  115 |  Louisville
 267  Taryn Barbot              =  +3.61      417  |   +2.63  188 |   +0.99  701 |  +23.11  261 |  Pittsburgh
 268  Trinity Jones             =  +3.61      296  |   +0.88  855 |   +2.72   77 |  +20.37  343 |  Maryland
 269  Kennedy Sanders           =  +3.59      280  |   +2.11  305 |   +1.47  416 |  +18.31  406 |  Colorado
 270  Ashlyn Koupal             =  +3.58      219  |   +2.61  192 |   +0.98  705 |  +32.25   93 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Kenzie Hare               =  +3.56      385  |   +2.20  279 |   +1.36  467 |  +21.41  310 |  Indiana
 272  Vernell Atamah            =  +3.55      196  |   +1.87  387 |   +1.69  324 |  +37.75   41 |  Vanderbilt
 273  Taryn Sides               =  +3.55      491  |   +0.62 1037 |   +2.93   53 |  +15.99  475 |  Kansas St.
 274  Evalyse Cole              =  +3.54      287  |   +0.92  829 |   +2.61   86 |   +7.86  861 |  Toledo
 275  Oluchi Okananwa           =  +3.53      323  |   +2.94  132 |   +0.59 1005 |  +18.85  386 |  Maryland
 276  Divine Tumba              =  +3.52      202  |   +1.96  356 |   +1.57  377 |  +22.90  270 |  West Virginia
 277  Jhai Johnson              =  +3.50      213  |   +1.81  403 |   +1.68  329 |  +33.07   80 |  Vanderbilt
 278  Addison Harris            =  +3.49      210  |   -0.25 1767 |   +3.74   14 |  +10.12  721 |  Montana St.
 279  Filipa Barros             =  +3.49      363  |   +2.54  208 |   +0.94  740 |  +17.64  423 |  Utah
 280  Camdyn Nelson             =  +3.48      438  |   +2.88  138 |   +0.60  995 |   +8.14  840 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Zoe Best                  =  +3.47      299  |   +1.41  569 |   +2.06  222 |   +7.38  898 |  Charlotte
 282  Ruby Perkins              =  +3.46      342  |   +1.02  763 |   +2.45  114 |  +21.10  318 |  California
 283  Rachael Okokoh            =  +3.46      176  |   +0.80  905 |   +2.66   83 |  +32.76   84 |  Ole Miss
 284  Marya Boiko               =  +3.46      146  |   +1.37  593 |   +2.08  206 |  +35.99   56 |  Maryland
 285  Rusne Augustinaite        =  +3.45      248  |   +1.19  670 |   +2.26  158 |  +24.80  223 |  Clemson
 286  Addison Baxter            =  +3.45      318  |   +1.53  516 |   +1.92  259 |  +13.15  583 |  Miami (OH)
 287  Nevaeh Foster             =  +3.43      329  |   +1.35  601 |   +2.08  210 |  +12.59  600 |  UIC
 288  Marta Llompart            =  +3.43      405  |   +2.20  280 |   +1.23  550 |  +13.20  582 |  Houston
 289  Anaya Hardy               =  +3.43      345  |   +1.57  498 |   +1.86  277 |  +21.70  299 |  Notre Dame
 290  Shania James              =  +3.41      352  |   +1.22  657 |   +2.19  177 |  +12.69  596 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Janeya Grant              =  +3.41      319  |   +1.00  775 |   +2.41  119 |  +18.84  387 |  St. John's (NY)
 292  Madison O'Connor          =  +3.40      154  |   +0.72  959 |   +2.68   81 |  +14.77  521 |  Montana St.
 293  Nevaeh Thomas             =  +3.40      342  |   +2.33  253 |   +1.07  641 |  +15.55  490 |  Illinois St.
 294  Tatum Greene              =  +3.39      323  |   +1.33  612 |   +2.06  220 |  +20.06  349 |  Florida St.
 295  Savannah Henderson        =  +3.39      305  |   +2.85  147 |   +0.54 1063 |  +20.83  329 |  Florida St.
 296  Ellie Brueggemann         =  +3.38      212  |   +4.04   44 |   -0.66 2245 |  +23.26  255 |  Oklahoma St.
 297  Brooke Moore              =  +3.37      205  |   +1.41  570 |   +1.96  247 |  +24.49  230 |  St. John's (NY)
 298  Milan Brown               =  +3.36      350  |   +0.66 1004 |   +2.70   78 |  +17.25  439 |  Georgia
 299  Ayanna Franks             =  +3.35      330  |   +2.08  320 |   +1.28  516 |   +6.90  943 |  Massachusetts
 300  Brooke Quarles-Daniels    =  +3.33      107  |   +1.37  594 |   +1.96  246 |  +39.02   35 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Rhyan Mogel               =  +3.33      304  |   +1.31  622 |   +2.02  236 |  +12.45  606 |  Portland
 302  Jessica Peterson          =  +3.32      301  |   +0.74  949 |   +2.58   91 |  +15.21  503 |  Auburn
 303  Sofia Ceppellotti         =  +3.31      372  |   +2.09  317 |   +1.22  555 |  +22.94  268 |  Texas St.
 304  Jade Weathersby           =  +3.31      205  |   +1.83  396 |   +1.48  411 |  +13.34  575 |  Florida
 305  Brynn McGaughy            =  +3.31      290  |   +2.50  217 |   +0.81  832 |  +28.12  153 |  Washington
 306  Emma Risch                =  +3.30      278  |   +2.18  286 |   +1.12  611 |  +19.56  362 |  Florida St.
 307  Erica Gribble             =  +3.30       99  |   +2.19  283 |   +1.11  614 |  +33.52   78 |  Virginia
 308  Olivia Jones              =  +3.30      379  |   +2.49  221 |   +0.81  833 |   +6.98  933 |  Harvard
 309  Zennia Thomas             =  +3.29      271  |   +2.42  230 |   +0.87  787 |  +24.72  224 |  Rutgers
 310  Talexa Weeter             =  +3.29      176  |   +1.28  631 |   +2.01  239 |  +28.34  149 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Elodie Lutbert            =  +3.29      335  |   +2.21  273 |   +1.07  638 |  +14.68  523 |  Houston
 312  Lainie Douglas            =  +3.28      297  |   +2.30  257 |   +0.97  712 |  +11.20  657 |  Missouri St.
 313  Alicia Newell             =  +3.26      353  |   +1.85  390 |   +1.41  438 |   +7.15  912 |  George Washington
 314  Trista Fayta              =  +3.26      352  |   +2.10  315 |   +1.16  585 |  +14.65  524 |  Illinois St.
 315  Jana El Alfy              =  +3.25      152  |   +1.55  502 |   +1.70  322 |  +21.69  300 |  UConn
 316  Jailyn Banks              =  +3.25      290  |   +1.31  620 |   +1.93  255 |  +18.82  389 |  Georgia
 317  Jess Ross                 =  +3.23      275  |   +1.99  349 |   +1.24  539 |   +7.23  909 |  Massachusetts
 318  Kierra Morrow             =  +3.22      249  |   +0.89  850 |   +2.33  139 |  +10.48  691 |  Elon
 319  Aneisha Scott             =  +3.22      385  |   +2.87  139 |   +0.35 1228 |  +15.27  499 |  Richmond
 320  Keziah Lofton             =  +3.21      100  |   +1.01  765 |   +2.20  176 |  +46.51   10 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Dakota Howard             =  +3.20      270  |   +1.05  738 |   +2.14  191 |  +20.99  322 |  Georgia
 322  Kaleo Anderson            =  +3.19      242  |   +1.15  683 |   +2.05  225 |  +25.14  218 |  Virginia Tech
 323  Kalysta Martin            =  +3.19      223  |   +1.52  519 |   +1.67  336 |  +10.85  674 |  North Texas
 324  Khyala Ngodu              =  +3.19      287  |   +1.57  495 |   +1.62  354 |  +18.64  393 |  West Virginia
 325  Aryss Macktoon            =  +3.18      177  |   +1.40  577 |   +1.79  295 |  +26.65  181 |  Mississippi St.
 326  Meeyah Green              =  +3.17      179  |   +2.16  292 |   +1.01  685 |  +27.29  170 |  Clemson
 327  Arisa Ihara               =  +3.16      330  |   +2.69  174 |   +0.47 1118 |  +16.58  458 |  Richmond
 328  Fatmata Janneh            =  +3.16      313  |   +2.41  232 |   +0.74  881 |  +22.83  272 |  Tennessee
 329  Prasayus Notoa            =  +3.16      334  |   +1.84  395 |   +1.32  489 |  +19.29  370 |  BYU
 330  Erin Woodson              =  +3.15      214  |   +2.30  258 |   +0.86  788 |  +17.53  427 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Payton Hull               =  +3.15      240  |   +1.81  402 |   +1.34  477 |  +18.34  405 |  Abilene Christian
 332  Katie Collins             =  +3.15      343  |   +2.38  239 |   +0.77  862 |  +10.17  713 |  Penn
 333  Ruby Whitehorn            =  +3.14      373  |   +1.78  419 |   +1.36  465 |  +22.92  269 |  Arizona St.
 334  Katie Fiso                =  +3.14      528  |   +3.94   48 |   -0.80 2367 |  +12.19  616 |  Oregon
 335  Aiyana Mitchell           =  +3.14      235  |   +1.49  531 |   +1.65  346 |  +29.07  138 |  Vanderbilt
 336  Macie Phifer              =  +3.13      262  |   +0.99  785 |   +2.14  194 |  +20.91  327 |  Mississippi St.
 337  Rainey Welson             =  +3.12      229  |   +1.20  667 |   +1.92  260 |  +20.10  347 |  Maryland
 338  Achol Akot                =  +3.12      270  |   +1.82  401 |   +1.30  502 |  +14.71  522 |  North Carolina
 339  Chloe Sotell              =  +3.12      144  |   +1.83  399 |   +1.29  508 |  +37.16   43 |  Maryland
 340  Edie Clarke               =  +3.12      272  |   +0.82  890 |   +2.30  148 |  +19.37  367 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Emilee Fox                =  +3.12      277  |   +3.78   59 |   -0.66 2246 |   +4.09 1152 |  South Dakota St.
 342  Kassie Ingram             =  +3.11      313  |   +1.46  542 |   +1.65  345 |  +10.22  707 |  Marshall
 343  Arianna Roberson          =  +3.10      219  |   +1.84  393 |   +1.26  524 |  +12.40  608 |  Duke
 344  Nikki Kerstein            =  +3.10      184  |   +1.36  599 |   +1.74  309 |  +27.54  161 |  Wisconsin
 345  Alisa Williams            =  +3.08      213  |   +1.58  490 |   +1.50  398 |  +24.64  228 |  Indiana
 346  Olivia Hamlin             =  +3.08      417  |   +2.78  159 |   +0.30 1290 |  +18.10  412 |  BYU
 347  Marley Washenitz          =  +3.08      240  |   +2.73  165 |   +0.36 1221 |   +6.96  935 |  UNLV
 348  Jordin Blackmon           =  +3.08      282  |   +1.39  578 |   +1.68  327 |  +17.98  417 |  Rice
 349  Rylee Little              =  +3.07      227  |   +1.91  371 |   +1.16  583 |  +23.23  257 |  Utah
 350  Taylor Barbot             =  +3.07      375  |   +2.34  250 |   +0.73  894 |  +23.04  266 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Adaline Sheplee           =  +3.06      304  |   +2.41  233 |   +0.66  952 |  +18.57  395 |  Wisconsin
 352  Caitlin Kramer            =  +3.06      402  |   +1.69  453 |   +1.37  461 |  +16.05  473 |  Colorado St.
 353  Grace Oliver              =  +3.06      293  |   +2.27  263 |   +0.79  842 |  +10.69  680 |  Boston College
 354  Ellie Muller              =  +3.05      267  |   +3.15  106 |   -0.10 1670 |  +16.67  454 |  Missouri
 355  Nene Ndiaye               =  +3.04      393  |   +2.49  220 |   +0.55 1048 |  +20.06  348 |  Oklahoma St.
 356  Reniya Kelly              =  +3.04      348  |   +1.72  436 |   +1.32  491 |  +12.15  619 |  North Carolina
 357  Bralyah Miller            =  +3.03      119  |   +2.25  265 |   +0.78  857 |  +18.41  402 |  North Texas
 358  Jill Jekot                =  +3.03      263  |   +2.25  266 |   +0.78  858 |   +1.81 1332 |  Saint Joseph's
 359  Nuria Jurjo               =  +3.02      265  |   +1.13  690 |   +1.89  266 |  +16.07  472 |  Miami (OH)
 360  Saniyah King              =  +3.02      330  |   +0.49 1127 |   +2.53  101 |   +7.81  863 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Gigi Bower                =  +3.01      164  |   +1.58  491 |   +1.43  428 |  +11.32  653 |  Ohio
 362  Reychel Douglas           =  +3.01      166  |   +1.01  768 |   +2.00  240 |  +21.90  290 |  Rice
 363  Anya McKenzie             =  +3.00      219  |   +1.53  514 |   +1.47  415 |  +14.13  549 |  New Hampshire
 364  Stefanie Ingram           =  +3.00      365  |   +2.23  269 |   +0.77  861 |  +14.60  528 |  South Fla.
 365  Journey Houston           =  +3.00      227  |   +2.35  246 |   +0.64  963 |  +21.35  311 |  Iowa
 366  Ahrray Young              =  +3.00      278  |   +1.03  758 |   +1.97  243 |   +9.25  771 |  UC Irvine
 367  Tori Schlagel             =  +3.00      329  |   +2.35  248 |   +0.65  961 |   +8.66  806 |  South Dakota
 368  Ehis Etute                =  +2.98      452  |   +3.24   97 |   -0.25 1834 |  +13.34  574 |  Oregon
 369  Jamison Philip            =  +2.98      194  |   +0.44 1160 |   +2.54   99 |  +11.43  649 |  Montana St.
 370  Keanna Salave'a           =  +2.98      249  |   +1.13  692 |   +1.85  279 |  +17.75  422 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mailien Rolf              =  +2.97      325  |   +1.52  517 |   +1.45  423 |  +11.90  628 |  SMU
 372  Josephine Fontana         =  +2.96      287  |   +1.61  485 |   +1.35  475 |  +18.02  416 |  Richmond
 373  Addison Deal              =  +2.96      320  |   +3.08  114 |   -0.12 1685 |  +19.49  364 |  Wisconsin
 374  Tjasa Turnsek             =  +2.96      350  |   +1.24  650 |   +1.72  317 |  +14.92  514 |  Iowa St.
 375  Kendall Puryear           =  +2.95      297  |   +1.42  562 |   +1.53  384 |  +13.74  562 |  South Fla.
 376  Emma Broliron             =  +2.95      171  |   +1.38  588 |   +1.57  376 |  +28.22  151 |  Michigan St.
 377  Clare Coyle               =  +2.94      369  |   +1.03  757 |   +1.91  261 |  +12.77  591 |  Furman
 378  Bonnie Deas               =  +2.94      219  |   +0.94  818 |   +2.00  242 |  +23.94  237 |  UCLA
 379  Khady Leye                =  +2.94      354  |   +3.36   94 |   -0.42 2008 |   +8.93  794 |  NC State
 380  Albina Syla               =  +2.93      235  |   +1.86  388 |   +1.07  643 |  +24.65  227 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Leah Harmon               =  +2.93      275  |   +1.93  364 |   +0.99  695 |  +25.28  210 |  Minnesota
 382  Ashley Knox               =  +2.92      111  |   +2.08  322 |   +0.85  796 |  +26.60  183 |  Auburn
 383  Aga Makurat               =  +2.89      377  |   +1.62  484 |   +1.27  517 |  +17.27  438 |  Florida St.
 384  Taylor Barnes             =  +2.89      357  |   +1.43  556 |   +1.46  418 |  +20.27  344 |  California
 385  Bree Robinson             =  +2.89      422  |   +0.78  922 |   +2.10  201 |  +12.06  626 |  James Madison
 386  Shannon Dowell            =  +2.88      304  |   +1.23  654 |   +1.66  341 |  +19.52  363 |  California
 387  Pania Davis               =  +2.87      131  |   +2.01  342 |   +0.86  792 |  +34.78   65 |  Southern California
 388  Gracie Merkle             =  +2.86      231  |   +2.10  312 |   +0.76  869 |  +25.27  211 |  Minnesota
 389  Lainey Spear              =  +2.85      256  |   +1.71  443 |   +1.14  600 |  +13.07  587 |  Portland
 390  Maysen Hill               =  +2.85      280  |   +1.87  386 |   +0.98  702 |  +27.14  172 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Hope Hassmann             =  +2.85      313  |   +2.53  210 |   +0.32 1265 |  +15.22  502 |  Idaho
 392  Ines Noguero              =  +2.85      303  |   +1.91  372 |   +0.94  742 |   +4.46 1119 |  Georgia Tech
 393  Grace McCallop            =  +2.84      199  |   +0.81  895 |   +2.03  233 |  +21.62  305 |  Arkansas
 394  Mya Babbitt               =  +2.84      301  |   +2.17  289 |   +0.66  945 |  +17.34  434 |  Iowa St.
 395  Mia Moore                 =  +2.84      370  |   +1.33  613 |   +1.51  394 |  +18.50  399 |  Clemson
 396  Jana Sallman              =  +2.83      242  |   +1.54  509 |   +1.29  506 |  +11.05  666 |  Grand Canyon
 397  Ashanti Fox               =  +2.83      363  |   +1.69  451 |   +1.14  597 |   +7.00  930 |  Elon
 398  Maya Hernandez            =  +2.83      293  |   +1.28  632 |   +1.55  382 |  +11.68  638 |  LMU (CA)
 399  Anete Adler               =  +2.83      107  |   +1.80  412 |   +1.03  665 |  +27.06  174 |  Colorado
 400  Maddyn Greenway           =  +2.82      190  |   +1.57  492 |   +1.25  534 |  +35.80   59 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mataya Gayle              =  +2.82      340  |   +2.70  172 |   +0.11 1485 |   +9.46  757 |  Penn
 402  Callin Hake               =  +2.81      312  |   +1.66  465 |   +1.15  591 |  +19.22  372 |  Oklahoma St.
 403  Emily Fisher              =  +2.81      167  |   +0.86  868 |   +1.95  253 |  +30.91  117 |  Nebraska
 404  Taylee Chirrick           =  +2.80      274  |   +0.66 1008 |   +2.14  193 |   +6.29  979 |  Montana St.
 405  Nyla Brooks               =  +2.79      426  |   +2.31  256 |   +0.49 1100 |  +11.84  630 |  North Carolina
 406  Maggie Mendelson          =  +2.79      281  |   +0.40 1189 |   +2.39  125 |   +9.77  737 |  Pepperdine
 407  Ksenija Scepanovic        =  +2.79      348  |   +0.72  962 |   +2.06  217 |   +7.69  872 |  Seton Hall
 408  Samantha Voll             =  +2.79      258  |   +1.33  610 |   +1.45  421 |   +7.40  894 |  St. Thomas (MN)
 409  Candy Edokpaigbe          =  +2.77      399  |   +1.27  638 |   +1.51  396 |   +8.93  793 |  San Francisco
 410  Addy Brown                =  +2.77      275  |   +1.76  431 |   +1.01  682 |  +16.64  456 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Syvannah Dawson           =  +2.77      261  |   +2.36  243 |   +0.41 1173 |  +19.01  377 |  St. John's (NY)
 412  Ally Sweeney              =  +2.76      414  |   +2.73  166 |   +0.03 1545 |  +14.02  551 |  Richmond
 413  Lulu Twidale              =  +2.76      365  |   +1.84  392 |   +0.91  761 |  +19.32  369 |  California
 414  Johnea Donahue            =  +2.76      393  |   +3.07  115 |   -0.32 1904 |   +8.14  841 |  Georgetown
 415  Rhema Collins             =  +2.75      250  |   +1.90  375 |   +0.86  790 |  +13.38  571 |  Texas Tech
 416  Mariah Clayton            =  +2.75      280  |   +1.63  482 |   +1.13  603 |  +14.48  533 |  Southern Miss.
 417  Sydney Benally            =  +2.75      369  |   +1.80  413 |   +0.95  734 |  +18.81  390 |  BYU
 418  Dora Toman                =  +2.75      274  |   +1.54  507 |   +1.20  569 |  +19.08  376 |  Tulsa
 419  Raina Tomasicka           =  +2.74      291  |   +0.70  977 |   +2.03  230 |  +14.16  547 |  New Mexico St.
 420  Cali Smallwood            =  +2.74      194  |   +2.55  206 |   +0.18 1408 |  +25.14  216 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Jaya McClure              =  +2.73       98  |   +0.99  788 |   +1.75  306 |  +22.33  282 |  Miami (OH)
 422  Kayla Nelms               =  +2.73      192  |   +3.13  107 |   -0.41 1992 |  +29.15  136 |  Baylor
 423  Mekhia Chase              =  +2.73      307  |   +2.28  261 |   +0.45 1134 |  +16.27  466 |  Fresno St.
 424  Skylar Forbes             =  +2.72      343  |   +2.19  284 |   +0.53 1071 |  +16.49  460 |  West Virginia
 425  Maya Foz                  =  +2.71      297  |   +1.63  478 |   +1.08  634 |   +8.86  800 |  Grand Canyon
 426  Alicia Courthiau          =  +2.71      306  |   +2.10  313 |   +0.61  981 |  +17.33  436 |  Wisconsin
 427  Halle Vice                =  +2.71       98  |   +1.26  639 |   +1.44  424 |  +25.90  197 |  Marquette
 428  Delanie Hill              =  +2.71      359  |   +2.00  345 |   +0.71  904 |  +13.11  585 |  Rhode Island
 429  EJ Bender                 =  +2.69      179  |   +2.64  183 |   +0.05 1531 |   +6.98  934 |  Villanova
 430  Zoe Borter                =  +2.69      308  |   +0.96  800 |   +1.73  313 |  +10.29  704 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Moriah Murray             =  +2.69      348  |   +2.66  178 |   +0.03 1550 |  +11.51  646 |  Florida
 432  Blessing Adebanjo         =  +2.69      219  |   +0.37 1217 |   +2.32  142 |  +21.35  313 |  Georgia
 433  Jacey Boesel              =  +2.68      230  |   +1.61  487 |   +1.07  637 |  +16.72  453 |  Idaho
 434  Ines Goryanova            =  +2.68      173  |   +2.05  329 |   +0.63  975 |  +34.57   68 |  Baylor
 435  Kaylah Turner             =  +2.68      335  |   +2.62  190 |   +0.06 1522 |   +6.21  985 |  Temple
 436  Tiffany Barbosa           =  +2.68      166  |   +2.43  228 |   +0.24 1349 |  +15.90  476 |  Portland
 437  Grace Ezebilo             =  +2.67      390  |   +0.83  886 |   +1.85  280 |   +9.56  750 |  SMU
 438  Riley Makalusky           =  +2.67      197  |   +1.32  615 |   +1.35  471 |  +23.99  236 |  Tennessee
 439  Saniyah Craig             =  +2.67      321  |   +2.06  325 |   +0.61  985 |   +6.88  944 |  Temple
 440  Tatum West                =  +2.66      287  |   +1.24  648 |   +1.42  434 |   +0.85 1408 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Kyra Bruyndoncx           =  +2.65      316  |   +1.18  674 |   +1.47  414 |   +6.41  970 |  Davidson
 442  Jocelyn Faison            =  +2.65      196  |   +0.81  899 |   +1.84  284 |  +21.56  307 |  Iowa
 443  Ines Garcia Monje         =  +2.64      189  |   +0.88  856 |   +1.77  299 |  +12.48  604 |  Davidson
 444  Emily McElmurry           =  +2.64      286  |   +1.98  350 |   +0.66  951 |  +10.07  722 |  Eastern Wash.
 445  Breanna Williams          =  +2.64      227  |   +2.74  163 |   -0.10 1661 |  +14.26  543 |  Arizona
 446  Jayda Brown               =  +2.64      264  |   +0.35 1230 |   +2.28  151 |  +23.83  241 |  Tulane
 447  Ky'She Lunan              =  +2.63      348  |   +0.87  860 |   +1.76  300 |  +11.13  661 |  NC State
 448  Adeang Ring               =  +2.63      180  |   +1.42  561 |   +1.22  560 |  +14.81  518 |  Virginia
 449  Amayah Garcia             =  +2.63      221  |   +2.09  316 |   +0.54 1062 |  +25.77  200 |  Washington
 450  Destiny Agubata           =  +2.63      417  |   +2.36  245 |   +0.28 1311 |   +7.76  867 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Makayla Presser-Palmer    =  +2.63      323  |   +0.87  861 |   +1.76  301 |   +9.90  728 |  Arizona
 452  Bergan Kinnebrew          =  +2.63      274  |   +1.33  611 |   +1.30  504 |   +2.67 1267 |  UNLV
 453  Jasia Ross                =  +2.62      181  |   +0.11 1450 |   +2.51  103 |  +15.75  483 |  Austin Peay
 454  Vittoria Blasigh          =  +2.61      482  |   +2.12  304 |   +0.49 1094 |  +11.44  648 |  UCF
 455  Julianna LaMendola        =  +2.59      291  |   +1.79  416 |   +0.80  834 |  +12.76  593 |  Miami (OH)
 456  Emma Troxell              =  +2.59      174  |   +1.70  449 |   +0.89  772 |  +19.76  356 |  Abilene Christian
 457  Zawadi Ogot               =  +2.58      225  |   +0.93  824 |   +1.65  347 |  +17.95  418 |  Fresno St.
 458  Kristina Ouimette         =  +2.58      260  |   +2.18  287 |   +0.40 1183 |   +6.14  991 |  Green Bay
 459  Maya Anderson             =  +2.57      117  |   +0.41 1181 |   +2.17  184 |  +32.53   88 |  Ole Miss
 460  Alancia Ramsey            =  +2.57      290  |   +1.50  529 |   +1.08  636 |  +22.19  284 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Lily Carmody              =  +2.57      420  |   +1.92  367 |   +0.65  960 |   +7.53  882 |  Northwestern
 462  Tayla Thomas              =  +2.57      219  |   +2.04  332 |   +0.52 1077 |  +24.88  219 |  Minnesota
 463  Ja'Quoia Jones-Brown      =  +2.56      255  |   +2.00  347 |   +0.56 1038 |  +15.90  477 |  James Madison
 464  Amber Tretter             =  +2.56      262  |   +1.18  672 |   +1.37  459 |  +14.18  545 |  Miami (OH)
 465  Lourdes Da Silva Costa    =  +2.55      372  |   +0.95  811 |   +1.60  364 |   +9.00  784 |  George Mason
 466  Keira Lindemans           =  +2.54      142  |   +2.03  335 |   +0.52 1083 |  +10.96  670 |  Oregon St.
 467  Kimora Fields             =  +2.54      210  |   +1.97  354 |   +0.57 1033 |  +22.99  267 |  Clemson
 468  Martina Borrellas         =  +2.53      305  |   +1.89  376 |   +0.64  968 |  +13.86  558 |  Rhode Island
 469  Macie Arzner              =  +2.52      199  |   +1.12  699 |   +1.41  441 |  +25.53  205 |  Pittsburgh
 470  Rachel Thatcher           =  +2.51      344  |   +1.88  378 |   +0.63  977 |   +9.29  768 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jaylah Lampley            =  +2.50      371  |   +1.37  592 |   +1.13  608 |  +19.64  359 |  Rutgers
 472  Dionna Gray               =  +2.49      223  |   -0.40 1936 |   +2.89   55 |  +14.45  535 |  Arizona
 473  Dee Alexander             =  +2.49      247  |   +2.29  259 |   +0.20 1390 |  +12.22  615 |  Cincinnati
 474  Addison Bjorn             =  +2.49      211  |   +2.63  185 |   -0.15 1716 |  +31.50  105 |  Texas
 475  Caya Smith                =  +2.48      305  |   +1.79  417 |   +0.70  914 |  +25.16  214 |  Oklahoma
 476  Tateyoina Harris          =  +2.48      292  |   +1.21  663 |   +1.27  518 |   +5.83 1015 |  Coastal Carolina
 477  Sa'Myah Smith             =  +2.48      268  |   +1.84  391 |   +0.64  970 |  +23.16  259 |  Oklahoma
 478  Kelsey Joens              =  +2.48      341  |   +1.37  596 |   +1.11  615 |   +1.63 1346 |  Villanova
 479  LA Sneed                  =  +2.47      216  |   +2.31  255 |   +0.17 1429 |  +26.11  193 |  Oklahoma St.
 480  Gabby Grantham-Medley     =  +2.47      307  |   +1.95  358 |   +0.52 1075 |  +10.41  699 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Queen Ikhiuwu             =  +2.47      211  |   +0.65 1014 |   +1.81  291 |  +17.21  440 |  Rhode Island
 482  Asha Sra                  =  +2.46      204  |   +0.11 1439 |   +2.35  132 |  +23.58  247 |  Tulane
 483  Sa'Mya Wyatt              =  +2.46      307  |   +1.90  374 |   +0.55 1049 |  +17.88  420 |  St. John's (NY)
 484  Jaecy Eggers              =  +2.46      329  |   +2.64  182 |   -0.19 1758 |   +8.40  819 |  Eastern Wash.
 485  Louann Battiston          =  +2.45      412  |   +0.06 1498 |   +2.40  124 |  +13.08  586 |  Rice
 486  Grace Kingery             =  +2.45      402  |   +1.14  685 |   +1.31  500 |   -1.44 1595 |  Ball St.
 487  Mafalda Monteiro          =  +2.45      222  |   +0.70  979 |   +1.74  307 |   +7.47  888 |  Bowling Green
 488  Martina Anyango           =  +2.44      229  |   +1.52  520 |   +0.93  754 |  +15.57  489 |  Texas Tech
 489  Aaliyah Roberson          =  +2.44      329  |   +2.89  137 |   -0.45 2032 |  +26.98  176 |  Alabama
 490  Lauren Whittaker          =  +2.44      319  |   +1.23  655 |   +1.22  559 |   +6.76  949 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Marie Outlay              =  +2.44      318  |   +0.77  927 |   +1.67  338 |   +4.67 1101 |  Detroit Mercy
 492  Leah Philpotts            =  +2.44      228  |   -0.44 1972 |   +2.87   60 |  +11.75  635 |  Stony Brook
 493  Lauryn Madsen             =  +2.44      292  |   +1.12  698 |   +1.32  488 |   +7.05  923 |  UC Irvine
 494  Sharni Reisinger          =  +2.44      284  |   +0.40 1190 |   +2.04  228 |   +9.28  769 |  Davidson
 495  Mary-Anna Asare           =  +2.43      383  |   +2.06  326 |   +0.37 1205 |   +8.70  805 |  Virginia
 496  Jasmine Bascoe            =  +2.43      433  |   +2.02  336 |   +0.40 1180 |   +1.21 1378 |  Villanova
 497  BO.FROST                  =  +2.43       98  |   +1.19  671 |   +1.24  540 |  +24.86  221 |  Georgetown
 498  Aniah Smith               =  +2.43      220  |   +2.73  164 |   -0.30 1887 |   -0.37 1503 |  Jacksonville
 499  Isi Etute                 =  +2.42      244  |   +1.49  532 |   +0.94  744 |  +28.62  144 |  Texas
 500  Kendall Bennett           =  +2.42      401  |   +1.71  444 |   +0.71  906 |   +1.83 1327 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Leah Brooks               =  +2.42      180  |   +0.86  869 |   +1.56  379 |  +33.52   77 |  Alabama
 502  Jacy Weisbrod             =  +2.42      163  |   +1.42  565 |   +1.00  688 |  +26.56  184 |  Butler
 503  Jordan Hunter             =  +2.41      324  |   +1.08  721 |   +1.33  481 |   +6.99  932 |  Memphis
 504  Kambree Taylor            =  +2.41      284  |   +0.93  827 |   +1.48  410 |  +18.27  408 |  BYU
 505  Tiara Thompson            =  +2.41      191  |   +0.37 1220 |   +2.04  227 |  +15.45  495 |  UNCW
 506  Lilly Williams            =  +2.40      119  |   +1.36  600 |   +1.04  658 |  +32.36   90 |  Michigan St.
 507  Lauren Olsen              =  +2.40      356  |   +2.60  193 |   -0.20 1766 |   +8.18  838 |  California Baptist
 508  Mary Ashley Stevenson     =  +2.40      354  |   +0.95  803 |   +1.44  425 |   +7.25  906 |  Columbia
 509  Sophie Swanson            =  +2.39      367  |   +2.23  268 |   +0.16 1435 |   +7.39  895 |  Dayton
 510  Danielle Osho             =  +2.39      284  |   +0.97  794 |   +1.41  436 |  +13.56  567 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Olivia Jones              =  +2.38      338  |   +1.45  545 |   +0.93  747 |  +25.17  213 |  Vanderbilt
 512  Shailyn Pinkney           =  +2.38      134  |   +0.19 1380 |   +2.18  180 |  +14.09  550 |  Seton Hall
 513  Kyndal Walker             =  +2.38      196  |   +1.00  780 |   +1.38  456 |   +0.19 1459 |  Georgia Tech
 514  Emily McDonald            =  +2.37      192  |   +2.04  331 |   +0.33 1259 |  +33.83   76 |  Kentucky
 515  Alexa Kinas               =  +2.37      355  |   +0.35 1238 |   +2.02  234 |  +17.79  421 |  Tulsa
 516  Allison Heathcock         =  +2.37      309  |   +0.88  858 |   +1.49  405 |   +2.39 1285 |  Creighton
 517  Alyssa Latham             =  +2.37      260  |   +1.55  504 |   +0.82  822 |  +21.85  291 |  Virginia Tech
 518  Lucía Martínez López      =  +2.37      196  |   +1.02  762 |   +1.35  474 |  +15.20  504 |  Miami (OH)
 519  Blanca Thomas             =  +2.36      192  |   +0.84  879 |   +1.52  391 |  +15.68  484 |  North Carolina
 520  Aniah Alexis              =  +2.36      388  |   +0.41 1182 |   +1.95  251 |  +13.32  578 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ella Bobe                 =  +2.36      161  |   +1.87  384 |   +0.49 1101 |   -0.04 1476 |  Southern Ind.
 522  Kendall Alexander         =  +2.35      134  |   -0.68 2179 |   +3.03   41 |   -2.20 1661 |  N.C. Central
 523  S'Mya Nichols             =  +2.35      377  |   +1.42  564 |   +0.93  748 |  +10.23  706 |  Kansas
 524  Riley Weiss               =  +2.34      438  |   +2.48  222 |   -0.14 1704 |   +6.16  989 |  Columbia
 525  Deniya Prawl              =  +2.33      150  |   +0.26 1315 |   +2.07  214 |  +30.08  123 |  Louisville
 526  Meadow Roland             =  +2.33      249  |   +1.11  706 |   +1.22  554 |   +2.54 1278 |  UNLV
 527  Gabby Spink               =  +2.31      235  |   +0.79  911 |   +1.52  389 |   +8.96  789 |  Saint Louis
 528  MacKenzie Givens          =  +2.31      300  |   +1.85  389 |   +0.46 1127 |   +8.11  844 |  Marquette
 529  Lilli Onnela              =  +2.31      284  |   +0.71  972 |   +1.60  361 |   +4.05 1155 |  Davidson
 530  Trynce Taylor             =  +2.31      236  |   -0.21 1737 |   +2.52  102 |  +15.83  479 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Knisha Godfrey            =  +2.31      191  |   +1.08  719 |   +1.23  553 |  +29.21  133 |  Ole Miss
 532  Tutu Clayton              =  +2.30      355  |   +1.51  521 |   +0.79  847 |  +10.32  703 |  UIC
 533  Madalena Amaro            =  +2.30      323  |   +0.43 1168 |   +1.87  274 |  +10.15  716 |  Monmouth
 534  Halli Poock               =  +2.29      417  |   +3.67   69 |   -1.38 2766 |  +11.82  631 |  Murray St.
 535  Lilyana Fontcha           =  +2.29      212  |   +0.05 1511 |   +2.24  164 |  +14.51  530 |  New Mexico St.
 536  Hannah Wickstrom          =  +2.29      444  |   +1.94  359 |   +0.35 1236 |   +8.65  809 |  Purdue
 537  Laura Williams            =  +2.28      202  |   +0.03 1521 |   +2.25  162 |  +23.55  250 |  Southern California
 538  Katie Vasecka             =  +2.28      276  |   +1.99  348 |   +0.30 1293 |   +1.32 1367 |  South Dakota St.
 539  Sara Caetano              =  +2.27      269  |   +1.66  468 |   +0.61  979 |   +4.26 1136 |  Bowling Green
 540  Carter McCray             =  +2.26      127  |   +1.59  489 |   +0.68  930 |  +30.94  116 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Brooke Coffey             =  +2.26      131  |   +0.38 1210 |   +1.88  270 |  +38.56   37 |  Alabama
 542  Peyton Gerdes             =  +2.26      364  |   +1.07  725 |   +1.19  573 |   +9.52  754 |  High Point
 543  Heather Baymon            =  +2.25      318  |   +2.08  319 |   +0.18 1417 |   -0.00 1474 |  Northern Colo.
 544  Alexia Bujold             =  +2.25      372  |   +1.07  730 |   +1.18  576 |   +1.73 1340 |  UAlbany
 545  Lily Zeinstra             =  +2.24      387  |   +1.67  459 |   +0.57 1026 |   -0.16 1485 |  FGCU
 546  Amiya Joyner              =  +2.24      192  |   +1.80  408 |   +0.44 1142 |  +28.64  143 |  Louisville
 547  Logyn Greer               =  +2.24      289  |   +1.00  772 |   +1.23  545 |  +15.27  500 |  Colorado
 548  Brittani Wells            =  +2.23      367  |   +1.11  704 |   +1.13  607 |  +16.16  470 |  Louisiana Tech
 549  Maggie Warpus             =  +2.23      218  |   +0.64 1023 |   +1.59  370 |   +8.93  791 |  Oregon St.
 550  Alexis Bordas             =  +2.22      121  |   +0.83  885 |   +1.40  448 |  +29.21  134 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Brooke Walker             =  +2.22      150  |   +1.44  554 |   +0.78  852 |  +21.81  294 |  Colorado
 552  Divine Dibula             =  +2.22      252  |   +1.51  525 |   +0.71  905 |   +9.73  741 |  Monmouth
 553  Anna Shreeve              =  +2.21      257  |   -0.56 2067 |   +2.77   72 |   +7.24  907 |  Utah Valley
 554  Crystal Henderson         =  +2.21      398  |   +1.14  687 |   +1.07  639 |  +20.47  339 |  Texas St.
 555  Kaety L'Amoreaux          =  +2.21      438  |   +1.88  379 |   +0.33 1261 |   +9.42  762 |  Fairfield
 556  Charnelle Hoof            =  +2.21      283  |   +0.01 1553 |   +2.20  174 |   +2.85 1252 |  Nicholls
 557  Milena Lund               =  +2.21      192  |   +1.66  467 |   +0.55 1056 |  +10.05  723 |  UMass Lowell
 558  Sophie Glancey            =  +2.20      338  |   +2.68  175 |   -0.48 2061 |   +4.59 1105 |  Santa Clara
 559  Gracie Grzesk             =  +2.20      183  |   +2.79  158 |   -0.59 2167 |   +8.94  790 |  Green Bay
 560  Shayla Smith              =  +2.20      336  |   +1.22  658 |   +0.98  707 |   +6.06  998 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Tyreona Sibley            =  +2.19      214  |   +1.14  684 |   +1.04  656 |  +19.23  371 |  Georgia
 562  Joy Egbuna                =  +2.18      106  |   +1.41  568 |   +0.77  863 |  +28.24  150 |  Florida St.
 563  Alisha Peavy              =  +2.18      260  |   +0.84  875 |   +1.34  478 |  +18.35  404 |  Tulsa
 564  Mady Cartwright           =  +2.18      295  |   +0.78  921 |   +1.39  452 |  +18.09  413 |  Tulsa
 565  Cristina Parrella         =  +2.17      140  |   +0.57 1066 |   +1.60  363 |  +13.66  564 |  Princeton
 566  Allie Turner              =  +2.17      387  |   +0.76  935 |   +1.41  443 |   +5.29 1052 |  Gonzaga
 567  Brooke Zartman            =  +2.17      160  |   -0.14 1667 |   +2.30  147 |  +20.41  340 |  Miami (OH)
 568  Eva Hamlil                =  +2.16      209  |   +1.02  760 |   +1.14  598 |  +14.34  538 |  New Mexico St.
 569  Trystan James             =  +2.16      285  |   +2.57  202 |   -0.41 1998 |   +2.35 1287 |  UNLV
 570  Chrysta Narcisse          =  +2.15      353  |   -0.00 1557 |   +2.16  186 |  +10.50  689 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Camryn Runner             =  +2.15      390  |   +1.80  414 |   +0.36 1219 |  +14.32  539 |  Colorado St.
 572  Ella Weaver               =  +2.15      311  |   +0.68  995 |   +1.48  413 |   +5.12 1060 |  Toledo
 573  Nylah Wilson              =  +2.15      194  |   +0.52 1102 |   +1.62  353 |  +18.07  414 |  West Virginia
 574  Aurora Sørbye             =  +2.15      362  |   +2.86  145 |   -0.72 2295 |   +9.84  731 |  Wake Forest
 575  Ana Pinheiro              =  +2.15      256  |   +0.83  881 |   +1.31  496 |  +15.82  480 |  Idaho
 576  Clarence Djuela           =  +2.14      102  |   +0.69  987 |   +1.45  419 |  +22.63  276 |  Georgetown
 577  Olivia Anderson           =  +2.14      179  |   +0.61 1040 |   +1.53  386 |  +13.35  573 |  UC Santa Barbara
 578  Jillian Huerter           =  +2.14      293  |   +1.66  463 |   +0.48 1115 |  +10.12  719 |  Fairfield
 579  Thalia Shepard            =  +2.14      230  |   +0.02 1534 |   +2.11  198 |   +1.96 1313 |  Towson
 580  Jianna Morris             =  +2.14      385  |   +2.58  200 |   -0.44 2029 |  +12.15  618 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  JBionna Robinson          =  +2.13       97  |   +0.26 1314 |   +1.88  272 |  +20.68  335 |  Georgetown
 582  Mariam Traore             =  +2.13      167  |   +2.22  272 |   -0.09 1652 |  +21.85  292 |  BYU
 583  Eva Ruse                  =  +2.13      355  |   +1.93  363 |   +0.20 1394 |   +5.73 1028 |  San Diego
 584  Ella Uriarte              =  +2.13      311  |   +1.09  717 |   +1.04  659 |  +13.96  554 |  Idaho
 585  Kennedy Austin            =  +2.11      270  |   +1.32  617 |   +0.79  846 |   +9.69  742 |  UMBC
 586  Dani Carnegie             =  +2.11      313  |   +1.50  527 |   +0.61  982 |  +19.00  380 |  Iowa
 587  Abigail Wright            =  +2.11      350  |   +1.12  695 |   +0.99  700 |   +5.08 1066 |  Harvard
 588  McKenna Murphy            =  +2.11      351  |   +1.43  559 |   +0.68  931 |  +15.07  509 |  Colorado St.
 589  Delaney Gibb              =  +2.10      325  |   +1.80  406 |   +0.30 1289 |  +17.14  442 |  BYU
 590  Zania Socka-Nguemen       =  +2.10      267  |   +1.04  750 |   +1.06  645 |  +20.95  325 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Saniya Burks              =  +2.10      359  |   +1.35  604 |   +0.75  874 |  +20.39  341 |  Texas St.
 592  Maddy Skorupski           =  +2.10      360  |   +2.12  302 |   -0.02 1606 |   +3.98 1158 |  Green Bay
 593  Kailyn Fields             =  +2.09      269  |   +1.07  728 |   +1.03  669 |   +1.93 1315 |  Radford
 594  Latazia Williamson        =  +2.09      291  |   +1.17  677 |   +0.92  755 |   +7.80  864 |  South Dakota
 595  Mallory Heyer             =  +2.09      357  |   +2.11  306 |   -0.03 1611 |  +13.33  577 |  Oregon
 596  Nadia Moore               =  +2.09      372  |   +1.67  460 |   +0.42 1167 |   +9.89  729 |  Duquesne
 597  Leia Edwards              =  +2.08      207  |   +1.57  496 |   +0.52 1081 |   +1.07 1390 |  Lehigh
 598  Blair Baugus              =  +2.07      424  |   +0.32 1262 |   +1.75  304 |   +4.50 1117 |  Middle Tenn.
 599  McKenzie Mathurin         =  +2.07      417  |   +3.42   85 |   -1.36 2759 |  +10.55  687 |  Missouri
 600  Tahys Da Silva            =  +2.07      275  |   +0.49 1132 |   +1.58  374 |  +13.33  576 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Alyssa Ervin              =  +2.06      364  |   +1.57  494 |   +0.49 1096 |  +11.49  647 |  Furman
 602  Avery Wagner              =  +2.06      315  |   +0.73  955 |   +1.33  483 |   +5.09 1064 |  Purdue Fort Wayne
 603  Natalya Hodge             =  +2.05      279  |   +0.61 1044 |   +1.44  426 |  +13.65  565 |  Missouri
 604  Edessa Noyan              =  +2.04      138  |   +2.25  267 |   -0.20 1770 |  +31.50  104 |  Nebraska
 605  Hailey Adams              =  +2.04      398  |   -0.21 1739 |   +2.25  160 |  +12.49  603 |  Rice
 606  Nyadieng Yiech            =  +2.04      372  |   +1.63  479 |   +0.41 1176 |   +6.18  986 |  Grand Canyon
 607  Addison Carr              =  +2.04      129  |   +0.80  907 |   +1.24  538 |  +26.81  180 |  Texas St.
 608  Taylor Henderson          =  +2.03      405  |   +2.02  340 |   +0.02 1560 |   +8.21  835 |  Purdue
 609  Koko Akridge              =  +2.03      357  |   -0.05 1601 |   +2.08  205 |   +7.61  879 |  Sacramento St.
 610  Molly Lavin               =  +2.02      235  |   +0.88  854 |   +1.14  599 |   +6.92  940 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Phoenix Stotijn           =  +2.01      271  |   +0.37 1215 |   +1.64  349 |  +13.44  570 |  Auburn
 612  Doneelah Washington       =  +2.01      262  |   +0.90  842 |   +1.11  621 |  +23.93  238 |  Ole Miss
 613  Kierra Merchant           =  +2.01      224  |   +0.60 1048 |   +1.41  440 |   +0.51 1431 |  UTSA
 614  Johanna Potter            =  +2.01      218  |   -0.05 1596 |   +2.06  221 |   +9.87  730 |  Stony Brook
 615  Gina Davorija             =  +2.01      374  |   +3.32   96 |   -1.31 2735 |   +8.20  837 |  DePaul
 616  Maya Braxton-Young        =  +2.00      331  |   +0.91  838 |   +1.09  632 |   +7.91  858 |  New Hampshire
 617  Keslyn Secrist            =  +2.00      360  |   +2.42  231 |   -0.42 2009 |  +12.44  607 |  Murray St.
 618  Brooke Carlson            =  +1.99      185  |   +1.11  701 |   +0.88  776 |  +25.14  217 |  Washington
 619  Macie Mays                =  +1.99      282  |   +0.87  863 |   +1.13  606 |   +8.61  810 |  Missouri St.
 620  Júlia Garcia Roig         =  +1.99      313  |   +0.39 1202 |   +1.60  359 |   +4.98 1077 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Kylee Fox                 =  +1.98      309  |   +2.87  142 |   -0.88 2446 |   +5.20 1056 |  Santa Clara
 622  Sarah Taub                =  +1.98      156  |   -0.27 1786 |   +2.25  161 |   +2.60 1275 |  McNeese
 623  Jaida Civil               =  +1.98      287  |   +1.05  739 |   +0.93  751 |  +22.51  278 |  Ole Miss
 624  Cyanne Coe                =  +1.98      232  |   +0.04 1514 |   +1.94  254 |  +10.87  671 |  Fairfield
 625  Yu Han Lin                =  +1.97      321  |   +1.21  660 |   +0.76  872 |   +5.04 1073 |  Marquette
 626  Elyn Bowers               =  +1.97      328  |   +2.59  197 |   -0.62 2197 |   +7.93  857 |  Eastern Wash.
 627  Divine Bourrage           =  +1.97      126  |   +1.02  761 |   +0.95  737 |  +36.39   54 |  Illinois
 628  McKenna Johnson           =  +1.97      251  |   +1.63  477 |   +0.33 1248 |   +5.26 1054 |  Green Bay
 629  Ja'Kahla Craft            =  +1.96      404  |   +1.09  718 |   +0.88  781 |   +4.53 1112 |  Seton Hall
 630  Libby Hutton              =  +1.96      301  |   +2.40  235 |   -0.44 2027 |   +4.25 1138 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Tyi Skinner               =  +1.96      304  |   +0.92  830 |   +1.04  660 |  +14.83  517 |  Syracuse
 632  Journee Hampton           =  +1.96      264  |   +0.95  810 |   +1.01  686 |   +4.45 1122 |  UT Arlington
 633  Nastja Claessens          =  +1.95      479  |   +0.07 1484 |   +1.88  271 |  +13.97  553 |  Kansas St.
 634  Shelley Duchemin          =  +1.95      181  |   +0.11 1448 |   +1.84  283 |   +5.73 1029 |  Seattle U
 635  GiGi Battle               =  +1.95      180  |   +1.51  524 |   +0.43 1155 |  +23.78  242 |  Indiana
 636  Haven Ford                =  +1.94      373  |   +2.70  173 |   -0.75 2321 |  +11.68  639 |  Murray St.
 637  Alyssa Jackson            =  +1.94      209  |   +1.11  702 |   +0.83  807 |   +9.08  781 |  San Diego St.
 638  Katie Reed                =  +1.94      182  |   +1.87  383 |   +0.07 1518 |  +18.28  407 |  Murray St.
 639  Savi Mi                   =  +1.94      185  |   +1.69  454 |   +0.25 1340 |  +12.13  622 |  San Francisco
 640  Heidi Williams            =  +1.93      315  |   +0.81  901 |   +1.12  609 |   +7.23  908 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jaeden Pratt              =  +1.92      243  |   +0.89  851 |   +1.04  661 |  +14.62  527 |  Illinois St.
 642  Kaylinn Bethea            =  +1.92      198  |   +2.14  298 |   -0.22 1795 |   +0.43 1441 |  Saint Joseph's
 643  Caitlyn Martin            =  +1.92      173  |   -0.16 1692 |   +2.08  208 |  +15.84  478 |  Fordham
 644  Dally Moreno              =  +1.92      153  |   +1.61  486 |   +0.31 1284 |   +6.52  961 |  Howard
 645  Michelle Ugwah            =  +1.91      204  |   -0.16 1683 |   +2.06  218 |   +8.47  814 |  Eastern Ky.
 646  Sintija Aukštikalnytė     =  +1.91      196  |   +1.81  404 |   +0.10 1497 |  +15.51  493 |  Virginia
 647  Lydia Chatira             =  +1.90      376  |   +1.51  522 |   +0.39 1188 |   +4.80 1091 |  Harvard
 648  Laura Vilcinskas          =  +1.90      137  |   +1.54  512 |   +0.36 1214 |  +32.64   86 |  TCU
 649  Asani Ceaser              =  +1.90      205  |   +1.37  591 |   +0.52 1076 |   +6.07  996 |  Harvard
 650  Gift Ezekiel              =  +1.90      137  |   +1.31  621 |   +0.59 1010 |  +23.09  262 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Amor Harris               =  +1.89      194  |   +1.04  754 |   +0.86  789 |   +8.89  796 |  George Washington
 652  Elisa Mevius              =  +1.89      344  |   +1.45  550 |   +0.45 1136 |   +3.82 1176 |  Green Bay
 653  Khia Miller               =  +1.89      408  |   +1.47  537 |   +0.42 1164 |   +7.45  891 |  Georgetown
 654  Riley Grohman             =  +1.89      192  |   +1.13  689 |   +0.76  871 |  +15.16  505 |  Abilene Christian
 655  Paige Kohler              =  +1.89      257  |   +0.06 1495 |   +1.83  285 |   +9.80  734 |  Fairfield
 656  Dyani Ananiev             =  +1.89      282  |   +1.54  510 |   +0.35 1234 |   +7.73  870 |  Portland
 657  Daniah Trammell           =  +1.89      212  |   +0.39 1200 |   +1.50  403 |  +15.45  496 |  Arkansas
 658  Taylor Wilson             =  +1.89      291  |   +0.56 1077 |   +1.33  482 |   +4.90 1083 |  Army West Point
 659  Skye Owen                 =  +1.89      209  |   +0.90  844 |   +0.99  698 |  +14.00  552 |  Florida
 660  Kate Hollifield           =  +1.89      296  |   +1.32  618 |   +0.57 1034 |  +10.18  710 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Ella Johnson              =  +1.88      182  |   -0.62 2125 |   +2.50  106 |   +6.07  997 |  Montana St.
 662  Magdalena Winter          =  +1.88      241  |   -0.27 1789 |   +2.15  189 |  +11.10  662 |  UIC
 663  Alana Reddy               =  +1.87      218  |   +0.11 1440 |   +1.76  302 |   -0.37 1502 |  Lehigh
 664  Zoey Ward                 =  +1.87      489  |   +2.04  333 |   -0.17 1738 |   +5.81 1018 |  DePaul
 665  Natalia Chavez            =  +1.87      139  |   +2.00  344 |   -0.14 1702 |  +17.53  428 |  Abilene Christian
 666  Kyla Abraham              =  +1.86      133  |   +0.51 1109 |   +1.35  472 |  +28.50  146 |  Baylor
 667  Ashlyn Rean               =  +1.86      266  |   +0.77  933 |   +1.09  630 |  +15.33  497 |  Fresno St.
 668  Brianna McDermott         =  +1.85      218  |   +1.21  664 |   +0.65  962 |   +1.91 1316 |  Holy Cross
 669  Lilly Taulelei            =  +1.85      201  |   +0.82  891 |   +1.03  664 |  +15.16  506 |  Rice
 670  Lala Woods                =  +1.85      171  |   +1.48  534 |   +0.37 1207 |   +6.99  931 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Raegan McCowan            =  +1.84      419  |   +2.37  241 |   -0.53 2111 |   +9.55  751 |  Houston
 672  Aina Cargol               =  +1.84      415  |   +0.54 1090 |   +1.30  505 |   +7.74  869 |  San Francisco
 673  Key Roseby                =  +1.84      390  |   +2.08  321 |   -0.24 1815 |  +11.81  632 |  UCF
 674  Karina Bystry             =  +1.84      234  |   +0.80  904 |   +1.03  663 |  +21.35  312 |  Butler
 675  Kinley Asp                =  +1.83      373  |   +1.77  428 |   +0.06 1521 |   +4.84 1088 |  Marquette
 676  Breona Hurd               =  +1.83      341  |   +1.71  445 |   +0.11 1481 |   +8.93  792 |  Virginia
 677  Caitlyn Kramer            =  +1.82      285  |   +0.99  784 |   +0.83  810 |   +1.80 1333 |  Brown
 678  LaNae' Corbett            =  +1.82      244  |   -0.39 1927 |   +2.21  173 |   +8.13  842 |  Elon
 679  Maya Aguilar              =  +1.82      218  |   +0.93  826 |   +0.89  774 |   -2.86 1718 |  Mercyhurst
 680  Theresa Hagans            =  +1.81      434  |   +0.49 1124 |   +1.32  492 |   +8.24  834 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Kate Novik                =  +1.81      278  |   +0.42 1175 |   +1.39  450 |  +13.87  557 |  South Fla.
 682  Mya Pauldo                =  +1.81      257  |   -0.32 1844 |   +2.13  195 |  +18.86  385 |  Rutgers
 683  Louis Volker              =  +1.80      417  |   +1.66  466 |   +0.15 1452 |   +8.05  850 |  DePaul
 684  Gabby White               =  +1.80      271  |   +1.63  475 |   +0.17 1427 |  +13.67  563 |  North Carolina
 685  Michaela Fairwell         =  +1.80      148  |   +1.82  400 |   -0.02 1604 |  +13.85  559 |  UC San Diego
 686  Lauryn Swann              =  +1.80      154  |   +0.07 1486 |   +1.73  315 |  +27.40  167 |  Rutgers
 687  Baylee Lowder             =  +1.79      179  |   +1.13  693 |   +0.66  946 |   +4.22 1142 |  Coastal Carolina
 688  Oshauna Holland           =  +1.79      321  |   +2.51  214 |   -0.72 2296 |   +7.21  910 |  Wake Forest
 689  Dani Ceseretti            =  +1.79      372  |   +2.08  318 |   -0.30 1880 |   +1.18 1385 |  Villanova
 690  Lea Bartelme              =  +1.79      270  |   +0.68  992 |   +1.10  623 |  +15.61  488 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Manuella Alves            =  +1.78      150  |   +0.71  969 |   +1.07  640 |  +33.92   74 |  Illinois
 692  Kathy Kersaint            =  +1.78      301  |   +0.54 1097 |   +1.24  541 |   +7.87  860 |  Monmouth
 693  Lauren Jacobs             =  +1.77      173  |   +0.71  967 |   +1.06  649 |  +25.46  206 |  Ole Miss
 694  Erica Moon                =  +1.77      308  |   +0.67 1003 |   +1.11  620 |   +3.68 1188 |  Georgia Tech
 695  Kaniya Boyd               =  +1.77      370  |   +0.53 1100 |   +1.24  537 |   +6.90  942 |  Texas A&M
 696  Allison Kaminski          =  +1.76       98  |   +1.56  500 |   +0.21 1383 |   -0.72 1532 |  FDU
 697  Tabitha Betson            =  +1.76      194  |   +0.91  839 |   +0.86  791 |  +27.72  158 |  Michigan St.
 698  Evelina Otto              =  +1.76      186  |   +1.40  573 |   +0.36 1216 |  +16.18  468 |  Utah
 699  Elli Guiney               =  +1.76      369  |   +0.09 1468 |   +1.67  333 |   +5.30 1051 |  Pepperdine
 700  Ella Riggs                =  +1.76      194  |   +0.79  917 |   +0.97  714 |   -5.67 1958 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Desrae Kyles              =  +1.76      186  |   +0.38 1206 |   +1.38  457 |  +21.94  288 |  Ole Miss
 702  Whitley Rogers            =  +1.76      261  |   +1.89  377 |   -0.13 1692 |  +12.08  624 |  Arkansas
 703  Keiara Curtis             =  +1.76      191  |   +1.13  691 |   +0.63  974 |   +2.98 1239 |  New Mexico
 704  Aaliyah Blanchard         =  +1.76      365  |   +0.33 1250 |   +1.42  431 |   +3.84 1174 |  Middle Tenn.
 705  Sarah Rambus              =  +1.75      321  |   +0.95  805 |   +0.80  839 |  +14.22  544 |  Syracuse
 706  Niamya Holloway           =  +1.75      245  |   +0.06 1501 |   +1.70  323 |   +2.34 1288 |  Creighton
 707  Destiny Thomas            =  +1.75      173  |   +2.45  224 |   -0.70 2276 |  +17.37  430 |  Murray St.
 708  Taliyah Parker            =  +1.75      183  |   -0.11 1650 |   +1.86  276 |  +12.38  610 |  Florida
 709  Alyssa Sand               =  +1.75      278  |   +0.49 1125 |   +1.25  532 |   +4.71 1098 |  St. Thomas (MN)
 710  Ann Zachariah             =  +1.75      256  |   +1.23  653 |   +0.52 1080 |  +11.19  658 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Rhian Stokes              =  +1.75      127  |   +0.00 1555 |   +1.74  308 |   +2.27 1293 |  Saint Joseph's
 712  Kayla King                =  +1.75      180  |   +0.81  903 |   +0.94  741 |  +14.63  525 |  Houston
 713  Ivana Krajina             =  +1.74      105  |   +0.26 1309 |   +1.48  408 |  +21.07  320 |  LMU (CA)
 714  Mimi Thiero               =  +1.74      107  |   +0.61 1039 |   +1.13  602 |  +30.68  118 |  Maryland
 715  Jalynn Bristow            =  +1.74      366  |   +0.11 1444 |   +1.63  352 |  +10.50  690 |  Texas Tech
 716  Amber Bullard             =  +1.74      258  |   +0.56 1074 |   +1.17  581 |   +9.65  746 |  Cincinnati
 717  Somto Okafor              =  +1.73      118  |   +0.54 1095 |   +1.19  572 |  +15.03  511 |  UCLA
 718  Mary Hollensteiner        =  +1.73      165  |   +0.61 1045 |   +1.13  604 |   +8.66  807 |  Harvard
 719  Laniah Wills              =  +1.73      200  |   +2.40  234 |   -0.67 2259 |  +21.76  296 |  Butler
 720  Jordan Wood               =  +1.73      104  |   +0.95  804 |   +0.78  860 |  +15.67  485 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Sitaya Fagan              =  +1.73      197  |   +1.06  734 |   +0.67  939 |  +25.33  209 |  Southern California
 722  Vanessa Harris            =  +1.72      350  |   +1.06  732 |   +0.66  949 |   +9.21  774 |  Florida
 723  Vanessa McManus           =  +1.72      190  |   +1.35  602 |   +0.37 1201 |  +10.68  681 |  Monmouth
 724  Alice Veilleux            =  +1.72      351  |   +1.43  558 |   +0.29 1294 |   +0.85 1409 |  Bradley
 725  Morgan Stewart            =  +1.72      301  |   +1.63  481 |   +0.09 1506 |  +15.82  481 |  Florida St.
 726  Hila Karsh                =  +1.71      178  |   +1.16  678 |   +0.55 1050 |   +8.21  836 |  Xavier
 727  Inia Jones                =  +1.71      262  |   +2.11  307 |   -0.40 1984 |   +5.07 1067 |  Bradley
 728  Taliyah Logwood           =  +1.71      193  |   +1.39  580 |   +0.32 1269 |   +7.62  878 |  Temple
 729  Orlagh Gormley            =  +1.70      394  |   +1.63  480 |   +0.07 1513 |   -2.82 1711 |  Providence
 730  Sinai Douglas             =  +1.70      229  |   +1.38  589 |   +0.33 1262 |   -1.63 1618 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Elena Alvarez Castellanos =  +1.70      293  |   +0.48 1136 |   +1.22  556 |   +6.16  988 |  Davidson
 732  Adja Kane                 =  +1.69      351  |   +1.26  644 |   +0.44 1147 |   +9.69  743 |  SMU
 733  Ja'Kyah Smith             =  +1.69      290  |   +0.31 1273 |   +1.39  454 |  +19.98  351 |  Tulane
 734  Brooklynn Renn            =  +1.69      248  |   +1.27  635 |   +0.42 1163 |  +11.15  660 |  Kansas
 735  Izzie Harms               =  +1.69      122  |   +0.03 1525 |   +1.66  343 |  +11.03  667 |  Boise St.
 736  Vivian Iwuchukwu          =  +1.68      333  |   +2.01  341 |   -0.33 1920 |   +9.05  782 |  Florida
 737  Alaina Williams           =  +1.68      221  |   +1.01  764 |   +0.67  943 |   +9.39  764 |  UMBC
 738  Quanirah Montague         =  +1.68      210  |   +0.58 1064 |   +1.10  625 |  +11.60  641 |  Auburn
 739  Candace Kpetikou          =  +1.67      333  |   +1.11  700 |   +0.56 1040 |  +12.33  611 |  UCF
 740  London Weaver             =  +1.67      200  |   +0.44 1158 |   +1.23  552 |  +12.68  597 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Trinity Moore             =  +1.67      311  |   +0.81  894 |   +0.85  793 |  +10.70  679 |  James Madison
 742  Dymonique Maxie           =  +1.67      250  |   +1.22  656 |   +0.45 1140 |   +6.93  938 |  UC San Diego
 743  Averie Lower              =  +1.67      183  |   +1.00  777 |   +0.67  938 |  +23.24  256 |  Arizona St.
 744  Daniele Paunksnyte        =  +1.67      389  |   +1.38  590 |   +0.29 1299 |   +6.93  939 |  Boston College
 745  Jasmyn Cooper-Derba       =  +1.66      433  |   +2.38  240 |   -0.71 2293 |   +5.72 1030 |  Northwestern
 746  Emilija Dakic             =  +1.66      140  |   +0.76  937 |   +0.90  766 |  +21.09  319 |  Iowa St.
 747  Cassidy Geddes            =  +1.66      262  |   -0.24 1762 |   +1.90  264 |   +4.49 1118 |  William & Mary
 748  Daniela López             =  +1.66      292  |   -0.02 1567 |   +1.67  335 |   +5.76 1022 |  ETSU
 749  Lilah Moore               =  +1.66      195  |   +0.05 1509 |   +1.61  358 |   +0.06 1467 |  Northern Colo.
 750  Marisa Frost              =  +1.65      281  |   +2.45  226 |   -0.80 2364 |   +0.20 1455 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Lani Smallwood            =  +1.65      121  |   +0.66 1011 |   +0.99  694 |  +24.02  235 |  Mississippi St.
 752  Taylor Young              =  +1.64      351  |   +1.78  420 |   -0.14 1703 |   +4.59 1107 |  Oregon St.
 753  Ainaya Williams           =  +1.64      245  |   +0.16 1406 |   +1.48  409 |   +7.02  927 |  Memphis
 754  Ava Uhrich                =  +1.64      371  |   +1.04  747 |   +0.60  998 |   +1.89 1319 |  Southern Utah
 755  Athena Tomlinson          =  +1.64      441  |   +0.59 1050 |   +1.04  654 |   +7.07  918 |  Boston College
 756  Juliann Woodard           =  +1.64      434  |   +0.67 1000 |   +0.97  713 |   +7.51  884 |  High Point
 757  Lara Alonso               =  +1.64      231  |   +0.49 1128 |   +1.15  594 |   +5.98 1004 |  Oregon St.
 758  Kaelyn Hamilton           =  +1.64      313  |   +1.83  398 |   -0.19 1760 |  +10.14  717 |  Houston
 759  Myanna Hatchette          =  +1.64      354  |   +0.13 1421 |   +1.50  401 |   +6.61  954 |  Siena
 760  Neleigh Gessert           =  +1.63      233  |   +0.82  887 |   +0.81  829 |   +3.03 1234 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jelena Bulajic            =  +1.63      363  |   +1.67  461 |   -0.04 1619 |   +9.24  772 |  Purdue
 762  Yohana Fami               =  +1.62      176  |   -0.60 2109 |   +2.22  169 |  +19.00  379 |  St. John's (NY)
 763  Grace Ndubueze            =  +1.62      121  |   -0.05 1600 |   +1.67  334 |  +23.42  252 |  Mississippi St.
 764  Maia Jones                =  +1.62      306  |   +3.08  113 |   -1.46 2813 |   +4.12 1150 |  Santa Clara
 765  London Caldwell           =  +1.61      155  |   +1.15  681 |   +0.46 1123 |   +4.78 1094 |  Delaware
 766  Deb Okechukwu             =  +1.61      104  |   +1.04  752 |   +0.58 1021 |  +15.24  501 |  Stony Brook
 767  JaNyla Bush               =  +1.61      240  |   -0.30 1821 |   +1.91  262 |   +8.34  824 |  Missouri St.
 768  Skylar Jones              =  +1.61      223  |   +2.02  338 |   -0.41 1995 |  +22.56  277 |  Baylor
 769  Kamie Ellis               =  +1.61      171  |   +1.64  472 |   -0.03 1615 |   +5.82 1017 |  Ohio
 770  Amandine Amorich          =  +1.61      201  |   -0.21 1738 |   +1.82  289 |   +3.66 1190 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jordana Codio             =  +1.60      231  |   -0.08 1626 |   +1.69  325 |  +17.08  445 |  Georgia
 772  Teigh Yeast               =  +1.60      366  |   +0.18 1387 |   +1.42  432 |   +1.52 1351 |  Robert Morris
 773  Rachel Wirts              =  +1.60      111  |   +0.49 1129 |   +1.11  617 |   +6.30  978 |  Villanova
 774  Jenessa Cotton            =  +1.60      142  |   -0.10 1638 |   +1.70  321 |  +11.51  645 |  Sacramento St.
 775  Bryn Martin               =  +1.60      131  |   +0.87  862 |   +0.73  889 |  +22.72  273 |  Ohio St.
 776  Kennedy Henry             =  +1.60      420  |   +2.49  219 |   -0.89 2453 |   -0.37 1504 |  Villanova
 777  Amaya Stewart             =  +1.60      275  |   +1.42  563 |   +0.18 1414 |  +11.00  669 |  Rhode Island
 778  Grace Slaughter           =  +1.60      455  |   +2.71  171 |   -1.12 2608 |   +8.98  786 |  Missouri
 779  Aimee Michel              =  +1.59      358  |   +1.32  619 |   +0.27 1314 |   +9.59  749 |  New Mexico St.
 780  Aniss Tagayi              =  +1.59      273  |   +1.54  513 |   +0.05 1527 |   -0.96 1554 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Ja'naya Meyers            =  +1.59      199  |   +1.64  471 |   -0.06 1634 |  -13.04 2464 |  Morgan St.
 782  GiGi Gamble               =  +1.59      348  |   +1.53  515 |   +0.06 1523 |   +7.45  890 |  Monmouth
 783  Alyse Aby                 =  +1.59      202  |   +0.18 1383 |   +1.40  444 |   +8.40  818 |  Eastern Wash.
 784  Bella Toomey              =  +1.58      103  |   +0.18 1386 |   +1.40  445 |  +18.61  394 |  UNCW
 785  Hayleigh Breland          =  +1.58      399  |   +1.72  441 |   -0.14 1705 |   +9.30  767 |  Southern Miss.
 786  Kam Herring               =  +1.58      124  |   +1.39  582 |   +0.19 1400 |  +14.28  542 |  Marquette
 787  Chelby Jordan             =  +1.58      359  |   +1.43  557 |   +0.15 1449 |   -6.46 2026 |  Belmont
 788  Ashley Singhateh          =  +1.58      385  |   +1.48  535 |   +0.10 1496 |   -0.30 1493 |  Indiana St.
 789  Meghan Schultz            =  +1.58      182  |   -0.09 1627 |   +1.67  339 |   +6.57  957 |  Green Bay
 790  Jaliya Davis              =  +1.58      388  |   +1.69  455 |   -0.11 1676 |  +10.05  724 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kyla Hollier              =  +1.58      103  |   +0.74  947 |   +0.83  806 |  +18.44  401 |  Colorado St.
 792  Taija Sta. Maria          =  +1.58      308  |   +0.09 1464 |   +1.48  407 |   +6.14  992 |  Pepperdine
 793  Florence Dallow           =  +1.57      220  |   +0.89  849 |   +0.69  923 |  +10.87  672 |  Portland
 794  Natasa Tausova            =  +1.57      237  |   +1.72  440 |   -0.15 1717 |   +9.09  779 |  San Francisco
 795  Natalie Picton            =  +1.57      358  |   -0.02 1575 |   +1.59  367 |   +6.95  937 |  Sacramento St.
 796  Kylie Buckley             =  +1.57      196  |   +0.93  825 |   +0.64  971 |   +7.85  862 |  St. Bonaventure
 797  Aubrey Beckham            =  +1.57      283  |   -0.63 2138 |   +2.20  175 |  +16.35  462 |  Georgia
 798  Emmy Ersdala              =  +1.57      100  |   +0.52 1104 |   +1.04  657 |   +9.79  735 |  UC Davis
 799  Channah Gannon            =  +1.56      162  |   +0.15 1410 |   +1.41  437 |   -4.44 1856 |  Southern Ind.
 800  Emma Schoen               =  +1.56      150  |   +1.56  499 |   +0.00 1580 |  +17.58  425 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Tootie Lockett            =  +1.55      261  |   +1.12  696 |   +0.43 1156 |  +17.34  433 |  Mississippi St.
 802  Bella Flemings            =  +1.55      246  |   +0.45 1150 |   +1.10  627 |   +8.42  815 |  Duke
 803  Zyanna Walker             =  +1.55      303  |   +0.20 1377 |   +1.35  469 |  +13.84  560 |  Colorado
 804  Amy Terrian               =  +1.54      231  |   -0.18 1715 |   +1.72  318 |  +22.43  280 |  Michigan St.
 805  Paloma Garcia Rosado      =  +1.53      227  |   +0.07 1485 |   +1.47  417 |   +2.64 1272 |  Hofstra
 806  Maddy Potts               =  +1.53      174  |   +0.30 1279 |   +1.24  544 |   -1.80 1628 |  Saint Joseph's
 807  Julia Coleman             =  +1.53      327  |   +1.55  503 |   -0.02 1603 |   +9.68  744 |  UIC
 808  Daejah Richmond           =  +1.52      337  |   +0.32 1265 |   +1.21  562 |   +7.49  886 |  Memphis
 809  Natalie Wetzel            =  +1.52      193  |   +1.40  572 |   +0.12 1475 |  +18.73  392 |  Miami (FL)
 810  Kloe Froebe               =  +1.52      393  |   +1.72  439 |   -0.20 1768 |  +13.91  556 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Brooke Bender             =  +1.52       97  |   +0.56 1072 |   +0.95  731 |  +10.79  675 |  Villanova
 812  Natalia Martinez          =  +1.51      381  |   +0.69  991 |   +0.82  816 |   +4.26 1137 |  San Diego St.
 813  Addie Biel                =  +1.51      190  |   +1.11  705 |   +0.40 1184 |   +4.06 1154 |  App State
 814  Kendall Carruthers        =  +1.50      247  |   +0.55 1089 |   +0.96  728 |   +3.21 1221 |  Toledo
 815  Jade Jones                =  +1.50      290  |   -0.55 2062 |   +2.05  223 |   +9.08  780 |  Cincinnati
 816  Sina Höllerl              =  +1.50      179  |   +0.91  836 |   +0.59 1009 |  +25.87  199 |  Oklahoma
 817  Eva Agba                  =  +1.50      269  |   +0.53 1098 |   +0.96  720 |  +11.40  650 |  New Mexico St.
 818  Ella Trinkaus             =  +1.49      175  |   +0.24 1335 |   +1.25  529 |   +7.13  915 |  St. Bonaventure
 819  Sofia Munoz               =  +1.49      170  |   +1.17  675 |   +0.31 1274 |   +9.18  777 |  Georgia Tech
 820  De'Naya Rippey            =  +1.48      252  |   +1.93  365 |   -0.44 2030 |  +10.46  694 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Maggie Hutka              =  +1.48      225  |   +0.42 1174 |   +1.06  646 |   +3.81 1177 |  Idaho St.
 822  Janessa Kelley            =  +1.48      153  |   +0.22 1354 |   +1.26  525 |   -9.50 2243 |  Alabama A&M
 823  Mackenzie Shivers         =  +1.48      123  |   +0.73  954 |   +0.75  875 |  +14.45  534 |  Oregon St.
 824  Mikaia Litza              =  +1.48      506  |   +2.38  238 |   -0.91 2461 |   +5.75 1023 |  DePaul
 825  La'Nya Foster             =  +1.47      318  |   +2.19  282 |   -0.72 2303 |   +5.54 1038 |  Georgia Tech
 826  Safi Kolliegbo            =  +1.47      282  |   +1.20  668 |   +0.27 1318 |   +0.97 1401 |  Delaware
 827  Camryn Tade               =  +1.47      337  |   +1.16  679 |   +0.31 1276 |   +3.94 1165 |  Army West Point
 828  Chelsea Bishop            =  +1.47      188  |   +1.40  575 |   +0.07 1517 |   +3.89 1167 |  UT Arlington
 829  Alonya Waldon             =  +1.47      157  |   +2.10  310 |   -0.64 2222 |   +2.82 1254 |  North Florida
 830  Nicole Ogun               =  +1.47      348  |   +0.64 1021 |   +0.82  812 |   -7.15 2075 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Kamora Pruitt             =  +1.46      232  |   +0.08 1479 |   +1.38  455 |   +7.52  883 |  NC State
 832  Clare Valentine           =  +1.46      259  |   +0.10 1453 |   +1.35  468 |   +3.75 1183 |  Idaho St.
 833  McKinley Willardson       =  +1.46      233  |   -0.72 2218 |   +2.18  181 |   +7.79  865 |  California Baptist
 834  Ella Wigal                =  +1.45      211  |   -0.84 2313 |   +2.29  150 |   -0.65 1522 |  Winthrop
 835  Noa Morro                 =  +1.45      172  |   -0.43 1961 |   +1.87  273 |  +34.64   66 |  LSU
 836  Rebecca Donnelly          =  +1.44      310  |   +1.88  380 |   -0.44 2025 |   +2.20 1297 |  UC Davis
 837  Tessa Liggio              =  +1.44      298  |   +1.76  429 |   -0.32 1912 |   +1.31 1368 |  Bucknell
 838  Reganne Reardon           =  +1.44      234  |   +1.25  645 |   +0.19 1405 |   +4.17 1146 |  Army West Point
 839  Raiane Dos Santos         =  +1.43      175  |   +0.84  880 |   +0.59 1002 |   +7.15  913 |  Stony Brook
 840  Sarah Owona               =  +1.43      308  |   +0.58 1057 |   +0.85  797 |   +9.80  733 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kayla Cooper              =  +1.43      379  |   +1.34  608 |   +0.10 1500 |   +7.96  854 |  Southern Ill.
 842  Destiny Bynum-Johnson     =  +1.43      316  |   +1.09  715 |   +0.34 1245 |   -1.26 1578 |  Howard
 843  Chinenye Odenigbo         =  +1.42      248  |   +1.07  724 |   +0.34 1238 |   +5.82 1016 |  Massachusetts
 844  Payton Muma               =  +1.41      205  |   +1.55  505 |   -0.13 1697 |   -6.32 2009 |  Wyoming
 845  Carleigh Wenzel           =  +1.41      197  |   +0.35 1232 |   +1.06  647 |  +23.57  248 |  Virginia Tech
 846  Esmeralda Enriquez        =  +1.41      382  |   +1.25  647 |   +0.16 1433 |  +11.09  664 |  Houston
 847  Gina Nikola Pirjak        =  +1.41      249  |   -0.44 1971 |   +1.85  281 |  +17.63  424 |  Tulsa
 848  Emma Briggs               =  +1.41      336  |   +0.30 1277 |   +1.11  618 |  +11.76  634 |  Furman
 849  Jasleen Green             =  +1.40      335  |   +2.58  199 |   -1.17 2642 |   +7.03  926 |  Arizona
 850  Chloe Spreen              =  +1.40      152  |   +0.44 1159 |   +0.96  723 |  +11.20  656 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Miriley Simon             =  +1.40      207  |   +1.03  756 |   +0.37 1202 |   +1.54 1349 |  North Dakota St.
 852  Reagan Hurst              =  +1.40      226  |   +1.28  630 |   +0.12 1478 |   +6.44  964 |  Massachusetts
 853  Nasi Simmons              =  +1.40      188  |   +0.54 1092 |   +0.85  794 |   +7.41  892 |  Columbia
 854  Harissoum Coulibaly       =  +1.40      245  |   +0.72  960 |   +0.67  936 |  +17.07  446 |  Tennessee
 855  Anyla Herbert             =  +1.39      325  |   +0.95  806 |   +0.44 1149 |   +3.04 1232 |  Iona
 856  Ashna Tambe               =  +1.39       97  |   +0.82  893 |   +0.57 1030 |  +12.76  592 |  Penn
 857  Kira Reynolds             =  +1.39      180  |   +0.12 1435 |   +1.27  519 |  +16.83  450 |  Colorado
 858  Marissa Gingrich          =  +1.39      114  |   +0.07 1482 |   +1.32  494 |  +15.52  492 |  NJIT
 859  Brooklynn Haywood         =  +1.39      310  |   +0.84  878 |   +0.54 1059 |  +10.59  686 |  Oregon
 860  Ashlinn James             =  +1.38      153  |   +0.83  882 |   +0.55 1055 |  +22.67  275 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jamisyn Stinson           =  +1.38      243  |   +1.94  361 |   -0.56 2141 |   +0.19 1457 |  North Florida
 862  Yakiya Milton             =  +1.38      108  |   +0.58 1058 |   +0.79  845 |  +20.94  326 |  Clemson
 863  Emily Eadie               =  +1.37      222  |   +0.69  982 |   +0.67  937 |   +6.58  955 |  Princeton
 864  Anna Liepina              =  +1.37      149  |   +0.72  964 |   +0.65  959 |  +19.21  373 |  Miami (FL)
 865  Xamiya Walton             =  +1.36      252  |   +1.39  583 |   -0.03 1614 |   +5.84 1014 |  Northwestern
 866  Alicia Mitchell           =  +1.36      117  |   +1.10  708 |   +0.26 1330 |  +11.59  643 |  Columbia
 867  Carmen Morales Romero     =  +1.36      201  |   +1.87  382 |   -0.52 2097 |  +11.57  644 |  Southern Ill.
 868  Alyssa Koerkenmeier       =  +1.36      281  |   -0.33 1849 |   +1.69  326 |   +6.75  950 |  Saint Louis
 869  Hannah Kohn               =  +1.35      341  |   +1.39  579 |   -0.04 1621 |  +12.39  609 |  South Fla.
 870  J'Niya Weaver             =  +1.35      179  |   +1.26  641 |   +0.09 1507 |   -0.88 1547 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  TaTianna Stovall          =  +1.35      245  |   +1.06  733 |   +0.28 1305 |  +10.12  720 |  Chattanooga
 872  Samira Khalil             =  +1.35      107  |   +2.03  334 |   -0.68 2265 |   +7.89  859 |  Elon
 873  Chloe Dix                 =  +1.34      154  |   +0.92  832 |   +0.43 1159 |   +7.07  919 |  Columbia
 874  Izzy Sullivan             =  +1.34      164  |   +0.78  925 |   +0.56 1036 |   -1.22 1574 |  Nevada
 875  Reyleigh Hess             =  +1.34      279  |   +1.32  616 |   +0.02 1559 |   +8.26  829 |  California Baptist
 876  Ariel Little              =  +1.34      261  |   +0.33 1249 |   +1.01  684 |   +7.99  851 |  Stony Brook
 877  Karisma Flores            =  +1.33      215  |   +0.36 1223 |   +0.97  715 |   +8.25  831 |  UC Santa Barbara
 878  Jada Kendrick             =  +1.33      216  |   -0.91 2366 |   +2.24  165 |   +2.66 1269 |  Howard
 879  Amaya Williams            =  +1.33      160  |   +0.30 1274 |   +1.03  668 |  +21.91  289 |  Arizona St.
 880  Brooke McLeod             =  +1.32      295  |   +0.08 1471 |   +1.23  546 |   +6.44  965 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Jaleesa Molina            =  +1.32      232  |   -0.28 1802 |   +1.60  362 |  +11.74  636 |  Syracuse
 882  Tiara Bellamy             =  +1.31      240  |   +0.76  939 |   +0.56 1044 |   +7.05  924 |  UMBC
 883  Lauren Johnson            =  +1.31      271  |   -0.12 1651 |   +1.43  429 |   +3.01 1236 |  Utah Valley
 884  Loghan Johnson            =  +1.31      171  |   +0.51 1113 |   +0.80  836 |  +12.73  594 |  UNCW
 885  Mikayla Werner            =  +1.31      286  |   -0.58 2089 |   +1.88  269 |   +3.54 1202 |  St. Thomas (MN)
 886  Raevin Washington         =  +1.31      249  |   +1.46  541 |   -0.15 1721 |   +9.96  725 |  Duquesne
 887  Mackenzie Pettinelli      =  +1.31      247  |   +0.67  997 |   +0.63  972 |   +6.18  987 |  St. Bonaventure
 888  Kinley Lewis              =  +1.30      175  |   +0.10 1459 |   +1.20  567 |  +11.07  665 |  James Madison
 889  Claire Fraser             =  +1.30      315  |   +1.54  511 |   -0.24 1812 |   +3.95 1161 |  Seattle U
 890  Courtenay Lee             =  +1.30      107  |   +0.01 1548 |   +1.29  511 |   -6.98 2064 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Aubrey Shaw               =  +1.30      173  |   +0.02 1539 |   +1.28  515 |   +6.48  963 |  Harvard
 892  Ava Schmidt               =  +1.30      109  |   +0.59 1051 |   +0.70  910 |  +16.41  461 |  Santa Clara
 893  Grace McDonough           =  +1.30      296  |   +1.41  567 |   -0.12 1686 |  +10.86  673 |  James Madison
 894  Harmonie Ware             =  +1.29      177  |   +0.25 1322 |   +1.04  655 |  +16.33  463 |  Georgia
 895  Shadasia Brackens         =  +1.29      266  |   +1.01  767 |   +0.28 1303 |   +0.48 1435 |  Old Dominion
 896  Lauren Bailey             =  +1.29      153  |   -0.41 1953 |   +1.71  319 |  +16.81  451 |  Furman
 897  Laylah Reese              =  +1.29      261  |   -0.31 1826 |   +1.60  365 |   -3.19 1743 |  Central Ark.
 898  Imani Lester              =  +1.29      196  |   -0.13 1660 |   +1.42  435 |  +16.88  448 |  Rutgers
 899  Kejia Ran                 =  +1.28      206  |   +0.29 1285 |   +1.00  693 |   +7.30  902 |  Xavier
 900  Idara Udo                 =  +1.28      257  |   -0.03 1577 |   +1.31  497 |   -2.28 1667 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Brianne Bailey            =  +1.28      129  |   +0.91  834 |   +0.37 1206 |   +2.96 1241 |  Montana St.
 902  Gabbie Grooms             =  +1.28      282  |   +0.32 1256 |   +0.96  727 |  +10.13  718 |  Chattanooga
 903  Kristen McMillan          =  +1.28      271  |   +0.01 1547 |   +1.27  521 |   +2.81 1255 |  Indiana St.
 904  Danae Powell              =  +1.28      267  |   -1.49 2731 |   +2.76   73 |   +8.24  832 |  LMU (CA)
 905  Viki Matulevicius         =  +1.27      133  |   +0.70  976 |   +0.57 1029 |   +3.01 1237 |  Towson
 906  Shannon Blacher           =  +1.27      235  |   +0.39 1201 |   +0.89  775 |   -7.49 2097 |  Southern Ind.
 907  Mable Doumbia             =  +1.27      229  |   +0.06 1505 |   +1.21  561 |   +7.41  893 |  FIU
 908  Solenne Olenga            =  +1.27      229  |   +0.31 1270 |   +0.96  726 |   -0.48 1509 |  Lamar University
 909  Kate Clarke               =  +1.26      474  |   +0.81  896 |   +0.46 1131 |   +5.75 1024 |  DePaul
 910  Kobe Johnson              =  +1.26      126  |   +0.66 1007 |   +0.60  997 |   +4.18 1144 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jessica Petrie            =  +1.25      188  |   +0.47 1138 |   +0.78  854 |  +15.66  486 |  Indiana
 912  Joanie Quinn              =  +1.25      302  |   +0.63 1033 |   +0.63  976 |   -3.58 1778 |  La Salle
 913  Anastasija Veljovic       =  +1.25      282  |   -1.14 2544 |   +2.39  126 |   +6.43  967 |  Fordham
 914  Jayda McNabb              =  +1.24      374  |   +0.71  970 |   +0.53 1065 |   +3.05 1230 |  Air Force
 915  Jadyn Atchison            =  +1.24      246  |   +1.63  476 |   -0.40 1983 |   -1.13 1565 |  App State
 916  Stella Lockhart           =  +1.23      162  |   +0.23 1341 |   +1.00  689 |   +7.04  925 |  Georgetown
 917  Summer Yancy              =  +1.23      360  |   +0.50 1119 |   +0.73  888 |   +5.52 1039 |  George Mason
 918  Brilee Price              =  +1.23      173  |   +0.43 1170 |   +0.81  831 |  +10.54  688 |  Austin Peay
 919  Theresa Biladi            =  +1.23      300  |   +0.91  835 |   +0.32 1266 |   -3.46 1768 |  FDU
 920  Emily Robinson            =  +1.23      418  |   +1.39  581 |   -0.16 1728 |  +10.59  685 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Brooke Wilson             =  +1.23      266  |   -0.11 1645 |   +1.34  480 |   +4.41 1125 |  Army West Point
 922  Carmaya Bowman            =  +1.23      156  |   +0.21 1367 |   +1.02  671 |   -1.96 1644 |  Mercyhurst
 923  Jayden McBride            =  +1.23      181  |   +1.08  723 |   +0.15 1443 |   +2.02 1311 |  App State
 924  NYA.ROBERTSON             =  +1.23      200  |   +1.10  710 |   +0.13 1468 |  +19.82  355 |  Tennessee
 925  Sophia Gregory            =  +1.22      226  |   -0.43 1966 |   +1.66  344 |   -2.13 1655 |  Liberty
 926  Praise Egharevba          =  +1.22      142  |   +0.40 1184 |   +0.82  817 |   +3.48 1206 |  UTSA
 927  Malia Ruud                =  +1.22      253  |   -0.11 1648 |   +1.32  487 |   -1.60 1616 |  Washington St.
 928  Kynnedi Davis             =  +1.21      299  |   +1.29  626 |   -0.08 1651 |   +7.73  871 |  Southern Ill.
 929  Elisabeth Aegisdottir     =  +1.21      198  |   +0.56 1076 |   +0.65  957 |   -1.93 1638 |  Liberty
 930  Awa Fane                  =  +1.21      150  |   -0.29 1808 |   +1.50  402 |   +9.45  759 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Morgan Hawkins            =  +1.20      188  |   +1.23  652 |   -0.03 1608 |  -13.45 2485 |  Northern Ariz.
 932  Fiona Madigan             =  +1.20      105  |   +0.33 1254 |   +0.88  780 |   +4.13 1147 |  NIU
 933  Molly Rullo               =  +1.20      319  |   +1.00  770 |   +0.20 1398 |   +2.88 1249 |  Drexel
 934  AVERY.HURST               =  +1.20      314  |   +1.34  606 |   -0.15 1718 |   -6.76 2052 |  Kansas City
 935  Zara Russell              =  +1.20      170  |   +1.06  731 |   +0.13 1464 |  +16.31  464 |  California
 936  Eve Alexander             =  +1.19      160  |   +0.32 1263 |   +0.87  784 |   +2.02 1309 |  FGCU
 937  Hodaya Kabada             =  +1.18      119  |   +0.62 1036 |   +0.56 1039 |   +4.12 1149 |  CSUN
 938  Toby Nweke                =  +1.18       95  |   -0.17 1704 |   +1.35  473 |  +12.08  625 |  Princeton
 939  Alannah Nerocker          =  +1.18      195  |   -1.40 2688 |   +2.58   94 |   +2.16 1301 |  Bethune-Cookman
 940  Kyla Bryant               =  +1.18      268  |   +0.71  966 |   +0.46 1121 |   +4.97 1078 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Adrianna Gonzalez         =  +1.17      361  |   +1.44  555 |   -0.26 1845 |   +2.83 1253 |  Iona
 942  Marley Bell               =  +1.17      146  |   +1.24  649 |   -0.07 1637 |   +3.57 1198 |  Bethune-Cookman
 943  Kortney Doman             =  +1.16      377  |   +0.14 1419 |   +1.03  667 |   +1.07 1391 |  Southern Utah
 944  Angelica Velez            =  +1.16      206  |   +0.71  975 |   +0.46 1130 |  +14.30  541 |  Syracuse
 945  Kyiah Prestridge          =  +1.16      260  |   +1.57  497 |   -0.41 1994 |  +12.70  595 |  Arkansas
 946  Olivia Johnston           =  +1.16      218  |   -0.09 1630 |   +1.25  531 |   -0.92 1551 |  Lehigh
 947  Shariah Gailes            =  +1.16      241  |   +1.43  560 |   -0.27 1852 |   -1.43 1593 |  Canisius
 948  Esther Rodellar           =  +1.16      194  |   +0.63 1030 |   +0.53 1074 |   -0.57 1516 |  Sam Houston
 949  Laine McGurk              =  +1.16      317  |   -0.08 1618 |   +1.24  543 |   +3.02 1235 |  Drexel
 950  Teryn Gardner             =  +1.16      317  |   +2.12  300 |   -0.97 2505 |   +3.95 1163 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Caterina Piatti           =  +1.15      322  |   +1.72  437 |   -0.57 2150 |   +8.58  812 |  Virginia
 952  Zoe Brooks                =  +1.15      301  |   +0.60 1046 |   +0.55 1058 |   +4.94 1082 |  NC State
 953  Darrionna Howard          =  +1.15      215  |   +0.83  884 |   +0.32 1272 |   -2.01 1649 |  N.C. A&T
 954  Casey Harter              =  +1.15      464  |   +2.27  264 |   -1.12 2611 |   +4.22 1141 |  Northwestern
 955  Ally Hollifield           =  +1.15      319  |   +0.09 1463 |   +1.05  651 |   +7.62  874 |  Western Caro.
 956  Yahmani McKayle           =  +1.14      371  |   +0.24 1330 |   +0.90  764 |   +2.14 1302 |  Massachusetts
 957  Camila De Pool            =  +1.14      100  |   +0.11 1442 |   +1.03  666 |   +4.31 1131 |  Col. of Charleston
 958  Grace Galbavy             =  +1.14      243  |   -1.02 2466 |   +2.16  185 |   +8.08  846 |  Wake Forest
 959  Jeriyah Baines            =  +1.14      100  |   +0.63 1026 |   +0.50 1086 |   +0.68 1421 |  East Texas A&M
 960  Aniya Hooker              =  +1.14      318  |   +1.66  462 |   -0.53 2106 |   +3.53 1203 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Gabby Robinson            =  +1.13      103  |   +0.34 1243 |   +0.79  851 |   +0.93 1404 |  Cal Poly
 962  McKayla Hosley            =  +1.13      166  |   +0.78  926 |   +0.35 1224 |   -2.61 1691 |  Longwood
 963  Jocelyne Grier            =  +1.12      454  |   +0.76  940 |   +0.37 1208 |   +6.10  994 |  Boston College
 964  Opal Bird                 =  +1.12      360  |   +0.55 1085 |   +0.57 1027 |   +5.45 1043 |  Wake Forest
 965  Rebecca Osei-Owusu        =  +1.12      297  |   +0.77  928 |   +0.35 1229 |   -4.75 1882 |  FDU
 966  Alayna Rocco              =  +1.12      151  |   +0.35 1236 |   +0.77  865 |   +5.35 1047 |  Harvard
 967  Hillary Dawson            =  +1.12      193  |   +0.42 1176 |   +0.70  911 |  +16.54  459 |  Louisiana Tech
 968  Gabriella Kelley          =  +1.12      127  |   +0.55 1080 |   +0.56 1037 |   +9.53  753 |  Penn
 969  Seleh Harmon              =  +1.12      290  |   +1.46  540 |   -0.35 1931 |   +5.69 1031 |  Pepperdine
 970  Taya Ellis                =  +1.11      242  |   -0.28 1790 |   +1.39  453 |  +19.82  354 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kylee Hunt                =  +1.11      321  |   -0.04 1591 |   +1.15  590 |   -2.42 1677 |  ULM
 972  Fiona Hastick             =  +1.11      307  |   +0.42 1171 |   +0.68  925 |   +3.30 1214 |  Army West Point
 973  Paulina Hernandez         =  +1.10      242  |   +0.64 1025 |   +0.47 1119 |   -3.16 1741 |  Youngstown St.
 974  Ivona Djikanovic          =  +1.10      281  |   +0.77  930 |   +0.33 1247 |   +4.84 1089 |  St. Bonaventure
 975  Olivia Leung              =  +1.10      395  |   +0.72  963 |   +0.38 1197 |   +4.87 1085 |  Dayton
 976  Marta Fernandez           =  +1.10      228  |   +0.99  790 |   +0.11 1486 |   +7.76  868 |  Cincinnati
 977  McKynnlie Dalan           =  +1.10      184  |   +0.58 1062 |   +0.52 1082 |   +6.34  974 |  Gonzaga
 978  Ramiyah Byrd              =  +1.09      114  |   +0.74  946 |   +0.35 1226 |  +14.63  526 |  Wake Forest
 979  Kennedy Umeh              =  +1.09      131  |   +0.13 1424 |   +0.96  721 |   -2.72 1700 |  Stanford
 980  Kaliyah Sain              =  +1.09      328  |   +1.12  694 |   -0.03 1616 |   -5.61 1950 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Caitlin Staley            =  +1.09      128  |   +0.87  864 |   +0.22 1364 |  +29.98  124 |  Alabama
 982  Amirah Anderson           =  +1.09      341  |   +1.55  506 |   -0.46 2044 |  +24.05  234 |  Alabama
 983  Jada Maples               =  +1.09       98  |   +1.04  748 |   +0.05 1534 |  +18.26  409 |  Missouri
 984  Yasmeen Schmidt           =  +1.08      199  |   +0.80  906 |   +0.28 1306 |   +8.24  833 |  Grand Canyon
 985  Ava Andrews               =  +1.08      248  |   +0.69  985 |   +0.39 1189 |   -0.66 1523 |  Delaware
 986  Delilah Soltys            =  +1.08      285  |   -0.19 1717 |   +1.26  523 |   +8.87  799 |  James Madison
 987  Allie Ziebell             =  +1.08      173  |   +1.18  673 |   -0.10 1668 |   +9.60  748 |  UConn
 988  Adama Badjie Coly         =  +1.08      206  |   +0.77  932 |   +0.31 1279 |   +7.02  928 |  FIU
 989  Savannah Curry            =  +1.08      201  |   +0.27 1307 |   +0.81  827 |  +13.80  561 |  South Fla.
 990  Lucia France              =  +1.08      173  |   +0.76  934 |   +0.31 1278 |   +6.88  945 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Paris Gilmore             =  +1.07      164  |   +0.82  889 |   +0.25 1341 |   +8.27  828 |  Marshall
 992  Meri Kanerva              =  +1.07      393  |   +0.46 1148 |   +0.61  989 |   +3.26 1217 |  Xavier
 993  Jocelyn Land              =  +1.07      227  |   +1.20  669 |   -0.13 1696 |   -2.80 1709 |  Montana
 994  Lyriq Mastin              =  +1.07      217  |   -0.01 1564 |   +1.08  633 |   +3.34 1213 |  Tennessee Tech
 995  Nicole Torresani          =  +1.07      369  |   +0.17 1397 |   +0.90  769 |   +6.87  946 |  VCU
 996  Bri Robinson              =  +1.07      220  |   +0.11 1447 |   +0.96  724 |   +8.87  798 |  South Dakota
 997  Eris Lester               =  +1.07      125  |   +1.16  680 |   -0.09 1655 |  +16.65  455 |  Virginia
 998  Malia Lenz                =  +1.07      104  |   +0.86  866 |   +0.20 1386 |  +11.90  629 |  Vermont
 999  Sammie Wagner             =  +1.06      290  |   +1.78  422 |   -0.71 2292 |   +3.87 1170 |  San Diego
1000  Destiny Thomas            =  +1.06      252  |   +0.84  876 |   +0.22 1376 |   +5.06 1071 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Kylie Ray                 =  +1.06      435  |   +1.23  651 |   -0.17 1744 |   +2.78 1258 |  San Diego
1002  Zachara Perkins           =  +1.06      412  |   +1.05  740 |   +0.00 1575 |  +14.83  516 |  Rutgers
1003  Aima Ofunrein             =  +1.06      246  |   +1.37  595 |   -0.31 1900 |   +1.34 1364 |  Brown
1004  Kayl Petersen             =  +1.05      307  |   +0.72  961 |   +0.33 1253 |   +5.34 1048 |  Marquette
1005  Maren Westin              =  +1.05      126  |   +0.46 1149 |   +0.59 1004 |   +7.76  866 |  Green Bay
1006  Monet Dance               =  +1.05      205  |   +0.36 1224 |   +0.69  924 |   +3.77 1182 |  William & Mary
1007  Angela Carroll            =  +1.04      238  |   +1.13  688 |   -0.09 1657 |   +3.55 1200 |  Arkansas St.
1008  Whitney Hart              =  +1.04      232  |   +0.81  897 |   +0.23 1356 |   +8.41  817 |  Southern Miss.
1009  Melicia Nelson            =  +1.03      186  |   +0.06 1494 |   +0.97  710 |   +2.52 1279 |  Southern Utah
1010  Evie Bruce                =  +1.03      138  |   +0.80  908 |   +0.24 1354 |  +13.26  580 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Rubi Gray                 =  +1.03      246  |   -0.18 1712 |   +1.21  564 |  +13.50  569 |  Fresno St.
1012  Amanda Muse               =  +1.03      115  |   +0.69  986 |   +0.34 1239 |  +19.83  353 |  UCLA
1013  Regan Williams            =  +1.03      144  |   +0.55 1079 |   +0.48 1108 |   +8.12  843 |  Kansas
1014  Helena Danielewicz        =  +1.03      235  |   +0.82  888 |   +0.20 1389 |   +8.07  847 |  Wake Forest
1015  Maggie Taylor             =  +1.03      140  |   +0.25 1325 |   +0.78  856 |   +2.11 1304 |  Drake
1016  Mariyah Noel              =  +1.03      220  |   -1.40 2687 |   +2.42  118 |   +7.94  856 |  Kansas
1017  Brynna Pukis              =  +1.03      215  |   -0.33 1846 |   +1.35  470 |  +12.48  605 |  Idaho
1018  Abbey Schreacke           =  +1.02      183  |   +1.46  539 |   -0.44 2028 |  +10.73  677 |  Missouri
1019  Kendall Hendrix           =  +1.02      245  |   -0.11 1644 |   +1.13  605 |   -2.92 1726 |  Loyola Chicago
1020  Julia Dalan               =  +1.02      226  |   +0.20 1368 |   +0.82  824 |  +10.16  715 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Keira Scott               =  +1.02      223  |   -0.17 1700 |   +1.19  575 |  +15.10  508 |  Syracuse
1022  Hadley Thul               =  +1.02      253  |   +1.88  381 |   -0.86 2425 |   -2.30 1672 |  South Dakota St.
1023  Mia Broom                 =  +1.02      419  |   +1.10  714 |   -0.08 1647 |   +4.51 1114 |  Columbia
1024  Sara Mangan               =  +1.02      299  |   +1.87  385 |   -0.85 2416 |   +5.51 1040 |  Portland
1025  Lucile Jerome             =  +1.01      376  |   +1.98  351 |   -0.97 2508 |   +2.87 1250 |  Xavier
1026  Lana McCarthy             =  +1.01      223  |   +0.79  915 |   +0.22 1371 |   +9.92  727 |  Fairfield
1027  Tierney Madigan           =  +1.01      315  |   +1.66  464 |   -0.65 2241 |   -3.21 1746 |  Milwaukee
1028  Alyssa Berry              =  +1.00      189  |   +0.96  798 |   +0.04 1540 |   +4.23 1139 |  Purdue Fort Wayne
1029  Elina Aarnisalo           =  +1.00      243  |   +1.54  508 |   -0.54 2121 |   +7.13  914 |  UCLA
1030  Elise Horne               =  +1.00      130  |   +0.85  872 |   +0.15 1445 |   -6.08 1992 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Mya Moore                 =  +1.00      324  |   +0.74  945 |   +0.26 1332 |   -0.29 1492 |  Creighton
1032  Sophie Hawkinson          =  +1.00      229  |   +0.98  791 |   +0.01 1565 |   -0.83 1540 |  North Dakota St.
1033  Kaitlin Cassidy           =  +1.00      184  |   +0.67 1002 |   +0.33 1251 |   -1.94 1641 |  SIUE
1034  Anne Bair                 =  +1.00      308  |   +0.85  871 |   +0.15 1451 |   +3.51 1204 |  George Washington
1035  Nile Muguira Orbe         =  +0.99      157  |   +0.04 1518 |   +0.95  729 |   +1.49 1354 |  Western Mich.
1036  Ellie McDermid            =  +0.99      386  |   -0.02 1569 |   +1.01  681 |   +0.12 1465 |  Bradley
1037  Asha Nightingale          =  +0.99      169  |   +0.18 1384 |   +0.81  830 |   +7.18  911 |  Davidson
1038  Rylie Hite                =  +0.99      217  |   +0.95  813 |   +0.04 1538 |   -0.33 1497 |  East Carolina
1039  Dany Diaz                 =  +0.99      215  |   -0.60 2113 |   +1.58  371 |   +9.66  745 |  Siena
1040  Shay Ijiwoye              =  +0.98      456  |   +0.94  815 |   +0.04 1537 |   -5.02 1902 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Dora Kastl                =  +0.98      224  |   +1.21  662 |   -0.23 1804 |   +6.44  966 |  Yale
1042  Ayala Oren                =  +0.98      402  |   +0.47 1142 |   +0.51 1084 |   +8.09  845 |  Duquesne
1043  Karrington Asp            =  +0.98      264  |   +0.75  941 |   +0.23 1358 |   -1.28 1579 |  North Dakota St.
1044  Samirah Mamoudou          =  +0.98      215  |   +1.65  470 |   -0.67 2252 |   -4.10 1826 |  Jacksonville
1045  Kaylea Lacey              =  +0.98      286  |   +0.94  822 |   +0.04 1535 |   +3.10 1228 |  Wichita St.
1046  Erin Condron              =  +0.98      275  |   +0.16 1404 |   +0.82  820 |   +2.65 1270 |  UC San Diego
1047  Anala Nelson              =  +0.97      292  |   -0.31 1834 |   +1.29  510 |   +5.38 1046 |  ETSU
1048  Cori Allen                =  +0.97      233  |   +0.89  845 |   +0.08 1510 |   +5.64 1035 |  Dayton
1049  Avery Sussex              =  +0.97      349  |   +0.64 1020 |   +0.33 1260 |   +0.69 1419 |  UC Davis
1050  Olivia Schmitt            =  +0.97       97  |   +0.31 1272 |   +0.66  947 |  +17.93  419 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Kiera Pemberton           =  +0.97      303  |   +0.82  892 |   +0.15 1447 |   +4.74 1096 |  San Diego
1052  Isaline Alexander         =  +0.97      117  |   +0.43 1167 |   +0.53 1067 |  +27.33  169 |  Michigan St.
1053  Jenna Lawrence            =  +0.96       96  |   +0.94  819 |   +0.03 1553 |  +19.18  375 |  Clemson
1054  Brianna Mead              =  +0.96      252  |   +1.07  729 |   -0.10 1671 |   -1.23 1576 |  North Florida
1055  Gianna Smith              =  +0.96      120  |   +1.05  742 |   -0.09 1658 |  +14.59  529 |  Colorado St.
1056  Ashleigh Battle           =  +0.96      200  |   -0.34 1870 |   +1.30  501 |   -7.42 2093 |  Charleston So.
1057  Pinja Paananen            =  +0.96      101  |   +0.29 1284 |   +0.67  941 |  +10.65  682 |  Sacramento St.
1058  Jaelynn Housey            =  +0.96      306  |   +0.13 1422 |   +0.82  813 |   -1.74 1625 |  Fla. Atlantic
1059  Amelia Pfeiffer           =  +0.96      151  |   +0.40 1188 |   +0.56 1046 |   +6.25  983 |  Tennessee Tech
1060  Hannah Linthacum          =  +0.95      228  |   +0.81  898 |   +0.14 1453 |   +7.05  922 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Kate Wernli               =  +0.95      212  |   +0.61 1041 |   +0.34 1243 |   -0.67 1527 |  New Mexico
1062  Landon Forbes             =  +0.95      197  |   +0.78  923 |   +0.17 1426 |   +7.62  876 |  Missouri St.
1063  Adriana Robles            =  +0.95      280  |   -0.02 1568 |   +0.97  718 |   -2.89 1723 |  UTSA
1064  Madison Naro              =  +0.95      294  |   +0.30 1280 |   +0.65  956 |   +6.56  958 |  UC Santa Barbara
1065  Martina Boba              =  +0.95      252  |   +0.22 1353 |   +0.73  892 |   +8.99  785 |  Bryant
1066  Piper Engelby             =  +0.95      330  |   -0.34 1860 |   +1.28  514 |   +6.26  981 |  NJIT
1067  Jessica Ajayi             =  +0.95      135  |   +0.83  883 |   +0.11 1484 |   +7.99  852 |  San Diego
1068  Nia Scott                 =  +0.94      308  |   +0.28 1291 |   +0.66  950 |   +8.70  804 |  Bryant
1069  Kennedy Harris            =  +0.94      252  |   +0.43 1164 |   +0.50 1087 |  +13.93  555 |  West Virginia
1070  Emma Haan                 =  +0.94      339  |   +1.95  357 |   -1.01 2539 |   +2.94 1243 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Kennedy Holman            =  +0.94      147  |   -0.79 2273 |   +1.73  316 |  +12.61  599 |  Oregon
1072  Rieyan DeSouze            =  +0.93      217  |   +0.23 1340 |   +0.70  913 |   +8.34  823 |  Texas A&M
1073  Cerina Rolle              =  +0.92      351  |   +1.07  726 |   -0.15 1714 |   -1.60 1617 |  FGCU
1074  Lynn Peters               =  +0.92      116  |   +0.71  971 |   +0.22 1377 |   +1.36 1360 |  Liberty
1075  Jazmyne Jackson           =  +0.92      348  |   +1.69  452 |   -0.77 2337 |   -0.64 1520 |  Louisiana
1076  Savanna Creal             =  +0.92      261  |   +0.95  814 |   -0.02 1607 |   +3.85 1171 |  Vermont
1077  Destinee Hooks            =  +0.92      339  |   +0.50 1121 |   +0.42 1162 |   +9.48  756 |  Texas Tech
1078  Ashley Redd               =  +0.92      208  |   -0.52 2037 |   +1.44  427 |   +1.61 1348 |  Binghamton
1079  Macy Spencer              =  +0.92      397  |   -0.27 1782 |   +1.18  577 |   +6.05  999 |  VCU
1080  Krista Lukasevica         =  +0.92      183  |   -0.31 1833 |   +1.23  551 |   +3.36 1209 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Kate Amelotte             =  +0.91      173  |   -0.17 1703 |   +1.08  635 |   +0.35 1447 |  Creighton
1082  Natalie Fox               =  +0.91      215  |   -0.31 1829 |   +1.22  558 |   +3.17 1225 |  William & Mary
1083  Jyah LoVett               =  +0.90      265  |   +0.38 1208 |   +0.53 1073 |   +1.69 1344 |  Toledo
1084  Grace Mbugua              =  +0.90      138  |   +0.58 1061 |   +0.32 1267 |  +26.40  188 |  Louisville
1085  Tessa Grady               =  +0.90      308  |   +1.26  642 |   -0.36 1941 |   +1.87 1322 |  Coastal Carolina
1086  Tamya Smith               =  +0.90      238  |   +1.80  409 |   -0.90 2459 |   +3.84 1175 |  Memphis
1087  Jasmyn Lott               =  +0.89      341  |   +1.17  676 |   -0.28 1865 |   -1.46 1599 |  UNLV
1088  Sylvie Jackson            =  +0.89      113  |   -0.00 1560 |   +0.90  767 |   +8.39  820 |  Davidson
1089  Caroline Mullins          =  +0.89      264  |   +1.34  607 |   -0.45 2041 |   +2.71 1264 |  Coastal Carolina
1090  Princess Okafor Nweze     =  +0.89      142  |   +0.60 1049 |   +0.29 1298 |   +0.80 1411 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jaelynn Scott             =  +0.89       99  |   +0.27 1297 |   +0.61  983 |  +21.11  316 |  Tulsa
1092  Evyn Carrier              =  +0.88      171  |   +1.33  609 |   -0.45 2036 |   +9.44  761 |  UIC
1093  Heloisa Carrera           =  +0.88      291  |   +0.16 1402 |   +0.72  895 |  +19.01  378 |  Arizona St.
1094  Raven Preston             =  +0.88      196  |   +0.95  809 |   -0.07 1640 |   -0.17 1486 |  App State
1095  Maliyah Meeks             =  +0.88      163  |   +0.79  920 |   +0.09 1501 |   -2.83 1713 |  Troy
1096  E'Marriha Johnson         =  +0.88      180  |   +1.73  434 |   -0.85 2414 |  +12.88  589 |  Louisiana Tech
1097  Miyah Verse               =  +0.87      345  |   +0.27 1304 |   +0.60  994 |   +6.14  990 |  Texas A&M
1098  Kayleigh Heckel           =  +0.87      124  |   +0.20 1371 |   +0.67  940 |   +7.62  877 |  UConn
1099  Alexis Cortez             =  +0.86      333  |   +0.99  787 |   -0.12 1689 |   +2.59 1276 |  Air Force
1100  Stephanie Okechukwu       =  +0.86      191  |   -0.03 1582 |   +0.89  771 |  +12.53  602 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Ines Bettencourt          =  +0.86      332  |   -0.14 1672 |   +1.00  690 |   +3.04 1233 |  Gonzaga
1102  Veronaye Charlton         =  +0.85      224  |   +0.28 1292 |   +0.58 1020 |   +5.96 1005 |  Austin Peay
1103  Gia Vukona                =  +0.85      121  |   +0.01 1552 |   +0.85  795 |   +3.13 1226 |  Idaho St.
1104  Ava Leroux                =  +0.85      213  |   +1.14  686 |   -0.29 1871 |   +1.51 1352 |  Robert Morris
1105  Tatum Woodson             =  +0.85      234  |   -0.15 1674 |   +1.00  691 |   -7.47 2095 |  Belmont
1106  Tamia Watkins             =  +0.85      311  |   +0.33 1253 |   +0.52 1078 |   +3.36 1210 |  Elon
1107  Neenah George             =  +0.85      281  |   +1.40  576 |   -0.55 2129 |   -4.10 1827 |  Northern Colo.
1108  Filippa Tilliander        =  +0.85      151  |   -0.88 2344 |   +1.73  314 |  +10.48  692 |  Oregon
1109  Anna Foley                =  +0.85      201  |   +0.58 1059 |   +0.26 1320 |   +1.00 1399 |  Villanova
1110  Jovi Lefotu               =  +0.84      208  |   -0.61 2120 |   +1.45  420 |   -3.46 1769 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Winner Bartholomew        =  +0.84      246  |   +0.56 1068 |   +0.27 1315 |   +6.80  948 |  Georgetown
1112  Emmah McAmis              =  +0.84      299  |   +1.28  629 |   -0.45 2035 |   +4.26 1135 |  ETSU
1113  Katie Donovan             =  +0.84      276  |   +0.20 1375 |   +0.64  967 |   +1.37 1358 |  Davidson
1114  Anaiah Jenkins            =  +0.83      140  |   +0.26 1312 |   +0.58 1022 |   -0.85 1544 |  Radford
1115  J'Adore Young             =  +0.83      344  |   +1.06  736 |   -0.22 1798 |   -3.70 1786 |  Providence
1116  Mackenzie Chatfield       =  +0.83      421  |   +0.65 1015 |   +0.18 1413 |   -3.13 1737 |  Washington St.
1117  Sania Richardson          =  +0.83      274  |   -0.57 2083 |   +1.40  446 |   +9.46  758 |  Auburn
1118  Angela Williams           =  +0.83      247  |   +0.70  978 |   +0.12 1469 |   +4.79 1092 |  UMBC
1119  Ajong Lual                =  +0.83      100  |   -0.01 1561 |   +0.83  808 |   +9.32  766 |  Sacramento St.
1120  Gabby Casey               =  +0.82      303  |   +1.04  751 |   -0.22 1790 |   -3.86 1804 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Reese Zemitis             =  +0.81      319  |   +1.22  659 |   -0.40 1988 |   -0.23 1488 |  Bucknell
1122  Mya Kone                  =  +0.81      370  |   -0.92 2371 |   +1.73  312 |   +1.75 1338 |  Middle Tenn.
1123  Kaemyn Bekemeier          =  +0.81      353  |   -0.60 2111 |   +1.41  439 |   +5.11 1062 |  Missouri St.
1124  Mallory Miller            =  +0.81      118  |   +0.95  807 |   -0.14 1711 |  +15.54  491 |  Florida
1125  Olivia Olson              =  +0.81      365  |   +0.28 1295 |   +0.53 1068 |   +5.18 1057 |  Marshall
1126  Lydia Ledford             =  +0.81      237  |   -0.34 1859 |   +1.14  595 |   +9.32  765 |  Chattanooga
1127  Aniyah Ruddock            =  +0.81      255  |   +1.05  743 |   -0.24 1824 |   +2.67 1268 |  Arkansas St.
1128  Zoe Shaw                  =  +0.80      120  |   +0.55 1087 |   +0.26 1334 |  +13.24  581 |  UC Santa Barbara
1129  Millie Pearson            =  +0.80      123  |   +0.69  983 |   +0.11 1489 |   -7.48 2096 |  Morehead St.
1130  Mia Mancini               =  +0.80      337  |   +0.27 1298 |   +0.53 1072 |   +8.07  848 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Larissa Hubbard           =  +0.80      136  |   -1.23 2593 |   +2.02  235 |   +5.34 1049 |  Lamar University
1132  Gerda Raulusaityte        =  +0.80      273  |   +0.38 1205 |   +0.41 1170 |   +5.11 1061 |  Arizona
1133  Crislyn Rose              =  +0.79      426  |   +1.62  483 |   -0.83 2400 |   +0.92 1405 |  Arkansas St.
1134  Deborah Davenport         =  +0.79      152  |   -1.03 2475 |   +1.82  288 |  +18.39  403 |  Arizona St.
1135  Talia Maxwell             =  +0.79      236  |   +1.77  423 |   -0.99 2519 |   -0.34 1500 |  Cal St. Fullerton
1136  Sharnecce Currie-Jelks    =  +0.78      361  |   +1.38  586 |   -0.60 2188 |   +9.44  760 |  Murray St.
1137  Carmen Richardson         =  +0.78      263  |   -1.27 2626 |   +2.05  224 |   +4.75 1095 |  ETSU
1138  KaMyra Barber             =  +0.77      223  |   +0.20 1374 |   +0.58 1018 |   +5.00 1076 |  North Texas
1139  Macey Fegan               =  +0.77      332  |   +1.08  722 |   -0.31 1896 |   -6.14 1996 |  Akron
1140  Soma Okolo                =  +0.77      113  |   +0.79  912 |   -0.02 1602 |  +19.74  357 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Krystal Arnason           =  +0.77      238  |   -0.20 1731 |   +0.97  711 |   +2.06 1306 |  Idaho St.
1142  Janae Kent                =  +0.77      313  |   +0.80  910 |   -0.03 1612 |   +5.06 1070 |  Texas A&M
1143  Kirston Verhulst          =  +0.76      320  |   +0.27 1306 |   +0.50 1092 |   +1.05 1392 |  Middle Tenn.
1144  Stella Sakalas            =  +0.76      116  |   +1.00  774 |   -0.24 1823 |  +18.89  382 |  BYU
1145  Ivy Brown                 =  +0.76      243  |   -0.34 1866 |   +1.10  626 |  +12.29  613 |  Fresno St.
1146  Jasmine Timmerson         =  +0.76      166  |   -0.33 1858 |   +1.09  631 |   +5.78 1020 |  Davidson
1147  Gabriela Escorial Ferrero =  +0.75      162  |   +0.39 1199 |   +0.37 1209 |   +5.65 1033 |  Seattle U
1148  Ashleigh Connor           =  +0.75      352  |   +0.50 1120 |   +0.25 1335 |  +10.45  696 |  Iowa St.
1149  Talayah Walker            =  +0.75      391  |   +1.50  526 |   -0.75 2316 |   +0.92 1406 |  Georgia Tech
1150  KK Brodie                 =  +0.75      245  |   -0.04 1593 |   +0.79  850 |   -7.53 2104 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Believe Tshibangu         =  +0.74      207  |   +0.28 1288 |   +0.46 1126 |   -6.16 1997 |  Eastern Mich.
1152  Sofia Alonso              =  +0.74      383  |   +2.52  212 |   -1.77 2940 |   +5.94 1007 |  California Baptist
1153  Francie Morris            =  +0.74      262  |   +0.37 1212 |   +0.37 1210 |   -7.67 2117 |  Samford
1154  Mia Kalich                =  +0.74      261  |   +0.33 1251 |   +0.41 1174 |   -1.95 1642 |  Youngstown St.
1155  Samara Morrow             =  +0.74      161  |   +1.35  605 |   -0.61 2192 |  +13.14  584 |  Abilene Christian
1156  Trinity Rowe              =  +0.74      331  |   +1.45  546 |   -0.72 2298 |   -0.37 1501 |  Western Ky.
1157  Jocelyn Schiller          =  +0.73      259  |   +0.99  789 |   -0.25 1836 |   -1.08 1564 |  North Dakota St.
1158  Nila Giraud               =  +0.73      134  |   +0.32 1255 |   +0.41 1172 |   +8.29  827 |  Siena
1159  Jania Akins               =  +0.73      112  |   +0.27 1299 |   +0.45 1132 |   -4.93 1897 |  Canisius
1160  Amiyah Buchanan           =  +0.73      185  |   +1.11  703 |   -0.38 1968 |   -8.27 2168 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Belle Ratliff             =  +0.73      219  |   -0.02 1576 |   +0.75  877 |   -2.88 1722 |  North Florida
1162  Salma Khedr               =  +0.72      269  |   -0.39 1930 |   +1.12  613 |   +7.35  901 |  UIC
1163  Cail Jahnke               =  +0.72      107  |   -0.17 1699 |   +0.88  779 |  +18.26  410 |  Colorado
1164  Aicha Bah                 =  +0.71      270  |   +0.43 1166 |   +0.28 1310 |   -2.83 1714 |  Washington St.
1165  Emmie Streams-Stevens     =  +0.71      228  |   +0.61 1043 |   +0.10 1492 |   -6.63 2042 |  Maine
1166  Ari Woodard               =  +0.71      290  |   +0.88  857 |   -0.17 1736 |   +2.29 1292 |  Seton Hall
1167  Lev Feiman                =  +0.71      237  |   -0.23 1749 |   +0.94  743 |   +5.30 1050 |  UC San Diego
1168  Emma Leon                 =  +0.71      129  |   +0.96  802 |   -0.25 1827 |   -2.13 1654 |  Liberty
1169  Jing Xuan Zheng           =  +0.71      375  |   -0.41 1945 |   +1.11  616 |   -8.29 2171 |  Tennessee St.
1170  Saroiya Ajomale           =  +0.71      343  |   +1.41  571 |   -0.70 2277 |   +0.46 1436 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Aolani Woldai             =  +0.70      267  |   -0.85 2323 |   +1.56  380 |   +3.56 1199 |  UTEP
1172  Marta Guilera             =  +0.70      228  |   -0.42 1954 |   +1.12  612 |   -1.39 1587 |  Winthrop
1173  Olivia Klanac             =  +0.70      318  |   +2.68  176 |   -1.98 3007 |   +1.51 1353 |  Coastal Carolina
1174  Brittany Harshaw          =  +0.70      360  |   +0.99  786 |   -0.29 1873 |   +9.78  736 |  Kansas
1175  Samantha Serrano          =  +0.70      214  |   -0.24 1764 |   +0.94  739 |   -0.80 1536 |  East Texas A&M
1176  Erica Carr                =  +0.70      248  |   +0.44 1162 |   +0.26 1325 |  -10.45 2307 |  Northwestern St.
1177  Bella Pucci               =  +0.69      424  |   +0.15 1409 |   +0.54 1064 |   -0.93 1552 |  Binghamton
1178  Amit Arieli               =  +0.69      201  |   +0.95  812 |   -0.26 1841 |   -7.97 2144 |  Campbell
1179  Kendall Perry             =  +0.68      119  |   -0.22 1741 |   +0.90  765 |  +12.10  623 |  Georgetown
1180  Hilary Behrens            =  +0.68      110  |   +1.65  469 |   -0.97 2503 |   +0.06 1468 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Laia Crespin Pastor       =  +0.68      330  |   +0.92  833 |   -0.24 1813 |   +5.09 1063 |  VCU
1182  Shakira Gresham           =  +0.67      175  |   -0.14 1665 |   +0.81  826 |   -5.90 1973 |  Longwood
1183  Eleonora Villa            =  +0.67      319  |   -0.09 1629 |   +0.76  870 |   -3.69 1785 |  Washington St.
1184  Tristan Rickenbacker      =  +0.67      159  |   +0.49 1123 |   +0.18 1418 |   -1.15 1567 |  East Carolina
1185  Madisyn Jordan            =  +0.67      165  |   -0.08 1622 |   +0.75  878 |   +7.29  903 |  Wake Forest
1186  Helen Holley              =  +0.67      191  |   +0.40 1191 |   +0.27 1316 |   -3.94 1808 |  Ball St.
1187  Vivian Onugha             =  +0.66      223  |   +0.09 1466 |   +0.57 1031 |   -2.56 1687 |  Fla. Atlantic
1188  Aurora Almón              =  +0.66      105  |   -0.30 1814 |   +0.95  730 |  +11.67  640 |  Florida
1189  Torin Rogers              =  +0.66      273  |   -0.32 1838 |   +0.98  706 |   -2.32 1673 |  App State
1190  Tish Blackwood            =  +0.66      206  |   -0.36 1899 |   +1.02  676 |   +8.07  849 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Cherie Spencer            =  +0.66      285  |   -0.06 1602 |   +0.71  900 |   +4.64 1103 |  North Texas
1192  Fanta Kone                =  +0.65      233  |   -0.25 1765 |   +0.90  768 |   -1.54 1606 |  Sam Houston
1193  Shy Hawkins               =  +0.65      112  |   -0.74 2236 |   +1.40  447 |  +17.14  444 |  Syracuse
1194  Shamira Morton            =  +0.65      175  |   +0.96  801 |   -0.31 1898 |   +2.63 1273 |  Seton Hall
1195  Angelina Hodgens          =  +0.65      110  |   -0.31 1828 |   +0.96  725 |   -6.75 2051 |  Sacred Heart
1196  Sanaa Tripp               =  +0.65      158  |   -0.80 2284 |   +1.45  422 |  +14.43  536 |  St. John's (NY)
1197  Naya Ojukwu               =  +0.64      145  |   +0.52 1105 |   +0.12 1470 |  +15.05  510 |  California
1198  Meredith Tippner          =  +0.64      337  |   -0.52 2035 |   +1.16  584 |   +7.01  929 |  High Point
1199  Ava Miles                 =  +0.64      141  |   +0.73  953 |   -0.09 1654 |  +25.36  207 |  Nebraska
1200  Sarah Miller              =  +0.64      209  |   -0.43 1962 |   +1.07  642 |   +3.74 1185 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Lizzy Gruber              =  +0.64      297  |   +1.00  778 |   -0.36 1943 |   -4.05 1819 |  Maine
1202  Lia Anderson              =  +0.63      143  |   +0.31 1266 |   +0.32 1271 |   +5.47 1042 |  Ga. Southern
1203  Abby Krzewinski           =  +0.63      114  |   -0.56 2078 |   +1.19  570 |   -0.81 1539 |  North Dakota St.
1204  Anna Gooden               =  +0.63      286  |   +1.00  769 |   -0.38 1963 |   +8.97  788 |  Kansas
1205  TeSani Green              =  +0.63      116  |   +0.61 1042 |   +0.01 1564 |   +0.93 1403 |  Lamar University
1206  Kimmie Hicks              =  +0.62      162  |   +0.48 1137 |   +0.15 1450 |  +10.45  695 |  UNCW
1207  Ava Sawi                  =  +0.62      194  |   -0.25 1766 |   +0.87  785 |  +10.44  697 |  Furman
1208  Sophia Askew-Goncalves    =  +0.62      115  |   +0.67 1001 |   -0.05 1628 |  -11.00 2339 |  Grambling
1209  Jada Hunter               =  +0.62      244  |   -1.25 2610 |   +1.87  275 |  +10.63  683 |  Fresno St.
1210  Amourie Porter            =  +0.61      285  |   +0.63 1032 |   -0.01 1593 |   +8.98  787 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Angelina Nice             =  +0.61      306  |   -1.21 2583 |   +1.82  287 |   -3.99 1813 |  Radford
1212  Antonicia Moultrie        =  +0.61      195  |   +0.22 1351 |   +0.39 1190 |   -1.37 1582 |  Ohio
1213  Emmy Stout                =  +0.61      224  |   -0.35 1888 |   +0.96  722 |   -4.38 1849 |  Liberty
1214  Kyra Anderson             =  +0.61      252  |   +0.51 1115 |   +0.10 1491 |  +18.87  384 |  Texas St.
1215  Maria Konstantinidou      =  +0.61      107  |   +0.12 1427 |   +0.48 1106 |   +4.31 1130 |  San Diego St.
1216  Vivien Nejašmić           =  +0.61      264  |   -0.72 2215 |   +1.33  485 |   -2.76 1705 |  La Salle
1217  Sydney Huber              =  +0.60      297  |   +2.28  260 |   -1.67 2903 |  +10.44  698 |  Murray St.
1218  Jaeda Murphy              =  +0.60      318  |   -0.08 1620 |   +0.68  926 |   -3.42 1761 |  Milwaukee
1219  Claudia Acin              =  +0.60      133  |   +1.91  369 |   -1.31 2736 |   -3.02 1731 |  Liberty
1220  Giana Hoddinott           =  +0.60      178  |   -0.04 1588 |   +0.64  965 |   +1.41 1357 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Ma'Riya Vincent           =  +0.60      314  |   +0.49 1133 |   +0.11 1483 |   +1.91 1317 |  Wichita St.
1222  Nuria Mucongo             =  +0.60      131  |   -0.18 1711 |   +0.77  864 |   -4.95 1899 |  ULM
1223  Elizabeth Gentry          =  +0.59      285  |   -1.35 2662 |   +1.95  252 |   +1.43 1355 |  Utah Valley
1224  Kearra Jones              =  +0.59      219  |   -0.01 1565 |   +0.61  990 |   -0.32 1496 |  Howard
1225  Sumayah Sugapong          =  +0.59      374  |   +0.77  931 |   -0.18 1746 |   +6.24  984 |  Arizona
1226  Olivia O'Meally           =  +0.59      123  |   -0.64 2152 |   +1.24  542 |   +6.49  962 |  NJIT
1227  Luisa Vydrova             =  +0.59      300  |   -0.34 1874 |   +0.93  746 |   +4.61 1104 |  Yale
1228  Ramiah Augurson           =  +0.59      237  |   -0.90 2358 |   +1.49  406 |   +8.66  808 |  Southern Miss.
1229  Nevaeh Caffey             =  +0.59      462  |   +1.49  533 |   -0.90 2455 |   +7.06  920 |  Missouri
1230  CJ Latta                  =  +0.59      198  |   +0.79  913 |   -0.20 1772 |   +1.81 1330 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  PATIENCE JOHN             =  +0.58      113  |   +0.42 1173 |   +0.16 1431 |  -11.17 2359 |  UMES
1232  Lilli Barnes              =  +0.58      326  |   +1.07  727 |   -0.49 2071 |   -3.67 1784 |  Ball St.
1233  Cambree Blackham          =  +0.58      325  |   -0.61 2117 |   +1.19  574 |   -0.15 1484 |  Utah Valley
1234  Kamari Sims               =  +0.58      263  |   +1.04  753 |   -0.46 2043 |   +3.63 1193 |  George Washington
1235  Kameryn Dorsey            =  +0.57      253  |   -0.22 1742 |   +0.79  844 |   +0.60 1423 |  Binghamton
1236  Ni'Kiah Chesterfield      =  +0.57      232  |   +1.05  741 |   -0.48 2068 |   +6.38  971 |  Marshall
1237  Avory DeCoite             =  +0.56      122  |   +0.12 1428 |   +0.44 1143 |   -0.84 1541 |  Montana
1238  Madison Howard            =  +0.56      210  |   +1.35  603 |   -0.78 2350 |   +8.42  816 |  Syracuse
1239  Chauncey Andersen         =  +0.56      195  |   -0.33 1852 |   +0.89  770 |   +7.49  887 |  UC Santa Barbara
1240  Naomy Zonzon-Huyghe       =  +0.56      192  |   -1.03 2472 |   +1.59  369 |   +5.17 1058 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Stella Szabo              =  +0.56      266  |   +1.71  446 |   -1.15 2629 |   -4.42 1853 |  Pacific
1242  Jordyn DeVaughn           =  +0.56      302  |   +0.43 1169 |   +0.13 1465 |   +2.81 1256 |  Air Force
1243  Hailee Swain              =  +0.56      396  |   +0.45 1154 |   +0.11 1488 |   -3.60 1780 |  Stanford
1244  Terrayah McCoy            =  +0.56      249  |   +1.26  640 |   -0.70 2282 |   -3.81 1798 |  East Texas A&M
1245  Kennedy Langham           =  +0.56      191  |   -0.73 2227 |   +1.29  507 |   +1.26 1371 |  Southern Miss.
1246  Tyonna Bailey             =  +0.56      401  |   +0.79  916 |   -0.23 1808 |   +3.88 1168 |  Saint Louis
1247  Milana Nenadic            =  +0.56      108  |   +1.08  720 |   -0.52 2103 |   +0.72 1415 |  Seattle U
1248  KLEIGHONNA.GRABLE         =  +0.55      120  |   -1.05 2488 |   +1.60  360 |   -6.51 2030 |  South Carolina St.
1249  Naylee Cortes             =  +0.55      173  |   +0.06 1497 |   +0.49 1095 |   +8.89  795 |  UNCW
1250  Gracyn Lovette            =  +0.55      343  |   +0.37 1218 |   +0.18 1409 |   -4.62 1871 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Ava Raymond               =  +0.55      236  |   +0.30 1275 |   +0.25 1345 |   +1.85 1323 |  UT Arlington
1252  Grace Booth               =  +0.55      301  |   +0.89  846 |   -0.35 1933 |   +2.05 1307 |  USC Upstate
1253  Alli Zajac                =  +0.55      186  |   +1.55  501 |   -1.01 2536 |   -7.09 2070 |  Eastern Mich.
1254  Addisen Mastriano         =  +0.55       97  |   +0.25 1326 |   +0.30 1292 |   -2.75 1702 |  Detroit Mercy
1255  Cyriah Griffin            =  +0.54      236  |   -0.63 2140 |   +1.18  579 |   +6.25  982 |  VCU
1256  Indiah Hutchinson         =  +0.54      107  |   +0.56 1075 |   -0.01 1596 |   -0.71 1530 |  Howard
1257  Savannah Stricker         =  +0.54      138  |   -0.03 1585 |   +0.58 1019 |   -1.45 1597 |  New Mexico
1258  Rose Simpson              =  +0.54      185  |   +0.72  965 |   -0.17 1741 |   +0.19 1456 |  UNC Greensboro
1259  Pien Steenbergen          =  +0.54      193  |   -0.39 1932 |   +0.93  750 |   +5.49 1041 |  Texas A&M
1260  Danika Galea              =  +0.53      106  |   +0.09 1467 |   +0.45 1138 |   -3.15 1738 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Quinn Vice                =  +0.53      289  |   +0.65 1016 |   -0.12 1687 |   -2.29 1671 |  Drake
1262  Kadidia Toure             =  +0.52      117  |   +1.15  682 |   -0.62 2205 |  +16.04  474 |  Wisconsin
1263  Mahli Abdouch             =  +0.52      261  |   +0.73  956 |   -0.21 1773 |   -3.07 1735 |  South Dakota St.
1264  Sophie Sene               =  +0.52      177  |   -0.02 1572 |   +0.54 1060 |  +11.69  637 |  Colorado St.
1265  Natalie Ramsey            =  +0.52      124  |   +0.12 1433 |   +0.40 1185 |   +5.88 1011 |  South Dakota
1266  Mary Amoateng             =  +0.51      451  |   +0.38 1209 |   +0.14 1457 |   +4.41 1126 |  George Mason
1267  Reagan Wilson             =  +0.51      171  |   +0.69  990 |   -0.17 1742 |   +2.76 1261 |  Toledo
1268  Vera Söderblom            =  +0.51      193  |   +0.11 1445 |   +0.40 1181 |   +2.20 1298 |  USC Upstate
1269  Anjanae Richardson        =  +0.51      316  |   +0.97  795 |   -0.46 2046 |   +2.93 1245 |  Memphis
1270  Ofir Parpara              =  +0.51      121  |   +0.18 1392 |   +0.33 1250 |   -2.25 1665 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Layla-J Cameron           =  +0.51      124  |   +0.35 1234 |   +0.16 1436 |   -4.10 1828 |  Central Ark.
1272  Chloe Emanga              =  +0.51      106  |   -1.02 2467 |   +1.53  387 |  +10.79  676 |  FIU
1273  Keiara Gregory            =  +0.51      112  |   -0.66 2163 |   +1.17  582 |   +3.78 1181 |  Bethune-Cookman
1274  Greta Ramon               =  +0.50      167  |   -0.33 1855 |   +0.84  801 |   -2.91 1725 |  North Ala.
1275  Maeva GAUFFRENET          =  +0.50      174  |   +0.28 1290 |   +0.22 1372 |   +1.81 1331 |  Idaho St.
1276  Haeli Tart                =  +0.50      126  |   -0.54 2051 |   +1.04  662 |   +6.65  952 |  Southern Ill.
1277  Grace Hintz               =  +0.50      258  |   +1.36  598 |   -0.86 2427 |   +0.17 1461 |  Weber St.
1278  Gabby Mundy               =  +0.49      180  |   +0.49 1130 |   -0.00 1581 |   -0.67 1525 |  Wofford
1279  Caitlin Frost             =  +0.48      217  |   +0.26 1310 |   +0.22 1366 |   +5.28 1053 |  Stony Brook
1280  Amina Gray                =  +0.48      406  |   -0.21 1732 |   +0.69  922 |   +0.62 1422 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Marta Forsline            =  +0.48      300  |   +0.45 1156 |   +0.03 1546 |   -0.48 1510 |  UC Davis
1282  Kaitlyn Duhon             =  +0.48      245  |   +0.74  951 |   -0.26 1839 |   +7.39  897 |  Auburn
1283  Amiyah Reynolds           =  +0.48      168  |   +0.24 1331 |   +0.24 1350 |   -1.04 1561 |  UT Arlington
1284  Jordin Richardson         =  +0.48      151  |   -0.32 1843 |   +0.80  837 |   -4.50 1860 |  Radford
1285  Jacklynn Hosier           =  +0.48      327  |   +1.27  636 |   -0.79 2356 |   +2.69 1266 |  Vermont
1286  Chikae Desdunes           =  +0.48      172  |   -0.79 2278 |   +1.27  520 |  +14.16  548 |  Rutgers
1287  Emilie Bessell            =  +0.47      271  |   +0.23 1346 |   +0.25 1343 |   +4.58 1108 |  Davidson
1288  Shakara McCline           =  +0.47      224  |   -0.27 1785 |   +0.74  882 |   +7.25  904 |  Southern Ill.
1289  Raina McGowens            =  +0.46      318  |   +0.02 1543 |   +0.45 1137 |   +8.88  797 |  Furman
1290  Aubrey Hishaw             =  +0.46      218  |   -0.81 2288 |   +1.27  522 |   -7.06 2068 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Molly Ladwig              =  +0.46      229  |   -0.52 2038 |   +0.98  703 |   +9.42  763 |  Arizona
1292  Breauna Ware              =  +0.46      360  |   +0.30 1276 |   +0.16 1437 |   +3.84 1173 |  Wake Forest
1293  Kayla Greyvensteyn        =  +0.46       97  |   +0.97  796 |   -0.51 2093 |   -4.15 1831 |  American
1294  Tahira Muhammad           =  +0.45      183  |   +0.55 1084 |   -0.09 1660 |   +0.79 1412 |  Dartmouth
1295  Ava Persichetti           =  +0.45      351  |   +1.29  627 |   -0.84 2408 |  +10.60  684 |  Richmond
1296  Abby Tuttle               =  +0.45      262  |   +0.59 1055 |   -0.15 1715 |  -13.76 2499 |  UNI
1297  Damara Allen              =  +0.44      218  |   -0.22 1744 |   +0.67  942 |   -2.98 1729 |  UTSA
1298  Eva Levingston            =  +0.44      188  |   +0.69  984 |   -0.25 1829 |   -3.61 1781 |  Robert Morris
1299  Ruke Ogbevire             =  +0.44      111  |   +0.26 1313 |   +0.18 1412 |   -1.52 1603 |  Sam Houston
1300  Jayci Rath                =  +0.44      196  |   -0.25 1770 |   +0.69  919 |   +3.30 1215 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Cate MacDonald            =  +0.44      334  |   +0.81  900 |   -0.37 1958 |   -1.78 1627 |  Dartmouth
1302  Ada Toribio               =  +0.44      381  |   +0.42 1172 |   +0.02 1562 |   +6.58  956 |  VCU
1303  Mauriana Hashemian-Orr    =  +0.43      107  |   -0.34 1873 |   +0.78  859 |   +8.82  801 |  UC Santa Barbara
1304  Kamryn Doty               =  +0.43      277  |   -0.70 2203 |   +1.14  601 |   +2.42 1283 |  Elon
1305  Sadie Sin                 =  +0.43      272  |   +1.26  643 |   -0.83 2395 |   +4.56 1110 |  UC San Diego
1306  Rayna Williams            =  +0.43      206  |   -1.79 2893 |   +2.22  170 |   -7.93 2140 |  A&M-Corpus Christi
1307  Tristen Taylor            =  +0.43      288  |   +0.45 1157 |   -0.02 1599 |   +2.95 1242 |  Temple
1308  Layla Hays                =  +0.43       96  |   -0.49 2004 |   +0.92  757 |  +20.37  342 |  Iowa
1309  Morgan Maldonado          =  +0.43      260  |   +0.99  782 |   -0.57 2147 |   +2.62 1274 |  Boise St.
1310  Julia Leach               =  +0.43      231  |   -0.67 2170 |   +1.09  629 |   +2.03 1308 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Brooke Fatupaito          =  +0.43       96  |   -0.72 2220 |   +1.15  593 |   -0.24 1490 |  Montana St.
1312  Quinn Boettinger          =  +0.42      192  |   +0.09 1462 |   +0.33 1255 |   -3.55 1776 |  Navy
1313  Isabella Wesley           =  +0.42      266  |   +0.56 1071 |   -0.14 1706 |   -0.90 1550 |  Brown
1314  Karissa Antoine           =  +0.42      240  |   +0.19 1378 |   +0.23 1361 |   +5.16 1059 |  Siena
1315  Shorna Preston            =  +0.42      115  |   -1.16 2555 |   +1.58  373 |   +5.98 1003 |  FIU
1316  Kayla Jones               =  +0.42      287  |   +0.39 1198 |   +0.03 1548 |   +6.29  980 |  LMU (CA)
1317  Mary Carter               =  +0.42      393  |   +0.75  942 |   -0.33 1921 |   +4.88 1084 |  Wake Forest
1318  Alexis Leyva              =  +0.41      320  |   -0.60 2112 |   +1.01  683 |   -0.02 1475 |  Wichita St.
1319  Diamond Watters           =  +0.41      134  |   +0.78  924 |   -0.37 1959 |   -0.66 1524 |  Towson
1320  Jacei Denley              =  +0.41      286  |   -0.66 2159 |   +1.07  644 |   -2.14 1656 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Alexandra Eschmeyer       =  +0.41      362  |   +0.10 1457 |   +0.31 1281 |   -5.65 1957 |  Stanford
1322  Jada Kennedy              =  +0.41      154  |   +1.25  646 |   -0.84 2409 |   +8.31  825 |  Portland
1323  Amya Moody                =  +0.41       99  |   +0.28 1287 |   +0.12 1473 |   -1.64 1620 |  CSUN
1324  Dominique Nesland         =  +0.41      257  |   +1.64  473 |   -1.23 2693 |   -5.14 1915 |  Montana
1325  Atlee Vanesko             =  +0.41      126  |   +0.57 1067 |   -0.16 1729 |  +21.46  309 |  Ohio St.
1326  Marisa Chapman            =  +0.41      292  |   -0.97 2408 |   +1.38  458 |   +4.17 1145 |  Yale
1327  Meghan Gentile            =  +0.40      290  |   +0.59 1052 |   -0.19 1761 |   +2.70 1265 |  West Ga.
1328  Khloe Ford                =  +0.40      320  |   +1.38  587 |   -0.98 2517 |   +6.35  973 |  Missouri
1329  Addy Horsley              =  +0.40      199  |   +0.56 1073 |   -0.16 1731 |   -4.26 1840 |  Utah St.
1330  Dakota Nap                =  +0.40      209  |   -0.37 1907 |   +0.77  867 |   +0.97 1400 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Cora Horvath              =  +0.40      297  |   +0.40 1183 |   -0.01 1589 |   -1.68 1622 |  East Texas A&M
1332  Ariana Meriedy            =  +0.40      157  |   +0.21 1358 |   +0.19 1404 |   +1.78 1335 |  Temple
1333  Chaney Spencer            =  +0.40      204  |   +0.25 1328 |   +0.15 1448 |  +10.21  708 |  Texas A&M
1334  Ines Zounia               =  +0.40      123  |   +0.69  988 |   -0.29 1878 |   +3.24 1219 |  Grand Canyon
1335  Brooke Winchester         =  +0.39      195  |   +0.17 1399 |   +0.22 1368 |   -3.15 1739 |  North Florida
1336  Stella Mavuanga           =  +0.38      157  |   +0.41 1179 |   -0.03 1610 |   +3.85 1172 |  Xavier
1337  Abigail Casper            =  +0.38      177  |   +0.12 1436 |   +0.27 1317 |   -1.86 1630 |  Holy Cross
1338  Kylie Diaz                =  +0.38      207  |   -0.27 1788 |   +0.66  954 |   +0.25 1453 |  UMass Lowell
1339  Abbey Vallance            =  +0.38      178  |   -1.52 2760 |   +1.90  263 |   +1.04 1393 |  St. Thomas (MN)
1340  Amani Jenkins             =  +0.38       97  |   -0.36 1898 |   +0.74  884 |  +21.14  315 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Brooke Suttle             =  +0.38      339  |   +0.94  823 |   -0.56 2139 |   +4.95 1080 |  Penn
1342  Luna Ueda                 =  +0.38      356  |   -0.23 1748 |   +0.60  993 |   +2.20 1299 |  Eastern Ky.
1343  Zhen Craft                =  +0.37      147  |   +0.14 1414 |   +0.23 1357 |  +21.61  306 |  Tennessee
1344  Camryn Collins            =  +0.37      250  |   +0.53 1099 |   -0.16 1723 |   +0.48 1434 |  Northeastern
1345  Reagan Bender             =  +0.37      124  |   +0.23 1345 |   +0.14 1456 |  +20.56  338 |  Louisville
1346  Madison Lepley            =  +0.37      143  |   -0.32 1840 |   +0.69  921 |   -1.00 1559 |  Purdue Fort Wayne
1347  Taia McMechan             =  +0.36      198  |   +0.10 1451 |   +0.26 1329 |   -1.55 1608 |  Sacred Heart
1348  Zy Thompson               =  +0.36      191  |   +0.11 1443 |   +0.25 1338 |   +1.22 1377 |  McNeese
1349  Reagan Jackson            =  +0.36      211  |   -0.24 1758 |   +0.60  999 |   +6.53  960 |  Cincinnati
1350  Charish Thompson          =  +0.36      220  |   -0.81 2294 |   +1.18  580 |   +1.75 1337 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jade Rucker               =  +0.36      192  |   -0.88 2346 |   +1.24  535 |   +7.97  853 |  Austin Peay
1352  Ashley Chea               =  +0.36      382  |   +1.72  442 |   -1.36 2760 |   +4.50 1116 |  Princeton
1353  Eleecia Carter            =  +0.36      254  |   +0.91  840 |   -0.55 2131 |   +3.62 1196 |  UAB
1354  Morgan Trigueiro          =  +0.35      173  |   -0.14 1664 |   +0.49 1099 |   +2.50 1280 |  Southern Utah
1355  Zoe Stewart               =  +0.35      444  |   +0.47 1143 |   -0.11 1683 |   -2.17 1659 |  Howard
1356  Sahnya Jah                =  +0.35      193  |   -0.24 1760 |   +0.59 1006 |   +4.42 1124 |  Cincinnati
1357  Ella Ryan                 =  +0.35      144  |   -0.34 1868 |   +0.69  918 |  +18.52  397 |  Arizona St.
1358  Simone Pelish             =  +0.35      216  |   +0.99  783 |   -0.64 2229 |   +0.36 1446 |  Villanova
1359  Tanyuel Welch             =  +0.34      282  |   +1.45  547 |   -1.11 2602 |   +5.92 1010 |  Missouri
1360  Cortney Howell            =  +0.34      173  |   -0.06 1605 |   +0.40 1182 |   -3.37 1755 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Blayke Brackens           =  +0.34      180  |   -0.85 2320 |   +1.19  571 |   -1.22 1575 |  East Texas A&M
1362  Emerie Bohanon            =  +0.34      122  |   +0.56 1069 |   -0.22 1796 |   +0.17 1460 |  Central Ark.
1363  Ava Card                  =  +0.34      210  |   +0.21 1364 |   +0.13 1462 |   +9.51  755 |  Chattanooga
1364  Avery Mier                =  +0.34      108  |   -0.71 2205 |   +1.05  653 |   -2.50 1681 |  Central Ark.
1365  Timberlynn Yeast          =  +0.33      103  |   +0.69  989 |   -0.35 1937 |   +2.31 1289 |  Robert Morris
1366  Jami Hill                 =  +0.33      189  |   +1.03  755 |   -0.70 2278 |  +18.88  383 |  Pittsburgh
1367  NaTallia Urlacher         =  +0.33      227  |   -0.49 2010 |   +0.82  814 |   -9.09 2216 |  Saint Mary's (CA)
1368  Emma Zuniga               =  +0.33      250  |   +1.47  538 |   -1.14 2620 |  -11.38 2370 |  Portland St.
1369  Ilse de Vries             =  +0.33      162  |   +0.10 1460 |   +0.23 1359 |   -2.86 1719 |  Stanford
1370  Hanna Medina Kajevic      =  +0.33      167  |   -1.25 2612 |   +1.58  372 |   +5.60 1036 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Lexi Carlsen              =  +0.33      258  |   +1.10  711 |   -0.78 2340 |   -1.44 1596 |  Drake
1372  Macie Taylor              =  +0.32      367  |   +1.00  776 |   -0.67 2262 |   +1.24 1373 |  Cleveland St.
1373  Avery Watkins             =  +0.32      117  |   -0.23 1752 |   +0.55 1053 |  +14.31  540 |  Pittsburgh
1374  Savannah Scott            =  +0.32      118  |   +0.59 1056 |   -0.27 1851 |   +9.21  775 |  Auburn
1375  Juliana Rodger            =  +0.31      199  |   +1.27  634 |   -0.96 2498 |   -2.81 1710 |  Morehead St.
1376  Avery Waddington          =  +0.31      282  |   +0.76  936 |   -0.45 2038 |   -6.53 2034 |  Montana
1377  Diann Jackson             =  +0.31      198  |   +0.47 1139 |   -0.16 1725 |   -5.69 1960 |  Buffalo
1378  Anna Wypych               =  +0.31      127  |   +0.28 1286 |   +0.03 1551 |  +19.40  365 |  Michigan St.
1379  Brooke Nichelson          =  +0.31      156  |   +0.20 1376 |   +0.11 1480 |   +3.79 1178 |  Eastern Ky.
1380  Emma Blair                =  +0.31      188  |   -0.16 1684 |   +0.47 1117 |   +1.20 1382 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jailynn Brill             =  +0.31      278  |   -0.16 1697 |   +0.48 1114 |   -2.04 1653 |  East Texas A&M
1382  Mia James                 =  +0.31      232  |   -0.02 1573 |   +0.33 1254 |   -3.98 1809 |  Col. of Charleston
1383  Beautiful Waheed          =  +0.31      221  |   -0.70 2195 |   +1.00  687 |   +8.75  802 |  Arkansas
1384  Quinn Eubank              =  +0.31      341  |   +0.04 1516 |   +0.26 1319 |   -8.05 2152 |  Belmont
1385  Elisha Dykstra            =  +0.31      131  |   -0.41 1949 |   +0.72  897 |   -7.68 2119 |  Lindenwood
1386  Madison Eddings           =  +0.30      170  |   -0.25 1768 |   +0.55 1047 |  -10.42 2304 |  Jackson St.
1387  Jaidyn Gunter             =  +0.30      138  |   -0.41 1951 |   +0.71  899 |   +7.08  916 |  Cincinnati
1388  Jorey Buwalda             =  +0.30      158  |   +0.58 1060 |   -0.28 1868 |   +0.52 1430 |  Green Bay
1389  Josie Gilvin              =  +0.30      263  |   +0.18 1388 |   +0.12 1476 |   -1.58 1612 |  Western Ky.
1390  Cora Olsen                =  +0.30      214  |   -1.01 2452 |   +1.31  498 |   -4.68 1877 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Alanna Benoit             =  +0.30      159  |   -0.36 1895 |   +0.65  955 |   -5.88 1972 |  Quinnipiac
1392  Nayli Padilla             =  +0.30      260  |   +0.06 1499 |   +0.24 1351 |   +2.26 1295 |  San Diego St.
1393  Yanniah Boyd              =  +0.30      379  |   +1.03  759 |   -0.73 2309 |   -1.95 1643 |  Binghamton
1394  Brecken Snotherly         =  +0.29      421  |   +0.68  994 |   -0.39 1971 |   +5.74 1026 |  High Point
1395  Justice Tramble           =  +0.29      212  |   +1.10  707 |   -0.81 2384 |   +1.20 1380 |  Northeastern
1396  Izzy Adams                =  +0.29      286  |   +0.24 1332 |   +0.05 1528 |   +7.47  889 |  Bryant
1397  Anisa Akinola             =  +0.29      237  |   -1.39 2681 |   +1.68  332 |   -2.60 1689 |  Queens (NC)
1398  Jalayah Ingram            =  +0.29      181  |   +1.29  628 |   -1.00 2527 |   +9.74  740 |  Texas Tech
1399  Makayla Jackson           =  +0.29      387  |   -0.64 2149 |   +0.93  752 |   -1.59 1613 |  Detroit Mercy
1400  Emma Pique                =  +0.29      112  |   -0.88 2342 |   +1.16  587 |  +16.23  467 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Tannika Leger-Walker      =  +0.29       99  |   -0.20 1730 |   +0.49 1097 |   -8.51 2188 |  Omaha
1402  Daisia Mitchell           =  +0.28      268  |   -1.45 2708 |   +1.73  311 |   -2.22 1662 |  App State
1403  Nataliyah Gray            =  +0.28      192  |   -0.55 2065 |   +0.84  804 |  +14.95  513 |  Tulane
1404  Dorja Zaja                =  +0.28      131  |   -0.21 1736 |   +0.49 1098 |  +12.14  620 |  Wisconsin
1405  Alisha Murray             =  +0.28      190  |   -0.98 2417 |   +1.26  527 |  -13.96 2509 |  Alabama A&M
1406  Allie Daniels             =  +0.28      230  |   +1.72  438 |   -1.44 2798 |  -12.30 2422 |  Wright St.
1407  Whitney Stafford          =  +0.28      318  |   +0.35 1229 |   -0.08 1648 |  -10.09 2283 |  Kent St.
1408  Spela Brecelj             =  +0.27      310  |   +0.29 1281 |   -0.02 1600 |   +6.08  995 |  California Baptist
1409  Kaylah Thornton           =  +0.27      205  |   -0.29 1804 |   +0.56 1042 |   -9.67 2257 |  Akron
1410  Kassidy Thompson          =  +0.27      244  |   -0.54 2056 |   +0.81  828 |   +4.86 1086 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Shelby Bowman             =  +0.27      212  |   +0.08 1472 |   +0.19 1402 |   -5.61 1951 |  Western Ill.
1412  Sienna Wolfe              =  +0.27      179  |   +0.74  952 |   -0.47 2052 |   -5.15 1916 |  Wofford
1413  Myka Perry                =  +0.27      297  |   -0.17 1708 |   +0.44 1148 |   -3.87 1805 |  SFA
1414  Dionne Madjo              =  +0.27      211  |   +0.31 1267 |   -0.04 1626 |   +4.72 1097 |  San Diego St.
1415  Alex Couch                =  +0.27       95  |   +0.91  837 |   -0.64 2228 |   -1.25 1577 |  Drake
1416  Caia Rose                 =  +0.26      200  |   -0.18 1716 |   +0.45 1139 |  +14.85  515 |  Wisconsin
1417  Mary-Kate Tshibuabua      =  +0.26      281  |   +1.05  737 |   -0.79 2357 |   +4.13 1148 |  George Mason
1418  Shay Shippen              =  +0.26      206  |   +0.70  981 |   -0.44 2022 |   -5.62 1953 |  Montana
1419  Carrington Jones          =  +0.26      291  |   +0.39 1192 |   -0.13 1698 |  -14.97 2568 |  Southeast Mo. St.
1420  Alden Yergey              =  +0.26      179  |   +0.65 1013 |   -0.40 1980 |   +6.91  941 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kyndall Hunter            =  +0.26      414  |   +0.80  909 |   -0.54 2120 |   +6.96  936 |  Purdue
1422  Morgan Sieper             =  +0.26      320  |   +0.07 1488 |   +0.19 1401 |   -2.00 1648 |  Tennessee Tech
1423  Ariella Henigan           =  +0.25      374  |   -0.49 2006 |   +0.74  886 |   -3.40 1758 |  Howard
1424  Vienna Murray             =  +0.25      107  |   +0.49 1131 |   -0.24 1821 |  +23.21  258 |  Oklahoma
1425  Bailey Flavell            =  +0.25      305  |   +0.14 1420 |   +0.11 1487 |   -5.35 1934 |  Hawaii
1426  Emani Bennett             =  +0.24      400  |   +1.30  624 |   -1.06 2576 |   -8.18 2162 |  Kansas City
1427  Madison Huhn              =  +0.24      116  |   +0.60 1047 |   -0.36 1949 |  -12.60 2438 |  UTRGV
1428  Mari Milton               =  +0.24      388  |   +0.17 1400 |   +0.07 1514 |   +0.14 1463 |  Wichita St.
1429  Maggie Cavanaugh          =  +0.24      408  |   -0.51 2034 |   +0.75  876 |   +3.95 1162 |  New Hampshire
1430  Anna Kunzwiler            =  +0.23      226  |   -0.35 1886 |   +0.58 1015 |   -1.56 1609 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Aurelie Vanderstraeten    =  +0.23      201  |   -0.15 1679 |   +0.38 1196 |   -2.70 1699 |  Bowling Green
1432  Francesca Baldassarre     =  +0.23      109  |   +0.06 1500 |   +0.17 1423 |  +21.64  301 |  Virginia Tech
1433  Jordan Ode                =  +0.23      362  |   +1.10  712 |   -0.87 2430 |   -0.56 1514 |  Georgia Tech
1434  Mariah Cross              =  +0.23      200  |   +0.46 1147 |   -0.24 1810 |   +1.20 1379 |  Temple
1435  Caroline Lyles            =  +0.22      256  |   -0.49 2012 |   +0.72  898 |   -4.56 1865 |  Tarleton St.
1436  Amaya Redd                =  +0.22      232  |   -0.93 2376 |   +1.15  589 |   +1.90 1318 |  Tennessee Tech
1437  Kamille Brown             =  +0.22      269  |   +0.92  831 |   -0.70 2274 |   -1.64 1619 |  Western Ky.
1438  Bella Hasan               =  +0.22      192  |   +0.64 1019 |   -0.43 2014 |   -0.10 1480 |  Southern Utah
1439  Emma Deste                =  +0.21      123  |   -0.61 2119 |   +0.82  815 |  -11.62 2389 |  North Ala.
1440  Olivia Rodrigues          =  +0.21      254  |   -0.26 1776 |   +0.48 1113 |   -4.11 1829 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Aili Tanke                =  +0.21      354  |   -0.42 1958 |   +0.63  973 |   -7.30 2086 |  Nevada
1442  Komari Booker             =  +0.21       96  |   +0.74  950 |   -0.53 2108 |   +0.28 1450 |  NIU
1443  Maja Rohkohl              =  +0.21      165  |   +0.34 1247 |   -0.13 1693 |   +7.49  885 |  Duquesne
1444  Megan Hollingsworth       =  +0.20      329  |   -0.60 2107 |   +0.80  838 |   +4.20 1143 |  Boston College
1445  Ally Timm                 =  +0.20      423  |   +0.71  974 |   -0.50 2086 |   +4.54 1111 |  DePaul
1446  Gabby Wilke               =  +0.20      188  |   -0.50 2018 |   +0.70  915 |   -5.02 1903 |  Loyola Chicago
1447  Rayne Wright              =  +0.20      197  |   +1.67  457 |   -1.47 2818 |   +9.13  778 |  Richmond
1448  Rosalie Esser             =  +0.20      138  |   +0.09 1465 |   +0.11 1490 |   +4.45 1121 |  San Diego
1449  Aliyah Duval              =  +0.20      182  |   +0.11 1449 |   +0.09 1503 |  -10.62 2317 |  Oral Roberts
1450  Olivia Ostoni             =  +0.20      203  |   -0.35 1894 |   +0.55 1051 |   -4.26 1841 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Makena Christian          =  +0.20      157  |   +0.31 1269 |   -0.11 1679 |  +18.82  388 |  Minnesota
1452  Zoli Khalil               =  +0.20      217  |   -0.07 1614 |   +0.26 1322 |   -3.76 1795 |  Towson
1453  Isabel Joao               =  +0.20      321  |   -0.95 2392 |   +1.15  592 |   +1.35 1363 |  UTEP
1454  Georgi Buzzetti           =  +0.19      122  |   +0.50 1118 |   -0.31 1897 |   -3.59 1779 |  North Florida
1455  Olivia Kulyk              =  +0.19      220  |   -0.82 2299 |   +1.02  678 |   +3.94 1164 |  Fordham
1456  Taryn Campbell            =  +0.19      275  |   +0.68  993 |   -0.49 2072 |   -8.29 2172 |  Central Conn. St.
1457  D'Myjah Bolds             =  +0.19      362  |   +1.76  430 |   -1.57 2859 |   +3.21 1222 |  Saint Louis
1458  Peris Smith               =  +0.19      162  |   -0.16 1681 |   +0.35 1235 |   -8.76 2200 |  Campbell
1459  Yana Karamfilova          =  +0.19      176  |   -0.02 1571 |   +0.21 1384 |   -5.65 1956 |  Pacific
1460  Lily Graves               =  +0.18      141  |   -0.60 2110 |   +0.78  855 |   -9.08 2214 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Aleah Snead               =  +0.18      233  |   +0.29 1282 |   -0.11 1680 |   -5.20 1919 |  Saint Joseph's
1462  Addison Rhodes            =  +0.18      240  |   +0.28 1294 |   -0.10 1665 |   +5.75 1025 |  Fairfield
1463  Adora Nwude               =  +0.18      222  |   -0.23 1747 |   +0.41 1178 |   +4.53 1113 |  Wake Forest
1464  Carletta Bennett          =  +0.18      316  |   +0.48 1134 |   -0.30 1889 |   -1.18 1570 |  Binghamton
1465  Mackenzie Wright-Rawls    =  +0.18      258  |   -0.74 2232 |   +0.92  759 |   +5.22 1055 |  NJIT
1466  Amiya Moses               =  +0.18      209  |   -0.35 1884 |   +0.52 1079 |   -5.74 1962 |  La Salle
1467  Rezia Castillo            =  +0.17      316  |   -0.64 2151 |   +0.82  823 |   -2.66 1693 |  East Texas A&M
1468  Kobi Barnes               =  +0.17      241  |   +1.45  544 |   -1.28 2720 |   +2.65 1271 |  West Ga.
1469  Joy Madison-Key           =  +0.17      285  |   -0.28 1801 |   +0.46 1128 |  +10.73  678 |  Louisiana Tech
1470  Maya Thompson             =  +0.17      159  |   +2.15  296 |   -1.97 3005 |   -3.50 1772 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Tiani Ellison             =  +0.17      171  |   +0.21 1366 |   -0.04 1617 |   -4.71 1879 |  Central Ark.
1472  Danni Scully              =  +0.17      144  |   +0.98  793 |   -0.81 2375 |   +0.50 1433 |  Ohio
1473  Bailey Tabeling           =  +0.17      254  |   +0.11 1438 |   +0.06 1526 |   -2.96 1727 |  Ohio
1474  Teagan Erickson           =  +0.17      121  |   +0.58 1065 |   -0.41 1997 |   -2.66 1695 |  Montana St.
1475  Noelle Anthon             =  +0.17       97  |   -0.17 1698 |   +0.33 1252 |  +11.01  668 |  Marquette
1476  Aliya McIver              =  +0.17      297  |   -0.33 1851 |   +0.50 1091 |   -1.14 1566 |  Rider
1477  Sienna Dauer              =  +0.16      196  |   -0.66 2158 |   +0.82  818 |   +7.60  880 |  UNCW
1478  Emma Zuccon               =  +0.16      184  |   +0.66 1006 |   -0.50 2082 |   -6.87 2060 |  UAlbany
1479  Lamiracle Lebon           =  +0.16      197  |   -0.05 1597 |   +0.21 1379 |   -4.03 1817 |  Pacific
1480  Zaniyah Williams          =  +0.16       97  |   -0.16 1691 |   +0.32 1270 |   +4.38 1128 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Johanna Flores            =  +0.16      182  |   -0.18 1713 |   +0.34 1246 |   -3.43 1763 |  Iona
1482  Kya Smith                 =  +0.16      297  |   -0.16 1695 |   +0.32 1268 |   +1.64 1345 |  Army West Point
1483  Alba Caballero            =  +0.15       95  |   -0.03 1578 |   +0.18 1406 |   +1.09 1388 |  Massachusetts
1484  Aniyah Riddell            =  +0.15      124  |   +0.67  996 |   -0.52 2099 |   +8.37  822 |  Idaho
1485  Delainey Miller           =  +0.15      270  |   +0.81  902 |   -0.65 2239 |   +0.45 1439 |  Santa Clara
1486  Brooklyn Hall             =  +0.15      275  |   +0.34 1244 |   -0.19 1754 |   +3.35 1211 |  Marquette
1487  Emma Lizotte              =  +0.15       97  |   -0.42 1959 |   +0.58 1023 |   -0.53 1513 |  Holy Cross
1488  Julianna Almeida          =  +0.15      312  |   +1.68  456 |   -1.53 2841 |   -5.12 1911 |  Navy
1489  Imani Daniel              =  +0.15      325  |   +0.22 1352 |   -0.07 1645 |   -1.88 1634 |  Louisiana
1490  Myriam Traore             =  +0.15      238  |   -0.46 1993 |   +0.61  988 |   -0.23 1489 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Aroa Mangas               =  +0.14      124  |   -0.36 1896 |   +0.50 1089 |   -9.29 2227 |  South Alabama
1492  Frances Ulysse            =  +0.14      222  |   +1.37  597 |   -1.22 2687 |   -1.97 1645 |  Delaware
1493  Lizzie Holder             =  +0.14      208  |   +0.23 1338 |   -0.09 1659 |   -6.60 2040 |  Navy
1494  Grace Sundback            =  +0.14      166  |   -0.21 1733 |   +0.35 1233 |   +4.41 1127 |  Siena
1495  Jim'Miyah Branton         =  +0.14      244  |   -0.45 1979 |   +0.59 1007 |   +5.85 1012 |  Austin Peay
1496  Evelyn McKnight           =  +0.14      255  |   +0.17 1396 |   -0.04 1618 |   -4.28 1842 |  Youngstown St.
1497  My'Asia Young             =  +0.13      226  |   -0.10 1641 |   +0.24 1353 |   +6.66  951 |  Western Caro.
1498  Caroline Dotsey           =  +0.13      274  |   -0.06 1611 |   +0.20 1397 |   +0.05 1469 |  Massachusetts
1499  Jayla Constant            =  +0.13      308  |   -0.02 1570 |   +0.15 1446 |   -3.41 1760 |  UNLV
1500  Zeryhia Aokuso            =  +0.13      232  |   +0.49 1126 |   -0.36 1950 |   +2.40 1284 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Hannah Robbins            =  +0.13      264  |   -0.06 1603 |   +0.19 1403 |   -0.52 1512 |  Weber St.
1502  Aliyah Green              =  +0.13      156  |   -0.42 1956 |   +0.55 1057 |   -8.65 2198 |  North Dakota
1503  Ritorya Tamilo            =  +0.13      265  |   -0.16 1682 |   +0.28 1304 |   -6.03 1984 |  Hawaii
1504  Taja Bennett              =  +0.13      145  |   +0.26 1311 |   -0.13 1699 |   +0.15 1462 |  SFA
1505  Julia Wilson              =  +0.12      114  |   +1.21  666 |   -1.09 2591 |   +4.58 1109 |  Gonzaga
1506  Teagan Mallegni           =  +0.12      299  |   +0.28 1296 |   -0.16 1722 |  +12.82  590 |  Wisconsin
1507  Nohealani Stores          =  +0.12      117  |   -0.86 2329 |   +0.98  704 |   +5.44 1045 |  UC Irvine
1508  Jahda Denis               =  +0.12      417  |   +1.45  548 |   -1.33 2751 |   +2.87 1251 |  Saint Louis
1509  Karsyn Norman             =  +0.11      376  |   +0.94  821 |   -0.83 2396 |   -6.72 2049 |  Ball St.
1510  Ciniya Moore              =  +0.11      287  |   +0.96  799 |   -0.85 2421 |   +4.35 1129 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Delaney White             =  +0.11      223  |   -0.73 2226 |   +0.84  800 |   +2.72 1263 |  UC Irvine
1512  Kimora Jenkins            =  +0.11      105  |   +0.18 1391 |   -0.07 1644 |   -2.91 1724 |  Mercer
1513  Miriam Diala              =  +0.11      108  |   +1.44  552 |   -1.34 2752 |   -1.86 1631 |  Toledo
1514  Kennedy Lee               =  +0.11      192  |   -0.57 2087 |   +0.68  934 |   +2.08 1305 |  San Diego St.
1515  Alana Rouser              =  +0.10      161  |   +0.12 1430 |   -0.03 1609 |   +0.28 1452 |  Charlotte
1516  Maayan Cohen              =  +0.10      235  |   +0.08 1469 |   +0.01 1566 |   +4.23 1140 |  Middle Tenn.
1517  D'Asia Thomas-Harris      =  +0.10      231  |   -0.33 1850 |   +0.42 1161 |   +9.77  738 |  Arkansas
1518  Taelar Felton             =  +0.10      155  |   -0.06 1610 |   +0.16 1439 |  -26.18 2996 |  Southern U.
1519  Sara Schmerbach           =  +0.09      160  |   +0.47 1145 |   -0.37 1961 |   -1.00 1558 |  Santa Clara
1520  Kyndal Graham             =  +0.09      189  |   +0.02 1537 |   +0.07 1515 |   +3.48 1205 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Alexandra Cummins         =  +0.09      263  |   +0.45 1151 |   -0.36 1947 |   +2.30 1290 |  UC San Diego
1522  Celeste Harper            =  +0.09      230  |   -0.04 1592 |   +0.13 1463 |   -3.74 1792 |  Manhattan
1523  Destiny Lewis             =  +0.09      101  |   -0.34 1877 |   +0.43 1158 |  -19.27 2763 |  Grambling
1524  Bailey Timmons            =  +0.08      278  |   -0.40 1938 |   +0.48 1107 |   -1.93 1639 |  Louisiana
1525  Maria Messling            =  +0.08      214  |   +0.03 1522 |   +0.05 1532 |   -4.80 1886 |  Western Ill.
1526  Abbie Boutilier           =  +0.08      245  |   -2.06 2991 |   +2.15  190 |  -13.97 2510 |  Eastern Ill.
1527  Katie Diao                =  +0.08      148  |   +0.39 1203 |   -0.30 1894 |   +3.66 1189 |  Yale
1528  Xai Whitfield             =  +0.08      271  |   +0.03 1529 |   +0.05 1529 |   -0.09 1478 |  Middle Tenn.
1529  Liv Collins               =  +0.08      112  |   +0.07 1480 |   +0.00 1576 |  -10.65 2319 |  Portland St.
1530  Ave Odegard               =  +0.08      142  |   +0.40 1187 |   -0.32 1913 |  -10.23 2294 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jorah Eppley              =  +0.08      274  |   +0.58 1063 |   -0.50 2085 |  -12.61 2439 |  Stetson
1532  Georgia Simonsen          =  +0.08      257  |   -0.77 2252 |   +0.84  799 |   -4.80 1885 |  Radford
1533  Sydney Bass               =  +0.08      230  |   -0.46 1983 |   +0.53 1070 |   -2.63 1692 |  Loyola Maryland
1534  Apostolia Zormpala        =  +0.07      120  |   +0.90  843 |   -0.83 2397 |   -3.51 1773 |  UTEP
1535  Marina Radocaj            =  +0.07      159  |   -0.50 2024 |   +0.57 1025 |   -4.69 1878 |  Pacific
1536  Maria Burliga             =  +0.07      290  |   -0.41 1947 |   +0.48 1112 |   +6.00 1001 |  San Francisco
1537  Mahogany Chandler-Roberts =  +0.07      460  |   +1.28  633 |   -1.21 2675 |   +7.55  881 |  UCF
1538  Ada Anamekwe              =  +0.07      233  |   -0.67 2174 |   +0.74  883 |   +0.54 1427 |  Mercer
1539  Markayla Holland          =  +0.07      376  |   -0.91 2363 |   +0.97  716 |   +1.35 1362 |  Ga. Southern
1540  Ariadna Termis            =  +0.06      294  |   +0.22 1348 |   -0.16 1726 |   -0.98 1557 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Kiara Croskey             =  +0.06      254  |   -1.23 2592 |   +1.29  512 |   +5.92 1009 |  Austin Peay
1542  Jasmine Nivar             =  +0.06      185  |   -0.37 1909 |   +0.43 1157 |   +8.39  821 |  Florida St.
1543  Kate Holmquist            =  +0.05      125  |   -0.79 2272 |   +0.84  798 |   -5.29 1928 |  Montana
1544  Sophia Mindermann         =  +0.05      285  |   +0.19 1379 |   -0.14 1709 |   -5.94 1976 |  Pacific
1545  Zuri Ransom               =  +0.05      240  |   -0.74 2230 |   +0.79  849 |   -1.40 1590 |  Western Mich.
1546  Tayla Barros              =  +0.05      212  |   -0.97 2403 |   +1.02  675 |   -6.40 2018 |  Troy
1547  Emilia Coleman            =  +0.05      265  |   -0.90 2361 |   +0.95  732 |   -5.84 1968 |  La Salle
1548  Julia Corsentino          =  +0.05      216  |   +0.31 1271 |   -0.26 1842 |   -3.48 1770 |  Marist
1549  Cloe Vecina               =  +0.05      352  |   +0.73  957 |   -0.68 2264 |   +3.98 1159 |  Yale
1550  Ella Brow                 =  +0.05      111  |   +0.97  797 |   -0.92 2465 |  +13.30  579 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Xiao Zhang                =  +0.05      183  |   +0.01 1550 |   +0.04 1539 |   +9.61  747 |  Iowa St.
1552  Olivia Downs              =  +0.05      281  |   -0.20 1728 |   +0.25 1342 |   +3.19 1224 |  South Dakota
1553  Jordan Thomas             =  +0.05      157  |   +0.32 1260 |   -0.27 1857 |  +12.16  617 |  Georgia
1554  Kayla Mount               =  +0.04      229  |   +0.86  865 |   -0.82 2391 |   +4.02 1157 |  Western Caro.
1555  Kailyn Gilbert            =  +0.04      428  |   -0.80 2279 |   +0.84  803 |   +6.02 1000 |  Texas A&M
1556  Desireck Nieves           =  +0.04      301  |   -0.40 1944 |   +0.45 1141 |  -12.81 2451 |  Stetson
1557  Kya Hurt                  =  +0.04      131  |   +0.67  999 |   -0.63 2213 |   +9.76  739 |  UCF
1558  Elli Porter               =  +0.04      103  |   -0.19 1719 |   +0.22 1365 |   -7.50 2098 |  Wofford
1559  Jada Gay                  =  +0.04      224  |   -0.54 2053 |   +0.58 1024 |   +6.34  975 |  Southern Miss.
1560  Jordan Jones              =  +0.03      145  |   -0.54 2059 |   +0.57 1028 |   +5.94 1006 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Stacy Chovino             =  +0.03      269  |   -0.15 1680 |   +0.18 1407 |   +6.43  969 |  New Mexico St.
1562  Lili Harrison             =  +0.03      125  |   -0.63 2139 |   +0.66  953 |   -0.34 1499 |  Wichita St.
1563  Jala Wilson               =  +0.03      244  |   -0.58 2090 |   +0.60  992 |   +0.69 1418 |  Mercer
1564  Jaety Mandaquit           =  +0.03      153  |   -0.23 1756 |   +0.26 1326 |   +3.70 1187 |  Sacramento St.
1565  Isla Juffermans           =  +0.03      234  |   -0.13 1661 |   +0.16 1440 |   -4.63 1872 |  Col. of Charleston
1566  Claudia Clement Marsan    =  +0.02      115  |   +0.64 1022 |   -0.62 2198 |   -1.80 1629 |  Marist
1567  Olivia Brown              =  +0.02      278  |   +0.66 1005 |   -0.64 2225 |  -13.65 2493 |  Wright St.
1568  Anna Habra                =  +0.02      289  |   -0.86 2327 |   +0.88  778 |   -9.30 2229 |  Eastern Mich.
1569  Emily Bratton             =  +0.02      252  |   +0.36 1221 |   -0.35 1930 |   +2.91 1246 |  Marshall
1570  Chelsy Singleton          =  +0.02      185  |   -0.40 1939 |   +0.41 1168 |   -7.63 2113 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Marta Moscarella          =  +0.02      161  |   +0.77  929 |   -0.76 2323 |   +3.72 1186 |  Xavier
1572  Maren Schmotzer           =  +0.02      179  |   -0.78 2267 |   +0.80  841 |  -11.30 2367 |  UNI
1573  Claudia Lazaro            =  +0.01      235  |   -0.33 1857 |   +0.35 1230 |   -5.24 1925 |  New Haven
1574  Izzy Pugh                 =  +0.01      251  |   +0.63 1027 |   -0.62 2202 |   -4.51 1861 |  Milwaukee
1575  Brianna Hill              =  +0.01      186  |   -0.71 2213 |   +0.73  893 |  -19.79 2787 |  Chicago St.
1576  Denza Allen               =  +0.01      235  |   +0.22 1350 |   -0.21 1783 |   -7.44 2094 |  Valparaiso
1577  Ava Zediker               =  +0.01      371  |   +0.89  853 |   -0.87 2436 |   -2.24 1663 |  Creighton
1578  Justine Mouyokolo         =  +0.01      148  |   +0.11 1437 |   -0.11 1674 |   +7.08  917 |  New Mexico St.
1579  Clearia Peterson          =  +0.01      153  |   -0.94 2383 |   +0.95  738 |   +5.67 1032 |  Austin Peay
1580  Kenley McCarn             =  +0.00      366  |   +0.36 1227 |   -0.35 1935 |   -9.35 2233 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Mariah Sain               =  +0.00      287  |   -0.59 2101 |   +0.59 1003 |   +0.94 1402 |  Charlotte
1582  Chloe Oliver              =  +0.00      304  |   +0.98  792 |   -0.98 2518 |   -0.32 1495 |  Cleveland St.
1583  Geren Hawthorne           =  -0.00      107  |   -0.38 1921 |   +0.38 1198 |   -9.50 2244 |  Jacksonville
1584  Joniyah Bland-Fitzpatrick =  -0.00      274  |   +0.54 1091 |   -0.55 2127 |   -1.34 1581 |  Bowling Green
1585  Karina Gordon             =  -0.01      247  |   +0.52 1106 |   -0.52 2101 |   -2.77 1707 |  FGCU
1586  Sophia Loden              =  -0.01      223  |   +0.63 1029 |   -0.64 2224 |  -11.68 2393 |  Southern Ind.
1587  Taliah Cornish            =  -0.01      105  |   +0.04 1519 |   -0.04 1624 |   +1.43 1356 |  Charlotte
1588  Liz Freihofer             =  -0.01      397  |   -0.40 1935 |   +0.38 1191 |   +1.35 1361 |  Eastern Ky.
1589  Roge'Ne' Hillard          =  -0.01      121  |   -0.78 2264 |   +0.76  868 |   -7.99 2145 |  ULM
1590  Dayana Mendes             =  -0.02      172  |   +0.18 1393 |   -0.19 1765 |  +14.17  546 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Isabella Casey            =  -0.02      217  |   +1.05  745 |   -1.07 2580 |   +0.75 1413 |  Bucknell
1592  Paula Tirado              =  -0.02      101  |   -0.38 1915 |   +0.36 1217 |   +6.36  972 |  San Francisco
1593  Karolina Padilla          =  -0.02      199  |   -1.39 2685 |   +1.37  462 |  -10.60 2315 |  Denver
1594  Oralye Kiefer             =  -0.02      267  |   -0.10 1639 |   +0.08 1511 |   -4.94 1898 |  Sacred Heart
1595  Mari Miller               =  -0.02       97  |   -0.46 1991 |   +0.44 1145 |   +3.63 1195 |  UAB
1596  Jasmynne Gibson           =  -0.02      227  |   +0.32 1264 |   -0.34 1924 |   +9.02  783 |  UCF
1597  Mary Copple               =  -0.03      113  |   -1.33 2649 |   +1.30  503 |   -6.68 2046 |  Canisius
1598  Aryelle Stevens           =  -0.03      214  |   +0.59 1054 |   -0.62 2203 |  -11.49 2382 |  Georgia St.
1599  N'na Konate               =  -0.03      158  |   -0.01 1566 |   -0.02 1597 |   +2.20 1300 |  George Washington
1600  Rylee Bess                =  -0.03      326  |   -1.31 2643 |   +1.28  513 |   +4.85 1087 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Tina Njike                =  -0.03      293  |   -0.49 2013 |   +0.46 1125 |   +3.65 1191 |  Penn
1602  Savannah White            =  -0.03      281  |   -0.30 1816 |   +0.26 1324 |  -13.74 2497 |  Penn St.
1603  Mia Hammonds              =  -0.04      270  |   -0.62 2128 |   +0.58 1012 |   -5.36 1935 |  UTSA
1604  Morgan Borgstadt          =  -0.04      258  |   -1.82 2912 |   +1.78  296 |   -2.98 1730 |  UIW
1605  SaBreya Monsanto          =  -0.04      155  |   -1.15 2548 |   +1.10  622 |   -0.40 1506 |  ETSU
1606  Taylor Rietveld           =  -0.04      117  |   +0.10 1454 |   -0.14 1712 |   -1.93 1637 |  North Texas
1607  Justice Zimmerman         =  -0.04      128  |   -0.72 2219 |   +0.68  928 |   +6.11  993 |  Western Caro.
1608  Nyla McFadden             =  -0.05      212  |   +0.06 1503 |   -0.10 1669 |   +7.62  875 |  UCF
1609  Kennedy Hall              =  -0.05      124  |   +0.16 1401 |   -0.21 1787 |   -3.71 1787 |  Hampton
1610  Madilyn Dogs              =  -0.05      271  |   -1.07 2500 |   +1.02  672 |   +3.39 1208 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Jamila Ray                =  -0.05      170  |   -0.02 1574 |   -0.03 1613 |   -3.83 1800 |  Western Ky.
1612  Abby Jegede               =  -0.05      228  |   -0.89 2352 |   +0.84  802 |   -3.43 1762 |  Col. of Charleston
1613  Kayla Cleaveland          =  -0.05      384  |   -0.54 2055 |   +0.48 1104 |   +1.03 1395 |  Ga. Southern
1614  Aidan Langley             =  -0.06      226  |   -0.19 1718 |   +0.13 1467 |   -3.40 1757 |  Loyola Maryland
1615  Aubrie Kierscht           =  -0.06      198  |   -0.49 2015 |   +0.43 1154 |   +2.80 1257 |  USC Upstate
1616  Izzy McPherson            =  -0.06      339  |   -0.98 2413 |   +0.92  758 |   +6.63  953 |  Chattanooga
1617  Yirsy Quéliz              =  -0.06      271  |   -0.67 2173 |   +0.61  987 |   -0.77 1535 |  Northeastern
1618  Mary Gibbons              =  -0.07      278  |   -0.23 1754 |   +0.17 1428 |   -6.40 2017 |  Navy
1619  Nevaeh Lucious            =  -0.07      197  |   -0.90 2356 |   +0.83  809 |   +3.19 1223 |  Missouri St.
1620  Deja Evans                =  -0.07      241  |   +0.18 1389 |   -0.25 1831 |   -5.86 1971 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Mikayla Johnson           =  -0.07      150  |   +0.76  938 |   -0.83 2399 |  +10.39  700 |  UCF
1622  Khadee Hession            =  -0.07      260  |   -0.30 1819 |   +0.23 1362 |  +14.78  519 |  Tulane
1623  Miyah Brown               =  -0.07      307  |   +0.25 1320 |   -0.32 1911 |   +6.43  968 |  UIC
1624  Sara Lewis                =  -0.07      336  |   +0.21 1360 |   -0.29 1869 |   +1.71 1341 |  George Washington
1625  Destiny Whitaker          =  -0.08      111  |   +0.02 1541 |   -0.10 1664 |   +0.36 1444 |  UIW
1626  Jordan Barnes             =  -0.08      104  |   +0.35 1233 |   -0.43 2016 |   -1.06 1563 |  Rider
1627  Nicole Steiner            =  -0.08      189  |   -0.06 1608 |   -0.02 1605 |   +4.59 1106 |  UC Santa Barbara
1628  Aspen Caldwell            =  -0.09      343  |   -0.09 1628 |   +0.00 1578 |   +0.05 1470 |  Idaho St.
1629  Sofia Wilson              =  -0.09      298  |   +0.05 1510 |   -0.14 1708 |   -6.60 2039 |  Mercyhurst
1630  Princess Moody            =  -0.09      349  |   -1.75 2874 |   +1.66  342 |   -5.04 1906 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Cheyanne Kemp             =  -0.09      168  |   +0.20 1373 |   -0.29 1876 |   -3.94 1807 |  Central Ark.
1632  Jayla McClinton           =  -0.10      198  |   +0.79  918 |   -0.89 2448 |   -6.07 1989 |  SIUE
1633  Jayla Hearp               =  -0.10      279  |   +0.39 1193 |   -0.49 2077 |   -1.68 1621 |  East Carolina
1634  Logan Luebbers Palmer     =  -0.10      217  |   +0.08 1475 |   -0.18 1751 |   -5.48 1939 |  Radford
1635  Melissa Odom              =  -0.10      157  |   +0.11 1446 |   -0.21 1781 |  +10.16  714 |  Florida St.
1636  Rosa Smith                =  -0.11      247  |   -0.79 2270 |   +0.68  929 |   +2.77 1259 |  UC San Diego
1637  Julia Karpell             =  -0.11      174  |   +0.28 1293 |   -0.38 1967 |   -0.87 1546 |  Rider
1638  Isabella Miljkovic        =  -0.11      105  |   -0.10 1640 |   -0.00 1587 |   -1.43 1594 |  Western Mich.
1639  Tatum Boettjer            =  -0.11      108  |   +0.10 1458 |   -0.21 1777 |   -1.91 1636 |  Western Ky.
1640  Nevaeh Parrish            =  -0.11      150  |   -0.05 1598 |   -0.06 1635 |   +4.26 1134 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Laila Abdurraqib          =  -0.11      218  |   +0.34 1245 |   -0.45 2040 |   -5.24 1924 |  New Mexico
1642  Audrey Shindelar          =  -0.12      223  |   +0.45 1153 |   -0.57 2148 |   -4.85 1889 |  South Dakota St.
1643  Brenna Burk               =  -0.12      268  |   -0.50 2023 |   +0.38 1193 |  -11.41 2373 |  Little Rock
1644  Nalyce Dudley             =  -0.12      301  |   -1.44 2706 |   +1.33  484 |   -6.59 2037 |  Sacred Heart
1645  Kirsten Lewis-Williams    =  -0.12      345  |   -0.05 1595 |   -0.07 1638 |   +1.04 1394 |  Eastern Ky.
1646  Olivia McGhee             =  -0.12      173  |   -0.29 1809 |   +0.17 1419 |   +6.31  977 |  Virginia
1647  Macie Brown               =  -0.12      106  |   -0.35 1885 |   +0.23 1363 |   -5.10 1910 |  Utah St.
1648  Tierney Kelsey            =  -0.12      315  |   +0.90  841 |   -1.03 2549 |   +2.88 1248 |  Memphis
1649  Jada Graves               =  -0.13      176  |   -1.04 2480 |   +0.91  760 |   -5.85 1969 |  Lamar University
1650  Evelyn Shane              =  -0.13      256  |   +1.31  623 |   -1.43 2790 |   +1.87 1321 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Claire Sheppard           =  -0.13      176  |   -0.13 1657 |   -0.00 1583 |   -4.72 1880 |  South Dakota St.
1652  Maya Linton               =  -0.13      123  |   -0.27 1780 |   +0.13 1459 |   -4.89 1892 |  UTSA
1653  Colleen Phiri             =  -0.13      283  |   -0.81 2291 |   +0.68  932 |   -3.98 1810 |  Holy Cross
1654  Heidur Karlsdottir        =  -0.13      168  |   +0.51 1112 |   -0.64 2227 |  +12.13  621 |  Colorado St.
1655  Brynn Lusby               =  -0.14      145  |   -0.14 1668 |   -0.00 1582 |   -4.95 1900 |  North Ala.
1656  Lucia Navarro             =  -0.14      155  |   -0.56 2070 |   +0.41 1169 |   -7.51 2099 |  Tarleton St.
1657  Jada Williams             =  -0.15      193  |   +0.27 1300 |   -0.42 2005 |   -7.90 2138 |  Milwaukee
1658  Toni Smith                =  -0.15       95  |   +0.55 1088 |   -0.69 2268 |   -5.94 1975 |  American
1659  Chloe Mann                =  -0.15      305  |   -0.33 1854 |   +0.18 1411 |   +1.27 1370 |  Grand Canyon
1660  Camri Hobbs               =  -0.16      201  |   +0.20 1369 |   -0.36 1942 |   +4.68 1100 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Allyson Ferguson          =  -0.16      174  |   -0.90 2360 |   +0.75  879 |   -1.87 1633 |  Arkansas St.
1662  Eanae Dagons              =  -0.16      318  |   -0.49 2011 |   +0.33 1249 |   -3.29 1749 |  Indiana St.
1663  Gabby Reynolds            =  -0.16      337  |   +0.41 1178 |   -0.57 2152 |   +1.33 1366 |  George Washington
1664  Elyse Mitchell            =  -0.16      206  |   -0.47 1999 |   +0.31 1277 |  -10.42 2303 |  CSU Bakersfield
1665  Jaeda Wilson              =  -0.16      231  |   +0.01 1545 |   -0.17 1743 |   +0.53 1428 |  George Washington
1666  Alexis Eberz              =  -0.16      211  |   +0.89  852 |   -1.05 2567 |   -1.72 1624 |  Villanova
1667  Sydney Mobley             =  -0.16      178  |   -0.19 1720 |   +0.03 1552 |  +15.11  507 |  Ohio St.
1668  Olivia Stephens           =  -0.16      142  |   -0.19 1724 |   +0.03 1549 |   -0.86 1545 |  Utah Valley
1669  Jaidyn Harper             =  -0.17      116  |   -0.72 2221 |   +0.56 1043 |   +2.30 1291 |  ETSU
1670  Hilary Fuller             =  -0.17      130  |   -0.63 2137 |   +0.46 1122 |   +7.35  900 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Nevaeh Scott              =  -0.17      313  |   +0.03 1524 |   -0.20 1771 |   -4.40 1851 |  ULM
1672  Malia Tharpe              =  -0.17      203  |   +0.41 1180 |   -0.58 2160 |   +4.80 1090 |  FIU
1673  Mason Quinn               =  -0.18      290  |   +0.94  820 |   -1.12 2609 |   +0.55 1426 |  Boise St.
1674  Madison Roman             =  -0.18      325  |   +0.21 1357 |   -0.39 1979 |   -0.88 1548 |  UAlbany
1675  Klarissa Goode            =  -0.18      135  |   +0.79  919 |   -0.97 2507 |   -3.35 1752 |  Binghamton
1676  Paula Lopez               =  -0.19      432  |   +0.08 1474 |   -0.27 1856 |   -1.32 1580 |  Detroit Mercy
1677  Miya Giles-Jones          =  -0.19      156  |   -0.08 1624 |   -0.11 1675 |  -10.03 2279 |  Florida A&M
1678  Alexandra Eldredge        =  -0.19      148  |   -1.62 2802 |   +1.43  430 |   +0.37 1443 |  Dartmouth
1679  Sophie Nascimento         =  -0.19      296  |   -0.14 1669 |   -0.05 1632 |   -6.84 2058 |  Sacred Heart
1680  Courtney Smith            =  -0.19      175  |   +0.10 1452 |   -0.30 1885 |   -9.24 2223 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Braxcynn Baker            =  -0.20      318  |   -0.66 2162 |   +0.46 1124 |   +4.42 1123 |  Southern Ill.
1682  Ellie Richardson          =  -0.20      259  |   +0.39 1195 |   -0.59 2176 |   +5.08 1065 |  Western Caro.
1683  Olivia Moore              =  -0.20      206  |   +0.43 1165 |   -0.64 2223 |  -15.72 2600 |  Northern Ariz.
1684  Madison Ohm               =  -0.21      337  |   +0.05 1506 |   -0.26 1843 |   -4.48 1858 |  Marist
1685  Ashlynn Brooke            =  -0.21      262  |   +0.06 1496 |   -0.27 1855 |   -4.20 1833 |  NIU
1686  Caylee Simpson            =  -0.21      170  |   -0.69 2190 |   +0.48 1109 |  -10.12 2285 |  Alabama St.
1687  CJ Wilson                 =  -0.21      314  |   -0.35 1893 |   +0.14 1454 |  -10.22 2293 |  South Alabama
1688  Sam Wills                 =  -0.21      110  |   +0.08 1478 |   -0.29 1875 |   -4.68 1876 |  Harvard
1689  Bailey Hape               =  -0.21      141  |   -0.80 2281 |   +0.59 1011 |  -13.05 2465 |  Samford
1690  Alex Newson               =  -0.22      273  |   +0.36 1225 |   -0.58 2157 |   +7.37  899 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Olivia Fleming            =  -0.22      271  |   -0.56 2076 |   +0.34 1237 |   -5.70 1961 |  Lehigh
1692  Jenna Villa               =  -0.22      340  |   +0.35 1235 |   -0.57 2149 |   +1.23 1374 |  Oregon St.
1693  Precious Omoshola         =  -0.22      184  |   -0.05 1599 |   -0.17 1735 |   +2.96 1240 |  Fordham
1694  Arianna Jackson           =  -0.22      330  |   -0.58 2092 |   +0.36 1213 |   +7.39  896 |  Iowa St.
1695  Carsyn Swaney             =  -0.22      170  |   -0.17 1705 |   -0.05 1633 |   -3.45 1765 |  Middle Tenn.
1696  Holland Harris            =  -0.22      145  |   -0.75 2243 |   +0.53 1069 |  +10.35  702 |  Clemson
1697  Naomi Benson              =  -0.23      126  |   -0.35 1890 |   +0.12 1471 |   +5.79 1019 |  Cincinnati
1698  Drew Jordon               =  -0.23      153  |   -1.49 2737 |   +1.26  528 |   -6.33 2011 |  New Mexico
1699  Elizabeth Lavoie          =  -0.23      193  |   -0.11 1646 |   -0.13 1690 |   +1.01 1398 |  New Hampshire
1700  Felicia Jacobs            =  -0.23      182  |   -1.46 2716 |   +1.23  549 |   -2.41 1676 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Eva Bradshaw              =  -0.24      108  |   +0.21 1359 |   -0.45 2034 |   -7.15 2074 |  Stetson
1702  Cristina Sánchez Cerqueir =  -0.24      244  |   -1.63 2807 |   +1.39  451 |   -8.35 2181 |  San Jose St.
1703  Kanija Daniel             =  -0.24      260  |   -0.08 1619 |   -0.16 1727 |  +14.49  532 |  Tulane
1704  Audrey Annee              =  -0.24      108  |   -0.46 1987 |   +0.22 1373 |   +0.69 1417 |  Army West Point
1705  Hayven Smith              =  -0.24      254  |   +0.71  968 |   -0.95 2490 |   -2.82 1712 |  Western Ky.
1706  Peyton White              =  -0.24       99  |   -0.69 2187 |   +0.44 1144 |   -5.50 1941 |  Towson
1707  Alayna Kraus              =  -0.25      188  |   -0.03 1583 |   -0.21 1785 |   +0.91 1407 |  San Diego St.
1708  Eva Wilkerson             =  -0.25      202  |   -1.24 2600 |   +0.99  697 |   -4.54 1864 |  Towson
1709  ZaRihanna Rudolph         =  -0.25      225  |   +0.71  973 |   -0.95 2491 |   -6.79 2054 |  Jacksonville
1710  Lydia Cajuste             =  -0.25      209  |   +0.23 1339 |   -0.48 2065 |   -3.45 1767 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kat Righeimer             =  -0.25      159  |   +2.18  285 |   -2.43 3094 |   +1.80 1334 |  Northwestern
1712  Lanelle Wright            =  -0.25      208  |   +0.18 1395 |   -0.43 2012 |   +1.14 1386 |  Grand Canyon
1713  Gracie Gallegos           =  -0.25      308  |   -0.73 2225 |   +0.48 1111 |   +1.82 1328 |  UC Irvine
1714  Angel Jones               =  -0.25      279  |   -1.57 2780 |   +1.31  495 |   -2.19 1660 |  Hofstra
1715  Ella Wickstrom            =  -0.26      225  |   -0.00 1559 |   -0.25 1835 |   -6.21 2000 |  Buffalo
1716  Francesca Schiro          =  -0.26      363  |   +0.21 1361 |   -0.47 2054 |   +0.20 1454 |  Siena
1717  Mia Galbraith             =  -0.26      237  |   +0.34 1242 |   -0.60 2181 |   -6.59 2038 |  Northern Colo.
1718  Colleen Besachio          =  -0.26      180  |   -0.27 1783 |   +0.01 1568 |   -2.28 1669 |  Rider
1719  Cate Carlson              =  -0.26      272  |   -0.46 1985 |   +0.20 1399 |   -5.23 1923 |  Radford
1720  Katelyn Field             =  -0.26      121  |   +0.12 1426 |   -0.38 1970 |   +3.65 1192 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Taylor Spencer            =  -0.26      117  |   +0.39 1196 |   -0.65 2235 |   -4.67 1875 |  Sam Houston
1722  Ongolea Afu               =  -0.26      199  |   +0.66 1009 |   -0.92 2467 |   +1.85 1324 |  West Ga.
1723  Kyraha Parnell            =  -0.27      125  |   +0.17 1398 |   -0.43 2021 |   +7.06  921 |  Furman
1724  Wilma Tuomi               =  -0.27      286  |   -0.36 1897 |   +0.09 1504 |   +0.82 1410 |  Iona
1725  Alexis Hess               =  -0.27      163  |   -0.84 2309 |   +0.56 1035 |   +3.54 1201 |  Sacramento St.
1726  Caitie Gingras            =  -0.28      129  |   +0.19 1381 |   -0.46 2049 |   +1.23 1375 |  Eastern Wash.
1727  Jessie Joaquim            =  -0.28      305  |   -0.71 2212 |   +0.44 1153 |   -6.71 2048 |  Akron
1728  JaKayla Thompson          =  -0.28      196  |   -1.49 2735 |   +1.21  563 |   -7.30 2085 |  Liberty
1729  Britiya Curtis            =  -0.28      296  |   -0.65 2154 |   +0.37 1211 |   -2.77 1706 |  Nicholls
1730  Josie Agnew               =  -0.28      316  |   -0.95 2386 |   +0.67  944 |   +2.57 1277 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jazzy Wilkerson           =  -0.28      217  |   -0.99 2431 |   +0.71  903 |   -1.40 1588 |  Idaho St.
1732  Jovana Jevtovic           =  -0.28      119  |   +0.15 1411 |   -0.43 2017 |  +11.09  663 |  California
1733  Destini Craig             =  -0.28      279  |   +0.94  817 |   -1.22 2686 |   -3.77 1797 |  IU Indy
1734  Mar'Cyah Willis           =  -0.28      110  |   -0.07 1612 |   -0.22 1793 |   -9.60 2253 |  Sam Houston
1735  Charia Smith              =  -0.28      358  |   +0.89  848 |   -1.17 2643 |   -0.52 1511 |  Bradley
1736  Arynn Finley              =  -0.29      230  |   -1.49 2739 |   +1.20  568 |   +0.59 1424 |  Arizona
1737  Haven Joseph              =  -0.29      185  |   -0.71 2208 |   +0.42 1165 |  -13.71 2495 |  Oral Roberts
1738  Kayte-Madison Bjornstad   =  -0.29      258  |   +0.12 1429 |   -0.41 1996 |  -11.13 2355 |  Samford
1739  Rita Gomes                =  -0.29      116  |   +0.67  998 |   -0.96 2496 |   -7.56 2107 |  Milwaukee
1740  Jestiny Dixon             =  -0.29      230  |   -1.99 2977 |   +1.70  320 |  -29.31 3055 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Autumn McCall             =  -0.29      206  |   -0.59 2105 |   +0.31 1283 |   -1.16 1568 |  St. Thomas (MN)
1742  Evelyn Martyn             =  -0.29      113  |   +0.54 1093 |   -0.83 2404 |   -1.40 1589 |  Pepperdine
1743  Marya Hudgins             =  -0.29      126  |   -0.55 2060 |   +0.26 1331 |  +12.58  601 |  West Virginia
1744  Cha Gardner               =  -0.29      203  |   -0.66 2166 |   +0.37 1200 |   -4.79 1884 |  SFA
1745  Briana Rivera             =  -0.30      320  |   -0.30 1818 |   +0.00 1572 |  -10.90 2334 |  Samford
1746  Anna Stromberg            =  -0.30      175  |   -0.07 1615 |   -0.23 1807 |   -6.07 1990 |  NIU
1747  Ella Mahaffey             =  -0.30      250  |   +0.07 1483 |   -0.37 1962 |   -7.58 2109 |  Colgate
1748  Rita Nazario              =  -0.31      197  |   -0.01 1563 |   -0.30 1881 |   -5.07 1909 |  CSUN
1749  Shirel Nahum              =  -0.31      272  |   +0.23 1344 |   -0.54 2119 |   +2.02 1310 |  UC Irvine
1750  Myah Hazelton             =  -0.31      154  |   -1.26 2620 |   +0.95  733 |   +9.23  773 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Katie Fox                 =  -0.31      176  |   -0.56 2071 |   +0.24 1348 |   -4.40 1852 |  SFA
1752  Mia Bergstrom             =  -0.32      354  |   +0.18 1390 |   -0.50 2079 |   +1.81 1329 |  Saint Louis
1753  Sa'Mahn Johnson           =  -0.32      273  |   +0.27 1305 |   -0.59 2170 |   -5.06 1907 |  NIU
1754  Charlotte Tuhy            =  -0.32      118  |   +0.03 1527 |   -0.35 1929 |   -5.57 1946 |  Stanford
1755  Lina Falk                 =  -0.32      328  |   -0.30 1820 |   -0.02 1598 |   +2.14 1303 |  Pepperdine
1756  Chanel Ndi                =  -0.32      120  |   +0.14 1417 |   -0.46 2042 |   -6.86 2059 |  Col. of Charleston
1757  Tiana Thompson            =  -0.32      297  |   -0.32 1835 |   -0.00 1586 |   -6.31 2007 |  La Salle
1758  Emma Najjuma              =  -0.32      159  |   -0.06 1607 |   -0.26 1844 |   -1.54 1605 |  Santa Clara
1759  Ava Locklear              =  -0.33      328  |   -1.14 2545 |   +0.82  821 |   +3.78 1180 |  NJIT
1760  Alyvia McCorkle           =  -0.33      275  |   +0.46 1146 |   -0.79 2359 |   +4.09 1151 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Ashley Garner             =  -0.33      259  |   -0.53 2049 |   +0.20 1388 |   -0.12 1481 |  UAB
1762  Kiaya Davis               =  -0.33      167  |   +0.40 1185 |   -0.73 2311 |  -11.91 2406 |  Campbell
1763  Rory Conboy               =  -0.33      128  |   -0.16 1689 |   -0.17 1740 |   -7.62 2112 |  SIUE
1764  Janie Bachmann            =  -0.33      274  |   -0.37 1904 |   +0.03 1547 |   -5.30 1929 |  Holy Cross
1765  Ariana Williams           =  -0.33       95  |   -0.09 1635 |   -0.24 1814 |   -7.96 2143 |  IU Indy
1766  Inieye Oruh               =  -0.34      166  |   -1.04 2483 |   +0.71  901 |   +1.09 1389 |  Seton Hall
1767  Ny'Keria Flowers          =  -0.34      170  |   +0.03 1531 |   -0.36 1948 |   -7.06 2067 |  Alabama St.
1768  Paige Engels              =  -0.34      156  |   -0.19 1722 |   -0.14 1713 |   -6.22 2002 |  Cornell
1769  Gwendlyn McGrew           =  -0.34      287  |   +0.51 1110 |   -0.85 2422 |   -2.04 1652 |  UIW
1770  Neso Anisiobi             =  -0.34      227  |   -0.07 1613 |   -0.27 1858 |  -13.63 2490 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  E'Zaria Adams             =  -0.34      185  |   +1.57  493 |   -1.91 2991 |   -5.03 1905 |  IU Indy
1772  Nya Burns                 =  -0.34      275  |   -0.55 2064 |   +0.21 1381 |   -0.77 1534 |  UAB
1773  Antil Snoddy              =  -0.34      152  |   -0.51 2029 |   +0.16 1432 |   +3.93 1166 |  Missouri St.
1774  Kirstine Munk             =  -0.35      211  |   -0.73 2224 |   +0.38 1194 |  -14.16 2519 |  Portland St.
1775  Zoe Shanahan              =  -0.35      122  |   -0.35 1882 |   -0.00 1585 |   -0.57 1515 |  Pepperdine
1776  Zaniah Zellous            =  -0.35      137  |   -0.69 2191 |   +0.34 1244 |   -0.84 1543 |  East Carolina
1777  Pahlyss Hokianga          =  -0.35      186  |   +0.13 1423 |   -0.48 2067 |   +3.47 1207 |  Portland
1778  Jorynn Ross               =  -0.35      137  |   -0.03 1580 |   -0.32 1910 |   +5.06 1069 |  Houston
1779  LaReesha Cawthorn         =  -0.35      242  |   +0.22 1347 |   -0.58 2158 |   -4.44 1855 |  Tennessee Tech
1780  Camille Nesmith           =  -0.35      146  |   -0.84 2312 |   +0.49 1102 |   +7.64  873 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Indya Davis               =  -0.35      247  |   -0.96 2399 |   +0.60  991 |  -19.32 2769 |  Central Mich.
1782  Magda Freire              =  -0.36      206  |   +0.34 1239 |   -0.70 2280 |   -6.74 2050 |  Dartmouth
1783  Kaleigh Thompson          =  -0.36      184  |   +0.34 1240 |   -0.70 2279 |   +9.20  776 |  Louisiana Tech
1784  Daria Shishkina           =  -0.36      319  |   -0.31 1824 |   -0.05 1629 |   -3.51 1774 |  UAlbany
1785  Aiyanna Perkins           =  -0.36      297  |   -0.94 2382 |   +0.58 1013 |   -0.73 1533 |  Massachusetts
1786  Elizabeth Abiara          =  -0.36      172  |   +0.45 1152 |   -0.81 2379 |   +3.35 1212 |  Sacramento St.
1787  Bailey Barnhard           =  -0.36      309  |   -0.15 1677 |   -0.21 1779 |   +0.58 1425 |  San Diego St.
1788  Audreonia Benson          =  -0.37      212  |   -1.30 2638 |   +0.93  745 |   -2.54 1684 |  Arkansas St.
1789  Averi Aaron               =  -0.37      302  |   -0.38 1924 |   +0.02 1561 |   +5.57 1037 |  Purdue
1790  Mia Davis                 =  -0.37      279  |   +0.35 1231 |   -0.72 2300 |   -4.00 1814 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Arly Zapata               =  -0.37      161  |   -0.26 1779 |   -0.11 1673 |  -17.39 2679 |  Coppin St.
1792  Maya Woodson              =  -0.37      186  |   -0.70 2196 |   +0.33 1264 |   -6.26 2004 |  Hampton
1793  Avery Gordon              =  -0.37      191  |   -0.27 1784 |   -0.10 1667 |   +5.04 1072 |  Purdue
1794  Lorena Awou               =  -0.37      116  |   -0.00 1556 |   -0.37 1960 |  +21.72  297 |  Baylor
1795  Maria Sánchez Pitarch     =  -0.37      317  |   +0.15 1408 |   -0.52 2104 |   -7.40 2091 |  Canisius
1796  Evangelia Paulk           =  -0.37      128  |   +0.48 1135 |   -0.85 2419 |   +8.75  803 |  Iowa St.
1797  Claudia Fiel              =  -0.37      280  |   -0.59 2097 |   +0.21 1378 |   +2.43 1282 |  Iona
1798  Tamar Bargal              =  -0.37      118  |   -0.37 1906 |   -0.01 1588 |   -5.42 1937 |  San Jose St.
1799  Anja Ekstrom              =  -0.38      169  |   +1.00  779 |   -1.37 2764 |   -8.04 2151 |  McNeese
1800  Naia Tanuvasa             =  -0.38      229  |   -0.64 2147 |   +0.26 1327 |   -0.38 1505 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Brianna Byars             =  -0.38      462  |   +0.51 1108 |   -0.89 2452 |   +1.88 1320 |  Georgetown
1802  Sydney White              =  -0.38      261  |   -0.28 1791 |   -0.10 1672 |   -1.39 1586 |  Weber St.
1803  Madison Austin            =  -0.38      134  |   +0.44 1163 |   -0.82 2389 |   +3.87 1169 |  Illinois St.
1804  Malaya Jones              =  -0.38      385  |   -1.12 2531 |   +0.74  887 |   -2.55 1686 |  Louisiana
1805  Alaina Dadzie             =  -0.39      113  |   +0.85  870 |   -1.24 2697 |   -1.76 1626 |  Bucknell
1806  Katarina Knezevic         =  -0.39      113  |   -0.17 1701 |   -0.23 1801 |   +6.56  959 |  VCU
1807  Colleena Bryant           =  -0.39      166  |   +1.45  549 |   -1.84 2971 |   -3.61 1782 |  Detroit Mercy
1808  Trinity Massenberg        =  -0.40      202  |   +0.25 1321 |   -0.65 2237 |   +0.68 1420 |  George Mason
1809  Morgan Matthews           =  -0.41      243  |   -0.61 2121 |   +0.20 1387 |   -1.48 1600 |  Northeastern
1810  Olivia Medford            =  -0.41      229  |   -0.53 2044 |   +0.12 1474 |   -6.05 1987 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Leyocha Marigney          =  -0.41      170  |   -0.98 2414 |   +0.57 1032 |   -0.97 1556 |  Marshall
1812  Peyton Hill               =  -0.41      381  |   +0.84  877 |   -1.25 2704 |  -10.86 2331 |  Eastern Mich.
1813  Alex Pirog                =  -0.42      190  |   -0.74 2229 |   +0.32 1273 |   -7.89 2137 |  Northern Colo.
1814  Ellery Minch              =  -0.42      127  |   +0.08 1477 |   -0.50 2081 |   -5.33 1932 |  Western Ky.
1815  Emma Hart                 =  -0.42      199  |   -0.81 2295 |   +0.39 1186 |  -14.67 2551 |  Denver
1816  Sanai Tyler               =  -0.42      115  |   -0.67 2168 |   +0.24 1347 |   +0.70 1416 |  Monmouth
1817  Lianna Baxter             =  -0.42      164  |   -0.78 2263 |   +0.36 1220 |   -4.02 1815 |  Oakland
1818  Fatima Ibrahim            =  -0.43      137  |   +0.16 1403 |   -0.59 2172 |   +4.79 1093 |  Dayton
1819  Amelia Raidaveta          =  -0.43      101  |   -0.16 1696 |   -0.26 1850 |   -6.38 2016 |  Nevada
1820  Mya Nicholson             =  -0.43      198  |   -0.97 2409 |   +0.54 1061 |  -15.56 2595 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Chloe Escanillas          =  -0.43      209  |   +0.15 1407 |   -0.58 2165 |   -4.44 1854 |  Marist
1822  Makayla Johnson           =  -0.43      249  |   -1.49 2742 |   +1.06  650 |   +1.28 1369 |  George Mason
1823  Mylea Monahan             =  -0.44      361  |   -0.74 2235 |   +0.31 1282 |   -2.75 1703 |  Drake
1824  Taylah Murtagh            =  -0.44      255  |   -0.74 2231 |   +0.30 1287 |   -7.25 2081 |  Manhattan
1825  Carla Ramirez             =  -0.44      339  |   -1.05 2487 |   +0.61  986 |   -6.83 2056 |  New Haven
1826  Emilie Brzoňová           =  -0.44      126  |   -0.34 1869 |   -0.10 1666 |   -1.53 1604 |  Virginia
1827  Keelie O'Hollaren         =  -0.44      356  |   -0.10 1637 |   -0.35 1932 |   -0.05 1477 |  Air Force
1828  Grace Carstensen          =  -0.44      122  |   -1.35 2658 |   +0.90  763 |   -8.03 2149 |  Fla. Atlantic
1829  Lea Vukic                 =  -0.44      268  |   -1.26 2619 |   +0.82  825 |   +3.79 1179 |  Yale
1830  Aoibhe Gormley            =  -0.44      146  |   +0.10 1456 |   -0.55 2126 |   -4.20 1834 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Vanessa Sepulveda         =  -0.45      160  |   -0.85 2322 |   +0.41 1175 |   -5.98 1980 |  Old Dominion
1832  Brynn Smith               =  -0.45      140  |   -0.28 1795 |   -0.16 1733 |   +5.98 1002 |  Portland
1833  Ofek Talker               =  -0.45      129  |   +0.32 1257 |   -0.77 2335 |   +5.64 1034 |  DePaul
1834  Leah Crosby               =  -0.45      356  |   -0.70 2197 |   +0.25 1339 |   -8.28 2169 |  FDU
1835  Caitlyn Jones             =  -0.45      473  |   +0.85  874 |   -1.30 2731 |   +7.25  905 |  UCF
1836  Madison Fitzgibbon        =  -0.45      292  |   +0.35 1228 |   -0.81 2371 |   -5.76 1963 |  Milwaukee
1837  Kiarra McElrath           =  -0.46      281  |   -1.38 2674 |   +0.92  756 |   -5.83 1967 |  Hampton
1838  Destinee Salgado          =  -0.46      134  |   +0.01 1551 |   -0.47 2053 |   -0.67 1526 |  Charlotte
1839  Joi Williams              =  -0.46      351  |   +0.22 1349 |   -0.69 2266 |   -4.07 1822 |  App State
1840  Paris Lauro               =  -0.46      148  |   +0.73  958 |   -1.19 2655 |   -2.44 1678 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Erin Rodgers              =  -0.47      238  |   -0.34 1875 |   -0.12 1688 |   -5.16 1918 |  Fla. Atlantic
1842  Doyinsola Modesayor Lijir =  -0.47      253  |   +1.67  458 |   -2.14 3044 |   +1.77 1336 |  DePaul
1843  Nora Arozena              =  -0.47      118  |   -0.98 2421 |   +0.51 1085 |   +1.84 1326 |  Boston College
1844  Madison Hurta             =  -0.47      148  |   +0.74  948 |   -1.21 2673 |   -4.87 1890 |  Houston Christian
1845  Mya Moore                 =  -0.47      141  |   -0.76 2247 |   +0.28 1302 |   -1.38 1585 |  Xavier
1846  Maya Layton               =  -0.47      219  |   -1.49 2744 |   +1.02  674 |  -21.35 2847 |  Northern Ky.
1847  Karsen Marshall           =  -0.47      208  |   -1.07 2501 |   +0.60  996 |   -0.81 1537 |  Indiana St.
1848  Kennedy Younkin           =  -0.47      201  |   -1.72 2855 |   +1.24  536 |  -20.43 2809 |  Northern Ky.
1849  Kendall Eddy              =  -0.48      310  |   -0.12 1652 |   -0.36 1939 |   -4.91 1893 |  Holy Cross
1850  Deborah Ogayemi           =  -0.48      237  |   -1.18 2566 |   +0.70  912 |   -4.96 1901 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Ema Rychtecka             =  -0.48      183  |   +0.75  943 |   -1.23 2692 |   -4.61 1868 |  Delaware
1852  Natalia Hall-Rosa         =  -0.48      100  |   +0.36 1222 |   -0.85 2412 |   +3.23 1220 |  Boston College
1853  Summah Hanson             =  -0.49      195  |   -1.06 2495 |   +0.58 1017 |   +1.53 1350 |  UC Irvine
1854  Janyah Bohanon            =  -0.49      360  |   +0.39 1194 |   -0.88 2440 |  -14.88 2561 |  Eastern Ill.
1855  Hannah Coons              =  -0.49      210  |   +0.63 1031 |   -1.12 2613 |  -10.85 2330 |  Oral Roberts
1856  Talasia Thomas            =  -0.49      178  |   -0.71 2206 |   +0.22 1369 |   -8.87 2205 |  Kansas City
1857  Aina Grane Torres         =  -0.49      195  |   -1.13 2534 |   +0.64  969 |   -6.59 2036 |  Boston U.
1858  Na'Kayjah Holman          =  -0.50      101  |   -0.14 1670 |   -0.36 1938 |  -10.27 2295 |  UT Martin
1859  Kate Schat                =  -0.50      200  |   +0.39 1197 |   -0.89 2449 |   -1.59 1615 |  Santa Clara
1860  Catherine Gilwee          =  -0.50      347  |   +1.50  528 |   -2.00 3014 |   +0.45 1437 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Peyton Jones              =  -0.51      246  |   -0.14 1673 |   -0.36 1946 |   +8.50  813 |  Utah
1862  Jade Crook                =  -0.51      216  |   -0.26 1777 |   -0.25 1826 |  +10.18  711 |  Colorado
1863  Nora Ezike                =  -0.51      324  |   +0.02 1535 |   -0.53 2115 |   -7.33 2087 |  Stanford
1864  Mia Moore                 =  -0.51      226  |   -1.53 2761 |   +1.01  680 |   -7.08 2069 |  Queens (NC)
1865  Ari Mercado               =  -0.51      118  |   -0.86 2328 |   +0.35 1231 |   -3.73 1790 |  William & Mary
1866  Elyse MacDonough          =  -0.51      268  |   -0.83 2300 |   +0.31 1275 |   +1.12 1387 |  St. Bonaventure
1867  Sarah Deng                =  -0.51      224  |   -1.00 2442 |   +0.48 1105 |   +1.01 1397 |  LMU (CA)
1868  Zaviyana Madison          =  -0.52      207  |   -0.68 2177 |   +0.16 1434 |   -3.74 1791 |  UIW
1869  Yaiza Paredes Diaz        =  -0.52      146  |   -0.76 2250 |   +0.25 1344 |   +4.50 1115 |  Southern Ill.
1870  Sienna Papanastasiou-Thom =  -0.52      279  |   +0.86  867 |   -1.38 2767 |   -0.00 1473 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Faith McCallop            =  -0.52      161  |   -0.35 1892 |   -0.16 1732 |   -7.70 2123 |  Central Ark.
1872  Kenleigh Woods            =  -0.52      310  |   -0.56 2068 |   +0.04 1542 |   -0.65 1521 |  Eastern Ky.
1873  A'Maya Holton             =  -0.53      232  |   -0.32 1842 |   -0.21 1776 |   -5.58 1947 |  UIW
1874  Gianna Angiolet           =  -0.53      284  |   -0.17 1706 |   -0.36 1945 |  -12.43 2429 |  UTRGV
1875  Taliah Lee                =  -0.53      226  |   +0.01 1549 |   -0.54 2122 |  -10.62 2318 |  Lipscomb
1876  Denver Carlton            =  -0.53      204  |   -0.46 1989 |   -0.07 1643 |   -0.89 1549 |  William & Mary
1877  Denver Anderson           =  -0.53      250  |   -1.01 2458 |   +0.48 1110 |   -2.72 1701 |  Southern Utah
1878  SAMIAH.PUCKETT            =  -0.54      100  |   -0.38 1914 |   -0.16 1724 |  -10.68 2323 |  South Carolina St.
1879  Inés Sotelo Míguez        =  -0.54      412  |   -0.56 2073 |   +0.02 1555 |   -7.19 2077 |  Stanford
1880  Laura Silva               =  -0.54      280  |   -1.45 2710 |   +0.91  762 |   -5.56 1945 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Kiyoko Proctor            =  -0.54      347  |   -0.69 2193 |   +0.15 1442 |   -6.13 1995 |  SIUE
1882  Angeliki Ziaka            =  -0.54      321  |   -1.13 2537 |   +0.59 1001 |   -2.36 1674 |  UC Davis
1883  Maiesha Washington        =  -0.54      216  |   -1.56 2776 |   +1.02  673 |   +0.19 1458 |  Missouri St.
1884  Sofia Vitucci             =  -0.55      336  |   +1.51  523 |   -2.06 3026 |   -7.12 2071 |  Canisius
1885  Mia Gaines                =  -0.55      121  |   -0.75 2240 |   +0.20 1391 |   +0.53 1429 |  Southern Ill.
1886  Grecia Ferrer Leal        =  -0.55      376  |   -2.16 3019 |   +1.61  357 |   +1.70 1343 |  FIU
1887  Kamryn Corporan           =  -0.55      276  |   +0.38 1207 |   -0.93 2475 |   -8.11 2161 |  Jacksonville St.
1888  Kayanna Cox               =  -0.55      249  |   +0.30 1278 |   -0.85 2418 |   -2.14 1657 |  UIW
1889  Torie Sevier              =  -0.55       96  |   +0.10 1461 |   -0.65 2231 |   -6.67 2045 |  East Texas A&M
1890  Celena Grant              =  -0.55      227  |   +0.25 1317 |   -0.81 2376 |   -9.76 2264 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Kendall Barnes            =  -0.56      129  |   -0.38 1920 |   -0.18 1747 |   -6.51 2033 |  Milwaukee
1892  Casey Vyverman            =  -0.56      187  |   -1.25 2613 |   +0.70  917 |   -2.17 1658 |  Western Mich.
1893  Isobel Bunyan             =  -0.56      112  |   -1.02 2461 |   +0.46 1129 |   -5.64 1954 |  Montana St.
1894  Kaylee Yarbrough          =  -0.56      270  |   -0.49 2007 |   -0.07 1642 |  -12.02 2412 |  Samford
1895  Ashlynn Chlarson          =  -0.56      166  |   -0.45 1982 |   -0.11 1678 |   +1.22 1376 |  Grand Canyon
1896  Elizabeth Archer          =  -0.56      163  |   +0.53 1101 |   -1.09 2596 |   -9.87 2270 |  American
1897  Ericka Huggins            =  -0.56      146  |   +0.66 1010 |   -1.22 2682 |   -4.38 1848 |  Northern Colo.
1898  Khloe Lemon               =  -0.57      245  |   -0.17 1707 |   -0.40 1982 |   +2.93 1244 |  High Point
1899  Makenzie Luehring         =  -0.57      301  |   +0.07 1487 |   -0.63 2220 |  -10.10 2284 |  Oakland
1900  Amaya Williams            =  -0.57      157  |   +0.03 1526 |   -0.60 2183 |   -2.28 1668 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Justine Henry             =  -0.57      376  |   +0.38 1204 |   -0.95 2488 |   -5.45 1938 |  Marist
1902  Bolanle Yussuf            =  -0.57      108  |   -0.93 2377 |   +0.36 1215 |  +11.15  659 |  BYU
1903  Maria Serrano             =  -0.57      204  |   -1.15 2551 |   +0.58 1016 |  -19.97 2797 |  Evansville
1904  Jadeah Marshall           =  -0.57      115  |   -0.39 1928 |   -0.18 1750 |   -7.52 2101 |  Buffalo
1905  Kaiya Rain Tucker         =  -0.57      359  |   -0.90 2355 |   +0.33 1263 |   +2.48 1281 |  Siena
1906  Katka Sediva              =  -0.57      130  |   -0.87 2332 |   +0.29 1296 |   +3.26 1218 |  Purdue
1907  Tkiyah Nelson             =  -0.58      340  |   +0.27 1301 |   -0.85 2415 |   +4.65 1102 |  Southern Ill.
1908  Lucia Moreno              =  -0.58       96  |   -0.75 2242 |   +0.17 1420 |  -15.89 2610 |  UC Riverside
1909  Alli Carlson              =  -0.58      265  |   -1.64 2816 |   +1.06  648 |   -2.87 1720 |  Western Mich.
1910  Crystal Hardy             =  -0.58      121  |   -1.32 2645 |   +0.74  885 |   -8.97 2210 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jaida Mcdonald            =  -0.58      143  |   -1.08 2505 |   +0.50 1088 |   -8.19 2164 |  Old Dominion
1912  Aniya Palmer              =  -0.59      151  |   -1.68 2840 |   +1.09  628 |  -14.13 2518 |  Alabama A&M
1913  Paris Santacaterina       =  -0.59      162  |   -1.42 2696 |   +0.83  805 |   -8.37 2183 |  Central Ark.
1914  Amy Kurkowski             =  -0.59      273  |   -0.50 2021 |   -0.09 1656 |   -6.40 2019 |  North Ala.
1915  McKenna Johnson           =  -0.59      102  |   -1.02 2460 |   +0.43 1160 |   -6.61 2041 |  North Dakota St.
1916  Monajah Ford              =  -0.59      408  |   -1.58 2785 |   +0.99  696 |   -7.84 2133 |  South Carolina St.
1917  Amy Jakpa                 =  -0.59      140  |   -1.04 2479 |   +0.45 1135 |   -8.26 2167 |  UNC Greensboro
1918  Riley Stack               =  -0.59      296  |   +1.30  625 |   -1.89 2984 |   -5.13 1913 |  Old Dominion
1919  Maya Chocano              =  -0.59      162  |   -0.73 2223 |   +0.13 1460 |   -2.25 1664 |  Arkansas St.
1920  Mya Wardle                =  -0.60      420  |   -1.21 2584 |   +0.62  978 |   -2.29 1670 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Haley Walker              =  -0.60      113  |   -0.43 1965 |   -0.16 1734 |   -4.93 1896 |  Fla. Atlantic
1922  Johlana Tatum             =  -0.60      153  |   -1.25 2611 |   +0.65  958 |  -16.08 2617 |  Grambling
1923  Jordyn Dyer               =  -0.61      270  |   -0.28 1799 |   -0.32 1914 |   -7.12 2072 |  Pacific
1924  Hope Counts               =  -0.61      256  |   -0.06 1604 |   -0.55 2134 |  -11.09 2349 |  Lipscomb
1925  Alex Covill               =  -0.61      229  |   -0.16 1694 |   -0.45 2039 |   -6.32 2008 |  Washington St.
1926  Unique Horton             =  -0.61      277  |   -0.75 2245 |   +0.14 1455 |   -1.20 1572 |  Ga. Southern
1927  Grace Nelson              =  -0.62      193  |   -0.87 2339 |   +0.26 1328 |   +4.28 1132 |  Illinois St.
1928  Keandra Koorits           =  -0.62      197  |   +0.23 1342 |   -0.85 2413 |   +1.20 1381 |  Pepperdine
1929  Mahaila Harrison          =  -0.62      329  |   +0.27 1303 |   -0.89 2450 |   -8.04 2150 |  Nevada
1930  Ava Gugliuzza             =  -0.62      339  |   +0.05 1512 |   -0.67 2258 |   -6.21 2001 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Fernanda Ovalle           =  -0.63      347  |   -0.22 1743 |   -0.41 1993 |  -10.61 2316 |  Eastern Mich.
1932  Diamond Hunter            =  -0.63      114  |   -1.23 2595 |   +0.60 1000 |  -31.57 3082 |  Southern U.
1933  Lola Bond                 =  -0.63      104  |   +0.04 1517 |   -0.67 2263 |   -4.23 1836 |  Western Ky.
1934  Sophie Lentfer            =  -0.63      231  |   -0.97 2411 |   +0.34 1242 |   -3.40 1759 |  UC Davis
1935  Chloe Vasquez             =  -0.64      381  |   -0.49 2005 |   -0.15 1719 |   -0.44 1507 |  Iona
1936  NiYonna Asbelle           =  -0.64      351  |   -0.51 2027 |   -0.14 1701 |  -13.63 2491 |  UNC Asheville
1937  Christina Liggio          =  -0.64      159  |   -0.93 2379 |   +0.29 1297 |   -5.64 1955 |  Navy
1938  Kodee Williams-Sefo       =  -0.64      157  |   -1.00 2436 |   +0.35 1225 |   -0.30 1494 |  Xavier
1939  Ryiah Wilson              =  -0.65      179  |   -1.52 2757 |   +0.87  782 |   -7.29 2084 |  Winthrop
1940  Payton Montgomery         =  -0.65      100  |   -0.34 1863 |   -0.31 1899 |   -7.68 2118 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Grace Koepke              =  -0.65      149  |   -0.98 2418 |   +0.33 1256 |  -11.56 2385 |  American
1942  Breaunna Ward             =  -0.65      156  |   -1.31 2642 |   +0.66  948 |   -1.19 1571 |  FIU
1943  Preslee Hartsock          =  -0.65      292  |   -0.08 1623 |   -0.57 2151 |  -11.05 2342 |  Oral Roberts
1944  Enjulina Gonzalez         =  -0.65      322  |   +0.55 1083 |   -1.20 2670 |  -15.88 2609 |  Penn St.
1945  MELONEY.THAMES            =  -0.66      287  |   -0.29 1813 |   -0.36 1944 |   +5.07 1068 |  Southern Miss.
1946  Mia Gestosani             =  -0.66      337  |   -1.39 2682 |   +0.73  890 |   +3.60 1197 |  NJIT
1947  Alexica Murphy            =  -0.66      231  |   +0.51 1114 |   -1.16 2640 |   -8.21 2165 |  South Carolina St.
1948  Yves Cox                  =  -0.66      152  |   -0.26 1772 |   -0.40 1985 |   -9.07 2213 |  N.C. A&T
1949  Saniya Jackson            =  -0.67      340  |   +1.44  553 |   -2.11 3036 |   -8.06 2155 |  Troy
1950  Aubree Hupp               =  -0.67      289  |   +0.20 1372 |   -0.87 2428 |   -7.89 2136 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Carla Viegas              =  -0.67      374  |   +0.26 1316 |   -0.92 2469 |   +3.96 1160 |  Duquesne
1952  Maxine Sutisna            =  -0.67      118  |   +0.11 1441 |   -0.78 2345 |   -5.07 1908 |  Cal St. Fullerton
1953  Alexis Riggs              =  -0.67      138  |   -0.63 2134 |   -0.04 1620 |   -3.11 1736 |  VCU
1954  Karis Finley              =  -0.67      193  |   -1.01 2454 |   +0.34 1240 |   -3.66 1783 |  Drake
1955  Jelena Savic              =  -0.67      213  |   -0.93 2375 |   +0.25 1337 |   +3.08 1229 |  Sacramento St.
1956  Eunicia Salgado           =  -0.67      344  |   +0.14 1418 |   -0.81 2385 |   +3.29 1216 |  Boston College
1957  Kyra Perkins              =  -0.68      248  |   +0.27 1302 |   -0.95 2484 |   +0.33 1449 |  Ga. Southern
1958  Ineivi Plata              =  -0.68      209  |   -0.43 1960 |   -0.25 1830 |  -17.71 2696 |  Saint Peter's
1959  Asia Patin                =  -0.68      127  |   -1.69 2846 |   +1.02  677 |   -1.05 1562 |  Coastal Carolina
1960  Channing Williams         =  -0.68      211  |   -0.99 2429 |   +0.31 1280 |  -20.95 2830 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Shaena Brew               =  -0.68      323  |   +0.51 1116 |   -1.19 2654 |   -9.87 2271 |  Akron
1962  MADDIE.LEACH              =  -0.68      180  |   -0.08 1621 |   -0.60 2187 |   +5.85 1013 |  James Madison
1963  Grace O'Gara              =  -0.68      383  |   +0.50 1122 |   -1.18 2647 |   +1.33 1365 |  West Ga.
1964  Reese Downey              =  -0.69      393  |   -1.65 2822 |   +0.97  719 |   -8.31 2173 |  FDU
1965  Joya Crawford             =  -0.69      253  |   +0.25 1329 |   -0.94 2478 |   +2.99 1238 |  Cincinnati
1966  Dylan Philip              =  -0.69      149  |   -0.99 2430 |   +0.30 1291 |   -7.55 2106 |  Montana St.
1967  Kam'Ren Rhodes            =  -0.69      144  |   +0.21 1365 |   -0.90 2456 |  -11.01 2340 |  Akron
1968  Hannah Griffin            =  -0.69      313  |   +0.31 1268 |   -1.00 2533 |   -5.51 1943 |  Holy Cross
1969  Mirembe Twehamye Montanan =  -0.70      303  |   +0.79  914 |   -1.49 2825 |  -14.38 2530 |  Utah St.
1970  Kayla Washington          =  -0.70      129  |   +0.59 1053 |   -1.29 2725 |  -12.32 2424 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Sierra Carson             =  -0.70      170  |   -1.26 2618 |   +0.56 1041 |   -1.37 1584 |  Dartmouth
1972  Silvia Gonzalez           =  -0.70      300  |   +0.62 1038 |   -1.32 2740 |   +0.36 1445 |  Cleveland St.
1973  Anaya Harris              =  -0.70      162  |   -0.14 1671 |   -0.56 2138 |   -3.77 1796 |  Marshall
1974  Erica Finney              =  -0.70      188  |   +0.94  816 |   -1.64 2889 |   +0.03 1471 |  LMU (CA)
1975  Stephany Goncalves        =  -0.70      221  |   -0.70 2198 |   +0.00 1579 |   -6.50 2027 |  Tarleton St.
1976  Genevive Wedemeyer        =  -0.71      235  |   -0.38 1917 |   -0.33 1919 |   +4.06 1153 |  Bryant
1977  Jocelyn Tate              =  -0.71      222  |   -1.00 2443 |   +0.29 1300 |  -29.77 3063 |  Southern U.
1978  Skyla Tuthill             =  -0.71      334  |   -0.45 1975 |   -0.26 1847 |   -6.42 2021 |  Fla. Atlantic
1979  Milee Smith               =  -0.71      194  |   -0.30 1815 |   -0.42 2003 |   +4.46 1120 |  Dayton
1980  Tessa Towers              =  -0.71      272  |   +0.44 1161 |   -1.15 2634 |   -7.01 2065 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Victoria Rivera           =  -0.72      212  |   -1.30 2637 |   +0.58 1014 |  -10.96 2338 |  Pacific
1982  Aisha Dabo                =  -0.72      144  |   -0.53 2045 |   -0.19 1755 |   -3.34 1751 |  Drexel
1983  Leah West                 =  -0.72       99  |   +0.52 1103 |   -1.25 2701 |  -15.31 2587 |  Belmont
1984  Rachel Kaus               =  -0.72      265  |   -0.23 1750 |   -0.50 2078 |   -5.56 1944 |  Cornell
1985  Grace Foster              =  -0.73      232  |   -0.29 1812 |   -0.43 2018 |   -0.34 1498 |  Boise St.
1986  Sydney-James Desroches    =  -0.73      263  |   -1.11 2524 |   +0.38 1192 |   -0.14 1483 |  ETSU
1987  Malvina Haziri            =  -0.73      191  |   -0.24 1759 |   -0.49 2070 |   -8.07 2158 |  Washington St.
1988  Carol Silva               =  -0.73      273  |   -0.23 1755 |   -0.49 2075 |   -2.55 1685 |  Bowling Green
1989  Carolina Williams         =  -0.73      268  |   -1.06 2493 |   +0.33 1257 |   +2.88 1247 |  New Hampshire
1990  Brooklin Dailey           =  -0.73      317  |   -0.78 2262 |   +0.05 1533 |   -3.05 1733 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Mya Jones                 =  -0.73      212  |   +0.54 1094 |   -1.27 2714 |   +0.35 1448 |  West Ga.
1992  Kinley Paterson           =  -0.73      170  |   +0.08 1470 |   -0.82 2386 |   -0.84 1542 |  USC Upstate
1993  Trinity Jones             =  -0.73      125  |   +0.36 1226 |   -1.09 2597 |   +0.13 1464 |  Cornell
1994  Skylar Durley             =  -0.73      219  |   -0.44 1970 |   -0.30 1883 |  -15.94 2612 |  Penn St.
1995  Ava Marr                  =  -0.73      240  |   -0.16 1688 |   -0.57 2156 |   +8.26  830 |  Fresno St.
1996  Emilia Dannebauer         =  -0.73       98  |   -0.17 1709 |   -0.56 2142 |   -3.74 1793 |  UAB
1997  Camille Wiley             =  -0.74      118  |   -1.04 2481 |   +0.30 1286 |  -24.18 2931 |  LIU
1998  Cherish Haywood           =  -0.74      251  |   -1.11 2521 |   +0.37 1204 |   -5.78 1964 |  Radford
1999  Nina Horvath              =  -0.74      155  |   -1.10 2514 |   +0.36 1218 |   -4.63 1873 |  East Texas A&M
2000  Layla Gold                =  -0.74      231  |   -0.49 2016 |   -0.25 1833 |  -12.15 2418 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Aniya Hubbard             =  -0.75      364  |   -0.09 1633 |   -0.65 2236 |   -7.24 2080 |  Troy
2002  Amani Williams            =  -0.75      103  |   -0.68 2180 |   -0.06 1636 |  -11.15 2357 |  ULM
2003  Terryauna Griffin         =  -0.75       96  |   -0.85 2316 |   +0.10 1498 |   -4.61 1869 |  UAB
2004  Erin Sellers              =  -0.75      145  |   -0.38 1923 |   -0.37 1955 |   -4.81 1887 |  Seattle U
2005  Madison Williams          =  -0.75      182  |   +0.34 1248 |   -1.09 2593 |   -4.30 1844 |  UIW
2006  Madison Ruff              =  -0.75      279  |   -1.43 2699 |   +0.68  933 |   -6.02 1983 |  Winthrop
2007  Gabriella Morales         =  -0.76      120  |   -0.28 1794 |   -0.47 2059 |  -10.36 2301 |  Jacksonville St.
2008  Michaela Hodge            =  -0.76       96  |   -0.28 1800 |   -0.47 2057 |   -6.27 2005 |  Hofstra
2009  Anika Hyland              =  -0.76      157  |   -1.05 2489 |   +0.29 1295 |   -8.02 2148 |  SFA
2010  Amelia Hobson             =  -0.76      263  |   +0.89  847 |   -1.65 2896 |   -6.07 1991 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Promise Njoku             =  -0.77      139  |   -1.64 2814 |   +0.87  783 |   +3.05 1231 |  UNCW
2012  Maeva Fotsa               =  -0.77      118  |   -0.29 1805 |   -0.48 2066 |   -9.49 2241 |  Robert Morris
2013  Jade Clack                =  -0.78      248  |   -0.56 2077 |   -0.21 1784 |  +11.79  633 |  Tulsa
2014  Liv Yergensen             =  -0.78      207  |   -1.59 2790 |   +0.82  819 |   -6.46 2025 |  Pacific
2015  Jada Cook                 =  -0.78      190  |   +0.01 1546 |   -0.79 2355 |   -1.17 1569 |  Stony Brook
2016  Zeynep Ozel               =  -0.78      349  |   -0.20 1725 |   -0.58 2164 |   -3.88 1806 |  Dartmouth
2017  Laura Hauge               =  -0.78      211  |   -0.27 1787 |   -0.50 2087 |   -2.03 1651 |  St. Thomas (MN)
2018  Isabella Ragone           =  -0.78      106  |   +0.02 1533 |   -0.81 2377 |  +15.49  494 |  Notre Dame
2019  Norah Gessert             =  -0.78      205  |   -0.40 1941 |   -0.38 1969 |   -4.54 1863 |  Creighton
2020  Tianna Knighton           =  -0.79      129  |   +0.38 1211 |   -1.16 2639 |  -22.30 2889 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Jada Leonard              =  -0.79      190  |   -0.83 2305 |   +0.04 1541 |   -7.54 2105 |  Youngstown St.
2022  Mearah Whitehead          =  -0.79      343  |   +0.37 1219 |   -1.16 2636 |   -9.09 2215 |  Wofford
2023  Kenaya Klintman           =  -0.79      352  |   -0.50 2020 |   -0.30 1882 |  -12.83 2453 |  Georgia St.
2024  Eva DeChent               =  -0.80      300  |   -0.47 1995 |   -0.33 1917 |   +0.11 1466 |  San Diego St.
2025  Maeve McErlane            =  -0.80      109  |   -0.88 2341 |   +0.07 1512 |   +5.94 1008 |  Colorado
2026  Aiyanna Culver            =  -0.80      117  |   +0.07 1481 |   -0.87 2435 |   -7.86 2135 |  ULM
2027  Angel Wilkinson           =  -0.80      225  |   -1.83 2917 |   +1.02  670 |  -13.20 2474 |  Grambling
2028  Akilah Shelton            =  -0.81      219  |   -1.55 2772 |   +0.74  880 |   -3.16 1742 |  Bethune-Cookman
2029  Madison Bob               =  -0.81      238  |   +0.25 1323 |   -1.06 2575 |   -0.45 1508 |  George Mason
2030  Karris Allen              =  -0.81      318  |   +0.23 1337 |   -1.05 2563 |  -14.76 2557 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Valencia Fontenelle-Posso =  -0.81      251  |   -0.55 2061 |   -0.26 1849 |  -13.57 2488 |  McNeese
2032  Otaifo Esenabhalu         =  -0.81      220  |   -0.98 2415 |   +0.16 1430 |   +1.19 1383 |  North Texas
2033  Avery Cooper              =  -0.82      106  |   -0.11 1647 |   -0.71 2285 |   -8.01 2147 |  Creighton
2034  Drew Alexander            =  -0.82      113  |   -0.16 1690 |   -0.66 2244 |  -12.75 2449 |  N.C. A&T
2035  Taylor Smith              =  -0.82      303  |   -0.04 1586 |   -0.78 2348 |   -0.70 1529 |  Gonzaga
2036  Elle Blatchford           =  -0.82      230  |   +0.23 1343 |   -1.05 2566 |   -6.37 2015 |  North Florida
2037  Sophia Pearl              =  -0.82      329  |   +0.33 1252 |   -1.15 2630 |   +6.81  947 |  Furman
2038  Braylee Winfrey           =  -0.82      301  |   +0.12 1431 |   -0.94 2483 |   -6.13 1994 |  SFA
2039  Jenna Hopp                =  -0.83      197  |   -0.32 1836 |   -0.51 2090 |   -0.67 1528 |  South Dakota
2040  Millie Perry              =  -0.83      150  |   +0.02 1540 |   -0.85 2411 |   -5.13 1914 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Shakirah Edwards          =  -0.83      301  |   -1.12 2527 |   +0.29 1301 |   -8.07 2157 |  Troy
2042  Idaysia Mercer            =  -0.83      165  |   -0.29 1807 |   -0.54 2124 |  -10.50 2312 |  Longwood
2043  Emory Klatt               =  -0.83      242  |   +0.51 1111 |   -1.34 2753 |  -11.86 2402 |  Kent St.
2044  Tyja Beans                =  -0.83      140  |   +0.20 1370 |   -1.04 2557 |   -9.56 2248 |  Col. of Charleston
2045  Laura Molnárová           =  -0.84      119  |   +0.15 1412 |   -0.98 2516 |  -18.93 2752 |  LIU
2046  Camiah Muldrow            =  -0.84      115  |   +0.19 1382 |   -1.02 2547 |   -7.25 2082 |  App State
2047  Savannah McGowan          =  -0.84      133  |   -0.35 1889 |   -0.49 2073 |   -5.62 1952 |  St. Thomas (MN)
2048  Savanna Jones             =  -0.84      179  |   -0.63 2132 |   -0.22 1791 |   +1.74 1339 |  Seton Hall
2049  Alena Fusetti             =  -0.85      231  |   -0.38 1913 |   -0.47 2056 |   -7.60 2110 |  Mercyhurst
2050  Nevaeh Wingate            =  -0.85      185  |   -2.32 3053 |   +1.48  412 |   -8.34 2179 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Nuria Ausaverri           =  -0.85      112  |   -0.25 1769 |   -0.60 2180 |   +1.18 1384 |  Boston College
2052  Dahni Suggs               =  -0.85      123  |   -0.81 2289 |   -0.04 1625 |  -16.44 2630 |  Norfolk St.
2053  Clara Koulibaly           =  -0.85      139  |   -0.65 2157 |   -0.20 1767 |   -3.49 1771 |  Wichita St.
2054  Esther Kursite            =  -0.85      216  |   -0.89 2348 |   +0.03 1544 |  -14.51 2540 |  South Alabama
2055  Gabby Scott               =  -0.85      121  |   +0.47 1140 |   -1.32 2743 |   -4.26 1839 |  UMBC
2056  Nia Chima                 =  -0.86      259  |   -1.08 2502 |   +0.22 1374 |   -1.37 1583 |  UMass Lowell
2057  Finley van Bree           =  -0.86      168  |   -0.81 2292 |   -0.05 1627 |   +0.45 1438 |  Western Caro.
2058  Janna Vogelaar            =  -0.86      281  |   -0.40 1940 |   -0.46 2048 |   -6.04 1985 |  Col. of Charleston
2059  Anna Bassett              =  -0.87      214  |   -1.09 2508 |   +0.22 1367 |   -3.98 1812 |  UC Davis
2060  Lanaijha Johnson          =  -0.87      180  |   -0.77 2257 |   -0.10 1662 |   -7.85 2134 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  LAKIARA ALEXANDER         =  -0.87      302  |   -0.34 1862 |   -0.53 2113 |  -10.46 2309 |  Tennessee St.
2062  Ava Markowski             =  -0.87      265  |   -0.33 1848 |   -0.54 2123 |   -9.37 2235 |  Omaha
2063  Reagan Sipla              =  -0.87      292  |   -0.47 1996 |   -0.40 1986 |   -6.18 1998 |  IU Indy
2064  Laila Tull                =  -0.87      177  |   -0.87 2340 |   +0.00 1573 |  -17.36 2677 |  Gardner-Webb
2065  Samari Bankhead           =  -0.87      256  |   +1.46  543 |   -2.33 3077 |   -2.85 1715 |  Seton Hall
2066  Maria Anais Rodriguez     =  -0.87      219  |   -0.66 2167 |   -0.21 1775 |   -2.68 1698 |  Xavier
2067  Micaela Carter            =  -0.87      393  |   +0.32 1259 |   -1.19 2659 |   -9.57 2250 |  Kansas City
2068  Emma Bryant               =  -0.87      118  |   -2.03 2982 |   +1.15  588 |   -4.58 1866 |  Idaho St.
2069  Destiny Robinson          =  -0.87      159  |   -0.47 1998 |   -0.40 1989 |   -4.21 1835 |  Toledo
2070  Abigail Holtman           =  -0.88      320  |   -0.78 2265 |   -0.10 1663 |   -0.81 1538 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Hayden Hearst             =  -0.88      112  |   +0.25 1318 |   -1.13 2614 |  +10.28  705 |  Texas St.
2072  Alanna Tatum              =  -0.88      138  |   -0.72 2214 |   -0.16 1730 |   -4.38 1850 |  ETSU
2073  Jaidyn Elam               =  -0.88      117  |   -0.88 2345 |   +0.00 1577 |   -3.82 1799 |  Arkansas St.
2074  Anaya Karriem             =  -0.88      184  |   -0.77 2256 |   -0.11 1677 |   -9.56 2249 |  N.C. A&T
2075  Kennedi Alexander         =  -0.88      264  |   -0.08 1625 |   -0.80 2368 |   -6.34 2013 |  Lamar University
2076  Emilie Beggs              =  -0.89      100  |   +0.37 1213 |   -1.26 2709 |   +0.41 1442 |  San Francisco
2077  Karma Wynn                =  -0.89      221  |   -0.51 2028 |   -0.38 1966 |  -13.62 2489 |  Northwestern St.
2078  Rania Curry               =  -0.90      160  |   -0.53 2041 |   -0.37 1956 |   -9.78 2266 |  N.C. A&T
2079  Alena Cofield             =  -0.90      147  |   -0.31 1831 |   -0.58 2166 |   -5.80 1965 |  Rider
2080  Dani Guedet               =  -0.90      259  |   -0.19 1721 |   -0.71 2289 |  -10.04 2280 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Milagros Morell           =  -0.90      218  |   +0.06 1504 |   -0.96 2492 |  -10.16 2290 |  Oakland
2082  Mame Kane                 =  -0.90      162  |   -1.12 2530 |   +0.22 1375 |  -28.17 3034 |  Texas Southern
2083  Kendal Brueggen           =  -0.90      196  |   -0.48 2003 |   -0.42 2007 |   +0.28 1451 |  Missouri St.
2084  Madison Ayers             =  -0.91      266  |   -0.26 1774 |   -0.64 2230 |  -14.99 2571 |  Southeast Mo. St.
2085  Cristina Osazuwa          =  -0.91      174  |   -0.66 2164 |   -0.24 1822 |   +4.96 1079 |  Kansas St.
2086  Zyriah Price              =  -0.91      137  |   -0.43 1968 |   -0.47 2058 |   -8.81 2202 |  Hawaii
2087  Madyson Elliott           =  -0.91      190  |   -0.10 1642 |   -0.81 2374 |  -11.54 2384 |  Kennesaw St.
2088  Giselle Grant             =  -0.91      162  |   -1.79 2895 |   +0.88  777 |   -4.74 1881 |  Iona
2089  Ari Turla                 =  -0.91      101  |   +0.05 1513 |   -0.96 2497 |  -11.10 2352 |  FGCU
2090  Amiyah Donaldson          =  -0.91      131  |   -1.59 2787 |   +0.67  935 |   -8.19 2163 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Erica King                =  -0.91      263  |   -0.40 1942 |   -0.51 2096 |   -6.83 2057 |  Youngstown St.
2092  Jasmine Mckay             =  -0.92      248  |   -0.99 2426 |   +0.07 1516 |   -9.96 2275 |  New Haven
2093  Sa'lah Hemingway          =  -0.92      256  |   -0.21 1735 |   -0.71 2287 |   -5.51 1942 |  Howard
2094  Teyahna Bond              =  -0.92      155  |   +0.02 1542 |   -0.94 2482 |  -12.43 2428 |  Hawaii
2095  Danielle Bennett          =  -0.93      157  |   -0.49 2017 |   -0.43 2019 |   -4.18 1832 |  Nicholls
2096  Mallory McQuietor         =  -0.93      268  |   -0.13 1663 |   -0.79 2361 |  -13.34 2479 |  Denver
2097  Audrey Shields            =  -0.93      146  |   -0.50 2026 |   -0.43 2011 |   -8.06 2156 |  Providence
2098  Sira Diarra               =  -0.93      103  |   -0.98 2424 |   +0.06 1525 |   -6.02 1982 |  Robert Morris
2099  Olivia Vick               =  -0.93      141  |   +0.55 1078 |   -1.49 2827 |  -13.85 2505 |  Merrimack
2100  Taylor Barner             =  -0.94      200  |   -0.26 1775 |   -0.67 2261 |   -6.42 2022 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Cam Ward                  =  -0.94      240  |   +0.45 1155 |   -1.39 2772 |  -10.68 2324 |  Jacksonville St.
2102  Celaine Ricco             =  -0.94      127  |   -1.03 2474 |   +0.09 1502 |   +8.58  811 |  Syracuse
2103  Brooklyn Fely             =  -0.94      296  |   -0.13 1656 |   -0.81 2383 |   -3.37 1754 |  Southern Utah
2104  Ella Kreuzer              =  -0.94      228  |   -0.06 1609 |   -0.88 2442 |   -5.40 1936 |  Bucknell
2105  JoJo Nworie               =  -0.94      218  |   -0.69 2186 |   -0.26 1838 |  -11.66 2391 |  Pacific
2106  Camryn O'Neil             =  -0.94      225  |   -0.64 2148 |   -0.30 1888 |  -15.25 2585 |  Jackson St.
2107  Chloe Parker              =  -0.94      144  |   -0.39 1931 |   -0.55 2130 |   -3.45 1766 |  Air Force
2108  April Edwards             =  -0.94      208  |   -0.38 1916 |   -0.56 2146 |   -4.51 1862 |  Howard
2109  Caydence Hadley           =  -0.94      354  |   +0.51 1117 |   -1.45 2804 |   +2.36 1286 |  Siena
2110  Brooke Murrell            =  -0.95      269  |   -0.97 2405 |   +0.02 1556 |  -14.35 2528 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Lucy Aherne               =  -0.95      133  |   -0.57 2084 |   -0.38 1965 |  -14.38 2529 |  Saint Mary's (CA)
2112  Anja Djukic               =  -0.95      245  |   -0.76 2246 |   -0.19 1764 |   -4.07 1821 |  Coastal Carolina
2113  Kailah Correa             =  -0.95      131  |   -0.70 2200 |   -0.25 1828 |   -1.50 1602 |  Monmouth
2114  Maddie Fitzpatrick        =  -0.95      383  |   -0.63 2131 |   -0.33 1915 |   -8.60 2193 |  Maine
2115  Alex Brown                =  -0.95      137  |   -1.19 2571 |   +0.24 1352 |   -1.03 1560 |  Stony Brook
2116  Marley Long               =  -0.96      166  |   -0.55 2066 |   -0.40 1987 |   -4.59 1867 |  William & Mary
2117  Carly Sweazie             =  -0.96      119  |   -0.53 2040 |   -0.43 2020 |   -2.85 1717 |  NJIT
2118  T'yana Todd               =  -0.96      299  |   +0.25 1324 |   -1.21 2672 |   +0.72 1414 |  Grand Canyon
2119  Nika Lokica               =  -0.96      365  |   +0.65 1017 |   -1.61 2876 |   -1.41 1592 |  Purdue Fort Wayne
2120  Anilys Rolon              =  -0.96      230  |   -0.63 2133 |   -0.33 1923 |   -6.80 2055 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Jayla Williams            =  -0.96      149  |   -1.67 2833 |   +0.70  907 |   -7.69 2121 |  Creighton
2122  Brooklyn Vaughn           =  -0.96      319  |   +0.06 1492 |   -1.03 2553 |   -8.65 2197 |  Loyola Chicago
2123  Ta'Niyah Davis            =  -0.97      140  |   +0.21 1362 |   -1.18 2645 |   -7.20 2078 |  Arkansas St.
2124  Lucia Sotelo Miguez       =  -0.97      106  |   -1.15 2552 |   +0.18 1410 |   -5.60 1948 |  VCU
2125  Ema Karim                 =  -0.97      240  |   -0.34 1861 |   -0.63 2218 |   -2.76 1704 |  Hofstra
2126  Na-kyah Williams          =  -0.97      239  |   -1.18 2564 |   +0.21 1385 |  -11.08 2348 |  Central Conn. St.
2127  Addison Godby             =  -0.97      232  |   -1.75 2879 |   +0.78  853 |  -15.05 2573 |  Stetson
2128  Alanna Neale              =  -0.97      317  |   +0.34 1241 |   -1.32 2739 |   -0.71 1531 |  Seattle U
2129  Olivia Tredrea            =  -0.97      153  |   -0.31 1830 |   -0.66 2248 |   -7.14 2073 |  North Ala.
2130  KP Parr                   =  -0.97       99  |   -0.31 1823 |   -0.67 2254 |  -31.34 3079 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Teriyah McFadden          =  -0.97      287  |   -1.84 2921 |   +0.87  786 |  -12.05 2415 |  LIU
2132  Angelina Pelayo           =  -0.98      169  |   -0.60 2115 |   -0.38 1964 |  -11.25 2364 |  Wofford
2133  Maci Hess                 =  -0.98       96  |   -1.26 2621 |   +0.28 1307 |  -14.97 2569 |  Utah Tech
2134  Grace O'Sullivan          =  -0.98      318  |   +0.37 1216 |   -1.35 2758 |   +1.63 1347 |  Princeton
2135  Sravya Janapati           =  -0.98      154  |   -0.34 1876 |   -0.64 2226 |   -7.35 2088 |  Brown
2136  Va'Nyah Otey              =  -0.98      205  |   -0.59 2099 |   -0.40 1981 |  -12.62 2440 |  Central Conn. St.
2137  Stephie Salumu            =  -0.99      254  |   -1.54 2770 |   +0.55 1052 |  -16.17 2622 |  Northwestern St.
2138  Peyton Hoblock            =  -0.99      186  |   -1.00 2441 |   +0.01 1570 |   -5.34 1933 |  Dartmouth
2139  Naomi Wilson              =  -0.99       95  |   -1.97 2962 |   +0.98  708 |  -25.86 2986 |  Merrimack
2140  Osadebamwen Igbinedion Om =  -0.99      216  |   -1.30 2636 |   +0.30 1285 |  -11.04 2341 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Gentry Baldwin            =  -0.99      417  |   +0.03 1523 |   -1.03 2550 |  -12.68 2442 |  Oral Roberts
2142  Erika Mace                =  -1.00      363  |   -0.63 2136 |   -0.37 1957 |   -8.81 2203 |  San Jose St.
2143  Ophir Weintraub           =  -1.00      171  |   -1.72 2857 |   +0.72  896 |  -16.60 2643 |  FDU
2144  Ruth Banjoko              =  -1.00      195  |   +0.05 1508 |   -1.06 2574 |  -18.91 2749 |  Ark.-Pine Bluff
2145  Nicole Melious            =  -1.00      382  |   +1.01  766 |   -2.01 3015 |   +2.02 1312 |  Siena
2146  Keshia Vitalicio          =  -1.00      113  |   -0.43 1964 |   -0.57 2155 |   -7.21 2079 |  Lehigh
2147  Klea Kaci                 =  -1.00      151  |   -0.56 2069 |   -0.45 2033 |   -2.26 1666 |  Wichita St.
2148  Nadia Bernard             =  -1.00      155  |   -0.78 2266 |   -0.22 1797 |   -7.75 2127 |  CSUN
2149  MG Talle                  =  -1.00      308  |   -0.79 2275 |   -0.21 1782 |   +1.84 1325 |  Dayton
2150  Kelian Cedano             =  -1.01      235  |   -0.31 1825 |   -0.70 2270 |   -4.62 1870 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Karis Thomas              =  -1.01      258  |   -0.15 1678 |   -0.85 2424 |   -2.00 1647 |  Purdue Fort Wayne
2152  Tiarna Chambers-Desmond   =  -1.01      142  |   -1.09 2510 |   +0.08 1508 |   -6.29 2006 |  UNC Greensboro
2153  Taylor Ross               =  -1.01      179  |   +0.54 1096 |   -1.55 2848 |   -8.92 2207 |  UTSA
2154  Mariyah Brown             =  -1.01      120  |   -0.13 1662 |   -0.88 2438 |  -17.05 2663 |  Jacksonville
2155  Alondra Lizama            =  -1.01      117  |   +0.05 1507 |   -1.06 2577 |  -20.81 2824 |  Northern Ariz.
2156  Jovana Spasovski          =  -1.01      179  |   -0.92 2374 |   -0.09 1653 |   -9.25 2224 |  Tarleton St.
2157  Hildur Gunnsteinsdóttir   =  -1.01      258  |   -0.42 1955 |   -0.59 2177 |   -6.90 2062 |  Boston U.
2158  Kira-May Filemu           =  -1.01      217  |   -0.59 2095 |   -0.43 2015 |   -6.70 2047 |  CSUN
2159  Elauni Bennett            =  -1.02      302  |   +0.32 1258 |   -1.34 2754 |  -11.12 2354 |  Kansas City
2160  Dagny Slomack             =  -1.02      181  |   -0.37 1910 |   -0.65 2238 |   +2.77 1260 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Alejandra Rioja           =  -1.03      180  |   +0.47 1144 |   -1.49 2829 |  -17.81 2703 |  Niagara
2162  Da'Brya Clark             =  -1.03      216  |   -1.02 2469 |   -0.01 1590 |   -2.67 1696 |  Charlotte
2163  Lauren Wright             =  -1.03      185  |   -0.79 2277 |   -0.24 1818 |   -9.66 2255 |  American
2164  Tatiana Collazo           =  -1.03      186  |   -1.68 2836 |   +0.64  964 |   -4.78 1883 |  UTEP
2165  Ify Nwaobi                =  -1.04      218  |   -1.10 2516 |   +0.06 1524 |   -8.32 2175 |  Liberty
2166  Sanyiah Littlejohn        =  -1.04      141  |   -0.34 1880 |   -0.70 2269 |  -11.27 2366 |  Delaware
2167  Jada Mills                =  -1.04      137  |   -0.92 2370 |   -0.13 1691 |  -19.27 2764 |  Saint Peter's
2168  Jamiria Jones             =  -1.05      290  |   -1.49 2732 |   +0.44 1150 |   -0.97 1555 |  Ga. Southern
2169  Frances Anyakudo          =  -1.05       98  |   -0.80 2285 |   -0.25 1832 |  -30.69 3073 |  Alcorn
2170  Ally Pape                 =  -1.06      156  |   -1.20 2575 |   +0.13 1461 |   -8.46 2185 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Fantasia James            =  -1.06      217  |   -1.24 2601 |   +0.17 1422 |   -3.02 1732 |  FIU
2172  Maria Mejia               =  -1.07      121  |   -0.99 2428 |   -0.08 1649 |  -17.02 2661 |  UC Riverside
2173  Jalyn Brown               =  -1.07      253  |   +0.51 1107 |   -1.58 2863 |   -2.60 1690 |  UT Arlington
2174  Shanaii Gamble            =  -1.07      292  |   -0.68 2176 |   -0.39 1976 |  -19.70 2783 |  Coppin St.
2175  Aaryn Battle              =  -1.07      249  |   -1.57 2779 |   +0.50 1090 |   -8.44 2184 |  Hampton
2176  Ryann Jennings            =  -1.07      307  |   +0.12 1432 |   -1.19 2658 |   -7.28 2083 |  Lehigh
2177  Zamyra Goode              =  -1.07      119  |   -0.17 1702 |   -0.90 2460 |   -7.56 2108 |  North Ala.
2178  Chloe Chard Peloquin      =  -1.07      142  |   -0.64 2144 |   -0.44 2023 |  -19.85 2790 |  UT Martin
2179  Maddie Heiss              =  -1.07      349  |   -0.12 1654 |   -0.95 2486 |  -10.16 2289 |  Wofford
2180  Alanah Pooler             =  -1.08      223  |   -0.78 2260 |   -0.30 1886 |  -11.16 2358 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Clarke Jackson            =  -1.08      270  |   -0.45 1980 |   -0.62 2207 |   -6.02 1981 |  Cornell
2182  Faith Walker              =  -1.08      188  |   -0.29 1810 |   -0.79 2351 |   -8.49 2186 |  Ball St.
2183  Danielle Cameron          =  -1.08      291  |   -0.45 1976 |   -0.63 2215 |   -5.98 1979 |  Youngstown St.
2184  Lilah Turnbull            =  -1.08      208  |   -1.97 2963 |   +0.89  773 |  -22.11 2881 |  Central Mich.
2185  Kali Barrett              =  -1.08       97  |   -1.47 2717 |   +0.38 1195 |   -1.49 1601 |  Cincinnati
2186  Nikola Zdenkova           =  -1.08      111  |   -0.28 1803 |   -0.80 2365 |  -19.35 2772 |  Saint Peter's
2187  Jermesha Frierson         =  -1.08      341  |   -0.95 2389 |   -0.13 1700 |   -2.03 1650 |  Arkansas St.
2188  Norah Clark               =  -1.08      310  |   -0.95 2394 |   -0.13 1695 |  -13.82 2503 |  Wyoming
2189  Cristina Jones            =  -1.09      354  |   +0.24 1333 |   -1.32 2741 |   -0.13 1482 |  Seattle U
2190  Kennedy Herrig            =  -1.09      137  |   -0.10 1643 |   -0.98 2515 |  -12.89 2457 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Monica Williams           =  -1.09      199  |   -2.09 2999 |   +1.00  692 |   -6.64 2043 |  Ohio
2192  Lisa Thompson             =  -1.09      212  |   -0.28 1796 |   -0.81 2381 |  -16.53 2638 |  Utah St.
2193  Fabiana Poindujour        =  -1.09      268  |   -0.56 2080 |   -0.53 2107 |   -8.32 2174 |  LIU
2194  Sophia LeGoullon          =  -1.10       96  |   -0.87 2334 |   -0.23 1803 |   -7.67 2116 |  William & Mary
2195  Jasmine Davis             =  -1.10      261  |   -0.49 2009 |   -0.61 2191 |  -18.20 2720 |  Ark.-Pine Bluff
2196  Ayianna Johnson           =  -1.10      157  |   -0.23 1753 |   -0.87 2429 |   +4.69 1099 |  Arkansas
2197  Helena Keane              =  -1.10      142  |   -1.09 2509 |   -0.01 1595 |   -0.20 1487 |  Yale
2198  Justus Fitzgerald         =  -1.10      124  |   -1.22 2591 |   +0.12 1477 |   -9.29 2228 |  Hampton
2199  Zhen Verburgt             =  -1.10      261  |   -0.89 2350 |   -0.21 1788 |   -8.71 2199 |  Ball St.
2200  Anna Becker               =  -1.11      343  |   -1.11 2523 |   +0.00 1574 |   -3.98 1811 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Kourtney Grossman         =  -1.11      249  |   -0.40 1943 |   -0.70 2283 |   +3.11 1227 |  Eastern Wash.
2202  Savannah Robinson-Holmes  =  -1.11      184  |   -1.38 2679 |   +0.27 1313 |   -6.04 1986 |  UNC Greensboro
2203  Taylor Derkack            =  -1.11      159  |   -0.35 1887 |   -0.76 2329 |   -4.89 1891 |  Massachusetts
2204  Ali'a Matavao             =  -1.11      121  |   -1.51 2752 |   +0.39 1187 |   -4.25 1838 |  LMU (CA)
2205  Delaney Arredondo         =  -1.11      145  |   -1.16 2554 |   +0.04 1536 |  -10.31 2297 |  Nevada
2206  Maleyni Tolliver          =  -1.11      202  |   -0.53 2047 |   -0.58 2163 |  -12.28 2421 |  San Jose St.
2207  Isa Grant                 =  -1.12      128  |   +0.56 1070 |   -1.68 2905 |  -11.24 2362 |  Navy
2208  Mya Skoff                 =  -1.12      383  |   -0.03 1579 |   -1.09 2594 |   -7.64 2115 |  Omaha
2209  London Harvey             =  -1.12      177  |   -1.73 2866 |   +0.61  984 |  -11.06 2343 |  Longwood
2210  Kaila Francis             =  -1.12      139  |   -1.47 2719 |   +0.35 1227 |  -11.92 2407 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Tyler Edwards             =  -1.12      202  |   -0.65 2153 |   -0.48 2060 |   -7.05 2066 |  Loyola Maryland
2212  Mackenzie Blackford       =  -1.12      290  |   -0.43 1963 |   -0.70 2271 |   -5.21 1920 |  Robert Morris
2213  Olivia Shaughnessy        =  -1.13      165  |   -2.14 3018 |   +1.02  679 |   -6.50 2028 |  Loyola Maryland
2214  Maddison Krug             =  -1.13      116  |   -1.47 2718 |   +0.34 1241 |  -10.53 2314 |  Lafayette
2215  Ni'Rah Clark              =  -1.13      168  |   -0.72 2216 |   -0.41 2000 |  -11.10 2351 |  Eastern Mich.
2216  Sydne Tolbert             =  -1.13      349  |   +0.07 1490 |   -1.20 2669 |   -0.10 1479 |  West Ga.
2217  Zanai Barnett-Gay         =  -1.13      333  |   -0.38 1922 |   -0.75 2320 |   -5.96 1978 |  Navy
2218  Jalei Pillow              =  -1.14      260  |   +0.92  828 |   -2.06 3027 |   -8.28 2170 |  FGCU
2219  Mildred Dibua             =  -1.14      294  |   -1.22 2586 |   +0.08 1509 |   -2.88 1721 |  East Carolina
2220  Bria Watkins              =  -1.14      277  |   -0.82 2298 |   -0.31 1901 |   -1.86 1632 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kylie Marshall            =  -1.14      190  |   -1.49 2743 |   +0.35 1223 |   +4.04 1156 |  Southern Miss.
2222  Evelini Smith             =  -1.14      166  |   +0.62 1035 |   -1.76 2936 |   -2.66 1694 |  Oregon St.
2223  Shaneka Campbell          =  -1.14      100  |   +0.35 1237 |   -1.49 2826 |   -1.55 1607 |  Richmond
2224  Tess Wiczek               =  -1.14      277  |   +0.66 1012 |   -1.80 2949 |  -11.59 2388 |  Lipscomb
2225  Aina Perez Mesquida       =  -1.15      227  |   -0.91 2362 |   -0.24 1816 |   -3.84 1803 |  Rider
2226  Taliah Martin             =  -1.15      132  |   -0.39 1926 |   -0.76 2328 |  -13.21 2475 |  Troy
2227  Jailah Pelly              =  -1.15      274  |   +0.00 1554 |   -1.15 2631 |  -16.86 2654 |  Ark.-Pine Bluff
2228  Cameron McNamara          =  -1.15      277  |   -0.67 2169 |   -0.48 2063 |   +4.28 1133 |  Bryant
2229  Jayda Queeley             =  -1.15      104  |   -0.71 2210 |   -0.44 2024 |   -2.58 1688 |  San Francisco
2230  Christa Ramos             =  -1.15      100  |   -0.76 2249 |   -0.39 1972 |  -17.57 2689 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Isis Johnson-Musah        =  -1.15      201  |   -1.31 2641 |   +0.16 1438 |   -4.05 1818 |  Charlotte
2232  Makiah Asidanya           =  -1.15      133  |   -1.13 2535 |   -0.02 1601 |   -4.06 1820 |  UC Irvine
2233  Breah Franks              =  -1.15      127  |   -0.85 2317 |   -0.30 1892 |  -11.84 2401 |  Queens (NC)
2234  Skyler Walker             =  -1.15      170  |   -1.41 2693 |   +0.26 1333 |  -21.65 2859 |  Stonehill
2235  Lexi Sepulveda            =  -1.16      186  |   -0.45 1978 |   -0.71 2288 |  -14.68 2554 |  Southern Ind.
2236  Aminata Sowe              =  -1.16      346  |   -0.66 2160 |   -0.50 2084 |   -4.46 1857 |  Louisiana
2237  Jordanna Schrecker        =  -1.16      254  |   -1.65 2825 |   +0.49 1093 |   -9.69 2259 |  Sacred Heart
2238  Amaya Harris              =  -1.16      315  |   -0.63 2135 |   -0.53 2112 |  -18.46 2731 |  N.C. Central
2239  Hannah Moss               =  -1.16      200  |   -0.16 1693 |   -1.00 2528 |   +1.01 1396 |  Western Caro.
2240  Kaylani Polk              =  -1.16      195  |   -0.35 1891 |   -0.81 2380 |  -15.99 2613 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Rose Azmoudeh             =  -1.16      298  |   -0.18 1710 |   -0.99 2521 |   -7.51 2100 |  Boston U.
2242  Chania Price              =  -1.16      265  |   -0.67 2172 |   -0.50 2080 |   +0.51 1432 |  North Texas
2243  Madison Carlton           =  -1.17      200  |   -0.15 1675 |   -1.02 2544 |   +2.22 1296 |  Houston
2244  Arionna Patterson         =  -1.17      212  |   -0.15 1676 |   -1.02 2545 |   -9.16 2219 |  Louisiana
2245  Faith Acker               =  -1.17      174  |   -0.20 1729 |   -0.97 2502 |   -8.58 2191 |  SFA
2246  Juju Leroux               =  -1.18      289  |   -0.85 2319 |   -0.33 1918 |   -7.74 2125 |  Fla. Atlantic
2247  Linda Amaning             =  -1.18      155  |   -1.00 2444 |   -0.18 1749 |   -9.72 2261 |  Central Ark.
2248  Micah O'Dell              =  -1.18      369  |   -1.36 2664 |   +0.18 1416 |   -2.51 1682 |  Mercer
2249  Talia Kemp                =  -1.18      289  |   -0.82 2297 |   -0.36 1940 |  -16.22 2624 |  Little Rock
2250  Deena Holmes              =  -1.19      110  |   -0.42 1957 |   -0.77 2333 |  -24.87 2958 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Parris Parham             =  -1.19      334  |   -1.00 2438 |   -0.19 1763 |   +0.44 1440 |  West Ga.
2252  Kasey Bretones            =  -1.19      306  |   -0.00 1558 |   -1.19 2650 |   -6.23 2003 |  Marist
2253  Carys Roy                 =  -1.19      179  |   -0.31 1832 |   -0.88 2437 |  -17.14 2668 |  Saint Peter's
2254  Jaida Redwine             =  -1.19      318  |   -1.83 2916 |   +0.64  966 |  -14.40 2531 |  South Alabama
2255  Asianae Nicholson         =  -1.20      189  |   -0.98 2423 |   -0.21 1786 |  -25.00 2961 |  Alabama A&M
2256  Jarahle Daniels           =  -1.20      256  |   -1.37 2668 |   +0.17 1424 |   -1.94 1640 |  Bethune-Cookman
2257  Payton Dulin              =  -1.20      217  |   +0.25 1327 |   -1.44 2796 |  -11.57 2387 |  Quinnipiac
2258  MD Ntambue                =  -1.20      357  |   -1.01 2456 |   -0.18 1753 |   -9.78 2267 |  Loyola Chicago
2259  Amber Scalia              =  -1.20      211  |   -0.97 2412 |   -0.22 1799 |   +5.01 1075 |  Miami (OH)
2260  Sophi Hutchison           =  -1.21      120  |   -1.49 2734 |   +0.28 1309 |  -11.27 2365 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ella Corry                =  -1.21      306  |   +0.12 1434 |   -1.33 2745 |   -8.93 2209 |  Buffalo
2262  Norah Moo                 =  -1.21      289  |   -0.49 2008 |   -0.72 2306 |   -6.32 2010 |  UNLV
2263  Kaylen Reed               =  -1.22      358  |   -0.04 1587 |   -1.18 2646 |   -8.53 2189 |  Western Ill.
2264  Tracey Bershers           =  -1.22      225  |   +0.07 1489 |   -1.29 2723 |  -11.93 2408 |  Kennesaw St.
2265  Aysia Hinton              =  -1.22      318  |   -0.19 1723 |   -1.03 2554 |  -20.05 2800 |  N.C. Central
2266  Tatum Brown               =  -1.23      223  |   +0.02 1538 |   -1.25 2702 |   -9.16 2218 |  Jacksonville
2267  Taryn Bond                =  -1.23      149  |   -1.22 2589 |   -0.01 1592 |  -12.37 2425 |  Hawaii
2268  Molly O'Riordan           =  -1.23      299  |   -0.87 2336 |   -0.36 1951 |   -0.58 1518 |  Dayton
2269  Raven Sims                =  -1.24      232  |   +1.09  716 |   -2.33 3079 |  -13.43 2484 |  UT Martin
2270  Shyla Montgomery          =  -1.24      366  |   -1.12 2528 |   -0.12 1684 |   -4.91 1894 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Nia Coleman               =  -1.24      326  |   -0.28 1793 |   -0.96 2499 |  -10.46 2308 |  West Florida
2272  Dylan Swindle             =  -1.24      291  |   +0.47 1141 |   -1.71 2921 |   -6.06 1988 |  Cal St. Fullerton
2273  Lexi Blue                 =  -1.25      289  |   -0.52 2039 |   -0.72 2302 |   +1.24 1372 |  Northwestern
2274  Kristian Hieskill         =  -1.25      142  |   -0.53 2046 |   -0.71 2291 |  -13.07 2467 |  Tarleton St.
2275  Milly Sharp               =  -1.25      150  |   -0.36 1901 |   -0.89 2447 |   -2.67 1697 |  Boise St.
2276  Emerald Parker            =  -1.25      300  |   -1.14 2540 |   -0.11 1682 |   +3.63 1194 |  Texas A&M
2277  Lilly Thomas              =  -1.26      273  |   +0.64 1024 |   -1.89 2986 |  -11.40 2372 |  Quinnipiac
2278  Tabi Clark                =  -1.26      166  |   -1.66 2828 |   +0.41 1179 |   -5.22 1922 |  Utah Valley
2279  Allison Clarke            =  -1.26      289  |   +0.62 1034 |   -1.88 2981 |   +1.36 1359 |  LMU (CA)
2280  Elana Weisman             =  -1.26      298  |   -0.59 2104 |   -0.67 2253 |   -5.12 1912 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Alyssa Bartlett           =  -1.26      182  |   -1.47 2723 |   +0.21 1382 |   -3.83 1802 |  South Dakota
2282  Amanda Ajobiewe           =  -1.27      281  |   -0.70 2201 |   -0.56 2144 |   +1.93 1314 |  Georgetown
2283  Azalia Hoover             =  -1.27      103  |   -0.52 2036 |   -0.75 2315 |  -24.49 2940 |  Grambling
2284  Gracyn Gilliard           =  -1.27      125  |   -0.96 2401 |   -0.30 1890 |  -18.54 2734 |  Stanford
2285  Takeira Ramey             =  -1.27      172  |   -1.54 2766 |   +0.26 1321 |  -10.06 2281 |  Loyola Maryland
2286  Keke Butler               =  -1.27      221  |   -1.31 2639 |   +0.03 1543 |   -8.84 2204 |  Fla. Atlantic
2287  Madison Davis             =  -1.27      307  |   -0.11 1649 |   -1.16 2638 |   -7.76 2128 |  Western Ill.
2288  Diana Szakolczi           =  -1.28      262  |   -0.50 2022 |   -0.78 2343 |  -19.81 2789 |  Southeastern La.
2289  Ugne Sirtautaite          =  -1.28      231  |   -1.24 2599 |   -0.04 1622 |   -3.26 1747 |  Fordham
2290  Olivia Owens              =  -1.28      281  |   -0.46 1988 |   -0.82 2388 |   -1.89 1635 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  MORGAN.COCHRAN            =  -1.28      174  |   -1.98 2969 |   +0.70  916 |  -14.18 2521 |  South Carolina St.
2292  Jayda Holiman             =  -1.28       97  |   -0.75 2239 |   -0.53 2109 |  -14.08 2515 |  East Carolina
2293  Kendall Lacoste           =  -1.28      143  |   -0.84 2308 |   -0.45 2031 |  -13.78 2501 |  West Florida
2294  Lexi Carnegie             =  -1.29      166  |   -0.69 2189 |   -0.60 2179 |   -1.70 1623 |  Monmouth
2295  Elizabeth Johnson         =  -1.29      204  |   -1.52 2758 |   +0.23 1355 |  -14.62 2548 |  CSU Bakersfield
2296  Molly Driscoll            =  -1.29      258  |   -0.30 1817 |   -0.99 2520 |  -10.44 2305 |  American
2297  Zoey Rixter               =  -1.29      200  |   -1.15 2549 |   -0.14 1707 |   -9.27 2226 |  Hampton
2298  Jana Falsdottir           =  -1.29      285  |   -0.73 2222 |   -0.56 2143 |   -6.45 2024 |  Cal St. Fullerton
2299  Maddie Rice               =  -1.29      272  |   -0.04 1590 |   -1.25 2703 |   -0.60 1519 |  UMass Lowell
2300  Halle Dolliver            =  -1.30      349  |   -0.07 1616 |   -1.23 2689 |   -9.80 2268 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Torri James               =  -1.30      266  |   +0.13 1425 |   -1.43 2787 |   -4.67 1874 |  Western Ky.
2302  Tyana Walker              =  -1.30      300  |   -0.68 2183 |   -0.62 2199 |   +2.26 1294 |  Elon
2303  Erica Hall                =  -1.30      281  |   +0.25 1319 |   -1.55 2851 |  -10.65 2320 |  Mercyhurst
2304  Genesis Harris            =  -1.30      204  |   -1.92 2946 |   +0.61  980 |  -13.76 2498 |  Tennessee St.
2305  Giselle Eke               =  -1.30      114  |   +0.14 1415 |   -1.45 2800 |  -16.52 2637 |  West Florida
2306  Viktoria Ranisavljevic    =  -1.31      256  |   -1.05 2486 |   -0.26 1840 |   -3.39 1756 |  UAB
2307  Rylie Whitehair           =  -1.31      151  |   -0.01 1562 |   -1.30 2729 |  -18.28 2725 |  UTRGV
2308  Maraja Pass               =  -1.31      190  |   -0.16 1686 |   -1.15 2632 |  -11.71 2397 |  N.C. A&T
2309  Aikaterini Sotiria Yfanto =  -1.31      108  |   -1.09 2507 |   -0.23 1802 |  -24.77 2955 |  Georgia St.
2310  Nina Klep                 =  -1.31       98  |   -0.69 2185 |   -0.63 2212 |  -16.76 2648 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Raimi McCrary             =  -1.31      101  |   +0.16 1405 |   -1.47 2816 |   +0.01 1472 |  Abilene Christian
2312  Rachael Chilicki          =  -1.31      196  |   -0.21 1734 |   -1.11 2601 |  -23.49 2912 |  Mount St. Mary's
2313  Presly Samz               =  -1.32      188  |   -1.33 2650 |   +0.01 1567 |  -14.63 2550 |  Lipscomb
2314  Kaylyn Lelie              =  -1.33      137  |   -1.02 2468 |   -0.30 1893 |  -25.85 2985 |  Bellarmine
2315  Mariah Knight             =  -1.33      212  |   -0.54 2054 |   -0.79 2352 |  -17.69 2695 |  Georgia St.
2316  Khloe Miller              =  -1.33      163  |   -0.54 2057 |   -0.79 2353 |   -5.94 1977 |  Temple
2317  Kitali Youmans            =  -1.33      154  |   -1.06 2491 |   -0.28 1864 |  -18.21 2723 |  Chicago St.
2318  Jasmine Jordan            =  -1.33      120  |   -0.61 2118 |   -0.73 2308 |   -8.65 2196 |  Arkansas St.
2319  Autumn Simon              =  -1.33      133  |   -1.70 2850 |   +0.36 1212 |  -25.39 2976 |  Delaware St.
2320  Callie Levin              =  -1.34      294  |   +0.74  944 |   -2.08 3029 |  -16.75 2646 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kailey Starks             =  -1.34      267  |   -0.45 1974 |   -0.89 2451 |   -5.31 1930 |  Western Mich.
2322  Kyaija Stewart            =  -1.34      140  |   -1.10 2520 |   -0.23 1809 |  -18.09 2716 |  Presbyterian
2323  Riley Smith               =  -1.34       96  |   -1.70 2849 |   +0.35 1222 |  -27.19 3015 |  Central Mich.
2324  Niylia Wilkins            =  -1.34      172  |   -0.62 2130 |   -0.72 2299 |  -18.93 2751 |  Norfolk St.
2325  Amany Lopez               =  -1.34      166  |   -2.10 3004 |   +0.76  873 |  -15.23 2584 |  UNC Asheville
2326  Tiauna King               =  -1.35      264  |   -0.50 2019 |   -0.85 2423 |   -7.91 2139 |  Troy
2327  Kiyah Lewis               =  -1.35      132  |   -0.24 1757 |   -1.12 2610 |   -3.57 1777 |  Ga. Southern
2328  Elise Hill                =  -1.35      198  |   -2.06 2989 |   +0.70  909 |   -0.94 1553 |  SMU
2329  Cire Worley               =  -1.35      326  |   -1.07 2499 |   -0.29 1872 |  -15.77 2603 |  Norfolk St.
2330  Meghan Murray             =  -1.36      235  |   +0.85  873 |   -2.21 3057 |   -4.07 1825 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kimora Smith              =  -1.36      124  |   -0.97 2407 |   -0.39 1973 |  -16.76 2647 |  South Carolina St.
2332  Kendall Scott             =  -1.36      144  |   -0.64 2150 |   -0.72 2297 |  -17.00 2659 |  Delaware
2333  Kimora Berry              =  -1.36      149  |   -0.85 2321 |   -0.51 2095 |  -15.93 2611 |  Niagara
2334  Valerie Norwood           =  -1.37      123  |   -1.52 2755 |   +0.15 1444 |  -11.74 2398 |  New Mexico
2335  Wesleigh Fergsuon         =  -1.37      160  |   +0.01 1544 |   -1.38 2768 |  -18.97 2753 |  Mount St. Mary's
2336  Keira Hudson              =  -1.37      219  |   -1.46 2713 |   +0.09 1505 |   -4.07 1824 |  USC Upstate
2337  Mylee Guinn               =  -1.37      135  |   -1.63 2809 |   +0.26 1323 |   +5.73 1027 |  Rice
2338  Carrington Davis          =  -1.37       96  |   -0.78 2269 |   -0.59 2168 |   -9.65 2254 |  UC Davis
2339  N'Kiyah Burge             =  -1.37      143  |   -0.71 2211 |   -0.66 2247 |   -7.68 2120 |  UIW
2340  Noa Lopez Tallon          =  -1.37      232  |   -1.09 2506 |   -0.29 1870 |   -7.61 2111 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Anna McCarn               =  -1.38      146  |   -1.21 2582 |   -0.17 1737 |  -18.82 2743 |  Lindenwood
2342  Sidni Middleton           =  -1.38      247  |   -1.06 2496 |   -0.32 1905 |  -13.02 2461 |  UT Martin
2343  Emma Heaney               =  -1.38      129  |   -1.40 2689 |   +0.02 1563 |  -10.17 2291 |  Lafayette
2344  Molly Mescall             =  -1.39      169  |   -1.87 2935 |   +0.49 1103 |  -10.49 2311 |  Canisius
2345  Shelcie LeBlanc           =  -1.39      207  |   -0.68 2184 |   -0.70 2281 |   -4.50 1859 |  Nicholls
2346  Josefine Enander          =  -1.39      258  |   -0.91 2367 |   -0.48 2064 |   -6.92 2063 |  McNeese
2347  Ellie Taylor              =  -1.39      190  |   -0.28 1797 |   -1.11 2605 |  -14.54 2542 |  Utah Tech
2348  Kennedy Moore             =  -1.40      156  |   -0.43 1967 |   -0.96 2500 |  -14.67 2552 |  Montana
2349  Siena Guttadauro          =  -1.40      215  |   +0.65 1018 |   -2.04 3018 |   -6.51 2029 |  Weber St.
2350  Asa Wolfram               =  -1.40      162  |   -0.66 2165 |   -0.73 2312 |   -4.29 1843 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Olivia Flynn              =  -1.40      215  |   -0.16 1685 |   -1.24 2696 |   -7.41 2092 |  IU Indy
2352  Amaya Robinson            =  -1.40      162  |   +0.95  808 |   -2.35 3083 |   -2.97 1728 |  Duquesne
2353  Peyton Bradley            =  -1.40      274  |   +0.06 1502 |   -1.46 2810 |   -3.06 1734 |  UAB
2354  Maia Rhay                 =  -1.41      148  |   -0.80 2280 |   -0.61 2193 |  -11.38 2371 |  Utah Tech
2355  Sydnie Rodriguez          =  -1.41      279  |   -0.59 2103 |   -0.82 2393 |  -10.06 2282 |  San Jose St.
2356  Laura Di Stefano          =  -1.41      158  |   -1.57 2778 |   +0.15 1441 |   +8.16  839 |  Tulsa
2357  Tia Bryant                =  -1.42      124  |   -0.80 2282 |   -0.62 2200 |  -23.52 2914 |  Gardner-Webb
2358  Kayden Clark              =  -1.42      234  |   -0.14 1666 |   -1.28 2722 |  -16.13 2619 |  Le Moyne
2359  Averie Harding            =  -1.43      173  |   -0.12 1653 |   -1.30 2733 |   -2.85 1716 |  New Hampshire
2360  Maci Rhoades              =  -1.43      172  |   -0.70 2202 |   -0.72 2305 |  -15.33 2588 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Ella Averill              =  -1.43      174  |   -1.43 2700 |   -0.00 1584 |   -3.83 1801 |  Fordham
2362  Nevaeh Williams           =  -1.43      190  |   -1.53 2764 |   +0.10 1495 |  -20.90 2828 |  Central Mich.
2363  Laura Martinez            =  -1.43      272  |   +0.24 1336 |   -1.67 2900 |  -12.67 2441 |  McNeese
2364  Gloria Tony               =  -1.44      216  |   -1.19 2572 |   -0.25 1825 |   -6.89 2061 |  UNC Greensboro
2365  Allison Schwertner        =  -1.44      273  |   -0.77 2254 |   -0.67 2260 |   -8.00 2146 |  Boston U.
2366  Tali Fa'i                 =  -1.44      132  |   -1.37 2669 |   -0.08 1646 |   -2.79 1708 |  Sacramento St.
2367  Teaira Kelley             =  -1.44      327  |   -0.47 1994 |   -0.98 2509 |  -10.72 2326 |  New Haven
2368  Nal'La Bennett            =  -1.45      261  |   -1.80 2898 |   +0.35 1232 |  -11.67 2392 |  Longwood
2369  Falon Bedke               =  -1.45      117  |   -2.24 3040 |   +0.79  848 |   -1.20 1573 |  Chattanooga
2370  Maddie Moody              =  -1.45      229  |   +0.18 1394 |   -1.63 2882 |   -3.15 1740 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Constanza Aravena         =  -1.46      179  |   -1.14 2541 |   -0.32 1902 |  -12.69 2444 |  Valparaiso
2372  Macy Wike                 =  -1.46      122  |   +0.29 1283 |   -1.75 2930 |   -5.93 1974 |  USC Upstate
2373  Denika Lightbourne        =  -1.46      285  |   -0.18 1714 |   -1.28 2721 |   -7.74 2126 |  FGCU
2374  Dalanna Carter            =  -1.47      327  |   -0.06 1606 |   -1.41 2778 |   -6.19 1999 |  Old Dominion
2375  Shaila Forman             =  -1.47      274  |   -0.33 1847 |   -1.14 2622 |   -9.66 2256 |  Lamar University
2376  Tegan Young               =  -1.47      156  |   -0.96 2402 |   -0.51 2089 |   -9.02 2212 |  UC Davis
2377  Paulina Reichenauer       =  -1.47      113  |   -0.89 2353 |   -0.58 2161 |  -15.17 2581 |  Queens (NC)
2378  Emma Kirby                =  -1.47      270  |   -1.67 2834 |   +0.20 1396 |   -8.92 2208 |  Sacred Heart
2379  Ashari Cassell            =  -1.48      193  |   -0.53 2042 |   -0.95 2485 |   -9.72 2260 |  Cal St. Fullerton
2380  Trinity Vance             =  -1.48      271  |   +0.08 1476 |   -1.56 2853 |   -6.33 2012 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Tasha Chudy               =  -1.48      164  |   +0.32 1261 |   -1.80 2947 |  -14.05 2514 |  Lafayette
2382  Aubrey Cook               =  -1.48      113  |   -1.68 2837 |   +0.20 1395 |  -19.37 2773 |  Utah Tech
2383  Keiryn McGuff             =  -1.48      112  |   -0.86 2325 |   -0.63 2209 |   -3.35 1753 |  San Francisco
2384  Alahnna Simpson           =  -1.49      233  |   -1.12 2532 |   -0.36 1953 |  -18.40 2729 |  Eastern Ill.
2385  Jessica Borders           =  -1.49      102  |   -0.70 2194 |   -0.79 2358 |  -21.22 2841 |  UTRGV
2386  Nykira Arrington          =  -1.49      149  |   -1.17 2559 |   -0.32 1909 |  -13.03 2462 |  Queens (NC)
2387  Shaine Parker             =  -1.50      216  |   -1.93 2953 |   +0.44 1146 |  -20.49 2814 |  Southeastern La.
2388  Mya Zaccagnini            =  -1.50      176  |   +0.55 1082 |   -2.05 3019 |   -9.53 2247 |  Iona
2389  Karson Martin             =  -1.50      417  |   -0.29 1806 |   -1.20 2671 |   -4.31 1845 |  Tennessee Tech
2390  Devyn Quigley             =  -1.50      360  |   +0.34 1246 |   -1.84 2969 |  -17.78 2700 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Katie Duncan              =  -1.51      194  |   -0.32 1845 |   -1.19 2657 |  -10.52 2313 |  New Mexico
2392  Liz Murphy                =  -1.52      106  |   -0.33 1853 |   -1.19 2651 |   -9.33 2231 |  UT Arlington
2393  Audrey Bhesania           =  -1.52      186  |   -1.22 2588 |   -0.30 1884 |  -14.83 2558 |  Saint Mary's (CA)
2394  Shiloh Kalenga            =  -1.52      258  |   -0.09 1632 |   -1.43 2786 |  -13.92 2507 |  Kansas City
2395  Leyla Minor               =  -1.52      216  |   -1.24 2603 |   -0.28 1867 |   -6.65 2044 |  UNC Greensboro
2396  Mimi Moon                 =  -1.52      108  |   -0.92 2373 |   -0.60 2184 |  -11.12 2353 |  Cal St. Fullerton
2397  Lexi Primus               =  -1.52      305  |   -0.38 1912 |   -1.15 2625 |  -13.36 2480 |  Lipscomb
2398  Meg Lucas                 =  -1.52      347  |   -0.57 2082 |   -0.96 2493 |   -9.25 2225 |  Buffalo
2399  Eve Blagrove              =  -1.53      224  |   -0.35 1881 |   -1.18 2648 |  -13.11 2471 |  San Jose St.
2400  Paula Pique               =  -1.53      395  |   -0.48 2001 |   -1.05 2570 |   -1.41 1591 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Zahra King                =  -1.53      289  |   -0.72 2217 |   -0.81 2382 |   +1.71 1342 |  SMU
2402  Angela Le Faou            =  -1.53      214  |   -0.53 2043 |   -1.00 2529 |  -12.84 2456 |  Loyola Chicago
2403  Riley Milausnic           =  -1.53      116  |   -1.65 2818 |   +0.12 1479 |  -18.40 2728 |  UNC Asheville
2404  Amiyah Ferguson           =  -1.53      186  |   -2.34 3055 |   +0.80  835 |   -2.45 1679 |  Bethune-Cookman
2405  Anna Hamilton             =  -1.54      285  |   -1.04 2477 |   -0.50 2083 |  -22.72 2903 |  Northern Ky.
2406  Mecca Alexander           =  -1.54      124  |   -0.95 2387 |   -0.59 2175 |  -22.52 2895 |  Cal Poly
2407  Mani Piljevic             =  -1.54      270  |   -0.34 1879 |   -1.20 2665 |   -7.70 2122 |  Fla. Atlantic
2408  Kamryn Kitchen            =  -1.54      309  |   +0.02 1536 |   -1.56 2856 |   -2.46 1680 |  Coastal Carolina
2409  Mia Nicastro              =  -1.54      330  |   -0.34 1878 |   -1.20 2668 |   -9.01 2211 |  Western Ill.
2410  Mya Hamilton              =  -1.55      183  |   -0.58 2088 |   -0.97 2506 |   -9.31 2230 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Caroline Thiel            =  -1.55      103  |   -0.85 2318 |   -0.70 2272 |   -9.58 2252 |  Charlotte
2412  Desi Taylor               =  -1.55      205  |   -0.93 2380 |   -0.61 2196 |  -20.40 2808 |  UMES
2413  Anna Lassan               =  -1.55      136  |   -0.69 2188 |   -0.86 2426 |  -10.66 2321 |  Detroit Mercy
2414  Hailey Jackson            =  -1.55      330  |   +0.03 1530 |   -1.58 2861 |   -1.99 1646 |  UAB
2415  Noelia Mourino            =  -1.55      151  |   -1.14 2538 |   -0.42 2002 |   -2.53 1683 |  San Francisco
2416  Hannah Wallace            =  -1.55      156  |   -1.47 2721 |   -0.08 1650 |  -11.93 2409 |  Sam Houston
2417  Nisaa Muhammad            =  -1.56      148  |   -1.15 2550 |   -0.41 1999 |   -7.81 2131 |  UT Arlington
2418  Sara Barhoum              =  -1.56      236  |   -0.45 1977 |   -1.11 2606 |  -17.16 2669 |  Portland St.
2419  Jenna Twedt               =  -1.56      209  |   +0.26 1308 |   -1.83 2960 |  -21.21 2838 |  UNI
2420  Mya Cotto                 =  -1.56      312  |   -1.55 2773 |   -0.01 1594 |  -16.58 2641 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Lauren Gerken             =  -1.56      331  |   -0.04 1589 |   -1.53 2842 |   -3.29 1748 |  Bowling Green
2422  Chelsea Dike              =  -1.57      100  |   -0.98 2416 |   -0.59 2173 |  -13.69 2494 |  East Carolina
2423  Abby Duchscherer          =  -1.57      120  |   -0.43 1969 |   -1.13 2617 |  -19.12 2756 |  North Dakota
2424  Kristina Rakotobe         =  -1.57      202  |   -0.99 2434 |   -0.58 2159 |   -7.37 2090 |  UNC Greensboro
2425  Petra Bozan               =  -1.57      323  |   -0.31 1827 |   -1.26 2708 |  -17.04 2662 |  Penn St.
2426  Carley Voce               =  -1.57       95  |   -1.36 2665 |   -0.21 1789 |  -17.81 2704 |  Lafayette
2427  Mathis Dritz              =  -1.58      104  |   -0.91 2368 |   -0.67 2256 |  -10.00 2277 |  Columbia
2428  Lucy Hood                 =  -1.58      147  |   -0.34 1871 |   -1.24 2695 |   -4.38 1847 |  ETSU
2429  Kamora Morgan             =  -1.59      244  |   -1.02 2464 |   -0.57 2154 |  -15.84 2605 |  Morehead St.
2430  Amerie Flowers            =  -1.59      232  |   -0.24 1763 |   -1.35 2757 |   -9.34 2232 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Zoe Mesuch                =  -1.60      393  |   +0.41 1177 |   -2.01 3016 |   -7.52 2102 |  Navy
2432  Tea Cleante               =  -1.60      192  |   -1.97 2966 |   +0.37 1203 |   +5.04 1074 |  Kansas St.
2433  Amina Traore              =  -1.61      292  |   -0.56 2081 |   -1.04 2558 |   -1.58 1611 |  Marquette
2434  Jazlyn Powell             =  -1.61      101  |   -0.65 2156 |   -0.96 2494 |  -22.69 2902 |  Lindenwood
2435  Cici Hernandez            =  -1.61      305  |   -0.22 1745 |   -1.39 2774 |   -8.22 2166 |  Mercyhurst
2436  Elizaveta Filchagina      =  -1.61      106  |   -0.51 2031 |   -1.10 2600 |  -16.04 2616 |  Washington St.
2437  Meegan Fahy               =  -1.61      300  |   -0.63 2142 |   -0.98 2513 |   -2.41 1675 |  Purdue Fort Wayne
2438  Jasmine Matthews          =  -1.61      250  |   +0.22 1355 |   -1.83 2964 |   -5.60 1949 |  Nicholls
2439  Hailee Brennen            =  -1.61       99  |   -0.83 2306 |   -0.78 2349 |  -13.11 2469 |  IU Indy
2440  India McMahon             =  -1.62      111  |   -0.98 2420 |   -0.64 2221 |  -16.71 2644 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Makayla Minshall          =  -1.62      210  |   -0.57 2086 |   -1.05 2571 |  -15.07 2575 |  Queens (NC)
2442  Keileen Thompson-Edwards  =  -1.62      117  |   -1.47 2720 |   -0.15 1720 |  -34.11 3109 |  N.C. Central
2443  Addison Klosterbuer       =  -1.63      174  |   -0.99 2435 |   -0.63 2214 |  -14.90 2562 |  North Dakota
2444  Mydrea Moore              =  -1.63      287  |   -1.40 2691 |   -0.22 1800 |  -14.59 2547 |  CSU Bakersfield
2445  Chrishawn Coleman         =  -1.63      314  |   -0.48 2002 |   -1.15 2626 |  -12.76 2450 |  Kansas City
2446  Kiera Neal                =  -1.63      143  |   -1.18 2565 |   -0.45 2037 |   -7.18 2076 |  Bethune-Cookman
2447  Rosalie Mercille          =  -1.63      344  |   -0.16 1687 |   -1.47 2815 |  -10.87 2332 |  Loyola Chicago
2448  Kayla Lee                 =  -1.63      117  |   -0.80 2283 |   -0.84 2406 |  -10.29 2296 |  Bethune-Cookman
2449  Olivia Smith              =  -1.64      308  |   -1.24 2607 |   -0.39 1977 |   -8.08 2159 |  IU Indy
2450  Somah Kamara              =  -1.64      385  |   -0.71 2207 |   -0.93 2471 |  -13.38 2481 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Taylor Johnson            =  -1.64      134  |   -1.01 2450 |   -0.63 2216 |  -23.77 2924 |  Central Mich.
2452  Audrey Chen               =  -1.64      196  |   -0.69 2192 |   -0.95 2487 |   -9.98 2276 |  Cornell
2453  Emily Monson              =  -1.64      271  |   -0.53 2048 |   -1.11 2604 |  -10.93 2337 |  Jacksonville St.
2454  Carley Hamilton           =  -1.65      153  |   -0.27 1781 |   -1.38 2769 |  -18.87 2747 |  McNeese
2455  Jolie Bonderer            =  -1.65      203  |   -1.85 2927 |   +0.20 1393 |  -20.54 2817 |  Southeast Mo. St.
2456  Laryn Scott               =  -1.66      264  |   -0.83 2302 |   -0.83 2402 |   -5.25 1926 |  Nicholls
2457  Zia-Daye Anderson         =  -1.66      311  |   +0.14 1413 |   -1.80 2952 |   -3.72 1788 |  Boise St.
2458  Kaylee Ward               =  -1.66      198  |   -0.26 1773 |   -1.40 2777 |  -16.54 2639 |  Oral Roberts
2459  Kelyn Johnson             =  -1.66      140  |   -0.60 2108 |   -1.07 2581 |  -20.96 2831 |  Evansville
2460  Carlotta Cocuzza          =  -1.66      164  |   -0.64 2145 |   -1.03 2551 |   -9.76 2263 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Destiny Macharia          =  -1.66      126  |   -0.45 1973 |   -1.22 2679 |   +6.33  976 |  Butler
2462  Evelyn Freeman            =  -1.67      176  |   -0.41 1948 |   -1.26 2705 |  -10.75 2327 |  Tennessee Tech
2463  Inés Monteagudo           =  -1.67      166  |   +0.10 1455 |   -1.77 2937 |  -12.01 2411 |  Boston U.
2464  Haya Abdel Aal            =  -1.67      122  |   -1.43 2701 |   -0.24 1811 |  -28.65 3046 |  Bellarmine
2465  Saniah Tyler              =  -1.67      225  |   -1.80 2899 |   +0.13 1466 |  -14.42 2534 |  Lindenwood
2466  Hana Abdel Aal            =  -1.67      204  |   -0.68 2181 |   -0.99 2523 |  -24.55 2942 |  Bellarmine
2467  Jasmine Perry             =  -1.67      236  |   +0.08 1473 |   -1.76 2933 |  -12.52 2434 |  Loyola Chicago
2468  Jordan Meulemans          =  -1.68      301  |   +0.04 1520 |   -1.71 2920 |   -5.31 1931 |  Marquette
2469  Rylie Beers               =  -1.68      133  |   -1.49 2730 |   -0.20 1769 |  -17.38 2678 |  Belmont
2470  Mason Borcherding         =  -1.69      134  |   -0.87 2333 |   -0.82 2390 |   -8.34 2180 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Karen Nimo                =  -1.69      331  |   -1.22 2587 |   -0.47 2055 |  -20.39 2807 |  Coppin St.
2472  Mikaylah Manley           =  -1.69      139  |   -0.61 2124 |   -1.08 2590 |  -11.63 2390 |  Louisiana
2473  Saoirse Smart             =  -1.69      114  |   -1.09 2512 |   -0.60 2182 |  -22.55 2898 |  Presbyterian
2474  Brenae Jones-Grant        =  -1.69      230  |   -1.47 2724 |   -0.22 1794 |  -12.04 2413 |  Queens (NC)
2475  Audia Young               =  -1.69      100  |   -0.39 1929 |   -1.30 2732 |  -12.12 2417 |  Charlotte
2476  Sophie Buzzard            =  -1.70      272  |   -0.36 1903 |   -1.33 2748 |   -0.58 1517 |  Seattle U
2477  Feryal Defne Atli         =  -1.70      242  |   +0.18 1385 |   -1.88 2978 |   -9.38 2236 |  App State
2478  Kamrah Banks              =  -1.70      129  |   -1.51 2753 |   -0.19 1756 |  -23.56 2918 |  Penn St.
2479  Madison Watts             =  -1.70      263  |   -0.77 2253 |   -0.93 2474 |  -21.24 2842 |  Northern Ariz.
2480  Zoe Richardson            =  -1.70      129  |   -1.80 2902 |   +0.10 1494 |  -10.01 2278 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Sini Luukkonen            =  -1.70      309  |   -0.68 2178 |   -1.03 2552 |  -13.95 2508 |  Kent St.
2482  Ebba Zalamans             =  -1.70      204  |   -0.41 1946 |   -1.30 2728 |  -14.53 2541 |  West Florida
2483  Julia Hall                =  -1.71      270  |   -0.46 1990 |   -1.25 2699 |   -8.62 2195 |  IU Indy
2484  Makylah Moore             =  -1.71      289  |   -0.32 1839 |   -1.39 2775 |  -18.84 2746 |  UMES
2485  Achol Agok                =  -1.72      322  |   -2.14 3017 |   +0.42 1166 |   -3.34 1750 |  UMass Lowell
2486  Rissi Smith               =  -1.72      107  |   -0.37 1911 |   -1.35 2756 |  -25.19 2972 |  Stonehill
2487  Tuana Coskun              =  -1.72      293  |   -1.54 2768 |   -0.18 1752 |   -5.15 1917 |  East Carolina
2488  Gianna Nichols            =  -1.72      334  |   -0.31 1822 |   -1.42 2783 |  -16.44 2629 |  Le Moyne
2489  Mylee Stiefel             =  -1.73      166  |   -1.14 2539 |   -0.59 2174 |  -14.94 2567 |  Western Ill.
2490  Kateri Poole              =  -1.73      172  |   -0.97 2410 |   -0.75 2322 |   +3.74 1184 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Zoe Guice                 =  -1.73      240  |   -0.51 2030 |   -1.22 2684 |  -18.44 2730 |  Eastern Mich.
2492  Olivia Grgicevich Lassey  =  -1.73      302  |   -0.58 2091 |   -1.15 2628 |   -9.80 2269 |  Manhattan
2493  Payton Rechlicz           =  -1.73      379  |   -0.70 2204 |   -1.03 2555 |   -7.94 2141 |  Milwaukee
2494  Pearson McVay             =  -1.73      114  |   -1.73 2863 |   -0.01 1591 |  -22.21 2885 |  Little Rock
2495  Juliana Aragon            =  -1.74      308  |   +0.70  980 |   -2.44 3097 |   -6.51 2032 |  Cal St. Fullerton
2496  Ashanti Dias              =  -1.74      189  |   -0.67 2171 |   -1.07 2584 |  -21.02 2835 |  Long Beach St.
2497  Ari Mason                 =  -1.74      194  |   -0.97 2406 |   -0.77 2338 |  -19.99 2798 |  LSU New Orleans
2498  Kayla Stidham             =  -1.74      133  |   -1.23 2596 |   -0.51 2092 |   -6.56 2035 |  Bowling Green
2499  Kimora Hughes             =  -1.74      226  |   -2.07 2996 |   +0.33 1258 |  -10.14 2288 |  Troy
2500  Charlotte Abraham         =  -1.75      344  |   -1.14 2543 |   -0.61 2189 |   -7.64 2114 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Carla Baguda              =  -1.75      130  |   -1.29 2633 |   -0.46 2045 |  -21.65 2860 |  Samford
2502  Katie Criswell            =  -1.75      218  |   -0.99 2433 |   -0.76 2325 |  -12.99 2460 |  Belmont
2503  Stephanie Utomi           =  -1.75      299  |   -1.48 2727 |   -0.27 1861 |   -5.28 1927 |  Detroit Mercy
2504  Kamryn McLaurin           =  -1.75      240  |   -1.77 2888 |   +0.02 1557 |  -18.91 2750 |  UTRGV
2505  Riley Rismiller           =  -1.76      222  |   -0.59 2102 |   -1.17 2641 |  -16.72 2645 |  Kent St.
2506  Shariah Baynes            =  -1.76      235  |   -1.14 2547 |   -0.61 2195 |   -3.52 1775 |  UMBC
2507  Lena Walz                 =  -1.76      308  |   -1.44 2704 |   -0.32 1906 |   -8.77 2201 |  Mercyhurst
2508  Taniya Lawson             =  -1.76      240  |   -1.63 2810 |   -0.13 1694 |  -32.46 3089 |  Southern U.
2509  Sophie Alexander          =  -1.77      104  |   -1.86 2931 |   +0.10 1499 |   -9.94 2273 |  Bowling Green
2510  Liana Salamone            =  -1.77      326  |   -1.35 2659 |   -0.42 2004 |  -12.23 2420 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Yonta Vaughn              =  -1.77      282  |   -0.49 2014 |   -1.28 2718 |  -29.38 3057 |  Morgan St.
2512  Kaylin Jackson            =  -1.77      183  |   -1.58 2784 |   -0.19 1757 |   -1.56 1610 |  SMU
2513  Hayden Kaut               =  -1.77      125  |   +0.06 1491 |   -1.84 2965 |  -14.04 2513 |  Montana
2514  Chloe Gannon              =  -1.77      183  |   -0.35 1883 |   -1.42 2785 |  -17.91 2708 |  Southern Ind.
2515  Kendall Mosley            =  -1.77      109  |   -1.46 2712 |   -0.32 1903 |   -8.59 2192 |  North Texas
2516  Claudia Crespo Sanchez    =  -1.78      161  |   -1.01 2453 |   -0.76 2331 |  -25.45 2978 |  Merrimack
2517  Rebecca Moors             =  -1.78      231  |   -0.34 1864 |   -1.44 2794 |  -11.23 2361 |  Hawaii
2518  Aeris Macon               =  -1.79      198  |   -0.91 2365 |   -0.88 2439 |  -20.22 2802 |  Grambling
2519  Anyra Wilson              =  -1.79      367  |   -1.08 2503 |   -0.71 2290 |   -4.92 1895 |  Nicholls
2520  Leila Nunez               =  -1.79      343  |   -1.19 2573 |   -0.59 2178 |  -11.90 2404 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Lara Langermann           =  -1.79      388  |   -0.79 2271 |   -1.00 2531 |   -5.83 1966 |  UAlbany
2522  Taler Thornton            =  -1.80      255  |   -1.66 2826 |   -0.14 1710 |  -16.46 2632 |  Jackson St.
2523  Eva Love                  =  -1.80      157  |   -1.38 2677 |   -0.42 2010 |   -5.48 1940 |  Air Force
2524  Dylan Mogel               =  -1.81       97  |   -0.74 2233 |   -1.07 2582 |   -6.12 1993 |  Seattle U
2525  Page Greenburg            =  -1.81      168  |   -0.79 2274 |   -1.02 2543 |   -9.18 2221 |  Robert Morris
2526  Trista Whitney            =  -1.81       96  |   -0.28 1792 |   -1.53 2844 |  -23.29 2911 |  UMES
2527  Ashantay Noble            =  -1.81      218  |   -1.86 2930 |   +0.05 1530 |  -14.54 2543 |  Queens (NC)
2528  Tyra Robinson             =  -1.81      164  |   -1.39 2686 |   -0.42 2006 |  -11.48 2381 |  SIUE
2529  Bailey Breen              =  -1.81      133  |   -1.24 2608 |   -0.57 2153 |  -21.35 2848 |  Maine
2530  Charlotte Adams-Lopez     =  -1.81      323  |   -0.29 1811 |   -1.52 2838 |   -6.34 2014 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Dru Carlton               =  -1.81      289  |   +1.06  735 |   -2.87 3138 |  -22.99 2905 |  Morgan St.
2532  Breayah Jefferson         =  -1.81      140  |   -0.88 2347 |   -0.93 2473 |  -22.35 2892 |  Morehead St.
2533  Kensley Feltner           =  -1.82      372  |   -0.34 1865 |   -1.48 2822 |  -13.71 2496 |  Morehead St.
2534  Senoj Jones               =  -1.82      314  |   -1.65 2819 |   -0.17 1739 |  -16.12 2618 |  Little Rock
2535  Tylissa Henderson         =  -1.82      247  |   -0.51 2032 |   -1.31 2737 |  -19.85 2791 |  Grambling
2536  Rayne Durant              =  -1.82      293  |   -1.36 2666 |   -0.46 2047 |   -7.77 2129 |  Howard
2537  Jana Nogues               =  -1.83      343  |   -1.42 2697 |   -0.40 1990 |  -11.36 2369 |  Valparaiso
2538  Lexi Castator             =  -1.83      240  |   -0.40 1934 |   -1.44 2793 |   -3.72 1789 |  USC Upstate
2539  Lana Korićanac            =  -1.83      144  |   -1.20 2577 |   -0.63 2217 |  -18.36 2727 |  Eastern Ill.
2540  Joi Johnson               =  -1.83      150  |   -0.95 2391 |   -0.88 2445 |  -19.73 2784 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Olivia Young              =  -1.84      376  |   -1.53 2765 |   -0.30 1891 |   -5.69 1959 |  Brown
2542  Acacia Hayes              =  -1.84      218  |   -1.50 2746 |   -0.34 1926 |  -22.48 2894 |  Utah St.
2543  Tyla Heard                =  -1.84      353  |   -1.17 2563 |   -0.66 2250 |  -11.07 2346 |  Akron
2544  Violet McNece             =  -1.84      273  |   -1.63 2808 |   -0.21 1778 |  -15.00 2572 |  Lindenwood
2545  Eszter Turi               =  -1.84      127  |   -0.84 2314 |   -1.00 2526 |  -28.94 3049 |  Saint Peter's
2546  Avril Smith               =  -1.85      301  |   -0.03 1581 |   -1.81 2956 |  -11.47 2380 |  Omaha
2547  Bojana Radnjic            =  -1.85      246  |   -1.98 2974 |   +0.14 1458 |   -4.37 1846 |  Idaho St.
2548  Alexis Davis              =  -1.85      228  |   -1.34 2654 |   -0.51 2088 |  -17.58 2690 |  Norfolk St.
2549  Samiya Jones              =  -1.85      154  |   -1.03 2473 |   -0.82 2392 |  -15.11 2578 |  Belmont
2550  Deborah Orianegbena       =  -1.85      318  |   -0.04 1594 |   -1.81 2954 |  -16.03 2615 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Alexa Washington          =  -1.86      257  |   -1.31 2640 |   -0.55 2128 |   -7.53 2103 |  North Florida
2552  Elliott Jessup            =  -1.86      172  |   -1.19 2574 |   -0.66 2249 |  -14.63 2549 |  Alabama St.
2553  Alyssa Bowen              =  -1.86      143  |   -0.60 2106 |   -1.26 2711 |  -19.57 2779 |  Utah Tech
2554  Emmanuelle Kaldjob        =  -1.86      185  |   -0.99 2425 |   -0.87 2434 |  -24.45 2939 |  Chicago St.
2555  Atreonia Garner           =  -1.86      110  |   -1.62 2804 |   -0.24 1819 |  -22.13 2882 |  Little Rock
2556  Lily Espelet              =  -1.86      267  |   -0.85 2324 |   -1.01 2537 |  -14.69 2555 |  UT Martin
2557  Ava Lamonica              =  -1.86      379  |   -1.52 2756 |   -0.34 1927 |   -9.72 2262 |  Buffalo
2558  Asiah Baxter              =  -1.86      203  |   -1.26 2622 |   -0.60 2186 |   -9.47 2239 |  Ohio
2559  Jameela James             =  -1.87      132  |   -1.10 2518 |   -0.77 2339 |   -9.14 2217 |  Saint Louis
2560  Savannah Rowland          =  -1.88      159  |   -1.53 2763 |   -0.35 1928 |  -31.40 3080 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Paris Bass                =  -1.88      140  |   -2.36 3063 |   +0.47 1116 |  -22.25 2887 |  Chicago St.
2562  Jasmine Fearne            =  -1.88      174  |   +0.04 1515 |   -1.93 2994 |  -16.77 2650 |  Wright St.
2563  Kayla Lorenz              =  -1.88      243  |   -0.91 2364 |   -0.98 2510 |  -11.44 2376 |  San Jose St.
2564  Cadence Dykstra           =  -1.89      277  |   -2.17 3022 |   +0.28 1308 |  -14.56 2545 |  Lindenwood
2565  Maya Robinson             =  -1.89      104  |   -1.12 2526 |   -0.78 2341 |  -16.94 2657 |  Winthrop
2566  Jada Bates                =  -1.89      256  |   -0.75 2238 |   -1.14 2621 |  -11.71 2396 |  N.C. A&T
2567  Sophia Rampulla           =  -1.90      125  |   -0.75 2241 |   -1.15 2623 |  -15.85 2606 |  Milwaukee
2568  Katie Ledden              =  -1.90       95  |   -1.58 2783 |   -0.32 1908 |  -18.70 2739 |  Sacred Heart
2569  Kristen Kelly             =  -1.90      343  |   -1.61 2799 |   -0.29 1874 |  -18.12 2718 |  Merrimack
2570  MADDIE.PENNEY             =  -1.91      255  |   -0.89 2351 |   -1.01 2541 |  -15.62 2598 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Dakota Alston             =  -1.91      111  |   -1.64 2812 |   -0.27 1854 |  -29.95 3068 |  Morgan St.
2572  Gracie Kelsey             =  -1.91      222  |   +0.24 1334 |   -2.14 3045 |  -10.12 2286 |  New Mexico
2573  Jadyn Fife                =  -1.91      204  |   -0.45 1981 |   -1.46 2809 |   -9.50 2242 |  East Texas A&M
2574  Rachel Griffin            =  -1.91      158  |   -1.58 2782 |   -0.33 1922 |  -17.25 2673 |  Alabama St.
2575  Amijah Price              =  -1.91      300  |   -0.46 1984 |   -1.46 2808 |   -7.83 2132 |  Louisiana
2576  Danijela Kujovic          =  -1.91      176  |   -0.58 2093 |   -1.33 2746 |  -21.37 2849 |  Long Beach St.
2577  Jayleen Jones             =  -1.91      287  |   -0.46 1992 |   -1.45 2803 |  -20.97 2832 |  Coppin St.
2578  Megan Campbell            =  -1.91      169  |   +1.00  771 |   -2.92 3141 |  -17.00 2658 |  Wright St.
2579  Anya George               =  -1.92      289  |   -1.87 2936 |   -0.05 1630 |  -21.43 2850 |  Coppin St.
2580  Yolanda Floyd             =  -1.92      235  |   -0.80 2286 |   -1.12 2612 |  -18.09 2717 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Makayla Roberson          =  -1.93      289  |   -0.68 2182 |   -1.24 2698 |  -14.94 2566 |  Samford
2582  Kamryn Grant              =  -1.93      206  |   -1.45 2707 |   -0.48 2069 |  -16.83 2653 |  Florida A&M
2583  Graecyn Parahi            =  -1.93      216  |   -1.34 2657 |   -0.59 2169 |  -17.14 2667 |  UC Riverside
2584  Ana Oliveira Dias         =  -1.93      273  |   -0.83 2307 |   -1.10 2599 |  -15.61 2597 |  Georgia St.
2585  Amber Furch               =  -1.93      159  |   -0.64 2146 |   -1.30 2727 |  -22.54 2897 |  Long Beach St.
2586  Sidney Smith              =  -1.94      164  |   -0.33 1856 |   -1.61 2875 |   -9.44 2238 |  Elon
2587  Maddie Kiper              =  -1.94      107  |   -2.11 3008 |   +0.17 1421 |  -22.99 2906 |  Kent St.
2588  Rhianna Battles           =  -1.94      171  |   -1.38 2675 |   -0.56 2145 |  -17.83 2705 |  Jackson St.
2589  Liv Blomkvist             =  -1.94      200  |   -1.20 2576 |   -0.74 2313 |  -17.18 2670 |  Wyoming
2590  Susan Fahnbulleh          =  -1.94      254  |   -1.17 2558 |   -0.78 2342 |  -21.99 2875 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Avery Knapp               =  -1.94      126  |   -0.84 2310 |   -1.11 2603 |  -25.00 2962 |  Cal Poly
2592  NyAsia McKelvey           =  -1.95      261  |   -2.35 3062 |   +0.41 1177 |  -13.79 2502 |  Central Conn. St.
2593  Alma Rashelbach           =  -1.95      141  |   -2.38 3069 |   +0.44 1152 |  -27.59 3022 |  Northern Ky.
2594  Kendall Sneed             =  -1.95      276  |   -1.28 2629 |   -0.67 2255 |   -5.85 1970 |  East Carolina
2595  Finley Kennedy            =  -1.95      297  |   -0.90 2359 |   -1.05 2564 |  -13.09 2468 |  West Florida
2596  Janette Aarnio            =  -1.95      427  |   +0.40 1186 |   -2.35 3084 |  -16.20 2623 |  UTRGV
2597  Kennedy Horton            =  -1.95      154  |   -0.95 2393 |   -1.00 2525 |  -21.59 2855 |  UT Martin
2598  Erin Edmonds              =  -1.95      296  |   -1.28 2631 |   -0.67 2257 |   -0.24 1491 |  New Hampshire
2599  Chloe Donnell             =  -1.96      229  |   -0.89 2349 |   -1.07 2583 |  -22.55 2899 |  Northwestern St.
2600  Mikayla Parks             =  -1.96      292  |   -0.34 1867 |   -1.62 2877 |   +4.95 1081 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Matilde Motta             =  -1.96      200  |   -1.64 2811 |   -0.32 1907 |  -15.39 2589 |  McNeese
2602  LeAire Nicks              =  -1.96      149  |   -1.73 2865 |   -0.23 1806 |  -21.61 2857 |  Norfolk St.
2603  Ne'vaeh Buntley           =  -1.96      247  |   -0.61 2122 |   -1.35 2755 |  -17.22 2671 |  Jackson St.
2604  Paige Lofing              =  -1.96      239  |   -0.09 1631 |   -1.87 2974 |  -12.70 2445 |  Montana
2605  Maddy Rendall             =  -1.96      117  |   +0.03 1528 |   -1.99 3012 |  -14.31 2527 |  West Florida
2606  Anna Campanelli           =  -1.97      197  |   -1.90 2943 |   -0.07 1641 |  -18.20 2722 |  Kent St.
2607  Avery Simmons             =  -1.97      122  |   -0.67 2175 |   -1.30 2726 |  -14.17 2520 |  Loyola Maryland
2608  Irene Asensio Mañosa      =  -1.97      153  |   -1.09 2513 |   -0.88 2443 |  -12.59 2437 |  Ohio
2609  Ryan Oldaker              =  -1.98      231  |   -1.76 2880 |   -0.22 1792 |   -9.78 2265 |  Marist
2610  Lexi Salazar              =  -1.98      221  |   -0.40 1933 |   -1.59 2870 |  -11.45 2377 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jessica Wangolo           =  -1.99      152  |   -1.00 2437 |   -0.99 2522 |  -20.83 2825 |  Le Moyne
2612  Ciona Wells               =  -1.99      199  |   -1.76 2881 |   -0.23 1805 |  -15.42 2591 |  North Dakota
2613  Carla Subirats            =  -1.99      243  |   -2.20 3030 |   +0.21 1380 |   -7.77 2130 |  UMass Lowell
2614  Da'Naya Ross              =  -2.00      351  |   +0.21 1356 |   -2.21 3059 |  -20.06 2801 |  Grambling
2615  Nalah Smith               =  -2.00      189  |   -1.74 2870 |   -0.25 1837 |  -12.05 2414 |  Brown
2616  Reneyia Pickering         =  -2.00      223  |   -0.54 2052 |   -1.46 2812 |  -11.19 2360 |  Lafayette
2617  Kelsey Langston           =  -2.00      230  |   -2.25 3041 |   +0.25 1346 |  -11.69 2395 |  Cornell
2618  Ophelia Powell            =  -2.00      106  |   -0.93 2378 |   -1.07 2587 |  -21.90 2869 |  Wyoming
2619  Kambili Nelson            =  -2.01      155  |   -1.18 2567 |   -0.83 2398 |  -23.81 2927 |  Mississippi Val.
2620  Brooke Paquette           =  -2.01      311  |   -1.66 2827 |   -0.35 1934 |  -22.00 2876 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Gia Powell                =  -2.01      284  |   -1.26 2623 |   -0.75 2314 |   -7.72 2124 |  Brown
2622  Emily VanTimmeren         =  -2.01      196  |   -1.45 2709 |   -0.56 2140 |   -9.52 2245 |  Western Mich.
2623  Cece McNair               =  -2.01      182  |   -0.62 2129 |   -1.39 2773 |  -12.70 2446 |  Milwaukee
2624  Draya Wacker              =  -2.01      111  |   -0.37 1905 |   -1.65 2892 |  -11.57 2386 |  Weber St.
2625  McKenna Hoyt              =  -2.01       96  |   -0.83 2301 |   -1.19 2652 |  -21.45 2851 |  Longwood
2626  Kyra Taylor               =  -2.01      123  |   -1.83 2915 |   -0.19 1759 |  -15.10 2577 |  Winthrop
2627  Morane Dossou             =  -2.02      225  |   +0.06 1493 |   -2.08 3028 |   -6.76 2053 |  UT Arlington
2628  Jawelle Daquin            =  -2.02      155  |   -1.84 2919 |   -0.18 1748 |  -27.36 3017 |  Central Mich.
2629  Maya Zilbershlag          =  -2.02      158  |   -1.29 2632 |   -0.73 2310 |   -3.20 1744 |  Purdue
2630  Kylie Morris              =  -2.02      162  |   -0.76 2251 |   -1.26 2706 |  -16.52 2636 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Hannah Richardson         =  -2.03      154  |   -0.28 1798 |   -1.74 2929 |  -19.21 2760 |  Lipscomb
2632  Kate McGinnis             =  -2.03      176  |   -0.20 1727 |   -1.83 2963 |  -14.92 2564 |  Belmont
2633  Ava Miller                =  -2.03      120  |   -2.59 3106 |   +0.56 1045 |   -8.36 2182 |  South Dakota
2634  Cece Bonner               =  -2.04      293  |   -0.20 1726 |   -1.84 2967 |  -13.41 2482 |  Oakland
2635  Meioshe Mason             =  -2.04      199  |   -0.81 2293 |   -1.23 2691 |  -19.29 2765 |  Eastern Ill.
2636  Riley Stoker              =  -2.04      113  |   -0.41 1950 |   -1.63 2884 |  -12.83 2455 |  App State
2637  Kyra Webb                 =  -2.05      152  |   -1.81 2907 |   -0.24 1817 |  -12.39 2426 |  Hawaii
2638  Dalayja Hurt-Floyd        =  -2.05      186  |   -1.98 2973 |   -0.07 1639 |  -36.54 3119 |  Southern U.
2639  Sarah Baker               =  -2.05      199  |   -1.44 2703 |   -0.61 2194 |  -10.93 2336 |  Youngstown St.
2640  Kyara Champagne           =  -2.05      211  |   -0.36 1900 |   -1.69 2910 |  -26.47 3000 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Malohni Warren            =  -2.06      189  |   -1.03 2476 |   -1.02 2546 |  -17.25 2674 |  CSU Bakersfield
2642  Missy Nuku                =  -2.06      238  |   -2.49 3094 |   +0.44 1151 |  -12.19 2419 |  Sacred Heart
2643  Jade Hamilton-Gill        =  -2.06      197  |   -0.99 2427 |   -1.07 2588 |  -26.85 3008 |  Chicago St.
2644  Ava Thomas                =  -2.06      218  |   -0.65 2155 |   -1.41 2781 |  -13.32 2478 |  Quinnipiac
2645  Laniah Davis              =  -2.06      154  |   -1.40 2692 |   -0.66 2242 |  -13.13 2472 |  NIU
2646  Kiara Williams            =  -2.07      241  |   -1.17 2562 |   -0.90 2457 |  -11.68 2394 |  La Salle
2647  Jayci Allen               =  -2.07      329  |   -0.81 2290 |   -1.26 2712 |   -6.51 2031 |  Indiana St.
2648  Jarius Powers             =  -2.07      227  |   -1.80 2900 |   -0.27 1860 |  -15.56 2594 |  Lindenwood
2649  Jizelle James             =  -2.07      146  |   -2.10 3003 |   +0.02 1554 |  -16.44 2631 |  Norfolk St.
2650  Ndeye Sokhna Konteye      =  -2.09       96  |   -1.57 2777 |   -0.52 2100 |  -17.71 2698 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jesstynie Scott           =  -2.09      246  |   -1.33 2648 |   -0.77 2334 |  -12.96 2458 |  Longwood
2652  Comari Mitchell           =  -2.09      149  |   -2.39 3072 |   +0.30 1288 |   -9.39 2237 |  Hofstra
2653  Madison Johnson           =  -2.09      249  |   -2.16 3020 |   +0.07 1519 |  -18.55 2736 |  CSU Bakersfield
2654  Ava Stoller               =  -2.10      410  |   -1.50 2748 |   -0.60 2185 |  -17.43 2682 |  Eastern Ill.
2655  Ashley Childers           =  -2.10      175  |   -0.97 2404 |   -1.13 2618 |  -11.07 2344 |  Cornell
2656  Olivia Johnson            =  -2.11      150  |   -2.39 3070 |   +0.28 1312 |  -18.74 2741 |  UNC Asheville
2657  Ava Black                 =  -2.11      316  |   -1.00 2445 |   -1.11 2607 |  -17.50 2684 |  Penn St.
2658  Jayden Terry              =  -2.11      307  |   +0.55 1081 |   -2.66 3121 |  -18.00 2711 |  Wright St.
2659  Simone Lewis              =  -2.11      137  |   -1.35 2660 |   -0.76 2330 |  -14.92 2563 |  Holy Cross
2660  Abby Eller                =  -2.11      120  |   -1.75 2877 |   -0.36 1952 |  -21.25 2843 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Dasia Hyams               =  -2.12      380  |   -0.78 2268 |   -1.33 2750 |  -16.16 2620 |  Houston Christian
2662  Kristen Johnson           =  -2.12      183  |   -0.92 2372 |   -1.20 2666 |  -18.77 2742 |  Florida A&M
2663  Maddie Vejsicky           =  -2.14      242  |   -0.78 2261 |   -1.36 2761 |  -14.42 2533 |  Valparaiso
2664  Mariah Hardy              =  -2.14      183  |   -1.33 2651 |   -0.81 2370 |  -11.34 2368 |  Bucknell
2665  Londyn Walker             =  -2.14      252  |   -1.88 2938 |   -0.26 1846 |  -14.28 2524 |  Alabama St.
2666  Raegan Starks             =  -2.14      283  |   -1.16 2556 |   -0.98 2511 |  -13.50 2486 |  Tennessee St.
2667  Meja Jägerskog            =  -2.15      126  |   -0.25 1771 |   -1.89 2987 |   -8.60 2194 |  Vermont
2668  Adlee Blacklock           =  -2.15      348  |   -1.06 2498 |   -1.09 2592 |  -11.09 2350 |  San Jose St.
2669  Voldie Basana             =  -2.15      143  |   -1.88 2941 |   -0.27 1853 |  -15.49 2593 |  Providence
2670  McKayla Miller            =  -2.15      361  |   -0.96 2398 |   -1.19 2662 |  -14.28 2525 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kaliya Perry              =  -2.15      266  |   -0.86 2330 |   -1.29 2724 |  -20.93 2829 |  UMES
2672  Teresa Kiewiet            =  -2.16      170  |   -1.61 2796 |   -0.55 2133 |  -15.18 2582 |  Lafayette
2673  ALEX.CROUSE               =  -2.17      239  |   -1.02 2459 |   -1.15 2633 |  -10.83 2328 |  SFA
2674  Elise Jaeger              =  -2.17      268  |   -0.60 2116 |   -1.56 2857 |  -19.60 2780 |  UNI
2675  Fleur Gamal               =  -2.17      205  |   -1.55 2774 |   -0.62 2201 |  -15.06 2574 |  Colgate
2676  Jakyra Jackson            =  -2.17      244  |   -0.56 2072 |   -1.62 2878 |  -21.60 2856 |  Ark.-Pine Bluff
2677  Hannah Smith              =  -2.18      340  |   -0.13 1659 |   -2.05 3021 |  -11.47 2379 |  Troy
2678  Ana Conde                 =  -2.18      181  |   -1.21 2585 |   -0.97 2504 |  -20.49 2815 |  Denver
2679  Hana Predojevic           =  -2.18      310  |   +0.21 1363 |   -2.39 3090 |  -18.53 2733 |  Campbell
2680  Alia Cordone              =  -2.19      101  |   -1.98 2971 |   -0.21 1774 |  -10.21 2292 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Shayla Cordis             =  -2.19      149  |   -1.00 2440 |   -1.19 2661 |  -25.02 2963 |  Northern Ariz.
2682  Alli Harness              =  -2.19      119  |   -1.76 2883 |   -0.43 2013 |  -14.19 2523 |  Western Mich.
2683  Mya Alston                =  -2.19      190  |   -0.51 2033 |   -1.68 2906 |  -14.29 2526 |  Quinnipiac
2684  Jessica Woods             =  -2.19      350  |   -1.05 2485 |   -1.15 2627 |  -17.31 2675 |  Campbell
2685  Nicole Willardson         =  -2.20      236  |   -1.00 2447 |   -1.19 2660 |   -7.36 2089 |  Weber St.
2686  Alexa Hocevar             =  -2.20      335  |   -0.74 2234 |   -1.45 2807 |   -3.20 1745 |  Cleveland St.
2687  Marckalia Celestine       =  -2.20      155  |   -1.87 2937 |   -0.33 1916 |   -9.58 2251 |  North Ala.
2688  Celina Vilcinskas         =  -2.20      188  |   -2.09 3000 |   -0.11 1681 |  -24.83 2957 |  Charleston So.
2689  Mya Crawford              =  -2.21      292  |   -1.34 2653 |   -0.87 2432 |   -9.53 2246 |  Drake
2690  Claire Gregwer            =  -2.21      394  |   -0.77 2255 |   -1.44 2797 |   -3.45 1764 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Chasity Wilson            =  -2.21      192  |   -1.38 2676 |   -0.84 2407 |  -25.14 2967 |  UMES
2692  Skyla Mastronardi         =  -2.22      128  |   -1.14 2546 |   -1.07 2589 |  -10.89 2333 |  William & Mary
2693  Venla Ulander             =  -2.22      223  |   -1.45 2711 |   -0.76 2332 |  -12.68 2443 |  North Ala.
2694  Madisyn Moore-Nicholson   =  -2.22      158  |   -1.30 2635 |   -0.93 2472 |  -15.10 2576 |  American
2695  Kayla Solomon             =  -2.22      325  |   -1.83 2918 |   -0.39 1978 |   -4.84 1888 |  UMass Lowell
2696  Janavia Gage              =  -2.22      133  |   -1.95 2956 |   -0.28 1863 |  -11.42 2374 |  Charlotte
2697  Hailey Smith              =  -2.23      218  |   -1.42 2695 |   -0.81 2372 |  -13.76 2500 |  IU Indy
2698  Peyton Wohlford           =  -2.23      169  |   -1.27 2627 |   -0.95 2489 |  -19.22 2761 |  Wyoming
2699  Riley Talbert             =  -2.23      317  |   -0.56 2079 |   -1.66 2898 |  -14.84 2559 |  Kennesaw St.
2700  Jaida Cameron             =  -2.23      181  |   -1.00 2446 |   -1.23 2690 |  -22.63 2900 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Olivia Smith              =  -2.23      358  |   -0.70 2199 |   -1.53 2843 |  -15.76 2601 |  UT Martin
2702  Madison Butcher           =  -2.23      137  |   -1.60 2792 |   -0.63 2219 |  -24.22 2933 |  Cal Poly
2703  Persais Williams          =  -2.24      182  |   -1.48 2729 |   -0.75 2318 |  -20.45 2811 |  Florida A&M
2704  Jayda Maves               =  -2.24      261  |   -1.75 2872 |   -0.49 2074 |  -14.67 2553 |  North Dakota
2705  Kyleigh Brown             =  -2.24      361  |   -0.13 1655 |   -2.11 3037 |  -17.52 2687 |  Portland St.
2706  Ryan Davis                =  -2.24      181  |   -1.02 2470 |   -1.22 2680 |  -17.49 2683 |  Queens (NC)
2707  Maliyah Lofton            =  -2.25      261  |   -1.75 2878 |   -0.49 2076 |   -5.02 1904 |  Mercer
2708  Karly Fischer             =  -2.25      226  |   -1.84 2923 |   -0.41 1991 |  -11.24 2363 |  Marist
2709  Kimora Fagan              =  -2.25      118  |   -0.55 2063 |   -1.70 2917 |  -18.06 2714 |  Kansas City
2710  Emmanuelle Broude         =  -2.25      166  |   -1.46 2715 |   -0.79 2354 |  -17.23 2672 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Azjah Reeves              =  -2.25      212  |   -1.04 2478 |   -1.22 2678 |  -20.38 2806 |  Presbyterian
2712  Laura Frances Willis      =  -2.25      212  |   -1.86 2932 |   -0.39 1975 |  -17.11 2665 |  A&M-Corpus Christi
2713  Brenna Rucker             =  -2.25      295  |   -1.67 2831 |   -0.59 2171 |  -16.32 2626 |  Lindenwood
2714  Maya Summerville          =  -2.26      128  |   -1.75 2875 |   -0.51 2091 |  -13.43 2483 |  Northeastern
2715  Nyaluak Dak               =  -2.26      176  |   -0.89 2354 |   -1.37 2762 |  -15.87 2608 |  Omaha
2716  Angie Smith               =  -2.26      252  |   -2.27 3047 |   +0.01 1569 |  -15.39 2590 |  Oakland
2717  Frode Flos van der Schans =  -2.26      146  |   -2.07 2994 |   -0.19 1762 |  -10.14 2287 |  FIU
2718  Julia Webster             =  -2.26      237  |   -1.75 2873 |   -0.52 2098 |  -25.18 2970 |  Stonehill
2719  Anna Rodgers              =  -2.27      250  |   -1.99 2978 |   -0.28 1866 |  -24.69 2952 |  Bellarmine
2720  Erin Maguire              =  -2.27      242  |   -0.32 1841 |   -1.95 2998 |  -19.48 2778 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Cristen Carter            =  -2.27      230  |   -1.81 2906 |   -0.47 2051 |  -22.04 2878 |  Penn St.
2722  Mariah Reed-Jones         =  -2.28      223  |   -1.57 2781 |   -0.71 2284 |  -24.24 2935 |  Mississippi Val.
2723  Kailani Lindsey           =  -2.28      211  |   -0.81 2296 |   -1.46 2811 |   -6.43 2023 |  Eastern Ky.
2724  Gemma Wichmann            =  -2.28      208  |   -1.65 2824 |   -0.63 2211 |  -14.71 2556 |  Loyola Chicago
2725  Anise Geiger              =  -2.28      167  |   +0.14 1416 |   -2.42 3093 |  -34.04 3106 |  Delaware St.
2726  Layke Fields              =  -2.29      150  |   -2.52 3100 |   +0.23 1360 |  -12.46 2430 |  Mercyhurst
2727  Kyera Thornsbury          =  -2.29      275  |   -0.41 1952 |   -1.87 2975 |  -12.40 2427 |  Jacksonville St.
2728  Laura Vera Ramirez        =  -2.29      321  |   -1.53 2762 |   -0.76 2327 |   -9.68 2258 |  New Haven
2729  Paris Locke               =  -2.30      268  |   -1.49 2738 |   -0.81 2378 |  -11.47 2378 |  N.C. A&T
2730  Lea Nadolny               =  -2.30      273  |   -2.52 3102 |   +0.22 1370 |  -12.82 2452 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Arlisha Boston            =  -2.31      105  |   -1.49 2741 |   -0.82 2387 |  -19.91 2793 |  Hampton
2732  Lakresha Edwards          =  -2.31      357  |   -1.44 2702 |   -0.87 2433 |   -1.59 1614 |  Fordham
2733  Kailee Beaudion-Foliaki   =  -2.31      201  |   -0.26 1778 |   -2.05 3022 |   -8.10 2160 |  Northeastern
2734  Jesslynn Jalomo           =  -2.32      191  |   -1.10 2515 |   -1.22 2688 |  -16.59 2642 |  UTRGV
2735  Simran Williams           =  -2.32      124  |   -1.78 2892 |   -0.54 2116 |  -35.76 3116 |  Morgan St.
2736  Candela Garcia-Escribano  =  -2.32      329  |   -2.70 3113 |   +0.38 1199 |  -18.13 2719 |  Stetson
2737  Aaliyah Smith             =  -2.32      297  |   +0.02 1532 |   -2.35 3082 |  -20.76 2821 |  Northern Ariz.
2738  Laia Monclova             =  -2.33      385  |   -1.39 2684 |   -0.94 2481 |  -15.85 2607 |  Denver
2739  Kailani Merrell           =  -2.33      130  |   -1.54 2767 |   -0.79 2360 |  -10.44 2306 |  George Mason
2740  Natiah Nelson             =  -2.34      233  |   -1.51 2751 |   -0.83 2401 |   -7.95 2142 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Grace Okih                =  -2.34      167  |   -0.78 2259 |   -1.56 2854 |  -24.72 2953 |  Wright St.
2742  Sumer Lee                 =  -2.34      232  |   -1.49 2736 |   -0.85 2420 |  -18.52 2732 |  Cal Poly
2743  Kylani Rookstool          =  -2.34      433  |   -0.07 1617 |   -2.27 3067 |  -16.16 2621 |  Utah St.
2744  Lily Deng Lual            =  -2.34      104  |   -1.93 2952 |   -0.41 2001 |  -36.56 3121 |  Niagara
2745  Charlese McClendon        =  -2.35      212  |   -1.72 2861 |   -0.63 2208 |  -15.99 2614 |  Alabama St.
2746  Liz Udeze                 =  -2.35      138  |   -0.10 1636 |   -2.25 3063 |  -17.34 2676 |  Hawaii
2747  Nandinkhusel Nyamjav      =  -2.35      324  |   -0.03 1584 |   -2.32 3074 |  -15.43 2592 |  Tennessee St.
2748  Dresha Moore              =  -2.35      313  |   -1.46 2714 |   -0.90 2454 |  -16.92 2656 |  CSU Bakersfield
2749  Laia Izquierdo Altimira   =  -2.35      225  |   -1.82 2910 |   -0.54 2118 |  -10.93 2335 |  Manhattan
2750  Madeline Gibbs            =  -2.35      169  |   -0.75 2244 |   -1.60 2872 |   -4.03 1816 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Avari Berry               =  -2.36      427  |   -0.61 2123 |   -1.74 2928 |  -10.83 2329 |  McNeese
2752  Dekyra Mitchell           =  -2.36      160  |   -1.09 2511 |   -1.27 2713 |  -34.05 3107 |  Alcorn
2753  Ysabella Von Seipler      =  -2.36      169  |   -1.10 2517 |   -1.26 2710 |  -24.63 2949 |  Cal Poly
2754  Tanavia Turpin            =  -2.37      303  |   -2.00 2980 |   -0.37 1954 |  -11.78 2399 |  New Haven
2755  Naiya Carney              =  -2.37      200  |   -2.90 3127 |   +0.53 1066 |  -19.17 2759 |  A&M-Corpus Christi
2756  Hannah Fields             =  -2.38      322  |   -1.65 2821 |   -0.73 2307 |  -17.52 2685 |  Houston Christian
2757  Savannah Davis            =  -2.38      378  |   -0.09 1634 |   -2.28 3071 |   -6.40 2020 |  Tennessee Tech
2758  Haylie Adamski            =  -2.38      272  |   -1.72 2858 |   -0.66 2243 |  -11.96 2410 |  Lafayette
2759  Elle Snyder               =  -2.38      274  |   -2.50 3095 |   +0.12 1472 |  -12.73 2448 |  Quinnipiac
2760  Hedda Hakanson            =  -2.38      135  |   -1.38 2673 |   -1.01 2535 |  -11.08 2347 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Payton Dunbar             =  -2.38      214  |   -0.57 2085 |   -1.81 2957 |  -11.87 2403 |  Providence
2762  Kamryn Wilson             =  -2.39      280  |   -1.18 2568 |   -1.21 2674 |   -9.17 2220 |  Lamar University
2763  Delora Pricop             =  -2.39      114  |   -0.56 2074 |   -1.83 2961 |  -33.63 3100 |  Northwestern St.
2764  Tahjae Hawes              =  -2.41      141  |   -0.78 2258 |   -1.63 2883 |  -13.24 2476 |  Bethune-Cookman
2765  Kyla Hayes                =  -2.41      230  |   -0.36 1902 |   -2.05 3020 |   -5.22 1921 |  St. Bonaventure
2766  Nevaeh Dickman            =  -2.42      441  |   -1.36 2667 |   -1.05 2568 |  -17.59 2691 |  Eastern Ill.
2767  Aaliyah Gayles            =  -2.42      322  |   -0.54 2050 |   -1.89 2982 |  -19.46 2777 |  Utah St.
2768  Lily Esparza              =  -2.42      128  |   -1.49 2733 |   -0.94 2479 |  -26.26 2999 |  Denver
2769  Stella Allison            =  -2.42      313  |   -2.43 3078 |   +0.01 1571 |  -19.76 2785 |  Northwestern St.
2770  Haley Poser               =  -2.42      251  |   -1.21 2580 |   -1.22 2681 |  -12.08 2416 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Savannah Stoker           =  -2.43      323  |   +0.63 1028 |   -3.06 3144 |  -14.85 2560 |  Utah Tech
2772  Molly Joyce               =  -2.43      348  |   -1.38 2680 |   -1.04 2561 |   -1.46 1598 |  South Dakota
2773  Chazlyn Dettor            =  -2.43      240  |   -0.83 2304 |   -1.60 2873 |  -18.74 2740 |  UTRGV
2774  Merit Innocent            =  -2.44      294  |   -0.23 1751 |   -2.21 3058 |  -24.77 2954 |  Morgan St.
2775  Jailyn Williams           =  -2.44      322  |   -1.89 2942 |   -0.55 2132 |   -3.75 1794 |  Ga. Southern
2776  Ana Zesati                =  -2.44      201  |   -0.99 2432 |   -1.45 2802 |  -14.55 2544 |  Manhattan
2777  Yasmeen Brightwell        =  -2.44      123  |   -1.25 2609 |   -1.20 2663 |  -26.77 3005 |  Presbyterian
2778  Iriona Gravley            =  -2.44      160  |   -0.95 2388 |   -1.49 2832 |  -23.58 2920 |  FDU
2779  Summer Henderson          =  -2.45      103  |   -1.92 2949 |   -0.52 2102 |  -21.70 2863 |  Winthrop
2780  Peyton Olufson            =  -2.45      116  |   -0.75 2237 |   -1.70 2915 |  -10.34 2298 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kylah Silver              =  -2.45      222  |   -1.92 2948 |   -0.53 2105 |   -9.96 2274 |  Providence
2782  Amarah Streiff            =  -2.45      257  |   -1.02 2465 |   -1.43 2788 |  -13.16 2473 |  Colgate
2783  Lilly Amor                =  -2.45      301  |   +0.37 1214 |   -2.83 3134 |   -4.25 1837 |  San Diego
2784  Sara Menendez             =  -2.46      117  |   -0.87 2338 |   -1.58 2865 |  -25.16 2969 |  Gardner-Webb
2785  Lanae Riley               =  -2.46      289  |   -0.38 1919 |   -2.08 3030 |  -17.07 2664 |  Morehead St.
2786  Myla Benton               =  -2.46      138  |   -0.96 2396 |   -1.51 2836 |  -11.54 2383 |  Temple
2787  Lauren Hillesheim         =  -2.47       96  |   -0.38 1918 |   -2.09 3032 |  -25.71 2983 |  North Dakota
2788  Kate Donovan              =  -2.47      216  |   -1.51 2750 |   -0.96 2501 |   -4.07 1823 |  NJIT
2789  Mireia Mustaros           =  -2.47      321  |   -1.49 2745 |   -0.98 2514 |  -21.34 2846 |  Evansville
2790  Arissa Jenkins            =  -2.48       99  |   -1.20 2578 |   -1.27 2716 |  -23.52 2915 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Dianna Blake              =  -2.48      223  |   -1.85 2924 |   -0.63 2210 |  -28.58 3042 |  N.C. Central
2792  Jordyn Coleman            =  -2.48      119  |   -1.41 2694 |   -1.06 2578 |  -20.49 2813 |  Delaware
2793  Dylande Innocent          =  -2.48      129  |   -0.62 2127 |   -1.86 2972 |  -25.43 2977 |  Presbyterian
2794  Imani Warren              =  -2.48      285  |   -1.78 2889 |   -0.70 2275 |   -4.13 1830 |  UTEP
2795  Summer Faleafa            =  -2.49      242  |   -1.98 2970 |   -0.51 2094 |  -11.82 2400 |  ULM
2796  Lila Posthuma             =  -2.49      228  |   -0.76 2248 |   -1.73 2925 |   -8.56 2190 |  Bradley
2797  Kyori Lloyd               =  -2.50      123  |   -1.79 2896 |   -0.71 2286 |  -24.59 2945 |  UC Riverside
2798  Mia Jordan                =  -2.50      193  |   -1.73 2864 |   -0.78 2346 |  -13.11 2470 |  Fla. Atlantic
2799  Tyra Taylor               =  -2.51      239  |   -1.21 2581 |   -1.30 2730 |  -21.92 2871 |  Ark.-Pine Bluff
2800  Taylor Swanson            =  -2.51      196  |   -2.34 3056 |   -0.17 1745 |  -20.30 2805 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kayla Lindsey             =  -2.51      262  |   -1.97 2964 |   -0.54 2125 |  -13.89 2506 |  ULM
2802  Aaliyah Grant             =  -2.52      256  |   -1.98 2972 |   -0.54 2117 |  -26.16 2995 |  N.C. Central
2803  Keanna Coburn             =  -2.52      160  |   -1.47 2726 |   -1.04 2560 |  -26.08 2992 |  Mississippi Val.
2804  Natalia Williams          =  -2.52      182  |   -0.13 1658 |   -2.39 3088 |  -12.73 2447 |  Indiana St.
2805  Emilie Sorensen           =  -2.52      353  |   -1.82 2914 |   -0.70 2273 |   -8.05 2154 |  NIU
2806  Olivia Austin             =  -2.53      269  |   -2.60 3107 |   +0.06 1520 |   -9.37 2234 |  Dartmouth
2807  Kendal Moxey              =  -2.53      296  |   -0.62 2126 |   -1.92 2992 |  -19.14 2758 |  Le Moyne
2808  Hillary Offing            =  -2.54      170  |   -1.12 2529 |   -1.42 2782 |  -16.81 2651 |  Valparaiso
2809  Summer Davis              =  -2.54      289  |   -1.74 2871 |   -0.80 2363 |  -23.79 2926 |  Central Mich.
2810  Ana Milanovic             =  -2.54      138  |   -1.79 2894 |   -0.75 2317 |  -11.07 2345 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Teniesha Clarke           =  -2.54      219  |   -1.06 2497 |   -1.48 2821 |  -15.31 2586 |  Akron
2812  Olivia Poulivaati         =  -2.54      285  |   -0.58 2094 |   -1.96 3002 |  -14.45 2537 |  Nevada
2813  Simone Pugh-Greaves       =  -2.55      100  |   -2.34 3054 |   -0.21 1780 |  -24.60 2946 |  New Haven
2814  London Harris             =  -2.55      167  |   -1.48 2728 |   -1.07 2586 |  -17.64 2694 |  North Dakota
2815  Yasmyn Palmer             =  -2.55      252  |   -1.14 2542 |   -1.41 2779 |  -21.46 2852 |  Ark.-Pine Bluff
2816  Madison Bush-Lewis        =  -2.56      314  |   -3.02 3139 |   +0.47 1120 |   -9.22 2222 |  Winthrop
2817  Kaitlyn Adams             =  -2.56      277  |   -1.76 2882 |   -0.80 2369 |  -33.52 3097 |  Texas Southern
2818  Danyelle London           =  -2.56      106  |   -1.80 2897 |   -0.77 2336 |   -8.05 2153 |  UIC
2819  Sophia Priestley          =  -2.57      155  |   -1.65 2823 |   -0.91 2463 |  -31.84 3084 |  Wagner
2820  CC Quigley                =  -2.57      123  |   -2.13 3015 |   -0.44 2026 |  -21.68 2861 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Braelynn Barnett          =  -2.57      137  |   -1.52 2759 |   -1.05 2569 |  -10.68 2325 |  San Diego
2822  Kayten Donley             =  -2.58      449  |   -0.34 1872 |   -2.24 3061 |  -14.58 2546 |  Oral Roberts
2823  Remy Hearn                =  -2.58      195  |   -1.74 2869 |   -0.84 2410 |  -26.73 3004 |  Houston Christian
2824  Victoria Baker            =  -2.58      379  |   -0.91 2369 |   -1.67 2901 |  -16.22 2625 |  Denver
2825  Ane Valle                 =  -2.59      307  |   -2.11 3007 |   -0.48 2062 |  -10.36 2300 |  FDU
2826  Claudia Marina Gonzalez   =  -2.60      238  |   -1.01 2457 |   -1.59 2868 |  -21.73 2864 |  Merrimack
2827  Peyton Dincher            =  -2.60      118  |   -1.60 2791 |   -1.00 2534 |  -29.49 3058 |  Le Moyne
2828  ADENA.WEBSTER             =  -2.60      481  |   -1.47 2722 |   -1.13 2615 |  -12.55 2436 |  South Carolina St.
2829  Avary Brewer              =  -2.61      116  |   -1.85 2926 |   -0.76 2324 |  -27.91 3028 |  Samford
2830  Kailee Bransford          =  -2.61      169  |   -1.69 2841 |   -0.92 2468 |  -19.31 2768 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Sydney Piekny             =  -2.61      231  |   -0.81 2287 |   -1.81 2953 |  -17.13 2666 |  North Dakota
2832  Kayla Hopson              =  -2.62      292  |   -0.83 2303 |   -1.79 2945 |  -13.64 2492 |  Quinnipiac
2833  Amaris Timmons            =  -2.62      114  |   -1.62 2803 |   -1.00 2530 |  -15.19 2583 |  Purdue Fort Wayne
2834  Johari Hall               =  -2.62      127  |   -0.94 2384 |   -1.68 2907 |  -20.60 2820 |  Lafayette
2835  Lina Fimbo                =  -2.65      318  |   -1.23 2597 |   -1.41 2780 |  -19.62 2781 |  UTRGV
2836  Niveya Henley             =  -2.65      202  |   -0.32 1837 |   -2.33 3078 |  -19.62 2782 |  Saint Mary's (CA)
2837  Yazmin Edwards            =  -2.65      163  |   -2.38 3068 |   -0.26 1848 |  -12.31 2423 |  UMass Lowell
2838  Carlota Rey Martinez      =  -2.65      108  |   -2.12 3011 |   -0.53 2114 |  -15.61 2596 |  Bradley
2839  Lauren Walker             =  -2.65      134  |   -1.18 2569 |   -1.47 2820 |  -25.15 2968 |  UNI
2840  Arene Iyekekpolor         =  -2.66      153  |   -1.08 2504 |   -1.57 2860 |  -35.59 3113 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Maryan Eniafe             =  -2.66       99  |   -1.68 2839 |   -0.98 2512 |  -22.06 2879 |  Colgate
2842  Safiyah Sugapong          =  -2.66      101  |   -1.94 2954 |   -0.72 2304 |  -27.94 3029 |  Denver
2843  Ella Pelletier            =  -2.67      322  |   -0.84 2315 |   -1.82 2959 |  -22.98 2904 |  Stonehill
2844  Rylan Buschell            =  -2.67      224  |   -2.40 3073 |   -0.28 1862 |  -27.42 3018 |  Central Mich.
2845  Kailey Kalet              =  -2.68      194  |   -0.94 2385 |   -1.74 2926 |  -11.91 2405 |  Loyola Maryland
2846  Avery Blue                =  -2.69      145  |   -2.04 2984 |   -0.65 2233 |  -36.76 3123 |  Wagner
2847  London Gamble             =  -2.69      217  |   -1.94 2955 |   -0.75 2319 |  -19.78 2786 |  UC Riverside
2848  Tove Caesar               =  -2.69      313  |   -0.64 2143 |   -2.05 3025 |  -17.81 2701 |  Houston Christian
2849  Evelyn Tounkara           =  -2.69      334  |   -1.17 2561 |   -1.52 2839 |  -16.39 2627 |  Saint Mary's (CA)
2850  Adriana Blazquez          =  -2.70      303  |   -1.11 2525 |   -1.58 2864 |  -10.37 2302 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Nyodie Guerard            =  -2.70      331  |   -2.36 3065 |   -0.34 1925 |  -23.64 2923 |  Mount St. Mary's
2852  Allia von Schlegell       =  -2.70      348  |   -1.01 2451 |   -1.69 2912 |  -12.54 2435 |  Valparaiso
2853  Eli Clark                 =  -2.70      343  |   -1.69 2845 |   -1.01 2540 |  -18.08 2715 |  Le Moyne
2854  Sol Depetris              =  -2.71      172  |   -0.24 1761 |   -2.46 3102 |  -14.00 2512 |  Bowling Green
2855  Tre'Miyah Berry           =  -2.71      174  |   -1.50 2747 |   -1.21 2677 |  -21.49 2853 |  UNC Asheville
2856  Kenedie Haruna            =  -2.72      223  |   -1.24 2606 |   -1.48 2824 |  -19.37 2774 |  Niagara
2857  Deniya Thornton           =  -2.73      248  |   -2.38 3067 |   -0.35 1936 |  -35.45 3112 |  Southern U.
2858  Iva Medugorac             =  -2.73      329  |   -1.73 2867 |   -1.00 2532 |  -21.27 2844 |  Charleston So.
2859  Favour Anyaele            =  -2.74      232  |   -2.70 3112 |   -0.04 1623 |  -21.01 2834 |  Stetson
2860  Cassidy Gladney           =  -2.75      253  |   -1.10 2519 |   -1.64 2890 |  -19.30 2766 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Shun'teria Anumele        =  -2.75      144  |   -1.82 2911 |   -0.94 2477 |  -29.34 3056 |  Alabama A&M
2862  Lily Ba                   =  -2.75      106  |   -1.61 2795 |   -1.15 2624 |  -20.23 2803 |  Wichita St.
2863  Maya Anderson             =  -2.76      245  |   -1.62 2806 |   -1.14 2619 |  -11.14 2356 |  Detroit Mercy
2864  Leah Middleton            =  -2.76      412  |   -0.96 2395 |   -1.80 2951 |   -8.33 2178 |  NIU
2865  Anistan Leu               =  -2.76      203  |   -2.21 3031 |   -0.56 2137 |  -16.89 2655 |  Omaha
2866  Mimi Lazarevic            =  -2.77       99  |   -0.96 2397 |   -1.82 2958 |  -28.08 3031 |  UT Martin
2867  Jadaya Branch             =  -2.78      366  |   -1.11 2522 |   -1.67 2899 |  -23.85 2928 |  LSU New Orleans
2868  Mireia Jurado             =  -2.78      208  |   -1.06 2492 |   -1.72 2922 |  -14.98 2570 |  Loyola Chicago
2869  Katarina Veljovic         =  -2.78      247  |   -1.58 2786 |   -1.20 2664 |  -24.45 2938 |  Niagara
2870  Yasmine Djibril           =  -2.78      292  |   -1.96 2959 |   -0.82 2394 |  -13.56 2487 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Aretha Linger             =  -2.78      263  |   -1.15 2553 |   -1.63 2881 |  -20.76 2822 |  Presbyterian
2872  Sydney Pettis             =  -2.80      121  |   -1.84 2920 |   -0.96 2495 |  -41.77 3149 |  Texas Southern
2873  Maria Kealy               =  -2.82      230  |   -0.56 2075 |   -2.26 3064 |  -15.13 2579 |  Quinnipiac
2874  Kalise Hill               =  -2.82      255  |   -0.37 1908 |   -2.45 3098 |  -23.54 2916 |  UMES
2875  Giselle Dogan             =  -2.82      134  |   -1.12 2533 |   -1.70 2914 |  -20.26 2804 |  SIUE
2876  Naima Diawara             =  -2.82      285  |   -1.24 2602 |   -1.58 2866 |   -8.33 2176 |  Detroit Mercy
2877  Lillian Merow             =  -2.83      145  |   -0.63 2141 |   -2.19 3054 |  -30.62 3072 |  Southeastern La.
2878  Daniella Matus            =  -2.83      154  |   -0.95 2390 |   -1.87 2976 |  -17.86 2706 |  Delaware
2879  Alexis Swillis            =  -2.83      306  |   -1.64 2817 |   -1.18 2649 |  -14.43 2535 |  Nevada
2880  Anaja Hall                =  -2.83      117  |   -2.05 2988 |   -0.78 2344 |  -47.35 3159 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Taylor Donaldson          =  -2.83      278  |   -1.40 2690 |   -1.43 2789 |  -18.91 2748 |  Wyoming
2882  Zala Srot                 =  -2.83      223  |   -1.39 2683 |   -1.44 2799 |   -9.49 2240 |  Fordham
2883  Mercy Lasu                =  -2.84      110  |   -1.96 2957 |   -0.88 2444 |  -38.28 3136 |  Morgan St.
2884  Ebere Egbirika            =  -2.84      165  |   -1.22 2590 |   -1.62 2879 |  -27.61 3024 |  Saint Peter's
2885  Olivia Hilliard           =  -2.84      192  |   -1.37 2670 |   -1.47 2819 |  -10.47 2310 |  East Carolina
2886  Anja Bukvic               =  -2.85      154  |   -1.02 2463 |   -1.83 2962 |  -12.49 2432 |  Northeastern
2887  Ashley Buragas            =  -2.85      290  |   -1.78 2890 |   -1.07 2585 |  -18.83 2745 |  Le Moyne
2888  Jolie Mantz               =  -2.85      232  |   -2.47 3088 |   -0.39 1974 |  -20.53 2816 |  South Alabama
2889  Tyler Jones               =  -2.86      203  |   -1.27 2625 |   -1.59 2871 |  -25.27 2973 |  UT Martin
2890  Teagan Colvin             =  -2.87      350  |   -1.34 2655 |   -1.52 2840 |  -19.10 2755 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Ebony Taylor-Smith        =  -2.87      226  |   -0.54 2058 |   -2.32 3076 |  -23.00 2907 |  Long Beach St.
2892  Amber Howard              =  -2.87      242  |   -1.24 2604 |   -1.63 2880 |  -22.66 2901 |  Coppin St.
2893  Bella Edwards             =  -2.87      103  |   -1.32 2646 |   -1.55 2847 |  -23.57 2919 |  Kansas City
2894  Aaliyah Baldwin           =  -2.87      350  |   -2.07 2992 |   -0.81 2373 |  -18.01 2712 |  Georgia St.
2895  Tocarra Johnson           =  -2.87      131  |   -2.09 3002 |   -0.78 2347 |  -17.71 2697 |  Winthrop
2896  Dariasia Pitts            =  -2.88      231  |   -2.35 3059 |   -0.53 2110 |  -19.97 2796 |  UNC Asheville
2897  Janiya Murphy             =  -2.88      132  |   -1.69 2843 |   -1.19 2653 |  -33.77 3102 |  Prairie View
2898  Ella Wedin                =  -2.88      190  |   -1.38 2678 |   -1.50 2835 |  -22.29 2888 |  Saint Mary's (CA)
2899  Raven LeXander            =  -2.89      175  |   -1.98 2975 |   -0.91 2462 |  -22.21 2884 |  Stetson
2900  Oliwia Pelka              =  -2.90      301  |   -1.02 2462 |   -1.88 2979 |  -15.76 2602 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Konstantina Mantziori     =  -2.90      218  |   -1.26 2616 |   -1.64 2887 |  -19.95 2795 |  Lindenwood
2902  Selenay Tanik             =  -2.90      320  |   -0.94 2381 |   -1.96 3003 |  -21.22 2840 |  Charleston So.
2903  Kiyla Fowler              =  -2.90      214  |   -1.01 2449 |   -1.90 2988 |  -25.97 2991 |  Mount St. Mary's
2904  Aaliyah Broadus           =  -2.90      175  |   -1.85 2925 |   -1.05 2572 |  -10.67 2322 |  Wichita St.
2905  Abby Price                =  -2.91      221  |   -1.99 2979 |   -0.91 2464 |  -19.44 2776 |  Maine
2906  Krystal Haddock           =  -2.91      227  |   -1.97 2965 |   -0.94 2480 |  -22.33 2890 |  Presbyterian
2907  Sara Basaran              =  -2.91      298  |   -1.35 2661 |   -1.56 2852 |  -25.92 2990 |  Northern Ky.
2908  Sydney Postell            =  -2.91      148  |   -1.60 2793 |   -1.31 2734 |  -26.11 2994 |  Le Moyne
2909  Nyah Hardy                =  -2.91      167  |   -1.92 2947 |   -0.99 2524 |  -24.61 2947 |  Eastern Ill.
2910  Avery Kelley              =  -2.92      348  |   -0.96 2400 |   -1.95 3000 |  -19.31 2767 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Laynee Torres-Kahapea     =  -2.92      328  |   -1.17 2560 |   -1.75 2931 |  -18.99 2754 |  Portland St.
2912  Aloni Oliver              =  -2.93      159  |   -0.66 2161 |   -2.27 3068 |  -24.64 2950 |  CSU Bakersfield
2913  Grace Lanier              =  -2.95      424  |   -1.01 2455 |   -1.93 2996 |  -16.76 2649 |  Georgia St.
2914  Hailey Buckman            =  -2.95      344  |   -0.86 2326 |   -2.10 3034 |  -21.17 2837 |  Southeast Mo. St.
2915  Lenora Nkangwen           =  -2.96      185  |   -2.13 3014 |   -0.83 2403 |  -30.20 3071 |  Mount St. Mary's
2916  Morgan Boyd               =  -2.96      166  |   -0.21 1740 |   -2.75 3128 |  -21.97 2873 |  McNeese
2917  Jada Collins              =  -2.97       98  |   -1.77 2886 |   -1.20 2667 |  -35.59 3114 |  Georgia St.
2918  Dallas Pierce             =  -2.97      106  |   -1.91 2945 |   -1.05 2573 |  -33.44 3095 |  Delaware St.
2919  Mya Mayberry              =  -2.97      129  |   -1.28 2630 |   -1.69 2909 |  -21.59 2854 |  North Florida
2920  Kaelyn Flowers            =  -2.98      325  |   -1.00 2439 |   -1.98 3009 |  -15.13 2580 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Gianna Ericksen           =  -2.98      253  |   -1.70 2852 |   -1.28 2719 |  -29.76 3062 |  LSU New Orleans
2922  Ruzgar Christina Boyle    =  -2.98      136  |   -2.10 3005 |   -0.88 2441 |  -18.55 2735 |  Manhattan
2923  Kellyn Hunter             =  -2.99      159  |   -1.49 2740 |   -1.50 2833 |  -28.99 3050 |  Bellarmine
2924  Emma Dasovich             =  -3.00      254  |   -1.24 2598 |   -1.76 2934 |  -24.51 2941 |  Northern Ariz.
2925  Kayla Martin              =  -3.02      251  |   -2.71 3116 |   -0.31 1895 |  -21.15 2836 |  Gardner-Webb
2926  Olivia Alvarez            =  -3.02      386  |   -1.97 2967 |   -1.05 2565 |  -12.98 2459 |  Maine
2927  Reese Roggenburk          =  -3.02      232  |   -2.37 3066 |   -0.65 2234 |  -25.86 2987 |  Stonehill
2928  Asia Keels                =  -3.02      261  |   -1.47 2725 |   -1.55 2849 |  -20.84 2826 |  Norfolk St.
2929  Nikki Stanic              =  -3.03      227  |   -1.19 2570 |   -1.84 2970 |  -17.60 2692 |  Houston Christian
2930  Kendall Dykstra           =  -3.03      234  |   -0.79 2276 |   -2.24 3062 |  -19.32 2770 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Isys Dunphy               =  -3.03      133  |   -1.59 2788 |   -1.44 2795 |  -25.08 2965 |  Central Conn. St.
2932  Leah Bullard              =  -3.04      180  |   -2.25 3043 |   -0.80 2362 |  -25.75 2984 |  Northern Ariz.
2933  Armanda Sindalawa         =  -3.05      279  |   -2.12 3010 |   -0.93 2476 |   -8.33 2177 |  UTEP
2934  Sophie Chard Peloquin     =  -3.05      114  |   -0.47 1997 |   -2.58 3116 |  -29.79 3064 |  UT Martin
2935  Jailynn Clayton           =  -3.05      265  |   -2.26 3044 |   -0.80 2366 |  -23.18 2909 |  UMES
2936  Marley Jeffers            =  -3.07      216  |   -2.78 3119 |   -0.29 1877 |  -28.66 3047 |  UMES
2937  Shania Nichols            =  -3.07      182  |   -1.27 2624 |   -1.80 2950 |  -18.66 2738 |  Kennesaw St.
2938  Dessirae Ulmer            =  -3.07      137  |   -1.62 2801 |   -1.45 2806 |  -29.50 3059 |  Cal Poly
2939  Molly Masingale           =  -3.07      287  |   -1.75 2876 |   -1.32 2742 |  -14.08 2516 |  Wofford
2940  Stella Sgro               =  -3.08      150  |   -2.07 2995 |   -1.01 2538 |  -38.37 3137 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Sophia Georgiades         =  -3.09      349  |   -1.70 2848 |   -1.39 2776 |  -10.35 2299 |  Boston U.
2942  Noemi Arvai               =  -3.09      296  |   -1.72 2856 |   -1.37 2765 |  -22.45 2893 |  Long Beach St.
2943  Aliza Murray              =  -3.09      152  |   -2.54 3103 |   -0.55 2136 |  -29.89 3066 |  UMES
2944  Keelie Kronberger         =  -3.10      289  |   -0.98 2419 |   -2.12 3038 |  -17.52 2686 |  Oral Roberts
2945  Jamaria Freeman           =  -3.11      323  |   -2.28 3048 |   -0.83 2405 |  -17.74 2699 |  UNC Asheville
2946  Phoena Dadson             =  -3.11      111  |   -1.67 2835 |   -1.44 2792 |  -35.65 3115 |  Stonehill
2947  Kara Bartels              =  -3.11      215  |   -2.49 3093 |   -0.62 2204 |  -28.19 3035 |  Central Mich.
2948  Taziya Harris             =  -3.12      172  |   -1.13 2536 |   -1.99 3010 |  -28.61 3045 |  Alabama A&M
2949  Leekaya Burke Perryman    =  -3.12      119  |   -1.36 2663 |   -1.76 2935 |  -28.58 3044 |  Omaha
2950  Kendal Robinson           =  -3.12      191  |   -1.44 2705 |   -1.68 2904 |   -8.91 2206 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Elena Bertrand            =  -3.13      206  |   -2.41 3075 |   -0.72 2301 |  -18.36 2726 |  Lipscomb
2952  Camryn Golston            =  -3.13      321  |   -0.59 2096 |   -2.54 3109 |  -19.41 2775 |  South Alabama
2953  Caroline Eaglin           =  -3.13      209  |   -2.03 2983 |   -1.10 2598 |  -28.20 3036 |  Northern Ky.
2954  Indiya Bowen              =  -3.15      313  |   -1.06 2494 |   -2.08 3031 |  -21.68 2862 |  Ark.-Pine Bluff
2955  Heidi Smith               =  -3.15      348  |   -1.93 2951 |   -1.22 2685 |  -16.41 2628 |  Morehead St.
2956  Janessa Williams          =  -3.16      322  |   -1.67 2832 |   -1.49 2830 |  -14.94 2565 |  LIU
2957  Megan Sias                =  -3.17      244  |   -0.71 2209 |   -2.46 3099 |  -29.83 3065 |  Stonehill
2958  Solene Jackson            =  -3.18      164  |   -2.46 3086 |   -0.72 2294 |  -19.35 2771 |  Jacksonville St.
2959  Sumayah McIntosh          =  -3.18      126  |   -2.52 3101 |   -0.65 2240 |  -30.16 3070 |  Alabama A&M
2960  Praise Matthews           =  -3.18      131  |   -2.51 3099 |   -0.67 2251 |  -29.24 3054 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Corynne Hauser            =  -3.19      156  |   -1.05 2490 |   -2.13 3041 |  -18.64 2737 |  Kent St.
2962  Yar Manyiel               =  -3.19      164  |   -2.50 3096 |   -0.69 2267 |  -25.04 2964 |  Southeast Mo. St.
2963  Bray'ana Miles            =  -3.19      464  |   -1.96 2960 |   -1.23 2694 |  -21.91 2870 |  Coppin St.
2964  Alecia Doyle              =  -3.20      268  |   -2.35 3061 |   -0.85 2417 |  -12.48 2431 |  NIU
2965  Addison Melton            =  -3.20      332  |   -0.84 2311 |   -2.37 3085 |  -15.72 2599 |  Tennessee St.
2966  Aunyai' Deere             =  -3.21      304  |   -1.26 2617 |   -1.95 2997 |  -23.79 2925 |  Chicago St.
2967  Amaya Shaw                =  -3.21      252  |   -1.38 2671 |   -1.84 2966 |  -21.30 2845 |  UNC Asheville
2968  Eryn McKinzie             =  -3.22      288  |   -1.72 2854 |   -1.50 2834 |  -24.22 2934 |  Southeastern La.
2969  Mariah Jones              =  -3.22      157  |   -1.32 2647 |   -1.89 2985 |  -33.82 3103 |  Delaware St.
2970  Kati Ollilainen           =  -3.22      323  |   -2.93 3128 |   -0.29 1879 |  -17.39 2680 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Laila Hankerson           =  -3.23      241  |   -2.04 2985 |   -1.19 2656 |  -16.48 2634 |  Colgate
2972  Kate Allard               =  -3.24      375  |   -0.50 2025 |   -2.74 3127 |   -9.91 2272 |  Boston U.
2973  Paula Acin                =  -3.24      168  |   -3.00 3136 |   -0.24 1820 |  -11.43 2375 |  FIU
2974  Kayla Sullivan            =  -3.28      148  |   -1.50 2749 |   -1.78 2942 |  -24.00 2929 |  Kennesaw St.
2975  Aliyah Collins            =  -3.28      361  |   -1.00 2448 |   -2.28 3069 |  -21.85 2867 |  Southeastern La.
2976  Jasmine Felton            =  -3.32      393  |   -0.98 2422 |   -2.34 3080 |  -17.98 2710 |  Campbell
2977  Janae Tyler               =  -3.33      157  |   -1.72 2862 |   -1.60 2874 |  -26.65 3002 |  Kent St.
2978  Princess Anderson         =  -3.33      318  |   -2.02 2981 |   -1.31 2738 |  -24.41 2937 |  Grambling
2979  Shaniyah McCarthy         =  -3.33      152  |   -0.87 2337 |   -2.46 3101 |  -27.66 3025 |  Florida A&M
2980  Julieta Ceja              =  -3.35      411  |   -3.55 3155 |   +0.20 1392 |  -17.81 2702 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Kenadi Banks              =  -3.35      138  |   -1.43 2698 |   -1.93 2993 |  -42.57 3151 |  N.C. Central
2982  Maya McCorkle             =  -3.35      332  |   -2.70 3114 |   -0.65 2232 |  -27.44 3019 |  Delaware St.
2983  Ava Sollenne              =  -3.36      152  |   -1.34 2652 |   -2.02 3017 |  -20.59 2818 |  Quinnipiac
2984  Lihi Azouri               =  -3.37      193  |   -1.05 2484 |   -2.32 3075 |  -21.99 2874 |  Saint Mary's (CA)
2985  Corniya Clay              =  -3.37      234  |   -1.73 2868 |   -1.64 2891 |  -16.82 2652 |  Canisius
2986  Molly Corcoran            =  -3.38      114  |   -0.87 2331 |   -2.52 3105 |  -25.30 2974 |  Colgate
2987  Annika Corcoran           =  -3.39      181  |   -2.47 3087 |   -0.92 2466 |  -13.07 2466 |  Cleveland St.
2988  Zaria Hurston             =  -3.39      246  |   -2.22 3033 |   -1.17 2644 |  -39.00 3139 |  Southern U.
2989  Diamond Fields            =  -3.39      158  |   -1.86 2928 |   -1.54 2846 |  -12.83 2454 |  St. Bonaventure
2990  Neta Mayshar              =  -3.39      121  |   -1.86 2929 |   -1.53 2845 |  -16.55 2640 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Olivia Borsutzki          =  -3.40      269  |   -2.48 3090 |   -0.92 2470 |  -24.03 2930 |  Merrimack
2992  Natalie Huff              =  -3.42      315  |   -1.26 2615 |   -2.17 3050 |  -23.23 2910 |  Southeastern La.
2993  Katie Leonard             =  -3.43      223  |   -1.64 2813 |   -1.79 2946 |  -14.19 2522 |  Cornell
2994  Amy Pateman               =  -3.43      107  |   -1.84 2922 |   -1.59 2869 |  -31.63 3083 |  UC Riverside
2995  Erin Henry                =  -3.44      290  |   -2.19 3028 |   -1.25 2700 |  -15.82 2604 |  ULM
2996  Sana'a Garrett            =  -3.44      277  |   -1.77 2887 |   -1.67 2902 |  -21.89 2868 |  Norfolk St.
2997  Izabella Asp              =  -3.45      165  |   -0.88 2343 |   -2.57 3114 |  -14.48 2538 |  UMass Lowell
2998  Breana Delaney            =  -3.45      260  |   -1.76 2885 |   -1.68 2908 |  -26.90 3009 |  Stonehill
2999  Mikayla Taborn            =  -3.45      159  |   -2.39 3071 |   -1.06 2579 |  -25.89 2989 |  Campbell
3000  Zoe Newland               =  -3.45      308  |   -1.70 2851 |   -1.76 2932 |  -22.34 2891 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Jade Campbell             =  -3.47      136  |   -1.68 2838 |   -1.79 2944 |  -37.36 3127 |  Niagara
3002  Ella Meabon               =  -3.47      307  |   -2.31 3051 |   -1.16 2635 |  -14.49 2539 |  Colgate
3003  Jayla Koser               =  -3.47      287  |   -2.19 3027 |   -1.28 2717 |  -27.13 3012 |  Mount St. Mary's
3004  Talia Harris              =  -3.47      280  |   -1.54 2771 |   -1.93 2995 |  -19.86 2792 |  Kent St.
3005  Chloe Sisco               =  -3.48      214  |   -2.46 3085 |   -1.02 2542 |  -27.59 3023 |  Chicago St.
3006  Samari Taylor             =  -3.48      346  |   -1.67 2830 |   -1.81 2955 |  -25.46 2979 |  Coppin St.
3007  Ahmani Klabunde           =  -3.49      241  |   -0.90 2357 |   -2.59 3117 |  -16.49 2635 |  Queens (NC)
3008  Karmen McDuffie           =  -3.50      103  |   -1.76 2884 |   -1.73 2924 |  -41.75 3148 |  Mount St. Mary's
3009  Jade Brown                =  -3.50      229  |   -3.22 3148 |   -0.27 1859 |  -17.89 2707 |  Omaha
3010  Cadence Johnson           =  -3.51      159  |   -2.35 3060 |   -1.16 2637 |  -21.74 2865 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jamie Kent                =  -3.51      352  |   -1.38 2672 |   -2.14 3042 |  -20.59 2819 |  Merrimack
3012  Joy Osigwe                =  -3.52      136  |   -1.26 2614 |   -2.26 3065 |  -21.21 2839 |  Fordham
3013  Ava Smith                 =  -3.52      302  |   -1.72 2860 |   -1.80 2948 |  -17.61 2693 |  Utah Tech
3014  Kennedy Coles             =  -3.52      188  |   -1.87 2934 |   -1.65 2894 |  -28.42 3040 |  Niagara
3015  Clara Glad                =  -3.53      417  |   -1.88 2939 |   -1.65 2893 |  -19.80 2788 |  Eastern Ill.
3016  Bailey Burns              =  -3.53      190  |   -2.44 3081 |   -1.09 2595 |  -43.76 3154 |  Texas Southern
3017  Mariam Alowonle           =  -3.53      135  |   -1.88 2940 |   -1.65 2895 |  -39.66 3141 |  Grambling
3018  Asia Wilson               =  -3.53      305  |   -1.32 2644 |   -2.22 3060 |  -13.32 2477 |  Buffalo
3019  Maren McKenna             =  -3.54      119  |   -2.21 3032 |   -1.33 2747 |  -21.83 2866 |  Utah Valley
3020  Nahia Esnaola             =  -3.55      193  |   -1.64 2815 |   -1.91 2990 |  -36.56 3120 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jaela Smith               =  -3.56      192  |   -2.17 3023 |   -1.39 2771 |  -37.57 3131 |  Alcorn
3022  Dezuray McGill            =  -3.56      197  |   -2.09 3001 |   -1.47 2814 |  -16.47 2633 |  North Florida
3023  Alana Shields             =  -3.58      154  |   -1.20 2579 |   -2.37 3086 |  -38.03 3134 |  Prairie View
3024  Lena Most                 =  -3.60      122  |   -0.74 2228 |   -2.86 3136 |  -31.15 3077 |  Cal Poly
3025  Vanessa Wimberly          =  -3.60      260  |   -1.82 2913 |   -1.78 2943 |  -24.61 2948 |  Alabama A&M
3026  Faye Williams             =  -3.61      235  |   -2.58 3105 |   -1.03 2556 |  -26.77 3006 |  Southeast Mo. St.
3027  Emerson Thompson          =  -3.64      264  |   -1.69 2842 |   -1.95 2999 |  -22.16 2883 |  Campbell
3028  Jaida Helm                =  -3.64      247  |   -1.23 2594 |   -2.41 3091 |  -30.85 3075 |  Delaware St.
3029  Kaylynn Janes             =  -3.65      160  |   -3.04 3140 |   -0.61 2190 |  -27.45 3020 |  UNI
3030  Marianah Achol            =  -3.67      265  |   -1.93 2950 |   -1.74 2927 |  -37.56 3130 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Payton Miller             =  -3.68      332  |   -2.25 3042 |   -1.44 2791 |  -20.47 2812 |  Northwestern St.
3032  Briana Young              =  -3.69      181  |   -2.24 3038 |   -1.45 2801 |  -18.20 2721 |  Buffalo
3033  Noelle Hubert             =  -3.71      335  |   -2.26 3045 |   -1.45 2805 |  -26.66 3003 |  Northern Ky.
3034  Sidney Skrobot            =  -3.71      147  |   -3.16 3144 |   -0.55 2135 |  -26.21 2997 |  Western Ill.
3035  Nihoa Dunn                =  -3.72      290  |   -0.59 2098 |   -3.13 3146 |  -21.64 2858 |  Portland St.
3036  Sophia Zufelt             =  -3.72      287  |   -1.54 2769 |   -2.18 3053 |  -18.82 2744 |  Utah Tech
3037  Michaela Bogans           =  -3.73      327  |   -3.27 3150 |   -0.46 2050 |  -34.27 3111 |  Texas Southern
3038  Laura Ring                =  -3.74      258  |   -1.61 2797 |   -2.13 3040 |  -13.85 2504 |  Manhattan
3039  Demya Porter              =  -3.75      219  |   -2.23 3034 |   -1.51 2837 |  -37.63 3132 |  Southern U.
3040  Nicora Patrick            =  -3.75      143  |   -1.98 2968 |   -1.77 2939 |  -24.56 2943 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Sarah Hurley              =  -3.75      230  |   -1.29 2634 |   -2.46 3100 |  -13.03 2463 |  Cleveland St.
3042  Leigha Acoff              =  -3.75      192  |   -2.05 2987 |   -1.70 2916 |  -34.07 3108 |  Bellarmine
3043  Rosie Akot                =  -3.75      143  |   -2.99 3135 |   -0.76 2326 |  -33.92 3104 |  Long Beach St.
3044  Kailyn Berry              =  -3.77      236  |   -1.66 2829 |   -2.10 3035 |  -26.25 2998 |  Long Beach St.
3045  Gaia Castelli             =  -3.77      261  |   -1.62 2805 |   -2.15 3046 |  -27.49 3021 |  Northern Ky.
3046  Payton Futch              =  -3.78      188  |   -2.28 3049 |   -1.49 2831 |  -23.59 2921 |  Little Rock
3047  Danaeja Romero- Ah Sam    =  -3.78      285  |   -1.34 2656 |   -2.44 3096 |  -24.58 2944 |  Georgia St.
3048  Maja Dilen                =  -3.78      224  |   -1.61 2794 |   -2.17 3052 |  -24.27 2936 |  Wright St.
3049  DeAvion Wilson            =  -3.79      344  |   -1.81 2908 |   -1.98 3008 |  -33.55 3098 |  Texas Southern
3050  TRINITY.BUTLER            =  -3.79      259  |   -2.23 3036 |   -1.56 2855 |  -17.41 2681 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Mackenzie Joseph          =  -3.80      169  |   -2.08 2997 |   -1.73 2923 |  -34.25 3110 |  LSU New Orleans
3052  Annarose Tyre             =  -3.81      372  |   -0.46 1986 |   -3.35 3152 |  -14.41 2532 |  West Florida
3053  Jayden Scott              =  -3.81      363  |   -1.04 2482 |   -2.77 3131 |  -20.04 2799 |  Evansville
3054  Amira Ofunniyin           =  -3.82      188  |   -2.61 3109 |   -1.21 2676 |  -25.18 2971 |  Gardner-Webb
3055  Sophia Ross               =  -3.84      146  |   -2.58 3104 |   -1.26 2707 |  -27.85 3026 |  UNC Asheville
3056  Lucia Chico Fernandez     =  -3.84      128  |   -1.70 2847 |   -2.15 3047 |  -36.49 3118 |  Long Beach St.
3057  Triniti Ralston           =  -3.87      252  |   -2.40 3074 |   -1.47 2817 |  -29.04 3051 |  Bellarmine
3058  Niah Rhodes               =  -3.87      244  |   -0.40 1937 |   -3.47 3156 |  -22.01 2877 |  Florida A&M
3059  Jah'Nae Stevens           =  -3.87      131  |   -1.56 2775 |   -2.32 3073 |  -28.25 3038 |  Central Conn. St.
3060  Marina Artero             =  -3.88      405  |   -2.51 3098 |   -1.37 2763 |  -22.21 2886 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Alaina Nettles            =  -3.92      100  |   -1.61 2798 |   -2.31 3072 |  -40.93 3145 |  Charleston So.
3062  Lauren Nelson             =  -3.94      190  |   -1.80 2903 |   -2.14 3043 |  -39.67 3142 |  Alcorn
3063  Makayla Legette           =  -3.94      299  |   -2.45 3083 |   -1.49 2828 |  -21.93 2872 |  Gardner-Webb
3064  Chrishunti Walker         =  -3.96      116  |   -2.48 3092 |   -1.48 2823 |  -47.46 3160 |  Alcorn
3065  Taryn Thompson            =  -3.99      187  |   -2.61 3108 |   -1.38 2770 |  -26.96 3010 |  Gardner-Webb
3066  Terren Coffil             =  -3.99      359  |   -1.24 2605 |   -2.75 3129 |  -20.43 2810 |  South Alabama
3067  Nina Višnjevac            =  -4.00      181  |   -0.60 2114 |   -3.40 3154 |  -22.11 2880 |  American
3068  Lamaria Estridge          =  -4.00      213  |   -1.17 2557 |   -2.84 3135 |  -26.10 2993 |  Saint Peter's
3069  Sophie Locatelli          =  -4.01      353  |   -2.97 3130 |   -1.04 2559 |  -19.92 2794 |  Stetson
3070  Jazlyn Johnson            =  -4.01      119  |   -1.62 2800 |   -2.39 3089 |  -47.13 3157 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Natalie Barnes            =  -4.02      229  |   -2.18 3025 |   -1.84 2968 |  -23.09 2908 |  Samford
3072  Blessing Teamer           =  -4.02      162  |   -2.44 3082 |   -1.58 2862 |  -33.22 3093 |  Little Rock
3073  Delaney Cooper            =  -4.03      194  |   -2.16 3021 |   -1.87 2973 |  -30.76 3074 |  Coppin St.
3074  Madison Holden            =  -4.03      322  |   -0.87 2335 |   -3.16 3150 |  -23.56 2917 |  Grambling
3075  Valentina Vrcan           =  -4.03      296  |   -2.08 2998 |   -1.96 3001 |  -17.00 2660 |  Central Conn. St.
3076  Mia Smith                 =  -4.04      174  |   -1.87 2933 |   -2.17 3051 |  -28.08 3030 |  Lipscomb
3077  Tacko Sy                  =  -4.04      130  |   -2.05 2986 |   -1.99 3011 |  -43.12 3152 |  Bellarmine
3078  Dejah Morris              =  -4.06      219  |   -1.90 2944 |   -2.16 3048 |  -37.51 3129 |  Texas Southern
3079  Ixana Winters             =  -4.08      357  |   -2.18 3024 |   -1.90 2989 |  -25.09 2966 |  Mississippi Val.
3080  Jordan Jackson            =  -4.08      384  |   -0.59 2100 |   -3.49 3157 |  -18.03 2713 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Sille-Liis Mölder         =  -4.08      195  |   -2.44 3079 |   -1.64 2888 |  -22.53 2896 |  A&M-Corpus Christi
3082  Sierra Chambers           =  -4.10      345  |   -2.32 3052 |   -1.78 2941 |  -13.98 2511 |  Nevada
3083  Micah Cooper              =  -4.11      240  |   -1.03 2471 |   -3.09 3145 |  -32.74 3090 |  Southeastern La.
3084  Dacarra Ward              =  -4.11      270  |   -1.99 2976 |   -2.12 3039 |  -24.68 2951 |  Southeast Mo. St.
3085  Jacque Giron              =  -4.11      155  |   -2.98 3133 |   -1.13 2616 |  -40.61 3144 |  Prairie View
3086  Mazzy O'Brien             =  -4.12      213  |   -2.79 3120 |   -1.33 2749 |  -29.13 3053 |  Chicago St.
3087  Asha Walker               =  -4.14      132  |   -2.50 3097 |   -1.63 2885 |  -31.54 3081 |  A&M-Corpus Christi
3088  JADORE.HAYES.HAYES        =  -4.14      289  |   -1.59 2789 |   -2.55 3110 |  -19.13 2757 |  South Carolina St.
3089  Coumba Keita              =  -4.15      204  |   -3.25 3149 |   -0.90 2458 |  -32.91 3091 |  Bellarmine
3090  Violeta Rojas             =  -4.17      259  |   -2.48 3091 |   -1.69 2911 |  -27.11 3011 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Aaliyah Youngblood        =  -4.17      367  |   -0.38 1925 |   -3.78 3161 |   -8.49 2187 |  Indiana St.
3092  Tajenae Gooden            =  -4.17      349  |   -0.47 2000 |   -3.70 3160 |  -31.19 3078 |  LSU New Orleans
3093  CHASE.THOMAS              =  -4.19      497  |   -2.20 3029 |   -1.99 3013 |  -14.13 2517 |  South Carolina St.
3094  Jordan Brooks             =  -4.21      209  |   -2.24 3037 |   -1.97 3004 |  -25.87 2988 |  Gardner-Webb
3095  Sylia Vigka               =  -4.22      105  |   -2.06 2990 |   -2.16 3049 |  -50.22 3161 |  Wagner
3096  Keona McGee               =  -4.22      383  |   -1.65 2820 |   -2.57 3115 |  -25.46 2980 |  Chicago St.
3097  Mia Brockmeyer            =  -4.22       96  |   -1.69 2844 |   -2.53 3106 |  -36.25 3117 |  Colgate
3098  Alana Powell              =  -4.22      358  |   -2.45 3084 |   -1.77 2938 |  -25.33 2975 |  Mount St. Mary's
3099  Jailenn Green             =  -4.24      216  |   -1.81 2909 |   -2.42 3092 |  -31.87 3085 |  Central Mich.
3100  LaNicia Parker            =  -4.24      325  |   -1.80 2904 |   -2.43 3095 |  -20.99 2833 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Kayce Hyman               =  -4.27      268  |   -2.61 3110 |   -1.66 2897 |  -30.12 3069 |  Bellarmine
3102  Janai Jordan              =  -4.28      276  |   -2.23 3035 |   -2.05 3023 |  -18.27 2724 |  West Florida
3103  Layla Mapp                =  -4.28      124  |   -1.72 2859 |   -2.56 3113 |  -46.14 3156 |  Wagner
3104  Gabrielle Edo             =  -4.31      240  |   -2.76 3117 |   -1.55 2850 |  -33.99 3105 |  LSU New Orleans
3105  Zara Sestan               =  -4.32      372  |   -3.70 3159 |   -0.62 2206 |  -24.82 2956 |  Charleston So.
3106  Genesis Schneeberg        =  -4.35      263  |   -2.26 3046 |   -2.09 3033 |  -24.20 2932 |  Campbell
3107  Avani Tella               =  -4.39      246  |   -3.52 3154 |   -0.87 2431 |  -12.51 2433 |  Mercer
3108  Abigail Shoff             =  -4.40      308  |   -2.42 3077 |   -1.98 3006 |  -20.76 2823 |  Saint Mary's (CA)
3109  Skye Pepp                 =  -4.40      357  |   -2.83 3123 |   -1.57 2858 |  -28.77 3048 |  Delaware St.
3110  Jahzara Leamon            =  -4.41      119  |   -2.36 3064 |   -2.05 3024 |  -47.32 3158 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Valentina Saric           =  -4.41      315  |   -3.36 3152 |   -1.04 2562 |  -26.81 3007 |  Mount St. Mary's
3112  Rhian Comery              =  -4.42      400  |   -0.23 1746 |   -4.19 3163 |  -27.14 3013 |  LSU New Orleans
3113  Nseije Ortiz              =  -4.43      276  |   -3.10 3143 |   -1.33 2744 |  -20.90 2827 |  CSU Bakersfield
3114  Jada Landers              =  -4.45      209  |   -2.86 3125 |   -1.59 2867 |  -38.68 3138 |  Texas Southern
3115  Dzenifera Rieksta         =  -4.48      240  |   -2.14 3016 |   -2.34 3081 |  -31.95 3086 |  Northern Ky.
3116  Mahogany Cottingham       =  -4.49      245  |   -3.91 3160 |   -0.58 2162 |  -33.01 3092 |  Delaware St.
3117  Amanda Baumgarte          =  -4.50      326  |   -2.62 3111 |   -1.88 2977 |  -14.44 2536 |  Manhattan
3118  Chloe Crawford            =  -4.52      196  |   -2.24 3039 |   -2.28 3070 |  -37.24 3125 |  N.C. Central
3119  Shiriah Harris            =  -4.55      204  |   -2.85 3124 |   -1.70 2913 |  -27.18 3014 |  Gardner-Webb
3120  Courtney Swider           =  -4.58      179  |   -2.12 3009 |   -2.47 3103 |  -25.52 2981 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Taylor Crawford           =  -4.58      138  |   -1.72 2853 |   -2.87 3137 |  -37.12 3124 |  Mississippi Val.
3122  Mihjae Hayes              =  -4.61      378  |   -1.81 2905 |   -2.80 3132 |  -28.39 3039 |  Morgan St.
3123  Agatha Agba               =  -4.61      190  |   -2.41 3076 |   -2.20 3056 |  -39.68 3143 |  Wagner
3124  Becca Milon               =  -4.66      274  |   -2.11 3006 |   -2.55 3111 |  -25.53 2982 |  Northwestern St.
3125  Rylee Sagester            =  -4.66      308  |   -1.28 2628 |   -3.38 3153 |  -23.61 2922 |  Wright St.
3126  Zainab Olalekan           =  -4.68      192  |   -1.78 2891 |   -2.90 3140 |  -19.25 2762 |  UTEP
3127  Gabby Sweeney             =  -4.69      197  |   -2.99 3134 |   -1.70 2918 |  -17.95 2709 |  Rider
3128  Alisha Nunley             =  -4.74      226  |   -3.31 3151 |   -1.42 2784 |  -43.32 3153 |  Southern U.
3129  Iva Cholakoska            =  -4.76      230  |   -2.29 3050 |   -2.47 3104 |  -32.33 3088 |  Charleston So.
3130  Lauren Cummings           =  -4.77      224  |   -2.13 3013 |   -2.64 3120 |  -33.31 3094 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Kaylie Carr               =  -4.77      193  |   -2.89 3126 |   -1.88 2980 |  -37.34 3126 |  Prairie View
3132  Eboni Clay                =  -4.80      407  |   -3.58 3156 |   -1.22 2683 |  -29.55 3061 |  N.C. Central
3133  Telynn Lee-Rose           =  -4.82      360  |   -2.93 3129 |   -1.89 2983 |  -28.14 3033 |  Mississippi Val.
3134  Jayla Cornelius           =  -4.83      322  |   -2.19 3026 |   -2.63 3118 |  -37.42 3128 |  Texas Southern
3135  Destinie Gordon           =  -4.85      407  |   -2.47 3089 |   -2.37 3087 |  -27.23 3016 |  LSU New Orleans
3136  Jalyn Moore               =  -5.07      339  |   -2.34 3058 |   -2.73 3126 |  -24.89 2959 |  Niagara
3137  Ja'la Douglas             =  -5.08      317  |   -2.44 3080 |   -2.64 3119 |  -31.04 3076 |  Mississippi Val.
3138  Jillian Dingler           =  -5.08      411  |   -3.38 3153 |   -1.70 2919 |  -17.54 2688 |  Central Conn. St.
3139  Eva Andrews               =  -5.09      301  |   -2.07 2993 |   -3.02 3142 |  -29.12 3052 |  Mount St. Mary's
3140  Jada Johnson              =  -5.10      121  |   -1.51 2754 |   -3.59 3159 |  -51.16 3163 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Sophia Edwin              =  -5.17      462  |   -2.97 3131 |   -2.20 3055 |  -26.48 3001 |  LSU New Orleans
3142  Joi Williams              =  -5.22      314  |   -3.94 3161 |   -1.27 2715 |  -24.90 2960 |  Merrimack
3143  Saray White               =  -5.30      154  |   -2.12 3012 |   -3.17 3151 |  -27.90 3027 |  CSUN
3144  Bryana Block              =  -5.33      412  |   -3.69 3158 |   -1.64 2886 |  -28.48 3041 |  Mississippi Val.
3145  Sydnei Marshall           =  -5.39      383  |   -1.80 2901 |   -3.58 3158 |  -29.52 3060 |  Mississippi Val.
3146  Kenya Ramsey              =  -5.42      127  |   -3.16 3145 |   -2.27 3066 |  -53.57 3164 |  Morgan St.
3147  Kaiden Kreinhagen         =  -5.42      435  |   -2.71 3115 |   -2.71 3125 |  -23.50 2913 |  Evansville
3148  Alyssa Febres             =  -5.48      246  |   -2.34 3057 |   -3.14 3148 |  -28.24 3037 |  Presbyterian
3149  Sierra Patricio           =  -5.50      253  |   -2.80 3121 |   -2.70 3123 |  -29.95 3067 |  Saint Peter's
3150  Grace Strickland          =  -5.51      286  |   -2.98 3132 |   -2.53 3108 |  -39.66 3140 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Alivia Landy              =  -5.59      279  |   -4.56 3162 |   -1.02 2548 |  -37.79 3133 |  Wagner
3152  Victoria Morris           =  -5.59      496  |   -2.77 3118 |   -2.82 3133 |  -28.58 3043 |  N.C. Central
3153  Jada Morgan               =  -5.69      178  |   -2.82 3122 |   -2.87 3139 |  -45.79 3155 |  Alcorn
3154  Shrouq Amer               =  -5.75      358  |   -3.22 3147 |   -2.53 3107 |  -33.52 3096 |  N.C. Central
3155  Sofia Ekh                 =  -5.95      387  |   -3.18 3146 |   -2.77 3130 |  -28.09 3032 |  Charleston So.
3156  Sami Mancini              =  -6.09      242  |   -1.96 2958 |   -4.13 3162 |  -33.75 3101 |  Utah St.
3157  Mia Carter                =  -6.10      266  |   -3.08 3142 |   -3.02 3143 |  -32.26 3087 |  Chicago St.
3158  Chardae Rumph             =  -6.14      198  |   -3.00 3137 |   -3.14 3147 |  -41.96 3150 |  Morgan St.
3159  Joyce Mulumba             =  -6.22      254  |   -3.07 3141 |   -3.15 3149 |  -38.14 3135 |  Mississippi Val.
3160  Skylah Kemp               =  -6.27      273  |   -1.96 2961 |   -4.31 3164 |  -36.59 3122 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 19
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Janna Dauer               =  -6.31      166  |   -3.61 3157 |   -2.70 3124 |  -50.82 3162 |  Wagner
3162  Jisca Bila                =  -6.45      200  |   -3.01 3138 |   -3.43 3155 |  -41.11 3146 |  Niagara
3163  Lana Beslic               =  -7.30      292  |   -4.62 3163 |   -2.68 3122 |  -41.48 3147 |  Wagner
3164  Marisa Gant               =  -7.33      322  |   -4.77 3164 |   -2.55 3112 |  -33.61 3099 |  Chicago St.
```
