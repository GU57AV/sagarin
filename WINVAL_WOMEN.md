# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-11-30. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 30 Monday, 1314 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 70+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.1 points
per 40 minutes; pace = 71.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.06      307  |   +5.15    3 |   +3.90    2 |  +55.69    5 |  LSU
   2  JuJu Watkins              =  +7.94      250  |   +4.27   14 |   +3.67    4 |  +37.05   79 |  Southern California
   3  Dallas Loughridge         =  +7.84      245  |   +5.35    1 |   +2.50   50 |  +45.21   18 |  Michigan
   4  Ajsa Sivka                =  +7.59      201  |   +3.96   27 |   +3.63    5 |  +49.61   10 |  Kentucky
   5  Grace Knox                =  +7.54      230  |   +4.25   16 |   +3.29   12 |  +60.07    1 |  LSU
   6  Aubrey Galvan             =  +7.49      280  |   +4.91    4 |   +2.58   43 |  +40.77   46 |  Vanderbilt
   7  Zamareya Jones            =  +7.46      273  |   +4.30   12 |   +3.16   16 |  +42.19   35 |  Louisville
   8  Breya Cunningham          =  +7.39      198  |   +5.21    2 |   +2.18   99 |  +48.57   11 |  Texas
   9  Jada Williams             =  +7.35      306  |   +3.79   32 |   +3.56    6 |  +52.13    7 |  LSU
  10  Jadyn Wooten              =  +7.27      287  |   +4.60    7 |   +2.67   35 |  +43.12   29 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Tessa Johnson             =  +7.21      241  |   +4.09   18 |   +3.12   17 |  +29.67  167 |  South Carolina
  12  Bryanna Preston           =  +7.02      197  |   +4.50    9 |   +2.52   46 |  +48.00   12 |  Texas
  13  Laila Reynolds            =  +6.97      209  |   +3.20   67 |   +3.77    3 |  +55.92    4 |  LSU
  14  Addi Mack                 =  +6.63      214  |   +3.72   36 |   +2.91   21 |  +35.66   88 |  Maryland
  15  Sahara Williams           =  +6.60      248  |   +3.40   52 |   +3.20   15 |  +39.88   56 |  Oklahoma
  16  Avery Howell              =  +6.54      231  |   +4.65    6 |   +1.89  159 |  +38.50   67 |  Washington
  17  Olivia Olson              =  +6.52      241  |   +4.08   19 |   +2.44   63 |  +42.32   34 |  Michigan
  18  Sienna Betts              =  +6.48      213  |   +2.30  180 |   +4.18    1 |  +34.35  102 |  UCLA
  19  Amiah Hargrove            =  +6.48      157  |   +2.97   90 |   +3.51    9 |  +49.93    9 |  Nebraska
  20  Yuting Deng               =  +6.35      235  |   +4.87    5 |   +1.49  292 |  +35.28   92 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Tajianna Roberts          =  +6.34      262  |   +4.06   22 |   +2.28   80 |  +39.75   60 |  Louisville
  22  Monique Bobongie          =  +6.33      214  |   +3.53   46 |   +2.81   24 |  +35.47   90 |  Michigan St.
  23  Kennedy Smith             =  +6.31      239  |   +4.05   23 |   +2.26   83 |  +33.44  117 |  Southern California
  24  ZaKiyah Johnson           =  +6.29      240  |   +3.59   39 |   +2.70   31 |  +56.43    3 |  LSU
  25  Berry Wallace             =  +6.21      180  |   +4.58    8 |   +1.63  247 |  +44.48   22 |  Illinois
  26  Hannah Hidalgo            =  +6.14      265  |   +4.08   20 |   +2.07  116 |  +34.47  101 |  Notre Dame
  27  Saniyah Hall              =  +6.04      222  |   +3.28   59 |   +2.77   28 |  +35.41   91 |  Southern California
  28  KK Arnold                 =  +6.04      209  |   +3.54   43 |   +2.50   49 |  +21.39  336 |  UConn
  29  Liv McGill                =  +6.03      233  |   +3.72   37 |   +2.32   73 |  +37.36   75 |  Oklahoma St.
  30  Tara Daye                 =  +5.97      301  |   +4.01   24 |   +1.96  141 |  +27.63  194 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Donovyn Hunter            =  +5.95      247  |   +3.17   71 |   +2.78   26 |  +29.81  164 |  UCLA
  32  Mikayla Blakes            =  +5.89      291  |   +3.17   72 |   +2.72   30 |  +36.23   83 |  Vanderbilt
  33  Addy Nyemchek             =  +5.87      242  |   +4.23   17 |   +1.65  241 |  +30.38  153 |  Indiana
  34  Joyce Edwards             =  +5.82      191  |   +3.25   63 |   +2.56   44 |  +30.10  158 |  South Carolina
  35  Te'Yala Delfosse          =  +5.82      234  |   +4.06   21 |   +1.75  201 |  +41.10   41 |  Michigan
  36  Imari Berry               =  +5.81      232  |   +3.93   28 |   +1.89  160 |  +41.87   36 |  Louisville
  37  Kate Koval                =  +5.81      227  |   +3.53   45 |   +2.28   79 |  +37.60   72 |  Baylor
  38  Tianna Thompson           =  +5.78      232  |   +3.46   49 |   +2.31   74 |  +39.18   64 |  Baylor
  39  Jerzy Robinson            =  +5.77      172  |   +3.53   44 |   +2.24   87 |  +32.35  128 |  South Carolina
  40  Syla Swords               =  +5.76      245  |   +3.27   61 |   +2.49   51 |  +40.22   54 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Brooklyn Stewart          =  +5.75      168  |   +3.42   50 |   +2.33   72 |  +46.82   14 |  Oklahoma
  42  Sarah Strong              =  +5.73      251  |   +2.81   99 |   +2.92   20 |  +16.62  462 |  UConn
  43  Sayvia Sellers            =  +5.70      217  |   +4.43   11 |   +1.27  401 |  +37.59   73 |  Washington
  44  Riley Nelson              =  +5.67      167  |   +2.12  213 |   +3.54    7 |  +34.58   98 |  Duke
  45  Madison Booker            =  +5.66      219  |   +3.03   81 |   +2.63   38 |  +40.83   44 |  Texas
  46  Britt Prince              =  +5.65      199  |   +3.58   41 |   +2.08  115 |  +41.22   38 |  Nebraska
  47  Jaloni Cambridge          =  +5.65      257  |   +3.84   30 |   +1.81  179 |  +26.11  229 |  Ohio St.
  48  Clara Strack              =  +5.62      172  |   +3.16   74 |   +2.46   60 |  +47.80   13 |  Kentucky
  49  Jayda Clark               =  +5.56      220  |   +3.49   48 |   +2.06  117 |  +40.27   53 |  Texas
  50  Trinity Turner            =  +5.51      273  |   +3.81   31 |   +1.71  216 |  +33.95  109 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jazzy Davidson            =  +5.48      241  |   +4.27   13 |   +1.20  441 |  +33.10  120 |  Southern California
  52  Emely Rodriguez           =  +5.46      212  |   +1.92  273 |   +3.54    8 |  +25.45  248 |  Syracuse
  53  Kate Harpring             =  +5.42      288  |   +3.18   70 |   +2.24   88 |  +18.47  414 |  North Carolina
  54  Jessie-May Hall           =  +5.36      219  |   +4.45   10 |   +0.91  631 |  +40.78   45 |  TCU
  55  Jada Eads                 =  +5.33      221  |   +2.67  119 |   +2.66   36 |  +31.76  139 |  Tennessee
  56  Gabby Minus               =  +5.29      180  |   +2.50  147 |   +2.79   25 |  +37.27   76 |  Tennessee
  57  Tilda Trygger             =  +5.28      178  |   +3.69   38 |   +1.59  257 |  +39.87   57 |  Washington
  58  Kendall Dudley            =  +5.28      200  |   +3.28   60 |   +2.01  132 |  +42.49   32 |  Michigan
  59  LeeLee Bell               =  +5.26      215  |   +2.00  241 |   +3.27   13 |  +38.44   68 |  Oklahoma
  60  Kaylene Smikle            =  +5.23      235  |   +3.10   77 |   +2.13  104 |  +30.22  156 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Agot Makeer               =  +5.22      201  |   +3.74   34 |   +1.48  295 |  +23.93  276 |  South Carolina
  62  MiLaysia Fulwiley         =  +5.22      192  |   +2.38  167 |   +2.84   23 |  +52.99    6 |  LSU
  63  Theryn Hallock            =  +5.18      228  |   +2.71  112 |   +2.47   55 |  +30.94  149 |  Michigan St.
  64  Jenica Lewis              =  +5.13      210  |   +4.01   25 |   +1.13  488 |  +34.33  103 |  Notre Dame
  65  Clara Silva               =  +5.13      226  |   +3.29   57 |   +1.84  173 |  +41.57   37 |  TCU
  66  Madison St. Rose          =  +5.12      242  |   +3.77   33 |   +1.35  351 |  +33.37  118 |  Notre Dame
  67  Toby Fournier             =  +5.09      145  |   +2.57  135 |   +2.52   45 |  +35.73   87 |  Duke
  68  Asia Boone                =  +5.08      188  |   +3.19   69 |   +1.90  154 |  +43.41   25 |  Kentucky
  69  Lanie Grant               =  +5.08      226  |   +4.26   15 |   +0.82  698 |  +40.43   50 |  TCU
  70  Ashlynn Shade             =  +5.05      219  |   +2.93   91 |   +2.11  106 |  +16.51  465 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Oluchi Okananwa           =  +5.04      175  |   +3.87   29 |   +1.17  455 |  +34.31  104 |  Maryland
  72  Mykelle Richards          =  +5.03      172  |   +1.60  379 |   +3.43   10 |  +39.68   61 |  Alabama
  73  Diana Collins             =  +4.95      175  |   +2.08  222 |   +2.87   22 |  +44.66   21 |  Kentucky
  74  Nevaeh Jackson            =  +4.87      280  |   +2.19  199 |   +2.69   33 |  +32.41  127 |  Butler
  75  Gretchen Dolan            =  +4.85      144  |   +3.33   55 |   +1.52  278 |  +44.22   24 |  Illinois
  76  Jovana Popovic            =  +4.84      254  |   +2.59  132 |   +2.25   84 |  +13.90  561 |  UConn
  77  Zya Vann                  =  +4.83      149  |   +2.57  136 |   +2.27   81 |  +45.17   19 |  Texas
  78  Devin Coppinger           =  +4.83      217  |   +4.00   26 |   +0.83  691 |  +34.49  100 |  Washington
  79  Favour Nwaedozi           =  +4.79      211  |   +2.61  130 |   +2.18   98 |  +28.00  188 |  Mississippi St.
  80  Gal Raviv                 =  +4.79      294  |   +2.71  111 |   +2.08  111 |  +27.05  206 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Shawnee Nordstrom         =  +4.76      206  |   +2.51  143 |   +2.25   85 |  +23.89  277 |  LMU (CA)
  82  Grace Grocholski          =  +4.75      243  |   +2.78  105 |   +1.97  138 |  +25.34  251 |  Minnesota
  83  Lara Somfai               =  +4.75      226  |   +3.00   87 |   +1.75  204 |  +40.27   52 |  TCU
  84  Alayna West               =  +4.74      246  |   +2.98   88 |   +1.76  192 |  +32.94  122 |  Alabama
  85  Daniela Abies             =  +4.74      202  |   +2.66  122 |   +2.08  110 |  +22.64  310 |  St. John's (NY)
  86  Clara Bielefeld           =  +4.73      191  |   +2.15  207 |   +2.58   42 |  +42.47   33 |  TCU
  87  Chloe Kitts               =  +4.73      156  |   +2.53  139 |   +2.20   95 |  +26.61  219 |  South Carolina
  88  Aaliyah Crump             =  +4.72      172  |   +2.32  178 |   +2.40   67 |  +31.33  147 |  Duke
  89  Courtney Ogden            =  +4.71      153  |   +2.49  149 |   +2.22   92 |  +44.29   23 |  Michigan
  90  Jacy Abii                 =  +4.71      216  |   +2.68  117 |   +2.02  126 |  +33.98  108 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Mia Woolfolk              =  +4.70      226  |   +2.64  125 |   +2.05  121 |  +37.16   77 |  Vanderbilt
  92  Savannah Swords           =  +4.65      180  |   +2.91   93 |   +1.74  206 |  +40.85   43 |  Kentucky
  93  Aaliyah Chavez            =  +4.63      166  |   +2.63  128 |   +2.00  133 |  +36.69   81 |  Oklahoma
  94  Tianna Chambers           =  +4.62      240  |   +2.63  126 |   +1.99  135 |  +32.18  134 |  Alabama
  95  McKenna Woliczko          =  +4.60      206  |   +3.59   40 |   +1.01  557 |  +25.83  236 |  Iowa
  96  Taryn Barbot              =  +4.57      263  |   +3.28   58 |   +1.29  384 |  +33.91  110 |  Pittsburgh
  97  Kylee Kitts               =  +4.56      219  |   +1.83  300 |   +2.74   29 |  +26.21  226 |  Ohio St.
  98  Gisella Maul              =  +4.52      216  |   +2.75  108 |   +1.77  190 |  +26.33  222 |  California
  99  KK Bransford              =  +4.50      216  |   +2.29  182 |   +2.21   94 |  +27.04  207 |  UCLA
 100  Ahnay Adams               =  +4.49      261  |   +2.58  134 |   +1.91  151 |  +27.54  196 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Delaney Thomas            =  +4.46      148  |   +1.95  261 |   +2.51   48 |  +33.57  116 |  Duke
 102  Samyha Suffren            =  +4.46      196  |   +2.90   94 |   +1.56  264 |  +31.33  146 |  Virginia Tech
 103  Kennedy Blair             =  +4.46      234  |   +3.00   86 |   +1.45  310 |  +28.51  183 |  Michigan St.
 104  Cearah Parchment          =  +4.40      142  |   +2.72  110 |   +1.68  224 |  +43.37   26 |  Illinois
 105  Giselle Janowski          =  +4.39      155  |   +1.96  257 |   +2.43   64 |  +27.75  191 |  Wisconsin
 106  Allison Weidner           =  +4.38      130  |   +2.71  113 |   +1.67  230 |  +45.50   17 |  Nebraska
 107  Marta Llompart            =  +4.36      279  |   +3.15   75 |   +1.21  439 |  +23.78  282 |  Houston
 108  Achol Akot                =  +4.35      207  |   +2.65  123 |   +1.70  217 |  +21.11  346 |  North Carolina
 109  Amari Whiting             =  +4.35      204  |   +1.97  250 |   +2.38   69 |  +25.13  256 |  Iowa
 110  Uche Izoje                =  +4.35      254  |   +2.41  161 |   +1.94  144 |  +20.28  364 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Chazadi Wright            =  +4.33      262  |   +2.82   98 |   +1.51  280 |  +21.19  344 |  Iowa
 112  Desiree Wooten            =  +4.32      294  |   +3.02   82 |   +1.29  385 |  +17.05  451 |  NC State
 113  Nunu Agara                =  +4.29      177  |   +2.20  195 |   +2.09  108 |  +32.24  132 |  Maryland
 114  Elif Istanbulluoglu       =  +4.29      160  |   +2.00  240 |   +2.29   76 |  +42.67   31 |  Louisville
 115  Camille Williams          =  +4.28      107  |   +3.19   68 |   +1.09  505 |  +51.02    8 |  TCU
 116  Olivia Jones              =  +4.27      298  |   +2.81  100 |   +1.46  302 |  +12.62  616 |  Harvard
 117  Solè Williams             =  +4.26      239  |   +3.06   78 |   +1.20  442 |  +24.58  267 |  Florida St.
 118  Rashunda Jones            =  +4.18      248  |   +2.17  203 |   +2.01  130 |  +26.95  209 |  Arizona St.
 119  Libby Fandel              =  +4.18      266  |   +2.59  133 |   +1.59  258 |  +12.18  635 |  Kansas
 120  Jessica Dimaro            =  +4.18      198  |   +1.55  398 |   +2.62   39 |  +29.73  166 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Malia Samuels             =  +4.17      249  |   +1.91  275 |   +2.26   82 |  +26.51  220 |  Indiana
 122  Mackenly Randolph         =  +4.17      153  |   +3.51   47 |   +0.66  834 |  +40.96   42 |  Louisville
 123  Jordyn Jackson            =  +4.16      149  |   +2.61  129 |   +1.55  266 |  +33.01  121 |  Maryland
 124  Taylor Barbot             =  +4.15      239  |   +3.02   85 |   +1.13  487 |  +33.66  113 |  Pittsburgh
 125  Destiny Jackson           =  +4.12       80  |   +2.36  170 |   +1.76  194 |  +59.10    2 |  Illinois
 126  Maddie Webber             =  +4.11      119  |   +2.35  173 |   +1.76  193 |  +43.18   28 |  Illinois
 127  Chloe Briggs              =  +4.11      224  |   +2.56  137 |   +1.55  267 |  +18.04  425 |  California Baptist
 128  Bri McDaniel              =  +4.11      147  |   +2.04  227 |   +2.06  118 |  +28.60  181 |  Maryland
 129  Taliyah Henderson         =  +4.10      219  |   +2.02  233 |   +2.08  114 |  +27.97  189 |  Clemson
 130  Ashlyn Watkins            =  +4.10      164  |   +2.21  194 |   +1.89  157 |  +27.63  195 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Amarachi Kimpson          =  +4.06      271  |   +2.19  198 |   +1.87  164 |  +26.73  215 |  Miami (FL)
 132  Naomi Jones               =  +4.06      195  |   +2.09  218 |   +1.97  139 |  +30.78  150 |  Alabama
 133  Leila Wells               =  +4.04      218  |   +1.85  293 |   +2.19   96 |  +28.56  182 |  Virginia Tech
 134  Jada Richard              =  +4.04      216  |   +1.58  391 |   +2.46   58 |  +23.51  288 |  Ole Miss
 135  Chyra Evans               =  +4.04      209  |   +2.51  145 |   +1.53  272 |  +20.83  350 |  Utah
 136  Naomi White               =  +4.02      197  |   +3.17   73 |   +0.86  669 |  +26.63  218 |  Tennessee
 137  Zakiya Stephenson         =  +4.02      234  |   +1.33  495 |   +2.69   34 |  +14.08  557 |  James Madison
 138  Meredith Mayes            =  +4.01      153  |   +2.44  156 |   +1.57  263 |  +24.81  260 |  Abilene Christian
 139  Carys Baker               =  +4.01      216  |   +2.07  224 |   +1.94  145 |  +36.58   82 |  Louisville
 140  Timea Gardiner            =  +4.01      194  |   +2.20  197 |   +1.81  177 |  +28.26  185 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taylor Stremlow           =  +4.00      167  |   +2.66  121 |   +1.34  362 |  +26.63  217 |  Iowa
 142  Sara Okeke                =  +3.99      175  |   +3.40   51 |   +0.59  898 |  +33.86  111 |  Southern California
 143  Jessica Peterson          =  +3.98      231  |   +1.53  406 |   +2.45   61 |  +17.30  447 |  Auburn
 144  McKinna Brackens          =  +3.97      242  |   +2.69  115 |   +1.28  393 |  +26.82  212 |  Arizona St.
 145  Karlee White              =  +3.97      298  |   +2.98   89 |   +0.99  574 |  +11.67  666 |  Harvard
 146  Brihanna Crittendon       =  +3.94      132  |   +0.85  770 |   +3.09   18 |  +39.86   58 |  Texas
 147  Zahirah Walton            =  +3.93      233  |   +1.97  251 |   +1.96  140 |  +16.40  469 |  West Virginia
 148  Tamar Singer              =  +3.93      285  |   +0.87  759 |   +3.06   19 |  +30.08  159 |  Butler
 149  Vernell Atamah            =  +3.92      180  |   +2.02  232 |   +1.90  153 |  +38.82   66 |  Vanderbilt
 150  Saniya Jackson            =  +3.92      239  |   +1.51  415 |   +2.41   66 |  +31.70  140 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Reese Beaty               =  +3.90      246  |   +2.07  225 |   +1.84  174 |  +22.80  305 |  Mississippi St.
 152  Fadima Tall               =  +3.89      255  |   +2.63  127 |   +1.26  407 |  +11.70  664 |  Princeton
 153  Macie Arzner              =  +3.88      132  |   +2.02  236 |   +1.87  168 |  +41.17   39 |  Pittsburgh
 154  Alana Obianozie           =  +3.88      195  |   +1.86  288 |   +2.02  128 |  +21.42  335 |  Louisiana Tech
 155  Taylor Feldman            =  +3.88      157  |   +2.08  223 |   +1.80  184 |  +25.66  241 |  High Point
 156  Blanca Quinonez           =  +3.85      192  |   +1.08  622 |   +2.77   27 |  +14.06  558 |  UConn
 157  Ava Watson                =  +3.84      253  |   +1.99  245 |   +1.85  171 |  +21.86  326 |  Ohio St.
 158  Nene Ndiaye               =  +3.84      270  |   +2.47  151 |   +1.38  340 |  +27.13  204 |  Oklahoma St.
 159  Natalie Potts             =  +3.84      142  |   +2.10  217 |   +1.74  207 |  +40.59   47 |  Nebraska
 160  Amori Jarrett             =  +3.82      145  |   +2.17  204 |   +1.65  237 |  +22.32  313 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Jade Tillman              =  +3.81      133  |   +2.00  243 |   +1.81  178 |  +31.55  145 |  Ole Miss
 162  Maya Makalusky            =  +3.81      202  |   +2.53  141 |   +1.28  392 |  +29.27  175 |  Indiana
 163  Ashley Sofilkanich        =  +3.81      128  |   +1.93  270 |   +1.88  162 |  +45.59   16 |  Michigan
 164  Bella Hines               =  +3.77      182  |   +2.01  238 |   +1.76  195 |  +39.80   59 |  TCU
 165  Ryann Bennett             =  +3.77      158  |   +3.38   53 |   +0.39 1104 |  +32.11  135 |  Southern California
 166  Jana Sallman              =  +3.77      162  |   +1.30  516 |   +2.47   56 |  +16.04  489 |  Grand Canyon
 167  Meredith Venner           =  +3.75      150  |   +2.50  148 |   +1.25  415 |  +40.39   51 |  Pittsburgh
 168  Laila Hull                =  +3.74      153  |   +1.46  435 |   +2.28   78 |  +24.72  264 |  North Carolina
 169  Ashlyn Koupal             =  +3.73      148  |   +2.91   92 |   +0.82  699 |  +37.70   71 |  Nebraska
 170  Melissa Guillet           =  +3.73      184  |   +2.69  116 |   +1.04  538 |  +24.44  270 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Milou van Vliet           =  +3.71      102  |   +2.46  155 |   +1.26  409 |  +25.37  249 |  Fairfield
 172  Aaliyah Guyton            =  +3.71      146  |   +3.02   84 |   +0.69  806 |  +37.13   78 |  Illinois
 173  Kate Sears                =  +3.71      172  |   +2.11  216 |   +1.60  254 |  +31.57  144 |  Virginia Tech
 174  Brooklyn Meyer            =  +3.70      215  |   +3.54   42 |   +0.16 1360 |   +8.54  822 |  South Dakota St.
 175  Brynn McGaughy            =  +3.70      191  |   +2.46  154 |   +1.24  420 |  +34.12  106 |  Washington
 176  Avary Cain                =  +3.68      254  |   +3.26   62 |   +0.43 1060 |  +19.05  394 |  Oregon
 177  Kenzie Hare               =  +3.67      270  |   +2.17  202 |   +1.50  288 |  +24.73  262 |  Indiana
 178  Kennadi Williams          =  +3.66      146  |   +1.57  392 |   +2.09  107 |  +39.04   65 |  Nebraska
 179  Alex-Anne Bessette        =  +3.66      163  |   +3.03   80 |   +0.63  854 |  +25.29  253 |  Iowa St.
 180  Fatou Diakite             =  +3.65      226  |   +2.18  200 |   +1.47  300 |  +14.87  526 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Shannon Dowell            =  +3.65      208  |   +2.02  237 |   +1.63  246 |  +23.86  278 |  California
 182  Khamil Pierre             =  +3.65      270  |   +2.52  142 |   +1.13  481 |  +16.34  473 |  NC State
 183  Taliah Scott              =  +3.64      265  |   +2.84   97 |   +0.80  713 |  +30.21  157 |  Baylor
 184  Ava Heiden                =  +3.63      209  |   +1.68  349 |   +1.94  143 |  +22.08  319 |  Iowa
 185  Alexia Weaver             =  +3.62      250  |   +1.90  279 |   +1.73  210 |  +16.35  472 |  Louisiana Tech
 186  Divine Tumba              =  +3.61      141  |   +1.95  263 |   +1.66  235 |  +22.84  301 |  West Virginia
 187  Sophia Vital              =  +3.60      235  |   +2.23  191 |   +1.37  343 |  +15.27  518 |  Rhode Island
 188  Julia Scott               =  +3.59      118  |   +2.27  185 |   +1.33  366 |  +35.91   85 |  Clemson
 189  Alancia Ramsey            =  +3.59      195  |   +2.48  150 |   +1.11  496 |  +33.79  112 |  Pittsburgh
 190  Elodie Lutbert            =  +3.58      221  |   +2.72  109 |   +0.86  672 |  +25.90  232 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Me'Arah O'Neal            =  +3.57      178  |   +1.06  627 |   +2.51   47 |  +39.40   62 |  Kentucky
 192  Kambree Taylor            =  +3.57      182  |   +2.11  215 |   +1.46  304 |  +26.13  227 |  BYU
 193  Adriana Díaz              =  +3.57      151  |   +3.31   56 |   +0.26 1250 |  +27.29  201 |  Ohio St.
 194  Diawna Carter-Hartley     =  +3.56      181  |   +2.68  118 |   +0.89  638 |  +17.45  442 |  Xavier
 195  Gia Cooke                 =  +3.55      260  |   +2.60  131 |   +0.96  601 |  +14.79  531 |  West Virginia
 196  Kathy-Emma Otto           =  +3.55      143  |   +1.60  382 |   +1.95  142 |  +29.96  160 |  Michigan St.
 197  Mia Pauldo                =  +3.55      355  |   +3.05   79 |   +0.50  994 |  +20.55  357 |  Rutgers
 198  Leah Macy                 =  +3.54      238  |   +1.86  290 |   +1.68  227 |  +29.27  176 |  Notre Dame
 199  Kennedy Sanders           =  +3.53      196  |   +1.48  425 |   +2.05  120 |  +19.29  389 |  Colorado
 200  Mackenzie Nelson          =  +3.51      279  |   +0.21 1294 |   +3.30   11 |  +23.03  297 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Tori Oehrlein             =  +3.50      150  |   +3.24   64 |   +0.26 1242 |  +28.13  186 |  Minnesota
 202  Audi Crooks               =  +3.50      245  |   +2.21  193 |   +1.29  388 |  +27.83  190 |  Oklahoma St.
 203  Tatum Greene              =  +3.49      197  |   +1.02  648 |   +2.48   53 |  +26.82  213 |  Florida St.
 204  Jordan Speiser            =  +3.49      219  |   +1.99  246 |   +1.50  286 |  +31.95  137 |  Oklahoma
 205  Lourdes Da Silva Costa    =  +3.48      242  |   +1.78  319 |   +1.70  218 |  +12.57  617 |  George Mason
 206  Erin Woodson              =  +3.48      214  |   +2.65  124 |   +0.83  687 |  +17.60  437 |  Abilene Christian
 207  Stailee Heard             =  +3.47      288  |   +2.80  104 |   +0.67  825 |  +24.74  261 |  Oklahoma St.
 208  Emily McDonald            =  +3.46      147  |   +2.40  163 |   +1.06  525 |  +37.49   74 |  Kentucky
 209  Autumn Fleary             =  +3.45      155  |   +1.93  269 |   +1.52  279 |  +27.45  198 |  Duke
 210  Jess-Mine Zodia           =  +3.43      157  |   +1.84  297 |   +1.59  256 |  +30.26  155 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Laia Conesa               =  +3.40      212  |   +2.80  102 |   +0.60  886 |  +18.50  412 |  Utah
 212  Sofia Ceppellotti         =  +3.40      250  |   +1.82  302 |   +1.58  262 |  +23.82  280 |  Texas St.
 213  Lola Lampley              =  +3.38      157  |   +1.70  344 |   +1.68  226 |  +44.71   20 |  LSU
 214  Ruby Whitehorn            =  +3.37      220  |   +2.00  242 |   +1.37  342 |  +26.42  221 |  Arizona St.
 215  Ace Austin                =  +3.36      323  |   +1.88  283 |   +1.48  297 |  +24.54  268 |  Alabama
 216  Kailey Woolston           =  +3.35      265  |   +1.85  294 |   +1.51  283 |  +21.08  348 |  BYU
 217  Mara Braun                =  +3.35      236  |   +2.36  171 |   +1.00  569 |  +22.15  315 |  Minnesota
 218  Anovia Sheals             =  +3.35      312  |   +2.67  120 |   +0.68  817 |   +9.52  767 |  George Mason
 219  Brinley Cannon            =  +3.35      250  |   +1.77  323 |   +1.58  261 |  +21.27  341 |  BYU
 220  Lucia Yenes               =  +3.34      158  |   +2.41  162 |   +0.94  614 |  +19.32  387 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mia Moore                 =  +3.34      257  |   +1.32  506 |   +2.03  125 |  +22.84  302 |  Clemson
 222  Fliss Henderson           =  +3.34      246  |   +1.66  360 |   +1.68  225 |   +6.73  939 |  Columbia
 223  Janeya Grant              =  +3.33      201  |   +1.20  564 |   +2.13  102 |  +19.03  396 |  St. John's (NY)
 224  Aaliyah Moore             =  +3.33      159  |   +1.90  278 |   +1.43  320 |  +27.52  197 |  Tennessee
 225  Natalie Kussow            =  +3.32      226  |   +2.46  153 |   +0.86  665 |  +22.98  298 |  Minnesota
 226  Laci Steele               =  +3.32      181  |   +0.72  846 |   +2.60   41 |  +22.81  303 |  Wisconsin
 227  Aiyana Mitchell           =  +3.31      153  |   +1.62  372 |   +1.70  220 |  +36.20   84 |  Vanderbilt
 228  Logan Nissley             =  +3.30       93  |   +1.87  286 |   +1.43  318 |  +41.15   40 |  Nebraska
 229  Reese Ross                =  +3.30      236  |   +1.49  422 |   +1.81  183 |  +31.61  143 |  Baylor
 230  Addison Bjorn             =  +3.29      125  |   +2.80  101 |   +0.49 1001 |  +39.39   63 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sara Sambolic             =  +3.29       87  |   +1.85  292 |   +1.44  317 |  +39.96   55 |  Michigan St.
 232  Trista Fayta              =  +3.29      265  |   +2.33  176 |   +0.96  599 |  +17.33  445 |  Illinois St.
 233  Arisa Ihara               =  +3.28      240  |   +2.56  138 |   +0.72  785 |  +17.87  429 |  Richmond
 234  Filipa Barros             =  +3.28      251  |   +2.11  214 |   +1.16  459 |  +16.26  479 |  Utah
 235  Rachel Thatcher           =  +3.27      258  |   +2.42  160 |   +0.85  676 |  +12.37  628 |  Penn
 236  Ayanna-Sarai Darrington   =  +3.26      135  |   +2.14  211 |   +1.13  491 |  +32.27  131 |  Arizona St.
 237  Lyla Coogen               =  +3.25       70  |   +1.62  370 |   +1.63  251 |  +34.77   96 |  Virginia
 238  Kiyomi McMiller           =  +3.24      282  |   +2.25  188 |   +1.00  567 |  +12.68  613 |  Florida
 239  Jordan Lee                =  +3.24      217  |   +1.50  421 |   +1.75  203 |  +20.09  368 |  South Carolina
 240  Shaila Nde                =  +3.24      271  |   +1.94  264 |   +1.30  378 |  +12.47  624 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Mecailin Marshall         =  +3.24      177  |   +1.48  424 |   +1.76  197 |  +19.34  386 |  Colorado
 242  Keziah Lofton             =  +3.23       99  |   +1.10  608 |   +2.13  103 |  +46.70   15 |  Oklahoma
 243  Ambrosia Cole             =  +3.23      290  |   +0.79  808 |   +2.44   62 |  +13.80  564 |  Texas Tech
 244  Lili Krasovec             =  +3.23      201  |   +1.01  657 |   +2.22   91 |  +31.67  142 |  Butler
 245  Claire O'Connor           =  +3.21      136  |   +1.93  271 |   +1.29  387 |  +23.54  286 |  Colorado
 246  Rusne Augustinaite        =  +3.21      209  |   +1.34  487 |   +1.87  166 |  +25.51  246 |  Clemson
 247  Madison Francis           =  +3.21      228  |   +2.39  166 |   +0.82  697 |  +21.70  329 |  Mississippi St.
 248  Aubrey Shaw               =  +3.20      148  |   +0.96  694 |   +2.24   89 |  +17.45  443 |  Harvard
 249  Mary Moses Amaniyo        =  +3.19      201  |   +1.20  563 |   +1.99  134 |  +16.14  485 |  UTEP
 250  Mailien Rolf              =  +3.18      226  |   +1.76  326 |   +1.42  321 |  +18.04  426 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Grace McCallop            =  +3.17      194  |   +1.17  574 |   +2.01  131 |  +23.38  290 |  Arkansas
 252  Sydney Benally            =  +3.17      251  |   +1.66  362 |   +1.51  281 |  +22.10  317 |  BYU
 253  Kymora Johnson            =  +3.16      290  |   +2.70  114 |   +0.46 1030 |  +12.62  615 |  Virginia
 254  Gracie Merkle             =  +3.16      133  |   +1.63  365 |   +1.52  277 |  +28.84  180 |  Minnesota
 255  Madison Greene            =  +3.15      190  |   +1.27  521 |   +1.88  163 |  +32.32  129 |  Vanderbilt
 256  Aniah Alexis              =  +3.15      251  |   +1.09  615 |   +2.06  119 |  +19.81  374 |  Rice
 257  Khady Leye                =  +3.15      213  |   +3.38   54 |   -0.23 1779 |  +16.90  455 |  NC State
 258  Keanna Salave'a           =  +3.14      141  |   +1.10  611 |   +2.04  124 |  +18.66  406 |  Idaho
 259  Ky'She Lunan              =  +3.13      240  |   +1.33  498 |   +1.81  182 |  +18.40  416 |  NC State
 260  Maysen Hill               =  +3.13      194  |   +1.99  244 |   +1.14  475 |  +34.50   99 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Talaysia Cooper           =  +3.12      176  |   +0.47 1055 |   +2.65   37 |  +22.09  318 |  Ole Miss
 262  Hannah Chicken            =  +3.12      216  |   +1.38  471 |   +1.74  208 |  +18.76  399 |  Illinois St.
 263  Danyella Mporokoso        =  +3.11      224  |   +2.86   95 |   +0.25 1263 |  +18.76  400 |  Illinois St.
 264  Rylie Theuerkauf          =  +3.10      204  |   +1.77  324 |   +1.34  364 |  +24.87  259 |  Tennessee
 265  Bella Flemings            =  +3.09      140  |   +1.95  260 |   +1.14  477 |  +27.27  202 |  Duke
 266  Macie Phifer              =  +3.08      175  |   +1.00  661 |   +2.08  112 |  +21.22  343 |  Mississippi St.
 267  Hope Hassmann             =  +3.07      168  |   +2.15  205 |   +0.92  625 |  +15.22  519 |  Idaho
 268  Edina Strausz             =  +3.07      193  |   +1.80  317 |   +1.27  398 |  +25.18  255 |  Tulane
 269  Sa'Myah Smith             =  +3.06      195  |   +1.98  249 |   +1.08  510 |  +31.67  141 |  Oklahoma
 270  Aneisha Scott             =  +3.06      280  |   +2.51  144 |   +0.55  936 |  +15.59  501 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Taissa Queiroz            =  +3.05      144  |   +1.42  452 |   +1.63  249 |  +23.33  291 |  North Carolina
 272  Kennedie Shuler           =  +3.04      264  |   +2.08  220 |   +0.96  598 |   +8.66  816 |  Oregon St.
 273  Trinity Jones             =  +3.04      148  |   +1.76  327 |   +1.28  390 |  +28.28  184 |  Maryland
 274  Meeyah Green              =  +3.02      130  |   +1.81  309 |   +1.21  438 |  +30.61  151 |  Clemson
 275  Gina Garcia               =  +3.02      281  |   +2.01  239 |   +1.01  560 |  +12.09  639 |  Kansas St.
 276  Sienna Harvey             =  +3.01      263  |   +1.60  384 |   +1.41  324 |  +17.64  434 |  Iowa St.
 277  Olivia Vukosa             =  +3.01      133  |   +0.52  995 |   +2.49   52 |  +16.31  475 |  UConn
 278  Saniya Burks              =  +3.00      250  |   +1.52  413 |   +1.48  296 |  +22.67  308 |  Texas St.
 279  Isimenme Ozzy-Momodu      =  +2.99      141  |   +1.97  252 |   +1.02  549 |  +34.86   95 |  Oklahoma
 280  Cassie Gallagher          =  +2.98      214  |   +2.26  186 |   +0.72  789 |   +7.36  897 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Anete Adler               =  +2.97      106  |   +1.96  256 |   +1.01  559 |  +27.17  203 |  Colorado
 282  Katie Collins             =  +2.96      241  |   +2.37  169 |   +0.59  897 |  +11.79  660 |  Penn
 283  Lauren Olsen              =  +2.96      227  |   +2.27  184 |   +0.69  808 |  +14.96  524 |  California Baptist
 284  Leah Harmon               =  +2.96      160  |   +2.28  183 |   +0.68  816 |  +25.56  245 |  Minnesota
 285  Cali Smallwood            =  +2.96      115  |   +1.81  308 |   +1.15  473 |  +29.87  163 |  Mississippi St.
 286  Hailey Adams              =  +2.96      263  |   +0.26 1236 |   +2.70   32 |  +18.52  411 |  Rice
 287  Aaliyah Roberson          =  +2.94      220  |   +2.53  140 |   +0.41 1080 |  +27.74  192 |  Alabama
 288  Ehis Etute                =  +2.93      289  |   +3.21   66 |   -0.28 1832 |  +15.29  516 |  Oregon
 289  Grace Ezebilo             =  +2.93      265  |   +1.63  368 |   +1.30  381 |  +15.30  515 |  SMU
 290  Claire Johnson            =  +2.93      206  |   +1.71  341 |   +1.22  433 |  +13.01  597 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Candy Edokpaigbe          =  +2.91      233  |   +1.07  625 |   +1.84  172 |  +14.11  555 |  San Francisco
 292  Nya Smith                 =  +2.91      300  |   +1.64  364 |   +1.27  399 |  +17.45  441 |  Georgia
 293  Natasa Tausova            =  +2.91      121  |   +1.87  284 |   +1.03  542 |  +22.03  321 |  San Francisco
 294  Jade Weathersby           =  +2.90      204  |   +1.92  272 |   +0.98  583 |  +13.39  573 |  Florida
 295  Emilee Fox                =  +2.89      212  |   +3.24   65 |   -0.34 1908 |   +7.20  908 |  South Dakota St.
 296  Anna Minaeva              =  +2.89      166  |   +1.98  247 |   +0.91  627 |  +42.95   30 |  LSU
 297  Bree Robinson             =  +2.89      274  |   +0.75  825 |   +2.13  101 |   +9.52  766 |  James Madison
 298  Morgan Stewart            =  +2.87      236  |   +2.43  157 |   +0.44 1045 |  +20.65  354 |  Florida St.
 299  Zania Socka-Nguemen       =  +2.87      196  |   +1.58  390 |   +1.30  382 |  +25.32  252 |  Indiana
 300  Maddi Stewart             =  +2.87      108  |   +0.96  693 |   +1.91  150 |  +40.55   48 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Doneelah Washington       =  +2.87      158  |   +1.44  447 |   +1.43  319 |  +25.07  257 |  Ole Miss
 302  Milan Brown               =  +2.86      290  |   +0.44 1085 |   +2.42   65 |  +16.40  470 |  Georgia
 303  Tjasa Turnsek             =  +2.84      228  |   +1.61  375 |   +1.24  423 |  +18.62  407 |  Iowa St.
 304  Shania James              =  +2.84      248  |   +1.67  356 |   +1.17  457 |  +16.03  492 |  SMU
 305  Nikki Kerstein            =  +2.82      143  |   +1.12  596 |   +1.69  221 |  +24.59  266 |  Wisconsin
 306  Katie Fiso                =  +2.81      342  |   +3.74   35 |   -0.93 2446 |  +13.29  578 |  Oregon
 307  Albina Syla               =  +2.80      145  |   +1.50  418 |   +1.30  376 |  +26.78  214 |  California
 308  Ny'Ceara Pryor            =  +2.79      238  |   +1.39  467 |   +1.40  327 |  +15.54  505 |  St. John's (NY)
 309  Halle Vice                =  +2.79       97  |   +1.33  494 |   +1.46  308 |  +26.00  231 |  Marquette
 310  Kassie Ingram             =  +2.78      180  |   +1.26  529 |   +1.52  275 |   +9.86  751 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jayda Brown               =  +2.77      155  |   +0.17 1340 |   +2.60   40 |  +29.63  170 |  Tulane
 312  Lena Girardi              =  +2.77      234  |   +1.96  255 |   +0.81  709 |  +16.29  476 |  Utah
 313  Judit Valero              =  +2.76      243  |   +0.78  813 |   +1.98  136 |  +29.22  178 |  Butler
 314  Nevaeh Thomas             =  +2.75      256  |   +1.63  369 |   +1.13  486 |  +16.08  487 |  Illinois St.
 315  Fatmata Janneh            =  +2.75      185  |   +2.21  192 |   +0.54  957 |  +21.89  323 |  Tennessee
 316  Zoey Ward                 =  +2.75      305  |   +2.75  107 |   -0.00 1531 |  +15.45  507 |  DePaul
 317  Skye Belker               =  +2.75      289  |   +1.27  526 |   +1.48  298 |   +7.80  871 |  Princeton
 318  Addison Baxter            =  +2.73      221  |   +0.95  709 |   +1.79  189 |  +16.95  454 |  Miami (OH)
 319  Adeang Ring               =  +2.73      141  |   +1.56  397 |   +1.17  458 |  +18.58  408 |  Virginia
 320  Rainey Welson             =  +2.72      136  |   +1.32  504 |   +1.41  325 |  +30.94  148 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Sophie Glancey            =  +2.72      245  |   +3.10   76 |   -0.39 1961 |   +9.64  761 |  Santa Clara
 322  Aniya Trent               =  +2.71      183  |   +1.40  461 |   +1.31  372 |  +26.24  225 |  Virginia Tech
 323  Saniyah Craig             =  +2.71      197  |   +1.90  277 |   +0.81  707 |  +13.20  586 |  Temple
 324  Kennedy Cambridge         =  +2.70      245  |   +0.42 1102 |   +2.28   77 |  +18.19  423 |  Ohio St.
 325  Mya Babbitt               =  +2.69      195  |   +1.80  312 |   +0.88  640 |  +20.77  351 |  Iowa St.
 326  Kennedy Klick             =  +2.68      121  |   +1.47  431 |   +1.21  436 |  +26.96  208 |  Minnesota
 327  Emily Fisher              =  +2.67      110  |   +1.07  623 |   +1.60  255 |  +36.92   80 |  Nebraska
 328  Savannah Henderson        =  +2.66      212  |   +1.97  253 |   +0.69  807 |  +22.65  309 |  Florida St.
 329  Ines Goryanova            =  +2.65      143  |   +1.66  357 |   +0.99  576 |  +35.81   86 |  Baylor
 330  Pania Davis               =  +2.65       99  |   +1.80  314 |   +0.85  673 |  +34.20  105 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jhai Johnson              =  +2.64      155  |   +1.24  545 |   +1.40  330 |  +32.21  133 |  Vanderbilt
 332  Nevaeh Foster             =  +2.64      248  |   +1.77  322 |   +0.87  650 |  +12.24  634 |  UIC
 333  Qadence Samuels           =  +2.64      270  |   +1.60  377 |   +1.04  537 |  +13.07  595 |  NC State
 334  Gianna Corbitt            =  +2.63      191  |   +1.27  522 |   +1.35  350 |  +25.59  243 |  Miami (FL)
 335  Callin Hake               =  +2.63      223  |   +0.65  898 |   +1.97  137 |  +22.97  299 |  Oklahoma St.
 336  Tori Schlagel             =  +2.62      205  |   +0.98  681 |   +1.64  244 |  +11.38  681 |  South Dakota
 337  Madison Morson            =  +2.62      155  |   +1.16  576 |   +1.46  307 |  +24.93  258 |  Arizona St.
 338  Zennia Thomas             =  +2.62      196  |   +2.39  165 |   +0.23 1284 |  +23.30  293 |  Rutgers
 339  Ja'Mia Harris             =  +2.61      220  |   +0.26 1237 |   +2.35   70 |  +13.82  563 |  Auburn
 340  Johnea Donahue            =  +2.61      248  |   +2.14  208 |   +0.46 1027 |   +8.23  843 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Alyssa Latham             =  +2.55      141  |   +1.82  306 |   +0.73  776 |  +25.83  235 |  Virginia Tech
 342  Ellie Muller              =  +2.55      154  |   +2.03  229 |   +0.51  978 |  +21.27  342 |  Missouri
 343  Kayla Nelms               =  +2.54      136  |   +2.86   96 |   -0.31 1871 |  +34.08  107 |  Baylor
 344  Raegan McCowan            =  +2.54      291  |   +2.43  159 |   +0.11 1409 |  +19.38  385 |  Houston
 345  Anaya Hardy               =  +2.52      204  |   +1.15  581 |   +1.37  341 |  +27.38  199 |  Notre Dame
 346  Olivia Hutcherson         =  +2.52      226  |   +1.22  556 |   +1.31  373 |   +7.86  867 |  Princeton
 347  Kennedy Fauntleroy        =  +2.52      204  |   +2.34  175 |   +0.18 1333 |  +20.61  355 |  Tennessee
 348  Kylie Torrence            =  +2.52      198  |   +0.40 1115 |   +2.12  105 |  +27.30  200 |  Alabama
 349  Maya Hernandez            =  +2.52      186  |   +1.73  334 |   +0.79  726 |  +18.23  421 |  LMU (CA)
 350  Aryss Macktoon            =  +2.51      143  |   +1.24  544 |   +1.27  403 |  +23.33  292 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Mary Ashley Stevenson     =  +2.51      225  |   +0.63  912 |   +1.89  161 |   +5.00 1045 |  Columbia
 352  Lulu Twidale              =  +2.51      228  |   +1.57  393 |   +0.94  615 |  +19.89  373 |  California
 353  Josephine Fontana         =  +2.50      211  |   +1.73  333 |   +0.78  737 |  +17.43  444 |  Richmond
 354  Nuria Jurjo               =  +2.50      181  |   +1.16  577 |   +1.34  358 |  +19.72  377 |  Miami (OH)
 355  Mataya Gayle              =  +2.50      235  |   +2.31  179 |   +0.18 1334 |  +10.59  720 |  Penn
 356  Taylor Barnes             =  +2.49      239  |   +1.25  535 |   +1.23  428 |  +20.31  363 |  California
 357  Meghan Andersen           =  +2.48      245  |   +1.23  553 |   +1.26  410 |   +6.89  926 |  Fairfield
 358  Brooke Moore              =  +2.48      134  |   +1.02  647 |   +1.46  306 |  +22.80  306 |  St. John's (NY)
 359  Dakota Howard             =  +2.48      192  |   +0.69  868 |   +1.79  188 |  +19.92  372 |  Georgia
 360  Jailyn Banks              =  +2.46      209  |   +0.42 1101 |   +2.04  123 |  +16.77  458 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Esmeralda Enriquez        =  +2.45      245  |   +2.02  235 |   +0.44 1051 |  +21.28  340 |  Houston
 362  LaNae' Corbett            =  +2.45      151  |   +0.06 1440 |   +2.39   68 |  +12.48  623 |  Elon
 363  Jill Jekot                =  +2.45      172  |   +1.59  386 |   +0.86  670 |   +3.93 1112 |  Saint Joseph's
 364  Lola Donez                =  +2.44      166  |   +0.94  712 |   +1.51  284 |  +13.32  576 |  Fresno St.
 365  Samantha Voll             =  +2.44      123  |   +1.66  358 |   +0.78  734 |  +18.09  424 |  St. Thomas (MN)
 366  Jana El Alfy              =  +2.44       93  |   +1.09  616 |   +1.35  353 |  +20.37  361 |  UConn
 367  Heidi Williams            =  +2.43      204  |   +1.31  511 |   +1.13  490 |  +12.72  610 |  UMBC
 368  Tabitha Betson            =  +2.43      152  |   +1.63  366 |   +0.79  724 |  +29.31  174 |  Michigan St.
 369  Madalena Amaro            =  +2.42      225  |   +0.79  806 |   +1.63  248 |  +14.18  554 |  Monmouth
 370  Shay Bollin               =  +2.41      148  |   +1.21  560 |   +1.20  440 |  +20.46  359 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Maddyn Greenway           =  +2.41      133  |   +1.23  552 |   +1.18  452 |  +37.84   70 |  Kentucky
 372  Jacey Boesel              =  +2.41      116  |   +0.91  732 |   +1.50  287 |  +15.66  500 |  Idaho
 373  Carleigh Wenzel           =  +2.41      196  |   +0.92  725 |   +1.49  290 |  +23.66  283 |  Virginia Tech
 374  Alisha Peavy              =  +2.40      200  |   +1.12  598 |   +1.29  389 |  +18.70  404 |  Tulsa
 375  Reniya Kelly              =  +2.40      207  |   +1.80  315 |   +0.60  885 |  +13.16  590 |  North Carolina
 376  Leia Edwards              =  +2.40      179  |   +1.86  291 |   +0.54  946 |   +6.36  961 |  Lehigh
 377  Aliyahna Morris           =  +2.39      227  |   +1.67  354 |   +0.73  781 |   +3.68 1134 |  Arizona
 378  Alicia Tournebize         =  +2.39       71  |   +0.67  884 |   +1.72  212 |  +35.50   89 |  South Carolina
 379  GiGi Gamble               =  +2.39      251  |   +1.37  477 |   +1.02  550 |  +12.02  647 |  Monmouth
 380  Mary-Anna Asare           =  +2.38      284  |   +1.60  380 |   +0.78  730 |  +11.45  677 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Kyndal Walker             =  +2.38       80  |   +0.29 1200 |   +2.08  109 |   +6.93  923 |  Georgia Tech
 382  Blessing Adebanjo         =  +2.38      138  |   +0.36 1140 |   +2.02  129 |  +23.56  284 |  Georgia
 383  Olivia Tucker             =  +2.37       92  |   +1.41  458 |   +0.97  593 |  +27.74  193 |  St. John's (NY)
 384  Nyla Brooks               =  +2.36      257  |   +2.51  146 |   -0.14 1690 |  +13.23  583 |  North Carolina
 385  Jadyn Donovan             =  +2.36       85  |   +0.87  757 |   +1.49  293 |  +29.21  179 |  Duke
 386  Ari Long                  =  +2.36      309  |   +1.54  403 |   +0.81  701 |  +13.19  589 |  Oregon
 387  Evelina Otto              =  +2.36      129  |   +1.82  301 |   +0.53  965 |  +18.92  397 |  Utah
 388  Amiya Joyner              =  +2.35      164  |   +1.67  355 |   +0.68  815 |  +32.76  123 |  Louisville
 389  Emily McElmurry           =  +2.35      145  |   +1.67  353 |   +0.68  821 |   +6.88  927 |  Eastern Wash.
 390  Evalyse Cole              =  +2.34      227  |   +0.58  939 |   +1.75  198 |   +5.71  998 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Torin Rogers              =  +2.34      158  |   +0.15 1363 |   +2.19   97 |  +12.30  630 |  App State
 392  Ruby Perkins              =  +2.34      227  |   +0.69  865 |   +1.65  242 |  +19.29  390 |  California
 393  Delaney Gibb              =  +2.33      267  |   +1.84  295 |   +0.49 1004 |  +19.61  381 |  BYU
 394  Kennedy Austin            =  +2.33      184  |   +1.54  404 |   +0.79  727 |  +13.77  565 |  UMBC
 395  Camryn Tade               =  +2.33      238  |   +1.38  475 |   +0.95  606 |   +7.59  884 |  Army West Point
 396  Elsa Lemmilä              =  +2.32      197  |   +0.24 1254 |   +2.08  113 |  +19.29  388 |  Ohio St.
 397  Lay Fantroy               =  +2.32      222  |   +0.83  776 |   +1.48  294 |  +21.51  332 |  Texas St.
 398  Channah Gannon            =  +2.32      134  |   +0.27 1221 |   +2.04  122 |   +0.42 1371 |  Southern Ind.
 399  Journey Houston           =  +2.31      152  |   +0.94  711 |   +1.38  339 |  +19.94  371 |  Iowa
 400  Ella Uriarte              =  +2.31      163  |   +1.35  485 |   +0.97  592 |  +12.71  612 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Fiona Hastick             =  +2.31      215  |   +1.16  578 |   +1.15  467 |   +7.95  863 |  Army West Point
 402  Ariyana Cradle            =  +2.31      166  |   +1.00  664 |   +1.31  374 |  +29.32  173 |  Louisville
 403  Gigi Bower                =  +2.31      101  |   +1.31  507 |   +1.00  568 |  +13.62  569 |  Ohio
 404  Payton Hull               =  +2.31      210  |   +1.31  512 |   +1.00  563 |  +14.89  525 |  Abilene Christian
 405  Alisa Williams            =  +2.31      140  |   +1.11  602 |   +1.19  447 |  +25.65  242 |  Indiana
 406  Amber Tretter             =  +2.29      171  |   +0.59  937 |   +1.71  215 |  +20.12  366 |  Miami (OH)
 407  Julianna LaMendola        =  +2.29      211  |   +1.36  478 |   +0.93  623 |  +16.62  463 |  Miami (OH)
 408  Jocelyn Faison            =  +2.29      128  |   +0.50 1020 |   +1.79  186 |  +21.69  330 |  Iowa
 409  Lainie Douglas            =  +2.29      186  |   +1.25  540 |   +1.04  535 |  +12.90  603 |  Missouri St.
 410  Landon Forbes             =  +2.28      144  |   +1.47  428 |   +0.81  704 |  +16.06  488 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jamisyn Stinson           =  +2.28      163  |   +1.84  296 |   +0.44 1041 |   +8.06  850 |  North Florida
 412  Clare Valentine           =  +2.28      194  |   +0.49 1040 |   +1.80  185 |   +8.05  851 |  Idaho St.
 413  Kate Clarke               =  +2.28      308  |   +1.47  429 |   +0.81  708 |  +15.30  513 |  DePaul
 414  Carmen Richardson         =  +2.28      141  |   -0.94 2342 |   +3.21   14 |  +10.27  731 |  ETSU
 415  Abigail Wright            =  +2.28      271  |   +1.20  566 |   +1.08  513 |   +9.03  794 |  Harvard
 416  Mikaia Litza              =  +2.27      321  |   +2.34  174 |   -0.07 1614 |  +14.57  535 |  DePaul
 417  Louis Volker              =  +2.27      273  |   +2.14  209 |   +0.13 1387 |  +16.41  468 |  DePaul
 418  Janessa Kelley            =  +2.27      108  |   +0.67  885 |   +1.60  253 |   +8.59  819 |  Alabama A&M
 419  Lani Smallwood            =  +2.27       92  |   +0.80  801 |   +1.47  299 |  +29.65  169 |  Mississippi St.
 420  Laniah Wills              =  +2.25      144  |   +2.32  177 |   -0.06 1603 |  +28.02  187 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Ann Zachariah             =  +2.25      205  |   +1.71  338 |   +0.54  959 |  +14.27  547 |  VCU
 422  Taya Ellis                =  +2.25      169  |   +0.55  963 |   +1.70  219 |  +26.85  211 |  Butler
 423  Alyssa Sand               =  +2.24      160  |   +1.11  604 |   +1.13  480 |  +11.95  651 |  St. Thomas (MN)
 424  Jaylah Lampley            =  +2.24      278  |   +1.53  410 |   +0.72  791 |  +20.12  365 |  Rutgers
 425  Phoenix Stotijn           =  +2.24      208  |   +1.01  655 |   +1.23  429 |  +14.24  549 |  Auburn
 426  Koko Akridge              =  +2.23      206  |   +0.30 1195 |   +1.94  146 |  +12.47  625 |  Sacramento St.
 427  Averie Lower              =  +2.23      151  |   +1.35  482 |   +0.88  643 |  +25.74  238 |  Arizona St.
 428  Anya McKenzie             =  +2.22      115  |   +1.47  432 |   +0.76  753 |  +19.23  392 |  New Hampshire
 429  Olivia Klanac             =  +2.22      182  |   +2.80  103 |   -0.58 2146 |   +4.36 1085 |  Coastal Carolina
 430  Daniela López             =  +2.22      195  |   +0.69  869 |   +1.53  270 |   +8.45  825 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Aina Cargol               =  +2.22      245  |   +0.60  930 |   +1.62  252 |  +12.64  614 |  San Francisco
 432  Brooke Coffey             =  +2.22       91  |   +0.33 1161 |   +1.89  156 |  +40.49   49 |  Alabama
 433  Jordin Blackmon           =  +2.22      174  |   +0.69  866 |   +1.53  274 |  +21.88  325 |  Rice
 434  Kaleo Anderson            =  +2.21      136  |   +0.56  960 |   +1.66  236 |  +25.50  247 |  Virginia Tech
 435  Vittoria Blasigh          =  +2.21      390  |   +1.89  280 |   +0.32 1177 |  +10.66  717 |  UCF
 436  Lyriq Mastin              =  +2.21      131  |   +0.40 1111 |   +1.81  181 |   +7.53  888 |  Tennessee Tech
 437  Ksenija Scepanovic        =  +2.21      223  |   +1.11  607 |   +1.11  501 |   +7.27  902 |  Seton Hall
 438  Gianna Smith              =  +2.21       75  |   +1.34  488 |   +0.87  659 |  +25.36  250 |  Colorado St.
 439  Taryn Sides               =  +2.21      302  |   +0.79  804 |   +1.41  322 |   +9.76  755 |  Kansas St.
 440  Skylar Forbes             =  +2.20      243  |   +1.82  304 |   +0.39 1109 |  +12.55  618 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Ja'Kyah Smith             =  +2.20      200  |   +0.94  710 |   +1.25  413 |  +23.55  285 |  Tulane
 442  Hilke Feldrappe           =  +2.19      239  |   +0.26 1238 |   +1.93  148 |   +3.03 1174 |  Columbia
 443  Anisa Akinola             =  +2.18      130  |   -0.28 1725 |   +2.46   59 |   +8.32  836 |  Queens (NC)
 444  Kelsey Joens              =  +2.18      192  |   +1.00  668 |   +1.19  448 |   +3.15 1168 |  Villanova
 445  Emilee Skinner            =  +2.18      140  |   +0.88  754 |   +1.30  380 |  +21.90  322 |  Duke
 446  Juliann Woodard           =  +2.18      298  |   +0.53  984 |   +1.65  243 |  +10.77  709 |  High Point
 447  Natalia Chavez            =  +2.18      116  |   +1.60  383 |   +0.58  915 |  +18.20  422 |  Abilene Christian
 448  Kinley Lewis              =  +2.17      113  |   +0.28 1212 |   +1.90  155 |  +14.36  542 |  James Madison
 449  Laura Vilcinskas          =  +2.17      111  |   +1.51  414 |   +0.65  839 |  +38.25   69 |  TCU
 450  Jordan Marshall           =  +2.17      225  |   +0.42 1099 |   +1.75  205 |  +14.23  550 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Tootie Lockett            =  +2.17      184  |   +0.90  740 |   +1.26  405 |  +18.68  405 |  Mississippi St.
 452  Jasmine Brown-Hagger      =  +2.16      133  |   +2.47  152 |   -0.30 1860 |  +32.56  124 |  Illinois
 453  Lydia Chatira             =  +2.16      298  |   +1.74  331 |   +0.42 1061 |   +8.84  804 |  Harvard
 454  Zoe Borter                =  +2.16      190  |   +0.30 1188 |   +1.85  170 |  +10.34  730 |  UC Santa Barbara
 455  Kendall Bennett           =  +2.15      294  |   +1.26  532 |   +0.90  634 |   +3.78 1127 |  Binghamton
 456  Myanna Hatchette          =  +2.15      248  |   +0.92  720 |   +1.23  430 |   +6.36  962 |  Siena
 457  Mafalda Monteiro          =  +2.14      153  |   +0.47 1053 |   +1.67  229 |  +13.25  581 |  Bowling Green
 458  Moriah Murray             =  +2.14      229  |   +1.30  514 |   +0.84  678 |  +11.55  672 |  Florida
 459  Ahrray Young              =  +2.14      139  |   +0.79  803 |   +1.35  354 |  +11.04  696 |  UC Irvine
 460  Mary Carter               =  +2.13      257  |   +1.39  466 |   +0.74  766 |  +13.14  592 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Ally Sweeney              =  +2.13      305  |   +2.37  168 |   -0.24 1800 |  +12.85  607 |  Richmond
 462  Aurora Sørbye             =  +2.13      243  |   +2.08  221 |   +0.05 1473 |  +14.71  532 |  Wake Forest
 463  Emma Troxell              =  +2.13      140  |   +1.22  554 |   +0.91  630 |  +17.14  449 |  Abilene Christian
 464  Tanja Valancic            =  +2.13      177  |   +0.91  733 |   +1.22  432 |   +0.04 1401 |  Washington St.
 465  Libby Hutton              =  +2.12      169  |   +1.94  266 |   +0.19 1328 |  +12.78  609 |  Boise St.
 466  Amaya Stewart             =  +2.12      168  |   +1.93  268 |   +0.19 1330 |  +13.58  571 |  Rhode Island
 467  Whitley Rogers            =  +2.12      161  |   +1.96  258 |   +0.16 1356 |  +17.87  428 |  Arkansas
 468  Jami Hill                 =  +2.11      127  |   +2.14  210 |   -0.02 1563 |  +33.63  114 |  Pittsburgh
 469  Emmie Streams-Stevens     =  +2.11      134  |   +1.70  342 |   +0.41 1081 |   +5.05 1041 |  Maine
 470  Leah Philpotts            =  +2.11      116  |   -0.20 1655 |   +2.31   75 |  +19.75  376 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Camdyn Nelson             =  +2.11      304  |   +1.94  265 |   +0.17 1351 |   +5.41 1021 |  Northwestern
 472  Rhyan Mogel               =  +2.10      143  |   +0.96  699 |   +1.15  470 |  +11.29  687 |  Portland
 473  Kamora Pruitt             =  +2.10      163  |   +0.95  700 |   +1.15  471 |  +13.75  566 |  NC State
 474  Brittany Harshaw          =  +2.10      222  |   +0.74  835 |   +1.36  346 |  +11.76  662 |  Kansas
 475  Amayah Garcia             =  +2.10      164  |   +1.93  267 |   +0.16 1359 |  +25.58  244 |  Washington
 476  Brooklynn Haywood         =  +2.09      218  |   +2.15  206 |   -0.05 1591 |  +13.19  588 |  Oregon
 477  Louann Battiston          =  +2.09      269  |   +0.16 1352 |   +1.93  147 |  +16.27  477 |  Rice
 478  Saniyah King              =  +2.09      184  |   -0.25 1705 |   +2.34   71 |   +6.87  929 |  Seton Hall
 479  Alexis Bordas             =  +2.08       77  |   +0.77  819 |   +1.32  370 |  +29.27  177 |  West Virginia
 480  Logyn Greer               =  +2.08      193  |   +0.74  838 |   +1.34  359 |  +15.30  514 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Meadow Roland             =  +2.07      203  |   +1.72  337 |   +0.35 1147 |   +3.91 1116 |  UNLV
 482  Breona Hurd               =  +2.06      225  |   +1.25  541 |   +0.81  711 |  +11.71  663 |  Virginia
 483  Sophie Swanson            =  +2.05      224  |   +2.18  201 |   -0.13 1677 |   +3.91 1115 |  Dayton
 484  Cyanne Coe                =  +2.05      187  |   +0.80  798 |   +1.25  416 |   +8.22  845 |  Fairfield
 485  Bri Robinson              =  +2.05      139  |   +1.43  449 |   +0.62  872 |  +16.09  486 |  South Dakota
 486  Gracie Grzesk             =  +2.05      136  |   +2.40  164 |   -0.35 1912 |   +9.39  777 |  Green Bay
 487  Sitaya Fagan              =  +2.05      120  |   +1.72  336 |   +0.33 1170 |  +30.42  152 |  Southern California
 488  Shayla Smith              =  +2.05      206  |   +1.09  617 |   +0.96  600 |  +10.85  705 |  Temple
 489  Taylor Wilson             =  +2.05      208  |   +0.52 1002 |   +1.53  273 |   +7.12  911 |  Army West Point
 490  Safi Kolliegbo            =  +2.04      218  |   +1.59  388 |   +0.45 1034 |   +4.21 1091 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Kate Hollifield           =  +2.04      169  |   +0.96  697 |   +1.08  509 |  +11.87  656 |  Western Caro.
 492  Kristen McMillan          =  +2.04      177  |   +0.95  702 |   +1.09  508 |  +13.30  577 |  Indiana St.
 493  Ayanna Patterson          =  +2.04       71  |   +1.42  453 |   +0.62  863 |  +43.20   27 |  Kentucky
 494  Maren Westin              =  +2.03      118  |   +1.17  571 |   +0.86  668 |  +12.49  622 |  Green Bay
 495  Kaelyn Hamilton           =  +2.03      207  |   +1.80  316 |   +0.23 1277 |  +21.44  334 |  Houston
 496  Johanna Potter            =  +2.03      115  |   +0.28 1214 |   +1.75  200 |  +17.80  431 |  Stony Brook
 497  Niamya Holloway           =  +2.03      178  |   +0.17 1338 |   +1.86  169 |   +5.46 1017 |  Creighton
 498  Brianna McDermott         =  +2.03      173  |   +1.45  444 |   +0.58  907 |   +3.61 1140 |  Holy Cross
 499  Rhema Collins             =  +2.03      167  |   +1.50  416 |   +0.52  972 |  +11.63  669 |  Texas Tech
 500  Natalya Hodge             =  +2.03      179  |   +0.50 1017 |   +1.52  276 |  +18.00  427 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Journee Hampton           =  +2.03      211  |   +1.12  594 |   +0.90  633 |   +6.34  965 |  UT Arlington
 502  Daniah Trammell           =  +2.02      166  |   +0.68  879 |   +1.35  357 |  +18.30  417 |  Arkansas
 503  Savi Mi                   =  +2.02      145  |   +1.71  339 |   +0.31 1194 |  +15.41  509 |  San Francisco
 504  Mariam Traore             =  +2.01       97  |   +1.71  340 |   +0.31 1192 |  +26.69  216 |  BYU
 505  Delanie Hill              =  +2.01      219  |   +1.88  281 |   +0.13 1394 |  +11.68  665 |  Rhode Island
 506  Marley Bell               =  +2.01      128  |   +1.82  303 |   +0.19 1326 |   +9.45  772 |  Bethune-Cookman
 507  Skylar Jones              =  +2.01      145  |   +1.44  446 |   +0.57  922 |  +27.06  205 |  Baylor
 508  Grace Mbugua              =  +2.01      108  |   +0.77  814 |   +1.24  426 |  +33.36  119 |  Louisville
 509  Rebecca Donnelly          =  +2.00      220  |   +2.03  228 |   -0.04 1573 |   +6.56  948 |  UC Davis
 510  Talexa Weeter             =  +1.99      132  |   +0.32 1171 |   +1.67  231 |  +24.54  269 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Tateyoina Harris          =  +1.99      148  |   +1.62  373 |   +0.37 1127 |   +5.12 1039 |  Coastal Carolina
 512  Nyadieng Yiech            =  +1.98      243  |   +1.10  610 |   +0.88  644 |   +5.40 1022 |  Grand Canyon
 513  Ashley Knox               =  +1.97       83  |   +1.64  363 |   +0.33 1166 |  +23.13  294 |  Auburn
 514  Peyton Gerdes             =  +1.97      248  |   +0.39 1120 |   +1.58  260 |  +11.57  670 |  High Point
 515  Brooke Winchester         =  +1.97      111  |   +1.75  328 |   +0.22 1286 |  +11.56  671 |  North Florida
 516  Martina Anyango           =  +1.97      172  |   +1.46  438 |   +0.51  980 |  +13.71  567 |  Texas Tech
 517  Olivia Hamlin             =  +1.97      268  |   +1.95  259 |   +0.02 1501 |  +18.46  415 |  BYU
 518  Naomy Zonzon-Huyghe       =  +1.96      163  |   +0.20 1304 |   +1.76  196 |  +10.55  722 |  UC Santa Barbara
 519  Lilly Williams            =  +1.96       88  |   +1.25  534 |   +0.70  799 |  +32.02  136 |  Michigan St.
 520  Macie Mays                =  +1.95      202  |   +0.85  768 |   +1.11  500 |  +11.03  698 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Aga Makurat               =  +1.95      255  |   +1.02  644 |   +0.93  619 |  +18.25  420 |  Florida St.
 522  Stefanie Ingram           =  +1.95      276  |   +1.12  599 |   +0.83  686 |   +8.88  801 |  South Fla.
 523  Kennedy Simpson           =  +1.95      122  |   +1.25  542 |   +0.70  802 |  +29.88  162 |  Tulane
 524  Latazia Williamson        =  +1.95      177  |   +1.28  520 |   +0.67  828 |  +11.07  695 |  South Dakota
 525  Kyiah Prestridge          =  +1.94      190  |   +1.70  345 |   +0.25 1259 |  +17.60  438 |  Arkansas
 526  Alicia Newell             =  +1.94      216  |   +0.87  758 |   +1.07  519 |   +5.37 1024 |  George Washington
 527  Addy Brown                =  +1.94      179  |   +0.97  683 |   +0.97  591 |  +19.71  378 |  UCLA
 528  Aubrey Beckham            =  +1.93      216  |   +0.27 1223 |   +1.66  232 |  +18.49  413 |  Georgia
 529  EJ Bender                 =  +1.93      111  |   +1.77  325 |   +0.16 1355 |   +6.93  922 |  Villanova
 530  Alana Reddy               =  +1.93      116  |   +0.21 1286 |   +1.72  214 |  +11.87  655 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Tutu Clayton              =  +1.93      263  |   +0.95  708 |   +0.98  587 |  +10.43  726 |  UIC
 532  Victoria Flores           =  +1.92       77  |   +0.43 1091 |   +1.49  289 |  +22.07  320 |  Rice
 533  Karina Bystry             =  +1.92      175  |   +0.79  811 |   +1.13  483 |  +24.72  263 |  Butler
 534  Taliyah Logwood           =  +1.92      131  |   +1.59  387 |   +0.33 1172 |  +14.29  546 |  Temple
 535  Riley Weiss               =  +1.92      282  |   +2.23  190 |   -0.31 1872 |   +1.89 1247 |  Columbia
 536  Martina Borrellas         =  +1.91      177  |   +1.61  374 |   +0.30 1199 |  +12.15  636 |  Rhode Island
 537  Orlagh Gormley            =  +1.91      266  |   +1.91  276 |   -0.00 1526 |   +2.81 1193 |  Providence
 538  Camryn Runner             =  +1.91      238  |   +1.22  555 |   +0.69  809 |  +14.34  544 |  Colorado St.
 539  Blanca Thomas             =  +1.91      126  |   +1.13  589 |   +0.77  739 |  +17.04  452 |  North Carolina
 540  Ella Weaver               =  +1.90      248  |   +0.64  905 |   +1.26  406 |   +4.55 1074 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Cristina Parrella         =  +1.89      116  |   +0.10 1403 |   +1.79  187 |  +11.52  673 |  Princeton
 542  Ellie Brueggemann         =  +1.88      126  |   +1.82  305 |   +0.07 1441 |  +24.21  273 |  Oklahoma St.
 543  Ainaya Williams           =  +1.88      157  |   +0.90  736 |   +0.98  584 |  +11.46  674 |  Memphis
 544  MacKenzie Givens          =  +1.88      175  |   +1.54  405 |   +0.34 1158 |   +8.89  798 |  Marquette
 545  Crystal Henderson         =  +1.87      264  |   +1.08  621 |   +0.79  723 |  +19.58  382 |  Texas St.
 546  Raina Tomasicka           =  +1.87      175  |   +0.10 1405 |   +1.76  191 |   +9.28  778 |  New Mexico St.
 547  Caitlin Kramer            =  +1.86      232  |   +0.88  752 |   +0.98  578 |  +14.86  527 |  Colorado St.
 548  Jacy Weisbrod             =  +1.86       81  |   +0.48 1046 |   +1.38  336 |  +33.60  115 |  Butler
 549  Leyre Urdiain             =  +1.86       87  |   +0.97  687 |   +0.89  636 |  +25.83  237 |  Georgia Tech
 550  Lizzy Spaight             =  +1.86       97  |   +0.74  836 |   +1.12  492 |  +29.93  161 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Kalysta Martin            =  +1.85      108  |   +0.84  771 |   +1.01  558 |  +17.84  430 |  North Texas
 552  Tiara Thompson            =  +1.85       95  |   +0.13 1388 |   +1.72  211 |  +21.31  338 |  UNCW
 553  Vivian Iwuchukwu          =  +1.85      212  |   +1.69  348 |   +0.16 1354 |   +9.72  758 |  Florida
 554  Sophie Burrows            =  +1.85      146  |   +2.02  230 |   -0.18 1724 |  +15.86  496 |  North Carolina
 555  Marya Boiko               =  +1.85       79  |   +0.69  864 |   +1.16  462 |  +32.48  125 |  Maryland
 556  Brianna Mead              =  +1.85      141  |   +0.98  680 |   +0.87  656 |   +7.70  878 |  North Florida
 557  Alonya Waldon             =  +1.84      112  |   +2.43  158 |   -0.59 2158 |   +9.99  741 |  North Florida
 558  Rachel Wirts              =  +1.84       76  |   +0.44 1084 |   +1.40  329 |  +13.33  575 |  Villanova
 559  Olivia Jones              =  +1.84      231  |   +1.38  472 |   +0.45 1035 |  +26.86  210 |  Vanderbilt
 560  Jaliya Davis              =  +1.83      231  |   +1.60  381 |   +0.24 1276 |   +8.89  799 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Riley Makalusky           =  +1.83      117  |   +1.70  343 |   +0.13 1388 |  +21.81  327 |  Tennessee
 562  Tzoana Tampakou           =  +1.83      162  |   +0.55  966 |   +1.28  391 |  +11.98  648 |  Kansas St.
 563  Kimora Fields             =  +1.83      124  |   +1.32  502 |   +0.50  986 |  +26.11  228 |  Clemson
 564  Brooke Zartman            =  +1.83      119  |   -0.38 1808 |   +2.21   93 |  +22.77  307 |  Miami (OH)
 565  GiGi Battle               =  +1.82      111  |   +1.33  491 |   +0.49 1003 |  +26.30  224 |  Indiana
 566  Shorna Preston            =  +1.82       86  |   -0.65 2084 |   +2.47   54 |  +11.65  668 |  FIU
 567  Amy Terrian               =  +1.82      168  |   +0.41 1106 |   +1.41  326 |  +21.28  339 |  Michigan St.
 568  Hila Karsh                =  +1.82      125  |   +1.98  248 |   -0.16 1713 |  +13.16  591 |  Xavier
 569  Edie Clarke               =  +1.81      188  |   -0.32 1769 |   +2.14  100 |  +20.47  358 |  Clemson
 570  Jianna Morris             =  +1.81      264  |   +1.74  330 |   +0.07 1432 |  +14.22  551 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Zoe Brooks                =  +1.81      116  |   +1.24  548 |   +0.57  920 |  +16.24  480 |  NC State
 572  Emerald Parker            =  +1.81      188  |   +0.65  895 |   +1.16  465 |  +19.50  383 |  Texas A&M
 573  Jordan Hunter             =  +1.80      208  |   +1.32  503 |   +0.47 1021 |   +9.18  787 |  Memphis
 574  Maya Foz                  =  +1.79      194  |   +0.84  772 |   +0.95  607 |   +6.66  942 |  Grand Canyon
 575  Riley Grohman             =  +1.79      155  |   +1.13  593 |   +0.66  835 |  +13.13  593 |  Abilene Christian
 576  Olivia Downs              =  +1.78      189  |   +1.00  660 |   +0.78  732 |   +9.50  770 |  South Dakota
 577  Tyreona Sibley            =  +1.78      165  |   +1.24  547 |   +0.54  945 |  +18.83  398 |  Georgia
 578  Dasha Biriuk              =  +1.78       79  |   +0.95  706 |   +0.83  689 |  +18.75  401 |  Grand Canyon
 579  Ella Riggs                =  +1.78      120  |   +0.97  685 |   +0.81  705 |   -1.98 1566 |  Oakland
 580  Bralyah Miller            =  +1.78       72  |   +1.25  543 |   +0.53  963 |  +20.85  349 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Zyanna Walker             =  +1.75      201  |   +0.51 1011 |   +1.25  418 |  +14.36  543 |  Colorado
 582  Abbey Schreacke           =  +1.75      131  |   +1.50  420 |   +0.25 1251 |  +17.76  432 |  Missouri
 583  Tayla Thomas              =  +1.75      151  |   +1.56  396 |   +0.19 1323 |  +20.61  356 |  Minnesota
 584  LA Sneed                  =  +1.75      181  |   +2.20  196 |   -0.45 2022 |  +22.95  300 |  Oklahoma St.
 585  Eris Lester               =  +1.75       74  |   +1.14  585 |   +0.60  887 |  +24.22  272 |  Virginia
 586  Kate Novik                =  +1.75      207  |   +0.36 1141 |   +1.39  333 |   +9.82  753 |  South Fla.
 587  Lily Zeinstra             =  +1.74      280  |   +1.40  462 |   +0.34 1160 |   -0.39 1432 |  FGCU
 588  Kendall Puryear           =  +1.74      258  |   +0.63  908 |   +1.11  499 |   +8.74  809 |  South Fla.
 589  Caya Smith                =  +1.74      186  |   +1.74  332 |   +0.00 1518 |  +30.28  154 |  Oklahoma
 590  Deborah Davenport         =  +1.73      104  |   +0.07 1431 |   +1.66  234 |  +25.87  234 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Katie Diao                =  +1.73       70  |   +0.93  716 |   +0.80  718 |  +19.25  391 |  Yale
 592  Jaida Civil               =  +1.73      179  |   +0.34 1152 |   +1.39  334 |  +19.05  395 |  Ole Miss
 593  Prasayus Notoa            =  +1.73      204  |   +1.52  412 |   +0.21 1303 |  +19.79  375 |  BYU
 594  Rayna Williams            =  +1.72       99  |   +0.07 1430 |   +1.65  238 |   -3.70 1689 |  A&M-Corpus Christi
 595  Zoe Best                  =  +1.72      214  |   +0.53  979 |   +1.18  450 |   +1.53 1272 |  Charlotte
 596  Yasmeen Schmidt           =  +1.72      110  |   +1.29  518 |   +0.43 1058 |  +10.01  739 |  Grand Canyon
 597  Ja'Kahla Craft            =  +1.72      259  |   +0.25 1243 |   +1.46  303 |   +4.39 1082 |  Seton Hall
 598  Brooke Bender             =  +1.72       81  |   +0.47 1061 |   +1.25  414 |  +14.47  539 |  Villanova
 599  Kylee Fox                 =  +1.71      214  |   +2.30  181 |   -0.59 2156 |   +8.22  844 |  Santa Clara
 600  Alexa Kinas               =  +1.71      246  |   +0.27 1227 |   +1.45  312 |  +16.23  482 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Vanessa Harris            =  +1.71      238  |   +0.84  774 |   +0.88  647 |   +9.75  756 |  Florida
 602  Vivien Nejašmić           =  +1.71      146  |   +0.07 1429 |   +1.64  245 |   +3.62 1136 |  La Salle
 603  Emma Risch                =  +1.71      180  |   +1.11  605 |   +0.60  889 |  +18.54  410 |  Florida St.
 604  Savannah Catalon          =  +1.71      281  |   +0.20 1300 |   +1.51  285 |   +2.61 1203 |  Seton Hall
 605  Charnelle Hoof            =  +1.71      174  |   +0.08 1426 |   +1.63  250 |   -0.42 1436 |  Nicholls
 606  Kynnedi Davis             =  +1.71      184  |   +1.04  635 |   +0.67  826 |   +9.27  779 |  Southern Ill.
 607  Zawadi Ogot               =  +1.69      126  |   +0.39 1125 |   +1.30  377 |  +12.30  631 |  Fresno St.
 608  Divine Dibula             =  +1.69      198  |   +1.33  493 |   +0.35 1146 |  +11.30  686 |  Monmouth
 609  Erica Finney              =  +1.69      126  |   +1.68  350 |   +0.00 1523 |  +15.92  495 |  LMU (CA)
 610  Molly Lavin               =  +1.68      174  |   +1.32  501 |   +0.36 1141 |   +4.78 1056 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Sarah Rambus              =  +1.68      205  |   +1.15  579 |   +0.53  970 |  +16.24  481 |  Syracuse
 612  Taylor Young              =  +1.68      254  |   +1.69  346 |   -0.01 1543 |   +5.54 1013 |  Oregon St.
 613  Emma Schoen               =  +1.68      109  |   +1.59  385 |   +0.09 1425 |  +18.71  403 |  Richmond
 614  Dionna Gray               =  +1.68      128  |   -0.56 2001 |   +2.23   90 |   +7.76  872 |  Arizona
 615  Sammie Wagner             =  +1.68      220  |   +1.79  318 |   -0.11 1656 |   +7.26  903 |  San Diego
 616  Grace Oliver              =  +1.67      190  |   +1.26  530 |   +0.42 1065 |   +9.06  793 |  Boston College
 617  Syvannah Dawson           =  +1.67      120  |   +0.84  773 |   +0.83  692 |  +16.65  460 |  St. John's (NY)
 618  Kathy Kersaint            =  +1.67      200  |   +0.59  934 |   +1.07  516 |  +11.04  697 |  Monmouth
 619  Emma Broliron             =  +1.66      103  |   +0.30 1189 |   +1.36  349 |  +23.84  279 |  Michigan St.
 620  Maya Braxton-Young        =  +1.66      205  |   +0.99  675 |   +0.67  827 |   +9.92  745 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Hayleigh Breland          =  +1.65      224  |   +1.46  439 |   +0.20 1311 |  +12.05  642 |  Southern Miss.
 622  Shelby Bowman             =  +1.65      105  |   +1.20  565 |   +0.45 1038 |   +9.22  784 |  Western Ill.
 623  Kanija Daniel             =  +1.64      181  |   +0.93  717 |   +0.71  793 |  +22.12  316 |  Tulane
 624  Jada Gay                  =  +1.64      134  |   +0.31 1181 |   +1.34  363 |  +14.82  529 |  Southern Miss.
 625  Bonnie Deas               =  +1.64      162  |   -0.11 1572 |   +1.75  199 |  +20.08  369 |  UCLA
 626  Adora Nwude               =  +1.64      142  |   +0.49 1029 |   +1.15  469 |  +16.15  484 |  Wake Forest
 627  Bryn Martin               =  +1.64      130  |   +1.16  575 |   +0.48 1015 |  +22.81  304 |  Ohio St.
 628  Grace Ndubueze            =  +1.64       78  |   +0.09 1417 |   +1.55  265 |  +26.31  223 |  Mississippi St.
 629  Maggie Hutka              =  +1.64      165  |   +1.03  640 |   +0.61  881 |   +5.33 1027 |  Idaho St.
 630  Kyla Abraham              =  +1.63       92  |   +0.46 1070 |   +1.17  456 |  +32.42  126 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Somto Okafor              =  +1.63       72  |   +0.86  764 |   +0.77  741 |  +29.57  171 |  UCLA
 632  Jasmine Bascoe            =  +1.63      289  |   +1.91  274 |   -0.28 1835 |   +0.84 1345 |  Villanova
 633  Alaina Williams           =  +1.62      141  |   +1.01  654 |   +0.62  875 |  +15.68  499 |  UMBC
 634  Sharni Reisinger          =  +1.62      136  |   +0.28 1213 |   +1.35  356 |  +15.37  510 |  Davidson
 635  Allie Turner              =  +1.62      297  |   +0.52  994 |   +1.09  506 |   +4.80 1053 |  Gonzaga
 636  Marissa Gingrich          =  +1.61      114  |   +0.07 1432 |   +1.54  269 |  +15.58  504 |  NJIT
 637  Eva Ruse                  =  +1.61      234  |   +1.95  262 |   -0.34 1904 |   +6.68  941 |  San Diego
 638  Eve Alexander             =  +1.60      134  |   +0.75  824 |   +0.85  677 |   +5.66 1002 |  FGCU
 639  Theresa Hagans            =  +1.60      299  |   +0.50 1021 |   +1.10  503 |  +11.82  657 |  SMU
 640  Carmen Morales Romero     =  +1.60      119  |   +1.36  479 |   +0.24 1272 |  +15.20  520 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Olivia Anderson           =  +1.60      103  |   +0.32 1165 |   +1.27  396 |  +12.98  600 |  UC Santa Barbara
 642  Asha Sra                  =  +1.60      126  |   -0.29 1739 |   +1.89  158 |  +23.53  287 |  Tulane
 643  Teigh Yeast               =  +1.60      260  |   +0.53  988 |   +1.07  518 |   +6.13  979 |  Robert Morris
 644  Martina Boba              =  +1.60      169  |   +0.46 1064 |   +1.14  478 |  +10.87  703 |  Bryant
 645  Natalie Wetzel            =  +1.60      140  |   +1.23  549 |   +0.36 1137 |  +24.59  265 |  Miami (FL)
 646  Allison Kaminski          =  +1.59       74  |   +1.12  597 |   +0.47 1025 |   -5.94 1849 |  FDU
 647  Joy Egbuna                =  +1.59       88  |   +0.87  762 |   +0.73  780 |  +25.74  239 |  Florida St.
 648  Mariah Clayton            =  +1.58      185  |   +1.20  567 |   +0.39 1102 |  +13.37  574 |  Southern Miss.
 649  Elena Alvarez Castellanos =  +1.58      182  |   +0.36 1135 |   +1.22  434 |   +8.41  827 |  Davidson
 650  Danielle Osho             =  +1.58      209  |   +0.22 1271 |   +1.36  347 |  +11.27  689 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Chloe Spreen              =  +1.58      104  |   +0.71  857 |   +0.87  655 |  +17.17  448 |  Illinois St.
 652  Kinley Asp                =  +1.58      239  |   +1.31  509 |   +0.27 1235 |   +5.20 1035 |  Marquette
 653  Trystan James             =  +1.57      169  |   +1.19  568 |   +0.39 1103 |   +2.47 1211 |  UNLV
 654  Lauren Whittaker          =  +1.57      245  |   +1.11  603 |   +0.46 1028 |   +5.63 1006 |  Gonzaga
 655  Paris Gilmore             =  +1.57       77  |   +0.91  728 |   +0.66  838 |  +13.01  596 |  Marshall
 656  Gabriella Kelley          =  +1.57      100  |   +0.90  741 |   +0.67  832 |  +14.43  540 |  Penn
 657  Kyra Anderson             =  +1.56      145  |   +0.98  679 |   +0.58  910 |  +22.41  311 |  Texas St.
 658  Kayla King                =  +1.56      158  |   +0.38 1131 |   +1.19  449 |  +16.96  453 |  Houston
 659  Ivana Krajina             =  +1.56      105  |   +0.17 1341 |   +1.40  331 |  +21.15  345 |  LMU (CA)
 660  Reyleigh Hess             =  +1.56      151  |   +0.92  721 |   +0.64  850 |  +13.95  559 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Ashanti Fox               =  +1.56      219  |   +0.93  718 |   +0.63  860 |   +3.96 1110 |  Elon
 662  Lucile Jerome             =  +1.56      259  |   +2.26  187 |   -0.71 2252 |   +7.11  913 |  Xavier
 663  Isi Etute                 =  +1.55      143  |   +1.03  636 |   +0.52  976 |  +29.32  172 |  Texas
 664  Aniya Hooker              =  +1.55      229  |   +2.02  231 |   -0.47 2040 |   +7.71  877 |  Santa Clara
 665  Ande'a Cherisier          =  +1.55       71  |   +0.99  671 |   +0.56  935 |  +34.60   97 |  Pittsburgh
 666  Emily Robinson            =  +1.55      298  |   +1.27  525 |   +0.28 1227 |  +13.61  570 |  Arkansas
 667  Edessa Noyan              =  +1.55       76  |   +1.55  400 |   -0.00 1529 |  +35.09   94 |  Nebraska
 668  Clare Coyle               =  +1.55      215  |   +0.57  947 |   +0.98  585 |   +6.83  931 |  Furman
 669  Addison Harris            =  +1.55      113  |   -0.37 1800 |   +1.92  149 |   -0.74 1464 |  Montana St.
 670  Kejia Ran                 =  +1.54      139  |   +0.35 1147 |   +1.20  444 |  +13.09  594 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Malia Ruud                =  +1.54      138  |   +0.16 1349 |   +1.38  337 |   +0.07 1398 |  Washington St.
 672  Queen Ikhiuwu             =  +1.54      127  |   +0.09 1410 |   +1.45  313 |  +14.56  536 |  Rhode Island
 673  Sa'Mya Wyatt              =  +1.54      189  |   +0.83  780 |   +0.71  794 |  +14.82  528 |  St. John's (NY)
 674  Aima Ofunrein             =  +1.54      175  |   +1.57  394 |   -0.04 1571 |   +3.89 1119 |  Brown
 675  Erica Gribble             =  +1.54       77  |   +1.53  407 |   +0.00 1516 |  +24.44  271 |  Virginia
 676  Madison O'Connor          =  +1.53       79  |   +0.42 1097 |   +1.10  502 |   +1.10 1321 |  Montana St.
 677  Lily Carmody              =  +1.53      288  |   +0.98  678 |   +0.54  948 |   +4.98 1048 |  Northwestern
 678  Jaeden Pratt              =  +1.52      180  |   +0.90  738 |   +0.62  873 |  +15.31  512 |  Illinois St.
 679  Lala Woods                =  +1.52      170  |   +0.92  722 |   +0.60  888 |   +7.02  918 |  Maine
 680  Mya Moore                 =  +1.52      231  |   +1.11  606 |   +0.41 1078 |   +3.03 1175 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Ja'Quoia Jones-Brown      =  +1.52      138  |   +0.44 1087 |   +1.08  511 |  +11.95  650 |  James Madison
 682  Aleah Snead               =  +1.52      160  |   +1.00  659 |   +0.51  979 |   +1.15 1312 |  Saint Joseph's
 683  Chloe Sotell              =  +1.51       73  |   +1.46  437 |   +0.05 1465 |  +31.89  138 |  Maryland
 684  Kyla Bryant               =  +1.51      186  |   +0.77  817 |   +0.74  772 |   +3.62 1138 |  Ga. Southern
 685  Dora Toman                =  +1.51      188  |   +0.67  883 |   +0.84  681 |  +15.71  498 |  Tulsa
 686  Kira Reynolds             =  +1.51      113  |   +0.16 1354 |   +1.35  352 |  +17.33  446 |  Colorado
 687  Brittani Wells            =  +1.51      254  |   +1.33  492 |   +0.17 1343 |  +12.13  638 |  Louisiana Tech
 688  Ashley Singhateh          =  +1.50      243  |   +1.83  298 |   -0.33 1894 |   +6.41  956 |  Indiana St.
 689  Zachara Perkins           =  +1.49      294  |   +1.67  352 |   -0.18 1733 |  +16.75  459 |  Rutgers
 690  Hannah Wickstrom          =  +1.49      288  |   +1.72  335 |   -0.23 1778 |   +9.16  788 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Allison Heathcock         =  +1.49      226  |   +0.26 1234 |   +1.23  431 |   +2.56 1205 |  Creighton
 692  Reychel Douglas           =  +1.49      119  |   +0.43 1088 |   +1.05  529 |  +19.42  384 |  Rice
 693  Thalia Shepard            =  +1.49      213  |   -0.39 1812 |   +1.87  165 |   -1.82 1554 |  Towson
 694  Adaline Sheplee           =  +1.49      218  |   +1.07  624 |   +0.41 1072 |  +13.28  579 |  Wisconsin
 695  Heidur Karlsdottir        =  +1.49      131  |   +1.12  595 |   +0.36 1136 |  +17.11  450 |  Colorado St.
 696  Teagan Mallegni           =  +1.48      222  |   +0.66  889 |   +0.82  696 |  +13.91  560 |  Wisconsin
 697  Kaniya Boyd               =  +1.48      221  |   +0.44 1083 |   +1.04  539 |  +15.42  508 |  Texas A&M
 698  Maddy Skorupski           =  +1.47      247  |   +1.86  289 |   -0.39 1956 |   +2.26 1226 |  Green Bay
 699  Ines Garcia Monje         =  +1.47      130  |   +0.34 1154 |   +1.13  479 |   +9.75  757 |  Davidson
 700  Alexia Bujold             =  +1.47      240  |   +0.19 1310 |   +1.27  395 |   +5.56 1012 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Daejah Richmond           =  +1.46      200  |   +0.41 1109 |   +1.06  528 |  +10.51  723 |  Memphis
 702  Asani Ceaser              =  +1.46      127  |   +1.21  561 |   +0.26 1248 |   +9.12  791 |  Harvard
 703  Jenessa Cotton            =  +1.45      101  |   +0.21 1285 |   +1.24  421 |  +15.34  511 |  Sacramento St.
 704  McKenna Murphy            =  +1.45      230  |   +1.53  409 |   -0.08 1625 |  +12.87  605 |  Colorado St.
 705  Paloma Garcia Rosado      =  +1.45      151  |   +0.29 1204 |   +1.15  466 |   +2.88 1186 |  Hofstra
 706  Monet Dance               =  +1.44      158  |   +0.21 1296 |   +1.24  425 |   +6.91  924 |  William & Mary
 707  Gina Davorija             =  +1.44      233  |   +3.02   83 |   -1.58 2780 |  +14.37  541 |  DePaul
 708  Jalayah Ingram            =  +1.44      138  |   +1.58  389 |   -0.14 1688 |  +15.09  522 |  Texas Tech
 709  Olivia Johnston           =  +1.44      138  |   +0.57  952 |   +0.88  649 |   +7.73  875 |  Lehigh
 710  Emilie Bessell            =  +1.43      177  |   +1.02  641 |   +0.41 1082 |   +9.78  754 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Kayla Cooper              =  +1.43      251  |   +1.00  666 |   +0.43 1057 |   +8.03  852 |  Southern Ill.
 712  Spela Brecelj             =  +1.43      186  |   +1.38  473 |   +0.05 1470 |  +12.49  621 |  California Baptist
 713  Kaylah Turner             =  +1.43      201  |   +2.35  172 |   -0.92 2437 |   +8.35  835 |  Temple
 714  Jalynn Bristow            =  +1.43      281  |   -0.30 1746 |   +1.73  209 |   +9.42  773 |  Texas Tech
 715  Breanna Williams          =  +1.43      131  |   +1.66  361 |   -0.23 1776 |   +7.57  886 |  Arizona
 716  McKenzie Mathurin         =  +1.43      265  |   +1.87  285 |   -0.45 2021 |  +12.54  619 |  Missouri
 717  Kailyn Gilbert            =  +1.42      287  |   +0.35 1143 |   +1.07  517 |  +15.06  523 |  Texas A&M
 718  Ava Schmidt               =  +1.42      109  |   +0.73  840 |   +0.69  810 |  +16.48  466 |  Santa Clara
 719  Alicia Courthiau          =  +1.42      223  |   +1.34  490 |   +0.08 1427 |  +13.22  585 |  Wisconsin
 720  Kamie Ellis               =  +1.41      112  |   +1.40  464 |   +0.01 1506 |   +7.43  895 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kortney Doman             =  +1.41      188  |   +0.44 1086 |   +0.97  588 |   +3.79 1126 |  Southern Utah
 722  TaTianna Stovall          =  +1.41      161  |   +1.15  583 |   +0.26 1243 |   +7.95  862 |  Chattanooga
 723  Samirah Mamoudou          =  +1.41      140  |   +1.60  378 |   -0.20 1746 |   +0.28 1387 |  Jacksonville
 724  Shakira Gresham           =  +1.41      134  |   +0.16 1348 |   +1.24  419 |   +0.39 1375 |  Longwood
 725  Meri Kanerva              =  +1.41      282  |   +0.50 1018 |   +0.91  632 |   +6.81  933 |  Xavier
 726  Ava Andrews               =  +1.40      193  |   +1.37  476 |   +0.03 1489 |   +1.85 1249 |  Delaware
 727  Jasmyn Cooper-Derba       =  +1.40      300  |   +1.77  321 |   -0.37 1935 |   +4.13 1095 |  Northwestern
 728  Kate Amelotte             =  +1.40      120  |   -0.29 1736 |   +1.69  222 |   +5.76  995 |  Creighton
 729  Holland Harris            =  +1.40      117  |   +0.21 1290 |   +1.19  446 |  +21.76  328 |  Clemson
 730  Yu Han Lin                =  +1.40      213  |   +0.81  793 |   +0.59  899 |   +3.99 1104 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Maggie Mendelson          =  +1.40      146  |   -0.84 2274 |   +2.24   86 |   +5.34 1026 |  Pepperdine
 732  Marta Moscarella          =  +1.40      125  |   +1.31  510 |   +0.09 1421 |  +12.71  611 |  Xavier
 733  Nylah Wilson              =  +1.40      124  |   +0.62  917 |   +0.78  733 |  +14.19  553 |  West Virginia
 734  McKinley Willardson       =  +1.39      138  |   -0.05 1525 |   +1.44  316 |  +12.87  606 |  California Baptist
 735  Ashna Tambe               =  +1.39       72  |   +0.63  911 |   +0.76  754 |  +15.28  517 |  Penn
 736  Aniah Smith               =  +1.38      121  |   +1.83  299 |   -0.44 2016 |   +0.95 1335 |  Jacksonville
 737  Brecken Snotherly         =  +1.38      290  |   +0.99  669 |   +0.39 1105 |   +9.23  781 |  High Point
 738  London Weaver             =  +1.38      134  |   -0.06 1535 |   +1.44  315 |  +10.73  710 |  Chattanooga
 739  Gabby Grantham-Medley     =  +1.38      177  |   +1.25  537 |   +0.13 1392 |   +8.08  848 |  Duquesne
 740  Ava Miles                 =  +1.38       89  |   +1.39  468 |   -0.01 1539 |  +32.31  130 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Nile Muguira Orbe         =  +1.38       88  |   +0.62  918 |   +0.76  751 |  +11.01  699 |  Western Mich.
 742  Jillian Huerter           =  +1.38      192  |   +1.10  609 |   +0.27 1229 |   +4.18 1093 |  Fairfield
 743  Maia Jones                =  +1.37      223  |   +2.77  106 |   -1.39 2713 |   +6.95  921 |  Santa Clara
 744  Kaety L'Amoreaux          =  +1.37      273  |   +1.40  463 |   -0.03 1565 |   +3.55 1146 |  Fairfield
 745  Blair Baugus              =  +1.37      277  |   -0.35 1782 |   +1.72  213 |   +2.75 1197 |  Middle Tenn.
 746  Sydney Bass               =  +1.37      142  |   +0.73  842 |   +0.64  847 |   +9.40  775 |  Loyola Maryland
 747  Eva Agba                  =  +1.37      209  |   +1.04  633 |   +0.33 1167 |   +6.84  930 |  New Mexico St.
 748  Rachael Okokoh            =  +1.37      118  |   -0.65 2083 |   +2.02  127 |  +20.35  362 |  Ole Miss
 749  Dee Alexander             =  +1.37      146  |   +1.28  519 |   +0.08 1426 |   +5.73  996 |  Cincinnati
 750  Ayanna Franks             =  +1.36      222  |   +0.97  688 |   +0.40 1093 |   -0.54 1445 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Knisha Godfrey            =  +1.36      124  |   +0.60  932 |   +0.77  746 |  +21.34  337 |  Ole Miss
 752  Naylee Cortes             =  +1.36       93  |   +0.83  778 |   +0.53  962 |  +17.63  435 |  UNCW
 753  Isabella Wesley           =  +1.36      207  |   +0.95  701 |   +0.40 1085 |   +1.83 1251 |  Brown
 754  Harmonie Ware             =  +1.36      133  |   +0.64  907 |   +0.72  788 |  +16.85  456 |  Georgia
 755  Elina Aarnisalo           =  +1.36      151  |   +1.42  450 |   -0.07 1608 |  +15.53  506 |  UCLA
 756  Michaela Fairwell         =  +1.35       84  |   +1.40  465 |   -0.05 1579 |  +14.25  548 |  UC San Diego
 757  Natalie Picton            =  +1.35      211  |   -0.10 1566 |   +1.45  311 |  +10.00  740 |  Sacramento St.
 758  Lilly Taulelei            =  +1.34      122  |   +0.68  870 |   +0.66  836 |  +17.70  433 |  Rice
 759  Keira Scott               =  +1.34      172  |   +0.22 1272 |   +1.12  493 |  +15.92  494 |  Syracuse
 760  Cyriah Griffin            =  +1.34      175  |   +0.26 1229 |   +1.07  515 |  +10.66  716 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Tyi Skinner               =  +1.33      188  |   +1.18  570 |   +0.16 1366 |  +14.49  538 |  Syracuse
 762  Grace McDonough           =  +1.33      185  |   +0.77  815 |   +0.56  934 |   +8.24  842 |  James Madison
 763  Hannah Linthacum          =  +1.33      163  |   +0.96  695 |   +0.37 1131 |  +10.67  715 |  Missouri St.
 764  Vanessa McManus           =  +1.33      189  |   +1.00  665 |   +0.32 1174 |  +10.72  711 |  Monmouth
 765  Saroiya Ajomale           =  +1.32      210  |   +1.08  620 |   +0.24 1268 |   +8.40  831 |  Indiana St.
 766  Tanyuel Welch             =  +1.32      201  |   +1.68  351 |   -0.36 1917 |  +12.35  629 |  Missouri
 767  Ana Pinheiro              =  +1.32      141  |   +0.90  739 |   +0.42 1067 |  +11.32  683 |  Idaho
 768  Ella Bobe                 =  +1.32      130  |   +0.92  723 |   +0.40 1090 |   -4.59 1764 |  Southern Ind.
 769  Jamison Philip            =  +1.31       94  |   +0.13 1381 |   +1.18  454 |   +0.34 1380 |  Montana St.
 770  Anna Liepina              =  +1.31      112  |   +1.10  613 |   +0.21 1298 |  +23.95  275 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Zara Russell              =  +1.31      130  |   +1.14  584 |   +0.17 1352 |  +18.28  419 |  California
 772  Destiny Agubata           =  +1.31      244  |   +1.33  497 |   -0.02 1560 |   +4.10 1097 |  Georgetown
 773  Krista Lukasevica         =  +1.31      132  |   +0.73  843 |   +0.58  916 |  +11.45  678 |  UTEP
 774  Addison Deal              =  +1.30      227  |   +2.06  226 |   -0.76 2298 |  +12.89  604 |  Wisconsin
 775  Kennedy Umeh              =  +1.30       70  |   +0.19 1309 |   +1.11  498 |   +7.96  859 |  Stanford
 776  Melicia Nelson            =  +1.30       95  |   +1.15  582 |   +0.15 1368 |   +8.40  829 |  Southern Utah
 777  Mekhia Chase              =  +1.29      176  |   +1.00  658 |   +0.29 1212 |   +8.63  818 |  Fresno St.
 778  Mallory Heyer             =  +1.29      265  |   +1.81  310 |   -0.52 2101 |  +12.52  620 |  Oregon
 779  Jovana Jevtovic           =  +1.29       92  |   +0.74  833 |   +0.55  941 |  +20.76  352 |  California
 780  Shelley Duchemin          =  +1.29      167  |   -0.22 1674 |   +1.51  282 |   +2.16 1230 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kaylah Thornton           =  +1.29      162  |   +0.43 1092 |   +0.86  666 |   -4.80 1778 |  Akron
 782  Jordan Ode                =  +1.28      247  |   +1.34  486 |   -0.06 1593 |   +4.67 1063 |  Georgia Tech
 783  Julia Dalan               =  +1.28      119  |   +0.53  986 |   +0.75  758 |   +9.41  774 |  Portland
 784  Milena Lund               =  +1.27       83  |   +0.90  745 |   +0.38 1114 |  +14.54  537 |  UMass Lowell
 785  Lauryn Swann              =  +1.27      132  |   -0.02 1497 |   +1.29  386 |  +23.79  281 |  Rutgers
 786  Kailyn Fields             =  +1.27      165  |   +1.25  539 |   +0.02 1505 |   +0.69 1353 |  Radford
 787  Halli Poock               =  +1.26      271  |   +2.25  189 |   -0.98 2483 |   +7.05  917 |  Murray St.
 788  Caterina Piatti           =  +1.26      223  |   +1.38  474 |   -0.12 1670 |  +10.99  700 |  Virginia
 789  Delaney White             =  +1.24      129  |   -0.08 1556 |   +1.33  367 |   +7.68  882 |  UC Irvine
 790  Ashlynn Brooke            =  +1.24      122  |   +0.22 1276 |   +1.02  546 |   +3.06 1172 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Maggie Warpus             =  +1.24      141  |   +0.03 1462 |   +1.21  437 |   +7.92  865 |  Oregon St.
 792  Raven Preston             =  +1.24      158  |   +0.95  703 |   +0.29 1213 |   +7.30  899 |  App State
 793  Chelby Jordan             =  +1.24      264  |   +1.82  307 |   -0.58 2152 |   -7.58 1955 |  Belmont
 794  Brooke Suttle             =  +1.24      243  |   +0.83  781 |   +0.41 1074 |   +7.25  905 |  Penn
 795  Jailynn Brill             =  +1.23      182  |   +0.28 1209 |   +0.95  603 |   +0.44 1370 |  East Texas A&M
 796  Rylee Little              =  +1.23      144  |   +0.92  724 |   +0.32 1183 |  +15.80  497 |  Utah
 797  Mady Cartwright           =  +1.23      199  |   +0.47 1056 |   +0.76  752 |  +15.59  502 |  Tulsa
 798  Kassidy Thompson          =  +1.23      166  |   +0.10 1401 |   +1.13  489 |   +9.57  765 |  New Hampshire
 799  Baylee Lowder             =  +1.23      143  |   +0.88  753 |   +0.35 1153 |   +1.36 1292 |  Coastal Carolina
 800  Evelyn Shane              =  +1.23      148  |   +1.09  619 |   +0.14 1380 |   +7.98  858 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Dani Ceseretti            =  +1.23      212  |   +1.80  313 |   -0.58 2148 |   +1.14 1315 |  Villanova
 802  Hodaya Kabada             =  +1.22       86  |   +0.61  923 |   +0.61  877 |   +1.44 1282 |  CSUN
 803  Alyssa Jackson            =  +1.22      141  |   +0.83  777 |   +0.39 1101 |   +8.85  802 |  San Diego St.
 804  Haven Ford                =  +1.22      236  |   +2.02  234 |   -0.80 2342 |   +7.11  914 |  Murray St.
 805  Tierney Madigan           =  +1.22      220  |   +1.45  440 |   -0.24 1793 |   +0.34 1381 |  Milwaukee
 806  Kobe Johnson              =  +1.21       89  |   +1.11  601 |   +0.10 1416 |  +11.29  688 |  UTEP
 807  Noa Morro                 =  +1.21      121  |   +0.03 1464 |   +1.18  453 |  +35.17   93 |  LSU
 808  Emilija Dakic             =  +1.21       93  |   +0.71  856 |   +0.50  995 |  +16.63  461 |  Iowa St.
 809  Anna Foley                =  +1.20      109  |   +0.54  968 |   +0.66  837 |   +4.87 1052 |  Villanova
 810  Tristen Taylor            =  +1.20      172  |   +0.52  996 |   +0.68  822 |  +10.04  737 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jadyn Atchison            =  +1.20      146  |   +1.17  573 |   +0.03 1494 |   +6.78  934 |  App State
 812  Maggie Cavanaugh          =  +1.19      261  |   +0.68  872 |   +0.51  983 |   +6.87  928 |  New Hampshire
 813  Ava Leroux                =  +1.19      177  |   +0.96  698 |   +0.23 1279 |   +5.67 1000 |  Robert Morris
 814  Kameryn Dorsey            =  +1.18      191  |   +0.25 1250 |   +0.93  617 |   +4.24 1088 |  Binghamton
 815  Praise Egharevba          =  +1.18      107  |   +0.60  929 |   +0.58  913 |   +8.54  821 |  UTSA
 816  Rebecca Osei-Owusu        =  +1.18      201  |   +1.48  426 |   -0.30 1857 |  -11.81 2204 |  FDU
 817  Winner Bartholomew        =  +1.17      154  |   +1.14  587 |   +0.03 1487 |   +6.74  938 |  Georgetown
 818  Dani Carnegie             =  +1.17      204  |   +0.93  714 |   +0.24 1269 |  +15.97  493 |  Iowa
 819  Jocelyn Schiller          =  +1.17      206  |   +0.65  903 |   +0.53  968 |   +1.47 1280 |  North Dakota St.
 820  Tahira Muhammad           =  +1.17       78  |   +0.69  861 |   +0.47 1022 |  +13.83  562 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Maria Konstantinidou      =  +1.17       73  |   +0.30 1198 |   +0.87  652 |  +11.88  654 |  San Diego St.
 822  Kayla Jones               =  +1.17      184  |   +0.15 1366 |   +1.02  548 |  +13.23  582 |  LMU (CA)
 823  Raevin Washington         =  +1.17      181  |   +0.30 1187 |   +0.86  664 |   +9.62  763 |  Duquesne
 824  Kayla Mount               =  +1.17      109  |   +0.33 1160 |   +0.84  682 |   +9.65  760 |  Western Caro.
 825  Kamari Sims               =  +1.16      154  |   +0.96  696 |   +0.20 1307 |   +5.67  999 |  George Washington
 826  Sara Mangan               =  +1.16      153  |   +1.13  588 |   +0.02 1498 |   +5.80  994 |  Portland
 827  Lucia France              =  +1.15      124  |   +0.62  913 |   +0.53  964 |   +6.76  936 |  ETSU
 828  Cassidy Geddes            =  +1.15      199  |   -0.66 2097 |   +1.81  180 |   +4.35 1087 |  William & Mary
 829  Caroline Dotsey           =  +1.15      201  |   +0.66  892 |   +0.49  999 |   -0.12 1414 |  Massachusetts
 830  Amiyah Reynolds           =  +1.15      128  |   +0.79  805 |   +0.36 1142 |   +2.42 1214 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Celeste Harper            =  +1.15      128  |   +0.30 1193 |   +0.85  675 |   +5.25 1033 |  Manhattan
 832  Darrionna Howard          =  +1.15      128  |   +0.65  901 |   +0.50  992 |   -8.62 2026 |  N.C. A&T
 833  Brooke Nichelson          =  +1.15       98  |   +0.19 1321 |   +0.96  594 |  +10.88  702 |  Eastern Ky.
 834  Taija Sta. Maria          =  +1.15      181  |   +0.13 1382 |   +1.01  555 |   +2.47 1210 |  Pepperdine
 835  Kylie Ray                 =  +1.14      268  |   +1.41  457 |   -0.27 1821 |   +4.63 1068 |  San Diego
 836  Khyala Ngodu              =  +1.14      183  |   -0.13 1585 |   +1.27  400 |  +10.03  738 |  West Virginia
 837  Hayven Smith              =  +1.14      136  |   +1.39  469 |   -0.25 1802 |   +2.08 1235 |  Western Ky.
 838  Jorey Buwalda             =  +1.14      131  |   +0.74  834 |   +0.40 1094 |   +3.69 1133 |  Green Bay
 839  Trinity Moore             =  +1.14      196  |   +0.19 1315 |   +0.95  608 |   +6.51  950 |  James Madison
 840  Kam Herring               =  +1.13       82  |   +0.69  862 |   +0.44 1046 |  +11.92  653 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Ellie McDermid            =  +1.13      256  |   -0.19 1641 |   +1.32  371 |   -1.77 1551 |  Bradley
 842  Katie Vasecka             =  +1.12      219  |   +1.78  320 |   -0.66 2212 |   +0.95 1334 |  South Dakota St.
 843  Kimora Hughes             =  +1.12      128  |   -1.35 2645 |   +2.47   57 |   -3.29 1657 |  Troy
 844  S'Mya Nichols             =  +1.12      229  |   +0.96  692 |   +0.16 1363 |   +5.32 1029 |  Kansas
 845  Adja Kane                 =  +1.12      240  |   +1.40  459 |   -0.29 1842 |  +12.92  602 |  SMU
 846  Josie Agnew               =  +1.11      188  |   -0.04 1520 |   +1.16  461 |   +9.90  748 |  California Baptist
 847  Sinai Douglas             =  +1.11      228  |   +1.35  481 |   -0.24 1801 |   -1.63 1535 |  FGCU
 848  Ariel Little              =  +1.11      145  |   -0.22 1669 |   +1.32  369 |  +11.39  680 |  Stony Brook
 849  Destiny Thomas            =  +1.11      170  |   +1.10  612 |   +0.01 1511 |   +8.73  810 |  Memphis
 850  Khadee Hession            =  +1.10      162  |   +1.06  628 |   +0.05 1472 |  +18.73  402 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Courtney Smith            =  +1.10      102  |   +0.66  890 |   +0.44 1039 |   -4.76 1773 |  Morehead St.
 852  Karina Gordon             =  +1.10      170  |   +0.89  750 |   +0.22 1297 |   +1.15 1314 |  FGCU
 853  Sophia Gregory            =  +1.10      126  |   -0.20 1654 |   +1.30  379 |   +0.22 1391 |  Liberty
 854  Skye Owen                 =  +1.10       82  |   +0.28 1211 |   +0.82  695 |  +12.45  627 |  Florida
 855  Inia Jones                =  +1.10      202  |   +1.53  408 |   -0.43 2002 |   +0.18 1394 |  Bradley
 856  Bergan Kinnebrew          =  +1.10      168  |   +0.43 1094 |   +0.67  823 |   +1.24 1304 |  UNLV
 857  Anne Bair                 =  +1.10      163  |   +1.35  484 |   -0.25 1805 |   +3.89 1117 |  George Washington
 858  Regan Williams            =  +1.10      143  |   +0.73  845 |   +0.37 1124 |   +8.16  847 |  Kansas
 859  Jess Ross                 =  +1.10      183  |   +0.68  874 |   +0.42 1068 |   -1.64 1537 |  Massachusetts
 860  Ava Sawi                  =  +1.09      133  |   +0.23 1269 |   +0.87  657 |  +10.10  735 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jenna Lawrence            =  +1.09       82  |   +0.90  744 |   +0.20 1312 |  +22.39  312 |  Clemson
 862  Júlia Garcia Roig         =  +1.09      219  |   +0.16 1342 |   +0.93  624 |   +1.40 1288 |  Drexel
 863  J'Adore Young             =  +1.09      224  |   +1.21  559 |   -0.12 1673 |   +1.68 1261 |  Providence
 864  Taliah Lee                =  +1.09      144  |   +1.03  637 |   +0.05 1459 |   -3.96 1711 |  Lipscomb
 865  Laura Williams            =  +1.08      123  |   +0.38 1129 |   +0.70  801 |  +20.11  367 |  Southern California
 866  Anna Shreeve              =  +1.08      121  |   -0.56 2005 |   +1.65  240 |   +2.35 1219 |  Utah Valley
 867  Aolani Woldai             =  +1.08      180  |   -0.41 1834 |   +1.49  291 |   +9.66  759 |  UTEP
 868  Sofia Alonso              =  +1.08      220  |   +2.09  219 |   -1.01 2507 |  +10.18  733 |  California Baptist
 869  Neleigh Gessert           =  +1.08      180  |   +0.68  873 |   +0.40 1087 |   +1.11 1320 |  Creighton
 870  Grace Kingery             =  +1.08      263  |   +0.33 1159 |   +0.75  759 |   -6.04 1857 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  La'Nya Foster             =  +1.08      215  |   +1.86  287 |   -0.79 2322 |   +8.77  806 |  Georgia Tech
 872  Amanda Muse               =  +1.07       83  |   +0.42 1098 |   +0.65  843 |  +20.70  353 |  UCLA
 873  Ella Ryan                 =  +1.07      109  |   +0.02 1470 |   +1.05  530 |  +24.15  274 |  Arizona St.
 874  Kierra Merchant           =  +1.07      150  |   +0.53  980 |   +0.53  960 |   +5.22 1034 |  UTSA
 875  Emmy Ersdala              =  +1.06       78  |   +0.26 1235 |   +0.81  710 |  +10.67  714 |  UC Davis
 876  Kristina Ouimette         =  +1.06      168  |   +1.17  572 |   -0.11 1652 |   +1.63 1265 |  Green Bay
 877  Kiera Pemberton           =  +1.06      196  |   +0.79  809 |   +0.27 1231 |   +6.72  940 |  San Diego
 878  Gerda Raulusaityte        =  +1.06      177  |   +0.30 1194 |   +0.76  750 |   +0.13 1395 |  Arizona
 879  Anala Nelson              =  +1.06      190  |   +0.29 1201 |   +0.77  747 |   +5.46 1018 |  ETSU
 880  Macy Spencer              =  +1.06      271  |   +0.04 1455 |   +1.02  554 |   +7.72  876 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Chaney Spencer            =  +1.06      152  |   +0.33 1163 |   +0.73  778 |  +18.55  409 |  Texas A&M
 882  Amaia Jackson             =  +1.05       81  |   +1.21  558 |   -0.15 1705 |  +25.26  254 |  Clemson
 883  Morgan Trigueiro          =  +1.05       85  |   +1.05  630 |   +0.00 1525 |   +8.96  796 |  Southern Utah
 884  Layla Hays                =  +1.05       81  |   +0.16 1358 |   +0.90  635 |  +21.89  324 |  Iowa
 885  Ashlinn James             =  +1.05      125  |   +1.06  626 |   -0.01 1545 |  +20.42  360 |  Indiana
 886  Brooke Carlson            =  +1.05      131  |   +0.82  784 |   +0.23 1281 |  +21.44  333 |  Washington
 887  Tamya Smith               =  +1.05      149  |   +1.50  417 |   -0.45 2026 |   +7.23  906 |  Memphis
 888  Leah Brooks               =  +1.05      118  |   -0.10 1562 |   +1.15  472 |  +25.87  233 |  Alabama
 889  Nicole Torresani          =  +1.05      247  |   +0.21 1298 |   +0.84  679 |   +8.44  826 |  VCU
 890  Shannon Blacher           =  +1.05      180  |   -0.04 1517 |   +1.09  507 |   -8.13 1998 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Key Roseby                =  +1.04      293  |   +1.62  371 |   -0.58 2151 |  +10.39  728 |  UCF
 892  Aiyanna Perkins           =  +1.04      211  |   -0.15 1605 |   +1.20  445 |   -0.74 1463 |  Massachusetts
 893  Ines Noguero              =  +1.04      180  |   +0.46 1066 |   +0.58  906 |   +4.10 1096 |  Georgia Tech
 894  Laylah Reese              =  +1.04      159  |   +0.02 1468 |   +1.02  552 |   +0.68 1355 |  Central Ark.
 895  Kendall Carruthers        =  +1.03      195  |   -0.20 1659 |   +1.24  424 |   +1.59 1267 |  Toledo
 896  Layla Davis               =  +1.03       91  |   +0.72  851 |   +0.31 1187 |   -5.42 1820 |  Northern Ariz.
 897  Hadley Thul               =  +1.03      200  |   +1.66  359 |   -0.63 2189 |   +0.23 1390 |  South Dakota St.
 898  Evyn Carrier              =  +1.03      134  |   +1.26  528 |   -0.23 1784 |  +11.10  693 |  UIC
 899  Keira Lindemans           =  +1.02       97  |   +1.20  562 |   -0.18 1727 |   +6.15  976 |  Oregon St.
 900  Evie Bruce                =  +1.02       86  |   +0.29 1206 |   +0.73  775 |  +11.93  652 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Karma Wynn                =  +1.02      101  |   +0.65  902 |   +0.37 1119 |   -0.11 1411 |  Northwestern St.
 902  Camryn Collins            =  +1.02      195  |   +0.47 1059 |   +0.55  937 |   +5.57 1011 |  Northeastern
 903  Athena Tomlinson          =  +1.02      321  |   +0.39 1121 |   +0.62  864 |   +4.72 1059 |  Boston College
 904  Lainey Spear              =  +1.02      122  |   +0.79  807 |   +0.23 1283 |   +7.28  901 |  Portland
 905  Stella Szabo              =  +1.01      151  |   +1.45  443 |   -0.43 2004 |   -6.17 1865 |  Pacific
 906  Marley Washenitz          =  +1.01      151  |   +0.82  786 |   +0.19 1318 |   +2.00 1241 |  UNLV
 907  Ivy Brown                 =  +1.01      158  |   +0.45 1072 |   +0.56  929 |   +8.39  832 |  Fresno St.
 908  Belle Ratliff             =  +1.01      148  |   +0.61  919 |   +0.40 1092 |   +3.42 1155 |  North Florida
 909  Piper Engelby             =  +1.01      212  |   +0.02 1472 |   +1.00  570 |   +6.64  945 |  NJIT
 910  Jasleen Green             =  +1.00      197  |   +1.69  347 |   -0.69 2239 |   +0.57 1361 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Gabby Casey               =  +1.00      207  |   +1.02  650 |   -0.02 1555 |   -1.99 1568 |  Saint Joseph's
 912  Rylee Bess                =  +0.99      202  |   -0.70 2141 |   +1.69  223 |   +8.67  815 |  High Point
 913  Ivona Djikanovic          =  +0.99      169  |   +1.06  629 |   -0.06 1602 |   +5.43 1020 |  St. Bonaventure
 914  Jyah LoVett               =  +0.99      218  |   +0.20 1301 |   +0.79  728 |   +2.02 1239 |  Toledo
 915  Adriana Robles            =  +0.99      184  |   +0.89  749 |   +0.10 1417 |   +4.54 1075 |  UTSA
 916  Jazzy Gipson              =  +0.99       79  |   +1.31  508 |   -0.32 1884 |   +1.92 1244 |  Fla. Atlantic
 917  Amiya Moses               =  +0.99      147  |   +0.16 1353 |   +0.83  690 |   -1.49 1526 |  La Salle
 918  Lauren Johnson            =  +0.99      146  |   -0.40 1828 |   +1.39  335 |   -1.08 1490 |  Utah Valley
 919  Sina Höllerl              =  +0.98      111  |   +0.70  859 |   +0.29 1216 |  +29.75  165 |  Oklahoma
 920  Quanirah Montague         =  +0.98      148  |   +0.59  936 |   +0.39 1100 |   +8.68  814 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Tessa Grady               =  +0.98      168  |   +1.54  401 |   -0.57 2139 |   -0.26 1426 |  Coastal Carolina
 922  Rhian Stokes              =  +0.97      103  |   -0.25 1700 |   +1.22  435 |   +1.04 1325 |  Saint Joseph's
 923  Dymonique Maxie           =  +0.97      105  |   +0.56  959 |   +0.42 1064 |   +3.09 1170 |  UC San Diego
 924  Nataliyah Gray            =  +0.97      129  |   +0.27 1220 |   +0.70  803 |  +18.28  418 |  Tulane
 925  Kaliyah Sain              =  +0.97      213  |   +1.44  445 |   -0.47 2039 |   -1.34 1515 |  Maine
 926  Angela Williams           =  +0.96      136  |   +0.66  887 |   +0.30 1205 |   +8.65  817 |  UMBC
 927  Mary Hollensteiner        =  +0.96      165  |   +0.26 1228 |   +0.70  805 |   +8.69  813 |  Harvard
 928  Kendall Perry             =  +0.96      119  |   -0.04 1513 |   +0.99  572 |  +12.15  637 |  Georgetown
 929  Magdalena Winter          =  +0.96      166  |   -0.31 1760 |   +1.27  402 |   +9.58  764 |  UIC
 930  Lorena Awou               =  +0.95       85  |   +0.65  899 |   +0.30 1200 |  +29.65  168 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Jessica Petrie            =  +0.95      141  |   +0.37 1134 |   +0.59  901 |  +16.26  478 |  Indiana
 932  London Caldwell           =  +0.95      118  |   +1.04  634 |   -0.08 1632 |   +2.74 1198 |  Delaware
 933  Mauriana Hashemian-Orr    =  +0.95       77  |   +0.62  914 |   +0.33 1169 |  +13.63  568 |  UC Santa Barbara
 934  Addison Carr              =  +0.95       99  |   +0.31 1180 |   +0.64  845 |  +21.10  347 |  Texas St.
 935  Kendall Hendrix           =  +0.95      160  |   +0.17 1336 |   +0.78  735 |   +1.15 1313 |  Loyola Chicago
 936  Erin Condron              =  +0.95      140  |   +0.08 1423 |   +0.87  654 |   -1.10 1492 |  UC San Diego
 937  Grace Slaughter           =  +0.95      296  |   +1.35  483 |   -0.40 1975 |  +10.70  712 |  Missouri
 938  Kyndall Hunter            =  +0.95      272  |   +0.88  755 |   +0.07 1436 |   +8.82  805 |  Purdue
 939  Keslyn Secrist            =  +0.95      226  |   +1.54  402 |   -0.60 2163 |   +7.25  904 |  Murray St.
 940  Amaya Williams            =  +0.94      111  |   +0.34 1148 |   +0.60  893 |  +22.21  314 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Hilary Behrens            =  +0.94       88  |   +1.46  434 |   -0.52 2107 |   +4.50 1077 |  South Dakota St.
 942  Angelica Velez            =  +0.94      121  |   +0.73  844 |   +0.21 1299 |  +14.30  545 |  Syracuse
 943  Molly Rullo               =  +0.94      225  |   +0.57  950 |   +0.37 1123 |   +0.33 1384 |  Drexel
 944  Maliyah Meeks             =  +0.93      116  |   +0.39 1124 |   +0.55  940 |   -3.28 1655 |  Troy
 945  J'Niya Weaver             =  +0.93      124  |   +1.30  515 |   -0.37 1928 |   -0.01 1410 |  Jacksonville
 946  Kaylinn Bethea            =  +0.93      129  |   +1.33  499 |   -0.39 1968 |   -0.60 1450 |  Saint Joseph's
 947  Delainey Miller           =  +0.93      198  |   +1.02  646 |   -0.09 1635 |   +5.04 1044 |  Santa Clara
 948  Jordana Codio             =  +0.93      185  |   +0.06 1439 |   +0.87  661 |  +14.09  556 |  Georgia
 949  Lilli Onnela              =  +0.93      149  |   +0.17 1329 |   +0.75  757 |   +2.41 1215 |  Davidson
 950  Mia Kalich                =  +0.93      152  |   +0.65  896 |   +0.27 1230 |   +4.79 1054 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Lauryn Madsen             =  +0.92      144  |   +0.28 1210 |   +0.64  848 |   +3.49 1148 |  UC Irvine
 952  Courtenay Lee             =  +0.92       73  |   +0.29 1202 |   +0.63  857 |   -8.30 2009 |  Southeast Mo. St.
 953  Celena Grant              =  +0.92      135  |   +0.89  747 |   +0.03 1492 |   -1.93 1562 |  Canisius
 954  Dyani Ananiev             =  +0.92      126  |   +0.13 1389 |   +0.79  725 |   +4.74 1058 |  Portland
 955  Jordin Richardson         =  +0.91      107  |   -0.45 1895 |   +1.36  344 |   -1.20 1503 |  Radford
 956  Taylor Henderson          =  +0.91      260  |   +1.63  367 |   -0.72 2268 |   +7.53  889 |  Purdue
 957  Aspen Caldwell            =  +0.91      246  |   -0.02 1503 |   +0.93  620 |   +2.93 1182 |  Idaho St.
 958  Natalia Martinez          =  +0.91      290  |   -0.13 1584 |   +1.03  541 |   +3.60 1141 |  San Diego St.
 959  Desrae Kyles              =  +0.90      105  |   +0.49 1030 |   +0.41 1075 |  +13.28  580 |  Ole Miss
 960  Sanaa Tripp               =  +0.90       99  |   +0.53  991 |   +0.38 1116 |  +16.46  467 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Mariyah Noel              =  +0.90      109  |   -0.26 1710 |   +1.16  463 |   +3.35 1160 |  Kansas
 962  Kate Wernli               =  +0.90      134  |   +0.99  672 |   -0.09 1638 |   +0.97 1331 |  New Mexico
 963  Khloe Ford                =  +0.90      215  |   +1.30  513 |   -0.40 1977 |  +10.23  732 |  Missouri
 964  Addie Biel                =  +0.89      113  |   +0.97  686 |   -0.08 1621 |   +9.47  771 |  App State
 965  Alyssa Berry              =  +0.89      111  |   +0.75  826 |   +0.14 1383 |   +4.02 1103 |  Purdue Fort Wayne
 966  Makena Christian          =  +0.89       79  |   +0.24 1257 |   +0.65  842 |  +21.65  331 |  Minnesota
 967  Ella Trinkaus             =  +0.89      119  |   +0.20 1303 |   +0.69  811 |   +6.14  978 |  St. Bonaventure
 968  Kylie Buckley             =  +0.89      108  |   +0.67  886 |   +0.22 1293 |   +7.68  880 |  St. Bonaventure
 969  Izzie Harms               =  +0.89       79  |   +0.16 1343 |   +0.72  786 |  +12.07  641 |  Boise St.
 970  Aaliyah Blanchard         =  +0.88      213  |   -0.41 1843 |   +1.29  383 |   +1.16 1311 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Alexis Eberz              =  +0.88      162  |   +1.42  451 |   -0.54 2121 |   +3.20 1166 |  Villanova
 972  Arianna Jackson           =  +0.88      236  |   +0.65  900 |   +0.23 1282 |  +12.25  633 |  Iowa St.
 973  Claire Fraser             =  +0.88      252  |   +1.27  523 |   -0.40 1970 |   +1.77 1257 |  Seattle U
 974  Ramiah Augurson           =  +0.88      153  |   -0.16 1611 |   +1.03  540 |  +11.13  692 |  Southern Miss.
 975  Arianna Roberson          =  +0.87      115  |   +0.58  940 |   +0.29 1211 |  +17.47  440 |  Duke
 976  Heloisa Carrera           =  +0.87      170  |   +0.12 1391 |   +0.75  763 |  +19.67  379 |  Arizona St.
 977  Mackenzie Pettinelli      =  +0.87      139  |   +0.68  876 |   +0.19 1327 |   +6.76  937 |  St. Bonaventure
 978  Jazzy Wilkerson           =  +0.87      148  |   -0.89 2313 |   +1.75  202 |   +3.74 1129 |  Idaho St.
 979  Esther Rodellar           =  +0.87      134  |   +0.05 1448 |   +0.81  702 |   +4.44 1080 |  Sam Houston
 980  Natalie Fox               =  +0.86      160  |   -0.48 1925 |   +1.34  361 |   +3.42 1153 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Angeliki Ziaka            =  +0.86      236  |   -0.03 1508 |   +0.89  637 |   +2.85 1190 |  UC Davis
 982  Jayci Rath                =  +0.86      118  |   -0.60 2038 |   +1.46  309 |   +8.52  823 |  St. Thomas (MN)
 983  Claire Sheppard           =  +0.86      143  |   +0.41 1105 |   +0.44 1043 |   +1.42 1284 |  South Dakota St.
 984  Olivia Leung              =  +0.86      252  |   +1.14  586 |   -0.29 1841 |   +1.08 1323 |  Dayton
 985  Erica Moon                =  +0.85      261  |   +0.52 1003 |   +0.34 1162 |   +3.92 1113 |  Georgia Tech
 986  Madison Naro              =  +0.85      182  |   +0.11 1398 |   +0.74  769 |   +6.09  981 |  UC Santa Barbara
 987  Dally Moreno              =  +0.85       89  |   +0.79  810 |   +0.06 1448 |   +4.59 1071 |  Howard
 988  Luisa Vydrova             =  +0.85      163  |   -0.17 1630 |   +1.02  547 |   +6.26  968 |  Yale
 989  Viki Matulevicius         =  +0.85      126  |   +0.48 1043 |   +0.36 1133 |   -0.60 1453 |  Towson
 990  Indiah Hutchinson         =  +0.85       81  |   +0.68  880 |   +0.17 1345 |   +1.57 1269 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jelena Savic              =  +0.85      147  |   -0.14 1588 |   +0.98  579 |  +10.47  725 |  Sacramento St.
 992  Elisa Mevius              =  +0.85      231  |   +0.82  790 |   +0.03 1491 |   +0.67 1356 |  Green Bay
 993  Loghan Johnson            =  +0.84      116  |   +0.46 1068 |   +0.39 1106 |  +13.19  587 |  UNCW
 994  Khia Miller               =  +0.84      252  |   +0.49 1027 |   +0.35 1152 |   +5.14 1037 |  Georgetown
 995  Elisabeth Aegisdottir     =  +0.84      113  |   +0.27 1226 |   +0.58  917 |   -0.71 1460 |  Liberty
 996  Alannah Nerocker          =  +0.84      140  |   -1.06 2446 |   +1.90  152 |   -0.46 1440 |  Bethune-Cookman
 997  Alexandra Cummins         =  +0.83      134  |   +0.76  823 |   +0.08 1430 |   +1.52 1275 |  UC San Diego
 998  Sharnecce Currie-Jelks    =  +0.83      234  |   +1.21  557 |   -0.38 1952 |   +6.34  964 |  Murray St.
 999  Paulina Hernandez         =  +0.83      130  |   +0.20 1306 |   +0.63  853 |   +3.39 1157 |  Youngstown St.
1000  Summer Yancy              =  +0.82      240  |   +0.47 1054 |   +0.35 1148 |   +4.05 1100 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Stella Lockhart           =  +0.82      112  |   +0.53  992 |   +0.29 1209 |   +7.56  887 |  Georgetown
1002  Brooke Wilson             =  +0.82      187  |   -0.46 1906 |   +1.28  394 |   +4.59 1072 |  Army West Point
1003  Meredith Tippner          =  +0.82      285  |   -0.20 1656 |   +1.02  553 |   +8.47  824 |  High Point
1004  Gracyn Lovette            =  +0.82      232  |   +0.65  897 |   +0.16 1357 |   +0.94 1336 |  Lehigh
1005  Sintija Aukštikalnytė     =  +0.81      133  |   +1.03  638 |   -0.21 1760 |  +12.26  632 |  Virginia
1006  Gabbie Grooms             =  +0.81      174  |   +0.57  943 |   +0.24 1265 |   +6.25  969 |  Chattanooga
1007  Nasi Simmons              =  +0.81      112  |   -0.18 1634 |   +0.99  577 |   +1.53 1274 |  Columbia
1008  Carletta Bennett          =  +0.81      233  |   +0.14 1374 |   +0.67  829 |   +1.79 1255 |  Binghamton
1009  Aubree Hupp               =  +0.81      158  |   -0.08 1549 |   +0.88  639 |   -1.26 1508 |  Canisius
1010  Avery Sussex              =  +0.81      259  |   +0.88  756 |   -0.07 1613 |   +2.49 1209 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Ella Johnson              =  +0.80       99  |   -0.53 1980 |   +1.33  365 |   -3.76 1694 |  Montana St.
1012  Elisha Dykstra            =  +0.80       70  |   +0.00 1481 |   +0.80  716 |   -0.20 1424 |  Lindenwood
1013  Maddy Potts               =  +0.80      104  |   -0.20 1660 |   +1.01  561 |   -4.10 1725 |  Saint Joseph's
1014  Emilia Coleman            =  +0.80      146  |   +0.17 1331 |   +0.62  865 |   -2.33 1593 |  La Salle
1015  Liv Collins               =  +0.79       70  |   +0.75  829 |   +0.04 1476 |   +0.03 1403 |  Portland St.
1016  Cortney Howell            =  +0.79       87  |   +0.14 1367 |   +0.65  841 |   +4.60 1069 |  Manhattan
1017  Angelina Hodgens          =  +0.79       94  |   -0.01 1491 |   +0.80  714 |   -8.39 2013 |  Sacred Heart
1018  Addisen Mastriano         =  +0.79       88  |   +0.21 1295 |   +0.59  905 |   -2.12 1580 |  Detroit Mercy
1019  Reganne Reardon           =  +0.79      174  |   +0.70  858 |   +0.09 1420 |   +3.94 1111 |  Army West Point
1020  Isabella Casey            =  +0.79      196  |   +1.47  427 |   -0.68 2237 |   +4.08 1099 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Amirah Anderson           =  +0.79      224  |   +1.75  329 |   -0.96 2468 |  +19.62  380 |  Alabama
1022  Quinn Vice                =  +0.79      179  |   +0.57  953 |   +0.22 1289 |   +0.84 1343 |  Drake
1023  Mikayla Werner            =  +0.78      162  |   -0.52 1967 |   +1.31  375 |   +6.91  925 |  St. Thomas (MN)
1024  Michelle Ugwah            =  +0.78      114  |   -0.87 2298 |   +1.65  239 |   +8.07  849 |  Eastern Ky.
1025  Reagan Bender             =  +0.78       96  |   -0.05 1524 |   +0.83  694 |  +23.39  289 |  Louisville
1026  Alyvia McCorkle           =  +0.78      178  |   +1.00  662 |   -0.22 1771 |  +14.19  552 |  Houston
1027  Kennedy Harris            =  +0.78      173  |   +0.46 1067 |   +0.32 1180 |   +9.15  790 |  West Virginia
1028  Justice Tramble           =  +0.78      160  |   +1.18  569 |   -0.41 1980 |   +5.86  993 |  Northeastern
1029  Jaidyn Gunter             =  +0.77      103  |   +0.13 1380 |   +0.64  849 |   +5.30 1031 |  Cincinnati
1030  Miriley Simon             =  +0.77      160  |   +0.82  787 |   -0.05 1585 |   +1.21 1307 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Amber Bullard             =  +0.77      153  |   +0.49 1036 |   +0.28 1221 |   +1.42 1285 |  Cincinnati
1032  Amya Moody                =  +0.77       70  |   +0.65  894 |   +0.11 1403 |   -4.00 1717 |  CSUN
1033  Gabriela Escorial Ferrero =  +0.76      116  |   +0.22 1277 |   +0.55  944 |   +5.58 1010 |  Seattle U
1034  Destiny Bynum-Johnson     =  +0.76      182  |   +0.11 1400 |   +0.65  840 |   -3.44 1666 |  Howard
1035  Destinee Hooks            =  +0.76      252  |   +0.02 1467 |   +0.74  771 |   +8.26  840 |  Texas Tech
1036  Deniya Prawl              =  +0.76      111  |   -0.60 2036 |   +1.36  348 |  +23.12  296 |  Louisville
1037  Caliyah DeVillasee        =  +0.76      229  |   +0.74  832 |   +0.02 1504 |   +1.16 1310 |  Cincinnati
1038  Jovi Lefotu               =  +0.76      207  |   -0.66 2093 |   +1.41  323 |   -3.47 1670 |  Hawaii
1039  Zhen Craft                =  +0.75      110  |   +0.02 1469 |   +0.73  777 |  +23.12  295 |  Tennessee
1040  Tessa Liggio              =  +0.75      236  |   +1.23  550 |   -0.48 2048 |   +3.02 1176 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Dominique Nesland         =  +0.75      147  |   +1.13  592 |   -0.38 1942 |   -6.26 1868 |  Montana
1042  Rose Simpson              =  +0.75      148  |   +0.47 1060 |   +0.28 1224 |   +4.59 1070 |  UNC Greensboro
1043  Tina Njike                =  +0.75      207  |   -0.05 1526 |   +0.80  721 |   +5.67 1001 |  Penn
1044  Veronaye Charlton         =  +0.74       96  |   +0.16 1347 |   +0.58  912 |   +9.22  783 |  Austin Peay
1045  Anjanae Richardson        =  +0.74      213  |   +1.33  500 |   -0.58 2155 |   +6.03  985 |  Memphis
1046  Grace Koepke              =  +0.74      114  |   -0.20 1651 |   +0.93  618 |   -2.99 1638 |  American
1047  Elizabeth Johnson         =  +0.73       75  |   +0.56  956 |   +0.18 1339 |   -3.58 1677 |  CSU Bakersfield
1048  Kaleigh Thompson          =  +0.73      155  |   +0.94  713 |   -0.20 1749 |  +11.36  682 |  Louisiana Tech
1049  Sophia Mindermann         =  +0.73      174  |   -0.14 1589 |   +0.87  653 |   -6.64 1897 |  Pacific
1050  Haeli Tart                =  +0.73       76  |   +0.12 1395 |   +0.62  874 |   +7.99  857 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jaecy Eggers              =  +0.73      172  |   +1.45  442 |   -0.72 2262 |   -0.92 1478 |  Eastern Wash.
1052  Candace Kpetikou          =  +0.73      255  |   +0.54  978 |   +0.20 1313 |   +9.98  742 |  UCF
1053  Emilie Brzoňová           =  +0.73       72  |   +0.25 1246 |   +0.48 1020 |   +7.92  864 |  Virginia
1054  Eleecia Carter            =  +0.73      121  |   +0.49 1038 |   +0.24 1270 |   +7.50  892 |  UAB
1055  Xamiya Walton             =  +0.72      149  |   +0.62  915 |   +0.10 1415 |   +3.76 1128 |  Northwestern
1056  Camila De Pool            =  +0.72       70  |   -0.23 1680 |   +0.95  604 |   +2.37 1217 |  Col. of Charleston
1057  Nia Scott                 =  +0.72      207  |   -0.42 1861 |   +1.14  474 |   +6.99  919 |  Bryant
1058  Marie Outlay              =  +0.72      199  |   -0.08 1550 |   +0.80  720 |   -1.97 1564 |  Detroit Mercy
1059  Aniyah Ruddock            =  +0.72      112  |   +0.31 1179 |   +0.41 1073 |   +6.16  975 |  Arkansas St.
1060  Olivia O'Meally           =  +0.72       84  |   -0.26 1716 |   +0.98  582 |   +8.88  800 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Ava Gugliuzza             =  +0.72      179  |   +0.35 1145 |   +0.37 1125 |   +2.14 1231 |  SIUE
1062  Izzy Adams                =  +0.72      189  |   -0.22 1675 |   +0.94  613 |   +7.16  910 |  Bryant
1063  Lia Anderson              =  +0.71      121  |   +0.21 1282 |   +0.50  989 |   +3.97 1107 |  Ga. Southern
1064  Saniya Jones              =  +0.71       70  |   +0.53  987 |   +0.18 1332 |   +2.80 1194 |  Howard
1065  Asha Nightingale          =  +0.71      109  |   +0.54  973 |   +0.17 1348 |   +7.96  861 |  Davidson
1066  KaMyra Barber             =  +0.71      131  |   +0.50 1024 |   +0.22 1295 |  +10.95  701 |  North Texas
1067  Jayden McBride            =  +0.71       97  |   +0.49 1033 |   +0.22 1292 |   +9.91  746 |  App State
1068  Ericka Huggins            =  +0.71       86  |   +1.26  531 |   -0.55 2124 |   +1.40 1289 |  Northern Colo.
1069  Yohana Fami               =  +0.71      108  |   -0.27 1722 |   +0.98  581 |  +16.58  464 |  St. John's (NY)
1070  Ava Uhrich                =  +0.71      181  |   +1.10  614 |   -0.39 1957 |   +1.55 1271 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Evelyn McKnight           =  +0.71      152  |   +1.09  618 |   -0.38 1950 |   +3.70 1131 |  Youngstown St.
1072  Amelia Pfeiffer           =  +0.71       97  |   +0.55  961 |   +0.15 1371 |   +5.05 1042 |  Tennessee Tech
1073  Erica King                =  +0.70      154  |   +0.24 1260 |   +0.46 1029 |   +3.42 1152 |  Youngstown St.
1074  Marisa Frost              =  +0.70      214  |   +1.55  399 |   -0.85 2379 |   -0.48 1443 |  North Dakota St.
1075  Savanna Creal             =  +0.70      179  |   +0.54  976 |   +0.16 1361 |   +2.93 1183 |  Vermont
1076  Naya Ojukwu               =  +0.70       92  |   +0.55  962 |   +0.14 1376 |  +16.18  483 |  California
1077  Lara Alonso               =  +0.70      173  |   +0.15 1364 |   +0.55  939 |   +3.98 1106 |  Oregon St.
1078  Eva Levingston            =  +0.70       94  |   +0.30 1199 |   +0.40 1088 |   +3.40 1156 |  Robert Morris
1079  Ariadna Termis            =  +0.69      226  |   +0.18 1323 |   +0.51  984 |   +2.95 1181 |  Georgia Tech
1080  Chinenye Odenigbo         =  +0.69      151  |   +0.16 1350 |   +0.53  961 |   -0.18 1421 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Stephanie Okechukwu       =  +0.69      141  |   -0.69 2136 |   +1.38  338 |  +11.82  658 |  Texas Tech
1082  Heather Baymon            =  +0.69      150  |   +0.91  729 |   -0.22 1765 |   -1.64 1538 |  Northern Colo.
1083  Yakiya Milton             =  +0.69       70  |   +0.05 1450 |   +0.64  851 |  +17.51  439 |  Clemson
1084  Georgia Simonsen          =  +0.69      156  |   +0.47 1057 |   +0.22 1296 |   -2.01 1570 |  Radford
1085  Hannah Kohn               =  +0.69      254  |   +0.49 1032 |   +0.19 1315 |   +6.63  946 |  South Fla.
1086  Alexis Cortez             =  +0.69      233  |   +0.41 1103 |   +0.27 1233 |   +2.23 1228 |  Air Force
1087  Allie Ziebell             =  +0.69       90  |   +0.43 1090 |   +0.26 1246 |   +7.43  894 |  UConn
1088  Filippa Tilliander        =  +0.68       74  |   -0.99 2387 |   +1.67  228 |  +10.67  713 |  Oregon
1089  Soma Okolo                =  +0.68       76  |   +0.21 1293 |   +0.48 1019 |  +26.00  230 |  Miami (FL)
1090  Olivia Ostoni             =  +0.68      122  |   +0.48 1049 |   +0.20 1305 |   -0.68 1456 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Amourie Porter            =  +0.68      226  |   +0.98  682 |   -0.30 1852 |   +5.47 1015 |  South Fla.
1092  Tessa Towers              =  +0.68      185  |   +0.70  860 |   -0.02 1550 |   -5.34 1815 |  Ball St.
1093  Nadia Moore               =  +0.67      220  |   +0.72  848 |   -0.05 1586 |   +6.54  949 |  Duquesne
1094  Ilse de Vries             =  +0.67      148  |   +0.36 1142 |   +0.31 1189 |   -0.14 1417 |  Stanford
1095  Sienna Dauer              =  +0.67      127  |   -0.20 1658 |   +0.87  658 |  +10.85  704 |  UNCW
1096  Jasmyn Lott               =  +0.66      228  |   +0.54  974 |   +0.12 1397 |   -0.96 1483 |  UNLV
1097  NYA.ROBERTSON             =  +0.66       84  |   +0.60  931 |   +0.07 1442 |  +13.41  572 |  Tennessee
1098  Keiara Gregory            =  +0.66      111  |   -0.60 2037 |   +1.26  411 |   +3.79 1123 |  Bethune-Cookman
1099  Kiarra McElrath           =  +0.66      209  |   -0.87 2303 |   +1.53  271 |   -4.44 1752 |  Hampton
1100  Ashleigh Battle           =  +0.66      199  |   -0.42 1853 |   +1.08  514 |   -7.45 1948 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Cate MacDonald            =  +0.66      148  |   +0.30 1185 |   +0.35 1149 |   +5.96  990 |  Dartmouth
1102  JaNyla Bush               =  +0.65      148  |   -0.60 2041 |   +1.25  412 |   +6.38  960 |  Missouri St.
1103  Jocelyn Land              =  +0.65      123  |   +0.72  853 |   -0.07 1607 |   -5.81 1842 |  Montana
1104  Alden Yergey              =  +0.65      111  |   +0.60  928 |   +0.04 1475 |   +9.23  782 |  UMBC
1105  Stella Sakalas            =  +0.65       88  |   +1.32  505 |   -0.67 2220 |  +19.17  393 |  BYU
1106  Lana McCarthy             =  +0.64      116  |   +0.22 1275 |   +0.42 1062 |   +3.88 1120 |  Fairfield
1107  Taylee Chirrick           =  +0.64      136  |   -0.60 2039 |   +1.24  422 |   -4.81 1781 |  Montana St.
1108  Lucía Martínez López      =  +0.64      136  |   +0.25 1244 |   +0.39 1110 |  +12.08  640 |  Miami (OH)
1109  Macey Fegan               =  +0.64      230  |   +0.49 1031 |   +0.15 1374 |   -6.61 1894 |  Akron
1110  Brooke McLeod             =  +0.64      189  |   +0.30 1184 |   +0.33 1164 |   +0.31 1385 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Zaniyah Williams          =  +0.64       72  |   -0.07 1542 |   +0.71  796 |   +7.86  868 |  Auburn
1112  Ally Timm                 =  +0.64      275  |   +1.45  441 |   -0.82 2352 |  +11.46  675 |  DePaul
1113  Salma Khedr               =  +0.64      202  |   -0.47 1921 |   +1.11  497 |   +7.88  866 |  UIC
1114  Aliyah Green              =  +0.64       82  |   +0.31 1175 |   +0.33 1171 |   +1.17 1309 |  North Dakota
1115  Anastasija Veljovic       =  +0.64      175  |   -0.69 2137 |   +1.33  368 |   -1.08 1489 |  Fordham
1116  Mahogany Chandler-Roberts =  +0.63      380  |   +1.36  480 |   -0.73 2275 |   +8.00  855 |  UCF
1117  Marta Guilera             =  +0.63      103  |   -0.20 1657 |   +0.84  683 |   -3.53 1675 |  Winthrop
1118  Kya Hurt                  =  +0.63       94  |   +1.27  527 |   -0.64 2198 |  +12.84  608 |  UCF
1119  CJ Wilson                 =  +0.63      265  |   +0.56  955 |   +0.07 1434 |   -4.31 1745 |  South Alabama
1120  Chloe Mann                =  +0.63      213  |   +0.40 1117 |   +0.24 1274 |   +1.79 1253 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Isla Juffermans           =  +0.63      168  |   +0.25 1249 |   +0.38 1111 |   -1.83 1556 |  Col. of Charleston
1122  Kloe Froebe               =  +0.63      228  |   +0.91  727 |   -0.28 1838 |  +12.04  645 |  Colorado St.
1123  E'Marriha Johnson         =  +0.63      100  |   +0.96  691 |   -0.33 1899 |  +10.82  708 |  Louisiana Tech
1124  Millie Pearson            =  +0.63       99  |   +0.86  765 |   -0.23 1781 |   -8.83 2032 |  Morehead St.
1125  Kierra Morrow             =  +0.62      150  |   -0.44 1886 |   +1.06  522 |   +1.47 1279 |  Elon
1126  Cora Horvath              =  +0.62      178  |   +0.73  839 |   -0.12 1669 |   -2.01 1569 |  East Texas A&M
1127  Crislyn Rose              =  +0.62      271  |   +0.63  909 |   -0.02 1549 |   +0.97 1330 |  Arkansas St.
1128  Justice Zimmerman         =  +0.61       78  |   -0.35 1781 |   +0.96  596 |  +11.30  685 |  Western Caro.
1129  Abby Tuttle               =  +0.61      185  |   +0.81  791 |   -0.20 1750 |   -8.86 2036 |  UNI
1130  Camryn O'Neil             =  +0.61      161  |   +0.18 1327 |   +0.43 1055 |   -6.58 1889 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Olivia McGhee             =  +0.61      120  |   -0.32 1764 |   +0.93  621 |  +11.44  679 |  Virginia
1132  Karsen Marshall           =  +0.61      137  |   -0.16 1609 |   +0.77  742 |   +7.99  856 |  Indiana St.
1133  Maya Anderson             =  +0.61       75  |   -0.52 1969 |   +1.13  482 |  +16.78  457 |  Ole Miss
1134  Sara Schmerbach           =  +0.61      108  |   +0.73  841 |   -0.12 1675 |   +2.61 1202 |  Santa Clara
1135  Tyonna Bailey             =  +0.61      265  |   +0.48 1047 |   +0.13 1391 |   +4.38 1084 |  Saint Louis
1136  Maggie Taylor             =  +0.60       76  |   +0.38 1127 |   +0.22 1290 |   +0.48 1367 |  Drake
1137  Shay Shippen              =  +0.60      111  |   +0.89  748 |   -0.29 1845 |   -6.12 1861 |  Montana
1138  Francie Morris            =  +0.60      177  |   -0.58 2020 |   +1.18  451 |   -7.64 1957 |  Samford
1139  Yirsy Quéliz              =  +0.60      206  |   -0.46 1902 |   +1.06  527 |   +3.96 1108 |  Northeastern
1140  Reagan Wilson             =  +0.60      133  |   +0.49 1026 |   +0.11 1410 |   +2.03 1237 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Hanna Medina Kajevic      =  +0.60       93  |   -1.07 2449 |   +1.66  233 |   +6.50  951 |  Cleveland St.
1142  Kayl Petersen             =  +0.60      237  |   +0.96  689 |   -0.37 1927 |   +2.37 1218 |  Marquette
1143  Jamila Ray                =  +0.59       77  |   +0.32 1170 |   +0.28 1228 |   +0.38 1376 |  Western Ky.
1144  Breauna Ware              =  +0.59      208  |   -0.15 1595 |   +0.74  773 |   +9.50  769 |  Wake Forest
1145  Haven Joseph              =  +0.59       88  |   -0.54 1990 |   +1.14  476 |   -9.87 2113 |  Oral Roberts
1146  Gift Ezekiel              =  +0.59       85  |   -0.15 1603 |   +0.74  770 |  +17.61  436 |  Iowa St.
1147  Ayala Oren                =  +0.59      228  |   +0.66  891 |   -0.07 1610 |   +6.15  977 |  Duquesne
1148  Tiara Bellamy             =  +0.59      144  |   +0.24 1261 |   +0.35 1151 |  +10.35  729 |  UMBC
1149  Gabby Spink               =  +0.59      144  |   -0.23 1679 |   +0.81  700 |   +4.93 1051 |  Saint Louis
1150  Madison Austin            =  +0.59       96  |   +0.90  742 |   -0.31 1868 |  +12.98  599 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Giselle Grant             =  +0.59      120  |   -0.62 2054 |   +1.20  443 |   +0.33 1382 |  Iona
1152  Shadasia Brackens         =  +0.58      211  |   +0.59  938 |   -0.00 1534 |   -0.14 1416 |  Old Dominion
1153  Lauren Jacobs             =  +0.58      117  |   +0.43 1093 |   +0.16 1367 |  +15.20  521 |  Ole Miss
1154  Joi Williams              =  +0.58      226  |   +0.82  783 |   -0.24 1798 |   +3.58 1142 |  App State
1155  Julia Leach               =  +0.58      176  |   -0.88 2309 |   +1.46  305 |   +1.74 1258 |  Air Force
1156  Casey Harter              =  +0.58      317  |   +1.49  423 |   -0.91 2423 |   +1.64 1264 |  Northwestern
1157  Alexis Leyva              =  +0.57      277  |   -0.31 1756 |   +0.88  641 |   -1.42 1520 |  Wichita St.
1158  Meghan Schultz            =  +0.57      110  |   +0.26 1241 |   +0.32 1181 |   +2.46 1212 |  Green Bay
1159  A'Maya Holton             =  +0.57      166  |   +0.03 1463 |   +0.54  949 |   -7.85 1974 |  UIW
1160  Savannah White            =  +0.57      198  |   -0.04 1516 |   +0.61  882 |   -8.07 1994 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Alyssa Ervin              =  +0.57      226  |   +0.57  951 |   +0.00 1521 |   +4.75 1057 |  Furman
1162  Julia Coleman             =  +0.57      228  |   +1.26  533 |   -0.69 2240 |   +8.16  846 |  UIC
1163  Jocelyn Tate              =  +0.56      122  |   -0.14 1587 |   +0.70  800 |  -17.23 2473 |  Southern U.
1164  Florence Dallow           =  +0.56      109  |   +0.02 1466 |   +0.54  952 |   +6.32  966 |  Portland
1165  Mia Nicastro              =  +0.56      167  |   +0.15 1365 |   +0.41 1076 |   +1.58 1268 |  Western Ill.
1166  Ally Hollifield           =  +0.55      190  |   -0.55 1994 |   +1.10  504 |   +6.36  963 |  Western Caro.
1167  Katie Donovan             =  +0.55      212  |   +0.56  958 |   -0.01 1536 |   +0.85 1342 |  Davidson
1168  Paige Kohler              =  +0.55      172  |   -0.40 1831 |   +0.95  602 |   +2.10 1234 |  Fairfield
1169  Cerina Rolle              =  +0.55      254  |   +1.02  642 |   -0.47 2043 |   -2.22 1588 |  FGCU
1170  Jaleesa Molina            =  +0.55      140  |   -0.44 1879 |   +0.98  580 |  +10.56  721 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Madison Roman             =  +0.55      234  |   +0.09 1414 |   +0.46 1033 |   +2.88 1187 |  UAlbany
1172  Sara Caetano              =  +0.55      168  |   +1.02  652 |   -0.47 2035 |   +5.46 1016 |  Bowling Green
1173  Olivia Olson              =  +0.54      209  |   +0.53  982 |   +0.01 1508 |   +1.81 1252 |  Marshall
1174  Jada Kendrick             =  +0.54      157  |   -0.50 1948 |   +1.04  536 |   +0.98 1328 |  Howard
1175  Madison Fitzgibbon        =  +0.54      208  |   +1.29  517 |   -0.75 2293 |   -0.77 1468 |  Milwaukee
1176  Jayda McNabb              =  +0.54      275  |   -0.32 1768 |   +0.87  662 |   +2.02 1238 |  Air Force
1177  Jayla Constant            =  +0.54      209  |   +0.40 1114 |   +0.14 1379 |   -1.97 1563 |  UNLV
1178  Karrington Asp            =  +0.54      199  |   +0.29 1205 |   +0.25 1257 |   -0.92 1479 |  North Dakota St.
1179  Tish Blackwood            =  +0.54       84  |   -0.31 1757 |   +0.85  674 |  +10.16  734 |  Austin Peay
1180  Rayne Wright              =  +0.53      151  |   +1.88  282 |   -1.35 2696 |   +9.40  776 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  De'Naya Rippey            =  +0.53      137  |   +0.82  782 |   -0.29 1849 |   +7.86  869 |  Duquesne
1182  Katie Reed                =  +0.53      127  |   +0.31 1176 |   +0.22 1287 |   +9.91  747 |  Murray St.
1183  Abbey Vallance            =  +0.53      125  |   -1.34 2639 |   +1.87  167 |   +5.26 1032 |  St. Thomas (MN)
1184  Marisa Chapman            =  +0.52      165  |   -0.42 1863 |   +0.95  605 |   +5.31 1030 |  Yale
1185  Jessica Ajayi             =  +0.52      134  |   +0.54  969 |   -0.02 1558 |   +8.02  854 |  San Diego
1186  Krystal Arnason           =  +0.52      190  |   -0.42 1855 |   +0.94  612 |   +2.25 1227 |  Idaho St.
1187  Mya Pauldo                =  +0.52      177  |   -1.03 2424 |   +1.54  268 |  +15.59  503 |  Rutgers
1188  Asya Lara Barnes          =  +0.51       71  |   +0.11 1399 |   +0.40 1086 |   -7.52 1950 |  Towson
1189  Chrysta Narcisse          =  +0.51      189  |   -0.46 1907 |   +0.97  590 |   +9.24  780 |  Southern Miss.
1190  Alayna Rocco              =  +0.51       99  |   +0.07 1433 |   +0.44 1040 |   +6.66  943 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Mary Amoateng             =  +0.51      307  |   +0.72  849 |   -0.21 1758 |   +3.31 1164 |  George Mason
1192  Kimmie Hicks              =  +0.51       94  |   +0.53  990 |   -0.02 1553 |  +11.97  649 |  UNCW
1193  McKayla Hosley            =  +0.51      129  |   +0.13 1387 |   +0.38 1112 |   -3.06 1646 |  Longwood
1194  Chelsea Bishop            =  +0.51      148  |   +0.61  920 |   -0.10 1648 |   +1.19 1308 |  UT Arlington
1195  Johlana Tatum             =  +0.51      112  |   -0.26 1713 |   +0.77  745 |   -4.17 1732 |  Grambling
1196  Monajah Ford              =  +0.51      199  |   -0.07 1541 |   +0.57  921 |   -0.87 1473 |  South Carolina St.
1197  Maria Burliga             =  +0.50      177  |   -0.52 1966 |   +1.02  545 |   +8.76  807 |  San Francisco
1198  Samara Morrow             =  +0.50      144  |   +1.53  411 |   -1.02 2516 |  +10.84  706 |  Abilene Christian
1199  Terrayah McCoy            =  +0.50      174  |   +1.41  456 |   -0.91 2424 |   -3.73 1691 |  East Texas A&M
1200  Julia Corsentino          =  +0.50      138  |   +1.61  376 |   -1.11 2569 |   -1.74 1545 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Diann Jackson             =  +0.50      126  |   +0.56  957 |   -0.06 1600 |   -3.61 1682 |  Buffalo
1202  Shakara McCline           =  +0.50      138  |   -0.25 1702 |   +0.74  767 |   +6.97  920 |  Southern Ill.
1203  Abigail Casper            =  +0.49      150  |   +0.38 1128 |   +0.11 1407 |   -1.07 1488 |  Holy Cross
1204  Avery Wagner              =  +0.49      190  |   +0.19 1314 |   +0.30 1203 |   -0.15 1418 |  Purdue Fort Wayne
1205  Talayah Walker            =  +0.49      259  |   +0.69  863 |   -0.20 1751 |   +2.91 1185 |  Georgia Tech
1206  Alice Veilleux            =  +0.49      231  |   +0.81  795 |   -0.32 1879 |   -3.99 1714 |  Bradley
1207  Kiara Croskey             =  +0.49      119  |   -0.42 1848 |   +0.91  628 |   +8.25  841 |  Austin Peay
1208  Jadeah Marshall           =  +0.49       97  |   -0.00 1483 |   +0.49  998 |   +1.33 1296 |  Buffalo
1209  Fanta Kone                =  +0.49      186  |   -0.49 1937 |   +0.98  586 |   +0.71 1351 |  Sam Houston
1210  Caroline Mullins          =  +0.49      110  |   +0.99  673 |   -0.50 2087 |   -1.45 1522 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Zuri Ransom               =  +0.49      153  |   -0.86 2293 |   +1.35  355 |   +4.38 1083 |  Western Mich.
1212  Hilary Fuller             =  +0.49      104  |   -0.26 1717 |   +0.75  761 |  +10.50  724 |  Oregon
1213  Sophie Hawkinson          =  +0.48      179  |   +0.68  878 |   -0.19 1742 |   -1.33 1514 |  North Dakota St.
1214  Lydia Ledford             =  +0.48      160  |   -1.35 2644 |   +1.83  176 |   +5.65 1004 |  Chattanooga
1215  Xai Whitfield             =  +0.48      161  |   -0.78 2219 |   +1.26  408 |   -1.46 1523 |  Middle Tenn.
1216  Izela Arenas              =  +0.48       74  |   -0.28 1729 |   +0.76  755 |  +16.04  491 |  SMU
1217  Chloe Oliver              =  +0.48      207  |   +0.56  954 |   -0.08 1631 |   +0.46 1368 |  Cleveland St.
1218  Hillary Dawson            =  +0.48      132  |   +0.22 1274 |   +0.26 1249 |   +9.93  744 |  Louisiana Tech
1219  Grace Nelson              =  +0.47      133  |   +0.10 1402 |   +0.37 1126 |  +11.66  667 |  Illinois St.
1220  Madisyn Jordan            =  +0.47       84  |   -0.06 1537 |   +0.54  958 |  +12.93  601 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Brooke Walker             =  +0.47       92  |   +0.40 1110 |   +0.07 1439 |  +13.22  584 |  Colorado
1222  Stella Mavuanga           =  +0.47      123  |   +0.34 1150 |   +0.13 1395 |   +6.21  971 |  Xavier
1223  Jelena Bulajic            =  +0.46      277  |   +0.81  797 |   -0.34 1911 |   +7.36  896 |  Purdue
1224  Shay Ijiwoye              =  +0.46      341  |   +0.74  837 |   -0.27 1828 |   -2.61 1608 |  Stanford
1225  Morgan Maldonado          =  +0.46      166  |   +0.45 1075 |   +0.01 1507 |   +6.82  932 |  Boise St.
1226  Imani Lester              =  +0.46      124  |   -0.81 2250 |   +1.27  397 |  +16.32  474 |  Rutgers
1227  Emmy Stout                =  +0.46      114  |   +0.19 1313 |   +0.26 1241 |   -2.99 1637 |  Liberty
1228  Milana Nenadic            =  +0.46      107  |   +1.13  590 |   -0.67 2227 |   +0.72 1350 |  Seattle U
1229  Antonicia Moultrie        =  +0.45      120  |   -0.07 1543 |   +0.53  969 |   -0.18 1420 |  Ohio
1230  Emma Haan                 =  +0.45      248  |   +1.39  470 |   -0.93 2447 |   +1.45 1281 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Mary Copple               =  +0.45       83  |   -0.89 2318 |   +1.34  360 |   -1.44 1521 |  Canisius
1232  Emmah McAmis              =  +0.45      200  |   +0.95  704 |   -0.50 2084 |   +2.68 1200 |  ETSU
1233  Aimee Michel              =  +0.45      253  |   +0.17 1334 |   +0.28 1225 |   +3.55 1145 |  New Mexico St.
1234  Nastja Claessens          =  +0.45      296  |   -0.11 1573 |   +0.56  930 |   +6.40  959 |  Kansas St.
1235  Grace O'Sullivan          =  +0.45      208  |   +1.25  538 |   -0.80 2344 |   +3.44 1151 |  Princeton
1236  Luna Ueda                 =  +0.44      211  |   +0.07 1434 |   +0.37 1118 |   +6.06  983 |  Eastern Ky.
1237  Aurora Almón              =  +0.44       96  |   -0.32 1762 |   +0.76  756 |   +9.89  749 |  Florida
1238  Brooklynn Renn            =  +0.44      154  |   +0.86  763 |   -0.42 1997 |   +3.91 1114 |  Kansas
1239  Teryn Gardner             =  +0.44      242  |   +2.13  212 |   -1.69 2816 |   +2.31 1224 |  Gonzaga
1240  Amit Arieli               =  +0.43      156  |   +0.93  715 |   -0.51 2094 |   -5.88 1845 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Tahys Da Silva            =  +0.42      219  |   -0.45 1893 |   +0.88  648 |   +7.96  860 |  Texas Tech
1242  Nicole Steiner            =  +0.42      116  |   +0.36 1139 |   +0.06 1444 |   +6.44  952 |  UC Santa Barbara
1243  Isabel Joao               =  +0.42      223  |   -0.44 1883 |   +0.86  663 |   +5.92  991 |  UTEP
1244  Destiny Thomas            =  +0.42       96  |   +1.25  536 |   -0.83 2361 |   +7.83  870 |  Murray St.
1245  Eva Hamlil                =  +0.42      150  |   +0.31 1182 |   +0.12 1402 |   +4.66 1065 |  New Mexico St.
1246  Simone Pelish             =  +0.42      103  |   +0.79  802 |   -0.37 1940 |   +1.96 1242 |  Villanova
1247  Emani Bennett             =  +0.42      237  |   +1.03  639 |   -0.61 2179 |   -5.05 1794 |  Kansas City
1248  Ave Odegard               =  +0.42       71  |   +0.80  799 |   -0.39 1954 |   +1.04 1324 |  Saint Mary's (CA)
1249  Kaitlyn Duhon             =  +0.41      191  |   +0.50 1014 |   -0.09 1636 |   +6.20  972 |  Auburn
1250  Holly Ensoll              =  +0.41       70  |   -0.39 1817 |   +0.80  715 |   +4.45 1079 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Ada Toribio               =  +0.41      262  |   +0.68  877 |   -0.27 1820 |   +7.75  873 |  VCU
1252  Angelina Pelayo           =  +0.41      108  |   -0.13 1583 |   +0.54  954 |   -4.72 1768 |  Wofford
1253  Miyah Brown               =  +0.41      230  |   +0.50 1016 |   -0.09 1639 |   +7.60  883 |  UIC
1254  Greta Ramon               =  +0.40       76  |   -0.18 1632 |   +0.58  911 |   -9.60 2094 |  North Ala.
1255  Caitie Gingras            =  +0.40       93  |   +1.13  591 |   -0.73 2274 |   -1.76 1547 |  Eastern Wash.
1256  Harissoum Coulibaly       =  +0.40      145  |   +0.88  751 |   -0.48 2047 |  +12.99  598 |  Tennessee
1257  Alyssa Koerkenmeier       =  +0.40      219  |   -0.18 1633 |   +0.58  918 |   +4.23 1089 |  Saint Louis
1258  Kyara Champagne           =  +0.40      108  |   +0.81  792 |   -0.41 1983 |  -10.34 2130 |  Chicago St.
1259  Ashley Redd               =  +0.40      162  |   -0.76 2199 |   +1.16  464 |   +1.01 1326 |  Binghamton
1260  Jada Williams             =  +0.40       91  |   +0.91  730 |   -0.51 2095 |   -0.88 1474 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Beautiful Waheed          =  +0.40      152  |   -0.75 2192 |   +1.15  468 |  +11.21  690 |  Arkansas
1262  Jim'Miyah Branton         =  +0.39      103  |   -0.76 2203 |   +1.16  460 |   +8.03  853 |  Austin Peay
1263  Zeryhia Aokuso            =  +0.39      184  |   +0.58  942 |   -0.18 1734 |   +3.45 1150 |  Gonzaga
1264  Summah Hanson             =  +0.39      117  |   -0.21 1668 |   +0.60  891 |   +4.13 1094 |  UC Irvine
1265  Oshauna Holland           =  +0.39      200  |   +1.41  454 |   -1.03 2518 |   +8.56  820 |  Wake Forest
1266  Taliyah Parker            =  +0.39       89  |   -0.38 1806 |   +0.77  744 |   +6.43  953 |  Florida
1267  Audrey Shindelar          =  +0.39      176  |   +0.72  854 |   -0.33 1895 |   -0.91 1477 |  South Dakota St.
1268  Alyse Aby                 =  +0.38      123  |   +0.40 1113 |   -0.01 1548 |   -1.03 1486 |  Eastern Wash.
1269  Grace Galbavy             =  +0.38      163  |   -1.45 2695 |   +1.83  175 |   +9.95  743 |  Wake Forest
1270  Opal Bird                 =  +0.38      220  |   -0.07 1546 |   +0.46 1031 |   +8.40  830 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kimora Jenkins            =  +0.38       93  |   +0.62  916 |   -0.24 1789 |   -0.65 1455 |  Mercer
1272  Caitlin Staley            =  +0.38      103  |   +0.98  677 |   -0.61 2177 |  +25.71  240 |  Alabama
1273  Kyraha Parnell            =  +0.38      124  |   +0.42 1095 |   -0.05 1583 |   +7.08  915 |  Furman
1274  Tatum Woodson             =  +0.38      150  |   -0.50 1953 |   +0.88  646 |   -8.72 2029 |  Belmont
1275  Hailee Swain              =  +0.37      356  |   +0.21 1283 |   +0.16 1358 |   -3.01 1639 |  Stanford
1276  Joanie Quinn              =  +0.37      180  |   +0.53  985 |   -0.16 1708 |   -5.07 1797 |  La Salle
1277  Adrianna Gonzalez         =  +0.37      213  |   +0.85  769 |   -0.48 2049 |   -0.93 1480 |  Iona
1278  Sydney Huber              =  +0.37      190  |   +1.96  254 |   -1.60 2786 |   +6.43  954 |  Murray St.
1279  Kayleigh Heckel           =  +0.36       84  |   -0.28 1734 |   +0.65  844 |   +2.51 1207 |  UConn
1280  Mackenzie Chatfield       =  +0.36      223  |   +0.90  743 |   -0.53 2113 |   -5.73 1839 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Amanda Ajobiewe           =  +0.36      197  |   -0.04 1514 |   +0.40 1089 |   +3.64 1135 |  Georgetown
1282  Taryn Campbell            =  +0.36      181  |   +0.45 1076 |   -0.09 1633 |   -3.91 1704 |  Central Conn. St.
1283  McKynnlie Dalan           =  +0.36      148  |   -0.21 1661 |   +0.57  925 |   +3.04 1173 |  Gonzaga
1284  Alexis Hess               =  +0.36       90  |   -0.36 1793 |   +0.72  783 |   +8.40  828 |  Sacramento St.
1285  Rose Azmoudeh             =  +0.35      174  |   +0.35 1144 |   -0.00 1528 |   -1.38 1517 |  Boston U.
1286  Chloe Vasquez             =  +0.35      224  |   +0.14 1368 |   +0.20 1306 |   -2.25 1590 |  Iona
1287  Raiane Dos Santos         =  +0.35      106  |   +0.17 1335 |   +0.17 1342 |   +5.64 1005 |  Stony Brook
1288  Ava Persichetti           =  +0.34      265  |   +1.46  436 |   -1.12 2574 |   +9.51  768 |  Richmond
1289  Johanna Flores            =  +0.34      152  |   +0.39 1119 |   -0.05 1588 |   -4.06 1722 |  Iona
1290  Mya Wardle                =  +0.33      270  |   -0.66 2095 |   +0.99  575 |   -3.97 1712 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Stephie Salumu            =  +0.33      149  |   -0.49 1945 |   +0.83  693 |   -9.43 2077 |  Northwestern St.
1292  Erin Sellers              =  +0.33      118  |   +0.14 1373 |   +0.19 1329 |   -0.60 1452 |  Seattle U
1293  Aicha Bah                 =  +0.33      125  |   +0.09 1409 |   +0.23 1278 |   -4.73 1769 |  Washington St.
1294  Marta Forsline            =  +0.33      217  |   +0.48 1044 |   -0.15 1703 |   +1.49 1277 |  UC Davis
1295  Drew Jordon               =  +0.32      106  |   -0.75 2188 |   +1.07  520 |   -2.37 1598 |  New Mexico
1296  Eanae Dagons              =  +0.32      152  |   -0.40 1832 |   +0.72  784 |   +6.66  944 |  Indiana St.
1297  Reese Zemitis             =  +0.32      260  |   +0.72  855 |   -0.40 1974 |   +1.11 1319 |  Bucknell
1298  Bella Pucci               =  +0.31      318  |   -0.25 1701 |   +0.56  932 |   -0.20 1423 |  Binghamton
1299  Caitlyn Kramer            =  +0.31      213  |   +0.55  964 |   -0.24 1796 |   -2.11 1578 |  Brown
1300  ZaRihanna Rudolph         =  +0.31      131  |   +1.01  653 |   -0.70 2249 |   -3.05 1644 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Olivia Shaughnessy        =  +0.31       93  |   -0.41 1836 |   +0.72  790 |   +7.69  879 |  Loyola Maryland
1302  Rory Conboy               =  +0.31       72  |   -0.18 1639 |   +0.49 1000 |   +1.11 1318 |  SIUE
1303  Mia James                 =  +0.31      170  |   +0.25 1245 |   +0.05 1464 |   -3.61 1679 |  Col. of Charleston
1304  Megan Hollingsworth       =  +0.30      236  |   -0.67 2111 |   +0.97  589 |   +3.54 1147 |  Boston College
1305  Jeriyah Baines            =  +0.30       86  |   +0.49 1037 |   -0.18 1738 |   -5.18 1805 |  East Texas A&M
1306  Angela Carroll            =  +0.30      148  |   +0.07 1435 |   +0.24 1275 |   +1.44 1283 |  Arkansas St.
1307  Mahli Abdouch             =  +0.30      210  |   +0.82  788 |   -0.52 2102 |   -1.52 1528 |  South Dakota St.
1308  Mackenzie Wright-Rawls    =  +0.30      156  |   -0.69 2139 |   +0.99  573 |   +6.09  980 |  NJIT
1309  Madison Eddings           =  +0.30      117  |   +0.25 1252 |   +0.05 1467 |   -6.76 1910 |  Jackson St.
1310  Trinity Rowe              =  +0.30      167  |   +0.82  789 |   -0.52 2106 |   -0.73 1462 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  SaBreya Monsanto          =  +0.30      126  |   -1.15 2515 |   +1.44  314 |   +1.30 1297 |  ETSU
1312  Cail Jahnke               =  +0.30       71  |   +0.10 1404 |   +0.19 1316 |  +14.70  533 |  Colorado
1313  Jade Jones                =  +0.30      189  |   -0.45 1898 |   +0.75  764 |   +1.11 1317 |  Cincinnati
1314  Xiao Zhang                =  +0.29      119  |   +0.52  999 |   -0.23 1773 |   +9.86  750 |  Iowa St.
1315  Madison Lepley            =  +0.29      123  |   +0.10 1407 |   +0.20 1310 |   -2.10 1577 |  Purdue Fort Wayne
1316  Avery Mier                =  +0.29       91  |   -0.67 2105 |   +0.96  597 |   -1.78 1552 |  Central Ark.
1317  Kayla Washington          =  +0.29       78  |   +0.83  779 |   -0.53 2114 |   -5.10 1799 |  Longwood
1318  Kirstine Munk             =  +0.29      160  |   -0.03 1507 |   +0.32 1173 |   -7.94 1981 |  Portland St.
1319  Anaiah Jenkins            =  +0.29       87  |   -0.46 1909 |   +0.75  760 |   -3.50 1672 |  Radford
1320  Kamille Brown             =  +0.29      141  |   +0.61  922 |   -0.32 1883 |   -1.67 1541 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Aubrie Kierscht           =  +0.29       94  |   -0.95 2353 |   +1.24  427 |   +0.96 1332 |  USC Upstate
1322  Kaemyn Bekemeier          =  +0.28      225  |   -0.49 1935 |   +0.77  738 |   +5.36 1025 |  Missouri St.
1323  Makiah Asidanya           =  +0.28       92  |   -0.76 2200 |   +1.04  533 |   +2.34 1220 |  UC Irvine
1324  Jayla McClinton           =  +0.28       86  |   +0.57  944 |   -0.29 1848 |   -0.40 1433 |  SIUE
1325  Ja'naya Meyers            =  +0.28      111  |   +0.19 1308 |   +0.08 1428 |  -18.42 2528 |  Morgan St.
1326  Jahda Denis               =  +0.28      284  |   +0.87  761 |   -0.59 2160 |   +3.34 1161 |  Saint Louis
1327  Tierney Kelsey            =  +0.27      186  |   +0.64  906 |   -0.37 1929 |   +5.59 1008 |  Memphis
1328  Nevaeh Lucious            =  +0.27      135  |   -0.49 1943 |   +0.77  743 |   +5.00 1047 |  Missouri St.
1329  Mia Mancini               =  +0.27      232  |   -0.16 1615 |   +0.43 1052 |   +5.45 1019 |  Bryant
1330  Cha Gardner               =  +0.27       73  |   -0.21 1666 |   +0.48 1008 |   -7.23 1935 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Yanniah Boyd              =  +0.27      279  |   +0.77  816 |   -0.50 2082 |   -0.76 1467 |  Binghamton
1332  Stacy Chovino             =  +0.27      212  |   -0.28 1727 |   +0.55  943 |   +3.42 1154 |  New Mexico St.
1333  Nina Horvath              =  +0.26      100  |   -0.46 1910 |   +0.72  782 |   -0.46 1441 |  East Texas A&M
1334  Caia Rose                 =  +0.26      139  |   -0.02 1501 |   +0.29 1217 |  +11.78  661 |  Wisconsin
1335  Elyn Bowers               =  +0.26      173  |   +0.81  796 |   -0.55 2129 |   -2.08 1576 |  Eastern Wash.
1336  Ruke Ogbevire             =  +0.26       80  |   +0.41 1104 |   -0.16 1706 |   +1.90 1246 |  Sam Houston
1337  Keiara Curtis             =  +0.25      100  |   +0.34 1155 |   -0.08 1627 |   -2.45 1600 |  New Mexico
1338  Kya Smith                 =  +0.25      210  |   -0.01 1490 |   +0.26 1244 |   +2.83 1191 |  Army West Point
1339  Sofia Munoz               =  +0.25      101  |   +1.00  667 |   -0.74 2290 |   +8.75  808 |  Georgia Tech
1340  Olivia Rodrigues          =  +0.25      169  |   -0.30 1750 |   +0.56  933 |   -0.84 1472 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Madison Howard            =  +0.25      119  |   +0.07 1437 |   +0.19 1331 |   +8.72  811 |  Syracuse
1342  Laniah Davis              =  +0.25       95  |   -0.23 1686 |   +0.48 1007 |   -2.28 1592 |  NIU
1343  Constanza Aravena         =  +0.25      102  |   -0.42 1854 |   +0.67  831 |   -6.43 1878 |  Valparaiso
1344  Maya Chocano              =  +0.25      108  |   -0.81 2252 |   +1.06  526 |   +1.41 1287 |  Arkansas St.
1345  Maayan Cohen              =  +0.25      138  |   +0.05 1443 |   +0.19 1321 |   +2.85 1189 |  Middle Tenn.
1346  Tamia Watkins             =  +0.24      194  |   +0.44 1082 |   -0.20 1752 |   -0.15 1419 |  Elon
1347  Emerie Bohanon            =  +0.24       74  |   +0.48 1048 |   -0.24 1790 |   +3.34 1162 |  Central Ark.
1348  Shamira Morton            =  +0.24      128  |   +1.41  455 |   -1.17 2606 |   -1.60 1533 |  Seton Hall
1349  Maxine Sutisna            =  +0.24       76  |   +1.05  632 |   -0.81 2349 |   -2.15 1582 |  Cal St. Fullerton
1350  Lamiracle Lebon           =  +0.24      120  |   -0.20 1650 |   +0.43 1056 |   -7.94 1982 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jing Xuan Zheng           =  +0.23      204  |   -0.46 1912 |   +0.70  804 |   -9.73 2103 |  Tennessee St.
1352  Dayana Mendes             =  +0.23      122  |   +0.57  949 |   -0.34 1902 |  +20.01  370 |  Miami (FL)
1353  Lanaijha Johnson          =  +0.23      130  |   -0.17 1629 |   +0.41 1083 |   +0.83 1346 |  Sam Houston
1354  Yana Karamfilova          =  +0.23      129  |   -0.41 1842 |   +0.64  846 |   -7.92 1979 |  Pacific
1355  Ava Zediker               =  +0.23      263  |   +0.30 1190 |   -0.07 1617 |   -0.38 1431 |  Creighton
1356  Kirston Verhulst          =  +0.23      223  |   -0.18 1636 |   +0.41 1079 |   -1.56 1532 |  Middle Tenn.
1357  Bailey Flavell            =  +0.23      304  |   +0.17 1333 |   +0.05 1463 |   -5.37 1816 |  Hawaii
1358  Grace Booth               =  +0.22      180  |   -0.17 1627 |   +0.40 1098 |   -3.04 1642 |  USC Upstate
1359  Kyndal Graham             =  +0.22      100  |   -0.29 1737 |   +0.51  982 |   +9.21  785 |  North Texas
1360  Aryelle Stevens           =  +0.22      132  |   +0.59  933 |   -0.37 1938 |   -8.99 2047 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Autumn McCall             =  +0.22      100  |   +0.07 1436 |   +0.15 1369 |   +6.18  973 |  St. Thomas (MN)
1362  Peyton White              =  +0.22       91  |   -0.45 1887 |   +0.67  833 |   -4.52 1757 |  Towson
1363  Lev Feiman                =  +0.22      165  |   +0.61  924 |   -0.39 1966 |   +1.48 1278 |  UC San Diego
1364  Torri James               =  +0.21      130  |   +0.93  719 |   -0.72 2261 |   -1.23 1504 |  Western Ky.
1365  Elle Blatchford           =  +0.21      152  |   +0.17 1332 |   +0.04 1486 |   +0.71 1352 |  North Florida
1366  CJ Latta                  =  +0.21      115  |   +0.68  871 |   -0.48 2044 |   +6.60  947 |  Boise St.
1367  Shariah Gailes            =  +0.21      163  |   +1.43  448 |   -1.22 2638 |   -4.40 1749 |  Canisius
1368  Dora Kastl                =  +0.21       96  |   +0.24 1264 |   -0.03 1564 |   +5.07 1040 |  Yale
1369  Averi Aaron               =  +0.20      204  |   +0.08 1421 |   +0.12 1398 |   +7.22  907 |  Purdue
1370  Hayden Hearst             =  +0.20       74  |   +0.45 1073 |   -0.25 1803 |  +16.04  490 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Idara Udo                 =  +0.20      167  |   -0.30 1749 |   +0.51  985 |   +1.68 1262 |  UTSA
1372  Maya Linton               =  +0.20       91  |   +0.27 1224 |   -0.07 1611 |   +2.99 1180 |  UTSA
1373  Jordyn DeVaughn           =  +0.20      274  |   +0.19 1319 |   +0.01 1509 |   +1.36 1291 |  Air Force
1374  Jestiny Dixon             =  +0.20      118  |   -0.49 1936 |   +0.69  813 |  -19.55 2586 |  Southern U.
1375  Gabby White               =  +0.20      152  |   +0.24 1256 |   -0.05 1584 |   +9.63  762 |  North Carolina
1376  Samantha Serrano          =  +0.19      135  |   -0.81 2243 |   +1.00  566 |   -5.41 1819 |  East Texas A&M
1377  Maeve McErlane            =  +0.19       75  |   +0.22 1270 |   -0.03 1567 |  +11.80  659 |  Colorado
1378  Erica Carr                =  +0.19      136  |   -0.05 1530 |   +0.24 1264 |  -10.06 2120 |  Northwestern St.
1379  Ines Bettencourt          =  +0.18      243  |   -0.50 1954 |   +0.69  814 |   +1.53 1273 |  Gonzaga
1380  Braxcynn Baker            =  +0.18      216  |   -0.23 1687 |   +0.42 1066 |   +4.18 1092 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Sienna Papanastasiou-Thom =  +0.18      212  |   +1.23  551 |   -1.05 2531 |   +1.12 1316 |  Vermont
1382  Brianna Byars             =  +0.18      293  |   +0.90  735 |   -0.72 2270 |   +1.35 1294 |  Georgetown
1383  Chauncey Andersen         =  +0.18      124  |   -0.10 1565 |   +0.28 1223 |   +5.12 1038 |  UC Santa Barbara
1384  Laine McGurk              =  +0.18      222  |   -0.14 1586 |   +0.31 1190 |   -1.36 1516 |  Drexel
1385  Payton Muma               =  +0.18      144  |   +0.78  812 |   -0.60 2168 |   -6.68 1899 |  Wyoming
1386  Bailey Timmons            =  +0.17      191  |   -0.56 1999 |   +0.73  779 |   -0.60 1449 |  Louisiana
1387  Eleonora Villa            =  +0.17      235  |   -0.37 1798 |   +0.54  953 |   -6.73 1909 |  Washington St.
1388  Ashley Garner             =  +0.17      130  |   -0.59 2035 |   +0.76  749 |   +1.66 1263 |  UAB
1389  Hannah Coons              =  +0.17      102  |   +1.47  430 |   -1.30 2678 |  -10.60 2139 |  Oral Roberts
1390  Valerie Norwood           =  +0.17       88  |   -0.20 1652 |   +0.36 1135 |   -2.82 1623 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Dorja Zaja                =  +0.16       74  |   -0.15 1601 |   +0.31 1186 |  +10.64  718 |  Wisconsin
1392  MADDIE.LEACH              =  +0.16      119  |   -0.33 1773 |   +0.50  990 |   +7.08  916 |  James Madison
1393  Cori Allen                =  +0.16      113  |   +0.50 1015 |   -0.34 1905 |   -4.36 1747 |  Dayton
1394  Olivia Medford            =  +0.16      178  |   -0.70 2147 |   +0.86  667 |   -7.95 1983 |  Tarleton St.
1395  Alli Zajac                =  +0.16       91  |   +0.91  734 |   -0.75 2292 |  -17.62 2496 |  Eastern Mich.
1396  Reagan Hurst              =  +0.16      127  |   +0.80  800 |   -0.64 2200 |   -1.81 1553 |  Massachusetts
1397  Izzy McPherson            =  +0.16      223  |   -0.26 1712 |   +0.42 1063 |   +3.71 1130 |  Chattanooga
1398  Alexandra Eschmeyer       =  +0.16      273  |   -0.01 1492 |   +0.17 1350 |   -3.26 1653 |  Stanford
1399  Jasmine Timmerson         =  +0.16      104  |   -0.47 1918 |   +0.63  856 |   +6.01  987 |  Davidson
1400  Chloe Dix                 =  +0.15      109  |   +0.21 1288 |   -0.06 1592 |   -4.00 1716 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Hope Counts               =  +0.15      136  |   +0.29 1207 |   -0.13 1679 |   -8.58 2024 |  Lipscomb
1402  Emma Zuniga               =  +0.15      182  |   +0.99  670 |   -0.84 2373 |   -7.48 1949 |  Portland St.
1403  Jasmynne Gibson           =  +0.15      193  |   +0.19 1316 |   -0.04 1575 |   +7.68  881 |  UCF
1404  Keandra Koorits           =  +0.15      113  |   +0.44 1081 |   -0.29 1850 |   -0.79 1469 |  Pepperdine
1405  Mackenzie Shivers         =  +0.15      104  |   +0.01 1475 |   +0.14 1385 |   +7.12  912 |  Oregon St.
1406  Keira Hudson              =  +0.15      139  |   -0.80 2235 |   +0.94  610 |   -2.85 1624 |  USC Upstate
1407  Leah West                 =  +0.14       75  |   +0.74  831 |   -0.60 2166 |   -9.57 2091 |  Belmont
1408  Rylie Hite                =  +0.14      109  |   +0.96  690 |   -0.82 2354 |   -2.98 1636 |  East Carolina
1409  Nilah Rivera              =  +0.14       76  |   -0.39 1818 |   +0.53  966 |   -4.97 1789 |  Hampton
1410  Ava Raymond               =  +0.14      187  |   +0.04 1452 |   +0.10 1419 |   +1.23 1305 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Akeelah Lafleur           =  +0.14       75  |   -0.77 2205 |   +0.91  629 |   -4.46 1753 |  Towson
1412  Sanai Tyler               =  +0.14       71  |   -0.24 1694 |   +0.38 1115 |   +7.35  898 |  Monmouth
1413  Peris Smith               =  +0.13      118  |   -0.73 2177 |   +0.87  660 |   -6.60 1891 |  Campbell
1414  Janie Bachmann            =  +0.13      219  |   -0.39 1819 |   +0.52  974 |   -4.05 1719 |  Holy Cross
1415  Savannah Stricker         =  +0.13      111  |   -0.01 1495 |   +0.15 1375 |   -1.86 1557 |  New Mexico
1416  Grace Foster              =  +0.13      162  |   +0.19 1317 |   -0.06 1598 |   +6.00  988 |  Boise St.
1417  Caylee Simpson            =  +0.13      115  |   -0.67 2104 |   +0.79  722 |  -11.85 2205 |  Alabama St.
1418  McKenna Johnson           =  +0.13      167  |   +1.02  649 |   -0.89 2410 |   -1.19 1502 |  Green Bay
1419  Carol Silva               =  +0.13      183  |   -0.15 1599 |   +0.27 1232 |   +4.97 1049 |  Bowling Green
1420  Nyla McFadden             =  +0.12      189  |   -0.00 1485 |   +0.13 1390 |   +7.29  900 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Daria Shishkina           =  +0.12      217  |   -0.18 1631 |   +0.30 1208 |   +0.90 1338 |  UAlbany
1422  Dakota Nap                =  +0.12       85  |   -0.03 1509 |   +0.15 1370 |   +3.79 1124 |  Weber St.
1423  Gia Vukona                =  +0.12       84  |   -0.68 2122 |   +0.80  717 |   -2.50 1604 |  Idaho St.
1424  Kenleigh Woods            =  +0.12      209  |   -0.81 2246 |   +0.93  622 |   +4.56 1073 |  Eastern Ky.
1425  Diamond Watters           =  +0.12      118  |   +0.17 1339 |   -0.05 1587 |   -5.17 1803 |  Towson
1426  Kaylee Yarbrough          =  +0.12      189  |   -0.43 1865 |   +0.54  947 |  -10.40 2134 |  Samford
1427  Imani Daniel              =  +0.11      205  |   -0.17 1625 |   +0.28 1219 |   -1.01 1485 |  Louisiana
1428  Joniyah Bland-Fitzpatrick =  +0.11      162  |   -0.27 1723 |   +0.39 1107 |   +4.65 1066 |  Bowling Green
1429  Kennedy Henry             =  +0.11      256  |   +1.33  496 |   -1.22 2634 |   -3.13 1649 |  Villanova
1430  Laura Hauge               =  +0.11      121  |   +0.13 1384 |   -0.02 1557 |   +4.22 1090 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Ines Zounia               =  +0.11      117  |   +0.49 1041 |   -0.38 1945 |   +1.70 1260 |  Grand Canyon
1432  Kennedy Hall              =  +0.10       79  |   -0.48 1926 |   +0.58  908 |   -5.94 1850 |  Hampton
1433  Aubrey Hishaw             =  +0.10      152  |   +0.24 1262 |   -0.14 1681 |  -11.67 2197 |  Oral Roberts
1434  Giana Hoddinott           =  +0.10      151  |   -0.52 1961 |   +0.62  876 |   -1.23 1506 |  Rider
1435  Sania Richardson          =  +0.10      208  |   -0.84 2278 |   +0.94  611 |   +5.59 1009 |  Auburn
1436  Alena Fusetti             =  +0.10      143  |   -0.05 1523 |   +0.15 1373 |   -5.43 1821 |  Mercyhurst
1437  Daisia Mitchell           =  +0.10      185  |   -0.93 2340 |   +1.03  544 |   +2.38 1216 |  App State
1438  Danae Powell              =  +0.10      162  |   -1.26 2584 |   +1.36  345 |   +8.95  797 |  LMU (CA)
1439  Sadie Sin                 =  +0.10      165  |   +0.59  935 |   -0.49 2071 |   +0.01 1408 |  UC San Diego
1440  Alana Rouser              =  +0.09      125  |   +0.28 1216 |   -0.18 1726 |   -2.90 1627 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Trynce Taylor             =  +0.09      136  |   -0.95 2357 |   +1.05  531 |   +5.39 1023 |  James Madison
1442  Finley van Bree           =  +0.09       77  |   -0.08 1555 |   +0.17 1341 |   +3.36 1159 |  Western Caro.
1443  Tristan Rickenbacker      =  +0.09      132  |   +0.04 1456 |   +0.05 1462 |   -2.15 1583 |  East Carolina
1444  Elise Hill                =  +0.09      125  |   -0.43 1870 |   +0.52  977 |   +7.20  909 |  SMU
1445  Ni'Kiah Chesterfield      =  +0.09      133  |   +0.45 1079 |   -0.36 1920 |   +3.61 1139 |  Marshall
1446  Logan Luebbers Palmer     =  +0.09      125  |   -0.38 1809 |   +0.47 1026 |   -4.88 1784 |  Radford
1447  Karis Thomas              =  +0.08      165  |   +0.08 1422 |   +0.00 1517 |   -1.63 1534 |  Purdue Fort Wayne
1448  E'Zaria Adams             =  +0.08      116  |   +0.34 1149 |   -0.26 1816 |   -1.66 1540 |  IU Indy
1449  Kiyoko Proctor            =  +0.08      184  |   +0.04 1460 |   +0.05 1474 |   -0.42 1435 |  SIUE
1450  Cherie Spencer            =  +0.08      160  |   +0.14 1375 |   -0.06 1599 |   +8.29  837 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Ema Rychtecka             =  +0.08      154  |   +0.95  705 |   -0.87 2393 |   -2.61 1609 |  Delaware
1452  Sa'Mahn Johnson           =  +0.08      140  |   +0.90  737 |   -0.82 2356 |   -3.75 1693 |  NIU
1453  Peyton Hoblock            =  +0.07       86  |   -0.21 1663 |   +0.28 1222 |   +4.43 1081 |  Dartmouth
1454  Sophi Hutchison           =  +0.07       78  |   -0.95 2359 |   +1.03  543 |   -3.09 1647 |  La Salle
1455  Lanelle Wright            =  +0.07      140  |   +0.01 1473 |   +0.06 1453 |   +0.73 1349 |  Grand Canyon
1456  Caitlin Frost             =  +0.07      125  |   -0.24 1693 |   +0.31 1184 |   +6.17  974 |  Stony Brook
1457  Karolina Padilla          =  +0.07       79  |   -0.51 1958 |   +0.58  914 |  -15.10 2361 |  Denver
1458  Faith Walker              =  +0.07      145  |   +0.67  882 |   -0.60 2167 |   -6.88 1916 |  Ball St.
1459  Kayla Lorenz              =  +0.07      162  |   +0.18 1325 |   -0.11 1661 |   -9.02 2053 |  San Jose St.
1460  Gina Nikola Pirjak        =  +0.07      152  |   -0.67 2116 |   +0.74  768 |  +12.46  626 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Mya Moore                 =  +0.07       90  |   -0.95 2351 |   +1.01  556 |   +4.72 1060 |  Xavier
1462  AVERY.HURST               =  +0.07      171  |   +0.63  910 |   -0.56 2137 |   -9.38 2072 |  Kansas City
1463  Tyana Walker              =  +0.07      198  |   -0.41 1840 |   +0.48 1016 |   +0.59 1358 |  Elon
1464  Talasia Thomas            =  +0.06      128  |   +0.52  993 |   -0.46 2031 |   -6.01 1855 |  Kansas City
1465  Nevaeh Caffey             =  +0.06      292  |   +0.85  767 |   -0.79 2326 |   +8.37  833 |  Missouri
1466  AISSATOU.KEITA            =  +0.06       79  |   -0.39 1827 |   +0.45 1037 |   +3.57 1143 |  New Mexico St.
1467  Elizabeth Abiara          =  +0.05      135  |   +0.52 1001 |   -0.46 2032 |   +6.02  986 |  Sacramento St.
1468  Emily Bratton             =  +0.05      138  |   +0.33 1156 |   -0.28 1833 |   -1.24 1507 |  Marshall
1469  Sarah Deng                =  +0.05      145  |   -0.78 2224 |   +0.84  684 |   +7.51  891 |  LMU (CA)
1470  Ritorya Tamilo            =  +0.05      264  |   -0.17 1628 |   +0.22 1288 |   -6.05 1858 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Allison Schwertner        =  +0.05      131  |   +0.47 1058 |   -0.42 1994 |   -1.56 1530 |  Boston U.
1472  Mearah Whitehead          =  +0.05      215  |   +0.52 1005 |   -0.47 2038 |   -8.96 2044 |  Wofford
1473  Abby Jegede               =  +0.04      152  |   -0.87 2299 |   +0.91  626 |   -2.33 1594 |  Col. of Charleston
1474  Juliana Rodger            =  +0.04       99  |   +1.27  524 |   -1.23 2645 |   -5.65 1834 |  Morehead St.
1475  D'Myjah Bolds             =  +0.04      242  |   +0.64  904 |   -0.61 2171 |   +3.00 1178 |  Saint Louis
1476  Marya Hudgins             =  +0.03       85  |   -0.21 1662 |   +0.24 1267 |  +10.61  719 |  West Virginia
1477  Meghan Murray             =  +0.03      159  |   +0.77  821 |   -0.73 2283 |   +3.56 1144 |  Robert Morris
1478  Ari Woodard               =  +0.03      183  |   +1.15  580 |   -1.12 2579 |   -0.31 1429 |  Seton Hall
1479  Saniya Jackson            =  +0.03      154  |   +1.02  643 |   -1.00 2496 |  -13.67 2286 |  Troy
1480  Sarah Miller              =  +0.03      115  |   -0.68 2131 |   +0.71  795 |   +1.37 1290 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Claudia Clement Marsan    =  +0.02       70  |   +0.17 1337 |   -0.15 1697 |   -2.35 1595 |  Marist
1482  Liz Freihofer             =  +0.02      240  |   -0.74 2184 |   +0.77  748 |   +4.47 1078 |  Eastern Ky.
1483  Shirel Nahum              =  +0.02      143  |   +0.52 1008 |   -0.49 2073 |   +1.79 1254 |  UC Irvine
1484  Jayla Hearp               =  +0.02      152  |   +0.19 1318 |   -0.17 1714 |   -1.87 1558 |  East Carolina
1485  Anna Gooden               =  +0.02      160  |   +0.31 1178 |   -0.29 1846 |   +3.80 1121 |  Kansas
1486  Molly Ladwig              =  +0.02      106  |   -0.33 1770 |   +0.35 1155 |   +1.08 1322 |  Arizona
1487  Pien Steenbergen          =  +0.02      124  |   -0.25 1708 |   +0.27 1234 |  +10.06  736 |  Texas A&M
1488  Kyra Bruyndoncx           =  +0.01      184  |   +0.47 1051 |   -0.46 2028 |   +0.08 1397 |  Davidson
1489  Aniss Tagayi              =  +0.01      166  |   +0.50 1019 |   -0.49 2059 |   -7.35 1944 |  Ball St.
1490  Cloe Vecina               =  +0.01      199  |   +0.25 1248 |   -0.24 1787 |   +3.14 1169 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Elizaveta Filchagina      =  +0.01       77  |   +0.95  707 |   -0.94 2451 |   -5.66 1835 |  Washington St.
1492  Laura Silva               =  +0.01      156  |   -0.69 2138 |   +0.70  798 |   -7.12 1927 |  Winthrop
1493  NaTallia Urlacher         =  +0.01      172  |   -0.58 2022 |   +0.59  896 |   -5.48 1826 |  Saint Mary's (CA)
1494  Emma Briggs               =  +0.01      179  |   -0.40 1830 |   +0.41 1071 |   +4.53 1076 |  Furman
1495  Kaiya Rain Tucker         =  +0.01      263  |   -0.15 1597 |   +0.16 1364 |   +0.26 1388 |  Siena
1496  Nayli Padilla             =  +0.01      196  |   -0.27 1721 |   +0.28 1226 |   +2.21 1229 |  San Diego St.
1497  Marta Fernandez           =  +0.01      131  |   +0.24 1255 |   -0.23 1782 |   -2.96 1631 |  Cincinnati
1498  Grace Minihane            =  +0.01       70  |   +0.09 1415 |   -0.08 1628 |   -6.69 1903 |  Navy
1499  Seleh Harmon              =  +0.01      154  |   +0.50 1023 |   -0.49 2068 |   -0.71 1461 |  Pepperdine
1500  Elli Guiney               =  +0.00      205  |   -0.78 2215 |   +0.78  731 |   -1.40 1519 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Silvia Gonzalez           =  +0.00      157  |   +0.47 1050 |   -0.47 2037 |   -0.11 1412 |  Cleveland St.
1502  Morgan Matthews           =  +0.00      193  |   +0.26 1230 |   -0.26 1813 |   +2.30 1225 |  Northeastern
1503  Brooklyn Hall             =  +0.00      165  |   +0.42 1100 |   -0.42 1987 |   +1.71 1259 |  Marquette
1504  Makenzie Luehring         =  +0.00      163  |   +0.83  775 |   -0.83 2362 |   -9.80 2108 |  Oakland
1505  Audrey Annee              =  +0.00       85  |   -0.62 2058 |   +0.62  868 |   +3.38 1158 |  Army West Point
1506  T'yana Todd               =  +0.00      204  |   +0.52 1000 |   -0.52 2103 |   +0.03 1402 |  Grand Canyon
1507  Carla Viegas              =  -0.00      229  |   +0.26 1232 |   -0.26 1815 |   +2.74 1199 |  Duquesne
1508  Madison Carlton           =  -0.00      133  |   +0.45 1080 |   -0.45 2023 |  +12.04  644 |  Houston
1509  Alayna Kraus              =  -0.00      149  |   -0.06 1536 |   +0.06 1452 |   +2.68 1201 |  San Diego St.
1510  Sydney White              =  -0.00      133  |   -0.12 1580 |   +0.12 1400 |   +1.78 1256 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Mia Bergstrom             =  -0.00      240  |   +0.21 1279 |   -0.22 1766 |   +2.81 1192 |  Saint Louis
1512  Takeira Ramey             =  -0.01      105  |   -0.59 2034 |   +0.59  904 |   -0.13 1415 |  Loyola Maryland
1513  Avery Cooper              =  -0.01       74  |   +0.54  971 |   -0.55 2125 |   -1.09 1491 |  Creighton
1514  Allie Sykes               =  -0.01       72  |   -0.06 1538 |   +0.06 1458 |  -14.14 2312 |  Morehead St.
1515  Keyarah Rainey            =  -0.01       72  |   +0.20 1302 |   -0.21 1762 |   -4.65 1766 |  Towson
1516  Jordan Thomas             =  -0.01      127  |   +0.29 1203 |   -0.30 1862 |  +11.07  694 |  Georgia
1517  Timberlynn Yeast          =  -0.01      102  |   +0.61  921 |   -0.63 2187 |   +2.32 1222 |  Robert Morris
1518  Maeva GAUFFRENET          =  -0.01      105  |   +0.30 1186 |   -0.32 1876 |   -1.82 1555 |  Idaho St.
1519  Alanna Benoit             =  -0.02      159  |   -0.32 1765 |   +0.30 1198 |   -5.90 1846 |  Quinnipiac
1520  Aniya Palmer              =  -0.02      119  |   -1.06 2445 |   +1.04  534 |   -3.45 1668 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jacklynn Hosier           =  -0.02      233  |   +1.46  433 |   -1.49 2748 |   +0.85 1341 |  Vermont
1522  Sophia Askew-Goncalves    =  -0.02      100  |   -0.18 1637 |   +0.16 1362 |  -10.43 2135 |  Grambling
1523  Skylie Barker             =  -0.02       82  |   +0.86  766 |   -0.88 2397 |   -3.44 1665 |  Idaho St.
1524  Cate Carlson              =  -0.02      158  |   +0.46 1065 |   -0.48 2054 |   -5.02 1793 |  Radford
1525  Doyinsola Modesayor Lijir =  -0.03      173  |   +1.01  656 |   -1.03 2520 |   +8.27  839 |  DePaul
1526  Believe Tshibangu         =  -0.03      144  |   +0.10 1408 |   -0.12 1676 |  -14.16 2313 |  Eastern Mich.
1527  Paris Santacaterina       =  -0.03      108  |   -1.11 2487 |   +1.08  512 |   -3.04 1641 |  Central Ark.
1528  Morgan Hawkins            =  -0.03      148  |   +0.27 1218 |   -0.30 1859 |  -17.16 2466 |  Northern Ariz.
1529  Carolina Williams         =  -0.03      212  |   +0.08 1424 |   -0.11 1654 |   +4.67 1064 |  New Hampshire
1530  Deja Evans                =  -0.03      163  |   +0.13 1385 |   -0.16 1711 |   -5.22 1809 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Milagros Morell           =  -0.03      127  |   +0.36 1136 |   -0.39 1965 |   -8.21 2004 |  Oakland
1532  Cristina Sánchez Cerqueir =  -0.03      155  |   -0.49 1933 |   +0.46 1032 |  -10.80 2147 |  San Jose St.
1533  Kailah Correa             =  -0.03       94  |   -0.65 2076 |   +0.61  879 |   +5.05 1043 |  Monmouth
1534  Makayla Johnson           =  -0.04      248  |   -1.43 2692 |   +1.39  332 |   +1.29 1299 |  George Mason
1535  Katlin Kangur             =  -0.04       92  |   +0.41 1107 |   -0.45 2024 |   +5.62 1007 |  Idaho
1536  Macie Taylor              =  -0.04      214  |   +0.46 1062 |   -0.50 2090 |   -1.48 1525 |  Cleveland St.
1537  Zoe Stewart               =  -0.04      294  |   +0.16 1356 |   -0.20 1748 |   -2.80 1621 |  Howard
1538  Neso Anisiobi             =  -0.05      141  |   +0.68  875 |   -0.73 2273 |  -11.61 2193 |  Little Rock
1539  Jordyn Dyer               =  -0.05      187  |   -0.67 2110 |   +0.62  869 |   -8.65 2027 |  Pacific
1540  Jaeda Murphy              =  -0.05      210  |   -0.10 1568 |   +0.06 1455 |   -2.68 1614 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Maiesha Washington        =  -0.05      159  |   -0.54 1989 |   +0.49  996 |   +3.30 1165 |  Missouri St.
1542  Anna Wypych               =  -0.05       78  |   -0.68 2119 |   +0.63  859 |  +16.38  471 |  Michigan St.
1543  Jorah Eppley              =  -0.05      197  |   -0.11 1571 |   +0.06 1450 |  -13.73 2289 |  Stetson
1544  Kendal Brueggen           =  -0.05      127  |   +0.13 1383 |   -0.18 1732 |   +3.33 1163 |  Missouri St.
1545  Zeynep Ozel               =  -0.05      154  |   -0.62 2060 |   +0.57  923 |   +3.08 1171 |  Dartmouth
1546  Jala Wilson               =  -0.05      130  |   -0.68 2130 |   +0.63  855 |   +0.04 1400 |  Mercer
1547  Anyla Herbert             =  -0.05      178  |   +0.45 1078 |   -0.50 2085 |   -3.96 1708 |  Iona
1548  Tali Fa'i                 =  -0.05      105  |   -0.42 1858 |   +0.37 1130 |   +5.32 1028 |  Sacramento St.
1549  Taylor Barner             =  -0.06      103  |   +0.21 1291 |   -0.26 1818 |   +0.30 1386 |  Providence
1550  Janna Vogelaar            =  -0.06      204  |   +0.13 1386 |   -0.18 1737 |   -3.77 1695 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Promise Njoku             =  -0.06       83  |   -1.17 2532 |   +1.12  495 |   +4.35 1086 |  UNCW
1552  Janae Kent                =  -0.06      221  |   -0.45 1900 |   +0.40 1097 |  +11.31  684 |  Texas A&M
1553  Amandine Amorich          =  -0.06      148  |   -0.25 1703 |   +0.19 1325 |   +2.33 1221 |  Loyola Maryland
1554  Cheyanne Kemp             =  -0.06       85  |   +0.08 1427 |   -0.14 1680 |   +2.50 1208 |  Central Ark.
1555  Ashlyn Rean               =  -0.06      149  |   -0.22 1676 |   +0.16 1353 |   +4.03 1102 |  Fresno St.
1556  Madison Huhn              =  -0.06       83  |   +0.75  830 |   -0.81 2347 |  -12.03 2211 |  UTRGV
1557  Maya Aguilar              =  -0.06       72  |   -0.28 1731 |   +0.22 1291 |  -13.30 2269 |  Mercyhurst
1558  Amaya Redd                =  -0.06      122  |   -0.68 2132 |   +0.62  862 |   -2.67 1612 |  Tennessee Tech
1559  Amber Scalia              =  -0.06      165  |   -0.59 2032 |   +0.53  967 |   +9.06  792 |  Miami (OH)
1560  Amor Harris               =  -0.06      120  |   +0.31 1173 |   -0.38 1943 |   +0.33 1383 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Whitney Stafford          =  -0.06      189  |   -0.10 1563 |   +0.04 1484 |   -4.90 1787 |  Kent St.
1562  Madison Davis             =  -0.07      151  |   -0.21 1664 |   +0.14 1377 |   +0.74 1348 |  Western Ill.
1563  Alicia Mitchell           =  -0.07       70  |   +0.31 1172 |   -0.39 1960 |   -3.91 1705 |  Columbia
1564  Celaine Ricco             =  -0.08      112  |   -0.57 2012 |   +0.49  997 |  +10.84  707 |  Syracuse
1565  Alanna Tatum              =  -0.08      101  |   -1.14 2511 |   +1.06  523 |   -1.32 1512 |  ETSU
1566  Julia Wilson              =  -0.08       87  |   +0.61  925 |   -0.69 2241 |   +1.84 1250 |  Gonzaga
1567  Nicole Ogun               =  -0.08      172  |   -0.16 1616 |   +0.08 1429 |  -13.71 2288 |  Utah St.
1568  Kayte-Madison Bjornstad   =  -0.09      175  |   +0.38 1132 |   -0.47 2033 |  -10.85 2152 |  Samford
1569  Destini Craig             =  -0.09      171  |   +1.02  645 |   -1.11 2572 |   +0.02 1406 |  IU Indy
1570  Theresa Biladi            =  -0.09      191  |   +0.53  983 |   -0.62 2186 |  -14.95 2354 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Neenah George             =  -0.09      141  |   +0.51 1012 |   -0.60 2164 |   -7.25 1938 |  Northern Colo.
1572  Norah Clark               =  -0.09      223  |   -0.65 2090 |   +0.56  931 |   -8.98 2045 |  Wyoming
1573  Nila Giraud               =  -0.10       84  |   -0.72 2165 |   +0.62  870 |   -1.12 1495 |  Siena
1574  Kaylea Lacey              =  -0.10      224  |   +0.09 1412 |   -0.19 1739 |   -2.47 1601 |  Wichita St.
1575  Jenna Villa               =  -0.10      257  |   +0.47 1052 |   -0.57 2144 |   +1.30 1298 |  Oregon St.
1576  Bella Hasan               =  -0.10       76  |   +0.14 1377 |   -0.24 1788 |   -3.99 1715 |  Southern Utah
1577  Helena Danielewicz        =  -0.10      155  |   +0.61  926 |   -0.71 2255 |   +7.49  893 |  Wake Forest
1578  Yaiza Paredes Diaz        =  -0.10      111  |   +0.20 1299 |   -0.31 1864 |   +6.40  958 |  Southern Ill.
1579  Micah O'Dell              =  -0.10      196  |   -1.15 2519 |   +1.05  532 |   -1.14 1496 |  Mercer
1580  Micaela Carter            =  -0.11      238  |   +0.57  946 |   -0.68 2231 |   -6.73 1908 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Lilyana Fontcha           =  -0.11      118  |   -0.59 2030 |   +0.48 1012 |   +1.55 1270 |  New Mexico St.
1582  Dany Diaz                 =  -0.11      115  |   -0.71 2160 |   +0.60  894 |   -1.64 1536 |  Siena
1583  Kodee Williams-Sefo       =  -0.11      132  |   -0.41 1844 |   +0.30 1204 |   +3.62 1137 |  Xavier
1584  Tatum West                =  -0.11      143  |   -0.17 1624 |   +0.05 1461 |   -5.00 1792 |  Northern Colo.
1585  Cambree Blackham          =  -0.12      165  |   -0.82 2261 |   +0.71  797 |   -7.52 1951 |  Utah Valley
1586  Olivia Owens              =  -0.12      148  |   +0.52  997 |   -0.64 2199 |   +0.53 1365 |  San Diego
1587  Sophie Nascimento         =  -0.12      184  |   -0.95 2354 |   +0.83  688 |  -10.33 2129 |  Sacred Heart
1588  Norah Gessert             =  -0.12      157  |   -0.44 1880 |   +0.32 1179 |   -0.69 1457 |  Creighton
1589  Bailey Barnhard           =  -0.12      253  |   +0.00 1480 |   -0.12 1672 |   +1.22 1306 |  San Diego St.
1590  Izzy Sullivan             =  -0.12       87  |   -0.22 1677 |   +0.10 1413 |   -8.41 2014 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Kat Righeimer             =  -0.12      128  |   +1.81  311 |   -1.93 2881 |   +0.56 1362 |  Northwestern
1592  Gabby Scott               =  -0.12       70  |   +0.99  674 |   -1.11 2571 |   +3.79 1122 |  UMBC
1593  Jordan Jones              =  -0.13      145  |   -0.38 1805 |   +0.25 1252 |   +5.96  989 |  Florida
1594  Sam Wills                 =  -0.13       95  |   +0.06 1441 |   -0.18 1736 |   +0.98 1329 |  Harvard
1595  Mackenzie Blackford       =  -0.13      196  |   -0.39 1816 |   +0.26 1245 |   +0.36 1377 |  Robert Morris
1596  Taylor Smith              =  -0.13      237  |   +0.49 1039 |   -0.61 2180 |   +0.78 1347 |  Gonzaga
1597  Sophie Sene               =  -0.13       91  |   -0.56 2008 |   +0.43 1054 |   +7.52  890 |  Colorado St.
1598  Anja Djukic               =  -0.13      145  |   -0.09 1557 |   -0.05 1581 |   -4.87 1783 |  Coastal Carolina
1599  Kamryn Kitchen            =  -0.13      154  |   +0.97  684 |   -1.10 2567 |   -3.61 1680 |  Coastal Carolina
1600  Daniele Paunksnyte        =  -0.14      284  |   -0.16 1614 |   +0.02 1497 |   +2.99 1179 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  D'Asia Thomas-Harris      =  -0.14      183  |   +0.09 1416 |   -0.23 1775 |  +10.41  727 |  Arkansas
1602  Clearia Peterson          =  -0.14       86  |   -1.10 2481 |   +0.96  595 |   +4.79 1055 |  Austin Peay
1603  Emma Blair                =  -0.14      118  |   -0.39 1815 |   +0.25 1262 |   -3.98 1713 |  USC Upstate
1604  Tatiana Collazo           =  -0.14      121  |   -1.39 2669 |   +1.25  417 |   +2.14 1232 |  UTEP
1605  Brynn Lusby               =  -0.14       74  |   +0.05 1446 |   -0.19 1743 |  -12.33 2223 |  North Ala.
1606  Ava Marr                  =  -0.14      147  |   +0.03 1461 |   -0.18 1723 |   +3.69 1132 |  Fresno St.
1607  Aurelie Vanderstraeten    =  -0.14      108  |   -0.18 1638 |   +0.04 1483 |   +2.31 1223 |  Bowling Green
1608  Ally Pape                 =  -0.15      130  |   -0.83 2263 |   +0.68  819 |   -6.46 1879 |  Cornell
1609  Lily Graves               =  -0.15      118  |   -0.47 1917 |   +0.32 1178 |  -10.92 2159 |  Southern Ind.
1610  Maria Sánchez Pitarch     =  -0.15      194  |   -0.39 1826 |   +0.24 1266 |   -5.78 1841 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  JoJo Nworie               =  -0.15      152  |   -0.15 1602 |   -0.00 1533 |  -11.68 2198 |  Pacific
1612  Solenne Olenga            =  -0.16      139  |   -0.42 1860 |   +0.27 1238 |  -14.65 2338 |  Lamar University
1613  Kirsten Lewis-Williams    =  -0.16      209  |   -0.58 2017 |   +0.42 1069 |   +4.04 1101 |  Eastern Ky.
1614  Nika Lokica               =  -0.16      224  |   +0.52  998 |   -0.68 2236 |   -2.81 1622 |  Purdue Fort Wayne
1615  Sumayah Sugapong          =  -0.17      219  |   -0.05 1531 |   -0.11 1658 |   -1.77 1550 |  Arizona
1616  Amiyah Buchanan           =  -0.17      141  |   +0.51 1013 |   -0.67 2225 |  -12.44 2226 |  Southern Ind.
1617  Jailah Pelly              =  -0.17      201  |   +0.25 1247 |   -0.42 1989 |  -12.97 2250 |  Ark.-Pine Bluff
1618  Lizzy Gruber              =  -0.17      196  |   +0.91  731 |   -1.08 2550 |   -3.05 1643 |  Maine
1619  Ashleigh Connor           =  -0.17      220  |   +0.10 1406 |   -0.27 1824 |   +8.96  795 |  Iowa St.
1620  Denver Carlton            =  -0.17      147  |   -0.42 1857 |   +0.25 1256 |   +0.11 1396 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Miyah Verse               =  -0.17      197  |   -0.44 1881 |   +0.27 1240 |  +11.46  676 |  Texas A&M
1622  Alexandra Eldredge        =  -0.17      133  |   -1.30 2612 |   +1.13  484 |   +2.59 1204 |  Dartmouth
1623  Gabby Reynolds            =  -0.17      194  |   +0.49 1034 |   -0.66 2218 |   +0.21 1393 |  George Washington
1624  Tkiyah Nelson             =  -0.18      219  |   +0.15 1360 |   -0.33 1893 |   +4.10 1098 |  Southern Ill.
1625  Marina Radocaj            =  -0.18       91  |   -0.43 1877 |   +0.25 1253 |  -10.25 2125 |  Pacific
1626  Emma Najjuma              =  -0.18      118  |   -0.53 1983 |   +0.35 1144 |   +0.91 1337 |  Santa Clara
1627  Feryal Defne Atli         =  -0.18      156  |   +0.33 1164 |   -0.51 2093 |   +0.84 1344 |  App State
1628  Dylan Mogel               =  -0.18       76  |   -0.05 1527 |   -0.13 1678 |   +2.77 1196 |  Seattle U
1629  Danni Scully              =  -0.18       83  |   +0.30 1191 |   -0.48 2055 |   -1.53 1529 |  Ohio
1630  Sara Lewis                =  -0.19      203  |   +0.14 1378 |   -0.32 1885 |   +0.05 1399 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Karisma Flores            =  -0.19      105  |   -0.68 2133 |   +0.50  993 |   -0.19 1422 |  UC Santa Barbara
1632  Olivia Austin             =  -0.19      127  |   -1.66 2791 |   +1.47  301 |   +2.43 1213 |  Dartmouth
1633  Paris Lauro               =  -0.19       79  |   +0.66  888 |   -0.85 2383 |   +0.01 1407 |  Weber St.
1634  Ofek Talker               =  -0.20      113  |   +0.24 1259 |   -0.44 2005 |   +9.19  786 |  DePaul
1635  Denza Allen               =  -0.20      145  |   -0.38 1801 |   +0.18 1337 |   -8.99 2048 |  Valparaiso
1636  Kiaya Davis               =  -0.20      123  |   +0.32 1168 |   -0.52 2104 |   -9.10 2057 |  Campbell
1637  Channing Williams         =  -0.20      131  |   -0.43 1868 |   +0.22 1285 |  -17.41 2481 |  Delaware St.
1638  Julia Hall                =  -0.20      174  |   +0.55  965 |   -0.75 2297 |   -2.08 1575 |  IU Indy
1639  Clara Koulibaly           =  -0.21      134  |   -0.22 1670 |   +0.01 1510 |   -3.02 1640 |  Wichita St.
1640  Angela Le Faou            =  -0.21      137  |   +0.20 1305 |   -0.41 1981 |   -5.82 1843 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Felicia Jacobs            =  -0.21      123  |   -0.79 2228 |   +0.57  919 |   -4.27 1740 |  Hofstra
1642  Ma'Riya Vincent           =  -0.21      216  |   -0.75 2197 |   +0.54  951 |   -2.93 1628 |  Wichita St.
1643  Caroline Lyles            =  -0.22      184  |   -0.78 2222 |   +0.57  926 |   -9.80 2109 |  Tarleton St.
1644  Gabby Mundy               =  -0.22       85  |   +0.22 1273 |   -0.44 2011 |  -15.06 2359 |  Wofford
1645  Jada Hunter               =  -0.23      152  |   -1.34 2641 |   +1.12  494 |   +1.27 1301 |  Fresno St.
1646  Ariella Henigan           =  -0.23      242  |   -0.66 2103 |   +0.44 1048 |   -3.94 1707 |  Howard
1647  Josie Gilvin              =  -0.23      163  |   -0.26 1709 |   +0.03 1493 |   -4.28 1742 |  Western Ky.
1648  Tyler Edwards             =  -0.23      135  |   +0.19 1312 |   -0.42 1996 |   +0.89 1339 |  Loyola Maryland
1649  Cece McNair               =  -0.23      113  |   -0.12 1577 |   -0.11 1659 |   -3.81 1698 |  Milwaukee
1650  Makayla Presser-Palmer    =  -0.24      199  |   +0.09 1411 |   -0.33 1890 |   -3.96 1710 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Rezia Castillo            =  -0.24      210  |   -0.24 1690 |   +0.00 1524 |   -4.17 1733 |  East Texas A&M
1652  Anja Ekstrom              =  -0.24      100  |   +0.75  827 |   -0.99 2490 |  -14.80 2348 |  McNeese
1653  Joi Johnson               =  -0.24       94  |   +0.04 1458 |   -0.28 1829 |  -11.33 2173 |  Jackson St.
1654  Taia McMechan             =  -0.24      111  |   +0.21 1287 |   -0.45 2025 |   -8.00 1987 |  Sacred Heart
1655  Mia Moore                 =  -0.25      119  |   -1.51 2738 |   +1.26  404 |   -8.78 2031 |  Queens (NC)
1656  Kaleigh Heywood           =  -0.25       78  |   -0.11 1569 |   -0.14 1686 |  -14.77 2346 |  Alabama St.
1657  Emilie Sorensen           =  -0.25      177  |   -0.42 1851 |   +0.17 1346 |   -3.63 1683 |  NIU
1658  Nevaeh Scott              =  -0.25      191  |   -0.22 1673 |   -0.02 1562 |   -4.77 1776 |  ULM
1659  Blayke Brackens           =  -0.25       98  |   -0.50 1947 |   +0.25 1261 |   -7.19 1930 |  East Texas A&M
1660  Isabella Miljkovic        =  -0.25       73  |   -0.55 1995 |   +0.30 1206 |   +0.86 1340 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Carsyn Swaney             =  -0.25      169  |   -0.19 1644 |   -0.06 1597 |   -2.97 1632 |  Middle Tenn.
1662  Anna Kunzwiler            =  -0.25      175  |   -0.31 1753 |   +0.06 1457 |   -0.28 1428 |  Bucknell
1663  Destiny Macharia          =  -0.25       92  |   -0.19 1649 |   -0.06 1594 |  +14.80  530 |  Butler
1664  LaReesha Cawthorn         =  -0.26      141  |   +0.31 1177 |   -0.57 2140 |   -9.98 2117 |  Tennessee Tech
1665  Olivia Schmitt            =  -0.26       71  |   -0.29 1738 |   +0.03 1490 |   +9.83  752 |  Syracuse
1666  Molly O'Riordan           =  -0.26      191  |   -0.66 2094 |   +0.40 1096 |   -2.51 1605 |  Dayton
1667  Ella Wigal                =  -0.27      105  |   -1.33 2634 |   +1.06  521 |   -9.51 2083 |  Winthrop
1668  Erin Rodgers              =  -0.27      121  |   -0.64 2068 |   +0.36 1139 |   -5.60 1830 |  Fla. Atlantic
1669  Gabby Wilke               =  -0.27      126  |   -0.34 1778 |   +0.07 1437 |   -5.08 1798 |  Loyola Chicago
1670  Skyla Tuthill             =  -0.27      215  |   -0.34 1774 |   +0.06 1449 |   -6.22 1866 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Mya Kone                  =  -0.28      251  |   -1.02 2413 |   +0.74  774 |   -1.91 1561 |  Middle Tenn.
1672  Ramiyah Byrd              =  -0.28       70  |   -0.78 2218 |   +0.50  991 |   +6.78  935 |  Wake Forest
1673  Fatima Ibrahim            =  -0.28      107  |   +0.57  945 |   -0.85 2382 |   +0.69 1354 |  Dayton
1674  Ebony Taylor-Smith        =  -0.29      101  |   +0.39 1123 |   -0.68 2230 |  -11.15 2167 |  Long Beach St.
1675  Mylea Monahan             =  -0.29      223  |   -0.87 2306 |   +0.59  903 |   -2.17 1585 |  Drake
1676  Ellie Richardson          =  -0.29      150  |   -0.62 2057 |   +0.33 1168 |   +4.71 1061 |  Western Caro.
1677  Reagan Sipla              =  -0.29      192  |   +0.14 1376 |   -0.43 2001 |   -2.06 1573 |  IU Indy
1678  Kyra Perkins              =  -0.29      138  |   -0.00 1482 |   -0.29 1840 |   -2.69 1615 |  Ga. Southern
1679  JaKayla Thompson          =  -0.29      102  |   -1.10 2480 |   +0.81  706 |   -7.70 1960 |  Liberty
1680  Princess Okafor Nweze     =  -0.30       97  |   -0.55 1996 |   +0.25 1254 |  -12.16 2217 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Sarah Owona               =  -0.30      194  |   -0.36 1790 |   +0.05 1460 |   +1.42 1286 |  Chattanooga
1682  Osadebamwen Igbinedion Om =  -0.31      144  |   -0.57 2014 |   +0.27 1239 |  -11.34 2174 |  Valparaiso
1683  Alaina Dadzie             =  -0.31       95  |   +1.00  663 |   -1.31 2680 |   +0.02 1405 |  Bucknell
1684  Maria Stefancova          =  -0.31       77  |   -1.16 2525 |   +0.86  671 |  -17.47 2485 |  North Ala.
1685  Sumer Lee                 =  -0.31      104  |   +0.16 1344 |   -0.47 2042 |  -19.98 2608 |  Cal Poly
1686  Avery Waddington          =  -0.31      168  |   +0.72  847 |   -1.03 2523 |  -11.43 2179 |  Montana
1687  Sophia LeGoullon          =  -0.31       73  |   -0.74 2180 |   +0.43 1059 |   -3.45 1667 |  William & Mary
1688  Kourtney Grossman         =  -0.31       95  |   -0.32 1761 |   +0.00 1520 |   -4.19 1736 |  Eastern Wash.
1689  Sophie Lentfer            =  -0.31      181  |   -0.90 2321 |   +0.59  902 |   -0.61 1454 |  UC Davis
1690  Olivia Flynn              =  -0.32      136  |   +0.37 1133 |   -0.69 2244 |   -0.58 1447 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Niveya Henley             =  -0.32      118  |   +0.51 1009 |   -0.83 2359 |   -9.27 2064 |  Saint Mary's (CA)
1692  Kendall Sneed             =  -0.32      128  |   -0.38 1803 |   +0.06 1451 |   -3.93 1706 |  East Carolina
1693  Adama Badjie Coly         =  -0.32       91  |   -0.68 2128 |   +0.36 1143 |   -9.00 2050 |  FIU
1694  Georgi Buzzetti           =  -0.32       78  |   +0.16 1355 |   -0.48 2050 |   -4.11 1726 |  North Florida
1695  Mya Skoff                 =  -0.32      226  |   +0.82  785 |   -1.14 2594 |   -4.42 1751 |  Omaha
1696  Zoli Khalil               =  -0.33      189  |   -0.48 1923 |   +0.15 1372 |   -8.31 2011 |  Towson
1697  Ariana Meriedy            =  -0.33       97  |   +0.15 1362 |   -0.48 2045 |   -1.15 1497 |  Temple
1698  Keileen Thompson-Edwards  =  -0.33       71  |   -0.81 2245 |   +0.48 1011 |  -23.67 2721 |  N.C. Central
1699  Madilyn Dogs              =  -0.33      147  |   -1.21 2556 |   +0.88  642 |   +2.01 1240 |  NJIT
1700  Inés Sotelo Míguez        =  -0.33      316  |   -0.37 1797 |   +0.04 1485 |   -4.57 1762 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Anaya Karriem             =  -0.33      122  |   -0.46 1908 |   +0.13 1393 |  -14.49 2329 |  N.C. A&T
1702  Joy Madison-Key           =  -0.33      179  |   -0.68 2120 |   +0.34 1157 |   +5.91  992 |  Louisiana Tech
1703  Frances Ulysse            =  -0.33      177  |   +1.05  631 |   -1.38 2709 |   -3.16 1650 |  Delaware
1704  Karis Finley              =  -0.33      135  |   -0.71 2157 |   +0.37 1120 |   -2.02 1571 |  Drake
1705  Ava Markowski             =  -0.33      152  |   -0.22 1672 |   -0.11 1657 |   -4.58 1763 |  Omaha
1706  Yahmani McKayle           =  -0.34      253  |   -0.43 1872 |   +0.09 1423 |   -5.21 1808 |  Massachusetts
1707  Emily Eadie               =  -0.34      133  |   -0.82 2254 |   +0.48 1017 |   -1.11 1494 |  Princeton
1708  Pahlyss Hokianga          =  -0.34       87  |   -0.71 2162 |   +0.37 1128 |   -2.36 1597 |  Portland
1709  Casey Vyverman            =  -0.34      158  |   -1.22 2563 |   +0.88  645 |   +0.35 1379 |  Western Mich.
1710  Aliyah Duval              =  -0.34      122  |   -0.19 1642 |   -0.15 1704 |  -15.74 2396 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kobi Barnes               =  -0.35      150  |   +0.66  893 |   -1.00 2502 |   -2.16 1584 |  West Ga.
1712  Dagny Slomack             =  -0.35      145  |   +0.11 1396 |   -0.46 2030 |   +7.74  874 |  UMBC
1713  Paula Pique               =  -0.35      233  |   -0.52 1971 |   +0.17 1344 |   -1.47 1524 |  Cleveland St.
1714  Emma Lizotte              =  -0.35       76  |   -0.66 2098 |   +0.31 1197 |   -4.84 1782 |  Holy Cross
1715  Da’Nae Jefferson          =  -0.36       93  |   -0.25 1707 |   -0.10 1645 |   -9.11 2058 |  Northern Colo.
1716  Grace Carstensen          =  -0.37      122  |   -1.15 2517 |   +0.78  736 |   -8.06 1993 |  Fla. Atlantic
1717  Aysia Hinton              =  -0.37      123  |   -0.55 1997 |   +0.18 1335 |  -19.06 2561 |  N.C. Central
1718  Preslee Hartsock          =  -0.37      155  |   +0.12 1390 |   -0.50 2074 |  -11.37 2175 |  Oral Roberts
1719  Zoey Rixter               =  -0.37      136  |   -0.66 2102 |   +0.29 1210 |   -9.72 2102 |  Hampton
1720  Vanessa Sepulveda         =  -0.37      133  |   -0.31 1759 |   -0.06 1601 |   -5.15 1800 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Taelar Felton             =  -0.38      105  |   -0.01 1494 |   -0.36 1923 |  -25.15 2760 |  Southern U.
1722  Helena Keane              =  -0.38      106  |   -0.58 2026 |   +0.21 1304 |   +1.24 1303 |  Yale
1723  Talia Maxwell             =  -0.38      120  |   +1.02  651 |   -1.40 2717 |   -6.68 1900 |  Cal St. Fullerton
1724  Jasmine Mckay             =  -0.38      185  |   -0.67 2106 |   +0.29 1214 |  -11.46 2181 |  New Haven
1725  Jalyn Brown               =  -0.38      222  |   +0.87  760 |   -1.25 2656 |   -1.73 1543 |  UT Arlington
1726  Anna Stromberg            =  -0.39       72  |   -0.01 1493 |   -0.38 1941 |   -7.75 1965 |  NIU
1727  Chloe Escanillas          =  -0.39      133  |   +0.40 1116 |   -0.78 2320 |   -6.36 1872 |  Marist
1728  Inieye Oruh               =  -0.39      114  |   -1.02 2417 |   +0.63  852 |   -4.34 1746 |  Seton Hall
1729  Julianna Almeida          =  -0.39      213  |   +1.34  489 |   -1.73 2829 |   -5.62 1833 |  Navy
1730  Olivia Moore              =  -0.39      115  |   +0.27 1217 |   -0.66 2219 |  -13.55 2279 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Emma Deste                =  -0.39       93  |   -0.91 2330 |   +0.52  973 |  -18.46 2532 |  North Ala.
1732  Kennedy Lee               =  -0.39      158  |   -0.83 2262 |   +0.44 1050 |   +0.54 1363 |  San Diego St.
1733  Olivia Fleming            =  -0.39      186  |   -0.53 1977 |   +0.14 1381 |   -2.65 1610 |  Lehigh
1734  Mia Davis                 =  -0.39      226  |   +0.21 1284 |   -0.60 2169 |   -4.07 1723 |  Old Dominion
1735  Olivia Smith              =  -0.39      193  |   -0.42 1850 |   +0.02 1495 |   -2.70 1616 |  IU Indy
1736  Carmaya Bowman            =  -0.39       93  |   -0.68 2123 |   +0.28 1218 |   -9.92 2116 |  Mercyhurst
1737  Rieyan DeSouze            =  -0.39      113  |   -0.56 2007 |   +0.17 1347 |  +12.05  643 |  Texas A&M
1738  Taylah Murtagh            =  -0.39      199  |   -0.35 1787 |   -0.04 1576 |   -2.06 1574 |  Manhattan
1739  Sophia Rampulla           =  -0.39       80  |   +0.53  989 |   -0.92 2436 |   -5.46 1824 |  Milwaukee
1740  Kate Schat                =  -0.40      139  |   +0.03 1465 |   -0.42 1993 |   +0.50 1366 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Charlotte Tuhy            =  -0.40      117  |   +0.09 1418 |   -0.49 2062 |   -5.68 1837 |  Stanford
1742  Chelsy Singleton          =  -0.40       86  |   -0.23 1682 |   -0.17 1718 |  -15.16 2366 |  A&M-Corpus Christi
1743  Faith Carson              =  -0.40       73  |   -0.45 1899 |   +0.05 1471 |   -3.49 1671 |  UT Arlington
1744  Kenley McCarn             =  -0.41      270  |   +0.21 1280 |   -0.62 2185 |  -11.77 2201 |  Belmont
1745  Eunicia Salgado           =  -0.41      261  |   -0.01 1489 |   -0.40 1973 |   +1.91 1245 |  Boston College
1746  Avery Gordon              =  -0.41      138  |   +0.16 1357 |   -0.56 2136 |   +3.79 1125 |  Purdue
1747  Bolanle Yussuf            =  -0.41      108  |   -0.69 2140 |   +0.29 1215 |  +11.19  691 |  BYU
1748  Alli Carlson              =  -0.41      184  |   -2.00 2881 |   +1.59  259 |   +0.60 1357 |  Western Mich.
1749  Addison Godby             =  -0.41      170  |   -1.01 2401 |   +0.60  895 |  -14.57 2332 |  Stetson
1750  Roge'Ne' Hillard          =  -0.41       78  |   -0.92 2337 |   +0.51  981 |  -12.95 2249 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Sydney Mobley             =  -0.41      116  |   -0.15 1598 |   -0.26 1819 |  +12.02  646 |  Ohio St.
1752  Kylie Diaz                =  -0.41      111  |   +0.24 1258 |   -0.65 2206 |   -2.05 1572 |  UMass Lowell
1753  Chanel Ndi                =  -0.41       97  |   -0.08 1553 |   -0.33 1897 |   -8.42 2016 |  Col. of Charleston
1754  Mason Quinn               =  -0.41      173  |   +0.42 1096 |   -0.84 2365 |   +3.98 1105 |  Boise St.
1755  Jada Mills                =  -0.41      115  |   -0.75 2186 |   +0.33 1165 |  -13.15 2259 |  Saint Peter's
1756  Shariah Baynes            =  -0.41      146  |   -0.15 1596 |   -0.27 1823 |   +3.96 1109 |  UMBC
1757  Payton Rechlicz           =  -0.41      247  |   -0.14 1594 |   -0.27 1825 |   -3.89 1703 |  Milwaukee
1758  Kelyn Johnson             =  -0.42       77  |   -0.65 2077 |   +0.23 1280 |  -17.44 2483 |  Evansville
1759  Mildred Dibua             =  -0.42      158  |   -0.24 1699 |   -0.17 1720 |   -2.44 1599 |  East Carolina
1760  Aeris Macon               =  -0.42      123  |   -0.34 1779 |   -0.07 1619 |   -7.31 1940 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Khloe Miller              =  -0.42      102  |   -0.72 2166 |   +0.30 1207 |   -0.95 1482 |  Temple
1762  Peyton Jones              =  -0.42      181  |   +0.26 1242 |   -0.68 2233 |   +7.58  885 |  Utah
1763  Emma Hart                 =  -0.42      103  |   -0.90 2323 |   +0.48 1014 |  -18.05 2511 |  Denver
1764  Tiani Ellison             =  -0.42       92  |   +0.15 1359 |   -0.58 2147 |   -3.53 1674 |  Central Ark.
1765  Jazmyne Jackson           =  -0.43      216  |   +0.46 1069 |   -0.88 2401 |   -3.31 1659 |  Louisiana
1766  Princess Moody            =  -0.43      265  |   -1.43 2691 |   +1.00  564 |   -2.12 1579 |  Providence
1767  Linda Amaning             =  -0.43      104  |   -0.78 2220 |   +0.35 1150 |   -4.15 1730 |  Central Ark.
1768  Zahra King                =  -0.43      206  |   -0.79 2229 |   +0.36 1140 |   +6.42  955 |  SMU
1769  Colleena Bryant           =  -0.43      119  |   +1.24  546 |   -1.67 2811 |   -6.06 1859 |  Detroit Mercy
1770  Sienna Wolfe              =  -0.43       98  |   +0.92  726 |   -1.35 2693 |  -11.39 2176 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Ella Wickstrom            =  -0.43      149  |   -0.24 1696 |   -0.19 1740 |   -5.18 1807 |  Buffalo
1772  Lizzie Holder             =  -0.43      130  |   -0.05 1529 |   -0.38 1951 |   -8.18 2003 |  Navy
1773  Payton Dulin              =  -0.43      143  |   -0.12 1582 |   -0.31 1867 |   -8.49 2019 |  Quinnipiac
1774  Stanislava Kabernick      =  -0.44       75  |   -0.08 1551 |   -0.36 1918 |   -4.39 1748 |  Middle Tenn.
1775  Jaida Mcdonald            =  -0.44      116  |   -0.91 2327 |   +0.47 1023 |   -5.84 1844 |  Old Dominion
1776  LAKIARA ALEXANDER         =  -0.44      183  |   +0.27 1222 |   -0.71 2257 |  -12.06 2212 |  Tennessee St.
1777  Sophia Dignadice          =  -0.44       91  |   +0.57  948 |   -1.01 2509 |  -12.33 2222 |  CSUN
1778  Kaylin Jackson            =  -0.44      121  |   -1.39 2670 |   +0.95  609 |   +6.04  984 |  SMU
1779  Jarahle Daniels           =  -0.45      187  |   -0.82 2256 |   +0.38 1117 |   -1.15 1499 |  Bethune-Cookman
1780  Danielle Cameron          =  -0.45      178  |   -0.02 1500 |   -0.43 1999 |   -0.88 1475 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Brenna Burk               =  -0.45      176  |   -0.43 1874 |   -0.02 1556 |  -12.50 2233 |  Little Rock
1782  Jayla Williams            =  -0.45      117  |   -1.22 2564 |   +0.77  740 |   -4.16 1731 |  Creighton
1783  Lianna Baxter             =  -0.45      104  |   -0.52 1965 |   +0.06 1446 |   -6.09 1860 |  Oakland
1784  Siena Guttadauro          =  -0.46      124  |   +0.54  975 |   -1.00 2497 |   -2.89 1626 |  Weber St.
1785  Mia Broom                 =  -0.46      258  |   +0.54  970 |   -1.00 2499 |   -2.95 1630 |  Columbia
1786  Isabella Ragone           =  -0.46       71  |   -0.02 1499 |   -0.44 2010 |  +14.59  534 |  Notre Dame
1787  Faith McCallop            =  -0.46       88  |   -0.04 1521 |   -0.42 1986 |   -6.49 1881 |  Central Ark.
1788  Aliya McIver              =  -0.46      181  |   -1.27 2586 |   +0.80  712 |   -5.27 1811 |  Rider
1789  Monica Williams           =  -0.46      133  |   -1.46 2703 |   +1.00  565 |   -4.41 1750 |  Ohio
1790  Nal'La Bennett            =  -0.46      157  |   -1.00 2398 |   +0.54  950 |   -7.82 1970 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Lexi Blue                 =  -0.47      230  |   +0.61  927 |   -1.07 2547 |   +0.35 1378 |  Northwestern
1792  Madison Hall              =  -0.47       86  |   +0.33 1157 |   -0.80 2341 |   -4.20 1737 |  Vermont
1793  Sahnya Jah                =  -0.47      148  |   -0.48 1922 |   +0.01 1512 |   -4.88 1786 |  Cincinnati
1794  Peyton Bradley            =  -0.47      122  |   -0.37 1795 |   -0.10 1649 |   -1.18 1501 |  UAB
1795  Delilah Soltys            =  -0.48      202  |   -0.78 2216 |   +0.30 1201 |   +1.00 1327 |  James Madison
1796  Elizabeth Lavoie          =  -0.48       93  |   +0.01 1478 |   -0.48 2053 |   -0.71 1459 |  New Hampshire
1797  Kennedy Holman            =  -0.48       84  |   -1.22 2562 |   +0.74  765 |   +3.49 1149 |  Oregon
1798  Liv Yergensen             =  -0.48      105  |   -1.11 2485 |   +0.63  858 |  -10.35 2131 |  Pacific
1799  Bailey Breen              =  -0.48       85  |   -0.48 1930 |   +0.00 1515 |   -9.83 2111 |  Maine
1800  Lilli Barnes              =  -0.48      224  |   +0.75  828 |   -1.23 2647 |  -10.14 2123 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alex Newson               =  -0.48      163  |   +0.02 1471 |   -0.50 2080 |   +3.89 1118 |  Rhode Island
1802  Claudia Fiel              =  -0.49      150  |   -1.09 2477 |   +0.61  883 |   -1.99 1567 |  Iona
1803  Kailey Starks             =  -0.49      171  |   -0.63 2063 |   +0.14 1378 |   -0.46 1439 |  Western Mich.
1804  Hannah Robbins            =  -0.49      122  |   +0.55  967 |   -1.04 2524 |   -1.31 1511 |  Weber St.
1805  Francesca Schiro          =  -0.49      287  |   -0.17 1620 |   -0.32 1888 |   -0.98 1484 |  Siena
1806  Noa Lopez Tallon          =  -0.49      161  |   +0.23 1266 |   -0.72 2271 |   -3.61 1681 |  UAlbany
1807  Laia Crespin Pastor       =  -0.49      243  |   -0.08 1547 |   -0.42 1990 |   +2.85 1188 |  VCU
1808  Audreonia Benson          =  -0.49      132  |   -1.90 2855 |   +1.40  328 |   -2.79 1620 |  Arkansas St.
1809  Melissa Odom              =  -0.50       86  |   -0.26 1718 |   -0.23 1783 |   +9.16  789 |  Florida St.
1810  Molly Mescall             =  -0.50      101  |   -1.11 2488 |   +0.61  878 |   -7.19 1931 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Anna Habra                =  -0.50      183  |   -0.97 2376 |   +0.47 1024 |  -18.22 2519 |  Eastern Mich.
1812  Deborah Orianegbena       =  -0.50      210  |   +0.38 1130 |   -0.88 2398 |   -6.33 1871 |  South Alabama
1813  Maria Serrano             =  -0.50       89  |   -0.43 1875 |   -0.07 1616 |  -20.56 2631 |  Evansville
1814  Rita Gomes                =  -0.51       94  |   +0.18 1324 |   -0.69 2238 |   -7.64 1956 |  Milwaukee
1815  Mikayla Parks             =  -0.51      158  |   -0.39 1823 |   -0.12 1665 |   +2.56 1206 |  Kansas St.
1816  Cameron McNamara          =  -0.51      198  |   -0.49 1939 |   -0.02 1552 |   +2.93 1184 |  Bryant
1817  Jade Brown                =  -0.51      114  |   -0.70 2151 |   +0.19 1317 |   -4.81 1780 |  Omaha
1818  Crystal Hardy             =  -0.51       82  |   -0.87 2301 |   +0.35 1145 |  -16.64 2448 |  N.C. A&T
1819  Haley Poser               =  -0.52      209  |   -0.42 1862 |   -0.09 1641 |   -6.58 1890 |  Lafayette
1820  Maya Thompson             =  -0.52       87  |   +1.50  419 |   -2.02 2899 |   -9.03 2054 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Nia Coleman               =  -0.52      216  |   +0.27 1219 |   -0.79 2329 |  -11.87 2206 |  West Florida
1822  Paula Lopez               =  -0.52      277  |   -0.19 1643 |   -0.33 1900 |   -5.97 1853 |  Detroit Mercy
1823  Vivian Onugha             =  -0.52      126  |   -0.92 2334 |   +0.39 1099 |   -8.27 2006 |  Fla. Atlantic
1824  Savannah Scott            =  -0.53       92  |   -0.03 1504 |   -0.50 2081 |   +1.36 1293 |  Auburn
1825  Da'Brya Clark             =  -0.53      157  |   +0.24 1263 |   -0.76 2306 |   -5.40 1817 |  Charlotte
1826  Rylie Whitehair           =  -0.53      108  |   +0.52 1006 |   -1.05 2529 |  -14.49 2328 |  UTRGV
1827  Grace Knutson             =  -0.53       71  |   -0.52 1963 |   -0.02 1551 |   -6.68 1901 |  Drake
1828  Emmanuelle Kaldjob        =  -0.54       97  |   -0.73 2174 |   +0.20 1314 |  -15.73 2395 |  Chicago St.
1829  Ayianna Johnson           =  -0.54      123  |   -0.52 1973 |   -0.01 1542 |   +8.35  834 |  Arkansas
1830  Claudia Lazaro            =  -0.54      155  |   -0.59 2027 |   +0.04 1477 |   -9.74 2106 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Angel Jones               =  -0.54      171  |   -0.95 2352 |   +0.41 1084 |   -4.99 1790 |  Hofstra
1832  Molly Joyce               =  -0.55      226  |   -0.43 1873 |   -0.12 1674 |   +2.07 1236 |  South Dakota
1833  Elyse Mitchell            =  -0.55      101  |   -0.75 2191 |   +0.20 1308 |  -13.17 2260 |  CSU Bakersfield
1834  Allie Daniels             =  -0.55      141  |   +0.51 1010 |   -1.06 2542 |  -17.63 2498 |  Wright St.
1835  Keelie O'Hollaren         =  -0.55      260  |   -0.41 1837 |   -0.15 1695 |   -0.80 1470 |  Air Force
1836  Shyla Montgomery          =  -0.56      237  |   -1.40 2674 |   +0.84  680 |   +0.03 1404 |  UAlbany
1837  MELONEY.THAMES            =  -0.56      136  |   +0.14 1369 |   -0.70 2247 |   +6.25  970 |  Southern Miss.
1838  Justus Fitzgerald         =  -0.56       99  |   -1.06 2447 |   +0.50  987 |   -7.53 1952 |  Hampton
1839  Cire Worley               =  -0.56      181  |   -1.11 2491 |   +0.55  938 |   -8.31 2012 |  Norfolk St.
1840  Antil Snoddy              =  -0.56       94  |   -0.53 1978 |   -0.03 1566 |   +1.50 1276 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Isobel Bunyan             =  -0.56       72  |   -0.83 2266 |   +0.27 1236 |  -12.80 2244 |  Montana St.
1842  Izzy Pugh                 =  -0.56      171  |   +0.49 1025 |   -1.06 2537 |   -5.16 1802 |  Milwaukee
1843  Morgan Sieper             =  -0.56      185  |   +0.30 1197 |   -0.86 2386 |   -9.30 2067 |  Tennessee Tech
1844  Naia Tanuvasa             =  -0.57      130  |   -0.94 2346 |   +0.37 1122 |   -6.14 1862 |  Utah Valley
1845  Aaryn Battle              =  -0.57      180  |   -1.58 2765 |   +1.00  562 |   -9.65 2098 |  Hampton
1846  Ali'a Matavao             =  -0.57       84  |   -1.19 2550 |   +0.62  871 |   +3.18 1167 |  LMU (CA)
1847  Ashlynn Chlarson          =  -0.58       98  |   -0.29 1741 |   -0.28 1836 |   -4.21 1738 |  Grand Canyon
1848  Markayla Holland          =  -0.58      245  |   -1.02 2419 |   +0.44 1042 |   -3.85 1699 |  Ga. Southern
1849  Klarissa Goode            =  -0.58       83  |   +0.27 1225 |   -0.84 2376 |   -4.56 1761 |  Binghamton
1850  Jaelynn Housey            =  -0.58      209  |   -0.67 2109 |   +0.09 1424 |   -6.62 1896 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Anna Bassett              =  -0.58      159  |   -0.29 1743 |   -0.29 1843 |   -1.68 1542 |  UC Davis
1852  Olivia Brown              =  -0.59      163  |   -0.09 1558 |   -0.50 2078 |  -17.62 2497 |  Wright St.
1853  Mikaylah Manley           =  -0.59       84  |   -0.06 1532 |   -0.53 2110 |   -6.68 1898 |  Louisiana
1854  Lina Falk                 =  -0.59      158  |   -1.17 2528 |   +0.58  909 |   -3.70 1688 |  Pepperdine
1855  Jocelyne Grier            =  -0.59      317  |   -0.44 1884 |   -0.14 1693 |   +1.94 1243 |  Boston College
1856  Elizabeth Gentry          =  -0.59      158  |   -1.65 2787 |   +1.06  524 |   -7.15 1929 |  Utah Valley
1857  Da'Naya Ross              =  -0.59      207  |   +0.30 1183 |   -0.89 2415 |   -9.46 2078 |  Grambling
1858  Aniya Hubbard             =  -0.59      234  |   -0.24 1688 |   -0.35 1916 |  -10.50 2137 |  Troy
1859  Brianna Hill              =  -0.59       80  |   -1.19 2547 |   +0.60  892 |  -17.47 2487 |  Chicago St.
1860  Kendall Barnes            =  -0.59       99  |   -0.16 1607 |   -0.44 2009 |   -6.50 1882 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Alisha Murray             =  -0.59      126  |   -1.16 2527 |   +0.57  924 |   -6.51 1883 |  Alabama A&M
1862  Leyocha Marigney          =  -0.59      102  |   -0.78 2214 |   +0.18 1336 |   -6.94 1918 |  Marshall
1863  Christina Liggio          =  -0.59      120  |   -0.36 1789 |   -0.24 1794 |   -5.44 1822 |  Navy
1864  Amy Jakpa                 =  -0.60       91  |   -0.81 2244 |   +0.21 1301 |   -7.26 1939 |  UNC Greensboro
1865  Na-kyah Williams          =  -0.60      162  |   -1.09 2466 |   +0.49 1002 |   -7.92 1978 |  Central Conn. St.
1866  Ari Turla                 =  -0.60       95  |   +0.12 1393 |   -0.72 2263 |   -8.78 2030 |  FGCU
1867  Alexica Murphy            =  -0.60      114  |   -0.19 1645 |   -0.41 1979 |   -5.98 1854 |  South Carolina St.
1868  Emilie Beggs              =  -0.60       96  |   +0.39 1122 |   -0.99 2493 |   +2.13 1233 |  San Francisco
1869  Tayla Barros              =  -0.60      163  |   -0.91 2326 |   +0.31 1193 |  -10.91 2157 |  Troy
1870  Leah Middleton            =  -0.60      206  |   +0.16 1351 |   -0.76 2303 |   -5.53 1828 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Madison Ruff              =  -0.60      153  |   -0.97 2373 |   +0.36 1134 |   -8.31 2010 |  Winthrop
1872  Chania Price              =  -0.60      159  |   +0.19 1311 |   -0.80 2332 |   +5.00 1046 |  North Texas
1873  Sarah Taub                =  -0.60       78  |   -1.48 2713 |   +0.87  651 |  -16.86 2457 |  McNeese
1874  Lexi Carlsen              =  -0.61      151  |   +0.31 1174 |   -0.92 2433 |   -5.17 1804 |  Drake
1875  Adriana Blazquez          =  -0.61      166  |   -0.57 2013 |   -0.04 1572 |   -2.76 1619 |  SIUE
1876  Mirembe Twehamye Montanan =  -0.61      180  |   +0.69  867 |   -1.30 2675 |  -16.40 2438 |  Utah St.
1877  Samari Bankhead           =  -0.61      131  |   +0.45 1074 |   -1.06 2538 |   -6.53 1887 |  Seton Hall
1878  Katie Duncan              =  -0.61      142  |   -0.17 1621 |   -0.44 2015 |   -7.57 1954 |  New Mexico
1879  Maria Anais Rodriguez     =  -0.62      167  |   -1.18 2537 |   +0.56  927 |   +0.41 1373 |  Xavier
1880  Dresha Moore              =  -0.62      146  |   -0.39 1814 |   -0.23 1777 |  -13.92 2300 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Desireck Nieves           =  -0.62      218  |   -1.00 2400 |   +0.39 1108 |  -15.38 2372 |  Stetson
1882  Sira Diarra               =  -0.62       79  |   -0.81 2251 |   +0.19 1320 |   -1.76 1549 |  Robert Morris
1883  Ava Card                  =  -0.62      107  |   +0.17 1330 |   -0.80 2335 |   +0.41 1372 |  Chattanooga
1884  Grace Hintz               =  -0.63      130  |   +0.99  676 |   -1.61 2800 |   -3.63 1684 |  Weber St.
1885  Vera Söderblom            =  -0.63      105  |   -0.67 2107 |   +0.04 1480 |   -9.30 2068 |  USC Upstate
1886  Deborah Ogayemi           =  -0.63      169  |   -1.07 2456 |   +0.44 1044 |   -2.25 1591 |  Sam Houston
1887  Aminata Sowe              =  -0.63      236  |   -0.30 1748 |   -0.33 1892 |   -2.97 1634 |  Louisiana
1888  Kasey Bretones            =  -0.64      198  |   +0.24 1265 |   -0.87 2394 |   -6.83 1913 |  Marist
1889  Tegan Young               =  -0.64      122  |   -0.26 1711 |   -0.38 1946 |   -3.65 1686 |  UC Davis
1890  Ella Kreuzer              =  -0.64      189  |   +0.09 1419 |   -0.73 2272 |   -2.94 1629 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Tyra Robinson             =  -0.64      109  |   -0.71 2159 |   +0.07 1435 |   -2.56 1606 |  SIUE
1892  Maya Woodson              =  -0.64      142  |   -0.83 2265 |   +0.19 1324 |   -9.64 2097 |  Hampton
1893  London Harvey             =  -0.64      119  |   -1.08 2463 |   +0.44 1049 |   -8.43 2017 |  Longwood
1894  Skyler Walker             =  -0.64      115  |   -1.13 2504 |   +0.49 1005 |  -15.95 2411 |  Stonehill
1895  Charia Smith              =  -0.65      225  |   +0.48 1042 |   -1.13 2583 |   -5.15 1801 |  Bradley
1896  Aidan Langley             =  -0.65      153  |   -0.05 1528 |   -0.59 2161 |   -0.89 1476 |  Loyola Maryland
1897  Marley Long               =  -0.65      125  |   -0.12 1579 |   -0.53 2108 |   -3.51 1673 |  William & Mary
1898  Averie Harding            =  -0.65      141  |   -0.35 1783 |   -0.30 1856 |   -0.38 1430 |  New Hampshire
1899  Quinn Boettinger          =  -0.65      130  |   -0.28 1726 |   -0.37 1939 |   -6.71 1906 |  Navy
1900  Kaitlin Cassidy           =  -0.65       97  |   +0.36 1138 |   -1.01 2510 |   -4.12 1728 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Brooklyn Vaughn           =  -0.66      205  |   +0.32 1167 |   -0.97 2477 |   -6.24 1867 |  Loyola Chicago
1902  Genevive Wedemeyer        =  -0.66      169  |   -0.50 1949 |   -0.16 1709 |   +1.86 1248 |  Bryant
1903  Hildur Gunnsteinsdóttir   =  -0.66      129  |   -0.48 1929 |   -0.17 1722 |   -5.29 1813 |  Boston U.
1904  Colleen Phiri             =  -0.66      226  |   -0.77 2206 |   +0.11 1408 |   -5.59 1829 |  Holy Cross
1905  Sydney-James Desroches    =  -0.66      170  |   -0.95 2350 |   +0.28 1220 |   -1.32 1513 |  ETSU
1906  Mia Hammonds              =  -0.67      174  |   -0.41 1838 |   -0.25 1808 |   -1.03 1487 |  UTSA
1907  Aoibhe Gormley            =  -0.67      145  |   -0.03 1511 |   -0.63 2192 |   -4.21 1739 |  Boston U.
1908  Kelian Cedano             =  -0.67      138  |   +0.26 1233 |   -0.93 2440 |   -6.79 1911 |  Hofstra
1909  Mary Gibbons              =  -0.67      193  |   -0.66 2096 |   -0.01 1541 |   -7.37 1945 |  Navy
1910  Lea Vukic                 =  -0.67      124  |   -1.23 2570 |   +0.56  928 |   +1.34 1295 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Charlotte Abraham         =  -0.67      164  |   -0.38 1807 |   -0.29 1847 |   -9.77 2107 |  Washington St.
1912  Jorynn Ross               =  -0.67      108  |   -0.35 1786 |   -0.32 1886 |   +8.70  812 |  Houston
1913  Keke Butler               =  -0.67      151  |   -1.11 2492 |   +0.44 1047 |   -8.07 1995 |  Fla. Atlantic
1914  Taylor Derkack            =  -0.67      113  |   -0.04 1519 |   -0.63 2190 |   -8.41 2015 |  Massachusetts
1915  Ella Wedin                =  -0.67       82  |   -0.73 2171 |   +0.05 1466 |   -9.34 2069 |  Saint Mary's (CA)
1916  Nuria Ausaverri           =  -0.68      103  |   +0.16 1345 |   -0.84 2368 |   -0.70 1458 |  Boston College
1917  Teriyah McFadden          =  -0.68      187  |   -1.67 2798 |   +0.99  571 |  -16.61 2447 |  LIU
1918  Alexis Riggs              =  -0.68      114  |   -0.24 1695 |   -0.44 2006 |   -3.06 1645 |  VCU
1919  Tatum Brown               =  -0.68      138  |   +0.29 1208 |   -0.96 2471 |   -7.83 1972 |  Jacksonville
1920  Fabiana Poindujour        =  -0.68      163  |   -0.16 1617 |   -0.52 2100 |  -10.74 2143 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Angelina Nice             =  -0.68      187  |   -0.75 2196 |   +0.07 1433 |   -8.16 2002 |  Radford
1922  Alex Covill               =  -0.69      136  |   -0.58 2018 |   -0.11 1651 |  -12.06 2213 |  Washington St.
1923  Avani Tella               =  -0.69      104  |   -1.50 2732 |   +0.81  703 |   -4.51 1756 |  Mercer
1924  Caitlyn Jones             =  -0.69      360  |   +0.67  881 |   -1.36 2700 |   +5.65 1003 |  UCF
1925  McKenna Johnson           =  -0.69       89  |   -0.75 2190 |   +0.06 1454 |   -6.70 1905 |  North Dakota St.
1926  Brynna Pukis              =  -0.69      108  |   -1.42 2683 |   +0.72  787 |   -0.11 1413 |  Idaho
1927  Nora Arozena              =  -0.70       72  |   -1.29 2603 |   +0.59  900 |   -4.73 1770 |  Boston College
1928  Genesis Harris            =  -0.70      127  |   -1.02 2422 |   +0.32 1176 |  -14.01 2305 |  Tennessee St.
1929  Alex Pirog                =  -0.70       90  |   -0.50 1955 |   -0.20 1747 |  -11.44 2180 |  Northern Colo.
1930  Jessie Joaquim            =  -0.71      187  |   -0.92 2336 |   +0.22 1294 |   -9.70 2101 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  MG Talle                  =  -0.71      178  |   -0.92 2331 |   +0.21 1302 |   -3.67 1687 |  Dayton
1932  Halle Dolliver            =  -0.71      185  |   +0.89  746 |   -1.60 2792 |   -5.41 1818 |  Omaha
1933  Caydence Hadley           =  -0.71      243  |   +0.33 1162 |   -1.04 2525 |   -1.15 1498 |  Siena
1934  Ruth Banjoko              =  -0.71      142  |   +0.21 1281 |   -0.93 2443 |  -17.16 2467 |  Ark.-Pine Bluff
1935  Belle Bramer              =  -0.71       79  |   -0.31 1755 |   -0.40 1978 |  -10.70 2141 |  Lehigh
1936  Amany Lopez               =  -0.72       80  |   -0.61 2047 |   -0.11 1655 |  -14.29 2319 |  UNC Asheville
1937  Breah Franks              =  -0.72       74  |   -0.60 2044 |   -0.12 1668 |  -13.20 2262 |  Queens (NC)
1938  Jasmine Nivar             =  -0.72      131  |   -1.03 2427 |   +0.31 1188 |   +6.06  982 |  Florida St.
1939  Abbie Boutilier           =  -0.72      171  |   -1.85 2846 |   +1.13  485 |  -16.13 2423 |  Eastern Ill.
1940  Anilys Rolon              =  -0.72      172  |   -0.68 2125 |   -0.04 1578 |   -5.72 1838 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Makayla Minshall          =  -0.72      131  |   -0.23 1681 |   -0.50 2075 |  -15.75 2399 |  Queens (NC)
1942  Lexi Carnegie             =  -0.73       84  |   -0.28 1735 |   -0.45 2017 |   +0.21 1392 |  Monmouth
1943  KK Brodie                 =  -0.73      184  |   -0.77 2210 |   +0.04 1479 |  -13.71 2287 |  Belmont
1944  Mary-Kate Tshibuabua      =  -0.73      204  |   +0.21 1289 |   -0.94 2457 |   -0.44 1438 |  George Mason
1945  Shelcie LeBlanc           =  -0.73      101  |   -0.70 2146 |   -0.03 1570 |   -7.21 1932 |  Nicholls
1946  Taylor Spencer            =  -0.73       77  |   -0.09 1559 |   -0.64 2201 |   -5.44 1823 |  Sam Houston
1947  Kristina Rakotobe         =  -0.74      150  |   -0.43 1871 |   -0.31 1865 |   -2.98 1635 |  UNC Greensboro
1948  Allison Clarke            =  -0.74      164  |   +1.11  600 |   -1.85 2867 |   +6.32  967 |  LMU (CA)
1949  Maria Messling            =  -0.74      112  |   -0.62 2061 |   -0.11 1664 |   -4.09 1724 |  Western Ill.
1950  Laila Abdurraqib          =  -0.74      140  |   +0.50 1022 |   -1.24 2648 |   -8.08 1996 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  ALEX.CROUSE               =  -0.74       93  |   -0.48 1927 |   -0.26 1812 |  -15.57 2386 |  SFA
1952  Cam Ward                  =  -0.74      145  |   +0.43 1089 |   -1.17 2605 |   -9.63 2096 |  Jacksonville St.
1953  Paige Engels              =  -0.75       97  |   -0.56 2006 |   -0.18 1728 |  -15.46 2379 |  Cornell
1954  Elauni Bennett            =  -0.75      189  |   -0.36 1791 |   -0.39 1958 |   -9.54 2088 |  Kansas City
1955  Taylor Ross               =  -0.75      121  |   +0.46 1063 |   -1.21 2631 |   -3.53 1676 |  UTSA
1956  Mari Milton               =  -0.75      282  |   -1.00 2394 |   +0.25 1258 |   -4.54 1758 |  Wichita St.
1957  Malaya Jones              =  -0.75      263  |   -1.23 2571 |   +0.48 1006 |   -3.16 1651 |  Louisiana
1958  MORGAN.COCHRAN            =  -0.75       73  |   -1.69 2805 |   +0.93  616 |   -4.02 1718 |  South Carolina St.
1959  Olivia Grgicevich Lassey  =  -0.75      174  |   -0.73 2175 |   -0.02 1559 |   -3.89 1701 |  Manhattan
1960  Lexi Sepulveda            =  -0.76      143  |   -1.00 2397 |   +0.25 1260 |  -14.74 2344 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Gracie Gallegos           =  -0.76      187  |   -0.65 2087 |   -0.10 1647 |   -1.31 1510 |  UC Irvine
1962  Cherish Haywood           =  -0.76      135  |   -0.27 1720 |   -0.49 2072 |   -7.34 1943 |  Radford
1963  Lena Walz                 =  -0.76      192  |   -0.52 1970 |   -0.24 1795 |   -9.03 2055 |  Mercyhurst
1964  Selenay Tanik             =  -0.76      202  |   -0.23 1684 |   -0.53 2111 |  -13.96 2302 |  Charleston So.
1965  Mimi Moon                 =  -0.76       75  |   -0.46 1904 |   -0.30 1863 |  -12.71 2243 |  Cal St. Fullerton
1966  Otaifo Esenabhalu         =  -0.76      124  |   -0.31 1751 |   -0.46 2027 |   +4.65 1067 |  North Texas
1967  Olivia Kulyk              =  -0.76      114  |   -0.53 1975 |   -0.24 1786 |  -10.79 2145 |  Fordham
1968  Briana Rivera             =  -0.76      220  |   -0.78 2221 |   +0.02 1503 |  -12.34 2224 |  Samford
1969  Amelia Raidaveta          =  -0.76       70  |   -0.48 1928 |   -0.28 1831 |  -12.69 2242 |  Nevada
1970  Olivia Tredrea            =  -0.77       72  |   +0.01 1477 |   -0.77 2312 |  -15.65 2390 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Asianae Nicholson         =  -0.77      130  |   -0.72 2168 |   -0.05 1580 |  -15.60 2387 |  Alabama A&M
1972  Mariah Sain               =  -0.77      207  |   -0.04 1515 |   -0.73 2280 |   -5.61 1831 |  Charlotte
1973  Anya George               =  -0.77      189  |   -1.37 2660 |   +0.60  890 |  -19.13 2566 |  Coppin St.
1974  Madison Ohm               =  -0.77      225  |   -0.07 1540 |   -0.70 2251 |   -7.41 1947 |  Marist
1975  Noelle Anthon             =  -0.77       76  |   -0.67 2115 |   -0.10 1643 |   -0.59 1448 |  Marquette
1976  Grace Sundback            =  -0.77      109  |   -1.10 2479 |   +0.32 1175 |   -6.43 1877 |  Siena
1977  Jermesha Frierson         =  -0.77      196  |   -1.09 2470 |   +0.32 1182 |   -2.49 1603 |  Arkansas St.
1978  Amiyah Donaldson          =  -0.78       84  |   -1.14 2509 |   +0.36 1138 |   -9.74 2104 |  Hampton
1979  Ashley Chea               =  -0.78      241  |   -0.08 1548 |   -0.70 2248 |   -0.47 1442 |  Princeton
1980  Cora Olsen                =  -0.78      147  |   -1.15 2514 |   +0.37 1129 |   -6.39 1874 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Rissi Smith               =  -0.78       87  |   +0.11 1397 |   -0.89 2412 |  -18.45 2531 |  Stonehill
1982  Chikae Desdunes           =  -0.78      111  |   -1.28 2596 |   +0.50  988 |   +5.71  997 |  Rutgers
1983  Ada Anamekwe              =  -0.78      179  |   -0.97 2380 |   +0.19 1322 |   -3.89 1702 |  Mercer
1984  Jizelle James             =  -0.78      110  |   -1.15 2518 |   +0.37 1132 |   -6.46 1880 |  Norfolk St.
1985  Naiya Carney              =  -0.79       96  |   -1.19 2546 |   +0.40 1095 |  -22.67 2689 |  A&M-Corpus Christi
1986  Mya Nicholson             =  -0.79      116  |   -0.96 2368 |   +0.17 1349 |  -14.01 2304 |  UNI
1987  Kayla Cleaveland          =  -0.80      260  |   -0.66 2092 |   -0.14 1687 |   -4.14 1729 |  Ga. Southern
1988  Tiarna Chambers-Desmond   =  -0.80      111  |   -0.80 2241 |   +0.00 1514 |   -4.76 1774 |  UNC Greensboro
1989  Katelyn Field             =  -0.80       76  |   -0.33 1772 |   -0.47 2034 |   -1.11 1493 |  Oregon St.
1990  Allie Roden               =  -0.80       83  |   -0.00 1487 |   -0.80 2330 |   +2.79 1195 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Kaylen Reed               =  -0.80      185  |   -0.39 1813 |   -0.41 1985 |   -3.28 1654 |  Western Ill.
1992  Morgan Borgstadt          =  -0.80      165  |   -1.52 2740 |   +0.71  792 |  -13.22 2264 |  UIW
1993  Addison Rhodes            =  -0.81      139  |   -0.44 1882 |   -0.37 1934 |   -3.29 1656 |  Fairfield
1994  Malvina Haziri            =  -0.81       91  |   -0.45 1889 |   -0.36 1925 |  -13.51 2277 |  Washington St.
1995  Jasmine Davis             =  -0.81      177  |   -0.83 2268 |   +0.02 1499 |  -15.80 2401 |  Ark.-Pine Bluff
1996  Cristina Osazuwa          =  -0.81      102  |   -0.14 1590 |   -0.67 2224 |   -1.56 1531 |  Kansas St.
1997  Emory Klatt               =  -0.81      162  |   +0.41 1108 |   -1.22 2639 |   -7.83 1971 |  Kent St.
1998  Sini Luukkonen            =  -0.82      175  |   -0.14 1591 |   -0.67 2228 |   -6.60 1892 |  Kent St.
1999  Kendall Scott             =  -0.82      130  |   -0.28 1730 |   -0.54 2117 |  -13.53 2278 |  Delaware
2000  Gabriella Morales         =  -0.82      113  |   -0.48 1931 |   -0.33 1898 |  -10.96 2160 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Karolina Ulan             =  -0.82       71  |   -0.37 1799 |   -0.45 2020 |  -13.46 2274 |  Arizona
2002  Jamiria Jones             =  -0.82      180  |   -0.81 2253 |   -0.00 1532 |   -4.65 1767 |  Ga. Southern
2003  Mame Kane                 =  -0.82      111  |   -1.00 2395 |   +0.18 1338 |  -29.36 2856 |  Texas Southern
2004  Asa Wolfram               =  -0.82       99  |   -1.22 2561 |   +0.40 1091 |   -3.63 1685 |  Idaho St.
2005  Ana Zesati                =  -0.82      105  |   -0.63 2062 |   -0.20 1745 |   -4.97 1788 |  Manhattan
2006  Aiyanna Culver            =  -0.83       76  |   -0.20 1653 |   -0.63 2188 |  -12.16 2215 |  ULM
2007  Elyse MacDonough          =  -0.83      162  |   -0.32 1767 |   -0.50 2091 |   -0.74 1465 |  St. Bonaventure
2008  Claire Gregwer            =  -0.83      247  |   -0.39 1825 |   -0.44 2007 |   -4.51 1755 |  Purdue Fort Wayne
2009  Laia Izquierdo Altimira   =  -0.83      114  |   -1.31 2619 |   +0.48 1010 |   -5.32 1814 |  Manhattan
2010  Savannah Robinson-Holmes  =  -0.83      138  |   -1.04 2434 |   +0.21 1300 |   -3.39 1663 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Catherine Gilwee          =  -0.83      255  |   +1.40  460 |   -2.24 2941 |   -1.75 1546 |  Vermont
2012  Ineivi Plata              =  -0.84      188  |   -0.54 1986 |   -0.30 1853 |  -15.84 2404 |  Saint Peter's
2013  Myah Hazelton             =  -0.84       99  |   -1.62 2776 |   +0.78  729 |   +8.28  838 |  Rice
2014  Indya Davis               =  -0.84      188  |   -1.18 2542 |   +0.35 1156 |  -23.73 2722 |  Central Mich.
2015  Alanna Neale              =  -0.84      261  |   -0.03 1510 |   -0.80 2343 |   -2.20 1586 |  Seattle U
2016  Nia Chima                 =  -0.84      152  |   -0.77 2208 |   -0.07 1606 |   -1.66 1539 |  UMass Lowell
2017  Dylande Innocent          =  -0.84       89  |   +0.32 1166 |   -1.16 2598 |  -17.46 2484 |  Presbyterian
2018  Kyaija Stewart            =  -0.84       85  |   -0.62 2056 |   -0.22 1770 |  -15.94 2410 |  Presbyterian
2019  Dianna Blake              =  -0.84       99  |   -0.98 2382 |   +0.13 1386 |  -26.37 2794 |  N.C. Central
2020  Sarah Baker               =  -0.84      120  |   -0.45 1897 |   -0.39 1963 |   -2.74 1617 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Comari Mitchell           =  -0.84       86  |   -1.36 2657 |   +0.52  975 |   -6.26 1869 |  Hofstra
2022  Carrington Jones          =  -0.84      214  |   +0.07 1438 |   -0.91 2425 |  -18.08 2513 |  Southeast Mo. St.
2023  Viktoria Ranisavljevic    =  -0.84      135  |   -0.69 2134 |   -0.16 1707 |   -3.33 1661 |  UAB
2024  Lili Harrison             =  -0.85       80  |   -1.15 2516 |   +0.30 1202 |   -9.52 2087 |  Wichita St.
2025  Enjulina Gonzalez         =  -0.85      209  |   +0.77  822 |   -1.61 2801 |  -13.59 2281 |  Penn St.
2026  Carly Sweazie             =  -0.85       82  |   -0.50 1956 |   -0.34 1910 |   -4.54 1759 |  NJIT
2027  Corniya Clay              =  -0.85      137  |   -0.92 2332 |   +0.07 1440 |   -8.62 2025 |  Canisius
2028  Hailey Smith              =  -0.85       86  |   -0.64 2073 |   -0.21 1754 |  -11.52 2186 |  IU Indy
2029  Audrey Shields            =  -0.85      124  |   -0.59 2029 |   -0.26 1817 |   -4.28 1743 |  Providence
2030  Quinn Eubank              =  -0.85      255  |   -0.33 1771 |   -0.52 2105 |  -12.67 2240 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aili Tanke                =  -0.85      201  |   -0.75 2185 |   -0.11 1650 |  -11.53 2187 |  Nevada
2032  Valencia Fontenelle-Posso =  -0.85      208  |   +0.04 1459 |   -0.89 2407 |  -17.75 2503 |  McNeese
2033  Kailee Beaudion-Foliaki   =  -0.86      160  |   -0.10 1560 |   -0.76 2304 |   -1.23 1505 |  Northeastern
2034  Alex Brown                =  -0.86       82  |   -0.68 2118 |   -0.18 1730 |   -0.27 1427 |  Stony Brook
2035  SAMIAH.PUCKETT            =  -0.86       81  |   -0.65 2079 |   -0.21 1761 |   -9.19 2061 |  South Carolina St.
2036  Shakirah Edwards          =  -0.86      190  |   -1.34 2638 |   +0.48 1018 |  -13.01 2254 |  Troy
2037  Miya Giles-Jones          =  -0.86       87  |   -0.10 1567 |   -0.76 2300 |  -18.95 2558 |  Florida A&M
2038  Camri Hobbs               =  -0.86      107  |   -0.47 1916 |   -0.39 1969 |   +0.45 1369 |  Western Caro.
2039  Madison Bob               =  -0.87      181  |   +0.00 1479 |   -0.87 2391 |   -2.35 1596 |  George Mason
2040  Charish Thompson          =  -0.87      141  |   -0.79 2232 |   -0.08 1624 |   -7.04 1924 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Alexa Washington          =  -0.87      152  |   -0.24 1692 |   -0.63 2193 |   -4.17 1734 |  North Florida
2042  Ciniya Moore              =  -0.88      127  |   -0.15 1600 |   -0.73 2282 |   -0.94 1481 |  Yale
2043  Abigail Holtman           =  -0.88      180  |   -0.74 2183 |   -0.14 1683 |   -4.30 1744 |  Mercer
2044  Eva Wilkerson             =  -0.88      179  |   -1.56 2756 |   +0.68  820 |   -9.59 2093 |  Towson
2045  Tabi Clark                =  -0.88       88  |   -1.51 2736 |   +0.62  861 |   -9.61 2095 |  Utah Valley
2046  Laura Molnárová           =  -0.89      106  |   +0.35 1146 |   -1.23 2646 |  -20.94 2645 |  LIU
2047  Mia Gaines                =  -0.89       73  |   -0.72 2164 |   -0.17 1715 |   -7.00 1921 |  Southern Ill.
2048  Amina Gray                =  -0.89      245  |   -0.89 2316 |   -0.00 1530 |   -1.89 1559 |  Arkansas St.
2049  Sofia Moschen             =  -0.89       71  |   -1.05 2438 |   +0.16 1365 |  -21.56 2663 |  Stetson
2050  Wilma Tuomi               =  -0.89      141  |   -1.07 2450 |   +0.17 1340 |   -6.55 1888 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Danijela Kujovic          =  -0.89       82  |   -0.23 1685 |   -0.66 2213 |  -17.56 2492 |  Long Beach St.
2052  Sa'lah Hemingway          =  -0.89      138  |   +0.25 1253 |   -1.14 2591 |   -6.69 1902 |  Howard
2053  Audrey Bhesania           =  -0.89      103  |   -0.79 2227 |   -0.11 1653 |  -10.75 2144 |  Saint Mary's (CA)
2054  Eirny Erinugha            =  -0.90       72  |   -0.81 2247 |   -0.08 1630 |  -13.05 2255 |  Columbia
2055  Riley Stack               =  -0.90      227  |   +1.57  395 |   -2.47 2964 |   -5.62 1832 |  Old Dominion
2056  Jenna Cook                =  -0.90       81  |   -0.55 1998 |   -0.34 1907 |  -14.26 2318 |  Central Ark.
2057  Camille Wiley             =  -0.90      117  |   -1.24 2572 |   +0.34 1161 |  -24.28 2740 |  LIU
2058  Ava Locklear              =  -0.90      204  |   -0.89 2319 |   -0.01 1537 |   +1.28 1300 |  NJIT
2059  Jaeda Wilson              =  -0.91      140  |   -0.56 2000 |   -0.35 1913 |   -5.05 1795 |  George Washington
2060  Kelsey Langston           =  -0.91      180  |   -1.04 2437 |   +0.14 1384 |  -11.78 2203 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Lucia Navarro             =  -0.91      111  |   -0.85 2287 |   -0.05 1589 |  -15.71 2394 |  Tarleton St.
2062  Alli Harness              =  -0.91       84  |   -0.85 2284 |   -0.06 1595 |   -4.05 1721 |  Western Mich.
2063  Nya Burns                 =  -0.91      142  |   -0.97 2377 |   +0.06 1447 |   -1.73 1544 |  UAB
2064  Maren Schmotzer           =  -0.91      140  |   -1.01 2412 |   +0.11 1411 |  -13.22 2263 |  UNI
2065  Ellery Minch              =  -0.91       73  |   -0.48 1924 |   -0.43 2003 |  -10.96 2161 |  Western Ky.
2066  Hannah Griffin            =  -0.91      249  |   +0.49 1028 |   -1.40 2720 |   -6.43 1876 |  Holy Cross
2067  Gentry Baldwin            =  -0.91      247  |   +0.04 1454 |   -0.95 2463 |  -15.43 2377 |  Oral Roberts
2068  Kendall Eddy              =  -0.91      245  |   -0.43 1866 |   -0.49 2061 |   -6.15 1864 |  Holy Cross
2069  Anna McCarn               =  -0.91      122  |   -1.26 2581 |   +0.35 1154 |  -15.56 2385 |  Lindenwood
2070  Rania Curry               =  -0.91      109  |   -0.44 1885 |   -0.47 2036 |  -18.55 2539 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Laura Ring                =  -0.92      137  |   -0.19 1648 |   -0.72 2266 |   -4.80 1779 |  Manhattan
2072  Jessica Borders           =  -0.92       86  |   -0.35 1784 |   -0.57 2142 |  -17.72 2502 |  UTRGV
2073  Kailani Lindsey           =  -0.92      139  |   -0.43 1876 |   -0.49 2067 |   +0.96 1333 |  Eastern Ky.
2074  Giselle Eke               =  -0.92       93  |   +0.25 1251 |   -1.17 2604 |  -17.15 2465 |  West Florida
2075  Damara Allen              =  -0.92      159  |   -0.83 2264 |   -0.10 1642 |   -3.33 1660 |  UTSA
2076  Kayanna Cox               =  -0.92      142  |   +0.09 1413 |   -1.02 2511 |  -13.56 2280 |  UIW
2077  Lea Bartelme              =  -0.93      108  |   -0.51 1960 |   -0.42 1991 |   +6.41  957 |  Maryland
2078  Tuana Coskun              =  -0.93      169  |   -0.68 2121 |   -0.25 1806 |   -3.96 1709 |  East Carolina
2079  Myriam Traore             =  -0.93      226  |   -0.55 1992 |   -0.38 1953 |   -1.16 1500 |  Robert Morris
2080  Raegan Starks             =  -0.93      156  |   +0.20 1307 |   -1.13 2580 |  -12.59 2238 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Kylie Morris              =  -0.93      117  |   -0.71 2158 |   -0.23 1774 |  -15.14 2364 |  LIU
2082  Autumn Simon              =  -0.94      115  |   -1.17 2534 |   +0.24 1273 |  -22.73 2690 |  Delaware St.
2083  Jada Leonard              =  -0.94       94  |   -1.04 2429 |   +0.10 1418 |   -6.03 1856 |  Youngstown St.
2084  Noelia Mourino            =  -0.94      108  |   -0.80 2234 |   -0.15 1696 |   +0.41 1374 |  San Francisco
2085  Catie Klemm               =  -0.94       70  |   -0.59 2028 |   -0.36 1919 |  -14.82 2350 |  Marist
2086  Liz Murphy                =  -0.94       72  |   -0.16 1613 |   -0.78 2321 |   -8.27 2005 |  UT Arlington
2087  Stephany Goncalves        =  -0.94      160  |   -0.86 2288 |   -0.09 1637 |  -12.92 2248 |  Tarleton St.
2088  Kamryn Doty               =  -0.95      153  |   -1.33 2626 |   +0.38 1113 |   -4.74 1771 |  Elon
2089  Arissa Jenkins            =  -0.95       75  |   -0.17 1622 |   -0.78 2315 |  -13.86 2295 |  Kennesaw St.
2090  Sophia Loden              =  -0.95      166  |   -0.41 1839 |   -0.54 2115 |  -16.83 2455 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Lisa Thompson             =  -0.95      161  |   -0.45 1894 |   -0.50 2077 |  -19.26 2569 |  Utah St.
2092  Savannah Curry            =  -0.95      134  |   -0.98 2385 |   +0.03 1488 |   +0.57 1359 |  South Fla.
2093  Jadyn Fife                =  -0.95      143  |   -0.42 1845 |   -0.54 2119 |   -7.39 1946 |  East Texas A&M
2094  Zyriah Price              =  -0.95      136  |   -0.42 1847 |   -0.54 2118 |   -8.85 2035 |  Hawaii
2095  Drew Alexander            =  -0.96       78  |   -0.56 2004 |   -0.39 1967 |  -22.16 2676 |  N.C. A&T
2096  Ashanti Dias              =  -0.96       89  |   -1.01 2404 |   +0.05 1468 |  -18.52 2536 |  Long Beach St.
2097  Ella Mahaffey             =  -0.96      131  |   -0.84 2276 |   -0.12 1667 |   -9.38 2071 |  Colgate
2098  Shayla Cordis             =  -0.96       87  |   -0.28 1732 |   -0.68 2234 |  -17.62 2495 |  Northern Ariz.
2099  Skylar Durley             =  -0.96      147  |   -0.19 1646 |   -0.77 2310 |  -12.60 2239 |  Penn St.
2100  Ryann Jennings            =  -0.96      211  |   -0.01 1488 |   -0.95 2465 |   -3.13 1648 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Oralye Kiefer             =  -0.96      159  |   -0.71 2161 |   -0.25 1804 |  -11.61 2192 |  Sacred Heart
2102  Bailey Hape               =  -0.96      100  |   -0.70 2144 |   -0.27 1822 |  -17.55 2491 |  Samford
2103  Mariah Cross              =  -0.97      129  |   -0.21 1665 |   -0.75 2296 |   -2.48 1602 |  Temple
2104  Teyahna Bond              =  -0.97      154  |   -0.00 1484 |   -0.97 2474 |  -12.48 2231 |  Hawaii
2105  Mylee Stiefel             =  -0.97       75  |   -1.50 2727 |   +0.52  971 |  -10.27 2126 |  Western Ill.
2106  Akilah Shelton            =  -0.97      182  |   -1.41 2682 |   +0.43 1053 |   -5.07 1796 |  Bethune-Cookman
2107  Isa Grant                 =  -0.97      100  |   +0.81  794 |   -1.79 2847 |  -10.87 2154 |  Navy
2108  Sara Barhoum              =  -0.98      149  |   -0.08 1554 |   -0.90 2416 |  -11.57 2190 |  Portland St.
2109  Raina McGowens            =  -0.98      202  |   -0.68 2117 |   -0.30 1861 |   -0.22 1425 |  Furman
2110  Alena Cofield             =  -0.98       98  |   -0.60 2042 |   -0.38 1947 |   -9.59 2092 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kylee Hunt                =  -0.98      212  |   -1.73 2823 |   +0.75  762 |   -9.52 2084 |  ULM
2112  Va'Nyah Otey              =  -0.98      155  |   -0.56 2003 |   -0.42 1992 |  -10.89 2155 |  Central Conn. St.
2113  Sanyiah Littlejohn        =  -0.98      123  |   +0.40 1112 |   -1.39 2710 |  -10.12 2122 |  Delaware
2114  Nyaluak Dak               =  -0.99       80  |   -0.58 2023 |   -0.40 1976 |  -10.39 2133 |  Omaha
2115  Aina Grane Torres         =  -0.99      144  |   -1.40 2678 |   +0.41 1077 |   -7.75 1967 |  Boston U.
2116  Jasmine Fearne            =  -0.99      102  |   +0.34 1153 |   -1.33 2689 |  -16.01 2417 |  Wright St.
2117  Gianna Angiolet           =  -0.99      120  |   -1.11 2490 |   +0.12 1401 |  -18.29 2524 |  UTRGV
2118  Jada Cook                 =  -0.99      105  |   +0.05 1444 |   -1.05 2528 |   -2.24 1589 |  Stony Brook
2119  Fernanda Ovalle           =  -1.00      210  |   -0.72 2163 |   -0.28 1837 |  -19.01 2559 |  Eastern Mich.
2120  Juju Leroux               =  -1.00      190  |   -1.55 2751 |   +0.55  942 |   -8.84 2034 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Dani Guedet               =  -1.01      140  |   -0.12 1578 |   -0.89 2405 |  -13.39 2272 |  Valparaiso
2122  Emma Zuccon               =  -1.01      111  |   -0.16 1610 |   -0.85 2378 |   -7.57 1953 |  UAlbany
2123  Mikayla Johnson           =  -1.01       86  |   +0.01 1476 |   -1.02 2514 |   +5.14 1036 |  UCF
2124  Destinee Salgado          =  -1.01       71  |   +0.06 1442 |   -1.07 2544 |  -12.44 2227 |  Charlotte
2125  Jazlyn Powell             =  -1.01       70  |   -0.62 2059 |   -0.39 1964 |  -20.76 2640 |  Lindenwood
2126  Amina Traore              =  -1.02      186  |   -0.07 1545 |   -0.94 2456 |   -1.91 1560 |  Marquette
2127  Kamryn Corporan           =  -1.02      172  |   -0.10 1561 |   -0.92 2435 |   -8.87 2038 |  Jacksonville St.
2128  Asia Wilson               =  -1.02      248  |   -0.45 1888 |   -0.57 2141 |   -5.92 1848 |  Buffalo
2129  Tracey Bershers           =  -1.02      112  |   -0.54 1984 |   -0.48 2052 |  -11.02 2164 |  Kennesaw St.
2130  Jayda Queeley             =  -1.02       82  |   -0.35 1785 |   -0.67 2223 |   -2.13 1581 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Meghan Gentile            =  -1.02      180  |   +0.52 1007 |   -1.54 2763 |   -3.74 1692 |  West Ga.
2132  Mia Gestosani             =  -1.02      225  |   -1.65 2786 |   +0.62  867 |   +1.59 1266 |  NJIT
2133  Trinity Massenberg        =  -1.02      129  |   -0.39 1821 |   -0.63 2191 |   -4.56 1760 |  George Mason
2134  Tyja Beans                =  -1.02      115  |   -0.18 1635 |   -0.85 2377 |  -10.58 2138 |  Col. of Charleston
2135  Taler Thornton            =  -1.03      173  |   -0.29 1740 |   -0.73 2284 |  -12.81 2245 |  Jackson St.
2136  Anyra Wilson              =  -1.03      226  |   -1.10 2478 |   +0.07 1438 |   -7.71 1961 |  Nicholls
2137  Layla Gold                =  -1.03      138  |   -0.71 2156 |   -0.32 1882 |  -16.79 2451 |  Oakland
2138  Karissa Antoine           =  -1.03      157  |   -0.14 1593 |   -0.89 2406 |   -4.99 1791 |  Siena
2139  Sol Depetris              =  -1.03      107  |   +0.28 1215 |   -1.31 2679 |   -2.97 1633 |  Bowling Green
2140  Bailey Tabeling           =  -1.03      155  |   -0.12 1575 |   -0.92 2434 |   -6.99 1920 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Anaya Harris              =  -1.03      112  |   -0.17 1618 |   -0.87 2390 |   -9.11 2059 |  Marshall
2142  Anna Becker               =  -1.04      191  |   -0.68 2129 |   -0.36 1922 |   -4.19 1735 |  Drake
2143  N'na Konate               =  -1.04       95  |   -0.48 1932 |   -0.56 2135 |   -7.24 1937 |  George Washington
2144  Sravya Janapati           =  -1.05      145  |   -0.70 2143 |   -0.35 1914 |   -8.05 1992 |  Brown
2145  Sofia Vitucci             =  -1.05      204  |   +0.52 1004 |   -1.56 2770 |   -7.02 1923 |  Canisius
2146  Maddie Moody              =  -1.05      135  |   +0.14 1371 |   -1.19 2620 |   -7.93 1980 |  Marshall
2147  Jade Clack                =  -1.05      171  |   -0.68 2126 |   -0.37 1930 |   +8.85  803 |  Tulsa
2148  Bojana Radnjic            =  -1.05      156  |   -1.50 2733 |   +0.45 1036 |   -3.80 1696 |  Idaho St.
2149  Violet McNece             =  -1.05      226  |   -1.59 2769 |   +0.54  956 |  -12.17 2218 |  Lindenwood
2150  Sydney Pettis             =  -1.05       79  |   -0.94 2344 |   -0.12 1666 |  -34.27 2915 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Malohni Warren            =  -1.06       76  |   -0.80 2238 |   -0.26 1811 |  -19.39 2576 |  CSU Bakersfield
2152  Madison Ayers             =  -1.06      189  |   +0.45 1071 |   -1.51 2758 |  -17.81 2505 |  Southeast Mo. St.
2153  Maleyni Tolliver          =  -1.06      139  |   -0.16 1608 |   -0.90 2420 |  -16.82 2453 |  San Jose St.
2154  Tylissa Henderson         =  -1.07      143  |   +0.53  981 |   -1.60 2788 |  -11.20 2168 |  Grambling
2155  Janyah Bohanon            =  -1.07      230  |   +0.04 1457 |   -1.10 2563 |  -15.82 2403 |  Eastern Ill.
2156  Summer Faleafa            =  -1.07      163  |   -1.17 2531 |   +0.10 1412 |   -9.49 2080 |  ULM
2157  Jacei Denley              =  -1.07      171  |   -0.70 2150 |   -0.37 1937 |  -17.19 2468 |  Lamar University
2158  Anistan Leu               =  -1.07       97  |   -0.52 1968 |   -0.55 2128 |   -9.43 2076 |  Omaha
2159  Arynn Finley              =  -1.07      156  |   -1.70 2811 |   +0.62  866 |   -7.75 1966 |  Arizona
2160  Chloe Chard Peloquin      =  -1.08      142  |   -0.70 2142 |   -0.39 1955 |  -19.93 2604 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kamrah Banks              =  -1.08       76  |   -1.76 2831 |   +0.68  818 |  -20.03 2610 |  Penn St.
2162  Mya Zaccagnini            =  -1.08       89  |   +0.72  850 |   -1.81 2854 |  -19.30 2572 |  Iona
2163  Jade Crook                =  -1.09      129  |   -0.54 1985 |   -0.55 2126 |   +4.71 1062 |  Colorado
2164  Ify Nwaobi                =  -1.09      121  |   -1.09 2476 |   +0.00 1519 |   -9.86 2112 |  Liberty
2165  Megan Campbell            =  -1.09       87  |   +0.26 1240 |   -1.35 2695 |  -15.19 2367 |  Wright St.
2166  Hannah Moss               =  -1.09      106  |   -0.42 1856 |   -0.67 2229 |   -2.75 1618 |  Western Caro.
2167  My'Asia Young             =  -1.09      124  |   -0.81 2249 |   -0.28 1830 |   -0.60 1451 |  Western Caro.
2168  Laryn Scott               =  -1.10      176  |   -0.61 2049 |   -0.49 2063 |   -6.92 1917 |  Nicholls
2169  Lucy Hood                 =  -1.10      119  |   -0.11 1570 |   -0.99 2485 |   -4.76 1775 |  ETSU
2170  Zoe Richardson            =  -1.10       79  |   -1.07 2452 |   -0.03 1568 |  -14.12 2309 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jayci Allen               =  -1.10      200  |   +0.77  820 |   -1.87 2874 |   -0.41 1434 |  Indiana St.
2172  Lara Langermann           =  -1.11      249  |   -1.04 2428 |   -0.07 1612 |   -2.68 1613 |  UAlbany
2173  Frances Anyakudo          =  -1.11       75  |   -1.03 2426 |   -0.08 1622 |  -27.87 2826 |  Alcorn
2174  Leila Nunez               =  -1.11      234  |   -0.75 2193 |   -0.36 1921 |  -14.87 2351 |  LIU
2175  Kearra Jones              =  -1.11      136  |   -1.06 2448 |   -0.05 1582 |   -7.71 1962 |  Howard
2176  Tiana Thompson            =  -1.11      190  |   -0.32 1763 |   -0.79 2328 |   -8.67 2028 |  La Salle
2177  Laura Frances Willis      =  -1.11      113  |   -0.34 1780 |   -0.77 2309 |  -20.33 2622 |  A&M-Corpus Christi
2178  Mia Galbraith             =  -1.11       93  |   -0.94 2347 |   -0.17 1719 |  -12.48 2232 |  Northern Colo.
2179  Milly Sharp               =  -1.11       99  |   +0.05 1445 |   -1.17 2599 |   -0.81 1471 |  Boise St.
2180  Lucia Moreno              =  -1.11       80  |   -0.75 2187 |   -0.37 1932 |  -19.83 2599 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Emma Bryant               =  -1.12      102  |   -2.14 2905 |   +1.02  551 |   -7.99 1986 |  Idaho St.
2182  Precious Omoshola         =  -1.12      111  |   -0.63 2064 |   -0.49 2060 |   -9.37 2070 |  Fordham
2183  Dariasia Pitts            =  -1.12      145  |   -1.72 2820 |   +0.61  884 |  -14.13 2310 |  UNC Asheville
2184  Emily Monson              =  -1.12      169  |   -0.34 1777 |   -0.78 2316 |   -9.52 2086 |  Jacksonville St.
2185  Delaney Arredondo         =  -1.12       85  |   -1.04 2430 |   -0.08 1626 |  -13.15 2258 |  Nevada
2186  Savannah Rowland          =  -1.12       94  |   -0.79 2233 |   -0.33 1896 |  -26.85 2804 |  Bellarmine
2187  Stephanie Utomi           =  -1.12      187  |   -1.12 2493 |   -0.01 1535 |   -9.47 2079 |  Detroit Mercy
2188  Ema Karim                 =  -1.13      146  |   +0.12 1392 |   -1.25 2653 |   -6.69 1904 |  Hofstra
2189  Tasha Chudy               =  -1.13      140  |   +0.19 1320 |   -1.31 2684 |  -11.49 2183 |  Lafayette
2190  Khloe Lemon               =  -1.13      142  |   -0.82 2257 |   -0.31 1866 |   -0.56 1446 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Maddie Fitzpatrick        =  -1.13      274  |   -0.65 2078 |   -0.48 2051 |   -5.76 1840 |  Maine
2192  Kitali Youmans            =  -1.13      111  |   -0.80 2240 |   -0.33 1891 |  -15.88 2406 |  Chicago St.
2193  Maja Rohkohl              =  -1.13       75  |   -0.49 1944 |   -0.64 2196 |   -4.74 1772 |  Duquesne
2194  Amaya Williams            =  -1.13      113  |   -0.47 1914 |   -0.66 2217 |   -5.66 1836 |  UT Arlington
2195  Erika Mace                =  -1.13      233  |   -0.30 1747 |   -0.83 2360 |  -13.11 2257 |  San Jose St.
2196  Kaila Francis             =  -1.14      123  |   -1.17 2536 |   +0.04 1482 |  -11.61 2194 |  Colgate
2197  Nicole Melious            =  -1.14      298  |   +0.58  941 |   -1.71 2820 |   -1.30 1509 |  Siena
2198  MD Ntambue                =  -1.14      238  |   -0.64 2074 |   -0.49 2070 |   -7.99 1985 |  Loyola Chicago
2199  Jada Graves               =  -1.14      117  |   -1.68 2800 |   +0.54  955 |  -18.56 2540 |  Lamar University
2200  Amiyah Ferguson           =  -1.14      137  |   -1.24 2575 |   +0.10 1414 |   -3.46 1669 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Rosa Smith                =  -1.14      105  |   -0.87 2297 |   -0.27 1827 |   -7.76 1968 |  UC San Diego
2202  Nikola Zdenkova           =  -1.14       89  |   -0.51 1959 |   -0.64 2195 |  -18.85 2552 |  Saint Peter's
2203  Dylan Philip              =  -1.14       81  |   -1.22 2558 |   +0.08 1431 |  -18.50 2534 |  Montana St.
2204  Kylie Marshall            =  -1.14      135  |   -1.25 2580 |   +0.11 1406 |   +3.02 1177 |  Southern Miss.
2205  Elizabeth Archer          =  -1.15       86  |   +0.14 1372 |   -1.29 2671 |  -15.39 2374 |  American
2206  Britiya Curtis            =  -1.15      232  |   -1.09 2472 |   -0.06 1596 |   -8.03 1990 |  Nicholls
2207  Denver Anderson           =  -1.15      116  |   -1.63 2780 |   +0.48 1009 |   -7.22 1934 |  Southern Utah
2208  Meegan Fahy               =  -1.15      160  |   -0.84 2272 |   -0.31 1874 |   -6.52 1885 |  Purdue Fort Wayne
2209  Kayden Clark              =  -1.15      143  |   -0.16 1606 |   -1.00 2498 |  -19.04 2560 |  Le Moyne
2210  Mecca Alexander           =  -1.16       72  |   +0.05 1449 |   -1.21 2630 |  -28.47 2836 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Clarke Jackson            =  -1.16      191  |   -1.13 2507 |   -0.02 1561 |  -10.83 2150 |  Cornell
2212  Naomi Wilson              =  -1.16       95  |   -2.00 2882 |   +0.83  685 |  -25.96 2784 |  Merrimack
2213  Brooklyn Fely             =  -1.17      141  |   -0.47 1920 |   -0.69 2245 |   -5.22 1810 |  Southern Utah
2214  Eva DeChent               =  -1.17      233  |   -1.02 2418 |   -0.15 1698 |   -1.49 1527 |  San Diego St.
2215  Alia Cordone              =  -1.17       72  |   -0.88 2312 |   -0.28 1839 |   -6.84 1914 |  New Hampshire
2216  Carla Ramirez             =  -1.17      240  |   -0.90 2322 |   -0.27 1826 |  -11.50 2185 |  New Haven
2217  Rubi Gray                 =  -1.18      149  |   -0.85 2286 |   -0.32 1887 |   -0.44 1437 |  Fresno St.
2218  Emily VanTimmeren         =  -1.18      111  |   -1.01 2402 |   -0.17 1717 |   -4.88 1785 |  Western Mich.
2219  Mya Hamilton              =  -1.18      112  |   -0.53 1982 |   -0.65 2203 |  -11.95 2210 |  Winthrop
2220  April Edwards             =  -1.18      173  |   -0.42 1846 |   -0.77 2308 |   -7.73 1964 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Cassidy Gladney           =  -1.18      158  |   -0.41 1841 |   -0.77 2313 |  -14.36 2321 |  Jackson St.
2222  Dekyra Mitchell           =  -1.18       98  |   -0.29 1742 |   -0.89 2409 |  -24.95 2755 |  Alcorn
2223  Kennedy Younkin           =  -1.19      125  |   -1.04 2431 |   -0.14 1692 |  -24.28 2741 |  Northern Ky.
2224  Taylor Johnson            =  -1.19      101  |   -0.87 2300 |   -0.32 1877 |  -26.60 2798 |  Central Mich.
2225  Zia-Daye Anderson         =  -1.19      185  |   +0.23 1267 |   -1.42 2729 |   +0.24 1389 |  Boise St.
2226  Amelia Hobson             =  -1.19      192  |   +0.54  977 |   -1.73 2831 |   -8.12 1997 |  FGCU
2227  Meioshe Mason             =  -1.20      123  |   -0.41 1835 |   -0.79 2324 |  -16.84 2456 |  Eastern Ill.
2228  Nariah Nelson             =  -1.20       75  |   -1.08 2459 |   -0.12 1671 |  -10.64 2140 |  Furman
2229  Makayla Jackson           =  -1.20      251  |   -0.96 2371 |   -0.24 1797 |   -9.01 2051 |  Detroit Mercy
2230  Diana Szakolczi           =  -1.21      165  |   -0.95 2360 |   -0.26 1809 |  -27.38 2818 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Madison Williams          =  -1.21      104  |   -0.24 1689 |   -0.97 2475 |  -17.39 2479 |  UIW
2232  Ugne Sirtautaite          =  -1.21      176  |   -0.85 2279 |   -0.37 1931 |   -7.87 1976 |  Fordham
2233  Naomi Benson              =  -1.21       81  |   -1.06 2444 |   -0.15 1702 |   -4.28 1741 |  Cincinnati
2234  Terren Coffil             =  -1.21      229  |   +0.39 1118 |   -1.61 2797 |   -9.55 2090 |  South Alabama
2235  Maddie Rice               =  -1.21      160  |   -0.02 1496 |   -1.20 2626 |   -1.98 1565 |  UMass Lowell
2236  Christa Ramos             =  -1.22       75  |   -0.69 2135 |   -0.53 2109 |  -17.94 2507 |  Central Conn. St.
2237  Ella Corry                =  -1.22      233  |   +0.18 1326 |   -1.40 2718 |   -6.72 1907 |  Buffalo
2238  Saniah Tyler              =  -1.22      196  |   -1.08 2462 |   -0.14 1684 |  -13.76 2293 |  Lindenwood
2239  Kamora Morgan             =  -1.22      196  |   -0.04 1518 |   -1.18 2610 |  -16.51 2443 |  Morehead St.
2240  Trinity Vance             =  -1.22      254  |   +0.14 1370 |   -1.37 2702 |   -5.48 1825 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Payton Miller             =  -1.22      177  |   -0.67 2113 |   -0.55 2130 |  -16.45 2442 |  Northwestern St.
2242  Esther Kursite            =  -1.22      125  |   -0.46 1911 |   -0.76 2305 |   -8.84 2033 |  South Alabama
2243  Jasmine Perry             =  -1.23      140  |   +0.34 1151 |   -1.57 2772 |  -11.13 2166 |  Loyola Chicago
2244  Kiera Neal                =  -1.23      103  |   -1.48 2715 |   +0.25 1255 |   -7.83 1973 |  Bethune-Cookman
2245  Amy Kurkowski             =  -1.23      142  |   -0.68 2127 |   -0.55 2127 |  -16.68 2449 |  North Ala.
2246  Riley Milausnic           =  -1.23       80  |   -1.27 2593 |   +0.04 1481 |  -19.37 2574 |  UNC Asheville
2247  Zoe Guice                 =  -1.24      239  |   -0.24 1691 |   -0.99 2495 |  -18.51 2535 |  Eastern Mich.
2248  Sana'a Garrett            =  -1.24      152  |   -1.20 2552 |   -0.04 1577 |  -12.47 2229 |  Norfolk St.
2249  Destiny Robinson          =  -1.25      140  |   -0.35 1788 |   -0.89 2413 |   -6.28 1870 |  Toledo
2250  Reagan Jackson            =  -1.25      113  |   -1.04 2436 |   -0.21 1757 |   -7.70 1959 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jolie Bonderer            =  -1.25      167  |   -2.05 2890 |   +0.80  719 |  -20.56 2630 |  Southeast Mo. St.
2252  Diamond Hunter            =  -1.26       83  |   -0.60 2045 |   -0.65 2207 |  -35.83 2929 |  Southern U.
2253  Rachel Griffin            =  -1.26       99  |   -1.35 2647 |   +0.09 1422 |  -22.19 2678 |  Alabama St.
2254  Hailey Jackson            =  -1.26      155  |   -0.57 2010 |   -0.69 2246 |   -2.22 1587 |  UAB
2255  Venla Ulander             =  -1.26      126  |   -1.28 2597 |   +0.02 1500 |  -18.75 2547 |  North Ala.
2256  Nalyce Dudley             =  -1.26      209  |   -1.74 2828 |   +0.48 1013 |  -13.25 2267 |  Sacred Heart
2257  Elana Weisman             =  -1.27      243  |   -0.22 1671 |   -1.05 2530 |   -3.31 1658 |  Bucknell
2258  Ella Averill              =  -1.27      118  |   -0.95 2361 |   -0.32 1875 |   -9.99 2118 |  Fordham
2259  Chloe Parker              =  -1.27       75  |   -0.85 2281 |   -0.42 1998 |  -11.28 2172 |  Air Force
2260  Laynee Torres-Kahapea     =  -1.27      240  |   -0.06 1534 |   -1.21 2632 |  -12.09 2214 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Mya Cotto                 =  -1.27      190  |   -1.18 2540 |   -0.09 1640 |  -15.14 2362 |  Little Rock
2262  Aina Perez Mesquida       =  -1.28      122  |   -1.21 2557 |   -0.06 1604 |   -9.38 2073 |  Rider
2263  Isys Dunphy               =  -1.28       81  |   -0.77 2211 |   -0.50 2088 |  -16.70 2450 |  Central Conn. St.
2264  Kristian Hieskill         =  -1.28      116  |   -0.17 1623 |   -1.11 2570 |  -17.84 2506 |  Tarleton St.
2265  Pearson McVay             =  -1.28       80  |   -1.13 2499 |   -0.15 1701 |  -22.03 2672 |  Little Rock
2266  Emma Kirby                =  -1.28      175  |   -1.18 2539 |   -0.10 1644 |  -13.22 2265 |  Sacred Heart
2267  Ashantay Noble            =  -1.28      147  |   -1.47 2709 |   +0.19 1319 |  -15.28 2370 |  Queens (NC)
2268  Madisyn Moore-Nicholson   =  -1.28      126  |   -0.61 2052 |   -0.67 2222 |  -11.73 2199 |  American
2269  Lauren Gerken             =  -1.28      214  |   -0.17 1626 |   -1.11 2573 |   +0.53 1364 |  Bowling Green
2270  Taryn Bond                =  -1.28      148  |   -1.27 2592 |   -0.01 1544 |  -12.42 2225 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Sophia Georgiades         =  -1.29      186  |   -0.77 2212 |   -0.51 2098 |   -6.52 1886 |  Boston U.
2272  Mya Jones                 =  -1.29      123  |   +0.13 1379 |   -1.43 2730 |   -6.86 1915 |  West Ga.
2273  Dionne Madjo              =  -1.29      141  |   -0.92 2335 |   -0.37 1936 |   -1.38 1518 |  San Diego St.
2274  NyAsia McKelvey           =  -1.29      157  |   -1.71 2814 |   +0.41 1070 |  -10.50 2136 |  Central Conn. St.
2275  Mahaila Harrison          =  -1.29      194  |   +0.18 1328 |   -1.47 2745 |  -12.90 2247 |  Nevada
2276  Kyla Hayes                =  -1.30      136  |   +0.26 1231 |   -1.56 2768 |   -4.12 1727 |  St. Bonaventure
2277  Maya Anderson             =  -1.30      174  |   -0.95 2358 |   -0.34 1906 |  -11.92 2208 |  Detroit Mercy
2278  Allyson Ferguson          =  -1.30      100  |   -1.97 2873 |   +0.67  830 |   -8.56 2021 |  Arkansas St.
2279  Laura Di Stefano          =  -1.30      114  |   -1.61 2775 |   +0.31 1195 |   +4.94 1050 |  Tulsa
2280  Braylee Winfrey           =  -1.31      106  |   -0.06 1539 |   -1.24 2651 |  -18.24 2520 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Ysabella Von Seipler      =  -1.31       93  |   -0.42 1859 |   -0.89 2404 |  -29.90 2864 |  Cal Poly
2282  Kailee Bransford          =  -1.31      137  |   -0.59 2031 |   -0.72 2265 |  -14.25 2317 |  Akron
2283  Katarina Knezevic         =  -1.31       92  |   -0.73 2173 |   -0.58 2153 |   +0.57 1360 |  VCU
2284  Lilly Thomas              =  -1.31      199  |   +0.48 1045 |   -1.79 2852 |  -10.97 2162 |  Quinnipiac
2285  Alexis Davis              =  -1.31      129  |   -1.93 2860 |   +0.61  880 |  -11.78 2202 |  Norfolk St.
2286  Savannah McGowan          =  -1.32       74  |   -0.76 2202 |   -0.55 2131 |   -8.01 1989 |  St. Thomas (MN)
2287  Maggie Hartwig            =  -1.32       72  |   -0.42 1849 |   -0.90 2419 |  -14.40 2323 |  South Dakota St.
2288  Ryan Oldaker              =  -1.32      175  |   -0.82 2258 |   -0.50 2076 |   -9.65 2099 |  Marist
2289  Arlisha Boston            =  -1.33       95  |   -1.00 2396 |   -0.33 1889 |  -15.64 2389 |  Hampton
2290  Liana Salamone            =  -1.33      235  |   -0.89 2314 |   -0.44 2014 |   -8.88 2040 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jasmine Matthews          =  -1.33      139  |   -0.64 2069 |   -0.69 2243 |  -10.83 2149 |  Nicholls
2292  Talia Harris              =  -1.33      166  |   -1.02 2415 |   -0.31 1870 |   -9.91 2115 |  Kent St.
2293  Anna Campanelli           =  -1.33       97  |   -1.44 2694 |   +0.11 1404 |  -14.48 2326 |  Kent St.
2294  Ni'Rah Clark              =  -1.33       85  |   -0.54 1987 |   -0.79 2327 |  -24.29 2743 |  Eastern Mich.
2295  Breayah Jefferson         =  -1.33      111  |   -0.36 1792 |   -0.97 2476 |  -24.59 2746 |  Morehead St.
2296  Justine Henry             =  -1.33      251  |   +0.38 1126 |   -1.72 2826 |   -8.88 2039 |  Marist
2297  Shanaii Gamble            =  -1.34      165  |   -1.27 2588 |   -0.07 1620 |  -23.14 2707 |  Coppin St.
2298  Riley Smith               =  -1.34       95  |   -1.66 2792 |   +0.31 1185 |  -27.30 2815 |  Central Mich.
2299  Alyssa Bartlett           =  -1.34      138  |   -1.39 2671 |   +0.04 1478 |   -5.96 1852 |  South Dakota
2300  Kendall Lacoste           =  -1.35      100  |   -0.73 2176 |   -0.62 2183 |  -18.49 2533 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Danielle Bennett          =  -1.36      105  |   -0.74 2182 |   -0.62 2184 |  -10.81 2148 |  Nicholls
2302  Iva Medugorac             =  -1.36      216  |   -1.25 2578 |   -0.11 1663 |  -16.21 2426 |  Charleston So.
2303  Ne'vaeh Buntley           =  -1.36      169  |   +0.05 1447 |   -1.42 2726 |  -14.07 2307 |  Jackson St.
2304  Sophia Pearl              =  -1.37      190  |   -0.08 1552 |   -1.28 2670 |   -0.75 1466 |  Furman
2305  Skylar White              =  -1.37       74  |   -1.22 2566 |   -0.14 1689 |  -26.78 2802 |  Alabama A&M
2306  Olivia Young              =  -1.37      281  |   -1.18 2541 |   -0.18 1735 |   -6.41 1875 |  Brown
2307  Kayla Stidham             =  -1.37       96  |   -0.66 2100 |   -0.71 2253 |   -2.89 1625 |  Bowling Green
2308  Carley Voce               =  -1.37       85  |   -1.50 2734 |   +0.13 1389 |  -17.24 2474 |  Lafayette
2309  Grace O'Gara              =  -1.37      237  |   -0.02 1498 |   -1.35 2697 |   -3.26 1652 |  West Ga.
2310  Rita Nazario              =  -1.37      145  |   -0.44 1878 |   -0.94 2452 |  -16.21 2425 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Lina Fimbo                =  -1.37      153  |   -0.66 2091 |   -0.72 2264 |  -19.85 2600 |  UTRGV
2312  Maddison Krug             =  -1.38       89  |   -1.19 2549 |   -0.18 1729 |  -13.65 2284 |  Lafayette
2313  Simran Williams           =  -1.38       75  |   -1.19 2544 |   -0.19 1741 |  -36.19 2933 |  Morgan St.
2314  Ava Smith                 =  -1.38      152  |   -0.28 1728 |   -1.10 2565 |  -14.68 2341 |  Utah Tech
2315  Maddie Vejsicky           =  -1.38      144  |   -0.88 2308 |   -0.50 2089 |  -15.90 2409 |  Valparaiso
2316  Denika Lightbourne        =  -1.38      202  |   -0.58 2024 |   -0.80 2339 |   -9.54 2089 |  FGCU
2317  Ava Miller                =  -1.38       87  |   -2.06 2893 |   +0.67  824 |   -8.14 1999 |  South Dakota
2318  Zaviyana Madison          =  -1.39      140  |   -0.47 1919 |   -0.91 2429 |  -15.62 2388 |  UIW
2319  Voldie Basana             =  -1.39      101  |   -1.51 2737 |   +0.12 1399 |   -8.94 2043 |  Providence
2320  Leah Crosby               =  -1.39      242  |   -0.34 1775 |   -1.05 2534 |  -19.07 2563 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Brooklin Dailey           =  -1.40      193  |   -0.84 2270 |   -0.56 2134 |   -5.91 1847 |  Drake
2322  Graecyn Parahi            =  -1.40      136  |   -0.75 2195 |   -0.64 2202 |  -17.60 2493 |  UC Riverside
2323  Mimi Lazarevic            =  -1.40       74  |   -0.23 1678 |   -1.17 2603 |  -21.61 2664 |  UT Martin
2324  Maya Summerville          =  -1.40      102  |   -1.33 2630 |   -0.07 1615 |   -8.04 1991 |  Northeastern
2325  Carley Hamilton           =  -1.40      128  |   -0.10 1564 |   -1.30 2677 |  -21.03 2649 |  McNeese
2326  Kateri Poole              =  -1.40      117  |   -1.22 2565 |   -0.18 1725 |   +5.52 1014 |  Arkansas
2327  Ava Thomas                =  -1.41      174  |   +0.04 1453 |   -1.45 2737 |  -10.83 2151 |  Quinnipiac
2328  Emma Heaney               =  -1.41      118  |   -1.19 2545 |   -0.22 1769 |  -10.17 2124 |  Lafayette
2329  Fantasia James            =  -1.41      126  |   -1.72 2819 |   +0.31 1191 |  -15.95 2412 |  FIU
2330  Riley Stoker              =  -1.41       81  |   +0.05 1451 |   -1.46 2740 |   -7.88 1977 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Savannah Stoker           =  -1.42      150  |   +0.33 1158 |   -1.75 2835 |  -14.68 2342 |  Utah Tech
2332  Braelynn Barnett          =  -1.42       77  |   -0.93 2339 |   -0.49 2066 |   -9.23 2063 |  San Diego
2333  Victoria Rivera           =  -1.42      184  |   -1.21 2553 |   -0.21 1764 |  -14.81 2349 |  Pacific
2334  Sierra Carson             =  -1.42      121  |   -1.76 2830 |   +0.34 1159 |   -3.80 1697 |  Dartmouth
2335  Karson Martin             =  -1.42      269  |   -0.05 1522 |   -1.37 2705 |   -8.99 2049 |  Tennessee Tech
2336  Anna Lassan               =  -1.42      100  |   -0.70 2148 |   -0.72 2267 |  -15.49 2381 |  Detroit Mercy
2337  Brenae Jones-Grant        =  -1.42      138  |   -1.56 2760 |   +0.14 1382 |  -13.94 2301 |  Queens (NC)
2338  Parris Parham             =  -1.42      207  |   -0.84 2271 |   -0.59 2157 |   -3.60 1678 |  West Ga.
2339  Lila Posthuma             =  -1.42      147  |   -0.28 1733 |   -1.14 2593 |   -9.83 2110 |  Bradley
2340  Kayla Lee                 =  -1.42       89  |   -1.04 2435 |   -0.38 1948 |  -13.40 2273 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Norah Moo                 =  -1.43      178  |   -0.81 2248 |   -0.61 2181 |   -8.52 2020 |  UNLV
2342  Evelini Smith             =  -1.43      126  |   +0.54  972 |   -1.97 2892 |   -4.78 1777 |  Oregon St.
2343  Alahnna Simpson           =  -1.43      120  |   +0.08 1420 |   -1.52 2760 |  -20.68 2637 |  Eastern Ill.
2344  Page Greenburg            =  -1.43      126  |   -0.59 2033 |   -0.84 2375 |   -5.27 1812 |  Robert Morris
2345  Maya Layton               =  -1.44      162  |   -1.42 2689 |   -0.02 1554 |  -24.83 2751 |  Northern Ky.
2346  Demya Porter              =  -1.44      119  |   -0.64 2071 |   -0.80 2333 |  -25.89 2782 |  Southern U.
2347  Whitney Hart              =  -1.44      117  |   -0.38 1810 |   -1.06 2535 |   -2.56 1607 |  Southern Miss.
2348  Meg Lucas                 =  -1.44      286  |   -0.52 1962 |   -0.93 2439 |   -7.10 1926 |  Buffalo
2349  Unique Horton             =  -1.44      167  |   -0.85 2280 |   -0.60 2162 |   -8.87 2037 |  Ga. Southern
2350  Teresa Kiewiet            =  -1.44      108  |   -0.97 2379 |   -0.47 2041 |  -14.89 2353 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Laila Tull                =  -1.45      126  |   -1.50 2728 |   +0.05 1469 |  -15.76 2400 |  Gardner-Webb
2352  Jameela James             =  -1.45      111  |   -0.79 2225 |   -0.66 2214 |   -8.00 1988 |  Saint Louis
2353  Breaunna Ward             =  -1.45      116  |   -1.69 2808 |   +0.24 1271 |  -12.48 2230 |  FIU
2354  Shaila Forman             =  -1.45      196  |   -0.65 2089 |   -0.80 2334 |  -17.95 2508 |  Lamar University
2355  Milee Smith               =  -1.45      132  |   -1.22 2559 |   -0.23 1785 |   -4.05 1720 |  Dayton
2356  Hillary Offing            =  -1.45      107  |   -0.65 2088 |   -0.80 2336 |  -16.00 2416 |  Valparaiso
2357  Niylia Wilkins            =  -1.46       72  |   -0.79 2226 |   -0.68 2232 |  -19.89 2602 |  Norfolk St.
2358  Brenna Rucker             =  -1.46      229  |   -1.27 2591 |   -0.19 1744 |  -14.19 2314 |  Lindenwood
2359  Anica Skrivan             =  -1.46       91  |   -0.73 2170 |   -0.74 2288 |  -29.22 2852 |  Charleston So.
2360  N'Kiyah Burge             =  -1.47      101  |   -1.31 2615 |   -0.16 1710 |  -18.66 2543 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Senoj Jones               =  -1.47      197  |   -1.67 2796 |   +0.20 1309 |  -14.96 2355 |  Little Rock
2362  Keshia Vitalicio          =  -1.47      100  |   -0.55 1993 |   -0.93 2438 |   -9.29 2065 |  Lehigh
2363  Ana Milanovic             =  -1.47       73  |   -0.96 2370 |   -0.51 2096 |   -6.98 1919 |  LMU (CA)
2364  Zanai Barnett-Gay         =  -1.47      294  |   -0.39 1820 |   -1.08 2553 |   -7.32 1942 |  Navy
2365  Paris Bass                =  -1.48       95  |   -1.33 2629 |   -0.15 1699 |  -20.99 2648 |  Chicago St.
2366  Aisha Dabo                =  -1.48      101  |   -1.11 2489 |   -0.37 1926 |  -11.58 2191 |  Drexel
2367  Lucy Aherne               =  -1.48      132  |   -0.72 2169 |   -0.76 2302 |  -14.43 2325 |  Saint Mary's (CA)
2368  Mya Alston                =  -1.49       98  |   -0.39 1822 |   -1.10 2559 |  -13.86 2296 |  Quinnipiac
2369  Ana Oliveira Dias         =  -1.49      119  |   +0.07 1428 |   -1.56 2771 |  -17.09 2461 |  Georgia St.
2370  Kensley Feltner           =  -1.49      270  |   -0.03 1505 |   -1.47 2744 |  -16.03 2418 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Emma Dasovich             =  -1.49      126  |   -0.54 1988 |   -0.95 2464 |  -22.88 2696 |  Northern Ariz.
2372  Mable Doumbia             =  -1.50      103  |   -1.18 2543 |   -0.31 1869 |  -14.01 2303 |  FIU
2373  Kylani Rookstool          =  -1.50      237  |   -0.45 1891 |   -1.05 2532 |  -19.92 2603 |  Utah St.
2374  Jordan Meulemans          =  -1.50      236  |   +0.45 1077 |   -1.95 2888 |   -3.72 1690 |  Marquette
2375  Rosalie Mercille          =  -1.50      213  |   +0.32 1169 |   -1.82 2857 |   -9.74 2105 |  Loyola Chicago
2376  Nora Ezike                =  -1.50      243  |   -0.45 1890 |   -1.06 2536 |   -7.76 1969 |  Stanford
2377  Ciona Wells               =  -1.51      123  |   -1.34 2636 |   -0.17 1716 |  -10.74 2142 |  North Dakota
2378  Shaena Brew               =  -1.51      234  |   -0.24 1698 |   -1.26 2660 |  -13.24 2266 |  Akron
2379  Morane Dossou             =  -1.51      175  |   -0.17 1619 |   -1.34 2692 |   -6.61 1895 |  UT Arlington
2380  Nykira Arrington          =  -1.52       88  |   -1.38 2663 |   -0.14 1685 |  -18.16 2516 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Gloria Tony               =  -1.52      167  |   -1.10 2482 |   -0.42 1988 |   -6.39 1873 |  UNC Greensboro
2382  Callie Levin              =  -1.52      210  |   +0.49 1035 |   -2.01 2896 |  -14.10 2308 |  UNI
2383  Maci Rhoades              =  -1.52      171  |   -0.70 2145 |   -0.82 2357 |  -15.39 2373 |  Valparaiso
2384  Evelyn Freeman            =  -1.53      175  |   -0.31 1752 |   -1.22 2635 |  -10.79 2146 |  Tennessee Tech
2385  Arionna Patterson         =  -1.53       98  |   -1.47 2711 |   -0.05 1590 |  -12.20 2219 |  Louisiana
2386  Persais Williams          =  -1.53      135  |   -0.42 1864 |   -1.10 2564 |  -22.81 2694 |  Florida A&M
2387  Addison Klosterbuer       =  -1.53       89  |   -1.13 2503 |   -0.40 1972 |  -13.46 2275 |  North Dakota
2388  Sophie Chard Peloquin     =  -1.53       81  |   +0.15 1361 |   -1.68 2815 |  -25.53 2770 |  UT Martin
2389  Carys Roy                 =  -1.53      178  |   -0.62 2055 |   -0.92 2432 |  -17.21 2469 |  Saint Peter's
2390  Amaya Robinson            =  -1.54      102  |   +0.30 1192 |   -1.84 2864 |   -8.57 2022 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Kaylyn Lelie              =  -1.54       70  |   -1.32 2621 |   -0.22 1768 |  -32.90 2908 |  Bellarmine
2392  Zoie Lofton               =  -1.54       74  |   -1.31 2618 |   -0.22 1772 |  -30.67 2882 |  Stetson
2393  Leyla Minor               =  -1.54      157  |   -1.00 2399 |   -0.54 2116 |   -5.96 1851 |  UNC Greensboro
2394  Mani Piljevic             =  -1.55      175  |   -1.47 2705 |   -0.08 1623 |  -10.10 2121 |  Fla. Atlantic
2395  Matilde Motta             =  -1.55      147  |   -1.81 2842 |   +0.27 1237 |  -20.45 2628 |  McNeese
2396  Nseije Ortiz              =  -1.56      122  |   -0.83 2267 |   -0.72 2269 |  -18.77 2548 |  CSU Bakersfield
2397  Falon Bedke               =  -1.56       72  |   -2.25 2921 |   +0.69  812 |   -9.39 2074 |  Chattanooga
2398  Nadia Bernard             =  -1.56      100  |   -0.61 2050 |   -0.95 2462 |  -20.01 2609 |  CSUN
2399  Peyton Hill               =  -1.56      246  |   -0.18 1640 |   -1.38 2707 |  -19.94 2607 |  Eastern Mich.
2400  Alexa Hocevar             =  -1.56      177  |   -0.61 2053 |   -0.95 2461 |   -7.65 1958 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Joya Crawford             =  -1.56      139  |   -0.67 2112 |   -0.89 2414 |   -7.85 1975 |  Cincinnati
2402  Aaliyah Grant             =  -1.57      178  |   -1.48 2716 |   -0.09 1634 |  -24.76 2750 |  N.C. Central
2403  Rachael Chilicki          =  -1.57      108  |   -0.53 1974 |   -1.04 2526 |  -23.01 2703 |  Mount St. Mary's
2404  Carla Baguda              =  -1.57      103  |   -1.24 2574 |   -0.33 1901 |  -21.45 2659 |  Samford
2405  Amijah Price              =  -1.58      162  |   -0.74 2181 |   -0.84 2371 |   -6.83 1912 |  Louisiana
2406  Evelyn Tounkara           =  -1.58      209  |   -1.16 2521 |   -0.43 2000 |  -10.36 2132 |  Saint Mary's (CA)
2407  Olivia Johnson            =  -1.59      102  |   -1.37 2658 |   -0.22 1767 |  -19.51 2583 |  UNC Asheville
2408  Presly Samz               =  -1.59      120  |   -1.35 2646 |   -0.24 1792 |  -18.87 2555 |  Lipscomb
2409  Haya Abdel Aal            =  -1.59       78  |   -1.14 2510 |   -0.45 2019 |  -29.06 2848 |  Bellarmine
2410  Hayden Kaut               =  -1.60       80  |   -0.02 1502 |   -1.57 2779 |  -20.30 2620 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Hayley Johnson            =  -1.60       78  |   -1.61 2773 |   +0.00 1522 |  -19.17 2568 |  Wyoming
2412  Sidney Smith              =  -1.61       74  |   -0.96 2363 |   -0.65 2208 |  -19.43 2578 |  Elon
2413  Jordyn Coleman            =  -1.61      106  |   -1.12 2497 |   -0.49 2058 |  -15.34 2371 |  Delaware
2414  Yolanda Floyd             =  -1.61      143  |   -0.80 2236 |   -0.82 2353 |  -18.26 2521 |  Presbyterian
2415  Avril Smith               =  -1.62      172  |   +0.23 1268 |   -1.84 2866 |   -9.52 2085 |  Omaha
2416  Natiah Nelson             =  -1.62      199  |   -1.33 2633 |   -0.28 1834 |   -6.52 1884 |  Toledo
2417  Ndeye Sokhna Konteye      =  -1.62       73  |   -1.25 2579 |   -0.36 1924 |  -20.60 2633 |  Bethune-Cookman
2418  Maddie Heiss              =  -1.62      210  |   -0.60 2040 |   -1.02 2513 |  -16.44 2441 |  Wofford
2419  Kylah Silver              =  -1.62      178  |   -1.28 2598 |   -0.34 1903 |   -5.49 1827 |  Providence
2420  Ryan Davis                =  -1.63      138  |   -0.96 2362 |   -0.67 2226 |  -16.37 2436 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Ari Mercado               =  -1.63       78  |   -1.39 2672 |   -0.24 1799 |  -14.22 2316 |  William & Mary
2422  Riley Talbert             =  -1.64      145  |   -0.49 1938 |   -1.15 2595 |  -16.28 2432 |  Kennesaw St.
2423  KP Parr                   =  -1.65       99  |   -0.74 2178 |   -0.91 2426 |  -31.46 2894 |  Northwestern St.
2424  Lauren Wright             =  -1.65      127  |   -1.04 2432 |   -0.61 2176 |  -13.66 2285 |  American
2425  Mireia Mustaros           =  -1.65      198  |   -0.75 2189 |   -0.90 2421 |  -19.72 2595 |  Evansville
2426  Reese Downey              =  -1.65      265  |   -1.40 2676 |   -0.25 1807 |  -18.87 2554 |  FDU
2427  Rylie Beers               =  -1.66      111  |   -1.59 2770 |   -0.07 1609 |  -19.07 2564 |  Belmont
2428  Zoe Mesuch                =  -1.66      285  |   +0.36 1137 |   -2.02 2897 |   -7.72 1963 |  Navy
2429  Eva Love                  =  -1.66      123  |   -1.17 2535 |   -0.49 2065 |   -7.31 1941 |  Air Force
2430  Raven Sims                =  -1.66      199  |   +0.77  818 |   -2.43 2962 |  -17.27 2476 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jenna Hopp                =  -1.67      105  |   -1.13 2505 |   -0.54 2122 |   -8.16 2001 |  South Dakota
2432  Audrey Chen               =  -1.68      173  |   -0.82 2259 |   -0.85 2384 |  -11.95 2209 |  Cornell
2433  Kate McGinnis             =  -1.68      142  |   +0.16 1346 |   -1.84 2865 |  -14.88 2352 |  Belmont
2434  Madison Watts             =  -1.68      128  |   -0.74 2179 |   -0.94 2455 |  -22.90 2699 |  Northern Ariz.
2435  Desi Taylor               =  -1.68      158  |   -1.53 2748 |   -0.15 1700 |  -24.11 2735 |  UMES
2436  Reneyia Pickering         =  -1.68      172  |   +0.12 1394 |   -1.80 2853 |  -10.87 2153 |  Lafayette
2437  Lily Espelet              =  -1.68      184  |   -0.46 1901 |   -1.23 2644 |  -19.62 2588 |  UT Martin
2438  Shiloh Kalenga            =  -1.69      156  |   -0.58 2025 |   -1.10 2566 |  -14.63 2336 |  Kansas City
2439  Jovana Spasovski          =  -1.69      118  |   -1.58 2766 |   -0.11 1662 |  -19.65 2592 |  Tarleton St.
2440  Chloe Donnell             =  -1.69      126  |   -0.79 2231 |   -0.90 2418 |  -26.34 2793 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Taniya Lawson             =  -1.69      123  |   -1.29 2608 |   -0.40 1971 |  -33.63 2913 |  Southern U.
2442  Klea Kaci                 =  -1.70       72  |   -1.29 2601 |   -0.41 1982 |  -15.09 2360 |  Wichita St.
2443  Dru Carlton               =  -1.70      151  |   -0.07 1544 |   -1.63 2804 |  -28.64 2839 |  Morgan St.
2444  Josefine Enander          =  -1.70       95  |   -0.86 2295 |   -0.84 2366 |  -24.29 2742 |  McNeese
2445  Peyton Olufson            =  -1.71      102  |   -0.25 1704 |   -1.46 2739 |   -8.57 2023 |  Saint Louis
2446  Sophie Alexander          =  -1.71       82  |   -1.47 2708 |   -0.24 1791 |   -8.46 2018 |  Bowling Green
2447  Angie Smith               =  -1.71      155  |   -0.87 2296 |   -0.84 2374 |  -17.43 2482 |  Oakland
2448  Kamryn Wilson             =  -1.71      182  |   -0.99 2393 |   -0.72 2260 |  -19.10 2565 |  Lamar University
2449  Kailani Merrell           =  -1.71       88  |   -1.27 2590 |   -0.45 2018 |  -11.24 2170 |  George Mason
2450  Hannah Smith              =  -1.72      201  |   -0.58 2021 |   -1.14 2585 |  -16.30 2434 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Aloni Oliver              =  -1.72       89  |   -0.94 2343 |   -0.78 2317 |  -22.86 2695 |  CSU Bakersfield
2452  Emmanuelle Broude         =  -1.72      119  |   -1.13 2501 |   -0.59 2159 |  -18.71 2544 |  Wofford
2453  Jade Hamilton-Gill        =  -1.73      113  |   -0.46 1903 |   -1.27 2663 |  -23.39 2712 |  Chicago St.
2454  Keiryn McGuff             =  -1.73       82  |   -0.58 2016 |   -1.15 2596 |   -7.14 1928 |  San Francisco
2455  Gracie Kelsey             =  -1.73      145  |   +0.21 1278 |   -1.94 2887 |  -11.89 2207 |  New Mexico
2456  Jenna Twedt               =  -1.73      130  |   -0.12 1581 |   -1.61 2794 |  -21.87 2669 |  UNI
2457  Elise Jaeger              =  -1.73      194  |   -0.68 2124 |   -1.05 2533 |  -16.29 2433 |  UNI
2458  Molly Driscoll            =  -1.73      164  |   -0.61 2051 |   -1.12 2578 |  -13.00 2253 |  American
2459  Maya Zilbershlag          =  -1.74      111  |   -0.78 2213 |   -0.96 2469 |   -3.86 1700 |  Purdue
2460  Payton Dunbar             =  -1.74      167  |   -0.40 1829 |   -1.34 2691 |   -7.08 1925 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Aaliyah Broadus           =  -1.74      138  |   -1.13 2506 |   -0.61 2175 |   -9.15 2060 |  Wichita St.
2462  Adlee Blacklock           =  -1.74      224  |   -0.45 1896 |   -1.29 2672 |  -15.21 2368 |  San Jose St.
2463  Chrishawn Coleman         =  -1.74      189  |   -0.57 2015 |   -1.17 2600 |  -13.60 2282 |  Kansas City
2464  Sofia Wilson              =  -1.74      170  |   -0.85 2283 |   -0.89 2411 |  -14.65 2337 |  Mercyhurst
2465  Caroline Thiel            =  -1.74       72  |   -0.67 2114 |   -1.07 2543 |  -19.43 2580 |  Charlotte
2466  Tess Wiczek               =  -1.74      137  |   +0.21 1297 |   -1.95 2890 |  -18.43 2529 |  Lipscomb
2467  Lakresha Edwards          =  -1.74      245  |   -0.87 2304 |   -0.87 2395 |   -7.21 1933 |  Fordham
2468  Kiara Williams            =  -1.75      146  |   -0.84 2277 |   -0.91 2422 |  -13.74 2291 |  La Salle
2469  Maraja Pass               =  -1.75      124  |   -0.91 2324 |   -0.84 2372 |  -23.97 2730 |  N.C. A&T
2470  Anna Hamilton             =  -1.75      140  |   -0.78 2223 |   -0.97 2472 |  -26.50 2796 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Cristina Jones            =  -1.75      287  |   -0.38 1802 |   -1.37 2704 |   -3.35 1662 |  Seattle U
2472  TRINITY.BUTLER            =  -1.75      130  |   -0.63 2066 |   -1.12 2577 |  -10.31 2127 |  South Carolina St.
2473  Sara Menendez             =  -1.76       74  |   -0.77 2207 |   -0.98 2484 |  -21.65 2666 |  Gardner-Webb
2474  Simone Lewis              =  -1.76       94  |   -1.01 2410 |   -0.75 2291 |  -16.41 2439 |  Holy Cross
2475  Abby Eller                =  -1.76       99  |   -1.46 2699 |   -0.30 1858 |  -17.47 2486 |  Wofford
2476  Devyn Quigley             =  -1.77      236  |   -0.03 1512 |   -1.73 2833 |  -16.11 2421 |  Penn St.
2477  Anise Geiger              =  -1.77      132  |   +0.26 1239 |   -2.03 2902 |  -30.54 2879 |  Delaware St.
2478  Ebba Zalamans             =  -1.77      149  |   -0.34 1776 |   -1.43 2733 |  -18.54 2537 |  West Florida
2479  Lilly Amor                =  -1.77      177  |   +0.72  852 |   -2.49 2967 |   -5.18 1806 |  San Diego
2480  Ava Lamonica              =  -1.77      269  |   -1.07 2451 |   -0.71 2254 |   -8.30 2007 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Arly Zapata               =  -1.78      102  |   -1.13 2502 |   -0.65 2204 |  -27.36 2816 |  Coppin St.
2482  Megan Rullo               =  -1.78       74  |   -1.17 2529 |   -0.61 2173 |  -18.08 2514 |  Drexel
2483  Rachel Kaus               =  -1.78      190  |   -0.61 2048 |   -1.17 2601 |  -12.55 2235 |  Cornell
2484  Jana Falsdottir           =  -1.78      153  |   -0.58 2019 |   -1.20 2625 |  -13.37 2271 |  Cal St. Fullerton
2485  Kennedy Horton            =  -1.78      123  |   -0.36 1794 |   -1.41 2725 |  -23.74 2723 |  UT Martin
2486  Susan Fahnbulleh          =  -1.79      136  |   -1.35 2649 |   -0.44 2013 |  -33.55 2912 |  Southeastern La.
2487  Asiah Baxter              =  -1.80      133  |   -0.70 2152 |   -1.09 2556 |  -11.42 2178 |  Ohio
2488  Ava Sollenne              =  -1.80       84  |   -1.08 2464 |   -0.71 2259 |  -17.12 2463 |  Quinnipiac
2489  Lilah Turnbull            =  -1.80      158  |   -2.06 2895 |   +0.26 1247 |  -28.77 2840 |  Central Mich.
2490  Hannah Wallace            =  -1.81      101  |   -1.02 2421 |   -0.78 2318 |  -12.54 2234 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Sille-Liis Mölder         =  -1.81      103  |   -1.01 2403 |   -0.80 2338 |  -21.83 2668 |  A&M-Corpus Christi
2492  Kayla Martin              =  -1.81      157  |   -1.93 2863 |   +0.13 1396 |  -16.17 2424 |  Gardner-Webb
2493  Teaira Kelley             =  -1.81      224  |   -0.27 1719 |   -1.54 2764 |  -16.56 2446 |  New Haven
2494  Brooke Paquette           =  -1.81      222  |   -0.82 2260 |   -0.99 2486 |  -18.71 2545 |  Stonehill
2495  Camille Nesmith           =  -1.81      114  |   -1.51 2739 |   -0.30 1855 |   +0.00 1409 |  SMU
2496  Frode Flos van der Schans =  -1.81       86  |   -1.64 2784 |   -0.17 1721 |  -23.14 2706 |  FIU
2497  NiYonna Asbelle           =  -1.82      227  |   -1.50 2731 |   -0.32 1880 |  -15.89 2408 |  UNC Asheville
2498  Madeline Gibbs            =  -1.82       80  |   +0.30 1196 |   -2.12 2918 |  -17.06 2459 |  Eastern Wash.
2499  Diamond Fields            =  -1.82       84  |   -0.79 2230 |   -1.03 2519 |  -11.50 2184 |  St. Bonaventure
2500  Monet Witherspoon         =  -1.83       86  |   -1.08 2461 |   -0.75 2294 |  -14.72 2343 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Mallory McQuietor         =  -1.83      140  |   -1.07 2455 |   -0.76 2301 |  -20.94 2646 |  Denver
2502  Alma Rashelbach           =  -1.83       90  |   -1.69 2810 |   -0.14 1682 |  -32.39 2905 |  Northern Ky.
2503  Hannah Richardson         =  -1.84       86  |   -0.70 2149 |   -1.14 2587 |  -25.82 2778 |  Lipscomb
2504  Kimora Fagan              =  -1.84       75  |   -0.43 1867 |   -1.41 2724 |  -19.37 2575 |  Kansas City
2505  Ava Stoller               =  -1.84      264  |   -1.18 2538 |   -0.66 2215 |  -16.82 2454 |  Eastern Ill.
2506  Kennedy Moore             =  -1.84       96  |   -0.96 2369 |   -0.88 2399 |  -22.35 2683 |  Montana
2507  Dezuray McGill            =  -1.84      123  |   -1.34 2640 |   -0.50 2086 |  -10.90 2156 |  North Florida
2508  Ryiah Wilson              =  -1.84       75  |   -1.55 2752 |   -0.30 1851 |  -24.98 2756 |  Winthrop
2509  Mariah Knight             =  -1.85       84  |   -1.01 2405 |   -0.84 2369 |  -27.68 2821 |  Georgia St.
2510  Alanah Pooler             =  -1.85      139  |   -1.14 2512 |   -0.70 2250 |  -19.74 2596 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Kate Donovan              =  -1.85      159  |   -0.99 2390 |   -0.86 2385 |   -4.65 1765 |  NJIT
2512  Yves Cox                  =  -1.85       98  |   -0.97 2378 |   -0.88 2400 |  -26.41 2795 |  N.C. A&T
2513  Rebecca Moors             =  -1.86      230  |   -0.37 1796 |   -1.49 2752 |  -11.28 2171 |  Hawaii
2514  Jana Nogues               =  -1.86      214  |   -1.01 2409 |   -0.85 2380 |  -14.65 2339 |  Valparaiso
2515  Liv Blomkvist             =  -1.86      168  |   -0.95 2355 |   -0.91 2427 |  -15.89 2407 |  Wyoming
2516  Rhianna Battles           =  -1.87      110  |   -1.31 2613 |   -0.56 2138 |  -20.88 2643 |  Jackson St.
2517  Lexi Primus               =  -1.87      167  |   -0.60 2043 |   -1.27 2662 |  -18.26 2522 |  Lipscomb
2518  Oliwia Pelka              =  -1.87      179  |   -0.23 1683 |   -1.64 2806 |  -22.09 2675 |  Eastern Mich.
2519  Tyla Heard                =  -1.87      218  |   -0.84 2275 |   -1.03 2522 |  -14.50 2330 |  Akron
2520  Madison Butcher           =  -1.88       95  |   -1.05 2442 |   -0.83 2358 |  -29.60 2858 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Elle Snyder               =  -1.88      230  |   -1.90 2856 |   +0.02 1502 |  -10.92 2158 |  Quinnipiac
2522  Mason Borcherding         =  -1.88       87  |   -0.71 2155 |   -1.18 2612 |   -9.29 2066 |  Boise St.
2523  Tre'Miyah Berry           =  -1.88      111  |   -1.19 2551 |   -0.69 2242 |  -18.27 2523 |  UNC Asheville
2524  Kayla Hopson              =  -1.89      214  |   -0.80 2239 |   -1.09 2555 |  -11.75 2200 |  Quinnipiac
2525  Bria Watkins              =  -1.89      182  |   -1.08 2465 |   -0.81 2346 |   -8.16 2000 |  Drexel
2526  Amaris Timmons            =  -1.89       86  |   -1.52 2745 |   -0.37 1933 |  -16.08 2419 |  Purdue Fort Wayne
2527  Sophie Buzzard            =  -1.89      194  |   -0.65 2081 |   -1.24 2650 |   -4.49 1754 |  Seattle U
2528  Ane Valle                 =  -1.89      192  |   -1.23 2569 |   -0.66 2216 |  -19.66 2594 |  FDU
2529  Mya Crawford              =  -1.89      174  |   -1.09 2469 |   -0.80 2345 |  -10.04 2119 |  Drake
2530  Zhen Verburgt             =  -1.90      154  |   -1.11 2486 |   -0.79 2323 |  -17.61 2494 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Alejandra Rioja           =  -1.90      136  |   -0.06 1533 |   -1.84 2862 |  -25.88 2781 |  Niagara
2532  Noemi Arvai               =  -1.90      141  |   -1.26 2583 |   -0.64 2197 |  -20.69 2638 |  Long Beach St.
2533  Dejah Morris              =  -1.90       95  |   -1.22 2560 |   -0.68 2235 |  -37.97 2950 |  Texas Southern
2534  Ashley Buragas            =  -1.90      167  |   -1.17 2530 |   -0.73 2279 |  -21.37 2658 |  Le Moyne
2535  London Harris             =  -1.90       93  |   -1.07 2458 |   -0.83 2363 |  -15.69 2392 |  North Dakota
2536  Ongolea Afu               =  -1.91      109  |   -0.31 1754 |   -1.60 2785 |   -9.88 2114 |  West Ga.
2537  Myka Perry                =  -1.91      119  |   -0.84 2273 |   -1.07 2545 |  -20.37 2626 |  SFA
2538  Amber Howard              =  -1.91      116  |   -1.28 2595 |   -0.63 2194 |  -25.88 2780 |  Coppin St.
2539  Elliott Jessup            =  -1.92      103  |   -1.66 2795 |   -0.26 1810 |  -23.43 2713 |  Alabama St.
2540  Mydrea Moore              =  -1.92      126  |   -1.42 2684 |   -0.51 2092 |  -20.66 2635 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Samaria Taylor            =  -1.93       87  |   -1.33 2631 |   -0.60 2165 |  -31.66 2898 |  Morehead St.
2542  Raimi McCrary             =  -1.93       84  |   +0.21 1292 |   -2.14 2922 |   -9.51 2082 |  Abilene Christian
2543  Paula Acin                =  -1.93       74  |   -1.99 2880 |   +0.06 1443 |  -26.17 2790 |  FIU
2544  Talia Kemp                =  -1.93      188  |   -0.75 2194 |   -1.18 2609 |  -18.33 2526 |  Little Rock
2545  Sidni Middleton           =  -1.93      163  |   -0.94 2349 |   -0.99 2488 |  -20.28 2619 |  UT Martin
2546  Erin Edmonds              =  -1.94      189  |   -0.87 2307 |   -1.06 2540 |   -1.76 1548 |  New Hampshire
2547  Jaida Redwine             =  -1.94      196  |   -1.93 2861 |   -0.01 1540 |  -11.55 2189 |  South Alabama
2548  Ophir Weintraub           =  -1.94      126  |   -1.73 2821 |   -0.21 1763 |  -29.32 2854 |  FDU
2549  Rosie Akot                =  -1.95       86  |   -1.42 2685 |   -0.53 2112 |  -27.86 2825 |  Long Beach St.
2550  Dalanna Carter            =  -1.95      250  |   -0.27 1724 |   -1.68 2814 |   -7.01 1922 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Cristen Carter            =  -1.96      158  |   -1.92 2859 |   -0.03 1569 |  -19.60 2587 |  Penn St.
2552  Yonta Vaughn              =  -1.96      174  |   -1.55 2750 |   -0.41 1984 |  -31.48 2895 |  Morgan St.
2553  Sumayah McIntosh          =  -1.96      104  |   -1.99 2879 |   +0.02 1496 |  -18.64 2542 |  Alabama A&M
2554  Anna Rodgers              =  -1.96      139  |   -1.38 2668 |   -0.58 2150 |  -26.23 2791 |  Bellarmine
2555  Sidney Skrobot            =  -1.96       75  |   -1.97 2872 |   +0.01 1513 |  -18.39 2527 |  Western Ill.
2556  Armanda Sindalawa         =  -1.97      178  |   -1.24 2573 |   -0.73 2276 |   -3.43 1664 |  UTEP
2557  Samiya Jones              =  -1.97      121  |   -0.49 1946 |   -1.47 2746 |  -16.92 2458 |  Belmont
2558  Jah'Naesia Spiers         =  -1.97       81  |   -1.48 2723 |   -0.49 2064 |  -18.89 2556 |  Mercer
2559  Charlotte Adams-Lopez     =  -1.97      221  |   -0.31 1758 |   -1.66 2809 |   -8.98 2046 |  Brown
2560  Imani Warren              =  -1.98      204  |   -1.48 2719 |   -0.50 2079 |   -0.48 1444 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Yasmeen Brightwell        =  -1.98       91  |   -0.66 2101 |   -1.31 2683 |  -27.08 2812 |  Presbyterian
2562  Sydney Piekny             =  -1.98      104  |   -1.05 2439 |   -0.93 2445 |  -15.44 2378 |  North Dakota
2563  Natalia Williams          =  -1.98      109  |   -0.21 1667 |   -1.77 2841 |  -11.41 2177 |  Indiana St.
2564  Mikayla Taborn            =  -1.98      121  |   -1.50 2730 |   -0.49 2057 |  -19.26 2570 |  Campbell
2565  Nyah Hardy                =  -1.98      114  |   -1.66 2794 |   -0.32 1881 |  -24.16 2736 |  Eastern Ill.
2566  McKayla Miller            =  -1.99      190  |   -1.05 2440 |   -0.94 2453 |  -17.72 2501 |  Lipscomb
2567  Gia Powell                =  -1.99      229  |   -1.38 2666 |   -0.61 2174 |   -8.89 2041 |  Brown
2568  Maliyah Lofton            =  -1.99      123  |   -2.05 2892 |   +0.06 1445 |   -9.23 2062 |  Mercer
2569  Mariah Reed-Jones         =  -1.99       90  |   -1.29 2600 |   -0.71 2256 |  -30.09 2868 |  Mississippi Val.
2570  Charlese McClendon        =  -1.99      129  |   -1.74 2825 |   -0.26 1814 |  -22.18 2677 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jailyn Williams           =  -2.00      207  |   -1.26 2585 |   -0.73 2281 |   -8.30 2008 |  Ga. Southern
2572  Teagan Colvin             =  -2.00      259  |   -1.02 2416 |   -0.98 2482 |  -14.19 2315 |  Portland St.
2573  Jaida Helm                =  -2.00      140  |   -0.56 2002 |   -1.44 2736 |  -28.34 2833 |  Delaware St.
2574  Jayda Maves               =  -2.00      138  |   -1.77 2833 |   -0.23 1780 |  -12.21 2220 |  North Dakota
2575  Kennedi Alexander         =  -2.01      164  |   -0.91 2325 |   -1.10 2560 |  -21.55 2662 |  Lamar University
2576  Kamryn Grant              =  -2.01      138  |   -0.98 2383 |   -1.03 2517 |  -22.94 2700 |  Florida A&M
2577  MADDIE.PENNEY             =  -2.01      162  |   -0.64 2072 |   -1.37 2703 |  -23.04 2705 |  UT Martin
2578  Karsyn Norman             =  -2.01      229  |   -0.45 1892 |   -1.56 2769 |  -16.28 2431 |  Ball St.
2579  Gabby Sweeney             =  -2.01      158  |   -1.81 2841 |   -0.21 1755 |  -11.54 2188 |  Rider
2580  Jesstynie Scott           =  -2.02      140  |   -1.04 2433 |   -0.98 2478 |  -13.83 2294 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jessica Wangolo           =  -2.02       85  |   -0.88 2311 |   -1.14 2586 |  -28.41 2834 |  Le Moyne
2582  Simone Pugh-Greaves       =  -2.02       72  |   -1.96 2869 |   -0.06 1605 |  -29.25 2853 |  New Haven
2583  Amerie Flowers            =  -2.02      119  |   -1.16 2523 |   -0.87 2389 |   -9.01 2052 |  Indiana St.
2584  Brooke Murrell            =  -2.02      148  |   -1.02 2420 |   -1.00 2504 |  -22.75 2692 |  Denver
2585  Karly Fischer             =  -2.03      165  |   -1.71 2816 |   -0.31 1873 |  -13.00 2252 |  Marist
2586  Kenaya Klintman           =  -2.03      201  |   -0.86 2292 |   -1.17 2602 |  -15.99 2415 |  Georgia St.
2587  Grace Okih                =  -2.03      100  |   -0.76 2201 |   -1.27 2665 |  -28.88 2842 |  Wright St.
2588  Riley Rismiller           =  -2.03      141  |   -1.02 2414 |   -1.02 2512 |  -14.37 2322 |  Kent St.
2589  Londyn Walker             =  -2.04      156  |   -1.69 2809 |   -0.34 1909 |  -21.54 2661 |  Alabama St.
2590  Tyra Taylor               =  -2.04      177  |   -1.31 2616 |   -0.73 2286 |  -20.10 2612 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ashley Childers           =  -2.04      111  |   -1.01 2408 |   -1.03 2521 |  -20.51 2629 |  Cornell
2592  Katie Criswell            =  -2.05      192  |   -0.95 2356 |   -1.09 2557 |  -15.69 2391 |  Belmont
2593  Aaliyah Smith             =  -2.05      149  |   -0.26 1715 |   -1.79 2848 |  -22.32 2682 |  Northern Ariz.
2594  Mylee Guinn               =  -2.05      113  |   -1.84 2844 |   -0.21 1756 |   +1.27 1302 |  Rice
2595  Claudia Crespo Sanchez    =  -2.05      161  |   -1.06 2443 |   -0.99 2494 |  -25.55 2772 |  Merrimack
2596  Kamryn McLaurin           =  -2.05      200  |   -1.56 2755 |   -0.49 2069 |  -19.30 2571 |  UTRGV
2597  Karris Allen              =  -2.05      204  |   -0.19 1647 |   -1.86 2870 |  -21.51 2660 |  Southeast Mo. St.
2598  Nevaeh Wingate            =  -2.05      125  |   -2.39 2937 |   +0.33 1163 |  -14.53 2331 |  NIU
2599  Jolie Mantz               =  -2.06      129  |   -1.57 2762 |   -0.48 2056 |  -13.89 2297 |  South Alabama
2600  Finley Kennedy            =  -2.06      219  |   -0.67 2108 |   -1.39 2712 |  -16.80 2452 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Claudia Marina Gonzalez   =  -2.06      192  |   -1.29 2605 |   -0.77 2311 |  -20.91 2644 |  Merrimack
2602  Olivia Poulivaati         =  -2.06      172  |   -0.49 1942 |   -1.57 2774 |  -16.24 2429 |  Nevada
2603  Shaneka Campbell          =  -2.06       80  |   -0.38 1811 |   -1.68 2813 |  -11.01 2163 |  Richmond
2604  Makayla Roberson          =  -2.07      211  |   -1.14 2508 |   -0.93 2442 |  -15.81 2402 |  Samford
2605  Sophia Zufelt             =  -2.07      141  |   -0.85 2285 |   -1.22 2636 |  -18.19 2518 |  Utah Tech
2606  Jessica Woods             =  -2.07      265  |   -0.80 2242 |   -1.27 2664 |  -15.75 2397 |  Campbell
2607  Amanda Baumgarte          =  -2.08      183  |   -1.51 2735 |   -0.57 2145 |   -7.96 1984 |  Manhattan
2608  Draya Wacker              =  -2.09      110  |   -0.43 1869 |   -1.66 2808 |  -11.61 2195 |  Weber St.
2609  Merit Innocent            =  -2.09      167  |   -0.52 1964 |   -1.57 2778 |  -30.43 2877 |  Morgan St.
2610  Jamaria Freeman           =  -2.09      204  |   -1.48 2721 |   -0.61 2182 |  -15.71 2393 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jarius Powers             =  -2.09      183  |   -1.65 2789 |   -0.44 2012 |  -16.13 2422 |  Lindenwood
2612  Ava Black                 =  -2.10      222  |   -0.96 2364 |   -1.14 2592 |  -15.53 2384 |  Penn St.
2613  Amaya Harris              =  -2.10      162  |   -1.10 2484 |   -1.00 2500 |  -27.37 2817 |  N.C. Central
2614  Aaliyah Gayles            =  -2.10      201  |   -0.50 1957 |   -1.60 2787 |  -23.58 2718 |  Utah St.
2615  Kyera Thornsbury          =  -2.11      170  |   -0.53 1981 |   -1.57 2777 |  -12.99 2251 |  Jacksonville St.
2616  Gwendlyn McGrew           =  -2.11      174  |   -0.49 1940 |   -1.62 2803 |  -17.23 2472 |  UIW
2617  Eve Blagrove              =  -2.12      135  |   -1.27 2587 |   -0.85 2381 |  -23.64 2720 |  San Jose St.
2618  Vanessa Wimberly          =  -2.12      185  |   -1.15 2520 |   -0.97 2473 |  -13.09 2256 |  Alabama A&M
2619  Jalei Pillow              =  -2.12      164  |   -0.00 1486 |   -2.12 2917 |  -15.39 2375 |  FGCU
2620  Trista Whitney            =  -2.12       81  |   -0.60 2046 |   -1.52 2761 |  -28.60 2838 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Colleen Besachio          =  -2.13       95  |   -0.93 2341 |   -1.20 2624 |  -17.22 2471 |  Rider
2622  Helen Holley              =  -2.13      116  |   -0.53 1976 |   -1.60 2790 |  -22.50 2685 |  Ball St.
2623  Kambili Nelson            =  -2.13       91  |   -0.99 2392 |   -1.14 2589 |  -28.95 2843 |  Mississippi Val.
2624  Kinley Paterson           =  -2.13       84  |   -0.82 2255 |   -1.32 2685 |  -20.34 2623 |  USC Upstate
2625  Acacia Hayes              =  -2.14      176  |   -0.96 2366 |   -1.18 2608 |  -23.30 2709 |  Utah St.
2626  Savannah Davis            =  -2.14      236  |   +0.01 1474 |   -2.15 2925 |  -12.56 2236 |  Tennessee Tech
2627  Jordanna Schrecker        =  -2.16      167  |   -2.53 2958 |   +0.37 1121 |  -18.80 2549 |  Sacred Heart
2628  Kayla Solomon             =  -2.16      188  |   -1.60 2772 |   -0.56 2133 |   -7.23 1936 |  UMass Lowell
2629  Nisaa Muhammad            =  -2.16      100  |   -1.56 2759 |   -0.60 2170 |  -14.66 2340 |  UT Arlington
2630  Janavia Gage              =  -2.17       92  |   -1.98 2878 |   -0.18 1731 |  -19.31 2573 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Asha Walker               =  -2.17       75  |   -1.35 2648 |   -0.81 2351 |  -31.86 2899 |  A&M-Corpus Christi
2632  Wesleigh Fergsuon         =  -2.17      121  |   -0.94 2348 |   -1.22 2642 |  -26.02 2787 |  Mount St. Mary's
2633  Briana Young              =  -2.17      109  |   -1.16 2524 |   -1.01 2506 |  -13.49 2276 |  Buffalo
2634  Isis Johnson-Musah        =  -2.17      126  |   -1.07 2454 |   -1.10 2562 |  -15.24 2369 |  Charlotte
2635  Ella Pelletier            =  -2.18      242  |   -0.39 1824 |   -1.78 2845 |  -19.52 2584 |  Stonehill
2636  Samari Taylor             =  -2.18      215  |   -0.98 2384 |   -1.19 2623 |  -24.20 2738 |  Coppin St.
2637  Jordan Jackson            =  -2.18      182  |   -0.32 1766 |   -1.86 2868 |  -27.22 2814 |  Houston Christian
2638  Yasmyn Palmer             =  -2.18      155  |   -1.29 2602 |   -0.90 2417 |  -21.30 2655 |  Ark.-Pine Bluff
2639  Achol Agok                =  -2.19      203  |   -2.17 2910 |   -0.01 1546 |   -6.14 1863 |  UMass Lowell
2640  Lea Nadolny               =  -2.19      172  |   -1.90 2857 |   -0.29 1844 |  -15.41 2376 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Karrell Greene            =  -2.19       75  |   -1.01 2411 |   -1.18 2614 |  -31.33 2893 |  Alabama St.
2642  Taylor Swanson            =  -2.20      120  |   -1.33 2635 |   -0.86 2387 |  -23.31 2711 |  UC Riverside
2643  Stella Allison            =  -2.20      173  |   -1.38 2664 |   -0.82 2355 |  -24.09 2734 |  Northwestern St.
2644  Karen Nimo                =  -2.20      190  |   -1.37 2659 |   -0.84 2364 |  -25.16 2761 |  Coppin St.
2645  Danyelle London           =  -2.20       79  |   -1.12 2496 |   -1.08 2552 |   -9.50 2081 |  UIC
2646  Jaela Smith               =  -2.22      133  |   -1.09 2471 |   -1.13 2584 |  -29.63 2859 |  Alcorn
2647  Johari Hall               =  -2.22      108  |   -0.91 2329 |   -1.31 2682 |  -19.94 2606 |  Lafayette
2648  Yazmin Edwards            =  -2.22      112  |   -1.79 2837 |   -0.44 2008 |  -13.91 2299 |  UMass Lowell
2649  Taliah Martin             =  -2.22       81  |   -2.01 2885 |   -0.21 1759 |  -28.45 2835 |  Troy
2650  Kaila Richards            =  -2.23       76  |   -0.16 1612 |   -2.07 2912 |  -20.22 2615 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Lexi Castator             =  -2.23      125  |   -1.29 2609 |   -0.94 2449 |  -15.15 2365 |  USC Upstate
2652  Petra Bozan               =  -2.23      216  |   -0.24 1697 |   -1.99 2895 |  -16.10 2420 |  Penn St.
2653  Ana Conde                 =  -2.24       79  |   -0.41 1833 |   -1.83 2861 |  -31.94 2900 |  Denver
2654  Chazlyn Dettor            =  -2.24       87  |   -1.49 2725 |   -0.75 2295 |  -29.00 2845 |  UTRGV
2655  Aitana Rosello Lopez      =  -2.25       72  |   -0.97 2374 |   -1.28 2666 |  -31.65 2897 |  Utah St.
2656  Laura Martinez            =  -2.25      160  |   -0.11 1574 |   -2.14 2921 |  -25.50 2769 |  McNeese
2657  Amarah Streiff            =  -2.25      136  |   -1.52 2741 |   -0.73 2285 |  -14.99 2356 |  Colgate
2658  Sydne Tolbert             =  -2.25      207  |   -0.86 2290 |   -1.40 2716 |   -6.61 1893 |  West Ga.
2659  JADORE.HAYES.HAYES        =  -2.25      113  |   -1.28 2594 |   -0.98 2480 |  -15.49 2382 |  South Carolina St.
2660  Kyra Webb                 =  -2.26      151  |   -1.88 2850 |   -0.38 1944 |  -12.44 2228 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Celina Vilcinskas         =  -2.26      138  |   -1.96 2871 |   -0.30 1854 |  -24.20 2739 |  Charleston So.
2662  Janette Aarnio            =  -2.26      228  |   -0.47 1913 |   -1.79 2851 |  -19.53 2585 |  UTRGV
2663  Mahogany Cottingham       =  -2.26      121  |   -2.57 2959 |   +0.31 1196 |  -29.92 2865 |  Delaware St.
2664  Naima Diawara             =  -2.28      162  |   -0.78 2217 |   -1.50 2753 |  -15.05 2358 |  Detroit Mercy
2665  Deniya Thornton           =  -2.28      135  |   -1.31 2620 |   -0.96 2470 |  -35.76 2928 |  Southern U.
2666  Remy Hearn                =  -2.28      164  |   -0.88 2310 |   -1.40 2719 |  -28.00 2827 |  Houston Christian
2667  Meja Jägerskog            =  -2.28      101  |   -0.03 1506 |   -2.26 2942 |  -12.84 2246 |  Vermont
2668  Fleur Gamal               =  -2.29      108  |   -2.12 2903 |   -0.16 1712 |  -19.78 2598 |  Colgate
2669  Princess Anderson         =  -2.29      188  |   -1.45 2696 |   -0.84 2370 |  -16.23 2427 |  Grambling
2670  Nevaeh Williams           =  -2.29      159  |   -2.15 2906 |   -0.14 1691 |  -27.03 2808 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Aaliyah Baldwin           =  -2.29      197  |   -1.29 2604 |   -1.00 2501 |  -18.02 2510 |  Georgia St.
2672  Kyori Lloyd               =  -2.30      113  |   -1.69 2806 |   -0.61 2178 |  -23.30 2710 |  UC Riverside
2673  Liem Bastekar             =  -2.30       73  |   -1.35 2650 |   -0.95 2459 |  -36.94 2942 |  Niagara
2674  Avery Simmons             =  -2.30       99  |   -1.08 2460 |   -1.22 2637 |  -14.43 2324 |  Loyola Maryland
2675  Tiauna King               =  -2.30      157  |   -1.72 2818 |   -0.58 2154 |  -17.25 2475 |  Troy
2676  Arene Iyekekpolor         =  -2.30      110  |   -1.23 2568 |   -1.07 2548 |  -30.85 2886 |  Alcorn
2677  Telynn Lee-Rose           =  -2.31      197  |   -1.49 2726 |   -0.81 2350 |  -23.85 2728 |  Mississippi Val.
2678  Nevaeh Dickman            =  -2.31      289  |   -0.97 2381 |   -1.34 2690 |  -17.35 2477 |  Eastern Ill.
2679  Cece Bonner               =  -2.31      169  |   -0.55 1991 |   -1.77 2840 |  -17.97 2509 |  Oakland
2680  Aliyah Collins            =  -2.32      192  |   -0.38 1804 |   -1.94 2885 |  -32.27 2904 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kayten Donley             =  -2.32      268  |   -0.57 2011 |   -1.75 2836 |  -18.05 2512 |  Oral Roberts
2682  Kaylani Polk              =  -2.33      163  |   -1.09 2475 |   -1.24 2649 |  -20.35 2625 |  UC Riverside
2683  Annika Corcoran           =  -2.34      134  |   -1.58 2768 |   -0.76 2299 |  -12.27 2221 |  Cleveland St.
2684  Jesslynn Jalomo           =  -2.34       76  |   -1.78 2835 |   -0.56 2132 |  -29.90 2863 |  UTRGV
2685  Anja Bukvic               =  -2.34      111  |   -0.93 2338 |   -1.42 2727 |  -11.13 2165 |  Northeastern
2686  Avary Brewer              =  -2.34       81  |   -1.48 2722 |   -0.86 2388 |  -29.79 2862 |  Samford
2687  Megan Sias                =  -2.35      165  |   -0.46 1905 |   -1.89 2877 |  -25.24 2764 |  Stonehill
2688  Jayleen Jones             =  -2.35      127  |   -1.09 2468 |   -1.26 2659 |  -28.06 2830 |  Coppin St.
2689  Kendal Moxey              =  -2.35      175  |   -0.96 2365 |   -1.39 2715 |  -23.44 2714 |  Le Moyne
2690  Kira-May Filemu           =  -2.36      153  |   -1.56 2758 |   -0.80 2331 |  -19.85 2601 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Rayne Durant              =  -2.36      188  |   -1.40 2675 |   -0.96 2467 |  -11.65 2196 |  Howard
2692  Kenedie Haruna            =  -2.36      137  |   -1.30 2611 |   -1.06 2539 |  -23.97 2731 |  Niagara
2693  Giselle Dogan             =  -2.36       80  |   -1.36 2654 |   -1.00 2505 |  -18.44 2530 |  SIUE
2694  Erin Maguire              =  -2.37      107  |   -1.29 2606 |   -1.08 2549 |  -25.46 2768 |  UTRGV
2695  Olivia Alvarez            =  -2.37      255  |   -0.96 2367 |   -1.41 2721 |  -10.32 2128 |  Maine
2696  Caroline Eaglin           =  -2.37      109  |   -1.09 2467 |   -1.28 2668 |  -30.91 2888 |  Northern Ky.
2697  Angel Wilkinson           =  -2.37      213  |   -2.48 2947 |   +0.11 1405 |  -13.76 2292 |  Grambling
2698  Gianna Nichols            =  -2.37      198  |   -0.91 2328 |   -1.46 2742 |  -21.92 2670 |  Le Moyne
2699  Kailey Kalet              =  -2.37      147  |   -0.99 2388 |   -1.38 2708 |   -8.92 2042 |  Loyola Maryland
2700  Shaine Parker             =  -2.38       90  |   -1.54 2749 |   -0.84 2367 |  -42.75 2974 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Paige Lofing              =  -2.38      139  |   -0.66 2099 |   -1.72 2823 |  -21.26 2652 |  Montana
2702  London Gamble             =  -2.38      149  |   -1.29 2607 |   -1.08 2554 |  -20.94 2647 |  UC Riverside
2703  Cadence Dykstra           =  -2.39      276  |   -2.29 2926 |   -0.10 1646 |  -14.61 2333 |  Lindenwood
2704  Zala Srot                 =  -2.39      185  |   -0.89 2317 |   -1.51 2756 |  -13.19 2261 |  Fordham
2705  Sydnie Rodriguez          =  -2.40      169  |   -1.32 2624 |   -1.07 2546 |  -19.66 2593 |  San Jose St.
2706  Chasity Wilson            =  -2.40      176  |   -1.62 2777 |   -0.78 2314 |  -27.07 2811 |  UMES
2707  Hana Abdel Aal            =  -2.40      126  |   -0.98 2386 |   -1.42 2728 |  -32.14 2901 |  Bellarmine
2708  Azjah Reeves              =  -2.41      126  |   -1.42 2687 |   -0.99 2487 |  -24.06 2733 |  Presbyterian
2709  Juliana Aragon            =  -2.41      158  |   +0.08 1425 |   -2.49 2966 |  -15.14 2363 |  Cal St. Fullerton
2710  Jakyra Jackson            =  -2.41      178  |   -1.16 2526 |   -1.25 2654 |  -22.45 2684 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kaelyn Flowers            =  -2.42      145  |   -0.50 1952 |   -1.92 2880 |  -17.08 2460 |  Kennesaw St.
2712  Amira Ofunniyin           =  -2.42      145  |   -1.77 2832 |   -0.66 2211 |  -19.43 2579 |  Gardner-Webb
2713  Liz Udeze                 =  -2.42      138  |   -0.12 1576 |   -2.31 2951 |  -17.40 2480 |  Hawaii
2714  Carla Subirats            =  -2.44      166  |   -1.26 2582 |   -1.18 2607 |  -11.21 2169 |  UMass Lowell
2715  Kiyla Fowler              =  -2.44      128  |   -1.01 2407 |   -1.43 2731 |  -24.18 2737 |  Mount St. Mary's
2716  Kyleigh Brown             =  -2.44      265  |   -0.49 1941 |   -1.95 2889 |  -14.48 2327 |  Portland St.
2717  Daniella Matus            =  -2.44      114  |   -0.65 2082 |   -1.79 2850 |  -18.84 2551 |  Delaware
2718  Myla Benton               =  -2.44       96  |   -1.53 2747 |   -0.91 2428 |  -13.90 2298 |  Temple
2719  Kendall Dykstra           =  -2.44      135  |   -0.71 2154 |   -1.74 2834 |  -21.03 2650 |  Utah Tech
2720  Irene Asensio Mañosa      =  -2.45       93  |   -1.56 2757 |   -0.89 2402 |  -20.26 2618 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Lauren Walker             =  -2.45       99  |   -1.48 2712 |   -0.98 2481 |  -23.86 2729 |  UNI
2722  Faye Williams             =  -2.46      150  |   -1.68 2801 |   -0.78 2319 |  -28.06 2829 |  Southeast Mo. St.
2723  Kaylynn Janes             =  -2.46      126  |   -2.42 2941 |   -0.04 1574 |  -22.63 2688 |  UNI
2724  Lexi Salazar              =  -2.46      138  |   -1.14 2513 |   -1.32 2686 |  -16.23 2428 |  American
2725  Alyssa Bowen              =  -2.46      142  |   -0.87 2302 |   -1.59 2783 |  -19.65 2591 |  Utah Tech
2726  Skyla Mastronardi         =  -2.47      114  |   -1.34 2642 |   -1.13 2581 |  -14.77 2347 |  William & Mary
2727  Kendal Robinson           =  -2.47      145  |   -1.38 2665 |   -1.09 2558 |  -12.16 2216 |  Wichita St.
2728  Shun'teria Anumele        =  -2.48      108  |   -1.48 2717 |   -1.00 2503 |  -24.85 2752 |  Alabama A&M
2729  Tahjae Hawes              =  -2.48      141  |   -0.87 2305 |   -1.61 2793 |  -13.29 2268 |  Bethune-Cookman
2730  Eryn McKinzie             =  -2.48      125  |   -0.26 1714 |   -2.22 2938 |  -40.97 2965 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Paris Locke               =  -2.48      173  |   -1.67 2799 |   -0.81 2348 |  -22.29 2681 |  N.C. A&T
2732  Aaliyah Youngblood        =  -2.48      235  |   -0.56 2009 |   -1.92 2879 |   -2.66 1611 |  Indiana St.
2733  Kristen Johnson           =  -2.49      132  |   -0.94 2345 |   -1.55 2767 |  -25.79 2777 |  Florida A&M
2734  Alecia Doyle              =  -2.49      138  |   -1.98 2876 |   -0.51 2097 |  -14.62 2335 |  NIU
2735  Kayla Sullivan            =  -2.49       75  |   -1.03 2425 |   -1.46 2743 |  -29.12 2850 |  Kennesaw St.
2736  Tanavia Turpin            =  -2.50      217  |   -1.92 2858 |   -0.58 2149 |  -16.55 2445 |  New Haven
2737  Madison Johnson           =  -2.50      146  |   -2.49 2948 |   -0.01 1547 |  -21.28 2653 |  CSU Bakersfield
2738  Kaylee Ward               =  -2.50      138  |   -0.72 2167 |   -1.78 2844 |  -25.91 2783 |  Oral Roberts
2739  Teniesha Clarke           =  -2.50      136  |   -0.73 2172 |   -1.77 2842 |  -20.19 2614 |  Akron
2740  Cici Hernandez            =  -2.51      178  |   -0.64 2075 |   -1.86 2871 |  -16.44 2440 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Lanae Riley               =  -2.51      216  |   -0.65 2085 |   -1.86 2869 |  -20.04 2611 |  Morehead St.
2742  Tea Cleante               =  -2.52      101  |   -2.52 2952 |   -0.00 1527 |   -9.08 2056 |  Kansas St.
2743  Olivia Smith              =  -2.52      266  |   -0.47 1915 |   -2.05 2910 |  -20.33 2621 |  UT Martin
2744  Candela Garcia-Escribano  =  -2.53      241  |   -2.46 2945 |   -0.07 1618 |  -20.76 2641 |  Stetson
2745  Saoirse Smart             =  -2.53       80  |   -1.73 2824 |   -0.80 2340 |  -31.23 2891 |  Presbyterian
2746  Layke Fields              =  -2.54       77  |   -2.53 2957 |   -0.01 1538 |  -28.12 2831 |  Mercyhurst
2747  Mia Jordan                =  -2.54      134  |   -1.55 2754 |   -0.99 2489 |  -16.54 2444 |  Fla. Atlantic
2748  Gemma Wichmann            =  -2.54      163  |   -1.52 2744 |   -1.02 2515 |  -16.33 2435 |  Loyola Chicago
2749  Missy Nuku                =  -2.55      157  |   -2.60 2962 |   +0.06 1456 |  -19.40 2577 |  Sacred Heart
2750  Tocarra Johnson           =  -2.55       84  |   -1.79 2836 |   -0.76 2307 |  -22.53 2686 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  LeAire Nicks              =  -2.55      111  |   -1.64 2782 |   -0.92 2431 |  -21.67 2667 |  Norfolk St.
2752  Morgan Boyd               =  -2.55      120  |   -0.50 1951 |   -2.05 2911 |  -28.20 2832 |  McNeese
2753  Heidi Smith               =  -2.55      244  |   -1.32 2625 |   -1.23 2643 |  -19.46 2581 |  Morehead St.
2754  Aretha Linger             =  -2.55      168  |   -1.37 2661 |   -1.18 2615 |  -21.95 2671 |  Presbyterian
2755  Ashari Cassell            =  -2.56       99  |   -0.52 1972 |   -2.03 2903 |  -23.01 2704 |  Cal St. Fullerton
2756  Peyton Wohlford           =  -2.56      108  |   -1.67 2797 |   -0.89 2403 |  -22.04 2673 |  Wyoming
2757  Erica Hall                =  -2.56      202  |   -1.31 2614 |   -1.25 2655 |  -15.98 2413 |  Mercyhurst
2758  Laura Vera Ramirez        =  -2.57      219  |   -1.53 2746 |   -1.04 2527 |  -14.76 2345 |  New Haven
2759  Neta Mayshar              =  -2.57      103  |   -1.45 2698 |   -1.12 2575 |  -14.05 2306 |  Vermont
2760  Hailey Buckman            =  -2.57      245  |   -0.86 2294 |   -1.71 2818 |  -22.73 2691 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Taylor Donaldson          =  -2.57      187  |   -1.23 2567 |   -1.35 2694 |  -17.49 2489 |  Wyoming
2762  Kailyn Berry              =  -2.58      114  |   -0.96 2372 |   -1.61 2799 |  -26.71 2800 |  Long Beach St.
2763  Abby Price                =  -2.58      130  |   -1.40 2680 |   -1.18 2611 |  -20.35 2624 |  Maine
2764  Yasmine Djibril           =  -2.59      171  |   -2.50 2950 |   -0.08 1629 |  -14.13 2311 |  Canisius
2765  Mariah Hardy              =  -2.59      131  |   -1.66 2790 |   -0.93 2444 |  -12.68 2241 |  Bucknell
2766  Mihjae Hayes              =  -2.59      224  |   -1.88 2851 |   -0.71 2258 |  -30.11 2869 |  Morgan St.
2767  Nyodie Guerard            =  -2.60      174  |   -2.28 2924 |   -0.32 1878 |  -25.98 2785 |  Mount St. Mary's
2768  Nalah Smith               =  -2.60      148  |   -2.22 2919 |   -0.38 1949 |  -17.47 2488 |  Brown
2769  Kati Ollilainen           =  -2.61      243  |   -2.00 2884 |   -0.61 2172 |  -14.62 2334 |  Wyoming
2770  Avery Blue                =  -2.62       87  |   -2.04 2888 |   -0.57 2143 |  -38.02 2951 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Amy Pateman               =  -2.62       85  |   -1.05 2441 |   -1.57 2773 |  -29.36 2855 |  UC Riverside
2772  Dylan Swindle             =  -2.62      159  |   -0.14 1592 |   -2.48 2965 |  -16.38 2437 |  Cal St. Fullerton
2773  Hedda Hakanson            =  -2.62      110  |   -1.89 2854 |   -0.73 2277 |  -13.65 2283 |  UMass Lowell
2774  Nandinkhusel Nyamjav      =  -2.62      191  |   -0.86 2289 |   -1.76 2839 |  -22.24 2679 |  Tennessee St.
2775  Hana Predojevic           =  -2.62      210  |   -0.30 1745 |   -2.32 2952 |  -20.16 2613 |  Campbell
2776  Elena Bertrand            =  -2.62      110  |   -1.33 2632 |   -1.29 2674 |  -23.51 2717 |  Lipscomb
2777  ADENA.WEBSTER             =  -2.63      227  |   -1.71 2817 |   -0.91 2430 |  -11.47 2182 |  South Carolina St.
2778  Haylie Adamski            =  -2.63      220  |   -1.70 2813 |   -0.93 2441 |  -12.57 2237 |  Lafayette
2779  Olivia Hilliard           =  -2.63       95  |   -1.19 2548 |   -1.44 2735 |  -18.90 2557 |  East Carolina
2780  Kenadi Banks              =  -2.63       96  |   -1.12 2495 |   -1.51 2759 |  -40.82 2963 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Tyler Jones               =  -2.64      172  |   -1.21 2554 |   -1.43 2732 |  -25.42 2767 |  UT Martin
2782  Evangelia Paulk           =  -2.64       73  |   -1.07 2453 |   -1.57 2775 |  -18.59 2541 |  Iowa St.
2783  Katarina Veljovic         =  -2.64      174  |   -1.46 2700 |   -1.18 2616 |  -29.16 2851 |  Niagara
2784  Safiyah Sugapong          =  -2.64       85  |   -1.46 2702 |   -1.18 2617 |  -30.29 2875 |  Denver
2785  Dessirae Ulmer            =  -2.65       77  |   -0.77 2209 |   -1.87 2875 |  -41.16 2966 |  Cal Poly
2786  Kate Allard               =  -2.66      220  |   -0.65 2080 |   -2.02 2898 |   -9.66 2100 |  Boston U.
2787  Tove Caesar               =  -2.67      138  |   -1.28 2599 |   -1.39 2711 |  -33.01 2909 |  Houston Christian
2788  Dalayja Hurt-Floyd        =  -2.67      126  |   -1.73 2822 |   -0.95 2460 |  -40.09 2960 |  Southern U.
2789  Lihi Azouri               =  -2.67      139  |   -0.63 2067 |   -2.04 2908 |  -17.77 2504 |  Saint Mary's (CA)
2790  Julia Webster             =  -2.70      155  |   -1.42 2688 |   -1.28 2667 |  -24.71 2749 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Leah Bullard              =  -2.70       80  |   -1.34 2643 |   -1.36 2698 |  -33.06 2910 |  Northern Ariz.
2792  Erin Henry                =  -2.71      172  |   -1.61 2774 |   -1.10 2561 |  -18.32 2525 |  ULM
2793  Taziya Harris             =  -2.72      123  |   -1.01 2406 |   -1.71 2821 |  -21.36 2657 |  Alabama A&M
2794  Janessa Williams          =  -2.74      223  |   -1.52 2743 |   -1.22 2633 |  -19.13 2567 |  LIU
2795  Amaya Shaw                =  -2.74      128  |   -1.36 2656 |   -1.38 2706 |  -24.01 2732 |  UNC Asheville
2796  Raven LeXander            =  -2.74      135  |   -2.35 2932 |   -0.39 1962 |  -24.99 2757 |  Stetson
2797  Nikki Stanic              =  -2.74       89  |   -1.42 2686 |   -1.33 2688 |  -37.11 2943 |  Houston Christian
2798  Keanna Coburn             =  -2.75      107  |   -1.50 2729 |   -1.25 2658 |  -33.12 2911 |  Mississippi Val.
2799  Olivia Borsutzki          =  -2.76      217  |   -2.30 2927 |   -0.46 2029 |  -23.64 2719 |  Merrimack
2800  Carlotta Cocuzza          =  -2.76      110  |   -1.27 2589 |   -1.49 2751 |  -26.06 2788 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Mia Smith                 =  -2.77      107  |   -0.53 1979 |   -2.24 2940 |  -30.31 2876 |  Lipscomb
2802  Iriona Gravley            =  -2.77      118  |   -1.45 2697 |   -1.32 2687 |  -35.74 2927 |  FDU
2803  Jawelle Daquin            =  -2.78      122  |   -2.05 2889 |   -0.73 2278 |  -36.84 2939 |  Central Mich.
2804  Ebere Egbirika            =  -2.78      121  |   -1.33 2627 |   -1.45 2738 |  -29.02 2846 |  Saint Peter's
2805  Konstantina Mantziori     =  -2.79      189  |   -1.42 2690 |   -1.36 2701 |  -18.54 2538 |  Lindenwood
2806  Karmen McDuffie           =  -2.80       80  |   -1.09 2473 |   -1.71 2819 |  -39.62 2959 |  Mount St. Mary's
2807  Allia von Schlegell       =  -2.81      212  |   -1.32 2623 |   -1.49 2750 |  -17.38 2478 |  Valparaiso
2808  Madison Bush-Lewis        =  -2.82      157  |   -2.67 2969 |   -0.15 1694 |  -17.72 2500 |  Winthrop
2809  Marley Jeffers            =  -2.82      200  |   -2.62 2964 |   -0.20 1753 |  -28.53 2837 |  UMES
2810  Jayden Terry              =  -2.82      183  |   -0.63 2065 |   -2.19 2931 |  -24.65 2747 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Mya Mayberry              =  -2.83       93  |   -0.85 2282 |   -1.98 2893 |  -20.57 2632 |  North Florida
2812  Maria Kealy               =  -2.83      149  |   -0.80 2237 |   -2.03 2904 |  -17.21 2470 |  Quinnipiac
2813  Addison Melton            =  -2.83      186  |   +0.18 1322 |   -3.02 2987 |  -20.39 2627 |  Tennessee St.
2814  Lily Deng Lual            =  -2.84       92  |   -2.18 2912 |   -0.66 2210 |  -41.35 2967 |  Niagara
2815  Lamaria Estridge          =  -2.84      169  |   -0.42 1852 |   -2.42 2960 |  -20.62 2634 |  Saint Peter's
2816  CHASE.THOMAS              =  -2.84      236  |   -2.49 2949 |   -0.35 1915 |   -9.40 2075 |  South Carolina St.
2817  Jahzara Leamon            =  -2.85       72  |   -2.35 2931 |   -0.50 2083 |  -47.06 2984 |  Morgan St.
2818  Valentina Vrcan           =  -2.85      207  |   -1.21 2555 |   -1.64 2805 |  -13.31 2270 |  Central Conn. St.
2819  Rylan Buschell            =  -2.85      165  |   -2.20 2914 |   -0.65 2209 |  -34.33 2916 |  Central Mich.
2820  DeAvion Wilson            =  -2.85      224  |   -0.97 2375 |   -1.89 2876 |  -32.55 2906 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Aliza Murray              =  -2.86      149  |   -2.38 2936 |   -0.48 2046 |  -29.66 2860 |  UMES
2822  Mireia Jurado             =  -2.86      207  |   -1.16 2522 |   -1.71 2817 |  -15.04 2357 |  Loyola Chicago
2823  Grecia Ferrer Leal        =  -2.86      202  |   -2.75 2974 |   -0.11 1660 |  -14.36 2320 |  FIU
2824  Indiya Bowen              =  -2.87      220  |   -1.32 2622 |   -1.55 2765 |  -21.09 2651 |  Ark.-Pine Bluff
2825  Kaliya Perry              =  -2.87      195  |   -1.58 2767 |   -1.29 2673 |  -27.77 2823 |  UMES
2826  Chloe Sisco               =  -2.87      120  |   -1.65 2788 |   -1.22 2640 |  -26.85 2805 |  Chicago St.
2827  Emerson Thompson          =  -2.88      185  |   -1.68 2802 |   -1.20 2627 |  -21.33 2656 |  Campbell
2828  Alexis Swillis            =  -2.88      174  |   -1.89 2853 |   -0.99 2491 |  -19.63 2589 |  Nevada
2829  CC Quigley                =  -2.90       80  |   -2.23 2920 |   -0.67 2221 |  -30.59 2881 |  Lipscomb
2830  Nina Višnjevac            =  -2.91      148  |   -0.25 1706 |   -2.65 2976 |  -18.86 2553 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Laila Hankerson           =  -2.92      152  |   -1.98 2875 |   -0.94 2454 |  -17.64 2499 |  Colgate
2832  Taryn Thompson            =  -2.92      122  |   -1.97 2874 |   -0.94 2458 |  -23.82 2726 |  Gardner-Webb
2833  Favour Anyaele            =  -2.93      155  |   -2.42 2940 |   -0.51 2099 |  -26.92 2807 |  Stetson
2834  Jah'Nae Stevens           =  -2.93       94  |   -1.10 2483 |   -1.83 2860 |  -25.65 2774 |  Central Conn. St.
2835  Ahmani Klabunde           =  -2.96      165  |   -0.77 2204 |   -2.20 2933 |  -18.18 2517 |  Queens (NC)
2836  Tacko Sy                  =  -2.97       70  |   -1.47 2707 |   -1.50 2754 |  -45.02 2978 |  Bellarmine
2837  Ella Meabon               =  -2.97      182  |   -2.32 2929 |   -0.65 2205 |  -15.75 2398 |  Colgate
2838  Jailynn Clayton           =  -3.00      216  |   -1.94 2864 |   -1.06 2541 |  -25.78 2776 |  UMES
2839  Asia Keels                =  -3.01      146  |   -2.27 2923 |   -0.74 2287 |  -19.47 2582 |  Norfolk St.
2840  Kaitlyn Adams             =  -3.01      155  |   -1.82 2843 |   -1.19 2619 |  -38.81 2955 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Keelie Kronberger         =  -3.01      187  |   -1.40 2679 |   -1.61 2796 |  -21.62 2665 |  Oral Roberts
2842  Bailey Burns              =  -3.02      133  |   -2.63 2965 |   -0.39 1959 |  -43.40 2976 |  Texas Southern
2843  Danaeja Romero- Ah Sam    =  -3.02      191  |   -1.66 2793 |   -1.36 2699 |  -23.50 2716 |  Georgia St.
2844  Phoena Dadson             =  -3.02      106  |   -1.74 2827 |   -1.28 2669 |  -35.52 2924 |  Stonehill
2845  Madison Holden            =  -3.02      211  |   -0.86 2291 |   -2.16 2927 |  -15.99 2414 |  Grambling
2846  Jayla Koser               =  -3.02      160  |   -1.35 2651 |   -1.67 2810 |  -29.71 2861 |  Mount St. Mary's
2847  Annarose Tyre             =  -3.03      250  |   -0.49 1934 |   -2.54 2970 |  -18.14 2515 |  West Florida
2848  Keona McGee               =  -3.05      231  |   -0.90 2320 |   -2.15 2926 |  -22.05 2674 |  Chicago St.
2849  Laia Monclova             =  -3.05      209  |   -1.38 2667 |   -1.67 2812 |  -22.88 2697 |  Denver
2850  Blessing Teamer           =  -3.05       94  |   -1.95 2868 |   -1.11 2568 |  -31.30 2892 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Somah Kamara              =  -3.06      246  |   -1.13 2500 |   -1.93 2884 |  -20.25 2617 |  Tennessee St.
2852  Makylah Moore             =  -3.07      230  |   -0.99 2389 |   -2.08 2913 |  -25.56 2773 |  UMES
2853  Chloe Gannon              =  -3.08      141  |   -1.47 2710 |   -1.60 2791 |  -26.71 2801 |  Southern Ind.
2854  Agatha Agba               =  -3.08      111  |   -1.48 2718 |   -1.60 2789 |  -35.13 2922 |  Wagner
2855  Gabrielle Edo             =  -3.08      163  |   -1.57 2764 |   -1.51 2757 |  -37.35 2946 |  LSU New Orleans
2856  Jadaya Branch             =  -3.09      189  |   -0.89 2315 |   -2.20 2935 |  -34.49 2917 |  LSU New Orleans
2857  Sydney Huskey             =  -3.09       83  |   -1.48 2720 |   -1.61 2798 |  -41.45 2969 |  LIU
2858  Sara Basaran              =  -3.09      194  |   -1.34 2637 |   -1.76 2837 |  -28.96 2844 |  Northern Ky.
2859  Delaney Cooper            =  -3.10      121  |   -1.96 2870 |   -1.14 2590 |  -32.70 2907 |  Coppin St.
2860  Victoria Baker            =  -3.10      206  |   -1.31 2617 |   -1.78 2846 |  -23.26 2708 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Izabella Asp              =  -3.11      129  |   -1.12 2494 |   -1.99 2894 |  -16.24 2430 |  UMass Lowell
2862  Jada Landers              =  -3.11      159  |   -1.98 2877 |   -1.13 2582 |  -35.53 2926 |  Texas Southern
2863  Lauren Nelson             =  -3.13      125  |   -1.40 2677 |   -1.73 2828 |  -35.53 2925 |  Alcorn
2864  Payton Futch              =  -3.13      129  |   -2.12 2901 |   -1.01 2508 |  -25.22 2762 |  Little Rock
2865  Hannah Fields             =  -3.13      175  |   -2.59 2961 |   -0.54 2120 |  -30.71 2885 |  Houston Christian
2866  Jasmine Felton            =  -3.14      298  |   -1.33 2628 |   -1.81 2856 |  -17.13 2464 |  Campbell
2867  Kalise Hill               =  -3.15      216  |   -1.12 2498 |   -2.02 2901 |  -27.55 2819 |  UMES
2868  Grace Lanier              =  -3.18      237  |   -1.57 2761 |   -1.61 2795 |  -20.25 2616 |  Georgia St.
2869  Jada Bates                =  -3.18      181  |   -1.63 2779 |   -1.55 2766 |  -23.81 2725 |  N.C. A&T
2870  Zoe Newland               =  -3.18      225  |   -1.24 2576 |   -1.94 2886 |  -24.51 2745 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Julieta Ceja              =  -3.19      260  |   -2.32 2928 |   -0.87 2396 |  -13.73 2290 |  South Alabama
2872  Marina Artero             =  -3.19      240  |   -1.62 2778 |   -1.57 2776 |  -23.45 2715 |  Evansville
2873  Joy Osigwe                =  -3.20      117  |   -0.99 2391 |   -2.21 2936 |  -25.00 2758 |  Fordham
2874  Avery Kelley              =  -3.21      253  |   -0.92 2333 |   -2.29 2948 |  -22.79 2693 |  Evansville
2875  Camryn Golston            =  -3.21      191  |   -0.15 1604 |   -3.06 2990 |  -15.52 2383 |  South Alabama
2876  Nahia Esnaola             =  -3.23      113  |   -1.64 2783 |   -1.59 2781 |  -36.16 2932 |  Wagner
2877  Triniti Ralston           =  -3.23      114  |   -2.03 2887 |   -1.20 2628 |  -36.53 2935 |  Bellarmine
2878  Nicole Willardson         =  -3.24      116  |   -1.47 2706 |   -1.77 2843 |  -17.53 2490 |  Weber St.
2879  Praise Matthews           =  -3.26       91  |   -2.84 2980 |   -0.42 1995 |  -37.22 2944 |  Le Moyne
2880  Avari Berry               =  -3.27      246  |   -1.37 2662 |   -1.90 2878 |  -22.59 2687 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  LaNicia Parker            =  -3.27      211  |   -2.08 2897 |   -1.19 2621 |  -19.63 2590 |  UNC Asheville
2882  Sophia Ross               =  -3.27       92  |   -1.86 2847 |   -1.41 2722 |  -29.60 2857 |  UNC Asheville
2883  Shani Clark               =  -3.28       71  |   -1.84 2845 |   -1.43 2734 |  -54.01 2992 |  Morgan St.
2884  Jaida Cameron             =  -3.29      141  |   -1.57 2763 |   -1.72 2825 |  -30.69 2883 |  UMES
2885  Zara Sestan               =  -3.30      252  |   -2.51 2951 |   -0.79 2325 |  -22.99 2702 |  Charleston So.
2886  Kristen Kelly             =  -3.33      253  |   -2.44 2942 |   -0.89 2408 |  -22.88 2698 |  Merrimack
2887  Becca Milon               =  -3.33      149  |   -1.47 2704 |   -1.87 2872 |  -26.51 2797 |  Northwestern St.
2888  Summer Davis              =  -3.33      225  |   -2.11 2900 |   -1.22 2641 |  -30.22 2873 |  Central Mich.
2889  Kennedy Coles             =  -3.33      148  |   -1.30 2610 |   -2.04 2907 |  -30.93 2889 |  Niagara
2890  Sophia Priestley          =  -3.35      123  |   -2.15 2907 |   -1.21 2629 |  -35.19 2923 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Dasia Hyams               =  -3.35      196  |   -1.59 2771 |   -1.76 2838 |  -30.22 2874 |  Houston Christian
2892  Reese Roggenburk          =  -3.36      192  |   -1.87 2848 |   -1.49 2749 |  -25.37 2766 |  Stonehill
2893  Yar Manyiel               =  -3.36       97  |   -2.06 2894 |   -1.30 2676 |  -36.91 2941 |  Southeast Mo. St.
2894  Zaria Hurston             =  -3.38      157  |   -2.12 2902 |   -1.25 2657 |  -39.15 2957 |  Southern U.
2895  Solene Jackson            =  -3.38       96  |   -2.63 2967 |   -0.74 2289 |  -27.55 2820 |  Jacksonville St.
2896  Tajenae Gooden            =  -3.38      238  |   -0.50 1950 |   -2.88 2986 |  -34.64 2918 |  LSU New Orleans
2897  Clara Glad                =  -3.39      264  |   -2.21 2916 |   -1.18 2618 |  -21.29 2654 |  Eastern Ill.
2898  Alisha Nunley             =  -3.40      155  |   -2.86 2982 |   -0.54 2123 |  -38.23 2952 |  Southern U.
2899  Breana Delaney            =  -3.41      187  |   -1.48 2714 |   -1.93 2883 |  -26.64 2799 |  Stonehill
2900  Lenora Nkangwen           =  -3.43       97  |   -1.78 2834 |   -1.65 2807 |  -39.55 2958 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Ja'la Douglas             =  -3.45      191  |   -1.17 2533 |   -2.28 2945 |  -29.02 2847 |  Mississippi Val.
2902  Gaia Castelli             =  -3.45      168  |   -1.09 2474 |   -2.36 2956 |  -32.15 2902 |  Northern Ky.
2903  Shaniyah McCarthy         =  -3.46      106  |   -0.76 2198 |   -2.70 2980 |  -36.87 2940 |  Florida A&M
2904  Natalie Huff              =  -3.46      158  |   -0.30 1744 |   -3.16 2992 |  -37.94 2949 |  Southeastern La.
2905  Makayla Legette           =  -3.48      192  |   -1.69 2807 |   -1.79 2849 |  -19.93 2605 |  Gardner-Webb
2906  Nicora Patrick            =  -3.48      124  |   -2.00 2883 |   -1.48 2747 |  -22.25 2680 |  Central Conn. St.
2907  Jordan Brooks             =  -3.49      130  |   -2.18 2911 |   -1.31 2681 |  -26.31 2792 |  Gardner-Webb
2908  Sarah Hurley              =  -3.49      171  |   -0.65 2086 |   -2.84 2983 |  -15.86 2405 |  Cleveland St.
2909  Chloe Crawford            =  -3.51      131  |   -1.80 2840 |   -1.71 2822 |  -38.32 2954 |  N.C. Central
2910  Eli Clark                 =  -3.51      203  |   -1.79 2838 |   -1.73 2830 |  -25.05 2759 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Maddy Tauro               =  -3.52       85  |   -2.34 2930 |   -1.18 2613 |  -45.65 2979 |  Cal Poly
2912  Jade Campbell             =  -3.53      130  |   -1.94 2866 |   -1.59 2782 |  -36.75 2938 |  Niagara
2913  Dzenifera Rieksta         =  -3.56      147  |   -2.15 2909 |   -1.41 2723 |  -35.05 2921 |  Northern Ky.
2914  Krystal Haddock           =  -3.57      160  |   -2.38 2935 |   -1.19 2622 |  -26.15 2789 |  Presbyterian
2915  Leigha Acoff              =  -3.58      105  |   -1.75 2829 |   -1.83 2859 |  -40.72 2962 |  Bellarmine
2916  Cadence Johnson           =  -3.58      119  |   -1.71 2815 |   -1.87 2873 |  -24.69 2748 |  UAlbany
2917  Skylah Kemp               =  -3.58      197  |   -1.46 2701 |   -2.12 2919 |  -30.06 2866 |  Delaware St.
2918  Corynne Hauser            =  -3.62      156  |   -1.07 2457 |   -2.55 2971 |  -18.72 2546 |  Kent St.
2919  Lillian Merow             =  -3.62       90  |   -0.83 2269 |   -2.79 2982 |  -50.99 2991 |  Southeastern La.
2920  Marianah Achol            =  -3.65      165  |   -2.53 2956 |   -1.12 2576 |  -43.12 2975 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sydney Postell            =  -3.68       74  |   -1.64 2785 |   -2.04 2905 |  -48.87 2987 |  Le Moyne
2922  Rylee Sagester            =  -3.68      193  |   -1.02 2423 |   -2.66 2977 |  -27.18 2813 |  Wright St.
2923  Sierra Chambers           =  -3.69      214  |   -1.49 2724 |   -2.20 2934 |  -19.06 2562 |  Nevada
2924  Sophie Locatelli          =  -3.69      250  |   -2.73 2973 |   -0.96 2466 |  -22.97 2701 |  Stetson
2925  Mazzy O'Brien             =  -3.70      161  |   -2.83 2977 |   -0.87 2392 |  -27.07 2810 |  Chicago St.
2926  Dacarra Ward              =  -3.72      200  |   -1.68 2803 |   -2.04 2906 |  -28.03 2828 |  Southeast Mo. St.
2927  Jamie Kent                =  -3.73      249  |   -1.55 2753 |   -2.18 2930 |  -23.80 2724 |  Merrimack
2928  Katie Leonard             =  -3.74      168  |   -1.36 2653 |   -2.38 2958 |  -20.87 2642 |  Cornell
2929  Kayce Hyman               =  -3.74      138  |   -1.93 2862 |   -1.81 2855 |  -36.56 2936 |  Bellarmine
2930  Mackenzie Joseph          =  -3.76      102  |   -2.82 2976 |   -0.93 2448 |  -47.08 2985 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Shania Nichols            =  -3.76      155  |   -1.25 2577 |   -2.51 2968 |  -20.67 2636 |  Kennesaw St.
2932  Anaja Hall                =  -3.79       93  |   -2.39 2939 |   -1.39 2714 |  -56.01 2995 |  Southern U.
2933  Zainab Olalekan           =  -3.79      128  |   -1.69 2804 |   -2.11 2915 |  -17.10 2462 |  UTEP
2934  Aunyai' Deere             =  -3.81      203  |   -1.64 2781 |   -2.17 2929 |  -24.87 2754 |  Chicago St.
2935  Natalie Barnes            =  -3.83      158  |   -1.70 2812 |   -2.13 2920 |  -26.84 2803 |  Samford
2936  Coumba Keita              =  -3.84      108  |   -2.86 2983 |   -0.98 2479 |  -42.48 2973 |  Bellarmine
2937  Sierra Patricio           =  -3.84      191  |   -2.02 2886 |   -1.82 2858 |  -25.70 2775 |  Saint Peter's
2938  Maya McCorkle             =  -3.85      189  |   -2.58 2960 |   -1.27 2661 |  -31.19 2890 |  Delaware St.
2939  Janai Jordan              =  -3.89      189  |   -2.28 2925 |   -1.61 2802 |  -23.83 2727 |  West Florida
2940  Kaylie Carr               =  -3.95       73  |   -1.52 2742 |   -2.43 2963 |  -63.56 2996 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Joi Williams              =  -3.96      225  |   -3.16 2989 |   -0.80 2337 |  -25.54 2771 |  Merrimack
2942  Jayden Scott              =  -3.96      248  |   -1.40 2673 |   -2.56 2972 |  -24.50 2744 |  Evansville
2943  Alivia Landy              =  -3.97      137  |   -2.89 2984 |   -1.08 2551 |  -34.97 2920 |  Wagner
2944  Jillian Dingler           =  -3.99      271  |   -2.85 2981 |   -1.14 2588 |  -15.47 2380 |  Central Conn. St.
2945  Iva Cholakoska            =  -3.99      190  |   -2.46 2944 |   -1.54 2762 |  -30.06 2867 |  Charleston So.
2946  Nihoa Dunn                =  -4.01      224  |   -1.41 2681 |   -2.60 2975 |  -19.77 2597 |  Portland St.
2947  Eva Andrews               =  -4.01      165  |   -1.87 2849 |   -2.14 2923 |  -30.16 2871 |  Mount St. Mary's
2948  Bryana Block              =  -4.05      259  |   -2.89 2985 |   -1.15 2597 |  -27.06 2809 |  Mississippi Val.
2949  Jazlyn Johnson            =  -4.07       84  |   -1.79 2839 |   -2.28 2946 |  -50.18 2990 |  Alcorn
2950  Abigail Shoff             =  -4.09      204  |   -2.07 2896 |   -2.02 2900 |  -18.84 2550 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ixana Winters             =  -4.10      259  |   -1.89 2852 |   -2.21 2937 |  -26.91 2806 |  Mississippi Val.
2952  Gianna Ericksen           =  -4.11      158  |   -2.39 2938 |   -1.72 2827 |  -43.90 2977 |  LSU New Orleans
2953  Chrishunti Walker         =  -4.12       88  |   -2.15 2908 |   -1.97 2891 |  -49.33 2988 |  Alcorn
2954  Valentina Saric           =  -4.18      174  |   -2.72 2972 |   -1.46 2741 |  -30.88 2887 |  Mount St. Mary's
2955  Niah Rhodes               =  -4.20      168  |   -0.64 2070 |   -3.56 2993 |  -30.51 2878 |  Florida A&M
2956  Shiriah Harris            =  -4.21      126  |   -2.37 2934 |   -1.84 2863 |  -28.83 2841 |  Gardner-Webb
2957  Alyssa Febres             =  -4.21      166  |   -2.09 2898 |   -2.12 2916 |  -27.83 2824 |  Presbyterian
2958  Molly Masingale           =  -4.25      239  |   -2.52 2953 |   -1.73 2832 |  -20.75 2639 |  Wofford
2959  Sofia Ekh                 =  -4.26      248  |   -2.21 2918 |   -2.05 2909 |  -25.99 2786 |  Charleston So.
2960  Icesis Thomas             =  -4.28       73  |   -2.69 2970 |   -1.59 2784 |  -46.86 2983 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Kayla Lindsey             =  -4.30      172  |   -3.31 2991 |   -0.99 2492 |  -24.86 2753 |  ULM
2962  Skye Pepp                 =  -4.32      217  |   -1.94 2865 |   -2.38 2957 |  -30.56 2880 |  Delaware St.
2963  Sami Mancini              =  -4.32      181  |   -2.05 2891 |   -2.27 2943 |  -32.26 2903 |  Utah St.
2964  Kara Bartels              =  -4.36      163  |   -3.11 2988 |   -1.24 2652 |  -38.94 2956 |  Central Mich.
2965  Jailenn Green             =  -4.37      177  |   -2.20 2913 |   -2.17 2928 |  -37.57 2948 |  Central Mich.
2966  Destinie Gordon           =  -4.38      219  |   -1.36 2652 |   -3.02 2988 |  -37.49 2947 |  LSU New Orleans
2967  Taylor Crawford           =  -4.41       75  |   -1.74 2826 |   -2.67 2978 |  -50.00 2989 |  Mississippi Val.
2968  Michaela Bogans           =  -4.41      193  |   -3.47 2994 |   -0.94 2450 |  -42.27 2972 |  Texas Southern
2969  Bray'ana Miles            =  -4.45      285  |   -2.52 2954 |   -1.93 2882 |  -27.71 2822 |  Coppin St.
2970  Courtney Swider           =  -4.46      175  |   -2.13 2904 |   -2.33 2954 |  -25.82 2779 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Genesis Schneeberg        =  -4.48      202  |   -1.95 2867 |   -2.53 2969 |  -25.24 2763 |  Campbell
2972  Jalyn Moore               =  -4.52      244  |   -2.10 2899 |   -2.43 2961 |  -29.10 2849 |  Niagara
2973  Kaiden Kreinhagen         =  -4.58      258  |   -2.36 2933 |   -2.23 2939 |  -25.34 2765 |  Evansville
2974  Kenya Ramsey              =  -4.69       98  |   -2.61 2963 |   -2.09 2914 |  -55.44 2994 |  Morgan St.
2975  Maja Dilen                =  -4.77      115  |   -2.45 2943 |   -2.32 2953 |  -42.18 2971 |  Wright St.
2976  Sophia Edwin              =  -4.80      237  |   -2.21 2917 |   -2.59 2974 |  -37.34 2945 |  LSU New Orleans
2977  Violeta Rojas             =  -4.81      182  |   -2.66 2968 |   -2.14 2924 |  -36.08 2931 |  Niagara
2978  Lauren Cummings           =  -4.83      184  |   -2.52 2955 |   -2.30 2950 |  -34.03 2914 |  Charleston So.
2979  Alana Powell              =  -4.89      197  |   -2.21 2915 |   -2.69 2979 |  -31.55 2896 |  Mount St. Mary's
2980  Noelle Hubert             =  -4.92      188  |   -2.63 2966 |   -2.29 2947 |  -35.86 2930 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Grace Strickland          =  -4.96      204  |   -3.45 2993 |   -1.50 2755 |  -41.55 2970 |  Texas Southern
2982  Micah Cooper              =  -4.96      153  |   -0.71 2153 |   -4.25 2996 |  -47.15 2986 |  Southeastern La.
2983  Jada Morgan               =  -4.97      116  |   -2.78 2975 |   -2.19 2932 |  -46.11 2981 |  Alcorn
2984  Saray White               =  -5.00      124  |   -1.36 2655 |   -3.63 2994 |  -36.22 2934 |  CSUN
2985  Jayla Cornelius           =  -5.06      181  |   -2.47 2946 |   -2.59 2973 |  -46.84 2982 |  Texas Southern
2986  Shrouq Amer               =  -5.12      226  |   -2.71 2971 |   -2.41 2959 |  -36.59 2937 |  N.C. Central
2987  Joyce Mulumba             =  -5.19      147  |   -2.83 2979 |   -2.35 2955 |  -40.87 2964 |  Mississippi Val.
2988  Mia Carter                =  -5.19      193  |   -2.90 2986 |   -2.29 2949 |  -30.17 2872 |  Chicago St.
2989  Sydnei Marshall           =  -5.33      270  |   -2.26 2922 |   -3.07 2991 |  -30.12 2870 |  Mississippi Val.
2990  Eboni Clay                =  -5.36      218  |   -3.65 2996 |   -1.72 2824 |  -38.24 2953 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Rhian Comery              =  -5.43      216  |   -1.44 2693 |   -3.98 2995 |  -41.44 2968 |  LSU New Orleans
2992  Victoria Morris           =  -5.53      272  |   -3.26 2990 |   -2.27 2944 |  -34.89 2919 |  N.C. Central
2993  Marisa Gant               =  -5.59      215  |   -2.83 2978 |   -2.76 2981 |  -30.70 2884 |  Chicago St.
2994  Chardae Rumph             =  -5.96      120  |   -3.08 2987 |   -2.88 2985 |  -54.85 2993 |  Morgan St.
2995  Jisca Bila                =  -6.18      189  |   -3.32 2992 |   -2.86 2984 |  -40.42 2961 |  Niagara
2996  Lana Beslic               =  -6.54      148  |   -3.52 2995 |   -3.03 2989 |  -45.74 2980 |  Wagner
```
