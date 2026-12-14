# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-12. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 12 Saturday, 1773 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 82+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.78      374  |   +5.77    2 |   +4.02    3 |  +53.15    3 |  LSU
   2  JuJu Watkins              =  +9.43      317  |   +4.86   15 |   +4.57    1 |  +37.86   45 |  Southern California
   3  Syla Swords               =  +9.01      350  |   +5.45    5 |   +3.56   11 |  +44.56   16 |  Michigan
   4  Olivia Olson              =  +8.65      341  |   +5.08   11 |   +3.58    9 |  +44.66   15 |  Michigan
   5  Jada Williams             =  +8.37      372  |   +4.85   16 |   +3.53   12 |  +50.48    5 |  LSU
   6  Ajsa Sivka                =  +8.19      294  |   +4.69   18 |   +3.49   15 |  +43.08   24 |  Kentucky
   7  Te'Yala Delfosse          =  +8.13      332  |   +5.34    6 |   +2.79   55 |  +43.57   22 |  Michigan
   8  Zamareya Jones            =  +7.99      359  |   +4.91   14 |   +3.08   30 |  +35.75   62 |  Louisville
   9  Tessa Johnson             =  +7.87      355  |   +5.00   12 |   +2.87   52 |  +31.41  115 |  South Carolina
  10  Aubrey Galvan             =  +7.82      384  |   +5.32    7 |   +2.50   87 |  +34.16   78 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.78      286  |   +3.99   38 |   +3.79    7 |  +56.08    1 |  LSU
  12  Jayda Clark               =  +7.71      307  |   +4.46   28 |   +3.26   23 |  +38.98   40 |  Texas
  13  Madison Booker            =  +7.48      325  |   +4.59   19 |   +2.90   50 |  +37.69   47 |  Texas
  14  Breya Cunningham          =  +7.43      247  |   +5.48    4 |   +1.94  208 |  +44.69   14 |  Texas
  15  Kendall Dudley            =  +7.29      295  |   +4.58   20 |   +2.71   63 |  +43.69   21 |  Michigan
  16  Dallas Loughridge         =  +7.19      304  |   +4.98   13 |   +2.21  137 |  +44.15   19 |  Michigan
  17  Bryanna Preston           =  +7.14      266  |   +5.08   10 |   +2.05  183 |  +39.06   39 |  Texas
  18  ZaKiyah Johnson           =  +7.11      296  |   +3.92   44 |   +3.19   26 |  +54.15    2 |  LSU
  19  Jadyn Wooten              =  +7.06      380  |   +4.51   24 |   +2.55   77 |  +34.54   75 |  TCU
  20  Joyce Edwards             =  +7.02      299  |   +4.33   32 |   +2.69   65 |  +32.79   95 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Berry Wallace             =  +7.01      271  |   +5.96    1 |   +1.05  619 |  +40.28   32 |  Illinois
  22  Saniyah Hall              =  +6.96      286  |   +4.05   36 |   +2.91   46 |  +35.69   64 |  Southern California
  23  Donovyn Hunter            =  +6.93      311  |   +3.60   62 |   +3.33   20 |  +30.79  124 |  UCLA
  24  Hannah Hidalgo            =  +6.93      378  |   +4.55   21 |   +2.38  103 |  +28.85  151 |  Notre Dame
  25  Jenica Lewis              =  +6.92      301  |   +5.31    8 |   +1.61  328 |  +31.05  121 |  Notre Dame
  26  Jaloni Cambridge          =  +6.84      327  |   +4.45   29 |   +2.39  102 |  +26.44  207 |  Ohio St.
  27  Tianna Thompson           =  +6.81      306  |   +4.46   27 |   +2.34  110 |  +39.42   37 |  Baylor
  28  Yuting Deng               =  +6.78      317  |   +5.48    3 |   +1.30  465 |  +28.05  164 |  Oklahoma St.
  29  Gabby Minus               =  +6.78      272  |   +3.73   55 |   +3.05   32 |  +36.48   58 |  Tennessee
  30  Chloe Kitts               =  +6.78      259  |   +3.73   56 |   +3.04   33 |  +32.57  102 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jazzy Davidson            =  +6.77      310  |   +5.25    9 |   +1.52  358 |  +34.02   81 |  Southern California
  32  Tajianna Roberts          =  +6.71      359  |   +4.50   25 |   +2.20  142 |  +31.53  112 |  Louisville
  33  Monique Bobongie          =  +6.63      282  |   +3.30   85 |   +3.33   21 |  +36.23   61 |  Michigan St.
  34  Laila Reynolds            =  +6.61      262  |   +3.04  103 |   +3.56   10 |  +49.77    7 |  LSU
  35  Sarah Strong              =  +6.57      408  |   +3.45   71 |   +3.12   27 |  +14.51  540 |  UConn
  36  Clara Strack              =  +6.56      256  |   +3.32   84 |   +3.24   24 |  +43.14   23 |  Kentucky
  37  Gal Raviv                 =  +6.54      358  |   +3.76   54 |   +2.78   57 |  +29.51  143 |  Miami (FL)
  38  Imari Berry               =  +6.46      316  |   +4.54   23 |   +1.93  215 |  +34.99   69 |  Louisville
  39  Agot Makeer               =  +6.33      302  |   +4.72   17 |   +1.61  325 |  +28.33  160 |  South Carolina
  40  Sienna Betts              =  +6.29      266  |   +2.79  132 |   +3.51   14 |  +31.69  111 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kaylene Smikle            =  +6.29      337  |   +3.88   46 |   +2.41   97 |  +29.95  139 |  Tennessee
  42  Avery Howell              =  +6.25      331  |   +4.17   33 |   +2.08  170 |  +30.07  137 |  Washington
  43  Grace Grocholski          =  +6.25      354  |   +3.48   70 |   +2.77   58 |  +27.00  188 |  Minnesota
  44  Ashlynn Shade             =  +6.17      359  |   +4.55   22 |   +1.62  322 |  +15.85  490 |  UConn
  45  Kate Koval                =  +6.07      309  |   +4.03   37 |   +2.04  187 |  +36.59   57 |  Baylor
  46  Trinity Turner            =  +6.05      354  |   +3.93   43 |   +2.13  155 |  +34.55   74 |  Baylor
  47  KK Arnold                 =  +6.05      345  |   +3.13   98 |   +2.93   44 |  +16.44  465 |  UConn
  48  Mikayla Blakes            =  +6.04      402  |   +3.66   58 |   +2.38  105 |  +30.29  135 |  Vanderbilt
  49  Kennedy Smith             =  +6.02      298  |   +3.96   41 |   +2.06  179 |  +31.93  107 |  Southern California
  50  LeeLee Bell               =  +5.93      339  |   +2.84  127 |   +3.09   29 |  +26.96  191 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Amiah Hargrove            =  +5.88      228  |   +2.05  293 |   +3.83    6 |  +40.54   31 |  Nebraska
  52  Jerzy Robinson            =  +5.87      244  |   +3.58   65 |   +2.29  117 |  +32.76   96 |  South Carolina
  53  Talaysia Cooper           =  +5.86      278  |   +1.86  354 |   +4.00    4 |  +30.80  123 |  Ole Miss
  54  MiLaysia Fulwiley         =  +5.81      248  |   +2.37  209 |   +3.44   18 |  +49.88    6 |  LSU
  55  Samyha Suffren            =  +5.77      285  |   +3.81   49 |   +1.96  201 |  +29.20  149 |  Virginia Tech
  56  Addy Nyemchek             =  +5.76      327  |   +4.08   35 |   +1.68  303 |  +26.65  201 |  Indiana
  57  Mackenly Randolph         =  +5.67      229  |   +4.49   26 |   +1.18  537 |  +33.82   86 |  Louisville
  58  Jovana Popovic            =  +5.66      398  |   +2.97  109 |   +2.69   64 |  +12.98  594 |  UConn
  59  Diana Collins             =  +5.65      256  |   +2.59  166 |   +3.07   31 |  +39.55   36 |  Kentucky
  60  Emely Rodriguez           =  +5.65      269  |   +1.80  381 |   +3.84    5 |  +21.23  326 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Kylee Kitts               =  +5.65      263  |   +2.73  138 |   +2.91   45 |  +27.80  171 |  Ohio St.
  62  Britt Prince              =  +5.62      300  |   +3.38   74 |   +2.24  133 |  +35.24   66 |  Nebraska
  63  Sahara Williams           =  +5.61      376  |   +3.34   81 |   +2.27  123 |  +25.77  217 |  Oklahoma
  64  Asia Boone                =  +5.57      278  |   +3.32   83 |   +2.24  128 |  +38.10   43 |  Kentucky
  65  Kennedy Blair             =  +5.54      310  |   +3.23   88 |   +2.32  115 |  +32.10  106 |  Michigan St.
  66  Jade Tillman              =  +5.53      203  |   +3.60   61 |   +1.93  218 |  +34.98   70 |  Ole Miss
  67  Chazadi Wright            =  +5.53      368  |   +3.29   87 |   +2.24  131 |  +22.17  302 |  Iowa
  68  Sayvia Sellers            =  +5.52      316  |   +3.98   40 |   +1.54  353 |  +29.28  147 |  Washington
  69  Liv McGill                =  +5.51      307  |   +3.79   52 |   +1.73  287 |  +26.32  209 |  Oklahoma St.
  70  Destiny Jackson           =  +5.50      151  |   +3.63   60 |   +1.87  234 |  +49.68    8 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Milou van Vliet           =  +5.49      156  |   +2.87  123 |   +2.63   74 |  +29.23  148 |  Fairfield
  72  Gretchen Dolan            =  +5.48      219  |   +3.86   47 |   +1.62  324 |  +39.86   34 |  Illinois
  73  Taylor Stremlow           =  +5.47      235  |   +3.57   66 |   +1.90  229 |  +27.41  179 |  Iowa
  74  Tara Daye                 =  +5.46      374  |   +3.77   53 |   +1.69  300 |  +24.19  255 |  Rutgers
  75  Clara Bielefeld           =  +5.45      244  |   +2.11  276 |   +3.34   19 |  +37.29   50 |  TCU
  76  Favour Nwaedozi           =  +5.39      262  |   +3.36   77 |   +2.03  189 |  +28.55  157 |  Mississippi St.
  77  Riley Nelson              =  +5.39      211  |   +1.95  321 |   +3.44   17 |  +24.19  256 |  Duke
  78  Jessica Dimaro            =  +5.35      260  |   +2.40  202 |   +2.95   38 |  +30.47  128 |  Virginia Tech
  79  Aaliyah Crump             =  +5.35      227  |   +2.45  192 |   +2.90   48 |  +23.22  277 |  Duke
  80  Courtney Ogden            =  +5.31      220  |   +1.99  311 |   +3.32   22 |  +42.36   27 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Taliyah Henderson         =  +5.30      263  |   +2.20  248 |   +3.09   28 |  +27.04  187 |  Clemson
  82  Kathy-Emma Otto           =  +5.28      200  |   +2.34  221 |   +2.94   41 |  +36.90   55 |  Michigan St.
  83  Allison Weidner           =  +5.27      219  |   +2.89  119 |   +2.38  104 |  +38.79   41 |  Nebraska
  84  Savannah Swords           =  +5.26      257  |   +3.32   82 |   +1.94  212 |  +36.26   60 |  Kentucky
  85  Zahirah Walton            =  +5.22      315  |   +2.71  141 |   +2.51   86 |  +19.98  364 |  West Virginia
  86  Madison St. Rose          =  +5.22      326  |   +4.41   31 |   +0.81  795 |  +27.85  170 |  Notre Dame
  87  Tamar Singer              =  +5.19      399  |   +1.15  669 |   +4.05    2 |  +26.93  193 |  Butler
  88  Tilda Trygger             =  +5.19      271  |   +2.89  121 |   +2.30  116 |  +30.57  127 |  Washington
  89  KK Bransford              =  +5.15      272  |   +2.35  217 |   +2.79   54 |  +27.94  167 |  UCLA
  90  Amarachi Kimpson          =  +5.13      328  |   +2.59  165 |   +2.55   79 |  +28.30  162 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jada Eads                 =  +5.12      278  |   +2.45  194 |   +2.67   67 |  +26.22  213 |  Tennessee
  92  Libby Fandel              =  +5.12      358  |   +3.14   96 |   +1.98  198 |  +14.42  546 |  Kansas
  93  Leila Wells               =  +5.11      316  |   +2.37  211 |   +2.74   61 |  +26.68  200 |  Virginia Tech
  94  Theryn Hallock            =  +5.10      276  |   +2.58  168 |   +2.52   84 |  +31.82  109 |  Michigan St.
  95  Jacy Abii                 =  +5.10      309  |   +2.86  124 |   +2.24  129 |  +27.99  166 |  Notre Dame
  96  Alayna West               =  +5.09      300  |   +3.04  104 |   +2.05  181 |  +32.58  101 |  Alabama
  97  Jessie-May Hall           =  +5.09      279  |   +4.43   30 |   +0.66  918 |  +31.84  108 |  TCU
  98  Elif Istanbulluoglu       =  +5.09      238  |   +2.18  253 |   +2.91   47 |  +34.58   73 |  Louisville
  99  Kate Sears                =  +5.07      271  |   +2.83  128 |   +2.24  132 |  +28.04  165 |  Virginia Tech
 100  Addi Mack                 =  +5.06      315  |   +2.53  176 |   +2.53   83 |  +20.42  353 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Sara Sambolic             =  +5.05      138  |   +2.59  164 |   +2.46   91 |  +44.54   17 |  Michigan St.
 102  Kate Harpring             =  +5.05      348  |   +2.51  181 |   +2.53   81 |  +14.46  542 |  North Carolina
 103  Gisella Maul              =  +5.04      283  |   +2.79  131 |   +2.25  126 |  +26.39  208 |  California
 104  Uche Izoje                =  +5.03      321  |   +2.40  201 |   +2.63   72 |  +19.23  380 |  Syracuse
 105  McKenna Woliczko          =  +5.00      286  |   +4.12   34 |   +0.88  740 |  +25.05  233 |  Iowa
 106  Zya Vann                  =  +4.97      227  |   +3.21   91 |   +1.76  272 |  +37.14   52 |  Texas
 107  Clara Silva               =  +4.96      316  |   +2.68  146 |   +2.28  122 |  +31.78  110 |  TCU
 108  Amari Whiting             =  +4.95      280  |   +1.73  408 |   +3.22   25 |  +24.20  253 |  Iowa
 109  Gia Cooke                 =  +4.94      346  |   +3.34   79 |   +1.60  335 |  +19.11  384 |  West Virginia
 110  Timea Gardiner            =  +4.92      253  |   +2.95  112 |   +1.96  202 |  +29.46  145 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jordyn Jackson            =  +4.92      199  |   +3.29   86 |   +1.62  321 |  +27.49  178 |  Maryland
 112  Jordan Lee                =  +4.91      338  |   +2.70  143 |   +2.21  138 |  +27.00  189 |  South Carolina
 113  Fadima Tall               =  +4.81      377  |   +3.49   69 |   +1.33  452 |  +11.86  636 |  Princeton
 114  Ahnay Adams               =  +4.81      320  |   +2.52  179 |   +2.29  119 |  +27.53  176 |  Miami (FL)
 115  Naomi White               =  +4.81      303  |   +3.05  102 |   +1.75  276 |  +24.80  238 |  Tennessee
 116  Brooklyn Stewart          =  +4.79      278  |   +2.87  122 |   +1.92  223 |  +27.90  168 |  Oklahoma
 117  Laci Steele               =  +4.77      241  |   +1.33  577 |   +3.45   16 |  +24.61  243 |  Wisconsin
 118  McKinna Brackens          =  +4.74      320  |   +3.42   72 |   +1.32  456 |  +27.71  174 |  Arizona St.
 119  Shaila Nde                =  +4.72      410  |   +2.48  189 |   +2.25  127 |  +18.37  405 |  Kansas St.
 120  Ava Heiden                =  +4.70      276  |   +1.70  418 |   +3.00   35 |  +24.36  251 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Anovia Sheals             =  +4.70      420  |   +2.97  108 |   +1.73  288 |  +10.61  695 |  George Mason
 122  Brihanna Crittendon       =  +4.69      170  |   +1.17  657 |   +3.51   13 |  +39.59   35 |  Texas
 123  Desiree Wooten            =  +4.68      396  |   +2.70  142 |   +1.98  199 |  +14.86  525 |  NC State
 124  Natalie Potts             =  +4.67      231  |   +3.16   94 |   +1.51  368 |  +36.47   59 |  Nebraska
 125  Solè Williams             =  +4.63      305  |   +3.13   97 |   +1.50  373 |  +20.08  361 |  Florida St.
 126  Lety Vasconcelos          =  +4.62      136  |   +1.98  315 |   +2.64   70 |  +46.13   13 |  Illinois
 127  Aaliyah Chavez            =  +4.62      326  |   +2.28  235 |   +2.34  113 |  +18.93  385 |  Oklahoma
 128  Toby Fournier             =  +4.61      198  |   +2.39  207 |   +2.22  135 |  +22.38  292 |  Duke
 129  Alicia Tournebize         =  +4.61      126  |   +2.15  259 |   +2.46   92 |  +44.22   18 |  South Carolina
 130  Lanie Grant               =  +4.57      325  |   +3.80   50 |   +0.77  821 |  +29.82  140 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Ayla McDowell             =  +4.51       93  |   +2.17  255 |   +2.34  111 |  +51.41    4 |  South Carolina
 132  Rashunda Jones            =  +4.50      330  |   +2.69  144 |   +1.81  257 |  +26.85  194 |  Arizona St.
 133  Jess-Mine Zodia           =  +4.50      184  |   +2.44  197 |   +2.07  176 |  +34.11   79 |  Miami (FL)
 134  Kailey Woolston           =  +4.48      351  |   +2.50  186 |   +1.98  196 |  +21.17  329 |  BYU
 135  Karlee White              =  +4.48      386  |   +3.34   78 |   +1.13  565 |   +8.30  827 |  Harvard
 136  Aniya Trent               =  +4.48      269  |   +2.32  225 |   +2.16  150 |  +26.81  195 |  Virginia Tech
 137  Daniela Abies             =  +4.45      301  |   +2.59  163 |   +1.86  239 |  +18.47  398 |  St. John's (NY)
 138  Brooklyn Meyer            =  +4.45      250  |   +3.98   39 |   +0.47 1097 |   +8.90  795 |  South Dakota St.
 139  Aaliyah Moore             =  +4.38      237  |   +2.19  251 |   +2.19  144 |  +26.31  211 |  Tennessee
 140  Sienna Harvey             =  +4.36      343  |   +2.12  273 |   +2.24  130 |  +19.60  370 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Devin Coppinger           =  +4.35      310  |   +3.38   73 |   +0.97  670 |  +26.73  199 |  Washington
 142  Lara Somfai               =  +4.35      293  |   +2.36  215 |   +1.99  195 |  +32.55  103 |  TCU
 143  Brinley Cannon            =  +4.34      318  |   +2.50  184 |   +1.84  249 |  +21.90  305 |  BYU
 144  Mykelle Richards          =  +4.30      183  |   +1.34  572 |   +2.96   37 |  +37.03   53 |  Alabama
 145  Jada Richard              =  +4.27      301  |   +1.85  359 |   +2.42   96 |  +25.93  215 |  Ole Miss
 146  Kennedy Klick             =  +4.24      178  |   +3.22   89 |   +1.03  636 |  +31.40  116 |  Minnesota
 147  Madison Morson            =  +4.24      237  |   +1.59  455 |   +2.64   69 |  +28.41  159 |  Arizona St.
 148  Natalie Kussow            =  +4.22      343  |   +3.34   80 |   +0.88  741 |  +24.14  257 |  Minnesota
 149  Taissa Queiroz            =  +4.22      228  |   +1.67  428 |   +2.55   78 |  +20.18  358 |  North Carolina
 150  Zakiya Stephenson         =  +4.21      316  |   +1.46  517 |   +2.74   60 |  +14.22  553 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Reese Beaty               =  +4.20      303  |   +2.51  182 |   +1.70  299 |  +23.27  274 |  Mississippi St.
 152  Reese Ross                =  +4.20      305  |   +2.26  238 |   +1.94  211 |  +34.02   82 |  Baylor
 153  Blanca Quinonez           =  +4.17      284  |   +1.23  631 |   +2.94   40 |  +12.42  618 |  UConn
 154  Lena Girardi              =  +4.16      329  |   +2.74  137 |   +1.41  412 |  +18.61  392 |  Utah
 155  Mia Woolfolk              =  +4.15      315  |   +2.10  279 |   +2.05  184 |  +29.37  146 |  Vanderbilt
 156  Sara Okeke                =  +4.14      223  |   +3.90   45 |   +0.24 1300 |  +33.85   84 |  Southern California
 157  Ashlyn Watkins            =  +4.13      231  |   +2.37  212 |   +1.76  271 |  +28.49  158 |  South Carolina
 158  Adriana Díaz              =  +4.13      172  |   +3.94   42 |   +0.19 1374 |  +28.81  152 |  Ohio St.
 159  Skye Belker               =  +4.12      372  |   +1.49  510 |   +2.63   73 |  +11.33  658 |  Princeton
 160  Camille Williams          =  +4.09      110  |   +3.07  100 |   +1.02  640 |  +48.47    9 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Ashley Sofilkanich        =  +4.09      184  |   +1.88  348 |   +2.21  139 |  +42.82   26 |  Michigan
 162  Maddie Webber             =  +4.07      189  |   +2.93  117 |   +1.15  562 |  +37.02   54 |  Illinois
 163  Aaliyah Guyton            =  +4.07      210  |   +3.37   75 |   +0.69  890 |  +35.69   63 |  Illinois
 164  Saniya Jackson            =  +4.06      338  |   +1.91  341 |   +2.16  149 |  +26.06  214 |  Butler
 165  Rylie Theuerkauf          =  +4.06      294  |   +2.35  218 |   +1.70  298 |  +27.07  185 |  Tennessee
 166  Meredith Venner           =  +4.05      171  |   +2.95  115 |   +1.10  582 |  +37.81   46 |  Pittsburgh
 167  Kennadi Williams          =  +4.05      214  |   +1.24  618 |   +2.80   53 |  +34.98   71 |  Nebraska
 168  Lucia Yenes               =  +4.04      245  |   +3.11   99 |   +0.94  693 |  +16.15  476 |  San Francisco
 169  Naomi Jones               =  +4.03      243  |   +2.58  167 |   +1.45  399 |  +28.96  150 |  Alabama
 170  Judit Valero              =  +4.03      331  |   +1.03  741 |   +3.00   36 |  +27.24  180 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Edina Strausz             =  +4.02      252  |   +1.93  329 |   +2.09  166 |  +24.53  245 |  Tulane
 172  Alexia Weaver             =  +4.02      308  |   +1.99  312 |   +2.03  190 |  +17.66  428 |  Louisiana Tech
 173  Madison Greene            =  +4.01      249  |   +1.94  323 |   +2.07  174 |  +31.10  120 |  Vanderbilt
 174  Meredith Mayes            =  +4.01      154  |   +2.40  204 |   +1.61  329 |  +24.72  241 |  Abilene Christian
 175  Laila Hull                =  +4.00      211  |   +2.06  291 |   +1.95  206 |  +20.17  359 |  North Carolina
 176  Kennedy Simpson           =  +4.00      169  |   +2.16  256 |   +1.84  246 |  +34.04   80 |  Tulane
 177  Alana Obianozie           =  +3.99      256  |   +1.90  342 |   +2.08  169 |  +21.15  330 |  Louisiana Tech
 178  Maya Makalusky            =  +3.98      254  |   +2.54  175 |   +1.44  403 |  +28.33  161 |  Indiana
 179  Kiyomi McMiller           =  +3.98      283  |   +2.40  206 |   +1.58  340 |  +12.63  607 |  Florida
 180  Malia Samuels             =  +3.98      332  |   +2.13  268 |   +1.85  245 |  +23.39  270 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ace Austin                =  +3.97      394  |   +2.66  147 |   +1.30  458 |  +25.61  220 |  Alabama
 182  Taylor Feldman            =  +3.96      158  |   +2.10  278 |   +1.86  240 |  +25.57  222 |  High Point
 183  Isimenme Ozzy-Momodu      =  +3.96      202  |   +2.66  149 |   +1.30  463 |  +28.75  153 |  Oklahoma
 184  Delaney Thomas            =  +3.96      195  |   +1.82  377 |   +2.14  154 |  +21.53  314 |  Duke
 185  Taliah Scott              =  +3.96      357  |   +3.19   93 |   +0.76  825 |  +30.28  136 |  Baylor
 186  Taryn Barbot              =  +3.94      339  |   +2.72  140 |   +1.22  508 |  +27.15  183 |  Pittsburgh
 187  Logan Nissley             =  +3.94      162  |   +2.95  111 |   +0.98  661 |  +34.21   77 |  Nebraska
 188  Stailee Heard             =  +3.92      371  |   +2.91  118 |   +1.01  644 |  +20.91  338 |  Oklahoma St.
 189  Tjasa Turnsek             =  +3.92      306  |   +1.87  350 |   +2.05  185 |  +19.98  363 |  Iowa St.
 190  Qadence Samuels           =  +3.91      359  |   +3.02  105 |   +0.89  730 |  +13.47  576 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Julia Scott               =  +3.91      150  |   +2.05  292 |   +1.86  241 |  +33.18   92 |  Clemson
 192  Tianna Chambers           =  +3.89      285  |   +2.13  267 |   +1.76  274 |  +29.51  142 |  Alabama
 193  Lola Lampley              =  +3.89      187  |   +1.78  392 |   +2.11  164 |  +43.78   20 |  LSU
 194  Janeya Grant              =  +3.89      285  |   +1.35  569 |   +2.53   80 |  +18.43  400 |  St. John's (NY)
 195  Claire O'Connor           =  +3.87      193  |   +2.28  236 |   +1.58  339 |  +22.33  296 |  Colorado
 196  Cearah Parchment          =  +3.86      166  |   +2.52  180 |   +1.34  446 |  +38.29   42 |  Illinois
 197  Tzoana Tampakou           =  +3.85      239  |   +1.80  387 |   +2.06  180 |  +21.80  308 |  Kansas St.
 198  Mackenzie Nelson          =  +3.85      334  |   +0.23 1315 |   +3.61    8 |  +20.70  341 |  Clemson
 199  Me'Arah O'Neal            =  +3.84      242  |   +1.44  524 |   +2.40   98 |  +37.24   51 |  Kentucky
 200  Jordan Marshall           =  +3.82      284  |   +1.23  627 |   +2.59   76 |  +19.15  382 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Khamil Pierre             =  +3.82      367  |   +2.79  130 |   +1.03  632 |  +13.85  563 |  NC State
 202  Justine Loubens           =  +3.80       89  |   +1.75  401 |   +2.05  182 |  +46.16   12 |  South Carolina
 203  Tori Oehrlein             =  +3.79      215  |   +3.36   76 |   +0.43 1144 |  +27.52  177 |  Minnesota
 204  Giselle Janowski          =  +3.78      196  |   +1.54  481 |   +2.24  134 |  +22.86  283 |  Wisconsin
 205  Jana Sallman              =  +3.78      217  |   +1.85  360 |   +1.93  217 |  +14.87  524 |  Grand Canyon
 206  Autumn Fleary             =  +3.77      210  |   +1.91  337 |   +1.86  242 |  +19.45  373 |  Duke
 207  Vernell Atamah            =  +3.76      193  |   +2.00  307 |   +1.76  273 |  +37.66   48 |  Vanderbilt
 208  Ayanna-Sarai Darrington   =  +3.75      177  |   +2.29  232 |   +1.47  393 |  +31.45  114 |  Arizona St.
 209  Madison Francis           =  +3.74      281  |   +2.77  133 |   +0.97  668 |  +22.87  282 |  Mississippi St.
 210  Avary Cain                =  +3.72      309  |   +3.05  101 |   +0.67  908 |  +18.01  414 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Sophia Vital              =  +3.72      337  |   +2.16  258 |   +1.56  345 |  +11.81  637 |  Rhode Island
 212  Ava Watson                =  +3.71      290  |   +1.52  494 |   +2.19  145 |  +19.69  369 |  Ohio St.
 213  Alex-Anne Bessette        =  +3.71      218  |   +2.84  126 |   +0.86  749 |  +22.36  295 |  Iowa St.
 214  Chloe Briggs              =  +3.71      350  |   +1.83  367 |   +1.87  235 |  +10.09  721 |  California Baptist
 215  Lizzy Spaight             =  +3.70      133  |   +1.93  324 |   +1.77  268 |  +39.95   33 |  Texas
 216  Ryann Bennett             =  +3.70      186  |   +2.97  107 |   +0.72  867 |  +31.21  117 |  Southern California
 217  Kymora Johnson            =  +3.69      386  |   +3.53   68 |   +0.16 1409 |  +11.62  650 |  Virginia
 218  Melissa Guillet           =  +3.69      221  |   +2.94  116 |   +0.75  846 |  +24.46  248 |  Mississippi St.
 219  Olivia Hutcherson         =  +3.68      336  |   +1.33  575 |   +2.35  109 |   +9.83  737 |  Princeton
 220  Bella Hines               =  +3.68      236  |   +2.17  254 |   +1.51  369 |  +33.06   93 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Maddi Stewart             =  +3.67      163  |   +0.98  767 |   +2.69   66 |  +37.89   44 |  Nebraska
 222  Ashlyn Koupal             =  +3.66      219  |   +2.64  153 |   +1.02  642 |  +32.26  105 |  Nebraska
 223  Bri McDaniel              =  +3.65      236  |   +1.91  336 |   +1.74  281 |  +14.88  522 |  Maryland
 224  Ari Long                  =  +3.64      368  |   +2.54  174 |   +1.09  591 |  +15.74  493 |  Oregon
 225  Gina Garcia               =  +3.63      404  |   +2.76  134 |   +0.88  745 |  +16.70  453 |  Kansas St.
 226  Marta Llompart            =  +3.63      370  |   +2.29  233 |   +1.34  445 |  +18.05  412 |  Houston
 227  Achol Akot                =  +3.62      269  |   +2.00  308 |   +1.62  323 |  +14.71  531 |  North Carolina
 228  Brooke Quarles-Daniels    =  +3.61       98  |   +1.73  406 |   +1.88  233 |  +41.88   29 |  South Carolina
 229  Sydney Benally            =  +3.60      318  |   +1.88  347 |   +1.72  291 |  +21.45  319 |  BYU
 230  Shawnee Nordstrom         =  +3.59      281  |   +2.35  220 |   +1.24  496 |  +12.74  603 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Nevaeh Jackson            =  +3.59      373  |   +1.50  501 |   +2.08  168 |  +25.17  231 |  Butler
 232  Nikki Kerstein            =  +3.58      173  |   +1.52  496 |   +2.06  177 |  +27.89  169 |  Wisconsin
 233  Rainey Welson             =  +3.58      229  |   +1.31  585 |   +2.27  124 |  +20.11  360 |  Maryland
 234  Diawna Carter-Hartley     =  +3.57      233  |   +2.59  162 |   +0.97  667 |  +14.39  549 |  Xavier
 235  Kenzie Hare               =  +3.57      358  |   +2.29  231 |   +1.28  474 |  +22.04  303 |  Indiana
 236  Leah Macy                 =  +3.56      350  |   +1.99  310 |   +1.57  343 |  +23.33  272 |  Notre Dame
 237  Trista Fayta              =  +3.55      316  |   +2.34  222 |   +1.22  512 |  +18.36  406 |  Illinois St.
 238  Kennedy Cambridge         =  +3.54      314  |   +0.52 1097 |   +3.02   34 |  +19.28  379 |  Ohio St.
 239  Kylie Torrence            =  +3.54      243  |   +1.32  582 |   +2.22  136 |  +30.40  133 |  Alabama
 240  Chyra Evans               =  +3.54      287  |   +1.87  349 |   +1.66  309 |  +18.55  394 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Emilee Fox                =  +3.53      245  |   +3.69   57 |   -0.16 1750 |   +7.70  865 |  South Dakota St.
 242  Cassie Gallagher          =  +3.53      327  |   +2.42  198 |   +1.11  580 |   +7.15  908 |  Marshall
 243  Evalyse Cole              =  +3.51      287  |   +0.90  817 |   +2.61   75 |   +7.86  854 |  Toledo
 244  Nunu Agara                =  +3.50      284  |   +1.31  588 |   +2.19  143 |  +16.58  456 |  Maryland
 245  Audi Crooks               =  +3.50      324  |   +2.45  195 |   +1.05  615 |  +21.48  318 |  Oklahoma St.
 246  Anna Minaeva              =  +3.49      199  |   +1.98  314 |   +1.51  365 |  +42.01   28 |  LSU
 247  Jade Weathersby           =  +3.48      205  |   +2.06  288 |   +1.42  408 |  +13.34  581 |  Florida
 248  Claire Johnson            =  +3.47      250  |   +1.91  335 |   +1.56  346 |  +14.70  532 |  Murray St.
 249  Ja'Mia Harris             =  +3.47      276  |   +1.19  649 |   +2.28  121 |  +14.63  538 |  Auburn
 250  Ruby Whitehorn            =  +3.46      315  |   +2.02  301 |   +1.44  404 |  +25.35  227 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Hilke Feldrappe           =  +3.46      325  |   +0.70  957 |   +2.76   59 |   +9.24  777 |  Columbia
 252  Mia Pauldo                =  +3.46      445  |   +2.89  120 |   +0.56 1009 |  +18.39  402 |  Rutgers
 253  Erin Woodson              =  +3.46      214  |   +2.60  161 |   +0.86  755 |  +17.53  431 |  Abilene Christian
 254  Addison Baxter            =  +3.46      246  |   +1.01  750 |   +2.45   94 |  +19.16  381 |  Miami (OH)
 255  Carys Baker               =  +3.45      265  |   +1.87  351 |   +1.58  341 |  +30.43  130 |  Louisville
 256  Mara Braun                =  +3.45      349  |   +2.65  150 |   +0.80  803 |  +22.33  297 |  Minnesota
 257  Amori Jarrett             =  +3.43      215  |   +1.67  432 |   +1.77  267 |  +15.49  505 |  Rhode Island
 258  Anaya Hardy               =  +3.43      281  |   +1.40  542 |   +2.04  188 |  +24.75  239 |  Notre Dame
 259  Rusne Augustinaite        =  +3.42      236  |   +1.36  562 |   +2.06  178 |  +23.67  268 |  Clemson
 260  Divine Tumba              =  +3.41      185  |   +2.14  262 |   +1.27  478 |  +22.23  299 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Olivia Vukosa             =  +3.41      185  |   +0.47 1133 |   +2.94   43 |  +15.20  512 |  UConn
 262  Kennedy Fauntleroy        =  +3.40      319  |   +2.49  187 |   +0.91  720 |  +21.04  333 |  Tennessee
 263  Meeyah Green              =  +3.38      151  |   +1.85  363 |   +1.53  357 |  +30.01  138 |  Clemson
 264  Sofia Ceppellotti         =  +3.37      318  |   +2.08  285 |   +1.29  469 |  +23.36  271 |  Texas St.
 265  Kennedy Sanders           =  +3.36      262  |   +1.99  309 |   +1.37  433 |  +16.48  462 |  Colorado
 266  Macie Phifer              =  +3.36      222  |   +1.23  625 |   +2.13  157 |  +21.56  313 |  Mississippi St.
 267  Mecailin Marshall         =  +3.35      249  |   +1.92  331 |   +1.43  406 |  +16.53  459 |  Colorado
 268  Oluchi Okananwa           =  +3.35      286  |   +2.85  125 |   +0.50 1064 |  +15.70  495 |  Maryland
 269  Elsa Lemmilä              =  +3.34      253  |   +0.44 1152 |   +2.90   49 |  +20.43  352 |  Ohio St.
 270  Danyella Mporokoso        =  +3.34      281  |   +3.56   67 |   -0.22 1834 |  +18.91  386 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Kennedie Shuler           =  +3.34      295  |   +2.41  200 |   +0.93  702 |   +7.91  849 |  Oregon St.
 272  Elodie Lutbert            =  +3.33      307  |   +2.33  224 |   +1.00  649 |  +19.13  383 |  Houston
 273  Kalysta Martin            =  +3.33      169  |   +1.64  443 |   +1.69  301 |  +14.25  552 |  North Texas
 274  Ehis Etute                =  +3.33      349  |   +3.64   59 |   -0.32 1934 |  +15.98  483 |  Oregon
 275  Trinity Jones             =  +3.33      254  |   +1.39  547 |   +1.94  210 |  +16.48  461 |  Maryland
 276  Jessica Peterson          =  +3.32      281  |   +0.92  806 |   +2.40   99 |  +14.22  554 |  Auburn
 277  Filipa Barros             =  +3.32      339  |   +2.19  250 |   +1.12  570 |  +16.05  478 |  Utah
 278  Savannah Catalon          =  +3.31      409  |   +1.19  648 |   +2.13  156 |   +3.69 1184 |  Seton Hall
 279  Nuria Jurjo               =  +3.31      214  |   +1.38  550 |   +1.93  216 |  +21.94  304 |  Miami (OH)
 280  Tatum Greene              =  +3.30      256  |   +1.43  526 |   +1.87  237 |  +20.61  348 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jana El Alfy              =  +3.29      141  |   +1.39  544 |   +1.90  226 |  +21.31  322 |  UConn
 282  Ambrosia Cole             =  +3.29      328  |   +0.93  802 |   +2.36  108 |  +15.97  484 |  Texas Tech
 283  Taryn Sides               =  +3.27      457  |   +0.74  933 |   +2.53   82 |  +15.43  507 |  Kansas St.
 284  Ellie Muller              =  +3.26      216  |   +3.16   95 |   +0.10 1480 |  +17.10  444 |  Missouri
 285  Jordin Blackmon           =  +3.25      261  |   +1.59  457 |   +1.67  308 |  +20.67  343 |  Rice
 286  Nya Smith                 =  +3.25      335  |   +1.76  397 |   +1.49  382 |  +16.15  474 |  Georgia
 287  Fatou Diakite             =  +3.25      273  |   +2.60  159 |   +0.65  928 |  +15.00  518 |  South Fla.
 288  Lulu Twidale              =  +3.25      330  |   +2.04  297 |   +1.21  518 |  +20.61  347 |  California
 289  Gianna Corbitt            =  +3.25      234  |   +1.52  491 |   +1.72  290 |  +26.56  204 |  Miami (FL)
 290  Ahrray Young              =  +3.24      218  |   +1.09  705 |   +2.15  152 |  +13.09  585 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jacy Weisbrod             =  +3.22      118  |   +1.29  592 |   +1.93  214 |  +32.61  100 |  Butler
 292  Mary Moses Amaniyo        =  +3.22      251  |   +1.09  703 |   +2.12  159 |   +9.39  767 |  UTEP
 293  Keziah Lofton             =  +3.22      100  |   +0.96  783 |   +2.26  125 |  +46.52   11 |  Oklahoma
 294  Ruby Perkins              =  +3.22      317  |   +1.05  729 |   +2.16  146 |  +21.03  335 |  California
 295  Katie Collins             =  +3.21      311  |   +2.65  151 |   +0.57 1003 |  +10.28  711 |  Penn
 296  Ny'Ceara Pryor            =  +3.21      348  |   +1.80  386 |   +1.41  411 |  +14.97  520 |  St. John's (NY)
 297  Meghan Andersen           =  +3.21      289  |   +1.66  436 |   +1.56  349 |  +10.52  700 |  Fairfield
 298  Laia Conesa               =  +3.19      288  |   +2.31  226 |   +0.88  736 |  +17.22  440 |  Utah
 299  Olivia Jones              =  +3.17      378  |   +2.40  205 |   +0.77  820 |   +6.98  919 |  Harvard
 300  Lola Donez                =  +3.17      246  |   +0.69  966 |   +2.48   88 |  +15.94  486 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Rachel Thatcher           =  +3.16      315  |   +2.20  249 |   +0.96  673 |  +10.52  699 |  Penn
 302  Fliss Henderson           =  +3.16      295  |   +1.56  470 |   +1.60  334 |   +7.61  871 |  Columbia
 303  Macie Arzner              =  +3.15      174  |   +1.67  427 |   +1.48  386 |  +30.66  126 |  Pittsburgh
 304  Fatmata Janneh            =  +3.15      267  |   +2.18  252 |   +0.96  674 |  +22.70  288 |  Tennessee
 305  Adaline Sheplee           =  +3.14      286  |   +2.46  190 |   +0.68  901 |  +16.97  449 |  Wisconsin
 306  Hannah Chicken            =  +3.13      273  |   +1.23  629 |   +1.90  227 |  +18.45  399 |  Illinois St.
 307  Shania James              =  +3.12      326  |   +1.01  752 |   +2.12  161 |  +10.91  678 |  SMU
 308  Jordan Speiser            =  +3.12      343  |   +2.04  295 |   +1.08  597 |  +20.57  350 |  Oklahoma
 309  Cali Smallwood            =  +3.11      165  |   +2.64  152 |   +0.47 1103 |  +27.21  181 |  Mississippi St.
 310  Jasmine Brown-Hagger      =  +3.11      193  |   +2.29  230 |   +0.82  788 |  +34.45   76 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Hope Hassmann             =  +3.10      281  |   +2.36  213 |   +0.74  855 |  +15.96  485 |  Idaho
 312  Pania Davis               =  +3.09      117  |   +2.26  237 |   +0.82  782 |  +36.62   56 |  Southern California
 313  Keanna Salave'a           =  +3.07      222  |   +1.18  653 |   +1.90  228 |  +18.38  403 |  Idaho
 314  Erica Gribble             =  +3.07       92  |   +2.22  247 |   +0.85  762 |  +33.38   90 |  Virginia
 315  Saniyah Craig             =  +3.06      293  |   +1.83  368 |   +1.23  504 |  +11.11  668 |  Temple
 316  Candy Edokpaigbe          =  +3.06      356  |   +1.42  535 |   +1.63  318 |  +10.81  687 |  San Francisco
 317  Marya Boiko               =  +3.05      111  |   +1.19  647 |   +1.87  238 |  +33.92   83 |  Maryland
 318  Ciara Byars               =  +3.04       89  |   +1.80  384 |   +1.24  501 |  +47.08   10 |  Michigan
 319  Shannon Dowell            =  +3.03      281  |   +1.85  361 |   +1.19  536 |  +20.36  355 |  California
 320  Taylor Barbot             =  +3.03      297  |   +2.30  227 |   +0.73  858 |  +26.65  202 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Milan Brown               =  +3.03      320  |   +0.09 1450 |   +2.95   39 |  +15.10  516 |  Georgia
 322  Ariyana Cradle            =  +3.03      198  |   +1.29  591 |   +1.73  285 |  +28.56  155 |  Louisville
 323  Mya Babbitt               =  +3.02      259  |   +2.26  239 |   +0.76  838 |  +19.83  367 |  Iowa St.
 324  Anya McKenzie             =  +3.00      159  |   +1.80  382 |   +1.20  524 |  +19.38  376 |  New Hampshire
 325  Arisa Ihara               =  +3.00      298  |   +2.34  223 |   +0.66  913 |  +16.51  460 |  Richmond
 326  Clare Coyle               =  +3.00      369  |   +1.08  710 |   +1.92  220 |  +12.77  601 |  Furman
 327  Nevaeh Thomas             =  +3.00      319  |   +2.09  280 |   +0.91  716 |  +16.66  454 |  Illinois St.
 328  Isi Etute                 =  +2.98      200  |   +1.80  389 |   +1.19  533 |  +30.71  125 |  Texas
 329  Lili Krasovec             =  +2.96      284  |   +0.80  893 |   +2.16  148 |  +25.67  219 |  Butler
 330  Albina Syla               =  +2.96      212  |   +1.70  419 |   +1.25  490 |  +25.60  221 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Josephine Fontana         =  +2.94      264  |   +1.83  372 |   +1.12  574 |  +18.07  411 |  Richmond
 332  Milena Lund               =  +2.94      174  |   +1.93  325 |   +1.01  645 |  +16.33  470 |  UMass Lowell
 333  Addison Deal              =  +2.93      295  |   +3.19   92 |   -0.26 1876 |  +17.36  435 |  Wisconsin
 334  Olivia Hamlin             =  +2.93      358  |   +2.68  145 |   +0.25 1297 |  +18.78  389 |  BYU
 335  Amber Tretter             =  +2.93      196  |   +0.94  795 |   +1.99  194 |  +22.28  298 |  Miami (OH)
 336  Lainie Douglas            =  +2.92      274  |   +1.93  326 |   +0.99  656 |   +9.81  740 |  Missouri St.
 337  Samantha Voll             =  +2.92      195  |   +1.41  537 |   +1.51  367 |  +10.40  706 |  St. Thomas (MN)
 338  Anete Adler               =  +2.91      107  |   +1.83  369 |   +1.08  596 |  +27.07  186 |  Colorado
 339  Zennia Thomas             =  +2.91      243  |   +2.24  244 |   +0.67  905 |  +23.23  276 |  Rutgers
 340  Caliyah DeVillasee        =  +2.91      352  |   +1.92  334 |   +0.99  655 |   +9.27  774 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Aiyana Mitchell           =  +2.91      223  |   +1.52  497 |   +1.39  419 |  +28.15  163 |  Vanderbilt
 342  Shay Bollin               =  +2.90      200  |   +1.64  441 |   +1.26  484 |  +21.10  331 |  Wisconsin
 343  Kaylah Turner             =  +2.90      304  |   +2.75  135 |   +0.15 1424 |  +10.02  723 |  Temple
 344  Ky'She Lunan              =  +2.90      298  |   +0.94  792 |   +1.95  205 |  +15.24  511 |  NC State
 345  Lay Fantroy               =  +2.89      270  |   +1.14  675 |   +1.76  275 |  +23.22  278 |  Texas St.
 346  Zoe Borter                =  +2.89      246  |   +1.18  650 |   +1.71  293 |  +14.02  558 |  UC Santa Barbara
 347  Katie Fiso                =  +2.89      407  |   +3.86   48 |   -0.97 2525 |  +13.61  571 |  Oregon
 348  Kassie Ingram             =  +2.88      262  |   +1.12  683 |   +1.76  270 |   +8.53  816 |  Marshall
 349  Leah Harmon               =  +2.87      252  |   +1.72  413 |   +1.16  553 |  +24.59  244 |  Minnesota
 350  Jill Jekot                =  +2.87      263  |   +2.14  261 |   +0.73  862 |   +1.81 1341 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Nene Ndiaye               =  +2.87      362  |   +2.62  157 |   +0.25 1298 |  +19.33  377 |  Oklahoma St.
 352  Khady Leye                =  +2.87      287  |   +3.79   51 |   -0.93 2483 |  +12.82  600 |  NC State
 353  Phoenix Stotijn           =  +2.85      259  |   +1.06  722 |   +1.79  260 |  +14.67  535 |  Auburn
 354  Rhyan Mogel               =  +2.85      217  |   +1.00  755 |   +1.85  244 |  +15.98  482 |  Portland
 355  Mailien Rolf              =  +2.85      306  |   +1.62  445 |   +1.23  506 |  +10.60  697 |  SMU
 356  Gigi Bower                =  +2.85      123  |   +1.55  478 |   +1.30  459 |  +13.92  561 |  Ohio
 357  Nevaeh Foster             =  +2.84      276  |   +1.51  499 |   +1.33  451 |  +11.17  666 |  UIC
 358  Emily Fisher              =  +2.84      167  |   +0.86  849 |   +1.97  200 |  +30.92  122 |  Nebraska
 359  Grace McCallop            =  +2.83      199  |   +0.88  836 |   +1.94  209 |  +21.63  312 |  Arkansas
 360  Savannah Henderson        =  +2.82      254  |   +2.64  154 |   +0.18 1386 |  +19.50  372 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jacey Boesel              =  +2.81      207  |   +1.62  446 |   +1.20  525 |  +17.57  430 |  Idaho
 362  Gracie Merkle             =  +2.81      212  |   +1.97  318 |   +0.84  767 |  +25.24  230 |  Minnesota
 363  Taylor Barnes             =  +2.81      320  |   +1.57  468 |   +1.25  494 |  +20.64  345 |  California
 364  Talexa Weeter             =  +2.81      164  |   +0.83  864 |   +1.98  197 |  +26.99  190 |  Oklahoma St.
 365  Aga Makurat               =  +2.81      321  |   +1.83  370 |   +0.98  666 |  +16.46  463 |  Florida St.
 366  Maggie Mendelson          =  +2.81      256  |   +0.29 1264 |   +2.51   85 |   +9.43  764 |  Pepperdine
 367  Natasa Tausova            =  +2.80      207  |   +2.12  272 |   +0.68  895 |  +14.44  543 |  San Francisco
 368  Emma Broliron             =  +2.79      145  |   +0.72  947 |   +2.08  172 |  +29.46  144 |  Michigan St.
 369  Kyndal Walker             =  +2.79      143  |   +1.47  516 |   +1.32  455 |   +6.40  963 |  Georgia Tech
 370  Aneisha Scott             =  +2.78      350  |   +2.56  171 |   +0.23 1327 |  +14.63  537 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Journey Houston           =  +2.77      209  |   +2.15  260 |   +0.62  947 |  +20.31  356 |  Iowa
 372  Adeang Ring               =  +2.77      174  |   +1.65  437 |   +1.11  575 |  +15.85  488 |  Virginia
 373  Maya Anderson             =  +2.77      116  |   +0.61 1024 |   +2.15  151 |  +33.69   88 |  Ole Miss
 374  Halle Vice                =  +2.77       98  |   +1.25  611 |   +1.51  362 |  +25.91  216 |  Marquette
 375  Rachael Okokoh            =  +2.77      160  |   +0.29 1268 |   +2.48   90 |  +30.41  131 |  Ole Miss
 376  Zoe Best                  =  +2.76      278  |   +0.89  832 |   +1.87  236 |   +4.09 1151 |  Charlotte
 377  Caitlin Kramer            =  +2.75      327  |   +1.54  480 |   +1.21  516 |  +18.15  409 |  Colorado St.
 378  Alexia Bujold             =  +2.75      335  |   +1.25  615 |   +1.50  372 |   +7.81  857 |  UAlbany
 379  Natassja Kolff            =  +2.75       83  |   +1.07  715 |   +1.68  304 |  +39.11   38 |  Rutgers
 380  Tanja Valancic            =  +2.74      295  |   +1.89  344 |   +0.85  765 |   -0.44 1538 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Ellie Brueggemann         =  +2.73      193  |   +3.59   63 |   -0.86 2432 |  +21.38  321 |  Oklahoma St.
 382  Maya Foz                  =  +2.72      267  |   +1.51  498 |   +1.21  513 |   +9.41  766 |  Grand Canyon
 383  Saniya Burks              =  +2.72      314  |   +1.68  425 |   +1.04  626 |  +22.19  301 |  Texas St.
 384  Skylar Forbes             =  +2.72      321  |   +1.89  345 |   +0.83  778 |  +15.48  506 |  West Virginia
 385  Mary Ashley Stevenson     =  +2.70      298  |   +0.94  798 |   +1.76  269 |   +8.22  834 |  Columbia
 386  Khyala Ngodu              =  +2.69      265  |   +0.89  829 |   +1.81  258 |  +16.55  457 |  West Virginia
 387  Laura Williams            =  +2.69      154  |   +0.85  854 |   +1.83  251 |  +27.71  173 |  Southern California
 388  Lilly Williams            =  +2.68      116  |   +1.63  444 |   +1.05  623 |  +33.82   85 |  Michigan St.
 389  Mariam Traore             =  +2.67      138  |   +2.45  193 |   +0.22 1330 |  +26.47  205 |  BYU
 390  Bree Robinson             =  +2.67      365  |   +0.56 1065 |   +2.12  162 |   +9.78  743 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Camdyn Nelson             =  +2.67      338  |   +2.40  203 |   +0.27 1277 |   +6.30  967 |  Northwestern
 392  Riley Makalusky           =  +2.66      172  |   +1.49  511 |   +1.18  541 |  +24.97  236 |  Tennessee
 393  Bonnie Deas               =  +2.66      219  |   +0.81  888 |   +1.86  243 |  +23.94  263 |  UCLA
 394  Maysen Hill               =  +2.66      240  |   +2.08  284 |   +0.58  994 |  +28.56  156 |  Pittsburgh
 395  Addison Bjorn             =  +2.66      160  |   +2.55  172 |   +0.11 1471 |  +32.68   98 |  Texas
 396  Jocelyn Faison            =  +2.66      181  |   +0.83  869 |   +1.84  250 |  +21.00  337 |  Iowa
 397  Mafalda Monteiro          =  +2.66      174  |   +0.73  938 |   +1.93  213 |  +13.00  591 |  Bowling Green
 398  Brynn McGaughy            =  +2.65      269  |   +1.89  343 |   +0.76  835 |  +25.29  229 |  Washington
 399  Knisha Godfrey            =  +2.65      171  |   +1.28  597 |   +1.37  432 |  +31.14  119 |  Ole Miss
 400  Tori Schlagel             =  +2.65      263  |   +1.20  641 |   +1.45  401 |   +9.90  729 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Aaliyah Roberson          =  +2.65      278  |   +2.54  173 |   +0.11 1479 |  +26.28  212 |  Alabama
 402  Lourdes Da Silva Costa    =  +2.65      339  |   +0.80  890 |   +1.84  247 |   +9.20  778 |  George Mason
 403  LA Sneed                  =  +2.64      207  |   +2.53  177 |   +0.12 1469 |  +26.94  192 |  Oklahoma St.
 404  Jhai Johnson              =  +2.64      192  |   +1.28  599 |   +1.36  438 |  +30.40  132 |  Vanderbilt
 405  EJ Bender                 =  +2.64      179  |   +2.63  155 |   +0.01 1575 |   +6.98  920 |  Villanova
 406  Reychel Douglas           =  +2.64      152  |   +0.86  853 |   +1.78  262 |  +22.78  286 |  Rice
 407  Cyanne Coe                =  +2.64      222  |   +0.81  885 |   +1.83  252 |  +11.91  635 |  Fairfield
 408  Aurora Sørbye             =  +2.64      287  |   +2.36  214 |   +0.27 1276 |  +13.66  569 |  Wake Forest
 409  Zoey Ward                 =  +2.63      420  |   +2.13  269 |   +0.50 1073 |   +8.57  814 |  DePaul
 410  Aniah Alexis              =  +2.63      352  |   +0.71  950 |   +1.92  222 |  +16.15  473 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Maddyn Greenway           =  +2.62      172  |   +1.33  574 |   +1.29  468 |  +35.27   65 |  Kentucky
 412  Lainey Spear              =  +2.62      180  |   +1.65  440 |   +0.98  665 |  +17.39  434 |  Portland
 413  Sitaya Fagan              =  +2.62      149  |   +2.14  266 |   +0.49 1082 |  +32.45  104 |  Southern California
 414  Mataya Gayle              =  +2.62      308  |   +2.62  156 |   -0.00 1588 |   +9.00  790 |  Penn
 415  Grace Ezebilo             =  +2.62      365  |   +0.73  937 |   +1.89  232 |   +8.25  829 |  SMU
 416  Addison Harris            =  +2.62      158  |   -0.10 1643 |   +2.72   62 |   +7.25  900 |  Montana St.
 417  Olivia Jones              =  +2.61      315  |   +1.68  424 |   +0.93  698 |  +25.04  234 |  Vanderbilt
 418  Charnelle Hoof            =  +2.61      232  |   +0.52 1094 |   +2.09  167 |   +4.79 1090 |  Nicholls
 419  Mia Moore                 =  +2.61      318  |   +1.02  747 |   +1.59  336 |  +17.17  442 |  Clemson
 420  Jayda Brown               =  +2.61      211  |   -0.04 1575 |   +2.65   68 |  +24.86  237 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Brooke Coffey             =  +2.61      103  |   +0.50 1113 |   +2.11  165 |  +41.65   30 |  Alabama
 422  Sophie Burrows            =  +2.61      208  |   +2.96  110 |   -0.35 1976 |  +16.54  458 |  North Carolina
 423  Dakota Howard             =  +2.60      221  |   +0.44 1159 |   +2.16  147 |  +17.68  424 |  Georgia
 424  Destiny Agubata           =  +2.60      344  |   +2.62  158 |   -0.02 1600 |   +7.44  888 |  Georgetown
 425  Saniyah King              =  +2.59      287  |   +0.13 1404 |   +2.46   93 |   +5.01 1070 |  Seton Hall
 426  Chrysta Narcisse          =  +2.59      288  |   +0.22 1324 |   +2.37  106 |  +12.46  615 |  Southern Miss.
 427  Alicia Newell             =  +2.59      322  |   +1.64  442 |   +0.95  686 |   +7.72  864 |  George Washington
 428  Ally Sweeney              =  +2.58      376  |   +2.57  170 |   +0.02 1562 |  +13.71  567 |  Richmond
 429  Clarence Djuela           =  +2.58      100  |   +0.74  927 |   +1.84  248 |  +25.15  232 |  Georgetown
 430  Blessing Adebanjo         =  +2.58      173  |   +0.19 1352 |   +2.39  101 |  +19.83  366 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Emily McElmurry           =  +2.58      262  |   +2.01  304 |   +0.57 1005 |   +8.24  830 |  Eastern Wash.
 432  Aliyahna Morris           =  +2.57      285  |   +1.60  454 |   +0.98  664 |   +6.45  959 |  Arizona
 433  Maya Hernandez            =  +2.57      267  |   +1.49  508 |   +1.08  595 |  +10.41  705 |  LMU (CA)
 434  Emilee Skinner            =  +2.57      164  |   +1.22  634 |   +1.35  440 |  +17.25  436 |  Duke
 435  Callin Hake               =  +2.56      294  |   +1.37  556 |   +1.19  526 |  +18.49  397 |  Oklahoma St.
 436  Ines Noguero              =  +2.56      241  |   +1.74  405 |   +0.82  783 |   +7.75  862 |  Georgia Tech
 437  Doneelah Washington       =  +2.56      240  |   +1.09  706 |   +1.47  389 |  +25.42  225 |  Ole Miss
 438  Alisa Williams            =  +2.56      182  |   +1.70  417 |   +0.85  758 |  +24.39  250 |  Indiana
 439  Ines Goryanova            =  +2.56      169  |   +1.96  319 |   +0.60  974 |  +34.74   72 |  Baylor
 440  Ella Uriarte              =  +2.55      281  |   +1.36  559 |   +1.19  532 |  +14.84  527 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Lauryn Madsen             =  +2.55      223  |   +1.07  720 |   +1.48  385 |  +10.11  718 |  UC Irvine
 442  Bella Flemings            =  +2.54      193  |   +1.49  505 |   +1.05  622 |  +15.80  492 |  Duke
 443  Ja'Kyah Smith             =  +2.54      248  |   +0.76  920 |   +1.78  263 |  +22.81  284 |  Tulane
 444  Sophie Glancey            =  +2.54      276  |   +2.72  139 |   -0.18 1783 |   +9.84  736 |  Santa Clara
 445  Shailyn Pinkney           =  +2.53      117  |   +0.90  823 |   +1.63  317 |  +13.78  566 |  Seton Hall
 446  Reniya Kelly              =  +2.52      292  |   +1.80  388 |   +0.72  866 |  +10.25  712 |  North Carolina
 447  Kristina Ouimette         =  +2.50      260  |   +2.14  265 |   +0.36 1208 |   +6.14  980 |  Green Bay
 448  Amiya Joyner              =  +2.50      191  |   +1.97  317 |   +0.53 1037 |  +28.65  154 |  Louisville
 449  Jadyn Donovan             =  +2.50       95  |   +0.60 1037 |   +1.90  230 |  +25.52  223 |  Duke
 450  Bralyah Miller            =  +2.49       92  |   +1.89  346 |   +0.61  963 |  +21.27  324 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Hailey Adams              =  +2.49      361  |   +0.01 1519 |   +2.48   89 |  +15.52  503 |  Rice
 452  Gabby Grantham-Medley     =  +2.48      257  |   +2.50  183 |   -0.02 1607 |  +11.05  672 |  Duquesne
 453  Olivia Anderson           =  +2.48      139  |   +0.58 1050 |   +1.90  225 |  +18.67  390 |  UC Santa Barbara
 454  Alancia Ramsey            =  +2.48      251  |   +1.69  421 |   +0.79  812 |  +25.47  224 |  Pittsburgh
 455  Vittoria Blasigh          =  +2.48      450  |   +2.12  271 |   +0.36 1209 |  +11.17  665 |  UCF
 456  Rhema Collins             =  +2.48      193  |   +1.71  415 |   +0.77  822 |  +16.05  479 |  Texas Tech
 457  Maggie Warpus             =  +2.48      169  |   +0.70  958 |   +1.78  261 |  +10.66  692 |  Oregon St.
 458  Louann Battiston          =  +2.48      377  |   +0.19 1354 |   +2.29  120 |  +15.28  508 |  Rice
 459  Emily McDonald            =  +2.47      168  |   +2.29  229 |   +0.18 1391 |  +33.82   87 |  Kentucky
 460  Stefanie Ingram           =  +2.47      337  |   +1.84  365 |   +0.63  941 |  +11.99  631 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Meadow Roland             =  +2.46      249  |   +1.39  548 |   +1.08  602 |   +2.54 1275 |  UNLV
 462  Kayla Nelms               =  +2.46      176  |   +2.48  188 |   -0.02 1608 |  +31.17  118 |  Baylor
 463  Lauren Whittaker          =  +2.46      319  |   +1.25  612 |   +1.20  521 |   +6.76  934 |  Gonzaga
 464  Jamison Philip            =  +2.46      153  |   +0.63 1006 |   +1.82  254 |   +8.67  809 |  Montana St.
 465  Chloe Sotell              =  +2.45       95  |   +1.54  482 |   +0.91  710 |  +35.15   67 |  Maryland
 466  Shayla Smith              =  +2.45      306  |   +1.08  711 |   +1.38  430 |   +9.79  741 |  Temple
 467  Martina Anyango           =  +2.44      194  |   +1.71  416 |   +0.73  857 |  +17.07  446 |  Texas Tech
 468  Nylah Wilson              =  +2.44      176  |   +0.96  780 |   +1.48  388 |  +18.62  391 |  West Virginia
 469  Zania Socka-Nguemen       =  +2.43      259  |   +0.98  768 |   +1.45  397 |  +22.19  300 |  Indiana
 470  Kimora Fields             =  +2.43      166  |   +1.33  579 |   +1.11  581 |  +24.20  254 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Tiara Thompson            =  +2.43      154  |   +0.22 1325 |   +2.21  140 |  +17.80  421 |  UNCW
 472  Addy Brown                =  +2.41      229  |   +1.27  603 |   +1.14  563 |  +21.20  327 |  UCLA
 473  Dionna Gray               =  +2.41      157  |   -0.53 2061 |   +2.94   42 |  +12.95  596 |  Arizona
 474  LaNae' Corbett            =  +2.41      200  |   +0.01 1523 |   +2.40  100 |   +8.97  792 |  Elon
 475  Kendall Bennett           =  +2.38      401  |   +1.69  422 |   +0.69  893 |   +1.83 1339 |  Binghamton
 476  Mary Carter               =  +2.38      329  |   +1.47  514 |   +0.90  722 |  +10.18  714 |  Wake Forest
 477  Jailyn Banks              =  +2.37      231  |   +0.25 1303 |   +2.12  160 |  +14.40  547 |  Georgia
 478  Alicia Courthiau          =  +2.37      288  |   +2.06  289 |   +0.31 1247 |  +14.85  526 |  Wisconsin
 479  Lauren Olsen              =  +2.36      320  |   +2.66  148 |   -0.30 1911 |   +7.60  874 |  California Baptist
 480  Caya Smith                =  +2.36      276  |   +1.81  379 |   +0.55 1019 |  +23.86  266 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Johanna Potter            =  +2.36      191  |   +0.03 1502 |   +2.32  114 |  +10.84  686 |  Stony Brook
 482  Jillian Huerter           =  +2.36      235  |   +1.50  502 |   +0.85  757 |   +9.37  768 |  Fairfield
 483  Kierra Morrow             =  +2.35      200  |   +0.31 1253 |   +2.04  186 |   +6.74  936 |  Elon
 484  Tayla Thomas              =  +2.34      201  |   +1.74  403 |   +0.60  971 |  +23.89  265 |  Minnesota
 485  Kylee Fox                 =  +2.34      249  |   +2.82  129 |   -0.48 2100 |  +10.60  696 |  Santa Clara
 486  Jaeden Pratt              =  +2.34      217  |   +1.23  630 |   +1.11  578 |  +18.53  395 |  Illinois St.
 487  Tiffany Barbosa           =  +2.34      113  |   +2.01  305 |   +0.33 1234 |  +22.37  294 |  Portland
 488  Grace Kingery             =  +2.34      364  |   +1.06  725 |   +1.28  477 |   -1.93 1653 |  Ball St.
 489  Kelsey Joens              =  +2.33      341  |   +1.29  594 |   +1.04  624 |   +1.63 1360 |  Villanova
 490  Maia Jones                =  +2.32      250  |   +3.21   90 |   -0.89 2457 |  +10.20  713 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Delanie Hill              =  +2.32      307  |   +2.25  240 |   +0.06 1524 |   +9.86  733 |  Rhode Island
 492  Dora Toman                =  +2.32      254  |   +1.33  576 |   +0.99  659 |  +17.44  433 |  Tulsa
 493  Journee Hampton           =  +2.31      236  |   +1.28  598 |   +1.03  629 |   +7.54  879 |  UT Arlington
 494  Morgan Stewart            =  +2.31      279  |   +1.84  364 |   +0.47 1102 |  +17.19  441 |  Florida St.
 495  Alexa Kinas               =  +2.30      330  |   +0.65  992 |   +1.65  314 |  +16.83  451 |  Tulsa
 496  Jasmine Bascoe            =  +2.30      432  |   +2.01  302 |   +0.29 1265 |   +1.21 1393 |  Villanova
 497  Evelina Otto              =  +2.30      171  |   +1.95  320 |   +0.34 1222 |  +17.77  423 |  Utah
 498  Deb Okechukwu             =  +2.30       95  |   +1.57  465 |   +0.72  864 |  +19.95  365 |  Stony Brook
 499  Danielle Osho             =  +2.29      263  |   +1.12  682 |   +1.18  542 |  +12.34  619 |  Auburn
 500  Dally Moreno              =  +2.29      125  |   +1.26  610 |   +1.03  634 |  +12.19  624 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Zawadi Ogot               =  +2.28      205  |   +0.60 1035 |   +1.68  302 |  +15.20  513 |  Fresno St.
 502  Payton Hull               =  +2.28      210  |   +1.25  616 |   +1.04  627 |  +14.83  528 |  Abilene Christian
 503  Madalena Amaro            =  +2.28      323  |   +0.36 1211 |   +1.92  219 |  +10.16  716 |  Monmouth
 504  Mekhia Chase              =  +2.28      269  |   +1.87  352 |   +0.41 1155 |  +13.06  587 |  Fresno St.
 505  Dyani Ananiev             =  +2.28      196  |   +1.17  660 |   +1.11  576 |  +13.34  580 |  Portland
 506  Sintija Aukštikalnytė     =  +2.28      165  |   +1.67  429 |   +0.61  960 |  +17.67  426 |  Virginia
 507  Amayah Garcia             =  +2.26      202  |   +1.57  467 |   +0.70  885 |  +24.07  259 |  Washington
 508  Allison Heathcock         =  +2.26      287  |   +0.62 1018 |   +1.64  316 |   +5.09 1062 |  Creighton
 509  Aniah Smith               =  +2.24      179  |   +2.57  169 |   -0.33 1949 |   +2.21 1306 |  Jacksonville
 510  Aryss Macktoon            =  +2.24      159  |   +0.83  870 |   +1.41  413 |  +22.49  291 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Leah Brooks               =  +2.23      144  |   +0.48 1125 |   +1.74  279 |  +32.62   99 |  Alabama
 512  Madison O'Connor          =  +2.23      124  |   +0.27 1289 |   +1.96  203 |   +8.51  817 |  Montana St.
 513  Logyn Greer               =  +2.23      266  |   +1.16  665 |   +1.07  607 |  +13.54  573 |  Colorado
 514  Delaney Gibb              =  +2.22      298  |   +1.72  410 |   +0.50 1069 |  +18.56  393 |  BYU
 515  Kennedy Austin            =  +2.22      255  |   +1.46  518 |   +0.76  828 |  +11.68  646 |  UMBC
 516  Olivia Tucker             =  +2.21       93  |   +1.28  595 |   +0.93  703 |  +27.64  175 |  St. John's (NY)
 517  Sophie Swanson            =  +2.21      305  |   +2.35  219 |   -0.14 1734 |   +4.30 1130 |  Dayton
 518  Ja'Quoia Jones-Brown      =  +2.21      203  |   +1.33  573 |   +0.88  744 |  +13.78  565 |  James Madison
 519  Grace Oliver              =  +2.20      272  |   +1.54  483 |   +0.66  912 |   +7.36  893 |  Boston College
 520  Aubrey Beckham            =  +2.20      244  |   +0.13 1416 |   +2.08  171 |  +17.23  439 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ksenija Scepanovic        =  +2.20      303  |   +0.45 1144 |   +1.75  277 |   +5.27 1047 |  Seton Hall
 522  Gabby Spink               =  +2.20      184  |   +0.46 1136 |   +1.74  283 |  +13.03  589 |  Saint Louis
 523  Lily Zeinstra             =  +2.20      352  |   +1.59  456 |   +0.61  956 |   +0.70 1437 |  FGCU
 524  S'Mya Nichols             =  +2.20      317  |   +1.26  608 |   +0.94  695 |   +9.64  751 |  Kansas
 525  Kambree Taylor            =  +2.19      237  |   +1.12  685 |   +1.08  598 |  +18.88  387 |  BYU
 526  Mariah Clayton            =  +2.19      258  |   +1.77  394 |   +0.42 1147 |  +13.14  584 |  Southern Miss.
 527  Peyton Gerdes             =  +2.18      308  |   +0.90  820 |   +1.29  471 |  +11.66  649 |  High Point
 528  Breona Hurd               =  +2.17      313  |   +1.94  322 |   +0.23 1321 |   +9.63  752 |  Virginia
 529  Jaylah Lampley            =  +2.17      344  |   +1.08  708 |   +1.09  594 |  +18.50  396 |  Rutgers
 530  Desrae Kyles              =  +2.17      168  |   +0.66  987 |   +1.51  364 |  +24.06  260 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Gracie Grzesk             =  +2.17      183  |   +2.75  136 |   -0.58 2192 |   +8.94  794 |  Green Bay
 532  Crystal Henderson         =  +2.17      329  |   +1.57  464 |   +0.59  980 |  +20.69  342 |  Texas St.
 533  Ana Pinheiro              =  +2.17      230  |   +0.96  782 |   +1.21  519 |  +16.04  480 |  Idaho
 534  Hila Karsh                =  +2.16      158  |   +1.49  506 |   +0.67  907 |  +12.60  608 |  Xavier
 535  Allie Turner              =  +2.16      387  |   +0.77  915 |   +1.40  417 |   +5.29 1044 |  Gonzaga
 536  Marley Washenitz          =  +2.16      194  |   +2.01  303 |   +0.15 1426 |   +4.69 1099 |  UNLV
 537  Johnea Donahue            =  +2.16      340  |   +2.50  185 |   -0.34 1959 |   +6.71  939 |  Georgetown
 538  Aina Cargol               =  +2.16      370  |   +0.69  970 |   +1.47  390 |   +9.53  758 |  San Francisco
 539  Natalia Chavez            =  +2.15      117  |   +1.56  471 |   +0.59  978 |  +18.13  410 |  Abilene Christian
 540  Izzie Harms               =  +2.15      103  |   +0.41 1177 |   +1.74  280 |  +16.15  475 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Raina Tomasicka           =  +2.15      240  |   +0.33 1237 |   +1.82  255 |  +12.77  602 |  New Mexico St.
 542  Kailyn Fields             =  +2.15      233  |   +1.05  728 |   +1.10  586 |   +4.29 1132 |  Radford
 543  Jess Ross                 =  +2.15      228  |   +1.24  622 |   +0.91  715 |   +2.75 1256 |  Massachusetts
 544  Sharni Reisinger          =  +2.14      224  |   +0.43 1163 |   +1.71  294 |   +8.07  839 |  Davidson
 545  Ayanna Patterson          =  +2.14       84  |   +1.55  479 |   +0.59  979 |  +43.06   25 |  Kentucky
 546  Jalynn Bristow            =  +2.13      311  |   +0.14 1394 |   +1.99  193 |  +12.87  599 |  Texas Tech
 547  Thalia Shepard            =  +2.13      230  |   +0.01 1525 |   +2.12  158 |   +1.96 1330 |  Towson
 548  Brooke Moore              =  +2.13      160  |   +0.84  863 |   +1.29  467 |  +20.07  362 |  St. John's (NY)
 549  Ella Weaver               =  +2.13      311  |   +0.64 1001 |   +1.49  383 |   +5.12 1059 |  Toledo
 550  Divine Dibula             =  +2.13      252  |   +1.43  528 |   +0.69  888 |   +9.73  746 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Emma Troxell              =  +2.12      140  |   +1.19  645 |   +0.93  700 |  +17.08  445 |  Abilene Christian
 552  Alyssa Ervin              =  +2.12      364  |   +1.61  450 |   +0.51 1053 |  +11.50  653 |  Furman
 553  Alisha Peavy              =  +2.11      252  |   +0.85  855 |   +1.26  485 |  +17.45  432 |  Tulsa
 554  Carter McCray             =  +2.11      103  |   +1.03  738 |   +1.08  603 |  +33.33   91 |  Michigan St.
 555  Leah Philpotts            =  +2.10      198  |   -0.79 2288 |   +2.89   51 |  +10.66  691 |  Stony Brook
 556  Leia Edwards              =  +2.10      207  |   +1.54  485 |   +0.56 1014 |   +1.07 1407 |  Lehigh
 557  Jasia Ross                =  +2.10      131  |   -0.19 1724 |   +2.29  118 |  +18.29  407 |  Austin Peay
 558  Laniah Wills              =  +2.10      171  |   +2.60  160 |   -0.50 2117 |  +23.93  264 |  Butler
 559  Natalie Wetzel            =  +2.09      170  |   +1.55  473 |   +0.54 1028 |  +26.46  206 |  Miami (FL)
 560  Elisabeth Aegisdottir     =  +2.09      183  |   +0.97  776 |   +1.12  568 |   +2.71 1262 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Heidi Williams            =  +2.08      286  |   +0.92  807 |   +1.16  549 |  +10.39  708 |  UMBC
 562  Nyadieng Yiech            =  +2.08      340  |   +1.37  555 |   +0.71  878 |   +6.72  937 |  Grand Canyon
 563  Edessa Noyan              =  +2.08      138  |   +2.24  245 |   -0.16 1754 |  +31.51  113 |  Nebraska
 564  Safi Kolliegbo            =  +2.07      253  |   +1.36  561 |   +0.71  876 |   +3.61 1195 |  Delaware
 565  Brittani Wells            =  +2.07      311  |   +1.28  596 |   +0.78  813 |  +14.69  534 |  Louisiana Tech
 566  Blair Baugus              =  +2.07      349  |   +0.36 1216 |   +1.71  295 |   +6.10  985 |  Middle Tenn.
 567  Kendall Puryear           =  +2.06      277  |   +0.82  876 |   +1.25  495 |  +10.12  717 |  South Fla.
 568  Maddie Cox                =  +2.06       90  |   +0.56 1061 |   +1.50  377 |  +24.12  258 |  NC State
 569  Channah Gannon            =  +2.06      148  |   +0.28 1276 |   +1.78  264 |   -3.28 1739 |  Southern Ind.
 570  Tutu Clayton              =  +2.05      295  |   +1.12  680 |   +0.93  701 |   +9.33  770 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kate Hollifield           =  +2.05      247  |   +1.52  493 |   +0.53 1031 |  +12.54  612 |  Western Caro.
 572  Kaety L'Amoreaux          =  +2.05      336  |   +1.59  458 |   +0.47 1101 |   +7.54  878 |  Fairfield
 573  Mary-Anna Asare           =  +2.05      383  |   +2.08  283 |   -0.03 1616 |   +8.70  808 |  Virginia
 574  Raegan McCowan            =  +2.05      381  |   +2.53  178 |   -0.48 2094 |  +14.39  548 |  Houston
 575  Ashley Knox               =  +2.04       89  |   +1.60  452 |   +0.44 1127 |  +21.25  325 |  Auburn
 576  Mayenabasi Akpan          =  +2.04       85  |   +1.93  328 |   +0.11 1470 |  +16.41  467 |  San Diego St.
 577  Rylee Little              =  +2.04      208  |   +1.10  692 |   +0.94  691 |  +18.40  401 |  Utah
 578  Ashanti Fox               =  +2.04      295  |   +1.52  495 |   +0.52 1047 |   +3.86 1170 |  Elon
 579  Heather Baymon            =  +2.04      249  |   +1.58  461 |   +0.46 1115 |   -1.31 1600 |  Northern Colo.
 580  Koko Akridge              =  +2.03      357  |   -0.04 1577 |   +2.07  173 |   +7.61  872 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Dani Carnegie             =  +2.03      287  |   +1.37  558 |   +0.66  916 |  +17.79  422 |  Iowa
 582  Adja Kane                 =  +2.03      327  |   +1.53  490 |   +0.50 1071 |   +9.26  776 |  SMU
 583  Caitlyn Martin            =  +2.02      172  |   -0.04 1580 |   +2.07  175 |  +15.85  489 |  Fordham
 584  Kaniya Boyd               =  +2.02      306  |   +0.96  779 |   +1.06  608 |   +8.85  799 |  Texas A&M
 585  Kamora Pruitt             =  +2.02      201  |   +0.27 1284 |   +1.75  278 |  +12.19  623 |  NC State
 586  Prasayus Notoa            =  +2.02      282  |   +1.49  509 |   +0.53 1032 |  +17.99  416 |  BYU
 587  Laura Vilcinskas          =  +2.01      129  |   +1.83  371 |   +0.18 1380 |  +33.48   89 |  TCU
 588  Maddy Skorupski           =  +2.00      360  |   +2.06  290 |   -0.05 1640 |   +3.98 1158 |  Green Bay
 589  Gina Davorija             =  +2.00      313  |   +3.59   64 |   -1.59 2895 |   +9.87  730 |  DePaul
 590  Tateyoina Harris          =  +2.00      233  |   +1.20  643 |   +0.80  800 |   +4.73 1095 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Júlia Garcia Roig         =  +2.00      283  |   +0.48 1123 |   +1.51  363 |   +6.49  954 |  Drexel
 592  Breanna Williams          =  +2.00      164  |   +2.28  234 |   -0.29 1905 |  +10.95  676 |  Arizona
 593  Abigail Wright            =  +1.98      350  |   +1.04  733 |   +0.94  692 |   +5.08 1064 |  Harvard
 594  Martina Borrellas         =  +1.98      252  |   +1.58  460 |   +0.40 1173 |   +9.93  727 |  Rhode Island
 595  Yu Han Lin                =  +1.98      296  |   +1.50  504 |   +0.48 1090 |   +1.93 1333 |  Marquette
 596  Brooklynn Haywood         =  +1.97      249  |   +1.84  366 |   +0.13 1449 |  +13.96  560 |  Oregon
 597  Gianna Smith              =  +1.97      109  |   +1.62  448 |   +0.35 1211 |  +21.51  315 |  Colorado St.
 598  Alice Veilleux            =  +1.97      319  |   +1.47  515 |   +0.50 1070 |   +2.17 1310 |  Bradley
 599  Tootie Lockett            =  +1.96      229  |   +1.07  716 |   +0.89  728 |  +18.03  413 |  Mississippi St.
 600  Amaya Stewart             =  +1.96      242  |   +1.66  435 |   +0.30 1256 |   +9.69  749 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Jamisyn Stinson           =  +1.96      205  |   +1.79  391 |   +0.17 1395 |   +4.13 1146 |  North Florida
 602  Adora Nwude               =  +1.95      179  |   +0.44 1158 |   +1.51  361 |  +12.99  593 |  Wake Forest
 603  Jordan Hunter             =  +1.95      267  |   +1.16  664 |   +0.79  808 |   +3.85 1172 |  Memphis
 604  Alyssa Jackson            =  +1.95      209  |   +1.14  677 |   +0.81  790 |   +9.08  786 |  San Diego St.
 605  Daniela López             =  +1.94      247  |   +0.21 1338 |   +1.74  284 |   +6.18  977 |  ETSU
 606  Clare Valentine           =  +1.94      245  |   +0.37 1206 |   +1.57  344 |   +7.29  898 |  Idaho St.
 607  Jianna Morris             =  +1.94      346  |   +2.39  208 |   -0.46 2070 |  +12.59  610 |  Arkansas
 608  Katie Vasecka             =  +1.94      254  |   +2.14  264 |   -0.20 1809 |   +2.54 1274 |  South Dakota St.
 609  Addison Carr              =  +1.94      119  |   +1.04  734 |   +0.89  724 |  +26.80  197 |  Texas St.
 610  McKenna Johnson           =  +1.93      251  |   +1.60  453 |   +0.33 1236 |   +5.26 1048 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kejia Ran                 =  +1.92      181  |   +0.26 1297 |   +1.67  307 |  +12.67  606 |  Xavier
 612  Jaecy Eggers              =  +1.92      301  |   +2.14  263 |   -0.22 1826 |   +5.71 1008 |  Eastern Wash.
 613  McKenzie Mathurin         =  +1.92      353  |   +3.01  106 |   -1.09 2615 |   +9.08  784 |  Missouri
 614  Sina Höllerl              =  +1.92      163  |   +1.03  740 |   +0.89  735 |  +26.77  198 |  Oklahoma
 615  Madison Naro              =  +1.92      236  |   +0.77  912 |   +1.15  559 |  +11.52  651 |  UC Santa Barbara
 616  Brooke Zartman            =  +1.91      137  |   -0.10 1640 |   +2.01  191 |  +23.13  279 |  Miami (OH)
 617  Florence Dallow           =  +1.91      144  |   +0.58 1051 |   +1.34  447 |  +17.82  419 |  Portland
 618  Lani Smallwood            =  +1.91      115  |   +0.68  973 |   +1.23  505 |  +25.29  228 |  Mississippi St.
 619  Khia Miller               =  +1.91      356  |   +1.82  374 |   +0.08 1501 |   +7.19  904 |  Georgetown
 620  Molly Lavin               =  +1.90      216  |   +0.94  794 |   +0.96  678 |   +8.06  840 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Julianna LaMendola        =  +1.89      232  |   +1.53  489 |   +0.37 1203 |  +16.01  481 |  Miami (OH)
 622  Taylee Chirrick           =  +1.89      207  |   +0.52 1095 |   +1.37  434 |   +3.20 1224 |  Montana St.
 623  GiGi Battle               =  +1.89      160  |   +1.70  420 |   +0.20 1355 |  +25.03  235 |  Indiana
 624  London Weaver             =  +1.89      153  |   +0.35 1218 |   +1.54  356 |  +15.65  498 |  Chattanooga
 625  Sa'Myah Smith             =  +1.89      249  |   +1.55  477 |   +0.34 1224 |  +20.77  340 |  Oklahoma
 626  Lilly Taulelei            =  +1.89      182  |   +0.72  943 |   +1.16  550 |  +17.63  429 |  Rice
 627  Taylor Young              =  +1.88      287  |   +1.86  355 |   +0.02 1560 |   +4.64 1107 |  Oregon St.
 628  Latazia Williamson        =  +1.88      240  |   +0.97  773 |   +0.91  719 |   +9.00  791 |  South Dakota
 629  Ayanna Franks             =  +1.87      279  |   +1.32  580 |   +0.55 1018 |   +2.04 1325 |  Massachusetts
 630  Halli Poock               =  +1.87      327  |   +2.95  113 |   -1.08 2609 |   +9.03  789 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Alli Zajac                =  +1.87      136  |   +1.93  327 |   -0.06 1645 |   -3.82 1787 |  Eastern Mich.
 632  Niamya Holloway           =  +1.87      224  |   -0.09 1626 |   +1.96  204 |   +5.96  993 |  Creighton
 633  MacKenzie Givens          =  +1.87      271  |   +1.91  340 |   -0.04 1626 |   +3.69 1185 |  Marquette
 634  Tabitha Betson            =  +1.86      194  |   +0.97  772 |   +0.89  725 |  +27.73  172 |  Michigan St.
 635  Libby Hutton              =  +1.86      269  |   +2.41  199 |   -0.55 2160 |   +4.76 1093 |  Boise St.
 636  Asani Ceaser              =  +1.86      205  |   +1.36  568 |   +0.50 1067 |   +6.08  986 |  Harvard
 637  Emilija Dakic             =  +1.86      115  |   +0.89  830 |   +0.97  671 |  +22.38  293 |  Iowa St.
 638  Divine Bourrage           =  +1.86       86  |   +0.83  871 |   +1.03  633 |  +37.55   49 |  Illinois
 639  Karina Bystry             =  +1.85      210  |   +0.74  931 |   +1.11  577 |  +21.82  307 |  Butler
 640  Dymonique Maxie           =  +1.84      179  |   +1.10  693 |   +0.74  852 |   +7.90  850 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Kayla King                =  +1.84      178  |   +0.89  831 |   +0.95  682 |  +15.90  487 |  Houston
 642  Elisa Mevius              =  +1.84      344  |   +1.40  543 |   +0.44 1123 |   +3.82 1175 |  Green Bay
 643  Emma Risch                =  +1.84      228  |   +1.67  430 |   +0.17 1397 |  +14.55  539 |  Florida St.
 644  Jaliya Davis              =  +1.83      328  |   +1.54  486 |   +0.30 1260 |  +10.18  715 |  Kansas
 645  Tyreona Sibley            =  +1.83      187  |   +1.25  614 |   +0.58  995 |  +17.02  448 |  Georgia
 646  Alexis Bordas             =  +1.82      105  |   +0.42 1167 |   +1.40  415 |  +27.18  182 |  West Virginia
 647  Ivana Krajina             =  +1.82      105  |   +0.33 1235 |   +1.49  381 |  +21.07  332 |  LMU (CA)
 648  Sarah Rambus              =  +1.82      270  |   +1.00  759 |   +0.83  781 |  +13.64  570 |  Syracuse
 649  Kaylinn Bethea            =  +1.82      198  |   +2.06  287 |   -0.24 1856 |   +0.43 1467 |  Saint Joseph's
 650  Camryn Runner             =  +1.82      323  |   +1.59  459 |   +0.23 1316 |  +15.55  501 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Mallory Heyer             =  +1.81      319  |   +1.91  338 |   -0.10 1685 |  +14.15  557 |  Oregon
 652  Averie Lower              =  +1.81      172  |   +0.96  781 |   +0.84  766 |  +23.69  267 |  Arizona St.
 653  Alyssa Sand               =  +1.80      217  |   +0.59 1046 |   +1.22  511 |   +6.52  950 |  St. Thomas (MN)
 654  Marie Outlay              =  +1.80      288  |   +0.65  989 |   +1.15  558 |   +4.19 1138 |  Detroit Mercy
 655  Ella Riggs                =  +1.80      133  |   +0.87  847 |   +0.94  696 |   -2.02 1662 |  Oakland
 656  Leyre Urdiain             =  +1.80       87  |   +0.89  835 |   +0.92  709 |  +25.73  218 |  Georgia Tech
 657  Ja'Kahla Craft            =  +1.80      351  |   +0.80  894 |   +1.00  651 |   +2.81 1251 |  Seton Hall
 658  Taylor Wilson             =  +1.80      291  |   +0.54 1079 |   +1.26  483 |   +4.90 1077 |  Army West Point
 659  Avery Wagner              =  +1.80      284  |   +0.56 1066 |   +1.24  500 |   +3.99 1157 |  Purdue Fort Wayne
 660  Whitley Rogers            =  +1.79      232  |   +1.91  339 |   -0.12 1710 |  +13.44  579 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Daejah Richmond           =  +1.79      261  |   +0.70  954 |   +1.09  592 |   +5.12 1060 |  Memphis
 662  Amber Bullard             =  +1.78      241  |   +0.62 1015 |   +1.16  551 |   +8.84  801 |  Cincinnati
 663  Abbey Schreacke           =  +1.78      160  |   +1.72  412 |   +0.06 1522 |  +13.48  575 |  Missouri
 664  Allison Kaminski          =  +1.78       96  |   +1.57  462 |   +0.20 1347 |   -2.01 1659 |  FDU
 665  Mady Cartwright           =  +1.78      268  |   +0.76  919 |   +1.02  641 |  +16.32  471 |  Tulsa
 666  Riley Weiss               =  +1.77      369  |   +1.98  313 |   -0.21 1816 |   +5.35 1038 |  Columbia
 667  Chelby Jordan             =  +1.77      299  |   +1.86  356 |   -0.09 1680 |   -5.22 1893 |  Belmont
 668  Marley Bell               =  +1.77      129  |   +1.81  378 |   -0.04 1628 |   +9.41  765 |  Bethune-Cookman
 669  Kaelyn Hamilton           =  +1.77      290  |   +2.04  299 |   -0.27 1887 |  +14.50  541 |  Houston
 670  Lydia Chatira             =  +1.76      375  |   +1.42  533 |   +0.34 1227 |   +4.80 1089 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Caitlyn Kramer            =  +1.76      285  |   +0.93  804 |   +0.83  776 |   +1.80 1343 |  Brown
 672  Riley Grohman             =  +1.76      156  |   +1.08  709 |   +0.68  900 |  +13.08  586 |  Abilene Christian
 673  Esmeralda Enriquez        =  +1.76      361  |   +1.38  551 |   +0.38 1188 |  +14.72  530 |  Houston
 674  Kyla Abraham              =  +1.76      127  |   +0.54 1080 |   +1.22  507 |  +29.54  141 |  Baylor
 675  Lala Woods                =  +1.76      171  |   +1.27  602 |   +0.48 1086 |   +6.99  917 |  Maine
 676  Eva Ruse                  =  +1.76      301  |   +2.07  286 |   -0.32 1937 |   +6.12  984 |  San Diego
 677  Nyla Brooks               =  +1.75      363  |   +2.13  270 |   -0.37 1999 |   +8.95  793 |  North Carolina
 678  Brilee Price              =  +1.75      125  |   +0.70  955 |   +1.05  617 |  +17.02  447 |  Austin Peay
 679  Jaida Civil               =  +1.75      264  |   +0.69  962 |   +1.05  616 |  +21.63  311 |  Ole Miss
 680  Kinley Asp                =  +1.74      344  |   +1.68  426 |   +0.06 1526 |   +1.65 1355 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Chloe Spreen              =  +1.74      135  |   +0.53 1084 |   +1.21  517 |  +16.40  468 |  Illinois St.
 682  Eva Hamlil                =  +1.74      184  |   +0.89  824 |   +0.85  764 |  +11.92  634 |  New Mexico St.
 683  Zoe Brooks                =  +1.74      222  |   +1.26  609 |   +0.48 1088 |  +11.21  662 |  NC State
 684  Juliann Woodard           =  +1.74      368  |   +0.36 1214 |   +1.38  426 |   +9.44  763 |  High Point
 685  Rebecca Donnelly          =  +1.74      249  |   +1.93  330 |   -0.19 1792 |   +4.67 1101 |  UC Davis
 686  Blanca Thomas             =  +1.73      146  |   +0.83  868 |   +0.91  718 |  +13.86  562 |  North Carolina
 687  Kathy Kersaint            =  +1.73      301  |   +0.47 1130 |   +1.26  486 |   +7.87  853 |  Monmouth
 688  Amy Terrian               =  +1.73      224  |   +0.19 1351 |   +1.54  354 |  +22.80  285 |  Michigan St.
 689  Brianna McDermott         =  +1.73      193  |   +0.97  774 |   +0.76  826 |   +0.72 1435 |  Holy Cross
 690  Ashlyn Rean               =  +1.73      239  |   +0.56 1064 |   +1.17  545 |  +12.73  604 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Alana Reddy               =  +1.73      218  |   +0.08 1454 |   +1.65  315 |   -0.37 1533 |  Lehigh
 692  Julia Dalan               =  +1.73      172  |   +0.47 1134 |   +1.26  487 |  +15.26  510 |  Portland
 693  Lauryn Swann              =  +1.72      143  |   +0.22 1323 |   +1.50  375 |  +26.81  196 |  Rutgers
 694  Hayleigh Breland          =  +1.72      331  |   +1.65  439 |   +0.07 1518 |  +10.09  720 |  Southern Miss.
 695  Emma Schoen               =  +1.71      145  |   +1.73  407 |   -0.02 1613 |  +18.23  408 |  Richmond
 696  Mya Pauldo                =  +1.70      238  |   +0.04 1486 |   +1.66  311 |  +17.68  425 |  Rutgers
 697  Skylar Jones              =  +1.69      209  |   +1.85  358 |   -0.16 1751 |  +24.48  247 |  Baylor
 698  Ella Bobe                 =  +1.69      144  |   +1.11  688 |   +0.58  990 |   -3.88 1791 |  Southern Ind.
 699  Laine McGurk              =  +1.69      288  |   +0.43 1166 |   +1.26  482 |   +5.39 1035 |  Drexel
 700  Aaliyah Blanchard         =  +1.68      289  |   +0.30 1258 |   +1.38  425 |   +5.60 1017 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Isaline Alexander         =  +1.68       91  |   +0.82  875 |   +0.86  751 |  +35.04   68 |  Michigan St.
 702  Kierra Merchant           =  +1.68      195  |   +0.53 1085 |   +1.15  561 |   +0.75 1428 |  UTSA
 703  Alaina Williams           =  +1.68      197  |   +1.06  726 |   +0.62  949 |  +12.99  592 |  UMBC
 704  Dani Ceseretti            =  +1.67      372  |   +2.04  298 |   -0.37 1995 |   +1.18 1395 |  Villanova
 705  Alexis Black              =  +1.67       83  |   +0.06 1475 |   +1.61  326 |  +21.83  306 |  Fordham
 706  Eve Alexander             =  +1.67      150  |   +0.78  906 |   +0.89  726 |   +5.30 1042 |  FGCU
 707  Jaleesa Molina            =  +1.67      200  |   +0.37 1202 |   +1.30  461 |  +12.59  609 |  Syracuse
 708  TaTianna Stovall          =  +1.67      174  |   +1.36  563 |   +0.31 1249 |  +11.97  633 |  Chattanooga
 709  Tyi Skinner               =  +1.67      242  |   +1.18  651 |   +0.48 1087 |  +13.02  590 |  Syracuse
 710  Moriah Murray             =  +1.66      286  |   +1.65  438 |   +0.01 1573 |   +6.72  938 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Aniya Hooker              =  +1.66      261  |   +2.11  275 |   -0.45 2065 |   +8.60  812 |  Santa Clara
 712  Taliyah Logwood           =  +1.66      171  |   +1.77  393 |   -0.11 1702 |  +11.68  645 |  Temple
 713  Sylvie Jackson            =  +1.66      101  |   +0.17 1376 |   +1.49  379 |  +12.43  617 |  Davidson
 714  Landon Forbes             =  +1.66      181  |   +1.14  674 |   +0.52 1043 |   +9.57  756 |  Missouri St.
 715  Yohana Fami               =  +1.66      146  |   -0.08 1615 |   +1.74  282 |  +17.81  420 |  St. John's (NY)
 716  Rhian Stokes              =  +1.66      127  |   -0.07 1613 |   +1.73  286 |   +2.27 1300 |  Saint Joseph's
 717  Maliyah Meeks             =  +1.66      138  |   +1.22  637 |   +0.44 1128 |   +0.39 1473 |  Troy
 718  Kaleo Anderson            =  +1.66      192  |   +0.15 1391 |   +1.51  366 |  +19.55  371 |  Virginia Tech
 719  Bryn Martin               =  +1.65      131  |   +1.16  666 |   +0.49 1078 |  +22.72  287 |  Ohio St.
 720  Cristina Parrella         =  +1.65      128  |   +0.19 1353 |   +1.46  395 |  +11.21  663 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Sa'Mya Wyatt              =  +1.65      259  |   +1.53  488 |   +0.12 1464 |  +14.70  533 |  St. John's (NY)
 722  KLEIGHONNA.GRABLE         =  +1.65       84  |   -0.27 1799 |   +1.92  221 |   +2.39 1291 |  South Carolina St.
 723  Maya Braxton-Young        =  +1.63      264  |   +0.62 1020 |   +1.02  643 |   +9.18  779 |  New Hampshire
 724  Alonya Waldon             =  +1.63      136  |   +2.08  282 |   -0.45 2066 |   +5.87  997 |  North Florida
 725  Syvannah Dawson           =  +1.63      205  |   +1.56  472 |   +0.07 1513 |  +14.43  544 |  St. John's (NY)
 726  Paloma Garcia Rosado      =  +1.63      227  |   +0.11 1429 |   +1.52  359 |   +2.64 1267 |  Hofstra
 727  Queen Ikhiuwu             =  +1.62      175  |   +0.15 1392 |   +1.48  387 |  +11.78  639 |  Rhode Island
 728  Brooke Carlson            =  +1.62      165  |   +0.98  764 |   +0.64  934 |  +24.01  261 |  Washington
 729  Teigh Yeast               =  +1.62      333  |   +0.40 1185 |   +1.22  509 |   +4.19 1137 |  Robert Morris
 730  Kyiah Prestridge          =  +1.62      231  |   +1.83  373 |   -0.21 1815 |  +14.82  529 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Molly Rullo               =  +1.62      290  |   +1.05  731 |   +0.57 1006 |   +4.94 1075 |  Drexel
 732  Jasmyn Cooper-Derba       =  +1.62      337  |   +2.35  216 |   -0.74 2340 |   +4.52 1113 |  Northwestern
 733  Samirah Mamoudou          =  +1.62      198  |   +1.72  411 |   -0.10 1686 |   -1.42 1608 |  Jacksonville
 734  McKenna Murphy            =  +1.62      309  |   +1.55  476 |   +0.07 1521 |  +15.06  517 |  Colorado St.
 735  Kylie Buckley             =  +1.61      196  |   +0.98  766 |   +0.63  938 |   +7.85  856 |  St. Bonaventure
 736  Hannah Wickstrom          =  +1.61      368  |   +1.86  357 |   -0.25 1859 |   +7.17  907 |  Purdue
 737  Taya Ellis                =  +1.61      210  |   -0.02 1555 |   +1.63  320 |  +21.49  316 |  Butler
 738  Ava Uhrich                =  +1.61      331  |   +0.95  791 |   +0.66  920 |   +1.25 1390 |  Southern Utah
 739  Alyssa Latham             =  +1.60      206  |   +1.10  695 |   +0.51 1058 |  +17.87  418 |  Virginia Tech
 740  Vanessa McManus           =  +1.60      190  |   +1.26  607 |   +0.35 1219 |  +10.68  690 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Mary Hollensteiner        =  +1.60      165  |   +0.53 1083 |   +1.07  605 |   +8.66  811 |  Harvard
 742  Katie Donovan             =  +1.60      276  |   +0.40 1183 |   +1.20  522 |   +1.37 1378 |  Davidson
 743  Mikaia Litza              =  +1.60      431  |   +2.24  243 |   -0.64 2252 |   +7.49  883 |  DePaul
 744  Addie Biel                =  +1.60      174  |   +1.23  626 |   +0.37 1200 |   +5.62 1014 |  App State
 745  Taylor Henderson          =  +1.60      326  |   +2.04  294 |   -0.44 2056 |   +6.99  916 |  Purdue
 746  Nastja Claessens          =  +1.60      449  |   +0.04 1493 |   +1.56  348 |  +13.06  588 |  Kansas St.
 747  Lucile Jerome             =  +1.59      339  |   +2.25  241 |   -0.66 2260 |   +6.26  971 |  Xavier
 748  Ann Zachariah             =  +1.59      256  |   +1.19  646 |   +0.40 1170 |  +11.19  664 |  VCU
 749  Kyla Bryant               =  +1.59      233  |   +0.52 1101 |   +1.07  606 |   +6.65  944 |  Ga. Southern
 750  Natalie Picton            =  +1.58      358  |   -0.01 1540 |   +1.59  338 |   +6.95  921 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Lily Carmody              =  +1.58      323  |   +1.38  553 |   +0.20 1348 |   +5.09 1061 |  Northwestern
 752  Marisa Frost              =  +1.58      281  |   +2.45  191 |   -0.88 2443 |   +0.20 1489 |  North Dakota St.
 753  Jayda McNabb              =  +1.58      340  |   +0.69  965 |   +0.89  734 |   +5.24 1053 |  Air Force
 754  Daniah Trammell           =  +1.58      193  |   +0.19 1357 |   +1.39  421 |  +15.13  515 |  Arkansas
 755  Jada Kendrick             =  +1.58      193  |   -0.63 2149 |   +2.21  141 |   +5.51 1024 |  Howard
 756  Michaela Fairwell         =  +1.58      119  |   +1.92  332 |   -0.34 1970 |  +14.17  556 |  UC San Diego
 757  Mya Moore                 =  +1.57      292  |   +0.81  887 |   +0.76  830 |   +4.21 1136 |  Creighton
 758  Myanna Hatchette          =  +1.57      317  |   +0.47 1129 |   +1.10  589 |   +5.63 1012 |  Siena
 759  Ariel Little              =  +1.56      228  |   +0.22 1329 |   +1.35  444 |   +7.88  852 |  Stony Brook
 760  Jenessa Cotton            =  +1.56      142  |   -0.09 1632 |   +1.65  312 |  +11.51  652 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Olivia Klanac             =  +1.55      262  |   +2.95  114 |   -1.40 2807 |   +2.91 1246 |  Coastal Carolina
 762  Meghan Schultz            =  +1.55      182  |   -0.10 1647 |   +1.65  313 |   +6.57  949 |  Green Bay
 763  Lauren Johnson            =  +1.55      244  |   +0.10 1434 |   +1.44  402 |   +2.07 1322 |  Utah Valley
 764  Maya Aguilar              =  +1.55      152  |   +0.76  922 |   +0.79  810 |   +3.71 1182 |  Mercyhurst
 765  Taliyah Parker            =  +1.54      141  |   +0.28 1274 |   +1.26  489 |   +8.24  831 |  Florida
 766  Savi Mi                   =  +1.54      178  |   +1.29  593 |   +0.25 1292 |  +11.67  648 |  San Francisco
 767  Emma Briggs               =  +1.54      336  |   +0.40 1188 |   +1.14  564 |  +11.76  641 |  Furman
 768  Joy Egbuna                =  +1.53       91  |   +0.90  816 |   +0.63  936 |  +24.50  246 |  Florida St.
 769  Stella Lockhart           =  +1.53      146  |   +0.59 1044 |   +0.94  694 |   +8.04  841 |  Georgetown
 770  Manuella Alves            =  +1.53      107  |   +0.65  991 |   +0.88  743 |  +32.90   94 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Zachara Perkins           =  +1.53      385  |   +1.52  492 |   +0.00 1582 |  +14.96  521 |  Rutgers
 772  Nadia Moore               =  +1.53      312  |   +1.36  560 |   +0.16 1408 |   +9.09  783 |  Duquesne
 773  GiGi Gamble               =  +1.52      347  |   +1.43  527 |   +0.09 1492 |   +7.45  886 |  Monmouth
 774  Jordan Ode                =  +1.52      313  |   +1.74  404 |   -0.22 1828 |   +4.98 1072 |  Georgia Tech
 775  Erin Condron              =  +1.52      218  |   +0.26 1296 |   +1.27  480 |   +3.74 1179 |  UC San Diego
 776  Jami Hill                 =  +1.52      157  |   +1.54  484 |   -0.02 1603 |  +26.32  210 |  Pittsburgh
 777  Inia Jones                =  +1.52      262  |   +2.02  300 |   -0.50 2115 |   +5.07 1065 |  Bradley
 778  Ella Trinkaus             =  +1.52      175  |   +0.28 1279 |   +1.24  497 |   +7.13  910 |  St. Bonaventure
 779  Ainaya Williams           =  +1.52      198  |   +0.45 1149 |   +1.07  604 |   +4.82 1086 |  Memphis
 780  Lauren Jacobs             =  +1.52      166  |   +0.52 1096 |   +0.99  653 |  +24.33  252 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Idara Udo                 =  +1.51      227  |   +0.18 1362 |   +1.33  450 |   -0.81 1565 |  UTSA
 782  Awa Fane                  =  +1.51      133  |   +0.36 1210 |   +1.15  555 |  +10.88  683 |  Stony Brook
 783  Baylee Lowder             =  +1.51      179  |   +0.86  850 |   +0.65  925 |   +4.22 1135 |  Coastal Carolina
 784  Ally Hollifield           =  +1.51      262  |   +0.17 1366 |   +1.33  448 |  +10.84  685 |  Western Caro.
 785  Destiny Thomas            =  +1.50      124  |   +2.09  281 |   -0.59 2200 |  +15.17  514 |  Murray St.
 786  Orlagh Gormley            =  +1.50      394  |   +1.55  474 |   -0.05 1639 |   -2.82 1712 |  Providence
 787  Jocelyn Land              =  +1.50      151  |   +1.36  566 |   +0.14 1443 |   +2.15 1314 |  Montana
 788  Ja'naya Meyers            =  +1.49      176  |   +1.41  538 |   +0.08 1503 |  -12.68 2417 |  Morgan St.
 789  Darrionna Howard          =  +1.49      187  |   +1.03  744 |   +0.47 1106 |   -2.25 1674 |  N.C. A&T
 790  Rachel Wirts              =  +1.49      111  |   +0.39 1192 |   +1.10  588 |   +6.30  968 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Daniele Paunksnyte        =  +1.49      367  |   +0.93  803 |   +0.56 1016 |   +5.47 1027 |  Boston College
 792  Layla Davis               =  +1.49       91  |   +1.06  724 |   +0.43 1142 |   -5.40 1908 |  Northern Ariz.
 793  Brooke Bender             =  +1.49       97  |   +0.55 1067 |   +0.93  699 |  +10.80  689 |  Villanova
 794  Cassidy Geddes            =  +1.49      225  |   -0.46 1994 |   +1.95  207 |   +6.46  958 |  William & Mary
 795  Natalya Hodge             =  +1.48      233  |   -0.18 1711 |   +1.66  310 |  +11.76  640 |  Missouri
 796  Harmonie Ware             =  +1.48      141  |   +0.43 1165 |   +1.05  614 |  +16.20  472 |  Georgia
 797  Magdalena Winter          =  +1.48      193  |   -0.10 1637 |   +1.58  342 |   +9.65  750 |  UIC
 798  Angelica Velez            =  +1.47      165  |   +0.86  848 |   +0.61  964 |  +14.63  536 |  Syracuse
 799  Ashlinn James             =  +1.47      153  |   +0.84  859 |   +0.63  940 |  +22.68  289 |  Indiana
 800  Carleigh Wenzel           =  +1.47      197  |   +0.52 1098 |   +0.95  684 |  +23.58  269 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Evie Bruce                =  +1.47      104  |   +0.71  948 |   +0.76  839 |  +17.66  427 |  Chattanooga
 802  Trystan James             =  +1.47      218  |   +1.77  395 |   -0.30 1912 |   +0.31 1484 |  UNLV
 803  Kendall Carruthers        =  +1.47      247  |   +0.51 1105 |   +0.96  680 |   +3.21 1223 |  Toledo
 804  Karisma Flores            =  +1.46      163  |   +0.22 1332 |   +1.25  492 |  +11.97  632 |  UC Santa Barbara
 805  Natalia Martinez          =  +1.46      381  |   +0.66  979 |   +0.80  806 |   +4.26 1133 |  San Diego St.
 806  Key Roseby                =  +1.46      350  |   +1.80  383 |   -0.34 1965 |  +11.09  671 |  UCF
 807  Raevin Washington         =  +1.46      249  |   +1.43  531 |   +0.03 1547 |   +9.97  725 |  Duquesne
 808  Kloe Froebe               =  +1.46      323  |   +1.45  520 |   +0.01 1577 |  +15.71  494 |  Colorado St.
 809  Dominique Nesland         =  +1.46      177  |   +1.57  466 |   -0.11 1700 |   +0.45 1464 |  Montana
 810  Macie Mays                =  +1.46      262  |   +0.80  897 |   +0.66  917 |   +6.51  951 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Kate Clarke               =  +1.45      411  |   +1.00  756 |   +0.45 1119 |   +7.88  851 |  DePaul
 812  Kennedy Henry             =  +1.45      420  |   +2.44  196 |   -0.99 2542 |   -0.37 1534 |  Villanova
 813  Brooklynn Renn            =  +1.45      217  |   +1.14  676 |   +0.31 1246 |   +9.78  744 |  Kansas
 814  La'Nya Foster             =  +1.44      259  |   +2.30  228 |   -0.85 2425 |   +9.27  775 |  Georgia Tech
 815  Dee Alexander             =  +1.44      221  |   +1.57  463 |   -0.13 1726 |   +8.83  802 |  Cincinnati
 816  Lilyana Fontcha           =  +1.44      162  |   -0.01 1541 |   +1.45  400 |  +12.44  616 |  New Mexico St.
 817  Keslyn Secrist            =  +1.44      280  |   +1.66  434 |   -0.22 1837 |   +9.28  772 |  Murray St.
 818  Diana Sorrondo            =  +1.44       85  |   +0.15 1390 |   +1.29  470 |  +10.48  701 |  Southern Utah
 819  Arianna Roberson          =  +1.43      156  |   +0.74  930 |   +0.69  892 |  +12.91  597 |  Duke
 820  Saroiya Ajomale           =  +1.43      292  |   +1.35  570 |   +0.08 1504 |   +4.64 1105 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Harissoum Coulibaly       =  +1.43      219  |   +0.92  805 |   +0.50 1060 |  +17.13  443 |  Tennessee
 822  Hadley Thul               =  +1.42      231  |   +2.16  257 |   -0.74 2334 |   +0.74 1432 |  South Dakota St.
 823  Brooke Walker             =  +1.42      134  |   +0.71  949 |   +0.71  875 |  +16.64  455 |  Colorado
 824  Gift Ezekiel              =  +1.42      117  |   +1.04  735 |   +0.38 1184 |  +21.64  310 |  Iowa St.
 825  Rieyan DeSouze            =  +1.42      174  |   +0.65  990 |   +0.76  832 |  +11.68  647 |  Texas A&M
 826  Amanda Muse               =  +1.40      108  |   +0.81  889 |   +0.59  983 |  +24.71  242 |  UCLA
 827  Paulina Hernandez         =  +1.40      191  |   +1.08  712 |   +0.32 1239 |   +4.64 1106 |  Youngstown St.
 828  Lauren Bailey             =  +1.40      153  |   -0.32 1856 |   +1.72  292 |  +16.81  452 |  Furman
 829  Jailynn Brill             =  +1.40      207  |   +0.44 1160 |   +0.96  679 |   +0.69 1440 |  East Texas A&M
 830  Tahira Muhammad           =  +1.39      155  |   +1.14  672 |   +0.25 1296 |   +9.73  747 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Anastasija Veljovic       =  +1.39      282  |   -1.04 2472 |   +2.42   95 |   +6.43  960 |  Fordham
 832  Payton Muma               =  +1.38      193  |   +1.56  469 |   -0.18 1771 |   -4.39 1834 |  Wyoming
 833  Cate MacDonald            =  +1.38      273  |   +1.26  605 |   +0.12 1462 |   +6.04  988 |  Dartmouth
 834  Marissa Gingrich          =  +1.38      114  |   -0.01 1547 |   +1.39  420 |  +15.53  502 |  NJIT
 835  Kamie Ellis               =  +1.38      138  |   +1.45  521 |   -0.07 1663 |   +5.82  999 |  Ohio
 836  Meri Kanerva              =  +1.37      359  |   +0.54 1073 |   +0.83  780 |   +6.12  983 |  Xavier
 837  Neleigh Gessert           =  +1.37      233  |   +0.87  845 |   +0.50 1072 |   +3.03 1240 |  Creighton
 838  Jasmyn Lott               =  +1.37      283  |   +0.95  788 |   +0.42 1150 |   -1.03 1583 |  UNLV
 839  Candace Kpetikou          =  +1.37      313  |   +0.90  813 |   +0.46 1109 |  +11.44  657 |  UCF
 840  Bri Robinson              =  +1.36      195  |   +0.76  918 |   +0.60  972 |  +10.85  684 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Xamiya Walton             =  +1.36      180  |   +1.32  584 |   +0.05 1536 |   +5.27 1046 |  Northwestern
 842  Maddy Potts               =  +1.36      174  |   +0.19 1356 |   +1.17  546 |   -1.80 1639 |  Saint Joseph's
 843  De'Naya Rippey            =  +1.36      204  |   +1.66  433 |   -0.30 1916 |  +10.39  709 |  Duquesne
 844  Miriley Simon             =  +1.36      207  |   +1.05  730 |   +0.31 1253 |   +1.54 1365 |  North Dakota St.
 845  Rayna Williams            =  +1.35      152  |   -0.79 2287 |   +2.14  153 |   -3.00 1721 |  A&M-Corpus Christi
 846  Mackenzie Pettinelli      =  +1.35      247  |   +0.74  929 |   +0.61  958 |   +6.18  976 |  St. Bonaventure
 847  Sara Mangan               =  +1.35      221  |   +1.62  447 |   -0.27 1891 |   +9.82  738 |  Portland
 848  Camryn Tade               =  +1.35      337  |   +1.12  684 |   +0.23 1323 |   +3.94 1164 |  Army West Point
 849  Elli Guiney               =  +1.34      340  |   -0.15 1686 |   +1.50  378 |   +3.85 1171 |  Pepperdine
 850  Tish Blackwood            =  +1.34      159  |   -0.33 1862 |   +1.67  305 |  +12.97  595 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Carmen Morales Romero     =  +1.34      175  |   +1.53  487 |   -0.20 1805 |  +11.73  643 |  Southern Ill.
 852  Olivia Downs              =  +1.33      232  |   +0.54 1076 |   +0.79  809 |   +7.55  877 |  South Dakota
 853  Taija Sta. Maria          =  +1.33      284  |   -0.15 1687 |   +1.48  384 |   +4.80 1088 |  Pepperdine
 854  Reganne Reardon           =  +1.33      234  |   +1.23  628 |   +0.10 1481 |   +4.17 1141 |  Army West Point
 855  Ramiah Augurson           =  +1.33      195  |   -0.50 2035 |   +1.82  253 |  +12.17  625 |  Southern Miss.
 856  Alannah Nerocker          =  +1.33      170  |   -1.01 2453 |   +2.34  112 |   +5.74 1005 |  Bethune-Cookman
 857  Maggie Hutka              =  +1.33      204  |   +0.41 1176 |   +0.91  713 |   +5.24 1052 |  Idaho St.
 858  Kortney Doman             =  +1.32      337  |   +0.13 1407 |   +1.19  528 |   +0.58 1454 |  Southern Utah
 859  Aubrey Shaw               =  +1.32      173  |   +0.04 1499 |   +1.28  472 |   +6.48  955 |  Harvard
 860  Michelle Ugwah            =  +1.32      161  |   -0.05 1588 |   +1.37  437 |   +5.82 1001 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Zyanna Walker             =  +1.32      283  |   +0.10 1437 |   +1.21  515 |  +11.69  644 |  Colorado
 862  Shelley Duchemin          =  +1.31      167  |   -0.08 1616 |   +1.39  423 |   +2.15 1313 |  Seattle U
 863  Destiny Bynum-Johnson     =  +1.31      265  |   +1.11  689 |   +0.20 1351 |   +0.15 1497 |  Howard
 864  Delaney White             =  +1.31      181  |   -0.04 1576 |   +1.35  442 |   +8.32  825 |  UC Irvine
 865  Kylie Ray                 =  +1.31      365  |   +1.73  409 |   -0.42 2042 |   +4.17 1142 |  San Diego
 866  Chelsea Bishop            =  +1.30      167  |   +1.41  539 |   -0.11 1692 |   +5.44 1028 |  UT Arlington
 867  Carmen Richardson         =  +1.30      211  |   -1.33 2687 |   +2.64   71 |   +5.01 1071 |  ETSU
 868  Anna Liepina              =  +1.30      135  |   +0.94  799 |   +0.37 1204 |  +23.26  275 |  Miami (FL)
 869  Lucía Martínez López      =  +1.30      160  |   +0.70  960 |   +0.60  969 |  +15.63  499 |  Miami (OH)
 870  Loghan Johnson            =  +1.30      171  |   +0.64  999 |   +0.65  924 |  +12.73  605 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Kinley Lewis              =  +1.29      156  |   -0.08 1621 |   +1.38  429 |   +9.60  755 |  James Madison
 872  Kennedy Umeh              =  +1.29       94  |   +0.10 1435 |   +1.19  534 |   +3.47 1201 |  Stanford
 873  Asha Sra                  =  +1.28      167  |   -0.61 2134 |   +1.89  231 |  +19.40  375 |  Tulane
 874  Talayah Walker            =  +1.28      323  |   +1.37  557 |   -0.09 1682 |   +4.81 1087 |  Georgia Tech
 875  Izzy Sullivan             =  +1.28      144  |   +0.95  790 |   +0.33 1231 |   -0.28 1525 |  Nevada
 876  Trinity Moore             =  +1.28      257  |   +0.58 1052 |   +0.70  881 |   +7.68  867 |  James Madison
 877  Malia Ruud                =  +1.28      210  |   -0.10 1638 |   +1.37  431 |   -2.92 1717 |  Washington St.
 878  Emilie Bessell            =  +1.27      233  |   +0.83  865 |   +0.44 1121 |   +5.43 1030 |  Davidson
 879  Courtenay Lee             =  +1.27      107  |   -0.01 1545 |   +1.28  473 |   -6.98 2027 |  Southeast Mo. St.
 880  Louis Volker              =  +1.27      361  |   +1.75  400 |   -0.48 2091 |   +8.41  821 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Spela Brecelj             =  +1.27      283  |   +0.83  867 |   +0.45 1120 |   +7.50  881 |  California Baptist
 882  Kate Amelotte             =  +1.26      154  |   +0.00 1528 |   +1.26  488 |   +5.04 1069 |  Creighton
 883  Kobe Johnson              =  +1.26      126  |   +0.54 1077 |   +0.72  865 |   +4.18 1139 |  UTEP
 884  Kendall Hendrix           =  +1.26      210  |   +0.16 1385 |   +1.10  585 |   -1.84 1644 |  Loyola Chicago
 885  Gerda Raulusaityte        =  +1.25      215  |   +0.57 1055 |   +0.68  896 |   +3.48 1200 |  Arizona
 886  NYA.ROBERTSON             =  +1.25      161  |   +0.80  896 |   +0.45 1116 |  +20.52  351 |  Tennessee
 887  Emily Robinson            =  +1.25      378  |   +1.30  590 |   -0.04 1631 |  +11.27  661 |  Arkansas
 888  Elyn Bowers               =  +1.25      302  |   +2.01  306 |   -0.76 2354 |   +4.63 1108 |  Eastern Wash.
 889  Amandine Amorich          =  +1.24      201  |   -0.42 1963 |   +1.67  306 |   +3.66 1192 |  Loyola Maryland
 890  Viki Matulevicius         =  +1.24      133  |   +0.67  977 |   +0.57 1000 |   +3.01 1241 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Lynn Peters               =  +1.23      103  |   +1.05  732 |   +0.19 1372 |   +5.87  998 |  Liberty
 892  Lyriq Mastin              =  +1.23      174  |   +0.07 1461 |   +1.16  552 |   +2.29 1298 |  Tennessee Tech
 893  Jessica Petrie            =  +1.23      188  |   +0.45 1143 |   +0.78  816 |  +15.66  497 |  Indiana
 894  Keiara Curtis             =  +1.23      158  |   +0.49 1120 |   +0.74  853 |   +1.11 1404 |  New Mexico
 895  Toby Nweke                =  +1.23       95  |   -0.14 1675 |   +1.36  439 |  +12.08  629 |  Princeton
 896  Cerina Rolle              =  +1.22      323  |   +1.03  742 |   +0.19 1357 |   -0.15 1516 |  FGCU
 897  London Caldwell           =  +1.22      142  |   +1.10  698 |   +0.12 1461 |   +4.32 1126 |  Delaware
 898  Sinai Douglas             =  +1.21      229  |   +1.43  529 |   -0.22 1829 |   -1.63 1626 |  FGCU
 899  Jasleen Green             =  +1.21      254  |   +1.97  316 |   -0.76 2361 |   +4.06 1153 |  Arizona
 900  Nasi Simmons              =  +1.21      162  |   +0.45 1142 |   +0.76  836 |   +7.12  911 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Hodaya Kabada             =  +1.21      119  |   +0.65  995 |   +0.57 1007 |   +4.12 1148 |  CSUN
 902  Kayla Cooper              =  +1.21      354  |   +1.11  687 |   +0.10 1490 |   +7.38  892 |  Southern Ill.
 903  Zara Russell              =  +1.21      164  |   +1.01  751 |   +0.20 1354 |  +16.86  450 |  California
 904  Kayla Mount               =  +1.21      184  |   +1.42  536 |   -0.21 1817 |  +10.39  707 |  Western Caro.
 905  Keira Lindemans           =  +1.20      107  |   +1.22  635 |   -0.02 1606 |   +5.23 1055 |  Oregon St.
 906  Elena Alvarez Castellanos =  +1.20      240  |   +0.17 1373 |   +1.03  631 |   +3.29 1214 |  Davidson
 907  Claudia Acin              =  +1.20      113  |   +1.92  333 |   -0.72 2318 |   +2.47 1280 |  Liberty
 908  Eva Agba                  =  +1.20      245  |   +0.80  891 |   +0.40 1174 |   +9.36  769 |  New Mexico St.
 909  Ella Johnson              =  +1.19      140  |   -0.31 1842 |   +1.50  376 |   +1.53 1366 |  Montana St.
 910  Kynnedi Davis             =  +1.19      267  |   +1.38  552 |   -0.19 1794 |   +7.58  875 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Brooke Wilson             =  +1.17      266  |   -0.13 1673 |   +1.30  460 |   +4.41 1120 |  Army West Point
 912  Sammie Wagner             =  +1.17      271  |   +1.43  525 |   -0.26 1883 |   +4.59 1109 |  San Diego
 913  Atlee Vanesko             =  +1.17       98  |   +0.91  809 |   +0.26 1284 |  +26.57  203 |  Ohio St.
 914  Jordana Codio             =  +1.17      189  |   +0.26 1291 |   +0.90  721 |  +14.43  545 |  Georgia
 915  Anna Shreeve              =  +1.17      231  |   -1.20 2592 |   +2.36  107 |   +2.75 1258 |  Utah Valley
 916  Grace McDonough           =  +1.17      254  |   +0.89  827 |   +0.28 1271 |   +8.70  807 |  James Madison
 917  Aniss Tagayi              =  +1.17      253  |   +0.91  811 |   +0.26 1285 |   -2.33 1682 |  Ball St.
 918  Grace Ndubueze            =  +1.16      105  |   -0.34 1879 |   +1.51  370 |  +21.30  323 |  Mississippi St.
 919  Reyleigh Hess             =  +1.16      252  |   +1.22  636 |   -0.06 1648 |   +6.92  923 |  California Baptist
 920  Ava Leroux                =  +1.16      204  |   +1.10  694 |   +0.06 1530 |   +4.32 1125 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Gabriella Kelley          =  +1.15      127  |   +0.64  997 |   +0.51 1055 |   +9.53  757 |  Penn
 922  Lilah Moore               =  +1.15      153  |   -0.06 1594 |   +1.21  514 |   -3.88 1793 |  Northern Colo.
 923  Ivona Djikanovic          =  +1.15      281  |   +0.85  857 |   +0.31 1252 |   +4.84 1083 |  St. Bonaventure
 924  Trynce Taylor             =  +1.15      188  |   -0.96 2420 |   +2.11  163 |  +11.00  674 |  James Madison
 925  Emmie Streams-Stevens     =  +1.15      204  |   +1.05  727 |   +0.10 1487 |   -3.08 1729 |  Maine
 926  Alyssa Berry              =  +1.15      176  |   +1.04  736 |   +0.11 1474 |   +4.31 1128 |  Purdue Fort Wayne
 927  Tessa Liggio              =  +1.15      267  |   +1.41  540 |   -0.26 1880 |   +2.50 1277 |  Bucknell
 928  Teryn Gardner             =  +1.14      316  |   +2.12  274 |   -0.97 2528 |   +3.95 1162 |  Gonzaga
 929  Anne Bair                 =  +1.14      284  |   +0.96  784 |   +0.18 1381 |   +5.20 1056 |  George Washington
 930  Imani Lester              =  +1.14      183  |   -0.30 1826 |   +1.44  405 |  +15.83  491 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Deborah Davenport         =  +1.14      140  |   -0.66 2184 |   +1.80  259 |  +20.62  346 |  Arizona St.
 932  Kaliyah Sain              =  +1.13      304  |   +1.09  704 |   +0.04 1542 |   -3.97 1803 |  Maine
 933  Kate Novik                =  +1.13      256  |   +0.18 1365 |   +0.95  683 |  +10.42  704 |  South Fla.
 934  Stephanie Okechukwu       =  +1.13      160  |   -0.20 1735 |   +1.33  449 |  +15.68  496 |  Texas Tech
 935  Tierney Madigan           =  +1.13      295  |   +1.80  385 |   -0.67 2277 |   -3.02 1722 |  Milwaukee
 936  Grace Mbugua              =  +1.13      123  |   +0.73  935 |   +0.39 1175 |  +27.11  184 |  Louisville
 937  McKynnlie Dalan           =  +1.13      184  |   +0.59 1047 |   +0.54 1025 |   +6.34  966 |  Gonzaga
 938  Oshauna Holland           =  +1.13      241  |   +1.87  353 |   -0.74 2344 |   +8.77  805 |  Wake Forest
 939  Ashleigh Battle           =  +1.13      200  |   -0.29 1818 |   +1.42  409 |   -7.42 2069 |  Charleston So.
 940  Emma Leon                 =  +1.12      108  |   +1.00  754 |   +0.12 1456 |   +3.42 1206 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Stella Sakalas            =  +1.12      108  |   +1.50  500 |   -0.38 2006 |  +21.04  334 |  BYU
 942  Gabbie Grooms             =  +1.12      198  |   +0.74  932 |   +0.39 1182 |  +10.96  675 |  Chattanooga
 943  Katie Reed                =  +1.12      146  |   +0.90  815 |   +0.21 1334 |  +13.45  578 |  Murray St.
 944  Bergan Kinnebrew          =  +1.12      221  |   +0.53 1089 |   +0.59  987 |   -1.45 1611 |  UNLV
 945  Tatum West                =  +1.11      237  |   +0.49 1117 |   +0.62  945 |   -3.89 1797 |  Northern Colo.
 946  Marta Guilera             =  +1.11      179  |   -0.06 1596 |   +1.17  544 |   +0.36 1477 |  Winthrop
 947  Rylie Hite                =  +1.11      208  |   +1.17  656 |   -0.06 1650 |   -1.46 1613 |  East Carolina
 948  Kristen McMillan          =  +1.11      238  |   +0.35 1222 |   +0.76  834 |   +5.56 1022 |  Indiana St.
 949  Theresa Hagans            =  +1.11      402  |   -0.11 1653 |   +1.22  510 |   +5.80 1003 |  SMU
 950  Jahda Denis               =  +1.11      347  |   +1.67  431 |   -0.56 2174 |   +7.02  914 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Summer Yancy              =  +1.10      335  |   +0.29 1273 |   +0.82  789 |   +4.86 1080 |  George Mason
 952  Quanirah Montague         =  +1.10      191  |   +0.27 1287 |   +0.83  777 |   +8.00  844 |  Auburn
 953  Sophia Gregory            =  +1.09      200  |   -0.68 2199 |   +1.77  265 |   -0.60 1544 |  Liberty
 954  Danae Powell              =  +1.09      234  |   -1.69 2880 |   +2.79   56 |   +6.61  947 |  LMU (CA)
 955  Ayala Oren                =  +1.09      327  |   +0.68  972 |   +0.41 1160 |   +8.34  824 |  Duquesne
 956  Haven Ford                =  +1.09      288  |   +2.25  242 |   -1.16 2660 |   +7.63  870 |  Murray St.
 957  Shannon Blacher           =  +1.09      210  |   +0.13 1412 |   +0.96  677 |   -9.48 2218 |  Southern Ind.
 958  McKinley Willardson       =  +1.09      206  |   -0.82 2310 |   +1.91  224 |   +5.62 1013 |  California Baptist
 959  Laylah Reese              =  +1.09      232  |   -0.29 1812 |   +1.38  428 |   -2.59 1698 |  Central Ark.
 960  Elina Aarnisalo           =  +1.09      183  |   +1.36  567 |   -0.27 1893 |  +13.18  583 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Eleonora Villa            =  +1.09      301  |   -0.05 1584 |   +1.13  566 |   -4.43 1835 |  Washington St.
 962  Brooke McLeod             =  +1.09      249  |   -0.09 1634 |   +1.18  540 |   +2.30 1296 |  Dayton
 963  Amelia Pfeiffer           =  +1.08      125  |   +0.33 1231 |   +0.75  849 |   +6.28  970 |  Tennessee Tech
 964  Hannah Kohn               =  +1.08      313  |   +1.07  717 |   +0.01 1578 |  +10.07  722 |  South Fla.
 965  Olivia Johnston           =  +1.08      217  |   -0.13 1670 |   +1.20  520 |   -0.92 1574 |  Lehigh
 966  Raiane Dos Santos         =  +1.07      158  |   +0.84  862 |   +0.24 1312 |   +4.87 1079 |  Stony Brook
 967  Pinja Paananen            =  +1.07      101  |   +0.36 1213 |   +0.71  871 |  +10.66  694 |  Sacramento St.
 968  Trinity Holsinger         =  +1.07       94  |   +1.25  617 |   -0.18 1770 |   +5.93  995 |  Liberty
 969  Ellie McDermid            =  +1.06      352  |   +0.04 1492 |   +1.02  637 |   +1.03 1409 |  Bradley
 970  Alayna Rocco              =  +1.06      151  |   +0.32 1246 |   +0.74  850 |   +5.35 1036 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kennedy Langham           =  +1.06      136  |   -0.57 2101 |   +1.63  319 |   +1.77 1345 |  Southern Miss.
 972  Angela Williams           =  +1.05      220  |   +0.71  951 |   +0.35 1218 |   +8.48  819 |  UMBC
 973  Tiara Bellamy             =  +1.05      212  |   +0.44 1156 |   +0.61  962 |  +10.10  719 |  UMBC
 974  Edie Clarke               =  +1.04      224  |   -0.56 2089 |   +1.60  333 |  +13.46  577 |  Clemson
 975  Pien Steenbergen          =  +1.04      169  |   +0.08 1458 |   +0.97  672 |   +8.70  806 |  Texas A&M
 976  Mimi Thiero               =  +1.04       83  |   +0.30 1263 |   +0.74  851 |  +23.97  262 |  Maryland
 977  Ava Schmidt               =  +1.04      109  |   +0.54 1075 |   +0.50 1068 |  +16.42  466 |  Santa Clara
 978  Naomy Zonzon-Huyghe       =  +1.04      174  |   -0.42 1953 |   +1.46  396 |   +8.32  826 |  UC Santa Barbara
 979  Ni'Kiah Chesterfield      =  +1.04      212  |   +1.36  565 |   -0.32 1939 |   +6.60  948 |  Marshall
 980  Jade Jones                =  +1.04      263  |   -0.57 2102 |   +1.61  327 |   +7.46  885 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Chloe Dix                 =  +1.04      142  |   +0.96  778 |   +0.08 1510 |   +5.68 1010 |  Columbia
 982  Maren Westin              =  +1.04      126  |   +0.43 1164 |   +0.60  968 |   +7.77  859 |  Green Bay
 983  Vanessa Harris            =  +1.03      289  |   +0.32 1240 |   +0.71  872 |   +4.83 1084 |  Florida
 984  Torin Rogers              =  +1.03      247  |   -0.20 1732 |   +1.23  502 |   -0.34 1530 |  App State
 985  Monet Dance               =  +1.03      175  |   +0.37 1204 |   +0.66  914 |   +6.24  974 |  William & Mary
 986  Alexis Cortez             =  +1.03      302  |   +0.79  901 |   +0.24 1306 |   +4.58 1110 |  Air Force
 987  Kaitlin Cassidy           =  +1.03      175  |   +0.95  785 |   +0.08 1507 |   -2.06 1665 |  SIUE
 988  Alyssa Koerkenmeier       =  +1.03      270  |   -0.07 1603 |   +1.09  590 |   +7.75  861 |  Saint Louis
 989  Noa Morro                 =  +1.03      149  |   -0.34 1880 |   +1.37  436 |  +32.68   97 |  LSU
 990  Nicole Torresani          =  +1.02      328  |   +0.14 1402 |   +0.89  729 |   +7.85  855 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Aima Ofunrein             =  +1.02      246  |   +1.31  587 |   -0.29 1906 |   +1.34 1380 |  Brown
 992  Terrayah McCoy            =  +1.02      197  |   +1.76  398 |   -0.74 2346 |   -2.08 1666 |  East Texas A&M
 993  Yasmeen Schmidt           =  +1.02      178  |   +0.73  934 |   +0.29 1266 |   +8.55  815 |  Grand Canyon
 994  Caitlin Staley            =  +1.02      116  |   +1.16  663 |   -0.15 1738 |  +30.32  134 |  Alabama
 995  Heloisa Carrera           =  +1.02      232  |   +0.10 1436 |   +0.91  712 |  +21.20  328 |  Arizona St.
 996  Fiona Hastick             =  +1.01      307  |   +0.39 1191 |   +0.62  946 |   +3.30 1213 |  Army West Point
 997  Nile Muguira Orbe         =  +1.01      108  |   +0.26 1293 |   +0.75  843 |   +2.64 1266 |  Western Mich.
 998  Ava Andrews               =  +1.01      224  |   +0.81  883 |   +0.20 1350 |   +0.17 1492 |  Delaware
 999  Anaiah Jenkins            =  +1.01      119  |   +0.06 1472 |   +0.95  687 |   +2.02 1326 |  Radford
1000  Caroline Mullins          =  +1.01      206  |   +1.42  534 |   -0.42 2038 |   +2.90 1247 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Nicole Ogun               =  +1.00      289  |   +0.48 1124 |   +0.52 1045 |   -7.75 2090 |  Utah St.
1002  Anala Nelson              =  +1.00      251  |   +0.17 1375 |   +0.83  775 |   +4.65 1104 |  ETSU
1003  J'Niya Weaver             =  +1.00      167  |   +1.24  623 |   -0.24 1853 |   -1.41 1607 |  Jacksonville
1004  Olivia Schmitt            =  +0.99       97  |   +0.29 1270 |   +0.70  880 |  +17.93  417 |  Syracuse
1005  Gina Nikola Pirjak        =  +0.99      224  |   -0.60 2130 |   +1.59  337 |  +15.62  500 |  Tulsa
1006  Francie Morris            =  +0.99      212  |   +0.23 1318 |   +0.76  840 |   -5.83 1940 |  Samford
1007  Ashleigh Connor           =  +0.98      287  |   +0.63 1005 |   +0.35 1214 |  +12.48  614 |  Iowa St.
1008  Regan Williams            =  +0.98      144  |   +0.70  961 |   +0.29 1264 |   +8.13  836 |  Kansas
1009  Aspen Caldwell            =  +0.98      314  |   +0.30 1262 |   +0.69  894 |   +4.30 1131 |  Idaho St.
1010  Seleh Harmon              =  +0.98      267  |   +1.46  519 |   -0.47 2089 |   +4.71 1098 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Dany Diaz                 =  +0.98      184  |   -0.17 1710 |   +1.16  554 |   +8.67  810 |  Siena
1012  Kailyn Gilbert            =  +0.98      369  |   -0.26 1787 |   +1.24  498 |   +9.06  787 |  Texas A&M
1013  Jayden McBride            =  +0.98      163  |   +1.14  673 |   -0.16 1752 |   +2.70 1263 |  App State
1014  Ines Garcia Monje         =  +0.98      145  |   +0.26 1292 |   +0.72  870 |   +5.43 1031 |  Davidson
1015  Gabby White               =  +0.98      224  |   +1.01  749 |   -0.03 1619 |  +10.66  693 |  North Carolina
1016  Nataliyah Gray            =  +0.98      170  |   -0.10 1645 |   +1.08  600 |  +17.24  438 |  Tulane
1017  Jazzy Wilkerson           =  +0.98      193  |   -0.40 1941 |   +1.38  427 |   +5.09 1063 |  Idaho St.
1018  Amaia Jackson             =  +0.97       91  |   +1.21  640 |   -0.24 1849 |  +20.59  349 |  Clemson
1019  Lana McCarthy             =  +0.97      146  |   +0.07 1469 |   +0.91  717 |   +7.51  880 |  Fairfield
1020  Xiao Zhang                =  +0.97      157  |   +0.44 1161 |   +0.54 1030 |  +14.99  519 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Sophie Hawkinson          =  +0.97      229  |   +1.02  746 |   -0.05 1636 |   -0.83 1568 |  North Dakota St.
1022  Lydia Ledford             =  +0.97      181  |   -0.74 2247 |   +1.71  296 |  +10.90  680 |  Chattanooga
1023  Paris Gilmore             =  +0.97      123  |   +0.44 1153 |   +0.52 1039 |   +6.22  975 |  Marshall
1024  Vivian Iwuchukwu          =  +0.97      269  |   +1.39  546 |   -0.42 2041 |   +3.93 1166 |  Florida
1025  Makena Christian          =  +0.97      140  |   +0.31 1248 |   +0.66  923 |  +22.51  290 |  Minnesota
1026  Amor Harris               =  +0.97      172  |   +0.63 1012 |   +0.34 1225 |   +7.43  889 |  George Washington
1027  Julia Coleman             =  +0.97      257  |   +1.61  451 |   -0.64 2249 |   +7.99  845 |  UIC
1028  Jalayah Ingram            =  +0.97      154  |   +1.24  621 |   -0.27 1896 |  +14.37  551 |  Texas Tech
1029  Sela Klein                =  +0.96       83  |   +0.20 1345 |   +0.76  831 |   +3.66 1191 |  Brown
1030  Asha Nightingale          =  +0.96      130  |   +0.42 1170 |   +0.54 1024 |   +6.63  945 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Ashlynn Brooke            =  +0.96      216  |   +0.90  822 |   +0.06 1523 |   +0.62 1446 |  NIU
1032  Anyla Herbert             =  +0.96      297  |   +0.89  834 |   +0.07 1514 |   +1.43 1375 |  Iona
1033  Believe Tshibangu         =  +0.96      169  |   +0.52 1102 |   +0.44 1126 |   -7.51 2075 |  Eastern Mich.
1034  Jane Rumpf                =  +0.95       83  |   +0.04 1488 |   +0.91  714 |   -0.63 1545 |  Wyoming
1035  Brianna Mead              =  +0.95      190  |   +0.94  797 |   +0.01 1570 |   +1.12 1401 |  North Florida
1036  Evyn Carrier              =  +0.95      143  |   +1.17  658 |   -0.23 1840 |   +9.86  732 |  UIC
1037  Nohealani Stores          =  +0.94      103  |   -0.33 1870 |   +1.28  475 |  +11.80  638 |  UC Irvine
1038  Sydney Bass               =  +0.94      200  |   +0.09 1444 |   +0.85  763 |   +3.09 1233 |  Loyola Maryland
1039  Janessa Kelley            =  +0.94      136  |   +0.02 1510 |   +0.92  708 |   -9.17 2199 |  Alabama A&M
1040  Kayl Petersen             =  +0.94      280  |   +1.07  719 |   -0.13 1727 |   +1.86 1338 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Piper Engelby             =  +0.94      292  |   -0.25 1775 |   +1.18  539 |   +5.73 1007 |  NJIT
1042  Khloe Ford                =  +0.93      270  |   +1.44  523 |   -0.51 2122 |   +6.36  964 |  Missouri
1043  Sofia Munoz               =  +0.93      141  |   +1.14  671 |   -0.21 1819 |  +11.09  670 |  Georgia Tech
1044  Tanyuel Welch             =  +0.93      257  |   +1.71  414 |   -0.79 2375 |   +6.67  943 |  Missouri
1045  Hayven Smith              =  +0.92      191  |   +1.24  619 |   -0.32 1944 |   +3.14 1230 |  Western Ky.
1046  Deniya Prawl              =  +0.92      127  |   -0.35 1888 |   +1.27  479 |  +22.89  281 |  Louisville
1047  Princess Okafor Nweze     =  +0.92      142  |   +0.60 1033 |   +0.31 1245 |   +0.80 1423 |  CSUN
1048  Aimee Michel              =  +0.92      304  |   +0.70  959 |   +0.22 1332 |   +7.65  868 |  New Mexico St.
1049  Gabriela Escorial Ferrero =  +0.92      145  |   +0.16 1381 |   +0.76  837 |   +4.66 1103 |  Seattle U
1050  Athena Tomlinson          =  +0.91      406  |   +0.30 1261 |   +0.61  953 |   +4.73 1094 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Brittany Harshaw          =  +0.91      304  |   +0.47 1131 |   +0.44 1132 |   +9.86  731 |  Kansas
1052  Ajong Lual                =  +0.90      100  |   +0.05 1481 |   +0.85  761 |   +9.33  771 |  Sacramento St.
1053  Mikayla Werner            =  +0.90      221  |   -0.70 2222 |   +1.61  330 |   +3.82 1176 |  St. Thomas (MN)
1054  Karrington Asp            =  +0.90      264  |   +0.77  913 |   +0.13 1452 |   -1.28 1598 |  North Dakota St.
1055  Marta Fernandez           =  +0.90      210  |   +0.53 1090 |   +0.37 1202 |   +6.14  981 |  Cincinnati
1056  Jenna Lawrence            =  +0.90       89  |   +0.89  826 |   +0.00 1584 |  +18.37  404 |  Clemson
1057  Chaney Spencer            =  +0.90      179  |   +0.31 1254 |   +0.59  985 |  +14.37  550 |  Texas A&M
1058  Nila Giraud               =  +0.90      134  |   +0.32 1242 |   +0.57  999 |   +8.30  828 |  Siena
1059  Sara Caetano              =  +0.89      214  |   +1.09  702 |   -0.20 1801 |   +3.69 1186 |  Bowling Green
1060  Kiera Pemberton           =  +0.89      265  |   +1.16  662 |   -0.27 1888 |   +5.57 1019 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Tamya Smith               =  +0.88      197  |   +1.76  399 |   -0.88 2444 |   +1.22 1392 |  Memphis
1062  Martina Boba              =  +0.88      229  |   +0.42 1173 |   +0.46 1111 |   +6.82  929 |  Bryant
1063  Madison Howard            =  +0.88      185  |   +1.13  679 |   -0.25 1861 |   +9.08  785 |  Syracuse
1064  Caterina Piatti           =  +0.88      298  |   +1.33  578 |   -0.45 2061 |   +8.10  837 |  Virginia
1065  Ines Bettencourt          =  +0.87      332  |   -0.12 1665 |   +1.00  652 |   +3.04 1239 |  Gonzaga
1066  Hilary Behrens            =  +0.87       95  |   +1.39  545 |   -0.52 2129 |   +3.37 1209 |  South Dakota St.
1067  Haeli Tart                =  +0.87      108  |   -0.18 1713 |   +1.04  625 |   +8.81  803 |  Southern Ill.
1068  Jessica Ajayi             =  +0.87      135  |   +0.70  953 |   +0.16 1405 |   +7.99  846 |  San Diego
1069  Alyse Aby                 =  +0.87      191  |   -0.08 1614 |   +0.94  690 |   +4.49 1116 |  Eastern Wash.
1070  Delilah Soltys            =  +0.86      253  |   -0.33 1860 |   +1.19  529 |   +6.50  952 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Kate Wernli               =  +0.86      191  |   +0.86  851 |   +0.00 1583 |   -0.98 1578 |  New Mexico
1072  Casey Harter              =  +0.86      355  |   +2.04  296 |   -1.18 2678 |   +2.45 1281 |  Northwestern
1073  E'Marriha Johnson         =  +0.86      149  |   +1.55  475 |   -0.69 2292 |  +12.10  628 |  Louisiana Tech
1074  Jyah LoVett               =  +0.85      265  |   +0.34 1225 |   +0.51 1054 |   +1.69 1352 |  Toledo
1075  Grace Slaughter           =  +0.85      395  |   +2.10  277 |   -1.25 2725 |   +6.75  935 |  Missouri
1076  Molly Ladwig              =  +0.85      159  |   +0.09 1443 |   +0.75  842 |   +8.51  818 |  Arizona
1077  Kam Herring               =  +0.85      106  |   +0.99  760 |   -0.14 1736 |   +6.07  987 |  Marquette
1078  Jada Gay                  =  +0.85      182  |   -0.39 1926 |   +1.23  503 |   +9.62  753 |  Southern Miss.
1079  Praise Egharevba          =  +0.84      126  |   +0.36 1208 |   +0.48 1089 |   +2.92 1244 |  UTSA
1080  Alicia Mitchell           =  +0.84      100  |   +0.66  980 |   +0.18 1383 |   +8.85  800 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Ashley Redd               =  +0.84      208  |   -0.57 2104 |   +1.42  410 |   +1.61 1363 |  Binghamton
1082  Mauriana Hashemian-Orr    =  +0.84       90  |   +0.22 1330 |   +0.63  942 |  +14.02  559 |  UC Santa Barbara
1083  Natalie Fox               =  +0.84      189  |   -0.66 2177 |   +1.50  374 |   +4.84 1082 |  William & Mary
1084  Adama Badjie Coly         =  +0.84      161  |   +0.66  984 |   +0.18 1382 |   +2.09 1319 |  FIU
1085  Allie Ziebell             =  +0.84      157  |   +0.78  907 |   +0.06 1525 |   +7.78  858 |  UConn
1086  Maggie Taylor             =  +0.83      104  |   +0.40 1189 |   +0.44 1129 |   -3.08 1727 |  Drake
1087  Courtney Smith            =  +0.83      156  |   +1.00  758 |   -0.17 1756 |   -5.17 1887 |  Morehead St.
1088  Shakara McCline           =  +0.83      211  |   -0.12 1659 |   +0.95  685 |   +8.24  832 |  Southern Ill.
1089  Amirah Anderson           =  +0.82      278  |   +1.82  375 |   -1.00 2551 |  +21.01  336 |  Alabama
1090  Krista Lukasevica         =  +0.82      167  |   +0.13 1411 |   +0.69  891 |   +3.47 1202 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Adrianna Gonzalez         =  +0.82      327  |   +1.17  655 |   -0.36 1987 |   +1.64 1359 |  Iona
1092  Brooke Winchester         =  +0.81      145  |   +0.45 1150 |   +0.36 1206 |   +1.36 1379 |  North Florida
1093  Amourie Porter            =  +0.81      268  |   +0.66  983 |   +0.14 1432 |   +8.02  842 |  South Fla.
1094  Ashley Singhateh          =  +0.80      314  |   +0.79  902 |   +0.02 1564 |   +1.80 1342 |  Indiana St.
1095  Shakira Gresham           =  +0.80      156  |   -0.26 1780 |   +1.06  612 |   -2.19 1670 |  Longwood
1096  Naya Ojukwu               =  +0.80      133  |   +0.69  967 |   +0.11 1472 |  +16.11  477 |  California
1097  Adriana Robles            =  +0.80      249  |   +0.11 1432 |   +0.69  889 |   -2.59 1699 |  UTSA
1098  Sarah Owona               =  +0.80      224  |   +0.66  985 |   +0.14 1438 |   +8.89  796 |  Chattanooga
1099  Yakiya Milton             =  +0.80       89  |   +0.44 1157 |   +0.35 1212 |  +18.00  415 |  Clemson
1100  Anna Foley                =  +0.79      201  |   +0.57 1059 |   +0.23 1326 |   +1.00 1412 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jovi Lefotu               =  +0.79      208  |   -0.63 2148 |   +1.42  407 |   -3.46 1761 |  Hawaii
1102  Kendall Perry             =  +0.79      119  |   -0.21 1740 |   +1.01  646 |  +12.10  627 |  Georgetown
1103  Tessa Grady               =  +0.79      259  |   +1.34  571 |   -0.55 2168 |   +1.11 1403 |  Coastal Carolina
1104  Kya Hurt                  =  +0.79      119  |   +1.10  696 |   -0.31 1927 |  +13.80  564 |  UCF
1105  Lilli Onnela              =  +0.79      228  |   +0.24 1309 |   +0.55 1022 |   -1.84 1643 |  Davidson
1106  Raven Preston             =  +0.78      196  |   +0.90  819 |   -0.11 1703 |   -0.17 1518 |  App State
1107  Jelena Bulajic            =  +0.78      339  |   +1.26  606 |   -0.48 2096 |   +6.24  973 |  Purdue
1108  Juliana Rodger            =  +0.78      166  |   +1.81  380 |   -1.03 2570 |   -1.93 1654 |  Morehead St.
1109  Tristen Taylor            =  +0.77      265  |   +0.46 1135 |   +0.31 1248 |   +6.83  928 |  Temple
1110  Tyonna Bailey             =  +0.77      333  |   +0.61 1027 |   +0.16 1410 |   +6.47  956 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Allie Daniels             =  +0.77      196  |   +1.40  541 |   -0.63 2242 |   -8.78 2163 |  Wright St.
1112  Francesca Baldassarre     =  +0.77       84  |   +0.11 1425 |   +0.66  922 |  +24.44  249 |  Virginia Tech
1113  Peris Smith               =  +0.77      140  |   +0.11 1431 |   +0.66  915 |   -3.45 1759 |  Campbell
1114  Mia Kalich                =  +0.77      209  |   +0.34 1227 |   +0.43 1146 |   +3.71 1181 |  Youngstown St.
1115  Tatum Woodson             =  +0.77      174  |   +0.00 1535 |   +0.77  823 |   -6.16 1970 |  Belmont
1116  Brianne Bailey            =  +0.77      100  |   +0.40 1187 |   +0.37 1197 |   -0.67 1552 |  Montana St.
1117  Whitney Hart              =  +0.77      195  |   +0.94  796 |   -0.17 1761 |   +7.48  884 |  Southern Miss.
1118  Salma Khedr               =  +0.76      222  |   -0.42 1961 |   +1.19  531 |   +7.24  901 |  UIC
1119  Devin Cosgriff            =  +0.76       88  |   +0.77  911 |   -0.01 1594 |  +30.45  129 |  Michigan
1120  Macy Spencer              =  +0.76      360  |   -0.39 1928 |   +1.15  556 |   +6.68  942 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Morgan Trigueiro          =  +0.76      158  |   +0.25 1302 |   +0.51 1048 |   +3.19 1226 |  Southern Utah
1122  Shadasia Brackens         =  +0.76      235  |   +0.75  926 |   +0.01 1569 |   -1.49 1617 |  Old Dominion
1123  Belle Ratliff             =  +0.76      172  |   +0.41 1180 |   +0.35 1215 |   -0.23 1521 |  North Florida
1124  Jim'Miyah Branton         =  +0.75      187  |   -0.51 2053 |   +1.27  481 |   +9.90  728 |  Austin Peay
1125  JaNyla Bush               =  +0.75      216  |   -0.56 2087 |   +1.31  457 |   +5.39 1034 |  Missouri St.
1126  Savanna Creal             =  +0.75      212  |   +0.65  994 |   +0.10 1483 |   +1.91 1334 |  Vermont
1127  Xai Whitfield             =  +0.75      207  |   +0.04 1498 |   +0.71  874 |   +2.44 1284 |  Middle Tenn.
1128  CJ Latta                  =  +0.74      185  |   +0.90  814 |   -0.16 1749 |   +2.59 1272 |  Boise St.
1129  Kyra Anderson             =  +0.74      193  |   +0.79  898 |   -0.05 1638 |  +19.29  378 |  Texas St.
1130  Kamari Sims               =  +0.74      239  |   +0.82  873 |   -0.08 1670 |   +5.50 1025 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Sofia Alonso              =  +0.74      346  |   +2.37  210 |   -1.63 2912 |   +4.95 1074 |  California Baptist
1132  TeSani Green              =  +0.74       85  |   +0.14 1397 |   +0.59  977 |   -0.67 1551 |  Lamar University
1133  Bella Hasan               =  +0.74      169  |   +0.72  946 |   +0.02 1563 |   +1.30 1383 |  Southern Utah
1134  Marisa Chapman            =  +0.73      273  |   -0.87 2356 |   +1.60  332 |   +4.55 1112 |  Yale
1135  Claire Fraser             =  +0.73      278  |   +0.81  878 |   -0.08 1674 |   +0.75 1430 |  Seattle U
1136  Morgan Hawkins            =  +0.73      148  |   +0.84  858 |   -0.12 1709 |  -17.10 2651 |  Northern Ariz.
1137  Olivia Ostoni             =  +0.73      188  |   -0.09 1631 |   +0.82  787 |   -2.88 1714 |  La Salle
1138  Amani Jenkins             =  +0.72       89  |   +0.15 1393 |   +0.58  997 |  +23.31  273 |  Virginia Tech
1139  Mable Doumbia             =  +0.72      182  |   -0.16 1697 |   +0.88  742 |   +2.16 1311 |  FIU
1140  Reese Zemitis             =  +0.71      290  |   +0.91  810 |   -0.19 1797 |   +1.00 1411 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Rebecca Osei-Owusu        =  +0.71      273  |   +0.50 1110 |   +0.21 1341 |   -7.93 2105 |  FDU
1142  Emmah McAmis              =  +0.71      255  |   +1.13  678 |   -0.42 2040 |   +3.28 1215 |  ETSU
1143  Vivien Nejašmić           =  +0.71      232  |   -0.79 2294 |   +1.50  371 |   -3.34 1743 |  La Salle
1144  Taylah Murtagh            =  +0.71      200  |   +0.09 1446 |   +0.62  950 |   -2.05 1663 |  Manhattan
1145  Mia Broom                 =  +0.71      350  |   +0.49 1116 |   +0.21 1339 |   +4.08 1152 |  Columbia
1146  Kaylea Lacey              =  +0.70      264  |   +0.59 1045 |   +0.12 1466 |   +1.86 1337 |  Wichita St.
1147  Shay Ijiwoye              =  +0.70      380  |   +0.88  837 |   -0.18 1769 |   -3.27 1736 |  Stanford
1148  McKayla Hosley            =  +0.70      165  |   +0.66  981 |   +0.04 1544 |   -2.61 1701 |  Longwood
1149  Joanie Quinn              =  +0.69      266  |   +0.27 1286 |   +0.43 1143 |   -5.84 1943 |  La Salle
1150  Ava Miles                 =  +0.69      141  |   +0.75  924 |   -0.06 1649 |  +25.36  226 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Sara Lewis                =  +0.69      312  |   +0.82  872 |   -0.13 1728 |   +4.66 1102 |  George Washington
1152  Neenah George             =  +0.69      236  |   +1.24  624 |   -0.55 2153 |   -6.24 1975 |  Northern Colo.
1153  J'Adore Young             =  +0.69      344  |   +0.98  770 |   -0.29 1907 |   -3.70 1778 |  Providence
1154  Macey Fegan               =  +0.69      273  |   +1.07  718 |   -0.38 2004 |   -8.54 2147 |  Akron
1155  Ava Sawi                  =  +0.69      194  |   -0.20 1731 |   +0.89  731 |  +10.44  702 |  Furman
1156  Mya Kone                  =  +0.68      300  |   -0.78 2283 |   +1.47  392 |   +2.44 1283 |  Middle Tenn.
1157  Jayci Rath                =  +0.68      147  |   -0.23 1761 |   +0.92  707 |   +5.56 1021 |  St. Thomas (MN)
1158  Greta Ramon               =  +0.68      143  |   -0.37 1906 |   +1.05  621 |   -2.38 1684 |  North Ala.
1159  Angeliki Ziaka            =  +0.68      269  |   -0.44 1976 |   +1.12  571 |   +1.50 1368 |  UC Davis
1160  Kyndal Graham             =  +0.67      141  |   +0.30 1256 |   +0.37 1201 |   +6.41  962 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Aryelle Stevens           =  +0.67      197  |   +0.88  841 |   -0.20 1812 |  -10.44 2274 |  Georgia St.
1162  Jocelyn Schiller          =  +0.66      259  |   +0.99  762 |   -0.32 1941 |   -1.08 1588 |  North Dakota St.
1163  Millie Pearson            =  +0.66      121  |   +0.62 1017 |   +0.04 1538 |   -6.95 2024 |  Morehead St.
1164  Olivia O'Meally           =  +0.66      115  |   -0.40 1938 |   +1.06  609 |   +6.91  925 |  NJIT
1165  Marta Moscarella          =  +0.66      142  |   +0.81  884 |   -0.15 1743 |   +8.40  822 |  Xavier
1166  Amiya Moses               =  +0.66      200  |   -0.09 1633 |   +0.75  844 |   -4.73 1862 |  La Salle
1167  Tahys Da Silva            =  +0.66      238  |   -0.38 1921 |   +1.04  628 |  +10.42  703 |  Texas Tech
1168  Jordin Richardson         =  +0.66      130  |   -0.40 1943 |   +1.06  613 |   -2.27 1676 |  Radford
1169  Melicia Nelson            =  +0.65      169  |   -0.03 1562 |   +0.68  899 |   +0.16 1493 |  Southern Utah
1170  Amit Arieli               =  +0.65      169  |   +0.78  910 |   -0.12 1716 |   -4.93 1874 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Milana Nenadic            =  +0.65      108  |   +1.28  600 |   -0.62 2235 |   +0.72 1436 |  Seattle U
1172  Chloe Mann                =  +0.65      281  |   +0.25 1306 |   +0.40 1165 |   +3.24 1220 |  Grand Canyon
1173  Eris Lester               =  +0.65      100  |   +0.82  877 |   -0.17 1757 |  +14.87  523 |  Virginia
1174  Erica Moon                =  +0.65      262  |   +0.22 1328 |   +0.43 1139 |   +3.90 1167 |  Georgia Tech
1175  Antonicia Moultrie        =  +0.65      143  |   -0.21 1742 |   +0.86  752 |   -0.46 1539 |  Ohio
1176  Gia Vukona                =  +0.64      107  |   -0.19 1725 |   +0.84  772 |   +3.44 1204 |  Idaho St.
1177  Layla Hays                =  +0.64       84  |   -0.25 1772 |   +0.89  732 |  +20.37  354 |  Iowa
1178  Kyra Bruyndoncx           =  +0.64      256  |   +0.13 1406 |   +0.51 1057 |   -0.11 1514 |  Davidson
1179  Kirston Verhulst          =  +0.64      273  |   +0.24 1312 |   +0.40 1169 |   +1.66 1354 |  Middle Tenn.
1180  Gabby Casey               =  +0.64      302  |   +0.90  818 |   -0.26 1881 |   -3.86 1789 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Sharnecce Currie-Jelks    =  +0.64      281  |   +1.15  667 |   -0.51 2126 |   +6.69  941 |  Murray St.
1182  Aubree Hupp               =  +0.64      217  |   -0.17 1704 |   +0.80  801 |   -1.41 1606 |  Canisius
1183  Destinee Hooks            =  +0.64      287  |   +0.07 1468 |   +0.57 1002 |  +10.89  682 |  Texas Tech
1184  Kamryn Doty               =  +0.63      220  |   -0.54 2073 |   +1.18  543 |   +0.31 1482 |  Elon
1185  Tristan Rickenbacker      =  +0.63      143  |   +0.63 1010 |   +0.00 1585 |   -3.37 1750 |  East Carolina
1186  Kennedy Harris            =  +0.63      235  |   +0.49 1118 |   +0.14 1435 |  +12.17  626 |  West Virginia
1187  Mackenzie Wright-Rawls    =  +0.63      233  |   -0.25 1778 |   +0.88  737 |   +5.91  996 |  NJIT
1188  Trinity Rowe              =  +0.62      236  |   +1.21  639 |   -0.58 2196 |   +2.53 1276 |  Western Ky.
1189  Nevaeh Parrish            =  +0.62      127  |   +0.90  821 |   -0.27 1894 |   +5.33 1041 |  Eastern Wash.
1190  Dakota Nap                =  +0.62      182  |   -0.34 1878 |   +0.96  675 |   +5.29 1043 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Mahli Abdouch             =  +0.62      242  |   +1.10  699 |   -0.48 2090 |   -1.00 1579 |  South Dakota St.
1192  Mariyah Noel              =  +0.62      182  |   -0.84 2331 |   +1.46  394 |   +5.42 1032 |  Kansas
1193  Maria Konstantinidou      =  +0.61      107  |   +0.15 1386 |   +0.46 1112 |   +4.31 1127 |  San Diego St.
1194  Sienna Wolfe              =  +0.61      168  |   +1.32  581 |   -0.71 2309 |   -5.25 1900 |  Wofford
1195  Lia Anderson              =  +0.61      140  |   +0.22 1327 |   +0.39 1179 |   +5.34 1040 |  Ga. Southern
1196  Megan Hollingsworth       =  +0.60      314  |   -0.38 1916 |   +0.98  662 |   +4.02 1155 |  Boston College
1197  Shorna Preston            =  +0.60      115  |   -1.10 2516 |   +1.70  297 |   +5.98  991 |  FIU
1198  Amiyah Reynolds           =  +0.60      148  |   +0.33 1232 |   +0.27 1281 |   +1.26 1388 |  UT Arlington
1199  Laia Crespin Pastor       =  +0.60      295  |   +0.81  882 |   -0.21 1822 |   +5.70 1009 |  VCU
1200  Ma'Riya Vincent           =  +0.60      281  |   +0.16 1378 |   +0.43 1135 |   +0.99 1413 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Justice Zimmerman         =  +0.59      109  |   -0.59 2121 |   +1.19  535 |  +12.26  621 |  Western Caro.
1202  Reagan Hurst              =  +0.59      188  |   +1.20  642 |   -0.61 2224 |   +1.32 1381 |  Massachusetts
1203  Karolina Padilla          =  +0.59      134  |   -0.71 2227 |   +1.30  464 |   -9.37 2207 |  Denver
1204  Kaitlyn Duhon             =  +0.58      245  |   +0.66  988 |   -0.07 1660 |   +7.39  891 |  Auburn
1205  Vienna Murray             =  +0.58      102  |   +0.70  956 |   -0.12 1714 |  +24.72  240 |  Oklahoma
1206  Amaya Williams            =  +0.57      144  |   -0.01 1551 |   +0.59  986 |  +19.45  374 |  Arizona St.
1207  Taliah Cornish            =  +0.57       87  |   +0.33 1238 |   +0.24 1309 |   +3.15 1229 |  Charlotte
1208  Mahogany Chandler-Roberts =  +0.57      433  |   +1.36  564 |   -0.79 2376 |   +8.02  843 |  UCF
1209  Madisyn Jordan            =  +0.57      113  |   -0.10 1641 |   +0.67  910 |   +9.14  781 |  Wake Forest
1210  Rubi Gray                 =  +0.57      224  |   -0.27 1801 |   +0.84  768 |   +9.81  739 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Journee Harris            =  +0.56       88  |   +0.33 1234 |   +0.23 1318 |   -3.36 1746 |  Southeast Mo. St.
1212  Caroline Dotsey           =  +0.56      245  |   +0.89  828 |   -0.32 1943 |   -0.94 1576 |  Massachusetts
1213  Arianna Jackson           =  +0.56      304  |   -0.01 1553 |   +0.58  996 |  +12.34  620 |  Iowa St.
1214  Ariana Meriedy            =  +0.56      143  |   +0.78  904 |   -0.22 1836 |   +5.05 1068 |  Temple
1215  Kamille Brown             =  +0.56      200  |   +1.48  512 |   -0.92 2479 |   +1.79 1344 |  Western Ky.
1216  Addisen Mastriano         =  +0.56       94  |   +0.18 1361 |   +0.38 1190 |   -2.02 1661 |  Detroit Mercy
1217  Hailee Swain              =  +0.56      396  |   +0.42 1168 |   +0.14 1445 |   -3.60 1770 |  Stanford
1218  Kameryn Dorsey            =  +0.56      253  |   -0.24 1766 |   +0.80  804 |   +0.60 1451 |  Binghamton
1219  Sienna Dauer              =  +0.55      181  |   -0.38 1922 |   +0.93  697 |   +9.05  788 |  UNCW
1220  PATIENCE JOHN             =  +0.55      113  |   +0.37 1201 |   +0.18 1388 |  -11.17 2316 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Isla Juffermans           =  +0.55      201  |   +0.16 1380 |   +0.39 1177 |   -2.10 1667 |  Col. of Charleston
1222  Soma Okolo                =  +0.55      100  |   +0.17 1374 |   +0.38 1185 |  +23.02  280 |  Miami (FL)
1223  Paige Kohler              =  +0.55      209  |   -0.80 2298 |   +1.35  441 |   +4.35 1124 |  Fairfield
1224  Kimmie Hicks              =  +0.55      131  |   +0.55 1070 |   -0.00 1590 |  +11.32  659 |  UNCW
1225  Reagan Wilson             =  +0.55      171  |   +0.69  971 |   -0.14 1733 |   +2.77 1255 |  Toledo
1226  Bella Pucci               =  +0.55      424  |   +0.07 1462 |   +0.47 1095 |   -0.94 1575 |  Binghamton
1227  Aiyanna Perkins           =  +0.54      254  |   -0.38 1924 |   +0.93  704 |   -0.71 1556 |  Massachusetts
1228  Jocelyne Grier            =  +0.54      417  |   +0.35 1219 |   +0.19 1368 |   +3.95 1161 |  Boston College
1229  Ande'a Cherisier          =  +0.54       92  |   +0.28 1275 |   +0.26 1283 |  +21.48  317 |  Pittsburgh
1230  Ada Toribio               =  +0.54      349  |   +0.49 1115 |   +0.05 1537 |   +7.42  890 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Stella Szabo              =  +0.54      203  |   +1.01  753 |   -0.47 2079 |   -5.83 1941 |  Pacific
1232  Destiny Thomas            =  +0.54      217  |   +0.61 1031 |   -0.07 1658 |   +1.46 1372 |  Memphis
1233  Angelina Hodgens          =  +0.54       95  |   -0.27 1798 |   +0.81  793 |   -8.36 2135 |  Sacred Heart
1234  Lea Bartelme              =  +0.54      212  |   +0.19 1355 |   +0.35 1220 |   +6.70  940 |  Maryland
1235  Jaidyn Gunter             =  +0.53      136  |   -0.30 1821 |   +0.83  773 |   +7.17  905 |  Cincinnati
1236  Raina McGowens            =  +0.53      318  |   +0.04 1494 |   +0.49 1077 |   +8.88  797 |  Furman
1237  Shamira Morton            =  +0.53      157  |   +1.30  589 |   -0.77 2367 |   -0.33 1529 |  Seton Hall
1238  Aurora Almón              =  +0.53       96  |   -0.32 1854 |   +0.85  760 |   +9.85  735 |  Florida
1239  Rose Simpson              =  +0.53      185  |   +0.72  945 |   -0.19 1790 |   +0.19 1491 |  UNC Greensboro
1240  Julia Corsentino          =  +0.53      196  |   +0.96  777 |   -0.43 2052 |   -1.43 1610 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Caitie Gingras            =  +0.53      105  |   +1.08  713 |   -0.55 2156 |   +1.51 1367 |  Eastern Wash.
1242  Macie Taylor              =  +0.53      306  |   +0.64  998 |   -0.11 1701 |   +1.74 1347 |  Cleveland St.
1243  Cail Jahnke               =  +0.53       93  |   -0.18 1716 |   +0.71  877 |  +15.52  504 |  Colorado
1244  Miyah Brown               =  +0.53      261  |   +0.35 1220 |   +0.17 1393 |   +6.88  926 |  UIC
1245  Samara Morrow             =  +0.52      145  |   +1.50  503 |   -0.97 2529 |  +10.80  688 |  Abilene Christian
1246  Indiah Hutchinson         =  +0.52       99  |   +0.53 1087 |   -0.01 1595 |   +0.08 1501 |  Howard
1247  Avery Sussex              =  +0.52      290  |   +0.62 1014 |   -0.11 1691 |   +1.10 1405 |  UC Davis
1248  Theresa Biladi            =  +0.52      269  |   +0.63 1007 |   -0.12 1708 |   -7.28 2054 |  FDU
1249  Brecken Snotherly         =  +0.52      359  |   +0.12 1417 |   +0.39 1176 |   +7.72  863 |  High Point
1250  Dora Kastl                =  +0.52      196  |   +0.87  843 |   -0.36 1983 |   +4.88 1078 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Miyah Verse               =  +0.51      288  |   +0.14 1399 |   +0.37 1194 |   +6.50  953 |  Texas A&M
1252  Summer Bostock            =  +0.51       89  |   -0.13 1674 |   +0.65  927 |   +2.29 1299 |  Northeastern
1253  Kira Reynolds             =  +0.51      153  |   -0.35 1885 |   +0.86  753 |  +11.74  642 |  Colorado
1254  Taelar Felton             =  +0.51      134  |   -0.03 1566 |   +0.54 1026 |  -22.89 2876 |  Southern U.
1255  Cora Horvath              =  +0.51      208  |   +0.77  916 |   -0.26 1870 |   -2.31 1678 |  East Texas A&M
1256  Ariadna Termis            =  +0.51      265  |   +0.23 1320 |   +0.28 1268 |   +2.41 1288 |  Georgia Tech
1257  Sadie Sin                 =  +0.51      212  |   +0.98  763 |   -0.48 2092 |   +4.16 1145 |  UC San Diego
1258  Cyriah Griffin            =  +0.51      217  |   -0.55 2082 |   +1.06  611 |   +6.94  922 |  VCU
1259  Talia Maxwell             =  +0.50      180  |   +1.69  423 |   -1.18 2680 |   -0.69 1554 |  Cal St. Fullerton
1260  Naylee Cortes             =  +0.50      141  |   -0.10 1639 |   +0.60  973 |   +9.71  748 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  765 |   -0.48 2103 |   -4.15 1820 |  American
1262  Hillary Dawson            =  +0.49      159  |   -0.01 1548 |   +0.50 1062 |  +12.49  613 |  Louisiana Tech
1263  Danni Scully              =  +0.49      103  |   +0.98  769 |   -0.49 2106 |   +3.05 1236 |  Ohio
1264  Alexis Leyva              =  +0.49      320  |   -0.46 1987 |   +0.94  688 |   -0.02 1507 |  Wichita St.
1265  Imani Daniel              =  +0.48      273  |   +0.08 1459 |   +0.41 1162 |   +1.03 1410 |  Louisiana
1266  Grace Hintz               =  +0.48      232  |   +1.28  601 |   -0.80 2382 |   +2.60 1271 |  Weber St.
1267  Taia McMechan             =  +0.48      153  |   +0.85  856 |   -0.37 1996 |   -1.81 1640 |  Sacred Heart
1268  Vera Söderblom            =  +0.48      172  |   +0.06 1478 |   +0.42 1149 |   +1.30 1384 |  USC Upstate
1269  Jaelynn Housey            =  +0.48      254  |   -0.41 1949 |   +0.89  733 |   -3.34 1744 |  Fla. Atlantic
1270  Krystal Arnason           =  +0.48      217  |   -0.12 1661 |   +0.60  976 |   +2.91 1245 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Cate Carlson              =  +0.47      216  |   +0.07 1463 |   +0.40 1167 |   -1.29 1599 |  Radford
1272  Keiara Gregory            =  +0.47      112  |   -0.65 2165 |   +1.12  572 |   +3.78 1178 |  Bethune-Cookman
1273  Evelyn Shane              =  +0.47      187  |   +0.64 1003 |   -0.17 1755 |   +6.77  933 |  Saint Louis
1274  Dorja Zaja                =  +0.47      125  |   -0.21 1738 |   +0.68  902 |  +11.46  656 |  Wisconsin
1275  Abby Tuttle               =  +0.47      262  |   +0.61 1023 |   -0.15 1741 |  -13.76 2476 |  UNI
1276  Erica Carr                =  +0.47      204  |   +0.40 1184 |   +0.07 1517 |  -11.82 2360 |  Northwestern St.
1277  Jestiny Dixon             =  +0.47      176  |   -1.08 2503 |   +1.55  350 |  -23.70 2898 |  Southern U.
1278  Zoe Shaw                  =  +0.47       85  |   +0.22 1322 |   +0.24 1307 |  +16.37  469 |  UC Santa Barbara
1279  Luisa Vydrova             =  +0.46      275  |   -0.56 2085 |   +1.02  639 |   +3.98 1159 |  Yale
1280  Jadyn Atchison            =  +0.46      221  |   +1.38  554 |   -0.91 2471 |   -2.36 1683 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Kaylah Thornton           =  +0.46      205  |   -0.08 1618 |   +0.54 1027 |   -9.67 2230 |  Akron
1282  Abby Krzewinski           =  +0.46      114  |   -0.59 2119 |   +1.05  618 |   -0.81 1566 |  North Dakota St.
1283  Claire Sheppard           =  +0.46      158  |   -0.10 1649 |   +0.56 1013 |   -0.72 1558 |  South Dakota St.
1284  Karina Gordon             =  +0.46      217  |   +0.67  976 |   -0.21 1823 |   -0.77 1560 |  FGCU
1285  Kanija Daniel             =  +0.45      217  |   +0.13 1405 |   +0.32 1238 |  +16.45  464 |  Tulane
1286  Jala Wilson               =  +0.45      179  |   -0.63 2156 |   +1.09  593 |   +5.13 1058 |  Mercer
1287  Abbey Vallance            =  +0.45      153  |   -1.56 2826 |   +2.01  192 |   +2.31 1294 |  St. Thomas (MN)
1288  Saniya Jones              =  +0.45       85  |   +0.31 1249 |   +0.14 1440 |   +1.44 1374 |  Howard
1289  Brianna Byars             =  +0.45      399  |   +1.18  652 |   -0.73 2333 |   +2.40 1290 |  Georgetown
1290  Aili Tanke                =  +0.45      323  |   -0.41 1951 |   +0.86  754 |   -6.25 1976 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Addy Horsley              =  +0.44      146  |   +0.57 1060 |   -0.12 1715 |   -2.18 1669 |  Utah St.
1292  Stella Mavuanga           =  +0.44      148  |   +0.23 1316 |   +0.21 1336 |   +5.97  992 |  Xavier
1293  Diamond Watters           =  +0.43      134  |   +0.78  903 |   -0.35 1973 |   -0.66 1547 |  Towson
1294  Amya Moody                =  +0.43       99  |   +0.29 1271 |   +0.15 1430 |   -1.64 1628 |  CSUN
1295  Gracyn Lovette            =  +0.43      343  |   +0.33 1233 |   +0.10 1485 |   -4.62 1852 |  Lehigh
1296  Autumn McCall             =  +0.43      163  |   -0.07 1608 |   +0.50 1066 |   +1.97 1329 |  St. Thomas (MN)
1297  Nia Scott                 =  +0.43      279  |   -0.15 1683 |   +0.58  992 |   +5.59 1018 |  Bryant
1298  Elisha Dykstra            =  +0.43      105  |   -0.37 1912 |   +0.80  799 |   -3.81 1786 |  Lindenwood
1299  Emily Eadie               =  +0.43      198  |   +0.23 1317 |   +0.20 1356 |   +3.13 1231 |  Princeton
1300  Isabella Wesley           =  +0.42      266  |   +0.53 1086 |   -0.11 1694 |   -0.90 1573 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Mary-Kate Tshibuabua      =  +0.42      262  |   +0.72  942 |   -0.30 1913 |   +4.13 1147 |  George Mason
1302  Quinn Vice                =  +0.42      230  |   +0.73  939 |   -0.30 1917 |   -5.46 1912 |  Drake
1303  Celeste Harper            =  +0.42      185  |   +0.10 1441 |   +0.33 1235 |   -1.48 1615 |  Manhattan
1304  Alexandra Cummins         =  +0.42      190  |   +0.55 1071 |   -0.13 1724 |   +2.14 1316 |  UC San Diego
1305  Sophia Askew-Goncalves    =  +0.42      115  |   +0.60 1034 |   -0.18 1776 |  -11.00 2305 |  Grambling
1306  Jeriyah Baines            =  +0.42       88  |   +0.45 1141 |   -0.04 1621 |   -4.53 1843 |  East Texas A&M
1307  Lizzy Gruber              =  +0.42      270  |   +1.15  668 |   -0.73 2331 |   -2.81 1710 |  Maine
1308  Anna Kunzwiler            =  +0.42      203  |   -0.08 1617 |   +0.49 1079 |   +0.67 1443 |  Bucknell
1309  Jada Williams             =  +0.41      169  |   +0.76  923 |   -0.34 1964 |   -6.45 1994 |  Milwaukee
1310  Sumayah Sugapong          =  +0.41      287  |   +0.43 1162 |   -0.02 1611 |   +3.37 1210 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jordyn DeVaughn           =  +0.41      302  |   +0.56 1063 |   -0.15 1742 |   +2.81 1252 |  Air Force
1312  Akeelah Lafleur           =  +0.41       92  |   -0.32 1848 |   +0.73  863 |   +0.74 1433 |  Towson
1313  Grace Sundback            =  +0.41      165  |   -0.20 1727 |   +0.61  957 |   +4.41 1121 |  Siena
1314  Zoe Stewart               =  +0.40      384  |   +0.20 1347 |   +0.20 1349 |   -0.42 1536 |  Howard
1315  Jaeda Murphy              =  +0.40      292  |   -0.33 1861 |   +0.73  859 |   -4.02 1807 |  Milwaukee
1316  Opal Bird                 =  +0.40      282  |   -0.25 1774 |   +0.64  929 |   +6.12  982 |  Wake Forest
1317  Natalie Ramsey            =  +0.40       85  |   -0.22 1757 |   +0.62  943 |   +7.29  897 |  South Dakota
1318  Diann Jackson             =  +0.40      198  |   +0.51 1106 |   -0.11 1698 |   -5.70 1931 |  Buffalo
1319  Nevaeh Lucious            =  +0.40      176  |   -0.51 2047 |   +0.90  723 |   +4.37 1123 |  Missouri St.
1320  Grace Galbavy             =  +0.39      222  |   -1.38 2712 |   +1.77  266 |   +6.46  957 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Ari Woodard               =  +0.39      251  |   +1.03  739 |   -0.64 2250 |   -0.09 1510 |  Seton Hall
1322  Solenne Olenga            =  +0.39      187  |   +0.50 1112 |   -0.12 1706 |   -6.01 1957 |  Lamar University
1323  Komari Booker             =  +0.39       93  |   +0.73  936 |   -0.34 1968 |   +2.44 1282 |  NIU
1324  Makayla Presser-Palmer    =  +0.39      234  |   -0.03 1567 |   +0.42 1153 |   +0.89 1418 |  Arizona
1325  Shirel Nahum              =  +0.39      218  |   +0.31 1251 |   +0.08 1508 |   +5.23 1054 |  UC Irvine
1326  Ava Zediker               =  +0.39      335  |   +0.80  892 |   -0.41 2036 |   +1.46 1373 |  Creighton
1327  Dayana Mendes             =  +0.38      149  |   +0.63 1008 |   -0.25 1860 |  +20.67  344 |  Miami (FL)
1328  Meredith Tippner          =  +0.38      337  |   -0.16 1700 |   +0.54 1023 |   +7.01  915 |  High Point
1329  Layla-J Cameron           =  +0.38       94  |   +0.11 1427 |   +0.27 1279 |   -4.08 1812 |  Central Ark.
1330  Jaeda Wilson              =  +0.38      208  |   +0.32 1243 |   +0.06 1529 |   +3.49 1199 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kaemyn Bekemeier          =  +0.38      326  |   -0.70 2220 |   +1.08  599 |   +3.45 1203 |  Missouri St.
1332  Magda Freire              =  +0.38      141  |   +0.49 1122 |   -0.11 1696 |   +4.47 1119 |  Dartmouth
1333  Brooke Suttle             =  +0.37      311  |   +0.55 1068 |   -0.18 1775 |   +4.49 1115 |  Penn
1334  Olivia Olson              =  +0.37      301  |   +0.16 1379 |   +0.21 1338 |   +2.15 1315 |  Marshall
1335  Teagan Mallegni           =  +0.37      280  |   +0.37 1207 |   +0.00 1581 |  +11.28  660 |  Wisconsin
1336  Anjanae Richardson        =  +0.37      272  |   +0.94  800 |   -0.56 2182 |   +0.31 1483 |  Memphis
1337  Fanta Kone                =  +0.37      198  |   -0.46 1989 |   +0.83  774 |   -2.75 1705 |  Sam Houston
1338  Camryn Collins            =  +0.37      250  |   +0.54 1078 |   -0.17 1758 |   +0.48 1462 |  Northeastern
1339  Breauna Ware              =  +0.36      273  |   -0.16 1694 |   +0.52 1038 |   +6.02  989 |  Wake Forest
1340  Reagan Bender             =  +0.36      113  |   +0.17 1367 |   +0.19 1369 |  +19.76  368 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Taryn Campbell            =  +0.36      227  |   +0.57 1054 |   -0.21 1818 |   -6.70 2007 |  Central Conn. St.
1342  Sanaa Tripp               =  +0.36      135  |   -0.46 1993 |   +0.82  784 |  +12.24  622 |  St. John's (NY)
1343  Lucia France              =  +0.36      153  |   +0.24 1313 |   +0.12 1453 |   +3.04 1237 |  ETSU
1344  Cherie Spencer            =  +0.36      224  |   +0.07 1467 |   +0.29 1262 |   +5.80 1002 |  North Texas
1345  Jayla Constant            =  +0.36      260  |   +0.09 1451 |   +0.27 1274 |   -3.73 1780 |  UNLV
1346  Olivia Kulyk              =  +0.36      220  |   -0.74 2245 |   +1.10  587 |   +3.95 1163 |  Fordham
1347  Heidur Karlsdottir        =  +0.36      162  |   +0.61 1028 |   -0.25 1867 |  +13.53  574 |  Colorado St.
1348  Jaidyn Harper             =  +0.36       87  |   -0.70 2221 |   +1.06  610 |   +4.24 1134 |  ETSU
1349  Ilse de Vries             =  +0.35      155  |   +0.20 1349 |   +0.16 1412 |   -1.94 1655 |  Stanford
1350  Anisa Akinola             =  +0.35      181  |   -1.46 2773 |   +1.82  256 |   -2.97 1720 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Esther Rodellar           =  +0.35      166  |   +0.20 1350 |   +0.16 1411 |   -3.71 1779 |  Sam Houston
1352  Emma Zuccon               =  +0.35      160  |   +0.87  844 |   -0.52 2128 |   -0.90 1572 |  UAlbany
1353  Giana Hoddinott           =  +0.35      152  |   -0.40 1942 |   +0.75  845 |   -1.23 1594 |  Rider
1354  Anna Gooden               =  +0.35      234  |   +0.21 1334 |   +0.13 1451 |   +7.56  876 |  Kansas
1355  Brynna Pukis              =  +0.35      188  |   -1.05 2479 |   +1.40  418 |   +9.50  760 |  Idaho
1356  Kayleigh Heckel           =  +0.34      100  |   -0.30 1830 |   +0.64  930 |   +0.80 1424 |  UConn
1357  Anna Wypych               =  +0.34      103  |   -0.19 1720 |   +0.53 1034 |  +20.22  357 |  Michigan St.
1358  Grace Booth               =  +0.34      273  |   +0.81  879 |   -0.47 2087 |   +0.80 1422 |  USC Upstate
1359  Mia James                 =  +0.34      204  |   -0.04 1579 |   +0.38 1186 |   -3.04 1726 |  Col. of Charleston
1360  Rosalie Esser             =  +0.34       90  |   +0.37 1203 |   -0.03 1620 |   +7.13  909 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Hilary Fuller             =  +0.33      118  |   -0.69 2212 |   +1.02  638 |  +11.01  673 |  Oregon
1362  Emmy Stout                =  +0.33      199  |   -0.66 2175 |   +0.99  657 |   -3.61 1771 |  Liberty
1363  Olivia Leung              =  +0.33      330  |   +0.45 1148 |   -0.12 1707 |   +0.84 1421 |  Dayton
1364  Stanislava Kabernick      =  +0.33       90  |   +0.27 1285 |   +0.06 1527 |   +3.80 1177 |  Middle Tenn.
1365  Chauncey Andersen         =  +0.33      160  |   -0.51 2049 |   +0.84  769 |   +8.86  798 |  UC Santa Barbara
1366  Jada Hunter               =  +0.33      218  |   -0.85 2335 |   +1.18  538 |   +7.23  902 |  Fresno St.
1367  Evelyn McKnight           =  +0.33      204  |   +0.64 1000 |   -0.31 1929 |   +1.97 1328 |  Youngstown St.
1368  Jasmynne Gibson           =  +0.33      221  |   +0.51 1107 |   -0.18 1781 |   +9.96  726 |  UCF
1369  Tamia Watkins             =  +0.32      252  |   +0.41 1178 |   -0.09 1677 |   -0.31 1528 |  Elon
1370  Avery Mier                =  +0.32       99  |   -0.71 2224 |   +1.03  630 |   -1.86 1648 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Mackenzie Shivers         =  +0.32      106  |   +0.14 1401 |   +0.19 1370 |   +7.69  866 |  Oregon St.
1372  Keira Scott               =  +0.32      190  |   -0.32 1852 |   +0.64  931 |  +12.01  630 |  Syracuse
1373  Katie Diao                =  +0.32      140  |   +0.67  978 |   -0.35 1971 |   +4.48 1118 |  Yale
1374  Claudia Clement Marsan    =  +0.32      100  |   +0.58 1049 |   -0.26 1873 |   +0.35 1479 |  Marist
1375  Micah O'Dell              =  +0.32      264  |   -1.09 2507 |   +1.41  414 |   +3.26 1217 |  Mercer
1376  Bailey Timmons            =  +0.32      228  |   -0.56 2084 |   +0.87  747 |   +1.15 1398 |  Louisiana
1377  Georgia Simonsen          =  +0.32      200  |   -0.16 1699 |   +0.48 1092 |   -1.87 1649 |  Radford
1378  Maria Burliga             =  +0.31      253  |   -0.53 2062 |   +0.84  770 |   +7.36  894 |  San Francisco
1379  Chinenye Odenigbo         =  +0.31      200  |   +0.24 1311 |   +0.07 1519 |   -0.09 1511 |  Massachusetts
1380  Mason Quinn               =  +0.30      255  |   +1.22  638 |   -0.91 2473 |   +2.04 1324 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Ava Raymond               =  +0.30      212  |   +0.14 1395 |   +0.16 1416 |   +2.80 1253 |  UT Arlington
1382  Marina Radocaj            =  +0.30      117  |   -0.69 2215 |   +0.99  654 |   -5.52 1918 |  Pacific
1383  Emma Blair                =  +0.30      172  |   -0.12 1664 |   +0.42 1148 |   +0.32 1481 |  USC Upstate
1384  Delainey Miller           =  +0.30      217  |   +0.57 1057 |   -0.27 1889 |   +3.87 1169 |  Santa Clara
1385  Simone Pelish             =  +0.30      216  |   +0.94  793 |   -0.65 2254 |   +0.36 1476 |  Villanova
1386  Ines Zounia               =  +0.30      123  |   +0.67  975 |   -0.37 2000 |   +3.24 1219 |  Grand Canyon
1387  Camryn O'Neil             =  +0.29      178  |   +0.10 1442 |   +0.20 1352 |   -8.67 2154 |  Jackson St.
1388  Karissa Antoine           =  +0.29      209  |   +0.39 1190 |   -0.10 1687 |   +3.68 1188 |  Siena
1389  Dionne Madjo              =  +0.29      211  |   +0.29 1269 |   +0.00 1586 |   +4.72 1096 |  San Diego St.
1390  Carmaya Bowman            =  +0.29      117  |   -0.32 1850 |   +0.61  965 |   -1.03 1581 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Maja Rohkohl              =  +0.29      127  |   -0.03 1560 |   +0.32 1244 |   +7.92  848 |  Duquesne
1392  Sara Schmerbach           =  +0.29      137  |   +0.74  928 |   -0.45 2068 |   +2.64 1268 |  Santa Clara
1393  Eva Levingston            =  +0.29      160  |   +0.44 1151 |   -0.16 1747 |   -0.23 1523 |  Robert Morris
1394  Liv Collins               =  +0.29       96  |   +0.26 1295 |   +0.03 1549 |   -8.68 2155 |  Portland St.
1395  Jasmine Timmerson         =  +0.29      134  |   +0.07 1470 |   +0.22 1331 |   +2.59 1273 |  Davidson
1396  AVERY.HURST               =  +0.28      278  |   +0.64 1004 |   -0.35 1974 |  -11.94 2368 |  Kansas City
1397  Nayli Padilla             =  +0.28      260  |   +0.04 1495 |   +0.24 1305 |   +2.26 1301 |  San Diego St.
1398  Hannah Robbins            =  +0.28      229  |   -0.03 1565 |   +0.31 1251 |   +3.20 1225 |  Weber St.
1399  Sydney Huber              =  +0.28      238  |   +1.82  376 |   -1.54 2873 |   +7.34  895 |  Murray St.
1400  Rayne Wright              =  +0.28      184  |   +1.85  362 |   -1.57 2884 |   +9.11  782 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ayla Habbal               =  +0.27       87  |   +0.66  986 |   -0.38 2008 |   +7.02  913 |  George Washington
1402  Nilah Rivera              =  +0.27       90  |   +0.02 1516 |   +0.26 1287 |   -3.91 1801 |  Hampton
1403  Timberlynn Yeast          =  +0.27      103  |   +0.67  974 |   -0.40 2028 |   +2.31 1295 |  Robert Morris
1404  Abigail Casper            =  +0.27      163  |   +0.00 1534 |   +0.27 1280 |   -3.21 1733 |  Holy Cross
1405  Kylie Diaz                =  +0.27      184  |   -0.24 1769 |   +0.51 1052 |   +2.42 1286 |  UMass Lowell
1406  Justice Tramble           =  +0.27      212  |   +1.10  691 |   -0.84 2408 |   +1.20 1394 |  Northeastern
1407  Morgan Maldonado          =  +0.27      236  |   +0.69  969 |   -0.42 2043 |   +2.73 1259 |  Boise St.
1408  Ella Wigal                =  +0.26      162  |   -1.20 2597 |   +1.47  391 |   -5.20 1889 |  Winthrop
1409  Jayla Hearp               =  +0.26      263  |   +0.61 1032 |   -0.34 1966 |   -2.71 1704 |  East Carolina
1410  Isabella Casey            =  +0.26      207  |   +1.17  661 |   -0.90 2462 |   +1.96 1331 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Skye Owen                 =  +0.26      133  |   +0.11 1422 |   +0.15 1428 |   +2.75 1257 |  Florida
1412  Jovana Jevtovic           =  +0.26      115  |   +0.46 1140 |   -0.20 1799 |  +14.20  555 |  California
1413  Zaniyah Williams          =  +0.26       97  |   -0.15 1680 |   +0.41 1163 |   +4.38 1122 |  Auburn
1414  Summah Hanson             =  +0.26      171  |   -0.67 2188 |   +0.93  705 |   +5.35 1039 |  UC Irvine
1415  Veronaye Charlton         =  +0.25      160  |   -0.49 2031 |   +0.75  847 |   +6.34  965 |  Austin Peay
1416  Lanaijha Johnson          =  +0.25      165  |   -0.16 1695 |   +0.41 1156 |   -4.73 1861 |  Sam Houston
1417  Yana Karamfilova          =  +0.25      159  |   +0.02 1509 |   +0.22 1329 |   -5.97 1954 |  Pacific
1418  Paris Santacaterina       =  +0.25      149  |   -0.83 2321 |   +1.08  601 |   -4.10 1814 |  Central Ark.
1419  Ella Ryan                 =  +0.24      133  |   -0.28 1802 |   +0.52 1044 |  +18.80  388 |  Arizona St.
1420  Izzy McPherson            =  +0.24      245  |   -0.24 1770 |   +0.49 1081 |   +7.30  896 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Jazmyne Jackson           =  +0.24      269  |   +1.32  583 |   -1.08 2607 |   +0.20 1487 |  Louisiana
1422  Grace O'Sullivan          =  +0.24      297  |   +0.88  840 |   -0.64 2246 |   +4.17 1143 |  Princeton
1423  Alden Yergey              =  +0.24      179  |   +0.60 1038 |   -0.36 1988 |   +6.91  924 |  UMBC
1424  Khadee Hession            =  +0.24      210  |   +0.20 1343 |   +0.04 1543 |  +15.26  509 |  Tulane
1425  NaTallia Urlacher         =  +0.24      227  |   -0.55 2080 |   +0.79  811 |   -9.09 2190 |  Saint Mary's (CA)
1426  Larissa Hubbard           =  +0.24      102  |   -1.15 2550 |   +1.38  424 |   +0.56 1456 |  Lamar University
1427  Jorey Buwalda             =  +0.24      158  |   +0.53 1088 |   -0.29 1908 |   +0.52 1459 |  Green Bay
1428  Jordan Jones              =  +0.23      145  |   -0.34 1873 |   +0.57 1001 |   +5.94  994 |  Florida
1429  Gabby Mundy               =  +0.23      148  |   +0.34 1228 |   -0.11 1690 |   -5.40 1909 |  Wofford
1430  Ava Persichetti           =  +0.23      315  |   +1.11  686 |   -0.88 2454 |   +9.79  742 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Avery Waddington          =  +0.23      194  |   +0.91  808 |   -0.68 2282 |   -5.77 1935 |  Montana
1432  Madison Austin            =  +0.23      117  |   +0.97  775 |   -0.74 2345 |  +10.59  698 |  Illinois St.
1433  Hannah Linthacum          =  +0.22      208  |   +0.52 1099 |   -0.30 1910 |   +3.71 1180 |  Missouri St.
1434  Maggie Cavanaugh          =  +0.22      332  |   -0.22 1750 |   +0.44 1124 |   +5.16 1057 |  New Hampshire
1435  Shay Shippen              =  +0.22      129  |   +0.56 1062 |   -0.34 1962 |   -4.30 1829 |  Montana
1436  Aolani Woldai             =  +0.22      217  |   -1.03 2469 |   +1.25  493 |   +2.42 1287 |  UTEP
1437  Cori Allen                =  +0.22      192  |   +0.31 1255 |   -0.09 1679 |   -0.11 1512 |  Dayton
1438  Lev Feiman                =  +0.22      221  |   -0.42 1959 |   +0.64  933 |   +3.67 1189 |  UC San Diego
1439  Ayse Melek Demirer        =  +0.22       84  |   -0.38 1917 |   +0.59  982 |  +20.84  339 |  Louisville
1440  Maya Linton               =  +0.21      117  |   +0.04 1485 |   +0.17 1396 |   -2.69 1703 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  SaBreya Monsanto          =  +0.21      141  |   -1.24 2624 |   +1.45  398 |   -0.29 1527 |  ETSU
1442  Kassidy Thompson          =  +0.21      193  |   -0.09 1635 |   +0.31 1250 |   +6.00  990 |  New Hampshire
1443  Savannah Curry            =  +0.21      177  |   -0.34 1884 |   +0.56 1015 |   +9.28  773 |  South Fla.
1444  Geren Hawthorne           =  +0.21       86  |   -0.37 1910 |   +0.58  991 |   -6.57 1996 |  Jacksonville
1445  Kennedy Holman            =  +0.21      114  |   -1.12 2527 |   +1.33  453 |  +10.91  679 |  Oregon
1446  Shelby Bowman             =  +0.21      189  |   +0.03 1506 |   +0.18 1377 |   -2.49 1693 |  Western Ill.
1447  Averi Aaron               =  +0.21      264  |   +0.46 1137 |   -0.25 1864 |   +5.61 1015 |  Purdue
1448  Bailey Flavell            =  +0.21      305  |   +0.13 1403 |   +0.07 1511 |   -5.35 1905 |  Hawaii
1449  Ava Card                  =  +0.21      130  |   +0.79  900 |   -0.58 2194 |   +9.85  734 |  Chattanooga
1450  Rylee Bess                =  +0.21      269  |   -1.40 2731 |   +1.61  331 |   +7.17  906 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Maria Sánchez Pitarch     =  +0.21      249  |   -0.13 1668 |   +0.33 1230 |   -4.18 1822 |  Canisius
1452  Carrington Jones          =  +0.20      291  |   +0.45 1147 |   -0.25 1857 |  -14.97 2546 |  Southeast Mo. St.
1453  Filippa Tilliander        =  +0.20       88  |   -1.35 2696 |   +1.55  352 |   +8.09  838 |  Oregon
1454  Lina Falk                 =  +0.19      302  |   -0.39 1935 |   +0.59  984 |   +2.24 1303 |  Pepperdine
1455  Savannah Stricker         =  +0.19      133  |   +0.07 1465 |   +0.12 1455 |   -3.02 1724 |  New Mexico
1456  Apostolia Zormpala        =  +0.19       84  |   +1.23  632 |   -1.03 2574 |   -3.79 1785 |  UTEP
1457  Mari Milton               =  +0.19      351  |   -0.26 1789 |   +0.45 1117 |   -0.67 1550 |  Wichita St.
1458  Tierney Kelsey            =  +0.19      247  |   +1.08  714 |   -0.89 2455 |   +0.15 1496 |  Memphis
1459  Yanniah Boyd              =  +0.18      378  |   +0.99  761 |   -0.80 2385 |   -1.95 1657 |  Binghamton
1460  Ally Timm                 =  +0.18      371  |   +1.06  723 |   -0.88 2447 |   +5.26 1049 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Sophie Sene               =  +0.18      140  |   -0.49 2028 |   +0.67  904 |  +12.88  598 |  Colorado St.
1462  Alexandra Eschmeyer       =  +0.18      292  |   -0.03 1571 |   +0.21 1335 |   -3.86 1790 |  Stanford
1463  Emma Haan                 =  +0.18      281  |   +1.44  522 |   -1.27 2734 |   -0.15 1515 |  Vermont
1464  Kayla Jones               =  +0.18      266  |   +0.02 1512 |   +0.16 1414 |   +4.69 1100 |  LMU (CA)
1465  Audrey Shindelar          =  +0.18      197  |   +0.36 1215 |   -0.18 1778 |   -2.24 1672 |  South Dakota St.
1466  Ruke Ogbevire             =  +0.18      100  |   +0.06 1473 |   +0.12 1468 |   -3.65 1773 |  Sam Houston
1467  Torri James               =  +0.17      188  |   +0.89  825 |   -0.73 2324 |   +1.70 1350 |  Western Ky.
1468  Marta Forsline            =  +0.17      250  |   +0.29 1267 |   -0.12 1713 |   +0.20 1490 |  UC Davis
1469  Makenzie Luehring         =  +0.17      225  |   +0.73  940 |   -0.56 2172 |   -6.74 2012 |  Oakland
1470  Pahlyss Hokianga          =  +0.17      144  |   +0.02 1508 |   +0.14 1433 |   +7.76  860 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Julia Wilson              =  +0.17      114  |   +1.22  633 |   -1.06 2593 |   +4.58 1111 |  Gonzaga
1472  Brynn Lusby               =  +0.17      119  |   -0.24 1771 |   +0.41 1157 |   -3.99 1805 |  North Ala.
1473  Amaya Redd                =  +0.17      183  |   -0.45 1979 |   +0.61  952 |   -0.47 1540 |  Tennessee Tech
1474  Jade Rucker               =  +0.16      142  |   -1.13 2535 |   +1.29  466 |   +9.47  762 |  Austin Peay
1475  D'Myjah Bolds             =  +0.16      295  |   +1.42  532 |   -1.26 2731 |   +5.57 1020 |  Saint Louis
1476  Mariah Cross              =  +0.16      178  |   +0.57 1053 |   -0.41 2034 |   +3.59 1196 |  Temple
1477  Ariella Henigan           =  +0.16      310  |   -0.64 2163 |   +0.80  796 |   -1.68 1632 |  Howard
1478  Joniyah Bland-Fitzpatrick =  +0.16      211  |   -0.29 1808 |   +0.44 1122 |   +2.06 1323 |  Bowling Green
1479  Cloe Vecina               =  +0.16      314  |   +0.69  963 |   -0.54 2146 |   +3.67 1190 |  Yale
1480  Lara Alonso               =  +0.16      196  |   -0.01 1552 |   +0.17 1398 |   +0.88 1419 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Zeryhia Aokuso            =  +0.15      232  |   +0.51 1108 |   -0.35 1977 |   +2.40 1289 |  Gonzaga
1482  Madison Huhn              =  +0.15      106  |   +0.76  921 |   -0.61 2217 |  -11.22 2320 |  UTRGV
1483  Sania Richardson          =  +0.15      247  |   -0.98 2436 |   +1.13  567 |   +5.54 1023 |  Auburn
1484  Whitney Stafford          =  +0.15      287  |   +0.00 1529 |   +0.14 1434 |  -11.30 2326 |  Kent St.
1485  Maren Schmotzer           =  +0.14      179  |   -0.68 2203 |   +0.83  779 |  -11.31 2329 |  UNI
1486  Daisia Mitchell           =  +0.14      236  |   -1.42 2738 |   +1.56  347 |   -1.40 1604 |  App State
1487  Aubrey Hishaw             =  +0.14      171  |   -0.23 1763 |   +0.37 1195 |  -12.50 2407 |  Oral Roberts
1488  Eleecia Carter            =  +0.14      170  |   +0.21 1340 |   -0.07 1654 |   +0.45 1465 |  UAB
1489  Erica King                =  +0.14      213  |   +0.13 1409 |   +0.01 1579 |   +0.80 1425 |  Youngstown St.
1490  Olivia Rodrigues          =  +0.14      254  |   -0.29 1815 |   +0.43 1141 |   -4.11 1815 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Olivia Medford            =  +0.13      178  |   -0.78 2277 |   +0.91  711 |   -7.92 2104 |  Tarleton St.
1492  Lizzie Holder             =  +0.13      177  |   +0.02 1507 |   +0.11 1475 |   -5.09 1883 |  Navy
1493  Zoli Khalil               =  +0.13      217  |   -0.13 1667 |   +0.26 1289 |   -3.76 1781 |  Towson
1494  Julia Leach               =  +0.13      216  |   -0.97 2432 |   +1.10  584 |   +2.25 1302 |  Air Force
1495  Paula Tirado              =  +0.12       96  |   +0.00 1531 |   +0.12 1458 |   +8.37  823 |  San Francisco
1496  Emma Lizotte              =  +0.12       90  |   -0.55 2078 |   +0.67  906 |   -1.94 1656 |  Holy Cross
1497  Ema Rychtecka             =  +0.12      175  |   +0.91  812 |   -0.78 2373 |   -2.06 1664 |  Delaware
1498  Ellie Richardson          =  +0.12      238  |   +0.39 1196 |   -0.27 1885 |   +8.22  833 |  Western Caro.
1499  Kate Schat                =  +0.11      161  |   +0.58 1048 |   -0.47 2080 |   +3.96 1160 |  Santa Clara
1500  Jamila Ray                =  +0.11       98  |   +0.17 1368 |   -0.06 1647 |   -1.71 1634 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ericka Huggins            =  +0.11      109  |   +0.83  866 |   -0.72 2315 |   -2.94 1718 |  Northern Colo.
1502  Mia Bergstrom             =  +0.11      288  |   -0.03 1563 |   +0.14 1442 |   +4.72 1097 |  Saint Louis
1503  Olivia Brown              =  +0.11      228  |   +0.70  952 |   -0.60 2209 |  -11.41 2333 |  Wright St.
1504  Denza Allen               =  +0.11      209  |   +0.12 1420 |   -0.01 1597 |   -7.21 2049 |  Valparaiso
1505  Jahzara Green             =  +0.10       93  |   -0.65 2169 |   +0.76  841 |   -5.28 1902 |  Saint Joseph's
1506  Claudia Lazaro            =  +0.10      235  |   -0.34 1876 |   +0.44 1125 |   -5.24 1898 |  New Haven
1507  Kenley McCarn             =  +0.10      307  |   +0.40 1181 |   -0.31 1925 |   -8.94 2178 |  Belmont
1508  Makayla Jackson           =  +0.09      348  |   -0.71 2223 |   +0.80  805 |   -1.34 1602 |  Detroit Mercy
1509  Zhen Craft                =  +0.09      141  |   -0.09 1630 |   +0.18 1387 |  +21.41  320 |  Tennessee
1510  Anna Stromberg            =  +0.09      125  |   +0.44 1154 |   -0.35 1982 |   -4.15 1819 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Ashley Chea               =  +0.09      344  |   +1.49  507 |   -1.40 2809 |   +3.61 1194 |  Princeton
1512  Julianna Almeida          =  +0.09      281  |   +1.77  396 |   -1.68 2930 |   -4.13 1818 |  Navy
1513  Lilli Barnes              =  +0.09      294  |   +0.79  899 |   -0.71 2303 |   -5.16 1886 |  Ball St.
1514  Ritorya Tamilo            =  +0.09      265  |   -0.16 1698 |   +0.25 1295 |   -6.03 1960 |  Hawaii
1515  Aniyah Riddell            =  +0.08      113  |   +0.42 1171 |   -0.33 1951 |   +7.44  887 |  Idaho
1516  Nicole Steiner            =  +0.08      155  |   +0.42 1172 |   -0.33 1954 |   +7.65  869 |  UC Santa Barbara
1517  Sophie Nascimento         =  +0.08      243  |   -0.16 1688 |   +0.24 1314 |   -7.52 2076 |  Sacred Heart
1518  Johanna Flores            =  +0.08      182  |   -0.16 1702 |   +0.24 1301 |   -3.43 1757 |  Iona
1519  Kayte-Madison Bjornstad   =  +0.08      212  |   +0.69  964 |   -0.61 2226 |   -9.33 2205 |  Samford
1520  Amani Williams            =  +0.07       92  |   +0.00 1536 |   +0.07 1512 |   -6.74 2011 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Mary Amoateng             =  +0.07      413  |   -0.10 1644 |   +0.18 1390 |   +3.38 1208 |  George Mason
1522  Holland Harris            =  +0.07      135  |   -0.43 1965 |   +0.50 1065 |  +10.89  681 |  Clemson
1523  Jenna Villa               =  +0.07      287  |   +0.54 1072 |   -0.47 2083 |   +0.75 1429 |  Oregon St.
1524  Chelsy Singleton          =  +0.07      139  |   -0.34 1871 |   +0.41 1161 |   -6.06 1962 |  A&M-Corpus Christi
1525  Aleah Snead               =  +0.07      233  |   +0.18 1363 |   -0.11 1695 |   -5.20 1890 |  Saint Joseph's
1526  Kayla Cleaveland          =  +0.07      319  |   -0.33 1868 |   +0.40 1166 |   +1.11 1402 |  Ga. Southern
1527  Grace Nelson              =  +0.07      174  |   -0.13 1666 |   +0.19 1361 |   +9.51  759 |  Illinois St.
1528  Alanna Benoit             =  +0.07      159  |   -0.39 1932 |   +0.46 1108 |   -5.88 1947 |  Quinnipiac
1529  Kennedy Lee               =  +0.07      192  |   -0.61 2135 |   +0.68  898 |   +2.08 1321 |  San Diego St.
1530  Kya Smith                 =  +0.07      297  |   -0.22 1753 |   +0.29 1263 |   +1.64 1357 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Morgan Sieper             =  +0.07      255  |   +0.31 1252 |   -0.24 1854 |   -5.45 1911 |  Tennessee Tech
1532  Madison Roman             =  +0.07      305  |   +0.04 1496 |   +0.03 1550 |   +3.26 1216 |  UAlbany
1533  Chloe Vasquez             =  +0.06      348  |   -0.09 1624 |   +0.15 1429 |   -0.04 1509 |  Iona
1534  Jordan Barnes             =  +0.06      104  |   +0.44 1155 |   -0.38 2007 |   -1.06 1587 |  Rider
1535  Lamiracle Lebon           =  +0.05      152  |   -0.25 1773 |   +0.30 1258 |   -6.35 1984 |  Pacific
1536  Janae Kent                =  +0.05      313  |   +0.29 1272 |   -0.23 1848 |   +5.06 1066 |  Texas A&M
1537  Sahnya Jah                =  +0.05      178  |   -0.46 1991 |   +0.51 1051 |   +2.66 1265 |  Cincinnati
1538  Madison Lepley            =  +0.05      136  |   -0.32 1858 |   +0.38 1191 |   -3.46 1760 |  Purdue Fort Wayne
1539  Jordan Thomas             =  +0.05      133  |   +0.04 1487 |   +0.01 1580 |  +10.29  710 |  Georgia
1540  Aubrie Kierscht           =  +0.05      174  |   -0.39 1925 |   +0.44 1131 |   +2.21 1305 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Kylee Hunt                =  +0.05      253  |   -1.06 2487 |   +1.11  579 |   -4.28 1828 |  ULM
1542  Brynn Smith               =  +0.05      114  |   -0.29 1811 |   +0.33 1229 |   +9.48  761 |  Portland
1543  Taliah Lee                =  +0.05      177  |   +0.60 1036 |   -0.56 2171 |   -9.76 2236 |  Lipscomb
1544  Mallory Heise             =  +0.05       82  |   -1.45 2762 |   +1.49  380 |   +0.61 1447 |  St. Bonaventure
1545  Jorynn Ross               =  +0.04      123  |   +0.27 1283 |   -0.23 1845 |  +11.50  654 |  Houston
1546  Carletta Bennett          =  +0.04      316  |   +0.40 1186 |   -0.35 1980 |   -1.18 1593 |  Binghamton
1547  Madison Eddings           =  +0.04      130  |   -0.20 1730 |   +0.24 1304 |   -8.50 2143 |  Jackson St.
1548  Cortney Howell            =  +0.04      132  |   -0.69 2206 |   +0.73  861 |   -3.36 1747 |  Manhattan
1549  Kyra Perkins              =  +0.04      196  |   +0.22 1326 |   -0.18 1773 |   +2.86 1249 |  Ga. Southern
1550  Miriam Diala              =  +0.04      108  |   +1.43  530 |   -1.39 2798 |   -1.86 1647 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Talasia Thomas            =  +0.04      165  |   -0.11 1655 |   +0.15 1420 |   -8.84 2169 |  Kansas City
1552  Savannah Scott            =  +0.04      104  |   +0.27 1288 |   -0.23 1846 |   +5.41 1033 |  Auburn
1553  Riana Callihan            =  +0.03       93  |   -0.15 1684 |   +0.18 1375 |   -8.37 2136 |  Troy
1554  Wilma Tuomi               =  +0.03      259  |   -0.20 1728 |   +0.23 1324 |   +0.74 1434 |  Iona
1555  Camiah Muldrow            =  +0.03       96  |   +0.64  996 |   -0.62 2229 |   -0.82 1567 |  App State
1556  Emma Hart                 =  +0.03      162  |   -0.67 2197 |   +0.70  884 |  -14.45 2515 |  Denver
1557  Anna Habra                =  +0.03      247  |   -0.78 2281 |   +0.81  792 |  -12.05 2375 |  Eastern Mich.
1558  Maeva GAUFFRENET          =  +0.03      157  |   -0.26 1786 |   +0.28 1267 |   +1.49 1369 |  Idaho St.
1559  Monajah Ford              =  +0.02      339  |   -1.12 2531 |   +1.15  560 |   -5.62 1921 |  South Carolina St.
1560  Reagan Jackson            =  +0.02      195  |   -0.46 1988 |   +0.48 1094 |   +4.86 1081 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Da'Brya Clark             =  +0.01      196  |   -0.23 1758 |   +0.24 1310 |   -1.34 1601 |  Charlotte
1562  Oralye Kiefer             =  +0.01      212  |   +0.22 1333 |   -0.20 1811 |   -6.07 1963 |  Sacred Heart
1563  Mya Moore                 =  +0.01      123  |   -0.67 2189 |   +0.68  897 |   +3.38 1207 |  Xavier
1564  Janyah Bohanon            =  +0.01      310  |   +0.57 1056 |   -0.56 2175 |  -12.72 2419 |  Eastern Ill.
1565  Jaety Mandaquit           =  +0.01      153  |   -0.24 1768 |   +0.25 1299 |   +3.70 1183 |  Sacramento St.
1566  Sophia Mindermann         =  +0.00      225  |   -0.29 1820 |   +0.30 1261 |   -6.98 2031 |  Pacific
1567  Maayan Cohen              =  -0.01      200  |   +0.20 1346 |   -0.20 1813 |   +5.05 1067 |  Middle Tenn.
1568  Gianna Angiolet           =  -0.01      198  |   +0.07 1466 |   -0.08 1667 |   -9.71 2233 |  UTRGV
1569  Taja Bennett              =  -0.01      108  |   +0.03 1505 |   -0.04 1624 |   -2.33 1681 |  SFA
1570  Frances Ulysse            =  -0.01      205  |   +1.24  620 |   -1.25 2727 |   -1.75 1636 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Joy Madison-Key           =  -0.01      236  |   -0.16 1701 |   +0.15 1427 |   +8.58  813 |  Louisiana Tech
1572  Olivia McGhee             =  -0.02      160  |   -0.37 1914 |   +0.36 1210 |   +6.30  969 |  Virginia
1573  Aliyah Green              =  -0.02      137  |   -0.50 2042 |   +0.49 1085 |  -10.03 2253 |  North Dakota
1574  Neso Anisiobi             =  -0.02      205  |   +0.30 1260 |   -0.32 1936 |   -8.97 2179 |  Little Rock
1575  Sydney White              =  -0.02      228  |   -0.14 1677 |   +0.11 1473 |   +2.62 1269 |  Weber St.
1576  Ivy Brown                 =  -0.02      213  |   -0.65 2170 |   +0.63  939 |   +7.20  903 |  Fresno St.
1577  Desireck Nieves           =  -0.03      273  |   -0.49 2033 |   +0.47 1105 |  -11.76 2356 |  Stetson
1578  Caia Rose                 =  -0.03      184  |   -0.30 1833 |   +0.27 1275 |  +10.94  677 |  Wisconsin
1579  Luna Ueda                 =  -0.03      276  |   -0.53 2064 |   +0.50 1074 |   +0.27 1485 |  Eastern Ky.
1580  Ciniya Moore              =  -0.03      249  |   +0.78  908 |   -0.81 2388 |   +3.53 1198 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Teagan Erickson           =  -0.04       96  |   +0.36 1209 |   -0.40 2022 |   -5.84 1942 |  Montana St.
1582  Idaysia Mercer            =  -0.04      139  |   -0.13 1669 |   +0.09 1495 |   -3.66 1774 |  Longwood
1583  Antil Snoddy              =  -0.04      127  |   -0.28 1807 |   +0.24 1311 |   +4.78 1092 |  Missouri St.
1584  Lucia Sotelo Miguez       =  -0.04       87  |   -0.63 2153 |   +0.59  989 |   +0.61 1448 |  VCU
1585  Zoe Shanahan              =  -0.05      112  |   -0.15 1682 |   +0.10 1482 |   +0.54 1457 |  Pepperdine
1586  Sarah Miller              =  -0.05      167  |   -0.76 2264 |   +0.71  873 |   +2.79 1254 |  UC Irvine
1587  KaMyra Barber             =  -0.05      191  |   -0.00 1537 |   -0.05 1634 |   +2.69 1264 |  North Texas
1588  Abby Jegede               =  -0.05      191  |   -1.17 2571 |   +1.12  573 |   -2.47 1692 |  Col. of Charleston
1589  Cherish Haywood           =  -0.06      193  |   -0.58 2107 |   +0.52 1041 |   -1.61 1625 |  Radford
1590  Mary Carden               =  -0.06       92  |   -0.05 1582 |   -0.01 1596 |   +1.67 1353 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Madison Fitzgibbon        =  -0.06      279  |   +0.54 1081 |   -0.59 2207 |   -4.74 1863 |  Milwaukee
1592  Nyla McFadden             =  -0.06      190  |   -0.04 1572 |   -0.02 1610 |   +7.26  899 |  UCF
1593  Maria Messling            =  -0.06      188  |   +0.14 1400 |   -0.20 1800 |   -1.82 1642 |  Western Ill.
1594  Sarah Taub                =  -0.06       92  |   -0.81 2305 |   +0.75  848 |  -10.10 2257 |  McNeese
1595  Helen Holley              =  -0.07      166  |   -0.06 1601 |   -0.00 1591 |   -7.41 2066 |  Ball St.
1596  Beautiful Waheed          =  -0.07      209  |   -0.73 2237 |   +0.66  919 |   +7.95  847 |  Arkansas
1597  Ave Odegard               =  -0.07      142  |   +0.32 1241 |   -0.40 2020 |  -10.23 2264 |  Saint Mary's (CA)
1598  Gabby Reynolds            =  -0.07      298  |   +0.38 1198 |   -0.46 2071 |   +3.24 1221 |  George Washington
1599  Laura Hauge               =  -0.07      175  |   -0.22 1745 |   +0.14 1437 |   +0.96 1414 |  St. Thomas (MN)
1600  Zuri Ransom               =  -0.08      179  |   -0.84 2329 |   +0.76  829 |   -2.13 1668 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Toni Smith                =  -0.08       95  |   +0.61 1029 |   -0.69 2285 |   -5.94 1951 |  American
1602  Kirstine Munk             =  -0.08      195  |   -0.51 2046 |   +0.43 1140 |  -12.51 2408 |  Portland St.
1603  Colleena Bryant           =  -0.08      145  |   +1.48  513 |   -1.56 2880 |   -1.65 1630 |  Detroit Mercy
1604  Isabel Joao               =  -0.08      251  |   -0.76 2262 |   +0.68  903 |   +0.61 1449 |  UTEP
1605  N'na Konate               =  -0.09      148  |   -0.06 1593 |   -0.03 1614 |   +3.18 1227 |  George Washington
1606  Mia Hammonds              =  -0.09      239  |   -0.43 1970 |   +0.35 1216 |   -4.99 1876 |  UTSA
1607  Jacklynn Hosier           =  -0.09      263  |   +1.27  604 |   -1.36 2783 |   -0.15 1517 |  Vermont
1608  Anja Ekstrom              =  -0.09      162  |   +1.02  745 |   -1.11 2630 |   -9.12 2192 |  McNeese
1609  Kyndall Hunter            =  -0.09      342  |   +0.63 1009 |   -0.72 2322 |   +5.26 1050 |  Purdue
1610  Kiaya Davis               =  -0.09      139  |   +0.61 1025 |   -0.71 2304 |   -7.73 2086 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Damara Allen              =  -0.10      199  |   -0.48 2019 |   +0.39 1180 |   -4.27 1827 |  UTSA
1612  Sophie Lentfer            =  -0.10      200  |   -0.83 2314 |   +0.73  860 |   -0.56 1542 |  UC Davis
1613  Layla Gold                =  -0.10      195  |   -0.44 1975 |   +0.34 1223 |   -8.80 2166 |  Oakland
1614  Yahmani McKayle           =  -0.10      311  |   -0.17 1708 |   +0.07 1516 |   -2.83 1713 |  Massachusetts
1615  Cambree Blackham          =  -0.10      297  |   -0.97 2424 |   +0.86  750 |   -3.69 1777 |  Utah Valley
1616  Winner Bartholomew        =  -0.10      199  |   +0.55 1069 |   -0.66 2259 |   +3.21 1222 |  Georgetown
1617  Yirsy Quéliz              =  -0.10      271  |   -0.68 2200 |   +0.58  998 |   -0.77 1561 |  Northeastern
1618  Francesca Schiro          =  -0.10      363  |   +0.13 1414 |   -0.23 1847 |   +0.20 1488 |  Siena
1619  Hanna Medina Kajevic      =  -0.11      129  |   -1.35 2699 |   +1.25  491 |   +2.48 1278 |  Cleveland St.
1620  Kamryn Mafua              =  -0.12       87  |   +0.60 1040 |   -0.71 2312 |   +5.49 1026 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Paula Lopez               =  -0.12      392  |   +0.13 1415 |   -0.24 1855 |   -0.66 1549 |  Detroit Mercy
1622  Silvia Gonzalez           =  -0.12      240  |   +0.86  852 |   -0.98 2533 |   +1.62 1362 |  Cleveland St.
1623  Carol Silva               =  -0.12      225  |   -0.03 1570 |   -0.09 1675 |   +1.89 1335 |  Bowling Green
1624  Alena Fusetti             =  -0.12      200  |   -0.18 1714 |   +0.06 1532 |   -2.94 1719 |  Mercyhurst
1625  Naia Tanuvasa             =  -0.12      211  |   -0.35 1887 |   +0.23 1320 |   -1.86 1646 |  Utah Valley
1626  Brooke Nichelson          =  -0.13      133  |   -0.07 1605 |   -0.06 1646 |   +0.37 1475 |  Eastern Ky.
1627  Angel Jones               =  -0.13      279  |   -1.52 2800 |   +1.40  416 |   -2.19 1671 |  Hofstra
1628  Elizabeth Gentry          =  -0.13      259  |   -1.68 2870 |   +1.55  351 |   -2.28 1677 |  Utah Valley
1629  Lily Graves               =  -0.13      129  |   -0.83 2315 |   +0.70  887 |  -11.79 2359 |  Southern Ind.
1630  Aicha Bah                 =  -0.13      219  |   -0.00 1538 |   -0.13 1722 |   -6.76 2015 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Josie Gilvin              =  -0.13      226  |   -0.22 1751 |   +0.09 1494 |   -0.78 1563 |  Western Ky.
1632  Aliya McIver              =  -0.13      269  |   -0.72 2236 |   +0.59  981 |   -3.50 1764 |  Rider
1633  Elizabeth Lavoie          =  -0.13      136  |   -0.16 1690 |   +0.03 1555 |   +3.18 1228 |  New Hampshire
1634  Miya Giles-Jones          =  -0.13      156  |   -0.01 1543 |   -0.12 1720 |  -10.03 2252 |  Florida A&M
1635  Hope Counts               =  -0.13      185  |   +0.23 1321 |   -0.36 1985 |  -10.84 2299 |  Lipscomb
1636  Valencia Fontenelle-Posso =  -0.13      251  |   -0.27 1800 |   +0.14 1441 |  -13.57 2467 |  McNeese
1637  Saniya Jackson            =  -0.13      216  |   +1.20  644 |   -1.33 2772 |  -11.40 2332 |  Troy
1638  Sidney Quinn              =  -0.13       85  |   -0.41 1948 |   +0.27 1273 |   -4.25 1826 |  Navy
1639  Morgan Borgstadt          =  -0.13      228  |   -1.86 2950 |   +1.72  289 |   -6.11 1967 |  UIW
1640  Quinn Boettinger          =  -0.13      174  |   -0.02 1559 |   -0.11 1697 |   -4.58 1848 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kaylee Yarbrough          =  -0.14      220  |   -0.37 1909 |   +0.24 1315 |  -10.23 2263 |  Samford
1642  Mar'Cyah Willis           =  -0.14       89  |   +0.08 1457 |   -0.21 1820 |  -10.50 2279 |  Sam Houston
1643  Myriam Traore             =  -0.14      238  |   -0.49 2026 |   +0.35 1213 |   -0.23 1522 |  Robert Morris
1644  Destiny Lewis             =  -0.14       87  |   -0.94 2399 |   +0.79  807 |  -19.22 2736 |  Grambling
1645  Kennedy Hall              =  -0.14       98  |   -0.33 1864 |   +0.19 1371 |   -7.12 2040 |  Hampton
1646  Ella Brow                 =  -0.14       84  |   +0.15 1387 |   -0.29 1909 |  +17.25  437 |  Baylor
1647  Chikae Desdunes           =  -0.14      152  |   -1.12 2533 |   +0.98  663 |  +10.02  724 |  Rutgers
1648  Nevaeh Caffey             =  -0.15      388  |   +1.12  681 |   -1.27 2737 |   +4.31 1129 |  Missouri
1649  Jorah Eppley              =  -0.15      245  |   +0.16 1384 |   -0.31 1920 |  -11.84 2361 |  Stetson
1650  Shelcie LeBlanc           =  -0.15      139  |   -0.18 1712 |   +0.03 1552 |   +0.06 1502 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Fatima Ibrahim            =  -0.15      137  |   +0.31 1247 |   -0.46 2078 |   +4.79 1091 |  Dayton
1652  Shariah Gailes            =  -0.15      190  |   +1.10  690 |   -1.26 2730 |   -5.25 1899 |  Canisius
1653  Brenna Burk               =  -0.15      251  |   -0.54 2068 |   +0.38 1183 |   -9.44 2213 |  Little Rock
1654  Felicia Jacobs            =  -0.15      182  |   -1.43 2746 |   +1.28  476 |   -2.41 1689 |  Hofstra
1655  Precious Omoshola         =  -0.15      184  |   +0.02 1514 |   -0.17 1760 |   +2.96 1243 |  Fordham
1656  Kayla Washington          =  -0.15      107  |   +0.84  860 |   -1.00 2546 |   -6.98 2030 |  Longwood
1657  Katlin Kangur             =  -0.15       93  |   +0.42 1174 |   -0.57 2188 |   +5.60 1016 |  Idaho
1658  Kobi Barnes               =  -0.16      194  |   +1.08  707 |   -1.24 2714 |   +2.47 1279 |  West Ga.
1659  Daria Shishkina           =  -0.16      293  |   -0.32 1849 |   +0.15 1417 |   +0.96 1415 |  UAlbany
1660  Nevaeh Scott              =  -0.16      244  |   -0.08 1619 |   -0.08 1673 |   -3.89 1798 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Mylea Monahan             =  -0.17      280  |   -0.97 2430 |   +0.81  794 |   -5.79 1937 |  Drake
1662  Myah Hazelton             =  -0.17      145  |   -1.06 2485 |   +0.89  727 |  +11.47  655 |  Rice
1663  Leah West                 =  -0.17       84  |   +0.78  905 |   -0.95 2500 |  -11.02 2306 |  Belmont
1664  Anja Djukic               =  -0.17      204  |   -0.49 2020 |   +0.32 1242 |   -2.51 1694 |  Coastal Carolina
1665  Anna Bassett              =  -0.17      175  |   -0.36 1902 |   +0.19 1360 |   -0.78 1562 |  UC Davis
1666  Celena Grant              =  -0.17      174  |   +0.38 1197 |   -0.56 2170 |   -5.38 1907 |  Canisius
1667  Emma Zuniga               =  -0.17      232  |   +0.89  833 |   -1.06 2595 |  -11.89 2365 |  Portland St.
1668  Mary Copple               =  -0.17       98  |   -1.22 2613 |   +1.05  620 |   -5.00 1877 |  Canisius
1669  Crystal Hardy             =  -0.17      112  |   -0.96 2417 |   +0.78  814 |   -7.81 2092 |  N.C. A&T
1670  Karma Wynn                =  -0.17      181  |   -0.36 1900 |   +0.18 1378 |  -12.19 2388 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Payton Montgomery         =  -0.17       85  |   -0.19 1723 |   +0.01 1567 |   -3.88 1792 |  Pacific
1672  Inés Sotelo Míguez        =  -0.18      353  |   -0.26 1794 |   +0.09 1497 |   -5.08 1882 |  Stanford
1673  Angelina Nice             =  -0.18      249  |   -0.88 2359 |   +0.70  879 |   -4.01 1806 |  Radford
1674  Madyson Elliott           =  -0.18      148  |   -0.07 1607 |   -0.11 1699 |   -7.59 2080 |  Kennesaw St.
1675  Sienna Papanastasiou-Thom =  -0.19      239  |   +1.25  613 |   -1.44 2822 |   -0.69 1553 |  Vermont
1676  Nia Chima                 =  -0.19      240  |   -0.78 2275 |   +0.59  988 |   +3.07 1235 |  UMass Lowell
1677  Kat Righeimer             =  -0.19      145  |   +2.22  246 |   -2.41 3101 |   +0.43 1466 |  Northwestern
1678  Skylie Barker             =  -0.19       83  |   +0.77  917 |   -0.96 2514 |   -3.43 1756 |  Idaho St.
1679  Kimora Jenkins            =  -0.19      105  |   +0.14 1398 |   -0.34 1956 |   -2.91 1716 |  Mercer
1680  Markayla Holland          =  -0.20      307  |   -0.80 2295 |   +0.60  975 |   +0.63 1445 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Carla Viegas              =  -0.20      316  |   +0.62 1019 |   -0.82 2395 |   +4.18 1140 |  Duquesne
1682  Georgi Buzzetti           =  -0.20      101  |   -0.01 1550 |   -0.18 1785 |   -3.99 1804 |  North Florida
1683  Deja Evans                =  -0.20      241  |   +0.08 1455 |   -0.28 1902 |   -5.86 1946 |  Saint Joseph's
1684  Marya Hudgins             =  -0.20      114  |   -0.30 1829 |   +0.10 1489 |  +12.56  611 |  West Virginia
1685  Samantha Serrano          =  -0.20      145  |   -0.64 2159 |   +0.43 1134 |   -7.81 2093 |  East Texas A&M
1686  Haven Joseph              =  -0.21      156  |   -0.71 2228 |   +0.50 1061 |  -16.48 2625 |  Oral Roberts
1687  Caitlin Frost             =  -0.21      191  |   -0.08 1623 |   -0.13 1723 |   +1.86 1336 |  Stony Brook
1688  Kyraha Parnell            =  -0.21      125  |   +0.15 1388 |   -0.36 1990 |   +7.06  912 |  Furman
1689  Amber Scalia              =  -0.22      187  |   -0.68 2205 |   +0.47 1100 |   +9.77  745 |  Miami (OH)
1690  Jordyn Dyer               =  -0.22      226  |   -0.50 2036 |   +0.28 1270 |   -7.46 2071 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Lanelle Wright            =  -0.22      188  |   -0.02 1558 |   -0.20 1798 |   +1.05 1408 |  Grand Canyon
1692  Sarah Deng                =  -0.22      211  |   -1.16 2567 |   +0.94  689 |   +1.28 1387 |  LMU (CA)
1693  Charia Smith              =  -0.22      327  |   +0.81  881 |   -1.03 2578 |   +0.16 1495 |  Bradley
1694  Tiani Ellison             =  -0.22      141  |   -0.16 1703 |   -0.06 1644 |   -5.49 1914 |  Central Ark.
1695  Gracie Gallegos           =  -0.22      262  |   -0.55 2075 |   +0.32 1237 |   +3.10 1232 |  UC Irvine
1696  Norah Clark               =  -0.22      287  |   -0.54 2071 |   +0.32 1243 |  -10.47 2275 |  Wyoming
1697  ZaRihanna Rudolph         =  -0.23      184  |   +0.50 1114 |   -0.72 2321 |   -4.80 1866 |  Jacksonville
1698  Elizabeth Johnson         =  -0.23      160  |   -0.76 2267 |   +0.54 1029 |  -13.66 2472 |  CSU Bakersfield
1699  Crislyn Rose              =  -0.23      362  |   +0.88  838 |   -1.11 2627 |   -5.64 1925 |  Arkansas St.
1700  Maria Serrano             =  -0.23      149  |   -0.70 2216 |   +0.47 1098 |  -13.93 2484 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Klarissa Goode            =  -0.23      135  |   +0.75  925 |   -0.99 2538 |   -3.35 1745 |  Binghamton
1702  Na'Kayjah Holman          =  -0.23       84  |   -0.01 1544 |   -0.23 1838 |   -5.72 1934 |  UT Martin
1703  Tamar Bargal              =  -0.24      105  |   -0.32 1857 |   +0.08 1500 |   -5.27 1901 |  San Jose St.
1704  Savannah White            =  -0.24      265  |   -0.12 1656 |   -0.12 1718 |  -13.06 2437 |  Penn St.
1705  Emily Bratton             =  -0.24      214  |   +0.47 1132 |   -0.71 2306 |   -0.26 1524 |  Marshall
1706  Maya Thompson             =  -0.24      133  |   +1.79  390 |   -2.03 3023 |   -6.27 1978 |  New Mexico
1707  Peyton White              =  -0.24       99  |   -0.69 2214 |   +0.45 1118 |   -5.50 1915 |  Towson
1708  Caroline Lyles            =  -0.25      185  |   -0.86 2337 |   +0.61  955 |   -9.77 2238 |  Tarleton St.
1709  Chloe Oliver              =  -0.25      281  |   +0.52 1100 |   -0.77 2363 |   -0.03 1508 |  Cleveland St.
1710  Eanae Dagons              =  -0.25      240  |   -0.87 2351 |   +0.62  944 |   +0.78 1426 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Keelie O'Hollaren         =  -0.25      326  |   -0.06 1598 |   -0.18 1784 |   +1.65 1356 |  Air Force
1712  Destini Craig             =  -0.25      279  |   +0.97  771 |   -1.22 2707 |   -3.77 1782 |  IU Indy
1713  Emma Deste                =  -0.25      113  |   -0.78 2279 |   +0.53 1035 |  -15.25 2566 |  North Ala.
1714  Alana Rouser              =  -0.26      150  |   -0.02 1554 |   -0.24 1850 |   -3.17 1732 |  Charlotte
1715  Rita Nazario              =  -0.26      197  |   +0.00 1532 |   -0.26 1877 |   -5.07 1881 |  CSUN
1716  Kenleigh Woods            =  -0.26      276  |   -0.66 2182 |   +0.41 1164 |   -0.73 1559 |  Eastern Ky.
1717  Jocelyn Tate              =  -0.26      180  |   -0.63 2155 |   +0.38 1189 |  -25.53 2966 |  Southern U.
1718  Kiarra McElrath           =  -0.26      243  |   -1.61 2844 |   +1.35  443 |   -6.66 2005 |  Hampton
1719  Tina Njike                =  -0.26      262  |   -0.45 1980 |   +0.19 1373 |   +2.37 1292 |  Penn
1720  Norah Gessert             =  -0.26      183  |   -0.48 2008 |   +0.21 1337 |   +0.10 1500 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Paris Lauro               =  -0.26      131  |   +0.53 1091 |   -0.79 2377 |   +1.22 1391 |  Weber St.
1722  Maya Woodson              =  -0.27      159  |   -0.76 2265 |   +0.50 1075 |   -7.59 2079 |  Hampton
1723  Olivia Fleming            =  -0.27      271  |   -0.54 2074 |   +0.28 1272 |   -5.70 1933 |  Lehigh
1724  Alexis Eberz              =  -0.27      211  |   +0.81  880 |   -1.08 2613 |   -1.72 1635 |  Villanova
1725  Eva Wilkerson             =  -0.27      202  |   -1.27 2652 |   +1.00  650 |   -4.54 1846 |  Towson
1726  Alayna Kraus              =  -0.27      188  |   -0.05 1590 |   -0.22 1831 |   +0.91 1417 |  San Diego St.
1727  Peyton Jones              =  -0.27      231  |   +0.07 1460 |   -0.35 1972 |   +8.17  835 |  Utah
1728  Clearia Peterson          =  -0.27      131  |   -1.07 2495 |   +0.80  802 |   +5.25 1051 |  Austin Peay
1729  Alaina Dadzie             =  -0.27      106  |   +1.00  757 |   -1.27 2738 |   -0.36 1532 |  Bucknell
1730  Ariana Williams           =  -0.28       95  |   -0.05 1585 |   -0.23 1843 |   -7.96 2108 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Maiesha Washington        =  -0.28      205  |   -1.19 2589 |   +0.92  706 |   +0.58 1452 |  Missouri St.
1732  Kearra Jones              =  -0.28      188  |   -0.24 1765 |   -0.04 1625 |   -1.42 1609 |  Howard
1733  Audrey Annee              =  -0.28      108  |   -0.47 2001 |   +0.19 1362 |   +0.69 1439 |  Army West Point
1734  Braxcynn Baker            =  -0.28      284  |   -0.74 2250 |   +0.47 1099 |   +3.66 1193 |  Southern Ill.
1735  Ella Wickstrom            =  -0.28      225  |   +0.05 1479 |   -0.33 1945 |   -6.21 1972 |  Buffalo
1736  Celaine Ricco             =  -0.28      115  |   -0.78 2282 |   +0.50 1063 |  +11.11  669 |  Syracuse
1737  Blayke Brackens           =  -0.28      114  |   -0.47 2004 |   +0.19 1367 |   -7.02 2033 |  East Texas A&M
1738  Isobel Bunyan             =  -0.28      100  |   -0.83 2324 |   +0.55 1017 |   -5.91 1949 |  Montana St.
1739  JaKayla Thompson          =  -0.28      173  |   -1.45 2765 |   +1.17  547 |   -6.00 1956 |  Liberty
1740  Emerie Bohanon            =  -0.28       96  |   -0.03 1561 |   -0.26 1872 |   -2.26 1675 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Janna Vogelaar            =  -0.28      245  |   -0.07 1602 |   -0.22 1830 |   -3.91 1800 |  Col. of Charleston
1742  Sydney-James Desroches    =  -0.28      215  |   -0.90 2372 |   +0.61  954 |   -0.20 1519 |  ETSU
1743  Faith Carson              =  -0.29       84  |   -0.05 1587 |   -0.24 1852 |   -1.58 1621 |  UT Arlington
1744  Emani Bennett             =  -0.29      375  |   +1.18  654 |   -1.47 2837 |  -11.30 2327 |  Kansas City
1745  Mia Mancini               =  -0.29      302  |   -0.29 1816 |   -0.00 1589 |   +3.84 1173 |  Bryant
1746  Eva Bradshaw              =  -0.29       94  |   +0.20 1348 |   -0.49 2108 |   -6.00 1955 |  Stetson
1747  Hayden Hearst             =  -0.29      100  |   +0.52 1104 |   -0.81 2390 |  +13.59  572 |  Texas St.
1748  Alexis Hess               =  -0.30      163  |   -0.86 2341 |   +0.56 1012 |   +3.54 1197 |  Sacramento St.
1749  Mya Wardle                =  -0.30      383  |   -1.08 2498 |   +0.78  817 |   -1.26 1597 |  Bradley
1750  Emilia Coleman            =  -0.30      232  |   -0.64 2158 |   +0.34 1228 |   -7.82 2096 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Princess Moody            =  -0.30      349  |   -1.84 2944 |   +1.54  355 |   -5.04 1879 |  Providence
1752  Madilyn Dogs              =  -0.30      236  |   -1.14 2544 |   +0.84  771 |   +2.22 1304 |  NJIT
1753  E'Zaria Adams             =  -0.31      185  |   +1.61  449 |   -1.92 3003 |   -5.03 1878 |  IU Indy
1754  Paige Engels              =  -0.31      156  |   -0.19 1722 |   -0.12 1712 |   -6.22 1973 |  Cornell
1755  Lili Harrison             =  -0.31      117  |   -1.12 2532 |   +0.81  791 |   -3.03 1725 |  Wichita St.
1756  Mia Galbraith             =  -0.31      181  |   +0.00 1533 |   -0.31 1931 |   -9.13 2193 |  Northern Colo.
1757  Jayla McClinton           =  -0.31      174  |   +0.60 1042 |   -0.91 2467 |   -8.27 2131 |  SIUE
1758  Sam Wills                 =  -0.31      110  |   +0.05 1483 |   -0.36 1986 |   -4.68 1857 |  Harvard
1759  Carolina Williams         =  -0.31      248  |   -0.49 2029 |   +0.18 1384 |   +4.03 1154 |  New Hampshire
1760  Halle Dolliver            =  -0.31      296  |   +0.73  941 |   -1.04 2581 |   -7.32 2061 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Madison Hurta             =  -0.32       87  |   +1.02  748 |   -1.33 2770 |  -10.55 2284 |  Houston Christian
1762  Kendall Barnes            =  -0.32      110  |   -0.30 1834 |   -0.01 1598 |   -5.49 1913 |  Milwaukee
1763  Gabby Wilke               =  -0.32      158  |   -0.57 2096 |   +0.25 1294 |   -7.31 2060 |  Loyola Chicago
1764  Quinn Eubank              =  -0.32      289  |   -0.28 1804 |   -0.04 1630 |   -9.53 2222 |  Belmont
1765  Olivia Shaughnessy        =  -0.32      143  |   -1.71 2884 |   +1.39  422 |   -0.58 1543 |  Loyola Maryland
1766  Makayla Johnson           =  -0.32      249  |   -1.20 2596 |   +0.88  738 |   +1.29 1385 |  George Mason
1767  Sofia Vitucci             =  -0.32      252  |   +1.10  700 |   -1.42 2814 |   -4.54 1845 |  Canisius
1768  Mary Gibbons              =  -0.33      243  |   -0.58 2108 |   +0.25 1290 |   -5.86 1945 |  Navy
1769  Malia Tharpe              =  -0.33      159  |   +0.81  886 |   -1.14 2651 |   -0.43 1537 |  FIU
1770  Izzy Adams                =  -0.33      257  |   -0.35 1891 |   +0.02 1556 |   +3.93 1165 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Kendal Brueggen           =  -0.33      176  |   -0.31 1847 |   -0.02 1601 |   +1.73 1348 |  Missouri St.
1772  Johlana Tatum             =  -0.33      143  |   -0.94 2404 |   +0.61  959 |  -13.14 2445 |  Grambling
1773  Rezia Castillo            =  -0.33      232  |   -0.32 1853 |   -0.01 1599 |   -4.52 1842 |  East Texas A&M
1774  Trinity Massenberg        =  -0.34      190  |   +0.00 1530 |   -0.34 1963 |   +0.05 1503 |  George Mason
1775  Aidan Langley             =  -0.34      201  |   -0.27 1797 |   -0.07 1656 |   -1.49 1616 |  Loyola Maryland
1776  Arynn Finley              =  -0.34      188  |   -1.53 2807 |   +1.19  527 |   -1.92 1652 |  Arizona
1777  Lorena Awou               =  -0.34      116  |   +0.09 1453 |   -0.42 2046 |  +21.73  309 |  Baylor
1778  Addison Rhodes            =  -0.34      176  |   -0.53 2066 |   +0.19 1364 |   +2.44 1285 |  Fairfield
1779  Kimora Hughes             =  -0.34      175  |   -1.58 2834 |   +1.24  499 |   -7.92 2103 |  Troy
1780  Tegan Young               =  -0.35      122  |   -0.09 1625 |   -0.26 1879 |   -3.63 1772 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Sydney Mobley             =  -0.35      150  |   -0.11 1652 |   -0.24 1851 |  +13.21  582 |  Ohio St.
1782  Rosa Smith                =  -0.35      176  |   -0.87 2357 |   +0.53 1036 |   +0.68 1441 |  UC San Diego
1783  Grace Carstensen          =  -0.35      122  |   -1.23 2619 |   +0.87  746 |   -8.03 2115 |  Fla. Atlantic
1784  Claudia Xaudaro           =  -0.36       87  |   +0.37 1205 |   -0.73 2325 |   -1.40 1605 |  Monmouth
1785  Aliyah Duval              =  -0.36      160  |   -0.01 1542 |   -0.35 1975 |  -16.45 2622 |  Oral Roberts
1786  Amiyah Buchanan           =  -0.36      160  |   +0.28 1280 |   -0.63 2245 |  -14.29 2496 |  Southern Ind.
1787  Alyvia McCorkle           =  -0.36      248  |   +0.61 1026 |   -0.97 2527 |   +8.41  820 |  Houston
1788  Shanaii Gamble            =  -0.36      248  |   -0.48 2017 |   +0.12 1454 |  -16.16 2608 |  Coppin St.
1789  Cristina Osazuwa          =  -0.36      168  |   -0.30 1824 |   -0.06 1651 |   +6.99  918 |  Kansas St.
1790  Aniyah Ruddock            =  -0.36      194  |   +0.09 1445 |   -0.45 2067 |   -6.97 2026 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Khloe Lemon               =  -0.36      194  |   -0.50 2037 |   +0.14 1444 |   +4.93 1076 |  High Point
1792  Lydia Cajuste             =  -0.37      160  |   -0.16 1691 |   -0.21 1825 |   -7.29 2059 |  SFA
1793  Jing Xuan Zheng           =  -0.37      310  |   -0.80 2302 |   +0.43 1137 |  -11.16 2315 |  Tennessee St.
1794  Keyarah Rainey            =  -0.37       88  |   +0.62 1021 |   -0.99 2544 |   -3.68 1775 |  Towson
1795  Charlotte Tuhy            =  -0.38      117  |   +0.12 1421 |   -0.50 2111 |   -5.65 1927 |  Stanford
1796  Malvina Haziri            =  -0.38      152  |   +0.25 1304 |   -0.63 2238 |   -9.16 2197 |  Washington St.
1797  Doyinsola Modesayor Lijir =  -0.38      219  |   +1.75  402 |   -2.12 3049 |   +3.35 1211 |  DePaul
1798  Katelyn Field             =  -0.38       90  |   +0.20 1341 |   -0.58 2198 |   +2.20 1308 |  Oregon St.
1799  Sophia Loden              =  -0.39      194  |   +0.23 1319 |   -0.62 2228 |  -15.29 2567 |  Southern Ind.
1800  Audreonia Benson          =  -0.39      180  |   -1.42 2741 |   +1.03  635 |   -7.63 2082 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Milagros Morell           =  -0.39      176  |   +0.35 1223 |   -0.74 2335 |   -7.06 2034 |  Oakland
1802  AISSATOU.KEITA            =  -0.39       87  |   -0.69 2211 |   +0.30 1259 |   +2.62 1270 |  New Mexico St.
1803  Aoibhe Gormley            =  -0.39      146  |   +0.09 1447 |   -0.48 2095 |   -4.20 1823 |  Boston U.
1804  Drew Jordon               =  -0.39      144  |   -1.40 2729 |   +1.00  648 |   -7.18 2045 |  New Mexico
1805  Denver Carlton            =  -0.39      174  |   -0.20 1733 |   -0.19 1793 |   +1.25 1389 |  William & Mary
1806  Stacy Chovino             =  -0.39      235  |   -0.47 2000 |   +0.08 1509 |   +4.10 1150 |  New Mexico St.
1807  Carla Ramirez             =  -0.40      339  |   -1.06 2489 |   +0.67  911 |   -6.83 2020 |  New Haven
1808  Yaiza Paredes Diaz        =  -0.40      138  |   -0.55 2081 |   +0.15 1419 |   +4.82 1085 |  Southern Ill.
1809  Logan Luebbers Palmer     =  -0.40      167  |   -0.03 1569 |   -0.36 1994 |   -5.07 1880 |  Radford
1810  Mikayla Johnson           =  -0.40      127  |   +0.17 1370 |   -0.57 2187 |   +9.14  780 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Emma Najjuma              =  -0.40      133  |   -0.34 1882 |   -0.05 1641 |   +1.15 1397 |  Santa Clara
1812  Mallory McQuietor         =  -0.40      222  |   -0.22 1747 |   -0.19 1787 |  -12.72 2420 |  Denver
1813  Emory Klatt               =  -0.40      218  |   +0.72  944 |   -1.13 2643 |  -11.49 2344 |  Kent St.
1814  Destinee Salgado          =  -0.41      119  |   +0.25 1299 |   -0.66 2258 |   -3.39 1753 |  Charlotte
1815  Erica Finney              =  -0.41      178  |   +1.03  743 |   -1.43 2819 |   +0.48 1463 |  LMU (CA)
1816  Aurelie Vanderstraeten    =  -0.41      151  |   -0.63 2154 |   +0.22 1328 |   -2.24 1673 |  Bowling Green
1817  Fernanda Ovalle           =  -0.41      271  |   -0.23 1759 |   -0.18 1782 |  -13.45 2463 |  Eastern Mich.
1818  Briana Rivera             =  -0.41      262  |   -0.61 2131 |   +0.19 1358 |  -10.36 2269 |  Samford
1819  Angela Carroll            =  -0.41      196  |   +0.06 1474 |   -0.47 2088 |   -6.66 2004 |  Arkansas St.
1820  Joi Williams              =  -0.41      316  |   +0.36 1217 |   -0.77 2365 |   -3.15 1731 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Kiara Croskey             =  -0.41      189  |   -1.56 2827 |   +1.15  557 |   +5.73 1006 |  Austin Peay
1822  Nina Horvath              =  -0.42      109  |   -0.82 2313 |   +0.41 1159 |   -4.70 1859 |  East Texas A&M
1823  D'Asia Thomas-Harris      =  -0.42      221  |   -0.23 1760 |   -0.19 1788 |   +8.78  804 |  Arkansas
1824  Jessie Joaquim            =  -0.42      251  |   -1.05 2478 |   +0.63  937 |   -9.60 2225 |  Akron
1825  Aisha Dabo                =  -0.42      133  |   -0.51 2050 |   +0.09 1493 |   -1.45 1612 |  Drexel
1826  Olivia Vick               =  -0.42      106  |   +1.17  659 |   -1.59 2896 |  -12.05 2374 |  Merrimack
1827  Karsen Marshall           =  -0.42      200  |   -0.89 2370 |   +0.47 1096 |   +0.40 1472 |  Indiana St.
1828  Claudia Fiel              =  -0.42      252  |   -0.81 2306 |   +0.39 1178 |   +1.39 1377 |  Iona
1829  Elizabeth Abiara          =  -0.42      172  |   +0.42 1169 |   -0.85 2419 |   +3.35 1212 |  Sacramento St.
1830  Morgan Matthews           =  -0.43      243  |   -0.62 2142 |   +0.19 1363 |   -1.48 1614 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Aniya Palmer              =  -0.43      127  |   -1.43 2748 |   +1.00  647 |   -9.45 2214 |  Alabama A&M
1832  Jaida Mcdonald            =  -0.43      137  |   -1.07 2491 |   +0.64  935 |   -8.27 2130 |  Old Dominion
1833  Bailey Barnhard           =  -0.44      309  |   -0.18 1717 |   -0.25 1866 |   +0.58 1453 |  San Diego St.
1834  Malaya Jones              =  -0.44      315  |   -1.14 2539 |   +0.70  882 |   -1.12 1590 |  Louisiana
1835  Amaya Williams            =  -0.44      128  |   +0.28 1278 |   -0.72 2313 |   +0.03 1504 |  UT Arlington
1836  Karis Finley              =  -0.44      159  |   -0.76 2259 |   +0.32 1240 |   -5.51 1916 |  Drake
1837  Carsyn Swaney             =  -0.44      170  |   -0.38 1923 |   -0.06 1643 |   -3.45 1758 |  Middle Tenn.
1838  Akilah Shelton            =  -0.44      203  |   -1.31 2673 |   +0.86  748 |   -0.29 1526 |  Bethune-Cookman
1839  Jada Kennedy              =  -0.45      117  |   +0.95  786 |   -1.40 2805 |   +6.17  978 |  Portland
1840  Camri Hobbs               =  -0.45      160  |   +0.41 1175 |   -0.86 2431 |   +5.43 1029 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kaleigh Thompson          =  -0.45      167  |   +0.25 1305 |   -0.69 2293 |   +7.49  882 |  Louisiana Tech
1842  Grace Foster              =  -0.45      220  |   -0.08 1620 |   -0.37 1997 |   +0.75 1431 |  Boise St.
1843  Liz Freihofer             =  -0.45      316  |   -0.66 2178 |   +0.21 1343 |   -0.66 1548 |  Eastern Ky.
1844  Mya Nicholson             =  -0.45      198  |   -0.94 2402 |   +0.49 1084 |  -15.56 2578 |  UNI
1845  Anika Hyland              =  -0.46      128  |   -0.63 2157 |   +0.18 1385 |   -9.84 2239 |  SFA
1846  Sanai Tyler               =  -0.46      115  |   -0.70 2217 |   +0.24 1308 |   +0.70 1438 |  Monmouth
1847  Caylee Simpson            =  -0.46      139  |   -1.07 2494 |   +0.61  961 |  -13.50 2466 |  Alabama St.
1848  Mackenzie Chatfield       =  -0.46      359  |   +0.49 1119 |   -0.95 2502 |   -7.13 2041 |  Washington St.
1849  Kodee Williams-Sefo       =  -0.47      148  |   -0.56 2092 |   +0.09 1491 |   +2.12 1318 |  Xavier
1850  Tyana Walker              =  -0.47      233  |   -0.22 1746 |   -0.25 1863 |   +1.28 1386 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Hildur Gunnsteinsdóttir   =  -0.47      230  |   -0.30 1828 |   -0.18 1766 |   -5.32 1904 |  Boston U.
1852  Addison Godby             =  -0.48      211  |   -1.44 2757 |   +0.96  676 |  -12.44 2403 |  Stetson
1853  Kiyoko Proctor            =  -0.48      311  |   -0.78 2285 |   +0.31 1255 |   -7.10 2037 |  SIUE
1854  Olivia Moore              =  -0.48      171  |   +0.40 1182 |   -0.88 2449 |  -16.86 2645 |  Northern Ariz.
1855  Chloe Escanillas          =  -0.48      189  |   +0.18 1360 |   -0.66 2268 |   -4.68 1858 |  Marist
1856  Abigail Holtman           =  -0.48      244  |   -0.56 2093 |   +0.08 1502 |   +1.18 1396 |  Mercer
1857  Elyse MacDonough          =  -0.48      268  |   -0.79 2286 |   +0.31 1254 |   +1.12 1400 |  St. Bonaventure
1858  Vanessa Sepulveda         =  -0.48      149  |   -0.65 2171 |   +0.17 1394 |   -6.97 2025 |  Old Dominion
1859  Julia Karpell             =  -0.48      147  |   +0.07 1464 |   -0.55 2169 |   -4.86 1870 |  Rider
1860  Maria Mejia               =  -0.48      101  |   -0.51 2045 |   +0.02 1559 |  -12.95 2430 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Lexi Carlsen              =  -0.48      193  |   +0.69  968 |   -1.17 2673 |   -8.22 2127 |  Drake
1862  Laura Silva               =  -0.48      228  |   -1.22 2612 |   +0.74  854 |   -5.68 1929 |  Winthrop
1863  Esther Kursite            =  -0.49      171  |   -0.65 2168 |   +0.16 1404 |   -8.65 2153 |  South Alabama
1864  Sophia LeGoullon          =  -0.49       84  |   -0.63 2150 |   +0.14 1436 |   -2.41 1688 |  William & Mary
1865  Nalyce Dudley             =  -0.49      253  |   -1.16 2566 |   +0.67  909 |   -9.04 2186 |  Sacred Heart
1866  Denver Anderson           =  -0.49      223  |   -1.26 2641 |   +0.76  827 |   -3.58 1768 |  Southern Utah
1867  Olivia Stephens           =  -0.49      118  |   -0.15 1681 |   -0.34 1969 |   -3.78 1784 |  Utah Valley
1868  Da’Nae Jefferson          =  -0.50       93  |   -0.40 1939 |   -0.10 1688 |   -9.07 2189 |  Northern Colo.
1869  Ofek Talker               =  -0.50      129  |   +0.17 1372 |   -0.67 2276 |   +5.64 1011 |  DePaul
1870  Vivian Onugha             =  -0.50      175  |   -0.62 2144 |   +0.12 1457 |   -7.11 2038 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Maeve McErlane            =  -0.50       97  |   -0.45 1977 |   -0.06 1642 |   +6.17  979 |  Colorado
1872  Abbie Boutilier           =  -0.50      204  |   -1.87 2955 |   +1.37  435 |  -14.75 2533 |  Eastern Ill.
1873  Amy Kurkowski             =  -0.50      235  |   -0.77 2271 |   +0.26 1282 |   -6.95 2023 |  North Ala.
1874  Jacei Denley              =  -0.50      227  |   -0.65 2172 |   +0.15 1423 |   -7.88 2101 |  Lamar University
1875  Deborah Orianegbena       =  -0.50      258  |   +0.62 1013 |   -1.13 2645 |   -9.06 2187 |  South Alabama
1876  Maya Chocano              =  -0.50      145  |   -0.67 2190 |   +0.17 1403 |   -6.98 2028 |  Arkansas St.
1877  Chanel Ndi                =  -0.51      107  |   -0.21 1737 |   -0.30 1915 |   -7.98 2110 |  Col. of Charleston
1878  Asa Wolfram               =  -0.51      147  |   -0.37 1905 |   -0.14 1735 |   +1.48 1370 |  Idaho St.
1879  Kirsten Lewis-Williams    =  -0.51      272  |   -0.36 1899 |   -0.16 1746 |   -1.00 1580 |  Eastern Ky.
1880  Alex Pirog                =  -0.51      158  |   -0.48 2013 |   -0.03 1617 |  -10.54 2283 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Elyse Mitchell            =  -0.52      168  |   -0.71 2225 |   +0.19 1366 |  -14.59 2523 |  CSU Bakersfield
1882  Indya Davis               =  -0.52      247  |   -1.03 2468 |   +0.51 1049 |  -19.32 2744 |  Central Mich.
1883  Charish Thompson          =  -0.52      190  |   -0.57 2098 |   +0.05 1534 |   -3.40 1754 |  Charlotte
1884  Dagny Slomack             =  -0.52      167  |   +0.01 1522 |   -0.53 2141 |   +6.81  931 |  UMBC
1885  Allyson Ferguson          =  -0.52      148  |   -1.16 2563 |   +0.64  932 |   -7.94 2106 |  Arkansas St.
1886  Tyja Beans                =  -0.52      125  |   +0.32 1245 |   -0.84 2414 |   -7.74 2088 |  Col. of Charleston
1887  Savannah McGowan          =  -0.52      107  |   -0.29 1819 |   -0.23 1842 |   -4.37 1832 |  St. Thomas (MN)
1888  Hannah Griffin            =  -0.52      280  |   +0.80  895 |   -1.32 2764 |   -6.71 2008 |  Holy Cross
1889  KK Brodie                 =  -0.52      207  |   -0.80 2303 |   +0.28 1269 |  -11.44 2337 |  Belmont
1890  Zeynep Ozel               =  -0.52      290  |   -0.45 1982 |   -0.07 1662 |   +1.69 1351 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Linda Amaning             =  -0.53      144  |   -0.56 2086 |   +0.03 1546 |   -6.11 1968 |  Central Ark.
1892  Amiyah Ferguson           =  -0.53      164  |   -1.85 2948 |   +1.32  454 |   +3.89 1168 |  Bethune-Cookman
1893  Jada Leonard              =  -0.53      142  |   -0.42 1952 |   -0.11 1705 |   -1.15 1592 |  Youngstown St.
1894  Jada Graves               =  -0.53      141  |   -1.30 2669 |   +0.77  819 |  -11.44 2336 |  Lamar University
1895  Elise Horne               =  -0.53       97  |   +0.06 1477 |   -0.59 2202 |  -13.98 2485 |  UTRGV
1896  Noelle Anthon             =  -0.54       82  |   -0.62 2138 |   +0.08 1505 |   +0.43 1468 |  Marquette
1897  Jadeah Marshall           =  -0.54      115  |   -0.36 1893 |   -0.18 1777 |   -7.52 2077 |  Buffalo
1898  Elle Blatchford           =  -0.54      187  |   +0.33 1236 |   -0.87 2441 |   -3.95 1802 |  North Florida
1899  Yves Cox                  =  -0.54      145  |   -0.04 1578 |   -0.50 2114 |   -9.16 2198 |  N.C. A&T
1900  Josie Agnew               =  -0.54      294  |   -1.11 2521 |   +0.56 1011 |   +0.88 1420 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Helena Danielewicz        =  -0.55      181  |   -0.07 1604 |   -0.48 2099 |   +4.49 1117 |  Wake Forest
1902  Elizabeth Archer          =  -0.55      163  |   +0.53 1082 |   -1.08 2612 |   -9.87 2242 |  American
1903  Laila Abdurraqib          =  -0.55      190  |   +0.49 1121 |   -1.04 2579 |   -7.66 2083 |  New Mexico
1904  Alex Newson               =  -0.55      230  |   +0.05 1480 |   -0.60 2214 |   +3.04 1238 |  Rhode Island
1905  Kaiya Rain Tucker         =  -0.55      325  |   -0.71 2226 |   +0.16 1413 |   +1.31 1382 |  Siena
1906  Erin Sellers              =  -0.55      145  |   -0.16 1696 |   -0.39 2019 |   -4.81 1867 |  Seattle U
1907  Casey Vyverman            =  -0.55      172  |   -0.98 2440 |   +0.43 1145 |   -3.10 1730 |  Western Mich.
1908  Britiya Curtis            =  -0.56      296  |   -0.57 2103 |   +0.02 1565 |   -2.77 1707 |  Nicholls
1909  Emilie Brzoňová           =  -0.56      126  |   -0.28 1805 |   -0.28 1900 |   -1.53 1620 |  Virginia
1910  Eunicia Salgado           =  -0.56      323  |   +0.04 1501 |   -0.60 2212 |   +1.76 1346 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kamryn Kitchen            =  -0.57      247  |   +0.53 1093 |   -1.09 2617 |   -1.81 1641 |  Coastal Carolina
1912  Colleen Phiri             =  -0.57      253  |   -0.77 2268 |   +0.19 1359 |   -6.44 1993 |  Holy Cross
1913  Aniya Hubbard             =  -0.57      270  |   -0.05 1583 |   -0.53 2137 |   -9.71 2232 |  Troy
1914  Kate Holmquist            =  -0.57       86  |   -0.78 2276 |   +0.21 1346 |   -8.46 2142 |  Montana
1915  Meghan Murray             =  -0.57      214  |   +0.87  846 |   -1.44 2824 |   +0.40 1471 |  Robert Morris
1916  Gabby Scott               =  -0.57      101  |   +0.77  914 |   -1.34 2777 |   +1.10 1406 |  UMBC
1917  Erin Rodgers              =  -0.58      178  |   -0.54 2069 |   -0.04 1622 |   -6.39 1987 |  Fla. Atlantic
1918  Nuria Mucongo             =  -0.58       96  |   -0.96 2414 |   +0.38 1187 |  -11.69 2350 |  ULM
1919  Karsyn Norman             =  -0.58      334  |   +0.60 1039 |   -1.18 2676 |   -8.77 2162 |  Ball St.
1920  Alanna Tatum              =  -0.58      115  |   -1.38 2719 |   +0.80  798 |   -4.36 1831 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Alexandra Eldredge        =  -0.58      148  |   -1.77 2905 |   +1.19  530 |   +0.37 1474 |  Dartmouth
1922  Maddie Rice               =  -0.58      252  |   +0.39 1193 |   -0.97 2532 |   +3.44 1205 |  UMass Lowell
1923  Lexi Sepulveda            =  -0.58      166  |   -0.38 1919 |   -0.20 1810 |  -14.55 2519 |  Southern Ind.
1924  Kinley Paterson           =  -0.58      146  |   +0.02 1518 |   -0.60 2211 |   -1.59 1624 |  USC Upstate
1925  Peyton Hill               =  -0.58      316  |   +0.54 1074 |   -1.13 2644 |  -13.38 2457 |  Eastern Mich.
1926  Tessa Towers              =  -0.59      251  |   +0.52 1103 |   -1.10 2623 |   -7.12 2039 |  Ball St.
1927  Bolanle Yussuf            =  -0.59      108  |   -0.84 2328 |   +0.25 1291 |  +11.15  667 |  BYU
1928  Myka Perry                =  -0.59      236  |   -0.42 1955 |   -0.17 1763 |   -8.75 2160 |  SFA
1929  Aina Grane Torres         =  -0.59      195  |   -1.10 2514 |   +0.51 1056 |   -6.59 1998 |  Boston U.
1930  Dylan Philip              =  -0.59      111  |   -0.73 2243 |   +0.14 1439 |  -10.14 2259 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  SAMIAH.PUCKETT            =  -0.60      100  |   -0.37 1913 |   -0.23 1844 |  -10.68 2290 |  South Carolina St.
1932  Tyler Edwards             =  -0.60      172  |   -0.35 1886 |   -0.25 1862 |   -2.44 1691 |  Loyola Maryland
1933  Tkiyah Nelson             =  -0.60      301  |   +0.24 1310 |   -0.84 2415 |   +4.17 1144 |  Southern Ill.
1934  Kennedy Herrig            =  -0.60      117  |   +0.05 1484 |   -0.65 2255 |   -7.54 2078 |  Western Ill.
1935  Deena Holmes              =  -0.60       84  |   -0.10 1642 |   -0.51 2118 |  -23.79 2902 |  Southeastern La.
1936  Nora Arozena              =  -0.60       94  |   -0.92 2392 |   +0.32 1241 |   -1.64 1627 |  Boston College
1937  Mia Gaines                =  -0.61      116  |   -0.64 2161 |   +0.04 1545 |   -0.11 1513 |  Southern Ill.
1938  Tayla Barros              =  -0.61      191  |   -1.06 2488 |   +0.46 1113 |   -9.41 2210 |  Troy
1939  Mylie Wilkison            =  -0.61       86  |   +0.47 1128 |   -1.08 2611 |   -5.96 1952 |  IU Indy
1940  Evelyn Martyn             =  -0.61      106  |   +0.35 1224 |   -0.95 2509 |   -4.09 1813 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Janie Bachmann            =  -0.61      247  |   -0.73 2240 |   +0.12 1463 |   -7.34 2063 |  Holy Cross
1942  Caitlyn Jones             =  -0.62      434  |   +0.57 1058 |   -1.19 2681 |   +6.61  946 |  UCF
1943  Mackenzie Blackford       =  -0.62      260  |   -0.42 1956 |   -0.20 1804 |   -1.53 1619 |  Robert Morris
1944  Jasmine Nivar             =  -0.62      156  |   -0.69 2208 |   +0.07 1515 |   +3.83 1174 |  Florida St.
1945  Terryauna Griffin         =  -0.62       86  |   -0.48 2006 |   -0.14 1737 |   -4.50 1840 |  UAB
1946  Trinity Jones             =  -0.62      125  |   +0.33 1239 |   -0.95 2505 |   +0.13 1498 |  Cornell
1947  Rachel Kaus               =  -0.62      264  |   -0.15 1685 |   -0.47 2082 |   -5.56 1919 |  Cornell
1948  Jaidyn Elam               =  -0.62       91  |   -1.04 2475 |   +0.42 1152 |   -8.98 2181 |  Arkansas St.
1949  Katie Fox                 =  -0.62      138  |   -0.83 2318 |   +0.21 1345 |   -8.79 2164 |  SFA
1950  Justine Mouyokolo         =  -0.62      102  |   +0.21 1337 |   -0.83 2406 |   +3.25 1218 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Grace Koepke              =  -0.63      149  |   -0.97 2433 |   +0.35 1217 |  -11.57 2346 |  American
1952  Promise Njoku             =  -0.63      103  |   -1.79 2918 |   +1.17  548 |   +2.71 1260 |  UNCW
1953  Cora Olsen                =  -0.63      167  |   -1.16 2560 |   +0.53 1033 |   -7.50 2073 |  Omaha
1954  Kyaija Stewart            =  -0.63      113  |   -0.57 2095 |   -0.06 1652 |  -14.27 2494 |  Presbyterian
1955  Keke Butler               =  -0.63      184  |   -0.80 2297 |   +0.16 1407 |   -7.28 2058 |  Fla. Atlantic
1956  Avery Cooper              =  -0.63       91  |   -0.10 1646 |   -0.53 2144 |   -4.07 1811 |  Creighton
1957  Dylan Mogel               =  -0.64       83  |   -0.15 1679 |   -0.49 2107 |   -0.90 1571 |  Seattle U
1958  Kyara Champagne           =  -0.64      141  |   +0.11 1428 |   -0.75 2350 |  -23.76 2899 |  Chicago St.
1959  Madison Ruff              =  -0.64      212  |   -0.89 2369 |   +0.26 1286 |   -6.60 1999 |  Winthrop
1960  Mia Moore                 =  -0.64      158  |   -2.15 3042 |   +1.52  360 |   -9.86 2241 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  T'yana Todd               =  -0.64      278  |   +0.28 1277 |   -0.92 2476 |   +1.62 1361 |  Grand Canyon
1962  Nia Coleman               =  -0.64      254  |   +0.27 1281 |   -0.92 2475 |  -11.87 2364 |  West Florida
1963  Amy Jakpa                 =  -0.64      140  |   -1.03 2464 |   +0.39 1181 |   -8.27 2129 |  UNC Greensboro
1964  Channing Williams         =  -0.64      187  |   -0.91 2384 |   +0.27 1278 |  -17.17 2655 |  Delaware St.
1965  Brooklyn Hall             =  -0.64      250  |   -0.09 1636 |   -0.55 2161 |   -2.55 1695 |  Marquette
1966  Maia Rhay                 =  -0.65      122  |   -0.50 2038 |   -0.15 1740 |   -8.17 2125 |  Utah Tech
1967  Lea Vukic                 =  -0.65      232  |   -1.38 2715 |   +0.74  856 |   +2.81 1250 |  Yale
1968  London Harvey             =  -0.65      163  |   -1.47 2777 |   +0.82  785 |   -6.98 2029 |  Longwood
1969  Alexica Murphy            =  -0.65      201  |   +0.48 1127 |   -1.13 2648 |   -9.61 2226 |  South Carolina St.
1970  Aaryn Battle              =  -0.65      214  |   -1.46 2767 |   +0.80  797 |   -9.07 2188 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Savanna Jones             =  -0.66      150  |   -0.31 1837 |   -0.35 1981 |   -0.34 1531 |  Seton Hall
1972  Alisha Murray             =  -0.66      156  |   -1.12 2534 |   +0.46 1110 |  -13.40 2458 |  Alabama A&M
1973  Ineivi Plata              =  -0.67      209  |   -0.47 2005 |   -0.19 1795 |  -17.71 2673 |  Saint Peter's
1974  Cha Gardner               =  -0.67      152  |   -0.80 2300 |   +0.13 1450 |   -9.84 2240 |  SFA
1975  Shaine Parker             =  -0.67      151  |   -1.52 2799 |   +0.85  759 |  -22.78 2872 |  Southeastern La.
1976  Nuria Ausaverri           =  -0.67      107  |   +0.09 1449 |   -0.76 2356 |   +1.94 1332 |  Boston College
1977  Justus Fitzgerald         =  -0.67      111  |   -0.79 2292 |   +0.12 1459 |   -7.81 2095 |  Hampton
1978  Drew Alexander            =  -0.67       91  |   -0.39 1927 |   -0.28 1904 |  -15.81 2588 |  N.C. A&T
1979  Melissa Odom              =  -0.67      125  |   -0.33 1867 |   -0.34 1961 |   +5.35 1037 |  Florida St.
1980  Skyla Tuthill             =  -0.67      273  |   -0.12 1663 |   -0.55 2159 |   -6.83 2019 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Kayden Clark              =  -0.67      188  |   +0.23 1314 |   -0.90 2463 |  -12.40 2396 |  Le Moyne
1982  Isa Grant                 =  -0.67      113  |   +0.64 1002 |   -1.31 2763 |   -8.51 2144 |  Navy
1983  Meghan Gentile            =  -0.67      232  |   +0.45 1146 |   -1.12 2640 |   +1.43 1376 |  West Ga.
1984  Arionna Patterson         =  -0.67      141  |   -0.29 1809 |   -0.39 2013 |   -3.59 1769 |  Louisiana
1985  Ella Kreuzer              =  -0.67      210  |   +0.06 1471 |   -0.74 2338 |   -3.78 1783 |  Bucknell
1986  Rachael Chilicki          =  -0.67      157  |   +0.21 1339 |   -0.88 2448 |  -17.40 2659 |  Mount St. Mary's
1987  Ava Locklear              =  -0.67      293  |   -1.28 2657 |   +0.61  966 |   +2.37 1293 |  NJIT
1988  Sophi Hutchison           =  -0.68      115  |   -1.05 2481 |   +0.38 1192 |   -8.59 2149 |  La Salle
1989  Liv Yergensen             =  -0.68      154  |   -1.46 2769 |   +0.78  815 |   -7.87 2099 |  Pacific
1990  Lianna Baxter             =  -0.68      164  |   -1.06 2484 |   +0.37 1193 |   -4.02 1808 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Madison Ohm               =  -0.68      310  |   +0.02 1513 |   -0.70 2301 |   -5.37 1906 |  Marist
1992  Amelia Hobson             =  -0.68      242  |   +0.88  839 |   -1.56 2881 |   -5.44 1910 |  FGCU
1993  McKenna Johnson           =  -0.69      102  |   -1.03 2471 |   +0.34 1221 |   -6.61 2000 |  North Dakota St.
1994  Grace O'Gara              =  -0.69      309  |   +0.46 1138 |   -1.15 2657 |   +2.16 1312 |  West Ga.
1995  Stephie Salumu            =  -0.69      216  |   -1.30 2665 |   +0.60  967 |  -16.32 2615 |  Northwestern St.
1996  Jelena Savic              =  -0.70      213  |   -0.92 2394 |   +0.23 1322 |   +3.08 1234 |  Sacramento St.
1997  Anaya Harris              =  -0.70      153  |   -0.06 1597 |   -0.63 2244 |   -4.98 1875 |  Marshall
1998  Sophia Dignadice          =  -0.70       91  |   +0.41 1179 |   -1.11 2629 |  -12.28 2393 |  CSUN
1999  Shakirah Edwards          =  -0.70      237  |   -1.36 2705 |   +0.66  921 |  -10.03 2254 |  Troy
2000  Mearah Whitehead          =  -0.70      311  |   +0.34 1226 |   -1.05 2584 |  -11.32 2330 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Carly Sweazie             =  -0.71      112  |   -0.56 2094 |   -0.15 1739 |   -2.01 1660 |  NJIT
2002  Isabella Ragone           =  -0.71       91  |   -0.07 1606 |   -0.64 2251 |  +13.68  568 |  Notre Dame
2003  Cam Ward                  =  -0.71      171  |   +0.62 1016 |   -1.33 2768 |  -10.03 2251 |  Jacksonville St.
2004  Jasmine Jordan            =  -0.71       89  |   -0.12 1657 |   -0.60 2208 |  -12.07 2378 |  Arkansas St.
2005  Michaela Hodge            =  -0.71       96  |   -0.26 1793 |   -0.45 2059 |   -6.27 1977 |  Hofstra
2006  Cheyanne Kemp             =  -0.72      139  |   -0.41 1947 |   -0.31 1926 |   -5.15 1885 |  Central Ark.
2007  Breah Franks              =  -0.72       97  |   -0.96 2421 |   +0.24 1302 |  -11.98 2371 |  Queens (NC)
2008  Sira Diarra               =  -0.72       92  |   -0.95 2408 |   +0.23 1325 |   -2.82 1711 |  Robert Morris
2009  Samari Bankhead           =  -0.72      227  |   +1.39  549 |   -2.10 3045 |   -5.85 1944 |  Seton Hall
2010  Izzy Pugh                 =  -0.72      228  |   +0.13 1413 |   -0.85 2421 |   -7.41 2067 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alexis Riggs              =  -0.72      136  |   -0.59 2118 |   -0.13 1729 |   -2.58 1697 |  VCU
2012  Aubrey Cook               =  -0.72       92  |   -1.16 2562 |   +0.44 1130 |  -14.42 2510 |  Utah Tech
2013  Alli Carlson              =  -0.72      208  |   -1.83 2939 |   +1.10  583 |   -3.89 1795 |  Western Mich.
2014  Diamond Hunter            =  -0.73      114  |   -1.30 2663 |   +0.57 1004 |  -31.58 3070 |  Southern U.
2015  Alanna Neale              =  -0.73      291  |   -0.01 1546 |   -0.72 2317 |   -2.38 1685 |  Seattle U
2016  Lucia Moreno              =  -0.74       96  |   -0.87 2355 |   +0.13 1446 |  -15.89 2591 |  UC Riverside
2017  Zaniah Zellous            =  -0.74      116  |   -0.36 1903 |   -0.37 1998 |   -5.92 1950 |  East Carolina
2018  Kimora Smith              =  -0.74      110  |   -0.82 2309 |   +0.08 1506 |  -11.71 2352 |  South Carolina St.
2019  Joi Johnson               =  -0.74      112  |   -0.36 1894 |   -0.39 2012 |  -13.61 2470 |  Jackson St.
2020  Christa Ramos             =  -0.74       89  |   -0.36 1901 |   -0.39 2011 |  -14.40 2508 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Nicole Melious            =  -0.75      382  |   +0.93  801 |   -1.68 2929 |   +2.02 1327 |  Siena
2022  Jaida Redwine             =  -0.75      240  |   -1.23 2622 |   +0.49 1083 |   -9.54 2223 |  South Alabama
2023  Cristina Sánchez Cerqueir =  -0.75      224  |   -1.51 2794 |   +0.76  833 |  -11.20 2319 |  San Jose St.
2024  Elizaveta Filchagina      =  -0.75       99  |   +0.20 1344 |   -0.95 2506 |  -12.23 2392 |  Washington St.
2025  Jarahle Daniels           =  -0.75      221  |   -1.30 2666 |   +0.55 1020 |   +2.09 1320 |  Bethune-Cookman
2026  Molly O'Riordan           =  -0.75      251  |   -0.91 2380 |   +0.15 1422 |   -2.64 1702 |  Dayton
2027  Chloe Parker              =  -0.75      127  |   -0.33 1869 |   -0.42 2045 |   -1.03 1582 |  Air Force
2028  Olivia Tredrea            =  -0.76      133  |   -0.31 1841 |   -0.45 2057 |   -6.81 2016 |  North Ala.
2029  Danielle Bennett          =  -0.76      127  |   -0.49 2024 |   -0.27 1886 |   -4.21 1824 |  Nicholls
2030  Jayla Williams            =  -0.76      133  |   -1.48 2784 |   +0.72  869 |   -4.83 1869 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Justine Henry             =  -0.76      343  |   +0.60 1041 |   -1.36 2786 |   -5.79 1936 |  Marist
2032  Kadidia Toure             =  -0.76       93  |   +0.45 1145 |   -1.21 2699 |   +2.13 1317 |  Wisconsin
2033  Gabriella Morales         =  -0.76      114  |   -0.49 2027 |   -0.27 1890 |  -10.81 2297 |  Jacksonville St.
2034  Zoey Rixter               =  -0.76      165  |   -1.26 2640 |   +0.49 1076 |  -10.31 2267 |  Hampton
2035  Rylie Whitehair           =  -0.77      133  |   +0.29 1265 |   -1.06 2598 |  -14.45 2517 |  UTRGV
2036  Leah Crosby               =  -0.77      326  |   -0.76 2266 |   -0.00 1592 |  -11.41 2334 |  FDU
2037  Viktoria Ranisavljevic    =  -0.77      189  |   -0.75 2254 |   -0.02 1604 |   -5.52 1917 |  UAB
2038  A'Maya Holton             =  -0.77      199  |   -0.52 2058 |   -0.25 1858 |   -9.75 2235 |  UIW
2039  Preslee Hartsock          =  -0.77      237  |   +0.25 1300 |   -1.02 2561 |  -15.34 2572 |  Oral Roberts
2040  Sophia Pearl              =  -0.77      329  |   +0.39 1194 |   -1.16 2661 |   +6.81  930 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  LaReesha Cawthorn         =  -0.77      198  |   +0.30 1257 |   -1.07 2605 |   -8.89 2172 |  Tennessee Tech
2042  Giselle Grant             =  -0.77      156  |   -1.59 2840 |   +0.82  786 |   -4.67 1855 |  Iona
2043  Camille Wiley             =  -0.78      118  |   -1.11 2520 |   +0.33 1232 |  -24.19 2919 |  LIU
2044  Zaviyana Madison          =  -0.78      174  |   -0.95 2412 |   +0.18 1389 |   -8.79 2165 |  UIW
2045  Nora Ezike                =  -0.78      278  |   +0.19 1358 |   -0.97 2522 |   -6.64 2002 |  Stanford
2046  Mame Kane                 =  -0.78      135  |   -0.88 2361 |   +0.10 1484 |  -30.33 3053 |  Texas Southern
2047  Shyla Montgomery          =  -0.79      332  |   -1.22 2611 |   +0.44 1133 |   +0.41 1470 |  UAlbany
2048  Brooklyn Fely             =  -0.79      270  |   -0.26 1792 |   -0.52 2134 |   -3.89 1794 |  Southern Utah
2049  Taylor Derkack            =  -0.79      128  |   +0.15 1389 |   -0.94 2491 |   -6.50 1995 |  Massachusetts
2050  Maria Anais Rodriguez     =  -0.79      197  |   -0.68 2198 |   -0.11 1704 |   -0.39 1535 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Millie Perry              =  -0.79      139  |   +0.02 1511 |   -0.82 2394 |   -6.41 1989 |  Rider
2052  Amelia Raidaveta          =  -0.79       91  |   -0.25 1776 |   -0.55 2155 |   -8.76 2161 |  Nevada
2053  Aysia Hinton              =  -0.80      219  |   -0.67 2186 |   -0.13 1725 |  -24.25 2921 |  N.C. Central
2054  Mia Gestosani             =  -0.80      310  |   -1.35 2694 |   +0.55 1021 |   +2.71 1261 |  NJIT
2055  Clara Koulibaly           =  -0.80      139  |   -0.60 2128 |   -0.21 1814 |   -3.49 1763 |  Wichita St.
2056  Eva DeChent               =  -0.81      300  |   -0.48 2015 |   -0.32 1942 |   +0.11 1499 |  San Diego St.
2057  Mirembe Twehamye Montanan =  -0.81      257  |   +0.53 1092 |   -1.33 2773 |  -15.08 2554 |  Utah St.
2058  Marley Long               =  -0.81      134  |   -0.30 1832 |   -0.51 2120 |   -3.02 1723 |  William & Mary
2059  Jade Crook                =  -0.81      194  |   -0.45 1981 |   -0.36 1991 |   +6.80  932 |  Colorado
2060  Rita Gomes                =  -0.81      106  |   -0.09 1628 |   -0.73 2327 |  -10.85 2300 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Amiyah Donaldson          =  -0.81      114  |   -1.46 2772 |   +0.65  926 |   -8.88 2170 |  Hampton
2062  Angelina Pelayo           =  -0.81      148  |   -0.48 2007 |   -0.34 1957 |  -14.52 2518 |  Wofford
2063  Jana Falsdottir           =  -0.82      218  |   -0.07 1611 |   -0.75 2351 |   -6.42 1991 |  Cal St. Fullerton
2064  CJ Wilson                 =  -0.82      305  |   -0.84 2330 |   +0.03 1553 |   -8.98 2182 |  South Alabama
2065  Maraja Pass               =  -0.82      167  |   -0.16 1692 |   -0.66 2265 |  -11.86 2362 |  N.C. A&T
2066  Taylor Smith              =  -0.82      303  |   -0.05 1589 |   -0.77 2369 |   -0.70 1555 |  Gonzaga
2067  Kali Fortson              =  -0.82       89  |   -2.12 3030 |   +1.30  462 |   -7.16 2044 |  Bradley
2068  Osadebamwen Igbinedion Om =  -0.83      197  |   -0.92 2388 |   +0.09 1499 |  -11.24 2323 |  Valparaiso
2069  Karris Allen              =  -0.83      318  |   +0.27 1282 |   -1.10 2621 |  -14.77 2534 |  Southeast Mo. St.
2070  Aiyanna Culver            =  -0.83      114  |   +0.04 1497 |   -0.87 2437 |   -8.36 2134 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Takeira Ramey             =  -0.84      143  |   -1.21 2599 |   +0.37 1198 |   -5.81 1938 |  Loyola Maryland
2072  Jasmine Mckay             =  -0.84      248  |   -0.96 2418 |   +0.12 1460 |   -9.96 2247 |  New Haven
2073  Laura Molnárová           =  -0.84      119  |   +0.11 1430 |   -0.95 2496 |  -18.94 2728 |  LIU
2074  Jada Cook                 =  -0.84      171  |   +0.16 1383 |   -1.00 2547 |   -2.89 1715 |  Stony Brook
2075  Catherine Gilwee          =  -0.84      287  |   +1.31  586 |   -2.16 3059 |   -2.38 1686 |  Vermont
2076  Emerald Parker            =  -0.84      237  |   -0.77 2273 |   -0.07 1659 |   +5.76 1004 |  Texas A&M
2077  Destiny Robinson          =  -0.85      159  |   -0.47 2002 |   -0.38 2001 |   -4.21 1825 |  Toledo
2078  Danielle Cameron          =  -0.85      250  |   -0.26 1791 |   -0.59 2201 |   -1.04 1585 |  Youngstown St.
2079  Otaifo Esenabhalu         =  -0.85      184  |   -0.86 2348 |   +0.01 1571 |   +1.60 1364 |  North Texas
2080  Kali Barrett              =  -0.86       94  |   -1.26 2639 |   +0.40 1168 |   -1.04 1586 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Reagan Sipla              =  -0.86      292  |   -0.47 1998 |   -0.39 2017 |   -6.18 1971 |  IU Indy
2082  Zamyra Goode              =  -0.86       96  |   -0.34 1874 |   -0.52 2133 |   -8.08 2120 |  North Ala.
2083  Ema Karim                 =  -0.86      240  |   -0.30 1825 |   -0.56 2180 |   -2.76 1706 |  Hofstra
2084  Maeva Fotsa               =  -0.87       99  |   -0.04 1581 |   -0.82 2399 |   -7.28 2055 |  Robert Morris
2085  Ny'Keria Flowers          =  -0.87      103  |   +0.10 1439 |   -0.97 2521 |  -14.87 2541 |  Alabama St.
2086  Kylie Marshall            =  -0.87      169  |   -1.43 2749 |   +0.56 1008 |   +5.27 1045 |  Southern Miss.
2087  Christina Liggio          =  -0.87      153  |   -1.00 2448 |   +0.13 1447 |   -6.40 1988 |  Navy
2088  Arly Zapata               =  -0.87      130  |   -0.54 2072 |   -0.33 1948 |  -18.73 2714 |  Coppin St.
2089  Enjulina Gonzalez         =  -0.88      299  |   +0.82  874 |   -1.70 2934 |  -15.09 2555 |  Penn St.
2090  Lucy Aherne               =  -0.88      133  |   -0.55 2079 |   -0.33 1946 |  -14.38 2505 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Nika Lokica               =  -0.88      331  |   +0.61 1030 |   -1.49 2843 |   -2.40 1687 |  Purdue Fort Wayne
2092  Jailah Pelly              =  -0.88      247  |   +0.13 1410 |   -1.01 2554 |  -17.40 2662 |  Ark.-Pine Bluff
2093  Kelian Cedano             =  -0.88      235  |   -0.25 1777 |   -0.63 2241 |   -4.62 1851 |  Hofstra
2094  Naomi Benson              =  -0.88      104  |   -0.86 2344 |   -0.02 1609 |   +1.64 1358 |  Cincinnati
2095  Parris Parham             =  -0.88      272  |   -0.86 2339 |   -0.02 1612 |   +1.83 1340 |  West Ga.
2096  MELONEY.THAMES            =  -0.89      226  |   -0.05 1586 |   -0.84 2411 |   +4.11 1149 |  Southern Miss.
2097  Mariah Sain               =  -0.89      259  |   -0.48 2014 |   -0.41 2030 |   -3.48 1762 |  Charlotte
2098  JoJo Nworie               =  -0.89      178  |   -0.58 2109 |   -0.31 1922 |  -12.70 2418 |  Pacific
2099  Ava Marr                  =  -0.89      214  |   -0.34 1875 |   -0.55 2166 |   +4.98 1073 |  Fresno St.
2100  Jadyn Fife                =  -0.89      172  |   -0.58 2106 |   -0.31 1930 |   -6.14 1969 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Lexi Blue                 =  -0.89      231  |   -0.00 1539 |   -0.89 2456 |   +0.35 1478 |  Northwestern
2102  Skylar Durley             =  -0.89      194  |   -0.37 1908 |   -0.52 2135 |  -14.45 2516 |  Penn St.
2103  Mia Nicastro              =  -0.90      302  |   +0.01 1527 |   -0.90 2461 |   -5.21 1892 |  Western Ill.
2104  Avery Gordon              =  -0.90      163  |   -0.44 1973 |   -0.46 2074 |   +1.48 1371 |  Purdue
2105  Ayianna Johnson           =  -0.90      148  |   -0.20 1729 |   -0.70 2299 |   +5.82 1000 |  Arkansas
2106  Breasia Coit              =  -0.90       86  |   -0.06 1592 |   -0.85 2417 |  -18.12 2692 |  Florida A&M
2107  Shaena Brew               =  -0.90      297  |   +0.32 1244 |   -1.22 2703 |  -12.48 2404 |  Akron
2108  Alex Covill               =  -0.90      206  |   -0.49 2032 |   -0.41 2032 |   -9.14 2195 |  Washington St.
2109  Keshia Vitalicio          =  -0.90      113  |   -0.39 1934 |   -0.51 2124 |   -7.21 2050 |  Lehigh
2110  Ali'a Matavao             =  -0.91      116  |   -1.42 2743 |   +0.52 1046 |   -3.33 1742 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Inieye Oruh               =  -0.91      141  |   -1.33 2685 |   +0.42 1151 |   -6.08 1965 |  Seton Hall
2112  Teriyah McFadden          =  -0.91      287  |   -1.87 2953 |   +0.96  681 |  -12.06 2377 |  LIU
2113  Cece McNair               =  -0.91      167  |   -0.19 1721 |   -0.73 2328 |   -8.62 2150 |  Milwaukee
2114  Colleen Besachio          =  -0.91      152  |   -0.71 2229 |   -0.20 1807 |   -7.20 2048 |  Rider
2115  Victoria Rivera           =  -0.91      209  |   -1.08 2499 |   +0.17 1401 |  -11.25 2325 |  Pacific
2116  Ari Turla                 =  -0.91       98  |   +0.01 1526 |   -0.92 2481 |  -10.60 2289 |  FGCU
2117  Genevive Wedemeyer        =  -0.92      212  |   -0.42 1962 |   -0.49 2110 |   +1.13 1399 |  Bryant
2118  Kayanna Cox               =  -0.92      198  |   -0.30 1822 |   -0.62 2234 |   -8.25 2128 |  UIW
2119  Sa'lah Hemingway          =  -0.92      212  |   -0.32 1859 |   -0.60 2213 |   -3.42 1755 |  Howard
2120  Teyahna Bond              =  -0.93      155  |   +0.03 1504 |   -0.96 2512 |  -12.43 2402 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Amina Gray                =  -0.93      344  |   -0.93 2398 |   +0.01 1576 |   -6.99 2032 |  Arkansas St.
2122  Ava Markowski             =  -0.93      231  |   -0.43 1969 |   -0.49 2109 |   -9.00 2184 |  Omaha
2123  Achol Agok                =  -0.93      299  |   -1.53 2803 |   +0.60  970 |   +0.33 1480 |  UMass Lowell
2124  Alena Cofield             =  -0.93      139  |   -0.26 1785 |   -0.67 2274 |   -7.28 2056 |  Rider
2125  Madison Ayers             =  -0.93      266  |   -0.23 1762 |   -0.70 2296 |  -15.00 2548 |  Southeast Mo. St.
2126  Leyocha Marigney          =  -0.93      137  |   -1.33 2683 |   +0.40 1171 |   -6.94 2022 |  Marshall
2127  Madison Carlton           =  -0.93      186  |   +0.01 1524 |   -0.94 2490 |   +6.25  972 |  Houston
2128  Ella Mahaffey             =  -0.93      221  |   -0.06 1599 |   -0.87 2435 |  -10.00 2249 |  Colgate
2129  Emma Bryant               =  -0.93      118  |   -2.06 3016 |   +1.12  569 |   -4.58 1849 |  Idaho St.
2130  Kira-May Filemu           =  -0.94      217  |   -0.56 2091 |   -0.38 2002 |   -6.70 2006 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Brianna Hill              =  -0.94      125  |   -1.30 2667 |   +0.36 1207 |  -24.60 2935 |  Chicago St.
2132  Rory Conboy               =  -0.94      112  |   -0.66 2183 |   -0.27 1897 |  -12.94 2428 |  SIUE
2133  Hayden Kaut               =  -0.94      101  |   +0.25 1301 |   -1.19 2686 |   -9.09 2191 |  Montana
2134  Ellery Minch              =  -0.94       89  |   -0.22 1744 |   -0.73 2330 |   -8.54 2146 |  Western Ky.
2135  Taylor Barner             =  -0.95      200  |   -0.33 1866 |   -0.61 2227 |   -6.42 1992 |  Providence
2136  Zy Thompson               =  -0.95      128  |   -0.07 1610 |   -0.88 2442 |   -5.82 1939 |  McNeese
2137  Maxine Sutisna            =  -0.95       91  |   +0.08 1456 |   -1.02 2567 |   -8.37 2137 |  Cal St. Fullerton
2138  MORGAN.COCHRAN            =  -0.95      155  |   -1.94 2974 |   +0.99  658 |  -12.08 2380 |  South Carolina St.
2139  Cameron McNamara          =  -0.95      251  |   -0.44 1974 |   -0.51 2123 |   +2.30 1297 |  Bryant
2140  Anilys Rolon              =  -0.95      202  |   -0.89 2364 |   -0.07 1653 |   -6.01 1958 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Jasmine Matthews          =  -0.95      187  |   +0.06 1476 |   -1.01 2557 |   -4.43 1836 |  Nicholls
2142  Lucia Navarro             =  -0.95      111  |   -0.91 2381 |   -0.05 1635 |  -15.65 2583 |  Tarleton St.
2143  Tiarna Chambers-Desmond   =  -0.96      142  |   -1.07 2490 |   +0.11 1477 |   -6.29 1980 |  UNC Greensboro
2144  Tracey Bershers           =  -0.96      179  |   +0.10 1433 |   -1.06 2600 |  -10.69 2291 |  Kennesaw St.
2145  Ashlynn Chlarson          =  -0.96      146  |   -0.68 2201 |   -0.28 1901 |   -0.78 1564 |  Grand Canyon
2146  Cici Hernandez            =  -0.96      267  |   +0.18 1364 |   -1.14 2652 |   -4.67 1856 |  Mercyhurst
2147  Zyriah Price              =  -0.96      137  |   -0.43 1964 |   -0.54 2147 |   -8.81 2167 |  Hawaii
2148  Nadia Bernard             =  -0.97      155  |   -0.79 2289 |   -0.18 1768 |   -7.75 2089 |  CSUN
2149  Anaya Karriem             =  -0.97      153  |   -1.01 2455 |   +0.04 1539 |  -13.00 2435 |  N.C. A&T
2150  Eve Blagrove              =  -0.97      205  |   -0.28 1806 |   -0.69 2290 |  -12.74 2421 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ari Mercado               =  -0.97       96  |   -1.31 2671 |   +0.33 1233 |   -5.19 1888 |  William & Mary
2152  Kailah Correa             =  -0.98      131  |   -0.75 2252 |   -0.23 1841 |   -1.50 1618 |  Monmouth
2153  Jessica Wangolo           =  -0.98      119  |   -0.37 1907 |   -0.61 2219 |  -15.20 2561 |  Le Moyne
2154  Bailey Tabeling           =  -0.98      187  |   -0.40 1940 |   -0.58 2191 |   -6.75 2013 |  Ohio
2155  My'Asia Young             =  -0.98      188  |   -0.39 1929 |   -0.59 2204 |   +4.02 1156 |  Western Caro.
2156  Bria Watkins              =  -0.98      248  |   -0.56 2090 |   -0.42 2044 |   -0.65 1546 |  Drexel
2157  Azalia Hoover             =  -0.98       89  |   -0.62 2146 |   -0.36 1984 |  -21.60 2827 |  Grambling
2158  Zanai Barnett-Gay         =  -0.98      333  |   -0.13 1671 |   -0.85 2426 |   -5.96 1953 |  Navy
2159  Siena Guttadauro          =  -0.99      187  |   +1.09  701 |   -2.08 3038 |   -2.56 1696 |  Weber St.
2160  Ally Pape                 =  -0.99      156  |   -1.14 2542 |   +0.15 1421 |   -8.46 2141 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Mya Skoff                 =  -0.99      323  |   +0.20 1342 |   -1.19 2688 |   -6.83 2018 |  Omaha
2162  Clarke Jackson            =  -0.99      269  |   -0.42 1960 |   -0.57 2186 |   -6.02 1959 |  Cornell
2163  Ada Anamekwe              =  -0.99      229  |   -0.96 2423 |   -0.03 1615 |   -0.52 1541 |  Mercer
2164  Lauren Wright             =  -0.99      184  |   -0.79 2290 |   -0.20 1806 |   -9.66 2229 |  American
2165  Camille Nesmith           =  -0.99      127  |   -0.94 2407 |   -0.05 1633 |   +2.21 1307 |  SMU
2166  Stephany Goncalves        =  -0.99      161  |   -0.93 2395 |   -0.07 1657 |  -12.88 2427 |  Tarleton St.
2167  April Edwards             =  -0.99      208  |   -0.31 1843 |   -0.68 2281 |   -4.51 1841 |  Howard
2168  Ruth Banjoko              =  -0.99      171  |   +0.11 1423 |   -1.11 2626 |  -20.39 2786 |  Ark.-Pine Bluff
2169  Mia Davis                 =  -0.99      243  |   -0.21 1741 |   -0.78 2372 |   -6.73 2010 |  Old Dominion
2170  Emilie Beggs              =  -1.00      100  |   +0.35 1221 |   -1.35 2779 |   +0.41 1469 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Maya Layton               =  -1.00      183  |   -1.52 2798 |   +0.52 1042 |  -24.21 2920 |  Northern Ky.
2172  Dekyra Mitchell           =  -1.00       98  |   -0.20 1736 |   -0.80 2379 |  -24.86 2947 |  Alcorn
2173  Morane Dossou             =  -1.00      198  |   +0.24 1308 |   -1.25 2720 |   -2.79 1709 |  UT Arlington
2174  Lilly Thomas              =  -1.01      211  |   +0.78  909 |   -1.78 2968 |  -10.36 2270 |  Quinnipiac
2175  Gwendlyn McGrew           =  -1.01      228  |   -0.30 1831 |   -0.71 2305 |   -8.89 2171 |  UIW
2176  Rose Azmoudeh             =  -1.01      275  |   -0.30 1827 |   -0.71 2310 |   -7.14 2042 |  Boston U.
2177  Hannah Coons              =  -1.01      163  |   +0.50 1109 |   -1.52 2862 |  -18.19 2695 |  Oral Roberts
2178  Nal'La Bennett            =  -1.01      226  |   -1.79 2912 |   +0.77  818 |   -8.02 2114 |  Longwood
2179  Sidni Middleton           =  -1.02      229  |   -0.76 2263 |   -0.26 1869 |  -10.76 2296 |  UT Martin
2180  Mimi Moon                 =  -1.02       91  |   -0.55 2077 |   -0.47 2081 |  -10.48 2276 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jade Clack                =  -1.02      220  |   -0.50 2041 |   -0.52 2131 |   +9.61  754 |  Tulsa
2182  Madison Hall              =  -1.03       90  |   +0.09 1448 |   -1.12 2635 |   -9.29 2203 |  Vermont
2183  Peyton Hoblock            =  -1.03      154  |   -1.09 2510 |   +0.07 1520 |   -0.89 1570 |  Dartmouth
2184  Mya Jones                 =  -1.03      171  |   +0.31 1250 |   -1.34 2776 |   -0.71 1557 |  West Ga.
2185  Milly Sharp               =  -1.03      135  |   -0.22 1755 |   -0.81 2392 |   -1.78 1638 |  Boise St.
2186  Jada Mills                =  -1.03      137  |   -0.94 2403 |   -0.09 1683 |  -19.28 2740 |  Saint Peter's
2187  Alyssa Bartlett           =  -1.04      162  |   -1.13 2537 |   +0.10 1486 |   -3.30 1740 |  South Dakota
2188  Sravya Janapati           =  -1.04      154  |   -0.37 1911 |   -0.67 2270 |   -7.35 2064 |  Brown
2189  Micaela Carter            =  -1.04      359  |   +0.29 1266 |   -1.33 2771 |  -12.58 2413 |  Kansas City
2190  Sara Barhoum              =  -1.04      207  |   -0.33 1863 |   -0.71 2307 |  -15.31 2568 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kam'Ren Rhodes            =  -1.05      104  |   +0.01 1521 |   -1.06 2594 |  -18.01 2687 |  Akron
2192  Khloe Miller              =  -1.05      143  |   -0.66 2179 |   -0.39 2016 |   -2.32 1680 |  Temple
2193  Unique Horton             =  -1.05      209  |   -1.02 2458 |   -0.03 1618 |   -3.36 1748 |  Ga. Southern
2194  Tatum Brown               =  -1.05      192  |   +0.12 1418 |   -1.17 2674 |   -7.51 2074 |  Jacksonville
2195  Jasmine Fearne            =  -1.05      136  |   +0.65  993 |   -1.70 2935 |  -11.47 2342 |  Wright St.
2196  Kamryn Corporan           =  -1.05      205  |   -0.17 1707 |   -0.88 2453 |   -9.19 2200 |  Jacksonville St.
2197  Ava Gugliuzza             =  -1.06      305  |   -0.18 1715 |   -0.88 2445 |   -8.08 2121 |  SIUE
2198  Fabiana Poindujour        =  -1.06      268  |   -0.52 2056 |   -0.54 2148 |   -8.32 2132 |  LIU
2199  Helena Keane              =  -1.06      142  |   -1.06 2483 |   -0.01 1593 |   -0.20 1520 |  Yale
2200  Anna McCarn               =  -1.07      129  |   -1.23 2620 |   +0.16 1406 |  -16.31 2614 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Tea Cleante               =  -1.07      187  |   -1.58 2835 |   +0.51 1050 |   +6.88  927 |  Kansas St.
2202  Audrey Shields            =  -1.07      146  |   -0.58 2112 |   -0.49 2105 |   -8.07 2119 |  Providence
2203  Rissi Smith               =  -1.07       97  |   -0.12 1662 |   -0.95 2504 |  -19.49 2752 |  Stonehill
2204  Va'Nyah Otey              =  -1.08      181  |   -0.48 2010 |   -0.60 2210 |  -12.31 2394 |  Central Conn. St.
2205  Naomi Wilson              =  -1.08       95  |   -2.05 3014 |   +0.97  669 |  -25.86 2974 |  Merrimack
2206  Karis Thomas              =  -1.08      234  |   -0.24 1767 |   -0.84 2413 |   -3.22 1734 |  Purdue Fort Wayne
2207  Madison Williams          =  -1.08      147  |   -0.01 1549 |   -1.07 2602 |  -10.52 2281 |  UIW
2208  Paula Pique               =  -1.08      332  |   -0.40 1936 |   -0.69 2287 |   -0.95 1577 |  Cleveland St.
2209  Bailey Hape               =  -1.08      110  |   -1.19 2587 |   +0.11 1476 |  -18.06 2689 |  Samford
2210  Mackenzie Mori            =  -1.08       87  |   -0.83 2319 |   -0.25 1865 |  -16.97 2648 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Dani Guedet               =  -1.08      227  |   -0.29 1814 |   -0.80 2378 |  -11.10 2312 |  Valparaiso
2212  Kendall Scott             =  -1.09      136  |   -0.52 2055 |   -0.57 2189 |  -15.69 2584 |  Delaware
2213  NiYonna Asbelle           =  -1.09      321  |   -0.91 2387 |   -0.17 1765 |  -13.00 2433 |  UNC Asheville
2214  Jamiria Jones             =  -1.09      232  |   -1.26 2645 |   +0.17 1400 |   -1.67 1631 |  Ga. Southern
2215  Kaylen Reed               =  -1.09      326  |   -0.02 1556 |   -1.07 2606 |   -5.68 1928 |  Western Ill.
2216  Jizelle James             =  -1.10      122  |   -1.71 2885 |   +0.62  948 |  -11.45 2339 |  Norfolk St.
2217  Deborah Ogayemi           =  -1.10      200  |   -1.34 2688 |   +0.24 1313 |   -7.75 2091 |  Sam Houston
2218  Lena Walz                 =  -1.10      263  |   -1.14 2546 |   +0.04 1540 |   -4.91 1872 |  Mercyhurst
2219  Skyler Walker             =  -1.10      131  |   -1.48 2780 |   +0.37 1196 |  -16.83 2643 |  Stonehill
2220  Nikola Zdenkova           =  -1.11      111  |   -0.31 1844 |   -0.80 2381 |  -19.36 2748 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Nevaeh Wingate            =  -1.11      155  |   -2.31 3086 |   +1.20  523 |   -9.50 2220 |  NIU
2222  Zahra King                =  -1.11      268  |   -0.66 2173 |   -0.45 2063 |   +0.93 1416 |  SMU
2223  Jayda Holiman             =  -1.11       95  |   -0.67 2195 |   -0.44 2055 |  -14.43 2513 |  East Carolina
2224  Savannah Robinson-Holmes  =  -1.11      184  |   -1.37 2709 |   +0.26 1288 |   -6.04 1961 |  UNC Greensboro
2225  Klea Kaci                 =  -1.11      126  |   -0.93 2396 |   -0.18 1779 |   -4.62 1853 |  Wichita St.
2226  Maddison Krug             =  -1.12      116  |   -1.49 2787 |   +0.37 1199 |  -10.54 2282 |  Lafayette
2227  Makiah Asidanya           =  -1.12      128  |   -1.21 2600 |   +0.09 1498 |   -3.28 1738 |  UC Irvine
2228  Kennedy Younkin           =  -1.12      159  |   -1.82 2936 |   +0.70  886 |  -22.46 2866 |  Northern Ky.
2229  Anica Skrivan             =  -1.12       91  |   -0.59 2117 |   -0.53 2143 |  -29.11 3035 |  Charleston So.
2230  Molly Mescall             =  -1.12      127  |   -1.59 2838 |   +0.47 1104 |   -8.83 2168 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Angela Le Faou            =  -1.12      174  |   -0.45 1983 |   -0.67 2273 |  -11.97 2370 |  Loyola Chicago
2232  Reese Downey              =  -1.13      362  |   -1.53 2810 |   +0.41 1158 |  -11.34 2331 |  FDU
2233  Sofia Wilson              =  -1.13      237  |   -0.82 2312 |   -0.31 1919 |   -6.07 1964 |  Mercyhurst
2234  Trinity Vance             =  -1.13      271  |   +0.34 1230 |   -1.46 2835 |   -6.33 1981 |  Old Dominion
2235  Aikaterini Sotiria Yfanto =  -1.13      108  |   -0.95 2410 |   -0.18 1772 |  -24.78 2943 |  Georgia St.
2236  Olivia Owens              =  -1.13      219  |   +0.27 1290 |   -1.40 2808 |   -1.65 1629 |  San Diego
2237  Tiana Thompson            =  -1.13      263  |   -0.45 1984 |   -0.68 2280 |   -9.51 2221 |  La Salle
2238  Lilah Turnbull            =  -1.13      208  |   -1.99 2995 |   +0.86  756 |  -22.12 2842 |  Central Mich.
2239  Kamryn Wilson             =  -1.13      251  |   -0.78 2284 |   -0.35 1979 |   -9.15 2196 |  Lamar University
2240  Ryann Jennings            =  -1.13      307  |   +0.10 1440 |   -1.23 2711 |   -7.28 2057 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Wesleigh Fergsuon         =  -1.13      141  |   +0.04 1491 |   -1.18 2675 |  -18.12 2691 |  Mount St. Mary's
2242  Jayda Queeley             =  -1.14      102  |   -0.75 2257 |   -0.39 2010 |   -1.91 1651 |  San Francisco
2243  Kelyn Johnson             =  -1.14      115  |   -0.22 1749 |   -0.92 2480 |  -18.77 2718 |  Evansville
2244  Juliana Aragon            =  -1.14      232  |   +1.14  670 |   -2.29 3081 |   -6.37 1985 |  Cal St. Fullerton
2245  Ify Nwaobi                =  -1.14      201  |   -0.99 2445 |   -0.15 1744 |   -7.25 2052 |  Liberty
2246  Lara Langermann           =  -1.14      358  |   -0.68 2204 |   -0.46 2075 |   -1.03 1584 |  UAlbany
2247  Ella Corry                =  -1.14      306  |   +0.22 1331 |   -1.36 2787 |   -8.93 2176 |  Buffalo
2248  Ashley Garner             =  -1.15      185  |   -1.34 2692 |   +0.20 1353 |   -6.58 1997 |  UAB
2249  Brooklyn Vaughn           =  -1.15      258  |   +0.13 1408 |   -1.28 2742 |   -9.47 2216 |  Loyola Chicago
2250  Finley van Bree           =  -1.15      132  |   -0.59 2115 |   -0.56 2173 |   +0.53 1458 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Asianae Nicholson         =  -1.15      160  |   -0.57 2097 |   -0.58 2193 |  -22.89 2877 |  Alabama A&M
2252  Sierra Carson             =  -1.15      170  |   -1.45 2764 |   +0.30 1257 |   -1.37 1603 |  Dartmouth
2253  Lisa Thompson             =  -1.15      212  |   -0.28 1803 |   -0.87 2440 |  -16.53 2629 |  Utah St.
2254  Maddie Fitzpatrick        =  -1.15      361  |   -0.75 2255 |   -0.40 2025 |   -7.81 2094 |  Maine
2255  Taylor Ross               =  -1.15      157  |   +0.60 1043 |   -1.75 2956 |   -9.37 2208 |  UTSA
2256  Jameela James             =  -1.15      119  |   -0.72 2232 |   -0.44 2054 |   -4.76 1864 |  Saint Louis
2257  Amany Lopez               =  -1.16      157  |   -1.68 2873 |   +0.52 1040 |  -13.69 2474 |  UNC Asheville
2258  Tess Wiczek               =  -1.16      185  |   +0.38 1199 |   -1.54 2870 |  -14.72 2531 |  Lipscomb
2259  Anya George               =  -1.16      255  |   -1.37 2708 |   +0.21 1342 |  -17.93 2683 |  Coppin St.
2260  Mya Hamilton              =  -1.16      167  |   -0.67 2185 |   -0.50 2112 |   -7.85 2098 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Lucy Hood                 =  -1.17      131  |   -0.16 1693 |   -1.01 2552 |   -4.33 1830 |  ETSU
2262  Tia Bryant                =  -1.17      100  |   -0.45 1986 |   -0.71 2311 |  -22.70 2871 |  Gardner-Webb
2263  Elauni Bennett            =  -1.17      285  |   -0.05 1591 |   -1.11 2634 |  -13.60 2469 |  Kansas City
2264  Sa'Mahn Johnson           =  -1.17      236  |   +0.21 1335 |   -1.39 2797 |   -6.82 2017 |  NIU
2265  Nya Burns                 =  -1.17      214  |   -0.99 2444 |   -0.19 1786 |   -5.59 1920 |  UAB
2266  Keileen Thompson-Edwards  =  -1.18      105  |   -1.39 2720 |   +0.21 1344 |  -33.73 3087 |  N.C. Central
2267  Carys Roy                 =  -1.18      179  |   -0.33 1865 |   -0.85 2423 |  -17.15 2653 |  Saint Peter's
2268  Jermesha Frierson         =  -1.19      284  |   -1.36 2700 |   +0.17 1399 |   -8.06 2117 |  Arkansas St.
2269  MADDIE.LEACH              =  -1.19      149  |   -0.63 2147 |   -0.56 2177 |   +1.70 1349 |  James Madison
2270  Mariyah Brown             =  -1.19       86  |   -0.06 1595 |   -1.13 2646 |  -19.12 2732 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Alma Rashelbach           =  -1.20      129  |   -1.81 2928 |   +0.61  951 |  -24.52 2932 |  Northern Ky.
2272  Amaya Robinson            =  -1.20      133  |   +0.95  787 |   -2.14 3055 |   -3.89 1796 |  Duquesne
2273  Erin Edmonds              =  -1.20      246  |   -0.90 2371 |   -0.30 1914 |   +2.19 1309 |  New Hampshire
2274  Maya Robinson             =  -1.20       97  |   -0.82 2311 |   -0.38 2009 |  -12.41 2400 |  Winthrop
2275  Delaney Arredondo         =  -1.20      141  |   -1.24 2629 |   +0.04 1541 |  -10.59 2288 |  Nevada
2276  Sydne Tolbert             =  -1.21      275  |   -0.26 1784 |   -0.95 2498 |   +0.60 1450 |  West Ga.
2277  Kasey Bretones            =  -1.21      280  |   -0.04 1573 |   -1.17 2672 |   -6.38 1986 |  Marist
2278  Angel Wilkinson           =  -1.22      225  |   -1.99 2993 |   +0.77  824 |  -13.20 2447 |  Grambling
2279  Jasmine Davis             =  -1.22      239  |   -0.60 2127 |   -0.63 2239 |  -19.71 2766 |  Ark.-Pine Bluff
2280  Molly Driscoll            =  -1.23      258  |   -0.26 1782 |   -0.97 2524 |  -10.44 2272 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Faith McCallop            =  -1.23      131  |   -1.03 2465 |   -0.20 1802 |  -11.25 2324 |  Central Ark.
2282  Destiny Macharia          =  -1.23      109  |   -0.51 2048 |   -0.72 2319 |   +7.60  873 |  Butler
2283  Tylissa Henderson         =  -1.23      220  |   -0.09 1629 |   -1.14 2655 |  -16.39 2620 |  Grambling
2284  Susan Fahnbulleh          =  -1.23      186  |   -0.80 2296 |   -0.44 2053 |  -24.79 2946 |  Southeastern La.
2285  Meioshe Mason             =  -1.24      181  |   -0.24 1764 |   -1.00 2548 |  -15.33 2569 |  Eastern Ill.
2286  Ugne Sirtautaite          =  -1.24      231  |   -1.26 2643 |   +0.02 1558 |   -3.26 1735 |  Fordham
2287  KP Parr                   =  -1.24       99  |   -0.50 2040 |   -0.74 2337 |  -31.35 3065 |  Northwestern St.
2288  Chloe Chard Peloquin      =  -1.24      142  |   -0.76 2260 |   -0.48 2097 |  -19.85 2770 |  UT Martin
2289  Callie Levin              =  -1.24      294  |   +0.84  861 |   -2.08 3040 |  -16.75 2637 |  UNI
2290  Maddie Moody              =  -1.24      192  |   +0.03 1503 |   -1.27 2739 |   -5.63 1923 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Breaunna Ward             =  -1.25      131  |   -1.43 2745 |   +0.18 1379 |   -8.42 2140 |  FIU
2292  Kiyah Lewis               =  -1.25      104  |   -0.78 2278 |   -0.47 2084 |   -3.53 1766 |  Ga. Southern
2293  Maddie Heiss              =  -1.25      314  |   -0.09 1627 |   -1.16 2663 |  -13.11 2441 |  Wofford
2294  Faith Acker               =  -1.25      145  |   -0.38 1918 |   -0.87 2439 |  -12.20 2390 |  SFA
2295  Ryiah Wilson              =  -1.26      136  |   -1.39 2723 |   +0.13 1448 |  -10.96 2302 |  Winthrop
2296  NyAsia McKelvey           =  -1.26      205  |   -1.96 2979 |   +0.70  883 |  -11.66 2349 |  Central Conn. St.
2297  Jalyn Brown               =  -1.26      253  |   +0.34 1229 |   -1.60 2900 |   -2.60 1700 |  UT Arlington
2298  Laila Tull                =  -1.26      177  |   -1.15 2555 |   -0.11 1693 |  -17.36 2658 |  Gardner-Webb
2299  Amijah Price              =  -1.26      209  |   -0.19 1719 |   -1.07 2603 |   -3.37 1749 |  Louisiana
2300  Kensley Feltner           =  -1.27      343  |   -0.02 1557 |   -1.25 2718 |  -12.78 2423 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Mikaylah Manley           =  -1.27      111  |   -0.59 2113 |   -0.69 2284 |   -8.34 2133 |  Louisiana
2302  Caydence Hadley           =  -1.27      326  |   +0.48 1126 |   -1.76 2961 |   +0.48 1461 |  Siena
2303  Kendall Eddy              =  -1.27      279  |   -0.50 2043 |   -0.77 2366 |   -8.01 2112 |  Holy Cross
2304  Alejandra Rioja           =  -1.28      146  |   +0.30 1259 |   -1.58 2888 |  -22.83 2874 |  Niagara
2305  Taryn Bond                =  -1.28      149  |   -1.24 2623 |   -0.04 1629 |  -12.38 2395 |  Hawaii
2306  Keandra Koorits           =  -1.28      185  |   -0.26 1781 |   -1.02 2566 |   -1.99 1658 |  Pepperdine
2307  Bojana Radnjic            =  -1.28      221  |   -1.74 2894 |   +0.46 1114 |   -1.11 1589 |  Idaho St.
2308  Abby Duchscherer          =  -1.29      102  |   -0.40 1946 |   -0.88 2450 |  -19.84 2769 |  North Dakota
2309  Mahaila Harrison          =  -1.29      302  |   -0.06 1600 |   -1.22 2706 |   -8.93 2177 |  Nevada
2310  Allie Roden               =  -1.30       92  |   -0.26 1788 |   -1.04 2580 |   +0.78 1427 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Jenna Hopp                =  -1.30      149  |   -1.09 2504 |   -0.22 1827 |   -3.08 1728 |  South Dakota
2312  Ari Mason                 =  -1.31      118  |   -0.39 1933 |   -0.91 2472 |  -22.01 2837 |  LSU New Orleans
2313  Cire Worley               =  -1.31      210  |   -1.27 2651 |   -0.04 1623 |  -14.32 2501 |  Norfolk St.
2314  Faith Walker              =  -1.31      174  |   -0.22 1754 |   -1.08 2614 |   -9.90 2245 |  Ball St.
2315  Amanda Ajobiewe           =  -1.31      238  |   -0.75 2251 |   -0.56 2179 |   +0.66 1444 |  Georgetown
2316  Violet McNece             =  -1.31      249  |   -1.77 2907 |   +0.46 1107 |  -12.41 2401 |  Lindenwood
2317  Kitali Youmans            =  -1.31      133  |   -1.21 2605 |   -0.10 1684 |  -18.43 2701 |  Chicago St.
2318  Laryn Scott               =  -1.31      220  |   -0.81 2307 |   -0.50 2113 |   -4.12 1817 |  Nicholls
2319  Liz Murphy                =  -1.31       88  |   -0.20 1734 |   -1.11 2631 |   -7.59 2081 |  UT Arlington
2320  Maci Rhoades              =  -1.31      172  |   -0.59 2120 |   -0.72 2323 |  -15.33 2570 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Bailey Breen              =  -1.32      127  |   -1.19 2590 |   -0.12 1719 |  -17.96 2686 |  Maine
2322  Taylor Spencer            =  -1.32       90  |   -0.03 1568 |   -1.28 2746 |  -13.22 2448 |  Sam Houston
2323  Rania Curry               =  -1.32      146  |   -0.52 2059 |   -0.80 2380 |  -13.76 2479 |  N.C. A&T
2324  Samiya Jones              =  -1.32      133  |   -0.32 1851 |   -1.00 2549 |  -12.09 2383 |  Belmont
2325  Katarina Knezevic         =  -1.32       93  |   -0.76 2261 |   -0.57 2185 |   +0.57 1455 |  VCU
2326  Giselle Eke               =  -1.33      102  |   +0.38 1200 |   -1.70 2937 |  -18.79 2721 |  West Florida
2327  Sanyiah Littlejohn        =  -1.33      128  |   +0.12 1419 |   -1.45 2829 |  -12.52 2409 |  Delaware
2328  Kristian Hieskill         =  -1.33      116  |   -0.22 1756 |   -1.10 2625 |  -17.77 2676 |  Tarleton St.
2329  Aminata Sowe              =  -1.33      269  |   -0.72 2235 |   -0.61 2223 |   -3.38 1751 |  Louisiana
2330  Tiauna King               =  -1.34      188  |   -1.18 2575 |   -0.16 1753 |  -11.45 2338 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Lexi Carnegie             =  -1.34      166  |   -0.73 2239 |   -0.61 2222 |   -1.70 1633 |  Monmouth
2332  Nina Klep                 =  -1.34       98  |   -0.70 2219 |   -0.64 2253 |  -16.76 2639 |  Saint Mary's (CA)
2333  Payton Rechlicz           =  -1.35      346  |   -0.49 2025 |   -0.86 2430 |   -7.89 2102 |  Milwaukee
2334  Joya Crawford             =  -1.35      232  |   -0.14 1676 |   -1.21 2696 |   +0.16 1494 |  Cincinnati
2335  Ellie Taylor              =  -1.35      148  |   -0.20 1726 |   -1.16 2658 |  -13.80 2481 |  Utah Tech
2336  Ongolea Afu               =  -1.35      151  |   +0.01 1520 |   -1.37 2790 |   -1.25 1596 |  West Ga.
2337  Alahnna Simpson           =  -1.36      182  |   -0.17 1705 |   -1.19 2683 |  -17.23 2656 |  Eastern Ill.
2338  Milee Smith               =  -1.36      132  |   -1.10 2512 |   -0.26 1874 |   -4.03 1809 |  Dayton
2339  Laia Izquierdo Altimira   =  -1.36      177  |   -1.53 2808 |   +0.18 1392 |   -7.87 2100 |  Manhattan
2340  Emma Heaney               =  -1.36      129  |   -1.41 2736 |   +0.05 1533 |  -10.17 2260 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Elana Weisman             =  -1.36      267  |   -0.59 2122 |   -0.77 2364 |   -4.07 1810 |  Bucknell
2342  Tatiana Collazo           =  -1.37      155  |   -1.56 2824 |   +0.19 1365 |   -7.74 2087 |  UTEP
2343  Mylee Stiefel             =  -1.37      147  |   -0.80 2301 |   -0.57 2184 |  -11.09 2310 |  Western Ill.
2344  Matilde Motta             =  -1.37      185  |   -1.46 2774 |   +0.10 1488 |  -16.10 2603 |  McNeese
2345  Noa Lopez Tallon          =  -1.37      217  |   -0.69 2207 |   -0.69 2283 |   -5.23 1896 |  UAlbany
2346  Naiya Carney              =  -1.37      152  |   -1.52 2797 |   +0.15 1431 |  -17.06 2649 |  A&M-Corpus Christi
2347  Zhen Verburgt             =  -1.38      226  |   -0.98 2437 |   -0.40 2026 |  -10.72 2294 |  Ball St.
2348  Jordanna Schrecker        =  -1.38      217  |   -1.95 2976 |   +0.56 1010 |  -11.73 2354 |  Sacred Heart
2349  Payton Dulin              =  -1.38      173  |   -0.13 1672 |   -1.25 2722 |  -12.40 2398 |  Quinnipiac
2350  Allison Schwertner        =  -1.38      244  |   -0.65 2167 |   -0.73 2332 |   -7.82 2097 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Olivia Flynn              =  -1.39      215  |   -0.16 1689 |   -1.23 2709 |   -7.42 2068 |  IU Indy
2352  Laura Frances Willis      =  -1.39      161  |   -1.31 2672 |   -0.08 1671 |  -15.20 2562 |  A&M-Corpus Christi
2353  Averie Harding            =  -1.39      152  |   -0.12 1660 |   -1.27 2736 |   -2.43 1690 |  New Hampshire
2354  Teaira Kelley             =  -1.39      327  |   -0.43 1966 |   -0.96 2511 |  -10.72 2293 |  New Haven
2355  Mylee Guinn               =  -1.39      132  |   -1.60 2842 |   +0.21 1340 |   +6.41  961 |  Rice
2356  Sarah Baker               =  -1.39      160  |   -0.92 2390 |   -0.47 2085 |   -4.53 1844 |  Youngstown St.
2357  Juju Leroux               =  -1.39      238  |   -1.21 2603 |   -0.18 1774 |   -8.92 2175 |  Fla. Atlantic
2358  Ella Averill              =  -1.40      174  |   -1.38 2718 |   -0.02 1602 |   -3.83 1788 |  Fordham
2359  MD Ntambue                =  -1.40      306  |   -1.24 2628 |   -0.16 1748 |  -10.49 2278 |  Loyola Chicago
2360  Finley Kennedy            =  -1.40      243  |   -0.40 1944 |   -1.00 2550 |  -14.38 2504 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Maliyah Lofton            =  -1.40      171  |   -1.56 2823 |   +0.15 1418 |   -0.89 1569 |  Mercer
2362  Emily Monson              =  -1.41      194  |   -0.48 2009 |   -0.93 2485 |  -10.55 2286 |  Jacksonville St.
2363  Janette Aarnio            =  -1.41      325  |   +0.36 1212 |   -1.77 2965 |  -14.28 2495 |  UTRGV
2364  Jordan Meulemans          =  -1.41      301  |   -0.07 1612 |   -1.34 2775 |   -5.31 1903 |  Marquette
2365  Kaila Francis             =  -1.41      135  |   -1.65 2859 |   +0.23 1319 |  -13.46 2464 |  Colgate
2366  Kaylee Ward               =  -1.42      163  |   +0.09 1452 |   -1.50 2855 |  -20.83 2798 |  Oral Roberts
2367  Da'Naya Ross              =  -1.42      314  |   +0.62 1022 |   -2.03 3024 |  -17.45 2663 |  Grambling
2368  Rhianna Battles           =  -1.42      142  |   -1.16 2564 |   -0.26 1878 |  -15.64 2580 |  Jackson St.
2369  Alex Brown                =  -1.42      121  |   -1.23 2621 |   -0.19 1796 |   -5.24 1897 |  Stony Brook
2370  Kenaya Klintman           =  -1.43      290  |   -0.90 2378 |   -0.53 2140 |  -16.00 2595 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Tabi Clark                =  -1.43      150  |   -1.86 2952 |   +0.43 1138 |   -8.14 2124 |  Utah Valley
2372  Gloria Tony               =  -1.43      216  |   -1.17 2569 |   -0.26 1882 |   -6.89 2021 |  UNC Greensboro
2373  Erika Mace                =  -1.43      331  |   -0.82 2308 |   -0.62 2230 |  -11.00 2304 |  San Jose St.
2374  Raven Sims                =  -1.43      232  |   +0.95  789 |   -2.38 3098 |  -13.43 2462 |  UT Martin
2375  McKenna Hoyt              =  -1.43       86  |   -0.46 1997 |   -0.97 2526 |  -16.17 2611 |  Longwood
2376  Kaylyn Lelie              =  -1.43       97  |   -1.18 2572 |   -0.26 1875 |  -31.70 3071 |  Bellarmine
2377  Chania Price              =  -1.44      214  |   -0.45 1985 |   -0.98 2536 |   +0.02 1505 |  North Texas
2378  Tali Fa'i                 =  -1.44      132  |   -1.36 2701 |   -0.08 1666 |   -2.79 1708 |  Sacramento St.
2379  Amina Traore              =  -1.44      268  |   -0.17 1709 |   -1.27 2735 |   -4.88 1871 |  Marquette
2380  Riley Stack               =  -1.44      262  |   +0.87  842 |   -2.32 3089 |   -8.40 2138 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Norah Moo                 =  -1.44      228  |   -0.69 2209 |   -0.76 2355 |   -8.91 2173 |  UNLV
2382  Riley Smith               =  -1.45       96  |   -1.66 2867 |   +0.22 1333 |  -27.20 2996 |  Central Mich.
2383  Ni'Rah Clark              =  -1.45      148  |   -0.51 2044 |   -0.94 2494 |  -14.79 2535 |  Eastern Mich.
2384  Anna Lassan               =  -1.45      127  |   -0.63 2152 |   -0.82 2397 |  -10.14 2258 |  Detroit Mercy
2385  Addison Klosterbuer       =  -1.45      160  |   -0.79 2291 |   -0.66 2267 |  -15.20 2564 |  North Dakota
2386  Aeris Macon               =  -1.45      174  |   -1.14 2549 |   -0.31 1923 |  -17.54 2668 |  Grambling
2387  Malohni Warren            =  -1.46      167  |   -1.08 2500 |   -0.38 2005 |  -17.16 2654 |  CSU Bakersfield
2388  Meg Lucas                 =  -1.46      347  |   -0.50 2039 |   -0.96 2517 |   -9.25 2201 |  Buffalo
2389  Jolie Mantz               =  -1.46      174  |   -1.38 2717 |   -0.08 1669 |  -12.40 2399 |  South Alabama
2390  Leyla Minor               =  -1.46      216  |   -1.19 2584 |   -0.27 1892 |   -6.66 2003 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Jalei Pillow              =  -1.46      230  |   +0.17 1369 |   -1.64 2914 |   -9.43 2211 |  FGCU
2392  Liana Salamone            =  -1.47      287  |   -1.01 2454 |   -0.45 2069 |  -10.72 2292 |  Central Conn. St.
2393  Jazlyn Powell             =  -1.47       88  |   -0.61 2137 |   -0.85 2424 |  -21.41 2824 |  Lindenwood
2394  Tamia King                =  -1.47       83  |   -0.22 1752 |   -1.25 2719 |   +2.87 1248 |  Houston
2395  Summer Faleafa            =  -1.47      226  |   -1.49 2786 |   +0.02 1566 |  -10.08 2256 |  ULM
2396  Chelsea Dike              =  -1.47       93  |   -1.14 2541 |   -0.33 1950 |  -15.65 2581 |  East Carolina
2397  Maleyni Tolliver          =  -1.47      180  |   -0.49 2021 |   -0.99 2539 |  -15.82 2589 |  San Jose St.
2398  Shariah Baynes            =  -1.48      199  |   -0.92 2393 |   -0.55 2167 |   +0.68 1442 |  UMBC
2399  Sophia Rampulla           =  -1.48      113  |   -0.38 1920 |   -1.10 2618 |  -14.31 2500 |  Milwaukee
2400  Zia-Daye Anderson         =  -1.48      279  |   +0.11 1426 |   -1.59 2894 |   -3.27 1737 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Evelyn Freeman            =  -1.48      176  |   -0.43 1967 |   -1.05 2587 |  -10.75 2295 |  Tennessee Tech
2402  Carley Hamilton           =  -1.48      132  |   -0.12 1658 |   -1.36 2789 |  -21.52 2826 |  McNeese
2403  Kendall Lacoste           =  -1.48      117  |   -0.92 2391 |   -0.56 2178 |  -17.87 2681 |  West Florida
2404  Savannah Stoker           =  -1.49      253  |   +1.06  721 |   -2.55 3112 |  -12.02 2373 |  Utah Tech
2405  Tasha Chudy               =  -1.49      164  |   +0.26 1294 |   -1.75 2954 |  -14.05 2487 |  Lafayette
2406  Autumn Simon              =  -1.49      132  |   -1.67 2869 |   +0.18 1376 |  -24.27 2924 |  Delaware St.
2407  Macy Wike                 =  -1.49      113  |   +0.04 1490 |   -1.53 2867 |   -7.23 2051 |  USC Upstate
2408  Alli Harness              =  -1.49      104  |   -1.16 2561 |   -0.34 1955 |  -11.15 2314 |  Western Mich.
2409  Graecyn Parahi            =  -1.50      205  |   -1.19 2579 |   -0.31 1928 |  -14.91 2542 |  UC Riverside
2410  Kourtney Grossman         =  -1.50      217  |   -0.54 2067 |   -0.96 2519 |   -1.24 1595 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Kamrah Banks              =  -1.50      118  |   -1.53 2802 |   +0.03 1554 |  -21.34 2822 |  Penn St.
2412  Emma Kirby                =  -1.50      226  |   -1.11 2524 |   -0.39 2014 |  -10.94 2301 |  Sacred Heart
2413  Makayla Minshall          =  -1.50      162  |   -0.55 2083 |   -0.95 2501 |  -18.20 2696 |  Queens (NC)
2414  Katie Duncan              =  -1.50      184  |   -0.65 2166 |   -0.86 2429 |  -11.12 2313 |  New Mexico
2415  Allison Clarke            =  -1.50      253  |   +0.63 1011 |   -2.13 3052 |   -1.12 1591 |  LMU (CA)
2416  Mya Zaccagnini            =  -1.50      148  |   +0.21 1336 |   -1.71 2943 |  -12.14 2386 |  Iona
2417  Emmanuelle Kaldjob        =  -1.51      147  |   -0.88 2362 |   -0.62 2233 |  -24.46 2931 |  Chicago St.
2418  Evangelia Paulk           =  -1.51      104  |   -0.21 1739 |   -1.29 2750 |   -0.01 1506 |  Iowa St.
2419  Noelia Mourino            =  -1.51      145  |   -0.96 2415 |   -0.55 2165 |   -1.84 1645 |  San Francisco
2420  Anyra Wilson              =  -1.51      286  |   -1.08 2501 |   -0.43 2050 |   -4.82 1868 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Nevaeh Williams           =  -1.51      190  |   -1.53 2809 |   +0.02 1557 |  -20.91 2804 |  Central Mich.
2422  Hannah Moss               =  -1.52      163  |   -0.14 1678 |   -1.37 2792 |   +0.26 1486 |  Western Caro.
2423  Tyra Robinson             =  -1.52      151  |   -1.30 2670 |   -0.21 1821 |  -11.48 2343 |  SIUE
2424  Sydnie Rodriguez          =  -1.52      255  |   -0.77 2274 |   -0.74 2348 |  -11.61 2348 |  San Jose St.
2425  Kaylani Polk              =  -1.52      195  |   -0.61 2133 |   -0.91 2468 |  -15.99 2594 |  UC Riverside
2426  Monica Williams           =  -1.52      160  |   -2.40 3097 |   +0.88  739 |   -8.97 2180 |  Ohio
2427  Madison Davis             =  -1.52      282  |   -0.35 1890 |   -1.17 2667 |   -5.88 1948 |  Western Ill.
2428  Mya Cotto                 =  -1.53      280  |   -1.63 2852 |   +0.11 1478 |  -13.00 2434 |  Little Rock
2429  Catalina Roco             =  -1.53       87  |   -1.44 2760 |   -0.08 1672 |  -21.89 2832 |  Utah St.
2430  Brenae Jones-Grant        =  -1.53      176  |   -1.55 2815 |   +0.02 1561 |  -14.45 2514 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jovana Spasovski          =  -1.53      119  |   -1.53 2804 |   +0.00 1587 |  -19.57 2758 |  Tarleton St.
2432  Genesis Harris            =  -1.53      173  |   -1.68 2872 |   +0.15 1425 |  -16.14 2605 |  Tennessee St.
2433  Kennedi Alexander         =  -1.53      205  |   -0.27 1796 |   -1.27 2733 |  -12.78 2424 |  Lamar University
2434  Mecca Alexander           =  -1.53      121  |   -0.97 2427 |   -0.56 2183 |  -23.80 2903 |  Cal Poly
2435  Peyton Bradley            =  -1.54      186  |   -0.48 2018 |   -1.05 2589 |   -8.02 2113 |  UAB
2436  Laniah Davis              =  -1.54      134  |   -1.13 2536 |   -0.41 2031 |  -11.42 2335 |  NIU
2437  Stella Sgro               =  -1.54      104  |   -1.32 2679 |   -0.22 1833 |  -28.45 3023 |  Wagner
2438  Ashari Cassell            =  -1.54      148  |   -0.46 1995 |   -1.08 2608 |  -11.02 2307 |  Cal St. Fullerton
2439  Breayah Jefferson         =  -1.55      118  |   -0.49 2022 |   -1.06 2597 |  -24.01 2913 |  Morehead St.
2440  Mya Alston                =  -1.55      128  |   -0.56 2088 |   -0.99 2543 |  -13.14 2444 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jenna Twedt               =  -1.55      209  |   +0.26 1298 |   -1.80 2973 |  -21.21 2816 |  UNI
2442  Yolanda Floyd             =  -1.55      204  |   -0.62 2139 |   -0.94 2488 |  -16.54 2632 |  Presbyterian
2443  Ana Zesati                =  -1.55      178  |   -0.54 2070 |   -1.01 2558 |  -10.18 2261 |  Manhattan
2444  Kristina Rakotobe         =  -1.55      202  |   -0.97 2425 |   -0.58 2197 |   -7.37 2065 |  UNC Greensboro
2445  Kiera Neal                =  -1.55      122  |   -1.35 2698 |   -0.20 1803 |   -4.48 1838 |  Bethune-Cookman
2446  Grecia Ferrer Leal        =  -1.55      311  |   -2.54 3109 |   +0.99  660 |   -4.60 1850 |  FIU
2447  Haya Abdel Aal            =  -1.56      120  |   -1.33 2686 |   -0.23 1839 |  -28.06 3019 |  Bellarmine
2448  Audrey Chen               =  -1.56      196  |   -0.61 2136 |   -0.95 2495 |   -9.98 2248 |  Cornell
2449  Olivia Austin             =  -1.56      213  |   -2.28 3080 |   +0.72  868 |   -1.77 1637 |  Dartmouth
2450  Valerie Norwood           =  -1.56      114  |   -1.29 2660 |   -0.28 1899 |  -13.41 2459 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  LAKIARA ALEXANDER         =  -1.57      254  |   -0.89 2368 |   -0.67 2278 |  -13.37 2456 |  Tennessee St.
2452  Stephanie Utomi           =  -1.57      276  |   -1.38 2716 |   -0.19 1791 |   -4.54 1847 |  Detroit Mercy
2453  Talia Kemp                =  -1.57      262  |   -0.83 2322 |   -0.74 2343 |  -13.73 2475 |  Little Rock
2454  Elise Hill                =  -1.58      183  |   -2.07 3018 |   +0.49 1080 |   -3.57 1767 |  SMU
2455  Evelini Smith             =  -1.58      145  |   +0.46 1139 |   -2.03 3025 |   -6.34 1982 |  Oregon St.
2456  Molly Joyce               =  -1.58      296  |   -1.22 2607 |   -0.36 1993 |   +0.51 1460 |  South Dakota
2457  Paris Bass                =  -1.58      112  |   -1.74 2896 |   +0.17 1402 |  -20.73 2795 |  Chicago St.
2458  Mani Piljevic             =  -1.58      223  |   -0.86 2347 |   -0.72 2316 |   -9.00 2183 |  Fla. Atlantic
2459  Presly Samz               =  -1.58      138  |   -1.28 2654 |   -0.31 1921 |  -18.82 2724 |  Lipscomb
2460  Carlotta Cocuzza          =  -1.58      164  |   -0.62 2140 |   -0.97 2520 |   -9.76 2237 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Laynee Torres-Kahapea     =  -1.59      299  |   -0.86 2346 |   -0.73 2326 |  -15.76 2587 |  Portland St.
2462  Ashley Buragas            =  -1.59      224  |   -0.64 2160 |   -0.95 2503 |  -15.20 2563 |  Le Moyne
2463  Riley Milausnic           =  -1.59      113  |   -1.57 2831 |   -0.02 1605 |  -18.15 2694 |  UNC Asheville
2464  Jenna Van Schaik          =  -1.59       82  |   -0.80 2304 |   -0.79 2374 |   -1.90 1650 |  Illinois St.
2465  Kayla Stidham             =  -1.59      119  |   -0.90 2376 |   -0.69 2288 |   -5.64 1924 |  Bowling Green
2466  Liv Blomkvist             =  -1.59      192  |   -1.11 2522 |   -0.49 2104 |  -14.81 2537 |  Wyoming
2467  Braylee Winfrey           =  -1.60      232  |   -0.58 2105 |   -1.02 2565 |  -11.72 2353 |  SFA
2468  Desi Taylor               =  -1.60      205  |   -1.02 2461 |   -0.58 2190 |  -20.41 2787 |  UMES
2469  Lexi Primus               =  -1.60      225  |   -0.34 1881 |   -1.25 2729 |  -16.04 2597 |  Lipscomb
2470  Fantasia James            =  -1.60      178  |   -1.51 2795 |   -0.09 1676 |  -10.26 2265 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Ryan Oldaker              =  -1.60      218  |   -1.38 2713 |   -0.22 1832 |   -8.51 2145 |  Marist
2472  Inés Monteagudo           =  -1.60      133  |   +0.04 1489 |   -1.64 2918 |  -12.61 2414 |  Boston U.
2473  MG Talle                  =  -1.60      243  |   -1.53 2806 |   -0.07 1661 |   -4.48 1839 |  Dayton
2474  Dakota Alston             =  -1.60       96  |   -1.14 2545 |   -0.46 2076 |  -29.49 3043 |  Morgan St.
2475  Emilie Sorensen           =  -1.60      285  |   -1.06 2486 |   -0.55 2154 |   -6.09 1966 |  NIU
2476  Shaneka Campbell          =  -1.61       91  |   -0.10 1650 |   -1.50 2854 |   -5.64 1926 |  Richmond
2477  Keira Hudson              =  -1.61      206  |   -1.44 2753 |   -0.17 1759 |   -5.70 1932 |  USC Upstate
2478  Carley Voce               =  -1.61       95  |   -1.39 2728 |   -0.21 1824 |  -17.82 2679 |  Lafayette
2479  Audrey Bhesania           =  -1.61      186  |   -1.26 2642 |   -0.35 1978 |  -14.84 2538 |  Saint Mary's (CA)
2480  Jesstynie Scott           =  -1.61      215  |   -1.16 2568 |   -0.45 2058 |   -9.13 2194 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kimora Berry              =  -1.61      122  |   -0.59 2124 |   -1.02 2564 |  -20.88 2802 |  Niagara
2482  Constanza Aravena         =  -1.62      162  |   -1.07 2493 |   -0.55 2152 |  -13.69 2473 |  Valparaiso
2483  Kailey Starks             =  -1.62      200  |   -0.42 1958 |   -1.20 2692 |   -7.72 2085 |  Western Mich.
2484  Anna Campanelli           =  -1.63      176  |   -2.11 3025 |   +0.48 1093 |  -18.77 2717 |  Kent St.
2485  Kayla Solomon             =  -1.63      299  |   -1.20 2594 |   -0.43 2051 |   -1.58 1622 |  UMass Lowell
2486  Anise Geiger              =  -1.63      133  |   +0.66  982 |   -2.29 3083 |  -30.43 3054 |  Delaware St.
2487  Na-kyah Williams          =  -1.63      188  |   -1.97 2989 |   +0.34 1226 |  -13.08 2438 |  Central Conn. St.
2488  Madison Bob               =  -1.63      212  |   -0.25 1779 |   -1.38 2793 |   -3.68 1776 |  George Mason
2489  Devyn Quigley             =  -1.64      333  |   +0.11 1424 |   -1.75 2960 |  -16.82 2642 |  Penn St.
2490  Gentry Baldwin            =  -1.64      351  |   -0.10 1648 |   -1.54 2869 |  -17.82 2680 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Ava Miller                =  -1.65      104  |   -2.15 3040 |   +0.51 1059 |   -7.20 2047 |  South Dakota
2492  Taylor Johnson            =  -1.65      134  |   -1.02 2460 |   -0.63 2243 |  -23.78 2900 |  Central Mich.
2493  Sini Luukkonen            =  -1.66      277  |   -0.36 1895 |   -1.30 2755 |  -15.01 2550 |  Kent St.
2494  Nandinkhusel Nyamjav      =  -1.66      280  |   +0.04 1500 |   -1.70 2936 |  -15.14 2558 |  Tennessee St.
2495  Nyaluak Dak               =  -1.66      146  |   -0.72 2234 |   -0.94 2493 |  -14.81 2536 |  Omaha
2496  Cassidy Gladney           =  -1.66      189  |   -0.48 2016 |   -1.18 2679 |  -15.07 2553 |  Jackson St.
2497  Alanah Pooler             =  -1.66      161  |   -0.97 2429 |   -0.69 2291 |  -17.64 2670 |  Alabama St.
2498  Cristina Jones            =  -1.66      322  |   -0.26 1790 |   -1.40 2810 |   -3.51 1765 |  Seattle U
2499  Caroline Thiel            =  -1.66       83  |   -0.73 2242 |   -0.93 2486 |  -15.02 2552 |  Charlotte
2500  Eva Love                  =  -1.67      152  |   -1.19 2578 |   -0.48 2098 |   -4.39 1833 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Hailee Brennen            =  -1.67       99  |   -0.86 2340 |   -0.81 2391 |  -13.11 2439 |  IU Indy
2502  Lilly Amor                =  -1.68      257  |   +1.10  697 |   -2.77 3129 |   -2.32 1679 |  San Diego
2503  Taliah Martin             =  -1.68       95  |   -1.15 2551 |   -0.53 2145 |  -21.68 2830 |  Troy
2504  Lily Espelet              =  -1.68      248  |   -0.58 2110 |   -1.10 2620 |  -13.42 2460 |  UT Martin
2505  Charlotte Abraham         =  -1.68      289  |   -1.01 2456 |   -0.67 2271 |  -10.29 2266 |  Washington St.
2506  Zoie Lofton               =  -1.68       91  |   -1.10 2513 |   -0.58 2195 |  -27.51 3009 |  Stetson
2507  Denika Lightbourne        =  -1.69      256  |   -0.66 2176 |   -1.03 2572 |   -8.19 2126 |  FGCU
2508  N'Kiyah Burge             =  -1.69      108  |   -0.98 2438 |   -0.71 2308 |  -18.05 2688 |  UIW
2509  Olivia Smith              =  -1.69      308  |   -1.28 2656 |   -0.41 2035 |   -8.09 2122 |  IU Indy
2510  Meegan Fahy               =  -1.69      266  |   -0.74 2244 |   -0.96 2510 |   -3.91 1799 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jana Nogues               =  -1.69      308  |   -1.35 2695 |   -0.34 1967 |  -11.75 2355 |  Valparaiso
2512  Jessica Borders           =  -1.70       98  |   -0.86 2345 |   -0.84 2410 |  -22.36 2858 |  UTRGV
2513  Olivia Grgicevich Lassey  =  -1.70      257  |   -1.15 2554 |   -0.55 2164 |   -8.71 2157 |  Manhattan
2514  Aina Perez Mesquida       =  -1.71      198  |   -1.31 2675 |   -0.40 2023 |   -8.06 2118 |  Rider
2515  Chazlyn Dettor            =  -1.71      158  |   -1.02 2463 |   -0.69 2286 |  -16.54 2631 |  UTRGV
2516  Julia Hall                =  -1.71      270  |   -0.46 1992 |   -1.25 2724 |   -8.62 2151 |  IU Indy
2517  Leila Nunez               =  -1.72      342  |   -1.18 2574 |   -0.54 2150 |  -11.90 2366 |  LIU
2518  Karson Martin             =  -1.72      349  |   -0.39 1931 |   -1.33 2766 |   -7.47 2072 |  Tennessee Tech
2519  Zoe Richardson            =  -1.72      113  |   -1.73 2892 |   +0.01 1568 |  -12.48 2405 |  USC Upstate
2520  Dylan Swindle             =  -1.72      239  |   +0.24 1307 |   -1.97 3013 |   -8.03 2116 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Ava Lamonica              =  -1.73      378  |   -1.41 2737 |   -0.31 1932 |   -9.73 2234 |  Buffalo
2522  Senoj Jones               =  -1.73      280  |   -1.79 2914 |   +0.06 1528 |  -12.52 2411 |  Little Rock
2523  Jayci Allen               =  -1.73      271  |   -0.31 1836 |   -1.42 2816 |   -3.33 1741 |  Indiana St.
2524  Paulina Reichenauer       =  -1.73       95  |   -1.12 2529 |   -0.61 2221 |  -19.21 2735 |  Queens (NC)
2525  Mildred Dibua             =  -1.74      262  |   -0.90 2379 |   -0.83 2405 |   -6.75 2014 |  East Carolina
2526  Brooke Murrell            =  -1.74      233  |   -1.02 2462 |   -0.72 2314 |  -17.40 2660 |  Denver
2527  Aaliyah Gayles            =  -1.74      278  |   -0.36 1897 |   -1.38 2795 |  -19.26 2738 |  Utah St.
2528  Mariah Reed-Jones         =  -1.74      159  |   -1.32 2677 |   -0.43 2047 |  -20.88 2801 |  Mississippi Val.
2529  Kate McGinnis             =  -1.75      155  |   +0.14 1396 |   -1.89 2995 |  -14.14 2491 |  Belmont
2530  Diana Szakolczi           =  -1.75      210  |   -0.84 2327 |   -0.91 2466 |  -24.32 2926 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Yasmine Djibril           =  -1.75      224  |   -1.87 2954 |   +0.12 1467 |   -9.03 2185 |  Canisius
2532  Amber Furch               =  -1.76      124  |   -0.71 2231 |   -1.04 2582 |  -24.10 2916 |  Long Beach St.
2533  Jolie Bonderer            =  -1.76      203  |   -1.91 2967 |   +0.16 1415 |  -20.55 2792 |  Southeast Mo. St.
2534  Makylah Moore             =  -1.77      289  |   -0.40 1937 |   -1.37 2791 |  -18.85 2725 |  UMES
2535  Madeline Gibbs            =  -1.77      148  |   +0.02 1515 |   -1.79 2971 |   -5.12 1884 |  Eastern Wash.
2536  MADDIE.PENNEY             =  -1.77      231  |   -0.67 2192 |   -1.10 2619 |  -14.40 2507 |  UT Martin
2537  Mason Borcherding         =  -1.78      127  |   -1.02 2457 |   -0.76 2362 |   -8.73 2158 |  Boise St.
2538  Paula Acin                =  -1.78      144  |   -2.20 3061 |   +0.41 1154 |  -10.05 2255 |  FIU
2539  Mathis Dritz              =  -1.78       89  |   -0.93 2397 |   -0.85 2422 |  -12.52 2410 |  Columbia
2540  Kennedy Horton            =  -1.79      137  |   -0.53 2065 |   -1.26 2732 |  -20.10 2776 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Trista Whitney            =  -1.80       96  |   -0.29 1810 |   -1.51 2859 |  -23.29 2889 |  UMES
2542  Lana Korićanac            =  -1.80      113  |   -1.14 2548 |   -0.66 2257 |  -17.79 2678 |  Eastern Ill.
2543  Taler Thornton            =  -1.80      201  |   -1.15 2557 |   -0.65 2256 |  -15.00 2549 |  Jackson St.
2544  Jayden Terry              =  -1.80      252  |   +0.50 1111 |   -2.30 3086 |  -16.03 2596 |  Wright St.
2545  Zoe Mesuch                =  -1.81      358  |   +0.17 1371 |   -1.98 3014 |   -7.26 2053 |  Navy
2546  Karly Fischer             =  -1.81      213  |   -1.47 2778 |   -0.33 1952 |   -9.88 2243 |  Marist
2547  Liem Bastekar             =  -1.81       88  |   -1.19 2581 |   -0.62 2232 |  -29.75 3046 |  Niagara
2548  Keiryn McGuff             =  -1.81       93  |   -1.00 2450 |   -0.80 2384 |   -6.28 1979 |  San Francisco
2549  Hailey Jackson            =  -1.81      229  |   -0.64 2162 |   -1.17 2669 |   -6.41 1990 |  UAB
2550  Rylie Beers               =  -1.81      116  |   -1.62 2848 |   -0.19 1789 |  -19.32 2743 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Missy Nuku                =  -1.81      197  |   -2.25 3069 |   +0.43 1136 |  -13.64 2471 |  Sacred Heart
2552  Rebecca Moors             =  -1.82      231  |   -0.36 1904 |   -1.45 2831 |  -11.23 2322 |  Hawaii
2553  Katie Criswell            =  -1.82      218  |   -1.07 2497 |   -0.75 2352 |  -12.99 2432 |  Belmont
2554  Dru Carlton               =  -1.82      265  |   +1.03  737 |   -2.86 3134 |  -23.07 2880 |  Morgan St.
2555  Pearson McVay             =  -1.83      114  |   -1.75 2898 |   -0.08 1668 |  -22.22 2851 |  Little Rock
2556  Kayla Lorenz              =  -1.83      221  |   -0.85 2336 |   -0.97 2530 |  -13.14 2443 |  San Jose St.
2557  Chrishawn Coleman         =  -1.83      295  |   -0.43 1968 |   -1.40 2804 |  -15.75 2586 |  Kansas City
2558  Charlotte Adams-Lopez     =  -1.83      323  |   -0.34 1877 |   -1.49 2846 |   -6.35 1983 |  Brown
2559  Rachel Griffin            =  -1.83      111  |   -1.47 2776 |   -0.36 1989 |  -23.61 2896 |  Alabama St.
2560  Saniah Tyler              =  -1.84      225  |   -1.73 2891 |   -0.10 1689 |  -14.42 2511 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Nykira Arrington          =  -1.84      115  |   -1.44 2750 |   -0.40 2027 |  -18.76 2716 |  Queens (NC)
2562  Lexi Castator             =  -1.84      210  |   -0.38 1915 |   -1.46 2836 |   -5.62 1922 |  USC Upstate
2563  Monet Witherspoon         =  -1.84       87  |   -1.10 2515 |   -0.74 2341 |  -14.67 2527 |  Brown
2564  Page Greenburg            =  -1.84      148  |   -0.65 2164 |   -1.20 2689 |   -7.16 2043 |  Robert Morris
2565  Petra Bozan               =  -1.84      301  |   -0.03 1564 |   -1.81 2978 |  -16.46 2624 |  Penn St.
2566  Riley Rismiller           =  -1.84      202  |   -0.72 2233 |   -1.12 2641 |  -18.80 2723 |  Kent St.
2567  Leah Middleton            =  -1.84      342  |   -0.34 1872 |   -1.51 2858 |   -6.63 2001 |  NIU
2568  Eszter Turi               =  -1.85      127  |   -0.88 2360 |   -0.97 2523 |  -28.94 3032 |  Saint Peter's
2569  Marckalia Celestine       =  -1.85      145  |   -1.71 2886 |   -0.14 1730 |   -7.98 2111 |  North Ala.
2570  Angie Smith               =  -1.86      205  |   -1.45 2766 |   -0.40 2029 |  -13.88 2482 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Rosalie Mercille          =  -1.86      288  |   -0.11 1651 |   -1.75 2959 |  -12.07 2379 |  Loyola Chicago
2572  Kateri Poole              =  -1.86      151  |   -1.32 2676 |   -0.54 2151 |   +2.96 1242 |  Arkansas
2573  Kamryn Grant              =  -1.86      205  |   -1.34 2690 |   -0.52 2130 |  -16.83 2644 |  Florida A&M
2574  Riley Stoker              =  -1.86      106  |   -0.31 1839 |   -1.55 2876 |  -12.14 2387 |  App State
2575  Cece Bonner               =  -1.86      228  |   -0.48 2012 |   -1.38 2794 |  -12.12 2384 |  Oakland
2576  Ciona Wells               =  -1.86      179  |   -1.89 2963 |   +0.03 1548 |  -16.08 2600 |  North Dakota
2577  Carla Baguda              =  -1.87      113  |   -1.81 2933 |   -0.05 1637 |  -22.43 2864 |  Samford
2578  Mya Crawford              =  -1.87      236  |   -0.98 2442 |   -0.88 2452 |  -12.99 2431 |  Drake
2579  Olivia Young              =  -1.87      376  |   -1.59 2841 |   -0.27 1895 |   -5.69 1930 |  Brown
2580  Feryal Defne Atli         =  -1.87      223  |   +0.18 1359 |   -2.05 3029 |   -9.46 2215 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Layke Fields              =  -1.87      139  |   -2.27 3074 |   +0.40 1172 |   -9.44 2212 |  Mercyhurst
2582  Alondra Lizama            =  -1.87       90  |   -0.30 1823 |   -1.58 2890 |  -29.29 3040 |  Northern Ariz.
2583  Kaylin Jackson            =  -1.88      168  |   -1.75 2900 |   -0.12 1721 |   -4.12 1816 |  SMU
2584  Kennedy Moore             =  -1.89       96  |   -0.94 2401 |   -0.95 2499 |  -22.27 2853 |  Montana
2585  Jessica Woods             =  -1.89      297  |   -0.66 2181 |   -1.23 2708 |  -14.01 2486 |  Campbell
2586  Maya Zilbershlag          =  -1.89      139  |   -1.30 2664 |   -0.59 2205 |   -4.16 1821 |  Purdue
2587  Alexis Davis              =  -1.89      149  |   -2.14 3037 |   +0.25 1293 |  -17.54 2667 |  Norfolk St.
2588  Emily VanTimmeren         =  -1.89      136  |   -1.04 2474 |   -0.85 2427 |  -12.00 2372 |  Western Mich.
2589  Hana Predojevic           =  -1.90      250  |   +0.39 1195 |   -2.28 3079 |  -15.69 2585 |  Campbell
2590  Danijela Kujovic          =  -1.90      158  |   -0.46 1996 |   -1.44 2820 |  -22.32 2855 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Avery Knapp               =  -1.90      126  |   -0.87 2354 |   -1.03 2575 |  -25.00 2949 |  Cal Poly
2592  Brenna Rucker             =  -1.90      260  |   -1.73 2889 |   -0.18 1767 |  -14.33 2502 |  Lindenwood
2593  Kayla Hopson              =  -1.90      234  |   -0.89 2367 |   -1.01 2555 |  -11.78 2358 |  Quinnipiac
2594  Claudia Crespo Sanchez    =  -1.91      161  |   -1.16 2565 |   -0.74 2347 |  -25.46 2964 |  Merrimack
2595  Amaya Harris              =  -1.91      227  |   -0.97 2434 |   -0.93 2487 |  -24.36 2928 |  N.C. Central
2596  Anna Becker               =  -1.91      252  |   -1.30 2668 |   -0.60 2215 |  -10.44 2273 |  Drake
2597  Mariah Jones              =  -1.91       96  |   -1.39 2722 |   -0.52 2132 |  -25.94 2976 |  Delaware St.
2598  Makayla Roberson          =  -1.91      238  |   -1.25 2632 |   -0.67 2269 |  -14.34 2503 |  Samford
2599  London Gamble             =  -1.91      194  |   -1.27 2653 |   -0.64 2247 |  -16.76 2638 |  UC Riverside
2600  Ophir Weintraub           =  -1.91      145  |   -1.84 2942 |   -0.07 1664 |  -25.04 2953 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Kailani Merrell           =  -1.91      120  |   -1.74 2895 |   -0.17 1764 |   -8.92 2174 |  George Mason
2602  Avani Tella               =  -1.91      138  |   -2.50 3107 |   +0.58  993 |   -6.22 1974 |  Mercer
2603  Mikayla Parks             =  -1.92      268  |   -0.04 1574 |   -1.88 2994 |   +4.50 1114 |  Kansas St.
2604  Megan Campbell            =  -1.92      115  |   +0.10 1438 |   -2.02 3019 |  -16.39 2618 |  Wright St.
2605  Hannah Richardson         =  -1.92      110  |   -0.42 1954 |   -1.50 2853 |  -23.83 2906 |  Lipscomb
2606  Kayla Lee                 =  -1.92      105  |   -0.87 2352 |   -1.06 2591 |  -11.10 2311 |  Bethune-Cookman
2607  Lexi Salazar              =  -1.93      221  |   -0.35 1889 |   -1.57 2887 |  -11.45 2340 |  American
2608  Arlisha Boston            =  -1.93       99  |   -1.19 2588 |   -0.74 2336 |  -18.33 2700 |  Hampton
2609  Niylia Wilkins            =  -1.93       96  |   -1.05 2482 |   -0.88 2446 |  -25.10 2956 |  Norfolk St.
2610  Ashanti Dias              =  -1.93      173  |   -0.97 2431 |   -0.96 2516 |  -22.53 2869 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Kelsey Langston           =  -1.94      230  |   -2.18 3055 |   +0.24 1303 |  -11.69 2351 |  Cornell
2612  Brooklin Dailey           =  -1.94      231  |   -1.44 2755 |   -0.51 2119 |  -10.41 2271 |  Drake
2613  Ebba Zalamans             =  -1.95      162  |   -0.77 2270 |   -1.18 2677 |  -18.60 2707 |  West Florida
2614  Isis Johnson-Musah        =  -1.95      175  |   -1.11 2523 |   -0.84 2409 |   -9.89 2244 |  Charlotte
2615  Ndeye Sokhna Konteye      =  -1.95       87  |   -1.34 2691 |   -0.61 2218 |  -16.16 2610 |  Bethune-Cookman
2616  Paige Lofing              =  -1.95      166  |   -0.60 2126 |   -1.36 2784 |  -13.76 2477 |  Montana
2617  Atreonia Garner           =  -1.96      110  |   -1.64 2855 |   -0.32 1938 |  -22.14 2845 |  Little Rock
2618  Shayla Cordis             =  -1.96      124  |   -1.11 2525 |   -0.84 2416 |  -24.97 2948 |  Northern Ariz.
2619  Sara Menendez             =  -1.96      103  |   -0.66 2180 |   -1.30 2756 |  -22.79 2873 |  Gardner-Webb
2620  Jesslynn Jalomo           =  -1.96      165  |   -0.90 2377 |   -1.06 2596 |  -14.84 2539 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Tuana Coskun              =  -1.96      266  |   -1.55 2814 |   -0.42 2039 |   -8.40 2139 |  East Carolina
2622  Raimi McCrary             =  -1.96       84  |   +0.16 1377 |   -2.13 3050 |   -9.48 2217 |  Abilene Christian
2623  Rayne Durant              =  -1.97      249  |   -1.40 2732 |   -0.56 2181 |   -7.09 2036 |  Howard
2624  Chloe Donnell             =  -1.97      200  |   -0.51 2054 |   -1.45 2830 |  -23.96 2911 |  Northwestern St.
2625  Zoe Guice                 =  -1.97      240  |   -0.67 2196 |   -1.30 2752 |  -18.44 2702 |  Eastern Mich.
2626  Kylie Morris              =  -1.97      162  |   -0.75 2253 |   -1.22 2704 |  -16.52 2628 |  LIU
2627  Dalanna Carter            =  -1.97      290  |   -0.46 1990 |   -1.51 2861 |   -8.64 2152 |  Old Dominion
2628  Kailani Lindsey           =  -1.98      174  |   -1.10 2517 |   -0.87 2438 |   -7.19 2046 |  Eastern Ky.
2629  Dylande Innocent          =  -1.98      106  |   -0.17 1706 |   -1.81 2976 |  -23.80 2904 |  Presbyterian
2630  Jaela Smith               =  -1.98      133  |   -0.94 2406 |   -1.03 2576 |  -29.52 3044 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Savannah Rowland          =  -1.98      159  |   -1.58 2832 |   -0.40 2024 |  -31.41 3067 |  Bellarmine
2632  Samaria Taylor            =  -1.98       94  |   -1.50 2792 |   -0.48 2101 |  -29.26 3038 |  Morehead St.
2633  Shaila Forman             =  -1.98      221  |   -0.84 2326 |   -1.14 2654 |  -16.08 2601 |  Lamar University
2634  Londyn Walker             =  -1.99      186  |   -1.33 2681 |   -0.66 2263 |  -18.91 2726 |  Alabama St.
2635  Maya Anderson             =  -1.99      236  |   -1.29 2662 |   -0.69 2295 |   -8.57 2148 |  Detroit Mercy
2636  Yonta Vaughn              =  -1.99      280  |   -0.51 2051 |   -1.48 2838 |  -29.05 3033 |  Morgan St.
2637  Terren Coffil             =  -1.99      283  |   -0.41 1950 |   -1.58 2891 |  -13.26 2453 |  South Alabama
2638  Sol Depetris              =  -2.00      138  |   -0.18 1718 |   -1.81 2977 |   -9.27 2202 |  Bowling Green
2639  Acacia Hayes              =  -2.00      218  |   -1.52 2801 |   -0.48 2093 |  -22.48 2868 |  Utah St.
2640  Ta'Niyah Davis            =  -2.01       98  |   -0.52 2057 |   -1.49 2844 |  -23.79 2901 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Comari Mitchell           =  -2.01      149  |   -2.37 3094 |   +0.36 1205 |   -9.39 2209 |  Hofstra
2642  Kyra Taylor               =  -2.02       98  |   -1.93 2972 |   -0.09 1681 |  -16.55 2633 |  Winthrop
2643  Azjah Reeves              =  -2.02      175  |   -0.90 2375 |   -1.12 2638 |  -19.83 2768 |  Presbyterian
2644  Laura Di Stefano          =  -2.02      141  |   -2.03 3007 |   +0.01 1574 |   +3.68 1187 |  Tulsa
2645  Ashley Childers           =  -2.02      175  |   -0.97 2435 |   -1.05 2586 |  -11.07 2308 |  Cornell
2646  Fleur Gamal               =  -2.03      195  |   -1.47 2779 |   -0.55 2162 |  -15.02 2551 |  Colgate
2647  Nyah Hardy                =  -2.03      145  |   -1.77 2906 |   -0.26 1868 |  -21.12 2812 |  Eastern Ill.
2648  Yasmeen Brightwell        =  -2.03      119  |   -1.01 2452 |   -1.02 2562 |  -24.05 2914 |  Presbyterian
2649  Nalah Smith               =  -2.03      189  |   -1.76 2904 |   -0.27 1884 |  -12.06 2376 |  Brown
2650  Audia Young               =  -2.03       86  |   -0.49 2030 |   -1.54 2871 |  -19.14 2734 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Kamryn McLaurin           =  -2.03      201  |   -1.73 2890 |   -0.30 1918 |  -19.23 2737 |  UTRGV
2652  Reneyia Pickering         =  -2.04      223  |   -0.60 2125 |   -1.44 2821 |  -11.20 2318 |  Lafayette
2653  Jawelle Daquin            =  -2.04      155  |   -1.83 2940 |   -0.20 1808 |  -27.37 3002 |  Central Mich.
2654  Lily Esparza              =  -2.04      101  |   -1.23 2615 |   -0.81 2387 |  -27.86 3015 |  Denver
2655  Sidney Smith              =  -2.04      128  |   -0.26 1783 |   -1.78 2970 |  -16.13 2604 |  Elon
2656  Kimora Fagan              =  -2.04      101  |   -0.40 1945 |   -1.64 2917 |  -21.39 2823 |  Kansas City
2657  Tove Caesar               =  -2.04      259  |   -0.47 2003 |   -1.57 2886 |  -20.58 2793 |  Houston Christian
2658  Jarius Powers             =  -2.05      211  |   -1.93 2971 |   -0.12 1717 |  -14.59 2522 |  Lindenwood
2659  Lanae Riley               =  -2.05      269  |   -0.31 1845 |   -1.74 2950 |  -15.95 2592 |  Morehead St.
2660  Hayley Johnson            =  -2.05       88  |   -1.66 2861 |   -0.39 2018 |  -22.48 2867 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Kaitlyn Adams             =  -2.05      239  |   -1.36 2703 |   -0.69 2289 |  -34.86 3101 |  Texas Southern
2662  Riley Talbert             =  -2.06      249  |   -0.59 2123 |   -1.46 2834 |  -14.68 2528 |  Kennesaw St.
2663  Hannah Wallace            =  -2.06      127  |   -1.44 2758 |   -0.62 2231 |  -16.66 2636 |  Sam Houston
2664  Lila Posthuma             =  -2.06      205  |   -0.78 2280 |   -1.28 2741 |   -7.43 2070 |  Bradley
2665  Elliott Jessup            =  -2.06      131  |   -1.36 2704 |   -0.70 2298 |  -20.36 2785 |  Alabama St.
2666  Regan Juenemann           =  -2.06       86  |   -1.25 2631 |   -0.82 2398 |  -22.39 2862 |  Omaha
2667  Gia Powell                =  -2.06      284  |   -1.33 2682 |   -0.74 2339 |   -7.72 2084 |  Brown
2668  Skyla Mastronardi         =  -2.06      127  |   -1.22 2610 |   -0.85 2420 |  -10.02 2250 |  William & Mary
2669  Janavia Gage              =  -2.07      119  |   -2.00 2997 |   -0.07 1655 |  -14.17 2492 |  Charlotte
2670  Ava Stoller               =  -2.07      349  |   -0.87 2353 |   -1.20 2690 |  -16.49 2626 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Avril Smith               =  -2.07      255  |   -0.36 1892 |   -1.71 2944 |  -12.55 2412 |  Omaha
2672  Adriana Blazquez          =  -2.07      271  |   -0.83 2316 |   -1.25 2717 |  -10.55 2285 |  SIUE
2673  Kenedie Haruna            =  -2.07      196  |   -1.42 2739 |   -0.66 2264 |  -19.72 2767 |  Niagara
2674  Jayden Sonnenberg         =  -2.08       90  |   -1.01 2451 |   -1.07 2604 |  -24.76 2942 |  North Dakota
2675  Alia Cordone              =  -2.08       99  |   -1.96 2985 |   -0.12 1711 |   -9.63 2227 |  New Hampshire
2676  Brooke Paquette           =  -2.09      247  |   -1.10 2518 |   -0.98 2535 |  -18.56 2706 |  Stonehill
2677  Julia Webster             =  -2.09      178  |   -1.27 2648 |   -0.82 2396 |  -20.28 2781 |  Stonehill
2678  Jasmine Perry             =  -2.09      187  |   -0.22 1748 |   -1.87 2993 |  -15.21 2565 |  Loyola Chicago
2679  Ashantay Noble            =  -2.09      193  |   -2.18 3052 |   +0.09 1496 |  -17.47 2664 |  Queens (NC)
2680  Olivia Poulivaati         =  -2.09      265  |   -0.53 2063 |   -1.56 2882 |  -13.25 2451 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kyra Webb                 =  -2.09      152  |   -1.82 2934 |   -0.28 1898 |  -12.40 2397 |  Hawaii
2682  Amerie Flowers            =  -2.10      170  |   -0.91 2383 |   -1.19 2682 |   -8.71 2156 |  Indiana St.
2683  Abby Eller                =  -2.10      119  |   -1.64 2858 |   -0.45 2062 |  -21.44 2825 |  Wofford
2684  Shun'teria Anumele        =  -2.10      117  |   -1.34 2689 |   -0.76 2357 |  -24.60 2934 |  Alabama A&M
2685  Shiloh Kalenga            =  -2.10      240  |   -0.29 1817 |   -1.81 2975 |  -18.31 2699 |  Kansas City
2686  Kyera Thornsbury          =  -2.10      201  |   -0.52 2060 |   -1.57 2885 |  -12.75 2422 |  Jacksonville St.
2687  Elise Jaeger              =  -2.10      268  |   -0.51 2052 |   -1.59 2892 |  -19.61 2759 |  UNI
2688  Saoirse Smart             =  -2.10       99  |   -1.40 2733 |   -0.70 2297 |  -25.34 2962 |  Presbyterian
2689  Charlese McClendon        =  -2.10      167  |   -1.34 2693 |   -0.76 2358 |  -19.62 2761 |  Alabama St.
2690  Arene Iyekekpolor         =  -2.11      110  |   -1.09 2506 |   -1.02 2559 |  -30.74 3058 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Kristen Johnson           =  -2.11      183  |   -0.88 2358 |   -1.24 2713 |  -18.77 2719 |  Florida A&M
2692  Maddie Kiper              =  -2.12      105  |   -2.23 3068 |   +0.12 1465 |  -24.26 2923 |  Kent St.
2693  Kellyn Hunter             =  -2.12       92  |   -1.29 2661 |   -0.83 2403 |  -35.47 3104 |  Bellarmine
2694  Olivia Smith              =  -2.12      333  |   -0.50 2034 |   -1.63 2910 |  -14.59 2521 |  UT Martin
2695  Aaliyah Grant             =  -2.12      241  |   -1.79 2915 |   -0.33 1953 |  -26.63 2988 |  N.C. Central
2696  Madisyn Moore-Nicholson   =  -2.13      158  |   -1.24 2630 |   -0.88 2451 |  -15.10 2557 |  American
2697  Ava Black                 =  -2.13      294  |   -1.00 2449 |   -1.13 2642 |  -16.35 2616 |  Penn St.
2698  Karen Nimo                =  -2.13      281  |   -1.21 2604 |   -0.92 2478 |  -19.94 2772 |  Coppin St.
2699  Nevaeh Dickman            =  -2.14      377  |   -0.79 2293 |   -1.34 2778 |  -16.22 2612 |  Eastern Ill.
2700  Gianna Nichols            =  -2.14      254  |   -0.32 1855 |   -1.82 2979 |  -16.37 2617 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Olivia Johnson            =  -2.14      148  |   -2.19 3060 |   +0.06 1531 |  -18.49 2705 |  UNC Asheville
2702  Draya Wacker              =  -2.14      111  |   -0.44 1972 |   -1.70 2939 |  -11.57 2347 |  Weber St.
2703  Lakresha Edwards          =  -2.14      357  |   -1.33 2684 |   -0.81 2393 |   -1.59 1623 |  Fordham
2704  London Harris             =  -2.14      146  |   -1.23 2618 |   -0.92 2474 |  -17.95 2684 |  North Dakota
2705  Ava Sollenne              =  -2.14      103  |   -1.22 2609 |   -0.93 2484 |  -17.49 2665 |  Quinnipiac
2706  Gemma Wichmann            =  -2.15      208  |   -1.60 2843 |   -0.54 2149 |  -14.71 2529 |  Loyola Chicago
2707  Madison Watts             =  -2.15      195  |   -1.54 2811 |   -0.61 2220 |  -24.33 2927 |  Northern Ariz.
2708  Mydrea Moore              =  -2.15      228  |   -1.84 2941 |   -0.31 1933 |  -19.56 2755 |  CSU Bakersfield
2709  Kaliya Perry              =  -2.16      266  |   -0.91 2386 |   -1.24 2716 |  -20.93 2805 |  UMES
2710  Adlee Blacklock           =  -2.16      321  |   -0.71 2230 |   -1.45 2827 |  -12.63 2415 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Lina Fimbo                =  -2.17      222  |   -1.18 2577 |   -0.98 2537 |  -19.39 2749 |  UTRGV
2712  Lauren Gerken             =  -2.17      275  |   -0.75 2256 |   -1.42 2815 |   -3.38 1752 |  Bowling Green
2713  Nyodie Guerard            =  -2.17      262  |   -2.13 3035 |   -0.04 1627 |  -22.38 2861 |  Mount St. Mary's
2714  Jayleen Jones             =  -2.17      225  |   -0.31 1838 |   -1.87 2991 |  -20.43 2788 |  Coppin St.
2715  Corniya Clay              =  -2.18      184  |   -1.19 2580 |   -0.99 2541 |  -11.22 2321 |  Canisius
2716  Braelynn Barnett          =  -2.18      119  |   -1.27 2650 |   -0.91 2469 |   -9.34 2206 |  San Diego
2717  Jordyn Coleman            =  -2.18      113  |   -1.44 2756 |   -0.74 2349 |  -18.78 2720 |  Delaware
2718  Emma Dasovich             =  -2.19      193  |   -1.24 2625 |   -0.95 2497 |  -25.02 2951 |  Northern Ariz.
2719  Asiah Baxter              =  -2.19      160  |   -1.28 2658 |   -0.91 2465 |  -12.64 2416 |  Ohio
2720  Meja Jägerskog            =  -2.19      101  |   +0.02 1517 |   -2.21 3068 |  -12.80 2425 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Carla Subirats            =  -2.19      226  |   -2.22 3066 |   +0.03 1551 |   -7.07 2035 |  UMass Lowell
2722  Kamora Morgan             =  -2.19      223  |   -1.14 2543 |   -1.05 2588 |  -17.75 2675 |  Morehead St.
2723  Ne'vaeh Buntley           =  -2.20      204  |   -0.49 2023 |   -1.71 2941 |  -15.98 2593 |  Jackson St.
2724  Cadence Dykstra           =  -2.20      277  |   -2.16 3043 |   -0.05 1632 |  -14.56 2520 |  Lindenwood
2725  McKayla Miller            =  -2.21      252  |   -1.20 2595 |   -1.01 2553 |  -17.67 2671 |  Lipscomb
2726  Mia Jordan                =  -2.21      167  |   -1.78 2910 |   -0.43 2049 |  -13.15 2446 |  Fla. Atlantic
2727  Sumayah McIntosh          =  -2.21      117  |   -2.04 3011 |   -0.17 1762 |  -23.97 2912 |  Alabama A&M
2728  Summer Henderson          =  -2.21       96  |   -1.70 2882 |   -0.51 2125 |  -20.85 2799 |  Winthrop
2729  Ana Oliveira Dias         =  -2.22      204  |   -0.67 2194 |   -1.54 2874 |  -20.14 2777 |  Georgia St.
2730  Chasity Wilson            =  -2.22      191  |   -1.40 2730 |   -0.82 2401 |  -25.14 2958 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Persais Williams          =  -2.22      182  |   -1.46 2771 |   -0.76 2360 |  -20.46 2790 |  Florida A&M
2732  Teresa Kiewiet            =  -2.22      170  |   -1.66 2866 |   -0.56 2176 |  -15.18 2560 |  Lafayette
2733  Ane Valle                 =  -2.22      284  |   -1.81 2932 |   -0.41 2033 |  -12.08 2381 |  FDU
2734  Laura Vera Ramirez        =  -2.22      321  |   -1.56 2820 |   -0.67 2272 |   -9.69 2231 |  New Haven
2735  Mariah Hardy              =  -2.22      154  |   -1.55 2817 |   -0.68 2279 |  -10.83 2298 |  Bucknell
2736  Kiara Williams            =  -2.23      215  |   -1.25 2637 |   -0.97 2531 |  -14.09 2489 |  La Salle
2737  Favour Anyaele            =  -2.24      207  |   -2.15 3039 |   -0.09 1678 |  -18.80 2722 |  Stetson
2738  Kyori Lloyd               =  -2.24      113  |   -1.48 2782 |   -0.76 2359 |  -23.22 2887 |  UC Riverside
2739  Tyla Heard                =  -2.24      284  |   -1.48 2785 |   -0.75 2353 |  -15.43 2575 |  Akron
2740  Venla Ulander             =  -2.24      186  |   -1.62 2847 |   -0.62 2236 |  -15.10 2556 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Ava Thomas                =  -2.25      200  |   -0.59 2116 |   -1.66 2925 |  -13.47 2465 |  Quinnipiac
2742  Sophie Alexander          =  -2.25       91  |   -1.85 2949 |   -0.40 2021 |  -13.23 2449 |  Bowling Green
2743  Hillary Offing            =  -2.25      152  |   -0.73 2241 |   -1.52 2863 |  -16.81 2641 |  Valparaiso
2744  Arissa Jenkins            =  -2.25       97  |   -1.03 2470 |   -1.22 2702 |  -22.14 2846 |  Kennesaw St.
2745  Imani Warren              =  -2.26      238  |   -1.81 2925 |   -0.45 2064 |   -4.78 1865 |  UTEP
2746  Kailey Kalet              =  -2.26      172  |   -0.95 2411 |   -1.31 2758 |   -8.74 2159 |  Loyola Maryland
2747  Avery Simmons             =  -2.26      105  |   -0.74 2246 |   -1.52 2866 |  -14.31 2498 |  Loyola Maryland
2748  Josefine Enander          =  -2.26      197  |   -0.87 2349 |   -1.40 2806 |  -13.26 2452 |  McNeese
2749  Kristen Kelly             =  -2.26      312  |   -1.61 2845 |   -0.66 2261 |  -19.30 2741 |  Merrimack
2750  Ryan Davis                =  -2.27      164  |   -0.97 2426 |   -1.30 2751 |  -19.35 2746 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Sophie Chard Peloquin     =  -2.27       93  |   -0.21 1743 |   -2.06 3030 |  -26.32 2984 |  UT Martin
2752  Jayda Maves               =  -2.27      228  |   -1.79 2911 |   -0.48 2102 |  -16.26 2613 |  North Dakota
2753  Miracle Akpotayobo        =  -2.27       87  |   -1.72 2888 |   -0.55 2157 |  -31.17 3064 |  Alabama A&M
2754  Jakyra Jackson            =  -2.27      209  |   -0.83 2323 |   -1.44 2823 |  -24.14 2918 |  Ark.-Pine Bluff
2755  Alexa Washington          =  -2.27      213  |   -1.28 2655 |   -0.99 2545 |   -7.96 2109 |  North Florida
2756  Molly Corcoran            =  -2.27      105  |   -0.55 2076 |   -1.73 2947 |  -20.04 2774 |  Colgate
2757  Maya Summerville          =  -2.27      128  |   -1.76 2901 |   -0.51 2127 |  -13.43 2461 |  Northeastern
2758  Voldie Basana             =  -2.28      143  |   -1.95 2977 |   -0.33 1947 |  -15.50 2576 |  Providence
2759  Alyssa Bowen              =  -2.28      143  |   -0.90 2374 |   -1.39 2796 |  -19.57 2757 |  Utah Tech
2760  Dezuray McGill            =  -2.28      157  |   -1.66 2865 |   -0.62 2237 |  -12.20 2391 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Taniya Lawson             =  -2.29      188  |   -2.10 3023 |   -0.18 1780 |  -33.94 3090 |  Southern U.
2762  Jada Bates                =  -2.29      238  |   -1.12 2526 |   -1.17 2670 |  -14.14 2490 |  N.C. A&T
2763  Alexa Hocevar             =  -2.29      270  |   -0.69 2210 |   -1.60 2902 |   -4.73 1860 |  Cleveland St.
2764  Dianna Blake              =  -2.29      169  |   -1.76 2902 |   -0.53 2139 |  -34.95 3102 |  N.C. Central
2765  Simran Williams           =  -2.29      108  |   -1.76 2903 |   -0.52 2136 |  -37.43 3114 |  Morgan St.
2766  Mariah Knight             =  -2.29      152  |   -1.39 2725 |   -0.90 2459 |  -27.35 3001 |  Georgia St.
2767  Kyleigh Brown             =  -2.30      327  |   -0.39 1930 |   -1.91 2999 |  -17.14 2652 |  Portland St.
2768  Jaida Cameron             =  -2.30      181  |   -1.04 2476 |   -1.25 2726 |  -22.63 2870 |  UMES
2769  Madison Johnson           =  -2.30      197  |   -2.05 3013 |   -0.26 1871 |  -23.92 2909 |  CSU Bakersfield
2770  Kylani Rookstool          =  -2.31      370  |   -0.27 1795 |   -2.04 3028 |  -16.96 2647 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Sophie Buzzard            =  -2.31      237  |   -1.19 2585 |   -1.12 2637 |   -5.22 1895 |  Seattle U
2772  Danyelle London           =  -2.31       89  |   -1.29 2659 |   -1.02 2568 |   -9.32 2204 |  UIC
2773  ALEX.CROUSE               =  -2.31      202  |   -0.83 2317 |   -1.48 2840 |  -14.40 2509 |  SFA
2774  Kendall Dykstra           =  -2.31      190  |   -0.77 2272 |   -1.54 2872 |  -16.04 2598 |  Utah Tech
2775  Kendall Sneed             =  -2.31      248  |   -1.20 2593 |   -1.12 2636 |   -9.60 2224 |  East Carolina
2776  Jaida Helm                =  -2.31      193  |   -1.20 2598 |   -1.11 2628 |  -24.62 2937 |  Delaware St.
2777  Sille-Liis Mölder         =  -2.33      152  |   -1.56 2822 |   -0.77 2368 |  -17.89 2682 |  A&M-Corpus Christi
2778  Dariasia Pitts            =  -2.34      212  |   -2.03 3006 |   -0.31 1924 |  -17.40 2661 |  UNC Asheville
2779  Madison Butcher           =  -2.34      116  |   -1.38 2714 |   -0.96 2515 |  -29.80 3048 |  Cal Poly
2780  Stella Allison            =  -2.34      257  |   -2.20 3063 |   -0.14 1731 |  -21.95 2834 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Ana Conde                 =  -2.35      133  |   -0.74 2248 |   -1.60 2905 |  -25.13 2957 |  Denver
2782  Kate Donovan              =  -2.35      204  |   -1.44 2754 |   -0.91 2470 |   -4.64 1854 |  NJIT
2783  Claire Gregwer            =  -2.35      358  |   -0.85 2332 |   -1.51 2857 |   -4.92 1873 |  Purdue Fort Wayne
2784  Amarah Streiff            =  -2.35      225  |   -0.85 2334 |   -1.50 2856 |  -14.31 2499 |  Colgate
2785  Tanavia Turpin            =  -2.36      303  |   -2.02 3003 |   -0.34 1960 |  -11.78 2357 |  New Haven
2786  Anistan Leu               =  -2.36      171  |   -1.40 2734 |   -0.95 2508 |  -16.09 2602 |  Omaha
2787  Simone Lewis              =  -2.36      118  |   -1.05 2477 |   -1.31 2762 |  -19.12 2733 |  Holy Cross
2788  Sumer Lee                 =  -2.36      199  |   -1.16 2559 |   -1.20 2691 |  -22.18 2850 |  Cal Poly
2789  Natiah Nelson             =  -2.36      233  |   -1.53 2805 |   -0.83 2404 |   -7.95 2107 |  Toledo
2790  Irene Asensio Mañosa      =  -2.36      116  |   -1.46 2768 |   -0.91 2464 |  -17.56 2669 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Sana'a Garrett            =  -2.37      183  |   -1.35 2697 |   -1.01 2556 |  -19.91 2771 |  Norfolk St.
2792  Lily Deng Lual            =  -2.37      104  |   -1.91 2965 |   -0.46 2072 |  -36.57 3110 |  Niagara
2793  Hailey Smith              =  -2.37      218  |   -1.50 2793 |   -0.87 2436 |  -13.76 2478 |  IU Indy
2794  Peyton Wohlford           =  -2.37      140  |   -1.45 2763 |   -0.92 2477 |  -19.26 2739 |  Wyoming
2795  Caroline Eaglin           =  -2.37      175  |   -1.68 2871 |   -0.69 2294 |  -25.56 2967 |  Northern Ky.
2796  Elle Snyder               =  -2.37      253  |   -2.29 3082 |   -0.08 1665 |  -12.19 2389 |  Quinnipiac
2797  Liz Udeze                 =  -2.37      138  |   -0.11 1654 |   -2.26 3075 |  -17.34 2657 |  Hawaii
2798  Heidi Smith               =  -2.37      317  |   -1.56 2825 |   -0.81 2389 |  -15.38 2574 |  Morehead St.
2799  Eryn McKinzie             =  -2.38      204  |   -1.09 2511 |   -1.28 2745 |  -29.18 3037 |  Southeastern La.
2800  Haley Poser               =  -2.38      251  |   -1.25 2634 |   -1.13 2647 |  -12.09 2382 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Ysabella Von Seipler      =  -2.38      148  |   -0.84 2325 |   -1.55 2875 |  -28.65 3028 |  Cal Poly
2802  Kailee Beaudion-Foliaki   =  -2.38      201  |   -0.31 1840 |   -2.08 3036 |   -8.10 2123 |  Northeastern
2803  Lily Ba                   =  -2.39       84  |   -1.56 2821 |   -0.83 2407 |  -23.49 2892 |  Wichita St.
2804  Haylie Adamski            =  -2.39      272  |   -1.80 2922 |   -0.59 2203 |  -11.96 2369 |  Lafayette
2805  Bella Edwards             =  -2.39       91  |   -0.89 2366 |   -1.50 2851 |  -25.01 2950 |  Kansas City
2806  Kambili Nelson            =  -2.39      122  |   -1.09 2505 |   -1.30 2757 |  -25.77 2970 |  Mississippi Val.
2807  Amaris Timmons            =  -2.39      107  |   -1.47 2775 |   -0.92 2482 |  -15.54 2577 |  Purdue Fort Wayne
2808  Kyla Hayes                =  -2.40      230  |   -0.36 1898 |   -2.04 3027 |   -5.22 1894 |  St. Bonaventure
2809  Iriona Gravley            =  -2.40      157  |   -0.94 2405 |   -1.46 2833 |  -24.68 2938 |  FDU
2810  Kiyla Fowler              =  -2.40      189  |   -1.07 2492 |   -1.33 2769 |  -22.40 2863 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Sydney Piekny             =  -2.40      199  |   -0.87 2350 |   -1.54 2868 |  -18.64 2709 |  North Dakota
2812  Naima Diawara             =  -2.40      255  |   -1.20 2591 |   -1.21 2694 |   -7.34 2062 |  Detroit Mercy
2813  Sydney Pettis             =  -2.41      106  |   -1.63 2851 |   -0.78 2371 |  -43.15 3144 |  Texas Southern
2814  Dresha Moore              =  -2.41      256  |   -1.19 2586 |   -1.22 2701 |  -20.31 2783 |  CSU Bakersfield
2815  Taylor Swanson            =  -2.41      174  |   -1.75 2899 |   -0.66 2266 |  -19.69 2764 |  UC Riverside
2816  Oliwia Pelka              =  -2.41      237  |   -0.63 2151 |   -1.78 2969 |  -18.73 2713 |  Eastern Mich.
2817  Delora Pricop             =  -2.42      102  |   -0.73 2238 |   -1.69 2931 |  -35.57 3105 |  Northwestern St.
2818  Addison Melton            =  -2.43      282  |   -0.08 1622 |   -2.35 3093 |  -15.65 2582 |  Tennessee St.
2819  Isys Dunphy               =  -2.43      114  |   -1.41 2735 |   -1.02 2563 |  -22.94 2878 |  Central Conn. St.
2820  Celina Vilcinskas         =  -2.44      172  |   -2.49 3104 |   +0.05 1535 |  -26.10 2980 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Carlota Rey Martinez      =  -2.44      103  |   -1.91 2966 |   -0.53 2142 |  -14.42 2512 |  Bradley
2822  Savannah Davis            =  -2.44      305  |   +0.16 1382 |   -2.60 3116 |  -10.48 2277 |  Tennessee Tech
2823  Kailee Bransford          =  -2.44      169  |   -1.58 2833 |   -0.86 2433 |  -19.31 2742 |  Akron
2824  Yazmin Edwards            =  -2.45      148  |   -2.46 3103 |   +0.01 1572 |  -10.99 2303 |  UMass Lowell
2825  Erica Hall                =  -2.45      234  |   -0.45 1978 |   -2.01 3018 |  -11.93 2367 |  Mercyhurst
2826  Taylor Donaldson          =  -2.47      241  |   -1.18 2576 |   -1.29 2747 |  -16.63 2635 |  Wyoming
2827  Gracie Kelsey             =  -2.47      204  |   -0.07 1609 |   -2.40 3100 |  -12.95 2429 |  New Mexico
2828  Raegan Starks             =  -2.48      228  |   -0.89 2363 |   -1.59 2897 |  -16.39 2619 |  Tennessee St.
2829  Aretha Linger             =  -2.48      226  |   -1.00 2446 |   -1.48 2839 |  -20.04 2775 |  Presbyterian
2830  Ana Milanovic             =  -2.48      122  |   -1.89 2962 |   -0.59 2206 |  -13.59 2468 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Somah Kamara              =  -2.48      340  |   -0.62 2145 |   -1.86 2987 |  -16.53 2630 |  Tennessee St.
2832  Dalayja Hurt-Floyd        =  -2.49      160  |   -1.94 2975 |   -0.55 2163 |  -38.82 3123 |  Southern U.
2833  Emmanuelle Broude         =  -2.50      153  |   -1.39 2727 |   -1.10 2624 |  -21.09 2810 |  Wofford
2834  Candela Garcia-Escribano  =  -2.50      301  |   -2.74 3121 |   +0.23 1317 |  -17.72 2674 |  Stetson
2835  Jade Brown                =  -2.50      201  |   -2.35 3093 |   -0.15 1745 |  -14.87 2540 |  Omaha
2836  Giselle Dogan             =  -2.51      132  |   -1.03 2466 |   -1.48 2841 |  -19.34 2745 |  SIUE
2837  Teniesha Clarke           =  -2.51      182  |   -1.03 2467 |   -1.48 2842 |  -19.01 2730 |  Akron
2838  Jailyn Williams           =  -2.52      260  |   -2.07 3017 |   -0.45 2060 |   -5.21 1891 |  Ga. Southern
2839  Payton Dunbar             =  -2.53      214  |   -0.67 2193 |   -1.86 2984 |  -11.87 2363 |  Providence
2840  Teagan Colvin             =  -2.53      319  |   -1.31 2674 |   -1.22 2705 |  -18.08 2690 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Tre'Miyah Berry           =  -2.54      152  |   -1.88 2959 |   -0.66 2262 |  -19.52 2754 |  UNC Asheville
2842  Tyler Jones               =  -2.54      175  |   -1.02 2459 |   -1.52 2865 |  -24.25 2922 |  UT Martin
2843  Remy Hearn                =  -2.54      195  |   -1.70 2881 |   -0.85 2418 |  -26.74 2989 |  Houston Christian
2844  Hana Abdel Aal            =  -2.55      149  |   -1.19 2582 |   -1.36 2785 |  -33.83 3089 |  Bellarmine
2845  Myla Benton               =  -2.56      125  |   -0.96 2416 |   -1.60 2903 |  -10.52 2280 |  Temple
2846  Simone Pugh-Greaves       =  -2.56      100  |   -2.33 3091 |   -0.22 1835 |  -24.61 2936 |  New Haven
2847  Tyra Taylor               =  -2.56      223  |   -1.42 2740 |   -1.14 2653 |  -23.34 2890 |  Ark.-Pine Bluff
2848  Natalia Williams          =  -2.57      158  |   -0.29 1813 |   -2.28 3078 |  -12.13 2385 |  Indiana St.
2849  Aitana Rosello Lopez      =  -2.57       91  |   -1.42 2744 |   -1.15 2656 |  -30.11 3052 |  Utah St.
2850  Frode Flos van der Schans =  -2.58      116  |   -2.19 3058 |   -0.39 2015 |  -19.61 2760 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Hannah Fields             =  -2.58      262  |   -1.64 2857 |   -0.94 2489 |  -22.97 2879 |  Houston Christian
2852  Mireia Mustaros           =  -2.59      263  |   -1.19 2583 |   -1.40 2803 |  -19.50 2753 |  Evansville
2853  Nisaa Muhammad            =  -2.59      119  |   -1.54 2813 |   -1.05 2583 |  -13.03 2436 |  UT Arlington
2854  Tahjae Hawes              =  -2.60      141  |   -0.86 2342 |   -1.74 2952 |  -13.24 2450 |  Bethune-Cookman
2855  CC Quigley                =  -2.61       99  |   -2.15 3041 |   -0.46 2073 |  -26.00 2978 |  Lipscomb
2856  Chloe Gannon              =  -2.61      163  |   -0.96 2422 |   -1.65 2923 |  -23.70 2897 |  Southern Ind.
2857  Peyton Olufson            =  -2.62      116  |   -0.69 2213 |   -1.93 3006 |  -10.35 2268 |  Saint Louis
2858  Kendal Moxey              =  -2.63      215  |   -0.77 2269 |   -1.86 2985 |  -19.41 2750 |  Le Moyne
2859  Niveya Henley             =  -2.63      202  |   -0.31 1846 |   -2.32 3088 |  -19.63 2762 |  Saint Mary's (CA)
2860  Kylah Silver              =  -2.63      222  |   -2.03 3005 |   -0.61 2216 |   -9.96 2246 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Aliyah Collins            =  -2.64      270  |   -0.80 2299 |   -1.84 2983 |  -25.77 2971 |  Southeastern La.
2862  Amber Howard              =  -2.64      212  |   -1.07 2496 |   -1.56 2883 |  -21.20 2815 |  Coppin St.
2863  Lauren Walker             =  -2.64      134  |   -1.13 2538 |   -1.50 2852 |  -25.16 2959 |  UNI
2864  Aaliyah Broadus           =  -2.64      160  |   -1.56 2828 |   -1.08 2610 |  -11.19 2317 |  Wichita St.
2865  Praise Matthews           =  -2.65      120  |   -2.27 3073 |   -0.38 2003 |  -25.52 2965 |  Le Moyne
2866  Jayla Koser               =  -2.65      227  |   -1.55 2816 |   -1.10 2622 |  -25.44 2963 |  Mount St. Mary's
2867  Mya Mayberry              =  -2.66      110  |   -1.22 2608 |   -1.44 2826 |  -19.42 2751 |  North Florida
2868  Hannah Smith              =  -2.66      253  |   -0.42 1957 |   -2.24 3071 |  -16.52 2627 |  Troy
2869  Kayten Donley             =  -2.66      375  |   -0.67 2187 |   -2.00 3016 |  -19.07 2731 |  Oral Roberts
2870  Amira Ofunniyin           =  -2.66      154  |   -2.14 3036 |   -0.53 2138 |  -21.32 2821 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Johari Hall               =  -2.67      127  |   -0.97 2428 |   -1.69 2932 |  -20.60 2794 |  Lafayette
2872  Kayla Martin              =  -2.67      205  |   -2.16 3045 |   -0.51 2121 |  -20.34 2784 |  Gardner-Webb
2873  Maddie Vejsicky           =  -2.68      217  |   -1.44 2752 |   -1.24 2715 |  -16.80 2640 |  Valparaiso
2874  Nicole Willardson         =  -2.68      206  |   -0.91 2382 |   -1.77 2966 |   -6.72 2009 |  Weber St.
2875  Victoria Baker            =  -2.68      306  |   -0.86 2343 |   -1.82 2981 |  -18.14 2693 |  Denver
2876  Iva Medugorac             =  -2.68      302  |   -1.66 2864 |   -1.03 2569 |  -21.27 2819 |  Charleston So.
2877  Mireia Jurado             =  -2.69      208  |   -0.98 2441 |   -1.71 2940 |  -14.98 2547 |  Loyola Chicago
2878  Safiyah Sugapong          =  -2.69       96  |   -1.84 2943 |   -0.86 2428 |  -28.79 3031 |  Denver
2879  Summer Davis              =  -2.70      289  |   -1.80 2921 |   -0.90 2460 |  -23.80 2905 |  Central Mich.
2880  Kendal Robinson           =  -2.70      168  |   -1.21 2606 |   -1.49 2845 |   -9.64 2228 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Paris Locke               =  -2.72      235  |   -1.55 2818 |   -1.17 2666 |  -14.96 2545 |  N.C. A&T
2882  Keanna Coburn             =  -2.73      154  |   -1.54 2812 |   -1.19 2685 |  -26.60 2987 |  Mississippi Val.
2883  Selenay Tanik             =  -2.73      299  |   -0.61 2132 |   -2.12 3048 |  -21.09 2809 |  Charleston So.
2884  Aaliyah Smith             =  -2.73      219  |   -0.66 2174 |   -2.07 3033 |  -24.32 2925 |  Northern Ariz.
2885  Konstantina Mantziori     =  -2.74      189  |   -1.44 2759 |   -1.30 2753 |  -18.48 2704 |  Lindenwood
2886  Anna Hamilton             =  -2.74      221  |   -1.49 2788 |   -1.25 2723 |  -26.56 2985 |  Northern Ky.
2887  Katarina Veljovic         =  -2.74      216  |   -1.46 2770 |   -1.28 2743 |  -27.39 3003 |  Niagara
2888  Cristen Carter            =  -2.74      208  |   -2.27 3076 |   -0.47 2086 |  -22.07 2838 |  Penn St.
2889  Aloni Oliver              =  -2.75      137  |   -0.57 2100 |   -2.19 3066 |  -27.25 2998 |  CSU Bakersfield
2890  Ebony Taylor-Smith        =  -2.76      192  |   -0.68 2202 |   -2.08 3034 |  -24.13 2917 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Rylan Buschell            =  -2.76      224  |   -2.42 3099 |   -0.34 1958 |  -27.43 3005 |  Central Mich.
2892  Zala Srot                 =  -2.76      223  |   -1.37 2707 |   -1.39 2800 |   -9.49 2219 |  Fordham
2893  Dallas Pierce             =  -2.76       98  |   -1.55 2819 |   -1.21 2693 |  -30.81 3060 |  Delaware St.
2894  Avary Brewer              =  -2.77       92  |   -1.81 2927 |   -0.96 2513 |  -30.97 3063 |  Samford
2895  Jamaria Freeman           =  -2.77      298  |   -1.99 2994 |   -0.78 2370 |  -15.88 2590 |  UNC Asheville
2896  Anna Rodgers              =  -2.77      207  |   -1.66 2863 |   -1.11 2633 |  -29.35 3041 |  Bellarmine
2897  Claudia Marina Gonzalez   =  -2.77      230  |   -1.17 2570 |   -1.60 2906 |  -22.16 2848 |  Merrimack
2898  Ava Smith                 =  -2.77      235  |   -1.18 2573 |   -1.60 2901 |  -15.35 2573 |  Utah Tech
2899  Kaelyn Flowers            =  -2.78      254  |   -0.70 2218 |   -2.08 3037 |  -14.94 2543 |  Kennesaw St.
2900  Merit Innocent            =  -2.78      266  |   -0.31 1835 |   -2.47 3104 |  -25.87 2975 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Laura Martinez            =  -2.78      206  |   -0.44 1971 |   -2.34 3092 |  -22.15 2847 |  McNeese
2902  Madison Bush-Lewis        =  -2.79      246  |   -2.65 3118 |   -0.14 1732 |  -11.47 2341 |  Winthrop
2903  Olivia Alvarez            =  -2.80      358  |   -1.64 2853 |   -1.17 2665 |  -11.55 2345 |  Maine
2904  Kayla Sullivan            =  -2.82      120  |   -0.90 2373 |   -1.92 3004 |  -23.93 2910 |  Kennesaw St.
2905  Avery Blue                =  -2.82      113  |   -2.08 3021 |   -0.74 2342 |  -36.19 3107 |  Wagner
2906  Eli Clark                 =  -2.82      259  |   -1.09 2509 |   -1.73 2948 |  -17.95 2685 |  Le Moyne
2907  Anja Bukvic               =  -2.82      154  |   -1.00 2447 |   -1.82 2982 |  -12.49 2406 |  Northeastern
2908  Chloe Sisco               =  -2.83      165  |   -1.88 2958 |   -0.95 2507 |  -27.57 3011 |  Chicago St.
2909  Jasmine Felton            =  -2.83      335  |   -0.74 2249 |   -2.09 3041 |  -15.15 2559 |  Campbell
2910  Keelie Kronberger         =  -2.84      248  |   -0.94 2400 |   -1.91 2997 |  -21.03 2808 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Ebere Egbirika            =  -2.84      165  |   -1.25 2635 |   -1.59 2899 |  -27.61 3012 |  Saint Peter's
2912  Emerson Thompson          =  -2.85      216  |   -0.99 2443 |   -1.86 2988 |  -18.65 2710 |  Campbell
2913  Evelyn Tounkara           =  -2.85      333  |   -1.26 2644 |   -1.59 2898 |  -16.40 2621 |  Saint Mary's (CA)
2914  Maren McKenna             =  -2.85      107  |   -1.82 2937 |   -1.03 2573 |  -20.97 2806 |  Utah Valley
2915  Mikayla Taborn            =  -2.85      130  |   -1.87 2956 |   -0.98 2534 |  -22.86 2875 |  Campbell
2916  Alexis Swillis            =  -2.86      282  |   -1.83 2938 |   -1.03 2577 |  -14.31 2497 |  Nevada
2917  Sydney Postell            =  -2.87       93  |   -1.23 2617 |   -1.64 2916 |  -34.09 3093 |  Le Moyne
2918  Princess Anderson         =  -2.87      291  |   -1.85 2947 |   -1.02 2560 |  -22.12 2841 |  Grambling
2919  LeAire Nicks              =  -2.87      125  |   -2.14 3038 |   -0.73 2329 |  -25.67 2968 |  Norfolk St.
2920  Yasmyn Palmer             =  -2.87      221  |   -1.36 2702 |   -1.51 2860 |  -24.41 2930 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Demya Porter              =  -2.87      168  |   -1.81 2924 |   -1.07 2601 |  -34.21 3094 |  Southern U.
2922  Morgan Boyd               =  -2.88      152  |   -0.36 1896 |   -2.52 3106 |  -24.79 2945 |  McNeese
2923  Lauren Nelson             =  -2.88      125  |   -1.25 2633 |   -1.63 2911 |  -35.40 3103 |  Alcorn
2924  Maria Kealy               =  -2.88      170  |   -0.59 2114 |   -2.29 3082 |  -16.46 2623 |  Quinnipiac
2925  Olivia Borsutzki          =  -2.88      252  |   -2.38 3095 |   -0.50 2116 |  -23.14 2885 |  Merrimack
2926  Payton Miller             =  -2.89      261  |   -1.78 2908 |   -1.11 2632 |  -21.67 2829 |  Northwestern St.
2927  Lea Nadolny               =  -2.89      227  |   -2.61 3115 |   -0.28 1903 |  -16.16 2609 |  ULM
2928  Dasia Hyams               =  -2.90      315  |   -1.23 2616 |   -1.67 2926 |  -21.64 2828 |  Houston Christian
2929  Samari Taylor             =  -2.90      291  |   -1.15 2552 |   -1.75 2955 |  -23.11 2883 |  Coppin St.
2930  Abby Price                =  -2.91      200  |   -2.01 3000 |   -0.89 2458 |  -18.62 2708 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Deniya Thornton           =  -2.91      188  |   -2.20 3064 |   -0.70 2300 |  -36.78 3112 |  Southern U.
2932  Anaja Hall                =  -2.92      117  |   -2.11 3027 |   -0.81 2386 |  -47.36 3155 |  Southern U.
2933  Ella Meabon               =  -2.92      273  |   -2.12 3029 |   -0.80 2383 |  -14.67 2526 |  Colgate
2934  Noemi Arvai               =  -2.93      257  |   -1.73 2893 |   -1.19 2687 |  -23.44 2891 |  Long Beach St.
2935  Laia Monclova             =  -2.93      321  |   -1.37 2710 |   -1.55 2877 |  -18.24 2698 |  Denver
2936  Kalise Hill               =  -2.94      255  |   -0.47 1999 |   -2.47 3103 |  -23.55 2893 |  UMES
2937  Janiya Murphy             =  -2.94      132  |   -1.91 2964 |   -1.03 2571 |  -33.77 3088 |  Prairie View
2938  Solene Jackson            =  -2.94      119  |   -2.30 3083 |   -0.64 2248 |  -22.18 2849 |  Jacksonville St.
2939  Allia von Schlegell       =  -2.96      313  |   -1.24 2627 |   -1.72 2946 |  -13.80 2480 |  Valparaiso
2940  Mercy Lasu                =  -2.96      110  |   -2.02 3004 |   -0.94 2492 |  -38.29 3119 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Grace Okih                =  -2.96      122  |   -0.96 2413 |   -2.01 3017 |  -29.08 3034 |  Wright St.
2942  Hailey Buckman            =  -2.97      344  |   -0.83 2320 |   -2.14 3053 |  -21.18 2814 |  Southeast Mo. St.
2943  Tacko Sy                  =  -2.98      114  |   -1.69 2878 |   -1.28 2744 |  -39.87 3129 |  Bellarmine
2944  Elena Bertrand            =  -2.99      153  |   -2.13 3034 |   -0.86 2434 |  -21.22 2818 |  Lipscomb
2945  Camryn Golston            =  -3.00      231  |   +0.05 1482 |   -3.04 3145 |  -16.63 2634 |  South Alabama
2946  Erin Maguire              =  -3.00      149  |   -1.51 2796 |   -1.49 2847 |  -25.80 2972 |  UTRGV
2947  Maddy Tauro               =  -3.02       86  |   -1.96 2984 |   -1.06 2599 |  -45.49 3150 |  Cal Poly
2948  Sydney Huskey             =  -3.03       83  |   -1.37 2711 |   -1.65 2921 |  -41.29 3135 |  LIU
2949  Jade Campbell             =  -3.04      131  |   -1.61 2846 |   -1.43 2817 |  -36.62 3111 |  Niagara
2950  Sara Basaran              =  -3.06      247  |   -1.15 2556 |   -1.91 2998 |  -27.31 3000 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Nahia Esnaola             =  -3.06      152  |   -1.39 2721 |   -1.67 2927 |  -33.31 3085 |  Wagner
2952  Daniella Matus            =  -3.07      130  |   -1.12 2528 |   -1.95 3009 |  -20.49 2791 |  Delaware
2953  Leekaya Burke Perryman    =  -3.07      103  |   -1.37 2706 |   -1.70 2938 |  -30.65 3057 |  Omaha
2954  Leah Bullard              =  -3.08      127  |   -2.09 3022 |   -0.99 2540 |  -30.83 3061 |  Northern Ariz.
2955  Kati Ollilainen           =  -3.08      301  |   -2.76 3123 |   -0.32 1940 |  -15.62 2579 |  Wyoming
2956  Jailynn Clayton           =  -3.08      265  |   -2.26 3071 |   -0.82 2400 |  -23.19 2886 |  UMES
2957  Molly Masingale           =  -3.09      287  |   -1.94 2973 |   -1.16 2659 |  -14.09 2488 |  Wofford
2958  Alecia Doyle              =  -3.10      245  |   -1.97 2987 |   -1.13 2649 |  -11.30 2328 |  NIU
2959  Corynne Hauser            =  -3.10      156  |   -0.96 2419 |   -2.14 3056 |  -18.65 2711 |  Kent St.
2960  Lenora Nkangwen           =  -3.11      155  |   -1.80 2920 |   -1.31 2759 |  -31.58 3069 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Ella Wedin                =  -3.11      190  |   -1.49 2790 |   -1.61 2908 |  -22.29 2854 |  Saint Mary's (CA)
2962  Phoena Dadson             =  -3.11      111  |   -1.82 2935 |   -1.29 2749 |  -35.66 3106 |  Stonehill
2963  Talia Zurinskas           =  -3.11       93  |   -1.39 2726 |   -1.72 2945 |  -26.57 2986 |  Lafayette
2964  Ruzgar Christina Boyle    =  -3.11      113  |   -1.86 2951 |   -1.25 2728 |  -20.89 2803 |  Manhattan
2965  Valentina Vrcan           =  -3.11      245  |   -1.25 2638 |   -1.86 2986 |  -14.67 2525 |  Central Conn. St.
2966  Aaliyah Youngblood        =  -3.12      310  |   -0.60 2129 |   -2.52 3107 |   -4.47 1837 |  Indiana St.
2967  Kenadi Banks              =  -3.13      137  |   -1.21 2602 |   -1.92 3002 |  -41.99 3142 |  N.C. Central
2968  Janessa Williams          =  -3.13      321  |   -1.68 2874 |   -1.45 2828 |  -14.94 2544 |  LIU
2969  Tocarra Johnson           =  -3.13      105  |   -2.03 3008 |   -1.09 2616 |  -22.23 2852 |  Winthrop
2970  Ella Pelletier            =  -3.13      268  |   -0.89 2365 |   -2.24 3072 |  -21.02 2807 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Amaya Shaw                =  -3.13      218  |   -1.81 2929 |   -1.32 2765 |  -20.03 2773 |  UNC Asheville
2972  Sophia Priestley          =  -3.13      155  |   -2.08 3020 |   -1.06 2592 |  -31.85 3076 |  Wagner
2973  Aliza Murray              =  -3.14      152  |   -2.55 3110 |   -0.59 2199 |  -29.90 3049 |  UMES
2974  ADENA.WEBSTER             =  -3.14      415  |   -1.79 2916 |   -1.35 2781 |  -13.31 2454 |  South Carolina St.
2975  Sophia Georgiades         =  -3.14      315  |   -1.81 2931 |   -1.33 2767 |  -10.56 2287 |  Boston U.
2976  Dejah Morris              =  -3.15      165  |   -1.63 2850 |   -1.52 2864 |  -41.78 3139 |  Texas Southern
2977  Jade Hamilton-Gill        =  -3.15      143  |   -1.48 2783 |   -1.68 2928 |  -34.80 3100 |  Chicago St.
2978  Megan Sias                =  -3.16      185  |   -0.62 2143 |   -2.55 3110 |  -27.24 2997 |  Stonehill
2979  Avery Kelley              =  -3.18      319  |   -1.26 2646 |   -1.92 3001 |  -19.65 2763 |  Evansville
2980  Asha Walker               =  -3.18      101  |   -2.12 3031 |   -1.05 2590 |  -30.81 3059 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Amy Pateman               =  -3.18       98  |   -1.59 2839 |   -1.59 2893 |  -30.44 3055 |  UC Riverside
2982  Annika Corcoran           =  -3.19      164  |   -1.89 2961 |   -1.30 2754 |  -13.14 2442 |  Cleveland St.
2983  Nikki Stanic              =  -3.19      184  |   -1.42 2742 |   -1.77 2963 |  -23.59 2895 |  Houston Christian
2984  Marley Jeffers            =  -3.19      216  |   -2.83 3129 |   -0.36 1992 |  -28.67 3029 |  UMES
2985  Kara Bartels              =  -3.19      215  |   -2.52 3108 |   -0.67 2275 |  -28.20 3021 |  Central Mich.
2986  Hedda Hakanson            =  -3.19      121  |   -2.07 3019 |   -1.12 2639 |  -14.63 2524 |  UMass Lowell
2987  Grace Lanier              =  -3.20      340  |   -1.22 2614 |   -1.98 3015 |  -20.46 2789 |  Georgia St.
2988  Shania Nichols            =  -3.22      182  |   -1.44 2751 |   -1.78 2967 |  -18.67 2712 |  Kennesaw St.
2989  Reese Roggenburk          =  -3.22      202  |   -2.04 3009 |   -1.19 2684 |  -24.71 2941 |  Stonehill
2990  Michaela Bogans           =  -3.24      264  |   -2.92 3134 |   -0.32 1935 |  -37.46 3115 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Mariam Alowonle           =  -3.24      124  |   -2.11 3024 |   -1.14 2650 |  -38.13 3118 |  Grambling
2992  Aaliyah Baldwin           =  -3.25      278  |   -2.04 3010 |   -1.21 2695 |  -22.36 2859 |  Georgia St.
2993  Nseije Ortiz              =  -3.26      219  |   -1.80 2923 |   -1.45 2832 |  -22.08 2839 |  CSU Bakersfield
2994  Gianna Ericksen           =  -3.27      219  |   -1.92 2970 |   -1.35 2782 |  -33.32 3086 |  LSU New Orleans
2995  Yar Manyiel               =  -3.27      164  |   -2.57 3113 |   -0.70 2302 |  -25.04 2954 |  Southeast Mo. St.
2996  Mahogany Cottingham       =  -3.28      178  |   -3.76 3155 |   +0.48 1091 |  -27.81 3014 |  Delaware St.
2997  Sophie Locatelli          =  -3.28      323  |   -2.82 3128 |   -0.46 2077 |  -17.78 2677 |  Stetson
2998  Lucia Chico Fernandez     =  -3.31      102  |   -1.39 2724 |   -1.92 3005 |  -39.31 3127 |  Long Beach St.
2999  Raven LeXander            =  -3.31      162  |   -2.35 3092 |   -0.96 2518 |  -23.85 2907 |  Stetson
3000  Bray'ana Miles            =  -3.32      399  |   -2.00 2998 |   -1.31 2761 |  -21.11 2811 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Sophia Zufelt             =  -3.32      226  |   -1.14 2547 |   -2.17 3065 |  -17.71 2672 |  Utah Tech
3002  Annarose Tyre             =  -3.33      290  |   -0.57 2099 |   -2.76 3127 |  -17.53 2666 |  West Florida
3003  Katie Leonard             =  -3.33      223  |   -1.58 2837 |   -1.75 2957 |  -14.19 2493 |  Cornell
3004  Armanda Sindalawa         =  -3.34      228  |   -2.17 3048 |   -1.17 2671 |  -11.07 2309 |  UTEP
3005  Janae Tyler               =  -3.34      136  |   -1.84 2946 |   -1.49 2848 |  -30.57 3056 |  Kent St.
3006  Kate Allard               =  -3.34      346  |   -0.48 2011 |   -2.86 3136 |  -10.19 2262 |  Boston U.
3007  Shaniyah McCarthy         =  -3.35      152  |   -0.86 2338 |   -2.49 3105 |  -27.67 3013 |  Florida A&M
3008  Julieta Ceja              =  -3.35      319  |   -2.94 3135 |   -0.42 2037 |  -14.74 2532 |  South Alabama
3009  Diamond Fields            =  -3.37      158  |   -1.81 2930 |   -1.55 2878 |  -12.83 2426 |  St. Bonaventure
3010  Avari Berry               =  -3.37      356  |   -1.08 2502 |   -2.29 3080 |  -16.15 2607 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Marianah Achol            =  -3.37      226  |   -2.21 3065 |   -1.17 2664 |  -40.10 3131 |  Texas Southern
3012  Krystal Haddock           =  -3.38      227  |   -2.17 3047 |   -1.21 2698 |  -22.34 2856 |  Presbyterian
3013  Olivia Hilliard           =  -3.39      172  |   -1.63 2849 |   -1.76 2962 |  -15.33 2571 |  East Carolina
3014  Neta Mayshar              =  -3.40      111  |   -1.66 2862 |   -1.74 2953 |  -18.75 2715 |  Vermont
3015  Jah'Nae Stevens           =  -3.40      107  |   -1.09 2508 |   -2.31 3087 |  -27.99 3018 |  Central Conn. St.
3016  Taziya Harris             =  -3.40      140  |   -1.15 2558 |   -2.25 3073 |  -28.59 3027 |  Alabama A&M
3017  Jamie Kent                =  -3.41      316  |   -1.05 2480 |   -2.36 3095 |  -21.30 2820 |  Merrimack
3018  Triniti Ralston           =  -3.42      184  |   -2.25 3070 |   -1.17 2668 |  -34.59 3098 |  Bellarmine
3019  Maya McCorkle             =  -3.43      265  |   -3.00 3138 |   -0.43 2048 |  -24.55 2933 |  Delaware St.
3020  Mia Brockmeyer            =  -3.44       94  |   -1.57 2830 |   -1.86 2989 |  -31.72 3072 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Layla Mapp                =  -3.44      102  |   -1.49 2789 |   -1.95 3011 |  -40.34 3132 |  Wagner
3022  Marina Artero             =  -3.45      336  |   -2.23 3067 |   -1.22 2700 |  -19.70 2765 |  Evansville
3023  Laila Hankerson           =  -3.45      214  |   -1.95 2978 |   -1.50 2850 |  -18.97 2729 |  Colgate
3024  Lihi Azouri               =  -3.46      193  |   -1.11 2519 |   -2.36 3094 |  -21.99 2835 |  Saint Mary's (CA)
3025  Karmen McDuffie           =  -3.47       92  |   -1.65 2860 |   -1.82 2980 |  -41.52 3137 |  Mount St. Mary's
3026  Breana Delaney            =  -3.47      215  |   -1.72 2887 |   -1.75 2958 |  -24.78 2944 |  Stonehill
3027  Vanessa Wimberly          =  -3.48      223  |   -1.75 2897 |   -1.73 2949 |  -22.38 2860 |  Alabama A&M
3028  Asia Wilson               =  -3.49      305  |   -1.32 2678 |   -2.17 3062 |  -13.32 2455 |  Buffalo
3029  Joy Osigwe                =  -3.49      136  |   -1.26 2647 |   -2.23 3070 |  -21.22 2817 |  Fordham
3030  Zoe Newland               =  -3.49      308  |   -1.69 2877 |   -1.80 2972 |  -22.34 2857 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Dessirae Ulmer            =  -3.52      119  |   -1.78 2909 |   -1.74 2951 |  -36.40 3109 |  Cal Poly
3032  Telynn Lee-Rose           =  -3.53      295  |   -2.30 3085 |   -1.23 2710 |  -24.39 2929 |  Mississippi Val.
3033  Makayla Legette           =  -3.54      249  |   -1.96 2983 |   -1.58 2889 |  -21.13 2813 |  Gardner-Webb
3034  Lillian Merow             =  -3.54      103  |   -0.67 2191 |   -2.87 3137 |  -46.23 3152 |  Southeastern La.
3035  Erin Henry                =  -3.55      232  |   -2.20 3062 |   -1.35 2780 |  -18.45 2703 |  ULM
3036  Asia Keels                =  -3.55      172  |   -2.28 3079 |   -1.28 2740 |  -23.91 2908 |  Norfolk St.
3037  Cadence Johnson           =  -3.56      154  |   -2.16 3044 |   -1.41 2812 |  -20.74 2796 |  UAlbany
3038  Gabrielle Edo             =  -3.57      209  |   -2.27 3078 |   -1.29 2748 |  -34.47 3095 |  LSU New Orleans
3039  Kennedy Coles             =  -3.57      188  |   -1.87 2957 |   -1.70 2933 |  -28.42 3022 |  Niagara
3040  Kaylynn Janes             =  -3.58      160  |   -2.95 3136 |   -0.63 2240 |  -27.46 3007 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jordan Brooks             =  -3.59      158  |   -1.98 2992 |   -1.61 2907 |  -25.97 2977 |  Gardner-Webb
3042  Briana Young              =  -3.60      181  |   -2.17 3046 |   -1.43 2818 |  -18.20 2697 |  Buffalo
3043  Clara Glad                =  -3.61      357  |   -1.96 2981 |   -1.65 2922 |  -19.57 2756 |  Eastern Ill.
3044  CHASE.THOMAS              =  -3.62      419  |   -2.01 3002 |   -1.60 2904 |  -13.11 2440 |  South Carolina St.
3045  Danaeja Romero- Ah Sam    =  -3.63      258  |   -1.68 2875 |   -1.94 3008 |  -26.87 2992 |  Georgia St.
3046  Nicora Patrick            =  -3.63      135  |   -1.97 2986 |   -1.66 2924 |  -23.12 2884 |  Central Conn. St.
3047  Sophia Ross               =  -3.64      125  |   -2.80 3126 |   -0.84 2412 |  -26.87 2991 |  UNC Asheville
3048  Taryn Thompson            =  -3.64      143  |   -2.33 3089 |   -1.31 2760 |  -27.47 3008 |  Gardner-Webb
3049  Natalie Huff              =  -3.64      244  |   -0.95 2409 |   -2.69 3126 |  -28.54 3026 |  Southeastern La.
3050  Faye Williams             =  -3.65      235  |   -2.60 3114 |   -1.05 2585 |  -26.78 2990 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Kailyn Berry              =  -3.65      214  |   -1.57 2829 |   -2.08 3035 |  -27.13 2995 |  Long Beach St.
3052  Alana Shields             =  -3.66      120  |   -0.98 2439 |   -2.68 3124 |  -41.77 3138 |  Prairie View
3053  Delaney Cooper            =  -3.68      168  |   -1.96 2982 |   -1.71 2942 |  -29.28 3039 |  Coppin St.
3054  Jadaya Branch             =  -3.73      280  |   -1.48 2781 |   -2.26 3074 |  -29.78 3047 |  LSU New Orleans
3055  Indiya Bowen              =  -3.74      281  |   -1.64 2854 |   -2.11 3047 |  -24.69 2940 |  Ark.-Pine Bluff
3056  Blessing Teamer           =  -3.75      131  |   -2.31 3088 |   -1.44 2825 |  -29.35 3042 |  Little Rock
3057  Sidney Skrobot            =  -3.76      134  |   -3.21 3146 |   -0.55 2158 |  -25.25 2960 |  Western Ill.
3058  Rosie Akot                =  -3.78      138  |   -3.06 3140 |   -0.72 2320 |  -34.59 3099 |  Long Beach St.
3059  Jada Landers              =  -3.79      187  |   -2.63 3116 |   -1.16 2662 |  -38.55 3121 |  Texas Southern
3060  Izabella Asp              =  -3.79      150  |   -1.24 2626 |   -2.55 3111 |  -16.15 2606 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Maja Dilen                =  -3.79      172  |   -1.69 2879 |   -2.10 3043 |  -26.10 2981 |  Wright St.
3062  Tajenae Gooden            =  -3.81      271  |   -0.91 2385 |   -2.90 3138 |  -34.52 3096 |  LSU New Orleans
3063  Bailey Burns              =  -3.81      190  |   -2.56 3112 |   -1.25 2721 |  -43.77 3145 |  Texas Southern
3064  TRINITY.BUTLER            =  -3.83      231  |   -2.18 3051 |   -1.65 2919 |  -17.10 2650 |  South Carolina St.
3065  Mackenzie Joseph          =  -3.83      123  |   -2.44 3100 |   -1.39 2799 |  -41.93 3141 |  LSU New Orleans
3066  Mia Smith                 =  -3.84      136  |   -1.49 2791 |   -2.34 3091 |  -32.27 3080 |  Lipscomb
3067  Laura Ring                =  -3.84      198  |   -1.27 2649 |   -2.57 3114 |  -16.05 2599 |  Manhattan
3068  Jazlyn Johnson            =  -3.85       84  |   -1.69 2876 |   -2.16 3060 |  -50.00 3158 |  Alcorn
3069  Niah Rhodes               =  -3.87      243  |   -0.34 1883 |   -3.52 3158 |  -22.01 2836 |  Florida A&M
3070  Leigha Acoff              =  -3.87      158  |   -2.01 2999 |   -1.86 2990 |  -38.46 3120 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Sarah Hurley              =  -3.88      204  |   -0.92 2389 |   -2.96 3142 |  -14.72 2530 |  Cleveland St.
3072  Madison Holden            =  -3.89      287  |   -1.12 2530 |   -2.77 3128 |  -22.13 2844 |  Grambling
3073  Jordan Jackson            =  -3.92      310  |   -0.75 2258 |   -3.17 3150 |  -23.26 2888 |  Houston Christian
3074  Chrishunti Walker         =  -3.92       89  |   -2.05 3015 |   -1.87 2992 |  -49.15 3157 |  Alcorn
3075  Payton Futch              =  -3.93      188  |   -2.29 3081 |   -1.63 2913 |  -23.59 2894 |  Little Rock
3076  Talia Harris              =  -3.93      248  |   -1.97 2990 |   -1.95 3012 |  -23.09 2881 |  Kent St.
3077  Nina Višnjevac            =  -3.93      181  |   -0.58 2111 |   -3.35 3154 |  -22.11 2840 |  American
3078  Kayla Lindsey             =  -3.95      214  |   -2.71 3120 |   -1.23 2712 |  -20.14 2778 |  ULM
3079  Noelle Hubert             =  -3.95      278  |   -2.18 3054 |   -1.77 2964 |  -28.69 3030 |  Northern Ky.
3080  Alana Powell              =  -3.95      289  |   -1.88 2960 |   -2.07 3032 |  -25.04 2952 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Mihjae Hayes              =  -3.96      354  |   -1.64 2856 |   -2.32 3090 |  -27.40 3004 |  Morgan St.
3082  Gaia Castelli             =  -3.96      245  |   -1.80 2919 |   -2.17 3061 |  -29.63 3045 |  Northern Ky.
3083  LaNicia Parker            =  -3.96      290  |   -2.31 3087 |   -1.65 2920 |  -19.35 2747 |  UNC Asheville
3084  Eva Andrews               =  -3.98      249  |   -1.84 2945 |   -2.14 3054 |  -26.19 2983 |  Mount St. Mary's
3085  Nihoa Dunn                =  -3.99      268  |   -1.04 2473 |   -2.96 3141 |  -21.92 2833 |  Portland St.
3086  Ahmani Klabunde           =  -4.01      200  |   -1.33 2680 |   -2.68 3125 |  -21.73 2831 |  Queens (NC)
3087  Rylee Sagester            =  -4.02      251  |   -0.85 2333 |   -3.17 3151 |  -22.13 2843 |  Wright St.
3088  Lamaria Estridge          =  -4.03      213  |   -1.21 2601 |   -2.82 3132 |  -26.10 2982 |  Saint Peter's
3089  Natalie Barnes            =  -4.05      197  |   -1.97 2988 |   -2.08 3039 |  -24.08 2915 |  Samford
3090  Janai Jordan              =  -4.07      217  |   -2.26 3072 |   -1.80 2974 |  -22.45 2865 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Jayden Scott              =  -4.07      349  |   -1.43 2747 |   -2.64 3118 |  -20.24 2779 |  Evansville
3092  DeAvion Wilson            =  -4.09      304  |   -1.44 2761 |   -2.64 3119 |  -36.35 3108 |  Texas Southern
3093  Aunyai' Deere             =  -4.10      248  |   -2.00 2996 |   -2.11 3046 |  -27.30 2999 |  Chicago St.
3094  Chloe Crawford            =  -4.13      164  |   -1.98 2991 |   -2.15 3058 |  -41.20 3134 |  N.C. Central
3095  Dacarra Ward              =  -4.13      270  |   -1.96 2980 |   -2.17 3064 |  -24.68 2939 |  Southeast Mo. St.
3096  Lena Most                 =  -4.18      105  |   -1.15 2553 |   -3.03 3143 |  -40.09 3130 |  Cal Poly
3097  Amanda Baumgarte          =  -4.18      269  |   -2.27 3075 |   -1.91 3000 |  -13.89 2483 |  Manhattan
3098  Genesis Schneeberg        =  -4.19      215  |   -2.01 3001 |   -2.17 3063 |  -23.10 2882 |  Campbell
3099  Jacque Giron              =  -4.20      119  |   -2.56 3111 |   -1.64 2915 |  -45.30 3149 |  Prairie View
3100  Zaria Hurston             =  -4.23      214  |   -3.02 3139 |   -1.21 2697 |  -41.31 3136 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Skye Pepp                 =  -4.23      289  |   -2.89 3132 |   -1.33 2774 |  -25.80 2973 |  Delaware St.
3102  Jada Johnson              =  -4.25       93  |   -0.62 2141 |   -3.63 3159 |  -47.01 3154 |  Wagner
3103  Ja'la Douglas             =  -4.28      258  |   -2.19 3056 |   -2.09 3042 |  -28.12 3020 |  Mississippi Val.
3104  Zara Sestan               =  -4.28      342  |   -3.45 3150 |   -0.83 2402 |  -25.29 2961 |  Charleston So.
3105  Dzenifera Rieksta         =  -4.32      216  |   -2.17 3050 |   -2.15 3057 |  -33.26 3084 |  Northern Ky.
3106  Zainab Olalekan           =  -4.33      168  |   -1.67 2868 |   -2.66 3122 |  -20.30 2782 |  UTEP
3107  Gabby Sweeney             =  -4.33      184  |   -2.84 3131 |   -1.50 2849 |  -18.92 2727 |  Rider
3108  Sierra Chambers           =  -4.34      314  |   -2.39 3096 |   -1.95 3010 |  -14.39 2506 |  Nevada
3109  Janna Dauer               =  -4.36      115  |   -2.33 3090 |   -2.03 3021 |  -44.54 3147 |  Wagner
3110  Jailenn Green             =  -4.36      216  |   -1.79 2917 |   -2.57 3113 |  -31.88 3077 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Jahzara Leamon            =  -4.39      112  |   -2.17 3049 |   -2.23 3069 |  -48.23 3156 |  Morgan St.
3112  Keona McGee               =  -4.42      280  |   -1.58 2836 |   -2.84 3133 |  -28.47 3025 |  Chicago St.
3113  Courtney Swider           =  -4.43      176  |   -2.13 3033 |   -2.30 3084 |  -25.73 2969 |  Wofford
3114  Becca Milon               =  -4.43      225  |   -2.30 3084 |   -2.13 3051 |  -27.97 3017 |  Northwestern St.
3115  Violeta Rojas             =  -4.43      227  |   -2.81 3127 |   -1.62 2909 |  -31.50 3068 |  Niagara
3116  Mazzy O'Brien             =  -4.47      189  |   -3.08 3141 |   -1.39 2802 |  -31.38 3066 |  Chicago St.
3117  Kaylie Carr               =  -4.48      154  |   -2.45 3101 |   -2.03 3022 |  -38.97 3125 |  Prairie View
3118  Alivia Landy              =  -4.49      216  |   -3.87 3157 |   -0.61 2225 |  -32.78 3083 |  Wagner
3119  JADORE.HAYES.HAYES        =  -4.50      243  |   -2.04 3012 |   -2.45 3102 |  -20.27 2780 |  South Carolina St.
3120  Sydnei Marshall           =  -4.51      313  |   -1.92 2969 |   -2.59 3115 |  -27.00 2994 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Micah Cooper              =  -4.52      240  |   -1.25 2636 |   -3.26 3152 |  -32.74 3082 |  Southeastern La.
3122  Abigail Shoff             =  -4.52      307  |   -2.50 3106 |   -2.02 3020 |  -20.77 2797 |  Saint Mary's (CA)
3123  Jayla Cornelius           =  -4.54      258  |   -2.18 3053 |   -2.36 3096 |  -41.93 3140 |  Texas Southern
3124  Coumba Keita              =  -4.56      153  |   -3.16 3144 |   -1.39 2801 |  -42.42 3143 |  Bellarmine
3125  Jillian Dingler           =  -4.62      342  |   -3.20 3145 |   -1.42 2813 |  -16.94 2646 |  Central Conn. St.
3126  Shiriah Harris            =  -4.63      157  |   -2.74 3122 |   -1.89 2996 |  -29.96 3051 |  Gardner-Webb
3127  Iva Cholakoska            =  -4.64      226  |   -2.27 3077 |   -2.37 3097 |  -32.24 3079 |  Charleston So.
3128  Rhian Comery              =  -4.65      308  |   -1.14 2540 |   -3.51 3157 |  -31.76 3073 |  LSU New Orleans
3129  Taylor Crawford           =  -4.69      120  |   -1.92 2968 |   -2.77 3130 |  -38.66 3122 |  Mississippi Val.
3130  Kayce Hyman               =  -4.70      204  |   -2.77 3124 |   -1.93 3007 |  -37.51 3116 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Ixana Winters             =  -4.72      357  |   -2.45 3102 |   -2.27 3077 |  -25.10 2955 |  Mississippi Val.
3132  Jada Morgan               =  -4.73      117  |   -2.63 3117 |   -2.10 3044 |  -45.94 3151 |  Alcorn
3133  Lauren Cummings           =  -4.77      215  |   -2.12 3028 |   -2.64 3121 |  -33.95 3091 |  Charleston So.
3134  Kaiden Kreinhagen         =  -4.77      363  |   -2.12 3032 |   -2.64 3120 |  -20.86 2800 |  Evansville
3135  Destinie Gordon           =  -4.82      314  |   -1.79 2913 |   -3.04 3144 |  -31.81 3074 |  LSU New Orleans
3136  Alyssa Febres             =  -4.83      218  |   -2.19 3057 |   -2.64 3117 |  -26.92 2993 |  Presbyterian
3137  Shrouq Amer               =  -4.88      332  |   -2.49 3105 |   -2.39 3099 |  -34.07 3092 |  N.C. Central
3138  Alisha Nunley             =  -4.88      197  |   -3.52 3151 |   -1.36 2788 |  -43.90 3146 |  Southern U.
3139  Skylah Kemp               =  -4.89      223  |   -1.81 2926 |   -3.08 3147 |  -32.03 3078 |  Delaware St.
3140  Jalyn Moore               =  -4.94      301  |   -2.41 3098 |   -2.53 3109 |  -27.57 3010 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Agatha Agba               =  -4.99      171  |   -2.19 3059 |   -2.80 3131 |  -38.84 3124 |  Wagner
3142  Valentina Saric           =  -5.01      258  |   -3.60 3152 |   -1.40 2811 |  -29.17 3036 |  Mount St. Mary's
3143  Sophia Edwin              =  -5.01      340  |   -2.70 3119 |   -2.30 3085 |  -30.89 3062 |  LSU New Orleans
3144  Saray White               =  -5.21      153  |   -2.11 3026 |   -3.10 3148 |  -27.90 3016 |  CSUN
3145  Sami Mancini              =  -5.21      225  |   -1.71 2883 |   -3.50 3156 |  -31.84 3075 |  Utah St.
3146  Joi Williams              =  -5.26      288  |   -3.70 3154 |   -1.56 2879 |  -26.01 2979 |  Merrimack
3147  Kenya Ramsey              =  -5.31      114  |   -3.11 3142 |   -2.20 3067 |  -55.68 3159 |  Morgan St.
3148  Sierra Patricio           =  -5.49      253  |   -2.83 3130 |   -2.66 3123 |  -29.96 3050 |  Saint Peter's
3149  Bryana Block              =  -5.50      353  |   -3.44 3149 |   -2.07 3031 |  -27.44 3006 |  Mississippi Val.
3150  Mia Carter                =  -5.70      235  |   -3.43 3148 |   -2.27 3076 |  -32.35 3081 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Sofia Ekh                 =  -5.93      359  |   -2.99 3137 |   -2.94 3139 |  -28.46 3024 |  Charleston So.
3152  Jisca Bila                =  -5.96      193  |   -2.91 3133 |   -3.05 3146 |  -40.57 3133 |  Niagara
3153  Chardae Rumph             =  -6.07      161  |   -3.12 3143 |   -2.95 3140 |  -46.96 3153 |  Morgan St.
3154  Victoria Morris           =  -6.08      396  |   -3.23 3147 |   -2.86 3135 |  -34.57 3097 |  N.C. Central
3155  Joyce Mulumba             =  -6.11      205  |   -2.78 3125 |   -3.33 3153 |  -37.94 3117 |  Mississippi Val.
3156  Grace Strickland          =  -6.35      248  |   -3.83 3156 |   -2.53 3108 |  -45.30 3148 |  Texas Southern
3157  Eboni Clay                =  -6.53      314  |   -4.49 3159 |   -2.04 3026 |  -39.04 3126 |  N.C. Central
3158  Marisa Gant               =  -7.07      251  |   -3.68 3153 |   -3.38 3155 |  -37.33 3113 |  Chicago St.
3159  Lana Beslic               =  -7.17      237  |   -4.04 3158 |   -3.13 3149 |  -39.86 3128 |  Wagner
```
