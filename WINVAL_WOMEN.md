# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-11-29. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 29 Sunday, 1268 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 64+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 71.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.03      307  |   +5.17    3 |   +3.85    2 |  +55.74    5 |  LSU
   2  JuJu Watkins              =  +7.94      249  |   +4.29   12 |   +3.66    4 |  +37.08   86 |  Southern California
   3  Dallas Loughridge         =  +7.80      213  |   +5.35    1 |   +2.45   57 |  +46.10   16 |  Michigan
   4  Ajsa Sivka                =  +7.57      201  |   +4.01   23 |   +3.55    5 |  +49.65   10 |  Kentucky
   5  Aubrey Galvan             =  +7.52      280  |   +4.92    4 |   +2.60   42 |  +40.80   45 |  Vanderbilt
   6  Grace Knox                =  +7.52      230  |   +4.25   15 |   +3.27   13 |  +60.12    1 |  LSU
   7  Breya Cunningham          =  +7.41      198  |   +5.20    2 |   +2.21   89 |  +48.61   11 |  Texas
   8  Jada Williams             =  +7.33      305  |   +3.81   28 |   +3.52    8 |  +52.18    7 |  LSU
   9  Jadyn Wooten              =  +7.27      286  |   +4.56    8 |   +2.71   31 |  +43.16   30 |  TCU
  10  Tessa Johnson             =  +7.23      241  |   +4.11   18 |   +3.11   17 |  +29.70  178 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Bryanna Preston           =  +7.04      196  |   +4.50    9 |   +2.54   46 |  +48.04   12 |  Texas
  12  Laila Reynolds            =  +6.96      209  |   +3.19   73 |   +3.77    3 |  +55.96    4 |  LSU
  13  Zamareya Jones            =  +6.89      249  |   +4.04   22 |   +2.85   21 |  +40.95   40 |  Louisville
  14  Addi Mack                 =  +6.71      214  |   +3.78   30 |   +2.93   19 |  +35.69   94 |  Maryland
  15  Sahara Williams           =  +6.59      248  |   +3.40   53 |   +3.19   15 |  +39.92   59 |  Oklahoma
  16  Avery Howell              =  +6.53      230  |   +4.65    6 |   +1.88  160 |  +38.53   73 |  Washington
  17  Amiah Hargrove            =  +6.50      157  |   +3.02   84 |   +3.49    9 |  +49.97    9 |  Nebraska
  18  Sienna Betts              =  +6.45      213  |   +2.28  171 |   +4.17    1 |  +34.38  110 |  UCLA
  19  Yuting Deng               =  +6.36      234  |   +4.85    5 |   +1.51  278 |  +35.31   99 |  Oklahoma St.
  20  Olivia Olson              =  +6.35      211  |   +4.05   20 |   +2.30   72 |  +42.35   33 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Monique Bobongie          =  +6.33      214  |   +3.54   45 |   +2.80   23 |  +35.50   96 |  Michigan St.
  22  Kennedy Smith             =  +6.32      239  |   +4.07   19 |   +2.25   78 |  +33.46  123 |  Southern California
  23  ZaKiyah Johnson           =  +6.26      240  |   +3.61   39 |   +2.65   34 |  +56.47    3 |  LSU
  24  Berry Wallace             =  +6.23      179  |   +4.61    7 |   +1.62  242 |  +44.51   24 |  Illinois
  25  Hannah Hidalgo            =  +6.08      264  |   +4.04   21 |   +2.03  123 |  +34.50  109 |  Notre Dame
  26  Liv McGill                =  +6.04      233  |   +3.68   35 |   +2.36   65 |  +37.39   82 |  Oklahoma St.
  27  Saniyah Hall              =  +6.04      222  |   +3.28   59 |   +2.76   26 |  +35.44   97 |  Southern California
  28  Tara Daye                 =  +5.96      301  |   +4.00   24 |   +1.96  141 |  +27.65  205 |  Rutgers
  29  KK Arnold                 =  +5.95      209  |   +3.48   48 |   +2.47   53 |  +21.41  348 |  UConn
  30  Te'Yala Delfosse          =  +5.94      204  |   +4.24   17 |   +1.70  210 |  +42.22   34 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Mikayla Blakes            =  +5.91      291  |   +3.18   74 |   +2.73   28 |  +36.26   90 |  Vanderbilt
  32  Addy Nyemchek             =  +5.90      242  |   +4.25   16 |   +1.65  231 |  +30.41  165 |  Indiana
  33  Donovyn Hunter            =  +5.89      247  |   +3.15   76 |   +2.75   27 |  +29.83  175 |  UCLA
  34  Joyce Edwards             =  +5.86      191  |   +3.28   61 |   +2.58   44 |  +30.12  169 |  South Carolina
  35  Jerzy Robinson            =  +5.78      172  |   +3.54   44 |   +2.24   81 |  +32.38  134 |  South Carolina
  36  Tajianna Roberts          =  +5.78      236  |   +3.63   36 |   +2.15   95 |  +38.35   75 |  Louisville
  37  Kate Koval                =  +5.78      197  |   +3.56   43 |   +2.21   88 |  +40.69   46 |  Baylor
  38  Brooklyn Stewart          =  +5.74      168  |   +3.42   50 |   +2.32   69 |  +46.86   14 |  Oklahoma
  39  Kendall Dudley            =  +5.70      176  |   +3.39   54 |   +2.30   71 |  +44.98   20 |  Michigan
  40  Sayvia Sellers            =  +5.69      217  |   +4.43   10 |   +1.26  405 |  +37.62   79 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Britt Prince              =  +5.68      199  |   +3.63   38 |   +2.05  121 |  +41.26   37 |  Nebraska
  42  Sarah Strong              =  +5.67      251  |   +2.76  101 |   +2.90   20 |  +16.63  483 |  UConn
  43  Riley Nelson              =  +5.64      167  |   +2.12  202 |   +3.52    7 |  +34.61  106 |  Duke
  44  Madison Booker            =  +5.64      219  |   +3.03   79 |   +2.60   41 |  +40.86   42 |  Texas
  45  Clara Strack              =  +5.60      171  |   +3.20   71 |   +2.40   63 |  +47.84   13 |  Kentucky
  46  Jaloni Cambridge          =  +5.59      257  |   +3.80   29 |   +1.79  182 |  +26.13  240 |  Ohio St.
  47  Jayda Clark               =  +5.57      220  |   +3.49   47 |   +2.09  107 |  +40.30   57 |  Texas
  48  Jazzy Davidson            =  +5.47      241  |   +4.28   13 |   +1.19  450 |  +33.12  125 |  Southern California
  49  Emely Rodriguez           =  +5.46      212  |   +1.93  252 |   +3.54    6 |  +25.47  259 |  Syracuse
  50  Kate Harpring             =  +5.45      288  |   +3.22   69 |   +2.22   86 |  +18.49  436 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jessie-May Hall           =  +5.37      219  |   +4.43   11 |   +0.94  614 |  +40.81   44 |  TCU
  52  Syla Swords               =  +5.34      214  |   +3.02   82 |   +2.32   68 |  +39.08   69 |  Michigan
  53  Tianna Thompson           =  +5.33      213  |   +3.30   58 |   +2.02  126 |  +39.73   63 |  Baylor
  54  Imari Berry               =  +5.32      207  |   +3.63   37 |   +1.69  214 |  +40.84   43 |  Louisville
  55  Tilda Trygger             =  +5.28      178  |   +3.69   34 |   +1.58  254 |  +39.90   60 |  Washington
  56  LeeLee Bell               =  +5.26      215  |   +2.00  224 |   +3.26   14 |  +38.47   74 |  Oklahoma
  57  Agot Makeer               =  +5.25      200  |   +3.76   31 |   +1.49  286 |  +23.95  289 |  South Carolina
  58  Trinity Turner            =  +5.21      244  |   +3.58   41 |   +1.63  238 |  +35.44   98 |  Baylor
  59  MiLaysia Fulwiley         =  +5.19      192  |   +2.41  154 |   +2.78   24 |  +53.04    6 |  LSU
  60  Theryn Hallock            =  +5.19      228  |   +2.72  105 |   +2.46   54 |  +30.97  157 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Clara Silva               =  +5.12      226  |   +3.27   62 |   +1.85  165 |  +41.60   35 |  TCU
  62  Oluchi Okananwa           =  +5.11      175  |   +3.92   27 |   +1.20  447 |  +34.34  112 |  Maryland
  63  Jenica Lewis              =  +5.09      210  |   +3.98   26 |   +1.10  507 |  +34.36  111 |  Notre Dame
  64  Lanie Grant               =  +5.09      226  |   +4.28   14 |   +0.81  700 |  +40.47   53 |  TCU
  65  Toby Fournier             =  +5.07      144  |   +2.57  128 |   +2.50   47 |  +35.76   93 |  Duke
  66  Madison St. Rose          =  +5.05      242  |   +3.73   33 |   +1.32  373 |  +33.40  124 |  Notre Dame
  67  Asia Boone                =  +5.05      188  |   +3.22   70 |   +1.83  173 |  +43.45   26 |  Kentucky
  68  Mykelle Richards          =  +5.04      172  |   +1.60  369 |   +3.44   10 |  +39.72   64 |  Alabama
  69  Kaylene Smikle            =  +5.02      212  |   +3.04   78 |   +1.98  136 |  +30.55  163 |  Tennessee
  70  Ashlynn Shade             =  +4.98      219  |   +2.88   92 |   +2.09  105 |  +16.52  486 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Diana Collins             =  +4.93      175  |   +2.11  205 |   +2.82   22 |  +44.70   23 |  Kentucky
  72  Nevaeh Jackson            =  +4.92      280  |   +2.22  180 |   +2.70   32 |  +32.44  133 |  Butler
  73  Zya Vann                  =  +4.86      149  |   +2.57  129 |   +2.29   73 |  +45.20   18 |  Texas
  74  Gretchen Dolan            =  +4.85      144  |   +3.35   56 |   +1.50  280 |  +44.26   25 |  Illinois
  75  Gabby Minus               =  +4.84      161  |   +2.22  181 |   +2.62   38 |  +36.94   88 |  Tennessee
  76  Devin Coppinger           =  +4.82      216  |   +4.00   25 |   +0.82  693 |  +34.52  108 |  Washington
  77  Favour Nwaedozi           =  +4.80      210  |   +2.61  124 |   +2.19   92 |  +28.02  199 |  Mississippi St.
  78  Jovana Popovic            =  +4.77      254  |   +2.54  133 |   +2.24   83 |  +13.92  583 |  UConn
  79  Alayna West               =  +4.76      245  |   +2.99   87 |   +1.77  187 |  +32.96  128 |  Alabama
  80  Shawnee Nordstrom         =  +4.75      206  |   +2.52  137 |   +2.24   82 |  +23.91  290 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Clara Bielefeld           =  +4.75      191  |   +2.13  200 |   +2.62   37 |  +42.50   32 |  TCU
  82  Gal Raviv                 =  +4.74      294  |   +2.69  112 |   +2.05  120 |  +27.07  216 |  Miami (FL)
  83  Lara Somfai               =  +4.74      226  |   +2.97   88 |   +1.76  188 |  +40.31   56 |  TCU
  84  Grace Grocholski          =  +4.73      243  |   +2.84   95 |   +1.90  152 |  +25.36  261 |  Minnesota
  85  Chloe Kitts               =  +4.73      156  |   +2.53  135 |   +2.20   91 |  +26.64  229 |  South Carolina
  86  Mia Woolfolk              =  +4.70      226  |   +2.64  118 |   +2.06  118 |  +37.19   83 |  Vanderbilt
  87  Aaliyah Crump             =  +4.70      172  |   +2.31  168 |   +2.38   64 |  +31.35  155 |  Duke
  88  Jacy Abii                 =  +4.64      215  |   +2.66  117 |   +1.99  135 |  +34.01  115 |  Notre Dame
  89  Daniela Abies             =  +4.64      201  |   +2.63  121 |   +2.01  130 |  +22.66  322 |  St. John's (NY)
  90  Savannah Swords           =  +4.64      180  |   +2.93   90 |   +1.70  208 |  +40.89   41 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Aaliyah Chavez            =  +4.63      166  |   +2.62  122 |   +2.01  129 |  +36.72   89 |  Oklahoma
  92  Tianna Chambers           =  +4.63      240  |   +2.63  120 |   +2.00  133 |  +32.21  142 |  Alabama
  93  McKenna Woliczko          =  +4.59      206  |   +3.61   40 |   +0.98  581 |  +25.85  246 |  Iowa
  94  Taryn Barbot              =  +4.53      263  |   +3.25   67 |   +1.28  390 |  +33.94  116 |  Pittsburgh
  95  Naomi White               =  +4.53      178  |   +3.38   55 |   +1.15  471 |  +30.68  160 |  Tennessee
  96  Kylee Kitts               =  +4.53      219  |   +1.81  293 |   +2.72   30 |  +26.23  236 |  Ohio St.
  97  Gisella Maul              =  +4.46      216  |   +2.72  107 |   +1.74  197 |  +26.36  232 |  California
  98  Kennedy Blair             =  +4.46      234  |   +3.02   83 |   +1.44  302 |  +28.53  193 |  Michigan St.
  99  Jada Eads                 =  +4.45      192  |   +2.19  190 |   +2.27   75 |  +30.39  166 |  Tennessee
 100  Ahnay Adams               =  +4.45      261  |   +2.56  130 |   +1.89  156 |  +27.56  207 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Delaney Thomas            =  +4.44      148  |   +1.95  242 |   +2.49   49 |  +33.60  122 |  Duke
 102  KK Bransford              =  +4.44      216  |   +2.27  172 |   +2.17   94 |  +27.06  217 |  UCLA
 103  Cearah Parchment          =  +4.41      142  |   +2.74  102 |   +1.67  227 |  +43.40   27 |  Illinois
 104  Samyha Suffren            =  +4.40      195  |   +2.85   93 |   +1.54  268 |  +31.36  154 |  Virginia Tech
 105  Achol Akot                =  +4.39      206  |   +2.71  110 |   +1.69  219 |  +21.13  359 |  North Carolina
 106  Giselle Janowski          =  +4.39      155  |   +1.96  238 |   +2.42   60 |  +27.77  202 |  Wisconsin
 107  Allison Weidner           =  +4.37      130  |   +2.71  109 |   +1.66  228 |  +45.54   17 |  Nebraska
 108  Nunu Agara                =  +4.36      177  |   +2.25  176 |   +2.11  103 |  +32.26  138 |  Maryland
 109  Uche Izoje                =  +4.35      254  |   +2.43  152 |   +1.92  146 |  +20.29  379 |  Syracuse
 110  Amari Whiting             =  +4.35      203  |   +1.99  230 |   +2.36   66 |  +25.15  266 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Chazadi Wright            =  +4.31      262  |   +2.83   96 |   +1.48  290 |  +21.21  355 |  Iowa
 112  Camille Williams          =  +4.30      107  |   +3.17   75 |   +1.13  494 |  +51.07    8 |  TCU
 113  Marta Llompart            =  +4.26      206  |   +3.20   72 |   +1.06  536 |  +31.63  151 |  Houston
 114  Jordyn Jackson            =  +4.25      149  |   +2.68  114 |   +1.57  260 |  +33.04  126 |  Maryland
 115  Olivia Jones              =  +4.21      298  |   +2.78   99 |   +1.43  311 |  +12.63  637 |  Harvard
 116  Malia Samuels             =  +4.19      249  |   +1.93  255 |   +2.26   76 |  +26.53  230 |  Indiana
 117  Solè Williams             =  +4.18      210  |   +3.28   60 |   +0.91  634 |  +26.65  228 |  Florida St.
 118  Rashunda Jones            =  +4.17      248  |   +2.20  185 |   +1.97  138 |  +26.97  219 |  Arizona St.
 119  Libby Fandel              =  +4.16      266  |   +2.58  127 |   +1.58  256 |  +12.19  656 |  Kansas
 120  Carys Baker               =  +4.16      199  |   +2.43  150 |   +1.72  202 |  +37.13   85 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Taliyah Henderson         =  +4.15      219  |   +2.03  221 |   +2.13   99 |  +28.00  200 |  Clemson
 122  Bri McDaniel              =  +4.14      147  |   +2.06  217 |   +2.08  112 |  +28.63  190 |  Maryland
 123  Destiny Jackson           =  +4.13       80  |   +2.39  159 |   +1.75  196 |  +59.15    2 |  Illinois
 124  Jessica Dimaro            =  +4.13      198  |   +1.52  403 |   +2.61   39 |  +29.76  177 |  Virginia Tech
 125  Maddie Webber             =  +4.13      119  |   +2.37  161 |   +1.76  190 |  +43.22   29 |  Illinois
 126  Ashlyn Watkins            =  +4.12      164  |   +2.23  178 |   +1.89  153 |  +27.65  206 |  South Carolina
 127  Taylor Barbot             =  +4.12      239  |   +3.00   86 |   +1.11  502 |  +33.69  119 |  Pittsburgh
 128  Naomi Jones               =  +4.07      195  |   +2.10  210 |   +1.98  137 |  +30.80  158 |  Alabama
 129  Zakiya Stephenson         =  +4.05      234  |   +1.38  463 |   +2.66   33 |  +14.09  579 |  James Madison
 130  Jada Richard              =  +4.04      216  |   +1.58  383 |   +2.46   55 |  +23.53  301 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Desiree Wooten            =  +4.03      262  |   +2.41  153 |   +1.61  243 |  +17.12  468 |  NC State
 132  Amarachi Kimpson          =  +4.02      271  |   +2.17  193 |   +1.85  166 |  +26.75  225 |  Miami (FL)
 133  Meredith Mayes            =  +4.01      153  |   +2.43  149 |   +1.57  258 |  +24.83  270 |  Abilene Christian
 134  Leila Wells               =  +4.00      217  |   +1.82  288 |   +2.18   93 |  +28.59  191 |  Virginia Tech
 135  Tamar Singer              =  +3.99      285  |   +0.91  724 |   +3.08   18 |  +30.11  170 |  Butler
 136  Sara Okeke                =  +3.99      175  |   +3.40   51 |   +0.58  907 |  +33.89  117 |  Southern California
 137  Taylor Stremlow           =  +3.98      166  |   +2.67  115 |   +1.31  376 |  +26.66  227 |  Iowa
 138  McKinna Brackens          =  +3.97      242  |   +2.72  106 |   +1.25  413 |  +26.84  222 |  Arizona St.
 139  Brihanna Crittendon       =  +3.97      132  |   +0.84  767 |   +3.13   16 |  +39.89   61 |  Texas
 140  Timea Gardiner            =  +3.97      194  |   +2.18  192 |   +1.79  181 |  +28.28  196 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jessica Peterson          =  +3.96      231  |   +1.54  394 |   +2.42   61 |  +17.32  465 |  Auburn
 142  Chyra Evans               =  +3.96      209  |   +2.45  145 |   +1.51  276 |  +20.85  364 |  Utah
 143  Vernell Atamah            =  +3.95      180  |   +2.04  219 |   +1.91  148 |  +38.85   71 |  Vanderbilt
 144  Mackenly Randolph         =  +3.93      133  |   +3.52   46 |   +0.41 1082 |  +40.57   51 |  Louisville
 145  Saniya Jackson            =  +3.93      238  |   +1.53  401 |   +2.40   62 |  +31.72  148 |  Butler
 146  Reese Beaty               =  +3.91      246  |   +2.07  213 |   +1.84  171 |  +22.82  318 |  Mississippi St.
 147  Alana Obianozie           =  +3.90      195  |   +1.87  269 |   +2.03  125 |  +21.44  347 |  Louisiana Tech
 148  Danyella Mporokoso        =  +3.89      205  |   +3.44   49 |   +0.45 1046 |  +23.25  308 |  Illinois St.
 149  Karlee White              =  +3.89      298  |   +2.91   91 |   +0.97  585 |  +11.68  681 |  Harvard
 150  Macie Arzner              =  +3.87      132  |   +1.99  227 |   +1.87  163 |  +41.21   38 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Nene Ndiaye               =  +3.84      269  |   +2.44  148 |   +1.40  322 |  +27.16  215 |  Oklahoma St.
 152  Natalie Potts             =  +3.84      142  |   +2.10  206 |   +1.73  201 |  +40.62   49 |  Nebraska
 153  Fadima Tall               =  +3.83      255  |   +2.61  125 |   +1.22  430 |  +11.71  679 |  Princeton
 154  Maya Makalusky            =  +3.83      202  |   +2.54  132 |   +1.29  389 |  +29.30  185 |  Indiana
 155  Ambrosia Cole             =  +3.81      262  |   +1.08  614 |   +2.73   29 |  +16.98  472 |  Texas Tech
 156  Jade Tillman              =  +3.80      133  |   +2.00  225 |   +1.81  177 |  +31.58  153 |  Ole Miss
 157  Ava Watson                =  +3.80      252  |   +1.98  235 |   +1.82  174 |  +21.88  340 |  Ohio St.
 158  Blanca Quinonez           =  +3.80      192  |   +1.03  639 |   +2.77   25 |  +14.07  580 |  UConn
 159  Ryann Bennett             =  +3.78      158  |   +3.40   52 |   +0.38 1123 |  +32.14  143 |  Southern California
 160  Taliah Scott              =  +3.77      232  |   +2.81   97 |   +0.96  592 |  +32.75  130 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Taylor Feldman            =  +3.76      157  |   +2.09  211 |   +1.67  224 |  +25.68  252 |  High Point
 162  Elif Istanbulluoglu       =  +3.76      144  |   +1.69  333 |   +2.07  115 |  +40.65   48 |  Louisville
 163  Bella Hines               =  +3.76      182  |   +1.99  229 |   +1.77  186 |  +39.84   62 |  TCU
 164  Chloe Briggs              =  +3.76      205  |   +2.29  170 |   +1.46  296 |  +19.16  413 |  California Baptist
 165  Laila Hull                =  +3.76      153  |   +1.51  406 |   +2.25   79 |  +24.74  274 |  North Carolina
 166  Amori Jarrett             =  +3.75      145  |   +2.10  207 |   +1.65  234 |  +22.34  325 |  Rhode Island
 167  Melissa Guillet           =  +3.74      183  |   +2.70  111 |   +1.04  545 |  +24.46  282 |  Mississippi St.
 168  Meredith Venner           =  +3.73      149  |   +2.48  139 |   +1.24  417 |  +40.42   54 |  Pittsburgh
 169  Milou van Vliet           =  +3.73      102  |   +2.46  140 |   +1.26  403 |  +25.39  260 |  Fairfield
 170  Ashlyn Koupal             =  +3.73      147  |   +2.94   89 |   +0.79  721 |  +37.73   78 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Aaliyah Guyton            =  +3.72      146  |   +3.03   80 |   +0.68  810 |  +37.17   84 |  Illinois
 172  Kenzie Hare               =  +3.71      270  |   +2.20  183 |   +1.51  275 |  +24.75  272 |  Indiana
 173  Brooklyn Meyer            =  +3.71      215  |   +3.56   42 |   +0.14 1396 |   +8.54  831 |  South Dakota St.
 174  Kate Sears                =  +3.70      172  |   +2.11  204 |   +1.59  250 |  +31.60  152 |  Virginia Tech
 175  Avary Cain                =  +3.69      254  |   +3.26   63 |   +0.42 1068 |  +19.07  414 |  Oregon
 176  Brynn McGaughy            =  +3.69      191  |   +2.45  144 |   +1.24  424 |  +34.15  114 |  Washington
 177  Kennadi Williams          =  +3.67      146  |   +1.60  372 |   +2.07  116 |  +39.07   70 |  Nebraska
 178  Alex-Anne Bessette        =  +3.66      163  |   +3.03   81 |   +0.63  867 |  +25.31  263 |  Iowa St.
 179  Hannah Chicken            =  +3.65      200  |   +1.98  232 |   +1.67  226 |  +22.28  326 |  Illinois St.
 180  Alexia Weaver             =  +3.65      250  |   +1.91  261 |   +1.74  199 |  +16.36  494 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Courtney Ogden            =  +3.63      130  |   +1.79  304 |   +1.84  169 |  +40.65   47 |  Michigan
 182  Khamil Pierre             =  +3.62      238  |   +2.19  187 |   +1.43  308 |  +17.03  470 |  NC State
 183  Julia Scott               =  +3.62      118  |   +2.27  173 |   +1.36  345 |  +35.94   92 |  Clemson
 184  Ava Heiden                =  +3.62      209  |   +1.70  329 |   +1.92  147 |  +22.10  334 |  Iowa
 185  Shannon Dowell            =  +3.60      208  |   +1.99  226 |   +1.61  245 |  +23.88  291 |  California
 186  Kambree Taylor            =  +3.56      182  |   +2.10  209 |   +1.46  297 |  +26.16  238 |  BYU
 187  Alancia Ramsey            =  +3.56      195  |   +2.46  142 |   +1.10  509 |  +33.82  118 |  Pittsburgh
 188  Tatum Greene              =  +3.56      197  |   +0.99  668 |   +2.58   45 |  +26.84  223 |  Florida St.
 189  Adriana Díaz              =  +3.56      151  |   +3.32   57 |   +0.24 1276 |  +27.31  212 |  Ohio St.
 190  Kennedy Sanders           =  +3.56      196  |   +1.48  417 |   +2.08  109 |  +19.31  407 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Me'Arah O'Neal            =  +3.55      178  |   +1.08  616 |   +2.47   52 |  +39.43   67 |  Kentucky
 192  Kathy-Emma Otto           =  +3.55      142  |   +1.60  370 |   +1.95  142 |  +29.98  171 |  Michigan St.
 193  Mackenzie Nelson          =  +3.55      279  |   +0.21 1311 |   +3.34   11 |  +23.05  310 |  Clemson
 194  Mia Pauldo                =  +3.54      354  |   +3.06   77 |   +0.49 1006 |  +20.57  370 |  Rutgers
 195  Audi Crooks               =  +3.50      244  |   +2.19  189 |   +1.31  377 |  +27.86  201 |  Oklahoma St.
 196  Sophia Vital              =  +3.50      234  |   +2.16  196 |   +1.34  355 |  +15.29  537 |  Rhode Island
 197  Tori Oehrlein             =  +3.49      149  |   +3.25   66 |   +0.23 1287 |  +28.15  197 |  Minnesota
 198  Lourdes Da Silva Costa    =  +3.49      242  |   +1.78  305 |   +1.70  211 |  +12.58  638 |  George Mason
 199  Leah Macy                 =  +3.48      238  |   +1.84  281 |   +1.65  235 |  +29.30  186 |  Notre Dame
 200  Jordan Speiser            =  +3.48      219  |   +1.99  228 |   +1.49  284 |  +31.97  146 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Stailee Heard             =  +3.48      287  |   +2.77  100 |   +0.71  791 |  +24.76  271 |  Oklahoma St.
 202  Erin Woodson              =  +3.47      213  |   +2.63  119 |   +0.83  682 |  +17.61  458 |  Abilene Christian
 203  Emily McDonald            =  +3.45      147  |   +2.44  147 |   +1.01  564 |  +37.52   80 |  Kentucky
 204  Autumn Fleary             =  +3.44      154  |   +1.94  248 |   +1.50  281 |  +27.48  208 |  Duke
 205  Brooke Quarles-Daniels    =  +3.44       68  |   +1.38  467 |   +2.06  117 |  +44.71   22 |  South Carolina
 206  Jess-Mine Zodia           =  +3.39      157  |   +1.82  289 |   +1.57  259 |  +30.29  168 |  Miami (FL)
 207  Mia Moore                 =  +3.38      256  |   +1.31  499 |   +2.08  111 |  +22.85  315 |  Clemson
 208  Ace Austin                =  +3.38      323  |   +1.89  266 |   +1.49  287 |  +24.56  278 |  Alabama
 209  Ruby Whitehorn            =  +3.37      220  |   +2.00  223 |   +1.37  335 |  +26.45  231 |  Arizona St.
 210  Lola Lampley              =  +3.37      157  |   +1.69  334 |   +1.68  221 |  +44.75   21 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jana Sallman              =  +3.36      135  |   +1.23  537 |   +2.13   98 |  +18.58  431 |  Grand Canyon
 212  Anovia Sheals             =  +3.35      312  |   +2.66  116 |   +0.68  815 |   +9.52  780 |  George Mason
 213  Kailey Woolston           =  +3.34      264  |   +1.83  285 |   +1.51  274 |  +21.10  360 |  BYU
 214  Mara Braun                =  +3.34      236  |   +2.41  155 |   +0.94  615 |  +22.16  328 |  Minnesota
 215  Reese Ross                =  +3.34      218  |   +1.34  483 |   +2.00  132 |  +32.89  129 |  Baylor
 216  Brinley Cannon            =  +3.34      250  |   +1.75  313 |   +1.58  255 |  +21.29  352 |  BYU
 217  Logan Nissley             =  +3.33       93  |   +1.93  254 |   +1.40  323 |  +41.18   39 |  Nebraska
 218  Aiyana Mitchell           =  +3.32      152  |   +1.63  357 |   +1.70  213 |  +36.23   91 |  Vanderbilt
 219  Laia Conesa               =  +3.32      212  |   +2.74  104 |   +0.58  904 |  +18.52  434 |  Utah
 220  Fliss Henderson           =  +3.32      245  |   +1.65  346 |   +1.67  225 |   +6.73  952 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Natalie Kussow            =  +3.31      226  |   +2.52  136 |   +0.79  716 |  +23.00  311 |  Minnesota
 222  Laci Steele               =  +3.30      181  |   +0.72  849 |   +2.58   43 |  +22.83  316 |  Wisconsin
 223  Addison Bjorn             =  +3.30      125  |   +2.79   98 |   +0.51  977 |  +39.42   68 |  Texas
 224  Ky'She Lunan              =  +3.29      218  |   +1.17  569 |   +2.12  101 |  +19.47  400 |  NC State
 225  Sara Sambolic             =  +3.29       87  |   +1.86  274 |   +1.42  314 |  +39.99   58 |  Michigan St.
 226  Rachel Thatcher           =  +3.28      258  |   +2.43  151 |   +0.85  671 |  +12.38  647 |  Penn
 227  Janeya Grant              =  +3.26      200  |   +1.19  561 |   +2.08  110 |  +19.05  417 |  St. John's (NY)
 228  Lili Krasovec             =  +3.26      201  |   +1.03  636 |   +2.23   84 |  +31.70  150 |  Butler
 229  Ayanna-Sarai Darrington   =  +3.26      135  |   +2.15  198 |   +1.11  499 |  +32.29  137 |  Arizona St.
 230  Mecailin Marshall         =  +3.26      177  |   +1.47  420 |   +1.79  183 |  +19.35  405 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jordan Lee                =  +3.26      217  |   +1.51  410 |   +1.75  195 |  +20.11  383 |  South Carolina
 232  Lyla Coogen               =  +3.25       70  |   +1.63  359 |   +1.63  239 |  +34.79  103 |  Virginia
 233  Rusne Augustinaite        =  +3.25      209  |   +1.34  479 |   +1.91  149 |  +25.53  257 |  Clemson
 234  Keziah Lofton             =  +3.23       99  |   +1.11  595 |   +2.12  102 |  +46.73   15 |  Oklahoma
 235  Claire O'Connor           =  +3.22      136  |   +1.91  260 |   +1.31  375 |  +23.56  298 |  Colorado
 236  Kennedy Fauntleroy        =  +3.22      189  |   +2.62  123 |   +0.61  887 |  +23.55  299 |  Tennessee
 237  Grace McCallop            =  +3.22      194  |   +1.19  562 |   +2.03  124 |  +23.40  303 |  Arkansas
 238  Filipa Barros             =  +3.22      251  |   +2.06  215 |   +1.15  470 |  +16.28  501 |  Utah
 239  Madison Francis           =  +3.21      228  |   +2.40  157 |   +0.82  694 |  +21.72  343 |  Mississippi St.
 240  Kayla Nelms               =  +3.20      127  |   +3.25   65 |   -0.05 1614 |  +39.62   65 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sofia Ceppellotti         =  +3.18      218  |   +1.64  352 |   +1.54  266 |  +23.47  302 |  Texas St.
 242  Trista Fayta              =  +3.17      233  |   +2.20  184 |   +0.97  591 |  +19.74  393 |  Illinois St.
 243  Madison Greene            =  +3.17      190  |   +1.29  507 |   +1.87  162 |  +32.35  135 |  Vanderbilt
 244  Aubrey Shaw               =  +3.16      148  |   +0.93  710 |   +2.23   85 |  +17.46  463 |  Harvard
 245  Kymora Johnson            =  +3.16      289  |   +2.72  108 |   +0.44 1050 |  +12.63  636 |  Virginia
 246  Kiyomi McMiller           =  +3.16      282  |   +2.20  186 |   +0.96  596 |  +12.69  634 |  Florida
 247  Sydney Benally            =  +3.16      251  |   +1.64  351 |   +1.52  273 |  +22.12  331 |  BYU
 248  Gracie Merkle             =  +3.14      133  |   +1.67  340 |   +1.47  291 |  +28.87  189 |  Minnesota
 249  Lauren Olsen              =  +3.11      195  |   +2.34  164 |   +0.77  736 |  +17.80  450 |  California Baptist
 250  Talaysia Cooper           =  +3.11      176  |   +0.46 1063 |   +2.65   35 |  +22.11  333 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Maysen Hill               =  +3.11      194  |   +1.98  234 |   +1.13  489 |  +34.53  107 |  Pittsburgh
 252  Trinity Jones             =  +3.10      147  |   +1.80  296 |   +1.30  382 |  +28.31  195 |  Maryland
 253  Mary Moses Amaniyo        =  +3.10      187  |   +1.30  505 |   +1.80  179 |  +18.82  421 |  UTEP
 254  Mailien Rolf              =  +3.09      226  |   +1.73  321 |   +1.37  337 |  +18.06  445 |  SMU
 255  Macie Phifer              =  +3.09      175  |   +1.01  654 |   +2.08  108 |  +21.24  354 |  Mississippi St.
 256  Aniah Alexis              =  +3.08      251  |   +1.07  619 |   +2.01  131 |  +19.83  390 |  Rice
 257  Zahirah Walton            =  +3.07      211  |   +1.73  319 |   +1.34  357 |  +11.04  714 |  West Virginia
 258  Khady Leye                =  +3.07      181  |   +2.69  113 |   +0.38 1125 |  +17.66  454 |  NC State
 259  Edina Strausz             =  +3.07      193  |   +1.79  301 |   +1.27  395 |  +25.20  265 |  Tulane
 260  Bella Flemings            =  +3.06      140  |   +1.95  243 |   +1.12  496 |  +27.29  213 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Sa'Myah Smith             =  +3.05      195  |   +1.98  233 |   +1.07  526 |  +31.70  149 |  Oklahoma
 262  Taissa Queiroz            =  +3.05      144  |   +1.42  444 |   +1.62  240 |  +23.35  305 |  North Carolina
 263  Meeyah Green              =  +3.02      130  |   +1.81  294 |   +1.21  442 |  +30.64  161 |  Clemson
 264  Sienna Harvey             =  +3.00      263  |   +1.59  373 |   +1.41  317 |  +17.66  455 |  Iowa St.
 265  Nya Smith                 =  +2.99      299  |   +1.69  332 |   +1.29  385 |  +17.47  462 |  Georgia
 266  Isimenme Ozzy-Momodu      =  +2.98      141  |   +1.97  237 |   +1.01  563 |  +34.89  102 |  Oklahoma
 267  Olivia Vukosa             =  +2.98      133  |   +0.49 1027 |   +2.49   50 |  +16.32  496 |  UConn
 268  Katie Collins             =  +2.97      240  |   +2.38  160 |   +0.60  894 |  +11.80  675 |  Penn
 269  Anete Adler               =  +2.97      106  |   +1.96  239 |   +1.01  566 |  +27.19  214 |  Colorado
 270  Cali Smallwood            =  +2.96      115  |   +1.81  292 |   +1.15  475 |  +29.89  174 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ehis Etute                =  +2.95      289  |   +3.23   68 |   -0.27 1863 |  +15.30  535 |  Oregon
 272  Leah Harmon               =  +2.95      159  |   +2.26  174 |   +0.69  806 |  +25.58  256 |  Minnesota
 273  Aaliyah Roberson          =  +2.95      220  |   +2.53  134 |   +0.41 1079 |  +27.76  203 |  Alabama
 274  Kennedie Shuler           =  +2.94      231  |   +2.18  191 |   +0.76  747 |   +7.48  907 |  Oregon St.
 275  Claire Johnson            =  +2.94      206  |   +1.71  327 |   +1.23  427 |  +13.02  620 |  Murray St.
 276  Elodie Lutbert            =  +2.92      159  |   +2.21  182 |   +0.71  790 |  +32.10  144 |  Houston
 277  Milan Brown               =  +2.92      290  |   +0.48 1050 |   +2.44   59 |  +16.42  491 |  Georgia
 278  Shaila Nde                =  +2.91      244  |   +1.53  397 |   +1.38  331 |  +14.18  576 |  Kansas St.
 279  Bree Robinson             =  +2.91      274  |   +0.81  792 |   +2.10  104 |   +9.53  779 |  James Madison
 280  Leah Nordin               =  +2.90       68  |   +0.75  833 |   +2.14   97 |  +39.47   66 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Emilee Fox                =  +2.90      211  |   +3.26   64 |   -0.36 1970 |   +7.21  920 |  South Dakota St.
 282  Lucia Yenes               =  +2.89      124  |   +1.93  251 |   +0.96  595 |  +19.17  412 |  San Francisco
 283  Divine Tumba              =  +2.89      128  |   +1.45  435 |   +1.44  304 |  +16.71  480 |  West Virginia
 284  Zania Socka-Nguemen       =  +2.89      196  |   +1.59  375 |   +1.29  383 |  +25.34  262 |  Indiana
 285  Anna Minaeva              =  +2.88      166  |   +1.98  231 |   +0.90  640 |  +42.99   31 |  LSU
 286  Grace Ezebilo             =  +2.88      264  |   +1.65  348 |   +1.23  428 |  +15.31  534 |  SMU
 287  Hailey Adams              =  +2.87      263  |   +0.23 1276 |   +2.64   36 |  +18.53  433 |  Rice
 288  Doneelah Washington       =  +2.87      158  |   +1.44  440 |   +1.43  310 |  +25.10  267 |  Ole Miss
 289  Tjasa Turnsek             =  +2.85      228  |   +1.61  366 |   +1.24  421 |  +18.63  429 |  Iowa St.
 290  Gia Cooke                 =  +2.85      235  |   +2.12  201 |   +0.72  782 |   +9.71  772 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Maddi Stewart             =  +2.84      108  |   +0.93  706 |   +1.90  150 |  +40.59   50 |  Nebraska
 292  Katie Fiso                =  +2.84      341  |   +3.76   32 |   -0.92 2500 |  +13.30  602 |  Oregon
 293  Jade Weathersby           =  +2.83      204  |   +1.85  276 |   +0.98  583 |  +13.40  595 |  Florida
 294  Rainey Welson             =  +2.82      136  |   +1.39  458 |   +1.43  307 |  +30.97  156 |  Maryland
 295  Judit Valero              =  +2.79      243  |   +0.80  801 |   +1.99  134 |  +29.25  187 |  Butler
 296  Halle Vice                =  +2.79       97  |   +1.32  491 |   +1.46  299 |  +26.02  242 |  Marquette
 297  Shania James              =  +2.78      248  |   +1.62  360 |   +1.16  465 |  +16.05  511 |  SMU
 298  Nikki Kerstein            =  +2.77      143  |   +1.10  598 |   +1.67  223 |  +24.61  276 |  Wisconsin
 299  Kaelyn Hamilton           =  +2.77      156  |   +1.74  317 |   +1.04  546 |  +30.75  159 |  Houston
 300  Jayda Brown               =  +2.77      155  |   +0.17 1349 |   +2.61   40 |  +29.65  180 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Addison Baxter            =  +2.76      221  |   +0.96  684 |   +1.80  178 |  +16.96  473 |  Miami (OH)
 302  Albina Syla               =  +2.76      145  |   +1.48  418 |   +1.28  392 |  +26.80  224 |  California
 303  Ines Goryanova            =  +2.76      133  |   +1.61  364 |   +1.14  479 |  +38.54   72 |  Baylor
 304  Ashley Sofilkanich        =  +2.75      110  |   +1.54  395 |   +1.21  439 |  +40.32   55 |  Michigan
 305  Adeang Ring               =  +2.74      141  |   +1.56  390 |   +1.19  453 |  +18.60  430 |  Virginia
 306  Fatou Diakite             =  +2.74      206  |   +1.94  246 |   +0.79  714 |  +11.20  706 |  South Fla.
 307  Diawna Carter-Hartley     =  +2.73      151  |   +2.08  212 |   +0.65  842 |  +14.80  550 |  Xavier
 308  Candy Edokpaigbe          =  +2.73      196  |   +1.22  540 |   +1.51  277 |  +13.91  585 |  San Francisco
 309  Zoey Ward                 =  +2.72      305  |   +2.74  103 |   -0.02 1584 |  +15.47  528 |  DePaul
 310  Ny'Ceara Pryor            =  +2.72      238  |   +1.37  468 |   +1.35  350 |  +15.55  526 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Gina Garcia               =  +2.71      250  |   +1.57  386 |   +1.14  482 |  +14.06  581 |  Kansas St.
 312  Saniyah Craig             =  +2.71      197  |   +1.93  253 |   +0.78  733 |  +13.21  610 |  Temple
 313  Carmen Richardson         =  +2.70      120  |   -0.60 2089 |   +3.30   12 |  +19.39  404 |  ETSU
 314  Mya Babbitt               =  +2.69      195  |   +1.80  297 |   +0.88  648 |  +20.79  365 |  Iowa St.
 315  Skye Belker               =  +2.68      289  |   +1.25  528 |   +1.44  306 |   +7.81  884 |  Princeton
 316  Callin Hake               =  +2.68      222  |   +0.66  894 |   +2.02  127 |  +22.99  312 |  Oklahoma St.
 317  Lena Girardi              =  +2.68      234  |   +1.90  263 |   +0.78  726 |  +16.30  497 |  Utah
 318  Nevaeh Thomas             =  +2.68      223  |   +1.46  423 |   +1.21  436 |  +18.67  428 |  Illinois St.
 319  Jhai Johnson              =  +2.68      155  |   +1.26  518 |   +1.42  316 |  +32.24  140 |  Vanderbilt
 320  Rhema Collins             =  +2.68      141  |   +1.64  349 |   +1.03  549 |  +17.00  471 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Aniya Trent               =  +2.67      183  |   +1.38  464 |   +1.29  384 |  +26.26  235 |  Virginia Tech
 322  Kennedy Klick             =  +2.67      121  |   +1.53  399 |   +1.14  485 |  +26.99  218 |  Minnesota
 323  Skylar Jones              =  +2.66      125  |   +1.75  316 |   +0.92  626 |  +33.02  127 |  Baylor
 324  Emily Fisher              =  +2.66      110  |   +1.08  613 |   +1.58  257 |  +36.96   87 |  Nebraska
 325  Saniya Burks              =  +2.65      213  |   +1.47  419 |   +1.18  454 |  +21.92  337 |  Texas St.
 326  Kennedy Cambridge         =  +2.65      245  |   +0.39 1123 |   +2.26   77 |  +18.20  444 |  Ohio St.
 327  Pania Davis               =  +2.65       99  |   +1.80  299 |   +0.84  676 |  +34.23  113 |  Southern California
 328  Tori Schlagel             =  +2.63      205  |   +1.02  647 |   +1.62  241 |  +11.39  695 |  South Dakota
 329  Nevaeh Foster             =  +2.62      247  |   +1.77  308 |   +0.85  672 |  +12.25  654 |  UIC
 330  Madison Morson            =  +2.62      154  |   +1.18  563 |   +1.44  305 |  +24.95  268 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Zennia Thomas             =  +2.62      196  |   +2.39  158 |   +0.23 1297 |  +23.32  307 |  Rutgers
 332  Torin Rogers              =  +2.61      131  |   +0.26 1245 |   +2.35   67 |  +15.19  540 |  App State
 333  Daniela López             =  +2.61      176  |   +1.04  630 |   +1.57  261 |  +14.46  562 |  ETSU
 334  Johnea Donahue            =  +2.60      248  |   +2.17  194 |   +0.43 1065 |   +8.23  854 |  Georgetown
 335  Gianna Corbitt            =  +2.59      191  |   +1.26  517 |   +1.33  364 |  +25.61  254 |  Miami (FL)
 336  Ellie Muller              =  +2.58      154  |   +2.06  216 |   +0.52  972 |  +21.28  353 |  Missouri
 337  Esmeralda Enriquez        =  +2.57      188  |   +1.62  361 |   +0.95  605 |  +27.40  210 |  Houston
 338  Dakota Howard             =  +2.54      192  |   +0.72  847 |   +1.81  176 |  +19.94  387 |  Georgia
 339  Ja'Mia Harris             =  +2.53      220  |   +0.24 1262 |   +2.29   74 |  +13.83  587 |  Auburn
 340  Kylie Torrence            =  +2.53      198  |   +0.40 1116 |   +2.12  100 |  +27.32  211 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Cassie Gallagher          =  +2.52      180  |   +1.89  265 |   +0.63  863 |   +4.54 1102 |  Marshall
 342  Aryss Macktoon            =  +2.52      142  |   +1.25  529 |   +1.27  399 |  +23.35  306 |  Mississippi St.
 343  LaNae' Corbett            =  +2.51      151  |   +0.07 1471 |   +2.45   58 |  +12.49  643 |  Elon
 344  Alyssa Latham             =  +2.51      141  |   +1.79  302 |   +0.72  783 |  +25.85  245 |  Virginia Tech
 345  Nuria Jurjo               =  +2.51      181  |   +1.16  574 |   +1.35  351 |  +19.74  394 |  Miami (OH)
 346  Maya Hernandez            =  +2.51      186  |   +1.73  320 |   +0.78  729 |  +18.25  442 |  LMU (CA)
 347  Mataya Gayle              =  +2.51      235  |   +2.32  167 |   +0.19 1353 |  +10.60  737 |  Penn
 348  Jailyn Banks              =  +2.50      208  |   +0.43 1091 |   +2.07  114 |  +16.78  478 |  Georgia
 349  Mary Ashley Stevenson     =  +2.50      225  |   +0.62  920 |   +1.88  159 |   +5.01 1062 |  Columbia
 350  Brooke Moore              =  +2.49      134  |   +1.03  635 |   +1.46  298 |  +22.81  319 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jill Jekot                =  +2.48      172  |   +1.59  377 |   +0.89  642 |   +3.94 1140 |  Saint Joseph's
 352  Meghan Andersen           =  +2.48      245  |   +1.22  539 |   +1.26  406 |   +6.90  939 |  Fairfield
 353  Anaya Hardy               =  +2.47      203  |   +1.13  588 |   +1.35  352 |  +27.41  209 |  Notre Dame
 354  Olivia Hutcherson         =  +2.46      226  |   +1.20  553 |   +1.27  398 |   +7.86  880 |  Princeton
 355  Jacey Boesel              =  +2.46      101  |   +1.13  585 |   +1.33  362 |  +13.35  599 |  Idaho
 356  Jana El Alfy              =  +2.46       93  |   +1.09  606 |   +1.37  338 |  +20.38  376 |  UConn
 357  Reniya Kelly              =  +2.45      206  |   +1.84  280 |   +0.61  886 |  +13.17  614 |  North Carolina
 358  Tabitha Betson            =  +2.44      151  |   +1.65  347 |   +0.79  720 |  +29.33  184 |  Michigan St.
 359  Morgan Stewart            =  +2.44      210  |   +2.22  179 |   +0.21 1322 |  +20.91  362 |  Florida St.
 360  Blessing Adebanjo         =  +2.43      138  |   +0.40 1121 |   +2.04  122 |  +23.58  296 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Qadence Samuels           =  +2.43      235  |   +0.93  708 |   +1.50  282 |  +12.88  627 |  NC State
 362  Madalena Amaro            =  +2.42      225  |   +0.79  807 |   +1.63  237 |  +14.20  575 |  Monmouth
 363  Lulu Twidale              =  +2.42      228  |   +1.53  402 |   +0.90  639 |  +19.91  388 |  California
 364  Savannah Henderson        =  +2.42      190  |   +1.83  286 |   +0.59  896 |  +23.36  304 |  Florida St.
 365  Heidi Williams            =  +2.42      204  |   +1.30  501 |   +1.11  504 |  +12.73  632 |  UMBC
 366  Taylor Barnes             =  +2.41      239  |   +1.21  543 |   +1.20  445 |  +20.33  378 |  California
 367  Alisha Peavy              =  +2.41      200  |   +1.14  582 |   +1.27  397 |  +18.72  426 |  Tulsa
 368  Maddyn Greenway           =  +2.41      133  |   +1.21  546 |   +1.19  448 |  +37.87   77 |  Kentucky
 369  GiGi Gamble               =  +2.40      251  |   +1.38  465 |   +1.03  553 |  +12.03  666 |  Monmouth
 370  Lety Vasconcelos          =  +2.40       70  |   +0.85  753 |   +1.55  263 |  +41.50   36 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Nyla Brooks               =  +2.40      257  |   +2.55  131 |   -0.15 1731 |  +13.24  607 |  North Carolina
 372  Alicia Tournebize         =  +2.40       71  |   +0.68  879 |   +1.72  203 |  +35.53   95 |  South Carolina
 373  Aliyahna Morris           =  +2.39      227  |   +1.69  337 |   +0.71  794 |   +3.68 1165 |  Arizona
 374  Kyndal Walker             =  +2.39       80  |   +0.30 1197 |   +2.09  106 |   +6.93  935 |  Georgia Tech
 375  Mary-Anna Asare           =  +2.39      284  |   +1.63  358 |   +0.76  745 |  +11.46  692 |  Virginia
 376  Olivia Tucker             =  +2.39       92  |   +1.42  446 |   +0.97  590 |  +27.76  204 |  St. John's (NY)
 377  Josephine Fontana         =  +2.39      190  |   +1.64  350 |   +0.74  765 |  +14.74  551 |  Richmond
 378  Leia Edwards              =  +2.38      179  |   +1.85  278 |   +0.53  951 |   +6.37  973 |  Lehigh
 379  Shay Bollin               =  +2.37      148  |   +1.19  560 |   +1.19  452 |  +20.47  374 |  Wisconsin
 380  Ari Long                  =  +2.37      309  |   +1.56  389 |   +0.82  696 |  +13.20  613 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Evalyse Cole              =  +2.36      227  |   +0.63  918 |   +1.73  200 |   +5.71 1017 |  Toledo
 382  Aaliyah Moore             =  +2.36      135  |   +1.39  460 |   +0.97  587 |  +24.32  284 |  Tennessee
 383  Taryn Sides               =  +2.35      268  |   +0.38 1134 |   +1.97  139 |  +12.64  635 |  Kansas St.
 384  Jadyn Donovan             =  +2.34       85  |   +0.87  744 |   +1.47  293 |  +29.24  188 |  Duke
 385  Emily McElmurry           =  +2.34      145  |   +1.68  338 |   +0.65  839 |   +6.89  940 |  Eastern Wash.
 386  Alisa Williams            =  +2.34      140  |   +1.14  584 |   +1.20  446 |  +25.67  253 |  Indiana
 387  Camryn Tade               =  +2.33      238  |   +1.38  462 |   +0.95  608 |   +7.59  898 |  Army West Point
 388  Carleigh Wenzel           =  +2.33      196  |   +0.87  745 |   +1.46  295 |  +23.68  295 |  Virginia Tech
 389  Samantha Voll             =  +2.33       97  |   +1.75  314 |   +0.57  914 |  +22.12  332 |  St. Thomas (MN)
 390  Jamisyn Stinson           =  +2.32      163  |   +1.85  275 |   +0.47 1028 |   +8.07  864 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Delaney Gibb              =  +2.32      267  |   +1.83  284 |   +0.49 1009 |  +19.63  398 |  BYU
 392  Fiona Hastick             =  +2.31      215  |   +1.15  577 |   +1.16  464 |   +7.96  876 |  Army West Point
 393  Kennedy Austin            =  +2.31      183  |   +1.54  396 |   +0.78  734 |  +13.78  588 |  UMBC
 394  Kejia Ran                 =  +2.31      126  |   +0.89  738 |   +1.42  315 |  +16.91  474 |  Xavier
 395  Laniah Wills              =  +2.30      144  |   +2.35  163 |   -0.05 1619 |  +28.05  198 |  Butler
 396  Julianna LaMendola        =  +2.30      211  |   +1.37  469 |   +0.93  619 |  +16.63  484 |  Miami (OH)
 397  Amber Tretter             =  +2.30      171  |   +0.59  943 |   +1.71  207 |  +20.14  381 |  Miami (OH)
 398  Journey Houston           =  +2.29      152  |   +0.95  693 |   +1.35  348 |  +19.95  386 |  Iowa
 399  Evelina Otto              =  +2.29      129  |   +1.78  307 |   +0.51  973 |  +18.94  419 |  Utah
 400  Taya Ellis                =  +2.29      169  |   +0.59  947 |   +1.70  209 |  +26.87  221 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Payton Hull               =  +2.29      210  |   +1.29  510 |   +1.00  575 |  +14.90  545 |  Abilene Christian
 402  Clare Valentine           =  +2.28      194  |   +0.48 1040 |   +1.80  180 |   +8.05  866 |  Idaho St.
 403  Ksenija Scepanovic        =  +2.28      199  |   +0.88  740 |   +1.40  320 |  +10.33  748 |  Seton Hall
 404  Jocelyn Faison            =  +2.28      128  |   +0.51 1011 |   +1.77  185 |  +21.71  344 |  Iowa
 405  Elsa Lemmilä              =  +2.28      197  |   +0.22 1292 |   +2.06  119 |  +19.31  406 |  Ohio St.
 406  Janessa Kelley            =  +2.28      108  |   +0.67  885 |   +1.60  246 |   +8.60  826 |  Alabama A&M
 407  Ruby Perkins              =  +2.27      227  |   +0.66  896 |   +1.61  244 |  +19.30  408 |  California
 408  Lani Smallwood            =  +2.27       92  |   +0.80  803 |   +1.47  292 |  +29.68  179 |  Mississippi St.
 409  Vittoria Blasigh          =  +2.26      353  |   +1.57  385 |   +0.69  808 |   +9.82  766 |  UCF
 410  Anisa Akinola             =  +2.26      130  |   -0.23 1710 |   +2.49   48 |   +8.33  845 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Fatmata Janneh            =  +2.26      155  |   +1.92  257 |   +0.34 1160 |  +22.66  321 |  Tennessee
 412  Louis Volker              =  +2.26      272  |   +2.13  199 |   +0.12 1415 |  +16.43  489 |  DePaul
 413  Kate Clarke               =  +2.25      308  |   +1.46  426 |   +0.79  717 |  +15.32  532 |  DePaul
 414  Mikaia Litza              =  +2.25      320  |   +2.34  165 |   -0.09 1662 |  +14.58  556 |  DePaul
 415  Lainie Douglas            =  +2.25      186  |   +1.21  545 |   +1.03  547 |  +12.91  624 |  Missouri St.
 416  Olivia Klanac             =  +2.24      182  |   +2.85   94 |   -0.61 2235 |   +4.36 1110 |  Coastal Carolina
 417  Abigail Wright            =  +2.24      271  |   +1.17  568 |   +1.06  532 |   +9.04  803 |  Harvard
 418  Landon Forbes             =  +2.23      144  |   +1.41  449 |   +0.82  689 |  +16.07  509 |  Missouri St.
 419  Jaylah Lampley            =  +2.23      278  |   +1.52  404 |   +0.71  793 |  +20.14  380 |  Rutgers
 420  Averie Lower              =  +2.23      151  |   +1.35  474 |   +0.88  654 |  +25.77  249 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Koko Akridge              =  +2.23      206  |   +0.26 1242 |   +1.97  140 |  +12.48  644 |  Sacramento St.
 422  Natasa Tausova            =  +2.22       93  |   +1.39  456 |   +0.83  683 |  +20.75  367 |  San Francisco
 423  Kinley Lewis              =  +2.22      113  |   +0.29 1217 |   +1.92  144 |  +14.37  567 |  James Madison
 424  Brooke Coffey             =  +2.22       90  |   +0.33 1167 |   +1.89  155 |  +40.52   52 |  Alabama
 425  Anya McKenzie             =  +2.21      115  |   +1.46  427 |   +0.76  753 |  +19.25  410 |  New Hampshire
 426  Hope Hassmann             =  +2.21      142  |   +1.67  343 |   +0.54  947 |   +8.15  860 |  Idaho
 427  Kaleo Anderson            =  +2.19      136  |   +0.55  970 |   +1.65  232 |  +25.52  258 |  Virginia Tech
 428  Jordin Blackmon           =  +2.19      174  |   +0.69  875 |   +1.50  279 |  +21.90  339 |  Rice
 429  Jordan Marshall           =  +2.19      225  |   +0.43 1090 |   +1.76  189 |  +14.24  573 |  Louisiana Tech
 430  Ja'Kyah Smith             =  +2.19      200  |   +0.94  701 |   +1.25  412 |  +23.57  297 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Amiya Joyner              =  +2.19      149  |   +1.89  264 |   +0.30 1218 |  +32.26  139 |  Louisville
 432  Laura Vilcinskas          =  +2.19      111  |   +1.50  412 |   +0.68  814 |  +38.28   76 |  TCU
 433  Kelsey Joens              =  +2.18      191  |   +1.04  629 |   +1.14  484 |   +3.16 1197 |  Villanova
 434  Phoenix Stotijn           =  +2.18      208  |   +1.00  659 |   +1.18  458 |  +14.25  572 |  Auburn
 435  Jasmine Brown-Hagger      =  +2.18      133  |   +2.49  138 |   -0.32 1920 |  +32.59  131 |  Illinois
 436  Hilke Feldrappe           =  +2.17      238  |   +0.25 1258 |   +1.92  145 |   +3.04 1203 |  Columbia
 437  Tootie Lockett            =  +2.17      183  |   +0.90  726 |   +1.26  401 |  +18.70  427 |  Mississippi St.
 438  Lola Donez                =  +2.17      138  |   +1.09  610 |   +1.08  522 |  +13.91  586 |  Fresno St.
 439  Emilee Skinner            =  +2.16      140  |   +0.88  741 |   +1.29  388 |  +21.92  336 |  Duke
 440  Mafalda Monteiro          =  +2.16      153  |   +0.46 1065 |   +1.70  212 |  +13.26  605 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Kendall Bennett           =  +2.16      294  |   +1.26  515 |   +0.90  637 |   +3.79 1159 |  Binghamton
 442  Natalia Chavez            =  +2.16      116  |   +1.59  378 |   +0.57  917 |  +18.21  443 |  Abilene Christian
 443  Sophie Glancey            =  +2.15      214  |   +2.58  126 |   -0.43 2053 |   +9.15  798 |  Santa Clara
 444  Zoe Borter                =  +2.15      190  |   +0.30 1202 |   +1.85  167 |  +10.34  747 |  UC Santa Barbara
 445  Juliann Woodard           =  +2.15      298  |   +0.56  958 |   +1.59  252 |  +10.78  729 |  High Point
 446  Mary Carter               =  +2.13      257  |   +1.38  466 |   +0.76  751 |  +13.15  615 |  Wake Forest
 447  Leah Philpotts            =  +2.13      116  |   -0.18 1659 |   +2.31   70 |  +19.77  392 |  Stony Brook
 448  Aurora Sørbye             =  +2.13      243  |   +2.07  214 |   +0.06 1481 |  +14.73  552 |  Wake Forest
 449  Ariyana Cradle            =  +2.13      145  |   +1.32  493 |   +0.81  699 |  +29.46  182 |  Louisville
 450  Ahrray Young              =  +2.13      139  |   +0.79  809 |   +1.34  358 |  +11.05  712 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Emma Troxell              =  +2.12      140  |   +1.21  547 |   +0.91  636 |  +17.16  467 |  Abilene Christian
 452  Logyn Greer               =  +2.11      193  |   +0.73  844 |   +1.38  332 |  +15.32  533 |  Colorado
 453  Libby Hutton              =  +2.11      169  |   +1.95  245 |   +0.16 1373 |  +12.79  631 |  Boise St.
 454  Brooklynn Haywood         =  +2.11      218  |   +2.16  195 |   -0.05 1613 |  +13.20  612 |  Oregon
 455  Arisa Ihara               =  +2.11      215  |   +1.87  271 |   +0.24 1283 |  +12.29  651 |  Richmond
 456  Moriah Murray             =  +2.10      229  |   +1.25  525 |   +0.85  674 |  +11.56  687 |  Florida
 457  Lydia Chatira             =  +2.10      298  |   +1.70  328 |   +0.40 1101 |   +8.85  815 |  Harvard
 458  Natalya Hodge             =  +2.09      179  |   +0.53  987 |   +1.56  262 |  +18.02  446 |  Missouri
 459  Rhyan Mogel               =  +2.09      143  |   +0.95  690 |   +1.14  483 |  +11.30  699 |  Portland
 460  Jami Hill                 =  +2.09      127  |   +2.12  203 |   -0.03 1591 |  +33.66  120 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Amayah Garcia             =  +2.08      164  |   +1.93  250 |   +0.15 1388 |  +25.60  255 |  Washington
 462  Brittany Harshaw          =  +2.07      222  |   +0.74  842 |   +1.33  361 |  +11.77  677 |  Kansas
 463  Emmie Streams-Stevens     =  +2.06      134  |   +1.69  336 |   +0.38 1127 |   +5.05 1060 |  Maine
 464  Rebecca Donnelly          =  +2.06      194  |   +1.61  367 |   +0.45 1038 |   +7.02  929 |  UC Davis
 465  Whitley Rogers            =  +2.06      161  |   +1.93  249 |   +0.13 1411 |  +17.88  447 |  Arkansas
 466  Gracie Grzesk             =  +2.06      136  |   +2.40  156 |   -0.34 1947 |   +9.40  785 |  Green Bay
 467  Tateyoina Harris          =  +2.06      148  |   +1.67  339 |   +0.38 1119 |   +5.12 1058 |  Coastal Carolina
 468  Meadow Roland             =  +2.05      203  |   +1.71  325 |   +0.34 1159 |   +3.91 1144 |  UNLV
 469  Brilee Price              =  +2.05       70  |   +0.46 1069 |   +1.59  249 |  +25.78  248 |  Austin Peay
 470  Ally Sweeney              =  +2.05      281  |   +2.44  146 |   -0.39 2005 |  +10.12  752 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Breona Hurd               =  +2.05      225  |   +1.26  519 |   +0.79  719 |  +11.72  678 |  Virginia
 472  Taylor Wilson             =  +2.05      208  |   +0.52 1000 |   +1.53  271 |   +7.13  922 |  Army West Point
 473  Amaya Stewart             =  +2.05      168  |   +1.87  270 |   +0.18 1361 |  +13.59  592 |  Rhode Island
 474  Sitaya Fagan              =  +2.05      120  |   +1.72  322 |   +0.32 1185 |  +30.45  164 |  Southern California
 475  Cyanne Coe                =  +2.05      187  |   +0.80  800 |   +1.25  415 |   +8.22  855 |  Fairfield
 476  Bri Robinson              =  +2.05      139  |   +1.44  437 |   +0.61  889 |  +16.10  508 |  South Dakota
 477  Maren Westin              =  +2.04      117  |   +1.18  565 |   +0.87  660 |  +12.50  642 |  Green Bay
 478  Johanna Potter            =  +2.04      115  |   +0.28 1224 |   +1.76  191 |  +17.81  449 |  Stony Brook
 479  Savannah Catalon          =  +2.04      248  |   +0.45 1074 |   +1.58  253 |   +5.66 1021 |  Seton Hall
 480  Shayla Smith              =  +2.04      206  |   +1.10  597 |   +0.93  616 |  +10.86  724 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Sophie Swanson            =  +2.04      224  |   +2.15  197 |   -0.11 1691 |   +3.91 1143 |  Dayton
 482  Ayanna Patterson          =  +2.03       71  |   +1.42  447 |   +0.62  876 |  +43.24   28 |  Kentucky
 483  Daniah Trammell           =  +2.03      166  |   +0.68  882 |   +1.35  347 |  +18.32  439 |  Arkansas
 484  Kyiah Prestridge          =  +2.03      190  |   +1.72  324 |   +0.31 1204 |  +17.61  459 |  Arkansas
 485  Kristen McMillan          =  +2.03      177  |   +0.95  691 |   +1.08  523 |  +13.31  601 |  Indiana St.
 486  Raegan McCowan            =  +2.02      213  |   +1.92  256 |   +0.10 1446 |  +24.55  281 |  Houston
 487  Marley Bell               =  +2.02      128  |   +1.84  279 |   +0.18 1362 |   +9.45  783 |  Bethune-Cookman
 488  Tanja Valancic            =  +2.02      177  |   +0.84  766 |   +1.18  457 |   +0.04 1429 |  Washington St.
 489  Louann Battiston          =  +2.01      269  |   +0.14 1396 |   +1.87  161 |  +16.28  499 |  Rice
 490  Mariam Traore             =  +2.01       97  |   +1.70  330 |   +0.31 1200 |  +26.71  226 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Riley Makalusky           =  +2.00      104  |   +1.70  331 |   +0.30 1212 |  +24.94  269 |  Tennessee
 492  Aubrey Beckham            =  +2.00      216  |   +0.31 1189 |   +1.69  216 |  +18.50  435 |  Georgia
 493  Lay Fantroy               =  +1.99      185  |   +0.90  729 |   +1.09  513 |  +20.55  371 |  Texas St.
 494  Grace Mbugua              =  +1.99       97  |   +0.88  739 |   +1.11  506 |  +34.73  104 |  Louisville
 495  Skylar Forbes             =  +1.98      220  |   +1.95  244 |   +0.03 1514 |   +8.56  828 |  West Virginia
 496  Aina Cargol               =  +1.97      199  |   +0.43 1092 |   +1.54  269 |  +12.33  650 |  San Francisco
 497  Aneisha Scott             =  +1.97      255  |   +1.80  300 |   +0.18 1364 |  +10.52  740 |  Richmond
 498  Nyadieng Yiech            =  +1.97      207  |   +1.05  626 |   +0.92  629 |   +7.70  893 |  Grand Canyon
 499  Karina Bystry             =  +1.96      175  |   +0.81  787 |   +1.15  473 |  +24.74  273 |  Butler
 500  Lilly Williams            =  +1.96       88  |   +1.27  513 |   +0.69  805 |  +32.04  145 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Ashley Knox               =  +1.96       83  |   +1.63  355 |   +0.33 1178 |  +23.15  309 |  Auburn
 502  Olivia Hamlin             =  +1.96      268  |   +1.94  247 |   +0.02 1534 |  +18.48  437 |  BYU
 503  Brooke Winchester         =  +1.96      110  |   +1.76  311 |   +0.20 1334 |  +11.57  686 |  North Florida
 504  Naomy Zonzon-Huyghe       =  +1.95      163  |   +0.20 1326 |   +1.75  192 |  +10.56  739 |  UC Santa Barbara
 505  Aga Makurat               =  +1.95      229  |   +1.10  601 |   +0.85  669 |  +19.41  402 |  Florida St.
 506  Kassie Ingram             =  +1.95      154  |   +0.84  768 |   +1.11  501 |   +5.54 1034 |  Marshall
 507  Peyton Gerdes             =  +1.95      247  |   +0.40 1114 |   +1.54  267 |  +11.58  685 |  High Point
 508  Latazia Williamson        =  +1.95      177  |   +1.30  502 |   +0.64  849 |  +11.07  711 |  South Dakota
 509  Kennedy Simpson           =  +1.95      122  |   +1.25  531 |   +0.70  797 |  +29.91  173 |  Tulane
 510  Blanca Thomas             =  +1.94      126  |   +1.17  570 |   +0.77  739 |  +17.05  469 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Delanie Hill              =  +1.94      219  |   +1.82  290 |   +0.12 1417 |  +11.69  680 |  Rhode Island
 512  EJ Bender                 =  +1.93      110  |   +1.77  309 |   +0.16 1377 |   +6.94  934 |  Villanova
 513  Alonya Waldon             =  +1.93      112  |   +2.46  143 |   -0.53 2168 |   +9.99  757 |  North Florida
 514  Jianna Morris             =  +1.92      264  |   +1.77  310 |   +0.15 1389 |  +14.23  574 |  Arkansas
 515  Kamora Pruitt             =  +1.92      156  |   +0.97  673 |   +0.95  609 |  +12.91  625 |  NC State
 516  Paris Gilmore             =  +1.92       66  |   +0.82  781 |   +1.10  510 |  +16.42  490 |  Marshall
 517  Ainaya Williams           =  +1.91      157  |   +0.93  712 |   +0.98  579 |  +11.47  689 |  Memphis
 518  Alana Reddy               =  +1.91      116  |   +0.20 1322 |   +1.71  206 |  +11.88  672 |  Lehigh
 519  Talexa Weeter             =  +1.91      132  |   +0.25 1254 |   +1.66  229 |  +24.56  279 |  Oklahoma St.
 520  Taliyah Logwood           =  +1.91      131  |   +1.61  363 |   +0.30 1215 |  +14.30  570 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Addy Brown                =  +1.91      179  |   +0.96  687 |   +0.95  606 |  +19.73  395 |  UCLA
 522  Riley Weiss               =  +1.91      281  |   +2.23  177 |   -0.32 1923 |   +1.89 1267 |  Columbia
 523  Ella Weaver               =  +1.91      248  |   +0.67  889 |   +1.24  422 |   +4.56 1099 |  Toledo
 524  Jacy Weisbrod             =  +1.90       81  |   +0.51 1008 |   +1.39  327 |  +33.63  121 |  Butler
 525  Tutu Clayton              =  +1.90      263  |   +0.94  695 |   +0.96  600 |  +10.44  744 |  UIC
 526  Macie Mays                =  +1.90      202  |   +0.78  814 |   +1.12  497 |  +11.04  715 |  Missouri St.
 527  Eve Alexander             =  +1.89      119  |   +0.75  830 |   +1.13  490 |   +7.72  890 |  FGCU
 528  Orlagh Gormley            =  +1.89      265  |   +1.90  262 |   -0.02 1577 |   +2.81 1220 |  Providence
 529  Alicia Newell             =  +1.89      216  |   +0.84  769 |   +1.05  542 |   +5.37 1042 |  George Washington
 530  Tzoana Tampakou           =  +1.89      141  |   +0.19 1330 |   +1.69  215 |  +15.18  541 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Cristina Parrella         =  +1.88      115  |   +0.10 1435 |   +1.78  184 |  +11.52  688 |  Princeton
 532  Ellie Brueggemann         =  +1.88      126  |   +1.79  303 |   +0.09 1456 |  +24.23  286 |  Oklahoma St.
 533  MacKenzie Givens          =  +1.88      175  |   +1.53  398 |   +0.34 1158 |   +8.90  808 |  Marquette
 534  Marya Boiko               =  +1.87       78  |   +0.71  853 |   +1.16  466 |  +32.51  132 |  Maryland
 535  Savi Mi                   =  +1.87      136  |   +1.60  368 |   +0.27 1257 |  +14.40  565 |  San Francisco
 536  Victoria Flores           =  +1.87       77  |   +0.41 1109 |   +1.46  300 |  +22.09  335 |  Rice
 537  Lizzy Spaight             =  +1.87       97  |   +0.72  848 |   +1.15  477 |  +29.96  172 |  Texas
 538  Kalysta Martin            =  +1.86      108  |   +0.85  756 |   +1.02  557 |  +17.86  448 |  North Texas
 539  Kendall Puryear           =  +1.86      239  |   +0.85  754 |   +1.01  561 |   +7.74  888 |  South Fla.
 540  Spela Brecelj             =  +1.86      155  |   +1.63  353 |   +0.23 1293 |  +16.30  498 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Vienna Murray             =  +1.86       68  |   +1.20  550 |   +0.66  833 |  +44.99   19 |  Oklahoma
 542  Olivia Jones              =  +1.85      231  |   +1.39  459 |   +0.47 1026 |  +26.88  220 |  Vanderbilt
 543  Martina Borrellas         =  +1.85      177  |   +1.56  388 |   +0.29 1221 |  +12.16  657 |  Rhode Island
 544  Tiara Thompson            =  +1.85       95  |   +0.14 1393 |   +1.71  205 |  +21.32  350 |  UNCW
 545  Sophie Burrows            =  +1.85      146  |   +2.05  218 |   -0.20 1780 |  +15.87  517 |  North Carolina
 546  Brianna Mead              =  +1.85      141  |   +0.98  672 |   +0.87  659 |   +7.71  891 |  North Florida
 547  Rylie Theuerkauf          =  +1.85      174  |   +1.03  638 |   +0.82  692 |  +21.16  357 |  Tennessee
 548  Rachel Wirts              =  +1.84       76  |   +0.46 1070 |   +1.39  328 |  +13.34  600 |  Villanova
 549  Leyre Urdiain             =  +1.83       87  |   +0.95  694 |   +0.89  643 |  +25.85  247 |  Georgia Tech
 550  Brooke Zartman            =  +1.83      119  |   -0.38 1849 |   +2.21   90 |  +22.79  320 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Kimora Fields             =  +1.83      124  |   +1.33  490 |   +0.50  982 |  +26.13  239 |  Clemson
 552  Edie Clarke               =  +1.82      188  |   -0.33 1807 |   +2.15   96 |  +20.48  373 |  Clemson
 553  Amy Terrian               =  +1.82      168  |   +0.42 1098 |   +1.40  326 |  +21.30  351 |  Michigan St.
 554  GiGi Battle               =  +1.82      111  |   +1.34  484 |   +0.48 1015 |  +26.32  234 |  Indiana
 555  Jordan Hunter             =  +1.82      208  |   +1.33  488 |   +0.49 1003 |   +9.19  795 |  Memphis
 556  Tyreona Sibley            =  +1.81      164  |   +1.26  520 |   +0.56  930 |  +18.84  420 |  Georgia
 557  Jaliya Davis              =  +1.81      231  |   +1.59  376 |   +0.22 1314 |   +8.89  810 |  Kansas
 558  Sylvie Jackson            =  +1.80       69  |   +0.68  878 |   +1.12  495 |  +22.89  314 |  Davidson
 559  Shorna Preston            =  +1.80       86  |   -0.68 2183 |   +2.48   51 |  +11.66  682 |  FIU
 560  Olivia Downs              =  +1.79      189  |   +1.04  632 |   +0.76  750 |   +9.51  782 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  LA Sneed                  =  +1.79      181  |   +2.19  188 |   -0.40 2016 |  +22.97  313 |  Oklahoma St.
 562  Kyla Abraham              =  +1.79       80  |   +0.63  914 |   +1.15  469 |  +37.45   81 |  Baylor
 563  Camdyn Nelson             =  +1.79      271  |   +1.86  273 |   -0.08 1658 |   +5.32 1046 |  Northwestern
 564  Zyanna Walker             =  +1.78      201  |   +0.50 1025 |   +1.28  391 |  +14.37  568 |  Colorado
 565  Emerald Parker            =  +1.78      188  |   +0.63  915 |   +1.15  476 |  +19.52  399 |  Texas A&M
 566  Riley Grohman             =  +1.78      155  |   +1.12  591 |   +0.66  834 |  +13.14  616 |  Abilene Christian
 567  Channah Gannon            =  +1.78      114  |   +0.06 1475 |   +1.72  204 |   +3.86 1151 |  Southern Ind.
 568  Vivian Iwuchukwu          =  +1.78      212  |   +1.63  356 |   +0.14 1394 |   +9.73  771 |  Florida
 569  Bralyah Miller            =  +1.77       72  |   +1.24  532 |   +0.53  959 |  +20.86  363 |  North Texas
 570  Ella Riggs                =  +1.77      120  |   +0.97  679 |   +0.81  702 |   -1.98 1584 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Abbey Schreacke           =  +1.76      131  |   +1.51  408 |   +0.25 1269 |  +17.77  452 |  Missouri
 572  Journee Hampton           =  +1.76      177  |   +1.34  480 |   +0.42 1072 |   +6.74  951 |  UT Arlington
 573  Alyssa Sand               =  +1.76      131  |   +0.93  713 |   +0.83  685 |  +12.53  641 |  St. Thomas (MN)
 574  Tayla Thomas              =  +1.74      151  |   +1.58  381 |   +0.16 1381 |  +20.62  369 |  Minnesota
 575  Deborah Davenport         =  +1.74      104  |   +0.05 1484 |   +1.69  217 |  +25.89  244 |  Arizona St.
 576  Niamya Holloway           =  +1.73      128  |   +0.24 1270 |   +1.50  283 |   +8.24  853 |  Creighton
 577  Mya Moore                 =  +1.73      162  |   +0.94  705 |   +0.80  710 |   +7.76  886 |  Creighton
 578  Charnelle Hoof            =  +1.73      174  |   +0.08 1458 |   +1.65  230 |   -0.42 1464 |  Nicholls
 579  Katie Diao                =  +1.73       70  |   +0.95  692 |   +0.78  725 |  +19.27  409 |  Yale
 580  Eris Lester               =  +1.73       74  |   +1.17  573 |   +0.56  928 |  +24.24  285 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Brooke Bender             =  +1.73       81  |   +0.48 1045 |   +1.24  418 |  +14.48  561 |  Villanova
 582  Jaida Civil               =  +1.73      179  |   +0.34 1157 |   +1.39  329 |  +19.06  416 |  Ole Miss
 583  Caya Smith                =  +1.72      186  |   +1.74  318 |   -0.01 1573 |  +30.30  167 |  Oklahoma
 584  Gigi Bower                =  +1.72       85  |   +0.84  757 |   +0.88  655 |  +13.37  597 |  Ohio
 585  Emma Risch                =  +1.72      146  |   +1.25  530 |   +0.47 1020 |  +21.16  358 |  Florida St.
 586  Alexa Kinas               =  +1.72      246  |   +0.29 1215 |   +1.43  312 |  +16.24  503 |  Tulsa
 587  Kynnedi Davis             =  +1.72      183  |   +1.04  628 |   +0.67  824 |   +9.28  786 |  Southern Ill.
 588  Prasayus Notoa            =  +1.72      203  |   +1.51  409 |   +0.21 1327 |  +19.81  391 |  BYU
 589  Crystal Henderson         =  +1.72      225  |   +1.20  551 |   +0.52  971 |  +18.99  418 |  Texas St.
 590  Sammie Wagner             =  +1.71      220  |   +1.82  291 |   -0.10 1683 |   +7.27  914 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Dasha Biriuk              =  +1.71       79  |   +0.92  717 |   +0.79  723 |  +18.77  424 |  Grand Canyon
 592  Myanna Hatchette          =  +1.70      221  |   +0.40 1115 |   +1.30  381 |   +4.74 1081 |  Siena
 593  Vivien Nejašmić           =  +1.70      146  |   +0.01 1505 |   +1.69  218 |   +3.63 1169 |  La Salle
 594  Divine Dibula             =  +1.70      198  |   +1.34  481 |   +0.36 1144 |  +11.31  698 |  Monmouth
 595  Rayna Williams            =  +1.69       99  |   +0.09 1440 |   +1.60  247 |   -3.70 1703 |  A&M-Corpus Christi
 596  Martina Boba              =  +1.69      146  |   +0.69  871 |   +1.00  574 |  +11.59  684 |  Bryant
 597  Sarah Rambus              =  +1.69      205  |   +1.17  571 |   +0.52  970 |  +16.25  502 |  Syracuse
 598  McKinley Willardson       =  +1.69      110  |   +0.15 1375 |   +1.53  270 |  +16.87  475 |  California Baptist
 599  Erica Finney              =  +1.68      126  |   +1.69  335 |   -0.00 1563 |  +15.93  515 |  LMU (CA)
 600  Anala Nelson              =  +1.68      167  |   +0.61  932 |   +1.07  528 |  +13.12  619 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Grace Oliver              =  +1.68      190  |   +1.27  512 |   +0.41 1089 |   +9.07  802 |  Boston College
 602  Kathy Kersaint            =  +1.67      200  |   +0.59  942 |   +1.08  521 |  +11.05  713 |  Monmouth
 603  Molly Lavin               =  +1.67      174  |   +1.30  504 |   +0.37 1132 |   +4.79 1078 |  Drexel
 604  Dionna Gray               =  +1.67      128  |   -0.55 2036 |   +2.22   87 |   +7.77  885 |  Arizona
 605  Maya Braxton-Young        =  +1.66      205  |   +1.00  662 |   +0.66  835 |   +9.93  761 |  New Hampshire
 606  Zoe Best                  =  +1.66      214  |   +0.55  965 |   +1.10  508 |   +1.53 1292 |  Charlotte
 607  Emma Broliron             =  +1.66      103  |   +0.29 1212 |   +1.36  340 |  +23.86  292 |  Michigan St.
 608  Ella Uriarte              =  +1.65      132  |   +1.00  657 |   +0.65  841 |   +6.10  993 |  Idaho
 609  Brianna McDermott         =  +1.65      158  |   +1.35  475 |   +0.31 1209 |   +1.94 1263 |  Holy Cross
 610  Bryn Martin               =  +1.65      130  |   +1.19  556 |   +0.46 1030 |  +22.82  317 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Vanessa Harris            =  +1.65      238  |   +0.78  812 |   +0.87  661 |   +9.76  768 |  Florida
 612  Hayleigh Breland          =  +1.65      224  |   +1.46  430 |   +0.19 1347 |  +12.06  663 |  Southern Miss.
 613  Maggie Hutka              =  +1.65      165  |   +1.03  634 |   +0.61  881 |   +5.33 1045 |  Idaho St.
 614  Adora Nwude               =  +1.64      142  |   +0.50 1022 |   +1.15  474 |  +16.16  506 |  Wake Forest
 615  Shannon Blacher           =  +1.64      150  |   +0.50 1019 |   +1.14  478 |   +0.25 1414 |  Southern Ind.
 616  Grace Ndubueze            =  +1.64       78  |   +0.09 1439 |   +1.55  265 |  +26.33  233 |  Mississippi St.
 617  Bonnie Deas               =  +1.64      161  |   -0.11 1603 |   +1.75  194 |  +20.10  384 |  UCLA
 618  Jada Gay                  =  +1.64      134  |   +0.30 1198 |   +1.33  363 |  +14.83  548 |  Southern Miss.
 619  Kanija Daniel             =  +1.64      181  |   +0.93  714 |   +0.71  795 |  +22.14  330 |  Tulane
 620  Shelby Bowman             =  +1.64      105  |   +1.20  552 |   +0.44 1055 |   +9.22  791 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Eva Ruse                  =  +1.63      233  |   +1.96  241 |   -0.32 1931 |   +6.68  955 |  San Diego
 622  Somto Okafor              =  +1.63       72  |   +0.86  748 |   +0.77  740 |  +29.59  181 |  UCLA
 623  Marissa Gingrich          =  +1.63      114  |   +0.10 1430 |   +1.53  272 |  +15.60  525 |  NJIT
 624  Stefanie Ingram           =  +1.63      254  |   +1.21  544 |   +0.41 1081 |   +6.78  946 |  South Fla.
 625  Keira Lindemans           =  +1.62       92  |   +1.45  436 |   +0.17 1365 |   +9.96  759 |  Oregon St.
 626  Emily Robinson            =  +1.62      298  |   +1.29  508 |   +0.33 1180 |  +13.63  591 |  Arkansas
 627  Jasmine Bascoe            =  +1.62      288  |   +1.96  240 |   -0.34 1946 |   +0.84 1371 |  Villanova
 628  Ashanti Fox               =  +1.62      218  |   +0.94  697 |   +0.67  818 |   +3.96 1138 |  Elon
 629  Alaina Williams           =  +1.61      141  |   +1.01  656 |   +0.60  890 |  +15.69  521 |  UMBC
 630  Chloe Sotell              =  +1.60       73  |   +1.53  400 |   +0.07 1469 |  +31.91  147 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Carmen Morales Romero     =  +1.60      119  |   +1.37  470 |   +0.24 1285 |  +15.21  538 |  Southern Ill.
 632  Syvannah Dawson           =  +1.60      120  |   +0.82  776 |   +0.78  735 |  +16.66  481 |  St. John's (NY)
 633  Reyleigh Hess             =  +1.60      138  |   +1.10  599 |   +0.49  994 |  +15.92  516 |  California Baptist
 634  Allison Kaminski          =  +1.60       73  |   +1.13  586 |   +0.47 1029 |   -5.94 1858 |  FDU
 635  Olivia Anderson           =  +1.59      103  |   +0.32 1173 |   +1.27  396 |  +12.99  621 |  UC Santa Barbara
 636  Asha Sra                  =  +1.59      126  |   -0.29 1775 |   +1.89  157 |  +23.55  300 |  Tulane
 637  Sharni Reisinger          =  +1.59      136  |   +0.24 1266 |   +1.35  346 |  +15.39  530 |  Davidson
 638  Paloma Garcia Rosado      =  +1.59      151  |   +0.38 1136 |   +1.21  440 |   +2.89 1215 |  Hofstra
 639  Teigh Yeast               =  +1.59      260  |   +0.53  990 |   +1.06  534 |   +6.13  991 |  Robert Morris
 640  Kate Amelotte             =  +1.59       81  |   -0.49 1965 |   +2.07  113 |  +13.13  617 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Neleigh Gessert           =  +1.59      130  |   +0.21 1307 |   +1.38  333 |   +6.70  954 |  Creighton
 642  Ja'Quoia Jones-Brown      =  +1.58      138  |   +0.47 1056 |   +1.11  500 |  +11.96  668 |  James Madison
 643  Elena Alvarez Castellanos =  +1.58      181  |   +0.35 1154 |   +1.24  423 |   +8.41  835 |  Davidson
 644  Natalie Wetzel            =  +1.58      140  |   +1.23  535 |   +0.35 1148 |  +24.61  275 |  Miami (FL)
 645  Mariah Clayton            =  +1.58      185  |   +1.19  555 |   +0.39 1114 |  +13.38  596 |  Southern Miss.
 646  Clarence Djuela           =  +1.58       68  |   +0.24 1265 |   +1.34  356 |  +22.16  329 |  Georgetown
 647  Zawadi Ogot               =  +1.58      108  |   +0.35 1150 |   +1.22  431 |  +12.71  633 |  Fresno St.
 648  Gabriella Kelley          =  +1.57      100  |   +0.90  727 |   +0.67  826 |  +14.44  563 |  Penn
 649  Isi Etute                 =  +1.57      143  |   +1.02  641 |   +0.55  940 |  +29.35  183 |  Texas
 650  Kinley Asp                =  +1.57      239  |   +1.31  500 |   +0.27 1261 |   +5.20 1054 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Trystan James             =  +1.56      169  |   +1.18  564 |   +0.38 1117 |   +2.47 1234 |  UNLV
 652  Ivana Krajina             =  +1.56      105  |   +0.16 1364 |   +1.40  325 |  +21.17  356 |  LMU (CA)
 653  Allie Turner              =  +1.55      297  |   +0.49 1038 |   +1.07  530 |   +4.81 1073 |  Gonzaga
 654  Edessa Noyan              =  +1.55       76  |   +1.58  382 |   -0.03 1588 |  +35.12  101 |  Nebraska
 655  Theresa Hagans            =  +1.55      299  |   +0.49 1031 |   +1.06  535 |  +11.83  673 |  SMU
 656  Daejah Richmond           =  +1.55      200  |   +0.43 1093 |   +1.12  498 |  +10.51  741 |  Memphis
 657  Danielle Osho             =  +1.55      209  |   +0.22 1286 |   +1.32  371 |  +11.28  700 |  Auburn
 658  Natassja Kolff            =  +1.54       68  |   +0.41 1106 |   +1.13  488 |  +32.21  141 |  Rutgers
 659  Erica Gribble             =  +1.54       77  |   +1.54  393 |   +0.00 1553 |  +24.46  283 |  Virginia
 660  Ande'a Cherisier          =  +1.54       71  |   +0.99  666 |   +0.56  929 |  +34.63  105 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Aleah Snead               =  +1.54      160  |   +1.01  655 |   +0.53  956 |   +1.15 1337 |  Saint Joseph's
 662  Monet Dance               =  +1.54      158  |   +0.30 1210 |   +1.24  419 |   +6.92  936 |  William & Mary
 663  Zoe Brooks                =  +1.53       97  |   +0.89  735 |   +0.64  854 |  +15.77  519 |  NC State
 664  Brittani Wells            =  +1.53      254  |   +1.34  476 |   +0.18 1358 |  +12.14  659 |  Louisiana Tech
 665  Clare Coyle               =  +1.53      215  |   +0.52  995 |   +1.00  571 |   +6.83  942 |  Furman
 666  Malia Ruud                =  +1.53      137  |   +0.16 1367 |   +1.37  336 |   +0.07 1426 |  Washington St.
 667  Marie Outlay              =  +1.53      164  |   +0.16 1371 |   +1.37  334 |   +1.44 1304 |  Detroit Mercy
 668  Aniya Hooker              =  +1.53      200  |   +1.80  298 |   -0.28 1866 |   +8.42  834 |  Santa Clara
 669  Kyla Bryant               =  +1.52      186  |   +0.79  805 |   +0.73  778 |   +3.62 1170 |  Ga. Southern
 670  Ja'Kahla Craft            =  +1.52      242  |   +0.22 1290 |   +1.30  380 |   +5.17 1055 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Lauren Whittaker          =  +1.52      244  |   +1.08  618 |   +0.44 1056 |   +5.64 1026 |  Gonzaga
 672  Kira Reynolds             =  +1.51      113  |   +0.16 1372 |   +1.36  343 |  +17.35  464 |  Colorado
 673  Safi Kolliegbo            =  +1.51      187  |   +1.32  494 |   +0.20 1337 |   -0.02 1440 |  Delaware
 674  Aima Ofunrein             =  +1.51      175  |   +1.58  380 |   -0.07 1645 |   +3.90 1148 |  Brown
 675  Dora Toman                =  +1.51      188  |   +0.69  873 |   +0.82  691 |  +15.73  520 |  Tulsa
 676  Hannah Wickstrom          =  +1.51      288  |   +1.75  315 |   -0.25 1835 |   +9.17  796 |  Purdue
 677  Ava Schmidt               =  +1.50      109  |   +0.92  718 |   +0.59  901 |  +16.49  487 |  Santa Clara
 678  Ashley Singhateh          =  +1.50      243  |   +1.83  283 |   -0.33 1937 |   +6.42  969 |  Indiana St.
 679  Joy Egbuna                =  +1.50       85  |   +0.89  737 |   +0.61  882 |  +25.74  250 |  Florida St.
 680  Queen Ikhiuwu             =  +1.50      127  |   +0.07 1466 |   +1.43  309 |  +14.57  557 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Raina Tomasicka           =  +1.50      152  |   -0.37 1841 |   +1.87  164 |   +9.16  797 |  New Mexico St.
 682  Maya Foz                  =  +1.50      167  |   +0.76  824 |   +0.73  772 |   +8.27  849 |  Grand Canyon
 683  Lala Woods                =  +1.49      170  |   +0.94  696 |   +0.55  935 |   +7.02  930 |  Maine
 684  Aolani Woldai             =  +1.49      160  |   +0.13 1403 |   +1.36  339 |  +14.87  546 |  UTEP
 685  Sa'Mya Wyatt              =  +1.49      189  |   +0.81  785 |   +0.67  820 |  +14.83  547 |  St. John's (NY)
 686  Maddy Skorupski           =  +1.48      247  |   +1.86  272 |   -0.38 1989 |   +2.26 1245 |  Green Bay
 687  Reychel Douglas           =  +1.48      119  |   +0.43 1094 |   +1.05  540 |  +19.43  401 |  Rice
 688  Ines Garcia Monje         =  +1.48      130  |   +0.31 1182 |   +1.17  461 |   +9.76  769 |  Davidson
 689  Zachara Perkins           =  +1.48      294  |   +1.67  342 |   -0.19 1762 |  +16.76  479 |  Rutgers
 690  Addison Harris            =  +1.48      112  |   -0.42 1903 |   +1.90  151 |   -0.74 1492 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Madison O'Connor          =  +1.47       79  |   +0.39 1127 |   +1.08  518 |   +1.10 1345 |  Montana St.
 692  Lyriq Mastin              =  +1.47      104  |   +0.27 1237 |   +1.20  443 |   +2.88 1217 |  Tennessee Tech
 693  Ann Zachariah             =  +1.46      162  |   +1.46  424 |   -0.00 1558 |  +11.14  708 |  VCU
 694  Taylor Young              =  +1.46      227  |   +1.44  439 |   +0.02 1535 |   +3.91 1145 |  Oregon St.
 695  Jenessa Cotton            =  +1.45      101  |   +0.20 1319 |   +1.25  410 |  +15.35  531 |  Sacramento St.
 696  McKenzie Mathurin         =  +1.45      265  |   +1.91  259 |   -0.46 2080 |  +12.55  639 |  Missouri
 697  Kortney Doman             =  +1.45      188  |   +0.51 1014 |   +0.95  610 |   +3.79 1158 |  Southern Utah
 698  TaTianna Stovall          =  +1.44      161  |   +1.16  576 |   +0.28 1238 |   +7.96  875 |  Chattanooga
 699  Kayla Cooper              =  +1.44      251  |   +1.01  652 |   +0.43 1063 |   +8.04  867 |  Southern Ill.
 700  Adaline Sheplee           =  +1.44      218  |   +1.05  627 |   +0.39 1108 |  +13.29  603 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Sofia Alonso              =  +1.44      190  |   +2.33  166 |   -0.89 2478 |  +12.85  628 |  California Baptist
 702  Kaniya Boyd               =  +1.44      221  |   +0.41 1110 |   +1.03  551 |  +15.43  529 |  Texas A&M
 703  Allison Heathcock         =  +1.44      172  |   +0.28 1227 |   +1.16  463 |   +5.25 1052 |  Creighton
 704  Teagan Mallegni           =  +1.43      222  |   +0.64  912 |   +0.79  712 |  +13.92  582 |  Wisconsin
 705  Lucile Jerome             =  +1.43      229  |   +2.30  169 |   -0.86 2455 |   +5.94 1005 |  Xavier
 706  Jalynn Bristow            =  +1.43      250  |   -0.50 1977 |   +1.93  143 |  +10.91  720 |  Texas Tech
 707  Nohealani Stores          =  +1.43       66  |   +0.12 1409 |   +1.31  379 |  +17.78  451 |  UC Irvine
 708  Asani Ceaser              =  +1.43      127  |   +1.19  558 |   +0.24 1278 |   +9.13  799 |  Harvard
 709  Breanna Williams          =  +1.43      131  |   +1.66  344 |   -0.24 1820 |   +7.57  900 |  Arizona
 710  Alexia Bujold             =  +1.43      239  |   +0.18 1342 |   +1.25  416 |   +5.56 1033 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  London Weaver             =  +1.43      134  |   -0.04 1547 |   +1.47  294 |  +10.74  730 |  Chattanooga
 712  Kylee Fox                 =  +1.42      189  |   +1.88  267 |   -0.46 2084 |   +8.06  865 |  Santa Clara
 713  Olivia Johnston           =  +1.42      137  |   +0.55  962 |   +0.87  657 |   +7.74  889 |  Lehigh
 714  Gina Davorija             =  +1.42      233  |   +3.02   85 |   -1.60 2855 |  +14.38  566 |  DePaul
 715  Shakira Gresham           =  +1.42      134  |   +0.16 1363 |   +1.26  408 |   +0.39 1399 |  Longwood
 716  Kaylah Turner             =  +1.42      201  |   +2.37  162 |   -0.95 2528 |   +8.36  843 |  Temple
 717  Emilie Bessell            =  +1.41      177  |   +0.98  669 |   +0.43 1064 |   +9.79  767 |  Davidson
 718  Samirah Mamoudou          =  +1.41      140  |   +1.62  362 |   -0.21 1787 |   +0.28 1413 |  Jacksonville
 719  Maggie Mendelson          =  +1.41      146  |   -0.84 2345 |   +2.25   80 |   +5.34 1044 |  Pepperdine
 720  Thalia Shepard            =  +1.41      212  |   -0.48 1958 |   +1.88  158 |   -1.82 1573 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Yu Han Lin                =  +1.39      213  |   +0.80  793 |   +0.59  899 |   +3.99 1133 |  Marquette
 722  Ashna Tambe               =  +1.39       72  |   +0.63  917 |   +0.76  749 |  +15.30  536 |  Penn
 723  Kailyn Gilbert            =  +1.39      286  |   +0.33 1165 |   +1.06  537 |  +15.07  543 |  Texas A&M
 724  Antonicia Moultrie        =  +1.39      102  |   +0.26 1243 |   +1.13  493 |   +8.86  812 |  Ohio
 725  Holland Harris            =  +1.39      117  |   +0.21 1313 |   +1.18  455 |  +21.78  342 |  Clemson
 726  Jillian Huerter           =  +1.38      192  |   +1.11  596 |   +0.28 1243 |   +4.18 1118 |  Fairfield
 727  Aniah Smith               =  +1.38      120  |   +1.85  277 |   -0.46 2090 |   +0.95 1363 |  Jacksonville
 728  Kate Hollifield           =  +1.38      135  |   +0.89  736 |   +0.49  999 |  +13.43  594 |  Western Caro.
 729  Nile Muguira Orbe         =  +1.38       88  |   +0.62  924 |   +0.76  748 |  +11.02  716 |  Western Mich.
 730  Harmonie Ware             =  +1.38      132  |   +0.65  904 |   +0.73  776 |  +16.86  476 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Dee Alexander             =  +1.37      146  |   +1.26  516 |   +0.11 1432 |   +5.73 1015 |  Cincinnati
 732  Alicia Courthiau          =  +1.37      222  |   +1.31  496 |   +0.06 1485 |  +13.23  609 |  Wisconsin
 733  Krista Lukasevica         =  +1.37      123  |   +0.80  795 |   +0.57  918 |  +14.56  558 |  UTEP
 734  Kaety L'Amoreaux          =  +1.37      273  |   +1.40  455 |   -0.03 1590 |   +3.56 1175 |  Fairfield
 735  Gabby Grantham-Medley     =  +1.37      177  |   +1.25  523 |   +0.12 1426 |   +8.09  862 |  Duquesne
 736  Rachael Okokoh            =  +1.36      118  |   -0.65 2155 |   +2.02  128 |  +20.37  377 |  Ole Miss
 737  Ava Miles                 =  +1.36       89  |   +1.39  457 |   -0.03 1594 |  +32.34  136 |  Nebraska
 738  Knisha Godfrey            =  +1.36      124  |   +0.59  941 |   +0.76  746 |  +21.36  349 |  Ole Miss
 739  Michaela Fairwell         =  +1.36       84  |   +1.41  450 |   -0.05 1616 |  +14.26  571 |  UC San Diego
 740  Brecken Snotherly         =  +1.35      290  |   +1.02  648 |   +0.34 1163 |   +9.24  788 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Martina Anyango           =  +1.35      150  |   +0.72  846 |   +0.63  869 |  +13.36  598 |  Texas Tech
 742  Natalie Picton            =  +1.35      211  |   -0.14 1617 |   +1.49  288 |  +10.01  756 |  Sacramento St.
 743  Isabella Wesley           =  +1.35      207  |   +0.96  681 |   +0.39 1112 |   +1.83 1270 |  Brown
 744  Vanessa McManus           =  +1.34      189  |   +1.02  644 |   +0.33 1179 |  +10.73  731 |  Monmouth
 745  Raven Preston             =  +1.34      138  |   +1.12  590 |   +0.23 1294 |   +8.37  841 |  App State
 746  Ayanna Franks             =  +1.34      222  |   +0.97  676 |   +0.38 1128 |   -0.54 1472 |  Massachusetts
 747  Yasmeen Schmidt           =  +1.34       87  |   +1.09  608 |   +0.25 1268 |  +11.65  683 |  Grand Canyon
 748  Grace McDonough           =  +1.34      185  |   +0.82  783 |   +0.52  966 |   +8.25  852 |  James Madison
 749  Tanyuel Welch             =  +1.33      201  |   +1.72  323 |   -0.39 2001 |  +12.36  649 |  Missouri
 750  Tyi Skinner               =  +1.33      188  |   +1.19  559 |   +0.14 1397 |  +14.50  560 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Keira Scott               =  +1.33      171  |   +0.22 1287 |   +1.11  505 |  +15.93  514 |  Syracuse
 752  Naylee Cortes             =  +1.33       93  |   +0.84  765 |   +0.49 1000 |  +17.65  456 |  UNCW
 753  Meri Kanerva              =  +1.32      269  |   +0.44 1087 |   +0.88  647 |   +5.63 1027 |  Xavier
 754  Eva Agba                  =  +1.32      185  |   +0.71  857 |   +0.61  880 |   +7.70  892 |  New Mexico St.
 755  Melicia Nelson            =  +1.32       95  |   +1.18  567 |   +0.14 1395 |   +8.41  837 |  Southern Utah
 756  Saroiya Ajomale           =  +1.32      210  |   +1.08  611 |   +0.24 1284 |   +8.40  839 |  Indiana St.
 757  Mallory Heyer             =  +1.31      265  |   +1.82  287 |   -0.51 2148 |  +12.53  640 |  Oregon
 758  Anna Liepina              =  +1.30      112  |   +1.09  603 |   +0.21 1326 |  +23.97  288 |  Miami (FL)
 759  Josie Agnew               =  +1.30      162  |   +0.08 1460 |   +1.22  432 |  +12.20  655 |  California Baptist
 760  Zara Russell              =  +1.30      130  |   +1.14  581 |   +0.16 1384 |  +18.29  441 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kennedy Umeh              =  +1.30       70  |   +0.21 1303 |   +1.09  514 |   +7.97  873 |  Stanford
 762  Elina Aarnisalo           =  +1.30      151  |   +1.40  453 |   -0.10 1681 |  +15.54  527 |  UCLA
 763  Zhen Craft                =  +1.30      104  |   +0.12 1408 |   +1.17  459 |  +26.17  237 |  Tennessee
 764  Amourie Porter            =  +1.30      211  |   +1.66  345 |   -0.36 1968 |   +6.14  990 |  South Fla.
 765  Destiny Agubata           =  +1.29      244  |   +1.36  472 |   -0.07 1642 |   +4.10 1125 |  Georgetown
 766  Lilly Taulelei            =  +1.29      122  |   +0.67  883 |   +0.62  878 |  +17.72  453 |  Rice
 767  Hannah Linthacum          =  +1.29      163  |   +0.92  715 |   +0.36 1139 |  +10.68  735 |  Missouri St.
 768  Lily Zeinstra             =  +1.29      240  |   +1.02  643 |   +0.27 1260 |   -0.96 1510 |  FGCU
 769  Kate Novik                =  +1.28      186  |   +0.23 1280 |   +1.05  538 |   +6.91  937 |  South Fla.
 770  Jaeden Pratt              =  +1.28      158  |   +0.84  760 |   +0.44 1058 |  +17.18  466 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jordan Ode                =  +1.28      247  |   +1.34  482 |   -0.06 1628 |   +4.68 1085 |  Georgia Tech
 772  Ivy Brown                 =  +1.28      129  |   +1.10  602 |   +0.18 1360 |  +10.89  721 |  Fresno St.
 773  Serenity Lancaster        =  +1.28       68  |   +1.57  384 |   -0.30 1885 |  +18.79  422 |  St. John's (NY)
 774  Jovana Jevtovic           =  +1.28       92  |   +0.74  840 |   +0.54  946 |  +20.77  366 |  California
 775  Halli Poock               =  +1.28      271  |   +2.26  175 |   -0.98 2551 |   +7.05  928 |  Murray St.
 776  Alyssa Jackson            =  +1.27      141  |   +0.86  750 |   +0.42 1075 |   +8.86  813 |  San Diego St.
 777  Baylee Lowder             =  +1.27      143  |   +0.91  723 |   +0.36 1135 |   +1.36 1315 |  Coastal Carolina
 778  Lauryn Swann              =  +1.27      132  |   -0.02 1527 |   +1.29  386 |  +23.81  293 |  Rutgers
 779  Milena Lund               =  +1.27       83  |   +0.87  743 |   +0.40 1095 |  +14.56  559 |  UMass Lowell
 780  Julia Dalan               =  +1.27      119  |   +0.52  993 |   +0.75  759 |   +9.42  784 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Caterina Piatti           =  +1.27      223  |   +1.40  451 |   -0.13 1712 |  +11.00  717 |  Virginia
 782  Keanna Salave'a           =  +1.27      115  |   -0.14 1616 |   +1.41  319 |   +5.87 1009 |  Idaho
 783  Kailyn Fields             =  +1.26      165  |   +1.25  524 |   +0.01 1549 |   +0.69 1378 |  Radford
 784  Karina Gordon             =  +1.26      148  |   +0.56  959 |   +0.70  799 |   +2.41 1237 |  FGCU
 785  Cassidy Geddes            =  +1.25      199  |   -0.56 2049 |   +1.82  175 |   +4.35 1112 |  William & Mary
 786  Jamison Philip            =  +1.25       94  |   +0.09 1443 |   +1.16  467 |   +0.34 1405 |  Montana St.
 787  Delaney White             =  +1.25      129  |   -0.08 1578 |   +1.33  369 |   +7.68  895 |  UC Irvine
 788  Brooke Suttle             =  +1.25      243  |   +0.83  770 |   +0.42 1077 |   +7.25  916 |  Penn
 789  Lily Carmody              =  +1.24      258  |   +0.79  811 |   +0.46 1034 |   +4.80 1074 |  Northwestern
 790  Addison Deal              =  +1.24      227  |   +2.03  220 |   -0.79 2389 |  +12.90  626 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Rylee Little              =  +1.24      144  |   +0.92  720 |   +0.32 1183 |  +15.82  518 |  Utah
 792  Kassidy Thompson          =  +1.24      166  |   +0.10 1432 |   +1.14  486 |   +9.58  778 |  New Hampshire
 793  Mady Cartwright           =  +1.23      199  |   +0.50 1017 |   +0.73  777 |  +15.60  522 |  Tulsa
 794  Lucia France              =  +1.23      115  |   +0.76  820 |   +0.47 1023 |  +10.93  719 |  ETSU
 795  Marta Guilera             =  +1.23       88  |   +0.00 1515 |   +1.23  426 |   +1.38 1312 |  Winthrop
 796  Kayla King                =  +1.23      119  |   -0.02 1530 |   +1.25  411 |  +21.08  361 |  Houston
 797  Ashlynn Brooke            =  +1.23      122  |   +0.21 1299 |   +1.02  560 |   +3.07 1201 |  NIU
 798  Haven Ford                =  +1.22      236  |   +2.02  222 |   -0.80 2402 |   +7.12  923 |  Murray St.
 799  Tierney Madigan           =  +1.22      220  |   +1.45  432 |   -0.24 1823 |   +0.34 1406 |  Milwaukee
 800  Dani Ceseretti            =  +1.22      211  |   +1.84  282 |   -0.62 2241 |   +1.14 1339 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Kaylah Thornton           =  +1.21      162  |   +0.40 1117 |   +0.81  697 |   -4.80 1788 |  Akron
 802  Shelley Duchemin          =  +1.21      166  |   -0.27 1751 |   +1.49  289 |   +2.16 1250 |  Seattle U
 803  Kylie Ray                 =  +1.21      268  |   +1.45  433 |   -0.25 1837 |   +4.63 1089 |  San Diego
 804  Khyala Ngodu              =  +1.20      164  |   -0.24 1723 |   +1.44  303 |   +6.77  948 |  West Virginia
 805  Kobe Johnson              =  +1.20       70  |   +0.97  678 |   +0.23 1290 |  +18.79  423 |  UTEP
 806  Emilija Dakic             =  +1.20       93  |   +0.70  862 |   +0.50  989 |  +16.65  482 |  Iowa St.
 807  Tristen Taylor            =  +1.20      172  |   +0.55  967 |   +0.65  845 |  +10.05  755 |  Temple
 808  Evelyn Shane              =  +1.20      148  |   +1.08  617 |   +0.12 1418 |   +7.99  872 |  Saint Louis
 809  Kameryn Dorsey            =  +1.20      191  |   +0.27 1228 |   +0.92  625 |   +4.24 1115 |  Binghamton
 810  Anna Foley                =  +1.20      109  |   +0.59  946 |   +0.61  883 |   +4.87 1070 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Noa Morro                 =  +1.19      121  |   +0.03 1493 |   +1.16  462 |  +35.20  100 |  LSU
 812  Jocelyn Schiller          =  +1.19      206  |   +0.67  884 |   +0.52  967 |   +1.47 1299 |  North Dakota St.
 813  Jasmyn Cooper-Derba       =  +1.19      272  |   +1.91  258 |   -0.73 2336 |   +3.98 1135 |  Northwestern
 814  Maia Jones                =  +1.19      195  |   +2.46  141 |   -1.27 2727 |   +7.11  925 |  Santa Clara
 815  Emmy Ersdala              =  +1.19       68  |   +0.38 1132 |   +0.80  705 |  +12.83  630 |  UC Davis
 816  Esther Rodellar           =  +1.19      108  |   +0.39 1124 |   +0.79  715 |   +4.70 1084 |  Sam Houston
 817  Rebecca Osei-Owusu        =  +1.18      201  |   +1.49  416 |   -0.30 1897 |  -11.82 2240 |  FDU
 818  Praise Egharevba          =  +1.18      107  |   +0.61  931 |   +0.58  911 |   +8.55  830 |  UTSA
 819  Ava Leroux                =  +1.18      177  |   +0.96  683 |   +0.22 1307 |   +5.68 1019 |  Robert Morris
 820  Chelby Jordan             =  +1.18      264  |   +1.78  306 |   -0.60 2222 |   -7.59 1968 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Caitlin Kramer            =  +1.18      211  |   +0.74  841 |   +0.44 1052 |   +9.75  770 |  Colorado St.
 822  Maria Konstantinidou      =  +1.18       73  |   +0.30 1211 |   +0.88  649 |  +11.89  671 |  San Diego St.
 823  Maggie Cavanaugh          =  +1.17      261  |   +0.64  908 |   +0.52  963 |   +6.87  941 |  New Hampshire
 824  Kayla Mount               =  +1.17       88  |   +0.29 1222 |   +0.88  651 |  +12.83  629 |  Western Caro.
 825  Kayla Jones               =  +1.16      184  |   +0.15 1384 |   +1.02  559 |  +13.25  606 |  LMU (CA)
 826  Winner Bartholomew        =  +1.16      154  |   +1.16  575 |   -0.00 1556 |   +6.75  950 |  Georgetown
 827  Dani Carnegie             =  +1.16      204  |   +0.96  686 |   +0.20 1329 |  +15.98  512 |  Iowa
 828  Taija Sta. Maria          =  +1.16      181  |   +0.14 1394 |   +1.02  555 |   +2.47 1233 |  Pepperdine
 829  Cyriah Griffin            =  +1.16      121  |   +0.44 1089 |   +0.72  784 |  +12.37  648 |  VCU
 830  Hayven Smith              =  +1.15      136  |   +1.40  454 |   -0.25 1834 |   +2.08 1253 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Brooke Nichelson          =  +1.15       98  |   +0.19 1334 |   +0.96  594 |  +10.89  722 |  Eastern Ky.
 832  Chloe Mann                =  +1.15      181  |   +0.81  788 |   +0.34 1156 |   +5.91 1007 |  Grand Canyon
 833  Raevin Washington         =  +1.15      181  |   +0.30 1209 |   +0.85  673 |   +9.62  774 |  Duquesne
 834  Darrionna Howard          =  +1.15      127  |   +0.65  901 |   +0.49  995 |   -8.63 2045 |  N.C. A&T
 835  Celeste Harper            =  +1.15      128  |   +0.29 1223 |   +0.86  662 |   +5.26 1051 |  Manhattan
 836  Jorey Buwalda             =  +1.15      131  |   +0.75  837 |   +0.40 1099 |   +3.69 1164 |  Green Bay
 837  Hodaya Kabada             =  +1.15       65  |   +0.45 1077 |   +0.69  804 |   +6.82  944 |  CSUN
 838  Sara Mangan               =  +1.14      152  |   +1.13  587 |   +0.01 1541 |   +5.81 1012 |  Portland
 839  Trinity Moore             =  +1.14      196  |   +0.24 1273 |   +0.91  635 |   +6.52  963 |  James Madison
 840  Caroline Dotsey           =  +1.14      201  |   +0.67  890 |   +0.47 1022 |   -0.12 1443 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kam Herring               =  +1.13       82  |   +0.69  869 |   +0.44 1057 |  +11.93  670 |  Marquette
 842  Ariel Little              =  +1.13      144  |   -0.19 1673 |   +1.32  372 |  +11.40  694 |  Stony Brook
 843  Kamari Sims               =  +1.13      154  |   +0.93  707 |   +0.19 1342 |   +5.68 1018 |  George Washington
 844  Ellie McDermid            =  +1.13      256  |   -0.21 1684 |   +1.33  360 |   -1.78 1570 |  Bradley
 845  Katie Vasecka             =  +1.13      219  |   +1.81  295 |   -0.68 2290 |   +0.95 1362 |  South Dakota St.
 846  Destiny Thomas            =  +1.12      169  |   +1.11  594 |   +0.01 1540 |   +8.74  819 |  Memphis
 847  Kimora Hughes             =  +1.12      127  |   -1.34 2712 |   +2.45   56 |   -3.29 1670 |  Troy
 848  Kiera Pemberton           =  +1.11      196  |   +0.83  771 |   +0.28 1235 |   +6.73  953 |  San Diego
 849  La'Nya Foster             =  +1.11      215  |   +1.88  268 |   -0.77 2373 |   +8.78  817 |  Georgia Tech
 850  Cerina Rolle              =  +1.11      214  |   +1.46  428 |   -0.35 1955 |   -0.37 1457 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Kennedy Harris            =  +1.11      157  |   +0.76  821 |   +0.35 1153 |   +7.23  918 |  West Virginia
 852  Courtney Smith            =  +1.11      102  |   +0.66  893 |   +0.45 1047 |   -4.76 1785 |  Morehead St.
 853  S'Mya Nichols             =  +1.10      228  |   +0.95  689 |   +0.15 1391 |   +5.32 1048 |  Kansas
 854  Inia Jones                =  +1.10      202  |   +1.51  407 |   -0.41 2029 |   +0.18 1421 |  Bradley
 855  Khadee Hession            =  +1.10      161  |   +1.05  625 |   +0.05 1500 |  +18.74  425 |  Tulane
 856  Saniyah King              =  +1.10      158  |   -0.64 2139 |   +1.74  198 |   +6.21  983 |  Seton Hall
 857  Morgan Trigueiro          =  +1.10       85  |   +1.09  609 |   +0.01 1545 |   +8.97  806 |  Southern Utah
 858  Ines Zounia               =  +1.09       97  |   +0.81  786 |   +0.28 1239 |  +10.21  750 |  Grand Canyon
 859  Laura Williams            =  +1.09      123  |   +0.39 1122 |   +0.70  801 |  +20.13  382 |  Southern California
 860  Belle Ratliff             =  +1.09      148  |   +0.63  916 |   +0.45 1037 |   +3.42 1183 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jess Ross                 =  +1.08      183  |   +0.68  880 |   +0.40 1092 |   -1.64 1556 |  Massachusetts
 862  Bergan Kinnebrew          =  +1.08      168  |   +0.42 1102 |   +0.66  829 |   +1.24 1330 |  UNLV
 863  Jenna Lawrence            =  +1.08       82  |   +0.90  732 |   +0.19 1354 |  +22.40  324 |  Clemson
 864  Sophia Gregory            =  +1.08      126  |   -0.14 1615 |   +1.22  434 |   +0.22 1417 |  Liberty
 865  Kierra Merchant           =  +1.08      149  |   +0.55  969 |   +0.54  950 |   +5.22 1053 |  UTSA
 866  Ella Ryan                 =  +1.08      109  |   -0.01 1517 |   +1.09  516 |  +24.18  287 |  Arizona St.
 867  Ava Sawi                  =  +1.08      132  |   +0.19 1328 |   +0.89  645 |  +10.11  753 |  Furman
 868  Taliah Lee                =  +1.08      124  |   +1.30  503 |   -0.22 1804 |   -1.31 1535 |  Lipscomb
 869  Kristina Ouimette         =  +1.07      168  |   +1.17  572 |   -0.10 1671 |   +1.63 1283 |  Green Bay
 870  Awa Fane                  =  +1.07       68  |   +0.75  835 |   +0.32 1181 |  +18.38  438 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Amaia Jackson             =  +1.07       81  |   +1.22  541 |   -0.14 1724 |  +25.28  264 |  Clemson
 872  Júlia Garcia Roig         =  +1.07      219  |   +0.13 1397 |   +0.94  613 |   +1.41 1309 |  Drexel
 873  Regan Williams            =  +1.07      143  |   +0.72  851 |   +0.35 1147 |   +8.16  858 |  Kansas
 874  Tamya Smith               =  +1.07      149  |   +1.50  413 |   -0.43 2049 |   +7.24  917 |  Memphis
 875  Ashlinn James             =  +1.07      125  |   +1.08  615 |   -0.01 1571 |  +20.43  375 |  Indiana
 876  J'Adore Young             =  +1.07      224  |   +1.21  548 |   -0.14 1714 |   +1.68 1280 |  Providence
 877  Laylah Reese              =  +1.07      159  |   +0.05 1483 |   +1.02  558 |   +0.68 1380 |  Central Ark.
 878  Anna Shreeve              =  +1.06      120  |   -0.57 2063 |   +1.63  236 |   +2.35 1240 |  Utah Valley
 879  Evie Bruce                =  +1.06       86  |   +0.31 1192 |   +0.75  755 |  +11.94  669 |  Chattanooga
 880  Amanda Muse               =  +1.06       83  |   +0.42 1103 |   +0.64  850 |  +20.71  368 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Alexis Cortez             =  +1.06      200  |   +0.48 1039 |   +0.58  912 |   +6.19  985 |  Air Force
 882  Gerda Raulusaityte        =  +1.06      176  |   +0.32 1179 |   +0.74  768 |   +0.13 1422 |  Arizona
 883  Leah Brooks               =  +1.05      117  |   -0.10 1588 |   +1.15  472 |  +25.89  243 |  Alabama
 884  Skye Owen                 =  +1.05       82  |   +0.26 1244 |   +0.79  718 |  +12.46  646 |  Florida
 885  Jazzy Gipson              =  +1.05       79  |   +1.32  492 |   -0.27 1860 |   +1.92 1265 |  Fla. Atlantic
 886  Tahys Da Silva            =  +1.05      196  |   -0.26 1741 |   +1.31  378 |  +11.21  704 |  Texas Tech
 887  Natalia Martinez          =  +1.05      290  |   -0.07 1564 |   +1.11  503 |   +3.60 1172 |  San Diego St.
 888  Aiyanna Perkins           =  +1.04      211  |   -0.15 1625 |   +1.19  449 |   -0.74 1491 |  Massachusetts
 889  Layla Hays                =  +1.04       81  |   +0.16 1352 |   +0.88  652 |  +21.90  338 |  Iowa
 890  Emma Leon                 =  +1.04       68  |   +1.34  477 |   -0.30 1896 |   +5.86 1010 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ines Noguero              =  +1.04      180  |   +0.45 1078 |   +0.59  897 |   +4.10 1124 |  Georgia Tech
 892  Chaney Spencer            =  +1.04      152  |   +0.33 1169 |   +0.72  789 |  +18.56  432 |  Texas A&M
 893  Adja Kane                 =  +1.04      240  |   +1.35  473 |   -0.31 1915 |  +12.93  623 |  SMU
 894  Brooke Carlson            =  +1.04      131  |   +0.82  782 |   +0.22 1311 |  +21.46  346 |  Washington
 895  Grace Kingery             =  +1.04      262  |   +0.29 1221 |   +0.75  758 |   -6.04 1864 |  Ball St.
 896  Piper Engelby             =  +1.03      212  |   +0.02 1499 |   +1.01  565 |   +6.64  959 |  NJIT
 897  Gabby Casey               =  +1.03      207  |   +1.02  645 |   +0.02 1537 |   -1.99 1586 |  Saint Joseph's
 898  Jyah LoVett               =  +1.03      218  |   +0.25 1253 |   +0.78  732 |   +2.02 1257 |  Toledo
 899  Layla Davis               =  +1.03       91  |   +0.71  856 |   +0.32 1190 |   -5.42 1827 |  Northern Ariz.
 900  Hadley Thul               =  +1.03      200  |   +1.67  341 |   -0.64 2262 |   +0.23 1416 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Karma Wynn                =  +1.03      100  |   +0.66  895 |   +0.36 1134 |   -0.11 1441 |  Northwestern St.
 902  Stella Szabo              =  +1.03      151  |   +1.44  438 |   -0.41 2032 |   -6.18 1872 |  Pacific
 903  Tessa Grady               =  +1.03      168  |   +1.60  371 |   -0.57 2199 |   -0.26 1453 |  Coastal Carolina
 904  Kyra Anderson             =  +1.02      121  |   +0.80  802 |   +0.23 1296 |  +19.87  389 |  Texas St.
 905  Ella Bobe                 =  +1.02      113  |   +0.64  905 |   +0.38 1126 |   -1.75 1564 |  Southern Ind.
 906  Jalayah Ingram            =  +1.02      121  |   +0.81  789 |   +0.21 1321 |  +14.90  544 |  Texas Tech
 907  Grace Slaughter           =  +1.02      296  |   +1.42  445 |   -0.40 2020 |  +10.71  732 |  Missouri
 908  Rylee Bess                =  +1.01      201  |   -0.67 2167 |   +1.68  220 |   +8.67  824 |  High Point
 909  Evyn Carrier              =  +1.01      134  |   +1.26  522 |   -0.24 1829 |  +11.11  709 |  UIC
 910  Jasleen Green             =  +1.01      197  |   +1.71  326 |   -0.70 2310 |   +0.57 1389 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Lainey Spear              =  +1.01      122  |   +0.78  813 |   +0.22 1308 |   +7.28  913 |  Portland
 912  Jadyn Atchison            =  +1.01      134  |   +1.00  663 |   +0.01 1548 |   +6.23  982 |  App State
 913  Anne Bair                 =  +1.01      163  |   +1.29  509 |   -0.28 1868 |   +3.90 1146 |  George Washington
 914  Ivona Djikanovic          =  +1.01      169  |   +1.06  622 |   -0.06 1627 |   +5.44 1040 |  St. Bonaventure
 915  Marley Washenitz          =  +1.00      151  |   +0.81  784 |   +0.19 1352 |   +2.00 1260 |  UNLV
 916  Tahira Muhammad           =  +1.00       69  |   +0.84  762 |   +0.16 1383 |  +13.91  584 |  Dartmouth
 917  Adriana Robles            =  +1.00      184  |   +0.90  731 |   +0.10 1440 |   +4.54 1101 |  UTSA
 918  Kendall Carruthers        =  +1.00      195  |   -0.22 1694 |   +1.21  437 |   +1.59 1286 |  Toledo
 919  Candace Kpetikou          =  +0.99      231  |   +1.06  623 |   -0.07 1650 |   +9.58  777 |  UCF
 920  Athena Tomlinson          =  +0.98      321  |   +0.41 1108 |   +0.58  913 |   +4.72 1082 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Amiya Moses               =  +0.98      147  |   +0.13 1404 |   +0.85  668 |   -1.49 1549 |  La Salle
 922  Sina Höllerl              =  +0.98      111  |   +0.70  865 |   +0.28 1240 |  +29.78  176 |  Oklahoma
 923  Jayda McNabb              =  +0.98      240  |   -0.41 1887 |   +1.38  330 |   +5.65 1023 |  Air Force
 924  Rhian Stokes              =  +0.98      103  |   -0.24 1728 |   +1.22  433 |   +1.04 1351 |  Saint Joseph's
 925  Nataliyah Gray            =  +0.97      129  |   +0.27 1235 |   +0.70  796 |  +18.29  440 |  Tulane
 926  Jessica Petrie            =  +0.97      141  |   +0.39 1129 |   +0.58  906 |  +16.28  500 |  Indiana
 927  Lauren Johnson            =  +0.97      146  |   -0.39 1867 |   +1.36  341 |   -1.08 1518 |  Utah Valley
 928  Keslyn Secrist            =  +0.96      226  |   +1.55  392 |   -0.58 2212 |   +7.25  915 |  Murray St.
 929  Kaylinn Bethea            =  +0.96      129  |   +1.33  489 |   -0.37 1978 |   -0.60 1479 |  Saint Joseph's
 930  Angelica Velez            =  +0.96      120  |   +0.73  843 |   +0.22 1310 |  +14.31  569 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Izzie Harms               =  +0.95       78  |   +0.22 1296 |   +0.73  773 |  +12.08  662 |  Boise St.
 932  Angela Williams           =  +0.95      136  |   +0.66  898 |   +0.29 1225 |   +8.66  825 |  UMBC
 933  Jayden McBride            =  +0.95       71  |   +0.79  810 |   +0.16 1380 |  +13.50  593 |  App State
 934  Amaya Williams            =  +0.95      111  |   +0.33 1164 |   +0.62  877 |  +22.23  327 |  Arizona St.
 935  Jordana Codio             =  +0.95      185  |   +0.09 1444 |   +0.86  665 |  +14.10  578 |  Georgia
 936  Dymonique Maxie           =  +0.95      105  |   +0.55  971 |   +0.40 1096 |   +3.10 1200 |  UC San Diego
 937  Kendall Perry             =  +0.95      119  |   -0.03 1541 |   +0.98  582 |  +12.16  658 |  Georgetown
 938  Kendall Hendrix           =  +0.95      160  |   +0.17 1350 |   +0.78  730 |   +1.15 1338 |  Loyola Chicago
 939  Addison Carr              =  +0.94       97  |   +0.29 1213 |   +0.65  846 |  +20.53  372 |  Texas St.
 940  Kaliyah Sain              =  +0.94      213  |   +1.44  441 |   -0.50 2133 |   -1.34 1538 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Hilary Behrens            =  +0.94       88  |   +1.47  421 |   -0.53 2166 |   +4.51 1104 |  South Dakota St.
 942  J'Niya Weaver             =  +0.94      124  |   +1.31  497 |   -0.37 1981 |   -0.01 1439 |  Jacksonville
 943  Celena Grant              =  +0.94      135  |   +0.89  734 |   +0.04 1505 |   -1.93 1581 |  Canisius
 944  Kyndall Hunter            =  +0.94      272  |   +0.87  742 |   +0.07 1475 |   +8.83  816 |  Purdue
 945  Magdalena Winter          =  +0.94      166  |   -0.32 1802 |   +1.25  409 |   +9.58  776 |  UIC
 946  Erin Condron              =  +0.94      140  |   +0.07 1464 |   +0.86  663 |   -1.10 1519 |  UC San Diego
 947  Maliyah Meeks             =  +0.93      116  |   +0.38 1133 |   +0.55  939 |   -3.29 1668 |  Troy
 948  Natalie Fox               =  +0.93      160  |   -0.40 1870 |   +1.33  367 |   +3.42 1182 |  William & Mary
 949  Mauriana Hashemian-Orr    =  +0.93       77  |   +0.61  926 |   +0.32 1196 |  +13.64  590 |  UC Santa Barbara
 950  Quanirah Montague         =  +0.93      147  |   +0.59  945 |   +0.34 1155 |   +8.69  822 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Dania McClain             =  +0.93       66  |   +0.71  859 |   +0.22 1312 |   +2.57 1229 |  Kent St.
 952  Delainey Miller           =  +0.93      173  |   +0.64  909 |   +0.29 1226 |   +5.80 1014 |  Santa Clara
 953  Manuella Alves            =  +0.93       69  |   +0.82  779 |   +0.11 1436 |  +30.60  162 |  Illinois
 954  Lauryn Madsen             =  +0.93      144  |   +0.29 1220 |   +0.64  856 |   +3.49 1177 |  UC Irvine
 955  Mia Kalich                =  +0.93      152  |   +0.65  900 |   +0.27 1249 |   +4.79 1076 |  Youngstown St.
 956  Khloe Ford                =  +0.93      215  |   +1.33  486 |   -0.41 2027 |  +10.24  749 |  Missouri
 957  Courtenay Lee             =  +0.93       73  |   +0.29 1214 |   +0.63  859 |   -8.31 2025 |  Southeast Mo. St.
 958  Carryn Easley             =  +0.92       68  |   +0.31 1184 |   +0.61  884 |  +14.61  554 |  Fordham
 959  Molly Rullo               =  +0.92      225  |   +0.54  974 |   +0.38 1120 |   +0.33 1409 |  Drexel
 960  Mary Hollensteiner        =  +0.92      164  |   +0.23 1274 |   +0.68  812 |   +8.70  821 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Ayse Melek Demirer        =  +0.91       66  |   -0.43 1910 |   +1.34  359 |  +28.36  194 |  Louisville
 962  Taylor Henderson          =  +0.91      260  |   +1.63  354 |   -0.73 2340 |   +7.53  902 |  Purdue
 963  Key Roseby                =  +0.91      257  |   +1.01  653 |   -0.10 1684 |   +8.90  809 |  UCF
 964  Mariyah Noel              =  +0.91      109  |   -0.27 1744 |   +1.17  460 |   +3.35 1188 |  Kansas
 965  Sydney Bass               =  +0.91      115  |   +0.86  746 |   +0.04 1507 |   +5.85 1011 |  Loyola Maryland
 966  Dyani Ananiev             =  +0.91      126  |   +0.12 1412 |   +0.78  724 |   +4.74 1080 |  Portland
 967  Aspen Caldwell            =  +0.90      246  |   -0.03 1535 |   +0.93  617 |   +2.94 1211 |  Idaho St.
 968  Blair Baugus              =  +0.90      250  |   -0.59 2083 |   +1.49  285 |   -1.63 1553 |  Middle Tenn.
 969  Desrae Kyles              =  +0.90      105  |   +0.49 1033 |   +0.41 1085 |  +13.29  604 |  Ole Miss
 970  Kate Wernli               =  +0.90      134  |   +0.97  675 |   -0.07 1646 |   +0.97 1359 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Ella Trinkaus             =  +0.90      119  |   +0.21 1312 |   +0.69  807 |   +6.15  989 |  St. Bonaventure
 972  Kylie Buckley             =  +0.90      108  |   +0.67  887 |   +0.22 1305 |   +7.69  894 |  St. Bonaventure
 973  Lara Alonso               =  +0.89      158  |   +0.19 1332 |   +0.70  800 |   +3.60 1171 |  Oregon St.
 974  Jayci Rath                =  +0.88       98  |   -0.57 2062 |   +1.46  301 |  +10.79  728 |  St. Thomas (MN)
 975  Emmah McAmis              =  +0.88      177  |   +1.46  431 |   -0.57 2201 |   +8.68  823 |  ETSU
 976  Jordin Richardson         =  +0.88      107  |   -0.45 1939 |   +1.33  365 |   -1.20 1528 |  Radford
 977  Alyssa Berry              =  +0.88      111  |   +0.76  826 |   +0.12 1414 |   +4.03 1131 |  Purdue Fort Wayne
 978  Makena Christian          =  +0.88       79  |   +0.25 1251 |   +0.63  871 |  +21.67  345 |  Minnesota
 979  Harissoum Coulibaly       =  +0.88      131  |   +1.19  554 |   -0.31 1918 |  +16.15  507 |  Tennessee
 980  Ava Zediker               =  +0.88      191  |   -0.03 1536 |   +0.91  633 |   +4.08 1128 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Mackenzie Pettinelli      =  +0.88      139  |   +0.69  876 |   +0.19 1345 |   +6.76  949 |  St. Bonaventure
 982  Alexis Eberz              =  +0.88      162  |   +1.44  442 |   -0.56 2188 |   +3.20 1195 |  Villanova
 983  Lilli Onnela              =  +0.87      149  |   +0.15 1378 |   +0.72  781 |   +2.41 1236 |  Davidson
 984  Chloe Spreen              =  +0.87       89  |   +0.08 1462 |   +0.79  713 |  +15.11  542 |  Illinois St.
 985  Ramiah Augurson           =  +0.87      152  |   -0.16 1636 |   +1.03  550 |  +11.14  707 |  Southern Miss.
 986  Heloisa Carrera           =  +0.87      170  |   +0.13 1402 |   +0.74  761 |  +19.68  396 |  Arizona St.
 987  Jazzy Wilkerson           =  +0.87      148  |   -0.88 2388 |   +1.75  193 |   +3.74 1161 |  Idaho St.
 988  Addisen Mastriano         =  +0.87       78  |   +0.54  976 |   +0.33 1177 |   -1.42 1543 |  Detroit Mercy
 989  Claire Sheppard           =  +0.87      143  |   +0.44 1086 |   +0.43 1066 |   +1.43 1305 |  South Dakota St.
 990  Arianna Jackson           =  +0.87      235  |   +0.64  906 |   +0.22 1309 |  +12.26  653 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Arianna Roberson          =  +0.87      115  |   +0.58  949 |   +0.28 1236 |  +17.48  461 |  Duke
 992  Macy Spencer              =  +0.86      211  |   +0.30 1199 |   +0.56  927 |   +6.90  938 |  VCU
 993  Dally Moreno              =  +0.86       89  |   +0.80  796 |   +0.06 1482 |   +4.59 1093 |  Howard
 994  Jordan Barnes             =  +0.86       68  |   +0.59  944 |   +0.27 1254 |   +4.80 1075 |  Rider
 995  Elisa Mevius              =  +0.86      231  |   +0.82  780 |   +0.04 1511 |   +0.67 1381 |  Green Bay
 996  Alannah Nerocker          =  +0.86      139  |   -1.03 2498 |   +1.89  154 |   -0.46 1468 |  Bethune-Cookman
 997  Jelena Savic              =  +0.85      147  |   -0.16 1635 |   +1.01  568 |  +10.48  743 |  Sacramento St.
 998  Madison Naro              =  +0.85      182  |   +0.11 1422 |   +0.74  770 |   +6.10  994 |  UC Santa Barbara
 999  Sinai Douglas             =  +0.85      228  |   +1.31  495 |   -0.46 2091 |   -1.64 1555 |  FGCU
1000  Gabbie Grooms             =  +0.85      173  |   +0.58  948 |   +0.26 1264 |   +6.26  980 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Olivia Leung              =  +0.85      252  |   +1.09  604 |   -0.25 1831 |   +1.08 1349 |  Dayton
1002  Elisha Dykstra            =  +0.84       70  |   +0.03 1497 |   +0.82  695 |   -0.20 1451 |  Lindenwood
1003  Indiah Hutchinson         =  +0.84       81  |   +0.68  881 |   +0.16 1372 |   +1.57 1288 |  Howard
1004  Sharnecce Currie-Jelks    =  +0.84      234  |   +1.21  542 |   -0.38 1985 |   +6.35  975 |  Murray St.
1005  Paulina Hernandez         =  +0.83      130  |   +0.20 1317 |   +0.63  860 |   +3.39 1186 |  Youngstown St.
1006  Khia Miller               =  +0.83      252  |   +0.50 1018 |   +0.33 1174 |   +5.14 1056 |  Georgetown
1007  Casey Harter              =  +0.83      285  |   +1.50  414 |   -0.67 2276 |   +2.24 1247 |  Northwestern
1008  Brooke Wilson             =  +0.83      186  |   -0.45 1937 |   +1.28  393 |   +4.59 1094 |  Army West Point
1009  Emma Schoen               =  +0.83       88  |   +1.08  612 |   -0.26 1841 |  +11.27  701 |  Richmond
1010  Sanaa Tripp               =  +0.83       99  |   +0.50 1015 |   +0.32 1184 |  +16.48  488 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Viki Matulevicius         =  +0.83      126  |   +0.42 1100 |   +0.41 1087 |   -0.60 1482 |  Towson
1012  Luisa Vydrova             =  +0.83      163  |   -0.24 1718 |   +1.06  531 |   +6.26  979 |  Yale
1013  Amiyah Reynolds           =  +0.83      117  |   +0.62  925 |   +0.21 1325 |   +0.98 1356 |  UT Arlington
1014  Sintija Aukštikalnytė     =  +0.83      133  |   +1.04  633 |   -0.21 1783 |  +12.27  652 |  Virginia
1015  Loghan Johnson            =  +0.83      115  |   +0.50 1024 |   +0.33 1173 |  +13.20  611 |  UNCW
1016  Summer Yancy              =  +0.83      240  |   +0.47 1057 |   +0.36 1145 |   +4.05 1129 |  George Mason
1017  Claire Fraser             =  +0.82      252  |   +1.24  533 |   -0.42 2042 |   +1.77 1274 |  Seattle U
1018  Elisabeth Aegisdottir     =  +0.82      113  |   +0.32 1178 |   +0.50  991 |   -0.71 1488 |  Liberty
1019  Erica Moon                =  +0.81      261  |   +0.49 1029 |   +0.32 1191 |   +3.92 1141 |  Georgia Tech
1020  Alexandra Cummins         =  +0.81      134  |   +0.75  831 |   +0.06 1483 |   +1.52 1295 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Maddy Potts               =  +0.81      104  |   -0.21 1693 |   +1.03  552 |   -4.10 1736 |  Saint Joseph's
1022  Stella Lockhart           =  +0.81      112  |   +0.55  966 |   +0.26 1266 |   +7.57  901 |  Georgetown
1023  Meredith Tippner          =  +0.81      284  |   -0.15 1622 |   +0.96  601 |   +8.48  832 |  High Point
1024  Kya Hurt                  =  +0.81       77  |   +1.55  391 |   -0.74 2357 |  +13.12  618 |  UCF
1025  Aubree Hupp               =  +0.81      158  |   -0.07 1573 |   +0.88  650 |   -1.27 1532 |  Canisius
1026  Amirah Anderson           =  +0.80      224  |   +1.75  312 |   -0.95 2525 |  +19.64  397 |  Alabama
1027  Mekhia Chase              =  +0.80      146  |   +1.12  589 |   -0.32 1924 |   +7.65  896 |  Fresno St.
1028  Gracyn Lovette            =  +0.80      232  |   +0.64  911 |   +0.16 1379 |   +0.94 1364 |  Lehigh
1029  Rose Simpson              =  +0.80      148  |   +0.51 1007 |   +0.29 1229 |   +4.59 1092 |  UNC Greensboro
1030  Emilia Coleman            =  +0.80      146  |   +0.15 1379 |   +0.65  844 |   -2.33 1606 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Liv Collins               =  +0.80       70  |   +0.75  832 |   +0.04 1504 |   +0.03 1430 |  Portland St.
1032  Cortney Howell            =  +0.80       87  |   +0.15 1381 |   +0.65  843 |   +4.61 1090 |  Manhattan
1033  Reganne Reardon           =  +0.80      173  |   +0.70  864 |   +0.10 1447 |   +3.94 1139 |  Army West Point
1034  Carletta Bennett          =  +0.79      233  |   +0.13 1398 |   +0.66  832 |   +1.79 1272 |  Binghamton
1035  Miriley Simon             =  +0.79      159  |   +0.84  763 |   -0.05 1620 |   +1.21 1332 |  North Dakota St.
1036  Ashleigh Battle           =  +0.79      146  |   -0.53 2016 |   +1.32  374 |   -8.45 2037 |  Charleston So.
1037  Nasi Simmons              =  +0.78      112  |   -0.19 1675 |   +0.97  588 |   +1.53 1294 |  Columbia
1038  Jaidyn Gunter             =  +0.78      103  |   +0.10 1429 |   +0.67  817 |   +5.31 1050 |  Cincinnati
1039  Joi Williams              =  +0.78      193  |   +1.10  600 |   -0.32 1926 |   +4.18 1119 |  App State
1040  Michelle Ugwah            =  +0.78      114  |   -0.87 2376 |   +1.65  233 |   +8.08  863 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Eleecia Carter            =  +0.78      121  |   +0.48 1046 |   +0.29 1220 |   +7.50  905 |  UAB
1042  Ella Johnson              =  +0.78       99  |   -0.55 2040 |   +1.33  368 |   -3.76 1709 |  Montana St.
1043  Quinn Vice                =  +0.78      179  |   +0.58  954 |   +0.20 1333 |   +0.84 1370 |  Drake
1044  Gabriela Escorial Ferrero =  +0.77      116  |   +0.23 1282 |   +0.54  943 |   +5.59 1031 |  Seattle U
1045  Isabella Casey            =  +0.77      196  |   +1.47  422 |   -0.69 2300 |   +4.08 1127 |  Bucknell
1046  T'yana Todd               =  +0.77      175  |   +0.58  953 |   +0.20 1340 |   +4.37 1109 |  Grand Canyon
1047  Anjanae Richardson        =  +0.77      213  |   +1.34  478 |   -0.57 2200 |   +6.04  998 |  Memphis
1048  Sophia Mindermann         =  +0.77      174  |   -0.14 1614 |   +0.91  632 |   -6.64 1908 |  Pacific
1049  Brenna Burk               =  +0.77      157  |   +0.49 1030 |   +0.28 1242 |   -4.91 1797 |  Little Rock
1050  Amber Bullard             =  +0.76      153  |   +0.46 1066 |   +0.30 1216 |   +1.42 1306 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Caliyah DeVillasee        =  +0.76      229  |   +0.69  870 |   +0.07 1478 |   +1.17 1336 |  Cincinnati
1052  Dominique Nesland         =  +0.75      147  |   +1.18  566 |   -0.43 2047 |   -6.26 1878 |  Montana
1053  Jailynn Brill             =  +0.75      147  |   +0.22 1297 |   +0.53  954 |   -2.93 1645 |  East Texas A&M
1054  Tina Njike                =  +0.75      207  |   -0.05 1553 |   +0.80  709 |   +5.67 1020 |  Penn
1055  Destiny Bynum-Johnson     =  +0.74      182  |   +0.10 1431 |   +0.64  851 |   -3.44 1678 |  Howard
1056  Veronaye Charlton         =  +0.74       96  |   +0.18 1344 |   +0.56  923 |   +9.23  790 |  Austin Peay
1057  Haeli Tart                =  +0.74       76  |   +0.12 1407 |   +0.62  875 |   +8.00  871 |  Southern Ill.
1058  Grace Koepke              =  +0.74      114  |   -0.19 1669 |   +0.93  622 |   -2.99 1653 |  American
1059  Kaleigh Thompson          =  +0.74      155  |   +0.94  704 |   -0.20 1770 |  +11.37  696 |  Louisiana Tech
1060  Jovi Lefotu               =  +0.74      207  |   -0.67 2164 |   +1.41  318 |   -3.48 1683 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Mikayla Werner            =  +0.74      132  |   -0.53 2010 |   +1.26  402 |   +8.57  827 |  St. Thomas (MN)
1062  Tessa Liggio              =  +0.74      236  |   +1.22  538 |   -0.48 2113 |   +3.02 1204 |  Bucknell
1063  Nastja Claessens          =  +0.74      265  |   -0.52 2006 |   +1.26  404 |   +9.13  800 |  Kansas St.
1064  Ally Hollifield           =  +0.74      155  |   -0.28 1753 |   +1.01  567 |   +9.62  775 |  Western Caro.
1065  Reagan Bender             =  +0.73       90  |   +0.08 1459 |   +0.66  837 |  +23.71  294 |  Louisville
1066  Lily Graves               =  +0.73       96  |   -0.07 1572 |   +0.80  704 |   -0.42 1462 |  Southern Ind.
1067  Emilie Brzoňová           =  +0.73       72  |   +0.25 1259 |   +0.48 1012 |   +7.93  877 |  Virginia
1068  Ava Uhrich                =  +0.73      181  |   +1.15  578 |   -0.42 2035 |   +1.55 1291 |  Southern Utah
1069  Camila De Pool            =  +0.73       70  |   -0.23 1707 |   +0.96  603 |   +2.37 1238 |  Col. of Charleston
1070  Elizabeth Johnson         =  +0.73       75  |   +0.55  964 |   +0.17 1366 |   -3.58 1688 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Saniya Jones              =  +0.72       70  |   +0.53  986 |   +0.19 1343 |   +2.80 1221 |  Howard
1072  Ava Gugliuzza             =  +0.72      179  |   +0.35 1152 |   +0.37 1129 |   +2.14 1251 |  SIUE
1073  Olivia O'Meally           =  +0.72       84  |   -0.26 1742 |   +0.98  580 |   +8.89  811 |  NJIT
1074  Lia Anderson              =  +0.72      121  |   +0.22 1289 |   +0.50  986 |   +3.97 1136 |  Ga. Southern
1075  KaMyra Barber             =  +0.72      131  |   +0.49 1032 |   +0.23 1298 |  +10.96  718 |  North Texas
1076  Marisa Frost              =  +0.72      214  |   +1.59  379 |   -0.87 2459 |   -0.48 1471 |  North Dakota St.
1077  Jaecy Eggers              =  +0.72      172  |   +1.46  429 |   -0.74 2354 |   -0.92 1504 |  Eastern Wash.
1078  Aniyah Ruddock            =  +0.71      112  |   +0.29 1219 |   +0.42 1067 |   +6.17  987 |  Arkansas St.
1079  Mimi Thiero               =  +0.71       67  |   +0.30 1203 |   +0.41 1086 |  +21.87  341 |  Maryland
1080  Avery Sussex              =  +0.71      234  |   +0.53  982 |   +0.18 1363 |   +2.01 1258 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Evelyn McKnight           =  +0.71      152  |   +1.09  607 |   -0.38 1995 |   +3.71 1163 |  Youngstown St.
1082  Nia Scott                 =  +0.71      174  |   -0.15 1629 |   +0.86  667 |   +6.66  958 |  Bryant
1083  Ericka Huggins            =  +0.70       86  |   +1.27  514 |   -0.56 2189 |   +1.40 1311 |  Northern Colo.
1084  Erica King                =  +0.70      154  |   +0.24 1263 |   +0.46 1032 |   +3.42 1181 |  Youngstown St.
1085  Angelina Hodgens          =  +0.70       94  |   +0.03 1495 |   +0.67  819 |   -8.40 2030 |  Sacred Heart
1086  Chinenye Odenigbo         =  +0.70      151  |   +0.16 1353 |   +0.54  948 |   -0.18 1447 |  Massachusetts
1087  Eva Levingston            =  +0.69       94  |   +0.30 1207 |   +0.39 1106 |   +3.40 1184 |  Robert Morris
1088  Savanna Creal             =  +0.69      179  |   +0.53  985 |   +0.16 1376 |   +2.93 1212 |  Vermont
1089  Sara Schmerbach           =  +0.69       94  |   +0.61  929 |   +0.08 1458 |   +3.78 1160 |  Santa Clara
1090  Filippa Tilliander        =  +0.69       73  |   -0.98 2459 |   +1.67  222 |  +10.68  734 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ilse de Vries             =  +0.69      147  |   +0.37 1140 |   +0.32 1195 |   -0.14 1444 |  Stanford
1092  Yakiya Milton             =  +0.69       70  |   +0.05 1485 |   +0.64  853 |  +17.52  460 |  Clemson
1093  Camryn Runner             =  +0.69      212  |   +0.70  861 |   -0.02 1581 |   +7.87  879 |  Colorado St.
1094  Soma Okolo                =  +0.68       76  |   +0.21 1309 |   +0.47 1021 |  +26.03  241 |  Miami (FL)
1095  Asha Nightingale          =  +0.68      109  |   +0.51 1005 |   +0.17 1370 |   +7.96  874 |  Davidson
1096  Heather Baymon            =  +0.68      150  |   +0.92  719 |   -0.24 1826 |   -1.64 1557 |  Northern Colo.
1097  Georgia Simonsen          =  +0.68      156  |   +0.48 1048 |   +0.20 1336 |   -2.01 1587 |  Radford
1098  Yohana Fami               =  +0.68      107  |   -0.28 1765 |   +0.96  597 |  +16.60  485 |  St. John's (NY)
1099  Keiara Gregory            =  +0.68      111  |   -0.57 2067 |   +1.25  414 |   +3.80 1154 |  Bethune-Cookman
1100  Nila Giraud               =  +0.67       72  |   -0.33 1812 |   +1.01  569 |   +3.68 1166 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Lucía Martínez López      =  +0.67      136  |   +0.27 1232 |   +0.40 1097 |  +12.09  661 |  Miami (OH)
1102  Amani Jenkins             =  +0.67       70  |   +0.16 1366 |   +0.51  975 |  +24.55  280 |  Virginia Tech
1103  Olivia Ostoni             =  +0.67      122  |   +0.45 1083 |   +0.22 1304 |   -0.68 1485 |  La Salle
1104  Francesca Baldassarre     =  +0.67       68  |   +0.28 1226 |   +0.39 1107 |  +24.58  277 |  Virginia Tech
1105  Naya Ojukwu               =  +0.66       92  |   +0.53  980 |   +0.13 1406 |  +16.19  505 |  California
1106  Ariadna Termis            =  +0.66      226  |   +0.16 1356 |   +0.50  983 |   +2.96 1209 |  Georgia Tech
1107  Allie Ziebell             =  +0.66       90  |   +0.39 1128 |   +0.27 1251 |   +7.44  908 |  UConn
1108  Jocelyn Land              =  +0.66      123  |   +0.77  815 |   -0.11 1693 |   -5.82 1849 |  Montana
1109  Tessa Towers              =  +0.65      184  |   +0.67  886 |   -0.02 1583 |   -5.35 1822 |  Ball St.
1110  Sienna Dauer              =  +0.65      127  |   -0.17 1653 |   +0.82  688 |  +10.86  723 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Lana McCarthy             =  +0.65      116  |   +0.22 1295 |   +0.43 1061 |   +3.88 1150 |  Fairfield
1112  Kierra Morrow             =  +0.65      150  |   -0.43 1919 |   +1.08  519 |   +1.47 1298 |  Elon
1113  Aliyah Green              =  +0.65       82  |   +0.32 1170 |   +0.32 1192 |   +1.17 1335 |  North Dakota
1114  Jasmyn Lott               =  +0.64      228  |   +0.53  991 |   +0.12 1428 |   -0.96 1509 |  UNLV
1115  London Caldwell           =  +0.64      100  |   +0.97  674 |   -0.33 1933 |   -2.41 1613 |  Delaware
1116  Stella Sakalas            =  +0.64       88  |   +1.31  498 |   -0.67 2278 |  +19.19  411 |  BYU
1117  Alden Yergey              =  +0.64      111  |   +0.60  935 |   +0.04 1509 |   +9.24  789 |  UMBC
1118  Anastasija Veljovic       =  +0.64      175  |   -0.69 2191 |   +1.33  366 |   -1.08 1517 |  Fordham
1119  Camryn O'Neil             =  +0.64      161  |   +0.20 1324 |   +0.44 1054 |   -6.58 1899 |  Jackson St.
1120  Nadia Moore               =  +0.64      220  |   +0.71  854 |   -0.07 1653 |   +6.55  962 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  E'Marriha Johnson         =  +0.64      100  |   +0.97  677 |   -0.33 1936 |  +10.83  727 |  Louisiana Tech
1122  JaNyla Bush               =  +0.63      148  |   -0.62 2113 |   +1.26  407 |   +6.39  972 |  Missouri St.
1123  Lilah Moore               =  +0.63       70  |   +0.23 1278 |   +0.40 1094 |   +1.25 1328 |  Northern Colo.
1124  Crislyn Rose              =  +0.63      271  |   +0.66  899 |   -0.03 1592 |   +0.97 1358 |  Arkansas St.
1125  Zaniyah Williams          =  +0.63       72  |   -0.07 1567 |   +0.70  798 |   +7.86  881 |  Auburn
1126  Isla Juffermans           =  +0.63      168  |   +0.24 1264 |   +0.39 1110 |   -1.83 1575 |  Col. of Charleston
1127  Millie Pearson            =  +0.63       99  |   +0.86  749 |   -0.23 1814 |   -8.84 2057 |  Morehead St.
1128  Fanta Kone                =  +0.63      147  |   -0.29 1774 |   +0.92  627 |   -1.04 1516 |  Sam Houston
1129  Jeriyah Baines            =  +0.63       83  |   +0.71  860 |   -0.08 1659 |   -3.86 1715 |  East Texas A&M
1130  Olivia McGhee             =  +0.62      120  |   -0.31 1791 |   +0.93  618 |  +11.45  693 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Lynn Peters               =  +0.61       69  |   +0.61  928 |   +0.00 1552 |   +2.94 1210 |  Liberty
1132  Savannah White            =  +0.61      180  |   +0.33 1161 |   +0.28 1237 |   -6.45 1889 |  Penn St.
1133  Ally Timm                 =  +0.61      275  |   +1.45  434 |   -0.83 2426 |  +11.47  690 |  DePaul
1134  Jessica Ajayi             =  +0.61      134  |   +0.60  936 |   +0.01 1542 |   +8.03  869 |  San Diego
1135  Francie Morris            =  +0.61      176  |   -0.58 2071 |   +1.19  451 |   -7.65 1971 |  Samford
1136  Macey Fegan               =  +0.61      230  |   +0.46 1071 |   +0.15 1387 |   -6.62 1905 |  Akron
1137  Shay Shippen              =  +0.61      111  |   +0.95  688 |   -0.34 1945 |   -6.13 1868 |  Montana
1138  Salma Khedr               =  +0.61      202  |   -0.48 1959 |   +1.09  515 |   +7.88  878 |  UIC
1139  Karsen Marshall           =  +0.61      137  |   -0.16 1632 |   +0.77  742 |   +8.00  870 |  Indiana St.
1140  CJ Wilson                 =  +0.61      210  |   +0.85  752 |   -0.25 1833 |   -4.76 1784 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Kamie Ellis               =  +0.61       92  |   +0.93  709 |   -0.33 1932 |   +5.57 1032 |  Ohio
1142  Maggie Taylor             =  +0.60       76  |   +0.39 1125 |   +0.21 1323 |   +0.48 1394 |  Drake
1143  Maya Anderson             =  +0.60       75  |   -0.53 2013 |   +1.13  492 |  +16.80  477 |  Ole Miss
1144  Laura Silva               =  +0.60      140  |   -0.62 2105 |   +1.22  435 |   -3.74 1706 |  Winthrop
1145  Jamila Ray                =  +0.60       77  |   +0.32 1174 |   +0.28 1244 |   +0.38 1400 |  Western Ky.
1146  Reagan Wilson             =  +0.60      133  |   +0.51 1004 |   +0.08 1459 |   +2.04 1255 |  Toledo
1147  Haven Joseph              =  +0.60       88  |   -0.54 2029 |   +1.14  481 |   -9.88 2134 |  Oral Roberts
1148  Abby Tuttle               =  +0.59      185  |   +0.81  790 |   -0.21 1789 |   -8.87 2060 |  UNI
1149  Breauna Ware              =  +0.59      208  |   -0.15 1628 |   +0.74  764 |   +9.51  781 |  Wake Forest
1150  Gift Ezekiel              =  +0.59       85  |   -0.16 1631 |   +0.75  760 |  +17.63  457 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Kayl Petersen             =  +0.59      237  |   +0.96  685 |   -0.37 1977 |   +2.37 1239 |  Marquette
1152  Giselle Grant             =  +0.59      120  |   -0.62 2115 |   +1.21  438 |   +0.33 1407 |  Iona
1153  Brooke McLeod             =  +0.59      188  |   +0.26 1240 |   +0.32 1186 |   +0.31 1410 |  Dayton
1154  Maggie Warpus             =  +0.58      120  |   -0.31 1792 |   +0.89  641 |   +3.34 1189 |  Oregon St.
1155  Inieye Oruh               =  +0.58       92  |   -0.14 1613 |   +0.72  787 |   +4.46 1106 |  Seton Hall
1156  Hila Karsh                =  +0.58       98  |   +0.49 1037 |   +0.09 1449 |   +5.62 1028 |  Xavier
1157  Lauren Jacobs             =  +0.58      117  |   +0.43 1096 |   +0.15 1386 |  +15.21  539 |  Ole Miss
1158  Meghan Schultz            =  +0.57      110  |   +0.25 1252 |   +0.32 1194 |   +2.46 1235 |  Green Bay
1159  Sara Caetano              =  +0.57      168  |   +1.00  660 |   -0.43 2056 |   +5.46 1039 |  Bowling Green
1160  A'Maya Holton             =  +0.57      166  |   +0.01 1510 |   +0.56  922 |   -7.85 1988 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Deniya Prawl              =  +0.57      101  |   -0.40 1872 |   +0.96  593 |  +22.49  323 |  Louisville
1162  Ayala Oren                =  +0.57      228  |   +0.65  903 |   -0.09 1661 |   +6.15  988 |  Duquesne
1163  Madison Ruff              =  +0.56      124  |   -0.44 1926 |   +1.00  572 |   -2.72 1629 |  Winthrop
1164  Heidur Karlsdottir        =  +0.56      117  |   +0.77  816 |   -0.20 1779 |   +9.21  793 |  Colorado St.
1165  Jada Kendrick             =  +0.56      157  |   -0.47 1953 |   +1.03  548 |   +0.98 1355 |  Howard
1166  Mia Mancini               =  +0.56      198  |   +0.07 1470 |   +0.50  993 |   +5.87 1008 |  Bryant
1167  Eva Hamlil                =  +0.56      135  |   +0.36 1143 |   +0.20 1339 |   +5.80 1013 |  New Mexico St.
1168  Tiara Bellamy             =  +0.56      144  |   +0.22 1284 |   +0.33 1168 |  +10.36  746 |  UMBC
1169  Destinee Hooks            =  +0.56      226  |   -0.58 2077 |   +1.14  480 |   +9.03  804 |  Texas Tech
1170  Gabby Spink               =  +0.56      144  |   -0.23 1709 |   +0.79  722 |   +4.93 1068 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Karrington Asp            =  +0.55      199  |   +0.32 1171 |   +0.23 1291 |   -0.93 1505 |  North Dakota St.
1172  Jaleesa Molina            =  +0.55      139  |   -0.43 1917 |   +0.99  578 |  +10.57  738 |  Syracuse
1173  Paige Kohler              =  +0.55      171  |   -0.41 1889 |   +0.96  599 |   +2.10 1252 |  Fairfield
1174  Florence Dallow           =  +0.55      109  |   +0.02 1501 |   +0.53  957 |   +6.33  977 |  Portland
1175  Madison Fitzgibbon        =  +0.55      208  |   +1.30  506 |   -0.75 2358 |   -0.77 1496 |  Milwaukee
1176  Asya Lara Barnes          =  +0.54       71  |   +0.13 1401 |   +0.42 1076 |   -7.52 1964 |  Towson
1177  Jordyn DeVaughn           =  +0.54      242  |   -0.03 1542 |   +0.57  915 |   +4.55 1100 |  Air Force
1178  Katie Donovan             =  +0.54      212  |   +0.55  973 |   -0.00 1559 |   +0.85 1369 |  Davidson
1179  Alyssa Ervin              =  +0.54      226  |   +0.52 1001 |   +0.02 1523 |   +4.76 1079 |  Furman
1180  Madison Roman             =  +0.54      234  |   +0.09 1448 |   +0.45 1040 |   +2.89 1216 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Tyonna Bailey             =  +0.54      265  |   +0.45 1081 |   +0.09 1452 |   +4.38 1108 |  Saint Louis
1182  Julia Coleman             =  +0.53      228  |   +1.25  527 |   -0.72 2325 |   +8.17  857 |  UIC
1183  Nylah Wilson              =  +0.53      108  |   +0.27 1236 |   +0.27 1259 |   +5.51 1037 |  West Virginia
1184  Katie Reed                =  +0.53      127  |   +0.31 1186 |   +0.22 1315 |   +9.91  762 |  Murray St.
1185  Taylee Chirrick           =  +0.53      136  |   -0.67 2171 |   +1.20  444 |   -4.82 1790 |  Montana St.
1186  Hanna Medina Kajevic      =  +0.53       93  |   -1.07 2525 |   +1.60  248 |   +6.51  964 |  Cleveland St.
1187  Mya Pauldo                =  +0.53      177  |   -1.02 2488 |   +1.55  264 |  +15.60  523 |  Rutgers
1188  Mia Nicastro              =  +0.53      167  |   +0.15 1385 |   +0.39 1116 |   +1.58 1287 |  Western Ill.
1189  Claudia Acin              =  +0.53       70  |   +1.27  511 |   -0.74 2355 |   +0.00 1436 |  Liberty
1190  Tish Blackwood            =  +0.53       84  |   -0.30 1776 |   +0.83  686 |  +10.17  751 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Hayden Hearst             =  +0.52       71  |   +0.55  972 |   -0.02 1586 |  +19.07  415 |  Texas St.
1192  Jayla Constant            =  +0.52      208  |   +0.39 1126 |   +0.14 1404 |   -1.97 1582 |  UNLV
1193  Lorena Awou               =  +0.52       76  |   +0.45 1079 |   +0.07 1470 |  +28.54  192 |  Baylor
1194  Lydia Ledford             =  +0.52      160  |   -1.33 2703 |   +1.85  168 |   +5.65 1022 |  Chattanooga
1195  McKayla Hosley            =  +0.52      129  |   +0.12 1410 |   +0.40 1102 |   -3.07 1660 |  Longwood
1196  Camryn Collins            =  +0.52      169  |   +0.20 1316 |   +0.31 1199 |   +1.45 1301 |  Northeastern
1197  Krystal Arnason           =  +0.52      190  |   -0.43 1908 |   +0.94  612 |   +2.25 1246 |  Idaho St.
1198  Marisa Chapman            =  +0.52      164  |   -0.44 1928 |   +0.96  598 |   +5.32 1049 |  Yale
1199  De'Naya Rippey            =  +0.52      137  |   +0.82  777 |   -0.31 1901 |   +7.86  882 |  Duquesne
1200  Mary Amoateng             =  +0.51      307  |   +0.72  850 |   -0.21 1785 |   +3.32 1193 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  SaBreya Monsanto          =  +0.51      105  |   -0.84 2344 |   +1.35  349 |   +8.45  833 |  ETSU
1202  Sophie Hawkinson          =  +0.51      178  |   +0.71  858 |   -0.20 1773 |   -1.33 1537 |  North Dakota St.
1203  Grace Nelson              =  +0.51      109  |   -0.07 1569 |   +0.58  908 |  +14.14  577 |  Illinois St.
1204  Chrysta Narcisse          =  +0.51      189  |   -0.46 1948 |   +0.97  589 |   +9.25  787 |  Southern Miss.
1205  Caroline Mullins          =  +0.51      110  |   +1.03  637 |   -0.52 2159 |   -1.45 1545 |  Coastal Carolina
1206  Shadasia Brackens         =  +0.51      182  |   +0.46 1068 |   +0.05 1501 |   -0.55 1473 |  Old Dominion
1207  Shakara McCline           =  +0.50      138  |   -0.24 1721 |   +0.74  769 |   +6.98  932 |  Southern Ill.
1208  Chloe Oliver              =  +0.50      207  |   +0.55  968 |   -0.05 1612 |   +0.47 1395 |  Cleveland St.
1209  Diann Jackson             =  +0.50      126  |   +0.56  957 |   -0.07 1643 |   -3.62 1695 |  Buffalo
1210  Jadeah Marshall           =  +0.50       97  |   +0.00 1516 |   +0.50  992 |   +1.33 1320 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Julia Corsentino          =  +0.50      138  |   +1.61  365 |   -1.11 2633 |   -1.74 1563 |  Marist
1212  Hillary Dawson            =  +0.50      132  |   +0.23 1277 |   +0.26 1263 |   +9.94  760 |  Louisiana Tech
1213  Ava Andrews               =  +0.50      168  |   +1.01  651 |   -0.52 2152 |   -4.53 1767 |  Delaware
1214  Hilary Fuller             =  +0.49      104  |   -0.26 1740 |   +0.75  754 |  +10.51  742 |  Oregon
1215  Monajah Ford              =  +0.49      161  |   -0.74 2244 |   +1.24  425 |   -1.49 1548 |  South Carolina St.
1216  McKenna Murphy            =  +0.49      207  |   +1.14  580 |   -0.65 2267 |   +6.96  933 |  Colorado St.
1217  Samara Morrow             =  +0.49      144  |   +1.52  405 |   -1.02 2582 |  +10.85  725 |  Abilene Christian
1218  Alice Veilleux            =  +0.49      231  |   +0.80  799 |   -0.31 1908 |   -3.99 1729 |  Bradley
1219  Kiara Croskey             =  +0.49      119  |   -0.40 1877 |   +0.89  644 |   +8.26  851 |  Austin Peay
1220  Jelena Bulajic            =  +0.48      276  |   +0.84  761 |   -0.36 1965 |   +7.37  909 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Zuri Ransom               =  +0.48      153  |   -0.87 2372 |   +1.34  353 |   +4.38 1107 |  Western Mich.
1222  Brooke Walker             =  +0.48       92  |   +0.40 1120 |   +0.08 1463 |  +13.23  608 |  Colorado
1223  Morgan Maldonado          =  +0.47      166  |   +0.47 1059 |   +0.00 1550 |   +6.82  943 |  Boise St.
1224  Mary Copple               =  +0.47       83  |   -0.89 2393 |   +1.36  342 |   -1.44 1544 |  Canisius
1225  Madisyn Jordan            =  +0.47       83  |   -0.06 1561 |   +0.53  953 |  +12.94  622 |  Wake Forest
1226  Kimmie Hicks              =  +0.47       94  |   +0.53  984 |   -0.06 1636 |  +11.98  667 |  UNCW
1227  Avery Wagner              =  +0.47      190  |   +0.19 1327 |   +0.27 1250 |   -0.15 1445 |  Purdue Fort Wayne
1228  Feryal Defne Atli         =  +0.47      138  |   +0.76  822 |   -0.30 1889 |   +3.79 1157 |  App State
1229  Atlee Vanesko             =  +0.46       70  |   -0.03 1534 |   +0.49 1007 |  +19.40  403 |  Ohio St.
1230  Imani Lester              =  +0.46      124  |   -0.81 2315 |   +1.27  400 |  +16.34  495 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Stacy Chovino             =  +0.45      188  |   -0.40 1874 |   +0.85  670 |   +4.57 1097 |  New Mexico St.
1232  Talayah Walker            =  +0.45      259  |   +0.67  891 |   -0.22 1793 |   +2.91 1213 |  Georgia Tech
1233  Abigail Casper            =  +0.45      126  |   +0.26 1250 |   +0.19 1344 |   -1.91 1579 |  Holy Cross
1234  Marta Moscarella          =  +0.45       99  |   +0.14 1391 |   +0.31 1208 |   +7.12  924 |  Xavier
1235  Emma Haan                 =  +0.45      248  |   +1.38  461 |   -0.94 2515 |   +1.45 1302 |  Vermont
1236  Alayna Rocco              =  +0.44       99  |   +0.04 1490 |   +0.41 1088 |   +6.66  956 |  Harvard
1237  Luna Ueda                 =  +0.44      211  |   +0.07 1467 |   +0.37 1133 |   +6.07  996 |  Eastern Ky.
1238  Shay Ijiwoye              =  +0.44      341  |   +0.75  836 |   -0.31 1902 |   -2.61 1621 |  Stanford
1239  Vanessa Sepulveda         =  +0.44      119  |   +0.12 1413 |   +0.32 1193 |   -1.01 1513 |  Old Dominion
1240  Lauren Bailey             =  +0.43       64  |   -0.19 1674 |   +0.62  872 |  +14.42  564 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Beautiful Waheed          =  +0.43      152  |   -0.75 2251 |   +1.18  456 |  +11.22  703 |  Arkansas
1242  Destiny Thomas            =  +0.43       96  |   +1.26  521 |   -0.83 2419 |   +7.84  883 |  Murray St.
1243  Angeliki Ziaka            =  +0.43      212  |   -0.17 1649 |   +0.60  893 |   +1.30 1323 |  UC Davis
1244  Aimee Michel              =  +0.43      221  |   -0.09 1585 |   +0.52  969 |   +4.14 1122 |  New Mexico St.
1245  Emmy Stout                =  +0.43      114  |   +0.24 1268 |   +0.19 1349 |   -2.99 1652 |  Liberty
1246  Amit Arieli               =  +0.42      156  |   +0.93  711 |   -0.51 2145 |   -5.88 1852 |  Campbell
1247  Brooklynn Renn            =  +0.42      154  |   +0.85  751 |   -0.43 2059 |   +3.92 1142 |  Kansas
1248  Aurora Almón              =  +0.42       95  |   -0.33 1808 |   +0.74  762 |   +9.90  763 |  Florida
1249  Milana Nenadic            =  +0.42      107  |   +1.09  605 |   -0.67 2285 |   +0.72 1376 |  Seattle U
1250  Kimora Jenkins            =  +0.42       93  |   +0.64  907 |   -0.23 1809 |   -0.65 1483 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Nicole Steiner            =  +0.41      116  |   +0.36 1147 |   +0.06 1489 |   +6.44  965 |  UC Santa Barbara
1252  Greta Ramon               =  +0.41       76  |   -0.17 1655 |   +0.58  903 |   -9.61 2113 |  North Ala.
1253  Emani Bennett             =  +0.41      237  |   +0.96  680 |   -0.55 2181 |   -5.06 1803 |  Kansas City
1254  Grace O'Sullivan          =  +0.41      208  |   +1.24  534 |   -0.83 2420 |   +3.44 1180 |  Princeton
1255  Simone Pelish             =  +0.41      103  |   +0.79  806 |   -0.39 2002 |   +1.96 1261 |  Villanova
1256  Ashley Redd               =  +0.40      162  |   -0.75 2254 |   +1.15  468 |   +1.01 1353 |  Binghamton
1257  Gabby Robinson            =  +0.40       69  |   +0.03 1494 |   +0.37 1131 |   -3.69 1701 |  Cal Poly
1258  Angelina Pelayo           =  +0.40      108  |   -0.11 1597 |   +0.51  976 |   -4.72 1778 |  Wofford
1259  Caitie Gingras            =  +0.40       93  |   +1.14  583 |   -0.74 2353 |   -1.76 1566 |  Eastern Wash.
1260  Julia Karpell             =  +0.40       66  |   +0.30 1208 |   +0.10 1445 |   -0.34 1456 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Oshauna Holland           =  +0.40      200  |   +1.41  448 |   -1.02 2578 |   +8.56  829 |  Wake Forest
1262  Jada Williams             =  +0.39       91  |   +0.90  728 |   -0.51 2146 |   -0.88 1500 |  Milwaukee
1263  Yirsy Quéliz              =  +0.39      181  |   -0.58 2076 |   +0.97  586 |   +0.78 1374 |  Northeastern
1264  Teryn Gardner             =  +0.39      242  |   +2.10  208 |   -1.71 2885 |   +2.31 1244 |  Gonzaga
1265  Audrey Shindelar          =  +0.39      176  |   +0.74  839 |   -0.35 1957 |   -0.91 1503 |  South Dakota St.
1266  Summah Hanson             =  +0.39      117  |   -0.21 1691 |   +0.60  891 |   +4.13 1123 |  UC Irvine
1267  Jim'Miyah Branton         =  +0.39      103  |   -0.75 2249 |   +1.14  487 |   +8.03  868 |  Austin Peay
1268  Opal Bird                 =  +0.39      220  |   -0.09 1584 |   +0.48 1018 |   +8.41  838 |  Wake Forest
1269  Ave Odegard               =  +0.39       71  |   +0.81  791 |   -0.42 2039 |   +1.04 1350 |  Saint Mary's (CA)
1270  Adrianna Gonzalez         =  +0.38      213  |   +0.84  764 |   -0.46 2079 |   -0.93 1506 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Miyah Brown               =  +0.38      230  |   +0.50 1020 |   -0.11 1697 |   +7.60  897 |  UIC
1272  Kyara Champagne           =  +0.38      108  |   +0.80  798 |   -0.42 2036 |  -10.35 2161 |  Chicago St.
1273  Sydney Huber              =  +0.38      190  |   +1.97  236 |   -1.59 2851 |   +6.43  967 |  Murray St.
1274  Grace Galbavy             =  +0.38      163  |   -1.46 2776 |   +1.84  172 |   +9.96  758 |  Wake Forest
1275  Chelsea Bishop            =  +0.38      121  |   +0.69  867 |   -0.32 1919 |   +1.21 1333 |  UT Arlington
1276  Izela Arenas              =  +0.38       73  |   -0.35 1827 |   +0.73  775 |  +16.05  510 |  SMU
1277  Maria Burliga             =  +0.38      152  |   -0.63 2117 |   +1.00  570 |   +8.27  850 |  San Francisco
1278  Caitlin Staley            =  +0.38      103  |   +0.98  670 |   -0.61 2231 |  +25.73  251 |  Alabama
1279  Hannah Kohn               =  +0.38      233  |   +0.45 1084 |   -0.07 1644 |   +4.28 1113 |  South Fla.
1280  Ari Woodard               =  +0.38      162  |   +1.33  485 |   -0.96 2532 |   +3.11 1199 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Xamiya Walton             =  +0.37      124  |   +0.47 1053 |   -0.10 1677 |   +2.89 1214 |  Northwestern
1282  Alyse Aby                 =  +0.37      123  |   +0.41 1112 |   -0.03 1597 |   -1.03 1514 |  Eastern Wash.
1283  Jasia Ross                =  +0.37       67  |   -0.97 2451 |   +1.34  354 |  +10.69  733 |  Austin Peay
1284  Kaitlyn Duhon             =  +0.37      191  |   +0.51 1010 |   -0.14 1717 |   +6.20  984 |  Auburn
1285  Amiyah Buchanan           =  +0.37      118  |   +1.00  665 |   -0.63 2243 |   -4.72 1779 |  Southern Ind.
1286  Jasmynne Gibson           =  +0.37      188  |   +0.80  804 |   -0.43 2052 |   +8.15  859 |  UCF
1287  Chloe Vasquez             =  +0.37      224  |   +0.15 1387 |   +0.22 1313 |   -2.26 1604 |  Iona
1288  Alyssa Koerkenmeier       =  +0.37      219  |   -0.19 1668 |   +0.55  936 |   +4.23 1116 |  Saint Louis
1289  Cora Horvath              =  +0.36      160  |   +0.58  950 |   -0.22 1795 |   -4.48 1761 |  East Texas A&M
1290  Kyraha Parnell            =  +0.36      124  |   +0.40 1118 |   -0.04 1602 |   +7.09  926 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Tatum Woodson             =  +0.36      150  |   -0.53 2009 |   +0.88  646 |   -8.72 2050 |  Belmont
1292  Taliyah Parker            =  +0.36       89  |   -0.39 1855 |   +0.74  763 |   +6.44  966 |  Florida
1293  Joanie Quinn              =  +0.36      180  |   +0.50 1021 |   -0.14 1718 |   -5.07 1806 |  La Salle
1294  Alexis Hess               =  +0.35       90  |   -0.39 1856 |   +0.74  766 |   +8.41  836 |  Sacramento St.
1295  Tierney Kelsey            =  +0.35      186  |   +0.65  902 |   -0.30 1891 |   +5.59 1029 |  Memphis
1296  Hailee Swain              =  +0.35      355  |   +0.24 1269 |   +0.12 1429 |   -3.01 1654 |  Stanford
1297  Raiane Dos Santos         =  +0.35      106  |   +0.18 1336 |   +0.17 1371 |   +5.64 1024 |  Stony Brook
1298  Amanda Ajobiewe           =  +0.35      197  |   -0.01 1524 |   +0.36 1140 |   +3.64 1168 |  Georgetown
1299  Caroline Lyles            =  +0.35      150  |   -0.30 1786 |   +0.65  838 |   -8.64 2046 |  Tarleton St.
1300  Stephie Salumu            =  +0.35      149  |   -0.48 1961 |   +0.83  687 |   -9.44 2098 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Stephanie Okechukwu       =  +0.34      136  |   -0.75 2252 |   +1.09  512 |  +11.26  702 |  Texas Tech
1302  Mackenzie Shivers         =  +0.34       82  |   +0.12 1416 |   +0.22 1303 |   +7.02  931 |  Oregon St.
1303  Johanna Flores            =  +0.34      151  |   +0.38 1137 |   -0.04 1600 |   -4.07 1734 |  Iona
1304  NYA.ROBERTSON             =  +0.34       68  |   +0.16 1373 |   +0.18 1357 |  +13.64  589 |  Tennessee
1305  Julia Leach               =  +0.33      148  |   -1.09 2550 |   +1.42  313 |   +3.40 1185 |  Air Force
1306  Mya Wardle                =  +0.33      269  |   -0.69 2186 |   +1.01  562 |   -3.97 1727 |  Bradley
1307  Elle Blatchford           =  +0.32      152  |   +0.20 1321 |   +0.12 1412 |   +0.71 1377 |  North Florida
1308  Zeryhia Aokuso            =  +0.32      184  |   +0.54  977 |   -0.22 1796 |   +3.45 1179 |  Gonzaga
1309  Angela Carroll            =  +0.32      148  |   +0.09 1447 |   +0.23 1288 |   +1.44 1303 |  Arkansas St.
1310  Aicha Bah                 =  +0.32      125  |   +0.08 1450 |   +0.23 1289 |   -4.73 1780 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Amelia Pfeiffer           =  +0.32       72  |   +0.24 1261 |   +0.07 1467 |   +0.65 1383 |  Tennessee Tech
1312  Madison Eddings           =  +0.32      117  |   +0.26 1241 |   +0.05 1494 |   -6.76 1921 |  Jackson St.
1313  Johlana Tatum             =  +0.32      101  |   -0.16 1644 |   +0.48 1017 |   -4.43 1758 |  Grambling
1314  Rory Conboy               =  +0.31       72  |   -0.18 1661 |   +0.50  990 |   +1.11 1342 |  SIUE
1315  Drew Jordon               =  +0.31      106  |   -0.76 2264 |   +1.07  525 |   -2.38 1611 |  New Mexico
1316  Taryn Campbell            =  +0.31      181  |   +0.40 1113 |   -0.09 1668 |   -3.91 1721 |  Central Conn. St.
1317  Mia James                 =  +0.31      169  |   +0.25 1255 |   +0.06 1486 |   -3.61 1692 |  Col. of Charleston
1318  Bella Pucci               =  +0.31      318  |   -0.25 1730 |   +0.56  932 |   -0.20 1450 |  Binghamton
1319  ZaRihanna Rudolph         =  +0.31      131  |   +1.04  631 |   -0.73 2341 |   -3.06 1659 |  Jacksonville
1320  Reese Zemitis             =  +0.31      260  |   +0.71  855 |   -0.40 2019 |   +1.11 1343 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Isabel Joao               =  +0.31      204  |   -0.36 1831 |   +0.67  827 |   +8.17  856 |  UTEP
1322  Cail Jahnke               =  +0.31       71  |   +0.11 1427 |   +0.20 1332 |  +14.71  553 |  Colorado
1323  Eanae Dagons              =  +0.31      151  |   -0.41 1892 |   +0.72  788 |   +6.66  957 |  Indiana St.
1324  Avery Mier                =  +0.31       90  |   -0.65 2145 |   +0.95  604 |   -1.78 1571 |  Central Ark.
1325  Trinity Rowe              =  +0.31      167  |   +0.83  774 |   -0.52 2155 |   -0.73 1490 |  Western Ky.
1326  Sophie Sene               =  +0.30       91  |   -0.41 1894 |   +0.72  785 |   +7.53  903 |  Colorado St.
1327  Kayleigh Heckel           =  +0.30       84  |   -0.35 1821 |   +0.65  840 |   +2.51 1231 |  UConn
1328  Erin Sellers              =  +0.30      118  |   +0.11 1418 |   +0.19 1351 |   -0.60 1480 |  Seattle U
1329  Mackenzie Wright-Rawls    =  +0.30      156  |   -0.70 2211 |   +1.00  573 |   +6.10  992 |  NJIT
1330  Kamille Brown             =  +0.30      141  |   +0.62  921 |   -0.32 1922 |   -1.67 1560 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kayla Washington          =  +0.30       78  |   +0.83  772 |   -0.53 2165 |   -5.11 1808 |  Longwood
1332  McKynnlie Dalan           =  +0.30      148  |   -0.23 1715 |   +0.53  952 |   +3.04 1202 |  Gonzaga
1333  Kirstine Munk             =  +0.30      160  |   -0.03 1537 |   +0.33 1176 |   -7.94 1997 |  Portland St.
1334  Addie Biel                =  +0.30       92  |   +0.76  823 |   -0.47 2092 |   +6.03  999 |  App State
1335  Justice Tramble           =  +0.29      138  |   +0.59  940 |   -0.30 1890 |   +1.08 1348 |  Northeastern
1336  Madison Austin            =  +0.29       86  |   +0.49 1034 |   -0.20 1771 |  +12.09  660 |  Illinois St.
1337  Jade Jones                =  +0.29      189  |   -0.49 1969 |   +0.78  727 |   +1.11 1341 |  Cincinnati
1338  Mahli Abdouch             =  +0.29      210  |   +0.83  773 |   -0.53 2169 |   -1.53 1552 |  South Dakota St.
1339  Jayla McClinton           =  +0.29       86  |   +0.57  955 |   -0.28 1872 |   -0.40 1459 |  SIUE
1340  Ally Pape                 =  +0.29      107  |   -0.22 1697 |   +0.50  980 |   -2.82 1637 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Xiao Zhang                =  +0.29      119  |   +0.51 1006 |   -0.23 1807 |   +9.87  764 |  Iowa St.
1342  Aubrie Kierscht           =  +0.29       94  |   -0.95 2440 |   +1.24  420 |   +0.96 1360 |  USC Upstate
1343  Makiah Asidanya           =  +0.28       92  |   -0.76 2259 |   +1.04  543 |   +2.34 1241 |  UC Irvine
1344  Jada Hunter               =  +0.28      120  |   -0.93 2423 |   +1.21  441 |   +3.66 1167 |  Fresno St.
1345  Alexis Leyva              =  +0.28      201  |   +0.22 1293 |   +0.06 1484 |   -5.56 1836 |  Wichita St.
1346  Ava Persichetti           =  +0.28      240  |   +1.21  549 |   -0.93 2507 |   +6.34  976 |  Richmond
1347  Cate MacDonald            =  +0.28      113  |   +0.21 1306 |   +0.07 1474 |   +4.99 1065 |  Dartmouth
1348  Anaiah Jenkins            =  +0.28       87  |   -0.46 1943 |   +0.73  774 |   -3.50 1684 |  Radford
1349  Emerie Bohanon            =  +0.28       74  |   +0.51 1012 |   -0.23 1812 |   +3.34 1191 |  Central Ark.
1350  Caitlyn Kramer            =  +0.28      212  |   +0.54  979 |   -0.26 1844 |   -2.11 1595 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Ada Toribio               =  +0.27      216  |   +0.31 1190 |   -0.04 1599 |   +5.53 1035 |  VCU
1352  Tamia Watkins             =  +0.27      194  |   +0.45 1080 |   -0.18 1748 |   -0.15 1446 |  Elon
1353  Megan Hollingsworth       =  +0.27      236  |   -0.65 2153 |   +0.93  623 |   +3.54 1176 |  Boston College
1354  Constanza Aravena         =  +0.27      102  |   -0.40 1879 |   +0.67  825 |   -6.44 1888 |  Valparaiso
1355  Yana Karamfilova          =  +0.27      129  |   -0.40 1871 |   +0.67  828 |   -7.93 1996 |  Pacific
1356  Mackenzie Chatfield       =  +0.27      223  |   +0.84  758 |   -0.58 2203 |   -5.74 1844 |  Washington St.
1357  Madison Lepley            =  +0.27      123  |   +0.10 1437 |   +0.17 1369 |   -2.10 1594 |  Purdue Fort Wayne
1358  Kya Smith                 =  +0.26      210  |   +0.00 1511 |   +0.26 1265 |   +2.83 1218 |  Army West Point
1359  CJ Latta                  =  +0.26      115  |   +0.72  852 |   -0.45 2076 |   +6.60  960 |  Boise St.
1360  Yanniah Boyd              =  +0.26      279  |   +0.76  825 |   -0.50 2139 |   -0.76 1495 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Olivia Olson              =  +0.25      179  |   +0.15 1388 |   +0.11 1437 |   -1.25 1531 |  Marshall
1362  Maya Chocano              =  +0.25      108  |   -0.81 2314 |   +1.06  533 |   +1.41 1308 |  Arkansas St.
1363  Cha Gardner               =  +0.25       73  |   -0.19 1665 |   +0.44 1059 |   -7.23 1947 |  SFA
1364  Keiara Curtis             =  +0.25      100  |   +0.35 1155 |   -0.10 1670 |   -2.45 1614 |  New Mexico
1365  Lamiracle Lebon           =  +0.25      120  |   -0.21 1686 |   +0.46 1035 |   -7.95 1998 |  Pacific
1366  Olivia Rodrigues          =  +0.25      169  |   -0.31 1787 |   +0.55  934 |   -0.84 1499 |  Providence
1367  Laniah Davis              =  +0.25       95  |   -0.23 1716 |   +0.48 1016 |   -2.28 1605 |  NIU
1368  Kaemyn Bekemeier          =  +0.24      225  |   -0.53 2015 |   +0.77  737 |   +5.37 1043 |  Missouri St.
1369  Caia Rose                 =  +0.24      139  |   -0.03 1540 |   +0.27 1248 |  +11.79  676 |  Wisconsin
1370  Grace Booth               =  +0.24      180  |   -0.12 1608 |   +0.36 1138 |   -3.05 1657 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Sofia Munoz               =  +0.24      100  |   +0.99  667 |   -0.74 2356 |   +8.76  818 |  Georgia Tech
1372  Nevaeh Lucious            =  +0.24      135  |   -0.54 2022 |   +0.78  731 |   +5.00 1064 |  Missouri St.
1373  Elyn Bowers               =  +0.24      173  |   +0.82  778 |   -0.58 2206 |   -2.09 1593 |  Eastern Wash.
1374  Madison Howard            =  +0.24      119  |   +0.07 1468 |   +0.17 1368 |   +8.73  820 |  Syracuse
1375  Ashley Garner             =  +0.23      130  |   -0.60 2088 |   +0.83  680 |   +1.66 1282 |  UAB
1376  Janie Bachmann            =  +0.23      192  |   -0.61 2096 |   +0.84  678 |   -4.64 1773 |  Holy Cross
1377  Nyla McFadden             =  +0.23      189  |   +0.13 1400 |   +0.10 1439 |   +7.30  912 |  UCF
1378  Shariah Gailes            =  +0.23      163  |   +1.43  443 |   -1.20 2691 |   -4.41 1757 |  Canisius
1379  Madeline Leach            =  +0.23       66  |   -0.52 2007 |   +0.75  756 |   +1.68 1279 |  James Madison
1380  Aryelle Stevens           =  +0.23      132  |   +0.60  934 |   -0.37 1984 |   -9.00 2070 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jestiny Dixon             =  +0.23       98  |   -0.47 1950 |   +0.70  802 |  -20.42 2673 |  Southern U.
1382  Autumn McCall             =  +0.23       85  |   +0.04 1487 |   +0.19 1356 |   +7.30  911 |  St. Thomas (MN)
1383  Jocelyn Tate              =  +0.23       91  |   -0.26 1738 |   +0.48 1010 |  -20.10 2657 |  Southern U.
1384  Jing Xuan Zheng           =  +0.22      204  |   -0.45 1940 |   +0.67  816 |   -9.74 2122 |  Tennessee St.
1385  Torri James               =  +0.22      130  |   +0.94  703 |   -0.72 2328 |   -1.23 1529 |  Western Ky.
1386  Abbey Vallance            =  +0.22       99  |   -1.62 2847 |   +1.84  170 |   +5.64 1025 |  St. Thomas (MN)
1387  Sierra Carson             =  +0.22      109  |   -0.86 2366 |   +1.08  524 |   +4.59 1095 |  Dartmouth
1388  Peyton Hoblock            =  +0.22       73  |   -0.07 1571 |   +0.29 1223 |   +6.08  995 |  Dartmouth
1389  Maxine Sutisna            =  +0.22       76  |   +1.06  624 |   -0.84 2430 |   -2.15 1598 |  Cal St. Fullerton
1390  Averi Aaron               =  +0.22      204  |   +0.10 1433 |   +0.12 1420 |   +7.22  919 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Lizzie Holder             =  +0.22      115  |   +0.01 1508 |   +0.21 1324 |   -5.81 1848 |  Navy
1392  Kyndal Graham             =  +0.22      100  |   -0.30 1777 |   +0.51  974 |   +9.21  792 |  North Texas
1393  Jahda Denis               =  +0.22      283  |   +0.84  759 |   -0.63 2245 |   +3.34 1190 |  Saint Louis
1394  Dayana Mendes             =  +0.21      122  |   +0.56  960 |   -0.35 1953 |  +20.03  385 |  Miami (FL)
1395  Idara Udo                 =  +0.21      167  |   -0.30 1779 |   +0.51  979 |   +1.68 1281 |  UTSA
1396  MADDIE.LEACH              =  +0.21      119  |   -0.28 1760 |   +0.49 1005 |   +7.09  927 |  James Madison
1397  Bailey Flavell            =  +0.21      304  |   +0.16 1368 |   +0.05 1499 |   -5.38 1824 |  Hawaii
1398  Gabby White               =  +0.21      151  |   +0.26 1249 |   -0.05 1618 |   +9.64  773 |  North Carolina
1399  Bailey Timmons            =  +0.20      191  |   -0.57 2059 |   +0.77  738 |   -0.60 1478 |  Louisiana
1400  Maya Linton               =  +0.20       90  |   +0.27 1230 |   -0.07 1648 |   +2.99 1208 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Erica Carr                =  +0.20      136  |   -0.04 1549 |   +0.24 1277 |  -10.06 2149 |  Northwestern St.
1402  Dora Kastl                =  +0.20       95  |   +0.20 1315 |   -0.00 1564 |   +5.07 1059 |  Yale
1403  Mahogany Chandler-Roberts =  +0.20      345  |   +0.79  808 |   -0.59 2220 |   +6.02 1001 |  UCF
1404  Madison Carlton           =  +0.20      110  |   +0.37 1142 |   -0.17 1744 |  +16.39  493 |  Houston
1405  Kaiya Rain Tucker         =  +0.20      234  |   -0.06 1556 |   +0.25 1274 |   -0.19 1448 |  Siena
1406  Izzy McPherson            =  +0.19      222  |   -0.24 1724 |   +0.44 1060 |   +3.71 1162 |  Chattanooga
1407  Maeve McErlane            =  +0.19       75  |   +0.21 1308 |   -0.01 1574 |  +11.81  674 |  Colorado
1408  Peyton White              =  +0.19       91  |   -0.49 1970 |   +0.68  813 |   -4.52 1766 |  Towson
1409  Takeira Ramey             =  +0.19       82  |   +0.07 1465 |   +0.12 1422 |   -1.74 1562 |  Loyola Maryland
1410  Lev Feiman                =  +0.19      164  |   +0.60  938 |   -0.41 2024 |   +1.48 1297 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Braxcynn Baker            =  +0.19      216  |   -0.23 1714 |   +0.42 1071 |   +4.18 1117 |  Southern Ill.
1412  Hannah Coons              =  +0.19      102  |   +1.49  415 |   -1.30 2742 |  -10.60 2171 |  Oral Roberts
1413  Grace Foster              =  +0.18      161  |   +0.22 1285 |   -0.04 1608 |   +6.01 1003 |  Boise St.
1414  Karolina Padilla          =  +0.18       78  |   -0.40 1882 |   +0.58  909 |  -15.11 2402 |  Denver
1415  Jorynn Ross               =  +0.17       93  |   +0.15 1382 |   +0.03 1521 |  +15.97  513 |  Houston
1416  Sienna Papanastasiou-Thom =  +0.17      212  |   +1.23  536 |   -1.05 2596 |   +1.12 1340 |  Vermont
1417  Chauncey Andersen         =  +0.17      124  |   -0.10 1594 |   +0.28 1247 |   +5.13 1057 |  UC Santa Barbara
1418  Valerie Norwood           =  +0.17       88  |   -0.20 1683 |   +0.37 1130 |   -2.82 1639 |  New Mexico
1419  Keandra Koorits           =  +0.17      113  |   +0.45 1075 |   -0.29 1877 |   -0.79 1497 |  Pepperdine
1420  Ja'naya Meyers            =  +0.17      110  |   +0.08 1452 |   +0.08 1461 |  -18.43 2580 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Ana Pinheiro              =  +0.17      115  |   +0.48 1049 |   -0.31 1916 |   +0.66 1382 |  Idaho
1422  Dany Diaz                 =  +0.17      104  |   -0.46 1949 |   +0.63  864 |   -0.60 1481 |  Siena
1423  Alli Zajac                =  +0.16       91  |   +0.91  725 |   -0.74 2352 |  -17.64 2544 |  Eastern Mich.
1424  Brianna Byars             =  +0.16      292  |   +0.94  698 |   -0.78 2377 |   +1.35 1317 |  Georgetown
1425  Emma Zuniga               =  +0.16      181  |   +1.00  664 |   -0.83 2428 |   -7.49 1961 |  Portland St.
1426  Caylee Simpson            =  +0.16      115  |   -0.67 2172 |   +0.83  684 |  -11.86 2241 |  Alabama St.
1427  Laine McGurk              =  +0.16      222  |   -0.16 1639 |   +0.32 1188 |   -1.36 1540 |  Drexel
1428  Reagan Hurst              =  +0.16      127  |   +0.80  794 |   -0.64 2263 |   -1.81 1572 |  Massachusetts
1429  Carol Silva               =  +0.16      183  |   -0.16 1646 |   +0.32 1182 |   +4.98 1066 |  Bowling Green
1430  Hope Counts               =  +0.16      125  |   +0.06 1477 |   +0.10 1442 |   -7.03 1936 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Keira Hudson              =  +0.16      139  |   -0.77 2271 |   +0.93  621 |   -2.85 1640 |  USC Upstate
1432  Ellie Richardson          =  +0.16      131  |   -0.27 1748 |   +0.42 1069 |   +8.14  861 |  Western Caro.
1433  Chloe Dix                 =  +0.16      109  |   +0.21 1301 |   -0.06 1622 |   -4.00 1731 |  Columbia
1434  Ni'Kiah Chesterfield      =  +0.15      119  |   +0.59  939 |   -0.44 2063 |   +2.02 1256 |  Marshall
1435  Shanaii Gamble            =  +0.15      117  |   -0.52 2000 |   +0.67  822 |  -10.90 2189 |  Coppin St.
1436  Olivia Medford            =  +0.15      149  |   -0.40 1875 |   +0.55  937 |   -8.44 2036 |  Tarleton St.
1437  Natalie Ramsey            =  +0.15       67  |   -0.27 1746 |   +0.42 1073 |   +4.87 1071 |  South Dakota
1438  Sydney-James Desroches    =  +0.15      148  |   -0.67 2176 |   +0.82  690 |   +6.80  945 |  ETSU
1439  Dorja Zaja                =  +0.15       74  |   -0.16 1634 |   +0.31 1210 |  +10.65  736 |  Wisconsin
1440  Trynce Taylor             =  +0.15      136  |   -0.90 2403 |   +1.05  541 |   +5.40 1041 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Daisia Mitchell           =  +0.14      174  |   -0.81 2312 |   +0.95  607 |   +2.78 1222 |  App State
1442  Taliah Cornish            =  +0.14       67  |   -0.22 1698 |   +0.36 1143 |   +1.20 1334 |  Charlotte
1443  Leah West                 =  +0.14       75  |   +0.75  834 |   -0.61 2233 |   -9.58 2110 |  Belmont
1444  Sanai Tyler               =  +0.14       71  |   -0.24 1720 |   +0.38 1124 |   +7.36  910 |  Monmouth
1445  Alexandra Eschmeyer       =  +0.14      273  |   +0.00 1514 |   +0.14 1403 |   -3.26 1666 |  Stanford
1446  Giana Hoddinott           =  +0.13      151  |   -0.49 1976 |   +0.63  866 |   -1.23 1530 |  Rider
1447  Tyana Walker              =  +0.13      198  |   -0.40 1876 |   +0.53  955 |   +0.59 1387 |  Elon
1448  Kaylee Yarbrough          =  +0.13      189  |   -0.42 1897 |   +0.55  941 |  -10.40 2165 |  Samford
1449  Ines Bettencourt          =  +0.13      243  |   -0.53 2017 |   +0.66  830 |   +1.53 1293 |  Gonzaga
1450  Peris Smith               =  +0.13      117  |   -0.72 2226 |   +0.84  675 |   -6.61 1902 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Ruke Ogbevire             =  +0.13       65  |   +0.36 1145 |   -0.24 1817 |   -1.35 1539 |  Sam Houston
1452  Akeelah Lafleur           =  +0.12       75  |   -0.79 2291 |   +0.91  631 |   -4.46 1760 |  Towson
1453  Jasmine Timmerson         =  +0.12      104  |   -0.51 1988 |   +0.63  868 |   +6.01 1002 |  Davidson
1454  Gia Vukona                =  +0.12       83  |   -0.68 2182 |   +0.80  707 |   -2.50 1617 |  Idaho St.
1455  McKenna Johnson           =  +0.12      166  |   +1.01  649 |   -0.89 2481 |   -1.19 1527 |  Green Bay
1456  Elise Hill                =  +0.12      125  |   -0.38 1848 |   +0.50  988 |   +7.20  921 |  SMU
1457  Joniyah Bland-Fitzpatrick =  +0.12      162  |   -0.28 1766 |   +0.40 1098 |   +4.66 1087 |  Bowling Green
1458  Savannah Stricker         =  +0.12      111  |   -0.01 1523 |   +0.13 1407 |   -1.86 1577 |  New Mexico
1459  Kenleigh Woods            =  +0.12      208  |   -0.81 2317 |   +0.93  620 |   +4.56 1098 |  Eastern Ky.
1460  Imani Daniel              =  +0.11      205  |   -0.20 1680 |   +0.31 1203 |   -1.01 1512 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  AVERY.HURST               =  +0.11      171  |   +0.69  868 |   -0.59 2214 |   -9.39 2094 |  Kansas City
1462  Alena Fusetti             =  +0.11      143  |   -0.02 1532 |   +0.13 1408 |   -5.43 1828 |  Mercyhurst
1463  Blayke Brackens           =  +0.10       96  |   -0.28 1762 |   +0.39 1115 |   -6.05 1865 |  East Texas A&M
1464  Aaliyah Blanchard         =  +0.10      196  |   -0.76 2261 |   +0.86  666 |   -4.45 1759 |  Middle Tenn.
1465  Payton Muma               =  +0.10      144  |   +0.69  877 |   -0.59 2219 |   -6.69 1910 |  Wyoming
1466  Danae Powell              =  +0.09      162  |   -1.26 2661 |   +1.36  344 |   +8.96  807 |  LMU (CA)
1467  Kennedy Henry             =  +0.09      256  |   +1.36  471 |   -1.27 2726 |   -3.13 1663 |  Villanova
1468  Daria Shishkina           =  +0.09      217  |   -0.18 1663 |   +0.28 1245 |   +0.90 1365 |  UAlbany
1469  Kiyoko Proctor            =  +0.09      183  |   +0.04 1491 |   +0.05 1497 |   -0.42 1463 |  SIUE
1470  Nevaeh Caffey             =  +0.09      292  |   +0.91  721 |   -0.83 2418 |   +8.38  840 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Alyvia McCorkle           =  +0.09      124  |   +0.10 1428 |   -0.02 1578 |  +16.23  504 |  Houston
1472  Caitlin Frost             =  +0.09      125  |   -0.22 1700 |   +0.31 1205 |   +6.18  986 |  Stony Brook
1473  Rayne Wright              =  +0.09      131  |   +1.57  387 |   -1.48 2808 |   +4.17 1120 |  Richmond
1474  E'Zaria Adams             =  +0.08      116  |   +0.35 1153 |   -0.26 1848 |   -1.67 1559 |  IU Indy
1475  Marta Forsline            =  +0.08      195  |   +0.41 1104 |   -0.33 1935 |   +0.40 1398 |  UC Davis
1476  Cherie Spencer            =  +0.08      159  |   +0.14 1395 |   -0.05 1621 |   +8.30  846 |  North Texas
1477  Logan Luebbers Palmer     =  +0.08      125  |   -0.37 1843 |   +0.45 1039 |   -4.88 1793 |  Radford
1478  Karis Thomas              =  +0.08      164  |   +0.08 1457 |   +0.00 1554 |   -1.63 1554 |  Purdue Fort Wayne
1479  Kayla Lorenz              =  +0.08      162  |   +0.17 1345 |   -0.10 1672 |   -9.03 2076 |  San Jose St.
1480  Talasia Thomas            =  +0.08      128  |   +0.49 1036 |   -0.41 2031 |   -6.02 1862 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Diamond Watters           =  +0.08      118  |   +0.12 1417 |   -0.04 1604 |   -5.17 1811 |  Towson
1482  Eleonora Villa            =  +0.07      235  |   -0.43 1907 |   +0.50  985 |   -6.74 1920 |  Washington St.
1483  Gina Nikola Pirjak        =  +0.07      152  |   -0.65 2154 |   +0.73  779 |  +12.47  645 |  Tulsa
1484  Dakota Nap                =  +0.07       85  |   -0.07 1566 |   +0.14 1399 |   +3.80 1155 |  Weber St.
1485  Nayli Padilla             =  +0.07      195  |   -0.24 1722 |   +0.31 1202 |   +2.21 1248 |  San Diego St.
1486  Sadie Sin                 =  +0.07      164  |   +0.58  952 |   -0.51 2144 |   +0.01 1435 |  UC San Diego
1487  Cori Allen                =  +0.07      113  |   +0.47 1060 |   -0.40 2014 |   -4.36 1755 |  Dayton
1488  Sa'Mahn Johnson           =  +0.07      140  |   +0.90  730 |   -0.83 2423 |   -3.75 1708 |  NIU
1489  Izzy Adams                =  +0.07      164  |   -0.24 1726 |   +0.31 1201 |   +4.60 1091 |  Bryant
1490  Sania Richardson          =  +0.07      208  |   -0.84 2349 |   +0.91  630 |   +5.59 1030 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Sophi Hutchison           =  +0.07       78  |   -0.99 2461 |   +1.05  539 |   -3.10 1661 |  La Salle
1492  Clara Koulibaly           =  +0.06       92  |   +0.69  872 |   -0.63 2246 |   -5.63 1839 |  Wichita St.
1493  Alana Rouser              =  +0.06      125  |   +0.30 1205 |   -0.24 1822 |   -2.90 1644 |  Charlotte
1494  Jayla Williams            =  +0.06       79  |   -1.01 2482 |   +1.07  527 |   +1.45 1300 |  Creighton
1495  Faith Walker              =  +0.06      144  |   +0.66  897 |   -0.60 2226 |   -6.89 1928 |  Ball St.
1496  Elizabeth Abiara          =  +0.05      135  |   +0.49 1035 |   -0.44 2064 |   +6.03 1000 |  Sacramento St.
1497  Sarah Deng                =  +0.05      144  |   -0.78 2288 |   +0.83  681 |   +7.52  904 |  LMU (CA)
1498  Jasmine Mckay             =  +0.05      162  |   -0.44 1924 |   +0.49 1004 |  -10.85 2184 |  New Haven
1499  Aubrey Hishaw             =  +0.05      152  |   +0.16 1362 |   -0.11 1694 |  -11.68 2230 |  Oral Roberts
1500  Melissa Odom              =  +0.05       64  |   +0.52  996 |   -0.47 2101 |  +15.60  524 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Abby Jegede               =  +0.05      152  |   -0.88 2383 |   +0.92  624 |   -2.33 1607 |  Col. of Charleston
1502  Mearah Whitehead          =  +0.05      215  |   +0.53  983 |   -0.49 2117 |   -8.97 2067 |  Wofford
1503  Alayna Kraus              =  +0.05      149  |   -0.05 1551 |   +0.09 1450 |   +2.68 1226 |  San Diego St.
1504  Saniya Jackson            =  +0.04      154  |   +1.02  646 |   -0.98 2555 |  -13.68 2326 |  Troy
1505  Juliana Rodger            =  +0.03       99  |   +1.25  526 |   -1.22 2702 |   -5.65 1840 |  Morehead St.
1506  Ashlyn Rean               =  +0.03      122  |   +0.09 1441 |   -0.06 1629 |   +4.57 1096 |  Fresno St.
1507  Rylie Hite                =  +0.03       91  |   +0.67  888 |   -0.64 2257 |   -6.17 1871 |  East Carolina
1508  Madyson Elliott           =  +0.03       66  |   +0.08 1461 |   -0.05 1615 |   -4.26 1748 |  Kennesaw St.
1509  Ritorya Tamilo            =  +0.03      264  |   -0.19 1671 |   +0.22 1318 |   -6.06 1866 |  Hawaii
1510  Claudia Clement Marsan    =  +0.03       70  |   +0.17 1348 |   -0.14 1722 |   -2.35 1608 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Sarah Miller              =  +0.03      115  |   -0.69 2188 |   +0.71  792 |   +1.37 1314 |  UC Irvine
1512  Liz Freihofer             =  +0.03      240  |   -0.74 2241 |   +0.77  744 |   +4.48 1105 |  Eastern Ky.
1513  Shirel Nahum              =  +0.02      143  |   +0.52  997 |   -0.50 2130 |   +1.80 1271 |  UC Irvine
1514  Meghan Murray             =  +0.02      159  |   +0.76  819 |   -0.74 2348 |   +3.56 1174 |  Robert Morris
1515  Kyra Bruyndoncx           =  +0.02      184  |   +0.47 1062 |   -0.44 2068 |   +0.08 1425 |  Davidson
1516  Grace Minihane            =  +0.02       70  |   +0.16 1354 |   -0.14 1723 |   -6.70 1914 |  Navy
1517  Jordan Thomas             =  +0.02      127  |   +0.31 1193 |   -0.29 1878 |  +11.08  710 |  Georgia
1518  Makenzie Luehring         =  +0.02      163  |   +0.85  755 |   -0.83 2421 |   -9.80 2126 |  Oakland
1519  Maria Mejia               =  +0.01       66  |   +0.29 1218 |   -0.28 1865 |  -10.35 2162 |  UC Riverside
1520  Alanna Tatum              =  +0.01       84  |   -0.71 2218 |   +0.72  786 |   +4.00 1132 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Seleh Harmon              =  +0.01      154  |   +0.50 1023 |   -0.49 2115 |   -0.71 1489 |  Pepperdine
1522  Ava Raymond               =  +0.01      155  |   +0.20 1314 |   -0.19 1763 |   +1.28 1326 |  UT Arlington
1523  Norah Gessert             =  +0.01      113  |   -0.21 1692 |   +0.22 1306 |   +1.56 1289 |  Creighton
1524  Molly Ladwig              =  +0.01      106  |   -0.33 1811 |   +0.34 1167 |   +1.08 1347 |  Arizona
1525  Keyarah Rainey            =  +0.00       72  |   +0.19 1329 |   -0.19 1756 |   -4.66 1776 |  Towson
1526  Anna Gooden               =  +0.00      160  |   +0.30 1200 |   -0.30 1893 |   +3.80 1152 |  Kansas
1527  NaTallia Urlacher         =  +0.00      172  |   -0.54 2026 |   +0.54  944 |   -5.49 1831 |  Saint Mary's (CA)
1528  Xai Whitfield             =  +0.00      148  |   -0.84 2348 |   +0.84  677 |   -6.54 1897 |  Middle Tenn.
1529  Elizaveta Filchagina      =  +0.00       77  |   +0.94  700 |   -0.94 2517 |   -5.66 1841 |  Washington St.
1530  Brooklyn Hall             =  +0.00      165  |   +0.42 1099 |   -0.42 2041 |   +1.71 1276 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Bailey Barnhard           =  -0.00      253  |   +0.06 1480 |   -0.06 1630 |   +1.22 1331 |  San Diego St.
1532  Maayan Cohen              =  -0.00      113  |   -0.37 1839 |   +0.36 1136 |   -2.88 1641 |  Middle Tenn.
1533  Paris Santacaterina       =  -0.00      108  |   -1.08 2541 |   +1.08  520 |   -3.05 1656 |  Central Ark.
1534  Elli Guiney               =  -0.00      205  |   -0.79 2290 |   +0.78  728 |   -1.40 1542 |  Pepperdine
1535  Aniss Tagayi              =  -0.01      166  |   +0.48 1041 |   -0.49 2120 |   -7.36 1956 |  Ball St.
1536  D'Myjah Bolds             =  -0.01      242  |   +0.64  913 |   -0.64 2261 |   +3.00 1206 |  Saint Louis
1537  Marta Fernandez           =  -0.01      131  |   +0.21 1302 |   -0.22 1797 |   -2.96 1648 |  Cincinnati
1538  Skylie Barker             =  -0.01       82  |   +0.86  747 |   -0.87 2458 |   -3.44 1677 |  Idaho St.
1539  Jala Wilson               =  -0.01      130  |   -0.65 2150 |   +0.64  852 |   +0.05 1428 |  Mercer
1540  Emma Briggs               =  -0.01      179  |   -0.42 1900 |   +0.41 1083 |   +4.53 1103 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Believe Tshibangu         =  -0.01      144  |   +0.10 1436 |   -0.11 1687 |  -14.17 2354 |  Eastern Mich.
1542  Silvia Gonzalez           =  -0.01      157  |   +0.47 1055 |   -0.48 2107 |   -0.11 1442 |  Cleveland St.
1543  Deja Evans                =  -0.01      163  |   +0.13 1399 |   -0.14 1715 |   -5.22 1816 |  Saint Joseph's
1544  Audrey Annee              =  -0.01       85  |   -0.63 2125 |   +0.62  873 |   +3.38 1187 |  Army West Point
1545  Cloe Vecina               =  -0.01      199  |   +0.19 1333 |   -0.20 1772 |   +3.14 1198 |  Yale
1546  Pien Steenbergen          =  -0.01      124  |   -0.28 1761 |   +0.27 1256 |  +10.06  754 |  Texas A&M
1547  Allie Sykes               =  -0.02       72  |   -0.08 1576 |   +0.06 1479 |  -14.15 2353 |  Morehead St.
1548  Macie Taylor              =  -0.02      214  |   +0.45 1076 |   -0.47 2095 |   -1.48 1547 |  Cleveland St.
1549  Aniya Palmer              =  -0.02      119  |   -1.06 2517 |   +1.04  544 |   -3.45 1680 |  Alabama A&M
1550  Maeva GAUFFRENET          =  -0.02      105  |   +0.31 1194 |   -0.32 1930 |   -1.82 1574 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Timberlynn Yeast          =  -0.02      102  |   +0.61  930 |   -0.63 2244 |   +2.32 1242 |  Robert Morris
1552  Kodee Williams-Sefo       =  -0.02      120  |   -0.43 1918 |   +0.41 1080 |   +2.66 1227 |  Xavier
1553  Morgan Hawkins            =  -0.02      147  |   +0.23 1279 |   -0.25 1840 |  -17.18 2511 |  Northern Ariz.
1554  Cristina Sánchez Cerqueir =  -0.02      154  |   -0.49 1974 |   +0.47 1025 |  -10.81 2180 |  San Jose St.
1555  Micah O'Dell              =  -0.02      196  |   -1.09 2548 |   +1.07  529 |   -1.14 1522 |  Mercer
1556  Ashlynn Chlarson          =  -0.02       86  |   +0.32 1172 |   -0.35 1951 |   +1.35 1318 |  Grand Canyon
1557  Jacklynn Hosier           =  -0.02      233  |   +1.46  425 |   -1.49 2814 |   +0.85 1368 |  Vermont
1558  Kailah Correa             =  -0.03       94  |   -0.64 2132 |   +0.61  885 |   +5.05 1061 |  Monmouth
1559  Cheyanne Kemp             =  -0.03       85  |   +0.09 1438 |   -0.12 1703 |   +2.50 1232 |  Central Ark.
1560  Makayla Johnson           =  -0.03      247  |   -1.43 2764 |   +1.40  324 |   +1.29 1324 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Zoe Stewart               =  -0.03      294  |   +0.18 1343 |   -0.21 1786 |   -2.81 1635 |  Howard
1562  Evelyn Martyn             =  -0.04       67  |   +0.61  927 |   -0.65 2266 |   -4.20 1746 |  Pepperdine
1563  Sydney White              =  -0.04      133  |   -0.15 1626 |   +0.11 1430 |   +1.79 1273 |  Weber St.
1564  Cate Carlson              =  -0.04      158  |   +0.46 1067 |   -0.50 2135 |   -5.03 1802 |  Radford
1565  Terrayah McCoy            =  -0.04      147  |   +1.19  557 |   -1.23 2709 |   -7.92 1994 |  East Texas A&M
1566  LaReesha Cawthorn         =  -0.04      131  |   +0.30 1196 |   -0.34 1950 |  -10.13 2152 |  Tennessee Tech
1567  Deborah Orianegbena       =  -0.04      151  |   +0.54  975 |   -0.58 2209 |   -5.89 1854 |  South Alabama
1568  Milagros Morell           =  -0.04      127  |   +0.36 1149 |   -0.40 2013 |   -8.22 2021 |  Oakland
1569  Amber Scalia              =  -0.04      164  |   -0.58 2075 |   +0.54  949 |   +9.07  801 |  Miami (OH)
1570  Alanna Benoit             =  -0.05      159  |   -0.35 1822 |   +0.30 1214 |   -5.90 1855 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Maya Aguilar              =  -0.05       72  |   -0.29 1770 |   +0.24 1279 |  -13.31 2307 |  Mercyhurst
1572  Promise Njoku             =  -0.05       83  |   -1.14 2585 |   +1.09  511 |   +4.36 1111 |  UNCW
1573  Anyla Herbert             =  -0.05      178  |   +0.44 1085 |   -0.49 2121 |   -3.96 1725 |  Iona
1574  Carla Viegas              =  -0.05      229  |   +0.25 1260 |   -0.29 1883 |   +2.74 1224 |  Duquesne
1575  Doyinsola Modesayor Lijir =  -0.05      173  |   +1.00  661 |   -1.05 2592 |   +8.28  848 |  DePaul
1576  Carolina Williams         =  -0.05      212  |   +0.04 1486 |   -0.09 1666 |   +4.68 1086 |  New Hampshire
1577  Anna Wypych               =  -0.05       78  |   -0.67 2166 |   +0.61  879 |  +16.39  492 |  Michigan St.
1578  Jaeda Murphy              =  -0.05      210  |   -0.11 1600 |   +0.06 1492 |   -2.68 1626 |  Milwaukee
1579  Jordyn Dyer               =  -0.06      187  |   -0.70 2209 |   +0.64  847 |   -8.66 2047 |  Pacific
1580  Celaine Ricco             =  -0.06      112  |   -0.56 2042 |   +0.50  987 |  +10.84  726 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Alicia Mitchell           =  -0.06       70  |   +0.32 1180 |   -0.38 1986 |   -3.92 1722 |  Columbia
1582  Janna Vogelaar            =  -0.06      204  |   +0.12 1414 |   -0.18 1745 |   -3.77 1710 |  Col. of Charleston
1583  Taylor Barner             =  -0.06      103  |   +0.21 1300 |   -0.27 1858 |   +0.30 1411 |  Providence
1584  Tali Fa'i                 =  -0.06      105  |   -0.45 1934 |   +0.39 1113 |   +5.32 1047 |  Sacramento St.
1585  Leyocha Marigney          =  -0.06       83  |   -0.79 2292 |   +0.73  780 |   -6.85 1926 |  Marshall
1586  Whitney Stafford          =  -0.06      189  |   -0.10 1591 |   +0.04 1513 |   -4.90 1796 |  Kent St.
1587  Lilyana Fontcha           =  -0.06      117  |   -0.46 1946 |   +0.40 1105 |   +1.56 1290 |  New Mexico St.
1588  Kendal Brueggen           =  -0.07      127  |   +0.11 1423 |   -0.18 1750 |   +3.34 1192 |  Missouri St.
1589  Tyler Edwards             =  -0.07      122  |   +0.25 1257 |   -0.32 1928 |   +0.00 1437 |  Loyola Maryland
1590  Felicia Jacobs            =  -0.07      123  |   -0.70 2215 |   +0.63  865 |   -4.27 1749 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  D'Asia Thomas-Harris      =  -0.08      183  |   +0.11 1420 |   -0.19 1757 |  +10.42  745 |  Arkansas
1592  Jorah Eppley              =  -0.08      197  |   -0.12 1605 |   +0.04 1508 |  -13.74 2329 |  Stetson
1593  Sophia Askew-Goncalves    =  -0.08       81  |   -0.30 1782 |   +0.22 1317 |  -11.34 2208 |  Grambling
1594  Maiesha Washington        =  -0.08      159  |   -0.58 2078 |   +0.50  981 |   +3.31 1194 |  Missouri St.
1595  Kayte-Madison Bjornstad   =  -0.08      175  |   +0.38 1131 |   -0.47 2093 |  -10.86 2185 |  Samford
1596  Amor Harris               =  -0.08      120  |   +0.30 1204 |   -0.38 1996 |   +0.33 1408 |  George Washington
1597  Anja Djukic               =  -0.08      145  |   -0.05 1552 |   -0.04 1601 |   -4.87 1792 |  Coastal Carolina
1598  Kamryn Kitchen            =  -0.08      154  |   +1.01  650 |   -1.10 2622 |   -3.61 1693 |  Coastal Carolina
1599  Monica Williams           =  -0.09      107  |   -1.36 2731 |   +1.28  394 |   +0.37 1401 |  Ohio
1600  Mia Bergstrom             =  -0.09      239  |   +0.18 1339 |   -0.27 1855 |   +2.82 1219 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Madison Davis             =  -0.09      151  |   -0.21 1687 |   +0.12 1413 |   +0.74 1375 |  Western Ill.
1602  Destini Craig             =  -0.09      171  |   +1.02  640 |   -1.11 2634 |   +0.02 1433 |  IU Indy
1603  Nicole Ogun               =  -0.09      172  |   -0.17 1647 |   +0.07 1465 |  -13.72 2328 |  Utah St.
1604  Neenah George             =  -0.09      141  |   +0.51 1003 |   -0.61 2230 |   -7.26 1951 |  Northern Colo.
1605  Helena Danielewicz        =  -0.10      155  |   +0.60  937 |   -0.70 2306 |   +7.50  906 |  Wake Forest
1606  Theresa Biladi            =  -0.10      191  |   +0.53  989 |   -0.63 2247 |  -14.96 2398 |  FDU
1607  Janae Kent                =  -0.10      221  |   -0.49 1967 |   +0.39 1111 |  +11.32  697 |  Texas A&M
1608  Yaiza Paredes Diaz        =  -0.10      111  |   +0.21 1304 |   -0.31 1912 |   +6.40  971 |  Southern Ill.
1609  Bella Hasan               =  -0.10       76  |   +0.16 1365 |   -0.26 1845 |   -4.00 1730 |  Southern Utah
1610  Sophie Lentfer            =  -0.10      156  |   -1.13 2578 |   +1.02  554 |   -0.41 1461 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Samantha Serrano          =  -0.11      113  |   -0.55 2038 |   +0.45 1049 |   -9.14 2083 |  East Texas A&M
1612  Julianna Almeida          =  -0.11      184  |   +0.94  699 |   -1.05 2591 |   -5.88 1851 |  Navy
1613  Mia Moore                 =  -0.11      119  |   -1.40 2749 |   +1.29  387 |   -8.79 2054 |  Queens (NC)
1614  Laura Hauge               =  -0.12      101  |   +0.08 1449 |   -0.20 1777 |   +3.88 1149 |  St. Thomas (MN)
1615  Maria Sánchez Pitarch     =  -0.12      194  |   -0.39 1863 |   +0.27 1258 |   -5.79 1847 |  Canisius
1616  Tatum West                =  -0.12      142  |   -0.17 1651 |   +0.04 1503 |   -5.01 1801 |  Northern Colo.
1617  Kiarra McElrath           =  -0.13      174  |   -1.07 2530 |   +0.95  611 |  -10.02 2146 |  Hampton
1618  Micaela Carter            =  -0.13      238  |   +0.50 1016 |   -0.63 2251 |   -6.73 1919 |  Kansas City
1619  Sam Wills                 =  -0.13       95  |   +0.06 1473 |   -0.19 1761 |   +0.98 1357 |  Harvard
1620  Emma Blair                =  -0.13      117  |   -0.35 1824 |   +0.23 1301 |   -3.98 1728 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Izzy Sullivan             =  -0.13       87  |   -0.23 1711 |   +0.10 1438 |   -8.41 2031 |  Nevada
1622  Aurelie Vanderstraeten    =  -0.13      107  |   -0.19 1672 |   +0.06 1490 |   +2.32 1243 |  Bowling Green
1623  Mackenzie Blackford       =  -0.13      195  |   -0.38 1853 |   +0.25 1272 |   +0.37 1402 |  Robert Morris
1624  Brynn Lusby               =  -0.13       74  |   +0.06 1479 |   -0.19 1759 |  -12.34 2257 |  North Ala.
1625  Mikayla Parks             =  -0.14      147  |   -0.08 1577 |   -0.06 1626 |   +5.48 1038 |  Kansas St.
1626  Clearia Peterson          =  -0.14       85  |   -1.09 2552 |   +0.96  602 |   +4.79 1077 |  Austin Peay
1627  Kat Righeimer             =  -0.14      113  |   +1.59  374 |   -1.73 2897 |   +0.59 1386 |  Northwestern
1628  Gabby Scott               =  -0.14       70  |   +0.98  671 |   -1.12 2642 |   +3.80 1153 |  UMBC
1629  Nuria Mucongo             =  -0.14       66  |   -0.17 1648 |   +0.03 1522 |   -8.71 2049 |  ULM
1630  Olivia Owens              =  -0.14      148  |   +0.52  998 |   -0.66 2274 |   +0.53 1392 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Emma Najjuma              =  -0.15      105  |   -0.53 2012 |   +0.38 1121 |   +1.33 1321 |  Santa Clara
1632  JoJo Nworie               =  -0.15      152  |   -0.16 1638 |   +0.01 1543 |  -11.69 2231 |  Pacific
1633  Morgan Matthews           =  -0.15      166  |   -0.08 1581 |   -0.07 1641 |   -1.12 1521 |  Northeastern
1634  Jordan Jones              =  -0.15      145  |   -0.39 1865 |   +0.24 1281 |   +5.97 1004 |  Florida
1635  Cambree Blackham          =  -0.15      165  |   -0.80 2304 |   +0.64  848 |   -7.53 1965 |  Utah Valley
1636  Julia Wilson              =  -0.15       87  |   +0.57  956 |   -0.73 2337 |   +1.84 1269 |  Gonzaga
1637  Kloe Froebe               =  -0.16      207  |   +0.76  828 |   -0.91 2494 |   +6.35  974 |  Colorado St.
1638  Kirsten Lewis-Williams    =  -0.16      209  |   -0.58 2070 |   +0.41 1078 |   +4.05 1130 |  Eastern Ky.
1639  Jailah Pelly              =  -0.16      201  |   +0.24 1272 |   -0.40 2017 |  -12.98 2287 |  Ark.-Pine Bluff
1640  Shamira Morton            =  -0.16      117  |   +1.11  593 |   -1.28 2733 |   -2.79 1633 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Tkiyah Nelson             =  -0.17      218  |   +0.16 1357 |   -0.33 1941 |   +4.10 1126 |  Southern Ill.
1642  Solenne Olenga            =  -0.17      139  |   -0.45 1935 |   +0.28 1241 |  -14.66 2384 |  Lamar University
1643  Kate Schat                =  -0.17      125  |   -0.27 1747 |   +0.10 1448 |   +1.70 1277 |  Santa Clara
1644  Denver Carlton            =  -0.17      147  |   -0.40 1878 |   +0.23 1295 |   +0.11 1423 |  William & Mary
1645  Ashleigh Connor           =  -0.18      220  |   +0.09 1445 |   -0.26 1851 |   +8.97  805 |  Iowa St.
1646  Taylor Smith              =  -0.18      237  |   +0.46 1064 |   -0.64 2260 |   +0.78 1373 |  Gonzaga
1647  Sumayah Sugapong          =  -0.18      219  |   -0.05 1555 |   -0.13 1705 |   -1.77 1569 |  Arizona
1648  Daniele Paunksnyte        =  -0.18      284  |   -0.15 1627 |   -0.03 1593 |   +3.00 1207 |  Boston College
1649  Nika Lokica               =  -0.18      224  |   +0.52  994 |   -0.70 2318 |   -2.81 1636 |  Purdue Fort Wayne
1650  Denza Allen               =  -0.18      145  |   -0.35 1828 |   +0.17 1367 |   -9.00 2071 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Dylan Mogel               =  -0.19       76  |   -0.06 1558 |   -0.13 1707 |   +2.77 1223 |  Seattle U
1652  Mya Moore                 =  -0.19       77  |   -0.87 2379 |   +0.68  811 |   +1.69 1278 |  Xavier
1653  Nicole Torresani          =  -0.19      183  |   +0.03 1496 |   -0.22 1794 |   +4.16 1121 |  VCU
1654  Alexis Riggs              =  -0.19       77  |   -0.11 1602 |   -0.08 1657 |   -1.29 1533 |  VCU
1655  Miyah Verse               =  -0.19      197  |   -0.45 1932 |   +0.25 1267 |  +11.47  691 |  Texas A&M
1656  Karisma Flores            =  -0.20      105  |   -0.69 2190 |   +0.49  996 |   -0.19 1449 |  UC Santa Barbara
1657  Jenna Villa               =  -0.20      227  |   +0.41 1111 |   -0.61 2229 |   -0.66 1484 |  Oregon St.
1658  Julia Hall                =  -0.20      174  |   +0.55  963 |   -0.76 2364 |   -2.08 1592 |  IU Indy
1659  Fatima Ibrahim            =  -0.20      107  |   +0.58  951 |   -0.78 2385 |   +0.69 1379 |  Dayton
1660  Gabby Reynolds            =  -0.20      194  |   +0.47 1058 |   -0.67 2284 |   +0.21 1420 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Channing Williams         =  -0.20      131  |   -0.43 1914 |   +0.23 1299 |  -17.43 2529 |  Delaware St.
1662  Ofek Talker               =  -0.21      113  |   +0.23 1275 |   -0.44 2067 |   +9.20  794 |  DePaul
1663  Kiaya Davis               =  -0.21      123  |   +0.33 1162 |   -0.54 2175 |   -9.11 2081 |  Campbell
1664  Angela Le Faou            =  -0.21      137  |   +0.20 1323 |   -0.41 2030 |   -5.82 1850 |  Loyola Chicago
1665  Nevaeh Scott              =  -0.21      190  |   -0.22 1695 |   +0.00 1551 |   -4.77 1787 |  ULM
1666  Terryauna Griffin         =  -0.22       69  |   -0.45 1929 |   +0.23 1292 |   +0.22 1418 |  UAB
1667  Josie Gilvin              =  -0.22      163  |   -0.25 1729 |   +0.03 1519 |   -4.28 1751 |  Western Ky.
1668  Norah Clark               =  -0.22      223  |   -0.74 2242 |   +0.52  964 |   -8.98 2068 |  Wyoming
1669  Sara Lewis                =  -0.22      203  |   +0.11 1419 |   -0.33 1939 |   +0.05 1427 |  George Washington
1670  Joi Johnson               =  -0.22       94  |   +0.05 1481 |   -0.27 1859 |  -11.34 2209 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Lizzy Gruber              =  -0.22      196  |   +0.89  733 |   -1.11 2632 |   -3.05 1658 |  Maine
1672  Marina Radocaj            =  -0.22       91  |   -0.47 1951 |   +0.25 1273 |  -10.26 2158 |  Pacific
1673  Lanelle Wright            =  -0.22      117  |   -0.29 1772 |   +0.07 1476 |   +0.83 1372 |  Grand Canyon
1674  Olivia Shaughnessy        =  -0.22       77  |   -0.61 2103 |   +0.39 1109 |   +1.92 1264 |  Loyola Maryland
1675  Gabby Mundy               =  -0.22       85  |   +0.27 1229 |   -0.50 2134 |  -15.08 2401 |  Wofford
1676  Deborah Ogayemi           =  -0.23      132  |   -0.79 2301 |   +0.56  926 |   -3.78 1711 |  Sam Houston
1677  Cece McNair               =  -0.23      113  |   -0.12 1607 |   -0.11 1696 |   -3.81 1713 |  Milwaukee
1678  Makayla Presser-Palmer    =  -0.23      198  |   +0.11 1424 |   -0.34 1948 |   -3.97 1726 |  Arizona
1679  Olivia Austin             =  -0.23      104  |   -1.46 2777 |   +1.22  429 |   +2.20 1249 |  Dartmouth
1680  Jahzara Green             =  -0.23       66  |   -0.63 2126 |   +0.40 1104 |   -8.12 2014 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Anja Ekstrom              =  -0.24      100  |   +0.76  829 |   -0.99 2562 |  -14.81 2392 |  McNeese
1682  Rita Nazario              =  -0.24      117  |   +0.31 1187 |   -0.55 2180 |   -7.49 1962 |  CSUN
1683  Kaleigh Heywood           =  -0.24       78  |   -0.10 1593 |   -0.13 1711 |  -14.78 2390 |  Alabama St.
1684  Stanislava Kabernick      =  -0.24       75  |   +0.01 1507 |   -0.25 1836 |   -4.40 1756 |  Middle Tenn.
1685  Destiny Macharia          =  -0.24       92  |   -0.18 1657 |   -0.06 1637 |  +14.81  549 |  Butler
1686  Jaidyn Elam               =  -0.24       70  |   -0.66 2159 |   +0.42 1070 |   -2.77 1632 |  Arkansas St.
1687  Paula Lopez               =  -0.24      240  |   -0.36 1829 |   +0.11 1431 |   -5.42 1826 |  Detroit Mercy
1688  Skyla Tuthill             =  -0.24      215  |   -0.34 1814 |   +0.09 1453 |   -6.22 1873 |  Fla. Atlantic
1689  Tianna Knighton           =  -0.25       68  |   -0.19 1676 |   -0.06 1632 |  -20.49 2675 |  Northern Ariz.
1690  Paris Lauro               =  -0.25       79  |   +0.62  922 |   -0.87 2462 |   +0.01 1434 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Isabella Miljkovic        =  -0.25       73  |   -0.55 2037 |   +0.30 1219 |   +0.86 1367 |  Western Mich.
1692  Ariella Henigan           =  -0.26      242  |   -0.66 2160 |   +0.40 1090 |   -3.94 1723 |  Howard
1693  Olivia Schmitt            =  -0.26       71  |   -0.29 1768 |   +0.03 1520 |   +9.84  765 |  Syracuse
1694  Emma Lizotte              =  -0.26       76  |   -0.56 2051 |   +0.30 1213 |   -4.84 1791 |  Holy Cross
1695  Anna Kunzwiler            =  -0.26      175  |   -0.32 1800 |   +0.05 1496 |   -0.28 1455 |  Bucknell
1696  Tamar Bargal              =  -0.26       66  |   -0.19 1667 |   -0.08 1655 |   -9.55 2109 |  San Jose St.
1697  Emilie Sorensen           =  -0.27      177  |   -0.43 1909 |   +0.16 1378 |   -3.63 1696 |  NIU
1698  Gabby Wilke               =  -0.27      126  |   -0.35 1819 |   +0.07 1468 |   -5.09 1807 |  Loyola Chicago
1699  Kali Fortson              =  -0.28       69  |   -1.60 2844 |   +1.33  370 |   -6.63 1906 |  Bradley
1700  Jalyn Brown               =  -0.28      186  |   +1.14  579 |   -1.42 2793 |   -1.52 1551 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Ramiyah Byrd              =  -0.28       70  |   -0.78 2286 |   +0.50  984 |   +6.78  947 |  Wake Forest
1702  Reagan Sipla              =  -0.28      192  |   +0.14 1390 |   -0.43 2046 |   -2.06 1590 |  IU Indy
1703  Kyra Perkins              =  -0.28      138  |   +0.02 1502 |   -0.30 1894 |   -2.69 1627 |  Ga. Southern
1704  Enjulina Gonzalez         =  -0.28      188  |   +1.07  620 |   -1.36 2766 |  -10.62 2172 |  Penn St.
1705  Niveya Henley             =  -0.28      117  |   +0.53  981 |   -0.82 2411 |   -9.28 2086 |  Saint Mary's (CA)
1706  Ava Marr                  =  -0.29      129  |   -0.07 1562 |   -0.22 1801 |   +2.70 1225 |  Fresno St.
1707  Molly O'Riordan           =  -0.29      191  |   -0.70 2203 |   +0.41 1084 |   -2.51 1618 |  Dayton
1708  Osadebamwen Igbinedion Om =  -0.30      144  |   -0.57 2054 |   +0.27 1253 |  -11.35 2210 |  Valparaiso
1709  Sarah Owona               =  -0.30      194  |   -0.35 1825 |   +0.06 1487 |   +1.42 1307 |  Chattanooga
1710  Maria Stefancova          =  -0.30       77  |   -1.16 2596 |   +0.86  664 |  -17.48 2533 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Ebony Taylor-Smith        =  -0.30      101  |   +0.42 1101 |   -0.72 2331 |  -11.16 2201 |  Long Beach St.
1712  Georgi Buzzetti           =  -0.30       78  |   +0.16 1360 |   -0.46 2085 |   -4.11 1737 |  North Florida
1713  Erin Rodgers              =  -0.30      121  |   -0.64 2136 |   +0.34 1165 |   -5.60 1837 |  Fla. Atlantic
1714  Avery Waddington          =  -0.30      168  |   +0.80  797 |   -1.10 2628 |  -11.44 2215 |  Montana
1715  Mylea Monahan             =  -0.30      222  |   -0.86 2367 |   +0.56  931 |   -2.18 1600 |  Drake
1716  Alaina Dadzie             =  -0.30       95  |   +1.00  658 |   -1.31 2749 |   +0.02 1432 |  Bucknell
1717  Nina Horvath              =  -0.30       75  |   -0.57 2064 |   +0.27 1255 |   -6.44 1887 |  East Texas A&M
1718  Tatiana Collazo           =  -0.31      100  |   -1.39 2744 |   +1.08  517 |   +4.93 1069 |  UTEP
1719  Mya Cotto                 =  -0.31      167  |   -0.60 2091 |   +0.29 1230 |   -8.78 2053 |  Little Rock
1720  Madilyn Dogs              =  -0.31      147  |   -1.19 2616 |   +0.87  656 |   +2.01 1259 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Kennedy Lee               =  -0.31      158  |   -0.79 2298 |   +0.48 1019 |   +0.54 1390 |  San Diego St.
1722  Aileen Becerril Landeros  =  -0.32       68  |   -0.76 2262 |   +0.44 1051 |   +1.38 1313 |  UIC
1723  Grace Carstensen          =  -0.32      122  |   -1.12 2572 |   +0.80  706 |   -8.07 2009 |  Fla. Atlantic
1724  Sumer Lee                 =  -0.32      104  |   +0.16 1359 |   -0.48 2106 |  -20.00 2654 |  Cal Poly
1725  Paula Pique               =  -0.32      233  |   -0.54 2021 |   +0.22 1316 |   -1.47 1546 |  Cleveland St.
1726  JaKayla Thompson          =  -0.32      102  |   -1.06 2518 |   +0.74  767 |   -7.71 1975 |  Liberty
1727  Joy Madison-Key           =  -0.32      179  |   -0.67 2175 |   +0.35 1149 |   +5.91 1006 |  Louisiana Tech
1728  Olivia Flynn              =  -0.32      136  |   +0.38 1138 |   -0.70 2303 |   -0.58 1476 |  IU Indy
1729  Marya Hudgins             =  -0.32       74  |   -0.34 1816 |   +0.02 1533 |   +3.56 1173 |  West Virginia
1730  Aliyah Duval              =  -0.33      122  |   -0.18 1658 |   -0.15 1726 |  -15.75 2436 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Anaya Karriem             =  -0.33      122  |   -0.42 1899 |   +0.09 1454 |  -14.51 2372 |  N.C. A&T
1732  Sophia LeGoullon          =  -0.33       73  |   -0.73 2234 |   +0.40 1103 |   -3.45 1679 |  William & Mary
1733  Kobi Barnes               =  -0.33      149  |   +0.66  892 |   -1.00 2565 |   -2.17 1599 |  West Ga.
1734  Cameron McNamara          =  -0.34      167  |   -0.35 1820 |   +0.01 1547 |   +2.52 1230 |  Bryant
1735  Stella Mavuanga           =  -0.34      104  |   -0.49 1966 |   +0.15 1393 |   +0.11 1424 |  Xavier
1736  Ariana Meriedy            =  -0.34       97  |   +0.15 1383 |   -0.49 2114 |   -1.15 1523 |  Temple
1737  Keileen Thompson-Edwards  =  -0.34       71  |   -0.82 2329 |   +0.48 1013 |  -23.69 2777 |  N.C. Central
1738  Madison Huhn              =  -0.34       67  |   -0.07 1565 |   -0.27 1862 |  -15.46 2421 |  UTRGV
1739  Adama Badjie Coly         =  -0.34       90  |   -0.70 2213 |   +0.36 1141 |   -9.01 2073 |  FIU
1740  Inés Sotelo Míguez        =  -0.34      315  |   -0.35 1826 |   +0.01 1544 |   -4.58 1772 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Colleena Bryant           =  -0.34      109  |   +1.33  487 |   -1.67 2876 |   -5.50 1833 |  Detroit Mercy
1742  Sophie Nascimento         =  -0.35      158  |   -1.26 2664 |   +0.92  628 |  -12.79 2278 |  Sacred Heart
1743  Zeynep Ozel               =  -0.35      122  |   -0.69 2196 |   +0.34 1157 |   +1.73 1275 |  Dartmouth
1744  Pahlyss Hokianga          =  -0.35       87  |   -0.71 2223 |   +0.36 1137 |   -2.36 1610 |  Portland
1745  Princess Okafor Nweze     =  -0.35       73  |   -0.28 1764 |   -0.07 1639 |   -9.98 2142 |  CSUN
1746  Karis Finley              =  -0.35      135  |   -0.71 2220 |   +0.36 1142 |   -2.03 1588 |  Drake
1747  Casey Vyverman            =  -0.35      158  |   -1.22 2641 |   +0.87  658 |   +0.35 1404 |  Western Mich.
1748  Yahmani McKayle           =  -0.36      252  |   -0.42 1905 |   +0.07 1477 |   -5.22 1815 |  Massachusetts
1749  Kourtney Grossman         =  -0.36       95  |   -0.31 1797 |   -0.05 1610 |   -4.19 1744 |  Eastern Wash.
1750  Aysia Hinton              =  -0.36      123  |   -0.54 2028 |   +0.18 1359 |  -19.07 2614 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Anaya Harris              =  -0.36       99  |   +0.12 1406 |   -0.49 2118 |   -7.39 1957 |  Marshall
1752  Dagny Slomack             =  -0.37      145  |   +0.11 1421 |   -0.48 2104 |   +7.74  887 |  UMBC
1753  Da’Nae Jefferson          =  -0.37       93  |   -0.25 1732 |   -0.12 1698 |   -9.11 2082 |  Northern Colo.
1754  Emily Eadie               =  -0.37      132  |   -0.83 2334 |   +0.46 1033 |   -1.12 1520 |  Princeton
1755  AKEERA.SPARKS             =  -0.37       69  |   -0.86 2365 |   +0.49 1002 |  -10.98 2196 |  Tennessee St.
1756  Maria Anais Rodriguez     =  -0.37      166  |   -0.90 2401 |   +0.53  960 |   +0.41 1397 |  Xavier
1757  Lexi Blue                 =  -0.37      230  |   +0.62  919 |   -1.00 2566 |   +0.35 1403 |  Northwestern
1758  Angel Jones               =  -0.37      171  |   -0.84 2350 |   +0.47 1024 |   -4.99 1800 |  Hofstra
1759  Emma Deste                =  -0.38       93  |   -0.91 2407 |   +0.53  961 |  -18.48 2584 |  North Ala.
1760  Chloe Escanillas          =  -0.38      132  |   +0.40 1119 |   -0.78 2381 |   -6.36 1881 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Preslee Hartsock          =  -0.38      154  |   +0.08 1455 |   -0.46 2088 |  -11.38 2211 |  Oral Roberts
1762  Ella Wigal                =  -0.39       94  |   -1.16 2592 |   +0.77  741 |  -10.05 2148 |  Winthrop
1763  Talia Maxwell             =  -0.39      120  |   +1.02  642 |   -1.41 2781 |   -6.69 1911 |  Cal St. Fullerton
1764  Lanaijha Johnson          =  -0.39      101  |   -0.85 2355 |   +0.46 1031 |   -5.33 1821 |  Sam Houston
1765  Sophia Rampulla           =  -0.39       80  |   +0.53  988 |   -0.92 2499 |   -5.46 1829 |  Milwaukee
1766  Zoli Khalil               =  -0.39      189  |   -0.50 1983 |   +0.11 1433 |   -8.31 2026 |  Towson
1767  Helena Keane              =  -0.39      106  |   -0.59 2085 |   +0.20 1330 |   +1.24 1329 |  Yale
1768  Ari Turla                 =  -0.39       72  |   +0.12 1411 |   -0.51 2147 |   -9.89 2135 |  FGCU
1769  Mason Quinn               =  -0.39      173  |   +0.45 1082 |   -0.84 2433 |   +3.98 1134 |  Boise St.
1770  Olivia Moore              =  -0.39      115  |   +0.24 1271 |   -0.63 2248 |  -13.56 2318 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Olivia Smith              =  -0.39      193  |   -0.42 1896 |   +0.02 1529 |   -2.70 1628 |  IU Indy
1772  Anna Stromberg            =  -0.39       72  |   -0.01 1526 |   -0.38 1991 |   -7.75 1979 |  NIU
1773  Taylah Murtagh            =  -0.40      199  |   -0.37 1844 |   -0.03 1589 |   -2.06 1591 |  Manhattan
1774  Tiani Ellison             =  -0.40       92  |   +0.17 1346 |   -0.57 2198 |   -3.53 1686 |  Central Ark.
1775  Roge'Ne' Hillard          =  -0.40       78  |   -0.94 2432 |   +0.55  942 |  -12.96 2286 |  ULM
1776  Jasmine Nivar             =  -0.40      110  |   -0.41 1893 |   +0.02 1538 |   +8.34  844 |  Florida St.
1777  Jayleen Jones             =  -0.40       70  |   -0.30 1781 |   -0.10 1682 |  -11.67 2229 |  Coppin St.
1778  Aina Grane Torres         =  -0.40      121  |   -1.07 2535 |   +0.67  823 |   -4.52 1765 |  Boston U.
1779  Carmaya Bowman            =  -0.40       93  |   -0.69 2189 |   +0.28 1233 |   -9.93 2140 |  Mercyhurst
1780  Khloe Miller              =  -0.41      102  |   -0.70 2202 |   +0.29 1222 |   -0.95 1508 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Peyton Bradley            =  -0.41      122  |   -0.37 1842 |   -0.04 1598 |   -1.18 1526 |  UAB
1782  Rieyan DeSouze            =  -0.41      113  |   -0.57 2056 |   +0.16 1382 |  +12.06  664 |  Texas A&M
1783  Linda Amaning             =  -0.41      104  |   -0.76 2260 |   +0.35 1151 |   -4.15 1741 |  Central Ark.
1784  Chanel Ndi                =  -0.41       97  |   -0.08 1580 |   -0.32 1929 |   -8.43 2034 |  Col. of Charleston
1785  Kylie Diaz                =  -0.41      111  |   +0.27 1233 |   -0.68 2288 |   -2.05 1589 |  UMass Lowell
1786  Olivia Fleming            =  -0.41      186  |   -0.55 2033 |   +0.14 1402 |   -2.65 1623 |  Lehigh
1787  Avery Gordon              =  -0.41      138  |   +0.16 1370 |   -0.57 2194 |   +3.79 1156 |  Purdue
1788  Alli Carlson              =  -0.42      184  |   -2.00 2945 |   +1.59  251 |   +0.60 1384 |  Western Mich.
1789  Bolanle Yussuf            =  -0.42      108  |   -0.70 2210 |   +0.28 1232 |  +11.20  705 |  BYU
1790  Jada Mills                =  -0.42      115  |   -0.75 2250 |   +0.33 1172 |  -13.16 2297 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Kadidia Toure             =  -0.42       68  |   +0.16 1361 |   -0.58 2205 |   +1.11 1344 |  Wisconsin
1792  Charlotte Tuhy            =  -0.42      117  |   +0.08 1454 |   -0.50 2137 |   -5.68 1842 |  Stanford
1793  Chelsy Singleton          =  -0.42       85  |   -0.22 1703 |   -0.20 1768 |  -15.17 2406 |  A&M-Corpus Christi
1794  Payton Rechlicz           =  -0.42      247  |   -0.15 1623 |   -0.27 1864 |   -3.90 1720 |  Milwaukee
1795  Faith McCallop            =  -0.42       88  |   -0.01 1521 |   -0.41 2026 |   -6.50 1891 |  Central Ark.
1796  Zahra King                =  -0.42      205  |   -0.74 2247 |   +0.32 1187 |   +6.43  968 |  SMU
1797  Kelyn Johnson             =  -0.42       77  |   -0.65 2148 |   +0.23 1300 |  -17.45 2531 |  Evansville
1798  Sydney Mobley             =  -0.43      115  |   -0.14 1621 |   -0.28 1870 |  +12.03  665 |  Ohio St.
1799  Sienna Wolfe              =  -0.43       98  |   +0.91  722 |   -1.34 2758 |  -11.40 2212 |  Wofford
1800  Shariah Baynes            =  -0.43      146  |   -0.15 1624 |   -0.28 1867 |   +3.97 1137 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Taia McMechan             =  -0.43       89  |   -0.24 1719 |   -0.19 1765 |  -11.23 2204 |  Sacred Heart
1802  Addison Godby             =  -0.43      169  |   -1.02 2492 |   +0.59  900 |  -14.59 2376 |  Stetson
1803  Payton Dulin              =  -0.43      143  |   -0.12 1610 |   -0.31 1906 |   -8.50 2039 |  Quinnipiac
1804  Delilah Soltys            =  -0.44      202  |   -0.74 2245 |   +0.31 1207 |   +1.00 1354 |  James Madison
1805  Eunicia Salgado           =  -0.44      260  |   +0.02 1503 |   -0.45 2075 |   +1.91 1266 |  Boston College
1806  Ella Wickstrom            =  -0.44      149  |   -0.24 1725 |   -0.20 1767 |   -5.18 1814 |  Buffalo
1807  Jarahle Daniels           =  -0.44      187  |   -0.79 2294 |   +0.35 1150 |   -1.15 1524 |  Bethune-Cookman
1808  Katarina Knezevic         =  -0.44       77  |   -0.85 2352 |   +0.40 1091 |   +4.85 1072 |  VCU
1809  Shy Hawkins               =  -0.45       65  |   -0.78 2289 |   +0.34 1166 |   +6.60  961 |  Syracuse
1810  Danielle Cameron          =  -0.45      178  |   -0.02 1529 |   -0.43 2050 |   -0.88 1501 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Nal'La Bennett            =  -0.45      157  |   -1.01 2477 |   +0.55  933 |   -7.83 1984 |  Longwood
1812  Aliya McIver              =  -0.45      181  |   -1.26 2660 |   +0.81  701 |   -5.27 1818 |  Rider
1813  Lianna Baxter             =  -0.45      104  |   -0.52 1999 |   +0.06 1480 |   -6.10 1867 |  Oakland
1814  Princess Moody            =  -0.46      265  |   -1.43 2765 |   +0.98  584 |   -2.12 1596 |  Providence
1815  Katlin Kangur             =  -0.46       65  |   -0.28 1755 |   -0.18 1751 |   -4.95 1798 |  Idaho
1816  Tylissa Henderson         =  -0.46      114  |   +0.45 1073 |   -0.91 2496 |   -8.12 2013 |  Grambling
1817  Mya Hamilton              =  -0.46       91  |   -0.11 1598 |   -0.35 1960 |   -7.97 2000 |  Winthrop
1818  Amaya Redd                =  -0.46       87  |   -0.68 2184 |   +0.22 1319 |   -9.69 2120 |  Tennessee Tech
1819  Jazmyne Jackson           =  -0.46      215  |   +0.42 1097 |   -0.89 2474 |   -3.31 1672 |  Louisiana
1820  Kendall Sneed             =  -0.46      106  |   -0.63 2119 |   +0.16 1374 |   -8.40 2029 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Kenley McCarn             =  -0.47      270  |   +0.17 1351 |   -0.63 2250 |  -11.78 2238 |  Belmont
1822  Elizabeth Lavoie          =  -0.47       93  |   +0.00 1513 |   -0.47 2097 |   -0.71 1487 |  New Hampshire
1823  Isabella Ragone           =  -0.47       71  |   -0.01 1522 |   -0.45 2077 |  +14.60  555 |  Notre Dame
1824  LAKIARA ALEXANDER         =  -0.47      183  |   +0.26 1246 |   -0.72 2335 |  -12.07 2246 |  Tennessee St.
1825  Kennedy Holman            =  -0.47       84  |   -1.22 2634 |   +0.75  757 |   +3.49 1178 |  Oregon
1826  Claudia Fiel              =  -0.47      149  |   -1.10 2557 |   +0.63  862 |   -1.99 1585 |  Iona
1827  Emma Hart                 =  -0.47      103  |   -0.92 2420 |   +0.45 1042 |  -18.06 2562 |  Denver
1828  Liv Yergensen             =  -0.47      105  |   -1.10 2560 |   +0.63  861 |  -10.36 2163 |  Pacific
1829  Lana Korićanac            =  -0.47       68  |   -0.32 1798 |   -0.15 1733 |   -9.45 2100 |  Eastern Ill.
1830  Bailey Breen              =  -0.47       85  |   -0.47 1952 |   -0.00 1557 |   -9.84 2129 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Brynna Pukis              =  -0.47       85  |   -0.85 2359 |   +0.38 1122 |   -3.95 1724 |  Idaho
1832  Mia Broom                 =  -0.47      257  |   +0.54  978 |   -1.01 2575 |   -2.96 1647 |  Columbia
1833  Molly Mescall             =  -0.47      101  |   -1.11 2568 |   +0.64  855 |   -7.20 1943 |  Canisius
1834  Madison Hall              =  -0.47       85  |   +0.33 1163 |   -0.81 2405 |   -4.20 1745 |  Vermont
1835  Carsyn Swaney             =  -0.48      160  |   -0.31 1789 |   -0.17 1743 |   -6.60 1901 |  Middle Tenn.
1836  Zoe Shanahan              =  -0.48       69  |   -0.37 1845 |   -0.11 1688 |   -5.96 1859 |  Pepperdine
1837  Anna Habra                =  -0.48      183  |   -0.97 2450 |   +0.49 1001 |  -18.24 2571 |  Eastern Mich.
1838  Kaylin Jackson            =  -0.48      120  |   -1.38 2739 |   +0.90  638 |   +6.04  997 |  SMU
1839  Jade Brown                =  -0.49       85  |   -1.07 2529 |   +0.58  905 |   -6.94 1931 |  Omaha
1840  Audreonia Benson          =  -0.49      132  |   -1.89 2921 |   +1.40  321 |   -2.79 1634 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Ayianna Johnson           =  -0.49      123  |   -0.51 1996 |   +0.02 1531 |   +8.36  842 |  Arkansas
1842  Kailey Starks             =  -0.49      171  |   -0.63 2122 |   +0.14 1401 |   -0.46 1467 |  Western Mich.
1843  Cora Olsen                =  -0.49      147  |   -0.82 2332 |   +0.33 1171 |   -6.40 1883 |  Omaha
1844  Genevive Wedemeyer        =  -0.49      147  |   -0.62 2114 |   +0.13 1405 |   +1.86 1268 |  Bryant
1845  Aoibhe Gormley            =  -0.50      145  |   -0.01 1520 |   -0.48 2112 |   -4.22 1747 |  Boston U.
1846  Rezia Castillo            =  -0.50      184  |   -0.25 1731 |   -0.25 1839 |   -6.94 1932 |  East Texas A&M
1847  Sahnya Jah                =  -0.50      148  |   -0.54 2020 |   +0.04 1512 |   -4.88 1795 |  Cincinnati
1848  Senoj Jones               =  -0.50      172  |   -1.11 2562 |   +0.61  888 |   -9.01 2074 |  Little Rock
1849  Noa Lopez Tallon          =  -0.50      161  |   +0.23 1283 |   -0.73 2339 |   -3.61 1694 |  UAlbany
1850  Jaida Mcdonald            =  -0.50      109  |   -1.06 2522 |   +0.56  925 |   -6.23 1874 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Maria Serrano             =  -0.50       89  |   -0.43 1920 |   -0.07 1647 |  -20.58 2677 |  Evansville
1852  Crystal Hardy             =  -0.51       82  |   -0.85 2353 |   +0.34 1164 |  -16.65 2491 |  N.C. A&T
1853  Anna Bassett              =  -0.51      146  |   -0.20 1681 |   -0.31 1911 |   -1.83 1576 |  UC Davis
1854  Mildred Dibua             =  -0.51      129  |   -0.76 2267 |   +0.25 1270 |   -6.25 1876 |  East Carolina
1855  Vivian Onugha             =  -0.51      126  |   -0.91 2408 |   +0.40 1100 |   -8.28 2022 |  Fla. Atlantic
1856  Rita Gomes                =  -0.51       94  |   +0.18 1341 |   -0.69 2297 |   -7.64 1970 |  Milwaukee
1857  Kirston Verhulst          =  -0.51      198  |   -0.50 1979 |   -0.02 1576 |   -7.67 1973 |  Middle Tenn.
1858  Hildur Gunnsteinsdóttir   =  -0.51      110  |   -0.38 1852 |   -0.13 1709 |   -3.73 1705 |  Boston U.
1859  Nia Coleman               =  -0.51      216  |   +0.20 1320 |   -0.71 2324 |  -11.88 2242 |  West Florida
1860  Haley Poser               =  -0.52      208  |   -0.42 1906 |   -0.09 1667 |   -6.59 1900 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Maya Thompson             =  -0.52       87  |   +1.51  411 |   -2.02 2967 |   -9.04 2077 |  New Mexico
1862  Peyton Jones              =  -0.52      181  |   +0.18 1338 |   -0.70 2316 |   +7.58  899 |  Utah
1863  Lucy Hood                 =  -0.53      109  |   +0.36 1148 |   -0.88 2466 |   +1.62 1284 |  ETSU
1864  Emmanuelle Kaldjob        =  -0.53       97  |   -0.72 2229 |   +0.19 1348 |  -15.74 2435 |  Chicago St.
1865  Alex Newson               =  -0.53      163  |   -0.02 1531 |   -0.51 2142 |   +3.90 1147 |  Rhode Island
1866  Jaelynn Housey            =  -0.53      209  |   -0.65 2152 |   +0.12 1424 |   -6.63 1907 |  Fla. Atlantic
1867  Nicole Melious            =  -0.54      266  |   +0.70  863 |   -1.24 2712 |   -0.98 1511 |  Siena
1868  Grace Knutson             =  -0.54       71  |   -0.52 2002 |   -0.02 1580 |   -6.69 1912 |  Drake
1869  Tegan Young               =  -0.54      122  |   -0.13 1611 |   -0.41 2028 |   -3.65 1699 |  UC Davis
1870  Molly Joyce               =  -0.54      225  |   -0.39 1862 |   -0.15 1729 |   +2.07 1254 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Francesca Schiro          =  -0.54      252  |   -0.51 1990 |   -0.04 1603 |   -2.39 1612 |  Siena
1872  Siena Guttadauro          =  -0.54      124  |   +0.48 1047 |   -1.02 2581 |   -2.90 1643 |  Weber St.
1873  Taelar Felton             =  -0.56       92  |   -0.17 1654 |   -0.38 1998 |  -27.80 2869 |  Southern U.
1874  Lilli Barnes              =  -0.56      224  |   +0.70  866 |   -1.25 2715 |  -10.15 2154 |  Ball St.
1875  Allison Schwertner        =  -0.56      110  |   +0.30 1201 |   -0.86 2451 |   -4.36 1754 |  Boston U.
1876  Markayla Holland          =  -0.56      245  |   -1.00 2471 |   +0.44 1053 |   -3.85 1714 |  Ga. Southern
1877  Allie Roden               =  -0.56       73  |   +0.32 1177 |   -0.88 2470 |   +1.10 1346 |  Colorado St.
1878  Izzy Pugh                 =  -0.56      171  |   +0.49 1028 |   -1.06 2599 |   -5.16 1810 |  Milwaukee
1879  MELONEY.THAMES            =  -0.56      136  |   +0.14 1389 |   -0.71 2321 |   +6.25  981 |  Southern Miss.
1880  Mary Gibbons              =  -0.56      173  |   -0.61 2102 |   +0.05 1502 |   -8.11 2012 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Amy Jakpa                 =  -0.57       91  |   -0.77 2277 |   +0.21 1328 |   -7.27 1953 |  UNC Greensboro
1882  Savannah Scott            =  -0.57       92  |   -0.04 1548 |   -0.53 2163 |   +1.36 1316 |  Auburn
1883  Elyse Mitchell            =  -0.57      101  |   -0.76 2266 |   +0.19 1346 |  -13.18 2298 |  CSU Bakersfield
1884  Kelian Cedano             =  -0.57      138  |   +0.32 1175 |   -0.89 2479 |   -6.79 1922 |  Hofstra
1885  Da'Brya Clark             =  -0.57      157  |   +0.26 1248 |   -0.83 2424 |   -5.41 1825 |  Charlotte
1886  Shyla Montgomery          =  -0.58      237  |   -1.41 2756 |   +0.84  679 |   +0.03 1431 |  UAlbany
1887  Ali'a Matavao             =  -0.58       84  |   -1.20 2628 |   +0.62  874 |   +3.18 1196 |  LMU (CA)
1888  Antil Snoddy              =  -0.58       94  |   -0.56 2050 |   -0.02 1585 |   +1.50 1296 |  Missouri St.
1889  Aikaterini Sotiria Yfanto =  -0.58       64  |   -0.32 1804 |   -0.26 1846 |  -16.02 2459 |  Georgia St.
1890  Mikaylah Manley           =  -0.59       84  |   -0.07 1563 |   -0.52 2157 |   -6.68 1909 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Hannah Robbins            =  -0.59      122  |   +0.48 1051 |   -1.06 2604 |   -1.31 1536 |  Weber St.
1892  Ava Card                  =  -0.59      107  |   +0.19 1331 |   -0.78 2382 |   +0.42 1396 |  Chattanooga
1893  Alisha Murray             =  -0.59      126  |   -1.16 2597 |   +0.57  920 |   -6.51 1893 |  Alabama A&M
1894  Emily Bratton             =  -0.59      114  |   -0.04 1545 |   -0.55 2183 |   -7.80 1983 |  Marshall
1895  Danni Scully              =  -0.59       67  |   -0.10 1587 |   -0.50 2132 |   -3.89 1717 |  Ohio
1896  Allie Daniels             =  -0.59      141  |   +0.51 1013 |   -1.10 2623 |  -17.65 2546 |  Wright St.
1897  Kendall Barnes            =  -0.59       99  |   -0.15 1630 |   -0.44 2066 |   -6.50 1892 |  Milwaukee
1898  Chania Price              =  -0.59      159  |   +0.20 1325 |   -0.79 2397 |   +5.01 1063 |  North Texas
1899  Lina Falk                 =  -0.60      158  |   -1.18 2611 |   +0.59  902 |   -3.70 1702 |  Pepperdine
1900  Sarah Taub                =  -0.60       78  |   -1.48 2788 |   +0.88  653 |  -16.87 2502 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Klarissa Goode            =  -0.60       83  |   +0.22 1288 |   -0.82 2415 |   -4.56 1771 |  Binghamton
1902  Adriana Blazquez          =  -0.60      166  |   -0.57 2060 |   -0.03 1595 |   -2.76 1631 |  SIUE
1903  Brianna Hill              =  -0.60       80  |   -1.20 2624 |   +0.59  895 |  -17.49 2535 |  Chicago St.
1904  Ellie Taylor              =  -0.60       65  |   -0.41 1888 |   -0.19 1764 |  -13.63 2321 |  Utah Tech
1905  Laia Crespin Pastor       =  -0.60      170  |   -0.22 1696 |   -0.39 2000 |   +0.60 1385 |  VCU
1906  Aniya Hubbard             =  -0.60      234  |   -0.22 1701 |   -0.38 1992 |  -10.51 2168 |  Troy
1907  Kayla Martin              =  -0.60      104  |   -1.41 2753 |   +0.81  703 |   -9.92 2138 |  Gardner-Webb
1908  Keelie O'Hollaren         =  -0.60      232  |   -0.70 2214 |   +0.10 1444 |   +1.01 1352 |  Air Force
1909  Cire Worley               =  -0.61      181  |   -1.16 2590 |   +0.55  938 |   -8.32 2027 |  Norfolk St.
1910  Naia Tanuvasa             =  -0.61      129  |   -0.93 2422 |   +0.32 1197 |   -6.14 1869 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Tayla Barros              =  -0.61      163  |   -0.91 2406 |   +0.30 1217 |  -10.92 2191 |  Troy
1912  Isobel Bunyan             =  -0.61       72  |   -0.86 2370 |   +0.25 1271 |  -12.81 2279 |  Montana St.
1913  Aminata Sowe              =  -0.61      236  |   -0.32 1805 |   -0.29 1880 |   -2.98 1650 |  Louisiana
1914  Maia Rhay                 =  -0.61       64  |   -0.28 1759 |   -0.34 1942 |  -11.16 2200 |  Utah Tech
1915  Katie Duncan              =  -0.62      142  |   -0.18 1662 |   -0.43 2060 |   -7.58 1967 |  New Mexico
1916  Vera Söderblom            =  -0.62      105  |   -0.64 2134 |   +0.02 1524 |   -9.31 2089 |  USC Upstate
1917  Mirembe Twehamye Montanan =  -0.62      180  |   +0.69  874 |   -1.31 2747 |  -16.42 2481 |  Utah St.
1918  Maddie Moody              =  -0.62      121  |   +0.52 1002 |   -1.13 2649 |   -7.90 1992 |  Marshall
1919  Jocelyne Grier            =  -0.62      317  |   -0.43 1911 |   -0.19 1758 |   +1.94 1262 |  Boston College
1920  Amandine Amorich          =  -0.62      122  |   -0.21 1685 |   -0.41 2033 |   -2.82 1638 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Leah Middleton            =  -0.62      206  |   +0.15 1376 |   -0.77 2375 |   -5.54 1834 |  NIU
1922  Rylie Whitehair           =  -0.62      101  |   +0.56  961 |   -1.18 2674 |  -15.83 2444 |  UTRGV
1923  Marley Long               =  -0.62      125  |   -0.09 1582 |   -0.54 2171 |   -3.51 1685 |  William & Mary
1924  Olivia Brown              =  -0.62      163  |   -0.10 1592 |   -0.52 2160 |  -17.64 2545 |  Wright St.
1925  Sira Diarra               =  -0.63       79  |   -0.82 2321 |   +0.19 1350 |   -1.77 1568 |  Robert Morris
1926  Lexi Carlsen              =  -0.63      151  |   +0.31 1183 |   -0.94 2521 |   -5.17 1812 |  Drake
1927  Desireck Nieves           =  -0.63      218  |   -1.01 2486 |   +0.38 1118 |  -15.39 2415 |  Stetson
1928  Kasey Bretones            =  -0.63      198  |   +0.23 1281 |   -0.86 2449 |   -6.84 1924 |  Marist
1929  Charia Smith              =  -0.63      225  |   +0.48 1043 |   -1.12 2637 |   -5.16 1809 |  Bradley
1930  Elizabeth Gentry          =  -0.64      158  |   -1.64 2854 |   +1.00  576 |   -7.16 1941 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  London Harvey             =  -0.64      119  |   -1.09 2543 |   +0.45 1048 |   -8.43 2035 |  Longwood
1932  Dresha Moore              =  -0.64      146  |   -0.39 1866 |   -0.25 1832 |  -13.93 2340 |  CSU Bakersfield
1933  Na-kyah Williams          =  -0.64      161  |   -1.12 2574 |   +0.48 1014 |   -7.93 1995 |  Central Conn. St.
1934  Kate Holmquist            =  -0.64       70  |   -0.79 2293 |   +0.15 1392 |  -14.63 2379 |  Montana
1935  Tyra Robinson             =  -0.64      109  |   -0.71 2221 |   +0.07 1471 |   -2.56 1619 |  SIUE
1936  Keke Butler               =  -0.64      151  |   -1.09 2551 |   +0.45 1041 |   -8.08 2010 |  Fla. Atlantic
1937  Noelia Mourino            =  -0.64       95  |   -0.41 1884 |   -0.24 1821 |   +1.40 1310 |  San Francisco
1938  Ella Kreuzer              =  -0.65      189  |   +0.08 1451 |   -0.73 2342 |   -2.94 1646 |  Bucknell
1939  Averie Harding            =  -0.65      141  |   -0.37 1838 |   -0.28 1869 |   -0.38 1458 |  New Hampshire
1940  Kaitlin Cassidy           =  -0.65       97  |   +0.36 1146 |   -1.01 2573 |   -4.13 1739 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Jovana Spasovski          =  -0.65       96  |   -0.74 2240 |   +0.09 1451 |  -16.31 2476 |  Tarleton St.
1942  Ava Markowski             =  -0.66      126  |   -0.65 2151 |   -0.00 1565 |   -8.06 2008 |  Omaha
1943  Grace Sundback            =  -0.66      103  |   -0.95 2436 |   +0.29 1228 |   -6.43 1886 |  Siena
1944  Mya Skoff                 =  -0.66      192  |   +0.48 1044 |   -1.14 2654 |   -7.29 1954 |  Omaha
1945  Emilie Beggs              =  -0.66       76  |   +0.33 1168 |   -0.99 2558 |   -0.46 1469 |  San Francisco
1946  Mia Hammonds              =  -0.67      174  |   -0.41 1891 |   -0.26 1843 |   -1.03 1515 |  UTSA
1947  Kristina Rakotobe         =  -0.67      149  |   -0.37 1846 |   -0.29 1882 |   -2.98 1651 |  UNC Greensboro
1948  Brooklyn Vaughn           =  -0.67      205  |   +0.31 1185 |   -0.98 2553 |   -6.25 1877 |  Loyola Chicago
1949  Genesis Harris            =  -0.67      127  |   -1.02 2489 |   +0.35 1152 |  -14.02 2345 |  Tennessee St.
1950  Comari Mitchell           =  -0.67       86  |   -1.26 2659 |   +0.59  898 |   -6.26 1879 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Tristan Rickenbacker      =  -0.67      111  |   -0.61 2094 |   -0.07 1638 |   -9.34 2090 |  East Carolina
1952  Skyler Walker             =  -0.67      115  |   -1.15 2589 |   +0.48 1011 |  -15.96 2454 |  Stonehill
1953  Kiyah Lewis               =  -0.67       68  |   -0.29 1773 |   -0.38 1997 |   -7.24 1949 |  Ga. Southern
1954  Makayla Minshall          =  -0.68      131  |   -0.19 1679 |   -0.48 2111 |  -15.76 2439 |  Queens (NC)
1955  Tatum Brown               =  -0.68      138  |   +0.30 1206 |   -0.98 2554 |   -7.84 1986 |  Jacksonville
1956  Kimora Berry              =  -0.68       66  |   -0.16 1641 |   -0.52 2156 |  -20.00 2655 |  Niagara
1957  McKenna Johnson           =  -0.69       89  |   -0.74 2246 |   +0.06 1488 |   -6.70 1917 |  North Dakota St.
1958  Taylor Derkack            =  -0.69      113  |   -0.03 1543 |   -0.65 2269 |   -8.42 2032 |  Massachusetts
1959  Avani Tella               =  -0.69      104  |   -1.50 2803 |   +0.81  698 |   -4.52 1764 |  Mercer
1960  Fabiana Poindujour        =  -0.69      163  |   -0.16 1640 |   -0.53 2164 |  -10.75 2177 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Mya Kone                  =  -0.69      231  |   -0.96 2442 |   +0.27 1262 |   -6.23 1875 |  Middle Tenn.
1962  Charlotte Abraham         =  -0.69      164  |   -0.39 1861 |   -0.30 1898 |   -9.78 2125 |  Washington St.
1963  Alex Pirog                =  -0.69       90  |   -0.49 1973 |   -0.20 1775 |  -11.45 2216 |  Northern Colo.
1964  Lea Vukic                 =  -0.70      124  |   -1.26 2662 |   +0.57  921 |   +1.34 1319 |  Yale
1965  Teriyah McFadden          =  -0.70      187  |   -1.69 2877 |   +0.99  577 |  -16.62 2490 |  LIU
1966  Neso Anisiobi             =  -0.70      141  |   +0.25 1256 |   -0.95 2526 |  -11.62 2225 |  Little Rock
1967  Terren Coffil             =  -0.70      163  |   +0.31 1195 |   -1.01 2572 |  -10.09 2150 |  South Alabama
1968  Amany Lopez               =  -0.70       80  |   -0.63 2120 |   -0.07 1652 |  -14.30 2362 |  UNC Asheville
1969  Lexi Carnegie             =  -0.71       84  |   -0.27 1745 |   -0.44 2062 |   +0.21 1419 |  Monmouth
1970  Jessie Joaquim            =  -0.71      187  |   -0.95 2434 |   +0.24 1280 |   -9.71 2121 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Ruth Banjoko              =  -0.71      142  |   +0.21 1310 |   -0.91 2495 |  -17.18 2512 |  Ark.-Pine Bluff
1972  Maeva Fotsa               =  -0.71       65  |   -0.01 1525 |   -0.69 2301 |   -6.90 1929 |  Robert Morris
1973  Nora Arozena              =  -0.71       72  |   -1.29 2676 |   +0.58  910 |   -4.73 1781 |  Boston College
1974  Nuria Ausaverri           =  -0.71      103  |   +0.17 1347 |   -0.88 2467 |   -0.70 1486 |  Boston College
1975  Shelcie LeBlanc           =  -0.72      101  |   -0.70 2207 |   -0.02 1579 |   -7.21 1944 |  Nicholls
1976  Grace Hintz               =  -0.72      130  |   +0.92  716 |   -1.64 2870 |   -3.63 1697 |  Weber St.
1977  Malaya Jones              =  -0.72      262  |   -1.25 2653 |   +0.53  958 |   -3.16 1664 |  Louisiana
1978  Rubi Gray                 =  -0.72      119  |   -0.25 1736 |   -0.47 2094 |   +1.32 1322 |  Fresno St.
1979  Belle Bramer              =  -0.72       78  |   -0.32 1799 |   -0.40 2022 |  -10.70 2174 |  Lehigh
1980  Mary-Kate Tshibuabua      =  -0.72      204  |   +0.21 1298 |   -0.94 2516 |   -0.44 1465 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Ella Wedin                =  -0.72       82  |   -0.72 2232 |   -0.00 1561 |   -9.35 2091 |  Saint Mary's (CA)
1982  Karson Martin             =  -0.72      238  |   +0.13 1405 |   -0.85 2440 |   -9.45 2099 |  Tennessee Tech
1983  Abbie Boutilier           =  -0.72      171  |   -1.85 2914 |   +1.13  491 |  -16.14 2465 |  Eastern Ill.
1984  Anilys Rolon              =  -0.72      171  |   -0.69 2198 |   -0.03 1596 |   -5.72 1843 |  Col. of Charleston
1985  SAMIAH.PUCKETT            =  -0.73       76  |   -0.75 2253 |   +0.02 1532 |   -8.74 2051 |  South Carolina St.
1986  Elauni Bennett            =  -0.73      189  |   -0.36 1832 |   -0.37 1979 |   -9.54 2108 |  Kansas City
1987  Breah Franks              =  -0.73       74  |   -0.61 2095 |   -0.12 1701 |  -13.21 2300 |  Queens (NC)
1988  Angelina Nice             =  -0.73      187  |   -0.76 2268 |   +0.03 1517 |   -8.17 2019 |  Radford
1989  Taylor Ross               =  -0.74      121  |   +0.47 1054 |   -1.21 2697 |   -3.53 1687 |  UTSA
1990  Laila Abdurraqib          =  -0.74      139  |   +0.48 1042 |   -1.22 2706 |   -8.09 2011 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  MG Talle                  =  -0.74      178  |   -0.96 2441 |   +0.21 1320 |   -3.67 1700 |  Dayton
1992  Lena Walz                 =  -0.74      192  |   -0.50 1980 |   -0.25 1838 |   -9.04 2078 |  Mercyhurst
1993  ALEX.CROUSE               =  -0.75       93  |   -0.45 1938 |   -0.30 1886 |  -15.58 2425 |  SFA
1994  Cam Ward                  =  -0.75      145  |   +0.43 1095 |   -1.18 2673 |   -9.64 2116 |  Jacksonville St.
1995  Mylie Wilkison            =  -0.75       66  |   +0.34 1159 |   -1.09 2614 |   -6.52 1894 |  IU Indy
1996  Tiarna Chambers-Desmond   =  -0.75      110  |   -0.77 2275 |   +0.02 1530 |   -4.77 1786 |  UNC Greensboro
1997  Allison Clarke            =  -0.75      164  |   +1.11  592 |   -1.87 2939 |   +6.32  978 |  LMU (CA)
1998  Maria Messling            =  -0.75      112  |   -0.62 2112 |   -0.13 1706 |   -4.09 1735 |  Western Ill.
1999  Bailey Tabeling           =  -0.75      128  |   -0.27 1749 |   -0.48 2109 |   -3.46 1681 |  Ohio
2000  Olivia Grgicevich Lassey  =  -0.75      173  |   -0.75 2248 |   -0.01 1566 |   -3.89 1718 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Briana Rivera             =  -0.75      220  |   -0.77 2274 |   +0.02 1536 |  -12.35 2259 |  Samford
2002  Jayla Hearp               =  -0.75      123  |   -0.31 1795 |   -0.44 2065 |   -9.41 2097 |  East Carolina
2003  Gracie Gallegos           =  -0.76      187  |   -0.65 2147 |   -0.11 1689 |   -1.31 1534 |  UC Irvine
2004  KK Brodie                 =  -0.76      184  |   -0.80 2305 |   +0.04 1506 |  -13.72 2327 |  Belmont
2005  Mimi Moon                 =  -0.76       75  |   -0.45 1933 |   -0.31 1904 |  -12.72 2276 |  Cal St. Fullerton
2006  Da'Naya Ross              =  -0.76      169  |   +0.36 1144 |   -1.12 2638 |  -10.21 2156 |  Grambling
2007  Sophia Loden              =  -0.76      139  |   -0.39 1868 |   -0.36 1971 |  -11.73 2234 |  Southern Ind.
2008  Olivia Tredrea            =  -0.76       72  |   +0.01 1506 |   -0.77 2370 |  -15.66 2430 |  North Ala.
2009  Christina Liggio          =  -0.76      102  |   -0.45 1930 |   -0.31 1917 |   -7.98 2001 |  Navy
2010  Asianae Nicholson         =  -0.76      130  |   -0.72 2230 |   -0.04 1606 |  -15.61 2426 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Otaifo Esenabhalu         =  -0.76      124  |   -0.31 1790 |   -0.45 2078 |   +4.65 1088 |  North Texas
2012  Alex Covill               =  -0.76      136  |   -0.61 2104 |   -0.15 1728 |  -12.07 2247 |  Washington St.
2013  Jermesha Frierson         =  -0.77      195  |   -1.07 2533 |   +0.31 1211 |   -2.49 1616 |  Arkansas St.
2014  Cherish Haywood           =  -0.77      134  |   -0.26 1743 |   -0.50 2138 |   -7.35 1955 |  Radford
2015  Olivia Kulyk              =  -0.77      114  |   -0.53 2018 |   -0.24 1818 |  -10.80 2179 |  Fordham
2016  Cristina Osazuwa          =  -0.77       85  |   -0.54 2030 |   -0.23 1805 |   +0.88 1366 |  Kansas St.
2017  Kayla Cleaveland          =  -0.77      260  |   -0.62 2110 |   -0.15 1730 |   -4.14 1740 |  Ga. Southern
2018  Madison Ohm               =  -0.78      225  |   -0.08 1574 |   -0.70 2309 |   -7.41 1960 |  Marist
2019  Mya Nicholson             =  -0.78      116  |   -0.93 2425 |   +0.16 1385 |  -14.02 2344 |  UNI
2020  Noelle Anthon             =  -0.78       76  |   -0.68 2180 |   -0.10 1678 |   -0.59 1477 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Amelia Raidaveta          =  -0.78       70  |   -0.49 1972 |   -0.28 1873 |  -12.70 2275 |  Nevada
2022  Kira-May Filemu           =  -0.78      123  |   -0.80 2306 |   +0.02 1528 |  -10.14 2153 |  CSUN
2023  Ada Anamekwe              =  -0.78      179  |   -0.97 2453 |   +0.20 1341 |   -3.89 1719 |  Mercer
2024  Savannah Robinson-Holmes  =  -0.78      137  |   -1.01 2474 |   +0.22 1302 |   -3.39 1676 |  UNC Greensboro
2025  Rissi Smith               =  -0.79       87  |   +0.11 1426 |   -0.90 2482 |  -18.46 2583 |  Stonehill
2026  Maya Woodson              =  -0.79      127  |   -1.06 2523 |   +0.27 1252 |  -13.27 2305 |  Hampton
2027  Aeris Macon               =  -0.80      102  |   -0.43 1912 |   -0.37 1974 |   -9.75 2123 |  Grambling
2028  Chikae Desdunes           =  -0.80      111  |   -1.29 2675 |   +0.49  998 |   +5.71 1016 |  Rutgers
2029  Evelini Smith             =  -0.80      114  |   +0.96  682 |   -1.76 2905 |   -3.60 1690 |  Oregon St.
2030  Mame Kane                 =  -0.80      110  |   -1.00 2467 |   +0.20 1338 |  -29.39 2902 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Gabriella Morales         =  -0.80      113  |   -0.48 1962 |   -0.32 1925 |  -10.96 2193 |  Jacksonville St.
2032  Viktoria Ranisavljevic    =  -0.80      135  |   -0.69 2195 |   -0.11 1692 |   -3.34 1674 |  UAB
2033  Jamiria Jones             =  -0.80      180  |   -0.79 2299 |   -0.01 1572 |   -4.66 1777 |  Ga. Southern
2034  Eva Love                  =  -0.80      108  |   -0.70 2200 |   -0.11 1690 |   -0.90 1502 |  Air Force
2035  Nadia Bernard             =  -0.81       78  |   -0.10 1595 |   -0.70 2313 |  -12.23 2254 |  CSUN
2036  Jasmine Davis             =  -0.81      176  |   -0.87 2371 |   +0.06 1491 |  -15.81 2441 |  Ark.-Pine Bluff
2037  Mariah Sain               =  -0.81      206  |   -0.01 1519 |   -0.80 2401 |   -5.62 1838 |  Charlotte
2038  Emory Klatt               =  -0.81      161  |   +0.41 1107 |   -1.22 2705 |   -7.84 1985 |  Kent St.
2039  Alexa Washington          =  -0.81      152  |   -0.22 1699 |   -0.60 2223 |   -4.18 1742 |  North Florida
2040  Sini Luukkonen            =  -0.82      175  |   -0.14 1620 |   -0.67 2283 |   -6.61 1903 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Morgan Borgstadt          =  -0.82      165  |   -1.55 2827 |   +0.73  771 |  -13.23 2302 |  UIW
2042  Addison Rhodes            =  -0.82      139  |   -0.45 1931 |   -0.37 1980 |   -3.29 1669 |  Fairfield
2043  Abigail Holtman           =  -0.82      180  |   -0.70 2204 |   -0.12 1699 |   -4.30 1753 |  Mercer
2044  Karolina Ulan             =  -0.82       71  |   -0.36 1830 |   -0.46 2083 |  -13.48 2312 |  Arizona
2045  Caydence Hadley           =  -0.82      215  |   +0.15 1374 |   -0.97 2547 |   -2.62 1622 |  Siena
2046  Aiyanna Culver            =  -0.82       76  |   -0.19 1678 |   -0.62 2242 |  -12.17 2249 |  ULM
2047  Kaylen Reed               =  -0.82      185  |   -0.39 1860 |   -0.43 2055 |   -3.28 1667 |  Western Ill.
2048  Elyse MacDonough          =  -0.82      162  |   -0.32 1801 |   -0.50 2136 |   -0.74 1493 |  St. Bonaventure
2049  Lea Bartelme              =  -0.82      108  |   -0.44 1922 |   -0.38 1994 |   +6.42  970 |  Maryland
2050  Ashley Chea               =  -0.82      240  |   -0.09 1586 |   -0.73 2338 |   -0.47 1470 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Lexi Sepulveda            =  -0.82      116  |   -1.11 2564 |   +0.29 1231 |   -9.81 2127 |  Southern Ind.
2052  Millie Perry              =  -0.82       67  |   -0.26 1739 |   -0.56 2191 |  -13.26 2304 |  Rider
2053  Anistan Leu               =  -0.83       84  |   -0.23 1708 |   -0.60 2224 |   -9.99 2143 |  Omaha
2054  Ana Zesati                =  -0.83      105  |   -0.63 2124 |   -0.20 1766 |   -4.97 1799 |  Manhattan
2055  Dianna Blake              =  -0.83       99  |   -0.97 2446 |   +0.14 1400 |  -26.39 2844 |  N.C. Central
2056  Asa Wolfram               =  -0.83       99  |   -1.23 2645 |   +0.40 1093 |   -3.63 1698 |  Idaho St.
2057  Nia Chima                 =  -0.83      151  |   -0.77 2276 |   -0.06 1624 |   -1.66 1558 |  UMass Lowell
2058  Sophia Dignadice          =  -0.83       91  |   +0.38 1139 |   -1.21 2696 |  -12.34 2256 |  CSUN
2059  Demya Porter              =  -0.84       95  |   -0.48 1957 |   -0.36 1966 |  -24.70 2803 |  Southern U.
2060  Laia Izquierdo Altimira   =  -0.84      114  |   -1.33 2705 |   +0.49  997 |   -5.33 1820 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Dylande Innocent          =  -0.84       89  |   +0.32 1176 |   -1.16 2663 |  -17.48 2532 |  Presbyterian
2062  Ineivi Plata              =  -0.84      188  |   -0.54 2023 |   -0.30 1892 |  -15.85 2445 |  Saint Peter's
2063  Claire Gregwer            =  -0.84      247  |   -0.39 1857 |   -0.45 2074 |   -4.51 1763 |  Purdue Fort Wayne
2064  Kyaija Stewart            =  -0.84       85  |   -0.62 2106 |   -0.22 1803 |  -15.95 2453 |  Presbyterian
2065  Miya Giles-Jones          =  -0.84       87  |   -0.09 1583 |   -0.76 2365 |  -18.97 2608 |  Florida A&M
2066  Corniya Clay              =  -0.84      137  |   -0.92 2416 |   +0.08 1464 |   -8.63 2044 |  Canisius
2067  Naiya Carney              =  -0.84       96  |   -1.19 2617 |   +0.34 1154 |  -22.69 2747 |  A&M-Corpus Christi
2068  Catherine Gilwee          =  -0.84      254  |   +1.40  452 |   -2.24 3000 |   -1.75 1565 |  Vermont
2069  Sarah Baker               =  -0.84      120  |   -0.45 1942 |   -0.39 2006 |   -2.74 1630 |  Youngstown St.
2070  Ema Rychtecka             =  -0.84      134  |   +0.64  910 |   -1.49 2812 |  -10.41 2166 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Valencia Fontenelle-Posso =  -0.85      208  |   +0.04 1489 |   -0.88 2472 |  -17.77 2553 |  McNeese
2072  Rose Azmoudeh             =  -0.85      152  |   -0.14 1619 |   -0.70 2315 |   -5.47 1830 |  Boston U.
2073  Carly Sweazie             =  -0.85       82  |   -0.51 1991 |   -0.34 1944 |   -4.54 1769 |  NJIT
2074  Hailey Smith              =  -0.85       86  |   -0.64 2142 |   -0.20 1778 |  -11.53 2219 |  IU Indy
2075  Carrington Jones          =  -0.85      213  |   +0.07 1472 |   -0.91 2497 |  -18.09 2564 |  Southeast Mo. St.
2076  Sa'lah Hemingway          =  -0.85      138  |   +0.27 1238 |   -1.12 2635 |   -6.69 1913 |  Howard
2077  Daysha Salgado            =  -0.85       65  |   -1.34 2709 |   +0.49 1008 |   -8.42 2033 |  Binghamton
2078  Catalina Roco             =  -0.85       69  |   -1.18 2612 |   +0.33 1169 |  -19.07 2613 |  Utah St.
2079  Alex Brown                =  -0.85       82  |   -0.66 2161 |   -0.19 1755 |   -0.27 1454 |  Stony Brook
2080  Madison Bob               =  -0.86      181  |   +0.00 1512 |   -0.87 2456 |   -2.36 1609 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Jizelle James             =  -0.86      110  |   -1.22 2635 |   +0.35 1146 |   -6.47 1890 |  Norfolk St.
2082  Samari Taylor             =  -0.86      141  |   -0.62 2111 |   -0.24 1828 |  -14.19 2356 |  Coppin St.
2083  Shakirah Edwards          =  -0.87      190  |   -1.32 2696 |   +0.45 1045 |  -13.02 2291 |  Troy
2084  Audrey Shields            =  -0.87      124  |   -0.60 2093 |   -0.27 1857 |   -4.29 1752 |  Providence
2085  Zahara Bishop             =  -0.87       66  |   +0.22 1294 |   -1.09 2615 |   -0.44 1466 |  Auburn
2086  Malvina Haziri            =  -0.87       91  |   -0.48 1964 |   -0.39 2003 |  -13.52 2316 |  Washington St.
2087  Wilma Tuomi               =  -0.87      141  |   -1.06 2521 |   +0.19 1355 |   -6.56 1898 |  Iona
2088  Sanyiah Littlejohn        =  -0.88      113  |   +0.62  923 |   -1.50 2818 |  -12.02 2244 |  Delaware
2089  Camri Hobbs               =  -0.88      100  |   -0.48 1963 |   -0.40 2015 |   +0.58 1388 |  Western Caro.
2090  Kamryn Doty               =  -0.88      153  |   -1.31 2690 |   +0.43 1062 |   -4.74 1782 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Amina Gray                =  -0.88      245  |   -0.88 2382 |   -0.00 1560 |   -1.90 1578 |  Arkansas St.
2092  Mia Gaines                =  -0.88       73  |   -0.71 2224 |   -0.17 1740 |   -7.00 1934 |  Southern Ill.
2093  Myah Hazelton             =  -0.88       99  |   -1.64 2853 |   +0.76  752 |   +8.29  847 |  Rice
2094  Morgan Sieper             =  -0.88      170  |   -0.16 1637 |   -0.72 2332 |  -11.75 2236 |  Tennessee Tech
2095  Nya Burns                 =  -0.88      142  |   -0.98 2458 |   +0.10 1443 |   -1.74 1561 |  UAB
2096  Ava Locklear              =  -0.89      203  |   -0.89 2394 |   +0.00 1555 |   +1.28 1325 |  NJIT
2097  Alanna Neale              =  -0.89      261  |   -0.07 1568 |   -0.82 2412 |   -2.20 1601 |  Seattle U
2098  Giselle Eke               =  -0.89       93  |   +0.22 1291 |   -1.11 2631 |  -17.17 2510 |  West Florida
2099  Jenna Cook                =  -0.89       81  |   -0.54 2027 |   -0.35 1959 |  -14.28 2361 |  Central Ark.
2100  Rania Curry               =  -0.89      109  |   -0.42 1895 |   -0.48 2105 |  -18.56 2592 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Savannah Curry            =  -0.90      123  |   -0.60 2092 |   -0.30 1888 |   -0.56 1474 |  South Fla.
2102  Ciniya Moore              =  -0.90      127  |   -0.18 1660 |   -0.72 2326 |   -0.95 1507 |  Yale
2103  Jessica Borders           =  -0.90       72  |   -0.08 1575 |   -0.82 2414 |  -19.45 2632 |  UTRGV
2104  Bella Edwards             =  -0.90       69  |   +0.01 1504 |   -0.92 2498 |  -12.75 2277 |  Kansas City
2105  Laura Molnárová           =  -0.90      106  |   +0.33 1166 |   -1.23 2711 |  -20.96 2689 |  LIU
2106  Sofia Moschen             =  -0.90       71  |   -1.05 2515 |   +0.15 1390 |  -21.58 2713 |  Stetson
2107  Ellery Minch              =  -0.90       73  |   -0.47 1955 |   -0.43 2057 |  -10.97 2194 |  Western Ky.
2108  Indya Davis               =  -0.91      161  |   -1.19 2619 |   +0.28 1234 |  -24.85 2810 |  Central Mich.
2109  Quinn Eubank              =  -0.91      255  |   -0.37 1840 |   -0.54 2172 |  -12.68 2273 |  Belmont
2110  Damara Allen              =  -0.91      159  |   -0.82 2328 |   -0.09 1664 |   -3.34 1673 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Audrey Bhesania           =  -0.92      103  |   -0.78 2280 |   -0.14 1716 |  -10.76 2178 |  Saint Mary's (CA)
2112  Eirny Erinugha            =  -0.92       72  |   -0.82 2326 |   -0.10 1673 |  -13.06 2292 |  Columbia
2113  Alli Harness              =  -0.92       84  |   -0.85 2361 |   -0.06 1633 |   -4.06 1733 |  Western Mich.
2114  Laura Ring                =  -0.92      137  |   -0.20 1682 |   -0.72 2327 |   -4.80 1789 |  Manhattan
2115  Kayanna Cox               =  -0.92      142  |   +0.07 1463 |   -0.99 2563 |  -13.57 2319 |  UIW
2116  Danijela Kujovic          =  -0.92       82  |   -0.21 1690 |   -0.71 2320 |  -17.58 2540 |  Long Beach St.
2117  Kailani Lindsey           =  -0.92      139  |   -0.43 1916 |   -0.49 2119 |   +0.96 1361 |  Eastern Ky.
2118  Tabi Clark                =  -0.92       88  |   -1.50 2799 |   +0.57  916 |   -9.62 2115 |  Utah Valley
2119  Arissa Jenkins            =  -0.92       75  |   -0.17 1656 |   -0.75 2362 |  -13.87 2334 |  Kennesaw St.
2120  Camille Wiley             =  -0.92      117  |   -1.26 2663 |   +0.34 1162 |  -24.30 2795 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Claudia Lazaro            =  -0.92      143  |   -0.77 2269 |   -0.16 1735 |  -11.72 2233 |  New Haven
2122  Tamara Ortiz              =  -0.93       69  |   -0.30 1780 |   -0.63 2249 |  -17.21 2514 |  Southern Ind.
2123  Caitlyn Jones             =  -0.93      338  |   +0.35 1151 |   -1.28 2730 |   +4.24 1114 |  UCF
2124  Aili Tanke                =  -0.93      201  |   -0.77 2270 |   -0.16 1737 |  -11.54 2220 |  Nevada
2125  Talia Kemp                =  -0.93      166  |   -0.24 1717 |   -0.69 2299 |  -12.56 2269 |  Little Rock
2126  Lucia Navarro             =  -0.93       99  |   -0.70 2208 |   -0.23 1810 |  -16.85 2499 |  Tarleton St.
2127  Maya Summerville          =  -0.93       89  |   -1.05 2512 |   +0.12 1419 |   -7.90 1991 |  Northeastern
2128  Autumn Simon              =  -0.93      115  |   -1.17 2609 |   +0.24 1282 |  -22.75 2748 |  Delaware St.
2129  Ema Karim                 =  -0.94      146  |   +0.24 1267 |   -1.17 2669 |   -6.70 1915 |  Hofstra
2130  Jada Leonard              =  -0.94       94  |   -1.04 2499 |   +0.10 1441 |   -6.03 1863 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Catie Klemm               =  -0.94       70  |   -0.59 2084 |   -0.35 1952 |  -14.83 2394 |  Marist
2132  Kylie Morris              =  -0.94      117  |   -0.71 2222 |   -0.23 1813 |  -15.16 2404 |  LIU
2133  Maren Schmotzer           =  -0.94      139  |   -1.03 2497 |   +0.09 1457 |  -13.23 2301 |  UNI
2134  Ella Mahaffey             =  -0.94      131  |   -0.83 2336 |   -0.11 1695 |   -9.38 2093 |  Colgate
2135  Myriam Traore             =  -0.94      226  |   -0.55 2034 |   -0.40 2012 |   -1.16 1525 |  Robert Morris
2136  Tracey Bershers           =  -0.94      112  |   -0.53 2008 |   -0.42 2040 |  -11.03 2197 |  Kennesaw St.
2137  Jayda Queeley             =  -0.94       81  |   -0.36 1834 |   -0.58 2211 |   -2.15 1597 |  San Francisco
2138  Charish Thompson          =  -0.94      141  |   -0.78 2287 |   -0.16 1739 |   -7.04 1937 |  Charlotte
2139  Eva Wilkerson             =  -0.95      178  |   -1.63 2851 |   +0.69  809 |   -9.60 2112 |  Towson
2140  Arlisha Boston            =  -0.95       87  |   -0.80 2309 |   -0.15 1725 |  -16.13 2463 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Stephany Goncalves        =  -0.95      138  |   -0.66 2156 |   -0.29 1884 |  -14.05 2346 |  Tarleton St.
2142  Kylee Hunt                =  -0.95      212  |   -1.75 2896 |   +0.80  708 |   -9.52 2105 |  ULM
2143  Shayla Cordis             =  -0.95       87  |   -0.34 1815 |   -0.62 2239 |  -17.64 2543 |  Northern Ariz.
2144  Jaeda Wilson              =  -0.96      139  |   -0.59 2082 |   -0.37 1975 |   -5.06 1804 |  George Washington
2145  Lisa Thompson             =  -0.96      161  |   -0.45 1941 |   -0.51 2141 |  -19.28 2621 |  Utah St.
2146  Bailey Hape               =  -0.96      100  |   -0.69 2199 |   -0.26 1850 |  -17.57 2539 |  Samford
2147  Zyriah Price              =  -0.96      136  |   -0.42 1901 |   -0.54 2174 |   -8.85 2059 |  Hawaii
2148  Gentry Baldwin            =  -0.96      247  |   -0.04 1546 |   -0.92 2503 |  -15.44 2419 |  Oral Roberts
2149  Ashanti Dias              =  -0.96       88  |   -1.01 2485 |   +0.05 1498 |  -18.53 2588 |  Long Beach St.
2150  Isa Grant                 =  -0.96      100  |   +0.94  702 |   -1.90 2947 |  -10.88 2187 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Quinn Boettinger          =  -0.97      108  |   -0.58 2073 |   -0.39 2004 |  -10.74 2175 |  Navy
2152  Akilah Shelton            =  -0.97      181  |   -1.39 2745 |   +0.42 1074 |   -5.07 1805 |  Bethune-Cookman
2153  Juju Leroux               =  -0.97      190  |   -1.54 2825 |   +0.57  919 |   -8.85 2058 |  Fla. Atlantic
2154  Anyra Wilson              =  -0.98      226  |   -1.09 2549 |   +0.12 1427 |   -7.72 1976 |  Nicholls
2155  Mylee Stiefel             =  -0.98       75  |   -1.50 2800 |   +0.52  968 |  -10.27 2159 |  Western Ill.
2156  Sara Barhoum              =  -0.98      149  |   -0.08 1579 |   -0.90 2483 |  -11.57 2222 |  Portland St.
2157  Anna McCarn               =  -0.98      122  |   -1.31 2691 |   +0.33 1170 |  -15.58 2424 |  Lindenwood
2158  Alena Cofield             =  -0.98       98  |   -0.60 2090 |   -0.38 1993 |   -9.59 2111 |  Rider
2159  Savannah Davis            =  -0.98      213  |   +0.60  933 |   -1.59 2848 |  -11.22 2203 |  Tennessee Tech
2160  Mariah Cross              =  -0.98      129  |   -0.21 1688 |   -0.77 2374 |   -2.48 1615 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Drew Alexander            =  -0.98       78  |   -0.56 2044 |   -0.43 2048 |  -22.17 2727 |  N.C. A&T
2162  Fernanda Ovalle           =  -0.98      210  |   -0.72 2231 |   -0.26 1849 |  -19.02 2610 |  Eastern Mich.
2163  Ryann Jennings            =  -0.98      210  |   -0.02 1533 |   -0.96 2533 |   -3.13 1662 |  Lehigh
2164  Dani Guedet               =  -0.99      140  |   -0.11 1596 |   -0.88 2465 |  -13.40 2310 |  Valparaiso
2165  Teyahna Bond              =  -0.99      154  |   -0.02 1528 |   -0.97 2546 |  -12.49 2267 |  Hawaii
2166  Kennedy Herrig            =  -0.99       69  |   -0.53 2014 |   -0.46 2087 |   -9.85 2132 |  Western Ill.
2167  Va'Nyah Otey              =  -0.99      154  |   -0.57 2068 |   -0.42 2038 |  -10.89 2188 |  Central Conn. St.
2168  Raegan Starks             =  -0.99      156  |   +0.16 1358 |   -1.15 2660 |  -12.60 2271 |  Tennessee St.
2169  Raina McGowens            =  -1.00      202  |   -0.71 2219 |   -0.29 1875 |   -0.22 1452 |  Furman
2170  Destinee Salgado          =  -1.00       71  |   +0.08 1456 |   -1.08 2611 |  -12.45 2262 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Mia Davis                 =  -1.00      199  |   -0.23 1712 |   -0.77 2369 |   -6.40 1884 |  Old Dominion
2172  Jada Cook                 =  -1.00      105  |   +0.06 1478 |   -1.05 2597 |   -2.24 1603 |  Stony Brook
2173  Taler Thornton            =  -1.00      173  |   -0.28 1758 |   -0.72 2334 |  -12.82 2280 |  Jackson St.
2174  Frances Ulysse            =  -1.00      153  |   +0.82  775 |   -1.83 2924 |   -9.66 2118 |  Delaware
2175  Emma Zuccon               =  -1.01      110  |   -0.17 1652 |   -0.84 2431 |   -7.57 1966 |  UAlbany
2176  Meghan Gentile            =  -1.01      180  |   +0.53  992 |   -1.53 2831 |   -3.75 1707 |  West Ga.
2177  Jasmine Fearne            =  -1.01      102  |   +0.34 1158 |   -1.35 2761 |  -16.02 2460 |  Wright St.
2178  Mia Gestosani             =  -1.01      225  |   -1.64 2857 |   +0.63  858 |   +1.59 1285 |  NJIT
2179  PATIENCE JOHN             =  -1.01       64  |   -0.31 1796 |   -0.70 2304 |  -28.65 2882 |  UMES
2180  Kelsey Langston           =  -1.01      142  |   -0.65 2146 |   -0.36 1973 |  -11.61 2224 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Asia Wilson               =  -1.01      248  |   -0.44 1925 |   -0.57 2202 |   -5.93 1857 |  Buffalo
2182  Sofia Vitucci             =  -1.01      204  |   +0.52  999 |   -1.53 2830 |   -7.03 1935 |  Canisius
2183  Trinity Massenberg        =  -1.02      129  |   -0.39 1859 |   -0.63 2252 |   -4.56 1770 |  George Mason
2184  Kamryn Corporan           =  -1.02      172  |   -0.10 1589 |   -0.92 2502 |   -8.88 2062 |  Jacksonville St.
2185  Amina Traore              =  -1.02      186  |   -0.07 1570 |   -0.95 2527 |   -1.91 1580 |  Marquette
2186  Audrey Chen               =  -1.02      146  |   -0.55 2041 |   -0.47 2100 |   -9.00 2072 |  Cornell
2187  Denika Lightbourne        =  -1.02      173  |   -0.82 2331 |   -0.20 1774 |   -9.08 2080 |  FGCU
2188  Tyja Beans                =  -1.03      115  |   -0.19 1670 |   -0.84 2437 |  -10.59 2170 |  Col. of Charleston
2189  Sol Depetris              =  -1.03      107  |   +0.27 1234 |   -1.30 2744 |   -2.97 1649 |  Bowling Green
2190  Layla Gold                =  -1.04      138  |   -0.71 2225 |   -0.32 1927 |  -16.80 2495 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Laryn Scott               =  -1.04      176  |   -0.61 2098 |   -0.44 2061 |   -6.93 1930 |  Nicholls
2192  Sydney Pettis             =  -1.05       79  |   -0.94 2430 |   -0.11 1686 |  -34.30 2967 |  Texas Southern
2193  Stephanie Utomi           =  -1.05      167  |   -1.08 2538 |   +0.03 1518 |   -9.65 2117 |  Detroit Mercy
2194  Bojana Radnjic            =  -1.05      156  |   -1.50 2804 |   +0.45 1043 |   -3.81 1712 |  Idaho St.
2195  Maleyni Tolliver          =  -1.05      139  |   -0.16 1633 |   -0.89 2480 |  -16.83 2497 |  San Jose St.
2196  Carla Ramirez             =  -1.05      206  |   -0.56 2048 |   -0.49 2123 |  -12.42 2260 |  New Haven
2197  Kailee Beaudion-Foliaki   =  -1.05      137  |   -0.37 1837 |   -0.69 2294 |   -5.55 1835 |  Northeastern
2198  Summer Faleafa            =  -1.05      163  |   -1.17 2606 |   +0.12 1425 |   -9.50 2102 |  ULM
2199  Anna Becker               =  -1.05      191  |   -0.67 2169 |   -0.39 1999 |   -4.19 1743 |  Drake
2200  Lili Harrison             =  -1.05       72  |   -1.20 2625 |   +0.14 1398 |  -13.92 2339 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ny'Keria Flowers          =  -1.06       65  |   -0.43 1921 |   -0.62 2240 |  -18.43 2579 |  Alabama St.
2202  Jade Clack                =  -1.06      171  |   -0.69 2194 |   -0.37 1983 |   +8.85  814 |  Tulsa
2203  Madison Ayers             =  -1.06      189  |   +0.45 1072 |   -1.52 2825 |  -17.83 2555 |  Southeast Mo. St.
2204  Jade Crook                =  -1.06      129  |   -0.55 2032 |   -0.52 2154 |   +4.71 1083 |  Colorado
2205  Janyah Bohanon            =  -1.07      230  |   +0.04 1492 |   -1.10 2626 |  -15.83 2443 |  Eastern Ill.
2206  Eva DeChent               =  -1.07      232  |   -0.98 2457 |   -0.09 1665 |   -1.49 1550 |  San Diego St.
2207  N'na Konate               =  -1.07       95  |   -0.50 1984 |   -0.57 2193 |   -7.25 1950 |  George Washington
2208  Malohni Warren            =  -1.07       76  |   -0.80 2307 |   -0.27 1856 |  -19.41 2629 |  CSU Bakersfield
2209  Megan Campbell            =  -1.07       87  |   +0.27 1231 |   -1.34 2759 |  -15.20 2407 |  Wright St.
2210  Samari Bankhead           =  -1.07      102  |   +0.31 1188 |   -1.39 2773 |   -7.18 1942 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Chloe Chard Peloquin      =  -1.08      142  |   -0.70 2201 |   -0.38 1990 |  -19.94 2651 |  UT Martin
2212  Dariasia Pitts            =  -1.08      145  |   -1.74 2893 |   +0.66  836 |  -14.14 2351 |  UNC Asheville
2213  Sravya Janapati           =  -1.08      145  |   -0.68 2181 |   -0.41 2025 |   -8.05 2007 |  Brown
2214  Arynn Finley              =  -1.08      156  |   -1.71 2883 |   +0.63  870 |   -7.75 1980 |  Arizona
2215  Mya Zaccagnini            =  -1.08       89  |   +0.73  845 |   -1.81 2920 |  -19.32 2623 |  Iona
2216  Delaney Cooper            =  -1.09       65  |   -1.07 2534 |   -0.01 1570 |  -17.73 2551 |  Coppin St.
2217  Kaylea Lacey              =  -1.09      166  |   -0.35 1823 |   -0.74 2351 |   -9.97 2141 |  Wichita St.
2218  Milly Sharp               =  -1.09       99  |   +0.09 1442 |   -1.18 2677 |   -0.81 1498 |  Boise St.
2219  Jacei Denley              =  -1.09      171  |   -0.73 2237 |   -0.36 1962 |  -17.21 2513 |  Lamar University
2220  Zoe Richardson            =  -1.10       78  |   -1.05 2514 |   -0.04 1605 |  -14.13 2350 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Britiya Curtis            =  -1.10      232  |   -1.09 2545 |   -0.01 1568 |   -8.03 2006 |  Nicholls
2222  Frances Anyakudo          =  -1.10       75  |   -1.03 2496 |   -0.07 1651 |  -27.89 2872 |  Alcorn
2223  Jazlyn Powell             =  -1.10       70  |   -0.70 2206 |   -0.40 2018 |  -20.78 2686 |  Lindenwood
2224  My'Asia Young             =  -1.11      101  |   -0.52 2003 |   -0.59 2213 |   +0.52 1393 |  Western Caro.
2225  Chloe Parker              =  -1.11       65  |   -0.69 2192 |   -0.42 2037 |   -8.77 2052 |  Air Force
2226  Mia Galbraith             =  -1.11       93  |   -0.94 2429 |   -0.17 1742 |  -12.49 2268 |  Northern Colo.
2227  Savannah McGowan          =  -1.11       66  |   -0.59 2080 |   -0.52 2162 |   -7.14 1940 |  St. Thomas (MN)
2228  Emma Bryant               =  -1.12      102  |   -2.13 2969 |   +1.02  556 |   -8.00 2003 |  Idaho St.
2229  Precious Omoshola         =  -1.12      110  |   -0.63 2123 |   -0.48 2110 |   -9.38 2092 |  Fordham
2230  Kearra Jones              =  -1.12      136  |   -1.05 2511 |   -0.07 1640 |   -7.72 1977 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Makayla Jackson           =  -1.12      222  |   -0.82 2319 |   -0.30 1895 |   -9.08 2079 |  Detroit Mercy
2232  Ify Nwaobi                =  -1.12      120  |   -1.06 2520 |   -0.06 1625 |   -9.87 2133 |  Liberty
2233  Lexi Primus               =  -1.12      143  |   +0.06 1476 |   -1.18 2675 |  -14.33 2363 |  Lipscomb
2234  Lara Langermann           =  -1.12      249  |   -1.05 2513 |   -0.06 1635 |   -2.68 1625 |  UAlbany
2235  Kendall Eddy              =  -1.12      215  |   -0.54 2025 |   -0.58 2207 |   -7.91 1993 |  Holy Cross
2236  Violet McNece             =  -1.12      225  |   -1.64 2858 |   +0.52  965 |  -12.18 2250 |  Lindenwood
2237  Kaila Francis             =  -1.12      123  |   -1.16 2591 |   +0.03 1515 |  -11.62 2226 |  Colgate
2238  Emily Monson              =  -1.12      169  |   -0.34 1817 |   -0.78 2384 |   -9.53 2106 |  Jacksonville St.
2239  Jayci Allen               =  -1.13      200  |   +0.76  827 |   -1.88 2944 |   -0.41 1460 |  Indiana St.
2240  Christa Ramos             =  -1.13       75  |   -0.64 2128 |   -0.49 2124 |  -17.96 2557 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Erika Mace                =  -1.13      232  |   -0.31 1794 |   -0.81 2409 |  -13.12 2295 |  San Jose St.
2242  Tiana Thompson            =  -1.13      190  |   -0.36 1835 |   -0.76 2366 |   -8.67 2048 |  La Salle
2243  Khloe Lemon               =  -1.13      142  |   -0.82 2322 |   -0.31 1910 |   -0.56 1475 |  High Point
2244  Jade Peacock              =  -1.13       65  |   -0.70 2216 |   -0.42 2043 |  -15.62 2428 |  Hawaii
2245  Hannah Griffin            =  -1.13      220  |   +0.06 1474 |   -1.19 2685 |   -8.16 2016 |  Holy Cross
2246  Zia-Daye Anderson         =  -1.13      185  |   +0.28 1225 |   -1.42 2788 |   +0.24 1415 |  Boise St.
2247  Tasha Chudy               =  -1.13      140  |   +0.18 1340 |   -1.32 2753 |  -11.50 2217 |  Lafayette
2248  Laura Frances Willis      =  -1.14      113  |   -0.33 1809 |   -0.81 2406 |  -20.35 2667 |  A&M-Corpus Christi
2249  Amiyah Ferguson           =  -1.14      137  |   -1.22 2633 |   +0.08 1462 |   -3.47 1682 |  Bethune-Cookman
2250  Maja Rohkohl              =  -1.14       75  |   -0.50 1981 |   -0.64 2259 |   -4.74 1783 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  MD Ntambue                =  -1.14      238  |   -0.64 2143 |   -0.49 2128 |   -7.99 2002 |  Loyola Chicago
2252  Nikola Zdenkova           =  -1.14       89  |   -0.51 1987 |   -0.64 2255 |  -18.87 2604 |  Saint Peter's
2253  Rosa Smith                =  -1.14      105  |   -0.87 2378 |   -0.27 1861 |   -7.77 1981 |  UC San Diego
2254  Meegan Fahy               =  -1.14      160  |   -0.84 2343 |   -0.31 1903 |   -6.53 1896 |  Purdue Fort Wayne
2255  Colleen Phiri             =  -1.14      198  |   -1.27 2669 |   +0.13 1410 |   -8.19 2020 |  Holy Cross
2256  Denver Anderson           =  -1.14      116  |   -1.60 2843 |   +0.46 1036 |   -7.22 1946 |  Southern Utah
2257  Savannah Rowland          =  -1.14       94  |   -0.81 2318 |   -0.33 1940 |  -26.88 2853 |  Bellarmine
2258  Leila Nunez               =  -1.14      233  |   -0.78 2283 |   -0.37 1976 |  -14.89 2395 |  LIU
2259  Jada Graves               =  -1.15      117  |   -1.69 2875 |   +0.54  945 |  -18.57 2593 |  Lamar University
2260  Kylie Marshall            =  -1.15      134  |   -1.26 2657 |   +0.11 1435 |   +3.02 1205 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Brooklyn Fely             =  -1.15      141  |   -0.44 1923 |   -0.71 2323 |   -5.22 1817 |  Southern Utah
2262  Kitali Youmans            =  -1.15      111  |   -0.81 2313 |   -0.34 1949 |  -15.89 2448 |  Chicago St.
2263  NyAsia McKelvey           =  -1.16      157  |   -1.62 2848 |   +0.47 1027 |  -10.51 2167 |  Central Conn. St.
2264  Lucia Moreno              =  -1.16       80  |   -0.82 2323 |   -0.34 1943 |  -19.85 2648 |  UC Riverside
2265  Mecca Alexander           =  -1.16       72  |   +0.05 1482 |   -1.21 2699 |  -28.49 2881 |  Cal Poly
2266  Cassidy Gladney           =  -1.16      158  |   -0.40 1873 |   -0.76 2367 |  -14.38 2365 |  Jackson St.
2267  Kayden Clark              =  -1.16      143  |   -0.14 1618 |   -1.02 2580 |  -19.05 2611 |  Le Moyne
2268  Delaney Arredondo         =  -1.16       85  |   -1.06 2524 |   -0.10 1680 |  -13.16 2296 |  Nevada
2269  Maddie Fitzpatrick        =  -1.17      274  |   -0.65 2149 |   -0.52 2151 |   -5.77 1845 |  Maine
2270  Jadyn Fife                =  -1.17      117  |   -0.31 1788 |   -0.86 2450 |  -11.42 2213 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Dekyra Mitchell           =  -1.17       98  |   -0.29 1771 |   -0.89 2475 |  -24.97 2814 |  Alcorn
2272  April Edwards             =  -1.17      173  |   -0.41 1885 |   -0.77 2371 |   -7.73 1978 |  Howard
2273  Kennedy Younkin           =  -1.17      125  |   -1.04 2502 |   -0.13 1710 |  -24.30 2796 |  Northern Ky.
2274  Dionne Madjo              =  -1.18      141  |   -0.87 2380 |   -0.31 1900 |   -1.38 1541 |  San Diego St.
2275  Amber Howard              =  -1.18       81  |   -0.52 1998 |   -0.67 2280 |  -17.72 2550 |  Coppin St.
2276  Kendall Scott             =  -1.18      118  |   -0.62 2109 |   -0.57 2192 |  -19.06 2612 |  Delaware
2277  Emily VanTimmeren         =  -1.18      110  |   -1.01 2480 |   -0.18 1747 |   -4.88 1794 |  Western Mich.
2278  Skylar Durley             =  -1.19      147  |   -0.51 1989 |   -0.68 2289 |  -12.62 2272 |  Penn St.
2279  Taylor Johnson            =  -1.19       82  |   -1.11 2569 |   -0.08 1654 |  -28.96 2887 |  Central Mich.
2280  Diana Szakolczi           =  -1.19      165  |   -0.90 2404 |   -0.29 1874 |  -27.40 2866 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Emma Kirby                =  -1.20      145  |   -1.31 2689 |   +0.11 1434 |  -15.24 2410 |  Sacred Heart
2282  Meioshe Mason             =  -1.20      123  |   -0.41 1890 |   -0.79 2396 |  -16.85 2501 |  Eastern Ill.
2283  Dylan Philip              =  -1.20       81  |   -1.25 2655 |   +0.05 1495 |  -18.51 2586 |  Montana St.
2284  Ugne Sirtautaite          =  -1.20      176  |   -0.84 2347 |   -0.36 1964 |   -7.87 1990 |  Fordham
2285  Maddie Rice               =  -1.20      160  |   +0.01 1509 |   -1.21 2695 |   -1.98 1583 |  UMass Lowell
2286  Oralye Kiefer             =  -1.20      139  |   -1.16 2595 |   -0.04 1607 |  -14.17 2355 |  Sacred Heart
2287  Elizabeth Archer          =  -1.20       86  |   +0.11 1425 |   -1.31 2751 |  -15.40 2417 |  American
2288  Alia Cordone              =  -1.20       72  |   -0.92 2418 |   -0.28 1871 |   -6.84 1925 |  New Hampshire
2289  Liana Salamone            =  -1.20      235  |   -0.81 2316 |   -0.39 2009 |   -8.89 2064 |  Central Conn. St.
2290  Jada Kennedy              =  -1.21       65  |   -0.57 2066 |   -0.63 2253 |   -8.01 2005 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Zoe Guice                 =  -1.21      239  |   -0.24 1727 |   -0.96 2534 |  -18.52 2587 |  Eastern Mich.
2292  Takaya Walters-Norman     =  -1.21       65  |   -0.63 2121 |   -0.58 2208 |  -23.98 2784 |  Alabama St.
2293  TRINITY.BUTLER            =  -1.21      104  |   -0.55 2031 |   -0.67 2277 |   -9.54 2107 |  South Carolina St.
2294  Nyaluak Dak               =  -1.21       64  |   -0.63 2116 |   -0.59 2218 |  -16.23 2468 |  Omaha
2295  Gianna Angiolet           =  -1.22       90  |   -0.86 2364 |   -0.36 1969 |  -22.50 2742 |  UTRGV
2296  Naomi Benson              =  -1.22       81  |   -1.10 2555 |   -0.12 1700 |   -4.28 1750 |  Cincinnati
2297  Payton Miller             =  -1.22      177  |   -0.66 2158 |   -0.56 2187 |  -16.47 2484 |  Northwestern St.
2298  Kiera Neal                =  -1.22      103  |   -1.45 2774 |   +0.24 1286 |   -7.84 1987 |  Bethune-Cookman
2299  Madison Williams          =  -1.22      104  |   -0.25 1733 |   -0.97 2542 |  -17.40 2526 |  UIW
2300  Jasmine Perry             =  -1.22      140  |   +0.34 1156 |   -1.56 2839 |  -11.14 2199 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ella Corry                =  -1.22      233  |   +0.18 1337 |   -1.40 2778 |   -6.73 1918 |  Buffalo
2302  Kamora Morgan             =  -1.22      196  |   -0.04 1550 |   -1.18 2672 |  -16.53 2485 |  Morehead St.
2303  Pearson McVay             =  -1.22       65  |   -0.78 2279 |   -0.44 2069 |  -21.75 2717 |  Little Rock
2304  Amy Kurkowski             =  -1.22      142  |   -0.67 2179 |   -0.55 2178 |  -16.69 2492 |  North Ala.
2305  Hailey Jackson            =  -1.22      155  |   -0.56 2053 |   -0.66 2270 |   -2.22 1602 |  UAB
2306  Ashley Childers           =  -1.22       75  |   -0.67 2170 |   -0.56 2184 |  -17.65 2548 |  Cornell
2307  Clarke Jackson            =  -1.22      150  |   -1.28 2672 |   +0.06 1493 |  -10.57 2169 |  Cornell
2308  Jade Rucker               =  -1.23       67  |   -1.68 2870 |   +0.45 1044 |   -3.60 1689 |  Austin Peay
2309  Mari Milton               =  -1.23      218  |   -0.73 2236 |   -0.49 2125 |   -9.91 2137 |  Wichita St.
2310  Riley Milausnic           =  -1.23       80  |   -1.30 2680 |   +0.07 1473 |  -19.39 2627 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Zoey Rixter               =  -1.23      118  |   -1.18 2614 |   -0.04 1609 |  -17.31 2523 |  Hampton
2312  Madelynn Muniz            =  -1.23       69  |   -0.99 2464 |   -0.24 1819 |  -12.07 2245 |  North Dakota St.
2313  Jalei Pillow              =  -1.23      149  |   +0.37 1141 |   -1.60 2856 |  -12.34 2258 |  FGCU
2314  Nariah Nelson             =  -1.23       75  |   -1.13 2580 |   -0.10 1674 |  -10.65 2173 |  Furman
2315  Destiny Robinson          =  -1.23      139  |   -0.32 1803 |   -0.91 2493 |   -6.29 1880 |  Toledo
2316  Rachel Griffin            =  -1.23       99  |   -1.35 2726 |   +0.12 1416 |  -22.21 2729 |  Alabama St.
2317  Morane Dossou             =  -1.24      152  |   +0.50 1026 |   -1.73 2898 |   -5.78 1846 |  UT Arlington
2318  Naomi Wilson              =  -1.24       95  |   -2.00 2946 |   +0.77  743 |  -25.98 2836 |  Merrimack
2319  Justus Fitzgerald         =  -1.25       73  |   -1.12 2575 |   -0.12 1702 |  -17.87 2556 |  Hampton
2320  Alexandra Eldredge        =  -1.25      107  |   -1.77 2898 |   +0.53  962 |   -3.04 1655 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Jolie Bonderer            =  -1.25      167  |   -2.04 2953 |   +0.79  711 |  -20.58 2676 |  Southeast Mo. St.
2322  Riley Stack               =  -1.25      190  |   +1.06  621 |   -2.31 3012 |   -7.59 1969 |  Old Dominion
2323  Venla Ulander             =  -1.25      126  |   -1.28 2671 |   +0.02 1525 |  -18.76 2600 |  North Ala.
2324  Kamrah Banks              =  -1.25       64  |   -1.58 2833 |   +0.32 1189 |  -22.39 2738 |  Penn St.
2325  Lauren Gerken             =  -1.26      214  |   -0.18 1664 |   -1.07 2609 |   +0.53 1391 |  Bowling Green
2326  Reagan Jackson            =  -1.26      112  |   -1.09 2547 |   -0.17 1741 |   -7.70 1974 |  Cincinnati
2327  Laynee Torres-Kahapea     =  -1.26      240  |   -0.06 1557 |   -1.20 2694 |  -12.10 2248 |  Portland St.
2328  Ella Averill              =  -1.26      118  |   -0.95 2438 |   -0.31 1905 |  -10.00 2144 |  Fordham
2329  Isys Dunphy               =  -1.26       81  |   -0.77 2272 |   -0.49 2129 |  -16.72 2493 |  Central Conn. St.
2330  Ma'Riya Vincent           =  -1.27      154  |   -1.18 2610 |   -0.09 1663 |  -11.29 2207 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Aina Perez Mesquida       =  -1.27      122  |   -1.21 2629 |   -0.06 1631 |   -9.39 2095 |  Rider
2332  Saniah Tyler              =  -1.27      196  |   -1.13 2577 |   -0.14 1721 |  -13.77 2332 |  Lindenwood
2333  Mya Jones                 =  -1.28      123  |   +0.14 1392 |   -1.42 2791 |   -6.87 1927 |  West Ga.
2334  Elana Weisman             =  -1.28      242  |   -0.23 1705 |   -1.05 2595 |   -3.31 1671 |  Bucknell
2335  Kyla Hayes                =  -1.29      136  |   +0.27 1239 |   -1.55 2836 |   -4.12 1738 |  St. Bonaventure
2336  Jasmine Matthews          =  -1.30      139  |   -0.64 2137 |   -0.65 2268 |  -10.84 2182 |  Nicholls
2337  Taryn Bond                =  -1.30      148  |   -1.28 2674 |   -0.01 1575 |  -12.43 2261 |  Hawaii
2338  Allyson Ferguson          =  -1.30      100  |   -1.97 2939 |   +0.66  831 |   -8.57 2041 |  Arkansas St.
2339  Ni'Rah Clark              =  -1.30       85  |   -0.54 2024 |   -0.76 2368 |  -24.31 2798 |  Eastern Mich.
2340  Arly Zapata               =  -1.30       68  |   -1.20 2627 |   -0.11 1685 |  -22.36 2736 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Savanna Jones             =  -1.31       70  |   -0.85 2357 |   -0.46 2081 |   -4.65 1774 |  Seton Hall
2342  Laura Di Stefano          =  -1.31      114  |   -1.60 2841 |   +0.29 1224 |   +4.95 1067 |  Tulsa
2343  Ysabella Von Seipler      =  -1.31       93  |   -0.42 1904 |   -0.89 2476 |  -29.93 2913 |  Cal Poly
2344  Madisyn Moore-Nicholson   =  -1.31      126  |   -0.63 2118 |   -0.69 2295 |  -11.74 2235 |  American
2345  Braylee Winfrey           =  -1.31      105  |   -0.03 1539 |   -1.28 2736 |  -18.26 2572 |  SFA
2346  Maggie Hartwig            =  -1.31       72  |   -0.41 1886 |   -0.91 2490 |  -14.41 2367 |  South Dakota St.
2347  Ryan Oldaker              =  -1.32      175  |   -0.83 2339 |   -0.49 2116 |   -9.66 2119 |  Marist
2348  Kendall Lacoste           =  -1.32      100  |   -0.76 2257 |   -0.56 2190 |  -18.51 2585 |  West Florida
2349  Lilly Thomas              =  -1.32      199  |   +0.48 1052 |   -1.80 2914 |  -10.98 2195 |  Quinnipiac
2350  Alyssa Bartlett           =  -1.32      138  |   -1.35 2725 |   +0.03 1516 |   -5.96 1861 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Anna Campanelli           =  -1.32       97  |   -1.44 2770 |   +0.12 1423 |  -14.49 2370 |  Kent St.
2352  Talia Harris              =  -1.33      166  |   -1.02 2487 |   -0.31 1907 |   -9.92 2139 |  Kent St.
2353  Ashantay Noble            =  -1.33      147  |   -1.53 2820 |   +0.20 1335 |  -15.29 2412 |  Queens (NC)
2354  Sana'a Garrett            =  -1.33      152  |   -1.26 2656 |   -0.07 1649 |  -12.49 2265 |  Norfolk St.
2355  Zanai Barnett-Gay         =  -1.33      257  |   -0.53 2011 |   -0.80 2403 |   -8.37 2028 |  Navy
2356  Amelia Hobson             =  -1.33      169  |   +0.39 1130 |   -1.71 2889 |   -9.47 2101 |  FGCU
2357  Breayah Jefferson         =  -1.33      110  |   -0.36 1833 |   -0.97 2543 |  -24.61 2801 |  Morehead St.
2358  Kailee Bransford          =  -1.33      137  |   -0.63 2127 |   -0.70 2307 |  -14.26 2360 |  Akron
2359  Justine Henry             =  -1.33      251  |   +0.38 1135 |   -1.72 2890 |   -8.89 2063 |  Marist
2360  Danielle Bennett          =  -1.34      105  |   -0.74 2239 |   -0.60 2228 |  -10.82 2181 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Brenae Jones-Grant        =  -1.34      138  |   -1.50 2806 |   +0.16 1375 |  -13.95 2341 |  Queens (NC)
2362  Ne'vaeh Buntley           =  -1.34      169  |   +0.07 1469 |   -1.41 2784 |  -14.08 2348 |  Jackson St.
2363  Asiah Baxter              =  -1.34      114  |   -0.39 1869 |   -0.95 2524 |   -7.40 1959 |  Ohio
2364  Karen Nimo                =  -1.35      118  |   -1.14 2582 |   -0.21 1784 |  -18.54 2589 |  Coppin St.
2365  Mahaila Harrison          =  -1.35      194  |   +0.16 1369 |   -1.50 2820 |  -12.91 2285 |  Nevada
2366  Braelynn Barnett          =  -1.35       77  |   -0.89 2391 |   -0.46 2089 |   -9.24 2085 |  San Diego
2367  Kristian Hieskill         =  -1.35      111  |   -0.27 1750 |   -1.08 2612 |  -18.14 2566 |  Tarleton St.
2368  Grace O'Gara              =  -1.35      237  |   -0.01 1518 |   -1.35 2762 |   -3.26 1665 |  West Ga.
2369  Kateri Poole              =  -1.36      117  |   -1.21 2630 |   -0.15 1727 |   +5.52 1036 |  Arkansas
2370  Tuana Coskun              =  -1.36      136  |   -1.01 2481 |   -0.35 1956 |   -9.85 2130 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Presly Samz               =  -1.36      104  |   -1.38 2741 |   +0.02 1526 |  -16.85 2500 |  Lipscomb
2372  Eszter Turi               =  -1.36       69  |   -0.94 2427 |   -0.42 2044 |  -27.06 2857 |  Saint Peter's
2373  Kayla Stidham             =  -1.36       95  |   -0.67 2163 |   -0.70 2305 |   -2.89 1642 |  Bowling Green
2374  Skylar White              =  -1.36       74  |   -1.22 2637 |   -0.14 1719 |  -26.81 2851 |  Alabama A&M
2375  Ava Smith                 =  -1.37      152  |   -0.27 1752 |   -1.09 2616 |  -14.69 2386 |  Utah Tech
2376  Zaviyana Madison          =  -1.37      140  |   -0.49 1968 |   -0.88 2464 |  -15.64 2429 |  UIW
2377  Alexis Davis              =  -1.37      129  |   -1.97 2940 |   +0.60  892 |  -11.79 2239 |  Norfolk St.
2378  Maddison Krug             =  -1.37       89  |   -1.19 2621 |   -0.18 1749 |  -13.66 2323 |  Lafayette
2379  Ava Miller                =  -1.37       87  |   -2.05 2956 |   +0.67  821 |   -8.15 2015 |  South Dakota
2380  Maddie Vejsicky           =  -1.37      144  |   -0.88 2384 |   -0.50 2131 |  -15.91 2451 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Trinity Vance             =  -1.38      219  |   -0.11 1599 |   -1.27 2719 |   -6.70 1916 |  Old Dominion
2382  Carley Voce               =  -1.38       85  |   -1.50 2807 |   +0.13 1409 |  -17.26 2519 |  Lafayette
2383  Riley Smith               =  -1.38       95  |   -1.58 2835 |   +0.20 1331 |  -27.32 2864 |  Central Mich.
2384  Simran Williams           =  -1.38       75  |   -1.19 2620 |   -0.19 1760 |  -36.22 2986 |  Morgan St.
2385  Nalyce Dudley             =  -1.38      178  |   -1.95 2931 |   +0.56  924 |  -15.80 2440 |  Sacred Heart
2386  Olivia Young              =  -1.39      281  |   -1.16 2603 |   -0.23 1808 |   -6.42 1885 |  Brown
2387  Anica Skrivan             =  -1.39       90  |   -0.71 2217 |   -0.69 2293 |  -29.24 2897 |  Charleston So.
2388  Mimi Lazarevic            =  -1.39       74  |   -0.22 1704 |   -1.17 2668 |  -21.63 2714 |  UT Martin
2389  Leah Crosby               =  -1.39      242  |   -0.33 1813 |   -1.06 2603 |  -19.08 2616 |  FDU
2390  Sophia Pearl              =  -1.40      190  |   -0.14 1612 |   -1.26 2717 |   -0.75 1494 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Voldie Basana             =  -1.40      100  |   -1.52 2811 |   +0.12 1421 |   -8.95 2066 |  Providence
2392  Anya George               =  -1.40      161  |   -1.44 2769 |   +0.04 1510 |  -16.59 2488 |  Coppin St.
2393  Carley Hamilton           =  -1.40      128  |   -0.10 1590 |   -1.30 2740 |  -21.05 2693 |  McNeese
2394  Diamond Hunter            =  -1.40       69  |   -0.83 2337 |   -0.57 2196 |  -41.03 3021 |  Southern U.
2395  Savannah Stoker           =  -1.40      150  |   +0.34 1160 |   -1.74 2899 |  -14.69 2387 |  Utah Tech
2396  Ava Thomas                =  -1.41      174  |   +0.04 1488 |   -1.45 2802 |  -10.84 2183 |  Quinnipiac
2397  Parris Parham             =  -1.41      207  |   -0.83 2335 |   -0.58 2204 |   -3.61 1691 |  West Ga.
2398  Hannah Moss               =  -1.41       83  |   -0.64 2131 |   -0.77 2372 |   -4.54 1768 |  Western Caro.
2399  Anna Lassan               =  -1.41       95  |   -0.67 2168 |   -0.74 2350 |  -15.55 2423 |  Detroit Mercy
2400  Emma Heaney               =  -1.41      117  |   -1.19 2618 |   -0.22 1802 |  -10.18 2155 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Kayla Lee                 =  -1.41       89  |   -1.02 2490 |   -0.39 2008 |  -13.41 2311 |  Bethune-Cookman
2402  Amaya Williams            =  -1.41       99  |   -0.38 1854 |   -1.03 2584 |   -7.27 1952 |  UT Arlington
2403  Lila Posthuma             =  -1.42      147  |   -0.29 1769 |   -1.13 2647 |   -9.84 2128 |  Bradley
2404  Milee Smith               =  -1.42      132  |   -1.22 2640 |   -0.20 1769 |   -4.05 1732 |  Dayton
2405  Unique Horton             =  -1.42      167  |   -0.82 2325 |   -0.60 2227 |   -8.88 2061 |  Ga. Southern
2406  Brooklin Dailey           =  -1.42      193  |   -0.83 2341 |   -0.59 2216 |   -5.92 1856 |  Drake
2407  Halle Dolliver            =  -1.42      156  |   +0.41 1105 |   -1.84 2930 |  -10.24 2157 |  Omaha
2408  Victoria Rivera           =  -1.42      184  |   -1.24 2651 |   -0.18 1752 |  -14.82 2393 |  Pacific
2409  Alahnna Simpson           =  -1.43      120  |   +0.09 1446 |   -1.51 2824 |  -20.70 2683 |  Eastern Ill.
2410  Graecyn Parahi            =  -1.43      136  |   -0.79 2297 |   -0.64 2258 |  -17.62 2541 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Maya Layton               =  -1.43      162  |   -1.42 2759 |   -0.01 1569 |  -24.85 2809 |  Northern Ky.
2412  Elena Bertrand            =  -1.43       86  |   -0.85 2351 |   -0.59 2215 |  -16.60 2489 |  Lipscomb
2413  Fantasia James            =  -1.43      126  |   -1.75 2895 |   +0.31 1198 |  -15.96 2455 |  FIU
2414  Lucy Aherne               =  -1.44      132  |   -0.69 2193 |   -0.75 2359 |  -14.44 2368 |  Saint Mary's (CA)
2415  Iva Medugorac             =  -1.44      154  |   -1.34 2714 |   -0.10 1675 |  -21.35 2702 |  Charleston So.
2416  Norah Moo                 =  -1.44      178  |   -0.82 2327 |   -0.62 2238 |   -8.53 2040 |  UNLV
2417  Hillary Offing            =  -1.44      107  |   -0.64 2133 |   -0.80 2400 |  -16.01 2458 |  Valparaiso
2418  Teresa Kiewiet            =  -1.44      108  |   -0.97 2449 |   -0.47 2096 |  -14.90 2397 |  Lafayette
2419  Meg Lucas                 =  -1.44      286  |   -0.51 1994 |   -0.93 2511 |   -7.11 1939 |  Buffalo
2420  Jaida Redwine             =  -1.44      142  |   -1.53 2821 |   +0.09 1455 |  -12.84 2281 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Maya Anderson             =  -1.44      152  |   -1.34 2717 |   -0.10 1679 |  -13.56 2317 |  Detroit Mercy
2422  Page Greenburg            =  -1.45      126  |   -0.60 2086 |   -0.85 2441 |   -5.27 1819 |  Robert Morris
2423  Whitney Hart              =  -1.45      117  |   -0.39 1858 |   -1.06 2601 |   -2.56 1620 |  Southern Miss.
2424  Gloria Tony               =  -1.45      167  |   -1.04 2506 |   -0.41 2023 |   -6.40 1882 |  UNC Greensboro
2425  Desi Taylor               =  -1.45      141  |   -1.30 2683 |   -0.15 1732 |  -26.32 2842 |  UMES
2426  N'Kiyah Burge             =  -1.46      101  |   -1.32 2699 |   -0.14 1720 |  -18.68 2596 |  UIW
2427  Keiryn McGuff             =  -1.47       79  |   -0.61 2097 |   -0.86 2446 |   -5.89 1853 |  San Francisco
2428  Breaunna Ward             =  -1.47      116  |   -1.72 2885 |   +0.24 1275 |  -12.49 2266 |  FIU
2429  Niylia Wilkins            =  -1.47       72  |   -0.81 2310 |   -0.67 2279 |  -19.90 2649 |  Norfolk St.
2430  Kam'Ren Rhodes            =  -1.48       68  |   -0.17 1650 |   -1.31 2748 |  -23.43 2770 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ana Milanovic             =  -1.48       73  |   -0.96 2445 |   -0.51 2149 |   -6.99 1933 |  LMU (CA)
2432  Nykira Arrington          =  -1.48       88  |   -1.34 2718 |   -0.14 1713 |  -18.17 2568 |  Queens (NC)
2433  Ana Oliveira Dias         =  -1.48      119  |   +0.08 1453 |   -1.56 2841 |  -17.11 2506 |  Georgia St.
2434  Shaila Forman             =  -1.48      196  |   -0.69 2197 |   -0.79 2391 |  -17.97 2558 |  Lamar University
2435  Paris Bass                =  -1.48       95  |   -1.33 2704 |   -0.16 1734 |  -21.01 2692 |  Chicago St.
2436  Aisha Dabo                =  -1.48      100  |   -1.13 2581 |   -0.35 1958 |  -11.59 2223 |  Drexel
2437  Ciona Wells               =  -1.48      123  |   -1.31 2688 |   -0.18 1746 |  -10.74 2176 |  North Dakota
2438  Devyn Quigley             =  -1.48      215  |   +0.47 1061 |   -1.95 2959 |  -14.54 2374 |  Penn St.
2439  Keshia Vitalicio          =  -1.49      100  |   -0.56 2052 |   -0.93 2505 |   -9.30 2087 |  Lehigh
2440  Rachel Kaus               =  -1.49      141  |   -0.30 1785 |   -1.19 2684 |  -11.03 2198 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Leyla Minor               =  -1.49      157  |   -0.96 2443 |   -0.53 2170 |   -5.96 1860 |  UNC Greensboro
2442  Emma Dasovich             =  -1.50      126  |   -0.57 2055 |   -0.93 2510 |  -22.90 2755 |  Northern Ariz.
2443  Kensley Feltner           =  -1.50      270  |   -0.05 1554 |   -1.45 2803 |  -16.05 2461 |  Morehead St.
2444  Mya Alston                =  -1.50       98  |   -0.40 1880 |   -1.10 2620 |  -13.87 2335 |  Quinnipiac
2445  Maci Rhoades              =  -1.51      171  |   -0.68 2185 |   -0.82 2417 |  -15.40 2416 |  Valparaiso
2446  Jameela James             =  -1.51      111  |   -0.82 2333 |   -0.68 2291 |   -8.01 2004 |  Saint Louis
2447  Kylani Rookstool          =  -1.51      237  |   -0.45 1936 |   -1.06 2600 |  -19.93 2650 |  Utah St.
2448  Addison Klosterbuer       =  -1.51       89  |   -1.11 2563 |   -0.40 2021 |  -13.48 2313 |  North Dakota
2449  Rosalie Mercille          =  -1.51      213  |   +0.32 1181 |   -1.83 2925 |   -9.75 2124 |  Loyola Chicago
2450  Jordan Meulemans          =  -1.51      236  |   +0.44 1088 |   -1.95 2960 |   -3.72 1704 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Persais Williams          =  -1.51      135  |   -0.39 1864 |   -1.12 2644 |  -22.83 2753 |  Florida A&M
2452  Ryan Davis                =  -1.52      137  |   -0.88 2385 |   -0.63 2254 |  -16.38 2479 |  Queens (NC)
2453  Mani Piljevic             =  -1.52      175  |   -1.46 2781 |   -0.05 1617 |  -10.11 2151 |  Fla. Atlantic
2454  Esther Kursite            =  -1.52       65  |   -0.22 1702 |   -1.29 2739 |  -19.66 2640 |  South Alabama
2455  Riley Talbert             =  -1.53      145  |   -0.48 1960 |   -1.05 2593 |  -16.30 2474 |  Kennesaw St.
2456  Sophie Chard Peloquin     =  -1.53       81  |   +0.15 1377 |   -1.68 2878 |  -25.55 2827 |  UT Martin
2457  Nora Ezike                =  -1.53      243  |   -0.43 1915 |   -1.10 2625 |   -7.77 1982 |  Stanford
2458  Callie Levin              =  -1.53      210  |   +0.51 1009 |   -2.04 2970 |  -14.11 2349 |  UNI
2459  Selenay Tanik             =  -1.53      144  |   -0.38 1847 |   -1.15 2659 |  -21.44 2705 |  Charleston So.
2460  Mable Doumbia             =  -1.53      103  |   -1.24 2649 |   -0.29 1881 |  -14.02 2343 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Carys Roy                 =  -1.54      178  |   -0.62 2108 |   -0.92 2501 |  -17.23 2515 |  Saint Peter's
2462  Aaryn Battle              =  -1.54      160  |   -2.05 2955 |   +0.51  978 |  -16.20 2467 |  Hampton
2463  Peyton Hill               =  -1.54      246  |   -0.19 1666 |   -1.35 2764 |  -19.96 2653 |  Eastern Mich.
2464  Matilde Motta             =  -1.54      147  |   -1.82 2906 |   +0.28 1246 |  -20.47 2674 |  McNeese
2465  Arionna Patterson         =  -1.55       98  |   -1.48 2792 |   -0.06 1634 |  -12.21 2251 |  Louisiana
2466  Falon Bedke               =  -1.55       72  |   -2.24 2988 |   +0.69  803 |   -9.40 2096 |  Chattanooga
2467  Kaylyn Lelie              =  -1.55       70  |   -1.34 2715 |   -0.21 1788 |  -32.93 2959 |  Bellarmine
2468  Zoie Lofton               =  -1.56       73  |   -1.32 2702 |   -0.23 1815 |  -30.70 2929 |  Stetson
2469  Kendal Robinson           =  -1.56      108  |   -0.67 2177 |   -0.88 2469 |  -12.23 2253 |  Wichita St.
2470  Amijah Price              =  -1.56      161  |   -0.77 2278 |   -0.78 2386 |   -6.83 1923 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Princess Anderson         =  -1.56      157  |   -0.82 2330 |   -0.74 2346 |  -14.59 2377 |  Grambling
2472  Aidan Langley             =  -1.56      133  |   -0.26 1737 |   -1.30 2743 |   -7.40 1958 |  Loyola Maryland
2473  Brenna Rucker             =  -1.56      229  |   -1.34 2716 |   -0.22 1798 |  -14.20 2357 |  Lindenwood
2474  Joya Crawford             =  -1.56      139  |   -0.70 2205 |   -0.86 2454 |   -7.86 1989 |  Cincinnati
2475  Shaena Brew               =  -1.56      234  |   -0.28 1767 |   -1.28 2734 |  -13.25 2303 |  Akron
2476  Sidney Smith              =  -1.56       74  |   -0.95 2437 |   -0.61 2237 |  -19.44 2630 |  Elon
2477  Nseije Ortiz              =  -1.56      122  |   -0.83 2338 |   -0.74 2345 |  -18.78 2601 |  CSU Bakersfield
2478  Carla Baguda              =  -1.57      103  |   -1.24 2646 |   -0.33 1938 |  -21.46 2706 |  Samford
2479  Amaya Robinson            =  -1.57      102  |   +0.29 1216 |   -1.86 2937 |   -8.57 2042 |  Duquesne
2480  Karissa Antoine           =  -1.57      152  |   -0.57 2069 |   -1.00 2564 |   -7.49 1963 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Aaliyah Grant             =  -1.58      178  |   -1.49 2797 |   -0.09 1660 |  -24.78 2808 |  N.C. Central
2482  Olivia Johnson            =  -1.58      102  |   -1.37 2736 |   -0.21 1782 |  -19.53 2635 |  UNC Asheville
2483  Alexa Hocevar             =  -1.58      177  |   -0.62 2107 |   -0.96 2538 |   -7.65 1972 |  Cleveland St.
2484  Evelyn Tounkara           =  -1.58      209  |   -1.11 2565 |   -0.47 2099 |  -10.37 2164 |  Saint Mary's (CA)
2485  Hayden Kaut               =  -1.58       80  |   +0.03 1498 |   -1.61 2859 |  -20.32 2665 |  Montana
2486  Natiah Nelson             =  -1.59      199  |   -1.29 2677 |   -0.30 1887 |   -6.52 1895 |  Toledo
2487  Jordyn Coleman            =  -1.59       96  |   -1.00 2468 |   -0.59 2217 |  -18.80 2602 |  Delaware
2488  Haya Abdel Aal            =  -1.60       78  |   -1.15 2586 |   -0.45 2073 |  -29.09 2893 |  Bellarmine
2489  Hayley Johnson            =  -1.60       78  |   -1.62 2846 |   +0.01 1539 |  -19.19 2620 |  Wyoming
2490  Rachael Chilicki          =  -1.61       95  |   -0.51 1995 |   -1.10 2619 |  -26.15 2838 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Yolanda Floyd             =  -1.61      143  |   -0.80 2303 |   -0.81 2408 |  -18.27 2573 |  Presbyterian
2492  Maddie Heiss              =  -1.61      210  |   -0.58 2074 |   -1.03 2585 |  -16.46 2483 |  Wofford
2493  Hannah Richardson         =  -1.62       70  |   -0.72 2227 |   -0.90 2485 |  -25.01 2816 |  Lipscomb
2494  Ndeye Sokhna Konteye      =  -1.62       73  |   -1.26 2658 |   -0.36 1967 |  -20.62 2679 |  Bethune-Cookman
2495  Armanda Sindalawa         =  -1.62      157  |   -0.83 2340 |   -0.79 2392 |   +0.29 1412 |  UTEP
2496  KP Parr                   =  -1.62       99  |   -0.72 2228 |   -0.91 2486 |  -31.49 2941 |  Northwestern St.
2497  McKenna Hoyt              =  -1.64       64  |   -0.34 1818 |   -1.29 2738 |  -22.35 2735 |  Longwood
2498  Kylah Silver              =  -1.65      178  |   -1.30 2686 |   -0.35 1954 |   -5.49 1832 |  Providence
2499  Ari Mercado               =  -1.65       78  |   -1.39 2743 |   -0.27 1854 |  -14.24 2359 |  William & Mary
2500  Reese Downey              =  -1.65      264  |   -1.40 2748 |   -0.26 1842 |  -18.88 2606 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jenna Hopp                =  -1.65      105  |   -1.11 2566 |   -0.54 2176 |   -8.17 2018 |  South Dakota
2502  Mireia Mustaros           =  -1.66      198  |   -0.75 2256 |   -0.91 2488 |  -19.74 2644 |  Evansville
2503  Irene Asensio Mañosa      =  -1.66       77  |   -1.19 2622 |   -0.47 2098 |  -13.67 2324 |  Ohio
2504  Lauren Wright             =  -1.66      127  |   -1.05 2509 |   -0.61 2236 |  -13.67 2325 |  American
2505  Rylie Beers               =  -1.67      111  |   -1.59 2838 |   -0.08 1656 |  -19.09 2617 |  Belmont
2506  Raven Sims                =  -1.67      199  |   +0.77  817 |   -2.44 3023 |  -17.29 2521 |  UT Martin
2507  Madison Watts             =  -1.67      128  |   -0.79 2300 |   -0.88 2471 |  -22.92 2757 |  Northern Ariz.
2508  Chloe Donnell             =  -1.68      126  |   -0.78 2284 |   -0.90 2484 |  -26.37 2843 |  Northwestern St.
2509  Jordanna Schrecker        =  -1.68      152  |   -2.31 2994 |   +0.63  857 |  -18.36 2577 |  Sacred Heart
2510  Lily Espelet              =  -1.68      183  |   -0.46 1944 |   -1.22 2708 |  -19.64 2637 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Reneyia Pickering         =  -1.69      172  |   +0.12 1415 |   -1.81 2917 |  -10.88 2186 |  Lafayette
2512  Tess Wiczek               =  -1.69      118  |   -0.16 1642 |   -1.53 2829 |  -17.29 2522 |  Lipscomb
2513  Delora Pricop             =  -1.69       68  |   -0.55 2035 |   -1.15 2656 |  -35.70 2981 |  Northwestern St.
2514  Riley Stoker              =  -1.69       72  |   -0.06 1560 |   -1.63 2868 |  -11.70 2232 |  App State
2515  Sophie Alexander          =  -1.70       82  |   -1.48 2791 |   -0.21 1792 |   -8.47 2038 |  Bowling Green
2516  Josefine Enander          =  -1.70       95  |   -0.87 2373 |   -0.84 2429 |  -24.31 2797 |  McNeese
2517  Teaira Kelley             =  -1.71      195  |   -0.25 1734 |   -1.46 2805 |  -18.00 2560 |  New Haven
2518  Lilly Amor                =  -1.71      177  |   +0.76  818 |   -2.47 3028 |   -5.18 1813 |  San Diego
2519  Aaliyah Broadus           =  -1.71       99  |   -0.92 2415 |   -0.79 2393 |  -15.35 2413 |  Wichita St.
2520  Kate McGinnis             =  -1.71      142  |   +0.15 1386 |   -1.85 2935 |  -14.89 2396 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Kailani Merrell           =  -1.71       88  |   -1.27 2666 |   -0.44 2070 |  -11.25 2205 |  George Mason
2522  Sofia Wilson              =  -1.72      169  |   -0.83 2342 |   -0.88 2468 |  -14.66 2383 |  Mercyhurst
2523  Aloni Oliver              =  -1.72       88  |   -0.94 2426 |   -0.78 2388 |  -22.88 2754 |  CSU Bakersfield
2524  Angie Smith               =  -1.72      154  |   -0.88 2381 |   -0.85 2439 |  -17.45 2530 |  Oakland
2525  Anna Hamilton             =  -1.72      140  |   -0.77 2273 |   -0.95 2529 |  -26.52 2847 |  Northern Ky.
2526  Amira Ofunniyin           =  -1.72      105  |   -1.48 2796 |   -0.24 1825 |  -15.69 2431 |  Gardner-Webb
2527  Emmanuelle Broude         =  -1.72      119  |   -1.11 2567 |   -0.61 2234 |  -18.73 2597 |  Wofford
2528  Shiloh Kalenga            =  -1.73      156  |   -0.64 2140 |   -1.08 2613 |  -14.64 2382 |  Kansas City
2529  Hannah Smith              =  -1.73      200  |   -0.57 2065 |   -1.16 2661 |  -16.32 2477 |  Troy
2530  Lakresha Edwards          =  -1.73      245  |   -0.87 2377 |   -0.86 2447 |   -7.22 1945 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Avril Smith               =  -1.73      151  |   +0.19 1335 |   -1.92 2951 |  -12.45 2263 |  Omaha
2532  Gracie Kelsey             =  -1.73      145  |   +0.21 1305 |   -1.94 2956 |  -11.90 2243 |  New Mexico
2533  Jenna Twedt               =  -1.73      130  |   -0.11 1601 |   -1.62 2866 |  -21.89 2719 |  UNI
2534  Adlee Blacklock           =  -1.73      224  |   -0.46 1945 |   -1.27 2729 |  -15.23 2409 |  San Jose St.
2535  Kamryn Wilson             =  -1.74      182  |   -1.04 2501 |   -0.70 2308 |  -19.12 2618 |  Lamar University
2536  Elise Jaeger              =  -1.74      194  |   -0.67 2178 |   -1.07 2606 |  -16.30 2475 |  UNI
2537  Maya Zilbershlag          =  -1.74      110  |   -0.78 2282 |   -0.97 2539 |   -3.86 1716 |  Purdue
2538  Jade Hamilton-Gill        =  -1.74      113  |   -0.48 1956 |   -1.27 2721 |  -23.41 2769 |  Chicago St.
2539  Payton Dunbar             =  -1.75      167  |   -0.42 1898 |   -1.33 2755 |   -7.08 1938 |  Providence
2540  Imani Warren              =  -1.75      184  |   -1.42 2761 |   -0.33 1934 |   +2.64 1228 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Peyton Olufson            =  -1.75      102  |   -0.28 1754 |   -1.48 2806 |   -8.58 2043 |  Saint Louis
2542  Mallory Daly              =  -1.75       66  |   -1.38 2740 |   -0.37 1982 |  -13.75 2330 |  Robert Morris
2543  Chrishawn Coleman         =  -1.76      189  |   -0.58 2072 |   -1.18 2670 |  -13.61 2320 |  Kansas City
2544  Maraja Pass               =  -1.76      124  |   -0.89 2392 |   -0.87 2460 |  -23.99 2785 |  N.C. A&T
2545  Ebba Zalamans             =  -1.76      149  |   -0.38 1850 |   -1.38 2770 |  -18.56 2590 |  West Florida
2546  Abby Eller                =  -1.76       99  |   -1.47 2783 |   -0.29 1876 |  -17.48 2534 |  Wofford
2547  NiYonna Asbelle           =  -1.76      227  |   -1.52 2812 |   -0.24 1830 |  -15.90 2450 |  UNC Asheville
2548  Avery Knapp               =  -1.77       68  |   -0.91 2413 |   -0.85 2442 |  -34.48 2969 |  Cal Poly
2549  Anise Geiger              =  -1.77      132  |   +0.26 1247 |   -2.03 2968 |  -30.57 2927 |  Delaware St.
2550  Susan Fahnbulleh          =  -1.77      136  |   -1.32 2698 |   -0.45 2072 |  -33.58 2964 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Ava Lamonica              =  -1.77      269  |   -1.06 2519 |   -0.71 2322 |   -8.30 2023 |  Buffalo
2552  Kiara Williams            =  -1.77      146  |   -0.88 2389 |   -0.89 2477 |  -13.76 2331 |  La Salle
2553  Kennedy Horton            =  -1.78      123  |   -0.37 1836 |   -1.41 2782 |  -23.76 2778 |  UT Martin
2554  Megan Rullo               =  -1.78       73  |   -1.17 2607 |   -0.61 2232 |  -18.10 2565 |  Drexel
2555  Jana Falsdottir           =  -1.78      152  |   -0.56 2046 |   -1.22 2707 |  -13.38 2309 |  Cal St. Fullerton
2556  Zoe Mesuch                =  -1.78      245  |   +0.02 1500 |   -1.80 2913 |   -9.62 2114 |  Navy
2557  Malia Tharpe              =  -1.78       69  |   -0.59 2079 |   -1.19 2686 |  -21.16 2696 |  FIU
2558  Molly Driscoll            =  -1.78      164  |   -0.64 2130 |   -1.15 2655 |  -13.01 2290 |  American
2559  Caroline Thiel            =  -1.78       72  |   -0.67 2165 |   -1.12 2636 |  -19.45 2631 |  Charlotte
2560  Dru Carlton               =  -1.80      151  |   -0.16 1645 |   -1.63 2869 |  -28.67 2884 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Cristen Carter            =  -1.80      139  |   -1.43 2767 |   -0.36 1972 |  -19.02 2609 |  Penn St.
2562  Missy Nuku                =  -1.80      142  |   -2.14 2971 |   +0.34 1161 |  -17.75 2552 |  Sacred Heart
2563  Cristina Jones            =  -1.80      287  |   -0.40 1883 |   -1.40 2777 |   -3.35 1675 |  Seattle U
2564  Nisaa Muhammad            =  -1.80       90  |   -1.09 2544 |   -0.72 2329 |  -12.87 2284 |  UT Arlington
2565  Ava Sollenne              =  -1.81       84  |   -1.09 2546 |   -0.72 2330 |  -17.14 2507 |  Quinnipiac
2566  Alma Rashelbach           =  -1.81       90  |   -1.69 2874 |   -0.13 1704 |  -32.41 2953 |  Northern Ky.
2567  Mia Smith                 =  -1.81       87  |   +0.16 1355 |   -1.98 2964 |  -26.09 2837 |  Lipscomb
2568  McKayla Miller            =  -1.82      169  |   -0.91 2411 |   -0.91 2487 |  -15.93 2452 |  Lipscomb
2569  Diamond Fields            =  -1.82       84  |   -0.79 2296 |   -1.03 2587 |  -11.51 2218 |  St. Bonaventure
2570  Alanah Pooler             =  -1.82      139  |   -1.14 2584 |   -0.68 2292 |  -19.76 2645 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Frode Flos van der Schans =  -1.82       86  |   -1.66 2866 |   -0.16 1738 |  -23.16 2763 |  FIU
2572  Tre'Miyah Berry           =  -1.83      110  |   -1.19 2615 |   -0.64 2264 |  -18.29 2574 |  UNC Asheville
2573  Erin Maguire              =  -1.83       95  |   -0.73 2235 |   -1.10 2624 |  -24.21 2792 |  UTRGV
2574  Madeline Gibbs            =  -1.83       80  |   +0.31 1191 |   -2.14 2987 |  -17.07 2504 |  Eastern Wash.
2575  Sille-Liis Mölder         =  -1.83      103  |   -1.00 2470 |   -0.83 2422 |  -21.85 2718 |  A&M-Corpus Christi
2576  Anja Bukvic               =  -1.83       94  |   -0.92 2417 |   -0.91 2492 |  -12.85 2282 |  Northeastern
2577  Brooke Paquette           =  -1.83      222  |   -0.86 2368 |   -0.97 2544 |  -18.73 2598 |  Stonehill
2578  Monet Witherspoon         =  -1.83       86  |   -1.04 2505 |   -0.79 2394 |  -14.74 2388 |  Brown
2579  Kimora Fagan              =  -1.83       75  |   -0.40 1881 |   -1.43 2797 |  -19.39 2628 |  Kansas City
2580  Petra Bozan               =  -1.84      198  |   -0.04 1544 |   -1.80 2916 |  -13.91 2336 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Kennedy Moore             =  -1.84       96  |   -0.91 2410 |   -0.93 2509 |  -22.37 2737 |  Montana
2582  Mason Borcherding         =  -1.84       87  |   -0.69 2187 |   -1.16 2662 |   -9.30 2088 |  Boise St.
2583  Ava Stoller               =  -1.84      264  |   -1.18 2613 |   -0.66 2272 |  -16.83 2498 |  Eastern Ill.
2584  Mariah Knight             =  -1.84       84  |   -1.01 2476 |   -0.84 2432 |  -27.70 2868 |  Georgia St.
2585  Kate Donovan              =  -1.85      159  |   -1.00 2466 |   -0.85 2443 |   -4.66 1775 |  NJIT
2586  Jana Nogues               =  -1.85      214  |   -1.00 2472 |   -0.85 2438 |  -14.67 2385 |  Valparaiso
2587  Rhianna Battles           =  -1.85      110  |   -1.29 2678 |   -0.56 2186 |  -20.89 2688 |  Jackson St.
2588  Oliwia Pelka              =  -1.85      179  |   -0.23 1713 |   -1.62 2865 |  -22.10 2726 |  Eastern Mich.
2589  Ava Black                 =  -1.86      197  |   -0.31 1793 |   -1.55 2834 |  -14.01 2342 |  Penn St.
2590  Simone Lewis              =  -1.86       73  |   -1.05 2508 |   -0.81 2407 |  -21.56 2710 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Hannah Wallace            =  -1.86       86  |   -1.04 2503 |   -0.82 2410 |  -16.59 2487 |  Sam Houston
2592  Yves Cox                  =  -1.86       98  |   -0.98 2454 |   -0.89 2473 |  -26.43 2845 |  N.C. A&T
2593  Camille Nesmith           =  -1.86      114  |   -1.55 2826 |   -0.31 1914 |   +0.00 1438 |  SMU
2594  Dezuray McGill            =  -1.86      123  |   -1.36 2728 |   -0.50 2140 |  -10.91 2190 |  North Florida
2595  Makennah Alexis           =  -1.87       64  |   -1.00 2469 |   -0.86 2453 |  -29.31 2899 |  Georgia St.
2596  Sophia Georgiades         =  -1.87      156  |   -0.93 2424 |   -0.94 2523 |   -8.82 2056 |  Boston U.
2597  Rebecca Moors             =  -1.88      230  |   -0.38 1851 |   -1.50 2817 |  -11.29 2206 |  Hawaii
2598  London Harris             =  -1.88       93  |   -1.04 2507 |   -0.83 2425 |  -15.70 2433 |  North Dakota
2599  Laila Tull                =  -1.88      126  |   -1.52 2814 |   -0.36 1963 |  -15.85 2446 |  Gardner-Webb
2600  Sophie Buzzard            =  -1.88      194  |   -0.64 2138 |   -1.24 2714 |   -4.50 1762 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Ane Valle                 =  -1.89      191  |   -1.22 2639 |   -0.66 2275 |  -19.68 2643 |  FDU
2602  Madison Butcher           =  -1.89       95  |   -1.06 2516 |   -0.83 2427 |  -29.63 2910 |  Cal Poly
2603  Mallory McQuietor         =  -1.89      140  |   -1.10 2553 |   -0.79 2399 |  -20.96 2690 |  Denver
2604  Elliott Jessup            =  -1.89      103  |   -1.67 2869 |   -0.23 1806 |  -23.45 2771 |  Alabama St.
2605  Ongolea Afu               =  -1.90      109  |   -0.30 1784 |   -1.59 2853 |   -9.89 2136 |  West Ga.
2606  Dejah Morris              =  -1.90       95  |   -1.22 2636 |   -0.68 2287 |  -38.00 3005 |  Texas Southern
2607  Mya Crawford              =  -1.90      173  |   -1.07 2537 |   -0.82 2416 |  -10.05 2147 |  Drake
2608  Amaris Timmons            =  -1.90       86  |   -1.52 2818 |   -0.38 1987 |  -16.09 2462 |  Purdue Fort Wayne
2609  Alejandra Rioja           =  -1.91      136  |   -0.06 1559 |   -1.84 2932 |  -25.90 2834 |  Niagara
2610  Elle Snyder               =  -1.91      230  |   -1.92 2927 |   +0.01 1546 |  -10.93 2192 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Tyla Heard                =  -1.91      218  |   -0.89 2397 |   -1.02 2576 |  -14.51 2373 |  Akron
2612  Ashley Buragas            =  -1.91      167  |   -1.16 2604 |   -0.75 2361 |  -21.39 2704 |  Le Moyne
2613  Bria Watkins              =  -1.91      182  |   -1.12 2573 |   -0.79 2398 |   -8.17 2017 |  Drexel
2614  Kayla Hopson              =  -1.91      214  |   -0.82 2324 |   -1.09 2618 |  -11.76 2237 |  Quinnipiac
2615  Jesslynn Jalomo           =  -1.91       66  |   -1.22 2638 |   -0.69 2298 |  -29.03 2890 |  UTRGV
2616  Taniya Lawson             =  -1.92      108  |   -1.19 2623 |   -0.72 2333 |  -37.59 3002 |  Southern U.
2617  Samaria Taylor            =  -1.92       87  |   -1.34 2713 |   -0.58 2210 |  -31.69 2945 |  Morehead St.
2618  Raimi McCrary             =  -1.93       83  |   +0.20 1318 |   -2.13 2984 |   -9.52 2104 |  Abilene Christian
2619  Zhen Verburgt             =  -1.93      154  |   -1.14 2583 |   -0.79 2395 |  -17.62 2542 |  Ball St.
2620  Kailey Kalet              =  -1.93      129  |   -0.28 1757 |   -1.65 2872 |   -9.85 2131 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Myka Perry                =  -1.93      119  |   -0.81 2311 |   -1.12 2641 |  -20.39 2671 |  SFA
2622  Erin Edmonds              =  -1.93      188  |   -0.90 2398 |   -1.03 2588 |   -1.76 1567 |  New Hampshire
2623  Sidni Middleton           =  -1.93      163  |   -0.94 2433 |   -0.99 2557 |  -20.30 2664 |  UT Martin
2624  Ophir Weintraub           =  -1.94      126  |   -1.72 2888 |   -0.21 1790 |  -29.34 2900 |  FDU
2625  Jah'Naesia Spiers         =  -1.94       81  |   -1.46 2779 |   -0.48 2103 |  -18.90 2607 |  Mercer
2626  Mydrea Moore              =  -1.94      126  |   -1.42 2762 |   -0.51 2150 |  -20.68 2681 |  CSU Bakersfield
2627  Sydney Piekny             =  -1.94      104  |   -1.01 2475 |   -0.93 2513 |  -15.45 2420 |  North Dakota
2628  Noemi Arvai               =  -1.94      141  |   -1.24 2652 |   -0.70 2311 |  -20.71 2684 |  Long Beach St.
2629  Anna Rodgers              =  -1.95      139  |   -1.38 2738 |   -0.57 2195 |  -26.25 2841 |  Bellarmine
2630  Rosie Akot                =  -1.96       86  |   -1.41 2754 |   -0.55 2179 |  -27.89 2871 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Sumayah McIntosh          =  -1.96      104  |   -1.98 2943 |   +0.02 1527 |  -18.66 2595 |  Alabama A&M
2632  Maliyah Lofton            =  -1.96      123  |   -2.03 2951 |   +0.07 1472 |   -9.24 2084 |  Mercer
2633  Yasmeen Brightwell        =  -1.97       91  |   -0.66 2157 |   -1.31 2750 |  -27.10 2860 |  Presbyterian
2634  Charlese McClendon        =  -1.97      129  |   -1.74 2892 |   -0.23 1811 |  -22.20 2728 |  Alabama St.
2635  Kamryn Grant              =  -1.97      137  |   -0.94 2428 |   -1.03 2586 |  -22.96 2759 |  Florida A&M
2636  Jailyn Williams           =  -1.97      207  |   -1.24 2648 |   -0.73 2343 |   -8.30 2024 |  Ga. Southern
2637  Paula Acin                =  -1.97       74  |   -2.04 2954 |   +0.07 1466 |  -26.19 2840 |  FIU
2638  Chasity Wilson            =  -1.97      156  |   -1.20 2626 |   -0.78 2379 |  -29.26 2898 |  UMES
2639  Jayda Maves               =  -1.97      137  |   -1.74 2891 |   -0.24 1824 |  -12.22 2252 |  North Dakota
2640  Liv Blomkvist             =  -1.98      168  |   -1.00 2473 |   -0.97 2548 |  -15.90 2449 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Sidney Skrobot            =  -1.98       75  |   -1.97 2941 |   -0.00 1562 |  -18.41 2578 |  Western Ill.
2642  Deniya Thornton           =  -1.98      123  |   -1.32 2695 |   -0.66 2273 |  -36.46 2987 |  Southern U.
2643  Natalia Williams          =  -1.98      109  |   -0.21 1689 |   -1.77 2907 |  -11.42 2214 |  Indiana St.
2644  Mariah Reed-Jones         =  -1.98       90  |   -1.27 2670 |   -0.71 2319 |  -30.12 2916 |  Mississippi Val.
2645  Nyah Hardy                =  -1.98      114  |   -1.66 2868 |   -0.32 1921 |  -24.18 2791 |  Eastern Ill.
2646  Teagan Colvin             =  -1.98      259  |   -1.01 2483 |   -0.97 2545 |  -14.20 2358 |  Portland St.
2647  Mikayla Taborn            =  -1.99      121  |   -1.48 2795 |   -0.51 2143 |  -19.28 2622 |  Campbell
2648  Jaida Helm                =  -2.00      139  |   -0.56 2045 |   -1.44 2800 |  -28.36 2878 |  Delaware St.
2649  Charlotte Adams-Lopez     =  -2.00      221  |   -0.32 1806 |   -1.67 2877 |   -8.99 2069 |  Brown
2650  MADDIE.PENNEY             =  -2.00      162  |   -0.64 2135 |   -1.36 2767 |  -23.06 2762 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Samiya Jones              =  -2.00      120  |   -0.52 2005 |   -1.48 2807 |  -16.94 2503 |  Belmont
2652  Gabby Sweeney             =  -2.00      158  |   -1.80 2904 |   -0.20 1776 |  -11.55 2221 |  Rider
2653  Miracle Akpotayobo        =  -2.01       70  |   -1.55 2828 |   -0.46 2082 |  -27.27 2863 |  Alabama A&M
2654  Londyn Walker             =  -2.01      156  |   -1.70 2879 |   -0.31 1913 |  -21.56 2711 |  Alabama St.
2655  Lina Fimbo                =  -2.01      124  |   -1.32 2692 |   -0.70 2302 |  -25.66 2829 |  UTRGV
2656  Gia Powell                =  -2.01      229  |   -1.34 2719 |   -0.67 2281 |   -8.90 2065 |  Brown
2657  Yonta Vaughn              =  -2.01      174  |   -1.60 2840 |   -0.41 2034 |  -31.51 2942 |  Morgan St.
2658  Jesstynie Scott           =  -2.02      140  |   -1.05 2510 |   -0.97 2541 |  -13.84 2333 |  Longwood
2659  Finley Kennedy            =  -2.02      219  |   -0.74 2238 |   -1.28 2735 |  -16.81 2496 |  West Florida
2660  Jessica Wangolo           =  -2.02       85  |   -0.88 2387 |   -1.14 2653 |  -28.43 2879 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Kenaya Klintman           =  -2.02      200  |   -0.85 2362 |   -1.17 2667 |  -16.00 2457 |  Georgia St.
2662  Amerie Flowers            =  -2.02      119  |   -1.16 2594 |   -0.87 2457 |   -9.02 2075 |  Indiana St.
2663  Olivia Hilliard           =  -2.02       88  |   -1.07 2528 |   -0.95 2530 |  -16.72 2494 |  East Carolina
2664  Karly Fischer             =  -2.03      165  |   -1.72 2887 |   -0.31 1899 |  -13.01 2289 |  Marist
2665  Tyra Taylor               =  -2.03      177  |   -1.32 2697 |   -0.70 2317 |  -20.11 2658 |  Ark.-Pine Bluff
2666  Naima Diawara             =  -2.03      142  |   -0.89 2395 |   -1.14 2651 |  -15.23 2408 |  Detroit Mercy
2667  Kennedi Alexander         =  -2.03      164  |   -0.90 2402 |   -1.13 2648 |  -21.56 2712 |  Lamar University
2668  Grace Okih                =  -2.03      100  |   -0.76 2265 |   -1.27 2725 |  -28.90 2885 |  Wright St.
2669  Jamaria Freeman           =  -2.04      204  |   -1.50 2801 |   -0.54 2177 |  -15.72 2434 |  UNC Asheville
2670  Avery Simmons             =  -2.05       93  |   -0.79 2295 |   -1.26 2716 |  -14.48 2369 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Riley Rismiller           =  -2.05      141  |   -1.02 2494 |   -1.02 2579 |  -14.38 2366 |  Kent St.
2672  Dallas Pierce             =  -2.05       69  |   -0.87 2375 |   -1.18 2676 |  -32.46 2955 |  Delaware St.
2673  Aaliyah Smith             =  -2.05      149  |   -0.30 1783 |   -1.75 2902 |  -22.34 2734 |  Northern Ariz.
2674  Sophia Zufelt             =  -2.05      141  |   -0.85 2354 |   -1.20 2693 |  -18.21 2570 |  Utah Tech
2675  Mylee Guinn               =  -2.05      113  |   -1.85 2913 |   -0.21 1781 |   +1.27 1327 |  Rice
2676  Paige Engels              =  -2.05       69  |   -1.02 2491 |   -1.03 2589 |  -28.90 2886 |  Cornell
2677  Karris Allen              =  -2.06      204  |   -0.19 1677 |   -1.86 2938 |  -21.53 2708 |  Southeast Mo. St.
2678  Makayla Roberson          =  -2.06      211  |   -1.13 2579 |   -0.93 2506 |  -15.82 2442 |  Samford
2679  Nevaeh Wingate            =  -2.07      125  |   -2.40 3007 |   +0.33 1175 |  -14.55 2375 |  NIU
2680  Katie Criswell            =  -2.07      192  |   -0.98 2460 |   -1.09 2617 |  -15.70 2432 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Amanda Baumgarte          =  -2.08      183  |   -1.52 2816 |   -0.56 2185 |   -7.97 1999 |  Manhattan
2682  Maren McKenna             =  -2.09       68  |   -1.66 2865 |   -0.42 2045 |  -24.73 2806 |  Utah Valley
2683  Karsyn Norman             =  -2.09      229  |   -0.51 1992 |   -1.58 2844 |  -16.29 2473 |  Ball St.
2684  Jessica Woods             =  -2.09      264  |   -0.78 2285 |   -1.31 2746 |  -15.76 2437 |  Campbell
2685  Kambili Nelson            =  -2.09       91  |   -0.97 2447 |   -1.12 2639 |  -28.97 2888 |  Mississippi Val.
2686  Amaya Harris              =  -2.09      161  |   -1.10 2558 |   -0.99 2561 |  -27.40 2865 |  N.C. Central
2687  Audia Young               =  -2.09       69  |   -0.61 2100 |   -1.48 2811 |  -24.27 2794 |  Charlotte
2688  Gwendlyn McGrew           =  -2.10      173  |   -0.51 1997 |   -1.59 2852 |  -17.25 2518 |  UIW
2689  Eve Blagrove              =  -2.11      135  |   -1.27 2668 |   -0.84 2436 |  -23.66 2776 |  San Jose St.
2690  Aaliyah Gayles            =  -2.11      201  |   -0.51 1986 |   -1.61 2857 |  -23.60 2775 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Brooke Murrell            =  -2.11      148  |   -1.07 2531 |   -1.04 2590 |  -22.76 2750 |  Denver
2692  Kyera Thornsbury          =  -2.11      169  |   -0.54 2019 |   -1.58 2845 |  -13.00 2288 |  Jacksonville St.
2693  Vanessa Wimberly          =  -2.11      185  |   -1.15 2587 |   -0.96 2537 |  -13.10 2294 |  Alabama A&M
2694  Carlotta Cocuzza          =  -2.12       86  |   -0.76 2258 |   -1.36 2768 |  -22.31 2733 |  CSUN
2695  Bray'ana Miles            =  -2.12      179  |   -1.83 2908 |   -0.29 1879 |  -18.31 2575 |  Coppin St.
2696  Tea Cleante               =  -2.12       94  |   -2.41 3008 |   +0.29 1227 |   -5.36 1823 |  Kansas St.
2697  Shaneka Campbell          =  -2.12       73  |   -0.60 2087 |   -1.52 2828 |  -15.37 2414 |  Richmond
2698  Kinley Paterson           =  -2.13       83  |   -0.79 2302 |   -1.33 2756 |  -20.36 2668 |  USC Upstate
2699  Merit Innocent            =  -2.13      167  |   -0.57 2057 |   -1.56 2838 |  -30.45 2925 |  Morgan St.
2700  Olivia Poulivaati         =  -2.14      172  |   -0.52 2004 |   -1.61 2862 |  -16.25 2470 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jarius Powers             =  -2.14      183  |   -1.69 2876 |   -0.45 2071 |  -16.14 2464 |  Lindenwood
2702  Acacia Hayes              =  -2.14      176  |   -0.96 2444 |   -1.18 2678 |  -23.32 2766 |  Utah St.
2703  Simone Pugh-Greaves       =  -2.14       68  |   -1.92 2928 |   -0.22 1800 |  -31.31 2939 |  New Haven
2704  Colleen Besachio          =  -2.14       95  |   -0.94 2431 |   -1.20 2692 |  -17.23 2517 |  Rider
2705  Celina Vilcinskas         =  -2.15      137  |   -1.91 2924 |   -0.24 1827 |  -24.22 2793 |  Charleston So.
2706  Kayla Solomon             =  -2.15      188  |   -1.61 2845 |   -0.54 2173 |   -7.24 1948 |  UMass Lowell
2707  Briana Young              =  -2.17      109  |   -1.16 2600 |   -1.01 2571 |  -13.50 2315 |  Buffalo
2708  Helen Holley              =  -2.17      116  |   -0.56 2043 |   -1.61 2861 |  -22.51 2743 |  Ball St.
2709  Lea Nadolny               =  -2.17      172  |   -1.90 2923 |   -0.27 1852 |  -15.42 2418 |  ULM
2710  Claudia Crespo Sanchez    =  -2.17      161  |   -1.03 2495 |   -1.15 2658 |  -25.57 2828 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Asha Walker               =  -2.17       75  |   -1.32 2701 |   -0.85 2444 |  -31.88 2946 |  A&M-Corpus Christi
2712  Karrell Greene            =  -2.18       75  |   -1.01 2484 |   -1.17 2665 |  -31.36 2940 |  Alabama St.
2713  Achol Agok                =  -2.18      203  |   -2.17 2977 |   -0.01 1567 |   -6.15 1870 |  UMass Lowell
2714  Draya Wacker              =  -2.18      110  |   -0.50 1982 |   -1.69 2879 |  -11.62 2227 |  Weber St.
2715  Stella Allison            =  -2.18      173  |   -1.36 2730 |   -0.82 2413 |  -24.11 2789 |  Northwestern St.
2716  Janavia Gage              =  -2.19       92  |   -1.96 2936 |   -0.23 1816 |  -19.32 2624 |  Charlotte
2717  Jordan Brooks             =  -2.20       78  |   -1.84 2911 |   -0.35 1961 |  -25.26 2820 |  Gardner-Webb
2718  Jordan Jackson            =  -2.20      182  |   -0.30 1778 |   -1.91 2948 |  -27.24 2862 |  Houston Christian
2719  Yasmyn Palmer             =  -2.21      155  |   -1.34 2711 |   -0.87 2461 |  -21.32 2700 |  Ark.-Pine Bluff
2720  Ella Pelletier            =  -2.21      242  |   -0.43 1913 |   -1.78 2910 |  -19.54 2636 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Jaela Smith               =  -2.21      132  |   -1.08 2540 |   -1.13 2645 |  -29.66 2911 |  Alcorn
2722  Lexi Castator             =  -2.22      125  |   -1.25 2654 |   -0.96 2535 |  -15.16 2405 |  USC Upstate
2723  Danyelle London           =  -2.22       79  |   -1.12 2576 |   -1.10 2621 |   -9.51 2103 |  UIC
2724  Johari Hall               =  -2.22      108  |   -0.91 2409 |   -1.31 2752 |  -19.96 2652 |  Lafayette
2725  Yazmin Edwards            =  -2.23      112  |   -1.79 2903 |   -0.43 2058 |  -13.92 2338 |  UMass Lowell
2726  Taliah Martin             =  -2.23       81  |   -2.01 2947 |   -0.22 1799 |  -28.47 2880 |  Troy
2727  Taylor Swanson            =  -2.23      120  |   -1.37 2732 |   -0.86 2452 |  -23.33 2768 |  UC Riverside
2728  Isis Johnson-Musah        =  -2.23      126  |   -1.07 2526 |   -1.16 2664 |  -15.26 2411 |  Charlotte
2729  Telynn Lee-Rose           =  -2.23      197  |   -1.45 2771 |   -0.79 2390 |  -23.87 2781 |  Mississippi Val.
2730  Kaila Richards            =  -2.24       76  |   -0.16 1643 |   -2.07 2978 |  -20.24 2661 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Dalanna Carter            =  -2.24      216  |   -0.84 2346 |   -1.40 2776 |   -8.79 2055 |  Old Dominion
2732  Sydne Tolbert             =  -2.24      206  |   -0.85 2356 |   -1.39 2775 |   -6.61 1904 |  West Ga.
2733  Amarah Streiff            =  -2.24      136  |   -1.51 2809 |   -0.74 2347 |  -15.01 2399 |  Colgate
2734  Aitana Rosello Lopez      =  -2.25       72  |   -0.97 2448 |   -1.28 2731 |  -31.68 2944 |  Utah St.
2735  Laura Martinez            =  -2.25      160  |   -0.11 1604 |   -2.13 2986 |  -25.52 2826 |  McNeese
2736  Jolie Mantz               =  -2.25      104  |   -1.23 2644 |   -1.02 2583 |  -17.42 2528 |  South Alabama
2737  Kyra Webb                 =  -2.26      151  |   -1.88 2919 |   -0.38 1988 |  -12.45 2264 |  Hawaii
2738  Mahogany Cottingham       =  -2.26      120  |   -2.57 3022 |   +0.31 1206 |  -29.94 2914 |  Delaware St.
2739  Fleur Gamal               =  -2.27      108  |   -2.11 2966 |   -0.16 1736 |  -19.79 2647 |  Colgate
2740  Aaliyah Baldwin           =  -2.28      197  |   -1.28 2673 |   -1.00 2567 |  -18.03 2561 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Meja Jägerskog            =  -2.29      101  |   -0.03 1538 |   -2.26 3002 |  -12.85 2283 |  Vermont
2742  Claudia Marina Gonzalez   =  -2.29      168  |   -1.59 2836 |   -0.70 2312 |  -22.06 2724 |  Merrimack
2743  Aliyah Collins            =  -2.30      192  |   -0.33 1810 |   -1.97 2963 |  -32.30 2952 |  Southeastern La.
2744  Arene Iyekekpolor         =  -2.30      110  |   -1.23 2642 |   -1.07 2607 |  -30.88 2933 |  Alcorn
2745  Remy Hearn                =  -2.30      164  |   -0.85 2360 |   -1.44 2801 |  -28.02 2873 |  Houston Christian
2746  Ana Conde                 =  -2.30       79  |   -0.44 1927 |   -1.86 2936 |  -31.97 2947 |  Denver
2747  Tiauna King               =  -2.31      157  |   -1.71 2881 |   -0.60 2225 |  -17.26 2520 |  Troy
2748  Nevaeh Dickman            =  -2.31      288  |   -0.98 2456 |   -1.33 2757 |  -17.37 2524 |  Eastern Ill.
2749  Lilah Turnbull            =  -2.32      138  |   -2.13 2968 |   -0.19 1754 |  -32.92 2958 |  Central Mich.
2750  Cece Bonner               =  -2.32      169  |   -0.55 2039 |   -1.77 2908 |  -17.99 2559 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Liem Bastekar             =  -2.32       73  |   -1.36 2727 |   -0.97 2540 |  -36.97 2995 |  Niagara
2752  Kaelyn Flowers            =  -2.33      145  |   -0.50 1978 |   -1.83 2927 |  -17.10 2505 |  Kennesaw St.
2753  Kyori Lloyd               =  -2.33      113  |   -1.73 2890 |   -0.59 2221 |  -23.32 2767 |  UC Riverside
2754  Avary Brewer              =  -2.34       81  |   -1.47 2786 |   -0.86 2448 |  -29.81 2912 |  Samford
2755  Caroline Eaglin           =  -2.34      109  |   -1.07 2527 |   -1.27 2724 |  -30.94 2934 |  Northern Ky.
2756  Wesleigh Fergsuon         =  -2.34      100  |   -0.91 2405 |   -1.44 2799 |  -31.60 2943 |  Mount St. Mary's
2757  Kamryn McLaurin           =  -2.35      164  |   -1.37 2737 |   -0.97 2549 |  -22.78 2751 |  UTRGV
2758  Megan Sias                =  -2.35      165  |   -0.46 1947 |   -1.89 2945 |  -25.26 2822 |  Stonehill
2759  Kenedie Haruna            =  -2.35      137  |   -1.30 2681 |   -1.06 2598 |  -23.99 2786 |  Niagara
2760  Giselle Dogan             =  -2.36       80  |   -1.36 2729 |   -1.00 2570 |  -18.45 2581 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Paige Lofing              =  -2.36      139  |   -0.57 2061 |   -1.79 2912 |  -21.28 2697 |  Montana
2762  Shaine Parker             =  -2.36       90  |   -1.52 2817 |   -0.84 2434 |  -42.78 3034 |  Southeastern La.
2763  Kendal Moxey              =  -2.36      174  |   -0.95 2435 |   -1.42 2789 |  -23.45 2772 |  Le Moyne
2764  Olivia Borsutzki          =  -2.37      195  |   -2.10 2965 |   -0.27 1853 |  -22.93 2758 |  Merrimack
2765  Annika Corcoran           =  -2.37      134  |   -1.59 2839 |   -0.78 2380 |  -12.28 2255 |  Cleveland St.
2766  Kayten Donley             =  -2.37      268  |   -0.65 2144 |   -1.72 2894 |  -18.07 2563 |  Oral Roberts
2767  Rayne Durant              =  -2.37      188  |   -1.41 2755 |   -0.96 2536 |  -11.66 2228 |  Howard
2768  Kaylani Polk              =  -2.38      163  |   -1.16 2602 |   -1.21 2701 |  -20.37 2670 |  UC Riverside
2769  Gianna Nichols            =  -2.38      198  |   -0.90 2400 |   -1.48 2809 |  -21.94 2721 |  Le Moyne
2770  Zala Srot                 =  -2.38      185  |   -0.89 2390 |   -1.50 2819 |  -13.21 2299 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Daniella Matus            =  -2.39       99  |   -0.59 2081 |   -1.80 2915 |  -23.96 2783 |  Delaware
2772  Sydnie Rodriguez          =  -2.39      169  |   -1.33 2708 |   -1.06 2602 |  -19.68 2642 |  San Jose St.
2773  Azjah Reeves              =  -2.40      126  |   -1.41 2757 |   -0.99 2559 |  -24.08 2788 |  Presbyterian
2774  Camryn Golston            =  -2.41      131  |   +0.74  838 |   -3.15 3055 |  -17.67 2549 |  South Alabama
2775  Dalayja Hurt-Floyd        =  -2.41      117  |   -1.64 2856 |   -0.77 2376 |  -40.53 3016 |  Southern U.
2776  Juliana Aragon            =  -2.41      158  |   +0.10 1434 |   -2.51 3031 |  -15.15 2403 |  Cal St. Fullerton
2777  London Gamble             =  -2.42      149  |   -1.35 2724 |   -1.07 2605 |  -20.96 2691 |  UC Riverside
2778  Kendall Dykstra           =  -2.42      135  |   -0.70 2212 |   -1.72 2893 |  -21.05 2694 |  Utah Tech
2779  Olivia Alvarez            =  -2.42      254  |   -0.99 2462 |   -1.43 2798 |  -10.33 2160 |  Maine
2780  Carla Subirats            =  -2.42      166  |   -1.23 2643 |   -1.20 2689 |  -11.22 2202 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Liz Udeze                 =  -2.42      137  |   -0.12 1606 |   -2.31 3011 |  -17.42 2527 |  Hawaii
2782  Skyla Mastronardi         =  -2.43      114  |   -1.30 2684 |   -1.13 2646 |  -14.78 2391 |  William & Mary
2783  Jakyra Jackson            =  -2.43      178  |   -1.16 2601 |   -1.27 2722 |  -22.47 2740 |  Ark.-Pine Bluff
2784  Hana Abdel Aal            =  -2.43      126  |   -1.01 2478 |   -1.42 2792 |  -32.17 2948 |  Bellarmine
2785  Lauren Walker             =  -2.43       99  |   -1.43 2763 |   -1.00 2569 |  -23.88 2782 |  UNI
2786  Kyleigh Brown             =  -2.43      265  |   -0.49 1971 |   -1.94 2955 |  -14.50 2371 |  Portland St.
2787  Kayla Sullivan            =  -2.43       75  |   -1.02 2493 |   -1.41 2783 |  -29.14 2895 |  Kennesaw St.
2788  Mathis Dritz              =  -2.44       68  |   -1.30 2679 |   -1.15 2657 |  -26.47 2846 |  Columbia
2789  Alyssa Bowen              =  -2.45      142  |   -0.87 2374 |   -1.58 2842 |  -19.66 2641 |  Utah Tech
2790  Kaylynn Janes             =  -2.45      126  |   -2.39 3006 |   -0.06 1623 |  -22.65 2745 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Faye Williams             =  -2.46      149  |   -1.68 2871 |   -0.78 2383 |  -28.08 2875 |  Southeast Mo. St.
2792  Kristen Johnson           =  -2.46      132  |   -0.92 2421 |   -1.54 2832 |  -25.81 2832 |  Florida A&M
2793  Myla Benton               =  -2.46       96  |   -1.52 2815 |   -0.94 2518 |  -13.91 2337 |  Temple
2794  Lydia Cajuste             =  -2.47       68  |   -0.98 2455 |   -1.49 2816 |  -32.42 2954 |  SFA
2795  Cici Hernandez            =  -2.47      178  |   -0.64 2129 |   -1.83 2928 |  -16.46 2482 |  Mercyhurst
2796  Tahjae Hawes              =  -2.48      141  |   -0.86 2363 |   -1.62 2867 |  -13.30 2306 |  Bethune-Cookman
2797  Shun'teria Anumele        =  -2.48      107  |   -1.48 2790 |   -1.00 2568 |  -24.87 2811 |  Alabama A&M
2798  Eryn McKinzie             =  -2.48      125  |   -0.23 1706 |   -2.25 3001 |  -41.01 3020 |  Southeastern La.
2799  Paris Locke               =  -2.48      173  |   -1.64 2861 |   -0.84 2435 |  -22.31 2732 |  N.C. A&T
2800  Payton Futch              =  -2.49      109  |   -1.58 2834 |   -0.91 2491 |  -21.49 2707 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Aaliyah Youngblood        =  -2.49      235  |   -0.57 2058 |   -1.92 2952 |   -2.66 1624 |  Indiana St.
2802  Mia Jordan                =  -2.49      134  |   -1.54 2822 |   -0.96 2531 |  -16.55 2486 |  Fla. Atlantic
2803  Cadence Dykstra           =  -2.49      276  |   -2.36 3000 |   -0.13 1708 |  -14.63 2378 |  Lindenwood
2804  Alecia Doyle              =  -2.50      138  |   -1.98 2942 |   -0.52 2153 |  -14.63 2381 |  NIU
2805  Lexi Salazar              =  -2.50      138  |   -1.16 2598 |   -1.34 2760 |  -16.24 2469 |  American
2806  Lanae Riley               =  -2.51      216  |   -0.67 2174 |   -1.84 2931 |  -20.06 2656 |  Morehead St.
2807  Julieta Ceja              =  -2.51      197  |   -1.52 2813 |   -0.99 2560 |  -14.76 2389 |  South Alabama
2808  Madison Johnson           =  -2.51      146  |   -2.49 3016 |   -0.02 1582 |  -21.30 2698 |  CSU Bakersfield
2809  Olivia Smith              =  -2.52      266  |   -0.47 1954 |   -2.05 2973 |  -20.35 2666 |  UT Martin
2810  Teniesha Clarke           =  -2.53      136  |   -0.76 2263 |   -1.77 2909 |  -20.21 2660 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Laura Vera Ramirez        =  -2.53      193  |   -1.27 2665 |   -1.27 2720 |  -16.16 2466 |  New Haven
2812  Kaylee Ward               =  -2.53      137  |   -0.75 2255 |   -1.78 2911 |  -25.93 2835 |  Oral Roberts
2813  Saoirse Smart             =  -2.53       80  |   -1.73 2889 |   -0.80 2404 |  -31.26 2938 |  Presbyterian
2814  Erica Hall                =  -2.54      202  |   -1.30 2682 |   -1.24 2713 |  -16.00 2456 |  Mercyhurst
2815  Gemma Wichmann            =  -2.54      163  |   -1.52 2819 |   -1.02 2577 |  -16.34 2478 |  Loyola Chicago
2816  Ashari Cassell            =  -2.55       99  |   -0.51 1993 |   -2.04 2969 |  -23.03 2761 |  Cal St. Fullerton
2817  Morgan Boyd               =  -2.55      120  |   -0.50 1985 |   -2.05 2974 |  -28.23 2877 |  McNeese
2818  Aretha Linger             =  -2.55      168  |   -1.37 2735 |   -1.18 2671 |  -21.97 2722 |  Presbyterian
2819  Layke Fields              =  -2.55       77  |   -2.53 3019 |   -0.02 1587 |  -28.14 2876 |  Mercyhurst
2820  Ophelia Powell            =  -2.55       64  |   -1.77 2897 |   -0.78 2378 |  -30.21 2920 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Yasmine Djibril           =  -2.55      171  |   -2.51 3018 |   -0.05 1611 |  -14.14 2352 |  Canisius
2822  Candela Garcia-Escribano  =  -2.56      240  |   -2.46 3013 |   -0.09 1669 |  -20.78 2687 |  Stetson
2823  Rylan Buschell            =  -2.56      147  |   -2.37 3003 |   -0.19 1753 |  -34.84 2972 |  Central Mich.
2824  Heidi Smith               =  -2.56      243  |   -1.35 2721 |   -1.21 2698 |  -19.47 2633 |  Morehead St.
2825  ADENA.WEBSTER             =  -2.56      153  |   -1.83 2907 |   -0.73 2344 |  -17.15 2509 |  South Carolina St.
2826  Hailey Buckman            =  -2.58      245  |   -0.86 2369 |   -1.71 2884 |  -22.75 2749 |  Southeast Mo. St.
2827  Neta Mayshar              =  -2.58      103  |   -1.45 2773 |   -1.12 2643 |  -14.06 2347 |  Vermont
2828  Marley Jeffers            =  -2.58      193  |   -2.37 3002 |   -0.21 1791 |  -28.65 2883 |  UMES
2829  Angel Wilkinson           =  -2.58      177  |   -2.67 3030 |   +0.08 1460 |  -15.62 2427 |  Grambling
2830  Peyton Wohlford           =  -2.59      107  |   -1.71 2882 |   -0.88 2463 |  -22.06 2723 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Abby Price                =  -2.59      130  |   -1.41 2751 |   -1.19 2682 |  -20.37 2669 |  Maine
2832  Mariah Hardy              =  -2.60      131  |   -1.66 2867 |   -0.94 2519 |  -12.69 2274 |  Bucknell
2833  Janette Aarnio            =  -2.60      198  |   -0.91 2412 |   -1.69 2880 |  -22.47 2741 |  UTRGV
2834  Kailyn Berry              =  -2.61      114  |   -0.95 2439 |   -1.66 2874 |  -26.73 2850 |  Long Beach St.
2835  Chloe Gannon              =  -2.61      123  |   -1.32 2700 |   -1.29 2737 |  -21.92 2720 |  Southern Ind.
2836  Hedda Hakanson            =  -2.61      110  |   -1.86 2916 |   -0.75 2363 |  -13.66 2322 |  UMass Lowell
2837  Dylan Swindle             =  -2.61      159  |   -0.12 1609 |   -2.49 3029 |  -16.39 2480 |  Cal St. Fullerton
2838  Avery Blue                =  -2.62       87  |   -2.05 2957 |   -0.57 2197 |  -38.05 3007 |  Wagner
2839  Nalah Smith               =  -2.62      148  |   -2.22 2984 |   -0.40 2010 |  -17.49 2536 |  Brown
2840  Kenadi Banks              =  -2.62       96  |   -1.11 2571 |   -1.50 2821 |  -40.86 3018 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Jailynn Clayton           =  -2.62      185  |   -1.95 2930 |   -0.67 2286 |  -29.55 2907 |  UMES
2842  LeAire Nicks              =  -2.62      111  |   -1.68 2872 |   -0.94 2522 |  -21.68 2716 |  Norfolk St.
2843  Jawelle Daquin            =  -2.62      108  |   -2.20 2978 |   -0.43 2054 |  -38.65 3010 |  Central Mich.
2844  Hana Predojevic           =  -2.63      210  |   -0.28 1756 |   -2.35 3016 |  -20.17 2659 |  Campbell
2845  Evangelia Paulk           =  -2.63       73  |   -1.07 2532 |   -1.56 2840 |  -18.61 2594 |  Iowa St.
2846  Haylie Adamski            =  -2.63      220  |   -1.71 2880 |   -0.93 2504 |  -12.58 2270 |  Lafayette
2847  Tyler Jones               =  -2.64      172  |   -1.21 2632 |   -1.43 2796 |  -25.44 2825 |  UT Martin
2848  Amy Pateman               =  -2.64       85  |   -1.10 2561 |   -1.54 2833 |  -29.39 2901 |  UC Riverside
2849  Taryn Thompson            =  -2.65       72  |   -2.15 2974 |   -0.49 2126 |  -29.53 2906 |  Gardner-Webb
2850  Nyodie Guerard            =  -2.65      152  |   -2.17 2976 |   -0.48 2108 |  -29.44 2903 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Dessirae Ulmer            =  -2.65       77  |   -0.78 2281 |   -1.88 2943 |  -41.19 3022 |  Cal Poly
2852  Nandinkhusel Nyamjav      =  -2.66      191  |   -0.90 2399 |   -1.76 2906 |  -22.25 2730 |  Tennessee St.
2853  Mihjae Hayes              =  -2.66      224  |   -1.96 2934 |   -0.70 2314 |  -30.13 2917 |  Morgan St.
2854  Safiyah Sugapong          =  -2.67       85  |   -1.47 2784 |   -1.20 2687 |  -30.31 2923 |  Denver
2855  Kate Allard               =  -2.67      193  |   -0.52 2001 |   -2.15 2989 |  -10.02 2145 |  Boston U.
2856  Katarina Veljovic         =  -2.68      174  |   -1.48 2789 |   -1.20 2690 |  -29.19 2896 |  Niagara
2857  Valentina Vrcan           =  -2.68      206  |   -1.10 2556 |   -1.58 2847 |  -13.32 2308 |  Central Conn. St.
2858  Tove Caesar               =  -2.69      138  |   -1.27 2667 |   -1.42 2790 |  -33.04 2960 |  Houston Christian
2859  Summer Davis              =  -2.70      201  |   -2.22 2983 |   -0.48 2102 |  -29.47 2904 |  Central Mich.
2860  Lihi Azouri               =  -2.70      139  |   -0.61 2099 |   -2.09 2980 |  -17.79 2554 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Tanavia Turpin            =  -2.70      186  |   -1.92 2926 |   -0.78 2387 |  -19.33 2625 |  New Haven
2862  Taylor Donaldson          =  -2.70      187  |   -1.30 2685 |   -1.40 2779 |  -17.50 2537 |  Wyoming
2863  Lucia Chico Fernandez     =  -2.70       67  |   -0.99 2463 |   -1.71 2888 |  -40.13 3014 |  Long Beach St.
2864  Erin Henry                =  -2.71      172  |   -1.64 2852 |   -1.07 2608 |  -18.33 2576 |  ULM
2865  Leah Bullard              =  -2.71       80  |   -1.35 2720 |   -1.37 2769 |  -33.09 2961 |  Northern Ariz.
2866  Julia Webster             =  -2.72      155  |   -1.44 2768 |   -1.28 2732 |  -24.73 2805 |  Stonehill
2867  Taziya Harris             =  -2.72      123  |   -1.01 2479 |   -1.71 2886 |  -21.38 2703 |  Alabama A&M
2868  Kati Ollilainen           =  -2.72      242  |   -2.09 2961 |   -0.64 2256 |  -14.63 2380 |  Wyoming
2869  Madison Holden            =  -2.74      178  |   -1.08 2539 |   -1.66 2873 |  -16.29 2472 |  Grambling
2870  Mariam Alowonle           =  -2.74       65  |   -2.05 2958 |   -0.69 2296 |  -39.65 3012 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Raven LeXander            =  -2.75      135  |   -2.35 2998 |   -0.40 2011 |  -25.01 2817 |  Stetson
2872  Kaliya Perry              =  -2.75      163  |   -1.63 2850 |   -1.12 2640 |  -33.89 2965 |  UMES
2873  Nevaeh Williams           =  -2.75      138  |   -2.23 2986 |   -0.52 2158 |  -30.73 2930 |  Central Mich.
2874  Janessa Williams          =  -2.76      222  |   -1.54 2824 |   -1.22 2704 |  -19.15 2619 |  LIU
2875  Keanna Coburn             =  -2.76      107  |   -1.50 2805 |   -1.26 2718 |  -33.15 2962 |  Mississippi Val.
2876  Amaya Shaw                =  -2.77      128  |   -1.38 2742 |   -1.38 2772 |  -24.03 2787 |  UNC Asheville
2877  Nikki Stanic              =  -2.77       89  |   -1.42 2758 |   -1.35 2763 |  -37.14 2996 |  Houston Christian
2878  Iriona Gravley            =  -2.77      117  |   -1.45 2772 |   -1.32 2754 |  -35.77 2982 |  FDU
2879  Ebere Egbirika            =  -2.78      121  |   -1.33 2707 |   -1.45 2804 |  -29.04 2891 |  Saint Peter's
2880  JADORE.HAYES.HAYES        =  -2.79       89  |   -1.78 2900 |   -1.01 2574 |  -23.28 2765 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Mya Mayberry              =  -2.79       93  |   -0.85 2358 |   -1.94 2954 |  -20.58 2678 |  North Florida
2882  Allia von Schlegell       =  -2.79      211  |   -1.30 2687 |   -1.49 2815 |  -17.40 2525 |  Valparaiso
2883  Makayla Legette           =  -2.80      130  |   -1.60 2842 |   -1.20 2688 |  -19.35 2626 |  Gardner-Webb
2884  Kiyla Fowler              =  -2.81      111  |   -1.11 2570 |   -1.70 2881 |  -29.47 2905 |  Mount St. Mary's
2885  Madison Bush-Lewis        =  -2.82      137  |   -2.29 2990 |   -0.53 2167 |  -18.46 2582 |  Winthrop
2886  Jahzara Leamon            =  -2.84       72  |   -2.35 2997 |   -0.49 2127 |  -47.10 3045 |  Morgan St.
2887  DeAvion Wilson            =  -2.84      224  |   -0.97 2452 |   -1.87 2940 |  -32.58 2956 |  Texas Southern
2888  Lamaria Estridge          =  -2.85      169  |   -0.42 1902 |   -2.42 3021 |  -20.64 2680 |  Saint Peter's
2889  Addison Melton            =  -2.85      186  |   +0.15 1380 |   -3.00 3051 |  -20.41 2672 |  Tennessee St.
2890  Karmen McDuffie           =  -2.85       76  |   -1.21 2631 |   -1.64 2871 |  -42.41 3032 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Konstantina Mantziori     =  -2.85      188  |   -1.47 2782 |   -1.39 2774 |  -18.56 2591 |  Lindenwood
2892  Jayden Terry              =  -2.86      183  |   -0.64 2141 |   -2.21 2997 |  -24.67 2802 |  Wright St.
2893  Maria Kealy               =  -2.86      149  |   -0.82 2320 |   -2.05 2975 |  -17.23 2516 |  Quinnipiac
2894  Mireia Jurado             =  -2.86      207  |   -1.16 2593 |   -1.71 2883 |  -15.05 2400 |  Loyola Chicago
2895  Indiya Bowen              =  -2.87      220  |   -1.35 2722 |   -1.52 2826 |  -21.11 2695 |  Ark.-Pine Bluff
2896  Lily Deng Lual            =  -2.87       92  |   -2.20 2979 |   -0.67 2282 |  -41.38 3023 |  Niagara
2897  Chloe Sisco               =  -2.87      120  |   -1.65 2862 |   -1.22 2703 |  -26.88 2854 |  Chicago St.
2898  Shiriah Harris            =  -2.89       90  |   -2.43 3009 |   -0.46 2086 |  -24.78 2807 |  Gardner-Webb
2899  Emerson Thompson          =  -2.89      184  |   -1.66 2864 |   -1.23 2710 |  -21.35 2701 |  Campbell
2900  CHASE.THOMAS              =  -2.89      172  |   -2.58 3025 |   -0.31 1909 |  -13.08 2293 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Jah'Nae Stevens           =  -2.90       94  |   -1.08 2542 |   -1.82 2921 |  -25.67 2830 |  Central Conn. St.
2902  Laila Hankerson           =  -2.90      152  |   -1.96 2938 |   -0.94 2520 |  -17.65 2547 |  Colgate
2903  Grecia Ferrer Leal        =  -2.90      202  |   -2.81 3039 |   -0.10 1676 |  -14.37 2364 |  FIU
2904  Ahmani Klabunde           =  -2.90      165  |   -0.73 2233 |   -2.18 2992 |  -18.20 2569 |  Queens (NC)
2905  Ella Meabon               =  -2.94      182  |   -2.30 2991 |   -0.65 2265 |  -15.76 2438 |  Colgate
2906  Favour Anyaele            =  -2.95      154  |   -2.43 3010 |   -0.52 2161 |  -26.94 2856 |  Stetson
2907  Alexis Swillis            =  -2.96      174  |   -1.91 2925 |   -1.05 2594 |  -19.64 2638 |  Nevada
2908  Nina Višnjevac            =  -2.96      148  |   -0.28 1763 |   -2.67 3041 |  -18.88 2605 |  American
2909  Annarose Tyre             =  -3.00      249  |   -0.56 2047 |   -2.44 3024 |  -18.16 2567 |  West Florida
2910  Makylah Moore             =  -3.00      197  |   -1.04 2504 |   -1.95 2961 |  -30.37 2924 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kaitlyn Adams             =  -3.00      155  |   -1.83 2910 |   -1.17 2666 |  -38.85 3011 |  Texas Southern
2912  Evelyn Freeman            =  -3.00      138  |   -1.15 2588 |   -1.85 2934 |  -21.54 2709 |  Tennessee Tech
2913  Tacko Sy                  =  -3.01       70  |   -1.50 2802 |   -1.51 2823 |  -45.06 3039 |  Bellarmine
2914  Danaeja Romero- Ah Sam    =  -3.01      191  |   -1.65 2863 |   -1.36 2765 |  -23.52 2774 |  Georgia St.
2915  Bailey Burns              =  -3.02      132  |   -2.63 3028 |   -0.39 2007 |  -43.43 3036 |  Texas Southern
2916  Phoena Dadson             =  -3.04      106  |   -1.74 2894 |   -1.30 2741 |  -35.55 2978 |  Stonehill
2917  Asia Keels                =  -3.05      146  |   -2.31 2993 |   -0.74 2349 |  -19.48 2634 |  Norfolk St.
2918  Keelie Kronberger         =  -3.06      187  |   -1.48 2787 |   -1.59 2850 |  -21.64 2715 |  Oral Roberts
2919  Gabrielle Edo             =  -3.08      163  |   -1.57 2831 |   -1.51 2822 |  -37.38 2999 |  LSU New Orleans
2920  Agatha Agba               =  -3.08      110  |   -1.48 2794 |   -1.59 2854 |  -35.16 2976 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Keona McGee               =  -3.08      231  |   -0.92 2414 |   -2.16 2990 |  -22.07 2725 |  Chicago St.
2922  Sara Basaran              =  -3.08      194  |   -1.33 2706 |   -1.75 2903 |  -28.99 2889 |  Northern Ky.
2923  Jadaya Branch             =  -3.08      189  |   -0.88 2386 |   -2.20 2995 |  -34.52 2970 |  LSU New Orleans
2924  Jada Landers              =  -3.09      159  |   -1.99 2944 |   -1.10 2627 |  -35.56 2980 |  Texas Southern
2925  Sydney Huskey             =  -3.09       83  |   -1.47 2785 |   -1.62 2864 |  -41.48 3025 |  LIU
2926  Somah Kamara              =  -3.09      245  |   -1.17 2605 |   -1.93 2953 |  -20.27 2663 |  Tennessee St.
2927  Izabella Asp              =  -3.10      129  |   -1.10 2559 |   -2.00 2966 |  -16.26 2471 |  UMass Lowell
2928  Lauren Nelson             =  -3.12      125  |   -1.39 2747 |   -1.72 2895 |  -35.56 2979 |  Alcorn
2929  Kristen Kelly             =  -3.12      229  |   -2.46 3014 |   -0.66 2271 |  -22.68 2746 |  Merrimack
2930  Aliza Murray              =  -3.13      141  |   -2.22 2985 |   -0.91 2489 |  -32.67 2957 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Hannah Fields             =  -3.14      175  |   -2.58 3023 |   -0.55 2182 |  -30.73 2932 |  Houston Christian
2932  Laia Monclova             =  -3.14      209  |   -1.42 2760 |   -1.72 2896 |  -22.90 2756 |  Denver
2933  Jayla Koser               =  -3.15      150  |   -1.48 2793 |   -1.66 2875 |  -32.26 2950 |  Mount St. Mary's
2934  Jasmine Felton            =  -3.16      298  |   -1.32 2693 |   -1.85 2933 |  -17.15 2508 |  Campbell
2935  Grace Lanier              =  -3.16      237  |   -1.56 2829 |   -1.61 2858 |  -20.26 2662 |  Georgia St.
2936  Victoria Baker            =  -3.17      205  |   -1.34 2710 |   -1.83 2929 |  -23.28 2764 |  Denver
2937  Jada Bates                =  -3.18      181  |   -1.59 2837 |   -1.59 2849 |  -23.83 2779 |  N.C. A&T
2938  Zoe Newland               =  -3.18      225  |   -1.24 2650 |   -1.94 2957 |  -24.53 2800 |  Southeast Mo. St.
2939  Kalise Hill               =  -3.20      199  |   -1.49 2798 |   -1.71 2882 |  -30.25 2922 |  UMES
2940  Joy Osigwe                =  -3.20      117  |   -1.00 2465 |   -2.21 2996 |  -25.02 2818 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Marina Artero             =  -3.21      240  |   -1.63 2849 |   -1.58 2846 |  -23.47 2773 |  Evansville
2942  Avery Kelley              =  -3.22      252  |   -0.92 2419 |   -2.30 3010 |  -22.81 2752 |  Evansville
2943  Nahia Esnaola             =  -3.22      112  |   -1.64 2859 |   -1.58 2843 |  -36.19 2985 |  Wagner
2944  LaNicia Parker            =  -3.23      211  |   -2.09 2962 |   -1.14 2652 |  -19.65 2639 |  UNC Asheville
2945  Triniti Ralston           =  -3.25      114  |   -2.04 2952 |   -1.21 2700 |  -36.57 2988 |  Bellarmine
2946  Shani Clark               =  -3.26       71  |   -1.83 2909 |   -1.43 2794 |  -54.05 3054 |  Morgan St.
2947  Avari Berry               =  -3.26      246  |   -1.37 2734 |   -1.89 2946 |  -22.61 2744 |  McNeese
2948  Praise Matthews           =  -3.27       91  |   -2.84 3044 |   -0.43 2051 |  -37.25 2997 |  Le Moyne
2949  Zainab Olalekan           =  -3.28      109  |   -1.37 2733 |   -1.91 2949 |  -13.49 2314 |  UTEP
2950  Sophia Ross               =  -3.28       92  |   -1.87 2918 |   -1.41 2786 |  -29.62 2909 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Lenora Nkangwen           =  -3.28       85  |   -1.87 2917 |   -1.42 2787 |  -43.53 3037 |  Mount St. Mary's
2952  Alisha Nunley             =  -3.29      131  |   -2.80 3038 |   -0.49 2122 |  -42.04 3029 |  Southern U.
2953  Blessing Teamer           =  -3.29       79  |   -1.86 2915 |   -1.43 2795 |  -34.42 2968 |  Little Rock
2954  Nicora Patrick            =  -3.29      124  |   -1.88 2920 |   -1.41 2785 |  -22.27 2731 |  Central Conn. St.
2955  Joi Williams              =  -3.32      203  |   -3.06 3050 |   -0.26 1847 |  -24.13 2790 |  Merrimack
2956  Becca Milon               =  -3.32      149  |   -1.45 2775 |   -1.87 2942 |  -26.53 2848 |  Northwestern St.
2957  Sophia Priestley          =  -3.34      123  |   -2.16 2975 |   -1.18 2680 |  -35.22 2977 |  Wagner
2958  Nicole Willardson         =  -3.35      116  |   -1.54 2823 |   -1.81 2918 |  -17.55 2538 |  Weber St.
2959  Yar Manyiel               =  -3.36       97  |   -2.05 2959 |   -1.30 2745 |  -36.94 2993 |  Southeast Mo. St.
2960  Kennedy Coles             =  -3.38      148  |   -1.32 2694 |   -2.06 2977 |  -30.95 2935 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Tajenae Gooden            =  -3.38      237  |   -0.49 1975 |   -2.88 3050 |  -34.67 2971 |  LSU New Orleans
2962  Reese Roggenburk          =  -3.38      192  |   -1.89 2922 |   -1.49 2813 |  -25.39 2824 |  Stonehill
2963  Solene Jackson            =  -3.39       96  |   -2.64 3029 |   -0.75 2360 |  -27.58 2867 |  Jacksonville St.
2964  Clara Glad                =  -3.39      264  |   -2.21 2982 |   -1.18 2679 |  -21.31 2699 |  Eastern Ill.
2965  Dasia Hyams               =  -3.39      196  |   -1.57 2830 |   -1.83 2923 |  -30.25 2921 |  Houston Christian
2966  Breana Delaney            =  -3.42      187  |   -1.51 2810 |   -1.91 2950 |  -26.66 2849 |  Stonehill
2967  Natalie Huff              =  -3.44      158  |   -0.25 1735 |   -3.19 3056 |  -37.97 3004 |  Southeastern La.
2968  Ja'la Douglas             =  -3.45      191  |   -1.17 2608 |   -2.28 3005 |  -29.05 2892 |  Mississippi Val.
2969  Shaniyah McCarthy         =  -3.45      106  |   -0.74 2243 |   -2.71 3043 |  -36.90 2992 |  Florida A&M
2970  Gaia Castelli             =  -3.46      168  |   -1.10 2554 |   -2.36 3017 |  -32.18 2949 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Katie Leonard             =  -3.47      128  |   -0.89 2396 |   -2.58 3036 |  -22.44 2739 |  Cornell
2972  Sarah Hurley              =  -3.48      171  |   -0.67 2173 |   -2.81 3047 |  -15.87 2447 |  Cleveland St.
2973  Chloe Crawford            =  -3.52      131  |   -1.80 2905 |   -1.71 2887 |  -38.35 3009 |  N.C. Central
2974  Maddy Tauro               =  -3.53       85  |   -2.34 2996 |   -1.19 2681 |  -45.69 3040 |  Cal Poly
2975  Eli Clark                 =  -3.53      203  |   -1.78 2901 |   -1.75 2901 |  -25.07 2819 |  Le Moyne
2976  Dzenifera Rieksta         =  -3.54      147  |   -2.14 2970 |   -1.41 2780 |  -35.08 2975 |  Northern Ky.
2977  Krystal Haddock           =  -3.56      159  |   -2.37 3004 |   -1.19 2683 |  -26.17 2839 |  Presbyterian
2978  Jade Campbell             =  -3.57      130  |   -1.96 2935 |   -1.61 2860 |  -36.78 2991 |  Niagara
2979  Jaida Cameron             =  -3.58      122  |   -1.58 2832 |   -2.00 2965 |  -37.46 3000 |  UMES
2980  Cadence Johnson           =  -3.59      119  |   -1.72 2886 |   -1.87 2941 |  -24.71 2804 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Skylah Kemp               =  -3.59      197  |   -1.46 2780 |   -2.13 2983 |  -30.08 2915 |  Delaware St.
2982  Lillian Merow             =  -3.60       90  |   -0.80 2308 |   -2.80 3046 |  -51.04 3053 |  Southeastern La.
2983  Leigha Acoff              =  -3.61      105  |   -1.78 2899 |   -1.83 2926 |  -40.76 3017 |  Bellarmine
2984  Corynne Hauser            =  -3.63      156  |   -1.07 2536 |   -2.55 3032 |  -18.73 2599 |  Kent St.
2985  Marianah Achol            =  -3.65      165  |   -2.54 3021 |   -1.11 2629 |  -43.16 3035 |  Texas Southern
2986  Shania Nichols            =  -3.65      155  |   -1.24 2647 |   -2.42 3020 |  -20.68 2682 |  Kennesaw St.
2987  Mazzy O'Brien             =  -3.68      161  |   -2.83 3043 |   -0.85 2445 |  -27.09 2859 |  Chicago St.
2988  Sydney Postell            =  -3.68       74  |   -1.64 2855 |   -2.04 2971 |  -48.91 3049 |  Le Moyne
2989  Iva Cholakoska            =  -3.70      155  |   -1.95 2933 |   -1.74 2900 |  -33.94 2966 |  Charleston So.
2990  Sophie Locatelli          =  -3.72      249  |   -2.75 3035 |   -0.98 2550 |  -22.99 2760 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Dacarra Ward              =  -3.72      200  |   -1.68 2873 |   -2.04 2972 |  -28.05 2874 |  Southeast Mo. St.
2992  Rylee Sagester            =  -3.73      193  |   -1.04 2500 |   -2.69 3042 |  -27.20 2861 |  Wright St.
2993  Anaja Hall                =  -3.74       93  |   -2.36 3001 |   -1.38 2771 |  -56.06 3057 |  Southern U.
2994  Saray White               =  -3.75      104  |   -1.16 2599 |   -2.59 3037 |  -29.59 2908 |  CSUN
2995  Mackenzie Joseph          =  -3.75      102  |   -2.82 3041 |   -0.93 2514 |  -47.12 3046 |  LSU New Orleans
2996  Zara Sestan               =  -3.76      187  |   -2.78 3036 |   -0.98 2556 |  -31.02 2936 |  Charleston So.
2997  Sierra Chambers           =  -3.76      214  |   -1.51 2808 |   -2.26 3003 |  -19.08 2615 |  Nevada
2998  Kayce Hyman               =  -3.77      138  |   -1.96 2937 |   -1.81 2919 |  -36.59 2989 |  Bellarmine
2999  Aunyai' Deere             =  -3.81      203  |   -1.64 2860 |   -2.17 2991 |  -24.89 2813 |  Chicago St.
3000  Natalie Barnes            =  -3.82      158  |   -1.69 2878 |   -2.13 2985 |  -26.86 2852 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Janai Jordan              =  -3.85      189  |   -2.30 2992 |   -1.55 2835 |  -23.85 2780 |  West Florida
3002  Sierra Patricio           =  -3.85      191  |   -2.03 2949 |   -1.82 2922 |  -25.72 2831 |  Saint Peter's
3003  Maya McCorkle             =  -3.85      189  |   -2.58 3024 |   -1.27 2723 |  -31.21 2937 |  Delaware St.
3004  Jacque Giron              =  -3.86       65  |   -1.39 2746 |   -2.47 3027 |  -66.91 3059 |  Prairie View
3005  Coumba Keita              =  -3.86      108  |   -2.88 3047 |   -0.98 2552 |  -42.51 3033 |  Bellarmine
3006  Jillian Dingler           =  -3.94      271  |   -2.83 3042 |   -1.11 2630 |  -15.49 2422 |  Central Conn. St.
3007  Jamie Kent                =  -3.97      220  |   -2.02 2948 |   -1.95 2958 |  -25.00 2815 |  Merrimack
3008  Kaylie Carr               =  -3.97       73  |   -1.46 2778 |   -2.51 3030 |  -63.61 3058 |  Prairie View
3009  Jayden Scott              =  -3.97      248  |   -1.40 2750 |   -2.57 3035 |  -24.52 2799 |  Evansville
3010  Alivia Landy              =  -3.97      137  |   -2.90 3048 |   -1.07 2610 |  -35.00 2974 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Bryana Block              =  -4.01      259  |   -2.87 3046 |   -1.14 2650 |  -27.08 2858 |  Mississippi Val.
3012  Nihoa Dunn                =  -4.01      224  |   -1.41 2752 |   -2.60 3039 |  -19.78 2646 |  Portland St.
3013  Ixana Winters             =  -4.03      259  |   -1.85 2912 |   -2.19 2993 |  -26.93 2855 |  Mississippi Val.
3014  Jazlyn Johnson            =  -4.07       84  |   -1.79 2902 |   -2.28 3007 |  -50.23 3052 |  Alcorn
3015  Abigail Shoff             =  -4.09      204  |   -2.03 2950 |   -2.06 2976 |  -18.85 2603 |  Saint Mary's (CA)
3016  Gianna Ericksen           =  -4.10      158  |   -2.38 3005 |   -1.72 2891 |  -43.93 3038 |  LSU New Orleans
3017  Chrishunti Walker         =  -4.11       88  |   -2.14 2972 |   -1.97 2962 |  -49.38 3050 |  Alcorn
3018  Zaria Hurston             =  -4.15      132  |   -2.54 3020 |   -1.62 2863 |  -47.23 3048 |  Southern U.
3019  Niah Rhodes               =  -4.18      168  |   -0.61 2101 |   -3.57 3057 |  -30.53 2926 |  Florida A&M
3020  Alyssa Febres             =  -4.21      166  |   -2.10 2963 |   -2.11 2982 |  -27.86 2870 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Valentina Saric           =  -4.24      142  |   -2.72 3034 |   -1.52 2827 |  -36.95 2994 |  Mount St. Mary's
3022  Molly Masingale           =  -4.25      239  |   -2.50 3017 |   -1.76 2904 |  -20.77 2685 |  Wofford
3023  Icesis Thomas             =  -4.26       73  |   -2.71 3032 |   -1.56 2837 |  -46.90 3044 |  Tennessee St.
3024  Kayla Lindsey             =  -4.27      172  |   -3.33 3055 |   -0.93 2512 |  -24.88 2812 |  ULM
3025  Skye Pepp                 =  -4.32      216  |   -1.94 2929 |   -2.38 3018 |  -30.58 2928 |  Delaware St.
3026  Sami Mancini              =  -4.34      181  |   -2.06 2960 |   -2.28 3008 |  -32.29 2951 |  Utah St.
3027  Taylor Crawford           =  -4.37       75  |   -1.71 2884 |   -2.66 3040 |  -50.04 3051 |  Mississippi Val.
3028  Destinie Gordon           =  -4.37      218  |   -1.35 2723 |   -3.02 3053 |  -37.52 3001 |  LSU New Orleans
3029  Kara Bartels              =  -4.39      142  |   -3.12 3052 |   -1.27 2728 |  -41.91 3028 |  Central Mich.
3030  Michaela Bogans           =  -4.41      193  |   -3.48 3057 |   -0.93 2508 |  -42.30 3031 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Courtney Swider           =  -4.46      175  |   -2.11 2967 |   -2.35 3015 |  -25.84 2833 |  Wofford
3032  Genesis Schneeberg        =  -4.50      202  |   -1.95 2932 |   -2.55 3033 |  -25.26 2821 |  Campbell
3033  Jailenn Green             =  -4.52      150  |   -2.43 3011 |   -2.08 2979 |  -41.60 3027 |  Central Mich.
3034  Jalyn Moore               =  -4.53      243  |   -2.10 2964 |   -2.43 3022 |  -29.12 2894 |  Niagara
3035  Sofia Ekh                 =  -4.55      190  |   -2.32 2995 |   -2.23 2998 |  -33.46 2963 |  Charleston So.
3036  Kaiden Kreinhagen         =  -4.59      258  |   -2.36 2999 |   -2.23 2999 |  -25.36 2823 |  Evansville
3037  Eva Andrews               =  -4.60      128  |   -2.15 2973 |   -2.45 3025 |  -40.11 3013 |  Mount St. Mary's
3038  Lauren Cummings           =  -4.67      159  |   -2.20 2981 |   -2.46 3026 |  -37.70 3003 |  Charleston So.
3039  Kenya Ramsey              =  -4.70       98  |   -2.61 3026 |   -2.10 2981 |  -55.49 3056 |  Morgan St.
3040  Maja Dilen                =  -4.79      115  |   -2.45 3012 |   -2.34 3014 |  -42.22 3030 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Sophia Edwin              =  -4.80      237  |   -2.20 2980 |   -2.59 3038 |  -37.37 2998 |  LSU New Orleans
3042  Violeta Rojas             =  -4.82      181  |   -2.67 3031 |   -2.15 2988 |  -36.11 2984 |  Niagara
3043  Noelle Hubert             =  -4.90      188  |   -2.63 3027 |   -2.28 3006 |  -35.89 2983 |  Northern Ky.
3044  Micah Cooper              =  -4.94      152  |   -0.66 2162 |   -4.27 3059 |  -47.18 3047 |  Southeastern La.
3045  Grace Strickland          =  -4.95      203  |   -3.46 3056 |   -1.48 2810 |  -41.59 3026 |  Texas Southern
3046  Jada Morgan               =  -4.97      116  |   -2.78 3037 |   -2.19 2994 |  -46.15 3042 |  Alcorn
3047  Alana Powell              =  -5.00      161  |   -2.28 2989 |   -2.72 3044 |  -38.01 3006 |  Mount St. Mary's
3048  Jayla Cornelius           =  -5.05      181  |   -2.49 3015 |   -2.56 3034 |  -46.88 3043 |  Texas Southern
3049  Shrouq Amer               =  -5.12      226  |   -2.72 3033 |   -2.40 3019 |  -36.62 2990 |  N.C. Central
3050  Joyce Mulumba             =  -5.14      147  |   -2.81 3040 |   -2.33 3013 |  -40.90 3019 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Mia Carter                =  -5.19      193  |   -2.90 3049 |   -2.29 3009 |  -30.20 2919 |  Chicago St.
3052  Sydnei Marshall           =  -5.28      270  |   -2.23 2987 |   -3.05 3054 |  -30.14 2918 |  Mississippi Val.
3053  Eboni Clay                =  -5.39      218  |   -3.67 3059 |   -1.72 2892 |  -38.28 3008 |  N.C. Central
3054  Rhian Comery              =  -5.42      216  |   -1.43 2766 |   -3.98 3058 |  -41.47 3024 |  LSU New Orleans
3055  Victoria Morris           =  -5.55      271  |   -3.28 3053 |   -2.27 3004 |  -34.92 2973 |  N.C. Central
3056  Marisa Gant               =  -5.61      215  |   -2.85 3045 |   -2.76 3045 |  -30.73 2931 |  Chicago St.
3057  Chardae Rumph             =  -5.97      120  |   -3.10 3051 |   -2.86 3048 |  -54.89 3055 |  Morgan St.
3058  Jisca Bila                =  -6.21      189  |   -3.33 3054 |   -2.87 3049 |  -40.46 3015 |  Niagara
3059  Lana Beslic               =  -6.55      147  |   -3.53 3058 |   -3.02 3052 |  -45.78 3041 |  Wagner
```
