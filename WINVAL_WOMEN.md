# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-11-26. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 26 Thursday, 1106 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 58+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.6 points
per 40 minutes; pace = 72.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.10      228  |   +5.14    2 |   +3.96    3 |  +67.72    4 |  LSU
   2  Laila Reynolds            =  +7.92      169  |   +3.49   36 |   +4.43    1 |  +68.27    2 |  LSU
   3  Dallas Loughridge         =  +7.53      213  |   +5.18    1 |   +2.35   56 |  +46.21   28 |  Michigan
   4  Jada Williams             =  +7.36      228  |   +3.94   17 |   +3.42    8 |  +62.71    6 |  LSU
   5  Aubrey Galvan             =  +7.25      246  |   +4.82    3 |   +2.43   46 |  +39.70   77 |  Vanderbilt
   6  Grace Knox                =  +7.14      172  |   +4.04   12 |   +3.10   13 |  +71.58    1 |  LSU
   7  ZaKiyah Johnson           =  +7.00      191  |   +4.14    8 |   +2.85   23 |  +67.77    3 |  LSU
   8  JuJu Watkins              =  +6.69      189  |   +3.64   26 |   +3.05   15 |  +36.79  107 |  Southern California
   9  Jadyn Wooten              =  +6.68      222  |   +3.54   34 |   +3.14   12 |  +49.71   21 |  TCU
  10  Breya Cunningham          =  +6.64      175  |   +4.71    4 |   +1.93  127 |  +45.76   32 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Zamareya Jones            =  +6.61      228  |   +3.60   29 |   +3.01   16 |  +39.71   76 |  Louisville
  12  Tara Daye                 =  +6.50      229  |   +4.19    7 |   +2.31   61 |  +37.05  101 |  Rutgers
  13  Amiah Hargrove            =  +6.49      156  |   +3.02   63 |   +3.47    6 |  +50.09   18 |  Nebraska
  14  Sahara Williams           =  +6.48      247  |   +3.40   40 |   +3.07   14 |  +40.02   73 |  Oklahoma
  15  Ajsa Sivka                =  +6.27      151  |   +2.92   74 |   +3.35    9 |  +49.37   23 |  Kentucky
  16  Sienna Betts              =  +6.23      183  |   +2.24  158 |   +3.99    2 |  +37.25   99 |  UCLA
  17  Berry Wallace             =  +6.22      114  |   +4.04   11 |   +2.17   79 |  +58.53    8 |  Illinois
  18  Yuting Deng               =  +6.21      178  |   +4.68    5 |   +1.52  249 |  +43.82   44 |  Oklahoma St.
  19  Tessa Johnson             =  +6.20      210  |   +3.33   41 |   +2.87   21 |  +24.34  314 |  South Carolina
  20  Liv McGill                =  +6.18      233  |   +3.92   18 |   +2.26   68 |  +37.49   95 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Olivia Olson              =  +6.09      210  |   +3.90   20 |   +2.20   76 |  +42.46   51 |  Michigan
  22  Addi Mack                 =  +6.06      189  |   +3.63   27 |   +2.43   47 |  +35.95  117 |  Maryland
  23  Hannah Hidalgo            =  +6.02      264  |   +4.03   13 |   +1.99  116 |  +34.58  127 |  Notre Dame
  24  Clara Bielefeld           =  +5.99      163  |   +3.03   62 |   +2.97   17 |  +52.71   12 |  TCU
  25  Monique Bobongie          =  +5.99      186  |   +3.11   57 |   +2.88   19 |  +35.52  121 |  Michigan St.
  26  Bryanna Preston           =  +5.79      164  |   +4.01   14 |   +1.77  164 |  +44.21   42 |  Texas
  27  Agot Makeer               =  +5.78      200  |   +4.08   10 |   +1.70  189 |  +24.01  325 |  South Carolina
  28  Riley Nelson              =  +5.76      137  |   +2.23  160 |   +3.53    4 |  +44.73   40 |  Duke
  29  Sayvia Sellers            =  +5.74      161  |   +4.22    6 |   +1.53  248 |  +44.17   43 |  Washington
  30  Te'Yala Delfosse          =  +5.69      203  |   +4.09    9 |   +1.60  222 |  +42.32   52 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Brooklyn Stewart          =  +5.69      168  |   +3.42   39 |   +2.26   67 |  +46.97   26 |  Oklahoma
  32  Saniyah Hall              =  +5.64      169  |   +3.26   43 |   +2.38   52 |  +36.87  105 |  Southern California
  33  Britt Prince              =  +5.61      198  |   +3.62   28 |   +1.99  117 |  +41.36   58 |  Nebraska
  34  Avery Howell              =  +5.55      164  |   +3.95   16 |   +1.60  225 |  +43.14   47 |  Washington
  35  Kennedy Smith             =  +5.49      186  |   +3.57   32 |   +1.92  128 |  +32.67  156 |  Southern California
  36  Kendall Dudley            =  +5.47      176  |   +3.26   44 |   +2.21   73 |  +45.09   39 |  Michigan
  37  Mikayla Blakes            =  +5.45      257  |   +3.00   65 |   +2.45   42 |  +34.14  135 |  Vanderbilt
  38  Tianna Thompson           =  +5.43      198  |   +3.09   59 |   +2.34   58 |  +41.63   56 |  Baylor
  39  Toby Fournier             =  +5.40      116  |   +2.53  113 |   +2.87   20 |  +47.92   24 |  Duke
  40  Jerzy Robinson            =  +5.38      152  |   +3.24   47 |   +2.13   84 |  +28.18  230 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Bella Hines               =  +5.29      148  |   +2.92   73 |   +2.37   53 |  +52.55   13 |  TCU
  42  KK Arnold                 =  +5.27      175  |   +3.48   37 |   +1.79  158 |  +21.66  390 |  UConn
  43  Donovyn Hunter            =  +5.26      214  |   +2.83   81 |   +2.42   48 |  +30.88  185 |  UCLA
  44  Kate Koval                =  +5.24      175  |   +3.18   50 |   +2.06  101 |  +41.42   57 |  Baylor
  45  Shawnee Nordstrom         =  +5.18      166  |   +2.32  148 |   +2.86   22 |  +28.90  219 |  LMU (CA)
  46  Tajianna Roberts          =  +5.18      215  |   +3.14   55 |   +2.04  106 |  +36.27  113 |  Louisville
  47  Trinity Turner            =  +5.17      215  |   +3.58   31 |   +1.60  224 |  +37.32   98 |  Baylor
  48  LeeLee Bell               =  +5.16      214  |   +2.01  212 |   +3.16   11 |  +38.56   87 |  Oklahoma
  49  Addy Nyemchek             =  +5.13      173  |   +3.77   23 |   +1.36  316 |  +37.64   93 |  Indiana
  50  Syla Swords               =  +5.07      214  |   +2.86   77 |   +2.21   74 |  +39.17   82 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Favour Nwaedozi           =  +5.05      159  |   +2.46  126 |   +2.59   33 |  +39.18   81 |  Mississippi St.
  52  Jenica Lewis              =  +5.04      209  |   +3.99   15 |   +1.04  502 |  +34.44  129 |  Notre Dame
  53  Joyce Edwards             =  +5.02      173  |   +2.93   72 |   +2.10   92 |  +24.77  303 |  South Carolina
  54  Madison Booker            =  +5.01      183  |   +3.10   58 |   +1.90  134 |  +38.51   88 |  Texas
  55  Mykelle Richards          =  +5.01      172  |   +1.57  348 |   +3.44    7 |  +39.81   75 |  Alabama
  56  Achol Akot                =  +5.00      168  |   +2.54  111 |   +2.46   41 |  +23.34  347 |  North Carolina
  57  Madison St. Rose          =  +4.99      241  |   +3.72   24 |   +1.27  358 |  +33.48  148 |  Notre Dame
  58  KK Bransford              =  +4.96      190  |   +2.73   87 |   +2.23   71 |  +30.97  183 |  UCLA
  59  Sarah Strong              =  +4.93      213  |   +2.68   93 |   +2.25   69 |  +16.31  540 |  UConn
  60  Imari Berry               =  +4.92      187  |   +3.25   46 |   +1.66  201 |  +38.96   85 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jordyn Jackson            =  +4.90      139  |   +3.08   60 |   +1.82  153 |  +37.34   97 |  Maryland
  62  Lanie Grant               =  +4.89      155  |   +3.14   53 |   +1.75  168 |  +51.74   14 |  TCU
  63  Aaliyah Crump             =  +4.89      149  |   +2.38  139 |   +2.51   39 |  +39.13   84 |  Duke
  64  Jazzy Davidson            =  +4.85      183  |   +3.92   19 |   +0.92  579 |  +33.67  145 |  Southern California
  65  Kaylene Smikle            =  +4.83      181  |   +2.97   67 |   +1.86  145 |  +32.99  152 |  Tennessee
  66  Taryn Barbot              =  +4.79      217  |   +3.15   52 |   +1.64  210 |  +41.99   55 |  Pittsburgh
  67  Delaney Thomas            =  +4.77      126  |   +2.40  135 |   +2.37   54 |  +43.03   48 |  Duke
  68  Nevaeh Jackson            =  +4.74      251  |   +2.09  195 |   +2.66   29 |  +33.95  139 |  Butler
  69  Gabby Minus               =  +4.72      140  |   +2.45  127 |   +2.27   65 |  +39.87   74 |  Tennessee
  70  Jessie-May Hall           =  +4.69      170  |   +3.54   33 |   +1.15  419 |  +45.98   30 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Macie Arzner              =  +4.65      119  |   +2.49  117 |   +2.15   83 |  +49.85   19 |  Pittsburgh
  72  Alayna West               =  +4.64      245  |   +2.95   70 |   +1.69  191 |  +33.05  151 |  Alabama
  73  Aaliyah Chavez            =  +4.64      165  |   +2.63  102 |   +2.01  110 |  +36.81  106 |  Oklahoma
  74  Jacy Abii                 =  +4.62      215  |   +2.64   97 |   +1.97  122 |  +34.09  137 |  Notre Dame
  75  Taylor Barbot             =  +4.60      192  |   +3.16   51 |   +1.44  278 |  +43.47   45 |  Pittsburgh
  76  Clara Silva               =  +4.59      164  |   +2.06  201 |   +2.53   38 |  +49.48   22 |  TCU
  77  Tianna Chambers           =  +4.54      239  |   +2.60  105 |   +1.94  125 |  +32.29  161 |  Alabama
  78  Emely Rodriguez           =  +4.53      172  |   +1.58  343 |   +2.95   18 |  +25.87  276 |  Syracuse
  79  McKenna Woliczko          =  +4.51      205  |   +3.53   35 |   +0.98  544 |  +25.91  273 |  Iowa
  80  Clara Strack              =  +4.50      134  |   +2.46  125 |   +2.04  105 |  +45.86   31 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Naomi White               =  +4.48      152  |   +2.99   66 |   +1.49  263 |  +34.23  134 |  Tennessee
  82  Jayda Clark               =  +4.48      192  |   +2.74   86 |   +1.74  174 |  +35.92  118 |  Texas
  83  Grace Grocholski          =  +4.46      210  |   +3.02   64 |   +1.44  280 |  +25.53  287 |  Minnesota
  84  Desiree Wooten            =  +4.41      227  |   +2.54  112 |   +1.88  140 |  +24.78  302 |  NC State
  85  MiLaysia Fulwiley         =  +4.39      129  |   +2.33  146 |   +2.06  103 |  +64.21    5 |  LSU
  86  Jaloni Cambridge          =  +4.39      220  |   +2.90   75 |   +1.48  264 |  +23.35  346 |  Ohio St.
  87  Kennedy Blair             =  +4.37      204  |   +2.86   79 |   +1.51  256 |  +28.63  225 |  Michigan St.
  88  Madison Francis           =  +4.36      174  |   +2.09  192 |   +2.27   66 |  +34.25  133 |  Mississippi St.
  89  Taliyah Henderson         =  +4.36      178  |   +1.74  287 |   +2.62   32 |  +32.04  166 |  Clemson
  90  Allison Weidner           =  +4.36      130  |   +2.72   89 |   +1.64  208 |  +45.65   33 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Adriana Díaz              =  +4.35      134  |   +3.77   22 |   +0.58  899 |  +33.18  150 |  Ohio St.
  92  Giselle Janowski          =  +4.35      155  |   +1.96  225 |   +2.39   49 |  +27.84  237 |  Wisconsin
  93  Solè Williams             =  +4.34      172  |   +2.85   80 |   +1.50  260 |  +32.58  158 |  Florida St.
  94  Theryn Hallock            =  +4.31      199  |   +2.48  121 |   +1.84  150 |  +29.00  218 |  Michigan St.
  95  Gisella Maul              =  +4.31      191  |   +2.29  153 |   +2.02  109 |  +27.59  241 |  California
  96  Amari Whiting             =  +4.27      203  |   +1.90  238 |   +2.37   55 |  +25.22  293 |  Iowa
  97  Maya Makalusky            =  +4.26      166  |   +2.11  188 |   +2.15   82 |  +36.47  111 |  Indiana
  98  Daniela Abies             =  +4.26      139  |   +2.63  103 |   +1.63  211 |  +26.80  260 |  St. John's (NY)
  99  Taliah Scott              =  +4.25      203  |   +3.12   56 |   +1.13  430 |  +36.12  116 |  Baylor
 100  Oluchi Okananwa           =  +4.25      145  |   +3.59   30 |   +0.67  808 |  +34.37  131 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Alana Obianozie           =  +4.25      170  |   +2.02  207 |   +2.24   70 |  +26.05  269 |  Louisiana Tech
 102  Gretchen Dolan            =  +4.22       91  |   +2.93   71 |   +1.29  352 |  +53.85   11 |  Illinois
 103  Maddie Webber             =  +4.21       79  |   +2.50  116 |   +1.72  181 |  +56.55    9 |  Illinois
 104  Ashlynn Shade             =  +4.21      181  |   +2.74   85 |   +1.46  269 |  +16.16  544 |  UConn
 105  Zya Vann                  =  +4.21      121  |   +2.59  107 |   +1.62  218 |  +42.73   49 |  Texas
 106  Marta Llompart            =  +4.20      206  |   +3.18   49 |   +1.02  525 |  +31.71  174 |  Houston
 107  Chazadi Wright            =  +4.20      261  |   +2.72   90 |   +1.48  265 |  +21.26  404 |  Iowa
 108  Asia Boone                =  +4.17      139  |   +1.96  224 |   +2.21   75 |  +43.34   46 |  Kentucky
 109  Camille Williams          =  +4.15      107  |   +3.23   48 |   +0.92  581 |  +51.19   17 |  TCU
 110  Alancia Ramsey            =  +4.13      149  |   +2.50  115 |   +1.62  216 |  +46.05   29 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nunu Agara                =  +4.13      148  |   +2.07  196 |   +2.05  104 |  +34.51  128 |  Maryland
 112  Brynn McGaughy            =  +4.12      137  |   +2.64   98 |   +1.47  267 |  +42.17   53 |  Washington
 113  Kate Harpring             =  +4.10      225  |   +2.23  161 |   +1.87  142 |  +14.46  605 |  North Carolina
 114  Lara Somfai               =  +4.09      174  |   +1.98  217 |   +2.11   90 |  +45.17   36 |  TCU
 115  Jada Eads                 =  +4.08      165  |   +2.10  190 |   +1.98  119 |  +32.06  164 |  Tennessee
 116  Diana Collins             =  +4.08      130  |   +1.64  320 |   +2.44   45 |  +44.59   41 |  Kentucky
 117  Jovana Popovic            =  +4.07      219  |   +2.13  180 |   +1.95  124 |  +13.19  650 |  UConn
 118  Aaliyah Guyton            =  +4.07       90  |   +2.44  128 |   +1.63  215 |  +51.25   16 |  Illinois
 119  Ryann Bennett             =  +4.06      116  |   +3.65   25 |   +0.41 1051 |  +38.39   89 |  Southern California
 120  Gal Raviv                 =  +4.06      266  |   +2.51  114 |   +1.55  242 |  +24.13  320 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Meredith Venner           =  +4.05      113  |   +2.49  120 |   +1.56  240 |  +54.66   10 |  Pittsburgh
 122  Carys Baker               =  +4.05      184  |   +2.31  150 |   +1.74  176 |  +36.40  112 |  Louisville
 123  Zakiya Stephenson         =  +4.05      233  |   +1.40  409 |   +2.65   30 |  +14.13  619 |  James Madison
 124  Samyha Suffren            =  +4.02      174  |   +2.72   88 |   +1.29  351 |  +29.60  208 |  Virginia Tech
 125  Jessica Peterson          =  +4.00      197  |   +1.42  398 |   +2.58   34 |  +22.32  371 |  Auburn
 126  Naomi Jones               =  +3.99      194  |   +2.09  193 |   +1.90  136 |  +30.88  186 |  Alabama
 127  Blanca Quinonez           =  +3.95      176  |   +1.42  396 |   +2.53   37 |  +15.13  581 |  UConn
 128  Taylor Stremlow           =  +3.94      166  |   +2.62  104 |   +1.32  339 |  +26.72  261 |  Iowa
 129  Uche Izoje                =  +3.93      219  |   +2.29  152 |   +1.63  212 |  +20.48  426 |  Syracuse
 130  Jessica Dimaro            =  +3.92      175  |   +1.70  298 |   +2.23   72 |  +28.59  226 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Mia Woolfolk              =  +3.91      192  |   +2.40  134 |   +1.51  258 |  +33.67  144 |  Vanderbilt
 132  Kymora Johnson            =  +3.88      251  |   +2.86   78 |   +1.02  528 |  +17.39  504 |  Virginia
 133  Reese Beaty               =  +3.86      181  |   +1.31  456 |   +2.55   35 |  +32.31  160 |  Mississippi St.
 134  Chyra Evans               =  +3.85      209  |   +2.41  131 |   +1.44  282 |  +20.90  415 |  Utah
 135  Jada Richard              =  +3.85      180  |   +1.17  536 |   +2.68   27 |  +26.16  267 |  Ole Miss
 136  Ambrosia Cole             =  +3.84      261  |   +1.13  556 |   +2.71   26 |  +17.02  515 |  Texas Tech
 137  Chloe Kitts               =  +3.83      138  |   +2.11  186 |   +1.72  180 |  +19.97  443 |  South Carolina
 138  Amori Jarrett             =  +3.82      145  |   +2.16  177 |   +1.67  198 |  +22.39  369 |  Rhode Island
 139  Mia Pauldo                =  +3.81      276  |   +2.95   68 |   +0.85  629 |  +26.57  264 |  Rutgers
 140  Danyella Mporokoso        =  +3.80      204  |   +3.46   38 |   +0.34 1122 |  +23.30  350 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Natalie Potts             =  +3.78      142  |   +2.10  191 |   +1.69  193 |  +40.72   64 |  Nebraska
 142  Lola Lampley              =  +3.75      141  |   +1.89  244 |   +1.86  146 |  +49.82   20 |  LSU
 143  Fadima Tall               =  +3.74      255  |   +2.63  101 |   +1.11  443 |  +11.74  705 |  Princeton
 144  Nene Ndiaye               =  +3.73      216  |   +2.16  175 |   +1.57  234 |  +31.99  167 |  Oklahoma St.
 145  Autumn Fleary             =  +3.73      138  |   +2.13  181 |   +1.60  221 |  +33.65  146 |  Duke
 146  Malia Samuels             =  +3.72      182  |   +1.66  309 |   +2.06   99 |  +32.67  157 |  Indiana
 147  Ashlyn Koupal             =  +3.72      147  |   +2.95   69 |   +0.77  712 |  +37.82   92 |  Nebraska
 148  Chloe Briggs              =  +3.72      165  |   +2.20  169 |   +1.52  250 |  +23.23  353 |  California Baptist
 149  Avary Cain                =  +3.71      222  |   +3.25   45 |   +0.46 1014 |  +21.13  411 |  Oregon
 150  Shannon Dowell            =  +3.70      181  |   +1.89  241 |   +1.80  155 |  +25.84  278 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Cearah Parchment          =  +3.67       91  |   +2.37  141 |   +1.31  348 |  +51.40   15 |  Illinois
 152  Julia Scott               =  +3.66       97  |   +2.63   99 |   +1.03  513 |  +40.58   68 |  Clemson
 153  Aubrey Shaw               =  +3.66      125  |   +1.03  609 |   +2.63   31 |  +22.57  365 |  Harvard
 154  Elif Istanbulluoglu       =  +3.65      127  |   +1.30  458 |   +2.35   57 |  +39.56   80 |  Louisville
 155  Mackenzie Nelson          =  +3.65      212  |   +0.14 1340 |   +3.50    5 |  +26.71  262 |  Clemson
 156  Amarachi Kimpson          =  +3.64      252  |   +1.51  363 |   +2.12   87 |  +24.13  321 |  Miami (FL)
 157  Kennadi Williams          =  +3.63      145  |   +1.60  335 |   +2.04  107 |  +39.17   83 |  Nebraska
 158  Mia Moore                 =  +3.61      225  |   +1.84  261 |   +1.77  166 |  +25.67  282 |  Clemson
 159  Khady Leye                =  +3.60      157  |   +2.39  137 |   +1.21  395 |  +26.83  259 |  NC State
 160  Olivia Jones              =  +3.59      252  |   +2.43  129 |   +1.16  411 |  +13.19  649 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Kathy-Emma Otto           =  +3.58      142  |   +1.70  297 |   +1.88  141 |  +30.06  197 |  Michigan St.
 162  Reese Ross                =  +3.56      200  |   +1.58  341 |   +1.98  118 |  +34.81  126 |  Baylor
 163  Kennedy Sanders           =  +3.56      145  |   +1.87  250 |   +1.69  190 |  +22.05  380 |  Colorado
 164  Jade Tillman              =  +3.56      114  |   +1.79  274 |   +1.78  163 |  +33.99  138 |  Ole Miss
 165  Taylor Feldman            =  +3.56      157  |   +2.04  203 |   +1.52  251 |  +25.75  280 |  High Point
 166  Hannah Chicken            =  +3.56      199  |   +2.00  214 |   +1.56  238 |  +22.33  370 |  Illinois St.
 167  Sara Okeke                =  +3.56      136  |   +2.88   76 |   +0.68  796 |  +33.69  143 |  Southern California
 168  Savannah Swords           =  +3.55      132  |   +2.24  157 |   +1.31  347 |  +40.13   72 |  Kentucky
 169  Laila Hull                =  +3.55      109  |   +1.60  333 |   +1.95  123 |  +25.38  290 |  North Carolina
 170  Destiny Jackson           =  +3.54       65  |   +2.69   91 |   +0.85  630 |  +61.45    7 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Vernell Atamah            =  +3.54      159  |   +2.03  204 |   +1.51  257 |  +37.00  103 |  Vanderbilt
 172  Courtney Ogden            =  +3.53      130  |   +1.74  283 |   +1.78  162 |  +40.75   63 |  Michigan
 173  Ava Heiden                =  +3.52      208  |   +1.61  329 |   +1.91  131 |  +22.15  373 |  Iowa
 174  Libby Fandel              =  +3.50      230  |   +2.29  154 |   +1.21  391 |  +11.83  700 |  Kansas
 175  Nya Smith                 =  +3.50      233  |   +2.04  202 |   +1.45  276 |  +20.54  423 |  Georgia
 176  Sophia Vital              =  +3.48      234  |   +2.12  185 |   +1.36  319 |  +15.32  575 |  Rhode Island
 177  Tamar Singer              =  +3.46      246  |   +0.78  758 |   +2.67   28 |  +31.30  180 |  Butler
 178  Devin Coppinger           =  +3.43      155  |   +3.28   42 |   +0.15 1332 |  +35.82  119 |  Washington
 179  Leah Macy                 =  +3.42      237  |   +1.83  263 |   +1.59  227 |  +29.37  212 |  Notre Dame
 180  Addison Baxter            =  +3.41      183  |   +0.97  636 |   +2.44   44 |  +23.37  345 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Me'Arah O'Neal            =  +3.41      134  |   +1.61  327 |   +1.80  156 |  +41.25   60 |  Kentucky
 182  Erin Woodson              =  +3.41      147  |   +2.76   84 |   +0.65  818 |  +19.39  455 |  Abilene Christian
 183  Ahnay Adams               =  +3.40      238  |   +2.06  199 |   +1.34  330 |  +23.32  349 |  Miami (FL)
 184  Tori Oehrlein             =  +3.40      132  |   +3.14   54 |   +0.26 1208 |  +29.05  217 |  Minnesota
 185  Leila Wells               =  +3.40      198  |   +1.49  370 |   +1.91  133 |  +25.88  275 |  Virginia Tech
 186  Jordan Speiser            =  +3.39      219  |   +2.01  208 |   +1.38  312 |  +32.05  165 |  Oklahoma
 187  Ayanna-Sarai Darrington   =  +3.38      113  |   +2.22  164 |   +1.15  420 |  +33.92  140 |  Arizona St.
 188  Brihanna Crittendon       =  +3.37      109  |   +0.63  870 |   +2.74   25 |  +37.41   96 |  Texas
 189  Timea Gardiner            =  +3.36      167  |   +1.87  252 |   +1.49  262 |  +28.76  222 |  UCLA
 190  Logan Nissley             =  +3.36       92  |   +1.94  228 |   +1.41  292 |  +41.28   59 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Lyla Coogen               =  +3.35       63  |   +1.64  318 |   +1.71  184 |  +40.29   71 |  Virginia
 192  Lauren Olsen              =  +3.34      155  |   +2.33  147 |   +1.02  530 |  +22.70  361 |  California Baptist
 193  Sara Sambolic             =  +3.33       70  |   +2.01  211 |   +1.32  340 |  +45.31   35 |  Michigan St.
 194  Natalie Kussow            =  +3.32      193  |   +2.67   95 |   +0.66  813 |  +23.88  327 |  Minnesota
 195  Aniah Alexis              =  +3.31      217  |   +1.21  501 |   +2.10   91 |  +21.14  410 |  Rice
 196  Kenzie Hare               =  +3.30      206  |   +2.31  149 |   +0.99  543 |  +29.68  204 |  Indiana
 197  Rashunda Jones            =  +3.30      193  |   +1.72  293 |   +1.58  232 |  +24.20  318 |  Arizona St.
 198  Jana Sallman              =  +3.30      135  |   +1.19  520 |   +2.11   89 |  +18.62  473 |  Grand Canyon
 199  Maysen Hill               =  +3.29      168  |   +2.07  197 |   +1.22  386 |  +40.96   61 |  Pittsburgh
 200  Kennedy Fauntleroy        =  +3.29      156  |   +2.35  143 |   +0.94  563 |  +27.57  242 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Khamil Pierre             =  +3.27      203  |   +2.22  166 |   +1.06  487 |  +23.11  354 |  NC State
 202  Ky'She Lunan              =  +3.26      195  |   +1.26  479 |   +2.00  112 |  +24.51  309 |  NC State
 203  Alexia Weaver             =  +3.26      218  |   +1.92  234 |   +1.34  327 |  +18.16  493 |  Louisiana Tech
 204  Doneelah Washington       =  +3.26      133  |   +1.13  558 |   +2.13   86 |  +30.40  193 |  Ole Miss
 205  Ace Austin                =  +3.25      322  |   +1.87  253 |   +1.39  308 |  +24.62  306 |  Alabama
 206  Laci Steele               =  +3.25      181  |   +0.71  822 |   +2.55   36 |  +22.89  358 |  Wisconsin
 207  Anete Adler               =  +3.25      100  |   +2.19  170 |   +1.06  489 |  +28.42  228 |  Colorado
 208  Kayla Nelms               =  +3.25      113  |   +3.07   61 |   +0.18 1295 |  +42.15   54 |  Baylor
 209  Karlee White              =  +3.24      259  |   +2.42  130 |   +0.82  662 |  +11.40  722 |  Harvard
 210  Gracie Merkle             =  +3.23      112  |   +1.54  360 |   +1.70  186 |  +31.54  176 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Sofia Ceppellotti         =  +3.23      195  |   +1.82  267 |   +1.41  296 |  +25.18  294 |  Texas St.
 212  Tatum Greene              =  +3.22      197  |   +1.15  545 |   +2.07   95 |  +26.90  255 |  Florida St.
 213  Audi Crooks               =  +3.21      186  |   +1.89  245 |   +1.33  337 |  +32.98  153 |  Oklahoma St.
 214  Rachel Thatcher           =  +3.20      227  |   +2.14  179 |   +1.06  482 |  +15.15  579 |  Penn
 215  Laia Conesa               =  +3.18      211  |   +2.68   92 |   +0.50  982 |  +18.56  474 |  Utah
 216  Kiyomi McMiller           =  +3.18      281  |   +2.23  162 |   +0.95  555 |  +12.72  663 |  Florida
 217  McKinna Brackens          =  +3.17      197  |   +1.88  247 |   +1.30  350 |  +23.59  340 |  Arizona St.
 218  Grace McCallop            =  +3.15      177  |   +1.13  564 |   +2.03  108 |  +24.96  299 |  Arkansas
 219  Ashlyn Watkins            =  +3.13      145  |   +1.80  270 |   +1.33  333 |  +21.01  414 |  South Carolina
 220  Mary Moses Amaniyo        =  +3.13      160  |   +1.33  449 |   +1.80  157 |  +22.27  372 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Hailey Adams              =  +3.12      229  |   +0.33 1164 |   +2.79   24 |  +19.53  451 |  Rice
 222  Mackenly Randolph         =  +3.12      111  |   +2.80   82 |   +0.32 1143 |  +36.56  109 |  Louisville
 223  Kylee Kitts               =  +3.12      194  |   +0.74  793 |   +2.38   51 |  +21.49  395 |  Ohio St.
 224  Keziah Lofton             =  +3.10       99  |   +1.10  575 |   +2.00  115 |  +46.85   27 |  Oklahoma
 225  Zahirah Walton            =  +3.10      211  |   +1.78  275 |   +1.32  342 |  +11.07  738 |  West Virginia
 226  Filipa Barros             =  +3.09      251  |   +2.01  209 |   +1.08  469 |  +16.32  539 |  Utah
 227  Bri McDaniel              =  +3.08      125  |   +1.48  374 |   +1.60  223 |  +26.34  266 |  Maryland
 228  Meredith Mayes            =  +3.08      112  |   +2.02  206 |   +1.06  484 |  +22.41  368 |  Abilene Christian
 229  Shaila Nde                =  +3.08      214  |   +1.39  411 |   +1.68  195 |  +17.27  507 |  Kansas St.
 230  Phoenix Stotijn           =  +3.07      197  |   +1.45  389 |   +1.62  217 |  +19.32  456 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Mailien Rolf              =  +3.06      202  |   +1.78  276 |   +1.28  356 |  +18.65  472 |  SMU
 232  Delaney Gibb              =  +3.05      235  |   +2.19  171 |   +0.86  623 |  +23.66  332 |  BYU
 233  Trista Fayta              =  +3.05      232  |   +2.22  165 |   +0.83  655 |  +19.79  448 |  Illinois St.
 234  Aiyana Mitchell           =  +3.05      139  |   +1.55  355 |   +1.49  261 |  +34.12  136 |  Vanderbilt
 235  Anovia Sheals             =  +3.04      254  |   +2.11  187 |   +0.93  576 |   +8.86  846 |  George Mason
 236  Kate Sears                =  +3.04      144  |   +1.48  375 |   +1.56  241 |  +29.28  214 |  Virginia Tech
 237  Kailey Woolston           =  +3.03      198  |   +1.79  272 |   +1.24  374 |  +24.45  311 |  BYU
 238  Saniya Jackson            =  +3.03      206  |   +0.86  706 |   +2.17   80 |  +31.45  178 |  Butler
 239  Madison Greene            =  +3.02      162  |   +1.91  237 |   +1.12  438 |  +30.95  184 |  Vanderbilt
 240  Mara Braun                =  +3.01      207  |   +2.54  110 |   +0.46 1012 |  +21.69  388 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Anna Minaeva              =  +3.00      144  |   +1.95  226 |   +1.05  496 |  +47.81   25 |  LSU
 242  Bella Flemings            =  +3.00      117  |   +1.97  220 |   +1.03  518 |  +34.35  132 |  Duke
 243  Fatou Diakite             =  +2.99      178  |   +2.30  151 |   +0.70  781 |  +15.35  572 |  South Fla.
 244  Sa'Myah Smith             =  +2.98      194  |   +1.99  216 |   +0.99  540 |  +31.78  171 |  Oklahoma
 245  Melissa Guillet           =  +2.98      126  |   +1.87  251 |   +1.11  448 |  +33.59  147 |  Mississippi St.
 246  Jess-Mine Zodia           =  +2.97      145  |   +1.23  493 |   +1.74  175 |  +27.12  253 |  Miami (FL)
 247  Rusne Augustinaite        =  +2.96      165  |   +1.34  440 |   +1.62  220 |  +27.55  243 |  Clemson
 248  Ny'Ceara Pryor            =  +2.95      175  |   +1.86  256 |   +1.09  457 |  +18.16  492 |  St. John's (NY)
 249  Bree Robinson             =  +2.94      273  |   +0.87  694 |   +2.07   96 |   +9.55  815 |  James Madison
 250  Trinity Jones             =  +2.94      127  |   +1.82  268 |   +1.12  436 |  +29.63  207 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Isimenme Ozzy-Momodu      =  +2.94      141  |   +1.97  223 |   +0.97  550 |  +34.97  125 |  Oklahoma
 252  Jade Weathersby           =  +2.92      203  |   +1.91  235 |   +1.01  533 |  +13.43  636 |  Florida
 253  Divine Tumba              =  +2.91      128  |   +1.48  382 |   +1.44  283 |  +16.75  526 |  West Virginia
 254  Leah Nordin               =  +2.90       68  |   +0.75  789 |   +2.15   81 |  +39.57   79 |  Wisconsin
 255  Rainey Welson             =  +2.90      135  |   +1.38  419 |   +1.52  252 |  +31.04  182 |  Maryland
 256  Dakota Howard             =  +2.90      159  |   +1.13  565 |   +1.77  165 |  +23.49  343 |  Georgia
 257  Elodie Lutbert            =  +2.89      159  |   +2.20  168 |   +0.70  784 |  +32.18  162 |  Houston
 258  Shania James              =  +2.89      217  |   +1.49  368 |   +1.40  302 |  +17.59  500 |  SMU
 259  Lourdes Da Silva Costa    =  +2.89      194  |   +1.14  550 |   +1.75  171 |  +11.39  724 |  George Mason
 260  Kennedie Shuler           =  +2.89      230  |   +2.12  184 |   +0.76  715 |   +7.50  912 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kennedy Klick             =  +2.88      107  |   +1.66  310 |   +1.22  384 |  +29.40  210 |  Minnesota
 262  Kendall Puryear           =  +2.87      208  |   +1.42  399 |   +1.46  272 |  +13.45  635 |  South Fla.
 263  Milou van Vliet           =  +2.87       78  |   +2.13  183 |   +0.75  728 |  +27.19  252 |  Fairfield
 264  Brinley Cannon            =  +2.87      198  |   +1.47  383 |   +1.40  301 |  +23.83  329 |  BYU
 265  Lucia Yenes               =  +2.87      124  |   +1.94  230 |   +0.93  577 |  +19.22  459 |  San Francisco
 266  Laura Vilcinskas          =  +2.86      101  |   +2.13  182 |   +0.74  738 |  +45.61   34 |  TCU
 267  Stailee Heard             =  +2.86      214  |   +2.35  142 |   +0.51  961 |  +29.09  216 |  Oklahoma St.
 268  Gia Cooke                 =  +2.86      234  |   +2.16  174 |   +0.70  786 |   +9.74  805 |  West Virginia
 269  Brooklynn Haywood         =  +2.86      175  |   +2.65   96 |   +0.21 1266 |  +19.13  460 |  Oregon
 270  Olivia Vukosa             =  +2.86      126  |   +0.67  841 |   +2.19   78 |  +16.50  530 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Tootie Lockett            =  +2.85      145  |   +1.01  616 |   +1.83  152 |  +28.05  233 |  Mississippi St.
 272  Addison Bjorn             =  +2.84      113  |   +2.40  133 |   +0.44 1032 |  +36.52  110 |  Texas
 273  Katie Collins             =  +2.84      208  |   +2.18  172 |   +0.66  812 |  +14.82  592 |  Penn
 274  Maddi Stewart             =  +2.83      108  |   +0.95  653 |   +1.89  137 |  +40.69   65 |  Nebraska
 275  Tilda Trygger             =  +2.82      123  |   +2.10  189 |   +0.72  753 |  +36.95  104 |  Washington
 276  Aaliyah Roberson          =  +2.82      219  |   +2.49  119 |   +0.33 1131 |  +27.83  238 |  Alabama
 277  Mya Babbitt               =  +2.81      162  |   +1.86  257 |   +0.96  554 |  +24.92  300 |  Iowa St.
 278  Grace Ezebilo             =  +2.81      238  |   +1.65  312 |   +1.15  418 |  +15.38  571 |  SMU
 279  Edina Strausz             =  +2.79      138  |   +1.34  443 |   +1.46  275 |  +29.70  203 |  Tulane
 280  Diawna Carter-Hartley     =  +2.79      151  |   +2.17  173 |   +0.62  857 |  +14.83  591 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Emily McDonald            =  +2.79      105  |   +2.59  106 |   +0.20 1274 |  +37.62   94 |  Kentucky
 282  Nikki Kerstein            =  +2.78      143  |   +1.13  562 |   +1.66  204 |  +24.67  305 |  Wisconsin
 283  Saniya Burks              =  +2.78      187  |   +2.06  198 |   +0.72  754 |  +23.92  326 |  Texas St.
 284  Alex-Anne Bessette        =  +2.78      122  |   +2.56  109 |   +0.22 1260 |  +28.10  232 |  Iowa St.
 285  Nuria Jurjo               =  +2.78      158  |   +1.32  453 |   +1.46  274 |  +24.14  319 |  Miami (OH)
 286  Gianna Corbitt            =  +2.78      175  |   +1.64  319 |   +1.14  429 |  +25.43  289 |  Miami (FL)
 287  Madalena Amaro            =  +2.77      190  |   +1.30  459 |   +1.47  268 |  +15.34  573 |  Monmouth
 288  Kambree Taylor            =  +2.77      143  |   +1.72  292 |   +1.05  494 |  +26.90  256 |  BYU
 289  Bralyah Miller            =  +2.76       58  |   +1.49  372 |   +1.27  360 |  +33.28  149 |  North Texas
 290  Carleigh Wenzel           =  +2.75      195  |   +1.19  516 |   +1.56  237 |  +23.74  330 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Zachara Perkins           =  +2.75      224  |   +2.25  156 |   +0.50  969 |  +24.99  296 |  Rutgers
 292  Alisa Williams            =  +2.75      112  |   +1.66  307 |   +1.08  464 |  +33.91  141 |  Indiana
 293  Breona Hurd               =  +2.74      194  |   +1.47  384 |   +1.27  361 |  +16.86  519 |  Virginia
 294  Maya Hernandez            =  +2.74      152  |   +1.32  451 |   +1.41  291 |  +21.03  413 |  LMU (CA)
 295  Kaelyn Hamilton           =  +2.74      156  |   +1.73  289 |   +1.00  537 |  +30.83  187 |  Houston
 296  Lilly Williams            =  +2.73       76  |   +1.37  421 |   +1.36  321 |  +40.49   69 |  Michigan St.
 297  Pania Davis               =  +2.73       79  |   +1.98  219 |   +0.75  726 |  +38.77   86 |  Southern California
 298  Savannah Henderson        =  +2.73      165  |   +1.85  258 |   +0.87  621 |  +27.87  236 |  Florida St.
 299  GiGi Gamble               =  +2.72      216  |   +1.84  260 |   +0.88  613 |  +12.67  665 |  Monmouth
 300  Rhema Collins             =  +2.72      140  |   +1.68  303 |   +1.04  504 |  +17.04  512 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mecailin Marshall         =  +2.71      128  |   +1.40  408 |   +1.31  343 |  +20.61  422 |  Colorado
 302  Talaysia Cooper           =  +2.70      167  |   +0.23 1259 |   +2.47   40 |  +21.83  386 |  Ole Miss
 303  Qadence Samuels           =  +2.69      201  |   +1.33  446 |   +1.36  318 |  +20.17  436 |  NC State
 304  Koko Akridge              =  +2.68      166  |   +0.89  679 |   +1.79  160 |  +18.38  483 |  Sacramento St.
 305  Mataya Gayle              =  +2.68      202  |   +2.33  145 |   +0.35 1109 |  +14.48  603 |  Penn
 306  Carmen Richardson         =  +2.68      119  |   -0.61 2112 |   +3.28   10 |  +19.44  453 |  ETSU
 307  Candy Edokpaigbe          =  +2.66      196  |   +1.21  502 |   +1.46  273 |  +13.94  624 |  San Francisco
 308  Emma Risch                =  +2.66      117  |   +1.58  339 |   +1.08  471 |  +30.72  189 |  Florida St.
 309  Meghan Andersen           =  +2.66      213  |   +1.51  365 |   +1.15  424 |   +9.02  841 |  Fairfield
 310  Saniyah Craig             =  +2.65      197  |   +1.93  232 |   +0.72  750 |  +13.24  645 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Emily Fisher              =  +2.65      110  |   +1.08  588 |   +1.57  236 |  +37.05  102 |  Nebraska
 312  Addy Brown                =  +2.65      162  |   +1.43  394 |   +1.22  389 |  +24.05  323 |  UCLA
 313  Aga Makurat               =  +2.65      196  |   +1.02  611 |   +1.63  214 |  +24.71  304 |  Florida St.
 314  Natalya Hodge             =  +2.65      155  |   +1.49  369 |   +1.16  415 |  +23.64  334 |  Missouri
 315  Ashley Sofilkanich        =  +2.64      110  |   +1.48  381 |   +1.17  407 |  +40.42   70 |  Michigan
 316  Ruby Perkins              =  +2.64      203  |   +0.57  929 |   +2.07   97 |  +21.46  397 |  California
 317  Gina Garcia               =  +2.64      216  |   +1.39  417 |   +1.25  365 |  +16.81  524 |  Kansas St.
 318  Daniela López             =  +2.64      176  |   +1.07  591 |   +1.56  239 |  +14.50  602 |  ETSU
 319  Zennia Thomas             =  +2.62      164  |   +1.87  249 |   +0.75  720 |  +27.35  249 |  Rutgers
 320  Macie Phifer              =  +2.62      130  |   +0.65  857 |   +1.98  121 |  +27.91  234 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Averie Lower              =  +2.61      118  |   +1.54  357 |   +1.07  477 |  +28.88  221 |  Arizona St.
 322  LA Sneed                  =  +2.60      159  |   +2.09  194 |   +0.51  956 |  +28.42  227 |  Oklahoma St.
 323  Skye Belker               =  +2.60      288  |   +1.26  478 |   +1.34  329 |   +7.83  898 |  Princeton
 324  Meeyah Green              =  +2.60      104  |   +1.58  342 |   +1.02  523 |  +32.10  163 |  Clemson
 325  Ehis Etute                =  +2.58      226  |   +2.79   83 |   -0.21 1756 |  +17.79  496 |  Oregon
 326  Adeang Ring               =  +2.58      131  |   +1.36  430 |   +1.22  388 |  +19.80  447 |  Virginia
 327  Aurora Sørbye             =  +2.58      204  |   +1.89  242 |   +0.69  788 |  +18.39  478 |  Wake Forest
 328  Lulu Twidale              =  +2.58      194  |   +1.24  488 |   +1.33  335 |  +21.50  394 |  California
 329  Heidi Williams            =  +2.57      176  |   +1.14  552 |   +1.43  288 |  +14.36  610 |  UMBC
 330  Cassie Gallagher          =  +2.56      179  |   +1.93  233 |   +0.64  837 |   +4.55 1092 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nyla Brooks               =  +2.56      199  |   +1.94  229 |   +0.62  861 |  +11.70  709 |  North Carolina
 332  Nevaeh Thomas             =  +2.56      222  |   +1.48  379 |   +1.08  467 |  +18.72  469 |  Illinois St.
 333  Leah Harmon               =  +2.56      134  |   +1.97  222 |   +0.59  888 |  +25.31  292 |  Minnesota
 334  Kennedy Cambridge         =  +2.54      213  |   +0.25 1239 |   +2.29   63 |  +17.00  516 |  Ohio St.
 335  Taya Ellis                =  +2.54      151  |   +1.13  560 |   +1.41  293 |  +30.79  188 |  Butler
 336  Lena Girardi              =  +2.54      233  |   +1.83  264 |   +0.71  768 |  +16.34  538 |  Utah
 337  Fatmata Janneh            =  +2.54      140  |   +1.89  243 |   +0.65  825 |  +25.65  284 |  Tennessee
 338  Lili Krasovec             =  +2.53      171  |   +0.69  833 |   +1.84  149 |  +31.65  175 |  Butler
 339  Ashley Knox               =  +2.52       78  |   +1.97  221 |   +0.55  917 |  +30.15  195 |  Auburn
 340  Ava Watson                =  +2.52      219  |   +1.15  546 |   +1.37  313 |  +18.07  494 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Esmeralda Enriquez        =  +2.51      188  |   +1.60  332 |   +0.91  595 |  +27.47  246 |  Houston
 342  Julianna LaMendola        =  +2.51      175  |   +1.34  444 |   +1.18  406 |  +21.51  393 |  Miami (OH)
 343  Meadow Roland             =  +2.51      181  |   +1.87  255 |   +0.64  831 |   +8.77  849 |  UNLV
 344  Jill Jekot                =  +2.51      117  |   +1.75  280 |   +0.75  722 |  +12.94  656 |  Saint Joseph's
 345  Brooke Moore              =  +2.50      131  |   +1.09  585 |   +1.41  294 |  +22.64  363 |  St. John's (NY)
 346  Jailyn Banks              =  +2.50      154  |   +0.30 1196 |   +2.20   77 |  +20.30  431 |  Georgia
 347  Morgan Stewart            =  +2.50      178  |   +1.85  259 |   +0.64  827 |  +24.62  307 |  Florida St.
 348  Claire O'Connor           =  +2.49      107  |   +1.47  385 |   +1.02  524 |  +22.00  382 |  Colorado
 349  Kylie Torrence            =  +2.49      197  |   +0.40 1092 |   +2.09   93 |  +27.39  248 |  Alabama
 350  Jordan Lee                =  +2.48      190  |   +1.09  583 |   +1.39  305 |  +13.86  627 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Amber Tretter             =  +2.48      147  |   +0.54  957 |   +1.94  126 |  +24.47  310 |  Miami (OH)
 352  Camryn Tade               =  +2.47      165  |   +0.94  656 |   +1.53  247 |  +14.02  620 |  Army West Point
 353  Taylor Barnes             =  +2.47      203  |   +1.08  590 |   +1.40  303 |  +21.60  392 |  California
 354  Mariam Traore             =  +2.46       75  |   +1.93  231 |   +0.53  945 |  +35.22  122 |  BYU
 355  Mary-Anna Asare           =  +2.45      252  |   +1.67  304 |   +0.78  698 |  +14.16  618 |  Virginia
 356  Anaya Hardy               =  +2.45      203  |   +1.11  573 |   +1.34  331 |  +27.47  245 |  Notre Dame
 357  Evalyse Cole              =  +2.45      202  |   +0.59  909 |   +1.85  147 |   +5.45 1041 |  Toledo
 358  Blessing Adebanjo         =  +2.44      138  |   +0.44 1045 |   +2.00  114 |  +23.64  335 |  Georgia
 359  Janessa Kelley            =  +2.43       82  |   +0.85  714 |   +1.59  228 |   +9.37  818 |  Alabama A&M
 360  LaNae' Corbett            =  +2.43      150  |   +0.10 1389 |   +2.33   59 |  +12.52  675 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jordan Marshall           =  +2.43      186  |   +0.78  759 |   +1.65  205 |  +18.39  479 |  Louisiana Tech
 362  Ja'Mia Harris             =  +2.43      198  |   -0.01 1494 |   +2.44   43 |  +16.70  527 |  Auburn
 363  Olivia Hutcherson         =  +2.42      225  |   +1.18  531 |   +1.25  369 |   +7.88  894 |  Princeton
 364  Spela Brecelj             =  +2.42      124  |   +1.95  227 |   +0.47 1002 |  +22.52  366 |  California Baptist
 365  Olivia Tucker             =  +2.41       92  |   +1.39  414 |   +1.03  520 |  +27.83  239 |  St. John's (NY)
 366  Amayah Garcia             =  +2.40      128  |   +1.83  265 |   +0.58  902 |  +30.08  196 |  Washington
 367  Emilee Skinner            =  +2.40      118  |   +1.18  530 |   +1.22  383 |  +29.91  200 |  Duke
 368  Sammie Wagner             =  +2.39      191  |   +1.62  325 |   +0.77  705 |  +13.22  647 |  San Diego
 369  Jasmine Brown-Hagger      =  +2.39       82  |   +1.66  308 |   +0.73  744 |  +42.66   50 |  Illinois
 370  Kejia Ran                 =  +2.39      125  |   +0.96  647 |   +1.43  284 |  +16.95  517 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Josephine Fontana         =  +2.39      181  |   +1.74  288 |   +0.65  817 |  +14.62  598 |  Richmond
 372  Milan Brown               =  +2.39      223  |   +0.10 1388 |   +2.28   64 |  +17.07  511 |  Georgia
 373  Laniah Wills              =  +2.38      134  |   +2.57  108 |   -0.18 1721 |  +30.51  191 |  Butler
 374  Ayanna Franks             =  +2.38      172  |   +1.19  519 |   +1.20  398 |   +9.79  797 |  Massachusetts
 375  Judit Valero              =  +2.38      217  |   +0.38 1116 |   +2.00  113 |  +29.38  211 |  Butler
 376  Fiona Hastick             =  +2.37      143  |   +0.66  845 |   +1.71  183 |  +15.43  568 |  Army West Point
 377  Halle Vice                =  +2.37       97  |   +1.18  525 |   +1.19  401 |  +26.09  268 |  Marquette
 378  Katie Fiso                =  +2.36      263  |   +3.77   21 |   -1.41 2751 |  +15.70  556 |  Oregon
 379  Shay Bollin               =  +2.36      148  |   +1.22  496 |   +1.14  428 |  +20.52  424 |  Wisconsin
 380  Mary Carter               =  +2.36      204  |   +1.13  559 |   +1.23  382 |  +17.56  501 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Ines Goryanova            =  +2.36      120  |   +1.68  302 |   +0.68  794 |  +38.20   90 |  Baylor
 382  Mafalda Monteiro          =  +2.35      107  |   +0.48 1002 |   +1.87  144 |  +23.45  344 |  Bowling Green
 383  Mariah Clayton            =  +2.35      163  |   +1.64  317 |   +0.71  773 |  +15.74  554 |  Southern Miss.
 384  Taryn Sides               =  +2.33      233  |   +0.24 1247 |   +2.09   94 |  +15.30  576 |  Kansas St.
 385  Kanija Daniel             =  +2.33      134  |   +1.08  589 |   +1.25  371 |  +29.20  215 |  Tulane
 386  Amy Terrian               =  +2.32      151  |   +0.62  881 |   +1.70  188 |  +23.62  339 |  Michigan St.
 387  Kate Clarke               =  +2.31      248  |   +1.20  509 |   +1.11  440 |  +16.47  531 |  DePaul
 388  Torin Rogers              =  +2.31      109  |   +0.59  907 |   +1.71  182 |  +12.12  684 |  App State
 389  Tabitha Betson            =  +2.30      138  |   +1.25  485 |   +1.06  488 |  +28.88  220 |  Michigan St.
 390  Jadyn Donovan             =  +2.30       73  |   +1.18  526 |   +1.12  439 |  +36.20  114 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Sydney Benally            =  +2.29      199  |   +1.13  561 |   +1.16  413 |  +22.11  378 |  BYU
 392  Taylor Wilson             =  +2.29      137  |   +0.28 1227 |   +2.01  111 |  +14.94  587 |  Army West Point
 393  Nevaeh Foster             =  +2.29      224  |   +1.65  313 |   +0.63  842 |  +10.49  769 |  UIC
 394  Tzoana Tampakou           =  +2.28      130  |   +0.50  992 |   +1.78  161 |  +19.30  457 |  Kansas St.
 395  Ruby Whitehorn            =  +2.28      173  |   +1.34  442 |   +0.94  564 |  +21.92  385 |  Arizona St.
 396  Evelina Otto              =  +2.27      129  |   +1.76  279 |   +0.51  962 |  +18.99  463 |  Utah
 397  Tori Schlagel             =  +2.27      141  |   +0.43 1059 |   +1.84  151 |  +16.81  523 |  South Dakota
 398  Maddyn Greenway           =  +2.27       98  |   +1.54  359 |   +0.73  745 |  +40.77   62 |  Kentucky
 399  Jocelyn Faison            =  +2.26      128  |   +0.48 1008 |   +1.79  159 |  +21.76  387 |  Iowa
 400  Lani Smallwood            =  +2.26       87  |   +0.93  660 |   +1.33  336 |  +31.83  170 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Lay Fantroy               =  +2.26      159  |   +1.37  422 |   +0.89  609 |  +23.24  352 |  Texas St.
 402  Olivia Hamlin             =  +2.26      205  |   +2.46  123 |   -0.20 1745 |  +22.67  362 |  BYU
 403  Journey Houston           =  +2.26      152  |   +0.89  681 |   +1.37  314 |  +20.00  442 |  Iowa
 404  Talexa Weeter             =  +2.25      110  |   +0.41 1080 |   +1.84  148 |  +31.74  173 |  Oklahoma St.
 405  Rylie Theuerkauf          =  +2.24      160  |   +1.69  301 |   +0.56  915 |  +24.04  324 |  Tennessee
 406  Natalia Chavez            =  +2.24       74  |   +1.74  285 |   +0.50  970 |  +23.87  328 |  Abilene Christian
 407  Kyiah Prestridge          =  +2.24      180  |   +1.57  349 |   +0.67  802 |  +18.72  467 |  Arkansas
 408  Daniah Trammell           =  +2.23      148  |   +1.08  587 |   +1.15  421 |  +20.73  419 |  Arkansas
 409  Brooklyn Meyer            =  +2.23      156  |   +2.25  155 |   -0.02 1552 |   +9.21  828 |  South Dakota St.
 410  Louann Battiston          =  +2.22      242  |   +0.16 1323 |   +2.07   98 |  +16.92  518 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Sienna Harvey             =  +2.22      211  |   +1.16  541 |   +1.05  492 |  +20.09  440 |  Iowa St.
 412  Kennedy Austin            =  +2.21      155  |   +1.20  505 |   +1.00  539 |  +15.05  583 |  UMBC
 413  Aniya Trent               =  +2.21      172  |   +1.00  625 |   +1.21  394 |  +23.51  342 |  Virginia Tech
 414  Emma Broliron             =  +2.20       90  |   +0.62  876 |   +1.58  231 |  +28.65  224 |  Michigan St.
 415  Sitaya Fagan              =  +2.20       85  |   +1.61  330 |   +0.60  882 |  +36.63  108 |  Southern California
 416  Kinley Lewis              =  +2.20      113  |   +0.29 1208 |   +1.91  132 |  +14.41  609 |  James Madison
 417  Peyton Gerdes             =  +2.18      214  |   +0.44 1044 |   +1.74  173 |  +14.45  607 |  High Point
 418  Tjasa Turnsek             =  +2.18      185  |   +1.29  463 |   +0.89  608 |  +21.25  405 |  Iowa St.
 419  Fliss Henderson           =  +2.18      168  |   +1.71  296 |   +0.47  999 |   +0.03 1394 |  Columbia
 420  Juliann Woodard           =  +2.17      256  |   +0.51  978 |   +1.66  202 |  +13.05  653 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Albina Syla               =  +2.17      122  |   +0.79  757 |   +1.39  306 |  +25.72  281 |  California
 422  Kendall Bennett           =  +2.17      257  |   +1.36  428 |   +0.81  668 |   +3.55 1161 |  Binghamton
 423  Karina Bystry             =  +2.17      155  |   +1.36  432 |   +0.81  667 |  +28.21  229 |  Butler
 424  Riley Makalusky           =  +2.17       85  |   +1.56  352 |   +0.61  869 |  +31.28  181 |  Tennessee
 425  Natasa Tausova            =  +2.17       92  |   +1.36  427 |   +0.80  681 |  +20.80  418 |  San Francisco
 426  Emily McElmurry           =  +2.16      119  |   +1.29  465 |   +0.87  619 |   +8.75  852 |  Eastern Wash.
 427  Moriah Murray             =  +2.16      228  |   +1.32  455 |   +0.84  644 |  +11.59  714 |  Florida
 428  Zoe Borter                =  +2.16      160  |   +0.59  912 |   +1.57  235 |  +10.24  780 |  UC Santa Barbara
 429  Reniya Kelly              =  +2.15      184  |   +1.83  262 |   +0.32 1135 |  +10.00  788 |  North Carolina
 430  Aryss Macktoon            =  +2.15      110  |   +0.61  899 |   +1.54  245 |  +29.99  199 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Dora Toman                =  +2.15      128  |   +1.00  624 |   +1.15  417 |  +21.46  398 |  Tulsa
 432  Leah Philpotts            =  +2.15      116  |   -0.15 1622 |   +2.30   62 |  +19.81  445 |  Stony Brook
 433  Brooke Coffey             =  +2.14       90  |   +0.26 1237 |   +1.88  139 |  +40.62   67 |  Alabama
 434  GiGi Battle               =  +2.14       97  |   +1.52  361 |   +0.62  856 |  +31.75  172 |  Indiana
 435  Olivia Jones              =  +2.13      216  |   +1.91  236 |   +0.22 1261 |  +26.51  265 |  Vanderbilt
 436  McKinley Willardson       =  +2.13       89  |   +0.39 1102 |   +1.74  172 |  +23.63  336 |  California Baptist
 437  Emilee Fox                =  +2.13      150  |   +2.46  124 |   -0.33 1906 |  +10.35  775 |  South Dakota St.
 438  Stefanie Ingram           =  +2.12      223  |   +1.60  331 |   +0.51  960 |  +10.60  763 |  South Fla.
 439  Amiya Joyner              =  +2.11      137  |   +1.87  254 |   +0.24 1225 |  +31.35  179 |  Louisville
 440  Skylar Jones              =  +2.11      105  |   +1.46  386 |   +0.64  832 |  +32.80  155 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Kinley Asp                =  +2.10      185  |   +0.99  631 |   +1.11  441 |  +12.54  671 |  Marquette
 442  Callin Hake               =  +2.10      166  |   +0.58  917 |   +1.52  253 |  +26.84  258 |  Oklahoma St.
 443  Brooke Zartman            =  +2.10      113  |   -0.28 1752 |   +2.38   50 |  +26.05  271 |  Miami (OH)
 444  Cali Smallwood            =  +2.10       90  |   +1.75  282 |   +0.35 1107 |  +32.85  154 |  Mississippi St.
 445  Zoe Best                  =  +2.10      152  |   +0.52  967 |   +1.58  233 |   +7.52  911 |  Charlotte
 446  Lizzy Spaight             =  +2.10       97  |   +0.83  734 |   +1.27  359 |  +30.03  198 |  Texas
 447  Caroline Dotsey           =  +2.09      159  |   +0.97  640 |   +1.13  434 |  +10.27  779 |  Massachusetts
 448  Amaya Stewart             =  +2.09      167  |   +1.90  240 |   +0.19 1285 |  +13.62  632 |  Rhode Island
 449  Bri Robinson              =  +2.08      112  |   +1.24  490 |   +0.84  643 |  +20.15  438 |  South Dakota
 450  Natalie Picton            =  +2.08      174  |   +0.45 1036 |   +1.63  213 |  +15.82  552 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Johanna Potter            =  +2.07      115  |   +0.33 1167 |   +1.75  170 |  +17.86  495 |  Stony Brook
 452  Sa'Mya Wyatt              =  +2.07      146  |   +1.33  448 |   +0.75  730 |  +18.38  481 |  St. John's (NY)
 453  Lola Donez                =  +2.07      112  |   +1.23  491 |   +0.84  649 |  +13.94  625 |  Fresno St.
 454  Tyreona Sibley            =  +2.07      135  |   +0.70  823 |   +1.36  315 |  +20.46  427 |  Georgia
 455  Alisha Peavy              =  +2.06      137  |   +0.62  878 |   +1.44  279 |  +21.17  409 |  Tulsa
 456  Zoey Ward                 =  +2.06      246  |   +2.41  132 |   -0.35 1938 |  +14.93  588 |  DePaul
 457  Kimora Fields             =  +2.05       78  |   +1.43  393 |   +0.62  864 |  +34.98  124 |  Clemson
 458  Ayanna Patterson          =  +2.05       59  |   +1.73  291 |   +0.32 1134 |  +45.11   37 |  Kentucky
 459  Sophie Glancey            =  +2.04      213  |   +2.49  118 |   -0.45 2040 |   +9.18  830 |  Santa Clara
 460  Johnea Donahue            =  +2.04      186  |   +1.63  321 |   +0.41 1062 |  +11.19  734 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Janeya Grant              =  +2.04      139  |   +0.99  626 |   +1.04  501 |  +17.66  499 |  St. John's (NY)
 462  Payton Hull               =  +2.03      149  |   +1.37  424 |   +0.66  809 |  +14.53  601 |  Abilene Christian
 463  Rhyan Mogel               =  +2.03      142  |   +0.85  715 |   +1.19  402 |  +11.33  727 |  Portland
 464  Arisa Ihara               =  +2.03      190  |   +2.16  176 |   -0.13 1667 |  +13.26  643 |  Richmond
 465  Zania Socka-Nguemen       =  +2.03      148  |   +0.94  657 |   +1.09  463 |  +28.13  231 |  Indiana
 466  Paris Gilmore             =  +2.01       66  |   +0.90  677 |   +1.11  445 |  +16.47  533 |  Marshall
 467  Kassie Ingram             =  +2.01      154  |   +0.86  701 |   +1.14  426 |   +5.56 1033 |  Marshall
 468  Emma Troxell              =  +2.00      105  |   +1.39  418 |   +0.62  863 |  +16.42  537 |  Abilene Christian
 469  Abbey Schreacke           =  +2.00       96  |   +1.37  425 |   +0.63  840 |  +25.37  291 |  Missouri
 470  Skylar Forbes             =  +2.00      219  |   +1.99  215 |   +0.00 1526 |   +8.59  859 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Eva Ruse                  =  +1.99      196  |   +1.74  286 |   +0.25 1217 |  +12.06  687 |  San Diego
 472  Alyssa Latham             =  +1.98      122  |   +1.15  549 |   +0.84  651 |  +22.15  374 |  Virginia Tech
 473  Lainie Douglas            =  +1.98      157  |   +1.20  511 |   +0.79  695 |  +12.69  664 |  Missouri St.
 474  Shayla Smith              =  +1.98      205  |   +1.10  581 |   +0.88  610 |  +10.88  748 |  Temple
 475  Jana El Alfy              =  +1.98       72  |   +0.62  883 |   +1.36  317 |  +21.34  402 |  UConn
 476  Jaylah Lampley            =  +1.98      228  |   +0.87  697 |   +1.11  446 |  +23.64  333 |  Rutgers
 477  Abigail Wright            =  +1.98      232  |   +0.95  651 |   +1.03  519 |   +9.55  814 |  Harvard
 478  Raegan McCowan            =  +1.97      213  |   +1.90  239 |   +0.06 1445 |  +24.61  308 |  Houston
 479  Kathy Kersaint            =  +1.97      170  |   +0.73  800 |   +1.24  375 |  +11.73  707 |  Monmouth
 480  Clare Valentine           =  +1.96      167  |   +0.56  938 |   +1.40  300 |   +7.42  918 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Aaliyah Moore             =  +1.96      110  |   +0.88  688 |   +1.08  470 |  +25.51  288 |  Tennessee
 482  Aubrey Beckham            =  +1.95      183  |   +0.28 1221 |   +1.66  200 |  +18.19  491 |  Georgia
 483  Jasmyn Cooper-Derba       =  +1.94      245  |   +1.98  218 |   -0.04 1566 |   +7.01  938 |  Northwestern
 484  Madison Morson            =  +1.94      121  |   +0.93  662 |   +1.01  535 |  +19.91  444 |  Arizona St.
 485  Naomy Zonzon-Huyghe       =  +1.93      134  |   +0.35 1147 |   +1.58  229 |  +10.49  768 |  UC Santa Barbara
 486  Aina Cargol               =  +1.93      198  |   +0.42 1077 |   +1.52  254 |  +12.36  679 |  San Francisco
 487  Taissa Queiroz            =  +1.93       96  |   +1.18  528 |   +0.75  729 |  +16.83  521 |  North Carolina
 488  Tanja Valancic            =  +1.93      162  |   +0.78  761 |   +1.15  423 |   +0.76 1352 |  Washington St.
 489  Ann Zachariah             =  +1.93      138  |   +1.31  457 |   +0.62  862 |  +19.80  446 |  VCU
 490  Kayl Petersen             =  +1.92      185  |   +1.57  350 |   +0.35 1108 |  +11.90  697 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Gabriella Kelley          =  +1.91       87  |   +0.89  684 |   +1.03  516 |  +20.36  430 |  Penn
 492  Delanie Hill              =  +1.91      218  |   +1.78  277 |   +0.14 1359 |  +11.72  708 |  Rhode Island
 493  Grace Mbugua              =  +1.91       83  |   +1.02  612 |   +0.89  606 |  +35.52  120 |  Louisville
 494  Leyre Urdiain             =  +1.90       86  |   +0.99  632 |   +0.92  588 |  +25.91  274 |  Georgia Tech
 495  Ariyana Cradle            =  +1.90      132  |   +1.19  514 |   +0.71  771 |  +27.88  235 |  Louisville
 496  Ari Long                  =  +1.90      236  |   +1.48  380 |   +0.42 1048 |  +15.59  560 |  Oregon
 497  Taliyah Logwood           =  +1.90      131  |   +1.63  322 |   +0.26 1196 |  +14.34  611 |  Temple
 498  Eve Alexander             =  +1.90      102  |   +0.71  818 |   +1.19  403 |  +10.24  782 |  FGCU
 499  Anisa Akinola             =  +1.89       66  |   +0.17 1317 |   +1.73  179 |  +12.03  689 |  Queens (NC)
 500  Nyadieng Yiech            =  +1.89      207  |   +1.02  614 |   +0.87  620 |   +7.72  904 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Aiyanna Perkins           =  +1.89      162  |   +0.58  920 |   +1.31  346 |   +9.49  816 |  Massachusetts
 502  Sofia Alonso              =  +1.88      157  |   +2.47  122 |   -0.59 2184 |  +17.10  510 |  California Baptist
 503  Grace Oliver              =  +1.88      129  |   +1.19  521 |   +0.69  787 |  +18.35  486 |  Boston College
 504  Kaliyah Sain              =  +1.87      164  |   +1.62  326 |   +0.26 1204 |   +9.03  840 |  Maine
 505  Jhai Johnson              =  +1.87      130  |   +0.97  641 |   +0.91  597 |  +27.48  244 |  Vanderbilt
 506  Blanca Thomas             =  +1.87      112  |   +1.17  534 |   +0.70  785 |  +17.04  513 |  North Carolina
 507  Journee Hampton           =  +1.87      136  |   +1.29  469 |   +0.58  892 |   +6.35  974 |  UT Arlington
 508  Jacy Weisbrod             =  +1.86       81  |   +0.43 1063 |   +1.43  285 |  +33.71  142 |  Butler
 509  Vienna Murray             =  +1.85       67  |   +1.19  515 |   +0.66  815 |  +45.10   38 |  Oklahoma
 510  Cortney Howell            =  +1.85       75  |   +0.62  880 |   +1.23  379 |  +15.48  566 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Orlagh Gormley            =  +1.85      208  |   +1.88  246 |   -0.03 1560 |   +4.20 1113 |  Providence
 512  Sylvie Jackson            =  +1.85       69  |   +0.74  792 |   +1.11  447 |  +22.94  356 |  Davidson
 513  EJ Bender                 =  +1.85       92  |   +1.41  404 |   +0.44 1035 |  +10.91  746 |  Villanova
 514  Erica Moon                =  +1.84      210  |   +0.96  642 |   +0.88  614 |  +12.86  660 |  Georgia Tech
 515  Claire Johnson            =  +1.84      187  |   +1.13  563 |   +0.71  766 |   +6.41  969 |  Murray St.
 516  Alicia Newell             =  +1.84      215  |   +0.76  776 |   +1.08  474 |   +5.39 1047 |  George Washington
 517  Jami Hill                 =  +1.84      112  |   +2.06  200 |   -0.23 1775 |  +37.09  100 |  Pittsburgh
 518  Macy Spencer              =  +1.83      181  |   +0.45 1040 |   +1.39  307 |  +15.80  553 |  VCU
 519  Cristina Parrella         =  +1.83      115  |   +0.11 1385 |   +1.73  177 |  +11.55  717 |  Princeton
 520  Yu Han Lin                =  +1.83      158  |   +0.99  628 |   +0.84  653 |  +11.99  693 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Tiara Thompson            =  +1.83       95  |   +0.13 1354 |   +1.70  187 |  +21.38  401 |  UNCW
 522  Tanyuel Welch             =  +1.82      163  |   +1.87  248 |   -0.05 1580 |  +18.39  480 |  Missouri
 523  Vivian Iwuchukwu          =  +1.82      211  |   +1.69  299 |   +0.13 1364 |   +9.75  803 |  Florida
 524  Kaleo Anderson            =  +1.82      112  |   +0.07 1418 |   +1.75  169 |  +24.37  312 |  Virginia Tech
 525  Alaina Williams           =  +1.82      129  |   +0.85  717 |   +0.97  549 |  +17.39  505 |  UMBC
 526  Lydia Chatira             =  +1.81      271  |   +1.56  353 |   +0.26 1210 |   +8.42  865 |  Harvard
 527  Martina Borrellas         =  +1.81      177  |   +1.50  367 |   +0.32 1141 |  +12.19  681 |  Rhode Island
 528  Ja'Kyah Smith             =  +1.81      143  |   +0.70  827 |   +1.11  444 |  +27.02  254 |  Tulane
 529  Emily Robinson            =  +1.81      263  |   +1.57  347 |   +0.24 1230 |  +15.30  577 |  Arkansas
 530  Ella Riggs                =  +1.81      120  |   +1.01  619 |   +0.80  685 |   -1.98 1527 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Erica Gribble             =  +1.81       76  |   +1.69  300 |   +0.12 1380 |  +26.90  257 |  Virginia
 532  Savi Mi                   =  +1.81      135  |   +1.58  338 |   +0.22 1256 |  +14.43  608 |  San Francisco
 533  Ally Sweeney              =  +1.80      244  |   +2.63  100 |   -0.83 2405 |  +10.82  750 |  Richmond
 534  Kayla Jones               =  +1.80      162  |   -0.18 1646 |   +1.98  120 |  +16.43  536 |  LMU (CA)
 535  Josie Agnew               =  +1.80      132  |   +0.18 1302 |   +1.62  219 |  +17.02  514 |  California Baptist
 536  Martina Boba              =  +1.80      145  |   +0.77  766 |   +1.02  522 |  +11.62  713 |  Bryant
 537  Kate Hollifield           =  +1.79      110  |   +1.04  600 |   +0.75  725 |  +16.06  546 |  Western Caro.
 538  Kate Novik                =  +1.79      164  |   +0.43 1054 |   +1.36  320 |  +11.41  721 |  South Fla.
 539  Anya McKenzie             =  +1.79      105  |   +1.12  570 |   +0.67  803 |  +18.37  484 |  New Hampshire
 540  La'Nya Foster             =  +1.79      187  |   +1.66  311 |   +0.13 1361 |  +15.41  570 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jordin Blackmon           =  +1.79      153  |   +0.32 1171 |   +1.46  270 |  +20.71  420 |  Rice
 542  Mallory Heyer             =  +1.79      219  |   +2.22  163 |   -0.44 2029 |  +15.67  557 |  Oregon
 543  Channah Gannon            =  +1.78      114  |   +0.09 1397 |   +1.69  194 |   +3.87 1136 |  Southern Ind.
 544  Rayna Williams            =  +1.78       99  |   +0.11 1379 |   +1.66  199 |   -3.71 1647 |  A&M-Corpus Christi
 545  Mikaia Litza              =  +1.77      268  |   +2.14  178 |   -0.37 1962 |  +13.99  621 |  DePaul
 546  Tyi Skinner               =  +1.77      157  |   +1.19  522 |   +0.58  895 |  +17.11  509 |  Syracuse
 547  Crystal Henderson         =  +1.77      200  |   +1.26  477 |   +0.50  974 |  +20.43  428 |  Texas St.
 548  Naya Ojukwu               =  +1.77       77  |   +1.04  598 |   +0.72  755 |  +25.86  277 |  California
 549  Emerald Parker            =  +1.76      149  |   +0.75  787 |   +1.01  534 |  +21.31  403 |  Texas A&M
 550  Samantha Voll             =  +1.76       70  |   +1.48  377 |   +0.28 1184 |  +22.87  360 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Vivien Nejašmić           =  +1.76      145  |   +0.05 1436 |   +1.70  185 |   +3.64 1153 |  La Salle
 552  Landon Forbes             =  +1.76      116  |   +1.14  551 |   +0.61  866 |  +15.01  584 |  Missouri St.
 553  Teigh Yeast               =  +1.75      228  |   +0.51  981 |   +1.24  372 |   +7.87  896 |  Robert Morris
 554  Whitley Rogers            =  +1.75      125  |   +1.79  273 |   -0.04 1571 |  +20.84  417 |  Arkansas
 555  Myanna Hatchette          =  +1.74      220  |   +0.42 1075 |   +1.33  338 |   +4.75 1076 |  Siena
 556  Isabella Wesley           =  +1.74      190  |   +0.88  687 |   +0.86  627 |   +5.72 1021 |  Brown
 557  Anala Nelson              =  +1.74      167  |   +0.65  853 |   +1.08  465 |  +13.15  652 |  ETSU
 558  Knisha Godfrey            =  +1.74      113  |   +0.82  737 |   +0.91  592 |  +24.84  301 |  Ole Miss
 559  Charnelle Hoof            =  +1.73      173  |   +0.10 1392 |   +1.64  209 |   -0.42 1420 |  Nicholls
 560  Louis Volker              =  +1.73      227  |   +1.49  371 |   +0.24 1227 |  +15.52  564 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Shakira Gresham           =  +1.73      109  |   +0.45 1033 |   +1.28  355 |   +3.66 1152 |  Longwood
 562  Jordan Hunter             =  +1.72      182  |   +0.91  676 |   +0.82  659 |  +11.58  715 |  Memphis
 563  Kassidy Thompson          =  +1.72      139  |   +0.53  963 |   +1.19  399 |  +12.88  659 |  New Hampshire
 564  Reyleigh Hess             =  +1.72      122  |   +1.29  462 |   +0.42 1045 |  +19.28  458 |  California Baptist
 565  Joy Egbuna                =  +1.71       83  |   +1.09  584 |   +0.62  851 |  +28.72  223 |  Florida St.
 566  Gigi Bower                =  +1.71       85  |   +0.83  724 |   +0.88  615 |  +13.41  638 |  Ohio
 567  Maya Braxton-Young        =  +1.71      169  |   +0.95  650 |   +0.76  718 |  +11.57  716 |  New Hampshire
 568  Jamisyn Stinson           =  +1.71      115  |   +0.78  762 |   +0.93  575 |   +4.13 1116 |  North Florida
 569  Deborah Davenport         =  +1.71       69  |   +0.61  890 |   +1.09  458 |  +30.42  192 |  Arizona St.
 570  Divine Dibula             =  +1.70      173  |   +1.25  484 |   +0.46 1019 |  +11.05  739 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Vanessa Harris            =  +1.70      237  |   +0.85  708 |   +0.85  636 |   +9.79  798 |  Florida
 572  Tierney Madigan           =  +1.70      201  |   +1.57  351 |   +0.13 1369 |   +3.16 1185 |  Milwaukee
 573  Eris Lester               =  +1.69       74  |   +1.15  548 |   +0.54  928 |  +24.30  316 |  Virginia
 574  Victoria Flores           =  +1.69       77  |   +0.30 1197 |   +1.39  304 |  +22.14  375 |  Rice
 575  Brianna McDermott         =  +1.69      158  |   +1.33  447 |   +0.36 1100 |   +1.94 1253 |  Holy Cross
 576  Brecken Snotherly         =  +1.69      249  |   +0.97  639 |   +0.71  761 |  +12.03  688 |  High Point
 577  Mya Moore                 =  +1.69      162  |   +0.96  648 |   +0.73  742 |   +7.78  902 |  Creighton
 578  Lauren Whittaker          =  +1.68      223  |   +1.12  572 |   +0.56  912 |   +5.98 1001 |  Gonzaga
 579  McKenzie Mathurin         =  +1.67      213  |   +1.79  271 |   -0.12 1659 |  +17.30  506 |  Missouri
 580  Olivia Downs              =  +1.67      126  |   +0.82  741 |   +0.85  633 |  +15.56  562 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Bryn Martin               =  +1.67      130  |   +1.29  470 |   +0.38 1085 |  +22.88  359 |  Ohio St.
 582  Shannon Blacher           =  +1.66      150  |   +0.53  961 |   +1.13  435 |   +0.25 1380 |  Southern Ind.
 583  Kya Hurt                  =  +1.66       66  |   +1.63  323 |   +0.03 1501 |  +21.45  399 |  UCF
 584  Grace Slaughter           =  +1.66      230  |   +1.37  423 |   +0.28 1176 |  +16.27  542 |  Missouri
 585  Shelby Bowman             =  +1.66      105  |   +1.20  508 |   +0.45 1021 |   +9.25  825 |  Western Ill.
 586  Alexa Kinas               =  +1.65      171  |   -0.02 1505 |   +1.68  197 |  +18.71  470 |  Tulsa
 587  Alyssa Sand               =  +1.65      102  |   +0.81  746 |   +0.84  647 |  +13.01  654 |  St. Thomas (MN)
 588  Danielle Osho             =  +1.65      187  |   +0.61  892 |   +1.04  506 |  +14.69  594 |  Auburn
 589  Celena Grant              =  +1.64      124  |   +1.41  403 |   +0.24 1234 |   +0.42 1369 |  Canisius
 590  Sharni Reisinger          =  +1.64      135  |   +0.29 1205 |   +1.35  323 |  +15.42  569 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Kyla Abraham              =  +1.64       62  |   +0.49 1001 |   +1.16  414 |  +40.64   66 |  Baylor
 592  Rachael Okokoh            =  +1.64      107  |   -0.08 1565 |   +1.73  178 |  +24.05  322 |  Ole Miss
 593  Shailyn Pinkney           =  +1.64       62  |   +0.61  895 |   +1.03  514 |  +18.33  487 |  Seton Hall
 594  Niamya Holloway           =  +1.64      128  |   +0.23 1256 |   +1.40  298 |   +8.26  875 |  Creighton
 595  Marissa Gingrich          =  +1.63      114  |   +0.09 1402 |   +1.55  244 |  +15.64  558 |  NJIT
 596  Ainaya Williams           =  +1.63      138  |   +0.82  744 |   +0.82  663 |  +12.98  655 |  Memphis
 597  Alexis Bordas             =  +1.63       59  |   +0.46 1021 |   +1.16  409 |  +23.62  338 |  West Virginia
 598  Vittoria Blasigh          =  +1.62      316  |   +1.29  468 |   +0.33 1126 |   +8.45  861 |  UCF
 599  Jaida Civil               =  +1.62      145  |   -0.06 1543 |   +1.68  196 |  +21.24  406 |  Ole Miss
 600  Caya Smith                =  +1.61      186  |   +1.73  290 |   -0.12 1655 |  +30.38  194 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Asha Sra                  =  +1.61      100  |   -0.20 1669 |   +1.81  154 |  +27.45  247 |  Tulane
 602  Kate Amelotte             =  +1.60       81  |   -0.46 1950 |   +2.06  102 |  +13.17  651 |  Creighton
 603  Shorna Preston            =  +1.59       70  |   -0.52 2009 |   +2.11   88 |  +12.11  685 |  FIU
 604  Keira Lindemans           =  +1.59       92  |   +1.41  400 |   +0.17 1310 |   +9.98  790 |  Oregon St.
 605  Marie Outlay              =  +1.59      137  |   +0.62  875 |   +0.96  552 |   +3.62 1155 |  Detroit Mercy
 606  MacKenzie Givens          =  +1.58      172  |   +1.46  387 |   +0.12 1376 |  +10.96  743 |  Marquette
 607  Jordana Codio             =  +1.58      155  |   +0.16 1322 |   +1.43  287 |  +15.73  555 |  Georgia
 608  Eva Levingston            =  +1.58       72  |   +0.79  754 |   +0.79  691 |  +12.02  690 |  Robert Morris
 609  Paloma Garcia Rosado      =  +1.58      114  |   +0.27 1230 |   +1.31  345 |   +2.45 1219 |  Hofstra
 610  Brittani Wells            =  +1.58      218  |   +1.49  373 |   +0.09 1408 |  +14.63  597 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kylie Ray                 =  +1.58      229  |   +1.30  461 |   +0.28 1182 |   +9.29  823 |  San Diego
 612  Holland Harris            =  +1.57       86  |   +0.37 1124 |   +1.21  396 |  +26.66  263 |  Clemson
 613  Dasha Biriuk              =  +1.57       79  |   +0.83  730 |   +0.74  734 |  +18.82  466 |  Grand Canyon
 614  Ja'Quoia Jones-Brown      =  +1.57      138  |   +0.46 1019 |   +1.10  453 |  +11.99  694 |  James Madison
 615  Brooke Bender             =  +1.56       67  |   +0.66  849 |   +0.90  598 |  +18.43  476 |  Villanova
 616  Vanessa McManus           =  +1.56      180  |   +1.25  482 |   +0.31 1146 |  +11.74  706 |  Monmouth
 617  Ivy Brown                 =  +1.56       96  |   +1.30  460 |   +0.26 1201 |  +12.52  674 |  Fresno St.
 618  Brianna Mead              =  +1.55       92  |   +0.41 1082 |   +1.14  427 |   +5.45 1042 |  North Florida
 619  Elena Alvarez Castellanos =  +1.55      181  |   +0.32 1179 |   +1.23  378 |   +8.43  864 |  Davidson
 620  Molly Rullo               =  +1.55      188  |   +0.83  729 |   +0.72  757 |   +4.44 1101 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Stella Szabo              =  +1.54      109  |   +1.39  416 |   +0.15 1334 |   -4.79 1730 |  Pacific
 622  Camdyn Nelson             =  +1.54      233  |   +1.65  315 |   -0.11 1635 |   +6.35  975 |  Northwestern
 623  Sophia Gregory            =  +1.54      107  |   -0.12 1594 |   +1.66  203 |   +3.61 1157 |  Liberty
 624  Kelsey Joens              =  +1.54      125  |   +0.46 1026 |   +1.08  466 |   +7.70  905 |  Villanova
 625  Jaliya Davis              =  +1.53      198  |   +1.33  445 |   +0.20 1275 |   +8.76  851 |  Kansas
 626  Izzie Harms               =  +1.53       74  |   +0.41 1086 |   +1.13  433 |  +18.88  464 |  Boise St.
 627  Aliyahna Morris           =  +1.53      191  |   +1.65  314 |   -0.12 1657 |   +0.62 1360 |  Arizona
 628  Zawadi Ogot               =  +1.52       89  |   +0.49  999 |   +1.03  510 |  +12.82  661 |  Fresno St.
 629  Ksenija Scepanovic        =  +1.52      164  |   +0.47 1012 |   +1.05  495 |   +8.42  866 |  Seton Hall
 630  Maggie Hutka              =  +1.51      164  |   +0.80  751 |   +0.71  767 |   +5.35 1052 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Ashna Tambe               =  +1.51       59  |   +1.04  601 |   +0.47 1001 |  +22.47  367 |  Penn
 632  Praise Egharevba          =  +1.51       94  |   +1.04  599 |   +0.47 1006 |  +10.23  783 |  UTSA
 633  Kaylah Thornton           =  +1.51      142  |   +0.42 1076 |   +1.10  456 |   +1.03 1326 |  Akron
 634  Nastja Claessens          =  +1.51      238  |   +0.06 1428 |   +1.45  277 |  +12.92  658 |  Kansas St.
 635  Júlia Garcia Roig         =  +1.51      184  |   +0.52  974 |   +0.99  541 |   +5.16 1058 |  Drexel
 636  Ashlinn James             =  +1.51      114  |   +1.45  391 |   +0.06 1454 |  +25.58  286 |  Indiana
 637  Ava Schmidt               =  +1.50      109  |   +0.86  704 |   +0.64  834 |  +16.53  529 |  Santa Clara
 638  Allison Kaminski          =  +1.50       71  |   +1.33  450 |   +0.18 1301 |   -6.24 1835 |  FDU
 639  Grace Ndubueze            =  +1.50       67  |   -0.01 1488 |   +1.50  259 |  +29.63  206 |  Mississippi St.
 640  Lucile Jerome             =  +1.50      228  |   +2.39  136 |   -0.90 2459 |   +5.95 1003 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Zara Russell              =  +1.49      124  |   +1.27  476 |   +0.22 1258 |  +20.17  437 |  California
 642  Leia Edwards              =  +1.49      155  |   +1.17  537 |   +0.32 1137 |   +2.43 1220 |  Lehigh
 643  Jayda Brown               =  +1.49      104  |   -0.20 1677 |   +1.69  192 |  +31.92  169 |  Tulane
 644  Neleigh Gessert           =  +1.48      129  |   +0.21 1273 |   +1.27  357 |   +6.72  954 |  Creighton
 645  Ines Garcia Monje         =  +1.48      130  |   +0.35 1146 |   +1.13  431 |   +9.78  800 |  Davidson
 646  Edie Clarke               =  +1.48      153  |   -0.59 2093 |   +2.06  100 |  +21.39  400 |  Clemson
 647  Erica Finney              =  +1.48      106  |   +1.00  622 |   +0.48  997 |  +15.84  551 |  LMU (CA)
 648  London Weaver             =  +1.47      134  |   -0.06 1539 |   +1.53  246 |  +10.76  755 |  Chattanooga
 649  Somto Okafor              =  +1.47       72  |   +0.77  771 |   +0.70  774 |  +29.66  205 |  UCLA
 650  Aneisha Scott             =  +1.47      221  |   +1.67  306 |   -0.20 1741 |  +10.51  767 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Edessa Noyan              =  +1.47       76  |   +1.55  356 |   -0.08 1617 |  +35.20  123 |  Nebraska
 652  Alana Reddy               =  +1.47       92  |   +0.11 1376 |   +1.35  322 |   +9.75  802 |  Lehigh
 653  Monet Dance               =  +1.46      137  |   +0.49  998 |   +0.97  547 |   +5.72 1020 |  William & Mary
 654  Ivana Krajina             =  +1.46      105  |   +0.28 1226 |   +1.18  404 |  +21.22  407 |  LMU (CA)
 655  Queen Ikhiuwu             =  +1.46      127  |   +0.02 1463 |   +1.44  281 |  +14.61  599 |  Rhode Island
 656  Jovi Lefotu               =  +1.46      153  |   +0.24 1253 |   +1.22  387 |   -0.33 1412 |  Hawaii
 657  Cassidy Geddes            =  +1.46      165  |   +0.08 1414 |   +1.38  309 |   +3.97 1127 |  William & Mary
 658  Addison Harris            =  +1.46      112  |   -0.43 1914 |   +1.88  138 |   -0.74 1447 |  Montana St.
 659  Madison O'Connor          =  +1.46       79  |   +0.38 1105 |   +1.07  475 |   +1.11 1319 |  Montana St.
 660  Anna Liepina              =  +1.45      107  |   +1.16  542 |   +0.29 1172 |  +22.95  355 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Lyriq Mastin              =  +1.45      104  |   +0.25 1242 |   +1.20  397 |   +2.88 1194 |  Tennessee Tech
 662  Karina Gordon             =  +1.44      107  |   +0.47 1014 |   +0.98  546 |   +7.44  917 |  FGCU
 663  Halli Poock               =  +1.44      246  |   +2.34  144 |   -0.90 2461 |   +4.20 1114 |  Murray St.
 664  Maggie Mendelson          =  +1.44      146  |   -0.87 2382 |   +2.31   60 |   +5.35 1051 |  Pepperdine
 665  Taylor Young              =  +1.43      227  |   +1.41  401 |   +0.02 1505 |   +3.92 1130 |  Oregon St.
 666  Elina Aarnisalo           =  +1.43      119  |   +1.57  346 |   -0.14 1676 |  +17.54  502 |  UCLA
 667  Rebecca Donnelly          =  +1.43      165  |   +1.39  412 |   +0.04 1482 |   +2.68 1205 |  UC Davis
 668  Mary Ashley Stevenson     =  +1.43      161  |   +0.98  634 |   +0.44 1031 |   -2.63 1573 |  Columbia
 669  Teagan Mallegni           =  +1.42      222  |   +0.66  851 |   +0.77  711 |  +13.96  622 |  Wisconsin
 670  Savannah Catalon          =  +1.42      213  |   +0.38 1113 |   +1.04  503 |   +3.62 1156 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Maya Foz                  =  +1.42      166  |   +0.72  812 |   +0.70  782 |   +8.29  871 |  Grand Canyon
 672  Aniya Hooker              =  +1.41      199  |   +1.71  294 |   -0.30 1879 |   +8.44  862 |  Santa Clara
 673  Sarah Rambus              =  +1.41      183  |   +0.91  670 |   +0.50  981 |  +15.55  563 |  Syracuse
 674  Dee Alexander             =  +1.41      132  |   +1.35  437 |   +0.06 1447 |   +8.04  887 |  Cincinnati
 675  Meri Kanerva              =  +1.41      268  |   +0.56  939 |   +0.85  634 |   +5.64 1028 |  Xavier
 676  Jalynn Bristow            =  +1.41      250  |   -0.46 1951 |   +1.87  143 |  +10.94  744 |  Texas Tech
 677  Ande'a Cherisier          =  +1.41       62  |   +1.02  613 |   +0.39 1080 |  +37.90   91 |  Pittsburgh
 678  Jianna Morris             =  +1.41      236  |   +1.41  402 |   -0.01 1534 |  +13.70  628 |  Arkansas
 679  Tayla Thomas              =  +1.40      134  |   +1.75  281 |   -0.35 1931 |  +19.42  454 |  Minnesota
 680  Serenity Lancaster        =  +1.40       61  |   +1.50  366 |   -0.10 1629 |  +20.85  416 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Sanaa Tripp               =  +1.40       70  |   +0.83  725 |   +0.57  907 |  +25.02  295 |  St. John's (NY)
 682  Laura Williams            =  +1.40       95  |   +1.10  579 |   +0.30 1161 |  +23.53  341 |  Southern California
 683  Caitie Gingras            =  +1.40       78  |   +1.67  305 |   -0.27 1840 |   +7.20  926 |  Eastern Wash.
 684  Hilke Feldrappe           =  +1.40      169  |   +0.25 1241 |   +1.15  422 |   -3.59 1637 |  Columbia
 685  Reychel Douglas           =  +1.40      105  |   +0.48 1007 |   +0.92  585 |  +19.45  452 |  Rice
 686  Riley Grohman             =  +1.39      112  |   +1.07  592 |   +0.32 1136 |  +11.76  704 |  Abilene Christian
 687  Gabby Grantham-Medley     =  +1.39      177  |   +1.26  481 |   +0.14 1356 |   +8.11  879 |  Duquesne
 688  Adaline Sheplee           =  +1.39      217  |   +1.03  605 |   +0.36 1099 |  +13.32  641 |  Wisconsin
 689  Nile Muguira Orbe         =  +1.39       88  |   +0.65  852 |   +0.74  735 |  +11.04  740 |  Western Mich.
 690  Thalia Shepard            =  +1.39      184  |   +0.01 1473 |   +1.38  310 |   +0.88 1342 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Emilija Dakic             =  +1.39       69  |   +0.49  994 |   +0.90  603 |  +24.96  297 |  Iowa St.
 692  Emilie Bessell            =  +1.39      177  |   +0.97  638 |   +0.42 1049 |   +9.81  795 |  Davidson
 693  Olivia Johnston           =  +1.39      117  |   +0.35 1140 |   +1.03  511 |   +7.46  914 |  Lehigh
 694  Ella Ryan                 =  +1.38       79  |   +0.41 1085 |   +0.97  548 |  +29.34  213 |  Arizona St.
 695  Amaia Jackson             =  +1.38       67  |   +1.12  568 |   +0.26 1211 |  +29.42  209 |  Clemson
 696  Ellie Muller              =  +1.38      127  |   +1.36  429 |   +0.02 1506 |  +20.20  435 |  Missouri
 697  Olivia Anderson           =  +1.38       86  |   +0.36 1136 |   +1.02  527 |  +12.09  686 |  UC Santa Barbara
 698  Ella Uriarte              =  +1.38       97  |   +0.73  797 |   +0.65  826 |   +7.81  901 |  Idaho
 699  TaTianna Stovall          =  +1.38      160  |   +1.10  578 |   +0.28 1185 |   +7.98  890 |  Chattanooga
 700  Antonicia Moultrie        =  +1.38      102  |   +0.25 1244 |   +1.13  432 |   +8.88  845 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ella Trinkaus             =  +1.37       94  |   +0.76  777 |   +0.61  865 |  +11.15  735 |  St. Bonaventure
 702  Kaylah Turner             =  +1.37      200  |   +2.39  138 |   -1.02 2539 |   +8.38  868 |  Temple
 703  Baylee Lowder             =  +1.37      118  |   +1.08  586 |   +0.28 1178 |   -1.38 1488 |  Coastal Carolina
 704  Gabby Casey               =  +1.37      138  |   +1.20  507 |   +0.17 1316 |   +6.02  998 |  Saint Joseph's
 705  Celeste Harper            =  +1.37      119  |   +0.15 1328 |   +1.22  390 |   +8.04  886 |  Manhattan
 706  Lucia France              =  +1.37      114  |   +0.86  705 |   +0.51  967 |  +10.96  741 |  ETSU
 707  Samirah Mamoudou          =  +1.36      140  |   +1.58  344 |   -0.21 1760 |   +0.28 1378 |  Jacksonville
 708  Syvannah Dawson           =  +1.36       65  |   +1.13  557 |   +0.22 1255 |  +20.39  429 |  St. John's (NY)
 709  Zhen Craft                =  +1.36      100  |   +0.44 1052 |   +0.92  584 |  +27.28  250 |  Tennessee
 710  Ava Miles                 =  +1.36       89  |   +1.40  407 |   -0.05 1575 |  +32.42  159 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Hannah Linthacum          =  +1.36      133  |   +0.87  692 |   +0.48  993 |  +11.36  725 |  Missouri St.
 712  Kylee Fox                 =  +1.35      188  |   +1.82  266 |   -0.47 2058 |   +8.08  883 |  Santa Clara
 713  Ashanti Fox               =  +1.35      185  |   +0.62  877 |   +0.73  746 |   +7.08  934 |  Elon
 714  Kobe Johnson              =  +1.35       59  |   +1.34  438 |   +0.00 1523 |  +24.34  313 |  UTEP
 715  Ava Leroux                =  +1.35      149  |   +0.99  629 |   +0.35 1104 |   +8.07  884 |  Robert Morris
 716  Lilly Taulelei            =  +1.34      102  |   +0.58  921 |   +0.76  716 |  +18.31  488 |  Rice
 717  Grace McDonough           =  +1.34      185  |   +0.83  732 |   +0.51  957 |   +8.27  874 |  James Madison
 718  Tutu Clayton              =  +1.34      238  |   +0.55  949 |   +0.80  687 |   +7.86  897 |  UIC
 719  Latazia Williamson        =  +1.33      121  |   +0.59  908 |   +0.74  739 |  +14.55  600 |  South Dakota
 720  Lauryn Swann              =  +1.33      113  |   +0.29 1210 |   +1.04  505 |  +27.74  240 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Martina Anyango           =  +1.33      149  |   +0.75  784 |   +0.58  900 |  +13.39  639 |  Texas Tech
 722  Marley Bell               =  +1.33      111  |   +1.20  504 |   +0.12 1375 |   +4.37 1105 |  Bethune-Cookman
 723  JaNyla Bush               =  +1.33      132  |   -0.13 1603 |   +1.46  271 |  +10.48  770 |  Missouri St.
 724  Tateyoina Harris          =  +1.32      119  |   +1.44  392 |   -0.11 1641 |   -1.99 1529 |  Coastal Carolina
 725  Alicia Courthiau          =  +1.32      222  |   +1.29  466 |   +0.03 1498 |  +13.26  644 |  Wisconsin
 726  Kristen McMillan          =  +1.31      149  |   +0.57  928 |   +0.74  733 |   +8.30  870 |  Indiana St.
 727  Naylee Cortes             =  +1.31       93  |   +0.85  716 |   +0.47 1010 |  +17.69  497 |  UNCW
 728  Marley Washenitz          =  +1.31      136  |   +1.13  555 |   +0.18 1298 |   +5.83 1010 |  UNLV
 729  Sophie Swanson            =  +1.31      162  |   +1.17  539 |   +0.14 1344 |   +6.38  971 |  Dayton
 730  Brittany Harshaw          =  +1.31      187  |   +0.38 1114 |   +0.93  570 |  +10.72  759 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Aniah Smith               =  +1.31      120  |   +1.82  269 |   -0.51 2100 |   +0.95 1341 |  Jacksonville
 732  Allison Heathcock         =  +1.31      172  |   +0.28 1228 |   +1.03  512 |   +5.26 1057 |  Creighton
 733  Aima Ofunrein             =  +1.30      153  |   +1.28  474 |   +0.02 1503 |   +6.84  943 |  Brown
 734  Hannah Kohn               =  +1.30      217  |   +0.37 1123 |   +0.93  574 |   +8.85  847 |  South Fla.
 735  Kalysta Martin            =  +1.29       85  |   +0.64  858 |   +0.65  821 |  +14.22  613 |  North Texas
 736  Bonnie Deas               =  +1.29      140  |   -0.61 2116 |   +1.90  135 |  +20.48  425 |  UCLA
 737  Marta Guilera             =  +1.29       87  |   +0.02 1461 |   +1.27  362 |   +1.39 1295 |  Winthrop
 738  Mary Hollensteiner        =  +1.28      164  |   +0.46 1024 |   +0.82  658 |   +8.72  853 |  Harvard
 739  Regan Williams            =  +1.28      143  |   +0.87  700 |   +0.41 1052 |   +8.18  877 |  Kansas
 740  Yasmeen Schmidt           =  +1.27       87  |   +1.07  594 |   +0.21 1267 |  +11.68  710 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Zoe Brooks                =  +1.27       72  |   +0.83  731 |   +0.45 1030 |  +26.05  270 |  NC State
 742  Kimora Hughes             =  +1.27       84  |   -0.86 2369 |   +2.13   85 |   -1.91 1522 |  Troy
 743  Kennedy Simpson           =  +1.27       79  |   +0.81  747 |   +0.46 1018 |  +36.20  115 |  Tulane
 744  Gianna Smith              =  +1.27       62  |   +0.92  664 |   +0.35 1111 |  +16.75  525 |  Colorado St.
 745  Meredith Tippner          =  +1.26      247  |   +0.17 1311 |   +1.09  460 |  +11.27  730 |  High Point
 746  Ella Weaver               =  +1.26      220  |   -0.08 1564 |   +1.34  328 |   +2.21 1230 |  Toledo
 747  Bailey Barnhard           =  +1.26      162  |   +0.82  740 |   +0.43 1041 |   +9.04  839 |  San Diego St.
 748  Georgia Simonsen          =  +1.25      128  |   +0.86  703 |   +0.38 1082 |   -2.73 1582 |  Radford
 749  Macie Mays                =  +1.24      168  |   +0.61  900 |   +0.64  836 |   +9.23  827 |  Missouri St.
 750  Ashley Singhateh          =  +1.24      218  |   +1.40  410 |   -0.16 1698 |   +3.31 1180 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Caterina Piatti           =  +1.24      200  |   +1.58  345 |   -0.34 1922 |  +13.22  648 |  Virginia
 752  Kayla Greyvensteyn        =  +1.24       60  |   +1.24  487 |   -0.01 1539 |   +5.99  999 |  American
 753  Khyala Ngodu              =  +1.23      164  |   -0.20 1665 |   +1.43  289 |   +6.79  946 |  West Virginia
 754  Jasleen Green             =  +1.23      186  |   +1.45  390 |   -0.22 1767 |   +0.82 1348 |  Arizona
 755  Julia Dalan               =  +1.23      119  |   +0.44 1046 |   +0.79  694 |   +9.44  817 |  Portland
 756  Tamya Smith               =  +1.23      125  |   +1.35  436 |   -0.12 1661 |  +11.50  719 |  Memphis
 757  Jamison Philip            =  +1.22       94  |   +0.08 1408 |   +1.14  425 |   +0.34 1374 |  Montana St.
 758  Maren Westin              =  +1.22       97  |   +0.43 1055 |   +0.79  693 |   +4.83 1072 |  Green Bay
 759  Hannah Wickstrom          =  +1.22      252  |   +1.51  364 |   -0.29 1868 |   +7.45  916 |  Purdue
 760  Safi Kolliegbo            =  +1.22      155  |   +0.71  816 |   +0.51  965 |   +2.03 1241 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Logyn Greer               =  +1.22      142  |   +0.36 1129 |   +0.86  628 |  +12.52  673 |  Colorado
 762  Audrey Annee              =  +1.21       71  |   +0.26 1235 |   +0.95  558 |  +15.20  578 |  Army West Point
 763  Gabriela Escorial Ferrero =  +1.20      100  |   +0.47 1018 |   +0.74  736 |   +9.67  810 |  Seattle U
 764  Piper Engelby             =  +1.20      211  |   +0.14 1346 |   +1.07  479 |   +6.66  958 |  NJIT
 765  Addison Deal              =  +1.20      226  |   +2.01  210 |   -0.81 2375 |  +12.93  657 |  Wisconsin
 766  Cerina Rolle              =  +1.20      176  |   +1.38  420 |   -0.18 1715 |   +1.58 1277 |  FGCU
 767  Breanna Williams          =  +1.20      117  |   +1.28  471 |   -0.08 1618 |   +6.07  991 |  Arizona
 768  Clare Coyle               =  +1.20      172  |   +0.91  669 |   +0.29 1175 |   +5.60 1031 |  Furman
 769  Brooke Carlson            =  +1.20      100  |   +1.00  621 |   +0.19 1283 |  +24.31  315 |  Washington
 770  Daniele Paunksnyte        =  +1.20      231  |   +0.45 1032 |   +0.75  731 |  +10.58  764 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Marya Boiko               =  +1.20       61  |   +0.41 1084 |   +0.79  692 |  +31.51  177 |  Maryland
 772  Kayla King                =  +1.20      119  |   -0.03 1513 |   +1.23  381 |  +21.13  412 |  Houston
 773  Alyssa Berry              =  +1.19       64  |   +0.73  796 |   +0.46 1015 |  +10.02  787 |  Purdue Fort Wayne
 774  Amaya Williams            =  +1.19       82  |   +0.77  773 |   +0.42 1046 |  +25.66  283 |  Arizona St.
 775  Taija Sta. Maria          =  +1.18      181  |   +0.11 1382 |   +1.08  472 |   +2.48 1215 |  Pepperdine
 776  Jenessa Cotton            =  +1.18       81  |   +0.28 1214 |   +0.90  601 |  +18.38  482 |  Sacramento St.
 777  Jaeden Pratt              =  +1.18      157  |   +0.84  718 |   +0.34 1120 |  +17.22  508 |  Illinois St.
 778  Gina Davorija             =  +1.18      188  |   +2.67   94 |   -1.49 2782 |  +14.76  593 |  DePaul
 779  Daejah Richmond           =  +1.18      177  |   +0.40 1093 |   +0.78  703 |  +11.64  712 |  Memphis
 780  S'Mya Nichols             =  +1.18      195  |   +0.81  748 |   +0.37 1094 |   +5.81 1013 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kennedy Harris            =  +1.17      157  |   +0.82  735 |   +0.34 1114 |   +7.25  923 |  West Virginia
 782  Alexis Cortez             =  +1.16      200  |   +0.51  976 |   +0.64  828 |   +6.20  981 |  Air Force
 783  Addison Carr              =  +1.16       89  |   +0.51  980 |   +0.65  822 |  +23.30  351 |  Texas St.
 784  Courtenay Lee             =  +1.15       64  |   +0.38 1112 |   +0.77  706 |   -0.63 1435 |  Southeast Mo. St.
 785  Esther Rodellar           =  +1.15      108  |   +0.38 1107 |   +0.77  709 |   +4.71 1081 |  Sam Houston
 786  Kaleigh Thompson          =  +1.15      147  |   +1.15  547 |   -0.00 1528 |  +14.19  615 |  Louisiana Tech
 787  Hayleigh Breland          =  +1.15      192  |   +1.39  415 |   -0.24 1791 |   +9.87  794 |  Southern Miss.
 788  Dani Ceseretti            =  +1.15      159  |   +2.03  205 |   -0.88 2445 |   +3.77 1143 |  Villanova
 789  Zyanna Walker             =  +1.14      158  |   +0.58  926 |   +0.57  906 |  +11.83  701 |  Colorado
 790  Dally Moreno              =  +1.14       79  |   +1.10  577 |   +0.04 1486 |   +8.10  881 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Caitlin Kramer            =  +1.14      210  |   +0.73  799 |   +0.41 1055 |   +9.78  801 |  Colorado St.
 792  Jaecy Eggers              =  +1.14      139  |   +1.60  334 |   -0.46 2047 |   +2.03 1244 |  Eastern Wash.
 793  Raevin Washington         =  +1.14      180  |   +0.28 1220 |   +0.86  625 |   +9.65  811 |  Duquesne
 794  Brooke Nichelson          =  +1.14       98  |   +0.17 1307 |   +0.97  551 |  +10.92  745 |  Eastern Ky.
 795  Ariel Little              =  +1.14      144  |   -0.17 1634 |   +1.31  344 |  +11.43  720 |  Stony Brook
 796  Sophie Burrows            =  +1.14      101  |   +1.11  574 |   +0.03 1490 |  +10.28  778 |  North Carolina
 797  Ashley Redd               =  +1.14      150  |   -0.44 1927 |   +1.58  230 |   +3.47 1165 |  Binghamton
 798  Kamari Sims               =  +1.14      154  |   +0.91  672 |   +0.23 1252 |   +5.69 1023 |  George Washington
 799  Tristen Taylor            =  +1.13      172  |   +0.55  946 |   +0.58  898 |  +10.08  786 |  Temple
 800  Jenna Lawrence            =  +1.13       72  |   +0.73  798 |   +0.40 1066 |  +24.30  317 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Trinity Moore             =  +1.13      196  |   +0.28 1216 |   +0.85  635 |   +6.53  966 |  James Madison
 802  Jelena Savic              =  +1.13      125  |   +0.14 1339 |   +0.99  542 |  +14.46  606 |  Sacramento St.
 803  Jyah LoVett               =  +1.13      204  |   +0.48 1005 |   +0.65  819 |   +1.36 1298 |  Toledo
 804  Gracie Grzesk             =  +1.13      120  |   +1.59  337 |   -0.46 2055 |   +2.00 1249 |  Green Bay
 805  Noa Morro                 =  +1.13       99  |   +0.08 1403 |   +1.05  500 |  +39.64   78 |  LSU
 806  Mady Cartwright           =  +1.13      131  |   +0.06 1425 |   +1.06  481 |  +17.50  503 |  Tulsa
 807  Dani Carnegie             =  +1.12      203  |   +0.91  668 |   +0.21 1265 |  +16.02  548 |  Iowa
 808  Cyanne Coe                =  +1.12      160  |   +0.46 1022 |   +0.66  811 |   +6.67  957 |  Fairfield
 809  Caliyah DeVillasee        =  +1.12      197  |   +1.17  538 |   -0.04 1574 |   +5.33 1053 |  Cincinnati
 810  Rylee Little              =  +1.12      144  |   +0.85  709 |   +0.27 1193 |  +15.86  550 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Mya Pauldo                =  +1.12      141  |   -0.80 2305 |   +1.92  130 |  +21.95  384 |  Rutgers
 812  Malia Ruud                =  +1.12      102  |   +0.06 1423 |   +1.06  486 |   -1.04 1464 |  Washington St.
 813  Hope Hassmann             =  +1.12      105  |   +1.18  532 |   -0.06 1585 |   +6.04  993 |  Idaho
 814  Allie Turner              =  +1.11      262  |   +0.23 1260 |   +0.88  611 |   +3.78 1142 |  Gonzaga
 815  Kendall Hendrix           =  +1.11      134  |   +0.34 1154 |   +0.77  707 |   +0.84 1346 |  Loyola Chicago
 816  Kailyn Gilbert            =  +1.10      212  |   +0.15 1324 |   +0.95  559 |  +16.22  543 |  Texas A&M
 817  Jasmyn Lott               =  +1.10      198  |   +1.10  580 |   +0.01 1521 |   +3.37 1177 |  UNLV
 818  Destiny Agubata           =  +1.10      173  |   +1.04  603 |   +0.06 1443 |   +7.91  892 |  Georgetown
 819  Bergan Kinnebrew          =  +1.10      146  |   +0.46 1020 |   +0.64  838 |   +4.35 1109 |  UNLV
 820  Layla Hays                =  +1.09       81  |   +0.17 1310 |   +0.91  590 |  +21.96  383 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Evie Bruce                =  +1.08       86  |   +0.30 1191 |   +0.78  701 |  +11.97  695 |  Chattanooga
 822  Awa Fane                  =  +1.08       68  |   +0.76  781 |   +0.33 1129 |  +18.43  477 |  Stony Brook
 823  Quanirah Montague         =  +1.08      127  |   +0.38 1111 |   +0.70  775 |  +12.56  670 |  Auburn
 824  Ayse Melek Demirer        =  +1.08       59  |   -0.16 1631 |   +1.25  367 |  +30.59  190 |  Louisville
 825  Aolani Woldai             =  +1.08      140  |   -0.25 1713 |   +1.33  334 |  +15.33  574 |  UTEP
 826  Brooke Suttle             =  +1.08      206  |   +0.85  711 |   +0.23 1244 |  +10.10  785 |  Penn
 827  Chelby Jordan             =  +1.08      212  |   +1.22  497 |   -0.14 1680 |   -7.75 1923 |  Belmont
 828  Amber Bullard             =  +1.08      134  |   +0.81  745 |   +0.26 1199 |   +5.46 1040 |  Cincinnati
 829  Maia Jones                =  +1.08      195  |   +2.37  140 |   -1.29 2709 |   +7.13  931 |  Santa Clara
 830  Paige Kohler              =  +1.08      155  |   -0.03 1510 |   +1.10  452 |   +5.44 1043 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Trystan James             =  +1.07      141  |   +1.22  499 |   -0.14 1678 |   +3.91 1131 |  UNLV
 832  Sara Mangan               =  +1.07      152  |   +1.03  606 |   +0.04 1477 |   +5.82 1011 |  Portland
 833  Rylee Bess                =  +1.07      175  |   -0.33 1815 |   +1.40  297 |  +10.56  765 |  High Point
 834  Jacey Boesel              =  +1.07       74  |   +0.43 1065 |   +0.64  829 |   +7.99  888 |  Idaho
 835  Jovana Jevtovic           =  +1.07       90  |   +0.75  788 |   +0.32 1132 |  +20.30  432 |  California
 836  Natalia Martinez          =  +1.07      191  |   -0.09 1574 |   +1.16  410 |   +7.82  900 |  San Diego St.
 837  Summer Bostock            =  +1.07       62  |   +0.29 1204 |   +0.78  704 |  +11.32  728 |  Northeastern
 838  Chloe Mann                =  +1.07      180  |   +0.77  769 |   +0.30 1164 |   +5.92 1006 |  Grand Canyon
 839  Chaney Spencer            =  +1.07      135  |   +0.04 1444 |   +1.02  521 |  +19.11  461 |  Texas A&M
 840  Kira Reynolds             =  +1.07       78  |   +0.14 1337 |   +0.92  582 |  +16.47  532 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Quinn Vice                =  +1.07      124  |   +0.84  722 |   +0.23 1249 |   +1.97 1252 |  Drake
 842  Molly Lavin               =  +1.07      151  |   +1.02  610 |   +0.04 1478 |   +4.74 1077 |  Drexel
 843  Yohana Fami               =  +1.06       92  |   -0.06 1544 |   +1.12  437 |  +20.21  434 |  St. John's (NY)
 844  Leah Brooks               =  +1.06      117  |   -0.10 1578 |   +1.16  412 |  +25.95  272 |  Alabama
 845  Kierra Morrow             =  +1.06      123  |   -0.18 1651 |   +1.24  373 |   +7.70  906 |  Elon
 846  Lala Woods                =  +1.06      170  |   +0.71  821 |   +0.35 1105 |   +7.04  936 |  Maine
 847  Taliah Lee                =  +1.06      124  |   +1.28  472 |   -0.23 1776 |   -1.32 1483 |  Lipscomb
 848  Olivia Klanac             =  +1.05      148  |   +2.21  167 |   -1.16 2630 |   -3.88 1666 |  Coastal Carolina
 849  Evelyn McKnight           =  +1.05      124  |   +1.35  435 |   -0.30 1876 |   +5.15 1059 |  Youngstown St.
 850  Angela Williams           =  +1.05      114  |   +0.76  780 |   +0.30 1168 |   +9.68  809 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Imani Lester              =  +1.05      114  |   -0.29 1760 |   +1.34  332 |  +22.14  376 |  Rutgers
 852  Ally Hollifield           =  +1.05      127  |   +0.12 1363 |   +0.92  580 |  +10.54  766 |  Western Caro.
 853  Kaety L'Amoreaux          =  +1.05      238  |   +1.36  426 |   -0.32 1898 |   +3.90 1134 |  Fairfield
 854  Tahira Muhammad           =  +1.04       69  |   +0.87  696 |   +0.17 1306 |  +13.94  623 |  Dartmouth
 855  Claire Sheppard           =  +1.04      105  |   +0.29 1207 |   +0.75  724 |   +6.57  962 |  South Dakota St.
 856  Kailyn Fields             =  +1.04      135  |   +1.32  452 |   -0.28 1849 |   -3.28 1618 |  Radford
 857  Jalayah Ingram            =  +1.04      121  |   +0.84  723 |   +0.20 1276 |  +14.94  586 |  Texas Tech
 858  J'Adore Young             =  +1.04      164  |   +1.29  467 |   -0.25 1809 |   +3.08 1187 |  Providence
 859  Theresa Hagans            =  +1.04      261  |   +0.14 1338 |   +0.89  605 |  +10.96  742 |  SMU
 860  Ines Zounia               =  +1.03       97  |   +0.78  760 |   +0.25 1215 |  +10.24  781 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Skye Owen                 =  +1.02       82  |   +0.22 1271 |   +0.81  673 |  +12.49  677 |  Florida
 862  Giselle Grant             =  +1.02       94  |   -0.41 1894 |   +1.43  286 |   +3.34 1179 |  Iona
 863  Jazzy Gipson              =  +1.02       79  |   +1.22  498 |   -0.19 1739 |   +1.92 1255 |  Fla. Atlantic
 864  Alayna Kraus              =  +1.01      110  |   +0.34 1153 |   +0.67  801 |  +11.22  733 |  San Diego St.
 865  Alonya Waldon             =  +1.01       82  |   +2.24  159 |   -1.22 2672 |   +2.92 1191 |  North Florida
 866  Alyssa Ervin              =  +1.01      181  |   +0.99  633 |   +0.03 1499 |   +5.94 1004 |  Furman
 867  Harissoum Coulibaly       =  +1.01      113  |   +1.34  439 |   -0.33 1909 |  +19.10  462 |  Tennessee
 868  Mia Kalich                =  +1.01      120  |   +0.58  923 |   +0.43 1042 |   +5.40 1045 |  Youngstown St.
 869  Krystal Arnason           =  +1.01      155  |   +0.07 1419 |   +0.94  568 |   +3.56 1160 |  Idaho St.
 870  Ellie McDermid            =  +1.01      197  |   +0.19 1294 |   +0.82  661 |   -2.51 1563 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Ella Bobe                 =  +1.00      112  |   +0.64  861 |   +0.36 1096 |   -1.75 1515 |  Southern Ind.
 872  Maddy Skorupski           =  +1.00      215  |   +1.74  284 |   -0.73 2318 |   -2.78 1586 |  Green Bay
 873  Julia Corsentino          =  +1.00      117  |   +1.41  405 |   -0.40 1995 |   +1.03 1325 |  Marist
 874  Mauriana Hashemian-Orr    =  +1.00       76  |   +0.61  888 |   +0.38 1084 |  +13.67  630 |  UC Santa Barbara
 875  Kamora Pruitt             =  +1.00      131  |   +0.82  738 |   +0.17 1308 |  +15.58  561 |  NC State
 876  Jadyn Atchison            =  +0.99      117  |   +0.82  742 |   +0.18 1299 |   +3.68 1150 |  App State
 877  Amanda Muse               =  +0.99       76  |   +0.28 1224 |   +0.72  759 |  +22.12  377 |  UCLA
 878  Chinenye Odenigbo         =  +0.99      115  |   -0.07 1555 |   +1.06  485 |   +8.61  858 |  Massachusetts
 879  Ava Sawi                  =  +0.98      105  |   +0.30 1201 |   +0.68  791 |   +9.81  796 |  Furman
 880  Tahys Da Silva            =  +0.98      195  |   -0.27 1735 |   +1.25  368 |  +11.24  732 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Lainey Spear              =  +0.98      122  |   +0.70  824 |   +0.27 1190 |   +7.30  922 |  Portland
 882  Natassja Kolff            =  +0.97       58  |   +0.37 1117 |   +0.60  879 |  +31.98  168 |  Rutgers
 883  Amiya Moses               =  +0.97      147  |   +0.12 1367 |   +0.85  640 |   -1.49 1499 |  La Salle
 884  Claire Fraser             =  +0.96      213  |   +1.04  604 |   -0.07 1602 |   +3.20 1184 |  Seattle U
 885  Destiny Thomas            =  +0.96      142  |   +0.77  767 |   +0.19 1289 |  +11.53  718 |  Memphis
 886  Raven Preston             =  +0.96      111  |   +0.88  689 |   +0.08 1425 |   +3.22 1182 |  App State
 887  Devin Cosgriff            =  +0.95       58  |   +0.61  898 |   +0.35 1110 |  +34.38  130 |  Michigan
 888  Addisen Mastriano         =  +0.95       66  |   +0.63  869 |   +0.32 1138 |   +0.07 1388 |  Detroit Mercy
 889  Khloe Ford                =  +0.95      161  |   +1.01  615 |   -0.06 1589 |  +15.47  567 |  Missouri
 890  Lily Carmody              =  +0.95      229  |   +0.72  806 |   +0.23 1247 |   +5.39 1046 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Taryn Campbell            =  +0.95      168  |   +0.77  770 |   +0.18 1293 |   -2.31 1549 |  Central Conn. St.
 892  Sydney Bass               =  +0.95      115  |   +0.86  702 |   +0.08 1420 |   +5.87 1009 |  Loyola Maryland
 893  Jordan Ode                =  +0.95      187  |   +0.81  749 |   +0.14 1350 |  +11.33  726 |  Georgia Tech
 894  Sina Höllerl              =  +0.94      111  |   +0.72  814 |   +0.23 1254 |  +29.85  201 |  Oklahoma
 895  Athena Tomlinson          =  +0.94      244  |   +0.69  836 |   +0.25 1219 |   +9.16  831 |  Boston College
 896  Aniyah Ruddock            =  +0.94       83  |   +0.70  828 |   +0.24 1233 |   +9.60  813 |  Arkansas St.
 897  Kya Smith                 =  +0.94      155  |   +0.17 1316 |   +0.77  710 |   +8.70  855 |  Army West Point
 898  Belle Ratliff             =  +0.94      110  |   -0.14 1611 |   +1.08  473 |   +0.73 1354 |  North Florida
 899  Isi Etute                 =  +0.93      124  |   +0.94  655 |   -0.01 1543 |  +24.96  298 |  Texas
 900  Kendall Perry             =  +0.93      119  |   -0.10 1586 |   +1.03  509 |  +12.19  682 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Hadley Thul               =  +0.93      151  |   +1.34  441 |   -0.41 1999 |   +2.94 1190 |  South Dakota St.
 902  Jillian Huerter           =  +0.93      162  |   +0.82  743 |   +0.11 1387 |   +3.93 1128 |  Fairfield
 903  Amanda Ajobiewe           =  +0.93      156  |   +0.62  884 |   +0.31 1149 |   +8.69  856 |  Georgetown
 904  Rebecca Osei-Owusu        =  +0.92      173  |   +1.12  571 |   -0.20 1740 |  -12.74 2196 |  FDU
 905  Ivona Djikanovic          =  +0.92      138  |   +1.16  544 |   -0.23 1785 |   +6.08  990 |  St. Bonaventure
 906  Kyra Anderson             =  +0.92      102  |   +1.23  492 |   -0.31 1885 |  +20.71  421 |  Texas St.
 907  J'Niya Weaver             =  +0.92      124  |   +1.27  475 |   -0.35 1934 |   -0.01 1400 |  Jacksonville
 908  Shelley Duchemin          =  +0.92      166  |   -0.31 1795 |   +1.23  377 |   +2.17 1235 |  Seattle U
 909  Aspen Caldwell            =  +0.92      208  |   +0.41 1081 |   +0.51  964 |   +2.71 1203 |  Idaho St.
 910  Tiara Bellamy             =  +0.92      132  |   +0.74  791 |   +0.18 1294 |  +12.56  669 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Lara Alonso               =  +0.92      157  |   +0.20 1279 |   +0.71  764 |   +3.61 1158 |  Oregon St.
 912  Constanza Aravena         =  +0.91       84  |   -0.02 1500 |   +0.93  569 |   -2.12 1538 |  Valparaiso
 913  Emmah McAmis              =  +0.91      176  |   +1.48  378 |   -0.57 2158 |   +8.70  854 |  ETSU
 914  Lilli Onnela              =  +0.91      149  |   +0.20 1281 |   +0.71  769 |   +2.42 1221 |  Davidson
 915  Jess Ross                 =  +0.91      134  |   +0.32 1176 |   +0.58  890 |   +4.60 1089 |  Massachusetts
 916  Jayda McNabb              =  +0.91      239  |   -0.38 1860 |   +1.29  354 |   +5.66 1026 |  Air Force
 917  Kristina Ouimette         =  +0.90      150  |   +1.18  529 |   -0.28 1843 |   -2.39 1558 |  Green Bay
 918  Rose Simpson              =  +0.90      127  |   +0.70  831 |   +0.21 1269 |  +10.76  756 |  UNC Greensboro
 919  Khia Miller               =  +0.90      197  |   +0.68  838 |   +0.22 1257 |   +8.38  867 |  Georgetown
 920  Riley Weiss               =  +0.90      194  |   +1.61  328 |   -0.71 2300 |   -5.56 1783 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Rhian Stokes              =  +0.90       73  |   +0.05 1434 |   +0.85  639 |   +6.60  960 |  Saint Joseph's
 922  Anne Bair                 =  +0.90      163  |   +1.20  512 |   -0.30 1873 |   +3.91 1132 |  George Washington
 923  Emma Schoen               =  +0.90       76  |   +1.12  567 |   -0.23 1779 |  +14.17  617 |  Richmond
 924  Krista Lukasevica         =  +0.89      106  |   +0.56  940 |   +0.34 1124 |  +14.25  612 |  UTEP
 925  Khadee Hession            =  +0.89      111  |   +0.38 1109 |   +0.51  958 |  +21.46  396 |  Tulane
 926  Keslyn Secrist            =  +0.89      201  |   +1.56  354 |   -0.66 2258 |   +3.40 1175 |  Murray St.
 927  Kaniya Boyd               =  +0.89      152  |   +0.16 1318 |   +0.73  749 |  +16.44  534 |  Texas A&M
 928  Kyndall Hunter            =  +0.89      236  |   +0.44 1051 |   +0.45 1025 |   +7.46  915 |  Purdue
 929  Adriana Robles            =  +0.89      160  |   +0.62  874 |   +0.26 1198 |   +3.23 1181 |  UTSA
 930  Dyani Ananiev             =  +0.88      126  |   +0.07 1421 |   +0.81  665 |   +4.76 1075 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Elisha Dykstra            =  +0.88       70  |   +0.03 1451 |   +0.85  638 |   -0.20 1407 |  Lindenwood
 932  NYA.ROBERTSON             =  +0.88       58  |   +0.54  955 |   +0.34 1118 |  +21.63  391 |  Tennessee
 933  Destiny Bynum-Johnson     =  +0.88      164  |   +0.49  997 |   +0.39 1079 |   -2.87 1593 |  Howard
 934  Nataliyah Gray            =  +0.88       74  |   -0.03 1515 |   +0.91  594 |  +25.65  285 |  Tulane
 935  Arianna Roberson          =  +0.88      100  |   +0.39 1100 |   +0.49  985 |  +22.03  381 |  Duke
 936  Xiao Zhang                =  +0.88       82  |   +0.39 1098 |   +0.48  991 |  +19.64  450 |  Iowa St.
 937  Emmie Streams-Stevens     =  +0.87       95  |   +1.10  582 |   -0.22 1770 |   +7.17  928 |  Maine
 938  Jailynn Brill             =  +0.87      147  |   +0.28 1222 |   +0.59  886 |   -2.94 1599 |  East Texas A&M
 939  Casey Harter              =  +0.87      246  |   +1.42  397 |   -0.55 2141 |   +3.41 1173 |  Northwestern
 940  Karsen Marshall           =  +0.87      120  |   +0.08 1416 |   +0.79  689 |   +7.13  932 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Talayah Walker            =  +0.86      204  |   +0.46 1025 |   +0.41 1060 |  +10.34  776 |  Georgia Tech
 942  Macey Fegan               =  +0.86      210  |   +0.45 1029 |   +0.41 1057 |   -2.44 1560 |  Akron
 943  Maggie Cavanaugh          =  +0.86      237  |   +0.23 1261 |   +0.63  841 |   +7.05  935 |  New Hampshire
 944  Ahrray Young              =  +0.86       88  |   -0.23 1696 |   +1.09  462 |   -2.59 1571 |  UC Irvine
 945  Blair Baugus              =  +0.86      249  |   -0.56 2066 |   +1.42  290 |   -1.63 1510 |  Middle Tenn.
 946  Kyla Bryant               =  +0.86      152  |   +0.70  832 |   +0.16 1326 |   +2.27 1227 |  Ga. Southern
 947  Saroiya Ajomale           =  +0.85      182  |   +0.91  671 |   -0.06 1584 |   +3.98 1126 |  Indiana St.
 948  Sintija Aukštikalnytė     =  +0.85      124  |   +0.82  736 |   +0.03 1491 |  +13.91  626 |  Virginia
 949  Elisabeth Aegisdottir     =  +0.85       93  |   +0.23 1262 |   +0.62  852 |   +0.31 1377 |  Liberty
 950  Ja'Kahla Craft            =  +0.85      205  |   -0.20 1674 |   +1.06  491 |   +2.85 1196 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Chloe Spreen              =  +0.85       89  |   +0.10 1393 |   +0.75  727 |  +15.14  580 |  Illinois St.
 952  Taylor Henderson          =  +0.85      226  |   +1.71  295 |   -0.87 2434 |   +6.03  994 |  Purdue
 953  Delainey Miller           =  +0.85      172  |   +0.57  935 |   +0.28 1183 |   +5.81 1014 |  Santa Clara
 954  Cyriah Griffin            =  +0.84       97  |   +0.02 1460 |   +0.82  657 |  +18.29  489 |  VCU
 955  Gabbie Grooms             =  +0.84      173  |   +0.54  954 |   +0.30 1156 |   +6.27  978 |  Chattanooga
 956  Aubree Hupp               =  +0.84      135  |   -0.08 1558 |   +0.92  583 |   -2.67 1577 |  Canisius
 957  Kate Wernli               =  +0.84      134  |   +0.92  665 |   -0.08 1607 |   +0.97 1334 |  New Mexico
 958  Makena Christian          =  +0.84       77  |   +0.24 1254 |   +0.60  874 |  +21.67  389 |  Minnesota
 959  Kameryn Dorsey            =  +0.84      169  |   +0.37 1125 |   +0.48  995 |   +2.62 1208 |  Binghamton
 960  Olivia Leung              =  +0.84      177  |   +0.61  893 |   +0.23 1237 |   +5.60 1030 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Brooklyn Hall             =  +0.84      114  |   +0.54  953 |   +0.30 1160 |  +12.54  672 |  Marquette
 962  Lily Zeinstra             =  +0.84      195  |   +0.66  848 |   +0.18 1292 |   -0.40 1416 |  FGCU
 963  Raina Tomasicka           =  +0.84      130  |   -0.38 1856 |   +1.21  392 |   +5.46 1039 |  New Mexico St.
 964  Sara Caetano              =  +0.84      110  |   +0.99  630 |   -0.16 1697 |  +14.21  614 |  Bowling Green
 965  Keanna Salave'a           =  +0.83       84  |   -0.22 1686 |   +1.05  499 |   +6.02  996 |  Idaho
 966  Nia Scott                 =  +0.83      174  |   -0.05 1525 |   +0.88  616 |   +6.68  956 |  Bryant
 967  Darrionna Howard          =  +0.83       74  |   +0.20 1280 |   +0.63  847 |   -6.05 1824 |  N.C. A&T
 968  Amiyah Reynolds           =  +0.83      116  |   +0.77  768 |   +0.05 1462 |   +0.98 1332 |  UT Arlington
 969  Isabella Casey            =  +0.82      163  |   +1.39  413 |   -0.56 2154 |   +3.45 1167 |  Bucknell
 970  Carryn Easley             =  +0.82       68  |   +0.30 1199 |   +0.52  947 |  +14.64  595 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Emmy Stout                =  +0.82       93  |   +0.22 1270 |   +0.60  873 |   +0.19 1383 |  Liberty
 972  Alayna Rocco              =  +0.82       89  |   +0.31 1189 |   +0.51  959 |   +9.63  812 |  Harvard
 973  Evyn Carrier              =  +0.82      124  |   +1.18  527 |   -0.36 1944 |   +9.36  820 |  UIC
 974  Adja Kane                 =  +0.82      211  |   +1.07  593 |   -0.25 1813 |  +12.61  668 |  SMU
 975  Natalie Wetzel            =  +0.82      127  |   +0.67  843 |   +0.15 1336 |  +18.66  471 |  Miami (FL)
 976  Jordan Barnes             =  +0.82       68  |   +0.57  934 |   +0.25 1221 |   +4.81 1073 |  Rider
 977  Saniya Jones              =  +0.82       62  |   +0.84  719 |   -0.03 1557 |   +4.47 1099 |  Howard
 978  Ari Woodard               =  +0.82      143  |   +1.54  358 |   -0.72 2311 |   +4.39 1102 |  Seton Hall
 979  Kyraha Parnell            =  +0.81      102  |   +0.64  867 |   +0.18 1304 |   +9.78  799 |  Furman
 980  Madison Fitzgibbon        =  +0.81      193  |   +1.10  576 |   -0.29 1867 |   +1.25 1307 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Madison Naro              =  +0.81      148  |   +0.36 1134 |   +0.45 1026 |   +5.08 1060 |  UC Santa Barbara
 982  Joi Williams              =  +0.81      171  |   +0.84  720 |   -0.03 1561 |   +1.45 1289 |  App State
 983  Indiah Hutchinson         =  +0.81       81  |   +0.61  886 |   +0.19 1284 |   +1.57 1279 |  Howard
 984  Loghan Johnson            =  +0.80      115  |   +0.50  984 |   +0.30 1169 |  +13.23  646 |  UNCW
 985  Ava Gugliuzza             =  +0.79      178  |   +0.42 1073 |   +0.37 1093 |   +2.15 1237 |  SIUE
 986  Alexis Eberz              =  +0.79      137  |   +0.96  643 |   -0.18 1714 |   +4.69 1082 |  Villanova
 987  Amirah Anderson           =  +0.79      224  |   +1.78  278 |   -0.99 2523 |  +19.68  449 |  Alabama
 988  Brooklynn Renn            =  +0.79      138  |   +0.41 1079 |   +0.37 1089 |   +5.81 1015 |  Kansas
 989  Shakara McCline           =  +0.78       96  |   +0.07 1417 |   +0.71  770 |   +5.68 1024 |  Southern Ill.
 990  Olivia O'Meally           =  +0.78       84  |   -0.22 1691 |   +1.00  538 |   +8.91  844 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Arianna Jackson           =  +0.78      180  |   +0.23 1258 |   +0.55  924 |  +16.63  528 |  Iowa St.
 992  Jayci Rath                =  +0.78       76  |   -0.62 2131 |   +1.40  299 |  +11.13  737 |  St. Thomas (MN)
 993  Jazzy Wilkerson           =  +0.78      131  |   -0.39 1871 |   +1.17  408 |   +3.21 1183 |  Idaho St.
 994  Liv Collins               =  +0.78       61  |   +0.72  811 |   +0.06 1456 |   +0.69 1356 |  Portland St.
 995  Elsa Lemmilä              =  +0.78      171  |   -0.77 2280 |   +1.55  243 |  +12.61  667 |  Ohio St.
 996  Ava Zediker               =  +0.77      191  |   -0.03 1507 |   +0.80  682 |   +4.09 1118 |  Creighton
 997  Kaylinn Bethea            =  +0.77       84  |   +1.14  554 |   -0.36 1951 |   +6.22  980 |  Saint Joseph's
 998  Gracyn Lovette            =  +0.77      196  |   +0.28 1213 |   +0.48  989 |   -0.49 1426 |  Lehigh
 999  Jasmine Bascoe            =  +0.77      215  |   +1.40  406 |   -0.64 2235 |   +1.67 1270 |  Villanova
1000  Dayana Mendes             =  +0.77      114  |   +1.05  597 |   -0.29 1855 |  +22.06  379 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Amourie Porter            =  +0.77      181  |   +1.32  454 |   -0.55 2144 |   +6.74  951 |  South Fla.
1002  Allie Ziebell             =  +0.76       86  |   +0.23 1257 |   +0.53  940 |   +8.65  857 |  UConn
1003  Kayla Mount               =  +0.76       69  |   +0.14 1341 |   +0.62  855 |   +9.71  807 |  Western Caro.
1004  Grace Koepke              =  +0.76      113  |   -0.18 1648 |   +0.94  566 |   -3.00 1601 |  American
1005  Ashleigh Battle           =  +0.76      145  |   -0.58 2083 |   +1.34  326 |   -8.47 1968 |  Charleston So.
1006  Gerda Raulusaityte        =  +0.76      152  |   +0.75  786 |   +0.01 1516 |   -1.87 1519 |  Arizona
1007  Bella Pucci               =  +0.76      280  |   +0.17 1312 |   +0.59  885 |   -0.10 1402 |  Binghamton
1008  Alana Rouser              =  +0.76       83  |   +0.19 1287 |   +0.56  908 |   +4.91 1071 |  Charlotte
1009  Lauren Jacobs             =  +0.76       94  |   +0.29 1211 |   +0.47 1004 |  +18.47  475 |  Ole Miss
1010  Adora Nwude               =  +0.75      108  |   +0.08 1406 |   +0.67  799 |  +14.47  604 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Lucía Martínez López      =  +0.75      119  |   -0.12 1593 |   +0.88  617 |  +14.89  590 |  Miami (OH)
1012  Lily Graves               =  +0.75       95  |   -0.06 1547 |   +0.81  666 |   -0.42 1418 |  Southern Ind.
1013  Ella Johnson              =  +0.75       99  |   -0.56 2058 |   +1.31  349 |   -3.77 1654 |  Montana St.
1014  Brenna Burk               =  +0.74      157  |   +0.54  952 |   +0.20 1281 |   -4.93 1738 |  Little Rock
1015  Emilia Coleman            =  +0.74      146  |   +0.14 1349 |   +0.60  875 |   -2.34 1551 |  La Salle
1016  Meghan Schultz            =  +0.74       98  |   +0.62  882 |   +0.12 1378 |   +0.79 1349 |  Green Bay
1017  Alyssa Jackson            =  +0.73       92  |   +0.92  667 |   -0.18 1724 |  +11.40  723 |  San Diego St.
1018  Osadebamwen Igbinedion Om =  +0.73      122  |   -0.09 1567 |   +0.82  664 |   -6.56 1852 |  Valparaiso
1019  Sinai Douglas             =  +0.73      210  |   +1.52  362 |   -0.79 2354 |   -1.36 1487 |  FGCU
1020  Anjanae Richardson        =  +0.72      177  |   +0.93  659 |   -0.22 1764 |   +9.10  837 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Keira Scott               =  +0.71      135  |   +0.15 1333 |   +0.56  910 |  +14.90  589 |  Syracuse
1022  Eva Hamlil                =  +0.71      112  |   +0.40 1091 |   +0.31 1148 |   +5.94 1005 |  New Mexico St.
1023  Michelle Ugwah            =  +0.71      114  |   -0.93 2427 |   +1.64  207 |   +8.10  880 |  Eastern Ky.
1024  Aleah Snead               =  +0.71      113  |   +0.57  930 |   +0.14 1353 |   +3.84 1138 |  Saint Joseph's
1025  Jada Gay                  =  +0.71      110  |   +0.08 1411 |   +0.63  844 |   +9.69  808 |  Southern Miss.
1026  Natalie Fox               =  +0.71      138  |   -0.56 2055 |   +1.26  363 |   +1.36 1297 |  William & Mary
1027  Kortney Doman             =  +0.70      149  |   -0.24 1706 |   +0.95  560 |   -1.19 1475 |  Southern Utah
1028  Ada Toribio               =  +0.70      187  |   +0.33 1160 |   +0.37 1092 |  +12.01  691 |  VCU
1029  Morgan Trigueiro          =  +0.70       64  |   +0.54  951 |   +0.16 1329 |   +4.35 1108 |  Southern Utah
1030  Angelina Hodgens          =  +0.70       94  |   +0.01 1472 |   +0.69  790 |   -8.42 1962 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Inia Jones                =  +0.70      152  |   +1.04  602 |   -0.34 1926 |   -0.80 1451 |  Bradley
1032  Mia Mancini               =  +0.69      198  |   +0.18 1303 |   +0.52  951 |   +5.89 1008 |  Bryant
1033  Carolina Williams         =  +0.69      179  |   +0.47 1009 |   +0.22 1259 |   +7.58  909 |  New Hampshire
1034  T'yana Todd               =  +0.69      175  |   +0.53  959 |   +0.16 1327 |   +4.38 1104 |  Grand Canyon
1035  Faith Walker              =  +0.69      129  |   +1.01  620 |   -0.32 1895 |   -5.23 1754 |  Ball St.
1036  Eva Agba                  =  +0.69      157  |   +0.34 1152 |   +0.34 1112 |   +4.53 1094 |  New Mexico St.
1037  Dania McClain             =  +0.69       59  |   +0.47 1015 |   +0.22 1262 |   +0.15 1385 |  Kent St.
1038  Jordan Wood               =  +0.68       61  |   +0.66  846 |   +0.02 1510 |  +23.66  331 |  Duke
1039  Nevaeh Caffey             =  +0.68      221  |   +1.26  480 |   -0.58 2169 |  +13.63  631 |  Missouri
1040  Jessica Petrie            =  +0.68       94  |   +0.64  864 |   +0.04 1483 |  +20.26  433 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Mimi Thiero               =  +0.68       63  |   +0.12 1364 |   +0.56  916 |  +22.61  364 |  Maryland
1042  Gabby Spink               =  +0.68      108  |   -0.35 1838 |   +1.03  517 |   +4.66 1084 |  Saint Louis
1043  Carletta Bennett          =  +0.67      200  |   +0.19 1297 |   +0.49  986 |   +0.88 1343 |  Binghamton
1044  Laine McGurk              =  +0.67      188  |   +0.05 1443 |   +0.62  849 |   +2.05 1240 |  Drexel
1045  Jade Jones                =  +0.67      164  |   -0.20 1672 |   +0.87  622 |   +5.29 1055 |  Cincinnati
1046  Grace Kingery             =  +0.67      226  |   +0.05 1441 |   +0.62  860 |   -8.59 1971 |  Ball St.
1047  Crislyn Rose              =  +0.67      235  |   +0.81  750 |   -0.14 1672 |   +1.66 1271 |  Arkansas St.
1048  Isla Juffermans           =  +0.67      135  |   +0.51  977 |   +0.15 1330 |   -2.34 1553 |  Col. of Charleston
1049  Jada Williams             =  +0.67       65  |   +0.73  795 |   -0.07 1595 |   +1.19 1312 |  Milwaukee
1050  Malaya Jones              =  +0.66      208  |   -0.35 1834 |   +1.01  532 |   +2.84 1197 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Tina Njike                =  +0.66      176  |   +0.32 1173 |   +0.34 1117 |   +8.44  863 |  Penn
1052  Alexis Hess               =  +0.66       76  |   +0.03 1454 |   +0.63  843 |  +13.42  637 |  Sacramento St.
1053  Kierra Merchant           =  +0.66      129  |   +0.59  910 |   +0.07 1437 |   +2.39 1222 |  UTSA
1054  Alexia Bujold             =  +0.66      210  |   -0.23 1702 |   +0.89  607 |   +0.54 1362 |  UAlbany
1055  Nadia Moore               =  +0.66      219  |   +0.70  825 |   -0.05 1576 |   +6.57  964 |  Duquesne
1056  Deniya Prawl              =  +0.66       93  |   -0.15 1619 |   +0.81  677 |  +22.89  357 |  Louisville
1057  Laura Silva               =  +0.65      140  |   -0.60 2104 |   +1.25  366 |   -3.75 1651 |  Winthrop
1058  Asha Nightingale          =  +0.65      109  |   +0.48 1006 |   +0.17 1307 |   +7.98  889 |  Davidson
1059  Dionna Gray               =  +0.65       90  |   -0.54 2027 |   +1.19  400 |   +2.21 1231 |  Arizona
1060  Nila Giraud               =  +0.65       72  |   -0.31 1791 |   +0.96  553 |   +3.69 1149 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Gift Ezekiel              =  +0.65       85  |   -0.07 1551 |   +0.72  758 |  +17.67  498 |  Iowa St.
1062  Caitlyn Kramer            =  +0.65      180  |   +0.66  850 |   -0.01 1540 |   +2.85 1195 |  Brown
1063  Ericka Huggins            =  +0.65       86  |   +1.22  495 |   -0.58 2167 |   +1.40 1293 |  Northern Colo.
1064  Peyton White              =  +0.65       80  |   -0.02 1501 |   +0.67  807 |   +1.24 1310 |  Towson
1065  Nicole Steiner            =  +0.64       98  |   +0.57  936 |   +0.08 1427 |   +7.16  929 |  UC Santa Barbara
1066  Stella Sakalas            =  +0.64       77  |   +0.86  707 |   -0.21 1762 |  +20.08  441 |  BYU
1067  Miriley Simon             =  +0.64      141  |   +0.76  779 |   -0.12 1649 |   -2.33 1550 |  North Dakota St.
1068  Sara Schmerbach           =  +0.64       94  |   +0.59  906 |   +0.04 1475 |   +3.79 1141 |  Santa Clara
1069  Olivia Ostoni             =  +0.63      122  |   +0.43 1060 |   +0.20 1273 |   -0.68 1442 |  La Salle
1070  Camryn Runner             =  +0.63      211  |   +0.70  829 |   -0.07 1594 |   +7.89  893 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Danae Powell              =  +0.63      135  |   -0.84 2352 |   +1.48  266 |  +11.64  711 |  LMU (CA)
1072  Sienna Dauer              =  +0.63      127  |   -0.15 1623 |   +0.79  696 |  +10.89  747 |  UNCW
1073  Hila Karsh                =  +0.63       98  |   +0.55  948 |   +0.08 1429 |   +5.64 1029 |  Xavier
1074  CJ Wilson                 =  +0.62      209  |   +0.89  683 |   -0.26 1826 |   -4.78 1729 |  South Alabama
1075  A'Maya Holton             =  +0.62      166  |   +0.02 1465 |   +0.60  876 |   -7.87 1928 |  UIW
1076  Kylie Buckley             =  +0.62       88  |   +0.64  865 |   -0.02 1548 |   +6.76  948 |  St. Bonaventure
1077  Elizabeth Abiara          =  +0.62      110  |   +0.67  842 |   -0.05 1579 |  +11.76  703 |  Sacramento St.
1078  Greta Ramon               =  +0.62       76  |   +0.02 1466 |   +0.60  877 |   -9.64 2033 |  North Ala.
1079  Layla Davis               =  +0.62       66  |   +0.24 1255 |   +0.38 1087 |   -7.64 1917 |  Northern Ariz.
1080  Olivia Moore              =  +0.61       91  |   +0.47 1011 |   +0.14 1347 |   -7.04 1881 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jeriyah Baines            =  +0.61       83  |   +0.73  803 |   -0.12 1650 |   -3.87 1664 |  East Texas A&M
1082  Madison Ruff              =  +0.60      124  |   -0.42 1910 |   +1.03  515 |   -2.73 1581 |  Winthrop
1083  Katie Vasecka             =  +0.60      164  |   +1.60  336 |   -0.99 2525 |   +2.19 1233 |  South Dakota St.
1084  Viki Matulevicius         =  +0.60      100  |   +0.15 1325 |   +0.45 1027 |   +1.16 1315 |  Towson
1085  Emma Haan                 =  +0.60      221  |   +1.19  518 |   -0.59 2177 |   +2.90 1192 |  Vermont
1086  Jadeah Marshall           =  +0.60       82  |   +0.02 1464 |   +0.58  896 |   +3.45 1169 |  Buffalo
1087  Hillary Dawson            =  +0.60      104  |   +0.58  924 |   +0.02 1507 |  +13.69  629 |  Louisiana Tech
1088  Fanta Kone                =  +0.60      147  |   -0.30 1783 |   +0.90  600 |   -1.05 1465 |  Sam Houston
1089  Chloe Oliver              =  +0.60      206  |   +0.56  937 |   +0.03 1489 |   +0.47 1366 |  Cleveland St.
1090  Sydney Huber              =  +0.59      167  |   +2.00  213 |   -1.41 2749 |   +3.45 1170 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Anja Djukic               =  +0.59      135  |   +0.31 1184 |   +0.28 1180 |   -4.71 1724 |  Coastal Carolina
1092  Sharnecce Currie-Jelks    =  +0.59      212  |   +1.20  513 |   -0.60 2199 |   +2.47 1217 |  Murray St.
1093  Gabriella Morales         =  +0.59       73  |   +0.36 1139 |   +0.23 1240 |   +4.63 1086 |  Jacksonville St.
1094  Lydia Ledford             =  +0.59      159  |   -1.34 2696 |   +1.92  129 |   +5.67 1025 |  Chattanooga
1095  Jasmine Davis             =  +0.58      153  |   -0.09 1571 |   +0.67  800 |   -7.20 1889 |  Ark.-Pine Bluff
1096  Reganne Reardon           =  +0.58      116  |   +0.03 1458 |   +0.56  914 |   +7.82  899 |  Army West Point
1097  Jaidyn Gunter             =  +0.58       96  |   -0.04 1521 |   +0.62  850 |   +5.79 1017 |  Cincinnati
1098  Toni Smith                =  +0.58       61  |   +0.66  847 |   -0.08 1614 |   +1.90 1257 |  American
1099  Kamie Ellis               =  +0.58       92  |   +0.92  666 |   -0.34 1924 |   +5.58 1032 |  Ohio
1100  Hilary Behrens            =  +0.58       70  |   +1.29  464 |   -0.71 2301 |   +5.70 1022 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Mary Amoateng             =  +0.57      246  |   +0.49 1000 |   +0.09 1415 |   +2.46 1218 |  George Mason
1102  Paulina Hernandez         =  +0.57      102  |   +0.44 1043 |   +0.13 1360 |   +1.57 1280 |  Youngstown St.
1103  Lorena Awou               =  +0.57       67  |   +0.57  933 |   +0.00 1522 |  +29.80  202 |  Baylor
1104  Shadasia Brackens         =  +0.57      181  |   +0.52  970 |   +0.05 1460 |   -0.55 1428 |  Old Dominion
1105  Savanna Creal             =  +0.57      148  |   +0.54  958 |   +0.03 1487 |   +4.35 1110 |  Vermont
1106  Destinee Hooks            =  +0.57      225  |   -0.54 2030 |   +1.11  442 |   +9.05  838 |  Texas Tech
1107  Erica King                =  +0.57      114  |   +0.31 1183 |   +0.26 1207 |   +2.54 1210 |  Youngstown St.
1108  Mekhia Chase              =  +0.57      110  |   +1.20  510 |   -0.63 2226 |   +5.46 1038 |  Fresno St.
1109  Hayden Hearst             =  +0.57       69  |   +0.46 1027 |   +0.12 1381 |  +20.11  439 |  Texas St.
1110  Mia Nicastro              =  +0.57      167  |   +0.17 1314 |   +0.40 1067 |   +1.58 1276 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Camryn Collins            =  +0.57      168  |   +0.21 1274 |   +0.36 1098 |   +1.45 1288 |  Northeastern
1112  Lilah Moore               =  +0.57       69  |   +0.19 1290 |   +0.38 1088 |   +1.25 1306 |  Northern Colo.
1113  Opal Bird                 =  +0.57      169  |   -0.23 1703 |   +0.80  683 |  +12.65  666 |  Wake Forest
1114  Ayala Oren                =  +0.56      227  |   +0.64  863 |   -0.08 1606 |   +6.17  984 |  Duquesne
1115  Anastasija Veljovic       =  +0.55      156  |   -0.55 2044 |   +1.10  449 |   -1.50 1500 |  Fordham
1116  Ellie Brueggemann         =  +0.55       75  |   +0.85  712 |   -0.30 1875 |  +27.21  251 |  Oklahoma St.
1117  Adrianna Gonzalez         =  +0.55      182  |   +0.78  764 |   -0.23 1781 |   -0.25 1410 |  Iona
1118  Prasayus Notoa            =  +0.55      155  |   +0.87  691 |   -0.33 1907 |  +18.24  490 |  BYU
1119  Tessa Towers              =  +0.54      159  |   +0.41 1087 |   +0.14 1351 |   -7.21 1891 |  Ball St.
1120  Jordyn DeVaughn           =  +0.54      242  |   +0.01 1471 |   +0.53  939 |   +4.56 1091 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jada Kendrick             =  +0.54      140  |   -0.61 2123 |   +1.15  416 |   +1.91 1256 |  Howard
1122  Heidur Karlsdottir        =  +0.54      117  |   +0.77  774 |   -0.23 1783 |   +9.23  826 |  Colorado St.
1123  E'Marriha Johnson         =  +0.54       93  |   +0.96  645 |   -0.42 2016 |  +10.75  757 |  Louisiana Tech
1124  Heather Baymon            =  +0.53      150  |   +0.82  739 |   -0.29 1856 |   -1.65 1511 |  Northern Colo.
1125  Jayla Constant            =  +0.53      179  |   +0.23 1266 |   +0.31 1154 |   +1.25 1308 |  UNLV
1126  Aminata Sowe              =  +0.53      190  |   +0.02 1467 |   +0.51  953 |   +2.37 1223 |  Louisiana
1127  Nylah Wilson              =  +0.53      108  |   +0.28 1218 |   +0.25 1220 |   +5.53 1036 |  West Virginia
1128  Ritorya Tamilo            =  +0.53      187  |   +0.05 1442 |   +0.48  992 |   -5.32 1763 |  Hawaii
1129  Kiara Croskey             =  +0.52       96  |   -0.32 1799 |   +0.84  645 |   +4.49 1096 |  Austin Peay
1130  SaBreya Monsanto          =  +0.52      105  |   -0.82 2337 |   +1.34  325 |   +8.47  860 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Ariadna Termis            =  +0.52      167  |   -0.00 1485 |   +0.52  948 |  +10.39  773 |  Georgia Tech
1132  Monajah Ford              =  +0.52      161  |   -0.73 2250 |   +1.25  364 |   -1.49 1498 |  South Carolina St.
1133  Tyonna Bailey             =  +0.52      204  |   +0.32 1180 |   +0.20 1272 |   +2.94 1189 |  Saint Louis
1134  Jorey Buwalda             =  +0.52      109  |   +0.10 1386 |   +0.41 1050 |   -4.31 1697 |  Green Bay
1135  Doyinsola Modesayor Lijir =  +0.52      152  |   +1.25  483 |   -0.73 2317 |  +10.73  758 |  DePaul
1136  Maeva GAUFFRENET          =  +0.52       82  |   +0.59  913 |   -0.07 1598 |   +0.00 1397 |  Idaho St.
1137  Hanna Medina Kajevic      =  +0.51       93  |   -1.13 2571 |   +1.65  206 |   +6.52  967 |  Cleveland St.
1138  Amina Traore              =  +0.51      140  |   +0.36 1130 |   +0.15 1338 |   +8.37  869 |  Marquette
1139  Maggie Warpus             =  +0.51      119  |   -0.39 1873 |   +0.90  599 |   +3.35 1178 |  Oregon St.
1140  CJ Latta                  =  +0.51       78  |   +0.50  991 |   +0.01 1514 |  +12.24  680 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Maya Chocano              =  +0.51       94  |   -0.51 1990 |   +1.01  531 |   +3.75 1145 |  Arkansas St.
1142  Katie Donovan             =  +0.51      211  |   +0.53  964 |   -0.02 1554 |   +0.85 1345 |  Davidson
1143  Florence Dallow           =  +0.50      109  |   -0.06 1541 |   +0.56  911 |   +6.34  976 |  Portland
1144  Gabby Robinson            =  +0.50       69  |   +0.03 1453 |   +0.47 1008 |   -3.70 1644 |  Cal Poly
1145  Taylee Chirrick           =  +0.50      136  |   -0.68 2194 |   +1.18  405 |   -4.83 1731 |  Montana St.
1146  Kirstine Munk             =  +0.50      135  |   +0.45 1041 |   +0.05 1461 |   -6.43 1845 |  Portland St.
1147  De'Naya Rippey            =  +0.50      137  |   +0.79  755 |   -0.29 1866 |   +7.88  895 |  Duquesne
1148  Jazmyne Jackson           =  +0.49      147  |   +0.72  813 |   -0.22 1774 |   +1.72 1263 |  Louisiana
1149  Maya Anderson             =  +0.49       75  |   -0.51 1997 |   +1.00  536 |  +16.84  520 |  Ole Miss
1150  Kayla Cooper              =  +0.49      182  |   +0.74  794 |   -0.24 1799 |   +2.03 1242 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Diann Jackson             =  +0.49       96  |   +0.06 1433 |   +0.44 1037 |   -2.72 1580 |  Buffalo
1152  Alannah Nerocker          =  +0.49      117  |   -1.27 2648 |   +1.76  167 |   -5.42 1774 |  Bethune-Cookman
1153  Zuri Ransom               =  +0.49      153  |   -0.89 2398 |   +1.38  311 |   +4.39 1103 |  Western Mich.
1154  Yana Karamfilova          =  +0.49      102  |   +0.36 1128 |   +0.12 1374 |   -9.00 1996 |  Pacific
1155  Abigail Casper            =  +0.48      125  |   +0.25 1245 |   +0.24 1231 |   -1.91 1523 |  Holy Cross
1156  Tessa Liggio              =  +0.48      187  |   +0.76  778 |   -0.27 1837 |   +2.07 1239 |  Bucknell
1157  Denza Allen               =  +0.48      120  |   -0.13 1598 |   +0.61  870 |   -5.85 1806 |  Valparaiso
1158  Mikayla Werner            =  +0.48      103  |   -0.23 1695 |   +0.71  772 |   +7.61  907 |  St. Thomas (MN)
1159  Marta Moscarella          =  +0.48       98  |   +0.18 1301 |   +0.30 1167 |   +7.14  930 |  Xavier
1160  Grace Nelson              =  +0.48      109  |   -0.04 1523 |   +0.52  950 |  +14.17  616 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Simone Pelish             =  +0.47       88  |   +0.87  699 |   -0.39 1982 |   +5.01 1066 |  Villanova
1162  Kiera Pemberton           =  +0.47      195  |   +0.71  817 |   -0.24 1794 |   +6.75  950 |  San Diego
1163  Madison Roman             =  +0.47      205  |   +0.06 1430 |   +0.41 1058 |   -0.45 1422 |  UAlbany
1164  Cora Horvath              =  +0.47      159  |   +0.64  860 |   -0.18 1712 |   -4.49 1711 |  East Texas A&M
1165  Jada Hunter               =  +0.47      105  |   -0.48 1966 |   +0.95  557 |   +4.10 1117 |  Fresno St.
1166  Chelsea Bishop            =  +0.47      104  |   +0.87  693 |   -0.41 1998 |   +0.32 1376 |  UT Arlington
1167  Carmen Morales Romero     =  +0.46       92  |   +0.77  772 |   -0.31 1884 |   +6.61  959 |  Southern Ill.
1168  Julia Karpell             =  +0.46       66  |   +0.33 1163 |   +0.13 1368 |   -0.34 1413 |  Rider
1169  Dagny Slomack             =  +0.46      128  |   +0.23 1264 |   +0.23 1242 |  +11.95  696 |  UMBC
1170  Yirsy Quéliz              =  +0.46      180  |   -0.58 2078 |   +1.04  508 |   +0.78 1351 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Caroline Lyles            =  +0.46      149  |   -0.25 1708 |   +0.70  777 |   -8.66 1975 |  Tarleton St.
1172  Reagan Wilson             =  +0.46      112  |   +0.02 1468 |   +0.44 1033 |   +0.79 1350 |  Toledo
1173  Angelina Pelayo           =  +0.46      108  |   -0.05 1536 |   +0.51  963 |   -4.73 1726 |  Wofford
1174  Hilary Fuller             =  +0.45       72  |   -0.14 1610 |   +0.59  883 |  +15.08  582 |  Oregon
1175  Candace Kpetikou          =  +0.45      198  |   +0.51  979 |   -0.06 1582 |   +8.16  878 |  UCF
1176  Tierney Kelsey            =  +0.45      154  |   +0.53  965 |   -0.07 1600 |   +9.37  819 |  Memphis
1177  Samara Morrow             =  +0.45      101  |   +1.65  316 |   -1.20 2657 |   +8.77  848 |  Abilene Christian
1178  Haven Joseph              =  +0.45       71  |   -1.06 2513 |   +1.51  255 |  -11.09 2120 |  Oral Roberts
1179  McKenna Murphy            =  +0.45      207  |   +1.14  553 |   -0.69 2286 |   +6.98  940 |  Colorado St.
1180  Sanai Tyler               =  +0.44       60  |   +0.30 1193 |   +0.14 1348 |   +9.34  821 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Lia Anderson              =  +0.44      115  |   -0.10 1579 |   +0.54  930 |   +1.77 1260 |  Ga. Southern
1182  Amani Jenkins             =  +0.44       58  |   +0.15 1331 |   +0.29 1170 |  +23.33  348 |  Virginia Tech
1183  Vanessa Sepulveda         =  +0.44      118  |   +0.13 1353 |   +0.31 1152 |   -1.01 1463 |  Old Dominion
1184  Nuria Mucongo             =  +0.44       59  |   +0.02 1459 |   +0.41 1053 |   -3.72 1648 |  ULM
1185  Mia James                 =  +0.44      144  |   +0.57  927 |   -0.14 1674 |   -4.25 1691 |  Col. of Charleston
1186  Molly O'Riordan           =  +0.44      128  |   -0.47 1958 |   +0.91  596 |   +4.48 1098 |  Dayton
1187  Kimmie Hicks              =  +0.44       94  |   +0.53  960 |   -0.10 1627 |  +12.01  692 |  UNCW
1188  Jordin Richardson         =  +0.43       92  |   -0.51 1991 |   +0.94  567 |   -6.99 1878 |  Radford
1189  Tali Fa'i                 =  +0.43       91  |   +0.13 1355 |   +0.30 1162 |  +10.44  771 |  Sacramento St.
1190  Emani Bennett             =  +0.43      236  |   +0.93  663 |   -0.50 2086 |   -5.07 1748 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Jasmynne Gibson           =  +0.43      179  |   +0.71  819 |   -0.28 1846 |   +8.08  882 |  UCF
1192  Jaleesa Molina            =  +0.43      117  |   -0.39 1866 |   +0.81  669 |  +10.63  762 |  Syracuse
1193  Tyana Walker              =  +0.43      169  |   -0.39 1874 |   +0.82  660 |   +5.01 1067 |  Elon
1194  Aurora Almón              =  +0.41       95  |   -0.33 1810 |   +0.74  732 |   +9.92  791 |  Florida
1195  Luna Ueda                 =  +0.41      210  |   +0.06 1431 |   +0.36 1101 |   +6.08  989 |  Eastern Ky.
1196  Ally Timm                 =  +0.41      229  |   +1.46  388 |   -1.05 2563 |  +10.81  752 |  DePaul
1197  Celaine Ricco             =  +0.41      109  |   -0.34 1830 |   +0.75  721 |  +13.29  642 |  Syracuse
1198  Soma Okolo                =  +0.41       64  |   +0.57  931 |   -0.16 1704 |  +23.63  337 |  Miami (FL)
1199  Autumn McCall             =  +0.41       66  |   +0.25 1243 |   +0.16 1324 |   +9.12  835 |  St. Thomas (MN)
1200  Alyse Aby                 =  +0.41       97  |   +0.63  871 |   -0.22 1772 |   -0.01 1399 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Olivia McGhee             =  +0.41       98  |   -0.65 2160 |   +1.06  490 |  +13.54  633 |  Virginia
1202  Stella Lockhart           =  +0.41      102  |   +0.52  971 |   -0.11 1642 |   +6.74  953 |  Georgetown
1203  Jasmine Nivar             =  +0.41       87  |   -0.28 1751 |   +0.68  792 |  +15.60  559 |  Florida St.
1204  Abby Tuttle               =  +0.41      185  |   +0.74  790 |   -0.34 1921 |   -8.89 1993 |  UNI
1205  Grace Booth               =  +0.40      180  |   +0.01 1470 |   +0.39 1078 |   -3.05 1605 |  USC Upstate
1206  Audrey Shindelar          =  +0.40      138  |   +0.45 1039 |   -0.04 1573 |   +1.99 1250 |  South Dakota St.
1207  Delaney White             =  +0.40       82  |   -0.81 2319 |   +1.21  393 |   -5.60 1788 |  UC Irvine
1208  Lana McCarthy             =  +0.40      110  |   -0.10 1584 |   +0.50  972 |   +3.68 1151 |  Fairfield
1209  Courtney Smith            =  +0.40       73  |   +0.56  941 |   -0.16 1701 |  -10.95 2114 |  Morehead St.
1210  Izela Arenas              =  +0.40       73  |   -0.33 1817 |   +0.73  741 |  +16.09  545 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Aubrie Kierscht           =  +0.40       94  |   -0.84 2347 |   +1.23  376 |   +0.96 1336 |  USC Upstate
1212  Chloe Vasquez             =  +0.39      191  |   +0.14 1350 |   +0.26 1209 |   -2.28 1546 |  Iona
1213  Erin Sellers              =  +0.39      107  |   +0.33 1165 |   +0.06 1444 |   +0.45 1368 |  Seattle U
1214  Mia Bergstrom             =  +0.39      193  |   +0.67  840 |   -0.28 1847 |   +2.64 1207 |  Saint Louis
1215  Kendall Carruthers        =  +0.39      169  |   -0.54 2032 |   +0.93  572 |   -1.49 1496 |  Toledo
1216  Kyndal Graham             =  +0.39       80  |   -0.19 1660 |   +0.58  897 |  +10.34  777 |  North Texas
1217  Morgan Maldonado          =  +0.39      123  |   +0.22 1269 |   +0.16 1322 |   +6.87  942 |  Boise St.
1218  Dymonique Maxie           =  +0.39       81  |   -0.07 1553 |   +0.46 1016 |   -3.39 1626 |  UC San Diego
1219  Laniah Davis              =  +0.39       92  |   -0.14 1613 |   +0.53  941 |   -1.89 1521 |  NIU
1220  Laylah Reese              =  +0.38      121  |   +0.10 1391 |   +0.29 1173 |   -2.02 1532 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Aurelie Vanderstraeten    =  +0.38       75  |   -0.09 1569 |   +0.47 1000 |  +12.41  678 |  Bowling Green
1222  Kimora Jenkins            =  +0.38       92  |   +0.64  859 |   -0.26 1822 |   -0.65 1438 |  Mercer
1223  Addie Biel                =  +0.38       66  |   +0.23 1268 |   +0.15 1331 |   +1.06 1322 |  App State
1224  Elyn Bowers               =  +0.38      139  |   +0.72  815 |   -0.34 1920 |   -0.58 1432 |  Eastern Wash.
1225  Reagan Bender             =  +0.38       74  |   -0.08 1561 |   +0.46 1013 |  +21.19  408 |  Louisville
1226  Feryal Defne Atli         =  +0.38      125  |   +0.73  802 |   -0.35 1939 |   +0.96 1338 |  App State
1227  Mackenzie Wright-Rawls    =  +0.37      156  |   -0.65 2159 |   +1.02  526 |   +6.11  986 |  NJIT
1228  Yakiya Milton             =  +0.37       67  |   +0.11 1377 |   +0.26 1202 |  +16.06  547 |  Clemson
1229  Magdalena Winter          =  +0.37      145  |   -0.72 2241 |   +1.09  461 |   +6.02  997 |  UIC
1230  Veronaye Charlton         =  +0.37       81  |   +0.05 1435 |   +0.31 1144 |   +3.51 1163 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Karis Thomas              =  +0.37      129  |   +0.36 1138 |   +0.01 1518 |   -0.91 1458 |  Purdue Fort Wayne
1232  Kaemyn Bekemeier          =  +0.37      194  |   -0.32 1803 |   +0.69  789 |   +5.37 1049 |  Missouri St.
1233  Jania Akins               =  +0.37       60  |   -0.42 1906 |   +0.78  697 |   -5.13 1752 |  Canisius
1234  Melicia Nelson            =  +0.36       69  |   +0.30 1198 |   +0.06 1446 |   -0.68 1441 |  Southern Utah
1235  Raiane Dos Santos         =  +0.36      106  |   +0.21 1272 |   +0.15 1339 |   +5.66 1027 |  Stony Brook
1236  Anna Foley                =  +0.36       78  |   +0.44 1047 |   -0.08 1610 |   +1.58 1278 |  Villanova
1237  Amit Arieli               =  +0.36      122  |   +0.93  661 |   -0.58 2166 |   -4.55 1717 |  Campbell
1238  Angela Carroll            =  +0.36      123  |   +0.34 1155 |   +0.02 1511 |   +2.01 1247 |  Arkansas St.
1239  Sienna Papanastasiou-Thom =  +0.36      190  |   +1.16  543 |   -0.80 2374 |   +2.73 1202 |  Vermont
1240  Stephanie Okechukwu       =  +0.36      136  |   -0.73 2244 |   +1.08  468 |  +11.29  729 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Ni'Kiah Chesterfield      =  +0.35      119  |   +0.70  826 |   -0.35 1929 |   +2.03 1243 |  Marshall
1242  Nevaeh Lucious            =  +0.35      124  |   -0.33 1816 |   +0.68  793 |   +6.29  977 |  Missouri St.
1243  Joanie Quinn              =  +0.35      180  |   +0.51  975 |   -0.16 1705 |   -5.09 1750 |  La Salle
1244  Taliyah Parker            =  +0.35       89  |   -0.39 1865 |   +0.74  740 |   +6.45  968 |  Florida
1245  JaKayla Thompson          =  +0.35       82  |   -0.46 1948 |   +0.81  671 |   -3.19 1614 |  Liberty
1246  Eanae Dagons              =  +0.35      123  |   -0.26 1721 |   +0.60  872 |   +4.05 1121 |  Indiana St.
1247  Amelia Pfeiffer           =  +0.35       72  |   +0.26 1236 |   +0.08 1419 |   +0.65 1359 |  Tennessee Tech
1248  Rieyan DeSouze            =  +0.35      104  |   -0.01 1491 |   +0.35 1103 |  +15.51  565 |  Texas A&M
1249  Caitlin Staley            =  +0.34      102  |   +0.95  652 |   -0.60 2196 |  +25.79  279 |  Alabama
1250  Julia Leach               =  +0.34      148  |   -1.07 2520 |   +1.41  295 |   +3.41 1174 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kendal Brueggen           =  +0.34      112  |   +0.34 1150 |   -0.00 1533 |   +5.82 1012 |  Missouri St.
1252  Saniyah King              =  +0.34      133  |   -1.00 2478 |   +1.34  324 |   +2.48 1214 |  Seton Hall
1253  McKayla Hosley            =  +0.34      100  |   +0.55  945 |   -0.21 1761 |   -3.52 1632 |  Longwood
1254  Kayleigh Heckel           =  +0.34       84  |   -0.36 1845 |   +0.70  776 |   +2.52 1212 |  UConn
1255  Milana Nenadic            =  +0.34       88  |   +0.71  820 |   -0.37 1960 |   +0.96 1335 |  Seattle U
1256  Johlana Tatum             =  +0.34      100  |   -0.15 1624 |   +0.49  984 |   -4.45 1706 |  Grambling
1257  Maria Burliga             =  +0.34      152  |   -0.64 2152 |   +0.98  545 |   +8.29  872 |  San Francisco
1258  Rory Conboy               =  +0.34       72  |   -0.16 1625 |   +0.49  983 |   +1.12 1317 |  SIUE
1259  Amiyah Buchanan           =  +0.33      118  |   +0.99  627 |   -0.66 2254 |   -4.74 1727 |  Southern Ind.
1260  Tamia Watkins             =  +0.33      163  |   +0.52  966 |   -0.19 1730 |   +3.47 1166 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Haven Ford                =  +0.33      215  |   +1.58  340 |   -1.25 2689 |   +1.30 1304 |  Murray St.
1262  Nyla McFadden             =  +0.33      188  |   +0.29 1209 |   +0.03 1488 |   +7.31  921 |  UCF
1263  Luisa Vydrova             =  +0.33      129  |   -0.51 2003 |   +0.84  646 |   +4.23 1111 |  Yale
1264  Grace O'Sullivan          =  +0.32      207  |   +1.24  489 |   -0.92 2475 |   +3.45 1168 |  Princeton
1265  Jordyn Dyer               =  +0.32      130  |   -0.23 1693 |   +0.55  919 |  -10.22 2081 |  Pacific
1266  Madison Howard            =  +0.32      113  |   +0.02 1462 |   +0.30 1158 |   +8.96  843 |  Syracuse
1267  Jayla McClinton           =  +0.32       86  |   +0.61  887 |   -0.29 1862 |   -0.40 1417 |  SIUE
1268  Olivia Olson              =  +0.32      178  |   +0.18 1298 |   +0.14 1352 |   -1.26 1477 |  Marshall
1269  Peyton Bradley            =  +0.32      100  |   -0.13 1597 |   +0.45 1029 |   -2.65 1575 |  UAB
1270  Deja Evans                =  +0.32      107  |   +0.43 1058 |   -0.11 1643 |   +2.17 1236 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Cate MacDonald            =  +0.31      113  |   +0.23 1265 |   +0.09 1417 |   +5.01 1068 |  Dartmouth
1272  Elisa Mevius              =  +0.31      200  |   +0.45 1042 |   -0.14 1673 |   -5.01 1743 |  Green Bay
1273  Avery Mier                =  +0.31       77  |   -0.45 1939 |   +0.76  719 |   -2.42 1559 |  Central Ark.
1274  Justice Tramble           =  +0.31      138  |   +0.59  915 |   -0.28 1845 |   +1.08 1321 |  Northeastern
1275  Desrae Kyles              =  +0.31       86  |   -0.15 1617 |   +0.45 1022 |  +10.36  774 |  Ole Miss
1276  Jocelyne Grier            =  +0.30      245  |   +0.24 1246 |   +0.06 1449 |   +7.77  903 |  Boston College
1277  Marisa Chapman            =  +0.30      137  |   -0.36 1843 |   +0.67  806 |   +3.63 1154 |  Yale
1278  Jocelyn Schiller          =  +0.30      180  |   +0.21 1276 |   +0.09 1407 |   -4.40 1702 |  North Dakota St.
1279  Salma Khedr               =  +0.30      178  |   -0.81 2312 |   +1.10  450 |   +5.55 1034 |  UIC
1280  Sophie Sene               =  +0.30       91  |   -0.42 1904 |   +0.72  760 |   +7.54  910 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Asani Ceaser              =  +0.30      102  |   +0.13 1359 |   +0.17 1315 |   +4.80 1074 |  Harvard
1282  ZaRihanna Rudolph         =  +0.29      131  |   +1.03  607 |   -0.74 2321 |   -3.06 1606 |  Jacksonville
1283  Yaiza Paredes Diaz        =  +0.29       80  |   +0.96  644 |   -0.67 2263 |   +5.49 1037 |  Southern Ill.
1284  Johanna Flores            =  +0.29      151  |   +0.56  943 |   -0.26 1823 |   -4.08 1681 |  Iona
1285  Cha Gardner               =  +0.29       73  |   -0.19 1664 |   +0.49  987 |   -7.25 1895 |  SFA
1286  Kaitlyn Duhon             =  +0.29      161  |   +0.52  972 |   -0.23 1780 |   +9.14  833 |  Auburn
1287  Claudia Clement Marsan    =  +0.29       61  |   +0.23 1263 |   +0.06 1453 |   +0.05 1390 |  Marist
1288  Key Roseby                =  +0.29      241  |   +0.55  944 |   -0.27 1830 |   +6.82  944 |  UCF
1289  Abbey Vallance            =  +0.29       70  |   -1.04 2495 |   +1.32  341 |   +6.19  983 |  St. Thomas (MN)
1290  Drew Jordon               =  +0.29      106  |   -0.82 2335 |   +1.10  451 |   -2.38 1556 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Sarah Deng                =  +0.29      124  |   -0.65 2157 |   +0.93  571 |   +8.76  850 |  LMU (CA)
1292  Isabel Joao               =  +0.28      171  |   -0.43 1916 |   +0.71  763 |  +10.11  784 |  UTEP
1293  Makiah Asidanya           =  +0.28       64  |   -0.82 2333 |   +1.10  455 |   -5.01 1742 |  UC Irvine
1294  Maiesha Washington        =  +0.28      143  |   -0.35 1837 |   +0.64  839 |   +5.07 1062 |  Missouri St.
1295  Winner Bartholomew        =  +0.28      107  |   +0.31 1185 |   -0.03 1563 |   +7.47  913 |  Georgetown
1296  KaMyra Barber             =  +0.28      102  |   +0.27 1232 |   +0.01 1517 |   +7.24  924 |  North Texas
1297  Keira Hudson              =  +0.28      139  |   -0.68 2190 |   +0.95  556 |   -2.86 1591 |  USC Upstate
1298  Mahli Abdouch             =  +0.28      150  |   +0.87  695 |   -0.59 2186 |   +1.59 1275 |  South Dakota St.
1299  Mackenzie Pettinelli      =  +0.28      114  |   +0.54  950 |   -0.27 1832 |   +4.66 1083 |  St. Bonaventure
1300  Mackenzie Shivers         =  +0.28       82  |   +0.07 1422 |   +0.21 1271 |   +7.04  937 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Nasi Simmons              =  +0.27       81  |   -0.27 1736 |   +0.54  932 |   -5.28 1759 |  Columbia
1302  Dany Diaz                 =  +0.27      104  |   -0.38 1857 |   +0.65  820 |   -0.60 1433 |  Siena
1303  Gabby Scott               =  +0.27       68  |   +1.17  535 |   -0.90 2465 |   +6.90  941 |  UMBC
1304  Sierra Carson             =  +0.27      108  |   -0.83 2345 |   +1.10  454 |   +4.60 1088 |  Dartmouth
1305  Madison Austin            =  +0.27       86  |   +0.52  969 |   -0.25 1807 |  +12.12  683 |  Illinois St.
1306  Brooke McLeod             =  +0.27      123  |   -0.30 1780 |   +0.57  905 |   +3.70 1148 |  Dayton
1307  Erin Condron              =  +0.27      109  |   -0.34 1832 |   +0.61  868 |   -8.78 1985 |  UC San Diego
1308  Libby Hutton              =  +0.27      120  |   +0.88  690 |   -0.61 2204 |   +5.96 1002 |  Boise St.
1309  Georgi Buzzetti           =  +0.26       61  |   +0.85  713 |   -0.59 2178 |   -3.27 1617 |  North Florida
1310  Peyton Hoblock            =  +0.26       73  |   -0.05 1527 |   +0.31 1147 |   +6.10  987 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Lauryn Madsen             =  +0.26      110  |   -0.05 1537 |   +0.32 1140 |   -6.69 1861 |  UC Irvine
1312  Emma Zuniga               =  +0.26      159  |   +1.12  569 |   -0.87 2436 |   -6.53 1850 |  Portland St.
1313  Cate Carlson              =  +0.25      134  |   +0.45 1038 |   -0.19 1732 |   -7.35 1900 |  Radford
1314  Kaiya Rain Tucker         =  +0.25      233  |   +0.02 1469 |   +0.24 1232 |   -0.19 1406 |  Siena
1315  Kobi Barnes               =  +0.25      121  |   +1.21  503 |   -0.95 2500 |   +1.65 1272 |  West Ga.
1316  Jelena Bulajic            =  +0.25      238  |   +0.72  808 |   -0.47 2065 |   +5.36 1050 |  Purdue
1317  Carol Silva               =  +0.25      140  |   -0.06 1546 |   +0.31 1145 |  +10.82  749 |  Bowling Green
1318  Janie Bachmann            =  +0.25      192  |   -0.64 2155 |   +0.89  604 |   -4.65 1722 |  Holy Cross
1319  Ally Pape                 =  +0.25      107  |   -0.25 1711 |   +0.50  980 |   -2.83 1588 |  Cornell
1320  Miyah Brown               =  +0.25      210  |   +0.65  856 |   -0.40 1990 |   +5.80 1016 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Payton Dulin              =  +0.25      118  |   +0.14 1343 |   +0.11 1394 |   -2.88 1595 |  Quinnipiac
1322  Julia Coleman             =  +0.24      212  |   +1.16  540 |   -0.92 2481 |   +6.16  985 |  UIC
1323  Alexis Leyva              =  +0.24      200  |   +0.24 1248 |   -0.00 1530 |   -5.58 1787 |  Wichita St.
1324  Olivia Medford            =  +0.24      149  |   -0.34 1824 |   +0.58  901 |   -8.46 1967 |  Tarleton St.
1325  Ashlyn Rean               =  +0.24       98  |   +0.43 1066 |   -0.19 1729 |   +4.47 1100 |  Fresno St.
1326  Makayla Carter            =  +0.23       59  |   +0.11 1375 |   +0.12 1377 |  +18.72  468 |  Tulane
1327  Alden Yergey              =  +0.23       90  |   +0.47 1013 |   -0.24 1789 |   +7.34  920 |  UMBC
1328  Sania Richardson          =  +0.23      173  |   -0.58 2076 |   +0.81  675 |   +9.15  832 |  Auburn
1329  Caylee Simpson            =  +0.23      114  |   -0.59 2100 |   +0.82  656 |  -11.89 2167 |  Alabama St.
1330  Ashley Garner             =  +0.23      109  |   -0.68 2199 |   +0.91  593 |   -3.14 1612 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Izzy McPherson            =  +0.23      222  |   -0.27 1749 |   +0.50  975 |   +3.72 1147 |  Chattanooga
1332  Dorja Zaja                =  +0.23       74  |   -0.08 1562 |   +0.31 1153 |  +10.68  761 |  Wisconsin
1333  Jestiny Dixon             =  +0.22       98  |   -0.50 1986 |   +0.73  748 |  -20.48 2588 |  Southern U.
1334  Helena Keane              =  +0.22       93  |   +0.17 1308 |   +0.05 1470 |   +3.88 1135 |  Yale
1335  Ja'naya Meyers            =  +0.22      110  |   +0.14 1348 |   +0.08 1418 |  -18.48 2507 |  Morgan St.
1336  Reagan Hurst              =  +0.22       95  |   +0.60  905 |   -0.38 1969 |   +4.72 1079 |  Massachusetts
1337  Lexi Blue                 =  +0.22      214  |   +0.85  710 |   -0.63 2233 |   +2.99 1188 |  Northwestern
1338  MADDIE.LEACH              =  +0.21      118  |   -0.27 1732 |   +0.48  994 |   +7.10  933 |  James Madison
1339  Madeline Leach            =  +0.21       66  |   -0.51 1994 |   +0.72  751 |   +1.69 1269 |  James Madison
1340  Jocelyn Tate              =  +0.21       91  |   -0.29 1769 |   +0.51  968 |  -20.15 2571 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Brooke Winchester         =  +0.21       69  |   +0.50  982 |   -0.29 1864 |   -3.54 1633 |  North Florida
1342  Sydney Mobley             =  +0.21       97  |   +0.30 1200 |   -0.09 1621 |  +16.83  522 |  Ohio St.
1343  Caia Rose                 =  +0.21      139  |   -0.05 1533 |   +0.26 1205 |  +11.81  702 |  Wisconsin
1344  Marisa Frost              =  +0.21      186  |   +1.13  566 |   -0.92 2476 |   -5.28 1756 |  North Dakota St.
1345  Keandra Koorits           =  +0.21      113  |   +0.47 1010 |   -0.26 1828 |   -0.79 1450 |  Pepperdine
1346  Karolina Padilla          =  +0.21       78  |   -0.40 1888 |   +0.61  871 |  -15.15 2327 |  Denver
1347  Aimee Michel              =  +0.20      193  |   -0.05 1532 |   +0.26 1212 |   +2.23 1228 |  New Mexico St.
1348  Shay Ijiwoye              =  +0.20      250  |   +0.63  872 |   -0.43 2021 |   -2.59 1570 |  Stanford
1349  Kynnedi Davis             =  +0.20      140  |   +0.35 1149 |   -0.14 1683 |   +0.15 1384 |  Southern Ill.
1350  Alli Zajac                =  +0.20       76  |   +0.78  765 |   -0.58 2170 |  -15.35 2339 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Lizzie Holder             =  +0.20      115  |   +0.00 1484 |   +0.20 1282 |   -5.83 1805 |  Navy
1352  Maliyah Meeks             =  +0.19       94  |   -0.32 1806 |   +0.52  952 |   -8.33 1957 |  Troy
1353  Katie Reed                =  +0.19      113  |   +0.12 1366 |   +0.07 1435 |   +4.73 1078 |  Murray St.
1354  Amber Scalia              =  +0.19      138  |   -0.37 1853 |   +0.56  909 |  +12.52  676 |  Miami (OH)
1355  Millie Pearson            =  +0.19       71  |   +0.65  854 |   -0.46 2051 |  -13.54 2241 |  Morehead St.
1356  Aniya Palmer              =  +0.19       95  |   -0.86 2374 |   +1.05  498 |   -5.03 1745 |  Alabama A&M
1357  Maxine Sutisna            =  +0.19       76  |   +1.01  618 |   -0.82 2396 |   -2.15 1543 |  Cal St. Fullerton
1358  Izzy Adams                =  +0.18      164  |   -0.14 1609 |   +0.32 1133 |   +4.61 1087 |  Bryant
1359  Madisyn Jordan            =  +0.18       60  |   -0.53 2013 |   +0.71  765 |  +13.34  640 |  Wake Forest
1360  Oshauna Holland           =  +0.18      148  |   +1.18  524 |   -1.00 2532 |  +11.83  698 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Brooke Wilson             =  +0.18      134  |   -0.31 1797 |   +0.50  977 |   +5.92 1007 |  Army West Point
1362  Maya Linton               =  +0.18       78  |   +0.40 1095 |   -0.21 1759 |   +2.01 1248 |  UTSA
1363  JoJo Nworie               =  +0.18      121  |   -0.25 1715 |   +0.44 1038 |  -12.69 2195 |  Pacific
1364  Peris Smith               =  +0.18      100  |   -0.28 1757 |   +0.46 1011 |   -5.76 1802 |  Campbell
1365  Blayke Brackens           =  +0.18       95  |   -0.24 1704 |   +0.41 1056 |   -6.07 1826 |  East Texas A&M
1366  Ashlynn Brooke            =  +0.18       97  |   -0.67 2182 |   +0.84  641 |   -4.46 1707 |  NIU
1367  Giana Hoddinott           =  +0.17      150  |   -0.48 1962 |   +0.65  816 |   -1.23 1476 |  Rider
1368  Sophie Hawkinson          =  +0.17      161  |   +0.49  996 |   -0.32 1899 |   -5.43 1775 |  North Dakota St.
1369  Kiyoko Proctor            =  +0.17      183  |   +0.12 1368 |   +0.05 1466 |   -0.42 1419 |  SIUE
1370  Macayla Askew             =  +0.17       64  |   +0.89  682 |   -0.72 2307 |   +2.51 1213 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Francie Morris            =  +0.17      150  |   -0.62 2134 |   +0.79  688 |  -12.46 2183 |  Samford
1372  Brianna Byars             =  +0.17      218  |   +1.07  596 |   -0.90 2460 |   +4.03 1122 |  Georgetown
1373  Hailee Swain              =  +0.16      259  |   +0.38 1110 |   -0.22 1766 |   -3.08 1607 |  Stanford
1374  Sa'Mahn Johnson           =  +0.16      107  |   +0.64  862 |   -0.48 2070 |   -5.65 1793 |  NIU
1375  Laia Crespin Pastor       =  +0.16      135  |   +0.08 1412 |   +0.08 1422 |   +9.91  792 |  VCU
1376  Mary Copple               =  +0.16       72  |   -0.79 2294 |   +0.95  562 |   -5.37 1769 |  Canisius
1377  Keiara Curtis             =  +0.16      100  |   +0.28 1217 |   -0.13 1662 |   -2.46 1561 |  New Mexico
1378  Hayven Smith              =  +0.16       78  |   +0.83  726 |   -0.67 2270 |   -8.75 1983 |  Western Ky.
1379  Ava Raymond               =  +0.16      119  |   -0.13 1602 |   +0.29 1171 |   -0.37 1414 |  UT Arlington
1380  Jasmine Timmerson         =  +0.16      104  |   -0.47 1953 |   +0.62  858 |   +6.03  995 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Madison Carlton           =  +0.15      110  |   +0.35 1141 |   -0.20 1746 |  +16.43  535 |  Houston
1382  AVERY.HURST               =  +0.15      170  |   +0.68  839 |   -0.53 2122 |   -9.41 2018 |  Kansas City
1383  Trynce Taylor             =  +0.15      136  |   -0.86 2377 |   +1.02  529 |   +5.41 1044 |  James Madison
1384  Payton Rechlicz           =  +0.15      224  |   +0.17 1313 |   -0.02 1550 |   -1.63 1509 |  Milwaukee
1385  Takeira Ramey             =  +0.15       82  |   +0.04 1446 |   +0.10 1396 |   -1.75 1514 |  Loyola Maryland
1386  Aaliyah Blanchard         =  +0.14      196  |   -0.73 2246 |   +0.88  618 |   -4.46 1708 |  Middle Tenn.
1387  Lauren Gerken             =  +0.14      147  |   -0.02 1499 |   +0.16 1325 |  +10.82  751 |  Bowling Green
1388  Zoe Stewart               =  +0.14      261  |   +0.42 1070 |   -0.29 1853 |   -1.92 1524 |  Howard
1389  Jorynn Ross               =  +0.14       93  |   +0.14 1345 |   -0.00 1527 |  +16.00  549 |  Houston
1390  Antil Snoddy              =  +0.14       85  |   -0.32 1800 |   +0.45 1023 |   +6.76  947 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Aliyah Green              =  +0.14       63  |   -0.12 1596 |   +0.26 1203 |   -5.42 1773 |  North Dakota
1392  Talasia Thomas            =  +0.13      127  |   +0.50  988 |   -0.36 1948 |   -6.03 1821 |  Kansas City
1393  Chloe Dix                 =  +0.13       84  |   +0.01 1476 |   +0.12 1373 |   -8.53 1970 |  Columbia
1394  Ava Marr                  =  +0.13      108  |   +0.50  989 |   -0.36 1950 |   +3.42 1172 |  Fresno St.
1395  Madison Lepley            =  +0.13       98  |   -0.34 1820 |   +0.47 1005 |   -3.08 1609 |  Purdue Fort Wayne
1396  London Caldwell           =  +0.13       88  |   +0.50  986 |   -0.37 1954 |   -4.04 1677 |  Delaware
1397  Jessica Ajayi             =  +0.13      134  |   +0.50  983 |   -0.37 1956 |   +8.05  885 |  San Diego
1398  Hope Counts               =  +0.13      125  |   +0.03 1450 |   +0.10 1401 |   -7.04 1882 |  Lipscomb
1399  Brooke Walker             =  +0.13       68  |   -0.20 1671 |   +0.33 1128 |   +9.02  842 |  Colorado
1400  Lamiracle Lebon           =  +0.13       74  |   -0.06 1542 |   +0.19 1287 |  -13.01 2209 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  NaTallia Urlacher         =  +0.13      144  |   -0.80 2304 |   +0.93  578 |   -5.44 1776 |  Saint Mary's (CA)
1402  Aicha Bah                 =  +0.13      109  |   -0.21 1683 |   +0.34 1113 |   -5.67 1795 |  Washington St.
1403  Lilyana Fontcha           =  +0.13      117  |   -0.41 1891 |   +0.53  937 |   +1.56 1282 |  New Mexico St.
1404  Camila De Pool            =  +0.13       60  |   -0.63 2142 |   +0.76  717 |   -3.64 1640 |  Col. of Charleston
1405  Believe Tshibangu         =  +0.13      117  |   +0.31 1187 |   -0.18 1723 |  -11.57 2146 |  Eastern Mich.
1406  Molly Mescall             =  +0.12       92  |   -0.74 2255 |   +0.86  624 |   -4.83 1732 |  Canisius
1407  Breauna Ware              =  +0.12      160  |   -0.82 2339 |   +0.95  561 |  +11.26  731 |  Wake Forest
1408  Eleecia Carter            =  +0.12       90  |   +0.19 1288 |   -0.07 1597 |   -2.75 1584 |  UAB
1409  MG Talle                  =  +0.12      119  |   -0.68 2196 |   +0.80  679 |   +3.81 1139 |  Dayton
1410  Lauren Johnson            =  +0.12      111  |   -0.42 1905 |   +0.54  935 |   -5.35 1767 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Paula Lopez               =  +0.12      204  |   -0.10 1576 |   +0.22 1263 |   -3.80 1657 |  Detroit Mercy
1412  Mariyah Noel              =  +0.12       79  |   -0.76 2274 |   +0.88  612 |   -1.58 1508 |  Kansas
1413  Sydney-James Desroches    =  +0.11      147  |   -0.69 2215 |   +0.81  678 |   +6.82  945 |  ETSU
1414  Karma Wynn                =  +0.11       68  |   +0.14 1347 |   -0.03 1559 |  -11.23 2129 |  Northwestern St.
1415  Abby Jegede               =  +0.11      121  |   -0.70 2225 |   +0.81  676 |   -2.88 1594 |  Col. of Charleston
1416  Daisia Mitchell           =  +0.11      150  |   -0.28 1754 |   +0.39 1081 |   -0.62 1434 |  App State
1417  Ruke Ogbevire             =  +0.11       64  |   +0.35 1145 |   -0.24 1800 |   -1.35 1486 |  Sam Houston
1418  Julia Wilson              =  +0.10       85  |   +0.73  804 |   -0.62 2223 |   +3.76 1144 |  Gonzaga
1419  Anna Wypych               =  +0.10       70  |   -0.52 2007 |   +0.62  853 |  +18.87  465 |  Michigan St.
1420  Bailey Timmons            =  +0.10      146  |   -0.19 1657 |   +0.28 1177 |   +1.40 1292 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Anna Shreeve              =  +0.10       91  |   -0.69 2203 |   +0.78  700 |   -2.90 1597 |  Utah Valley
1422  Marta Fernandez           =  +0.09      105  |   +0.42 1072 |   -0.33 1908 |   +1.18 1313 |  Cincinnati
1423  Caitlin Frost             =  +0.09      125  |   -0.20 1678 |   +0.30 1165 |   +6.19  982 |  Stony Brook
1424  Stephie Salumu            =  +0.09      118  |   -0.64 2145 |   +0.73  747 |  -15.66 2354 |  Northwestern St.
1425  E'Zaria Adams             =  +0.09      116  |   +0.36 1137 |   -0.27 1831 |   -1.67 1512 |  IU Indy
1426  Ines Noguero              =  +0.09      128  |   +0.44 1048 |   -0.35 1937 |   +7.96  891 |  Georgia Tech
1427  Savannah Stricker         =  +0.09      111  |   -0.05 1524 |   +0.14 1358 |   -1.86 1518 |  New Mexico
1428  Kennedy Lee               =  +0.09      101  |   -0.50 1977 |   +0.58  894 |   +5.77 1018 |  San Diego St.
1429  Shanaii Gamble            =  +0.09      117  |   -0.56 2065 |   +0.65  824 |  -10.93 2113 |  Coppin St.
1430  Jalyn Brown               =  +0.08      145  |   +1.21  500 |   -1.13 2613 |   -2.75 1583 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Tessa Grady               =  +0.08      143  |   +1.25  486 |   -1.16 2633 |   -8.16 1947 |  Coastal Carolina
1432  Makenzie Luehring         =  +0.08      163  |   +0.90  678 |   -0.82 2392 |   -9.83 2046 |  Oakland
1433  Elle Blatchford           =  +0.08      113  |   +0.61  897 |   -0.53 2124 |   -3.81 1659 |  North Florida
1434  Jasmine Mckay             =  +0.08      125  |   -0.69 2201 |   +0.76  714 |  -13.05 2213 |  New Haven
1435  Zeryhia Aokuso            =  +0.08      170  |   +0.19 1289 |   -0.12 1647 |   +2.32 1225 |  Gonzaga
1436  Dakota Nap                =  +0.08       85  |   -0.06 1545 |   +0.14 1354 |   +3.80 1140 |  Weber St.
1437  Jayla Williams            =  +0.08       79  |   -0.99 2464 |   +1.06  483 |   +1.46 1287 |  Creighton
1438  Macie Taylor              =  +0.07      213  |   +0.45 1035 |   -0.37 1965 |   -1.49 1495 |  Cleveland St.
1439  Savannah White            =  +0.07      149  |   -0.05 1531 |   +0.12 1379 |   -5.89 1809 |  Penn St.
1440  Angelica Velez            =  +0.07      109  |   +0.61  891 |   -0.54 2137 |   +9.73  806 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jaeda Murphy              =  +0.07      186  |   +0.15 1330 |   -0.08 1615 |   -1.31 1482 |  Milwaukee
1442  Shay Shippen              =  +0.07       85  |   +0.60  901 |   -0.54 2130 |  -12.28 2175 |  Montana
1443  Destiny Macharia          =  +0.07       85  |   +0.37 1118 |   -0.31 1882 |  +18.37  485 |  Butler
1444  Valerie Norwood           =  +0.07       87  |   -0.30 1774 |   +0.36 1097 |   -2.83 1590 |  New Mexico
1445  Whitney Stafford          =  +0.06      150  |   +0.01 1474 |   +0.05 1463 |   -5.32 1764 |  Kent St.
1446  Ava Uhrich                =  +0.06      145  |   +0.18 1304 |   -0.11 1645 |   -3.59 1636 |  Southern Utah
1447  Alyssa Koerkenmeier       =  +0.06      168  |   -0.48 1965 |   +0.54  927 |   +1.69 1268 |  Saint Louis
1448  Alyvia McCorkle           =  +0.06      123  |   +0.09 1399 |   -0.03 1562 |  +16.27  541 |  Houston
1449  Zoli Khalil               =  +0.06      159  |   -0.32 1801 |   +0.38 1086 |   -4.55 1716 |  Towson
1450  Chauncey Andersen         =  +0.06      108  |   -0.22 1684 |   +0.27 1189 |   +3.75 1146 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Seleh Harmon              =  +0.06      154  |   +0.47 1017 |   -0.41 2000 |   -0.71 1445 |  Pepperdine
1452  Rylie Hite                =  +0.05       90  |   +0.67  844 |   -0.62 2215 |   -6.19 1833 |  East Carolina
1453  Alena Fusetti             =  +0.05      143  |   -0.06 1540 |   +0.11 1395 |   -5.44 1777 |  Mercyhurst
1454  Clara Koulibaly           =  +0.05       92  |   +0.72  809 |   -0.67 2269 |   -5.64 1792 |  Wichita St.
1455  Denver Carlton            =  +0.04      113  |   -0.11 1589 |   +0.15 1335 |   -1.30 1481 |  William & Mary
1456  Madyson Elliott           =  +0.04       66  |   +0.06 1429 |   -0.02 1547 |   -4.27 1692 |  Kennesaw St.
1457  Mackenzie Chatfield       =  +0.04      188  |   +0.87  698 |   -0.83 2401 |   -5.95 1816 |  Washington St.
1458  Sophi Hutchison           =  +0.04       78  |   -1.00 2473 |   +1.04  507 |   -3.10 1610 |  La Salle
1459  Elli Guiney               =  +0.04      205  |   -0.81 2321 |   +0.85  632 |   -1.40 1491 |  Pepperdine
1460  Noa Lopez Tallon          =  +0.04      139  |   +0.43 1064 |   -0.39 1980 |   -4.57 1719 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Zamyra Goode              =  +0.03       60  |   +0.56  942 |   -0.52 2116 |   -6.02 1820 |  North Ala.
1462  Kenleigh Woods            =  +0.03      208  |   -0.88 2395 |   +0.92  587 |   +4.58 1090 |  Eastern Ky.
1463  Alanna Tatum              =  +0.03       84  |   -0.69 2202 |   +0.72  756 |   +4.01 1125 |  ETSU
1464  Avery Sussex              =  +0.03      198  |   +0.36 1126 |   -0.33 1913 |   -2.86 1592 |  UC Davis
1465  Karrington Asp            =  +0.03      175  |   +0.12 1372 |   -0.08 1619 |   -5.86 1807 |  North Dakota St.
1466  Mahogany Chandler-Roberts =  +0.03      308  |   +0.84  721 |   -0.81 2380 |   +5.06 1064 |  UCF
1467  Xai Whitfield             =  +0.03      147  |   -0.82 2336 |   +0.85  637 |   -6.56 1851 |  Middle Tenn.
1468  Silvia Gonzalez           =  +0.03      157  |   +0.45 1037 |   -0.42 2012 |   -0.11 1404 |  Cleveland St.
1469  Maria Mejia               =  +0.02       66  |   +0.28 1223 |   -0.25 1812 |  -10.38 2086 |  UC Riverside
1470  Terrayah McCoy            =  +0.02      146  |   +1.23  494 |   -1.21 2664 |   -7.94 1933 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  D'Myjah Bolds             =  +0.02      193  |   +0.34 1158 |   -0.32 1897 |   +1.47 1286 |  Saint Louis
1472  Grace Minihane            =  +0.02       70  |   +0.16 1320 |   -0.14 1681 |   -6.71 1865 |  Navy
1473  Xamiya Walton             =  +0.02       95  |   +0.09 1400 |   -0.07 1599 |   +2.22 1229 |  Northwestern
1474  Elizaveta Filchagina      =  +0.02       65  |   +0.88  686 |   -0.87 2432 |   -6.09 1830 |  Washington St.
1475  Bella Hasan               =  +0.01       62  |   +0.19 1296 |   -0.18 1713 |   -5.63 1791 |  Southern Utah
1476  Joniyah Bland-Fitzpatrick =  +0.01      105  |   -0.23 1700 |   +0.24 1229 |  +11.13  736 |  Bowling Green
1477  Jasmine Jordan            =  +0.01       58  |   +0.43 1062 |   -0.42 2015 |   -0.71 1444 |  Arkansas St.
1478  Tabi Clark                =  +0.01       77  |   -1.21 2618 |   +1.22  385 |   -3.29 1619 |  Utah Valley
1479  Jing Xuan Zheng           =  +0.01      183  |   -0.52 2008 |   +0.53  944 |   -4.94 1739 |  Tennessee St.
1480  Megan Hollingsworth       =  +0.01      176  |   -0.29 1770 |   +0.30 1163 |   +6.26  979 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Camryn O'Neil             =  +0.01      126  |   -0.16 1629 |   +0.17 1318 |  -12.32 2179 |  Jackson St.
1482  Milly Sharp               =  +0.00       77  |   +0.47 1016 |   -0.46 2057 |   +6.76  949 |  Boise St.
1483  Maayan Cohen              =  +0.00      113  |   -0.34 1826 |   +0.34 1116 |   -2.89 1596 |  Middle Tenn.
1484  Taliah Cornish            =  -0.00       64  |   -0.18 1645 |   +0.18 1303 |   +1.17 1314 |  Charlotte
1485  Jala Wilson               =  -0.00      129  |   -0.65 2161 |   +0.65  823 |   +0.05 1391 |  Mercer
1486  Milagros Morell           =  -0.00      127  |   +0.40 1096 |   -0.40 1987 |   -8.24 1952 |  Oakland
1487  Sam Wills                 =  -0.00       95  |   +0.15 1332 |   -0.15 1694 |   +0.98 1333 |  Harvard
1488  Kodee Williams-Sefo       =  -0.01      120  |   -0.41 1903 |   +0.41 1061 |   +2.67 1206 |  Xavier
1489  Yanniah Boyd              =  -0.01      247  |   +0.88  685 |   -0.89 2458 |   -2.31 1548 |  Binghamton
1490  Mary-Kate Tshibuabua      =  -0.01      187  |   +0.20 1284 |   -0.21 1758 |   +0.95 1339 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Evelyn Martyn             =  -0.02       67  |   +0.62  885 |   -0.63 2230 |   -4.21 1688 |  Pepperdine
1492  Inés Sotelo Míguez        =  -0.02      222  |   +0.06 1432 |   -0.07 1601 |   -4.15 1684 |  Stanford
1493  Sydney White              =  -0.02      133  |   -0.13 1599 |   +0.11 1386 |   +1.79 1259 |  Weber St.
1494  Deborah Orianegbena       =  -0.02      151  |   +0.57  932 |   -0.59 2180 |   -5.91 1812 |  South Alabama
1495  Jacklynn Hosier           =  -0.02      202  |   +1.48  376 |   -1.50 2785 |   +1.98 1251 |  Vermont
1496  Bolanle Yussuf            =  -0.02       99  |   -0.31 1785 |   +0.29 1174 |  +14.98  585 |  BYU
1497  Skyler Walker             =  -0.02       96  |   -0.95 2445 |   +0.93  573 |  -11.35 2136 |  Stonehill
1498  Micah O'Dell              =  -0.02      196  |   -1.09 2540 |   +1.07  476 |   -1.14 1471 |  Mercer
1499  Gia Vukona                =  -0.02       73  |   -0.50 1979 |   +0.48  996 |   -4.42 1705 |  Idaho St.
1500  Jade Clack                =  -0.02      143  |   -0.25 1716 |   +0.23 1243 |  +13.47  634 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Mackenzie Blackford       =  -0.03      167  |   -0.47 1955 |   +0.44 1039 |   +1.32 1303 |  Robert Morris
1502  Ava Andrews               =  -0.03      143  |   +0.58  919 |   -0.61 2213 |   -5.05 1747 |  Delaware
1503  Deena Holmes              =  -0.03       59  |   +0.24 1250 |   -0.28 1841 |  -24.63 2721 |  Southeastern La.
1504  Keiara Gregory            =  -0.04      102  |   -1.13 2568 |   +1.09  459 |   -1.74 1513 |  Bethune-Cookman
1505  Channing Williams         =  -0.04      106  |   -0.35 1839 |   +0.32 1142 |  -17.08 2436 |  Delaware St.
1506  Ava Markowski             =  -0.04      100  |   -0.34 1827 |   +0.30 1159 |   -3.80 1656 |  Omaha
1507  Emma Blair                =  -0.04      117  |   -0.27 1742 |   +0.23 1239 |   -3.99 1672 |  USC Upstate
1508  Amy Jakpa                 =  -0.04       68  |   -0.85 2362 |   +0.81  672 |   +3.51 1162 |  UNC Greensboro
1509  Saniya Jackson            =  -0.04      153  |   +0.91  674 |   -0.95 2498 |  -13.72 2255 |  Troy
1510  LaReesha Cawthorn         =  -0.04      130  |   +0.31 1188 |   -0.35 1933 |  -10.15 2076 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Bailey Flavell            =  -0.04      218  |   -0.24 1705 |   +0.20 1278 |   -6.63 1856 |  Hawaii
1512  Tyler Edwards             =  -0.04      122  |   +0.24 1251 |   -0.28 1852 |   +0.00 1398 |  Loyola Maryland
1513  Avery Wagner              =  -0.05      136  |   +0.09 1395 |   -0.14 1677 |   -2.29 1547 |  Purdue Fort Wayne
1514  Cherie Spencer            =  -0.05      123  |   -0.16 1627 |   +0.11 1388 |   +6.09  988 |  North Texas
1515  Samantha Serrano          =  -0.05      113  |   -0.53 2017 |   +0.48  990 |   -9.16 2007 |  East Texas A&M
1516  Carla Viegas              =  -0.05      228  |   +0.23 1267 |   -0.28 1844 |   +2.75 1201 |  Duquesne
1517  Madison Davis             =  -0.05      150  |   -0.18 1655 |   +0.13 1365 |   +0.74 1353 |  Western Ill.
1518  Norah Gessert             =  -0.05      113  |   -0.20 1668 |   +0.14 1345 |   +1.57 1281 |  Creighton
1519  Summer Yancy              =  -0.06      186  |   -0.38 1862 |   +0.33 1130 |   -0.24 1409 |  George Mason
1520  Joy Madison-Key           =  -0.06      158  |   -0.49 1974 |   +0.44 1036 |   +8.28  873 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Promise Njoku             =  -0.06       83  |   -1.12 2558 |   +1.07  480 |   +4.37 1106 |  UNCW
1522  Averi Aaron               =  -0.06      182  |   -0.14 1608 |   +0.08 1423 |   +5.07 1061 |  Purdue
1523  Ilse de Vries             =  -0.06       76  |   -0.06 1538 |   -0.00 1529 |   -4.64 1721 |  Stanford
1524  Nya Burns                 =  -0.06      114  |   -0.60 2111 |   +0.54  926 |   -3.87 1663 |  UAB
1525  Chloe Escanillas          =  -0.06      116  |   +0.32 1174 |   -0.38 1974 |   -4.92 1737 |  Marist
1526  Adama Badjie Coly         =  -0.06       62  |   -0.86 2371 |   +0.80  686 |  -11.11 2122 |  FIU
1527  Liz Freihofer             =  -0.06      240  |   -0.81 2327 |   +0.75  723 |   +4.49 1097 |  Eastern Ky.
1528  Skylie Barker             =  -0.06       82  |   +0.80  752 |   -0.86 2429 |   -3.45 1628 |  Idaho St.
1529  Julianna Almeida          =  -0.06      183  |   +0.97  637 |   -1.04 2553 |   -5.89 1810 |  Navy
1530  Sophia Mindermann         =  -0.06      128  |   -0.29 1767 |   +0.23 1250 |  -12.98 2206 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Addison Godby             =  -0.06      152  |   -0.59 2097 |   +0.53  946 |  -13.46 2235 |  Stetson
1532  Ashlynn Chlarson          =  -0.06       86  |   +0.30 1194 |   -0.37 1958 |   +1.35 1299 |  Grand Canyon
1533  Kyra Bruyndoncx           =  -0.07      183  |   +0.37 1122 |   -0.43 2028 |   +0.08 1387 |  Davidson
1534  Destini Craig             =  -0.07      171  |   +1.07  595 |   -1.14 2619 |   +0.02 1395 |  IU Indy
1535  Micaela Carter            =  -0.07      237  |   +0.50  990 |   -0.57 2157 |   -6.75 1869 |  Kansas City
1536  Rita Nazario              =  -0.07       82  |   +0.48 1004 |   -0.55 2145 |   -6.36 1842 |  CSUN
1537  Mearah Whitehead          =  -0.07      182  |   +0.43 1067 |   -0.50 2087 |   -9.04 1999 |  Wofford
1538  Ramiah Augurson           =  -0.08      137  |   -0.59 2095 |   +0.51  955 |   +5.73 1019 |  Southern Miss.
1539  Beautiful Waheed          =  -0.08      130  |   -0.69 2209 |   +0.61  867 |  +10.42  772 |  Arkansas
1540  Diamond Watters           =  -0.08      107  |   +0.12 1373 |   -0.19 1737 |   -4.17 1687 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Aryelle Stevens           =  -0.08      120  |   +0.72  807 |   -0.80 2369 |   -7.29 1899 |  Georgia St.
1542  Rylie Whitehair           =  -0.08       84  |   +0.61  896 |   -0.69 2285 |  -11.06 2118 |  UTRGV
1543  Kailah Correa             =  -0.08       81  |   -0.39 1870 |   +0.31 1151 |   +2.77 1200 |  Monmouth
1544  Brynn Lusby               =  -0.08       74  |   +0.11 1381 |   -0.19 1738 |  -12.37 2182 |  North Ala.
1545  Avery Gordon              =  -0.09      128  |   +0.41 1088 |   -0.49 2080 |   +4.06 1119 |  Purdue
1546  Shariah Gailes            =  -0.09      137  |   +1.36  433 |   -1.45 2768 |   -7.58 1912 |  Canisius
1547  Paris Santacaterina       =  -0.09       90  |   -0.72 2237 |   +0.62  854 |   -4.29 1694 |  Central Ark.
1548  Charlotte Tuhy            =  -0.09      108  |   +0.13 1352 |   -0.23 1777 |   -3.18 1613 |  Stanford
1549  Sophia Askew-Goncalves    =  -0.09       81  |   -0.30 1779 |   +0.21 1270 |  -11.37 2138 |  Grambling
1550  Emma Briggs               =  -0.09      144  |   -0.43 1918 |   +0.34 1123 |   +3.84 1137 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Amor Harris               =  -0.10      119  |   +0.27 1231 |   -0.37 1953 |   +0.34 1375 |  George Washington
1552  Chania Price              =  -0.10      127  |   +0.34 1159 |   -0.43 2023 |   +4.97 1070 |  North Texas
1553  Inieye Oruh               =  -0.10       74  |   -0.27 1740 |   +0.17 1309 |   -1.56 1504 |  Seton Hall
1554  D'Asia Thomas-Harris      =  -0.10      167  |   -0.01 1495 |   -0.08 1616 |  +10.70  760 |  Arkansas
1555  Clearia Peterson          =  -0.10       73  |   -0.88 2394 |   +0.78  699 |   +1.22 1311 |  Austin Peay
1556  Keyarah Rainey            =  -0.10       60  |   +0.19 1285 |   -0.30 1872 |   -3.55 1635 |  Towson
1557  Monica Williams           =  -0.10      107  |   -1.39 2723 |   +1.29  353 |   +0.37 1372 |  Ohio
1558  Harmonie Ware             =  -0.10       95  |   -0.35 1833 |   +0.24 1226 |  +10.00  789 |  Georgia
1559  Reese Zemitis             =  -0.11      207  |   +0.31 1190 |   -0.41 2004 |   -0.52 1427 |  Bucknell
1560  Linda Amaning             =  -0.11       80  |   -0.08 1563 |   -0.02 1555 |   -2.65 1576 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Rania Curry               =  -0.11       71  |   -0.54 2028 |   +0.43 1044 |  -12.17 2171 |  N.C. A&T
1562  Kaleigh Heywood           =  -0.11       78  |   -0.00 1486 |   -0.11 1636 |  -14.81 2312 |  Alabama St.
1563  Madison Eddings           =  -0.11       96  |   -0.16 1628 |   +0.05 1472 |  -11.99 2170 |  Jackson St.
1564  Mya Wardle                =  -0.11      208  |   -0.50 1988 |   +0.39 1077 |   -5.93 1815 |  Bradley
1565  Ella Wickstrom            =  -0.12      121  |   +0.28 1219 |   -0.40 1986 |   -2.71 1579 |  Buffalo
1566  Leyocha Marigney          =  -0.12       83  |   -0.79 2301 |   +0.68  798 |   -6.86 1873 |  Marshall
1567  Katie Criswell            =  -0.12      151  |   +0.29 1206 |   -0.41 2002 |   -9.59 2029 |  Belmont
1568  Kylie Diaz                =  -0.12       97  |   +0.08 1407 |   -0.20 1742 |   -1.51 1502 |  UMass Lowell
1569  London Harvey             =  -0.12       98  |   -0.53 2014 |   +0.41 1059 |   -5.77 1803 |  Longwood
1570  Morgan Matthews           =  -0.12      166  |   -0.10 1582 |   -0.02 1549 |   -1.12 1469 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Aniya Hubbard             =  -0.12      161  |   +0.50  985 |   -0.62 2219 |  -11.71 2158 |  Troy
1572  Kiarra McElrath           =  -0.12      174  |   -1.07 2514 |   +0.94  565 |  -10.04 2068 |  Hampton
1573  Sophia Rampulla           =  -0.13       74  |   +0.38 1115 |   -0.50 2092 |   -3.35 1624 |  Milwaukee
1574  Izzy Pugh                 =  -0.13      160  |   +0.69  834 |   -0.82 2393 |   -2.52 1566 |  Milwaukee
1575  Molly Joyce               =  -0.13      154  |   -0.27 1745 |   +0.14 1349 |   +6.70  955 |  South Dakota
1576  Mya Moore                 =  -0.13       77  |   -0.79 2295 |   +0.66  814 |   +1.69 1267 |  Xavier
1577  Juju Leroux               =  -0.14      138  |   -1.19 2603 |   +1.05  497 |   -9.38 2016 |  Fla. Atlantic
1578  Logan Luebbers Palmer     =  -0.14      104  |   -0.53 2019 |   +0.40 1072 |  -10.01 2064 |  Radford
1579  Angeliki Ziaka            =  -0.14      181  |   -0.31 1793 |   +0.18 1302 |   -3.33 1623 |  UC Davis
1580  Emily Monson              =  -0.14      106  |   +0.19 1293 |   -0.33 1905 |   -1.10 1467 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Ariella Henigan           =  -0.14      216  |   -0.34 1828 |   +0.20 1279 |   -3.32 1622 |  Howard
1582  Mylea Monahan             =  -0.14      161  |   -0.20 1670 |   +0.06 1457 |   -3.43 1627 |  Drake
1583  Maya Aguilar              =  -0.15       71  |   -0.31 1787 |   +0.16 1321 |  -13.35 2230 |  Mercyhurst
1584  Stacy Chovino             =  -0.15      171  |   -0.31 1796 |   +0.17 1319 |   +1.54 1283 |  New Mexico St.
1585  Emerie Bohanon            =  -0.15       58  |   +0.37 1119 |   -0.52 2117 |   +0.04 1392 |  Central Ark.
1586  Vivian Onugha             =  -0.15      101  |   -0.43 1915 |   +0.27 1186 |   -9.10 2003 |  Fla. Atlantic
1587  Alisha Murray             =  -0.16      100  |   -0.89 2406 |   +0.74  737 |   -7.75 1922 |  Alabama A&M
1588  Olivia Rodrigues          =  -0.16      118  |   -0.65 2169 |   +0.50  978 |   -1.99 1528 |  Providence
1589  Aliyah Duval              =  -0.16      111  |   +0.13 1357 |   -0.29 1863 |  -15.87 2371 |  Oral Roberts
1590  Timberlynn Yeast          =  -0.16      102  |   +0.60  903 |   -0.76 2337 |   +2.33 1224 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Ke'iara Odume             =  -0.16       61  |   -1.01 2484 |   +0.85  631 |   -1.98 1526 |  Yale
1592  Anja Ekstrom              =  -0.16       80  |   +1.01  617 |   -1.18 2646 |  -14.75 2308 |  McNeese
1593  Brynn Smith               =  -0.16       62  |   -0.56 2053 |   +0.39 1076 |   +1.40 1294 |  Portland
1594  Ashleigh Connor           =  -0.17      170  |   +0.08 1413 |   -0.24 1797 |  +12.79  662 |  Iowa St.
1595  Meghan Murray             =  -0.17      134  |   +0.37 1121 |   -0.54 2128 |   +4.21 1112 |  Robert Morris
1596  Sarah Miller              =  -0.17       74  |   -0.26 1718 |   +0.09 1413 |   -9.63 2032 |  UC Irvine
1597  Destiny Whitaker          =  -0.17       60  |   -0.35 1840 |   +0.19 1290 |   -9.68 2037 |  UIW
1598  Nia Coleman               =  -0.17      135  |   +0.31 1182 |   -0.49 2072 |  -10.09 2072 |  West Florida
1599  Ciniya Moore              =  -0.17      116  |   +0.33 1169 |   -0.50 2090 |   +1.38 1296 |  Yale
1600  Sophia LeGoullon          =  -0.17       63  |   -0.58 2075 |   +0.40 1068 |   -4.03 1674 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Olivia Austin             =  -0.18      104  |   -1.42 2734 |   +1.25  370 |   +2.21 1232 |  Dartmouth
1602  Olivia Schmitt            =  -0.18       71  |   -0.29 1773 |   +0.11 1383 |   +9.87  793 |  Syracuse
1603  Nicole Torresani          =  -0.18      153  |   -0.07 1550 |   -0.11 1639 |   +9.75  804 |  VCU
1604  Olivia Fleming            =  -0.18      164  |   -0.58 2091 |   +0.40 1063 |   -3.29 1621 |  Lehigh
1605  Elise Hill                =  -0.18      114  |   -0.44 1928 |   +0.26 1197 |   +5.37 1048 |  SMU
1606  Jordan Jones              =  -0.18      144  |   -0.41 1897 |   +0.23 1245 |   +5.98 1000 |  Florida
1607  Kate Schat                =  -0.18      125  |   -0.31 1786 |   +0.13 1372 |   +1.71 1266 |  Santa Clara
1608  Ana Pinheiro              =  -0.18       88  |   +0.20 1282 |   -0.38 1973 |   -0.91 1457 |  Idaho
1609  Kasey Bretones            =  -0.18      173  |   +0.53  962 |   -0.71 2302 |   -5.73 1799 |  Marist
1610  Olivia Owens              =  -0.18      114  |   +0.10 1387 |   -0.29 1858 |   +4.20 1115 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Eunicia Salgado           =  -0.19      193  |   +0.45 1031 |   -0.64 2240 |   +6.74  952 |  Boston College
1612  Emma Najjuma              =  -0.19      105  |   -0.57 2070 |   +0.37 1090 |   +1.33 1302 |  Santa Clara
1613  Allie Sykes               =  -0.19       71  |   -0.15 1618 |   -0.05 1578 |  -15.13 2326 |  Morehead St.
1614  Alice Veilleux            =  -0.20      181  |   +0.94  654 |   -1.14 2622 |   -7.09 1884 |  Bradley
1615  Ayla Habbal               =  -0.20       59  |   +0.63  873 |   -0.83 2399 |   -1.44 1493 |  George Washington
1616  Rissi Smith               =  -0.20       79  |   +0.42 1074 |   -0.62 2214 |  -13.66 2250 |  Stonehill
1617  Julia Hall                =  -0.20      173  |   +0.60  902 |   -0.80 2365 |   -2.08 1537 |  IU Indy
1618  Paula Pique               =  -0.20      232  |   -0.50 1978 |   +0.30 1166 |   -1.48 1494 |  Cleveland St.
1619  Emma Lizotte              =  -0.20       76  |   -0.55 2045 |   +0.35 1106 |   -4.85 1734 |  Holy Cross
1620  Kloe Froebe               =  -0.20      206  |   +0.75  785 |   -0.95 2502 |   +6.37  973 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Madilyn Dogs              =  -0.20      147  |   -1.12 2556 |   +0.92  586 |   +2.02 1245 |  NJIT
1622  Gina Nikola Pirjak        =  -0.20       92  |   -0.75 2267 |   +0.55  923 |  +11.83  699 |  Tulsa
1623  Nina Horvath              =  -0.21       75  |   -0.51 2002 |   +0.31 1150 |   -6.46 1847 |  East Texas A&M
1624  Destiny Thomas            =  -0.21       82  |   +0.77  775 |   -0.97 2509 |   -1.49 1497 |  Murray St.
1625  Kayla Stidham             =  -0.21       75  |   -0.25 1712 |   +0.04 1479 |   +9.32  822 |  Bowling Green
1626  Olivia Shaughnessy        =  -0.21       77  |   -0.61 2120 |   +0.40 1065 |   +1.93 1254 |  Loyola Maryland
1627  Erin Rodgers              =  -0.22       62  |   -0.09 1572 |   -0.13 1665 |  -11.94 2169 |  Fla. Atlantic
1628  Molly Ladwig              =  -0.22       77  |   +0.14 1344 |   -0.36 1943 |   -2.61 1572 |  Arizona
1629  Tish Blackwood            =  -0.22       60  |   -0.36 1844 |   +0.14 1346 |   -2.00 1530 |  Austin Peay
1630  Sahnya Jah                =  -0.23      125  |   -0.40 1878 |   +0.17 1312 |   -0.63 1437 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Delaney Arredondo         =  -0.23       62  |   -0.50 1984 |   +0.27 1187 |   -7.87 1927 |  Nevada
1632  Sa'lah Hemingway          =  -0.23      120  |   +0.58  922 |   -0.81 2379 |   -3.71 1645 |  Howard
1633  Isabella Miljkovic        =  -0.23       72  |   -0.53 2020 |   +0.30 1157 |   +0.86 1344 |  Western Mich.
1634  Maria Stefancova          =  -0.23       77  |   -1.07 2515 |   +0.84  652 |  -17.52 2459 |  North Ala.
1635  Rayne Wright              =  -0.24      106  |   +1.36  431 |   -1.59 2811 |   +4.01 1124 |  Richmond
1636  Lizzy Gruber              =  -0.24      159  |   +1.03  608 |   -1.26 2698 |   +2.01 1246 |  Maine
1637  Makayla Johnson           =  -0.24      215  |   -0.91 2415 |   +0.68  797 |   -0.38 1415 |  George Mason
1638  Cameron McNamara          =  -0.24      167  |   -0.27 1741 |   +0.03 1493 |   +2.52 1211 |  Bryant
1639  Cece McNair               =  -0.24       94  |   -0.35 1836 |   +0.11 1390 |   -3.81 1660 |  Milwaukee
1640  Jarahle Daniels           =  -0.24      154  |   -0.32 1802 |   +0.08 1426 |   -3.47 1630 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Aubrey Hishaw             =  -0.24      137  |   +0.01 1477 |   -0.25 1808 |  -13.53 2240 |  Oral Roberts
1642  Grace O'Gara              =  -0.24      197  |   +0.54  956 |   -0.78 2349 |   +0.95 1340 |  West Ga.
1643  Neenah George             =  -0.24      141  |   +0.41 1078 |   -0.66 2253 |   -7.28 1897 |  Northern Colo.
1644  Ava Persichetti           =  -0.25      209  |   +1.18  523 |   -1.43 2756 |   +5.53 1035 |  Richmond
1645  Anna Gooden               =  -0.25      145  |   +0.12 1369 |   -0.36 1952 |   +2.81 1199 |  Kansas
1646  Paris Lauro               =  -0.25       79  |   +0.64  868 |   -0.88 2448 |   +0.01 1396 |  Weber St.
1647  Nika Lokica               =  -0.25      159  |   +0.43 1061 |   -0.68 2272 |   -4.03 1676 |  Purdue Fort Wayne
1648  Grace Knutson             =  -0.25       67  |   -0.27 1737 |   +0.02 1504 |   -4.71 1725 |  Drake
1649  Tegan Young               =  -0.25      122  |   -0.06 1548 |   -0.18 1719 |   -3.66 1642 |  UC Davis
1650  Ryann Jennings            =  -0.25      180  |   +0.09 1396 |   -0.35 1930 |   -2.51 1564 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Alaina Dadzie             =  -0.25       65  |   +0.96  646 |   -1.21 2666 |   -1.93 1525 |  Bucknell
1652  Genesis Harris            =  -0.25      103  |   -0.87 2386 |   +0.62  859 |   -4.16 1685 |  Tennessee St.
1653  Kirsten Lewis-Williams    =  -0.25      208  |   -0.65 2167 |   +0.40 1069 |   +4.06 1120 |  Eastern Ky.
1654  Yahmani McKayle           =  -0.25      194  |   -0.48 1963 |   +0.23 1248 |   +0.67 1358 |  Massachusetts
1655  Dominique Nesland         =  -0.25      107  |   +0.62  879 |   -0.87 2439 |  -14.15 2277 |  Montana
1656  Alexa Washington          =  -0.25      116  |   -0.35 1835 |   +0.09 1405 |   -5.31 1762 |  North Florida
1657  Audreonia Benson          =  -0.26      118  |   -1.48 2757 |   +1.23  380 |   -1.42 1492 |  Arkansas St.
1658  Gabby Reynolds            =  -0.26      193  |   +0.42 1071 |   -0.68 2274 |   +0.21 1381 |  George Washington
1659  Keileen Thompson-Edwards  =  -0.26       71  |   -0.77 2278 |   +0.51  954 |  -23.74 2698 |  N.C. Central
1660  AJ Mannering              =  -0.26       60  |   -0.30 1776 |   +0.04 1481 |   +2.58 1209 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tatum West                =  -0.26      142  |   -0.26 1719 |   -0.00 1531 |   -5.02 1744 |  Northern Colo.
1662  Idara Udo                 =  -0.26      141  |   -0.28 1755 |   +0.02 1502 |   -1.79 1517 |  UTSA
1663  Reagan Sipla              =  -0.26      192  |   +0.21 1275 |   -0.47 2060 |   -2.07 1535 |  IU Indy
1664  McKenna Johnson           =  -0.26      145  |   +1.00  623 |   -1.26 2696 |   -6.61 1854 |  Green Bay
1665  Ofek Talker               =  -0.26       92  |   +0.11 1383 |   -0.37 1955 |   +9.11  836 |  DePaul
1666  Jim'Miyah Branton         =  -0.26       80  |   -0.80 2310 |   +0.54  929 |   -1.50 1501 |  Austin Peay
1667  Deborah Ogayemi           =  -0.26      132  |   -0.80 2309 |   +0.54  934 |   -3.79 1655 |  Sam Houston
1668  Fatima Ibrahim            =  -0.26      106  |   +0.73  801 |   -0.99 2528 |   +0.69 1357 |  Dayton
1669  Madison Hall              =  -0.26       74  |   +0.16 1319 |   -0.43 2020 |   -2.15 1541 |  Vermont
1670  Sara Lewis                =  -0.26      203  |   +0.05 1437 |   -0.32 1896 |   +0.05 1389 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Sol Depetris              =  -0.27       68  |   +0.33 1166 |   -0.59 2185 |   +8.21  876 |  Bowling Green
1672  Cloe Vecina               =  -0.27      164  |   -0.10 1588 |   -0.16 1702 |   +1.35 1301 |  Yale
1673  Alahnna Simpson           =  -0.27       91  |   +0.45 1034 |   -0.72 2305 |  -11.88 2166 |  Eastern Ill.
1674  Cam Ward                  =  -0.27       85  |   +0.24 1249 |   -0.51 2105 |   -3.22 1615 |  Jacksonville St.
1675  Maya Robinson             =  -0.27       60  |   -0.28 1756 |   +0.01 1515 |   -7.19 1888 |  Winthrop
1676  Alexandra Cummins         =  -0.27      103  |   -0.05 1529 |   -0.22 1771 |   -8.10 1943 |  UC San Diego
1677  Jocelyn Land              =  -0.27       89  |   +0.36 1133 |   -0.64 2236 |  -14.40 2291 |  Montana
1678  Eva DeChent               =  -0.28      150  |   -0.60 2105 |   +0.32 1139 |   +3.43 1171 |  San Diego St.
1679  Jenna Villa               =  -0.28      226  |   +0.33 1162 |   -0.61 2202 |   -0.67 1439 |  Oregon St.
1680  Lanelle Wright            =  -0.28      117  |   -0.31 1789 |   +0.03 1492 |   +0.83 1347 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Klarissa Goode            =  -0.28       65  |   +0.35 1143 |   -0.63 2234 |   -4.42 1704 |  Binghamton
1682  Michaela Fairwell         =  -0.28       58  |   +0.17 1309 |   -0.46 2045 |   -0.67 1440 |  UC San Diego
1683  Shakirah Edwards          =  -0.29      137  |   -0.87 2380 |   +0.58  893 |  -13.22 2223 |  Troy
1684  Bojana Radnjic            =  -0.29      139  |   -1.13 2566 |   +0.84  650 |   -0.97 1460 |  Idaho St.
1685  Zeynep Ozel               =  -0.29      122  |   -0.65 2168 |   +0.36 1095 |   +1.73 1261 |  Dartmouth
1686  Aina Grane Torres         =  -0.29      120  |   -1.01 2479 |   +0.71  762 |   -4.53 1714 |  Boston U.
1687  Savannah Scott            =  -0.29       83  |   +0.31 1186 |   -0.60 2200 |   +5.28 1056 |  Auburn
1688  Maleyni Tolliver          =  -0.30      124  |   +0.20 1278 |   -0.50 2089 |  -15.88 2372 |  San Jose St.
1689  Anna Stromberg            =  -0.30       66  |   -0.02 1502 |   -0.28 1842 |   -8.48 1969 |  NIU
1690  Summah Hanson             =  -0.30       76  |   -0.37 1848 |   +0.07 1436 |   -9.71 2038 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Kamryn Corporan           =  -0.30      111  |   -0.14 1605 |   -0.16 1706 |   -2.12 1539 |  Jacksonville St.
1692  Mia Broom                 =  -0.30      174  |   +0.59  914 |   -0.89 2454 |   -8.67 1977 |  Columbia
1693  Stanislava Kabernick      =  -0.30       75  |   +0.03 1456 |   -0.33 1914 |   -4.41 1703 |  Middle Tenn.
1694  Maria Anais Rodriguez     =  -0.30      166  |   -0.81 2315 |   +0.50  973 |   +0.41 1371 |  Xavier
1695  Nadia Bernard             =  -0.30       62  |   -0.05 1534 |   -0.25 1810 |   -8.43 1963 |  CSUN
1696  Carrington Jones          =  -0.30      183  |   +0.33 1170 |   -0.63 2229 |  -11.88 2164 |  Southeast Mo. St.
1697  Chanel Ndi                =  -0.30       97  |   -0.15 1615 |   -0.16 1700 |   -8.45 1965 |  Col. of Charleston
1698  Makayla Presser-Palmer    =  -0.31      181  |   -0.29 1766 |   -0.02 1546 |   -5.24 1755 |  Arizona
1699  Olivia Flynn              =  -0.31      136  |   +0.40 1089 |   -0.71 2299 |   -0.58 1431 |  IU Indy
1700  Pien Steenbergen          =  -0.31       82  |   -1.14 2577 |   +0.83  654 |   +9.18  829 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Sarah Owona               =  -0.31      193  |   -0.41 1902 |   +0.10 1400 |   +1.42 1290 |  Chattanooga
1702  Mya Jones                 =  -0.32      105  |   +0.73  805 |   -1.05 2561 |   -0.78 1449 |  West Ga.
1703  Chrysta Narcisse          =  -0.32      160  |   -0.90 2409 |   +0.58  891 |   +5.32 1054 |  Southern Miss.
1704  Casey Vyverman            =  -0.32      158  |   -1.18 2595 |   +0.86  626 |   +0.35 1373 |  Western Mich.
1705  Stella Mavuanga           =  -0.32      104  |   -0.45 1933 |   +0.13 1371 |   +0.11 1386 |  Xavier
1706  Anyla Herbert             =  -0.32      149  |   +0.07 1420 |   -0.39 1981 |   -5.50 1781 |  Iona
1707  Olivia Grgicevich Lassey  =  -0.32      136  |   -0.75 2264 |   +0.43 1043 |   -1.12 1470 |  Manhattan
1708  Na-kyah Williams          =  -0.32      161  |   -0.86 2376 |   +0.54  931 |   -7.95 1934 |  Central Conn. St.
1709  Braxcynn Baker            =  -0.32      164  |   +0.32 1175 |   -0.65 2243 |   -1.39 1489 |  Southern Ill.
1710  Teryn Gardner             =  -0.33      207  |   +1.63  324 |   -1.95 2908 |   +0.19 1382 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Helena Danielewicz        =  -0.33      119  |   +0.08 1404 |   -0.41 1997 |   +7.37  919 |  Wake Forest
1712  Kaylin Jackson            =  -0.33      120  |   -1.24 2632 |   +0.91  589 |   +6.06  992 |  SMU
1713  Aoibhe Gormley            =  -0.33      145  |   +0.10 1394 |   -0.43 2019 |   -4.23 1689 |  Boston U.
1714  Averie Harding            =  -0.33      117  |   -0.07 1556 |   -0.26 1814 |   +0.99 1331 |  New Hampshire
1715  Marya Hudgins             =  -0.33       74  |   -0.33 1808 |   -0.01 1535 |   +3.57 1159 |  West Virginia
1716  Kelyn Johnson             =  -0.33       63  |   -0.26 1729 |   -0.07 1596 |  -15.99 2380 |  Evansville
1717  Anaya Harris              =  -0.33       99  |   +0.13 1356 |   -0.46 2056 |   -7.41 1902 |  Marshall
1718  Mya Cotto                 =  -0.33      167  |   -0.56 2061 |   +0.23 1251 |   -8.80 1987 |  Little Rock
1719  Chelsy Singleton          =  -0.33       85  |   -0.18 1652 |   -0.15 1693 |  -15.21 2333 |  A&M-Corpus Christi
1720  Ali'a Matavao             =  -0.34       73  |   -0.92 2421 |   +0.59  889 |   +5.01 1065 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Teyahna Bond              =  -0.34      114  |   +0.46 1023 |   -0.80 2366 |  -11.54 2143 |  Hawaii
1722  Raina McGowens            =  -0.34      171  |   -0.26 1728 |   -0.08 1604 |   +1.05 1323 |  Furman
1723  Grace Carstensen          =  -0.35      113  |   -0.99 2467 |   +0.64  833 |   -8.74 1982 |  Fla. Atlantic
1724  Ariana Meriedy            =  -0.35       97  |   +0.16 1321 |   -0.51 2096 |   -1.15 1472 |  Temple
1725  Sumer Lee                 =  -0.35      104  |   +0.15 1335 |   -0.49 2082 |  -20.05 2566 |  Cal Poly
1726  Kamille Brown             =  -0.35       79  |   -0.03 1509 |   -0.32 1901 |  -12.60 2192 |  Western Ky.
1727  Mya Skoff                 =  -0.35      158  |   +0.45 1030 |   -0.80 2372 |   -5.28 1757 |  Omaha
1728  Kourtney Grossman         =  -0.35       65  |   -0.41 1895 |   +0.06 1458 |   -5.61 1789 |  Eastern Wash.
1729  Meioshe Mason             =  -0.35      105  |   -0.10 1580 |   -0.25 1811 |   -9.76 2041 |  Eastern Ill.
1730  Sophie Nascimento         =  -0.35      158  |   -1.25 2638 |   +0.90  602 |  -12.82 2200 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ari Turla                 =  -0.35       72  |   +0.08 1415 |   -0.43 2022 |   -9.36 2014 |  FGCU
1732  Kiaya Davis               =  -0.36      123  |   +0.18 1305 |   -0.53 2125 |   -9.13 2004 |  Campbell
1733  Janna Vogelaar            =  -0.36      162  |   +0.29 1212 |   -0.65 2242 |   -5.96 1818 |  Col. of Charleston
1734  Raegan Starks             =  -0.36      140  |   +0.39 1099 |   -0.75 2330 |   -4.32 1698 |  Tennessee St.
1735  Rezia Castillo            =  -0.36      183  |   -0.16 1630 |   -0.20 1751 |   -6.96 1875 |  East Texas A&M
1736  Izzy Sullivan             =  -0.36       71  |   -0.27 1748 |   -0.09 1623 |  -10.49 2090 |  Nevada
1737  Skyla Tuthill             =  -0.36      158  |   -0.44 1925 |   +0.08 1432 |   -9.61 2030 |  Fla. Atlantic
1738  Taylah Murtagh            =  -0.37      170  |   -0.41 1900 |   +0.04 1476 |   -0.74 1446 |  Manhattan
1739  Audrey Shields            =  -0.37      105  |   -0.26 1727 |   -0.11 1630 |   -1.57 1506 |  Providence
1740  Shamira Morton            =  -0.37      102  |   +0.70  830 |   -1.07 2571 |   -5.57 1785 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Hildur Gunnsteinsdóttir   =  -0.37      110  |   -0.29 1768 |   -0.08 1608 |   -3.73 1649 |  Boston U.
1742  Marina Radocaj            =  -0.37       63  |   -1.07 2516 |   +0.70  783 |  -15.56 2348 |  Pacific
1743  Emma Deste                =  -0.37       92  |   -0.84 2351 |   +0.47 1003 |  -18.53 2513 |  North Ala.
1744  Lianna Baxter             =  -0.37      104  |   -0.45 1934 |   +0.07 1433 |   -6.11 1831 |  Oakland
1745  Maddie Fitzpatrick        =  -0.38      222  |   -0.15 1621 |   -0.22 1773 |   +1.03 1324 |  Maine
1746  Niera Stevens             =  -0.38       63  |   -0.94 2433 |   +0.56  913 |   -6.69 1862 |  Mercyhurst
1747  Ella Wigal                =  -0.38       93  |   -1.16 2586 |   +0.78  702 |  -10.07 2071 |  Winthrop
1748  Niveya Henley             =  -0.38      117  |   +0.49  993 |   -0.88 2442 |   -9.30 2011 |  Saint Mary's (CA)
1749  Taylor Derkack            =  -0.39       85  |   -0.14 1607 |   -0.25 1806 |   -0.81 1452 |  Massachusetts
1750  McKynnlie Dalan           =  -0.39      133  |   -0.40 1890 |   +0.02 1512 |   -0.11 1403 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Ebony Taylor-Smith        =  -0.39      100  |   +0.40 1090 |   -0.79 2358 |  -11.19 2127 |  Long Beach St.
1752  Pahlyss Hokianga          =  -0.39       87  |   -0.76 2272 |   +0.37 1091 |   -2.37 1554 |  Portland
1753  Carmaya Bowman            =  -0.39       93  |   -0.66 2178 |   +0.27 1192 |   -9.96 2055 |  Mercyhurst
1754  Kadidia Toure             =  -0.39       68  |   +0.17 1315 |   -0.56 2150 |   +1.11 1318 |  Wisconsin
1755  Laura Hauge               =  -0.39       83  |   -0.13 1604 |   -0.26 1818 |   +1.02 1327 |  St. Thomas (MN)
1756  Talia Maxwell             =  -0.39      119  |   +0.98  635 |   -1.38 2737 |   -6.70 1863 |  Cal St. Fullerton
1757  Catalina Roco             =  -0.40       59  |   -0.55 2041 |   +0.15 1333 |  -16.94 2432 |  Utah St.
1758  Olivia Smith              =  -0.40      192  |   -0.39 1867 |   -0.01 1542 |   -2.71 1578 |  IU Indy
1759  Ema Rychtecka             =  -0.40      125  |   +0.83  733 |   -1.23 2674 |   -8.32 1956 |  Delaware
1760  Emily Eadie               =  -0.40      132  |   -0.80 2311 |   +0.40 1064 |   -1.12 1468 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Kayla Lorenz              =  -0.40      141  |   -0.34 1829 |   -0.06 1590 |  -13.53 2239 |  San Jose St.
1762  Jessie Joaquim            =  -0.40      172  |   -0.80 2308 |   +0.40 1071 |   -5.23 1753 |  Akron
1763  Marta Forsline            =  -0.40      171  |   +0.05 1439 |   -0.45 2043 |   -4.47 1709 |  UC Davis
1764  Kennedy Henry             =  -0.41      188  |   +0.79  756 |   -1.20 2655 |   -2.56 1568 |  Villanova
1765  Meg Lucas                 =  -0.41      227  |   +0.33 1161 |   -0.74 2322 |   -4.17 1686 |  Buffalo
1766  Delilah Soltys            =  -0.41      202  |   -0.69 2212 |   +0.28 1179 |   +1.00 1330 |  James Madison
1767  Genevive Wedemeyer        =  -0.41      147  |   -0.55 2052 |   +0.15 1341 |   +1.87 1258 |  Bryant
1768  Jada Mills                =  -0.41      114  |   -0.75 2260 |   +0.33 1125 |  -13.19 2220 |  Saint Peter's
1769  Brianna Hill              =  -0.41       68  |   -1.01 2481 |   +0.60  881 |  -15.32 2337 |  Chicago St.
1770  Taia McMechan             =  -0.41       89  |   -0.25 1709 |   -0.17 1707 |  -11.26 2132 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Jayleen Jones             =  -0.42       69  |   -0.30 1782 |   -0.11 1640 |  -11.69 2157 |  Coppin St.
1772  Anaiah Jenkins            =  -0.42       72  |   -0.55 2039 |   +0.13 1366 |  -13.54 2242 |  Radford
1773  Lanaijha Johnson          =  -0.42      101  |   -0.86 2372 |   +0.44 1034 |   -5.35 1768 |  Sam Houston
1774  Khloe Miller              =  -0.42      102  |   -0.66 2170 |   +0.23 1235 |   -0.95 1459 |  Temple
1775  Mya Hamilton              =  -0.42       91  |   -0.09 1566 |   -0.34 1919 |   -7.99 1935 |  Winthrop
1776  Ava Thomas                =  -0.42      121  |   +0.24 1252 |   -0.66 2257 |   -5.65 1794 |  Quinnipiac
1777  Alli Carlson              =  -0.42      183  |   -2.02 2900 |   +1.60  226 |   +0.61 1361 |  Western Mich.
1778  Allison Schwertner        =  -0.42      110  |   +0.40 1094 |   -0.82 2395 |   -4.37 1700 |  Boston U.
1779  Emma Hart                 =  -0.42      102  |   -0.91 2413 |   +0.48  988 |  -18.11 2493 |  Denver
1780  Brynna Pukis              =  -0.43       67  |   -0.88 2389 |   +0.45 1028 |   -4.00 1673 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Aisha Dabo                =  -0.43       81  |   -0.70 2221 |   +0.27 1191 |   -3.62 1639 |  Drexel
1782  Shy Hawkins               =  -0.43       60  |   -0.69 2211 |   +0.26 1200 |   +7.17  927 |  Syracuse
1783  Eleonora Villa            =  -0.43      196  |   -0.41 1898 |   -0.02 1551 |   -8.07 1941 |  Washington St.
1784  Kendall Sneed             =  -0.43      106  |   -0.60 2109 |   +0.17 1311 |   -8.42 1961 |  East Carolina
1785  Amaya Redd                =  -0.43       87  |   -0.66 2177 |   +0.23 1253 |   -9.72 2039 |  Tennessee Tech
1786  Sumayah Sugapong          =  -0.43      192  |   +0.19 1286 |   -0.63 2228 |   -3.85 1661 |  Arizona
1787  Aniss Tagayi              =  -0.43      132  |   +0.06 1426 |   -0.50 2084 |  -12.28 2176 |  Ball St.
1788  Sophie Lentfer            =  -0.44      131  |   -0.65 2165 |   +0.22 1264 |   -5.40 1771 |  UC Davis
1789  Sofia Moschen             =  -0.44       61  |   -0.85 2364 |   +0.41 1054 |  -19.32 2546 |  Stetson
1790  Kennedy Hall              =  -0.45       63  |   -0.52 2004 |   +0.07 1441 |  -14.73 2306 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Elizabeth Lavoie          =  -0.45       81  |   -0.40 1876 |   -0.05 1581 |   -0.63 1436 |  New Hampshire
1792  Karisma Flores            =  -0.45       84  |   -0.54 2025 |   +0.09 1414 |   -4.48 1710 |  UC Santa Barbara
1793  Evelyn Shane              =  -0.45      109  |   -0.33 1812 |   -0.12 1658 |   -1.30 1480 |  Saint Louis
1794  Anaya Karriem             =  -0.45       85  |   -0.56 2067 |   +0.11 1389 |  -14.23 2285 |  N.C. A&T
1795  Desireck Nieves           =  -0.46      185  |   -1.16 2583 |   +0.70  778 |  -15.67 2357 |  Stetson
1796  Anna Kunzwiler            =  -0.46      129  |   -0.63 2139 |   +0.17 1305 |   -1.27 1479 |  Bucknell
1797  Danielle Cameron          =  -0.46      140  |   +0.26 1238 |   -0.71 2303 |   -2.25 1545 |  Youngstown St.
1798  Nicole Melious            =  -0.46      265  |   +0.75  783 |   -1.21 2668 |   -0.98 1461 |  Siena
1799  Ruth Banjoko              =  -0.46      124  |   +0.39 1103 |   -0.85 2421 |  -13.55 2243 |  Ark.-Pine Bluff
1800  Lea Vukic                 =  -0.46      124  |   -1.13 2570 |   +0.67  805 |   +1.35 1300 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alexica Murphy            =  -0.46       64  |   -0.26 1730 |   -0.20 1743 |   -9.76 2042 |  South Carolina St.
1802  Alia Cordone              =  -0.47       62  |   -0.78 2288 |   +0.31 1155 |   -0.75 1448 |  New Hampshire
1803  Aliya McIver              =  -0.48      180  |   -1.28 2655 |   +0.80  680 |   -5.29 1761 |  Rider
1804  Mildred Dibua             =  -0.48      129  |   -0.72 2242 |   +0.25 1223 |   -6.27 1839 |  East Carolina
1805  Tayla Barros              =  -0.48       94  |   -1.10 2545 |   +0.63  846 |  -16.37 2403 |  Troy
1806  Zoe Shanahan              =  -0.48       69  |   -0.40 1877 |   -0.08 1611 |   -5.97 1819 |  Pepperdine
1807  Nal'La Bennett            =  -0.48      128  |   -0.60 2106 |   +0.11 1384 |   -8.26 1954 |  Longwood
1808  Isabella Ragone           =  -0.48       71  |   -0.02 1506 |   -0.46 2050 |  +14.63  596 |  Notre Dame
1809  Cherish Haywood           =  -0.48      114  |   +0.08 1409 |   -0.56 2153 |   -9.99 2059 |  Radford
1810  Carsyn Swaney             =  -0.48      160  |   -0.31 1790 |   -0.17 1710 |   -6.61 1855 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Lucy Hood                 =  -0.49      108  |   +0.38 1104 |   -0.87 2438 |   +1.63 1273 |  ETSU
1812  Claire Gregwer            =  -0.49      165  |   -0.09 1568 |   -0.40 1985 |   -5.10 1751 |  Purdue Fort Wayne
1813  Kailey Starks             =  -0.49      170  |   -0.62 2135 |   +0.14 1357 |   -0.46 1423 |  Western Mich.
1814  Da’Nae Jefferson          =  -0.49       93  |   -0.34 1819 |   -0.15 1695 |   -9.14 2005 |  Northern Colo.
1815  Madison Bob               =  -0.49      151  |   -0.27 1743 |   -0.22 1765 |   -2.03 1533 |  George Mason
1816  Ines Bettencourt          =  -0.49      208  |   -0.95 2444 |   +0.46 1020 |   -0.55 1429 |  Gonzaga
1817  Jaidyn Elam               =  -0.49       68  |   -0.89 2396 |   +0.39 1074 |   -3.90 1667 |  Arkansas St.
1818  LAKIARA ALEXANDER         =  -0.49      162  |   +0.26 1234 |   -0.76 2332 |   -6.66 1857 |  Tennessee St.
1819  Jade Crook                =  -0.49       87  |   -0.25 1710 |   -0.24 1802 |   +4.71 1080 |  Colorado
1820  Comari Mitchell           =  -0.49       72  |   -0.88 2391 |   +0.38 1083 |   -7.29 1898 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Erica Carr                =  -0.50      108  |   -0.39 1869 |   -0.11 1633 |  -19.06 2539 |  Northwestern St.
1822  Siena Guttadauro          =  -0.50      124  |   +0.52  973 |   -1.02 2541 |   -2.90 1598 |  Weber St.
1823  Charia Smith              =  -0.51      186  |   +0.09 1401 |   -0.60 2189 |   -6.24 1836 |  Bradley
1824  Francesca Schiro          =  -0.51      251  |   -0.49 1967 |   -0.02 1553 |   -2.39 1557 |  Siena
1825  Kamryn Kitchen            =  -0.51      127  |   +0.69  835 |   -1.20 2662 |  -10.72 2103 |  Coastal Carolina
1826  Shirel Nahum              =  -0.52       93  |   +0.15 1327 |   -0.67 2266 |  -11.10 2121 |  UC Irvine
1827  Kamryn Doty               =  -0.52      127  |   -1.02 2489 |   +0.51  966 |   +0.04 1393 |  Elon
1828  Elyse Mitchell            =  -0.52       59  |   +0.15 1326 |   -0.67 2267 |  -13.44 2234 |  CSU Bakersfield
1829  Jade Brown                =  -0.52       61  |   -1.29 2662 |   +0.77  708 |   -6.67 1858 |  Omaha
1830  Jordan Meulemans          =  -0.52      174  |   +0.64  866 |   -1.16 2634 |   +3.92 1129 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Kirston Verhulst          =  -0.52      198  |   -0.49 1968 |   -0.04 1565 |   -7.69 1919 |  Middle Tenn.
1832  Tylissa Henderson         =  -0.53      114  |   +0.35 1144 |   -0.88 2447 |   -8.14 1946 |  Grambling
1833  Senoj Jones               =  -0.53      172  |   -1.08 2529 |   +0.55  922 |   -9.03 1998 |  Little Rock
1834  Heloisa Carrera           =  -0.53      131  |   -0.78 2286 |   +0.24 1224 |  +10.80  754 |  Arizona St.
1835  Adriana Blazquez          =  -0.54      166  |   -0.50 1981 |   -0.04 1567 |   -2.77 1585 |  SIUE
1836  Gabby White               =  -0.54      107  |   +0.00 1483 |   -0.54 2136 |   +2.12 1238 |  North Carolina
1837  Hannah Coons              =  -0.54       69  |   +0.83  727 |   -1.37 2736 |  -17.94 2485 |  Oral Roberts
1838  Teriyah McFadden          =  -0.54      187  |   -1.61 2812 |   +1.07  478 |  -16.66 2416 |  LIU
1839  Amina Gray                =  -0.54      209  |   -0.45 1937 |   -0.09 1622 |   -0.88 1454 |  Arkansas St.
1840  Miyah Verse               =  -0.55      143  |   -0.59 2096 |   +0.05 1473 |  +10.81  753 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kristina Rakotobe         =  -0.55      127  |   -0.32 1807 |   -0.22 1769 |   +2.48 1216 |  UNC Greensboro
1842  Theresa Biladi            =  -0.55      166  |   +0.42 1069 |   -0.97 2506 |  -17.23 2441 |  FDU
1843  Allison Clarke            =  -0.55      125  |   +0.89  680 |   -1.44 2763 |   +6.38  972 |  LMU (CA)
1844  Mikaylah Manley           =  -0.55       76  |   +0.11 1384 |   -0.65 2249 |   -3.77 1652 |  Louisiana
1845  Peyton Jones              =  -0.55      181  |   +0.18 1306 |   -0.72 2312 |   +7.60  908 |  Utah
1846  Gloria Tony               =  -0.55      146  |   -0.73 2249 |   +0.18 1291 |   +1.00 1329 |  UNC Greensboro
1847  Tatiana Collazo           =  -0.55       88  |   -1.28 2653 |   +0.72  752 |   +4.51 1095 |  UTEP
1848  Sofia Munoz               =  -0.55       85  |   +0.91  675 |   -1.46 2774 |   +6.55  965 |  Georgia Tech
1849  Mary Gibbons              =  -0.56      172  |   -0.58 2089 |   +0.03 1496 |   -8.13 1945 |  Navy
1850  Vera Söderblom            =  -0.56      105  |   -0.58 2087 |   +0.03 1500 |   -9.33 2013 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Nora Ezike                =  -0.56      175  |   +0.39 1101 |   -0.94 2495 |   -5.28 1758 |  Stanford
1852  Lexi Carnegie             =  -0.56       64  |   -0.01 1490 |   -0.55 2143 |   -3.01 1602 |  Monmouth
1853  Katarina Knezevic         =  -0.56       71  |   -0.74 2253 |   +0.18 1297 |   +7.01  939 |  VCU
1854  Addison Rhodes            =  -0.56      119  |   -0.22 1688 |   -0.34 1923 |   -1.57 1507 |  Fairfield
1855  Cire Worley               =  -0.56      145  |   -0.84 2353 |   +0.28 1181 |   -6.99 1879 |  Norfolk St.
1856  Maia Rhay                 =  -0.56       64  |   -0.27 1744 |   -0.29 1865 |  -11.19 2126 |  Utah Tech
1857  Taelar Felton             =  -0.57       92  |   -0.18 1641 |   -0.39 1978 |  -27.87 2785 |  Southern U.
1858  Allie Roden               =  -0.57       73  |   +0.32 1172 |   -0.89 2452 |   +1.10 1320 |  Colorado St.
1859  Ellie Taylor              =  -0.57       64  |   -0.38 1863 |   -0.18 1718 |  -13.66 2251 |  Utah Tech
1860  Ayianna Johnson           =  -0.57       97  |   -0.17 1633 |   -0.40 1989 |   +9.26  824 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Myriam Traore             =  -0.57      193  |   -0.22 1692 |   -0.35 1928 |   +0.54 1365 |  Robert Morris
1862  Solenne Olenga            =  -0.57      118  |   -0.69 2205 |   +0.11 1382 |  -16.32 2396 |  Lamar University
1863  Zyriah Price              =  -0.57       79  |   -0.27 1739 |   -0.30 1881 |   -9.96 2056 |  Hawaii
1864  Tianna Knighton           =  -0.57       68  |   -0.29 1772 |   -0.28 1848 |  -20.54 2592 |  Northern Ariz.
1865  Taylor Smith              =  -0.57      203  |   +0.28 1225 |   -0.85 2423 |   -0.86 1453 |  Gonzaga
1866  Kimora Berry              =  -0.57       66  |   -0.08 1557 |   -0.50 2088 |  -20.05 2567 |  Niagara
1867  Hannah Robbins            =  -0.58      121  |   +0.49  995 |   -1.07 2572 |   -1.32 1484 |  Weber St.
1868  Alanna Neale              =  -0.58      215  |   +0.08 1405 |   -0.66 2255 |   -1.16 1473 |  Seattle U
1869  Tasha Chudy               =  -0.58      113  |   +0.45 1028 |   -1.04 2554 |  -10.71 2102 |  Lafayette
1870  Lina Falk                 =  -0.58      158  |   -1.21 2617 |   +0.63  845 |   -3.71 1646 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Imani Daniel              =  -0.58      160  |   -0.44 1924 |   -0.14 1679 |   -1.56 1505 |  Louisiana
1872  Charish Thompson          =  -0.58      107  |   -0.65 2158 |   +0.06 1450 |   -3.70 1643 |  Charlotte
1873  Grace Galbavy             =  -0.58      118  |   -1.64 2820 |   +1.05  493 |   +7.21  925 |  Wake Forest
1874  Brenae Jones-Grant        =  -0.58       91  |   -0.82 2332 |   +0.23 1238 |  -16.08 2385 |  Queens (NC)
1875  Kyara Champagne           =  -0.59       83  |   +0.33 1168 |   -0.91 2472 |  -15.89 2374 |  Chicago St.
1876  Kayla Cleaveland          =  -0.59      218  |   -0.43 1919 |   -0.16 1696 |   -3.51 1631 |  Ga. Southern
1877  Amandine Amorich          =  -0.59      122  |   -0.21 1681 |   -0.38 1968 |   -2.83 1589 |  Loyola Maryland
1878  Jaida Mcdonald            =  -0.59      109  |   -1.13 2567 |   +0.54  933 |   -6.25 1837 |  Old Dominion
1879  Taylor Ross               =  -0.59      104  |   +0.43 1053 |   -1.02 2545 |   -4.96 1740 |  UTSA
1880  Asa Wolfram               =  -0.59       71  |   -1.06 2507 |   +0.47 1007 |   -5.04 1746 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Meghan Gentile            =  -0.59      155  |   +0.58  918 |   -1.17 2640 |   -1.01 1462 |  West Ga.
1882  Dylan Mogel               =  -0.59       68  |   -0.35 1841 |   -0.24 1792 |   +0.26 1379 |  Seattle U
1883  Haley Poser               =  -0.59      172  |   -0.55 2043 |   -0.04 1572 |   -7.74 1921 |  Lafayette
1884  Tyra Robinson             =  -0.60      108  |   -0.67 2181 |   +0.07 1434 |   -2.57 1569 |  SIUE
1885  Breaunna Ward             =  -0.60       97  |   -0.83 2343 |   +0.23 1236 |   -8.85 1991 |  FIU
1886  Catherine Gilwee          =  -0.60      225  |   +1.35  434 |   -1.95 2907 |   -0.55 1430 |  Vermont
1887  Alex Newson               =  -0.60      163  |   -0.09 1575 |   -0.51 2098 |   +3.91 1133 |  Rhode Island
1888  Nia Chima                 =  -0.60      121  |   -0.88 2390 |   +0.27 1188 |   -2.82 1587 |  UMass Lowell
1889  Danni Scully              =  -0.60       66  |   -0.10 1583 |   -0.50 2093 |   -3.90 1668 |  Ohio
1890  Kaitlin Cassidy           =  -0.61       97  |   +0.41 1083 |   -1.02 2540 |   -4.14 1683 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Ugne Sirtautaite          =  -0.61      149  |   -0.46 1946 |   -0.15 1690 |   -6.69 1860 |  Fordham
1892  Jizelle James             =  -0.61       94  |   -1.18 2600 |   +0.57  903 |   -3.75 1650 |  Norfolk St.
1893  Faith McCallop            =  -0.61       66  |   -0.17 1635 |   -0.44 2033 |  -10.04 2066 |  Central Ark.
1894  Asia Wilson               =  -0.61      194  |   -0.49 1975 |   -0.12 1651 |   -4.50 1712 |  Buffalo
1895  Mikayla Parks             =  -0.61      120  |   -0.66 2176 |   +0.04 1474 |   +5.07 1063 |  Kansas St.
1896  Daysha Salgado            =  -0.62       64  |   -1.19 2604 |   +0.57  904 |   -7.41 1903 |  Binghamton
1897  Alanna Benoit             =  -0.62      158  |   -0.56 2062 |   -0.06 1587 |   -5.92 1813 |  Quinnipiac
1898  Kayla Martin              =  -0.62      104  |   -1.42 2731 |   +0.79  690 |   -9.94 2054 |  Gardner-Webb
1899  Kaylee Yarbrough          =  -0.62      159  |   -0.71 2234 |   +0.09 1409 |  -16.94 2431 |  Samford
1900  Maya Thompson             =  -0.62       87  |   +1.42  395 |   -2.04 2919 |   -9.06 2000 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Emmanuelle Kaldjob        =  -0.63       83  |   -0.77 2279 |   +0.15 1342 |  -16.29 2395 |  Chicago St.
1902  Allie Daniels             =  -0.63      140  |   +0.48 1003 |   -1.11 2605 |  -17.69 2469 |  Wright St.
1903  Markayla Holland          =  -0.63      203  |   -0.62 2125 |   -0.01 1545 |   -3.92 1670 |  Ga. Southern
1904  Mia Moore                 =  -0.63      100  |   -1.31 2682 |   +0.68  795 |  -13.77 2258 |  Queens (NC)
1905  Isobel Bunyan             =  -0.63       72  |   -0.88 2388 |   +0.24 1228 |  -12.84 2201 |  Montana St.
1906  Nayli Padilla             =  -0.64      131  |   -0.77 2277 |   +0.13 1362 |   +2.18 1234 |  San Diego St.
1907  Maddie Moody              =  -0.64      121  |   +0.50  987 |   -1.13 2618 |   -7.92 1931 |  Marshall
1908  Olivia Brown              =  -0.64      163  |   -0.12 1592 |   -0.52 2115 |  -17.68 2468 |  Wright St.
1909  Emily Bratton             =  -0.64      114  |   -0.08 1559 |   -0.56 2149 |   -7.82 1925 |  Marshall
1910  Tristan Rickenbacker      =  -0.64      111  |   -0.58 2081 |   -0.06 1591 |   -9.37 2015 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kayla Washington          =  -0.64       63  |   +0.52  968 |   -1.17 2638 |  -14.63 2298 |  Longwood
1912  Kyra Perkins              =  -0.64      105  |   +0.13 1360 |   -0.77 2342 |   -4.38 1701 |  Ga. Southern
1913  Ellie Richardson          =  -0.65      102  |   -0.18 1644 |   -0.47 2062 |   +2.69 1204 |  Western Caro.
1914  Hayley Johnson            =  -0.65       60  |   -0.99 2466 |   +0.34 1119 |  -14.07 2273 |  Wyoming
1915  Cambree Blackham          =  -0.65      124  |   -0.54 2034 |   -0.11 1631 |  -11.15 2123 |  Utah Valley
1916  Jovana Spasovski          =  -0.65       96  |   -0.75 2262 |   +0.10 1403 |  -16.35 2400 |  Tarleton St.
1917  Marley Long               =  -0.65      102  |   +0.15 1336 |   -0.80 2364 |   -6.27 1840 |  William & Mary
1918  Sienna Wolfe              =  -0.65       90  |   +0.72  810 |   -1.38 2738 |  -12.49 2184 |  Wofford
1919  Mya Alston                =  -0.66       66  |   -0.15 1620 |   -0.50 2094 |   -6.72 1867 |  Quinnipiac
1920  Nisaa Muhammad            =  -0.66       72  |   -0.65 2164 |   -0.01 1536 |   -8.41 1960 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Belle Bramer              =  -0.66       78  |   -0.18 1656 |   -0.47 2066 |  -10.73 2104 |  Lehigh
1922  Brianne Bailey            =  -0.66       62  |   -0.56 2064 |   -0.10 1626 |  -17.63 2464 |  Montana St.
1923  Taylor Barner             =  -0.66       64  |   -0.01 1489 |   -0.65 2248 |   -2.99 1600 |  Providence
1924  Enjulina Gonzalez         =  -0.66      159  |   +0.61  889 |   -1.27 2701 |  -10.05 2069 |  Penn St.
1925  Alexandra Eschmeyer       =  -0.66      195  |   -0.31 1788 |   -0.35 1940 |   -5.47 1779 |  Stanford
1926  Rita Gomes                =  -0.66       87  |   +0.18 1299 |   -0.85 2417 |   -8.19 1950 |  Milwaukee
1927  Mariah Sain               =  -0.66      154  |   -0.54 2038 |   -0.12 1652 |   -3.77 1653 |  Charlotte
1928  Elauni Bennett            =  -0.66      189  |   -0.37 1849 |   -0.30 1871 |   -9.57 2026 |  Kansas City
1929  Gabby Wilke               =  -0.66      110  |   -0.22 1689 |   -0.44 2037 |   -8.73 1980 |  Loyola Chicago
1930  Sarah Taub                =  -0.67       58  |   -1.48 2753 |   +0.81  670 |  -19.50 2555 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ava Card                  =  -0.67      107  |   +0.19 1291 |   -0.86 2425 |   +0.42 1370 |  Chattanooga
1932  Tatum Brown               =  -0.67      137  |   +0.28 1215 |   -0.95 2501 |   -7.86 1926 |  Jacksonville
1933  Keelie O'Hollaren         =  -0.67      231  |   -0.70 2220 |   +0.03 1497 |   +1.01 1328 |  Air Force
1934  Katie Duncan              =  -0.67      142  |   -0.26 1720 |   -0.42 2007 |   -7.59 1913 |  New Mexico
1935  Jailah Pelly              =  -0.68      200  |   +0.00 1481 |   -0.68 2277 |  -13.01 2210 |  Ark.-Pine Bluff
1936  Lev Feiman                =  -0.68      134  |   +0.00 1480 |   -0.68 2279 |   -5.95 1817 |  UC San Diego
1937  Laia Izquierdo Altimira   =  -0.68       90  |   -1.35 2701 |   +0.67  804 |   -3.80 1658 |  Manhattan
1938  Savannah Curry            =  -0.68      103  |   -0.23 1698 |   -0.45 2042 |   +1.73 1262 |  South Fla.
1939  Emilie Beggs              =  -0.68       76  |   +0.30 1192 |   -0.99 2521 |   -0.46 1424 |  San Francisco
1940  Maria Sánchez Pitarch     =  -0.68      175  |   -0.52 2011 |   -0.16 1699 |   -9.14 2006 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Daria Shishkina           =  -0.68      196  |   -0.22 1690 |   -0.46 2052 |   -4.54 1715 |  UAlbany
1942  Lilly Thomas              =  -0.68      154  |   +0.40 1097 |   -1.08 2580 |   -7.13 1885 |  Quinnipiac
1943  Sira Diarra               =  -0.69       77  |   -0.81 2324 |   +0.13 1370 |   -1.89 1520 |  Robert Morris
1944  April Edwards             =  -0.69      163  |   -0.04 1522 |   -0.64 2239 |   -5.75 1801 |  Howard
1945  Grace Hintz               =  -0.69      130  |   +0.95  649 |   -1.64 2823 |   -3.64 1641 |  Weber St.
1946  Shelcie LeBlanc           =  -0.69      101  |   -0.67 2189 |   -0.01 1544 |   -7.23 1894 |  Nicholls
1947  Fabiana Poindujour        =  -0.69      163  |   -0.12 1591 |   -0.57 2161 |  -10.77 2106 |  LIU
1948  Kennedy Younkin           =  -0.69      105  |   -0.84 2354 |   +0.16 1328 |  -19.40 2551 |  Northern Ky.
1949  Kendall Barnes            =  -0.69       87  |   -0.43 1912 |   -0.26 1827 |   -7.48 1907 |  Milwaukee
1950  Grace Sundback            =  -0.69      102  |   -0.94 2440 |   +0.25 1218 |   -6.45 1846 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  ALEX.CROUSE               =  -0.70       92  |   -0.45 1938 |   -0.24 1798 |  -15.62 2351 |  SFA
1952  Mason Borcherding         =  -0.70       61  |   -0.32 1804 |   -0.37 1964 |   -2.05 1534 |  Boise St.
1953  Jermesha Frierson         =  -0.70      165  |   -0.80 2306 |   +0.10 1397 |   -2.37 1555 |  Arkansas St.
1954  Mydrea Moore              =  -0.70       76  |   -0.33 1811 |   -0.37 1957 |  -17.78 2476 |  CSU Bakersfield
1955  Karson Martin             =  -0.70      238  |   +0.12 1365 |   -0.82 2394 |   -9.47 2023 |  Tennessee Tech
1956  Teresa Kiewiet            =  -0.71       73  |   -0.80 2307 |   +0.10 1404 |  -15.40 2343 |  Lafayette
1957  Anna Campanelli           =  -0.71       80  |   -1.13 2562 |   +0.42 1047 |  -12.58 2188 |  Kent St.
1958  Mya Kone                  =  -0.71      230  |   -0.94 2432 |   +0.23 1246 |   -6.25 1838 |  Middle Tenn.
1959  Terren Coffil             =  -0.71      162  |   +0.34 1156 |   -1.05 2564 |  -10.12 2074 |  South Alabama
1960  Noelia Mourino            =  -0.71       95  |   -0.42 1909 |   -0.29 1859 |   +1.40 1291 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Corniya Clay              =  -0.71      111  |   -0.98 2463 |   +0.27 1194 |  -11.07 2119 |  Canisius
1962  Avani Tella               =  -0.71      104  |   -1.51 2775 |   +0.80  684 |   -4.53 1713 |  Mercer
1963  Rose Azmoudeh             =  -0.71      152  |   -0.05 1528 |   -0.67 2262 |   -5.48 1780 |  Boston U.
1964  Jayla Hearp               =  -0.72      122  |   -0.27 1747 |   -0.45 2039 |   -9.44 2022 |  East Carolina
1965  Maria Messling            =  -0.72      112  |   -0.60 2110 |   -0.12 1653 |   -4.10 1682 |  Western Ill.
1966  Sarah Baker               =  -0.73       95  |   -0.29 1771 |   -0.43 2026 |   -3.86 1662 |  Youngstown St.
1967  SAMIAH.PUCKETT            =  -0.73       76  |   -0.76 2271 |   +0.03 1494 |   -8.76 1984 |  South Carolina St.
1968  Mimi Moon                 =  -0.73       75  |   -0.46 1949 |   -0.27 1835 |  -12.75 2197 |  Cal St. Fullerton
1969  Audrey Bhesania           =  -0.73       95  |   -0.49 1970 |   -0.24 1801 |   -9.57 2027 |  Saint Mary's (CA)
1970  Dora Kastl                =  -0.74       77  |   -0.79 2296 |   +0.05 1459 |   -2.07 1536 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Josefine Enander          =  -0.74       81  |   -0.70 2218 |   -0.04 1569 |  -18.15 2494 |  McNeese
1972  Caroline Mullins          =  -0.74       76  |   +0.38 1106 |   -1.12 2609 |  -18.50 2510 |  Coastal Carolina
1973  Nevaeh Scott              =  -0.74      124  |   -0.89 2399 |   +0.15 1337 |   -6.75 1870 |  ULM
1974  Mylie Wilkison            =  -0.74       66  |   +0.35 1142 |   -1.09 2589 |   -6.53 1849 |  IU Indy
1975  Neso Anisiobi             =  -0.74      141  |   +0.30 1203 |   -1.04 2557 |  -11.65 2152 |  Little Rock
1976  Jordan Thomas             =  -0.74       80  |   +0.05 1438 |   -0.79 2361 |   +6.57  963 |  Georgia
1977  Trinity Rowe              =  -0.74      103  |   +0.27 1233 |   -1.01 2538 |  -10.50 2091 |  Western Ky.
1978  Ava Locklear              =  -0.75      203  |   -0.78 2290 |   +0.04 1485 |   +1.29 1305 |  NJIT
1979  Morgan Borgstadt          =  -0.75      165  |   -1.51 2776 |   +0.76  713 |  -13.26 2225 |  UIW
1980  Lena Walz                 =  -0.75      192  |   -0.50 1982 |   -0.25 1805 |   -9.06 2001 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Joi Johnson               =  -0.75       73  |   -0.03 1512 |   -0.72 2310 |  -19.32 2545 |  Jackson St.
1982  Olivia Kulyk              =  -0.75      114  |   -0.49 1971 |   -0.26 1816 |  -10.82 2107 |  Fordham
1983  Meegan Fahy               =  -0.75      102  |   -0.31 1794 |   -0.44 2031 |   -7.91 1929 |  Purdue Fort Wayne
1984  Christina Liggio          =  -0.75      101  |   -0.44 1926 |   -0.31 1891 |   -8.00 1936 |  Navy
1985  Noelle Anthon             =  -0.75       67  |   -0.81 2331 |   +0.06 1451 |   +2.28 1226 |  Marquette
1986  Caydence Hadley           =  -0.76      214  |   +0.19 1295 |   -0.94 2494 |   -2.63 1574 |  Siena
1987  Quinn Eubank              =  -0.76      208  |   -0.03 1511 |   -0.73 2315 |  -13.42 2233 |  Belmont
1988  Miya Giles-Jones          =  -0.76       86  |   -0.01 1492 |   -0.75 2328 |  -19.01 2538 |  Florida A&M
1989  Jenna Van Schaik          =  -0.76       58  |   -0.55 2048 |   -0.21 1757 |   +3.12 1186 |  Illinois St.
1990  Lilly Amor                =  -0.76      151  |   +1.19  517 |   -1.95 2906 |   +0.54 1363 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Anna Bassett              =  -0.77      124  |   -0.38 1864 |   -0.38 1972 |   -6.35 1841 |  UC Davis
1992  Carly Sweazie             =  -0.77       82  |   -0.45 1936 |   -0.32 1894 |   -4.55 1718 |  NJIT
1993  Laila Abdurraqib          =  -0.77      139  |   +0.43 1068 |   -1.20 2660 |   -8.11 1944 |  New Mexico
1994  Da'Naya Ross              =  -0.77      169  |   +0.34 1151 |   -1.12 2607 |  -10.24 2082 |  Grambling
1995  Bailey Tabeling           =  -0.77      128  |   -0.30 1781 |   -0.47 2064 |   -3.47 1629 |  Ohio
1996  Sophia Loden              =  -0.78      139  |   -0.38 1854 |   -0.40 1991 |  -11.76 2159 |  Southern Ind.
1997  Lisa Thompson             =  -0.78      123  |   -0.12 1595 |   -0.66 2251 |  -21.73 2626 |  Utah St.
1998  Morgan Hawkins            =  -0.78      147  |   +0.00 1482 |   -0.78 2348 |  -17.22 2439 |  Northern Ariz.
1999  Kylee Hunt                =  -0.78      141  |   -1.31 2680 |   +0.53  942 |   -9.91 2051 |  ULM
2000  Tiarna Chambers-Desmond   =  -0.78       95  |   -0.64 2147 |   -0.15 1684 |   -1.32 1485 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Kaylen Reed               =  -0.78      185  |   -0.37 1847 |   -0.42 2005 |   -3.29 1620 |  Western Ill.
2002  Samari Bankhead           =  -0.79       97  |   +0.65  855 |   -1.43 2758 |   -6.19 1834 |  Seton Hall
2003  Karolina Ulan             =  -0.79       71  |   -0.49 1972 |   -0.29 1869 |  -13.51 2237 |  Arizona
2004  Maria Serrano             =  -0.79       81  |   -0.46 1942 |   -0.33 1911 |  -22.05 2637 |  Evansville
2005  Naiya Carney              =  -0.79       95  |   -1.18 2597 |   +0.40 1073 |  -22.75 2670 |  A&M-Corpus Christi
2006  Unique Horton             =  -0.79      141  |   -0.53 2012 |   -0.26 1824 |   -6.51 1848 |  Ga. Southern
2007  Colleena Bryant           =  -0.79      104  |   +1.28  473 |   -2.07 2922 |   -6.97 1876 |  Detroit Mercy
2008  Mame Kane                 =  -0.79      110  |   -1.00 2475 |   +0.21 1268 |  -29.46 2821 |  Texas Southern
2009  Elyse MacDonough          =  -0.79      134  |   -0.18 1642 |   -0.62 2216 |   -0.90 1455 |  St. Bonaventure
2010  Sadie Sin                 =  -0.79      138  |   -0.21 1679 |   -0.59 2182 |   -7.20 1890 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ada Anamekwe              =  -0.79      178  |   -0.97 2459 |   +0.18 1300 |   -3.90 1669 |  Mercer
2012  Olivia Tredrea            =  -0.80       72  |   +0.01 1479 |   -0.80 2368 |  -15.70 2360 |  North Ala.
2013  Aeris Macon               =  -0.80      101  |   -0.42 1908 |   -0.38 1970 |   -9.77 2043 |  Grambling
2014  Jenna Cook                =  -0.80       81  |   -0.60 2103 |   -0.21 1755 |  -14.31 2288 |  Central Ark.
2015  Emma Dasovich             =  -0.80      109  |   -0.45 1940 |   -0.35 1932 |  -19.19 2541 |  Northern Ariz.
2016  Sophia Dignadice          =  -0.80       90  |   +0.36 1131 |   -1.17 2637 |  -12.37 2181 |  CSUN
2017  Mia Hammonds              =  -0.80      144  |   -0.29 1764 |   -0.51 2104 |   -3.38 1625 |  UTSA
2018  Ny'Keria Flowers          =  -0.80       65  |   -0.33 1813 |   -0.47 2067 |  -18.47 2506 |  Alabama St.
2019  Ineivi Plata              =  -0.80      188  |   -0.51 1995 |   -0.29 1870 |  -15.89 2373 |  Saint Peter's
2020  Dylande Innocent          =  -0.81       89  |   +0.36 1135 |   -1.17 2639 |  -17.52 2457 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Lexi Sepulveda            =  -0.81      116  |   -1.06 2512 |   +0.25 1213 |   -9.84 2047 |  Southern Ind.
2022  Rosa Smith                =  -0.81       84  |   -0.39 1875 |   -0.42 2006 |  -10.61 2096 |  UC San Diego
2023  Alex Pirog                =  -0.81       90  |   -0.57 2072 |   -0.24 1793 |  -11.48 2141 |  Northern Colo.
2024  Aaliyah Smith             =  -0.81      118  |   +0.01 1478 |   -0.82 2389 |  -17.95 2486 |  Northern Ariz.
2025  Asianae Nicholson         =  -0.81      116  |   -0.29 1765 |   -0.52 2112 |  -18.53 2512 |  Alabama A&M
2026  Maya Woodson              =  -0.81      127  |   -1.06 2508 |   +0.25 1222 |  -13.30 2228 |  Hampton
2027  Felicia Jacobs            =  -0.81      108  |   -1.40 2725 |   +0.59  887 |  -10.25 2083 |  Hofstra
2028  Emmanuelle Broude         =  -0.81      111  |   -0.63 2138 |   -0.18 1722 |  -13.97 2269 |  Wofford
2029  Ella Mahaffey             =  -0.82      130  |   -0.75 2268 |   -0.06 1593 |   -9.41 2017 |  Colgate
2030  Valencia Fontenelle-Posso =  -0.82      198  |   -0.05 1535 |   -0.77 2338 |  -16.41 2405 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Cora Olsen                =  -0.82      147  |   -0.91 2414 |   +0.09 1411 |   -6.42 1843 |  Omaha
2032  Talia Harris              =  -0.82      145  |   -0.51 2001 |   -0.31 1888 |   -9.19 2008 |  Kent St.
2033  Akilah Shelton            =  -0.82      159  |   -1.32 2688 |   +0.50  976 |   -7.03 1880 |  Bethune-Cookman
2034  Abigail Holtman           =  -0.82      179  |   -0.67 2188 |   -0.15 1692 |   -4.31 1696 |  Mercer
2035  Kyaija Stewart            =  -0.82       84  |   -0.62 2133 |   -0.20 1748 |  -15.99 2379 |  Presbyterian
2036  Jessica Borders           =  -0.82       59  |   -0.28 1753 |   -0.55 2142 |  -18.90 2531 |  UTRGV
2037  Kayte-Madison Bjornstad   =  -0.83      149  |   -0.19 1663 |   -0.63 2232 |  -17.61 2462 |  Samford
2038  Voldie Basana             =  -0.83       87  |   -1.43 2736 |   +0.60  878 |   -5.70 1796 |  Providence
2039  Bella Edwards             =  -0.83       69  |   +0.04 1448 |   -0.87 2431 |  -12.78 2198 |  Kansas City
2040  Teagan Erickson           =  -0.83       64  |   -0.14 1612 |   -0.69 2287 |  -16.93 2429 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Payton Muma               =  -0.83      100  |   -0.09 1573 |   -0.74 2323 |  -15.63 2352 |  Wyoming
2042  Janyah Bohanon            =  -0.83      209  |   +0.03 1449 |   -0.87 2433 |  -13.22 2222 |  Eastern Ill.
2043  Eva Wilkerson             =  -0.83      152  |   -1.46 2748 |   +0.62  848 |   -7.56 1911 |  Towson
2044  Mariah Knight             =  -0.84       62  |   -0.37 1852 |   -0.46 2053 |  -13.61 2248 |  Georgia St.
2045  Avery Waddington          =  -0.84      130  |   +0.32 1181 |   -1.15 2625 |  -17.48 2455 |  Montana
2046  Sophia Pearl              =  -0.84      151  |   +0.18 1300 |   -1.02 2544 |   -0.21 1408 |  Furman
2047  Desi Taylor               =  -0.84      100  |   -1.29 2661 |   +0.45 1024 |  -23.49 2693 |  UMES
2048  Laura Molnárová           =  -0.84      106  |   +0.36 1132 |   -1.20 2661 |  -21.01 2604 |  LIU
2049  Cristina Sánchez Cerqueir =  -0.84      139  |   -0.65 2166 |   -0.19 1725 |  -16.88 2423 |  San Jose St.
2050  Malvina Haziri            =  -0.84       78  |   -0.25 1717 |   -0.58 2175 |  -14.19 2280 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Angela Le Faou            =  -0.84      118  |   -0.03 1514 |   -0.81 2377 |  -11.16 2124 |  Loyola Chicago
2052  Ella Kreuzer              =  -0.84      160  |   +0.30 1202 |   -1.14 2621 |   -3.95 1671 |  Bucknell
2053  Demya Porter              =  -0.85       95  |   -0.51 1989 |   -0.34 1925 |  -24.76 2724 |  Southern U.
2054  Charlotte Abraham         =  -0.85      137  |   -0.34 1831 |   -0.51 2095 |  -10.87 2111 |  Washington St.
2055  Alex Brown                =  -0.85       81  |   -0.66 2175 |   -0.19 1735 |   -0.28 1411 |  Stony Brook
2056  Kennedy Holman            =  -0.85       59  |   -1.08 2531 |   +0.23 1241 |   +1.72 1264 |  Oregon
2057  Dezuray McGill            =  -0.85       86  |   -1.35 2703 |   +0.50  971 |  -12.32 2180 |  North Florida
2058  Eva Love                  =  -0.85      108  |   -0.70 2228 |   -0.15 1691 |   -0.90 1456 |  Air Force
2059  Kiyah Lewis               =  -0.85       64  |   -0.44 1930 |   -0.41 2001 |   -9.99 2060 |  Ga. Southern
2060  Sophie Alexander          =  -0.86       63  |   -0.91 2412 |   +0.05 1465 |   +1.49 1285 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Kylie Morris              =  -0.86      117  |   -0.66 2172 |   -0.20 1749 |  -15.19 2331 |  LIU
2062  Mia Gestosani             =  -0.86      224  |   -1.52 2779 |   +0.66  810 |   +1.60 1274 |  NJIT
2063  Camille Wiley             =  -0.86      117  |   -1.25 2637 |   +0.39 1075 |  -24.36 2716 |  LIU
2064  Stephany Goncalves        =  -0.86      138  |   -0.59 2101 |   -0.26 1825 |  -14.09 2274 |  Tarleton St.
2065  Va'Nyah Otey              =  -0.86      137  |   -0.27 1734 |   -0.60 2188 |  -11.69 2156 |  Central Conn. St.
2066  Jacei Denley              =  -0.86      144  |   -0.73 2245 |   -0.13 1670 |  -16.20 2390 |  Lamar University
2067  Maya Summerville          =  -0.86       89  |   -1.04 2497 |   +0.18 1296 |   -7.92 1930 |  Northeastern
2068  Tiauna King               =  -0.86      108  |   -1.33 2691 |   +0.47 1009 |  -14.51 2294 |  Troy
2069  Alex Covill               =  -0.86      110  |   -0.26 1723 |   -0.60 2197 |  -13.05 2214 |  Washington St.
2070  Anna Habra                =  -0.87      149  |   -1.13 2565 |   +0.26 1206 |  -18.48 2508 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Makayla Jackson           =  -0.88      191  |   -0.41 1896 |   -0.47 2059 |   -8.25 1953 |  Detroit Mercy
2072  Emilie Sorensen           =  -0.88      144  |   -0.95 2442 |   +0.07 1438 |   -8.36 1958 |  NIU
2073  Ashantay Noble            =  -0.88       81  |   -0.93 2428 |   +0.05 1471 |  -24.29 2715 |  Queens (NC)
2074  Otaifo Esenabhalu         =  -0.88       90  |   -0.47 1954 |   -0.42 2008 |   +0.54 1364 |  North Texas
2075  Evelini Smith             =  -0.88      114  |   +0.91  673 |   -1.79 2857 |   -3.61 1638 |  Oregon St.
2076  Millie Perry              =  -0.88       67  |   -0.30 1777 |   -0.58 2172 |  -13.29 2227 |  Rider
2077  Hailey Smith              =  -0.88       86  |   -0.66 2171 |   -0.23 1782 |  -11.56 2144 |  IU Indy
2078  Annsley Trivette          =  -0.89       62  |   -0.30 1784 |   -0.58 2174 |   +3.51 1164 |  NC State
2079  Ema Karim                 =  -0.89      118  |   +0.06 1424 |   -0.95 2499 |   -9.30 2010 |  Hofstra
2080  Nicole Ogun               =  -0.89      128  |   -0.24 1707 |   -0.65 2241 |  -20.65 2594 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Grace Foster              =  -0.89      113  |   -0.19 1658 |   -0.71 2295 |   +0.72 1355 |  Boise St.
2082  Aili Tanke                =  -0.89      140  |   -0.59 2102 |   -0.30 1877 |  -13.03 2211 |  Nevada
2083  Morgan Sieper             =  -0.90      169  |   -0.18 1647 |   -0.72 2304 |  -11.78 2161 |  Tennessee Tech
2084  Norah Moo                 =  -0.90      148  |   -0.69 2214 |   -0.21 1752 |   -4.30 1695 |  UNLV
2085  Lucia Navarro             =  -0.90       98  |   -0.63 2141 |   -0.27 1833 |  -16.89 2424 |  Tarleton St.
2086  KK Brodie                 =  -0.90      153  |   -0.81 2330 |   -0.09 1620 |  -15.66 2356 |  Belmont
2087  Kayanna Cox               =  -0.90      142  |   +0.08 1410 |   -0.98 2517 |  -13.60 2246 |  UIW
2088  Lexi Carlsen              =  -0.91      104  |   +0.13 1361 |   -1.03 2551 |   -9.97 2057 |  Drake
2089  Damara Allen              =  -0.91      134  |   -0.52 2010 |   -0.39 1975 |   -5.40 1770 |  UTSA
2090  Justine Henry             =  -0.91      217  |   +0.59  916 |   -1.49 2784 |   -8.60 1973 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Aikaterini Sotiria Yfanto =  -0.91       61  |   -0.54 2029 |   -0.37 1959 |  -17.05 2435 |  Georgia St.
2092  Shaena Brew               =  -0.91      211  |   -0.27 1731 |   -0.65 2244 |   -8.18 1948 |  Akron
2093  Quinn Boettinger          =  -0.92      108  |   -0.56 2054 |   -0.36 1949 |  -10.77 2105 |  Navy
2094  Mya Nicholson             =  -0.92      116  |   -0.96 2450 |   +0.04 1484 |  -14.05 2272 |  UNI
2095  Da'Brya Clark             =  -0.92      115  |   -0.07 1554 |   -0.85 2420 |   -5.72 1798 |  Charlotte
2096  Taryn Bond                =  -0.92      102  |   -0.70 2230 |   -0.22 1768 |  -13.80 2260 |  Hawaii
2097  Gentry Baldwin            =  -0.93      215  |   -0.32 1805 |   -0.60 2198 |  -16.42 2406 |  Oral Roberts
2098  Samari Taylor             =  -0.93      140  |   -0.67 2180 |   -0.26 1817 |  -14.23 2284 |  Coppin St.
2099  Dianna Blake              =  -0.93       96  |   -1.10 2542 |   +0.17 1314 |  -28.06 2794 |  N.C. Central
2100  Alli Harness              =  -0.93       84  |   -0.84 2349 |   -0.09 1624 |   -4.07 1680 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Anyra Wilson              =  -0.93      225  |   -1.06 2510 |   +0.13 1367 |   -7.74 1920 |  Nicholls
2102  Catie Klemm               =  -0.93       70  |   -0.60 2107 |   -0.33 1918 |  -14.87 2314 |  Marist
2103  Ashley Chea               =  -0.94      240  |   -0.10 1577 |   -0.84 2413 |   -0.47 1425 |  Princeton
2104  Layla Gold                =  -0.94      138  |   -0.63 2137 |   -0.31 1889 |  -16.84 2421 |  Oakland
2105  Claudia Fiel              =  -0.94      118  |   -1.34 2697 |   +0.40 1070 |   -4.35 1699 |  Iona
2106  Talia Kemp                =  -0.94      166  |   -0.18 1650 |   -0.76 2335 |  -12.59 2190 |  Little Rock
2107  Caitlyn Jones             =  -0.94      304  |   +0.15 1334 |   -1.09 2586 |   +3.38 1176 |  UCF
2108  Janae Kent                =  -0.94      156  |   -1.07 2525 |   +0.13 1363 |   +9.13  834 |  Texas A&M
2109  Jaeda Wilson              =  -0.94      139  |   -0.63 2140 |   -0.31 1893 |   -5.07 1749 |  George Washington
2110  Parris Parham             =  -0.94      175  |   -0.44 1922 |   -0.51 2099 |   -1.09 1466 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Anilys Rolon              =  -0.95      133  |   -0.58 2085 |   -0.36 1946 |   -8.27 1955 |  Col. of Charleston
2112  Arissa Jenkins            =  -0.95       75  |   -0.17 1639 |   -0.77 2340 |  -13.90 2265 |  Kennesaw St.
2113  Ongolea Afu               =  -0.95       86  |   -0.34 1821 |   -0.61 2208 |   -4.99 1741 |  West Ga.
2114  Danijela Kujovic          =  -0.95       82  |   -0.20 1676 |   -0.74 2327 |  -17.62 2463 |  Long Beach St.
2115  Arlisha Boston            =  -0.95       87  |   -0.81 2317 |   -0.14 1675 |  -16.17 2388 |  Hampton
2116  Stephanie Utomi           =  -0.95      134  |   -0.54 2021 |   -0.41 2003 |   -9.92 2052 |  Detroit Mercy
2117  Laura Ring                =  -0.95      107  |   -0.64 2150 |   -0.31 1890 |   -4.64 1720 |  Manhattan
2118  Gianna Angiolet           =  -0.95       81  |   -0.81 2328 |   -0.14 1671 |  -20.09 2569 |  UTRGV
2119  Angel Jones               =  -0.95      135  |   -1.09 2535 |   +0.14 1355 |  -10.12 2075 |  Hofstra
2120  Whitney Hart              =  -0.95      103  |   -0.25 1714 |   -0.70 2292 |   -2.14 1540 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Kailani Lindsey           =  -0.96      139  |   -0.47 1956 |   -0.49 2075 |   +0.96 1337 |  Eastern Ky.
2122  Summer Faleafa            =  -0.96      120  |   -0.92 2416 |   -0.04 1570 |  -10.19 2079 |  ULM
2123  Kyla Hayes                =  -0.96      120  |   +0.15 1329 |   -1.11 2598 |   -3.02 1603 |  St. Bonaventure
2124  Isa Grant                 =  -0.96      100  |   +0.94  658 |   -1.90 2886 |  -10.91 2112 |  Navy
2125  Savannah Robinson-Holmes  =  -0.96      123  |   -1.12 2561 |   +0.17 1317 |   -1.19 1474 |  UNC Greensboro
2126  Mylee Stiefel             =  -0.96       75  |   -1.49 2758 |   +0.53  943 |  -10.30 2084 |  Western Ill.
2127  Princess Moody            =  -0.96      200  |   -1.66 2825 |   +0.70  780 |   -3.26 1616 |  Providence
2128  Tracey Bershers           =  -0.96      111  |   -0.56 2056 |   -0.41 1996 |  -11.06 2116 |  Kennesaw St.
2129  Savannah Davis            =  -0.97      213  |   +0.60  904 |   -1.57 2802 |  -11.25 2130 |  Tennessee Tech
2130  Nuria Ausaverri           =  -0.97      103  |   -0.05 1526 |   -0.92 2477 |   -0.70 1443 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Amiyah Ferguson           =  -0.97      114  |   -1.08 2526 |   +0.11 1393 |   -5.62 1790 |  Bethune-Cookman
2132  Karis Finley              =  -0.97      104  |   -1.08 2527 |   +0.11 1391 |   -7.05 1883 |  Drake
2133  Anna McCarn               =  -0.97      121  |   -1.30 2676 |   +0.33 1127 |  -15.61 2350 |  Lindenwood
2134  Mia Davis                 =  -0.98      198  |   -0.19 1661 |   -0.79 2352 |   -6.42 1844 |  Old Dominion
2135  Jada Cook                 =  -0.98      104  |   +0.09 1398 |   -1.07 2574 |   -2.25 1544 |  Stony Brook
2136  Kennedy Herrig            =  -0.98       69  |   -0.51 1993 |   -0.47 2061 |   -9.88 2050 |  Western Ill.
2137  Gracie Gallegos           =  -0.98      134  |   -0.56 2063 |   -0.42 2010 |  -11.43 2139 |  UC Irvine
2138  Alena Cofield             =  -0.98       98  |   -0.61 2118 |   -0.37 1961 |   -9.62 2031 |  Rider
2139  Mariah Cross              =  -0.98      129  |   -0.20 1675 |   -0.78 2346 |   -2.48 1562 |  Temple
2140  Kelian Cedano             =  -0.99      106  |   -0.04 1517 |   -0.95 2497 |  -12.59 2191 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Mariyah Brown             =  -0.99       63  |   -0.02 1504 |   -0.96 2504 |  -17.78 2477 |  Jacksonville
2142  Ebba Zalamans             =  -0.99      104  |   -0.54 2023 |   -0.45 2041 |  -15.34 2338 |  West Florida
2143  Tamara Ortiz              =  -0.99       69  |   -0.32 1798 |   -0.67 2268 |  -17.25 2442 |  Southern Ind.
2144  Ana Zesati                =  -0.99       86  |   -0.81 2329 |   -0.17 1711 |   -6.04 1823 |  Manhattan
2145  Kiera Neal                =  -0.99       85  |   -1.14 2573 |   +0.14 1343 |  -10.10 2073 |  Bethune-Cookman
2146  Hayden Kaut               =  -0.99       59  |   +0.06 1427 |   -1.05 2565 |  -21.75 2627 |  Montana
2147  Torri James               =  -0.99       79  |   -0.02 1498 |   -0.98 2510 |  -14.71 2302 |  Western Ky.
2148  Ana Oliveira Dias         =  -0.99      100  |   +0.44 1050 |   -1.43 2757 |  -10.44 2089 |  Georgia St.
2149  Erin Edmonds              =  -0.99      158  |   -0.38 1861 |   -0.61 2211 |   +1.24 1309 |  New Hampshire
2150  Zahara Bishop             =  -1.00       66  |   +0.10 1390 |   -1.09 2590 |   -0.44 1421 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Kayla Hopson              =  -1.00      160  |   -0.54 2037 |   -0.45 2044 |   -7.62 1916 |  Quinnipiac
2152  Armanda Sindalawa         =  -1.00      137  |   -0.43 1913 |   -0.57 2162 |   +4.03 1123 |  UTEP
2153  Isis Johnson-Musah        =  -1.00       89  |   -0.69 2206 |   -0.31 1892 |   -8.63 1974 |  Charlotte
2154  Ashanti Dias              =  -1.00       88  |   -1.01 2482 |   +0.01 1519 |  -18.58 2516 |  Long Beach St.
2155  Dani Guedet               =  -1.01      107  |   -0.02 1496 |   -0.99 2524 |  -15.80 2366 |  Valparaiso
2156  Yves Cox                  =  -1.01       64  |   -0.48 1964 |   -0.52 2118 |  -22.71 2666 |  N.C. A&T
2157  Jasmine Fearne            =  -1.01      102  |   +0.35 1148 |   -1.35 2727 |  -16.06 2384 |  Wright St.
2158  Chikae Desdunes           =  -1.01       76  |   -0.78 2287 |   -0.23 1778 |   +6.40  970 |  Rutgers
2159  Sydney Pettis             =  -1.01       79  |   -0.93 2429 |   -0.08 1613 |  -34.38 2893 |  Texas Southern
2160  Jayda Queeley             =  -1.01       81  |   -0.38 1859 |   -0.64 2237 |   -2.15 1542 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kailee Beaudion-Foliaki   =  -1.02      137  |   -0.37 1846 |   -0.65 2245 |   -5.56 1784 |  Northeastern
2162  Faye Williams             =  -1.02      124  |   -0.87 2384 |   -0.15 1689 |  -18.02 2489 |  Southeast Mo. St.
2163  My'Asia Young             =  -1.02       76  |   -0.22 1685 |   -0.81 2376 |   -1.51 1503 |  Western Caro.
2164  Lea Bartelme              =  -1.03       81  |   -0.60 2108 |   -0.43 2018 |   +4.53 1093 |  Maryland
2165  Savanna Jones             =  -1.03       66  |   -0.61 2114 |   -0.42 2011 |   -3.08 1608 |  Seton Hall
2166  Breayah Jefferson         =  -1.03      108  |   -0.10 1587 |   -0.92 2482 |  -22.17 2640 |  Morehead St.
2167  Arynn Finley              =  -1.03      145  |   -1.56 2797 |   +0.53  938 |   -8.83 1989 |  Arizona
2168  Angelina Nice             =  -1.03      157  |   -0.54 2031 |   -0.49 2079 |  -13.75 2257 |  Radford
2169  Liv Yergensen             =  -1.03       75  |   -1.28 2658 |   +0.25 1214 |  -19.19 2542 |  Pacific
2170  Chloe Chard Peloquin      =  -1.03      113  |   -1.09 2534 |   +0.06 1455 |  -20.20 2574 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Morane Dossou             =  -1.03      116  |   +0.58  925 |   -1.61 2815 |   -8.93 1995 |  UT Arlington
2172  Lili Harrison             =  -1.04       72  |   -1.18 2599 |   +0.15 1340 |  -13.95 2268 |  Wichita St.
2173  Madison Ayers             =  -1.04      174  |   +0.36 1127 |   -1.40 2746 |  -14.28 2287 |  Southeast Mo. St.
2174  Laura Frances Willis      =  -1.04      112  |   -0.29 1763 |   -0.75 2329 |  -20.40 2582 |  A&M-Corpus Christi
2175  Anistan Leu               =  -1.04       73  |   -0.45 1935 |   -0.59 2187 |  -11.26 2133 |  Omaha
2176  Preslee Hartsock          =  -1.04      117  |   -0.86 2373 |   -0.18 1720 |  -15.71 2361 |  Oral Roberts
2177  Britiya Curtis            =  -1.05      231  |   -1.05 2500 |   +0.00 1525 |   -8.05 1939 |  Nicholls
2178  Alexis Davis              =  -1.05      111  |   -1.89 2866 |   +0.84  648 |   -9.59 2028 |  Norfolk St.
2179  Kaila Francis             =  -1.05      123  |   -1.12 2559 |   +0.08 1431 |  -11.65 2153 |  Colgate
2180  Ify Nwaobi                =  -1.05       94  |   -0.85 2363 |   -0.20 1744 |  -10.43 2087 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Leila Nunez               =  -1.05      233  |   -0.70 2224 |   -0.35 1936 |  -14.92 2318 |  LIU
2182  Megan Campbell            =  -1.05       87  |   +0.27 1229 |   -1.32 2718 |  -15.24 2334 |  Wright St.
2183  Jameela James             =  -1.05      107  |   -0.62 2129 |   -0.43 2024 |   -7.17 1887 |  Saint Louis
2184  Zoe Richardson            =  -1.05       78  |   -1.03 2491 |   -0.02 1556 |  -14.17 2279 |  USC Upstate
2185  Laryn Scott               =  -1.05      175  |   -0.61 2119 |   -0.44 2034 |   -6.94 1874 |  Nicholls
2186  Jaelynn Housey            =  -1.05      153  |   -0.94 2436 |   -0.11 1644 |  -12.19 2172 |  Fla. Atlantic
2187  Madison Ohm               =  -1.05      199  |   -0.26 1724 |   -0.79 2357 |   -8.74 1981 |  Marist
2188  Kearra Jones              =  -1.05      124  |   -0.94 2431 |   -0.12 1654 |   -7.22 1893 |  Howard
2189  Ella Corry                =  -1.06      183  |   -0.14 1606 |   -0.92 2478 |   -6.15 1832 |  Buffalo
2190  Kayla Lee                 =  -1.06       79  |   -0.82 2338 |   -0.23 1788 |  -14.16 2278 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Precious Omoshola         =  -1.06       96  |   -0.72 2243 |   -0.33 1917 |  -10.31 2085 |  Fordham
2192  Shyla Montgomery          =  -1.06      204  |   -1.70 2836 |   +0.64  835 |   -5.29 1760 |  UAlbany
2193  Sana'a Garrett            =  -1.06      130  |   -0.87 2385 |   -0.19 1728 |  -11.22 2128 |  Norfolk St.
2194  Josie Gilvin              =  -1.06      106  |   -0.57 2074 |   -0.49 2076 |  -14.87 2316 |  Western Ky.
2195  Payton Dunbar             =  -1.06      127  |   -0.18 1654 |   -0.88 2446 |   -4.90 1736 |  Providence
2196  Avril Smith               =  -1.06      125  |   +0.37 1120 |   -1.43 2761 |   -9.32 2012 |  Omaha
2197  Kitali Youmans            =  -1.07      109  |   -0.69 2204 |   -0.38 1971 |  -15.36 2340 |  Chicago St.
2198  Emma Bryant               =  -1.07       95  |   -1.98 2894 |   +0.91  591 |   -7.77 1924 |  Idaho St.
2199  Sara Barhoum              =  -1.07      127  |   +0.11 1374 |   -1.18 2648 |  -11.61 2150 |  Portland St.
2200  Hailee Brennen            =  -1.07       60  |   -0.54 2026 |   -0.53 2126 |   -9.77 2044 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Victoria Rivera           =  -1.07      139  |   -0.99 2468 |   -0.08 1612 |  -17.93 2483 |  Pacific
2202  Violet McNece             =  -1.07      225  |   -1.62 2813 |   +0.55  921 |  -12.21 2173 |  Lindenwood
2203  Liana Salamone            =  -1.08      203  |   -0.72 2236 |   -0.36 1942 |   -9.73 2040 |  Central Conn. St.
2204  Aysia Hinton              =  -1.08       87  |   -0.78 2284 |   -0.30 1878 |  -28.01 2793 |  N.C. Central
2205  Kailani Merrell           =  -1.08       73  |   -1.60 2808 |   +0.52  949 |   -8.09 1942 |  George Mason
2206  Tessa Engelman            =  -1.09       60  |   -0.17 1637 |   -0.91 2471 |  -26.68 2768 |  Houston Christian
2207  Kylie Marshall            =  -1.09      120  |   -1.15 2581 |   +0.07 1442 |   +1.71 1265 |  Southern Miss.
2208  Mya Zaccagnini            =  -1.09       89  |   +0.83  728 |   -1.93 2894 |  -19.37 2548 |  Iona
2209  Amaya Williams            =  -1.09       77  |   -0.30 1778 |   -0.79 2360 |   -8.88 1992 |  UT Arlington
2210  Maren Schmotzer           =  -1.10      139  |   -1.07 2517 |   -0.03 1564 |  -13.26 2224 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Hannah Griffin            =  -1.10      220  |   +0.03 1457 |   -1.13 2615 |   -8.18 1949 |  Holy Cross
2212  Jadyn Fife                =  -1.10      117  |   -0.27 1738 |   -0.84 2412 |  -11.45 2140 |  East Texas A&M
2213  Rubi Gray                 =  -1.11       81  |   -0.41 1892 |   -0.70 2291 |   -5.93 1814 |  Fresno St.
2214  N'na Konate               =  -1.11       94  |   -0.54 2022 |   -0.57 2164 |   -7.27 1896 |  George Washington
2215  Jazlyn Powell             =  -1.11       70  |   -0.71 2232 |   -0.40 1992 |  -20.83 2599 |  Lindenwood
2216  Trinity Massenberg        =  -1.11       99  |   -0.67 2186 |   -0.44 2032 |   -8.06 1940 |  George Mason
2217  PATIENCE JOHN             =  -1.11       64  |   -0.34 1823 |   -0.77 2343 |  -28.72 2801 |  UMES
2218  Riley Stack               =  -1.11      189  |   +1.18  533 |   -2.29 2946 |   -7.61 1915 |  Old Dominion
2219  Kendall Eddy              =  -1.12      215  |   -0.58 2082 |   -0.54 2129 |   -7.93 1932 |  Holy Cross
2220  Delaney Cooper            =  -1.12       65  |   -1.11 2548 |   -0.01 1537 |  -17.78 2475 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Carla Ramirez             =  -1.12      173  |   -0.67 2184 |   -0.45 2038 |  -14.49 2293 |  New Haven
2222  Nikola Zdenkova           =  -1.12       89  |   -0.51 1992 |   -0.61 2209 |  -18.91 2532 |  Saint Peter's
2223  Savannah Rowland          =  -1.12       94  |   -0.79 2298 |   -0.33 1912 |  -26.94 2772 |  Bellarmine
2224  Frances Anyakudo          =  -1.12       74  |   -1.02 2486 |   -0.11 1632 |  -27.96 2791 |  Alcorn
2225  Sofia Vitucci             =  -1.12      173  |   +0.80  753 |   -1.92 2892 |   -9.66 2036 |  Canisius
2226  Sravya Janapati           =  -1.13      135  |   -0.46 1952 |   -0.66 2256 |   -7.21 1892 |  Brown
2227  Lara Langermann           =  -1.13      226  |   -1.07 2519 |   -0.06 1586 |   -5.75 1800 |  UAlbany
2228  Kaylea Lacey              =  -1.13      166  |   -0.33 1814 |   -0.80 2362 |  -10.00 2063 |  Wichita St.
2229  Tatum Woodson             =  -1.13      109  |   -1.72 2838 |   +0.59  884 |  -17.99 2487 |  Belmont
2230  Kamora Morgan             =  -1.13      157  |   -0.33 1809 |   -0.80 2373 |  -18.77 2529 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Shariah Baynes            =  -1.13      128  |   -0.59 2098 |   -0.54 2134 |   +0.45 1367 |  UMBC
2232  Frances Ulysse            =  -1.13      140  |   +0.78  763 |   -1.91 2890 |  -10.00 2062 |  Delaware
2233  Maja Rohkohl              =  -1.14       75  |   -0.51 1996 |   -0.63 2224 |   -4.76 1728 |  Duquesne
2234  Brooklyn Vaughn           =  -1.14      177  |   -0.10 1581 |   -1.04 2555 |  -10.18 2078 |  Loyola Chicago
2235  Colleen Phiri             =  -1.14      198  |   -1.30 2673 |   +0.17 1320 |   -8.21 1951 |  Holy Cross
2236  Kelsey Langston           =  -1.14      141  |   -0.74 2256 |   -0.40 1988 |  -11.64 2151 |  Cornell
2237  Ava Miller                =  -1.14       65  |   -1.69 2832 |   +0.55  918 |   -5.81 1804 |  South Dakota
2238  Takaya Walters-Norman     =  -1.14       65  |   -0.58 2084 |   -0.56 2148 |  -24.04 2705 |  Alabama St.
2239  Briana Rivera             =  -1.14      193  |   -0.70 2223 |   -0.44 2036 |  -17.01 2434 |  Samford
2240  Audrey Chen               =  -1.14      146  |   -0.64 2143 |   -0.51 2097 |   -9.03 1997 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Norah Clark               =  -1.14      166  |   -1.33 2693 |   +0.19 1288 |  -15.00 2319 |  Wyoming
2242  MELONEY.THAMES            =  -1.15      111  |   -0.01 1493 |   -1.13 2616 |   +1.49 1284 |  Southern Miss.
2243  Kat Righeimer             =  -1.15       91  |   +1.20  506 |   -2.35 2950 |   -5.46 1778 |  Northwestern
2244  Mecca Alexander           =  -1.15       72  |   +0.04 1447 |   -1.18 2651 |  -28.56 2799 |  Cal Poly
2245  Lucia Moreno              =  -1.15       79  |   -0.82 2340 |   -0.32 1903 |  -19.90 2563 |  UC Riverside
2246  Brooklin Dailey           =  -1.15      132  |   -0.76 2275 |   -0.39 1977 |   -8.04 1938 |  Drake
2247  Dekyra Mitchell           =  -1.15       98  |   -0.26 1722 |   -0.89 2457 |  -25.03 2729 |  Alcorn
2248  Leyla Minor               =  -1.15      132  |   -1.05 2499 |   -0.11 1634 |   -0.15 1405 |  UNC Greensboro
2249  Tyla Heard                =  -1.16      194  |   -0.62 2130 |   -0.54 2132 |   -8.71 1979 |  Akron
2250  Dionne Madjo              =  -1.16      130  |   -0.89 2401 |   -0.27 1836 |   -0.04 1401 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Tiana Thompson            =  -1.17      189  |   -0.37 1851 |   -0.79 2359 |   -8.69 1978 |  La Salle
2252  Kyera Thornsbury          =  -1.17      100  |   -0.18 1640 |   -0.99 2526 |   -7.16 1886 |  Jacksonville St.
2253  Haylie Lamonde            =  -1.17       61  |   -0.39 1868 |   -0.78 2344 |  -17.82 2480 |  USC Upstate
2254  Brooklyn Fely             =  -1.17      111  |   -0.56 2057 |   -0.61 2207 |   -9.51 2024 |  Southern Utah
2255  Diana Szakolczi           =  -1.17      164  |   -0.88 2392 |   -0.29 1861 |  -27.47 2781 |  Southeastern La.
2256  Emily VanTimmeren         =  -1.17      110  |   -0.99 2469 |   -0.18 1716 |   -4.90 1735 |  Western Mich.
2257  Amy Kurkowski             =  -1.17      141  |   -0.57 2073 |   -0.60 2190 |  -16.74 2418 |  North Ala.
2258  Lexi Primus               =  -1.17      142  |   +0.01 1475 |   -1.18 2647 |  -14.36 2289 |  Lipscomb
2259  Naomi Wilson              =  -1.17       94  |   -1.98 2892 |   +0.81  674 |  -26.04 2753 |  Merrimack
2260  Elle Snyder               =  -1.17      180  |   -1.26 2644 |   +0.09 1410 |   -7.43 1906 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  McKenna Johnson           =  -1.18       70  |   -1.22 2623 |   +0.05 1469 |  -16.58 2411 |  North Dakota St.
2262  Chloe Parker              =  -1.18       65  |   -0.69 2200 |   -0.49 2078 |   -8.79 1986 |  Air Force
2263  Mia Galbraith             =  -1.18       93  |   -0.99 2465 |   -0.19 1736 |  -12.52 2185 |  Northern Colo.
2264  Bailey Hape               =  -1.18       79  |   -0.87 2383 |   -0.31 1886 |  -24.57 2719 |  Samford
2265  Keshia Vitalicio          =  -1.18       85  |   -0.91 2411 |   -0.27 1839 |   -9.98 2058 |  Lehigh
2266  Kate McGinnis             =  -1.18      111  |   -0.07 1552 |   -1.11 2602 |  -14.21 2282 |  Belmont
2267  Oralye Kiefer             =  -1.18      139  |   -1.12 2554 |   -0.06 1592 |  -14.21 2283 |  Sacred Heart
2268  Drew Alexander            =  -1.18       78  |   -0.62 2127 |   -0.56 2155 |  -22.23 2641 |  N.C. A&T
2269  Laura Di Stefano          =  -1.19       79  |   -1.05 2503 |   -0.13 1669 |   +4.37 1107 |  Tulsa
2270  Lilli Barnes              =  -1.19      189  |   +0.32 1177 |   -1.51 2788 |  -14.58 2296 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Madison Williams          =  -1.19      104  |   -0.23 1697 |   -0.96 2503 |  -17.44 2451 |  UIW
2272  Riley Smith               =  -1.19       95  |   -1.45 2742 |   +0.25 1216 |  -27.39 2780 |  Central Mich.
2273  TRINITY.BUTLER            =  -1.20      103  |   -0.53 2015 |   -0.66 2259 |   -9.56 2025 |  South Carolina St.
2274  Rachel Griffin            =  -1.20       99  |   -1.30 2664 |   +0.10 1402 |  -22.26 2645 |  Alabama St.
2275  Sara Menendez             =  -1.20       61  |   -0.66 2173 |   -0.54 2139 |  -16.65 2415 |  Gardner-Webb
2276  Camri Hobbs               =  -1.20       81  |   -0.21 1680 |   -0.99 2527 |   -4.06 1678 |  Western Caro.
2277  Elizabeth Gentry          =  -1.20      137  |   -2.05 2904 |   +0.84  642 |  -11.17 2125 |  Utah Valley
2278  Cristina Osazuwa          =  -1.21       71  |   -0.97 2462 |   -0.23 1784 |   -1.77 1516 |  Kansas St.
2279  Kenley McCarn             =  -1.21      217  |   -0.27 1733 |   -0.94 2493 |  -14.87 2315 |  Belmont
2280  Giselle Eke               =  -1.21       66  |   +0.25 1240 |   -1.46 2775 |  -22.26 2644 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Katelyn Field             =  -1.21       59  |   -0.72 2239 |   -0.49 2081 |  -10.20 2080 |  Oregon St.
2282  Tyja Beans                =  -1.21       87  |   +0.13 1362 |   -1.33 2721 |  -14.79 2311 |  Col. of Charleston
2283  Claudia Lazaro            =  -1.21      105  |   -1.38 2712 |   +0.17 1313 |  -16.35 2401 |  New Haven
2284  Allyson Ferguson          =  -1.21       87  |   -1.76 2845 |   +0.55  920 |   -8.46 1966 |  Arkansas St.
2285  Alexandra Eldredge        =  -1.21      107  |   -1.76 2843 |   +0.55  925 |   -3.05 1604 |  Dartmouth
2286  Ana Milanovic             =  -1.22       61  |   -0.70 2227 |   -0.51 2106 |   -6.98 1877 |  LMU (CA)
2287  Hannah Moss               =  -1.22       68  |   -0.40 1881 |   -0.82 2391 |   -6.03 1822 |  Western Caro.
2288  Dylan Philip              =  -1.22       81  |   -1.26 2640 |   +0.04 1480 |  -18.56 2515 |  Montana St.
2289  Emma Kirby                =  -1.22      145  |   -1.30 2669 |   +0.08 1428 |  -15.28 2335 |  Sacred Heart
2290  Jada Kennedy              =  -1.22       65  |   -0.61 2121 |   -0.61 2210 |   -8.03 1937 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Makayla Minshall          =  -1.22      104  |   -0.56 2059 |   -0.66 2261 |  -22.63 2661 |  Queens (NC)
2292  Anna Hamilton             =  -1.22      106  |   -0.40 1883 |   -0.83 2400 |  -22.35 2648 |  Northern Ky.
2293  Zoey Rixter               =  -1.23      118  |   -1.17 2591 |   -0.06 1588 |  -17.35 2449 |  Hampton
2294  Elizabeth Archer          =  -1.23       85  |   +0.13 1351 |   -1.36 2729 |  -15.44 2346 |  American
2295  Nariah Nelson             =  -1.23       75  |   -1.22 2621 |   -0.01 1541 |  -10.68 2098 |  Furman
2296  Kateri Poole              =  -1.23      110  |   -0.94 2438 |   -0.29 1857 |   +6.60  961 |  Arkansas
2297  Braelynn Barnett          =  -1.23       75  |   -0.76 2269 |   -0.48 2069 |   -6.80 1872 |  San Diego
2298  Amber Howard              =  -1.23       81  |   -0.55 2047 |   -0.68 2276 |  -17.77 2474 |  Coppin St.
2299  Saniah Tyler              =  -1.24      196  |   -1.11 2547 |   -0.13 1664 |  -13.80 2261 |  Lindenwood
2300  Pearson McVay             =  -1.24       65  |   -0.78 2289 |   -0.46 2046 |  -21.80 2628 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tiani Ellison             =  -1.24       65  |   -0.07 1549 |   -1.18 2645 |  -12.29 2177 |  Central Ark.
2302  Jamiria Jones             =  -1.24      147  |   -0.56 2068 |   -0.68 2278 |   -6.06 1825 |  Ga. Southern
2303  Wilma Tuomi               =  -1.25      126  |   -1.24 2633 |   -0.00 1532 |   -8.66 1976 |  Iona
2304  London Harris             =  -1.25       76  |   -0.82 2341 |   -0.42 2014 |  -16.56 2410 |  North Dakota
2305  Christa Ramos             =  -1.25       65  |   -0.62 2128 |   -0.63 2227 |  -21.71 2625 |  Central Conn. St.
2306  Justus Fitzgerald         =  -1.25       73  |   -1.14 2575 |   -0.11 1637 |  -17.92 2482 |  Hampton
2307  Zoe Guice                 =  -1.25      223  |   -0.49 1969 |   -0.76 2333 |  -17.89 2481 |  Eastern Mich.
2308  Braylee Winfrey           =  -1.25      105  |   -0.00 1487 |   -1.24 2687 |  -18.30 2499 |  SFA
2309  Mari Milton               =  -1.25      218  |   -0.69 2217 |   -0.56 2146 |   -9.93 2053 |  Wichita St.
2310  Myah Hazelton             =  -1.26       88  |   -1.90 2869 |   +0.64  830 |   +4.65 1085 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Hannah Smith              =  -1.26      147  |   -0.26 1725 |   -1.00 2531 |  -18.72 2525 |  Troy
2312  Venla Ulander             =  -1.26      125  |   -1.24 2631 |   -0.03 1558 |  -18.81 2530 |  North Ala.
2313  Dallas Pierce             =  -1.26       65  |   -0.67 2179 |   -0.60 2191 |  -25.90 2748 |  Delaware St.
2314  Olivia Alvarez            =  -1.26      195  |   -0.28 1750 |   -0.99 2522 |   -2.01 1531 |  Maine
2315  Jolie Bonderer            =  -1.26      140  |   -1.76 2846 |   +0.50  979 |  -17.40 2450 |  Southeast Mo. St.
2316  Abbie Boutilier           =  -1.27      168  |   -1.97 2890 |   +0.70  779 |  -16.71 2417 |  Eastern Ill.
2317  Reagan Jackson            =  -1.27      100  |   -1.26 2643 |   -0.01 1538 |   -6.68 1859 |  Cincinnati
2318  Diamond Fields            =  -1.27       74  |   -0.51 2000 |   -0.76 2334 |   -7.53 1910 |  St. Bonaventure
2319  Amijah Price              =  -1.27      119  |   -0.40 1889 |   -0.87 2437 |   -5.57 1786 |  Louisiana
2320  Rylie Beers               =  -1.27       93  |   -1.30 2668 |   +0.03 1495 |  -18.76 2527 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Sini Luukkonen            =  -1.27      153  |   -0.23 1699 |   -1.04 2560 |   -9.66 2035 |  Kent St.
2322  Danielle Bennett          =  -1.27      105  |   -0.70 2229 |   -0.57 2160 |  -10.85 2109 |  Nicholls
2323  Madisyn Moore-Nicholson   =  -1.27      125  |   -0.58 2080 |   -0.70 2289 |  -11.77 2160 |  American
2324  Naomi Benson              =  -1.28       81  |   -1.20 2611 |   -0.07 1603 |   -4.29 1693 |  Cincinnati
2325  MD Ntambue                =  -1.28      204  |   -0.50 1980 |   -0.78 2345 |  -10.69 2100 |  Loyola Chicago
2326  Sanyiah Littlejohn        =  -1.28       94  |   +0.21 1277 |   -1.49 2781 |  -13.56 2244 |  Delaware
2327  Ma'Riya Vincent           =  -1.29      154  |   -1.16 2582 |   -0.13 1666 |  -11.31 2135 |  Wichita St.
2328  Bria Watkins              =  -1.29      150  |   -0.70 2222 |   -0.59 2183 |   -5.34 1765 |  Drexel
2329  Autumn Simon              =  -1.29      102  |   -1.63 2817 |   +0.34 1121 |  -25.78 2744 |  Delaware St.
2330  Kira-May Filemu           =  -1.29       89  |   -0.68 2198 |   -0.61 2206 |  -14.83 2313 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Khloe Lemon               =  -1.30      111  |   -1.13 2564 |   -0.17 1708 |   -1.27 1478 |  High Point
2332  Jada Leonard              =  -1.30       79  |   -1.17 2593 |   -0.12 1660 |  -10.65 2097 |  Youngstown St.
2333  Jasmine Matthews          =  -1.30      139  |   -0.64 2151 |   -0.66 2260 |  -10.86 2110 |  Nicholls
2334  Kristian Hieskill         =  -1.31      111  |   -0.20 1667 |   -1.11 2603 |  -18.19 2495 |  Tarleton St.
2335  Anna Becker               =  -1.31      129  |   -0.74 2257 |   -0.57 2159 |   -8.45 1964 |  Drake
2336  Aina Perez Mesquida       =  -1.31      121  |   -1.23 2626 |   -0.08 1609 |   -9.41 2019 |  Rider
2337  Zanai Barnett-Gay         =  -1.31      256  |   -0.50 1987 |   -0.81 2378 |   -8.39 1959 |  Navy
2338  Samaria Taylor            =  -1.31       82  |   -1.07 2523 |   -0.24 1796 |  -27.90 2788 |  Morehead St.
2339  Matilde Motta             =  -1.31      127  |   -1.75 2841 |   +0.44 1040 |  -19.50 2556 |  McNeese
2340  Fernanda Ovalle           =  -1.31      174  |   -1.05 2504 |   -0.26 1819 |  -18.96 2536 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Emma Zuccon               =  -1.31       93  |   -0.79 2292 |   -0.53 2121 |  -14.13 2275 |  UAlbany
2342  Maddie Heiss              =  -1.32      168  |   -0.64 2144 |   -0.68 2280 |  -16.93 2430 |  Wofford
2343  Ari Mercado               =  -1.32       62  |   -1.13 2569 |   -0.19 1727 |  -16.11 2386 |  William & Mary
2344  Ashley Childers           =  -1.32       75  |   -0.75 2259 |   -0.57 2165 |  -17.70 2471 |  Cornell
2345  Alyssa Bartlett           =  -1.32       85  |   -1.38 2718 |   +0.06 1448 |   -5.34 1766 |  South Dakota
2346  Sophie Buzzard            =  -1.32      152  |   -0.41 1893 |   -0.91 2474 |   -3.11 1611 |  Seattle U
2347  Devyn Quigley             =  -1.32      178  |   +0.69  837 |   -2.01 2916 |  -12.55 2186 |  Penn St.
2348  Tuana Coskun              =  -1.32      135  |   -0.97 2455 |   -0.36 1941 |   -9.87 2048 |  East Carolina
2349  Finley Kennedy            =  -1.33      148  |   -0.58 2092 |   -0.74 2324 |  -15.40 2342 |  West Florida
2350  Nseije Ortiz              =  -1.33       68  |   -0.65 2162 |   -0.68 2275 |  -23.61 2696 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Karris Allen              =  -1.33      177  |   -0.04 1516 |   -1.29 2710 |  -15.83 2367 |  Southeast Mo. St.
2352  Zaviyana Madison          =  -1.33      139  |   -0.45 1941 |   -0.88 2444 |  -15.67 2359 |  UIW
2353  Mason Quinn               =  -1.33      115  |   -0.09 1570 |   -1.24 2686 |   -1.40 1490 |  Boise St.
2354  Megan Rullo               =  -1.34       66  |   -0.96 2449 |   -0.38 1967 |  -13.59 2245 |  Drexel
2355  Imani Warren              =  -1.34      159  |   -1.39 2724 |   +0.06 1452 |   +4.99 1069 |  UTEP
2356  Anica Skrivan             =  -1.34       90  |   -0.68 2197 |   -0.66 2250 |  -29.31 2817 |  Charleston So.
2357  Samiya Jones              =  -1.34       94  |   -0.36 1842 |   -0.98 2514 |  -14.90 2317 |  Belmont
2358  Kailee Bransford          =  -1.34      121  |   -0.85 2361 |   -0.49 2077 |  -11.56 2145 |  Akron
2359  Cassidy Gladney           =  -1.34      132  |   -0.49 1973 |   -0.85 2419 |  -18.72 2524 |  Jackson St.
2360  Iva Medugorac             =  -1.34      153  |   -1.30 2672 |   -0.04 1568 |  -21.41 2612 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Ava Lamonica              =  -1.35      201  |   -0.53 2018 |   -0.81 2384 |   -7.49 1908 |  Buffalo
2362  Asiah Baxter              =  -1.35      113  |   -0.41 1899 |   -0.94 2491 |   -7.42 1905 |  Ohio
2363  Arly Zapata               =  -1.35       67  |   -1.23 2624 |   -0.13 1663 |  -22.42 2651 |  Coppin St.
2364  Amaris Timmons            =  -1.35       62  |   -0.58 2088 |   -0.77 2339 |  -15.40 2344 |  Purdue Fort Wayne
2365  Mable Doumbia             =  -1.35       71  |   -1.07 2522 |   -0.28 1850 |  -20.10 2570 |  FIU
2366  Ryan Oldaker              =  -1.36      152  |   -0.66 2174 |   -0.70 2290 |  -10.82 2108 |  Marist
2367  Paige Lofing              =  -1.36      117  |   -0.15 1616 |   -1.21 2667 |  -20.46 2586 |  Montana
2368  Marckalia Celestine       =  -1.36       61  |   -0.64 2146 |   -0.72 2313 |  -22.24 2642 |  North Ala.
2369  Ysabella Von Seipler      =  -1.36       92  |   -0.46 1945 |   -0.90 2463 |  -30.00 2832 |  Cal Poly
2370  Clarke Jackson            =  -1.36      150  |   -1.38 2715 |   +0.02 1508 |  -10.59 2094 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Zahra King                =  -1.36      174  |   -1.31 2677 |   -0.06 1583 |   +2.89 1193 |  SMU
2372  Abby Price                =  -1.37       80  |   -0.72 2238 |   -0.65 2247 |   -9.08 2002 |  Maine
2373  Jesstynie Scott           =  -1.37      120  |   -0.69 2208 |   -0.68 2282 |  -11.88 2165 |  Longwood
2374  Ava Smith                 =  -1.37      152  |   -0.29 1758 |   -1.08 2583 |  -14.72 2304 |  Utah Tech
2375  Alma Rashelbach           =  -1.37       76  |   -1.57 2800 |   +0.20 1280 |  -29.35 2818 |  Northern Ky.
2376  Presly Samz               =  -1.37      104  |   -1.42 2733 |   +0.05 1467 |  -16.89 2425 |  Lipscomb
2377  Trinity Vance             =  -1.37      218  |   -0.10 1585 |   -1.27 2700 |   -6.72 1866 |  Old Dominion
2378  Shaila Forman             =  -1.37      164  |   -0.79 2293 |   -0.59 2176 |  -17.71 2472 |  Lamar University
2379  Elana Weisman             =  -1.37      199  |   -0.40 1879 |   -0.98 2512 |   -4.23 1690 |  Bucknell
2380  Jahda Denis               =  -1.38      223  |   -0.23 1694 |   -1.15 2624 |   -2.53 1567 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Chasity Wilson            =  -1.38      106  |   -0.94 2441 |   -0.43 2025 |  -28.51 2798 |  UMES
2382  Raimi McCrary             =  -1.38       59  |   +0.55  947 |   -1.93 2897 |  -10.70 2101 |  Abilene Christian
2383  Leah Middleton            =  -1.38      169  |   -0.61 2115 |   -0.77 2341 |  -10.51 2092 |  NIU
2384  Olivia Young              =  -1.38      248  |   -1.23 2627 |   -0.15 1688 |   -3.87 1665 |  Brown
2385  Amiyah Donaldson          =  -1.38       62  |   -1.47 2749 |   +0.09 1412 |  -20.97 2600 |  Hampton
2386  Mireia Mustaros           =  -1.38      171  |   -0.57 2071 |   -0.81 2383 |  -18.08 2491 |  Evansville
2387  Eszter Turi               =  -1.38       69  |   -0.97 2456 |   -0.42 2009 |  -27.13 2773 |  Saint Peter's
2388  Cristina Jones            =  -1.38      240  |   -0.19 1662 |   -1.19 2654 |   -2.34 1552 |  Seattle U
2389  Carley Hamilton           =  -1.39      122  |   -0.18 1653 |   -1.21 2663 |  -20.01 2565 |  McNeese
2390  Skylar Durley             =  -1.39      144  |   -0.46 1947 |   -0.93 2486 |  -13.39 2231 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Keiryn McGuff             =  -1.39       79  |   -0.58 2077 |   -0.82 2388 |   -5.90 1811 |  San Francisco
2392  Nalyce Dudley             =  -1.40      177  |   -1.93 2878 |   +0.54  936 |  -15.84 2369 |  Sacred Heart
2393  Amelia Hobson             =  -1.40      152  |   +0.12 1370 |   -1.51 2789 |   -9.43 2021 |  FGCU
2394  Madeline Gibbs            =  -1.41       70  |   +0.43 1057 |   -1.84 2871 |  -13.82 2263 |  Eastern Wash.
2395  Jaida Redwine             =  -1.41      142  |   -1.49 2761 |   +0.09 1416 |  -12.87 2202 |  South Alabama
2396  Simran Williams           =  -1.41       75  |   -1.22 2619 |   -0.19 1733 |  -36.31 2906 |  Morgan St.
2397  Elena Bertrand            =  -1.41       86  |   -0.87 2381 |   -0.54 2135 |  -16.64 2414 |  Lipscomb
2398  Jalei Pillow              =  -1.41      119  |   +0.14 1342 |   -1.55 2798 |  -13.50 2236 |  FGCU
2399  Paris Bass                =  -1.41       67  |   -1.27 2647 |   -0.15 1686 |  -21.40 2611 |  Chicago St.
2400  Graecyn Parahi            =  -1.42      135  |   -0.81 2318 |   -0.61 2203 |  -17.66 2467 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  N'Kiyah Burge             =  -1.42      101  |   -1.30 2667 |   -0.12 1656 |  -18.72 2526 |  UIW
2402  Frode Flos van der Schans =  -1.42       70  |   -1.31 2678 |   -0.11 1638 |  -24.26 2713 |  FIU
2403  Cristen Carter            =  -1.42      117  |   -0.95 2446 |   -0.47 2063 |  -16.38 2404 |  Penn St.
2404  Halle Dolliver            =  -1.42      128  |   +0.11 1378 |   -1.53 2794 |  -10.02 2065 |  Omaha
2405  Jailyn Williams           =  -1.42      185  |   -1.03 2490 |   -0.40 1983 |   -6.78 1871 |  Ga. Southern
2406  Peyton Hill               =  -1.43      213  |   -0.17 1636 |   -1.25 2690 |  -18.65 2520 |  Eastern Mich.
2407  Savannah Stoker           =  -1.43      149  |   +0.32 1178 |   -1.74 2850 |  -14.73 2307 |  Utah Tech
2408  Keke Butler               =  -1.43      118  |   -0.85 2365 |   -0.58 2168 |  -15.65 2353 |  Fla. Atlantic
2409  Emory Klatt               =  -1.43      148  |   -0.19 1659 |   -1.24 2679 |  -11.26 2131 |  Kent St.
2410  Lakresha Edwards          =  -1.43      207  |   -0.81 2320 |   -0.62 2217 |   -7.38 1901 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Diamond Hunter            =  -1.43       69  |   -0.81 2316 |   -0.62 2222 |  -41.13 2946 |  Southern U.
2412  KP Parr                   =  -1.43       99  |   -0.69 2210 |   -0.74 2325 |  -31.57 2861 |  Northwestern St.
2413  Persais Williams          =  -1.43      135  |   -0.31 1792 |   -1.12 2611 |  -22.88 2676 |  Florida A&M
2414  Maddie Rice               =  -1.44      125  |   -0.04 1520 |   -1.40 2742 |   -4.84 1733 |  UMass Lowell
2415  Tkiyah Nelson             =  -1.44      152  |   -0.43 1917 |   -1.01 2537 |   -5.42 1772 |  Southern Ill.
2416  Kendall Lacoste           =  -1.44       74  |   -0.13 1601 |   -1.31 2712 |  -22.04 2635 |  West Florida
2417  Carley Voce               =  -1.44       84  |   -1.54 2782 |   +0.09 1406 |  -17.30 2447 |  Lafayette
2418  Karen Nimo                =  -1.44      118  |   -1.20 2609 |   -0.25 1804 |  -18.59 2518 |  Coppin St.
2419  Selenay Tanik             =  -1.45      144  |   -0.34 1822 |   -1.11 2600 |  -21.49 2615 |  Charleston So.
2420  Alexa Hocevar             =  -1.45      177  |   -0.55 2040 |   -0.90 2464 |   -7.67 1918 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Natalia Williams          =  -1.45       90  |   -0.02 1497 |   -1.44 2762 |  -13.31 2229 |  Indiana St.
2422  Ava Black                 =  -1.46      169  |   -0.39 1872 |   -1.06 2570 |  -11.61 2149 |  Penn St.
2423  Ryiah Wilson              =  -1.46       59  |   -1.19 2601 |   -0.27 1834 |  -26.56 2766 |  Winthrop
2424  Ndeye Sokhna Konteye      =  -1.46       65  |   -1.05 2505 |   -0.40 1994 |  -22.91 2677 |  Bethune-Cookman
2425  Tahj-Monet Bloom          =  -1.46       63  |   -1.18 2596 |   -0.28 1851 |  -30.36 2843 |  UMES
2426  Destiny Robinson          =  -1.46      128  |   -0.65 2163 |   -0.81 2387 |   -8.92 1994 |  Toledo
2427  Naia Tanuvasa             =  -1.46      100  |   -1.30 2671 |   -0.16 1703 |  -13.07 2215 |  Utah Valley
2428  Ella Averill              =  -1.47       97  |   -1.35 2702 |   -0.11 1646 |  -13.51 2238 |  Fordham
2429  Ava Stoller               =  -1.47      242  |   -1.09 2538 |   -0.38 1966 |  -14.05 2271 |  Eastern Ill.
2430  Anya George               =  -1.48      161  |   -1.50 2765 |   +0.02 1509 |  -16.63 2413 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Carys Roy                 =  -1.48      177  |   -0.56 2060 |   -0.92 2479 |  -17.27 2443 |  Saint Peter's
2432  Esther Kursite            =  -1.48       65  |   -0.17 1632 |   -1.31 2714 |  -19.71 2559 |  South Alabama
2433  Addison Melton            =  -1.49      160  |   +0.59  911 |   -2.08 2923 |   -9.99 2061 |  Tennessee St.
2434  Anna Lassan               =  -1.49       95  |   -0.79 2302 |   -0.69 2288 |  -15.59 2349 |  Detroit Mercy
2435  Kaylyn Lelie              =  -1.49       70  |   -1.30 2665 |   -0.19 1731 |  -33.01 2880 |  Bellarmine
2436  Ryan Davis                =  -1.49      100  |   -1.16 2584 |   -0.33 1915 |  -21.46 2613 |  Queens (NC)
2437  Brenna Rucker             =  -1.50      229  |   -1.30 2675 |   -0.19 1734 |  -14.23 2286 |  Lindenwood
2438  Mimi Lazarevic            =  -1.51       72  |   -0.22 1687 |   -1.29 2708 |  -22.78 2671 |  UT Martin
2439  Fantasia James            =  -1.51      115  |   -1.67 2827 |   +0.16 1323 |  -16.53 2409 |  FIU
2440  Jenna Hopp                =  -1.51       76  |   -1.01 2483 |   -0.50 2085 |   -7.60 1914 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Viktoria Ranisavljevic    =  -1.51      112  |   -0.99 2471 |   -0.51 2110 |  -13.00 2208 |  UAB
2442  Haya Abdel Aal            =  -1.51       77  |   -1.09 2537 |   -0.42 2013 |  -29.16 2813 |  Bellarmine
2443  Falon Bedke               =  -1.51       72  |   -2.24 2928 |   +0.73  743 |   -9.42 2020 |  Chattanooga
2444  Joya Crawford             =  -1.52      129  |   -0.84 2350 |   -0.68 2271 |   -6.70 1864 |  Cincinnati
2445  Maddie Vejsicky           =  -1.52      119  |   -0.92 2419 |   -0.60 2192 |  -18.69 2521 |  Valparaiso
2446  Teagan Colvin             =  -1.52      234  |   -0.69 2207 |   -0.83 2410 |  -12.80 2199 |  Portland St.
2447  Riley Talbert             =  -1.52      145  |   -0.48 1961 |   -1.04 2559 |  -16.34 2398 |  Kennesaw St.
2448  Taler Thornton            =  -1.52      140  |   -0.69 2213 |   -0.83 2403 |  -18.77 2528 |  Jackson St.
2449  Karissa Antoine           =  -1.52      152  |   -0.55 2046 |   -0.97 2508 |   -7.51 1909 |  Siena
2450  Sumayah McIntosh          =  -1.53       82  |   -1.59 2807 |   +0.07 1439 |  -22.35 2647 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Lucy Aherne               =  -1.53      132  |   -0.71 2231 |   -0.82 2397 |  -14.48 2292 |  Saint Mary's (CA)
2452  Yolanda Floyd             =  -1.53      143  |   -0.75 2261 |   -0.78 2350 |  -18.32 2500 |  Presbyterian
2453  Milee Smith               =  -1.54      131  |   -1.09 2539 |   -0.44 2035 |   -4.06 1679 |  Dayton
2454  Laura Martinez            =  -1.54      131  |   +0.19 1292 |   -1.73 2846 |  -24.18 2709 |  McNeese
2455  Sydne Tolbert             =  -1.54      169  |   -0.69 2216 |   -0.85 2418 |   -4.03 1675 |  West Ga.
2456  Mahaila Harrison          =  -1.54      139  |   -0.20 1673 |   -1.34 2723 |  -16.03 2381 |  Nevada
2457  Aidan Langley             =  -1.54      132  |   -0.26 1726 |   -1.28 2704 |   -7.42 1904 |  Loyola Maryland
2458  Janavia Gage              =  -1.54       70  |   -1.43 2737 |   -0.12 1648 |  -16.27 2393 |  Charlotte
2459  Leah Crosby               =  -1.54      217  |   -0.44 1923 |   -1.11 2596 |  -20.36 2580 |  FDU
2460  Kennedy Horton            =  -1.55      106  |   -0.29 1761 |   -1.26 2693 |  -22.97 2679 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Amaya Robinson            =  -1.55      102  |   +0.30 1195 |   -1.85 2875 |   -8.59 1972 |  Duquesne
2462  Kendal Robinson           =  -1.55      108  |   -0.64 2148 |   -0.91 2473 |  -12.26 2174 |  Wichita St.
2463  Princess Anderson         =  -1.55      157  |   -0.82 2334 |   -0.73 2320 |  -14.62 2297 |  Grambling
2464  Kayden Clark              =  -1.55      106  |   -0.61 2113 |   -0.95 2496 |  -29.10 2811 |  Le Moyne
2465  Denver Anderson           =  -1.56       95  |   -1.56 2798 |   +0.01 1520 |  -13.82 2262 |  Southern Utah
2466  Maddison Krug             =  -1.56       81  |   -1.61 2811 |   +0.05 1464 |  -15.92 2377 |  Lafayette
2467  Camille Nesmith           =  -1.56      111  |   -1.41 2728 |   -0.15 1687 |   +1.14 1316 |  SMU
2468  Aaryn Battle              =  -1.56      160  |   -2.03 2902 |   +0.47  998 |  -16.24 2392 |  Hampton
2469  Kylah Silver              =  -1.56      177  |   -1.23 2629 |   -0.33 1904 |   -5.51 1782 |  Providence
2470  Jada Graves               =  -1.56      109  |   -1.76 2844 |   +0.20 1277 |  -21.55 2618 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Brooke Paquette           =  -1.56      192  |   -0.88 2387 |   -0.69 2284 |  -17.64 2466 |  Stonehill
2472  Nevaeh Wingate            =  -1.56      116  |   -1.92 2874 |   +0.36 1102 |  -13.67 2252 |  NIU
2473  Mylee Guinn               =  -1.57      102  |   -1.24 2630 |   -0.33 1910 |   +2.82 1198 |  Rice
2474  Dariasia Pitts            =  -1.57      124  |   -1.68 2829 |   +0.11 1392 |  -14.75 2309 |  UNC Asheville
2475  Zia-Daye Anderson         =  -1.57      125  |   -0.03 1508 |   -1.54 2796 |   -3.55 1634 |  Boise St.
2476  Dresha Moore              =  -1.58       95  |   -0.64 2149 |   -0.94 2492 |  -20.98 2601 |  CSU Bakersfield
2477  Skylar White              =  -1.58       62  |   -1.36 2708 |   -0.22 1763 |  -35.51 2900 |  Alabama A&M
2478  Monet Witherspoon         =  -1.58       77  |   -0.86 2375 |   -0.72 2308 |  -11.81 2162 |  Brown
2479  Hailey Jackson            =  -1.59      121  |   -0.76 2273 |   -0.83 2404 |  -11.51 2142 |  UAB
2480  Carla Baguda              =  -1.59       89  |   -1.19 2605 |   -0.40 1993 |  -26.26 2761 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Rosalie Mercille          =  -1.61      184  |   +0.34 1157 |   -1.94 2902 |  -12.58 2189 |  Loyola Chicago
2482  Lauren Wright             =  -1.61      126  |   -1.01 2485 |   -0.60 2193 |  -13.71 2254 |  American
2483  Caroline Eaglin           =  -1.61       90  |   -0.50 1983 |   -1.11 2604 |  -26.06 2755 |  Northern Ky.
2484  Denika Lightbourne        =  -1.61      139  |   -1.27 2650 |   -0.34 1927 |  -11.35 2137 |  FGCU
2485  Mirembe Twehamye Montanan =  -1.62      134  |   -0.14 1614 |   -1.47 2780 |  -25.26 2735 |  Utah St.
2486  Page Greenburg            =  -1.62      118  |   -0.62 2136 |   -1.00 2530 |   -6.07 1827 |  Robert Morris
2487  Rachel Kaus               =  -1.62      141  |   -0.40 1884 |   -1.22 2673 |  -11.06 2117 |  Cornell
2488  Riley Rismiller           =  -1.63      114  |   -0.38 1858 |   -1.25 2688 |  -14.72 2305 |  Kent St.
2489  Payton Miller             =  -1.64      137  |   -0.78 2283 |   -0.86 2428 |  -25.56 2741 |  Northwestern St.
2490  Johari Hall               =  -1.64      104  |   -0.42 1911 |   -1.21 2669 |  -16.97 2433 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Gemma Wichmann            =  -1.64      141  |   -1.13 2563 |   -0.51 2107 |  -15.30 2336 |  Loyola Chicago
2492  Alanah Pooler             =  -1.64      139  |   -1.02 2487 |   -0.62 2218 |  -19.81 2561 |  Alabama St.
2493  Nandinkhusel Nyamjav      =  -1.64      159  |   -0.40 1886 |   -1.24 2680 |  -13.12 2216 |  Tennessee St.
2494  Maci Rhoades              =  -1.64      171  |   -0.75 2263 |   -0.89 2456 |  -15.44 2345 |  Valparaiso
2495  Gia Powell                =  -1.65      211  |   -0.73 2251 |   -0.91 2468 |   -6.08 1829 |  Brown
2496  Jorah Eppley              =  -1.65      180  |   -1.08 2530 |   -0.56 2152 |  -19.50 2554 |  Stetson
2497  Amerie Flowers            =  -1.65      106  |   -0.92 2420 |   -0.73 2314 |   -9.81 2045 |  Indiana St.
2498  Ophir Weintraub           =  -1.65      116  |   -1.29 2659 |   -0.36 1945 |  -28.58 2800 |  FDU
2499  Madison Watts             =  -1.65      104  |   -1.07 2518 |   -0.59 2179 |  -24.83 2725 |  Northern Ariz.
2500  Sophie Chard Peloquin     =  -1.66       79  |   +0.20 1283 |   -1.86 2878 |  -26.63 2767 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Hannah Richardson         =  -1.66       70  |   -0.76 2270 |   -0.91 2467 |  -25.07 2731 |  Lipscomb
2502  Angie Smith               =  -1.66      154  |   -0.81 2323 |   -0.85 2422 |  -17.49 2456 |  Oakland
2503  Irene Asensio Mañosa      =  -1.67       76  |   -1.21 2614 |   -0.46 2049 |  -13.70 2253 |  Ohio
2504  Kate Donovan              =  -1.67      158  |   -0.87 2379 |   -0.80 2371 |   -4.67 1723 |  NJIT
2505  Ciona Wells               =  -1.67       89  |   -1.16 2587 |   -0.51 2109 |  -17.45 2452 |  North Dakota
2506  Rachael Chilicki          =  -1.68       94  |   -0.52 2005 |   -1.16 2631 |  -26.22 2758 |  Mount St. Mary's
2507  Maraja Pass               =  -1.68       84  |   -0.52 2006 |   -1.16 2632 |  -26.47 2765 |  N.C. A&T
2508  Laynee Torres-Kahapea     =  -1.68      217  |   +0.05 1440 |   -1.73 2847 |  -13.29 2226 |  Portland St.
2509  Tre'Miyah Berry           =  -1.68       88  |   -0.64 2153 |   -1.04 2556 |  -18.01 2488 |  UNC Asheville
2510  Maya Anderson             =  -1.68      128  |   -1.32 2685 |   -0.36 1947 |  -15.67 2358 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Sophia Georgiades         =  -1.68      156  |   -0.80 2303 |   -0.89 2451 |   -8.84 1990 |  Boston U.
2512  Tyra Taylor               =  -1.68      161  |   -0.89 2405 |   -0.79 2356 |  -16.89 2426 |  Ark.-Pine Bluff
2513  Aaliyah Baldwin           =  -1.69      162  |   -0.67 2183 |   -1.02 2543 |  -10.61 2095 |  Georgia St.
2514  Kylani Rookstool          =  -1.69      183  |   -0.81 2314 |   -0.89 2450 |  -24.65 2722 |  Utah St.
2515  Dru Carlton               =  -1.69      150  |   -0.05 1530 |   -1.64 2826 |  -28.74 2802 |  Morgan St.
2516  Kendall Scott             =  -1.70       97  |   -0.89 2397 |   -0.81 2381 |  -22.82 2674 |  Delaware
2517  Jordanna Schrecker        =  -1.70      152  |   -2.30 2937 |   +0.60  880 |  -18.41 2503 |  Sacred Heart
2518  Vanessa Wimberly          =  -1.70      143  |   -0.76 2276 |   -0.94 2490 |  -18.08 2492 |  Alabama A&M
2519  Eve Blagrove              =  -1.70      130  |   -1.08 2528 |   -0.62 2221 |  -23.71 2697 |  San Jose St.
2520  Jordyn Coleman            =  -1.71       78  |   -1.37 2710 |   -0.33 1916 |  -20.07 2568 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Peyton Olufson            =  -1.71       83  |   -0.68 2191 |   -1.03 2550 |  -11.87 2163 |  Saint Louis
2522  Peyton Wohlford           =  -1.71       77  |   -0.93 2426 |   -0.78 2351 |  -22.47 2653 |  Wyoming
2523  Tess Wiczek               =  -1.71      118  |   -0.20 1666 |   -1.52 2790 |  -17.33 2448 |  Lipscomb
2524  Aaliyah Broadus           =  -1.72       98  |   -0.90 2407 |   -0.82 2390 |  -15.39 2341 |  Wichita St.
2525  Jamaria Freeman           =  -1.72      136  |   -1.43 2739 |   -0.29 1860 |  -15.02 2321 |  UNC Asheville
2526  Sille-Liis Mölder         =  -1.72      102  |   -0.94 2435 |   -0.78 2347 |  -21.90 2630 |  A&M-Corpus Christi
2527  Jayci Allen               =  -1.73      175  |   +0.38 1108 |   -2.11 2930 |   -5.72 1797 |  Indiana St.
2528  Amanda Baumgarte          =  -1.73      146  |   -1.53 2781 |   -0.21 1753 |   -6.74 1868 |  Manhattan
2529  Aaliyah Grant             =  -1.73      140  |   -1.47 2751 |   -0.26 1815 |  -30.01 2833 |  N.C. Central
2530  Kaliya Perry              =  -1.73      107  |   -1.27 2652 |   -0.46 2048 |  -33.49 2885 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Emma Heaney               =  -1.73      109  |   -1.22 2622 |   -0.51 2102 |  -12.57 2187 |  Lafayette
2532  Chrishawn Coleman         =  -1.74      189  |   -0.61 2122 |   -1.12 2610 |  -13.64 2249 |  Kansas City
2533  Shiloh Kalenga            =  -1.74      155  |   -0.68 2192 |   -1.06 2567 |  -14.68 2300 |  Kansas City
2534  Maya Zilbershlag          =  -1.74       95  |   -0.64 2156 |   -1.10 2592 |   -6.60 1853 |  Purdue
2535  Zhen Verburgt             =  -1.75      127  |   -1.12 2552 |   -0.63 2225 |  -20.98 2602 |  Ball St.
2536  Amira Ofunniyin           =  -1.75      105  |   -1.51 2773 |   -0.24 1790 |  -15.73 2362 |  Gardner-Webb
2537  Charlotte Adams-Lopez     =  -1.75      197  |   -0.40 1885 |   -1.35 2725 |   -6.08 1828 |  Brown
2538  Erin Maguire              =  -1.75       85  |   -0.89 2403 |   -0.86 2427 |  -23.48 2692 |  UTRGV
2539  Molly Driscoll            =  -1.75      164  |   -0.58 2079 |   -1.17 2643 |  -13.04 2212 |  American
2540  Carla Subirats            =  -1.76      150  |   -1.21 2615 |   -0.55 2140 |  -10.53 2093 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Zoe Mesuch                =  -1.76      245  |   +0.04 1445 |   -1.80 2859 |   -9.64 2034 |  Navy
2542  Petra Bozan               =  -1.76      174  |   -0.04 1518 |   -1.72 2844 |  -12.65 2194 |  Penn St.
2543  Kimora Fagan              =  -1.76       74  |   -0.40 1880 |   -1.37 2733 |  -19.44 2552 |  Kansas City
2544  Evelyn Tounkara           =  -1.77      187  |   -1.46 2747 |   -0.31 1887 |  -11.66 2155 |  Saint Mary's (CA)
2545  Delora Pricop             =  -1.77       62  |   -0.68 2193 |   -1.09 2584 |  -40.69 2941 |  Northwestern St.
2546  Taylor Johnson            =  -1.77       59  |   -1.27 2651 |   -0.50 2091 |  -41.26 2947 |  Central Mich.
2547  Sofia Wilson              =  -1.78      169  |   -0.85 2359 |   -0.93 2488 |  -14.69 2301 |  Mercyhurst
2548  Mikayla Taborn            =  -1.78       92  |   -1.50 2763 |   -0.29 1854 |  -20.23 2575 |  Campbell
2549  Jade Hamilton-Gill        =  -1.78      113  |   -0.48 1959 |   -1.31 2713 |  -23.47 2691 |  Chicago St.
2550  Avery Knapp               =  -1.79       68  |   -0.92 2424 |   -0.86 2430 |  -34.56 2895 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Somah Kamara              =  -1.79      208  |   -0.81 2313 |   -0.98 2518 |  -11.03 2115 |  Tennessee St.
2552  Tea Cleante               =  -1.79       91  |   -2.25 2929 |   +0.46 1017 |   -2.52 1565 |  Kansas St.
2553  Callie Levin              =  -1.80      209  |   +0.43 1056 |   -2.23 2941 |  -14.14 2276 |  UNI
2554  Ni'Rah Clark              =  -1.80       74  |   -0.97 2458 |   -0.83 2407 |  -27.89 2786 |  Eastern Mich.
2555  Missy Nuku                =  -1.80      142  |   -2.14 2912 |   +0.34 1115 |  -17.79 2478 |  Sacred Heart
2556  Anja Bukvic               =  -1.80       94  |   -0.92 2417 |   -0.88 2449 |  -12.88 2203 |  Northeastern
2557  Lina Fimbo                =  -1.80      116  |   -0.96 2451 |   -0.84 2416 |  -23.85 2701 |  UTRGV
2558  Gracie Kelsey             =  -1.80      144  |   +0.13 1358 |   -1.93 2899 |  -11.93 2168 |  New Mexico
2559  Jana Falsdottir           =  -1.81      152  |   -0.62 2132 |   -1.18 2649 |  -13.41 2232 |  Cal St. Fullerton
2560  Jenna Twedt               =  -1.81      129  |   -0.13 1600 |   -1.68 2835 |  -21.94 2632 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Nyah Hardy                =  -1.81      100  |   -1.57 2802 |   -0.23 1786 |  -22.41 2650 |  Eastern Ill.
2562  Kensley Feltner           =  -1.81      208  |   -0.54 2035 |   -1.27 2699 |  -19.64 2558 |  Morehead St.
2563  Karly Fischer             =  -1.81      148  |   -1.30 2674 |   -0.51 2103 |  -13.22 2221 |  Marist
2564  Susan Fahnbulleh          =  -1.82      135  |   -1.33 2690 |   -0.49 2071 |  -33.66 2888 |  Southeastern La.
2565  Jailynn Clayton           =  -1.82      152  |   -1.54 2787 |   -0.27 1838 |  -26.34 2763 |  UMES
2566  Kiara Williams            =  -1.82      146  |   -0.89 2404 |   -0.93 2485 |  -13.79 2259 |  La Salle
2567  Jada Bates                =  -1.82      123  |   -1.12 2553 |   -0.70 2293 |  -19.48 2553 |  N.C. A&T
2568  Charlese McClendon        =  -1.83      129  |   -1.63 2816 |   -0.20 1750 |  -22.25 2643 |  Alabama St.
2569  NiYonna Asbelle           =  -1.83      150  |   -1.94 2883 |   +0.11 1385 |  -16.90 2427 |  UNC Asheville
2570  Reneyia Pickering         =  -1.83      162  |   +0.12 1371 |   -1.95 2904 |  -11.60 2148 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Yasmyn Palmer             =  -1.84      146  |   -1.29 2663 |   -0.54 2138 |  -17.94 2484 |  Ark.-Pine Bluff
2572  Lily Espelet              =  -1.84      158  |   -0.42 1907 |   -1.42 2754 |  -20.30 2578 |  UT Martin
2573  Hedda Hakanson            =  -1.84      104  |   -1.64 2823 |   -0.20 1747 |  -10.16 2077 |  UMass Lowell
2574  Telynn Lee-Rose           =  -1.85      162  |   -1.27 2649 |   -0.58 2171 |  -23.17 2685 |  Mississippi Val.
2575  Dejah Morris              =  -1.85       95  |   -1.18 2598 |   -0.67 2264 |  -38.10 2924 |  Texas Southern
2576  Myka Perry                =  -1.85      119  |   -0.79 2300 |   -1.06 2569 |  -20.44 2585 |  SFA
2577  Teaira Kelley             =  -1.87      152  |   -0.73 2247 |   -1.13 2617 |  -22.87 2675 |  New Haven
2578  Anna Rodgers              =  -1.87      139  |   -1.35 2699 |   -0.52 2120 |  -26.32 2762 |  Bellarmine
2579  Kamryn Grant              =  -1.88      137  |   -0.85 2360 |   -1.03 2549 |  -23.02 2681 |  Florida A&M
2580  Raven Sims                =  -1.88      165  |   +0.61  894 |   -2.49 2965 |  -17.46 2453 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Nalah Smith               =  -1.88      131  |   -1.58 2803 |   -0.31 1883 |  -12.60 2193 |  Brown
2582  Jessica Woods             =  -1.88      230  |   -0.79 2291 |   -1.10 2594 |  -15.00 2320 |  Campbell
2583  Hannah Wallace            =  -1.88       85  |   -1.05 2502 |   -0.83 2411 |  -16.63 2412 |  Sam Houston
2584  Indya Davis               =  -1.88      132  |   -1.81 2856 |   -0.08 1605 |  -32.77 2879 |  Central Mich.
2585  Alejandra Rioja           =  -1.89      136  |   -0.04 1519 |   -1.85 2872 |  -25.96 2751 |  Niagara
2586  Mia Smith                 =  -1.89       87  |   +0.11 1380 |   -2.00 2914 |  -26.16 2757 |  Lipscomb
2587  Candela Garcia-Escribano  =  -1.89      207  |   -1.94 2882 |   +0.05 1468 |  -20.51 2591 |  Stetson
2588  Zala Srot                 =  -1.89      158  |   -0.72 2240 |   -1.17 2641 |  -13.19 2219 |  Fordham
2589  Maria Kealy               =  -1.89      103  |   -0.44 1929 |   -1.45 2769 |  -13.17 2218 |  Quinnipiac
2590  Jasmine Perry             =  -1.89      110  |   -0.08 1560 |   -1.81 2863 |  -19.32 2544 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kyra Webb                 =  -1.89       85  |   -1.80 2854 |   -0.09 1625 |  -16.92 2428 |  Hawaii
2592  McKayla Miller            =  -1.90      168  |   -0.97 2461 |   -0.92 2484 |  -15.97 2378 |  Lipscomb
2593  Yasmeen Brightwell        =  -1.90       91  |   -0.59 2099 |   -1.31 2711 |  -27.17 2775 |  Presbyterian
2594  Elliott Jessup            =  -1.90      102  |   -1.66 2826 |   -0.23 1787 |  -23.50 2694 |  Alabama St.
2595  Reese Downey              =  -1.90      230  |   -1.34 2695 |   -0.56 2156 |  -20.46 2587 |  FDU
2596  Olivia Poulivaati         =  -1.91      114  |   -0.73 2248 |   -1.17 2642 |  -19.63 2557 |  Nevada
2597  Kamryn Wilson             =  -1.91      149  |   -0.92 2422 |   -0.99 2519 |  -20.15 2572 |  Lamar University
2598  Simone Pugh-Greaves       =  -1.91       66  |   -1.65 2824 |   -0.26 1821 |  -30.38 2844 |  New Haven
2599  Madison Butcher           =  -1.91       95  |   -1.07 2521 |   -0.84 2415 |  -29.70 2828 |  Cal Poly
2600  Simone Lewis              =  -1.92       73  |   -1.09 2536 |   -0.83 2406 |  -21.61 2621 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Naima Diawara             =  -1.92      118  |   -0.68 2195 |   -1.24 2683 |  -15.83 2368 |  Detroit Mercy
2602  Kailey Kalet              =  -1.92      129  |   -0.29 1759 |   -1.64 2822 |   -9.87 2049 |  Loyola Maryland
2603  Mallory McQuietor         =  -1.93      139  |   -1.12 2560 |   -0.80 2370 |  -21.01 2605 |  Denver
2604  Kennedy Moore             =  -1.93       76  |   -0.84 2348 |   -1.09 2587 |  -28.82 2804 |  Montana
2605  Zoe Newland               =  -1.93      192  |   -0.53 2016 |   -1.40 2745 |  -17.28 2445 |  Southeast Mo. St.
2606  Carlotta Cocuzza          =  -1.93       61  |   -0.55 2042 |   -1.38 2739 |  -26.44 2764 |  CSUN
2607  Laila Tull                =  -1.94      125  |   -1.55 2791 |   -0.39 1976 |  -15.89 2375 |  Gardner-Webb
2608  Maliyah Lofton            =  -1.94      122  |   -2.04 2903 |   +0.10 1399 |   -9.26 2009 |  Mercer
2609  Janette Aarnio            =  -1.95      170  |   -0.85 2366 |   -1.10 2593 |  -20.35 2579 |  UTRGV
2610  Mani Piljevic             =  -1.95      129  |   -1.44 2741 |   -0.51 2101 |  -16.86 2422 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Taniya Lawson             =  -1.96      108  |   -1.19 2608 |   -0.76 2336 |  -37.68 2920 |  Southern U.
2612  Hillary Offing            =  -1.96       95  |   -0.88 2393 |   -1.08 2577 |  -20.55 2593 |  Valparaiso
2613  Sidney Skrobot            =  -1.96       75  |   -1.97 2889 |   +0.00 1524 |  -18.45 2505 |  Western Ill.
2614  Londyn Walker             =  -1.96      155  |   -1.64 2822 |   -0.32 1900 |  -21.61 2622 |  Alabama St.
2615  Jah'Naesia Spiers         =  -1.96       81  |   -1.49 2759 |   -0.48 2068 |  -18.95 2534 |  Mercer
2616  MADDIE.PENNEY             =  -1.97      124  |   -0.95 2447 |   -1.02 2542 |  -24.60 2720 |  UT Martin
2617  Lily Esparza              =  -1.97       61  |   -1.00 2476 |   -0.98 2511 |  -36.90 2913 |  Denver
2618  Yonta Vaughn              =  -1.98      174  |   -1.54 2786 |   -0.43 2027 |  -31.59 2862 |  Morgan St.
2619  Deniya Thornton           =  -1.98      123  |   -1.30 2666 |   -0.68 2281 |  -36.55 2908 |  Southern U.
2620  Elise Jaeger              =  -1.98      193  |   -0.74 2258 |   -1.24 2684 |  -16.34 2399 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Mariah Reed-Jones         =  -1.98       89  |   -1.25 2636 |   -0.73 2319 |  -30.19 2837 |  Mississippi Val.
2622  Macy Wike                 =  -1.99       62  |   -0.02 1503 |   -1.96 2910 |  -23.88 2702 |  USC Upstate
2623  Janiya Murphy             =  -1.99       58  |   -0.54 2024 |   -1.45 2772 |  -50.78 2985 |  Prairie View
2624  Jakyra Jackson            =  -1.99      160  |   -1.17 2592 |   -0.81 2385 |  -18.70 2523 |  Ark.-Pine Bluff
2625  Abby Eller                =  -1.99       98  |   -1.50 2770 |   -0.49 2073 |  -18.95 2535 |  Wofford
2626  Rosie Akot                =  -1.99       85  |   -1.38 2716 |   -0.61 2205 |  -27.96 2790 |  Long Beach St.
2627  Chloe Donnell             =  -1.99      114  |   -0.75 2265 |   -1.24 2685 |  -32.18 2869 |  Northwestern St.
2628  Erika Mace                =  -2.00      203  |   -0.86 2370 |   -1.14 2623 |  -18.58 2517 |  San Jose St.
2629  Olivia Hilliard           =  -2.01       88  |   -1.03 2493 |   -0.98 2516 |  -16.77 2420 |  East Carolina
2630  Lila Posthuma             =  -2.01      120  |   -0.43 1920 |   -1.58 2808 |  -15.06 2324 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Noemi Arvai               =  -2.02      141  |   -1.23 2628 |   -0.79 2353 |  -20.76 2598 |  Long Beach St.
2632  Danyelle London           =  -2.02       70  |   -0.89 2402 |   -1.13 2614 |  -10.68 2099 |  UIC
2633  Gabby Sweeney             =  -2.02      158  |   -1.82 2859 |   -0.21 1754 |  -11.57 2147 |  Rider
2634  Anise Geiger              =  -2.02      117  |   +0.44 1049 |   -2.46 2961 |  -33.80 2889 |  Delaware St.
2635  Paris Locke               =  -2.02      111  |   -1.54 2784 |   -0.49 2074 |  -22.52 2657 |  N.C. A&T
2636  Hailey Buckman            =  -2.03      212  |   -0.27 1746 |   -1.75 2852 |  -17.52 2458 |  Southeast Mo. St.
2637  Megan Sias                =  -2.03      149  |   -0.40 1882 |   -1.63 2820 |  -24.25 2712 |  Stonehill
2638  Mariah Hardy              =  -2.03       94  |   -1.33 2692 |   -0.70 2294 |  -12.98 2205 |  Bucknell
2639  Mya Crawford              =  -2.03      128  |   -1.05 2501 |   -0.99 2520 |  -14.72 2303 |  Drake
2640  Sophia Zufelt             =  -2.04      140  |   -0.85 2358 |   -1.19 2653 |  -18.25 2498 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Kinley Paterson           =  -2.05       83  |   -0.73 2252 |   -1.31 2715 |  -20.41 2583 |  USC Upstate
2642  Nykira Arrington          =  -2.05       66  |   -1.31 2679 |   -0.74 2326 |  -30.14 2836 |  Queens (NC)
2643  Tocarra Johnson           =  -2.06       61  |   -1.26 2642 |   -0.80 2363 |  -23.77 2700 |  Winthrop
2644  Riley Stoker              =  -2.06       59  |   -0.11 1590 |   -1.95 2903 |  -22.30 2646 |  App State
2645  Grace Okih                =  -2.07      100  |   -0.78 2285 |   -1.29 2706 |  -28.97 2807 |  Wright St.
2646  Avery Simmons             =  -2.07       93  |   -0.81 2325 |   -1.25 2691 |  -14.52 2295 |  Loyola Maryland
2647  Gwendlyn McGrew           =  -2.07      173  |   -0.50 1985 |   -1.57 2804 |  -17.29 2446 |  UIW
2648  Zoie Lofton               =  -2.07       65  |   -1.54 2785 |   -0.53 2127 |  -37.84 2922 |  Stetson
2649  Paula Acin                =  -2.07       74  |   -2.15 2917 |   +0.08 1430 |  -26.25 2760 |  FIU
2650  Kenaya Klintman           =  -2.07      177  |   -0.61 2117 |   -1.47 2777 |  -12.99 2207 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Claudia Crespo Sanchez    =  -2.07      160  |   -1.00 2474 |   -1.08 2579 |  -25.63 2742 |  Merrimack
2652  CC Quigley                =  -2.08       63  |   -1.56 2793 |   -0.52 2114 |  -25.29 2736 |  Lipscomb
2653  Kambili Nelson            =  -2.08       91  |   -0.94 2437 |   -1.14 2620 |  -29.05 2809 |  Mississippi Val.
2654  Keanna Coburn             =  -2.08       86  |   -0.97 2460 |   -1.11 2606 |  -32.32 2872 |  Mississippi Val.
2655  Jaida Helm                =  -2.08      118  |   -0.70 2226 |   -1.38 2741 |  -31.22 2856 |  Delaware St.
2656  Oliwia Pelka              =  -2.09      155  |   -0.21 1682 |   -1.87 2884 |  -22.71 2665 |  Eastern Mich.
2657  Taylor Donaldson          =  -2.09      142  |   -1.41 2730 |   -0.68 2273 |  -20.26 2577 |  Wyoming
2658  Alecia Doyle              =  -2.09      115  |   -1.90 2871 |   -0.19 1726 |  -16.23 2391 |  NIU
2659  Maya Layton               =  -2.09      161  |   -1.74 2839 |   -0.35 1935 |  -24.91 2727 |  Northern Ky.
2660  Jarius Powers             =  -2.09      182  |   -1.67 2828 |   -0.43 2017 |  -16.18 2389 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Lexi Castator             =  -2.10      125  |   -1.19 2602 |   -0.91 2469 |  -15.20 2332 |  USC Upstate
2662  Paige Engels              =  -2.10       69  |   -1.06 2511 |   -1.04 2558 |  -28.98 2808 |  Cornell
2663  Celina Vilcinskas         =  -2.10      137  |   -1.93 2877 |   -0.17 1709 |  -24.28 2714 |  Charleston So.
2664  Mia Jordan                =  -2.10      100  |   -0.87 2378 |   -1.24 2678 |  -20.18 2573 |  Fla. Atlantic
2665  Mya Mayberry              =  -2.11       76  |   -0.94 2439 |   -1.16 2636 |  -22.66 2662 |  North Florida
2666  Alexis Swillis            =  -2.11      119  |   -1.52 2778 |   -0.59 2181 |  -20.50 2590 |  Nevada
2667  Karsyn Norman             =  -2.11      209  |   -0.50 1976 |   -1.62 2816 |  -18.20 2497 |  Ball St.
2668  Sidni Middleton           =  -2.11      141  |   -0.41 1901 |   -1.70 2842 |  -21.27 2609 |  UT Martin
2669  Acacia Hayes              =  -2.12      129  |   -0.83 2346 |   -1.29 2705 |  -28.11 2796 |  Utah St.
2670  Merit Innocent            =  -2.13      167  |   -0.55 2051 |   -1.57 2806 |  -30.53 2846 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Asha Walker               =  -2.13       75  |   -1.30 2670 |   -0.83 2408 |  -31.96 2867 |  A&M-Corpus Christi
2672  Amarah Streiff            =  -2.13      135  |   -1.45 2744 |   -0.68 2283 |  -15.04 2323 |  Colgate
2673  Brooke Murrell            =  -2.13      147  |   -1.09 2532 |   -1.05 2562 |  -22.82 2673 |  Denver
2674  Ella Pelletier            =  -2.14      211  |   -0.46 1943 |   -1.68 2837 |  -19.17 2540 |  Stonehill
2675  Ne'vaeh Buntley           =  -2.15      134  |   -0.16 1626 |   -1.99 2911 |  -21.92 2631 |  Jackson St.
2676  Danaeja Romero- Ah Sam    =  -2.15      149  |   -0.83 2344 |   -1.33 2719 |  -15.18 2329 |  Georgia St.
2677  Yazmin Edwards            =  -2.16      111  |   -1.64 2819 |   -0.52 2119 |  -13.95 2267 |  UMass Lowell
2678  Karrell Greene            =  -2.16       75  |   -0.97 2457 |   -1.20 2656 |  -31.43 2859 |  Alabama St.
2679  Amaya Harris              =  -2.17      133  |   -1.14 2578 |   -1.03 2548 |  -32.23 2870 |  N.C. Central
2680  Dalanna Carter            =  -2.17      215  |   -0.79 2299 |   -1.38 2740 |   -8.81 1988 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Claudia Marina Gonzalez   =  -2.17      167  |   -1.50 2771 |   -0.67 2265 |  -22.12 2638 |  Merrimack
2682  Draya Wacker              =  -2.17      110  |   -0.48 1960 |   -1.70 2840 |  -11.65 2154 |  Weber St.
2683  Jolie Mantz               =  -2.18      104  |   -1.17 2594 |   -1.00 2534 |  -17.46 2454 |  South Alabama
2684  Briana Young              =  -2.18       73  |   -0.74 2254 |   -1.44 2764 |  -17.55 2460 |  Buffalo
2685  Natiah Nelson             =  -2.19      185  |   -1.55 2789 |   -0.64 2238 |  -10.06 2070 |  Toledo
2686  Teniesha Clarke           =  -2.19      119  |   -0.77 2281 |   -1.41 2750 |  -16.04 2382 |  Akron
2687  Kamryn McLaurin           =  -2.19      137  |   -1.12 2555 |   -1.07 2573 |  -22.51 2656 |  UTRGV
2688  Ane Valle                 =  -2.20      158  |   -1.20 2610 |   -0.99 2529 |  -22.05 2636 |  FDU
2689  Stella Allison            =  -2.20      148  |   -1.12 2549 |   -1.08 2582 |  -29.94 2830 |  Northwestern St.
2690  Emerson Thompson          =  -2.20      168  |   -1.15 2579 |   -1.06 2566 |  -18.69 2522 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Grecia Ferrer Leal        =  -2.21      158  |   -2.29 2934 |   +0.08 1424 |  -15.73 2363 |  FIU
2692  Jordan Jackson            =  -2.21      182  |   -0.30 1775 |   -1.91 2889 |  -27.31 2778 |  Houston Christian
2693  Jaela Smith               =  -2.21      132  |   -1.05 2506 |   -1.16 2628 |  -29.73 2829 |  Alcorn
2694  Kati Ollilainen           =  -2.21      172  |   -1.60 2810 |   -0.61 2201 |  -18.54 2514 |  Wyoming
2695  Rhianna Battles           =  -2.21       93  |   -1.14 2576 |   -1.07 2576 |  -27.57 2783 |  Jackson St.
2696  Aaliyah Gayles            =  -2.21      138  |   -0.57 2069 |   -1.65 2827 |  -30.54 2847 |  Utah St.
2697  Taylor Swanson            =  -2.21      119  |   -1.36 2704 |   -0.86 2426 |  -23.38 2690 |  UC Riverside
2698  Cece Bonner               =  -2.21      169  |   -0.46 1944 |   -1.76 2853 |  -18.03 2490 |  Oakland
2699  Bray'ana Miles            =  -2.22      179  |   -1.89 2867 |   -0.32 1902 |  -18.36 2501 |  Coppin St.
2700  Aitana Rosello Lopez      =  -2.22       63  |   -0.94 2434 |   -1.28 2703 |  -34.13 2891 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Lihi Azouri               =  -2.22      117  |   -0.81 2326 |   -1.40 2747 |  -17.63 2465 |  Saint Mary's (CA)
2702  Fleur Gamal               =  -2.23      108  |   -2.09 2909 |   -0.13 1668 |  -19.84 2562 |  Colgate
2703  Colleen Besachio          =  -2.23       95  |   -1.00 2472 |   -1.24 2676 |  -17.27 2444 |  Rider
2704  Liv Blomkvist             =  -2.23      124  |   -1.16 2589 |   -1.07 2575 |  -22.59 2658 |  Wyoming
2705  Aliyah Collins            =  -2.25      192  |   -0.29 1762 |   -1.96 2909 |  -32.38 2874 |  Southeastern La.
2706  Olivia Borsutzki          =  -2.25      194  |   -2.01 2899 |   -0.24 1795 |  -22.98 2680 |  Merrimack
2707  Jordan Brooks             =  -2.26       78  |   -1.86 2864 |   -0.40 1984 |  -25.32 2737 |  Gardner-Webb
2708  Aaliyah Youngblood        =  -2.26      202  |   -0.33 1818 |   -1.93 2893 |   -5.88 1808 |  Indiana St.
2709  Liem Bastekar             =  -2.27       72  |   -1.34 2698 |   -0.92 2480 |  -37.06 2917 |  Niagara
2710  Chloe Sisco               =  -2.27      101  |   -1.68 2831 |   -0.58 2173 |  -24.94 2728 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Morgan Boyd               =  -2.27      114  |   -0.34 1825 |   -1.93 2895 |  -25.95 2750 |  McNeese
2712  Shun'teria Anumele        =  -2.27      100  |   -1.15 2580 |   -1.13 2612 |  -26.14 2756 |  Alabama A&M
2713  Rebecca Moors             =  -2.28      178  |   -0.45 1931 |   -1.83 2869 |  -14.37 2290 |  Hawaii
2714  Amaya Shaw                =  -2.28       92  |   -1.45 2743 |   -0.83 2409 |  -23.15 2684 |  UNC Asheville
2715  Annika Corcoran           =  -2.28      133  |   -1.57 2801 |   -0.71 2298 |  -12.31 2178 |  Cleveland St.
2716  NyAsia McKelvey           =  -2.28      128  |   -2.35 2942 |   +0.07 1440 |  -18.38 2502 |  Central Conn. St.
2717  Adlee Blacklock           =  -2.29      193  |   -0.92 2418 |   -1.37 2735 |  -20.39 2581 |  San Jose St.
2718  Jana Nogues               =  -2.29      188  |   -1.19 2606 |   -1.10 2595 |  -16.74 2419 |  Valparaiso
2719  Nevaeh Dickman            =  -2.29      261  |   -0.85 2357 |   -1.45 2771 |  -15.56 2347 |  Eastern Ill.
2720  Kayla Solomon             =  -2.30      151  |   -2.03 2901 |   -0.27 1829 |  -11.29 2134 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Isys Dunphy               =  -2.30       65  |   -1.50 2764 |   -0.80 2367 |  -29.96 2831 |  Central Conn. St.
2722  Remy Hearn                =  -2.30      164  |   -0.85 2368 |   -1.45 2770 |  -28.09 2795 |  Houston Christian
2723  Madison Johnson           =  -2.30       86  |   -2.00 2895 |   -0.30 1880 |  -27.14 2774 |  CSU Bakersfield
2724  Ana Conde                 =  -2.30       79  |   -0.45 1932 |   -1.86 2877 |  -32.04 2868 |  Denver
2725  Julia Webster             =  -2.31      127  |   -1.59 2805 |   -0.72 2309 |  -24.25 2711 |  Stonehill
2726  Mahogany Cottingham       =  -2.31      120  |   -2.51 2954 |   +0.19 1286 |  -30.02 2834 |  Delaware St.
2727  Kyori Lloyd               =  -2.32      112  |   -1.74 2840 |   -0.57 2163 |  -23.38 2689 |  UC Riverside
2728  Kaelyn Flowers            =  -2.32      145  |   -0.51 1999 |   -1.81 2861 |  -17.14 2437 |  Kennesaw St.
2729  Kristen Johnson           =  -2.32      131  |   -0.81 2322 |   -1.51 2787 |  -25.87 2747 |  Florida A&M
2730  Lanae Riley               =  -2.32      162  |   -1.16 2585 |   -1.16 2635 |  -23.60 2695 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Haylie Adamski            =  -2.32      182  |   -1.95 2885 |   -0.37 1963 |  -13.61 2247 |  Lafayette
2732  Arene Iyekekpolor         =  -2.32      109  |   -1.22 2620 |   -1.11 2597 |  -30.95 2852 |  Alcorn
2733  Aliza Murray              =  -2.34      118  |   -1.80 2855 |   -0.54 2131 |  -30.25 2839 |  UMES
2734  Giselle Dogan             =  -2.34       80  |   -1.34 2694 |   -1.01 2535 |  -18.50 2509 |  SIUE
2735  Skyla Mastronardi         =  -2.34      108  |   -1.32 2686 |   -1.02 2546 |  -15.84 2370 |  William & Mary
2736  Azjah Reeves              =  -2.35      126  |   -1.37 2709 |   -0.98 2513 |  -24.14 2708 |  Presbyterian
2737  Kenedie Haruna            =  -2.35      137  |   -1.27 2646 |   -1.08 2581 |  -24.05 2706 |  Niagara
2738  Izabella Asp              =  -2.35      117  |   -0.85 2356 |   -1.50 2786 |  -14.20 2281 |  UMass Lowell
2739  Meja Jägerskog            =  -2.35      100  |   +0.03 1452 |   -2.38 2954 |  -12.89 2204 |  Vermont
2740  Kaylee Ward               =  -2.35      131  |   -0.47 1957 |   -1.88 2885 |  -25.98 2752 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jessica Wangolo           =  -2.36       63  |   -1.28 2654 |   -1.08 2578 |  -42.36 2956 |  Le Moyne
2742  Kaylani Polk              =  -2.36      162  |   -1.16 2590 |   -1.20 2658 |  -20.42 2584 |  UC Riverside
2743  Makayla Roberson          =  -2.39      183  |   -1.41 2727 |   -0.98 2515 |  -21.09 2607 |  Samford
2744  Sophia Ross               =  -2.39       60  |   -1.49 2760 |   -0.90 2462 |  -29.53 2824 |  UNC Asheville
2745  Allia von Schlegell       =  -2.39      184  |   -1.21 2612 |   -1.18 2652 |  -17.22 2440 |  Valparaiso
2746  London Gamble             =  -2.39      148  |   -1.36 2706 |   -1.03 2552 |  -21.01 2606 |  UC Riverside
2747  Wesleigh Fergsuon         =  -2.40      100  |   -0.90 2408 |   -1.49 2783 |  -31.67 2864 |  Mount St. Mary's
2748  Marley Jeffers            =  -2.40      147  |   -1.77 2848 |   -0.63 2231 |  -29.09 2810 |  UMES
2749  Mia Brockmeyer            =  -2.42       59  |   -1.55 2792 |   -0.87 2435 |  -31.95 2866 |  Colgate
2750  Eryn McKinzie             =  -2.42      125  |   -0.17 1638 |   -2.25 2944 |  -41.11 2945 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Lydia Cajuste             =  -2.42       67  |   -0.96 2452 |   -1.46 2776 |  -32.49 2876 |  SFA
2752  Alyssa Bowen              =  -2.43      142  |   -0.84 2355 |   -1.58 2809 |  -19.71 2560 |  Utah Tech
2753  Hana Abdel Aal            =  -2.43      126  |   -0.99 2470 |   -1.43 2759 |  -32.25 2871 |  Bellarmine
2754  Camryn Golston            =  -2.43      130  |   +0.75  782 |   -3.18 2993 |  -17.72 2473 |  South Alabama
2755  Cadence Dykstra           =  -2.43      275  |   -2.33 2940 |   -0.10 1628 |  -14.66 2299 |  Lindenwood
2756  Aretha Linger             =  -2.44      167  |   -1.28 2657 |   -1.15 2627 |  -22.02 2634 |  Presbyterian
2757  Kayla Sullivan            =  -2.44       75  |   -1.03 2494 |   -1.41 2748 |  -29.22 2815 |  Kennesaw St.
2758  Shaine Parker             =  -2.44       89  |   -1.56 2795 |   -0.88 2443 |  -42.89 2961 |  Southeastern La.
2759  Kendall Dykstra           =  -2.45      135  |   -0.71 2235 |   -1.73 2848 |  -21.10 2608 |  Utah Tech
2760  Indiya Bowen              =  -2.45      202  |   -1.42 2735 |   -1.02 2547 |  -17.81 2479 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Juliana Aragon            =  -2.45      158  |   +0.03 1455 |   -2.48 2963 |  -15.19 2330 |  Cal St. Fullerton
2762  Jayda Maves               =  -2.45       96  |   -1.79 2851 |   -0.66 2252 |  -21.66 2623 |  North Dakota
2763  Lilah Turnbull            =  -2.45      112  |   -2.47 2952 |   +0.02 1513 |  -38.52 2929 |  Central Mich.
2764  Kennedi Alexander         =  -2.46      130  |   -1.13 2572 |   -1.32 2717 |  -24.08 2707 |  Lamar University
2765  Iriona Gravley            =  -2.46      107  |   -0.89 2400 |   -1.57 2803 |  -35.91 2903 |  FDU
2766  Kate Allard               =  -2.46      192  |   -0.38 1855 |   -2.08 2924 |  -10.04 2067 |  Boston U.
2767  Dalayja Hurt-Floyd        =  -2.46      117  |   -1.63 2818 |   -0.83 2402 |  -40.63 2940 |  Southern U.
2768  Ahmani Klabunde           =  -2.47      100  |   -0.54 2036 |   -1.93 2896 |  -27.31 2779 |  Queens (NC)
2769  Myla Benton               =  -2.47       96  |   -1.50 2769 |   -0.97 2507 |  -13.95 2266 |  Temple
2770  Julieta Ceja              =  -2.48      196  |   -1.47 2752 |   -1.01 2536 |  -14.79 2310 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Lexi Salazar              =  -2.48      137  |   -1.12 2551 |   -1.37 2732 |  -16.28 2394 |  American
2772  Grace Lanier              =  -2.49      195  |   -0.85 2367 |   -1.64 2821 |  -13.72 2256 |  Georgia St.
2773  Saoirse Smart             =  -2.49       80  |   -1.70 2835 |   -0.79 2355 |  -31.33 2858 |  Presbyterian
2774  Olivia Smith              =  -2.50      228  |   -0.83 2342 |   -1.68 2836 |  -20.48 2589 |  UT Martin
2775  Payton Futch              =  -2.53      109  |   -1.60 2809 |   -0.92 2483 |  -21.54 2617 |  Little Rock
2776  Makylah Moore             =  -2.53      154  |   -1.27 2645 |   -1.26 2697 |  -29.66 2827 |  UMES
2777  ADENA.WEBSTER             =  -2.53      153  |   -1.82 2860 |   -0.71 2297 |  -17.19 2438 |  South Carolina St.
2778  Saray White               =  -2.53       85  |   -0.58 2090 |   -1.95 2905 |  -25.24 2734 |  CSUN
2779  Praise Matthews           =  -2.53       81  |   -2.39 2945 |   -0.15 1685 |  -36.79 2911 |  Le Moyne
2780  LaNicia Parker            =  -2.55      154  |   -2.64 2968 |   +0.08 1421 |  -18.41 2504 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Angel Wilkinson           =  -2.56      177  |   -2.66 2971 |   +0.10 1398 |  -15.66 2355 |  Grambling
2782  Lauren Walker             =  -2.56       99  |   -1.50 2767 |   -1.06 2568 |  -23.94 2704 |  UNI
2783  Kaylynn Janes             =  -2.56      125  |   -2.42 2947 |   -0.14 1682 |  -22.71 2663 |  UNI
2784  Ashari Cassell            =  -2.56       99  |   -0.54 2033 |   -2.02 2918 |  -23.09 2682 |  Cal St. Fullerton
2785  Cici Hernandez            =  -2.57      178  |   -0.70 2219 |   -1.87 2881 |  -16.50 2408 |  Mercyhurst
2786  Kyleigh Brown             =  -2.57      232  |   -0.37 1850 |   -2.20 2938 |  -15.03 2322 |  Portland St.
2787  Kenadi Banks              =  -2.57       95  |   -1.10 2544 |   -1.47 2779 |  -40.96 2943 |  N.C. Central
2788  Helen Holley              =  -2.58      103  |   -0.40 1887 |   -2.17 2936 |  -27.85 2784 |  Ball St.
2789  Heidi Smith               =  -2.58      193  |   -1.64 2821 |   -0.94 2489 |  -22.43 2652 |  Morehead St.
2790  Reese Roggenburk          =  -2.59      180  |   -1.24 2634 |   -1.35 2726 |  -22.49 2654 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  LeAire Nicks              =  -2.60       95  |   -1.38 2714 |   -1.22 2670 |  -22.74 2669 |  Norfolk St.
2792  Jawelle Daquin            =  -2.60       92  |   -2.16 2918 |   -0.44 2030 |  -43.35 2964 |  Central Mich.
2793  Annarose Tyre             =  -2.60      169  |   -0.75 2266 |   -1.85 2873 |  -19.01 2537 |  West Florida
2794  Layke Fields              =  -2.60       77  |   -2.56 2961 |   -0.05 1577 |  -28.21 2797 |  Mercyhurst
2795  Mihjae Hayes              =  -2.61      224  |   -1.89 2868 |   -0.72 2306 |  -30.20 2838 |  Morgan St.
2796  Favour Anyaele            =  -2.61      138  |   -2.43 2949 |   -0.18 1717 |  -26.83 2771 |  Stetson
2797  Jasmine Felton            =  -2.61      261  |   -1.01 2480 |   -1.60 2814 |  -15.77 2364 |  Campbell
2798  Dylan Swindle             =  -2.62      158  |   -0.18 1649 |   -2.44 2958 |  -16.43 2407 |  Cal St. Fullerton
2799  Janai Jordan              =  -2.62      135  |   -1.80 2852 |   -0.81 2386 |  -21.59 2620 |  West Florida
2800  Amy Pateman               =  -2.63       84  |   -1.10 2541 |   -1.53 2793 |  -29.46 2820 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Joy Osigwe                =  -2.63      109  |   -0.59 2094 |   -2.05 2920 |  -23.94 2703 |  Fordham
2802  Erica Hall                =  -2.64      201  |   -1.32 2683 |   -1.32 2716 |  -16.04 2383 |  Mercyhurst
2803  Achol Agok                =  -2.64      168  |   -2.90 2981 |   +0.27 1195 |  -10.43 2088 |  UMass Lowell
2804  Avery Blue                =  -2.64       86  |   -2.07 2907 |   -0.56 2151 |  -38.14 2926 |  Wagner
2805  Chloe Gannon              =  -2.64      123  |   -1.31 2681 |   -1.33 2720 |  -21.98 2633 |  Southern Ind.
2806  Valentina Vrcan           =  -2.64      176  |   -1.38 2717 |   -1.26 2695 |  -15.17 2328 |  Central Conn. St.
2807  Avary Brewer              =  -2.65       70  |   -1.81 2857 |   -0.84 2414 |  -38.43 2927 |  Samford
2808  Taziya Harris             =  -2.66      103  |   -1.26 2641 |   -1.40 2743 |  -26.77 2769 |  Alabama A&M
2809  Janessa Williams          =  -2.66      222  |   -1.48 2756 |   -1.18 2650 |  -19.19 2543 |  LIU
2810  Ashley Buragas            =  -2.67      138  |   -1.55 2790 |   -1.12 2608 |  -30.32 2841 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Daniella Matus            =  -2.67       76  |   -1.09 2533 |   -1.58 2807 |  -27.48 2782 |  Delaware
2812  Taryn Thompson            =  -2.67       72  |   -2.15 2916 |   -0.52 2113 |  -29.61 2826 |  Gardner-Webb
2813  Nyodie Guerard            =  -2.68      152  |   -2.14 2913 |   -0.54 2133 |  -29.52 2823 |  Mount St. Mary's
2814  Raven LeXander            =  -2.69      110  |   -2.43 2948 |   -0.26 1820 |  -27.97 2792 |  Stetson
2815  Safiyah Sugapong          =  -2.69       85  |   -1.48 2755 |   -1.21 2665 |  -30.39 2845 |  Denver
2816  Dessirae Ulmer            =  -2.69       77  |   -0.79 2297 |   -1.90 2887 |  -41.29 2948 |  Cal Poly
2817  Hana Predojevic           =  -2.69      186  |   -0.58 2086 |   -2.11 2928 |  -20.23 2576 |  Campbell
2818  Jah'Nae Stevens           =  -2.69       91  |   -0.91 2410 |   -1.79 2856 |  -25.48 2738 |  Central Conn. St.
2819  Kailyn Berry              =  -2.70      114  |   -0.95 2443 |   -1.75 2851 |  -26.79 2770 |  Long Beach St.
2820  Abigail Shoff             =  -2.70      176  |   -1.14 2574 |   -1.56 2800 |  -16.13 2387 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Tove Caesar               =  -2.71      138  |   -1.29 2660 |   -1.42 2753 |  -33.12 2881 |  Houston Christian
2822  Sydnie Rodriguez          =  -2.71      143  |   -1.82 2858 |   -0.89 2455 |  -25.23 2733 |  San Jose St.
2823  Mariam Alowonle           =  -2.72       64  |   -2.01 2897 |   -0.71 2296 |  -39.75 2933 |  Grambling
2824  Lucia Chico Fernandez     =  -2.72       67  |   -0.96 2448 |   -1.76 2855 |  -40.23 2937 |  Long Beach St.
2825  Neta Mayshar              =  -2.73       88  |   -1.39 2720 |   -1.34 2722 |  -16.35 2402 |  Vermont
2826  Sara Basaran              =  -2.74      166  |   -1.06 2509 |   -1.68 2838 |  -25.94 2749 |  Northern Ky.
2827  Madison Holden            =  -2.74      178  |   -1.10 2543 |   -1.64 2824 |  -16.33 2397 |  Grambling
2828  Rayne Durant              =  -2.75      163  |   -1.51 2777 |   -1.23 2675 |  -13.86 2264 |  Howard
2829  Katarina Veljovic         =  -2.76      173  |   -1.50 2768 |   -1.26 2694 |  -29.26 2816 |  Niagara
2830  Ebere Egbirika            =  -2.77      121  |   -1.32 2687 |   -1.45 2767 |  -29.11 2812 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Tanavia Turpin            =  -2.77      167  |   -1.96 2886 |   -0.81 2382 |  -21.53 2616 |  New Haven
2832  Mireia Jurado             =  -2.78      206  |   -1.16 2588 |   -1.62 2817 |  -15.09 2325 |  Loyola Chicago
2833  JADORE.HAYES.HAYES        =  -2.78       89  |   -1.78 2849 |   -1.00 2533 |  -23.34 2687 |  South Carolina St.
2834  Nikki Stanic              =  -2.78       89  |   -1.42 2732 |   -1.36 2731 |  -37.23 2918 |  Houston Christian
2835  Marina Artero             =  -2.81      221  |   -1.36 2707 |   -1.44 2765 |  -21.88 2629 |  Evansville
2836  Avari Berry               =  -2.81      223  |   -1.41 2729 |   -1.40 2744 |  -21.00 2603 |  McNeese
2837  Tyler Jones               =  -2.81      171  |   -1.21 2616 |   -1.60 2813 |  -25.50 2740 |  UT Martin
2838  Laila Hankerson           =  -2.81      152  |   -1.92 2875 |   -0.89 2453 |  -17.69 2470 |  Colgate
2839  Madison Bush-Lewis        =  -2.82      136  |   -2.29 2933 |   -0.53 2123 |  -18.51 2511 |  Winthrop
2840  DeAvion Wilson            =  -2.82      223  |   -0.96 2453 |   -1.85 2876 |  -32.66 2878 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Konstantina Mantziori     =  -2.82      188  |   -1.45 2745 |   -1.37 2734 |  -18.61 2519 |  Lindenwood
2842  Laura Vera Ramirez        =  -2.83      153  |   -1.97 2891 |   -0.86 2424 |  -20.70 2596 |  New Haven
2843  Jahzara Leamon            =  -2.83       71  |   -2.32 2939 |   -0.51 2108 |  -47.21 2976 |  Morgan St.
2844  Kiyla Fowler              =  -2.84      110  |   -1.11 2546 |   -1.73 2849 |  -29.54 2825 |  Mount St. Mary's
2845  Ella Meabon               =  -2.84      182  |   -2.24 2927 |   -0.60 2194 |  -15.80 2365 |  Colgate
2846  Makayla Legette           =  -2.84      130  |   -1.62 2814 |   -1.22 2671 |  -19.40 2550 |  Gardner-Webb
2847  Tahjae Hawes              =  -2.85      122  |   -0.92 2425 |   -1.92 2891 |  -19.36 2547 |  Bethune-Cookman
2848  Nevaeh Williams           =  -2.85      122  |   -2.23 2926 |   -0.62 2220 |  -34.33 2892 |  Central Mich.
2849  Lily Deng Lual            =  -2.85       92  |   -2.20 2923 |   -0.65 2246 |  -41.48 2949 |  Niagara
2850  Lamaria Estridge          =  -2.87      168  |   -0.43 1921 |   -2.44 2959 |  -20.69 2595 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Karmen McDuffie           =  -2.87       76  |   -1.21 2613 |   -1.66 2832 |  -42.51 2959 |  Mount St. Mary's
2852  CHASE.THOMAS              =  -2.88      172  |   -2.59 2965 |   -0.30 1874 |  -13.12 2217 |  South Carolina St.
2853  Sierra Chambers           =  -2.88      143  |   -1.23 2625 |   -1.66 2830 |  -21.47 2614 |  Nevada
2854  Jayden Terry              =  -2.90      183  |   -0.67 2187 |   -2.22 2940 |  -24.73 2723 |  Wright St.
2855  Breana Delaney            =  -2.90      159  |   -1.54 2788 |   -1.36 2728 |  -25.69 2743 |  Stonehill
2856  Jada Johnson              =  -2.91       59  |   -0.55 2050 |   -2.35 2951 |  -45.70 2970 |  Wagner
2857  Gianna Nichols            =  -2.91      163  |   -1.25 2635 |   -1.66 2831 |  -29.51 2822 |  Le Moyne
2858  Shiriah Harris            =  -2.94       89  |   -2.48 2953 |   -0.46 2054 |  -24.84 2726 |  Gardner-Webb
2859  Maya McCorkle             =  -2.94      162  |   -2.19 2922 |   -0.75 2331 |  -30.27 2840 |  Delaware St.
2860  Evelyn Freeman            =  -2.94      137  |   -1.12 2550 |   -1.83 2867 |  -21.59 2619 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Nina Višnjevac            =  -2.94      148  |   -0.23 1701 |   -2.71 2979 |  -18.92 2533 |  American
2862  Kaitlyn Adams             =  -2.95      154  |   -1.80 2853 |   -1.15 2626 |  -38.94 2930 |  Texas Southern
2863  Kristen Kelly             =  -2.96      228  |   -2.34 2941 |   -0.61 2212 |  -22.73 2667 |  Merrimack
2864  Erin Henry                =  -2.97      114  |   -1.70 2834 |   -1.27 2702 |  -25.14 2732 |  ULM
2865  Kendal Moxey              =  -2.99      151  |   -1.04 2498 |   -1.94 2901 |  -30.55 2848 |  Le Moyne
2866  Bailey Burns              =  -3.00      132  |   -2.61 2967 |   -0.39 1979 |  -43.54 2965 |  Texas Southern
2867  Keelie Kronberger         =  -3.03      165  |   -1.56 2796 |   -1.47 2778 |  -23.12 2683 |  Oral Roberts
2868  Kayten Donley             =  -3.03      225  |   -1.38 2713 |   -1.65 2828 |  -21.69 2624 |  Oral Roberts
2869  Keona McGee               =  -3.04      190  |   -1.03 2492 |   -2.01 2915 |  -22.62 2659 |  Chicago St.
2870  Gaia Castelli             =  -3.05      141  |   -0.92 2423 |   -2.12 2932 |  -29.37 2819 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Sydney Huskey             =  -3.05       83  |   -1.43 2738 |   -1.62 2818 |  -41.58 2950 |  LIU
2872  Lea Nadolny               =  -3.07      120  |   -2.57 2964 |   -0.50 2083 |  -23.76 2699 |  ULM
2873  Jada Landers              =  -3.07      158  |   -1.96 2887 |   -1.11 2601 |  -35.64 2902 |  Texas Southern
2874  Jaida Cameron             =  -3.08       78  |   -1.54 2783 |   -1.55 2797 |  -42.41 2958 |  UMES
2875  Sydney Piekny             =  -3.10       75  |   -1.40 2726 |   -1.69 2839 |  -31.66 2863 |  North Dakota
2876  Agatha Agba               =  -3.10      110  |   -1.50 2766 |   -1.60 2812 |  -35.25 2898 |  Wagner
2877  Tacko Sy                  =  -3.11       70  |   -1.57 2799 |   -1.54 2795 |  -45.17 2969 |  Bellarmine
2878  Sophie Locatelli          =  -3.12      217  |   -2.30 2936 |   -0.82 2398 |  -22.78 2672 |  Stetson
2879  Cadence Johnson           =  -3.14      110  |   -1.79 2850 |   -1.34 2724 |  -25.50 2739 |  UAlbany
2880  Lauren Nelson             =  -3.14      124  |   -1.38 2711 |   -1.76 2854 |  -35.64 2901 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Hannah Fields             =  -3.14      174  |   -2.59 2966 |   -0.56 2147 |  -30.81 2850 |  Houston Christian
2882  Avery Kelley              =  -3.16      219  |   -0.64 2154 |   -2.52 2967 |  -22.63 2660 |  Evansville
2883  Laia Monclova             =  -3.16      208  |   -1.44 2740 |   -1.72 2845 |  -22.95 2678 |  Denver
2884  Jayla Koser               =  -3.18      150  |   -1.47 2750 |   -1.71 2843 |  -32.34 2873 |  Mount St. Mary's
2885  Victoria Baker            =  -3.18      205  |   -1.35 2700 |   -1.83 2868 |  -23.34 2686 |  Denver
2886  Joi Williams              =  -3.18      202  |   -2.94 2983 |   -0.25 1803 |  -24.19 2710 |  Merrimack
2887  Dzenifera Rieksta         =  -3.18      125  |   -1.93 2876 |   -1.26 2692 |  -33.23 2882 |  Northern Ky.
2888  Gabrielle Edo             =  -3.19      150  |   -1.32 2684 |   -1.87 2880 |  -40.06 2935 |  LSU New Orleans
2889  Triniti Ralston           =  -3.20      114  |   -2.00 2896 |   -1.20 2659 |  -36.65 2909 |  Bellarmine
2890  Dacarra Ward              =  -3.20      175  |   -1.04 2496 |   -2.16 2935 |  -23.35 2688 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Janna Dauer               =  -3.22       59  |   -1.69 2833 |   -1.52 2792 |  -49.47 2982 |  Wagner
2892  Yasmine Djibril           =  -3.24      159  |   -2.64 2969 |   -0.60 2195 |  -18.20 2496 |  Canisius
2893  Asia Keels                =  -3.24      115  |   -2.15 2915 |   -1.09 2591 |  -22.15 2639 |  Norfolk St.
2894  Ja'la Douglas             =  -3.25      163  |   -1.00 2477 |   -2.25 2943 |  -30.06 2835 |  Mississippi Val.
2895  Sydney Postell            =  -3.26       70  |   -1.33 2689 |   -1.93 2898 |  -48.49 2981 |  Le Moyne
2896  Alana Shields             =  -3.26       62  |   -0.71 2233 |   -2.55 2968 |  -63.04 2994 |  Prairie View
2897  Tajenae Gooden            =  -3.27      208  |   -0.55 2049 |   -2.71 2977 |  -37.29 2919 |  LSU New Orleans
2898  Lenora Nkangwen           =  -3.27       85  |   -1.85 2862 |   -1.42 2752 |  -43.64 2966 |  Mount St. Mary's
2899  Nahia Esnaola             =  -3.27      112  |   -1.68 2830 |   -1.59 2810 |  -36.28 2905 |  Wagner
2900  Kalise Hill               =  -3.27      151  |   -1.71 2837 |   -1.56 2801 |  -32.63 2877 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Ixana Winters             =  -3.28      225  |   -1.28 2656 |   -2.00 2913 |  -26.05 2754 |  Mississippi Val.
2902  Shani Clark               =  -3.28       71  |   -1.86 2865 |   -1.43 2755 |  -54.18 2990 |  Morgan St.
2903  Blessing Teamer           =  -3.30       79  |   -1.85 2863 |   -1.44 2766 |  -34.50 2894 |  Little Rock
2904  Natalie Huff              =  -3.31      157  |   -0.18 1643 |   -3.13 2992 |  -38.06 2923 |  Southeastern La.
2905  Skylah Kemp               =  -3.32      174  |   -1.62 2815 |   -1.70 2841 |  -30.86 2851 |  Delaware St.
2906  Alisha Nunley             =  -3.32      130  |   -2.81 2978 |   -0.52 2111 |  -42.15 2954 |  Southern U.
2907  Nicole Willardson         =  -3.33      116  |   -1.52 2780 |   -1.81 2862 |  -17.59 2461 |  Weber St.
2908  Jadaya Branch             =  -3.33      161  |   -0.96 2454 |   -2.37 2953 |  -39.06 2931 |  LSU New Orleans
2909  Sophia Priestley          =  -3.34      123  |   -2.16 2919 |   -1.18 2644 |  -35.31 2899 |  Wagner
2910  Sarah Hurley              =  -3.37      171  |   -0.62 2124 |   -2.76 2982 |  -15.91 2376 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Clara Glad                =  -3.38      236  |   -2.14 2914 |   -1.24 2677 |  -19.97 2564 |  Eastern Ill.
2912  Chloe Crawford            =  -3.38      123  |   -1.56 2794 |   -1.82 2866 |  -40.00 2934 |  N.C. Central
2913  Shaniyah McCarthy         =  -3.39      106  |   -0.67 2185 |   -2.72 2981 |  -36.99 2914 |  Florida A&M
2914  Zainab Olalekan           =  -3.40      100  |   -1.38 2719 |   -2.02 2917 |  -14.01 2270 |  UTEP
2915  Dasia Hyams               =  -3.40      196  |   -1.59 2806 |   -1.81 2864 |  -30.32 2842 |  Houston Christian
2916  Mackenzie Joseph          =  -3.41       92  |   -2.53 2959 |   -0.88 2441 |  -48.44 2980 |  LSU New Orleans
2917  Becca Milon               =  -3.42      126  |   -1.51 2774 |   -1.91 2888 |  -33.45 2884 |  Northwestern St.
2918  Kennedy Coles             =  -3.42      148  |   -1.36 2705 |   -2.06 2921 |  -31.03 2853 |  Niagara
2919  Krystal Haddock           =  -3.46      159  |   -2.31 2938 |   -1.16 2629 |  -26.23 2759 |  Presbyterian
2920  Liz Udeze                 =  -3.49       85  |   -1.19 2607 |   -2.30 2947 |  -33.27 2883 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Yar Manyiel               =  -3.53       93  |   -2.29 2935 |   -1.24 2682 |  -36.35 2907 |  Southeast Mo. St.
2922  Katie Leonard             =  -3.53      128  |   -0.93 2430 |   -2.59 2973 |  -22.49 2655 |  Cornell
2923  Jade Campbell             =  -3.57      130  |   -1.95 2884 |   -1.62 2819 |  -36.87 2912 |  Niagara
2924  Corynne Hauser            =  -3.57      127  |   -1.02 2488 |   -2.55 2970 |  -22.35 2649 |  Kent St.
2925  Lillian Merow             =  -3.58       90  |   -0.78 2282 |   -2.81 2986 |  -51.16 2987 |  Southeastern La.
2926  Leigha Acoff              =  -3.60      105  |   -1.75 2842 |   -1.85 2874 |  -40.86 2942 |  Bellarmine
2927  Marianah Achol            =  -3.60      165  |   -2.51 2955 |   -1.09 2585 |  -43.26 2963 |  Texas Southern
2928  Maddy Tauro               =  -3.61       85  |   -2.37 2944 |   -1.24 2681 |  -45.81 2971 |  Cal Poly
2929  Phoena Dadson             =  -3.61      103  |   -2.06 2906 |   -1.55 2799 |  -39.14 2932 |  Stonehill
2930  Iva Cholakoska            =  -3.61      155  |   -1.94 2881 |   -1.67 2834 |  -34.02 2890 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Shania Nichols            =  -3.64      154  |   -1.26 2639 |   -2.38 2955 |  -20.73 2597 |  Kennesaw St.
2932  Sami Mancini              =  -3.64      149  |   -1.83 2861 |   -1.81 2860 |  -34.64 2896 |  Utah St.
2933  Zara Sestan               =  -3.66      187  |   -2.75 2975 |   -0.91 2470 |  -31.09 2855 |  Charleston So.
2934  Mazzy O'Brien             =  -3.67      156  |   -2.79 2977 |   -0.88 2440 |  -27.18 2776 |  Chicago St.
2935  Kayce Hyman               =  -3.70      138  |   -1.90 2870 |   -1.80 2858 |  -36.68 2910 |  Bellarmine
2936  Nicora Patrick            =  -3.74      111  |   -1.92 2873 |   -1.82 2865 |  -27.89 2787 |  Central Conn. St.
2937  Fatime Seck               =  -3.77       63  |   -1.12 2557 |   -2.64 2974 |  -54.02 2989 |  Alcorn
2938  Coumba Keita              =  -3.79      108  |   -2.81 2979 |   -0.97 2505 |  -42.62 2960 |  Bellarmine
2939  Rylee Sagester            =  -3.79      192  |   -1.07 2524 |   -2.72 2980 |  -27.27 2777 |  Wright St.
2940  Anaja Hall                =  -3.80       92  |   -2.37 2943 |   -1.43 2760 |  -56.20 2993 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Eli Clark                 =  -3.81      167  |   -1.93 2879 |   -1.87 2883 |  -32.43 2875 |  Le Moyne
2942  Sierra Patricio           =  -3.81      190  |   -1.98 2893 |   -1.84 2870 |  -25.78 2745 |  Saint Peter's
2943  Skye Pepp                 =  -3.82      184  |   -1.96 2888 |   -1.86 2879 |  -31.33 2857 |  Delaware St.
2944  Noelle Hubert             =  -3.83      160  |   -2.18 2921 |   -1.65 2829 |  -31.49 2860 |  Northern Ky.
2945  Rylan Buschell            =  -3.84      121  |   -3.11 2988 |   -0.73 2316 |  -46.61 2974 |  Central Mich.
2946  Jamie Kent                =  -3.85      219  |   -1.91 2872 |   -1.94 2900 |  -25.06 2730 |  Merrimack
2947  Jacque Giron              =  -3.86       65  |   -1.39 2721 |   -2.47 2962 |  -67.08 2996 |  Prairie View
2948  Genesis Schneeberg        =  -3.89      191  |   -1.58 2804 |   -2.31 2949 |  -22.73 2668 |  Campbell
2949  Summer Davis              =  -3.91      163  |   -2.97 2984 |   -0.93 2487 |  -38.47 2928 |  Central Mich.
2950  Jayden Scott              =  -3.94      220  |   -1.39 2722 |   -2.55 2969 |  -24.38 2717 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Kaylie Carr               =  -3.97       73  |   -1.46 2746 |   -2.51 2966 |  -63.77 2995 |  Prairie View
2952  Alivia Landy              =  -3.99      136  |   -2.90 2980 |   -1.09 2588 |  -35.08 2897 |  Wagner
2953  Jazlyn Johnson            =  -4.07       84  |   -1.77 2847 |   -2.30 2948 |  -50.35 2984 |  Alcorn
2954  Niah Rhodes               =  -4.08      167  |   -0.51 1998 |   -3.57 2994 |  -30.61 2849 |  Florida A&M
2955  Alyssa Febres             =  -4.10      166  |   -2.01 2898 |   -2.10 2925 |  -27.92 2789 |  Presbyterian
2956  Chrishunti Walker         =  -4.12       88  |   -2.13 2911 |   -1.99 2912 |  -49.50 2983 |  Alcorn
2957  Courtney Swider           =  -4.14      156  |   -1.94 2880 |   -2.20 2939 |  -25.83 2746 |  Wofford
2958  Kaiden Kreinhagen         =  -4.15      224  |   -2.05 2905 |   -2.10 2926 |  -24.48 2718 |  Evansville
2959  Zaria Hurston             =  -4.20      132  |   -2.54 2960 |   -1.67 2833 |  -47.35 2978 |  Southern U.
2960  Bryana Block              =  -4.23      227  |   -3.12 2989 |   -1.11 2599 |  -28.87 2805 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Valentina Saric           =  -4.26      142  |   -2.69 2972 |   -1.57 2805 |  -37.04 2916 |  Mount St. Mary's
2962  Nihoa Dunn                =  -4.31      199  |   -1.51 2772 |   -2.80 2985 |  -21.28 2610 |  Portland St.
2963  Michaela Bogans           =  -4.33      192  |   -3.42 2993 |   -0.91 2466 |  -42.41 2957 |  Texas Southern
2964  Jillian Dingler           =  -4.36      230  |   -3.07 2985 |   -1.29 2707 |  -19.38 2549 |  Central Conn. St.
2965  Molly Masingale           =  -4.38      202  |   -2.74 2974 |   -1.64 2825 |  -22.71 2664 |  Wofford
2966  Sofia Ekh                 =  -4.41      189  |   -2.27 2931 |   -2.14 2933 |  -33.54 2886 |  Charleston So.
2967  Destinie Gordon           =  -4.44      186  |   -1.48 2754 |   -2.96 2990 |  -41.98 2953 |  LSU New Orleans
2968  Kayla Lindsey             =  -4.46      115  |   -3.10 2986 |   -1.36 2730 |  -33.64 2887 |  ULM
2969  Jalyn Moore               =  -4.51      243  |   -2.08 2908 |   -2.43 2957 |  -29.19 2814 |  Niagara
2970  Marisa Gant               =  -4.54      185  |   -2.27 2932 |   -2.27 2945 |  -28.75 2803 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Lauren Cummings           =  -4.60      158  |   -2.20 2924 |   -2.40 2956 |  -37.79 2921 |  Charleston So.
2972  Eva Andrews               =  -4.61      127  |   -2.13 2910 |   -2.49 2964 |  -40.21 2936 |  Mount St. Mary's
2973  Natalie Barnes            =  -4.62      132  |   -2.52 2956 |   -2.11 2927 |  -37.04 2915 |  Samford
2974  Gianna Ericksen           =  -4.64      151  |   -2.53 2958 |   -2.11 2929 |  -47.74 2979 |  LSU New Orleans
2975  Kenya Ramsey              =  -4.68       98  |   -2.57 2963 |   -2.12 2931 |  -55.63 2992 |  Morgan St.
2976  Aunyai' Deere             =  -4.76      180  |   -2.20 2925 |   -2.55 2971 |  -28.96 2806 |  Chicago St.
2977  Violeta Rojas             =  -4.79      181  |   -2.64 2970 |   -2.15 2934 |  -36.20 2904 |  Niagara
2978  Maja Dilen                =  -4.83      114  |   -2.47 2951 |   -2.36 2952 |  -42.32 2955 |  Wright St.
2979  Sophia Edwin              =  -4.84      200  |   -2.17 2920 |   -2.67 2975 |  -41.76 2952 |  LSU New Orleans
2980  Grace Strickland          =  -4.89      203  |   -3.44 2994 |   -1.45 2773 |  -41.69 2951 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Micah Cooper              =  -4.90      152  |   -0.62 2126 |   -4.29 2996 |  -47.30 2977 |  Southeastern La.
2982  Jada Morgan               =  -5.00      116  |   -2.77 2976 |   -2.23 2942 |  -46.26 2973 |  Alcorn
2983  Jayla Cornelius           =  -5.02      180  |   -2.46 2950 |   -2.56 2972 |  -47.00 2975 |  Texas Southern
2984  Alana Powell              =  -5.05      160  |   -2.27 2930 |   -2.78 2983 |  -38.10 2925 |  Mount St. Mary's
2985  Kara Bartels              =  -5.07      123  |   -3.54 2995 |   -1.52 2791 |  -50.80 2986 |  Central Mich.
2986  Mia Carter                =  -5.08      162  |   -2.90 2982 |   -2.18 2937 |  -31.82 2865 |  Chicago St.
2987  Sydnei Marshall           =  -5.13      243  |   -2.42 2946 |   -2.71 2978 |  -31.03 2854 |  Mississippi Val.
2988  Eboni Clay                =  -5.16      198  |   -3.29 2990 |   -1.87 2882 |  -41.02 2944 |  N.C. Central
2989  Rhian Comery              =  -5.17      188  |   -1.50 2762 |   -3.68 2995 |  -44.55 2967 |  LSU New Orleans
2990  Shrouq Amer               =  -5.31      187  |   -2.52 2957 |   -2.79 2984 |  -43.10 2962 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Joyce Mulumba             =  -5.37      132  |   -2.70 2973 |   -2.67 2976 |  -44.66 2968 |  Mississippi Val.
2992  Jailenn Green             =  -5.43      126  |   -2.56 2962 |   -2.86 2987 |  -52.05 2988 |  Central Mich.
2993  Victoria Morris           =  -5.82      230  |   -3.37 2992 |   -2.44 2960 |  -40.57 2939 |  N.C. Central
2994  Chardae Rumph             =  -5.99      119  |   -3.11 2987 |   -2.88 2988 |  -55.03 2991 |  Morgan St.
2995  Jisca Bila                =  -6.19      188  |   -3.31 2991 |   -2.88 2989 |  -40.56 2938 |  Niagara
2996  Lana Beslic               =  -6.57      147  |   -3.55 2996 |   -3.02 2991 |  -45.89 2972 |  Wagner
```
