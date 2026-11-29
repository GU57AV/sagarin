# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-11-28. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 28 Saturday, 1218 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 64+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.5 points
per 40 minutes; pace = 71.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +8.92      307  |   +5.11    2 |   +3.82    2 |  +55.76    5 |  LSU
   2  Dallas Loughridge         =  +7.70      213  |   +5.30    1 |   +2.40   56 |  +46.12   17 |  Michigan
   3  Ajsa Sivka                =  +7.53      201  |   +4.00   20 |   +3.53    6 |  +49.67   13 |  Kentucky
   4  Grace Knox                =  +7.44      230  |   +4.20   12 |   +3.23   14 |  +60.14    2 |  LSU
   5  Aubrey Galvan             =  +7.32      246  |   +4.82    4 |   +2.50   45 |  +39.62   63 |  Vanderbilt
   6  Jada Williams             =  +7.21      305  |   +3.73   30 |   +3.48    8 |  +52.19    7 |  LSU
   7  Jadyn Wooten              =  +7.21      286  |   +4.54    7 |   +2.68   29 |  +43.17   32 |  TCU
   8  JuJu Watkins              =  +7.18      219  |   +3.85   25 |   +3.34   10 |  +35.80   91 |  Southern California
   9  Tessa Johnson             =  +7.11      241  |   +4.05   15 |   +3.07   17 |  +29.71  175 |  South Carolina
  10  Laila Reynolds            =  +6.88      209  |   +3.16   70 |   +3.72    3 |  +55.98    4 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Zamareya Jones            =  +6.88      249  |   +4.04   17 |   +2.84   21 |  +40.96   42 |  Louisville
  12  Breya Cunningham          =  +6.78      175  |   +4.74    6 |   +2.03  112 |  +45.66   19 |  Texas
  13  Addi Mack                 =  +6.68      214  |   +3.74   28 |   +2.94   18 |  +35.70   93 |  Maryland
  14  Sahara Williams           =  +6.57      248  |   +3.40   49 |   +3.17   15 |  +39.93   58 |  Oklahoma
  15  Amiah Hargrove            =  +6.50      157  |   +3.00   77 |   +3.49    7 |  +49.99   12 |  Nebraska
  16  Berry Wallace             =  +6.45      145  |   +4.79    5 |   +1.66  218 |  +52.00    8 |  Illinois
  17  Yuting Deng               =  +6.34      234  |   +4.85    3 |   +1.48  274 |  +35.32   97 |  Oklahoma St.
  18  Sienna Betts              =  +6.29      184  |   +2.27  169 |   +4.02    1 |  +37.17   83 |  UCLA
  19  Olivia Olson              =  +6.24      211  |   +4.00   19 |   +2.24   75 |  +42.37   36 |  Michigan
  20  ZaKiyah Johnson           =  +6.17      240  |   +3.56   39 |   +2.61   35 |  +56.49    3 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Hannah Hidalgo            =  +6.06      264  |   +4.05   16 |   +2.01  113 |  +34.51  106 |  Notre Dame
  22  Liv McGill                =  +6.03      233  |   +3.66   34 |   +2.38   61 |  +37.41   81 |  Oklahoma St.
  23  Monique Bobongie          =  +6.00      186  |   +3.11   74 |   +2.89   20 |  +35.44   96 |  Michigan St.
  24  KK Arnold                 =  +5.92      209  |   +3.46   45 |   +2.47   50 |  +21.42  351 |  UConn
  25  Bryanna Preston           =  +5.90      164  |   +4.03   18 |   +1.87  149 |  +44.12   29 |  Texas
  26  Tara Daye                 =  +5.89      301  |   +3.98   22 |   +1.92  135 |  +27.66  207 |  Rutgers
  27  Te'Yala Delfosse          =  +5.82      204  |   +4.18   13 |   +1.64  225 |  +42.23   37 |  Michigan
  28  Addy Nyemchek             =  +5.80      242  |   +4.20   11 |   +1.60  232 |  +30.42  162 |  Indiana
  29  Avery Howell              =  +5.80      200  |   +4.12   14 |   +1.68  211 |  +37.84   76 |  Washington
  30  Tajianna Roberts          =  +5.77      236  |   +3.64   35 |   +2.13   89 |  +38.36   72 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Sayvia Sellers            =  +5.76      192  |   +4.34    9 |   +1.42  300 |  +38.66   68 |  Washington
  32  Joyce Edwards             =  +5.74      191  |   +3.23   60 |   +2.51   42 |  +30.13  166 |  South Carolina
  33  Brooklyn Stewart          =  +5.73      168  |   +3.43   47 |   +2.30   67 |  +46.87   15 |  Oklahoma
  34  Jerzy Robinson            =  +5.73      172  |   +3.49   42 |   +2.23   79 |  +32.39  135 |  South Carolina
  35  Britt Prince              =  +5.67      199  |   +3.62   37 |   +2.05  110 |  +41.27   39 |  Nebraska
  36  Kate Koval                =  +5.66      197  |   +3.49   43 |   +2.17   84 |  +40.70   46 |  Baylor
  37  Riley Nelson              =  +5.64      167  |   +2.10  197 |   +3.54    4 |  +34.62  104 |  Duke
  38  Sarah Strong              =  +5.63      251  |   +2.74  100 |   +2.89   19 |  +16.64  491 |  UConn
  39  Kendall Dudley            =  +5.61      176  |   +3.35   50 |   +2.25   71 |  +45.00   24 |  Michigan
  40  Clara Strack              =  +5.57      171  |   +3.19   66 |   +2.38   60 |  +47.85   14 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Mikayla Blakes            =  +5.51      258  |   +3.00   78 |   +2.51   44 |  +34.07  110 |  Vanderbilt
  42  Saniyah Hall              =  +5.48      198  |   +3.13   73 |   +2.35   64 |  +34.01  113 |  Southern California
  43  Kennedy Smith             =  +5.48      214  |   +3.70   32 |   +1.77  170 |  +31.03  151 |  Southern California
  44  Jaloni Cambridge          =  +5.47      257  |   +3.75   27 |   +1.72  194 |  +26.14  239 |  Ohio St.
  45  Emely Rodriguez           =  +5.45      212  |   +1.91  248 |   +3.54    5 |  +25.48  256 |  Syracuse
  46  Jessie-May Hall           =  +5.34      219  |   +4.41    8 |   +0.93  609 |  +40.83   45 |  TCU
  47  Imari Berry               =  +5.32      207  |   +3.64   36 |   +1.69  208 |  +40.86   44 |  Louisville
  48  Donovyn Hunter            =  +5.31      214  |   +2.86   89 |   +2.45   53 |  +30.81  155 |  UCLA
  49  Tianna Thompson           =  +5.24      213  |   +3.23   59 |   +2.01  116 |  +39.74   60 |  Baylor
  50  LeeLee Bell               =  +5.23      214  |   +1.99  219 |   +3.24   13 |  +38.48   70 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Syla Swords               =  +5.22      214  |   +2.97   81 |   +2.25   72 |  +39.09   66 |  Michigan
  52  MiLaysia Fulwiley         =  +5.17      192  |   +2.41  151 |   +2.77   24 |  +53.06    6 |  LSU
  53  Agot Makeer               =  +5.16      200  |   +3.73   31 |   +1.44  288 |  +23.96  287 |  South Carolina
  54  Madison Booker            =  +5.14      183  |   +3.14   71 |   +2.00  119 |  +38.43   71 |  Texas
  55  Oluchi Okananwa           =  +5.09      175  |   +3.89   23 |   +1.20  431 |  +34.35  108 |  Maryland
  56  Toby Fournier             =  +5.09      144  |   +2.56  125 |   +2.53   41 |  +35.77   92 |  Duke
  57  Jenica Lewis              =  +5.08      209  |   +3.99   21 |   +1.08  512 |  +34.37  107 |  Notre Dame
  58  Trinity Turner            =  +5.08      244  |   +3.48   44 |   +1.60  233 |  +35.45   95 |  Baylor
  59  Clara Silva               =  +5.07      226  |   +3.24   57 |   +1.83  159 |  +41.61   38 |  TCU
  60  Madison St. Rose          =  +5.03      242  |   +3.73   29 |   +1.30  376 |  +33.41  123 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Lanie Grant               =  +5.03      226  |   +4.25   10 |   +0.78  734 |  +40.48   53 |  TCU
  62  Kate Harpring             =  +5.03      262  |   +3.02   76 |   +2.01  115 |  +16.54  494 |  North Carolina
  63  Asia Boone                =  +5.02      188  |   +3.21   65 |   +1.82  161 |  +43.46   30 |  Kentucky
  64  KK Bransford              =  +5.01      190  |   +2.75   99 |   +2.26   69 |  +30.90  153 |  UCLA
  65  Mykelle Richards          =  +4.99      172  |   +1.59  359 |   +3.41    9 |  +39.73   61 |  Alabama
  66  Ashlynn Shade             =  +4.96      219  |   +2.87   87 |   +2.09   98 |  +16.53  495 |  UConn
  67  Kaylene Smikle            =  +4.95      212  |   +2.99   79 |   +1.97  125 |  +30.56  160 |  Tennessee
  68  Gretchen Dolan            =  +4.94      115  |   +3.40   48 |   +1.54  257 |  +51.59    9 |  Illinois
  69  Diana Collins             =  +4.90      175  |   +2.09  200 |   +2.81   22 |  +44.71   27 |  Kentucky
  70  Nevaeh Jackson            =  +4.90      280  |   +2.22  172 |   +2.68   28 |  +32.45  133 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jazzy Davidson            =  +4.86      211  |   +3.88   24 |   +0.98  574 |  +31.98  143 |  Southern California
  72  Gabby Minus               =  +4.79      161  |   +2.18  182 |   +2.61   34 |  +36.96   86 |  Tennessee
  73  Favour Nwaedozi           =  +4.78      210  |   +2.61  118 |   +2.16   85 |  +28.03  202 |  Mississippi St.
  74  Grace Grocholski          =  +4.75      243  |   +2.83   91 |   +1.92  133 |  +25.37  259 |  Minnesota
  75  Shawnee Nordstrom         =  +4.75      206  |   +2.51  126 |   +2.23   81 |  +23.92  289 |  LMU (CA)
  76  Jovana Popovic            =  +4.73      254  |   +2.51  127 |   +2.22   82 |  +13.92  596 |  UConn
  77  Clara Bielefeld           =  +4.70      191  |   +2.11  194 |   +2.59   37 |  +42.52   35 |  TCU
  78  Lara Somfai               =  +4.69      226  |   +2.95   83 |   +1.74  184 |  +40.32   57 |  TCU
  79  Aaliyah Crump             =  +4.68      172  |   +2.29  165 |   +2.39   58 |  +31.37  150 |  Duke
  80  Jayda Clark               =  +4.67      192  |   +2.77   96 |   +1.89  143 |  +35.84   90 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Alayna West               =  +4.65      245  |   +2.95   82 |   +1.71  202 |  +32.98  128 |  Alabama
  82  Aaliyah Chavez            =  +4.65      166  |   +2.65  109 |   +2.00  118 |  +36.73   88 |  Oklahoma
  83  Jacy Abii                 =  +4.64      215  |   +2.67  108 |   +1.97  123 |  +34.02  112 |  Notre Dame
  84  Achol Akot                =  +4.63      194  |   +2.77   97 |   +1.85  154 |  +21.24  356 |  North Carolina
  85  Chloe Kitts               =  +4.62      156  |   +2.48  133 |   +2.14   87 |  +26.64  230 |  South Carolina
  86  Daniela Abies             =  +4.62      201  |   +2.61  117 |   +2.01  114 |  +22.67  324 |  St. John's (NY)
  87  Savannah Swords           =  +4.61      180  |   +2.92   85 |   +1.69  209 |  +40.90   43 |  Kentucky
  88  Aaliyah Guyton            =  +4.60      122  |   +3.21   64 |   +1.39  312 |  +45.76   18 |  Illinois
  89  McKenna Woliczko          =  +4.55      206  |   +3.57   38 |   +0.98  575 |  +25.86  246 |  Iowa
  90  Tianna Chambers           =  +4.55      240  |   +2.61  119 |   +1.94  128 |  +32.22  140 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Taryn Barbot              =  +4.50      263  |   +3.21   63 |   +1.29  381 |  +33.95  114 |  Pittsburgh
  92  Naomi White               =  +4.49      177  |   +3.34   51 |   +1.15  468 |  +30.69  159 |  Tennessee
  93  Cearah Parchment          =  +4.45      111  |   +2.62  114 |   +1.83  158 |  +51.18   10 |  Illinois
  94  Delaney Thomas            =  +4.45      148  |   +1.93  236 |   +2.51   43 |  +33.61  121 |  Duke
  95  Kylee Kitts               =  +4.42      219  |   +1.75  295 |   +2.67   30 |  +26.24  236 |  Ohio St.
  96  Gisella Maul              =  +4.42      216  |   +2.71  102 |   +1.71  201 |  +26.36  233 |  California
  97  Giselle Janowski          =  +4.41      155  |   +1.98  224 |   +2.44   55 |  +27.78  204 |  Wisconsin
  98  Jada Eads                 =  +4.40      192  |   +2.14  189 |   +2.26   68 |  +30.40  163 |  Tennessee
  99  Kennedy Blair             =  +4.39      204  |   +2.85   90 |   +1.54  256 |  +28.57  195 |  Michigan St.
 100  Allison Weidner           =  +4.36      130  |   +2.70  105 |   +1.67  216 |  +45.56   20 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Uche Izoje                =  +4.34      254  |   +2.40  152 |   +1.94  126 |  +20.30  384 |  Syracuse
 102  Nunu Agara                =  +4.33      177  |   +2.23  171 |   +2.11   92 |  +32.27  137 |  Maryland
 103  Theryn Hallock            =  +4.33      200  |   +2.47  135 |   +1.86  152 |  +28.94  189 |  Michigan St.
 104  Zya Vann                  =  +4.31      121  |   +2.61  120 |   +1.71  203 |  +42.64   34 |  Texas
 105  Amari Whiting             =  +4.30      203  |   +1.94  233 |   +2.36   62 |  +25.16  263 |  Iowa
 106  Taliyah Henderson         =  +4.29      199  |   +1.66  324 |   +2.63   33 |  +28.98  188 |  Clemson
 107  Devin Coppinger           =  +4.29      189  |   +3.67   33 |   +0.62  865 |  +33.84  116 |  Washington
 108  Alana Obianozie           =  +4.28      171  |   +2.03  213 |   +2.25   70 |  +25.99  244 |  Louisiana Tech
 109  Camille Williams          =  +4.27      107  |   +3.16   69 |   +1.11  496 |  +51.08   11 |  TCU
 110  Chazadi Wright            =  +4.25      262  |   +2.77   98 |   +1.48  276 |  +21.22  357 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Olivia Jones              =  +4.21      298  |   +2.79   94 |   +1.42  297 |  +12.63  653 |  Harvard
 112  Jordyn Jackson            =  +4.21      149  |   +2.65  110 |   +1.57  245 |  +33.05  126 |  Maryland
 113  Marta Llompart            =  +4.20      206  |   +3.18   68 |   +1.03  540 |  +31.64  148 |  Houston
 114  Libby Fandel              =  +4.16      266  |   +2.58  122 |   +1.58  237 |  +12.20  668 |  Kansas
 115  Carys Baker               =  +4.15      199  |   +2.44  141 |   +1.71  199 |  +37.15   84 |  Louisville
 116  Solè Williams             =  +4.15      210  |   +3.26   53 |   +0.89  643 |  +26.66  229 |  Florida St.
 117  Malia Samuels             =  +4.13      249  |   +1.89  255 |   +2.23   77 |  +26.54  231 |  Indiana
 118  Tilda Trygger             =  +4.13      148  |   +2.82   93 |   +1.30  372 |  +37.79   77 |  Washington
 119  Bri McDaniel              =  +4.11      147  |   +2.03  212 |   +2.07  107 |  +28.64  193 |  Maryland
 120  Ashlyn Watkins            =  +4.10      164  |   +2.20  176 |   +1.90  138 |  +27.66  208 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Taylor Barbot             =  +4.10      239  |   +2.98   80 |   +1.12  488 |  +33.70  118 |  Pittsburgh
 122  Sara Okeke                =  +4.08      159  |   +3.19   67 |   +0.89  636 |  +34.22  109 |  Southern California
 123  Gal Raviv                 =  +4.03      267  |   +2.51  128 |   +1.52  263 |  +24.08  283 |  Miami (FL)
 124  Zakiya Stephenson         =  +4.03      234  |   +1.37  451 |   +2.66   31 |  +14.10  590 |  James Madison
 125  Naomi Jones               =  +4.00      195  |   +2.09  202 |   +1.92  132 |  +30.81  156 |  Alabama
 126  Samyha Suffren            =  +3.99      175  |   +2.68  107 |   +1.31  369 |  +29.54  179 |  Virginia Tech
 127  Meredith Mayes            =  +3.98      153  |   +2.43  145 |   +1.56  248 |  +24.84  268 |  Abilene Christian
 128  Desiree Wooten            =  +3.96      262  |   +2.37  159 |   +1.59  234 |  +17.13  475 |  NC State
 129  Tamar Singer              =  +3.96      285  |   +0.89  721 |   +3.07   16 |  +30.12  167 |  Butler
 130  Jessica Peterson          =  +3.96      231  |   +1.52  385 |   +2.44   54 |  +17.32  472 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Mia Woolfolk              =  +3.95      192  |   +2.40  153 |   +1.54  251 |  +33.60  122 |  Vanderbilt
 132  Jada Richard              =  +3.94      181  |   +1.21  529 |   +2.73   26 |  +26.10  242 |  Ole Miss
 133  Mackenly Randolph         =  +3.93      133  |   +3.54   40 |   +0.40 1077 |  +40.58   51 |  Louisville
 134  Chyra Evans               =  +3.93      209  |   +2.44  139 |   +1.48  275 |  +20.85  367 |  Utah
 135  Taylor Stremlow           =  +3.92      166  |   +2.61  116 |   +1.31  371 |  +26.66  228 |  Iowa
 136  Saniya Jackson            =  +3.92      238  |   +1.53  382 |   +2.40   57 |  +31.73  145 |  Butler
 137  Karlee White              =  +3.91      298  |   +2.93   84 |   +0.98  576 |  +11.68  692 |  Harvard
 138  Danyella Mporokoso        =  +3.90      205  |   +3.45   46 |   +0.44 1036 |  +23.25  309 |  Illinois St.
 139  Jessica Dimaro            =  +3.89      175  |   +1.65  328 |   +2.23   78 |  +28.53  197 |  Virginia Tech
 140  Reese Beaty               =  +3.88      246  |   +2.07  206 |   +1.81  163 |  +22.83  319 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Macie Arzner              =  +3.85      132  |   +1.97  227 |   +1.88  146 |  +41.22   40 |  Pittsburgh
 142  Natalie Potts             =  +3.83      142  |   +2.10  199 |   +1.74  186 |  +40.64   49 |  Nebraska
 143  Nene Ndiaye               =  +3.83      269  |   +2.45  136 |   +1.38  317 |  +27.17  219 |  Oklahoma St.
 144  Kymora Johnson            =  +3.80      252  |   +2.83   92 |   +0.97  585 |  +17.36  470 |  Virginia
 145  Ambrosia Cole             =  +3.77      262  |   +1.07  612 |   +2.70   27 |  +16.98  479 |  Texas Tech
 146  Amori Jarrett             =  +3.77      145  |   +2.11  193 |   +1.65  220 |  +22.35  327 |  Rhode Island
 147  Elif Istanbulluoglu       =  +3.77      144  |   +1.70  310 |   +2.06  108 |  +40.66   48 |  Louisville
 148  Chloe Briggs              =  +3.76      205  |   +2.29  166 |   +1.47  280 |  +19.16  415 |  California Baptist
 149  Blanca Quinonez           =  +3.76      192  |   +1.00  650 |   +2.76   25 |  +14.07  591 |  UConn
 150  Fadima Tall               =  +3.74      255  |   +2.56  123 |   +1.18  441 |  +11.71  688 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Bella Hines               =  +3.73      182  |   +1.97  225 |   +1.76  180 |  +39.85   59 |  TCU
 152  Melissa Guillet           =  +3.73      183  |   +2.69  106 |   +1.04  534 |  +24.47  277 |  Mississippi St.
 153  Maya Makalusky            =  +3.72      202  |   +2.49  132 |   +1.23  415 |  +29.31  182 |  Indiana
 154  Meredith Venner           =  +3.72      149  |   +2.48  134 |   +1.24  412 |  +40.44   54 |  Pittsburgh
 155  Ashlyn Koupal             =  +3.71      147  |   +2.92   86 |   +0.79  723 |  +37.74   78 |  Nebraska
 156  Milou van Vliet           =  +3.70      102  |   +2.44  142 |   +1.27  389 |  +25.40  257 |  Fairfield
 157  Avary Cain                =  +3.68      254  |   +3.26   55 |   +0.42 1050 |  +19.08  416 |  Oregon
 158  Ava Watson                =  +3.67      252  |   +1.91  249 |   +1.76  178 |  +21.89  344 |  Ohio St.
 159  Hannah Chicken            =  +3.66      199  |   +1.99  220 |   +1.67  214 |  +22.29  328 |  Illinois St.
 160  Kennadi Williams          =  +3.66      146  |   +1.59  360 |   +2.07  105 |  +39.09   67 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Taliah Scott              =  +3.65      232  |   +2.72  101 |   +0.92  612 |  +32.77  130 |  Baylor
 162  Julia Scott               =  +3.64      104  |   +2.62  115 |   +1.03  539 |  +38.06   74 |  Clemson
 163  Brooklyn Meyer            =  +3.63      214  |   +3.52   41 |   +0.12 1406 |   +8.55  838 |  South Dakota St.
 164  Vernell Atamah            =  +3.62      159  |   +2.07  205 |   +1.55  250 |  +36.92   87 |  Vanderbilt
 165  Kenzie Hare               =  +3.62      270  |   +2.16  187 |   +1.47  284 |  +24.76  271 |  Indiana
 166  Laila Hull                =  +3.62      133  |   +1.80  278 |   +1.82  162 |  +23.86  291 |  North Carolina
 167  Ryann Bennett             =  +3.62      135  |   +3.14   72 |   +0.48  997 |  +33.27  125 |  Southern California
 168  Brynn McGaughy            =  +3.61      163  |   +2.42  149 |   +1.19  438 |  +35.02  100 |  Washington
 169  Amarachi Kimpson          =  +3.61      253  |   +1.52  388 |   +2.09   97 |  +24.07  284 |  Miami (FL)
 170  Jade Tillman              =  +3.60      114  |   +1.80  280 |   +1.80  168 |  +33.92  115 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kathy-Emma Otto           =  +3.60      142  |   +1.70  311 |   +1.90  141 |  +29.99  169 |  Michigan St.
 172  Courtney Ogden            =  +3.59      130  |   +1.78  287 |   +1.81  165 |  +40.66   47 |  Michigan
 173  Khamil Pierre             =  +3.58      238  |   +2.16  184 |   +1.42  296 |  +17.03  477 |  NC State
 174  Mia Moore                 =  +3.58      256  |   +1.52  386 |   +2.06  109 |  +22.86  316 |  Clemson
 175  Taylor Feldman            =  +3.58      157  |   +2.06  207 |   +1.52  265 |  +25.69  252 |  High Point
 176  Shannon Dowell            =  +3.57      208  |   +1.98  222 |   +1.59  236 |  +23.88  290 |  California
 177  Kennedy Sanders           =  +3.56      196  |   +1.46  416 |   +2.10   94 |  +19.31  410 |  Colorado
 178  Ava Heiden                =  +3.55      209  |   +1.64  336 |   +1.92  134 |  +22.11  334 |  Iowa
 179  Alancia Ramsey            =  +3.55      195  |   +2.45  137 |   +1.10  499 |  +33.83  117 |  Pittsburgh
 180  Me'Arah O'Neal            =  +3.53      178  |   +1.07  615 |   +2.46   51 |  +39.45   65 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Tatum Greene              =  +3.53      197  |   +0.97  666 |   +2.56   39 |  +26.85  224 |  Florida St.
 182  Maddie Webber             =  +3.52       98  |   +2.43  144 |   +1.10  505 |  +45.05   22 |  Illinois
 183  Kambree Taylor            =  +3.52      182  |   +2.08  203 |   +1.44  287 |  +26.16  238 |  BYU
 184  Alex-Anne Bessette        =  +3.51      144  |   +3.30   52 |   +0.21 1294 |  +30.76  158 |  Iowa St.
 185  Audi Crooks               =  +3.50      244  |   +2.20  175 |   +1.30  378 |  +27.87  203 |  Oklahoma St.
 186  Tori Oehrlein             =  +3.50      149  |   +3.25   56 |   +0.25 1240 |  +28.16  200 |  Minnesota
 187  Sophia Vital              =  +3.49      234  |   +2.15  188 |   +1.35  336 |  +15.29  545 |  Rhode Island
 188  McKinna Brackens          =  +3.48      215  |   +2.08  204 |   +1.40  305 |  +25.58  255 |  Arizona St.
 189  Mia Pauldo                =  +3.48      354  |   +3.03   75 |   +0.45 1019 |  +20.58  373 |  Rutgers
 190  Jasmine Brown-Hagger      =  +3.48      107  |   +2.86   88 |   +0.62  864 |  +44.20   28 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Lourdes Da Silva Costa    =  +3.48      242  |   +1.76  293 |   +1.72  195 |  +12.58  654 |  George Mason
 192  Leah Macy                 =  +3.47      238  |   +1.84  266 |   +1.63  226 |  +29.31  183 |  Notre Dame
 193  Stailee Heard             =  +3.47      287  |   +2.78   95 |   +0.69  809 |  +24.77  270 |  Oklahoma St.
 194  Adriana Díaz              =  +3.47      151  |   +3.26   54 |   +0.21 1293 |  +27.32  215 |  Ohio St.
 195  Jordan Speiser            =  +3.47      219  |   +2.00  218 |   +1.47  281 |  +31.98  142 |  Oklahoma
 196  Erin Woodson              =  +3.44      213  |   +2.63  112 |   +0.81  702 |  +17.62  463 |  Abilene Christian
 197  Autumn Fleary             =  +3.44      154  |   +1.92  244 |   +1.51  266 |  +27.48  210 |  Duke
 198  Brihanna Crittendon       =  +3.44      110  |   +0.65  899 |   +2.79   23 |  +37.33   82 |  Texas
 199  Emily McDonald            =  +3.43      147  |   +2.43  143 |   +1.00  563 |  +37.53   79 |  Kentucky
 200  Brooke Quarles-Daniels    =  +3.42       68  |   +1.34  466 |   +2.09  102 |  +44.73   26 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Timea Gardiner            =  +3.42      167  |   +1.90  251 |   +1.52  264 |  +28.70  192 |  UCLA
 202  Ahnay Adams               =  +3.38      239  |   +2.05  208 |   +1.33  358 |  +23.27  308 |  Miami (FL)
 203  Mara Braun                =  +3.36      236  |   +2.41  150 |   +0.96  595 |  +22.17  330 |  Minnesota
 204  Leila Wells               =  +3.35      199  |   +1.44  423 |   +1.91  137 |  +25.82  248 |  Virginia Tech
 205  Logan Nissley             =  +3.33       93  |   +1.93  242 |   +1.41  303 |  +41.19   41 |  Nebraska
 206  Destiny Jackson           =  +3.33       65  |   +2.50  130 |   +0.83  685 |  +61.32    1 |  Illinois
 207  Anovia Sheals             =  +3.33      312  |   +2.63  113 |   +0.70  796 |   +9.53  795 |  George Mason
 208  Sara Sambolic             =  +3.33       70  |   +2.00  217 |   +1.32  362 |  +45.22   21 |  Michigan St.
 209  Laci Steele               =  +3.33      181  |   +0.74  836 |   +2.59   38 |  +22.84  317 |  Wisconsin
 210  Sienna Harvey             =  +3.32      236  |   +1.61  351 |   +1.71  200 |  +24.28  280 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Tjasa Turnsek             =  +3.32      204  |   +1.68  319 |   +1.64  224 |  +26.11  241 |  Iowa St.
 212  Jana Sallman              =  +3.31      135  |   +1.20  535 |   +2.12   90 |  +18.59  434 |  Grand Canyon
 213  Natalie Kussow            =  +3.31      226  |   +2.51  129 |   +0.80  711 |  +23.01  311 |  Minnesota
 214  Lola Lampley              =  +3.30      157  |   +1.65  330 |   +1.66  219 |  +44.77   25 |  LSU
 215  Kailey Woolston           =  +3.30      264  |   +1.81  277 |   +1.49  272 |  +21.11  362 |  BYU
 216  Doneelah Washington       =  +3.29      133  |   +1.15  564 |   +2.14   88 |  +30.34  164 |  Ole Miss
 217  Brinley Cannon            =  +3.29      250  |   +1.72  305 |   +1.56  247 |  +21.30  353 |  BYU
 218  Ace Austin                =  +3.28      323  |   +1.86  262 |   +1.42  301 |  +24.57  274 |  Alabama
 219  Alexia Weaver             =  +3.26      218  |   +1.92  245 |   +1.35  335 |  +18.12  452 |  Louisiana Tech
 220  Janeya Grant              =  +3.26      200  |   +1.18  552 |   +2.09  100 |  +19.05  418 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mecailin Marshall         =  +3.26      177  |   +1.46  417 |   +1.80  167 |  +19.36  408 |  Colorado
 222  Ky'She Lunan              =  +3.26      218  |   +1.15  565 |   +2.11   91 |  +19.47  403 |  NC State
 223  Lili Krasovec             =  +3.26      201  |   +1.02  639 |   +2.23   80 |  +31.71  147 |  Butler
 224  Mackenzie Nelson          =  +3.25      245  |   -0.05 1532 |   +3.31   11 |  +22.66  325 |  Clemson
 225  Rashunda Jones            =  +3.25      214  |   +1.49  400 |   +1.76  181 |  +24.98  264 |  Arizona St.
 226  Laia Conesa               =  +3.24      212  |   +2.70  103 |   +0.53  949 |  +18.52  437 |  Utah
 227  Grace McCallop            =  +3.22      178  |   +1.17  555 |   +2.05  111 |  +24.91  267 |  Arkansas
 228  Mya Babbitt               =  +3.21      178  |   +1.99  221 |   +1.23  418 |  +27.22  217 |  Iowa St.
 229  Claire O'Connor           =  +3.21      136  |   +1.89  256 |   +1.33  359 |  +23.57  298 |  Colorado
 230  Reese Ross                =  +3.21      218  |   +1.24  509 |   +1.97  124 |  +32.91  129 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Madison Francis           =  +3.20      228  |   +2.40  154 |   +0.80  713 |  +21.73  347 |  Mississippi St.
 232  Jordan Lee                =  +3.19      217  |   +1.47  410 |   +1.72  193 |  +20.12  387 |  South Carolina
 233  Kennedy Fauntleroy        =  +3.18      189  |   +2.58  121 |   +0.60  880 |  +23.56  300 |  Tennessee
 234  Sofia Ceppellotti         =  +3.18      218  |   +1.64  335 |   +1.54  252 |  +23.48  302 |  Texas St.
 235  Keziah Lofton             =  +3.17       99  |   +1.08  606 |   +2.09  101 |  +46.75   16 |  Oklahoma
 236  Kayla Nelms               =  +3.16      127  |   +3.21   62 |   -0.05 1601 |  +39.63   62 |  Baylor
 237  Aubrey Shaw               =  +3.16      148  |   +0.93  697 |   +2.24   76 |  +17.47  469 |  Harvard
 238  Fliss Henderson           =  +3.16      220  |   +1.73  303 |   +1.43  292 |   +5.86 1011 |  Columbia
 239  Filipa Barros             =  +3.16      251  |   +2.05  209 |   +1.11  495 |  +16.28  510 |  Utah
 240  Ayanna-Sarai Darrington   =  +3.15      127  |   +1.97  226 |   +1.18  443 |  +32.42  134 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Trista Fayta              =  +3.15      233  |   +2.19  178 |   +0.96  596 |  +19.75  397 |  Illinois St.
 242  Kiyomi McMiller           =  +3.15      282  |   +2.19  181 |   +0.96  592 |  +12.70  650 |  Florida
 243  Gracie Merkle             =  +3.13      133  |   +1.66  325 |   +1.47  277 |  +28.88  190 |  Minnesota
 244  Lauren Olsen              =  +3.12      195  |   +2.33  162 |   +0.78  729 |  +17.81  456 |  California Baptist
 245  Sydney Benally            =  +3.11      251  |   +1.61  352 |   +1.50  270 |  +22.13  333 |  BYU
 246  Mary Moses Amaniyo        =  +3.10      187  |   +1.30  490 |   +1.80  166 |  +18.83  423 |  UTEP
 247  Rachel Thatcher           =  +3.09      228  |   +2.10  198 |   +0.99  568 |  +15.12  550 |  Penn
 248  Macie Phifer              =  +3.08      175  |   +1.00  648 |   +2.08  103 |  +21.24  355 |  Mississippi St.
 249  Maysen Hill               =  +3.08      194  |   +1.94  232 |   +1.14  474 |  +34.55  105 |  Pittsburgh
 250  Madison Greene            =  +3.08      162  |   +1.93  240 |   +1.15  462 |  +30.88  154 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Bella Flemings            =  +3.08      140  |   +1.94  235 |   +1.14  470 |  +27.30  216 |  Duke
 252  Trinity Jones             =  +3.08      147  |   +1.78  288 |   +1.30  377 |  +28.32  199 |  Maryland
 253  Zahirah Walton            =  +3.06      211  |   +1.73  299 |   +1.33  354 |  +11.05  726 |  West Virginia
 254  Aniah Alexis              =  +3.06      251  |   +1.06  618 |   +2.00  117 |  +19.84  393 |  Rice
 255  Aiyana Mitchell           =  +3.06      139  |   +1.55  374 |   +1.51  268 |  +34.05  111 |  Vanderbilt
 256  Kate Sears                =  +3.05      145  |   +1.48  405 |   +1.57  242 |  +29.21  186 |  Virginia Tech
 257  Sa'Myah Smith             =  +3.04      195  |   +1.98  223 |   +1.06  521 |  +31.71  146 |  Oklahoma
 258  Edina Strausz             =  +3.03      193  |   +1.77  291 |   +1.26  393 |  +25.20  262 |  Tulane
 259  Nya Smith                 =  +3.01      299  |   +1.69  313 |   +1.32  364 |  +17.48  468 |  Georgia
 260  Leah Harmon               =  +3.00      159  |   +2.28  167 |   +0.72  782 |  +25.59  254 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Rusne Augustinaite        =  +3.00      185  |   +1.07  613 |   +1.93  129 |  +25.26  261 |  Clemson
 262  Mailien Rolf              =  +2.99      203  |   +1.73  300 |   +1.26  392 |  +18.61  433 |  SMU
 263  Khady Leye                =  +2.99      181  |   +2.64  111 |   +0.35 1127 |  +17.67  460 |  NC State
 264  Isimenme Ozzy-Momodu      =  +2.97      141  |   +1.97  228 |   +1.01  558 |  +34.90  101 |  Oklahoma
 265  Anete Adler               =  +2.97      106  |   +1.94  231 |   +1.03  541 |  +27.20  218 |  Colorado
 266  Jess-Mine Zodia           =  +2.95      146  |   +1.23  520 |   +1.73  190 |  +27.06  220 |  Miami (FL)
 267  Ehis Etute                =  +2.95      289  |   +3.22   61 |   -0.27 1850 |  +15.31  544 |  Oregon
 268  Olivia Vukosa             =  +2.95      133  |   +0.47 1036 |   +2.48   47 |  +16.33  505 |  UConn
 269  Cali Smallwood            =  +2.95      115  |   +1.81  272 |   +1.13  480 |  +29.90  172 |  Mississippi St.
 270  Claire Johnson            =  +2.93      206  |   +1.71  309 |   +1.22  422 |  +13.02  634 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Milan Brown               =  +2.93      290  |   +0.46 1050 |   +2.47   49 |  +16.42  501 |  Georgia
 272  Mary Carter               =  +2.91      224  |   +1.81  275 |   +1.10  502 |  +20.42  380 |  Wake Forest
 273  Leah Nordin               =  +2.90       68  |   +0.75  826 |   +2.15   86 |  +39.48   64 |  Wisconsin
 274  Bree Robinson             =  +2.90      273  |   +0.81  769 |   +2.09   99 |   +9.53  794 |  James Madison
 275  Elodie Lutbert            =  +2.89      159  |   +2.19  179 |   +0.70  795 |  +32.11  141 |  Houston
 276  Aurora Sørbye             =  +2.89      225  |   +2.21  173 |   +0.68  819 |  +20.56  374 |  Wake Forest
 277  Addison Bjorn             =  +2.89      113  |   +2.39  155 |   +0.49  985 |  +36.44   89 |  Texas
 278  Kennedie Shuler           =  +2.89      231  |   +2.11  192 |   +0.77  741 |   +7.48  909 |  Oregon St.
 279  Lucia Yenes               =  +2.89      124  |   +1.91  250 |   +0.98  580 |  +19.18  414 |  San Francisco
 280  Divine Tumba              =  +2.87      128  |   +1.44  425 |   +1.43  293 |  +16.71  489 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Emilee Fox                =  +2.86      211  |   +3.23   58 |   -0.38 1962 |   +7.21  919 |  South Dakota St.
 282  Katie Fiso                =  +2.85      341  |   +3.76   26 |   -0.91 2468 |  +13.30  618 |  Oregon
 283  Hailey Adams              =  +2.85      263  |   +0.21 1285 |   +2.64   32 |  +18.54  436 |  Rice
 284  Shaila Nde                =  +2.85      244  |   +1.50  394 |   +1.34  337 |  +14.18  585 |  Kansas St.
 285  Aaliyah Roberson          =  +2.84      219  |   +2.50  131 |   +0.34 1130 |  +27.77  205 |  Alabama
 286  Shania James              =  +2.84      218  |   +1.45  419 |   +1.39  313 |  +17.55  464 |  SMU
 287  Jade Weathersby           =  +2.83      204  |   +1.85  264 |   +0.98  579 |  +13.41  611 |  Florida
 288  Gia Cooke                 =  +2.83      235  |   +2.12  191 |   +0.71  792 |   +9.72  787 |  West Virginia
 289  Zania Socka-Nguemen       =  +2.82      196  |   +1.56  367 |   +1.26  395 |  +25.35  260 |  Indiana
 290  Maddi Stewart             =  +2.82      108  |   +0.92  702 |   +1.90  140 |  +40.60   50 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Averie Lower              =  +2.82      138  |   +1.77  290 |   +1.05  526 |  +29.71  174 |  Arizona St.
 292  Nikki Kerstein            =  +2.81      143  |   +1.12  585 |   +1.69  206 |  +24.62  273 |  Wisconsin
 293  Addison Baxter            =  +2.81      221  |   +0.97  670 |   +1.84  156 |  +16.97  480 |  Miami (OH)
 294  Talaysia Cooper           =  +2.81      167  |   +0.27 1233 |   +2.54   40 |  +21.78  346 |  Ole Miss
 295  Anna Minaeva              =  +2.80      166  |   +1.93  239 |   +0.87  653 |  +43.00   33 |  LSU
 296  Rainey Welson             =  +2.79      135  |   +1.36  457 |   +1.43  294 |  +30.98  152 |  Maryland
 297  Judit Valero              =  +2.77      243  |   +0.78  800 |   +1.99  122 |  +29.26  184 |  Butler
 298  Grace Ezebilo             =  +2.76      238  |   +1.61  350 |   +1.15  469 |  +15.35  541 |  SMU
 299  Jayda Brown               =  +2.76      155  |   +0.16 1348 |   +2.60   36 |  +29.66  177 |  Tulane
 300  Gianna Corbitt            =  +2.75      176  |   +1.64  332 |   +1.10  501 |  +25.38  258 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Lilly Williams            =  +2.74       76  |   +1.37  450 |   +1.37  323 |  +40.40   55 |  Michigan St.
 302  Diawna Carter-Hartley     =  +2.74      151  |   +2.09  201 |   +0.65  842 |  +14.80  561 |  Xavier
 303  Kaelyn Hamilton           =  +2.73      156  |   +1.72  304 |   +1.01  557 |  +30.76  157 |  Houston
 304  Ines Goryanova            =  +2.73      133  |   +1.58  364 |   +1.15  467 |  +38.56   69 |  Baylor
 305  Albina Syla               =  +2.73      145  |   +1.47  414 |   +1.26  394 |  +26.81  226 |  California
 306  Katie Collins             =  +2.72      208  |   +2.13  190 |   +0.59  896 |  +14.79  562 |  Penn
 307  Ny'Ceara Pryor            =  +2.71      238  |   +1.35  460 |   +1.36  329 |  +15.56  535 |  St. John's (NY)
 308  Candy Edokpaigbe          =  +2.71      196  |   +1.18  549 |   +1.53  260 |  +13.91  598 |  San Francisco
 309  Ashley Sofilkanich        =  +2.71      110  |   +1.52  384 |   +1.19  439 |  +40.34   56 |  Michigan
 310  Fatou Diakite             =  +2.71      206  |   +1.90  253 |   +0.81  700 |  +11.20  716 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Addy Brown                =  +2.71      162  |   +1.47  411 |   +1.24  411 |  +23.99  286 |  UCLA
 312  Carleigh Wenzel           =  +2.70      196  |   +1.13  578 |   +1.56  246 |  +23.69  294 |  Virginia Tech
 313  Torin Rogers              =  +2.69      130  |   +0.34 1164 |   +2.36   63 |  +15.19  548 |  App State
 314  Saniyah Craig             =  +2.68      197  |   +1.93  241 |   +0.76  750 |  +13.21  624 |  Temple
 315  Nevaeh Thomas             =  +2.67      223  |   +1.47  413 |   +1.20  430 |  +18.68  431 |  Illinois St.
 316  Carmen Richardson         =  +2.67      120  |   -0.61 2095 |   +3.28   12 |  +19.40  407 |  ETSU
 317  Kennedy Klick             =  +2.67      121  |   +1.52  383 |   +1.14  473 |  +27.00  221 |  Minnesota
 318  Nevaeh Foster             =  +2.66      247  |   +1.80  279 |   +0.86  665 |  +12.25  666 |  UIC
 319  Madalena Amaro            =  +2.66      190  |   +1.17  553 |   +1.48  273 |  +15.31  543 |  Monmouth
 320  Meeyah Green              =  +2.66      110  |   +1.66  326 |   +1.00  561 |  +30.54  161 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Saniya Burks              =  +2.66      213  |   +1.47  409 |   +1.18  440 |  +21.93  341 |  Texas St.
 322  Emily Fisher              =  +2.66      110  |   +1.07  611 |   +1.58  238 |  +36.97   85 |  Nebraska
 323  Breona Hurd               =  +2.65      194  |   +1.44  422 |   +1.20  432 |  +16.83  484 |  Virginia
 324  Callin Hake               =  +2.64      222  |   +0.66  895 |   +1.99  121 |  +23.00  312 |  Oklahoma St.
 325  Rhema Collins             =  +2.64      140  |   +1.64  340 |   +1.01  556 |  +17.00  478 |  Texas Tech
 326  Tori Schlagel             =  +2.63      205  |   +1.01  645 |   +1.62  227 |  +11.39  706 |  South Dakota
 327  Gina Garcia               =  +2.62      250  |   +1.54  381 |   +1.09  508 |  +14.06  593 |  Kansas St.
 328  Lena Girardi              =  +2.62      234  |   +1.88  258 |   +0.74  766 |  +16.30  506 |  Utah
 329  Skye Belker               =  +2.62      289  |   +1.21  527 |   +1.41  304 |   +7.81  888 |  Princeton
 330  GiGi Gamble               =  +2.61      216  |   +1.72  306 |   +0.90  634 |  +12.64  652 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Zennia Thomas             =  +2.61      196  |   +2.38  156 |   +0.23 1266 |  +23.33  307 |  Rutgers
 332  Dakota Howard             =  +2.59      192  |   +0.75  827 |   +1.84  155 |  +19.95  389 |  Georgia
 333  Johnea Donahue            =  +2.59      248  |   +2.16  186 |   +0.43 1042 |   +8.24  859 |  Georgetown
 334  Daniela López             =  +2.58      176  |   +1.04  631 |   +1.54  255 |  +14.47  574 |  ETSU
 335  Cassie Gallagher          =  +2.57      180  |   +1.91  247 |   +0.66  831 |   +4.54 1098 |  Marshall
 336  Skylar Jones              =  +2.57      125  |   +1.67  320 |   +0.90  631 |  +33.03  127 |  Baylor
 337  Nyla Brooks               =  +2.57      228  |   +2.42  148 |   +0.15 1366 |  +12.15  671 |  North Carolina
 338  Ellie Muller              =  +2.56      154  |   +2.04  211 |   +0.52  960 |  +21.29  354 |  Missouri
 339  Halle Vice                =  +2.55       97  |   +1.19  543 |   +1.36  327 |  +26.03  243 |  Marquette
 340  Jailyn Banks              =  +2.55      208  |   +0.45 1058 |   +2.11   93 |  +16.79  486 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Mataya Gayle              =  +2.55      203  |   +2.27  168 |   +0.28 1216 |  +14.45  575 |  Penn
 342  Nuria Jurjo               =  +2.54      181  |   +1.17  557 |   +1.37  322 |  +19.74  399 |  Miami (OH)
 343  Koko Akridge              =  +2.54      166  |   +0.84  751 |   +1.70  205 |  +18.34  444 |  Sacramento St.
 344  Ja'Mia Harris             =  +2.53      220  |   +0.22 1275 |   +2.31   66 |  +13.84  601 |  Auburn
 345  Kennedy Cambridge         =  +2.52      245  |   +0.33 1172 |   +2.19   83 |  +18.21  451 |  Ohio St.
 346  Esmeralda Enriquez        =  +2.51      188  |   +1.60  354 |   +0.91  623 |  +27.41  213 |  Houston
 347  Brooke Moore              =  +2.51      134  |   +1.03  634 |   +1.47  278 |  +22.82  321 |  St. John's (NY)
 348  Maya Hernandez            =  +2.50      186  |   +1.73  301 |   +0.78  739 |  +18.25  448 |  LMU (CA)
 349  Ruby Whitehorn            =  +2.50      193  |   +1.31  484 |   +1.20  436 |  +23.93  288 |  Arizona St.
 350  Adeang Ring               =  +2.50      131  |   +1.32  475 |   +1.17  448 |  +19.75  396 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Aryss Macktoon            =  +2.49      142  |   +1.24  513 |   +1.25  401 |  +23.36  306 |  Mississippi St.
 352  Kylie Torrence            =  +2.48      198  |   +0.39 1110 |   +2.09   96 |  +27.33  214 |  Alabama
 353  LaNae' Corbett            =  +2.48      150  |   +0.09 1421 |   +2.39   59 |  +12.49  659 |  Elon
 354  Blessing Adebanjo         =  +2.47      138  |   +0.40 1098 |   +2.07  106 |  +23.59  295 |  Georgia
 355  Meghan Andersen           =  +2.47      245  |   +1.20  536 |   +1.27  387 |   +6.90  941 |  Fairfield
 356  Anaya Hardy               =  +2.46      203  |   +1.13  582 |   +1.34  345 |  +27.42  212 |  Notre Dame
 357  Jacey Boesel              =  +2.46      101  |   +1.13  577 |   +1.33  360 |  +13.36  616 |  Idaho
 358  Heidi Williams            =  +2.45      204  |   +1.32  476 |   +1.14  479 |  +12.73  647 |  UMBC
 359  Evalyse Cole              =  +2.44      203  |   +0.61  928 |   +1.82  160 |   +5.44 1040 |  Toledo
 360  Jana El Alfy              =  +2.43       93  |   +1.08  607 |   +1.36  333 |  +20.39  381 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Olivia Hutcherson         =  +2.42      226  |   +1.16  562 |   +1.26  399 |   +7.87  883 |  Princeton
 362  Kyndal Walker             =  +2.41       80  |   +0.31 1181 |   +2.10   95 |   +6.93  937 |  Georgia Tech
 363  Jordan Marshall           =  +2.41      187  |   +0.77  806 |   +1.64  223 |  +18.35  442 |  Louisiana Tech
 364  Leia Edwards              =  +2.41      179  |   +1.83  267 |   +0.58  910 |   +6.37  970 |  Lehigh
 365  Alisha Peavy              =  +2.40      199  |   +1.13  576 |   +1.27  388 |  +18.72  428 |  Tulsa
 366  Morgan Stewart            =  +2.40      210  |   +2.21  174 |   +0.19 1322 |  +20.92  365 |  Florida St.
 367  Olivia Tucker             =  +2.40       92  |   +1.41  438 |   +0.99  571 |  +27.77  206 |  St. John's (NY)
 368  Alicia Tournebize         =  +2.40       71  |   +0.67  880 |   +1.73  191 |  +35.54   94 |  South Carolina
 369  Savannah Henderson        =  +2.39      190  |   +1.81  273 |   +0.58  913 |  +23.36  305 |  Florida St.
 370  Maddyn Greenway           =  +2.38      133  |   +1.20  532 |   +1.18  444 |  +37.89   75 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Shay Bollin               =  +2.38      148  |   +1.19  548 |   +1.20  435 |  +20.48  377 |  Wisconsin
 372  Amber Tretter             =  +2.38      171  |   +0.62  925 |   +1.76  177 |  +20.14  386 |  Miami (OH)
 373  Ari Long                  =  +2.37      309  |   +1.55  372 |   +0.82  690 |  +13.20  627 |  Oregon
 374  Mary-Anna Asare           =  +2.37      253  |   +1.65  331 |   +0.73  777 |  +14.13  588 |  Virginia
 375  Amayah Garcia             =  +2.37      145  |   +1.85  265 |   +0.52  956 |  +26.99  222 |  Washington
 376  Josephine Fontana         =  +2.37      190  |   +1.63  343 |   +0.74  767 |  +14.75  563 |  Richmond
 377  Taylor Barnes             =  +2.37      239  |   +1.20  534 |   +1.17  450 |  +20.34  382 |  California
 378  Lulu Twidale              =  +2.36      228  |   +1.49  401 |   +0.87  655 |  +19.92  390 |  California
 379  Kennedy Austin            =  +2.36      183  |   +1.56  370 |   +0.80  710 |  +13.79  602 |  UMBC
 380  Julianna LaMendola        =  +2.36      211  |   +1.38  447 |   +0.98  583 |  +16.64  492 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Amy Terrian               =  +2.35      152  |   +0.62  920 |   +1.73  187 |  +23.57  299 |  Michigan St.
 382  Aaliyah Moore             =  +2.34      135  |   +1.37  454 |   +0.97  584 |  +24.33  278 |  Tennessee
 383  Jadyn Donovan             =  +2.34       85  |   +0.87  731 |   +1.47  283 |  +29.25  185 |  Duke
 384  Kejia Ran                 =  +2.33      126  |   +0.91  705 |   +1.42  298 |  +16.92  481 |  Xavier
 385  Kate Clarke               =  +2.33      248  |   +1.22  523 |   +1.12  490 |  +16.44  499 |  DePaul
 386  Qadence Samuels           =  +2.33      235  |   +0.87  735 |   +1.46  285 |  +12.89  641 |  NC State
 387  Tabitha Betson            =  +2.30      139  |   +1.24  512 |   +1.06  522 |  +28.82  191 |  Michigan St.
 388  Jamisyn Stinson           =  +2.30      163  |   +1.81  274 |   +0.48  996 |   +8.07  870 |  North Florida
 389  Clare Valentine           =  +2.29      194  |   +0.48 1033 |   +1.81  164 |   +8.06  872 |  Idaho St.
 390  Emily McElmurry           =  +2.28      119  |   +1.33  471 |   +0.95  600 |   +8.73  831 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Ayanna Franks             =  +2.28      203  |   +1.12  587 |   +1.17  452 |   +5.50 1036 |  Massachusetts
 392  Lainie Douglas            =  +2.28      186  |   +1.24  515 |   +1.05  528 |  +12.92  638 |  Missouri St.
 393  Janessa Kelley            =  +2.28      108  |   +0.70  854 |   +1.58  239 |   +8.61  836 |  Alabama A&M
 394  Laniah Wills              =  +2.28      144  |   +2.34  161 |   -0.06 1618 |  +28.06  201 |  Butler
 395  Daniah Trammell           =  +2.27      148  |   +1.11  593 |   +1.16  457 |  +20.68  371 |  Arkansas
 396  Lani Smallwood            =  +2.27       92  |   +0.80  776 |   +1.47  279 |  +29.69  176 |  Mississippi St.
 397  Landon Forbes             =  +2.27      144  |   +1.43  428 |   +0.84  678 |  +16.08  517 |  Missouri St.
 398  Payton Hull               =  +2.27      209  |   +1.29  493 |   +0.98  577 |  +14.90  555 |  Abilene Christian
 399  Taryn Sides               =  +2.27      268  |   +0.35 1144 |   +1.92  130 |  +12.64  651 |  Kansas St.
 400  Alisa Williams            =  +2.27      140  |   +1.11  595 |   +1.16  458 |  +25.68  253 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Taya Ellis                =  +2.27      169  |   +0.58  947 |   +1.69  207 |  +26.88  223 |  Butler
 402  Evelina Otto              =  +2.26      129  |   +1.75  296 |   +0.51  967 |  +18.95  420 |  Utah
 403  Kyiah Prestridge          =  +2.26      181  |   +1.59  358 |   +0.68  822 |  +18.68  430 |  Arkansas
 404  Anisa Akinola             =  +2.26      130  |   -0.24 1702 |   +2.50   46 |   +8.33  849 |  Queens (NC)
 405  Journey Houston           =  +2.25      152  |   +0.91  713 |   +1.34  338 |  +19.96  388 |  Iowa
 406  Abigail Wright            =  +2.25      271  |   +1.19  545 |   +1.06  520 |   +9.04  817 |  Harvard
 407  Jocelyn Faison            =  +2.24      128  |   +0.47 1041 |   +1.77  174 |  +21.71  348 |  Iowa
 408  Ksenija Scepanovic        =  +2.24      199  |   +0.86  740 |   +1.38  318 |  +10.33  763 |  Seton Hall
 409  Delaney Gibb              =  +2.23      267  |   +1.79  284 |   +0.45 1024 |  +19.64  401 |  BYU
 410  Fatmata Janneh            =  +2.23      155  |   +1.88  259 |   +0.35 1122 |  +22.67  323 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Ruby Perkins              =  +2.22      227  |   +0.64  901 |   +1.58  241 |  +19.31  411 |  California
 412  Pania Davis               =  +2.22       89  |   +1.59  357 |   +0.63  853 |  +32.46  132 |  Southern California
 413  Emma Broliron             =  +2.21       90  |   +0.61  930 |   +1.60  231 |  +28.59  194 |  Michigan St.
 414  Elsa Lemmilä              =  +2.21      197  |   +0.22 1280 |   +1.99  120 |  +19.32  409 |  Ohio St.
 415  Vittoria Blasigh          =  +2.20      353  |   +1.54  380 |   +0.66  834 |   +9.82  779 |  UCF
 416  Olivia Jones              =  +2.20      216  |   +1.93  238 |   +0.27 1222 |  +26.46  232 |  Vanderbilt
 417  Aniya Trent               =  +2.19      173  |   +0.99  657 |   +1.21  428 |  +23.46  303 |  Virginia Tech
 418  Jaylah Lampley            =  +2.19      278  |   +1.49  399 |   +0.70  801 |  +20.15  385 |  Rutgers
 419  Natasa Tausova            =  +2.19       93  |   +1.35  458 |   +0.83  683 |  +20.76  370 |  San Francisco
 420  Peyton Gerdes             =  +2.19      215  |   +0.43 1069 |   +1.75  182 |  +14.42  577 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Phoenix Stotijn           =  +2.19      208  |   +0.98  661 |   +1.21  429 |  +14.25  584 |  Auburn
 422  Amiya Joyner              =  +2.18      149  |   +1.90  254 |   +0.29 1190 |  +32.27  138 |  Louisville
 423  Sitaya Fagan              =  +2.18      101  |   +1.47  412 |   +0.72  786 |  +33.35  124 |  Southern California
 424  Kinley Lewis              =  +2.18      113  |   +0.26 1241 |   +1.92  131 |  +14.38  579 |  James Madison
 425  Hope Hassmann             =  +2.18      142  |   +1.67  321 |   +0.51  970 |   +8.15  865 |  Idaho
 426  Juliann Woodard           =  +2.18      257  |   +0.50 1006 |   +1.67  213 |  +13.02  633 |  High Point
 427  Natalia Chavez            =  +2.17      116  |   +1.60  353 |   +0.57  919 |  +18.22  450 |  Abilene Christian
 428  Zoe Borter                =  +2.17      190  |   +0.31 1186 |   +1.86  153 |  +10.35  761 |  UC Santa Barbara
 429  Fiona Hastick             =  +2.17      181  |   +0.85  746 |   +1.32  366 |   +8.45  840 |  Army West Point
 430  Jordin Blackmon           =  +2.17      174  |   +0.67  881 |   +1.50  271 |  +21.91  343 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jill Jekot                =  +2.17      146  |   +1.42  436 |   +0.75  757 |   +5.74 1017 |  Saint Joseph's
 432  Mafalda Monteiro          =  +2.16      153  |   +0.45 1055 |   +1.71  197 |  +13.27  620 |  Bowling Green
 433  Ja'Kyah Smith             =  +2.16      200  |   +0.92  704 |   +1.24  407 |  +23.58  296 |  Tulane
 434  Lizzy Spaight             =  +2.16       97  |   +0.84  750 |   +1.32  367 |  +29.97  170 |  Texas
 435  Laura Vilcinskas          =  +2.16      111  |   +1.49  402 |   +0.67  828 |  +38.29   73 |  TCU
 436  Tootie Lockett            =  +2.16      183  |   +0.91  709 |   +1.25  403 |  +18.70  429 |  Mississippi St.
 437  Kelsey Joens              =  +2.15      191  |   +1.02  642 |   +1.13  481 |   +3.16 1185 |  Villanova
 438  Brooke Coffey             =  +2.15       90  |   +0.29 1205 |   +1.86  151 |  +40.54   52 |  Alabama
 439  Lola Donez                =  +2.15      138  |   +1.08  608 |   +1.08  518 |  +13.91  599 |  Fresno St.
 440  Emilee Skinner            =  +2.14      140  |   +0.87  729 |   +1.26  390 |  +21.93  340 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Leah Philpotts            =  +2.14      116  |   -0.18 1649 |   +2.32   65 |  +19.77  395 |  Stony Brook
 442  Logyn Greer               =  +2.12      193  |   +0.73  841 |   +1.40  308 |  +15.32  542 |  Colorado
 443  Ariyana Cradle            =  +2.12      145  |   +1.31  483 |   +0.81  698 |  +29.47  180 |  Louisville
 444  Brooklynn Haywood         =  +2.11      218  |   +2.16  185 |   -0.05 1598 |  +13.20  626 |  Oregon
 445  Lydia Chatira             =  +2.11      298  |   +1.72  307 |   +0.40 1076 |   +8.86  827 |  Harvard
 446  Zoey Ward                 =  +2.11      247  |   +2.44  138 |   -0.34 1915 |  +14.90  556 |  DePaul
 447  Emma Troxell              =  +2.10      140  |   +1.20  531 |   +0.90  632 |  +17.16  474 |  Abilene Christian
 448  Ahrray Young              =  +2.10      139  |   +0.76  814 |   +1.34  342 |  +11.05  725 |  UC Irvine
 449  Kendall Bennett           =  +2.10      258  |   +1.33  470 |   +0.76  746 |   +3.55 1162 |  Binghamton
 450  Moriah Murray             =  +2.09      229  |   +1.25  507 |   +0.85  676 |  +11.57  698 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Natalya Hodge             =  +2.09      179  |   +0.51 1000 |   +1.58  240 |  +18.02  453 |  Missouri
 452  Arisa Ihara               =  +2.09      215  |   +1.85  263 |   +0.24 1256 |  +12.29  665 |  Richmond
 453  Brilee Price              =  +2.09       70  |   +0.48 1034 |   +1.61  229 |  +25.79  249 |  Austin Peay
 454  Libby Hutton              =  +2.08      169  |   +1.93  243 |   +0.15 1359 |  +12.80  646 |  Boise St.
 455  Aubrey Beckham            =  +2.08      216  |   +0.35 1146 |   +1.73  188 |  +18.51  438 |  Georgia
 456  Brittany Harshaw          =  +2.08      222  |   +0.74  831 |   +1.33  352 |  +11.77  686 |  Kansas
 457  Jami Hill                 =  +2.08      127  |   +2.10  196 |   -0.03 1580 |  +33.67  119 |  Pittsburgh
 458  Sophie Glancey            =  +2.07      214  |   +2.56  124 |   -0.49 2091 |   +9.16  809 |  Santa Clara
 459  Rebecca Donnelly          =  +2.07      194  |   +1.62  347 |   +0.45 1023 |   +7.02  930 |  UC Davis
 460  Bri Robinson              =  +2.06      139  |   +1.45  421 |   +0.62  869 |  +16.10  516 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Amaya Stewart             =  +2.06      167  |   +1.87  260 |   +0.18 1323 |  +13.59  607 |  Rhode Island
 462  Camryn Tade               =  +2.06      200  |   +1.19  540 |   +0.86  661 |   +7.81  889 |  Army West Point
 463  Mary Ashley Stevenson     =  +2.05      205  |   +0.72  845 |   +1.33  351 |   +2.90 1203 |  Columbia
 464  Johanna Potter            =  +2.05      115  |   +0.29 1213 |   +1.76  179 |  +17.82  455 |  Stony Brook
 465  Rhyan Mogel               =  +2.05      143  |   +0.93  696 |   +1.12  489 |  +11.31  709 |  Portland
 466  Yu Han Lin                =  +2.04      186  |   +1.32  478 |   +0.73  778 |   +7.59  903 |  Marquette
 467  Emmie Streams-Stevens     =  +2.04      134  |   +1.67  322 |   +0.37 1096 |   +5.05 1064 |  Maine
 468  Cyanne Coe                =  +2.04      187  |   +0.78  799 |   +1.26  398 |   +8.23  860 |  Fairfield
 469  Jasmyn Cooper-Derba       =  +2.03      246  |   +2.03  214 |   +0.00 1531 |   +6.99  933 |  Northwestern
 470  Reniya Kelly              =  +2.03      185  |   +1.51  392 |   +0.52  955 |   +9.98  774 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Ally Sweeney              =  +2.03      280  |   +2.42  146 |   -0.40 1981 |  +10.13  769 |  Richmond
 472  Ayanna Patterson          =  +2.02       71  |   +1.41  440 |   +0.61  872 |  +43.25   31 |  Kentucky
 473  Gracie Grzesk             =  +2.02      136  |   +2.37  158 |   -0.35 1932 |   +9.40  798 |  Green Bay
 474  Hilke Feldrappe           =  +2.02      214  |   +0.30 1202 |   +1.72  196 |   +1.88 1263 |  Columbia
 475  Shayla Smith              =  +2.01      206  |   +1.11  596 |   +0.91  628 |  +10.86  737 |  Temple
 476  Savannah Catalon          =  +2.01      248  |   +0.44 1059 |   +1.57  244 |   +5.66 1023 |  Seton Hall
 477  Blanca Thomas             =  +2.01      126  |   +1.23  519 |   +0.78  732 |  +17.06  476 |  North Carolina
 478  Kassie Ingram             =  +2.00      154  |   +0.85  747 |   +1.15  463 |   +5.54 1033 |  Marshall
 479  Maren Westin              =  +2.00      117  |   +1.14  573 |   +0.86  664 |  +12.50  658 |  Green Bay
 480  Mariam Traore             =  +2.00       97  |   +1.69  314 |   +0.31 1164 |  +26.72  227 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Lay Fantroy               =  +2.00      185  |   +0.90  717 |   +1.10  504 |  +20.56  375 |  Texas St.
 482  Tanja Valancic            =  +1.98      177  |   +0.82  763 |   +1.17  451 |   +0.04 1422 |  Washington St.
 483  Louann Battiston          =  +1.98      269  |   +0.12 1397 |   +1.87  150 |  +16.29  508 |  Rice
 484  Naomy Zonzon-Huyghe       =  +1.98      163  |   +0.21 1289 |   +1.77  172 |  +10.57  753 |  UC Santa Barbara
 485  Grace Mbugua              =  +1.98       97  |   +0.88  727 |   +1.10  500 |  +34.74  102 |  Louisville
 486  Paris Gilmore             =  +1.98       66  |   +0.87  734 |   +1.11  493 |  +16.43  500 |  Marshall
 487  Sophie Swanson            =  +1.97      224  |   +2.10  195 |   -0.13 1699 |   +3.92 1133 |  Dayton
 488  Raegan McCowan            =  +1.97      213  |   +1.90  252 |   +0.07 1456 |  +24.55  276 |  Houston
 489  Ashley Knox               =  +1.97       83  |   +1.62  348 |   +0.35 1119 |  +23.16  310 |  Auburn
 490  Skylar Forbes             =  +1.96      220  |   +1.95  230 |   +0.02 1517 |   +8.57  837 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Macie Mays                =  +1.96      202  |   +0.82  761 |   +1.14  475 |  +11.04  727 |  Missouri St.
 492  Riley Makalusky           =  +1.96      104  |   +1.66  323 |   +0.29 1185 |  +24.95  265 |  Tennessee
 493  Tutu Clayton              =  +1.96      263  |   +1.00  651 |   +0.96  593 |  +10.44  757 |  UIC
 494  Aina Cargol               =  +1.96      199  |   +0.40 1100 |   +1.55  249 |  +12.33  664 |  San Francisco
 495  Alyssa Latham             =  +1.95      122  |   +1.10  600 |   +0.85  670 |  +22.11  335 |  Virginia Tech
 496  Latazia Williamson        =  +1.95      177  |   +1.30  489 |   +0.65  839 |  +11.08  724 |  South Dakota
 497  Karina Bystry             =  +1.95      175  |   +0.81  766 |   +1.13  482 |  +24.75  272 |  Butler
 498  Aneisha Scott             =  +1.95      255  |   +1.78  289 |   +0.17 1344 |  +10.52  755 |  Richmond
 499  Madison Morson            =  +1.94      135  |   +0.77  802 |   +1.17  449 |  +21.71  349 |  Arizona St.
 500  Kennedy Simpson           =  +1.94      122  |   +1.24  511 |   +0.70  804 |  +29.92  171 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Delanie Hill              =  +1.93      219  |   +1.81  276 |   +0.13 1400 |  +11.70  691 |  Rhode Island
 502  Brooke Winchester         =  +1.93      110  |   +1.74  298 |   +0.20 1312 |  +11.57  697 |  North Florida
 503  EJ Bender                 =  +1.92      110  |   +1.76  292 |   +0.16 1347 |   +6.94  936 |  Villanova
 504  Jhai Johnson              =  +1.92      130  |   +0.98  659 |   +0.94  605 |  +27.42  211 |  Vanderbilt
 505  Alana Reddy               =  +1.92      116  |   +0.19 1314 |   +1.72  192 |  +11.89  683 |  Lehigh
 506  Natalie Picton            =  +1.91      174  |   +0.39 1107 |   +1.52  262 |  +15.79  527 |  Sacramento St.
 507  Tiara Thompson            =  +1.91       95  |   +0.17 1337 |   +1.74  183 |  +21.33  352 |  UNCW
 508  Jacy Weisbrod             =  +1.91       81  |   +0.52  996 |   +1.39  311 |  +33.64  120 |  Butler
 509  Aga Makurat               =  +1.91      229  |   +1.08  603 |   +0.82  687 |  +19.42  405 |  Florida St.
 510  Alonya Waldon             =  +1.91      112  |   +2.42  147 |   -0.52 2122 |  +10.00  773 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Kathy Kersaint            =  +1.90      171  |   +0.66  894 |   +1.25  404 |  +11.71  690 |  Monmouth
 512  Olivia Hamlin             =  +1.90      268  |   +1.91  246 |   -0.01 1551 |  +18.48  439 |  BYU
 513  Taliyah Logwood           =  +1.90      131  |   +1.62  345 |   +0.28 1202 |  +14.31  582 |  Temple
 514  Meadow Roland             =  +1.89      203  |   +1.64  333 |   +0.25 1237 |   +3.91 1134 |  UNLV
 515  Nyadieng Yiech            =  +1.89      207  |   +1.02  644 |   +0.87  654 |   +7.70  897 |  Grand Canyon
 516  Talexa Weeter             =  +1.89      132  |   +0.24 1261 |   +1.65  222 |  +24.57  275 |  Oklahoma St.
 517  Kalysta Martin            =  +1.88      108  |   +0.84  748 |   +1.04  533 |  +17.87  454 |  North Texas
 518  Victoria Flores           =  +1.88       77  |   +0.41 1090 |   +1.47  282 |  +22.10  336 |  Rice
 519  Deborah Davenport         =  +1.88       89  |   +0.59  940 |   +1.28  383 |  +30.11  168 |  Arizona St.
 520  Brooke Zartman            =  +1.87      119  |   -0.37 1819 |   +2.24   74 |  +22.79  322 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Eve Alexander             =  +1.87      119  |   +0.73  839 |   +1.14  478 |   +7.73  894 |  FGCU
 522  Kaleo Anderson            =  +1.87      112  |   +0.09 1418 |   +1.78  169 |  +24.32  279 |  Virginia Tech
 523  Marya Boiko               =  +1.87       78  |   +0.70  851 |   +1.16  456 |  +32.52  131 |  Maryland
 524  Gabriella Kelley          =  +1.87       87  |   +0.87  733 |   +1.00  565 |  +20.32  383 |  Penn
 525  Spela Brecelj             =  +1.87      155  |   +1.63  342 |   +0.23 1264 |  +16.30  507 |  California Baptist
 526  Savi Mi                   =  +1.86      136  |   +1.58  362 |   +0.28 1215 |  +14.40  578 |  San Francisco
 527  Cristina Parrella         =  +1.86      115  |   +0.09 1427 |   +1.77  171 |  +11.53  701 |  Princeton
 528  Tyreona Sibley            =  +1.86      164  |   +1.27  500 |   +0.58  903 |  +18.85  421 |  Georgia
 529  Tzoana Tampakou           =  +1.86      141  |   +0.17 1329 |   +1.68  210 |  +15.18  549 |  Kansas St.
 530  Kamora Pruitt             =  +1.86      156  |   +0.93  692 |   +0.92  613 |  +12.91  639 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Taissa Queiroz            =  +1.86      108  |   +0.89  719 |   +0.96  591 |  +16.40  502 |  North Carolina
 532  Leyre Urdiain             =  +1.85       87  |   +0.91  707 |   +0.94  604 |  +25.86  247 |  Georgia Tech
 533  Vienna Murray             =  +1.85       68  |   +1.19  541 |   +0.66  836 |  +45.01   23 |  Oklahoma
 534  Samantha Voll             =  +1.85       70  |   +1.55  373 |   +0.30 1179 |  +22.82  320 |  St. Thomas (MN)
 535  Martina Borrellas         =  +1.85      177  |   +1.55  375 |   +0.30 1182 |  +12.16  669 |  Rhode Island
 536  Riley Weiss               =  +1.84      253  |   +2.01  216 |   -0.16 1728 |   +1.00 1345 |  Columbia
 537  Alicia Newell             =  +1.84      216  |   +0.76  816 |   +1.08  514 |   +5.37 1044 |  George Washington
 538  Kendall Puryear           =  +1.84      239  |   +0.80  775 |   +1.04  532 |   +7.75  892 |  South Fla.
 539  Emily Robinson            =  +1.84      264  |   +1.59  356 |   +0.25 1245 |  +15.26  546 |  Arkansas
 540  Ellie Brueggemann         =  +1.84      125  |   +1.79  285 |   +0.05 1472 |  +24.24  282 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Emerald Parker            =  +1.83      187  |   +0.66  891 |   +1.17  447 |  +19.52  402 |  Texas A&M
 542  Brianna Mead              =  +1.83      140  |   +0.94  690 |   +0.89  641 |   +7.71  895 |  North Florida
 543  Rachel Wirts              =  +1.82       76  |   +0.44 1061 |   +1.38  321 |  +13.35  617 |  Villanova
 544  Jaliya Davis              =  +1.82      231  |   +1.60  355 |   +0.22 1287 |   +8.90  823 |  Kansas
 545  Sylvie Jackson            =  +1.82       69  |   +0.69  863 |   +1.13  483 |  +22.89  315 |  Davidson
 546  Olivia Downs              =  +1.81      189  |   +1.04  628 |   +0.77  740 |   +9.51  796 |  South Dakota
 547  Mikaia Litza              =  +1.80      269  |   +2.17  183 |   -0.36 1942 |  +13.96  594 |  DePaul
 548  Bralyah Miller            =  +1.80       72  |   +1.22  524 |   +0.58  905 |  +20.87  366 |  North Texas
 549  Ella Riggs                =  +1.80      120  |   +0.99  653 |   +0.81  701 |   -1.98 1570 |  Oakland
 550  Orlagh Gormley            =  +1.80      235  |   +2.36  160 |   -0.56 2160 |   +3.13 1189 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Whitley Rogers            =  +1.80      125  |   +1.82  271 |   -0.02 1572 |  +20.79  368 |  Arkansas
 552  Journee Hampton           =  +1.80      177  |   +1.34  469 |   +0.46 1013 |   +6.74  949 |  UT Arlington
 553  Kyla Abraham              =  +1.79       80  |   +0.64  903 |   +1.15  464 |  +37.46   80 |  Baylor
 554  LA Sneed                  =  +1.79      181  |   +2.19  180 |   -0.40 1987 |  +22.98  313 |  Oklahoma St.
 555  Shorna Preston            =  +1.79       86  |   -0.69 2175 |   +2.47   48 |  +11.67  693 |  FIU
 556  Anya McKenzie             =  +1.78      105  |   +1.12  583 |   +0.66  837 |  +18.33  445 |  New Hampshire
 557  Zyanna Walker             =  +1.78      201  |   +0.47 1037 |   +1.31  370 |  +14.38  580 |  Colorado
 558  Charnelle Hoof            =  +1.78      174  |   +0.11 1402 |   +1.67  215 |   -0.42 1453 |  Nicholls
 559  Rylie Theuerkauf          =  +1.78      174  |   +0.96  672 |   +0.82  692 |  +21.17  360 |  Tennessee
 560  Kinley Asp                =  +1.78      210  |   +1.24  514 |   +0.54  943 |   +7.24  917 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Vivian Iwuchukwu          =  +1.78      212  |   +1.63  341 |   +0.15 1372 |   +9.73  786 |  Florida
 562  Caroline Dotsey           =  +1.77      182  |   +0.77  804 |   +1.00  559 |   +5.85 1012 |  Massachusetts
 563  Channah Gannon            =  +1.76      114  |   +0.05 1462 |   +1.71  198 |   +3.86 1140 |  Southern Ind.
 564  Abbey Schreacke           =  +1.76      130  |   +1.51  393 |   +0.26 1235 |  +17.78  458 |  Missouri
 565  Tayla Thomas              =  +1.76      151  |   +1.58  361 |   +0.18 1337 |  +20.63  372 |  Minnesota
 566  Mya Moore                 =  +1.76      162  |   +0.96  678 |   +0.80  709 |   +7.76  890 |  Creighton
 567  Riley Grohman             =  +1.75      155  |   +1.11  590 |   +0.64  851 |  +13.14  629 |  Abilene Christian
 568  Niamya Holloway           =  +1.75      128  |   +0.25 1257 |   +1.50  269 |   +8.24  858 |  Creighton
 569  Martina Boba              =  +1.74      146  |   +0.72  846 |   +1.02  543 |  +11.59  696 |  Bryant
 570  Katie Diao                =  +1.73       70  |   +0.96  677 |   +0.78  738 |  +19.27  412 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Gigi Bower                =  +1.73       85  |   +0.84  753 |   +0.90  633 |  +13.38  614 |  Ohio
 572  Louis Volker              =  +1.73      227  |   +1.50  397 |   +0.23 1263 |  +15.49  537 |  DePaul
 573  Maya Braxton-Young        =  +1.73      170  |   +0.94  687 |   +0.79  720 |  +11.55  700 |  New Hampshire
 574  Tierney Madigan           =  +1.73      201  |   +1.55  378 |   +0.18 1327 |   +3.15 1187 |  Milwaukee
 575  Erica Gribble             =  +1.73       76  |   +1.65  327 |   +0.07 1450 |  +26.84  225 |  Virginia
 576  Myanna Hatchette          =  +1.73      221  |   +0.39 1108 |   +1.34  347 |   +4.74 1082 |  Siena
 577  GiGi Battle               =  +1.72      111  |   +1.31  481 |   +0.42 1054 |  +26.33  235 |  Indiana
 578  Brooke Bender             =  +1.72       81  |   +0.48 1031 |   +1.24  406 |  +14.49  573 |  Villanova
 579  Kassidy Thompson          =  +1.72      139  |   +0.53  987 |   +1.19  437 |  +12.86  643 |  New Hampshire
 580  Kynnedi Davis             =  +1.72      183  |   +1.05  625 |   +0.67  826 |   +9.28  800 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Vivien Nejašmić           =  +1.71      146  |   +0.01 1480 |   +1.70  204 |   +3.63 1157 |  La Salle
 582  Lauren Whittaker          =  +1.71      223  |   +1.12  586 |   +0.59  891 |   +5.97 1004 |  Gonzaga
 583  Crystal Henderson         =  +1.71      225  |   +1.20  537 |   +0.52  962 |  +19.00  419 |  Texas St.
 584  Jordan Hunter             =  +1.71      182  |   +0.90  715 |   +0.81  696 |  +11.56  699 |  Memphis
 585  Alexa Kinas               =  +1.71      246  |   +0.29 1215 |   +1.42  299 |  +16.25  512 |  Tulsa
 586  Rachael Okokoh            =  +1.70      107  |   -0.06 1546 |   +1.76  175 |  +24.00  285 |  Ole Miss
 587  Caya Smith                =  +1.70      186  |   +1.73  302 |   -0.03 1576 |  +30.31  165 |  Oklahoma
 588  Grace Oliver              =  +1.70      190  |   +1.28  499 |   +0.42 1047 |   +9.07  816 |  Boston College
 589  Jaida Civil               =  +1.70      146  |   -0.04 1520 |   +1.74  185 |  +21.19  358 |  Ole Miss
 590  Rayna Williams            =  +1.70       99  |   +0.09 1426 |   +1.61  230 |   -3.71 1677 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Emma Risch                =  +1.69      146  |   +1.24  516 |   +0.46 1016 |  +21.17  361 |  Florida St.
 592  Kimora Fields             =  +1.69       97  |   +1.34  467 |   +0.35 1115 |  +27.50  209 |  Clemson
 593  Brecken Snotherly         =  +1.69      250  |   +0.96  673 |   +0.73  776 |  +12.01  678 |  High Point
 594  Erica Finney              =  +1.69      126  |   +1.69  312 |   -0.00 1543 |  +15.93  523 |  LMU (CA)
 595  Knisha Godfrey            =  +1.69      113  |   +0.83  756 |   +0.86  662 |  +24.78  269 |  Ole Miss
 596  McKinley Willardson       =  +1.69      110  |   +0.15 1354 |   +1.54  258 |  +16.88  482 |  California Baptist
 597  Alyssa Sand               =  +1.68      102  |   +0.81  768 |   +0.87  656 |  +12.98  636 |  St. Thomas (MN)
 598  Brianna McDermott         =  +1.68      158  |   +1.36  456 |   +0.33 1146 |   +1.94 1257 |  Holy Cross
 599  Isabella Wesley           =  +1.68      191  |   +0.82  757 |   +0.85  671 |   +5.71 1021 |  Brown
 600  Teigh Yeast               =  +1.67      228  |   +0.45 1057 |   +1.23  417 |   +7.85  886 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Maggie Hutka              =  +1.67      165  |   +1.04  627 |   +0.63  855 |   +5.33 1049 |  Idaho St.
 602  Sarah Rambus              =  +1.67      205  |   +1.14  570 |   +0.53  952 |  +16.26  511 |  Syracuse
 603  Sammie Wagner             =  +1.67      220  |   +1.80  281 |   -0.13 1695 |   +7.27  915 |  San Diego
 604  Anala Nelson              =  +1.67      167  |   +0.61  933 |   +1.06  523 |  +13.12  632 |  ETSU
 605  Prasayus Notoa            =  +1.66      203  |   +1.48  406 |   +0.18 1332 |  +19.81  394 |  BYU
 606  Molly Lavin               =  +1.66      174  |   +1.29  495 |   +0.37 1100 |   +4.79 1079 |  Drexel
 607  Alaina Williams           =  +1.65      141  |   +1.03  637 |   +0.63  860 |  +15.70  530 |  UMBC
 608  Aiyanna Perkins           =  +1.65      184  |   +0.26 1250 |   +1.39  310 |   +5.45 1039 |  Massachusetts
 609  Zoe Best                  =  +1.65      214  |   +0.55  972 |   +1.10  498 |   +1.54 1284 |  Charlotte
 610  Shelby Bowman             =  +1.65      105  |   +1.21  525 |   +0.44 1037 |   +9.23  805 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Vanessa Harris            =  +1.64      238  |   +0.78  801 |   +0.87  657 |   +9.77  782 |  Florida
 612  Divine Dibula             =  +1.64      174  |   +1.17  560 |   +0.48 1000 |  +11.03  728 |  Monmouth
 613  Grace Ndubueze            =  +1.64       78  |   +0.09 1417 |   +1.54  253 |  +26.34  234 |  Mississippi St.
 614  Eris Lester               =  +1.63       74  |   +1.14  572 |   +0.49  984 |  +24.25  281 |  Virginia
 615  Camdyn Nelson             =  +1.63      234  |   +1.69  315 |   -0.05 1610 |   +6.33  974 |  Northwestern
 616  Shannon Blacher           =  +1.63      150  |   +0.49 1021 |   +1.14  471 |   +0.25 1408 |  Southern Ind.
 617  Ainaya Williams           =  +1.63      138  |   +0.82  765 |   +0.81  697 |  +12.95  637 |  Memphis
 618  Ella Uriarte              =  +1.63      132  |   +1.00  646 |   +0.62  862 |   +6.10  991 |  Idaho
 619  Celena Grant              =  +1.62      124  |   +1.39  446 |   +0.24 1258 |   +0.42 1391 |  Canisius
 620  Jada Gay                  =  +1.62      134  |   +0.29 1216 |   +1.33  355 |  +14.83  559 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Sharni Reisinger          =  +1.61      135  |   +0.25 1254 |   +1.36  328 |  +15.39  539 |  Davidson
 622  Keira Lindemans           =  +1.61       92  |   +1.43  430 |   +0.18 1324 |   +9.96  775 |  Oregon St.
 623  Marissa Gingrich          =  +1.61      114  |   +0.10 1415 |   +1.51  267 |  +15.60  534 |  NJIT
 624  Olivia Anderson           =  +1.61      103  |   +0.32 1174 |   +1.28  385 |  +13.00  635 |  UC Santa Barbara
 625  Elena Alvarez Castellanos =  +1.61      181  |   +0.34 1156 |   +1.26  391 |   +8.42  843 |  Davidson
 626  Reyleigh Hess             =  +1.61      138  |   +1.11  597 |   +0.50  981 |  +15.92  524 |  California Baptist
 627  Kanija Daniel             =  +1.60      181  |   +0.91  712 |   +0.70  802 |  +22.14  332 |  Tulane
 628  Chloe Sotell              =  +1.60       73  |   +1.52  387 |   +0.08 1440 |  +31.92  144 |  Maryland
 629  Dasha Biriuk              =  +1.60       79  |   +0.86  737 |   +0.74  768 |  +18.78  426 |  Grand Canyon
 630  Kate Amelotte             =  +1.60       81  |   -0.48 1935 |   +2.08  104 |  +13.14  630 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Carmen Morales Romero     =  +1.60      119  |   +1.37  453 |   +0.23 1269 |  +15.22  547 |  Southern Ill.
 632  Bryn Martin               =  +1.60      130  |   +1.15  563 |   +0.44 1032 |  +22.83  318 |  Ohio St.
 633  Neleigh Gessert           =  +1.59      130  |   +0.21 1284 |   +1.38  320 |   +6.70  951 |  Creighton
 634  Syvannah Dawson           =  +1.59      120  |   +0.81  771 |   +0.78  733 |  +16.67  490 |  St. John's (NY)
 635  Stefanie Ingram           =  +1.59      254  |   +1.17  558 |   +0.42 1048 |   +6.78  945 |  South Fla.
 636  Ivana Krajina             =  +1.59      105  |   +0.19 1319 |   +1.40  306 |  +21.17  359 |  LMU (CA)
 637  Zoe Brooks                =  +1.59       97  |   +0.92  703 |   +0.67  830 |  +15.77  528 |  NC State
 638  Eva Ruse                  =  +1.59      233  |   +1.94  234 |   -0.35 1936 |   +6.69  952 |  San Diego
 639  Hayleigh Breland          =  +1.58      224  |   +1.41  441 |   +0.17 1338 |  +12.06  675 |  Southern Miss.
 640  Jasmine Bascoe            =  +1.58      288  |   +1.93  237 |   -0.35 1933 |   +0.84 1363 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Zawadi Ogot               =  +1.57      108  |   +0.35 1142 |   +1.22  421 |  +12.72  648 |  Fresno St.
 642  Somto Okafor              =  +1.57       72  |   +0.78  794 |   +0.79  726 |  +29.60  178 |  UCLA
 643  Clarence Djuela           =  +1.57       68  |   +0.23 1267 |   +1.34  346 |  +22.17  331 |  Georgetown
 644  Monet Dance               =  +1.56      158  |   +0.30 1199 |   +1.26  396 |   +6.92  938 |  William & Mary
 645  Asha Sra                  =  +1.56      126  |   -0.31 1772 |   +1.87  148 |  +23.55  301 |  Tulane
 646  Brittani Wells            =  +1.56      219  |   +1.46  418 |   +0.10 1426 |  +14.60  568 |  Louisiana Tech
 647  Aliyahna Morris           =  +1.55      191  |   +1.68  317 |   -0.13 1700 |   +0.62 1378 |  Arizona
 648  Paloma Garcia Rosado      =  +1.55      115  |   +0.22 1276 |   +1.33  357 |   +2.44 1223 |  Hofstra
 649  Kimora Hughes             =  +1.54      109  |   -0.91 2386 |   +2.45   52 |   -1.75 1554 |  Troy
 650  Taylor Wilson             =  +1.54      170  |   +0.16 1342 |   +1.38  319 |   +6.60  958 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Danielle Osho             =  +1.54      209  |   +0.20 1298 |   +1.34  341 |  +11.28  710 |  Auburn
 652  Kayl Petersen             =  +1.54      212  |   +1.47  408 |   +0.07 1454 |   +6.24  980 |  Marquette
 653  Edessa Noyan              =  +1.54       76  |   +1.57  366 |   -0.03 1582 |  +35.13   99 |  Nebraska
 654  Malia Ruud                =  +1.54      137  |   +0.16 1351 |   +1.38  316 |   +0.07 1418 |  Washington St.
 655  Mariah Clayton            =  +1.54      185  |   +1.16  561 |   +0.37 1095 |  +13.39  613 |  Southern Miss.
 656  Elina Aarnisalo           =  +1.53      120  |   +1.64  337 |   -0.10 1656 |  +17.51  466 |  UCLA
 657  Ja'Quoia Jones-Brown      =  +1.53      138  |   +0.43 1070 |   +1.10  503 |  +11.96  681 |  James Madison
 658  Ande'a Cherisier          =  +1.53       71  |   +0.97  669 |   +0.56  922 |  +34.64  103 |  Pittsburgh
 659  Safi Kolliegbo            =  +1.53      187  |   +1.31  479 |   +0.22 1288 |   -0.02 1431 |  Delaware
 660  Ava Schmidt               =  +1.52      109  |   +0.92  701 |   +0.60  886 |  +16.50  496 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Natassja Kolff            =  +1.52       68  |   +0.40 1094 |   +1.12  487 |  +32.22  139 |  Rutgers
 662  Vanessa McManus           =  +1.52      180  |   +1.18  551 |   +0.34 1133 |  +11.71  689 |  Monmouth
 663  Kira Reynolds             =  +1.51      113  |   +0.14 1366 |   +1.37  324 |  +17.35  471 |  Colorado
 664  Marie Outlay              =  +1.51      164  |   +0.15 1356 |   +1.36  331 |   +1.44 1292 |  Detroit Mercy
 665  Lala Woods                =  +1.51      170  |   +0.95  684 |   +0.56  925 |   +7.02  931 |  Maine
 666  Ella Ryan                 =  +1.51       95  |   +0.33 1171 |   +1.18  442 |  +29.12  187 |  Arizona St.
 667  Raina Tomasicka           =  +1.50      152  |   -0.37 1822 |   +1.88  147 |   +9.16  808 |  New Mexico St.
 668  Kortney Doman             =  +1.50      188  |   +0.54  975 |   +0.96  589 |   +3.79 1146 |  Southern Utah
 669  Queen Ikhiuwu             =  +1.50      127  |   +0.06 1454 |   +1.44  291 |  +14.58  569 |  Rhode Island
 670  Dora Toman                =  +1.49      188  |   +0.68  869 |   +0.81  694 |  +15.73  529 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Ines Garcia Monje         =  +1.49      130  |   +0.32 1178 |   +1.18  446 |   +9.76  784 |  Davidson
 672  Ja'Kahla Craft            =  +1.49      242  |   +0.21 1293 |   +1.28  382 |   +5.17 1057 |  Seton Hall
 673  Aolani Woldai             =  +1.49      160  |   +0.13 1391 |   +1.37  326 |  +14.88  557 |  UTEP
 674  Sa'Mya Wyatt              =  +1.49      189  |   +0.80  773 |   +0.69  810 |  +14.84  558 |  St. John's (NY)
 675  Eva Levingston            =  +1.49       72  |   +0.75  823 |   +0.74  770 |  +12.00  679 |  Robert Morris
 676  Allison Kaminski          =  +1.49       71  |   +1.30  485 |   +0.18 1329 |   -6.22 1850 |  FDU
 677  Joy Egbuna                =  +1.49       85  |   +0.88  724 |   +0.61  878 |  +25.74  250 |  Florida St.
 678  MacKenzie Givens          =  +1.49      175  |   +1.34  468 |   +0.15 1369 |   +8.90  821 |  Marquette
 679  Adaline Sheplee           =  +1.48      218  |   +1.07  614 |   +0.41 1064 |  +13.30  619 |  Wisconsin
 680  Lyriq Mastin              =  +1.48      104  |   +0.27 1236 |   +1.21  423 |   +2.88 1205 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Teagan Mallegni           =  +1.47      222  |   +0.66  886 |   +0.81  693 |  +13.93  595 |  Wisconsin
 682  Praise Egharevba          =  +1.47       94  |   +1.02  641 |   +0.45 1030 |  +10.21  767 |  UTSA
 683  London Weaver             =  +1.47      134  |   -0.06 1540 |   +1.53  261 |  +10.74  742 |  Chattanooga
 684  Addison Harris            =  +1.46      112  |   -0.43 1888 |   +1.90  142 |   -0.74 1478 |  Montana St.
 685  Madison O'Connor          =  +1.46       79  |   +0.38 1120 |   +1.08  515 |   +1.10 1334 |  Montana St.
 686  McKenzie Mathurin         =  +1.46      265  |   +1.89  257 |   -0.43 2022 |  +12.55  656 |  Missouri
 687  Reychel Douglas           =  +1.46      119  |   +0.42 1084 |   +1.04  529 |  +19.44  404 |  Rice
 688  TaTianna Stovall          =  +1.46      161  |   +1.15  568 |   +0.31 1156 |   +7.96  879 |  Chattanooga
 689  Lucile Jerome             =  +1.46      229  |   +2.31  164 |   -0.86 2419 |   +5.94 1005 |  Xavier
 690  Allison Heathcock         =  +1.45      172  |   +0.29 1210 |   +1.16  453 |   +5.25 1054 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Caitie Gingras            =  +1.45       78  |   +1.68  318 |   -0.23 1796 |   +7.19  920 |  Eastern Wash.
 692  Aniya Hooker              =  +1.45      199  |   +1.78  286 |   -0.33 1909 |   +8.42  841 |  Santa Clara
 693  Trystan James             =  +1.45      169  |   +1.14  575 |   +0.31 1160 |   +2.47 1221 |  UNLV
 694  Kailyn Gilbert            =  +1.45      286  |   +0.36 1134 |   +1.09  509 |  +15.07  552 |  Texas A&M
 695  Kayla Cooper              =  +1.45      251  |   +1.02  643 |   +0.43 1044 |   +8.04  874 |  Southern Ill.
 696  Zachara Perkins           =  +1.45      293  |   +1.64  334 |   -0.19 1756 |  +16.77  487 |  Rutgers
 697  Sofia Alonso              =  +1.45      190  |   +2.33  163 |   -0.88 2445 |  +12.86  642 |  California Baptist
 698  Taylor Young              =  +1.44      227  |   +1.41  439 |   +0.03 1501 |   +3.91 1135 |  Oregon St.
 699  Harmonie Ware             =  +1.44      132  |   +0.68  876 |   +0.76  748 |  +16.87  483 |  Georgia
 700  Kaniya Boyd               =  +1.44      221  |   +0.40 1096 |   +1.03  536 |  +15.44  538 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Anna Liepina              =  +1.43      107  |   +1.15  566 |   +0.28 1204 |  +22.90  314 |  Miami (FL)
 702  Olivia Johnston           =  +1.43      137  |   +0.55  968 |   +0.88  646 |   +7.74  893 |  Lehigh
 703  Emilie Bessell            =  +1.43      177  |   +0.99  655 |   +0.44 1033 |   +9.79  780 |  Davidson
 704  Asani Ceaser              =  +1.43      127  |   +1.19  544 |   +0.24 1251 |   +9.13  810 |  Harvard
 705  Maya Foz                  =  +1.42      167  |   +0.72  844 |   +0.70  800 |   +8.28  853 |  Grand Canyon
 706  Jianna Morris             =  +1.42      237  |   +1.42  432 |   -0.00 1546 |  +13.68  603 |  Arkansas
 707  Nohealani Stores          =  +1.41       66  |   +0.11 1398 |   +1.30  373 |  +17.79  457 |  UC Irvine
 708  Ann Zachariah             =  +1.41      162  |   +1.43  427 |   -0.02 1568 |  +11.14  718 |  VCU
 709  Maggie Mendelson          =  +1.41      146  |   -0.84 2316 |   +2.25   73 |   +5.34 1048 |  Pepperdine
 710  Ashanti Fox               =  +1.41      186  |   +0.62  919 |   +0.79  718 |   +7.07  927 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Thalia Shepard            =  +1.41      212  |   -0.48 1934 |   +1.89  145 |   -1.82 1558 |  Towson
 712  Shakira Gresham           =  +1.40      134  |   +0.16 1349 |   +1.25  405 |   +0.39 1395 |  Longwood
 713  Antonicia Moultrie        =  +1.40      102  |   +0.26 1244 |   +1.14  472 |   +8.86  825 |  Ohio
 714  Kaylah Turner             =  +1.40      201  |   +2.37  157 |   -0.97 2516 |   +8.36  847 |  Temple
 715  Raven Preston             =  +1.40      138  |   +1.18  550 |   +0.22 1286 |   +8.38  846 |  App State
 716  Alicia Courthiau          =  +1.40      222  |   +1.32  477 |   +0.08 1446 |  +13.23  623 |  Wisconsin
 717  Naylee Cortes             =  +1.38       93  |   +0.87  730 |   +0.51  969 |  +17.65  461 |  UNCW
 718  Nile Muguira Orbe         =  +1.38       88  |   +0.62  915 |   +0.76  747 |  +11.02  729 |  Western Mich.
 719  Holland Harris            =  +1.38      100  |   +0.17 1333 |   +1.21  427 |  +22.24  329 |  Clemson
 720  Jalynn Bristow            =  +1.38      250  |   -0.52 1984 |   +1.89  144 |  +10.91  733 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Maddy Skorupski           =  +1.38      247  |   +1.79  282 |   -0.42 2004 |   +2.26 1236 |  Green Bay
 722  Kylee Fox                 =  +1.38      189  |   +1.87  261 |   -0.49 2092 |   +8.06  871 |  Santa Clara
 723  Jillian Huerter           =  +1.37      192  |   +1.10  601 |   +0.28 1217 |   +4.18 1111 |  Fairfield
 724  Kate Hollifield           =  +1.37      135  |   +0.89  722 |   +0.48  994 |  +13.43  610 |  Western Caro.
 725  Krista Lukasevica         =  +1.36      123  |   +0.80  784 |   +0.57  916 |  +14.56  570 |  UTEP
 726  Arianna Jackson           =  +1.36      206  |   +0.68  868 |   +0.68  820 |  +19.90  391 |  Iowa St.
 727  Meri Kanerva              =  +1.36      268  |   +0.47 1045 |   +0.89  638 |   +5.63 1027 |  Xavier
 728  Kaety L'Amoreaux          =  +1.36      273  |   +1.37  452 |   -0.01 1557 |   +3.56 1161 |  Fairfield
 729  Dee Alexander             =  +1.36      145  |   +1.24  508 |   +0.11 1416 |   +5.73 1019 |  Cincinnati
 730  Michaela Fairwell         =  +1.36       84  |   +1.40  445 |   -0.04 1595 |  +14.27  583 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Baylee Lowder             =  +1.35      118  |   +1.08  605 |   +0.27 1218 |   -1.38 1527 |  Coastal Carolina
 732  Gabby Grantham-Medley     =  +1.35      177  |   +1.22  521 |   +0.13 1396 |   +8.09  867 |  Duquesne
 733  Marley Bell               =  +1.35      111  |   +1.19  539 |   +0.16 1354 |   +4.36 1104 |  Bethune-Cookman
 734  Amaia Jackson             =  +1.35       67  |   +1.11  591 |   +0.24 1257 |  +29.36  181 |  Clemson
 735  Ava Miles                 =  +1.35       89  |   +1.38  449 |   -0.03 1586 |  +32.35  136 |  Nebraska
 736  Grace McDonough           =  +1.35      185  |   +0.82  759 |   +0.53  954 |   +8.25  857 |  James Madison
 737  Melicia Nelson            =  +1.35       95  |   +1.19  538 |   +0.15 1365 |   +8.41  844 |  Southern Utah
 738  Kristen McMillan          =  +1.34      149  |   +0.57  952 |   +0.77  742 |   +8.29  852 |  Indiana St.
 739  Tanyuel Welch             =  +1.34      201  |   +1.71  308 |   -0.37 1956 |  +12.36  663 |  Missouri
 740  Hannah Linthacum          =  +1.33      163  |   +0.95  682 |   +0.38 1090 |  +10.68  749 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Ella Trinkaus             =  +1.33       94  |   +0.74  838 |   +0.60  887 |  +11.13  720 |  St. Bonaventure
 742  Tyi Skinner               =  +1.32      187  |   +1.17  556 |   +0.15 1360 |  +14.51  572 |  Syracuse
 743  Bonnie Deas               =  +1.32      140  |   -0.58 2063 |   +1.90  139 |  +20.44  379 |  UCLA
 744  Keira Scott               =  +1.32      171  |   +0.21 1294 |   +1.11  492 |  +15.94  522 |  Syracuse
 745  Mallory Heyer             =  +1.31      265  |   +1.82  269 |   -0.51 2109 |  +12.54  657 |  Oregon
 746  Eva Agba                  =  +1.31      185  |   +0.70  857 |   +0.61  870 |   +7.71  896 |  New Mexico St.
 747  Martina Anyango           =  +1.31      150  |   +0.71  850 |   +0.60  879 |  +13.36  615 |  Texas Tech
 748  Ava Leroux                =  +1.31      149  |   +0.96  675 |   +0.35 1123 |   +8.05  873 |  Robert Morris
 749  Samirah Mamoudou          =  +1.31      140  |   +1.56  369 |   -0.25 1828 |   +0.28 1406 |  Jacksonville
 750  Josie Agnew               =  +1.31      162  |   +0.08 1437 |   +1.23  416 |  +12.20  667 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Serenity Lancaster        =  +1.30       68  |   +1.58  365 |   -0.28 1857 |  +18.80  424 |  St. John's (NY)
 752  Tateyoina Harris          =  +1.30      120  |   +1.42  437 |   -0.12 1673 |   -1.99 1571 |  Coastal Carolina
 753  Aima Ofunrein             =  +1.29      153  |   +1.25  506 |   +0.04 1486 |   +6.83  943 |  Brown
 754  Aniah Smith               =  +1.29      120  |   +1.79  283 |   -0.50 2096 |   +0.95 1355 |  Jacksonville
 755  Zara Russell              =  +1.29      130  |   +1.14  569 |   +0.14 1378 |  +18.30  447 |  California
 756  Emilija Dakic             =  +1.28       82  |   +0.70  856 |   +0.59  900 |  +23.44  304 |  Iowa St.
 757  Destiny Agubata           =  +1.28      244  |   +1.34  463 |   -0.06 1617 |   +4.10 1119 |  Georgetown
 758  Cassidy Geddes            =  +1.28      199  |   -0.56 2041 |   +1.84  157 |   +4.35 1106 |  William & Mary
 759  Lilly Taulelei            =  +1.28      122  |   +0.67  885 |   +0.61  871 |  +17.72  459 |  Rice
 760  Amourie Porter            =  +1.28      211  |   +1.62  346 |   -0.34 1926 |   +6.14  989 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jaeden Pratt              =  +1.28      158  |   +0.86  742 |   +0.42 1053 |  +17.18  473 |  Illinois St.
 762  Jaecy Eggers              =  +1.27      139  |   +1.62  344 |   -0.35 1930 |   +2.02 1249 |  Eastern Wash.
 763  Jovana Jevtovic           =  +1.27       92  |   +0.74  833 |   +0.54  948 |  +20.78  369 |  California
 764  Edie Clarke               =  +1.27      173  |   -0.66 2155 |   +1.94  127 |  +18.25  449 |  Clemson
 765  Yasmeen Schmidt           =  +1.27       87  |   +1.06  619 |   +0.21 1292 |  +11.65  694 |  Grand Canyon
 766  Ivy Brown                 =  +1.27      129  |   +1.09  602 |   +0.18 1335 |  +10.89  734 |  Fresno St.
 767  Hannah Wickstrom          =  +1.27      253  |   +1.52  389 |   -0.25 1826 |   +7.43  912 |  Purdue
 768  Addison Deal              =  +1.27      226  |   +2.04  210 |   -0.78 2342 |  +12.90  640 |  Wisconsin
 769  Halli Poock               =  +1.26      271  |   +2.25  170 |   -0.99 2528 |   +7.05  928 |  Murray St.
 770  Lucia France              =  +1.26      115  |   +0.80  782 |   +0.46 1008 |  +10.94  731 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Meredith Tippner          =  +1.26      248  |   +0.15 1353 |   +1.10  497 |  +11.24  713 |  High Point
 772  Lily Zeinstra             =  +1.26      240  |   +0.97  668 |   +0.29 1196 |   -0.96 1492 |  FGCU
 773  Ella Weaver               =  +1.26      220  |   -0.08 1560 |   +1.34  344 |   +2.21 1239 |  Toledo
 774  Amaya Williams            =  +1.25       96  |   +0.84  749 |   +0.41 1060 |  +26.12  240 |  Arizona St.
 775  Marta Guilera             =  +1.25       88  |   +0.01 1484 |   +1.24  408 |   +1.38 1300 |  Winthrop
 776  Jasleen Green             =  +1.25      186  |   +1.50  395 |   -0.25 1830 |   +0.82 1366 |  Arizona
 777  Delaney White             =  +1.25      129  |   -0.09 1570 |   +1.34  349 |   +7.69  899 |  UC Irvine
 778  Keanna Salave'a           =  +1.24      115  |   -0.14 1617 |   +1.38  315 |   +5.87 1009 |  Idaho
 779  Kaylah Thornton           =  +1.24      162  |   +0.40 1097 |   +0.84  682 |   -4.80 1760 |  Akron
 780  Kate Novik                =  +1.24      186  |   +0.19 1320 |   +1.05  525 |   +6.92  939 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Zhen Craft                =  +1.24      104  |   +0.08 1430 |   +1.15  461 |  +26.18  237 |  Tennessee
 782  Lauryn Swann              =  +1.24      132  |   -0.02 1508 |   +1.26  400 |  +23.81  292 |  Rutgers
 783  Sophie Burrows            =  +1.24      123  |   +1.40  443 |   -0.17 1733 |  +11.39  707 |  North Carolina
 784  Jamison Philip            =  +1.23       94  |   +0.08 1438 |   +1.16  460 |   +0.34 1399 |  Montana St.
 785  Karina Gordon             =  +1.23      148  |   +0.50 1008 |   +0.73  773 |   +2.41 1225 |  FGCU
 786  Julia Dalan               =  +1.23      119  |   +0.51 1004 |   +0.73  779 |   +9.42  797 |  Portland
 787  Milena Lund               =  +1.23       83  |   +0.82  758 |   +0.40 1069 |  +14.56  571 |  UMass Lowell
 788  Mady Cartwright           =  +1.22      199  |   +0.50 1015 |   +0.72  781 |  +15.61  531 |  Tulsa
 789  Jordan Ode                =  +1.22      247  |   +1.30  486 |   -0.08 1638 |   +4.68 1086 |  Georgia Tech
 790  Tamya Smith               =  +1.22      125  |   +1.35  462 |   -0.13 1689 |  +11.47  703 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Gina Davorija             =  +1.22      189  |   +2.70  104 |   -1.48 2783 |  +14.73  564 |  DePaul
 792  Jovi Lefotu               =  +1.21      190  |   -0.33 1787 |   +1.54  254 |   -1.54 1540 |  Hawaii
 793  Georgia Simonsen          =  +1.21      128  |   +0.85  744 |   +0.36 1111 |   -2.73 1617 |  Radford
 794  Ashlynn Brooke            =  +1.21      122  |   +0.22 1282 |   +0.99  569 |   +3.07 1192 |  NIU
 795  Haven Ford                =  +1.20      236  |   +2.01  215 |   -0.81 2366 |   +7.12  921 |  Murray St.
 796  Kobe Johnson              =  +1.20       70  |   +0.97  667 |   +0.23 1261 |  +18.80  425 |  UTEP
 797  Khyala Ngodu              =  +1.20      164  |   -0.23 1700 |   +1.44  289 |   +6.78  946 |  West Virginia
 798  Rylee Little              =  +1.20      144  |   +0.91  708 |   +0.29 1188 |  +15.82  526 |  Utah
 799  Chelby Jordan             =  +1.20      241  |   +1.65  329 |   -0.45 2045 |   -9.15 2025 |  Belmont
 800  Gabriela Escorial Ferrero =  +1.20      100  |   +0.48 1035 |   +0.72  784 |   +9.65  788 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Kayla King                =  +1.19      119  |   -0.03 1514 |   +1.23  419 |  +21.09  363 |  Houston
 802  Dani Ceseretti            =  +1.19      211  |   +1.82  270 |   -0.63 2224 |   +1.14 1329 |  Villanova
 803  Dally Moreno              =  +1.19       80  |   +1.13  581 |   +0.06 1465 |   +8.08  869 |  Howard
 804  Esther Rodellar           =  +1.19      108  |   +0.39 1106 |   +0.80  712 |   +4.70 1085 |  Sam Houston
 805  Ashley Singhateh          =  +1.19      219  |   +1.35  461 |   -0.16 1727 |   +3.30 1179 |  Indiana St.
 806  Anna Foley                =  +1.19      108  |   +0.58  946 |   +0.61  877 |   +4.87 1073 |  Villanova
 807  Emmy Ersdala              =  +1.18       68  |   +0.38 1116 |   +0.80  707 |  +12.83  645 |  UC Davis
 808  Breanna Williams          =  +1.18      118  |   +1.30  491 |   -0.11 1671 |   +6.05  996 |  Arizona
 809  Daejah Richmond           =  +1.18      178  |   +0.40 1099 |   +0.78  737 |  +11.61  695 |  Memphis
 810  Courtenay Lee             =  +1.18       64  |   +0.38 1112 |   +0.80  714 |   -0.63 1468 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Tristen Taylor            =  +1.18      172  |   +0.55  969 |   +0.63  859 |  +10.06  772 |  Temple
 812  Kayla Mount               =  +1.17       88  |   +0.29 1207 |   +0.88  645 |  +12.84  644 |  Western Caro.
 813  Caitlin Kramer            =  +1.17      211  |   +0.73  840 |   +0.44 1034 |   +9.76  785 |  Colorado St.
 814  Kayla Jones               =  +1.17      184  |   +0.15 1355 |   +1.02  548 |  +13.25  621 |  LMU (CA)
 815  Taija Sta. Maria          =  +1.17      181  |   +0.14 1364 |   +1.02  542 |   +2.47 1219 |  Pepperdine
 816  Jocelyn Schiller          =  +1.16      206  |   +0.65  900 |   +0.52  964 |   +1.47 1288 |  North Dakota St.
 817  Caterina Piatti           =  +1.16      201  |   +1.55  376 |   -0.38 1967 |  +13.19  628 |  Virginia
 818  Darrionna Howard          =  +1.16      127  |   +0.66  893 |   +0.50  976 |   -8.63 1990 |  N.C. A&T
 819  Kylie Ray                 =  +1.16      268  |   +1.42  431 |   -0.26 1840 |   +4.63 1090 |  San Diego
 820  Dani Carnegie             =  +1.15      204  |   +0.95  680 |   +0.20 1309 |  +15.98  520 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Brooke Nichelson          =  +1.15       98  |   +0.17 1332 |   +0.98  581 |  +10.89  735 |  Eastern Ky.
 822  Kamari Sims               =  +1.14      154  |   +0.91  706 |   +0.23 1275 |   +5.68 1022 |  George Washington
 823  Winner Bartholomew        =  +1.14      154  |   +1.15  567 |   -0.01 1556 |   +6.75  947 |  Georgetown
 824  Allie Turner              =  +1.14      263  |   +0.23 1270 |   +0.91  625 |   +3.77 1148 |  Gonzaga
 825  Celeste Harper            =  +1.14      128  |   +0.28 1226 |   +0.86  666 |   +5.26 1053 |  Manhattan
 826  Kendall Hendrix           =  +1.13      134  |   +0.35 1151 |   +0.79  721 |   +0.84 1364 |  Loyola Chicago
 827  Kaleigh Thompson          =  +1.13      147  |   +1.13  580 |   +0.00 1534 |  +14.16  586 |  Louisiana Tech
 828  Ellie McDermid            =  +1.13      256  |   -0.21 1670 |   +1.34  340 |   -1.78 1556 |  Bradley
 829  Ariel Little              =  +1.13      144  |   -0.19 1657 |   +1.32  361 |  +11.41  705 |  Stony Brook
 830  Sophia Gregory            =  +1.13      126  |   -0.11 1589 |   +1.24  413 |   +0.22 1411 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Morgan Trigueiro          =  +1.12       85  |   +1.10  599 |   +0.02 1515 |   +8.97  819 |  Southern Utah
 832  Raevin Washington         =  +1.12      181  |   +0.27 1231 |   +0.85  672 |   +9.63  789 |  Duquesne
 833  Trinity Moore             =  +1.12      196  |   +0.25 1258 |   +0.88  652 |   +6.52  962 |  James Madison
 834  Jyah LoVett               =  +1.12      204  |   +0.51 1005 |   +0.62  868 |   +1.35 1305 |  Toledo
 835  Hayven Smith              =  +1.12      136  |   +1.35  459 |   -0.23 1804 |   +2.08 1246 |  Western Ky.
 836  Kierra Morrow             =  +1.12      124  |   -0.18 1651 |   +1.30  374 |   +7.69  898 |  Elon
 837  Clare Coyle               =  +1.12      172  |   +0.88  726 |   +0.24 1254 |   +5.58 1030 |  Furman
 838  S'Mya Nichols             =  +1.11      228  |   +0.96  674 |   +0.15 1361 |   +5.32 1050 |  Kansas
 839  Alyssa Jackson            =  +1.11      121  |   +0.89  720 |   +0.22 1282 |  +10.33  764 |  San Diego St.
 840  Kennedy Harris            =  +1.11      157  |   +0.77  810 |   +0.35 1125 |   +7.23  918 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jenessa Cotton            =  +1.11       81  |   +0.26 1249 |   +0.85  669 |  +18.35  443 |  Sacramento St.
 842  Maia Jones                =  +1.11      195  |   +2.44  140 |   -1.33 2728 |   +7.11  924 |  Santa Clara
 843  Courtney Smith            =  +1.11      102  |   +0.65  897 |   +0.45 1017 |   -4.77 1758 |  Morehead St.
 844  Sara Mangan               =  +1.11      152  |   +1.11  589 |   -0.01 1554 |   +5.81 1014 |  Portland
 845  Cyriah Griffin            =  +1.10      121  |   +0.41 1085 |   +0.69  807 |  +12.37  662 |  VCU
 846  Noa Morro                 =  +1.10      121  |   -0.04 1518 |   +1.14  476 |  +35.21   98 |  LSU
 847  Piper Engelby             =  +1.10      212  |   +0.05 1461 |   +1.05  524 |   +6.65  955 |  NJIT
 848  Evie Bruce                =  +1.10       86  |   +0.31 1187 |   +0.79  719 |  +11.95  682 |  Chattanooga
 849  Inia Jones                =  +1.10      202  |   +1.51  391 |   -0.41 1995 |   +0.18 1414 |  Bradley
 850  Chaney Spencer            =  +1.10      152  |   +0.36 1138 |   +0.74  765 |  +18.57  435 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Regan Williams            =  +1.10      143  |   +0.74  834 |   +0.36 1112 |   +8.17  863 |  Kansas
 852  Jadyn Atchison            =  +1.09      134  |   +1.03  635 |   +0.06 1469 |   +6.23  981 |  App State
 853  Cerina Rolle              =  +1.09      214  |   +1.42  435 |   -0.33 1908 |   -0.37 1448 |  FGCU
 854  Jorey Buwalda             =  +1.08      131  |   +0.70  853 |   +0.38 1093 |   +3.69 1153 |  Green Bay
 855  Awa Fane                  =  +1.08       68  |   +0.75  825 |   +0.33 1145 |  +18.39  441 |  Stony Brook
 856  Saniyah King              =  +1.08      158  |   -0.65 2142 |   +1.73  189 |   +6.21  982 |  Seton Hall
 857  J'Adore Young             =  +1.08      192  |   +1.45  420 |   -0.37 1954 |   +2.14 1243 |  Providence
 858  Chloe Mann                =  +1.07      181  |   +0.77  805 |   +0.30 1170 |   +5.91 1007 |  Grand Canyon
 859  Alexis Cortez             =  +1.07      200  |   +0.50 1014 |   +0.57  914 |   +6.19  984 |  Air Force
 860  Rylee Bess                =  +1.07      176  |   -0.34 1797 |   +1.41  302 |  +10.54  754 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Karma Wynn                =  +1.07      100  |   +0.66  888 |   +0.41 1063 |   -0.11 1435 |  Northwestern St.
 862  Emma Leon                 =  +1.07       68  |   +1.36  455 |   -0.29 1869 |   +5.86 1010 |  Liberty
 863  Taliah Lee                =  +1.07      124  |   +1.28  497 |   -0.21 1783 |   -1.31 1518 |  Lipscomb
 864  Ashley Redd               =  +1.07      150  |   -0.47 1922 |   +1.53  259 |   +3.47 1167 |  Binghamton
 865  Khadee Hession            =  +1.07      161  |   +1.04  633 |   +0.03 1502 |  +18.75  427 |  Tulane
 866  Belle Ratliff             =  +1.07      148  |   +0.59  941 |   +0.48  999 |   +3.42 1171 |  North Florida
 867  Leah Brooks               =  +1.06      117  |   -0.09 1573 |   +1.16  459 |  +25.90  245 |  Alabama
 868  Oshauna Holland           =  +1.06      167  |   +1.64  339 |   -0.57 2169 |  +16.72  488 |  Wake Forest
 869  Gabby Casey               =  +1.06      171  |   +1.08  604 |   -0.02 1573 |   +0.65 1377 |  Saint Joseph's
 870  Chinenye Odenigbo         =  +1.05      133  |   +0.30 1203 |   +0.76  749 |   +5.74 1018 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Júlia Garcia Roig         =  +1.05      219  |   +0.12 1395 |   +0.93  608 |   +1.41 1297 |  Drexel
 872  Opal Bird                 =  +1.05      187  |   -0.05 1527 |   +1.10  506 |  +15.89  525 |  Wake Forest
 873  Evyn Carrier              =  +1.05      134  |   +1.28  496 |   -0.24 1809 |  +11.12  721 |  UIC
 874  Amanda Muse               =  +1.05       76  |   +0.30 1195 |   +0.74  764 |  +22.07  337 |  UCLA
 875  Layla Hays                =  +1.04       81  |   +0.17 1340 |   +0.88  650 |  +21.91  342 |  Iowa
 876  Tessa Liggio              =  +1.04      212  |   +1.23  518 |   -0.19 1749 |   +6.56  960 |  Bucknell
 877  Lily Carmody              =  +1.04      229  |   +0.76  820 |   +0.29 1198 |   +5.38 1043 |  Northwestern
 878  Anna Shreeve              =  +1.04      120  |   -0.58 2060 |   +1.62  228 |   +2.35 1229 |  Utah Valley
 879  Natalia Martinez          =  +1.04      261  |   -0.11 1587 |   +1.15  466 |   +5.07 1061 |  San Diego St.
 880  Olivia Klanac             =  +1.04      148  |   +2.20  177 |   -1.16 2640 |   -3.88 1693 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Ines Zounia               =  +1.04       97  |   +0.78  796 |   +0.26 1234 |  +10.22  766 |  Grand Canyon
 882  Tahira Muhammad           =  +1.04       69  |   +0.87  736 |   +0.17 1343 |  +13.92  597 |  Dartmouth
 883  Kristina Ouimette         =  +1.04      168  |   +1.14  571 |   -0.10 1658 |   +1.63 1275 |  Green Bay
 884  Skye Owen                 =  +1.03       82  |   +0.25 1256 |   +0.79  725 |  +12.46  661 |  Florida
 885  Kiera Pemberton           =  +1.03      196  |   +0.80  779 |   +0.24 1259 |   +6.73  950 |  San Diego
 886  Kyra Anderson             =  +1.03      121  |   +0.80  777 |   +0.23 1273 |  +19.88  392 |  Texas St.
 887  Katie Vasecka             =  +1.03      219  |   +1.74  297 |   -0.72 2298 |   +0.96 1353 |  South Dakota St.
 888  Jazzy Gipson              =  +1.02       79  |   +1.30  487 |   -0.28 1852 |   +1.92 1259 |  Fla. Atlantic
 889  Brooke Suttle             =  +1.02      206  |   +0.83  754 |   +0.19 1320 |  +10.08  770 |  Penn
 890  Claire Fraser             =  +1.02      214  |   +1.02  638 |   -0.00 1545 |   +3.19 1183 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Kailyn Fields             =  +1.01      136  |   +1.31  482 |   -0.29 1873 |   -3.27 1648 |  Radford
 892  Ella Bobe                 =  +1.01      113  |   +0.63  906 |   +0.38 1094 |   -1.75 1553 |  Southern Ind.
 893  Grace Slaughter           =  +1.01      296  |   +1.40  444 |   -0.39 1978 |  +10.72  745 |  Missouri
 894  Jelena Savic              =  +1.00      125  |   +0.09 1425 |   +0.91  621 |  +14.43  576 |  Sacramento St.
 895  La'Nya Foster             =  +1.00      214  |   +1.83  268 |   -0.83 2390 |   +8.78  828 |  Georgia Tech
 896  Jenna Lawrence            =  +1.00       74  |   +0.80  785 |   +0.20 1299 |  +22.06  338 |  Clemson
 897  Stella Szabo              =  +1.00      150  |   +1.43  429 |   -0.43 2029 |   -6.18 1849 |  Pacific
 898  Athena Tomlinson          =  +1.00      321  |   +0.40 1095 |   +0.59  892 |   +4.73 1083 |  Boston College
 899  Bergan Kinnebrew          =  +0.99      167  |   +0.37 1129 |   +0.62  863 |   +1.24 1320 |  UNLV
 900  Tahys Da Silva            =  +0.99      196  |   -0.28 1740 |   +1.28  386 |  +11.21  714 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Shelley Duchemin          =  +0.99      166  |   -0.32 1783 |   +1.31  368 |   +2.16 1242 |  Seattle U
 902  Evelyn McKnight           =  +0.99      125  |   +1.34  465 |   -0.35 1931 |   +5.14 1059 |  Youngstown St.
 903  Jalayah Ingram            =  +0.99      121  |   +0.79  791 |   +0.20 1302 |  +14.91  554 |  Texas Tech
 904  Jordana Codio             =  +0.99      185  |   +0.10 1414 |   +0.89  640 |  +14.10  589 |  Georgia
 905  Aleah Snead               =  +0.98      141  |   +0.68  867 |   +0.30 1177 |   +0.77 1369 |  Saint Joseph's
 906  Theresa Hagans            =  +0.98      261  |   +0.10 1408 |   +0.88  648 |  +10.94  732 |  SMU
 907  Sina Höllerl              =  +0.98      111  |   +0.70  855 |   +0.28 1207 |  +29.79  173 |  Oklahoma
 908  Ashlinn James             =  +0.98      125  |   +1.05  621 |   -0.08 1627 |  +20.44  378 |  Indiana
 909  Angela Williams           =  +0.98      135  |   +0.66  889 |   +0.32 1153 |   +8.66  835 |  UMBC
 910  Jayda McNabb              =  +0.98      240  |   -0.41 1864 |   +1.39  314 |   +5.65 1025 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Manuella Alves            =  +0.98       66  |   +0.78  797 |   +0.19 1317 |  +31.58  149 |  Illinois
 912  Layla Davis               =  +0.97       91  |   +0.69  862 |   +0.28 1212 |   -5.42 1797 |  Northern Ariz.
 913  Lainey Spear              =  +0.97      122  |   +0.77  808 |   +0.20 1305 |   +7.29  914 |  Portland
 914  Casey Harter              =  +0.97      246  |   +1.48  404 |   -0.52 2119 |   +3.41 1172 |  Northwestern
 915  Ines Noguero              =  +0.97      180  |   +0.40 1093 |   +0.56  923 |   +4.11 1118 |  Georgia Tech
 916  Jessica Petrie            =  +0.96      141  |   +0.38 1123 |   +0.58  901 |  +16.28  509 |  Indiana
 917  Laura Williams            =  +0.95      107  |   +0.62  917 |   +0.33 1138 |  +19.74  398 |  Southern California
 918  Keslyn Secrist            =  +0.95      226  |   +1.55  377 |   -0.59 2189 |   +7.26  916 |  Murray St.
 919  Nataliyah Gray            =  +0.95      129  |   +0.26 1251 |   +0.70  805 |  +18.30  446 |  Tulane
 920  Destiny Thomas            =  +0.95      143  |   +0.77  809 |   +0.18 1325 |  +11.51  702 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Natalie Fox               =  +0.95      160  |   -0.39 1842 |   +1.34  339 |   +3.43 1170 |  William & Mary
 922  Amiya Moses               =  +0.95      147  |   +0.11 1407 |   +0.84  677 |   -1.49 1536 |  La Salle
 923  Mauriana Hashemian-Orr    =  +0.95       76  |   +0.62  912 |   +0.32 1149 |  +13.64  606 |  UC Santa Barbara
 924  Gabby Spink               =  +0.95      128  |   -0.45 1913 |   +1.40  307 |   +5.55 1032 |  Saint Louis
 925  Lauren Johnson            =  +0.95      145  |   -0.40 1855 |   +1.35  334 |   -1.08 1499 |  Utah Valley
 926  Hadley Thul               =  +0.94      200  |   +1.61  349 |   -0.67 2262 |   +0.23 1410 |  South Dakota St.
 927  Isi Etute                 =  +0.94      124  |   +0.94  688 |   +0.01 1530 |  +24.91  266 |  Texas
 928  Mia Kalich                =  +0.94      120  |   +0.56  963 |   +0.38 1089 |   +5.39 1042 |  Youngstown St.
 929  Brooke Carlson            =  +0.94      112  |   +0.88  725 |   +0.06 1459 |  +21.02  364 |  Washington
 930  Alyssa Ervin              =  +0.94      182  |   +0.95  683 |   -0.01 1552 |   +5.93 1006 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Mary Hollensteiner        =  +0.94      164  |   +0.26 1248 |   +0.68  813 |   +8.70  832 |  Harvard
 932  Kendall Perry             =  +0.94      119  |   -0.04 1523 |   +0.99  573 |  +12.16  670 |  Georgetown
 933  Angelica Velez            =  +0.94      120  |   +0.71  848 |   +0.23 1276 |  +14.31  581 |  Syracuse
 934  Kaylinn Bethea            =  +0.94      103  |   +1.05  624 |   -0.11 1666 |   +2.70 1212 |  Saint Joseph's
 935  Magdalena Winter          =  +0.94      166  |   -0.30 1760 |   +1.24  410 |   +9.59  791 |  UIC
 936  Izzie Harms               =  +0.94       78  |   +0.19 1313 |   +0.74  761 |  +12.08  674 |  Boise St.
 937  Quanirah Montague         =  +0.94      147  |   +0.57  956 |   +0.37 1101 |   +8.69  833 |  Auburn
 938  Ava Sawi                  =  +0.93      105  |   +0.27 1230 |   +0.66  832 |   +9.79  781 |  Furman
 939  Khloe Ford                =  +0.93      215  |   +1.33  472 |   -0.40 1985 |  +10.24  765 |  Missouri
 940  Candace Kpetikou          =  +0.93      231  |   +1.04  632 |   -0.10 1662 |   +9.59  792 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Joi Williams              =  +0.93      193  |   +1.19  546 |   -0.25 1831 |   +4.18 1112 |  App State
 942  Addison Carr              =  +0.93       97  |   +0.29 1214 |   +0.64  847 |  +20.54  376 |  Texas St.
 943  Kaliyah Sain              =  +0.92      213  |   +1.42  434 |   -0.50 2102 |   -1.34 1522 |  Maine
 944  Lauryn Madsen             =  +0.92      144  |   +0.27 1232 |   +0.65  843 |   +3.50 1165 |  UC Irvine
 945  Jayden McBride            =  +0.92       71  |   +0.79  793 |   +0.13 1387 |  +13.51  609 |  App State
 946  Anne Bair                 =  +0.92      163  |   +1.20  533 |   -0.29 1862 |   +3.90 1136 |  George Washington
 947  Rose Simpson              =  +0.91      127  |   +0.72  843 |   +0.19 1318 |  +10.74  743 |  UNC Greensboro
 948  Ava Zediker               =  +0.91      191  |   -0.01 1494 |   +0.92  620 |   +4.08 1121 |  Creighton
 949  Aniyah Ruddock            =  +0.91       83  |   +0.67  883 |   +0.24 1253 |   +9.58  793 |  Arkansas St.
 950  Destiny Bynum-Johnson     =  +0.91      164  |   +0.49 1023 |   +0.42 1049 |   -2.86 1626 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Aspen Caldwell            =  +0.91      246  |   -0.04 1516 |   +0.94  603 |   +2.94 1199 |  Idaho St.
 952  Mariyah Noel              =  +0.91      109  |   -0.27 1727 |   +1.18  445 |   +3.35 1174 |  Kansas
 953  Hilary Behrens            =  +0.90       88  |   +1.44  424 |   -0.54 2138 |   +4.51 1099 |  South Dakota St.
 954  Kate Wernli               =  +0.90      134  |   +0.98  663 |   -0.08 1630 |   +0.97 1349 |  New Mexico
 955  Makena Christian          =  +0.90       79  |   +0.26 1243 |   +0.64  846 |  +21.68  350 |  Minnesota
 956  Ayse Melek Demirer        =  +0.90       66  |   -0.43 1886 |   +1.33  350 |  +28.36  198 |  Louisville
 957  Molly Rullo               =  +0.90      225  |   +0.53  983 |   +0.37 1102 |   +0.33 1403 |  Drexel
 958  Dymonique Maxie           =  +0.90      105  |   +0.53  981 |   +0.36 1106 |   +3.10 1191 |  UC San Diego
 959  Alyssa Berry              =  +0.90      111  |   +0.77  811 |   +0.13 1391 |   +4.03 1126 |  Purdue Fort Wayne
 960  Marley Washenitz          =  +0.90      151  |   +0.77  807 |   +0.13 1397 |   +2.00 1254 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Sydney Bass               =  +0.90      115  |   +0.85  743 |   +0.04 1489 |   +5.85 1013 |  Loyola Maryland
 962  Gabbie Grooms             =  +0.89      173  |   +0.57  953 |   +0.32 1148 |   +6.26  978 |  Chattanooga
 963  Constanza Aravena         =  +0.89       84  |   -0.00 1491 |   +0.89  637 |   -2.11 1580 |  Valparaiso
 964  Karsen Marshall           =  +0.89      120  |   +0.08 1432 |   +0.81  699 |   +7.11  925 |  Indiana St.
 965  Addisen Mastriano         =  +0.89       78  |   +0.54  980 |   +0.35 1120 |   -1.42 1530 |  Detroit Mercy
 966  Erin Condron              =  +0.89      140  |   +0.06 1453 |   +0.82  688 |   -1.10 1501 |  UC San Diego
 967  Loghan Johnson            =  +0.88      115  |   +0.53  988 |   +0.36 1110 |  +13.21  625 |  UNCW
 968  Lara Alonso               =  +0.88      158  |   +0.17 1330 |   +0.71  790 |   +3.60 1158 |  Oregon St.
 969  Carryn Easley             =  +0.88       68  |   +0.31 1188 |   +0.57  915 |  +14.61  566 |  Fordham
 970  Jazzy Wilkerson           =  +0.88      148  |   -0.88 2360 |   +1.76  176 |   +3.74 1151 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Dyani Ananiev             =  +0.87      126  |   +0.11 1403 |   +0.77  745 |   +4.75 1081 |  Portland
 972  Elisha Dykstra            =  +0.87       70  |   +0.04 1472 |   +0.84  681 |   -0.20 1443 |  Lindenwood
 973  Chloe Spreen              =  +0.87       89  |   +0.08 1429 |   +0.79  724 |  +15.11  551 |  Illinois St.
 974  Madison Naro              =  +0.87      182  |   +0.12 1392 |   +0.75  759 |   +6.10  992 |  UC Santa Barbara
 975  Amiyah Reynolds           =  +0.87      117  |   +0.61  931 |   +0.26 1230 |   +0.98 1347 |  UT Arlington
 976  Rebecca Osei-Owusu        =  +0.86      174  |   +1.06  617 |   -0.20 1767 |  -12.71 2230 |  FDU
 977  Maggie Cavanaugh          =  +0.86      237  |   +0.21 1288 |   +0.65  840 |   +7.04  929 |  New Hampshire
 978  Taylor Henderson          =  +0.86      226  |   +1.68  316 |   -0.82 2384 |   +6.01 1000 |  Purdue
 979  Jordan Barnes             =  +0.86       68  |   +0.58  944 |   +0.28 1206 |   +4.80 1077 |  Rider
 980  Arianna Roberson          =  +0.86      115  |   +0.57  955 |   +0.29 1189 |  +17.49  467 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Adriana Robles            =  +0.86      161  |   +0.62  922 |   +0.24 1248 |   +3.22 1181 |  UTSA
 982  Kyndall Hunter            =  +0.86      236  |   +0.40 1103 |   +0.46 1009 |   +7.44  911 |  Purdue
 983  Ivona Djikanovic          =  +0.86      138  |   +1.12  584 |   -0.27 1843 |   +6.06  995 |  St. Bonaventure
 984  Key Roseby                =  +0.86      256  |   +0.99  656 |   -0.13 1694 |   +8.90  822 |  UCF
 985  Blair Baugus              =  +0.86      250  |   -0.59 2066 |   +1.44  286 |   -1.63 1542 |  Middle Tenn.
 986  Taryn Campbell            =  +0.86      169  |   +0.65  896 |   +0.20 1303 |   -2.31 1590 |  Central Conn. St.
 987  Alexis Eberz              =  +0.86      162  |   +1.42  433 |   -0.56 2165 |   +3.20 1182 |  Villanova
 988  Lilli Onnela              =  +0.86      149  |   +0.14 1368 |   +0.71  789 |   +2.41 1224 |  Davidson
 989  Delainey Miller           =  +0.86      172  |   +0.62  913 |   +0.23 1267 |   +5.80 1016 |  Santa Clara
 990  Elisabeth Aegisdottir     =  +0.85      113  |   +0.34 1160 |   +0.51  966 |   -0.71 1475 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Luisa Vydrova             =  +0.85      163  |   -0.22 1682 |   +1.07  519 |   +6.26  977 |  Yale
 992  Nasi Simmons              =  +0.85      109  |   -0.03 1512 |   +0.88  647 |   +1.91 1260 |  Columbia
 993  J'Niya Weaver             =  +0.85      124  |   +1.25  505 |   -0.40 1992 |   -0.01 1430 |  Jacksonville
 994  Harissoum Coulibaly       =  +0.84      131  |   +1.17  559 |   -0.32 1899 |  +16.15  515 |  Tennessee
 995  Khia Miller               =  +0.84      251  |   +0.48 1026 |   +0.36 1114 |   +5.14 1058 |  Georgetown
 996  Emmah McAmis              =  +0.84      177  |   +1.44  426 |   -0.60 2193 |   +8.68  834 |  ETSU
 997  Sinai Douglas             =  +0.84      228  |   +1.26  503 |   -0.42 2017 |   -1.64 1544 |  FGCU
 998  Saroiya Ajomale           =  +0.83      182  |   +0.86  738 |   -0.03 1578 |   +3.97 1129 |  Indiana St.
 999  Gracyn Lovette            =  +0.83      232  |   +0.63  908 |   +0.20 1304 |   +0.94 1356 |  Lehigh
1000  Claire Sheppard           =  +0.83      143  |   +0.42 1081 |   +0.41 1056 |   +1.43 1293 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Summer Yancy              =  +0.83      240  |   +0.44 1062 |   +0.39 1084 |   +4.05 1122 |  George Mason
1002  Ramiah Augurson           =  +0.83      152  |   -0.19 1654 |   +1.02  544 |  +11.14  717 |  Southern Miss.
1003  Jayci Rath                =  +0.83       76  |   -0.61 2091 |   +1.44  290 |  +11.10  722 |  St. Thomas (MN)
1004  Viki Matulevicius         =  +0.83      125  |   +0.42 1082 |   +0.41 1062 |   -0.61 1467 |  Towson
1005  Jailynn Brill             =  +0.83      147  |   +0.26 1239 |   +0.56  921 |   -2.93 1631 |  East Texas A&M
1006  Madison Fitzgibbon        =  +0.83      194  |   +1.07  616 |   -0.24 1815 |   +1.24 1318 |  Milwaukee
1007  Sanaa Tripp               =  +0.82       99  |   +0.50 1010 |   +0.32 1147 |  +16.48  497 |  St. John's (NY)
1008  Adora Nwude               =  +0.82      127  |   +0.27 1229 |   +0.55  936 |  +15.37  540 |  Wake Forest
1009  Sharnecce Currie-Jelks    =  +0.82      234  |   +1.21  526 |   -0.39 1971 |   +6.35  972 |  Murray St.
1010  Emma Schoen               =  +0.82       88  |   +1.07  610 |   -0.26 1835 |  +11.28  711 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Brooklyn Hall             =  +0.82      142  |   +0.75  822 |   +0.06 1462 |   +6.15  988 |  Marquette
1012  Kameryn Dorsey            =  +0.81      169  |   +0.35 1150 |   +0.47 1003 |   +2.62 1215 |  Binghamton
1013  Aubree Hupp               =  +0.81      135  |   -0.12 1599 |   +0.93  606 |   -2.66 1614 |  Canisius
1014  Stella Lockhart           =  +0.81      112  |   +0.55  971 |   +0.26 1229 |   +7.57  905 |  Georgetown
1015  Kyla Bryant               =  +0.81      153  |   +0.65  898 |   +0.16 1358 |   +2.27 1235 |  Ga. Southern
1016  Gerda Raulusaityte        =  +0.81      152  |   +0.79  787 |   +0.01 1520 |   -1.87 1563 |  Arizona
1017  Natalie Wetzel            =  +0.81      128  |   +0.66  890 |   +0.15 1370 |  +18.62  432 |  Miami (FL)
1018  Indiah Hutchinson         =  +0.80       81  |   +0.61  937 |   +0.20 1311 |   +1.57 1279 |  Howard
1019  Lauren Jacobs             =  +0.80       95  |   +0.31 1190 |   +0.49  986 |  +18.43  440 |  Ole Miss
1020  Ashleigh Battle           =  +0.80      146  |   -0.52 1985 |   +1.32  365 |   -8.45 1984 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Liv Collins               =  +0.80       70  |   +0.75  824 |   +0.05 1480 |   +0.03 1423 |  Portland St.
1022  Grace Kingery             =  +0.80      226  |   +0.07 1449 |   +0.73  772 |   -8.57 1987 |  Ball St.
1023  Kya Hurt                  =  +0.80       77  |   +1.54  379 |   -0.75 2321 |  +13.12  631 |  UCF
1024  Mekhia Chase              =  +0.79      146  |   +1.12  588 |   -0.33 1903 |   +7.66  900 |  Fresno St.
1025  Elisa Mevius              =  +0.79      231  |   +0.77  812 |   +0.02 1508 |   +0.67 1374 |  Green Bay
1026  Kyraha Parnell            =  +0.79      102  |   +0.62  923 |   +0.17 1340 |   +9.76  783 |  Furman
1027  Veronaye Charlton         =  +0.79       96  |   +0.20 1307 |   +0.59  893 |   +9.23  804 |  Austin Peay
1028  Olivia Leung              =  +0.78      252  |   +1.05  623 |   -0.27 1842 |   +1.08 1337 |  Dayton
1029  Ava Uhrich                =  +0.78      181  |   +1.19  547 |   -0.40 1988 |   +1.55 1283 |  Southern Utah
1030  Cortney Howell            =  +0.78       87  |   +0.14 1373 |   +0.65  844 |   +4.61 1091 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Amirah Anderson           =  +0.78      224  |   +1.75  294 |   -0.97 2515 |  +19.64  400 |  Alabama
1032  Nia Scott                 =  +0.78      174  |   -0.11 1586 |   +0.89  642 |   +6.66  954 |  Bryant
1033  Adja Kane                 =  +0.78      211  |   +1.04  629 |   -0.26 1833 |  +12.58  655 |  SMU
1034  Sintija Aukštikalnytė     =  +0.78      124  |   +0.80  781 |   -0.02 1565 |  +13.88  600 |  Virginia
1035  Ava Gugliuzza             =  +0.78      179  |   +0.37 1126 |   +0.40 1073 |   +2.14 1244 |  SIUE
1036  Emilia Coleman            =  +0.77      146  |   +0.13 1376 |   +0.64  850 |   -2.33 1591 |  La Salle
1037  Miriley Simon             =  +0.77      159  |   +0.82  764 |   -0.05 1599 |   +1.21 1322 |  North Dakota St.
1038  Sophia Mindermann         =  +0.77      174  |   -0.14 1619 |   +0.91  622 |   -6.64 1874 |  Pacific
1039  Alexandra Cummins         =  +0.77      134  |   +0.74  832 |   +0.03 1506 |   +1.52 1285 |  UC San Diego
1040  Quinn Vice                =  +0.77      179  |   +0.57  951 |   +0.19 1315 |   +0.84 1362 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Macy Spencer              =  +0.76      211  |   +0.26 1247 |   +0.50  974 |   +6.91  940 |  VCU
1042  Michelle Ugwah            =  +0.76      114  |   -0.91 2380 |   +1.66  217 |   +8.08  868 |  Eastern Ky.
1043  Ella Johnson              =  +0.76       99  |   -0.57 2052 |   +1.32  363 |   -3.76 1682 |  Montana St.
1044  Jaidyn Gunter             =  +0.76      103  |   +0.09 1424 |   +0.67  827 |   +5.31 1052 |  Cincinnati
1045  Olivia O'Meally           =  +0.76       84  |   -0.24 1707 |   +1.00  562 |   +8.90  824 |  NJIT
1046  Kam Herring               =  +0.76       73  |   +0.45 1052 |   +0.30 1171 |  +11.13  719 |  Marquette
1047  Dayana Mendes             =  +0.75      115  |   +1.06  620 |   -0.30 1882 |  +22.01  339 |  Miami (FL)
1048  Brooke Wilson             =  +0.75      156  |   -0.28 1741 |   +1.03  535 |   +4.76 1080 |  Army West Point
1049  KaMyra Barber             =  +0.75      131  |   +0.48 1030 |   +0.27 1221 |  +10.96  730 |  North Texas
1050  Faith Walker              =  +0.75      129  |   +1.00  652 |   -0.25 1824 |   -5.22 1782 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Haeli Tart                =  +0.74       76  |   +0.13 1389 |   +0.62  866 |   +8.00  877 |  Southern Ill.
1052  Amber Bullard             =  +0.74      153  |   +0.45 1053 |   +0.29 1187 |   +1.42 1295 |  Cincinnati
1053  Grace Koepke              =  +0.74      113  |   -0.19 1655 |   +0.93  607 |   -3.00 1635 |  American
1054  Brenna Burk               =  +0.74      157  |   +0.50 1011 |   +0.24 1249 |   -4.91 1767 |  Little Rock
1055  Rhian Stokes              =  +0.74       92  |   +0.01 1482 |   +0.73  774 |   +1.01 1342 |  Saint Joseph's
1056  Sienna Dauer              =  +0.73      127  |   -0.13 1607 |   +0.86  663 |  +10.87  736 |  UNCW
1057  Avery Sussex              =  +0.73      234  |   +0.57  958 |   +0.16 1349 |   +2.02 1250 |  UC Davis
1058  Caliyah DeVillasee        =  +0.73      229  |   +0.67  884 |   +0.06 1466 |   +1.17 1327 |  Cincinnati
1059  Ally Hollifield           =  +0.73      155  |   -0.28 1737 |   +1.01  555 |   +9.62  790 |  Western Caro.
1060  Camila De Pool            =  +0.73       70  |   -0.23 1697 |   +0.96  594 |   +2.37 1227 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Reagan Bender             =  +0.72       90  |   +0.07 1447 |   +0.65  841 |  +23.72  293 |  Louisville
1062  Lily Graves               =  +0.72       96  |   -0.08 1562 |   +0.80  704 |   -0.42 1451 |  Southern Ind.
1063  Angelina Hodgens          =  +0.72       94  |   +0.04 1471 |   +0.68  815 |   -8.40 1979 |  Sacred Heart
1064  Jess Ross                 =  +0.72      158  |   +0.50 1013 |   +0.22 1285 |   +0.33 1402 |  Massachusetts
1065  Erica Moon                =  +0.71      261  |   +0.44 1065 |   +0.28 1210 |   +3.92 1131 |  Georgia Tech
1066  Savanna Creal             =  +0.71      179  |   +0.54  974 |   +0.17 1342 |   +2.93 1200 |  Vermont
1067  Anjanae Richardson        =  +0.71      177  |   +0.93  694 |   -0.22 1791 |   +9.08  814 |  Memphis
1068  Osadebamwen Igbinedion Om =  +0.71      122  |   -0.09 1568 |   +0.80  715 |   -6.55 1867 |  Valparaiso
1069  Lucía Martínez López      =  +0.70      136  |   +0.27 1228 |   +0.43 1045 |  +12.09  673 |  Miami (OH)
1070  Filippa Tilliander        =  +0.70       73  |   -0.98 2432 |   +1.68  212 |  +10.69  748 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Asha Nightingale          =  +0.70      109  |   +0.52  995 |   +0.18 1330 |   +7.97  878 |  Davidson
1072  Ericka Huggins            =  +0.70       86  |   +1.26  502 |   -0.56 2162 |   +1.40 1299 |  Northern Colo.
1073  Crislyn Rose              =  +0.70      236  |   +0.80  783 |   -0.10 1652 |   +1.66 1273 |  Arkansas St.
1074  Mimi Thiero               =  +0.69       67  |   +0.28 1219 |   +0.41 1058 |  +21.87  345 |  Maryland
1075  T'yana Todd               =  +0.69      175  |   +0.54  976 |   +0.16 1355 |   +4.37 1103 |  Grand Canyon
1076  JaNyla Bush               =  +0.69      148  |   -0.60 2074 |   +1.29  380 |   +6.39  969 |  Missouri St.
1077  Ritorya Tamilo            =  +0.69      240  |   +0.22 1273 |   +0.47 1005 |   -4.16 1714 |  Hawaii
1078  Yakiya Milton             =  +0.69       70  |   +0.07 1443 |   +0.61  873 |  +17.53  465 |  Clemson
1079  Marisa Frost              =  +0.69      214  |   +1.56  371 |   -0.87 2435 |   -0.48 1460 |  North Dakota St.
1080  Carolina Williams         =  +0.68      180  |   +0.45 1051 |   +0.23 1272 |   +7.57  906 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Aliyah Green              =  +0.68       82  |   +0.34 1152 |   +0.34 1137 |   +1.17 1326 |  North Dakota
1082  Camryn Runner             =  +0.68      212  |   +0.69  861 |   -0.01 1561 |   +7.87  882 |  Colorado St.
1083  Dionna Gray               =  +0.68       91  |   -0.52 1989 |   +1.20  433 |   +2.21 1240 |  Arizona
1084  Alden Yergey              =  +0.68      111  |   +0.62  921 |   +0.06 1468 |   +9.25  802 |  UMBC
1085  Yohana Fami               =  +0.67      107  |   -0.30 1755 |   +0.97  588 |  +16.60  493 |  St. John's (NY)
1086  Nila Giraud               =  +0.67       72  |   -0.32 1785 |   +0.99  567 |   +3.68 1154 |  Siena
1087  Bella Pucci               =  +0.66      281  |   +0.13 1381 |   +0.53  951 |   -0.10 1432 |  Binghamton
1088  Naya Ojukwu               =  +0.66       92  |   +0.54  977 |   +0.12 1404 |  +16.20  514 |  California
1089  Nastja Claessens          =  +0.65      265  |   -0.56 2038 |   +1.21  424 |   +9.13  811 |  Kansas St.
1090  Maggie Taylor             =  +0.65       76  |   +0.43 1068 |   +0.22 1283 |   +0.48 1387 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Lynn Peters               =  +0.65       69  |   +0.63  909 |   +0.02 1516 |   +2.94 1198 |  Liberty
1092  Tessa Towers              =  +0.65      159  |   +0.42 1083 |   +0.23 1268 |   -7.19 1903 |  Ball St.
1093  Jada Williams             =  +0.65       65  |   +0.70  852 |   -0.06 1612 |   +1.19 1325 |  Milwaukee
1094  Lana McCarthy             =  +0.65      116  |   +0.20 1299 |   +0.44 1031 |   +3.88 1138 |  Fairfield
1095  Zaniyah Williams          =  +0.65       72  |   -0.08 1559 |   +0.73  775 |   +7.87  884 |  Auburn
1096  Jeriyah Baines            =  +0.65       83  |   +0.72  842 |   -0.08 1634 |   -3.86 1691 |  East Texas A&M
1097  Alexia Bujold             =  +0.64      210  |   -0.28 1736 |   +0.92  610 |   +0.54 1382 |  UAlbany
1098  Olivia Ostoni             =  +0.64      122  |   +0.43 1066 |   +0.21 1296 |   -0.68 1472 |  La Salle
1099  Allie Ziebell             =  +0.64       90  |   +0.37 1125 |   +0.27 1224 |   +7.44  910 |  UConn
1100  Mia Mancini               =  +0.64      198  |   +0.10 1411 |   +0.54  947 |   +5.88 1008 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Reganne Reardon           =  +0.63      144  |   +0.41 1086 |   +0.22 1281 |   +3.87 1139 |  Army West Point
1102  Caitlyn Kramer            =  +0.63      181  |   +0.62  914 |   +0.01 1526 |   +2.84 1206 |  Brown
1103  Sara Schmerbach           =  +0.63       94  |   +0.59  938 |   +0.04 1495 |   +3.78 1147 |  Santa Clara
1104  Macey Fegan               =  +0.63      230  |   +0.45 1056 |   +0.18 1326 |   -6.62 1871 |  Akron
1105  Fanta Kone                =  +0.63      147  |   -0.30 1757 |   +0.92  611 |   -1.05 1497 |  Sam Houston
1106  Salma Khedr               =  +0.63      202  |   -0.46 1914 |   +1.08  511 |   +7.89  880 |  UIC
1107  Heather Baymon            =  +0.62      150  |   +0.88  728 |   -0.25 1829 |   -1.65 1545 |  Northern Colo.
1108  Nadia Moore               =  +0.62      219  |   +0.68  872 |   -0.06 1620 |   +6.55  961 |  Duquesne
1109  Carletta Bennett          =  +0.61      200  |   +0.17 1338 |   +0.45 1025 |   +0.87 1358 |  Binghamton
1110  Kamie Ellis               =  +0.61       92  |   +0.92  700 |   -0.31 1890 |   +5.57 1031 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Isabella Casey            =  +0.61      185  |   +1.50  396 |   -0.89 2447 |   +5.19 1056 |  Bucknell
1112  Laura Silva               =  +0.61      140  |   -0.62 2098 |   +1.23  420 |   -3.75 1680 |  Winthrop
1113  London Caldwell           =  +0.61      100  |   +0.96  676 |   -0.35 1935 |   -2.41 1600 |  Delaware
1114  Lilah Moore               =  +0.61       70  |   +0.21 1286 |   +0.40 1075 |   +1.25 1317 |  Northern Colo.
1115  Tina Njike                =  +0.60      177  |   +0.30 1198 |   +0.30 1176 |   +8.42  842 |  Penn
1116  Isla Juffermans           =  +0.60      168  |   +0.23 1268 |   +0.37 1098 |   -1.83 1560 |  Col. of Charleston
1117  Haven Joseph              =  +0.60       88  |   -0.55 2024 |   +1.15  465 |   -9.88 2083 |  Oral Roberts
1118  Millie Pearson            =  +0.60       99  |   +0.83  755 |   -0.23 1801 |   -8.84 2004 |  Morehead St.
1119  Jasmine Davis             =  +0.60      153  |   -0.08 1563 |   +0.68  817 |   -7.18 1902 |  Ark.-Pine Bluff
1120  CJ Wilson                 =  +0.60      209  |   +0.86  739 |   -0.26 1837 |   -4.77 1757 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Ariadna Termis            =  +0.60      226  |   +0.12 1394 |   +0.48  998 |   +2.96 1197 |  Georgia Tech
1122  Hila Karsh                =  +0.59       98  |   +0.49 1018 |   +0.10 1423 |   +5.63 1028 |  Xavier
1123  Anja Djukic               =  +0.59      135  |   +0.31 1182 |   +0.28 1208 |   -4.70 1751 |  Coastal Carolina
1124  Stella Sakalas            =  +0.59       88  |   +1.28  498 |   -0.69 2276 |  +19.20  413 |  BYU
1125  Alexis Hess               =  +0.59       76  |   +0.00 1488 |   +0.59  898 |  +13.40  612 |  Sacramento St.
1126  Hillary Dawson            =  +0.59      104  |   +0.57  959 |   +0.02 1511 |  +13.66  604 |  Louisiana Tech
1127  Lydia Ledford             =  +0.59      160  |   -1.32 2668 |   +1.91  136 |   +5.65 1024 |  Chattanooga
1128  Audrey Annee              =  +0.59       77  |   -0.19 1656 |   +0.78  736 |   +7.87  881 |  Army West Point
1129  Tyonna Bailey             =  +0.59      237  |   +0.47 1043 |   +0.12 1409 |   +3.00 1194 |  Saint Louis
1130  Kierra Merchant           =  +0.59      130  |   +0.57  949 |   +0.01 1521 |   +2.38 1226 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Giselle Grant             =  +0.59      120  |   -0.62 2110 |   +1.21  426 |   +0.33 1400 |  Iona
1132  Jessica Ajayi             =  +0.58      134  |   +0.57  948 |   +0.01 1528 |   +8.03  876 |  San Diego
1133  Inieye Oruh               =  +0.58       92  |   -0.14 1613 |   +0.72  787 |   +4.46 1101 |  Seton Hall
1134  Tiara Bellamy             =  +0.58      144  |   +0.23 1269 |   +0.35 1118 |  +10.36  760 |  UMBC
1135  Jada Kendrick             =  +0.58      141  |   -0.59 2068 |   +1.16  455 |   +1.90 1262 |  Howard
1136  Savannah White            =  +0.58      180  |   +0.30 1194 |   +0.27 1220 |   -6.46 1861 |  Penn St.
1137  Madison Ruff              =  +0.57      124  |   -0.44 1898 |   +1.01  551 |   -2.72 1616 |  Winthrop
1138  Jamila Ray                =  +0.57       77  |   +0.29 1211 |   +0.28 1201 |   +0.38 1396 |  Western Ky.
1139  Mia Nicastro              =  +0.57      167  |   +0.18 1324 |   +0.39 1082 |   +1.58 1278 |  Western Ill.
1140  Abby Tuttle               =  +0.57      185  |   +0.79  789 |   -0.22 1786 |   -8.87 2006 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jordyn DeVaughn           =  +0.57      242  |   -0.01 1501 |   +0.58  904 |   +4.55 1097 |  Air Force
1142  A'Maya Holton             =  +0.57      166  |   -0.02 1507 |   +0.59  895 |   -7.86 1943 |  UIW
1143  Claudia Acin              =  +0.57       70  |   +1.30  488 |   -0.73 2312 |   +0.00 1427 |  Liberty
1144  Doyinsola Modesayor Lijir =  +0.57      153  |   +1.29  494 |   -0.72 2305 |  +10.71  746 |  DePaul
1145  Marisa Chapman            =  +0.57      164  |   -0.43 1882 |   +1.00  566 |   +5.32 1051 |  Yale
1146  Tish Blackwood            =  +0.57       84  |   -0.28 1743 |   +0.85  675 |  +10.17  768 |  Austin Peay
1147  Sara Caetano              =  +0.56      167  |   +0.98  664 |   -0.41 2000 |   +5.46 1038 |  Bowling Green
1148  Julia Coleman             =  +0.56      228  |   +1.29  492 |   -0.73 2313 |   +8.17  862 |  UIC
1149  Heidur Karlsdottir        =  +0.56      117  |   +0.76  813 |   -0.20 1775 |   +9.21  807 |  Colorado St.
1150  Kylie Buckley             =  +0.56       88  |   +0.61  936 |   -0.05 1604 |   +6.75  948 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Paulina Hernandez         =  +0.56      102  |   +0.44 1063 |   +0.12 1411 |   +1.56 1280 |  Youngstown St.
1152  Jadeah Marshall           =  +0.55       97  |   +0.01 1485 |   +0.55  934 |   +1.33 1308 |  Buffalo
1153  Deniya Prawl              =  +0.55      101  |   -0.41 1860 |   +0.96  590 |  +22.49  326 |  Louisville
1154  Jaleesa Molina            =  +0.55      139  |   -0.44 1894 |   +0.99  570 |  +10.57  752 |  Syracuse
1155  Mikayla Werner            =  +0.55      103  |   -0.20 1668 |   +0.76  751 |   +7.60  902 |  St. Thomas (MN)
1156  Alyssa Koerkenmeier       =  +0.55      197  |   -0.11 1595 |   +0.66  833 |   +3.23 1180 |  Saint Louis
1157  Reese Zemitis             =  +0.55      234  |   +0.76  821 |   -0.21 1779 |   +4.14 1115 |  Bucknell
1158  Asya Lara Barnes          =  +0.55       71  |   +0.13 1382 |   +0.42 1055 |   -7.52 1927 |  Towson
1159  Brooke McLeod             =  +0.55      188  |   +0.24 1265 |   +0.31 1161 |   +0.31 1404 |  Dayton
1160  Eva Hamlil                =  +0.55      135  |   +0.35 1145 |   +0.20 1310 |   +5.80 1015 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Paige Kohler              =  +0.55      171  |   -0.43 1879 |   +0.97  587 |   +2.10 1245 |  Fairfield
1162  Katie Donovan             =  +0.54      212  |   +0.54  978 |   +0.01 1529 |   +0.85 1361 |  Davidson
1163  Kiara Croskey             =  +0.54      119  |   -0.38 1826 |   +0.92  619 |   +8.26  855 |  Austin Peay
1164  Elyn Bowers               =  +0.54      140  |   +0.76  815 |   -0.22 1789 |   -0.58 1465 |  Eastern Wash.
1165  Hanna Medina Kajevic      =  +0.54       93  |   -1.11 2539 |   +1.65  221 |   +6.51  963 |  Cleveland St.
1166  Ayala Oren                =  +0.54      228  |   +0.63  911 |   -0.09 1647 |   +6.15  987 |  Duquesne
1167  Feryal Defne Atli         =  +0.53      138  |   +0.80  774 |   -0.27 1845 |   +3.79 1145 |  App State
1168  Mya Pauldo                =  +0.53      177  |   -1.03 2478 |   +1.57  243 |  +15.61  532 |  Rutgers
1169  Kya Smith                 =  +0.53      184  |   +0.14 1363 |   +0.39 1088 |   +3.59 1159 |  Army West Point
1170  Karrington Asp            =  +0.53      199  |   +0.30 1201 |   +0.23 1277 |   -0.93 1487 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Maggie Warpus             =  +0.53      120  |   -0.38 1833 |   +0.91  624 |   +3.34 1175 |  Oregon St.
1172  Hayden Hearst             =  +0.53       71  |   +0.55  966 |   -0.02 1570 |  +19.07  417 |  Texas St.
1173  Chloe Oliver              =  +0.52      207  |   +0.52  990 |   +0.00 1538 |   +0.47 1388 |  Cleveland St.
1174  Florence Dallow           =  +0.52      109  |   +0.00 1486 |   +0.52  963 |   +6.33  975 |  Portland
1175  Krystal Arnason           =  +0.52      190  |   -0.43 1887 |   +0.95  599 |   +2.25 1237 |  Idaho St.
1176  Alannah Nerocker          =  +0.52      117  |   -1.25 2631 |   +1.77  173 |   -5.41 1795 |  Bethune-Cookman
1177  Katie Reed                =  +0.52      127  |   +0.30 1200 |   +0.21 1291 |   +9.92  776 |  Murray St.
1178  Kimmie Hicks              =  +0.52       94  |   +0.56  964 |   -0.04 1597 |  +11.99  680 |  UNCW
1179  McKayla Hosley            =  +0.51      129  |   +0.13 1387 |   +0.39 1087 |   -3.07 1642 |  Longwood
1180  Nylah Wilson              =  +0.51      108  |   +0.26 1245 |   +0.26 1236 |   +5.52 1035 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Maya Chocano              =  +0.51       94  |   -0.50 1962 |   +1.02  547 |   +3.75 1150 |  Arkansas St.
1182  Grace Nelson              =  +0.51      109  |   -0.06 1548 |   +0.58  912 |  +14.14  587 |  Illinois St.
1183  Destinee Hooks            =  +0.51      226  |   -0.60 2080 |   +1.11  491 |   +9.03  818 |  Texas Tech
1184  Monajah Ford              =  +0.51      161  |   -0.74 2229 |   +1.25  402 |   -1.49 1535 |  South Carolina St.
1185  Erica King                =  +0.51      114  |   +0.28 1220 |   +0.23 1274 |   +2.54 1216 |  Youngstown St.
1186  Meghan Schultz            =  +0.51      110  |   +0.21 1287 |   +0.30 1173 |   +2.46 1222 |  Green Bay
1187  Julia Corsentino          =  +0.51      138  |   +1.58  363 |   -1.07 2572 |   -1.75 1552 |  Marist
1188  Taylee Chirrick           =  +0.51      136  |   -0.69 2182 |   +1.20  434 |   -4.82 1762 |  Montana St.
1189  Shadasia Brackens         =  +0.51      182  |   +0.47 1042 |   +0.04 1494 |   -0.55 1461 |  Old Dominion
1190  Maya Anderson             =  +0.51       75  |   -0.50 1970 |   +1.01  552 |  +16.80  485 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  E'Marriha Johnson         =  +0.50       93  |   +0.93  695 |   -0.43 2023 |  +10.73  744 |  Louisiana Tech
1192  Camryn Collins            =  +0.50      169  |   +0.18 1321 |   +0.32 1151 |   +1.45 1290 |  Northeastern
1193  Shakara McCline           =  +0.50      138  |   -0.24 1701 |   +0.74  769 |   +6.98  934 |  Southern Ill.
1194  Diann Jackson             =  +0.50      125  |   +0.53  982 |   -0.03 1585 |   -3.62 1667 |  Buffalo
1195  Sophie Hawkinson          =  +0.50      178  |   +0.69  865 |   -0.19 1748 |   -1.33 1521 |  North Dakota St.
1196  Anastasija Veljovic       =  +0.50      157  |   -0.61 2089 |   +1.11  494 |   -1.50 1537 |  Fordham
1197  Lorena Awou               =  +0.50       76  |   +0.42 1078 |   +0.08 1445 |  +28.55  196 |  Baylor
1198  Alyse Aby                 =  +0.50       98  |   +0.66  887 |   -0.16 1726 |   -0.01 1429 |  Eastern Wash.
1199  De'Naya Rippey            =  +0.50      137  |   +0.80  778 |   -0.30 1880 |   +7.86  885 |  Duquesne
1200  Hilary Fuller             =  +0.49      104  |   -0.26 1722 |   +0.75  753 |  +10.51  756 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Elizabeth Abiara          =  +0.49      110  |   +0.61  927 |   -0.12 1681 |  +11.74  687 |  Sacramento St.
1202  Mary Amoateng             =  +0.49      307  |   +0.68  870 |   -0.19 1753 |   +3.32 1177 |  George Mason
1203  Ava Andrews               =  +0.49      168  |   +1.00  647 |   -0.52 2117 |   -4.53 1738 |  Delaware
1204  Avery Wagner              =  +0.49      190  |   +0.20 1305 |   +0.29 1197 |   -0.15 1437 |  Purdue Fort Wayne
1205  SaBreya Monsanto          =  +0.49      105  |   -0.84 2324 |   +1.33  356 |   +8.45  839 |  ETSU
1206  McKenna Murphy            =  +0.48      207  |   +1.13  579 |   -0.65 2244 |   +6.96  935 |  Colorado St.
1207  Samara Morrow             =  +0.48      144  |   +1.51  390 |   -1.03 2547 |  +10.85  738 |  Abilene Christian
1208  Emani Bennett             =  +0.48      236  |   +0.97  665 |   -0.49 2093 |   -5.06 1773 |  Kansas City
1209  Alice Veilleux            =  +0.47      231  |   +0.79  786 |   -0.32 1898 |   -3.99 1704 |  Bradley
1210  Gabby Robinson            =  +0.47       69  |   +0.07 1446 |   +0.40 1071 |   -3.69 1673 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Brooke Walker             =  +0.47       92  |   +0.38 1119 |   +0.09 1432 |  +13.23  622 |  Colorado
1212  Emmy Stout                =  +0.47      114  |   +0.26 1242 |   +0.21 1298 |   -3.00 1634 |  Liberty
1213  Abigail Casper            =  +0.46      126  |   +0.26 1240 |   +0.20 1307 |   -1.91 1565 |  Holy Cross
1214  Greta Ramon               =  +0.46       76  |   -0.13 1604 |   +0.59  897 |   -9.62 2058 |  North Ala.
1215  Jasmyn Lott               =  +0.46      228  |   +0.43 1071 |   +0.03 1505 |   -0.96 1491 |  UNLV
1216  Zuri Ransom               =  +0.46      153  |   -0.91 2381 |   +1.37  325 |   +4.38 1102 |  Western Mich.
1217  Angeliki Ziaka            =  +0.46      212  |   -0.15 1622 |   +0.60  884 |   +1.30 1312 |  UC Davis
1218  Emma Haan                 =  +0.45      248  |   +1.38  448 |   -0.93 2482 |   +1.45 1291 |  Vermont
1219  Reagan Wilson             =  +0.45      112  |   +0.02 1477 |   +0.43 1043 |   +0.79 1367 |  Toledo
1220  Alayna Rocco              =  +0.45       99  |   +0.04 1468 |   +0.41 1059 |   +6.66  953 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Gift Ezekiel              =  +0.45       85  |   -0.23 1698 |   +0.68  818 |  +17.64  462 |  Iowa St.
1222  Chrysta Narcisse          =  +0.45      189  |   -0.50 1968 |   +0.95  597 |   +9.25  801 |  Southern Miss.
1223  Denza Allen               =  +0.45      120  |   -0.11 1591 |   +0.56  926 |   -5.84 1828 |  Valparaiso
1224  Vanessa Sepulveda         =  +0.45      119  |   +0.14 1372 |   +0.31 1159 |   -1.01 1495 |  Old Dominion
1225  Tyana Walker              =  +0.45      169  |   -0.40 1854 |   +0.85  673 |   +5.00 1067 |  Elon
1226  Tierney Kelsey            =  +0.45      154  |   +0.52  989 |   -0.08 1632 |   +9.35  799 |  Memphis
1227  Autumn McCall             =  +0.45       66  |   +0.27 1235 |   +0.18 1331 |   +9.10  812 |  St. Thomas (MN)
1228  Madison Roman             =  +0.44      205  |   -0.00 1490 |   +0.45 1027 |   -0.45 1456 |  UAlbany
1229  Cora Horvath              =  +0.44      160  |   +0.63  907 |   -0.19 1754 |   -4.48 1733 |  East Texas A&M
1230  Ally Timm                 =  +0.44      229  |   +1.47  407 |   -1.03 2551 |  +10.79  741 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jim'Miyah Branton         =  +0.44      103  |   -0.73 2219 |   +1.16  454 |   +8.03  875 |  Austin Peay
1232  Marta Moscarella          =  +0.43       98  |   +0.13 1378 |   +0.30 1172 |   +7.12  923 |  Xavier
1233  Nicole Steiner            =  +0.43      116  |   +0.37 1131 |   +0.07 1457 |   +6.45  964 |  UC Santa Barbara
1234  Morgan Maldonado          =  +0.43      166  |   +0.43 1072 |   +0.00 1539 |   +6.83  942 |  Boise St.
1235  Julia Karpell             =  +0.43       66  |   +0.32 1176 |   +0.11 1418 |   -0.34 1447 |  Rider
1236  Stacy Chovino             =  +0.43      188  |   -0.43 1889 |   +0.86  660 |   +4.57 1095 |  New Mexico St.
1237  Chelsea Bishop            =  +0.43      121  |   +0.68  878 |   -0.24 1818 |   +1.21 1323 |  UT Arlington
1238  Atlee Vanesko             =  +0.43       70  |   -0.06 1535 |   +0.49  993 |  +19.41  406 |  Ohio St.
1239  Imani Lester              =  +0.43      124  |   -0.83 2307 |   +1.26  397 |  +16.34  504 |  Rutgers
1240  Erin Sellers              =  +0.43      108  |   +0.33 1165 |   +0.09 1430 |   +0.45 1390 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Destiny Thomas            =  +0.43       96  |   +1.25  504 |   -0.82 2386 |   +7.84  887 |  Murray St.
1242  Kimora Jenkins            =  +0.43       93  |   +0.64  905 |   -0.21 1780 |   -0.65 1470 |  Mercer
1243  Luna Ueda                 =  +0.42      211  |   +0.03 1474 |   +0.40 1079 |   +6.07  994 |  Eastern Ky.
1244  Miyah Brown               =  +0.42      230  |   +0.54  979 |   -0.11 1672 |   +7.61  901 |  UIC
1245  Caroline Lyles            =  +0.42      150  |   -0.29 1747 |   +0.71  793 |   -8.64 1991 |  Tarleton St.
1246  Izela Arenas              =  +0.42       73  |   -0.31 1774 |   +0.73  771 |  +16.06  519 |  SMU
1247  Laylah Reese              =  +0.42      121  |   +0.07 1445 |   +0.35 1126 |   -2.02 1573 |  Central Ark.
1248  Breauna Ware              =  +0.41      179  |   -0.33 1789 |   +0.74  763 |  +14.07  592 |  Wake Forest
1249  Kendall Carruthers        =  +0.41      170  |   -0.56 2045 |   +0.97  586 |   -1.48 1534 |  Toledo
1250  Jordin Richardson         =  +0.41       92  |   -0.51 1974 |   +0.92  616 |   -6.97 1892 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Brooklynn Renn            =  +0.41      154  |   +0.85  745 |   -0.44 2037 |   +3.92 1132 |  Kansas
1252  Eanae Dagons              =  +0.41      123  |   -0.27 1726 |   +0.68  824 |   +4.04 1125 |  Indiana St.
1253  Soma Okolo                =  +0.41       64  |   +0.58  943 |   -0.17 1736 |  +23.58  297 |  Miami (FL)
1254  Aurora Almón              =  +0.41       95  |   -0.34 1793 |   +0.74  762 |   +9.90  777 |  Florida
1255  Stephie Salumu            =  +0.41      149  |   -0.48 1947 |   +0.89  639 |   -9.44 2043 |  Northwestern St.
1256  Angelina Pelayo           =  +0.41      108  |   -0.14 1621 |   +0.55  935 |   -4.72 1752 |  Wofford
1257  Tamia Watkins             =  +0.40      164  |   +0.52  992 |   -0.12 1674 |   +3.46 1168 |  Elon
1258  Jasia Ross                =  +0.40       67  |   -0.95 2418 |   +1.36  332 |  +10.70  747 |  Austin Peay
1259  Aimee Michel              =  +0.40      221  |   -0.12 1600 |   +0.52  959 |   +4.14 1116 |  New Mexico St.
1260  Yirsy Quéliz              =  +0.40      181  |   -0.60 2076 |   +1.00  564 |   +0.78 1368 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Simone Pelish             =  +0.40      103  |   +0.79  792 |   -0.39 1972 |   +1.96 1255 |  Villanova
1262  Lia Anderson              =  +0.38      116  |   -0.15 1625 |   +0.53  950 |   +1.77 1267 |  Ga. Southern
1263  Aubrie Kierscht           =  +0.38       94  |   -0.90 2376 |   +1.28  384 |   +0.96 1351 |  USC Upstate
1264  Milana Nenadic            =  +0.38       88  |   +0.71  849 |   -0.33 1906 |   +0.96 1350 |  Seattle U
1265  Summah Hanson             =  +0.38      117  |   -0.22 1687 |   +0.60  889 |   +4.14 1117 |  UC Irvine
1266  Angela Carroll            =  +0.38      123  |   +0.34 1161 |   +0.04 1491 |   +2.00 1252 |  Arkansas St.
1267  Desrae Kyles              =  +0.38       86  |   -0.12 1603 |   +0.50  979 |  +10.34  762 |  Ole Miss
1268  Kaitlyn Duhon             =  +0.37      191  |   +0.50 1012 |   -0.13 1691 |   +6.21  983 |  Auburn
1269  Ave Odegard               =  +0.37       71  |   +0.80  780 |   -0.43 2021 |   +1.04 1339 |  Saint Mary's (CA)
1270  Maria Burliga             =  +0.37      152  |   -0.65 2137 |   +1.01  550 |   +8.27  854 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Sydney Huber              =  +0.37      190  |   +1.96  229 |   -1.59 2820 |   +6.44  966 |  Murray St.
1272  Taliyah Parker            =  +0.36       89  |   -0.39 1836 |   +0.75  758 |   +6.44  965 |  Florida
1273  Grace O'Sullivan          =  +0.36      208  |   +1.20  530 |   -0.84 2411 |   +3.44 1169 |  Princeton
1274  Addie Biel                =  +0.36       92  |   +0.79  788 |   -0.43 2033 |   +6.04  998 |  App State
1275  Jayla Constant            =  +0.36      208  |   +0.32 1177 |   +0.04 1496 |   -1.97 1567 |  UNLV
1276  Johanna Flores            =  +0.36      151  |   +0.34 1158 |   +0.01 1519 |   -4.07 1709 |  Iona
1277  Amit Arieli               =  +0.36      122  |   +0.93  691 |   -0.58 2173 |   -4.54 1740 |  Campbell
1278  Amiyah Buchanan           =  +0.35      118  |   +0.98  660 |   -0.63 2223 |   -4.73 1753 |  Southern Ind.
1279  Maddy Potts               =  +0.35       77  |   -0.56 2039 |   +0.91  626 |   -3.33 1652 |  Saint Joseph's
1280  Ari Woodard               =  +0.35      162  |   +1.33  474 |   -0.98 2519 |   +3.11 1190 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Caitlin Staley            =  +0.35      103  |   +0.97  671 |   -0.62 2210 |  +25.74  251 |  Alabama
1282  Raiane Dos Santos         =  +0.35      106  |   +0.18 1323 |   +0.17 1345 |   +5.65 1026 |  Stony Brook
1283  Julia Leach               =  +0.35      148  |   -1.08 2518 |   +1.43  295 |   +3.40 1173 |  Air Force
1284  Amanda Ajobiewe           =  +0.35      197  |   -0.02 1509 |   +0.37 1099 |   +3.64 1156 |  Georgetown
1285  Adrianna Gonzalez         =  +0.35      213  |   +0.81  767 |   -0.47 2063 |   -0.93 1488 |  Iona
1286  Tali Fa'i                 =  +0.35       91  |   +0.11 1405 |   +0.24 1250 |  +10.42  758 |  Sacramento St.
1287  Jasmynne Gibson           =  +0.34      188  |   +0.78  798 |   -0.43 2034 |   +8.15  864 |  UCF
1288  Talayah Walker            =  +0.34      258  |   +0.61  935 |   -0.26 1841 |   +2.92 1201 |  Georgia Tech
1289  Grace Booth               =  +0.34      180  |   -0.06 1537 |   +0.40 1078 |   -3.05 1639 |  USC Upstate
1290  Rory Conboy               =  +0.34       72  |   -0.17 1639 |   +0.51  968 |   +1.11 1332 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Drew Jordon               =  +0.34      106  |   -0.75 2237 |   +1.08  516 |   -2.38 1598 |  New Mexico
1292  Joanie Quinn              =  +0.33      180  |   +0.48 1027 |   -0.15 1713 |   -5.07 1775 |  La Salle
1293  Hannah Kohn               =  +0.33      233  |   +0.38 1115 |   -0.05 1607 |   +4.28 1107 |  South Fla.
1294  Stephanie Okechukwu       =  +0.33      136  |   -0.76 2250 |   +1.09  510 |  +11.26  712 |  Texas Tech
1295  Mya Wardle                =  +0.33      269  |   -0.69 2178 |   +1.01  549 |   -3.98 1702 |  Bradley
1296  Olivia McGhee             =  +0.33       98  |   -0.69 2187 |   +1.02  545 |  +13.51  608 |  Virginia
1297  Hailee Swain              =  +0.32      320  |   +0.16 1345 |   +0.16 1350 |   -3.98 1701 |  Stanford
1298  Mackenzie Wright-Rawls    =  +0.32      156  |   -0.70 2190 |   +1.02  546 |   +6.10  990 |  NJIT
1299  Mackenzie Shivers         =  +0.32       82  |   +0.10 1409 |   +0.22 1284 |   +7.02  932 |  Oregon St.
1300  Xiao Zhang                =  +0.32       98  |   +0.41 1088 |   -0.09 1648 |  +16.46  498 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Amelia Pfeiffer           =  +0.32       72  |   +0.24 1264 |   +0.08 1447 |   +0.65 1376 |  Tennessee Tech
1302  Audrey Shindelar          =  +0.31      176  |   +0.70  858 |   -0.38 1965 |   -0.92 1486 |  South Dakota St.
1303  Madisyn Jordan            =  +0.31       75  |   -0.13 1606 |   +0.44 1035 |  +15.02  553 |  Wake Forest
1304  Cail Jahnke               =  +0.31       71  |   +0.11 1406 |   +0.21 1295 |  +14.72  565 |  Colorado
1305  Olivia Olson              =  +0.31      179  |   +0.16 1350 |   +0.15 1362 |   -1.25 1513 |  Marshall
1306  Aicha Bah                 =  +0.31      125  |   +0.07 1440 |   +0.23 1262 |   -4.73 1754 |  Washington St.
1307  Lexi Blue                 =  +0.31      215  |   +0.90  716 |   -0.59 2191 |   +2.98 1196 |  Northwestern
1308  Elle Blatchford           =  +0.31      152  |   +0.17 1341 |   +0.14 1377 |   +0.71 1372 |  North Florida
1309  Abbey Vallance            =  +0.31       70  |   -1.03 2473 |   +1.34  343 |   +6.17  986 |  St. Thomas (MN)
1310  Chloe Vasquez             =  +0.30      224  |   +0.11 1399 |   +0.19 1316 |   -2.26 1586 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Madison Austin            =  +0.30       86  |   +0.51  998 |   -0.21 1781 |  +12.10  672 |  Illinois St.
1312  Avery Mier                =  +0.30       77  |   -0.47 1924 |   +0.77  743 |   -2.41 1601 |  Central Ark.
1313  NYA.ROBERTSON             =  +0.30       68  |   +0.13 1385 |   +0.17 1339 |  +13.65  605 |  Tennessee
1314  Sophie Sene               =  +0.30       91  |   -0.42 1873 |   +0.72  783 |   +7.53  907 |  Colorado St.
1315  Kaemyn Bekemeier          =  +0.30      224  |   -0.49 1954 |   +0.79  716 |   +5.37 1045 |  Missouri St.
1316  Nevaeh Lucious            =  +0.30      135  |   -0.51 1979 |   +0.81  695 |   +5.00 1066 |  Missouri St.
1317  Jayla McClinton           =  +0.30       86  |   +0.57  950 |   -0.27 1849 |   -0.40 1449 |  SIUE
1318  Cate MacDonald            =  +0.30      113  |   +0.22 1277 |   +0.08 1444 |   +5.00 1068 |  Dartmouth
1319  Johlana Tatum             =  +0.30      101  |   -0.21 1671 |   +0.50  973 |   -4.44 1730 |  Grambling
1320  Kirstine Munk             =  +0.30      160  |   -0.04 1519 |   +0.33 1141 |   -7.95 1951 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Isabel Joao               =  +0.30      204  |   -0.37 1816 |   +0.66  835 |   +8.17  861 |  UTEP
1322  Alexis Leyva              =  +0.29      201  |   +0.22 1283 |   +0.08 1448 |   -5.57 1808 |  Wichita St.
1323  Yana Karamfilova          =  +0.29      129  |   -0.41 1857 |   +0.70  803 |   -7.93 1950 |  Pacific
1324  Kayla Washington          =  +0.29       78  |   +0.82  760 |   -0.53 2134 |   -5.11 1776 |  Longwood
1325  Jelena Bulajic            =  +0.29      239  |   +0.74  837 |   -0.45 2043 |   +5.35 1047 |  Purdue
1326  Grace Galbavy             =  +0.29      143  |   -1.05 2489 |   +1.34  348 |  +12.71  649 |  Wake Forest
1327  Mia James                 =  +0.29      169  |   +0.24 1259 |   +0.05 1482 |   -3.61 1666 |  Col. of Charleston
1328  Kayleigh Heckel           =  +0.29       84  |   -0.36 1815 |   +0.65  845 |   +2.51 1218 |  UConn
1329  Alli Zajac                =  +0.29       76  |   +0.81  770 |   -0.52 2126 |  -15.32 2371 |  Eastern Mich.
1330  Peyton Bradley            =  +0.29      100  |   -0.14 1620 |   +0.43 1041 |   -2.64 1611 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Makiah Asidanya           =  +0.28       92  |   -0.77 2258 |   +1.05  527 |   +2.35 1230 |  UC Irvine
1332  Justice Tramble           =  +0.28      138  |   +0.57  957 |   -0.29 1866 |   +1.08 1336 |  Northeastern
1333  Cha Gardner               =  +0.28       73  |   -0.21 1673 |   +0.49  990 |   -7.23 1909 |  SFA
1334  Trinity Rowe              =  +0.28      167  |   +0.79  790 |   -0.51 2108 |   -0.73 1477 |  Western Ky.
1335  Jade Jones                =  +0.28      189  |   -0.51 1975 |   +0.78  730 |   +1.11 1331 |  Cincinnati
1336  Jada Hunter               =  +0.27      120  |   -0.93 2406 |   +1.21  425 |   +3.66 1155 |  Fresno St.
1337  Jing Xuan Zheng           =  +0.27      204  |   -0.44 1895 |   +0.71  794 |   -9.75 2071 |  Tennessee St.
1338  Kamille Brown             =  +0.27      140  |   +0.58  942 |   -0.31 1895 |   -1.67 1548 |  Western Ky.
1339  Megan Hollingsworth       =  +0.27      236  |   -0.66 2147 |   +0.92  614 |   +3.54 1163 |  Boston College
1340  Caylee Simpson            =  +0.26      115  |   -0.62 2099 |   +0.88  651 |  -11.87 2189 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Caia Rose                 =  +0.26      139  |   -0.02 1510 |   +0.29 1194 |  +11.79  685 |  Wisconsin
1342  Alayna Kraus              =  +0.26      135  |   +0.06 1456 |   +0.20 1308 |   +4.99 1069 |  San Diego St.
1343  Anna Kunzwiler            =  +0.26      150  |   -0.07 1554 |   +0.33 1143 |   +5.25 1055 |  Bucknell
1344  Sierra Carson             =  +0.26      108  |   -0.84 2314 |   +1.09  507 |   +4.59 1093 |  Dartmouth
1345  Ava Persichetti           =  +0.26      240  |   +1.19  542 |   -0.93 2484 |   +6.35  973 |  Richmond
1346  Peyton Hoblock            =  +0.26       73  |   -0.05 1530 |   +0.31 1166 |   +6.08  993 |  Dartmouth
1347  ZaRihanna Rudolph         =  +0.26      131  |   +1.00  649 |   -0.75 2324 |   -3.06 1641 |  Jacksonville
1348  Daisia Mitchell           =  +0.26      174  |   -0.76 2249 |   +1.01  553 |   +2.78 1207 |  App State
1349  Ally Pape                 =  +0.25      107  |   -0.24 1704 |   +0.49  987 |   -2.82 1622 |  Cornell
1350  Kobi Barnes               =  +0.25      121  |   +1.17  554 |   -0.92 2477 |   +1.65 1274 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Janie Bachmann            =  +0.25      192  |   -0.61 2088 |   +0.86  667 |   -4.64 1745 |  Holy Cross
1352  Erica Carr                =  +0.25      136  |   -0.05 1529 |   +0.29 1184 |  -10.07 2100 |  Northwestern St.
1353  CJ Latta                  =  +0.24      115  |   +0.70  859 |   -0.45 2046 |   +6.60  956 |  Boise St.
1354  Lamiracle Lebon           =  +0.24      120  |   -0.22 1680 |   +0.46 1012 |   -7.95 1952 |  Pacific
1355  Madison Howard            =  +0.24      119  |   +0.06 1452 |   +0.18 1334 |   +8.73  830 |  Syracuse
1356  Mackenzie Pettinelli      =  +0.24      114  |   +0.53  986 |   -0.29 1868 |   +4.65 1088 |  St. Bonaventure
1357  Keiara Curtis             =  +0.24      100  |   +0.34 1155 |   -0.11 1665 |   -2.45 1602 |  New Mexico
1358  Madison Lepley            =  +0.23      123  |   +0.09 1422 |   +0.14 1374 |   -2.11 1579 |  Purdue Fort Wayne
1359  Izzy McPherson            =  +0.23      222  |   -0.26 1717 |   +0.49  988 |   +3.71 1152 |  Chattanooga
1360  Jestiny Dixon             =  +0.23       98  |   -0.47 1925 |   +0.70  797 |  -20.43 2627 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kyndal Graham             =  +0.23      100  |   -0.32 1776 |   +0.55  938 |   +9.22  806 |  North Texas
1362  Olivia Medford            =  +0.23      149  |   -0.37 1823 |   +0.60  881 |   -8.44 1983 |  Tarleton St.
1363  Jocelyn Tate              =  +0.23       91  |   -0.26 1720 |   +0.48  995 |  -20.11 2610 |  Southern U.
1364  Maxine Sutisna            =  +0.22       76  |   +1.05  622 |   -0.83 2391 |   -2.15 1582 |  Cal St. Fullerton
1365  Cate Carlson              =  +0.22      134  |   +0.43 1076 |   -0.20 1772 |   -7.34 1916 |  Radford
1366  Keira Hudson              =  +0.22      139  |   -0.73 2220 |   +0.95  598 |   -2.85 1625 |  USC Upstate
1367  Sofia Munoz               =  +0.22      100  |   +0.95  681 |   -0.73 2310 |   +8.76  829 |  Georgia Tech
1368  MADDIE.LEACH              =  +0.22      119  |   -0.28 1744 |   +0.51  972 |   +7.09  926 |  James Madison
1369  Kaiya Rain Tucker         =  +0.22      234  |   -0.05 1525 |   +0.26 1226 |   -0.19 1441 |  Siena
1370  Bailey Barnhard           =  +0.21      227  |   +0.20 1306 |   +0.01 1518 |   +3.16 1186 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Mackenzie Chatfield       =  +0.21      223  |   +0.82  762 |   -0.61 2201 |   -5.74 1822 |  Washington St.
1372  Dorja Zaja                =  +0.21       74  |   -0.12 1598 |   +0.33 1142 |  +10.65  751 |  Wisconsin
1373  Mahli Abdouch             =  +0.21      210  |   +0.77  803 |   -0.56 2161 |   -1.53 1539 |  South Dakota St.
1374  Dora Kastl                =  +0.21       95  |   +0.21 1295 |   -0.00 1541 |   +5.07 1062 |  Yale
1375  Lizzie Holder             =  +0.20      115  |   +0.00 1489 |   +0.20 1306 |   -5.81 1826 |  Navy
1376  Ni'Kiah Chesterfield      =  +0.20      119  |   +0.62  926 |   -0.42 2002 |   +2.03 1248 |  Marshall
1377  Aminata Sowe              =  +0.20      205  |   -0.08 1564 |   +0.28 1200 |   -0.11 1433 |  Louisiana
1378  Laniah Davis              =  +0.20       95  |   -0.25 1709 |   +0.45 1028 |   -2.28 1588 |  NIU
1379  Natalie Ramsey            =  +0.20       67  |   -0.25 1710 |   +0.45 1029 |   +4.87 1074 |  South Dakota
1380  Maeve McErlane            =  +0.19       75  |   +0.21 1290 |   -0.02 1564 |  +11.82  684 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Peyton White              =  +0.19       91  |   -0.49 1952 |   +0.68  811 |   -4.52 1737 |  Towson
1382  Nyla McFadden             =  +0.19      189  |   +0.11 1404 |   +0.08 1439 |   +7.30  913 |  UCF
1383  Peris Smith               =  +0.19      101  |   -0.26 1725 |   +0.46 1015 |   -5.75 1823 |  Campbell
1384  Julia Wilson              =  +0.19       85  |   +0.75  828 |   -0.56 2158 |   +3.75 1149 |  Gonzaga
1385  Takeira Ramey             =  +0.19       82  |   +0.07 1448 |   +0.12 1403 |   -1.74 1551 |  Loyola Maryland
1386  Karolina Padilla          =  +0.19       78  |   -0.40 1850 |   +0.59  894 |  -15.12 2355 |  Denver
1387  Hannah Coons              =  +0.19      102  |   +1.48  403 |   -1.29 2714 |  -10.61 2121 |  Oral Roberts
1388  Torri James               =  +0.19      130  |   +0.91  711 |   -0.72 2302 |   -1.23 1510 |  Western Ky.
1389  Braxcynn Baker            =  +0.19      216  |   -0.23 1696 |   +0.42 1052 |   +4.19 1110 |  Southern Ill.
1390  AVERY.HURST               =  +0.19      171  |   +0.72  847 |   -0.53 2131 |   -9.39 2039 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Sienna Papanastasiou-Thom =  +0.19      212  |   +1.23  517 |   -1.05 2554 |   +1.12 1330 |  Vermont
1392  Chauncey Andersen         =  +0.18      124  |   -0.10 1582 |   +0.28 1203 |   +5.13 1060 |  UC Santa Barbara
1393  Keandra Koorits           =  +0.18      113  |   +0.46 1046 |   -0.28 1861 |   -0.79 1480 |  Pepperdine
1394  Ada Toribio               =  +0.18      216  |   +0.27 1234 |   -0.09 1646 |   +5.54 1034 |  VCU
1395  Francie Morris            =  +0.18      150  |   -0.63 2115 |   +0.80  705 |  -12.43 2214 |  Samford
1396  Ashley Garner             =  +0.18      109  |   -0.70 2199 |   +0.88  649 |   -3.13 1645 |  UAB
1397  Maliyah Meeks             =  +0.18       98  |   -0.39 1841 |   +0.57  917 |   -9.28 2030 |  Troy
1398  Mearah Whitehead          =  +0.18      215  |   +0.56  962 |   -0.38 1966 |   -8.97 2011 |  Wofford
1399  Zoe Stewart               =  +0.18      262  |   +0.43 1073 |   -0.25 1827 |   -1.92 1566 |  Howard
1400  Payton Rechlicz           =  +0.17      224  |   +0.13 1390 |   +0.05 1484 |   -1.63 1541 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Madeline Leach            =  +0.17       66  |   -0.54 2016 |   +0.71  791 |   +1.68 1272 |  James Madison
1402  Ja'naya Meyers            =  +0.17      110  |   +0.08 1435 |   +0.09 1436 |  -18.44 2536 |  Morgan St.
1403  Blayke Brackens           =  +0.16       96  |   -0.24 1705 |   +0.41 1066 |   -6.06 1841 |  East Texas A&M
1404  Hope Counts               =  +0.16      125  |   +0.05 1463 |   +0.12 1412 |   -7.03 1897 |  Lipscomb
1405  Believe Tshibangu         =  +0.16      117  |   +0.32 1175 |   -0.16 1730 |  -11.54 2167 |  Eastern Mich.
1406  Emma Zuniga               =  +0.16      181  |   +0.99  654 |   -0.83 2394 |   -7.49 1924 |  Portland St.
1407  Madison Carlton           =  +0.16      110  |   +0.36 1140 |   -0.20 1765 |  +16.40  503 |  Houston
1408  Jazmyne Jackson           =  +0.16      183  |   +0.61  929 |   -0.46 2051 |   -1.25 1512 |  Louisiana
1409  Olivia Rodrigues          =  +0.16      138  |   +0.02 1476 |   +0.13 1392 |   -1.06 1498 |  Providence
1410  Lev Feiman                =  +0.16      164  |   +0.58  945 |   -0.42 2016 |   +1.48 1287 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Saniya Jackson            =  +0.16      154  |   +1.10  598 |   -0.95 2496 |  -13.69 2280 |  Troy
1412  Brianna Byars             =  +0.16      292  |   +0.93  699 |   -0.77 2333 |   +1.35 1304 |  Georgetown
1413  Maya Linton               =  +0.15       78  |   +0.39 1111 |   -0.23 1806 |   +2.00 1253 |  UTSA
1414  Heloisa Carrera           =  +0.15      148  |   -0.45 1910 |   +0.60  882 |  +16.06  518 |  Arizona St.
1415  Mary Copple               =  +0.15       72  |   -0.80 2287 |   +0.95  601 |   -5.36 1792 |  Canisius
1416  Ana Pinheiro              =  +0.15      115  |   +0.48 1028 |   -0.33 1913 |   +0.66 1375 |  Idaho
1417  Grace Foster              =  +0.15      161  |   +0.19 1316 |   -0.04 1596 |   +6.01 1002 |  Boise St.
1418  Jasmine Timmerson         =  +0.15      104  |   -0.49 1951 |   +0.64  849 |   +6.01 1001 |  Davidson
1419  Ellie Richardson          =  +0.15      131  |   -0.27 1731 |   +0.42 1051 |   +8.14  866 |  Western Caro.
1420  Kiyoko Proctor            =  +0.15      183  |   +0.07 1450 |   +0.08 1442 |   -0.42 1452 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Valerie Norwood           =  +0.14       88  |   -0.22 1685 |   +0.36 1105 |   -2.82 1624 |  New Mexico
1422  Dany Diaz                 =  +0.14      104  |   -0.46 1921 |   +0.61  876 |   -0.60 1466 |  Siena
1423  Mahogany Chandler-Roberts =  +0.14      345  |   +0.76  817 |   -0.62 2213 |   +6.02  999 |  UCF
1424  Savannah Stricker         =  +0.14      111  |   +0.01 1481 |   +0.13 1395 |   -1.86 1562 |  New Mexico
1425  Taliah Cornish            =  +0.14       67  |   -0.22 1683 |   +0.36 1113 |   +1.20 1324 |  Charlotte
1426  Jorynn Ross               =  +0.14       93  |   +0.14 1371 |   -0.00 1542 |  +15.97  521 |  Houston
1427  Izzy Adams                =  +0.13      164  |   -0.21 1669 |   +0.34 1131 |   +4.60 1092 |  Bryant
1428  Trynce Taylor             =  +0.13      136  |   -0.91 2382 |   +1.04  530 |   +5.40 1041 |  James Madison
1429  Carol Silva               =  +0.13      183  |   -0.20 1665 |   +0.33 1144 |   +4.98 1070 |  Bowling Green
1430  Laine McGurk              =  +0.13      222  |   -0.18 1648 |   +0.31 1163 |   -1.36 1524 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Zeryhia Aokuso            =  +0.13      170  |   +0.20 1297 |   -0.08 1629 |   +2.32 1233 |  Gonzaga
1432  Ruke Ogbevire             =  +0.13       65  |   +0.36 1135 |   -0.23 1803 |   -1.35 1523 |  Sam Houston
1433  Giana Hoddinott           =  +0.13      151  |   -0.50 1961 |   +0.63  856 |   -1.23 1511 |  Rider
1434  Gia Vukona                =  +0.13       83  |   -0.68 2169 |   +0.81  703 |   -2.50 1604 |  Idaho St.
1435  Talasia Thomas            =  +0.12      128  |   +0.49 1024 |   -0.37 1950 |   -6.02 1839 |  Kansas City
1436  Akeelah Lafleur           =  +0.11       75  |   -0.79 2284 |   +0.91  627 |   -4.47 1732 |  Towson
1437  Joniyah Bland-Fitzpatrick =  +0.11      162  |   -0.30 1756 |   +0.41 1065 |   +4.66 1087 |  Bowling Green
1438  Jaeda Murphy              =  +0.11      186  |   +0.13 1383 |   -0.02 1567 |   -1.31 1517 |  Milwaukee
1439  Anna Wypych               =  +0.11       70  |   -0.52 1987 |   +0.63  858 |  +18.83  422 |  Michigan St.
1440  Karis Thomas              =  +0.11      164  |   +0.10 1416 |   +0.01 1524 |   -1.64 1543 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Aaliyah Blanchard         =  +0.11      196  |   -0.75 2241 |   +0.85  668 |   -4.45 1731 |  Middle Tenn.
1442  Danae Powell              =  +0.10      162  |   -1.26 2634 |   +1.36  330 |   +8.96  820 |  LMU (CA)
1443  Gabby White               =  +0.10      133  |   +0.51 1001 |   -0.41 1998 |   +7.12  922 |  North Carolina
1444  Cherie Spencer            =  +0.10      159  |   +0.13 1379 |   -0.03 1584 |   +8.30  850 |  North Texas
1445  Ashleigh Connor           =  +0.10      192  |   +0.13 1375 |   -0.03 1588 |  +15.52  536 |  Iowa St.
1446  Payton Muma               =  +0.10      144  |   +0.69  864 |   -0.59 2187 |   -6.69 1877 |  Wyoming
1447  Shanaii Gamble            =  +0.10      117  |   -0.53 1998 |   +0.63  857 |  -10.90 2139 |  Coppin St.
1448  Molly Mescall             =  +0.10       93  |   -0.77 2261 |   +0.87  658 |   -4.82 1763 |  Canisius
1449  Ilse de Vries             =  +0.10      123  |   -0.11 1588 |   +0.20 1301 |   -4.09 1710 |  Stanford
1450  Sydney-James Desroches    =  +0.09      148  |   -0.70 2197 |   +0.79  717 |   +6.81  944 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Caitlin Frost             =  +0.09      125  |   -0.22 1689 |   +0.31 1158 |   +6.18  985 |  Stony Brook
1452  Kenleigh Woods            =  +0.09      208  |   -0.85 2335 |   +0.94  602 |   +4.57 1096 |  Eastern Ky.
1453  E'Zaria Adams             =  +0.09      116  |   +0.36 1139 |   -0.27 1846 |   -1.67 1547 |  IU Indy
1454  Marta Forsline            =  +0.08      195  |   +0.43 1074 |   -0.34 1925 |   +0.40 1394 |  UC Davis
1455  Rayne Wright              =  +0.08      131  |   +1.56  368 |   -1.48 2780 |   +4.17 1113 |  Richmond
1456  Diamond Watters           =  +0.08      118  |   +0.12 1393 |   -0.04 1593 |   -5.17 1778 |  Towson
1457  Dakota Nap                =  +0.08       85  |   -0.06 1552 |   +0.14 1375 |   +3.80 1144 |  Weber St.
1458  Tessa Grady               =  +0.08      144  |   +1.24  510 |   -1.16 2641 |   -8.14 1964 |  Coastal Carolina
1459  Nevaeh Caffey             =  +0.08      292  |   +0.90  718 |   -0.82 2372 |   +8.38  845 |  Missouri
1460  Alena Fusetti             =  +0.08      143  |   -0.06 1539 |   +0.13 1390 |   -5.43 1798 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Jayla Williams            =  +0.07       79  |   -1.00 2448 |   +1.08  517 |   +1.45 1289 |  Creighton
1462  Eleecia Carter            =  +0.07       90  |   +0.18 1326 |   -0.10 1655 |   -2.75 1618 |  UAB
1463  Clara Koulibaly           =  +0.07       92  |   +0.69  860 |   -0.62 2216 |   -5.63 1813 |  Wichita St.
1464  Shay Shippen              =  +0.07       85  |   +0.59  939 |   -0.52 2125 |  -12.26 2205 |  Montana
1465  Alyvia McCorkle           =  +0.07      124  |   +0.09 1420 |   -0.03 1577 |  +16.24  513 |  Houston
1466  Gina Nikola Pirjak        =  +0.07      152  |   -0.65 2143 |   +0.72  785 |  +12.48  660 |  Tulsa
1467  Jasmine Mckay             =  +0.06      162  |   -0.43 1885 |   +0.50  982 |  -10.86 2137 |  New Haven
1468  Kennedy Henry             =  +0.06      256  |   +1.34  464 |   -1.28 2703 |   -3.13 1647 |  Villanova
1469  Xamiya Walton             =  +0.06       95  |   +0.11 1400 |   -0.05 1600 |   +2.21 1238 |  Northwestern
1470  Rylie Hite                =  +0.06       91  |   +0.68  875 |   -0.62 2218 |   -6.18 1848 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Helena Danielewicz        =  +0.06      141  |   +0.55  970 |   -0.49 2094 |  +10.84  740 |  Wake Forest
1472  Alana Rouser              =  +0.06      125  |   +0.29 1204 |   -0.24 1812 |   -2.90 1630 |  Charlotte
1473  Jordan Thomas             =  +0.05      127  |   +0.33 1168 |   -0.27 1851 |  +11.09  723 |  Georgia
1474  Kyra Bruyndoncx           =  +0.05      184  |   +0.47 1040 |   -0.42 2009 |   +0.08 1417 |  Davidson
1475  Sa'Mahn Johnson           =  +0.05      140  |   +0.91  710 |   -0.86 2420 |   -3.75 1681 |  NIU
1476  Chloe Dix                 =  +0.05       98  |   -0.01 1496 |   +0.06 1467 |   -5.67 1816 |  Columbia
1477  D'Myjah Bolds             =  +0.05      214  |   +0.61  934 |   -0.55 2154 |   +1.71 1269 |  Saint Louis
1478  Sania Richardson          =  +0.05      208  |   -0.87 2346 |   +0.92  617 |   +5.59 1029 |  Auburn
1479  Aubrey Hishaw             =  +0.05      152  |   +0.16 1346 |   -0.11 1667 |  -11.68 2178 |  Oral Roberts
1480  Sarah Deng                =  +0.05      144  |   -0.79 2281 |   +0.84  679 |   +7.52  908 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Juliana Rodger            =  +0.05       99  |   +1.27  501 |   -1.22 2675 |   -5.65 1814 |  Morehead St.
1482  Ava Raymond               =  +0.05      155  |   +0.19 1315 |   -0.14 1709 |   +1.28 1315 |  UT Arlington
1483  Eleonora Villa            =  +0.05      235  |   -0.44 1903 |   +0.49  989 |   -6.74 1886 |  Washington St.
1484  Kayla Lorenz              =  +0.04      162  |   +0.16 1343 |   -0.12 1676 |   -9.03 2016 |  San Jose St.
1485  Sophi Hutchison           =  +0.04       78  |   -1.00 2446 |   +1.04  531 |   -3.10 1643 |  La Salle
1486  Cori Allen                =  +0.04      113  |   +0.45 1054 |   -0.41 1994 |   -4.36 1726 |  Dayton
1487  Melissa Odom              =  +0.04       64  |   +0.51  999 |   -0.47 2073 |  +15.60  533 |  Florida St.
1488  Cloe Vecina               =  +0.04      199  |   +0.20 1300 |   -0.17 1732 |   +3.14 1188 |  Yale
1489  Makenzie Luehring         =  +0.04      163  |   +0.86  741 |   -0.82 2381 |   -9.81 2075 |  Oakland
1490  Bailey Flavell            =  +0.03      280  |   -0.15 1628 |   +0.19 1321 |   -5.44 1799 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Norah Gessert             =  +0.03      113  |   -0.20 1663 |   +0.23 1270 |   +1.56 1281 |  Creighton
1492  Claudia Clement Marsan    =  +0.03       70  |   +0.15 1352 |   -0.12 1680 |   -2.36 1594 |  Marist
1493  Sadie Sin                 =  +0.03      164  |   +0.57  960 |   -0.53 2135 |   +0.01 1426 |  UC San Diego
1494  McKenna Johnson           =  +0.03      166  |   +0.96  679 |   -0.92 2479 |   -1.19 1509 |  Green Bay
1495  Micah O'Dell              =  +0.03      196  |   -1.09 2525 |   +1.12  485 |   -1.14 1505 |  Mercer
1496  Seleh Harmon              =  +0.03      154  |   +0.51 1003 |   -0.48 2081 |   -0.71 1476 |  Pepperdine
1497  Madyson Elliott           =  +0.02       66  |   +0.07 1444 |   -0.05 1603 |   -4.27 1720 |  Kennesaw St.
1498  Sarah Miller              =  +0.02      115  |   -0.69 2186 |   +0.71  788 |   +1.37 1302 |  UC Irvine
1499  Amber Scalia              =  +0.02      164  |   -0.56 2050 |   +0.59  899 |   +9.07  815 |  Miami (OH)
1500  Camryn O'Neil             =  +0.02      126  |   -0.14 1615 |   +0.16 1353 |  -12.29 2209 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Kendal Brueggen           =  +0.02      127  |   +0.15 1361 |   -0.12 1683 |   +3.34 1176 |  Missouri St.
1502  Grace Minihane            =  +0.02       70  |   +0.17 1339 |   -0.15 1710 |   -6.70 1880 |  Navy
1503  Ashlyn Rean               =  +0.02      122  |   +0.08 1433 |   -0.06 1619 |   +4.58 1094 |  Fresno St.
1504  Liz Freihofer             =  +0.02      240  |   -0.77 2263 |   +0.79  727 |   +4.48 1100 |  Eastern Ky.
1505  Skylie Barker             =  +0.02       82  |   +0.87  732 |   -0.85 2416 |   -3.44 1655 |  Idaho St.
1506  Jala Wilson               =  +0.02      130  |   -0.66 2151 |   +0.68  825 |   +0.05 1420 |  Mercer
1507  Abby Jegede               =  +0.01      152  |   -0.89 2364 |   +0.90  630 |   -2.33 1592 |  Col. of Charleston
1508  Maria Mejia               =  +0.01       66  |   +0.29 1209 |   -0.28 1855 |  -10.36 2113 |  UC Riverside
1509  Keyarah Rainey            =  +0.01       72  |   +0.19 1312 |   -0.19 1747 |   -4.66 1749 |  Towson
1510  Promise Njoku             =  +0.01       83  |   -1.12 2546 |   +1.12  484 |   +4.36 1105 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Elizaveta Filchagina      =  +0.01       77  |   +0.94  689 |   -0.93 2483 |   -5.67 1815 |  Washington St.
1512  Shirel Nahum              =  +0.00      143  |   +0.50 1009 |   -0.50 2099 |   +1.80 1265 |  UC Irvine
1513  Noa Lopez Tallon          =  +0.00      139  |   +0.38 1122 |   -0.38 1961 |   -4.56 1743 |  UAlbany
1514  Silvia Gonzalez           =  +0.00      157  |   +0.44 1060 |   -0.44 2040 |   -0.11 1436 |  Cleveland St.
1515  Anna Gooden               =  +0.00      160  |   +0.30 1196 |   -0.30 1881 |   +3.80 1142 |  Kansas
1516  Elli Guiney               =  -0.00      205  |   -0.78 2275 |   +0.78  735 |   -1.40 1529 |  Pepperdine
1517  Macie Taylor              =  -0.00      214  |   +0.41 1089 |   -0.41 1996 |   -1.48 1533 |  Cleveland St.
1518  Maiesha Washington        =  -0.00      159  |   -0.54 2021 |   +0.54  945 |   +3.31 1178 |  Missouri St.
1519  Ava Markowski             =  -0.00      100  |   -0.31 1769 |   +0.31 1168 |   -3.79 1685 |  Omaha
1520  Sydney White              =  -0.01      133  |   -0.13 1612 |   +0.13 1399 |   +1.79 1266 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Pien Steenbergen          =  -0.01      124  |   -0.28 1745 |   +0.28 1214 |  +10.07  771 |  Texas A&M
1522  Maeva GAUFFRENET          =  -0.01      105  |   +0.30 1193 |   -0.31 1896 |   -1.82 1559 |  Idaho St.
1523  Maayan Cohen              =  -0.01      113  |   -0.35 1811 |   +0.34 1132 |   -2.88 1627 |  Middle Tenn.
1524  Terrayah McCoy            =  -0.02      147  |   +1.21  528 |   -1.22 2678 |   -7.92 1948 |  East Texas A&M
1525  Milagros Morell           =  -0.02      127  |   +0.38 1118 |   -0.40 1979 |   -8.22 1973 |  Oakland
1526  Jacklynn Hosier           =  -0.02      233  |   +1.46  415 |   -1.48 2781 |   +0.85 1360 |  Vermont
1527  Alanna Tatum              =  -0.02       84  |   -0.72 2208 |   +0.70  799 |   +4.00 1127 |  ETSU
1528  Malaya Jones              =  -0.02      238  |   -0.82 2302 |   +0.80  706 |   -0.70 1474 |  Louisiana
1529  Xai Whitfield             =  -0.02      148  |   -0.84 2320 |   +0.82  689 |   -6.55 1866 |  Middle Tenn.
1530  NaTallia Urlacher         =  -0.02      172  |   -0.55 2027 |   +0.53  953 |   -5.49 1802 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Keiara Gregory            =  -0.02      102  |   -1.14 2566 |   +1.12  486 |   -1.74 1550 |  Bethune-Cookman
1532  LaReesha Cawthorn         =  -0.02      131  |   +0.31 1183 |   -0.33 1911 |  -10.13 2105 |  Tennessee Tech
1533  Skyler Walker             =  -0.02       96  |   -0.94 2412 |   +0.92  615 |  -11.32 2158 |  Stonehill
1534  Allie Sykes               =  -0.02       72  |   -0.09 1567 |   +0.06 1458 |  -14.15 2308 |  Morehead St.
1535  Kodee Williams-Sefo       =  -0.02      120  |   -0.44 1897 |   +0.41 1057 |   +2.66 1213 |  Xavier
1536  Leyocha Marigney          =  -0.03       83  |   -0.78 2268 |   +0.75  760 |   -6.85 1889 |  Marshall
1537  Jordyn Dyer               =  -0.03      187  |   -0.71 2201 |   +0.68  821 |   -8.66 1992 |  Pacific
1538  Evelyn Martyn             =  -0.03       67  |   +0.62  918 |   -0.65 2242 |   -4.20 1718 |  Pepperdine
1539  Marta Fernandez           =  -0.03      131  |   +0.19 1317 |   -0.22 1788 |   -2.97 1632 |  Cincinnati
1540  Whitney Stafford          =  -0.03      151  |   -0.02 1505 |   -0.01 1558 |   -5.31 1788 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Mia Bergstrom             =  -0.03      216  |   +0.24 1260 |   -0.28 1854 |   +1.43 1294 |  Saint Louis
1542  Amy Jakpa                 =  -0.04       68  |   -0.83 2305 |   +0.79  728 |   +3.51 1164 |  UNC Greensboro
1543  Beautiful Waheed          =  -0.04      130  |   -0.66 2148 |   +0.62  867 |  +10.40  759 |  Arkansas
1544  Deborah Orianegbena       =  -0.04      151  |   +0.54  973 |   -0.59 2184 |   -5.90 1832 |  South Alabama
1545  Aniya Palmer              =  -0.04      119  |   -1.05 2497 |   +1.01  554 |   -3.46 1657 |  Alabama A&M
1546  Maya Aguilar              =  -0.05       71  |   -0.29 1752 |   +0.24 1246 |  -13.32 2258 |  Mercyhurst
1547  Makayla Johnson           =  -0.05      247  |   -1.44 2738 |   +1.40  309 |   +1.29 1313 |  George Mason
1548  Sophia Askew-Goncalves    =  -0.05       81  |   -0.30 1758 |   +0.25 1244 |  -11.34 2159 |  Grambling
1549  Cristina Sánchez Cerqueir =  -0.05      154  |   -0.50 1963 |   +0.45 1020 |  -10.81 2134 |  San Jose St.
1550  Madison Davis             =  -0.05      151  |   -0.18 1645 |   +0.13 1401 |   +0.74 1370 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Amina Traore              =  -0.05      159  |   +0.42 1080 |   -0.47 2071 |   +2.29 1234 |  Marquette
1552  Averi Aaron               =  -0.06      182  |   -0.15 1624 |   +0.09 1435 |   +5.06 1063 |  Purdue
1553  Micaela Carter            =  -0.06      238  |   +0.52  991 |   -0.59 2182 |   -6.73 1884 |  Kansas City
1554  Timberlynn Yeast          =  -0.07      102  |   +0.64  902 |   -0.71 2288 |   +2.32 1231 |  Robert Morris
1555  Joy Madison-Key           =  -0.07      159  |   -0.50 1966 |   +0.44 1038 |   +8.26  856 |  Louisiana Tech
1556  Avery Gordon              =  -0.07      128  |   +0.40 1102 |   -0.46 2060 |   +4.05 1123 |  Purdue
1557  Emma Blair                =  -0.07      117  |   -0.31 1773 |   +0.25 1242 |   -3.99 1703 |  USC Upstate
1558  Carla Viegas              =  -0.07      229  |   +0.22 1272 |   -0.29 1871 |   +2.74 1210 |  Duquesne
1559  Ashlynn Chlarson          =  -0.07       86  |   +0.30 1197 |   -0.37 1959 |   +1.35 1306 |  Grand Canyon
1560  Mackenzie Blackford       =  -0.07      167  |   -0.50 1959 |   +0.42 1046 |   +1.32 1311 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Ariella Henigan           =  -0.08      216  |   -0.32 1775 |   +0.24 1252 |   -3.32 1651 |  Howard
1562  Sophie Lentfer            =  -0.08      156  |   -1.11 2535 |   +1.03  537 |   -0.41 1450 |  UC Davis
1563  Monica Williams           =  -0.08      107  |   -1.37 2698 |   +1.29  379 |   +0.37 1397 |  Ohio
1564  Celaine Ricco             =  -0.08      112  |   -0.59 2067 |   +0.51  971 |  +10.85  739 |  Syracuse
1565  D'Asia Thomas-Harris      =  -0.08      167  |   -0.00 1492 |   -0.08 1633 |  +10.67  750 |  Arkansas
1566  Rita Nazario              =  -0.08       82  |   +0.46 1048 |   -0.54 2142 |   -6.34 1855 |  CSUN
1567  Clearia Peterson          =  -0.08       85  |   -1.07 2507 |   +0.99  572 |   +4.79 1078 |  Austin Peay
1568  Tyler Edwards             =  -0.08      122  |   +0.24 1262 |   -0.32 1902 |   +0.00 1428 |  Loyola Maryland
1569  Janae Kent                =  -0.09      221  |   -0.48 1944 |   +0.39 1083 |  +11.32  708 |  Texas A&M
1570  Lilyana Fontcha           =  -0.09      117  |   -0.50 1957 |   +0.41 1067 |   +1.56 1282 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Paris Santacaterina       =  -0.09       90  |   -0.73 2217 |   +0.63  854 |   -4.29 1723 |  Central Ark.
1572  Janna Vogelaar            =  -0.09      204  |   +0.10 1413 |   -0.19 1757 |   -3.77 1683 |  Col. of Charleston
1573  Madison Eddings           =  -0.09       96  |   -0.14 1618 |   +0.05 1479 |  -11.96 2194 |  Jackson St.
1574  Destini Craig             =  -0.09      171  |   +1.04  630 |   -1.13 2621 |   +0.02 1424 |  IU Indy
1575  Linda Amaning             =  -0.10       80  |   -0.11 1592 |   +0.01 1522 |   -2.65 1612 |  Central Ark.
1576  Amor Harris               =  -0.10      120  |   +0.26 1237 |   -0.36 1943 |   +0.33 1401 |  George Washington
1577  Kennedy Lee               =  -0.10      144  |   -0.71 2200 |   +0.61  875 |   +2.75 1209 |  San Diego St.
1578  Samantha Serrano          =  -0.10      113  |   -0.55 2030 |   +0.45 1022 |   -9.14 2024 |  East Texas A&M
1579  Izzy Pugh                 =  -0.10      160  |   +0.68  874 |   -0.78 2345 |   -2.52 1606 |  Milwaukee
1580  Yaiza Paredes Diaz        =  -0.10      111  |   +0.21 1292 |   -0.31 1888 |   +6.41  968 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Shariah Gailes            =  -0.10      137  |   +1.33  473 |   -1.43 2769 |   -7.57 1929 |  Canisius
1582  Anyla Herbert             =  -0.11      178  |   +0.40 1101 |   -0.50 2106 |   -3.96 1700 |  Iona
1583  Sophia Rampulla           =  -0.11       74  |   +0.39 1105 |   -0.50 2100 |   -3.34 1653 |  Milwaukee
1584  Olivia Owens              =  -0.11      148  |   +0.53  985 |   -0.64 2234 |   +0.53 1385 |  San Diego
1585  Kiarra McElrath           =  -0.11      174  |   -1.09 2520 |   +0.98  578 |  -10.02 2095 |  Hampton
1586  Jorah Eppley              =  -0.11      197  |   -0.13 1610 |   +0.02 1513 |  -13.74 2284 |  Stetson
1587  Bella Hasan               =  -0.11       76  |   +0.15 1362 |   -0.26 1834 |   -4.00 1705 |  Southern Utah
1588  Alanna Benoit             =  -0.12      159  |   -0.49 1949 |   +0.37 1097 |   -5.91 1833 |  Quinnipiac
1589  Emma Briggs               =  -0.12      144  |   -0.44 1899 |   +0.32 1152 |   +3.83 1141 |  Furman
1590  Mia Moore                 =  -0.12      119  |   -1.42 2728 |   +1.30  375 |   -8.79 2000 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Yanniah Boyd              =  -0.12      248  |   +0.84  752 |   -0.96 2502 |   -2.30 1589 |  Binghamton
1592  Kaleigh Heywood           =  -0.12       78  |   -0.04 1524 |   -0.08 1635 |  -14.78 2343 |  Alabama St.
1593  Nya Burns                 =  -0.12      114  |   -0.62 2107 |   +0.50  983 |   -3.86 1690 |  UAB
1594  Evelyn Shane              =  -0.13      131  |   +0.17 1331 |   -0.30 1875 |   +0.73 1371 |  Saint Louis
1595  Julianna Almeida          =  -0.13      184  |   +0.93  698 |   -1.06 2563 |   -5.88 1830 |  Navy
1596  Gabby Scott               =  -0.14       70  |   +0.98  662 |   -1.12 2611 |   +3.80 1143 |  UMBC
1597  Nicole Ogun               =  -0.14      172  |   -0.19 1658 |   +0.06 1471 |  -13.73 2283 |  Utah St.
1598  Sam Wills                 =  -0.14       95  |   +0.06 1455 |   -0.20 1774 |   +0.98 1348 |  Harvard
1599  Miyah Verse               =  -0.14      197  |   -0.42 1876 |   +0.28 1211 |  +11.47  704 |  Texas A&M
1600  JoJo Nworie               =  -0.15      152  |   -0.17 1636 |   +0.02 1510 |  -11.70 2179 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Solenne Olenga            =  -0.15      139  |   -0.44 1900 |   +0.29 1186 |  -14.67 2338 |  Lamar University
1602  Morgan Hawkins            =  -0.15      147  |   +0.20 1310 |   -0.34 1928 |  -17.18 2465 |  Northern Ariz.
1603  Nuria Mucongo             =  -0.15       66  |   -0.19 1659 |   +0.04 1487 |   -8.72 1995 |  ULM
1604  Meghan Murray             =  -0.16      134  |   +0.35 1147 |   -0.50 2105 |   +4.21 1109 |  Robert Morris
1605  Aurelie Vanderstraeten    =  -0.16      107  |   -0.22 1686 |   +0.06 1460 |   +2.32 1232 |  Bowling Green
1606  Denver Carlton            =  -0.16      147  |   -0.39 1843 |   +0.24 1260 |   +0.11 1415 |  William & Mary
1607  Logan Luebbers Palmer     =  -0.16      105  |   -0.54 2014 |   +0.38 1092 |   -9.99 2091 |  Radford
1608  Morgan Matthews           =  -0.16      166  |   -0.12 1597 |   -0.04 1594 |   -1.12 1503 |  Northeastern
1609  Daniele Paunksnyte        =  -0.16      283  |   -0.15 1623 |   -0.01 1559 |   +3.00 1195 |  Boston College
1610  Tkiyah Nelson             =  -0.16      218  |   +0.17 1327 |   -0.34 1919 |   +4.10 1120 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Bailey Timmons            =  -0.17      172  |   -0.37 1821 |   +0.21 1297 |   -1.14 1504 |  Louisiana
1612  Delaney Arredondo         =  -0.17       72  |   -0.74 2232 |   +0.58  911 |   -7.37 1918 |  Nevada
1613  Kloe Froebe               =  -0.17      207  |   +0.75  829 |   -0.91 2469 |   +6.36  971 |  Colorado St.
1614  Brynn Lusby               =  -0.17       74  |   +0.03 1473 |   -0.20 1764 |  -12.34 2211 |  North Ala.
1615  Aryelle Stevens           =  -0.17      120  |   +0.67  882 |   -0.84 2406 |   -7.28 1915 |  Georgia St.
1616  Kailah Correa             =  -0.17       81  |   -0.48 1942 |   +0.31 1162 |   +2.77 1208 |  Monmouth
1617  Jordan Jones              =  -0.17      145  |   -0.40 1853 |   +0.23 1271 |   +5.97 1003 |  Florida
1618  Neenah George             =  -0.17      141  |   +0.46 1047 |   -0.63 2226 |   -7.26 1912 |  Northern Colo.
1619  Kirsten Lewis-Williams    =  -0.17      209  |   -0.60 2085 |   +0.43 1040 |   +4.05 1124 |  Eastern Ky.
1620  Shamira Morton            =  -0.17      117  |   +1.11  592 |   -1.29 2706 |   -2.79 1620 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Imani Daniel              =  -0.17      186  |   -0.29 1750 |   +0.11 1414 |   -1.36 1525 |  Louisiana
1622  Deja Evans                =  -0.18      129  |   +0.09 1419 |   -0.27 1847 |   -3.49 1660 |  Saint Joseph's
1623  Mya Moore                 =  -0.18       77  |   -0.86 2340 |   +0.68  814 |   +1.69 1271 |  Xavier
1624  Cambree Blackham          =  -0.18      165  |   -0.82 2301 |   +0.64  848 |   -7.53 1928 |  Utah Valley
1625  Karisma Flores            =  -0.18      105  |   -0.69 2183 |   +0.50  975 |   -0.19 1442 |  UC Santa Barbara
1626  Olivia Austin             =  -0.18      104  |   -1.43 2730 |   +1.24  409 |   +2.20 1241 |  Dartmouth
1627  Channing Williams         =  -0.19      131  |   -0.42 1872 |   +0.23 1265 |  -17.43 2483 |  Delaware St.
1628  Emma Najjuma              =  -0.19      105  |   -0.54 2010 |   +0.35 1117 |   +1.33 1309 |  Santa Clara
1629  Nika Lokica               =  -0.19      224  |   +0.52  993 |   -0.71 2291 |   -2.81 1621 |  Purdue Fort Wayne
1630  Kate Schat                =  -0.19      125  |   -0.28 1735 |   +0.08 1438 |   +1.70 1270 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Rissi Smith               =  -0.19       79  |   +0.43 1077 |   -0.62 2212 |  -13.64 2275 |  Stonehill
1632  Gabby Mundy               =  -0.20       85  |   +0.28 1223 |   -0.48 2076 |  -15.08 2354 |  Wofford
1633  Nevaeh Scott              =  -0.20      190  |   -0.22 1690 |   +0.02 1509 |   -4.77 1759 |  ULM
1634  Mikayla Parks             =  -0.20      147  |   -0.10 1584 |   -0.10 1651 |   +5.48 1037 |  Kansas St.
1635  Tatum West                =  -0.21      142  |   -0.23 1695 |   +0.02 1512 |   -5.01 1772 |  Northern Colo.
1636  Nina Horvath              =  -0.21       75  |   -0.52 1990 |   +0.32 1155 |   -6.44 1860 |  East Texas A&M
1637  Marina Radocaj            =  -0.21       91  |   -0.47 1926 |   +0.26 1233 |  -10.27 2109 |  Pacific
1638  Julia Hall                =  -0.21      174  |   +0.57  954 |   -0.78 2346 |   -2.08 1578 |  IU Indy
1639  Jarahle Daniels           =  -0.22      154  |   -0.35 1800 |   +0.13 1398 |   -3.46 1659 |  Bethune-Cookman
1640  Nayli Padilla             =  -0.22      175  |   -0.56 2033 |   +0.34 1135 |   +2.36 1228 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Cece McNair               =  -0.22       95  |   -0.35 1807 |   +0.13 1394 |   -3.81 1686 |  Milwaukee
1642  Deborah Ogayemi           =  -0.23      132  |   -0.79 2285 |   +0.57  918 |   -3.78 1684 |  Sam Houston
1643  Molly Ladwig              =  -0.23       77  |   +0.15 1357 |   -0.38 1963 |   -2.60 1609 |  Arizona
1644  Olivia Shaughnessy        =  -0.23       77  |   -0.62 2106 |   +0.39 1086 |   +1.93 1258 |  Loyola Maryland
1645  Alaina Dadzie             =  -0.23       83  |   +1.03  636 |   -1.26 2696 |   +2.91 1202 |  Bucknell
1646  Anja Ekstrom              =  -0.23      100  |   +0.74  835 |   -0.97 2513 |  -14.82 2346 |  McNeese
1647  Lizzy Gruber              =  -0.23      196  |   +0.88  723 |   -1.12 2612 |   -3.06 1640 |  Maine
1648  Norah Clark               =  -0.23      223  |   -0.75 2246 |   +0.52  961 |   -8.99 2012 |  Wyoming
1649  Sarah Owona               =  -0.24      194  |   -0.38 1825 |   +0.14 1381 |   +1.42 1296 |  Chattanooga
1650  Paula Lopez               =  -0.24      240  |   -0.35 1805 |   +0.11 1417 |   -5.42 1796 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Jenna Villa               =  -0.24      226  |   +0.35 1143 |   -0.59 2186 |   -0.66 1471 |  Oregon St.
1652  Paris Lauro               =  -0.24       79  |   +0.64  904 |   -0.88 2440 |   +0.01 1425 |  Weber St.
1653  Audreonia Benson          =  -0.24      118  |   -1.47 2749 |   +1.24  414 |   -1.42 1531 |  Arkansas St.
1654  Dominique Nesland         =  -0.24      108  |   +0.62  916 |   -0.86 2425 |  -14.12 2304 |  Montana
1655  Ofek Talker               =  -0.24       92  |   +0.13 1386 |   -0.37 1955 |   +9.09  813 |  DePaul
1656  Shay Ijiwoye              =  -0.24      313  |   +0.38 1124 |   -0.62 2217 |   -4.64 1746 |  Stanford
1657  Emma Lizotte              =  -0.25       76  |   -0.56 2043 |   +0.31 1157 |   -4.84 1764 |  Holy Cross
1658  Destiny Macharia          =  -0.25       92  |   -0.18 1640 |   -0.07 1626 |  +14.81  560 |  Butler
1659  Gabby Reynolds            =  -0.25      194  |   +0.42 1079 |   -0.67 2258 |   +0.21 1412 |  George Washington
1660  Alexis Riggs              =  -0.25       76  |   -0.14 1614 |   -0.11 1668 |   -1.29 1515 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Isabella Miljkovic        =  -0.25       73  |   -0.55 2028 |   +0.30 1175 |   +0.86 1359 |  Western Mich.
1662  Nicole Torresani          =  -0.25      182  |   -0.00 1493 |   -0.25 1821 |   +4.16 1114 |  VCU
1663  Madilyn Dogs              =  -0.25      147  |   -1.16 2575 |   +0.91  629 |   +2.01 1251 |  NJIT
1664  Josie Gilvin              =  -0.26      163  |   -0.31 1764 |   +0.04 1485 |   -4.28 1722 |  Western Ky.
1665  Jalyn Brown               =  -0.26      186  |   +1.14  574 |   -1.40 2749 |   -1.52 1538 |  UT Arlington
1666  Kali Fortson              =  -0.26       69  |   -1.60 2807 |   +1.33  353 |   -6.63 1872 |  Bradley
1667  Niveya Henley             =  -0.26      117  |   +0.56  965 |   -0.82 2383 |   -9.28 2031 |  Saint Mary's (CA)
1668  Sara Lewis                =  -0.27      203  |   +0.05 1466 |   -0.31 1891 |   +0.05 1419 |  George Washington
1669  Elise Hill                =  -0.27      114  |   -0.51 1981 |   +0.25 1243 |   +5.36 1046 |  SMU
1670  Emilie Sorensen           =  -0.27      177  |   -0.41 1862 |   +0.14 1379 |   -3.63 1668 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Grace O'Gara              =  -0.27      197  |   +0.47 1038 |   -0.75 2323 |   +0.95 1354 |  West Ga.
1672  Olivia Schmitt            =  -0.27       71  |   -0.31 1767 |   +0.03 1498 |   +9.85  778 |  Syracuse
1673  Makayla Presser-Palmer    =  -0.27      181  |   -0.26 1719 |   -0.02 1563 |   -5.23 1784 |  Arizona
1674  Teryn Gardner             =  -0.27      207  |   +1.64  338 |   -1.91 2905 |   +0.19 1413 |  Gonzaga
1675  Reagan Sipla              =  -0.28      192  |   +0.17 1336 |   -0.44 2042 |   -2.06 1576 |  IU Indy
1676  Reagan Hurst              =  -0.28      115  |   +0.75  830 |   -1.03 2545 |   -1.68 1549 |  Massachusetts
1677  Fatima Ibrahim            =  -0.28      107  |   +0.53  984 |   -0.81 2370 |   +0.69 1373 |  Dayton
1678  Taylor Barner             =  -0.28       79  |   +0.49 1020 |   -0.77 2335 |   -1.01 1496 |  Providence
1679  Jocelyn Land              =  -0.28       89  |   +0.34 1162 |   -0.62 2215 |  -14.37 2320 |  Montana
1680  Inés Sotelo Míguez        =  -0.28      282  |   -0.38 1824 |   +0.09 1431 |   -5.55 1807 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Lanelle Wright            =  -0.28      117  |   -0.32 1777 |   +0.03 1499 |   +0.83 1365 |  Grand Canyon
1682  JaKayla Thompson          =  -0.29      102  |   -1.04 2481 |   +0.75  756 |   -7.71 1935 |  Liberty
1683  Mylea Monahan             =  -0.29      222  |   -0.84 2325 |   +0.56  930 |   -2.18 1583 |  Drake
1684  Aileen Becerril Landeros  =  -0.29       68  |   -0.75 2239 |   +0.46 1014 |   +1.38 1301 |  UIC
1685  Stanislava Kabernick      =  -0.29       75  |   +0.01 1483 |   -0.30 1879 |   -4.40 1728 |  Middle Tenn.
1686  Tamar Bargal              =  -0.29       66  |   -0.20 1664 |   -0.10 1650 |   -9.56 2054 |  San Jose St.
1687  Skyla Tuthill             =  -0.30      214  |   -0.36 1814 |   +0.06 1464 |   -6.22 1851 |  Fla. Atlantic
1688  Kourtney Grossman         =  -0.30       65  |   -0.35 1802 |   +0.05 1473 |   -5.60 1809 |  Eastern Wash.
1689  Leah West                 =  -0.30       65  |   +0.49 1019 |   -0.79 2353 |  -16.05 2415 |  Belmont
1690  Ava Marr                  =  -0.30      129  |   -0.07 1555 |   -0.23 1795 |   +2.70 1211 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Mya Skoff                 =  -0.30      159  |   +0.48 1029 |   -0.78 2348 |   -5.26 1785 |  Omaha
1692  Zeynep Ozel               =  -0.30      122  |   -0.66 2149 |   +0.36 1109 |   +1.73 1268 |  Dartmouth
1693  Aliyah Duval              =  -0.30      122  |   -0.18 1644 |   -0.13 1690 |  -15.76 2394 |  Oral Roberts
1694  Maria Stefancova          =  -0.30       77  |   -1.15 2573 |   +0.85  674 |  -17.49 2489 |  North Ala.
1695  Sa'lah Hemingway          =  -0.30      120  |   +0.52  997 |   -0.82 2380 |   -3.70 1674 |  Howard
1696  Ebony Taylor-Smith        =  -0.31      101  |   +0.41 1087 |   -0.72 2299 |  -11.17 2149 |  Long Beach St.
1697  Cameron McNamara          =  -0.31      167  |   -0.34 1798 |   +0.04 1493 |   +2.52 1217 |  Bryant
1698  Payton Dulin              =  -0.31      134  |   +0.08 1434 |   -0.39 1970 |   -8.21 1972 |  Quinnipiac
1699  Tatiana Collazo           =  -0.31      100  |   -1.39 2715 |   +1.08  513 |   +4.93 1072 |  UTEP
1700  Georgi Buzzetti           =  -0.31       78  |   +0.14 1370 |   -0.45 2048 |   -4.11 1712 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Paula Pique               =  -0.31      233  |   -0.57 2056 |   +0.26 1232 |   -1.47 1532 |  Cleveland St.
1702  Sumer Lee                 =  -0.32      104  |   +0.18 1322 |   -0.50 2101 |  -20.01 2607 |  Cal Poly
1703  Anaya Karriem             =  -0.32      122  |   -0.42 1870 |   +0.10 1422 |  -14.51 2326 |  N.C. A&T
1704  Tianna Knighton           =  -0.32       68  |   -0.21 1677 |   -0.11 1663 |  -20.50 2630 |  Northern Ariz.
1705  Sophia LeGoullon          =  -0.32       73  |   -0.72 2215 |   +0.40 1068 |   -3.45 1656 |  William & Mary
1706  Mya Jones                 =  -0.32      106  |   +0.68  877 |   -1.00 2533 |   -0.78 1479 |  West Ga.
1707  Averie Harding            =  -0.33      118  |   -0.10 1579 |   -0.23 1797 |   +0.99 1346 |  New Hampshire
1708  Sophie Nascimento         =  -0.33      158  |   -1.25 2625 |   +0.92  618 |  -12.80 2233 |  Sacred Heart
1709  Stella Mavuanga           =  -0.33      104  |   -0.48 1941 |   +0.15 1363 |   +0.11 1416 |  Xavier
1710  Anaya Harris              =  -0.33       99  |   +0.13 1380 |   -0.46 2059 |   -7.39 1919 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Dagny Slomack             =  -0.33      145  |   +0.10 1410 |   -0.43 2030 |   +7.75  891 |  UMBC
1712  Maria Anais Rodriguez     =  -0.33      166  |   -0.87 2348 |   +0.54  942 |   +0.41 1393 |  Xavier
1713  Olivia Flynn              =  -0.33      136  |   +0.38 1121 |   -0.71 2292 |   -0.58 1464 |  IU Indy
1714  McKynnlie Dalan           =  -0.33      133  |   -0.38 1832 |   +0.05 1476 |   -0.11 1434 |  Gonzaga
1715  Rieyan DeSouze            =  -0.33      113  |   -0.53 1996 |   +0.20 1314 |  +12.06  676 |  Texas A&M
1716  Mya Cotto                 =  -0.33      167  |   -0.60 2079 |   +0.26 1228 |   -8.78 1998 |  Little Rock
1717  Carrington Jones          =  -0.34      183  |   +0.28 1224 |   -0.61 2206 |  -11.85 2188 |  Southeast Mo. St.
1718  Casey Vyverman            =  -0.34      158  |   -1.20 2604 |   +0.86  659 |   +0.35 1398 |  Western Mich.
1719  Ariana Meriedy            =  -0.34       97  |   +0.15 1358 |   -0.49 2086 |   -1.15 1506 |  Temple
1720  Madison Huhn              =  -0.34       67  |   -0.07 1553 |   -0.27 1844 |  -15.46 2382 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Molly O'Riordan           =  -0.34      191  |   -0.74 2227 |   +0.40 1080 |   -2.52 1605 |  Dayton
1722  AKEERA.SPARKS             =  -0.34       69  |   -0.85 2328 |   +0.50  978 |  -10.99 2143 |  Tennessee St.
1723  Idara Udo                 =  -0.35      141  |   -0.32 1779 |   -0.03 1581 |   -1.78 1557 |  UTSA
1724  Aina Grane Torres         =  -0.35      121  |   -1.05 2488 |   +0.70  798 |   -4.52 1736 |  Boston U.
1725  Grace Carstensen          =  -0.35      122  |   -1.14 2562 |   +0.79  722 |   -8.07 1959 |  Fla. Atlantic
1726  Keileen Thompson-Edwards  =  -0.35       71  |   -0.84 2312 |   +0.49  991 |  -23.69 2729 |  N.C. Central
1727  Marya Hudgins             =  -0.35       74  |   -0.35 1806 |   +0.00 1532 |   +3.56 1160 |  West Virginia
1728  Laura Hauge               =  -0.35       83  |   -0.13 1611 |   -0.22 1785 |   +1.02 1340 |  St. Thomas (MN)
1729  Pahlyss Hokianga          =  -0.36       87  |   -0.72 2211 |   +0.36 1108 |   -2.36 1596 |  Portland
1730  Ella Wickstrom            =  -0.36      149  |   -0.26 1716 |   -0.10 1654 |   -5.19 1781 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Helena Keane              =  -0.36      106  |   -0.57 2057 |   +0.22 1289 |   +1.24 1319 |  Yale
1732  Karis Finley              =  -0.36      135  |   -0.71 2204 |   +0.35 1121 |   -2.03 1574 |  Drake
1733  Kylie Diaz                =  -0.36      111  |   +0.29 1218 |   -0.64 2240 |   -2.05 1575 |  UMass Lowell
1734  Kiaya Davis               =  -0.36      123  |   +0.18 1325 |   -0.54 2136 |   -9.11 2021 |  Campbell
1735  Aysia Hinton              =  -0.36      123  |   -0.54 2022 |   +0.18 1328 |  -19.08 2574 |  N.C. Central
1736  Erin Rodgers              =  -0.36      121  |   -0.66 2154 |   +0.30 1174 |   -5.61 1810 |  Fla. Atlantic
1737  Klarissa Goode            =  -0.36       65  |   +0.31 1184 |   -0.67 2265 |   -4.41 1729 |  Binghamton
1738  Chloe Escanillas          =  -0.36      132  |   +0.38 1113 |   -0.75 2327 |   -6.37 1856 |  Marist
1739  Yahmani McKayle           =  -0.37      223  |   -0.53 1997 |   +0.16 1348 |   -1.98 1568 |  Massachusetts
1740  Talia Maxwell             =  -0.38      120  |   +1.02  640 |   -1.40 2750 |   -6.69 1878 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Enjulina Gonzalez         =  -0.38      188  |   +1.04  626 |   -1.42 2766 |  -10.63 2122 |  Penn St.
1742  Rezia Castillo            =  -0.38      184  |   -0.18 1647 |   -0.20 1770 |   -6.94 1891 |  East Texas A&M
1743  Emily Eadie               =  -0.38      132  |   -0.84 2313 |   +0.45 1018 |   -1.12 1502 |  Princeton
1744  Lanaijha Johnson          =  -0.38      101  |   -0.85 2331 |   +0.47 1006 |   -5.34 1790 |  Sam Houston
1745  Olivia Fleming            =  -0.38      186  |   -0.55 2032 |   +0.17 1341 |   -2.65 1613 |  Lehigh
1746  Preslee Hartsock          =  -0.38      154  |   +0.07 1442 |   -0.46 2053 |  -11.38 2160 |  Oral Roberts
1747  Raina McGowens            =  -0.38      171  |   -0.28 1742 |   -0.10 1653 |   +1.05 1338 |  Furman
1748  Shariah Baynes            =  -0.39      146  |   -0.14 1616 |   -0.25 1823 |   +3.97 1130 |  UMBC
1749  Brianna Hill              =  -0.39       68  |   -1.02 2468 |   +0.64  852 |  -15.29 2369 |  Chicago St.
1750  Kaylin Jackson            =  -0.39      120  |   -1.29 2647 |   +0.90  635 |   +6.04  997 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Aoibhe Gormley            =  -0.39      145  |   +0.04 1467 |   -0.43 2032 |   -4.22 1719 |  Boston U.
1752  Ari Turla                 =  -0.39       72  |   +0.12 1396 |   -0.51 2111 |   -9.89 2084 |  FGCU
1753  Ella Wigal                =  -0.40       93  |   -1.17 2581 |   +0.77  744 |  -10.05 2098 |  Winthrop
1754  Emma Deste                =  -0.40       93  |   -0.90 2374 |   +0.50  977 |  -18.49 2541 |  North Ala.
1755  Adama Badjie Coly         =  -0.40       90  |   -0.73 2224 |   +0.34 1134 |   -9.01 2014 |  FIU
1756  Zoli Khalil               =  -0.40      189  |   -0.50 1972 |   +0.11 1420 |   -8.32 1976 |  Towson
1757  Carmaya Bowman            =  -0.40       93  |   -0.69 2177 |   +0.29 1192 |   -9.94 2087 |  Mercyhurst
1758  Kadidia Toure             =  -0.40       68  |   +0.17 1328 |   -0.58 2172 |   +1.11 1333 |  Wisconsin
1759  Colleena Bryant           =  -0.40      109  |   +1.31  480 |   -1.71 2849 |   -5.50 1804 |  Detroit Mercy
1760  Sienna Wolfe              =  -0.40       98  |   +0.90  714 |   -1.31 2719 |  -11.41 2161 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Taia McMechan             =  -0.40       89  |   -0.22 1692 |   -0.18 1741 |  -11.23 2154 |  Sacred Heart
1762  Khloe Miller              =  -0.40      102  |   -0.70 2195 |   +0.29 1183 |   -0.95 1490 |  Temple
1763  Mason Quinn               =  -0.40      172  |   +0.43 1067 |   -0.84 2408 |   +3.98 1128 |  Boise St.
1764  Anna Stromberg            =  -0.41       71  |   -0.01 1499 |   -0.40 1980 |   -7.76 1938 |  NIU
1765  Roge'Ne' Hillard          =  -0.41       78  |   -0.96 2419 |   +0.55  939 |  -12.97 2240 |  ULM
1766  Olivia Smith              =  -0.41      193  |   -0.41 1858 |   -0.00 1544 |   -2.70 1615 |  IU Indy
1767  Kelyn Johnson             =  -0.41       76  |   -0.63 2121 |   +0.22 1279 |  -17.46 2486 |  Evansville
1768  LAKIARA ALEXANDER         =  -0.41      182  |   +0.28 1227 |   -0.69 2277 |  -12.08 2198 |  Tennessee St.
1769  Da’Nae Jefferson          =  -0.42       93  |   -0.29 1748 |   -0.13 1697 |   -9.12 2022 |  Northern Colo.
1770  Addison Godby             =  -0.42      169  |   -1.02 2461 |   +0.59  890 |  -14.59 2331 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Aniss Tagayi              =  -0.42      132  |   +0.05 1464 |   -0.47 2066 |  -12.26 2206 |  Ball St.
1772  Jasmine Nivar             =  -0.42      110  |   -0.42 1875 |   -0.00 1540 |   +8.35  848 |  Florida St.
1773  Chelsy Singleton          =  -0.42       85  |   -0.23 1694 |   -0.20 1763 |  -15.18 2361 |  A&M-Corpus Christi
1774  Lianna Baxter             =  -0.43      104  |   -0.49 1955 |   +0.07 1455 |   -6.10 1845 |  Oakland
1775  Taylah Murtagh            =  -0.43      199  |   -0.39 1839 |   -0.03 1587 |   -2.06 1577 |  Manhattan
1776  Aniya Hubbard             =  -0.43      196  |   -0.09 1566 |   -0.34 1924 |  -12.54 2220 |  Troy
1777  Na-kyah Williams          =  -0.43      161  |   -0.98 2430 |   +0.55  940 |   -7.93 1949 |  Central Conn. St.
1778  Olivia Moore              =  -0.43      115  |   +0.22 1279 |   -0.65 2248 |  -13.56 2271 |  Northern Ariz.
1779  Delilah Soltys            =  -0.43      202  |   -0.74 2228 |   +0.31 1167 |   +1.00 1344 |  James Madison
1780  Chanel Ndi                =  -0.43       97  |   -0.10 1575 |   -0.34 1916 |   -8.43 1980 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Hildur Gunnsteinsdóttir   =  -0.44      110  |   -0.34 1796 |   -0.10 1649 |   -3.73 1678 |  Boston U.
1782  Bolanle Yussuf            =  -0.44      108  |   -0.72 2210 |   +0.28 1205 |  +11.21  715 |  BYU
1783  Jayleen Jones             =  -0.44       70  |   -0.30 1762 |   -0.13 1702 |  -11.67 2177 |  Coppin St.
1784  Kendall Sneed             =  -0.44      106  |   -0.62 2103 |   +0.18 1333 |   -8.40 1978 |  East Carolina
1785  Anaiah Jenkins            =  -0.44       72  |   -0.56 2034 |   +0.12 1408 |  -13.51 2265 |  Radford
1786  Eunicia Salgado           =  -0.44      260  |   -0.02 1506 |   -0.42 2013 |   +1.91 1261 |  Boston College
1787  Elizabeth Lavoie          =  -0.44       81  |   -0.43 1884 |   -0.01 1553 |   -0.63 1469 |  New Hampshire
1788  Sumayah Sugapong          =  -0.44      192  |   +0.22 1278 |   -0.66 2254 |   -3.84 1688 |  Arizona
1789  Allison Schwertner        =  -0.44      110  |   +0.38 1114 |   -0.83 2388 |   -4.36 1725 |  Boston U.
1790  Aliya McIver              =  -0.44      181  |   -1.26 2635 |   +0.82  691 |   -5.28 1787 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jada Mills                =  -0.45      115  |   -0.76 2254 |   +0.32 1154 |  -13.16 2250 |  Saint Peter's
1792  Ruth Banjoko              =  -0.45      125  |   +0.37 1127 |   -0.82 2376 |  -13.52 2266 |  Ark.-Pine Bluff
1793  Genevive Wedemeyer        =  -0.45      147  |   -0.61 2087 |   +0.16 1357 |   +1.87 1264 |  Bryant
1794  Alli Carlson              =  -0.45      184  |   -2.04 2907 |   +1.59  235 |   +0.60 1379 |  Western Mich.
1795  Amaya Redd                =  -0.45       87  |   -0.68 2165 |   +0.22 1278 |   -9.70 2068 |  Tennessee Tech
1796  Liv Yergensen             =  -0.45      105  |   -1.11 2540 |   +0.66  838 |  -10.36 2114 |  Pacific
1797  Mya Hamilton              =  -0.45       91  |   -0.11 1590 |   -0.35 1929 |   -7.98 1954 |  Winthrop
1798  Emma Hart                 =  -0.46      103  |   -0.92 2395 |   +0.46 1010 |  -18.07 2516 |  Denver
1799  Kennedy Holman            =  -0.46       84  |   -1.21 2613 |   +0.75  755 |   +3.49 1166 |  Oregon
1800  Kamryn Doty               =  -0.46      127  |   -1.02 2466 |   +0.56  924 |   +0.04 1421 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Katlin Kangur             =  -0.46       65  |   -0.27 1729 |   -0.19 1758 |   -4.95 1768 |  Idaho
1802  Shy Hawkins               =  -0.47       65  |   -0.80 2288 |   +0.34 1136 |   +6.60  957 |  Syracuse
1803  Katarina Knezevic         =  -0.47       77  |   -0.86 2337 |   +0.39 1085 |   +4.85 1075 |  VCU
1804  Madison Hall              =  -0.47       85  |   +0.33 1170 |   -0.80 2362 |   -4.20 1717 |  Vermont
1805  Nal'La Bennett            =  -0.47      157  |   -1.01 2458 |   +0.54  946 |   -7.83 1941 |  Longwood
1806  Zoe Shanahan              =  -0.48       69  |   -0.37 1820 |   -0.10 1657 |   -5.96 1836 |  Pepperdine
1807  Bailey Breen              =  -0.48       85  |   -0.47 1927 |   -0.00 1547 |   -9.84 2078 |  Maine
1808  Anna Bassett              =  -0.48      146  |   -0.16 1630 |   -0.31 1892 |   -1.84 1561 |  UC Davis
1809  Jaidyn Elam               =  -0.48       68  |   -0.88 2354 |   +0.40 1074 |   -3.89 1694 |  Arkansas St.
1810  Lana Korićanac            =  -0.48       68  |   -0.33 1788 |   -0.15 1712 |   -9.46 2045 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Isabella Ragone           =  -0.48       71  |   -0.01 1497 |   -0.47 2067 |  +14.60  567 |  Notre Dame
1812  Brynna Pukis              =  -0.48       85  |   -0.85 2326 |   +0.37 1103 |   -3.95 1699 |  Idaho
1813  Ines Bettencourt          =  -0.48      208  |   -0.94 2413 |   +0.46 1007 |   -0.55 1462 |  Gonzaga
1814  Carsyn Swaney             =  -0.49      160  |   -0.31 1768 |   -0.18 1738 |   -6.60 1870 |  Middle Tenn.
1815  Mildred Dibua             =  -0.49      129  |   -0.75 2248 |   +0.27 1225 |   -6.25 1854 |  East Carolina
1816  Siena Guttadauro          =  -0.49      124  |   +0.52  994 |   -1.01 2538 |   -2.90 1629 |  Weber St.
1817  Princess Moody            =  -0.49      230  |   -1.18 2588 |   +0.69  806 |   -2.28 1587 |  Providence
1818  Jaida Mcdonald            =  -0.50      109  |   -1.05 2499 |   +0.56  928 |   -6.24 1852 |  Old Dominion
1819  Sydney Mobley             =  -0.50      115  |   -0.21 1678 |   -0.29 1867 |  +12.03  677 |  Ohio St.
1820  Nia Coleman               =  -0.51      216  |   +0.20 1304 |   -0.71 2289 |  -11.88 2190 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Crystal Hardy             =  -0.51       82  |   -0.85 2333 |   +0.34 1129 |  -16.66 2443 |  N.C. A&T
1822  Vivian Onugha             =  -0.51      126  |   -0.92 2390 |   +0.41 1061 |   -8.28 1974 |  Fla. Atlantic
1823  Cherish Haywood           =  -0.51      114  |   +0.07 1441 |   -0.58 2176 |   -9.97 2088 |  Radford
1824  Molly Joyce               =  -0.51      225  |   -0.38 1831 |   -0.13 1698 |   +2.07 1247 |  South Dakota
1825  Kailey Starks             =  -0.51      171  |   -0.65 2145 |   +0.14 1382 |   -0.46 1457 |  Western Mich.
1826  Maria Serrano             =  -0.52       89  |   -0.45 1907 |   -0.07 1623 |  -20.59 2632 |  Evansville
1827  Nicole Melious            =  -0.52      266  |   +0.68  871 |   -1.20 2658 |   -0.98 1493 |  Siena
1828  Francesca Schiro          =  -0.52      251  |   -0.52 1988 |   +0.00 1535 |   -2.39 1599 |  Siena
1829  Peyton Jones              =  -0.52      181  |   +0.20 1311 |   -0.72 2300 |   +7.59  904 |  Utah
1830  Tegan Young               =  -0.52      122  |   -0.10 1581 |   -0.42 2015 |   -3.65 1671 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Charlotte Tuhy            =  -0.52      116  |   +0.02 1478 |   -0.54 2144 |   -6.74 1885 |  Stanford
1832  Antil Snoddy              =  -0.52       93  |   -0.55 2023 |   +0.02 1514 |   +1.50 1286 |  Missouri St.
1833  Danielle Cameron          =  -0.52      140  |   +0.23 1271 |   -0.75 2328 |   -2.25 1585 |  Youngstown St.
1834  Amina Gray                =  -0.53      209  |   -0.46 1916 |   -0.07 1622 |   -0.88 1483 |  Arkansas St.
1835  Tylissa Henderson         =  -0.53      114  |   +0.37 1128 |   -0.90 2453 |   -8.12 1963 |  Grambling
1836  Alanna Neale              =  -0.53      215  |   +0.09 1428 |   -0.61 2209 |   -1.16 1507 |  Seattle U
1837  Izzy Sullivan             =  -0.53       81  |   -0.51 1978 |   -0.02 1562 |  -12.02 2196 |  Nevada
1838  Kamryn Kitchen            =  -0.53      127  |   +0.68  873 |   -1.21 2668 |  -10.70 2127 |  Coastal Carolina
1839  Lucy Hood                 =  -0.53      108  |   +0.37 1132 |   -0.90 2452 |   +1.62 1276 |  ETSU
1840  Comari Mitchell           =  -0.53       73  |   -0.93 2404 |   +0.40 1072 |   -7.27 1914 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Taelar Felton             =  -0.53       92  |   -0.17 1635 |   -0.37 1948 |  -27.81 2817 |  Southern U.
1842  Maya Thompson             =  -0.54       87  |   +1.49  398 |   -2.03 2930 |   -9.04 2017 |  New Mexico
1843  Senoj Jones               =  -0.54      172  |   -1.12 2550 |   +0.58  906 |   -9.01 2015 |  Little Rock
1844  Grace Knutson             =  -0.54       71  |   -0.53 1999 |   -0.01 1549 |   -6.69 1879 |  Drake
1845  Alex Newson               =  -0.54      163  |   -0.04 1521 |   -0.50 2103 |   +3.90 1137 |  Rhode Island
1846  Kristina Rakotobe         =  -0.54      127  |   -0.30 1761 |   -0.24 1814 |   +2.47 1220 |  UNC Greensboro
1847  Claudia Fiel              =  -0.54      149  |   -1.14 2564 |   +0.60  888 |   -1.99 1572 |  Iona
1848  Cire Worley               =  -0.54      145  |   -0.84 2319 |   +0.30 1181 |   -6.98 1893 |  Norfolk St.
1849  Ayianna Johnson           =  -0.54       98  |   -0.15 1626 |   -0.39 1977 |   +9.25  803 |  Arkansas
1850  Kirston Verhulst          =  -0.54      198  |   -0.51 1976 |   -0.04 1592 |   -7.67 1933 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Sahnya Jah                =  -0.54      148  |   -0.57 2054 |   +0.03 1507 |   -4.89 1766 |  Cincinnati
1852  Adriana Blazquez          =  -0.55      166  |   -0.54 2020 |   -0.01 1550 |   -2.76 1619 |  SIUE
1853  Vera Söderblom            =  -0.55      105  |   -0.60 2082 |   +0.05 1478 |   -9.31 2035 |  USC Upstate
1854  Jizelle James             =  -0.56       95  |   -1.16 2577 |   +0.60  885 |   -3.74 1679 |  Norfolk St.
1855  Gloria Tony               =  -0.56      146  |   -0.71 2207 |   +0.16 1356 |   +1.00 1343 |  UNC Greensboro
1856  Hannah Robbins            =  -0.56      122  |   +0.49 1017 |   -1.06 2559 |   -1.31 1519 |  Weber St.
1857  Chania Price              =  -0.57      159  |   +0.19 1318 |   -0.75 2329 |   +5.01 1065 |  North Texas
1858  Allie Roden               =  -0.57       73  |   +0.32 1179 |   -0.89 2446 |   +1.10 1335 |  Colorado St.
1859  Savannah Scott            =  -0.57       92  |   -0.05 1534 |   -0.51 2115 |   +1.36 1303 |  Auburn
1860  Taylor Smith              =  -0.57      203  |   +0.28 1225 |   -0.85 2413 |   -0.86 1482 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jaelynn Housey            =  -0.57      209  |   -0.66 2153 |   +0.09 1433 |   -6.63 1873 |  Fla. Atlantic
1862  Lexi Carnegie             =  -0.58       65  |   -0.03 1513 |   -0.55 2147 |   -3.00 1636 |  Monmouth
1863  Kyara Champagne           =  -0.58       83  |   +0.36 1137 |   -0.94 2486 |  -15.86 2403 |  Chicago St.
1864  Da'Brya Clark             =  -0.58      157  |   +0.25 1252 |   -0.83 2396 |   -5.41 1794 |  Charlotte
1865  Emily Bratton             =  -0.58      114  |   -0.06 1543 |   -0.52 2124 |   -7.80 1940 |  Marshall
1866  Kimora Berry              =  -0.58       66  |   -0.10 1577 |   -0.48 2083 |  -20.01 2608 |  Niagara
1867  Tyra Robinson             =  -0.58      108  |   -0.67 2161 |   +0.09 1434 |   -2.56 1607 |  SIUE
1868  Tasha Chudy               =  -0.59      113  |   +0.48 1032 |   -1.06 2566 |  -10.69 2126 |  Lafayette
1869  Danni Scully              =  -0.59       66  |   -0.10 1580 |   -0.49 2085 |   -3.89 1695 |  Ohio
1870  Theresa Biladi            =  -0.59      167  |   +0.38 1117 |   -0.97 2510 |  -17.19 2467 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Faith McCallop            =  -0.59       66  |   -0.17 1634 |   -0.42 2014 |  -10.02 2093 |  Central Ark.
1872  Ramiyah Byrd              =  -0.59       66  |   -0.84 2321 |   +0.25 1238 |   +4.82 1076 |  Wake Forest
1873  Myriam Traore             =  -0.59      194  |   -0.25 1712 |   -0.34 1918 |   +0.53 1383 |  Robert Morris
1874  Dylan Mogel               =  -0.59       68  |   -0.35 1810 |   -0.24 1811 |   +0.26 1407 |  Seattle U
1875  MELONEY.THAMES            =  -0.59      135  |   +0.13 1388 |   -0.72 2301 |   +6.26  979 |  Southern Miss.
1876  Ali'a Matavao             =  -0.59       84  |   -1.20 2606 |   +0.61  874 |   +3.18 1184 |  LMU (CA)
1877  Meghan Gentile            =  -0.59      155  |   +0.56  961 |   -1.15 2639 |   -1.01 1494 |  West Ga.
1878  Mary Gibbons              =  -0.59      172  |   -0.62 2114 |   +0.03 1500 |   -8.11 1962 |  Navy
1879  Maddie Moody              =  -0.60      121  |   +0.51 1002 |   -1.11 2605 |   -7.90 1946 |  Marshall
1880  Jocelyne Grier            =  -0.60      317  |   -0.44 1896 |   -0.16 1725 |   +1.94 1256 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Katie Duncan              =  -0.60      142  |   -0.17 1638 |   -0.43 2027 |   -7.58 1930 |  New Mexico
1882  Kasey Bretones            =  -0.60      198  |   +0.23 1266 |   -0.84 2404 |   -6.84 1888 |  Marist
1883  Marley Long               =  -0.60      125  |   -0.08 1556 |   -0.53 2128 |   -3.51 1662 |  William & Mary
1884  Sarah Taub                =  -0.61       78  |   -1.49 2760 |   +0.88  644 |  -16.88 2457 |  McNeese
1885  Ellie Taylor              =  -0.61       65  |   -0.42 1871 |   -0.19 1750 |  -13.64 2276 |  Utah Tech
1886  Lina Falk                 =  -0.61      158  |   -1.19 2591 |   +0.58  908 |   -3.71 1676 |  Pepperdine
1887  Kayla Martin              =  -0.61      104  |   -1.41 2723 |   +0.80  708 |   -9.92 2086 |  Gardner-Webb
1888  Emmanuelle Kaldjob        =  -0.62       83  |   -0.78 2273 |   +0.16 1351 |  -16.25 2424 |  Chicago St.
1889  Keelie O'Hollaren         =  -0.62      232  |   -0.72 2209 |   +0.10 1425 |   +1.01 1341 |  Air Force
1890  Alexandra Eschmeyer       =  -0.62      248  |   -0.40 1851 |   -0.22 1784 |   -5.98 1838 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Allie Daniels             =  -0.62      140  |   +0.49 1025 |   -1.11 2603 |  -17.65 2499 |  Wright St.
1892  Isobel Bunyan             =  -0.62       72  |   -0.88 2352 |   +0.25 1239 |  -12.82 2234 |  Montana St.
1893  Rylie Whitehair           =  -0.62      101  |   +0.55  967 |   -1.17 2648 |  -15.84 2401 |  UTRGV
1894  Ava Card                  =  -0.62      107  |   +0.20 1309 |   -0.82 2379 |   +0.42 1392 |  Chattanooga
1895  Genesis Harris            =  -0.62      127  |   -1.01 2456 |   +0.38 1091 |  -14.03 2299 |  Tennessee St.
1896  Rita Gomes                =  -0.63       88  |   +0.20 1303 |   -0.83 2389 |   -8.18 1969 |  Milwaukee
1897  Kaitlin Cassidy           =  -0.63       97  |   +0.36 1133 |   -0.99 2530 |   -4.13 1713 |  SIUE
1898  Haley Poser               =  -0.63      173  |   -0.56 2035 |   -0.08 1631 |   -7.72 1937 |  Lafayette
1899  Jailah Pelly              =  -0.63      201  |   +0.02 1479 |   -0.65 2243 |  -12.98 2242 |  Ark.-Pine Bluff
1900  Gabby Wilke               =  -0.63      110  |   -0.21 1674 |   -0.42 2019 |   -8.71 1994 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Amandine Amorich          =  -0.63      122  |   -0.22 1684 |   -0.42 2001 |   -2.82 1623 |  Loyola Maryland
1902  Alisha Murray             =  -0.64      126  |   -1.19 2595 |   +0.55  931 |   -6.52 1863 |  Alabama A&M
1903  Olivia Brown              =  -0.64      163  |   -0.12 1602 |   -0.51 2116 |  -17.65 2498 |  Wright St.
1904  Lexi Carlsen              =  -0.64      151  |   +0.31 1189 |   -0.95 2493 |   -5.17 1779 |  Drake
1905  Maia Rhay                 =  -0.64       64  |   -0.31 1771 |   -0.33 1904 |  -11.17 2148 |  Utah Tech
1906  Leah Middleton            =  -0.64      206  |   +0.16 1347 |   -0.80 2363 |   -5.54 1805 |  NIU
1907  Ugne Sirtautaite          =  -0.64      149  |   -0.51 1980 |   -0.13 1693 |   -6.67 1875 |  Fordham
1908  Keke Butler               =  -0.64      151  |   -1.09 2527 |   +0.45 1021 |   -8.08 1960 |  Fla. Atlantic
1909  Kayla Cleaveland          =  -0.64      218  |   -0.48 1945 |   -0.16 1720 |   -3.50 1661 |  Ga. Southern
1910  Naia Tanuvasa             =  -0.64      129  |   -0.94 2411 |   +0.30 1178 |   -6.15 1846 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jahda Denis               =  -0.64      254  |   +0.31 1185 |   -0.95 2501 |   -0.21 1444 |  Saint Louis
1912  Tristan Rickenbacker      =  -0.65      111  |   -0.60 2078 |   -0.05 1608 |   -9.35 2036 |  East Carolina
1913  Kaylee Yarbrough          =  -0.65      159  |   -0.77 2260 |   +0.12 1405 |  -16.90 2458 |  Samford
1914  Taylor Ross               =  -0.65      104  |   +0.41 1091 |   -1.06 2561 |   -4.95 1769 |  UTSA
1915  London Harvey             =  -0.65      119  |   -1.09 2523 |   +0.44 1039 |   -8.43 1981 |  Longwood
1916  Charia Smith              =  -0.66      225  |   +0.47 1039 |   -1.13 2622 |   -5.16 1777 |  Bradley
1917  Noelia Mourino            =  -0.66       95  |   -0.42 1877 |   -0.24 1810 |   +1.40 1298 |  San Francisco
1918  Elauni Bennett            =  -0.67      189  |   -0.36 1812 |   -0.31 1887 |   -9.55 2053 |  Kansas City
1919  Jovana Spasovski          =  -0.67       96  |   -0.76 2255 |   +0.09 1428 |  -16.32 2430 |  Tarleton St.
1920  Grace Sundback            =  -0.67      103  |   -0.96 2420 |   +0.29 1191 |   -6.43 1859 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Desireck Nieves           =  -0.67      218  |   -1.03 2479 |   +0.36 1104 |  -15.40 2376 |  Stetson
1922  Laia Crespin Pastor       =  -0.67      170  |   -0.25 1714 |   -0.42 2007 |   +0.60 1380 |  VCU
1923  Avani Tella               =  -0.67      104  |   -1.51 2769 |   +0.83  684 |   -4.52 1735 |  Mercer
1924  Eirny Erinugha            =  -0.67       68  |   -0.81 2292 |   +0.14 1385 |  -11.73 2182 |  Columbia
1925  Mirembe Twehamye Montanan =  -0.67      180  |   +0.66  892 |   -1.33 2730 |  -16.42 2433 |  Utah St.
1926  Grace Hintz               =  -0.68      130  |   +0.95  685 |   -1.62 2825 |   -3.63 1669 |  Weber St.
1927  Maria Sánchez Pitarch     =  -0.68      175  |   -0.54 2012 |   -0.14 1707 |   -9.12 2023 |  Canisius
1928  Kendall Barnes            =  -0.68       87  |   -0.43 1881 |   -0.26 1832 |   -7.47 1923 |  Milwaukee
1929  Elizabeth Gentry          =  -0.69      157  |   -1.66 2832 |   +0.98  582 |   -7.16 1900 |  Utah Valley
1930  Jermesha Frierson         =  -0.69      165  |   -0.82 2298 |   +0.13 1393 |   -2.36 1597 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Lea Vukic                 =  -0.69      124  |   -1.27 2643 |   +0.58  902 |   +1.34 1307 |  Yale
1932  Teriyah McFadden          =  -0.69      187  |   -1.69 2838 |   +1.00  560 |  -16.63 2442 |  LIU
1933  Audrey Shields            =  -0.69      117  |   -0.61 2097 |   -0.08 1628 |   -3.53 1663 |  Providence
1934  Sira Diarra               =  -0.69       77  |   -0.83 2311 |   +0.14 1373 |   -1.89 1564 |  Robert Morris
1935  April Edwards             =  -0.69      163  |   -0.06 1542 |   -0.63 2229 |   -5.74 1821 |  Howard
1936  Belle Bramer              =  -0.69       78  |   -0.32 1782 |   -0.37 1952 |  -10.71 2128 |  Lehigh
1937  Abbie Boutilier           =  -0.69      171  |   -1.83 2866 |   +1.14  477 |  -16.15 2420 |  Eastern Ill.
1938  Kyra Perkins              =  -0.69      106  |   +0.08 1431 |   -0.78 2339 |   -4.37 1727 |  Ga. Southern
1939  Jessie Joaquim            =  -0.69      187  |   -0.95 2417 |   +0.26 1231 |   -9.72 2070 |  Akron
1940  McKenna Johnson           =  -0.70       89  |   -0.75 2242 |   +0.05 1475 |   -6.71 1882 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Emilie Beggs              =  -0.70       76  |   +0.29 1217 |   -0.98 2521 |   -0.46 1458 |  San Francisco
1942  Karson Martin             =  -0.70      238  |   +0.13 1384 |   -0.83 2393 |   -9.45 2044 |  Tennessee Tech
1943  Shelcie LeBlanc           =  -0.70      101  |   -0.69 2184 |   -0.01 1555 |   -7.22 1906 |  Nicholls
1944  Charlotte Abraham         =  -0.70      164  |   -0.40 1846 |   -0.31 1886 |   -9.78 2073 |  Washington St.
1945  Amany Lopez               =  -0.70       80  |   -0.62 2105 |   -0.08 1642 |  -14.30 2317 |  UNC Asheville
1946  Corniya Clay              =  -0.71      111  |   -0.98 2437 |   +0.28 1209 |  -11.05 2146 |  Canisius
1947  Mia Broom                 =  -0.71      234  |   +0.39 1109 |   -1.10 2595 |   -4.68 1750 |  Columbia
1948  Terren Coffil             =  -0.71      162  |   +0.32 1173 |   -1.04 2553 |  -10.09 2102 |  South Alabama
1949  ALEX.CROUSE               =  -0.71       93  |   -0.48 1937 |   -0.23 1807 |  -15.59 2385 |  SFA
1950  Markayla Holland          =  -0.71      203  |   -0.69 2181 |   -0.03 1575 |   -3.92 1698 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Laila Abdurraqib          =  -0.71      139  |   +0.50 1007 |   -1.22 2672 |   -8.09 1961 |  New Mexico
1952  Daria Shishkina           =  -0.71      196  |   -0.27 1733 |   -0.44 2038 |   -4.53 1739 |  UAlbany
1953  Nora Arozena              =  -0.71       72  |   -1.29 2653 |   +0.58  909 |   -4.74 1755 |  Boston College
1954  Maria Messling            =  -0.72      112  |   -0.59 2073 |   -0.12 1679 |   -4.10 1711 |  Western Ill.
1955  Nuria Ausaverri           =  -0.72      103  |   +0.16 1344 |   -0.88 2441 |   -0.70 1473 |  Boston College
1956  Makayla Minshall          =  -0.72      131  |   -0.25 1713 |   -0.47 2061 |  -15.77 2397 |  Queens (NC)
1957  Teresa Kiewiet            =  -0.72       73  |   -0.82 2296 |   +0.10 1427 |  -15.37 2374 |  Lafayette
1958  Mya Kone                  =  -0.72      231  |   -0.96 2422 |   +0.24 1255 |   -6.24 1853 |  Middle Tenn.
1959  Rubi Gray                 =  -0.72      119  |   -0.26 1715 |   -0.47 2065 |   +1.32 1310 |  Fresno St.
1960  SAMIAH.PUCKETT            =  -0.73       76  |   -0.75 2247 |   +0.03 1503 |   -8.74 1996 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Fabiana Poindujour        =  -0.73      163  |   -0.17 1637 |   -0.55 2153 |  -10.75 2131 |  LIU
1962  Bailey Tabeling           =  -0.73      128  |   -0.27 1734 |   -0.46 2055 |   -3.46 1658 |  Ohio
1963  Anna Campanelli           =  -0.73       80  |   -1.13 2556 |   +0.39 1081 |  -12.55 2222 |  Kent St.
1964  Jayla Hearp               =  -0.73      123  |   -0.31 1766 |   -0.43 2025 |   -9.42 2042 |  East Carolina
1965  Neso Anisiobi             =  -0.73      141  |   +0.25 1255 |   -0.98 2523 |  -11.63 2173 |  Little Rock
1966  Caroline Mullins          =  -0.73       76  |   +0.39 1104 |   -1.13 2617 |  -18.46 2539 |  Coastal Carolina
1967  Ada Anamekwe              =  -0.73      179  |   -0.98 2431 |   +0.24 1247 |   -3.89 1697 |  Mercer
1968  Mimi Moon                 =  -0.73       75  |   -0.44 1902 |   -0.29 1872 |  -12.73 2231 |  Cal St. Fullerton
1969  Mylie Wilkison            =  -0.74       66  |   +0.35 1149 |   -1.08 2585 |   -6.52 1864 |  IU Indy
1970  Joi Johnson               =  -0.74       73  |   -0.02 1502 |   -0.72 2304 |  -19.28 2581 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Madison Ohm               =  -0.74      224  |   -0.09 1565 |   -0.65 2250 |   -7.42 1922 |  Marist
1972  Da'Naya Ross              =  -0.74      169  |   +0.34 1159 |   -1.08 2584 |  -10.22 2107 |  Grambling
1973  Cam Ward                  =  -0.74      145  |   +0.43 1075 |   -1.17 2644 |   -9.65 2064 |  Jacksonville St.
1974  Mary-Kate Tshibuabua      =  -0.75      204  |   +0.21 1296 |   -0.95 2500 |   -0.44 1454 |  George Mason
1975  Tatum Brown               =  -0.75      138  |   +0.26 1246 |   -1.00 2536 |   -7.84 1942 |  Jacksonville
1976  Abigail Holtman           =  -0.75      180  |   -0.68 2171 |   -0.07 1624 |   -4.30 1724 |  Mercer
1977  Rose Azmoudeh             =  -0.75      152  |   -0.08 1558 |   -0.67 2264 |   -5.47 1801 |  Boston U.
1978  Asianae Nicholson         =  -0.75      130  |   -0.70 2194 |   -0.05 1611 |  -15.62 2386 |  Alabama A&M
1979  Breah Franks              =  -0.75       74  |   -0.63 2122 |   -0.12 1678 |  -13.22 2251 |  Queens (NC)
1980  Anilys Rolon              =  -0.75      171  |   -0.70 2198 |   -0.05 1609 |   -5.72 1819 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Anna Habra                =  -0.76      149  |   -1.06 2504 |   +0.31 1169 |  -18.44 2537 |  Eastern Mich.
1982  Otaifo Esenabhalu         =  -0.76      124  |   -0.31 1765 |   -0.45 2047 |   +4.65 1089 |  North Texas
1983  Karolina Ulan             =  -0.76       71  |   -0.46 1918 |   -0.30 1877 |  -13.48 2260 |  Arizona
1984  Alex Pirog                =  -0.76       90  |   -0.54 2005 |   -0.22 1792 |  -11.46 2163 |  Northern Colo.
1985  Lena Walz                 =  -0.76      192  |   -0.53 2000 |   -0.23 1799 |   -9.05 2018 |  Mercyhurst
1986  Dylande Innocent          =  -0.77       89  |   +0.35 1141 |   -1.12 2613 |  -17.49 2487 |  Presbyterian
1987  Ella Wedin                =  -0.77       82  |   -0.75 2238 |   -0.02 1569 |   -9.35 2037 |  Saint Mary's (CA)
1988  Allison Clarke            =  -0.77      164  |   +1.11  594 |   -1.88 2898 |   +6.32  976 |  LMU (CA)
1989  Olivia Grgicevich Lassey  =  -0.77      173  |   -0.77 2266 |   +0.00 1536 |   -3.89 1696 |  Manhattan
1990  Mikaylah Manley           =  -0.77       84  |   -0.19 1653 |   -0.59 2180 |   -6.68 1876 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sophia Loden              =  -0.77      139  |   -0.41 1863 |   -0.36 1947 |  -11.73 2183 |  Southern Ind.
1992  Eva DeChent               =  -0.78      213  |   -0.89 2361 |   +0.11 1419 |   +0.46 1389 |  San Diego St.
1993  Kaylen Reed               =  -0.78      185  |   -0.36 1813 |   -0.42 2012 |   -3.28 1649 |  Western Ill.
1994  Gracie Gallegos           =  -0.78      187  |   -0.67 2163 |   -0.10 1660 |   -1.31 1516 |  UC Irvine
1995  Cora Olsen                =  -0.78      147  |   -0.87 2345 |   +0.09 1437 |   -6.40 1857 |  Omaha
1996  Tayla Barros              =  -0.78      119  |   -1.36 2695 |   +0.58  907 |  -16.28 2426 |  Troy
1997  Christina Liggio          =  -0.78      102  |   -0.45 1908 |   -0.33 1912 |   -7.98 1955 |  Navy
1998  Tiarna Chambers-Desmond   =  -0.78       95  |   -0.62 2112 |   -0.16 1719 |   -1.32 1520 |  UNC Greensboro
1999  Mame Kane                 =  -0.78      110  |   -1.00 2454 |   +0.22 1280 |  -29.40 2852 |  Texas Southern
2000  Gabriella Morales         =  -0.79      113  |   -0.48 1932 |   -0.31 1889 |  -10.97 2141 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Maya Woodson              =  -0.79      127  |   -1.08 2513 |   +0.29 1193 |  -13.27 2256 |  Hampton
2002  Teyahna Bond              =  -0.79      142  |   +0.05 1465 |   -0.84 2410 |  -11.85 2187 |  Hawaii
2003  Aeris Macon               =  -0.79      102  |   -0.44 1901 |   -0.35 1937 |   -9.75 2072 |  Grambling
2004  Elyse Mitchell            =  -0.80       83  |   -0.46 1920 |   -0.33 1910 |  -18.73 2559 |  CSU Bakersfield
2005  Akilah Shelton            =  -0.80      160  |   -1.34 2685 |   +0.55  937 |   -7.01 1896 |  Bethune-Cookman
2006  Morgan Borgstadt          =  -0.80      165  |   -1.55 2789 |   +0.75  752 |  -13.24 2253 |  UIW
2007  MG Talle                  =  -0.80      178  |   -0.99 2443 |   +0.20 1313 |   -3.67 1672 |  Dayton
2008  Jenna Cook                =  -0.80       81  |   -0.63 2118 |   -0.17 1735 |  -14.28 2316 |  Central Ark.
2009  Angela Le Faou            =  -0.80      119  |   -0.01 1495 |   -0.80 2359 |  -11.14 2147 |  Loyola Chicago
2010  Caydence Hadley           =  -0.80      214  |   +0.15 1360 |   -0.95 2497 |   -2.63 1610 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Cristina Osazuwa          =  -0.80       85  |   -0.56 2037 |   -0.25 1822 |   +0.88 1357 |  Kansas St.
2012  Carly Sweazie             =  -0.80       82  |   -0.49 1950 |   -0.32 1897 |   -4.55 1742 |  NJIT
2013  Alex Covill               =  -0.81      135  |   -0.63 2119 |   -0.18 1739 |  -12.08 2199 |  Washington St.
2014  Nia Chima                 =  -0.81      151  |   -0.75 2243 |   -0.06 1613 |   -1.66 1546 |  UMass Lowell
2015  Mariah Sain               =  -0.81      206  |   -0.02 1503 |   -0.79 2357 |   -5.62 1812 |  Charlotte
2016  Olivia Kulyk              =  -0.81      114  |   -0.54 2019 |   -0.27 1848 |  -10.80 2133 |  Fordham
2017  Sarah Baker               =  -0.81       95  |   -0.32 1781 |   -0.49 2089 |   -3.86 1689 |  Youngstown St.
2018  Kyaija Stewart            =  -0.82       85  |   -0.62 2108 |   -0.19 1760 |  -15.96 2411 |  Presbyterian
2019  Aiyanna Culver            =  -0.82       76  |   -0.20 1667 |   -0.61 2208 |  -12.17 2201 |  ULM
2020  Mia Hammonds              =  -0.82      144  |   -0.30 1763 |   -0.52 2120 |   -3.37 1654 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Miya Giles-Jones          =  -0.82       87  |   -0.08 1557 |   -0.74 2318 |  -18.97 2570 |  Florida A&M
2022  Addison Rhodes            =  -0.82      139  |   -0.46 1917 |   -0.36 1944 |   -3.29 1650 |  Fairfield
2023  Eva Love                  =  -0.82      108  |   -0.71 2205 |   -0.11 1670 |   -0.90 1485 |  Air Force
2024  Ana Zesati                =  -0.82      105  |   -0.64 2126 |   -0.19 1751 |   -4.97 1770 |  Manhattan
2025  Evelini Smith             =  -0.82      114  |   +0.94  686 |   -1.77 2864 |   -3.60 1665 |  Oregon St.
2026  Unique Horton             =  -0.83      141  |   -0.56 2049 |   -0.26 1838 |   -6.50 1862 |  Ga. Southern
2027  Alexa Washington          =  -0.83      152  |   -0.26 1723 |   -0.56 2164 |   -4.18 1715 |  North Florida
2028  Chikae Desdunes           =  -0.83      111  |   -1.30 2657 |   +0.47 1002 |   +5.72 1020 |  Rutgers
2029  Ava Locklear              =  -0.83      203  |   -0.87 2347 |   +0.04 1490 |   +1.28 1314 |  NJIT
2030  Millie Perry              =  -0.83       67  |   -0.27 1732 |   -0.56 2156 |  -13.27 2255 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Lexi Sepulveda            =  -0.83      116  |   -1.12 2547 |   +0.28 1199 |   -9.81 2076 |  Southern Ind.
2032  Catherine Gilwee          =  -0.83      254  |   +1.40  442 |   -2.24 2957 |   -1.75 1555 |  Vermont
2033  Mya Nicholson             =  -0.83      116  |   -0.95 2415 |   +0.12 1410 |  -14.02 2298 |  UNI
2034  Dianna Blake              =  -0.83       98  |   -0.96 2421 |   +0.12 1402 |  -26.40 2795 |  N.C. Central
2035  Asa Wolfram               =  -0.83       99  |   -1.24 2622 |   +0.40 1070 |   -3.64 1670 |  Idaho St.
2036  Bella Edwards             =  -0.84       69  |   +0.04 1469 |   -0.88 2439 |  -12.76 2232 |  Kansas City
2037  Noelle Anthon             =  -0.84       72  |   -0.89 2368 |   +0.06 1470 |   -0.15 1439 |  Marquette
2038  Demya Porter              =  -0.84       95  |   -0.48 1933 |   -0.36 1940 |  -24.71 2756 |  Southern U.
2039  Elyse MacDonough          =  -0.84      134  |   -0.20 1662 |   -0.64 2239 |   -0.89 1484 |  St. Bonaventure
2040  Olivia Tredrea            =  -0.84       72  |   -0.05 1526 |   -0.79 2356 |  -15.67 2389 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Avery Waddington          =  -0.84      131  |   +0.29 1206 |   -1.14 2625 |  -17.45 2484 |  Montana
2042  Jordan Meulemans          =  -0.84      206  |   +0.99  658 |   -1.83 2883 |   -1.37 1526 |  Marquette
2043  Naiya Carney              =  -0.85       96  |   -1.19 2596 |   +0.35 1124 |  -22.70 2698 |  A&M-Corpus Christi
2044  Valencia Fontenelle-Posso =  -0.85      208  |   +0.02 1475 |   -0.87 2434 |  -17.77 2506 |  McNeese
2045  Kayte-Madison Bjornstad   =  -0.85      149  |   -0.24 1706 |   -0.60 2199 |  -17.57 2493 |  Samford
2046  Claire Gregwer            =  -0.85      246  |   -0.39 1837 |   -0.46 2058 |   -4.51 1734 |  Purdue Fort Wayne
2047  Alex Brown                =  -0.85       82  |   -0.66 2152 |   -0.18 1746 |   -0.27 1446 |  Stony Brook
2048  Lea Bartelme              =  -0.85      108  |   -0.45 1911 |   -0.40 1983 |   +6.42  967 |  Maryland
2049  Felicia Jacobs            =  -0.85      108  |   -1.45 2741 |   +0.60  883 |  -10.23 2108 |  Hofstra
2050  Ny'Keria Flowers          =  -0.85       65  |   -0.33 1786 |   -0.53 2132 |  -18.43 2535 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Laia Izquierdo Altimira   =  -0.86      114  |   -1.34 2683 |   +0.49  992 |   -5.33 1789 |  Manhattan
2052  Catalina Roco             =  -0.86       69  |   -1.19 2597 |   +0.33 1139 |  -19.08 2573 |  Utah St.
2053  Sophia Dignadice          =  -0.86       91  |   +0.29 1208 |   -1.15 2636 |  -12.34 2210 |  CSUN
2054  Ema Rychtecka             =  -0.86      134  |   +0.63  910 |   -1.49 2785 |  -10.41 2116 |  Delaware
2055  Ineivi Plata              =  -0.86      188  |   -0.56 2046 |   -0.30 1884 |  -15.86 2402 |  Saint Peter's
2056  Ciniya Moore              =  -0.87      127  |   -0.18 1642 |   -0.69 2279 |   -0.95 1489 |  Yale
2057  Morgan Sieper             =  -0.87      170  |   -0.16 1629 |   -0.71 2290 |  -11.75 2185 |  Tennessee Tech
2058  Hailey Smith              =  -0.87       86  |   -0.64 2129 |   -0.23 1808 |  -11.53 2166 |  IU Indy
2059  Ashley Chea               =  -0.87      240  |   -0.13 1605 |   -0.75 2325 |   -0.47 1459 |  Princeton
2060  Zahara Bishop             =  -0.88       66  |   +0.21 1291 |   -1.09 2589 |   -0.44 1455 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Kiyah Lewis               =  -0.88       65  |   -0.47 1928 |   -0.41 1993 |   -9.97 2089 |  Ga. Southern
2062  Mia Gaines                =  -0.88       73  |   -0.72 2214 |   -0.16 1729 |   -7.01 1895 |  Southern Ill.
2063  Stephany Goncalves        =  -0.88      138  |   -0.64 2133 |   -0.24 1817 |  -14.06 2300 |  Tarleton St.
2064  Giselle Eke               =  -0.88       93  |   +0.22 1274 |   -1.11 2601 |  -17.17 2464 |  West Florida
2065  Rania Curry               =  -0.89      109  |   -0.41 1869 |   -0.47 2069 |  -18.57 2549 |  N.C. A&T
2066  Camri Hobbs               =  -0.89      100  |   -0.48 1946 |   -0.40 1989 |   +0.58 1381 |  Western Caro.
2067  Madison Bob               =  -0.89      181  |   -0.01 1500 |   -0.87 2436 |   -2.36 1595 |  George Mason
2068  Myah Hazelton             =  -0.89       99  |   -1.65 2828 |   +0.75  754 |   +8.29  851 |  Rice
2069  Sanyiah Littlejohn        =  -0.90      113  |   +0.62  924 |   -1.51 2790 |  -12.02 2195 |  Delaware
2070  Lucia Navarro             =  -0.90       98  |   -0.69 2188 |   -0.21 1777 |  -16.85 2453 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Talia Harris              =  -0.91      146  |   -0.54 2007 |   -0.37 1953 |   -9.17 2026 |  Kent St.
2072  Anyra Wilson              =  -0.91      226  |   -1.05 2500 |   +0.15 1371 |   -7.72 1936 |  Nicholls
2073  Laura Molnárová           =  -0.91      106  |   +0.33 1166 |   -1.24 2688 |  -20.96 2642 |  LIU
2074  Wilma Tuomi               =  -0.91      141  |   -1.07 2511 |   +0.16 1352 |   -6.56 1868 |  Iona
2075  Maya Summerville          =  -0.91       89  |   -1.05 2490 |   +0.14 1384 |   -7.90 1945 |  Northeastern
2076  Kayanna Cox               =  -0.91      142  |   +0.06 1458 |   -0.97 2514 |  -13.57 2272 |  UIW
2077  Malvina Haziri            =  -0.91       91  |   -0.50 1956 |   -0.42 2006 |  -13.53 2267 |  Washington St.
2078  Autumn Simon              =  -0.91      115  |   -1.16 2579 |   +0.25 1241 |  -22.76 2700 |  Delaware St.
2079  Catie Klemm               =  -0.91       70  |   -0.58 2058 |   -0.34 1917 |  -14.84 2348 |  Marist
2080  Sofia Moschen             =  -0.91       71  |   -1.07 2506 |   +0.15 1364 |  -21.59 2662 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Elana Weisman             =  -0.91      218  |   -0.05 1533 |   -0.86 2424 |   -0.17 1440 |  Bucknell
2082  Sophia Pearl              =  -0.92      151  |   +0.14 1369 |   -1.06 2560 |   -0.21 1445 |  Furman
2083  Arissa Jenkins            =  -0.92       75  |   -0.18 1641 |   -0.74 2317 |  -13.87 2290 |  Kennesaw St.
2084  Jessica Borders           =  -0.92       72  |   -0.09 1572 |   -0.82 2385 |  -19.46 2593 |  UTRGV
2085  Samari Taylor             =  -0.92      140  |   -0.64 2128 |   -0.28 1859 |  -14.20 2310 |  Coppin St.
2086  Claudia Lazaro            =  -0.92      143  |   -0.77 2259 |   -0.15 1714 |  -11.72 2181 |  New Haven
2087  Shakirah Edwards          =  -0.92      171  |   -1.37 2699 |   +0.45 1026 |  -14.94 2350 |  Troy
2088  Ellery Minch              =  -0.92       73  |   -0.50 1969 |   -0.42 2010 |  -10.98 2142 |  Western Ky.
2089  Danijela Kujovic          =  -0.92       82  |   -0.22 1688 |   -0.70 2287 |  -17.58 2494 |  Long Beach St.
2090  Kailani Lindsey           =  -0.93      139  |   -0.44 1904 |   -0.48 2080 |   +0.96 1352 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Laura Ring                =  -0.93      137  |   -0.21 1676 |   -0.71 2295 |   -4.80 1761 |  Manhattan
2092  Ema Karim                 =  -0.93      118  |   -0.01 1498 |   -0.92 2472 |   -9.28 2029 |  Hofstra
2093  Savannah Curry            =  -0.93      123  |   -0.64 2136 |   -0.29 1864 |   -0.56 1463 |  South Fla.
2094  Mia Gestosani             =  -0.93      224  |   -1.61 2817 |   +0.68  823 |   +1.60 1277 |  NJIT
2095  Ella Mahaffey             =  -0.94      131  |   -0.85 2330 |   -0.09 1644 |   -9.39 2038 |  Colgate
2096  Arlisha Boston            =  -0.94       87  |   -0.82 2299 |   -0.12 1677 |  -16.14 2418 |  Hampton
2097  Audrey Bhesania           =  -0.94      103  |   -0.78 2277 |   -0.16 1716 |  -10.77 2132 |  Saint Mary's (CA)
2098  Alli Harness              =  -0.94       84  |   -0.85 2334 |   -0.08 1640 |   -4.06 1708 |  Western Mich.
2099  Kylie Morris              =  -0.94      117  |   -0.71 2206 |   -0.22 1793 |  -15.16 2359 |  LIU
2100  Kylee Hunt                =  -0.94      212  |   -1.77 2852 |   +0.83  686 |   -9.53 2050 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Indya Davis               =  -0.94      161  |   -1.22 2616 |   +0.28 1213 |  -24.86 2761 |  Central Mich.
2102  Camille Wiley             =  -0.94      117  |   -1.26 2639 |   +0.32 1150 |  -24.31 2748 |  LIU
2103  Ashanti Dias              =  -0.94       88  |   -1.00 2453 |   +0.06 1461 |  -18.54 2544 |  Long Beach St.
2104  Tamara Ortiz              =  -0.94       69  |   -0.31 1770 |   -0.63 2227 |  -17.22 2469 |  Southern Ind.
2105  Amiyah Ferguson           =  -0.95      114  |   -1.08 2516 |   +0.13 1389 |   -5.61 1811 |  Bethune-Cookman
2106  Chloe Chard Peloquin      =  -0.95      113  |   -1.04 2482 |   +0.09 1429 |  -20.16 2611 |  UT Martin
2107  Eva Wilkerson             =  -0.95      178  |   -1.64 2823 |   +0.69  808 |   -9.60 2057 |  Towson
2108  Talia Kemp                =  -0.95      166  |   -0.22 1691 |   -0.72 2306 |  -12.57 2224 |  Little Rock
2109  Charish Thompson          =  -0.95      141  |   -0.79 2280 |   -0.16 1731 |   -7.04 1898 |  Charlotte
2110  Tabi Clark                =  -0.95       88  |   -1.51 2774 |   +0.56  929 |   -9.62 2060 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Tracey Bershers           =  -0.95      112  |   -0.54 2006 |   -0.42 2003 |  -11.03 2144 |  Kennesaw St.
2112  Va'Nyah Otey              =  -0.95      137  |   -0.37 1818 |   -0.59 2178 |  -11.66 2176 |  Central Conn. St.
2113  Asia Wilson               =  -0.95      248  |   -0.50 1958 |   -0.46 2052 |   -5.93 1835 |  Buffalo
2114  Shayla Cordis             =  -0.95       87  |   -0.35 1801 |   -0.61 2200 |  -17.64 2497 |  Northern Ariz.
2115  Taryn Bond                =  -0.95      126  |   -1.06 2502 |   +0.11 1421 |  -11.88 2191 |  Hawaii
2116  Jayda Queeley             =  -0.96       81  |   -0.38 1827 |   -0.58 2174 |   -2.15 1581 |  San Francisco
2117  Jaeda Wilson              =  -0.96      139  |   -0.64 2127 |   -0.32 1900 |   -5.06 1774 |  George Washington
2118  Savannah Davis            =  -0.96      213  |   +0.61  932 |   -1.57 2808 |  -11.23 2152 |  Tennessee Tech
2119  Parris Parham             =  -0.96      175  |   -0.47 1929 |   -0.48 2084 |   -1.08 1500 |  West Ga.
2120  Mylee Stiefel             =  -0.96       75  |   -1.48 2758 |   +0.52  957 |  -10.28 2110 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Isa Grant                 =  -0.96      100  |   +0.93  693 |   -1.89 2902 |  -10.89 2138 |  Navy
2122  Gentry Baldwin            =  -0.96      246  |   -0.05 1528 |   -0.91 2465 |  -15.45 2380 |  Oral Roberts
2123  Savannah Robinson-Holmes  =  -0.96      123  |   -1.10 2533 |   +0.14 1376 |   -1.18 1508 |  UNC Greensboro
2124  Drew Alexander            =  -0.96       78  |   -0.55 2026 |   -0.41 1999 |  -22.18 2676 |  N.C. A&T
2125  Anna McCarn               =  -0.96      122  |   -1.31 2660 |   +0.35 1128 |  -15.58 2384 |  Lindenwood
2126  Damara Allen              =  -0.97      134  |   -0.54 2017 |   -0.42 2020 |   -5.38 1793 |  UTSA
2127  Layla Gold                =  -0.97      138  |   -0.66 2150 |   -0.31 1885 |  -16.81 2448 |  Oakland
2128  Ryann Jennings            =  -0.97      210  |   -0.03 1515 |   -0.93 2485 |   -3.13 1646 |  Lehigh
2129  Raegan Starks             =  -0.97      156  |   +0.17 1334 |   -1.14 2631 |  -12.61 2227 |  Tennessee St.
2130  Kennedy Herrig            =  -0.97       69  |   -0.51 1977 |   -0.46 2057 |   -9.86 2081 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Alena Cofield             =  -0.98       98  |   -0.60 2083 |   -0.37 1960 |   -9.60 2056 |  Rider
2132  Quinn Boettinger          =  -0.98      108  |   -0.58 2062 |   -0.40 1984 |  -10.75 2129 |  Navy
2133  KK Brodie                 =  -0.98      171  |   -0.78 2276 |   -0.20 1773 |  -16.81 2449 |  Belmont
2134  Ongolea Afu               =  -0.98       86  |   -0.38 1830 |   -0.60 2196 |   -4.98 1771 |  West Ga.
2135  Maren Schmotzer           =  -0.98      139  |   -1.05 2498 |   +0.07 1452 |  -13.23 2252 |  UNI
2136  Sara Barhoum              =  -0.98      149  |   -0.09 1569 |   -0.89 2451 |  -11.58 2169 |  Portland St.
2137  Mariah Cross              =  -0.98      129  |   -0.21 1672 |   -0.78 2341 |   -2.48 1603 |  Temple
2138  Kiera Neal                =  -0.99       86  |   -1.13 2561 |   +0.15 1367 |  -10.08 2101 |  Bethune-Cookman
2139  Caitlyn Jones             =  -0.99      338  |   +0.32 1180 |   -1.30 2717 |   +4.24 1108 |  UCF
2140  Kearra Jones              =  -0.99      124  |   -0.91 2379 |   -0.08 1641 |   -7.20 1905 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  PATIENCE JOHN             =  -0.99       64  |   -0.32 1778 |   -0.67 2266 |  -28.66 2830 |  UMES
2142  Jada Cook                 =  -0.99      105  |   +0.06 1457 |   -1.05 2557 |   -2.24 1584 |  Stony Brook
2143  Kyla Hayes                =  -0.99      120  |   +0.14 1374 |   -1.13 2619 |   -3.02 1637 |  St. Bonaventure
2144  Destinee Salgado          =  -0.99       71  |   +0.08 1436 |   -1.07 2577 |  -12.45 2216 |  Charlotte
2145  Juju Leroux               =  -1.00      190  |   -1.55 2787 |   +0.55  932 |   -8.85 2005 |  Fla. Atlantic
2146  Dani Guedet               =  -1.00      107  |   -0.02 1504 |   -0.98 2522 |  -15.77 2396 |  Valparaiso
2147  Mia Davis                 =  -1.00      199  |   -0.22 1679 |   -0.78 2351 |   -6.41 1858 |  Old Dominion
2148  Nora Ezike                =  -1.00      229  |   -0.35 1808 |   -0.65 2249 |   -7.22 1908 |  Stanford
2149  Erin Edmonds              =  -1.01      158  |   -0.41 1866 |   -0.59 2192 |   +1.24 1321 |  New Hampshire
2150  Lisa Thompson             =  -1.01      161  |   -0.48 1943 |   -0.53 2133 |  -19.28 2582 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Faye Williams             =  -1.01      124  |   -0.90 2372 |   -0.12 1675 |  -17.98 2513 |  Southeast Mo. St.
2152  Lilli Barnes              =  -1.01      189  |   +0.33 1169 |   -1.34 2736 |  -14.55 2330 |  Ball St.
2153  Avril Smith               =  -1.02      125  |   +0.41 1092 |   -1.42 2764 |   -9.30 2033 |  Omaha
2154  Kamryn Corporan           =  -1.02      172  |   -0.10 1583 |   -0.91 2466 |   -8.88 2007 |  Jacksonville St.
2155  Britiya Curtis            =  -1.02      232  |   -1.05 2487 |   +0.03 1504 |   -8.04 1958 |  Nicholls
2156  Anistan Leu               =  -1.02       73  |   -0.43 1890 |   -0.59 2185 |  -11.23 2155 |  Omaha
2157  Trinity Massenberg        =  -1.02      129  |   -0.41 1861 |   -0.61 2207 |   -4.56 1744 |  George Mason
2158  Angel Jones               =  -1.02      135  |   -1.19 2592 |   +0.16 1346 |  -10.10 2103 |  Hofstra
2159  Sydney Pettis             =  -1.03       79  |   -0.94 2409 |   -0.09 1643 |  -34.31 2921 |  Texas Southern
2160  Summer Faleafa            =  -1.03      163  |   -1.17 2583 |   +0.14 1380 |   -9.50 2047 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Laryn Scott               =  -1.03      176  |   -0.60 2086 |   -0.43 2026 |   -6.93 1890 |  Nicholls
2162  Arynn Finley              =  -1.03      145  |   -1.56 2794 |   +0.52  958 |   -8.81 2002 |  Arizona
2163  Alexis Davis              =  -1.04      112  |   -1.87 2874 |   +0.84  680 |   -9.57 2055 |  Norfolk St.
2164  Stephanie Utomi           =  -1.04      167  |   -1.07 2508 |   +0.03 1497 |   -9.65 2065 |  Detroit Mercy
2165  Denika Lightbourne        =  -1.04      173  |   -0.86 2336 |   -0.18 1742 |   -9.09 2020 |  FGCU
2166  Janyah Bohanon            =  -1.04      230  |   +0.05 1460 |   -1.09 2590 |  -15.83 2400 |  Eastern Ill.
2167  Jasmine Fearne            =  -1.04      102  |   +0.33 1167 |   -1.37 2742 |  -16.03 2414 |  Wright St.
2168  Madison Ayers             =  -1.04      174  |   +0.34 1153 |   -1.38 2744 |  -14.25 2314 |  Southeast Mo. St.
2169  Bojana Radnjic            =  -1.04      156  |   -1.51 2770 |   +0.46 1011 |   -3.81 1687 |  Idaho St.
2170  Kailee Beaudion-Foliaki   =  -1.04      137  |   -0.39 1838 |   -0.65 2251 |   -5.55 1806 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Kelsey Langston           =  -1.05      142  |   -0.67 2157 |   -0.38 1964 |  -11.62 2172 |  Cornell
2172  Lili Harrison             =  -1.05       72  |   -1.20 2600 |   +0.15 1368 |  -13.93 2294 |  Wichita St.
2173  Frances Ulysse            =  -1.05      153  |   +0.81  772 |   -1.86 2894 |   -9.66 2066 |  Delaware
2174  Tyja Beans                =  -1.05      115  |   -0.19 1661 |   -0.85 2417 |  -10.59 2120 |  Col. of Charleston
2175  Kayla Lee                 =  -1.05       79  |   -0.83 2306 |   -0.22 1794 |  -14.13 2305 |  Bethune-Cookman
2176  Carla Ramirez             =  -1.05      206  |   -0.56 2051 |   -0.49 2087 |  -12.42 2213 |  New Haven
2177  Zyriah Price              =  -1.05      120  |   -0.50 1965 |   -0.55 2148 |   -9.64 2063 |  Hawaii
2178  Megan Campbell            =  -1.05       87  |   +0.26 1238 |   -1.32 2724 |  -15.21 2362 |  Wright St.
2179  Kelian Cedano             =  -1.06      106  |   -0.13 1609 |   -0.93 2480 |  -12.57 2225 |  Hofstra
2180  Jade Clack                =  -1.06      171  |   -0.69 2174 |   -0.37 1957 |   +8.86  826 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kitali Youmans            =  -1.06      110  |   -0.69 2179 |   -0.37 1958 |  -15.33 2372 |  Chicago St.
2182  Ify Nwaobi                =  -1.06      120  |   -1.03 2471 |   -0.04 1590 |   -9.87 2082 |  Liberty
2183  Sol Depetris              =  -1.06      107  |   +0.24 1263 |   -1.30 2718 |   -2.97 1633 |  Bowling Green
2184  Angelina Nice             =  -1.07      157  |   -0.55 2025 |   -0.52 2121 |  -13.72 2282 |  Radford
2185  Jade Crook                =  -1.07      129  |   -0.56 2040 |   -0.51 2107 |   +4.71 1084 |  Colorado
2186  Jacei Denley              =  -1.07      171  |   -0.73 2218 |   -0.34 1923 |  -17.21 2468 |  Lamar University
2187  Anna Becker               =  -1.07      191  |   -0.67 2159 |   -0.40 1982 |   -4.19 1716 |  Drake
2188  Maleyni Tolliver          =  -1.07      139  |   -0.16 1632 |   -0.91 2458 |  -16.84 2451 |  San Jose St.
2189  Kaylea Lacey              =  -1.08      166  |   -0.35 1803 |   -0.73 2309 |   -9.97 2090 |  Wichita St.
2190  Zoe Richardson            =  -1.08       78  |   -1.05 2495 |   -0.03 1579 |  -14.14 2306 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Zoe Guice                 =  -1.08      223  |   -0.41 1865 |   -0.67 2261 |  -17.85 2509 |  Eastern Mich.
2192  Sana'a Garrett            =  -1.08      131  |   -0.89 2367 |   -0.19 1759 |  -11.20 2150 |  Norfolk St.
2193  Frances Anyakudo          =  -1.08       75  |   -1.00 2452 |   -0.08 1639 |  -27.90 2822 |  Alcorn
2194  Violet McNece             =  -1.09      225  |   -1.63 2821 |   +0.54  941 |  -12.18 2202 |  Lindenwood
2195  Audrey Chen               =  -1.09      146  |   -0.59 2070 |   -0.50 2097 |   -9.01 2013 |  Cornell
2196  Jazlyn Powell             =  -1.09       70  |   -0.70 2193 |   -0.39 1976 |  -20.78 2639 |  Lindenwood
2197  Brooklyn Fely             =  -1.09      140  |   -0.39 1840 |   -0.70 2281 |   -5.22 1783 |  Southern Utah
2198  Shyla Montgomery          =  -1.09      205  |   -1.76 2849 |   +0.67  829 |   -5.27 1786 |  UAlbany
2199  Jadyn Fife                =  -1.09      117  |   -0.27 1728 |   -0.82 2378 |  -11.42 2162 |  East Texas A&M
2200  Brooklyn Vaughn           =  -1.09      177  |   -0.08 1561 |   -1.01 2540 |  -10.16 2106 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Samari Bankhead           =  -1.10      102  |   +0.31 1191 |   -1.40 2752 |   -7.18 1901 |  Seton Hall
2202  Kat Righeimer             =  -1.10       91  |   +1.22  522 |   -2.32 2971 |   -5.45 1800 |  Northwestern
2203  Kendall Eddy              =  -1.10      215  |   -0.54 2013 |   -0.56 2157 |   -7.91 1947 |  Holy Cross
2204  Milly Sharp               =  -1.10       99  |   +0.08 1439 |   -1.18 2650 |   -0.81 1481 |  Boise St.
2205  Chloe Parker              =  -1.10       65  |   -0.68 2172 |   -0.42 2008 |   -8.77 1997 |  Air Force
2206  Kaila Francis             =  -1.10      123  |   -1.17 2584 |   +0.07 1451 |  -11.63 2174 |  Colgate
2207  Hannah Griffin            =  -1.10      220  |   +0.07 1451 |   -1.17 2646 |   -8.17 1966 |  Holy Cross
2208  Precious Omoshola         =  -1.11       96  |   -0.74 2231 |   -0.36 1945 |  -10.29 2111 |  Fordham
2209  Makayla Jackson           =  -1.11      222  |   -0.81 2294 |   -0.30 1876 |   -9.08 2019 |  Detroit Mercy
2210  Emma Bryant               =  -1.11      102  |   -2.14 2922 |   +1.03  538 |   -8.00 1956 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  N'na Konate               =  -1.11       95  |   -0.54 2008 |   -0.58 2171 |   -7.25 1911 |  George Washington
2212  Mya Zaccagnini            =  -1.11       89  |   +0.69  866 |   -1.80 2873 |  -19.33 2584 |  Iona
2213  Denver Anderson           =  -1.11      116  |   -1.58 2802 |   +0.47 1004 |   -7.22 1907 |  Southern Utah
2214  Liana Salamone            =  -1.12      203  |   -0.78 2272 |   -0.34 1920 |   -9.71 2069 |  Central Conn. St.
2215  Dariasia Pitts            =  -1.12      145  |   -1.80 2860 |   +0.68  816 |  -14.14 2307 |  UNC Asheville
2216  My'Asia Young             =  -1.12      101  |   -0.53 1993 |   -0.59 2190 |   +0.52 1386 |  Western Caro.
2217  Emily Monson              =  -1.12      169  |   -0.35 1799 |   -0.77 2337 |   -9.53 2051 |  Jacksonville St.
2218  Delaney Cooper            =  -1.12       65  |   -1.09 2522 |   -0.04 1591 |  -17.74 2504 |  Coppin St.
2219  Sofia Vitucci             =  -1.13      174  |   +0.76  818 |   -1.89 2899 |   -9.64 2062 |  Canisius
2220  Lexi Primus               =  -1.13      143  |   +0.04 1470 |   -1.17 2645 |  -14.33 2318 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Colleen Phiri             =  -1.13      198  |   -1.27 2644 |   +0.14 1383 |   -8.19 1971 |  Holy Cross
2222  Dekyra Mitchell           =  -1.14       98  |   -0.25 1711 |   -0.89 2448 |  -24.98 2765 |  Alcorn
2223  Laura Frances Willis      =  -1.14      113  |   -0.33 1792 |   -0.81 2367 |  -20.36 2618 |  A&M-Corpus Christi
2224  Payton Miller             =  -1.14      177  |   -0.67 2156 |   -0.48 2077 |  -16.47 2436 |  Northwestern St.
2225  Jada Graves               =  -1.14      117  |   -1.69 2839 |   +0.55  933 |  -18.58 2550 |  Lamar University
2226  Meegan Fahy               =  -1.14      160  |   -0.83 2309 |   -0.31 1893 |   -6.53 1865 |  Purdue Fort Wayne
2227  Taylor Derkack            =  -1.15       97  |   -0.30 1759 |   -0.85 2412 |   -8.57 1988 |  Massachusetts
2228  Maja Rohkohl              =  -1.15       75  |   -0.51 1982 |   -0.63 2228 |   -4.75 1756 |  Duquesne
2229  Ana Oliveira Dias         =  -1.15      100  |   +0.34 1163 |   -1.48 2784 |  -10.41 2117 |  Georgia St.
2230  Leyla Minor               =  -1.15      132  |   -1.03 2470 |   -0.13 1688 |   -0.15 1438 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Lucia Moreno              =  -1.15       80  |   -0.81 2295 |   -0.34 1922 |  -19.86 2605 |  UC Riverside
2232  Mecca Alexander           =  -1.15       72  |   +0.05 1459 |   -1.21 2667 |  -28.50 2827 |  Cal Poly
2233  Savannah Rowland          =  -1.15       94  |   -0.82 2297 |   -0.34 1921 |  -26.89 2803 |  Bellarmine
2234  Amijah Price              =  -1.16      137  |   -0.54 2011 |   -0.62 2211 |   -5.70 1817 |  Louisiana
2235  Zia-Daye Anderson         =  -1.16      185  |   +0.25 1253 |   -1.41 2754 |   +0.24 1409 |  Boise St.
2236  Tiana Thompson            =  -1.16      190  |   -0.38 1835 |   -0.77 2336 |   -8.68 1993 |  La Salle
2237  Nikola Zdenkova           =  -1.16       89  |   -0.53 1995 |   -0.63 2225 |  -18.87 2566 |  Saint Peter's
2238  Takaya Walters-Norman     =  -1.16       65  |   -0.61 2092 |   -0.55 2150 |  -23.99 2735 |  Alabama St.
2239  Erika Mace                =  -1.16      232  |   -0.33 1791 |   -0.83 2402 |  -13.12 2248 |  San Jose St.
2240  Ava Thomas                =  -1.16      146  |   +0.31 1192 |   -1.47 2779 |  -11.52 2165 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Mia Galbraith             =  -1.17       93  |   -0.98 2429 |   -0.19 1752 |  -12.50 2218 |  Northern Colo.
2242  Oralye Kiefer             =  -1.17      139  |   -1.15 2569 |   -0.02 1571 |  -14.18 2309 |  Sacred Heart
2243  Leila Nunez               =  -1.17      233  |   -0.78 2279 |   -0.38 1968 |  -14.89 2349 |  LIU
2244  Rosa Smith                =  -1.17      105  |   -0.89 2363 |   -0.29 1865 |   -7.77 1939 |  UC San Diego
2245  Lara Langermann           =  -1.17      226  |   -1.14 2567 |   -0.03 1589 |   -5.74 1820 |  UAlbany
2246  Kennedy Younkin           =  -1.18      125  |   -1.05 2491 |   -0.13 1696 |  -24.31 2749 |  Northern Ky.
2247  Bailey Hape               =  -1.18       80  |   -0.86 2338 |   -0.32 1901 |  -24.51 2751 |  Samford
2248  Sravya Janapati           =  -1.18      135  |   -0.53 1994 |   -0.65 2252 |   -7.20 1904 |  Brown
2249  Ella Corry                =  -1.18      233  |   +0.15 1359 |   -1.33 2729 |   -6.73 1883 |  Buffalo
2250  Emma Kirby                =  -1.18      145  |   -1.30 2656 |   +0.11 1413 |  -15.24 2365 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Kateri Poole              =  -1.18      110  |   -0.91 2383 |   -0.28 1856 |   +6.58  959 |  Arkansas
2252  Katie Criswell            =  -1.19      172  |   -0.51 1973 |   -0.68 2269 |  -15.25 2366 |  Belmont
2253  Jade Rucker               =  -1.19       67  |   -1.66 2831 |   +0.48 1001 |   -3.60 1664 |  Austin Peay
2254  Maddie Fitzpatrick        =  -1.19      273  |   -0.67 2160 |   -0.51 2112 |   -5.77 1824 |  Maine
2255  Briana Rivera             =  -1.19      193  |   -0.76 2256 |   -0.42 2018 |  -16.98 2460 |  Samford
2256  Taylor Johnson            =  -1.19       82  |   -1.13 2554 |   -0.06 1616 |  -28.97 2839 |  Central Mich.
2257  Kylie Marshall            =  -1.19      134  |   -1.29 2650 |   +0.10 1424 |   +3.02 1193 |  Southern Miss.
2258  Emily VanTimmeren         =  -1.19      110  |   -1.02 2464 |   -0.17 1737 |   -4.88 1765 |  Western Mich.
2259  Meioshe Mason             =  -1.19      123  |   -0.41 1859 |   -0.79 2352 |  -16.86 2455 |  Eastern Ill.
2260  Fernanda Ovalle           =  -1.20      174  |   -0.99 2441 |   -0.20 1776 |  -18.92 2569 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  TRINITY.BUTLER            =  -1.20      103  |   -0.54 2009 |   -0.66 2253 |   -9.54 2052 |  South Carolina St.
2262  Elizabeth Archer          =  -1.20       86  |   +0.11 1401 |   -1.31 2720 |  -15.41 2378 |  American
2263  Allyson Ferguson          =  -1.20       87  |   -1.76 2850 |   +0.56  927 |   -8.44 1982 |  Arkansas St.
2264  Diana Szakolczi           =  -1.20      165  |   -0.92 2391 |   -0.28 1860 |  -27.41 2813 |  Southeastern La.
2265  MD Ntambue                =  -1.20      205  |   -0.47 1923 |   -0.74 2314 |  -10.67 2125 |  Loyola Chicago
2266  Tiani Ellison             =  -1.21       65  |   -0.06 1550 |   -1.15 2635 |  -12.26 2207 |  Central Ark.
2267  Rachel Griffin            =  -1.21       99  |   -1.34 2681 |   +0.13 1388 |  -22.21 2678 |  Alabama St.
2268  Madison Williams          =  -1.21      104  |   -0.26 1721 |   -0.95 2498 |  -17.41 2480 |  UIW
2269  Dylan Philip              =  -1.21       81  |   -1.26 2636 |   +0.05 1474 |  -18.52 2543 |  Montana St.
2270  Mari Milton               =  -1.21      218  |   -0.74 2225 |   -0.47 2074 |   -9.91 2085 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Riley Milausnic           =  -1.21       80  |   -1.29 2652 |   +0.08 1443 |  -19.39 2590 |  UNC Asheville
2272  Zoey Rixter               =  -1.21      118  |   -1.18 2587 |   -0.03 1583 |  -17.32 2477 |  Hampton
2273  Kendall Scott             =  -1.21      118  |   -0.62 2113 |   -0.59 2183 |  -19.06 2572 |  Delaware
2274  Rylie Beers               =  -1.21      105  |   -1.25 2632 |   +0.04 1488 |  -18.57 2548 |  Belmont
2275  Gianna Angiolet           =  -1.21       90  |   -0.86 2339 |   -0.36 1938 |  -22.51 2690 |  UTRGV
2276  Naomi Wilson              =  -1.22       95  |   -2.00 2899 |   +0.78  731 |  -25.99 2785 |  Merrimack
2277  Alexandra Eldredge        =  -1.22      107  |   -1.76 2851 |   +0.54  944 |   -3.04 1638 |  Dartmouth
2278  Morane Dossou             =  -1.22      152  |   +0.49 1022 |   -1.71 2846 |   -5.79 1825 |  UT Arlington
2279  Madelynn Muniz            =  -1.23       69  |   -0.99 2442 |   -0.23 1805 |  -12.07 2197 |  North Dakota St.
2280  Jada Kennedy              =  -1.23       65  |   -0.58 2064 |   -0.65 2241 |   -8.01 1957 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kamrah Banks              =  -1.23       64  |   -1.59 2805 |   +0.36 1107 |  -22.40 2685 |  Penn St.
2282  Pearson McVay             =  -1.23       65  |   -0.79 2283 |   -0.44 2039 |  -21.76 2665 |  Little Rock
2283  Amber Howard              =  -1.24       81  |   -0.53 2001 |   -0.70 2286 |  -17.73 2503 |  Coppin St.
2284  Ashley Childers           =  -1.24       75  |   -0.69 2180 |   -0.55 2145 |  -17.66 2501 |  Cornell
2285  Kamora Morgan             =  -1.24      196  |   -0.06 1549 |   -1.18 2651 |  -16.53 2437 |  Morehead St.
2286  Saniah Tyler              =  -1.24      196  |   -1.12 2549 |   -0.12 1682 |  -13.77 2286 |  Lindenwood
2287  Jamiria Jones             =  -1.24      147  |   -0.58 2061 |   -0.66 2255 |   -6.05 1840 |  Ga. Southern
2288  Justus Fitzgerald         =  -1.24       73  |   -1.14 2565 |   -0.10 1659 |  -17.88 2510 |  Hampton
2289  Jalei Pillow              =  -1.24      149  |   +0.35 1148 |   -1.59 2817 |  -12.34 2212 |  FGCU
2290  Skylar Durley             =  -1.25      147  |   -0.53 1992 |   -0.72 2307 |  -12.62 2228 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Elle Snyder               =  -1.25      202  |   -1.59 2803 |   +0.33 1140 |  -10.06 2099 |  Quinnipiac
2292  Christa Ramos             =  -1.26       65  |   -0.62 2111 |   -0.63 2230 |  -21.66 2664 |  Central Conn. St.
2293  Laynee Torres-Kahapea     =  -1.26      240  |   -0.06 1551 |   -1.19 2657 |  -12.11 2200 |  Portland St.
2294  Jasmine Matthews          =  -1.26      139  |   -0.62 2101 |   -0.64 2237 |  -10.84 2136 |  Nicholls
2295  Naomi Benson              =  -1.26       81  |   -1.13 2560 |   -0.13 1685 |   -4.28 1721 |  Cincinnati
2296  Mahaila Harrison          =  -1.26      153  |   +0.20 1302 |   -1.46 2778 |  -15.86 2405 |  Nevada
2297  Dionne Madjo              =  -1.26      140  |   -0.93 2405 |   -0.33 1907 |   -1.38 1528 |  San Diego St.
2298  Ma'Riya Vincent           =  -1.27      154  |   -1.19 2593 |   -0.08 1637 |  -11.29 2157 |  Wichita St.
2299  Riley Stack               =  -1.27      189  |   +1.08  609 |   -2.34 2974 |   -7.60 1931 |  Old Dominion
2300  Aina Perez Mesquida       =  -1.27      122  |   -1.21 2611 |   -0.06 1614 |   -9.39 2040 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Reagan Jackson            =  -1.27      112  |   -1.10 2530 |   -0.17 1734 |   -7.71 1934 |  Cincinnati
2302  Maddie Rice               =  -1.27      160  |   -0.04 1522 |   -1.24 2685 |   -1.98 1569 |  UMass Lowell
2303  Lauren Gerken             =  -1.28      214  |   -0.21 1675 |   -1.07 2570 |   +0.53 1384 |  Bowling Green
2304  Dresha Moore              =  -1.28      119  |   -0.64 2132 |   -0.64 2236 |  -21.19 2649 |  CSU Bakersfield
2305  Diamond Fields            =  -1.28       75  |   -0.51 1983 |   -0.76 2331 |   -7.51 1926 |  St. Bonaventure
2306  Peyton Hill               =  -1.28      214  |   -0.10 1576 |   -1.18 2652 |  -18.61 2551 |  Eastern Mich.
2307  Khloe Lemon               =  -1.28      112  |   -1.12 2551 |   -0.16 1723 |   -1.26 1514 |  High Point
2308  Amy Kurkowski             =  -1.28      142  |   -0.70 2191 |   -0.59 2181 |  -16.70 2445 |  North Ala.
2309  Cassidy Gladney           =  -1.29      132  |   -0.45 1912 |   -0.83 2399 |  -18.68 2557 |  Jackson St.
2310  Clarke Jackson            =  -1.29      150  |   -1.32 2666 |   +0.04 1492 |  -10.57 2118 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Braylee Winfrey           =  -1.29      105  |   -0.06 1538 |   -1.23 2682 |  -18.27 2527 |  SFA
2312  Nariah Nelson             =  -1.29       75  |   -1.24 2624 |   -0.05 1602 |  -10.66 2124 |  Furman
2313  Jolie Bonderer            =  -1.29      140  |   -1.79 2856 |   +0.50  980 |  -17.36 2478 |  Southeast Mo. St.
2314  Danielle Bennett          =  -1.29      105  |   -0.72 2213 |   -0.57 2170 |  -10.83 2135 |  Nicholls
2315  Karris Allen              =  -1.29      177  |   -0.05 1531 |   -1.24 2689 |  -15.79 2398 |  Southeast Mo. St.
2316  Ryan Oldaker              =  -1.30      175  |   -0.84 2318 |   -0.46 2056 |   -9.66 2067 |  Marist
2317  Payton Dunbar             =  -1.30      149  |   -0.27 1730 |   -1.03 2548 |   -5.84 1827 |  Providence
2318  Voldie Basana             =  -1.30       94  |   -1.43 2732 |   +0.13 1386 |   -8.79 1999 |  Providence
2319  Mya Alston                =  -1.30       87  |   -0.06 1536 |   -1.24 2691 |  -13.55 2269 |  Quinnipiac
2320  Alyssa Bartlett           =  -1.30      138  |   -1.35 2691 |   +0.05 1477 |   -5.96 1837 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Justine Henry             =  -1.30      251  |   +0.37 1130 |   -1.67 2836 |   -8.89 2008 |  Marist
2322  Emma Zuccon               =  -1.31       93  |   -0.79 2282 |   -0.52 2118 |  -14.10 2302 |  UAlbany
2323  Madisyn Moore-Nicholson   =  -1.31      126  |   -0.63 2117 |   -0.68 2267 |  -11.75 2184 |  American
2324  Arionna Patterson         =  -1.31       83  |   -1.20 2605 |   -0.11 1664 |  -11.94 2193 |  Louisiana
2325  Kristian Hieskill         =  -1.31      111  |   -0.26 1718 |   -1.05 2558 |  -18.15 2519 |  Tarleton St.
2326  Kendall Lacoste           =  -1.31      100  |   -0.76 2251 |   -0.56 2155 |  -18.51 2542 |  West Florida
2327  Madeline Gibbs            =  -1.31       70  |   +0.47 1044 |   -1.78 2868 |  -13.79 2287 |  Eastern Wash.
2328  Jameela James             =  -1.32      108  |   -0.70 2192 |   -0.62 2214 |   -8.18 1970 |  Saint Louis
2329  Kailee Bransford          =  -1.32      137  |   -0.63 2123 |   -0.68 2271 |  -14.27 2315 |  Akron
2330  Laura Di Stefano          =  -1.32      113  |   -1.60 2812 |   +0.29 1195 |   +4.95 1071 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Venla Ulander             =  -1.32      126  |   -1.32 2665 |   +0.00 1537 |  -18.77 2562 |  North Ala.
2332  Asiah Baxter              =  -1.32      113  |   -0.40 1848 |   -0.92 2476 |   -7.40 1921 |  Ohio
2333  Ella Kreuzer              =  -1.32      172  |   -0.10 1574 |   -1.23 2679 |   -3.70 1675 |  Bucknell
2334  Sophie Buzzard            =  -1.32      152  |   -0.40 1849 |   -0.92 2478 |   -3.10 1644 |  Seattle U
2335  Cristina Jones            =  -1.33      241  |   -0.18 1650 |   -1.15 2637 |   -2.34 1593 |  Seattle U
2336  Jada Leonard              =  -1.34       79  |   -1.18 2585 |   -0.16 1718 |  -10.63 2123 |  Youngstown St.
2337  Tuana Coskun              =  -1.34      136  |   -1.00 2451 |   -0.33 1914 |   -9.85 2079 |  East Carolina
2338  Kira-May Filemu           =  -1.34       90  |   -0.74 2230 |   -0.60 2194 |  -14.80 2345 |  CSUN
2339  Zaviyana Madison          =  -1.34      140  |   -0.48 1940 |   -0.86 2423 |  -15.64 2388 |  UIW
2340  Ysabella Von Seipler      =  -1.34       93  |   -0.43 1883 |   -0.91 2463 |  -29.94 2863 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Savanna Jones             =  -1.34       70  |   -0.86 2344 |   -0.48 2078 |   -4.65 1747 |  Seton Hall
2342  Braelynn Barnett          =  -1.35       77  |   -0.89 2369 |   -0.46 2054 |   -9.24 2028 |  San Diego
2343  Ava Miller                =  -1.35       87  |   -2.03 2903 |   +0.68  812 |   -8.15 1965 |  South Dakota
2344  Presly Samz               =  -1.35      104  |   -1.40 2718 |   +0.05 1483 |  -16.85 2454 |  Lipscomb
2345  Arly Zapata               =  -1.35       68  |   -1.21 2612 |   -0.14 1706 |  -22.37 2684 |  Coppin St.
2346  Skylar White              =  -1.35       74  |   -1.22 2617 |   -0.13 1701 |  -26.81 2802 |  Alabama A&M
2347  Amelia Hobson             =  -1.35      169  |   +0.34 1157 |   -1.70 2842 |   -9.47 2046 |  FGCU
2348  Maggie Hartwig            =  -1.36       72  |   -0.44 1905 |   -0.92 2470 |  -14.42 2322 |  South Dakota St.
2349  Simran Williams           =  -1.36       75  |   -1.19 2589 |   -0.18 1740 |  -36.23 2937 |  Morgan St.
2350  Anna Lassan               =  -1.36       95  |   -0.65 2138 |   -0.71 2296 |  -15.56 2383 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Brenae Jones-Grant        =  -1.36      138  |   -1.54 2783 |   +0.18 1336 |  -13.95 2295 |  Queens (NC)
2352  Breayah Jefferson         =  -1.36      110  |   -0.41 1868 |   -0.95 2499 |  -24.62 2754 |  Morehead St.
2353  Paige Lofing              =  -1.36      118  |   -0.16 1631 |   -1.20 2659 |  -20.42 2625 |  Montana
2354  Ashantay Noble            =  -1.37      147  |   -1.57 2797 |   +0.20 1300 |  -15.29 2370 |  Queens (NC)
2355  Nalyce Dudley             =  -1.37      178  |   -1.93 2884 |   +0.57  920 |  -15.80 2399 |  Sacred Heart
2356  Amaya Williams            =  -1.37       99  |   -0.40 1852 |   -0.97 2512 |   -7.27 1913 |  UT Arlington
2357  Diamond Hunter            =  -1.37       69  |   -0.82 2304 |   -0.55 2146 |  -41.04 2975 |  Southern U.
2358  Victoria Rivera           =  -1.37      184  |   -1.25 2626 |   -0.13 1686 |  -14.83 2347 |  Pacific
2359  Iva Medugorac             =  -1.37      154  |   -1.32 2667 |   -0.05 1605 |  -21.36 2653 |  Charleston So.
2360  Meg Lucas                 =  -1.38      286  |   -0.57 2055 |   -0.81 2368 |   -7.11 1899 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Halle Dolliver            =  -1.38      128  |   +0.14 1365 |   -1.52 2792 |   -9.99 2092 |  Omaha
2362  Anica Skrivan             =  -1.38       90  |   -0.70 2196 |   -0.68 2268 |  -29.25 2849 |  Charleston So.
2363  Maya Anderson             =  -1.38      152  |   -1.33 2673 |   -0.05 1606 |  -13.56 2270 |  Detroit Mercy
2364  Zanai Barnett-Gay         =  -1.38      257  |   -0.54 2018 |   -0.84 2407 |   -8.38 1977 |  Navy
2365  Kayla Stidham             =  -1.38       95  |   -0.68 2173 |   -0.70 2282 |   -2.89 1628 |  Bowling Green
2366  Trinity Vance             =  -1.39      219  |   -0.10 1578 |   -1.29 2705 |   -6.70 1881 |  Old Dominion
2367  Zahra King                =  -1.39      174  |   -1.33 2672 |   -0.06 1615 |   +2.89 1204 |  SMU
2368  Karen Nimo                =  -1.40      118  |   -1.15 2570 |   -0.25 1825 |  -18.55 2545 |  Coppin St.
2369  Ava Smith                 =  -1.40      152  |   -0.33 1790 |   -1.07 2573 |  -14.69 2339 |  Utah Tech
2370  Eszter Turi               =  -1.40       69  |   -0.97 2428 |   -0.43 2024 |  -27.07 2805 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Lucy Aherne               =  -1.40      132  |   -0.66 2146 |   -0.75 2322 |  -14.45 2323 |  Saint Mary's (CA)
2372  Riley Smith               =  -1.41       95  |   -1.60 2808 |   +0.19 1319 |  -27.33 2811 |  Central Mich.
2373  Carley Hamilton           =  -1.41      128  |   -0.11 1596 |   -1.29 2713 |  -21.06 2646 |  McNeese
2374  Sini Luukkonen            =  -1.41      154  |   -0.28 1739 |   -1.13 2618 |   -9.64 2061 |  Kent St.
2375  Tatum Woodson             =  -1.41      129  |   -1.39 2714 |   -0.02 1566 |  -19.38 2589 |  Belmont
2376  Hannah Moss               =  -1.41       83  |   -0.64 2131 |   -0.77 2334 |   -4.54 1741 |  Western Caro.
2377  Paris Bass                =  -1.41       67  |   -1.27 2645 |   -0.14 1703 |  -21.35 2652 |  Chicago St.
2378  Elena Bertrand            =  -1.42       86  |   -0.86 2342 |   -0.55 2151 |  -16.61 2441 |  Lipscomb
2379  Alahnna Simpson           =  -1.42      120  |   +0.09 1423 |   -1.51 2788 |  -20.70 2636 |  Eastern Ill.
2380  Brooklin Dailey           =  -1.42      193  |   -0.82 2300 |   -0.61 2202 |   -5.92 1834 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Savannah Stoker           =  -1.43      150  |   +0.29 1212 |   -1.72 2852 |  -14.70 2341 |  Utah Tech
2382  Ndeye Sokhna Konteye      =  -1.43       65  |   -1.07 2505 |   -0.37 1949 |  -22.86 2705 |  Bethune-Cookman
2383  Lila Posthuma             =  -1.43      147  |   -0.29 1753 |   -1.14 2628 |   -9.84 2077 |  Bradley
2384  Jaida Redwine             =  -1.43      142  |   -1.51 2772 |   +0.07 1449 |  -12.85 2235 |  South Alabama
2385  Graecyn Parahi            =  -1.43      135  |   -0.78 2278 |   -0.65 2247 |  -17.62 2496 |  UC Riverside
2386  Desi Taylor               =  -1.43      141  |   -1.29 2655 |   -0.14 1704 |  -26.32 2793 |  UMES
2387  Milee Smith               =  -1.44      132  |   -1.24 2623 |   -0.20 1769 |   -4.05 1707 |  Dayton
2388  Carley Voce               =  -1.44       85  |   -1.51 2775 |   +0.07 1453 |  -17.26 2474 |  Lafayette
2389  Olivia Young              =  -1.44      249  |   -1.30 2658 |   -0.14 1705 |   -3.86 1692 |  Brown
2390  Natalia Williams          =  -1.45       90  |   -0.04 1517 |   -1.41 2758 |  -13.28 2257 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Jailyn Williams           =  -1.45      186  |   -1.06 2503 |   -0.39 1969 |   -6.77 1887 |  Ga. Southern
2392  Ciona Wells               =  -1.45      123  |   -1.29 2651 |   -0.16 1722 |  -10.75 2130 |  North Dakota
2393  Kennedy Horton            =  -1.45      106  |   -0.23 1693 |   -1.23 2681 |  -22.92 2708 |  UT Martin
2394  N'Kiyah Burge             =  -1.46      101  |   -1.33 2675 |   -0.13 1687 |  -18.68 2558 |  UIW
2395  Maya Layton               =  -1.46      162  |   -1.43 2734 |   -0.02 1574 |  -24.86 2760 |  Northern Ky.
2396  Anya George               =  -1.46      161  |   -1.45 2740 |   -0.00 1548 |  -16.60 2440 |  Coppin St.
2397  Shaila Forman             =  -1.46      196  |   -0.69 2185 |   -0.77 2332 |  -17.97 2512 |  Lamar University
2398  Whitney Hart              =  -1.46      117  |   -0.40 1845 |   -1.07 2568 |   -2.56 1608 |  Southern Miss.
2399  Keiryn McGuff             =  -1.46       79  |   -0.61 2093 |   -0.85 2415 |   -5.89 1831 |  San Francisco
2400  Kam'Ren Rhodes            =  -1.47       68  |   -0.18 1646 |   -1.29 2711 |  -23.44 2724 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Taler Thornton            =  -1.47      140  |   -0.65 2141 |   -0.82 2382 |  -18.73 2560 |  Jackson St.
2402  Ana Milanovic             =  -1.47       73  |   -0.96 2424 |   -0.51 2110 |   -6.99 1894 |  LMU (CA)
2403  Keshia Vitalicio          =  -1.47      100  |   -0.57 2053 |   -0.91 2457 |   -9.30 2032 |  Lehigh
2404  Destiny Robinson          =  -1.47      129  |   -0.62 2104 |   -0.86 2422 |   -8.91 2009 |  Toledo
2405  Mimi Lazarevic            =  -1.48       72  |   -0.19 1660 |   -1.28 2704 |  -22.73 2699 |  UT Martin
2406  Selenay Tanik             =  -1.48      144  |   -0.37 1817 |   -1.11 2607 |  -21.45 2656 |  Charleston So.
2407  Lakresha Edwards          =  -1.49      208  |   -0.88 2355 |   -0.61 2203 |   -7.36 1917 |  Fordham
2408  Aisha Dabo                =  -1.49      100  |   -1.13 2558 |   -0.36 1939 |  -11.60 2171 |  Drexel
2409  Addison Klosterbuer       =  -1.50       89  |   -1.10 2531 |   -0.40 1986 |  -13.48 2261 |  North Dakota
2410  Persais Williams          =  -1.51      135  |   -0.40 1844 |   -1.11 2608 |  -22.83 2704 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Aloni Oliver              =  -1.51       73  |   -0.73 2221 |   -0.78 2343 |  -26.67 2800 |  CSU Bakersfield
2412  Riley Talbert             =  -1.51      145  |   -0.48 1936 |   -1.03 2550 |  -16.30 2428 |  Kennesaw St.
2413  Maddie Heiss              =  -1.51      210  |   -0.59 2072 |   -0.92 2471 |  -16.46 2435 |  Wofford
2414  Esther Kursite            =  -1.51       65  |   -0.20 1666 |   -1.32 2723 |  -19.66 2597 |  South Alabama
2415  Nykira Arrington          =  -1.52       88  |   -1.39 2713 |   -0.13 1692 |  -18.18 2523 |  Queens (NC)
2416  Maddie Vejsicky           =  -1.52      120  |   -0.93 2403 |   -0.59 2179 |  -18.65 2553 |  Valparaiso
2417  Falon Bedke               =  -1.52       72  |   -2.24 2940 |   +0.72  780 |   -9.40 2041 |  Chattanooga
2418  Emory Klatt               =  -1.52      148  |   -0.22 1681 |   -1.30 2716 |  -11.23 2153 |  Kent St.
2419  Yolanda Floyd             =  -1.52      143  |   -0.78 2271 |   -0.75 2320 |  -18.28 2528 |  Presbyterian
2420  Breaunna Ward             =  -1.53      116  |   -1.74 2846 |   +0.22 1290 |  -12.49 2217 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Brenna Rucker             =  -1.53      229  |   -1.33 2674 |   -0.20 1768 |  -14.20 2311 |  Lindenwood
2422  Viktoria Ranisavljevic    =  -1.53      112  |   -1.01 2459 |   -0.52 2123 |  -12.97 2241 |  UAB
2423  Fantasia James            =  -1.53      126  |   -1.80 2858 |   +0.26 1227 |  -15.97 2412 |  FIU
2424  Ella Averill              =  -1.53       97  |   -1.38 2702 |   -0.16 1717 |  -13.48 2262 |  Fordham
2425  Kensley Feltner           =  -1.53      270  |   -0.09 1571 |   -1.44 2771 |  -16.05 2416 |  Morehead St.
2426  Shaena Brew               =  -1.54      234  |   -0.29 1751 |   -1.25 2692 |  -13.26 2254 |  Akron
2427  Aaryn Battle              =  -1.54      160  |   -2.05 2911 |   +0.52  965 |  -16.20 2422 |  Hampton
2428  Norah Moo                 =  -1.54      178  |   -0.89 2370 |   -0.65 2246 |   -8.53 1986 |  UNLV
2429  Carys Roy                 =  -1.54      178  |   -0.61 2090 |   -0.94 2487 |  -17.23 2470 |  Saint Peter's
2430  Kaylyn Lelie              =  -1.54       70  |   -1.34 2677 |   -0.21 1778 |  -32.94 2914 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ryan Davis                =  -1.54      137  |   -0.92 2394 |   -0.62 2219 |  -16.39 2431 |  Queens (NC)
2432  Princess Anderson         =  -1.55      157  |   -0.85 2327 |   -0.70 2283 |  -14.59 2332 |  Grambling
2433  Kayden Clark              =  -1.55      107  |   -0.64 2134 |   -0.91 2456 |  -29.04 2842 |  Le Moyne
2434  Mani Piljevic             =  -1.55      175  |   -1.48 2757 |   -0.07 1621 |  -10.11 2104 |  Fla. Atlantic
2435  Mable Doumbia             =  -1.55      103  |   -1.25 2630 |   -0.30 1878 |  -14.02 2297 |  FIU
2436  Sydne Tolbert             =  -1.55      169  |   -0.73 2222 |   -0.82 2375 |   -4.02 1706 |  West Ga.
2437  Kendal Robinson           =  -1.55      108  |   -0.68 2167 |   -0.88 2437 |  -12.23 2204 |  Wichita St.
2438  Matilde Motta             =  -1.55      147  |   -1.82 2864 |   +0.27 1219 |  -20.48 2629 |  McNeese
2439  Aaliyah Grant             =  -1.56      177  |   -1.48 2750 |   -0.08 1636 |  -24.79 2759 |  N.C. Central
2440  Rachel Kaus               =  -1.56      141  |   -0.35 1809 |   -1.20 2663 |  -11.04 2145 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Karissa Antoine           =  -1.56      152  |   -0.59 2069 |   -0.97 2517 |   -7.50 1925 |  Siena
2442  Rosalie Mercille          =  -1.56      185  |   +0.36 1136 |   -1.92 2907 |  -12.56 2223 |  Loyola Chicago
2443  Aidan Langley             =  -1.56      133  |   -0.26 1724 |   -1.30 2715 |   -7.40 1920 |  Loyola Maryland
2444  Brooke Paquette           =  -1.56      193  |   -0.90 2371 |   -0.67 2259 |  -17.60 2495 |  Stonehill
2445  Maddison Krug             =  -1.57       81  |   -1.61 2818 |   +0.05 1481 |  -15.89 2407 |  Lafayette
2446  Kylani Rookstool          =  -1.57      236  |   -0.48 1939 |   -1.09 2587 |  -19.94 2606 |  Utah St.
2447  Alexa Hocevar             =  -1.57      177  |   -0.63 2116 |   -0.94 2488 |   -7.66 1932 |  Cleveland St.
2448  Devyn Quigley             =  -1.57      214  |   +0.44 1064 |   -2.01 2926 |  -14.55 2328 |  Penn St.
2449  Zoie Lofton               =  -1.57       73  |   -1.34 2682 |   -0.23 1802 |  -30.71 2881 |  Stetson
2450  Evelyn Tounkara           =  -1.57      209  |   -1.10 2528 |   -0.47 2075 |  -10.37 2115 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Olivia Johnson            =  -1.57      102  |   -1.38 2708 |   -0.19 1755 |  -19.54 2595 |  UNC Asheville
2452  Leah Crosby               =  -1.58      218  |   -0.49 1948 |   -1.09 2588 |  -20.32 2617 |  FDU
2453  Amaya Robinson            =  -1.58      102  |   +0.28 1222 |   -1.85 2893 |   -8.58 1989 |  Duquesne
2454  Haya Abdel Aal            =  -1.58       78  |   -1.14 2563 |   -0.44 2036 |  -29.10 2845 |  Bellarmine
2455  Callie Levin              =  -1.58      210  |   +0.50 1016 |   -2.07 2936 |  -14.11 2303 |  UNI
2456  Jordyn Coleman            =  -1.58       96  |   -1.00 2450 |   -0.58 2175 |  -18.81 2563 |  Delaware
2457  Emma Dasovich             =  -1.58      126  |   -0.60 2077 |   -0.99 2525 |  -22.91 2706 |  Northern Ariz.
2458  Joya Crawford             =  -1.59      139  |   -0.72 2212 |   -0.87 2432 |   -7.86 1944 |  Cincinnati
2459  Mydrea Moore              =  -1.59       96  |   -0.76 2253 |   -0.83 2392 |  -25.50 2775 |  CSU Bakersfield
2460  Mireia Mustaros           =  -1.59      198  |   -0.72 2216 |   -0.87 2430 |  -19.75 2600 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Gemma Wichmann            =  -1.59      142  |   -1.11 2544 |   -0.48 2079 |  -15.27 2368 |  Loyola Chicago
2462  Camille Nesmith           =  -1.60      111  |   -1.44 2736 |   -0.16 1724 |   +1.14 1328 |  SMU
2463  KP Parr                   =  -1.60       99  |   -0.74 2235 |   -0.86 2421 |  -31.50 2893 |  Northwestern St.
2464  Hayley Johnson            =  -1.61       78  |   -1.62 2819 |   +0.01 1523 |  -19.20 2579 |  Wyoming
2465  Kylah Silver              =  -1.61      178  |   -1.46 2744 |   -0.15 1715 |   -5.50 1803 |  Providence
2466  Sophie Chard Peloquin     =  -1.61       80  |   +0.20 1308 |   -1.81 2876 |  -26.57 2799 |  UT Martin
2467  Carla Baguda              =  -1.62       89  |   -1.20 2607 |   -0.41 1997 |  -26.21 2791 |  Samford
2468  Page Greenburg            =  -1.62      118  |   -0.65 2144 |   -0.96 2506 |   -6.06 1842 |  Robert Morris
2469  Monet Witherspoon         =  -1.62       77  |   -0.90 2378 |   -0.72 2303 |  -11.78 2186 |  Brown
2470  Amerie Flowers            =  -1.62      106  |   -0.94 2407 |   -0.69 2275 |   -9.79 2074 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Hannah Richardson         =  -1.63       70  |   -0.74 2234 |   -0.88 2444 |  -25.02 2767 |  Lipscomb
2472  Armanda Sindalawa         =  -1.64      157  |   -0.84 2322 |   -0.79 2355 |   +0.29 1405 |  UTEP
2473  Jenna Hopp                =  -1.64      105  |   -1.11 2538 |   -0.53 2129 |   -8.17 1968 |  South Dakota
2474  Chloe Donnell             =  -1.64      126  |   -0.80 2290 |   -0.83 2401 |  -26.37 2794 |  Northwestern St.
2475  Rachael Chilicki          =  -1.64       95  |   -0.52 1991 |   -1.12 2614 |  -26.16 2788 |  Mount St. Mary's
2476  Quinn Eubank              =  -1.65      230  |   -0.58 2059 |   -1.07 2571 |  -16.99 2461 |  Belmont
2477  Ari Mercado               =  -1.65       78  |   -1.38 2709 |   -0.26 1836 |  -14.24 2313 |  William & Mary
2478  Ophir Weintraub           =  -1.65      117  |   -1.30 2659 |   -0.34 1927 |  -28.52 2828 |  FDU
2479  Irene Asensio Mañosa      =  -1.65       76  |   -1.20 2599 |   -0.45 2050 |  -13.68 2278 |  Ohio
2480  Alanah Pooler             =  -1.65      139  |   -1.05 2492 |   -0.60 2198 |  -19.77 2602 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Riley Stoker              =  -1.65       72  |   -0.06 1547 |   -1.59 2819 |  -11.70 2180 |  App State
2482  Tyra Taylor               =  -1.65      161  |   -0.88 2353 |   -0.78 2340 |  -16.86 2456 |  Ark.-Pine Bluff
2483  Hailey Jackson            =  -1.65      122  |   -0.78 2274 |   -0.88 2438 |  -11.48 2164 |  UAB
2484  Lauren Wright             =  -1.66      127  |   -1.05 2496 |   -0.61 2204 |  -13.68 2279 |  American
2485  Zhen Verburgt             =  -1.66      127  |   -1.12 2552 |   -0.54 2139 |  -20.94 2641 |  Ball St.
2486  McKenna Hoyt              =  -1.66       64  |   -0.35 1804 |   -1.31 2721 |  -22.36 2683 |  Longwood
2487  Johari Hall               =  -1.66      104  |   -0.43 1880 |   -1.23 2683 |  -16.93 2459 |  Lafayette
2488  Maci Rhoades              =  -1.67      171  |   -0.75 2236 |   -0.92 2474 |  -15.41 2377 |  Valparaiso
2489  Delora Pricop             =  -1.67       68  |   -0.56 2042 |   -1.11 2609 |  -35.71 2932 |  Northwestern St.
2490  Riley Rismiller           =  -1.67      114  |   -0.38 1834 |   -1.29 2708 |  -14.69 2340 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Angie Smith               =  -1.67      154  |   -0.84 2315 |   -0.84 2409 |  -17.45 2485 |  Oakland
2492  Lilly Amor                =  -1.68      177  |   +0.78  795 |   -2.46 2984 |   -5.18 1780 |  San Diego
2493  Jordanna Schrecker        =  -1.68      152  |   -2.31 2947 |   +0.62  861 |  -18.37 2533 |  Sacred Heart
2494  Tess Wiczek               =  -1.68      118  |   -0.18 1652 |   -1.50 2786 |  -17.30 2475 |  Lipscomb
2495  Teaira Kelley             =  -1.68      195  |   -0.24 1703 |   -1.44 2772 |  -18.01 2515 |  New Haven
2496  Aili Tanke                =  -1.69      166  |   -0.97 2427 |   -0.71 2294 |  -16.67 2444 |  Nevada
2497  Chrishawn Coleman         =  -1.70      189  |   -0.56 2047 |   -1.13 2623 |  -13.61 2274 |  Kansas City
2498  Emmanuelle Broude         =  -1.70      119  |   -1.12 2548 |   -0.58 2177 |  -18.73 2561 |  Wofford
2499  Jenna Twedt               =  -1.70      130  |   -0.11 1593 |   -1.59 2816 |  -21.90 2668 |  UNI
2500  Aaliyah Broadus           =  -1.70       98  |   -0.92 2393 |   -0.78 2347 |  -15.35 2373 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Josefine Enander          =  -1.71       95  |   -0.87 2350 |   -0.84 2403 |  -24.31 2750 |  McNeese
2502  Kamryn Wilson             =  -1.71      182  |   -1.03 2475 |   -0.68 2270 |  -19.13 2577 |  Lamar University
2503  Shiloh Kalenga            =  -1.71      156  |   -0.64 2130 |   -1.07 2574 |  -14.65 2336 |  Kansas City
2504  Kailani Merrell           =  -1.71       88  |   -1.27 2641 |   -0.44 2041 |  -11.25 2156 |  George Mason
2505  Kenley McCarn             =  -1.72      242  |   -0.45 1906 |   -1.27 2699 |  -17.30 2476 |  Belmont
2506  Sophie Alexander          =  -1.72       82  |   -1.50 2765 |   -0.22 1787 |   -8.47 1985 |  Bowling Green
2507  Raven Sims                =  -1.72      165  |   +0.67  879 |   -2.39 2977 |  -17.43 2481 |  UT Martin
2508  Anna Hamilton             =  -1.72      140  |   -0.78 2269 |   -0.95 2491 |  -26.53 2797 |  Northern Ky.
2509  Jayci Allen               =  -1.72      176  |   +0.34 1154 |   -2.07 2935 |   -5.71 1818 |  Indiana St.
2510  Maya Zilbershlag          =  -1.72       95  |   -0.65 2139 |   -1.07 2579 |   -6.59 1869 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Amira Ofunniyin           =  -1.73      105  |   -1.48 2756 |   -0.24 1816 |  -15.70 2390 |  Gardner-Webb
2512  Gia Powell                =  -1.73      212  |   -0.80 2289 |   -0.93 2481 |   -6.06 1844 |  Brown
2513  Ava Lamonica              =  -1.73      269  |   -1.10 2532 |   -0.63 2222 |   -8.31 1975 |  Buffalo
2514  Sofia Wilson              =  -1.73      169  |   -0.86 2341 |   -0.87 2431 |  -14.66 2337 |  Mercyhurst
2515  Gracie Kelsey             =  -1.73      145  |   +0.22 1281 |   -1.95 2914 |  -11.91 2192 |  New Mexico
2516  Maraja Pass               =  -1.74      124  |   -0.88 2356 |   -0.86 2418 |  -24.00 2736 |  N.C. A&T
2517  Sophia Georgiades         =  -1.74      156  |   -0.84 2317 |   -0.90 2455 |   -8.82 2003 |  Boston U.
2518  Aaliyah Baldwin           =  -1.74      162  |   -0.71 2203 |   -1.03 2549 |  -10.59 2119 |  Georgia St.
2519  Anise Geiger              =  -1.74      132  |   +0.28 1221 |   -2.02 2928 |  -30.58 2879 |  Delaware St.
2520  Emma Heaney               =  -1.74      109  |   -1.21 2609 |   -0.54 2137 |  -12.54 2221 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jade Hamilton-Gill        =  -1.75      113  |   -0.46 1915 |   -1.29 2709 |  -23.42 2723 |  Chicago St.
2522  Kate Donovan              =  -1.75      159  |   -0.95 2416 |   -0.80 2360 |   -4.66 1748 |  NJIT
2523  Ebba Zalamans             =  -1.75      149  |   -0.38 1829 |   -1.37 2741 |  -18.56 2546 |  West Florida
2524  Imani Warren              =  -1.75      184  |   -1.42 2729 |   -0.33 1905 |   +2.64 1214 |  UTEP
2525  Abby Eller                =  -1.76       99  |   -1.48 2753 |   -0.28 1858 |  -17.49 2490 |  Wofford
2526  Ni'Rah Clark              =  -1.76       74  |   -0.93 2399 |   -0.83 2397 |  -27.83 2818 |  Eastern Mich.
2527  Jana Falsdottir           =  -1.76      152  |   -0.55 2031 |   -1.21 2669 |  -13.38 2259 |  Cal St. Fullerton
2528  Adlee Blacklock           =  -1.76      224  |   -0.48 1931 |   -1.29 2707 |  -15.23 2364 |  San Jose St.
2529  Kayla Hopson              =  -1.76      187  |   -0.77 2264 |   -0.99 2531 |  -12.54 2219 |  Quinnipiac
2530  Kimora Fagan              =  -1.76       75  |   -0.38 1828 |   -1.39 2746 |  -19.40 2591 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Molly Driscoll            =  -1.77      164  |   -0.64 2125 |   -1.13 2620 |  -13.02 2245 |  American
2532  Avery Knapp               =  -1.77       68  |   -0.91 2385 |   -0.86 2427 |  -34.49 2923 |  Cal Poly
2533  Mikayla Taborn            =  -1.77       92  |   -1.48 2755 |   -0.29 1870 |  -20.19 2612 |  Campbell
2534  Nisaa Muhammad            =  -1.77       90  |   -1.10 2534 |   -0.67 2260 |  -12.87 2238 |  UT Arlington
2535  Missy Nuku                =  -1.78      142  |   -2.13 2921 |   +0.35 1116 |  -17.75 2505 |  Sacred Heart
2536  Elise Jaeger              =  -1.78      194  |   -0.68 2170 |   -1.10 2598 |  -16.31 2429 |  UNI
2537  Megan Rullo               =  -1.78       73  |   -1.17 2582 |   -0.61 2205 |  -18.10 2518 |  Drexel
2538  Lily Espelet              =  -1.78      158  |   -0.43 1878 |   -1.36 2739 |  -20.25 2615 |  UT Martin
2539  Madison Watts             =  -1.78      128  |   -0.82 2303 |   -0.96 2505 |  -22.93 2709 |  Northern Ariz.
2540  Dru Carlton               =  -1.79      151  |   -0.17 1633 |   -1.63 2827 |  -28.68 2832 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Caroline Thiel            =  -1.80       72  |   -0.68 2166 |   -1.12 2615 |  -19.45 2592 |  Charlotte
2542  Ava Stoller               =  -1.81      263  |   -1.16 2578 |   -0.65 2245 |  -16.84 2452 |  Eastern Ill.
2543  Charlotte Adams-Lopez     =  -1.81      197  |   -0.47 1930 |   -1.34 2733 |   -6.06 1843 |  Brown
2544  Alma Rashelbach           =  -1.81       90  |   -1.69 2837 |   -0.12 1684 |  -32.43 2908 |  Northern Ky.
2545  NiYonna Asbelle           =  -1.81      227  |   -1.55 2788 |   -0.26 1839 |  -15.91 2409 |  UNC Asheville
2546  Kiara Williams            =  -1.82      146  |   -0.91 2384 |   -0.91 2461 |  -13.76 2285 |  La Salle
2547  Malia Tharpe              =  -1.82       69  |   -0.61 2094 |   -1.21 2665 |  -21.17 2648 |  FIU
2548  Lilly Thomas              =  -1.82      180  |   +0.46 1049 |   -2.28 2965 |  -13.55 2268 |  Quinnipiac
2549  Charlese McClendon        =  -1.82      129  |   -1.66 2830 |   -0.16 1721 |  -22.21 2677 |  Alabama St.
2550  Zoe Mesuch                =  -1.82      245  |   +0.00 1487 |   -1.82 2881 |   -9.62 2059 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Mia Smith                 =  -1.82       87  |   +0.14 1367 |   -1.97 2920 |  -26.10 2787 |  Lipscomb
2552  Yasmyn Palmer             =  -1.83      147  |   -1.29 2649 |   -0.54 2140 |  -17.90 2511 |  Ark.-Pine Bluff
2553  McKayla Miller            =  -1.83      169  |   -0.94 2410 |   -0.89 2450 |  -15.94 2410 |  Lipscomb
2554  Reneyia Pickering         =  -1.83      162  |   +0.13 1377 |   -1.97 2919 |  -11.58 2170 |  Lafayette
2555  Erin Maguire              =  -1.83       95  |   -0.74 2226 |   -1.10 2594 |  -24.21 2745 |  UTRGV
2556  Anja Bukvic               =  -1.84       94  |   -0.93 2400 |   -0.91 2459 |  -12.85 2236 |  Northeastern
2557  Elliott Jessup            =  -1.84      103  |   -1.64 2825 |   -0.20 1766 |  -23.45 2725 |  Alabama St.
2558  Kate McGinnis             =  -1.84      127  |   -0.13 1608 |   -1.71 2845 |  -18.18 2524 |  Belmont
2559  Sille-Liis Mölder         =  -1.84      103  |   -1.01 2455 |   -0.83 2398 |  -21.86 2666 |  A&M-Corpus Christi
2560  Tre'Miyah Berry           =  -1.84      110  |   -1.21 2614 |   -0.63 2221 |  -18.30 2529 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Jasmine Perry             =  -1.84      110  |   -0.06 1545 |   -1.78 2867 |  -19.28 2580 |  Loyola Chicago
2562  London Harris             =  -1.84       93  |   -1.02 2467 |   -0.82 2377 |  -15.71 2391 |  North Dakota
2563  Cristen Carter            =  -1.85      139  |   -1.46 2743 |   -0.39 1974 |  -19.03 2571 |  Penn St.
2564  Susan Fahnbulleh          =  -1.85      136  |   -1.38 2703 |   -0.47 2072 |  -33.59 2918 |  Southeastern La.
2565  Mya Crawford              =  -1.85      173  |   -1.03 2474 |   -0.82 2373 |  -10.05 2097 |  Drake
2566  Telynn Lee-Rose           =  -1.85      162  |   -1.25 2629 |   -0.60 2195 |  -23.12 2714 |  Mississippi Val.
2567  Yves Cox                  =  -1.85       98  |   -0.97 2426 |   -0.88 2442 |  -26.44 2796 |  N.C. A&T
2568  Hannah Wallace            =  -1.85       86  |   -1.04 2485 |   -0.81 2369 |  -16.59 2439 |  Sam Houston
2569  Ava Black                 =  -1.86      197  |   -0.32 1780 |   -1.54 2798 |  -14.01 2296 |  Penn St.
2570  Jessica Woods             =  -1.86      230  |   -0.75 2245 |   -1.10 2600 |  -14.97 2351 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Yasmeen Brightwell        =  -1.86       91  |   -0.62 2100 |   -1.24 2690 |  -27.11 2806 |  Presbyterian
2572  Mason Borcherding         =  -1.86       87  |   -0.71 2202 |   -1.15 2638 |   -9.30 2034 |  Boise St.
2573  Dezuray McGill            =  -1.87      123  |   -1.38 2707 |   -0.49 2088 |  -10.91 2140 |  North Florida
2574  Simone Lewis              =  -1.87       73  |   -1.06 2501 |   -0.82 2371 |  -21.56 2659 |  Holy Cross
2575  Madison Butcher           =  -1.88       95  |   -1.04 2486 |   -0.84 2405 |  -29.64 2860 |  Cal Poly
2576  Frode Flos van der Schans =  -1.89       86  |   -1.69 2840 |   -0.20 1762 |  -23.17 2715 |  FIU
2577  Alejandra Rioja           =  -1.89      136  |   -0.06 1541 |   -1.83 2884 |  -25.91 2783 |  Niagara
2578  Taniya Lawson             =  -1.89      108  |   -1.19 2594 |   -0.70 2285 |  -37.60 2952 |  Southern U.
2579  Dejah Morris              =  -1.89       95  |   -1.22 2619 |   -0.67 2257 |  -38.02 2955 |  Texas Southern
2580  Samiya Jones              =  -1.89      108  |   -0.56 2036 |   -1.33 2731 |  -18.83 2564 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Laila Tull                =  -1.89      126  |   -1.53 2780 |   -0.36 1946 |  -15.86 2404 |  Gardner-Webb
2582  Myka Perry                =  -1.89      119  |   -0.84 2323 |   -1.05 2556 |  -20.40 2623 |  SFA
2583  Tyla Heard                =  -1.90      218  |   -0.91 2387 |   -0.99 2526 |  -14.52 2327 |  Akron
2584  Mallory McQuietor         =  -1.90      140  |   -1.11 2536 |   -0.79 2358 |  -20.97 2643 |  Denver
2585  Petra Bozan               =  -1.90      198  |   -0.06 1544 |   -1.84 2891 |  -13.92 2291 |  Penn St.
2586  Sydney Piekny             =  -1.90      103  |   -0.99 2438 |   -0.92 2473 |  -15.46 2381 |  North Dakota
2587  Amaris Timmons            =  -1.91       86  |   -1.52 2779 |   -0.39 1973 |  -16.09 2417 |  Purdue Fort Wayne
2588  Jesslynn Jalomo           =  -1.91       66  |   -1.23 2620 |   -0.69 2273 |  -29.04 2843 |  UTRGV
2589  Bria Watkins              =  -1.92      182  |   -1.13 2557 |   -0.79 2354 |   -8.17 1967 |  Drexel
2590  Maliyah Lofton            =  -1.93      123  |   -2.04 2908 |   +0.11 1415 |   -9.24 2027 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kennedy Moore             =  -1.93       76  |   -0.85 2329 |   -1.09 2586 |  -28.76 2834 |  Montana
2592  Kailey Kalet              =  -1.93      129  |   -0.29 1746 |   -1.65 2831 |   -9.85 2080 |  Loyola Maryland
2593  Raimi McCrary             =  -1.94       83  |   +0.20 1301 |   -2.14 2950 |   -9.52 2049 |  Abilene Christian
2594  MADDIE.PENNEY             =  -1.94      125  |   -0.92 2396 |   -1.01 2542 |  -24.55 2753 |  UT Martin
2595  Jakyra Jackson            =  -1.94      161  |   -1.16 2576 |   -0.78 2344 |  -18.66 2555 |  Ark.-Pine Bluff
2596  Londyn Walker             =  -1.94      156  |   -1.66 2833 |   -0.28 1853 |  -21.57 2660 |  Alabama St.
2597  Jayda Maves               =  -1.94      137  |   -1.71 2842 |   -0.23 1798 |  -12.23 2203 |  North Dakota
2598  Nalah Smith               =  -1.94      131  |   -1.63 2820 |   -0.31 1894 |  -12.57 2226 |  Brown
2599  Reese Downey              =  -1.94      231  |   -1.39 2711 |   -0.55 2152 |  -20.42 2626 |  FDU
2600  Anna Rodgers              =  -1.94      139  |   -1.38 2704 |   -0.57 2167 |  -26.26 2792 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Nyah Hardy                =  -1.95      114  |   -1.64 2826 |   -0.30 1883 |  -24.19 2742 |  Eastern Ill.
2602  Deniya Thornton           =  -1.95      123  |   -1.31 2662 |   -0.64 2231 |  -36.47 2939 |  Southern U.
2603  Noemi Arvai               =  -1.95      141  |   -1.25 2628 |   -0.70 2280 |  -20.72 2637 |  Long Beach St.
2604  Zala Srot                 =  -1.95      158  |   -0.76 2257 |   -1.18 2653 |  -13.16 2249 |  Fordham
2605  Karsyn Norman             =  -1.95      209  |   -0.49 1953 |   -1.46 2776 |  -18.17 2522 |  Ball St.
2606  Jaida Helm                =  -1.96      139  |   -0.53 2004 |   -1.42 2763 |  -28.37 2826 |  Delaware St.
2607  Rosie Akot                =  -1.96       86  |   -1.42 2726 |   -0.54 2143 |  -27.90 2821 |  Long Beach St.
2608  Sidney Skrobot            =  -1.96       75  |   -1.96 2891 |   +0.00 1533 |  -18.42 2534 |  Western Ill.
2609  Hillary Offing            =  -1.96       95  |   -0.87 2351 |   -1.08 2583 |  -20.51 2631 |  Valparaiso
2610  Kamryn Grant              =  -1.96      137  |   -0.94 2408 |   -1.02 2544 |  -22.97 2711 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Chasity Wilson            =  -1.96      156  |   -1.19 2590 |   -0.77 2338 |  -29.27 2850 |  UMES
2612  Oliwia Pelka              =  -1.96      155  |   -0.15 1627 |   -1.81 2874 |  -22.66 2694 |  Eastern Mich.
2613  Samaria Taylor            =  -1.96       87  |   -1.40 2721 |   -0.56 2159 |  -31.70 2897 |  Morehead St.
2614  Jah'Naesia Spiers         =  -1.96       81  |   -1.49 2762 |   -0.47 2068 |  -18.91 2568 |  Mercer
2615  Sumayah McIntosh          =  -1.97      104  |   -1.98 2895 |   +0.01 1525 |  -18.67 2556 |  Alabama A&M
2616  Peyton Olufson            =  -1.97       93  |   -0.44 1893 |   -1.54 2799 |  -12.44 2215 |  Saint Louis
2617  Teagan Colvin             =  -1.98      259  |   -1.02 2465 |   -0.96 2504 |  -14.21 2312 |  Portland St.
2618  Zoe Newland               =  -1.98      193  |   -0.58 2065 |   -1.40 2748 |  -17.25 2472 |  Southeast Mo. St.
2619  Nseije Ortiz              =  -1.98       91  |   -0.88 2357 |   -1.10 2597 |  -28.63 2829 |  CSU Bakersfield
2620  Mariah Reed-Jones         =  -1.99       90  |   -1.26 2637 |   -0.72 2308 |  -30.13 2867 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Liv Blomkvist             =  -1.99      168  |   -1.02 2463 |   -0.97 2518 |  -15.90 2408 |  Wyoming
2622  Gabby Sweeney             =  -1.99      158  |   -1.80 2859 |   -0.20 1761 |  -11.55 2168 |  Rider
2623  Hailey Buckman            =  -2.00      213  |   -0.29 1749 |   -1.71 2848 |  -17.49 2488 |  Southeast Mo. St.
2624  Paula Acin                =  -2.00       74  |   -2.06 2912 |   +0.06 1463 |  -26.20 2790 |  FIU
2625  Karly Fischer             =  -2.00      165  |   -1.71 2843 |   -0.29 1863 |  -13.01 2244 |  Marist
2626  Miracle Akpotayobo        =  -2.00       70  |   -1.55 2791 |   -0.45 2044 |  -27.28 2810 |  Alabama A&M
2627  Yonta Vaughn              =  -2.00      174  |   -1.60 2809 |   -0.40 1991 |  -31.52 2894 |  Morgan St.
2628  Finley Kennedy            =  -2.00      219  |   -0.73 2223 |   -1.27 2700 |  -16.82 2450 |  West Florida
2629  Kennedi Alexander         =  -2.01      164  |   -0.90 2375 |   -1.11 2604 |  -21.57 2661 |  Lamar University
2630  Lina Fimbo                =  -2.01      124  |   -1.32 2664 |   -0.69 2278 |  -25.67 2779 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Megan Sias                =  -2.02      149  |   -0.41 1867 |   -1.60 2822 |  -24.20 2744 |  Stonehill
2632  Olivia Hilliard           =  -2.02       88  |   -1.07 2512 |   -0.95 2492 |  -16.73 2447 |  East Carolina
2633  Naima Diawara             =  -2.02      142  |   -0.89 2362 |   -1.14 2626 |  -15.23 2363 |  Detroit Mercy
2634  Dallas Pierce             =  -2.04       69  |   -0.86 2343 |   -1.17 2647 |  -32.47 2910 |  Delaware St.
2635  Jesstynie Scott           =  -2.04      140  |   -1.05 2494 |   -0.99 2529 |  -13.85 2289 |  Longwood
2636  Jamaria Freeman           =  -2.04      204  |   -1.53 2781 |   -0.51 2113 |  -15.73 2392 |  UNC Asheville
2637  Grace Okih                =  -2.05      100  |   -0.78 2270 |   -1.27 2701 |  -28.91 2837 |  Wright St.
2638  Sidni Middleton           =  -2.05      141  |   -0.40 1847 |   -1.65 2832 |  -21.23 2650 |  UT Martin
2639  Avery Simmons             =  -2.05       93  |   -0.80 2286 |   -1.26 2694 |  -14.49 2324 |  Loyola Maryland
2640  Amaya Harris              =  -2.06      161  |   -1.08 2515 |   -0.98 2524 |  -27.41 2812 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Paige Engels              =  -2.07       69  |   -1.03 2476 |   -1.03 2552 |  -28.91 2838 |  Cornell
2642  Kayla Solomon             =  -2.07      188  |   -1.58 2801 |   -0.49 2095 |   -7.24 1910 |  UMass Lowell
2643  Mylee Guinn               =  -2.08      113  |   -1.86 2872 |   -0.21 1782 |   +1.27 1316 |  Rice
2644  Ne'vaeh Buntley           =  -2.08      134  |   -0.11 1585 |   -1.97 2921 |  -21.88 2667 |  Jackson St.
2645  Sophia Zufelt             =  -2.08      141  |   -0.89 2366 |   -1.19 2654 |  -18.21 2526 |  Utah Tech
2646  Celina Vilcinskas         =  -2.08      137  |   -1.90 2877 |   -0.18 1744 |  -24.23 2746 |  Charleston So.
2647  Kinley Paterson           =  -2.09       83  |   -0.77 2265 |   -1.32 2725 |  -20.37 2620 |  USC Upstate
2648  Nevaeh Wingate            =  -2.09      125  |   -2.39 2958 |   +0.30 1180 |  -14.55 2329 |  NIU
2649  Audia Young               =  -2.10       69  |   -0.62 2102 |   -1.48 2782 |  -24.28 2747 |  Charlotte
2650  Gwendlyn McGrew           =  -2.10      173  |   -0.53 2003 |   -1.57 2809 |  -17.25 2473 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Maren McKenna             =  -2.10       68  |   -1.67 2834 |   -0.43 2028 |  -24.74 2757 |  Utah Valley
2652  Amanda Baumgarte          =  -2.11      183  |   -1.55 2784 |   -0.56 2163 |   -7.97 1953 |  Manhattan
2653  Eve Blagrove              =  -2.11      135  |   -1.28 2646 |   -0.83 2400 |  -23.67 2728 |  San Jose St.
2654  Jarius Powers             =  -2.11      182  |   -1.68 2836 |   -0.43 2031 |  -16.14 2419 |  Lindenwood
2655  Merit Innocent            =  -2.11      167  |   -0.56 2048 |   -1.55 2802 |  -30.46 2876 |  Morgan St.
2656  Kyera Thornsbury          =  -2.11      169  |   -0.54 2015 |   -1.57 2811 |  -13.00 2243 |  Jacksonville St.
2657  Aaliyah Smith             =  -2.11      149  |   -0.32 1784 |   -1.79 2870 |  -22.35 2682 |  Northern Ariz.
2658  Vanessa Wimberly          =  -2.12      185  |   -1.15 2572 |   -0.96 2508 |  -13.11 2247 |  Alabama A&M
2659  Kambili Nelson            =  -2.12       91  |   -0.98 2434 |   -1.14 2629 |  -28.98 2840 |  Mississippi Val.
2660  Stella Allison            =  -2.13      172  |   -1.37 2701 |   -0.75 2330 |  -24.12 2740 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Shaneka Campbell          =  -2.13       73  |   -0.60 2081 |   -1.53 2795 |  -15.37 2375 |  Richmond
2662  Brooke Murrell            =  -2.13      148  |   -1.08 2519 |   -1.05 2555 |  -22.77 2701 |  Denver
2663  Ella Pelletier            =  -2.13      211  |   -0.46 1919 |   -1.67 2835 |  -19.13 2576 |  Stonehill
2664  Karrell Greene            =  -2.14       75  |   -0.99 2444 |   -1.14 2634 |  -31.37 2892 |  Alabama St.
2665  Kaila Richards            =  -2.14       70  |   -0.18 1643 |   -1.96 2918 |  -19.75 2601 |  Bucknell
2666  Achol Agok                =  -2.14      203  |   -2.15 2928 |   +0.01 1527 |   -6.15 1847 |  UMass Lowell
2667  Briana Young              =  -2.14      109  |   -1.19 2598 |   -0.95 2494 |  -13.50 2264 |  Buffalo
2668  Simone Pugh-Greaves       =  -2.15       68  |   -1.92 2882 |   -0.22 1790 |  -31.32 2891 |  New Haven
2669  Tea Cleante               =  -2.15       94  |   -2.42 2963 |   +0.27 1223 |   -5.36 1791 |  Kansas St.
2670  Yazmin Edwards            =  -2.15      112  |   -1.75 2847 |   -0.40 1990 |  -13.92 2293 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Draya Wacker              =  -2.16      110  |   -0.48 1938 |   -1.68 2840 |  -11.63 2175 |  Weber St.
2672  Lea Nadolny               =  -2.16      172  |   -1.92 2883 |   -0.24 1813 |  -15.42 2379 |  ULM
2673  Mariah Hardy              =  -2.16      109  |   -1.36 2694 |   -0.80 2365 |   -8.95 2010 |  Bucknell
2674  Rhianna Battles           =  -2.16       93  |   -1.10 2529 |   -1.06 2567 |  -27.51 2814 |  Jackson St.
2675  Keanna Coburn             =  -2.17       86  |   -1.03 2472 |   -1.14 2624 |  -32.25 2903 |  Mississippi Val.
2676  Jaela Smith               =  -2.17      132  |   -1.04 2484 |   -1.12 2616 |  -29.67 2861 |  Alcorn
2677  Lexi Castator             =  -2.17      125  |   -1.22 2618 |   -0.95 2495 |  -15.17 2360 |  USC Upstate
2678  Colleen Besachio          =  -2.17       95  |   -0.97 2425 |   -1.20 2661 |  -17.24 2471 |  Rider
2679  Claudia Crespo Sanchez    =  -2.17      161  |   -1.03 2477 |   -1.14 2630 |  -25.58 2777 |  Merrimack
2680  Aaliyah Gayles            =  -2.17      201  |   -0.53 2002 |   -1.64 2830 |  -23.61 2727 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Emerson Thompson          =  -2.17      169  |   -1.12 2545 |   -1.06 2562 |  -18.65 2554 |  Campbell
2682  Asha Walker               =  -2.18       75  |   -1.33 2670 |   -0.85 2414 |  -31.89 2899 |  A&M-Corpus Christi
2683  Danaeja Romero- Ah Sam    =  -2.18      149  |   -0.83 2310 |   -1.35 2738 |  -15.14 2357 |  Georgia St.
2684  Natiah Nelson             =  -2.18      185  |   -1.52 2777 |   -0.67 2256 |  -10.04 2096 |  Toledo
2685  Jordan Jackson            =  -2.19      182  |   -0.30 1754 |   -1.89 2900 |  -27.25 2809 |  Houston Christian
2686  Janavia Gage              =  -2.19       92  |   -1.96 2892 |   -0.23 1800 |  -19.33 2585 |  Charlotte
2687  Acacia Hayes              =  -2.19      176  |   -0.99 2439 |   -1.20 2662 |  -23.33 2720 |  Utah St.
2688  Ane Valle                 =  -2.20      158  |   -1.21 2615 |   -0.98 2520 |  -22.01 2672 |  FDU
2689  Bray'ana Miles            =  -2.20      179  |   -1.85 2869 |   -0.35 1934 |  -18.32 2530 |  Coppin St.
2690  Danyelle London           =  -2.20       79  |   -1.11 2537 |   -1.09 2592 |   -9.51 2048 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Kenaya Klintman           =  -2.20      178  |   -0.70 2189 |   -1.51 2789 |  -12.96 2239 |  Georgia St.
2692  Taylor Swanson            =  -2.21      120  |   -1.34 2684 |   -0.86 2429 |  -23.33 2722 |  UC Riverside
2693  Aaliyah Youngblood        =  -2.21      203  |   -0.34 1795 |   -1.87 2896 |   -5.87 1829 |  Indiana St.
2694  Jordan Brooks             =  -2.22       78  |   -1.86 2870 |   -0.36 1941 |  -25.26 2770 |  Gardner-Webb
2695  Amarah Streiff            =  -2.23      135  |   -1.53 2782 |   -0.70 2284 |  -15.01 2352 |  Colgate
2696  Isis Johnson-Musah        =  -2.24      126  |   -1.08 2514 |   -1.16 2642 |  -15.26 2367 |  Charlotte
2697  Jolie Mantz               =  -2.24      104  |   -1.23 2621 |   -1.01 2541 |  -17.43 2482 |  South Alabama
2698  Claudia Marina Gonzalez   =  -2.25      168  |   -1.56 2795 |   -0.69 2274 |  -22.07 2674 |  Merrimack
2699  Dalanna Carter            =  -2.25      216  |   -0.83 2308 |   -1.42 2762 |   -8.80 2001 |  Old Dominion
2700  Mahogany Cottingham       =  -2.25      120  |   -2.56 2981 |   +0.31 1165 |  -29.96 2864 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Fleur Gamal               =  -2.25      108  |   -2.10 2917 |   -0.15 1711 |  -19.80 2604 |  Colgate
2702  Cece Bonner               =  -2.25      169  |   -0.50 1964 |   -1.75 2860 |  -17.99 2514 |  Oakland
2703  Laura Martinez            =  -2.25      160  |   -0.12 1601 |   -2.13 2949 |  -25.53 2776 |  McNeese
2704  Nevaeh Dickman            =  -2.26      288  |   -0.95 2414 |   -1.31 2722 |  -17.37 2479 |  Eastern Ill.
2705  Chloe Sisco               =  -2.27      101  |   -1.67 2835 |   -0.59 2188 |  -24.89 2763 |  Chicago St.
2706  Liem Bastekar             =  -2.27       73  |   -1.36 2696 |   -0.91 2462 |  -36.98 2948 |  Niagara
2707  Aitana Rosello Lopez      =  -2.28       72  |   -0.98 2436 |   -1.29 2710 |  -31.69 2896 |  Utah St.
2708  Remy Hearn                =  -2.28      164  |   -0.85 2332 |   -1.43 2767 |  -28.03 2823 |  Houston Christian
2709  Tiauna King               =  -2.28      133  |   -1.83 2865 |   -0.45 2049 |  -20.37 2619 |  Troy
2710  Arene Iyekekpolor         =  -2.28      110  |   -1.21 2608 |   -1.08 2580 |  -30.89 2884 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Meja Jägerskog            =  -2.29      101  |   -0.02 1511 |   -2.27 2962 |  -12.86 2237 |  Vermont
2712  Aliyah Collins            =  -2.30      192  |   -0.34 1794 |   -1.96 2917 |  -32.31 2906 |  Southeastern La.
2713  Olivia Poulivaati         =  -2.30      134  |   -0.89 2365 |   -1.41 2756 |  -21.44 2655 |  Nevada
2714  Azjah Reeves              =  -2.31      126  |   -1.39 2717 |   -0.91 2464 |  -24.09 2739 |  Presbyterian
2715  Jana Nogues               =  -2.31      189  |   -1.20 2602 |   -1.11 2602 |  -16.71 2446 |  Valparaiso
2716  Julia Webster             =  -2.31      127  |   -1.59 2806 |   -0.71 2297 |  -24.19 2743 |  Stonehill
2717  Ana Conde                 =  -2.31       79  |   -0.45 1909 |   -1.86 2895 |  -31.98 2900 |  Denver
2718  Carla Subirats            =  -2.32      166  |   -1.18 2586 |   -1.14 2627 |  -11.22 2151 |  UMass Lowell
2719  Kyori Lloyd               =  -2.32      113  |   -1.72 2845 |   -0.60 2197 |  -23.33 2721 |  UC Riverside
2720  Olivia Borsutzki          =  -2.32      194  |   -2.08 2914 |   -0.25 1819 |  -22.93 2710 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kaelyn Flowers            =  -2.33      145  |   -0.50 1967 |   -1.82 2880 |  -17.10 2462 |  Kennesaw St.
2722  Lilah Turnbull            =  -2.33      138  |   -2.15 2926 |   -0.18 1743 |  -32.93 2913 |  Central Mich.
2723  Giselle Dogan             =  -2.33       80  |   -1.34 2676 |   -0.99 2532 |  -18.46 2538 |  SIUE
2724  NyAsia McKelvey           =  -2.33      128  |   -2.42 2962 |   +0.08 1441 |  -18.34 2532 |  Central Conn. St.
2725  Haylie Adamski            =  -2.34      183  |   -1.92 2881 |   -0.42 2005 |  -13.58 2273 |  Lafayette
2726  Caroline Eaglin           =  -2.34      109  |   -1.07 2509 |   -1.27 2698 |  -30.95 2885 |  Northern Ky.
2727  Kenedie Haruna            =  -2.34      137  |   -1.26 2638 |   -1.08 2581 |  -24.00 2737 |  Niagara
2728  Annika Corcoran           =  -2.35      134  |   -1.61 2814 |   -0.74 2316 |  -12.28 2208 |  Cleveland St.
2729  Rebecca Moors             =  -2.35      215  |   -0.62 2109 |   -1.73 2858 |  -12.64 2229 |  Hawaii
2730  Isys Dunphy               =  -2.35       65  |   -1.56 2793 |   -0.80 2361 |  -29.90 2862 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Kamryn McLaurin           =  -2.36      164  |   -1.39 2712 |   -0.97 2511 |  -22.78 2702 |  UTRGV
2732  Kayten Donley             =  -2.36      268  |   -0.65 2140 |   -1.71 2847 |  -18.07 2517 |  Oral Roberts
2733  Kaylani Polk              =  -2.36      163  |   -1.14 2568 |   -1.22 2677 |  -20.38 2622 |  UC Riverside
2734  Wesleigh Fergsuon         =  -2.37      100  |   -0.91 2389 |   -1.45 2773 |  -31.61 2895 |  Mount St. Mary's
2735  Liz Udeze                 =  -2.37      122  |   -0.42 1874 |   -1.95 2915 |  -18.64 2552 |  Hawaii
2736  Dalayja Hurt-Floyd        =  -2.38      117  |   -1.63 2822 |   -0.74 2319 |  -40.55 2971 |  Southern U.
2737  Skyla Mastronardi         =  -2.40      114  |   -1.29 2648 |   -1.11 2610 |  -14.79 2344 |  William & Mary
2738  Sydnie Rodriguez          =  -2.40      169  |   -1.34 2680 |   -1.06 2565 |  -19.68 2599 |  San Jose St.
2739  Juliana Aragon            =  -2.40      158  |   +0.10 1412 |   -2.50 2988 |  -15.16 2358 |  Cal St. Fullerton
2740  London Gamble             =  -2.40      149  |   -1.34 2679 |   -1.07 2569 |  -20.97 2644 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Olivia Smith              =  -2.41      228  |   -0.81 2291 |   -1.60 2821 |  -20.43 2628 |  UT Martin
2742  Camryn Golston            =  -2.41      130  |   +0.76  819 |   -3.17 3012 |  -17.68 2502 |  South Alabama
2743  Allia von Schlegell       =  -2.41      184  |   -1.20 2601 |   -1.21 2671 |  -17.18 2466 |  Valparaiso
2744  Aretha Linger             =  -2.41      167  |   -1.31 2663 |   -1.10 2596 |  -21.97 2670 |  Presbyterian
2745  Indiya Bowen              =  -2.41      203  |   -1.41 2722 |   -1.00 2537 |  -17.78 2507 |  Ark.-Pine Bluff
2746  Daniella Matus            =  -2.42       98  |   -0.60 2084 |   -1.81 2877 |  -23.96 2734 |  Delaware
2747  Makayla Roberson          =  -2.42      183  |   -1.46 2745 |   -0.96 2503 |  -21.05 2645 |  Samford
2748  Kayla Sullivan            =  -2.43       75  |   -1.03 2469 |   -1.40 2753 |  -29.15 2847 |  Kennesaw St.
2749  Hana Abdel Aal            =  -2.43      126  |   -1.01 2457 |   -1.42 2765 |  -32.18 2901 |  Bellarmine
2750  Shaine Parker             =  -2.43       90  |   -1.57 2796 |   -0.86 2426 |  -42.80 2989 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kyleigh Brown             =  -2.44      265  |   -0.50 1960 |   -1.94 2912 |  -14.50 2325 |  Portland St.
2752  Kristen Johnson           =  -2.45      132  |   -0.92 2397 |   -1.52 2793 |  -25.82 2781 |  Florida A&M
2753  Cadence Dykstra           =  -2.45      276  |   -2.34 2954 |   -0.10 1661 |  -14.63 2333 |  Lindenwood
2754  Lydia Cajuste             =  -2.45       68  |   -0.99 2445 |   -1.46 2775 |  -32.43 2909 |  SFA
2755  Olivia Alvarez            =  -2.45      254  |   -1.02 2462 |   -1.44 2770 |  -10.33 2112 |  Maine
2756  Hannah Smith              =  -2.45      172  |   -1.11 2541 |   -1.34 2734 |  -22.00 2671 |  Troy
2757  Kendall Dykstra           =  -2.46      135  |   -0.74 2233 |   -1.71 2850 |  -21.06 2647 |  Utah Tech
2758  Lauren Walker             =  -2.46       99  |   -1.44 2737 |   -1.02 2543 |  -23.89 2733 |  UNI
2759  Saoirse Smart             =  -2.46       80  |   -1.71 2841 |   -0.75 2326 |  -31.27 2890 |  Presbyterian
2760  Alyssa Bowen              =  -2.46      142  |   -0.90 2373 |   -1.56 2805 |  -19.67 2598 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Myla Benton               =  -2.46       96  |   -1.52 2778 |   -0.94 2489 |  -13.92 2292 |  Temple
2762  Helen Holley              =  -2.47      103  |   -0.41 1856 |   -2.06 2934 |  -27.79 2816 |  Ball St.
2763  Paris Locke               =  -2.47      172  |   -1.64 2827 |   -0.83 2387 |  -22.31 2681 |  N.C. A&T
2764  Kyra Webb                 =  -2.47      132  |   -2.04 2904 |   -0.44 2035 |  -14.37 2319 |  Hawaii
2765  Iriona Gravley            =  -2.48      107  |   -0.91 2388 |   -1.57 2807 |  -35.84 2933 |  FDU
2766  Shun'teria Anumele        =  -2.48      107  |   -1.48 2752 |   -1.00 2535 |  -24.88 2762 |  Alabama A&M
2767  Kaylynn Janes             =  -2.48      126  |   -2.41 2961 |   -0.07 1625 |  -22.66 2693 |  UNI
2768  Eryn McKinzie             =  -2.48      125  |   -0.24 1708 |   -2.24 2958 |  -41.02 2974 |  Southeastern La.
2769  Cici Hernandez            =  -2.49      178  |   -0.67 2158 |   -1.81 2878 |  -16.46 2434 |  Mercyhurst
2770  Alecia Doyle              =  -2.50      138  |   -1.97 2893 |   -0.53 2130 |  -14.64 2335 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Lexi Salazar              =  -2.50      138  |   -1.17 2580 |   -1.34 2732 |  -16.25 2423 |  American
2772  Payton Futch              =  -2.51      109  |   -1.61 2816 |   -0.90 2454 |  -21.50 2657 |  Little Rock
2773  Mia Jordan                =  -2.51      134  |   -1.55 2786 |   -0.96 2507 |  -16.56 2438 |  Fla. Atlantic
2774  Julieta Ceja              =  -2.51      197  |   -1.51 2771 |   -1.01 2539 |  -14.76 2342 |  South Alabama
2775  Praise Matthews           =  -2.52       82  |   -2.43 2964 |   -0.09 1645 |  -36.71 2943 |  Le Moyne
2776  Lanae Riley               =  -2.52      216  |   -0.69 2176 |   -1.83 2885 |  -20.07 2609 |  Morehead St.
2777  Teniesha Clarke           =  -2.52      136  |   -0.76 2252 |   -1.76 2863 |  -20.22 2614 |  Akron
2778  Kaylee Ward               =  -2.52      137  |   -0.75 2244 |   -1.77 2865 |  -25.94 2784 |  Oral Roberts
2779  Laura Vera Ramirez        =  -2.53      193  |   -1.27 2640 |   -1.26 2695 |  -16.16 2421 |  New Haven
2780  Kate Allard               =  -2.53      193  |   -0.44 1892 |   -2.09 2940 |  -10.02 2094 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Hedda Hakanson            =  -2.53      110  |   -1.80 2861 |   -0.73 2311 |  -13.66 2277 |  UMass Lowell
2782  ADENA.WEBSTER             =  -2.53      153  |   -1.82 2862 |   -0.71 2293 |  -17.16 2463 |  South Carolina St.
2783  Ashari Cassell            =  -2.54       99  |   -0.50 1971 |   -2.03 2932 |  -23.04 2713 |  Cal St. Fullerton
2784  Morgan Boyd               =  -2.55      120  |   -0.52 1986 |   -2.03 2931 |  -28.24 2825 |  McNeese
2785  Erica Hall                =  -2.55      202  |   -1.33 2669 |   -1.23 2680 |  -16.00 2413 |  Mercyhurst
2786  Marley Jeffers            =  -2.55      193  |   -2.35 2955 |   -0.20 1771 |  -28.66 2831 |  UMES
2787  Layke Fields              =  -2.56       77  |   -2.54 2978 |   -0.01 1560 |  -28.15 2824 |  Mercyhurst
2788  Angel Wilkinson           =  -2.56      177  |   -2.68 2990 |   +0.12 1407 |  -15.63 2387 |  Grambling
2789  Heidi Smith               =  -2.56      243  |   -1.35 2692 |   -1.21 2670 |  -19.48 2594 |  Morehead St.
2790  Candela Garcia-Escribano  =  -2.57      240  |   -2.45 2967 |   -0.11 1669 |  -20.79 2640 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Ophelia Powell            =  -2.57       64  |   -1.79 2855 |   -0.78 2349 |  -30.22 2869 |  Wyoming
2792  Neta Mayshar              =  -2.58      103  |   -1.46 2746 |   -1.11 2606 |  -14.07 2301 |  Vermont
2793  Saray White               =  -2.58       86  |   -0.64 2135 |   -1.94 2913 |  -25.19 2769 |  CSUN
2794  Reese Roggenburk          =  -2.58      180  |   -1.25 2633 |   -1.33 2726 |  -22.44 2686 |  Stonehill
2795  Rylan Buschell            =  -2.58      147  |   -2.40 2960 |   -0.18 1745 |  -34.85 2924 |  Central Mich.
2796  Jasmine Felton            =  -2.58      261  |   -0.98 2433 |   -1.61 2824 |  -15.73 2393 |  Campbell
2797  Jailynn Clayton           =  -2.58      185  |   -1.95 2887 |   -0.64 2235 |  -29.56 2858 |  UMES
2798  Dylan Swindle             =  -2.59      159  |   -0.11 1594 |   -2.48 2987 |  -16.40 2432 |  Cal St. Fullerton
2799  Peyton Wohlford           =  -2.60      107  |   -1.72 2844 |   -0.88 2443 |  -22.07 2673 |  Wyoming
2800  Ashley Buragas            =  -2.60      138  |   -1.57 2799 |   -1.03 2546 |  -30.26 2870 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Janette Aarnio            =  -2.60      198  |   -0.93 2398 |   -1.68 2839 |  -22.48 2688 |  UTRGV
2802  Grace Lanier              =  -2.60      196  |   -0.93 2401 |   -1.68 2838 |  -13.69 2281 |  Georgia St.
2803  LeAire Nicks              =  -2.61       95  |   -1.39 2710 |   -1.22 2676 |  -22.70 2697 |  Norfolk St.
2804  Abby Price                =  -2.61      130  |   -1.42 2727 |   -1.19 2656 |  -20.37 2621 |  Maine
2805  Avery Blue                =  -2.61       87  |   -2.04 2909 |   -0.57 2168 |  -38.06 2957 |  Wagner
2806  Kailyn Berry              =  -2.61      114  |   -0.96 2423 |   -1.65 2833 |  -26.74 2801 |  Long Beach St.
2807  Nandinkhusel Nyamjav      =  -2.62      191  |   -0.88 2359 |   -1.74 2859 |  -22.26 2679 |  Tennessee St.
2808  Amy Pateman               =  -2.63       85  |   -1.09 2524 |   -1.54 2800 |  -29.40 2851 |  UC Riverside
2809  Chloe Gannon              =  -2.63      123  |   -1.34 2678 |   -1.29 2712 |  -21.93 2669 |  Southern Ind.
2810  Jawelle Daquin            =  -2.63      108  |   -2.21 2937 |   -0.42 2011 |  -38.67 2961 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Taryn Thompson            =  -2.64       72  |   -2.15 2927 |   -0.49 2090 |  -29.54 2857 |  Gardner-Webb
2812  Mihjae Hayes              =  -2.64      224  |   -1.95 2890 |   -0.69 2272 |  -30.14 2868 |  Morgan St.
2813  Kenadi Banks              =  -2.65       96  |   -1.13 2559 |   -1.52 2791 |  -40.87 2973 |  N.C. Central
2814  Valentina Vrcan           =  -2.66      176  |   -1.44 2735 |   -1.22 2674 |  -15.14 2356 |  Central Conn. St.
2815  Hana Predojevic           =  -2.66      186  |   -0.55 2029 |   -2.10 2943 |  -20.19 2613 |  Campbell
2816  Dessirae Ulmer            =  -2.67       77  |   -0.77 2267 |   -1.89 2901 |  -41.20 2976 |  Cal Poly
2817  Kaliya Perry              =  -2.67      163  |   -1.60 2811 |   -1.07 2575 |  -33.90 2919 |  UMES
2818  Nyodie Guerard            =  -2.68      152  |   -2.18 2931 |   -0.50 2098 |  -29.45 2854 |  Mount St. Mary's
2819  Tove Caesar               =  -2.68      138  |   -1.27 2642 |   -1.41 2755 |  -33.05 2915 |  Houston Christian
2820  Safiyah Sugapong          =  -2.68       85  |   -1.48 2754 |   -1.20 2660 |  -30.32 2873 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Mariam Alowonle           =  -2.69       65  |   -2.02 2901 |   -0.67 2263 |  -39.67 2966 |  Grambling
2822  Rayne Durant              =  -2.70      164  |   -1.51 2773 |   -1.19 2655 |  -13.83 2288 |  Howard
2823  Avary Brewer              =  -2.70       70  |   -1.88 2875 |   -0.82 2374 |  -38.35 2959 |  Samford
2824  Erin Henry                =  -2.70      172  |   -1.64 2824 |   -1.06 2564 |  -18.34 2531 |  ULM
2825  Mireia Jurado             =  -2.70      207  |   -1.13 2555 |   -1.58 2812 |  -15.05 2353 |  Loyola Chicago
2826  Tanavia Turpin            =  -2.71      186  |   -1.92 2880 |   -0.78 2350 |  -19.34 2587 |  New Haven
2827  Jah'Nae Stevens           =  -2.71       91  |   -0.93 2402 |   -1.78 2866 |  -25.43 2772 |  Central Conn. St.
2828  Taylor Donaldson          =  -2.71      187  |   -1.31 2661 |   -1.40 2751 |  -17.51 2491 |  Wyoming
2829  Lucia Chico Fernandez     =  -2.71       67  |   -1.00 2449 |   -1.71 2851 |  -40.14 2969 |  Long Beach St.
2830  Katarina Veljovic         =  -2.73      174  |   -1.49 2763 |   -1.24 2686 |  -29.20 2848 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Summer Davis              =  -2.73      201  |   -2.27 2942 |   -0.47 2062 |  -29.48 2855 |  Central Mich.
2832  Joy Osigwe                =  -2.73      109  |   -0.63 2124 |   -2.10 2942 |  -23.89 2732 |  Fordham
2833  Madison Holden            =  -2.74      178  |   -1.11 2542 |   -1.62 2826 |  -16.29 2427 |  Grambling
2834  Kati Ollilainen           =  -2.74      242  |   -2.10 2916 |   -0.64 2232 |  -14.64 2334 |  Wyoming
2835  Lihi Azouri               =  -2.74      139  |   -0.63 2120 |   -2.11 2944 |  -17.79 2508 |  Saint Mary's (CA)
2836  Taziya Harris             =  -2.74      123  |   -1.02 2460 |   -1.73 2856 |  -21.39 2654 |  Alabama A&M
2837  Alexis Swillis            =  -2.74      146  |   -1.88 2876 |   -0.86 2428 |  -22.50 2689 |  Nevada
2838  Nikki Stanic              =  -2.76       89  |   -1.41 2724 |   -1.34 2737 |  -37.15 2949 |  Houston Christian
2839  Tyler Jones               =  -2.76      172  |   -1.20 2603 |   -1.56 2804 |  -25.45 2774 |  UT Martin
2840  Raven LeXander            =  -2.76      135  |   -2.37 2957 |   -0.39 1975 |  -25.02 2768 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Nevaeh Williams           =  -2.77      138  |   -2.25 2941 |   -0.51 2114 |  -30.74 2882 |  Central Mich.
2842  JADORE.HAYES.HAYES        =  -2.77       89  |   -1.78 2853 |   -1.00 2534 |  -23.29 2717 |  South Carolina St.
2843  Leah Bullard              =  -2.79       80  |   -1.38 2705 |   -1.41 2757 |  -33.10 2916 |  Northern Ariz.
2844  Amaya Shaw                =  -2.79      128  |   -1.40 2720 |   -1.38 2745 |  -24.04 2738 |  UNC Asheville
2845  Janessa Williams          =  -2.79      222  |   -1.56 2792 |   -1.24 2687 |  -19.15 2578 |  LIU
2846  Taliah Martin             =  -2.80       68  |   -1.99 2898 |   -0.80 2364 |  -38.85 2962 |  Troy
2847  DeAvion Wilson            =  -2.80      224  |   -0.98 2435 |   -1.82 2879 |  -32.59 2911 |  Texas Southern
2848  Mya Mayberry              =  -2.80       93  |   -0.87 2349 |   -1.93 2909 |  -20.59 2633 |  North Florida
2849  Makayla Legette           =  -2.81      130  |   -1.60 2810 |   -1.21 2666 |  -19.36 2588 |  Gardner-Webb
2850  Addison Melton            =  -2.81      186  |   +0.17 1335 |   -2.98 3009 |  -20.42 2624 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Ebere Egbirika            =  -2.81      121  |   -1.35 2690 |   -1.46 2777 |  -29.05 2844 |  Saint Peter's
2852  Madison Bush-Lewis        =  -2.82      137  |   -2.29 2944 |   -0.53 2127 |  -18.47 2540 |  Winthrop
2853  Tahjae Hawes              =  -2.82      122  |   -0.92 2392 |   -1.90 2903 |  -19.32 2583 |  Bethune-Cookman
2854  Jahzara Leamon            =  -2.83       71  |   -2.34 2953 |   -0.48 2082 |  -47.11 3001 |  Morgan St.
2855  Konstantina Mantziori     =  -2.83      188  |   -1.46 2742 |   -1.37 2743 |  -18.57 2547 |  Lindenwood
2856  Kiyla Fowler              =  -2.84      111  |   -1.12 2553 |   -1.72 2853 |  -29.48 2856 |  Mount St. Mary's
2857  Gianna Nichols            =  -2.85      164  |   -1.29 2654 |   -1.55 2803 |  -29.45 2853 |  Le Moyne
2858  Karmen McDuffie           =  -2.85       76  |   -1.21 2610 |   -1.64 2829 |  -42.43 2987 |  Mount St. Mary's
2859  Lily Deng Lual            =  -2.85       92  |   -2.21 2936 |   -0.64 2238 |  -41.39 2977 |  Niagara
2860  Lamaria Estridge          =  -2.88      169  |   -0.43 1891 |   -2.44 2983 |  -20.64 2634 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  CHASE.THOMAS              =  -2.88      172  |   -2.59 2983 |   -0.30 1874 |  -13.09 2246 |  South Carolina St.
2862  Laila Hankerson           =  -2.89      152  |   -1.97 2894 |   -0.91 2467 |  -17.66 2500 |  Colgate
2863  Jayden Terry              =  -2.89      183  |   -0.67 2164 |   -2.21 2956 |  -24.68 2755 |  Wright St.
2864  Madison Johnson           =  -2.90      113  |   -2.40 2959 |   -0.50 2104 |  -30.37 2874 |  CSU Bakersfield
2865  Shiriah Harris            =  -2.90       90  |   -2.44 2965 |   -0.47 2064 |  -24.79 2758 |  Gardner-Webb
2866  Breana Delaney            =  -2.91      159  |   -1.55 2785 |   -1.36 2740 |  -25.64 2778 |  Stonehill
2867  Maria Kealy               =  -2.91      132  |   -0.60 2075 |   -2.32 2972 |  -19.11 2575 |  Quinnipiac
2868  Kendal Moxey              =  -2.92      151  |   -1.09 2521 |   -1.83 2886 |  -30.49 2877 |  Le Moyne
2869  Ella Meabon               =  -2.93      182  |   -2.31 2948 |   -0.63 2220 |  -15.77 2395 |  Colgate
2870  Ahmani Klabunde           =  -2.93      165  |   -0.77 2262 |   -2.17 2952 |  -18.20 2525 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Nina Višnjevac            =  -2.94      148  |   -0.28 1738 |   -2.66 2998 |  -18.88 2567 |  American
2872  Makylah Moore             =  -2.97      197  |   -1.04 2483 |   -1.92 2908 |  -30.38 2875 |  UMES
2873  Kaitlyn Adams             =  -2.98      155  |   -1.83 2867 |   -1.14 2632 |  -38.86 2963 |  Texas Southern
2874  Annarose Tyre             =  -2.98      249  |   -0.56 2044 |   -2.42 2981 |  -18.16 2520 |  West Florida
2875  Evelyn Freeman            =  -2.99      138  |   -1.15 2571 |   -1.83 2889 |  -21.54 2658 |  Tennessee Tech
2876  Keona McGee               =  -2.99      191  |   -1.00 2447 |   -2.00 2924 |  -22.57 2691 |  Chicago St.
2877  Grecia Ferrer Leal        =  -3.00      202  |   -2.86 3000 |   -0.14 1708 |  -14.38 2321 |  FIU
2878  Bailey Burns              =  -3.01      132  |   -2.64 2986 |   -0.37 1951 |  -43.45 2991 |  Texas Southern
2879  Favour Anyaele            =  -3.01      154  |   -2.46 2968 |   -0.55 2149 |  -26.95 2804 |  Stetson
2880  Tacko Sy                  =  -3.01       70  |   -1.50 2768 |   -1.51 2787 |  -45.07 2995 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Izabella Asp              =  -3.05      129  |   -1.09 2526 |   -1.96 2916 |  -16.26 2425 |  UMass Lowell
2882  Keelie Kronberger         =  -3.06      187  |   -1.48 2751 |   -1.58 2813 |  -21.65 2663 |  Oral Roberts
2883  Somah Kamara              =  -3.06      245  |   -1.16 2574 |   -1.90 2904 |  -20.27 2616 |  Tennessee St.
2884  Jada Landers              =  -3.06      159  |   -1.99 2897 |   -1.07 2578 |  -35.57 2931 |  Texas Southern
2885  Agatha Agba               =  -3.08      110  |   -1.48 2759 |   -1.59 2818 |  -35.17 2928 |  Wagner
2886  Kristen Kelly             =  -3.08      229  |   -2.44 2966 |   -0.64 2233 |  -22.68 2695 |  Merrimack
2887  Lauren Nelson             =  -3.08      125  |   -1.36 2693 |   -1.73 2857 |  -35.57 2930 |  Alcorn
2888  Sydney Huskey             =  -3.10       83  |   -1.47 2748 |   -1.63 2828 |  -41.50 2978 |  LIU
2889  Sara Basaran              =  -3.11      194  |   -1.35 2688 |   -1.76 2862 |  -29.00 2841 |  Northern Ky.
2890  Aliza Murray              =  -3.11      141  |   -2.22 2938 |   -0.89 2449 |  -32.68 2912 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Hannah Fields             =  -3.12      175  |   -2.58 2982 |   -0.54 2141 |  -30.74 2883 |  Houston Christian
2892  Avery Kelley              =  -3.14      252  |   -0.88 2358 |   -2.25 2961 |  -22.82 2703 |  Evansville
2893  Laia Monclova             =  -3.16      209  |   -1.43 2731 |   -1.73 2855 |  -22.91 2707 |  Denver
2894  Jada Bates                =  -3.16      181  |   -1.59 2804 |   -1.57 2810 |  -23.84 2730 |  N.C. A&T
2895  Gabrielle Edo             =  -3.16      150  |   -1.37 2700 |   -1.79 2871 |  -39.97 2967 |  LSU New Orleans
2896  Cadence Johnson           =  -3.16      111  |   -1.84 2868 |   -1.33 2727 |  -25.45 2773 |  UAlbany
2897  Marina Artero             =  -3.17      240  |   -1.61 2815 |   -1.56 2806 |  -23.48 2726 |  Evansville
2898  Kalise Hill               =  -3.17      199  |   -1.49 2761 |   -1.68 2841 |  -30.26 2872 |  UMES
2899  Jayla Koser               =  -3.18      150  |   -1.50 2767 |   -1.67 2837 |  -32.27 2904 |  Mount St. Mary's
2900  Victoria Baker            =  -3.18      205  |   -1.35 2687 |   -1.83 2888 |  -23.29 2716 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Dacarra Ward              =  -3.20      175  |   -1.08 2517 |   -2.12 2947 |  -23.30 2719 |  Southeast Mo. St.
2902  Tajenae Gooden            =  -3.21      208  |   -0.59 2071 |   -2.62 2997 |  -37.21 2950 |  LSU New Orleans
2903  Yasmine Djibril           =  -3.21      159  |   -2.65 2988 |   -0.57 2166 |  -18.16 2521 |  Canisius
2904  Asia Keels                =  -3.22      116  |   -2.14 2923 |   -1.08 2582 |  -22.10 2675 |  Norfolk St.
2905  Nahia Esnaola             =  -3.23      112  |   -1.65 2829 |   -1.58 2814 |  -36.20 2936 |  Wagner
2906  Shani Clark               =  -3.24       71  |   -1.82 2863 |   -1.42 2761 |  -54.07 3010 |  Morgan St.
2907  Triniti Ralston           =  -3.24      114  |   -2.04 2905 |   -1.20 2664 |  -36.58 2940 |  Bellarmine
2908  Lenora Nkangwen           =  -3.26       85  |   -1.86 2871 |   -1.40 2747 |  -43.54 2992 |  Mount St. Mary's
2909  Jadaya Branch             =  -3.26      161  |   -0.99 2440 |   -2.27 2963 |  -38.98 2964 |  LSU New Orleans
2910  Alisha Nunley             =  -3.26      130  |   -2.79 2998 |   -0.47 2070 |  -42.06 2984 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Avari Berry               =  -3.27      246  |   -1.39 2716 |   -1.87 2897 |  -22.62 2692 |  McNeese
2912  Sydney Postell            =  -3.28       70  |   -1.34 2686 |   -1.94 2911 |  -48.39 3006 |  Le Moyne
2913  Ja'la Douglas             =  -3.28      164  |   -1.04 2480 |   -2.25 2960 |  -30.00 2865 |  Mississippi Val.
2914  Joi Williams              =  -3.29      203  |   -3.04 3004 |   -0.25 1820 |  -24.14 2741 |  Merrimack
2915  Becca Milon               =  -3.29      149  |   -1.45 2739 |   -1.84 2890 |  -26.54 2798 |  Northwestern St.
2916  LaNicia Parker            =  -3.29      211  |   -2.15 2925 |   -1.14 2633 |  -19.66 2596 |  UNC Asheville
2917  Zainab Olalekan           =  -3.30      109  |   -1.38 2706 |   -1.92 2906 |  -13.50 2263 |  UTEP
2918  Blessing Teamer           =  -3.30       79  |   -1.87 2873 |   -1.43 2768 |  -34.43 2922 |  Little Rock
2919  Sophia Ross               =  -3.31       92  |   -1.90 2878 |   -1.41 2759 |  -29.63 2859 |  UNC Asheville
2920  Nicole Willardson         =  -3.31      116  |   -1.52 2776 |   -1.80 2872 |  -17.55 2492 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sophia Priestley          =  -3.32      123  |   -2.14 2924 |   -1.17 2649 |  -35.23 2929 |  Wagner
2922  Ixana Winters             =  -3.34      226  |   -1.33 2671 |   -2.01 2927 |  -26.00 2786 |  Mississippi Val.
2923  Clara Glad                =  -3.36      264  |   -2.19 2932 |   -1.17 2643 |  -21.32 2651 |  Eastern Ill.
2924  Mackenzie Joseph          =  -3.38       92  |   -2.55 2979 |   -0.83 2395 |  -48.34 3005 |  LSU New Orleans
2925  Solene Jackson            =  -3.38       96  |   -2.64 2985 |   -0.74 2315 |  -27.59 2815 |  Jacksonville St.
2926  Dasia Hyams               =  -3.38      196  |   -1.57 2798 |   -1.81 2875 |  -30.26 2871 |  Houston Christian
2927  Natalie Huff              =  -3.39      158  |   -0.23 1699 |   -3.15 3011 |  -37.98 2954 |  Southeastern La.
2928  Kennedy Coles             =  -3.40      148  |   -1.35 2689 |   -2.06 2933 |  -30.96 2886 |  Niagara
2929  Krystal Haddock           =  -3.43      159  |   -2.33 2951 |   -1.10 2599 |  -26.18 2789 |  Presbyterian
2930  Shaniyah McCarthy         =  -3.45      106  |   -0.75 2240 |   -2.70 3000 |  -36.91 2945 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Sarah Hurley              =  -3.47      171  |   -0.68 2168 |   -2.79 3004 |  -15.88 2406 |  Cleveland St.
2932  Gaia Castelli             =  -3.49      168  |   -1.11 2543 |   -2.37 2976 |  -32.19 2902 |  Northern Ky.
2933  Katie Leonard             =  -3.50      128  |   -0.90 2377 |   -2.59 2994 |  -22.44 2687 |  Cornell
2934  Chloe Crawford            =  -3.50      130  |   -1.79 2857 |   -1.70 2844 |  -38.37 2960 |  N.C. Central
2935  Yar Manyiel               =  -3.52       93  |   -2.28 2943 |   -1.23 2684 |  -36.27 2938 |  Southeast Mo. St.
2936  Skylah Kemp               =  -3.55      197  |   -1.43 2733 |   -2.11 2945 |  -30.09 2866 |  Delaware St.
2937  Jade Campbell             =  -3.55      130  |   -1.94 2885 |   -1.60 2823 |  -36.79 2944 |  Niagara
2938  Maddy Tauro               =  -3.55       85  |   -2.34 2952 |   -1.22 2673 |  -45.71 2996 |  Cal Poly
2939  Dzenifera Rieksta         =  -3.57      147  |   -2.15 2929 |   -1.41 2760 |  -35.10 2927 |  Northern Ky.
2940  Jaida Cameron             =  -3.57      122  |   -1.58 2800 |   -1.99 2923 |  -37.47 2951 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Phoena Dadson             =  -3.59      103  |   -2.07 2913 |   -1.52 2794 |  -39.06 2965 |  Stonehill
2942  Leigha Acoff              =  -3.60      105  |   -1.78 2854 |   -1.82 2882 |  -40.77 2972 |  Bellarmine
2943  Sierra Chambers           =  -3.61      172  |   -1.60 2813 |   -2.01 2925 |  -23.29 2718 |  Nevada
2944  Lillian Merow             =  -3.61       90  |   -0.81 2293 |   -2.80 3005 |  -51.06 3009 |  Southeastern La.
2945  Marianah Achol            =  -3.63      165  |   -2.54 2977 |   -1.09 2591 |  -43.17 2990 |  Texas Southern
2946  Iva Cholakoska            =  -3.65      155  |   -1.94 2886 |   -1.70 2843 |  -33.95 2920 |  Charleston So.
2947  Mazzy O'Brien             =  -3.65      156  |   -2.79 2999 |   -0.87 2433 |  -27.12 2807 |  Chicago St.
2948  Corynne Hauser            =  -3.66      127  |   -1.05 2493 |   -2.61 2996 |  -22.31 2680 |  Kent St.
2949  Shania Nichols            =  -3.66      155  |   -1.25 2627 |   -2.41 2980 |  -20.69 2635 |  Kennesaw St.
2950  Anaja Hall                =  -3.70       93  |   -2.35 2956 |   -1.34 2735 |  -56.08 3013 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Zara Sestan               =  -3.71      187  |   -2.77 2997 |   -0.94 2490 |  -31.03 2888 |  Charleston So.
2952  Eli Clark                 =  -3.74      167  |   -1.98 2896 |   -1.75 2861 |  -32.37 2907 |  Le Moyne
2953  Kayce Hyman               =  -3.74      138  |   -1.95 2888 |   -1.79 2869 |  -36.60 2941 |  Bellarmine
2954  Sophie Locatelli          =  -3.74      249  |   -2.76 2996 |   -0.99 2527 |  -23.00 2712 |  Stetson
2955  Rylee Sagester            =  -3.78      193  |   -1.07 2510 |   -2.70 3001 |  -27.21 2808 |  Wright St.
2956  Nicora Patrick            =  -3.79      111  |   -1.95 2889 |   -1.83 2887 |  -27.83 2819 |  Central Conn. St.
2957  Maya McCorkle             =  -3.80      189  |   -2.55 2980 |   -1.25 2693 |  -31.22 2889 |  Delaware St.
2958  Janai Jordan              =  -3.83      189  |   -2.30 2946 |   -1.54 2797 |  -23.86 2731 |  West Florida
2959  Coumba Keita              =  -3.84      108  |   -2.88 3001 |   -0.96 2509 |  -42.53 2988 |  Bellarmine
2960  Genesis Schneeberg        =  -3.86      191  |   -1.55 2790 |   -2.31 2970 |  -22.69 2696 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jacque Giron              =  -3.87       65  |   -1.40 2719 |   -2.47 2986 |  -66.94 3015 |  Prairie View
2962  Sierra Patricio           =  -3.87      191  |   -2.03 2902 |   -1.84 2892 |  -25.73 2780 |  Saint Peter's
2963  Jayden Scott              =  -3.89      248  |   -1.37 2697 |   -2.52 2990 |  -24.52 2752 |  Evansville
2964  Jamie Kent                =  -3.94      219  |   -2.01 2900 |   -1.93 2910 |  -25.00 2766 |  Merrimack
2965  Alivia Landy              =  -3.97      137  |   -2.89 3003 |   -1.07 2576 |  -35.01 2926 |  Wagner
2966  Kaylie Carr               =  -3.97       73  |   -1.46 2747 |   -2.51 2989 |  -63.63 3014 |  Prairie View
2967  Nihoa Dunn                =  -4.01      224  |   -1.41 2725 |   -2.60 2995 |  -19.79 2603 |  Portland St.
2968  Jazlyn Johnson            =  -4.04       84  |   -1.76 2848 |   -2.28 2966 |  -50.24 3008 |  Alcorn
2969  Alyssa Febres             =  -4.07      166  |   -2.04 2906 |   -2.03 2929 |  -27.87 2820 |  Presbyterian
2970  Chrishunti Walker         =  -4.10       88  |   -2.12 2920 |   -1.98 2922 |  -49.39 3007 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Zaria Hurston             =  -4.11      132  |   -2.52 2975 |   -1.59 2815 |  -47.25 3003 |  Southern U.
2972  Abigail Shoff             =  -4.14      204  |   -2.04 2910 |   -2.10 2941 |  -18.86 2565 |  Saint Mary's (CA)
2973  Molly Masingale           =  -4.15      239  |   -2.49 2972 |   -1.66 2834 |  -20.77 2638 |  Wofford
2974  Niah Rhodes               =  -4.17      168  |   -0.61 2096 |   -3.55 3013 |  -30.55 2878 |  Florida A&M
2975  Bryana Block              =  -4.25      227  |   -3.15 3007 |   -1.09 2593 |  -28.81 2835 |  Mississippi Val.
2976  Icesis Thomas             =  -4.25       73  |   -2.71 2992 |   -1.55 2801 |  -46.91 3000 |  Tennessee St.
2977  Skye Pepp                 =  -4.26      216  |   -1.91 2879 |   -2.35 2975 |  -30.59 2880 |  Delaware St.
2978  Valentina Saric           =  -4.27      142  |   -2.73 2994 |   -1.54 2796 |  -36.97 2947 |  Mount St. Mary's
2979  Kayla Lindsey             =  -4.28      172  |   -3.36 3011 |   -0.92 2475 |  -24.89 2764 |  ULM
2980  Sami Mancini              =  -4.38      181  |   -2.08 2915 |   -2.30 2969 |  -32.30 2905 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Destinie Gordon           =  -4.39      186  |   -1.50 2764 |   -2.89 3008 |  -41.89 2982 |  LSU New Orleans
2982  Michaela Bogans           =  -4.39      193  |   -3.49 3013 |   -0.91 2460 |  -42.32 2986 |  Texas Southern
2983  Courtney Swider           =  -4.40      175  |   -2.11 2919 |   -2.29 2968 |  -25.85 2782 |  Wofford
2984  Kara Bartels              =  -4.42      142  |   -3.15 3006 |   -1.27 2702 |  -41.92 2983 |  Central Mich.
2985  Jillian Dingler           =  -4.47      230  |   -3.20 3008 |   -1.27 2697 |  -19.34 2586 |  Central Conn. St.
2986  Sofia Ekh                 =  -4.48      190  |   -2.31 2949 |   -2.17 2953 |  -33.47 2917 |  Charleston So.
2987  Marisa Gant               =  -4.48      186  |   -2.24 2939 |   -2.24 2959 |  -28.69 2833 |  Chicago St.
2988  Jalyn Moore               =  -4.51      243  |   -2.11 2918 |   -2.40 2978 |  -29.13 2846 |  Niagara
2989  Kaiden Kreinhagen         =  -4.52      258  |   -2.33 2950 |   -2.19 2954 |  -25.37 2771 |  Evansville
2990  Jailenn Green             =  -4.55      150  |   -2.46 2969 |   -2.09 2939 |  -41.61 2980 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Gianna Ericksen           =  -4.61      151  |   -2.53 2976 |   -2.08 2937 |  -47.64 3004 |  LSU New Orleans
2992  Eva Andrews               =  -4.62      128  |   -2.16 2930 |   -2.46 2985 |  -40.12 2968 |  Mount St. Mary's
2993  Lauren Cummings           =  -4.63      159  |   -2.20 2935 |   -2.43 2982 |  -37.71 2953 |  Charleston So.
2994  Natalie Barnes            =  -4.64      132  |   -2.52 2974 |   -2.11 2946 |  -36.97 2946 |  Samford
2995  Kenya Ramsey              =  -4.69       98  |   -2.60 2984 |   -2.08 2938 |  -55.51 3012 |  Morgan St.
2996  Aunyai' Deere             =  -4.73      181  |   -2.19 2933 |   -2.54 2991 |  -28.90 2836 |  Chicago St.
2997  Sophia Edwin              =  -4.78      201  |   -2.20 2934 |   -2.59 2993 |  -41.67 2981 |  LSU New Orleans
2998  Violeta Rojas             =  -4.80      181  |   -2.68 2989 |   -2.12 2948 |  -36.12 2935 |  Niagara
2999  Maja Dilen                =  -4.81      115  |   -2.47 2970 |   -2.34 2973 |  -42.23 2985 |  Wright St.
3000  Grace Strickland          =  -4.92      203  |   -3.47 3012 |   -1.46 2774 |  -41.60 2979 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Noelle Hubert             =  -4.93      188  |   -2.64 2987 |   -2.29 2967 |  -35.90 2934 |  Northern Ky.
3002  Jada Morgan               =  -4.95      116  |   -2.75 2995 |   -2.19 2955 |  -46.16 2998 |  Alcorn
3003  Micah Cooper              =  -4.95      152  |   -0.67 2162 |   -4.28 3015 |  -47.20 3002 |  Southeastern La.
3004  Alana Powell              =  -5.03      161  |   -2.30 2945 |   -2.74 3003 |  -38.02 2956 |  Mount St. Mary's
3005  Jayla Cornelius           =  -5.04      181  |   -2.49 2973 |   -2.55 2992 |  -46.90 2999 |  Texas Southern
3006  Mia Carter                =  -5.05      162  |   -2.89 3002 |   -2.16 2951 |  -31.75 2898 |  Chicago St.
3007  Shrouq Amer               =  -5.11      226  |   -2.71 2991 |   -2.41 2979 |  -36.64 2942 |  N.C. Central
3008  Rhian Comery              =  -5.13      189  |   -1.50 2766 |   -3.63 3014 |  -44.45 2993 |  LSU New Orleans
3009  Sydnei Marshall           =  -5.19      243  |   -2.48 2971 |   -2.71 3002 |  -30.96 2887 |  Mississippi Val.
3010  Eboni Clay                =  -5.37      218  |   -3.65 3015 |   -1.72 2854 |  -38.29 2958 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Joyce Mulumba             =  -5.40      132  |   -2.73 2993 |   -2.67 2999 |  -44.57 2994 |  Mississippi Val.
3012  Victoria Morris           =  -5.54      271  |   -3.26 3009 |   -2.27 2964 |  -34.93 2925 |  N.C. Central
3013  Chardae Rumph             =  -5.95      120  |   -3.10 3005 |   -2.85 3006 |  -54.91 3011 |  Morgan St.
3014  Jisca Bila                =  -6.19      189  |   -3.33 3010 |   -2.85 3007 |  -40.47 2970 |  Niagara
3015  Lana Beslic               =  -6.54      147  |   -3.53 3014 |   -3.01 3010 |  -45.79 2997 |  Wagner
```
