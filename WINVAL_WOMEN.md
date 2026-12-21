# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-20. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 20 Sunday, 2093 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 95+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.23      479  |   +6.11    4 |   +4.13    5 |  +49.18    3 |  LSU
   2  Jada Williams             =  +9.92      472  |   +5.42   11 |   +4.50    2 |  +48.98    4 |  LSU
   3  Syla Swords               =  +9.20      350  |   +5.53   10 |   +3.67   18 |  +44.54   11 |  Michigan
   4  JuJu Watkins              =  +9.11      473  |   +4.41   33 |   +4.71    1 |  +30.32  118 |  Southern California
   5  Ajsa Sivka                =  +9.08      315  |   +5.22   15 |   +3.86   11 |  +45.55    8 |  Kentucky
   6  Olivia Olson              =  +8.84      341  |   +5.15   16 |   +3.70   17 |  +44.64   10 |  Michigan
   7  Tessa Johnson             =  +8.79      443  |   +6.35    1 |   +2.44  116 |  +32.32   91 |  South Carolina
   8  Saniyah Hall              =  +8.39      414  |   +4.51   29 |   +3.88   10 |  +32.07   93 |  Southern California
   9  Jayda Clark               =  +8.34      407  |   +5.01   17 |   +3.33   28 |  +38.41   36 |  Texas
  10  Grace Knox                =  +8.29      370  |   +4.28   37 |   +4.01    7 |  +51.69    1 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Te'Yala Delfosse          =  +8.29      332  |   +5.40   12 |   +2.89   59 |  +43.55   19 |  Michigan
  12  Breya Cunningham          =  +8.27      356  |   +6.19    3 |   +2.08  210 |  +41.55   25 |  Texas
  13  Zamareya Jones            =  +8.20      418  |   +5.24   14 |   +2.96   51 |  +34.78   60 |  Louisville
  14  Aubrey Galvan             =  +8.12      412  |   +5.55    9 |   +2.57  100 |  +34.50   67 |  Vanderbilt
  15  Jenica Lewis              =  +7.97      405  |   +5.71    8 |   +2.26  158 |  +24.77  221 |  Notre Dame
  16  Joyce Edwards             =  +7.85      386  |   +5.86    6 |   +1.99  249 |  +33.14   77 |  South Carolina
  17  Tajianna Roberts          =  +7.74      456  |   +4.87   20 |   +2.87   62 |  +32.65   87 |  Louisville
  18  Yuting Deng               =  +7.73      375  |   +6.20    2 |   +1.53  407 |  +28.76  145 |  Oklahoma St.
  19  Madison Booker            =  +7.62      461  |   +4.94   19 |   +2.67   88 |  +34.65   63 |  Texas
  20  Sarah Strong              =  +7.47      454  |   +4.04   45 |   +3.43   24 |  +15.16  498 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Agot Makeer               =  +7.42      386  |   +5.88    5 |   +1.54  404 |  +30.15  121 |  South Carolina
  22  Kendall Dudley            =  +7.40      295  |   +4.61   28 |   +2.78   73 |  +43.67   18 |  Michigan
  23  Dallas Loughridge         =  +7.27      305  |   +4.95   18 |   +2.32  139 |  +44.13   15 |  Michigan
  24  Jerzy Robinson            =  +7.19      307  |   +4.25   40 |   +2.95   53 |  +34.57   65 |  South Carolina
  25  Chloe Kitts               =  +7.17      325  |   +3.81   57 |   +3.36   26 |  +32.84   82 |  South Carolina
  26  Clara Strack              =  +7.13      277  |   +3.39   98 |   +3.74   16 |  +45.17    9 |  Kentucky
  27  Bryanna Preston           =  +7.04      356  |   +4.73   23 |   +2.31  142 |  +35.51   53 |  Texas
  28  Imari Berry               =  +6.98      380  |   +4.61   27 |   +2.37  127 |  +36.14   47 |  Louisville
  29  Avery Howell              =  +6.96      358  |   +4.73   24 |   +2.23  166 |  +33.55   72 |  Washington
  30  Donovyn Hunter            =  +6.96      402  |   +3.51   86 |   +3.44   23 |  +21.29  307 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jaloni Cambridge          =  +6.96      431  |   +5.29   13 |   +1.67  355 |  +26.18  198 |  Ohio St.
  32  Berry Wallace             =  +6.95      296  |   +5.84    7 |   +1.11  636 |  +40.67   28 |  Illinois
  33  Jadyn Wooten              =  +6.91      428  |   +4.48   30 |   +2.42  120 |  +32.77   83 |  TCU
  34  Hannah Hidalgo            =  +6.89      490  |   +4.82   22 |   +2.08  215 |  +22.09  279 |  Notre Dame
  35  Jovana Popovic            =  +6.78      462  |   +3.58   80 |   +3.20   35 |  +13.34  577 |  UConn
  36  Kennedy Smith             =  +6.77      433  |   +3.72   69 |   +3.04   43 |  +28.08  158 |  Southern California
  37  Mikayla Blakes            =  +6.73      433  |   +3.89   56 |   +2.84   67 |  +31.24  106 |  Vanderbilt
  38  Grace Grocholski          =  +6.69      403  |   +3.72   70 |   +2.97   49 |  +29.77  128 |  Minnesota
  39  Elif Istanbulluoglu       =  +6.68      327  |   +2.90  147 |   +3.79   13 |  +35.94   50 |  Louisville
  40  Laci Steele               =  +6.66      279  |   +2.36  248 |   +4.31    3 |  +33.03   80 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  MiLaysia Fulwiley         =  +6.65      343  |   +3.48   88 |   +3.17   38 |  +46.36    7 |  LSU
  42  Tianna Thompson           =  +6.58      323  |   +4.14   42 |   +2.44  115 |  +37.02   44 |  Baylor
  43  Jazzy Davidson            =  +6.56      459  |   +4.32   36 |   +2.24  165 |  +28.09  157 |  Southern California
  44  Trinity Turner            =  +6.53      395  |   +4.62   26 |   +1.91  269 |  +31.40  101 |  Baylor
  45  Gabby Minus               =  +6.52      319  |   +3.77   62 |   +2.75   79 |  +32.44   89 |  Tennessee
  46  Milou van Vliet           =  +6.46      238  |   +4.05   44 |   +2.42  122 |  +26.84  181 |  Fairfield
  47  Riley Nelson              =  +6.36      272  |   +2.38  240 |   +3.98    8 |  +20.25  342 |  Duke
  48  Gal Raviv                 =  +6.34      438  |   +3.43   93 |   +2.91   57 |  +20.95  321 |  Miami (FL)
  49  Sayvia Sellers            =  +6.27      352  |   +4.44   32 |   +1.82  295 |  +33.03   79 |  Washington
  50  Addy Nyemchek             =  +6.25      396  |   +4.01   46 |   +2.24  164 |  +25.71  209 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kathy-Emma Otto           =  +6.24      232  |   +2.84  158 |   +3.39   25 |  +37.05   42 |  Michigan St.
  52  Sienna Betts              =  +6.19      355  |   +2.26  269 |   +3.93    9 |  +20.99  319 |  UCLA
  53  Britt Prince              =  +6.19      335  |   +3.64   76 |   +2.55  101 |  +34.99   58 |  Nebraska
  54  Monique Bobongie          =  +6.18      300  |   +3.01  126 |   +3.17   37 |  +34.44   68 |  Michigan St.
  55  Destiny Jackson           =  +6.17      237  |   +3.37  100 |   +2.80   71 |  +46.78    5 |  Illinois
  56  ZaKiyah Johnson           =  +6.15      360  |   +3.47   90 |   +2.67   87 |  +49.32    2 |  LSU
  57  KK Arnold                 =  +6.13      397  |   +3.10  119 |   +3.03   45 |  +14.78  512 |  UConn
  58  Liv McGill                =  +6.12      367  |   +4.25   39 |   +1.87  279 |  +27.03  179 |  Oklahoma St.
  59  Tilda Trygger             =  +6.11      308  |   +3.40   97 |   +2.71   82 |  +34.60   64 |  Washington
  60  Mackenly Randolph         =  +6.10      306  |   +4.85   21 |   +1.25  562 |  +33.88   70 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  LeeLee Bell               =  +6.08      359  |   +2.99  131 |   +3.09   41 |  +27.80  161 |  Oklahoma
  62  Sahara Williams           =  +6.06      399  |   +3.43   95 |   +2.63   91 |  +27.38  174 |  Oklahoma
  63  Samyha Suffren            =  +6.06      346  |   +3.76   63 |   +2.30  146 |  +28.94  143 |  Virginia Tech
  64  Anovia Sheals             =  +5.97      473  |   +3.20  110 |   +2.77   74 |  +13.33  580 |  George Mason
  65  Kaylene Smikle            =  +5.96      385  |   +3.80   58 |   +2.17  187 |  +28.12  155 |  Tennessee
  66  Diana Collins             =  +5.96      276  |   +2.47  227 |   +3.49   22 |  +41.19   26 |  Kentucky
  67  Ashlynn Shade             =  +5.96      410  |   +4.46   31 |   +1.49  428 |  +14.25  537 |  UConn
  68  Kate Koval                =  +5.90      339  |   +3.93   53 |   +1.96  253 |  +32.84   81 |  Baylor
  69  Clara Bielefeld           =  +5.88      285  |   +2.33  257 |   +3.55   20 |  +36.36   46 |  TCU
  70  Kennedy Blair             =  +5.87      348  |   +3.52   85 |   +2.36  129 |  +31.27  104 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Zya Vann                  =  +5.81      335  |   +3.38   99 |   +2.43  119 |  +35.07   57 |  Texas
  72  Jacy Abii                 =  +5.79      405  |   +3.46   91 |   +2.33  137 |  +22.63  267 |  Notre Dame
  73  Jordyn Jackson            =  +5.79      244  |   +3.63   78 |   +2.16  191 |  +31.72   99 |  Maryland
  74  Jade Tillman              =  +5.79      222  |   +3.74   67 |   +2.05  230 |  +34.88   59 |  Ole Miss
  75  Taylor Stremlow           =  +5.79      277  |   +3.97   48 |   +1.81  297 |  +28.70  147 |  Iowa
  76  Leila Wells               =  +5.75      379  |   +2.86  151 |   +2.89   60 |  +27.42  172 |  Virginia Tech
  77  Addi Mack                 =  +5.72      365  |   +2.95  136 |   +2.76   76 |  +23.89  237 |  Maryland
  78  Zahirah Walton            =  +5.68      343  |   +3.00  127 |   +2.68   86 |  +21.71  291 |  West Virginia
  79  Kylee Kitts               =  +5.68      358  |   +3.91   54 |   +1.77  310 |  +26.82  182 |  Ohio St.
  80  Chazadi Wright            =  +5.66      420  |   +3.36  101 |   +2.30  147 |  +23.89  238 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Aaliyah Crump             =  +5.66      308  |   +2.79  166 |   +2.86   63 |  +16.48  455 |  Duke
  82  Asia Boone                =  +5.63      302  |   +3.17  113 |   +2.46  114 |  +39.20   32 |  Kentucky
  83  Allison Weidner           =  +5.62      235  |   +2.91  144 |   +2.71   81 |  +39.10   33 |  Nebraska
  84  Alicia Tournebize         =  +5.62      166  |   +2.33  255 |   +3.29   32 |  +44.32   13 |  South Carolina
  85  Amiah Hargrove            =  +5.59      250  |   +1.53  524 |   +4.07    6 |  +38.49   35 |  Nebraska
  86  Uche Izoje                =  +5.58      376  |   +2.75  176 |   +2.83   68 |  +20.22  344 |  Syracuse
  87  Gretchen Dolan            =  +5.57      296  |   +3.54   83 |   +2.04  233 |  +39.41   31 |  Illinois
  88  Favour Nwaedozi           =  +5.54      312  |   +3.54   82 |   +2.00  246 |  +28.33  152 |  Mississippi St.
  89  Tara Daye                 =  +5.53      425  |   +3.73   68 |   +1.81  298 |  +26.66  185 |  Rutgers
  90  Natalie Potts             =  +5.53      256  |   +3.74   66 |   +1.79  304 |  +37.46   40 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Emely Rodriguez           =  +5.49      313  |   +1.73  437 |   +3.76   14 |  +20.81  327 |  Syracuse
  92  Natalie Kussow            =  +5.43      395  |   +4.37   34 |   +1.06  670 |  +28.48  150 |  Minnesota
  93  Fadima Tall               =  +5.41      409  |   +3.98   47 |   +1.43  444 |  +12.32  619 |  Princeton
  94  McKenna Woliczko          =  +5.39      334  |   +4.62   25 |   +0.77  878 |  +27.40  173 |  Iowa
  95  Amarachi Kimpson          =  +5.39      397  |   +2.77  172 |   +2.62   94 |  +21.10  313 |  Miami (FL)
  96  Courtney Ogden            =  +5.38      220  |   +2.03  335 |   +3.35   27 |  +42.34   24 |  Michigan
  97  Jessica Dimaro            =  +5.36      260  |   +2.22  276 |   +3.13   40 |  +30.46  115 |  Virginia Tech
  98  Amari Whiting             =  +5.35      321  |   +1.77  417 |   +3.58   19 |  +26.28  196 |  Iowa
  99  Tamar Singer              =  +5.34      465  |   +1.55  512 |   +3.79   12 |  +27.52  169 |  Butler
 100  Laila Reynolds            =  +5.34      329  |   +2.03  334 |   +3.31   31 |  +42.35   23 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Alayna West               =  +5.33      368  |   +3.03  124 |   +2.30  144 |  +31.79   97 |  Alabama
 102  Gia Cooke                 =  +5.30      371  |   +3.79   59 |   +1.51  418 |  +20.58  334 |  West Virginia
 103  McKinna Brackens          =  +5.30      385  |   +3.78   60 |   +1.52  413 |  +26.24  197 |  Arizona St.
 104  Talaysia Cooper           =  +5.29      308  |   +1.79  410 |   +3.50   21 |  +28.71  146 |  Ole Miss
 105  Kate Harpring             =  +5.26      376  |   +2.91  145 |   +2.35  130 |  +16.17  466 |  North Carolina
 106  Devin Coppinger           =  +5.25      357  |   +3.96   49 |   +1.29  530 |  +30.73  113 |  Washington
 107  Jordan Lee                =  +5.24      427  |   +2.85  155 |   +2.38  125 |  +27.56  167 |  South Carolina
 108  Ava Heiden                =  +5.23      315  |   +1.95  353 |   +3.28   33 |  +26.78  184 |  Iowa
 109  Toby Fournier             =  +5.23      271  |   +2.27  265 |   +2.95   52 |  +16.22  463 |  Duke
 110  Zakiya Stephenson         =  +5.18      372  |   +2.16  296 |   +3.02   46 |  +17.29  433 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ashlyn Watkins            =  +5.17      288  |   +2.37  242 |   +2.80   72 |  +30.38  117 |  South Carolina
 112  Daniela Abies             =  +5.14      381  |   +3.58   81 |   +1.56  394 |  +20.89  326 |  St. John's (NY)
 113  Jada Eads                 =  +5.13      339  |   +2.82  160 |   +2.31  141 |  +24.66  223 |  Tennessee
 114  Libby Fandel              =  +5.12      458  |   +3.45   92 |   +1.67  352 |  +11.52  655 |  Kansas
 115  Brooklyn Stewart          =  +5.09      300  |   +2.97  134 |   +2.12  198 |  +29.23  137 |  Oklahoma
 116  Solè Williams             =  +5.08      384  |   +3.68   72 |   +1.40  457 |  +18.64  391 |  Florida St.
 117  Sara Sambolic             =  +5.03      163  |   +2.78  168 |   +2.25  159 |  +40.72   27 |  Michigan St.
 118  Theryn Hallock            =  +5.02      277  |   +2.53  219 |   +2.49  109 |  +31.80   96 |  Michigan St.
 119  Alana Obianozie           =  +5.01      308  |   +2.06  325 |   +2.94   54 |  +23.59  243 |  Louisiana Tech
 120  Lizzy Spaight             =  +4.99      164  |   +2.82  159 |   +2.17  186 |  +44.09   16 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Kailey Woolston           =  +4.98      411  |   +2.86  150 |   +2.12  199 |  +20.80  328 |  BYU
 122  Shaila Nde                =  +4.98      427  |   +2.64  191 |   +2.34  133 |  +19.19  372 |  Kansas St.
 123  Jessie-May Hall           =  +4.97      304  |   +4.26   38 |   +0.70  931 |  +29.96  125 |  TCU
 124  Lanie Grant               =  +4.95      375  |   +3.95   50 |   +0.99  722 |  +29.33  135 |  TCU
 125  Maya Makalusky            =  +4.94      324  |   +3.00  129 |   +1.94  259 |  +27.68  165 |  Indiana
 126  Savannah Swords           =  +4.92      272  |   +3.24  105 |   +1.68  345 |  +36.06   48 |  Kentucky
 127  Claire Johnson            =  +4.92      363  |   +2.99  132 |   +1.93  263 |  +19.40  364 |  Murray St.
 128  Karlee White              =  +4.90      386  |   +3.68   74 |   +1.22  577 |   +8.30  824 |  Harvard
 129  Ahnay Adams               =  +4.89      381  |   +2.64  189 |   +2.24  162 |  +20.70  331 |  Miami (FL)
 130  Lety Vasconcelos          =  +4.82      193  |   +1.52  532 |   +3.31   30 |  +44.49   12 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  KK Bransford              =  +4.80      352  |   +2.34  253 |   +2.46  112 |  +18.35  403 |  UCLA
 132  Taliyah Henderson         =  +4.78      334  |   +1.93  362 |   +2.85   66 |  +21.23  310 |  Clemson
 133  Aaliyah Moore             =  +4.78      283  |   +2.56  214 |   +2.21  171 |  +26.16  199 |  Tennessee
 134  Aaliyah Chavez            =  +4.77      354  |   +2.16  297 |   +2.61   96 |  +20.73  330 |  Oklahoma
 135  Naomi Jones               =  +4.77      294  |   +3.06  123 |   +1.71  334 |  +30.27  119 |  Alabama
 136  Taissa Queiroz            =  +4.77      274  |   +1.80  406 |   +2.97   50 |  +21.02  318 |  North Carolina
 137  Me'Arah O'Neal            =  +4.77      267  |   +1.91  378 |   +2.86   64 |  +40.56   29 |  Kentucky
 138  Madison Morson            =  +4.77      307  |   +1.71  445 |   +3.06   42 |  +25.94  205 |  Arizona St.
 139  Audi Crooks               =  +4.76      368  |   +2.91  143 |   +1.85  286 |  +24.23  226 |  Oklahoma St.
 140  Laila Hull                =  +4.75      249  |   +2.46  229 |   +2.29  151 |  +22.03  283 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Ava Watson                =  +4.71      399  |   +2.54  217 |   +2.17  181 |  +22.58  268 |  Ohio St.
 142  Cassie Gallagher          =  +4.69      394  |   +2.62  197 |   +2.07  222 |  +10.38  708 |  Marshall
 143  Gisella Maul              =  +4.66      332  |   +2.57  209 |   +2.09  209 |  +21.06  316 |  California
 144  Clara Silva               =  +4.65      376  |   +2.63  195 |   +2.02  239 |  +29.55  131 |  TCU
 145  Lena Girardi              =  +4.64      357  |   +2.85  156 |   +1.79  302 |  +20.78  329 |  Utah
 146  Jada Richard              =  +4.64      333  |   +2.35  250 |   +2.29  150 |  +26.33  193 |  Ole Miss
 147  Maddie Webber             =  +4.61      270  |   +2.96  135 |   +1.66  358 |  +37.04   43 |  Illinois
 148  Blanca Quinonez           =  +4.53      326  |   +1.54  519 |   +2.99   48 |  +12.43  617 |  UConn
 149  Alex-Anne Bessette        =  +4.51      241  |   +3.24  104 |   +1.27  547 |  +23.08  258 |  Iowa St.
 150  Skye Belker               =  +4.50      402  |   +1.65  476 |   +2.86   65 |  +11.59  653 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Sara Okeke                =  +4.50      315  |   +4.11   43 |   +0.39 1197 |  +30.18  120 |  Southern California
 152  Naomi White               =  +4.49      345  |   +2.59  203 |   +1.90  273 |  +23.32  251 |  Tennessee
 153  Mia Pauldo                =  +4.47      509  |   +3.32  102 |   +1.14  618 |  +22.74  264 |  Rutgers
 154  Diawna Carter-Hartley     =  +4.46      276  |   +2.79  165 |   +1.67  354 |  +13.54  569 |  Xavier
 155  Sophia Vital              =  +4.46      396  |   +2.36  247 |   +2.09  205 |  +15.31  491 |  Rhode Island
 156  Desiree Wooten            =  +4.45      485  |   +2.54  216 |   +1.91  268 |  +12.55  610 |  NC State
 157  Madison Francis           =  +4.43      338  |   +3.63   77 |   +0.79  867 |  +24.50  224 |  Mississippi St.
 158  Anna Minaeva              =  +4.41      237  |   +2.19  287 |   +2.22  168 |  +43.31   20 |  LSU
 159  Tzoana Tampakou           =  +4.41      260  |   +1.95  352 |   +2.46  113 |  +23.12  256 |  Kansas St.
 160  Bri McDaniel              =  +4.40      286  |   +1.98  348 |   +2.42  121 |  +19.69  358 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Gina Garcia               =  +4.39      432  |   +3.07  122 |   +1.32  511 |  +18.18  410 |  Kansas St.
 162  Kate Sears                =  +4.36      317  |   +3.00  128 |   +1.36  490 |  +26.63  187 |  Virginia Tech
 163  Meredith Venner           =  +4.35      261  |   +2.80  163 |   +1.55  399 |  +31.34  103 |  Pittsburgh
 164  Autumn Fleary             =  +4.33      281  |   +2.47  228 |   +1.86  282 |  +14.44  529 |  Duke
 165  Tori Oehrlein             =  +4.32      254  |   +3.91   55 |   +0.42 1168 |  +30.39  116 |  Minnesota
 166  Aaliyah Guyton            =  +4.31      275  |   +3.76   64 |   +0.56 1050 |  +35.46   54 |  Illinois
 167  Edina Strausz             =  +4.31      317  |   +1.78  416 |   +2.53  104 |  +23.83  241 |  Tulane
 168  Ayla McDowell             =  +4.31      115  |   +2.16  295 |   +2.14  197 |  +44.09   17 |  South Carolina
 169  Nunu Agara                =  +4.30      330  |   +1.39  591 |   +2.91   56 |  +21.22  311 |  Maryland
 170  Amori Jarrett             =  +4.29      248  |   +2.23  274 |   +2.06  225 |  +19.57  361 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Chyra Evans               =  +4.28      307  |   +2.22  275 |   +2.06  229 |  +21.54  301 |  Utah
 172  Shay Bollin               =  +4.26      238  |   +2.27  267 |   +2.00  247 |  +29.42  132 |  Wisconsin
 173  Saniya Jackson            =  +4.26      402  |   +1.85  392 |   +2.41  124 |  +27.03  180 |  Butler
 174  Timea Gardiner            =  +4.25      324  |   +2.60  201 |   +1.65  359 |  +19.23  369 |  UCLA
 175  Rashunda Jones            =  +4.25      396  |   +2.57  211 |   +1.68  346 |  +24.12  227 |  Arizona St.
 176  Reese Beaty               =  +4.24      361  |   +2.64  192 |   +1.60  375 |  +23.37  250 |  Mississippi St.
 177  Tanja Valancic            =  +4.23      380  |   +2.59  206 |   +1.65  361 |   +3.24 1224 |  Washington St.
 178  Kennedy Fauntleroy        =  +4.23      367  |   +2.94  139 |   +1.30  527 |  +22.08  280 |  Tennessee
 179  Madison St. Rose          =  +4.22      424  |   +4.33   35 |   -0.10 1698 |  +19.47  362 |  Notre Dame
 180  Kennedy Cambridge         =  +4.22      413  |   +0.89  851 |   +3.33   29 |  +21.70  293 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ryann Bennett             =  +4.22      249  |   +3.70   71 |   +0.53 1079 |  +27.79  162 |  Southern California
 182  Hannah Chicken            =  +4.21      335  |   +2.45  230 |   +1.76  314 |  +17.90  418 |  Illinois St.
 183  Isimenme Ozzy-Momodu      =  +4.18      225  |   +2.64  193 |   +1.54  403 |  +29.90  126 |  Oklahoma
 184  Kennedy Klick             =  +4.17      208  |   +3.20  111 |   +0.97  737 |  +31.92   95 |  Minnesota
 185  Brooklyn Meyer            =  +4.17      278  |   +3.95   51 |   +0.22 1371 |   +5.44 1043 |  South Dakota St.
 186  Kennedie Shuler           =  +4.17      363  |   +3.01  125 |   +1.15  613 |   +9.28  766 |  Oregon St.
 187  Ashley Sofilkanich        =  +4.16      184  |   +1.92  373 |   +2.24  163 |  +42.80   21 |  Michigan
 188  Mykelle Richards          =  +4.16      197  |   +1.16  689 |   +3.00   47 |  +35.15   56 |  Alabama
 189  Taryn Barbot              =  +4.16      460  |   +2.76  173 |   +1.40  459 |  +24.10  228 |  Pittsburgh
 190  Qadence Samuels           =  +4.16      452  |   +2.65  188 |   +1.51  417 |  +11.87  643 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Chloe Briggs              =  +4.15      385  |   +1.97  351 |   +2.18  179 |  +11.38  662 |  California Baptist
 192  Brinley Cannon            =  +4.15      348  |   +2.39  237 |   +1.76  313 |  +20.89  325 |  BYU
 193  Ari Long                  =  +4.15      455  |   +2.45  231 |   +1.70  337 |  +14.77  514 |  Oregon
 194  Logan Nissley             =  +4.14      186  |   +3.08  121 |   +1.06  669 |  +33.16   76 |  Nebraska
 195  Hilke Feldrappe           =  +4.14      391  |   +1.45  557 |   +2.69   83 |   +9.53  750 |  Columbia
 196  Jess-Mine Zodia           =  +4.13      241  |   +1.77  420 |   +2.36  128 |  +21.63  297 |  Miami (FL)
 197  Madison Greene            =  +4.13      257  |   +1.79  413 |   +2.33  135 |  +31.79   98 |  Vanderbilt
 198  Delaney Thomas            =  +4.12      265  |   +2.13  311 |   +1.99  248 |  +14.36  530 |  Duke
 199  Judit Valero              =  +4.12      368  |   +0.88  856 |   +3.23   34 |  +28.01  159 |  Butler
 200  Mia Woolfolk              =  +4.12      336  |   +2.08  319 |   +2.03  235 |  +29.34  134 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Elsa Lemmilä              =  +4.11      336  |   +1.48  542 |   +2.63   93 |  +23.41  249 |  Ohio St.
 202  Avary Cain                =  +4.10      418  |   +2.95  137 |   +1.15  616 |  +15.61  482 |  Oregon
 203  Brihanna Crittendon       =  +4.10      218  |   +0.94  817 |   +3.16   39 |  +34.72   62 |  Texas
 204  Reese Ross                =  +4.07      339  |   +2.70  183 |   +1.37  483 |  +30.07  122 |  Baylor
 205  Khamil Pierre             =  +4.07      460  |   +3.48   87 |   +0.59 1016 |  +12.20  623 |  NC State
 206  Olivia Vukosa             =  +4.07      225  |   +0.87  865 |   +3.20   36 |  +15.44  489 |  UConn
 207  Lola Donez                =  +4.06      294  |   +1.46  549 |   +2.60   97 |  +20.90  323 |  Fresno St.
 208  Taylor Feldman            =  +4.06      158  |   +1.97  350 |   +2.09  208 |  +25.56  210 |  High Point
 209  Tianna Chambers           =  +4.05      357  |   +1.94  359 |   +2.11  203 |  +28.83  144 |  Alabama
 210  Caliyah DeVillasee        =  +4.05      426  |   +2.64  190 |   +1.41  454 |   +9.04  780 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Rylie Theuerkauf          =  +4.05      294  |   +2.16  300 |   +1.89  275 |  +27.05  177 |  Tennessee
 212  Mara Braun                =  +4.03      403  |   +3.21  109 |   +0.83  839 |  +25.82  208 |  Minnesota
 213  Kennedy Simpson           =  +4.03      218  |   +2.09  318 |   +1.95  257 |  +31.17  107 |  Tulane
 214  Mackenzie Nelson          =  +4.03      413  |   -0.16 1709 |   +4.19    4 |  +18.25  409 |  Clemson
 215  Malia Samuels             =  +4.03      394  |   +1.88  386 |   +2.15  196 |  +22.44  273 |  Indiana
 216  Stailee Heard             =  +4.02      436  |   +2.99  130 |   +1.03  690 |  +20.94  322 |  Oklahoma St.
 217  Ayanna-Sarai Darrington   =  +4.02      194  |   +2.16  298 |   +1.86  283 |  +31.15  108 |  Arizona St.
 218  Aniya Trent               =  +4.01      317  |   +2.50  223 |   +1.51  416 |  +25.88  206 |  Virginia Tech
 219  Bella Hines               =  +4.00      287  |   +1.93  369 |   +2.07  217 |  +32.19   92 |  TCU
 220  Claire O'Connor           =  +3.99      209  |   +2.56  215 |   +1.43  447 |  +21.50  302 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Melissa Guillet           =  +3.96      274  |   +3.53   84 |   +0.43 1158 |  +24.83  220 |  Mississippi St.
 222  Jill Jekot                =  +3.94      281  |   +2.61  200 |   +1.33  500 |   +4.94 1088 |  Saint Joseph's
 223  Carys Baker               =  +3.94      329  |   +1.93  368 |   +2.01  245 |  +31.48  100 |  Louisville
 224  Alisa Williams            =  +3.92      228  |   +2.15  304 |   +1.78  307 |  +27.50  171 |  Indiana
 225  Fliss Henderson           =  +3.92      359  |   +2.34  254 |   +1.58  390 |   +7.95  851 |  Columbia
 226  Olivia Hutcherson         =  +3.92      373  |   +1.60  495 |   +2.31  140 |   +9.92  726 |  Princeton
 227  Giselle Janowski          =  +3.87      228  |   +1.62  489 |   +2.25  161 |  +27.31  176 |  Wisconsin
 228  Adaline Sheplee           =  +3.86      326  |   +3.12  117 |   +0.74  905 |  +22.11  278 |  Wisconsin
 229  Alexia Weaver             =  +3.86      366  |   +2.06  323 |   +1.79  303 |  +18.04  413 |  Louisiana Tech
 230  Lola Lampley              =  +3.84      210  |   +1.74  432 |   +2.11  204 |  +42.79   22 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Julia Scott               =  +3.83      220  |   +2.37  243 |   +1.46  437 |  +23.49  247 |  Clemson
 232  Ny'Ceara Pryor            =  +3.83      440  |   +2.14  307 |   +1.69  342 |  +17.86  419 |  St. John's (NY)
 233  Ambrosia Cole             =  +3.83      428  |   +1.53  523 |   +2.30  145 |  +14.02  548 |  Texas Tech
 234  Sienna Harvey             =  +3.83      407  |   +1.71  443 |   +2.12  200 |  +15.78  479 |  Iowa St.
 235  Jasmine Brown-Hagger      =  +3.83      266  |   +1.76  424 |   +2.07  218 |  +36.92   45 |  Illinois
 236  Jordan Marshall           =  +3.81      349  |   +1.04  760 |   +2.77   75 |  +19.60  360 |  Louisiana Tech
 237  Sophie Burrows            =  +3.81      269  |   +3.65   75 |   +0.16 1451 |  +18.90  382 |  North Carolina
 238  Meredith Mayes            =  +3.81      154  |   +2.21  283 |   +1.60  377 |  +24.70  222 |  Abilene Christian
 239  Cearah Parchment          =  +3.80      166  |   +2.77  171 |   +1.02  697 |  +38.27   38 |  Illinois
 240  Maddi Stewart             =  +3.79      170  |   +0.98  792 |   +2.82   69 |  +38.37   37 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ace Austin                =  +3.79      499  |   +3.16  114 |   +0.63  989 |  +24.96  218 |  Alabama
 242  Nevaeh Jackson            =  +3.79      430  |   +1.72  440 |   +2.06  223 |  +26.02  204 |  Butler
 243  Shawnee Nordstrom         =  +3.78      312  |   +2.56  213 |   +1.22  580 |  +13.55  568 |  LMU (CA)
 244  Adriana Díaz              =  +3.77      198  |   +3.68   73 |   +0.10 1509 |  +26.51  191 |  Ohio St.
 245  Mary Moses Amaniyo        =  +3.75      297  |   +1.26  650 |   +2.49  110 |   +9.82  736 |  UTEP
 246  Mecailin Marshall         =  +3.74      298  |   +2.34  252 |   +1.40  461 |  +15.90  474 |  Colorado
 247  Brooke Moore              =  +3.74      233  |   +1.58  504 |   +2.16  192 |  +24.43  225 |  St. John's (NY)
 248  Taliah Scott              =  +3.73      382  |   +3.15  115 |   +0.59 1020 |  +27.52  170 |  Baylor
 249  Lay Fantroy               =  +3.73      329  |   +1.41  577 |   +2.32  138 |  +24.06  229 |  Texas St.
 250  Camille Williams          =  +3.72      128  |   +2.85  154 |   +0.87  809 |  +44.31   14 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Meghan Andersen           =  +3.72      378  |   +2.53  218 |   +1.19  595 |  +12.27  620 |  Fairfield
 252  Laia Conesa               =  +3.71      310  |   +2.61  199 |   +1.10  646 |  +19.87  351 |  Utah
 253  Aliyahna Morris           =  +3.71      363  |   +2.50  222 |   +1.21  584 |  +10.47  702 |  Arizona
 254  Ashlyn Koupal             =  +3.71      235  |   +2.67  186 |   +1.04  680 |  +32.06   94 |  Nebraska
 255  Ariyana Cradle            =  +3.71      221  |   +1.85  393 |   +1.86  281 |  +31.26  105 |  Louisville
 256  Ja'Mia Harris             =  +3.71      340  |   +1.44  561 |   +2.27  155 |  +14.20  540 |  Auburn
 257  Gianna Corbitt            =  +3.70      288  |   +1.41  582 |   +2.29  148 |  +20.05  348 |  Miami (FL)
 258  Savannah Catalon          =  +3.70      463  |   +1.49  539 |   +2.21  173 |   +5.77 1019 |  Seton Hall
 259  Kennadi Williams          =  +3.70      231  |   +0.89  853 |   +2.81   70 |  +33.31   75 |  Nebraska
 260  Lucia Yenes               =  +3.70      278  |   +2.93  140 |   +0.77  881 |  +13.35  575 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Fatou Diakite             =  +3.68      312  |   +2.86  152 |   +0.82  846 |  +17.06  443 |  South Fla.
 262  Janeya Grant              =  +3.66      343  |   +1.07  748 |   +2.60   98 |  +19.28  368 |  St. John's (NY)
 263  Jordan Speiser            =  +3.66      360  |   +2.33  256 |   +1.33  505 |  +22.37  275 |  Oklahoma
 264  Kymora Johnson            =  +3.66      420  |   +3.61   79 |   +0.05 1551 |  +11.33  664 |  Virginia
 265  Lili Krasovec             =  +3.64      329  |   +1.12  713 |   +2.53  106 |  +27.89  160 |  Butler
 266  Kiyomi McMiller           =  +3.64      283  |   +1.93  371 |   +1.72  331 |  +12.63  606 |  Florida
 267  Trinity Jones             =  +3.63      296  |   +0.89  848 |   +2.74   80 |  +20.37  340 |  Maryland
 268  Justine Loubens           =  +3.62      108  |   +1.82  399 |   +1.80  301 |  +40.46   30 |  South Carolina
 269  Nya Smith                 =  +3.62      397  |   +2.29  262 |   +1.33  506 |  +18.49  399 |  Georgia
 270  Taryn Sides               =  +3.61      491  |   +0.68 1002 |   +2.93   55 |  +15.99  472 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Vernell Atamah            =  +3.58      196  |   +1.89  383 |   +1.69  338 |  +37.74   39 |  Vanderbilt
 272  Emilee Skinner            =  +3.58      219  |   +2.27  266 |   +1.30  525 |  +13.25  586 |  Duke
 273  Brooke Quarles-Daniels    =  +3.57      123  |   +1.50  538 |   +2.08  214 |  +35.85   51 |  South Carolina
 274  Nevaeh Foster             =  +3.57      362  |   +1.30  627 |   +2.27  154 |  +13.43  572 |  UIC
 275  Oluchi Okananwa           =  +3.57      324  |   +2.95  138 |   +0.62  997 |  +18.85  385 |  Maryland
 276  Evalyse Cole              =  +3.56      288  |   +0.93  823 |   +2.63   92 |   +7.86  854 |  Toledo
 277  Savannah Henderson        =  +3.54      326  |   +2.81  161 |   +0.74  909 |  +18.55  396 |  Florida St.
 278  Divine Tumba              =  +3.53      202  |   +1.95  358 |   +1.59  384 |  +22.90  261 |  West Virginia
 279  Filipa Barros             =  +3.53      363  |   +2.60  202 |   +0.93  767 |  +17.63  422 |  Utah
 280  Gracie Merkle             =  +3.53      250  |   +2.59  205 |   +0.94  762 |  +29.31  136 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Addison Harris            =  +3.52      210  |   -0.23 1762 |   +3.75   15 |  +10.11  721 |  Montana St.
 282  Kennedy Sanders           =  +3.52      312  |   +2.36  246 |   +1.16  606 |  +15.42  490 |  Colorado
 283  Kylie Torrence            =  +3.52      302  |   +1.11  725 |   +2.41  123 |  +29.57  130 |  Alabama
 284  Jaylah Lampley            =  +3.52      397  |   +2.08  320 |   +1.44  443 |  +23.89  236 |  Rutgers
 285  Zoe Best                  =  +3.52      299  |   +1.42  572 |   +2.09  206 |   +7.38  887 |  Charlotte
 286  Jhai Johnson              =  +3.51      213  |   +1.82  401 |   +1.69  343 |  +33.07   78 |  Vanderbilt
 287  Camdyn Nelson             =  +3.47      439  |   +2.86  149 |   +0.61 1004 |   +8.14  834 |  Northwestern
 288  Kenzie Hare               =  +3.46      412  |   +2.19  286 |   +1.27  550 |  +21.25  309 |  Indiana
 289  Taylor Barbot             =  +3.46      414  |   +2.35  249 |   +1.10  644 |  +23.89  239 |  Pittsburgh
 290  Addison Baxter            =  +3.44      318  |   +1.51  534 |   +1.93  262 |  +13.15  589 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Marta Llompart            =  +3.44      406  |   +2.20  284 |   +1.24  566 |  +13.20  588 |  Houston
 292  Marya Boiko               =  +3.44      146  |   +1.38  594 |   +2.06  226 |  +35.98   49 |  Maryland
 293  Rachael Okokoh            =  +3.44      176  |   +0.79  923 |   +2.65   90 |  +32.75   84 |  Ole Miss
 294  Madison O'Connor          =  +3.42      154  |   +0.74  953 |   +2.69   85 |  +14.77  515 |  Montana St.
 295  Arianna Roberson          =  +3.41      240  |   +2.21  282 |   +1.20  590 |  +11.36  663 |  Duke
 296  Trista Fayta              =  +3.40      386  |   +2.13  310 |   +1.27  553 |  +14.92  506 |  Illinois St.
 297  Brynn McGaughy            =  +3.39      309  |   +2.38  239 |   +1.01  704 |  +29.41  133 |  Washington
 298  Ellie Muller              =  +3.38      286  |   +3.24  106 |   +0.14 1461 |  +17.65  421 |  Missouri
 299  Anaya Hardy               =  +3.38      370  |   +1.74  429 |   +1.63  367 |  +18.50  398 |  Notre Dame
 300  Rusne Augustinaite        =  +3.37      264  |   +1.29  631 |   +2.08  211 |  +21.64  295 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ayanna Franks             =  +3.36      330  |   +2.09  316 |   +1.27  549 |   +6.89  933 |  Massachusetts
 302  Milan Brown               =  +3.33      350  |   +0.67 1014 |   +2.67   89 |  +17.25  434 |  Georgia
 303  Erica Gribble             =  +3.33       99  |   +2.21  280 |   +1.12  634 |  +33.51   73 |  Virginia
 304  Aneisha Scott             =  +3.32      385  |   +2.93  141 |   +0.39 1198 |  +15.27  494 |  Richmond
 305  Rhyan Mogel               =  +3.32      304  |   +1.30  630 |   +2.02  240 |  +12.45  616 |  Portland
 306  Olivia Jones              =  +3.31      407  |   +2.40  236 |   +0.91  783 |   +6.98  921 |  Harvard
 307  Ky'She Lunan              =  +3.30      378  |   +1.39  590 |   +1.91  265 |  +14.03  547 |  NC State
 308  Skye Owen                 =  +3.30      245  |   +1.94  360 |   +1.36  488 |  +21.70  292 |  Florida
 309  Elodie Lutbert            =  +3.30      335  |   +2.21  281 |   +1.09  657 |  +14.67  518 |  Houston
 310  Talexa Weeter             =  +3.30      183  |   +1.52  531 |   +1.78  306 |  +27.61  166 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Sofia Ceppellotti         =  +3.29      373  |   +2.06  324 |   +1.23  573 |  +22.93  259 |  Texas St.
 312  Lainie Douglas            =  +3.28      298  |   +2.29  263 |   +1.00  717 |  +11.20  666 |  Missouri St.
 313  Stefanie Ingram           =  +3.28      400  |   +2.76  174 |   +0.52 1080 |  +14.22  538 |  South Fla.
 314  Jess Ross                 =  +3.28      275  |   +2.02  336 |   +1.25  559 |   +7.22  896 |  Massachusetts
 315  Nene Ndiaye               =  +3.26      411  |   +2.72  181 |   +0.55 1062 |  +20.67  332 |  Oklahoma St.
 316  Nikki Kerstein            =  +3.25      194  |   +1.70  446 |   +1.54  402 |  +29.65  129 |  Wisconsin
 317  Arisa Ihara               =  +3.23      331  |   +2.73  179 |   +0.50 1096 |  +16.58  452 |  Richmond
 318  Kimora Fields             =  +3.23      230  |   +2.12  313 |   +1.11  640 |  +21.36  303 |  Clemson
 319  Jade Weathersby           =  +3.22      205  |   +1.70  447 |   +1.52  410 |  +13.33  579 |  Florida
 320  Lara Somfai               =  +3.22      342  |   +1.79  414 |   +1.43  446 |  +28.43  151 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Kaleo Anderson            =  +3.22      242  |   +1.15  698 |   +2.07  219 |  +25.13  217 |  Virginia Tech
 322  Alicia Newell             =  +3.22      353  |   +1.84  395 |   +1.38  471 |   +7.15  900 |  George Washington
 323  Kalysta Martin            =  +3.21      223  |   +1.52  527 |   +1.69  341 |  +10.85  683 |  North Texas
 324  Jocelyn Faison            =  +3.21      213  |   +1.23  660 |   +1.98  251 |  +23.91  235 |  Iowa
 325  Khyala Ngodu              =  +3.21      287  |   +1.58  503 |   +1.62  369 |  +18.64  392 |  West Virginia
 326  Jailyn Banks              =  +3.21      290  |   +1.30  629 |   +1.90  271 |  +18.81  387 |  Georgia
 327  Zennia Thomas             =  +3.20      291  |   +2.37  245 |   +0.84  834 |  +26.61  188 |  Rutgers
 328  Katie Collins             =  +3.20      343  |   +2.44  232 |   +0.76  883 |  +10.16  717 |  Penn
 329  Aryss Macktoon            =  +3.18      177  |   +1.41  581 |   +1.78  308 |  +26.64  186 |  Mississippi St.
 330  Keziah Lofton             =  +3.18      100  |   +1.01  777 |   +2.17  183 |  +46.50    6 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Erin Woodson              =  +3.18      215  |   +2.31  259 |   +0.86  812 |  +17.53  425 |  Abilene Christian
 332  Johnea Donahue            =  +3.17      393  |   +3.48   89 |   -0.31 1898 |   +8.14  835 |  Georgetown
 333  Emilee Fox                =  +3.17      277  |   +3.77   61 |   -0.60 2204 |   +4.08 1155 |  South Dakota St.
 334  Leah Macy                 =  +3.17      461  |   +1.84  394 |   +1.33  507 |  +16.93  446 |  Notre Dame
 335  Dakota Howard             =  +3.17      270  |   +1.06  751 |   +2.11  201 |  +20.98  320 |  Georgia
 336  Katie Fiso                =  +3.16      528  |   +3.94   52 |   -0.78 2353 |  +12.18  624 |  Oregon
 337  Fatmata Janneh            =  +3.16      313  |   +2.42  234 |   +0.74  897 |  +22.83  262 |  Tennessee
 338  Reychel Douglas           =  +3.16      185  |   +1.10  731 |   +2.06  224 |  +22.82  263 |  Rice
 339  Prasayus Notoa            =  +3.16      334  |   +1.83  397 |   +1.32  509 |  +19.28  367 |  BYU
 340  Macie Phifer              =  +3.15      262  |   +1.00  780 |   +2.15  195 |  +20.90  324 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Ruby Whitehorn            =  +3.15      373  |   +1.76  423 |   +1.39  467 |  +22.92  260 |  Arizona St.
 342  Kendall Puryear           =  +3.15      318  |   +1.52  528 |   +1.63  368 |  +13.70  563 |  South Fla.
 343  Meeyah Green              =  +3.15      185  |   +2.16  294 |   +0.99  726 |  +26.08  203 |  Clemson
 344  Rainey Welson             =  +3.13      229  |   +1.22  669 |   +1.91  266 |  +20.10  347 |  Maryland
 345  Payton Hull               =  +3.12      240  |   +1.80  408 |   +1.32  510 |  +18.34  404 |  Abilene Christian
 346  Chloe Sotell              =  +3.11      144  |   +1.82  400 |   +1.30  529 |  +37.15   41 |  Maryland
 347  Kassie Ingram             =  +3.11      313  |   +1.45  553 |   +1.66  356 |  +10.22  712 |  Marshall
 348  Marley Washenitz          =  +3.11      240  |   +2.75  177 |   +0.36 1224 |   +6.96  924 |  UNLV
 349  Aiyana Mitchell           =  +3.11      235  |   +1.46  548 |   +1.64  363 |  +29.07  141 |  Vanderbilt
 350  Ashley Knox               =  +3.10      127  |   +2.01  340 |   +1.09  654 |  +24.00  231 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Rylee Little              =  +3.09      227  |   +1.93  363 |   +1.16  605 |  +23.22  253 |  Utah
 352  Achol Akot                =  +3.09      270  |   +1.77  419 |   +1.32  512 |  +14.70  517 |  North Carolina
 353  Maysen Hill               =  +3.09      295  |   +1.98  349 |   +1.11  638 |  +28.12  154 |  Pittsburgh
 354  Shannon Dowell            =  +3.09      327  |   +1.43  563 |   +1.65  360 |  +16.79  448 |  California
 355  Olivia Hamlin             =  +3.08      417  |   +2.78  169 |   +0.30 1286 |  +18.10  411 |  BYU
 356  Leah Harmon               =  +3.07      298  |   +2.30  261 |   +0.78  872 |  +27.53  168 |  Minnesota
 357  Grace Oliver              =  +3.07      293  |   +2.26  268 |   +0.81  861 |  +10.68  689 |  Boston College
 358  Reniya Kelly              =  +3.06      348  |   +1.69  452 |   +1.37  482 |  +12.14  627 |  North Carolina
 359  Gigi Bower                =  +3.05      164  |   +1.61  493 |   +1.44  442 |  +11.32  665 |  Ohio
 360  Madalena Amaro            =  +3.05      360  |   +0.84  885 |   +2.22  170 |  +12.12  631 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Caitlin Kramer            =  +3.05      402  |   +1.68  455 |   +1.37  481 |  +16.05  471 |  Colorado St.
 362  Tatum Greene              =  +3.05      348  |   +0.97  796 |   +2.08  216 |  +16.31  460 |  Florida St.
 363  Ellie Brueggemann         =  +3.04      231  |   +3.76   65 |   -0.71 2290 |  +21.32  306 |  Oklahoma St.
 364  Emma Risch                =  +3.04      300  |   +1.91  375 |   +1.13  626 |  +16.15  468 |  Florida St.
 365  Addy Brown                =  +3.04      295  |   +1.94  361 |   +1.10  648 |  +15.27  493 |  UCLA
 366  Nuria Jurjo               =  +3.03      265  |   +1.14  704 |   +1.90  272 |  +16.07  470 |  Miami (OH)
 367  Saniyah King              =  +3.03      330  |   +0.49 1129 |   +2.54  103 |   +7.81  857 |  Seton Hall
 368  Bralyah Miller            =  +3.03      119  |   +2.25  271 |   +0.78  873 |  +18.41  401 |  North Texas
 369  Kierra Morrow             =  +3.02      281  |   +0.65 1023 |   +2.37  126 |   +9.37  761 |  Elon
 370  Josephine Fontana         =  +3.02      287  |   +1.64  478 |   +1.38  470 |  +18.02  414 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Lourdes Da Silva Costa    =  +3.02      393  |   +1.19  678 |   +1.82  294 |  +10.85  682 |  George Mason
 372  Anya McKenzie             =  +3.00      219  |   +1.52  525 |   +1.48  433 |  +14.13  545 |  New Hampshire
 373  Jamison Philip            =  +3.00      194  |   +0.45 1160 |   +2.55  102 |  +11.43  660 |  Montana St.
 374  Clare Coyle               =  +3.00      369  |   +1.04  761 |   +1.96  255 |  +12.76  601 |  Furman
 375  Jaecy Eggers              =  +2.99      350  |   +3.09  120 |   -0.11 1701 |   +9.82  735 |  Eastern Wash.
 376  Ahrray Young              =  +2.98      278  |   +1.02  766 |   +1.96  254 |   +9.25  768 |  UC Irvine
 377  Ehis Etute                =  +2.98      453  |   +3.24  107 |   -0.25 1847 |  +13.34  578 |  Oregon
 378  Khady Leye                =  +2.98      382  |   +3.42   96 |   -0.44 2052 |  +10.90  675 |  NC State
 379  Tjasa Turnsek             =  +2.98      350  |   +1.23  659 |   +1.75  317 |  +14.92  507 |  Iowa St.
 380  Danielle Osho             =  +2.98      306  |   +1.22  666 |   +1.75  315 |  +13.27  585 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Shania James              =  +2.97      372  |   +0.96  804 |   +2.02  241 |  +10.72  687 |  SMU
 382  Keanna Salave'a           =  +2.97      249  |   +1.12  711 |   +1.85  285 |  +17.74  420 |  Idaho
 383  Nevaeh Thomas             =  +2.97      378  |   +2.10  315 |   +0.87  807 |  +14.81  510 |  Illinois St.
 384  Tori Schlagel             =  +2.97      329  |   +2.32  258 |   +0.65  970 |   +8.66  803 |  South Dakota
 385  Emma Broliron             =  +2.97      171  |   +1.39  586 |   +1.57  393 |  +28.21  153 |  Michigan St.
 386  Addison Deal              =  +2.96      337  |   +3.21  108 |   -0.25 1841 |  +21.26  308 |  Wisconsin
 387  EJ Bender                 =  +2.95      193  |   +2.89  148 |   +0.06 1542 |   +8.33  822 |  Villanova
 388  Bonnie Deas               =  +2.94      219  |   +1.00  784 |   +1.94  258 |  +23.93  233 |  UCLA
 389  Jordin Blackmon           =  +2.93      306  |   +1.26  646 |   +1.67  349 |  +18.94  379 |  Rice
 390  Ruby Perkins              =  +2.93      366  |   +0.66 1018 |   +2.27  156 |  +17.03  444 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Halli Poock               =  +2.93      450  |   +4.18   41 |   -1.25 2723 |  +13.36  573 |  Murray St.
 392  Albina Syla               =  +2.92      245  |   +1.64  481 |   +1.29  536 |  +22.04  282 |  California
 393  Kelsey Joens              =  +2.91      369  |   +1.52  530 |   +1.40  462 |   +3.03 1243 |  Villanova
 394  Brianna McDermott         =  +2.90      239  |   +1.57  505 |   +1.33  504 |   +3.88 1173 |  Holy Cross
 395  Amayah Garcia             =  +2.89      247  |   +1.95  357 |   +0.95  754 |  +27.75  163 |  Washington
 396  Bree Robinson             =  +2.89      422  |   +0.78  927 |   +2.11  202 |  +12.05  637 |  James Madison
 397  Taliyah Parker            =  +2.89      212  |   +0.44 1165 |   +2.44  117 |  +19.90  350 |  Florida
 398  Isi Etute                 =  +2.88      268  |   +1.86  390 |   +1.03  693 |  +28.11  156 |  Texas
 399  Macie Arzner              =  +2.87      231  |   +1.16  693 |   +1.72  329 |  +26.14  200 |  Pittsburgh
 400  Emily Fisher              =  +2.86      185  |   +1.02  769 |   +1.84  287 |  +30.07  123 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mataya Gayle              =  +2.86      340  |   +2.76  175 |   +0.10 1502 |   +9.46  753 |  Penn
 402  Mya Babbitt               =  +2.86      301  |   +2.18  290 |   +0.68  949 |  +17.34  430 |  Iowa St.
 403  Anete Adler               =  +2.85      107  |   +1.75  428 |   +1.11  642 |  +27.05  178 |  Colorado
 404  Pania Davis               =  +2.85      131  |   +1.93  364 |   +0.92  776 |  +34.77   61 |  Southern California
 405  Aga Makurat               =  +2.85      408  |   +1.70  450 |   +1.16  607 |  +14.32  532 |  Florida St.
 406  Ines Noguero              =  +2.85      303  |   +1.92  374 |   +0.94  764 |   +4.46 1129 |  Georgia Tech
 407  Ally Sweeney              =  +2.85      414  |   +2.78  170 |   +0.07 1531 |  +14.01  549 |  Richmond
 408  Rhema Collins             =  +2.85      272  |   +1.74  433 |   +1.11  639 |  +13.31  582 |  Texas Tech
 409  Grace McCallop            =  +2.85      199  |   +0.82  898 |   +2.03  238 |  +21.62  298 |  Arkansas
 410  Mailien Rolf              =  +2.84      349  |   +1.25  653 |   +1.59  379 |  +10.41  706 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jana Sallman              =  +2.84      242  |   +1.55  516 |   +1.29  531 |  +11.05  672 |  Grand Canyon
 412  Lainey Spear              =  +2.84      256  |   +1.71  444 |   +1.13  625 |  +13.06  592 |  Portland
 413  Ashanti Fox               =  +2.84      400  |   +2.07  322 |   +0.77  875 |   +6.65  948 |  Elon
 414  Samantha Voll             =  +2.84      258  |   +1.34  609 |   +1.49  425 |   +7.40  884 |  St. Thomas (MN)
 415  Taylee Chirrick           =  +2.83      274  |   +0.68 1000 |   +2.15  194 |   +6.29  976 |  Montana St.
 416  Jessica Peterson          =  +2.83      314  |   +0.80  912 |   +2.03  237 |  +12.84  596 |  Auburn
 417  Hope Hassmann             =  +2.83      314  |   +2.51  220 |   +0.32 1273 |  +15.21  496 |  Idaho
 418  Mekhia Chase              =  +2.82      332  |   +2.62  196 |   +0.20 1397 |  +17.34  428 |  Fresno St.
 419  Nyla Brooks               =  +2.82      426  |   +2.28  264 |   +0.53 1067 |  +11.84  644 |  North Carolina
 420  Grace Ezebilo             =  +2.81      416  |   +0.75  947 |   +2.06  227 |   +8.70  800 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Ksenija Scepanovic        =  +2.80      348  |   +0.73  960 |   +2.08  213 |   +7.68  864 |  Seton Hall
 422  Maya Hernandez            =  +2.80      293  |   +1.27  644 |   +1.54  405 |  +11.68  651 |  LMU (CA)
 423  Jana El Alfy              =  +2.80      162  |   +1.22  663 |   +1.58  387 |  +17.32  431 |  UConn
 424  Moriah Murray             =  +2.79      380  |   +2.85  157 |   -0.06 1657 |  +14.01  550 |  Florida
 425  Maddyn Greenway           =  +2.78      190  |   +1.56  511 |   +1.23  575 |  +35.79   52 |  Kentucky
 426  Brooke Carlson            =  +2.78      211  |   +1.33  612 |   +1.45  440 |  +29.04  142 |  Washington
 427  Louann Battiston          =  +2.78      441  |   +0.09 1474 |   +2.69   84 |  +14.93  505 |  Rice
 428  Addison Bjorn             =  +2.78      226  |   +2.79  167 |   -0.01 1607 |  +30.94  110 |  Texas
 429  Cali Smallwood            =  +2.77      194  |   +2.59  204 |   +0.19 1417 |  +25.13  216 |  Mississippi St.
 430  Edie Clarke               =  +2.77      301  |   +0.51 1119 |   +2.25  160 |  +14.47  524 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Candy Edokpaigbe          =  +2.76      399  |   +1.25  652 |   +1.51  419 |   +8.93  787 |  San Francisco
 432  Syvannah Dawson           =  +2.75      275  |   +2.18  289 |   +0.57 1035 |  +18.99  378 |  St. John's (NY)
 433  Alicia Courthiau          =  +2.75      321  |   +2.37  241 |   +0.37 1215 |  +19.14  374 |  Wisconsin
 434  Mariah Clayton            =  +2.74      281  |   +1.59  501 |   +1.16  610 |  +14.47  525 |  Southern Miss.
 435  Sydney Benally            =  +2.74      369  |   +1.79  412 |   +0.95  752 |  +18.80  389 |  BYU
 436  Tatum West                =  +2.73      288  |   +1.33  617 |   +1.41  456 |   +0.85 1429 |  Northern Colo.
 437  Deniya Prawl              =  +2.73      164  |   +0.39 1200 |   +2.34  131 |  +29.85  127 |  Louisville
 438  Delanie Hill              =  +2.73      359  |   +2.02  338 |   +0.71  925 |  +13.11  591 |  Rhode Island
 439  Kayla Nelms               =  +2.72      192  |   +3.14  116 |   -0.42 2031 |  +29.14  140 |  Baylor
 440  Raina Tomasicka           =  +2.71      291  |   +0.69  990 |   +2.02  243 |  +14.16  543 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Maya Foz                  =  +2.71      298  |   +1.64  477 |   +1.07  668 |   +8.86  794 |  Grand Canyon
 442  Mia Moore                 =  +2.70      393  |   +1.34  610 |   +1.36  487 |  +15.54  484 |  Clemson
 443  Jaya McClure              =  +2.70       98  |   +0.97  798 |   +1.73  320 |  +22.32  276 |  Miami (OH)
 444  Taylor Barnes             =  +2.70      389  |   +1.41  576 |   +1.29  534 |  +16.13  469 |  California
 445  Victoria Flores           =  +2.70       97  |   +0.93  820 |   +1.76  311 |  +26.12  201 |  Rice
 446  GiGi Battle               =  +2.69      197  |   +2.16  301 |   +0.53 1075 |  +26.41  192 |  Indiana
 447  Kaylah Turner             =  +2.68      335  |   +2.64  194 |   +0.05 1552 |   +6.21  984 |  Temple
 448  Saniyah Craig             =  +2.67      321  |   +2.07  321 |   +0.60 1009 |   +6.88  934 |  Temple
 449  Jacey Boesel              =  +2.67      230  |   +1.60  496 |   +1.07  664 |  +16.71  449 |  Idaho
 450  Riley Makalusky           =  +2.67      197  |   +1.33  619 |   +1.34  497 |  +23.98  232 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Skylar Forbes             =  +2.67      343  |   +2.16  299 |   +0.51 1089 |  +16.48  454 |  West Virginia
 452  Blessing Adebanjo         =  +2.67      219  |   +0.38 1209 |   +2.28  152 |  +21.34  305 |  Georgia
 453  Kyra Bruyndoncx           =  +2.66      316  |   +1.16  688 |   +1.50  422 |   +6.41  967 |  Davidson
 454  Adeang Ring               =  +2.66      180  |   +1.46  551 |   +1.21  588 |  +14.81  511 |  Virginia
 455  Dora Toman                =  +2.66      309  |   +1.56  510 |   +1.10  651 |  +17.03  445 |  Tulsa
 456  Danyella Mporokoso        =  +2.66      332  |   +3.19  112 |   -0.53 2133 |  +15.29  492 |  Illinois St.
 457  Ines Goryanova            =  +2.66      173  |   +2.04  328 |   +0.62  998 |  +34.57   66 |  Baylor
 458  MacKenzie Givens          =  +2.65      325  |   +1.80  405 |   +0.85  822 |   +6.76  943 |  Marquette
 459  Jayda Brown               =  +2.65      264  |   +0.38 1219 |   +2.28  153 |  +23.82  242 |  Tulane
 460  Breanna Williams          =  +2.65      227  |   +2.74  178 |   -0.08 1682 |  +14.26  536 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Tiffany Barbosa           =  +2.65      166  |   +2.42  233 |   +0.23 1364 |  +15.90  475 |  Portland
 462  Sa'Mya Wyatt              =  +2.65      336  |   +1.93  365 |   +0.72  921 |  +18.27  407 |  St. John's (NY)
 463  Makayla Presser-Palmer    =  +2.65      323  |   +0.88  860 |   +1.77  309 |   +9.89  730 |  Arizona
 464  Bergan Kinnebrew          =  +2.64      274  |   +1.35  608 |   +1.29  532 |   +2.67 1274 |  UNLV
 465  Zoe Borter                =  +2.63      308  |   +0.92  825 |   +1.71  333 |  +10.29  709 |  UC Santa Barbara
 466  Kristina Ouimette         =  +2.62      260  |   +2.17  291 |   +0.44 1141 |   +6.14  992 |  Green Bay
 467  Jasia Ross                =  +2.61      204  |   +0.04 1513 |   +2.57   99 |  +12.13  629 |  Austin Peay
 468  Julianna LaMendola        =  +2.59      291  |   +1.77  418 |   +0.82  845 |  +12.76  603 |  Miami (OH)
 469  Zawadi Ogot               =  +2.58      247  |   +1.39  588 |   +1.18  598 |  +18.82  386 |  Fresno St.
 470  Maya Anderson             =  +2.57      117  |   +0.41 1187 |   +2.17  185 |  +32.52   88 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Halle Vice                =  +2.57      121  |   +0.82  895 |   +1.75  316 |  +17.94  415 |  Marquette
 472  Ines Garcia Monje         =  +2.57      189  |   +0.85  876 |   +1.72  327 |  +12.47  614 |  Davidson
 473  Rachel Thatcher           =  +2.57      344  |   +1.95  356 |   +0.62  999 |   +9.29  764 |  Penn
 474  Ja'Quoia Jones-Brown      =  +2.56      255  |   +2.00  344 |   +0.56 1043 |  +15.89  476 |  James Madison
 475  Keira Lindemans           =  +2.55      142  |   +2.04  329 |   +0.52 1087 |  +10.96  674 |  Oregon St.
 476  Lily Carmody              =  +2.55      420  |   +1.89  380 |   +0.65  969 |   +7.53  872 |  Northwestern
 477  Callin Hake               =  +2.54      326  |   +1.69  453 |   +0.85  820 |  +18.63  393 |  Oklahoma St.
 478  Martina Borrellas         =  +2.54      305  |   +1.90  379 |   +0.64  977 |  +13.85  557 |  Rhode Island
 479  Libby Hutton              =  +2.54      330  |   +2.66  187 |   -0.12 1717 |   +7.15  901 |  Boise St.
 480  Amber Tretter             =  +2.53      262  |   +1.16  691 |   +1.37  476 |  +14.18  541 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Vittoria Blasigh          =  +2.53      482  |   +2.09  317 |   +0.44 1136 |  +11.43  659 |  UCF
 482  Emma Troxell              =  +2.53      174  |   +1.67  463 |   +0.87  811 |  +19.76  356 |  Abilene Christian
 483  Maggie Mendelson          =  +2.51      307  |   +0.61 1053 |   +1.91  270 |   +9.08  778 |  Pepperdine
 484  Mary-Anna Asare           =  +2.50      383  |   +2.14  306 |   +0.36 1228 |   +8.69  802 |  Virginia
 485  Caya Smith                =  +2.50      305  |   +1.79  411 |   +0.71  927 |  +25.15  215 |  Oklahoma
 486  Tayla Thomas              =  +2.50      237  |   +2.17  293 |   +0.33 1263 |  +26.52  190 |  Minnesota
 487  Tateyoina Harris          =  +2.50      292  |   +1.22  670 |   +1.28  540 |   +5.83 1013 |  Coastal Carolina
 488  Ashlyn Rean               =  +2.49      290  |   +0.92  833 |   +1.57  392 |  +17.91  417 |  Fresno St.
 489  Kierra Merchant           =  +2.49      244  |   +0.65 1029 |   +1.84  288 |   +2.39 1298 |  UTSA
 490  Dionna Gray               =  +2.49      223  |   -0.40 1948 |   +2.89   58 |  +14.45  528 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Queen Ikhiuwu             =  +2.47      211  |   +0.67 1015 |   +1.80  299 |  +17.20  437 |  Rhode Island
 492  Sa'Myah Smith             =  +2.46      268  |   +1.83  398 |   +0.63  987 |  +23.16  255 |  Oklahoma
 493  Grace Kingery             =  +2.46      402  |   +1.15  697 |   +1.31  519 |   -1.44 1616 |  Ball St.
 494  TaTianna Stovall          =  +2.45      279  |   +1.72  441 |   +0.74  907 |  +10.86  678 |  Chattanooga
 495  Kendall Bennett           =  +2.45      401  |   +1.75  427 |   +0.70  935 |   +1.83 1344 |  Binghamton
 496  Sharni Reisinger          =  +2.45      284  |   +0.39 1202 |   +2.06  228 |   +9.28  765 |  Davidson
 497  Lauren Olsen              =  +2.44      356  |   +2.62  198 |   -0.18 1765 |   +8.18  833 |  California Baptist
 498  Cassidy Geddes            =  +2.44      289  |   +0.10 1457 |   +2.34  132 |   +8.00  847 |  William & Mary
 499  Journey Houston           =  +2.44      244  |   +2.15  305 |   +0.30 1293 |  +20.34  341 |  Iowa
 500  Aniah Smith               =  +2.44      220  |   +2.73  180 |   -0.29 1883 |   -0.37 1517 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Leah Philpotts            =  +2.44      228  |   -0.43 1970 |   +2.88   61 |  +11.75  647 |  Stony Brook
 502  Destiny Thomas            =  +2.44      187  |   +2.80  164 |   -0.36 1956 |  +20.54  336 |  Murray St.
 503  Blanca Thomas             =  +2.43      192  |   +0.85  874 |   +1.58  391 |  +15.68  480 |  North Carolina
 504  Mafalda Monteiro          =  +2.43      222  |   +0.70  988 |   +1.73  322 |   +7.47  877 |  Bowling Green
 505  Lauryn Madsen             =  +2.42      293  |   +1.12  716 |   +1.31  521 |   +7.04  912 |  UC Irvine
 506  Lauren Whittaker          =  +2.42      319  |   +1.22  661 |   +1.20  591 |   +6.76  942 |  Gonzaga
 507  Asha Sra                  =  +2.42      204  |   +0.08 1482 |   +2.34  134 |  +23.57  244 |  Tulane
 508  Lilly Williams            =  +2.42      119  |   +1.37  599 |   +1.05  679 |  +32.35   90 |  Michigan St.
 509  Mary Ashley Stevenson     =  +2.42      354  |   +0.97  799 |   +1.45  439 |   +7.24  893 |  Columbia
 510  Jacy Weisbrod             =  +2.42      163  |   +1.44  562 |   +0.98  729 |  +26.56  189 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Marie Outlay              =  +2.41      319  |   +0.77  937 |   +1.64  362 |   +4.67 1112 |  Detroit Mercy
 512  Aaliyah Roberson          =  +2.41      350  |   +2.92  142 |   -0.52 2119 |  +25.31  213 |  Alabama
 513  Kambree Taylor            =  +2.41      284  |   +0.92  824 |   +1.48  431 |  +18.27  408 |  BYU
 514  Shailyn Pinkney           =  +2.40      134  |   +0.21 1369 |   +2.19  175 |  +14.08  546 |  Seton Hall
 515  Allison Heathcock         =  +2.40      309  |   +0.89  847 |   +1.51  421 |   +2.39 1297 |  Creighton
 516  Tiara Thompson            =  +2.40      191  |   +0.36 1232 |   +2.03  234 |  +15.45  487 |  UNCW
 517  Kyndal Walker             =  +2.39      196  |   +1.00  783 |   +1.40  460 |   +0.19 1481 |  Georgia Tech
 518  Julia Coleman             =  +2.39      353  |   +2.15  303 |   +0.24 1348 |  +11.94  639 |  UIC
 519  Nadia Moore               =  +2.39      395  |   +1.43  571 |   +0.96  745 |   +8.08  840 |  Duquesne
 520  Brooke Coffey             =  +2.38      131  |   +0.40 1189 |   +1.98  252 |  +38.55   34 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Sophie Swanson            =  +2.38      367  |   +2.22  277 |   +0.16 1449 |   +7.39  885 |  Dayton
 522  McKenzie Mathurin         =  +2.38      442  |   +3.43   94 |   -1.06 2587 |  +11.60  652 |  Missouri
 523  Alyssa Latham             =  +2.38      260  |   +1.55  515 |   +0.83  838 |  +21.84  286 |  Virginia Tech
 524  Sitaya Fagan              =  +2.37      213  |   +1.61  492 |   +0.76  884 |  +26.29  195 |  Southern California
 525  Meadow Roland             =  +2.37      249  |   +1.14  702 |   +1.23  570 |   +2.54 1287 |  UNLV
 526  Riley Weiss               =  +2.37      438  |   +2.49  226 |   -0.12 1715 |   +6.15  990 |  Columbia
 527  Olivia Jones              =  +2.37      338  |   +1.43  565 |   +0.93  769 |  +25.16  214 |  Vanderbilt
 528  Lucía Martínez López      =  +2.36      196  |   +1.01  774 |   +1.35  493 |  +15.20  497 |  Miami (OH)
 529  Mya Pauldo                =  +2.36      279  |   +0.18 1401 |   +2.19  176 |  +22.47  271 |  Rutgers
 530  Emily McDonald            =  +2.36      192  |   +2.04  332 |   +0.32 1267 |  +33.82   71 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Katie Vasecka             =  +2.36      276  |   +2.00  343 |   +0.36 1230 |   +1.32 1388 |  South Dakota St.
 532  Jasmine Bascoe            =  +2.34      463  |   +1.89  382 |   +0.45 1130 |   +1.74 1354 |  Villanova
 533  Jordan Hunter             =  +2.34      324  |   +1.06  753 |   +1.28  539 |   +6.98  922 |  Memphis
 534  S'Mya Nichols             =  +2.33      399  |   +1.41  580 |   +0.93  773 |   +8.34  821 |  Kansas
 535  Jaeden Pratt              =  +2.33      275  |   +1.10  726 |   +1.23  572 |  +15.96  473 |  Illinois St.
 536  Kendall Alexander         =  +2.32      134  |   -0.71 2211 |   +3.03   44 |   -2.20 1674 |  N.C. Central
 537  Hannah Wickstrom          =  +2.31      444  |   +1.93  372 |   +0.39 1201 |   +8.65  805 |  Purdue
 538  Lilli Onnela              =  +2.31      284  |   +0.69  994 |   +1.62  371 |   +4.04 1159 |  Davidson
 539  Knisha Godfrey            =  +2.30      191  |   +1.09  735 |   +1.22  581 |  +29.21  138 |  Ole Miss
 540  Alisha Peavy              =  +2.30      285  |   +0.74  950 |   +1.55  398 |  +17.25  435 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Trynce Taylor             =  +2.30      236  |   -0.21 1749 |   +2.50  107 |  +15.82  477 |  James Madison
 542  Clarence Djuela           =  +2.29      104  |   +0.66 1022 |   +1.64  366 |  +22.66  266 |  Georgetown
 543  Lily Zeinstra             =  +2.28      387  |   +1.68  458 |   +0.60 1014 |   -0.16 1502 |  FGCU
 544  Sophie Glancey            =  +2.27      338  |   +2.71  182 |   -0.44 2054 |   +4.59 1117 |  Santa Clara
 545  Aaliyah Blanchard         =  +2.27      392  |   +0.60 1060 |   +1.67  351 |   +4.47 1128 |  Middle Tenn.
 546  Heather Baymon            =  +2.27      319  |   +2.13  308 |   +0.13 1472 |   -0.00 1495 |  Northern Colo.
 547  Lilyana Fontcha           =  +2.27      212  |   +0.04 1515 |   +2.23  167 |  +14.51  522 |  New Mexico St.
 548  Ashlinn James             =  +2.26      166  |   +1.40  585 |   +0.86  814 |  +26.30  194 |  Indiana
 549  Peyton Gerdes             =  +2.26      364  |   +1.07  745 |   +1.19  593 |   +9.51  752 |  High Point
 550  Sara Caetano              =  +2.26      269  |   +1.64  479 |   +0.62 1000 |   +4.26 1142 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Carter McCray             =  +2.25      127  |   +1.57  506 |   +0.68  948 |  +30.93  111 |  Michigan St.
 552  Alexis Bordas             =  +2.25      121  |   +0.84  887 |   +1.41  453 |  +29.20  139 |  West Virginia
 553  Gracie Grzesk             =  +2.25      183  |   +2.80  162 |   -0.56 2161 |   +8.94  784 |  Green Bay
 554  Alexia Bujold             =  +2.24      372  |   +1.06  750 |   +1.19  597 |   +1.73 1356 |  UAlbany
 555  Destiny Agubata           =  +2.23      456  |   +1.91  376 |   +0.32 1264 |   +6.05  999 |  Georgetown
 556  Alexa Kinas               =  +2.23      389  |   +0.39 1196 |   +1.84  289 |  +16.25  461 |  Tulsa
 557  Brittani Wells            =  +2.23      367  |   +1.11  722 |   +1.12  631 |  +16.16  467 |  Louisiana Tech
 558  Maggie Warpus             =  +2.23      218  |   +0.62 1044 |   +1.61  374 |   +8.93  785 |  Oregon St.
 559  LA Sneed                  =  +2.22      218  |   +2.02  337 |   +0.20 1398 |  +25.50  211 |  Oklahoma St.
 560  Kaety L'Amoreaux          =  +2.22      438  |   +1.89  381 |   +0.33 1255 |   +9.42  756 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Phoenix Stotijn           =  +2.22      290  |   +0.24 1342 |   +1.99  250 |  +12.54  611 |  Auburn
 562  Crystal Henderson         =  +2.22      398  |   +1.16  690 |   +1.06  671 |  +20.46  337 |  Texas St.
 563  JBionna Robinson          =  +2.21      120  |   +0.05 1506 |   +2.16  188 |  +17.50  427 |  Georgetown
 564  Petra Toman               =  +2.21       98  |   +0.79  919 |   +1.42  452 |  +34.37   69 |  Washington
 565  Edessa Noyan              =  +2.21      152  |   +2.23  273 |   -0.02 1619 |  +31.36  102 |  Nebraska
 566  Anna Shreeve              =  +2.20      257  |   -0.56 2073 |   +2.76   77 |   +7.24  894 |  Utah Valley
 567  Vivian Iwuchukwu          =  +2.20      360  |   +2.51  221 |   -0.31 1901 |  +12.48  613 |  Florida
 568  Logyn Greer               =  +2.20      321  |   +1.14  703 |   +1.05  674 |  +12.84  598 |  Colorado
 569  Cristina Parrella         =  +2.20      140  |   +0.58 1071 |   +1.62  370 |  +13.65  565 |  Princeton
 570  Charnelle Hoof            =  +2.19      283  |   +0.01 1542 |   +2.18  178 |   +2.84 1259 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ella Weaver               =  +2.19      311  |   +0.69  991 |   +1.50  423 |   +5.12 1064 |  Toledo
 572  Brooke Bender             =  +2.19      119  |   +0.81  906 |   +1.38  475 |  +13.81  561 |  Villanova
 573  Milena Lund               =  +2.19      192  |   +1.65  472 |   +0.53 1070 |  +10.05  723 |  UMass Lowell
 574  Brooke Zartman            =  +2.18      161  |   -0.13 1678 |   +2.31  143 |  +20.40  338 |  Miami (OH)
 575  Shayla Smith              =  +2.18      336  |   +1.23  658 |   +0.95  757 |   +6.06  998 |  Temple
 576  Camryn Runner             =  +2.18      390  |   +1.81  403 |   +0.37 1222 |  +14.32  533 |  Colorado St.
 577  Tyreona Sibley            =  +2.18      215  |   +1.16  692 |   +1.02  698 |  +19.23  370 |  Georgia
 578  Nylah Wilson              =  +2.17      194  |   +0.53 1110 |   +1.64  364 |  +18.06  412 |  West Virginia
 579  Trystan James             =  +2.16      286  |   +2.56  212 |   -0.40 2012 |   +2.35 1300 |  UNLV
 580  Allie Turner              =  +2.16      387  |   +0.79  922 |   +1.37  478 |   +5.29 1054 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jillian Huerter           =  +2.16      293  |   +1.67  462 |   +0.49 1103 |  +10.12  720 |  Fairfield
 582  Chrysta Narcisse          =  +2.16      353  |   -0.02 1579 |   +2.18  180 |  +10.50  700 |  Southern Miss.
 583  Divine Dibula             =  +2.15      252  |   +1.47  546 |   +0.69  942 |   +9.73  740 |  Monmouth
 584  Leah Brooks               =  +2.15      190  |   +0.84  884 |   +1.32  513 |  +30.84  112 |  Alabama
 585  Maddy Skorupski           =  +2.15      361  |   +2.13  309 |   +0.02 1579 |   +3.98 1163 |  Green Bay
 586  Kaylinn Bethea            =  +2.15      221  |   +2.24  272 |   -0.09 1694 |   +2.71 1270 |  Saint Joseph's
 587  Aniah Alexis              =  +2.14      417  |   +0.25 1327 |   +1.89  274 |  +14.47  526 |  Rice
 588  Tahys Da Silva            =  +2.14      300  |   +0.72  962 |   +1.42  450 |  +13.05  593 |  Texas Tech
 589  Saniya Burks              =  +2.14      359  |   +1.38  596 |   +0.76  885 |  +20.38  339 |  Texas St.
 590  Brooke Walker             =  +2.14      156  |   +1.37  600 |   +0.77  876 |  +20.12  346 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Eva Hamlil                =  +2.14      209  |   +1.01  778 |   +1.13  624 |  +14.33  531 |  New Mexico St.
 592  Emily McElmurry           =  +2.14      315  |   +1.62  491 |   +0.52 1084 |   +9.41  758 |  Eastern Wash.
 593  Aurora Sørbye             =  +2.13      362  |   +2.85  153 |   -0.72 2305 |   +9.84  733 |  Wake Forest
 594  Jianna Morris             =  +2.13      385  |   +2.58  208 |   -0.45 2058 |  +12.15  626 |  Arkansas
 595  Mariam Traore             =  +2.13      167  |   +2.21  279 |   -0.08 1680 |  +21.84  287 |  BYU
 596  Kennedy Austin            =  +2.11      270  |   +1.32  620 |   +0.79  868 |   +9.69  742 |  UMBC
 597  Olivia Anderson           =  +2.11      179  |   +0.59 1063 |   +1.52  412 |  +13.35  576 |  UC Santa Barbara
 598  Thalia Shepard            =  +2.11      230  |   +0.02 1530 |   +2.09  207 |   +1.96 1331 |  Towson
 599  Ana Pinheiro              =  +2.11      256  |   +0.81  900 |   +1.30  528 |  +15.82  478 |  Idaho
 600  Leia Edwards              =  +2.11      208  |   +1.59  502 |   +0.52 1081 |   +1.07 1411 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Katie Reed                =  +2.11      197  |   +1.77  421 |   +0.34 1245 |  +19.63  359 |  Murray St.
 602  Amandine Amorich          =  +2.11      201  |   +0.09 1472 |   +2.02  242 |   +3.65 1193 |  Loyola Maryland
 603  Avery Wagner              =  +2.11      315  |   +0.75  946 |   +1.36  491 |   +5.09 1069 |  Purdue Fort Wayne
 604  Delaney Gibb              =  +2.11      325  |   +1.81  404 |   +0.30 1291 |  +17.14  438 |  BYU
 605  Latazia Williamson        =  +2.11      291  |   +1.15  694 |   +0.95  753 |   +7.79  858 |  South Dakota
 606  Eva Ruse                  =  +2.10      355  |   +1.91  377 |   +0.19 1409 |   +5.73 1026 |  San Diego
 607  Ella Uriarte              =  +2.09      311  |   +1.07  743 |   +1.02  696 |  +13.95  553 |  Idaho
 608  Alancia Ramsey            =  +2.09      290  |   +1.43  564 |   +0.66  964 |  +22.18  277 |  Pittsburgh
 609  McKenna Murphy            =  +2.09      351  |   +1.42  574 |   +0.68  952 |  +15.07  503 |  Colorado St.
 610  Brooklynn Renn            =  +2.09      264  |   +1.19  677 |   +0.90  792 |  +10.64  692 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Mallory Heyer             =  +2.09      357  |   +2.11  314 |   -0.03 1627 |  +13.32  581 |  Oregon
 612  Kailyn Fields             =  +2.09      269  |   +1.07  744 |   +1.02  701 |   +1.93 1332 |  Radford
 613  Alyssa Ervin              =  +2.08      364  |   +1.55  514 |   +0.53 1076 |  +11.49  657 |  Furman
 614  Lulu Twidale              =  +2.07      394  |   +1.57  507 |   +0.50 1094 |  +14.76  516 |  California
 615  Martina Anyango           =  +2.07      249  |   +1.36  601 |   +0.70  929 |  +13.77  562 |  Texas Tech
 616  Amiya Joyner              =  +2.06      192  |   +1.73  438 |   +0.34 1250 |  +28.63  148 |  Louisville
 617  Haven Ford                =  +2.06      406  |   +2.99  133 |   -0.93 2492 |  +12.57  609 |  Murray St.
 618  Koko Akridge              =  +2.06      357  |   -0.02 1576 |   +2.08  212 |   +7.60  869 |  Sacramento St.
 619  Taylor Henderson          =  +2.06      405  |   +2.00  345 |   +0.06 1544 |   +8.21  831 |  Purdue
 620  Alexis Black              =  +2.05      109  |   +0.62 1045 |   +1.43  449 |  +20.24  343 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Addison Carr              =  +2.05      129  |   +0.79  920 |   +1.26  557 |  +26.81  183 |  Texas St.
 622  Sarah Owona               =  +2.04      346  |   +0.92  829 |   +1.12  632 |   +9.41  759 |  Chattanooga
 623  BO.FROST                  =  +2.04      107  |   +0.86  869 |   +1.18  601 |  +20.67  333 |  Georgetown
 624  Kylee Fox                 =  +2.04      309  |   +2.90  146 |   -0.86 2443 |   +5.20 1058 |  Santa Clara
 625  Blair Baugus              =  +2.04      461  |   +0.42 1173 |   +1.62  372 |   +4.05 1158 |  Middle Tenn.
 626  McKenna Johnson           =  +2.04      251  |   +1.66  467 |   +0.38 1213 |   +5.26 1056 |  Green Bay
 627  Dee Alexander             =  +2.04      263  |   +1.95  355 |   +0.09 1517 |   +8.94  783 |  Cincinnati
 628  Nyadieng Yiech            =  +2.03      372  |   +1.66  471 |   +0.37 1217 |   +6.18  987 |  Grand Canyon
 629  Laura Vilcinskas          =  +2.03      142  |   +1.66  470 |   +0.37 1219 |  +32.67   85 |  TCU
 630  Mady Cartwright           =  +2.02      330  |   +0.87  861 |   +1.15  614 |  +16.18  464 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Doneelah Washington       =  +2.02      262  |   +0.91  836 |   +1.11  637 |  +23.92  234 |  Ole Miss
 632  Molly Lavin               =  +2.02      235  |   +0.89  845 |   +1.13  628 |   +6.92  929 |  Drexel
 633  Alyse Aby                 =  +2.02      235  |   -0.01 1571 |   +2.03  236 |  +10.22  713 |  Eastern Wash.
 634  Ja'Kahla Craft            =  +2.02      404  |   +1.08  738 |   +0.94  765 |   +4.53 1124 |  Seton Hall
 635  Hailey Adams              =  +2.02      417  |   -0.20 1744 |   +2.21  172 |  +13.64  566 |  Rice
 636  Jaida Civil               =  +2.00      288  |   +1.06  749 |   +0.95  755 |  +22.51  270 |  Ole Miss
 637  Gina Davorija             =  +2.00      374  |   +3.30  103 |   -1.30 2754 |   +8.20  832 |  DePaul
 638  Tutu Clayton              =  +2.00      382  |   +1.36  603 |   +0.64  979 |  +10.52  698 |  UIC
 639  Nastja Claessens          =  +2.00      479  |   +0.13 1431 |   +1.87  280 |  +13.96  552 |  Kansas St.
 640  Cyanne Coe                =  +2.00      232  |   +0.06 1501 |   +1.94  260 |  +10.87  676 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Maya Braxton-Young        =  +1.99      331  |   +0.91  835 |   +1.08  661 |   +7.91  853 |  New Hampshire
 642  Júlia Garcia Roig         =  +1.98      313  |   +0.39 1201 |   +1.59  380 |   +4.98 1081 |  Drexel
 643  Johanna Potter            =  +1.98      218  |   -0.06 1616 |   +2.04  231 |   +9.87  732 |  Stony Brook
 644  Sarah Taub                =  +1.97      156  |   -0.29 1818 |   +2.26  157 |   +2.60 1283 |  McNeese
 645  Divine Bourrage           =  +1.97      150  |   +1.10  727 |   +0.86  813 |  +35.23   55 |  Illinois
 646  Macie Mays                =  +1.97      282  |   +0.86  868 |   +1.10  643 |   +8.61  807 |  Missouri St.
 647  Alyssa Jackson            =  +1.96      209  |   +1.13  708 |   +0.84  833 |   +9.07  779 |  San Diego St.
 648  Imani Lester              =  +1.96      211  |   +0.31 1280 |   +1.66  357 |  +21.77  288 |  Rutgers
 649  Shelley Duchemin          =  +1.96      181  |   +0.10 1451 |   +1.86  284 |   +5.72 1027 |  Seattle U
 650  Natalya Hodge             =  +1.95      295  |   +0.47 1151 |   +1.49  430 |  +13.88  556 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Tyi Skinner               =  +1.95      304  |   +0.91  834 |   +1.04  684 |  +14.82  509 |  Syracuse
 652  Marisa Frost              =  +1.95      313  |   +2.70  184 |   -0.75 2327 |   +1.70 1359 |  North Dakota St.
 653  Gabby Grantham-Medley     =  +1.95      338  |   +1.93  367 |   +0.02 1576 |   +6.13  993 |  Duquesne
 654  Chloe Spreen              =  +1.95      161  |   +0.67 1012 |   +1.28  542 |  +13.02  594 |  Illinois St.
 655  Heidi Williams            =  +1.94      315  |   +0.81  904 |   +1.12  629 |   +7.23  895 |  UMBC
 656  Rebecca Donnelly          =  +1.94      342  |   +1.93  366 |   +0.01 1590 |   +2.13 1315 |  UC Davis
 657  Elisa Mevius              =  +1.93      344  |   +1.45  554 |   +0.48 1107 |   +3.82 1178 |  Green Bay
 658  Zoe Brooks                =  +1.93      336  |   +1.20  674 |   +0.73  914 |   +9.19  772 |  NC State
 659  Abigail Wright            =  +1.93      373  |   +0.92  831 |   +1.01  709 |   +4.65 1113 |  Harvard
 660  Journee Hampton           =  +1.93      264  |   +0.93  822 |   +0.99  720 |   +4.45 1132 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Maya Aguilar              =  +1.92      218  |   +1.02  768 |   +0.90  790 |   -2.86 1730 |  Mercyhurst
 662  LaNae' Corbett            =  +1.92      268  |   -0.55 2069 |   +2.47  111 |   +8.09  839 |  Elon
 663  Michelle Ugwah            =  +1.91      204  |   -0.15 1706 |   +2.07  220 |   +8.47  813 |  Eastern Ky.
 664  Natassja Kolff            =  +1.91      100  |   +0.27 1305 |   +1.64  365 |  +32.66   86 |  Rutgers
 665  Paige Kohler              =  +1.91      257  |   +0.08 1486 |   +1.83  291 |   +9.79  737 |  Fairfield
 666  Savi Mi                   =  +1.91      185  |   +1.68  456 |   +0.23 1366 |  +12.12  632 |  San Francisco
 667  Aubrey Shaw               =  +1.91      186  |   +0.17 1409 |   +1.74  319 |   +8.87  793 |  Harvard
 668  Ella Johnson              =  +1.90      182  |   -0.60 2111 |   +2.50  108 |   +6.07  997 |  Montana St.
 669  Dyani Ananiev             =  +1.90      282  |   +1.54  520 |   +0.36 1229 |   +7.73  862 |  Portland
 670  Taylor Wilson             =  +1.90      291  |   +0.57 1076 |   +1.33  503 |   +4.90 1090 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Dally Moreno              =  +1.90      153  |   +1.60  498 |   +0.30 1288 |   +6.52  958 |  Howard
 672  Gabby Spink               =  +1.89      254  |   +0.50 1127 |   +1.39  465 |   +6.59  950 |  Saint Louis
 673  Lilly Taulelei            =  +1.89      228  |   +0.94  819 |   +0.95  756 |  +17.31  432 |  Rice
 674  Daniah Trammell           =  +1.88      212  |   +0.39 1203 |   +1.50  424 |  +15.45  488 |  Arkansas
 675  Kate Novik                =  +1.88      299  |   +0.36 1239 |   +1.52  411 |  +13.50  570 |  South Fla.
 676  Jalynn Bristow            =  +1.88      398  |   +0.51 1121 |   +1.37  479 |  +10.63  693 |  Texas Tech
 677  Amor Harris               =  +1.88      194  |   +1.03  764 |   +0.85  821 |   +8.89  789 |  George Washington
 678  Sintija Aukštikalnytė     =  +1.88      196  |   +1.80  407 |   +0.08 1527 |  +15.50  486 |  Virginia
 679  Kate Hollifield           =  +1.88      296  |   +1.32  622 |   +0.56 1053 |  +10.18  715 |  Western Caro.
 680  Caitlyn Martin            =  +1.87      201  |   -0.02 1575 |   +1.89  277 |  +13.59  567 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Alana Reddy               =  +1.87      218  |   +0.11 1450 |   +1.76  312 |   -0.37 1516 |  Lehigh
 682  Gift Ezekiel              =  +1.86      137  |   +1.29  633 |   +0.58 1031 |  +23.09  257 |  Iowa St.
 683  Kyla Abraham              =  +1.85      133  |   +0.51 1120 |   +1.34  496 |  +28.49  149 |  Baylor
 684  Aina Cargol               =  +1.85      415  |   +0.53 1105 |   +1.31  514 |   +7.74  861 |  San Francisco
 685  Karina Bystry             =  +1.85      234  |   +0.82  899 |   +1.03  688 |  +21.34  304 |  Butler
 686  Raegan McCowan            =  +1.84      419  |   +2.37  244 |   -0.52 2128 |   +9.54  749 |  Houston
 687  Lala Woods                =  +1.84      171  |   +1.48  541 |   +0.36 1225 |   +6.99  920 |  Maine
 688  Lydia Ledford             =  +1.84      264  |   +0.48 1144 |   +1.37  486 |  +10.04  724 |  Chattanooga
 689  Inia Jones                =  +1.84      262  |   +2.04  327 |   -0.20 1796 |   +5.07 1071 |  Bradley
 690  Natalia Chavez            =  +1.84      139  |   +1.99  346 |   -0.15 1738 |  +17.52  426 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Riley Grohman             =  +1.84      192  |   +1.11  723 |   +0.73  912 |  +15.15  500 |  Abilene Christian
 692  Baylee Lowder             =  +1.84      179  |   +1.15  700 |   +0.69  941 |   +4.22 1146 |  Coastal Carolina
 693  Gabby White               =  +1.84      271  |   +1.63  486 |   +0.21 1387 |  +13.66  564 |  North Carolina
 694  Bella Flemings            =  +1.84      274  |   +0.35 1242 |   +1.48  432 |   +7.17  899 |  Duke
 695  Zoey Ward                 =  +1.83      489  |   +2.02  339 |   -0.18 1774 |   +5.81 1017 |  DePaul
 696  Kayla Cooper              =  +1.83      414  |   +1.86  389 |   -0.03 1626 |   +8.51  811 |  Southern Ill.
 697  Amber Bullard             =  +1.83      269  |   +0.71  966 |   +1.12  633 |   +8.83  795 |  Cincinnati
 698  Zania Socka-Nguemen       =  +1.81      289  |   +0.79  921 |   +1.03  694 |  +19.86  352 |  Indiana
 699  Ella Riggs                =  +1.81      194  |   +0.80  909 |   +1.01  710 |   -5.66 1979 |  Oakland
 700  Caitlyn Kramer            =  +1.81      285  |   +1.00  785 |   +0.82  847 |   +1.80 1348 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Breona Hurd               =  +1.81      341  |   +1.74  431 |   +0.07 1534 |   +8.93  786 |  Virginia
 702  Erica Moon                =  +1.81      308  |   +0.70  980 |   +1.10  645 |   +3.68 1191 |  Georgia Tech
 703  Lea Bartelme              =  +1.79      270  |   +0.69  992 |   +1.10  647 |  +15.61  483 |  Maryland
 704  Izzie Harms               =  +1.79      142  |   -0.04 1591 |   +1.83  293 |  +12.77  600 |  Boise St.
 705  Kaniya Boyd               =  +1.79      370  |   +0.56 1082 |   +1.22  576 |   +6.90  932 |  Texas A&M
 706  Grace Slaughter           =  +1.78      482  |   +2.57  210 |   -0.78 2359 |   +9.92  727 |  Missouri
 707  Quanirah Montague         =  +1.78      223  |   +0.40 1190 |   +1.38  472 |  +10.50  699 |  Auburn
 708  Evelina Otto              =  +1.78      186  |   +1.39  587 |   +0.39 1203 |  +16.18  465 |  Utah
 709  Tabitha Betson            =  +1.78      194  |   +0.90  842 |   +0.88  804 |  +27.72  164 |  Michigan St.
 710  Alyssa Sand               =  +1.78      278  |   +0.50 1124 |   +1.27  548 |   +4.71 1109 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Sarah Rambus              =  +1.78      321  |   +0.98  794 |   +0.80  864 |  +14.22  539 |  Syracuse
 712  Oshauna Holland           =  +1.77      321  |   +2.50  224 |   -0.72 2308 |   +7.21  897 |  Wake Forest
 713  Niamya Holloway           =  +1.77      245  |   +0.06 1493 |   +1.71  335 |   +2.34 1301 |  Creighton
 714  Ivana Krajina             =  +1.76      105  |   +0.27 1308 |   +1.49  427 |  +21.06  317 |  LMU (CA)
 715  Kathy Kersaint            =  +1.76      334  |   +0.48 1139 |   +1.28  543 |   +8.74  799 |  Monmouth
 716  Desrae Kyles              =  +1.76      186  |   +0.37 1224 |   +1.39  469 |  +21.93  284 |  Ole Miss
 717  Allison Kaminski          =  +1.76       98  |   +1.55  517 |   +0.21 1382 |   -0.72 1545 |  FDU
 718  Sinai Douglas             =  +1.76      229  |   +1.33  613 |   +0.43 1160 |   -1.63 1631 |  FGCU
 719  Fiona Madigan             =  +1.76      120  |   +0.55 1094 |   +1.21  586 |   +3.34 1217 |  NIU
 720  Louis Volker              =  +1.75      417  |   +1.63  485 |   +0.13 1480 |   +8.05  845 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Whitley Rogers            =  +1.75      261  |   +1.88  384 |   -0.13 1721 |  +12.08  635 |  Arkansas
 722  Lauren Jacobs             =  +1.75      173  |   +0.70  982 |   +1.05  676 |  +25.46  212 |  Ole Miss
 723  Ella Bobe                 =  +1.75      168  |   +1.68  459 |   +0.07 1529 |   -2.19 1673 |  Southern Ind.
 724  Mimi Thiero               =  +1.75      107  |   +0.61 1048 |   +1.13  622 |  +30.67  114 |  Maryland
 725  Michaela Fairwell         =  +1.75      148  |   +1.80  409 |   -0.05 1648 |  +13.84  559 |  UC San Diego
 726  Kinley Asp                =  +1.75      405  |   +1.33  614 |   +0.42 1170 |   +3.09 1234 |  Marquette
 727  Elli Guiney               =  +1.75      401  |   +0.22 1362 |   +1.53  408 |   +5.46 1040 |  Pepperdine
 728  Keiara Curtis             =  +1.74      191  |   +1.12  715 |   +0.63  990 |   +2.98 1247 |  New Mexico
 729  Ann Zachariah             =  +1.74      256  |   +1.22  665 |   +0.52 1082 |  +11.19  667 |  VCU
 730  Laniah Wills              =  +1.73      201  |   +2.41  235 |   -0.68 2267 |  +21.76  289 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Kayla King                =  +1.73      180  |   +0.80  911 |   +0.93  772 |  +14.63  519 |  Houston
 732  Key Roseby                =  +1.73      390  |   +2.04  331 |   -0.31 1897 |  +11.80  645 |  UCF
 733  Shannon Blacher           =  +1.73      272  |   +0.36 1233 |   +1.37  485 |   -3.84 1815 |  Southern Ind.
 734  Taliyah Logwood           =  +1.72      194  |   +1.40  584 |   +0.32 1270 |   +7.61  868 |  Temple
 735  Kendall Hendrix           =  +1.72      277  |   +0.33 1261 |   +1.38  473 |   -1.89 1649 |  Loyola Chicago
 736  Elyn Bowers               =  +1.71      364  |   +1.88  385 |   -0.17 1761 |   +8.00  846 |  Eastern Wash.
 737  Elena Alvarez Castellanos =  +1.70      293  |   +0.49 1136 |   +1.21  583 |   +6.16  989 |  Davidson
 738  Dani Carnegie             =  +1.69      340  |   +1.26  648 |   +0.44 1144 |  +19.35  366 |  Iowa
 739  Daniele Paunksnyte        =  +1.69      389  |   +1.41  579 |   +0.28 1307 |   +6.92  928 |  Boston College
 740  Jasmyn Cooper-Derba       =  +1.69      433  |   +2.38  238 |   -0.70 2281 |   +5.72 1028 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Trinity Moore             =  +1.68      312  |   +0.82  897 |   +0.87  810 |  +10.70  688 |  James Madison
 742  Candace Kpetikou          =  +1.68      333  |   +1.13  707 |   +0.55 1060 |  +12.32  618 |  UCF
 743  Khia Miller               =  +1.68      447  |   +1.21  672 |   +0.47 1115 |   +6.00 1002 |  Georgetown
 744  Averie Lower              =  +1.68      183  |   +1.01  779 |   +0.67  956 |  +23.23  252 |  Arizona St.
 745  Maia Jones                =  +1.67      307  |   +3.11  118 |   -1.44 2817 |   +4.12 1153 |  Santa Clara
 746  Alonya Waldon             =  +1.67      184  |   +2.04  330 |   -0.36 1965 |   +2.21 1309 |  North Florida
 747  Neleigh Gessert           =  +1.67      233  |   +0.85  878 |   +0.83  843 |   +3.03 1241 |  Creighton
 748  Morgan Stewart            =  +1.67      319  |   +1.62  490 |   +0.05 1548 |  +13.28  584 |  Florida St.
 749  Ja'Kyah Smith             =  +1.67      290  |   +0.30 1286 |   +1.37  477 |  +19.98  349 |  Tulane
 750  Lani Smallwood            =  +1.67      121  |   +0.68 1005 |   +0.99  724 |  +24.01  230 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Dymonique Maxie           =  +1.66      250  |   +1.22  662 |   +0.44 1142 |   +6.93  927 |  UC San Diego
 752  Jelena Bulajic            =  +1.66      364  |   +1.64  480 |   +0.02 1575 |   +9.24  769 |  Purdue
 753  Alaina Williams           =  +1.66      221  |   +1.00  787 |   +0.66  963 |   +9.39  760 |  UMBC
 754  Taylor Young              =  +1.65      351  |   +1.81  402 |   -0.16 1748 |   +4.59 1119 |  Oregon St.
 755  Grace Ndubueze            =  +1.65      121  |   -0.02 1581 |   +1.67  348 |  +23.41  248 |  Mississippi St.
 756  Kaelyn Hamilton           =  +1.65      313  |   +1.83  396 |   -0.19 1775 |  +10.14  719 |  Houston
 757  Ava Uhrich                =  +1.65      371  |   +1.09  736 |   +0.56 1048 |   +1.88 1335 |  Southern Utah
 758  Adriana Robles            =  +1.65      317  |   -0.26 1791 |   +1.91  267 |   -0.78 1550 |  UTSA
 759  Kamie Ellis               =  +1.65      171  |   +1.67  461 |   -0.03 1630 |   +5.82 1015 |  Ohio
 760  Dani Ceseretti            =  +1.64      372  |   +2.17  292 |   -0.53 2132 |   +1.18 1404 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Vanessa McManus           =  +1.64      190  |   +1.33  618 |   +0.32 1272 |  +10.68  690 |  Monmouth
 762  Myanna Hatchette          =  +1.64      354  |   +0.14 1424 |   +1.51  420 |   +6.60  949 |  Siena
 763  Lara Alonso               =  +1.64      231  |   +0.52 1111 |   +1.12  635 |   +5.98 1007 |  Oregon St.
 764  Juliann Woodard           =  +1.64      434  |   +0.67 1017 |   +0.98  735 |   +7.51  873 |  High Point
 765  Daniela López             =  +1.63      293  |   -0.04 1587 |   +1.67  353 |   +5.76 1020 |  ETSU
 766  Emilija Dakic             =  +1.63      140  |   +0.73  955 |   +0.90  791 |  +21.08  315 |  Iowa St.
 767  Alice Veilleux            =  +1.63      385  |   +1.76  422 |   -0.14 1727 |   -1.11 1581 |  Bradley
 768  Amaya Stewart             =  +1.63      275  |   +1.44  560 |   +0.19 1416 |  +10.99  673 |  Rhode Island
 769  Emma Schoen               =  +1.62      150  |   +1.60  497 |   +0.02 1569 |  +17.58  423 |  Richmond
 770  Lilah Moore               =  +1.62      195  |   +0.03 1521 |   +1.59  381 |   +0.06 1487 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Bryn Martin               =  +1.62      131  |   +0.87  866 |   +0.75  889 |  +22.71  265 |  Ohio St.
 772  Athena Tomlinson          =  +1.62      441  |   +0.60 1059 |   +1.02  695 |   +7.07  908 |  Boston College
 773  JaNyla Bush               =  +1.61      240  |   -0.32 1849 |   +1.93  261 |   +8.34  820 |  Missouri St.
 774  Deb Okechukwu             =  +1.61      104  |   +1.03  763 |   +0.58 1032 |  +15.24  495 |  Stony Brook
 775  Meghan Schultz            =  +1.61      182  |   -0.08 1630 |   +1.69  344 |   +6.56  953 |  Green Bay
 776  Kam Herring               =  +1.61      125  |   +1.32  621 |   +0.29 1302 |  +13.83  560 |  Marquette
 777  Ainaya Williams           =  +1.60      245  |   +0.13 1435 |   +1.48  434 |   +7.02  916 |  Memphis
 778  Aniss Tagayi              =  +1.60      274  |   +1.54  521 |   +0.06 1541 |   -0.96 1567 |  Ball St.
 779  Skylar Jones              =  +1.60      223  |   +2.01  341 |   -0.41 2022 |  +22.55  269 |  Baylor
 780  Jenessa Cotton            =  +1.60      142  |   -0.10 1657 |   +1.70  336 |  +11.51  656 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Taija Sta. Maria          =  +1.60      341  |   +0.31 1277 |   +1.29  537 |   +6.38  968 |  Pepperdine
 782  Natalie Picton            =  +1.60      359  |   +0.01 1547 |   +1.59  385 |   +6.95  926 |  Sacramento St.
 783  Jordana Codio             =  +1.60      231  |   -0.10 1652 |   +1.69  339 |  +17.08  440 |  Georgia
 784  Kennedy Henry             =  +1.59      453  |   +2.30  260 |   -0.70 2285 |   +0.35 1470 |  Villanova
 785  Hayleigh Breland          =  +1.59      399  |   +1.70  448 |   -0.11 1704 |   +9.30  763 |  Southern Miss.
 786  Chelby Jordan             =  +1.59      359  |   +1.42  573 |   +0.17 1437 |   -6.46 2041 |  Belmont
 787  Kyla Hollier              =  +1.59      103  |   +0.75  945 |   +0.84  832 |  +18.44  400 |  Colorado St.
 788  Aimee Michel              =  +1.58      358  |   +1.31  624 |   +0.27 1321 |   +9.59  748 |  New Mexico St.
 789  London Caldwell           =  +1.58      155  |   +1.14  701 |   +0.43 1151 |   +4.78 1102 |  Delaware
 790  Tootie Lockett            =  +1.58      261  |   +1.14  705 |   +0.44 1140 |  +17.34  429 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Bella Toomey              =  +1.58      103  |   +0.18 1398 |   +1.40  458 |  +18.61  395 |  UNCW
 792  Kylie Buckley             =  +1.57      196  |   +0.94  818 |   +0.63  985 |   +7.84  856 |  St. Bonaventure
 793  Somto Okafor              =  +1.57      148  |   +0.49 1132 |   +1.08  662 |   +9.16  775 |  UCLA
 794  Florence Dallow           =  +1.57      220  |   +0.88  857 |   +0.68  946 |  +10.86  677 |  Portland
 795  Natasa Tausova            =  +1.57      237  |   +1.68  454 |   -0.12 1709 |   +9.09  777 |  San Francisco
 796  Joy Egbuna                =  +1.56      112  |   +1.07  747 |   +0.50 1098 |  +21.64  294 |  Florida St.
 797  Aubrey Beckham            =  +1.56      283  |   -0.61 2123 |   +2.17  184 |  +16.35  458 |  Georgia
 798  Theresa Hagans            =  +1.56      473  |   +0.01 1551 |   +1.55  400 |   +6.81  940 |  SMU
 799  Teigh Yeast               =  +1.55      366  |   +0.16 1412 |   +1.39  466 |   +1.52 1367 |  Robert Morris
 800  Amy Terrian               =  +1.55      231  |   -0.16 1718 |   +1.72  332 |  +22.42  274 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Miriley Simon             =  +1.55      239  |   +1.15  695 |   +0.40 1195 |   +2.82 1262 |  North Dakota St.
 802  Rachel Wirts              =  +1.55      111  |   +0.49 1134 |   +1.06  672 |   +6.30  975 |  Villanova
 803  Sina Höllerl              =  +1.54      179  |   +0.92  827 |   +0.61 1002 |  +25.87  207 |  Oklahoma
 804  Mary Hollensteiner        =  +1.54      196  |   +0.27 1304 |   +1.26  556 |   +8.11  838 |  Harvard
 805  Natalia Martinez          =  +1.53      381  |   +0.69  995 |   +0.84  827 |   +4.26 1143 |  San Diego St.
 806  Kendall Carruthers        =  +1.52      247  |   +0.55 1087 |   +0.97  736 |   +3.21 1227 |  Toledo
 807  Kloe Froebe               =  +1.52      393  |   +1.72  442 |   -0.19 1784 |  +13.91  555 |  Colorado St.
 808  Janessa Kelley            =  +1.52      153  |   +0.23 1344 |   +1.29  535 |   -9.50 2254 |  Alabama A&M
 809  Ja'naya Meyers            =  +1.51      199  |   +1.61  494 |   -0.09 1692 |  -13.04 2481 |  Morgan St.
 810  Alayna Rocco              =  +1.51      174  |   +0.50 1123 |   +1.01  708 |   +7.40  883 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Paloma Garcia Rosado      =  +1.51      227  |   +0.05 1507 |   +1.46  436 |   +2.64 1280 |  Hofstra
 812  Ella Trinkaus             =  +1.51      175  |   +0.24 1339 |   +1.27  554 |   +7.12  903 |  St. Bonaventure
 813  Natalie Wetzel            =  +1.51      193  |   +1.39  589 |   +0.12 1485 |  +18.73  390 |  Miami (FL)
 814  La'Nya Foster             =  +1.51      318  |   +2.22  278 |   -0.72 2300 |   +5.54 1034 |  Georgia Tech
 815  Magdalena Winter          =  +1.51      258  |   -0.50 2026 |   +2.01  244 |  +10.76  685 |  UIC
 816  London Weaver             =  +1.51      215  |   +0.30 1288 |   +1.21  585 |  +11.11  669 |  Chattanooga
 817  Yohana Fami               =  +1.50      187  |   -1.02 2476 |   +2.53  105 |  +18.27  406 |  St. John's (NY)
 818  Emmy Ersdala              =  +1.50      102  |   +0.45 1162 |   +1.05  677 |   +9.20  771 |  UC Davis
 819  Sofia Munoz               =  +1.50      170  |   +1.19  682 |   +0.31 1275 |   +9.18  774 |  Georgia Tech
 820  Daejah Richmond           =  +1.50      337  |   +0.26 1318 |   +1.23  567 |   +7.48  874 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Eva Agba                  =  +1.50      269  |   +0.53 1106 |   +0.96  741 |  +11.40  661 |  New Mexico St.
 822  Addie Biel                =  +1.49      190  |   +1.09  732 |   +0.40 1187 |   +4.06 1157 |  App State
 823  Laura Williams            =  +1.49      222  |   -0.40 1940 |   +1.89  276 |  +19.86  353 |  Southern California
 824  Praise Egharevba          =  +1.49      153  |   +0.18 1393 |   +1.31  522 |   +5.10 1067 |  UTSA
 825  Mackenzie Shivers         =  +1.48      123  |   +0.71  969 |   +0.78  874 |  +14.45  527 |  Oregon St.
 826  Orlagh Gormley            =  +1.48      430  |   +1.28  637 |   +0.20 1395 |   -3.78 1810 |  Providence
 827  Camryn Tade               =  +1.48      337  |   +1.18  684 |   +0.30 1285 |   +3.94 1169 |  Army West Point
 828  Maggie Hutka              =  +1.47      225  |   +0.42 1177 |   +1.05  675 |   +3.81 1181 |  Idaho St.
 829  Shakira Gresham           =  +1.46      199  |   +0.19 1387 |   +1.28  546 |   -1.18 1592 |  Longwood
 830  Lucile Jerome             =  +1.46      414  |   +2.00  342 |   -0.54 2142 |   +3.76 1186 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Ella Wigal                =  +1.45      211  |   -0.84 2315 |   +2.29  149 |   -0.65 1535 |  Winthrop
 832  Natalie Fox               =  +1.45      232  |   -0.13 1682 |   +1.58  386 |   +6.67  945 |  William & Mary
 833  Chelsea Bishop            =  +1.45      189  |   +1.38  597 |   +0.08 1526 |   +3.89 1171 |  UT Arlington
 834  Destiny Bynum-Johnson     =  +1.45      316  |   +1.11  721 |   +0.34 1248 |   -1.26 1601 |  Howard
 835  Clare Valentine           =  +1.45      260  |   +0.10 1468 |   +1.35  492 |   +3.75 1187 |  Idaho St.
 836  Nicole Ogun               =  +1.45      348  |   +0.63 1039 |   +0.81  854 |   -7.15 2091 |  Utah St.
 837  Reganne Reardon           =  +1.44      234  |   +1.28  636 |   +0.16 1442 |   +4.17 1150 |  Army West Point
 838  Emma Briggs               =  +1.44      336  |   +0.31 1278 |   +1.13  623 |  +11.75  646 |  Furman
 839  Anastasija Veljovic       =  +1.44      314  |   -0.74 2235 |   +2.18  177 |   +6.23  982 |  Fordham
 840  McKinley Willardson       =  +1.44      233  |   -0.74 2228 |   +2.17  182 |   +7.78  859 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  McKayla Hosley            =  +1.44      187  |   +1.22  664 |   +0.21 1379 |   +0.45 1462 |  Longwood
 842  Safi Kolliegbo            =  +1.43      282  |   +1.19  683 |   +0.25 1347 |   +0.97 1421 |  Delaware
 843  Ashna Tambe               =  +1.43       97  |   +0.85  879 |   +0.58 1022 |  +12.76  602 |  Penn
 844  Tessa Liggio              =  +1.43      298  |   +1.75  426 |   -0.32 1921 |   +1.31 1389 |  Bucknell
 845  Mikaia Litza              =  +1.43      506  |   +2.35  251 |   -0.92 2489 |   +5.75 1022 |  DePaul
 846  Ashley Singhateh          =  +1.43      430  |   +1.33  611 |   +0.09 1514 |   -2.14 1666 |  Indiana St.
 847  Chinenye Odenigbo         =  +1.42      248  |   +1.08  737 |   +0.34 1247 |   +5.82 1014 |  Massachusetts
 848  Esmeralda Enriquez        =  +1.42      383  |   +1.26  647 |   +0.17 1440 |  +11.08  670 |  Houston
 849  Jasleen Green             =  +1.42      335  |   +2.58  207 |   -1.16 2658 |   +7.03  915 |  Arizona
 850  Jamisyn Stinson           =  +1.42      251  |   +2.06  326 |   -0.65 2238 |   -0.78 1551 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Brooklynn Haywood         =  +1.42      310  |   +0.84  882 |   +0.57 1034 |  +10.58  697 |  Oregon
 852  Harissoum Coulibaly       =  +1.41      246  |   +0.73  956 |   +0.68  947 |  +17.06  442 |  Tennessee
 853  Reagan Hurst              =  +1.41      226  |   +1.29  632 |   +0.12 1484 |   +6.44  963 |  Massachusetts
 854  Idara Udo                 =  +1.40      290  |   -0.15 1704 |   +1.56  397 |   -1.35 1605 |  UTSA
 855  Payton Muma               =  +1.40      205  |   +1.52  526 |   -0.12 1713 |   -6.32 2028 |  Wyoming
 856  Nasi Simmons              =  +1.40      188  |   +0.55 1091 |   +0.86  817 |   +7.41  881 |  Columbia
 857  Kamora Pruitt             =  +1.40      255  |   -0.12 1668 |   +1.51  415 |   +9.18  773 |  NC State
 858  Raiane Dos Santos         =  +1.39      175  |   +0.83  893 |   +0.57 1042 |   +7.14  902 |  Stony Brook
 859  Carleigh Wenzel           =  +1.39      197  |   +0.35 1245 |   +1.04  682 |  +23.57  246 |  Virginia Tech
 860  Stephanie Okechukwu       =  +1.39      209  |   +0.36 1240 |   +1.03  687 |  +14.13  544 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Mariyah Noel              =  +1.39      234  |   -1.05 2496 |   +2.43  118 |   +7.09  905 |  Kansas
 862  Anyla Herbert             =  +1.38      326  |   +0.95  809 |   +0.43 1152 |   +3.04 1239 |  Iona
 863  Emily Eadie               =  +1.38      222  |   +0.70  984 |   +0.68  951 |   +6.58  951 |  Princeton
 864  Yu Han Lin                =  +1.38      334  |   +1.43  569 |   -0.06 1655 |   +2.55 1286 |  Marquette
 865  Sophia Gregory            =  +1.37      253  |   -0.35 1881 |   +1.72  325 |   -1.18 1593 |  Liberty
 866  Abbey Schreacke           =  +1.37      196  |   +1.51  537 |   -0.14 1725 |  +12.26  621 |  Missouri
 867  Keslyn Secrist            =  +1.37      386  |   +2.18  288 |   -0.82 2395 |  +11.89  640 |  Murray St.
 868  Stella Lockhart           =  +1.37      179  |   +0.40 1191 |   +0.97  739 |   +6.86  937 |  Georgetown
 869  J'Niya Weaver             =  +1.37      179  |   +1.27  643 |   +0.10 1507 |   -0.88 1561 |  Jacksonville
 870  Alicia Mitchell           =  +1.37      117  |   +1.10  729 |   +0.27 1326 |  +11.59  654 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Anna Liepina              =  +1.36      149  |   +0.71  973 |   +0.65  971 |  +19.21  371 |  Miami (FL)
 872  Hila Karsh                =  +1.36      189  |   +0.96  802 |   +0.40 1194 |   +7.09  904 |  Xavier
 873  Serenity Lancaster        =  +1.35       98  |   +1.11  724 |   +0.25 1344 |  +19.43  363 |  St. John's (NY)
 874  Meri Kanerva              =  +1.35      432  |   +0.41 1184 |   +0.94  758 |   +3.88 1172 |  Xavier
 875  GiGi Gamble               =  +1.35      380  |   +1.43  566 |   -0.09 1686 |   +7.97  850 |  Monmouth
 876  Marissa Gingrich          =  +1.35      114  |   +0.02 1534 |   +1.33  508 |  +15.52  485 |  NJIT
 877  Jada Maples               =  +1.34      114  |   +1.11  720 |   +0.23 1356 |  +18.92  380 |  Missouri
 878  Chloe Dix                 =  +1.34      154  |   +0.90  841 |   +0.44 1147 |   +7.06  909 |  Columbia
 879  Alyssa Koerkenmeier       =  +1.34      281  |   -0.35 1894 |   +1.69  340 |   +6.75  944 |  Saint Louis
 880  Izzy Sullivan             =  +1.33      164  |   +0.77  936 |   +0.57 1041 |   -1.22 1597 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Brooke McLeod             =  +1.33      295  |   +0.10 1460 |   +1.23  569 |   +6.44  964 |  Dayton
 882  Amaya Williams            =  +1.33      161  |   +0.30 1287 |   +1.04  685 |  +21.91  285 |  Arizona St.
 883  Kynnedi Davis             =  +1.33      326  |   +1.36  605 |   -0.03 1625 |   +7.94  852 |  Southern Ill.
 884  Xamiya Walton             =  +1.33      252  |   +1.36  604 |   -0.03 1631 |   +5.84 1012 |  Northwestern
 885  Lauren Johnson            =  +1.33      271  |   -0.10 1655 |   +1.43  448 |   +3.01 1245 |  Utah Valley
 886  Ariel Little              =  +1.32      261  |   +0.33 1264 |   +1.00  719 |   +7.99  848 |  Stony Brook
 887  Lydia Chatira             =  +1.32      399  |   +1.26  649 |   +0.06 1536 |   +3.81 1179 |  Harvard
 888  Reyleigh Hess             =  +1.32      279  |   +1.31  626 |   +0.01 1584 |   +8.26  827 |  California Baptist
 889  Mackenzie Pettinelli      =  +1.32      247  |   +0.68  998 |   +0.64  982 |   +6.18  988 |  St. Bonaventure
 890  Mikayla Werner            =  +1.31      286  |   -0.57 2089 |   +1.89  278 |   +3.54 1205 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jada Kendrick             =  +1.31      216  |   -0.91 2368 |   +2.22  169 |   +2.66 1277 |  Howard
 892  Savannah Curry            =  +1.31      225  |   +0.27 1309 |   +1.04  686 |  +13.36  574 |  South Fla.
 893  Sahnya Jah                =  +1.31      213  |   +0.22 1360 |   +1.09  655 |   +5.29 1053 |  Cincinnati
 894  Grace McDonough           =  +1.31      296  |   +1.41  578 |   -0.10 1699 |  +10.86  679 |  James Madison
 895  Shadasia Brackens         =  +1.30      266  |   +1.02  771 |   +0.28 1308 |   +0.48 1458 |  Old Dominion
 896  Kinley Lewis              =  +1.30      175  |   +0.10 1465 |   +1.21  589 |  +11.06  671 |  James Madison
 897  Loghan Johnson            =  +1.30      171  |   +0.50 1126 |   +0.80  865 |  +12.73  604 |  UNCW
 898  Tiara Bellamy             =  +1.30      240  |   +0.75  948 |   +0.55 1056 |   +7.04  913 |  UMBC
 899  Sophie Hawkinson          =  +1.30      253  |   +1.07  746 |   +0.23 1361 |   +0.83 1430 |  North Dakota St.
 900  Brianne Bailey            =  +1.30      129  |   +0.92  828 |   +0.38 1214 |   +2.96 1248 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Lauren Bailey             =  +1.29      153  |   -0.42 1956 |   +1.72  330 |  +16.80  447 |  Furman
 902  Joanie Quinn              =  +1.29      302  |   +0.63 1040 |   +0.66  965 |   -3.58 1793 |  La Salle
 903  Harmonie Ware             =  +1.29      177  |   +0.25 1328 |   +1.04  681 |  +16.32  459 |  Georgia
 904  Karisma Flores            =  +1.29      215  |   +0.33 1262 |   +0.95  750 |   +8.25  828 |  UC Santa Barbara
 905  Claire Fraser             =  +1.29      315  |   +1.54  522 |   -0.25 1844 |   +3.95 1166 |  Seattle U
 906  Noa Morro                 =  +1.29      175  |   -0.43 1969 |   +1.72  328 |  +33.36   74 |  LSU
 907  Jaleesa Molina            =  +1.28      232  |   -0.28 1806 |   +1.56  395 |  +11.74  648 |  Syracuse
 908  Carmaya Bowman            =  +1.28      156  |   +0.21 1366 |   +1.07  666 |   -1.96 1656 |  Mercyhurst
 909  Courtenay Lee             =  +1.28      107  |   +0.01 1546 |   +1.27  551 |   -6.97 2079 |  Southeast Mo. St.
 910  Karrington Asp            =  +1.28      296  |   +1.11  718 |   +0.17 1441 |   +0.47 1460 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Ava Schmidt               =  +1.27      109  |   +0.57 1075 |   +0.71  928 |  +16.41  457 |  Santa Clara
 912  Kayleigh Heckel           =  +1.27      145  |   +0.86  870 |   +0.41 1177 |   +6.84  938 |  UConn
 913  Solenne Olenga            =  +1.27      229  |   +0.29 1291 |   +0.98  730 |   -0.48 1524 |  Lamar University
 914  Danae Powell              =  +1.26      267  |   -1.50 2746 |   +2.76   78 |   +8.24  829 |  LMU (CA)
 915  Kobe Johnson              =  +1.26      126  |   +0.66 1021 |   +0.60 1010 |   +4.18 1148 |  UTEP
 916  Kristen McMillan          =  +1.26      282  |   +0.01 1541 |   +1.25  563 |   +1.86 1338 |  Indiana St.
 917  Mable Doumbia             =  +1.25      229  |   +0.03 1517 |   +1.22  579 |   +7.41  882 |  FIU
 918  NYA.ROBERTSON             =  +1.25      201  |   +1.11  719 |   +0.14 1465 |  +19.81  355 |  Tennessee
 919  Maggie Taylor             =  +1.25      161  |   +0.69  996 |   +0.56 1049 |   +2.60 1284 |  Drake
 920  Laylah Reese              =  +1.25      261  |   -0.34 1877 |   +1.59  383 |   -3.19 1753 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Caitlin Staley            =  +1.24      128  |   +0.92  826 |   +0.32 1274 |  +29.97  124 |  Alabama
 922  Brooke Wilson             =  +1.24      267  |   -0.09 1643 |   +1.33  499 |   +4.41 1134 |  Army West Point
 923  Jadyn Atchison            =  +1.23      246  |   +1.63  484 |   -0.40 2003 |   -1.13 1583 |  App State
 924  Saroiya Ajomale           =  +1.23      361  |   +1.54  518 |   -0.31 1907 |   +0.44 1466 |  Indiana St.
 925  Raevin Washington         =  +1.23      275  |   +1.40  583 |   -0.17 1763 |   +6.51  959 |  Duquesne
 926  Stella Mavuanga           =  +1.23      181  |   +0.34 1255 |   +0.89  799 |   +7.09  906 |  Xavier
 927  Kate Clarke               =  +1.23      474  |   +0.79  916 |   +0.43 1154 |   +5.75 1023 |  DePaul
 928  Emily Robinson            =  +1.22      418  |   +1.39  592 |   -0.16 1754 |  +10.59  696 |  Arkansas
 929  Destinee Hooks            =  +1.22      366  |   +0.71  974 |   +0.52 1085 |  +10.08  722 |  Texas Tech
 930  AVERY.HURST               =  +1.22      314  |   +1.36  602 |   -0.14 1730 |   -6.75 2065 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Viki Matulevicius         =  +1.22      133  |   +0.68  999 |   +0.54 1065 |   +3.00 1246 |  Towson
 932  Alannah Nerocker          =  +1.22      195  |   -1.39 2688 |   +2.61   95 |   +2.16 1313 |  Bethune-Cookman
 933  Manuella Alves            =  +1.22      169  |   +0.56 1081 |   +0.65  967 |  +31.01  109 |  Illinois
 934  Theresa Biladi            =  +1.21      300  |   +0.88  858 |   +0.33 1262 |   -3.45 1780 |  FDU
 935  Morgan Hawkins            =  +1.21      188  |   +1.19  681 |   +0.02 1581 |  -13.45 2501 |  Northern Ariz.
 936  Regan Williams            =  +1.21      144  |   +0.54 1095 |   +0.66  961 |   +8.12  836 |  Kansas
 937  Malia Ruud                =  +1.21      265  |   +0.03 1524 |   +1.18  600 |   -1.78 1641 |  Washington St.
 938  Jordan Wood               =  +1.21      117  |   +0.65 1030 |   +0.56 1051 |   +9.87  731 |  Duke
 939  Eve Alexander             =  +1.20      160  |   +0.31 1274 |   +0.89  796 |   +2.02 1325 |  FGCU
 940  Jayden McBride            =  +1.20      182  |   +1.05  757 |   +0.16 1450 |   +2.01 1328 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Aniya Hooker              =  +1.20      318  |   +1.70  449 |   -0.50 2102 |   +3.52 1206 |  Santa Clara
 942  Lauryn Swann              =  +1.20      164  |   -0.11 1664 |   +1.31  520 |  +26.11  202 |  Rutgers
 943  Hodaya Kabada             =  +1.19      119  |   +0.62 1046 |   +0.57 1033 |   +4.12 1152 |  CSUN
 944  Molly Rullo               =  +1.19      319  |   +1.01  776 |   +0.19 1415 |   +2.88 1257 |  Drexel
 945  Zyanna Walker             =  +1.19      338  |   -0.06 1615 |   +1.25  558 |  +10.86  680 |  Colorado
 946  Awa Fane                  =  +1.19      150  |   -0.30 1831 |   +1.49  429 |   +9.45  755 |  Stony Brook
 947  Marley Bell               =  +1.19      146  |   +1.24  657 |   -0.06 1656 |   +3.57 1201 |  Bethune-Cookman
 948  Jaliya Davis              =  +1.18      420  |   +1.66  465 |   -0.48 2083 |   +7.27  891 |  Kansas
 949  Adrianna Gonzalez         =  +1.17      361  |   +1.43  567 |   -0.26 1859 |   +2.83 1261 |  Iona
 950  Hannah Kohn               =  +1.17      371  |   +1.59  500 |   -0.42 2036 |  +11.49  658 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Toby Nweke                =  +1.17       95  |   -0.16 1716 |   +1.33  501 |  +12.07  636 |  Princeton
 952  Shariah Gailes            =  +1.16      241  |   +1.45  555 |   -0.29 1881 |   -1.43 1614 |  Canisius
 953  Kyla Bryant               =  +1.16      268  |   +0.72  961 |   +0.44 1145 |   +4.96 1084 |  Ga. Southern
 954  Olivia Johnston           =  +1.16      218  |   -0.09 1639 |   +1.25  560 |   -0.92 1565 |  Lehigh
 955  Yahmani McKayle           =  +1.16      371  |   +0.26 1319 |   +0.90  789 |   +2.14 1314 |  Massachusetts
 956  Kortney Doman             =  +1.16      377  |   +0.18 1391 |   +0.98  734 |   +1.07 1412 |  Southern Utah
 957  Kyiah Prestridge          =  +1.16      260  |   +1.57  508 |   -0.41 2019 |  +12.70  605 |  Arkansas
 958  Laine McGurk              =  +1.15      317  |   -0.07 1623 |   +1.23  574 |   +3.02 1244 |  Drexel
 959  Rhian Stokes              =  +1.15      148  |   -0.65 2155 |   +1.80  300 |   +0.61 1446 |  Saint Joseph's
 960  Ashleigh Battle           =  +1.15      200  |   -0.31 1838 |   +1.46  438 |   -7.42 2107 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Teryn Gardner             =  +1.15      317  |   +2.15  302 |   -1.00 2550 |   +3.94 1168 |  Gonzaga
 962  Casey Harter              =  +1.15      464  |   +2.26  270 |   -1.11 2623 |   +4.22 1145 |  Northwestern
 963  De'Naya Rippey            =  +1.15      272  |   +1.66  464 |   -0.52 2120 |   +7.04  914 |  Duquesne
 964  Caterina Piatti           =  +1.15      322  |   +1.74  430 |   -0.60 2195 |   +8.57  809 |  Virginia
 965  Zara Russell              =  +1.14      189  |   +1.16  686 |   -0.02 1614 |  +12.78  599 |  California
 966  Fanta Kone                =  +1.14      268  |   -0.53 2049 |   +1.67  350 |   +1.44 1372 |  Sam Houston
 967  Angelica Velez            =  +1.14      206  |   +0.71  968 |   +0.43 1159 |  +14.29  534 |  Syracuse
 968  Nevaeh Caffey             =  +1.14      494  |   +1.66  469 |   -0.52 2127 |   +8.56  810 |  Missouri
 969  Kira Reynolds             =  +1.13      192  |   +0.13 1428 |   +1.00  713 |  +14.29  535 |  Colorado
 970  Darrionna Howard          =  +1.13      215  |   +0.83  894 |   +0.31 1284 |   -2.01 1661 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Ivona Djikanovic          =  +1.13      281  |   +0.78  930 |   +0.35 1238 |   +4.83 1096 |  St. Bonaventure
 972  Camila De Pool            =  +1.13      100  |   +0.10 1462 |   +1.03  691 |   +4.30 1139 |  Col. of Charleston
 973  Ally Hollifield           =  +1.13      319  |   +0.10 1467 |   +1.03  689 |   +7.62  865 |  Western Caro.
 974  Ellie McDermid            =  +1.12      414  |   -0.23 1763 |   +1.35  494 |   -1.06 1579 |  Bradley
 975  Jocelyne Grier            =  +1.12      454  |   +0.77  934 |   +0.35 1237 |   +6.10  995 |  Boston College
 976  Kylee Hunt                =  +1.12      321  |   -0.04 1586 |   +1.16  609 |   -2.42 1691 |  ULM
 977  Rebecca Osei-Owusu        =  +1.12      297  |   +0.76  938 |   +0.35 1236 |   -4.75 1903 |  FDU
 978  Taya Ellis                =  +1.12      242  |   -0.28 1804 |   +1.39  463 |  +19.82  354 |  Butler
 979  Tamia Watkins             =  +1.12      312  |   +0.24 1340 |   +0.88  805 |   +3.36 1214 |  Elon
 980  Emma Leon                 =  +1.11      135  |   +1.01  773 |   +0.10 1501 |   +0.07 1486 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Hillary Dawson            =  +1.11      193  |   +0.41 1180 |   +0.70  932 |  +16.53  453 |  Louisiana Tech
 982  Grace Galbavy             =  +1.11      243  |   -1.05 2498 |   +2.16  190 |   +8.08  841 |  Wake Forest
 983  Olivia Leung              =  +1.11      395  |   +0.71  975 |   +0.40 1185 |   +4.87 1093 |  Dayton
 984  Fiona Hastick             =  +1.11      307  |   +0.43 1168 |   +0.67  955 |   +3.30 1219 |  Army West Point
 985  Gabby Robinson            =  +1.11      103  |   +0.31 1273 |   +0.79  866 |   +0.93 1424 |  Cal Poly
 986  Jeriyah Baines            =  +1.10      100  |   +0.64 1032 |   +0.46 1124 |   +0.68 1443 |  East Texas A&M
 987  Gabriella Kelley          =  +1.10      127  |   +0.55 1088 |   +0.55 1057 |   +9.53  751 |  Penn
 988  Opal Bird                 =  +1.10      360  |   +0.53 1108 |   +0.57 1037 |   +5.45 1041 |  Wake Forest
 989  Kaylea Lacey              =  +1.10      316  |   +0.83  888 |   +0.27 1322 |   +2.00 1330 |  Wichita St.
 990  Paulina Hernandez         =  +1.10      242  |   +0.61 1050 |   +0.48 1104 |   -3.16 1751 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Avery Watkins             =  +1.10      133  |   +0.23 1351 |   +0.87  808 |  +19.01  376 |  Pittsburgh
 992  Kaliyah Sain              =  +1.10      328  |   +1.12  709 |   -0.03 1628 |   -5.60 1971 |  Maine
 993  Ramiyah Byrd              =  +1.09      114  |   +0.74  952 |   +0.35 1242 |  +14.62  520 |  Wake Forest
 994  Jocelyn Land              =  +1.08      227  |   +1.21  671 |   -0.13 1720 |   -2.80 1723 |  Montana
 995  McKynnlie Dalan           =  +1.08      184  |   +0.58 1070 |   +0.51 1091 |   +6.33  971 |  Gonzaga
 996  Delilah Soltys            =  +1.08      285  |   -0.18 1734 |   +1.27  555 |   +8.87  792 |  James Madison
 997  Esther Rodellar           =  +1.08      213  |   +0.39 1195 |   +0.69  940 |   +0.69 1441 |  Sam Houston
 998  Bri Robinson              =  +1.08      220  |   +0.08 1479 |   +1.00  718 |   +8.87  791 |  South Dakota
 999  Yasmeen Schmidt           =  +1.08      199  |   +0.81  905 |   +0.26 1327 |   +8.24  830 |  Grand Canyon
1000  Monet Dance               =  +1.07      225  |   +0.33 1267 |   +0.75  891 |   +5.55 1033 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Hadley Thul               =  +1.07      253  |   +1.88  387 |   -0.81 2384 |   -2.30 1685 |  South Dakota St.
1002  Nicole Torresani          =  +1.06      369  |   +0.17 1406 |   +0.90  794 |   +6.87  936 |  VCU
1003  Maren Westin              =  +1.06      126  |   +0.46 1155 |   +0.60 1012 |   +7.76  860 |  Green Bay
1004  Eris Lester               =  +1.06      125  |   +1.12  710 |   -0.06 1658 |  +16.64  451 |  Virginia
1005  Paris Gilmore             =  +1.06      164  |   +0.83  890 |   +0.23 1362 |   +8.27  826 |  Marshall
1006  Malia Lenz                =  +1.06      104  |   +0.87  862 |   +0.19 1413 |  +11.89  641 |  Vermont
1007  Amourie Porter            =  +1.06      312  |   +0.80  910 |   +0.26 1337 |   +9.65  744 |  South Fla.
1008  Ava Andrews               =  +1.06      248  |   +0.68 1006 |   +0.38 1206 |   -0.66 1536 |  Delaware
1009  Adja Kane                 =  +1.06      370  |   +0.74  954 |   +0.32 1269 |   +7.47  876 |  SMU
1010  Adama Badjie Coly         =  +1.05      206  |   +0.75  942 |   +0.30 1287 |   +7.01  917 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Aima Ofunrein             =  +1.05      246  |   +1.37  598 |   -0.32 1923 |   +1.34 1382 |  Brown
1012  Mia Broom                 =  +1.05      420  |   +1.10  728 |   -0.05 1654 |   +4.51 1126 |  Columbia
1013  Angela Carroll            =  +1.04      238  |   +1.14  706 |   -0.09 1693 |   +3.55 1203 |  Arkansas St.
1014  Jessica Petrie            =  +1.04      188  |   +0.34 1256 |   +0.70  933 |  +15.66  481 |  Indiana
1015  Whitney Hart              =  +1.04      232  |   +0.78  928 |   +0.26 1331 |   +8.41  816 |  Southern Miss.
1016  Sammie Wagner             =  +1.04      290  |   +1.75  425 |   -0.71 2296 |   +3.87 1174 |  San Diego
1017  Rose Simpson              =  +1.04      209  |   +0.98  790 |   +0.05 1546 |   +1.32 1387 |  UNC Greensboro
1018  Summer Yancy              =  +1.04      360  |   +0.57 1072 |   +0.46 1123 |   +5.52 1036 |  George Mason
1019  Lyriq Mastin              =  +1.03      217  |   -0.05 1600 |   +1.08  659 |   +3.34 1216 |  Tennessee Tech
1020  Elina Aarnisalo           =  +1.03      264  |   +1.46  547 |   -0.43 2048 |   +5.52 1035 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Alyssa Berry              =  +1.03      189  |   +0.97  800 |   +0.06 1540 |   +4.23 1144 |  Purdue Fort Wayne
1022  Melicia Nelson            =  +1.03      186  |   +0.09 1476 |   +0.94  759 |   +2.52 1289 |  Southern Utah
1023  Jenna Lawrence            =  +1.03       96  |   +0.98  795 |   +0.05 1549 |  +19.17  373 |  Clemson
1024  Destiny Thomas            =  +1.03      253  |   +0.85  875 |   +0.18 1427 |   +5.06 1075 |  Memphis
1025  Mya Moore                 =  +1.03      324  |   +0.75  943 |   +0.28 1312 |   -0.29 1509 |  Creighton
1026  Erin Condron              =  +1.02      275  |   +0.19 1388 |   +0.84  829 |   +2.65 1278 |  UC San Diego
1027  Tierney Madigan           =  +1.02      315  |   +1.68  457 |   -0.66 2249 |   -3.21 1755 |  Milwaukee
1028  Lana McCarthy             =  +1.02      223  |   +0.80  913 |   +0.22 1370 |   +9.92  728 |  Fairfield
1029  CJ Latta                  =  +1.01      215  |   +1.49  540 |   -0.48 2084 |   +4.83 1097 |  Boise St.
1030  Samirah Mamoudou          =  +1.01      215  |   +1.66  468 |   -0.65 2240 |   -4.10 1837 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Helena Danielewicz        =  +1.01      235  |   +0.81  901 |   +0.20 1407 |   +8.07  842 |  Wake Forest
1032  Cori Allen                =  +1.01      233  |   +0.95  811 |   +0.06 1539 |   +5.63 1031 |  Dayton
1033  Mya Kone                  =  +1.01      395  |   -0.80 2291 |   +1.81  296 |   +2.03 1324 |  Middle Tenn.
1034  Yakiya Milton             =  +1.01      118  |   +0.57 1074 |   +0.44 1146 |  +15.15  501 |  Clemson
1035  Julia Dalan               =  +1.00      226  |   +0.19 1384 |   +0.81  852 |  +10.16  718 |  Portland
1036  Lucia France              =  +1.00      173  |   +0.71  967 |   +0.29 1296 |   +6.87  935 |  ETSU
1037  Sara Mangan               =  +1.00      299  |   +1.86  391 |   -0.86 2437 |   +5.51 1037 |  Portland
1038  Talia Maxwell             =  +1.00      260  |   +1.68  460 |   -0.68 2264 |   +0.78 1434 |  Cal St. Fullerton
1039  Abby Tuttle               =  +1.00      288  |   +0.76  940 |   +0.24 1355 |   -8.54 2198 |  UNI
1040  Brynna Pukis              =  +1.00      215  |   -0.33 1867 |   +1.33  502 |  +12.47  615 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Keira Scott               =  +0.99      223  |   -0.20 1748 |   +1.20  592 |  +15.09  502 |  Syracuse
1042  Kylie Ray                 =  +0.99      435  |   +1.16  687 |   -0.17 1758 |   +2.78 1265 |  San Diego
1043  Jade Jones                =  +0.99      301  |   -0.75 2243 |   +1.74  318 |   +6.92  930 |  Cincinnati
1044  Shay Ijiwoye              =  +0.99      484  |   +0.91  839 |   +0.08 1518 |   -5.64 1976 |  Stanford
1045  Nile Muguira Orbe         =  +0.99      157  |   +0.05 1508 |   +0.94  763 |   +1.49 1371 |  Western Mich.
1046  Anala Nelson              =  +0.99      293  |   -0.31 1844 |   +1.30  526 |   +5.37 1046 |  ETSU
1047  Elise Horne               =  +0.98      130  |   +0.84  886 |   +0.15 1459 |   -6.08 2013 |  UTRGV
1048  Rylie Hite                =  +0.98      217  |   +0.95  808 |   +0.03 1563 |   -0.33 1514 |  East Carolina
1049  Dany Diaz                 =  +0.98      215  |   -0.60 2106 |   +1.58  389 |   +9.66  743 |  Siena
1050  Pinja Paananen            =  +0.98      101  |   +0.30 1282 |   +0.68  950 |  +10.65  691 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Amiyah Buchanan           =  +0.98      207  |   +0.97  797 |   +0.01 1589 |   -5.26 1948 |  Southern Ind.
1052  Gianna Smith              =  +0.97      120  |   +1.06  752 |   -0.09 1683 |  +14.59  521 |  Colorado St.
1053  Elisha Dykstra            =  +0.97      159  |   -0.13 1677 |   +1.10  652 |   -0.64 1532 |  Lindenwood
1054  Chikae Desdunes           =  +0.96      195  |   +0.03 1519 |   +0.93  768 |  +18.91  381 |  Rutgers
1055  Marta Fernandez           =  +0.96      239  |   +1.11  717 |   -0.15 1743 |   +6.20  985 |  Cincinnati
1056  Asani Ceaser              =  +0.96      217  |   +0.85  880 |   +0.12 1488 |   +3.16 1230 |  Harvard
1057  Cerina Rolle              =  +0.96      351  |   +1.08  742 |   -0.11 1708 |   -1.60 1630 |  FGCU
1058  Lynn Peters               =  +0.96      122  |   +0.75  944 |   +0.21 1384 |   +1.63 1363 |  Liberty
1059  Avery Sussex              =  +0.96      377  |   +0.37 1229 |   +0.59 1015 |   +0.03 1492 |  UC Davis
1060  Elisabeth Aegisdottir     =  +0.96      211  |   +0.60 1054 |   +0.36 1231 |   -2.41 1689 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Isaline Alexander         =  +0.95      117  |   +0.42 1176 |   +0.53 1069 |  +27.32  175 |  Michigan St.
1062  Olivia Schmitt            =  +0.95       97  |   +0.32 1268 |   +0.63  988 |  +17.92  416 |  Syracuse
1063  Allie Ziebell             =  +0.95      173  |   +1.02  772 |   -0.07 1662 |   +9.59  747 |  UConn
1064  Kate Wernli               =  +0.95      212  |   +0.59 1062 |   +0.36 1232 |   -0.67 1540 |  New Mexico
1065  Maddy Potts               =  +0.95      194  |   -0.07 1620 |   +1.02  702 |   -2.65 1706 |  Saint Joseph's
1066  Allie Daniels             =  +0.95      258  |   +2.03  333 |   -1.08 2610 |  -12.22 2440 |  Wright St.
1067  Dora Kastl                =  +0.95      224  |   +1.19  676 |   -0.24 1835 |   +6.44  965 |  Yale
1068  Kirston Verhulst          =  +0.95      347  |   +0.41 1185 |   +0.54 1064 |   +1.28 1391 |  Middle Tenn.
1069  Amelia Pfeiffer           =  +0.95      151  |   +0.39 1193 |   +0.55 1055 |   +6.25  980 |  Tennessee Tech
1070  Jazmyne Jackson           =  +0.95      348  |   +1.73  436 |   -0.78 2358 |   -0.64 1533 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Jaelynn Housey            =  +0.94      306  |   +0.12 1442 |   +0.83  841 |   -1.74 1639 |  Fla. Atlantic
1072  Emma Haan                 =  +0.94      340  |   +1.95  354 |   -1.01 2555 |   +2.94 1251 |  Vermont
1073  Asha Nightingale          =  +0.94      169  |   +0.15 1417 |   +0.79  870 |   +7.18  898 |  Davidson
1074  Kennedy Holman            =  +0.94      147  |   -0.78 2266 |   +1.72  326 |  +12.60  607 |  Oregon
1075  Channah Gannon            =  +0.94      177  |   -0.15 1697 |   +1.08  658 |   -5.41 1958 |  Southern Ind.
1076  Hannah Linthacum          =  +0.94      228  |   +0.79  918 |   +0.15 1457 |   +7.05  911 |  Missouri St.
1077  Ashley Redd               =  +0.94      208  |   -0.51 2030 |   +1.44  441 |   +1.61 1365 |  Binghamton
1078  Rieyan DeSouze            =  +0.94      217  |   +0.24 1334 |   +0.69  938 |   +8.34  819 |  Texas A&M
1079  Nia Scott                 =  +0.93      308  |   +0.29 1293 |   +0.65  972 |   +8.70  801 |  Bryant
1080  Martina Boba              =  +0.93      252  |   +0.22 1357 |   +0.71  924 |   +8.99  782 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Kate Amelotte             =  +0.93      173  |   -0.17 1724 |   +1.10  649 |   +0.35 1472 |  Creighton
1082  Alexis Cortez             =  +0.93      367  |   +0.90  840 |   +0.03 1568 |   +2.11 1316 |  Air Force
1083  Savanna Creal             =  +0.93      261  |   +0.96  803 |   -0.03 1629 |   +3.85 1175 |  Vermont
1084  Landon Forbes             =  +0.93      197  |   +0.78  924 |   +0.14 1462 |   +7.62  867 |  Missouri St.
1085  Kadidia Toure             =  +0.93      133  |   +1.28  638 |   -0.35 1946 |  +21.08  314 |  Wisconsin
1086  Piper Engelby             =  +0.93      330  |   -0.35 1889 |   +1.28  545 |   +6.26  978 |  NJIT
1087  Tessa Grady               =  +0.92      308  |   +1.27  641 |   -0.35 1947 |   +1.87 1337 |  Coastal Carolina
1088  Kennedy Harris            =  +0.92      252  |   +0.42 1178 |   +0.51 1090 |  +13.92  554 |  West Virginia
1089  Anne Bair                 =  +0.92      308  |   +0.83  892 |   +0.09 1515 |   +3.51 1207 |  George Washington
1090  Vanessa Harris            =  +0.91      373  |   +0.63 1041 |   +0.29 1303 |   +9.72  741 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jessica Ajayi             =  +0.91      135  |   +0.83  889 |   +0.08 1522 |   +7.99  849 |  San Diego
1092  Jasmyn Lott               =  +0.91      341  |   +1.20  673 |   -0.29 1887 |   -1.46 1619 |  UNLV
1093  Krista Lukasevica         =  +0.91      183  |   -0.32 1848 |   +1.23  571 |   +3.36 1213 |  UTEP
1094  Sylvie Jackson            =  +0.91      113  |   -0.02 1578 |   +0.93  770 |   +8.39  817 |  Davidson
1095  Maliyah Meeks             =  +0.91      163  |   +0.79  917 |   +0.11 1489 |   -2.83 1726 |  Troy
1096  Katie Donovan             =  +0.91      276  |   +0.18 1392 |   +0.73  917 |   +1.37 1376 |  Davidson
1097  Kiera Pemberton           =  +0.90      303  |   +0.78  929 |   +0.13 1479 |   +4.74 1105 |  San Diego
1098  Jayda McNabb              =  +0.90      391  |   +0.53 1107 |   +0.37 1218 |   +2.06 1320 |  Air Force
1099  Caroline Mullins          =  +0.90      264  |   +1.35  607 |   -0.45 2057 |   +2.71 1271 |  Coastal Carolina
1100  Carmen Morales Romero     =  +0.90      219  |   +1.31  623 |   -0.42 2029 |   +9.92  729 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Macy Spencer              =  +0.89      397  |   -0.29 1809 |   +1.18  599 |   +6.05 1000 |  VCU
1102  Evie Bruce                =  +0.89      150  |   +0.76  939 |   +0.13 1476 |  +10.85  681 |  Chattanooga
1103  Princess Okafor Nweze     =  +0.89      142  |   +0.60 1055 |   +0.29 1298 |   +0.80 1432 |  CSUN
1104  Jyah LoVett               =  +0.89      265  |   +0.36 1238 |   +0.53 1077 |   +1.69 1361 |  Toledo
1105  Heloisa Carrera           =  +0.89      291  |   +0.15 1420 |   +0.74  903 |  +19.00  377 |  Arizona St.
1106  Madison Naro              =  +0.89      294  |   +0.26 1323 |   +0.63  991 |   +6.56  955 |  UC Santa Barbara
1107  Neenah George             =  +0.88      281  |   +1.47  545 |   -0.59 2183 |   -4.10 1838 |  Northern Colo.
1108  Jaelynn Scott             =  +0.87      103  |   +0.18 1395 |   +0.69  939 |  +20.21  345 |  Tulsa
1109  Miyah Verse               =  +0.87      345  |   +0.29 1289 |   +0.58 1030 |   +6.14  991 |  Texas A&M
1110  E'Marriha Johnson         =  +0.87      180  |   +1.72  439 |   -0.85 2436 |  +12.88  595 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Caia Rose                 =  +0.86      214  |   -0.02 1582 |   +0.89  797 |  +18.81  388 |  Wisconsin
1112  Amirah Anderson           =  +0.86      370  |   +1.66  466 |   -0.80 2376 |  +22.06  281 |  Alabama
1113  Tish Blackwood            =  +0.86      206  |   -0.10 1647 |   +0.95  751 |   +8.07  844 |  Austin Peay
1114  Filippa Tilliander        =  +0.86      151  |   -0.88 2341 |   +1.73  321 |  +10.47  701 |  Oregon
1115  Tatum Woodson             =  +0.85      234  |   -0.16 1708 |   +1.01  705 |   -7.46 2109 |  Belmont
1116  Sophia Askew-Goncalves    =  +0.85      115  |   +0.73  958 |   +0.12 1483 |  -11.00 2360 |  Grambling
1117  Ava Card                  =  +0.85      236  |   +0.61 1049 |   +0.24 1352 |   +9.46  754 |  Chattanooga
1118  Tamya Smith               =  +0.85      238  |   +1.79  415 |   -0.94 2501 |   +3.84 1177 |  Memphis
1119  Ines Bettencourt          =  +0.85      332  |   -0.11 1663 |   +0.96  743 |   +3.03 1240 |  Gonzaga
1120  Mackenzie Chatfield       =  +0.85      456  |   +0.71  971 |   +0.14 1463 |   -3.14 1748 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Raven Preston             =  +0.85      196  |   +0.92  832 |   -0.07 1665 |   -0.17 1503 |  App State
1122  Gia Vukona                =  +0.84      121  |   -0.00 1559 |   +0.85  823 |   +3.13 1232 |  Idaho St.
1123  Ava Leroux                =  +0.84      213  |   +1.15  699 |   -0.31 1896 |   +1.51 1368 |  Robert Morris
1124  Cail Jahnke               =  +0.84      109  |   -0.15 1699 |   +0.99  725 |  +18.33  405 |  Colorado
1125  Ajong Lual                =  +0.84      100  |   -0.00 1565 |   +0.84  825 |   +9.32  762 |  Sacramento St.
1126  Anaiah Jenkins            =  +0.83      140  |   +0.26 1316 |   +0.57 1036 |   -0.85 1558 |  Radford
1127  Angela Williams           =  +0.83      248  |   +0.70  978 |   +0.12 1482 |   +4.79 1100 |  UMBC
1128  Olivia Olson              =  +0.83      365  |   +0.28 1297 |   +0.54 1063 |   +5.18 1060 |  Marshall
1129  Gina Nikola Pirjak        =  +0.82      274  |   -0.49 2009 |   +1.31  518 |  +14.88  508 |  Tulsa
1130  Reese Zemitis             =  +0.82      319  |   +1.22  667 |   -0.40 2004 |   -0.23 1505 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Emmah McAmis              =  +0.81      300  |   +1.26  645 |   -0.45 2061 |   +4.26 1141 |  ETSU
1132  Zoe Shaw                  =  +0.81      120  |   +0.55 1089 |   +0.26 1329 |  +13.24  587 |  UC Santa Barbara
1133  Millie Pearson            =  +0.81      123  |   +0.70  987 |   +0.11 1493 |   -7.47 2110 |  Morehead St.
1134  Makena Christian          =  +0.81      179  |   +0.79  915 |   +0.01 1585 |  +23.87  240 |  Minnesota
1135  Kaemyn Bekemeier          =  +0.80      353  |   -0.62 2127 |   +1.42  451 |   +5.11 1066 |  Missouri St.
1136  Deborah Davenport         =  +0.80      152  |   -1.04 2490 |   +1.84  290 |  +18.39  402 |  Arizona St.
1137  Lexi Carlsen              =  +0.80      284  |   +1.19  679 |   -0.39 1995 |   -0.43 1522 |  Drake
1138  Gerda Raulusaityte        =  +0.80      273  |   +0.38 1206 |   +0.42 1169 |   +5.11 1065 |  Arizona
1139  Sharnecce Currie-Jelks    =  +0.80      390  |   +1.63  487 |   -0.83 2407 |  +10.16  716 |  Murray St.
1140  Kendall Perry             =  +0.80      119  |   -0.11 1662 |   +0.91  785 |  +12.10  634 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Aniyah Ruddock            =  +0.80      255  |   +1.04  758 |   -0.25 1839 |   +2.67 1276 |  Arkansas St.
1142  Gabby Casey               =  +0.80      339  |   +1.05  755 |   -0.26 1849 |   -2.15 1669 |  Saint Joseph's
1143  Crislyn Rose              =  +0.79      426  |   +1.62  488 |   -0.83 2409 |   +0.92 1425 |  Arkansas St.
1144  Gabbie Grooms             =  +0.79      303  |   +0.07 1489 |   +0.72  920 |   +8.63  806 |  Chattanooga
1145  Reagan Jackson            =  +0.79      237  |   -0.13 1681 |   +0.92  779 |   +5.15 1063 |  Cincinnati
1146  Mia Mancini               =  +0.79      337  |   +0.28 1296 |   +0.50 1093 |   +8.07  843 |  Bryant
1147  Evyn Carrier              =  +0.78      184  |   +1.43  568 |   -0.65 2244 |   +9.82  734 |  UIC
1148  Soma Okolo                =  +0.78      113  |   +0.80  914 |   -0.01 1608 |  +19.74  357 |  Miami (FL)
1149  KaMyra Barber             =  +0.78      223  |   +0.20 1375 |   +0.58 1027 |   +5.00 1079 |  North Texas
1150  Abigail Casper            =  +0.77      184  |   +0.36 1241 |   +0.42 1165 |   -0.89 1563 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Carmen Richardson         =  +0.77      263  |   -1.29 2640 |   +2.07  221 |   +4.75 1104 |  ETSU
1152  Ashleigh Connor           =  +0.77      352  |   +0.48 1138 |   +0.29 1301 |  +10.45  704 |  Iowa St.
1153  Larissa Hubbard           =  +0.77      136  |   -1.27 2627 |   +2.04  232 |   +5.33 1051 |  Lamar University
1154  Believe Tshibangu         =  +0.76      207  |   +0.28 1295 |   +0.47 1113 |   -6.15 2018 |  Eastern Mich.
1155  Stella Sakalas            =  +0.76      116  |   +1.00  782 |   -0.24 1831 |  +18.88  383 |  BYU
1156  KK Brodie                 =  +0.75      246  |   -0.06 1608 |   +0.81  856 |   -7.53 2117 |  Belmont
1157  Amanda Muse               =  +0.75      119  |   +0.52 1114 |   +0.23 1360 |  +17.24  436 |  UCLA
1158  Talayah Walker            =  +0.75      391  |   +1.51  533 |   -0.76 2337 |   +0.92 1426 |  Georgia Tech
1159  Krystal Arnason           =  +0.75      238  |   -0.22 1758 |   +0.97  738 |   +2.06 1321 |  Idaho St.
1160  Trinity Rowe              =  +0.75      331  |   +1.46  550 |   -0.71 2287 |   -0.37 1515 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jing Xuan Zheng           =  +0.75      375  |   -0.40 1943 |   +1.15  617 |   -8.28 2184 |  Tennessee St.
1162  Francie Morris            =  +0.75      262  |   +0.38 1212 |   +0.37 1221 |   -7.67 2127 |  Samford
1163  Seleh Harmon              =  +0.75      307  |   +1.18  685 |   -0.43 2044 |   +4.98 1082 |  Pepperdine
1164  Mia Kalich                =  +0.74      261  |   +0.32 1272 |   +0.43 1156 |   -1.95 1654 |  Youngstown St.
1165  Ari Woodard               =  +0.74      290  |   +0.88  859 |   -0.14 1731 |   +2.29 1305 |  Seton Hall
1166  Aurora Almón              =  +0.74      115  |   -0.31 1842 |   +1.06  673 |  +13.97  551 |  Florida
1167  Janae Kent                =  +0.74      313  |   +0.77  933 |   -0.03 1632 |   +5.06 1074 |  Texas A&M
1168  Macey Fegan               =  +0.74      333  |   +1.09  733 |   -0.35 1950 |   -6.14 2017 |  Akron
1169  Olivia Klanac             =  +0.73      318  |   +2.70  185 |   -1.96 3013 |   +1.51 1369 |  Coastal Carolina
1170  Nila Giraud               =  +0.73      135  |   +0.33 1265 |   +0.41 1180 |   +8.29  825 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Bella Pucci               =  +0.72      424  |   +0.19 1381 |   +0.53 1073 |   -0.93 1566 |  Binghamton
1172  Sofia Alonso              =  +0.72      383  |   +2.49  225 |   -1.77 2944 |   +5.94 1009 |  California Baptist
1173  Jasmine Timmerson         =  +0.72      166  |   -0.36 1898 |   +1.08  663 |   +5.78 1018 |  Davidson
1174  Gabriela Escorial Ferrero =  +0.72      162  |   +0.37 1222 |   +0.35 1243 |   +5.65 1029 |  Seattle U
1175  Emmie Streams-Stevens     =  +0.71      228  |   +0.61 1051 |   +0.10 1499 |   -6.63 2054 |  Maine
1176  Jovi Lefotu               =  +0.71      232  |   -0.56 2074 |   +1.27  552 |   -4.19 1843 |  Hawaii
1177  Jania Akins               =  +0.71      112  |   +0.27 1310 |   +0.44 1138 |   -4.93 1918 |  Canisius
1178  Marta Guilera             =  +0.71      228  |   -0.42 1951 |   +1.12  630 |   -1.39 1610 |  Winthrop
1179  Samara Morrow             =  +0.71      161  |   +1.33  615 |   -0.63 2224 |  +13.14  590 |  Abilene Christian
1180  Erica Carr                =  +0.70      248  |   +0.44 1166 |   +0.27 1325 |  -10.45 2326 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jayla McClinton           =  +0.70      225  |   +1.41  575 |   -0.71 2294 |   -1.24 1600 |  SIUE
1182  Eleonora Villa            =  +0.70      355  |   -0.12 1674 |   +0.83  842 |   -3.53 1791 |  Washington St.
1183  Layla Hays                =  +0.70      107  |   -0.39 1929 |   +1.09  656 |  +22.47  272 |  Iowa
1184  Aolani Woldai             =  +0.70      267  |   -0.86 2330 |   +1.56  396 |   +3.56 1202 |  UTEP
1185  J'Adore Young             =  +0.70      376  |   +1.02  770 |   -0.32 1924 |   -4.53 1882 |  Providence
1186  Samantha Serrano          =  +0.69      214  |   -0.23 1764 |   +0.92  778 |   -0.80 1553 |  East Texas A&M
1187  Hilary Behrens            =  +0.69      110  |   +1.65  473 |   -0.96 2516 |   +0.06 1488 |  South Dakota St.
1188  Mia Bergstrom             =  +0.69      383  |   +0.66 1020 |   +0.03 1566 |   +3.03 1242 |  Saint Louis
1189  Kennedy Umeh              =  +0.68      144  |   -0.13 1685 |   +0.81  850 |   -5.62 1974 |  Stanford
1190  Cherie Spencer            =  +0.68      285  |   -0.05 1605 |   +0.74  906 |   +4.64 1114 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Helen Holley              =  +0.68      191  |   +0.41 1182 |   +0.27 1317 |   -3.94 1822 |  Ball St.
1192  Amit Arieli               =  +0.68      201  |   +0.95  813 |   -0.27 1863 |   -7.97 2159 |  Campbell
1193  Jordyn DeVaughn           =  +0.68      302  |   +0.68 1004 |   -0.00 1601 |   +2.80 1263 |  Air Force
1194  Anna Foley                =  +0.67      222  |   +0.25 1326 |   +0.42 1166 |   +1.09 1410 |  Villanova
1195  Madisyn Jordan            =  +0.67      165  |   -0.08 1626 |   +0.74  895 |   +7.29  890 |  Wake Forest
1196  Tristan Rickenbacker      =  +0.66      159  |   +0.48 1141 |   +0.18 1422 |   -1.15 1586 |  East Carolina
1197  Zachara Perkins           =  +0.66      429  |   +0.87  864 |   -0.21 1799 |  +16.67  450 |  Rutgers
1198  Lev Feiman                =  +0.66      237  |   -0.25 1775 |   +0.91  786 |   +5.30 1052 |  UC San Diego
1199  Brianna Mead              =  +0.66      277  |   +1.08  741 |   -0.42 2033 |   -3.29 1757 |  North Florida
1200  Laia Crespin Pastor       =  +0.66      330  |   +0.89  844 |   -0.24 1830 |   +5.09 1068 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Emmy Stout                =  +0.65      258  |   -0.30 1834 |   +0.96  748 |   -3.38 1769 |  Liberty
1202  Kejia Ran                 =  +0.65      220  |   +0.54 1102 |   +0.11 1491 |   +5.34 1050 |  Xavier
1203  Antonicia Moultrie        =  +0.65      195  |   +0.24 1335 |   +0.40 1181 |   -1.37 1606 |  Ohio
1204  Torin Rogers              =  +0.65      273  |   -0.34 1870 |   +0.98  728 |   -2.32 1686 |  App State
1205  Vivian Onugha             =  +0.64      223  |   +0.08 1488 |   +0.57 1038 |   -2.56 1701 |  Fla. Atlantic
1206  Meredith Tippner          =  +0.64      338  |   -0.52 2047 |   +1.17  604 |   +7.01  918 |  High Point
1207  Shamira Morton            =  +0.64      175  |   +0.94  814 |   -0.30 1894 |   +2.63 1281 |  Seton Hall
1208  Angelina Hodgens          =  +0.64      110  |   -0.32 1856 |   +0.96  742 |   -6.74 2064 |  Sacred Heart
1209  Lizzy Gruber              =  +0.64      297  |   +1.00  788 |   -0.36 1958 |   -4.05 1830 |  Maine
1210  Jocelyn Schiller          =  +0.64      286  |   +0.95  807 |   -0.32 1910 |   -0.30 1510 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Angelina Nice             =  +0.63      306  |   -1.20 2581 |   +1.83  292 |   -3.99 1825 |  Radford
1212  Samira Khalil             =  +0.63      122  |   +1.93  370 |   -1.30 2756 |   +3.28 1222 |  Elon
1213  Olivia Kulyk              =  +0.63      239  |   -0.36 1906 |   +0.99  723 |   +4.91 1089 |  Fordham
1214  Sarah Miller              =  +0.63      209  |   -0.44 1974 |   +1.07  667 |   +3.74 1189 |  UC Irvine
1215  Shy Hawkins               =  +0.63      112  |   -0.77 2251 |   +1.39  464 |  +17.13  439 |  Syracuse
1216  Lia Anderson              =  +0.63      143  |   +0.31 1276 |   +0.31 1276 |   +5.47 1039 |  Ga. Southern
1217  Vivien Nejašmić           =  +0.62      264  |   -0.72 2219 |   +1.35  495 |   -2.76 1718 |  La Salle
1218  TeSani Green              =  +0.62      116  |   +0.60 1056 |   +0.02 1574 |   +0.93 1423 |  Lamar University
1219  Ilse de Vries             =  +0.62      178  |   +0.36 1235 |   +0.26 1336 |   -3.33 1761 |  Stanford
1220  Maria Konstantinidou      =  +0.62      107  |   +0.13 1434 |   +0.49 1100 |   +4.31 1138 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Kimmie Hicks              =  +0.62      162  |   +0.47 1148 |   +0.15 1460 |  +10.45  703 |  UNCW
1222  Kayl Petersen             =  +0.62      326  |   +0.81  903 |   -0.20 1787 |   +2.95 1249 |  Marquette
1223  Ava Sawi                  =  +0.61      194  |   -0.27 1799 |   +0.89  798 |  +10.44  705 |  Furman
1224  PATIENCE JOHN             =  +0.61      122  |   +0.20 1373 |   +0.41 1178 |  -12.07 2434 |  UMES
1225  Giana Hoddinott           =  +0.61      178  |   -0.02 1574 |   +0.63  986 |   +1.41 1375 |  Rider
1226  Kearra Jones              =  +0.61      219  |   +0.01 1549 |   +0.60 1006 |   -0.32 1513 |  Howard
1227  Lilli Barnes              =  +0.61      326  |   +1.10  730 |   -0.49 2095 |   -3.67 1799 |  Ball St.
1228  Sumayah Sugapong          =  +0.61      374  |   +0.77  932 |   -0.16 1752 |   +6.24  981 |  Arizona
1229  Kyra Anderson             =  +0.61      253  |   +0.54 1104 |   +0.07 1530 |  +18.86  384 |  Texas St.
1230  Jada Hunter               =  +0.61      266  |   -0.91 2366 |   +1.52  414 |  +11.87  642 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Rubi Gray                 =  +0.61      264  |   -0.98 2435 |   +1.59  382 |  +13.49  571 |  Fresno St.
1232  Elizabeth Gentry          =  +0.60      285  |   -1.35 2670 |   +1.96  256 |   +1.43 1373 |  Utah Valley
1233  Jaeda Murphy              =  +0.60      319  |   -0.07 1619 |   +0.67  958 |   -3.42 1773 |  Milwaukee
1234  Stella Szabo              =  +0.60      266  |   +1.73  435 |   -1.13 2638 |   -4.42 1869 |  Pacific
1235  Mahli Abdouch             =  +0.59      261  |   +0.73  957 |   -0.14 1732 |   -3.07 1743 |  South Dakota St.
1236  Kameryn Dorsey            =  +0.59      253  |   -0.20 1742 |   +0.78  871 |   +0.60 1447 |  Binghamton
1237  Cambree Blackham          =  +0.59      325  |   -0.60 2114 |   +1.19  594 |   -0.15 1501 |  Utah Valley
1238  Madison Howard            =  +0.58      210  |   +1.39  593 |   -0.80 2383 |   +8.42  814 |  Syracuse
1239  Ramiah Augurson           =  +0.58      237  |   -0.91 2365 |   +1.49  426 |   +8.65  804 |  Southern Miss.
1240  Abby Krzewinski           =  +0.58      146  |   -0.44 1971 |   +1.02  703 |   +0.68 1442 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Charlotte Tuhy            =  +0.58      134  |   +0.47 1149 |   +0.10 1496 |   -3.12 1747 |  Stanford
1242  Milana Nenadic            =  +0.57      108  |   +1.08  739 |   -0.51 2109 |   +0.72 1438 |  Seattle U
1243  Kaitlin Cassidy           =  +0.57      190  |   +0.30 1284 |   +0.27 1315 |   -2.30 1684 |  SIUE
1244  Claudia Acin              =  +0.57      148  |   +1.86  388 |   -1.29 2747 |   -2.70 1714 |  Liberty
1245  Nuria Mucongo             =  +0.57      131  |   -0.18 1735 |   +0.76  886 |   -4.95 1921 |  ULM
1246  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.08  740 |   -0.51 2111 |   +6.00 1004 |  George Mason
1247  Hanna Medina Kajevic      =  +0.57      201  |   -1.76 2895 |   +2.33  136 |   +3.37 1212 |  Cleveland St.
1248  Avory DeCoite             =  +0.57      122  |   +0.13 1430 |   +0.44 1143 |   -0.83 1555 |  Montana
1249  Ni'Kiah Chesterfield      =  +0.57      232  |   +1.05  754 |   -0.49 2092 |   +6.38  969 |  Marshall
1250  Olivia O'Meally           =  +0.57      123  |   -0.67 2178 |   +1.24  565 |   +6.49  961 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Marta Forsline            =  +0.57      334  |   +0.44 1167 |   +0.13 1477 |   -1.16 1587 |  UC Davis
1252  Denza Allen               =  +0.57      260  |   +0.81  907 |   -0.25 1837 |   -7.01 2081 |  Valparaiso
1253  Kennedy Langham           =  +0.56      191  |   -0.74 2236 |   +1.31  523 |   +1.26 1393 |  Southern Miss.
1254  Gracyn Lovette            =  +0.56      343  |   +0.38 1216 |   +0.18 1424 |   -4.62 1893 |  Lehigh
1255  Princess Moody            =  +0.56      380  |   -1.65 2831 |   +2.20  174 |   -4.35 1860 |  Providence
1256  KLEIGHONNA.GRABLE         =  +0.55      120  |   -1.05 2497 |   +1.60  376 |   -6.51 2045 |  South Carolina St.
1257  Grace Booth               =  +0.55      301  |   +0.89  849 |   -0.34 1933 |   +2.05 1322 |  USC Upstate
1258  Reagan Wilson             =  +0.55      171  |   +0.71  970 |   -0.16 1747 |   +2.76 1268 |  Toledo
1259  Indiah Hutchinson         =  +0.55      107  |   +0.55 1083 |   -0.01 1605 |   -0.71 1543 |  Howard
1260  Alli Zajac                =  +0.55      186  |   +1.55  513 |   -1.01 2553 |   -7.09 2086 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Terrayah McCoy            =  +0.54      249  |   +1.27  639 |   -0.73 2314 |   -3.81 1811 |  East Texas A&M
1262  Shakara McCline           =  +0.54      235  |   -0.35 1893 |   +0.90  793 |   +7.42  880 |  Southern Ill.
1263  Naylee Cortes             =  +0.54      173  |   +0.05 1505 |   +0.49 1101 |   +8.89  788 |  UNCW
1264  Winner Bartholomew        =  +0.54      264  |   +0.37 1223 |   +0.17 1435 |   +4.97 1083 |  Georgetown
1265  Kamari Sims               =  +0.54      263  |   +1.02  765 |   -0.48 2090 |   +3.63 1196 |  George Washington
1266  Savannah Stricker         =  +0.54      138  |   -0.04 1598 |   +0.58 1024 |   -1.45 1617 |  New Mexico
1267  Sophie Sene               =  +0.54      177  |   -0.01 1573 |   +0.55 1061 |  +11.69  650 |  Colorado St.
1268  Danika Galea              =  +0.54      106  |   +0.09 1473 |   +0.44 1137 |   -3.15 1749 |  Utah St.
1269  Chauncey Andersen         =  +0.53      195  |   -0.35 1885 |   +0.88  801 |   +7.48  875 |  UC Santa Barbara
1270  Morgan Maldonado          =  +0.53      287  |   +0.85  872 |   -0.32 1919 |   +4.89 1091 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Belle Ratliff             =  +0.53      228  |   +0.09 1470 |   +0.44 1148 |   -4.37 1863 |  North Florida
1272  Luisa Vydrova             =  +0.53      300  |   -0.37 1920 |   +0.90  788 |   +4.61 1116 |  Yale
1273  Cyriah Griffin            =  +0.53      236  |   -0.65 2152 |   +1.18  602 |   +6.25  979 |  VCU
1274  Veronaye Charlton         =  +0.53      253  |   -0.04 1588 |   +0.56 1045 |   +2.61 1282 |  Austin Peay
1275  Ava Raymond               =  +0.53      236  |   +0.28 1298 |   +0.24 1350 |   +1.85 1340 |  UT Arlington
1276  Pien Steenbergen          =  +0.52      193  |   -0.39 1939 |   +0.91  782 |   +5.49 1038 |  Texas A&M
1277  Natalie Ramsey            =  +0.52      124  |   +0.10 1461 |   +0.42 1161 |   +5.88 1010 |  South Dakota
1278  Ayala Oren                =  +0.52      435  |   +0.17 1405 |   +0.35 1241 |   +4.80 1098 |  Duquesne
1279  Ava Persichetti           =  +0.51      351  |   +1.33  616 |   -0.81 2391 |  +10.60  695 |  Richmond
1280  Brittany Harshaw          =  +0.51      385  |   +0.98  791 |   -0.47 2070 |   +7.69  863 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Vera Söderblom            =  +0.51      193  |   +0.10 1453 |   +0.40 1186 |   +2.20 1310 |  USC Upstate
1282  Chloe Emanga              =  +0.51      106  |   -1.02 2472 |   +1.53  409 |  +10.78  684 |  FIU
1283  Layla-J Cameron           =  +0.51      124  |   +0.35 1252 |   +0.16 1448 |   -4.10 1839 |  Central Ark.
1284  Grace Hintz               =  +0.50      258  |   +1.38  595 |   -0.88 2453 |   +0.17 1483 |  Weber St.
1285  Sanaa Tripp               =  +0.50      168  |   -0.96 2412 |   +1.47  435 |  +13.85  558 |  St. John's (NY)
1286  Grace Mbugua              =  +0.50      143  |   +0.23 1345 |   +0.27 1323 |  +23.57  245 |  Louisville
1287  Gabby Mundy               =  +0.49      180  |   +0.48 1142 |   +0.02 1583 |   -0.67 1538 |  Wofford
1288  Addisen Mastriano         =  +0.49       97  |   +0.20 1372 |   +0.29 1300 |   -2.75 1716 |  Detroit Mercy
1289  Greta Ramon               =  +0.49      167  |   -0.36 1897 |   +0.84  826 |   -2.91 1736 |  North Ala.
1290  Amina Gray                =  +0.49      406  |   -0.20 1745 |   +0.68  944 |   +0.62 1445 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Brilee Price              =  +0.48      198  |   -0.37 1918 |   +0.86  818 |   +4.99 1080 |  Austin Peay
1292  Naomy Zonzon-Huyghe       =  +0.48      192  |   -1.06 2505 |   +1.55  401 |   +5.17 1061 |  UC Santa Barbara
1293  Jacklynn Hosier           =  +0.48      327  |   +1.28  635 |   -0.80 2374 |   +2.69 1273 |  Vermont
1294  Anjanae Richardson        =  +0.48      316  |   +0.98  793 |   -0.50 2104 |   +2.93 1253 |  Memphis
1295  Salma Khedr               =  +0.48      293  |   -0.77 2248 |   +1.24  564 |   +7.45  879 |  UIC
1296  Maeva GAUFFRENET          =  +0.48      174  |   +0.26 1321 |   +0.22 1376 |   +1.81 1347 |  Idaho St.
1297  Bailey Flavell            =  +0.47      333  |   +0.73  959 |   -0.26 1853 |   -5.13 1933 |  Hawaii
1298  Keiara Gregory            =  +0.47      112  |   -0.67 2176 |   +1.14  620 |   +3.78 1185 |  Bethune-Cookman
1299  Caitlin Frost             =  +0.46      217  |   +0.26 1324 |   +0.20 1394 |   +5.28 1055 |  Stony Brook
1300  Jordin Richardson         =  +0.46      151  |   -0.33 1857 |   +0.79  869 |   -4.50 1878 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Molly Ladwig              =  +0.46      229  |   -0.52 2046 |   +0.98  727 |   +9.42  757 |  Arizona
1302  Raina McGowens            =  +0.46      318  |   -0.00 1566 |   +0.47 1119 |   +8.88  790 |  Furman
1303  Tyonna Bailey             =  +0.46      433  |   +0.54 1098 |   -0.08 1676 |   +3.05 1236 |  Saint Louis
1304  Tahira Muhammad           =  +0.45      183  |   +0.55 1090 |   -0.10 1695 |   +0.79 1433 |  Dartmouth
1305  Cate MacDonald            =  +0.45      334  |   +0.83  891 |   -0.38 1983 |   -1.78 1642 |  Dartmouth
1306  Aicha Bah                 =  +0.45      280  |   +0.35 1244 |   +0.10 1506 |   -3.45 1777 |  Washington St.
1307  Khloe Ford                =  +0.45      343  |   +1.48  543 |   -1.03 2571 |   +6.97  923 |  Missouri
1308  Breauna Ware              =  +0.45      360  |   +0.29 1290 |   +0.15 1454 |   +3.84 1176 |  Wake Forest
1309  Ada Toribio               =  +0.45      381  |   +0.43 1169 |   +0.02 1577 |   +6.58  952 |  VCU
1310  Tristen Taylor            =  +0.44      288  |   +0.47 1152 |   -0.02 1622 |   +2.95 1250 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jayci Rath                =  +0.44      196  |   -0.24 1773 |   +0.68  943 |   +3.29 1220 |  St. Thomas (MN)
1312  Brooke Fatupaito          =  +0.44       96  |   -0.71 2214 |   +1.16  608 |   -0.24 1507 |  Montana St.
1313  Ofir Parpara              =  +0.44      121  |   +0.20 1377 |   +0.25 1346 |   -2.25 1678 |  Akron
1314  Kayla Greyvensteyn        =  +0.44       97  |   +0.96  805 |   -0.52 2126 |   -4.15 1841 |  American
1315  Amiyah Reynolds           =  +0.43      168  |   +0.22 1363 |   +0.22 1373 |   -1.04 1576 |  UT Arlington
1316  Savannah Scott            =  +0.43      138  |   +0.60 1057 |   -0.16 1755 |   +7.85  855 |  Auburn
1317  Hailee Swain              =  +0.43      396  |   +0.24 1336 |   +0.19 1412 |   -3.60 1794 |  Stanford
1318  Emilie Bessell            =  +0.43      271  |   +0.18 1394 |   +0.25 1341 |   +4.58 1120 |  Davidson
1319  Isabella Wesley           =  +0.43      266  |   +0.56 1079 |   -0.14 1724 |   -0.90 1564 |  Brown
1320  Chaney Spencer            =  +0.43      204  |   +0.26 1315 |   +0.16 1445 |  +10.21  714 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Brooke Suttle             =  +0.43      340  |   +1.00  786 |   -0.57 2171 |   +4.95 1086 |  Penn
1322  Mallory Miller            =  +0.43      131  |   +0.71  972 |   -0.28 1877 |  +17.06  441 |  Florida
1323  Karissa Antoine           =  +0.42      240  |   +0.19 1382 |   +0.23 1359 |   +5.16 1062 |  Siena
1324  Mauriana Hashemian-Orr    =  +0.42      107  |   -0.35 1884 |   +0.77  877 |   +8.81  796 |  UC Santa Barbara
1325  Aubrey Hishaw             =  +0.42      218  |   -0.80 2285 |   +1.22  578 |   -7.06 2084 |  Oral Roberts
1326  Amya Moody                =  +0.42       99  |   +0.28 1299 |   +0.14 1466 |   -1.64 1634 |  CSUN
1327  Dominique Nesland         =  +0.42      257  |   +1.65  474 |   -1.23 2709 |   -5.14 1934 |  Montana
1328  Sophia Loden              =  +0.42      264  |   +0.81  902 |   -0.40 2002 |   -7.12 2088 |  Southern Ind.
1329  Tannika Leger-Walker      =  +0.42      112  |   +0.09 1475 |   +0.33 1260 |  -11.15 2377 |  Omaha
1330  Mary Carden               =  +0.41      112  |   -0.09 1641 |   +0.50 1092 |   +1.36 1378 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Abbey Vallance            =  +0.41      178  |   -1.51 2759 |   +1.92  264 |   +1.04 1413 |  St. Thomas (MN)
1332  Braxcynn Baker            =  +0.41      353  |   -0.07 1621 |   +0.48 1109 |   +5.75 1021 |  Southern Ill.
1333  Eva Levingston            =  +0.41      189  |   +0.67 1010 |   -0.26 1861 |   -3.61 1795 |  Robert Morris
1334  Sadie Sin                 =  +0.41      272  |   +1.25  651 |   -0.85 2428 |   +4.56 1122 |  UC San Diego
1335  Kayla Jones               =  +0.40      288  |   +0.38 1210 |   +0.02 1572 |   +6.29  977 |  LMU (CA)
1336  Kamryn Doty               =  +0.40      311  |   -0.34 1871 |   +0.74  901 |   +2.67 1275 |  Elon
1337  Ashley Chea               =  +0.40      383  |   +1.73  434 |   -1.33 2773 |   +4.50 1127 |  Princeton
1338  Dakota Nap                =  +0.40      209  |   -0.37 1915 |   +0.77  879 |   +0.97 1419 |  Weber St.
1339  Ritorya Tamilo            =  +0.40      286  |   -0.36 1904 |   +0.76  882 |   -5.48 1964 |  Hawaii
1340  Luna Ueda                 =  +0.40      356  |   -0.22 1757 |   +0.62  995 |   +2.20 1311 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Addy Horsley              =  +0.40      199  |   +0.57 1077 |   -0.17 1756 |   -4.26 1851 |  Utah St.
1342  Cora Horvath              =  +0.40      297  |   +0.42 1170 |   -0.02 1624 |   -1.68 1638 |  East Texas A&M
1343  Ines Zounia               =  +0.40      123  |   +0.69  997 |   -0.29 1879 |   +3.24 1225 |  Grand Canyon
1344  Jada Kennedy              =  +0.40      154  |   +1.25  654 |   -0.85 2430 |   +8.30  823 |  Portland
1345  Jacei Denley              =  +0.40      286  |   -0.69 2189 |   +1.08  660 |   -2.14 1667 |  Lamar University
1346  Ariana Meriedy            =  +0.39      157  |   +0.22 1353 |   +0.17 1433 |   +1.78 1351 |  Temple
1347  Shorna Preston            =  +0.39      115  |   -1.19 2577 |   +1.58  388 |   +5.98 1006 |  FIU
1348  Mary Amoateng             =  +0.39      472  |   +0.19 1385 |   +0.20 1401 |   +5.37 1047 |  George Mason
1349  Diamond Watters           =  +0.39      134  |   +0.77  931 |   -0.38 1991 |   -0.66 1537 |  Towson
1350  Madison Lepley            =  +0.38      143  |   -0.31 1843 |   +0.70  934 |   -1.00 1572 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Zy Thompson               =  +0.38      191  |   +0.12 1437 |   +0.26 1335 |   +1.22 1397 |  McNeese
1352  Amani Jenkins             =  +0.38       97  |   -0.36 1905 |   +0.74  898 |  +21.14  312 |  Virginia Tech
1353  Mary Carter               =  +0.38      393  |   +0.72  964 |   -0.34 1937 |   +4.88 1092 |  Wake Forest
1354  Ivy Brown                 =  +0.38      257  |   -0.04 1595 |   +0.42 1163 |  +12.22  622 |  Fresno St.
1355  Marisa Chapman            =  +0.38      292  |   -0.99 2443 |   +1.37  484 |   +4.17 1149 |  Yale
1356  Camryn Collins            =  +0.38      250  |   +0.54 1100 |   -0.16 1751 |   +0.48 1457 |  Northeastern
1357  Emma Lizotte              =  +0.37      112  |   -0.64 2142 |   +1.01  707 |   -0.41 1520 |  Holy Cross
1358  Eleecia Carter            =  +0.37      254  |   +0.91  838 |   -0.53 2134 |   +3.62 1199 |  UAB
1359  Zoe Stewart               =  +0.37      444  |   +0.49 1133 |   -0.12 1712 |   -2.17 1671 |  Howard
1360  Meghan Gentile            =  +0.37      290  |   +0.57 1073 |   -0.20 1790 |   +2.70 1272 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Ava Miles                 =  +0.37      143  |   +0.72  963 |   -0.35 1945 |  +24.95  219 |  Nebraska
1362  Charish Thompson          =  +0.37      220  |   -0.82 2301 |   +1.19  596 |   +1.75 1353 |  Charlotte
1363  Taia McMechan             =  +0.37      198  |   +0.12 1441 |   +0.25 1342 |   -1.55 1625 |  Sacred Heart
1364  Kylie Diaz                =  +0.37      208  |   -0.27 1801 |   +0.64  978 |   +0.25 1478 |  UMass Lowell
1365  Damara Allen              =  +0.36      246  |   -0.38 1928 |   +0.75  893 |   -2.58 1703 |  UTSA
1366  Jaidyn Gunter             =  +0.36      145  |   -0.60 2110 |   +0.96  747 |   +6.19  986 |  Cincinnati
1367  Ella Ryan                 =  +0.35      144  |   -0.34 1876 |   +0.69  937 |  +18.52  397 |  Arizona St.
1368  Lizzie Holder             =  +0.35      234  |   +0.19 1386 |   +0.16 1443 |   -8.62 2205 |  Navy
1369  Sania Richardson          =  +0.35      304  |   -0.66 2161 |   +1.01  711 |   +6.77  941 |  Auburn
1370  Alexandra Eschmeyer       =  +0.35      381  |   +0.05 1504 |   +0.30 1294 |   -6.11 2014 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Zhen Craft                =  +0.35      147  |   +0.14 1423 |   +0.21 1388 |  +21.60  299 |  Tennessee
1372  Nayli Padilla             =  +0.35      260  |   +0.11 1445 |   +0.23 1357 |   +2.26 1307 |  San Diego St.
1373  Ari Mercado               =  +0.34      135  |   -0.52 2041 |   +0.86  816 |   +3.12 1233 |  William & Mary
1374  Cortney Howell            =  +0.34      173  |   -0.06 1613 |   +0.40 1190 |   -3.37 1768 |  Manhattan
1375  Morgan Trigueiro          =  +0.33      173  |   -0.11 1665 |   +0.45 1135 |   +2.50 1290 |  Southern Utah
1376  Blayke Brackens           =  +0.33      180  |   -0.85 2320 |   +1.17  603 |   -1.22 1599 |  East Texas A&M
1377  Avery Waddington          =  +0.33      282  |   +0.77  935 |   -0.44 2055 |   -6.53 2047 |  Montana
1378  Simone Pelish             =  +0.33      241  |   +0.88  855 |   -0.56 2160 |   +1.33 1384 |  Villanova
1379  Anna Gooden               =  +0.32      309  |   +0.95  810 |   -0.62 2219 |   +6.47  962 |  Kansas
1380  Anna Wypych               =  +0.32      128  |   +0.29 1294 |   +0.04 1559 |  +19.40  365 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Yanniah Boyd              =  +0.32      379  |   +1.03  762 |   -0.71 2297 |   -1.95 1655 |  Binghamton
1382  Quinn Eubank              =  +0.32      341  |   +0.03 1518 |   +0.28 1306 |   -8.05 2168 |  Belmont
1383  NaTallia Urlacher         =  +0.32      227  |   -0.50 2019 |   +0.81  855 |   -9.08 2228 |  Saint Mary's (CA)
1384  Emma Blair                =  +0.31      188  |   -0.16 1711 |   +0.47 1114 |   +1.20 1400 |  USC Upstate
1385  Kaylah Thornton           =  +0.31      205  |   -0.29 1814 |   +0.60 1013 |   -9.66 2269 |  Akron
1386  Timberlynn Yeast          =  +0.31      103  |   +0.69  993 |   -0.38 1984 |   +2.31 1302 |  Robert Morris
1387  Jailynn Brill             =  +0.31      279  |   -0.15 1702 |   +0.46 1127 |   -2.04 1665 |  East Texas A&M
1388  Alanna Benoit             =  +0.31      159  |   -0.33 1863 |   +0.64  981 |   -5.88 1997 |  Quinnipiac
1389  Madison Eddings           =  +0.31      170  |   -0.26 1782 |   +0.56 1047 |  -10.41 2324 |  Jackson St.
1390  Beautiful Waheed          =  +0.31      222  |   -0.69 2197 |   +1.00  716 |   +8.75  797 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Avery Mier                =  +0.31      108  |   -0.73 2227 |   +1.04  683 |   -2.50 1695 |  Central Ark.
1392  Juliana Rodger            =  +0.30      199  |   +1.27  642 |   -0.97 2526 |   -2.81 1724 |  Morehead St.
1393  Marta Moscarella          =  +0.30      169  |   +1.22  668 |   -0.92 2488 |   +5.45 1042 |  Xavier
1394  Brooke Nichelson          =  +0.30      156  |   +0.19 1378 |   +0.11 1495 |   +3.79 1182 |  Eastern Ky.
1395  Alisha Murray             =  +0.30      190  |   -0.98 2429 |   +1.28  544 |  -13.96 2527 |  Alabama A&M
1396  Daisia Mitchell           =  +0.30      268  |   -1.43 2707 |   +1.73  323 |   -2.22 1675 |  App State
1397  Dionne Madjo              =  +0.30      211  |   +0.36 1230 |   -0.07 1663 |   +4.72 1108 |  San Diego St.
1398  Josie Gilvin              =  +0.30      263  |   +0.16 1414 |   +0.14 1467 |   -1.58 1627 |  Western Ky.
1399  Brecken Snotherly         =  +0.30      421  |   +0.68 1003 |   -0.38 1987 |   +5.74 1025 |  High Point
1400  Whitney Stafford          =  +0.29      318  |   +0.38 1211 |   -0.09 1684 |  -10.09 2294 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Nataliyah Gray            =  +0.29      192  |   -0.53 2051 |   +0.83  836 |  +14.95  504 |  Tulane
1402  Justice Tramble           =  +0.29      212  |   +1.12  714 |   -0.82 2404 |   +1.20 1399 |  Northeastern
1403  Teagan Mallegni           =  +0.29      313  |   +0.27 1313 |   +0.03 1567 |  +15.15  499 |  Wisconsin
1404  Anisa Akinola             =  +0.29      237  |   -1.38 2685 |   +1.68  347 |   -2.60 1704 |  Queens (NC)
1405  Mia James                 =  +0.29      232  |   -0.04 1593 |   +0.33 1261 |   -3.98 1824 |  Col. of Charleston
1406  Shelby Bowman             =  +0.29      212  |   +0.10 1466 |   +0.19 1411 |   -5.61 1972 |  Western Ill.
1407  Izzy Adams                =  +0.28      286  |   +0.24 1333 |   +0.04 1558 |   +7.46  878 |  Bryant
1408  Emerie Bohanon            =  +0.28      122  |   +0.52 1113 |   -0.24 1828 |   +0.17 1482 |  Central Ark.
1409  Jovana Jevtovic           =  +0.28      124  |   +0.52 1115 |   -0.24 1827 |  +12.53  612 |  California
1410  Ariella Henigan           =  +0.28      374  |   -0.46 1993 |   +0.74  899 |   -3.40 1771 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jahda Denis               =  +0.28      442  |   +1.63  482 |   -1.35 2781 |   +2.53 1288 |  Saint Louis
1412  Emma Pique                =  +0.28      112  |   -0.86 2333 |   +1.14  619 |  +16.22  462 |  Texas St.
1413  Diann Jackson             =  +0.28      198  |   +0.47 1153 |   -0.19 1777 |   -5.69 1981 |  Buffalo
1414  Shay Shippen              =  +0.27      206  |   +0.71  976 |   -0.43 2045 |   -5.62 1975 |  Montana
1415  Jorey Buwalda             =  +0.27      158  |   +0.56 1078 |   -0.29 1884 |   +0.52 1454 |  Green Bay
1416  Morgan Sieper             =  +0.27      320  |   +0.07 1491 |   +0.20 1400 |   -2.00 1660 |  Tennessee Tech
1417  Kassidy Thompson          =  +0.27      244  |   -0.54 2055 |   +0.81  860 |   +4.86 1094 |  New Hampshire
1418  Julia Leach               =  +0.27      253  |   -1.10 2533 |   +1.37  480 |   +1.11 1407 |  Air Force
1419  Madison Huhn              =  +0.27      116  |   +0.63 1037 |   -0.37 1969 |  -12.60 2459 |  UTRGV
1420  Miyah Brown               =  +0.26      341  |   +0.45 1164 |   -0.19 1781 |   +8.11  837 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Zoli Khalil               =  +0.26      217  |   -0.03 1585 |   +0.29 1299 |   -3.75 1807 |  Towson
1422  Brooklyn Hall             =  +0.26      282  |   +0.34 1259 |   -0.08 1675 |   +2.84 1260 |  Marquette
1423  Makayla Jackson           =  +0.25      387  |   -0.67 2174 |   +0.92  775 |   -1.59 1628 |  Detroit Mercy
1424  Spela Brecelj             =  +0.25      310  |   +0.27 1306 |   -0.02 1620 |   +6.08  996 |  California Baptist
1425  Jalayah Ingram            =  +0.25      192  |   +1.24  655 |   -0.99 2543 |   +9.62  745 |  Texas Tech
1426  Carrington Jones          =  +0.24      291  |   +0.39 1194 |   -0.15 1740 |  -14.97 2590 |  Southeast Mo. St.
1427  Francesca Baldassarre     =  +0.24      109  |   +0.06 1500 |   +0.19 1419 |  +21.64  296 |  Virginia Tech
1428  Myka Perry                =  +0.24      297  |   -0.21 1753 |   +0.46 1126 |   -3.86 1818 |  SFA
1429  Kyndall Hunter            =  +0.24      414  |   +0.78  925 |   -0.55 2150 |   +6.96  925 |  Purdue
1430  Alden Yergey              =  +0.24      179  |   +0.64 1035 |   -0.40 2011 |   +6.91  931 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Holland Harris            =  +0.24      148  |   -0.51 2040 |   +0.75  890 |  +12.11  633 |  Clemson
1432  Rayne Wright              =  +0.23      197  |   +1.69  451 |   -1.46 2829 |   +9.13  776 |  Richmond
1433  Idaysia Mercer            =  +0.23      193  |   +0.31 1279 |   -0.07 1671 |   -3.66 1798 |  Longwood
1434  Rayna Williams            =  +0.23      233  |   -1.92 2959 |   +2.16  193 |  -10.26 2308 |  A&M-Corpus Christi
1435  Caitie Gingras            =  +0.23      152  |   -0.17 1727 |   +0.40 1188 |   +4.73 1107 |  Eastern Wash.
1436  Caroline Lyles            =  +0.23      256  |   -0.49 2013 |   +0.72  922 |   -4.56 1885 |  Tarleton St.
1437  Maggie Cavanaugh          =  +0.23      408  |   -0.51 2038 |   +0.74  900 |   +3.94 1167 |  New Hampshire
1438  Anna Kunzwiler            =  +0.23      226  |   -0.35 1888 |   +0.58 1026 |   -1.56 1626 |  Bucknell
1439  Vienna Murray             =  +0.23      107  |   +0.48 1137 |   -0.26 1850 |  +23.20  254 |  Oklahoma
1440  Delainey Miller           =  +0.23      270  |   +0.85  877 |   -0.62 2220 |   +0.45 1464 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Megan Hollingsworth       =  +0.22      329  |   -0.58 2093 |   +0.80  863 |   +4.20 1147 |  Boston College
1442  Bailey Tabeling           =  +0.22      254  |   +0.15 1419 |   +0.07 1532 |   -2.96 1737 |  Ohio
1443  Emma Deste                =  +0.22      123  |   -0.61 2118 |   +0.83  837 |  -11.62 2407 |  North Ala.
1444  Bella Hasan               =  +0.22      192  |   +0.63 1038 |   -0.41 2028 |   -0.10 1497 |  Southern Utah
1445  Sienna Wolfe              =  +0.22      179  |   +0.70  989 |   -0.48 2085 |   -5.15 1935 |  Wofford
1446  Naya Ojukwu               =  +0.21      153  |   +0.23 1347 |   -0.02 1616 |  +10.61  694 |  California
1447  Sydney Mobley             =  +0.21      196  |   -0.12 1672 |   +0.33 1254 |  +16.44  456 |  Ohio St.
1448  Aili Tanke                =  +0.21      354  |   -0.43 1965 |   +0.64  980 |   -7.30 2101 |  Nevada
1449  Aniya' Foy                =  +0.21       98  |   +0.48 1140 |   -0.27 1873 |  +12.84  597 |  Colorado
1450  Emani Bennett             =  +0.21      400  |   +1.30  628 |   -1.09 2619 |   -8.18 2176 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Yana Karamfilova          =  +0.21      176  |   +0.01 1545 |   +0.20 1408 |   -5.64 1978 |  Pacific
1452  Mariah Cross              =  +0.21      200  |   +0.48 1143 |   -0.27 1868 |   +1.20 1398 |  Temple
1453  Carletta Bennett          =  +0.20      316  |   +0.52 1118 |   -0.31 1904 |   -1.18 1590 |  Binghamton
1454  Aurelie Vanderstraeten    =  +0.20      201  |   -0.20 1743 |   +0.40 1192 |   -2.70 1713 |  Bowling Green
1455  Emma Zuccon               =  +0.20      184  |   +0.67 1013 |   -0.47 2071 |   -6.87 2074 |  UAlbany
1456  Peris Smith               =  +0.20      162  |   -0.15 1705 |   +0.35 1239 |   -8.76 2214 |  Campbell
1457  Isabel Joao               =  +0.20      321  |   -0.96 2409 |   +1.15  611 |   +1.35 1381 |  UTEP
1458  Alexis Leyva              =  +0.19      355  |   -1.02 2470 |   +1.21  582 |   -1.67 1636 |  Wichita St.
1459  Jahzara Green             =  +0.19       99  |   -0.83 2314 |   +1.03  692 |   -4.57 1887 |  Saint Joseph's
1460  Ruke Ogbevire             =  +0.19      119  |   +0.26 1314 |   -0.07 1667 |   -1.49 1621 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Taryn Campbell            =  +0.19      275  |   +0.67 1009 |   -0.48 2087 |   -8.29 2186 |  Central Conn. St.
1462  Addison Rhodes            =  +0.19      241  |   +0.28 1301 |   -0.09 1687 |   +5.74 1024 |  Fairfield
1463  Jordan Ode                =  +0.19      362  |   +1.09  734 |   -0.90 2472 |   -0.56 1526 |  Georgia Tech
1464  Danni Scully              =  +0.19      144  |   +0.99  789 |   -0.80 2382 |   +0.50 1456 |  Ohio
1465  Kamille Brown             =  +0.19      269  |   +0.91  837 |   -0.72 2303 |   -1.64 1632 |  Western Ky.
1466  Amaya Redd                =  +0.19      232  |   -0.95 2403 |   +1.14  621 |   +1.90 1334 |  Tennessee Tech
1467  Amiya Moses               =  +0.19      209  |   -0.35 1882 |   +0.53 1068 |   -5.74 1983 |  La Salle
1468  Ayse Melek Demirer        =  +0.19       96  |   -0.31 1840 |   +0.50 1097 |  +20.54  335 |  Louisville
1469  Mackenzie Wright-Rawls    =  +0.18      258  |   -0.74 2230 |   +0.92  777 |   +5.21 1057 |  NJIT
1470  Teagan Erickson           =  +0.18      121  |   +0.58 1065 |   -0.40 2009 |   -2.66 1709 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Mia Hammonds              =  +0.18      296  |   -0.95 2400 |   +1.13  627 |   -3.95 1823 |  UTSA
1472  Olivia Ostoni             =  +0.18      203  |   -0.35 1890 |   +0.53 1078 |   -4.26 1853 |  La Salle
1473  Emma Zuniga               =  +0.18      277  |   +1.15  696 |   -0.98 2532 |  -14.42 2553 |  Portland St.
1474  Rezia Castillo            =  +0.18      316  |   -0.64 2146 |   +0.81  851 |   -2.66 1707 |  East Texas A&M
1475  Jade Rucker               =  +0.17      216  |   -1.42 2705 |   +1.60  378 |   +4.77 1103 |  Austin Peay
1476  Lamiracle Lebon           =  +0.17      197  |   -0.04 1592 |   +0.21 1383 |   -4.03 1828 |  Pacific
1477  Kya Smith                 =  +0.17      297  |   -0.15 1701 |   +0.32 1271 |   +1.64 1362 |  Army West Point
1478  Aliyah Duval              =  +0.17      182  |   +0.08 1483 |   +0.09 1516 |  -10.62 2339 |  Oral Roberts
1479  Deja Evans                =  +0.17      270  |   +0.38 1220 |   -0.21 1802 |   -3.30 1759 |  Saint Joseph's
1480  Joy Madison-Key           =  +0.17      285  |   -0.29 1810 |   +0.45 1131 |  +10.73  686 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Zaniyah Williams          =  +0.16       98  |   -0.28 1807 |   +0.44 1139 |   +4.01 1162 |  Auburn
1482  Kobi Barnes               =  +0.16      241  |   +1.45  556 |   -1.29 2746 |   +2.65 1279 |  West Ga.
1483  Maya Thompson             =  +0.16      159  |   +2.13  312 |   -1.97 3015 |   -3.50 1783 |  New Mexico
1484  Johanna Flores            =  +0.16      182  |   -0.17 1726 |   +0.33 1257 |   -3.43 1775 |  Iona
1485  Alba Caballero            =  +0.16       95  |   -0.01 1572 |   +0.17 1436 |   +1.09 1408 |  Massachusetts
1486  Imani Daniel              =  +0.15      326  |   +0.24 1343 |   -0.08 1678 |   -1.88 1647 |  Louisiana
1487  Sara Schmerbach           =  +0.15      160  |   +0.51 1122 |   -0.35 1953 |   -1.00 1571 |  Santa Clara
1488  Sienna Dauer              =  +0.15      196  |   -0.66 2169 |   +0.81  849 |   +7.60  870 |  UNCW
1489  Karsyn Norman             =  +0.15      376  |   +0.96  801 |   -0.81 2392 |   -6.72 2060 |  Ball St.
1490  Miriam Diala              =  +0.15      108  |   +1.47  544 |   -1.32 2763 |   -1.86 1644 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Adora Nwude               =  +0.15      222  |   -0.25 1781 |   +0.40 1189 |   +4.53 1125 |  Wake Forest
1492  Tiani Ellison             =  +0.15      171  |   +0.18 1389 |   -0.04 1638 |   -4.71 1898 |  Central Ark.
1493  Olivia Brown              =  +0.15      312  |   +0.54 1097 |   -0.40 1999 |  -15.01 2593 |  Wright St.
1494  Jayla Constant            =  +0.14      308  |   -0.01 1569 |   +0.15 1452 |   -3.41 1772 |  UNLV
1495  Chloe Oliver              =  +0.14      304  |   +1.56  509 |   -1.42 2806 |   -0.32 1512 |  Cleveland St.
1496  Rosalie Esser             =  +0.14      138  |   +0.03 1520 |   +0.11 1492 |   +4.45 1131 |  San Diego
1497  Caroline Dotsey           =  +0.14      274  |   -0.07 1618 |   +0.20 1393 |   +0.05 1489 |  Massachusetts
1498  Ally Timm                 =  +0.14      423  |   +0.67 1008 |   -0.53 2138 |   +4.54 1123 |  DePaul
1499  Frances Ulysse            =  +0.14      222  |   +1.35  606 |   -1.22 2693 |   -1.97 1657 |  Delaware
1500  Grace Sundback            =  +0.14      166  |   -0.21 1751 |   +0.35 1244 |   +4.41 1135 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aliyah Green              =  +0.14      156  |   -0.43 1963 |   +0.57 1040 |   -8.65 2209 |  North Dakota
1502  Evelyn McKnight           =  +0.14      255  |   +0.16 1415 |   -0.02 1617 |   -4.28 1854 |  Youngstown St.
1503  Noelle Anthon             =  +0.13      100  |   -0.32 1852 |   +0.45 1129 |   +9.95  725 |  Marquette
1504  Aroa Mangas               =  +0.13      124  |   -0.36 1901 |   +0.49 1102 |   -9.28 2240 |  South Alabama
1505  Hannah Robbins            =  +0.13      264  |   -0.05 1606 |   +0.19 1421 |   -0.52 1525 |  Weber St.
1506  Aniyah Riddell            =  +0.13      124  |   +0.67 1016 |   -0.53 2136 |   +8.37  818 |  Idaho
1507  My'Asia Young             =  +0.13      226  |   -0.10 1658 |   +0.23 1358 |   +6.65  947 |  Western Caro.
1508  Zeryhia Aokuso            =  +0.13      232  |   +0.49 1130 |   -0.37 1972 |   +2.40 1295 |  Gonzaga
1509  Alana Rouser              =  +0.12      161  |   +0.13 1433 |   -0.00 1600 |   +0.28 1477 |  Charlotte
1510  JaKayla Thompson          =  +0.12      225  |   -1.41 2701 |   +1.54  406 |   -4.92 1916 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Aliya McIver              =  +0.12      298  |   -0.37 1917 |   +0.49 1099 |   -1.14 1584 |  Rider
1512  Myriam Traore             =  +0.12      238  |   -0.47 2000 |   +0.59 1018 |   -0.23 1506 |  Robert Morris
1513  Kennedy Lee               =  +0.11      192  |   -0.57 2086 |   +0.68  945 |   +2.08 1318 |  San Diego St.
1514  Julia Wilson              =  +0.11      114  |   +1.19  680 |   -1.08 2605 |   +4.57 1121 |  Gonzaga
1515  Nohealani Stores          =  +0.11      117  |   -0.87 2337 |   +0.98  731 |   +5.43 1044 |  UC Irvine
1516  Kiara Croskey             =  +0.10      268  |   -1.28 2631 |   +1.38  474 |   +4.40 1136 |  Austin Peay
1517  Georgia Simonsen          =  +0.10      257  |   -0.75 2242 |   +0.86  819 |   -4.80 1906 |  Radford
1518  Bailey Timmons            =  +0.10      278  |   -0.37 1912 |   +0.47 1118 |   -1.93 1652 |  Louisiana
1519  Mar'Cyah Willis           =  +0.10      136  |   +0.14 1425 |   -0.03 1636 |   -4.26 1852 |  Sam Houston
1520  Kyndal Graham             =  +0.10      189  |   +0.02 1536 |   +0.08 1521 |   +3.48 1208 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Delaney White             =  +0.10      223  |   -0.74 2232 |   +0.84  831 |   +2.72 1269 |  UC Irvine
1522  Katie Diao                =  +0.10      148  |   +0.39 1199 |   -0.29 1886 |   +3.66 1192 |  Yale
1523  D'Asia Thomas-Harris      =  +0.10      231  |   -0.33 1860 |   +0.43 1157 |   +9.76  738 |  Arkansas
1524  Stanislava Kabernick      =  +0.09      102  |   +0.18 1400 |   -0.08 1679 |   +1.78 1350 |  Middle Tenn.
1525  Abbie Boutilier           =  +0.09      246  |   -2.07 3013 |   +2.16  189 |  -13.96 2528 |  Eastern Ill.
1526  Jami Hill                 =  +0.09      209  |   +0.89  854 |   -0.80 2373 |  +18.61  394 |  Pittsburgh
1527  Zuri Ransom               =  +0.09      240  |   -0.71 2212 |   +0.80  862 |   -1.40 1612 |  Western Mich.
1528  Taja Bennett              =  +0.09      145  |   +0.22 1358 |   -0.13 1722 |   +0.15 1484 |  SFA
1529  Ciniya Moore              =  +0.09      287  |   +0.95  812 |   -0.86 2439 |   +4.35 1137 |  Yale
1530  Elli Porter               =  +0.09      103  |   -0.17 1725 |   +0.26 1334 |   -7.50 2112 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Ella Brow                 =  +0.09      111  |   +1.02  767 |   -0.93 2500 |  +13.30  583 |  Baylor
1532  Kimora Jenkins            =  +0.09      105  |   +0.16 1413 |   -0.07 1668 |   -2.91 1735 |  Mercer
1533  Sophia Mindermann         =  +0.09      285  |   +0.23 1349 |   -0.14 1734 |   -5.94 2000 |  Pacific
1534  Marina Radocaj            =  +0.08      159  |   -0.50 2025 |   +0.59 1019 |   -4.68 1897 |  Pacific
1535  Emilia Coleman            =  +0.08      265  |   -0.88 2343 |   +0.96  744 |   -5.84 1992 |  La Salle
1536  Celeste Harper            =  +0.08      230  |   -0.05 1604 |   +0.13 1471 |   -3.74 1804 |  Manhattan
1537  Alexandra Cummins         =  +0.08      263  |   +0.45 1163 |   -0.37 1974 |   +2.30 1303 |  UC San Diego
1538  Maria Burliga             =  +0.08      290  |   -0.41 1950 |   +0.48 1105 |   +6.00 1003 |  San Francisco
1539  Taelar Felton             =  +0.08      156  |   -0.10 1645 |   +0.17 1431 |  -26.18 3010 |  Southern U.
1540  Sam Wills                 =  +0.08      115  |   +0.11 1449 |   -0.03 1633 |   -2.79 1722 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Ave Odegard               =  +0.07      142  |   +0.38 1208 |   -0.31 1902 |  -10.23 2306 |  Saint Mary's (CA)
1542  Mariah Sain               =  +0.07      287  |   -0.57 2087 |   +0.64  974 |   +0.94 1422 |  Charlotte
1543  Maria Messling            =  +0.07      214  |   +0.03 1529 |   +0.04 1554 |   -4.80 1907 |  Western Ill.
1544  Apostolia Zormpala        =  +0.07      120  |   +0.90  843 |   -0.83 2412 |   -3.51 1786 |  UTEP
1545  Jaety Mandaquit           =  +0.07      153  |   -0.20 1746 |   +0.27 1324 |   +3.69 1190 |  Sacramento St.
1546  Tayla Barros              =  +0.06      213  |   -0.96 2408 |   +1.02  700 |   -6.40 2035 |  Troy
1547  Ava Zediker               =  +0.06      371  |   +0.89  846 |   -0.83 2416 |   -2.24 1676 |  Creighton
1548  Kate Holmquist            =  +0.06      125  |   -0.79 2276 |   +0.85  824 |   -5.29 1950 |  Montana
1549  Macie Taylor              =  +0.06      402  |   +0.65 1027 |   -0.59 2185 |   -0.43 1521 |  Cleveland St.
1550  Kya Hurt                  =  +0.05      131  |   +0.68 1007 |   -0.63 2223 |   +9.76  739 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Markayla Holland          =  +0.05      376  |   -0.89 2352 |   +0.94  761 |   +1.35 1380 |  Ga. Southern
1552  Jordan Thomas             =  +0.05      157  |   +0.32 1269 |   -0.28 1875 |  +12.16  625 |  Georgia
1553  Izzy Pugh                 =  +0.05      251  |   +0.65 1024 |   -0.61 2207 |   -4.51 1879 |  Milwaukee
1554  Kailyn Gilbert            =  +0.04      428  |   -0.77 2249 |   +0.81  859 |   +6.02 1001 |  Texas A&M
1555  Maren Schmotzer           =  +0.04      187  |   -0.93 2386 |   +0.97  740 |   -8.64 2207 |  UNI
1556  Xiao Zhang                =  +0.04      183  |   -0.00 1562 |   +0.04 1557 |   +9.61  746 |  Iowa St.
1557  Tina Njike                =  +0.04      293  |   -0.43 1960 |   +0.47 1117 |   +3.65 1194 |  Penn
1558  Taliah Cornish            =  +0.04      105  |   +0.06 1498 |   -0.02 1621 |   +1.43 1374 |  Charlotte
1559  Ariadna Termis            =  +0.03      294  |   +0.22 1352 |   -0.19 1780 |   -0.98 1570 |  Georgia Tech
1560  Kayla Mount               =  +0.03      229  |   +0.85  873 |   -0.82 2402 |   +4.02 1161 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Quinn Vice                =  +0.03      306  |   +0.19 1379 |   -0.16 1750 |   -3.86 1817 |  Drake
1562  Jada Gay                  =  +0.03      224  |   -0.54 2063 |   +0.58 1029 |   +6.33  972 |  Southern Miss.
1563  Julia Corsentino          =  +0.03      216  |   +0.30 1285 |   -0.27 1865 |   -3.48 1781 |  Marist
1564  Olivia Downs              =  +0.03      281  |   -0.23 1768 |   +0.26 1332 |   +3.19 1229 |  South Dakota
1565  Anna Habra                =  +0.03      289  |   -0.86 2332 |   +0.89  795 |   -9.30 2242 |  Eastern Mich.
1566  Claudia Clement Marsan    =  +0.03      115  |   +0.65 1028 |   -0.62 2213 |   -1.80 1643 |  Marist
1567  Geren Hawthorne           =  +0.03      107  |   -0.37 1923 |   +0.40 1191 |   -9.50 2255 |  Jacksonville
1568  Stacy Chovino             =  +0.03      269  |   -0.15 1707 |   +0.18 1425 |   +6.43  966 |  New Mexico St.
1569  Liz Freihofer             =  +0.03      397  |   -0.39 1935 |   +0.41 1172 |   +1.35 1379 |  Eastern Ky.
1570  Mia Gaines                =  +0.03      132  |   -0.50 2028 |   +0.53 1074 |   +3.81 1180 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Brianna Hill              =  +0.03      186  |   -0.64 2148 |   +0.66  960 |  -19.78 2804 |  Chicago St.
1572  Sophia LeGoullon          =  +0.02      123  |   -0.61 2119 |   +0.63  984 |   +2.07 1319 |  William & Mary
1573  Mari Milton               =  +0.02      422  |   -0.06 1611 |   +0.08 1523 |   -1.32 1603 |  Wichita St.
1574  Aleah Snead               =  +0.02      267  |   -0.00 1561 |   +0.02 1570 |   -3.34 1764 |  Saint Joseph's
1575  Jala Wilson               =  +0.02      244  |   -0.60 2113 |   +0.62  994 |   +0.69 1440 |  Mercer
1576  Ada Anamekwe              =  +0.01      233  |   -0.72 2218 |   +0.73  911 |   +0.54 1452 |  Mercer
1577  Paula Tirado              =  +0.01      101  |   -0.39 1936 |   +0.40 1182 |   +6.36  970 |  San Francisco
1578  Emily Bratton             =  +0.01      253  |   +0.36 1236 |   -0.35 1944 |   +2.91 1254 |  Marshall
1579  Claudia Lazaro            =  +0.01      235  |   -0.34 1872 |   +0.35 1240 |   -5.24 1945 |  New Haven
1580  Taylor Spencer            =  +0.01      138  |   +0.56 1080 |   -0.55 2158 |   -1.03 1575 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Kenley McCarn             =  +0.01      366  |   +0.34 1254 |   -0.33 1931 |   -9.34 2245 |  Belmont
1582  Myah Hazelton             =  +0.01      166  |   -1.04 2495 |   +1.05  678 |  +11.99  638 |  Rice
1583  Haeli Tart                =  +0.00      133  |   -0.92 2379 |   +0.93  774 |   +3.97 1165 |  Southern Ill.
1584  Savannah White            =  +0.00      314  |   -0.23 1760 |   +0.23 1365 |  -12.29 2446 |  Penn St.
1585  Isla Juffermans           =  -0.00      234  |   -0.14 1696 |   +0.14 1464 |   -4.63 1894 |  Col. of Charleston
1586  Atlee Vanesko             =  -0.00      136  |   +0.55 1084 |   -0.56 2159 |  +19.08  375 |  Ohio St.
1587  Karina Gordon             =  -0.00      247  |   +0.54 1101 |   -0.54 2146 |   -2.77 1720 |  FGCU
1588  Oralye Kiefer             =  -0.00      267  |   -0.08 1632 |   +0.08 1525 |   -4.94 1919 |  Sacred Heart
1589  Karolina Padilla          =  -0.00      199  |   -1.34 2663 |   +1.34  498 |  -10.60 2337 |  Denver
1590  Cloe Vecina               =  -0.00      352  |   +0.70  983 |   -0.71 2286 |   +3.98 1164 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Mari Miller               =  -0.01       97  |   -0.46 1991 |   +0.45 1132 |   +3.63 1198 |  UAB
1592  Roge'Ne' Hillard          =  -0.01      121  |   -0.78 2264 |   +0.77  880 |   -7.99 2160 |  ULM
1593  Quinn Boettinger          =  -0.01      215  |   -0.11 1659 |   +0.10 1505 |   -7.84 2148 |  Navy
1594  Justine Mouyokolo         =  -0.01      148  |   +0.11 1446 |   -0.12 1714 |   +7.08  907 |  New Mexico St.
1595  Jordan Jones              =  -0.01      145  |   -0.62 2130 |   +0.61 1005 |   +5.94 1008 |  Florida
1596  Mary Copple               =  -0.02      113  |   -1.32 2654 |   +1.31  524 |   -6.68 2057 |  Canisius
1597  Dayana Mendes             =  -0.02      172  |   +0.17 1408 |   -0.18 1773 |  +14.17  542 |  Miami (FL)
1598  Isabella Casey            =  -0.02      217  |   +1.04  759 |   -1.06 2594 |   +0.75 1435 |  Bucknell
1599  Taylor Rietveld           =  -0.02      117  |   +0.10 1452 |   -0.12 1718 |   -1.93 1651 |  North Texas
1600  Clearia Peterson          =  -0.02      168  |   -0.77 2255 |   +0.75  892 |   +3.45 1210 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Aryelle Stevens           =  -0.02      215  |   +0.60 1058 |   -0.62 2214 |  -11.49 2398 |  Georgia St.
1602  Sofia Wilson              =  -0.02      298  |   +0.08 1477 |   -0.11 1702 |   -6.60 2053 |  Mercyhurst
1603  Olivia Rodrigues          =  -0.02      268  |   -0.24 1770 |   +0.21 1381 |   -5.20 1939 |  Providence
1604  Mahogany Chandler-Roberts =  -0.02      460  |   +1.24  656 |   -1.27 2733 |   +7.54  871 |  UCF
1605  Jim'Miyah Branton         =  -0.03      275  |   -0.78 2269 |   +0.76  888 |   +3.14 1231 |  Austin Peay
1606  Morgan Borgstadt          =  -0.03      258  |   -1.81 2916 |   +1.78  305 |   -2.98 1739 |  UIW
1607  Komari Booker             =  -0.03      105  |   +0.65 1031 |   -0.67 2260 |   -3.51 1788 |  NIU
1608  Rylee Bess                =  -0.03      326  |   -1.31 2649 |   +1.29  538 |   +4.85 1095 |  High Point
1609  Reagan Bender             =  -0.03      127  |   +0.02 1533 |   -0.05 1646 |  +17.57  424 |  Louisville
1610  Joniyah Bland-Fitzpatrick =  -0.03      274  |   +0.52 1116 |   -0.55 2152 |   -1.34 1604 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Jamila Ray                =  -0.04      170  |   -0.00 1557 |   -0.04 1639 |   -3.83 1813 |  Western Ky.
1612  Aubrie Kierscht           =  -0.04      198  |   -0.49 2015 |   +0.45 1133 |   +2.80 1264 |  USC Upstate
1613  Ma'Riya Vincent           =  -0.04      338  |   -0.19 1741 |   +0.15 1455 |   -0.61 1531 |  Wichita St.
1614  Kennedy Hall              =  -0.05      124  |   +0.17 1404 |   -0.22 1815 |   -3.71 1801 |  Hampton
1615  SaBreya Monsanto          =  -0.05      156  |   -1.16 2560 |   +1.11  641 |   -0.40 1519 |  ETSU
1616  Justice Zimmerman         =  -0.05      128  |   -0.73 2224 |   +0.67  957 |   +6.11  994 |  Western Caro.
1617  Yirsy Quéliz              =  -0.06      271  |   -0.66 2166 |   +0.60 1007 |   -0.77 1549 |  Northeastern
1618  N'na Konate               =  -0.06      158  |   -0.03 1584 |   -0.03 1634 |   +2.20 1312 |  George Washington
1619  Claudia Xaudaro           =  -0.06       97  |   +0.96  806 |   -1.02 2560 |   +2.46 1293 |  Monmouth
1620  Deborah Ogayemi           =  -0.06      276  |   -1.21 2593 |   +1.15  615 |   -1.67 1635 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Kayla Cleaveland          =  -0.07      384  |   -0.52 2042 |   +0.45 1134 |   +1.03 1415 |  Ga. Southern
1622  Madilyn Dogs              =  -0.07      272  |   -1.07 2509 |   +1.00  712 |   +3.39 1211 |  NJIT
1623  Dorja Zaja                =  -0.07      131  |   -0.44 1978 |   +0.38 1211 |  +12.14  628 |  Wisconsin
1624  Alexis Eberz              =  -0.07      221  |   +0.84  883 |   -0.90 2474 |   -0.72 1546 |  Villanova
1625  Sanai Tyler               =  -0.07      139  |   -0.81 2293 |   +0.74  902 |   +5.19 1059 |  Monmouth
1626  Nevaeh Lucious            =  -0.07      197  |   -0.90 2357 |   +0.83  840 |   +3.19 1228 |  Missouri St.
1627  Ava Gugliuzza             =  -0.07      374  |   +0.52 1112 |   -0.60 2194 |   -3.48 1782 |  SIUE
1628  Audrey Shindelar          =  -0.08      223  |   +0.45 1161 |   -0.53 2131 |   -4.85 1910 |  South Dakota St.
1629  Kaelyn Carroll            =  -0.08      100  |   -0.70 2202 |   +0.62  992 |  +21.60  300 |  Washington
1630  Destiny Whitaker          =  -0.08      111  |   +0.03 1525 |   -0.10 1700 |   +0.36 1469 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Abby Jegede               =  -0.08      228  |   -0.92 2375 |   +0.84  828 |   -3.43 1774 |  Col. of Charleston
1632  Claire Sheppard           =  -0.08      176  |   -0.13 1688 |   +0.05 1550 |   -4.72 1900 |  South Dakota St.
1633  Kiyoko Proctor            =  -0.08      378  |   -0.67 2171 |   +0.58 1021 |   -3.63 1797 |  SIUE
1634  Kirsten Lewis-Williams    =  -0.08      345  |   -0.04 1594 |   -0.04 1642 |   +1.04 1414 |  Eastern Ky.
1635  Toni Smith                =  -0.09       95  |   +0.58 1067 |   -0.67 2258 |   -5.94 1999 |  American
1636  Mikayla Johnson           =  -0.09      150  |   +0.76  941 |   -0.85 2432 |  +10.39  707 |  UCF
1637  Georgi Buzzetti           =  -0.09      125  |   +0.37 1227 |   -0.46 2066 |   -6.04 2008 |  North Florida
1638  Evelyn Martyn             =  -0.09      124  |   +0.36 1231 |   -0.45 2065 |   +0.32 1475 |  Pepperdine
1639  Logan Luebbers Palmer     =  -0.09      217  |   +0.08 1478 |   -0.17 1764 |   -5.48 1963 |  Radford
1640  Aspen Caldwell            =  -0.09      343  |   -0.10 1649 |   +0.00 1594 |   +0.05 1490 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Evelyn Shane              =  -0.10      289  |   +1.44  558 |   -1.54 2865 |   +0.97 1420 |  Saint Louis
1642  Jordan Barnes             =  -0.10      104  |   +0.34 1260 |   -0.43 2049 |   -1.05 1578 |  Rider
1643  Khadee Hession            =  -0.11      260  |   -0.32 1855 |   +0.22 1375 |  +14.77  513 |  Tulane
1644  AJ Mannering              =  -0.11       96  |   -0.37 1913 |   +0.26 1333 |   +2.08 1317 |  Air Force
1645  Jasmynne Gibson           =  -0.11      227  |   +0.28 1303 |   -0.38 1985 |   +9.02  781 |  UCF
1646  Rosa Smith                =  -0.11      247  |   -0.78 2271 |   +0.67  954 |   +2.77 1266 |  UC San Diego
1647  Laila Abdurraqib          =  -0.11      218  |   +0.32 1270 |   -0.43 2043 |   -5.24 1944 |  New Mexico
1648  Isabella Miljkovic        =  -0.11      105  |   -0.10 1656 |   -0.01 1604 |   -1.43 1615 |  Western Mich.
1649  Tatum Boettjer            =  -0.11      108  |   +0.09 1469 |   -0.20 1797 |   -1.91 1650 |  Western Ky.
1650  Jada Graves               =  -0.11      176  |   -1.07 2511 |   +0.96  746 |   -5.85 1993 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Amy Jakpa                 =  -0.11      166  |   -0.72 2215 |   +0.60 1008 |   -5.97 2003 |  UNC Greensboro
1652  Jayla Hearp               =  -0.12      279  |   +0.40 1192 |   -0.51 2117 |   -1.68 1637 |  East Carolina
1653  Nicole Steiner            =  -0.12      189  |   -0.08 1631 |   -0.04 1641 |   +4.59 1118 |  UC Santa Barbara
1654  Brenna Burk               =  -0.12      268  |   -0.50 2022 |   +0.38 1209 |  -11.41 2389 |  Little Rock
1655  Sara Lewis                =  -0.12      336  |   +0.20 1374 |   -0.32 1920 |   +1.71 1357 |  George Washington
1656  Macie Brown               =  -0.12      106  |   -0.34 1880 |   +0.22 1368 |   -5.10 1929 |  Utah St.
1657  Nyla McFadden             =  -0.12      213  |   +0.03 1526 |   -0.15 1737 |   +7.62  866 |  UCF
1658  Lanaijha Johnson          =  -0.12      204  |   -0.54 2054 |   +0.41 1173 |   -2.99 1740 |  Sam Houston
1659  Nevaeh Scott              =  -0.13      313  |   +0.08 1487 |   -0.20 1794 |   -4.40 1867 |  ULM
1660  Nalyce Dudley             =  -0.13      301  |   -1.44 2710 |   +1.31  517 |   -6.59 2051 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Julia Karpell             =  -0.13      174  |   +0.25 1331 |   -0.38 1982 |   -0.87 1560 |  Rider
1662  Ashlynn Brooke            =  -0.13      278  |   +0.28 1302 |   -0.41 2018 |   -5.85 1995 |  NIU
1663  Tanyuel Welch             =  -0.14      290  |   +1.29  634 |   -1.42 2808 |   +5.35 1049 |  Missouri
1664  Lina Falk                 =  -0.14      357  |   -0.31 1839 |   +0.17 1429 |   +2.85 1258 |  Pepperdine
1665  Kaitlyn Duhon             =  -0.14      266  |   +0.70  986 |   -0.84 2417 |   +4.42 1133 |  Auburn
1666  Jada Williams             =  -0.15      193  |   +0.27 1307 |   -0.42 2030 |   -7.90 2153 |  Milwaukee
1667  Lucia Navarro             =  -0.15      155  |   -0.56 2075 |   +0.41 1174 |   -7.51 2113 |  Tarleton St.
1668  Heidur Karlsdottir        =  -0.15      168  |   +0.50 1128 |   -0.65 2239 |  +12.13  630 |  Colorado St.
1669  Sydney Bass               =  -0.15      254  |   -0.78 2274 |   +0.63  983 |   -4.91 1913 |  Loyola Maryland
1670  Tierney Kelsey            =  -0.15      315  |   +0.89  850 |   -1.04 2577 |   +2.88 1256 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Chloe Mann                =  -0.15      305  |   -0.32 1845 |   +0.17 1439 |   +1.27 1392 |  Grand Canyon
1672  Jorah Eppley              =  -0.15      297  |   +0.59 1064 |   -0.74 2318 |  -13.54 2504 |  Stetson
1673  Nevaeh Parrish            =  -0.15      161  |   -0.27 1796 |   +0.12 1487 |   +4.73 1106 |  Eastern Wash.
1674  Brynn Lusby               =  -0.15      145  |   -0.15 1703 |   -0.00 1603 |   -4.95 1922 |  North Ala.
1675  Allyson Ferguson          =  -0.15      174  |   -0.90 2358 |   +0.74  896 |   -1.87 1646 |  Arkansas St.
1676  Cora Olsen                =  -0.16      227  |   -1.40 2694 |   +1.25  561 |   -8.10 2175 |  Omaha
1677  Brooke Winchester         =  -0.16      231  |   -0.22 1759 |   +0.06 1538 |   -5.44 1960 |  North Florida
1678  Olivia McGhee             =  -0.16      173  |   -0.29 1815 |   +0.13 1473 |   +6.31  974 |  Virginia
1679  Cheyanne Kemp             =  -0.16      168  |   +0.16 1416 |   -0.31 1906 |   -3.94 1821 |  Central Ark.
1680  Maayan Cohen              =  -0.16      263  |   +0.42 1172 |   -0.58 2176 |   +3.04 1238 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jaidyn Harper             =  -0.16      116  |   -0.72 2217 |   +0.56 1052 |   +2.29 1304 |  ETSU
1682  Klarissa Goode            =  -0.16      135  |   +0.80  908 |   -0.97 2521 |   -3.35 1765 |  Binghamton
1683  Maja Rohkohl              =  -0.16      173  |   -0.16 1712 |   -0.00 1602 |   +4.17 1151 |  Duquesne
1684  Elyse Mitchell            =  -0.17      206  |   -0.47 2001 |   +0.31 1280 |  -10.41 2323 |  CSU Bakersfield
1685  Madison Roman             =  -0.17      326  |   +0.22 1364 |   -0.38 1986 |   -0.88 1562 |  UAlbany
1686  Camri Hobbs               =  -0.17      201  |   +0.21 1371 |   -0.37 1976 |   +4.68 1111 |  Western Caro.
1687  Maya Linton               =  -0.17      134  |   -0.27 1798 |   +0.10 1497 |   -4.29 1856 |  UTSA
1688  Jasmine Nivar             =  -0.17      199  |   -0.13 1689 |   -0.03 1637 |   +5.38 1045 |  Florida St.
1689  Sydney Huber              =  -0.17      318  |   +1.98  347 |   -2.16 3062 |   +9.27  767 |  Murray St.
1690  Malia Tharpe              =  -0.17      203  |   +0.41 1181 |   -0.59 2179 |   +4.80 1099 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Olivia Stephens           =  -0.17      142  |   -0.19 1740 |   +0.02 1580 |   -0.86 1559 |  Utah Valley
1692  Julianna Almeida          =  -0.18      342  |   +1.65  475 |   -1.83 2964 |   -8.19 2179 |  Navy
1693  Sophie Nascimento         =  -0.18      296  |   -0.12 1670 |   -0.06 1659 |   -6.84 2072 |  Sacred Heart
1694  Jaeda Wilson              =  -0.18      231  |   +0.00 1555 |   -0.18 1771 |   +0.53 1453 |  George Washington
1695  Arianna Jackson           =  -0.18      330  |   -0.57 2081 |   +0.38 1204 |   +7.39  886 |  Iowa St.
1696  Hilary Fuller             =  -0.18      130  |   -0.65 2157 |   +0.47 1112 |   +7.35  889 |  Oregon
1697  Courtney Smith            =  -0.18      175  |   +0.10 1455 |   -0.29 1882 |   -9.23 2236 |  Morehead St.
1698  Gabby Reynolds            =  -0.19      337  |   +0.41 1188 |   -0.59 2188 |   +1.33 1386 |  George Washington
1699  Mya Nicholson             =  -0.19      218  |   -0.89 2354 |   +0.71  926 |  -10.51 2333 |  UNI
1700  Alex Newson               =  -0.19      273  |   +0.38 1217 |   -0.57 2172 |   +7.37  888 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Olivia Moore              =  -0.20      206  |   +0.42 1174 |   -0.62 2212 |  -15.72 2621 |  Northern Ariz.
1702  Bailey Hape               =  -0.20      141  |   -0.80 2288 |   +0.60 1011 |  -13.04 2482 |  Samford
1703  Alex Couch                =  -0.20       98  |   +0.60 1061 |   -0.80 2377 |   -4.47 1874 |  Drake
1704  Alexandra Eldredge        =  -0.20      148  |   -1.61 2810 |   +1.41  455 |   +0.37 1468 |  Dartmouth
1705  Desireck Nieves           =  -0.21      322  |   -0.58 2096 |   +0.38 1212 |  -14.04 2532 |  Stetson
1706  Rory Conboy               =  -0.21      140  |   -0.06 1612 |   -0.15 1742 |   -5.48 1962 |  SIUE
1707  Paula Lopez               =  -0.21      432  |   +0.06 1495 |   -0.27 1866 |   -1.32 1602 |  Detroit Mercy
1708  Alayna Kraus              =  -0.21      188  |   +0.01 1548 |   -0.22 1812 |   +0.91 1427 |  San Diego St.
1709  Jenna Villa               =  -0.21      340  |   +0.38 1207 |   -0.60 2193 |   +1.23 1395 |  Oregon St.
1710  Caylee Simpson            =  -0.21      170  |   -0.69 2194 |   +0.48 1108 |  -10.12 2297 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Ellie Richardson          =  -0.22      259  |   +0.38 1215 |   -0.60 2191 |   +5.08 1070 |  Western Caro.
1712  Olivia Fleming            =  -0.22      271  |   -0.55 2071 |   +0.34 1251 |   -5.70 1982 |  Lehigh
1713  Mia Galbraith             =  -0.22      237  |   +0.41 1183 |   -0.63 2227 |   -6.59 2052 |  Northern Colo.
1714  Cate Carlson              =  -0.22      272  |   -0.44 1975 |   +0.21 1378 |   -5.23 1943 |  Radford
1715  Eva Bradshaw              =  -0.22      115  |   +0.12 1444 |   -0.34 1938 |   -7.77 2142 |  Stetson
1716  Kat Righeimer             =  -0.23      159  |   +2.20  285 |   -2.42 3113 |   +1.80 1349 |  Northwestern
1717  Izzy McPherson            =  -0.23      361  |   -1.14 2550 |   +0.91  784 |   +6.23  983 |  Chattanooga
1718  CJ Wilson                 =  -0.23      314  |   -0.37 1914 |   +0.14 1468 |  -10.22 2305 |  South Alabama
1719  Felicia Jacobs            =  -0.23      182  |   -1.46 2723 |   +1.23  568 |   -2.41 1690 |  Hofstra
1720  Drew Jordon               =  -0.23      153  |   -1.51 2756 |   +1.28  541 |   -6.33 2030 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Nora Ezike                =  -0.23      352  |   +0.24 1338 |   -0.47 2078 |   -7.76 2139 |  Stanford
1722  Madison Ohm               =  -0.23      337  |   +0.03 1527 |   -0.26 1852 |   -4.48 1875 |  Marist
1723  Audrey Annee              =  -0.24      108  |   -0.45 1986 |   +0.21 1386 |   +0.69 1439 |  Army West Point
1724  Cristina Sánchez Cerqueir =  -0.24      244  |   -1.63 2822 |   +1.39  468 |   -8.35 2191 |  San Jose St.
1725  Elizabeth Lavoie          =  -0.25      193  |   -0.11 1660 |   -0.14 1726 |   +1.00 1418 |  New Hampshire
1726  Francesca Schiro          =  -0.25      363  |   +0.21 1367 |   -0.46 2067 |   +0.20 1479 |  Siena
1727  Hayven Smith              =  -0.25      254  |   +0.71  977 |   -0.96 2514 |   -2.82 1725 |  Western Ky.
1728  Paige Engels              =  -0.25      174  |   -0.14 1692 |   -0.11 1706 |   -6.87 2075 |  Cornell
1729  ZaRihanna Rudolph         =  -0.25      225  |   +0.70  981 |   -0.95 2511 |   -6.79 2067 |  Jacksonville
1730  Eva Wilkerson             =  -0.26      202  |   -1.23 2604 |   +0.98  733 |   -4.54 1884 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Miya Giles-Jones          =  -0.26      156  |   -0.12 1667 |   -0.14 1729 |  -10.03 2291 |  Florida A&M
1732  Lanelle Wright            =  -0.26      208  |   +0.19 1383 |   -0.45 2064 |   +1.14 1405 |  Grand Canyon
1733  Gracie Gallegos           =  -0.26      308  |   -0.73 2222 |   +0.46 1122 |   +1.82 1346 |  UC Irvine
1734  Rita Gomes                =  -0.26      116  |   +0.68 1001 |   -0.94 2507 |   -7.55 2120 |  Milwaukee
1735  Melissa Odom              =  -0.26      172  |   -0.02 1580 |   -0.24 1832 |   +6.50  960 |  Florida St.
1736  Kanija Daniel             =  -0.27      260  |   -0.10 1651 |   -0.17 1759 |  +14.49  523 |  Tulane
1737  Alexis Hess               =  -0.27      163  |   -0.82 2302 |   +0.55 1058 |   +3.54 1204 |  Sacramento St.
1738  Wilma Tuomi               =  -0.27      286  |   -0.36 1903 |   +0.09 1513 |   +0.82 1431 |  Iona
1739  Angel Jones               =  -0.27      279  |   -1.59 2798 |   +1.31  516 |   -2.18 1672 |  Hofstra
1740  Katelyn Field             =  -0.27      121  |   +0.11 1447 |   -0.38 1989 |   +3.65 1195 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Carsyn Swaney             =  -0.27      170  |   -0.26 1786 |   -0.02 1613 |   -3.45 1778 |  Middle Tenn.
1742  Autumn McCall             =  -0.28      206  |   -0.61 2116 |   +0.33 1256 |   -1.16 1588 |  St. Thomas (MN)
1743  Lili Harrison             =  -0.28      139  |   -0.90 2359 |   +0.62  993 |   -2.87 1731 |  Wichita St.
1744  Ella Wickstrom            =  -0.28      225  |   -0.01 1568 |   -0.27 1872 |   -6.21 2021 |  Buffalo
1745  Destini Craig             =  -0.28      279  |   +0.94  816 |   -1.22 2703 |   -3.77 1809 |  IU Indy
1746  Arynn Finley              =  -0.28      230  |   -1.49 2741 |   +1.21  587 |   +0.59 1448 |  Arizona
1747  Eanae Dagons              =  -0.29      350  |   -0.57 2082 |   +0.28 1309 |   -4.71 1899 |  Indiana St.
1748  Peyton White              =  -0.29       99  |   -0.70 2203 |   +0.41 1171 |   -5.50 1965 |  Towson
1749  Jestiny Dixon             =  -0.29      230  |   -2.01 2999 |   +1.73  324 |  -29.30 3072 |  Southern U.
1750  Ongolea Afu               =  -0.29      199  |   +0.64 1033 |   -0.93 2495 |   +1.85 1341 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Briana Rivera             =  -0.29      320  |   -0.30 1830 |   +0.01 1587 |  -10.89 2354 |  Samford
1752  Jazzy Wilkerson           =  -0.29      217  |   -1.00 2447 |   +0.70  930 |   -1.40 1611 |  Idaho St.
1753  Marya Hudgins             =  -0.29      126  |   -0.55 2064 |   +0.25 1339 |  +12.58  608 |  West Virginia
1754  Lydia Cajuste             =  -0.30      209  |   +0.17 1403 |   -0.47 2072 |   -3.45 1779 |  SFA
1755  Ella Mahaffey             =  -0.30      250  |   +0.06 1492 |   -0.36 1957 |   -7.58 2122 |  Colgate
1756  Haven Joseph              =  -0.30      185  |   -0.73 2226 |   +0.44 1150 |  -13.71 2514 |  Oral Roberts
1757  Jessie Joaquim            =  -0.30      305  |   -0.69 2195 |   +0.39 1196 |   -6.71 2059 |  Akron
1758  Rita Nazario              =  -0.30      197  |   -0.01 1567 |   -0.29 1888 |   -5.07 1928 |  CSUN
1759  Colleen Besachio          =  -0.30      180  |   -0.31 1836 |   +0.01 1588 |   -2.28 1682 |  Rider
1760  Kayte-Madison Bjornstad   =  -0.30      258  |   +0.12 1443 |   -0.41 2027 |  -11.13 2373 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Cha Gardner               =  -0.30      203  |   -0.69 2191 |   +0.39 1202 |   -4.79 1905 |  SFA
1762  Tkiyah Nelson             =  -0.30      376  |   +0.49 1131 |   -0.80 2375 |   +5.36 1048 |  Southern Ill.
1763  Inieye Oruh               =  -0.30      166  |   -1.04 2492 |   +0.74  910 |   +1.09 1409 |  Seton Hall
1764  Kyraha Parnell            =  -0.31      125  |   +0.13 1427 |   -0.44 2053 |   +7.05  910 |  Furman
1765  Britiya Curtis            =  -0.31      296  |   -0.65 2154 |   +0.34 1246 |   -2.77 1719 |  Nicholls
1766  Daria Shishkina           =  -0.31      319  |   -0.30 1832 |   -0.01 1606 |   -3.51 1787 |  UAlbany
1767  Emma Najjuma              =  -0.31      159  |   -0.06 1610 |   -0.25 1845 |   -1.54 1623 |  Santa Clara
1768  Nya Burns                 =  -0.31      275  |   -0.56 2077 |   +0.25 1345 |   -0.77 1548 |  UAB
1769  E'Zaria Adams             =  -0.31      185  |   +1.60  499 |   -1.91 2997 |   -5.03 1926 |  IU Indy
1770  Gabby Wilke               =  -0.31      215  |   -0.84 2318 |   +0.53 1072 |   -7.19 2093 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Ava Locklear              =  -0.31      328  |   -1.13 2543 |   +0.81  853 |   +3.78 1184 |  NJIT
1772  Alyvia McCorkle           =  -0.31      275  |   +0.47 1146 |   -0.79 2364 |   +4.09 1154 |  Houston
1773  Grace Foster              =  -0.32      247  |   +0.15 1421 |   -0.46 2068 |   +2.27 1306 |  Boise St.
1774  Gwendlyn McGrew           =  -0.32      287  |   +0.55 1093 |   -0.86 2444 |   -2.04 1664 |  UIW
1775  Aiyanna Perkins           =  -0.32      297  |   -0.91 2361 |   +0.59 1017 |   -0.73 1547 |  Massachusetts
1776  Tiana Thompson            =  -0.32      297  |   -0.32 1850 |   -0.00 1597 |   -6.31 2027 |  La Salle
1777  Josie Agnew               =  -0.32      316  |   -0.98 2425 |   +0.65  968 |   +2.57 1285 |  California Baptist
1778  Angeliki Ziaka            =  -0.33      346  |   -0.76 2244 |   +0.43 1155 |   -2.41 1687 |  UC Davis
1779  Katie Fox                 =  -0.33      176  |   -0.58 2091 |   +0.25 1343 |   -4.40 1868 |  SFA
1780  Neso Anisiobi             =  -0.33      227  |   -0.05 1602 |   -0.28 1876 |  -13.62 2509 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Antil Snoddy              =  -0.33      152  |   -0.49 2017 |   +0.17 1438 |   +3.93 1170 |  Missouri St.
1782  Magda Freire              =  -0.33      206  |   +0.36 1234 |   -0.69 2280 |   -6.74 2062 |  Dartmouth
1783  Shirel Nahum              =  -0.33      272  |   +0.22 1356 |   -0.55 2154 |   +2.02 1327 |  UC Irvine
1784  Ashley Garner             =  -0.33      260  |   -0.54 2058 |   +0.21 1390 |   -0.12 1498 |  UAB
1785  Bailey Barnhard           =  -0.33      309  |   -0.13 1686 |   -0.20 1789 |   +0.58 1449 |  San Diego St.
1786  Kiaya Davis               =  -0.33      167  |   +0.41 1186 |   -0.74 2321 |  -11.91 2422 |  Campbell
1787  Osadebamwen Igbinedion Om =  -0.34      244  |   -0.91 2370 |   +0.58 1028 |   -9.77 2276 |  Valparaiso
1788  LaReesha Cawthorn         =  -0.34      242  |   +0.23 1346 |   -0.57 2169 |   -4.44 1872 |  Tennessee Tech
1789  Ny'Keria Flowers          =  -0.34      170  |   +0.02 1532 |   -0.36 1963 |   -7.06 2083 |  Alabama St.
1790  Ariana Williams           =  -0.34       95  |   -0.10 1648 |   -0.25 1836 |   -7.96 2158 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Xai Whitfield             =  -0.34      297  |   -0.29 1825 |   -0.05 1645 |   -1.15 1585 |  Middle Tenn.
1792  Destiny Lewis             =  -0.35      112  |   -0.50 2020 |   +0.15 1456 |  -24.64 2963 |  Grambling
1793  Kali Barrett              =  -0.35      112  |   -1.23 2602 |   +0.88  800 |   +0.56 1451 |  Cincinnati
1794  Kaleigh Thompson          =  -0.35      184  |   +0.35 1246 |   -0.70 2283 |   +9.20  770 |  Louisiana Tech
1795  Zoe Shanahan              =  -0.35      156  |   -0.13 1684 |   -0.22 1819 |   +1.83 1345 |  Pepperdine
1796  Avery Gordon              =  -0.35      191  |   -0.28 1803 |   -0.08 1672 |   +5.04 1076 |  Purdue
1797  Anja Ekstrom              =  -0.35      169  |   +1.00  781 |   -1.35 2780 |   -8.04 2167 |  McNeese
1798  Zaniah Zellous            =  -0.35      137  |   -0.68 2179 |   +0.32 1266 |   -0.84 1557 |  East Carolina
1799  Angel Wilkinson           =  -0.35      225  |   -1.71 2874 |   +1.36  489 |  -13.19 2489 |  Grambling
1800  Elizabeth Abiara          =  -0.36      172  |   +0.46 1156 |   -0.82 2400 |   +3.34 1215 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Malaya Jones              =  -0.36      385  |   -1.08 2519 |   +0.72  919 |   -2.55 1700 |  Louisiana
1802  Janie Bachmann            =  -0.36      311  |   -0.43 1966 |   +0.07 1533 |   -6.22 2022 |  Holy Cross
1803  Audreonia Benson          =  -0.37      212  |   -1.30 2645 |   +0.93  766 |   -2.54 1698 |  Arkansas St.
1804  Naia Tanuvasa             =  -0.37      229  |   -0.63 2140 |   +0.26 1328 |   -0.38 1518 |  Utah Valley
1805  Dani Guedet               =  -0.37      291  |   -0.11 1661 |   -0.26 1857 |   -9.58 2265 |  Valparaiso
1806  Averi Aaron               =  -0.37      302  |   -0.40 1944 |   +0.03 1565 |   +5.56 1032 |  Purdue
1807  Lorena Awou               =  -0.37      116  |   +0.00 1556 |   -0.37 1975 |  +21.72  290 |  Baylor
1808  Jorynn Ross               =  -0.37      137  |   -0.05 1603 |   -0.32 1918 |   +5.06 1073 |  Houston
1809  Tamar Bargal              =  -0.37      118  |   -0.37 1921 |   +0.00 1596 |   -5.42 1959 |  San Jose St.
1810  Precious Omoshola         =  -0.37      204  |   -0.45 1987 |   +0.08 1519 |   +1.90 1333 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Sydney White              =  -0.37      261  |   -0.26 1790 |   -0.11 1707 |   -1.39 1609 |  Weber St.
1812  Pahlyss Hokianga          =  -0.38      186  |   +0.12 1440 |   -0.49 2099 |   +3.46 1209 |  Portland
1813  Chanel Ndi                =  -0.38      120  |   +0.09 1471 |   -0.47 2074 |   -6.85 2073 |  Col. of Charleston
1814  Mia Davis                 =  -0.38      279  |   +0.35 1250 |   -0.73 2311 |   -4.00 1826 |  Old Dominion
1815  Claudia Fiel              =  -0.38      280  |   -0.59 2102 |   +0.21 1385 |   +2.43 1294 |  Iona
1816  Maria Sánchez Pitarch     =  -0.38      317  |   +0.15 1418 |   -0.53 2139 |   -7.39 2105 |  Canisius
1817  Camille Nesmith           =  -0.38      160  |   -1.11 2537 |   +0.73  915 |   +6.56  954 |  SMU
1818  Alex Pirog                =  -0.38      190  |   -0.68 2183 |   +0.29 1295 |   -7.89 2152 |  Northern Colo.
1819  Maya Layton               =  -0.38      219  |   -1.48 2731 |   +1.09  653 |  -21.34 2857 |  Northern Ky.
1820  Katarina Knezevic         =  -0.39      113  |   -0.16 1717 |   -0.22 1818 |   +6.55  956 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Alaina Dadzie             =  -0.39      113  |   +0.85  871 |   -1.24 2717 |   -1.76 1640 |  Bucknell
1822  Hannah Griffin            =  -0.39      350  |   +0.27 1312 |   -0.65 2248 |   -5.75 1984 |  Holy Cross
1823  Evangelia Paulk           =  -0.39      128  |   +0.46 1158 |   -0.85 2427 |   +8.75  798 |  Iowa St.
1824  Maya Woodson              =  -0.40      187  |   -0.68 2181 |   +0.28 1310 |   -6.26 2024 |  Hampton
1825  Olivia Medford            =  -0.40      229  |   -0.53 2048 |   +0.13 1475 |   -6.05 2011 |  Tarleton St.
1826  Morgan Matthews           =  -0.40      243  |   -0.60 2107 |   +0.20 1406 |   -1.48 1620 |  Northeastern
1827  Ellery Minch              =  -0.40      127  |   +0.08 1481 |   -0.49 2091 |   -5.33 1952 |  Western Ky.
1828  Arly Zapata               =  -0.40      161  |   -0.25 1779 |   -0.15 1746 |  -17.38 2695 |  Coppin St.
1829  Jade Clack                =  -0.41      273  |   -0.09 1642 |   -0.32 1914 |  +11.72  649 |  Tulsa
1830  Leyocha Marigney          =  -0.41      170  |   -0.98 2424 |   +0.56 1044 |   -0.97 1569 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Grace Carstensen          =  -0.42      122  |   -1.34 2660 |   +0.92  781 |   -8.03 2164 |  Fla. Atlantic
1832  Lily Graves               =  -0.42      159  |   -0.80 2290 |   +0.38 1210 |   -9.82 2280 |  Southern Ind.
1833  Kamryn Corporan           =  -0.42      314  |   +0.39 1205 |   -0.81 2386 |   -5.34 1954 |  Jacksonville St.
1834  Madison Fitzgibbon        =  -0.42      293  |   +0.38 1221 |   -0.80 2378 |   -5.76 1985 |  Milwaukee
1835  Colleena Bryant           =  -0.43      166  |   +1.43  570 |   -1.85 2977 |   -3.61 1796 |  Detroit Mercy
1836  Emma Hart                 =  -0.43      199  |   -0.83 2311 |   +0.40 1183 |  -14.66 2573 |  Denver
1837  Peyton Hill               =  -0.43      381  |   +0.84  881 |   -1.27 2734 |  -10.86 2353 |  Eastern Mich.
1838  Kennedy Younkin           =  -0.43      201  |   -1.72 2877 |   +1.29  533 |  -20.42 2820 |  Northern Ky.
1839  Destinee Salgado          =  -0.43      134  |   +0.01 1539 |   -0.45 2059 |   -0.67 1539 |  Charlotte
1840  Amelia Raidaveta          =  -0.44      101  |   -0.17 1728 |   -0.26 1855 |   -6.38 2034 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Carla Ramirez             =  -0.44      340  |   -1.05 2500 |   +0.62 1001 |   -6.83 2070 |  New Haven
1842  Vanessa Sepulveda         =  -0.44      161  |   -0.85 2323 |   +0.41 1175 |   -5.98 2005 |  Old Dominion
1843  Lea Vukic                 =  -0.45      268  |   -1.27 2626 |   +0.82  844 |   +3.79 1183 |  Yale
1844  Aoibhe Gormley            =  -0.45      146  |   +0.10 1464 |   -0.55 2149 |   -4.20 1844 |  Boston U.
1845  Chloe Escanillas          =  -0.45      209  |   +0.13 1432 |   -0.58 2175 |   -4.44 1871 |  Marist
1846  Taylah Murtagh            =  -0.45      255  |   -0.75 2241 |   +0.30 1290 |   -7.24 2097 |  Manhattan
1847  Kate Schat                =  -0.45      200  |   +0.42 1179 |   -0.87 2447 |   -1.59 1629 |  Santa Clara
1848  Lianna Baxter             =  -0.45      164  |   -0.79 2277 |   +0.33 1252 |   -4.02 1827 |  Oakland
1849  Nora Arozena              =  -0.46      118  |   -0.97 2415 |   +0.51 1088 |   +1.84 1343 |  Boston College
1850  Leah Crosby               =  -0.46      356  |   -0.71 2208 |   +0.25 1340 |   -8.27 2182 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Emilie Brzoňová           =  -0.46      126  |   -0.34 1873 |   -0.12 1711 |   -1.53 1622 |  Virginia
1852  Makayla Johnson           =  -0.46      249  |   -1.37 2677 |   +0.90  787 |   +1.28 1390 |  George Mason
1853  Joya Crawford             =  -0.46      276  |   +0.37 1226 |   -0.83 2415 |   +1.87 1336 |  Cincinnati
1854  Fatima Ibrahim            =  -0.46      137  |   +0.10 1463 |   -0.56 2162 |   +4.78 1101 |  Dayton
1855  Chelsy Singleton          =  -0.47      198  |   -0.70 2204 |   +0.24 1354 |  -10.38 2322 |  A&M-Corpus Christi
1856  Ofek Talker               =  -0.47      129  |   +0.31 1275 |   -0.78 2354 |   +5.64 1030 |  DePaul
1857  Paris Lauro               =  -0.47      148  |   +0.71  965 |   -1.18 2671 |   -2.44 1692 |  Weber St.
1858  Brynn Smith               =  -0.47      140  |   -0.30 1829 |   -0.18 1766 |   +5.98 1005 |  Portland
1859  Peyton Jones              =  -0.47      246  |   -0.09 1638 |   -0.38 1990 |   +8.50  812 |  Utah
1860  Mya Wardle                =  -0.47      450  |   -1.28 2635 |   +0.81  858 |   -3.50 1784 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Kiarra McElrath           =  -0.47      281  |   -1.36 2672 |   +0.88  802 |   -5.83 1991 |  Hampton
1862  Hannah Coons              =  -0.48      210  |   +0.61 1047 |   -1.09 2614 |  -10.85 2352 |  Oral Roberts
1863  Natalia Hall-Rosa         =  -0.48      100  |   +0.37 1225 |   -0.85 2431 |   +3.23 1226 |  Boston College
1864  Madison Hurta             =  -0.48      148  |   +0.74  951 |   -1.22 2696 |   -4.87 1911 |  Houston Christian
1865  Talasia Thomas            =  -0.48      178  |   -0.70 2199 |   +0.22 1374 |   -8.87 2221 |  Kansas City
1866  Ema Rychtecka             =  -0.48      183  |   +0.75  949 |   -1.23 2704 |   -4.60 1889 |  Delaware
1867  Janyah Bohanon            =  -0.48      360  |   +0.39 1198 |   -0.87 2450 |  -14.87 2584 |  Eastern Ill.
1868  Joi Williams              =  -0.49      351  |   +0.20 1376 |   -0.68 2271 |   -4.07 1833 |  App State
1869  Kenleigh Woods            =  -0.49      310  |   -0.55 2065 |   +0.06 1543 |   -0.65 1534 |  Eastern Ky.
1870  Aina Grane Torres         =  -0.49      195  |   -1.13 2548 |   +0.64  975 |   -6.58 2050 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Gianna Angiolet           =  -0.49      284  |   -0.12 1673 |   -0.37 1970 |  -12.43 2450 |  UTRGV
1872  Elyse MacDonough          =  -0.49      268  |   -0.82 2304 |   +0.33 1259 |   +1.12 1406 |  St. Bonaventure
1873  A'Maya Holton             =  -0.50      232  |   -0.28 1808 |   -0.21 1809 |   -5.58 1968 |  UIW
1874  Summah Hanson             =  -0.50      195  |   -1.08 2516 |   +0.58 1023 |   +1.53 1366 |  UC Irvine
1875  Casey Vyverman            =  -0.50      187  |   -1.24 2608 |   +0.75  894 |   -2.17 1670 |  Western Mich.
1876  Maria Anais Rodriguez     =  -0.50      252  |   -0.77 2254 |   +0.27 1320 |   -1.09 1580 |  Xavier
1877  Skylar Durley             =  -0.50      250  |   -0.00 1560 |   -0.50 2103 |  -13.46 2502 |  Penn St.
1878  Trinity Massenberg        =  -0.50      218  |   -0.14 1690 |   -0.37 1968 |   +1.86 1339 |  George Mason
1879  Charia Smith              =  -0.50      386  |   +1.20  675 |   -1.70 2923 |   -2.26 1679 |  Bradley
1880  Catherine Gilwee          =  -0.50      347  |   +1.51  536 |   -2.01 3023 |   +0.45 1461 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Caitlyn Jones             =  -0.50      473  |   +0.82  896 |   -1.32 2762 |   +7.25  892 |  UCF
1882  Karis Finley              =  -0.51      215  |   -0.78 2268 |   +0.27 1313 |   -3.11 1745 |  Drake
1883  Mason Quinn               =  -0.51      301  |   +0.62 1043 |   -1.13 2634 |   +1.20 1401 |  Boise St.
1884  Taliah Lee                =  -0.51      226  |   +0.01 1540 |   -0.52 2122 |  -10.62 2340 |  Lipscomb
1885  Sienna Papanastasiou-Thom =  -0.51      279  |   +0.86  867 |   -1.38 2786 |   -0.00 1494 |  Vermont
1886  Zaviyana Madison          =  -0.51      207  |   -0.67 2175 |   +0.16 1447 |   -3.74 1803 |  UIW
1887  Inés Sotelo Míguez        =  -0.51      439  |   -0.23 1765 |   -0.28 1878 |   -7.85 2149 |  Stanford
1888  Doyinsola Modesayor Lijir =  -0.51      253  |   +1.63  483 |   -2.15 3057 |   +1.77 1352 |  DePaul
1889  Kendall Barnes            =  -0.52      129  |   -0.36 1908 |   -0.15 1745 |   -6.51 2046 |  Milwaukee
1890  Lucia Moreno              =  -0.52       96  |   -0.72 2221 |   +0.20 1396 |  -15.88 2629 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Makenzie Luehring         =  -0.52      301  |   +0.08 1484 |   -0.60 2202 |  -10.10 2295 |  Oakland
1892  Erin Rodgers              =  -0.53      238  |   -0.38 1927 |   -0.15 1736 |   -5.16 1937 |  Fla. Atlantic
1893  Denver Anderson           =  -0.53      250  |   -0.99 2438 |   +0.46 1125 |   -2.72 1715 |  Southern Utah
1894  Elizabeth Archer          =  -0.53      163  |   +0.54 1099 |   -1.07 2601 |   -9.87 2281 |  American
1895  Faith McCallop            =  -0.53      161  |   -0.37 1910 |   -0.16 1753 |   -7.70 2133 |  Central Ark.
1896  Sarah Deng                =  -0.53      224  |   -1.01 2457 |   +0.47 1111 |   +1.01 1417 |  LMU (CA)
1897  Laura Silva               =  -0.54      280  |   -1.46 2719 |   +0.92  780 |   -5.56 1967 |  Winthrop
1898  Kayanna Cox               =  -0.54      249  |   +0.32 1271 |   -0.86 2438 |   -2.14 1668 |  UIW
1899  Naomi Benson              =  -0.54      136  |   -0.47 2002 |   -0.07 1664 |   +2.39 1296 |  Cincinnati
1900  Isobel Bunyan             =  -0.54      112  |   -1.01 2464 |   +0.47 1116 |   -5.64 1977 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Gracyn Gilliard           =  -0.54      162  |   -0.31 1837 |   -0.24 1824 |  -16.08 2635 |  Stanford
1902  D'Myjah Bolds             =  -0.54      389  |   +1.51  535 |   -2.05 3034 |   +1.34 1383 |  Saint Louis
1903  Jaida Mcdonald            =  -0.54      143  |   -1.06 2502 |   +0.52 1086 |   -8.18 2178 |  Old Dominion
1904  Mia Moore                 =  -0.54      226  |   -1.54 2772 |   +1.00  715 |   -7.08 2085 |  Queens (NC)
1905  SAMIAH.PUCKETT            =  -0.55      100  |   -0.39 1932 |   -0.16 1749 |  -10.67 2344 |  South Carolina St.
1906  Alli Carlson              =  -0.55      265  |   -1.62 2815 |   +1.07  665 |   -2.87 1732 |  Western Mich.
1907  Celena Grant              =  -0.55      227  |   +0.26 1320 |   -0.81 2393 |   -9.76 2275 |  Canisius
1908  Maiesha Washington        =  -0.55      216  |   -1.56 2780 |   +1.00  714 |   +0.19 1480 |  Missouri St.
1909  Katka Sediva              =  -0.56      130  |   -0.86 2326 |   +0.30 1289 |   +3.26 1223 |  Purdue
1910  Torie Sevier              =  -0.56       96  |   +0.10 1456 |   -0.66 2250 |   -6.67 2056 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Keelie O'Hollaren         =  -0.56      383  |   -0.50 2018 |   -0.06 1660 |   -0.58 1529 |  Air Force
1912  Sofia Vitucci             =  -0.56      336  |   +1.52  529 |   -2.08 3042 |   -7.11 2087 |  Canisius
1913  Colleen Phiri             =  -0.56      318  |   -1.08 2517 |   +0.52 1083 |   -5.77 1986 |  Holy Cross
1914  Kayla Washington          =  -0.56      134  |   +0.70  985 |   -1.26 2728 |  -10.15 2301 |  Longwood
1915  Na'Kayjah Holman          =  -0.56      101  |   -0.19 1737 |   -0.38 1978 |  -10.27 2309 |  UT Martin
1916  Kaylee Yarbrough          =  -0.56      270  |   -0.49 2014 |   -0.07 1670 |  -12.02 2429 |  Samford
1917  Mary Gibbons              =  -0.56      311  |   -0.42 1953 |   -0.14 1733 |  -10.08 2293 |  Navy
1918  Khloe Lemon               =  -0.57      246  |   -0.17 1722 |   -0.40 2000 |   +2.93 1252 |  High Point
1919  Aniya Palmer              =  -0.57      151  |   -1.67 2847 |   +1.10  650 |  -14.13 2537 |  Alabama A&M
1920  Bolanle Yussuf            =  -0.57      109  |   -0.93 2391 |   +0.36 1226 |  +11.15  668 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Anna Stromberg            =  -0.57      195  |   -0.35 1891 |   -0.22 1816 |   -9.97 2287 |  NIU
1922  Ashlynn Chlarson          =  -0.57      166  |   -0.45 1983 |   -0.12 1716 |   +1.22 1396 |  Grand Canyon
1923  Kaiya Rain Tucker         =  -0.57      359  |   -0.90 2355 |   +0.32 1265 |   +2.48 1291 |  Siena
1924  Grecia Ferrer Leal        =  -0.58      376  |   -2.18 3042 |   +1.61  373 |   +1.70 1358 |  FIU
1925  Jordyn Dyer               =  -0.58      270  |   -0.25 1778 |   -0.33 1926 |   -7.12 2089 |  Pacific
1926  Amaya Williams            =  -0.58      157  |   +0.02 1538 |   -0.60 2192 |   -2.28 1681 |  UT Arlington
1927  Jadeah Marshall           =  -0.58      116  |   -0.40 1947 |   -0.18 1772 |   -7.52 2116 |  Buffalo
1928  Diamond Hunter            =  -0.59      114  |   -1.21 2588 |   +0.62  996 |  -31.56 3104 |  Southern U.
1929  Indya Davis               =  -0.59      276  |   -1.14 2556 |   +0.55 1054 |  -19.59 2795 |  Central Mich.
1930  Hope Counts               =  -0.59      256  |   -0.04 1596 |   -0.55 2155 |  -11.09 2367 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Maya Chocano              =  -0.60      162  |   -0.73 2223 |   +0.13 1474 |   -2.24 1677 |  Arkansas St.
1932  Zanai Barnett-Gay         =  -0.60      333  |   -0.19 1736 |   -0.41 2020 |   -5.96 2002 |  Navy
1933  Ericka Huggins            =  -0.60      146  |   +0.64 1036 |   -1.24 2712 |   -4.38 1865 |  Northern Colo.
1934  Liv Collins               =  -0.61      124  |   -0.39 1938 |   -0.21 1806 |  -17.05 2682 |  Portland St.
1935  Justine Henry             =  -0.61      376  |   +0.36 1237 |   -0.97 2523 |   -5.45 1961 |  Marist
1936  Crystal Hardy             =  -0.61      121  |   -1.33 2658 |   +0.73  916 |   -8.96 2224 |  N.C. A&T
1937  Monajah Ford              =  -0.61      408  |   -1.61 2808 |   +0.99  721 |   -7.84 2147 |  South Carolina St.
1938  Unique Horton             =  -0.61      277  |   -0.72 2216 |   +0.10 1500 |   -1.20 1595 |  Ga. Southern
1939  Paris Santacaterina       =  -0.62      162  |   -1.45 2715 |   +0.83  835 |   -8.37 2194 |  Central Ark.
1940  Rachel Kaus               =  -0.62      295  |   -0.22 1756 |   -0.40 2007 |   -6.47 2042 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Fernanda Ovalle           =  -0.62      347  |   -0.22 1754 |   -0.40 2013 |  -10.61 2338 |  Eastern Mich.
1942  Sidney Quinn              =  -0.62      104  |   -0.48 2004 |   -0.14 1735 |  -10.95 2358 |  Navy
1943  Amy Kurkowski             =  -0.62      273  |   -0.52 2045 |   -0.10 1696 |   -6.40 2036 |  North Ala.
1944  Mahaila Harrison          =  -0.62      329  |   +0.26 1317 |   -0.89 2461 |   -8.04 2166 |  Nevada
1945  Riley Stack               =  -0.62      296  |   +1.27  640 |   -1.90 2991 |   -5.13 1931 |  Old Dominion
1946  Channing Williams         =  -0.62      211  |   -0.98 2430 |   +0.36 1233 |  -20.95 2842 |  Delaware St.
1947  Grace Koepke              =  -0.62      149  |   -0.95 2406 |   +0.33 1258 |  -11.56 2402 |  American
1948  Sophie Lentfer            =  -0.63      235  |   -0.89 2353 |   +0.26 1330 |   -3.32 1760 |  UC Davis
1949  Payton Montgomery         =  -0.63      100  |   -0.32 1851 |   -0.31 1908 |   -7.67 2129 |  Pacific
1950  Shaena Brew               =  -0.64      323  |   +0.55 1092 |   -1.18 2673 |   -9.87 2282 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Lola Bond                 =  -0.64      104  |   +0.05 1510 |   -0.68 2269 |   -4.23 1847 |  Western Ky.
1952  Chloe Vasquez             =  -0.64      381  |   -0.49 2012 |   -0.15 1739 |   -0.44 1523 |  Iona
1953  Brianna Byars             =  -0.64      502  |   +0.25 1329 |   -0.89 2464 |   +0.85 1428 |  Georgetown
1954  Marley Long               =  -0.64      183  |   -0.29 1826 |   -0.35 1942 |   -1.12 1582 |  William & Mary
1955  Denver Carlton            =  -0.64      210  |   -0.56 2079 |   -0.08 1673 |   +0.66 1444 |  William & Mary
1956  Ryiah Wilson              =  -0.64      179  |   -1.52 2763 |   +0.88  806 |   -7.29 2100 |  Winthrop
1957  Saniya Jackson            =  -0.64      340  |   +1.44  559 |   -2.08 3043 |   -8.06 2170 |  Troy
1958  Harisa Mehmedovic         =  -0.64       99  |   -1.00 2449 |   +0.36 1235 |  -16.17 2642 |  UC Riverside
1959  MELONEY.THAMES            =  -0.65      287  |   -0.29 1821 |   -0.35 1951 |   +5.07 1072 |  Southern Miss.
1960  Aubree Hupp               =  -0.65      289  |   +0.21 1365 |   -0.86 2441 |   -7.88 2151 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Ineivi Plata              =  -0.65      209  |   -0.43 1959 |   -0.22 1817 |  -17.70 2711 |  Saint Peter's
1962  Haley Walker              =  -0.65      113  |   -0.46 1989 |   -0.20 1786 |   -4.93 1917 |  Fla. Atlantic
1963  Ava Marr                  =  -0.66      266  |   +0.35 1249 |   -1.01 2551 |  +10.26  711 |  Fresno St.
1964  NiYonna Asbelle           =  -0.66      351  |   -0.51 2037 |   -0.15 1741 |  -13.62 2510 |  UNC Asheville
1965  Preslee Hartsock          =  -0.66      292  |   -0.10 1646 |   -0.57 2164 |  -11.05 2362 |  Oral Roberts
1966  Dylan Philip              =  -0.66      149  |   -0.97 2421 |   +0.31 1277 |   -7.55 2119 |  Montana St.
1967  Breaunna Ward             =  -0.67      156  |   -1.33 2656 |   +0.66  962 |   -1.19 1594 |  FIU
1968  Mia Gestosani             =  -0.67      337  |   -1.41 2699 |   +0.74  904 |   +3.60 1200 |  NJIT
1969  Eunicia Salgado           =  -0.67      344  |   +0.16 1411 |   -0.83 2413 |   +3.29 1221 |  Boston College
1970  Silvia Gonzalez           =  -0.67      334  |   -0.07 1622 |   -0.60 2201 |   -0.79 1552 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Yves Cox                  =  -0.68      152  |   -0.26 1792 |   -0.41 2024 |   -9.07 2226 |  N.C. A&T
1972  Jelena Savic              =  -0.68      213  |   -0.92 2376 |   +0.24 1349 |   +3.08 1235 |  Sacramento St.
1973  Asia Patin                =  -0.68      127  |   -1.69 2860 |   +1.02  699 |   -1.05 1577 |  Coastal Carolina
1974  Carla Viegas              =  -0.68      403  |   +0.25 1330 |   -0.93 2490 |   +1.69 1360 |  Duquesne
1975  Alexica Murphy            =  -0.68      231  |   +0.49 1135 |   -1.17 2661 |   -8.21 2180 |  South Carolina St.
1976  Anaya Harris              =  -0.68      162  |   -0.14 1693 |   -0.54 2145 |   -3.77 1808 |  Marshall
1977  Tessa Towers              =  -0.69      272  |   +0.46 1157 |   -1.14 2644 |   -7.00 2080 |  Ball St.
1978  Alexis Riggs              =  -0.69      138  |   -0.65 2153 |   -0.04 1640 |   -3.11 1746 |  VCU
1979  Kyra Perkins              =  -0.69      248  |   +0.25 1332 |   -0.94 2505 |   +0.33 1474 |  Ga. Southern
1980  Victoria Rivera           =  -0.69      212  |   -1.28 2629 |   +0.58 1025 |  -10.95 2359 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Reese Downey              =  -0.70      393  |   -1.67 2851 |   +0.98  732 |   -8.30 2187 |  FDU
1982  Stephany Goncalves        =  -0.70      221  |   -0.70 2200 |   +0.00 1595 |   -6.49 2043 |  Tarleton St.
1983  Erica Finney              =  -0.70      188  |   +0.94  815 |   -1.64 2904 |   +0.03 1491 |  LMU (CA)
1984  MADDIE.LEACH              =  -0.70      180  |   -0.09 1637 |   -0.61 2209 |   +5.85 1011 |  James Madison
1985  Mirembe Twehamye Montanan =  -0.71      303  |   +0.78  926 |   -1.49 2841 |  -14.37 2549 |  Utah St.
1986  Milee Smith               =  -0.71      194  |   -0.32 1853 |   -0.39 1994 |   +4.46 1130 |  Dayton
1987  Layla Gold                =  -0.71      231  |   -0.48 2006 |   -0.23 1821 |  -12.15 2436 |  Oakland
1988  Maeve McErlane            =  -0.71      111  |   -0.99 2437 |   +0.27 1314 |   +5.82 1016 |  Colorado
1989  Brooklin Dailey           =  -0.71      347  |   -0.68 2185 |   -0.03 1635 |   -3.26 1756 |  Drake
1990  Cherish Haywood           =  -0.71      251  |   -1.09 2526 |   +0.38 1208 |   -5.77 1988 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Grace O'Gara              =  -0.71      383  |   +0.48 1145 |   -1.19 2678 |   +1.33 1385 |  West Ga.
1992  Emilia Dannebauer         =  -0.71       98  |   -0.18 1733 |   -0.53 2135 |   -3.74 1805 |  UAB
1993  Sydney-James Desroches    =  -0.72      263  |   -1.11 2534 |   +0.39 1200 |   -0.14 1500 |  ETSU
1994  Aniya Hubbard             =  -0.72      364  |   -0.08 1629 |   -0.64 2232 |   -7.24 2096 |  Troy
1995  Genevive Wedemeyer        =  -0.72      235  |   -0.37 1922 |   -0.35 1941 |   +4.06 1156 |  Bryant
1996  Camille Wiley             =  -0.72      118  |   -1.00 2455 |   +0.28 1305 |  -24.18 2945 |  LIU
1997  Erin Sellers              =  -0.72      145  |   -0.36 1907 |   -0.36 1954 |   -4.81 1908 |  Seattle U
1998  Skyla Tuthill             =  -0.72      334  |   -0.46 1995 |   -0.25 1848 |   -6.42 2038 |  Fla. Atlantic
1999  Sierra Carson             =  -0.72      170  |   -1.26 2622 |   +0.54 1066 |   -1.37 1608 |  Dartmouth
2000  Jocelyn Tate              =  -0.72      222  |   -1.03 2483 |   +0.31 1283 |  -29.76 3081 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Nina Horvath              =  -0.73      156  |   -1.10 2529 |   +0.37 1216 |   -4.63 1895 |  East Texas A&M
2002  Leah West                 =  -0.73       99  |   +0.52 1117 |   -1.24 2718 |  -15.31 2610 |  Belmont
2003  Aisha Dabo                =  -0.73      144  |   -0.54 2057 |   -0.19 1785 |   -3.34 1763 |  Drexel
2004  Carolina Williams         =  -0.74      268  |   -1.06 2503 |   +0.32 1268 |   +2.88 1255 |  New Hampshire
2005  Amani Williams            =  -0.74      103  |   -0.67 2177 |   -0.06 1661 |  -11.15 2376 |  ULM
2006  Kam'Ren Rhodes            =  -0.74      144  |   +0.22 1361 |   -0.95 2512 |  -11.00 2361 |  Akron
2007  Madison Williams          =  -0.74      182  |   +0.35 1247 |   -1.09 2613 |   -4.30 1858 |  UIW
2008  Mya Jones                 =  -0.74      213  |   +0.54 1103 |   -1.28 2739 |   +0.35 1473 |  West Ga.
2009  Kinley Paterson           =  -0.74      170  |   +0.08 1480 |   -0.82 2405 |   -0.84 1556 |  USC Upstate
2010  Keandra Koorits           =  -0.74      201  |   +0.08 1485 |   -0.82 2403 |   +0.58 1450 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Terryauna Griffin         =  -0.74       96  |   -0.85 2322 |   +0.10 1498 |   -4.60 1890 |  UAB
2012  Leyla Minor               =  -0.75      253  |   -0.57 2083 |   -0.18 1769 |   -4.56 1886 |  UNC Greensboro
2013  Carol Silva               =  -0.75      274  |   -0.24 1772 |   -0.50 2108 |   -2.55 1699 |  Bowling Green
2014  Amelia Hobson             =  -0.75      263  |   +0.89  852 |   -1.63 2902 |   -6.07 2012 |  FGCU
2015  Amaya Lacy                =  -0.75      103  |   -0.78 2273 |   +0.03 1562 |   -5.37 1956 |  Wichita St.
2016  Malvina Haziri            =  -0.75      216  |   -0.15 1700 |   -0.60 2200 |   -7.50 2111 |  Washington St.
2017  Lexi Sepulveda            =  -0.75      220  |   -0.04 1590 |   -0.71 2298 |   -9.44 2249 |  Southern Ind.
2018  Madison Ruff              =  -0.75      279  |   -1.43 2709 |   +0.68  953 |   -6.02 2007 |  Winthrop
2019  Laura Hauge               =  -0.75      211  |   -0.27 1795 |   -0.49 2094 |   -2.03 1663 |  St. Thomas (MN)
2020  McKenna Johnson           =  -0.76      109  |   -1.31 2648 |   +0.55 1059 |   -6.74 2063 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Liv Yergensen             =  -0.76      207  |   -1.58 2793 |   +0.81  848 |   -6.46 2040 |  Pacific
2022  Teyahna Bond              =  -0.77      179  |   +0.22 1355 |   -0.99 2539 |  -11.40 2388 |  Hawaii
2023  Zeynep Ozel               =  -0.77      350  |   -0.18 1730 |   -0.59 2187 |   -3.88 1820 |  Dartmouth
2024  Eva DeChent               =  -0.77      300  |   -0.45 1985 |   -0.32 1917 |   +0.11 1485 |  San Diego St.
2025  Michaela Hodge            =  -0.77       96  |   -0.30 1828 |   -0.48 2080 |   -6.27 2025 |  Hofstra
2026  Maeva Fotsa               =  -0.77      118  |   -0.29 1819 |   -0.48 2086 |   -9.49 2252 |  Robert Morris
2027  Savannah McGowan          =  -0.77      133  |   -0.33 1858 |   -0.44 2056 |   -5.62 1973 |  St. Thomas (MN)
2028  Norah Gessert             =  -0.77      205  |   -0.40 1942 |   -0.38 1980 |   -4.54 1883 |  Creighton
2029  Laura Molnárová           =  -0.78      119  |   +0.17 1402 |   -0.95 2508 |  -18.93 2766 |  LIU
2030  Aiyanna Culver            =  -0.78      117  |   +0.10 1454 |   -0.88 2459 |   -7.85 2150 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Kenaya Klintman           =  -0.78      352  |   -0.49 2016 |   -0.29 1880 |  -12.82 2470 |  Georgia St.
2032  Anika Hyland              =  -0.78      157  |   -1.09 2524 |   +0.31 1278 |   -8.02 2163 |  SFA
2033  Tiarna Chambers-Desmond   =  -0.78      159  |   -0.73 2225 |   -0.05 1652 |   -5.35 1955 |  UNC Greensboro
2034  Mearah Whitehead          =  -0.78      343  |   +0.35 1248 |   -1.13 2637 |   -9.08 2227 |  Wofford
2035  Drew Alexander            =  -0.79      113  |   -0.14 1691 |   -0.65 2242 |  -12.75 2467 |  N.C. A&T
2036  Mylea Monahan             =  -0.79      377  |   -1.03 2480 |   +0.24 1351 |   -3.69 1800 |  Drake
2037  Promise Njoku             =  -0.79      139  |   -1.65 2829 |   +0.86  815 |   +3.05 1237 |  UNCW
2038  Maxine Sutisna            =  -0.79      126  |   -0.08 1624 |   -0.71 2292 |   -4.73 1901 |  Cal St. Fullerton
2039  Gabriella Morales         =  -0.79      120  |   -0.37 1925 |   -0.41 2026 |  -10.36 2320 |  Jacksonville St.
2040  Sophia Pearl              =  -0.79      329  |   +0.33 1266 |   -1.12 2628 |   +6.81  939 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Sa'Mahn Johnson           =  -0.79      296  |   -0.10 1654 |   -0.69 2278 |   -8.60 2203 |  NIU
2042  Otaifo Esenabhalu         =  -0.80      220  |   -0.97 2418 |   +0.17 1428 |   +1.19 1402 |  North Texas
2043  Jada Cook                 =  -0.80      190  |   +0.01 1543 |   -0.81 2389 |   -1.16 1589 |  Stony Brook
2044  Tianna Knighton           =  -0.80      129  |   +0.37 1228 |   -1.17 2660 |  -22.30 2896 |  Northern Ariz.
2045  Jada Leonard              =  -0.80      190  |   -0.85 2319 |   +0.04 1555 |   -7.54 2118 |  Youngstown St.
2046  Madison Austin            =  -0.80      146  |   +0.19 1380 |   -1.00 2545 |   +2.46 1292 |  Illinois St.
2047  Jenna Hopp                =  -0.81      197  |   -0.32 1854 |   -0.48 2089 |   -0.67 1541 |  South Dakota
2048  Avery Cooper              =  -0.81      106  |   -0.13 1680 |   -0.68 2265 |   -8.00 2162 |  Creighton
2049  Akilah Shelton            =  -0.81      219  |   -1.55 2774 |   +0.74  908 |   -3.16 1752 |  Bethune-Cookman
2050  Shakirah Edwards          =  -0.81      301  |   -1.11 2535 |   +0.29 1297 |   -8.06 2172 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Karris Allen              =  -0.81      318  |   +0.24 1341 |   -1.05 2582 |  -14.76 2579 |  Southeast Mo. St.
2052  Taylor Smith              =  -0.82      303  |   -0.00 1563 |   -0.82 2397 |   -0.70 1542 |  Gonzaga
2053  LAKIARA ALEXANDER         =  -0.83      302  |   -0.33 1862 |   -0.50 2105 |  -10.46 2328 |  Tennessee St.
2054  Emory Klatt               =  -0.83      242  |   +0.53 1109 |   -1.36 2782 |  -11.86 2419 |  Kent St.
2055  Savanna Jones             =  -0.83      179  |   -0.62 2125 |   -0.22 1813 |   +1.74 1355 |  Seton Hall
2056  Dahni Suggs               =  -0.83      123  |   -0.81 2296 |   -0.02 1623 |  -16.43 2651 |  Norfolk St.
2057  Alena Fusetti             =  -0.84      231  |   -0.36 1902 |   -0.47 2079 |   -7.59 2124 |  Mercyhurst
2058  Millie Perry              =  -0.84      150  |   -0.00 1558 |   -0.84 2419 |   -5.13 1932 |  Rider
2059  Kodee Williams-Sefo       =  -0.84      157  |   -0.97 2416 |   +0.13 1478 |   -0.30 1511 |  Xavier
2060  Christina Liggio          =  -0.85      168  |   -1.13 2546 |   +0.28 1304 |   -8.29 2185 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Samari Bankhead           =  -0.85      256  |   +1.46  552 |   -2.30 3096 |   -2.84 1727 |  Seton Hall
2062  Destiny Robinson          =  -0.85      159  |   -0.46 1992 |   -0.39 1996 |   -4.21 1845 |  Toledo
2063  Yaiza Paredes Diaz        =  -0.85      151  |   -1.16 2565 |   +0.31 1279 |   +3.30 1218 |  Southern Ill.
2064  Valencia Fontenelle-Posso =  -0.86      251  |   -0.59 2097 |   -0.27 1867 |  -13.57 2506 |  McNeese
2065  Braylee Winfrey           =  -0.86      301  |   +0.07 1490 |   -0.93 2491 |   -6.13 2016 |  SFA
2066  Camiah Muldrow            =  -0.86      116  |   +0.16 1410 |   -1.02 2564 |   -7.25 2098 |  App State
2067  Nuria Ausaverri           =  -0.86      112  |   -0.24 1771 |   -0.62 2218 |   +1.18 1403 |  Boston College
2068  Gabby Scott               =  -0.86      121  |   +0.47 1154 |   -1.33 2767 |   -4.26 1850 |  UMBC
2069  Finley van Bree           =  -0.87      168  |   -0.82 2303 |   -0.05 1644 |   +0.45 1463 |  Western Caro.
2070  Nia Chima                 =  -0.87      260  |   -1.08 2512 |   +0.21 1389 |   -1.37 1607 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Laila Tull                =  -0.87      177  |   -0.87 2340 |   +0.01 1592 |  -17.35 2693 |  Gardner-Webb
2072  Ari Turla                 =  -0.87      101  |   +0.04 1514 |   -0.91 2481 |  -11.10 2371 |  FGCU
2073  Reagan Sipla              =  -0.87      292  |   -0.46 1990 |   -0.41 2017 |   -6.18 2019 |  IU Indy
2074  Jenna Twedt               =  -0.87      230  |   +0.58 1069 |   -1.45 2823 |  -14.43 2555 |  UNI
2075  Kennedi Alexander         =  -0.87      264  |   -0.10 1650 |   -0.77 2347 |   -6.34 2032 |  Lamar University
2076  Karma Wynn                =  -0.88      221  |   -0.51 2036 |   -0.36 1967 |  -13.62 2508 |  Northwestern St.
2077  Milagros Morell           =  -0.88      218  |   +0.06 1497 |   -0.94 2502 |  -10.16 2303 |  Oakland
2078  Tyja Beans                =  -0.88      140  |   +0.18 1396 |   -1.06 2588 |   -9.55 2258 |  Col. of Charleston
2079  Micaela Carter            =  -0.88      393  |   +0.35 1251 |   -1.23 2705 |   -9.57 2261 |  Kansas City
2080  Hayden Hearst             =  -0.88      112  |   +0.24 1337 |   -1.12 2630 |  +10.28  710 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Jaidyn Elam               =  -0.88      117  |   -0.88 2347 |   +0.00 1593 |   -3.82 1812 |  Arkansas St.
2082  Callie Levin              =  -0.88      312  |   +0.93  821 |   -1.81 2959 |  -12.43 2451 |  UNI
2083  Sa'lah Hemingway          =  -0.88      256  |   -0.17 1723 |   -0.71 2293 |   -5.51 1966 |  Howard
2084  Emma Bryant               =  -0.88      118  |   -2.04 3002 |   +1.15  612 |   -4.58 1888 |  Idaho St.
2085  Trinity Jones             =  -0.89      147  |   +0.01 1544 |   -0.90 2471 |   -2.90 1734 |  Cornell
2086  Teriyah McFadden          =  -0.89      287  |   -1.82 2919 |   +0.93  771 |  -12.05 2433 |  LIU
2087  Anaya Karriem             =  -0.89      184  |   -0.78 2272 |   -0.11 1705 |   -9.56 2259 |  N.C. A&T
2088  Johlana Tatum             =  -0.90      166  |   -1.30 2646 |   +0.41 1179 |  -20.17 2814 |  Grambling
2089  Cristina Osazuwa          =  -0.90      174  |   -0.65 2151 |   -0.25 1840 |   +4.96 1085 |  Kansas St.
2090  Aidan Langley             =  -0.90      244  |   -0.82 2300 |   -0.08 1681 |   -7.37 2104 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kendal Brueggen           =  -0.90      196  |   -0.48 2005 |   -0.43 2039 |   +0.28 1476 |  Missouri St.
2092  Mame Kane                 =  -0.90      162  |   -1.13 2545 |   +0.23 1367 |  -28.16 3053 |  Texas Southern
2093  Madison Ayers             =  -0.90      266  |   -0.26 1788 |   -0.64 2237 |  -14.99 2592 |  Southeast Mo. St.
2094  Audrey Shields            =  -0.90      146  |   -0.40 1949 |   -0.50 2107 |   -8.06 2171 |  Providence
2095  Lilah Turnbull            =  -0.91      226  |   -1.85 2934 |   +0.94  760 |  -21.42 2860 |  Central Mich.
2096  JoJo Nworie               =  -0.91      218  |   -0.66 2163 |   -0.25 1838 |  -11.66 2409 |  Pacific
2097  Emilie Beggs              =  -0.91      100  |   +0.38 1213 |   -1.29 2750 |   +0.41 1467 |  San Francisco
2098  Giselle Grant             =  -0.91      162  |   -1.79 2907 |   +0.88  803 |   -4.74 1902 |  Iona
2099  Anja Djukic               =  -0.91      245  |   -0.74 2229 |   -0.17 1762 |   -4.07 1832 |  Coastal Carolina
2100  Madyson Elliott           =  -0.91      190  |   -0.10 1653 |   -0.81 2390 |  -11.54 2400 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Erica King                =  -0.91      263  |   -0.42 1952 |   -0.50 2100 |   -6.83 2071 |  Youngstown St.
2102  Janna Vogelaar            =  -0.91      281  |   -0.43 1958 |   -0.49 2093 |   -6.04 2009 |  Col. of Charleston
2103  Abigail Holtman           =  -0.91      320  |   -0.82 2306 |   -0.09 1690 |   -0.81 1554 |  Mercer
2104  Jasmine Mckay             =  -0.92      248  |   -0.99 2441 |   +0.07 1528 |   -9.96 2286 |  New Haven
2105  Nika Lokica               =  -0.92      365  |   +0.67 1011 |   -1.58 2887 |   -1.41 1613 |  Purdue Fort Wayne
2106  Rania Curry               =  -0.92      161  |   -0.54 2061 |   -0.38 1979 |   -9.78 2278 |  N.C. A&T
2107  KP Parr                   =  -0.92       99  |   -0.29 1822 |   -0.63 2225 |  -31.33 3101 |  Northwestern St.
2108  Alena Cofield             =  -0.92      147  |   -0.33 1864 |   -0.59 2180 |   -5.79 1989 |  Rider
2109  Amiyah Donaldson          =  -0.92      131  |   -1.58 2790 |   +0.66  966 |   -8.18 2177 |  Hampton
2110  Jayla Williams            =  -0.92      149  |   -1.65 2832 |   +0.73  913 |   -7.69 2131 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Mallory McQuietor         =  -0.92      268  |   -0.14 1694 |   -0.78 2352 |  -13.34 2495 |  Denver
2112  Lucy Aherne               =  -0.92      133  |   -0.55 2068 |   -0.37 1973 |  -14.37 2548 |  Saint Mary's (CA)
2113  Esther Kursite            =  -0.92      216  |   -0.91 2362 |   -0.02 1612 |  -14.50 2560 |  South Alabama
2114  Olivia Vick               =  -0.93      142  |   +0.55 1086 |   -1.48 2835 |  -13.85 2523 |  Merrimack
2115  Alanna Tatum              =  -0.93      138  |   -0.75 2240 |   -0.18 1768 |   -4.38 1866 |  ETSU
2116  Zyriah Price              =  -0.93      151  |   -0.09 1635 |   -0.84 2424 |   -8.78 2216 |  Hawaii
2117  Danielle Bennett          =  -0.93      157  |   -0.50 2024 |   -0.43 2041 |   -4.18 1842 |  Nicholls
2118  Grace O'Sullivan          =  -0.93      318  |   +0.39 1197 |   -1.32 2761 |   +1.63 1364 |  Princeton
2119  Kourtney Grossman         =  -0.93      284  |   -0.88 2346 |   -0.05 1650 |   +4.61 1115 |  Eastern Wash.
2120  Celaine Ricco             =  -0.94      127  |   -1.03 2485 |   +0.09 1510 |   +8.58  808 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  April Edwards             =  -0.94      208  |   -0.37 1919 |   -0.57 2168 |   -4.51 1880 |  Howard
2122  Brooklyn Fely             =  -0.94      296  |   -0.08 1627 |   -0.86 2440 |   -3.37 1767 |  Southern Utah
2123  Angelina Pelayo           =  -0.94      169  |   -0.59 2103 |   -0.35 1949 |  -11.25 2381 |  Wofford
2124  Caydence Hadley           =  -0.94      354  |   +0.50 1125 |   -1.45 2822 |   +2.36 1299 |  Siena
2125  Camryn O'Neil             =  -0.94      225  |   -0.65 2156 |   -0.29 1885 |  -15.25 2607 |  Jackson St.
2126  Ella Kreuzer              =  -0.94      228  |   -0.06 1617 |   -0.88 2458 |   -5.40 1957 |  Bucknell
2127  Maddie Fitzpatrick        =  -0.95      383  |   -0.63 2137 |   -0.32 1916 |   -8.60 2202 |  Maine
2128  Ta'Niyah Davis            =  -0.95      140  |   +0.21 1368 |   -1.16 2657 |   -7.20 2094 |  Arkansas St.
2129  Brooke Murrell            =  -0.95      269  |   -0.98 2428 |   +0.02 1573 |  -14.34 2547 |  Denver
2130  Sira Diarra               =  -0.96      103  |   -1.00 2452 |   +0.04 1553 |   -6.02 2006 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Alex Brown                =  -0.96      137  |   -1.19 2576 |   +0.23 1363 |   -1.03 1574 |  Stony Brook
2132  Carly Sweazie             =  -0.96      119  |   -0.53 2050 |   -0.43 2040 |   -2.85 1729 |  NJIT
2133  MG Talle                  =  -0.97      308  |   -0.77 2258 |   -0.20 1791 |   +1.84 1342 |  Dayton
2134  Nevaeh Wingate            =  -0.97      211  |   -2.29 3070 |   +1.31  515 |  -11.88 2420 |  NIU
2135  Na-kyah Williams          =  -0.97      239  |   -1.18 2575 |   +0.21 1391 |  -11.08 2366 |  Central Conn. St.
2136  T'yana Todd               =  -0.98      299  |   +0.27 1311 |   -1.24 2715 |   +0.72 1436 |  Grand Canyon
2137  Peyton Hoblock            =  -0.98      187  |   -0.98 2432 |   +0.01 1591 |   -5.33 1953 |  Dartmouth
2138  Petra Bozan               =  -0.98      351  |   +0.05 1511 |   -1.02 2566 |  -14.53 2562 |  Penn St.
2139  Alanna Neale              =  -0.98      317  |   +0.34 1258 |   -1.32 2759 |   -0.71 1544 |  Seattle U
2140  Lucia Sotelo Miguez       =  -0.98      106  |   -1.16 2561 |   +0.18 1426 |   -5.60 1969 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Ava Markowski             =  -0.98      282  |   -0.10 1644 |   -0.89 2462 |  -11.81 2416 |  Omaha
2142  Olivia Tredrea            =  -0.98      153  |   -0.32 1846 |   -0.66 2255 |   -7.13 2090 |  North Ala.
2143  Ema Karim                 =  -0.98      240  |   -0.35 1887 |   -0.63 2230 |   -2.75 1717 |  Hofstra
2144  Stephie Salumu            =  -0.98      254  |   -1.55 2775 |   +0.56 1046 |  -16.16 2641 |  Northwestern St.
2145  Karis Thomas              =  -0.99      258  |   -0.14 1695 |   -0.84 2426 |   -2.00 1659 |  Purdue Fort Wayne
2146  Kira-May Filemu           =  -0.99      217  |   -0.59 2099 |   -0.40 2005 |   -6.70 2058 |  CSUN
2147  Sravya Janapati           =  -0.99      154  |   -0.33 1868 |   -0.65 2245 |   -7.35 2102 |  Brown
2148  Mariyah Brown             =  -0.99      120  |   -0.13 1679 |   -0.86 2442 |  -17.04 2681 |  Jacksonville
2149  Ruth Banjoko              =  -0.99      195  |   +0.06 1499 |   -1.05 2580 |  -18.91 2763 |  Ark.-Pine Bluff
2150  Va'Nyah Otey              =  -0.99      205  |   -0.59 2100 |   -0.40 2008 |  -12.61 2460 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Nadia Bernard             =  -0.99      155  |   -0.79 2275 |   -0.21 1798 |   -7.74 2137 |  CSUN
2152  Maria Serrano             =  -0.99      225  |   -1.36 2673 |   +0.37 1220 |  -22.39 2902 |  Evansville
2153  Keshia Vitalicio          =  -0.99      113  |   -0.42 1957 |   -0.57 2166 |   -7.21 2095 |  Lehigh
2154  Maci Hess                 =  -1.00       96  |   -1.27 2628 |   +0.28 1311 |  -14.97 2591 |  Utah Tech
2155  Nicole Melious            =  -1.00      382  |   +1.01  775 |   -2.01 3024 |   +2.01 1329 |  Siena
2156  Da'Brya Clark             =  -1.00      216  |   -1.01 2466 |   +0.01 1586 |   -2.67 1710 |  Charlotte
2157  Shanaii Gamble            =  -1.01      292  |   -0.67 2172 |   -0.34 1936 |  -19.70 2800 |  Coppin St.
2158  Jovana Spasovski          =  -1.01      179  |   -0.93 2382 |   -0.08 1674 |   -9.24 2237 |  Tarleton St.
2159  Elauni Bennett            =  -1.01      302  |   +0.34 1257 |   -1.35 2777 |  -11.12 2372 |  Kansas City
2160  Cam Ward                  =  -1.01      279  |   +0.54 1096 |   -1.55 2873 |   -7.58 2123 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Anilys Rolon              =  -1.01      230  |   -0.66 2164 |   -0.35 1943 |   -6.79 2068 |  Col. of Charleston
2162  Kelian Cedano             =  -1.01      235  |   -0.32 1847 |   -0.69 2279 |   -4.61 1892 |  Hofstra
2163  Ophir Weintraub           =  -1.01      171  |   -1.73 2879 |   +0.71  923 |  -16.59 2663 |  FDU
2164  Hildur Gunnsteinsdóttir   =  -1.02      258  |   -0.42 1954 |   -0.59 2186 |   -6.90 2076 |  Boston U.
2165  Taylor Ross               =  -1.02      207  |   +0.30 1281 |   -1.32 2764 |   -7.51 2115 |  UTSA
2166  Dagny Slomack             =  -1.02      182  |   -0.37 1916 |   -0.65 2241 |   +2.77 1267 |  UMBC
2167  Alondra Lizama            =  -1.02      117  |   +0.04 1512 |   -1.06 2596 |  -20.81 2836 |  Northern Ariz.
2168  Jazlyn Powell             =  -1.02      118  |   -0.62 2135 |   -0.39 1997 |  -14.08 2534 |  Lindenwood
2169  Naomi Wilson              =  -1.02       95  |   -1.98 2986 |   +0.95  749 |  -25.85 2999 |  Merrimack
2170  Brooklyn Vaughn           =  -1.02      335  |   +0.14 1422 |   -1.16 2656 |   -8.84 2220 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Erika Mace                =  -1.02      363  |   -0.64 2150 |   -0.38 1981 |   -8.81 2217 |  San Jose St.
2172  Madison Bob               =  -1.02      255  |   -0.09 1633 |   -0.94 2504 |   +0.35 1471 |  George Mason
2173  Ify Nwaobi                =  -1.03      248  |   -0.94 2394 |   -0.09 1689 |   -6.97 2078 |  Liberty
2174  Chloe Chard Peloquin      =  -1.03      142  |   -0.61 2121 |   -0.42 2038 |  -19.84 2807 |  UT Martin
2175  Dylan Swindle             =  -1.03      325  |   +0.30 1283 |   -1.33 2774 |   -4.42 1870 |  Cal St. Fullerton
2176  Tatiana Collazo           =  -1.03      186  |   -1.68 2852 |   +0.64  976 |   -4.78 1904 |  UTEP
2177  Lexi Carnegie             =  -1.03      195  |   -0.17 1719 |   -0.87 2448 |   +2.02 1326 |  Monmouth
2178  Mya Moore                 =  -1.04      148  |   -0.97 2414 |   -0.07 1666 |   -3.51 1785 |  Xavier
2179  Gentry Baldwin            =  -1.04      417  |   +0.02 1537 |   -1.05 2586 |  -12.68 2462 |  Oral Roberts
2180  Maddie Heiss              =  -1.04      349  |   -0.13 1687 |   -0.91 2482 |  -10.16 2302 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Alejandra Rioja           =  -1.04      180  |   +0.46 1159 |   -1.50 2849 |  -17.80 2720 |  Niagara
2182  Sanyiah Littlejohn        =  -1.04      142  |   -0.36 1899 |   -0.69 2274 |  -11.27 2383 |  Delaware
2183  Jade Crook                =  -1.05      239  |   -0.30 1827 |   -0.75 2326 |   +6.66  946 |  Colorado
2184  Jada Mills                =  -1.05      137  |   -0.94 2393 |   -0.11 1703 |  -19.27 2779 |  Saint Peter's
2185  Frances Anyakudo          =  -1.05       98  |   -0.80 2289 |   -0.25 1843 |  -30.69 3094 |  Alcorn
2186  Elizaveta Filchagina      =  -1.05      112  |   -0.26 1793 |   -0.79 2367 |  -12.00 2427 |  Washington St.
2187  Addison Godby             =  -1.06      249  |   -1.90 2953 |   +0.84  830 |  -15.67 2619 |  Stetson
2188  Kaylani Polk              =  -1.06      195  |   -0.27 1800 |   -0.79 2361 |  -15.98 2631 |  UC Riverside
2189  Monica Williams           =  -1.06      199  |   -2.07 3014 |   +1.01  706 |   -6.64 2055 |  Ohio
2190  Ryann Jennings            =  -1.06      307  |   +0.13 1429 |   -1.19 2679 |   -7.28 2099 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Tegan Young               =  -1.06      180  |   -0.86 2331 |   -0.20 1795 |   -7.78 2143 |  UC Davis
2192  Jamiria Jones             =  -1.07      290  |   -1.47 2727 |   +0.40 1184 |   -0.97 1568 |  Ga. Southern
2193  Fantasia James            =  -1.07      217  |   -1.24 2606 |   +0.17 1434 |   -3.02 1741 |  FIU
2194  Lauren Wright             =  -1.07      185  |   -0.81 2299 |   -0.26 1854 |   -9.65 2267 |  American
2195  Alanah Pooler             =  -1.08      223  |   -0.78 2265 |   -0.30 1892 |  -11.16 2378 |  Alabama St.
2196  Jermesha Frierson         =  -1.08      341  |   -0.95 2399 |   -0.13 1723 |   -2.03 1662 |  Arkansas St.
2197  Faith Walker              =  -1.08      189  |   -0.29 1813 |   -0.79 2371 |   -8.49 2196 |  Ball St.
2198  Zamyra Goode              =  -1.08      119  |   -0.17 1721 |   -0.91 2485 |   -7.55 2121 |  North Ala.
2199  Danielle Cameron          =  -1.08      291  |   -0.46 1996 |   -0.62 2215 |   -5.98 2004 |  Youngstown St.
2200  Angela Le Faou            =  -1.09      234  |   -0.17 1720 |   -0.92 2487 |  -11.28 2384 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Zhen Verburgt             =  -1.09      261  |   -0.88 2342 |   -0.21 1805 |   -8.70 2211 |  Ball St.
2202  Norah Clark               =  -1.09      310  |   -0.97 2420 |   -0.12 1710 |  -13.81 2521 |  Wyoming
2203  Aaryn Battle              =  -1.09      249  |   -1.55 2777 |   +0.45 1128 |   -8.44 2195 |  Hampton
2204  Shaneka Campbell          =  -1.09      100  |   +0.38 1218 |   -1.47 2834 |   -1.55 1624 |  Richmond
2205  Jasmine Davis             =  -1.09      261  |   -0.50 2023 |   -0.59 2190 |  -18.19 2734 |  Ark.-Pine Bluff
2206  Ayianna Johnson           =  -1.10      157  |   -0.23 1769 |   -0.87 2449 |   +4.69 1110 |  Arkansas
2207  Cristina Jones            =  -1.10      354  |   +0.23 1348 |   -1.33 2772 |   -0.13 1499 |  Seattle U
2208  Taylor Derkack            =  -1.10      159  |   -0.33 1866 |   -0.77 2342 |   -4.89 1912 |  Massachusetts
2209  Lisa Thompson             =  -1.10      212  |   -0.29 1816 |   -0.82 2394 |  -16.52 2658 |  Utah St.
2210  Helena Keane              =  -1.11      142  |   -1.09 2522 |   -0.02 1618 |   -0.20 1504 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ashari Cassell            =  -1.11      223  |   -0.64 2143 |   -0.47 2075 |   -6.81 2069 |  Cal St. Fullerton
2212  Nikola Zdenkova           =  -1.11      111  |   -0.29 1820 |   -0.82 2399 |  -19.35 2784 |  Saint Peter's
2213  Jalei Pillow              =  -1.12      260  |   +0.92  830 |   -2.03 3028 |   -8.28 2183 |  FGCU
2214  Kaila Francis             =  -1.12      139  |   -1.47 2728 |   +0.36 1234 |  -11.92 2423 |  Colgate
2215  Dunja Zecevic             =  -1.12       98  |   -0.93 2389 |   -0.19 1776 |   -4.52 1881 |  Duquesne
2216  Justus Fitzgerald         =  -1.12      124  |   -1.21 2590 |   +0.09 1512 |   -9.29 2241 |  Hampton
2217  Maleyni Tolliver          =  -1.12      202  |   -0.54 2060 |   -0.58 2178 |  -12.28 2445 |  San Jose St.
2218  Jalyn Brown               =  -1.12      253  |   +0.47 1147 |   -1.60 2889 |   -2.60 1705 |  UT Arlington
2219  Delaney Arredondo         =  -1.12      145  |   -1.17 2568 |   +0.04 1556 |  -10.30 2313 |  Nevada
2220  Isis Johnson-Musah        =  -1.13      201  |   -1.30 2643 |   +0.17 1432 |   -4.05 1829 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ali'a Matavao             =  -1.13      121  |   -1.51 2753 |   +0.38 1207 |   -4.25 1849 |  LMU (CA)
2222  Kennedy Herrig            =  -1.13      137  |   -0.12 1676 |   -1.00 2549 |  -12.89 2474 |  Western Ill.
2223  Jordanna Schrecker        =  -1.13      254  |   -1.63 2823 |   +0.50 1095 |   -9.68 2271 |  Sacred Heart
2224  Kirstine Munk             =  -1.14      229  |   -1.20 2585 |   +0.07 1535 |  -18.49 2746 |  Portland St.
2225  Aminata Sowe              =  -1.14      346  |   -0.62 2129 |   -0.52 2123 |   -4.46 1873 |  Louisiana
2226  Kylie Marshall            =  -1.14      190  |   -1.50 2751 |   +0.36 1223 |   +4.04 1160 |  Southern Miss.
2227  Tess Wiczek               =  -1.14      277  |   +0.66 1019 |   -1.80 2952 |  -11.58 2405 |  Lipscomb
2228  Chania Price              =  -1.14      265  |   -0.67 2170 |   -0.48 2081 |   +0.51 1455 |  North Texas
2229  Christa Ramos             =  -1.14      100  |   -0.76 2246 |   -0.38 1988 |  -17.57 2703 |  Central Conn. St.
2230  Talia Kemp                =  -1.14      289  |   -0.80 2287 |   -0.34 1939 |  -16.21 2644 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Fabiana Poindujour        =  -1.14      268  |   -0.54 2062 |   -0.60 2203 |   -8.32 2188 |  LIU
2232  Jayda Queeley             =  -1.14      104  |   -0.71 2210 |   -0.43 2047 |   -2.57 1702 |  San Francisco
2233  Gloria Tony               =  -1.14      251  |   -0.79 2283 |   -0.35 1948 |   -5.85 1996 |  UNC Greensboro
2234  Chloe Gannon              =  -1.15      213  |   +0.00 1554 |   -1.15 2646 |  -11.97 2426 |  Southern Ind.
2235  Jailah Pelly              =  -1.15      274  |   +0.00 1552 |   -1.15 2649 |  -16.85 2673 |  Ark.-Pine Bluff
2236  Ugne Sirtautaite          =  -1.15      253  |   -0.82 2307 |   -0.32 1925 |   -2.69 1712 |  Fordham
2237  Jarahle Daniels           =  -1.15      256  |   -1.35 2665 |   +0.20 1403 |   -1.94 1653 |  Bethune-Cookman
2238  Evelini Smith             =  -1.15      166  |   +0.64 1034 |   -1.79 2949 |   -2.66 1708 |  Oregon St.
2239  Taliah Martin             =  -1.15      132  |   -0.39 1933 |   -0.76 2338 |  -13.21 2490 |  Troy
2240  Makiah Asidanya           =  -1.15      133  |   -1.13 2547 |   -0.02 1615 |   -4.06 1831 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Mackenzie Blackford       =  -1.15      290  |   -0.44 1976 |   -0.71 2295 |   -5.21 1940 |  Robert Morris
2242  Bria Watkins              =  -1.15      277  |   -0.82 2308 |   -0.33 1928 |   -1.86 1645 |  Drexel
2243  Ni'Rah Clark              =  -1.16      168  |   -0.72 2220 |   -0.43 2046 |  -11.09 2370 |  Eastern Mich.
2244  Cameron McNamara          =  -1.16      277  |   -0.66 2162 |   -0.50 2106 |   +4.28 1140 |  Bryant
2245  Amaya Harris              =  -1.16      315  |   -0.63 2141 |   -0.53 2129 |  -18.45 2745 |  N.C. Central
2246  Mildred Dibua             =  -1.16      294  |   -1.22 2597 |   +0.06 1537 |   -2.88 1733 |  East Carolina
2247  Kali Fortson              =  -1.16      109  |   -2.59 3124 |   +1.43  445 |  -11.55 2401 |  Bradley
2248  Madison Carlton           =  -1.16      200  |   -0.15 1698 |   -1.02 2559 |   +2.22 1308 |  Houston
2249  Sydne Tolbert             =  -1.16      349  |   +0.05 1509 |   -1.21 2689 |   -0.10 1496 |  West Ga.
2250  Rose Azmoudeh             =  -1.16      298  |   -0.18 1732 |   -0.98 2535 |   -7.51 2114 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Karsen Marshall           =  -1.17      220  |   -1.35 2668 |   +0.19 1420 |   -3.87 1819 |  Indiana St.
2252  Skyler Walker             =  -1.17      170  |   -1.44 2711 |   +0.27 1319 |  -21.64 2867 |  Stonehill
2253  Hannah Moss               =  -1.17      201  |   -0.16 1714 |   -1.01 2556 |   +1.01 1416 |  Western Caro.
2254  Breah Franks              =  -1.17      127  |   -0.86 2327 |   -0.31 1903 |  -11.83 2418 |  Queens (NC)
2255  Juju Leroux               =  -1.17      289  |   -0.85 2325 |   -0.32 1915 |   -7.73 2135 |  Fla. Atlantic
2256  Shyla Montgomery          =  -1.17      366  |   -1.10 2531 |   -0.07 1669 |   -4.91 1914 |  UAlbany
2257  Amber Scalia              =  -1.18      211  |   -0.96 2411 |   -0.22 1810 |   +5.00 1078 |  Miami (OH)
2258  Aina Perez Mesquida       =  -1.18      227  |   -0.93 2392 |   -0.24 1833 |   -3.84 1816 |  Rider
2259  Payton Dulin              =  -1.18      217  |   +0.26 1322 |   -1.44 2819 |  -11.57 2404 |  Quinnipiac
2260  Chloe Parker              =  -1.18      173  |   -0.79 2279 |   -0.39 1993 |   -4.21 1846 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Jana Falsdottir           =  -1.18      310  |   -0.70 2206 |   -0.48 2082 |   -5.19 1938 |  Cal St. Fullerton
2262  Arionna Patterson         =  -1.18      212  |   -0.18 1729 |   -1.01 2558 |   -9.16 2230 |  Louisiana
2263  Raven Sims                =  -1.19      232  |   +1.12  712 |   -2.31 3097 |  -13.43 2500 |  UT Martin
2264  Deena Holmes              =  -1.19      110  |   -0.43 1964 |   -0.76 2339 |  -24.86 2969 |  Southeastern La.
2265  Asianae Nicholson         =  -1.20      189  |   -1.00 2454 |   -0.20 1788 |  -24.99 2972 |  Alabama A&M
2266  Kasey Bretones            =  -1.20      307  |   -0.02 1577 |   -1.18 2672 |   -6.22 2023 |  Marist
2267  Nevaeh Williams           =  -1.20      190  |   -1.40 2692 |   +0.20 1402 |  -20.90 2841 |  Central Mich.
2268  Faith Acker               =  -1.20      174  |   -0.24 1774 |   -0.96 2517 |   -8.58 2200 |  SFA
2269  Norah Moo                 =  -1.21      289  |   -0.47 1999 |   -0.74 2317 |   -6.32 2029 |  UNLV
2270  Micah O'Dell              =  -1.21      369  |   -1.39 2689 |   +0.19 1418 |   -2.51 1696 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Linda Amaning             =  -1.21      155  |   -1.02 2477 |   -0.19 1778 |   -9.71 2272 |  Central Ark.
2272  Parris Parham             =  -1.21      334  |   -1.01 2467 |   -0.20 1793 |   +0.44 1465 |  West Ga.
2273  Enjulina Gonzalez         =  -1.21      354  |   +0.35 1243 |   -1.57 2879 |  -15.55 2616 |  Penn St.
2274  Clara Koulibaly           =  -1.21      146  |   -0.71 2207 |   -0.51 2110 |   -5.77 1987 |  Wichita St.
2275  Ella Corry                =  -1.22      306  |   +0.11 1448 |   -1.33 2766 |   -8.92 2223 |  Buffalo
2276  Jaida Redwine             =  -1.22      319  |   -1.83 2923 |   +0.61 1003 |  -14.40 2550 |  South Alabama
2277  Emerald Parker            =  -1.22      300  |   -1.09 2527 |   -0.13 1719 |   +3.63 1197 |  Texas A&M
2278  Carys Roy                 =  -1.22      179  |   -0.33 1861 |   -0.89 2467 |  -17.14 2685 |  Saint Peter's
2279  Tatum Brown               =  -1.22      223  |   +0.02 1535 |   -1.24 2716 |   -9.16 2229 |  Jacksonville
2280  Molly Driscoll            =  -1.22      258  |   -0.26 1783 |   -0.97 2525 |  -10.43 2325 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Mya Skoff                 =  -1.23      402  |   +0.06 1502 |   -1.28 2743 |   -9.58 2264 |  Omaha
2282  Kaylen Reed               =  -1.23      358  |   -0.05 1601 |   -1.18 2665 |   -8.52 2197 |  Western Ill.
2283  Jarius Powers             =  -1.23      248  |   -0.89 2351 |   -0.34 1935 |   -9.91 2283 |  Lindenwood
2284  Lexi Blue                 =  -1.23      289  |   -0.50 2027 |   -0.73 2309 |   +1.24 1394 |  Northwestern
2285  Sophi Hutchison           =  -1.23      120  |   -1.49 2737 |   +0.25 1338 |  -11.27 2382 |  La Salle
2286  Alex Covill               =  -1.23      251  |   -0.52 2043 |   -0.72 2301 |   -7.67 2128 |  Washington St.
2287  Tracey Bershers           =  -1.23      225  |   +0.06 1496 |   -1.29 2752 |  -11.92 2424 |  Kennesaw St.
2288  Keke Butler               =  -1.24      222  |   -1.29 2641 |   +0.06 1545 |   -8.84 2219 |  Fla. Atlantic
2289  Molly O'Riordan           =  -1.24      300  |   -0.87 2338 |   -0.36 1966 |   -0.58 1528 |  Dayton
2290  Genesis Harris            =  -1.25      204  |   -1.89 2952 |   +0.65  973 |  -13.75 2517 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Lilly Thomas              =  -1.25      273  |   +0.65 1026 |   -1.90 2992 |  -11.39 2387 |  Quinnipiac
2292  Aysia Hinton              =  -1.25      319  |   -0.23 1767 |   -1.02 2565 |  -20.04 2813 |  N.C. Central
2293  Kristian Hieskill         =  -1.25      142  |   -0.54 2053 |   -0.72 2304 |  -13.07 2483 |  Tarleton St.
2294  Riley Smith               =  -1.26       96  |   -1.64 2825 |   +0.38 1205 |  -27.18 3034 |  Central Mich.
2295  Elana Weisman             =  -1.26      298  |   -0.60 2109 |   -0.66 2251 |   -5.12 1930 |  Bucknell
2296  Tabi Clark                =  -1.26      166  |   -1.66 2845 |   +0.40 1193 |   -5.22 1942 |  Utah Valley
2297  Nia Coleman               =  -1.26      326  |   -0.29 1824 |   -0.97 2527 |  -10.46 2327 |  West Florida
2298  Isabella Ragone           =  -1.26      140  |   +0.12 1438 |   -1.39 2791 |   +6.54  957 |  Notre Dame
2299  Olivia Owens              =  -1.27      281  |   -0.48 2007 |   -0.78 2355 |   -1.89 1648 |  San Diego
2300  London Harvey             =  -1.27      191  |   -1.66 2844 |   +0.39 1199 |   -9.18 2234 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Erica Hall                =  -1.27      281  |   +0.25 1325 |   -1.53 2859 |  -10.65 2341 |  Mercyhurst
2302  Elise Hill                =  -1.27      204  |   -1.94 2969 |   +0.67  959 |   -1.22 1598 |  SMU
2303  Elle Blatchford           =  -1.28      251  |   -0.02 1583 |   -1.26 2725 |   -8.36 2193 |  North Florida
2304  Alyssa Bartlett           =  -1.28      182  |   -1.49 2744 |   +0.21 1380 |   -3.83 1814 |  South Dakota
2305  Jayda Holiman             =  -1.29       97  |   -0.75 2239 |   -0.54 2140 |  -14.07 2533 |  East Carolina
2306  Rylie Whitehair           =  -1.29      151  |   -0.00 1564 |   -1.29 2748 |  -18.28 2739 |  UTRGV
2307  Taryn Bond                =  -1.29      160  |   -1.49 2743 |   +0.20 1399 |  -12.28 2444 |  Hawaii
2308  Zoey Rixter               =  -1.29      200  |   -1.14 2553 |   -0.15 1744 |   -9.26 2239 |  Hampton
2309  Allison Clarke            =  -1.29      289  |   +0.61 1052 |   -1.90 2993 |   +1.36 1377 |  LMU (CA)
2310  Rachael Chilicki          =  -1.30      196  |   -0.19 1738 |   -1.11 2624 |  -23.48 2928 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Aikaterini Sotiria Yfanto =  -1.30      108  |   -1.08 2520 |   -0.22 1811 |  -24.77 2968 |  Georgia St.
2312  MORGAN.COCHRAN            =  -1.30      175  |   -2.00 2995 |   +0.70  936 |  -14.17 2539 |  South Carolina St.
2313  Maddie Rice               =  -1.30      272  |   -0.04 1599 |   -1.26 2727 |   -0.60 1530 |  UMass Lowell
2314  Constanza Aravena         =  -1.31      196  |   -1.07 2508 |   -0.24 1829 |  -12.16 2437 |  Valparaiso
2315  Madison Davis             =  -1.31      307  |   -0.13 1683 |   -1.18 2663 |   -7.76 2138 |  Western Ill.
2316  Nina Klep                 =  -1.31       98  |   -0.69 2188 |   -0.62 2217 |  -16.75 2668 |  Saint Mary's (CA)
2317  Jesstynie Scott           =  -1.31      277  |   -0.94 2398 |   -0.36 1964 |   -8.05 2169 |  Longwood
2318  Khloe Miller              =  -1.31      163  |   -0.51 2035 |   -0.80 2381 |   -5.94 2001 |  Temple
2319  Diana Szakolczi           =  -1.31      262  |   -0.54 2052 |   -0.78 2350 |  -19.80 2806 |  Southeastern La.
2320  Cire Worley               =  -1.31      326  |   -1.08 2521 |   -0.23 1822 |  -15.77 2624 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kailah Correa             =  -1.31      143  |   -1.48 2733 |   +0.16 1444 |   -1.64 1633 |  Monmouth
2322  Torri James               =  -1.31      266  |   +0.12 1439 |   -1.43 2813 |   -4.67 1896 |  Western Ky.
2323  Kendall Lacoste           =  -1.31      143  |   -0.86 2335 |   -0.45 2063 |  -13.78 2519 |  West Florida
2324  Elizabeth Johnson         =  -1.31      204  |   -1.53 2768 |   +0.22 1372 |  -14.61 2570 |  CSU Bakersfield
2325  Desi Taylor               =  -1.32      224  |   -0.91 2363 |   -0.41 2016 |  -19.52 2793 |  UMES
2326  Laura Di Stefano          =  -1.32      160  |   -1.54 2770 |   +0.22 1369 |   +8.41  815 |  Tulsa
2327  Kailey Starks             =  -1.32      267  |   -0.43 1967 |   -0.89 2463 |   -5.31 1951 |  Western Mich.
2328  Giselle Eke               =  -1.32      114  |   +0.13 1436 |   -1.45 2821 |  -16.51 2657 |  West Florida
2329  Savannah Robinson-Holmes  =  -1.32      184  |   -1.63 2820 |   +0.31 1282 |   -6.04 2010 |  UNC Greensboro
2330  Kaylyn Lelie              =  -1.32      137  |   -1.03 2479 |   -0.30 1890 |  -25.84 2998 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Mariah Knight             =  -1.32      212  |   -0.54 2056 |   -0.79 2366 |  -17.68 2710 |  Georgia St.
2332  Maraja Pass               =  -1.33      190  |   -0.16 1713 |   -1.16 2659 |  -11.71 2412 |  N.C. A&T
2333  Viktoria Ranisavljevic    =  -1.33      256  |   -1.07 2507 |   -0.26 1856 |   -3.39 1770 |  UAB
2334  Meghan Murray             =  -1.33      235  |   +0.87  863 |   -2.20 3074 |   -4.07 1836 |  Robert Morris
2335  Violet McNece             =  -1.33      301  |   -1.28 2633 |   -0.05 1649 |  -10.58 2336 |  Lindenwood
2336  Jasmine Jordan            =  -1.33      120  |   -0.61 2122 |   -0.72 2306 |   -8.65 2208 |  Arkansas St.
2337  Presly Samz               =  -1.33      188  |   -1.33 2657 |   -0.00 1598 |  -14.63 2572 |  Lipscomb
2338  Tiauna King               =  -1.33      264  |   -0.49 2011 |   -0.85 2429 |   -7.91 2154 |  Troy
2339  Kitali Youmans            =  -1.34      154  |   -1.05 2499 |   -0.29 1889 |  -18.21 2737 |  Chicago St.
2340  Kamrah Banks              =  -1.34      133  |   -1.50 2745 |   +0.15 1453 |  -21.17 2849 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Autumn Simon              =  -1.34      133  |   -1.68 2854 |   +0.34 1249 |  -25.39 2986 |  Delaware St.
2342  Amany Lopez               =  -1.35      166  |   -2.10 3023 |   +0.76  887 |  -15.23 2606 |  UNC Asheville
2343  Niylia Wilkins            =  -1.35      172  |   -0.66 2167 |   -0.68 2270 |  -18.92 2765 |  Norfolk St.
2344  Kendall Scott             =  -1.35      144  |   -0.64 2145 |   -0.71 2289 |  -16.99 2679 |  Delaware
2345  N'Kiyah Burge             =  -1.35      143  |   -0.69 2193 |   -0.66 2252 |   -7.68 2130 |  UIW
2346  Kimora Berry              =  -1.36      149  |   -0.86 2329 |   -0.50 2101 |  -15.93 2630 |  Niagara
2347  Kimora Smith              =  -1.36      124  |   -0.97 2417 |   -0.39 1992 |  -16.75 2667 |  South Carolina St.
2348  Keira Hudson              =  -1.36      219  |   -1.46 2720 |   +0.10 1504 |   -4.07 1835 |  USC Upstate
2349  Noa Lopez Tallon          =  -1.36      232  |   -1.09 2525 |   -0.27 1862 |   -7.61 2125 |  UAlbany
2350  Raimi McCrary             =  -1.36      102  |   +0.13 1426 |   -1.49 2847 |   +0.01 1493 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Jasmine Perry             =  -1.37      254  |   +0.17 1407 |   -1.53 2861 |  -11.48 2397 |  Loyola Chicago
2352  Tasha Chudy               =  -1.37      184  |   +0.47 1150 |   -1.84 2972 |  -16.78 2670 |  Lafayette
2353  Wesleigh Fergsuon         =  -1.37      161  |   +0.02 1531 |   -1.39 2796 |  -18.96 2767 |  Mount St. Mary's
2354  Kiyah Lewis               =  -1.37      132  |   -0.25 1777 |   -1.12 2631 |   -3.57 1792 |  Ga. Southern
2355  Saoirse Smart             =  -1.37      138  |   -0.70 2205 |   -0.67 2259 |  -19.11 2770 |  Presbyterian
2356  Valerie Norwood           =  -1.38      123  |   -1.55 2778 |   +0.17 1430 |  -11.74 2414 |  New Mexico
2357  Mylee Guinn               =  -1.38      145  |   -1.49 2742 |   +0.12 1486 |   +7.00  919 |  Rice
2358  Peyton Bradley            =  -1.38      274  |   +0.05 1503 |   -1.43 2809 |   -3.06 1742 |  UAB
2359  Klea Kaci                 =  -1.38      167  |   -0.93 2387 |   -0.45 2060 |   -4.61 1891 |  Wichita St.
2360  Nal'La Bennett            =  -1.38      288  |   -1.91 2954 |   +0.53 1071 |   -8.83 2218 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Grace Nelson              =  -1.38      206  |   -0.98 2433 |   -0.40 2001 |   +2.04 1323 |  Illinois St.
2362  Clarke Jackson            =  -1.38      275  |   -0.71 2209 |   -0.67 2261 |   -7.06 2082 |  Cornell
2363  Kennedy Moore             =  -1.39      156  |   -0.42 1955 |   -0.96 2520 |  -14.66 2575 |  Montana
2364  Molly Mescall             =  -1.39      169  |   -1.87 2940 |   +0.47 1110 |  -10.48 2330 |  Canisius
2365  Shelcie LeBlanc           =  -1.39      208  |   -0.70 2198 |   -0.70 2282 |   -4.50 1877 |  Nicholls
2366  Siena Guttadauro          =  -1.40      215  |   +0.65 1025 |   -2.05 3033 |   -6.50 2044 |  Weber St.
2367  Asa Wolfram               =  -1.40      162  |   -0.67 2173 |   -0.73 2313 |   -4.28 1855 |  Idaho St.
2368  Josefine Enander          =  -1.40      258  |   -0.92 2380 |   -0.47 2077 |   -6.92 2077 |  McNeese
2369  Kendall Eddy              =  -1.40      338  |   -0.50 2021 |   -0.91 2476 |   -7.45 2108 |  Holy Cross
2370  Olivia Flynn              =  -1.41      215  |   -0.16 1715 |   -1.25 2722 |   -7.41 2106 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Maia Rhay                 =  -1.41      148  |   -0.79 2281 |   -0.62 2211 |  -11.38 2386 |  Utah Tech
2372  Ellie Taylor              =  -1.41      190  |   -0.30 1835 |   -1.11 2625 |  -14.53 2563 |  Utah Tech
2373  Sidni Middleton           =  -1.42      247  |   -1.08 2518 |   -0.34 1932 |  -13.02 2478 |  UT Martin
2374  Tia Bryant                =  -1.42      124  |   -0.79 2282 |   -0.63 2228 |  -23.51 2929 |  Gardner-Webb
2375  Laura Martinez            =  -1.42      272  |   +0.23 1350 |   -1.65 2907 |  -12.67 2461 |  McNeese
2376  Maddie Vejsicky           =  -1.43      265  |   -0.34 1874 |   -1.09 2612 |  -12.85 2473 |  Valparaiso
2377  Shaila Forman             =  -1.43      274  |   -0.34 1875 |   -1.09 2616 |   -9.66 2268 |  Lamar University
2378  Sydnie Rodriguez          =  -1.43      279  |   -0.60 2112 |   -0.83 2411 |  -10.06 2292 |  San Jose St.
2379  Dalanna Carter            =  -1.43      327  |   -0.04 1589 |   -1.40 2797 |   -6.19 2020 |  Old Dominion
2380  Averie Harding            =  -1.43      173  |   -0.12 1671 |   -1.31 2758 |   -2.85 1728 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Paula Pique               =  -1.44      432  |   -0.87 2336 |   -0.57 2170 |   -2.30 1683 |  Cleveland St.
2382  Denika Lightbourne        =  -1.44      286  |   -0.16 1710 |   -1.28 2742 |   -7.74 2136 |  FGCU
2383  Teaira Kelley             =  -1.44      327  |   -0.47 2003 |   -0.97 2529 |  -10.71 2346 |  New Haven
2384  Skyla Mastronardi         =  -1.44      154  |   -0.74 2234 |   -0.70 2284 |   -3.51 1789 |  William & Mary
2385  Tali Fa'i                 =  -1.45      132  |   -1.36 2676 |   -0.08 1677 |   -2.79 1721 |  Sacramento St.
2386  Allison Schwertner        =  -1.45      274  |   -0.77 2259 |   -0.67 2263 |   -8.00 2161 |  Boston U.
2387  Trinity Vance             =  -1.45      271  |   +0.10 1459 |   -1.55 2872 |   -6.33 2031 |  Old Dominion
2388  Maddie Moody              =  -1.45      229  |   +0.18 1399 |   -1.62 2896 |   -3.15 1750 |  Marshall
2389  Mason Borcherding         =  -1.45      149  |   -0.47 1997 |   -0.98 2534 |   -4.30 1857 |  Boise St.
2390  Rosalie Mercille          =  -1.46      380  |   +0.34 1253 |   -1.80 2953 |  -10.50 2331 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Macy Wike                 =  -1.46      122  |   +0.29 1292 |   -1.75 2937 |   -5.93 1998 |  USC Upstate
2392  Kayden Clark              =  -1.47      234  |   -0.18 1731 |   -1.29 2749 |  -16.13 2638 |  Le Moyne
2393  Emma Kirby                =  -1.47      270  |   -1.65 2836 |   +0.18 1423 |   -8.92 2222 |  Sacred Heart
2394  Jessica Borders           =  -1.48      102  |   -0.68 2180 |   -0.80 2379 |  -21.22 2851 |  UTRGV
2395  Alahnna Simpson           =  -1.48      233  |   -1.12 2541 |   -0.36 1960 |  -18.40 2743 |  Eastern Ill.
2396  Paulina Reichenauer       =  -1.48      113  |   -0.90 2356 |   -0.58 2177 |  -15.17 2602 |  Queens (NC)
2397  Karson Martin             =  -1.48      417  |   -0.29 1812 |   -1.20 2681 |   -4.30 1859 |  Tennessee Tech
2398  Aubrey Cook               =  -1.49      113  |   -1.69 2855 |   +0.20 1404 |  -19.36 2785 |  Utah Tech
2399  Maci Rhoades              =  -1.49      172  |   -0.84 2316 |   -0.65 2243 |  -15.32 2611 |  Valparaiso
2400  Megan Campbell            =  -1.49      194  |   +1.31  625 |   -2.80 3148 |  -16.95 2678 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Mya Zaccagnini            =  -1.50      176  |   +0.55 1085 |   -2.05 3032 |   -9.53 2257 |  Iona
2402  Anna Hamilton             =  -1.50      285  |   -1.01 2459 |   -0.49 2097 |  -22.72 2912 |  Northern Ky.
2403  Keiryn McGuff             =  -1.50      112  |   -0.86 2334 |   -0.64 2234 |   -3.35 1766 |  San Francisco
2404  Anna Bassett              =  -1.50      225  |   -1.31 2647 |   -0.19 1783 |   -6.30 2026 |  UC Davis
2405  Zia-Daye Anderson         =  -1.50      339  |   +0.39 1204 |   -1.89 2987 |   -1.18 1591 |  Boise St.
2406  Nykira Arrington          =  -1.50      149  |   -1.17 2571 |   -0.33 1927 |  -13.02 2480 |  Queens (NC)
2407  Katie Duncan              =  -1.50      194  |   -0.35 1883 |   -1.16 2653 |  -10.52 2334 |  New Mexico
2408  Milly Sharp               =  -1.50      158  |   -0.74 2231 |   -0.77 2341 |   -2.27 1680 |  Boise St.
2409  Isa Grant                 =  -1.51      143  |   +0.38 1214 |   -1.89 2986 |  -14.81 2580 |  Navy
2410  Lexi Primus               =  -1.51      305  |   -0.37 1909 |   -1.14 2643 |  -13.36 2496 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Shaine Parker             =  -1.51      216  |   -1.94 2970 |   +0.43 1153 |  -20.48 2825 |  Southeastern La.
2412  Amiyah Ferguson           =  -1.51      186  |   -2.32 3074 |   +0.81  857 |   -2.45 1693 |  Bethune-Cookman
2413  Shiloh Kalenga            =  -1.51      258  |   -0.08 1625 |   -1.44 2814 |  -13.92 2525 |  Kansas City
2414  Mecca Alexander           =  -1.51      124  |   -0.91 2372 |   -0.60 2198 |  -22.52 2905 |  Cal Poly
2415  Amina Traore              =  -1.52      319  |   -0.93 2385 |   -0.59 2189 |   -2.68 1711 |  Marquette
2416  Meg Lucas                 =  -1.52      347  |   -0.57 2085 |   -0.95 2510 |   -9.25 2238 |  Buffalo
2417  Eve Blagrove              =  -1.52      224  |   -0.34 1878 |   -1.18 2669 |  -13.11 2487 |  San Jose St.
2418  Hailey Jackson            =  -1.52      330  |   +0.03 1523 |   -1.55 2874 |   -1.99 1658 |  UAB
2419  Audrey Bhesania           =  -1.52      186  |   -1.21 2587 |   -0.32 1913 |  -14.83 2581 |  Saint Mary's (CA)
2420  Takeira Ramey             =  -1.53      187  |   -1.66 2846 |   +0.13 1470 |  -11.96 2425 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Kamryn Kitchen            =  -1.53      309  |   +0.03 1528 |   -1.56 2876 |   -2.46 1694 |  Coastal Carolina
2422  MD Ntambue                =  -1.53      383  |   -1.66 2840 |   +0.13 1481 |  -10.35 2317 |  Loyola Chicago
2423  Liz Murphy                =  -1.54      106  |   -0.35 1892 |   -1.18 2674 |   -9.33 2244 |  UT Arlington
2424  Caroline Thiel            =  -1.54      103  |   -0.85 2321 |   -0.69 2276 |   -9.58 2263 |  Charlotte
2425  Ally Pape                 =  -1.54      166  |   -1.45 2717 |   -0.09 1685 |  -10.84 2351 |  Cornell
2426  Riley Milausnic           =  -1.54      116  |   -1.65 2834 |   +0.11 1494 |  -18.40 2742 |  UNC Asheville
2427  Emma Heaney               =  -1.54      135  |   -1.56 2787 |   +0.02 1578 |  -12.48 2455 |  Lafayette
2428  Noelia Mourino            =  -1.54      151  |   -1.14 2557 |   -0.40 2006 |   -2.53 1697 |  San Francisco
2429  Mya Hamilton              =  -1.54      183  |   -0.58 2094 |   -0.96 2519 |   -9.31 2243 |  Winthrop
2430  Anna Becker               =  -1.55      376  |   -0.98 2434 |   -0.56 2163 |   -4.99 1924 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Anna Lassan               =  -1.55      136  |   -0.70 2201 |   -0.85 2433 |  -10.65 2342 |  Detroit Mercy
2432  Mya Cotto                 =  -1.55      312  |   -1.54 2771 |   -0.01 1609 |  -16.58 2661 |  Little Rock
2433  Taylor Barner             =  -1.56      227  |   -0.68 2186 |   -0.88 2454 |   -8.65 2210 |  Providence
2434  Abby Duchscherer          =  -1.56      120  |   -0.45 1979 |   -1.12 2626 |  -19.12 2772 |  North Dakota
2435  Kamora Morgan             =  -1.56      244  |   -1.02 2471 |   -0.54 2148 |  -15.84 2626 |  Morehead St.
2436  Mia Nicastro              =  -1.57      331  |   -0.36 1900 |   -1.21 2690 |   -9.01 2225 |  Western Ill.
2437  Mani Piljevic             =  -1.57      270  |   -0.37 1911 |   -1.21 2686 |   -7.70 2132 |  Fla. Atlantic
2438  Mathis Dritz              =  -1.57      104  |   -0.91 2364 |   -0.66 2254 |  -10.00 2288 |  Columbia
2439  Lauren Gerken             =  -1.58      331  |   -0.04 1597 |   -1.54 2868 |   -3.29 1758 |  Bowling Green
2440  Kiera Neal                =  -1.59      143  |   -1.16 2564 |   -0.43 2042 |   -7.18 2092 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Meegan Fahy               =  -1.59      300  |   -0.62 2132 |   -0.97 2524 |   -2.41 1688 |  Purdue Fort Wayne
2442  Chelsea Dike              =  -1.59      100  |   -0.99 2444 |   -0.60 2196 |  -13.69 2512 |  East Carolina
2443  Nisaa Muhammad            =  -1.59      148  |   -1.17 2570 |   -0.42 2035 |   -7.81 2144 |  UT Arlington
2444  Somah Kamara              =  -1.59      385  |   -0.68 2187 |   -0.91 2483 |  -13.37 2497 |  Tennessee St.
2445  Hailee Brennen            =  -1.60       99  |   -0.82 2305 |   -0.77 2346 |  -13.10 2485 |  IU Indy
2446  Tea Cleante               =  -1.60      192  |   -1.96 2975 |   +0.36 1227 |   +5.04 1077 |  Kansas St.
2447  Amanda Ajobiewe           =  -1.61      298  |   -0.85 2324 |   -0.75 2329 |   +0.48 1459 |  Georgetown
2448  Ava Black                 =  -1.61      338  |   -0.93 2383 |   -0.68 2268 |  -15.29 2608 |  Penn St.
2449  Kayla Lee                 =  -1.61      117  |   -0.79 2278 |   -0.82 2396 |  -10.29 2310 |  Bethune-Cookman
2450  Kaylin Jackson            =  -1.61      204  |   -1.71 2869 |   +0.10 1508 |   -1.03 1573 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Cici Hernandez            =  -1.61      305  |   -0.21 1750 |   -1.40 2798 |   -8.21 2181 |  Mercyhurst
2452  Keileen Thompson-Edwards  =  -1.62      117  |   -1.45 2716 |   -0.17 1757 |  -34.10 3128 |  N.C. Central
2453  Jasmine Matthews          =  -1.62      250  |   +0.21 1370 |   -1.83 2966 |   -5.60 1970 |  Nicholls
2454  Emily Monson              =  -1.62      309  |   -0.26 1784 |   -1.37 2785 |   -8.03 2165 |  Jacksonville St.
2455  Amerie Flowers            =  -1.63      244  |   -0.45 1982 |   -1.18 2667 |  -10.01 2289 |  Indiana St.
2456  Chrishawn Coleman         =  -1.63      314  |   -0.44 1973 |   -1.19 2677 |  -12.75 2468 |  Kansas City
2457  Karen Nimo                =  -1.63      331  |   -1.19 2578 |   -0.44 2051 |  -20.38 2818 |  Coppin St.
2458  Addison Klosterbuer       =  -1.63      174  |   -1.01 2461 |   -0.62 2216 |  -14.90 2585 |  North Dakota
2459  India McMahon             =  -1.63      111  |   -0.99 2442 |   -0.64 2236 |  -16.71 2665 |  Northwestern St.
2460  Audrey Chen               =  -1.64      211  |   -0.56 2076 |   -1.08 2609 |  -10.55 2335 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Lucy Hood                 =  -1.64      147  |   -0.38 1926 |   -1.26 2731 |   -4.38 1864 |  ETSU
2462  Mydrea Moore              =  -1.64      287  |   -1.40 2693 |   -0.24 1826 |  -14.58 2569 |  CSU Bakersfield
2463  Olivia Smith              =  -1.65      308  |   -1.25 2610 |   -0.40 2014 |   -8.08 2173 |  IU Indy
2464  Hana Abdel Aal            =  -1.65      204  |   -0.69 2196 |   -0.96 2518 |  -24.55 2955 |  Bellarmine
2465  Jolie Bonderer            =  -1.66      203  |   -1.85 2932 |   +0.19 1410 |  -20.54 2828 |  Southeast Mo. St.
2466  Haya Abdel Aal            =  -1.66      122  |   -1.41 2700 |   -0.24 1834 |  -28.64 3064 |  Bellarmine
2467  Carlotta Cocuzza          =  -1.66      164  |   -0.64 2144 |   -1.02 2562 |   -9.76 2274 |  CSUN
2468  Avril Smith               =  -1.66      304  |   +0.01 1550 |   -1.66 2914 |  -12.26 2442 |  Omaha
2469  Sini Luukkonen            =  -1.66      309  |   -0.66 2160 |   -1.00 2547 |  -13.95 2526 |  Kent St.
2470  Makayla Minshall          =  -1.66      210  |   -0.59 2104 |   -1.07 2598 |  -15.07 2595 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Destiny Macharia          =  -1.66      126  |   -0.43 1968 |   -1.23 2710 |   +6.33  973 |  Butler
2472  Inés Monteagudo           =  -1.67      166  |   +0.10 1458 |   -1.77 2943 |  -12.00 2428 |  Boston U.
2473  Devyn Quigley             =  -1.67      388  |   +0.58 1066 |   -2.25 3085 |  -16.88 2675 |  Penn St.
2474  Laryn Scott               =  -1.67      264  |   -0.83 2310 |   -0.84 2425 |   -5.25 1947 |  Nicholls
2475  Carrington Davis          =  -1.67      118  |   -1.25 2618 |   -0.42 2037 |  -11.73 2413 |  UC Davis
2476  Audia Young               =  -1.67      100  |   -0.39 1937 |   -1.28 2745 |  -12.12 2435 |  Charlotte
2477  Madison Watts             =  -1.68      263  |   -0.78 2267 |   -0.90 2470 |  -21.23 2852 |  Northern Ariz.
2478  Rylie Beers               =  -1.68      133  |   -1.49 2739 |   -0.19 1782 |  -17.38 2694 |  Belmont
2479  Brenna Rucker             =  -1.68      330  |   -1.46 2721 |   -0.22 1814 |  -11.47 2396 |  Lindenwood
2480  Kamryn McLaurin           =  -1.68      241  |   -1.71 2868 |   +0.02 1571 |  -18.91 2764 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Mikaylah Manley           =  -1.68      139  |   -0.61 2115 |   -1.08 2608 |  -11.62 2408 |  Louisiana
2482  Carley Hamilton           =  -1.69      153  |   -0.30 1833 |   -1.39 2790 |  -18.86 2761 |  McNeese
2483  Jenna Van Schaik          =  -1.69       98  |   -0.66 2168 |   -1.03 2570 |   -1.20 1596 |  Illinois St.
2484  Taniya Lawson             =  -1.69      240  |   -1.60 2805 |   -0.09 1691 |  -32.45 3108 |  Southern U.
2485  Evelyn Freeman            =  -1.69      176  |   -0.43 1962 |   -1.27 2732 |  -10.75 2347 |  Tennessee Tech
2486  Kaylee Ward               =  -1.70      198  |   -0.27 1797 |   -1.43 2812 |  -16.53 2659 |  Oral Roberts
2487  Feryal Defne Atli         =  -1.71      242  |   +0.18 1397 |   -1.88 2984 |   -9.38 2247 |  App State
2488  Jordan Meulemans          =  -1.71      330  |   -0.22 1755 |   -1.49 2846 |   -6.53 2048 |  Marquette
2489  Brenae Jones-Grant        =  -1.71      230  |   -1.48 2735 |   -0.23 1820 |  -12.04 2431 |  Queens (NC)
2490  Zoe Richardson            =  -1.71      129  |   -1.80 2915 |   +0.09 1511 |  -10.01 2290 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Pearson McVay             =  -1.71      114  |   -1.71 2870 |   -0.00 1599 |  -22.21 2893 |  Little Rock
2492  Carla Baguda              =  -1.71      130  |   -1.28 2630 |   -0.44 2050 |  -21.65 2868 |  Samford
2493  Payton Rechlicz           =  -1.71      379  |   -0.69 2190 |   -1.03 2568 |   -7.93 2156 |  Milwaukee
2494  Anna McCarn               =  -1.71      161  |   -1.95 2974 |   +0.24 1353 |  -16.88 2674 |  Lindenwood
2495  Trista Whitney            =  -1.71       98  |   -0.21 1752 |   -1.50 2853 |  -22.89 2915 |  UMES
2496  Halle Dolliver            =  -1.72      361  |   -0.51 2034 |   -1.21 2687 |  -12.21 2439 |  Omaha
2497  Juliana Aragon            =  -1.72      344  |   +0.58 1068 |   -2.30 3095 |   -5.24 1946 |  Cal St. Fullerton
2498  Zoe Guice                 =  -1.72      240  |   -0.51 2029 |   -1.22 2695 |  -18.43 2744 |  Eastern Mich.
2499  Julia Hall                =  -1.73      270  |   -0.46 1994 |   -1.26 2729 |   -8.62 2206 |  IU Indy
2500  Ebba Zalamans             =  -1.73      204  |   -0.43 1961 |   -1.30 2755 |  -14.52 2561 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Achol Agok                =  -1.73      322  |   -2.14 3034 |   +0.41 1176 |   -3.34 1762 |  UMass Lowell
2502  Lena Walz                 =  -1.73      308  |   -1.42 2703 |   -0.31 1905 |   -8.77 2215 |  Mercyhurst
2503  Ari Mason                 =  -1.73      194  |   -0.98 2426 |   -0.75 2331 |  -19.98 2812 |  LSU New Orleans
2504  Kateri Poole              =  -1.73      172  |   -0.97 2419 |   -0.76 2336 |   +3.74 1188 |  Arkansas
2505  Kimora Hughes             =  -1.73      227  |   -2.07 3012 |   +0.33 1253 |  -10.14 2300 |  Troy
2506  Ashanti Dias              =  -1.74      189  |   -0.66 2165 |   -1.08 2606 |  -21.01 2845 |  Long Beach St.
2507  Katie Criswell            =  -1.74      218  |   -0.99 2445 |   -0.75 2324 |  -12.98 2477 |  Belmont
2508  Kayla Stidham             =  -1.74      133  |   -1.21 2592 |   -0.53 2130 |   -6.56 2049 |  Bowling Green
2509  Maria Mejia               =  -1.75      153  |   -0.99 2439 |   -0.76 2333 |  -19.71 2801 |  UC Riverside
2510  Maddison Krug             =  -1.75      143  |   -1.11 2536 |   -0.64 2233 |  -17.77 2715 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Mylee Stiefel             =  -1.75      166  |   -1.16 2562 |   -0.59 2181 |  -14.94 2589 |  Western Ill.
2512  Rissi Smith               =  -1.75      107  |   -0.40 1946 |   -1.35 2778 |  -25.18 2982 |  Stonehill
2513  Sophie Buzzard            =  -1.75      272  |   -0.39 1934 |   -1.36 2783 |   -0.58 1527 |  Seattle U
2514  Lara Langermann           =  -1.75      388  |   -0.78 2270 |   -0.97 2528 |   -5.83 1990 |  UAlbany
2515  Shariah Baynes            =  -1.75      235  |   -1.14 2552 |   -0.61 2208 |   -3.52 1790 |  UMBC
2516  Tuana Coskun              =  -1.75      293  |   -1.55 2773 |   -0.21 1801 |   -5.15 1936 |  East Carolina
2517  Olivia Grgicevich Lassey  =  -1.75      302  |   -0.60 2108 |   -1.15 2651 |   -9.80 2279 |  Manhattan
2518  Eva Love                  =  -1.75      181  |   -1.45 2713 |   -0.31 1899 |   -4.94 1920 |  Air Force
2519  Zahra King                =  -1.75      320  |   -1.40 2690 |   -0.36 1955 |   +0.72 1437 |  SMU
2520  Sophie Alexander          =  -1.76      104  |   -1.86 2938 |   +0.10 1503 |   -9.94 2285 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Azalia Hoover             =  -1.76      114  |   -0.55 2067 |   -1.21 2685 |  -29.39 3075 |  Grambling
2522  Riley Rismiller           =  -1.76      222  |   -0.57 2090 |   -1.18 2675 |  -16.72 2666 |  Kent St.
2523  Teresa Kiewiet            =  -1.76      170  |   -1.67 2850 |   -0.09 1688 |  -15.18 2603 |  Lafayette
2524  Liana Salamone            =  -1.77      326  |   -1.35 2667 |   -0.41 2025 |  -12.23 2441 |  Central Conn. St.
2525  Jasmine Fearne            =  -1.77      199  |   -0.06 1609 |   -1.71 2928 |  -17.88 2723 |  Wright St.
2526  Stephanie Utomi           =  -1.77      299  |   -1.50 2747 |   -0.27 1870 |   -5.28 1949 |  Detroit Mercy
2527  Hayden Kaut               =  -1.77      125  |   +0.06 1494 |   -1.83 2967 |  -14.03 2531 |  Montana
2528  Leila Nunez               =  -1.77      343  |   -1.15 2559 |   -0.62 2222 |  -11.89 2421 |  LIU
2529  Kendall Mosley            =  -1.78      109  |   -1.46 2722 |   -0.32 1911 |   -8.59 2201 |  North Texas
2530  Yonta Vaughn              =  -1.78      282  |   -0.51 2033 |   -1.27 2735 |  -29.38 3074 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Breayah Jefferson         =  -1.78      140  |   -0.87 2339 |   -0.91 2477 |  -22.34 2901 |  Morehead St.
2532  Gianna Nichols            =  -1.78      334  |   -0.33 1859 |   -1.45 2825 |  -16.43 2650 |  Le Moyne
2533  Eszter Turi               =  -1.79      127  |   -0.83 2312 |   -0.96 2513 |  -28.93 3066 |  Saint Peter's
2534  Ella Averill              =  -1.80      187  |   -1.24 2609 |   -0.55 2156 |   -5.05 1927 |  Fordham
2535  Taler Thornton            =  -1.80      255  |   -1.66 2842 |   -0.14 1728 |  -16.45 2653 |  Jackson St.
2536  Claudia Crespo Sanchez    =  -1.80      161  |   -1.01 2465 |   -0.79 2362 |  -25.44 2988 |  Merrimack
2537  Rayne Durant              =  -1.80      293  |   -1.32 2652 |   -0.48 2088 |   -7.76 2140 |  Howard
2538  Anyra Wilson              =  -1.81      367  |   -1.08 2513 |   -0.73 2315 |   -4.91 1915 |  Nicholls
2539  Charlotte Adams-Lopez     =  -1.81      323  |   -0.29 1817 |   -1.52 2858 |   -6.34 2033 |  Brown
2540  Olivia Shaughnessy        =  -1.81      181  |   -2.53 3119 |   +0.72  918 |  -10.30 2312 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Bailey Breen              =  -1.81      133  |   -1.24 2607 |   -0.57 2167 |  -21.35 2858 |  Maine
2542  Kensley Feltner           =  -1.81      372  |   -0.34 1879 |   -1.47 2832 |  -13.71 2515 |  Morehead St.
2543  Mimi Moon                 =  -1.81      119  |   -0.92 2378 |   -0.89 2465 |  -11.13 2374 |  Cal St. Fullerton
2544  Tyana Walker              =  -1.82      340  |   -0.68 2182 |   -1.14 2641 |   +1.50 1370 |  Elon
2545  Page Greenburg            =  -1.82      168  |   -0.80 2286 |   -1.02 2563 |   -9.18 2233 |  Robert Morris
2546  Asiah Baxter              =  -1.82      203  |   -1.23 2601 |   -0.59 2184 |   -9.47 2251 |  Ohio
2547  Lexi Castator             =  -1.82      241  |   -0.40 1945 |   -1.42 2807 |   -3.72 1802 |  USC Upstate
2548  Senoj Jones               =  -1.83      314  |   -1.65 2830 |   -0.18 1767 |  -16.12 2636 |  Little Rock
2549  Alyssa Bowen              =  -1.83      143  |   -0.57 2088 |   -1.26 2724 |  -19.56 2794 |  Utah Tech
2550  Rebecca Moors             =  -1.83      249  |   -0.65 2158 |   -1.17 2662 |  -11.09 2369 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Atreonia Garner           =  -1.83      110  |   -1.62 2812 |   -0.21 1807 |  -22.13 2891 |  Little Rock
2552  Alexis Davis              =  -1.84      228  |   -1.36 2675 |   -0.47 2076 |  -17.57 2704 |  Norfolk St.
2553  Joi Johnson               =  -1.84      150  |   -0.96 2410 |   -0.88 2456 |  -19.72 2802 |  Jackson St.
2554  Dru Carlton               =  -1.84      289  |   +1.05  756 |   -2.89 3159 |  -22.98 2917 |  Morgan St.
2555  Samiya Jones              =  -1.84      154  |   -1.03 2482 |   -0.82 2398 |  -15.11 2599 |  Belmont
2556  Acacia Hayes              =  -1.85      218  |   -1.51 2757 |   -0.33 1930 |  -22.47 2904 |  Utah St.
2557  Olivia Young              =  -1.85      376  |   -1.53 2766 |   -0.32 1912 |   -5.69 1980 |  Brown
2558  Ashantay Noble            =  -1.85      218  |   -1.88 2947 |   +0.04 1560 |  -14.54 2564 |  Queens (NC)
2559  Lana Korićanac            =  -1.85      144  |   -1.21 2586 |   -0.64 2235 |  -18.36 2741 |  Eastern Ill.
2560  Bojana Radnjic            =  -1.85      246  |   -1.99 2991 |   +0.14 1469 |   -4.36 1862 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Anya George               =  -1.85      289  |   -1.84 2927 |   -0.02 1611 |  -21.42 2861 |  Coppin St.
2562  Dylan Mogel               =  -1.85       97  |   -0.77 2252 |   -1.09 2611 |   -6.12 2015 |  Seattle U
2563  Reneyia Pickering         =  -1.86      250  |   -0.12 1666 |   -1.74 2934 |  -13.58 2507 |  Lafayette
2564  Tyler Edwards             =  -1.86      225  |   -0.94 2395 |   -0.92 2486 |  -10.51 2332 |  Loyola Maryland
2565  Jayleen Jones             =  -1.86      287  |   -0.45 1984 |   -1.41 2800 |  -20.96 2843 |  Coppin St.
2566  Elliott Jessup            =  -1.86      172  |   -1.20 2579 |   -0.66 2253 |  -14.63 2571 |  Alabama St.
2567  Sophia Rampulla           =  -1.87      125  |   -0.74 2233 |   -1.13 2632 |  -15.84 2627 |  Milwaukee
2568  Ashley Childers           =  -1.87      204  |   -0.63 2138 |   -1.24 2713 |  -10.95 2357 |  Cornell
2569  Tyla Heard                =  -1.87      353  |   -1.14 2551 |   -0.73 2316 |  -11.07 2364 |  Akron
2570  Kyaija Stewart            =  -1.87      173  |   -1.25 2614 |   -0.63 2226 |  -19.00 2768 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Emmanuelle Kaldjob        =  -1.88      185  |   -0.94 2397 |   -0.93 2497 |  -24.44 2952 |  Chicago St.
2572  Savannah Rowland          =  -1.88      159  |   -1.52 2764 |   -0.35 1952 |  -31.39 3102 |  Bellarmine
2573  Kayla Lorenz              =  -1.88      243  |   -0.90 2360 |   -0.97 2531 |  -11.44 2392 |  San Jose St.
2574  Paris Bass                =  -1.88      140  |   -2.34 3079 |   +0.47 1121 |  -22.24 2894 |  Chicago St.
2575  Jadyn Fife                =  -1.88      204  |   -0.45 1980 |   -1.44 2815 |   -9.49 2253 |  East Texas A&M
2576  Ava Lamonica              =  -1.89      379  |   -1.52 2765 |   -0.36 1962 |   -9.72 2273 |  Buffalo
2577  Maya Robinson             =  -1.89      104  |   -1.12 2540 |   -0.77 2345 |  -16.94 2677 |  Winthrop
2578  Katie Ledden              =  -1.89       95  |   -1.58 2789 |   -0.31 1909 |  -18.69 2754 |  Sacred Heart
2579  Hannah Wallace            =  -1.89      177  |   -1.88 2946 |   -0.02 1610 |  -10.30 2311 |  Sam Houston
2580  Deborah Orianegbena       =  -1.90      318  |   -0.06 1607 |   -1.85 2975 |  -16.02 2633 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Amijah Price              =  -1.90      300  |   -0.44 1977 |   -1.46 2828 |   -7.83 2146 |  Louisiana
2582  Lily Espelet              =  -1.90      267  |   -0.88 2349 |   -1.02 2561 |  -14.68 2577 |  UT Martin
2583  Mikayla Parks             =  -1.90      292  |   -0.29 1823 |   -1.61 2891 |   +4.95 1087 |  Kansas St.
2584  Dakota Alston             =  -1.91      111  |   -1.63 2821 |   -0.27 1869 |  -29.95 3086 |  Morgan St.
2585  Avery Knapp               =  -1.91      126  |   -0.77 2253 |   -1.14 2642 |  -24.99 2973 |  Cal Poly
2586  Gracie Kelsey             =  -1.91      222  |   +0.22 1354 |   -2.13 3052 |  -10.12 2298 |  New Mexico
2587  Makayla Roberson          =  -1.91      289  |   -0.68 2184 |   -1.23 2707 |  -14.93 2588 |  Samford
2588  Rachel Griffin            =  -1.91      158  |   -1.58 2796 |   -0.33 1929 |  -17.24 2689 |  Alabama St.
2589  Danijela Kujovic          =  -1.91      176  |   -0.59 2098 |   -1.33 2768 |  -21.37 2859 |  Long Beach St.
2590  Yolanda Floyd             =  -1.92      269  |   -0.51 2039 |   -1.41 2799 |  -17.33 2692 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Janette Aarnio            =  -1.92      427  |   +0.42 1171 |   -2.35 3106 |  -16.19 2643 |  UTRGV
2592  Sara Barhoum              =  -1.92      268  |   -0.81 2294 |   -1.12 2627 |  -20.64 2831 |  Portland St.
2593  Jada Bates                =  -1.93      256  |   -0.78 2263 |   -1.15 2648 |  -11.71 2411 |  N.C. A&T
2594  Kristen Kelly             =  -1.93      343  |   -1.63 2819 |   -0.30 1893 |  -18.11 2732 |  Merrimack
2595  Amber Furch               =  -1.93      159  |   -0.61 2117 |   -1.33 2769 |  -22.53 2906 |  Long Beach St.
2596  Rhianna Battles           =  -1.93      171  |   -1.37 2679 |   -0.57 2165 |  -17.83 2721 |  Jackson St.
2597  Kennedy Horton            =  -1.94      154  |   -0.95 2404 |   -0.99 2540 |  -21.58 2864 |  UT Martin
2598  NyAsia McKelvey           =  -1.94      261  |   -2.36 3084 |   +0.42 1167 |  -13.79 2520 |  Central Conn. St.
2599  Maddie Kiper              =  -1.94      107  |   -2.14 3032 |   +0.20 1405 |  -22.99 2918 |  Kent St.
2600  Ana Oliveira Dias         =  -1.94      274  |   -0.83 2313 |   -1.11 2622 |  -15.60 2617 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Lexi Salazar              =  -1.94      221  |   -0.37 1924 |   -1.57 2878 |  -11.45 2393 |  American
2602  Liv Blomkvist             =  -1.94      200  |   -1.20 2584 |   -0.74 2320 |  -17.18 2686 |  Wyoming
2603  Anna Campanelli           =  -1.94      197  |   -1.89 2950 |   -0.05 1651 |  -18.19 2736 |  Kent St.
2604  MADDIE.PENNEY             =  -1.94      255  |   -0.91 2371 |   -1.03 2572 |  -15.62 2618 |  UT Martin
2605  LeAire Nicks              =  -1.95      149  |   -1.72 2875 |   -0.23 1823 |  -21.60 2866 |  Norfolk St.
2606  Irene Asensio Mañosa      =  -1.95      153  |   -1.08 2515 |   -0.87 2451 |  -12.58 2458 |  Ohio
2607  Kelsey Langston           =  -1.95      248  |   -2.26 3063 |   +0.31 1281 |  -12.04 2430 |  Cornell
2608  Paige Lofing              =  -1.95      239  |   -0.09 1634 |   -1.87 2980 |  -12.70 2464 |  Montana
2609  Chloe Donnell             =  -1.95      229  |   -0.89 2350 |   -1.06 2597 |  -22.55 2907 |  Northwestern St.
2610  Alma Rashelbach           =  -1.96      141  |   -2.38 3087 |   +0.42 1164 |  -27.58 3040 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Ne'vaeh Buntley           =  -1.96      247  |   -0.62 2131 |   -1.34 2776 |  -17.21 2687 |  Jackson St.
2612  Erin Edmonds              =  -1.96      296  |   -1.29 2638 |   -0.67 2262 |   -0.24 1508 |  New Hampshire
2613  Finley Kennedy            =  -1.97      297  |   -0.92 2381 |   -1.04 2579 |  -13.09 2484 |  West Florida
2614  Maddy Rendall             =  -1.97      117  |   +0.03 1522 |   -2.00 3020 |  -14.30 2545 |  West Florida
2615  Kendall Sneed             =  -1.97      276  |   -1.26 2623 |   -0.71 2288 |   -5.85 1994 |  East Carolina
2616  Adriana Blazquez          =  -1.97      336  |   -0.76 2245 |   -1.22 2692 |   -6.73 2061 |  SIUE
2617  Ciona Wells               =  -1.98      199  |   -1.77 2898 |   -0.21 1800 |  -15.41 2614 |  North Dakota
2618  Susan Fahnbulleh          =  -1.98      254  |   -1.20 2583 |   -0.78 2357 |  -21.98 2884 |  Southeastern La.
2619  Emily VanTimmeren         =  -1.98      196  |   -1.43 2708 |   -0.55 2157 |   -9.52 2256 |  Western Mich.
2620  Kylie Morris              =  -1.99      162  |   -0.77 2250 |   -1.22 2699 |  -16.51 2656 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Cece McNair               =  -1.99      182  |   -0.61 2120 |   -1.38 2787 |  -12.70 2465 |  Milwaukee
2622  Matilde Motta             =  -1.99      201  |   -1.67 2849 |   -0.32 1922 |  -15.38 2612 |  McNeese
2623  Nalah Smith               =  -1.99      189  |   -1.74 2887 |   -0.25 1846 |  -12.05 2432 |  Brown
2624  Ryan Oldaker              =  -1.99      231  |   -1.78 2902 |   -0.21 1808 |   -9.77 2277 |  Marist
2625  Kamryn Grant              =  -2.00      206  |   -1.49 2738 |   -0.51 2113 |  -16.82 2672 |  Florida A&M
2626  Draya Wacker              =  -2.00      111  |   -0.34 1869 |   -1.66 2913 |  -11.57 2403 |  Weber St.
2627  Carla Subirats            =  -2.00      243  |   -2.21 3051 |   +0.21 1392 |   -7.76 2141 |  UMass Lowell
2628  Ophelia Powell            =  -2.00      106  |   -0.93 2384 |   -1.08 2604 |  -21.89 2878 |  Wyoming
2629  Gia Powell                =  -2.01      284  |   -1.25 2616 |   -0.76 2334 |   -7.71 2134 |  Brown
2630  Voldie Basana             =  -2.01      145  |   -1.76 2894 |   -0.25 1842 |  -15.11 2598 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jessica Wangolo           =  -2.01      152  |   -1.03 2484 |   -0.99 2538 |  -20.82 2838 |  Le Moyne
2632  Brooke Paquette           =  -2.01      311  |   -1.65 2838 |   -0.36 1961 |  -21.99 2885 |  Stonehill
2633  Cece Bonner               =  -2.02      293  |   -0.19 1739 |   -1.82 2961 |  -13.41 2498 |  Oakland
2634  Kambili Nelson            =  -2.02      156  |   -1.18 2572 |   -0.84 2421 |  -23.80 2938 |  Mississippi Val.
2635  Kyra Taylor               =  -2.02      123  |   -1.83 2922 |   -0.19 1779 |  -15.10 2597 |  Winthrop
2636  Madison Johnson           =  -2.02      249  |   -2.10 3022 |   +0.08 1524 |  -18.55 2750 |  CSU Bakersfield
2637  Maya Zilbershlag          =  -2.03      158  |   -1.30 2644 |   -0.73 2310 |   -3.19 1754 |  Purdue
2638  Dalayja Hurt-Floyd        =  -2.03      186  |   -1.98 2990 |   -0.04 1643 |  -36.53 3140 |  Southern U.
2639  Kate McGinnis             =  -2.03      176  |   -0.20 1747 |   -1.83 2965 |  -14.92 2586 |  Belmont
2640  Aeris Macon               =  -2.03      215  |   -0.98 2427 |   -1.05 2584 |  -23.36 2926 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Riley Stoker              =  -2.03      113  |   -0.40 1941 |   -1.64 2903 |  -12.83 2472 |  App State
2642  Laniah Davis              =  -2.04      163  |   -1.24 2605 |   -0.80 2380 |  -14.34 2546 |  NIU
2643  Jayden Terry              =  -2.04      332  |   +0.42 1175 |   -2.46 3116 |  -18.68 2753 |  Wright St.
2644  Ava Miller                =  -2.04      120  |   -2.61 3128 |   +0.57 1039 |   -8.35 2192 |  South Dakota
2645  Hannah Richardson         =  -2.04      154  |   -0.29 1811 |   -1.76 2938 |  -19.21 2776 |  Lipscomb
2646  Meioshe Mason             =  -2.04      199  |   -0.81 2297 |   -1.23 2708 |  -19.29 2780 |  Eastern Ill.
2647  Jizelle James             =  -2.05      146  |   -2.08 3018 |   +0.04 1561 |  -16.44 2652 |  Norfolk St.
2648  Elise Jaeger              =  -2.05      291  |   -0.51 2031 |   -1.54 2867 |  -15.19 2604 |  UNI
2649  Missy Nuku                =  -2.05      238  |   -2.48 3108 |   +0.44 1149 |  -12.19 2438 |  Sacred Heart
2650  Morane Dossou             =  -2.05      225  |   +0.04 1516 |   -2.09 3044 |   -6.76 2066 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Malohni Warren            =  -2.05      189  |   -1.02 2474 |   -1.03 2573 |  -17.24 2690 |  CSU Bakersfield
2652  Ava Thomas                =  -2.05      218  |   -0.64 2147 |   -1.42 2804 |  -13.32 2494 |  Quinnipiac
2653  Jade Hamilton-Gill        =  -2.06      197  |   -0.93 2388 |   -1.13 2633 |  -26.84 3026 |  Chicago St.
2654  Sarah Baker               =  -2.06      199  |   -1.45 2712 |   -0.61 2210 |  -10.92 2356 |  Youngstown St.
2655  Kyara Champagne           =  -2.06      211  |   -0.27 1802 |   -1.79 2947 |  -26.47 3017 |  Chicago St.
2656  Saniah Tyler              =  -2.06      225  |   -1.96 2977 |   -0.10 1697 |  -14.42 2552 |  Lindenwood
2657  Amaya Robinson            =  -2.06      184  |   +0.70  979 |   -2.77 3146 |   -7.82 2145 |  Duquesne
2658  Kelyn Johnson             =  -2.07      162  |   -0.98 2423 |   -1.09 2620 |  -23.28 2925 |  Evansville
2659  Kiara Williams            =  -2.08      241  |   -1.17 2566 |   -0.91 2484 |  -11.68 2410 |  La Salle
2660  Ndeye Sokhna Konteye      =  -2.09       96  |   -1.58 2791 |   -0.51 2114 |  -17.71 2713 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Zoie Lofton               =  -2.09      101  |   -1.35 2666 |   -0.74 2322 |  -29.80 3083 |  Stetson
2662  Comari Mitchell           =  -2.10      149  |   -2.40 3091 |   +0.30 1292 |   -9.38 2248 |  Hofstra
2663  Charlotte Abraham         =  -2.10      377  |   -1.17 2569 |   -0.93 2494 |   -7.91 2155 |  Washington St.
2664  Ava Stoller               =  -2.10      411  |   -1.51 2755 |   -0.59 2182 |  -17.42 2698 |  Eastern Ill.
2665  Tylissa Henderson         =  -2.10      268  |   -0.61 2124 |   -1.49 2843 |  -23.01 2920 |  Grambling
2666  Dasia Hyams               =  -2.10      380  |   -0.78 2262 |   -1.33 2771 |  -16.15 2639 |  Houston Christian
2667  Lauren Walker             =  -2.11      150  |   -0.99 2436 |   -1.12 2629 |  -17.77 2716 |  UNI
2668  Jana Nogues               =  -2.11      380  |   -1.25 2613 |   -0.87 2446 |  -12.35 2449 |  Valparaiso
2669  Hailey Smith              =  -2.12      218  |   -1.37 2678 |   -0.75 2325 |  -13.76 2518 |  IU Indy
2670  Haylie Adamski            =  -2.12      310  |   -1.37 2680 |   -0.75 2328 |  -14.66 2574 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Naiya Carney              =  -2.12      224  |   -2.60 3125 |   +0.48 1106 |  -19.05 2769 |  A&M-Corpus Christi
2672  Abby Eller                =  -2.12      120  |   -1.75 2891 |   -0.37 1971 |  -21.24 2854 |  Wofford
2673  Olivia Johnson            =  -2.12      150  |   -2.39 3089 |   +0.27 1318 |  -18.74 2756 |  UNC Asheville
2674  Kristina Rakotobe         =  -2.12      209  |   -1.35 2669 |   -0.77 2343 |   -8.57 2199 |  UNC Greensboro
2675  Danyelle London           =  -2.12      123  |   -1.59 2800 |   -0.53 2137 |   -2.97 1738 |  UIC
2676  Graecyn Parahi            =  -2.13      246  |   -1.40 2691 |   -0.73 2312 |  -17.79 2717 |  UC Riverside
2677  Falon Bedke               =  -2.14      123  |   -2.56 3120 |   +0.42 1162 |   -4.96 1923 |  Chattanooga
2678  Londyn Walker             =  -2.14      252  |   -1.88 2948 |   -0.26 1851 |  -14.27 2542 |  Alabama St.
2679  Jakyra Jackson            =  -2.14      244  |   -0.55 2072 |   -1.59 2888 |  -21.60 2865 |  Ark.-Pine Bluff
2680  Kaliya Perry              =  -2.14      291  |   -1.26 2624 |   -0.88 2457 |  -21.06 2846 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  McKayla Miller            =  -2.15      361  |   -0.95 2402 |   -1.20 2683 |  -14.28 2543 |  Lipscomb
2682  Meja Jägerskog            =  -2.15      126  |   -0.26 1787 |   -1.89 2990 |   -8.60 2204 |  Vermont
2683  Mariah Hardy              =  -2.15      183  |   -1.34 2662 |   -0.81 2387 |  -11.34 2385 |  Bucknell
2684  Fleur Gamal               =  -2.16      205  |   -1.56 2783 |   -0.60 2197 |  -15.06 2594 |  Colgate
2685  Jameela James             =  -2.16      140  |   -1.06 2504 |   -1.10 2621 |  -10.37 2321 |  Saint Louis
2686  Claire Gregwer            =  -2.16      394  |   -0.75 2237 |   -1.41 2802 |   -3.45 1776 |  Purdue Fort Wayne
2687  Hannah Smith              =  -2.16      340  |   -0.12 1675 |   -2.04 3030 |  -11.47 2395 |  Troy
2688  Alli Harness              =  -2.16      119  |   -1.74 2888 |   -0.42 2032 |  -14.19 2540 |  Western Mich.
2689  Raegan Starks             =  -2.16      283  |   -1.18 2573 |   -0.98 2536 |  -13.50 2503 |  Tennessee St.
2690  McKenna Hoyt              =  -2.17      100  |   -0.99 2440 |   -1.18 2664 |  -20.73 2833 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Adlee Blacklock           =  -2.17      348  |   -1.08 2514 |   -1.09 2617 |  -11.09 2368 |  San Jose St.
2692  Shayla Cordis             =  -2.17      149  |   -1.02 2469 |   -1.15 2650 |  -25.01 2974 |  Northern Ariz.
2693  Kristen Johnson           =  -2.17      183  |   -0.95 2405 |   -1.22 2701 |  -18.77 2758 |  Florida A&M
2694  Hana Predojevic           =  -2.17      310  |   +0.22 1359 |   -2.39 3109 |  -18.52 2748 |  Campbell
2695  Jawelle Daquin            =  -2.17      161  |   -2.00 2998 |   -0.17 1760 |  -28.64 3063 |  Central Mich.
2696  Alia Cordone              =  -2.18      101  |   -1.97 2985 |   -0.21 1804 |  -10.21 2304 |  New Hampshire
2697  ALEX.CROUSE               =  -2.18      239  |   -1.04 2488 |   -1.15 2647 |  -10.82 2349 |  SFA
2698  Madison Butcher           =  -2.19      137  |   -1.58 2795 |   -0.61 2205 |  -24.21 2947 |  Cal Poly
2699  Jessica Woods             =  -2.19      350  |   -1.03 2486 |   -1.16 2652 |  -17.31 2691 |  Campbell
2700  Liz Udeze                 =  -2.19      146  |   -0.09 1640 |   -2.10 3045 |  -16.12 2637 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Mya Alston                =  -2.20      190  |   -0.52 2044 |   -1.67 2916 |  -14.29 2544 |  Quinnipiac
2702  Nicole Willardson         =  -2.20      236  |   -1.00 2456 |   -1.19 2680 |   -7.36 2103 |  Weber St.
2703  Ana Conde                 =  -2.20      181  |   -1.23 2603 |   -0.97 2522 |  -20.49 2826 |  Denver
2704  Makylah Moore             =  -2.20      300  |   -0.35 1886 |   -1.85 2976 |  -20.30 2816 |  UMES
2705  Anise Geiger              =  -2.21      167  |   +0.18 1390 |   -2.40 3111 |  -34.03 3125 |  Delaware St.
2706  Janavia Gage              =  -2.22      133  |   -1.95 2973 |   -0.26 1860 |  -11.42 2390 |  Charlotte
2707  Mya Crawford              =  -2.22      315  |   -1.14 2555 |   -1.08 2607 |   -9.45 2250 |  Drake
2708  Emmanuelle Broude         =  -2.22      166  |   -1.47 2725 |   -0.76 2335 |  -17.23 2688 |  Wofford
2709  Peyton Wohlford           =  -2.23      169  |   -1.27 2625 |   -0.96 2515 |  -19.22 2777 |  Wyoming
2710  Madisyn Moore-Nicholson   =  -2.23      158  |   -1.29 2637 |   -0.94 2503 |  -15.10 2596 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kimora Fagan              =  -2.23      118  |   -0.55 2066 |   -1.68 2917 |  -18.05 2730 |  Kansas City
2712  Marckalia Celestine       =  -2.23      155  |   -1.89 2951 |   -0.34 1934 |   -9.58 2262 |  North Ala.
2713  Angie Smith               =  -2.23      253  |   -2.26 3065 |   +0.03 1564 |  -15.38 2613 |  Oakland
2714  Riley Talbert             =  -2.23      317  |   -0.57 2084 |   -1.67 2915 |  -14.83 2582 |  Kennesaw St.
2715  Frode Flos van der Schans =  -2.24      146  |   -2.06 3008 |   -0.18 1770 |  -10.14 2299 |  FIU
2716  Azjah Reeves              =  -2.24      251  |   -1.01 2458 |   -1.23 2711 |  -19.11 2771 |  Presbyterian
2717  Jayda Maves               =  -2.24      261  |   -1.77 2899 |   -0.47 2073 |  -14.66 2576 |  North Dakota
2718  Kayla Solomon             =  -2.25      325  |   -1.83 2925 |   -0.41 2021 |   -4.84 1909 |  UMass Lowell
2719  Olivia Smith              =  -2.25      358  |   -0.71 2213 |   -1.53 2860 |  -15.75 2622 |  UT Martin
2720  Venla Ulander             =  -2.25      223  |   -1.47 2730 |   -0.78 2348 |  -12.68 2463 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kailani Lindsey           =  -2.25      211  |   -0.81 2295 |   -1.44 2816 |   -6.42 2039 |  Eastern Ky.
2722  Maliyah Lofton            =  -2.25      261  |   -1.76 2893 |   -0.49 2096 |   -5.02 1925 |  Mercer
2723  Kyra Webb                 =  -2.25      166  |   -2.05 3007 |   -0.20 1792 |  -12.92 2475 |  Hawaii
2724  Maya Summerville          =  -2.26      128  |   -1.75 2890 |   -0.51 2112 |  -13.42 2499 |  Northeastern
2725  Erin Maguire              =  -2.26      242  |   -0.31 1841 |   -1.95 3007 |  -19.47 2792 |  UTRGV
2726  Ryan Davis                =  -2.26      181  |   -1.04 2494 |   -1.22 2702 |  -17.49 2699 |  Queens (NC)
2727  Kyera Thornsbury          =  -2.26      310  |   -0.25 1776 |   -2.02 3025 |   -9.56 2260 |  Jacksonville St.
2728  Karly Fischer             =  -2.27      226  |   -1.86 2939 |   -0.40 2010 |  -11.24 2380 |  Marist
2729  Gemma Wichmann            =  -2.27      208  |   -1.67 2848 |   -0.61 2206 |  -14.71 2578 |  Loyola Chicago
2730  Chasity Wilson            =  -2.28      195  |   -1.43 2706 |   -0.85 2434 |  -25.52 2992 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Mariah Reed-Jones         =  -2.28      223  |   -1.57 2788 |   -0.71 2291 |  -24.24 2949 |  Mississippi Val.
2732  Laura Vera Ramirez        =  -2.29      321  |   -1.53 2767 |   -0.75 2332 |   -9.68 2270 |  New Haven
2733  Julia Webster             =  -2.29      237  |   -1.78 2901 |   -0.51 2116 |  -25.17 2980 |  Stonehill
2734  Zoe Mesuch                =  -2.29      433  |   +0.28 1300 |   -2.57 3130 |  -10.81 2348 |  Navy
2735  Lea Nadolny               =  -2.29      274  |   -2.51 3116 |   +0.22 1377 |  -12.82 2469 |  ULM
2736  Nandinkhusel Nyamjav      =  -2.29      324  |   -0.01 1570 |   -2.28 3093 |  -15.43 2615 |  Tennessee St.
2737  Anna Rodgers              =  -2.30      250  |   -2.00 2993 |   -0.30 1891 |  -24.69 2966 |  Bellarmine
2738  Carley Voce               =  -2.31      116  |   -1.42 2704 |   -0.89 2466 |  -25.40 2987 |  Lafayette
2739  Layke Fields              =  -2.31      150  |   -2.50 3114 |   +0.19 1414 |  -12.45 2452 |  Mercyhurst
2740  Kailee Beaudion-Foliaki   =  -2.31      201  |   -0.25 1780 |   -2.06 3039 |   -8.09 2174 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jayci Allen               =  -2.31      359  |   -0.93 2390 |   -1.38 2788 |   -7.64 2126 |  Indiana St.
2742  Natalia Williams          =  -2.31      204  |   -0.12 1669 |   -2.20 3072 |  -12.33 2448 |  Indiana St.
2743  Arlisha Boston            =  -2.31      105  |   -1.48 2732 |   -0.84 2420 |  -19.91 2810 |  Hampton
2744  Ysabella Von Seipler      =  -2.32      169  |   -1.03 2481 |   -1.29 2751 |  -24.62 2961 |  Cal Poly
2745  Persais Williams          =  -2.32      182  |   -1.53 2769 |   -0.78 2360 |  -20.45 2822 |  Florida A&M
2746  Aaliyah Smith             =  -2.32      298  |   +0.00 1553 |   -2.32 3101 |  -20.75 2834 |  Northern Ariz.
2747  Paris Locke               =  -2.33      268  |   -1.51 2752 |   -0.82 2401 |  -11.46 2394 |  N.C. A&T
2748  Jesslynn Jalomo           =  -2.33      191  |   -1.09 2523 |   -1.24 2714 |  -16.59 2662 |  UTRGV
2749  Laia Monclova             =  -2.34      385  |   -1.41 2697 |   -0.93 2493 |  -15.84 2628 |  Denver
2750  Simran Williams           =  -2.34      124  |   -1.79 2904 |   -0.55 2153 |  -35.75 3137 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Natiah Nelson             =  -2.34      233  |   -1.51 2760 |   -0.83 2408 |   -7.95 2157 |  Toledo
2752  Sumer Lee                 =  -2.34      232  |   -1.45 2714 |   -0.90 2469 |  -18.51 2747 |  Cal Poly
2753  Charlese McClendon        =  -2.35      212  |   -1.72 2878 |   -0.62 2221 |  -15.99 2632 |  Alabama St.
2754  Savannah Davis            =  -2.35      378  |   -0.08 1628 |   -2.27 3089 |   -6.40 2037 |  Tennessee Tech
2755  Kylah Silver              =  -2.35      245  |   -2.30 3071 |   -0.05 1653 |   -9.64 2266 |  Providence
2756  Lily Deng Lual            =  -2.36      104  |   -1.94 2968 |   -0.42 2034 |  -36.55 3142 |  Niagara
2757  Hannah Fields             =  -2.36      322  |   -1.64 2826 |   -0.72 2302 |  -17.51 2700 |  Houston Christian
2758  Laura Frances Willis      =  -2.36      235  |   -1.69 2856 |   -0.67 2257 |  -18.18 2733 |  A&M-Corpus Christi
2759  Laia Izquierdo Altimira   =  -2.36      225  |   -1.82 2917 |   -0.54 2144 |  -10.92 2355 |  Manhattan
2760  Kylani Rookstool          =  -2.36      433  |   -0.09 1636 |   -2.27 3090 |  -16.15 2640 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Tanavia Turpin            =  -2.36      303  |   -2.00 2996 |   -0.36 1959 |  -11.78 2415 |  New Haven
2762  Dresha Moore              =  -2.36      314  |   -1.46 2718 |   -0.91 2479 |  -16.92 2676 |  CSU Bakersfield
2763  Elle Snyder               =  -2.37      274  |   -2.49 3109 |   +0.11 1490 |  -12.73 2466 |  Quinnipiac
2764  Konstantina Mantziori     =  -2.38      248  |   -1.10 2530 |   -1.28 2741 |  -14.14 2538 |  Lindenwood
2765  Kamryn Wilson             =  -2.38      280  |   -1.16 2563 |   -1.22 2698 |   -9.17 2232 |  Lamar University
2766  Hedda Hakanson            =  -2.38      135  |   -1.38 2683 |   -1.00 2548 |  -11.07 2365 |  UMass Lowell
2767  Cadence Dykstra           =  -2.38      277  |   -2.33 3075 |   -0.05 1647 |  -14.55 2567 |  Lindenwood
2768  Delora Pricop             =  -2.38      114  |   -0.56 2078 |   -1.82 2960 |  -33.62 3119 |  Northwestern St.
2769  Dekyra Mitchell           =  -2.39      160  |   -1.11 2539 |   -1.27 2736 |  -34.04 3126 |  Alcorn
2770  Avari Berry               =  -2.39      427  |   -0.64 2149 |   -1.74 2935 |  -10.83 2350 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Kyla Hayes                =  -2.39      230  |   -0.35 1895 |   -2.04 3029 |   -5.22 1941 |  St. Bonaventure
2772  Alexa Hocevar             =  -2.39      371  |   -1.21 2591 |   -1.18 2668 |   -4.48 1876 |  Cleveland St.
2773  Chazlyn Dettor            =  -2.39      240  |   -0.77 2256 |   -1.62 2897 |  -18.74 2755 |  UTRGV
2774  Dylan Tse                 =  -2.39      119  |   -2.13 3030 |   -0.27 1864 |  -23.25 2924 |  UC Riverside
2775  Stella Allison            =  -2.41      313  |   -2.43 3098 |   +0.02 1582 |  -19.76 2803 |  Northwestern St.
2776  Molly Joyce               =  -2.41      348  |   -1.41 2695 |   -1.01 2554 |   -1.46 1618 |  South Dakota
2777  Jaida Cameron             =  -2.42      186  |   -1.14 2554 |   -1.28 2738 |  -23.41 2927 |  UMES
2778  Avery Kelley              =  -2.42      353  |   -0.77 2257 |   -1.65 2906 |  -19.90 2809 |  Evansville
2779  Peyton Olufson            =  -2.42      116  |   -0.77 2260 |   -1.65 2905 |  -10.34 2315 |  Saint Louis
2780  Savannah Stoker           =  -2.42      323  |   +0.63 1042 |   -3.05 3164 |  -14.85 2583 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Nevaeh Dickman            =  -2.42      441  |   -1.37 2681 |   -1.05 2585 |  -17.58 2705 |  Eastern Ill.
2782  Tahjae Hawes              =  -2.43      142  |   -0.77 2261 |   -1.66 2909 |  -13.24 2492 |  Bethune-Cookman
2783  Amarah Streiff            =  -2.44      257  |   -1.02 2473 |   -1.42 2805 |  -13.15 2488 |  Colgate
2784  Iriona Gravley            =  -2.44      160  |   -0.95 2401 |   -1.49 2844 |  -23.57 2932 |  FDU
2785  Lauren Hillesheim         =  -2.44       96  |   -0.39 1930 |   -2.05 3037 |  -25.71 2996 |  North Dakota
2786  Aaliyah Gayles            =  -2.44      322  |   -0.55 2070 |   -1.89 2989 |  -19.45 2791 |  Utah St.
2787  Jailyn Williams           =  -2.45      322  |   -1.87 2945 |   -0.57 2174 |   -3.75 1806 |  Ga. Southern
2788  Summer Henderson          =  -2.45      103  |   -1.93 2962 |   -0.52 2125 |  -21.70 2871 |  Winthrop
2789  Lily Esparza              =  -2.45      128  |   -1.52 2761 |   -0.93 2498 |  -26.25 3014 |  Denver
2790  Lanae Riley               =  -2.45      289  |   -0.39 1931 |   -2.06 3040 |  -17.07 2683 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Ana Zesati                =  -2.46      201  |   -1.00 2453 |   -1.45 2826 |  -14.54 2565 |  Manhattan
2792  Merit Innocent            =  -2.46      294  |   -0.26 1785 |   -2.20 3075 |  -24.76 2967 |  Morgan St.
2793  Sara Menendez             =  -2.46      117  |   -0.88 2344 |   -1.58 2885 |  -25.15 2979 |  Gardner-Webb
2794  Summer Faleafa            =  -2.46      242  |   -1.94 2971 |   -0.52 2121 |  -11.82 2417 |  ULM
2795  Myla Benton               =  -2.47      138  |   -0.96 2407 |   -1.51 2855 |  -11.54 2399 |  Temple
2796  Dianna Blake              =  -2.47      223  |   -1.87 2942 |   -0.60 2199 |  -28.57 3059 |  N.C. Central
2797  Jordyn Coleman            =  -2.48      119  |   -1.41 2696 |   -1.07 2603 |  -20.48 2824 |  Delaware
2798  Imani Warren              =  -2.48      286  |   -1.79 2909 |   -0.69 2275 |   -4.13 1840 |  UTEP
2799  Lilly Amor                =  -2.48      301  |   +0.33 1263 |   -2.81 3152 |   -4.25 1848 |  San Diego
2800  Kate Donovan              =  -2.49      216  |   -1.51 2758 |   -0.97 2530 |   -4.07 1834 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Arissa Jenkins            =  -2.49       99  |   -1.21 2589 |   -1.28 2740 |  -23.52 2930 |  Kennesaw St.
2802  Aaliyah Grant             =  -2.50      256  |   -1.96 2976 |   -0.54 2147 |  -26.15 3009 |  N.C. Central
2803  Kayla Lindsey             =  -2.51      262  |   -1.97 2981 |   -0.54 2141 |  -13.88 2524 |  ULM
2804  Mia Jordan                =  -2.51      193  |   -1.73 2880 |   -0.78 2349 |  -13.10 2486 |  Fla. Atlantic
2805  Tyra Taylor               =  -2.51      239  |   -1.22 2596 |   -1.29 2753 |  -21.91 2880 |  Ark.-Pine Bluff
2806  Olivia Austin             =  -2.51      269  |   -2.57 3121 |   +0.05 1547 |   -9.37 2246 |  Dartmouth
2807  Celina Vilcinskas         =  -2.52      220  |   -2.15 3037 |   -0.37 1977 |  -27.42 3036 |  Charleston So.
2808  Tyra Robinson             =  -2.53      173  |   -1.83 2926 |   -0.69 2277 |  -13.02 2479 |  SIUE
2809  Keanna Coburn             =  -2.53      160  |   -1.47 2726 |   -1.06 2595 |  -26.07 3006 |  Mississippi Val.
2810  Avery Simmons             =  -2.54      132  |   -0.92 2377 |   -1.62 2893 |  -17.91 2725 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Avary Brewer              =  -2.54      116  |   -1.82 2920 |   -0.71 2299 |  -27.90 3046 |  Samford
2812  Yasmyn Palmer             =  -2.54      252  |   -1.15 2558 |   -1.39 2793 |  -21.45 2862 |  Ark.-Pine Bluff
2813  Simone Pugh-Greaves       =  -2.54      100  |   -2.33 3077 |   -0.21 1803 |  -24.60 2958 |  New Haven
2814  Summer Davis              =  -2.55      315  |   -1.76 2892 |   -0.79 2363 |  -23.67 2935 |  Central Mich.
2815  CC Quigley                =  -2.55      123  |   -2.14 3033 |   -0.41 2015 |  -21.67 2869 |  Lipscomb
2816  Olivia Poulivaati         =  -2.55      285  |   -0.59 2105 |   -1.95 3011 |  -14.44 2557 |  Nevada
2817  Ana Milanovic             =  -2.55      138  |   -1.80 2913 |   -0.75 2330 |  -11.06 2363 |  LMU (CA)
2818  Taylor Swanson            =  -2.55      221  |   -2.64 3132 |   +0.08 1520 |  -20.28 2815 |  UC Riverside
2819  Madison Bush-Lewis        =  -2.55      314  |   -3.02 3159 |   +0.47 1120 |   -9.22 2235 |  Winthrop
2820  Kaitlyn Adams             =  -2.56      277  |   -1.77 2897 |   -0.79 2368 |  -33.52 3116 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  London Harris             =  -2.56      167  |   -1.50 2750 |   -1.06 2589 |  -17.63 2708 |  North Dakota
2822  Payton Dunbar             =  -2.56      229  |   -0.44 1972 |   -2.12 3048 |  -12.26 2443 |  Providence
2823  Kendal Moxey              =  -2.56      296  |   -0.62 2134 |   -1.94 3005 |  -19.13 2774 |  Le Moyne
2824  Teniesha Clarke           =  -2.57      219  |   -1.05 2501 |   -1.51 2856 |  -15.31 2609 |  Akron
2825  Teagan Colvin             =  -2.57      377  |   -1.13 2544 |   -1.44 2820 |  -20.71 2832 |  Portland St.
2826  Remy Hearn                =  -2.57      195  |   -1.74 2886 |   -0.83 2414 |  -26.73 3023 |  Houston Christian
2827  Victoria Baker            =  -2.57      379  |   -0.91 2367 |   -1.66 2912 |  -16.22 2645 |  Denver
2828  Claudia Marina Gonzalez   =  -2.58      238  |   -1.00 2451 |   -1.58 2884 |  -21.72 2872 |  Merrimack
2829  Kalise Hill               =  -2.58      278  |   -0.63 2139 |   -1.95 3006 |  -22.64 2910 |  UMES
2830  Kailee Bransford          =  -2.59      169  |   -1.69 2857 |   -0.89 2468 |  -19.31 2782 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  ADENA.WEBSTER             =  -2.60      481  |   -1.47 2724 |   -1.13 2636 |  -12.55 2457 |  South Carolina St.
2832  Sophia Priestley          =  -2.60      155  |   -1.69 2861 |   -0.91 2480 |  -31.83 3105 |  Wagner
2833  Kayten Donley             =  -2.60      449  |   -0.36 1896 |   -2.25 3084 |  -14.58 2568 |  Oral Roberts
2834  Amaris Timmons            =  -2.61      114  |   -1.62 2814 |   -0.99 2537 |  -15.19 2605 |  Purdue Fort Wayne
2835  Peyton Dincher            =  -2.61      118  |   -1.58 2792 |   -1.03 2569 |  -29.49 3076 |  Le Moyne
2836  Niveya Henley             =  -2.61      202  |   -0.33 1865 |   -2.27 3091 |  -19.62 2797 |  Saint Mary's (CA)
2837  Lina Fimbo                =  -2.61      318  |   -1.20 2580 |   -1.41 2801 |  -19.61 2796 |  UTRGV
2838  Ane Valle                 =  -2.61      307  |   -2.14 3036 |   -0.46 2069 |  -10.36 2319 |  FDU
2839  Kayla Hopson              =  -2.61      293  |   -0.81 2298 |   -1.80 2951 |  -13.63 2511 |  Quinnipiac
2840  Braelynn Barnett          =  -2.61      137  |   -1.56 2785 |   -1.05 2581 |  -10.68 2345 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Mireia Mustaros           =  -2.62      340  |   -1.56 2786 |   -1.05 2583 |  -22.83 2914 |  Evansville
2842  Sydney Piekny             =  -2.63      231  |   -0.83 2309 |   -1.80 2954 |  -17.12 2684 |  North Dakota
2843  Yazmin Edwards            =  -2.65      163  |   -2.39 3088 |   -0.26 1858 |  -12.31 2447 |  UMass Lowell
2844  Taylor Johnson            =  -2.65      149  |   -1.66 2843 |   -0.99 2542 |  -28.04 3048 |  Central Mich.
2845  Kailani Merrell           =  -2.65      147  |   -2.02 3001 |   -0.63 2229 |   -8.72 2213 |  George Mason
2846  Marley Jeffers            =  -2.66      236  |   -2.93 3146 |   +0.27 1316 |  -26.72 3022 |  UMES
2847  Lila Posthuma             =  -2.66      249  |   -0.62 2126 |   -2.04 3031 |  -10.10 2296 |  Bradley
2848  Evelyn Tounkara           =  -2.66      334  |   -1.17 2567 |   -1.50 2850 |  -16.39 2648 |  Saint Mary's (CA)
2849  Safiyah Sugapong          =  -2.67      101  |   -1.95 2972 |   -0.72 2307 |  -27.93 3047 |  Denver
2850  Simone Lewis              =  -2.67      150  |   -1.84 2930 |   -0.83 2406 |  -17.67 2709 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Arene Iyekekpolor         =  -2.67      153  |   -1.10 2528 |   -1.58 2882 |  -35.58 3134 |  Alcorn
2852  Sidney Smith              =  -2.67      179  |   -0.47 1998 |   -2.20 3076 |  -11.59 2406 |  Elon
2853  Maryan Eniafe             =  -2.67       99  |   -1.69 2859 |   -0.98 2533 |  -22.05 2888 |  Colgate
2854  Tove Caesar               =  -2.67      313  |   -0.63 2136 |   -2.05 3035 |  -17.80 2718 |  Houston Christian
2855  Kyleigh Brown             =  -2.68      392  |   -0.23 1761 |   -2.45 3115 |  -20.39 2819 |  Portland St.
2856  Deniya Thornton           =  -2.68      248  |   -2.37 3085 |   -0.30 1895 |  -35.44 3133 |  Southern U.
2857  Nyodie Guerard            =  -2.69      331  |   -2.35 3081 |   -0.34 1940 |  -23.63 2934 |  Mount St. Mary's
2858  Kara Bartels              =  -2.69      235  |   -2.30 3072 |   -0.39 1998 |  -26.22 3012 |  Central Mich.
2859  Ella Pelletier            =  -2.69      322  |   -0.86 2328 |   -1.84 2968 |  -22.98 2916 |  Stonehill
2860  Avery Blue                =  -2.70      145  |   -2.04 3003 |   -0.65 2247 |  -36.75 3146 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Grace Okih                =  -2.70      177  |   -1.01 2462 |   -1.69 2922 |  -26.47 3018 |  Wright St.
2862  Kyori Lloyd               =  -2.70      131  |   -1.93 2966 |   -0.77 2344 |  -25.56 2994 |  UC Riverside
2863  Dylande Innocent          =  -2.72      145  |   -0.80 2284 |   -1.92 3000 |  -25.09 2978 |  Presbyterian
2864  Tre'Miyah Berry           =  -2.72      174  |   -1.50 2748 |   -1.22 2700 |  -21.49 2863 |  UNC Asheville
2865  Yasmeen Brightwell        =  -2.72      139  |   -0.99 2446 |   -1.73 2930 |  -26.46 3016 |  Presbyterian
2866  Anistan Leu               =  -2.72      217  |   -2.21 3052 |   -0.51 2115 |  -18.75 2757 |  Omaha
2867  Aaliyah Broadus           =  -2.72      175  |   -1.65 2837 |   -1.07 2602 |  -10.67 2343 |  Wichita St.
2868  Leah Middleton            =  -2.73      442  |   -1.02 2478 |   -1.71 2925 |  -10.32 2314 |  NIU
2869  Sol Depetris              =  -2.74      172  |   -0.28 1805 |   -2.47 3118 |  -13.99 2530 |  Bowling Green
2870  Cassidy Gladney           =  -2.74      253  |   -1.11 2538 |   -1.63 2901 |  -19.30 2781 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Eli Clark                 =  -2.75      343  |   -1.72 2876 |   -1.03 2574 |  -18.07 2731 |  Le Moyne
2872  London Gamble             =  -2.75      251  |   -1.97 2980 |   -0.79 2365 |  -19.63 2798 |  UC Riverside
2873  Mimi Lazarevic            =  -2.76       99  |   -0.94 2396 |   -1.81 2958 |  -28.08 3050 |  UT Martin
2874  Kenedie Haruna            =  -2.76      223  |   -1.25 2615 |   -1.51 2857 |  -19.37 2787 |  Niagara
2875  Raven LeXander            =  -2.76      181  |   -1.89 2949 |   -0.87 2452 |  -22.33 2898 |  Stetson
2876  Cristen Carter            =  -2.77      246  |   -1.91 2956 |   -0.85 2435 |  -22.07 2889 |  Penn St.
2877  Shun'teria Anumele        =  -2.77      144  |   -1.83 2924 |   -0.94 2506 |  -29.33 3073 |  Alabama A&M
2878  Krystal Haddock           =  -2.77      227  |   -1.96 2978 |   -0.81 2388 |  -22.33 2897 |  Presbyterian
2879  Jadaya Branch             =  -2.78      366  |   -1.12 2542 |   -1.66 2911 |  -23.85 2941 |  LSU New Orleans
2880  Maya Anderson             =  -2.78      246  |   -1.64 2827 |   -1.14 2639 |  -11.14 2375 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Alexa Washington          =  -2.78      283  |   -1.79 2903 |   -1.00 2544 |  -10.24 2307 |  North Florida
2882  Katarina Veljovic         =  -2.79      247  |   -1.59 2801 |   -1.21 2684 |  -24.44 2951 |  Niagara
2883  Amber Howard              =  -2.80      242  |   -1.22 2598 |   -1.57 2880 |  -22.65 2911 |  Coppin St.
2884  Yasmine Djibril           =  -2.80      292  |   -1.97 2982 |   -0.83 2410 |  -13.56 2505 |  Canisius
2885  Janiya Murphy             =  -2.80      153  |   -1.59 2797 |   -1.21 2691 |  -33.28 3113 |  Prairie View
2886  Sydney Pettis             =  -2.80      121  |   -1.85 2935 |   -0.95 2509 |  -41.75 3170 |  Texas Southern
2887  Madeline Gibbs            =  -2.80      185  |   -1.56 2781 |   -1.25 2721 |   -4.35 1861 |  Eastern Wash.
2888  Anaja Hall                =  -2.81      117  |   -2.06 3011 |   -0.74 2323 |  -47.33 3182 |  Southern U.
2889  Ebere Egbirika            =  -2.81      165  |   -1.20 2582 |   -1.61 2892 |  -27.60 3042 |  Saint Peter's
2890  Zala Srot                 =  -2.82      239  |   -1.60 2806 |   -1.22 2697 |   -9.16 2231 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Maria Kealy               =  -2.82      230  |   -0.56 2080 |   -2.26 3087 |  -15.13 2600 |  Quinnipiac
2892  Tyler Jones               =  -2.83      203  |   -1.25 2619 |   -1.58 2883 |  -25.26 2983 |  UT Martin
2893  Taylor Donaldson          =  -2.83      278  |   -1.42 2702 |   -1.42 2803 |  -18.90 2762 |  Wyoming
2894  Mya Mayberry              =  -2.83      133  |   -1.29 2639 |   -1.54 2866 |  -21.24 2853 |  North Florida
2895  Alexis Swillis            =  -2.83      307  |   -1.65 2839 |   -1.18 2666 |  -14.42 2554 |  Nevada
2896  Naima Diawara             =  -2.83      285  |   -1.23 2600 |   -1.60 2890 |   -8.33 2189 |  Detroit Mercy
2897  Lillian Merow             =  -2.84      145  |   -0.66 2159 |   -2.18 3070 |  -30.61 3093 |  Southeastern La.
2898  Mercy Lasu                =  -2.84      110  |   -1.97 2979 |   -0.88 2455 |  -38.27 3159 |  Morgan St.
2899  Olivia Hilliard           =  -2.84      192  |   -1.36 2671 |   -1.49 2842 |  -10.47 2329 |  East Carolina
2900  Anja Bukvic               =  -2.85      154  |   -1.01 2463 |   -1.84 2969 |  -12.48 2454 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aaliyah Baldwin           =  -2.85      350  |   -2.06 3010 |   -0.79 2372 |  -18.01 2728 |  Georgia St.
2902  Candela Garcia-Escribano  =  -2.85      361  |   -3.00 3155 |   +0.15 1458 |  -19.18 2775 |  Stetson
2903  Ebony Taylor-Smith        =  -2.85      226  |   -0.54 2059 |   -2.31 3099 |  -22.99 2919 |  Long Beach St.
2904  Sara Basaran              =  -2.86      298  |   -1.32 2651 |   -1.55 2870 |  -25.91 3003 |  Northern Ky.
2905  Haley Poser               =  -2.87      285  |   -1.10 2532 |   -1.76 2940 |  -16.24 2646 |  Lafayette
2906  Daniella Matus            =  -2.87      154  |   -0.96 2413 |   -1.90 2995 |  -17.86 2722 |  Delaware
2907  Tocarra Johnson           =  -2.87      131  |   -2.09 3021 |   -0.78 2351 |  -17.71 2712 |  Winthrop
2908  Aloni Oliver              =  -2.88      159  |   -0.62 2128 |   -2.26 3088 |  -24.63 2962 |  CSU Bakersfield
2909  Bella Edwards             =  -2.88      103  |   -1.32 2655 |   -1.55 2875 |  -23.57 2931 |  Kansas City
2910  Ashley Buragas            =  -2.88      290  |   -1.79 2906 |   -1.09 2615 |  -18.83 2760 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Dariasia Pitts            =  -2.88      231  |   -2.34 3080 |   -0.54 2143 |  -19.96 2811 |  UNC Asheville
2912  Oliwia Pelka              =  -2.89      301  |   -1.01 2468 |   -1.88 2982 |  -15.76 2623 |  Eastern Mich.
2913  Aretha Linger             =  -2.89      275  |   -1.36 2674 |   -1.53 2863 |  -20.82 2837 |  Presbyterian
2914  Lily Ba                   =  -2.89      108  |   -1.73 2884 |   -1.16 2655 |  -21.31 2856 |  Wichita St.
2915  Ella Wedin                =  -2.90      190  |   -1.39 2686 |   -1.51 2854 |  -22.28 2895 |  Saint Mary's (CA)
2916  Abby Price                =  -2.90      221  |   -1.99 2992 |   -0.91 2478 |  -19.44 2790 |  Maine
2917  Jolie Mantz               =  -2.91      232  |   -2.49 3112 |   -0.41 2023 |  -20.53 2827 |  South Alabama
2918  Nyah Hardy                =  -2.91      167  |   -1.92 2958 |   -0.99 2541 |  -24.60 2959 |  Eastern Ill.
2919  Sydney Postell            =  -2.91      149  |   -1.59 2799 |   -1.32 2765 |  -26.10 3008 |  Le Moyne
2920  Da'Naya Ross              =  -2.92      389  |   -0.06 1614 |   -2.85 3155 |  -24.35 2950 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Allia von Schlegell       =  -2.93      379  |   -1.00 2448 |   -1.93 3004 |  -13.22 2491 |  Valparaiso
2922  Grace Lanier              =  -2.93      425  |   -1.01 2460 |   -1.93 3001 |  -16.76 2669 |  Georgia St.
2923  Kiyla Fowler              =  -2.93      214  |   -1.02 2475 |   -1.91 2998 |  -25.96 3004 |  Mount St. Mary's
2924  Alecia Doyle              =  -2.94      268  |   -2.17 3041 |   -0.76 2340 |  -12.48 2453 |  NIU
2925  Hailey Buckman            =  -2.95      344  |   -0.84 2317 |   -2.11 3046 |  -21.16 2848 |  Southeast Mo. St.
2926  Jada Collins              =  -2.96       98  |   -1.77 2896 |   -1.19 2676 |  -35.58 3135 |  Georgia St.
2927  Emilie Sorensen           =  -2.96      383  |   -1.94 2967 |   -1.03 2567 |  -11.17 2379 |  NIU
2928  Lenora Nkangwen           =  -2.97      185  |   -2.13 3031 |   -0.84 2418 |  -30.20 3089 |  Mount St. Mary's
2929  Kellyn Hunter             =  -2.97      159  |   -1.47 2729 |   -1.50 2851 |  -28.98 3067 |  Bellarmine
2930  Asia Keels                =  -2.98      261  |   -1.48 2736 |   -1.49 2845 |  -20.84 2839 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Morgan Boyd               =  -2.98      166  |   -0.23 1766 |   -2.75 3145 |  -21.97 2882 |  McNeese
2932  Ruzgar Christina Boyle    =  -2.98      136  |   -2.10 3024 |   -0.88 2460 |  -18.54 2749 |  Manhattan
2933  Dallas Pierce             =  -2.99      106  |   -1.93 2963 |   -1.06 2591 |  -33.43 3114 |  Delaware St.
2934  Kaelyn Flowers            =  -2.99      326  |   -1.00 2450 |   -1.99 3018 |  -15.13 2601 |  Kennesaw St.
2935  Emma Dasovich             =  -2.99      254  |   -1.25 2612 |   -1.75 2936 |  -24.51 2953 |  Northern Ariz.
2936  Gianna Ericksen           =  -3.01      253  |   -1.73 2882 |   -1.27 2737 |  -29.75 3080 |  LSU New Orleans
2937  Olivia Alvarez            =  -3.01      386  |   -1.97 2984 |   -1.04 2578 |  -12.98 2476 |  Maine
2938  Carlota Rey Martinez      =  -3.02      137  |   -2.02 3000 |   -1.00 2546 |  -17.91 2724 |  Bradley
2939  Kayla Martin              =  -3.02      251  |   -2.71 3137 |   -0.31 1900 |  -21.15 2847 |  Gardner-Webb
2940  Nikki Stanic              =  -3.02      227  |   -1.18 2574 |   -1.84 2971 |  -17.59 2706 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Dessirae Ulmer            =  -3.03      137  |   -1.55 2776 |   -1.48 2838 |  -29.49 3077 |  Cal Poly
2942  Kendall Dykstra           =  -3.03      234  |   -0.80 2292 |   -2.23 3078 |  -19.32 2783 |  Utah Tech
2943  Solene Jackson            =  -3.03      176  |   -1.98 2987 |   -1.06 2590 |  -16.62 2664 |  Jacksonville St.
2944  Isys Dunphy               =  -3.04      133  |   -1.61 2807 |   -1.43 2810 |  -25.07 2976 |  Central Conn. St.
2945  Sophie Chard Peloquin     =  -3.04      114  |   -0.46 1988 |   -2.58 3132 |  -29.78 3082 |  UT Martin
2946  Leah Bullard              =  -3.04      180  |   -2.25 3058 |   -0.79 2370 |  -25.74 2997 |  Northern Ariz.
2947  Armanda Sindalawa         =  -3.05      279  |   -2.12 3028 |   -0.93 2496 |   -8.33 2190 |  UTEP
2948  Lakresha Edwards          =  -3.05      376  |   -2.14 3035 |   -0.91 2475 |   -3.09 1744 |  Fordham
2949  Giselle Dogan             =  -3.05      142  |   -1.23 2599 |   -1.82 2962 |  -19.37 2786 |  SIUE
2950  Reese Roggenburk          =  -3.06      232  |   -2.40 3090 |   -0.67 2256 |  -25.86 3000 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Regan Juenemann           =  -3.08      104  |   -1.92 2961 |   -1.16 2654 |  -30.21 3090 |  Omaha
2952  Sophia Georgiades         =  -3.09      349  |   -1.70 2864 |   -1.39 2792 |  -10.35 2318 |  Boston U.
2953  Shania Nichols            =  -3.09      182  |   -1.28 2634 |   -1.81 2957 |  -18.66 2752 |  Kennesaw St.
2954  Selenay Tanik             =  -3.09      355  |   -0.91 2369 |   -2.18 3068 |  -23.22 2923 |  Charleston So.
2955  Stella Sgro               =  -3.09      150  |   -2.08 3019 |   -1.01 2557 |  -38.36 3160 |  Wagner
2956  Noemi Arvai               =  -3.09      296  |   -1.70 2866 |   -1.39 2795 |  -22.44 2903 |  Long Beach St.
2957  Molly Masingale           =  -3.09      288  |   -1.78 2900 |   -1.32 2760 |  -14.08 2535 |  Wofford
2958  Caroline Eaglin           =  -3.10      209  |   -2.00 2997 |   -1.09 2618 |  -28.19 3054 |  Northern Ky.
2959  Addison Melton            =  -3.11      333  |   -0.79 2280 |   -2.31 3098 |  -15.71 2620 |  Tennessee St.
2960  Taziya Harris             =  -3.12      172  |   -1.13 2549 |   -1.98 3017 |  -28.60 3062 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jamaria Freeman           =  -3.12      323  |   -2.28 3068 |   -0.84 2423 |  -17.74 2714 |  UNC Asheville
2962  Janessa Williams          =  -3.12      322  |   -1.65 2833 |   -1.47 2833 |  -14.93 2587 |  LIU
2963  Heidi Smith               =  -3.13      348  |   -1.93 2964 |   -1.20 2682 |  -16.41 2649 |  Morehead St.
2964  Keelie Kronberger         =  -3.14      289  |   -0.98 2431 |   -2.15 3060 |  -17.51 2701 |  Oral Roberts
2965  Elena Bertrand            =  -3.14      206  |   -2.40 3093 |   -0.74 2319 |  -18.36 2740 |  Lipscomb
2966  Indiya Bowen              =  -3.14      313  |   -1.07 2510 |   -2.07 3041 |  -21.68 2870 |  Ark.-Pine Bluff
2967  Bray'ana Miles            =  -3.15      465  |   -1.92 2960 |   -1.23 2706 |  -21.91 2879 |  Coppin St.
2968  Camryn Golston            =  -3.15      321  |   -0.59 2101 |   -2.56 3128 |  -19.41 2789 |  South Alabama
2969  Mariah Jones              =  -3.16      157  |   -1.30 2642 |   -1.86 2979 |  -33.81 3122 |  Delaware St.
2970  Kailey Kalet              =  -3.16      213  |   -1.04 2493 |   -2.13 3051 |  -14.26 2541 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Phoena Dadson             =  -3.17      111  |   -1.70 2863 |   -1.47 2831 |  -35.64 3136 |  Stonehill
2972  Sumayah McIntosh          =  -3.17      126  |   -2.52 3117 |   -0.65 2246 |  -30.15 3088 |  Alabama A&M
2973  Yar Manyiel               =  -3.17      164  |   -2.50 3113 |   -0.68 2266 |  -25.03 2975 |  Southeast Mo. St.
2974  Eryn McKinzie             =  -3.18      288  |   -1.70 2865 |   -1.48 2836 |  -24.21 2948 |  Southeastern La.
2975  Megan Sias                =  -3.21      244  |   -0.75 2238 |   -2.46 3117 |  -29.82 3084 |  Stonehill
2976  Praise Matthews           =  -3.21      131  |   -2.53 3118 |   -0.68 2272 |  -29.23 3071 |  Le Moyne
2977  Hillary Offing            =  -3.22      178  |   -1.49 2740 |   -1.73 2932 |  -19.38 2788 |  Valparaiso
2978  Aunyai' Deere             =  -3.22      304  |   -1.25 2611 |   -1.97 3016 |  -23.78 2937 |  Chicago St.
2979  Kati Ollilainen           =  -3.22      324  |   -2.95 3149 |   -0.28 1874 |  -17.38 2696 |  Wyoming
2980  Amaya Shaw                =  -3.23      253  |   -1.38 2684 |   -1.84 2974 |  -21.30 2855 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Aliza Murray              =  -3.23      156  |   -2.42 3095 |   -0.81 2385 |  -30.32 3091 |  UMES
2982  Laila Hankerson           =  -3.23      241  |   -2.05 3006 |   -1.18 2670 |  -16.47 2654 |  Colgate
2983  Mireia Jurado             =  -3.24      218  |   -1.28 2636 |   -1.95 3010 |  -16.26 2647 |  Loyola Chicago
2984  Kate Allard               =  -3.24      375  |   -0.51 2032 |   -2.74 3143 |   -9.91 2284 |  Boston U.
2985  Corynne Hauser            =  -3.24      156  |   -1.04 2487 |   -2.21 3077 |  -18.64 2751 |  Kent St.
2986  Maya McCorkle             =  -3.26      333  |   -2.69 3134 |   -0.57 2173 |  -27.43 3037 |  Delaware St.
2987  Paula Acin                =  -3.27      168  |   -3.03 3160 |   -0.24 1825 |  -11.42 2391 |  FIU
2988  Janae Tyler               =  -3.27      157  |   -1.65 2835 |   -1.62 2894 |  -26.64 3020 |  Kent St.
2989  Kayla Sullivan            =  -3.29      149  |   -1.51 2754 |   -1.78 2946 |  -23.99 2942 |  Kennesaw St.
2990  Aliyah Collins            =  -3.32      361  |   -1.04 2491 |   -2.28 3092 |  -21.85 2876 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jasmine Felton            =  -3.32      393  |   -0.97 2422 |   -2.34 3105 |  -17.98 2727 |  Campbell
2992  Iva Medugorac             =  -3.34      367  |   -1.85 2937 |   -1.48 2840 |  -24.03 2944 |  Charleston So.
2993  Kenadi Banks              =  -3.34      138  |   -1.41 2698 |   -1.93 3003 |  -42.55 3172 |  N.C. Central
2994  Zaria Hurston             =  -3.35      246  |   -2.21 3053 |   -1.14 2640 |  -38.99 3162 |  Southern U.
2995  Jailynn Clayton           =  -3.35      288  |   -2.67 3133 |   -0.69 2273 |  -23.82 2939 |  UMES
2996  Ava Sollenne              =  -3.37      152  |   -1.35 2664 |   -2.02 3026 |  -20.58 2829 |  Quinnipiac
2997  Corniya Clay              =  -3.37      234  |   -1.73 2883 |   -1.63 2899 |  -16.82 2671 |  Canisius
2998  Laynee Torres-Kahapea     =  -3.37      345  |   -1.32 2653 |   -2.05 3036 |  -21.81 2874 |  Portland St.
2999  Lihi Azouri               =  -3.38      194  |   -1.04 2489 |   -2.34 3104 |  -21.98 2883 |  Saint Mary's (CA)
3000  Diamond Fields            =  -3.38      158  |   -1.85 2933 |   -1.53 2862 |  -12.83 2471 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Molly Corcoran            =  -3.38      114  |   -0.88 2348 |   -2.50 3121 |  -25.29 2984 |  Colgate
3002  Neta Mayshar              =  -3.39      121  |   -1.85 2936 |   -1.54 2864 |  -16.55 2660 |  Vermont
3003  Shaniyah McCarthy         =  -3.40      152  |   -0.92 2374 |   -2.49 3120 |  -27.65 3043 |  Florida A&M
3004  Kendal Robinson           =  -3.40      200  |   -1.50 2749 |   -1.90 2994 |  -10.34 2316 |  Wichita St.
3005  Talia Harris              =  -3.41      281  |   -1.48 2734 |   -1.93 3002 |  -19.85 2808 |  Kent St.
3006  Julieta Ceja              =  -3.41      411  |   -3.57 3179 |   +0.16 1446 |  -17.80 2719 |  South Alabama
3007  Olivia Borsutzki          =  -3.42      269  |   -2.48 3107 |   -0.93 2499 |  -24.02 2943 |  Merrimack
3008  Samari Taylor             =  -3.42      346  |   -1.62 2811 |   -1.81 2956 |  -25.45 2989 |  Coppin St.
3009  Sana'a Garrett            =  -3.43      277  |   -1.79 2910 |   -1.63 2900 |  -21.88 2877 |  Norfolk St.
3010  Natalie Huff              =  -3.43      315  |   -1.28 2632 |   -2.15 3058 |  -23.22 2922 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Joy Osigwe                =  -3.43      136  |   -1.26 2620 |   -2.18 3067 |  -21.21 2850 |  Fordham
3012  Mikayla Taborn            =  -3.44      159  |   -2.38 3086 |   -1.06 2593 |  -25.88 3002 |  Campbell
3013  Izabella Asp              =  -3.44      165  |   -0.88 2345 |   -2.56 3129 |  -14.47 2558 |  UMass Lowell
3014  Jayla Koser               =  -3.45      287  |   -2.19 3043 |   -1.26 2726 |  -27.12 3031 |  Mount St. Mary's
3015  Erin Henry                =  -3.45      290  |   -2.20 3049 |   -1.24 2719 |  -15.82 2625 |  ULM
3016  Katie Leonard             =  -3.45      259  |   -1.61 2809 |   -1.84 2973 |  -14.54 2566 |  Cornell
3017  Favour Anyaele            =  -3.45      261  |   -2.94 3148 |   -0.51 2118 |  -22.34 2900 |  Stetson
3018  Ella Meabon               =  -3.46      307  |   -2.31 3073 |   -1.15 2645 |  -14.49 2559 |  Colgate
3019  Karmen McDuffie           =  -3.46      103  |   -1.74 2889 |   -1.72 2929 |  -41.74 3169 |  Mount St. Mary's
3020  Zoe Newland               =  -3.47      308  |   -1.70 2867 |   -1.77 2942 |  -22.33 2899 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Cadence Johnson           =  -3.47      159  |   -2.34 3078 |   -1.13 2635 |  -21.74 2873 |  UAlbany
3022  Breana Delaney            =  -3.49      260  |   -1.80 2914 |   -1.69 2920 |  -26.89 3027 |  Stonehill
3023  Annika Corcoran           =  -3.50      193  |   -2.71 3135 |   -0.79 2369 |  -13.75 2516 |  Cleveland St.
3024  Nyaluak Dak               =  -3.50      194  |   -1.25 2617 |   -2.25 3083 |  -22.62 2909 |  Omaha
3025  Jade Campbell             =  -3.50      136  |   -1.69 2858 |   -1.81 2955 |  -37.35 3150 |  Niagara
3026  Clara Glad                =  -3.50      417  |   -1.87 2944 |   -1.63 2898 |  -19.80 2805 |  Eastern Ill.
3027  Chloe Sisco               =  -3.51      214  |   -2.44 3101 |   -1.07 2599 |  -27.58 3041 |  Chicago St.
3028  Ahmani Klabunde           =  -3.51      241  |   -0.92 2373 |   -2.60 3133 |  -16.49 2655 |  Queens (NC)
3029  Bailey Burns              =  -3.52      190  |   -2.46 3104 |   -1.06 2592 |  -43.75 3177 |  Texas Southern
3030  Jamie Kent                =  -3.52      352  |   -1.37 2682 |   -2.15 3056 |  -20.58 2830 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ava Smith                 =  -3.52      302  |   -1.74 2885 |   -1.79 2948 |  -17.60 2707 |  Utah Tech
3032  Maren McKenna             =  -3.53      119  |   -2.19 3046 |   -1.33 2775 |  -21.82 2875 |  Utah Valley
3033  Kaylynn Janes             =  -3.53      173  |   -3.04 3162 |   -0.49 2098 |  -22.81 2913 |  UNI
3034  Nahia Esnaola             =  -3.54      193  |   -1.62 2813 |   -1.92 2999 |  -36.55 3141 |  Wagner
3035  Asia Wilson               =  -3.55      305  |   -1.32 2650 |   -2.23 3080 |  -13.31 2493 |  Buffalo
3036  Jade Brown                =  -3.55      245  |   -3.28 3171 |   -0.27 1871 |  -19.68 2799 |  Omaha
3037  Kennedy Coles             =  -3.55      188  |   -1.87 2943 |   -1.68 2918 |  -28.41 3057 |  Niagara
3038  Jaida Helm                =  -3.56      247  |   -1.22 2595 |   -2.34 3103 |  -30.84 3096 |  Delaware St.
3039  Alana Shields             =  -3.57      179  |   -1.33 2659 |   -2.24 3081 |  -37.57 3155 |  Prairie View
3040  Lena Most                 =  -3.57      122  |   -0.69 2192 |   -2.88 3158 |  -31.14 3099 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jaela Smith               =  -3.58      192  |   -2.19 3045 |   -1.39 2794 |  -37.56 3154 |  Alcorn
3042  Rylan Buschell            =  -3.58      256  |   -2.95 3150 |   -0.64 2231 |  -28.57 3060 |  Central Mich.
3043  Vanessa Wimberly          =  -3.60      260  |   -1.84 2928 |   -1.76 2939 |  -24.61 2960 |  Alabama A&M
3044  Amy Pateman               =  -3.62      124  |   -1.73 2881 |   -1.88 2985 |  -30.89 3097 |  UC Riverside
3045  Faye Williams             =  -3.62      235  |   -2.58 3123 |   -1.04 2575 |  -26.77 3024 |  Southeast Mo. St.
3046  Emerson Thompson          =  -3.63      264  |   -1.68 2853 |   -1.95 3009 |  -22.16 2892 |  Campbell
3047  Noelle Hubert             =  -3.65      335  |   -2.20 3048 |   -1.45 2824 |  -26.65 3021 |  Northern Ky.
3048  Marianah Achol            =  -3.66      265  |   -1.93 2965 |   -1.74 2933 |  -37.55 3153 |  Texas Southern
3049  Payton Miller             =  -3.68      332  |   -2.25 3060 |   -1.43 2811 |  -20.46 2823 |  Northwestern St.
3050  Dezuray McGill            =  -3.69      225  |   -2.25 3061 |   -1.44 2818 |  -16.06 2634 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Briana Young              =  -3.70      181  |   -2.23 3055 |   -1.47 2830 |  -18.19 2735 |  Buffalo
3052  Sidney Skrobot            =  -3.72      147  |   -3.17 3168 |   -0.55 2151 |  -26.20 3011 |  Western Ill.
3053  Sophia Zufelt             =  -3.73      287  |   -1.55 2779 |   -2.17 3066 |  -18.81 2759 |  Utah Tech
3054  Leigha Acoff              =  -3.73      192  |   -2.04 3004 |   -1.69 2919 |  -34.06 3127 |  Bellarmine
3055  Michaela Bogans           =  -3.73      328  |   -3.28 3172 |   -0.45 2062 |  -34.26 3131 |  Texas Southern
3056  Nicora Patrick            =  -3.74      143  |   -1.97 2983 |   -1.76 2941 |  -24.55 2956 |  Central Conn. St.
3057  Gaia Castelli             =  -3.74      261  |   -1.59 2802 |   -2.14 3055 |  -27.48 3039 |  Northern Ky.
3058  Danaeja Romero- Ah Sam    =  -3.76      286  |   -1.34 2661 |   -2.42 3112 |  -24.58 2957 |  Georgia St.
3059  Laura Ring                =  -3.76      258  |   -1.63 2817 |   -2.13 3053 |  -13.85 2522 |  Manhattan
3060  Payton Futch              =  -3.76      188  |   -2.27 3067 |   -1.48 2839 |  -23.58 2933 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Demya Porter              =  -3.76      219  |   -2.26 3066 |   -1.50 2852 |  -37.62 3156 |  Southern U.
3062  Kailyn Berry              =  -3.77      236  |   -1.65 2828 |   -2.12 3049 |  -26.24 3013 |  Long Beach St.
3063  Princess Anderson         =  -3.78      346  |   -2.16 3039 |   -1.62 2895 |  -27.48 3038 |  Grambling
3064  Rosie Akot                =  -3.78      143  |   -3.00 3156 |   -0.78 2356 |  -33.91 3123 |  Long Beach St.
3065  DeAvion Wilson            =  -3.78      344  |   -1.82 2921 |   -1.96 3012 |  -33.54 3117 |  Texas Southern
3066  Mackenzie Joseph          =  -3.81      169  |   -2.08 3016 |   -1.73 2931 |  -34.24 3130 |  LSU New Orleans
3067  TRINITY.BUTLER            =  -3.82      259  |   -2.26 3064 |   -1.56 2877 |  -17.41 2697 |  South Carolina St.
3068  Amira Ofunniyin           =  -3.82      189  |   -2.61 3129 |   -1.21 2688 |  -25.18 2981 |  Gardner-Webb
3069  Sophia Ross               =  -3.84      146  |   -2.57 3122 |   -1.26 2730 |  -27.85 3044 |  UNC Asheville
3070  Annarose Tyre             =  -3.84      373  |   -0.48 2008 |   -3.35 3176 |  -14.41 2551 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Nihoa Dunn                =  -3.85      314  |   -0.62 2133 |   -3.23 3171 |  -23.83 2940 |  Portland St.
3072  Maja Dilen                =  -3.86      240  |   -1.63 2818 |   -2.23 3079 |  -24.68 2965 |  Wright St.
3073  Triniti Ralston           =  -3.87      253  |   -2.41 3094 |   -1.46 2827 |  -29.03 3068 |  Bellarmine
3074  Lucia Chico Fernandez     =  -3.88      128  |   -1.71 2871 |   -2.16 3065 |  -36.48 3139 |  Long Beach St.
3075  Jah'Nae Stevens           =  -3.88      131  |   -1.56 2782 |   -2.32 3100 |  -28.24 3055 |  Central Conn. St.
3076  Sille-Liis Mölder         =  -3.88      229  |   -2.00 2994 |   -1.88 2983 |  -22.04 2887 |  A&M-Corpus Christi
3077  Sarah Hurley              =  -3.90      251  |   -1.66 2841 |   -2.24 3082 |  -13.70 2513 |  Cleveland St.
3078  Aaliyah Youngblood        =  -3.94      390  |   -0.27 1794 |   -3.67 3183 |   -8.71 2212 |  Indiana St.
3079  Niah Rhodes               =  -3.95      244  |   -0.45 1981 |   -3.51 3180 |  -22.00 2886 |  Florida A&M
3080  Makayla Legette           =  -3.95      300  |   -2.46 3105 |   -1.50 2848 |  -21.92 2881 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Chrishunti Walker         =  -3.96      116  |   -2.48 3106 |   -1.48 2837 |  -47.44 3183 |  Alcorn
3082  Lauren Nelson             =  -3.96      190  |   -1.82 2918 |   -2.14 3054 |  -39.66 3164 |  Alcorn
3083  Taryn Thompson            =  -3.97      187  |   -2.60 3126 |   -1.36 2784 |  -26.95 3029 |  Gardner-Webb
3084  Nina Višnjevac            =  -3.99      181  |   -0.58 2092 |   -3.41 3177 |  -22.10 2890 |  American
3085  Blessing Teamer           =  -4.00      162  |   -2.42 3097 |   -1.57 2881 |  -33.21 3112 |  Little Rock
3086  Delaney Cooper            =  -4.00      194  |   -2.15 3038 |   -1.85 2978 |  -30.75 3095 |  Coppin St.
3087  Natalie Barnes            =  -4.01      229  |   -2.19 3044 |   -1.82 2963 |  -23.08 2921 |  Samford
3088  Jazlyn Johnson            =  -4.02      119  |   -1.62 2816 |   -2.39 3110 |  -47.11 3180 |  Alcorn
3089  Mia Smith                 =  -4.03      175  |   -1.87 2941 |   -2.16 3064 |  -28.07 3049 |  Lipscomb
3090  Lamaria Estridge          =  -4.03      213  |   -1.22 2594 |   -2.81 3151 |  -26.09 3007 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Valentina Vrcan           =  -4.03      296  |   -2.08 3017 |   -1.95 3008 |  -16.99 2680 |  Central Conn. St.
3092  Asha Walker               =  -4.04      150  |   -2.20 3047 |   -1.84 2970 |  -30.42 3092 |  A&M-Corpus Christi
3093  Tacko Sy                  =  -4.04      130  |   -2.04 3005 |   -2.00 3021 |  -43.11 3173 |  Bellarmine
3094  Marina Artero             =  -4.06      435  |   -2.71 3136 |   -1.35 2779 |  -23.68 2936 |  Evansville
3095  Dejah Morris              =  -4.07      219  |   -1.91 2955 |   -2.16 3061 |  -37.50 3152 |  Texas Southern
3096  Jordan Jackson            =  -4.07      384  |   -0.58 2095 |   -3.49 3179 |  -18.02 2729 |  Houston Christian
3097  Madison Holden            =  -4.07      350  |   -0.76 2247 |   -3.31 3174 |  -26.00 3005 |  Grambling
3098  Terren Coffil             =  -4.08      359  |   -1.26 2621 |   -2.82 3153 |  -20.43 2821 |  South Alabama
3099  Ixana Winters             =  -4.08      357  |   -2.17 3040 |   -1.90 2996 |  -25.08 2977 |  Mississippi Val.
3100  Dacarra Ward              =  -4.10      270  |   -1.98 2989 |   -2.12 3050 |  -24.67 2964 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Sierra Chambers           =  -4.11      345  |   -2.33 3076 |   -1.78 2945 |  -13.98 2529 |  Nevada
3102  Mazzy O'Brien             =  -4.13      213  |   -2.82 3141 |   -1.31 2757 |  -29.12 3070 |  Chicago St.
3103  Coumba Keita              =  -4.13      204  |   -3.23 3170 |   -0.90 2473 |  -32.90 3110 |  Bellarmine
3104  Micah Cooper              =  -4.14      240  |   -1.06 2506 |   -3.08 3166 |  -32.73 3109 |  Southeastern La.
3105  JADORE.HAYES.HAYES        =  -4.15      289  |   -1.60 2804 |   -2.55 3127 |  -19.12 2773 |  South Carolina St.
3106  Leekaya Burke Perryman    =  -4.18      137  |   -1.63 2824 |   -2.54 3126 |  -35.37 3132 |  Omaha
3107  Tajenae Gooden            =  -4.19      350  |   -0.49 2010 |   -3.70 3184 |  -31.18 3100 |  LSU New Orleans
3108  Violeta Rojas             =  -4.19      259  |   -2.49 3110 |   -1.70 2924 |  -27.10 3030 |  Niagara
3109  Jordan Brooks             =  -4.20      209  |   -2.23 3056 |   -1.97 3014 |  -25.86 3001 |  Gardner-Webb
3110  Sophie Locatelli          =  -4.22      384  |   -2.98 3151 |   -1.24 2720 |  -20.37 2817 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  CHASE.THOMAS              =  -4.22      498  |   -2.23 3054 |   -1.99 3019 |  -14.12 2536 |  South Carolina St.
3112  Keona McGee               =  -4.23      383  |   -1.56 2784 |   -2.67 3139 |  -25.45 2990 |  Chicago St.
3113  Mia Brockmeyer            =  -4.23       96  |   -1.70 2862 |   -2.53 3124 |  -36.24 3138 |  Colgate
3114  Mariam Alowonle           =  -4.23      159  |   -2.07 3015 |   -2.16 3063 |  -43.40 3176 |  Grambling
3115  Sylia Vigka               =  -4.23      105  |   -2.08 3020 |   -2.15 3059 |  -50.21 3184 |  Wagner
3116  Alana Powell              =  -4.24      359  |   -2.44 3102 |   -1.79 2950 |  -25.32 2985 |  Mount St. Mary's
3117  LaNicia Parker            =  -4.24      326  |   -1.80 2912 |   -2.45 3114 |  -20.98 2844 |  UNC Asheville
3118  Kayce Hyman               =  -4.26      268  |   -2.60 3127 |   -1.65 2908 |  -30.11 3087 |  Bellarmine
3119  Janai Jordan              =  -4.28      276  |   -2.25 3059 |   -2.02 3027 |  -18.27 2738 |  West Florida
3120  Layla Mapp                =  -4.28      124  |   -1.71 2872 |   -2.57 3131 |  -46.13 3179 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Gabrielle Edo             =  -4.34      241  |   -2.80 3139 |   -1.55 2871 |  -33.98 3124 |  LSU New Orleans
3122  Skye Pepp                 =  -4.35      357  |   -2.81 3140 |   -1.54 2869 |  -28.76 3065 |  Delaware St.
3123  Genesis Schneeberg        =  -4.37      263  |   -2.25 3062 |   -2.11 3047 |  -24.19 2946 |  Campbell
3124  Avani Tella               =  -4.40      246  |   -3.53 3176 |   -0.87 2445 |  -12.50 2456 |  Mercer
3125  Abigail Shoff             =  -4.40      308  |   -2.40 3092 |   -2.01 3022 |  -20.76 2835 |  Saint Mary's (CA)
3126  Mahogany Cottingham       =  -4.41      245  |   -3.89 3183 |   -0.52 2124 |  -33.01 3111 |  Delaware St.
3127  Zara Sestan               =  -4.41      402  |   -3.57 3177 |   -0.84 2422 |  -26.38 3015 |  Charleston So.
3128  Jahzara Leamon            =  -4.41      119  |   -2.35 3082 |   -2.06 3038 |  -47.30 3181 |  Morgan St.
3129  Nseije Ortiz              =  -4.43      276  |   -3.10 3166 |   -1.33 2770 |  -20.89 2840 |  CSU Bakersfield
3130  Johari Hall               =  -4.43      156  |   -1.60 2803 |   -2.83 3154 |  -31.54 3103 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Valentina Saric           =  -4.43      315  |   -3.36 3174 |   -1.07 2600 |  -26.80 3025 |  Mount St. Mary's
3132  Rhian Comery              =  -4.44      400  |   -0.26 1789 |   -4.18 3186 |  -27.13 3032 |  LSU New Orleans
3133  Jada Landers              =  -4.45      209  |   -2.87 3145 |   -1.58 2886 |  -38.67 3161 |  Texas Southern
3134  Dzenifera Rieksta         =  -4.46      240  |   -2.11 3027 |   -2.35 3107 |  -31.94 3106 |  Northern Ky.
3135  Chloe Crawford            =  -4.52      196  |   -2.23 3057 |   -2.29 3094 |  -37.23 3149 |  N.C. Central
3136  Amanda Baumgarte          =  -4.52      326  |   -2.63 3131 |   -1.89 2988 |  -14.43 2556 |  Manhattan
3137  Shiriah Harris            =  -4.56      204  |   -2.85 3144 |   -1.71 2926 |  -27.17 3033 |  Gardner-Webb
3138  Courtney Swider           =  -4.58      179  |   -2.11 3025 |   -2.47 3119 |  -25.51 2991 |  Wofford
3139  Taylor Crawford           =  -4.58      138  |   -1.71 2873 |   -2.87 3156 |  -37.11 3147 |  Mississippi Val.
3140  Jayden Scott              =  -4.61      398  |   -1.39 2687 |   -3.22 3170 |  -22.60 2908 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Talia Zurinskas           =  -4.61      118  |   -1.84 2929 |   -2.77 3147 |  -36.63 3144 |  Lafayette
3142  Jacque Giron              =  -4.62      187  |   -3.61 3180 |   -1.01 2552 |  -40.68 3166 |  Prairie View
3143  Agatha Agba               =  -4.63      190  |   -2.43 3099 |   -2.20 3073 |  -39.67 3165 |  Wagner
3144  Becca Milon               =  -4.65      274  |   -2.11 3026 |   -2.54 3125 |  -25.52 2993 |  Northwestern St.
3145  Mihjae Hayes              =  -4.65      378  |   -1.84 2931 |   -2.80 3149 |  -28.38 3056 |  Morgan St.
3146  Zainab Olalekan           =  -4.68      192  |   -1.79 2905 |   -2.89 3160 |  -19.24 2778 |  UTEP
3147  Gabby Sweeney             =  -4.68      197  |   -2.98 3152 |   -1.71 2927 |  -17.94 2726 |  Rider
3148  Alaina Nettles            =  -4.71      133  |   -1.79 2908 |   -2.92 3161 |  -43.25 3174 |  Charleston So.
3149  Alisha Nunley             =  -4.71      226  |   -3.33 3173 |   -1.38 2789 |  -43.31 3175 |  Southern U.
3150  Eboni Clay                =  -4.78      407  |   -3.57 3178 |   -1.22 2694 |  -29.54 3079 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Kaylie Carr               =  -4.80      222  |   -2.62 3130 |   -2.18 3069 |  -37.16 3148 |  Prairie View
3152  Telynn Lee-Rose           =  -4.81      360  |   -2.94 3147 |   -1.87 2981 |  -28.13 3052 |  Mississippi Val.
3153  Jayla Cornelius           =  -4.82      322  |   -2.21 3050 |   -2.62 3134 |  -37.41 3151 |  Texas Southern
3154  Destinie Gordon           =  -4.86      407  |   -2.49 3111 |   -2.37 3108 |  -27.23 3035 |  LSU New Orleans
3155  Rylee Sagester            =  -4.89      336  |   -1.58 2794 |   -3.31 3175 |  -24.51 2954 |  Wright St.
3156  Jailenn Green             =  -4.96      231  |   -2.28 3069 |   -2.68 3141 |  -33.71 3120 |  Central Mich.
3157  Jillian Dingler           =  -5.08      411  |   -3.39 3175 |   -1.69 2921 |  -17.53 2702 |  Central Conn. St.
3158  Ja'la Douglas             =  -5.08      317  |   -2.44 3100 |   -2.64 3136 |  -31.03 3098 |  Mississippi Val.
3159  Jalyn Moore               =  -5.10      340  |   -2.35 3083 |   -2.75 3144 |  -24.88 2970 |  Niagara
3160  Eva Andrews               =  -5.10      301  |   -2.06 3009 |   -3.04 3163 |  -29.11 3069 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jada Johnson              =  -5.10      121  |   -1.52 2762 |   -3.59 3181 |  -51.15 3186 |  Wagner
3162  Iva Cholakoska            =  -5.11      239  |   -2.45 3103 |   -2.66 3138 |  -34.17 3129 |  Charleston So.
3163  Sophia Edwin              =  -5.18      462  |   -3.00 3154 |   -2.18 3071 |  -26.47 3019 |  LSU New Orleans
3164  Joi Williams              =  -5.24      314  |   -3.95 3184 |   -1.28 2744 |  -24.89 2971 |  Merrimack
3165  Saray White               =  -5.28      154  |   -2.12 3029 |   -3.16 3167 |  -27.89 3045 |  CSUN
3166  Bryana Block              =  -5.34      412  |   -3.68 3182 |   -1.66 2910 |  -28.47 3058 |  Mississippi Val.
3167  Sofia Ekh                 =  -5.39      387  |   -3.05 3163 |   -2.34 3102 |  -28.08 3051 |  Charleston So.
3168  Sydnei Marshall           =  -5.40      383  |   -1.80 2911 |   -3.60 3182 |  -29.51 3078 |  Mississippi Val.
3169  Kenya Ramsey              =  -5.41      127  |   -3.15 3167 |   -2.25 3086 |  -53.56 3187 |  Morgan St.
3170  Sierra Patricio           =  -5.48      253  |   -2.82 3142 |   -2.66 3137 |  -29.94 3085 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Grace Strickland          =  -5.51      286  |   -2.99 3153 |   -2.52 3122 |  -39.65 3163 |  Texas Southern
3172  Victoria Morris           =  -5.56      496  |   -2.76 3138 |   -2.80 3150 |  -28.57 3061 |  N.C. Central
3173  Alyssa Febres             =  -5.57      277  |   -2.50 3115 |   -3.06 3165 |  -26.91 3028 |  Presbyterian
3174  Alivia Landy              =  -5.63      279  |   -4.60 3185 |   -1.04 2576 |  -37.77 3157 |  Wagner
3175  Lauren Cummings           =  -5.68      241  |   -2.42 3096 |   -3.26 3173 |  -36.64 3145 |  Charleston So.
3176  Shrouq Amer               =  -5.71      358  |   -3.19 3169 |   -2.52 3123 |  -33.51 3115 |  N.C. Central
3177  Jada Morgan               =  -5.71      178  |   -2.84 3143 |   -2.87 3157 |  -45.78 3178 |  Alcorn
3178  Mia Carter                =  -6.11      266  |   -3.08 3165 |   -3.02 3162 |  -32.25 3107 |  Chicago St.
3179  Sami Mancini              =  -6.11      242  |   -1.98 2988 |   -4.14 3185 |  -33.74 3121 |  Utah St.
3180  Chardae Rumph             =  -6.19      198  |   -3.02 3157 |   -3.17 3169 |  -41.95 3171 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Skylah Kemp               =  -6.20      274  |   -1.91 2957 |   -4.28 3187 |  -36.58 3143 |  Delaware St.
3182  Joyce Mulumba             =  -6.22      254  |   -3.06 3164 |   -3.16 3168 |  -38.13 3158 |  Mississippi Val.
3183  Kaiden Kreinhagen         =  -6.26      473  |   -3.02 3158 |   -3.24 3172 |  -25.57 2995 |  Evansville
3184  Janna Dauer               =  -6.35      166  |   -3.64 3181 |   -2.71 3142 |  -50.80 3185 |  Wagner
3185  Jisca Bila                =  -6.48      200  |   -3.03 3161 |   -3.44 3178 |  -41.10 3167 |  Niagara
3186  Lana Beslic               =  -7.30      292  |   -4.62 3186 |   -2.68 3140 |  -41.47 3168 |  Wagner
3187  Marisa Gant               =  -7.33      322  |   -4.70 3187 |   -2.63 3135 |  -33.60 3118 |  Chicago St.
```
