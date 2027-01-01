# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-31. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 31 Thursday, 2374 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 104+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.4 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.60      545  |   +6.66    1 |   +3.94   11 |  +48.59    3 |  LSU
   2  Jada Williams             = +10.34      535  |   +5.74    8 |   +4.60    2 |  +48.77    2 |  LSU
   3  JuJu Watkins              =  +9.20      507  |   +4.19   44 |   +5.01    1 |  +29.75  101 |  Southern California
   4  Aubrey Galvan             =  +9.10      475  |   +6.31    4 |   +2.78   85 |  +38.34   27 |  Vanderbilt
   5  Olivia Olson              =  +9.08      419  |   +5.28   13 |   +3.80   17 |  +40.84   15 |  Michigan
   6  Saniyah Hall              =  +9.01      444  |   +4.74   27 |   +4.27    5 |  +32.50   73 |  Southern California
   7  Breya Cunningham          =  +8.99      411  |   +6.08    6 |   +2.91   70 |  +39.87   20 |  Texas
   8  Tessa Johnson             =  +8.94      498  |   +6.58    2 |   +2.36  151 |  +34.45   58 |  South Carolina
   9  Syla Swords               =  +8.84      426  |   +5.27   15 |   +3.57   28 |  +40.14   19 |  Michigan
  10  Joyce Edwards             =  +8.71      436  |   +6.49    3 |   +2.22  190 |  +36.52   38 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Zamareya Jones            =  +8.62      440  |   +5.36   12 |   +3.26   41 |  +34.74   54 |  Louisville
  12  Ajsa Sivka                =  +8.45      396  |   +4.77   26 |   +3.68   20 |  +40.42   17 |  Kentucky
  13  Jenica Lewis              =  +8.28      455  |   +5.53   10 |   +2.75   89 |  +23.83  226 |  Notre Dame
  14  Agot Makeer               =  +8.26      428  |   +5.91    7 |   +2.35  153 |  +33.68   62 |  South Carolina
  15  Jayda Clark               =  +8.19      473  |   +4.98   19 |   +3.22   44 |  +35.49   44 |  Texas
  16  Te'Yala Delfosse          =  +7.90      404  |   +4.81   25 |   +3.09   51 |  +39.23   24 |  Michigan
  17  Grace Knox                =  +7.87      415  |   +4.04   49 |   +3.83   14 |  +49.93    1 |  LSU
  18  Yuting Deng               =  +7.84      405  |   +6.29    5 |   +1.54  418 |  +28.19  128 |  Oklahoma St.
  19  Sarah Strong              =  +7.82      523  |   +4.22   43 |   +3.61   27 |  +16.68  437 |  UConn
  20  Mikayla Blakes            =  +7.77      493  |   +4.29   40 |   +3.48   32 |  +35.39   45 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Clara Strack              =  +7.59      365  |   +3.58   87 |   +4.01    8 |  +41.01   14 |  Kentucky
  22  Bryanna Preston           =  +7.53      420  |   +4.54   31 |   +2.99   64 |  +33.54   64 |  Texas
  23  Jaloni Cambridge          =  +7.46      466  |   +5.39   11 |   +2.07  232 |  +27.10  148 |  Ohio St.
  24  Tajianna Roberts          =  +7.45      483  |   +4.85   22 |   +2.61  110 |  +31.57   81 |  Louisville
  25  Madison Booker            =  +7.45      522  |   +5.21   16 |   +2.24  181 |  +32.31   76 |  Texas
  26  Kathy-Emma Otto           =  +7.37      289  |   +3.55   90 |   +3.82   15 |  +33.00   70 |  Michigan St.
  27  Kennedy Smith             =  +7.35      466  |   +3.90   63 |   +3.46   35 |  +28.48  120 |  Southern California
  28  Jazzy Davidson            =  +7.32      490  |   +4.88   21 |   +2.44  136 |  +28.72  116 |  Southern California
  29  Imari Berry               =  +7.27      413  |   +4.82   24 |   +2.45  133 |  +35.53   43 |  Louisville
  30  Gabby Minus               =  +7.25      366  |   +4.44   34 |   +2.81   82 |  +34.57   56 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Dallas Loughridge         =  +7.22      346  |   +5.28   14 |   +1.95  266 |  +39.63   22 |  Michigan
  32  Jerzy Robinson            =  +7.22      350  |   +4.39   37 |   +2.83   78 |  +34.89   52 |  South Carolina
  33  Kendall Dudley            =  +7.18      360  |   +4.68   29 |   +2.50  130 |  +39.78   21 |  Michigan
  34  Elif Istanbulluoglu       =  +7.10      353  |   +3.21  128 |   +3.89   12 |  +35.54   42 |  Louisville
  35  Jadyn Wooten              =  +7.02      462  |   +4.83   23 |   +2.19  194 |  +30.13   97 |  TCU
  36  Berry Wallace             =  +6.99      296  |   +5.74    9 |   +1.25  583 |  +40.65   16 |  Illinois
  37  Grace Grocholski          =  +6.95      447  |   +3.97   53 |   +2.97   66 |  +27.01  151 |  Minnesota
  38  Jovana Popovic            =  +6.94      523  |   +3.91   59 |   +3.03   57 |  +14.99  497 |  UConn
  39  Donovyn Hunter            =  +6.90      402  |   +3.63   81 |   +3.27   40 |  +21.31  275 |  UCLA
  40  Chloe Kitts               =  +6.86      372  |   +3.88   65 |   +2.98   65 |  +34.39   59 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Avery Howell              =  +6.85      357  |   +4.65   30 |   +2.20  192 |  +33.58   63 |  Washington
  42  Hannah Hidalgo            =  +6.81      577  |   +4.70   28 |   +2.11  218 |  +20.36  296 |  Notre Dame
  43  Leila Wells               =  +6.81      458  |   +4.05   47 |   +2.75   88 |  +29.63  104 |  Virginia Tech
  44  Samyha Suffren            =  +6.75      415  |   +4.22   42 |   +2.53  123 |  +30.68   93 |  Virginia Tech
  45  KK Arnold                 =  +6.73      451  |   +3.43  104 |   +3.30   39 |  +16.83  434 |  UConn
  46  Sienna Betts              =  +6.72      384  |   +2.20  315 |   +4.52    3 |  +21.73  268 |  UCLA
  47  Gal Raviv                 =  +6.71      571  |   +3.52   95 |   +3.19   47 |  +23.62  228 |  Miami (FL)
  48  Sayvia Sellers            =  +6.66      392  |   +4.89   20 |   +1.77  323 |  +30.12   99 |  Washington
  49  Tianna Thompson           =  +6.62      363  |   +4.04   50 |   +2.59  115 |  +34.63   55 |  Baylor
  50  Kate Koval                =  +6.62      394  |   +3.94   56 |   +2.68  100 |  +31.20   89 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Chazadi Wright            =  +6.55      453  |   +3.90   61 |   +2.64  108 |  +24.47  204 |  Iowa
  52  Riley Nelson              =  +6.52      321  |   +2.79  186 |   +3.74   18 |  +18.92  339 |  Duke
  53  Addy Nyemchek             =  +6.51      437  |   +3.92   58 |   +2.59  113 |  +24.56  201 |  Indiana
  54  Taissa Queiroz            =  +6.47      333  |   +3.08  143 |   +3.39   37 |  +25.50  180 |  North Carolina
  55  ZaKiyah Johnson           =  +6.41      410  |   +3.35  113 |   +3.07   54 |  +48.31    4 |  LSU
  56  Diana Collins             =  +6.39      357  |   +2.74  192 |   +3.65   24 |  +37.74   30 |  Kentucky
  57  Zya Vann                  =  +6.32      398  |   +3.44  102 |   +2.88   73 |  +33.42   67 |  Texas
  58  Jada Eads                 =  +6.30      393  |   +3.62   84 |   +2.67  102 |  +28.19  127 |  Tennessee
  59  Kaylene Smikle            =  +6.29      431  |   +4.07   46 |   +2.22  188 |  +30.13   98 |  Tennessee
  60  Britt Prince              =  +6.29      373  |   +3.62   83 |   +2.67  104 |  +31.34   85 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Milou van Vliet           =  +6.27      257  |   +3.53   94 |   +2.74   92 |  +27.20  145 |  Fairfield
  62  Laci Steele               =  +6.24      296  |   +2.22  308 |   +4.02    7 |  +29.06  113 |  Wisconsin
  63  LeeLee Bell               =  +6.24      420  |   +3.19  129 |   +3.05   56 |  +26.29  168 |  Oklahoma
  64  Amari Whiting             =  +6.19      348  |   +2.36  270 |   +3.84   13 |  +26.84  155 |  Iowa
  65  Kennedy Blair             =  +6.19      427  |   +3.93   57 |   +2.26  177 |  +26.10  172 |  Michigan St.
  66  McKenna Woliczko          =  +6.18      363  |   +5.17   17 |   +1.01  735 |  +27.80  136 |  Iowa
  67  Ahnay Adams               =  +6.18      501  |   +3.65   80 |   +2.53  125 |  +24.67  198 |  Miami (FL)
  68  Jordyn Jackson            =  +6.18      255  |   +3.74   70 |   +2.44  135 |  +31.40   84 |  Maryland
  69  Trinity Turner            =  +6.16      449  |   +4.43   35 |   +1.74  337 |  +28.41  122 |  Baylor
  70  Jordan Lee                =  +6.16      472  |   +3.39  108 |   +2.77   86 |  +31.29   86 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  MiLaysia Fulwiley         =  +6.15      399  |   +3.49   97 |   +2.67  105 |  +44.42    9 |  LSU
  72  Alicia Tournebize         =  +6.14      203  |   +2.71  201 |   +3.43   36 |  +44.49    8 |  South Carolina
  73  Mackenly Randolph         =  +6.13      341  |   +5.05   18 |   +1.08  690 |  +32.73   72 |  Louisville
  74  Jade Tillman              =  +6.11      317  |   +4.01   51 |   +2.11  221 |  +29.04  114 |  Ole Miss
  75  Liv McGill                =  +6.10      405  |   +4.45   33 |   +1.65  375 |  +26.06  174 |  Oklahoma St.
  76  Laila Hull                =  +6.09      305  |   +3.69   75 |   +2.40  146 |  +26.22  169 |  North Carolina
  77  Alana Obianozie           =  +6.08      367  |   +2.60  225 |   +3.48   31 |  +24.30  208 |  Louisiana Tech
  78  Tilda Trygger             =  +6.07      340  |   +3.55   91 |   +2.52  126 |  +31.09   91 |  Washington
  79  Taylor Stremlow           =  +6.06      297  |   +3.96   54 |   +2.09  224 |  +28.04  130 |  Iowa
  80  Addi Mack                 =  +6.05      404  |   +3.23  125 |   +2.82   80 |  +22.38  251 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Amarachi Kimpson          =  +5.98      505  |   +3.10  141 |   +2.88   74 |  +24.14  217 |  Miami (FL)
  82  Ashlynn Shade             =  +5.87      452  |   +4.12   45 |   +1.75  327 |  +15.25  485 |  UConn
  83  Favour Nwaedozi           =  +5.85      384  |   +3.28  117 |   +2.58  117 |  +26.65  161 |  Mississippi St.
  84  Gretchen Dolan            =  +5.80      364  |   +3.90   62 |   +1.90  282 |  +35.12   49 |  Illinois
  85  Destiny Jackson           =  +5.78      300  |   +3.46   99 |   +2.32  163 |  +39.24   23 |  Illinois
  86  Kennedy Simpson           =  +5.74      269  |   +3.21  127 |   +2.53  124 |  +31.14   90 |  Tulane
  87  Zahirah Walton            =  +5.69      416  |   +2.69  208 |   +3.00   63 |  +19.56  320 |  West Virginia
  88  Aaliyah Crump             =  +5.68      360  |   +2.54  235 |   +3.14   50 |  +15.47  475 |  Duke
  89  Natalie Potts             =  +5.66      289  |   +3.68   77 |   +1.98  253 |  +33.37   69 |  Nebraska
  90  Ava Heiden                =  +5.65      344  |   +2.12  339 |   +3.53   29 |  +26.43  164 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tamar Singer              =  +5.64      547  |   +1.83  424 |   +3.81   16 |  +24.41  206 |  Butler
  92  Brooklyn Stewart          =  +5.62      341  |   +2.94  160 |   +2.68   99 |  +29.44  107 |  Oklahoma
  93  Asia Boone                =  +5.61      380  |   +3.25  123 |   +2.36  152 |  +36.22   40 |  Kentucky
  94  Allison Weidner           =  +5.60      249  |   +2.94  158 |   +2.66  106 |  +36.59   37 |  Nebraska
  95  Alayna West               =  +5.60      423  |   +2.79  183 |   +2.82   81 |  +28.55  119 |  Alabama
  96  Emely Rodriguez           =  +5.57      350  |   +1.61  509 |   +3.95    9 |  +17.84  384 |  Syracuse
  97  Clara Bielefeld           =  +5.53      300  |   +1.88  405 |   +3.65   22 |  +33.47   65 |  TCU
  98  Natalie Kussow            =  +5.53      413  |   +4.48   32 |   +1.04  719 |  +27.30  143 |  Minnesota
  99  Uche Izoje                =  +5.52      449  |   +2.05  354 |   +3.47   33 |  +15.39  478 |  Syracuse
 100  Monique Bobongie          =  +5.51      359  |   +2.68  210 |   +2.83   79 |  +27.96  133 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Laila Reynolds            =  +5.51      362  |   +1.89  393 |   +3.61   26 |  +42.49   13 |  LSU
 102  Devin Coppinger           =  +5.48      394  |   +4.43   36 |   +1.05  713 |  +28.00  131 |  Washington
 103  Toby Fournier             =  +5.48      332  |   +2.74  193 |   +2.74   94 |  +15.69  467 |  Duke
 104  Kate Sears                =  +5.47      416  |   +3.69   74 |   +1.78  320 |  +28.66  118 |  Virginia Tech
 105  Fadima Tall               =  +5.46      409  |   +4.00   52 |   +1.46  460 |  +12.31  603 |  Princeton
 106  KK Bransford              =  +5.46      375  |   +2.50  244 |   +2.96   68 |  +19.48  322 |  UCLA
 107  Jacy Abii                 =  +5.42      459  |   +3.96   55 |   +1.46  462 |  +20.55  290 |  Notre Dame
 108  Ava Watson                =  +5.37      442  |   +2.69  209 |   +2.68  101 |  +23.92  222 |  Ohio St.
 109  Sahara Williams           =  +5.36      464  |   +3.07  144 |   +2.29  168 |  +24.65  199 |  Oklahoma
 110  Maddie Webber             =  +5.36      327  |   +3.65   79 |   +1.70  355 |  +35.19   48 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Courtney Ogden            =  +5.33      264  |   +1.38  623 |   +3.95   10 |  +39.17   25 |  Michigan
 112  Kate Harpring             =  +5.32      450  |   +2.72  198 |   +2.60  111 |  +17.59  400 |  North Carolina
 113  Lizzy Spaight             =  +5.27      164  |   +2.96  155 |   +2.31  164 |  +44.07   12 |  Texas
 114  Rashunda Jones            =  +5.26      469  |   +2.67  211 |   +2.59  114 |  +23.05  238 |  Arizona St.
 115  Anovia Sheals             =  +5.26      509  |   +2.85  173 |   +2.41  143 |  +10.72  657 |  George Mason
 116  Blanca Quinonez           =  +5.26      369  |   +2.24  298 |   +3.01   60 |  +15.34  482 |  UConn
 117  Amiah Hargrove            =  +5.25      280  |   +1.78  445 |   +3.47   34 |  +33.40   68 |  Nebraska
 118  Tara Daye                 =  +5.24      448  |   +3.73   71 |   +1.51  437 |  +24.15  216 |  Rutgers
 119  Zakiya Stephenson         =  +5.23      440  |   +2.49  246 |   +2.74   91 |  +17.11  424 |  James Madison
 120  Claire Johnson            =  +5.23      402  |   +2.90  165 |   +2.32  161 |  +19.24  327 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Delaney Thomas            =  +5.20      333  |   +2.90  166 |   +2.30  165 |  +15.38  480 |  Duke
 122  Ashlyn Watkins            =  +5.17      326  |   +2.51  239 |   +2.66  107 |  +31.45   83 |  South Carolina
 123  Savannah Swords           =  +5.10      329  |   +3.73   72 |   +1.37  514 |  +34.14   60 |  Kentucky
 124  Sophia Vital              =  +5.09      458  |   +3.04  147 |   +2.05  236 |  +18.72  348 |  Rhode Island
 125  Gia Cooke                 =  +5.07      448  |   +3.62   82 |   +1.44  467 |  +18.41  359 |  West Virginia
 126  Kylee Kitts               =  +5.06      377  |   +3.43  105 |   +1.63  384 |  +26.20  170 |  Ohio St.
 127  Solè Williams             =  +5.03      404  |   +3.45  101 |   +1.59  403 |  +17.59  399 |  Florida St.
 128  Audi Crooks               =  +5.03      394  |   +3.18  132 |   +1.85  299 |  +24.25  212 |  Oklahoma St.
 129  Karlee White              =  +5.01      417  |   +3.66   78 |   +1.35  529 |   +6.23  968 |  Harvard
 130  Theryn Hallock            =  +4.98      306  |   +2.55  233 |   +2.43  141 |  +26.88  154 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Kennedy Fauntleroy        =  +4.97      413  |   +3.57   88 |   +1.41  497 |  +24.24  213 |  Tennessee
 132  Daniela Abies             =  +4.97      440  |   +3.74   68 |   +1.23  590 |  +19.16  329 |  St. John's (NY)
 133  Mia Woolfolk              =  +4.96      386  |   +2.89  167 |   +2.07  233 |  +33.98   61 |  Vanderbilt
 134  Sara Sambolic             =  +4.96      220  |   +2.88  169 |   +2.08  227 |  +31.48   82 |  Michigan St.
 135  Anna Minaeva              =  +4.96      273  |   +2.99  152 |   +1.97  257 |  +45.20    6 |  LSU
 136  Libby Fandel              =  +4.95      500  |   +3.25  124 |   +1.70  357 |   +9.35  739 |  Kansas
 137  Reese Beaty               =  +4.93      453  |   +3.00  151 |   +1.93  271 |  +22.95  241 |  Mississippi St.
 138  Jessie-May Hall           =  +4.91      318  |   +4.27   41 |   +0.64 1023 |  +28.00  132 |  TCU
 139  Divine Tumba              =  +4.88      250  |   +2.43  260 |   +2.45  132 |  +24.45  205 |  West Virginia
 140  Aaliyah Chavez            =  +4.88      426  |   +2.25  297 |   +2.63  109 |  +20.05  305 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Lena Girardi              =  +4.88      427  |   +2.67  212 |   +2.21  191 |  +17.66  394 |  Utah
 142  Shaila Nde                =  +4.87      448  |   +2.70  206 |   +2.17  199 |  +18.31  365 |  Kansas St.
 143  Olivia Vukosa             =  +4.84      244  |   +1.60  515 |   +3.24   42 |  +18.85  343 |  UConn
 144  Talaysia Cooper           =  +4.84      385  |   +1.17  717 |   +3.67   21 |  +25.29  185 |  Ole Miss
 145  Naomi Jones               =  +4.83      333  |   +3.16  133 |   +1.67  366 |  +26.57  162 |  Alabama
 146  Clara Silva               =  +4.82      413  |   +2.77  188 |   +2.05  237 |  +26.94  153 |  TCU
 147  Autumn Fleary             =  +4.81      343  |   +3.16  135 |   +1.65  373 |  +14.17  530 |  Duke
 148  Gina Garcia               =  +4.80      466  |   +3.28  116 |   +1.52  432 |  +17.44  408 |  Kansas St.
 149  Naomi White               =  +4.76      392  |   +2.82  177 |   +1.95  265 |  +25.08  189 |  Tennessee
 150  Me'Arah O'Neal            =  +4.76      340  |   +1.96  378 |   +2.81   83 |  +37.16   33 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Maya Makalusky            =  +4.73      361  |   +2.87  171 |   +1.87  288 |  +25.28  186 |  Indiana
 152  McKinna Brackens          =  +4.71      435  |   +3.54   92 |   +1.17  634 |  +23.54  232 |  Arizona St.
 153  Aaliyah Moore             =  +4.71      307  |   +2.72  199 |   +1.99  252 |  +26.35  165 |  Tennessee
 154  Mackenzie Nelson          =  +4.70      475  |   +0.49 1178 |   +4.20    6 |  +19.90  315 |  Clemson
 155  Lanie Grant               =  +4.70      414  |   +3.91   60 |   +0.79  886 |  +25.69  178 |  TCU
 156  Madison Francis           =  +4.66      434  |   +3.74   69 |   +0.92  791 |  +23.03  239 |  Mississippi St.
 157  Madison Morson            =  +4.65      377  |   +1.00  805 |   +3.65   23 |  +22.32  253 |  Arizona St.
 158  Kaleo Anderson            =  +4.65      316  |   +1.69  479 |   +2.96   67 |  +27.85  134 |  Virginia Tech
 159  Kailey Woolston           =  +4.64      440  |   +2.62  219 |   +2.02  245 |  +18.70  350 |  BYU
 160  Ayla McDowell             =  +4.63      127  |   +2.37  268 |   +2.26  176 |  +44.90    7 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Hilke Feldrappe           =  +4.63      416  |   +1.57  531 |   +3.05   55 |  +10.87  647 |  Columbia
 162  Justine Loubens           =  +4.59      134  |   +2.74  194 |   +1.85  297 |  +44.11   11 |  South Carolina
 163  Jessica Dimaro            =  +4.58      260  |   +1.57  532 |   +3.01   59 |  +30.44   95 |  Virginia Tech
 164  Kymora Johnson            =  +4.58      558  |   +4.32   38 |   +0.25 1384 |  +11.18  636 |  Virginia
 165  Desiree Wooten            =  +4.58      509  |   +2.46  255 |   +2.12  213 |  +12.03  616 |  NC State
 166  Skye Belker               =  +4.57      402  |   +1.68  484 |   +2.89   71 |  +11.58  626 |  Princeton
 167  Mykelle Richards          =  +4.55      215  |   +1.47  572 |   +3.08   53 |  +35.33   47 |  Alabama
 168  Adriana Díaz              =  +4.54      212  |   +4.05   48 |   +0.49 1146 |  +29.19  111 |  Ohio St.
 169  Kennedy Cambridge         =  +4.52      454  |   +0.84  901 |   +3.68   19 |  +22.63  248 |  Ohio St.
 170  Stailee Heard             =  +4.51      459  |   +3.19  131 |   +1.32  548 |  +21.51  272 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Diawna Carter-Hartley     =  +4.50      307  |   +2.76  190 |   +1.74  335 |  +10.50  667 |  Xavier
 172  Lola Lampley              =  +4.50      242  |   +1.92  384 |   +2.58  116 |  +45.70    5 |  LSU
 173  Jamison Philip            =  +4.49      239  |   +1.27  670 |   +3.22   43 |  +18.70  349 |  Montana St.
 174  Mia Pauldo                =  +4.48      550  |   +3.04  148 |   +1.44  473 |  +20.05  306 |  Rutgers
 175  Gianna Corbitt            =  +4.47      354  |   +1.73  462 |   +2.74   93 |  +24.28  209 |  Miami (FL)
 176  Amori Jarrett             =  +4.46      293  |   +2.35  271 |   +2.11  220 |  +22.18  256 |  Rhode Island
 177  Laia Conesa               =  +4.45      379  |   +3.22  126 |   +1.23  594 |  +18.04  378 |  Utah
 178  Kennedy Klick             =  +4.44      225  |   +3.38  110 |   +1.06  704 |  +29.73  102 |  Minnesota
 179  Taliyah Henderson         =  +4.42      377  |   +1.98  369 |   +2.44  137 |  +20.78  286 |  Clemson
 180  Shay Bollin               =  +4.42      244  |   +2.32  285 |   +2.10  222 |  +28.29  125 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Qadence Samuels           =  +4.41      486  |   +2.70  204 |   +1.71  352 |  +11.13  637 |  NC State
 182  Jess-Mine Zodia           =  +4.40      329  |   +2.02  361 |   +2.39  148 |  +24.67  197 |  Miami (FL)
 183  Elsa Lemmilä              =  +4.39      370  |   +1.39  619 |   +3.00   62 |  +24.17  215 |  Ohio St.
 184  Aniya Trent               =  +4.39      386  |   +2.75  191 |   +1.64  379 |  +27.43  142 |  Virginia Tech
 185  Bri McDaniel              =  +4.38      326  |   +2.23  303 |   +2.15  204 |  +17.17  422 |  Maryland
 186  Meghan Andersen           =  +4.37      429  |   +2.87  170 |   +1.50  443 |  +16.52  440 |  Fairfield
 187  Meredith Mayes            =  +4.36      193  |   +3.04  149 |   +1.32  546 |  +25.72  177 |  Abilene Christian
 188  Chyra Evans               =  +4.35      373  |   +2.31  288 |   +2.04  242 |  +18.33  364 |  Utah
 189  Jill Jekot                =  +4.33      345  |   +2.42  262 |   +1.91  278 |   +6.46  949 |  Saint Joseph's
 190  Madison O'Connor          =  +4.33      196  |   +0.99  810 |   +3.33   38 |  +19.95  312 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Nunu Agara                =  +4.32      373  |   +1.44  588 |   +2.88   72 |  +19.07  332 |  Maryland
 192  Addison Harris            =  +4.32      254  |   +0.02 1553 |   +4.30    4 |  +15.54  472 |  Montana St.
 193  Hannah Chicken            =  +4.32      369  |   +2.78  187 |   +1.53  425 |  +16.38  447 |  Illinois St.
 194  Cassie Gallagher          =  +4.31      467  |   +2.60  223 |   +1.71  349 |   +8.57  798 |  Marshall
 195  Tzoana Tampakou           =  +4.31      285  |   +1.83  422 |   +2.48  131 |  +20.97  283 |  Kansas St.
 196  Brooke Moore              =  +4.31      297  |   +2.09  344 |   +2.22  189 |  +22.74  245 |  St. John's (NY)
 197  Gisella Maul              =  +4.30      376  |   +2.63  218 |   +1.67  365 |  +18.65  351 |  California
 198  Ashley Sofilkanich        =  +4.27      221  |   +2.10  342 |   +2.18  197 |  +40.21   18 |  Michigan
 199  Bella Hines               =  +4.27      289  |   +2.13  336 |   +2.14  208 |  +31.67   80 |  TCU
 200  Elodie Lutbert            =  +4.26      396  |   +2.81  180 |   +1.45  464 |  +12.92  578 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Timea Gardiner            =  +4.25      345  |   +2.35  274 |   +1.91  280 |  +19.24  326 |  UCLA
 202  Carys Baker               =  +4.23      353  |   +2.34  277 |   +1.89  284 |  +31.28   87 |  Louisville
 203  Jasmine Brown-Hagger      =  +4.22      327  |   +1.93  381 |   +2.28  169 |  +33.45   66 |  Illinois
 204  Taylor Feldman            =  +4.21      158  |   +2.14  335 |   +2.07  231 |  +25.54  179 |  High Point
 205  Milan Brown               =  +4.18      433  |   +0.67 1030 |   +3.51   30 |  +18.26  366 |  Georgia
 206  Aaliyah Guyton            =  +4.18      329  |   +3.85   66 |   +0.33 1312 |  +32.42   75 |  Illinois
 207  Ayanna-Sarai Darrington   =  +4.18      237  |   +1.77  448 |   +2.41  144 |  +27.45  141 |  Arizona St.
 208  Jhai Johnson              =  +4.15      269  |   +2.95  157 |   +1.20  611 |  +36.69   36 |  Vanderbilt
 209  Alex-Anne Bessette        =  +4.15      264  |   +3.14  138 |   +1.00  740 |  +20.00  308 |  Iowa St.
 210  Judit Valero              =  +4.12      445  |   +0.92  859 |   +3.20   45 |  +23.91  223 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ace Austin                =  +4.11      574  |   +3.33  114 |   +0.78  897 |  +21.58  271 |  Alabama
 212  Tori Oehrlein             =  +4.10      266  |   +3.69   76 |   +0.42 1221 |  +28.30  124 |  Minnesota
 213  Khamil Pierre             =  +4.09      494  |   +3.57   89 |   +0.52 1125 |  +11.11  638 |  NC State
 214  Fatmata Janneh            =  +4.09      365  |   +3.07  145 |   +1.02  733 |  +26.07  173 |  Tennessee
 215  Chloe Briggs              =  +4.07      423  |   +1.98  372 |   +2.09  226 |   +9.62  719 |  California Baptist
 216  Savannah Catalon          =  +4.07      463  |   +1.53  545 |   +2.54  121 |   +5.76 1003 |  Seton Hall
 217  Leah Macy                 =  +4.06      545  |   +2.38  266 |   +1.68  363 |  +16.95  427 |  Notre Dame
 218  Jada Richard              =  +4.05      469  |   +2.50  243 |   +1.54  419 |  +21.10  280 |  Ole Miss
 219  Stefanie Ingram           =  +4.04      469  |   +3.31  115 |   +0.73  935 |  +15.96  461 |  South Fla.
 220  Mecailin Marshall         =  +4.03      320  |   +2.49  247 |   +1.55  415 |  +15.08  492 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Olivia Hutcherson         =  +4.03      373  |   +1.65  491 |   +2.38  149 |   +9.92  698 |  Princeton
 222  Fatou Diakite             =  +4.03      363  |   +3.15  137 |   +0.88  826 |  +18.21  369 |  South Fla.
 223  Kennedie Shuler           =  +4.02      419  |   +2.47  251 |   +1.55  413 |   +7.01  904 |  Oregon St.
 224  Kristina Ouimette         =  +4.02      350  |   +3.27  118 |   +0.74  927 |  +13.01  572 |  Green Bay
 225  Lili Krasovec             =  +4.01      399  |   +1.75  458 |   +2.26  179 |  +24.38  207 |  Butler
 226  Ny'Ceara Pryor            =  +4.01      512  |   +2.33  283 |   +1.69  361 |  +17.28  414 |  St. John's (NY)
 227  Aryss Macktoon            =  +4.01      199  |   +2.06  351 |   +1.95  262 |  +29.08  112 |  Mississippi St.
 228  Nya Smith                 =  +4.01      487  |   +1.93  382 |   +2.08  229 |  +18.25  367 |  Georgia
 229  Sara Okeke                =  +4.01      336  |   +3.60   86 |   +0.40 1234 |  +28.68  117 |  Southern California
 230  Caliyah DeVillasee        =  +4.00      454  |   +2.14  334 |   +1.86  291 |   +9.55  724 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sienna Harvey             =  +3.99      443  |   +2.04  356 |   +1.95  264 |  +14.85  503 |  Iowa St.
 232  Jordan Speiser            =  +3.98      403  |   +2.38  267 |   +1.60  396 |  +22.02  262 |  Oklahoma
 233  Maddi Stewart             =  +3.98      177  |   +0.95  836 |   +3.03   58 |  +37.38   31 |  Nebraska
 234  Mara Braun                =  +3.98      449  |   +3.19  130 |   +0.79  884 |  +22.80  243 |  Minnesota
 235  Brooklyn Meyer            =  +3.97      355  |   +3.50   96 |   +0.47 1167 |   +5.40 1036 |  South Dakota St.
 236  Kenzie Hare               =  +3.96      435  |   +2.17  327 |   +1.80  311 |  +21.30  276 |  Indiana
 237  Taryn Sides               =  +3.96      530  |   +0.78  933 |   +3.18   49 |  +15.12  490 |  Kansas St.
 238  Lety Vasconcelos          =  +3.95      227  |   +1.24  689 |   +2.72   96 |  +37.18   32 |  Illinois
 239  Kennadi Williams          =  +3.93      243  |   +0.73  970 |   +3.20   46 |  +31.83   78 |  Nebraska
 240  Ashlyn Koupal             =  +3.93      259  |   +3.11  140 |   +0.82  868 |  +29.33  109 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Nevaeh Foster             =  +3.93      414  |   +1.81  430 |   +2.11  219 |  +14.65  509 |  UIC
 242  Tanja Valancic            =  +3.92      391  |   +2.51  240 |   +1.41  494 |   +2.44 1286 |  Washington St.
 243  Johnea Donahue            =  +3.92      467  |   +3.78   67 |   +0.14 1491 |   +8.38  810 |  Georgetown
 244  Avary Cain                =  +3.92      429  |   +3.15  136 |   +0.76  908 |  +13.72  544 |  Oregon
 245  Emilee Skinner            =  +3.88      271  |   +2.28  292 |   +1.60  393 |  +12.99  573 |  Duke
 246  Lainie Douglas            =  +3.88      364  |   +2.94  159 |   +0.94  785 |  +12.14  608 |  Missouri St.
 247  Evalyse Cole              =  +3.86      315  |   +1.00  803 |   +2.86   77 |   +9.44  730 |  Toledo
 248  Tianna Chambers           =  +3.85      410  |   +1.62  505 |   +2.23  184 |  +24.01  220 |  Alabama
 249  Marley Washenitz          =  +3.85      264  |   +3.36  112 |   +0.49 1140 |   +9.85  704 |  UNLV
 250  Camille Williams          =  +3.84      128  |   +2.92  162 |   +0.92  797 |  +44.29   10 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Alisa Williams            =  +3.84      247  |   +2.29  291 |   +1.54  416 |  +26.04  175 |  Indiana
 252  Ariyana Cradle            =  +3.83      221  |   +1.86  411 |   +1.97  256 |  +31.25   88 |  Louisville
 253  Kayla Nelms               =  +3.83      233  |   +3.01  150 |   +0.81  869 |  +28.98  115 |  Baylor
 254  Marta Llompart            =  +3.83      480  |   +2.22  307 |   +1.61  389 |  +10.15  680 |  Houston
 255  Rhyan Mogel               =  +3.79      345  |   +1.49  563 |   +2.30  166 |  +13.98  536 |  Portland
 256  Trinity Jones             =  +3.79      320  |   +0.60 1091 |   +3.19   48 |  +19.24  325 |  Maryland
 257  Mekhia Chase              =  +3.79      415  |   +2.85  174 |   +0.94  784 |  +15.80  464 |  Fresno St.
 258  Gracie Merkle             =  +3.78      275  |   +2.63  216 |   +1.15  641 |  +27.19  146 |  Minnesota
 259  Isimenme Ozzy-Momodu      =  +3.76      257  |   +2.62  220 |   +1.14  645 |  +26.72  157 |  Oklahoma
 260  Cearah Parchment          =  +3.75      166  |   +2.72  197 |   +1.03  727 |  +38.25   28 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Madison St. Rose          =  +3.75      499  |   +3.88   64 |   -0.13 1780 |  +17.51  403 |  Notre Dame
 262  Oluchi Okananwa           =  +3.75      349  |   +3.54   93 |   +0.21 1425 |  +17.91  380 |  Maryland
 263  Alexia Weaver             =  +3.74      417  |   +2.15  330 |   +1.60  395 |  +17.75  392 |  Louisiana Tech
 264  Logan Nissley             =  +3.73      209  |   +3.12  139 |   +0.61 1055 |  +27.73  137 |  Nebraska
 265  Ambrosia Cole             =  +3.73      462  |   +1.43  592 |   +2.29  167 |  +11.33  633 |  Texas Tech
 266  Ryann Bennett             =  +3.72      264  |   +3.25  121 |   +0.46 1174 |  +25.46  183 |  Southern California
 267  Jordan Marshall           =  +3.71      395  |   +1.21  701 |   +2.51  129 |  +19.23  328 |  Louisiana Tech
 268  Anaya Hardy               =  +3.68      444  |   +1.89  394 |   +1.78  317 |  +17.65  397 |  Notre Dame
 269  Ari Long                  =  +3.67      493  |   +1.89  392 |   +1.78  321 |  +10.96  640 |  Oregon
 270  Taliah Scott              =  +3.66      454  |   +2.91  163 |   +0.76  914 |  +24.91  191 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Rylie Theuerkauf          =  +3.65      297  |   +1.77  450 |   +1.88  287 |  +27.21  144 |  Tennessee
 272  Leia Edwards              =  +3.64      258  |   +2.53  236 |   +1.11  672 |   +8.96  764 |  Lehigh
 273  Fliss Henderson           =  +3.64      376  |   +2.22  310 |   +1.42  486 |   +7.99  835 |  Columbia
 274  Kimora Fields             =  +3.63      280  |   +2.21  311 |   +1.42  491 |  +22.78  244 |  Clemson
 275  Janeya Grant              =  +3.62      386  |   +1.43  591 |   +2.19  196 |  +19.10  330 |  St. John's (NY)
 276  Lainey Spear              =  +3.61      313  |   +2.20  313 |   +1.41  496 |  +14.87  502 |  Portland
 277  Nevaeh Jackson            =  +3.59      503  |   +1.77  452 |   +1.82  303 |  +22.51  250 |  Butler
 278  Katie Vasecka             =  +3.58      362  |   +2.41  264 |   +1.17  630 |   +4.41 1133 |  South Dakota St.
 279  Skye Owen                 =  +3.57      312  |   +2.21  312 |   +1.37  516 |  +20.16  302 |  Florida
 280  Katie Fiso                =  +3.57      562  |   +3.61   85 |   -0.03 1671 |  +10.18  678 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Melissa Guillet           =  +3.56      344  |   +2.97  153 |   +0.59 1070 |  +22.32  252 |  Mississippi St.
 282  Lay Fantroy               =  +3.55      429  |   +1.31  649 |   +2.24  180 |  +20.80  285 |  Texas St.
 283  Kennedy Sanders           =  +3.55      344  |   +2.51  241 |   +1.05  718 |  +13.26  561 |  Colorado
 284  Moriah Murray             =  +3.55      433  |   +3.25  122 |   +0.30 1342 |  +14.77  506 |  Florida
 285  Taryn Barbot              =  +3.55      551  |   +2.73  196 |   +0.82  866 |  +16.91  430 |  Pittsburgh
 286  Kate Novik                =  +3.54      354  |   +0.97  820 |   +2.57  118 |  +17.60  398 |  South Fla.
 287  Adeang Ring               =  +3.54      241  |   +1.71  470 |   +1.82  305 |  +15.35  481 |  Virginia
 288  Rusne Augustinaite        =  +3.54      282  |   +1.40  612 |   +2.13  209 |  +22.20  254 |  Clemson
 289  Madison Greene            =  +3.53      290  |   +1.34  640 |   +2.19  195 |  +31.74   79 |  Vanderbilt
 290  Macie Arzner              =  +3.53      299  |   +1.42  600 |   +2.12  216 |  +19.09  331 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Claire O'Connor           =  +3.53      226  |   +2.09  343 |   +1.44  471 |  +17.65  395 |  Colorado
 292  Reniya Kelly              =  +3.52      419  |   +2.19  317 |   +1.33  543 |  +14.31  526 |  North Carolina
 293  Julia Scott               =  +3.51      238  |   +1.96  376 |   +1.55  412 |  +23.00  240 |  Clemson
 294  Giselle Janowski          =  +3.51      241  |   +1.58  525 |   +1.93  273 |  +23.57  230 |  Wisconsin
 295  Kiyomi McMiller           =  +3.49      283  |   +1.77  449 |   +1.72  346 |  +12.50  594 |  Florida
 296  Rylee Little              =  +3.49      287  |   +2.44  258 |   +1.05  714 |  +20.30  298 |  Utah
 297  Lucia Yenes               =  +3.49      304  |   +2.84  176 |   +0.65 1015 |  +12.35  598 |  San Francisco
 298  Malia Samuels             =  +3.49      426  |   +1.72  469 |   +1.77  322 |  +20.58  289 |  Indiana
 299  Martina Borrellas         =  +3.47      348  |   +2.56  229 |   +0.91  810 |  +18.36  362 |  Rhode Island
 300  Brooke Quarles-Daniels    =  +3.46      154  |   +1.13  739 |   +2.33  159 |  +35.01   51 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Brynn McGaughy            =  +3.46      337  |   +2.07  349 |   +1.38  510 |  +27.04  149 |  Washington
 302  Brinley Cannon            =  +3.46      360  |   +1.80  439 |   +1.66  369 |  +18.35  363 |  BYU
 303  Shannon Dowell            =  +3.45      376  |   +1.31  648 |   +2.14  206 |  +16.35  448 |  California
 304  Nikki Kerstein            =  +3.44      202  |   +1.79  444 |   +1.65  374 |  +28.23  126 |  Wisconsin
 305  Ruby Whitehorn            =  +3.43      450  |   +1.83  420 |   +1.60  392 |  +20.73  287 |  Arizona St.
 306  Camdyn Nelson             =  +3.43      501  |   +2.34  276 |   +1.09  685 |   +6.55  940 |  Northwestern
 307  Dakota Howard             =  +3.42      341  |   +0.66 1034 |   +2.76   87 |  +19.68  319 |  Georgia
 308  Savannah Henderson        =  +3.41      346  |   +2.66  213 |   +0.76  915 |  +17.34  413 |  Florida St.
 309  Aliyahna Morris           =  +3.41      399  |   +2.58  226 |   +0.83  860 |   +7.32  876 |  Arizona
 310  Brooke Carlson            =  +3.41      245  |   +2.13  337 |   +1.28  565 |  +26.67  160 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Adaline Sheplee           =  +3.40      356  |   +2.77  189 |   +0.63 1032 |  +17.54  401 |  Wisconsin
 312  Jailyn Banks              =  +3.40      372  |   +1.01  797 |   +2.39  147 |  +17.65  396 |  Georgia
 313  JESSY.DIMARO              =  +3.40      130  |   +2.80  181 |   +0.60 1064 |  +38.85   26 |  Virginia Tech
 314  Aiyana Mitchell           =  +3.40      279  |   +1.38  626 |   +2.02  244 |  +32.90   71 |  Vanderbilt
 315  Carter McCray             =  +3.39      170  |   +2.33  279 |   +1.06  705 |  +26.83  156 |  Michigan St.
 316  Reychel Douglas           =  +3.37      194  |   +1.13  735 |   +2.24  182 |  +23.20  236 |  Rice
 317  Tjasa Turnsek             =  +3.36      383  |   +1.43  593 |   +1.93  274 |  +14.47  522 |  Iowa St.
 318  Prasayus Notoa            =  +3.35      358  |   +1.84  419 |   +1.52  434 |  +18.53  353 |  BYU
 319  Addison Deal              =  +3.34      369  |   +3.16  134 |   +0.18 1456 |  +18.52  354 |  Wisconsin
 320  Jocelyn Faison            =  +3.34      226  |   +1.06  769 |   +2.28  172 |  +23.46  234 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Erin Woodson              =  +3.34      235  |   +2.15  332 |   +1.19  616 |  +19.05  333 |  Abilene Christian
 322  Grace Oliver              =  +3.34      341  |   +2.28  293 |   +1.06  701 |   +6.00  984 |  Boston College
 323  Meredith Venner           =  +3.33      335  |   +2.70  205 |   +0.63 1030 |  +19.81  317 |  Pittsburgh
 324  Mary Moses Amaniyo        =  +3.33      320  |   +1.05  780 |   +2.28  170 |   +7.87  846 |  UTEP
 325  Ehis Etute                =  +3.32      481  |   +3.26  120 |   +0.06 1571 |  +11.31  635 |  Oregon
 326  Lulu Twidale              =  +3.31      470  |   +2.61  221 |   +0.70  966 |  +14.67  508 |  California
 327  Reese Ross                =  +3.31      379  |   +2.50  245 |   +0.81  875 |  +26.70  159 |  Baylor
 328  Ella Johnson              =  +3.31      229  |   -0.34 1884 |   +3.65   25 |  +14.25  529 |  Montana St.
 329  Ky'She Lunan              =  +3.31      398  |   +1.58  527 |   +1.73  342 |  +13.13  568 |  NC State
 330  Sofia Ceppellotti         =  +3.30      446  |   +2.46  252 |   +0.84  855 |  +20.85  284 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Bonnie Deas               =  +3.30      241  |   +1.51  553 |   +1.79  315 |  +24.13  219 |  UCLA
 332  Filipa Barros             =  +3.29      432  |   +2.44  257 |   +0.85  844 |  +14.83  504 |  Utah
 333  Arisa Ihara               =  +3.28      411  |   +3.06  146 |   +0.22 1421 |  +14.88  501 |  Richmond
 334  Ellie Muller              =  +3.28      307  |   +3.39  109 |   -0.10 1750 |  +15.91  462 |  Missouri
 335  Khyala Ngodu              =  +3.28      362  |   +1.77  446 |   +1.51  439 |  +16.94  429 |  West Virginia
 336  Alicia Courthiau          =  +3.27      341  |   +2.48  249 |   +0.80  879 |  +17.82  386 |  Wisconsin
 337  Hope Hassmann             =  +3.26      378  |   +2.79  184 |   +0.47 1163 |  +16.30  450 |  Idaho
 338  Chloe Sotell              =  +3.25      147  |   +1.84  418 |   +1.42  487 |  +36.96   35 |  Maryland
 339  Macie Phifer              =  +3.25      330  |   +1.32  646 |   +1.93  270 |  +20.00  307 |  Mississippi St.
 340  Ja'Mia Harris             =  +3.25      426  |   +1.85  413 |   +1.39  504 |   +9.59  720 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Emily Fisher              =  +3.24      190  |   +1.21  700 |   +2.04  243 |  +30.16   96 |  Nebraska
 342  Jaida Civil               =  +3.24      393  |   +2.22  309 |   +1.02  728 |  +21.65  269 |  Ole Miss
 343  Mya Babbitt               =  +3.24      321  |   +2.14  333 |   +1.10  678 |  +17.26  415 |  Iowa St.
 344  Taylee Chirrick           =  +3.23      332  |   +0.67 1026 |   +2.55  119 |  +10.60  661 |  Montana St.
 345  Talexa Weeter             =  +3.23      196  |   +1.47  574 |   +1.76  325 |  +26.45  163 |  Oklahoma St.
 346  Sa'Mya Wyatt              =  +3.22      399  |   +2.42  261 |   +0.80  877 |  +18.08  377 |  St. John's (NY)
 347  Ashley Knox               =  +3.21      175  |   +2.57  228 |   +0.64 1028 |  +17.20  419 |  Auburn
 348  Addison Baxter            =  +3.20      349  |   +1.69  481 |   +1.52  433 |   +9.69  715 |  Miami (OH)
 349  Clare Coyle               =  +3.20      435  |   +1.07  768 |   +2.13  210 |  +10.76  653 |  Furman
 350  Dora Toman                =  +3.20      372  |   +2.06  350 |   +1.14  654 |  +16.18  453 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Alyssa Latham             =  +3.19      330  |   +2.05  352 |   +1.14  646 |  +24.86  192 |  Virginia Tech
 352  Keira Lindemans           =  +3.18      180  |   +2.50  242 |   +0.68  988 |  +10.43  670 |  Oregon St.
 353  Addy Brown                =  +3.18      322  |   +1.79  440 |   +1.39  508 |  +15.62  469 |  UCLA
 354  Delanie Hill              =  +3.17      409  |   +2.25  296 |   +0.92  798 |  +16.47  441 |  Rhode Island
 355  Trista Fayta              =  +3.17      421  |   +2.31  286 |   +0.86  841 |  +13.19  564 |  Illinois St.
 356  Mary Ashley Stevenson     =  +3.17      374  |   +1.52  547 |   +1.65  378 |   +9.19  746 |  Columbia
 357  Mia Moore                 =  +3.16      454  |   +1.65  492 |   +1.51  436 |  +17.36  411 |  Clemson
 358  Ahrray Young              =  +3.16      301  |   +1.04  785 |   +2.12  214 |  +11.35  632 |  UC Irvine
 359  Mary-Anna Asare           =  +3.15      515  |   +2.70  203 |   +0.44 1196 |   +8.79  782 |  Virginia
 360  Sophie Burrows            =  +3.14      344  |   +3.47   98 |   -0.32 1933 |  +17.78  390 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Olivia Jones              =  +3.14      439  |   +2.53  237 |   +0.61 1051 |   +4.66 1103 |  Harvard
 362  Emma Troxell              =  +3.13      225  |   +2.29  290 |   +0.84  854 |  +21.17  279 |  Abilene Christian
 363  Cali Smallwood            =  +3.13      252  |   +2.15  331 |   +0.98  757 |  +23.85  225 |  Mississippi St.
 364  Knisha Godfrey            =  +3.13      271  |   +1.42  598 |   +1.70  353 |  +26.31  167 |  Ole Miss
 365  Saniya Jackson            =  +3.13      479  |   +1.62  507 |   +1.51  438 |  +21.94  266 |  Butler
 366  Arianna Roberson          =  +3.12      275  |   +1.72  466 |   +1.40  500 |  +10.02  689 |  Duke
 367  Saniyah King              =  +3.12      389  |   +0.53 1150 |   +2.59  112 |   +7.23  882 |  Seton Hall
 368  Zoe Best                  =  +3.12      365  |   +1.26  675 |   +1.86  295 |   +4.43 1131 |  Charlotte
 369  Halli Poock               =  +3.12      483  |   +4.32   39 |   -1.20 2695 |  +13.75  543 |  Murray St.
 370  Jade Weathersby           =  +3.11      205  |   +1.59  520 |   +1.52  430 |  +13.16  567 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Rachael Okokoh            =  +3.11      228  |   +0.25 1375 |   +2.86   76 |  +28.38  123 |  Ole Miss
 372  Shawnee Nordstrom         =  +3.10      423  |   +1.90  390 |   +1.20  609 |   +9.05  757 |  LMU (CA)
 373  Brihanna Crittendon       =  +3.10      239  |   +0.66 1040 |   +2.45  134 |  +29.29  110 |  Texas
 374  Emilee Fox                =  +3.10      364  |   +3.45  100 |   -0.35 1957 |   +4.09 1156 |  South Dakota St.
 375  Elisa Mevius              =  +3.09      443  |   +2.54  234 |   +0.55 1103 |   +9.92  697 |  Green Bay
 376  Taliyah Parker            =  +3.08      271  |   +0.67 1032 |   +2.42  142 |  +18.14  372 |  Florida
 377  Louann Battiston          =  +3.07      475  |   -0.01 1575 |   +3.08   52 |  +15.40  477 |  Rice
 378  Lilyana Fontcha           =  +3.07      234  |   +0.38 1273 |   +2.68   98 |  +16.46  443 |  New Mexico St.
 379  Izzy Sullivan             =  +3.06      209  |   +1.98  370 |   +1.08  688 |   +4.72 1100 |  Nevada
 380  Lola Donez                =  +3.06      381  |   +1.09  754 |   +1.97  258 |  +14.77  507 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Mataya Gayle              =  +3.05      376  |   +2.81  179 |   +0.25 1394 |   +9.74  711 |  Penn
 382  Madalena Amaro            =  +3.05      360  |   +0.88  881 |   +2.18  198 |  +12.22  605 |  Monmouth
 383  Jess Ross                 =  +3.05      291  |   +1.85  415 |   +1.19  615 |   +6.85  919 |  Massachusetts
 384  Albina Syla               =  +3.05      296  |   +1.91  387 |   +1.14  651 |  +18.84  344 |  California
 385  Kierra Morrow             =  +3.04      281  |   +0.64 1062 |   +2.40  145 |   +9.37  737 |  Elon
 386  Blessing Adebanjo         =  +3.04      291  |   +0.10 1479 |   +2.94   69 |  +20.20  301 |  Georgia
 387  Jianna Morris             =  +3.04      456  |   +3.43  103 |   -0.40 2001 |  +12.80  582 |  Arkansas
 388  Kierra Merchant           =  +3.03      282  |   +0.60 1095 |   +2.44  139 |   +4.40 1134 |  UTSA
 389  Mya Pauldo                =  +3.03      304  |   +0.60 1094 |   +2.43  140 |  +21.21  278 |  Rutgers
 390  Ines Garcia Monje         =  +3.02      249  |   +1.27  668 |   +1.75  328 |  +12.01  617 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Leah Harmon               =  +3.02      342  |   +2.36  269 |   +0.65 1016 |  +23.49  233 |  Minnesota
 392  Anete Adler               =  +3.01      107  |   +1.88  401 |   +1.13  656 |  +27.04  150 |  Colorado
 393  Ashlinn James             =  +3.01      177  |   +1.54  541 |   +1.47  457 |  +27.84  135 |  Indiana
 394  Rainey Welson             =  +3.01      250  |   +1.06  774 |   +1.95  263 |  +18.38  360 |  Maryland
 395  Leah Philpotts            =  +3.01      262  |   +0.14 1458 |   +2.87   75 |  +10.09  683 |  Stony Brook
 396  Katie Collins             =  +3.01      380  |   +2.12  341 |   +0.89  823 |   +9.69  716 |  Penn
 397  Edie Clarke               =  +3.00      349  |   +0.77  935 |   +2.23  186 |  +16.21  452 |  Clemson
 398  Olivia Jones              =  +3.00      386  |   +1.88  402 |   +1.12  664 |  +29.47  106 |  Vanderbilt
 399  Olivia Hamlin             =  +3.00      449  |   +2.85  175 |   +0.15 1483 |  +16.47  442 |  BYU
 400  Allison Heathcock         =  +3.00      398  |   +1.36  634 |   +1.63  381 |   +3.68 1184 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Keanna Salave'a           =  +2.99      302  |   +1.33  644 |   +1.66  371 |  +17.80  389 |  Idaho
 402  Nene Ndiaye               =  +2.99      445  |   +2.60  224 |   +0.39 1249 |  +19.95  309 |  Oklahoma St.
 403  Zennia Thomas             =  +2.99      305  |   +2.17  325 |   +0.81  871 |  +24.14  218 |  Rutgers
 404  Caya Smith                =  +2.98      349  |   +1.92  386 |   +1.06  703 |  +25.47  182 |  Oklahoma
 405  Grace Ezebilo             =  +2.98      475  |   +1.18  714 |   +1.80  310 |   +7.67  854 |  SMU
 406  Emma Risch                =  +2.97      323  |   +2.24  299 |   +0.73  942 |  +14.48  521 |  Florida St.
 407  Ksenija Scepanovic        =  +2.96      404  |   +1.24  690 |   +1.73  343 |   +7.21  887 |  Seton Hall
 408  Maysen Hill               =  +2.96      311  |   +1.85  416 |   +1.11  671 |  +24.74  194 |  Pittsburgh
 409  Marya Boiko               =  +2.96      155  |   +1.25  679 |   +1.71  351 |  +31.90   77 |  Maryland
 410  Nadia Moore               =  +2.96      430  |   +1.77  451 |   +1.19  620 |   +8.45  806 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Victoria Flores           =  +2.96      120  |   +0.73  977 |   +2.23  185 |  +25.49  181 |  Rice
 412  Jaylah Lampley            =  +2.95      427  |   +1.80  435 |   +1.15  640 |  +20.35  297 |  Rutgers
 413  Meadow Roland             =  +2.95      278  |   +1.49  564 |   +1.47  458 |   +5.28 1049 |  UNLV
 414  Aneisha Scott             =  +2.95      484  |   +2.80  182 |   +0.15 1486 |  +12.91  579 |  Richmond
 415  Tatum Greene              =  +2.95      370  |   +0.83  907 |   +2.12  217 |  +15.24  486 |  Florida St.
 416  Payton Hull               =  +2.94      300  |   +1.41  610 |   +1.53  426 |  +18.22  368 |  Abilene Christian
 417  Kaety L'Amoreaux          =  +2.94      497  |   +2.48  248 |   +0.46 1179 |  +13.86  539 |  Fairfield
 418  Caitlin Kramer            =  +2.93      440  |   +1.39  615 |   +1.54  421 |  +14.39  524 |  Colorado St.
 419  Olivia Johnston           =  +2.93      273  |   +0.77  938 |   +2.16  200 |   +7.76  850 |  Lehigh
 420  Gigi Bower                =  +2.93      165  |   +1.52  551 |   +1.41  495 |  +11.55  627 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Taylor Barbot             =  +2.93      497  |   +2.15  329 |   +0.78  896 |  +16.75  435 |  Pittsburgh
 422  Zoe Borter                =  +2.92      345  |   +1.04  784 |   +1.89  286 |  +10.59  662 |  UC Santa Barbara
 423  Mady Cartwright           =  +2.92      382  |   +1.48  567 |   +1.44  472 |  +16.39  446 |  Tulsa
 424  Journey Houston           =  +2.91      262  |   +2.35  273 |   +0.57 1092 |  +20.45  294 |  Iowa
 425  Jacey Boesel              =  +2.90      283  |   +2.01  364 |   +0.90  818 |  +17.51  402 |  Idaho
 426  Emma Broliron             =  +2.88      181  |   +1.22  695 |   +1.66  370 |  +26.33  166 |  Michigan St.
 427  Kendall Puryear           =  +2.87      338  |   +1.29  660 |   +1.58  404 |  +14.55  514 |  South Fla.
 428  Jaecy Eggers              =  +2.87      351  |   +3.08  142 |   -0.21 1849 |   +9.59  722 |  Eastern Wash.
 429  Grace McCallop            =  +2.87      199  |   +0.71  993 |   +2.15  201 |  +21.61  270 |  Arkansas
 430  Lara Somfai               =  +2.86      381  |   +1.82  428 |   +1.04  720 |  +24.71  195 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Danyella Mporokoso        =  +2.86      359  |   +3.27  119 |   -0.41 2016 |  +14.27  528 |  Illinois St.
 432  Jordan Hunter             =  +2.86      360  |   +1.26  676 |   +1.60  397 |   +7.95  839 |  Memphis
 433  Vernell Atamah            =  +2.85      220  |   +1.60  514 |   +1.25  580 |  +36.23   39 |  Vanderbilt
 434  Quanirah Montague         =  +2.85      269  |   +0.94  841 |   +1.91  279 |   +8.75  785 |  Auburn
 435  Ashanti Fox               =  +2.85      400  |   +2.03  357 |   +0.81  870 |   +6.65  930 |  Elon
 436  Jana Sallman              =  +2.84      262  |   +1.72  468 |   +1.12  666 |  +11.43  629 |  Grand Canyon
 437  Shelley Duchemin          =  +2.83      247  |   +0.56 1122 |   +2.27  175 |   +4.88 1085 |  Seattle U
 438  Maya Foz                  =  +2.82      324  |   +1.64  498 |   +1.18  622 |   +9.63  718 |  Grand Canyon
 439  Ayanna Franks             =  +2.82      359  |   +1.82  425 |   +0.99  748 |   +6.12  980 |  Massachusetts
 440  Eris Lester               =  +2.81      231  |   +2.86  172 |   -0.05 1696 |  +14.56  513 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Pania Davis               =  +2.81      131  |   +1.89  396 |   +0.92  800 |  +34.75   53 |  Southern California
 442  Bergan Kinnebrew          =  +2.81      307  |   +1.73  464 |   +1.08  689 |   +4.46 1122 |  UNLV
 443  Paige Kohler              =  +2.80      294  |   +1.02  795 |   +1.79  316 |  +15.16  488 |  Fairfield
 444  Eva Hamlil                =  +2.80      224  |   +1.41  602 |   +1.39  506 |  +16.14  455 |  New Mexico St.
 445  McKenna Johnson           =  +2.80      329  |   +2.18  321 |   +0.62 1040 |  +10.94  641 |  Green Bay
 446  Erica Gribble             =  +2.78      112  |   +1.87  407 |   +0.91  809 |  +29.61  105 |  Virginia
 447  Lily Zeinstra             =  +2.78      501  |   +1.67  488 |   +1.11  668 |   +0.02 1510 |  FGCU
 448  Jacy Weisbrod             =  +2.78      190  |   +2.33  280 |   +0.45 1191 |  +24.67  196 |  Butler
 449  Maddyn Greenway           =  +2.77      210  |   +1.42  599 |   +1.35  526 |  +35.11   50 |  Kentucky
 450  Sintija Aukštikalnytė     =  +2.77      262  |   +2.18  323 |   +0.60 1066 |  +16.16  454 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Aniah Smith               =  +2.77      259  |   +2.89  168 |   -0.12 1770 |   +1.71 1351 |  Jacksonville
 452  Kendall Bennett           =  +2.77      468  |   +1.71  471 |   +1.06  706 |   +1.46 1372 |  Binghamton
 453  Taylor Barnes             =  +2.76      449  |   +1.69  480 |   +1.08  692 |  +14.48  519 |  California
 454  Nuria Jurjo               =  +2.76      294  |   +1.26  672 |   +1.50  447 |  +12.04  615 |  Miami (OH)
 455  Raina Tomasicka           =  +2.76      323  |   +0.54 1138 |   +2.22  187 |  +13.78  540 |  New Mexico St.
 456  McKayla Hosley            =  +2.75      241  |   +1.83  421 |   +0.92  804 |   +5.82  998 |  Longwood
 457  Alana Reddy               =  +2.75      272  |   +0.00 1559 |   +2.75   90 |   +5.98  986 |  Lehigh
 458  Júlia Garcia Roig         =  +2.74      367  |   +0.65 1052 |   +2.09  223 |   +8.69  794 |  Drexel
 459  Kambree Taylor            =  +2.74      309  |   +1.11  744 |   +1.63  383 |  +17.82  385 |  BYU
 460  Tatum West                =  +2.74      348  |   +1.36  636 |   +1.38  512 |   +3.23 1223 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Khady Leye                =  +2.73      414  |   +3.37  111 |   -0.64 2235 |   +9.38  736 |  NC State
 462  Sa'Myah Smith             =  +2.72      316  |   +2.35  272 |   +0.37 1264 |  +21.89  267 |  Oklahoma
 463  Kelsey Joens              =  +2.72      427  |   +2.03  358 |   +0.69  978 |   +1.40 1378 |  Villanova
 464  Ellie Brueggemann         =  +2.72      239  |   +3.71   73 |   -0.99 2532 |  +19.95  313 |  Oklahoma St.
 465  Bree Robinson             =  +2.72      493  |   +0.72  979 |   +1.99  251 |  +12.04  614 |  James Madison
 466  Macie Mays                =  +2.72      325  |   +1.13  737 |   +1.59  401 |  +10.88  646 |  Missouri St.
 467  Addison Bjorn             =  +2.71      257  |   +2.61  222 |   +0.11 1517 |  +28.15  129 |  Texas
 468  Sara Caetano              =  +2.71      339  |   +1.64  496 |   +1.07  697 |   +4.52 1117 |  Bowling Green
 469  Brianna McDermott         =  +2.71      276  |   +1.73  463 |   +0.98  759 |   +2.46 1283 |  Holy Cross
 470  Ines Noguero              =  +2.71      377  |   +1.86  412 |   +0.85  846 |   +4.56 1113 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Shayla Smith              =  +2.70      402  |   +1.29  665 |   +1.42  488 |   +4.93 1080 |  Temple
 472  Alancia Ramsey            =  +2.70      290  |   +1.59  519 |   +1.11  670 |  +22.17  257 |  Pittsburgh
 473  Mariah Clayton            =  +2.70      281  |   +1.43  595 |   +1.27  569 |  +14.46  523 |  Southern Miss.
 474  Edina Strausz             =  +2.69      361  |   +0.56 1125 |   +2.14  207 |  +18.95  338 |  Tulane
 475  GiGi Battle               =  +2.69      222  |   +2.00  365 |   +0.70  970 |  +24.27  210 |  Indiana
 476  Nyla Brooks               =  +2.68      512  |   +2.19  318 |   +0.49 1137 |  +13.45  558 |  North Carolina
 477  Molly Lavin               =  +2.68      289  |   +1.12  740 |   +1.56  411 |  +10.67  659 |  Drexel
 478  Amayah Garcia             =  +2.68      266  |   +1.70  476 |   +0.98  755 |  +25.43  184 |  Washington
 479  Jillian Huerter           =  +2.67      334  |   +2.52  238 |   +0.15 1481 |  +14.38  525 |  Fairfield
 480  Makayla Presser-Palmer    =  +2.67      338  |   +0.85  894 |   +1.82  306 |   +8.38  809 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Tiffany Barbosa           =  +2.67      198  |   +2.33  278 |   +0.33 1301 |  +15.39  479 |  Portland
 482  Tateyoina Harris          =  +2.66      336  |   +1.43  596 |   +1.24  588 |   +2.77 1260 |  Coastal Carolina
 483  Jordin Blackmon           =  +2.66      337  |   +0.97  823 |   +1.70  358 |  +17.90  381 |  Rice
 484  Kylie Buckley             =  +2.66      263  |   +1.56  534 |   +1.10  679 |   +9.38  735 |  St. Bonaventure
 485  Aga Makurat               =  +2.66      437  |   +1.24  688 |   +1.42  489 |  +12.98  574 |  Florida St.
 486  Maddy Skorupski           =  +2.65      467  |   +2.81  178 |   -0.15 1804 |   +8.90  769 |  Green Bay
 487  Tori Schlagel             =  +2.65      365  |   +2.08  348 |   +0.57 1081 |   +6.47  948 |  South Dakota
 488  Riley Makalusky           =  +2.65      229  |   +1.50  560 |   +1.15  639 |  +24.53  203 |  Tennessee
 489  Lilli Onnela              =  +2.64      354  |   +1.29  664 |   +1.36  522 |   +4.51 1119 |  Davidson
 490  Marie Outlay              =  +2.64      386  |   +0.40 1253 |   +2.24  183 |   +1.56 1363 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Sitaya Fagan              =  +2.64      229  |   +1.79  441 |   +0.85  848 |  +25.81  176 |  Southern California
 492  Mallory Heyer             =  +2.63      369  |   +2.56  230 |   +0.07 1554 |  +12.89  580 |  Oregon
 493  Vivian Iwuchukwu          =  +2.63      410  |   +2.65  214 |   -0.02 1646 |  +13.21  563 |  Florida
 494  Lourdes Da Silva Costa    =  +2.63      430  |   +1.00  808 |   +1.63  382 |   +8.57  799 |  George Mason
 495  Laniah Wills              =  +2.62      220  |   +2.71  202 |   -0.08 1733 |  +22.93  242 |  Butler
 496  Meeyah Green              =  +2.62      209  |   +1.88  404 |   +0.74  930 |  +23.76  227 |  Clemson
 497  Mafalda Monteiro          =  +2.62      271  |   +0.69 1013 |   +1.93  272 |   +7.01  903 |  Bowling Green
 498  Rhema Collins             =  +2.60      310  |   +1.26  678 |   +1.34  534 |   +8.86  772 |  Texas Tech
 499  Breanna Williams          =  +2.60      252  |   +2.74  195 |   -0.14 1789 |  +10.78  652 |  Arizona
 500  Riley Grohman             =  +2.59      250  |   +1.36  633 |   +1.23  597 |  +17.26  416 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Keziah Lofton             =  +2.58      131  |   +0.89  873 |   +1.69  359 |  +35.80   41 |  Oklahoma
 502  Josephine Fontana         =  +2.58      366  |   +1.57  529 |   +1.00  739 |  +14.80  505 |  Richmond
 503  Daniah Trammell           =  +2.57      249  |   +1.01  802 |   +1.57  409 |  +16.69  436 |  Arkansas
 504  Nevaeh Thomas             =  +2.57      414  |   +2.12  338 |   +0.45 1188 |  +12.76  583 |  Illinois St.
 505  Queen Ikhiuwu             =  +2.56      248  |   +0.96  825 |   +1.59  398 |  +19.84  316 |  Rhode Island
 506  Jasmine Bascoe            =  +2.56      540  |   +2.15  328 |   +0.41 1233 |   +0.89 1420 |  Villanova
 507  Libby Hutton              =  +2.56      408  |   +2.95  156 |   -0.40 2002 |   +8.14  821 |  Boise St.
 508  Meghan Schultz            =  +2.55      257  |   +0.80  922 |   +1.75  326 |  +12.96  577 |  Green Bay
 509  Kyra Bruyndoncx           =  +2.55      400  |   +1.70  474 |   +0.85  849 |   +5.78 1002 |  Davidson
 510  Ja'Quoia Jones-Brown      =  +2.55      322  |   +2.09  345 |   +0.46 1176 |  +15.56  471 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Grace Kingery             =  +2.54      476  |   +1.00  806 |   +1.54  422 |   -1.12 1615 |  Ball St.
 512  Halle Vice                =  +2.54      145  |   +0.53 1148 |   +2.01  246 |  +17.17  421 |  Marquette
 513  Shania James              =  +2.54      414  |   +1.09  757 |   +1.45  465 |   +8.74  787 |  SMU
 514  Ines Goryanova            =  +2.53      173  |   +2.12  340 |   +0.42 1225 |  +34.55   57 |  Baylor
 515  Alexia Bujold             =  +2.53      430  |   +1.53  542 |   +1.00  743 |   +2.03 1325 |  UAlbany
 516  Syvannah Dawson           =  +2.53      328  |   +2.27  294 |   +0.26 1374 |  +17.16  423 |  St. John's (NY)
 517  Nastja Claessens          =  +2.53      507  |   +0.26 1362 |   +2.27  173 |  +13.88  538 |  Kansas St.
 518  S'Mya Nichols             =  +2.53      431  |   +1.68  482 |   +0.85  851 |   +7.25  880 |  Kansas
 519  Sydney Benally            =  +2.53      384  |   +1.64  499 |   +0.89  821 |  +17.36  412 |  BYU
 520  Achol Akot                =  +2.53      286  |   +1.66  489 |   +0.86  839 |  +13.60  552 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Heather Baymon            =  +2.51      384  |   +2.05  353 |   +0.46 1181 |   +2.81 1258 |  Northern Colo.
 522  Kate Hollifield           =  +2.50      322  |   +1.38  627 |   +1.12  661 |  +12.97  575 |  Western Caro.
 523  Destiny Agubata           =  +2.49      506  |   +1.89  399 |   +0.61 1060 |   +6.65  929 |  Georgetown
 524  Jaya McClure              =  +2.49      107  |   +0.76  947 |   +1.73  341 |  +17.46  407 |  Miami (OH)
 525  Blanca Thomas             =  +2.49      235  |   +0.70 1007 |   +1.79  314 |  +16.94  428 |  North Carolina
 526  Jasia Ross                =  +2.48      224  |   +0.44 1223 |   +2.05  238 |   +9.35  740 |  Austin Peay
 527  Delaney Gibb              =  +2.48      357  |   +1.99  366 |   +0.49 1139 |  +16.04  459 |  BYU
 528  Dionna Gray               =  +2.48      222  |   -0.52 2032 |   +3.00   61 |  +14.64  510 |  Arizona
 529  BO.FROST                  =  +2.48      127  |   +1.29  662 |   +1.19  619 |  +19.95  311 |  Georgetown
 530  Riley Weiss               =  +2.48      467  |   +2.42  263 |   +0.06 1566 |   +7.05  901 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Maggie Mendelson          =  +2.47      307  |   +0.55 1128 |   +1.92  275 |   +9.08  755 |  Pepperdine
 532  Alexis Black              =  +2.47      135  |   +1.20  703 |   +1.27  573 |  +15.77  465 |  Fordham
 533  Eva Ruse                  =  +2.47      412  |   +2.02  362 |   +0.45 1182 |   +7.96  838 |  San Diego
 534  Ady Ketterhagen           =  +2.47      125  |   +0.53 1142 |   +1.93  269 |  +17.43  409 |  Green Bay
 535  Lauryn Madsen             =  +2.47      312  |   +1.15  728 |   +1.32  553 |   +8.77  783 |  UC Irvine
 536  Kayleigh Heckel           =  +2.46      183  |   +1.80  437 |   +0.66 1002 |  +13.51  555 |  UConn
 537  Ruby Perkins              =  +2.46      402  |   +0.60 1089 |   +1.86  293 |  +16.11  457 |  California
 538  Ally Sweeney              =  +2.46      520  |   +2.33  282 |   +0.13 1495 |  +11.86  619 |  Richmond
 539  Julia Coleman             =  +2.45      402  |   +2.46  254 |   -0.01 1644 |  +13.18  565 |  UIC
 540  Zawadi Ogot               =  +2.45      303  |   +0.92  858 |   +1.53  424 |  +15.58  470 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Crystal Henderson         =  +2.44      510  |   +1.19  711 |   +1.25  581 |  +18.59  352 |  Texas St.
 542  Saniyah Craig             =  +2.43      414  |   +1.86  408 |   +0.57 1085 |   +4.75 1097 |  Temple
 543  Aaliyah Roberson          =  +2.42      406  |   +2.90  164 |   -0.48 2090 |  +21.38  273 |  Alabama
 544  Destiny Thomas            =  +2.41      199  |   +2.79  185 |   -0.37 1976 |  +20.13  303 |  Murray St.
 545  Gabby Spink               =  +2.41      287  |   +0.62 1080 |   +1.79  313 |   +5.70 1006 |  Saint Louis
 546  Divine Bourrage           =  +2.41      176  |   +1.29  658 |   +1.12  665 |  +35.34   46 |  Illinois
 547  Kaylah Turner             =  +2.40      441  |   +2.39  265 |   +0.02 1618 |   +3.82 1173 |  Temple
 548  Aniah Alexis              =  +2.40      443  |   +0.32 1312 |   +2.07  234 |  +15.03  493 |  Rice
 549  Lucía Martínez López      =  +2.39      203  |   +1.10  749 |   +1.30  564 |  +13.53  554 |  Miami (OH)
 550  Johanna Potter            =  +2.38      233  |   +0.12 1463 |   +2.26  178 |   +9.31  742 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Bralyah Miller            =  +2.38      170  |   +1.63  501 |   +0.75  924 |   +7.49  861 |  North Texas
 552  Tutu Clayton              =  +2.37      425  |   +1.37  631 |   +1.00  742 |  +12.07  612 |  UIC
 553  Chrysta Narcisse          =  +2.36      380  |   +0.21 1399 |   +2.15  203 |  +10.82  650 |  Southern Miss.
 554  Cassidy Geddes            =  +2.36      289  |   +0.03 1539 |   +2.33  160 |   +7.99  833 |  William & Mary
 555  Rachel Thatcher           =  +2.35      376  |   +1.61  510 |   +0.73  938 |   +8.81  779 |  Penn
 556  Milena Lund               =  +2.35      223  |   +2.24  300 |   +0.10 1518 |   +8.62  796 |  UMass Lowell
 557  Candy Edokpaigbe          =  +2.34      425  |   +0.42 1236 |   +1.92  276 |   +8.13  822 |  San Francisco
 558  Sophie Swanson            =  +2.34      427  |   +1.68  483 |   +0.66 1008 |   +9.12  750 |  Dayton
 559  Emily McDonald            =  +2.34      227  |   +1.81  432 |   +0.53 1115 |  +32.43   74 |  Kentucky
 560  Chelby Jordan             =  +2.32      427  |   +1.83  423 |   +0.49 1144 |   -4.38 1925 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  TaTianna Stovall          =  +2.32      305  |   +1.82  429 |   +0.51 1131 |  +10.06  687 |  Chattanooga
 562  Gabby White               =  +2.32      317  |   +1.88  403 |   +0.44 1195 |  +16.35  449 |  North Carolina
 563  Maggie Taylor             =  +2.31      185  |   +1.12  741 |   +1.19  614 |   +6.37  959 |  Drake
 564  Anala Nelson              =  +2.31      344  |   +0.95  834 |   +1.36  521 |   +9.70  713 |  ETSU
 565  Olivia Anderson           =  +2.31      206  |   +0.60 1088 |   +1.70  354 |  +13.49  556 |  UC Santa Barbara
 566  Kylie Torrence            =  +2.31      336  |   +0.46 1207 |   +1.84  300 |  +24.58  200 |  Alabama
 567  Izzie Harms               =  +2.30      193  |   +0.34 1299 |   +1.96  260 |  +15.09  491 |  Boise St.
 568  Blair Baugus              =  +2.30      483  |   +0.62 1082 |   +1.69  362 |   +3.45 1196 |  Middle Tenn.
 569  Olivia Leung              =  +2.30      458  |   +1.27  671 |   +1.03  724 |   +8.56  800 |  Dayton
 570  Trynce Taylor             =  +2.29      275  |   +0.20 1408 |   +2.09  225 |  +15.46  476 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  EJ Bender                 =  +2.29      230  |   +2.43  259 |   -0.14 1793 |   +4.05 1159 |  Villanova
 572  Saniya Burks              =  +2.28      458  |   +1.29  661 |   +0.99  747 |  +18.81  345 |  Texas St.
 573  Brooklynn Renn            =  +2.28      290  |   +0.96  826 |   +1.32  550 |   +8.88  770 |  Kansas
 574  Mya Moore                 =  +2.28      421  |   +1.10  748 |   +1.17  629 |   +2.46 1284 |  Creighton
 575  Martina Anyango           =  +2.27      262  |   +1.20  702 |   +1.07  696 |  +12.34  599 |  Texas Tech
 576  Deniya Prawl              =  +2.27      168  |   +0.19 1418 |   +2.08  228 |  +27.71  138 |  Louisville
 577  Jelena Bulajic            =  +2.27      428  |   +1.89  398 |   +0.38 1257 |   +9.42  731 |  Purdue
 578  Imani Lester              =  +2.26      226  |   +0.46 1210 |   +1.80  308 |  +20.48  292 |  Rutgers
 579  McKenzie Mathurin         =  +2.26      483  |   +3.41  106 |   -1.15 2661 |   +9.79  709 |  Missouri
 580  Mackenzie Shivers         =  +2.26      138  |   +1.06  775 |   +1.21  607 |  +15.82  463 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  McKenna Murphy            =  +2.26      376  |   +1.82  427 |   +0.44 1198 |  +14.05  533 |  Colorado St.
 582  Brooke Coffey             =  +2.26      134  |   +0.25 1369 |   +2.01  247 |  +36.98   34 |  Alabama
 583  Tayla Thomas              =  +2.26      257  |   +2.20  314 |   +0.06 1568 |  +23.15  237 |  Minnesota
 584  Callin Hake               =  +2.25      353  |   +1.70  477 |   +0.55 1099 |  +17.80  388 |  Oklahoma St.
 585  Divine Dibula             =  +2.25      252  |   +1.55  537 |   +0.70  967 |   +9.88  702 |  Monmouth
 586  Brittani Wells            =  +2.25      431  |   +0.93  851 |   +1.32  547 |  +16.23  451 |  Louisiana Tech
 587  Aima Ofunrein             =  +2.24      297  |   +1.68  485 |   +0.57 1094 |   +3.14 1228 |  Brown
 588  Danielle Osho             =  +2.24      374  |   +1.35  637 |   +0.89  824 |   +7.41  866 |  Auburn
 589  Julianna LaMendola        =  +2.23      322  |   +1.72  467 |   +0.52 1127 |   +8.91  767 |  Miami (OH)
 590  Jessica Peterson          =  +2.23      398  |   +0.62 1078 |   +1.61  390 |   +7.93  842 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Sharni Reisinger          =  +2.22      367  |   +0.75  954 |   +1.47  454 |   +7.42  865 |  Davidson
 592  Jayda Brown               =  +2.22      311  |   +0.29 1347 |   +1.94  268 |  +20.64  288 |  Tulane
 593  Aaliyah Blanchard         =  +2.22      425  |   +0.91  862 |   +1.30  559 |   +3.01 1240 |  Middle Tenn.
 594  Michaela Fairwell         =  +2.21      163  |   +2.02  360 |   +0.19 1442 |  +14.53  515 |  UC San Diego
 595  Hannah Kohn               =  +2.21      438  |   +2.32  284 |   -0.11 1754 |  +14.03  535 |  South Fla.
 596  Jana El Alfy              =  +2.21      182  |   +0.62 1079 |   +1.59  402 |  +15.50  474 |  UConn
 597  Abigail Wright            =  +2.20      396  |   +1.21  696 |   +0.99  753 |   +3.87 1169 |  Harvard
 598  Samantha Voll             =  +2.20      278  |   +1.26  673 |   +0.93  786 |   +3.16 1227 |  St. Thomas (MN)
 599  Marisa Frost              =  +2.20      355  |   +2.46  253 |   -0.27 1890 |   +1.87 1336 |  North Dakota St.
 600  Heidi Williams            =  +2.20      379  |   +0.88  878 |   +1.31  556 |   +7.23  881 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  JBionna Robinson          =  +2.19      120  |   -0.01 1581 |   +2.20  193 |  +17.49  405 |  Georgetown
 602  Cristina Parrella         =  +2.19      140  |   +0.57 1114 |   +1.62  388 |  +13.65  548 |  Princeton
 603  Lauren Whittaker          =  +2.19      382  |   +0.85  898 |   +1.34  535 |   +4.22 1147 |  Gonzaga
 604  Morgan Stewart            =  +2.19      355  |   +2.24  302 |   -0.05 1692 |  +12.72  585 |  Florida St.
 605  Kayla Cooper              =  +2.19      519  |   +1.58  526 |   +0.61 1057 |   +7.36  872 |  Southern Ill.
 606  Natalya Hodge             =  +2.17      321  |   +0.74  966 |   +1.44  475 |  +12.75  584 |  Missouri
 607  Keiara Curtis             =  +2.17      259  |   +1.99  368 |   +0.19 1453 |   +2.99 1243 |  New Mexico
 608  Kalysta Martin            =  +2.17      283  |   +0.76  949 |   +1.42  490 |   +3.09 1235 |  North Texas
 609  Noa Morro                 =  +2.17      200  |   +0.12 1462 |   +2.05  240 |  +38.20   29 |  LSU
 610  Sahnya Jah                =  +2.17      242  |   +0.74  961 |   +1.43  479 |   +8.48  805 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Anyla Herbert             =  +2.17      370  |   +1.50  555 |   +0.66 1004 |   +6.78  924 |  Iona
 612  LA Sneed                  =  +2.16      219  |   +1.92  383 |   +0.24 1406 |  +25.02  190 |  Oklahoma St.
 613  Maggie Warpus             =  +2.16      267  |   +0.90  865 |   +1.26  577 |   +6.44  951 |  Oregon St.
 614  Jalynn Bristow            =  +2.16      419  |   +0.53 1151 |   +1.63  380 |   +9.52  726 |  Texas Tech
 615  Daniela López             =  +2.15      350  |   +0.29 1343 |   +1.86  294 |   +8.39  808 |  ETSU
 616  Amy Terrian               =  +2.15      273  |   +0.55 1126 |   +1.60  394 |  +19.69  318 |  Michigan St.
 617  MacKenzie Givens          =  +2.15      343  |   +1.48  571 |   +0.68  994 |   +6.29  966 |  Marquette
 618  Averie Lower              =  +2.15      212  |   +1.38  624 |   +0.77  903 |  +22.16  258 |  Arizona St.
 619  Trystan James             =  +2.15      303  |   +2.70  207 |   -0.55 2155 |   +3.42 1197 |  UNLV
 620  Mackenzie Pettinelli      =  +2.15      315  |   +0.84  899 |   +1.30  562 |   +7.92  844 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Lily Carmody              =  +2.14      489  |   +1.57  528 |   +0.57 1087 |   +5.48 1028 |  Northwestern
 622  Grace Ndubueze            =  +2.14      161  |   +0.78  931 |   +1.35  524 |  +23.86  224 |  Mississippi St.
 623  Emily McElmurry           =  +2.13      315  |   +1.62  506 |   +0.51 1129 |   +9.41  732 |  Eastern Wash.
 624  Kennedy Austin            =  +2.13      269  |   +1.52  546 |   +0.61 1056 |   +9.56  723 |  UMBC
 625  Chloe Spreen              =  +2.13      177  |   +1.19  710 |   +0.93  787 |  +12.96  576 |  Illinois St.
 626  Somto Okafor              =  +2.13      169  |   +0.93  849 |   +1.20  613 |  +11.63  622 |  UCLA
 627  Gina Nikola Pirjak        =  +2.12      297  |   +0.30 1338 |   +1.82  304 |  +17.40  410 |  Tulsa
 628  Brooke Zartman            =  +2.12      173  |   +0.00 1561 |   +2.12  215 |  +17.49  404 |  Miami (OH)
 629  Aurora Sørbye             =  +2.12      406  |   +2.72  200 |   -0.59 2196 |   +9.95  694 |  Wake Forest
 630  Sarah Taub                =  +2.12      189  |   +0.46 1206 |   +1.66  372 |   +2.42 1290 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Anne Bair                 =  +2.12      365  |   +1.71  473 |   +0.41 1227 |   +7.01  906 |  George Washington
 632  Kassie Ingram             =  +2.12      371  |   +0.59 1103 |   +1.53  428 |   +7.21  885 |  Marshall
 633  Allie Ziebell             =  +2.11      222  |   +2.18  322 |   -0.07 1721 |  +15.32  483 |  UConn
 634  Cyanne Coe                =  +2.10      254  |   -0.18 1741 |   +2.28  171 |  +13.35  559 |  Fairfield
 635  Natalie Wetzel            =  +2.10      264  |   +2.22  306 |   -0.13 1774 |  +22.65  247 |  Miami (FL)
 636  Maya Braxton-Young        =  +2.09      380  |   +0.70 1000 |   +1.39  505 |   +7.40  868 |  New Hampshire
 637  Lilly Taulelei            =  +2.09      254  |   +0.92  856 |   +1.17  632 |  +17.81  387 |  Rice
 638  Vittoria Blasigh          =  +2.09      561  |   +1.90  389 |   +0.18 1457 |   +7.54  858 |  UCF
 639  Aina Cargol               =  +2.08      441  |   +0.73  971 |   +1.35  528 |   +8.02  831 |  San Francisco
 640  Neleigh Gessert           =  +2.08      313  |   +1.38  625 |   +0.70  963 |   +3.39 1199 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Isi Etute                 =  +2.08      293  |   +1.80  438 |   +0.28 1360 |  +24.17  214 |  Texas
 642  Mailien Rolf              =  +2.07      387  |   +1.14  733 |   +0.93  788 |   +7.60  856 |  SMU
 643  Leah Brooks               =  +2.07      214  |   +0.59 1098 |   +1.48  453 |  +27.13  147 |  Alabama
 644  Alexis Bordas             =  +2.07      130  |   +0.72  982 |   +1.35  531 |  +26.95  152 |  West Virginia
 645  Juliann Woodard           =  +2.06      497  |   +0.86  891 |   +1.21  606 |   +7.21  888 |  High Point
 646  Kendall Alexander         =  +2.06      158  |   -0.64 2155 |   +2.70   97 |   -3.04 1789 |  N.C. Central
 647  Alicia Newell             =  +2.06      389  |   +1.24  687 |   +0.82  864 |   +6.29  967 |  George Washington
 648  La'Nya Foster             =  +2.06      381  |   +2.33  281 |   -0.27 1893 |   +6.84  923 |  Georgia Tech
 649  Tyreona Sibley            =  +2.06      245  |   +1.33  641 |   +0.73  944 |  +18.44  356 |  Georgia
 650  Peyton Gerdes             =  +2.05      428  |   +0.95  832 |   +1.10  676 |   +8.29  816 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Sophie Glancey            =  +2.05      369  |   +2.31  287 |   -0.26 1884 |   +2.60 1275 |  Santa Clara
 652  Lea Bartelme              =  +2.05      288  |   +0.93  853 |   +1.12  662 |  +14.94  498 |  Maryland
 653  Charnelle Hoof            =  +2.05      290  |   -0.22 1774 |   +2.27  174 |   +3.20 1225 |  Nicholls
 654  Aniss Tagayi              =  +2.05      343  |   +1.09  756 |   +0.95  771 |   +0.07 1503 |  Ball St.
 655  Zania Socka-Nguemen       =  +2.05      313  |   +0.58 1113 |   +1.47  456 |  +19.40  324 |  Indiana
 656  Hannah Linthacum          =  +2.04      277  |   +1.47  575 |   +0.58 1076 |  +10.91  642 |  Missouri St.
 657  Ivana Krajina             =  +2.04      105  |   +0.35 1293 |   +1.69  360 |  +21.05  282 |  LMU (CA)
 658  Gift Ezekiel              =  +2.04      149  |   +1.43  590 |   +0.60 1061 |  +21.95  265 |  Iowa St.
 659  Nylah Wilson              =  +2.03      242  |   +0.85  895 |   +1.19  621 |  +16.11  456 |  West Virginia
 660  Anna Liepina              =  +2.03      186  |   +1.01  796 |   +1.01  737 |  +24.79  193 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Hannah Wickstrom          =  +2.03      518  |   +1.95  379 |   +0.08 1549 |   +7.50  860 |  Purdue
 662  Aubrey Shaw               =  +2.03      189  |   +0.24 1378 |   +1.78  319 |   +9.38  734 |  Harvard
 663  Alyssa Berry              =  +2.02      233  |   +1.37  632 |   +0.66 1007 |   +6.17  976 |  Purdue Fort Wayne
 664  Stella Szabo              =  +2.02      321  |   +1.89  397 |   +0.13 1498 |   +0.43 1469 |  Pacific
 665  Maya Anderson             =  +2.02      170  |   +0.64 1059 |   +1.38  511 |  +26.14  171 |  Ole Miss
 666  Alyse Aby                 =  +2.02      236  |   -0.02 1597 |   +2.04  241 |  +10.21  677 |  Eastern Wash.
 667  Ebele Mbagwu              =  +2.02      126  |   +1.11  745 |   +0.91  812 |  +11.59  624 |  Montana St.
 668  Grace Galbavy             =  +2.01      293  |   -0.51 2014 |   +2.52  127 |  +10.52  665 |  Wake Forest
 669  Lauren Olsen              =  +2.01      395  |   +2.35  275 |   -0.33 1938 |   +6.07  982 |  California Baptist
 670  Giana Hoddinott           =  +2.00      236  |   +0.92  855 |   +1.08  686 |  +10.06  686 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Logyn Greer               =  +2.00      355  |   +1.03  789 |   +0.98  760 |  +10.60  660 |  Colorado
 672  Baylee Lowder             =  +2.00      179  |   +1.41  603 |   +0.59 1069 |   +4.22 1148 |  Coastal Carolina
 673  Natasa Tausova            =  +2.00      258  |   +2.09  346 |   -0.08 1734 |  +10.04  688 |  San Francisco
 674  LaNae' Corbett            =  +2.00      269  |   -0.54 2059 |   +2.54  120 |   +8.09  824 |  Elon
 675  Zoe Brooks                =  +1.99      372  |   +1.25  680 |   +0.74  928 |   +7.99  834 |  NC State
 676  Amber Tretter             =  +1.99      290  |   +1.09  759 |   +0.90  813 |   +9.84  705 |  Miami (OH)
 677  Kendall Carruthers        =  +1.99      273  |   +0.93  852 |   +1.06  699 |   +5.66 1009 |  Toledo
 678  McKynnlie Dalan           =  +1.99      210  |   +1.41  601 |   +0.57 1083 |   +8.37  812 |  Gonzaga
 679  JaNyla Bush               =  +1.99      294  |   +0.25 1368 |   +1.73  338 |   +8.34  814 |  Missouri St.
 680  Amiya Joyner              =  +1.98      191  |   +1.63  503 |   +0.35 1278 |  +28.46  121 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Julia Dalan               =  +1.98      271  |   +0.62 1077 |   +1.36  523 |  +13.17  566 |  Portland
 682  Anna Shreeve              =  +1.98      289  |   -0.74 2245 |   +2.72   95 |   +6.56  938 |  Utah Valley
 683  Anya McKenzie             =  +1.97      241  |   +1.29  654 |   +0.68  991 |  +10.15  681 |  New Hampshire
 684  Haven Ford                =  +1.97      437  |   +2.97  154 |   -1.00 2536 |  +12.50  595 |  Murray St.
 685  Jasleen Green             =  +1.97      354  |   +2.94  161 |   -0.97 2513 |   +6.78  925 |  Arizona
 686  Maya Hernandez            =  +1.97      390  |   +1.39  621 |   +0.58 1078 |   +7.23  883 |  LMU (CA)
 687  Alicia Mitchell           =  +1.96      128  |   +1.23  691 |   +0.73  941 |  +14.93  499 |  Columbia
 688  Gina Davorija             =  +1.96      413  |   +3.40  107 |   -1.44 2821 |   +6.55  939 |  DePaul
 689  Koko Akridge              =  +1.95      400  |   +0.06 1509 |   +1.89  285 |   +7.08  900 |  Sacramento St.
 690  Katie Reed                =  +1.95      207  |   +1.79  442 |   +0.16 1476 |  +19.01  335 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Journee Hampton           =  +1.95      297  |   +0.63 1068 |   +1.31  554 |   +2.86 1250 |  UT Arlington
 692  Kennedy Henry             =  +1.95      520  |   +2.64  215 |   -0.70 2291 |   +0.09 1501 |  Villanova
 693  Edessa Noyan              =  +1.93      164  |   +1.93  380 |   -0.00 1638 |  +27.53  140 |  Nebraska
 694  Camryn Runner             =  +1.93      426  |   +1.60  516 |   +0.33 1303 |  +12.62  591 |  Colorado St.
 695  Gracie Grzesk             =  +1.93      211  |   +1.97  374 |   -0.04 1683 |  +10.06  685 |  Green Bay
 696  Kinley Asp                =  +1.93      420  |   +1.44  589 |   +0.49 1142 |   +3.83 1172 |  Marquette
 697  Skylar Jones              =  +1.93      271  |   +1.98  371 |   -0.05 1698 |  +21.26  277 |  Baylor
 698  Alyssa Sand               =  +1.92      303  |   +0.72  988 |   +1.20  608 |   +2.43 1289 |  St. Thomas (MN)
 699  Niamya Holloway           =  +1.92      332  |   -0.06 1628 |   +1.98  255 |   +2.58 1277 |  Creighton
 700  Harmonie Ware             =  +1.92      215  |   +0.53 1140 |   +1.39  507 |  +17.77  391 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Taliyah Logwood           =  +1.92      249  |   +1.53  543 |   +0.38 1255 |   +6.53  941 |  Temple
 702  Ella Weaver               =  +1.92      337  |   +0.37 1279 |   +1.54  417 |   +5.68 1007 |  Toledo
 703  Emilija Dakic             =  +1.91      147  |   +0.75  952 |   +1.16  637 |  +21.35  274 |  Iowa St.
 704  Lilly Williams            =  +1.91      122  |   +0.94  843 |   +0.97  762 |  +29.63  103 |  Michigan St.
 705  Clarence Djuela           =  +1.91      106  |   +0.41 1245 |   +1.50  444 |  +19.55  321 |  Georgetown
 706  Daejah Richmond           =  +1.91      357  |   +0.47 1199 |   +1.44  474 |   +8.75  784 |  Memphis
 707  Key Roseby                =  +1.91      449  |   +1.88  406 |   +0.03 1603 |   +8.91  766 |  UCF
 708  Hailey Adams              =  +1.90      447  |   -0.45 1965 |   +2.35  154 |  +13.64  549 |  Rice
 709  Natalia Chavez            =  +1.90      190  |   +1.50  558 |   +0.40 1235 |  +16.62  438 |  Abilene Christian
 710  Natassja Kolff            =  +1.89      106  |   +0.33 1311 |   +1.57  408 |  +29.98  100 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Manuella Alves            =  +1.89      213  |   +1.10  747 |   +0.79  889 |  +31.07   92 |  Illinois
 712  Kaylinn Bethea            =  +1.88      267  |   +1.92  385 |   -0.04 1676 |   +3.27 1216 |  Saint Joseph's
 713  Dyani Ananiev             =  +1.88      341  |   +1.52  550 |   +0.36 1271 |   +8.52  804 |  Portland
 714  Lauren Jacobs             =  +1.88      238  |   +0.70  999 |   +1.18  627 |  +20.45  295 |  Ole Miss
 715  Miriley Simon             =  +1.88      275  |   +1.14  730 |   +0.74  934 |   +3.25 1221 |  North Dakota St.
 716  Ines Bettencourt          =  +1.88      394  |   +0.43 1225 |   +1.45  466 |   +3.35 1207 |  Gonzaga
 717  Dally Moreno              =  +1.88      170  |   +1.00  809 |   +0.88  827 |   +5.04 1068 |  Howard
 718  Erin Martin               =  +1.87      143  |   -0.28 1837 |   +2.15  202 |   -7.19 2155 |  Tennessee St.
 719  Jaeden Pratt              =  +1.87      296  |   +0.66 1039 |   +1.21  604 |  +13.49  557 |  Illinois St.
 720  Grace Slaughter           =  +1.86      517  |   +2.05  355 |   -0.18 1820 |   +8.80  780 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Teigh Yeast               =  +1.86      441  |   +0.38 1271 |   +1.48  450 |   +2.32 1299 |  Robert Morris
 722  Gabby Casey               =  +1.86      393  |   +1.88  400 |   -0.02 1651 |   +1.21 1401 |  Saint Joseph's
 723  Natalia Martinez          =  +1.86      450  |   +0.84  900 |   +1.02  734 |   +5.90  993 |  San Diego St.
 724  Grace McDonough           =  +1.86      335  |   +1.18  713 |   +0.68  993 |  +12.19  607 |  James Madison
 725  NYA.ROBERTSON             =  +1.86      244  |   +1.85  417 |   +0.01 1624 |  +23.96  221 |  Tennessee
 726  Emmy Ersdala              =  +1.85      109  |   +0.61 1086 |   +1.24  587 |   +9.40  733 |  UC Davis
 727  Brooke Walker             =  +1.85      165  |   +1.00  807 |   +0.85  845 |  +17.11  425 |  Colorado
 728  Alyssa Jackson            =  +1.85      254  |   +1.16  723 |   +0.69  980 |   +9.47  729 |  San Diego St.
 729  Chloe Dix                 =  +1.85      170  |   +1.15  727 |   +0.69  977 |   +9.17  748 |  Columbia
 730  Vanessa McManus           =  +1.84      189  |   +1.50  557 |   +0.34 1292 |  +10.88  645 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Laura Williams            =  +1.83      240  |   -0.04 1614 |   +1.86  290 |  +20.21  300 |  Southern California
 732  Taylor Henderson          =  +1.83      466  |   +1.71  472 |   +0.12 1507 |   +7.13  895 |  Purdue
 733  Sarah Owona               =  +1.83      374  |   +0.86  884 |   +0.96  768 |   +8.70  793 |  Chattanooga
 734  Savanna Creal             =  +1.82      296  |   +1.17  718 |   +0.65 1013 |   +7.17  891 |  Vermont
 735  Breona Hurd               =  +1.82      454  |   +2.18  320 |   -0.36 1965 |   +8.72  790 |  Virginia
 736  Molly Rullo               =  +1.82      367  |   +1.34  639 |   +0.48 1159 |   +6.52  943 |  Drexel
 737  Latazia Williamson        =  +1.82      321  |   +0.77  934 |   +1.05  717 |   +5.72 1005 |  South Dakota
 738  Nasi Simmons              =  +1.81      209  |   +0.64 1055 |   +1.17  633 |   +9.12  751 |  Columbia
 739  Ella Uriarte              =  +1.81      366  |   +1.07  766 |   +0.74  933 |  +14.03  534 |  Idaho
 740  Nyadieng Yiech            =  +1.81      397  |   +1.41  607 |   +0.40 1237 |   +6.62  932 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Aubrey Beckham            =  +1.81      355  |   -0.63 2144 |   +2.44  138 |  +15.16  489 |  Georgia
 742  Sophia Gregory            =  +1.81      276  |   -0.16 1724 |   +1.97  259 |   -0.65 1568 |  Liberty
 743  Kyla Abraham              =  +1.80      152  |   +0.38 1272 |   +1.42  484 |  +26.72  158 |  Baylor
 744  Esmeralda Enriquez        =  +1.80      441  |   +1.59  521 |   +0.21 1424 |   +8.98  763 |  Houston
 745  Thalia Shepard            =  +1.80      304  |   -0.20 1756 |   +2.00  248 |   +3.72 1179 |  Towson
 746  Lilah Moore               =  +1.79      256  |   -0.26 1814 |   +2.06  235 |   +3.34 1209 |  Northern Colo.
 747  Marley Bell               =  +1.78      193  |   +1.58  523 |   +0.20 1437 |   +2.01 1328 |  Bethune-Cookman
 748  Avery Wagner              =  +1.78      388  |   +0.16 1436 |   +1.62  386 |   +2.91 1246 |  Purdue Fort Wayne
 749  Lydia Ledford             =  +1.78      282  |   +0.36 1291 |   +1.43  477 |   +9.80  708 |  Chattanooga
 750  Lilli Barnes              =  +1.78      374  |   +1.79  443 |   -0.01 1645 |   -0.84 1590 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Alexa Kinas               =  +1.78      455  |   +0.50 1173 |   +1.28  568 |  +14.16  531 |  Tulsa
 752  Gabby Grantham-Medley     =  +1.78      362  |   +1.62  508 |   +0.16 1471 |   +5.60 1016 |  Duquesne
 753  Raegan McCowan            =  +1.78      465  |   +2.45  256 |   -0.67 2263 |   +7.39  869 |  Houston
 754  Aimee Michel              =  +1.77      392  |   +1.39  620 |   +0.38 1250 |   +9.88  700 |  New Mexico St.
 755  Rieyan DeSouze            =  +1.77      259  |   +0.52 1153 |   +1.25  584 |  +12.06  613 |  Texas A&M
 756  Bella Flemings            =  +1.77      320  |   +0.02 1542 |   +1.75  329 |   +6.84  921 |  Duke
 757  Mahli Abdouch             =  +1.77      343  |   +1.09  761 |   +0.68  985 |   +0.59 1449 |  South Dakota St.
 758  Theresa Hagans            =  +1.77      537  |   +0.27 1358 |   +1.50  445 |   +6.06  983 |  SMU
 759  Skylar Forbes             =  +1.77      381  |   +1.96  377 |   -0.19 1831 |  +13.77  541 |  West Virginia
 760  Taylor Wilson             =  +1.76      314  |   +0.73  968 |   +1.03  726 |   +5.57 1020 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Joy Egbuna                =  +1.76      127  |   +1.73  465 |   +0.03 1600 |  +20.12  304 |  Florida St.
 762  Florence Dallow           =  +1.76      271  |   +1.04  782 |   +0.72  950 |  +11.33  634 |  Portland
 763  Mimi Thiero               =  +1.76      107  |   +0.63 1073 |   +1.13  658 |  +30.65   94 |  Maryland
 764  Tabitha Betson            =  +1.76      194  |   +0.73  969 |   +1.02  730 |  +27.70  139 |  Michigan St.
 765  Alyssa Ervin              =  +1.76      444  |   +1.13  736 |   +0.63 1037 |   +8.54  802 |  Furman
 766  Sinai Douglas             =  +1.76      229  |   +1.45  583 |   +0.30 1337 |   -1.63 1659 |  FGCU
 767  Allie Turner              =  +1.75      452  |   +0.59 1102 |   +1.16  635 |   +3.23 1222 |  Gonzaga
 768  Dee Alexander             =  +1.75      268  |   +1.80  436 |   -0.05 1691 |   +8.61  797 |  Cincinnati
 769  Lani Smallwood            =  +1.75      135  |   +0.41 1249 |   +1.35  530 |  +24.26  211 |  Mississippi St.
 770  Magdalena Winter          =  +1.75      304  |   -0.25 1801 |   +2.00  249 |  +12.67  588 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Lauryn Swann              =  +1.75      179  |   +0.07 1494 |   +1.68  364 |  +25.09  188 |  Rutgers
 772  Laylah Reese              =  +1.75      360  |   -0.09 1658 |   +1.84  301 |   +0.85 1424 |  Central Ark.
 773  Elli Guiney               =  +1.75      401  |   +0.20 1410 |   +1.55  414 |   +5.46 1032 |  Pepperdine
 774  Inia Jones                =  +1.75      262  |   +2.24  301 |   -0.49 2102 |   +5.22 1056 |  Bradley
 775  Amandine Amorich          =  +1.74      233  |   +0.15 1444 |   +1.59  399 |   +1.99 1329 |  Loyola Maryland
 776  Samara Morrow             =  +1.74      192  |   +1.57  530 |   +0.17 1463 |  +17.92  379 |  Abilene Christian
 777  Amaya Stewart             =  +1.74      308  |   +1.41  609 |   +0.34 1297 |  +13.69  546 |  Rhode Island
 778  Amber Bullard             =  +1.74      285  |   +0.40 1251 |   +1.34  537 |   +8.93  765 |  Cincinnati
 779  London Weaver             =  +1.74      226  |   +0.32 1320 |   +1.42  485 |  +11.58  625 |  Chattanooga
 780  Kayla King                =  +1.74      180  |   +0.74  963 |   +1.00  745 |  +14.62  511 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kylee Fox                 =  +1.73      341  |   +2.22  305 |   -0.50 2108 |   +2.82 1257 |  Santa Clara
 782  Kyndal Walker             =  +1.73      259  |   +0.80  924 |   +0.93  789 |   -0.15 1528 |  Georgia Tech
 783  Dionne Madjo              =  +1.73      261  |   +1.20  707 |   +0.53 1114 |   +9.89  699 |  San Diego St.
 784  Raevin Washington         =  +1.72      308  |   +1.47  576 |   +0.26 1373 |   +7.12  897 |  Duquesne
 785  Phoenix Stotijn           =  +1.72      372  |   +0.65 1044 |   +1.07  698 |   +7.56  857 |  Auburn
 786  Mariam Traore             =  +1.72      175  |   +1.67  487 |   +0.06 1573 |  +18.73  347 |  BYU
 787  Ashleigh Connor           =  +1.72      386  |   +0.90  868 |   +0.82  863 |  +11.08  639 |  Iowa St.
 788  Ashley Redd               =  +1.72      266  |   -0.60 2127 |   +2.32  162 |   +2.73 1261 |  Binghamton
 789  Shailyn Pinkney           =  +1.72      143  |   -0.03 1601 |   +1.74  332 |   +9.77  710 |  Seton Hall
 790  Oshauna Holland           =  +1.72      363  |   +2.57  227 |   -0.86 2437 |   +7.14  892 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Jaleesa Molina            =  +1.72      286  |   -0.10 1663 |   +1.82  307 |   +9.22  744 |  Syracuse
 792  Alayna Rocco              =  +1.71      180  |   +0.51 1169 |   +1.21  605 |   +7.39  870 |  Harvard
 793  Shadasia Brackens         =  +1.71      337  |   +1.08  763 |   +0.63 1035 |   +0.36 1473 |  Old Dominion
 794  Dani Ceseretti            =  +1.71      372  |   +1.81  433 |   -0.10 1743 |   +1.18 1405 |  Villanova
 795  Desrae Kyles              =  +1.71      264  |   +0.77  939 |   +0.95  779 |  +18.13  374 |  Ole Miss
 796  Ally Hollifield           =  +1.71      343  |   +0.41 1248 |   +1.30  560 |  +10.37  672 |  Western Caro.
 797  Kamora Pruitt             =  +1.71      261  |   -0.00 1571 |   +1.71  350 |   +9.70  714 |  NC State
 798  Kendall Hendrix           =  +1.71      323  |   +0.34 1298 |   +1.36  517 |   -3.10 1793 |  Loyola Chicago
 799  Sarah Rambus              =  +1.71      383  |   +1.10  750 |   +0.61 1052 |   +9.96  693 |  Syracuse
 800  Daniele Paunksnyte        =  +1.70      449  |   +1.64  495 |   +0.06 1563 |   +2.27 1303 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Erica Moon                =  +1.70      354  |   +0.52 1155 |   +1.18  625 |   +4.43 1129 |  Georgia Tech
 802  Opal Bird                 =  +1.70      405  |   +0.59 1100 |   +1.10  675 |   +7.09  899 |  Wake Forest
 803  Ella Bobe                 =  +1.69      187  |   +1.55  538 |   +0.14 1490 |   -1.14 1619 |  Southern Ind.
 804  Asha Sra                  =  +1.68      223  |   -0.65 2161 |   +2.33  158 |  +19.94  314 |  Tulane
 805  Bri Robinson              =  +1.68      224  |   +0.54 1136 |   +1.14  652 |  +10.18  679 |  South Dakota
 806  Serenity Lancaster        =  +1.68      112  |   +1.33  643 |   +0.35 1281 |  +22.14  259 |  St. John's (NY)
 807  Amor Harris               =  +1.68      215  |   +0.96  828 |   +0.72  953 |   +8.72  788 |  George Washington
 808  Alisha Peavy              =  +1.68      348  |   +1.05  779 |   +0.63 1038 |  +13.69  545 |  Tulsa
 809  Kathy Kersaint            =  +1.67      334  |   +0.43 1228 |   +1.25  585 |   +8.74  786 |  Monmouth
 810  Laura Vilcinskas          =  +1.67      146  |   +1.60  517 |   +0.08 1548 |  +29.41  108 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Tiara Thompson            =  +1.67      248  |   -0.06 1626 |   +1.73  344 |   +9.88  701 |  UNCW
 812  Summer Yancy              =  +1.66      360  |   +0.94  844 |   +0.72  951 |   +5.52 1025 |  George Mason
 813  Addison Carr              =  +1.66      170  |   +0.18 1425 |   +1.48  451 |  +21.99  263 |  Texas St.
 814  Shannon Blacher           =  +1.66      344  |   -0.09 1653 |   +1.74  333 |   -1.54 1649 |  Southern Ind.
 815  Jenessa Cotton            =  +1.66      168  |   -0.30 1858 |   +1.96  261 |  +10.87  648 |  Sacramento St.
 816  Taylor Young              =  +1.65      402  |   +1.49  562 |   +0.16 1472 |   +3.12 1232 |  Oregon St.
 817  Dani Carnegie             =  +1.65      368  |   +1.27  669 |   +0.38 1256 |  +18.85  342 |  Iowa
 818  Emma Briggs               =  +1.65      402  |   -0.00 1569 |   +1.65  377 |   +9.85  703 |  Furman
 819  Jaliya Davis              =  +1.64      458  |   +1.63  500 |   +0.01 1630 |   +6.32  961 |  Kansas
 820  Kyla Bryant               =  +1.64      347  |   +0.44 1218 |   +1.20  612 |   +2.34 1296 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Deb Okechukwu             =  +1.63      108  |   +0.98  819 |   +0.66 1012 |  +14.30  527 |  Stony Brook
 822  Mya Johnson               =  +1.63      119  |   +0.86  886 |   +0.77  907 |   +6.84  922 |  Bethune-Cookman
 823  Yohana Fami               =  +1.61      221  |   -0.52 2037 |   +2.13  211 |  +18.41  358 |  St. John's (NY)
 824  Taija Sta. Maria          =  +1.60      341  |   +0.31 1332 |   +1.30  563 |   +6.37  958 |  Pepperdine
 825  Caitlyn Kramer            =  +1.60      328  |   +0.98  816 |   +0.62 1045 |   +0.48 1462 |  Brown
 826  Jadyn Atchison            =  +1.60      271  |   +1.42  597 |   +0.17 1461 |   -1.61 1655 |  App State
 827  Beautiful Waheed          =  +1.60      277  |   +0.25 1367 |   +1.34  533 |  +12.36  597 |  Arkansas
 828  Ana Pinheiro              =  +1.59      316  |   +0.47 1204 |   +1.13  659 |  +15.01  495 |  Idaho
 829  Elisha Dykstra            =  +1.59      248  |   +0.22 1389 |   +1.37  513 |   +0.02 1509 |  Lindenwood
 830  Zara Russell              =  +1.59      213  |   +1.27  666 |   +0.31 1330 |  +14.51  518 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Saroiya Ajomale           =  +1.58      407  |   +2.23  304 |   -0.64 2241 |   +0.88 1422 |  Indiana St.
 832  Kaylea Lacey              =  +1.58      334  |   +0.94  846 |   +0.64 1018 |   +2.21 1313 |  Wichita St.
 833  Elyn Bowers               =  +1.57      364  |   +1.86  410 |   -0.29 1902 |   +7.78  848 |  Eastern Wash.
 834  Neenah George             =  +1.57      335  |   +1.29  659 |   +0.28 1357 |   +0.27 1484 |  Northern Colo.
 835  Ja'Kahla Craft            =  +1.57      471  |   +0.61 1083 |   +0.95  775 |   +3.53 1193 |  Seton Hall
 836  Cori Allen                =  +1.57      283  |   +1.21  698 |   +0.36 1277 |   +9.00  762 |  Dayton
 837  Rhian Stokes              =  +1.56      179  |   -0.43 1955 |   +1.99  250 |   +3.28 1214 |  Saint Joseph's
 838  Lana McCarthy             =  +1.56      266  |   +1.46  580 |   +0.10 1521 |  +15.21  487 |  Fairfield
 839  Keslyn Secrist            =  +1.56      424  |   +2.18  319 |   -0.62 2221 |  +12.24  604 |  Murray St.
 840  Julia Karpell             =  +1.56      232  |   +0.99  811 |   +0.56 1095 |   +9.36  738 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jaelynn Housey            =  +1.55      371  |   +0.41 1240 |   +1.14  647 |   +1.24 1397 |  Fla. Atlantic
 842  Brooke McLeod             =  +1.55      342  |   +0.03 1540 |   +1.52  431 |   +8.79  781 |  Dayton
 843  Dymonique Maxie           =  +1.55      326  |   +1.09  755 |   +0.46 1177 |   +5.58 1017 |  UC San Diego
 844  Sarah Miller              =  +1.55      229  |   -0.08 1642 |   +1.63  385 |   +8.84  775 |  UC Irvine
 845  Hayleigh Breland          =  +1.54      468  |   +1.46  579 |   +0.08 1543 |   +8.03  830 |  Southern Miss.
 846  Hillary Dawson            =  +1.54      227  |   +0.69 1014 |   +0.85  843 |  +18.14  373 |  Louisiana Tech
 847  Kira Reynolds             =  +1.54      206  |   +0.21 1397 |   +1.33  542 |  +13.93  537 |  Colorado
 848  Aniya Hooker              =  +1.54      344  |   +1.67  486 |   -0.14 1782 |   +2.67 1268 |  Santa Clara
 849  Rachel Wirts              =  +1.54      111  |   +0.38 1277 |   +1.16  636 |   +6.30  964 |  Villanova
 850  Kaliyah Sain              =  +1.54      358  |   +1.01  801 |   +0.53 1117 |   -4.49 1939 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Teryn Gardner             =  +1.54      361  |   +2.63  217 |   -1.09 2617 |   +3.35 1206 |  Gonzaga
 852  Helen Holley              =  +1.53      229  |   +0.46 1212 |   +1.08  693 |   -0.58 1563 |  Ball St.
 853  Loghan Johnson            =  +1.53      171  |   +0.61 1087 |   +0.92  793 |  +12.72  586 |  UNCW
 854  Bailey Hape               =  +1.53      182  |   +0.25 1374 |   +1.28  566 |   -1.53 1648 |  Samford
 855  Karisma Flores            =  +1.53      242  |   +0.57 1117 |   +0.96  770 |   +8.90  768 |  UC Santa Barbara
 856  Camryn Tade               =  +1.53      372  |   +1.08  764 |   +0.45 1190 |   +5.29 1047 |  Army West Point
 857  Lala Woods                =  +1.53      171  |   +1.29  657 |   +0.23 1409 |   +6.98  909 |  Maine
 858  Jada Kendrick             =  +1.52      232  |   -1.15 2533 |   +2.67  103 |   +2.66 1271 |  Howard
 859  Safi Kolliegbo            =  +1.52      312  |   +0.80  921 |   +0.72  948 |   +1.78 1343 |  Delaware
 860  Winner Bartholomew        =  +1.52      306  |   +0.56 1120 |   +0.96  769 |   +7.71  852 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Laia Crespin Pastor       =  +1.52      382  |   +1.16  725 |   +0.36 1274 |   +6.87  916 |  VCU
 862  Journee Harris            =  +1.52      135  |   +0.60 1093 |   +0.92  803 |   +1.33 1385 |  Southeast Mo. St.
 863  Kloe Froebe               =  +1.52      428  |   +1.64  497 |   -0.12 1764 |  +12.64  590 |  Colorado St.
 864  Ella Brow                 =  +1.52      152  |   +1.09  751 |   +0.42 1219 |  +18.20  370 |  Baylor
 865  Lucia France              =  +1.51      203  |   +1.14  732 |   +0.37 1263 |   +9.99  691 |  ETSU
 866  Angelina Nice             =  +1.51      360  |   -1.02 2434 |   +2.53  122 |   -2.25 1713 |  Radford
 867  Tamya Smith               =  +1.51      274  |   +2.19  316 |   -0.68 2277 |   +5.68 1008 |  Memphis
 868  Anastasija Veljovic       =  +1.51      344  |   -0.83 2307 |   +2.34  157 |   +5.02 1069 |  Fordham
 869  Maya Aguilar              =  +1.51      245  |   +0.64 1065 |   +0.87  836 |   -4.14 1896 |  Mercyhurst
 870  Elena Alvarez Castellanos =  +1.50      372  |   +0.36 1290 |   +1.15  642 |   +5.32 1043 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Dora Kastl                =  +1.50      248  |   +1.39  617 |   +0.11 1514 |   +8.37  813 |  Yale
 872  Kate Amelotte             =  +1.50      233  |   +0.04 1528 |   +1.46  461 |   +1.70 1352 |  Creighton
 873  Landon Forbes             =  +1.50      220  |   +0.91  860 |   +0.58 1074 |  +10.27  676 |  Missouri St.
 874  Kam Herring               =  +1.50      132  |   +1.33  642 |   +0.16 1470 |  +13.09  570 |  Marquette
 875  Stephanie Okechukwu       =  +1.50      222  |   +0.07 1501 |   +1.43  480 |  +12.42  596 |  Texas Tech
 876  Jyah LoVett               =  +1.49      292  |   +0.65 1053 |   +0.85  850 |   +4.42 1132 |  Toledo
 877  Kaniya Boyd               =  +1.49      393  |   +0.48 1191 |   +1.01  736 |   +5.31 1044 |  Texas A&M
 878  Brianne Bailey            =  +1.49      160  |   +0.72  980 |   +0.77  906 |   +5.94  990 |  Montana St.
 879  Marissa Gingrich          =  +1.49      114  |   -0.01 1578 |   +1.50  448 |  +15.51  473 |  NJIT
 880  Savannah Curry            =  +1.49      280  |   +0.59 1101 |   +0.90  817 |  +13.64  550 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Caitlin Staley            =  +1.49      153  |   +1.05  777 |   +0.43 1204 |  +25.10  187 |  Alabama
 882  Idara Udo                 =  +1.49      315  |   -0.09 1652 |   +1.57  407 |   -0.27 1539 |  UTSA
 883  Louis Volker              =  +1.48      444  |   +1.25  681 |   +0.23 1411 |   +6.21  973 |  DePaul
 884  Caitlyn Martin            =  +1.48      201  |   -0.36 1903 |   +1.83  302 |  +13.58  553 |  Fordham
 885  Caterina Piatti           =  +1.47      421  |   +1.82  426 |   -0.35 1948 |   +8.07  826 |  Virginia
 886  Kennedy Harris            =  +1.47      289  |   +0.44 1221 |   +1.03  723 |  +14.53  516 |  West Virginia
 887  Ashlyn Rean               =  +1.46      379  |   +0.37 1282 |   +1.10  677 |  +11.99  618 |  Fresno St.
 888  Abbey Schreacke           =  +1.46      201  |   +1.46  577 |   -0.00 1642 |  +12.13  609 |  Missouri
 889  Jasmyn Cooper-Derba       =  +1.46      498  |   +2.48  250 |   -1.02 2553 |   +4.26 1144 |  Northwestern
 890  Ariel Little              =  +1.46      293  |   +0.67 1023 |   +0.78  891 |   +6.16  977 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Malia Ruud                =  +1.46      283  |   +0.09 1485 |   +1.37  515 |   -1.10 1610 |  Washington St.
 892  Helena Danielewicz        =  +1.45      265  |   +1.20  705 |   +0.25 1388 |   +9.00  761 |  Wake Forest
 893  Fiona Madigan             =  +1.44      124  |   +0.42 1237 |   +1.02  731 |   +0.57 1451 |  NIU
 894  Courtenay Lee             =  +1.44      124  |   -0.05 1622 |   +1.49  449 |   -4.49 1937 |  Southeast Mo. St.
 895  Adrianna Gonzalez         =  +1.44      420  |   +1.40  611 |   +0.03 1595 |   +5.47 1030 |  Iona
 896  Sofia Munoz               =  +1.44      184  |   +1.01  799 |   +0.42 1217 |   +9.13  749 |  Georgia Tech
 897  Tahys Da Silva            =  +1.43      319  |   +0.44 1222 |   +1.00  744 |   +9.68  717 |  Texas Tech
 898  Emma Schoen               =  +1.43      179  |   +1.16  720 |   +0.27 1367 |  +14.53  517 |  Richmond
 899  Tessa Liggio              =  +1.43      348  |   +1.70  475 |   -0.27 1892 |   +2.13 1317 |  Bucknell
 900  Samirah Mamoudou          =  +1.43      247  |   +1.81  431 |   -0.38 1987 |   -1.47 1642 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Gia Vukona                =  +1.43      142  |   +0.55 1131 |   +0.88  830 |   +5.53 1022 |  Idaho St.
 902  Ava Uhrich                =  +1.43      412  |   +0.95  837 |   +0.48 1156 |   -0.82 1588 |  Southern Utah
 903  Ella Wigal                =  +1.43      246  |   -1.37 2662 |   +2.80   84 |   -1.42 1641 |  Winthrop
 904  Bryn Martin               =  +1.43      131  |   +0.82  915 |   +0.61 1053 |  +22.70  246 |  Ohio St.
 905  Destiny Thomas            =  +1.42      275  |   +1.15  729 |   +0.27 1361 |   +6.52  944 |  Memphis
 906  Ella Trinkaus             =  +1.42      233  |   +0.50 1176 |   +0.92  799 |   +4.77 1094 |  St. Bonaventure
 907  Kinley Lewis              =  +1.42      184  |   +0.02 1551 |   +1.40  499 |  +11.59  623 |  James Madison
 908  Evelina Otto              =  +1.42      209  |   +0.83  908 |   +0.59 1068 |  +12.52  593 |  Utah
 909  Kamie Ellis               =  +1.41      191  |   +1.48  570 |   -0.07 1714 |   +4.55 1114 |  Ohio
 910  Angelica Velez            =  +1.41      261  |   +0.10 1481 |   +1.32  551 |  +10.30  675 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Samantha Serrano          =  +1.41      243  |   +0.44 1219 |   +0.97  761 |   +5.29 1046 |  East Texas A&M
 912  Natalie Picton            =  +1.41      400  |   +0.05 1521 |   +1.35  525 |   +6.41  954 |  Sacramento St.
 913  Nicole Ogun               =  +1.40      349  |   +0.53 1139 |   +0.87  835 |   -7.15 2149 |  Utah St.
 914  Shakira Gresham           =  +1.40      257  |   -0.13 1693 |   +1.53  429 |   +0.41 1470 |  Longwood
 915  Kobe Johnson              =  +1.40      135  |   +1.09  752 |   +0.30 1335 |   +4.19 1149 |  UTEP
 916  Zoey Ward                 =  +1.40      530  |   +2.03  359 |   -0.63 2228 |   +3.85 1171 |  DePaul
 917  Jordana Codio             =  +1.40      273  |   -0.40 1930 |   +1.79  312 |  +16.85  432 |  Georgia
 918  Meri Kanerva              =  +1.40      496  |   +0.21 1404 |   +1.19  618 |   +0.32 1477 |  Xavier
 919  Emily Eadie               =  +1.39      222  |   +0.71  997 |   +0.69  982 |   +6.58  935 |  Princeton
 920  Paloma Garcia Rosado      =  +1.39      248  |   -0.14 1706 |   +1.53  427 |   +4.09 1157 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Theresa Biladi            =  +1.39      328  |   +0.73  975 |   +0.66 1005 |   -3.78 1865 |  FDU
 922  Karrington Asp            =  +1.39      319  |   +1.16  721 |   +0.23 1415 |   +0.34 1474 |  North Dakota St.
 923  Eva Agba                  =  +1.38      270  |   +0.44 1220 |   +0.95  780 |  +11.36  631 |  New Mexico St.
 924  Ainaya Williams           =  +1.38      261  |   -0.01 1592 |   +1.39  503 |   +6.77  926 |  Memphis
 925  Savi Mi                   =  +1.38      190  |   +1.50  556 |   -0.13 1776 |  +10.14  682 |  San Francisco
 926  Michelle Ugwah            =  +1.37      251  |   -0.19 1745 |   +1.56  410 |   +8.83  776 |  Eastern Ky.
 927  GiGi Gamble               =  +1.36      380  |   +1.49  565 |   -0.12 1769 |   +8.07  825 |  Monmouth
 928  Gabby Robinson            =  +1.36      128  |   -0.12 1682 |   +1.48  452 |   -0.11 1523 |  Cal Poly
 929  Natalie Fox               =  +1.35      232  |   -0.16 1721 |   +1.51  435 |   +6.67  928 |  William & Mary
 930  London Caldwell           =  +1.35      170  |   +0.83  906 |   +0.52 1123 |   +4.15 1152 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Brooklynn Haywood         =  +1.35      339  |   +0.80  920 |   +0.55 1105 |   +7.22  884 |  Oregon
 932  Shay Ijiwoye              =  +1.35      535  |   +1.16  724 |   +0.19 1443 |   -5.39 2011 |  Stanford
 933  Whitley Rogers            =  +1.35      341  |   +1.85  414 |   -0.51 2119 |   +9.84  706 |  Arkansas
 934  AVERY.HURST               =  +1.34      350  |   +1.48  569 |   -0.14 1786 |   -5.38 2009 |  Kansas City
 935  Lamiracle Lebon           =  +1.34      247  |   +0.32 1321 |   +1.02  729 |   +1.16 1408 |  Pacific
 936  Layla-J Cameron           =  +1.34      196  |   +0.96  831 |   +0.38 1253 |   +3.36 1203 |  Central Ark.
 937  Destinee Hooks            =  +1.34      402  |   +0.55 1127 |   +0.79  888 |   +7.68  853 |  Texas Tech
 938  Adriana Robles            =  +1.33      351  |   -0.79 2276 |   +2.12  212 |   -0.55 1562 |  UTSA
 939  Tootie Lockett            =  +1.33      308  |   +1.41  606 |   -0.08 1728 |  +16.96  426 |  Mississippi St.
 940  Antonicia Moultrie        =  +1.33      224  |   +0.65 1054 |   +0.68  984 |   +1.26 1393 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Karina Bystry             =  +1.32      248  |   +0.64 1067 |   +0.69  981 |  +18.86  341 |  Butler
 942  Nataliyah Gray            =  +1.32      245  |   +0.45 1216 |   +0.88  832 |  +16.41  444 |  Tulane
 943  Jamonica Chambers         =  +1.32      113  |   +0.72  989 |   +0.60 1062 |   +0.44 1467 |  Troy
 944  Praise Egharevba          =  +1.31      167  |   +0.04 1526 |   +1.27  570 |   +4.85 1086 |  UTSA
 945  Chinenye Odenigbo         =  +1.31      280  |   +0.94  840 |   +0.37 1266 |   +5.83  996 |  Massachusetts
 946  Raven Preston             =  +1.31      221  |   +1.21  697 |   +0.10 1523 |   -0.70 1572 |  App State
 947  Alice Veilleux            =  +1.31      436  |   +1.66  490 |   -0.35 1953 |   -1.35 1633 |  Bradley
 948  Lauren Johnson            =  +1.31      298  |   +0.04 1530 |   +1.27  575 |   +3.13 1229 |  Utah Valley
 949  Addison Rhodes            =  +1.30      292  |   +2.17  324 |   -0.87 2447 |  +12.34  600 |  Fairfield
 950  KK Brodie                 =  +1.30      295  |   +0.24 1381 |   +1.06  707 |   -4.93 1975 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Brooke Bender             =  +1.30      154  |   +0.91  863 |   +0.39 1246 |   +5.48 1029 |  Villanova
 952  Lynn Peters               =  +1.30      134  |   +0.73  973 |   +0.57 1091 |   +2.71 1263 |  Liberty
 953  Reganne Reardon           =  +1.29      254  |   +1.32  645 |   -0.03 1666 |   +5.23 1053 |  Army West Point
 954  Malia Lenz                =  +1.29      153  |   +0.55 1130 |   +0.74  929 |  +11.50  628 |  Vermont
 955  Ava Schmidt               =  +1.28      109  |   +0.71  991 |   +0.57 1089 |  +16.40  445 |  Santa Clara
 956  Mable Doumbia             =  +1.28      229  |   +0.03 1541 |   +1.25  579 |   +7.27  878 |  FIU
 957  Clare Valentine           =  +1.28      280  |   -0.62 2143 |   +1.90  281 |   +2.88 1248 |  Idaho St.
 958  Lara Alonso               =  +1.28      282  |   -0.13 1694 |   +1.40  498 |   +3.41 1198 |  Oregon St.
 959  Harissoum Coulibaly       =  +1.27      277  |   +0.55 1132 |   +0.72  946 |  +18.10  376 |  Tennessee
 960  Zoli Khalil               =  +1.27      290  |   +0.54 1137 |   +0.73  936 |   +2.29 1301 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Maggie Hutka              =  +1.27      250  |   +0.49 1181 |   +0.78  893 |   +2.88 1249 |  Idaho St.
 962  Angela Carroll            =  +1.27      279  |   +1.24  685 |   +0.02 1609 |   +3.01 1239 |  Arkansas St.
 963  Allison Kaminski          =  +1.26      105  |   +1.44  587 |   -0.18 1818 |   -4.43 1928 |  FDU
 964  Marta Moscarella          =  +1.26      194  |   +2.17  326 |   -0.91 2473 |   +5.57 1019 |  Xavier
 965  Naylee Cortes             =  +1.26      195  |   +0.12 1465 |   +1.14  649 |  +12.19  606 |  UNCW
 966  Ja'naya Meyers            =  +1.26      242  |   +1.48  566 |   -0.22 1857 |  -16.00 2677 |  Morgan St.
 967  Reyleigh Hess             =  +1.25      313  |   +1.35  638 |   -0.10 1748 |   +6.61  934 |  California Baptist
 968  Kailyn Fields             =  +1.25      305  |   +0.67 1033 |   +0.58 1075 |   -0.26 1537 |  Radford
 969  Sina Höllerl              =  +1.24      189  |   +0.72  981 |   +0.52 1120 |  +24.55  202 |  Oklahoma
 970  Kate Clarke               =  +1.24      497  |   +0.71  994 |   +0.53 1113 |   +4.51 1118 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Tiara Bellamy             =  +1.24      305  |   +0.60 1090 |   +0.64 1026 |   +6.23  969 |  UMBC
 972  Brynna Pukis              =  +1.24      264  |   +0.18 1422 |   +1.06  708 |  +13.66  547 |  Idaho
 973  Nile Muguira Orbe         =  +1.24      187  |   +0.38 1275 |   +0.86  840 |   +1.90 1331 |  Western Mich.
 974  Danae Powell              =  +1.23      369  |   -1.14 2524 |   +2.37  150 |   +6.22  972 |  LMU (CA)
 975  Fanta Kone                =  +1.23      269  |   -0.51 2021 |   +1.75  330 |   +1.44 1375 |  Sam Houston
 976  Lydia Chatira             =  +1.23      420  |   +1.21  699 |   +0.02 1615 |   +2.29 1302 |  Harvard
 977  Princess Okafor Nweze     =  +1.23      203  |   +1.06  771 |   +0.17 1466 |   +0.17 1495 |  CSUN
 978  Mia Broom                 =  +1.23      447  |   +1.07  765 |   +0.15 1480 |   +5.58 1018 |  Columbia
 979  Talia Maxwell             =  +1.23      282  |   +1.46  581 |   -0.23 1866 |   +0.43 1468 |  Cal St. Fullerton
 980  Marta Fernandez           =  +1.23      250  |   +1.27  667 |   -0.05 1690 |   +7.37  871 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Alaina Williams           =  +1.23      266  |   +0.60 1092 |   +0.62 1041 |   +7.46  862 |  UMBC
 982  Sophie Hawkinson          =  +1.23      273  |   +0.76  948 |   +0.47 1169 |   +0.47 1463 |  North Dakota St.
 983  Macy Spencer              =  +1.21      473  |   -0.21 1762 |   +1.42  481 |   +6.40  955 |  VCU
 984  Damara Allen              =  +1.21      277  |   -0.13 1697 |   +1.34  536 |   +0.55 1455 |  UTSA
 985  Reagan Jackson            =  +1.21      263  |   -0.24 1789 |   +1.44  469 |   +7.40  867 |  Cincinnati
 986  Mackenzie Chatfield       =  +1.20      482  |   +0.63 1075 |   +0.58 1077 |   -2.56 1731 |  Washington St.
 987  Myanna Hatchette          =  +1.20      417  |   +0.07 1500 |   +1.13  655 |   +3.12 1231 |  Siena
 988  Bella Toomey              =  +1.20      154  |   +0.31 1324 |   +0.89  825 |   +8.06  827 |  UNCW
 989  Orlagh Gormley            =  +1.19      465  |   +0.96  827 |   +0.23 1408 |   -4.85 1967 |  Providence
 990  Brittany Harshaw          =  +1.19      414  |   +1.20  706 |   -0.00 1640 |   +7.54  859 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Tierney Madigan           =  +1.19      334  |   +1.97  375 |   -0.78 2358 |   -2.53 1728 |  Milwaukee
 992  Denza Allen               =  +1.19      304  |   +1.40  613 |   -0.21 1845 |   -4.34 1922 |  Valparaiso
 993  Raiane Dos Santos         =  +1.19      188  |   +0.92  857 |   +0.27 1366 |   +4.93 1078 |  Stony Brook
 994  Regan Williams            =  +1.18      144  |   +0.54 1135 |   +0.63 1034 |   +8.12  823 |  Kansas
 995  Gabbie Grooms             =  +1.18      328  |   +0.31 1325 |   +0.86  838 |   +9.09  754 |  Chattanooga
 996  Ava Andrews               =  +1.17      269  |   +0.69 1011 |   +0.48 1154 |   +0.25 1485 |  Delaware
 997  Kynnedi Davis             =  +1.17      412  |   +1.06  773 |   +0.11 1515 |   +6.52  942 |  Southern Ill.
 998  Reese Zemitis             =  +1.16      376  |   +1.37  628 |   -0.21 1848 |   +1.17 1406 |  Bucknell
 999  Sara Mangan               =  +1.15      344  |   +2.08  347 |   -0.93 2496 |   +6.86  918 |  Portland
1000  E'Marriha Johnson         =  +1.15      219  |   +1.51  554 |   -0.36 1963 |  +13.76  542 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Alyssa Koerkenmeier       =  +1.15      304  |   -0.51 2017 |   +1.67  367 |   +4.37 1136 |  Saint Louis
1002  Tish Blackwood            =  +1.15      206  |   -0.15 1719 |   +1.31  558 |   +8.06  828 |  Austin Peay
1003  Esther Rodellar           =  +1.15      213  |   +0.41 1239 |   +0.73  939 |   +0.69 1438 |  Sam Houston
1004  Khia Miller               =  +1.14      520  |   +0.94  845 |   +0.21 1429 |   +5.08 1061 |  Georgetown
1005  Gabriella Kelley          =  +1.14      127  |   +0.65 1046 |   +0.48 1151 |   +9.52  725 |  Penn
1006  Carrington Jones          =  +1.13      343  |   +1.01  798 |   +0.12 1504 |  -11.43 2442 |  Southeast Mo. St.
1007  Kiera Pemberton           =  +1.13      359  |   +0.89  874 |   +0.24 1399 |   +6.90  914 |  San Diego
1008  Meredith Tippner          =  +1.13      338  |   -0.25 1806 |   +1.38  509 |   +7.00  907 |  High Point
1009  Darrionna Howard          =  +1.13      215  |   +0.85  892 |   +0.28 1356 |   -2.01 1690 |  N.C. A&T
1010  Zyanna Walker             =  +1.13      373  |   -0.08 1647 |   +1.21  602 |   +8.84  773 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Tamia Watkins             =  +1.13      312  |   +0.16 1440 |   +0.97  763 |   +3.36 1204 |  Elon
1012  Adama Badjie Coly         =  +1.12      206  |   +0.76  946 |   +0.36 1272 |   +6.85  920 |  FIU
1013  Ashleigh Battle           =  +1.12      200  |   -0.31 1865 |   +1.43  476 |   -7.42 2172 |  Charleston So.
1014  Gianna Smith              =  +1.12      120  |   +1.16  726 |   -0.04 1678 |  +14.58  512 |  Colorado St.
1015  De'Naya Rippey            =  +1.11      291  |   +1.50  559 |   -0.38 1986 |   +6.58  936 |  Duquesne
1016  Abby Tuttle               =  +1.11      346  |   +0.62 1081 |   +0.49 1145 |   -7.69 2197 |  UNI
1017  Rose Simpson              =  +1.11      247  |   +0.75  951 |   +0.35 1279 |   +1.53 1367 |  UNC Greensboro
1018  Paris Gilmore             =  +1.11      207  |   +1.02  794 |   +0.09 1534 |   +7.92  843 |  Marshall
1019  Yasmeen Schmidt           =  +1.10      207  |   +0.81  917 |   +0.29 1343 |   +8.72  789 |  Grand Canyon
1020  Amirah Anderson           =  +1.10      443  |   +2.27  295 |   -1.16 2672 |  +18.81  346 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Jocelyn Land              =  +1.10      253  |   +0.89  871 |   +0.21 1427 |   -3.89 1875 |  Montana
1022  Adja Kane                 =  +1.10      428  |   +0.87  883 |   +0.23 1413 |   +6.45  950 |  SMU
1023  Reagan Hurst              =  +1.10      253  |   +1.05  778 |   +0.05 1580 |   +6.08  981 |  Massachusetts
1024  Tyi Skinner               =  +1.09      350  |   +0.67 1029 |   +0.42 1218 |   +9.94  695 |  Syracuse
1025  Ann Zachariah             =  +1.09      291  |   +1.14  731 |   -0.06 1705 |   +9.05  756 |  VCU
1026  Caroline Lyles            =  +1.09      327  |   -0.04 1619 |   +1.13  657 |   -2.30 1717 |  Tarleton St.
1027  Kaitlyn Duhon             =  +1.09      313  |   +1.48  568 |   -0.40 1999 |   +3.06 1237 |  Auburn
1028  Vivian Onugha             =  +1.08      252  |   +0.19 1415 |   +0.89  820 |   +0.29 1481 |  Fla. Atlantic
1029  Ariadna Vidales           =  +1.08      108  |   +0.39 1261 |   +0.69  979 |  +12.65  589 |  Seton Hall
1030  Faith McCallop            =  +1.08      233  |   +0.38 1270 |   +0.69  973 |   +2.12 1318 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Sharnecce Currie-Jelks    =  +1.08      420  |   +1.74  460 |   -0.66 2253 |  +10.86  649 |  Murray St.
1032  Kyla Hollier              =  +1.08      114  |   +0.17 1428 |   +0.90  814 |  +14.15  532 |  Colorado St.
1033  Nevaeh Caffey             =  +1.07      537  |   +1.55  540 |   -0.48 2091 |   +7.14  894 |  Missouri
1034  Amina Gray                =  +1.07      453  |   -0.02 1596 |   +1.09  682 |   +0.88 1421 |  Arkansas St.
1035  Tessa Grady               =  +1.06      308  |   +1.69  478 |   -0.63 2225 |   +1.87 1338 |  Coastal Carolina
1036  Mia Mancini               =  +1.06      394  |   +0.37 1284 |   +0.70  968 |   +6.97  910 |  Bryant
1037  Kortney Doman             =  +1.06      407  |   +0.34 1300 |   +0.71  957 |   -0.97 1599 |  Southern Utah
1038  Kennedy Umeh              =  +1.05      169  |   +0.01 1558 |   +1.05  715 |   -3.65 1850 |  Stanford
1039  Evelyn McKnight           =  +1.05      315  |   +0.33 1305 |   +0.72  954 |   +0.56 1452 |  Youngstown St.
1040  Jade Jones                =  +1.05      317  |   -0.65 2163 |   +1.70  356 |   +7.43  863 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Joanie Quinn              =  +1.05      354  |   +0.06 1513 |   +0.99  751 |   -3.13 1795 |  La Salle
1042  Maia Jones                =  +1.05      339  |   +2.56  231 |   -1.51 2850 |   +1.16 1409 |  Santa Clara
1043  Katie Donovan             =  +1.04      276  |   -0.18 1740 |   +1.23  595 |   +1.37 1383 |  Davidson
1044  McKinley Willardson       =  +1.04      259  |   -1.00 2419 |   +2.05  239 |   +5.21 1057 |  California Baptist
1045  Emma Haan                 =  +1.03      395  |   +1.64  493 |   -0.61 2207 |   +4.36 1137 |  Vermont
1046  Trinity Moore             =  +1.03      371  |   +0.73  978 |   +0.31 1332 |   +9.93  696 |  James Madison
1047  Jordan Wood               =  +1.03      126  |   +0.50 1177 |   +0.53 1111 |   +8.52  803 |  Duke
1048  Emma Blair                =  +1.03      226  |   -0.24 1793 |   +1.27  571 |   +4.44 1127 |  USC Upstate
1049  Shamira Morton            =  +1.03      177  |   +0.98  817 |   +0.05 1579 |   +3.49 1195 |  Seton Hall
1050  Xamiya Walton             =  +1.03      299  |   +1.58  524 |   -0.55 2161 |   +4.66 1106 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Elina Aarnisalo           =  +1.03      264  |   +1.52  548 |   -0.49 2105 |   +5.52 1024 |  UCLA
1052  Fiona Hastick             =  +1.02      338  |   +0.27 1360 |   +0.75  919 |   +4.43 1128 |  Army West Point
1053  Heloisa Carrera           =  +1.02      327  |   +0.83  909 |   +0.19 1447 |  +17.85  383 |  Arizona St.
1054  Athena Tomlinson          =  +1.01      507  |   +0.25 1370 |   +0.76  910 |   +1.64 1356 |  Boston College
1055  Ellie McDermid            =  +1.01      475  |   -0.53 2046 |   +1.54  423 |   -1.06 1606 |  Bradley
1056  Hilary Behrens            =  +1.01      139  |   +1.98  373 |   -0.97 2515 |   +1.21 1400 |  South Dakota St.
1057  Crislyn Rose              =  +1.01      488  |   +1.73  461 |   -0.73 2321 |   +0.46 1466 |  Arkansas St.
1058  Solenne Olenga            =  +1.01      285  |   +0.30 1336 |   +0.70  960 |   +0.03 1507 |  Lamar University
1059  Stella Lockhart           =  +1.00      195  |   +0.43 1232 |   +0.58 1079 |   +4.44 1126 |  Georgetown
1060  Jada Maples               =  +1.00      127  |   +0.76  945 |   +0.24 1407 |  +14.48  520 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Chelsea Bishop            =  +1.00      227  |   +1.19  709 |   -0.20 1838 |   +1.45 1374 |  UT Arlington
1062  Rebecca Donnelly          =  +0.99      363  |   +1.43  594 |   -0.43 2043 |   -0.64 1566 |  UC Davis
1063  Mahliya Wilson            =  +0.99      127  |   +0.74  964 |   +0.25 1387 |   +2.80 1259 |  Seattle U
1064  Zy Thompson               =  +0.99      205  |   +0.07 1502 |   +0.92  792 |   +3.30 1211 |  McNeese
1065  Candace Kpetikou          =  +0.99      376  |   +0.67 1031 |   +0.33 1314 |   +8.15  820 |  UCF
1066  Kayl Petersen             =  +0.99      344  |   +0.64 1056 |   +0.35 1286 |   +4.32 1141 |  Marquette
1067  Aurora Almón              =  +0.99      132  |   -0.10 1665 |   +1.09  681 |  +15.00  496 |  Florida
1068  Kearra Jones              =  +0.99      279  |   -0.22 1777 |   +1.21  601 |   +1.54 1366 |  Howard
1069  Gerda Raulusaityte        =  +0.99      288  |   +0.72  983 |   +0.27 1368 |   +4.45 1125 |  Arizona
1070  Molly Ladwig              =  +0.99      252  |   -0.22 1775 |   +1.21  603 |   +8.55  801 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Amari Worsham             =  +0.99      108  |   -0.24 1791 |   +1.23  596 |   +0.51 1458 |  Liberty
1072  Ramiyah Byrd              =  +0.98      119  |   +0.67 1028 |   +0.32 1321 |  +13.32  560 |  Wake Forest
1073  Olivia Fleming            =  +0.98      329  |   -0.08 1644 |   +1.06  702 |   +1.37 1382 |  Lehigh
1074  Charlotte Tuhy            =  +0.98      181  |   +0.41 1247 |   +0.57 1080 |   -1.95 1685 |  Stanford
1075  Kaylyn Buchanon           =  +0.98      109  |   +0.70 1005 |   +0.28 1355 |   +5.27 1050 |  Western Mich.
1076  Jeriyah Baines            =  +0.97      111  |   +0.36 1288 |   +0.61 1048 |   +3.51 1194 |  East Texas A&M
1077  Brooke Fatupaito          =  +0.97      129  |   -0.53 2051 |   +1.51  440 |   +4.96 1076 |  Montana St.
1078  Carmaya Bowman            =  +0.97      178  |   +0.07 1495 |   +0.90  815 |   -3.27 1812 |  Mercyhurst
1079  J'Niya Weaver             =  +0.97      204  |   +1.03  788 |   -0.06 1709 |   -1.17 1621 |  Jacksonville
1080  Jayda McNabb              =  +0.97      428  |   +0.76  941 |   +0.20 1431 |   +2.66 1273 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Mary Hollensteiner        =  +0.97      214  |   -0.17 1734 |   +1.14  648 |   +3.69 1183 |  Harvard
1082  Alonya Waldon             =  +0.97      213  |   +1.76  456 |   -0.79 2374 |   -1.64 1661 |  North Florida
1083  Ava Leroux                =  +0.96      265  |   +1.05  776 |   -0.09 1737 |   +2.02 1326 |  Robert Morris
1084  Erin Rodgers              =  +0.96      296  |   +0.62 1076 |   +0.34 1294 |   +1.01 1412 |  Fla. Atlantic
1085  Carmen Richardson         =  +0.96      318  |   -0.90 2362 |   +1.86  289 |   +7.02  902 |  ETSU
1086  Anna Foley                =  +0.96      264  |   +0.84  902 |   +0.12 1503 |   +0.76 1431 |  Villanova
1087  Kenley McCarn             =  +0.96      435  |   +0.72  987 |   +0.24 1403 |   -6.55 2097 |  Belmont
1088  Monet Dance               =  +0.96      225  |   +0.28 1349 |   +0.67  997 |   +5.40 1037 |  William & Mary
1089  Nicole Torresani          =  +0.96      437  |   -0.12 1688 |   +1.08  691 |   +6.57  937 |  VCU
1090  Krista Lukasevica         =  +0.96      204  |   -0.41 1939 |   +1.36  518 |   +2.70 1264 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ella Riggs                =  +0.95      255  |   +0.47 1197 |   +0.48 1155 |   -9.28 2286 |  Oakland
1092  Bailey Flavell            =  +0.95      399  |   +1.09  760 |   -0.14 1785 |   -3.58 1843 |  Hawaii
1093  Eleonora Villa            =  +0.95      384  |   -0.32 1871 |   +1.27  576 |   -2.95 1776 |  Washington St.
1094  Ja'Kyah Smith             =  +0.95      320  |   -0.37 1909 |   +1.31  555 |  +17.19  420 |  Tulane
1095  Laine McGurk              =  +0.95      367  |   +0.02 1544 |   +0.92  796 |   +5.36 1039 |  Drexel
1096  Sophia Loden              =  +0.95      328  |   +0.98  815 |   -0.04 1677 |   -3.37 1824 |  Southern Ind.
1097  KaMyra Barber             =  +0.94      243  |   +0.41 1250 |   +0.54 1109 |   +2.46 1282 |  North Texas
1098  Caia Rose                 =  +0.94      225  |   -0.04 1612 |   +0.98  758 |  +16.87  431 |  Wisconsin
1099  Asha Nightingale          =  +0.94      233  |   +0.38 1276 |   +0.57 1088 |   +5.95  989 |  Davidson
1100  Kyra Anderson             =  +0.94      329  |   +0.93  847 |   +0.01 1632 |  +17.22  418 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Kirston Verhulst          =  +0.94      377  |   +0.75  955 |   +0.19 1445 |   -0.20 1534 |  Middle Tenn.
1102  Taya Ellis                =  +0.94      252  |   -0.19 1744 |   +1.13  660 |  +18.41  357 |  Butler
1103  Zachara Perkins           =  +0.93      458  |   +0.69 1016 |   +0.25 1395 |  +15.01  494 |  Rutgers
1104  Sylvie Jackson            =  +0.93      149  |   -0.82 2302 |   +1.74  334 |   +6.86  917 |  Davidson
1105  Emma Leon                 =  +0.92      140  |   +0.70  998 |   +0.22 1422 |   -0.75 1579 |  Liberty
1106  Greta Ramon               =  +0.92      202  |   -0.49 1999 |   +1.41  492 |   +2.68 1267 |  North Ala.
1107  Evie Bruce                =  +0.92      159  |   +0.59 1105 |   +0.34 1298 |  +10.90  643 |  Chattanooga
1108  Zoe Shaw                  =  +0.92      137  |   +0.42 1233 |   +0.49 1138 |  +13.23  562 |  UC Santa Barbara
1109  Chauncey Andersen         =  +0.92      220  |   -0.24 1788 |   +1.15  638 |   +8.66  795 |  UC Santa Barbara
1110  Olivia Schmitt            =  +0.92      122  |   +0.51 1168 |   +0.41 1231 |  +12.86  581 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Kaelyn Hamilton           =  +0.92      380  |   +1.53  544 |   -0.62 2212 |   +5.29 1048 |  Houston
1112  Kendall Perry             =  +0.91      119  |   -0.01 1585 |   +0.92  794 |  +12.09  610 |  Georgetown
1113  Krystal Arnason           =  +0.91      254  |   +0.03 1537 |   +0.88  829 |   +2.53 1279 |  Idaho St.
1114  Sara Lewis                =  +0.91      381  |   +0.99  814 |   -0.08 1730 |   +5.07 1063 |  George Washington
1115  Kaylee Yarbrough          =  +0.91      322  |   +0.68 1018 |   +0.22 1418 |   -5.11 1991 |  Samford
1116  Jailynn Brill             =  +0.91      298  |   +0.24 1380 |   +0.66 1003 |   +2.26 1307 |  East Texas A&M
1117  Delilah Soltys            =  +0.90      342  |   +0.22 1390 |   +0.68  983 |   +9.22  743 |  James Madison
1118  Alli Robertson            =  +0.90      134  |   +0.97  821 |   -0.07 1724 |   +1.46 1371 |  Southern Ind.
1119  Talayah Walker            =  +0.90      469  |   +1.52  549 |   -0.62 2218 |   +2.22 1311 |  Georgia Tech
1120  Vivien Nejašmić           =  +0.90      316  |   -1.17 2549 |   +2.07  230 |   -1.40 1639 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kristen McMillan          =  +0.89      328  |   -0.21 1764 |   +1.10  673 |   +0.84 1425 |  Indiana St.
1122  Akeelah Lafleur           =  +0.89      149  |   -0.32 1874 |   +1.21  600 |   +7.14  893 |  Towson
1123  Savannah Stricker         =  +0.89      147  |   +0.10 1478 |   +0.79  882 |   +0.00 1513 |  New Mexico
1124  Allie Daniels             =  +0.89      258  |   +1.99  367 |   -1.10 2619 |  -12.21 2485 |  Wright St.
1125  Pinja Paananen            =  +0.88      126  |   +0.33 1307 |   +0.55 1100 |   +8.86  771 |  Sacramento St.
1126  Paulina Hernandez         =  +0.88      289  |   +0.41 1246 |   +0.48 1158 |   -0.45 1556 |  Youngstown St.
1127  Mariyah Noel              =  +0.88      246  |   -1.06 2462 |   +1.94  267 |   +4.84 1089 |  Kansas
1128  Mary Carter               =  +0.88      462  |   +1.17  716 |   -0.29 1906 |   +6.31  962 |  Wake Forest
1129  Mya Kone                  =  +0.87      428  |   -0.70 2211 |   +1.57  406 |   +0.67 1440 |  Middle Tenn.
1130  Belle Ratliff             =  +0.87      262  |   +0.10 1477 |   +0.77  901 |   -4.82 1966 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jessica Petrie            =  +0.87      188  |   +0.46 1208 |   +0.41 1230 |  +15.65  468 |  Indiana
1132  Juliana Rodger            =  +0.87      201  |   +1.29  655 |   -0.43 2032 |   -2.98 1778 |  Morehead St.
1133  Payton Muma               =  +0.87      235  |   +1.24  684 |   -0.38 1982 |   -9.25 2283 |  Wyoming
1134  Kaemyn Bekemeier          =  +0.86      423  |   -0.68 2191 |   +1.54  420 |   +5.63 1015 |  Missouri St.
1135  Pien Steenbergen          =  +0.86      215  |   -0.86 2328 |   +1.72  348 |   +7.26  879 |  Texas A&M
1136  Sophia Askew-Goncalves    =  +0.86      115  |   +0.71  996 |   +0.16 1479 |  -10.99 2405 |  Grambling
1137  Carleigh Wenzel           =  +0.86      197  |   -0.08 1643 |   +0.94  783 |  +23.55  231 |  Virginia Tech
1138  Sofia Alonso              =  +0.86      383  |   +2.56  232 |   -1.70 2915 |   +5.93  992 |  California Baptist
1139  Khadee Hession            =  +0.86      327  |   +0.29 1346 |   +0.57 1086 |  +14.91  500 |  Tulane
1140  Lucile Jerome             =  +0.85      487  |   +1.46  582 |   -0.60 2201 |   -0.74 1577 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jovana Jevtovic           =  +0.85      137  |   +0.83  904 |   +0.02 1612 |  +16.61  439 |  California
1142  Awa Fane                  =  +0.85      173  |   -0.60 2122 |   +1.45  463 |   +5.46 1031 |  Stony Brook
1143  Amiyah Buchanan           =  +0.85      231  |   +0.31 1326 |   +0.54 1107 |   -4.05 1885 |  Southern Ind.
1144  Kylie Ray                 =  +0.85      498  |   +0.96  829 |   -0.11 1753 |   +4.46 1123 |  San Diego
1145  Luna Ueda                 =  +0.85      426  |   -0.21 1760 |   +1.06  700 |   +5.64 1010 |  Eastern Ky.
1146  Destiny Bynum-Johnson     =  +0.85      379  |   +0.89  875 |   -0.04 1680 |   -1.55 1650 |  Howard
1147  Stella Sakalas            =  +0.85      116  |   +1.05  781 |   -0.20 1840 |  +18.87  340 |  BYU
1148  Brooke Wilson             =  +0.84      289  |   -0.65 2166 |   +1.50  446 |   +4.83 1090 |  Army West Point
1149  Morgan Maldonado          =  +0.84      344  |   +0.82  912 |   +0.02 1610 |   +7.00  908 |  Boise St.
1150  Madison Naro              =  +0.84      321  |   +0.15 1450 |   +0.70  965 |   +6.72  927 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Elisabeth Aegisdottir     =  +0.84      224  |   +0.65 1045 |   +0.19 1446 |   -3.17 1802 |  Liberty
1152  Kailyn Gilbert            =  +0.84      501  |   +0.09 1484 |   +0.75  922 |   +6.61  933 |  Texas A&M
1153  Kimmie Hicks              =  +0.84      162  |   +0.58 1111 |   +0.26 1371 |  +10.45  669 |  UNCW
1154  Caroline Mullins          =  +0.84      343  |   +0.74  962 |   +0.10 1524 |   -2.70 1752 |  Coastal Carolina
1155  Jamisyn Stinson           =  +0.84      299  |   +1.55  536 |   -0.71 2309 |   -3.71 1854 |  North Florida
1156  Lexi Carlsen              =  +0.83      306  |   +1.31  647 |   -0.48 2097 |   +0.01 1511 |  Drake
1157  Jessica Ajayi             =  +0.83      135  |   +0.82  911 |   +0.01 1633 |   +7.98  837 |  San Diego
1158  Olivia Downs              =  +0.82      307  |   +0.15 1449 |   +0.68  992 |   +3.93 1166 |  South Dakota
1159  Amya Moody                =  +0.82      125  |   +0.52 1163 |   +0.31 1333 |   +0.00 1514 |  CSUN
1160  Bailey Tabeling           =  +0.82      288  |   +0.75  953 |   +0.07 1556 |   -0.96 1597 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jordan Ode                =  +0.82      416  |   +1.24  686 |   -0.42 2026 |   +1.37 1384 |  Georgia Tech
1162  Lizzy Gruber              =  +0.82      348  |   +1.02  792 |   -0.20 1844 |   -4.12 1892 |  Maine
1163  Erin Condron              =  +0.81      348  |   +0.48 1185 |   +0.32 1315 |   +1.89 1333 |  UC San Diego
1164  Aubrie Kierscht           =  +0.81      235  |   -0.22 1776 |   +1.03  725 |   +5.83  997 |  USC Upstate
1165  Sanaa Tripp               =  +0.81      192  |   -0.11 1679 |   +0.92  795 |  +15.29  484 |  St. John's (NY)
1166  Jasmyn Lott               =  +0.81      376  |   +1.39  618 |   -0.58 2184 |   +0.08 1502 |  UNLV
1167  Breauna Ware              =  +0.81      418  |   +0.55 1129 |   +0.25 1383 |   +4.82 1092 |  Wake Forest
1168  Stella Mavuanga           =  +0.80      199  |   +0.39 1265 |   +0.42 1224 |   +2.83 1255 |  Xavier
1169  Sumayah Sugapong          =  +0.80      406  |   +0.69 1015 |   +0.12 1508 |   +4.59 1110 |  Arizona
1170  Dakota Nap                =  +0.80      230  |   -0.67 2180 |   +1.47  455 |   +2.64 1274 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Brilee Price              =  +0.80      198  |   -0.44 1957 |   +1.24  589 |   +4.99 1072 |  Austin Peay
1172  Emilie Bessell            =  +0.80      342  |   +0.64 1061 |   +0.16 1475 |   +5.02 1070 |  Davidson
1173  Jovi Lefotu               =  +0.80      285  |   -0.64 2156 |   +1.44  470 |   -2.93 1773 |  Hawaii
1174  Hodaya Kabada             =  +0.80      147  |   +0.78  932 |   +0.02 1616 |   +0.91 1417 |  CSUN
1175  Piper Engelby             =  +0.80      351  |   -0.29 1845 |   +1.09  683 |   +4.84 1088 |  NJIT
1176  Francie Morris            =  +0.79      310  |   +0.74  960 |   +0.05 1576 |   -4.79 1962 |  Samford
1177  Jayden McBride            =  +0.79      229  |   +1.30  651 |   -0.51 2121 |   -2.60 1735 |  App State
1178  Ashley Singhateh          =  +0.78      478  |   +0.78  930 |   +0.00 1635 |   -2.93 1772 |  Indiana St.
1179  Nila Giraud               =  +0.78      167  |   +0.80  923 |   -0.02 1657 |   +4.26 1145 |  Siena
1180  Yu Han Lin                =  +0.77      360  |   +0.77  940 |   +0.01 1626 |   +2.49 1281 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Macey Fegan               =  +0.77      333  |   +1.09  758 |   -0.32 1926 |   -6.14 2061 |  Akron
1182  Millie Pearson            =  +0.77      134  |   +0.41 1243 |   +0.36 1276 |   -9.64 2307 |  Morehead St.
1183  Shariah Gailes            =  +0.77      264  |   +0.87  882 |   -0.11 1752 |   -1.13 1616 |  Canisius
1184  Mariah Cross              =  +0.76      232  |   +0.56 1124 |   +0.21 1426 |   +2.24 1308 |  Temple
1185  Ayala Oren                =  +0.76      472  |   +0.26 1363 |   +0.51 1132 |   +4.93 1079 |  Duquesne
1186  Camila De Pool            =  +0.76      130  |   +0.28 1351 |   +0.49 1149 |   -2.62 1738 |  Col. of Charleston
1187  Alexis Cortez             =  +0.76      406  |   +1.11  746 |   -0.35 1954 |   +2.44 1287 |  Air Force
1188  My'Asia Young             =  +0.76      249  |   -0.00 1572 |   +0.76  912 |  +10.08  684 |  Western Caro.
1189  Lev Feiman                =  +0.76      269  |   -0.20 1751 |   +0.95  774 |   +4.66 1104 |  UC San Diego
1190  Elise Horne               =  +0.75      133  |   +0.73  976 |   +0.03 1607 |   -6.59 2099 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Hila Karsh                =  +0.75      231  |   +0.85  897 |   -0.09 1739 |   +1.28 1390 |  Xavier
1192  Brooke Nichelson          =  +0.75      199  |   +0.23 1384 |   +0.52 1121 |   +8.23  818 |  Eastern Ky.
1193  Leah Keyes                =  +0.75      129  |   -0.21 1767 |   +0.96  765 |   +6.40  956 |  UNCW
1194  Princess Moody            =  +0.75      417  |   -1.59 2792 |   +2.34  156 |   -4.70 1957 |  Providence
1195  Kyiah Prestridge          =  +0.75      307  |   +1.11  743 |   -0.37 1972 |  +10.74  656 |  Arkansas
1196  Morgan Hawkins            =  +0.74      221  |   +0.32 1317 |   +0.42 1213 |  -12.39 2503 |  Northern Ariz.
1197  Chikae Desdunes           =  +0.74      204  |   -0.01 1582 |   +0.75  917 |  +16.84  433 |  Rutgers
1198  Emily Robinson            =  +0.74      493  |   +1.26  674 |   -0.52 2128 |   +9.31  741 |  Arkansas
1199  Ava Zediker               =  +0.74      484  |   +1.17  715 |   -0.43 2036 |   -0.31 1543 |  Creighton
1200  Amelia Pfeiffer           =  +0.74      166  |   +0.49 1182 |   +0.25 1385 |   +3.26 1217 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jazmyne Jackson           =  +0.73      364  |   +1.56  535 |   -0.83 2406 |   -1.39 1636 |  Louisiana
1202  Terrayah McCoy            =  +0.73      267  |   +1.41  605 |   -0.68 2273 |   -0.09 1520 |  East Texas A&M
1203  Angela Williams           =  +0.73      304  |   +0.42 1238 |   +0.31 1331 |   +4.92 1083 |  UMBC
1204  Cerina Rolle              =  +0.73      449  |   +0.85  896 |   -0.12 1763 |   -2.06 1695 |  FGCU
1205  Yahmani McKayle           =  +0.72      410  |   +0.08 1489 |   +0.64 1024 |   +2.14 1316 |  Massachusetts
1206  Angelina Hodgens          =  +0.72      112  |   -0.39 1923 |   +1.11  669 |   -6.65 2108 |  Sacred Heart
1207  Raina McGowens            =  +0.72      388  |   +0.05 1522 |   +0.67  995 |   +7.43  864 |  Furman
1208  Channah Gannon            =  +0.72      198  |   -0.30 1857 |   +1.02  732 |   -4.51 1941 |  Southern Ind.
1209  Soma Okolo                =  +0.72      147  |   +0.80  927 |   -0.08 1725 |  +20.52  291 |  Miami (FL)
1210  Seleh Harmon              =  +0.72      307  |   +1.13  738 |   -0.41 2014 |   +4.97 1074 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Paula Lopez               =  +0.72      504  |   -0.01 1580 |   +0.72  945 |   -2.27 1715 |  Detroit Mercy
1212  Luisa Vydrova             =  +0.71      330  |   -0.06 1627 |   +0.77  902 |   +5.63 1013 |  Yale
1213  Trinity Rowe              =  +0.71      331  |   +1.44  586 |   -0.73 2323 |   -0.37 1549 |  Western Ky.
1214  Deborah Davenport         =  +0.71      152  |   -1.03 2436 |   +1.74  336 |  +18.38  361 |  Arizona St.
1215  Grace Hintz               =  +0.71      292  |   +1.75  459 |   -1.04 2576 |   +0.96 1416 |  Weber St.
1216  Jania Akins               =  +0.71      138  |   -0.02 1595 |   +0.73  937 |   -2.26 1714 |  Canisius
1217  Vanessa Harris            =  +0.71      428  |   +0.65 1050 |   +0.06 1567 |   +9.59  721 |  Florida
1218  Jaelynn Scott             =  +0.71      109  |   +0.01 1557 |   +0.70  964 |  +18.97  337 |  Tulsa
1219  Felicia Jacobs            =  +0.70      208  |   -1.17 2547 |   +1.86  292 |   +3.89 1167 |  Hofstra
1220  Kamari Sims               =  +0.69      308  |   +1.23  694 |   -0.54 2141 |   +5.04 1067 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Evyn Carrier              =  +0.69      201  |   +1.62  504 |   -0.94 2502 |   +9.96  692 |  UIC
1222  Abigail Casper            =  +0.68      206  |   +0.34 1303 |   +0.34 1288 |   -1.77 1676 |  Holy Cross
1223  Ari Woodard               =  +0.68      333  |   +0.72  986 |   -0.04 1681 |   +1.74 1347 |  Seton Hall
1224  Emma Zuccon               =  +0.68      220  |   +0.66 1036 |   +0.02 1620 |   -4.48 1935 |  UAlbany
1225  Precious Omoshola         =  +0.68      229  |   -0.05 1620 |   +0.72  947 |   +3.26 1218 |  Fordham
1226  Mia James                 =  +0.67      291  |   +0.33 1309 |   +0.35 1287 |   -6.50 2094 |  Col. of Charleston
1227  Jocelyne Grier            =  +0.67      517  |   +0.95  835 |   -0.28 1899 |   +1.19 1403 |  Boston College
1228  Jocelyn Schiller          =  +0.67      323  |   +0.72  990 |   -0.05 1688 |   -0.35 1546 |  North Dakota St.
1229  Doneelah Washington       =  +0.67      339  |   +0.47 1203 |   +0.20 1434 |  +17.88  382 |  Ole Miss
1230  Amanda Muse               =  +0.66      128  |   +0.85  893 |   -0.19 1826 |  +16.09  458 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Lia Anderson              =  +0.66      179  |   -0.21 1759 |   +0.87  837 |   +2.40 1292 |  Ga. Southern
1232  Lizzie Holder             =  +0.66      260  |   +0.48 1188 |   +0.18 1460 |   -5.90 2043 |  Navy
1233  Ava Card                  =  +0.66      262  |   +0.68 1021 |   -0.02 1656 |   +8.37  811 |  Chattanooga
1234  Jaeda Murphy              =  +0.66      349  |   -0.04 1610 |   +0.69  974 |   -2.78 1758 |  Milwaukee
1235  Maren Westin              =  +0.66      126  |   +0.17 1430 |   +0.49 1143 |   +7.76  851 |  Green Bay
1236  Tina Njike                =  +0.65      320  |   +0.00 1564 |   +0.65 1017 |   +5.22 1054 |  Penn
1237  Aleah Snead               =  +0.65      327  |   +0.48 1186 |   +0.17 1468 |   +0.33 1475 |  Saint Joseph's
1238  Believe Tshibangu         =  +0.65      207  |   +0.21 1403 |   +0.44 1200 |   -6.15 2062 |  Eastern Mich.
1239  Cail Jahnke               =  +0.64      114  |   -0.17 1729 |   +0.81  874 |  +15.76  466 |  Colorado
1240  Anaiah Jenkins            =  +0.64      167  |   +0.13 1461 |   +0.52 1126 |   -3.22 1807 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Delaney White             =  +0.64      243  |   -0.86 2334 |   +1.51  442 |   +6.64  931 |  UC Irvine
1242  Bailey Harris             =  +0.64      105  |   +0.63 1071 |   +0.01 1628 |  +22.12  260 |  Florida
1243  Addie Biel                =  +0.63      231  |   +1.03  786 |   -0.40 2004 |   -2.16 1707 |  App State
1244  Francesca Schiro          =  +0.63      363  |   +0.38 1274 |   +0.25 1389 |   +0.20 1490 |  Siena
1245  Zuri Ransom               =  +0.63      273  |   -0.17 1732 |   +0.80  876 |   +0.28 1482 |  Western Mich.
1246  Samira Khalil             =  +0.63      122  |   +1.89  395 |   -1.26 2725 |   +3.28 1215 |  Elon
1247  Rylie Hite                =  +0.63      252  |   +0.68 1019 |   -0.05 1703 |   -1.39 1637 |  East Carolina
1248  Casey Harter              =  +0.62      527  |   +1.90  391 |   -1.28 2734 |   +2.35 1295 |  Northwestern
1249  Mallory Miller            =  +0.62      150  |   +0.75  956 |   -0.13 1775 |  +19.95  310 |  Florida
1250  Liz Freihofer             =  +0.62      477  |   -0.22 1769 |   +0.84  856 |   +5.07 1064 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Marta Forsline            =  +0.62      362  |   +0.71  995 |   -0.09 1736 |   -2.31 1718 |  UC Davis
1252  Olivia Ostoni             =  +0.62      255  |   -0.70 2212 |   +1.32  549 |   -2.06 1696 |  La Salle
1253  Keira Scott               =  +0.61      261  |   -0.28 1833 |   +0.89  822 |  +10.76  654 |  Syracuse
1254  Sydney Mobley             =  +0.61      214  |   +0.19 1414 |   +0.42 1223 |  +18.47  355 |  Ohio St.
1255  Deja Evans                =  +0.61      323  |   +0.43 1226 |   +0.18 1459 |   -0.16 1529 |  Saint Joseph's
1256  Daisia Mitchell           =  +0.60      289  |   -1.53 2763 |   +2.14  205 |   -2.61 1736 |  App State
1257  Ivona Djikanovic          =  +0.60      356  |   +0.70 1004 |   -0.10 1742 |   +3.71 1182 |  St. Bonaventure
1258  Larissa Hubbard           =  +0.60      149  |   -1.25 2608 |   +1.86  296 |   +4.59 1111 |  Lamar University
1259  Kiera Healy               =  +0.60      124  |   -0.73 2235 |   +1.33  539 |  +11.74  621 |  Eastern Ky.
1260  Emmie Streams-Stevens     =  +0.60      287  |   +0.97  822 |   -0.37 1974 |   -7.37 2169 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Carletta Bennett          =  +0.60      372  |   +0.89  870 |   -0.29 1910 |   -0.89 1595 |  Binghamton
1262  Olivia Moore              =  +0.60      268  |   +1.29  656 |   -0.69 2286 |   -9.73 2312 |  Northern Ariz.
1263  Amaya Williams            =  +0.60      166  |   +0.18 1426 |   +0.42 1216 |  +18.15  371 |  Arizona St.
1264  Tatum Woodson             =  +0.60      286  |   -0.39 1925 |   +0.99  750 |   -7.08 2141 |  Belmont
1265  Taja Bennett              =  +0.60      166  |   +0.83  905 |   -0.24 1868 |   +2.55 1278 |  SFA
1266  Alana Rouser              =  +0.60      196  |   +0.41 1244 |   +0.19 1444 |   +1.18 1404 |  Charlotte
1267  Charish Thompson          =  +0.60      260  |   -0.72 2229 |   +1.32  552 |   +1.39 1380 |  Charlotte
1268  Abbie Boutilier           =  +0.59      288  |   -1.33 2638 |   +1.92  277 |  -11.52 2450 |  Eastern Ill.
1269  Nia Scott                 =  +0.59      369  |   -0.58 2107 |   +1.17  628 |   +6.51  945 |  Bryant
1270  Jorey Buwalda             =  +0.59      188  |   +0.28 1348 |   +0.31 1334 |   +5.33 1041 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Avory DeCoite             =  +0.59      139  |   -0.40 1935 |   +0.99  746 |   -2.00 1689 |  Montana
1272  Miyah Verse               =  +0.59      407  |   +0.57 1116 |   +0.02 1614 |   +4.82 1091 |  Texas A&M
1273  Jasmine Timmerson         =  +0.59      201  |   -0.04 1611 |   +0.62 1043 |   +4.46 1124 |  Davidson
1274  Ajong Lual                =  +0.58      111  |   +0.26 1364 |   +0.33 1309 |   +7.19  889 |  Sacramento St.
1275  Kennedy Holman            =  +0.58      160  |   -0.74 2244 |   +1.32  545 |   +7.35  874 |  Oregon
1276  Jada Gay                  =  +0.58      256  |   -0.18 1742 |   +0.77  905 |   +7.35  873 |  Southern Miss.
1277  Layla Hays                =  +0.58      112  |   -0.56 2080 |   +1.14  650 |  +21.08  281 |  Iowa
1278  Reagan Wilson             =  +0.58      185  |   +0.79  928 |   -0.21 1851 |   +3.64 1187 |  Toledo
1279  Mia Kalich                =  +0.58      295  |   +0.28 1353 |   +0.30 1340 |   -0.53 1559 |  Youngstown St.
1280  Maya Layton               =  +0.57      285  |   -1.21 2577 |   +1.78  318 |  -14.17 2582 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Olivia Olson              =  +0.57      436  |   -0.05 1625 |   +0.62 1039 |   +4.25 1146 |  Marshall
1282  Hadley Thul               =  +0.57      323  |   +1.23  693 |   -0.66 2254 |   -1.73 1670 |  South Dakota St.
1283  Emerie Bohanon            =  +0.57      160  |   +0.76  942 |   -0.19 1835 |   +4.43 1130 |  Central Ark.
1284  Sienna Papanastasiou-Thom =  +0.57      320  |   +1.63  502 |   -1.06 2597 |   +3.63 1188 |  Vermont
1285  Whitney Hart              =  +0.57      275  |   +0.53 1141 |   +0.03 1596 |   +5.80 1000 |  Southern Miss.
1286  Karolina Padilla          =  +0.56      227  |   -0.71 2220 |   +1.27  572 |   -5.41 2012 |  Denver
1287  Yakiya Milton             =  +0.56      134  |   +0.47 1200 |   +0.09 1536 |  +13.64  551 |  Clemson
1288  Kylee Hunt                =  +0.56      409  |   -0.48 1993 |   +1.04  721 |   -7.43 2176 |  ULM
1289  Asani Ceaser              =  +0.56      219  |   +0.58 1106 |   -0.03 1659 |   +2.05 1323 |  Harvard
1290  Avery Sussex              =  +0.55      410  |   +0.50 1172 |   +0.05 1575 |   -2.02 1691 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Aolani Woldai             =  +0.55      306  |   -1.07 2474 |   +1.62  387 |   +2.11 1319 |  UTEP
1292  Madison Howard            =  +0.55      252  |   +0.94  842 |   -0.39 1998 |   +5.52 1023 |  Syracuse
1293  Ivy Brown                 =  +0.55      309  |   -0.12 1689 |   +0.67  999 |  +10.90  644 |  Fresno St.
1294  Alli Zajac                =  +0.54      186  |   +1.55  539 |   -1.01 2540 |   -7.08 2143 |  Eastern Mich.
1295  Aicha Bah                 =  +0.54      290  |   +0.38 1269 |   +0.16 1478 |   -3.09 1791 |  Washington St.
1296  Mauriana Hashemian-Orr    =  +0.54      116  |   -0.33 1880 |   +0.88  833 |   +9.20  745 |  UC Santa Barbara
1297  Danika Galea              =  +0.54      106  |   +0.07 1504 |   +0.47 1164 |   -3.14 1796 |  Utah St.
1298  Emma Rogers               =  +0.54      107  |   +0.64 1058 |   -0.10 1749 |  +16.01  460 |  Fairfield
1299  Bailey Barnhard           =  +0.54      370  |   +0.36 1289 |   +0.18 1458 |   +3.73 1178 |  San Diego St.
1300  Janessa Kelley            =  +0.53      179  |   -0.15 1713 |   +0.68  990 |  -14.03 2573 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Eleecia Carter            =  +0.53      291  |   +1.03  787 |   -0.50 2113 |   +4.96 1075 |  UAB
1302  Cambree Blackham          =  +0.53      358  |   -0.38 1918 |   +0.91  811 |   +0.29 1480 |  Utah Valley
1303  Aroa Mangas               =  +0.53      158  |   -0.14 1711 |   +0.67  996 |   -6.61 2101 |  South Alabama
1304  Jaidyn Harper             =  +0.53      149  |   +0.18 1420 |   +0.34 1289 |   +7.61  855 |  ETSU
1305  Claudia Acin              =  +0.53      165  |   +2.01  363 |   -1.49 2842 |   -3.16 1798 |  Liberty
1306  Teagan Erickson           =  +0.53      158  |   +0.48 1190 |   +0.05 1582 |   +2.04 1324 |  Montana St.
1307  Indiah Hutchinson         =  +0.53      121  |   +0.40 1256 |   +0.12 1500 |   +0.73 1433 |  Howard
1308  Jing Xuan Zheng           =  +0.52      428  |   -0.65 2160 |   +1.17  631 |  -10.71 2387 |  Tennessee St.
1309  Macie Taylor              =  +0.52      429  |   +0.89  876 |   -0.37 1971 |   -0.85 1591 |  Cleveland St.
1310  Naomi Benson              =  +0.52      160  |   +0.17 1429 |   +0.35 1280 |   +7.99  836 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Blayke Brackens           =  +0.52      202  |   -0.66 2178 |   +1.18  623 |   +3.02 1238 |  East Texas A&M
1312  Ofir Parpara              =  +0.51      121  |   +0.24 1383 |   +0.27 1363 |   -2.25 1712 |  Akron
1313  Amit Arieli               =  +0.51      201  |   +0.88  879 |   -0.38 1978 |   -7.96 2211 |  Campbell
1314  Ilse de Vries             =  +0.51      198  |   +0.18 1423 |   +0.33 1311 |   -4.17 1900 |  Stanford
1315  Maja Uranker              =  +0.50      126  |   +0.30 1342 |   +0.21 1428 |  +22.58  249 |  Miami (FL)
1316  NaTallia Urlacher         =  +0.50      250  |   -0.29 1851 |   +0.79  881 |   -9.60 2306 |  Saint Mary's (CA)
1317  Dorja Zaja                =  +0.50      145  |   -0.26 1818 |   +0.76  909 |  +12.32  601 |  Wisconsin
1318  Osadebamwen Igbinedion Om =  +0.50      293  |   -0.80 2292 |   +1.30  561 |   -5.77 2034 |  Valparaiso
1319  Ella Ryan                 =  +0.49      149  |   -0.45 1972 |   +0.94  781 |  +18.97  336 |  Arizona St.
1320  Nevaeh Jones              =  +0.49      114  |   -0.19 1749 |   +0.68  986 |   +5.84  995 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Aurelie Vanderstraeten    =  +0.49      259  |   -0.29 1841 |   +0.77  900 |   -0.99 1600 |  Bowling Green
1322  Naomy Zonzon-Huyghe       =  +0.49      208  |   -1.23 2596 |   +1.72  345 |   +5.51 1026 |  UC Santa Barbara
1323  Quinn Eubank              =  +0.49      407  |   -0.11 1672 |   +0.59 1067 |   -6.63 2104 |  Belmont
1324  Georgia Simonsen          =  +0.48      306  |   -0.57 2090 |   +1.05  711 |   -3.31 1818 |  Radford
1325  Madisyn Jordan            =  +0.48      194  |   -0.66 2179 |   +1.15  643 |   +6.36  960 |  Wake Forest
1326  Alisha Murray             =  +0.48      206  |   -0.85 2325 |   +1.33  538 |  -13.80 2563 |  Alabama A&M
1327  Kamryn Doty               =  +0.48      311  |   -0.33 1879 |   +0.81  873 |   +2.67 1269 |  Elon
1328  Ashley Chea               =  +0.48      383  |   +1.76  454 |   -1.28 2736 |   +4.50 1120 |  Princeton
1329  Claire Fraser             =  +0.48      360  |   +0.91  861 |   -0.44 2046 |   +1.68 1354 |  Seattle U
1330  Makena Christian          =  +0.48      181  |   +0.60 1096 |   -0.12 1767 |  +22.06  261 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Mia Galbraith             =  +0.47      287  |   +0.82  910 |   -0.35 1955 |   -1.38 1635 |  Northern Colo.
1332  Madison Roman             =  +0.47      387  |   +0.25 1371 |   +0.22 1417 |   +0.07 1504 |  UAlbany
1333  Mikayla Werner            =  +0.47      313  |   -1.04 2446 |   +1.51  441 |   -0.87 1593 |  St. Thomas (MN)
1334  Keiara Gregory            =  +0.47      112  |   -0.68 2192 |   +1.14  644 |   +3.78 1176 |  Bethune-Cookman
1335  Kya Smith                 =  +0.47      327  |   -0.13 1696 |   +0.60 1065 |   +3.72 1180 |  Army West Point
1336  Milana Nenadic            =  +0.47      108  |   +0.98  818 |   -0.51 2122 |   +0.72 1436 |  Seattle U
1337  Nohealani Stores          =  +0.47      129  |   -1.00 2416 |   +1.46  459 |   +9.73  712 |  UC Irvine
1338  Alyvia McCorkle           =  +0.46      310  |   +0.70 1009 |   -0.23 1862 |   +3.87 1170 |  Houston
1339  Ritorya Tamilo            =  +0.46      338  |   -0.29 1839 |   +0.75  921 |   -4.59 1948 |  Hawaii
1340  Lyriq Mastin              =  +0.46      231  |   -0.09 1657 |   +0.55 1097 |   +0.16 1497 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Alden Yergey              =  +0.46      204  |   +0.86  888 |   -0.41 2011 |   +7.34  875 |  UMBC
1342  CJ Latta                  =  +0.45      254  |   +1.61  511 |   -1.16 2667 |   +3.94 1165 |  Boise St.
1343  Jaidyn Gunter             =  +0.45      161  |   -0.60 2124 |   +1.05  710 |   +7.01  905 |  Cincinnati
1344  Eva Levingston            =  +0.45      243  |   +0.48 1184 |   -0.03 1670 |   -1.81 1679 |  Robert Morris
1345  Aliya McIver              =  +0.45      356  |   -0.20 1750 |   +0.64 1020 |   +3.78 1175 |  Rider
1346  Destiny Whitaker          =  +0.44      137  |   +0.70 1003 |   -0.26 1887 |   +1.73 1349 |  UIW
1347  Martina Boba              =  +0.44      307  |   -0.32 1873 |   +0.76  913 |   +6.22  971 |  Bryant
1348  Alexica Murphy            =  +0.43      265  |   +1.07  767 |   -0.64 2236 |   -3.52 1841 |  South Carolina St.
1349  Chloe Oliver              =  +0.43      331  |   +1.76  455 |   -1.33 2762 |   -1.25 1626 |  Cleveland St.
1350  Shorna Preston            =  +0.43      115  |   -1.18 2554 |   +1.61  391 |   +5.98  985 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Sammie Wagner             =  +0.42      298  |   +1.25  683 |   -0.82 2394 |   +3.11 1234 |  San Diego
1352  Lauren Bailey             =  +0.42      174  |   -1.24 2603 |   +1.67  368 |  +10.54  663 |  Furman
1353  Elizabeth Gentry          =  +0.42      317  |   -1.43 2698 |   +1.85  298 |   +1.45 1373 |  Utah Valley
1354  Caroline Dotsey           =  +0.42      311  |   +0.00 1562 |   +0.42 1220 |   +1.73 1348 |  Massachusetts
1355  Jayci Rath                =  +0.42      215  |   -0.27 1827 |   +0.69  976 |   +0.77 1429 |  St. Thomas (MN)
1356  Aubrey Hishaw             =  +0.42      219  |   -0.81 2296 |   +1.23  591 |   -7.06 2140 |  Oral Roberts
1357  E'Zaria Adams             =  +0.42      235  |   +1.91  388 |   -1.49 2843 |   -3.94 1879 |  IU Indy
1358  Brooklyn Hall             =  +0.42      297  |   +0.46 1205 |   -0.05 1689 |   +3.76 1177 |  Marquette
1359  Tierney Kelsey            =  +0.42      353  |   +1.20  708 |   -0.78 2362 |   +4.38 1135 |  Memphis
1360  Addy Horsley              =  +0.41      199  |   +0.49 1180 |   -0.08 1727 |   -4.26 1908 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Jordan Barnes             =  +0.41      113  |   +0.31 1328 |   +0.10 1520 |   +4.65 1107 |  Rider
1362  Alannah Nerocker          =  +0.41      280  |   -1.94 2967 |   +2.35  155 |   -3.72 1855 |  Bethune-Cookman
1363  Amaya Redd                =  +0.41      253  |   -0.95 2388 |   +1.36  519 |   +0.59 1448 |  Tennessee Tech
1364  Jacklynn Hosier           =  +0.41      374  |   +1.25  682 |   -0.84 2418 |   +3.96 1164 |  Vermont
1365  Melicia Nelson            =  +0.41      206  |   -0.18 1736 |   +0.58 1073 |   -1.82 1681 |  Southern Utah
1366  Mikaia Litza              =  +0.40      548  |   +1.64  494 |   -1.24 2716 |   +3.12 1230 |  DePaul
1367  Kameryn Dorsey            =  +0.40      273  |   -0.47 1985 |   +0.87  834 |   -0.03 1516 |  Binghamton
1368  Nora Ezike                =  +0.40      384  |   +0.63 1072 |   -0.23 1861 |   -6.83 2120 |  Stanford
1369  Maayan Cohen              =  +0.40      285  |   +0.82  914 |   -0.42 2020 |   +3.36 1202 |  Middle Tenn.
1370  Sam Wills                 =  +0.40      131  |   +0.40 1254 |   -0.00 1641 |   -3.66 1852 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Chaney Spencer            =  +0.40      233  |   +0.30 1340 |   +0.10 1526 |  +10.01  690 |  Texas A&M
1372  Maliyah Meeks             =  +0.39      172  |   +0.46 1209 |   -0.07 1716 |   -4.33 1921 |  Troy
1373  Ada Anamekwe              =  +0.39      233  |   -0.53 2043 |   +0.92  802 |   +0.54 1456 |  Mercer
1374  Ma'Riya Vincent           =  +0.39      369  |   -0.03 1609 |   +0.43 1212 |   -1.14 1617 |  Wichita St.
1375  Jacei Denley              =  +0.39      340  |   -0.39 1927 |   +0.78  890 |   -0.97 1598 |  Lamar University
1376  Rezia Castillo            =  +0.39      339  |   -0.57 2087 |   +0.95  773 |   +0.56 1453 |  East Texas A&M
1377  Olivia Rodrigues          =  +0.39      294  |   +0.14 1452 |   +0.24 1398 |   -4.73 1960 |  Providence
1378  Filippa Tilliander        =  +0.39      167  |   -1.42 2692 |   +1.80  309 |   +4.92 1082 |  Oregon
1379  Brianna Mead              =  +0.38      327  |   +0.99  812 |   -0.61 2205 |   -5.03 1983 |  North Florida
1380  Bella Hasan               =  +0.38      208  |   +0.44 1224 |   -0.05 1701 |   -1.23 1625 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Desireck Nieves           =  +0.38      403  |   -0.31 1869 |   +0.69  975 |  -11.58 2454 |  Stetson
1382  Marina Radocaj            =  +0.38      206  |   -0.70 2207 |   +1.07  694 |   -2.02 1692 |  Pacific
1383  Cheyanne Kemp             =  +0.38      256  |   +0.63 1074 |   -0.25 1877 |   +1.32 1386 |  Central Ark.
1384  Isabella Casey            =  +0.38      256  |   +1.61  512 |   -1.23 2712 |   +2.50 1280 |  Bucknell
1385  Diann Jackson             =  +0.38      216  |   +0.56 1123 |   -0.18 1821 |   -4.66 1955 |  Buffalo
1386  Drew Jordon               =  +0.37      186  |   -1.21 2575 |   +1.58  405 |   -2.69 1751 |  New Mexico
1387  Caitlin Frost             =  +0.37      252  |   +0.56 1121 |   -0.19 1830 |   +2.85 1252 |  Stony Brook
1388  Laterria Green            =  +0.37      107  |   -0.10 1662 |   +0.47 1168 |   -0.75 1580 |  Longwood
1389  Nyla McFadden             =  +0.37      226  |   +0.02 1548 |   +0.35 1283 |   +7.87  845 |  UCF
1390  Savannah Scott            =  +0.37      142  |   +0.48 1195 |   -0.11 1755 |   +6.14  978 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  TeSani Green              =  +0.36      138  |   +0.45 1214 |   -0.08 1732 |   +0.47 1464 |  Lamar University
1392  Ava Sawi                  =  +0.36      203  |   -0.52 2029 |   +0.88  828 |   +8.23  819 |  Furman
1393  Tannika Leger-Walker      =  +0.36      112  |   +0.07 1499 |   +0.29 1346 |  -11.15 2420 |  Omaha
1394  Chloe Emanga              =  +0.36      105  |   -1.03 2445 |   +1.40  501 |  +10.52  666 |  FIU
1395  Jayla McClinton           =  +0.36      254  |   +1.37  630 |   -1.01 2548 |   -1.73 1669 |  SIUE
1396  Rubi Gray                 =  +0.36      337  |   -0.61 2129 |   +0.96  766 |  +10.38  671 |  Fresno St.
1397  Emma Zuniga               =  +0.36      301  |   +1.11  742 |   -0.76 2347 |  -15.04 2627 |  Portland St.
1398  Peris Smith               =  +0.36      182  |   -0.01 1576 |   +0.36 1273 |   -8.48 2241 |  Campbell
1399  Maria Burliga             =  +0.35      317  |   -0.07 1635 |   +0.43 1211 |   +6.50  946 |  San Francisco
1400  Makayla Jackson           =  +0.35      459  |   -0.56 2078 |   +0.91  807 |   -3.35 1822 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Josie Gilvin              =  +0.35      263  |   +0.15 1447 |   +0.21 1430 |   -1.58 1652 |  Western Ky.
1402  Mary-Kate Tshibuabua      =  +0.35      313  |   +0.99  813 |   -0.64 2232 |   +4.35 1138 |  George Mason
1403  Marisa Chapman            =  +0.35      292  |   -1.09 2495 |   +1.44  468 |   +4.17 1151 |  Yale
1404  Zynaye Henry              =  +0.35      124  |   -0.40 1933 |   +0.76  916 |   -2.85 1765 |  La Salle
1405  Anna Kunzwiler            =  +0.35      244  |   -0.20 1755 |   +0.55 1102 |   -0.12 1524 |  Bucknell
1406  Ramiah Augurson           =  +0.35      276  |   -1.04 2450 |   +1.39  502 |   +6.90  915 |  Southern Miss.
1407  Gabby Reynolds            =  +0.35      391  |   +1.02  791 |   -0.67 2265 |   +3.99 1163 |  George Washington
1408  Charia Smith              =  +0.34      447  |   +1.40  614 |   -1.05 2586 |   -0.80 1585 |  Bradley
1409  Emmah McAmis              =  +0.34      344  |   +0.76  944 |   -0.42 2021 |   +5.22 1055 |  ETSU
1410  Frances Ulysse            =  +0.34      252  |   +1.02  793 |   -0.68 2274 |   -0.61 1564 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Eve Alexander             =  +0.34      200  |   -0.45 1973 |   +0.79  883 |   -1.42 1640 |  FGCU
1412  Emma Lizotte              =  +0.34      126  |   -0.41 1942 |   +0.75  926 |   -0.76 1582 |  Holy Cross
1413  Gabriela Escorial Ferrero =  +0.33      202  |   +0.64 1063 |   -0.30 1917 |   +1.75 1346 |  Seattle U
1414  Olivia Kulyk              =  +0.33      239  |   -0.62 2138 |   +0.95  772 |   +5.05 1065 |  Fordham
1415  Aniyah Riddell            =  +0.33      151  |   +0.82  913 |   -0.49 2099 |  +10.36  673 |  Idaho
1416  Vienna Murray             =  +0.32      111  |   +0.48 1187 |   -0.16 1805 |  +23.58  229 |  Oklahoma
1417  Zeryhia Aokuso            =  +0.32      278  |   +0.70 1001 |   -0.38 1981 |   +1.26 1391 |  Gonzaga
1418  Emmy Stout                =  +0.32      283  |   -0.36 1906 |   +0.68  989 |   -4.66 1953 |  Liberty
1419  Cora Horvath              =  +0.32      315  |   +0.03 1534 |   +0.29 1347 |   +0.84 1426 |  East Texas A&M
1420  Torin Rogers              =  +0.32      313  |   -0.44 1961 |   +0.76  911 |   -5.11 1992 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Madison Lepley            =  +0.32      152  |   -0.72 2226 |   +1.04  722 |   -1.15 1620 |  Purdue Fort Wayne
1422  Isabella Wesley           =  +0.32      323  |   +0.32 1318 |   +0.00 1636 |   -1.81 1680 |  Brown
1423  Maeva GAUFFRENET          =  +0.32      203  |   +0.35 1294 |   -0.03 1665 |   +1.11 1411 |  Idaho St.
1424  Maren Schmotzer           =  +0.32      206  |   -0.80 2287 |   +1.12  667 |   -7.02 2136 |  UNI
1425  Brynn Lusby               =  +0.31      169  |   -0.17 1730 |   +0.48 1153 |   +1.00 1413 |  North Ala.
1426  Izzy Pugh                 =  +0.31      266  |   +1.03  790 |   -0.72 2313 |   -3.33 1819 |  Milwaukee
1427  Amy Kurkowski             =  +0.31      329  |   -0.31 1868 |   +0.62 1044 |   +0.06 1505 |  North Ala.
1428  Kennedy Younkin           =  +0.31      253  |   -1.41 2687 |   +1.72  347 |  -14.15 2581 |  Northern Ky.
1429  Shy Hawkins               =  +0.31      123  |   -0.59 2115 |   +0.90  816 |  +13.02  571 |  Syracuse
1430  Ariadna Termis            =  +0.31      311  |   +0.39 1264 |   -0.08 1729 |   +0.24 1487 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Shelby Bowman             =  +0.31      212  |   +0.08 1490 |   +0.22 1416 |   -5.60 2025 |  Western Ill.
1432  Gabby Wilke               =  +0.30      261  |   +0.00 1563 |   +0.30 1338 |   -6.25 2073 |  Loyola Chicago
1433  Kaylah Thornton           =  +0.30      205  |   -0.30 1856 |   +0.60 1063 |   -9.66 2309 |  Akron
1434  Ada Toribio               =  +0.30      447  |   +0.12 1467 |   +0.18 1454 |   +6.13  979 |  VCU
1435  Neso Anisiobi             =  +0.30      289  |   +0.43 1230 |   -0.13 1777 |  -12.35 2495 |  Little Rock
1436  Channing Williams         =  +0.30      229  |   -0.48 1994 |   +0.78  895 |  -18.12 2771 |  Delaware St.
1437  PATIENCE JOHN             =  +0.29      147  |   -0.25 1802 |   +0.54 1106 |  -14.10 2578 |  UMES
1438  Kate Wernli               =  +0.29      259  |   +0.42 1234 |   -0.13 1779 |   -2.54 1729 |  New Mexico
1439  Ines Zounia               =  +0.29      122  |   +0.58 1107 |   -0.29 1905 |   +3.26 1219 |  Grand Canyon
1440  Ari Mercado               =  +0.28      135  |   -0.55 2061 |   +0.83  861 |   +3.11 1233 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Grace Mbugua              =  +0.28      149  |   -0.05 1624 |   +0.34 1299 |  +22.19  255 |  Louisville
1442  Rebecca Osei-Owusu        =  +0.28      316  |   +0.27 1356 |   +0.01 1629 |   -7.13 2146 |  FDU
1443  Jordyn DeVaughn           =  +0.28      336  |   +0.60 1097 |   -0.32 1928 |   +2.66 1270 |  Air Force
1444  Khloe Ford                =  +0.28      372  |   +1.18  712 |   -0.91 2472 |   +5.37 1038 |  Missouri
1445  Caitlyn Jones             =  +0.28      544  |   +1.09  753 |   -0.82 2389 |   +5.49 1027 |  UCF
1446  JaKayla Thompson          =  +0.28      247  |   -1.62 2810 |   +1.89  283 |   -5.04 1985 |  Liberty
1447  Sienna Dauer              =  +0.28      220  |   -0.56 2073 |   +0.83  862 |   +8.84  774 |  UNCW
1448  Nuria Mucongo             =  +0.27      214  |   -0.27 1825 |   +0.55 1104 |   -9.16 2276 |  ULM
1449  Brooke Suttle             =  +0.27      368  |   +0.65 1051 |   -0.38 1983 |   +5.00 1071 |  Penn
1450  Carmen Morales Romero     =  +0.26      280  |   +0.66 1041 |   -0.39 1996 |   +6.93  913 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Ni'Kiah Chesterfield      =  +0.26      286  |   +1.29  663 |   -1.03 2568 |   +4.91 1084 |  Marshall
1452  Sienna Wolfe              =  +0.26      179  |   +0.68 1022 |   -0.42 2027 |   -5.14 1995 |  Wofford
1453  Hanna Medina Kajevic      =  +0.25      217  |   -2.26 3081 |   +2.51  128 |   +0.62 1446 |  Cleveland St.
1454  Angel Jones               =  +0.25      313  |   -1.05 2459 |   +1.31  557 |   +1.62 1359 |  Hofstra
1455  Kate Holmquist            =  +0.25      145  |   -1.07 2479 |   +1.33  544 |   -5.16 1999 |  Montana
1456  Mia Moore                 =  +0.25      260  |   -1.08 2490 |   +1.33  541 |   -3.19 1804 |  Queens (NC)
1457  Gabby Mundy               =  +0.25      180  |   +0.37 1278 |   -0.12 1771 |   -0.67 1570 |  Wofford
1458  Viki Matulevicius         =  +0.25      164  |   -0.01 1586 |   +0.26 1379 |   +0.64 1442 |  Towson
1459  Isabella Miljkovic        =  +0.24      114  |   +0.39 1262 |   -0.15 1801 |   +0.77 1430 |  Western Mich.
1460  Kamille Brown             =  +0.24      269  |   +0.93  848 |   -0.69 2285 |   -1.64 1660 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Eva Wilkerson             =  +0.24      260  |   -0.42 1947 |   +0.66 1009 |   -0.39 1552 |  Towson
1462  Sadie Sin                 =  +0.24      337  |   +1.77  453 |   -1.53 2858 |   +3.80 1174 |  UC San Diego
1463  Miriam Diala              =  +0.24      128  |   +1.06  770 |   -0.83 2398 |   +1.87 1335 |  Toledo
1464  Ruke Ogbevire             =  +0.23      119  |   +0.26 1361 |   -0.03 1664 |   -1.49 1644 |  Sam Houston
1465  Zoe Stewart               =  +0.22      501  |   +0.81  919 |   -0.58 2182 |   -2.04 1693 |  Howard
1466  Rayna Williams            =  +0.22      256  |   -1.51 2750 |   +1.73  340 |  -11.39 2439 |  A&M-Corpus Christi
1467  Marta Guilera             =  +0.22      278  |   -0.21 1766 |   +0.43 1209 |   -2.98 1780 |  Winthrop
1468  Aisha Dabo                =  +0.22      175  |   -0.01 1587 |   +0.23 1414 |   +4.01 1162 |  Drexel
1469  Claudia Fiel              =  +0.21      323  |   -0.27 1821 |   +0.48 1152 |   +5.79 1001 |  Iona
1470  Aryelle Stevens           =  +0.21      215  |   +0.64 1057 |   -0.43 2035 |  -11.48 2446 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Karsyn Norman             =  +0.21      453  |   +0.64 1060 |   -0.43 2033 |   -5.69 2031 |  Ball St.
1472  Isaline Alexander         =  +0.21      160  |   +0.66 1038 |   -0.45 2057 |  +17.26  417 |  Michigan St.
1473  Caitie Gingras            =  +0.21      152  |   -0.15 1717 |   +0.36 1275 |   +4.75 1098 |  Eastern Wash.
1474  Diamond Watters           =  +0.21      172  |   +0.96  830 |   -0.75 2340 |   +0.84 1427 |  Towson
1475  Kaitlin Cassidy           =  +0.21      205  |   -0.26 1812 |   +0.46 1172 |   -3.28 1813 |  SIUE
1476  Taylah Murtagh            =  +0.21      286  |   -0.71 2224 |   +0.92  801 |   -3.86 1874 |  Manhattan
1477  Mia Hammonds              =  +0.20      330  |   -0.89 2352 |   +1.10  680 |   -2.74 1755 |  UTSA
1478  Morgan Sieper             =  +0.20      350  |   +0.19 1416 |   +0.01 1621 |   -3.54 1842 |  Tennessee Tech
1479  Kejia Ran                 =  +0.20      279  |   +1.23  692 |   -1.04 2575 |   -0.54 1561 |  Xavier
1480  Spela Brecelj             =  +0.19      329  |   -0.00 1574 |   +0.20 1439 |   +5.24 1052 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Gracyn Lovette            =  +0.19      400  |   -0.19 1748 |   +0.39 1248 |   -1.06 1605 |  Lehigh
1482  Isobel Bunyan             =  +0.19      149  |   -1.07 2482 |   +1.27  574 |   +2.08 1320 |  Montana St.
1483  Syriah Daniels            =  +0.19      105  |   -0.28 1835 |   +0.47 1161 |   +9.10  753 |  Auburn
1484  Julia Leach               =  +0.19      269  |   -1.23 2592 |   +1.43  478 |   +1.39 1379 |  Air Force
1485  Chloe Mann                =  +0.19      328  |   +0.15 1443 |   +0.04 1589 |   +2.92 1245 |  Grand Canyon
1486  Kenna Garza               =  +0.19      115  |   +0.64 1066 |   -0.45 2051 |   +8.02  832 |  Boise St.
1487  Britiya Curtis            =  +0.19      333  |   -0.42 1949 |   +0.61 1054 |   -0.43 1555 |  Nicholls
1488  Madison Huhn              =  +0.19      118  |   +0.59 1104 |   -0.40 2003 |  -12.43 2506 |  UTRGV
1489  Erica Carr                =  +0.19      288  |   +0.22 1387 |   -0.04 1674 |  -10.67 2385 |  Northwestern St.
1490  Mar'Cyah Willis           =  +0.18      136  |   +0.16 1435 |   +0.02 1619 |   -4.26 1909 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Olivia Medford            =  +0.18      288  |   -0.08 1645 |   +0.26 1380 |   -3.62 1845 |  Tarleton St.
1492  KLEIGHONNA.GRABLE         =  +0.18      132  |   -1.24 2604 |   +1.42  483 |   -6.99 2134 |  South Carolina St.
1493  Anisa Akinola             =  +0.18      273  |   -1.81 2913 |   +1.98  254 |   -1.76 1673 |  Queens (NC)
1494  Alexis Eberz              =  +0.17      244  |   +1.01  800 |   -0.84 2411 |   -0.17 1532 |  Villanova
1495  Dominique Nesland         =  +0.17      282  |   +1.51  552 |   -1.34 2767 |   -6.68 2111 |  Montana
1496  J'Adore Young             =  +0.17      404  |   +0.65 1047 |   -0.49 2098 |   -6.19 2067 |  Providence
1497  Mary Gibbons              =  +0.16      340  |   -0.07 1633 |   +0.23 1410 |   -7.11 2145 |  Navy
1498  Anjanae Richardson        =  +0.16      337  |   +0.74  965 |   -0.58 2176 |   +2.99 1244 |  Memphis
1499  Naya Ojukwu               =  +0.16      173  |   +0.20 1407 |   -0.04 1684 |   +9.19  747 |  California
1500  Fatima Ibrahim            =  +0.16      157  |   +0.77  936 |   -0.61 2208 |   +8.28  817 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Paula Tirado              =  +0.16      116  |   -0.34 1887 |   +0.50 1134 |   +6.30  963 |  San Francisco
1502  Peyton White              =  +0.15      141  |   -0.46 1978 |   +0.61 1049 |   +0.97 1415 |  Towson
1503  Whitney Stafford          =  +0.15      376  |   +0.25 1373 |   -0.10 1744 |  -14.58 2602 |  Kent St.
1504  Milee Smith               =  +0.15      252  |   +0.22 1392 |   -0.07 1717 |   +8.82  778 |  Dayton
1505  Mia Bergstrom             =  +0.15      423  |   +0.30 1341 |   -0.15 1798 |   +0.29 1479 |  Saint Louis
1506  N'na Konate               =  +0.15      175  |   +0.05 1523 |   +0.10 1519 |   +4.70 1101 |  George Washington
1507  Ciniya Moore              =  +0.15      320  |   +0.94  839 |   -0.80 2375 |   +5.13 1060 |  Yale
1508  Keyarah Rainey            =  +0.15      153  |   +0.64 1064 |   -0.49 2103 |   +4.62 1109 |  Towson
1509  Aili Tanke                =  +0.14      406  |   +0.17 1431 |   -0.02 1654 |   -6.51 2095 |  Nevada
1510  Dayana Mendes             =  +0.14      207  |   +0.75  957 |   -0.60 2199 |  +18.12  375 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  MG Talle                  =  +0.14      354  |   +0.02 1550 |   +0.13 1499 |   +6.47  947 |  Dayton
1512  Addisen Mastriano         =  +0.14      112  |   -0.04 1618 |   +0.19 1451 |   -7.38 2171 |  Detroit Mercy
1513  Tyonna Bailey             =  +0.14      491  |   +0.75  958 |   -0.60 2202 |   +0.74 1432 |  Saint Louis
1514  Tristan Rickenbacker      =  +0.14      191  |   -0.15 1712 |   +0.28 1351 |   -2.82 1762 |  East Carolina
1515  Dani Guedet               =  +0.14      345  |   -0.12 1684 |   +0.26 1378 |   -6.83 2119 |  Valparaiso
1516  Aliyah Green              =  +0.14      156  |   -0.44 1958 |   +0.57 1084 |   -8.65 2248 |  North Dakota
1517  Geren Hawthorne           =  +0.13      133  |   -0.28 1836 |   +0.42 1222 |   -5.81 2037 |  Jacksonville
1518  Myka Perry                =  +0.13      325  |   -0.21 1761 |   +0.34 1290 |   -3.65 1851 |  SFA
1519  Ally Timm                 =  +0.13      455  |   +0.70 1008 |   -0.57 2169 |   +3.25 1220 |  DePaul
1520  Brecken Snotherly         =  +0.13      490  |   +0.39 1266 |   -0.26 1881 |   +4.94 1077 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Shay Shippen              =  +0.13      229  |   +0.58 1112 |   -0.45 2056 |   -6.97 2130 |  Montana
1522  Kimora Jenkins            =  +0.13      117  |   +0.06 1508 |   +0.06 1562 |   -4.54 1943 |  Mercer
1523  Taylor Rietveld           =  +0.13      144  |   +0.52 1154 |   -0.40 2000 |   -3.81 1871 |  North Texas
1524  Isabel Joao               =  +0.13      357  |   -1.06 2472 |   +1.19  617 |   +0.51 1459 |  UTEP
1525  Olivia Klanac             =  +0.12      385  |   +1.59  518 |   -1.47 2833 |   -3.43 1830 |  Coastal Carolina
1526  Ava Miles                 =  +0.12      145  |   +0.52 1164 |   -0.39 1997 |  +23.26  235 |  Nebraska
1527  Alexandra Eldredge        =  +0.12      148  |   -1.47 2722 |   +1.59  400 |   +0.37 1472 |  Dartmouth
1528  Tamar Bargal              =  +0.12      136  |   -0.13 1700 |   +0.25 1386 |   -3.65 1849 |  San Jose St.
1529  Jahda Denis               =  +0.12      512  |   +1.61  513 |   -1.48 2841 |   +0.38 1471 |  Saint Louis
1530  Avery Waddington          =  +0.12      299  |   +0.67 1024 |   -0.55 2159 |   -7.64 2193 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Taylor Spencer            =  +0.12      138  |   +0.58 1109 |   -0.46 2069 |   -1.03 1603 |  Sam Houston
1532  Olivia O'Meally           =  +0.12      138  |   -0.83 2308 |   +0.95  778 |   +2.33 1298 |  NJIT
1533  Atlee Vanesko             =  +0.12      138  |   +0.69 1017 |   -0.57 2170 |  +20.29  299 |  Ohio St.
1534  Lucia Navarro             =  +0.12      197  |   -0.65 2164 |   +0.77  904 |   -4.64 1951 |  Tarleton St.
1535  Francesca Baldassarre     =  +0.11      152  |   +0.17 1433 |   -0.05 1693 |  +20.46  293 |  Virginia Tech
1536  Imani Daniel              =  +0.11      362  |   +0.07 1503 |   +0.04 1590 |   -2.21 1708 |  Louisiana
1537  Jorah Eppley              =  +0.10      373  |   +0.95  833 |   -0.85 2427 |  -11.78 2468 |  Stetson
1538  Alanna Benoit             =  +0.10      160  |   -0.64 2157 |   +0.75  923 |   -5.87 2041 |  Quinnipiac
1539  Ariella Henigan           =  +0.10      409  |   -0.58 2104 |   +0.68  987 |   -3.19 1805 |  Howard
1540  Olivia Brown              =  +0.10      312  |   +0.49 1179 |   -0.39 1994 |  -15.00 2623 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Aliyah Duval              =  +0.10      182  |   +0.02 1552 |   +0.08 1539 |  -10.61 2377 |  Oral Roberts
1542  Joy Madison-Key           =  +0.10      306  |   -0.75 2249 |   +0.84  852 |  +10.71  658 |  Louisiana Tech
1543  Maria Messling            =  +0.09      214  |   +0.01 1555 |   +0.09 1537 |   -4.80 1964 |  Western Ill.
1544  Taia McMechan             =  +0.09      216  |   +0.04 1529 |   +0.06 1572 |   -1.02 1602 |  Sacred Heart
1545  Taliah Lee                =  +0.09      247  |   +0.52 1161 |   -0.42 2025 |   -8.07 2217 |  Lipscomb
1546  Ella Mahaffey             =  +0.09      271  |   +0.21 1395 |   -0.12 1768 |   -7.54 2184 |  Colgate
1547  Isla Juffermans           =  +0.09      282  |   +0.24 1379 |   -0.15 1803 |   -7.59 2190 |  Col. of Charleston
1548  Emilia Coleman            =  +0.08      266  |   -0.71 2222 |   +0.80  878 |   -5.82 2039 |  La Salle
1549  Taelar Felton             =  +0.08      156  |   -0.11 1678 |   +0.20 1438 |  -26.16 3040 |  Southern U.
1550  Maeva Fotsa               =  +0.08      136  |   +0.35 1292 |   -0.27 1895 |   -3.63 1848 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Khloe Miller              =  +0.08      209  |   -0.75 2254 |   +0.83  859 |   -1.08 1609 |  Temple
1552  Anna Habra                =  +0.08      290  |   -0.87 2336 |   +0.95  777 |   -9.29 2288 |  Eastern Mich.
1553  Katie Diao                =  +0.07      182  |   +0.70 1010 |   -0.62 2220 |   +5.41 1035 |  Yale
1554  NiYonna Asbelle           =  +0.07      387  |   -0.31 1867 |   +0.38 1251 |  -11.30 2430 |  UNC Asheville
1555  Jala Wilson               =  +0.07      269  |   -0.68 2187 |   +0.75  925 |   -1.11 1612 |  Mercer
1556  Kayla Jones               =  +0.07      353  |   +0.21 1398 |   -0.14 1792 |   +3.88 1168 |  LMU (CA)
1557  Arly Zapata               =  +0.07      177  |   -0.22 1781 |   +0.29 1344 |  -16.05 2681 |  Coppin St.
1558  Ema Rychtecka             =  +0.07      203  |   +0.80  926 |   -0.73 2322 |   -1.59 1653 |  Delaware
1559  Katelyn Field             =  +0.06      127  |   +0.37 1281 |   -0.30 1915 |   +4.76 1096 |  Oregon St.
1560  Rosalie Esser             =  +0.06      173  |   -0.34 1888 |   +0.41 1232 |   +5.97  987 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Maria Konstantinidou      =  +0.06      122  |   -0.16 1720 |   +0.22 1420 |   +2.42 1291 |  San Diego St.
1562  Angeliki Ziaka            =  +0.06      373  |   -0.49 2002 |   +0.55 1101 |   -2.89 1770 |  UC Davis
1563  Shakara McCline           =  +0.06      299  |   -0.90 2360 |   +0.96  767 |   +5.34 1040 |  Southern Ill.
1564  Mary Carden               =  +0.06      114  |   -0.18 1739 |   +0.24 1402 |   +0.28 1483 |  Cincinnati
1565  Komari Booker             =  +0.06      112  |   +0.78  929 |   -0.72 2317 |   -4.33 1920 |  NIU
1566  Jada Kennedy              =  +0.06      179  |   +1.47  573 |   -1.41 2801 |   +7.12  898 |  Portland
1567  Hannah Robbins            =  +0.06      290  |   +0.21 1400 |   -0.15 1802 |   -0.25 1536 |  Weber St.
1568  Aspen Caldwell            =  +0.05      381  |   -0.20 1753 |   +0.25 1391 |   +0.14 1498 |  Idaho St.
1569  Jayla Constant            =  +0.05      329  |   -0.04 1615 |   +0.09 1532 |   -2.23 1709 |  UNLV
1570  Deborah Ogayemi           =  +0.05      276  |   -1.21 2576 |   +1.25  578 |   -1.66 1665 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Simone Pelish             =  +0.05      301  |   +0.86  885 |   -0.82 2390 |   -0.40 1553 |  Villanova
1572  Evangelia Paulk           =  +0.05      133  |   +0.66 1037 |   -0.62 2215 |  +10.78  651 |  Iowa St.
1573  Oralye Kiefer             =  +0.04      292  |   -0.27 1829 |   +0.31 1329 |   -3.16 1797 |  Sacred Heart
1574  Maddy Potts               =  +0.04      224  |   -0.58 2110 |   +0.62 1042 |   -3.73 1856 |  Saint Joseph's
1575  Grace Booth               =  +0.04      350  |   +0.74  959 |   -0.71 2302 |   +1.81 1341 |  USC Upstate
1576  Danni Scully              =  +0.03      165  |   +0.90  866 |   -0.87 2446 |   -0.31 1544 |  Ohio
1577  Amiya Moses               =  +0.03      250  |   -0.64 2153 |   +0.67  998 |   -5.10 1989 |  La Salle
1578  Reagan Bender             =  +0.03      127  |   +0.02 1547 |   +0.01 1631 |  +17.48  406 |  Louisville
1579  Julia Corsentino          =  +0.03      258  |   -0.25 1803 |   +0.28 1354 |   -3.05 1790 |  Marist
1580  Briana Rivera             =  +0.03      361  |   -0.10 1661 |   +0.12 1502 |   -6.85 2121 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Morgan Trigueiro          =  +0.03      194  |   -0.37 1911 |   +0.39 1240 |   -0.85 1592 |  Southern Utah
1582  Sofia Vitucci             =  +0.03      367  |   +1.77  447 |   -1.75 2930 |   -4.30 1915 |  Canisius
1583  Madilyn Dogs              =  +0.03      296  |   -1.05 2452 |   +1.07  695 |   +1.87 1337 |  NJIT
1584  Jim'Miyah Branton         =  +0.02      305  |   -0.45 1966 |   +0.47 1166 |   +1.26 1392 |  Austin Peay
1585  Savannah White            =  +0.02      344  |   -0.30 1855 |   +0.31 1325 |  -12.26 2487 |  Penn St.
1586  Colleen Besachio          =  +0.02      224  |   +0.20 1413 |   -0.18 1819 |   +3.38 1200 |  Rider
1587  Jada Williams             =  +0.02      217  |   +0.49 1183 |   -0.47 2081 |   -6.65 2107 |  Milwaukee
1588  Joya Crawford             =  +0.02      298  |   +0.88  880 |   -0.86 2441 |   +4.02 1161 |  Cincinnati
1589  Jaety Mandaquit           =  +0.01      187  |   -0.45 1967 |   +0.45 1185 |   +3.38 1201 |  Sacramento St.
1590  Maria Serrano             =  +0.00      260  |   -0.52 2027 |   +0.52 1118 |  -19.23 2816 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Morgan Matthews           =  +0.00      274  |   -0.16 1723 |   +0.16 1469 |   +0.73 1434 |  Northeastern
1592  Karris Allen              =  +0.00      373  |   +0.67 1027 |   -0.67 2260 |  -11.60 2457 |  Southeast Mo. St.
1593  Alexandra Eschmeyer       =  +0.00      412  |   +0.06 1514 |   -0.06 1704 |   -7.09 2144 |  Stanford
1594  D'Asia Thomas-Harris      =  -0.00      276  |   -0.46 1982 |   +0.46 1173 |   +8.71  791 |  Arkansas
1595  Natalie Ramsey            =  -0.00      151  |   +0.07 1507 |   -0.07 1715 |   +1.40 1377 |  South Dakota
1596  Saniya Jackson            =  -0.00      382  |   +1.75  457 |   -1.75 2935 |   -5.91 2044 |  Troy
1597  Aniyah Ruddock            =  -0.00      312  |   +0.90  869 |   -0.90 2466 |   -0.50 1557 |  Arkansas St.
1598  Yirsy Quéliz              =  -0.00      303  |   -0.37 1910 |   +0.36 1270 |   +0.49 1460 |  Northeastern
1599  Mia Davis                 =  -0.00      346  |   +0.19 1417 |   -0.19 1832 |   -4.30 1914 |  Old Dominion
1600  Cate Carlson              =  -0.00      322  |   -0.29 1844 |   +0.28 1353 |   -4.73 1959 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Sara Schmerbach           =  -0.01      187  |   +0.52 1158 |   -0.53 2137 |   -3.00 1784 |  Santa Clara
1602  Brianna Hill              =  -0.01      186  |   -0.75 2248 |   +0.74  932 |  -19.77 2840 |  Chicago St.
1603  Elyse MacDonough          =  -0.01      352  |   -0.55 2064 |   +0.54 1108 |   +2.45 1285 |  St. Bonaventure
1604  Tahira Muhammad           =  -0.01      198  |   +0.51 1166 |   -0.52 2130 |   -2.91 1771 |  Dartmouth
1605  ZaRihanna Rudolph         =  -0.02      260  |   +0.73  974 |   -0.75 2333 |   -4.18 1903 |  Jacksonville
1606  Sophia LeGoullon          =  -0.02      123  |   -0.64 2150 |   +0.62 1046 |   +2.07 1322 |  William & Mary
1607  Eva Bradshaw              =  -0.02      153  |   +0.50 1174 |   -0.52 2129 |   -5.37 2008 |  Stetson
1608  Janae Kent                =  -0.02      344  |   +0.43 1229 |   -0.45 2053 |   +1.84 1339 |  Texas A&M
1609  Myriam Traore             =  -0.02      238  |   -0.52 2026 |   +0.49 1136 |   -0.23 1535 |  Robert Morris
1610  Julianna Almeida          =  -0.02      377  |   +1.86  409 |   -1.88 2979 |   -6.26 2076 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Hailee Swain              =  -0.02      448  |   -0.59 2114 |   +0.57 1090 |   -4.48 1936 |  Stanford
1612  Zhen Craft                =  -0.02      159  |   +0.00 1560 |   -0.03 1662 |  +21.98  264 |  Tennessee
1613  Mari Milton               =  -0.03      458  |   -0.07 1631 |   +0.04 1587 |   -2.46 1723 |  Wichita St.
1614  Nicole Steiner            =  -0.03      203  |   -0.07 1639 |   +0.05 1578 |   +4.85 1087 |  UC Santa Barbara
1615  Mylea Monahan             =  -0.03      400  |   -0.82 2301 |   +0.79  885 |   -2.24 1710 |  Drake
1616  Melissa Odom              =  -0.03      194  |   +0.17 1432 |   -0.19 1834 |   +5.95  988 |  Florida St.
1617  Justice Tramble           =  -0.03      234  |   +0.86  889 |   -0.89 2462 |   +1.25 1395 |  Northeastern
1618  Justice Zimmerman         =  -0.03      138  |   -0.55 2062 |   +0.52 1124 |   +7.95  841 |  Western Caro.
1619  Avery Gordon              =  -0.03      239  |   +0.31 1323 |   -0.35 1951 |   +5.88  994 |  Purdue
1620  Jailah Pelly              =  -0.03      339  |   +0.39 1268 |   -0.42 2022 |  -10.82 2393 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Danielle Cameron          =  -0.04      358  |   +0.31 1327 |   -0.35 1952 |   -0.66 1569 |  Youngstown St.
1622  Ava Persichetti           =  -0.04      445  |   +1.26  677 |   -1.30 2745 |   +8.71  792 |  Richmond
1623  Braxcynn Baker            =  -0.04      456  |   -0.68 2197 |   +0.64 1025 |   +4.07 1158 |  Southern Ill.
1624  Emani Bennett             =  -0.04      446  |   +1.08  762 |   -1.13 2646 |   -7.33 2165 |  Kansas City
1625  Kadidia Toure             =  -0.04      146  |   +0.63 1069 |   -0.68 2272 |  +13.12  569 |  Wisconsin
1626  Amani Jenkins             =  -0.05      114  |   -0.48 1992 |   +0.43 1202 |  +19.46  323 |  Virginia Tech
1627  Meghan Gentile            =  -0.05      353  |   +0.66 1035 |   -0.71 2306 |   -0.08 1519 |  West Ga.
1628  Kayla Mount               =  -0.05      249  |   +0.52 1162 |   -0.56 2166 |   +5.45 1033 |  Western Caro.
1629  Lanaijha Johnson          =  -0.05      205  |   -0.50 2007 |   +0.45 1184 |   -2.99 1783 |  Sam Houston
1630  Nevaeh Parrish            =  -0.05      160  |   -0.22 1771 |   +0.17 1467 |   +5.25 1051 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Xiao Zhang                =  -0.05      185  |   -0.08 1649 |   +0.03 1594 |   +9.48  727 |  Iowa St.
1632  Kylie Diaz                =  -0.05      234  |   -0.37 1914 |   +0.32 1319 |   -1.11 1611 |  UMass Lowell
1633  Logan Luebbers Palmer     =  -0.05      259  |   +0.30 1333 |   -0.36 1962 |   -4.92 1974 |  Radford
1634  Jordan Jones              =  -0.05      146  |   -0.70 2206 |   +0.64 1021 |   +5.94  991 |  Florida
1635  Skyla Tuthill             =  -0.05      379  |   -0.14 1703 |   +0.08 1541 |   -2.84 1764 |  Fla. Atlantic
1636  Lexi Sepulveda            =  -0.05      279  |   +0.31 1331 |   -0.36 1968 |   -4.28 1910 |  Southern Ind.
1637  Taliah Cornish            =  -0.05      107  |   +0.12 1464 |   -0.18 1817 |   +0.99 1414 |  Charlotte
1638  Jasmynne Gibson           =  -0.06      227  |   +0.30 1339 |   -0.36 1960 |   +9.01  759 |  UCF
1639  Jaeda Wilson              =  -0.06      262  |   -0.65 2158 |   +0.58 1072 |   +2.23 1309 |  George Washington
1640  Carsyn Swaney             =  -0.06      170  |   -0.34 1883 |   +0.27 1362 |   -3.44 1835 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Myah Hazelton             =  -0.07      178  |   -1.32 2633 |   +1.25  582 |  +11.76  620 |  Rice
1642  Bella Pucci               =  -0.07      495  |   -0.65 2165 |   +0.58 1071 |   -2.29 1716 |  Binghamton
1643  Ava Gugliuzza             =  -0.07      404  |   +0.40 1252 |   -0.48 2085 |   -3.22 1806 |  SIUE
1644  Cora Olsen                =  -0.07      227  |   -1.35 2652 |   +1.28  567 |   -8.10 2218 |  Omaha
1645  Salma Khedr               =  -0.07      317  |   -1.00 2417 |   +0.93  790 |   +6.42  953 |  UIC
1646  Adora Nwude               =  -0.08      243  |   -0.56 2079 |   +0.48 1150 |   +4.54 1116 |  Wake Forest
1647  Macie Brown               =  -0.08      106  |   -0.34 1882 |   +0.26 1372 |   -5.10 1990 |  Utah St.
1648  Catherine Gilwee          =  -0.08      401  |   +1.80  434 |   -1.88 2976 |   +2.69 1265 |  Vermont
1649  Teagan Mallegni           =  -0.08      330  |   +0.05 1520 |   -0.13 1781 |  +12.32  602 |  Wisconsin
1650  Lanelle Wright            =  -0.08      234  |   +0.61 1084 |   -0.69 2289 |   +2.84 1253 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Mary Amoateng             =  -0.08      513  |   -0.10 1667 |   +0.02 1611 |   +3.55 1191 |  George Mason
1652  Jenna Villa               =  -0.09      409  |   +0.15 1451 |   -0.23 1867 |   +0.18 1493 |  Oregon St.
1653  Kyndal Graham             =  -0.09      231  |   -0.66 2174 |   +0.57 1082 |   -0.38 1551 |  North Texas
1654  Kassidy Thompson          =  -0.09      281  |   -0.58 2100 |   +0.49 1148 |   +4.26 1143 |  New Hampshire
1655  Anna Wypych               =  -0.09      131  |   +0.16 1439 |   -0.25 1873 |  +17.67  393 |  Michigan St.
1656  Evelyn Martyn             =  -0.09      124  |   +0.36 1286 |   -0.46 2063 |   +0.32 1476 |  Pepperdine
1657  Averi Aaron               =  -0.09      341  |   -0.52 2038 |   +0.43 1206 |   +5.63 1014 |  Purdue
1658  Camri Hobbs               =  -0.09      220  |   +0.70 1006 |   -0.79 2373 |   +6.29  965 |  Western Caro.
1659  Ana Beatriz Passos Alves  =  -0.09      130  |   +0.22 1386 |   -0.32 1929 |  +12.08  611 |  Idaho
1660  Maggie Cavanaugh          =  -0.09      468  |   -0.55 2065 |   +0.46 1180 |   +3.34 1208 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Markayla Holland          =  -0.09      474  |   -0.48 1991 |   +0.38 1254 |   -1.48 1643 |  Ga. Southern
1662  Jordyn Hollawell          =  -0.10      122  |   -1.15 2535 |   +1.05  712 |   -9.30 2289 |  American
1663  Zaviyana Madison          =  -0.10      240  |   +0.04 1525 |   -0.14 1797 |   -2.53 1727 |  UIW
1664  Kali Barrett              =  -0.10      127  |   -0.94 2382 |   +0.84  853 |   +3.30 1212 |  Cincinnati
1665  Celaine Ricco             =  -0.10      138  |   -0.35 1892 |   +0.24 1396 |  +11.42  630 |  Syracuse
1666  Pahlyss Hokianga          =  -0.11      218  |   +0.53 1149 |   -0.64 2229 |   +4.97 1073 |  Portland
1667  Malia Tharpe              =  -0.11      203  |   +0.40 1255 |   -0.51 2117 |   +4.80 1093 |  FIU
1668  Vera Söderblom            =  -0.11      227  |   -0.07 1637 |   -0.04 1673 |   +0.61 1447 |  USC Upstate
1669  Jamila Ray                =  -0.11      170  |   -0.04 1616 |   -0.07 1720 |   -3.83 1872 |  Western Ky.
1670  Audrey Annee              =  -0.11      123  |   -0.09 1659 |   -0.02 1647 |   +3.01 1241 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Wilma Tuomi               =  -0.11      349  |   -0.51 2012 |   +0.39 1243 |   +3.67 1185 |  Iona
1672  Nayli Padilla             =  -0.12      292  |   +0.09 1483 |   -0.21 1847 |   +2.31 1300 |  San Diego St.
1673  Arianna Jackson           =  -0.12      356  |   -0.20 1752 |   +0.08 1550 |   +6.95  911 |  Iowa St.
1674  Tristen Taylor            =  -0.12      391  |   -0.12 1687 |   -0.00 1637 |   +0.54 1457 |  Temple
1675  Alondra Lizama            =  -0.12      177  |   +0.90  864 |   -1.03 2564 |   -9.75 2313 |  Northern Ariz.
1676  Sophie Sene               =  -0.12      186  |   -0.35 1891 |   +0.22 1419 |   +8.33  815 |  Colorado St.
1677  Sanai Tyler               =  -0.14      139  |   -0.84 2317 |   +0.71  958 |   +5.19 1059 |  Monmouth
1678  Jayla Hearp               =  -0.14      330  |   +0.15 1442 |   -0.29 1909 |   -1.65 1663 |  East Carolina
1679  Stephie Salumu            =  -0.14      311  |   -0.98 2404 |   +0.84  857 |  -12.37 2501 |  Northwestern St.
1680  Stanislava Kabernick      =  -0.15      105  |   -0.09 1650 |   -0.06 1707 |   -0.17 1531 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Lucia Sotelo Miguez       =  -0.15      143  |   -0.84 2319 |   +0.70  972 |   +0.46 1465 |  VCU
1682  Alanna Neale              =  -0.15      388  |   +0.55 1133 |   -0.70 2292 |   -0.17 1530 |  Seattle U
1683  Kirsten Lewis-Williams    =  -0.16      405  |   -0.65 2159 |   +0.49 1147 |   +3.65 1186 |  Eastern Ky.
1684  Johanna Flores            =  -0.16      182  |   -0.34 1885 |   +0.18 1455 |   -3.43 1831 |  Iona
1685  Kennedy Langham           =  -0.16      259  |   -1.07 2481 |   +0.91  805 |   -0.72 1576 |  Southern Miss.
1686  Caydence Hadley           =  -0.16      355  |   +0.48 1194 |   -0.64 2233 |   +2.36 1294 |  Siena
1687  Holland Harris            =  -0.16      158  |   -0.89 2351 |   +0.73  943 |  +10.50  668 |  Clemson
1688  Alexis Leyva              =  -0.16      393  |   -1.34 2642 |   +1.18  626 |   -3.48 1838 |  Wichita St.
1689  Maya Woodson              =  -0.17      212  |   -0.87 2341 |   +0.70  961 |   -3.44 1832 |  Hampton
1690  Lina Falk                 =  -0.17      357  |   -0.37 1916 |   +0.20 1436 |   +2.84 1254 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Sidney Quinn              =  -0.17      116  |   -0.37 1915 |   +0.20 1440 |   -6.31 2083 |  Navy
1692  Rachel Kaus               =  -0.18      316  |   +0.36 1285 |   -0.54 2147 |   -5.55 2021 |  Cornell
1693  Tatum Boettjer            =  -0.18      108  |   +0.07 1498 |   -0.25 1880 |   -1.91 1683 |  Western Ky.
1694  Jada Cook                 =  -0.19      203  |   +0.14 1454 |   -0.33 1937 |   -0.35 1547 |  Stony Brook
1695  Cha Gardner               =  -0.19      228  |   -0.17 1733 |   -0.02 1648 |   -3.99 1884 |  SFA
1696  Jada Hunter               =  -0.19      336  |   -1.27 2613 |   +1.08  687 |   +7.76  849 |  Fresno St.
1697  Cortney Howell            =  -0.20      182  |   -0.52 2035 |   +0.32 1316 |   -4.14 1897 |  Manhattan
1698  Alexis Hess               =  -0.20      169  |   -0.58 2106 |   +0.38 1259 |   +3.57 1189 |  Sacramento St.
1699  Hayven Smith              =  -0.20      254  |   +0.72  984 |   -0.93 2493 |   -2.82 1763 |  Western Ky.
1700  Jazlyn Powell             =  -0.21      160  |   -0.50 2008 |   +0.30 1341 |   -7.14 2148 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Kristian Hieskill         =  -0.21      200  |   -0.49 1995 |   +0.28 1358 |   -6.55 2098 |  Tarleton St.
1702  Avery Watkins             =  -0.21      197  |   +0.21 1394 |   -0.43 2030 |   +4.66 1105 |  Pittsburgh
1703  Amourie Porter            =  -0.21      350  |   +0.34 1297 |   -0.56 2162 |   +8.05  829 |  South Fla.
1704  Jadeah Marshall           =  -0.21      126  |   -0.24 1796 |   +0.03 1601 |   -6.34 2087 |  Buffalo
1705  Celeste Harper            =  -0.21      253  |   -0.29 1843 |   +0.07 1552 |   -3.16 1799 |  Manhattan
1706  Laila Abdurraqib          =  -0.21      272  |   +0.21 1402 |   -0.42 2023 |   -4.90 1973 |  New Mexico
1707  Leah Crosby               =  -0.22      386  |   -0.49 1997 |   +0.27 1364 |   -8.18 2224 |  FDU
1708  Mariah Sain               =  -0.22      347  |   -1.11 2512 |   +0.89  819 |   -0.75 1581 |  Charlotte
1709  Cloe Vecina               =  -0.22      382  |   +0.72  985 |   -0.94 2501 |   +4.17 1150 |  Yale
1710  Da'Brya Clark             =  -0.22      259  |   -0.37 1912 |   +0.15 1485 |   -1.01 1601 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Brynn Smith               =  -0.22      164  |   +0.24 1382 |   -0.46 2065 |   +7.32  877 |  Portland
1712  Marya Hudgins             =  -0.22      126  |   -0.55 2066 |   +0.33 1304 |  +12.57  592 |  West Virginia
1713  Timberlynn Yeast          =  -0.22      120  |   +0.83  903 |   -1.06 2590 |   -0.68 1571 |  Robert Morris
1714  Maya Linton               =  -0.22      134  |   -0.26 1813 |   +0.04 1588 |   -4.29 1911 |  UTSA
1715  Caylee Simpson            =  -0.22      189  |   -0.88 2344 |   +0.66 1011 |  -11.61 2459 |  Alabama St.
1716  Sofia Wilson              =  -0.22      329  |   -0.08 1648 |   -0.14 1788 |   -6.94 2128 |  Mercyhurst
1717  Sierra Carson             =  -0.23      170  |   -1.01 2421 |   +0.78  894 |   -1.37 1634 |  Dartmouth
1718  Tayla Barros              =  -0.23      217  |   -1.17 2543 |   +0.94  782 |   -7.02 2137 |  Troy
1719  Maya Kovacic              =  -0.23      109  |   -0.26 1815 |   +0.03 1593 |   -3.40 1828 |  St. Thomas (MN)
1720  Anna Gooden               =  -0.23      338  |   +0.89  872 |   -1.12 2641 |   +3.56 1190 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Delaney Arredondo         =  -0.23      175  |   -0.66 2176 |   +0.43 1207 |   -4.99 1980 |  Nevada
1722  Kiara Croskey             =  -0.23      297  |   -1.01 2423 |   +0.78  899 |   +1.48 1369 |  Austin Peay
1723  Jessie Joaquim            =  -0.23      306  |   -0.67 2184 |   +0.44 1199 |   -6.70 2115 |  Akron
1724  Casey Vyverman            =  -0.23      199  |   -1.02 2430 |   +0.79  887 |   -0.61 1565 |  Western Mich.
1725  Klarissa Goode            =  -0.23      153  |   +1.06  772 |   -1.29 2742 |   -4.50 1940 |  Binghamton
1726  Veronaye Charlton         =  -0.24      275  |   -0.33 1878 |   +0.09 1529 |   -1.18 1622 |  Austin Peay
1727  Abby Krzewinski           =  -0.24      186  |   -1.23 2590 |   +0.99  752 |   -2.13 1706 |  North Dakota St.
1728  Leyocha Marigney          =  -0.24      189  |   -1.02 2433 |   +0.78  898 |   -0.30 1542 |  Marshall
1729  Lydia Cajuste             =  -0.25      226  |   +0.18 1424 |   -0.43 2034 |   -2.66 1747 |  SFA
1730  Kylie Marshall            =  -0.25      227  |   -0.88 2346 |   +0.63 1031 |   +6.21  974 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Nina Horvath              =  -0.25      173  |   -0.57 2089 |   +0.32 1320 |   +0.63 1445 |  East Texas A&M
1732  Chloe Escanillas          =  -0.25      251  |   +0.12 1468 |   -0.37 1973 |   -2.95 1774 |  Marist
1733  Jazzy Wilkerson           =  -0.25      246  |   -0.97 2397 |   +0.72  949 |   -1.51 1646 |  Idaho St.
1734  Destiny Robinson          =  -0.25      177  |   -0.11 1673 |   -0.14 1795 |   -0.18 1533 |  Toledo
1735  Jalayah Ingram            =  -0.26      210  |   +1.14  734 |   -1.39 2789 |   +5.55 1021 |  Texas Tech
1736  Claire Sheppard           =  -0.26      232  |   -0.29 1853 |   +0.04 1591 |   -4.43 1927 |  South Dakota St.
1737  Mjracle Sheppard          =  -0.26      124  |   -0.01 1591 |   -0.24 1870 |   +0.17 1494 |  California
1738  Doyinsola Modesayor Lijir =  -0.26      263  |   +1.46  578 |   -1.72 2921 |   +1.59 1362 |  DePaul
1739  Tanyuel Welch             =  -0.26      291  |   +1.37  629 |   -1.63 2892 |   +4.93 1081 |  Missouri
1740  Rita Gomes                =  -0.26      116  |   +0.70 1002 |   -0.96 2511 |   -7.55 2186 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Emma Najjuma              =  -0.26      176  |   +0.14 1453 |   -0.41 2012 |   -2.55 1730 |  Santa Clara
1742  Tkiyah Nelson             =  -0.26      480  |   +0.41 1241 |   -0.68 2270 |   +4.35 1140 |  Southern Ill.
1743  Aniya' Foy                =  -0.27      115  |   -0.10 1668 |   -0.16 1807 |   +7.13  896 |  Colorado
1744  Katie Fox                 =  -0.27      190  |   -0.71 2218 |   +0.44 1197 |   -3.63 1846 |  SFA
1745  Amelia Hobson             =  -0.27      374  |   +1.17  719 |   -1.44 2813 |   -4.17 1901 |  FGCU
1746  Aidan Langley             =  -0.27      273  |   -0.22 1780 |   -0.05 1694 |   -5.14 1994 |  Loyola Maryland
1747  Janie Bachmann            =  -0.27      374  |   -0.37 1913 |   +0.09 1527 |   -6.35 2089 |  Holy Cross
1748  Kiaya Davis               =  -0.27      197  |   +0.27 1355 |   -0.55 2157 |  -11.55 2452 |  Campbell
1749  Haven Joseph              =  -0.28      186  |   -0.77 2262 |   +0.49 1141 |  -13.70 2558 |  Oral Roberts
1750  Claudia Lazaro            =  -0.28      304  |   -0.34 1889 |   +0.06 1565 |   -9.26 2284 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Laura Silva               =  -0.28      335  |   -1.08 2484 |   +0.80  880 |   -4.98 1979 |  Winthrop
1752  Ava Raymond               =  -0.28      293  |   -0.13 1702 |   -0.15 1799 |   -0.83 1589 |  UT Arlington
1753  Emilia Dannebauer         =  -0.29      118  |   -0.10 1664 |   -0.19 1825 |   +1.32 1388 |  UAB
1754  Audreonia Benson          =  -0.29      235  |   -1.63 2816 |   +1.34  532 |   -2.60 1733 |  Arkansas St.
1755  Karina Gordon             =  -0.29      311  |   -0.22 1770 |   -0.07 1722 |   -3.11 1794 |  FGCU
1756  Erin Sellers              =  -0.29      168  |   -0.00 1573 |   -0.29 1904 |   -2.99 1781 |  Seattle U
1757  Olivia Tredrea            =  -0.29      205  |   -0.61 2131 |   +0.32 1318 |   +1.46 1370 |  North Ala.
1758  Kanija Daniel             =  -0.29      325  |   +0.07 1505 |   -0.36 1964 |  +12.70  587 |  Tulane
1759  Cherie Spencer            =  -0.30      325  |   -0.55 2069 |   +0.26 1381 |   -0.72 1574 |  North Texas
1760  Sophia Mindermann         =  -0.30      350  |   +0.01 1554 |   -0.31 1920 |   -4.45 1930 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Kyra Perkins              =  -0.30      317  |   +0.67 1025 |   -0.97 2519 |   -1.31 1629 |  Ga. Southern
1762  Nya Burns                 =  -0.30      299  |   -0.76 2260 |   +0.46 1175 |   +0.12 1499 |  UAB
1763  Sydney Bass               =  -0.30      281  |   -0.71 2219 |   +0.41 1229 |   -4.89 1971 |  Loyola Maryland
1764  Raven Sims                =  -0.30      257  |   +1.45  584 |   -1.75 2932 |  -10.76 2389 |  UT Martin
1765  Alli Carlson              =  -0.30      291  |   -1.63 2819 |   +1.33  540 |   -1.69 1666 |  Western Mich.
1766  Jestiny Dixon             =  -0.30      230  |   -2.05 3011 |   +1.75  331 |  -29.28 3098 |  Southern U.
1767  Avery Cooper              =  -0.31      131  |   +0.34 1304 |   -0.64 2237 |   -4.10 1889 |  Creighton
1768  Malaya Jones              =  -0.31      426  |   -0.96 2395 |   +0.66 1010 |   -2.76 1756 |  Louisiana
1769  Aiyanna Culver            =  -0.31      123  |   +0.52 1156 |   -0.83 2407 |   -6.07 2056 |  ULM
1770  Elizabeth Archer          =  -0.31      202  |   +0.52 1157 |   -0.83 2408 |  -10.40 2364 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Ugne Sirtautaite          =  -0.31      282  |   -0.25 1799 |   -0.06 1713 |   -2.10 1701 |  Fordham
1772  Elyse Mitchell            =  -0.32      210  |   -0.83 2310 |   +0.51 1128 |  -10.20 2348 |  CSU Bakersfield
1773  Mary Copple               =  -0.32      116  |   -1.53 2761 |   +1.21  599 |   -7.15 2151 |  Canisius
1774  Hope Counts               =  -0.32      279  |   +0.40 1257 |   -0.72 2311 |   -9.45 2298 |  Lipscomb
1775  Destiny Lewis             =  -0.32      112  |   -0.41 1944 |   +0.09 1530 |  -24.77 3007 |  Grambling
1776  Emma Hart                 =  -0.32      210  |   -0.79 2281 |   +0.47 1162 |  -11.74 2467 |  Denver
1777  Jordin Richardson         =  -0.32      177  |   -0.67 2185 |   +0.35 1282 |   -7.72 2199 |  Radford
1778  Ave Odegard               =  -0.33      157  |   +0.15 1441 |   -0.48 2092 |  -12.68 2522 |  Saint Mary's (CA)
1779  LaReesha Cawthorn         =  -0.33      262  |   +0.05 1519 |   -0.38 1989 |   -5.63 2029 |  Tennessee Tech
1780  Mikayla Johnson           =  -0.33      197  |   +0.32 1316 |   -0.65 2246 |   +4.26 1142 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Alayna Kraus              =  -0.33      204  |   -0.23 1785 |   -0.10 1745 |   +1.78 1344 |  San Diego St.
1782  Va'Nyah Otey              =  -0.33      224  |   -0.48 1989 |   +0.14 1493 |  -13.36 2547 |  Central Conn. St.
1783  Heidur Karlsdottir        =  -0.34      171  |   +0.22 1388 |   -0.57 2168 |  +10.75  655 |  Colorado St.
1784  Megan Hollingsworth       =  -0.34      376  |   -0.53 2050 |   +0.19 1448 |   -0.87 1594 |  Boston College
1785  Colleen Phiri             =  -0.34      372  |   -0.99 2409 |   +0.64 1019 |   -5.63 2027 |  Holy Cross
1786  Camryn Collins            =  -0.35      271  |   +0.29 1345 |   -0.63 2226 |   -0.28 1540 |  Northeastern
1787  CJ Wilson                 =  -0.35      315  |   -0.68 2199 |   +0.33 1300 |  -10.21 2350 |  South Alabama
1788  Sophie Nascimento         =  -0.35      320  |   -0.41 1945 |   +0.06 1561 |   -5.55 2023 |  Sacred Heart
1789  Amy Jakpa                 =  -0.35      184  |   -0.80 2289 |   +0.45 1187 |   -6.11 2059 |  UNC Greensboro
1790  Jada Graves               =  -0.35      224  |   -1.10 2505 |   +0.75  920 |   -4.11 1891 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Rachael Chilicki          =  -0.35      225  |   +0.11 1469 |   -0.47 2080 |  -18.84 2808 |  Mount St. Mary's
1792  Kayla Greyvensteyn        =  -0.36      119  |   +0.68 1020 |   -1.04 2578 |  -10.81 2392 |  American
1793  Madison Eddings           =  -0.36      198  |   -0.56 2077 |   +0.20 1441 |  -15.80 2661 |  Jackson St.
1794  Ashlynn Brooke            =  -0.37      300  |   +0.09 1488 |   -0.45 2059 |   -7.42 2173 |  NIU
1795  Emma Deste                =  -0.37      151  |   -1.61 2807 |   +1.25  586 |   -9.18 2278 |  North Ala.
1796  Otaifo Esenabhalu         =  -0.38      258  |   -1.01 2427 |   +0.64 1027 |   -1.12 1614 |  North Texas
1797  Justine Mouyokolo         =  -0.38      176  |   -0.24 1794 |   -0.14 1784 |   +5.73 1004 |  New Mexico St.
1798  Kinley Paterson           =  -0.38      207  |   +0.45 1215 |   -0.83 2400 |   +1.43 1376 |  USC Upstate
1799  Celena Grant              =  -0.38      248  |   +0.16 1437 |   -0.54 2144 |   -7.43 2175 |  Canisius
1800  Destini Craig             =  -0.38      329  |   +0.65 1043 |   -1.03 2573 |   -5.07 1988 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Delainey Miller           =  -0.38      304  |   +0.10 1476 |   -0.48 2094 |   -2.37 1720 |  Santa Clara
1802  Carla Viegas              =  -0.38      432  |   +0.32 1319 |   -0.70 2295 |   +2.15 1315 |  Duquesne
1803  Ericka Huggins            =  -0.38      172  |   +0.32 1314 |   -0.71 2303 |   -0.90 1596 |  Northern Colo.
1804  Nalyce Dudley             =  -0.38      330  |   -1.52 2756 |   +1.14  653 |   -5.38 2010 |  Sacred Heart
1805  Norah Gessert             =  -0.39      257  |   +0.06 1518 |   -0.44 2048 |   -2.07 1697 |  Creighton
1806  Kaleigh Thompson          =  -0.39      196  |   +0.55 1134 |   -0.93 2499 |   +9.04  758 |  Louisiana Tech
1807  Katarina Knezevic         =  -0.39      116  |   -0.32 1875 |   -0.06 1710 |   +6.94  912 |  VCU
1808  Merceius Mili             =  -0.39      117  |   +0.21 1401 |   -0.60 2197 |  -14.89 2618 |  Wyoming
1809  Zoe Shanahan              =  -0.39      156  |   -0.13 1701 |   -0.26 1885 |   +1.83 1340 |  Pepperdine
1810  Sophie Lentfer            =  -0.39      251  |   -0.86 2332 |   +0.47 1170 |   -3.79 1867 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Clearia Peterson          =  -0.39      188  |   -0.63 2149 |   +0.24 1404 |   +0.04 1506 |  Austin Peay
1812  Yanniah Boyd              =  -0.40      437  |   +0.50 1170 |   -0.90 2469 |   -3.17 1800 |  Binghamton
1813  Ellery Minch              =  -0.40      127  |   +0.06 1510 |   -0.46 2066 |   -5.33 2005 |  Western Ky.
1814  Anna Stromberg            =  -0.40      209  |   -0.22 1779 |   -0.17 1815 |  -10.29 2353 |  NIU
1815  Yana Karamfilova          =  -0.40      199  |   -0.11 1674 |   -0.29 1903 |   -6.06 2055 |  Pacific
1816  Kamryn Corporan           =  -0.40      315  |   +0.39 1267 |   -0.78 2368 |   -5.34 2006 |  Jacksonville St.
1817  Zaniah Zellous            =  -0.40      188  |   -0.48 1990 |   +0.08 1551 |   -1.76 1675 |  East Carolina
1818  Ava Locklear              =  -0.40      350  |   -1.12 2518 |   +0.72  952 |   +2.26 1306 |  NJIT
1819  Sa'lah Hemingway          =  -0.40      303  |   +0.06 1516 |   -0.46 2070 |   -3.33 1820 |  Howard
1820  Gianna Angiolet           =  -0.40      309  |   -0.00 1567 |   -0.40 2006 |  -11.15 2419 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Kayla Cleaveland          =  -0.40      487  |   -0.84 2312 |   +0.43 1203 |   -1.99 1688 |  Ga. Southern
1822  Angel Wilkinson           =  -0.40      224  |   -1.76 2889 |   +1.36  520 |  -13.22 2541 |  Grambling
1823  Madison Fitzgibbon        =  -0.41      305  |   +0.18 1421 |   -0.59 2188 |   -5.65 2030 |  Milwaukee
1824  Noelle Anthon             =  -0.41      110  |   -0.55 2071 |   +0.15 1488 |   +7.21  886 |  Marquette
1825  McKenna Johnson           =  -0.41      125  |   -1.38 2664 |   +0.97  764 |   -4.33 1919 |  North Dakota St.
1826  Payton Dulin              =  -0.41      276  |   +0.86  890 |   -1.27 2729 |   -7.81 2205 |  Quinnipiac
1827  Bolanle Yussuf            =  -0.41      115  |   -0.52 2030 |   +0.11 1516 |  +10.53  664 |  BYU
1828  Aiyanna Perkins           =  -0.41      317  |   -1.05 2451 |   +0.63 1033 |   -0.40 1554 |  Massachusetts
1829  Jada Leonard              =  -0.41      247  |   -0.46 1976 |   +0.04 1584 |   -2.43 1721 |  Youngstown St.
1830  Erica King                =  -0.41      308  |   -0.25 1798 |   -0.17 1811 |   -2.48 1725 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Chloe Vasquez             =  -0.41      440  |   -0.56 2083 |   +0.15 1487 |   +2.59 1276 |  Iona
1832  Stacy Chovino             =  -0.41      291  |   -0.35 1899 |   -0.06 1712 |   +5.63 1012 |  New Mexico St.
1833  Ny'Keria Flowers          =  -0.41      202  |   -0.86 2331 |   +0.44 1192 |   -9.88 2321 |  Alabama St.
1834  Abby Jegede               =  -0.42      281  |   -0.85 2321 |   +0.43 1210 |   -7.55 2187 |  Col. of Charleston
1835  Georgi Buzzetti           =  -0.42      145  |   +0.01 1556 |   -0.43 2031 |   -8.20 2226 |  North Florida
1836  Emerald Parker            =  -0.42      357  |   -0.74 2240 |   +0.32 1324 |   +5.20 1058 |  Texas A&M
1837  Rita Nazario              =  -0.43      256  |   -0.07 1630 |   -0.36 1966 |   -5.45 2014 |  CSUN
1838  Kendall Ford              =  -0.43      104  |   -1.24 2600 |   +0.81  872 |   -6.68 2110 |  Tarleton St.
1839  Sydney Huber              =  -0.43      337  |   +1.57  533 |   -2.00 3012 |   +9.01  760 |  Murray St.
1840  Dany Diaz                 =  -0.43      267  |   -0.88 2347 |   +0.45 1183 |   +2.38 1293 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Julia Wilson              =  -0.43      133  |   +0.69 1012 |   -1.12 2642 |   +0.90 1418 |  Gonzaga
1842  Bailey Timmons            =  -0.44      306  |   -0.77 2261 |   +0.33 1313 |   -3.47 1836 |  Louisiana
1843  Apostolia Zormpala        =  -0.44      128  |   +0.20 1411 |   -0.64 2238 |   -6.37 2090 |  UTEP
1844  Jasmine Mckay             =  -0.44      302  |   -0.56 2085 |   +0.12 1506 |  -11.14 2418 |  New Haven
1845  Mahogany Chandler-Roberts =  -0.44      522  |   +1.45  585 |   -1.89 2980 |   +4.58 1112 |  UCF
1846  Aubree Hupp               =  -0.45      318  |   +0.02 1549 |   -0.47 2076 |   -5.53 2020 |  Canisius
1847  Tatiana Collazo           =  -0.45      211  |   -1.15 2538 |   +0.70  959 |   -2.98 1779 |  UTEP
1848  Olivia Stephens           =  -0.45      161  |   +0.06 1515 |   -0.51 2118 |   -1.76 1672 |  Utah Valley
1849  Eunicia Salgado           =  -0.45      387  |   +0.08 1491 |   -0.53 2135 |   +0.03 1508 |  Boston College
1850  Unique Horton             =  -0.45      347  |   -0.19 1747 |   -0.26 1882 |   -3.09 1792 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Laura Hauge               =  -0.45      233  |   +0.11 1471 |   -0.56 2163 |   -3.31 1816 |  St. Thomas (MN)
1852  Gracie Gallegos           =  -0.45      331  |   -0.99 2410 |   +0.54 1110 |   +3.54 1192 |  UC Irvine
1853  Inieye Oruh               =  -0.45      180  |   -1.46 2718 |   +1.01  738 |   +0.30 1478 |  Seton Hall
1854  Ofek Talker               =  -0.45      129  |   +0.33 1306 |   -0.79 2370 |   +5.63 1011 |  DePaul
1855  Grecia Ferrer Leal        =  -0.45      377  |   -2.19 3058 |   +1.73  339 |   +1.70 1353 |  FIU
1856  Elizabeth Abiara          =  -0.45      184  |   +0.48 1193 |   -0.93 2498 |   +3.30 1213 |  Sacramento St.
1857  Callie Levin              =  -0.45      385  |   +1.30  652 |   -1.75 2934 |  -10.19 2346 |  UNI
1858  Kobi Barnes               =  -0.46      284  |   +1.30  650 |   -1.76 2942 |   -0.71 1573 |  West Ga.
1859  Grace Carstensen          =  -0.46      122  |   -1.45 2709 |   +0.98  756 |   -8.02 2214 |  Fla. Atlantic
1860  Amaya Williams            =  -0.47      187  |   +0.03 1533 |   -0.51 2116 |   -2.78 1757 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Eva DeChent               =  -0.47      358  |   -0.14 1708 |   -0.33 1939 |   +2.44 1288 |  San Diego St.
1862  Tiana Thompson            =  -0.47      338  |   -0.27 1823 |   -0.20 1841 |   -5.80 2036 |  La Salle
1863  Joniyah Bland-Fitzpatrick =  -0.48      346  |   +0.14 1455 |   -0.62 2214 |   -1.77 1677 |  Bowling Green
1864  Maja Rohkohl              =  -0.48      177  |   -0.15 1714 |   -0.33 1936 |   +3.18 1226 |  Duquesne
1865  Taryn Campbell            =  -0.48      288  |   +0.52 1159 |   -1.00 2537 |  -12.88 2530 |  Central Conn. St.
1866  Jasmine Davis             =  -0.48      301  |   -0.36 1907 |   -0.12 1772 |  -13.92 2569 |  Ark.-Pine Bluff
1867  Chelsy Singleton          =  -0.49      215  |   -0.62 2136 |   +0.13 1496 |  -11.22 2424 |  A&M-Corpus Christi
1868  Asia Patin                =  -0.49      176  |   -1.91 2956 |   +1.42  482 |   -5.51 2018 |  Coastal Carolina
1869  Makayla Johnson           =  -0.49      272  |   -1.58 2784 |   +1.09  684 |   +0.63 1444 |  George Mason
1870  Ongolea Afu               =  -0.49      233  |   +0.81  916 |   -1.31 2749 |   -0.15 1526 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Olivia DiFranco           =  -0.49      113  |   -2.14 3042 |   +1.65  376 |   -2.97 1777 |  St. Bonaventure
1872  Kiyoko Proctor            =  -0.49      419  |   -0.84 2318 |   +0.35 1285 |   -3.74 1859 |  SIUE
1873  Liv Yergensen             =  -0.50      235  |   -1.73 2861 |   +1.23  592 |   -4.34 1923 |  Pacific
1874  Aina Grane Torres         =  -0.50      217  |   -0.95 2389 |   +0.46 1178 |   -5.16 1996 |  Boston U.
1875  Karis Finley              =  -0.50      226  |   -0.92 2373 |   +0.42 1214 |   -2.67 1748 |  Drake
1876  Ruth Banjoko              =  -0.50      234  |   +0.20 1412 |   -0.70 2293 |  -13.06 2534 |  Ark.-Pine Bluff
1877  Maria Sánchez Pitarch     =  -0.50      336  |   +0.04 1524 |   -0.55 2153 |   -6.38 2091 |  Canisius
1878  Emily Bratton             =  -0.50      295  |   +0.22 1391 |   -0.72 2315 |   +1.28 1389 |  Marshall
1879  Salese Blow               =  -0.50      145  |   +0.51 1167 |   -1.01 2546 |   +1.68 1355 |  Texas A&M
1880  Avery Mier                =  -0.51      126  |   -0.95 2386 |   +0.44 1193 |   -4.65 1952 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Hannah Coons              =  -0.51      210  |   +0.56 1118 |   -1.07 2602 |  -10.84 2394 |  Oral Roberts
1882  Peyton Hill               =  -0.51      381  |   +0.76  950 |   -1.26 2726 |  -10.85 2395 |  Eastern Mich.
1883  Audrey Shindelar          =  -0.51      288  |   +0.53 1144 |   -1.04 2577 |   -4.45 1929 |  South Dakota St.
1884  Brooke Murrell            =  -0.52      298  |   -0.49 2001 |   -0.02 1655 |   -9.97 2329 |  Denver
1885  Stephany Goncalves        =  -0.52      278  |   -0.60 2126 |   +0.09 1535 |   -4.52 1942 |  Tarleton St.
1886  Esther Kursite            =  -0.52      252  |   -0.53 2045 |   +0.01 1627 |  -11.48 2447 |  South Alabama
1887  Kayanna Cox               =  -0.52      304  |   +0.77  937 |   -1.29 2739 |   -2.51 1726 |  UIW
1888  Mya Wardle                =  -0.52      509  |   -1.74 2869 |   +1.22  598 |   -3.36 1823 |  Bradley
1889  Kate Schat                =  -0.53      228  |   +0.32 1322 |   -0.84 2419 |   -2.99 1782 |  Santa Clara
1890  D'Myjah Bolds             =  -0.53      447  |   +1.41  604 |   -1.94 2997 |   -0.36 1548 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Anaya Harris              =  -0.53      184  |   -0.07 1638 |   -0.45 2060 |   -2.70 1753 |  Marshall
1892  Izzy Adams                =  -0.53      353  |   -0.38 1919 |   -0.15 1800 |   +4.49 1121 |  Bryant
1893  Enjulina Gonzalez         =  -0.53      379  |   +0.93  850 |   -1.46 2829 |  -14.22 2586 |  Penn St.
1894  Miyah Brown               =  -0.54      390  |   -0.22 1773 |   -0.32 1927 |   +7.95  840 |  UIC
1895  Shaneka Campbell          =  -0.54      127  |   +0.46 1211 |   -0.99 2533 |   +1.89 1332 |  Richmond
1896  Jalei Pillow              =  -0.54      344  |   +1.39  616 |   -1.93 2993 |   -5.57 2024 |  FGCU
1897  Cristina Jones            =  -0.54      419  |   +0.71  992 |   -1.25 2722 |   -0.10 1521 |  Seattle U
1898  Ashley Garner             =  -0.54      277  |   -0.50 2006 |   -0.04 1686 |   -0.11 1522 |  UAB
1899  Malvina Haziri            =  -0.55      237  |   -0.29 1840 |   -0.26 1886 |   -5.99 2050 |  Washington St.
1900  Norah Moo                 =  -0.55      319  |   -0.04 1613 |   -0.52 2124 |   -2.85 1766 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Taylor Derkack            =  -0.55      172  |   -0.11 1670 |   -0.45 2052 |   -1.70 1667 |  Massachusetts
1902  Madison Hurta             =  -0.55      148  |   +0.65 1049 |   -1.20 2693 |   -4.86 1969 |  Houston Christian
1903  Ashlynn Chlarson          =  -0.55      179  |   -0.39 1926 |   -0.16 1806 |   +2.27 1305 |  Grand Canyon
1904  Kyndall Hunter            =  -0.55      481  |   +0.59 1099 |   -1.15 2660 |   +5.32 1042 |  Purdue
1905  Quinn Boettinger          =  -0.55      226  |   -0.30 1861 |   -0.25 1878 |   -8.51 2243 |  Navy
1906  Sarah Deng                =  -0.56      253  |   -0.89 2353 |   +0.34 1291 |   +0.11 1500 |  LMU (CA)
1907  Mackenzie Wright-Rawls    =  -0.56      282  |   -0.99 2411 |   +0.43 1205 |   +1.76 1345 |  NJIT
1908  Maya Thompson             =  -0.56      177  |   +1.36  635 |   -1.92 2990 |   -6.32 2084 |  New Mexico
1909  Anja Ekstrom              =  -0.56      173  |   +1.04  783 |   -1.60 2879 |   -8.78 2256 |  McNeese
1910  Maya Chocano              =  -0.56      163  |   -0.71 2216 |   +0.14 1489 |   -2.24 1711 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Lorena Awou               =  -0.56      128  |   +0.09 1486 |   -0.65 2245 |  +19.02  334 |  Baylor
1912  Quinn Vice                =  -0.57      317  |   -0.08 1641 |   -0.49 2104 |   -5.23 2002 |  Drake
1913  Tiarna Chambers-Desmond   =  -0.57      173  |   -0.85 2324 |   +0.29 1349 |   -3.75 1860 |  UNC Greensboro
1914  SaBreya Monsanto          =  -0.57      160  |   -1.39 2674 |   +0.82  865 |   -1.35 1632 |  ETSU
1915  Jesstynie Scott           =  -0.57      339  |   -0.84 2314 |   +0.27 1365 |   -4.32 1917 |  Longwood
1916  Brooke Winchester         =  -0.57      289  |   -0.73 2233 |   +0.16 1477 |   -7.49 2181 |  North Florida
1917  Grace Sundback            =  -0.58      196  |   -0.52 2034 |   -0.05 1699 |   -0.81 1587 |  Siena
1918  Nevaeh Scott              =  -0.58      441  |   -0.09 1655 |   -0.49 2100 |   -8.98 2266 |  ULM
1919  Linda Amaning             =  -0.58      222  |   -0.52 2040 |   -0.05 1702 |   -2.86 1767 |  Central Ark.
1920  Lily Graves               =  -0.58      189  |   -1.19 2561 |   +0.61 1050 |   -7.92 2208 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Brianna Byars             =  -0.58      578  |   +0.34 1302 |   -0.92 2484 |   +1.23 1398 |  Georgetown
1922  Indya Davis               =  -0.58      276  |   -1.19 2560 |   +0.61 1059 |  -19.58 2829 |  Central Mich.
1923  Ella Wickstrom            =  -0.59      255  |   -0.39 1924 |   -0.20 1837 |   -6.80 2118 |  Buffalo
1924  Ava Renninger             =  -0.59      155  |   +0.86  887 |   -1.45 2824 |   +0.68 1439 |  Towson
1925  Madyson Elliott           =  -0.59      223  |   -0.00 1570 |   -0.59 2187 |  -12.34 2493 |  Kennesaw St.
1926  Maiesha Washington        =  -0.59      216  |   -1.79 2903 |   +1.20  610 |   +0.19 1492 |  Missouri St.
1927  Crystal Hardy             =  -0.59      121  |   -1.30 2623 |   +0.71  956 |   -8.96 2263 |  N.C. A&T
1928  Torie Sevier              =  -0.59      115  |   +0.13 1460 |   -0.72 2314 |   -1.05 1604 |  East Texas A&M
1929  Eanae Dagons              =  -0.59      428  |   -0.57 2088 |   -0.03 1660 |   -4.32 1918 |  Indiana St.
1930  Abbey Vallance            =  -0.59      193  |   -2.36 3099 |   +1.77  324 |   -4.47 1934 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Kendall Barnes            =  -0.59      142  |   -0.69 2201 |   +0.09 1528 |   -6.30 2080 |  Milwaukee
1932  Mya Hamilton              =  -0.60      203  |   -0.43 1952 |   -0.17 1814 |   -6.20 2068 |  Winthrop
1933  Allyson Ferguson          =  -0.60      196  |   -0.99 2413 |   +0.40 1239 |   -4.46 1932 |  Arkansas St.
1934  Mallory McQuietor         =  -0.60      286  |   +0.39 1263 |   -0.99 2529 |   -9.84 2317 |  Denver
1935  Cyriah Griffin            =  -0.60      254  |   -0.97 2398 |   +0.37 1265 |   +3.00 1242 |  VCU
1936  Ellie Richardson          =  -0.60      259  |   +0.27 1354 |   -0.88 2456 |   +5.08 1062 |  Western Caro.
1937  Alaina Dadzie             =  -0.61      122  |   +0.61 1085 |   -1.22 2709 |   -2.62 1737 |  Bucknell
1938  Shaena Brew               =  -0.61      323  |   +0.53 1152 |   -1.14 2656 |   -9.86 2320 |  Akron
1939  Laura Molnárová           =  -0.61      121  |   +0.17 1427 |   -0.79 2371 |  -18.65 2797 |  LIU
1940  Keelie O'Hollaren         =  -0.61      421  |   -0.39 1928 |   -0.22 1854 |   +0.17 1496 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Mason Quinn               =  -0.61      301  |   +0.47 1196 |   -1.09 2612 |   +1.20 1402 |  Boise St.
1942  Jami Hill                 =  -0.61      259  |   +0.57 1115 |   -1.19 2686 |  +10.35  674 |  Pittsburgh
1943  Ineivi Plata              =  -0.62      209  |   -0.14 1704 |   -0.48 2089 |  -17.69 2752 |  Saint Peter's
1944  Alexandra Cummins         =  -0.62      334  |   +0.30 1334 |   -0.92 2485 |   +0.64 1443 |  UC San Diego
1945  Jade Rucker               =  -0.62      237  |   -1.72 2857 |   +1.10  674 |   +0.25 1486 |  Austin Peay
1946  Maddie Fitzpatrick        =  -0.62      445  |   -0.50 2005 |   -0.12 1766 |   -7.94 2209 |  Maine
1947  Katka Sediva              =  -0.62      147  |   -0.66 2177 |   +0.04 1586 |   +2.08 1321 |  Purdue
1948  Zia-Daye Anderson         =  -0.62      398  |   +0.81  918 |   -1.43 2811 |   +2.22 1312 |  Boise St.
1949  Claudia Clement Marsan    =  -0.62      132  |   +0.27 1357 |   -0.90 2465 |   -4.94 1977 |  Marist
1950  Camille Wiley             =  -0.63      118  |   -1.02 2429 |   +0.39 1242 |  -24.16 2983 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Diamond Hunter            =  -0.63      114  |   -1.26 2610 |   +0.63 1029 |  -31.55 3122 |  Southern U.
1952  Breaunna Ward             =  -0.63      156  |   -1.32 2637 |   +0.70  971 |   -1.19 1623 |  FIU
1953  Nia Chima                 =  -0.63      286  |   -0.70 2210 |   +0.07 1557 |   -0.72 1575 |  UMass Lowell
1954  Janyah Bohanon            =  -0.64      390  |   +0.22 1393 |   -0.85 2431 |  -14.73 2613 |  Eastern Ill.
1955  Jordan Thomas             =  -0.64      194  |   -0.11 1675 |   -0.52 2133 |   +9.48  728 |  Georgia
1956  Kat Righeimer             =  -0.64      176  |   +2.29  289 |   -2.93 3181 |   -1.08 1608 |  Northwestern
1957  Naia Tanuvasa             =  -0.64      255  |   -0.66 2175 |   +0.02 1613 |   -0.33 1545 |  Utah Valley
1958  Nadia Bernard             =  -0.64      190  |   -0.69 2200 |   +0.04 1585 |   -6.35 2088 |  CSUN
1959  Summah Hanson             =  -0.64      195  |   -1.01 2425 |   +0.37 1267 |   +1.54 1365 |  UC Irvine
1960  Aoibhe Gormley            =  -0.64      146  |   -0.12 1683 |   -0.53 2136 |   -4.19 1904 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Kennedy Hall              =  -0.65      146  |   -0.01 1588 |   -0.63 2227 |   -3.93 1877 |  Hampton
1962  Tiani Ellison             =  -0.65      231  |   -0.53 2049 |   -0.11 1759 |   -2.79 1760 |  Central Ark.
1963  Lauren Miller             =  -0.65      106  |   +0.63 1070 |   -1.28 2735 |   -4.90 1972 |  SIUE
1964  Brooklyn Vaughn           =  -0.65      391  |   +0.11 1472 |   -0.76 2345 |   -8.62 2247 |  Loyola Chicago
1965  Kam'Ren Rhodes            =  -0.65      144  |   +0.26 1365 |   -0.91 2477 |  -11.00 2407 |  Akron
1966  Fernanda Ovalle           =  -0.65      347  |   -0.27 1824 |   -0.38 1984 |  -10.60 2376 |  Eastern Mich.
1967  A'Maya Holton             =  -0.65      275  |   -0.03 1608 |   -0.62 2219 |   -5.99 2048 |  UIW
1968  Peyton Jones              =  -0.66      287  |   -0.41 1941 |   -0.25 1875 |   +6.44  952 |  Utah
1969  Hannah Moss               =  -0.66      231  |   -0.02 1594 |   -0.64 2239 |   +5.05 1066 |  Western Caro.
1970  MELONEY.THAMES            =  -0.66      354  |   -0.23 1784 |   -0.43 2042 |   +4.03 1160 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Carolina Williams         =  -0.66      327  |   -1.42 2690 |   +0.75  918 |   +3.71 1181 |  New Hampshire
1972  Shirel Nahum              =  -0.67      294  |   -0.05 1621 |   -0.62 2217 |   +3.35 1205 |  UC Irvine
1973  Helena Keane              =  -0.67      154  |   -0.83 2309 |   +0.16 1473 |   +2.66 1272 |  Yale
1974  Madison Ohm               =  -0.67      379  |   -0.00 1568 |   -0.67 2262 |   -4.95 1978 |  Marist
1975  Mallory Heise             =  -0.67      112  |   -1.85 2931 |   +1.18  624 |   -3.93 1876 |  St. Bonaventure
1976  Kayte-Madison Bjornstad   =  -0.67      292  |   +0.09 1482 |   -0.76 2352 |   -8.73 2253 |  Samford
1977  Aniya Hubbard             =  -0.67      398  |   +0.25 1377 |   -0.92 2483 |   -6.31 2081 |  Troy
1978  Ella Corry                =  -0.68      342  |   +0.35 1295 |   -1.02 2561 |   -7.25 2160 |  Buffalo
1979  Denver Carlton            =  -0.68      210  |   -0.60 2118 |   -0.09 1735 |   +0.66 1441 |  William & Mary
1980  Jasmine Nivar             =  -0.69      205  |   -0.62 2140 |   -0.06 1711 |   +3.08 1236 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Destinee Salgado          =  -0.69      155  |   -0.11 1669 |   -0.58 2183 |   -2.64 1742 |  Charlotte
1982  Camille Nesmith           =  -0.69      162  |   -1.03 2440 |   +0.34 1293 |   +4.73 1099 |  SMU
1983  Yves Cox                  =  -0.69      152  |   -0.27 1820 |   -0.43 2029 |   -9.06 2270 |  N.C. A&T
1984  Layla Gold                =  -0.70      275  |   -1.03 2442 |   +0.34 1296 |  -12.27 2488 |  Oakland
1985  Lili Harrison             =  -0.70      147  |   -1.12 2519 |   +0.42 1215 |   -5.45 2015 |  Wichita St.
1986  Amaya Harris              =  -0.70      354  |   -0.49 1998 |   -0.20 1843 |  -15.61 2655 |  N.C. Central
1987  Marley Long               =  -0.70      183  |   -0.36 1905 |   -0.34 1943 |   -1.12 1613 |  William & Mary
1988  Maeve McErlane            =  -0.70      111  |   -0.95 2385 |   +0.25 1392 |   +5.81  999 |  Colorado
1989  Evelyn Shane              =  -0.70      345  |   +1.39  622 |   -2.09 3040 |   -2.09 1698 |  Saint Louis
1990  Leyla Minor               =  -0.70      294  |   -0.73 2236 |   +0.03 1599 |   -3.63 1847 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Cate MacDonald            =  -0.70      368  |   +0.27 1359 |   -0.97 2521 |   -5.63 2028 |  Dartmouth
1992  Arynn Finley              =  -0.70      240  |   -1.20 2571 |   +0.50 1135 |   -1.78 1678 |  Arizona
1993  Preslee Hartsock          =  -0.70      292  |   -0.17 1728 |   -0.54 2142 |  -11.04 2409 |  Oral Roberts
1994  Mirembe Twehamye Montanan =  -0.71      303  |   +0.74  967 |   -1.44 2818 |  -14.36 2593 |  Utah St.
1995  Paige Engels              =  -0.71      196  |   -0.44 1959 |   -0.27 1891 |   -8.76 2255 |  Cornell
1996  Xai Whitfield             =  -0.71      325  |   -0.23 1786 |   -0.48 2088 |   -2.95 1775 |  Middle Tenn.
1997  Amelia Raidaveta          =  -0.71      107  |   -0.30 1864 |   -0.40 2008 |   -6.52 2096 |  Nevada
1998  Liv Collins               =  -0.71      147  |   -0.45 1975 |   -0.26 1883 |  -17.97 2764 |  Portland St.
1999  Jocelyn Tate              =  -0.71      222  |   -1.04 2447 |   +0.33 1310 |  -29.75 3103 |  Southern U.
2000  Kyraha Parnell            =  -0.72      155  |   -0.40 1934 |   -0.31 1924 |   +2.90 1247 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Gabriella Morales         =  -0.72      120  |   -0.29 1850 |   -0.43 2037 |  -10.35 2361 |  Jacksonville St.
2002  Mya Nicholson             =  -0.73      280  |   -1.03 2439 |   +0.30 1336 |  -10.34 2358 |  UNI
2003  Micaela Carter            =  -0.73      422  |   +0.48 1192 |   -1.21 2699 |   -8.50 2242 |  Kansas City
2004  Giselle Grant             =  -0.73      180  |   -1.61 2803 |   +0.88  831 |   -1.30 1628 |  Iona
2005  Haeli Tart                =  -0.73      168  |   -1.06 2470 |   +0.33 1306 |   +0.21 1489 |  Southern Ill.
2006  Izzy McPherson            =  -0.73      393  |   -1.52 2753 |   +0.78  892 |   +5.30 1045 |  Chattanooga
2007  Chanel Ndi                =  -0.74      150  |   -0.43 1953 |   -0.31 1923 |  -11.52 2451 |  Col. of Charleston
2008  Chloe Gannon              =  -0.74      272  |   +0.07 1496 |   -0.82 2388 |   -7.00 2135 |  Southern Ind.
2009  Tasha Chudy               =  -0.75      206  |   +0.88  877 |   -1.63 2893 |  -13.83 2564 |  Lafayette
2010  Kamryn McLaurin           =  -0.76      267  |   -0.90 2354 |   +0.14 1494 |  -15.09 2630 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Antil Snoddy              =  -0.76      198  |   +0.07 1506 |   -0.83 2402 |   +1.56 1364 |  Missouri St.
2012  Sydney White              =  -0.77      296  |   -0.30 1854 |   -0.47 2082 |   -1.76 1674 |  Weber St.
2013  Laila Tull                =  -0.77      199  |   -0.67 2186 |   -0.09 1740 |  -19.55 2826 |  Gardner-Webb
2014  Emilie Brzoňová           =  -0.77      154  |   -0.58 2109 |   -0.18 1823 |   +1.11 1410 |  Virginia
2015  Paris Lauro               =  -0.77      163  |   +0.53 1147 |   -1.30 2746 |   -3.44 1833 |  Weber St.
2016  Rosa Smith                =  -0.77      303  |   -0.89 2350 |   +0.12 1509 |   +0.69 1437 |  UC San Diego
2017  MADDIE.LEACH              =  -0.77      208  |   -0.22 1772 |   -0.55 2160 |   +6.23  970 |  James Madison
2018  Alex Newson               =  -0.77      313  |   -0.03 1606 |   -0.74 2332 |   +9.10  752 |  Rhode Island
2019  Keandra Koorits           =  -0.77      201  |   +0.04 1532 |   -0.81 2382 |   +0.58 1450 |  Pepperdine
2020  Miya Giles-Jones          =  -0.78      215  |   -0.74 2243 |   -0.04 1675 |  -13.71 2559 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Jade Clack                =  -0.78      332  |   -0.21 1765 |   -0.57 2167 |   +9.82  707 |  Tulsa
2022  Brenna Burk               =  -0.78      299  |   -0.37 1917 |   -0.41 2010 |  -13.16 2537 |  Little Rock
2023  Shakirah Edwards          =  -0.78      327  |   -0.87 2337 |   +0.09 1533 |   -7.22 2158 |  Troy
2024  N'Kiyah Burge             =  -0.78      168  |   -0.22 1782 |   -0.56 2164 |   -5.52 2019 |  UIW
2025  Somah Kamara              =  -0.78      423  |   -0.43 1956 |   -0.35 1956 |  -12.77 2528 |  Tennessee St.
2026  Chloe Chard Peloquin      =  -0.79      142  |   -0.76 2258 |   -0.03 1663 |  -19.83 2842 |  UT Martin
2027  Sinaya Gibson             =  -0.79      107  |   -0.75 2257 |   -0.03 1667 |   -9.35 2295 |  West Florida
2028  Josie Agnew               =  -0.79      349  |   -1.20 2569 |   +0.41 1228 |   +0.73 1435 |  California Baptist
2029  Elizaveta Filchagina      =  -0.79      120  |   -0.34 1881 |   -0.46 2062 |   -9.33 2291 |  Washington St.
2030  MD Ntambue                =  -0.79      432  |   -1.08 2487 |   +0.28 1352 |   -9.46 2301 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Rory Conboy               =  -0.80      152  |   -0.56 2074 |   -0.24 1872 |   -7.47 2178 |  SIUE
2032  Denver Anderson           =  -0.80      271  |   -0.64 2152 |   -0.17 1808 |   -5.02 1982 |  Southern Utah
2033  Jelena Savic              =  -0.80      216  |   -1.20 2567 |   +0.39 1241 |   +2.68 1266 |  Sacramento St.
2034  Amiyah Reynolds           =  -0.81      226  |   -0.92 2375 |   +0.12 1510 |   -4.86 1968 |  UT Arlington
2035  Idaysia Mercer            =  -0.81      266  |   -0.13 1699 |   -0.68 2269 |   -3.50 1839 |  Longwood
2036  Anna McCarn               =  -0.81      204  |   -1.72 2860 |   +0.91  808 |  -10.41 2365 |  Lindenwood
2037  Emma Pique                =  -0.81      181  |   -2.04 3008 |   +1.23  593 |   +8.82  777 |  Texas St.
2038  Mearah Whitehead          =  -0.81      343  |   +0.30 1335 |   -1.12 2637 |   -9.09 2272 |  Wofford
2039  Mackenzie Blackford       =  -0.82      327  |   -0.53 2042 |   -0.29 1908 |   -3.30 1814 |  Robert Morris
2040  Jenna Twedt               =  -0.82      292  |   +0.53 1143 |   -1.35 2772 |  -12.06 2479 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Aina Perez Mesquida       =  -0.82      267  |   -0.78 2271 |   -0.04 1679 |   +1.61 1360 |  Rider
2042  Hilary Fuller             =  -0.83      138  |   -0.59 2111 |   -0.24 1871 |   +1.72 1350 |  Oregon
2043  Morgan Borgstadt          =  -0.83      293  |   -2.24 3077 |   +1.41  493 |   -4.54 1944 |  UIW
2044  Amiyah Donaldson          =  -0.83      161  |   -1.81 2916 |   +0.98  754 |   -3.98 1882 |  Hampton
2045  Dagny Slomack             =  -0.83      214  |   -0.35 1901 |   -0.48 2087 |   +2.86 1251 |  UMBC
2046  Sydney-James Desroches    =  -0.83      304  |   -1.07 2476 |   +0.24 1405 |   +1.87 1334 |  ETSU
2047  Niylia Wilkins            =  -0.83      216  |   -0.16 1726 |   -0.67 2261 |  -18.74 2804 |  Norfolk St.
2048  Alex Brown                =  -0.83      160  |   -1.07 2478 |   +0.24 1401 |   -2.11 1703 |  Stony Brook
2049  Skylar Durley             =  -0.83      279  |   -0.25 1804 |   -0.58 2179 |  -14.05 2574 |  Penn St.
2050  Lauren Wright             =  -0.83      210  |   -0.91 2366 |   +0.08 1545 |   -9.86 2319 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Autumn McCall             =  -0.83      224  |   -0.87 2335 |   +0.03 1597 |   -5.16 1997 |  St. Thomas (MN)
2052  Lianna Baxter             =  -0.84      199  |   -1.12 2521 |   +0.29 1348 |   -5.35 2007 |  Oakland
2053  Kourtney Grossman         =  -0.84      283  |   -0.81 2293 |   -0.03 1668 |   +4.62 1108 |  Eastern Wash.
2054  Zanai Barnett-Gay         =  -0.84      361  |   -0.01 1579 |   -0.83 2409 |   -5.19 2000 |  Navy
2055  Jaida Mcdonald            =  -0.84      196  |   -1.39 2676 |   +0.55 1098 |  -10.12 2339 |  Old Dominion
2056  Grace O'Gara              =  -0.84      461  |   +0.47 1198 |   -1.31 2753 |   -0.29 1541 |  West Ga.
2057  Mahaila Harrison          =  -0.84      392  |   -0.01 1589 |   -0.83 2404 |   -7.26 2161 |  Nevada
2058  Ariana Meriedy            =  -0.84      216  |   -0.27 1826 |   -0.57 2172 |   -4.09 1888 |  Temple
2059  Parris Parham             =  -0.85      399  |   -0.92 2368 |   +0.07 1558 |   -0.13 1525 |  West Ga.
2060  Toni Smith                =  -0.85      124  |   +0.02 1543 |   -0.87 2450 |  -12.05 2478 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Trinity Massenberg        =  -0.85      233  |   -0.57 2091 |   -0.28 1898 |   -0.04 1517 |  George Mason
2062  Teaira Kelley             =  -0.85      395  |   -0.26 1817 |   -0.59 2186 |  -11.99 2475 |  New Haven
2063  Kenleigh Woods            =  -0.86      310  |   -0.55 2070 |   -0.30 1919 |   -0.76 1583 |  Eastern Ky.
2064  Kira-May Filemu           =  -0.86      295  |   -0.34 1886 |   -0.52 2127 |   -5.99 2049 |  CSUN
2065  Hailey Chiles             =  -0.86      124  |   -1.05 2454 |   +0.19 1449 |   -6.77 2116 |  Ga. Southern
2066  T'yana Todd               =  -0.86      330  |   +0.73  972 |   -1.59 2877 |   +1.97 1330 |  Grand Canyon
2067  Maci Hess                 =  -0.87      115  |   -0.90 2356 |   +0.03 1598 |  -14.57 2601 |  Utah Tech
2068  Deena Holmes              =  -0.87      132  |   -0.17 1735 |   -0.69 2287 |  -20.15 2852 |  Southeastern La.
2069  Zamyra Goode              =  -0.87      150  |   -0.21 1763 |   -0.66 2252 |   -1.20 1624 |  North Ala.
2070  Braylee Winfrey           =  -0.87      337  |   +0.29 1344 |   -1.17 2676 |   -5.51 2017 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Drew Alexander            =  -0.87      113  |   -0.20 1754 |   -0.68 2268 |  -12.74 2525 |  N.C. A&T
2072  Alanna Tatum              =  -0.88      164  |   -0.96 2391 |   +0.08 1542 |   -2.04 1694 |  ETSU
2073  Daria Shishkina           =  -0.88      379  |   -0.75 2255 |   -0.13 1773 |   -4.18 1902 |  UAlbany
2074  Grace Koepke              =  -0.88      198  |   -1.08 2488 |   +0.20 1435 |  -13.63 2555 |  American
2075  Sania Richardson          =  -0.88      374  |   -0.79 2279 |   -0.09 1738 |   +1.32 1387 |  Auburn
2076  Ava Marr                  =  -0.88      348  |   -0.54 2052 |   -0.35 1949 |   +7.79  847 |  Fresno St.
2077  Mia Gestosani             =  -0.89      361  |   -1.41 2688 |   +0.53 1116 |   +1.79 1342 |  NJIT
2078  Anaya Karriem             =  -0.89      184  |   -0.77 2264 |   -0.12 1762 |   -9.55 2302 |  N.C. A&T
2079  Monajah Ford              =  -0.89      433  |   -1.74 2871 |   +0.85  847 |   -6.91 2125 |  South Carolina St.
2080  Silvia Gonzalez           =  -0.90      352  |   +0.07 1492 |   -0.97 2517 |   -2.10 1702 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Anna Hamilton             =  -0.90      348  |   -0.51 2019 |   -0.38 1988 |  -17.70 2753 |  Northern Ky.
2082  Nuria Ausaverri           =  -0.90      114  |   -0.42 1950 |   -0.48 2084 |   -0.26 1538 |  Boston College
2083  Grace O'Sullivan          =  -0.90      318  |   +0.41 1242 |   -1.31 2752 |   +1.63 1357 |  Princeton
2084  Rebecca Moors             =  -0.91      303  |   -0.27 1819 |   -0.64 2240 |   -7.17 2152 |  Hawaii
2085  Alexis Riggs              =  -0.91      142  |   -0.52 2036 |   -0.39 1993 |   -4.66 1954 |  VCU
2086  Maxine Sutisna            =  -0.91      150  |   +0.25 1376 |   -1.16 2668 |   -6.40 2092 |  Cal St. Fullerton
2087  Johlana Tatum             =  -0.91      167  |   -1.34 2647 |   +0.43 1208 |  -20.16 2854 |  Grambling
2088  Rania Curry               =  -0.91      161  |   -0.55 2063 |   -0.37 1969 |   -9.78 2314 |  N.C. A&T
2089  Amaya Lacy                =  -0.92      110  |   -1.00 2418 |   +0.08 1540 |   -7.17 2153 |  Wichita St.
2090  Rylee Bess                =  -0.92      381  |   -1.31 2625 |   +0.38 1252 |   +2.83 1256 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Sydnie Rodriguez          =  -0.93      334  |   -0.07 1634 |   -0.86 2434 |   -8.67 2249 |  San Jose St.
2092  Addison Godby             =  -0.93      299  |   -1.76 2887 |   +0.84  858 |  -14.00 2571 |  Stetson
2093  Tess Wiczek               =  -0.93      306  |   +1.16  722 |   -2.09 3041 |  -10.35 2360 |  Lipscomb
2094  Emma Bryant               =  -0.93      118  |   -2.05 3013 |   +1.12  663 |   -4.58 1946 |  Idaho St.
2095  Samari Bankhead           =  -0.93      308  |   +1.59  522 |   -2.52 3127 |   -2.13 1705 |  Seton Hall
2096  Mame Kane                 =  -0.93      162  |   -1.14 2526 |   +0.20 1432 |  -28.24 3081 |  Texas Southern
2097  Kaylyn Lelie              =  -0.93      172  |   -0.96 2393 |   +0.03 1606 |  -22.10 2913 |  Bellarmine
2098  Mya Cotto                 =  -0.93      367  |   -1.58 2780 |   +0.64 1022 |  -14.97 2622 |  Little Rock
2099  Cherish Haywood           =  -0.94      297  |   -0.71 2217 |   -0.23 1863 |   -5.55 2022 |  Radford
2100  Magda Freire              =  -0.94      227  |   -0.07 1629 |   -0.88 2452 |  -10.51 2370 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Peyton Bradley            =  -0.94      303  |   +0.50 1171 |   -1.45 2822 |   -0.78 1584 |  UAB
2102  Lilah Turnbull            =  -0.95      226  |   -1.94 2969 |   +0.99  749 |  -21.41 2897 |  Central Mich.
2103  Cristina Sánchez Cerqueir =  -0.95      290  |   -1.80 2910 |   +0.85  842 |  -10.54 2373 |  San Jose St.
2104  Angelina Pelayo           =  -0.95      170  |   -0.68 2196 |   -0.27 1888 |  -11.24 2426 |  Wofford
2105  Emaya Lewis               =  -0.95      106  |   -0.01 1583 |   -0.94 2504 |  -19.59 2830 |  Kennesaw St.
2106  Gianna Nichols            =  -0.95      360  |   +0.06 1517 |   -1.01 2541 |  -14.68 2608 |  Le Moyne
2107  Colleena Bryant           =  -0.95      199  |   +1.00  804 |   -1.96 3002 |   -8.41 2236 |  Detroit Mercy
2108  Ava Markowski             =  -0.95      283  |   -0.09 1656 |   -0.86 2439 |  -11.80 2470 |  Omaha
2109  Tuana Coskun              =  -0.96      353  |   -0.98 2406 |   +0.03 1604 |   -2.66 1744 |  East Carolina
2110  Ella Kreuzer              =  -0.96      276  |   +0.03 1538 |   -0.99 2528 |   -3.76 1863 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Natalia Hall-Rosa         =  -0.96      111  |   +0.16 1438 |   -1.12 2636 |   -2.87 1769 |  Boston College
2112  Cristina Osazuwa          =  -0.96      181  |   -0.74 2242 |   -0.22 1858 |   +4.35 1139 |  Kansas St.
2113  Fantasia James            =  -0.96      217  |   -1.21 2578 |   +0.25 1390 |   -3.01 1786 |  FIU
2114  Mariah Knight             =  -0.96      238  |   -0.32 1870 |   -0.65 2243 |  -15.46 2648 |  Georgia St.
2115  Peyton Hoblock            =  -0.97      203  |   -1.23 2586 |   +0.26 1370 |   -6.62 2102 |  Dartmouth
2116  Carol Silva               =  -0.97      323  |   +0.09 1487 |   -1.05 2585 |   -2.63 1740 |  Bowling Green
2117  Kennedi Alexander         =  -0.97      326  |   -0.12 1691 |   -0.84 2421 |   -4.39 1926 |  Lamar University
2118  Senoj Jones               =  -0.97      375  |   -0.95 2387 |   -0.02 1652 |  -14.28 2588 |  Little Rock
2119  Jayleen Jones             =  -0.97      304  |   +0.11 1470 |   -1.09 2611 |  -19.27 2817 |  Coppin St.
2120  Ali'a Matavao             =  -0.98      139  |   -1.93 2960 |   +0.95  776 |   -3.38 1826 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Brooklin Dailey           =  -0.98      367  |   -0.93 2376 |   -0.05 1695 |   -3.43 1829 |  Drake
2122  Haley Walker              =  -0.98      165  |   +0.10 1480 |   -1.08 2606 |   -2.80 1761 |  Fla. Atlantic
2123  Madison Bob               =  -0.98      279  |   +0.14 1459 |   -1.12 2639 |   -0.38 1550 |  George Mason
2124  Kenaya Klintman           =  -0.99      393  |   -0.41 1938 |   -0.58 2177 |  -12.53 2513 |  Georgia St.
2125  Cam Ward                  =  -0.99      279  |   +0.53 1145 |   -1.52 2852 |   -7.58 2188 |  Jacksonville St.
2126  Mydrea Moore              =  -0.99      311  |   -0.96 2394 |   -0.02 1658 |  -12.34 2494 |  CSU Bakersfield
2127  Monet Witherspoon         =  -0.99      119  |   -0.87 2338 |   -0.12 1761 |   -8.83 2258 |  Brown
2128  Sophia Pearl              =  -0.99      404  |   +0.12 1466 |   -1.11 2630 |   +4.67 1102 |  Furman
2129  Reese Downey              =  -1.00      419  |   -2.05 3014 |   +1.05  709 |   -9.17 2277 |  FDU
2130  Alex Pirog                =  -1.00      242  |   -1.41 2686 |   +0.41 1226 |   -5.48 2016 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Jorynn Ross               =  -1.00      145  |   -0.54 2057 |   -0.46 2064 |   +1.16 1407 |  Houston
2132  Mia Gaines                =  -1.00      149  |   -1.25 2607 |   +0.25 1393 |   -1.62 1658 |  Southern Ill.
2133  Rayne Wright              =  -1.00      231  |   +0.58 1110 |   -1.58 2874 |   +4.15 1153 |  Richmond
2134  Karis Thomas              =  -1.00      329  |   -0.46 1979 |   -0.54 2149 |   -2.63 1739 |  Purdue Fort Wayne
2135  Gracyn Gilliard           =  -1.01      202  |   -0.81 2294 |   -0.20 1839 |  -14.21 2585 |  Stanford
2136  Tiauna King               =  -1.01      285  |   -0.56 2082 |   -0.45 2050 |   -6.22 2071 |  Troy
2137  Anja Djukic               =  -1.01      275  |   -0.82 2303 |   -0.19 1829 |   -6.25 2074 |  Coastal Carolina
2138  Aminata Sowe              =  -1.01      374  |   -0.26 1809 |   -0.75 2337 |   -4.46 1933 |  Louisiana
2139  Audia Young               =  -1.01      123  |   -0.13 1692 |   -0.88 2458 |   -7.35 2167 |  Charlotte
2140  Trinity Vance             =  -1.01      271  |   +0.44 1217 |   -1.45 2826 |   -6.19 2066 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Ryiah Wilson              =  -1.01      218  |   -1.38 2666 |   +0.37 1269 |   -7.94 2210 |  Winthrop
2142  Dylan Philip              =  -1.02      161  |   -0.84 2316 |   -0.18 1816 |   -6.20 2070 |  Montana St.
2143  Jarahle Daniels           =  -1.02      319  |   -1.75 2874 |   +0.73  940 |   -4.23 1907 |  Bethune-Cookman
2144  Maya Robinson             =  -1.02      115  |   -0.80 2282 |   -0.23 1859 |  -11.63 2461 |  Winthrop
2145  Petra Bozan               =  -1.02      370  |   +0.14 1457 |   -1.16 2673 |  -14.66 2607 |  Penn St.
2146  Alyssa Bartlett           =  -1.03      182  |   -1.34 2641 |   +0.31 1327 |   -3.83 1873 |  South Dakota
2147  Asianae Nicholson         =  -1.03      207  |   -1.14 2530 |   +0.11 1513 |  -23.54 2966 |  Alabama A&M
2148  Ema Karim                 =  -1.03      269  |   -0.19 1743 |   -0.85 2422 |   -0.15 1527 |  Hofstra
2149  Taylor Smith              =  -1.04      345  |   -0.17 1731 |   -0.87 2445 |   -1.90 1682 |  Gonzaga
2150  Kennedy Lee               =  -1.04      214  |   -1.29 2619 |   +0.26 1375 |   -0.52 1558 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Sophia Dignadice          =  -1.04      120  |   +0.48 1189 |   -1.52 2853 |  -12.36 2498 |  CSUN
2152  Mildred Dibua             =  -1.04      338  |   -1.24 2601 |   +0.20 1433 |   -2.67 1749 |  East Carolina
2153  Hildur Gunnsteinsdóttir   =  -1.04      275  |   -0.35 1890 |   -0.69 2288 |   -6.05 2054 |  Boston U.
2154  Makiah Asidanya           =  -1.04      141  |   -1.11 2511 |   +0.07 1555 |   -1.61 1657 |  UC Irvine
2155  Juju Leroux               =  -1.04      345  |   -0.58 2097 |   -0.46 2074 |   -4.46 1931 |  Fla. Atlantic
2156  Sravya Janapati           =  -1.04      159  |   +0.03 1536 |   -1.07 2605 |   -6.65 2105 |  Brown
2157  Savanna Jones             =  -1.04      203  |   -0.92 2374 |   -0.12 1765 |   +0.85 1423 |  Seton Hall
2158  Kailey Starks             =  -1.05      297  |   -0.13 1695 |   -0.92 2482 |   -3.97 1880 |  Western Mich.
2159  Maleyni Tolliver          =  -1.05      222  |   -0.62 2135 |   -0.43 2038 |  -12.36 2499 |  San Jose St.
2160  Ophir Weintraub           =  -1.05      198  |   -1.86 2937 |   +0.82  867 |  -15.82 2663 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kaylani Polk              =  -1.05      195  |   -0.24 1790 |   -0.81 2385 |  -15.97 2676 |  UC Riverside
2162  Talasia Thomas            =  -1.05      186  |   -0.92 2369 |   -0.14 1783 |  -10.45 2368 |  Kansas City
2163  Kateri Poole              =  -1.05      217  |   -0.73 2237 |   -0.32 1932 |   +7.17  890 |  Arkansas
2164  Gwendlyn McGrew           =  -1.05      334  |   +0.52 1160 |   -1.57 2871 |   -3.99 1883 |  UIW
2165  Maia Rhay                 =  -1.05      168  |   -0.46 1981 |   -0.59 2192 |  -11.16 2421 |  Utah Tech
2166  Arionna Patterson         =  -1.06      212  |   -0.15 1715 |   -0.91 2476 |   -9.15 2275 |  Louisiana
2167  Lucy Aherne               =  -1.06      184  |   -0.78 2270 |   -0.27 1896 |  -15.44 2646 |  Saint Mary's (CA)
2168  Gentry Baldwin            =  -1.06      417  |   -0.04 1617 |   -1.02 2556 |  -12.67 2521 |  Oral Roberts
2169  Tabi Clark                =  -1.06      180  |   -1.38 2665 |   +0.32 1323 |   -4.23 1906 |  Utah Valley
2170  Sanyiah Littlejohn        =  -1.06      141  |   -0.23 1787 |   -0.83 2405 |  -11.31 2432 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Lexi Blue                 =  -1.06      326  |   -0.58 2105 |   -0.48 2096 |   +0.48 1461 |  Northwestern
2172  Saoirse Smart             =  -1.07      164  |   -0.20 1757 |   -0.87 2443 |  -16.61 2702 |  Presbyterian
2173  Jakyra Jackson            =  -1.07      308  |   -0.03 1602 |   -1.04 2579 |  -14.12 2579 |  Ark.-Pine Bluff
2174  Hayden Hearst             =  -1.07      132  |   -0.10 1666 |   -0.97 2514 |   +8.43  807 |  Texas St.
2175  Raimi McCrary             =  -1.07      140  |   -0.47 1984 |   -0.60 2200 |   +4.76 1095 |  Abilene Christian
2176  Taryn Bond                =  -1.07      180  |   -1.30 2622 |   +0.23 1412 |  -11.17 2422 |  Hawaii
2177  Cire Worley               =  -1.08      418  |   -0.79 2280 |   -0.29 1907 |  -18.13 2774 |  Norfolk St.
2178  Zoey Rixter               =  -1.08      231  |   -1.35 2651 |   +0.27 1369 |   -6.08 2057 |  Hampton
2179  Kennedy Herrig            =  -1.08      137  |   -0.12 1686 |   -0.96 2510 |  -12.88 2531 |  Western Ill.
2180  Lea Vukic                 =  -1.08      296  |   -1.80 2908 |   +0.72  955 |   +2.72 1262 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Madison Watts             =  -1.08      334  |   -0.22 1778 |   -0.86 2438 |  -15.18 2634 |  Northern Ariz.
2182  Mya Jones                 =  -1.09      252  |   +0.36 1287 |   -1.45 2823 |   -1.61 1656 |  West Ga.
2183  Gloria Tony               =  -1.09      274  |   -1.03 2441 |   -0.05 1700 |   -5.06 1986 |  UNC Greensboro
2184  Kaila Francis             =  -1.09      139  |   -1.61 2802 |   +0.52 1119 |  -11.91 2473 |  Colgate
2185  Siena Guttadauro          =  -1.09      246  |   +0.96  824 |   -2.05 3028 |   -4.73 1958 |  Weber St.
2186  Kendall Lacoste           =  -1.09      193  |   -1.25 2606 |   +0.16 1474 |  -10.92 2401 |  West Florida
2187  Ni'Rah Clark              =  -1.09      168  |   -0.72 2227 |   -0.37 1975 |  -11.09 2414 |  Eastern Mich.
2188  Danielle Bennett          =  -1.09      165  |   -0.68 2198 |   -0.41 2009 |   -3.74 1858 |  Nicholls
2189  Gabby Scott               =  -1.09      126  |   +0.32 1315 |   -1.41 2802 |   -5.03 1984 |  UMBC
2190  Shyla Montgomery          =  -1.09      433  |   -1.14 2531 |   +0.05 1577 |   -4.16 1899 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Shanaii Gamble            =  -1.09      320  |   -0.82 2305 |   -0.27 1894 |  -20.47 2864 |  Coppin St.
2192  Jade Crook                =  -1.09      256  |   -0.25 1805 |   -0.84 2414 |   +5.42 1034 |  Colorado
2193  Molly Mescall             =  -1.09      181  |   -2.01 2993 |   +0.91  806 |   -7.69 2195 |  Canisius
2194  Aniya Palmer              =  -1.10      165  |   -1.79 2904 |   +0.70  969 |  -16.42 2696 |  Alabama A&M
2195  Olivia Flynn              =  -1.10      253  |   +0.03 1535 |   -1.13 2648 |   -6.92 2127 |  IU Indy
2196  Norah Clark               =  -1.10      368  |   -0.47 1987 |   -0.62 2222 |  -14.28 2589 |  Wyoming
2197  Aaryn Battle              =  -1.10      279  |   -1.75 2875 |   +0.65 1014 |   -6.41 2093 |  Hampton
2198  Isis Johnson-Musah        =  -1.10      237  |   -1.14 2525 |   +0.04 1592 |   -4.29 1913 |  Charlotte
2199  Taliah Martin             =  -1.10      137  |   -0.27 1828 |   -0.83 2401 |  -12.19 2484 |  Troy
2200  Brooke Williams           =  -1.10      110  |   -0.61 2130 |   -0.49 2107 |  -31.12 3117 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Clara Koulibaly           =  -1.10      154  |   -0.80 2286 |   -0.30 1918 |   -5.82 2038 |  Wichita St.
2202  Justus Fitzgerald         =  -1.11      125  |   -1.13 2523 |   +0.03 1608 |   -9.28 2287 |  Hampton
2203  April Edwards             =  -1.11      231  |   -0.45 1971 |   -0.66 2250 |   -4.60 1949 |  Howard
2204  Hannah Griffin            =  -1.11      411  |   -0.50 2010 |   -0.61 2206 |   -7.20 2156 |  Holy Cross
2205  Inés Sotelo Míguez        =  -1.12      492  |   -0.81 2298 |   -0.30 1916 |   -8.69 2250 |  Stanford
2206  LAKIARA ALEXANDER         =  -1.12      358  |   -0.23 1783 |   -0.89 2464 |  -13.62 2554 |  Tennessee St.
2207  Brooklyn Fely             =  -1.12      336  |   -0.14 1707 |   -0.98 2525 |   -5.72 2032 |  Southern Utah
2208  Yaiza Paredes Diaz        =  -1.12      168  |   -1.44 2705 |   +0.32 1322 |   +1.63 1358 |  Southern Ill.
2209  Samaria Taylor            =  -1.12      116  |   -1.10 2503 |   -0.02 1649 |  -28.97 3094 |  Morehead St.
2210  Hayden Kaut               =  -1.12      142  |   +0.31 1330 |   -1.43 2809 |  -10.74 2388 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ryann Jennings            =  -1.12      334  |   +0.20 1406 |   -1.32 2760 |   -3.81 1868 |  Lehigh
2212  Elise McClain             =  -1.12      107  |   -1.18 2551 |   +0.06 1569 |  -23.60 2968 |  Norfolk St.
2213  Erica Hall                =  -1.12      296  |   +0.53 1146 |   -1.65 2903 |   -9.97 2330 |  Mercyhurst
2214  Lisa Thompson             =  -1.13      212  |   -0.33 1877 |   -0.80 2376 |  -16.51 2699 |  Utah St.
2215  Alena Fusetti             =  -1.13      240  |   -0.59 2112 |   -0.54 2148 |   -8.31 2232 |  Mercyhurst
2216  Marckalia Celestine       =  -1.13      203  |   -1.61 2801 |   +0.47 1160 |   +0.55 1454 |  North Ala.
2217  Kiarra McElrath           =  -1.14      315  |   -1.76 2891 |   +0.63 1036 |   -5.21 2001 |  Hampton
2218  Kyaija Stewart            =  -1.14      203  |   -0.71 2221 |   -0.42 2024 |  -15.49 2650 |  Presbyterian
2219  Faith Acker               =  -1.14      188  |   -0.29 1846 |   -0.85 2426 |   -7.48 2179 |  SFA
2220  Kendall Scott             =  -1.14      148  |   -0.29 1847 |   -0.85 2424 |  -15.49 2651 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Meja Jägerskog            =  -1.14      149  |   +0.51 1165 |   -1.66 2904 |   -1.39 1638 |  Vermont
2222  Vanessa Sepulveda         =  -1.14      243  |   -0.47 1983 |   -0.67 2267 |   -8.42 2237 |  Old Dominion
2223  Mya Skoff                 =  -1.14      402  |   +0.10 1475 |   -1.25 2719 |   -9.57 2305 |  Omaha
2224  Savannah McGowan          =  -1.15      151  |   -0.44 1960 |   -0.71 2301 |   -9.22 2281 |  St. Thomas (MN)
2225  Madison Williams          =  -1.15      216  |   +0.37 1283 |   -1.51 2849 |   -5.43 2013 |  UIW
2226  Akilah Shelton            =  -1.15      301  |   -1.65 2826 |   +0.50 1133 |   -6.30 2079 |  Bethune-Cookman
2227  Jamiria Jones             =  -1.15      357  |   -1.11 2510 |   -0.04 1682 |   -4.06 1886 |  Ga. Southern
2228  Rose Azmoudeh             =  -1.15      310  |   -0.16 1725 |   -0.99 2531 |   -6.69 2113 |  Boston U.
2229  Kya Hurt                  =  -1.15      146  |   +0.34 1301 |   -1.49 2845 |   +1.38 1381 |  UCF
2230  Victoria Rivera           =  -1.16      237  |   -1.55 2767 |   +0.39 1247 |  -11.59 2456 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Mallory Daly              =  -1.16      121  |   -1.45 2712 |   +0.29 1345 |   -6.70 2114 |  Robert Morris
2232  Valencia Fontenelle-Posso =  -1.16      261  |   -0.68 2190 |   -0.48 2093 |  -14.13 2580 |  McNeese
2233  Taylor Ross               =  -1.16      207  |   +0.28 1350 |   -1.44 2819 |   -7.51 2182 |  UTSA
2234  Jayda Queeley             =  -1.16      109  |   -0.73 2238 |   -0.43 2040 |   -2.46 1722 |  San Francisco
2235  Trinity Jones             =  -1.17      158  |   -0.03 1603 |   -1.14 2653 |   -4.49 1938 |  Cornell
2236  Sidni Middleton           =  -1.17      331  |   -0.35 1894 |   -0.82 2391 |  -12.55 2515 |  UT Martin
2237  Tessa Towers              =  -1.17      313  |   +0.20 1405 |   -1.37 2781 |   -7.37 2168 |  Ball St.
2238  Justine Henry             =  -1.17      442  |   -0.41 1943 |   -0.76 2348 |   -5.32 2004 |  Marist
2239  Lexi Carnegie             =  -1.17      195  |   -0.28 1832 |   -0.89 2460 |   +2.02 1327 |  Monmouth
2240  Skyler Walker             =  -1.17      210  |   -1.03 2437 |   -0.14 1794 |  -19.72 2838 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Brenna Rucker             =  -1.17      411  |   -1.34 2646 |   +0.17 1465 |   -8.85 2259 |  Lindenwood
2242  Dylan Swindle             =  -1.17      362  |   +0.56 1119 |   -1.73 2925 |   -5.30 2003 |  Cal St. Fullerton
2243  Na-kyah Williams          =  -1.17      254  |   -1.43 2701 |   +0.26 1376 |  -14.20 2584 |  Central Conn. St.
2244  Bria Watkins              =  -1.17      323  |   -0.70 2209 |   -0.48 2086 |   +1.24 1396 |  Drexel
2245  Takeira Ramey             =  -1.17      211  |   -1.07 2480 |   -0.10 1746 |   -9.66 2308 |  Loyola Maryland
2246  Jordan Meulemans          =  -1.18      350  |   -0.21 1758 |   -0.97 2520 |   -4.22 1905 |  Marquette
2247  Karma Wynn                =  -1.18      256  |   -0.60 2125 |   -0.57 2175 |  -13.33 2544 |  Northwestern St.
2248  Lara Langermann           =  -1.18      451  |   -0.63 2146 |   -0.54 2151 |   -4.30 1916 |  UAlbany
2249  Genevive Wedemeyer        =  -1.18      282  |   -0.60 2121 |   -0.58 2178 |   +2.27 1304 |  Bryant
2250  Madison Ruff              =  -1.18      343  |   -1.10 2506 |   -0.08 1726 |   -6.69 2112 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Amina Traore              =  -1.18      336  |   -0.58 2101 |   -0.60 2198 |   -1.14 1618 |  Marquette
2252  Breah Franks              =  -1.18      130  |   -0.86 2329 |   -0.33 1935 |  -11.26 2428 |  Queens (NC)
2253  Chrishawn Coleman         =  -1.18      355  |   -0.54 2056 |   -0.64 2242 |   -9.95 2326 |  Kansas City
2254  Emory Klatt               =  -1.19      282  |   +0.33 1310 |   -1.51 2851 |  -16.71 2708 |  Kent St.
2255  Erica Finney              =  -1.19      242  |   +1.41  608 |   -2.60 3140 |   -1.98 1686 |  LMU (CA)
2256  Ar'Jayla Elder            =  -1.19      163  |   -1.23 2595 |   +0.05 1581 |   -9.40 2296 |  Old Dominion
2257  Maddie Heiss              =  -1.19      349  |   -0.21 1768 |   -0.97 2522 |  -10.17 2344 |  Wofford
2258  Eve Blagrove              =  -1.19      263  |   -0.26 1816 |   -0.93 2491 |  -11.34 2436 |  San Jose St.
2259  Elana Weisman             =  -1.19      360  |   -0.67 2181 |   -0.52 2131 |   -3.25 1810 |  Bucknell
2260  Lilly Thomas              =  -1.19      318  |   +1.49  561 |   -2.68 3158 |  -10.19 2345 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Dahni Suggs               =  -1.19      153  |   -1.60 2793 |   +0.40 1236 |  -20.34 2858 |  Norfolk St.
2262  Mya Zaccagnini            =  -1.20      224  |   +0.43 1227 |   -1.62 2887 |   -3.50 1840 |  Iona
2263  Aikaterini Sotiria Yfanto =  -1.20      109  |   -1.20 2565 |   -0.00 1639 |  -24.49 2994 |  Georgia St.
2264  Anika Hyland              =  -1.20      167  |   -1.14 2528 |   -0.06 1706 |   -9.31 2290 |  SFA
2265  Jasmine Matthews          =  -1.20      285  |   +0.40 1258 |   -1.60 2880 |   -2.66 1746 |  Nicholls
2266  Makenzie Luehring         =  -1.20      372  |   -0.28 1831 |   -0.93 2494 |  -11.89 2471 |  Oakland
2267  Presly Samz               =  -1.21      204  |   -1.58 2781 |   +0.37 1268 |  -13.11 2536 |  Lipscomb
2268  Janna Vogelaar            =  -1.21      332  |   -0.40 1931 |   -0.81 2384 |   -9.08 2271 |  Col. of Charleston
2269  Milagros Morell           =  -1.21      271  |   -0.08 1640 |   -1.14 2651 |  -11.49 2449 |  Oakland
2270  Nevaeh Lucious            =  -1.21      233  |   -1.24 2602 |   +0.03 1605 |   -0.74 1578 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Kaylen Reed               =  -1.22      358  |   -0.07 1636 |   -1.14 2659 |   -8.52 2245 |  Western Ill.
2272  Rylie Whitehair           =  -1.22      160  |   +0.19 1419 |   -1.40 2796 |  -16.71 2707 |  UTRGV
2273  Madison Ayers             =  -1.22      296  |   -0.52 2025 |   -0.70 2294 |  -14.20 2583 |  Southeast Mo. St.
2274  Lauren Gerken             =  -1.22      404  |   -0.05 1623 |   -1.17 2677 |   -1.93 1684 |  Bowling Green
2275  Nevaeh Wingate            =  -1.22      232  |   -2.57 3136 |   +1.35  527 |  -13.35 2546 |  NIU
2276  Amber Scalia              =  -1.22      238  |   -0.72 2231 |   -0.50 2112 |   +2.17 1314 |  Miami (OH)
2277  Sa'Mahn Johnson           =  -1.22      318  |   -0.14 1710 |   -1.08 2607 |  -10.36 2363 |  NIU
2278  Kendall Eddy              =  -1.22      398  |   -0.84 2320 |   -0.38 1980 |   -7.15 2150 |  Holy Cross
2279  Jadyn Fife                =  -1.23      225  |   +0.02 1545 |   -1.25 2721 |   -3.26 1811 |  East Texas A&M
2280  Sierra Driessen           =  -1.24      107  |   -0.58 2098 |   -0.66 2249 |  -21.38 2896 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Monica Williams           =  -1.24      231  |   -1.90 2953 |   +0.67 1001 |   -5.96 2045 |  Ohio
2282  Denika Lightbourne        =  -1.24      369  |   -0.09 1654 |   -1.15 2663 |   -5.97 2046 |  FGCU
2283  Nikola Zdenkova           =  -1.25      156  |   -0.70 2213 |   -0.55 2154 |  -16.01 2679 |  Saint Peter's
2284  Ta'Niyah Davis            =  -1.25      168  |   -0.42 1948 |   -0.83 2403 |   -8.15 2220 |  Arkansas St.
2285  Jada Mills                =  -1.25      179  |   -1.50 2738 |   +0.24 1397 |  -17.06 2727 |  Saint Peter's
2286  Lana Korićanac            =  -1.25      180  |   -1.27 2612 |   +0.02 1617 |  -14.70 2611 |  Eastern Ill.
2287  Meg Lucas                 =  -1.25      403  |   -0.24 1792 |   -1.01 2551 |   -8.25 2230 |  Buffalo
2288  Grace Lesko               =  -1.25      133  |   -1.96 2975 |   +0.70  962 |  -10.64 2380 |  Coastal Carolina
2289  Isa Grant                 =  -1.26      146  |   +0.33 1308 |   -1.58 2875 |  -13.17 2539 |  Navy
2290  Nykira Arrington          =  -1.26      160  |   -1.09 2497 |   -0.17 1809 |  -10.81 2391 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jaidyn Elam               =  -1.26      132  |   -0.96 2392 |   -0.30 1914 |   -6.29 2078 |  Arkansas St.
2292  Mya Moore                 =  -1.26      191  |   -1.23 2594 |   -0.03 1661 |   -8.35 2234 |  Xavier
2293  Yonta Vaughn              =  -1.26      310  |   -0.36 1908 |   -0.90 2468 |  -27.96 3076 |  Morgan St.
2294  Alex Covill               =  -1.27      267  |   -0.53 2044 |   -0.74 2329 |   -7.67 2194 |  Washington St.
2295  Nevaeh Williams           =  -1.27      190  |   -1.45 2713 |   +0.19 1450 |  -20.89 2878 |  Central Mich.
2296  Kelian Cedano             =  -1.27      253  |   -0.40 1932 |   -0.87 2448 |   -3.18 1803 |  Hofstra
2297  Ava Thomas                =  -1.27      262  |   +0.11 1473 |   -1.38 2782 |   -9.33 2292 |  Quinnipiac
2298  Carla Ramirez             =  -1.27      409  |   -1.53 2760 |   +0.26 1382 |  -10.66 2383 |  New Haven
2299  Olivia Grgicevich Lassey  =  -1.27      334  |   -0.24 1797 |   -1.03 2565 |   -6.68 2109 |  Manhattan
2300  Joi Williams              =  -1.27      412  |   -0.09 1660 |   -1.18 2681 |   -6.87 2122 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Olivia Owens              =  -1.27      345  |   -0.76 2259 |   -0.52 2125 |   +1.60 1361 |  San Diego
2302  Olivia McGhee             =  -1.28      202  |   -0.98 2401 |   -0.30 1911 |   +3.21 1224 |  Virginia
2303  Jordyn Dyer               =  -1.28      324  |   -0.51 2013 |   -0.77 2356 |   -6.33 2086 |  Pacific
2304  Anna Becker               =  -1.28      404  |   -0.78 2272 |   -0.50 2109 |   -4.12 1893 |  Drake
2305  Fabiana Poindujour        =  -1.28      300  |   -0.87 2339 |   -0.41 2013 |  -10.13 2342 |  LIU
2306  Paula Pique               =  -1.28      463  |   -0.85 2322 |   -0.44 2045 |   -3.25 1809 |  Cleveland St.
2307  Mimi Moon                 =  -1.28      126  |   -0.80 2288 |   -0.48 2095 |   -8.30 2231 |  Cal St. Fullerton
2308  Clarke Jackson            =  -1.28      275  |   -0.83 2311 |   -0.45 2055 |   -7.05 2139 |  Cornell
2309  Elauni Bennett            =  -1.29      326  |   -0.29 1852 |   -1.00 2534 |  -10.53 2371 |  Kansas City
2310  Sarah Baker               =  -1.29      240  |   -1.22 2584 |   -0.07 1718 |   -4.88 1970 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Jenna Hopp                =  -1.29      225  |   -0.70 2208 |   -0.59 2194 |   -2.86 1768 |  South Dakota
2312  Reagan Sipla              =  -1.29      341  |   -0.66 2172 |   -0.64 2230 |   -7.75 2201 |  IU Indy
2313  Laryn Scott               =  -1.29      296  |   -0.62 2141 |   -0.67 2264 |   -2.68 1750 |  Nicholls
2314  Madison Davis             =  -1.29      307  |   -0.14 1709 |   -1.15 2664 |   -7.75 2202 |  Western Ill.
2315  Audrey Shields            =  -1.30      153  |   -0.53 2047 |   -0.77 2354 |  -10.02 2332 |  Providence
2316  Zahra King                =  -1.30      374  |   -1.40 2679 |   +0.10 1525 |   +1.25 1394 |  SMU
2317  Maddie Vejsicky           =  -1.30      307  |   +0.06 1511 |   -1.37 2778 |  -10.97 2404 |  Valparaiso
2318  Devyn Quigley             =  -1.31      424  |   +0.45 1213 |   -1.76 2938 |  -15.93 2671 |  Penn St.
2319  JoJo Nworie               =  -1.31      247  |   -1.06 2463 |   -0.25 1874 |  -10.97 2403 |  Pacific
2320  Ify Nwaobi                =  -1.31      271  |   -1.12 2517 |   -0.19 1833 |   -8.04 2216 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Christina Liggio          =  -1.31      184  |   -1.57 2778 |   +0.26 1377 |   -8.47 2240 |  Navy
2322  Keshia Vitalicio          =  -1.32      113  |   -0.49 2003 |   -0.82 2397 |   -7.20 2157 |  Lehigh
2323  Alanah Pooler             =  -1.32      249  |   -1.18 2555 |   -0.14 1791 |  -13.23 2542 |  Alabama St.
2324  Kayla Lee                 =  -1.32      146  |   -0.52 2033 |   -0.80 2379 |  -10.67 2384 |  Bethune-Cookman
2325  Michaela Hodge            =  -1.32      106  |   -0.57 2093 |   -0.75 2335 |   -7.60 2191 |  Hofstra
2326  Makayla Roberson          =  -1.32      331  |   -0.03 1599 |   -1.30 2744 |   -9.92 2323 |  Samford
2327  Madison Austin            =  -1.32      151  |   -0.30 1860 |   -1.02 2562 |   -0.54 1560 |  Illinois St.
2328  Tyja Beans                =  -1.33      168  |   -0.09 1651 |   -1.24 2715 |  -13.88 2567 |  Col. of Charleston
2329  Mariyah Brown             =  -1.33      130  |   -0.59 2113 |   -0.74 2328 |  -17.57 2748 |  Jacksonville
2330  Carla Baguda              =  -1.33      150  |   -1.19 2557 |   -0.14 1787 |  -14.40 2594 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Asa Wolfram               =  -1.33      177  |   -0.80 2283 |   -0.53 2140 |   -4.08 1887 |  Idaho St.
2332  Katie Duncan              =  -1.33      245  |   -0.01 1590 |   -1.32 2755 |   -8.16 2221 |  New Mexico
2333  Alejandra Rioja           =  -1.33      202  |   +0.42 1235 |   -1.76 2937 |  -19.65 2833 |  Niagara
2334  Torri James               =  -1.34      266  |   +0.14 1456 |   -1.48 2837 |   -4.66 1956 |  Western Ky.
2335  Aubrey Cook               =  -1.34      132  |   -1.40 2681 |   +0.06 1564 |  -18.40 2783 |  Utah Tech
2336  Mason Borcherding         =  -1.34      198  |   -0.19 1746 |   -1.15 2662 |   -0.01 1515 |  Boise St.
2337  Sydne Tolbert             =  -1.35      416  |   -0.12 1685 |   -1.23 2711 |   -1.60 1654 |  West Ga.
2338  Maddie Moody              =  -1.35      248  |   +0.07 1493 |   -1.43 2806 |   -2.60 1734 |  Marshall
2339  Roge'Ne' Hillard          =  -1.35      146  |   -1.54 2765 |   +0.19 1452 |  -16.25 2691 |  ULM
2340  Kailah Correa             =  -1.36      143  |   -1.48 2726 |   +0.12 1512 |   -1.64 1662 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Megan Rullo               =  -1.37      126  |   -0.77 2263 |   -0.59 2195 |   -2.65 1743 |  Drexel
2342  Maggie Hartwig            =  -1.37      133  |   -0.35 1898 |   -1.02 2560 |  -11.73 2466 |  South Dakota St.
2343  Maraja Pass               =  -1.37      190  |   -0.18 1738 |   -1.19 2690 |  -11.70 2464 |  N.C. A&T
2344  Josefine Enander          =  -1.38      294  |   -0.81 2300 |   -0.56 2165 |   -6.17 2064 |  McNeese
2345  Kodee Williams-Sefo       =  -1.38      169  |   -1.17 2546 |   -0.21 1846 |   -4.29 1912 |  Xavier
2346  Tegan Young               =  -1.38      201  |   -0.69 2203 |   -0.69 2283 |   -9.56 2304 |  UC Davis
2347  Autumn Simon              =  -1.38      133  |   -1.76 2882 |   +0.38 1260 |  -25.37 3021 |  Delaware St.
2348  Tracey Bershers           =  -1.38      254  |   +0.10 1474 |   -1.48 2840 |  -14.01 2572 |  Kennesaw St.
2349  Jana Falsdottir           =  -1.38      329  |   -1.06 2471 |   -0.32 1930 |   -6.00 2051 |  Cal St. Fullerton
2350  Nika Lokica               =  -1.39      425  |   +0.58 1108 |   -1.97 3004 |   -2.63 1741 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Nora Arozena              =  -1.39      143  |   -1.07 2473 |   -0.32 1934 |   -8.02 2213 |  Boston College
2352  Zyriah Price              =  -1.40      172  |   -0.35 1895 |   -1.05 2583 |   -9.94 2325 |  Hawaii
2353  Tali Fa'i                 =  -1.41      156  |   -0.80 2284 |   -0.61 2211 |   -1.57 1651 |  Sacramento St.
2354  Meghan Murray             =  -1.41      264  |   +0.76  943 |   -2.17 3062 |   -3.01 1785 |  Robert Morris
2355  Alia Cordone              =  -1.41      132  |   -1.73 2866 |   +0.32 1317 |   -2.56 1732 |  New Hampshire
2356  Aysia Hinton              =  -1.42      361  |   -0.51 2015 |   -0.91 2480 |  -18.48 2789 |  N.C. Central
2357  Alena Cofield             =  -1.42      163  |   -0.53 2048 |   -0.89 2463 |   -3.77 1864 |  Rider
2358  Diana Szakolczi           =  -1.42      262  |   -0.62 2134 |   -0.81 2381 |  -19.79 2841 |  Southeastern La.
2359  Maria Anais Rodriguez     =  -1.42      301  |   -1.54 2766 |   +0.12 1511 |   -6.78 2117 |  Xavier
2360  Finley van Bree           =  -1.43      187  |   -1.15 2539 |   -0.28 1897 |   +0.19 1491 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Payton Montgomery         =  -1.43      108  |   -0.58 2103 |   -0.85 2429 |  -10.87 2396 |  Pacific
2362  Kaylin Jackson            =  -1.43      212  |   -1.96 2977 |   +0.53 1112 |   -1.32 1630 |  SMU
2363  Katie Criswell            =  -1.43      226  |   -0.75 2253 |   -0.68 2279 |  -11.98 2474 |  Belmont
2364  Faith Walker              =  -1.44      206  |   -0.41 1937 |   -1.03 2569 |   -9.34 2294 |  Ball St.
2365  Megan Campbell            =  -1.44      194  |   +1.30  653 |   -2.74 3163 |  -16.94 2720 |  Wright St.
2366  Cici Hernandez            =  -1.44      336  |   -0.11 1677 |   -1.33 2761 |   -7.69 2196 |  Mercyhurst
2367  Camryn O'Neil             =  -1.44      249  |   -1.09 2493 |   -0.35 1958 |  -18.71 2802 |  Jackson St.
2368  Kimora Smith              =  -1.44      129  |   -1.11 2509 |   -0.34 1941 |  -15.90 2669 |  South Carolina St.
2369  Noelia Mourino            =  -1.44      167  |   -1.22 2585 |   -0.22 1856 |   -1.98 1687 |  San Francisco
2370  Mayla Ham                 =  -1.45      112  |   -0.57 2092 |   -0.88 2453 |   -7.79 2203 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Olivia Shaughnessy        =  -1.45      185  |   -2.50 3125 |   +1.05  716 |   -8.94 2262 |  Loyola Maryland
2372  Mikaylah Manley           =  -1.45      146  |   -0.54 2060 |   -0.91 2475 |  -10.45 2369 |  Louisiana
2373  Page Greenburg            =  -1.45      207  |   -0.58 2099 |   -0.87 2451 |   -5.85 2040 |  Robert Morris
2374  Draya Wacker              =  -1.45      138  |   +0.07 1497 |   -1.53 2856 |   -6.98 2132 |  Weber St.
2375  Anilys Rolon              =  -1.46      258  |   -1.09 2494 |   -0.37 1970 |   -9.96 2327 |  Col. of Charleston
2376  Kyara Champagne           =  -1.46      249  |   +0.40 1260 |   -1.86 2972 |  -22.42 2926 |  Chicago St.
2377  Savannah Robinson-Holmes  =  -1.46      184  |   -1.58 2786 |   +0.12 1501 |   -6.04 2053 |  UNC Greensboro
2378  Evelyn Freeman            =  -1.46      175  |   -0.30 1863 |   -1.16 2666 |  -10.77 2390 |  Tennessee Tech
2379  Gia Powell                =  -1.46      330  |   -1.36 2655 |   -0.11 1756 |   -5.79 2035 |  Brown
2380  Kyra Webb                 =  -1.47      228  |   -1.84 2927 |   +0.37 1262 |   -7.34 2166 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jordanna Schrecker        =  -1.47      269  |   -1.92 2959 |   +0.45 1186 |   -9.26 2285 |  Sacred Heart
2382  Shariah Baynes            =  -1.47      303  |   -1.48 2727 |   +0.01 1625 |   -1.28 1627 |  UMBC
2383  Sophi Hutchison           =  -1.47      151  |   -1.40 2680 |   -0.07 1723 |   -9.84 2318 |  La Salle
2384  Kennedi Johnson           =  -1.47      118  |   -0.54 2053 |   -0.94 2503 |  -10.89 2398 |  Louisiana
2385  Voldie Basana             =  -1.48      156  |   -1.49 2732 |   +0.01 1623 |  -12.22 2486 |  Providence
2386  Desi Taylor               =  -1.48      248  |   -0.93 2378 |   -0.55 2152 |  -19.72 2837 |  UMES
2387  Jaida Redwine             =  -1.48      368  |   -1.96 2976 |   +0.48 1157 |  -14.22 2587 |  South Alabama
2388  Jessica Woods             =  -1.48      410  |   -0.56 2076 |   -0.92 2489 |  -15.84 2664 |  Campbell
2389  Angela Le Faou            =  -1.48      263  |   -0.90 2357 |   -0.58 2181 |  -12.73 2523 |  Loyola Chicago
2390  Madison Johnson           =  -1.48      285  |   -1.32 2631 |   -0.17 1813 |  -15.55 2653 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Shiloh Kalenga            =  -1.49      287  |   +0.16 1434 |   -1.65 2901 |  -11.99 2477 |  Kansas City
2392  Zaniyah Williams          =  -1.49      130  |   -0.52 2039 |   -0.96 2509 |   -3.81 1869 |  Auburn
2393  Carly Sweazie             =  -1.49      136  |   -0.58 2108 |   -0.91 2474 |   -6.31 2082 |  NJIT
2394  Avery Knapp               =  -1.50      145  |   -1.04 2448 |   -0.46 2071 |  -22.07 2912 |  Cal Poly
2395  Gracie Kelsey             =  -1.50      283  |   +0.66 1042 |   -2.16 3058 |   -7.37 2170 |  New Mexico
2396  Liz Murphy                =  -1.50      140  |   -0.47 1988 |   -1.03 2567 |   -7.87 2207 |  UT Arlington
2397  Claudia Crespo Sanchez    =  -1.51      161  |   -1.17 2545 |   -0.34 1945 |  -25.43 3025 |  Merrimack
2398  Jalyn Brown               =  -1.51      273  |   -0.11 1680 |   -1.40 2794 |   -4.11 1890 |  UT Arlington
2399  Ebbony Wilson             =  -1.51      141  |   +0.25 1372 |   -1.76 2941 |   -3.97 1881 |  UNCW
2400  Hailey Jackson            =  -1.51      364  |   -0.02 1593 |   -1.50 2847 |   -0.81 1586 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Frances Anyakudo          =  -1.52      118  |   -0.93 2377 |   -0.59 2185 |  -36.53 3169 |  Alcorn
2402  Camiah Muldrow            =  -1.52      133  |   +0.32 1313 |   -1.84 2964 |  -12.67 2520 |  App State
2403  Emma Heaney               =  -1.52      135  |   -1.60 2794 |   +0.08 1547 |  -12.48 2511 |  Lafayette
2404  Cameron McNamara          =  -1.52      326  |   -1.11 2507 |   -0.41 2017 |   +2.34 1297 |  Bryant
2405  Dylan Mogel               =  -1.53      121  |   -0.60 2119 |   -0.93 2497 |   -4.58 1947 |  Seattle U
2406  Elizabeth Lavoie          =  -1.53      218  |   -0.80 2291 |   -0.73 2325 |   -2.79 1759 |  New Hampshire
2407  Tamia King                =  -1.53      107  |   -0.67 2183 |   -0.86 2440 |   -1.52 1647 |  Houston
2408  Amani Williams            =  -1.54      140  |   -1.55 2769 |   +0.01 1622 |  -16.30 2693 |  ULM
2409  Paris Bass                =  -1.54      155  |   -2.20 3062 |   +0.66 1006 |  -19.93 2846 |  Chicago St.
2410  Comari Mitchell           =  -1.54      175  |   -2.15 3047 |   +0.61 1058 |   -2.66 1745 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Kamryn Kitchen            =  -1.54      381  |   -0.52 2023 |   -1.03 2563 |   -5.89 2042 |  Coastal Carolina
2412  Keke Butler               =  -1.54      248  |   -1.08 2485 |   -0.47 2077 |   -7.83 2206 |  Fla. Atlantic
2413  Constanza Aravena         =  -1.54      217  |   -1.45 2711 |   -0.09 1741 |  -11.33 2434 |  Valparaiso
2414  Ashari Cassell            =  -1.54      248  |   -0.42 1946 |   -1.13 2644 |   -8.24 2229 |  Cal St. Fullerton
2415  Kimora Hughes             =  -1.54      238  |   -2.21 3070 |   +0.67 1000 |   -8.75 2254 |  Troy
2416  Riley Stack               =  -1.54      382  |   +0.92  854 |   -2.47 3122 |   -7.45 2177 |  Old Dominion
2417  Olivia Young              =  -1.55      433  |   -1.60 2800 |   +0.06 1570 |   -4.80 1965 |  Brown
2418  Elle Blatchford           =  -1.55      311  |   -0.82 2306 |   -0.72 2316 |   -9.46 2299 |  North Florida
2419  Millie Perry              =  -1.55      175  |   +0.15 1448 |   -1.70 2914 |   -3.75 1861 |  Rider
2420  Eszter Turi               =  -1.55      145  |   -0.59 2117 |   -0.96 2508 |  -25.04 3012 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Mylee Guinn               =  -1.55      147  |   -1.63 2817 |   +0.08 1544 |   +6.38  957 |  Rice
2422  Jayla Williams            =  -1.55      170  |   -2.06 3022 |   +0.51 1130 |   -8.40 2235 |  Creighton
2423  Grace Foster              =  -1.55      275  |   -0.35 1896 |   -1.20 2696 |   +0.01 1512 |  Boise St.
2424  Molly Driscoll            =  -1.56      325  |   -0.97 2399 |   -0.58 2180 |  -12.27 2489 |  American
2425  Viktoria Ranisavljevic    =  -1.56      275  |   -1.04 2449 |   -0.51 2123 |   -3.02 1787 |  UAB
2426  Khloe Lemon               =  -1.56      315  |   -0.75 2247 |   -0.81 2383 |   +1.22 1399 |  High Point
2427  Zoe Richardson            =  -1.56      164  |   -2.11 3033 |   +0.56 1096 |   -5.61 2026 |  USC Upstate
2428  Kitali Youmans            =  -1.56      158  |   -1.52 2758 |   -0.04 1672 |  -18.68 2800 |  Chicago St.
2429  Abby Duchscherer          =  -1.56      120  |   -0.46 1980 |   -1.10 2618 |  -19.10 2814 |  North Dakota
2430  Carley Hamilton           =  -1.57      161  |   -0.29 1849 |   -1.28 2733 |  -18.14 2775 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Lauren Walker             =  -1.57      178  |   -0.25 1800 |   -1.32 2757 |  -14.31 2590 |  UNI
2432  Jasmine Jordan            =  -1.57      136  |   -0.78 2273 |   -0.79 2369 |   -9.13 2274 |  Arkansas St.
2433  Amany Lopez               =  -1.57      167  |   -2.09 3028 |   +0.52 1122 |  -15.22 2636 |  UNC Asheville
2434  Rachel Griffin            =  -1.57      177  |   -1.95 2971 |   +0.37 1261 |  -17.04 2725 |  Alabama St.
2435  Danijela Kujovic          =  -1.58      200  |   -0.52 2022 |   -1.06 2595 |  -18.70 2801 |  Long Beach St.
2436  Mia Nicastro              =  -1.58      331  |   -0.38 1920 |   -1.19 2689 |   -9.00 2267 |  Western Ill.
2437  Skyla Mastronardi         =  -1.58      154  |   -0.82 2304 |   -0.76 2350 |   -3.74 1857 |  William & Mary
2438  Jermesha Frierson         =  -1.58      383  |   -0.98 2400 |   -0.61 2203 |   -3.58 1844 |  Arkansas St.
2439  Madison Carlton           =  -1.59      254  |   +0.30 1337 |   -1.89 2981 |   -1.73 1671 |  Houston
2440  Emma Kirby                =  -1.59      301  |   -2.07 3023 |   +0.47 1165 |   -6.89 2123 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Micah O'Dell              =  -1.59      399  |   -1.53 2762 |   -0.06 1708 |   -4.56 1945 |  Mercer
2442  Kamryn Grant              =  -1.60      258  |   -1.10 2504 |   -0.49 2106 |  -16.93 2718 |  Florida A&M
2443  Chloe Parker              =  -1.60      196  |   -0.74 2246 |   -0.85 2433 |   -3.70 1853 |  Air Force
2444  Sophie Alexander          =  -1.60      131  |   -1.82 2919 |   +0.22 1423 |   -7.63 2192 |  Bowling Green
2445  Halle Dolliver            =  -1.60      361  |   -0.44 1962 |   -1.16 2671 |  -12.11 2482 |  Omaha
2446  Emily VanTimmeren         =  -1.61      219  |   -1.22 2583 |   -0.38 1990 |   -7.13 2147 |  Western Mich.
2447  Makayla Minshall          =  -1.61      241  |   -0.79 2275 |   -0.82 2392 |  -12.47 2510 |  Queens (NC)
2448  Emily Monson              =  -1.61      309  |   -0.26 1810 |   -1.35 2770 |   -8.03 2215 |  Jacksonville St.
2449  Lilly Amor                =  -1.61      358  |   +0.90  867 |   -2.51 3125 |   +0.89 1419 |  San Diego
2450  Ebba Zalamans             =  -1.61      250  |   -0.41 1940 |   -1.20 2694 |  -13.52 2550 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Kimora Berry              =  -1.61      173  |   -0.92 2372 |   -0.69 2282 |  -17.77 2755 |  Niagara
2452  Kasey Bretones            =  -1.62      352  |   -0.52 2024 |   -1.11 2626 |   -6.23 2072 |  Marist
2453  Kayla Washington          =  -1.62      159  |   +0.31 1329 |   -1.93 2992 |  -12.28 2490 |  Longwood
2454  Monica Marsh              =  -1.63      121  |   -0.26 1811 |   -1.37 2780 |  -13.83 2565 |  Arkansas St.
2455  Eva Love                  =  -1.63      181  |   -1.58 2782 |   -0.05 1697 |   -4.94 1976 |  Air Force
2456  Lexi Primus               =  -1.63      326  |   -0.61 2133 |   -1.02 2555 |  -12.87 2529 |  Lipscomb
2457  Talia Kemp                =  -1.64      355  |   -0.91 2364 |   -0.73 2318 |  -16.48 2697 |  Little Rock
2458  Promise Njoku             =  -1.64      189  |   -1.62 2808 |   -0.02 1653 |   -4.12 1894 |  UNCW
2459  Avril Smith               =  -1.65      305  |   -0.03 1605 |   -1.62 2886 |  -12.36 2500 |  Omaha
2460  Addison Klosterbuer       =  -1.65      174  |   -1.01 2422 |   -0.64 2234 |  -14.89 2617 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Lena Walz                 =  -1.65      322  |   -1.51 2748 |   -0.14 1790 |   -8.52 2244 |  Mercyhurst
2462  Kendal Brueggen           =  -1.65      233  |   -0.30 1862 |   -1.34 2768 |   -2.10 1700 |  Missouri St.
2463  Inés Monteagudo           =  -1.65      196  |   +0.20 1409 |   -1.85 2969 |   -9.96 2328 |  Boston U.
2464  Alyssa Bowen              =  -1.65      143  |   -0.60 2123 |   -1.05 2587 |  -19.55 2827 |  Utah Tech
2465  Tatum Brown               =  -1.65      245  |   -0.01 1584 |   -1.64 2896 |   -8.97 2265 |  Jacksonville
2466  Tea Cleante               =  -1.65      195  |   -2.04 3009 |   +0.39 1244 |   +4.55 1115 |  Kansas St.
2467  Allison Schwertner        =  -1.66      296  |   -0.80 2290 |   -0.85 2432 |   -7.42 2174 |  Boston U.
2468  Ally Pape                 =  -1.66      187  |   -1.42 2695 |   -0.24 1869 |  -11.07 2412 |  Cornell
2469  Giselle Eke               =  -1.66      140  |   -0.55 2068 |   -1.11 2628 |  -16.15 2686 |  West Florida
2470  Avary Brewer              =  -1.66      141  |   -1.43 2702 |   -0.23 1864 |  -15.88 2667 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Hana Abdel Aal            =  -1.66      247  |   -1.07 2477 |   -0.59 2193 |  -22.85 2941 |  Bellarmine
2472  McKayla Miller            =  -1.67      400  |   -0.66 2168 |   -1.01 2544 |  -12.40 2504 |  Lipscomb
2473  Teriyah McFadden          =  -1.67      314  |   -1.94 2970 |   +0.28 1359 |  -14.62 2604 |  LIU
2474  Jovana Spasovski          =  -1.67      211  |   -1.29 2617 |   -0.39 1991 |  -10.29 2354 |  Tarleton St.
2475  Anya George               =  -1.67      309  |   -1.79 2906 |   +0.12 1505 |  -21.53 2898 |  Coppin St.
2476  Rhianna Battles           =  -1.67      188  |   -1.48 2729 |   -0.19 1836 |  -18.42 2784 |  Jackson St.
2477  Valerie Norwood           =  -1.68      149  |   -1.85 2930 |   +0.17 1464 |  -11.46 2445 |  New Mexico
2478  Paulina Reichenauer       =  -1.68      117  |   -1.06 2464 |   -0.62 2216 |  -15.44 2647 |  Queens (NC)
2479  Keira Hudson              =  -1.68      254  |   -2.01 2997 |   +0.33 1302 |   -3.31 1817 |  USC Upstate
2480  Taniya Lawson             =  -1.68      240  |   -1.61 2806 |   -0.07 1719 |  -32.43 3135 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Genesis Harris            =  -1.69      261  |   -1.99 2986 |   +0.30 1339 |  -17.79 2758 |  Tennessee St.
2482  Keileen Thompson-Edwards  =  -1.69      132  |   -2.04 3005 |   +0.35 1284 |  -31.25 3119 |  N.C. Central
2483  Yasmyn Palmer             =  -1.69      308  |   -0.35 1902 |   -1.34 2765 |  -15.89 2668 |  Ark.-Pine Bluff
2484  Audrey Chen               =  -1.69      233  |   -0.62 2142 |   -1.07 2603 |  -10.44 2367 |  Cornell
2485  Madison Hall              =  -1.70      113  |   -0.31 1866 |   -1.39 2787 |  -10.26 2351 |  Vermont
2486  Elise Hill                =  -1.70      217  |   -2.09 3029 |   +0.40 1238 |   -3.30 1815 |  SMU
2487  Laura Martinez            =  -1.70      307  |   +0.37 1280 |   -2.07 3032 |  -12.11 2481 |  McNeese
2488  Allison Clarke            =  -1.70      390  |   +0.06 1512 |   -1.76 2939 |   +0.21 1488 |  LMU (CA)
2489  Madison Butcher           =  -1.70      153  |   -1.50 2737 |   -0.20 1842 |  -21.02 2883 |  Cal Poly
2490  Ophelia Powell            =  -1.70      139  |   -0.43 1954 |   -1.27 2728 |  -18.47 2788 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Yolanda Floyd             =  -1.70      308  |   -0.32 1872 |   -1.38 2785 |  -16.16 2687 |  Presbyterian
2492  Karsen Marshall           =  -1.70      254  |   -2.03 3002 |   +0.33 1307 |   -5.12 1993 |  Indiana St.
2493  Amerie Flowers            =  -1.70      279  |   -0.66 2170 |   -1.05 2581 |   -9.33 2293 |  Indiana St.
2494  Jarius Powers             =  -1.71      295  |   -1.18 2553 |   -0.53 2138 |  -10.11 2337 |  Lindenwood
2495  Haya Abdel Aal            =  -1.71      125  |   -1.37 2659 |   -0.34 1946 |  -29.08 3097 |  Bellarmine
2496  Rylie Beers               =  -1.71      143  |   -1.63 2818 |   -0.08 1731 |  -16.24 2689 |  Belmont
2497  Ava Miller                =  -1.71      132  |   -2.10 3030 |   +0.38 1258 |   -7.08 2142 |  South Dakota
2498  Feryal Defne Atli         =  -1.72      286  |   +0.95  838 |   -2.66 3154 |  -10.07 2336 |  App State
2499  Jolie Bonderer            =  -1.72      211  |   -1.81 2917 |   +0.10 1522 |  -19.96 2847 |  Southeast Mo. St.
2500  Kaylee Ward               =  -1.72      198  |   -0.29 1848 |   -1.43 2805 |  -16.53 2700 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Kendall Sneed             =  -1.72      327  |   -0.95 2384 |   -0.77 2355 |   -4.80 1963 |  East Carolina
2502  Hannah Smith              =  -1.72      384  |   +0.04 1531 |   -1.75 2936 |   -9.43 2297 |  Troy
2503  Averie Harding            =  -1.72      192  |   -0.39 1929 |   -1.32 2758 |   -3.17 1801 |  New Hampshire
2504  Keiryn McGuff             =  -1.72      137  |   -0.79 2278 |   -0.93 2495 |   -4.14 1898 |  San Francisco
2505  Kyra Taylor               =  -1.72      173  |   -1.26 2609 |   -0.47 2079 |  -11.19 2423 |  Winthrop
2506  Brenae Jones-Grant        =  -1.72      261  |   -1.68 2837 |   -0.05 1687 |   -9.90 2322 |  Queens (NC)
2507  Elizabeth Johnson         =  -1.73      214  |   -1.79 2902 |   +0.07 1560 |  -15.16 2632 |  CSU Bakersfield
2508  ADENA.WEBSTER             =  -1.73      517  |   -1.19 2556 |   -0.54 2146 |   -9.71 2311 |  South Carolina St.
2509  Tianna Knighton           =  -1.73      154  |   +0.47 1201 |   -2.20 3071 |  -22.87 2942 |  Northern Ariz.
2510  Taler Thornton            =  -1.73      285  |   -1.42 2693 |   -0.31 1921 |  -18.43 2787 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Maci Rhoades              =  -1.73      172  |   -1.02 2435 |   -0.70 2298 |  -15.32 2641 |  Valparaiso
2512  Mylee Stiefel             =  -1.73      166  |   -1.16 2540 |   -0.57 2171 |  -14.93 2620 |  Western Ill.
2513  Carrington Davis          =  -1.73      139  |   -1.07 2475 |   -0.66 2255 |  -12.59 2518 |  UC Davis
2514  Kamrah Banks              =  -1.73      137  |   -1.50 2742 |   -0.23 1865 |  -23.06 2948 |  Penn St.
2515  Lucy Hood                 =  -1.73      156  |   -0.56 2075 |   -1.18 2680 |   -3.03 1788 |  ETSU
2516  Karen Nimo                =  -1.74      369  |   -1.24 2599 |   -0.50 2111 |  -21.06 2884 |  Coppin St.
2517  Irene Asensio Mañosa      =  -1.74      175  |   -0.90 2355 |   -0.84 2416 |   -9.82 2315 |  Ohio
2518  Anna Bassett              =  -1.74      236  |   -1.44 2706 |   -0.30 1912 |   -7.71 2198 |  UC Davis
2519  Zeynep Ozel               =  -1.74      380  |   -0.71 2215 |   -1.04 2574 |   -7.25 2159 |  Dartmouth
2520  Maria Mejia               =  -1.75      153  |   -0.99 2412 |   -0.76 2346 |  -19.69 2836 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Elliott Jessup            =  -1.75      185  |   -1.31 2626 |   -0.44 2049 |  -15.24 2637 |  Alabama St.
2522  Jasmine Perry             =  -1.75      289  |   +0.15 1446 |   -1.90 2986 |  -12.45 2508 |  Loyola Chicago
2523  Kailani Lindsey           =  -1.75      247  |   -0.69 2204 |   -1.06 2592 |   -1.33 1631 |  Eastern Ky.
2524  Charlotte Adams-Lopez     =  -1.76      386  |   -0.63 2147 |   -1.12 2643 |   -6.15 2063 |  Brown
2525  Kaiya Rain Tucker         =  -1.76      421  |   -0.98 2405 |   -0.78 2359 |   -1.50 1645 |  Siena
2526  Lexi Salazar              =  -1.76      221  |   -0.08 1646 |   -1.68 2911 |  -11.44 2443 |  American
2527  Shelcie LeBlanc           =  -1.76      240  |   -0.85 2326 |   -0.91 2471 |   -3.39 1827 |  Nicholls
2528  Bailey Breen              =  -1.77      133  |   -1.36 2658 |   -0.40 2007 |  -21.33 2894 |  Maine
2529  Azalia Hoover             =  -1.77      114  |   -0.55 2067 |   -1.22 2707 |  -29.37 3101 |  Grambling
2530  Olivia Smith              =  -1.77      376  |   -1.31 2628 |   -0.46 2075 |   -8.96 2264 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Kelsey Langston           =  -1.77      265  |   -1.93 2961 |   +0.15 1484 |  -11.34 2437 |  Cornell
2532  Sophie Elzina René        =  -1.77      117  |   -0.94 2380 |   -0.84 2413 |  -14.77 2614 |  Binghamton
2533  Olivia Johnson            =  -1.78      166  |   -2.21 3071 |   +0.44 1201 |  -15.54 2652 |  UNC Asheville
2534  Isabella Ragone           =  -1.78      163  |   -0.15 1716 |   -1.63 2889 |   +4.15 1154 |  Notre Dame
2535  Kiara Williams            =  -1.78      270  |   -0.86 2333 |   -0.92 2487 |   -9.66 2310 |  La Salle
2536  Jasmine Fearne            =  -1.78      199  |   -0.12 1690 |   -1.66 2906 |  -17.87 2759 |  Wright St.
2537  Courtney Smith            =  -1.79      238  |   -0.58 2096 |   -1.21 2702 |  -18.22 2778 |  Morehead St.
2538  Nyah Buntun               =  -1.79      106  |   -1.45 2710 |   -0.34 1942 |  -19.56 2828 |  Tarleton St.
2539  Lea Nadolny               =  -1.79      361  |   -2.23 3075 |   +0.44 1194 |  -13.60 2552 |  ULM
2540  Jade Hamilton-Gill        =  -1.79      217  |   -0.64 2151 |   -1.16 2665 |  -24.39 2991 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ava Lamonica              =  -1.80      444  |   -1.38 2667 |   -0.42 2019 |   -9.10 2273 |  Buffalo
2542  Kiyah Lewis               =  -1.80      173  |   -0.45 1974 |   -1.35 2769 |   -8.20 2225 |  Ga. Southern
2543  Caroline Thiel            =  -1.80      117  |   -1.19 2558 |   -0.61 2209 |  -10.20 2347 |  Charlotte
2544  Ashantay Noble            =  -1.81      235  |   -1.77 2893 |   -0.03 1669 |  -13.60 2553 |  Queens (NC)
2545  Tyla Heard                =  -1.81      353  |   -1.12 2520 |   -0.68 2280 |  -11.06 2410 |  Akron
2546  Kirstine Munk             =  -1.81      249  |   -1.58 2788 |   -0.23 1860 |  -21.37 2895 |  Portland St.
2547  Kennedy Moore             =  -1.81      182  |   -1.08 2492 |   -0.73 2324 |  -16.21 2688 |  Montana
2548  Tyler Edwards             =  -1.81      238  |   -0.84 2313 |   -0.98 2523 |  -10.13 2340 |  Loyola Maryland
2549  Juliana Aragon            =  -1.81      382  |   +0.80  925 |   -2.61 3142 |   -5.98 2047 |  Cal St. Fullerton
2550  Hannah Wallace            =  -1.84      177  |   -1.89 2949 |   +0.05 1574 |  -10.29 2355 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Haylie Adamski            =  -1.84      336  |   -1.20 2574 |   -0.64 2231 |  -13.75 2561 |  Lafayette
2552  Alli Harness              =  -1.84      132  |   -1.65 2824 |   -0.19 1827 |  -11.23 2425 |  Western Mich.
2553  MORGAN.COCHRAN            =  -1.84      184  |   -2.15 3048 |   +0.31 1326 |  -14.96 2621 |  South Carolina St.
2554  ALEX.CROUSE               =  -1.84      253  |   -0.68 2188 |   -1.17 2675 |   -9.46 2300 |  SFA
2555  Anyra Wilson              =  -1.84      405  |   -1.18 2552 |   -0.66 2257 |   -3.37 1825 |  Nicholls
2556  Hannah Richardson         =  -1.85      165  |   -0.50 2011 |   -1.34 2766 |  -17.42 2742 |  Lipscomb
2557  Hailey Smith              =  -1.85      282  |   -1.32 2636 |   -0.53 2134 |  -12.75 2526 |  IU Indy
2558  Milly Sharp               =  -1.85      172  |   -1.20 2573 |   -0.65 2244 |   -2.09 1699 |  Boise St.
2559  Leila Nunez               =  -1.85      372  |   -1.30 2624 |   -0.55 2156 |  -13.21 2540 |  LIU
2560  Mikayla Parks             =  -1.86      318  |   -0.32 1876 |   -1.54 2861 |   +4.15 1155 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Acacia Hayes              =  -1.86      219  |   -1.52 2757 |   -0.34 1944 |  -22.46 2928 |  Utah St.
2562  Ana Conde                 =  -1.86      197  |   -1.09 2498 |   -0.77 2353 |  -15.96 2675 |  Denver
2563  Maddie Rice               =  -1.86      303  |   -0.03 1607 |   -1.83 2962 |   -1.71 1668 |  UMass Lowell
2564  Molly O'Riordan           =  -1.86      329  |   -1.24 2598 |   -0.63 2223 |   +0.79 1428 |  Dayton
2565  Ellie Taylor              =  -1.87      221  |   -0.13 1698 |   -1.74 2926 |  -17.22 2735 |  Utah Tech
2566  Nia Coleman               =  -1.87      423  |   -0.39 1921 |   -1.48 2839 |  -10.90 2399 |  West Florida
2567  Liv Blomkvist             =  -1.87      224  |   -1.42 2697 |   -0.45 2054 |  -17.01 2724 |  Wyoming
2568  Erika Mace                =  -1.87      426  |   -0.73 2239 |   -1.14 2654 |  -10.53 2372 |  San Jose St.
2569  Dakota Alston             =  -1.87      157  |   -2.20 3064 |   +0.33 1308 |  -26.81 3056 |  Morgan St.
2570  Kali Fortson              =  -1.88      121  |   -2.88 3164 |   +1.00  741 |  -14.50 2596 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Paris Santacaterina       =  -1.88      205  |   -1.88 2945 |   +0.00 1634 |   -9.21 2279 |  Central Ark.
2572  Achol Agok                =  -1.89      322  |   -2.45 3115 |   +0.57 1093 |   -3.34 1821 |  UMass Lowell
2573  Nal'La Bennett            =  -1.89      366  |   -1.76 2877 |   -0.13 1778 |   -6.65 2106 |  Longwood
2574  Mya Crawford              =  -1.89      339  |   -1.23 2588 |   -0.66 2247 |   -8.43 2238 |  Drake
2575  Tyana Walker              =  -1.89      340  |   -0.72 2230 |   -1.17 2678 |   +1.50 1368 |  Elon
2576  Macy Wike                 =  -1.89      142  |   -0.26 1808 |   -1.63 2890 |   -6.92 2126 |  USC Upstate
2577  Asiah Baxter              =  -1.89      230  |   -0.94 2379 |   -0.95 2507 |   -8.17 2222 |  Ohio
2578  Karissa Antoine           =  -1.90      301  |   -0.79 2274 |   -1.11 2631 |   -3.47 1837 |  Siena
2579  Mathis Dritz              =  -1.90      113  |   -1.14 2527 |   -0.76 2351 |  -10.62 2378 |  Columbia
2580  Zoe Guice                 =  -1.90      240  |   -0.68 2195 |   -1.22 2705 |  -18.42 2786 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Violet McNece             =  -1.91      368  |   -1.23 2587 |   -0.68 2276 |  -10.28 2352 |  Lindenwood
2582  Jada Bates                =  -1.91      257  |   -0.78 2268 |   -1.13 2649 |  -11.70 2463 |  N.C. A&T
2583  Chania Price              =  -1.91      324  |   -1.50 2739 |   -0.42 2018 |   -4.13 1895 |  North Texas
2584  Mani Piljevic             =  -1.91      320  |   -0.58 2095 |   -1.34 2764 |   -6.33 2085 |  Fla. Atlantic
2585  Riley Milausnic           =  -1.92      118  |   -1.82 2922 |   -0.10 1747 |  -19.48 2821 |  UNC Asheville
2586  Kayden Clark              =  -1.93      250  |   -0.81 2299 |   -1.11 2635 |  -17.36 2741 |  Le Moyne
2587  Jesslynn Jalomo           =  -1.93      202  |   -0.62 2139 |   -1.31 2751 |  -14.09 2576 |  UTRGV
2588  Lily Deng Lual            =  -1.93      108  |   -1.65 2825 |   -0.28 1900 |  -33.55 3146 |  Niagara
2589  Mya Alston                =  -1.94      229  |   -0.87 2342 |   -1.06 2596 |  -11.38 2438 |  Quinnipiac
2590  Janette Aarnio            =  -1.94      455  |   +0.50 1175 |   -2.44 3118 |  -15.03 2625 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Lexi Castator             =  -1.94      296  |   -0.61 2128 |   -1.33 2763 |   -2.36 1719 |  USC Upstate
2592  Laura Di Stefano          =  -1.94      167  |   -2.18 3057 |   +0.24 1400 |   +6.18  975 |  Tulsa
2593  Shaine Parker             =  -1.94      237  |   -2.26 3080 |   +0.31 1328 |  -20.49 2865 |  Southeastern La.
2594  Summer Faleafa            =  -1.95      319  |   -1.67 2830 |   -0.28 1901 |  -12.43 2507 |  ULM
2595  Victoria Baker            =  -1.95      412  |   -0.35 1893 |   -1.60 2882 |  -11.99 2476 |  Denver
2596  Shaila Forman             =  -1.96      331  |   -0.68 2193 |   -1.28 2731 |   -8.23 2228 |  Lamar University
2597  Konstantina Mantziori     =  -1.96      317  |   -0.60 2120 |   -1.36 2775 |  -10.66 2381 |  Lindenwood
2598  Kristina Rakotobe         =  -1.96      235  |   -1.61 2805 |   -0.35 1950 |   -6.99 2133 |  UNC Greensboro
2599  Dalanna Carter            =  -1.96      442  |   -0.86 2327 |   -1.10 2625 |   -7.03 2138 |  Old Dominion
2600  Cece Bonner               =  -1.96      327  |   -0.44 1963 |   -1.52 2854 |  -13.89 2568 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Kaliya Perry              =  -1.96      327  |   -1.51 2747 |   -0.46 2068 |  -20.43 2861 |  UMES
2602  Grace Nelson              =  -1.97      219  |   -1.17 2544 |   -0.80 2377 |   -0.64 1567 |  Illinois St.
2603  Hana Predojevic           =  -1.97      372  |   +0.28 1352 |   -2.24 3088 |  -17.52 2745 |  Campbell
2604  Abigail Holtman           =  -1.97      351  |   -1.78 2900 |   -0.18 1824 |   -4.64 1950 |  Mercer
2605  Ciona Wells               =  -1.97      199  |   -1.75 2876 |   -0.21 1852 |  -15.40 2644 |  North Dakota
2606  Karson Martin             =  -1.97      444  |   -0.69 2205 |   -1.28 2732 |   -6.20 2069 |  Tennessee Tech
2607  Nicole Melious            =  -1.97      432  |   +1.20  704 |   -3.17 3192 |   -1.66 1664 |  Siena
2608  Jana Nogues               =  -1.98      441  |   -1.05 2458 |   -0.92 2490 |  -10.21 2349 |  Valparaiso
2609  Cece McNair               =  -1.98      198  |   -0.58 2102 |   -1.40 2795 |  -12.10 2480 |  Milwaukee
2610  Dianna Blake              =  -1.98      230  |   -1.76 2890 |   -0.22 1855 |  -26.26 3044 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Ava Black                 =  -1.98      362  |   -1.32 2635 |   -0.67 2259 |  -15.91 2670 |  Penn St.
2612  Falon Bedke               =  -1.98      131  |   -2.72 3151 |   +0.74  931 |   -3.44 1834 |  Chattanooga
2613  Reneyia Pickering         =  -1.99      275  |   +0.04 1527 |   -2.03 3022 |  -13.53 2551 |  Lafayette
2614  Stephanie Utomi           =  -1.99      342  |   -1.37 2663 |   -0.62 2213 |   -7.55 2185 |  Detroit Mercy
2615  Ayianna Johnson           =  -1.99      172  |   -0.88 2348 |   -1.11 2627 |   +2.22 1310 |  Arkansas
2616  Sophia Rampulla           =  -1.99      139  |   -1.02 2428 |   -0.98 2524 |  -15.07 2628 |  Milwaukee
2617  Maliyah Lofton            =  -1.99      287  |   -1.40 2683 |   -0.59 2190 |   -5.72 2033 |  Mercer
2618  Laia Monclova             =  -2.00      412  |   -1.31 2627 |   -0.69 2284 |  -12.47 2509 |  Denver
2619  Sara Menendez             =  -2.00      117  |   -0.75 2256 |   -1.24 2717 |  -25.14 3016 |  Gardner-Webb
2620  Kiera Neal                =  -2.00      172  |   -1.16 2541 |   -0.84 2415 |  -11.41 2441 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Rayne Durant              =  -2.00      332  |   -0.72 2228 |   -1.29 2737 |   -7.29 2162 |  Howard
2622  Paige Lofing              =  -2.00      262  |   -0.18 1737 |   -1.83 2959 |  -13.26 2543 |  Montana
2623  Mackenzie Mori            =  -2.01      107  |   -1.43 2704 |   -0.57 2174 |  -22.72 2935 |  Maine
2624  Ralee Bare                =  -2.01      111  |   -1.85 2928 |   -0.17 1810 |  -19.49 2822 |  Radford
2625  Kayla Stidham             =  -2.01      141  |   -1.33 2640 |   -0.68 2271 |   -6.97 2129 |  Bowling Green
2626  Ne'vaeh Buntley           =  -2.01      280  |   -0.65 2162 |   -1.36 2776 |  -19.52 2824 |  Jackson St.
2627  Miracle Akpotayobo        =  -2.01      111  |   -1.19 2562 |   -0.82 2395 |  -27.54 3071 |  Alabama A&M
2628  Dresha Moore              =  -2.02      346  |   -1.14 2532 |   -0.88 2455 |  -15.03 2624 |  CSU Bakersfield
2629  Dalayja Hurt-Floyd        =  -2.02      186  |   -2.02 2998 |   -0.01 1643 |  -36.51 3168 |  Southern U.
2630  Arlisha Boston            =  -2.02      125  |   -1.63 2814 |   -0.39 1995 |  -13.63 2556 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Morane Dossou             =  -2.02      281  |   +0.02 1546 |   -2.04 3026 |   -6.26 2077 |  UT Arlington
2632  Amiyah Ferguson           =  -2.03      275  |   -2.06 3021 |   +0.03 1602 |   -6.90 2124 |  Bethune-Cookman
2633  Teresa Kiewiet            =  -2.04      208  |   -1.52 2755 |   -0.52 2126 |  -14.64 2605 |  Lafayette
2634  Abby Eller                =  -2.04      120  |   -1.73 2863 |   -0.31 1922 |  -21.23 2891 |  Wofford
2635  Samiya Jones              =  -2.04      179  |   -1.19 2564 |   -0.85 2425 |  -14.33 2592 |  Belmont
2636  Elise Jaeger              =  -2.04      356  |   -0.45 1968 |   -1.59 2878 |  -13.33 2545 |  UNI
2637  Elle Snyder               =  -2.04      324  |   -2.22 3072 |   +0.17 1462 |  -10.69 2386 |  Quinnipiac
2638  Charlese McClendon        =  -2.05      226  |   -1.51 2751 |   -0.54 2143 |  -15.96 2674 |  Alabama St.
2639  Payton Rechlicz           =  -2.05      412  |   -0.89 2349 |   -1.16 2674 |   -7.59 2189 |  Milwaukee
2640  Amber Furch               =  -2.05      202  |   -1.30 2621 |   -0.75 2338 |  -20.96 2882 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Chazlyn Dettor            =  -2.05      273  |   -0.27 1822 |   -1.78 2943 |  -15.71 2659 |  UTRGV
2642  Klea Kaci                 =  -2.05      184  |   -1.18 2550 |   -0.88 2454 |   -8.13 2219 |  Wichita St.
2643  Adriana Blazquez          =  -2.05      372  |   -0.75 2250 |   -1.31 2748 |   -6.09 2058 |  SIUE
2644  Aeris Macon               =  -2.06      215  |   -0.99 2408 |   -1.07 2604 |  -23.35 2960 |  Grambling
2645  NyAsia McKelvey           =  -2.06      280  |   -2.14 3043 |   +0.08 1538 |  -16.86 2714 |  Central Conn. St.
2646  Ryan Oldaker              =  -2.06      261  |   -1.87 2938 |   -0.19 1828 |   -9.22 2282 |  Marist
2647  Wesleigh Fergsuon         =  -2.06      193  |   -0.52 2031 |   -1.54 2862 |  -20.50 2866 |  Mount St. Mary's
2648  Chasity Wilson            =  -2.06      204  |   -1.37 2661 |   -0.69 2281 |  -24.66 3003 |  UMES
2649  Finley Kennedy            =  -2.06      387  |   -1.75 2873 |   -0.31 1925 |  -12.38 2502 |  West Florida
2650  Meegan Fahy               =  -2.06      368  |   -0.62 2137 |   -1.44 2817 |   -3.81 1870 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Rissi Smith               =  -2.06      116  |   -0.28 1834 |   -1.78 2944 |  -25.54 3027 |  Stonehill
2652  Ari Mason                 =  -2.07      215  |   -0.86 2330 |   -1.21 2701 |  -22.15 2915 |  LSU New Orleans
2653  Olivia Poulivaati         =  -2.07      322  |   -1.02 2432 |   -1.05 2580 |  -11.79 2469 |  Nevada
2654  Dasia Hyams               =  -2.07      380  |   -0.78 2267 |   -1.29 2743 |  -16.14 2684 |  Houston Christian
2655  Karly Fischer             =  -2.08      262  |   -1.72 2855 |   -0.36 1967 |   -9.21 2280 |  Marist
2656  Breasia Coit              =  -2.08      114  |   -0.91 2365 |   -1.17 2679 |  -24.17 2985 |  Florida A&M
2657  Kate McGinnis             =  -2.08      211  |   -0.03 1598 |   -2.06 3030 |  -13.37 2548 |  Belmont
2658  Ysabella Von Seipler      =  -2.09      182  |   -0.90 2358 |   -1.19 2684 |  -23.06 2947 |  Cal Poly
2659  Maya Zilbershlag          =  -2.09      166  |   -1.12 2513 |   -0.97 2518 |   -3.78 1866 |  Purdue
2660  Matilde Motta             =  -2.09      209  |   -1.88 2943 |   -0.21 1850 |  -15.56 2654 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Amarah Streiff            =  -2.10      283  |   -0.73 2234 |   -1.37 2777 |  -12.74 2524 |  Colgate
2662  Maddie Kiper              =  -2.10      118  |   -2.23 3074 |   +0.13 1497 |  -24.51 2996 |  Kent St.
2663  Jenna Mishou              =  -2.10      111  |   -0.53 2041 |   -1.57 2870 |  -27.15 3065 |  Merrimack
2664  Azjah Reeves              =  -2.10      289  |   -0.63 2148 |   -1.47 2832 |  -17.89 2761 |  Presbyterian
2665  Ashley Childers           =  -2.10      219  |   -0.70 2214 |   -1.40 2792 |  -11.49 2448 |  Cornell
2666  Saniah Tyler              =  -2.10      243  |   -2.43 3109 |   +0.33 1305 |  -13.73 2560 |  Lindenwood
2667  Sophie Buzzard            =  -2.11      316  |   -0.68 2189 |   -1.43 2808 |   -2.12 1704 |  Seattle U
2668  Jayden Terry              =  -2.11      332  |   +0.35 1296 |   -2.45 3121 |  -18.67 2799 |  Wright St.
2669  Makylah Moore             =  -2.11      300  |   -0.11 1676 |   -2.00 3011 |  -20.43 2862 |  UMES
2670  Adlee Blacklock           =  -2.11      405  |   -1.05 2453 |   -1.06 2598 |  -11.12 2416 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Graecyn Parahi            =  -2.11      247  |   -1.39 2673 |   -0.73 2320 |  -17.78 2756 |  UC Riverside
2672  Carlotta Cocuzza          =  -2.12      216  |   -1.09 2496 |   -1.03 2571 |   -9.99 2331 |  CSUN
2673  Kailee Beaudion-Foliaki   =  -2.13      216  |   -0.46 1977 |   -1.68 2909 |   -6.01 2052 |  Northeastern
2674  Frode Flos van der Schans =  -2.14      146  |   -2.03 3000 |   -0.11 1757 |  -10.13 2341 |  FIU
2675  Jailyn Williams           =  -2.15      417  |   -1.67 2832 |   -0.47 2083 |   -5.16 1998 |  Ga. Southern
2676  Alahnna Simpson           =  -2.15      287  |   -1.01 2424 |   -1.14 2652 |  -18.55 2791 |  Eastern Ill.
2677  Chloe Donnell             =  -2.15      249  |   -1.03 2444 |   -1.11 2633 |  -22.36 2923 |  Northwestern St.
2678  Rosalie Mercille          =  -2.15      409  |   +0.00 1565 |   -2.15 3054 |  -11.60 2458 |  Loyola Chicago
2679  McKenna Hoyt              =  -2.15      106  |   -1.06 2465 |   -1.09 2615 |  -19.51 2823 |  Longwood
2680  Tylissa Henderson         =  -2.15      268  |   -0.63 2145 |   -1.52 2855 |  -23.00 2946 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Brooke Paquette           =  -2.16      369  |   -1.47 2723 |   -0.68 2278 |  -20.93 2881 |  Stonehill
2682  Selina Gutierrez          =  -2.17      108  |   -0.51 2016 |   -1.66 2905 |  -26.89 3059 |  Jackson St.
2683  Joi Johnson               =  -2.17      167  |   -1.50 2746 |   -0.66 2251 |  -22.49 2929 |  Jackson St.
2684  Stella Allison            =  -2.17      371  |   -2.07 3024 |   -0.11 1751 |  -17.30 2738 |  Northwestern St.
2685  Noa Lopez Tallon          =  -2.17      261  |   -1.40 2677 |   -0.78 2357 |   -8.79 2257 |  UAlbany
2686  Nicole Willardson         =  -2.18      268  |   -0.27 1830 |   -1.90 2987 |   -6.25 2075 |  Weber St.
2687  Summer Henderson          =  -2.18      108  |   -1.72 2856 |   -0.46 2067 |  -19.67 2834 |  Winthrop
2688  Madisyn Moore-Nicholson   =  -2.18      190  |   -1.40 2678 |   -0.78 2367 |  -15.27 2639 |  American
2689  Kamora Morgan             =  -2.18      296  |   -0.71 2225 |   -1.47 2831 |  -19.96 2848 |  Morehead St.
2690  Zoe Mesuch                =  -2.18      470  |   +0.47 1202 |   -2.65 3151 |   -9.03 2268 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Riley Talbert             =  -2.19      352  |   -0.51 2020 |   -1.68 2910 |  -15.85 2665 |  Kennesaw St.
2692  Mariah Reed-Jones         =  -2.19      238  |   -1.34 2643 |   -0.85 2430 |  -24.64 3001 |  Mississippi Val.
2693  Nyodie Guerard            =  -2.19      393  |   -2.64 3145 |   +0.45 1189 |  -20.83 2875 |  Mount St. Mary's
2694  Danyelle London           =  -2.19      142  |   -1.30 2620 |   -0.90 2467 |   -1.07 1607 |  UIC
2695  Maddy Tauro               =  -2.19      106  |   -1.82 2921 |   -0.37 1977 |  -34.64 3157 |  Cal Poly
2696  LeAire Nicks              =  -2.20      194  |   -1.79 2901 |   -0.41 2015 |  -23.90 2977 |  Norfolk St.
2697  Jawelle Daquin            =  -2.20      161  |   -2.05 3016 |   -0.14 1796 |  -28.62 3092 |  Central Mich.
2698  Carley Voce               =  -2.20      116  |   -1.44 2707 |   -0.75 2341 |  -25.38 3023 |  Lafayette
2699  Emmanuelle Broude         =  -2.20      167  |   -1.50 2745 |   -0.70 2290 |  -17.22 2733 |  Wofford
2700  Payton Dunbar             =  -2.20      243  |   -0.17 1727 |   -2.03 3025 |  -10.97 2402 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Ana Milanovic             =  -2.20      166  |   -1.59 2790 |   -0.61 2210 |   -8.34 2233 |  LMU (CA)
2702  Simran Williams           =  -2.21      170  |   -1.32 2634 |   -0.89 2459 |  -32.27 3133 |  Morgan St.
2703  Evelini Smith             =  -2.22      187  |   +0.21 1396 |   -2.43 3117 |   -7.48 2180 |  Oregon St.
2704  Destiny Macharia          =  -2.22      132  |   -0.65 2167 |   -1.57 2868 |   +3.33 1210 |  Butler
2705  Jayda Maves               =  -2.23      262  |   -1.76 2880 |   -0.47 2078 |  -14.66 2606 |  North Dakota
2706  Jolie Mantz               =  -2.23      257  |   -2.01 2996 |   -0.22 1853 |  -16.28 2692 |  South Alabama
2707  Anna Rodgers              =  -2.23      289  |   -2.27 3083 |   +0.04 1583 |  -23.23 2955 |  Bellarmine
2708  Erin Edmonds              =  -2.23      346  |   -1.34 2645 |   -0.89 2461 |   -0.05 1518 |  New Hampshire
2709  Na'Kayjah Holman          =  -2.23      122  |   -0.79 2277 |   -1.44 2820 |  -21.31 2892 |  UT Martin
2710  Lily Ba                   =  -2.23      129  |   -1.57 2777 |   -0.66 2256 |  -16.88 2716 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kylie Morris              =  -2.23      175  |   -1.00 2415 |   -1.24 2714 |  -18.28 2781 |  LIU
2712  India McMahon             =  -2.24      127  |   -1.06 2461 |   -1.18 2682 |  -18.63 2796 |  Northwestern St.
2713  Maddy Rendall             =  -2.24      150  |   -0.14 1705 |   -2.10 3045 |  -14.89 2619 |  West Florida
2714  Erin Maguire              =  -2.24      266  |   -0.01 1577 |   -2.24 3084 |  -17.92 2763 |  UTRGV
2715  Sara Basaran              =  -2.24      353  |   -1.15 2537 |   -1.09 2616 |  -20.60 2868 |  Northern Ky.
2716  Amijah Price              =  -2.25      343  |   -0.52 2028 |   -1.73 2924 |   -7.97 2212 |  Louisiana
2717  Tahjae Hawes              =  -2.25      204  |   -0.30 1859 |   -1.95 3001 |  -13.09 2535 |  Bethune-Cookman
2718  Peyton Olufson            =  -2.25      116  |   -0.75 2252 |   -1.50 2848 |  -10.33 2357 |  Saint Louis
2719  Iriona Gravley            =  -2.25      171  |   -1.01 2420 |   -1.25 2720 |  -22.01 2908 |  FDU
2720  Kyera Thornsbury          =  -2.26      310  |   -0.24 1795 |   -2.01 3017 |   -9.56 2303 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Tyra Robinson             =  -2.26      184  |   -1.44 2708 |   -0.81 2386 |  -11.57 2453 |  SIUE
2722  Missy Nuku                =  -2.26      262  |   -2.73 3152 |   +0.47 1171 |  -10.41 2366 |  Sacred Heart
2723  Maya Summerville          =  -2.26      142  |   -1.53 2764 |   -0.73 2319 |  -10.91 2400 |  Northeastern
2724  Kimora Fagan              =  -2.26      131  |   -0.71 2223 |   -1.55 2863 |  -16.33 2695 |  Kansas City
2725  Kendall Mosley            =  -2.28      137  |   -1.60 2799 |   -0.67 2266 |  -12.40 2505 |  North Texas
2726  Claire Gregwer            =  -2.28      468  |   -0.57 2094 |   -1.70 2916 |   -3.75 1862 |  Purdue Fort Wayne
2727  Sumayah McIntosh          =  -2.28      146  |   -2.35 3096 |   +0.07 1559 |  -24.35 2989 |  Alabama A&M
2728  Kennedy Horton            =  -2.29      180  |   -0.92 2371 |   -1.37 2779 |  -22.42 2925 |  UT Martin
2729  Natalia Williams          =  -2.29      204  |   -0.16 1722 |   -2.13 3051 |  -12.32 2492 |  Indiana St.
2730  Kyleigh Brown             =  -2.29      421  |   -0.00 1566 |   -2.29 3098 |  -20.89 2879 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Ella Averill              =  -2.30      190  |   -1.58 2785 |   -0.72 2310 |   -6.62 2103 |  Fordham
2732  Charlotte Abraham         =  -2.30      403  |   -1.38 2670 |   -0.92 2488 |   -7.80 2204 |  Washington St.
2733  Sini Luukkonen            =  -2.31      367  |   -0.50 2009 |   -1.80 2950 |  -18.10 2769 |  Kent St.
2734  Liz Udeze                 =  -2.31      151  |   -0.07 1632 |   -2.24 3086 |  -16.90 2717 |  Hawaii
2735  Paris Locke               =  -2.31      268  |   -1.49 2731 |   -0.83 2399 |  -11.46 2444 |  N.C. A&T
2736  Carla Subirats            =  -2.32      254  |   -2.66 3146 |   +0.34 1295 |   -8.20 2227 |  UMass Lowell
2737  Carys Roy                 =  -2.33      242  |   -1.48 2730 |   -0.85 2423 |  -17.33 2740 |  Saint Peter's
2738  Shayla Cordis             =  -2.34      164  |   -1.31 2629 |   -1.03 2566 |  -22.79 2938 |  Northern Ariz.
2739  Ndeye Sokhna Konteye      =  -2.34      121  |   -1.69 2840 |   -0.66 2248 |  -19.06 2813 |  Bethune-Cookman
2740  Kylani Rookstool          =  -2.35      433  |   -0.15 1718 |   -2.19 3069 |  -16.14 2685 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Audrey Bhesania           =  -2.35      234  |   -1.88 2946 |   -0.46 2073 |  -18.13 2773 |  Saint Mary's (CA)
2742  Gemma Wichmann            =  -2.35      208  |   -1.81 2918 |   -0.54 2145 |  -14.70 2610 |  Loyola Chicago
2743  Lily Esparza              =  -2.35      142  |   -1.22 2579 |   -1.14 2655 |  -21.62 2899 |  Denver
2744  Emmanuelle Kaldjob        =  -2.36      192  |   -1.57 2779 |   -0.78 2366 |  -25.42 3024 |  Chicago St.
2745  Jessica Wangolo           =  -2.36      161  |   -1.15 2534 |   -1.21 2703 |  -22.06 2911 |  Le Moyne
2746  Lina Fimbo                =  -2.36      338  |   -1.20 2568 |   -1.16 2669 |  -17.88 2760 |  UTRGV
2747  Sydney Postell            =  -2.36      162  |   -1.58 2783 |   -0.78 2365 |  -22.44 2927 |  Le Moyne
2748  Venla Ulander             =  -2.36      274  |   -1.93 2963 |   -0.43 2041 |   -7.54 2183 |  North Ala.
2749  Jameela James             =  -2.36      148  |   -1.34 2644 |   -1.02 2559 |  -11.90 2472 |  Saint Louis
2750  Kayla Lorenz              =  -2.36      304  |   -0.66 2173 |   -1.71 2917 |  -12.58 2516 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Mecca Alexander           =  -2.37      135  |   -1.35 2653 |   -1.02 2554 |  -26.01 3036 |  Cal Poly
2752  Avari Berry               =  -2.37      467  |   -0.36 1904 |   -2.02 3021 |  -10.16 2343 |  McNeese
2753  Ava Stoller               =  -2.38      481  |   -1.70 2845 |   -0.68 2275 |  -16.78 2711 |  Eastern Ill.
2754  Anna Campanelli           =  -2.38      255  |   -1.46 2715 |   -0.92 2486 |  -21.65 2900 |  Kent St.
2755  Taylor Barner             =  -2.38      246  |   -1.11 2508 |   -1.27 2730 |  -11.34 2435 |  Providence
2756  Dylan Tse                 =  -2.38      119  |   -2.13 3039 |   -0.25 1879 |  -23.24 2956 |  UC Riverside
2757  Avery Kelley              =  -2.38      353  |   -0.45 1969 |   -1.94 2995 |  -19.89 2844 |  Evansville
2758  Jizelle James             =  -2.38      226  |   -2.54 3133 |   +0.15 1482 |  -20.10 2851 |  Norfolk St.
2759  Niveya Henley             =  -2.39      251  |   -0.50 2004 |   -1.89 2982 |  -19.04 2812 |  Saint Mary's (CA)
2760  Janavia Gage              =  -2.40      168  |   -2.21 3069 |   -0.18 1822 |  -11.13 2417 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Jayci Allen               =  -2.40      424  |   -0.99 2414 |   -1.41 2799 |   -6.60 2100 |  Indiana St.
2762  Hannah Fields             =  -2.40      323  |   -1.66 2828 |   -0.74 2331 |  -17.50 2743 |  Houston Christian
2763  Heidi Smith               =  -2.41      386  |   -1.60 2796 |   -0.80 2380 |  -15.80 2662 |  Morehead St.
2764  Ashanti Dias              =  -2.41      261  |   -1.35 2650 |   -1.06 2594 |  -20.84 2876 |  Long Beach St.
2765  Kayla Solomon             =  -2.41      352  |   -1.98 2984 |   -0.42 2028 |   -5.01 1981 |  UMass Lowell
2766  Peyton Wohlford           =  -2.41      198  |   -1.10 2501 |   -1.32 2754 |  -19.47 2820 |  Wyoming
2767  Laura Frances Willis      =  -2.41      250  |   -1.60 2795 |   -0.81 2387 |  -18.98 2811 |  A&M-Corpus Christi
2768  Nalah Smith               =  -2.42      214  |   -2.06 3020 |   -0.36 1961 |  -12.77 2527 |  Brown
2769  Kylah Silver              =  -2.42      252  |   -2.49 3124 |   +0.07 1553 |  -10.04 2334 |  Providence
2770  Kelyn Johnson             =  -2.43      200  |   -1.35 2649 |   -1.08 2609 |  -24.76 3006 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Sophia Priestley          =  -2.43      155  |   -1.67 2831 |   -0.76 2349 |  -31.82 3128 |  Wagner
2772  Aaliyah Gayles            =  -2.44      322  |   -0.55 2072 |   -1.88 2977 |  -19.44 2819 |  Utah St.
2773  Malohni Warren            =  -2.44      215  |   -1.12 2516 |   -1.32 2759 |  -17.22 2734 |  CSU Bakersfield
2774  Jaida Cameron             =  -2.44      210  |   -1.05 2456 |   -1.39 2791 |  -22.88 2943 |  UMES
2775  Zhen Verburgt             =  -2.45      299  |   -1.71 2853 |   -0.74 2327 |  -11.31 2431 |  Ball St.
2776  Amaya Robinson            =  -2.45      188  |   +0.43 1231 |   -2.88 3176 |   -8.71 2252 |  Duquesne
2777  Alma Rashelbach           =  -2.46      144  |   -2.41 3107 |   -0.04 1685 |  -29.34 3100 |  Northern Ky.
2778  Julia Hall                =  -2.46      315  |   -1.10 2502 |   -1.36 2774 |  -10.55 2375 |  IU Indy
2779  Ryan Davis                =  -2.46      214  |   -1.36 2657 |   -1.10 2620 |  -14.82 2615 |  Queens (NC)
2780  Sol Depetris              =  -2.47      199  |   -0.49 1996 |   -1.98 3005 |  -11.09 2413 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Imani Warren              =  -2.47      320  |   -1.71 2852 |   -0.76 2344 |   -4.37 1924 |  UTEP
2782  Yasmeen Brightwell        =  -2.48      158  |   -0.74 2241 |   -1.74 2928 |  -23.77 2972 |  Presbyterian
2783  Jayla Koser               =  -2.49      344  |   -2.15 3044 |   -0.35 1947 |  -22.80 2939 |  Mount St. Mary's
2784  Cadence Dykstra           =  -2.49      277  |   -2.37 3102 |   -0.12 1760 |  -14.54 2599 |  Lindenwood
2785  Hedda Hakanson            =  -2.49      135  |   -1.55 2772 |   -0.94 2505 |  -11.07 2411 |  UMass Lowell
2786  Ane Valle                 =  -2.50      332  |   -2.48 3120 |   -0.02 1650 |  -10.11 2338 |  FDU
2787  Avery Simmons             =  -2.50      133  |   -1.06 2469 |   -1.43 2812 |  -17.74 2754 |  Loyola Maryland
2788  Raegan Starks             =  -2.50      332  |   -1.46 2720 |   -1.03 2572 |  -17.29 2737 |  Tennessee St.
2789  Savannah Rowland          =  -2.50      182  |   -1.78 2899 |   -0.72 2312 |  -31.88 3130 |  Bellarmine
2790  Laura Vera Ramirez        =  -2.51      385  |   -1.32 2632 |   -1.19 2688 |  -12.15 2483 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kaitlyn Adams             =  -2.51      277  |   -1.73 2865 |   -0.78 2364 |  -33.40 3143 |  Texas Southern
2792  Armanda Sindalawa         =  -2.51      285  |   -1.81 2911 |   -0.71 2304 |   -7.29 2163 |  UTEP
2793  Teniesha Clarke           =  -2.52      219  |   -1.06 2460 |   -1.46 2827 |  -15.30 2640 |  Akron
2794  Lily Espelet              =  -2.52      347  |   -0.44 1964 |   -2.08 3039 |  -15.10 2631 |  UT Martin
2795  Taylor Swanson            =  -2.53      221  |   -2.60 3140 |   +0.08 1546 |  -20.27 2855 |  UC Riverside
2796  Kensley Feltner           =  -2.53      449  |   -0.49 2000 |   -2.03 3024 |  -17.57 2749 |  Morehead St.
2797  Marley Jeffers            =  -2.53      259  |   -2.92 3168 |   +0.39 1245 |  -25.78 3033 |  UMES
2798  Natiah Nelson             =  -2.53      248  |   -1.65 2823 |   -0.88 2457 |   -7.17 2154 |  Toledo
2799  Summer Davis              =  -2.54      315  |   -1.81 2912 |   -0.73 2326 |  -23.65 2969 |  Central Mich.
2800  Angie Smith               =  -2.54      284  |   -2.00 2990 |   -0.54 2150 |  -16.32 2694 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Bojana Radnjic            =  -2.54      261  |   -2.28 3085 |   -0.27 1889 |   -6.17 2065 |  Idaho St.
2802  Mia Jordan                =  -2.54      212  |   -1.95 2972 |   -0.59 2191 |  -11.39 2440 |  Fla. Atlantic
2803  Delora Pricop             =  -2.54      122  |   -0.54 2058 |   -2.00 3014 |  -33.18 3141 |  Northwestern St.
2804  Riley Stoker              =  -2.54      140  |   -0.26 1807 |   -2.29 3099 |  -15.69 2658 |  App State
2805  Laniah Davis              =  -2.55      170  |   -1.53 2759 |   -1.02 2557 |  -16.74 2709 |  NIU
2806  London Harris             =  -2.55      167  |   -1.49 2735 |   -1.06 2589 |  -17.62 2751 |  North Dakota
2807  Remy Hearn                =  -2.55      195  |   -1.71 2851 |   -0.84 2410 |  -26.71 3055 |  Houston Christian
2808  Kalise Hill               =  -2.55      278  |   -0.47 1986 |   -2.08 3036 |  -22.79 2936 |  UMES
2809  Nevaeh Dickman            =  -2.55      504  |   -1.47 2724 |   -1.08 2608 |  -16.85 2713 |  Eastern Ill.
2810  Celina Vilcinskas         =  -2.55      220  |   -2.18 3054 |   -0.38 1979 |  -27.40 3068 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Susan Fahnbulleh          =  -2.56      273  |   -1.64 2821 |   -0.91 2479 |  -22.28 2919 |  Southeastern La.
2812  Tyler Jones               =  -2.56      272  |   -1.12 2522 |   -1.43 2810 |  -21.16 2888 |  UT Martin
2813  Aaliyah Grant             =  -2.56      255  |   -1.86 2933 |   -0.70 2297 |  -26.30 3046 |  N.C. Central
2814  Yasmine Djibril           =  -2.56      317  |   -2.04 3003 |   -0.52 2132 |  -11.00 2408 |  Canisius
2815  Chelsea Dike              =  -2.56      114  |   -1.72 2858 |   -0.84 2417 |  -16.94 2721 |  East Carolina
2816  Jordyn Coleman            =  -2.56      119  |   -1.38 2669 |   -1.18 2683 |  -20.56 2867 |  Delaware
2817  Tia Bryant                =  -2.57      160  |   -1.48 2725 |   -1.09 2614 |  -32.58 3137 |  Gardner-Webb
2818  Kailee Bransford          =  -2.57      169  |   -1.71 2849 |   -0.87 2444 |  -19.29 2818 |  Akron
2819  Naima Diawara             =  -2.57      335  |   -1.26 2611 |   -1.31 2750 |   -8.57 2246 |  Detroit Mercy
2820  Maddison Krug             =  -2.57      161  |   -1.46 2717 |   -1.11 2634 |  -20.29 2856 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Ana Oliveira Dias         =  -2.58      300  |   -1.02 2431 |   -1.56 2864 |  -16.50 2698 |  Georgia St.
2822  Atreonia Garner           =  -2.58      141  |   -1.88 2941 |   -0.70 2296 |  -25.38 3022 |  Little Rock
2823  Allia von Schlegell       =  -2.58      441  |   -0.68 2194 |   -1.90 2985 |  -10.63 2379 |  Valparaiso
2824  Teyahna Bond              =  -2.58      211  |   -1.23 2589 |   -1.35 2771 |  -16.00 2678 |  Hawaii
2825  Sumer Lee                 =  -2.58      254  |   -1.79 2907 |   -0.79 2372 |  -18.77 2805 |  Cal Poly
2826  Candela Garcia-Escribano  =  -2.60      475  |   -2.74 3155 |   +0.14 1492 |  -15.93 2672 |  Stetson
2827  Kayla Hopson              =  -2.61      302  |   -1.23 2591 |   -1.38 2784 |  -12.94 2532 |  Quinnipiac
2828  Zala Srot                 =  -2.61      255  |   -1.38 2672 |   -1.23 2713 |   -8.91 2260 |  Fordham
2829  Anise Geiger              =  -2.62      188  |   -0.11 1671 |   -2.51 3126 |  -34.22 3154 |  Delaware St.
2830  Cristen Carter            =  -2.62      273  |   -1.77 2895 |   -0.85 2428 |  -20.88 2877 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Laia Izquierdo Altimira   =  -2.62      233  |   -2.19 3060 |   -0.43 2039 |  -10.35 2359 |  Manhattan
2832  Sidney Smith              =  -2.62      179  |   -0.51 2018 |   -2.11 3047 |  -11.58 2455 |  Elon
2833  Molly Joyce               =  -2.63      386  |   -1.41 2685 |   -1.22 2704 |   -2.47 1724 |  South Dakota
2834  Tyra Taylor               =  -2.63      282  |   -1.22 2580 |   -1.41 2800 |  -18.39 2782 |  Ark.-Pine Bluff
2835  Sydney Piekny             =  -2.63      231  |   -0.81 2297 |   -1.82 2958 |  -17.11 2729 |  North Dakota
2836  Dariasia Pitts            =  -2.63      246  |   -1.88 2942 |   -0.76 2342 |  -17.97 2765 |  UNC Asheville
2837  Alexa Hocevar             =  -2.63      405  |   -1.37 2660 |   -1.26 2727 |   -6.14 2060 |  Cleveland St.
2838  Braelynn Barnett          =  -2.64      157  |   -1.89 2948 |   -0.75 2334 |   -7.73 2200 |  San Diego
2839  London Harvey             =  -2.64      224  |   -1.52 2754 |   -1.12 2640 |  -11.67 2462 |  Longwood
2840  Deborah Orianegbena       =  -2.64      348  |   -0.56 2086 |   -2.08 3035 |  -17.17 2732 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Arene Iyekekpolor         =  -2.64      160  |   -1.03 2438 |   -1.61 2885 |  -37.04 3173 |  Alcorn
2842  Layke Fields              =  -2.64      170  |   -2.93 3169 |   +0.29 1350 |  -13.05 2533 |  Mercyhurst
2843  Aaliyah Smith             =  -2.65      378  |   +0.25 1366 |   -2.90 3178 |  -16.53 2701 |  Northern Ariz.
2844  Kenedie Haruna            =  -2.65      243  |   -1.08 2489 |   -1.57 2869 |  -19.91 2845 |  Niagara
2845  Kate Donovan              =  -2.65      229  |   -1.62 2811 |   -1.03 2570 |   -5.07 1987 |  NJIT
2846  Breayah Jefferson         =  -2.65      163  |   -1.43 2700 |   -1.22 2706 |  -29.92 3106 |  Morehead St.
2847  Leah Bullard              =  -2.65      224  |   -1.60 2798 |   -1.05 2584 |  -19.21 2815 |  Northern Ariz.
2848  Peyton Dincher            =  -2.65      133  |   -1.65 2822 |   -1.01 2543 |  -27.56 3072 |  Le Moyne
2849  Maya Anderson             =  -2.66      285  |   -1.56 2773 |   -1.10 2623 |  -10.99 2406 |  Detroit Mercy
2850  Kayten Donley             =  -2.66      450  |   -0.45 1970 |   -2.21 3076 |  -14.57 2600 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Olivia Hilliard           =  -2.66      226  |   -1.67 2829 |   -1.00 2535 |   -8.70 2251 |  East Carolina
2852  Alexis Davis              =  -2.66      278  |   -1.73 2862 |   -0.94 2500 |  -21.86 2906 |  Norfolk St.
2853  Deniya Thornton           =  -2.66      248  |   -2.41 3106 |   -0.25 1876 |  -35.42 3163 |  Southern U.
2854  Taylor Johnson            =  -2.67      149  |   -1.68 2838 |   -0.98 2526 |  -28.03 3078 |  Central Mich.
2855  Corynne Hauser            =  -2.67      156  |   -0.92 2370 |   -1.75 2931 |  -18.63 2795 |  Kent St.
2856  Tove Caesar               =  -2.67      313  |   -0.67 2182 |   -2.00 3015 |  -17.79 2757 |  Houston Christian
2857  Safiyah Sugapong          =  -2.67      105  |   -1.97 2979 |   -0.71 2300 |  -25.70 3030 |  Denver
2858  CC Quigley                =  -2.67      130  |   -2.21 3068 |   -0.46 2072 |  -21.14 2886 |  Lipscomb
2859  Claudia Marina Gonzalez   =  -2.67      247  |   -1.42 2691 |   -1.26 2724 |  -23.44 2961 |  Merrimack
2860  Zoie Lofton               =  -2.68      108  |   -1.81 2914 |   -0.87 2449 |  -31.74 3125 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Amaya Shaw                =  -2.68      287  |   -1.49 2734 |   -1.19 2687 |  -18.05 2768 |  UNC Asheville
2862  Avery Blue                =  -2.68      145  |   -2.09 3027 |   -0.59 2189 |  -36.73 3172 |  Wagner
2863  Aaliyah Baldwin           =  -2.69      384  |   -1.68 2836 |   -1.01 2542 |  -16.95 2722 |  Georgia St.
2864  Eryn McKinzie             =  -2.69      327  |   -1.46 2716 |   -1.23 2710 |  -21.14 2885 |  Southeastern La.
2865  Kyori Lloyd               =  -2.69      131  |   -1.93 2965 |   -0.76 2343 |  -25.54 3028 |  UC Riverside
2866  Anistan Leu               =  -2.69      217  |   -2.20 3066 |   -0.49 2101 |  -18.74 2803 |  Omaha
2867  Amaris Timmons            =  -2.70      132  |   -1.49 2733 |   -1.21 2698 |  -13.85 2566 |  Purdue Fort Wayne
2868  Mariah Hardy              =  -2.70      220  |   -1.68 2839 |   -1.01 2549 |  -10.31 2356 |  Bucknell
2869  Madeline Gibbs            =  -2.70      185  |   -1.50 2741 |   -1.20 2692 |   -3.93 1878 |  Eastern Wash.
2870  Kara Bartels              =  -2.70      235  |   -2.34 3095 |   -0.36 1959 |  -26.21 3042 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Isys Dunphy               =  -2.70      139  |   -1.56 2774 |   -1.14 2657 |  -24.80 3009 |  Central Conn. St.
2872  Leah Middleton            =  -2.71      464  |   -0.90 2359 |   -1.81 2955 |  -11.11 2415 |  NIU
2873  Ruzgar Christina Boyle    =  -2.71      156  |   -2.16 3051 |   -0.55 2158 |  -14.33 2591 |  Manhattan
2874  Kamryn Wilson             =  -2.72      351  |   -0.91 2363 |   -1.81 2956 |   -6.98 2131 |  Lamar University
2875  Taziya Harris             =  -2.72      194  |   -1.43 2699 |   -1.29 2741 |  -26.28 3045 |  Alabama A&M
2876  Maria Kealy               =  -2.72      274  |   -0.35 1900 |   -2.37 3110 |  -13.17 2538 |  Quinnipiac
2877  Julia Webster             =  -2.72      283  |   -1.76 2879 |   -0.97 2512 |  -23.90 2978 |  Stonehill
2878  Bella Edwards             =  -2.72      115  |   -0.98 2402 |   -1.75 2929 |  -20.44 2863 |  Kansas City
2879  Tre'Miyah Berry           =  -2.73      186  |   -1.80 2909 |   -0.93 2492 |  -20.31 2857 |  UNC Asheville
2880  Grace Okih                =  -2.73      177  |   -1.05 2455 |   -1.68 2913 |  -26.45 3051 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  London Gamble             =  -2.74      251  |   -1.93 2966 |   -0.80 2378 |  -19.62 2832 |  UC Riverside
2882  Aaliyah Broadus           =  -2.74      175  |   -1.68 2834 |   -1.06 2599 |  -10.66 2382 |  Wichita St.
2883  Shun'teria Anumele        =  -2.74      144  |   -1.83 2923 |   -0.91 2481 |  -29.31 3099 |  Alabama A&M
2884  Madison Bush-Lewis        =  -2.75      382  |   -3.37 3198 |   +0.62 1047 |   -8.93 2261 |  Winthrop
2885  Lakresha Edwards          =  -2.76      409  |   -1.91 2954 |   -0.86 2436 |   -3.22 1808 |  Fordham
2886  Teagan Colvin             =  -2.77      403  |   -1.20 2570 |   -1.57 2867 |  -22.05 2910 |  Portland St.
2887  Mya Mayberry              =  -2.78      158  |   -0.98 2407 |   -1.79 2948 |  -20.16 2853 |  North Florida
2888  Liana Salamone            =  -2.78      343  |   -1.69 2841 |   -1.09 2613 |  -16.99 2723 |  Central Conn. St.
2889  Anna Lassan               =  -2.78      157  |   -1.41 2684 |   -1.38 2783 |  -16.64 2704 |  Detroit Mercy
2890  Jahzara Leamon            =  -2.79      157  |   -1.77 2896 |   -1.01 2545 |  -34.51 3156 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Nandinkhusel Nyamjav      =  -2.79      372  |   +0.15 1445 |   -2.94 3182 |  -18.60 2793 |  Tennessee St.
2892  Olivia Smith              =  -2.79      457  |   -0.56 2081 |   -2.23 3080 |  -16.07 2682 |  UT Martin
2893  Krystal Haddock           =  -2.79      227  |   -2.04 3007 |   -0.75 2336 |  -22.31 2920 |  Presbyterian
2894  Kaelyn Flowers            =  -2.80      360  |   -0.69 2202 |   -2.11 3046 |  -15.67 2657 |  Kennesaw St.
2895  Ana Zesati                =  -2.80      201  |   -1.17 2542 |   -1.63 2891 |  -14.53 2598 |  Manhattan
2896  Jasmine Felton            =  -2.80      459  |   -0.81 2295 |   -1.99 3009 |  -16.77 2710 |  Campbell
2897  Annika Corcoran           =  -2.81      216  |   -2.48 3121 |   -0.32 1931 |  -12.31 2491 |  Cleveland St.
2898  Alecia Doyle              =  -2.81      268  |   -2.07 3025 |   -0.74 2330 |  -12.53 2512 |  NIU
2899  Kellyn Hunter             =  -2.81      214  |   -1.76 2888 |   -1.05 2582 |  -25.07 3013 |  Bellarmine
2900  Kambili Nelson            =  -2.82      168  |   -1.50 2740 |   -1.32 2756 |  -27.92 3075 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Riley Rismiller           =  -2.82      258  |   -1.06 2468 |   -1.76 2940 |  -22.17 2917 |  Kent St.
2902  Mercy Lasu                =  -2.82      145  |   -1.71 2848 |   -1.12 2638 |  -34.00 3151 |  Morgan St.
2903  Alexiz Graise             =  -2.83      114  |   -2.05 3012 |   -0.78 2363 |  -35.05 3161 |  Morgan St.
2904  Pearson McVay             =  -2.83      129  |   -2.39 3103 |   -0.44 2047 |  -28.49 3087 |  Little Rock
2905  Shaniyah McCarthy         =  -2.83      152  |   -0.61 2132 |   -2.22 3077 |  -27.33 3066 |  Florida A&M
2906  Anaja Hall                =  -2.84      118  |   -2.12 3037 |   -0.71 2308 |  -47.31 3206 |  Southern U.
2907  Sydney Pettis             =  -2.84      120  |   -1.77 2894 |   -1.07 2601 |  -41.94 3196 |  Texas Southern
2908  Julieta Ceja              =  -2.85      490  |   -2.94 3172 |   +0.09 1531 |  -15.07 2629 |  South Alabama
2909  Jamaria Freeman           =  -2.85      356  |   -2.52 3127 |   -0.34 1940 |  -15.66 2656 |  UNC Asheville
2910  Evelyn Tounkara           =  -2.85      385  |   -1.38 2668 |   -1.47 2835 |  -17.24 2736 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kailani Merrell           =  -2.85      157  |   -2.01 2994 |   -0.84 2420 |  -10.03 2333 |  George Mason
2912  Nyah Hardy                =  -2.86      167  |   -1.86 2935 |   -1.00 2538 |  -24.59 2997 |  Eastern Ill.
2913  Myla Benton               =  -2.86      205  |   -1.08 2486 |   -1.79 2946 |   -9.92 2324 |  Temple
2914  Meioshe Mason             =  -2.86      225  |   -1.62 2809 |   -1.24 2718 |  -21.76 2903 |  Eastern Ill.
2915  Mireia Mustaros           =  -2.86      397  |   -1.81 2915 |   -1.06 2591 |  -23.30 2959 |  Evansville
2916  Neta Mayshar              =  -2.88      139  |   -1.59 2789 |   -1.29 2738 |  -11.26 2429 |  Vermont
2917  Taylor Donaldson          =  -2.88      347  |   -0.80 2285 |   -2.08 3037 |  -18.27 2780 |  Wyoming
2918  Sophia Georgiades         =  -2.88      371  |   -1.35 2654 |   -1.53 2857 |   -9.04 2269 |  Boston U.
2919  Amber Howard              =  -2.88      255  |   -1.29 2618 |   -1.59 2876 |  -23.18 2954 |  Coppin St.
2920  Raven LeXander            =  -2.88      186  |   -2.10 3031 |   -0.78 2361 |  -22.65 2933 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Tocarra Johnson           =  -2.89      146  |   -2.05 3010 |   -0.84 2412 |  -16.70 2706 |  Winthrop
2922  Alexis Swillis            =  -2.89      363  |   -1.28 2614 |   -1.61 2884 |  -12.35 2497 |  Nevada
2923  Grace Lanier              =  -2.90      446  |   -1.01 2426 |   -1.88 2978 |  -16.68 2705 |  Georgia St.
2924  Anja Bukvic               =  -2.90      171  |   -1.06 2467 |   -1.84 2966 |  -10.54 2374 |  Northeastern
2925  Maryan Eniafe             =  -2.91      119  |   -1.51 2749 |   -1.40 2793 |  -21.73 2902 |  Colgate
2926  Erin Henry                =  -2.91      353  |   -2.04 3006 |   -0.87 2442 |  -14.59 2603 |  ULM
2927  Lillian Merow             =  -2.91      151  |   -0.66 2171 |   -2.25 3090 |  -29.77 3104 |  Southeastern La.
2928  Ebony Taylor-Smith        =  -2.91      300  |   -0.88 2343 |   -2.03 3023 |  -20.90 2880 |  Long Beach St.
2929  Savannah Stoker           =  -2.91      346  |   +0.65 1048 |   -3.56 3207 |  -16.87 2715 |  Utah Tech
2930  Aliza Murray              =  -2.91      190  |   -2.46 3116 |   -0.45 2058 |  -26.84 3057 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Oliwia Pelka              =  -2.91      302  |   -1.05 2457 |   -1.86 2974 |  -15.75 2660 |  Eastern Mich.
2932  Amanda Ajobiewe           =  -2.92      343  |   -1.48 2728 |   -1.44 2816 |   -2.71 1754 |  Georgetown
2933  Dallas Pierce             =  -2.92      106  |   -1.93 2964 |   -0.99 2530 |  -33.41 3144 |  Delaware St.
2934  Kristen Kelly             =  -2.92      412  |   -1.50 2743 |   -1.42 2804 |  -22.05 2909 |  Merrimack
2935  Kate Allard               =  -2.92      406  |   -0.28 1838 |   -2.64 3147 |   -8.18 2223 |  Boston U.
2936  Fleur Gamal               =  -2.93      224  |   -1.96 2978 |   -0.97 2516 |  -17.33 2739 |  Colgate
2937  Mikayla Taborn            =  -2.94      188  |   -2.19 3059 |   -0.75 2339 |  -22.37 2924 |  Campbell
2938  Ella Pelletier            =  -2.94      377  |   -1.23 2593 |   -1.71 2918 |  -21.96 2907 |  Stonehill
2939  Da'Naya Ross              =  -2.95      389  |   -0.03 1604 |   -2.92 3179 |  -24.37 2990 |  Grambling
2940  Dru Carlton               =  -2.96      348  |   +0.23 1385 |   -3.18 3193 |  -26.46 3052 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Londyn Walker             =  -2.96      276  |   -2.52 3129 |   -0.44 2044 |  -17.15 2731 |  Alabama St.
2942  Aloni Oliver              =  -2.96      173  |   -0.98 2403 |   -1.98 3007 |  -23.09 2950 |  CSU Bakersfield
2943  Savannah Davis            =  -2.97      413  |   -0.40 1936 |   -2.56 3135 |   -8.46 2239 |  Tennessee Tech
2944  Kayla Lindsey             =  -2.98      298  |   -2.16 3049 |   -0.82 2396 |  -15.16 2633 |  ULM
2945  Kendal Moxey              =  -2.98      311  |   -0.59 2116 |   -2.39 3113 |  -19.75 2839 |  Le Moyne
2946  Keanna Coburn             =  -2.99      176  |   -1.69 2842 |   -1.30 2747 |  -28.57 3091 |  Mississippi Val.
2947  Indiya Bowen              =  -3.00      369  |   -1.15 2536 |   -1.85 2967 |  -17.53 2747 |  Ark.-Pine Bluff
2948  Ashley Buragas            =  -3.00      309  |   -2.06 3018 |   -0.94 2506 |  -18.95 2810 |  Le Moyne
2949  Abby Price                =  -3.00      269  |   -1.78 2898 |   -1.22 2708 |  -18.13 2772 |  Maine
2950  Lanae Riley               =  -3.01      362  |   -0.35 1897 |   -2.66 3153 |  -20.81 2873 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Mariah Jones              =  -3.01      183  |   -1.12 2515 |   -1.89 2983 |  -31.75 3126 |  Delaware St.
2952  Camryn Golston            =  -3.01      394  |   -0.43 1951 |   -2.59 3138 |  -17.07 2728 |  South Alabama
2953  Dekyra Mitchell           =  -3.02      189  |   -1.22 2582 |   -1.80 2951 |  -39.92 3191 |  Alcorn
2954  Kyla Hayes                =  -3.02      285  |   -0.54 2054 |   -2.49 3124 |   -4.76 1961 |  St. Bonaventure
2955  Simone Lewis              =  -3.02      178  |   -2.53 3132 |   -0.50 2110 |  -18.04 2767 |  Holy Cross
2956  Mireia Jurado             =  -3.03      259  |   -1.09 2499 |   -1.94 2996 |  -15.25 2638 |  Loyola Chicago
2957  Lila Posthuma             =  -3.04      298  |   -0.87 2340 |   -2.16 3060 |   -9.83 2316 |  Bradley
2958  Natalie Huff              =  -3.04      349  |   -0.96 2390 |   -2.08 3038 |  -20.70 2870 |  Southeastern La.
2959  Alexa Washington          =  -3.05      329  |   -2.44 3112 |   -0.61 2204 |  -11.73 2465 |  North Florida
2960  Nikki Stanic              =  -3.06      227  |   -1.22 2581 |   -1.84 2965 |  -17.58 2750 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Carlota Rey Martinez      =  -3.07      171  |   -1.94 2968 |   -1.13 2645 |  -15.04 2626 |  Bradley
2962  Elena Bertrand            =  -3.07      220  |   -2.56 3135 |   -0.50 2115 |  -17.05 2726 |  Lipscomb
2963  Aliyah Collins            =  -3.07      397  |   -0.78 2269 |   -2.29 3100 |  -19.98 2849 |  Southeastern La.
2964  Olivia Alvarez            =  -3.08      458  |   -1.92 2957 |   -1.16 2670 |  -12.35 2496 |  Maine
2965  Giselle Dogan             =  -3.08      145  |   -1.20 2572 |   -1.88 2975 |  -19.54 2825 |  SIUE
2966  Selenay Tanik             =  -3.09      354  |   -0.88 2345 |   -2.21 3075 |  -23.24 2957 |  Charleston So.
2967  Solene Jackson            =  -3.12      177  |   -2.05 3015 |   -1.07 2600 |  -16.61 2703 |  Jacksonville St.
2968  Kayla Martin              =  -3.12      294  |   -2.61 3141 |   -0.51 2120 |  -23.46 2962 |  Gardner-Webb
2969  Merit Innocent            =  -3.12      348  |   -1.06 2466 |   -2.06 3031 |  -26.87 3058 |  Morgan St.
2970  Yazmin Edwards            =  -3.13      174  |   -2.74 3156 |   -0.39 1992 |  -13.49 2549 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Clara Glad                =  -3.14      473  |   -2.04 3004 |   -1.10 2621 |  -18.11 2770 |  Eastern Ill.
2972  Mazzy O'Brien             =  -3.14      233  |   -2.00 2989 |   -1.14 2658 |  -24.72 3005 |  Chicago St.
2973  Molly Masingale           =  -3.15      287  |   -1.76 2884 |   -1.38 2786 |  -14.10 2577 |  Wofford
2974  Paula Acin                =  -3.17      168  |   -3.00 3179 |   -0.17 1812 |  -11.62 2460 |  FIU
2975  Eli Clark                 =  -3.17      367  |   -1.76 2885 |   -1.40 2798 |  -18.63 2794 |  Le Moyne
2976  Gianna Ericksen           =  -3.17      271  |   -2.07 3026 |   -1.10 2622 |  -30.97 3116 |  LSU New Orleans
2977  Dylande Innocent          =  -3.18      159  |   -0.94 2381 |   -2.24 3085 |  -25.96 3034 |  Presbyterian
2978  Stella Sgro               =  -3.18      151  |   -2.12 3036 |   -1.06 2588 |  -38.34 3184 |  Wagner
2979  Keelie Kronberger         =  -3.19      289  |   -1.03 2443 |   -2.15 3055 |  -17.50 2744 |  Oral Roberts
2980  Emma Dasovich             =  -3.19      268  |   -1.76 2883 |   -1.43 2807 |  -24.16 2984 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Aretha Linger             =  -3.19      309  |   -1.55 2770 |   -1.64 2894 |  -20.64 2869 |  Presbyterian
2982  Shania Nichols            =  -3.20      182  |   -1.39 2675 |   -1.81 2954 |  -18.65 2798 |  Kennesaw St.
2983  Megan Sias                =  -3.20      304  |   -1.08 2483 |   -2.13 3050 |  -26.64 3053 |  Stonehill
2984  Kailyn Berry              =  -3.20      293  |   -1.40 2682 |   -1.80 2949 |  -22.33 2921 |  Long Beach St.
2985  Kayla Sullivan            =  -3.21      152  |   -1.56 2776 |   -1.64 2895 |  -23.74 2971 |  Kennesaw St.
2986  Laura Ring                =  -3.21      288  |   -1.19 2563 |   -2.02 3019 |  -10.05 2335 |  Manhattan
2987  Nisaa Muhammad            =  -3.21      214  |   -2.71 3149 |   -0.50 2114 |  -10.89 2397 |  UT Arlington
2988  Daniella Matus            =  -3.21      165  |   -1.20 2566 |   -2.02 3020 |  -17.90 2762 |  Delaware
2989  Maya McCorkle             =  -3.21      371  |   -2.39 3105 |   -0.82 2393 |  -26.90 3060 |  Delaware St.
2990  Olivia Vick               =  -3.22      207  |   -0.03 1600 |   -3.19 3194 |  -24.60 2998 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kendall Dykstra           =  -3.25      257  |   -1.31 2630 |   -1.94 2994 |  -20.74 2872 |  Utah Tech
2992  Nicora Patrick            =  -3.25      164  |   -1.85 2929 |   -1.40 2797 |  -23.88 2976 |  Central Conn. St.
2993  Lena Most                 =  -3.26      135  |   -0.90 2361 |   -2.35 3108 |  -28.33 3082 |  Cal Poly
2994  Lihi Azouri               =  -3.26      231  |   -0.95 2383 |   -2.31 3102 |  -21.15 2887 |  Saint Mary's (CA)
2995  Breana Delaney            =  -3.26      304  |   -2.06 3019 |   -1.20 2697 |  -24.43 2992 |  Stonehill
2996  Caroline Eaglin           =  -3.27      232  |   -2.14 3041 |   -1.13 2647 |  -26.38 3048 |  Northern Ky.
2997  MADDIE.PENNEY             =  -3.27      325  |   -1.82 2920 |   -1.45 2825 |  -18.42 2785 |  UT Martin
2998  JADORE.HAYES.HAYES        =  -3.27      319  |   -1.08 2491 |   -2.19 3066 |  -14.73 2612 |  South Carolina St.
2999  Ava Sollenne              =  -3.29      212  |   -0.91 2367 |   -2.38 3111 |  -15.86 2666 |  Quinnipiac
3000  Emilie Sorensen           =  -3.30      414  |   -2.11 3034 |   -1.19 2685 |  -12.55 2514 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kaylynn Janes             =  -3.30      219  |   -2.59 3139 |   -0.71 2307 |  -18.24 2779 |  UNI
3002  Talia Harris              =  -3.31      342  |   -1.14 2529 |   -2.17 3061 |  -22.15 2916 |  Kent St.
3003  Kendal Robinson           =  -3.32      212  |   -1.46 2719 |   -1.85 2970 |  -10.35 2362 |  Wichita St.
3004  Hailey Buckman            =  -3.32      400  |   -1.12 2514 |   -2.20 3072 |  -19.85 2843 |  Southeast Mo. St.
3005  Natalie Barnes            =  -3.32      265  |   -1.50 2744 |   -1.82 2957 |  -16.13 2683 |  Samford
3006  Jadaya Branch             =  -3.32      383  |   -1.24 2597 |   -2.09 3042 |  -25.74 3032 |  LSU New Orleans
3007  Triniti Ralston           =  -3.33      314  |   -2.62 3143 |   -0.71 2305 |  -25.23 3017 |  Bellarmine
3008  Iva Medugorac             =  -3.33      367  |   -1.84 2925 |   -1.49 2844 |  -24.05 2980 |  Charleston So.
3009  Janiya Murphy             =  -3.33      181  |   -1.90 2951 |   -1.44 2815 |  -34.14 3152 |  Prairie View
3010  Karmen McDuffie           =  -3.34      106  |   -1.76 2886 |   -1.58 2872 |  -40.17 3193 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Zaria Hurston             =  -3.34      246  |   -2.23 3076 |   -1.10 2624 |  -38.96 3188 |  Southern U.
3012  Phoena Dadson             =  -3.35      137  |   -1.87 2939 |   -1.48 2838 |  -32.09 3132 |  Stonehill
3013  Ebere Egbirika            =  -3.35      216  |   -1.69 2843 |   -1.66 2907 |  -24.63 3000 |  Saint Peter's
3014  Kenadi Banks              =  -3.36      138  |   -1.42 2694 |   -1.95 2999 |  -42.88 3198 |  N.C. Central
3015  Naiya Carney              =  -3.37      248  |   -3.25 3190 |   -0.11 1758 |  -22.94 2945 |  A&M-Corpus Christi
3016  Sara Barhoum              =  -3.39      294  |   -1.34 2648 |   -2.05 3027 |  -25.31 3020 |  Portland St.
3017  Praise Matthews           =  -3.40      147  |   -2.39 3104 |   -1.01 2550 |  -28.55 3088 |  Le Moyne
3018  Morgan Boyd               =  -3.42      181  |   -0.11 1681 |   -3.31 3197 |  -22.33 2922 |  McNeese
3019  Briana Young              =  -3.42      220  |   -1.89 2947 |   -1.54 2860 |  -15.38 2643 |  Buffalo
3020  Chloe Sisco               =  -3.42      229  |   -2.22 3073 |   -1.21 2700 |  -26.24 3043 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Corniya Clay              =  -3.43      253  |   -1.72 2854 |   -1.71 2919 |  -14.84 2616 |  Canisius
3022  Kennedy Coles             =  -3.43      188  |   -1.87 2940 |   -1.56 2865 |  -28.39 3086 |  Niagara
3023  Ahmani Klabunde           =  -3.44      271  |   -0.73 2232 |   -2.71 3161 |  -14.53 2597 |  Queens (NC)
3024  Tanavia Turpin            =  -3.44      348  |   -2.59 3138 |   -0.86 2435 |  -15.38 2642 |  New Haven
3025  Bailey Burns              =  -3.45      190  |   -2.44 3111 |   -1.01 2552 |  -43.61 3203 |  Texas Southern
3026  Nihoa Dunn                =  -3.51      334  |   -0.66 2169 |   -2.85 3171 |  -24.07 2981 |  Portland St.
3027  Nyaluak Dak               =  -3.52      194  |   -1.25 2605 |   -2.27 3095 |  -22.60 2931 |  Omaha
3028  Mimi Lazarevic            =  -3.52      154  |   -0.29 1842 |   -3.23 3196 |  -25.72 3031 |  UT Martin
3029  Olivia Austin             =  -3.52      303  |   -3.12 3183 |   -0.40 2005 |  -12.66 2519 |  Dartmouth
3030  Nahia Esnaola             =  -3.53      193  |   -1.70 2847 |   -1.83 2961 |  -36.53 3170 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ella Wedin                =  -3.53      220  |   -1.95 2973 |   -1.58 2873 |  -23.98 2979 |  Saint Mary's (CA)
3032  Rylan Buschell            =  -3.54      257  |   -2.97 3176 |   -0.57 2173 |  -28.55 3089 |  Central Mich.
3033  Ava Smith                 =  -3.55      331  |   -1.17 2548 |   -2.38 3112 |  -18.59 2792 |  Utah Tech
3034  Marianah Achol            =  -3.56      266  |   -1.92 2958 |   -1.64 2898 |  -37.53 3178 |  Texas Southern
3035  Haley Poser               =  -3.56      315  |   -1.38 2671 |   -2.18 3065 |  -16.83 2712 |  Lafayette
3036  Asia Keels                =  -3.57      365  |   -2.18 3056 |   -1.39 2790 |  -23.52 2964 |  Norfolk St.
3037  Cadence Johnson           =  -3.58      159  |   -2.45 3114 |   -1.13 2650 |  -21.73 2901 |  UAlbany
3038  Jade Brown                =  -3.58      245  |   -3.28 3191 |   -0.30 1913 |  -19.67 2835 |  Omaha
3039  Sophie Chard Peloquin     =  -3.59      126  |   -0.84 2315 |   -2.75 3165 |  -31.99 3131 |  UT Martin
3040  Terren Coffil             =  -3.59      425  |   -0.56 2084 |   -3.03 3188 |  -17.52 2746 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Amy Pateman               =  -3.59      124  |   -1.74 2867 |   -1.86 2973 |  -30.87 3113 |  UC Riverside
3042  Cassidy Gladney           =  -3.59      281  |   -1.60 2797 |   -1.99 3010 |  -22.93 2944 |  Jackson St.
3043  Izabella Asp              =  -3.60      173  |   -0.97 2396 |   -2.63 3145 |  -14.69 2609 |  UMass Lowell
3044  Katarina Veljovic         =  -3.61      274  |   -1.95 2974 |   -1.65 2902 |  -26.70 3054 |  Niagara
3045  Yar Manyiel               =  -3.61      187  |   -2.94 3173 |   -0.66 2258 |  -24.77 3008 |  Southeast Mo. St.
3046  Dessirae Ulmer            =  -3.64      158  |   -2.00 2988 |   -1.64 2897 |  -29.90 3105 |  Cal Poly
3047  Aaliyah Youngblood        =  -3.65      444  |   +0.40 1259 |   -4.04 3212 |   -7.29 2164 |  Indiana St.
3048  Sophia Ross               =  -3.65      157  |   -2.36 3097 |   -1.29 2740 |  -25.28 3019 |  UNC Asheville
3049  Mia Smith                 =  -3.65      196  |   -1.55 2768 |   -2.10 3044 |  -24.19 2986 |  Lipscomb
3050  Janessa Williams          =  -3.66      342  |   -1.71 2850 |   -1.95 3000 |  -17.12 2730 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Michaela Bogans           =  -3.66      327  |   -3.21 3187 |   -0.46 2061 |  -34.35 3155 |  Texas Southern
3052  Caitlin Lord              =  -3.66      107  |   -2.20 3063 |   -1.46 2828 |  -37.09 3176 |  A&M-Corpus Christi
3053  Kristen Johnson           =  -3.66      236  |   -1.59 2791 |   -2.07 3033 |  -22.69 2934 |  Florida A&M
3054  Sana'a Garrett            =  -3.67      305  |   -1.49 2736 |   -2.18 3063 |  -24.64 3002 |  Norfolk St.
3055  Vanessa Wimberly          =  -3.67      294  |   -2.00 2991 |   -1.67 2908 |  -23.82 2973 |  Alabama A&M
3056  LaNicia Parker            =  -3.68      360  |   -1.70 2846 |   -1.98 3006 |  -18.20 2776 |  UNC Asheville
3057  Noemi Arvai               =  -3.68      326  |   -2.11 3032 |   -1.57 2866 |  -24.24 2987 |  Long Beach St.
3058  Alonna Poole              =  -3.68      104  |   -1.28 2616 |   -2.40 3115 |  -46.36 3205 |  Morehead St.
3059  Danaeja Romero- Ah Sam    =  -3.68      313  |   -1.46 2714 |   -2.23 3079 |  -23.11 2951 |  Georgia St.
3060  Sierra Chambers           =  -3.69      416  |   -1.86 2936 |   -1.83 2960 |  -11.25 2427 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Sidney Skrobot            =  -3.69      147  |   -3.16 3184 |   -0.53 2139 |  -26.18 3041 |  Western Ill.
3062  Lamaria Estridge          =  -3.70      270  |   -1.36 2656 |   -2.34 3106 |  -21.78 2905 |  Saint Peter's
3063  Janae Tyler               =  -3.70      177  |   -1.56 2775 |   -2.14 3052 |  -27.97 3077 |  Kent St.
3064  DeAvion Wilson            =  -3.70      343  |   -1.76 2881 |   -1.95 2998 |  -33.50 3145 |  Texas Southern
3065  Nina Višnjevac            =  -3.71      231  |   -0.54 2055 |   -3.17 3191 |  -20.09 2850 |  American
3066  Payton Miller             =  -3.73      380  |   -2.48 3119 |   -1.26 2723 |  -18.81 2807 |  Northwestern St.
3067  Ixana Winters             =  -3.73      390  |   -1.68 2835 |   -2.06 3029 |  -25.55 3029 |  Mississippi Val.
3068  Keona McGee               =  -3.74      421  |   -1.10 2500 |   -2.64 3148 |  -23.26 2958 |  Chicago St.
3069  Jaida Helm                =  -3.75      281  |   -1.19 2559 |   -2.56 3134 |  -30.26 3109 |  Delaware St.
3070  Lucia Chico Fernandez     =  -3.75      128  |   -1.55 2771 |   -2.20 3074 |  -36.45 3166 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Demya Porter              =  -3.76      219  |   -2.26 3082 |   -1.49 2846 |  -37.60 3181 |  Southern U.
3072  Alana Shields             =  -3.77      199  |   -1.69 2844 |   -2.08 3034 |  -37.70 3182 |  Prairie View
3073  TRINITY.BUTLER            =  -3.78      272  |   -2.24 3078 |   -1.54 2859 |  -16.04 2680 |  South Carolina St.
3074  Lauren Nelson             =  -3.78      222  |   -1.78 2897 |   -2.00 3013 |  -42.58 3197 |  Alcorn
3075  Jamie Kent                =  -3.79      405  |   -1.43 2703 |   -2.36 3109 |  -22.79 2937 |  Merrimack
3076  Kailey Kalet              =  -3.79      228  |   -1.51 2752 |   -2.28 3096 |  -15.42 2645 |  Loyola Maryland
3077  Reese Roggenburk          =  -3.80      262  |   -2.68 3147 |   -1.11 2632 |  -26.42 3049 |  Stonehill
3078  Molly Corcoran            =  -3.81      124  |   -0.85 2323 |   -2.96 3183 |  -27.15 3064 |  Colgate
3079  Princess Anderson         =  -3.81      346  |   -2.16 3050 |   -1.65 2899 |  -27.51 3070 |  Grambling
3080  Payton Futch              =  -3.84      228  |   -1.64 2820 |   -2.20 3070 |  -22.84 2940 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Joy Osigwe                =  -3.84      142  |   -1.61 2804 |   -2.23 3082 |  -23.07 2949 |  Fordham
3082  Dezuray McGill            =  -3.85      255  |   -1.99 2987 |   -1.86 2971 |  -16.93 2719 |  North Florida
3083  Maja Dilen                =  -3.86      240  |   -1.62 2812 |   -2.23 3083 |  -24.67 3004 |  Wright St.
3084  Jailynn Clayton           =  -3.86      303  |   -2.95 3174 |   -0.91 2478 |  -24.96 3010 |  UMES
3085  Maren McKenna             =  -3.88      127  |   -2.28 3084 |   -1.60 2881 |  -22.17 2918 |  Utah Valley
3086  Persais Williams          =  -3.88      235  |   -2.49 3122 |   -1.39 2788 |  -25.08 3014 |  Florida A&M
3087  Mackenzie Joseph          =  -3.89      176  |   -2.21 3067 |   -1.68 2912 |  -34.96 3160 |  LSU New Orleans
3088  Dacarra Ward              =  -3.89      294  |   -1.93 2962 |   -1.96 3003 |  -22.11 2914 |  Southeast Mo. St.
3089  Aunyai' Deere             =  -3.91      318  |   -1.89 2950 |   -2.01 3018 |  -24.60 2999 |  Chicago St.
3090  Jade Campbell             =  -3.91      146  |   -1.99 2985 |   -1.92 2989 |  -38.77 3187 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Becca Milon               =  -3.91      320  |   -1.90 2952 |   -2.01 3016 |  -21.32 2893 |  Northwestern St.
3092  Faye Williams             =  -3.93      272  |   -2.84 3163 |   -1.09 2610 |  -25.02 3011 |  Southeast Mo. St.
3093  Lenora Nkangwen           =  -3.94      204  |   -2.84 3162 |   -1.11 2629 |  -31.79 3127 |  Mount St. Mary's
3094  Alana Powell              =  -3.95      433  |   -2.47 3118 |   -1.47 2836 |  -22.58 2930 |  Mount St. Mary's
3095  Bray'ana Miles            =  -3.95      495  |   -2.53 3131 |   -1.42 2803 |  -23.53 2965 |  Coppin St.
3096  Gaia Castelli             =  -3.96      261  |   -1.73 2864 |   -2.23 3081 |  -27.47 3069 |  Northern Ky.
3097  Kiyla Fowler              =  -3.97      233  |   -1.42 2696 |   -2.55 3132 |  -28.34 3083 |  Mount St. Mary's
3098  Dejah Morris              =  -3.99      219  |   -1.84 2926 |   -2.15 3056 |  -37.58 3179 |  Texas Southern
3099  Noelle Hubert             =  -4.01      388  |   -2.20 3061 |   -1.81 2953 |  -23.51 2963 |  Northern Ky.
3100  Taryn Thompson            =  -4.03      260  |   -2.18 3055 |   -1.85 2968 |  -30.94 3114 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ella Meabon               =  -4.03      338  |   -2.29 3087 |   -1.74 2927 |  -15.48 2649 |  Colgate
3102  Blessing Teamer           =  -4.05      197  |   -2.58 3137 |   -1.47 2834 |  -30.66 3112 |  Little Rock
3103  Amanda Baumgarte          =  -4.08      355  |   -2.37 3100 |   -1.71 2920 |  -11.32 2433 |  Manhattan
3104  Asia Wilson               =  -4.09      339  |   -1.41 2689 |   -2.67 3157 |  -14.08 2575 |  Buffalo
3105  Addison Melton            =  -4.09      372  |   -1.47 2721 |   -2.62 3144 |  -20.38 2860 |  Tennessee St.
3106  Samari Taylor             =  -4.10      372  |   -1.86 2934 |   -2.24 3089 |  -27.02 3062 |  Coppin St.
3107  Kati Ollilainen           =  -4.10      377  |   -3.04 3181 |   -1.06 2593 |  -18.86 2809 |  Wyoming
3108  Tacko Sy                  =  -4.10      153  |   -1.91 2955 |   -2.19 3067 |  -40.00 3192 |  Bellarmine
3109  Madison Holden            =  -4.11      350  |   -0.78 2266 |   -3.33 3200 |  -26.03 3037 |  Grambling
3110  Laila Hankerson           =  -4.11      270  |   -2.33 3092 |   -1.78 2945 |  -18.20 2777 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Jordan Jackson            =  -4.12      384  |   -0.64 2154 |   -3.48 3205 |  -18.01 2766 |  Houston Christian
3112  Violeta Rojas             =  -4.12      279  |   -2.31 3089 |   -1.81 2952 |  -27.12 3063 |  Niagara
3113  Hillary Offing            =  -4.13      199  |   -1.75 2872 |   -2.39 3114 |  -20.34 2859 |  Valparaiso
3114  Annarose Tyre             =  -4.14      472  |   -1.33 2639 |   -2.81 3166 |  -13.65 2557 |  West Florida
3115  Nseije Ortiz              =  -4.15      310  |   -2.96 3175 |   -1.20 2691 |  -18.54 2790 |  CSU Bakersfield
3116  Tajenae Gooden            =  -4.16      369  |   -0.75 2251 |   -3.41 3203 |  -31.59 3123 |  LSU New Orleans
3117  Leekaya Burke Perryman    =  -4.18      137  |   -1.63 2815 |   -2.55 3133 |  -35.35 3162 |  Omaha
3118  Laynee Torres-Kahapea     =  -4.20      368  |   -1.76 2878 |   -2.45 3119 |  -24.45 2993 |  Portland St.
3119  Mariam Alowonle           =  -4.20      159  |   -2.05 3017 |   -2.15 3053 |  -43.38 3202 |  Grambling
3120  Katie Leonard             =  -4.23      291  |   -1.98 2982 |   -2.26 3092 |  -15.95 2673 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Valentina Saric           =  -4.25      369  |   -3.54 3202 |   -0.70 2299 |  -24.30 2988 |  Mount St. Mary's
3122  Coumba Keita              =  -4.25      244  |   -3.87 3209 |   -0.38 1985 |  -30.52 3110 |  Bellarmine
3123  Layla Mapp                =  -4.28      125  |   -1.74 2868 |   -2.54 3131 |  -46.10 3204 |  Wagner
3124  Jaela Smith               =  -4.28      233  |   -2.36 3098 |   -1.92 2991 |  -42.91 3199 |  Alcorn
3125  Sylia Vigka               =  -4.29      105  |   -2.14 3040 |   -2.15 3057 |  -50.18 3210 |  Wagner
3126  Sophia Zufelt             =  -4.30      314  |   -1.85 2932 |   -2.45 3120 |  -20.74 2871 |  Utah Tech
3127  Micah Cooper              =  -4.34      240  |   -1.28 2615 |   -3.06 3190 |  -32.71 3140 |  Southeastern La.
3128  Johari Hall               =  -4.36      157  |   -1.63 2813 |   -2.73 3162 |  -31.26 3120 |  Lafayette
3129  Marina Artero             =  -4.36      500  |   -2.92 3167 |   -1.44 2814 |  -23.88 2975 |  Evansville
3130  Zoe Newland               =  -4.38      332  |   -2.12 3035 |   -2.25 3091 |  -23.12 2953 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Jazlyn Johnson            =  -4.38      127  |   -1.77 2892 |   -2.61 3141 |  -49.86 3209 |  Alcorn
3132  Sille-Liis Mölder         =  -4.41      253  |   -2.20 3065 |   -2.20 3073 |  -23.73 2970 |  A&M-Corpus Christi
3133  Jah'Nae Stevens           =  -4.42      145  |   -1.83 2924 |   -2.59 3139 |  -32.52 3136 |  Central Conn. St.
3134  CHASE.THOMAS              =  -4.43      534  |   -2.34 3094 |   -2.09 3043 |  -12.59 2517 |  South Carolina St.
3135  Chrishunti Walker         =  -4.45      139  |   -2.73 3153 |   -1.72 2922 |  -52.31 3213 |  Alcorn
3136  Janai Jordan              =  -4.46      377  |   -2.71 3150 |   -1.75 2933 |  -16.25 2690 |  West Florida
3137  Zara Sestan               =  -4.47      403  |   -3.69 3205 |   -0.78 2360 |  -26.37 3047 |  Charleston So.
3138  Makayla Legette           =  -4.48      388  |   -2.83 3161 |   -1.65 2900 |  -27.02 3061 |  Gardner-Webb
3139  Jada Landers              =  -4.50      208  |   -2.89 3165 |   -1.61 2883 |  -38.76 3186 |  Texas Southern
3140  Sarah Hurley              =  -4.50      258  |   -1.97 2980 |   -2.53 3130 |  -15.19 2635 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Gabrielle Edo             =  -4.51      256  |   -2.78 3158 |   -1.72 2923 |  -34.71 3158 |  LSU New Orleans
3142  Valentina Vrcan           =  -4.53      323  |   -2.00 2992 |   -2.53 3129 |  -20.81 2874 |  Central Conn. St.
3143  Favour Anyaele            =  -4.55      343  |   -3.92 3210 |   -0.63 2224 |  -21.21 2889 |  Stetson
3144  Courtney Swider           =  -4.55      179  |   -2.12 3038 |   -2.43 3116 |  -25.50 3026 |  Wofford
3145  Agatha Agba               =  -4.56      191  |   -2.44 3110 |   -2.12 3049 |  -39.65 3189 |  Wagner
3146  Avani Tella               =  -4.59      273  |   -3.57 3203 |   -1.02 2558 |  -13.76 2562 |  Mercer
3147  Olivia Borsutzki          =  -4.63      324  |   -2.79 3159 |   -1.84 2963 |  -27.82 3074 |  Merrimack
3148  Genesis Schneeberg        =  -4.63      303  |   -2.28 3086 |   -2.35 3107 |  -23.59 2967 |  Campbell
3149  Alaina Nettles            =  -4.63      133  |   -1.79 2905 |   -2.84 3168 |  -43.22 3200 |  Charleston So.
3150  Abigail Shoff             =  -4.64      353  |   -2.32 3091 |   -2.31 3103 |  -21.23 2890 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Kayce Hyman               =  -4.68      311  |   -2.78 3157 |   -1.91 2988 |  -29.07 3095 |  Bellarmine
3152  Taylor Crawford           =  -4.69      150  |   -1.72 2859 |   -2.97 3184 |  -37.60 3180 |  Mississippi Val.
3153  Asha Walker               =  -4.70      172  |   -2.52 3130 |   -2.18 3064 |  -31.85 3129 |  A&M-Corpus Christi
3154  Eboni Clay                =  -4.70      444  |   -3.69 3204 |   -1.01 2547 |  -27.34 3067 |  N.C. Central
3155  Talia Zurinskas           =  -4.72      155  |   -1.67 2833 |   -3.04 3189 |  -30.14 3108 |  Lafayette
3156  Alisha Nunley             =  -4.72      226  |   -3.36 3197 |   -1.36 2773 |  -43.29 3201 |  Southern U.
3157  Rhian Comery              =  -4.72      432  |   -0.39 1922 |   -4.34 3214 |  -28.39 3085 |  LSU New Orleans
3158  Diamond Fields            =  -4.73      208  |   -2.47 3117 |   -2.26 3094 |  -14.41 2595 |  St. Bonaventure
3159  Jayden Scott              =  -4.73      463  |   -2.03 3001 |   -2.71 3160 |  -22.65 2932 |  Evansville
3160  Niah Rhodes               =  -4.74      317  |   -0.78 2265 |   -3.97 3210 |  -23.11 2952 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Mahogany Cottingham       =  -4.75      280  |   -3.85 3208 |   -0.90 2470 |  -32.60 3138 |  Delaware St.
3162  Delaney Cooper            =  -4.75      205  |   -2.56 3134 |   -2.19 3068 |  -33.30 3142 |  Coppin St.
3163  Chloe Crawford            =  -4.78      206  |   -2.17 3052 |   -2.61 3143 |  -36.46 3167 |  N.C. Central
3164  Bryana Block              =  -4.80      441  |   -3.34 3196 |   -1.46 2830 |  -28.10 3080 |  Mississippi Val.
3165  Kaylie Carr               =  -4.81      261  |   -2.50 3126 |   -2.32 3104 |  -35.92 3164 |  Prairie View
3166  Zainab Olalekan           =  -4.83      194  |   -1.97 2981 |   -2.86 3173 |  -19.62 2831 |  UTEP
3167  Jayla Cornelius           =  -4.84      322  |   -2.18 3053 |   -2.66 3155 |  -37.38 3177 |  Texas Southern
3168  Dzenifera Rieksta         =  -4.86      260  |   -2.01 2995 |   -2.85 3172 |  -30.58 3111 |  Northern Ky.
3169  Amira Ofunniyin           =  -4.86      241  |   -2.64 3144 |   -2.23 3078 |  -32.65 3139 |  Gardner-Webb
3170  Emerson Thompson          =  -4.87      295  |   -2.61 3142 |   -2.26 3093 |  -23.87 2974 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Jailenn Green             =  -4.90      231  |   -2.26 3079 |   -2.65 3150 |  -33.69 3148 |  Central Mich.
3172  Sophie Locatelli          =  -4.93      482  |   -3.30 3194 |   -1.63 2888 |  -18.81 2806 |  Stetson
3173  Gabby Sweeney             =  -4.93      218  |   -2.82 3160 |   -2.11 3048 |  -14.00 2570 |  Rider
3174  Mihjae Hayes              =  -4.95      470  |   -1.74 2870 |   -3.21 3195 |  -28.56 3090 |  Morgan St.
3175  Leigha Acoff              =  -4.96      231  |   -2.30 3088 |   -2.66 3152 |  -34.89 3159 |  Bellarmine
3176  Rosie Akot                =  -4.96      195  |   -3.96 3211 |   -1.01 2539 |  -33.61 3147 |  Long Beach St.
3177  Rylee Sagester            =  -4.97      336  |   -1.65 2827 |   -3.32 3199 |  -24.50 2995 |  Wright St.
3178  Ja'la Douglas             =  -5.02      340  |   -2.37 3101 |   -2.65 3149 |  -30.95 3115 |  Mississippi Val.
3179  Jacque Giron              =  -5.02      213  |   -3.23 3188 |   -1.79 2947 |  -40.66 3194 |  Prairie View
3180  Jada Johnson              =  -5.14      121  |   -1.58 2787 |   -3.56 3206 |  -51.12 3212 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Jordan Brooks             =  -5.16      264  |   -2.33 3093 |   -2.83 3167 |  -31.65 3124 |  Gardner-Webb
3182  Telynn Lee-Rose           =  -5.17      380  |   -2.93 3170 |   -2.24 3087 |  -29.07 3096 |  Mississippi Val.
3183  Joi Williams              =  -5.18      366  |   -3.29 3193 |   -1.89 2984 |  -25.99 3035 |  Merrimack
3184  Skye Pepp                 =  -5.19      383  |   -3.20 3186 |   -1.99 3008 |  -29.99 3107 |  Delaware St.
3185  Iva Cholakoska            =  -5.19      240  |   -2.52 3128 |   -2.67 3156 |  -34.15 3153 |  Charleston So.
3186  Sierra Patricio           =  -5.19      316  |   -2.91 3166 |   -2.29 3097 |  -25.14 3015 |  Saint Peter's
3187  Sydnei Marshall           =  -5.22      400  |   -1.88 2944 |   -3.33 3201 |  -29.48 3102 |  Mississippi Val.
3188  Saray White               =  -5.31      189  |   -2.41 3108 |   -2.89 3177 |  -24.13 2982 |  CSUN
3189  Destinie Gordon           =  -5.34      441  |   -2.49 3123 |   -2.84 3169 |  -28.65 3093 |  LSU New Orleans
3190  Shiriah Harris            =  -5.35      274  |   -3.19 3185 |   -2.16 3059 |  -32.30 3134 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Sofia Ekh                 =  -5.42      387  |   -3.10 3182 |   -2.32 3105 |  -28.06 3079 |  Charleston So.
3192  Grace Strickland          =  -5.45      286  |   -2.97 3177 |   -2.48 3123 |  -39.70 3190 |  Texas Southern
3193  Sophia Edwin              =  -5.55      500  |   -3.25 3189 |   -2.30 3101 |  -27.75 3073 |  LSU New Orleans
3194  Jalyn Moore               =  -5.57      366  |   -2.70 3148 |   -2.87 3175 |  -26.13 3039 |  Niagara
3195  Victoria Morris           =  -5.57      544  |   -2.93 3171 |   -2.64 3146 |  -26.45 3050 |  N.C. Central
3196  Alivia Landy              =  -5.62      279  |   -4.63 3212 |   -0.98 2527 |  -37.75 3183 |  Wagner
3197  Alyssa Febres             =  -5.64      299  |   -2.32 3090 |   -3.31 3198 |  -26.12 3038 |  Presbyterian
3198  Eva Andrews               =  -5.76      347  |   -2.15 3045 |   -3.62 3208 |  -28.34 3084 |  Mount St. Mary's
3199  Lauren Cummings           =  -5.79      240  |   -2.44 3113 |   -3.34 3202 |  -36.70 3171 |  Charleston So.
3200  Fatime Seck               =  -5.82      111  |   -1.98 2983 |   -3.84 3209 |  -62.95 3214 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Joyce Mulumba             =  -5.87      270  |   -3.01 3180 |   -2.87 3174 |  -37.06 3174 |  Mississippi Val.
3202  Jada Morgan               =  -5.98      213  |   -2.99 3178 |   -2.99 3187 |  -49.06 3207 |  Alcorn
3203  Sami Mancini              =  -6.14      242  |   -2.02 2999 |   -4.12 3213 |  -33.72 3149 |  Utah St.
3204  Mia Carter                =  -6.15      276  |   -3.30 3195 |   -2.85 3170 |  -31.21 3118 |  Chicago St.
3205  Jisca Bila                =  -6.16      222  |   -2.73 3154 |   -3.43 3204 |  -38.59 3185 |  Niagara
3206  Skylah Kemp               =  -6.16      282  |   -2.15 3046 |   -4.02 3211 |  -36.36 3165 |  Delaware St.
3207  Kenya Ramsey              =  -6.20      169  |   -3.51 3201 |   -2.69 3159 |  -49.67 3208 |  Morgan St.
3208  Jillian Dingler           =  -6.23      442  |   -3.71 3206 |   -2.52 3128 |  -21.76 2904 |  Central Conn. St.
3209  Chardae Rumph             =  -6.26      275  |   -3.29 3192 |   -2.97 3185 |  -37.08 3175 |  Morgan St.
3210  Kaiden Kreinhagen         =  -6.40      546  |   -3.41 3199 |   -2.99 3186 |  -25.23 3018 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Shrouq Amer               =  -6.40      374  |   -3.48 3200 |   -2.93 3180 |  -33.85 3150 |  N.C. Central
3212  Janna Dauer               =  -6.47      166  |   -3.73 3207 |   -2.74 3164 |  -50.78 3211 |  Wagner
3213  Lana Beslic               =  -7.26      292  |   -4.67 3213 |   -2.58 3137 |  -41.45 3195 |  Wagner
3214  Marisa Gant               =  -7.34      355  |   -4.78 3214 |   -2.57 3136 |  -31.50 3121 |  Chicago St.
```
