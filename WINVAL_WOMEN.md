# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-11-27. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 27 Friday, 1163 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 58+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.6 points
per 40 minutes; pace = 72.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +8.89      267  |   +5.06    2 |   +3.83    3 |  +60.62    5 |  LSU
   2  Laila Reynolds            =  +7.78      192  |   +3.60   34 |   +4.18    1 |  +62.39    1 |  LSU
   3  Dallas Loughridge         =  +7.63      213  |   +5.24    1 |   +2.39   55 |  +46.15   25 |  Michigan
   4  Aubrey Galvan             =  +7.29      246  |   +4.82    3 |   +2.47   42 |  +39.65   74 |  Vanderbilt
   5  Ajsa Sivka                =  +7.13      172  |   +3.39   45 |   +3.74    4 |  +52.12    9 |  Kentucky
   6  JuJu Watkins              =  +7.11      219  |   +3.83   20 |   +3.28    9 |  +35.83  107 |  Southern California
   7  Jada Williams             =  +6.99      267  |   +3.80   21 |   +3.20   13 |  +56.08    7 |  LSU
   8  Zamareya Jones            =  +6.89      249  |   +4.04   13 |   +2.85   21 |  +41.00   56 |  Louisville
   9  Jadyn Wooten              =  +6.88      255  |   +3.87   18 |   +3.01   17 |  +45.60   31 |  TCU
  10  Grace Knox                =  +6.75      205  |   +3.63   32 |   +3.12   15 |  +62.31    2 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +6.67      175  |   +4.72    5 |   +1.95  118 |  +45.70   30 |  Texas
  12  Sahara Williams           =  +6.54      247  |   +3.39   47 |   +3.15   14 |  +39.96   70 |  Oklahoma
  13  Amiah Hargrove            =  +6.47      156  |   +3.02   72 |   +3.44    7 |  +50.03   15 |  Nebraska
  14  Berry Wallace             =  +6.47      145  |   +4.77    4 |   +1.69  192 |  +52.04   10 |  Illinois
  15  Liv McGill                =  +6.46      233  |   +4.05   11 |   +2.41   50 |  +37.44   91 |  Oklahoma St.
  16  ZaKiyah Johnson           =  +6.25      208  |   +3.70   25 |   +2.55   36 |  +61.61    3 |  LSU
  17  Sienna Betts              =  +6.24      184  |   +2.26  162 |   +3.98    2 |  +37.20   94 |  UCLA
  18  Tessa Johnson             =  +6.21      210  |   +3.33   50 |   +2.88   19 |  +24.31  288 |  South Carolina
  19  Olivia Olson              =  +6.17      210  |   +3.94   16 |   +2.23   78 |  +42.40   46 |  Michigan
  20  Addi Mack                 =  +6.06      189  |   +3.63   30 |   +2.43   48 |  +35.90  104 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Hannah Hidalgo            =  +6.06      264  |   +4.04   12 |   +2.01  107 |  +34.54  115 |  Notre Dame
  22  Monique Bobongie          =  +5.99      186  |   +3.11   67 |   +2.88   18 |  +35.47  109 |  Michigan St.
  23  Yuting Deng               =  +5.93      205  |   +4.71    6 |   +1.22  391 |  +35.85  106 |  Oklahoma St.
  24  Bryanna Preston           =  +5.83      164  |   +4.03   14 |   +1.81  154 |  +44.15   41 |  Texas
  25  Agot Makeer               =  +5.79      200  |   +4.07   10 |   +1.72  181 |  +23.98  299 |  South Carolina
  26  Te'Yala Delfosse          =  +5.77      203  |   +4.14    8 |   +1.63  211 |  +42.27   48 |  Michigan
  27  Riley Nelson              =  +5.76      138  |   +2.24  165 |   +3.52    5 |  +44.68   38 |  Duke
  28  Brooklyn Stewart          =  +5.71      168  |   +3.42   44 |   +2.29   67 |  +46.91   21 |  Oklahoma
  29  Kate Koval                =  +5.70      197  |   +3.51   39 |   +2.19   82 |  +40.73   59 |  Baylor
  30  Avery Howell              =  +5.70      200  |   +4.09    9 |   +1.61  221 |  +37.87   86 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tara Daye                 =  +5.70      262  |   +3.78   23 |   +1.92  122 |  +29.69  181 |  Rutgers
  32  Sayvia Sellers            =  +5.65      192  |   +4.31    7 |   +1.33  340 |  +38.70   79 |  Washington
  33  Tajianna Roberts          =  +5.64      236  |   +3.54   37 |   +2.10   92 |  +38.40   83 |  Louisville
  34  Britt Prince              =  +5.61      199  |   +3.63   33 |   +1.99  112 |  +41.31   53 |  Nebraska
  35  Kendall Dudley            =  +5.56      176  |   +3.31   51 |   +2.25   71 |  +45.03   36 |  Michigan
  36  Clara Strack              =  +5.54      152  |   +3.06   71 |   +2.47   41 |  +50.08   14 |  Kentucky
  37  Mikayla Blakes            =  +5.48      257  |   +3.00   75 |   +2.48   39 |  +34.10  123 |  Vanderbilt
  38  Saniyah Hall              =  +5.43      198  |   +3.12   66 |   +2.31   64 |  +34.04  126 |  Southern California
  39  Toby Fournier             =  +5.42      116  |   +2.56  115 |   +2.87   20 |  +47.85   18 |  Duke
  40  Emely Rodriguez           =  +5.42      212  |   +1.90  236 |   +3.52    6 |  +25.50  263 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kennedy Smith             =  +5.42      214  |   +3.69   26 |   +1.73  175 |  +31.05  161 |  Southern California
  42  Jerzy Robinson            =  +5.39      152  |   +3.24   57 |   +2.15   87 |  +28.14  211 |  South Carolina
  43  KK Arnold                 =  +5.38      176  |   +3.50   40 |   +1.88  135 |  +21.63  366 |  UConn
  44  Imari Berry               =  +5.35      207  |   +3.65   27 |   +1.69  190 |  +40.89   58 |  Louisville
  45  Tianna Thompson           =  +5.27      213  |   +3.25   56 |   +2.03  105 |  +39.77   71 |  Baylor
  46  Donovyn Hunter            =  +5.25      214  |   +2.85   84 |   +2.40   53 |  +30.84  165 |  UCLA
  47  LeeLee Bell               =  +5.20      214  |   +1.99  218 |   +3.22   12 |  +38.51   81 |  Oklahoma
  48  Clara Bielefeld           =  +5.16      178  |   +2.49  122 |   +2.67   27 |  +46.20   24 |  TCU
  49  Favour Nwaedozi           =  +5.15      190  |   +2.31  158 |   +2.84   22 |  +34.38  118 |  Mississippi St.
  50  Syla Swords               =  +5.14      214  |   +2.91   80 |   +2.24   74 |  +39.12   76 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Asia Boone                =  +5.12      158  |   +2.76   90 |   +2.36   58 |  +47.21   20 |  Kentucky
  52  Trinity Turner            =  +5.10      243  |   +3.49   41 |   +1.61  219 |  +35.48  108 |  Baylor
  53  Jenica Lewis              =  +5.07      209  |   +4.00   15 |   +1.07  497 |  +34.40  117 |  Notre Dame
  54  Joyce Edwards             =  +5.03      173  |   +2.91   79 |   +2.12   88 |  +24.74  277 |  South Carolina
  55  Sarah Strong              =  +5.03      214  |   +2.69   99 |   +2.34   59 |  +16.29  518 |  UConn
  56  Madison St. Rose          =  +5.03      242  |   +3.73   24 |   +1.30  355 |  +33.44  133 |  Notre Dame
  57  Mykelle Richards          =  +5.02      172  |   +1.59  344 |   +3.43    8 |  +39.76   72 |  Alabama
  58  Madison Booker            =  +5.01      183  |   +3.11   68 |   +1.90  132 |  +38.46   82 |  Texas
  59  Addy Nyemchek             =  +5.01      212  |   +3.83   19 |   +1.18  414 |  +29.56  186 |  Indiana
  60  Kate Harpring             =  +4.99      262  |   +3.00   73 |   +1.99  110 |  +16.55  506 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  KK Bransford              =  +4.98      190  |   +2.75   92 |   +2.23   79 |  +30.93  163 |  UCLA
  62  Gretchen Dolan            =  +4.95      115  |   +3.39   46 |   +1.55  246 |  +51.63   11 |  Illinois
  63  Kaylene Smikle            =  +4.93      212  |   +3.00   74 |   +1.93  121 |  +30.59  170 |  Tennessee
  64  Aaliyah Crump             =  +4.91      149  |   +2.40  146 |   +2.51   38 |  +39.08   78 |  Duke
  65  Jordyn Jackson            =  +4.91      139  |   +3.09   69 |   +1.82  152 |  +37.29   93 |  Maryland
  66  Nevaeh Jackson            =  +4.83      280  |   +2.19  174 |   +2.64   29 |  +32.47  144 |  Butler
  67  Jazzy Davidson            =  +4.82      211  |   +3.88   17 |   +0.94  591 |  +32.00  150 |  Southern California
  68  Lanie Grant               =  +4.80      190  |   +3.44   43 |   +1.36  315 |  +44.82   37 |  TCU
  69  Taryn Barbot              =  +4.78      218  |   +3.13   64 |   +1.65  204 |  +41.94   49 |  Pittsburgh
  70  Delaney Thomas            =  +4.78      126  |   +2.41  141 |   +2.36   57 |  +42.98   44 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Shawnee Nordstrom         =  +4.78      206  |   +2.51  119 |   +2.27   69 |  +23.94  300 |  LMU (CA)
  72  Gabby Minus               =  +4.77      160  |   +2.20  171 |   +2.58   33 |  +36.99   99 |  Tennessee
  73  Grace Grocholski          =  +4.74      242  |   +2.85   83 |   +1.89  133 |  +25.39  265 |  Minnesota
  74  Clara Silva               =  +4.70      196  |   +2.53  117 |   +2.17   83 |  +44.36   39 |  TCU
  75  Aaliyah Chavez            =  +4.68      166  |   +2.67  101 |   +2.01  106 |  +36.77  101 |  Oklahoma
  76  Alayna West               =  +4.67      245  |   +2.96   76 |   +1.71  185 |  +33.00  138 |  Alabama
  77  Macie Arzner              =  +4.64      120  |   +2.47  130 |   +2.17   84 |  +49.79   16 |  Pittsburgh
  78  Jacy Abii                 =  +4.64      215  |   +2.66  104 |   +1.98  114 |  +34.05  125 |  Notre Dame
  79  Bella Hines               =  +4.63      165  |   +2.41  143 |   +2.22   80 |  +45.70   29 |  TCU
  80  Achol Akot                =  +4.61      194  |   +2.76   88 |   +1.85  144 |  +21.25  373 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Aaliyah Guyton            =  +4.60      121  |   +3.21   60 |   +1.39  304 |  +45.80   28 |  Illinois
  82  Taylor Barbot             =  +4.59      192  |   +3.13   65 |   +1.46  272 |  +43.41   42 |  Pittsburgh
  83  Jessie-May Hall           =  +4.59      194  |   +3.64   29 |   +0.95  583 |  +41.63   51 |  TCU
  84  Tianna Chambers           =  +4.56      240  |   +2.60  110 |   +1.95  116 |  +32.24  147 |  Alabama
  85  Jayda Clark               =  +4.53      192  |   +2.75   91 |   +1.78  161 |  +35.87  105 |  Texas
  86  McKenna Woliczko          =  +4.53      206  |   +3.55   36 |   +0.99  553 |  +25.88  252 |  Iowa
  87  Desiree Wooten            =  +4.52      227  |   +2.60  112 |   +1.92  124 |  +24.75  276 |  NC State
  88  Naomi White               =  +4.48      177  |   +3.36   48 |   +1.12  465 |  +30.71  169 |  Tennessee
  89  Jaloni Cambridge          =  +4.47      221  |   +2.94   78 |   +1.53  252 |  +23.32  319 |  Ohio St.
  90  Cearah Parchment          =  +4.47      111  |   +2.61  108 |   +1.86  143 |  +51.22   12 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Adriana Díaz              =  +4.41      134  |   +3.79   22 |   +0.62  872 |  +33.14  136 |  Ohio St.
  92  Gisella Maul              =  +4.41      216  |   +2.66  103 |   +1.74  174 |  +26.39  241 |  California
  93  Diana Collins             =  +4.40      148  |   +1.63  321 |   +2.77   23 |  +46.00   26 |  Kentucky
  94  Jada Eads                 =  +4.38      192  |   +2.15  181 |   +2.24   77 |  +30.42  172 |  Tennessee
  95  MiLaysia Fulwiley         =  +4.37      159  |   +2.14  184 |   +2.24   75 |  +56.10    6 |  LSU
  96  Kennedy Blair             =  +4.37      204  |   +2.86   81 |   +1.52  257 |  +28.60  204 |  Michigan St.
  97  Giselle Janowski          =  +4.37      155  |   +1.96  223 |   +2.41   52 |  +27.80  214 |  Wisconsin
  98  Allison Weidner           =  +4.34      130  |   +2.72   96 |   +1.62  214 |  +45.59   32 |  Nebraska
  99  Theryn Hallock            =  +4.32      200  |   +2.48  128 |   +1.84  146 |  +28.96  197 |  Michigan St.
 100  Ashlynn Shade             =  +4.31      181  |   +2.76   89 |   +1.55  248 |  +16.14  524 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Uche Izoje                =  +4.30      254  |   +2.39  150 |   +1.91  130 |  +20.32  401 |  Syracuse
 102  Alana Obianozie           =  +4.30      170  |   +2.04  206 |   +2.26   70 |  +26.02  249 |  Louisiana Tech
 103  Amari Whiting             =  +4.29      203  |   +1.92  232 |   +2.37   56 |  +25.18  267 |  Iowa
 104  Taliyah Henderson         =  +4.29      199  |   +1.67  303 |   +2.62   30 |  +29.00  196 |  Clemson
 105  Camille Williams          =  +4.29      107  |   +3.27   53 |   +1.02  533 |  +51.13   13 |  TCU
 106  Zya Vann                  =  +4.26      121  |   +2.61  109 |   +1.66  201 |  +42.68   45 |  Texas
 107  Oluchi Okananwa           =  +4.26      146  |   +3.59   35 |   +0.67  831 |  +34.32  120 |  Maryland
 108  Solè Williams             =  +4.25      210  |   +3.34   49 |   +0.91  614 |  +26.68  239 |  Florida St.
 109  Devin Coppinger           =  +4.24      189  |   +3.65   28 |   +0.59  901 |  +33.87  129 |  Washington
 110  Chazadi Wright            =  +4.23      262  |   +2.73   94 |   +1.49  264 |  +21.24  374 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Carys Baker               =  +4.20      198  |   +2.47  129 |   +1.73  176 |  +37.18   95 |  Louisville
 112  Marta Llompart            =  +4.20      206  |   +3.18   62 |   +1.03  527 |  +31.67  156 |  Houston
 113  Lara Somfai               =  +4.18      203  |   +2.20  170 |   +1.98  113 |  +41.35   52 |  TCU
 114  Jovana Popovic            =  +4.16      219  |   +2.15  179 |   +2.01  108 |  +13.18  633 |  UConn
 115  Maya Makalusky            =  +4.16      191  |   +2.66  102 |   +1.49  265 |  +31.10  160 |  Indiana
 116  Savannah Swords           =  +4.15      155  |   +2.56  114 |   +1.59  227 |  +41.67   50 |  Kentucky
 117  Nunu Agara                =  +4.14      148  |   +2.09  198 |   +2.05  100 |  +34.47  116 |  Maryland
 118  Libby Fandel              =  +4.14      266  |   +2.55  116 |   +1.59  229 |  +12.21  666 |  Kansas
 119  Alancia Ramsey            =  +4.11      150  |   +2.48  126 |   +1.63  209 |  +45.99   27 |  Pittsburgh
 120  Sara Okeke                =  +4.08      158  |   +3.19   61 |   +0.88  638 |  +34.25  122 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Tilda Trygger             =  +4.07      148  |   +2.81   87 |   +1.26  371 |  +37.82   88 |  Washington
 122  Zakiya Stephenson         =  +4.05      234  |   +1.40  429 |   +2.66   28 |  +14.11  597 |  James Madison
 123  Naomi Jones               =  +4.04      195  |   +2.10  194 |   +1.93  120 |  +30.84  166 |  Alabama
 124  Samyha Suffren            =  +4.02      175  |   +2.71   97 |   +1.31  349 |  +29.56  185 |  Virginia Tech
 125  Blanca Quinonez           =  +4.01      176  |   +1.44  408 |   +2.57   34 |  +15.11  558 |  UConn
 126  Meredith Venner           =  +4.01      113  |   +2.45  136 |   +1.56  243 |  +54.59    8 |  Pittsburgh
 127  Gal Raviv                 =  +4.00      267  |   +2.48  123 |   +1.52  258 |  +24.10  293 |  Miami (FL)
 128  Reese Beaty               =  +3.99      219  |   +1.53  364 |   +2.46   44 |  +28.09  212 |  Mississippi St.
 129  Meredith Mayes            =  +3.96      136  |   +2.46  131 |   +1.50  263 |  +27.36  221 |  Abilene Christian
 130  Taylor Stremlow           =  +3.95      166  |   +2.62  106 |   +1.33  341 |  +26.69  238 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Mackenly Randolph         =  +3.94      133  |   +3.54   38 |   +0.41 1068 |  +40.62   64 |  Louisville
 132  Mia Woolfolk              =  +3.93      192  |   +2.40  148 |   +1.53  251 |  +33.63  131 |  Vanderbilt
 133  Jessica Dimaro            =  +3.92      175  |   +1.69  294 |   +2.24   76 |  +28.56  207 |  Virginia Tech
 134  Jessica Peterson          =  +3.92      231  |   +1.50  378 |   +2.43   49 |  +17.34  483 |  Auburn
 135  Saniya Jackson            =  +3.91      238  |   +1.52  369 |   +2.39   54 |  +31.76  152 |  Butler
 136  Tamar Singer              =  +3.89      284  |   +0.86  722 |   +3.03   16 |  +30.14  176 |  Butler
 137  Kymora Johnson            =  +3.88      252  |   +2.86   82 |   +1.03  523 |  +17.37  482 |  Virginia
 138  Chyra Evans               =  +3.88      209  |   +2.42  140 |   +1.46  271 |  +20.87  387 |  Utah
 139  Nya Smith                 =  +3.88      267  |   +2.46  132 |   +1.41  294 |  +22.08  354 |  Georgia
 140  Jada Richard              =  +3.85      180  |   +1.18  538 |   +2.67   26 |  +26.12  246 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Danyella Mporokoso        =  +3.83      205  |   +3.44   42 |   +0.39 1083 |  +23.27  322 |  Illinois St.
 142  Chloe Kitts               =  +3.82      138  |   +2.11  191 |   +1.72  183 |  +19.94  410 |  South Carolina
 143  Natalie Potts             =  +3.81      142  |   +2.10  193 |   +1.71  187 |  +40.67   62 |  Nebraska
 144  Elif Istanbulluoglu       =  +3.78      144  |   +1.71  289 |   +2.08   96 |  +40.69   61 |  Louisville
 145  Ambrosia Cole             =  +3.78      262  |   +1.09  589 |   +2.68   25 |  +17.00  490 |  Texas Tech
 146  Avary Cain                =  +3.77      254  |   +3.27   54 |   +0.50  986 |  +19.09  434 |  Oregon
 147  Amori Jarrett             =  +3.75      145  |   +2.13  186 |   +1.62  216 |  +22.36  342 |  Rhode Island
 148  Chloe Briggs              =  +3.74      205  |   +2.29  161 |   +1.45  277 |  +19.18  432 |  California Baptist
 149  Autumn Fleary             =  +3.74      138  |   +2.14  183 |   +1.60  225 |  +33.61  132 |  Duke
 150  Kennedy Sanders           =  +3.73      179  |   +1.84  252 |   +1.89  134 |  +18.64  447 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Fadima Tall               =  +3.71      255  |   +2.59  113 |   +1.12  459 |  +11.72  691 |  Princeton
 152  Daniela Abies             =  +3.71      174  |   +2.13  187 |   +1.58  231 |  +19.77  419 |  St. John's (NY)
 153  Khady Leye                =  +3.70      157  |   +2.44  137 |   +1.26  373 |  +26.79  237 |  NC State
 154  Ashlyn Koupal             =  +3.68      147  |   +2.94   77 |   +0.74  765 |  +37.78   89 |  Nebraska
 155  Taliah Scott              =  +3.67      232  |   +2.74   93 |   +0.94  590 |  +32.79  140 |  Baylor
 156  Erin Woodson              =  +3.67      175  |   +2.61  107 |   +1.06  504 |  +21.46  368 |  Abilene Christian
 157  Madison Francis           =  +3.66      196  |   +2.02  210 |   +1.64  206 |  +29.11  195 |  Mississippi St.
 158  Ryann Bennett             =  +3.65      135  |   +3.16   63 |   +0.49 1005 |  +33.30  135 |  Southern California
 159  Julia Scott               =  +3.64      104  |   +2.62  105 |   +1.02  532 |  +38.09   84 |  Clemson
 160  Aubrey Shaw               =  +3.64      126  |   +1.03  614 |   +2.60   31 |  +22.54  339 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Kennadi Williams          =  +3.63      146  |   +1.60  340 |   +2.03  104 |  +39.12   77 |  Nebraska
 162  Olivia Jones              =  +3.60      252  |   +2.45  134 |   +1.15  434 |  +13.18  632 |  Harvard
 163  Hannah Chicken            =  +3.60      199  |   +1.98  220 |   +1.63  212 |  +22.30  344 |  Illinois St.
 164  Malia Samuels             =  +3.60      217  |   +1.66  309 |   +1.94  119 |  +26.34  242 |  Indiana
 165  Laila Hull                =  +3.60      133  |   +1.79  270 |   +1.81  156 |  +23.88  302 |  North Carolina
 166  Me'Arah O'Neal            =  +3.60      151  |   +1.44  409 |   +2.16   85 |  +42.33   47 |  Kentucky
 167  Vernell Atamah            =  +3.59      159  |   +2.04  205 |   +1.55  247 |  +36.95  100 |  Vanderbilt
 168  Taylor Feldman            =  +3.58      157  |   +2.07  200 |   +1.52  256 |  +25.71  259 |  High Point
 169  Kathy-Emma Otto           =  +3.58      142  |   +1.70  291 |   +1.88  138 |  +30.02  177 |  Michigan St.
 170  Courtney Ogden            =  +3.57      130  |   +1.77  277 |   +1.80  158 |  +40.70   60 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Amarachi Kimpson          =  +3.57      253  |   +1.49  388 |   +2.08   95 |  +24.10  294 |  Miami (FL)
 172  Shannon Dowell            =  +3.57      208  |   +1.95  225 |   +1.62  217 |  +23.90  301 |  California
 173  Jade Tillman              =  +3.56      114  |   +1.79  274 |   +1.77  162 |  +33.95  127 |  Ole Miss
 174  Lola Lampley              =  +3.55      151  |   +1.79  272 |   +1.77  165 |  +47.36   19 |  LSU
 175  Ava Heiden                =  +3.54      208  |   +1.62  323 |   +1.92  127 |  +22.13  348 |  Iowa
 176  Brynn McGaughy            =  +3.54      163  |   +2.39  149 |   +1.14  441 |  +35.05  112 |  Washington
 177  Maddie Webber             =  +3.53       98  |   +2.42  139 |   +1.12  467 |  +45.08   34 |  Illinois
 178  Alex-Anne Bessette        =  +3.53      144  |   +3.31   52 |   +0.22 1280 |  +30.78  168 |  Iowa St.
 179  Melissa Guillet           =  +3.51      160  |   +2.21  168 |   +1.29  357 |  +29.49  188 |  Mississippi St.
 180  Tatum Greene              =  +3.50      197  |   +0.98  647 |   +2.52   37 |  +26.87  232 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jasmine Brown-Hagger      =  +3.49      106  |   +2.85   85 |   +0.65  849 |  +44.24   40 |  Illinois
 182  Mia Moore                 =  +3.49      256  |   +1.50  380 |   +2.00  109 |  +22.88  329 |  Clemson
 183  Tori Oehrlein             =  +3.48      149  |   +3.25   55 |   +0.23 1264 |  +28.18  209 |  Minnesota
 184  Brooklyn Meyer            =  +3.47      184  |   +3.23   59 |   +0.24 1242 |  +13.21  629 |  South Dakota St.
 185  Leah Macy                 =  +3.46      238  |   +1.84  254 |   +1.62  215 |  +29.33  190 |  Notre Dame
 186  Nene Ndiaye               =  +3.45      239  |   +2.11  190 |   +1.34  335 |  +26.88  231 |  Oklahoma St.
 187  Sophia Vital              =  +3.44      234  |   +2.13  189 |   +1.32  348 |  +15.31  551 |  Rhode Island
 188  Jordan Speiser            =  +3.44      219  |   +1.99  215 |   +1.45  280 |  +32.01  149 |  Oklahoma
 189  Leila Wells               =  +3.39      198  |   +1.48  393 |   +1.91  129 |  +25.84  254 |  Virginia Tech
 190  Brihanna Crittendon       =  +3.39      110  |   +0.63  889 |   +2.75   24 |  +37.36   92 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Timea Gardiner            =  +3.38      167  |   +1.91  235 |   +1.48  266 |  +28.73  202 |  UCLA
 192  Ayanna-Sarai Darrington   =  +3.37      113  |   +2.21  169 |   +1.15  436 |  +33.88  128 |  Arizona St.
 193  Khamil Pierre             =  +3.36      203  |   +2.26  163 |   +1.11  471 |  +23.08  324 |  NC State
 194  Logan Nissley             =  +3.36       93  |   +1.95  227 |   +1.42  291 |  +41.23   55 |  Nebraska
 195  Ahnay Adams               =  +3.35      238  |   +2.03  208 |   +1.32  347 |  +23.29  321 |  Miami (FL)
 196  Mara Braun                =  +3.35      236  |   +2.42  138 |   +0.93  598 |  +22.19  347 |  Minnesota
 197  Destiny Jackson           =  +3.34       65  |   +2.48  125 |   +0.86  649 |  +61.37    4 |  Illinois
 198  Lyla Coogen               =  +3.34       63  |   +1.63  317 |   +1.70  188 |  +40.24   68 |  Virginia
 199  Sara Sambolic             =  +3.33       70  |   +2.01  212 |   +1.32  342 |  +45.26   33 |  Michigan St.
 200  Tjasa Turnsek             =  +3.33      204  |   +1.67  299 |   +1.65  203 |  +26.13  245 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Edina Strausz             =  +3.32      165  |   +1.84  251 |   +1.47  270 |  +28.59  205 |  Tulane
 202  Ace Austin                =  +3.32      323  |   +1.88  244 |   +1.44  283 |  +24.59  279 |  Alabama
 203  Sienna Harvey             =  +3.32      236  |   +1.59  343 |   +1.73  179 |  +24.30  289 |  Iowa St.
 204  Ky'She Lunan              =  +3.31      195  |   +1.28  477 |   +2.03  103 |  +24.48  282 |  NC State
 205  Alexia Weaver             =  +3.31      218  |   +1.95  228 |   +1.36  316 |  +18.14  469 |  Louisiana Tech
 206  Jana Sallman              =  +3.29      135  |   +1.20  521 |   +2.10   93 |  +18.60  450 |  Grand Canyon
 207  Natalie Kussow            =  +3.29      226  |   +2.52  118 |   +0.77  737 |  +23.03  325 |  Minnesota
 208  Karlee White              =  +3.28      260  |   +2.48  127 |   +0.80  692 |  +11.39  711 |  Harvard
 209  Maysen Hill               =  +3.27      168  |   +2.05  204 |   +1.23  390 |  +40.91   57 |  Pittsburgh
 210  Laci Steele               =  +3.27      181  |   +0.71  836 |   +2.57   35 |  +22.86  330 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Lili Krasovec             =  +3.26      201  |   +1.02  627 |   +2.24   73 |  +31.73  154 |  Butler
 212  Doneelah Washington       =  +3.25      133  |   +1.13  564 |   +2.12   89 |  +30.36  174 |  Ole Miss
 213  Reese Ross                =  +3.24      218  |   +1.26  486 |   +1.99  111 |  +32.93  139 |  Baylor
 214  Rashunda Jones            =  +3.24      193  |   +1.69  293 |   +1.54  250 |  +24.16  291 |  Arizona St.
 215  Anovia Sheals             =  +3.23      283  |   +2.36  153 |   +0.88  639 |   +9.61  800 |  George Mason
 216  Mya Babbitt               =  +3.23      178  |   +1.99  216 |   +1.24  382 |  +27.24  224 |  Iowa St.
 217  Kenzie Hare               =  +3.22      241  |   +2.06  201 |   +1.15  433 |  +24.37  285 |  Indiana
 218  Laia Conesa               =  +3.20      212  |   +2.68  100 |   +0.52  972 |  +18.54  452 |  Utah
 219  Anna Minaeva              =  +3.20      155  |   +2.06  203 |   +1.14  444 |  +46.82   22 |  LSU
 220  Mia Pauldo                =  +3.20      314  |   +2.83   86 |   +0.37 1099 |  +21.28  372 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Sofia Ceppellotti         =  +3.20      218  |   +1.64  315 |   +1.56  245 |  +23.50  315 |  Texas St.
 222  Grace McCallop            =  +3.20      178  |   +1.16  544 |   +2.04  102 |  +24.93  271 |  Arkansas
 223  Anete Adler               =  +3.20      106  |   +2.06  202 |   +1.14  450 |  +27.22  225 |  Colorado
 224  Kayla Nelms               =  +3.20      126  |   +3.23   58 |   -0.03 1587 |  +39.67   73 |  Baylor
 225  Mackenzie Nelson          =  +3.19      245  |   -0.06 1571 |   +3.25   11 |  +22.67  336 |  Clemson
 226  Kylee Kitts               =  +3.18      195  |   +0.77  793 |   +2.41   51 |  +21.46  367 |  Ohio St.
 227  Kennedy Fauntleroy        =  +3.16      188  |   +2.60  111 |   +0.56  930 |  +23.58  313 |  Tennessee
 228  Rachel Thatcher           =  +3.15      227  |   +2.11  192 |   +1.05  510 |  +15.13  556 |  Penn
 229  Ashlyn Watkins            =  +3.14      145  |   +1.79  269 |   +1.34  330 |  +20.98  384 |  South Carolina
 230  McKinna Brackens          =  +3.13      198  |   +1.85  250 |   +1.28  361 |  +23.56  314 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Gracie Merkle             =  +3.13      133  |   +1.67  300 |   +1.46  274 |  +28.90  198 |  Minnesota
 232  Keziah Lofton             =  +3.13       99  |   +1.07  600 |   +2.06   98 |  +46.79   23 |  Oklahoma
 233  Bri McDaniel              =  +3.11      125  |   +1.50  374 |   +1.60  223 |  +26.30  243 |  Maryland
 234  Filipa Barros             =  +3.10      251  |   +2.00  213 |   +1.10  477 |  +16.30  517 |  Utah
 235  Lauren Olsen              =  +3.10      195  |   +2.33  156 |   +0.77  740 |  +17.82  474 |  California Baptist
 236  Kiyomi McMiller           =  +3.10      281  |   +2.16  178 |   +0.94  586 |  +12.71  651 |  Florida
 237  Mary Moses Amaniyo        =  +3.09      187  |   +1.29  476 |   +1.81  155 |  +18.84  442 |  UTEP
 238  Trista Fayta              =  +3.09      232  |   +2.19  175 |   +0.91  617 |  +19.77  420 |  Illinois St.
 239  Zahirah Walton            =  +3.08      211  |   +1.74  282 |   +1.34  336 |  +11.06  725 |  West Virginia
 240  Kate Sears                =  +3.05      145  |   +1.48  392 |   +1.57  239 |  +29.24  193 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Madison Greene            =  +3.05      162  |   +1.91  233 |   +1.14  447 |  +30.91  164 |  Vanderbilt
 242  Emily McDonald            =  +3.05      127  |   +2.23  167 |   +0.82  671 |  +37.89   85 |  Kentucky
 243  Delaney Gibb              =  +3.05      235  |   +2.18  176 |   +0.87  645 |  +23.63  308 |  BYU
 244  Aiyana Mitchell           =  +3.05      139  |   +1.55  355 |   +1.50  262 |  +34.08  124 |  Vanderbilt
 245  Mailien Rolf              =  +3.05      202  |   +1.78  276 |   +1.27  366 |  +18.62  449 |  SMU
 246  Shaila Nde                =  +3.04      214  |   +1.38  438 |   +1.66  200 |  +17.25  484 |  Kansas St.
 247  Kailey Woolston           =  +3.02      199  |   +1.79  273 |   +1.23  385 |  +24.42  284 |  BYU
 248  Sa'Myah Smith             =  +3.02      195  |   +1.98  219 |   +1.04  515 |  +31.74  153 |  Oklahoma
 249  Aniah Alexis              =  +3.01      251  |   +1.04  612 |   +1.97  115 |  +19.85  415 |  Rice
 250  Bella Flemings            =  +2.99      117  |   +1.97  221 |   +1.02  528 |  +34.30  121 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Mecailin Marshall         =  +2.98      165  |   +1.34  452 |   +1.64  207 |  +17.11  487 |  Colorado
 252  Dakota Howard             =  +2.98      173  |   +1.06  607 |   +1.92  123 |  +24.44  283 |  Georgia
 253  Rusne Augustinaite        =  +2.97      185  |   +1.07  601 |   +1.91  131 |  +25.28  266 |  Clemson
 254  Macie Phifer              =  +2.97      153  |   +0.66  870 |   +2.31   62 |  +25.82  255 |  Mississippi St.
 255  Lourdes Da Silva Costa    =  +2.96      220  |   +1.15  552 |   +1.82  153 |  +11.67  696 |  George Mason
 256  Trinity Jones             =  +2.96      127  |   +1.83  256 |   +1.13  452 |  +29.59  184 |  Maryland
 257  Isimenme Ozzy-Momodu      =  +2.95      141  |   +1.96  222 |   +0.99  549 |  +34.93  113 |  Oklahoma
 258  Leah Harmon               =  +2.94      159  |   +2.25  164 |   +0.69  815 |  +25.61  261 |  Minnesota
 259  Jess-Mine Zodia           =  +2.93      146  |   +1.21  515 |   +1.72  182 |  +27.08  227 |  Miami (FL)
 260  Bree Robinson             =  +2.92      273  |   +0.84  741 |   +2.09   94 |   +9.54  804 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Leah Nordin               =  +2.90       68  |   +0.75  808 |   +2.15   86 |  +39.52   75 |  Wisconsin
 262  Rainey Welson             =  +2.89      135  |   +1.38  436 |   +1.51  259 |  +31.00  162 |  Maryland
 263  Elodie Lutbert            =  +2.89      159  |   +2.19  173 |   +0.70  804 |  +32.14  148 |  Houston
 264  Shania James              =  +2.89      217  |   +1.49  384 |   +1.40  303 |  +17.56  478 |  SMU
 265  Olivia Vukosa             =  +2.88      126  |   +0.68  856 |   +2.20   81 |  +16.48  508 |  UConn
 266  Divine Tumba              =  +2.87      128  |   +1.44  410 |   +1.43  285 |  +16.73  504 |  West Virginia
 267  Brinley Cannon            =  +2.87      198  |   +1.47  397 |   +1.40  302 |  +23.80  303 |  BYU
 268  Addison Bjorn             =  +2.87      113  |   +2.40  144 |   +0.46 1025 |  +36.47  102 |  Texas
 269  Ehis Etute                =  +2.87      250  |   +3.08   70 |   -0.22 1796 |  +17.21  485 |  Oregon
 270  Jade Weathersby           =  +2.85      203  |   +1.85  249 |   +1.00  547 |  +13.42  616 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Lucia Yenes               =  +2.85      124  |   +1.90  238 |   +0.95  581 |  +19.20  431 |  San Francisco
 272  Kennedie Shuler           =  +2.85      231  |   +2.09  197 |   +0.75  752 |   +7.49  917 |  Oregon St.
 273  Gia Cooke                 =  +2.84      234  |   +2.13  188 |   +0.72  789 |   +9.73  794 |  West Virginia
 274  Milan Brown               =  +2.84      250  |   +0.39 1112 |   +2.46   46 |  +19.28  428 |  Georgia
 275  Stailee Heard             =  +2.84      246  |   +2.23  166 |   +0.61  880 |  +24.02  296 |  Oklahoma St.
 276  Aaliyah Roberson          =  +2.84      219  |   +2.50  120 |   +0.33 1135 |  +27.80  215 |  Alabama
 277  Milou van Vliet           =  +2.82       78  |   +2.07  199 |   +0.75  760 |  +27.15  226 |  Fairfield
 278  Addison Baxter            =  +2.81      220  |   +0.97  652 |   +1.84  147 |  +16.98  491 |  Miami (OH)
 279  Nikki Kerstein            =  +2.81      143  |   +1.12  570 |   +1.69  191 |  +24.64  278 |  Wisconsin
 280  Qadence Samuels           =  +2.80      202  |   +1.40  426 |   +1.40  300 |  +20.14  405 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Grace Ezebilo             =  +2.80      238  |   +1.65  313 |   +1.15  440 |  +15.37  548 |  SMU
 282  Maddi Stewart             =  +2.80      108  |   +0.94  676 |   +1.86  141 |  +40.64   63 |  Nebraska
 283  Fliss Henderson           =  +2.79      188  |   +1.82  257 |   +0.97  568 |   +4.08 1129 |  Columbia
 284  Katie Collins             =  +2.79      208  |   +2.15  180 |   +0.64  853 |  +14.80  567 |  Penn
 285  Hailey Adams              =  +2.79      263  |   +0.19 1320 |   +2.60   32 |  +18.55  451 |  Rice
 286  Diawna Carter-Hartley     =  +2.78      151  |   +2.13  185 |   +0.65  846 |  +14.81  566 |  Xavier
 287  Lety Vasconcelos          =  +2.78       63  |   +1.10  586 |   +1.68  196 |  +48.03   17 |  Illinois
 288  Ines Goryanova            =  +2.77      133  |   +1.60  335 |   +1.17  422 |  +38.59   80 |  Baylor
 289  Brooke Moore              =  +2.77      133  |   +1.19  523 |   +1.58  236 |  +22.84  333 |  St. John's (NY)
 290  Kambree Taylor            =  +2.77      143  |   +1.72  284 |   +1.05  509 |  +26.87  233 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Carleigh Wenzel           =  +2.75      196  |   +1.18  536 |   +1.57  240 |  +23.71  305 |  Virginia Tech
 292  Breona Hurd               =  +2.74      194  |   +1.46  401 |   +1.27  367 |  +16.84  498 |  Virginia
 293  Albina Syla               =  +2.73      145  |   +1.43  415 |   +1.30  353 |  +26.83  235 |  California
 294  Lilly Williams            =  +2.73       76  |   +1.37  442 |   +1.36  320 |  +40.44   66 |  Michigan St.
 295  Claire O'Connor           =  +2.73      125  |   +1.57  351 |   +1.16  431 |  +20.54  396 |  Colorado
 296  Kaelyn Hamilton           =  +2.72      156  |   +1.72  285 |   +1.00  543 |  +30.79  167 |  Houston
 297  Gianna Corbitt            =  +2.71      175  |   +1.61  329 |   +1.10  476 |  +25.40  264 |  Miami (FL)
 298  Meghan Andersen           =  +2.71      213  |   +1.54  361 |   +1.17  423 |   +9.01  828 |  Fairfield
 299  Talaysia Cooper           =  +2.71      167  |   +0.24 1270 |   +2.47   43 |  +21.80  362 |  Ole Miss
 300  Judit Valero              =  +2.70      242  |   +0.75  805 |   +1.95  117 |  +29.28  192 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Fatou Diakite             =  +2.70      206  |   +1.90  237 |   +0.80  705 |  +11.21  720 |  South Fla.
 302  Kennedy Klick             =  +2.69      121  |   +1.55  359 |   +1.14  445 |  +27.02  228 |  Minnesota
 303  Saniyah Craig             =  +2.68      197  |   +1.95  226 |   +0.73  772 |  +13.22  627 |  Temple
 304  Ashley Sofilkanich        =  +2.68      110  |   +1.49  381 |   +1.18  413 |  +40.37   67 |  Michigan
 305  Aryss Macktoon            =  +2.68      127  |   +0.88  706 |   +1.79  160 |  +29.15  194 |  Mississippi St.
 306  Madalena Amaro            =  +2.68      190  |   +1.22  504 |   +1.45  278 |  +15.32  550 |  Monmouth
 307  Saniya Burks              =  +2.67      213  |   +1.47  398 |   +1.20  404 |  +21.94  357 |  Texas St.
 308  Candy Edokpaigbe          =  +2.66      196  |   +1.16  541 |   +1.50  260 |  +13.93  601 |  San Francisco
 309  Carmen Richardson         =  +2.65      120  |   -0.62 2177 |   +3.27   10 |  +19.41  426 |  ETSU
 310  Addy Brown                =  +2.65      162  |   +1.46  403 |   +1.20  406 |  +24.01  297 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Emilee Fox                =  +2.65      185  |   +2.73   95 |   -0.08 1646 |  +11.05  727 |  South Dakota St.
 312  Emily Fisher              =  +2.64      110  |   +1.08  593 |   +1.57  241 |  +37.00   98 |  Nebraska
 313  Torin Rogers              =  +2.64      130  |   +0.34 1163 |   +2.30   66 |  +15.21  554 |  App State
 314  Meeyah Green              =  +2.64      110  |   +1.65  312 |   +0.99  551 |  +30.56  171 |  Clemson
 315  Cassie Gallagher          =  +2.64      180  |   +1.99  217 |   +0.64  851 |   +4.54 1102 |  Marshall
 316  Daniela López             =  +2.63      176  |   +1.07  594 |   +1.56  244 |  +14.48  578 |  ETSU
 317  Kennedy Cambridge         =  +2.63      213  |   +0.30 1211 |   +2.34   60 |  +16.98  492 |  Ohio St.
 318  GiGi Gamble               =  +2.63      216  |   +1.77  278 |   +0.86  648 |  +12.65  652 |  Monmouth
 319  Zennia Thomas             =  +2.63      172  |   +2.09  196 |   +0.53  957 |  +24.90  272 |  Rutgers
 320  Cali Smallwood            =  +2.62      104  |   +1.82  260 |   +0.80  701 |  +32.68  142 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mataya Gayle              =  +2.61      202  |   +2.29  159 |   +0.32 1150 |  +14.46  579 |  Penn
 322  Rhema Collins             =  +2.61      140  |   +1.61  333 |   +1.01  537 |  +17.02  489 |  Texas Tech
 323  Nevaeh Thomas             =  +2.60      222  |   +1.45  404 |   +1.15  437 |  +18.69  446 |  Illinois St.
 324  Ava Watson                =  +2.60      219  |   +1.19  528 |   +1.41  295 |  +18.04  470 |  Ohio St.
 325  Nevaeh Foster             =  +2.60      247  |   +1.80  267 |   +0.80  694 |  +12.26  664 |  UIC
 326  Koko Akridge              =  +2.60      166  |   +0.84  742 |   +1.76  168 |  +18.35  459 |  Sacramento St.
 327  Aurora Sørbye             =  +2.60      204  |   +1.88  243 |   +0.71  794 |  +18.37  456 |  Wake Forest
 328  Gina Garcia               =  +2.60      217  |   +1.36  445 |   +1.23  387 |  +16.79  501 |  Kansas St.
 329  Heidi Williams            =  +2.58      204  |   +1.40  424 |   +1.18  417 |  +12.74  649 |  UMBC
 330  Averie Lower              =  +2.58      118  |   +1.52  365 |   +1.06  503 |  +28.84  201 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Skye Belker               =  +2.58      289  |   +1.23  501 |   +1.35  324 |   +7.82  893 |  Princeton
 332  Jailyn Banks              =  +2.58      171  |   +0.12 1404 |   +2.46   45 |  +21.21  375 |  Georgia
 333  Lena Girardi              =  +2.56      233  |   +1.83  255 |   +0.73  771 |  +16.32  514 |  Utah
 334  Adeang Ring               =  +2.56      131  |   +1.35  449 |   +1.21  396 |  +19.77  418 |  Virginia
 335  Skylar Jones              =  +2.55      125  |   +1.66  307 |   +0.89  630 |  +33.06  137 |  Baylor
 336  Nuria Jurjo               =  +2.54      180  |   +1.18  539 |   +1.37  311 |  +19.76  422 |  Miami (OH)
 337  Kylie Torrence            =  +2.54      197  |   +0.43 1072 |   +2.11   91 |  +27.35  223 |  Alabama
 338  Halle Vice                =  +2.54       97  |   +1.18  537 |   +1.36  314 |  +26.05  248 |  Marquette
 339  Maya Hernandez            =  +2.54      186  |   +1.70  290 |   +0.83  664 |  +18.27  465 |  LMU (CA)
 340  Nyla Brooks               =  +2.53      227  |   +2.40  147 |   +0.13 1391 |  +12.16  670 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Olivia Tucker             =  +2.53       92  |   +1.52  367 |   +1.01  540 |  +27.80  216 |  St. John's (NY)
 342  Talexa Weeter             =  +2.51      126  |   +0.68  853 |   +1.83  150 |  +28.14  210 |  Oklahoma St.
 343  Esmeralda Enriquez        =  +2.51      188  |   +1.60  339 |   +0.91  615 |  +27.43  220 |  Houston
 344  Morgan Stewart            =  +2.50      210  |   +2.29  160 |   +0.22 1282 |  +20.93  385 |  Florida St.
 345  Katie Fiso                =  +2.50      300  |   +3.63   31 |   -1.13 2667 |  +14.31  589 |  Oregon
 346  Jordan Lee                =  +2.49      191  |   +1.09  590 |   +1.40  299 |  +13.85  605 |  South Carolina
 347  Ja'Mia Harris             =  +2.49      220  |   +0.19 1316 |   +2.30   65 |  +13.85  604 |  Auburn
 348  Payton Hull               =  +2.49      175  |   +1.47  399 |   +1.02  531 |  +17.86  472 |  Abilene Christian
 349  Zania Socka-Nguemen       =  +2.49      174  |   +1.52  371 |   +0.97  564 |  +25.01  268 |  Indiana
 350  Anaya Hardy               =  +2.47      203  |   +1.12  571 |   +1.35  327 |  +27.44  219 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Sammie Wagner             =  +2.47      191  |   +1.67  302 |   +0.80  707 |  +13.20  630 |  San Diego
 352  Savannah Henderson        =  +2.46      190  |   +1.88  246 |   +0.59  906 |  +23.38  318 |  Florida St.
 353  Jordan Marshall           =  +2.46      187  |   +0.80  769 |   +1.66  199 |  +18.37  457 |  Louisiana Tech
 354  Jacey Boesel              =  +2.46      101  |   +1.13  560 |   +1.32  344 |  +13.37  621 |  Idaho
 355  Mariam Traore             =  +2.45       75  |   +1.93  229 |   +0.52  964 |  +35.18  110 |  BYU
 356  Mary-Anna Asare           =  +2.45      253  |   +1.66  305 |   +0.79  714 |  +14.14  594 |  Virginia
 357  Evalyse Cole              =  +2.45      203  |   +0.59  923 |   +1.86  142 |   +5.45 1043 |  Toledo
 358  Kennedy Austin            =  +2.45      183  |   +1.61  330 |   +0.84  662 |  +13.80  606 |  UMBC
 359  Audi Crooks               =  +2.44      208  |   +1.40  425 |   +1.05  511 |  +25.73  258 |  Oklahoma St.
 360  Johnea Donahue            =  +2.44      219  |   +1.81  264 |   +0.64  859 |  +10.06  775 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Emilee Skinner            =  +2.44      118  |   +1.21  513 |   +1.23  388 |  +29.87  179 |  Duke
 362  Maddyn Greenway           =  +2.43      116  |   +1.30  467 |   +1.13  453 |  +40.18   69 |  Kentucky
 363  LaNae' Corbett            =  +2.43      150  |   +0.10 1424 |   +2.33   61 |  +12.50  656 |  Elon
 364  Janessa Kelley            =  +2.43       82  |   +0.85  734 |   +1.58  232 |   +9.35  807 |  Alabama A&M
 365  Laura Vilcinskas          =  +2.42      105  |   +1.66  308 |   +0.76  744 |  +41.24   54 |  TCU
 366  Emma Troxell              =  +2.42      128  |   +1.51  372 |   +0.91  612 |  +20.22  403 |  Abilene Christian
 367  Tootie Lockett            =  +2.42      162  |   +0.84  740 |   +1.58  237 |  +24.01  298 |  Mississippi St.
 368  Josephine Fontana         =  +2.40      190  |   +1.65  311 |   +0.75  756 |  +14.76  569 |  Richmond
 369  Amber Tretter             =  +2.39      171  |   +0.63  897 |   +1.76  166 |  +20.16  404 |  Miami (OH)
 370  Olivia Hutcherson         =  +2.38      225  |   +1.14  555 |   +1.24  383 |   +7.87  888 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mary Carter               =  +2.38      205  |   +1.13  565 |   +1.25  378 |  +17.54  479 |  Wake Forest
 372  Ayanna Franks             =  +2.37      172  |   +1.16  547 |   +1.22  394 |   +9.78  786 |  Massachusetts
 373  Aubrey Beckham            =  +2.37      208  |   +0.78  783 |   +1.59  228 |  +20.31  402 |  Georgia
 374  Shay Bollin               =  +2.37      148  |   +1.18  533 |   +1.18  412 |  +20.50  397 |  Wisconsin
 375  Julianna LaMendola        =  +2.37      211  |   +1.39  430 |   +0.97  562 |  +16.65  505 |  Miami (OH)
 376  Taylor Barnes             =  +2.35      238  |   +1.15  550 |   +1.21  401 |  +20.35  399 |  California
 377  Kate Clarke               =  +2.34      248  |   +1.22  509 |   +1.12  458 |  +16.45  510 |  DePaul
 378  Kejia Ran                 =  +2.34      126  |   +0.93  681 |   +1.41  296 |  +16.93  495 |  Xavier
 379  Blessing Adebanjo         =  +2.32      138  |   +0.28 1229 |   +2.04  101 |  +23.61  309 |  Georgia
 380  Amy Terrian               =  +2.32      151  |   +0.62  909 |   +1.70  189 |  +23.59  312 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Jadyn Donovan             =  +2.32       73  |   +1.20  519 |   +1.12  466 |  +36.16  103 |  Duke
 382  Aaliyah Moore             =  +2.32      135  |   +1.39  435 |   +0.93  593 |  +24.35  286 |  Tennessee
 383  Amayah Garcia             =  +2.31      145  |   +1.82  258 |   +0.49 1004 |  +27.02  229 |  Washington
 384  Tabitha Betson            =  +2.30      138  |   +1.24  491 |   +1.06  501 |  +28.84  200 |  Michigan St.
 385  Janeya Grant              =  +2.30      168  |   +0.93  678 |   +1.37  309 |  +15.57  542 |  St. John's (NY)
 386  Sydney Benally            =  +2.30      199  |   +1.13  561 |   +1.16  424 |  +22.08  353 |  BYU
 387  Lulu Twidale              =  +2.30      227  |   +1.43  417 |   +0.87  641 |  +19.93  411 |  California
 388  Tori Schlagel             =  +2.28      171  |   +0.45 1053 |   +1.83  149 |  +12.98  640 |  South Dakota
 389  Kanija Daniel             =  +2.28      155  |   +1.14  556 |   +1.14  449 |  +26.80  236 |  Tulane
 390  Jocelyn Faison            =  +2.28      128  |   +0.48 1028 |   +1.79  159 |  +21.73  364 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Taryn Sides               =  +2.27      233  |   +0.22 1290 |   +2.06   99 |  +15.28  552 |  Kansas St.
 392  Lainie Douglas            =  +2.27      186  |   +1.24  496 |   +1.03  518 |  +12.93  642 |  Missouri St.
 393  Journey Houston           =  +2.27      152  |   +0.90  699 |   +1.37  310 |  +19.98  409 |  Iowa
 394  Daniah Trammell           =  +2.26      148  |   +1.11  585 |   +1.16  429 |  +20.70  392 |  Arkansas
 395  Landon Forbes             =  +2.26      143  |   +1.44  413 |   +0.83  668 |  +16.09  525 |  Missouri St.
 396  Laniah Wills              =  +2.26      144  |   +2.33  157 |   -0.07 1631 |  +28.08  213 |  Butler
 397  Olivia Hamlin             =  +2.25      205  |   +2.46  133 |   -0.20 1782 |  +22.64  337 |  BYU
 398  Kyiah Prestridge          =  +2.25      180  |   +1.58  348 |   +0.67  826 |  +18.70  445 |  Arkansas
 399  Sitaya Fagan              =  +2.25      101  |   +1.52  366 |   +0.73  774 |  +33.38  134 |  Southern California
 400  Tzoana Tampakou           =  +2.25      130  |   +0.49 1019 |   +1.76  167 |  +19.28  429 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Ruby Whitehorn            =  +2.25      174  |   +1.32  459 |   +0.92  602 |  +21.89  361 |  Arizona St.
 402  Evelina Otto              =  +2.24      129  |   +1.74  283 |   +0.51  981 |  +18.96  438 |  Utah
 403  Pania Davis               =  +2.24       89  |   +1.61  332 |   +0.63  861 |  +32.48  143 |  Southern California
 404  Jill Jekot                =  +2.24      146  |   +1.45  406 |   +0.79  718 |   +5.74 1023 |  Saint Joseph's
 405  Natalya Hodge             =  +2.23      173  |   +0.98  649 |   +1.26  375 |  +18.89  439 |  Missouri
 406  Mariah Clayton            =  +2.23      163  |   +1.60  341 |   +0.64  858 |  +15.72  537 |  Southern Miss.
 407  Ny'Ceara Pryor            =  +2.23      206  |   +1.25  489 |   +0.98  559 |  +13.30  624 |  St. John's (NY)
 408  Amiya Joyner              =  +2.23      149  |   +1.92  230 |   +0.31 1174 |  +32.30  146 |  Louisville
 409  Emily McElmurry           =  +2.23      119  |   +1.34  453 |   +0.89  627 |   +8.74  836 |  Eastern Wash.
 410  GiGi Battle               =  +2.22       97  |   +1.56  353 |   +0.66  843 |  +31.70  155 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Ja'Kyah Smith             =  +2.22      174  |   +0.92  686 |   +1.30  356 |  +25.53  262 |  Tulane
 412  Lani Smallwood            =  +2.22       89  |   +0.79  775 |   +1.43  288 |  +31.38  159 |  Mississippi St.
 413  Fatmata Janneh            =  +2.21      155  |   +1.89  239 |   +0.32 1157 |  +22.69  335 |  Tennessee
 414  Taya Ellis                =  +2.21      169  |   +0.55  956 |   +1.65  202 |  +26.90  230 |  Butler
 415  Ksenija Scepanovic        =  +2.21      198  |   +0.83  747 |   +1.38  308 |  +10.34  766 |  Seton Hall
 416  Ruby Perkins              =  +2.21      227  |   +0.59  926 |   +1.61  218 |  +19.33  427 |  California
 417  Emma Broliron             =  +2.20       90  |   +0.62  907 |   +1.58  230 |  +28.62  203 |  Michigan St.
 418  Aniya Trent               =  +2.20      173  |   +0.99  644 |   +1.21  398 |  +23.48  316 |  Virginia Tech
 419  Peyton Gerdes             =  +2.19      215  |   +0.43 1067 |   +1.75  170 |  +14.44  582 |  High Point
 420  Fiona Hastick             =  +2.18      181  |   +0.89  705 |   +1.30  354 |   +8.45  847 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Kinley Lewis              =  +2.18      113  |   +0.27 1248 |   +1.92  128 |  +14.39  584 |  James Madison
 422  Ari Long                  =  +2.18      270  |   +1.39  434 |   +0.79  712 |  +14.49  577 |  Oregon
 423  Juliann Woodard           =  +2.18      257  |   +0.50 1008 |   +1.68  198 |  +13.03  636 |  High Point
 424  Hope Hassmann             =  +2.17      142  |   +1.67  304 |   +0.50  985 |   +8.16  870 |  Idaho
 425  Olivia Jones              =  +2.17      216  |   +1.92  231 |   +0.25 1232 |  +26.48  240 |  Vanderbilt
 426  Natalia Chavez            =  +2.16       88  |   +1.44  412 |   +0.73  781 |  +22.36  343 |  Abilene Christian
 427  Ariyana Cradle            =  +2.16      145  |   +1.34  454 |   +0.82  670 |  +29.50  187 |  Louisville
 428  Lola Donez                =  +2.16      138  |   +1.12  575 |   +1.04  514 |  +13.93  602 |  Fresno St.
 429  Natasa Tausova            =  +2.15       93  |   +1.35  450 |   +0.80  704 |  +20.78  391 |  San Francisco
 430  Leah Philpotts            =  +2.15      116  |   -0.16 1663 |   +2.31   63 |  +19.79  416 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Alisa Williams            =  +2.14      126  |   +1.01  631 |   +1.13  455 |  +26.07  247 |  Indiana
 432  Phoenix Stotijn           =  +2.14      208  |   +0.95  668 |   +1.19  411 |  +14.26  591 |  Auburn
 433  Brooke Coffey             =  +2.14       90  |   +0.29 1218 |   +1.84  145 |  +40.57   65 |  Alabama
 434  Jamisyn Stinson           =  +2.13      145  |   +1.41  423 |   +0.73  779 |   +6.33  986 |  North Florida
 435  Jordin Blackmon           =  +2.13      174  |   +0.65  873 |   +1.48  269 |  +21.93  359 |  Rice
 436  Zoe Borter                =  +2.13      160  |   +0.54  960 |   +1.58  233 |  +10.23  768 |  UC Santa Barbara
 437  LA Sneed                  =  +2.12      169  |   +1.91  234 |   +0.21 1284 |  +24.54  281 |  Oklahoma St.
 438  Kendall Bennett           =  +2.12      257  |   +1.33  455 |   +0.78  722 |   +3.55 1174 |  Binghamton
 439  Zoe Best                  =  +2.11      152  |   +0.54  972 |   +1.58  238 |   +7.51  916 |  Charlotte
 440  Alisha Peavy              =  +2.11      168  |   +0.95  667 |   +1.16  425 |  +18.35  460 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jayda Brown               =  +2.10      137  |   -0.01 1522 |   +2.11   90 |  +28.85  199 |  Tulane
 442  Lizzy Spaight             =  +2.10       97  |   +0.83  750 |   +1.27  368 |  +29.99  178 |  Texas
 443  Abbey Schreacke           =  +2.10      110  |   +1.43  416 |   +0.67  832 |  +21.78  363 |  Missouri
 444  Zoey Ward                 =  +2.10      247  |   +2.45  135 |   -0.35 1980 |  +14.91  561 |  DePaul
 445  Arisa Ihara               =  +2.09      215  |   +1.84  253 |   +0.25 1241 |  +12.30  663 |  Richmond
 446  Zachara Perkins           =  +2.08      261  |   +2.09  195 |   -0.02 1573 |  +18.98  437 |  Rutgers
 447  EJ Bender                 =  +2.07      108  |   +1.80  265 |   +0.27 1217 |   +7.47  919 |  Villanova
 448  Camryn Tade               =  +2.07      200  |   +1.24  492 |   +0.83  667 |   +7.82  894 |  Army West Point
 449  Caroline Dotsey           =  +2.07      160  |   +0.92  687 |   +1.15  439 |  +10.26  767 |  Massachusetts
 450  Johanna Potter            =  +2.07      115  |   +0.32 1185 |   +1.75  172 |  +17.83  473 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Brittany Harshaw          =  +2.07      222  |   +0.73  821 |   +1.34  331 |  +11.78  688 |  Kansas
 452  Brooklynn Haywood         =  +2.07      191  |   +2.14  182 |   -0.08 1638 |  +14.85  564 |  Oregon
 453  Eva Ruse                  =  +2.06      196  |   +1.79  271 |   +0.27 1210 |  +12.04  674 |  San Diego
 454  Grace Mbugua              =  +2.06       97  |   +0.93  677 |   +1.13  456 |  +34.77  114 |  Louisville
 455  Moriah Murray             =  +2.06      229  |   +1.23  498 |   +0.82  669 |  +11.58  701 |  Florida
 456  Rebecca Donnelly          =  +2.06      193  |   +1.61  331 |   +0.44 1036 |   +7.03  944 |  UC Davis
 457  Kassie Ingram             =  +2.05      154  |   +0.91  693 |   +1.14  446 |   +5.55 1041 |  Marshall
 458  Ayanna Patterson          =  +2.05       69  |   +1.49  382 |   +0.56  935 |  +43.10   43 |  Kentucky
 459  Jasmyn Cooper-Derba       =  +2.04      246  |   +2.04  207 |   +0.01 1540 |   +7.00  947 |  Northwestern
 460  Yu Han Lin                =  +2.03      185  |   +1.32  462 |   +0.72  788 |   +7.60  910 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Paris Gilmore             =  +2.03       66  |   +0.93  683 |   +1.10  474 |  +16.44  511 |  Marshall
 462  Clarence Djuela           =  +2.02       59  |   +0.67  862 |   +1.35  326 |  +31.79  151 |  Georgetown
 463  Amaya Stewart             =  +2.02      167  |   +1.88  245 |   +0.14 1371 |  +13.61  612 |  Rhode Island
 464  Abigail Wright            =  +2.02      232  |   +1.00  642 |   +1.02  530 |   +9.54  803 |  Harvard
 465  Shayla Smith              =  +2.02      206  |   +1.13  568 |   +0.89  626 |  +10.87  738 |  Temple
 466  Lay Fantroy               =  +2.00      185  |   +0.90  700 |   +1.11  470 |  +20.58  394 |  Texas St.
 467  Ally Sweeney              =  +2.00      280  |   +2.41  142 |   -0.41 2043 |  +10.13  772 |  Richmond
 468  Sophie Glancey            =  +1.99      213  |   +2.48  124 |   -0.49 2125 |   +9.16  820 |  Santa Clara
 469  Alyssa Latham             =  +1.99      122  |   +1.14  557 |   +0.85  655 |  +22.12  349 |  Virginia Tech
 470  Rhyan Mogel               =  +1.99      143  |   +0.84  737 |   +1.15  438 |  +11.32  712 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Kyndal Walker             =  +1.99       59  |   +0.38 1124 |   +1.61  222 |   +9.20  818 |  Georgia Tech
 472  Jana El Alfy              =  +1.99       72  |   +0.63  896 |   +1.36  317 |  +21.31  371 |  UConn
 473  Clare Valentine           =  +1.99      167  |   +0.56  953 |   +1.43  286 |   +7.41  923 |  Idaho St.
 474  Natalie Picton            =  +1.98      174  |   +0.38 1132 |   +1.61  220 |  +15.80  535 |  Sacramento St.
 475  Aga Makurat               =  +1.98      228  |   +1.16  545 |   +0.82  672 |  +19.43  425 |  Florida St.
 476  Skylar Forbes             =  +1.98      220  |   +1.95  224 |   +0.03 1518 |   +8.57  845 |  West Virginia
 477  Reniya Kelly              =  +1.98      185  |   +1.49  385 |   +0.49  995 |   +9.98  776 |  North Carolina
 478  Bri Robinson              =  +1.98      131  |   +1.42  418 |   +0.55  938 |  +16.28  519 |  South Dakota
 479  Savannah Catalon          =  +1.97      248  |   +0.40 1103 |   +1.58  235 |   +5.67 1030 |  Seton Hall
 480  Ellie Muller              =  +1.96      139  |   +1.49  386 |   +0.48 1011 |  +20.12  406 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Journee Hampton           =  +1.96      177  |   +1.49  390 |   +0.48 1012 |   +6.75  959 |  UT Arlington
 482  Raegan McCowan            =  +1.95      213  |   +1.89  240 |   +0.06 1470 |  +24.57  280 |  Houston
 483  Ashley Knox               =  +1.95       83  |   +1.60  337 |   +0.35 1125 |  +23.18  323 |  Auburn
 484  Macie Mays                =  +1.95      202  |   +0.82  752 |   +1.12  457 |  +11.05  726 |  Missouri St.
 485  Riley Makalusky           =  +1.95      104  |   +1.68  297 |   +0.26 1221 |  +24.97  269 |  Tennessee
 486  Callin Hake               =  +1.95      194  |   +0.47 1037 |   +1.48  268 |  +20.98  383 |  Oklahoma St.
 487  Tanja Valancic            =  +1.94      177  |   +0.82  754 |   +1.12  460 |   +0.04 1425 |  Washington St.
 488  Louann Battiston          =  +1.93      269  |   +0.10 1427 |   +1.84  148 |  +16.30  516 |  Rice
 489  Aina Cargol               =  +1.93      198  |   +0.38 1120 |   +1.55  249 |  +12.34  662 |  San Francisco
 490  Kelsey Joens              =  +1.93      161  |   +0.65  874 |   +1.27  369 |   +2.52 1230 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Rachel Wirts              =  +1.93       66  |   +0.16 1359 |   +1.77  164 |  +15.89  533 |  Villanova
 492  Aneisha Scott             =  +1.92      255  |   +1.77  279 |   +0.15 1358 |  +10.53  757 |  Richmond
 493  Karina Bystry             =  +1.92      175  |   +0.80  767 |   +1.11  468 |  +24.77  275 |  Butler
 494  Blanca Thomas             =  +1.91      126  |   +1.18  535 |   +0.73  770 |  +17.07  488 |  North Carolina
 495  Naomy Zonzon-Huyghe       =  +1.91      134  |   +0.31 1197 |   +1.60  224 |  +10.48  760 |  UC Santa Barbara
 496  Tutu Clayton              =  +1.91      263  |   +1.00  641 |   +0.91  611 |  +10.45  761 |  UIC
 497  Taliyah Logwood           =  +1.90      131  |   +1.63  322 |   +0.27 1215 |  +14.32  588 |  Temple
 498  Jhai Johnson              =  +1.90      130  |   +0.98  651 |   +0.92  606 |  +27.44  218 |  Vanderbilt
 499  Anisa Akinola             =  +1.89       66  |   +0.17 1344 |   +1.72  180 |  +12.01  676 |  Queens (NC)
 500  Kathy Kersaint            =  +1.89      171  |   +0.67  860 |   +1.21  395 |  +11.72  693 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Madison Morson            =  +1.89      121  |   +0.91  695 |   +0.98  557 |  +19.88  414 |  Arizona St.
 502  Gabriella Kelley          =  +1.89       87  |   +0.88  710 |   +1.00  542 |  +20.34  400 |  Penn
 503  Brooke Zartman            =  +1.88      119  |   -0.36 1864 |   +2.24   72 |  +22.81  334 |  Miami (OH)
 504  Kalysta Martin            =  +1.88      108  |   +0.83  749 |   +1.06  502 |  +17.88  471 |  North Texas
 505  Nyadieng Yiech            =  +1.88      207  |   +1.03  621 |   +0.85  654 |   +7.71  902 |  Grand Canyon
 506  Jacy Weisbrod             =  +1.88       81  |   +0.50 1009 |   +1.38  307 |  +33.67  130 |  Butler
 507  Aiyanna Perkins           =  +1.87      162  |   +0.54  964 |   +1.32  343 |   +9.48  805 |  Massachusetts
 508  Ann Zachariah             =  +1.87      138  |   +1.29  473 |   +0.57  914 |  +19.78  417 |  VCU
 509  Delanie Hill              =  +1.86      218  |   +1.78  275 |   +0.08 1446 |  +11.71  694 |  Rhode Island
 510  Grace Oliver              =  +1.86      129  |   +1.18  531 |   +0.68  821 |  +18.32  462 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Alicia Newell             =  +1.86      216  |   +0.78  781 |   +1.08  488 |   +5.38 1049 |  George Washington
 512  Brianna Mead              =  +1.85      124  |   +0.73  822 |   +1.12  461 |   +6.85  952 |  North Florida
 513  Lydia Chatira             =  +1.85      271  |   +1.60  338 |   +0.25 1240 |   +8.41  852 |  Harvard
 514  Sylvie Jackson            =  +1.85       69  |   +0.73  820 |   +1.12  463 |  +22.91  328 |  Davidson
 515  Cristina Parrella         =  +1.85      115  |   +0.10 1421 |   +1.74  173 |  +11.54  705 |  Princeton
 516  Kaleo Anderson            =  +1.84      112  |   +0.07 1455 |   +1.77  163 |  +24.34  287 |  Virginia Tech
 517  Taissa Queiroz            =  +1.84      108  |   +0.89  704 |   +0.95  577 |  +16.41  512 |  North Carolina
 518  Vienna Murray             =  +1.84       68  |   +1.19  529 |   +0.65  844 |  +45.04   35 |  Oklahoma
 519  Meadow Roland             =  +1.84      203  |   +1.61  328 |   +0.23 1262 |   +3.91 1141 |  UNLV
 520  Orlagh Gormley            =  +1.84      208  |   +1.87  247 |   -0.03 1591 |   +4.20 1120 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Spela Brecelj             =  +1.84      155  |   +1.62  326 |   +0.22 1273 |  +16.32  515 |  California Baptist
 522  Kyla Abraham              =  +1.84       80  |   +0.67  867 |   +1.17  418 |  +37.49   90 |  Baylor
 523  Samantha Voll             =  +1.84       70  |   +1.52  370 |   +0.32 1153 |  +22.84  332 |  St. Thomas (MN)
 524  Kendall Puryear           =  +1.84      239  |   +0.81  765 |   +1.03  522 |   +7.75  899 |  South Fla.
 525  Claire Johnson            =  +1.83      187  |   +1.13  567 |   +0.70  803 |   +6.40  978 |  Murray St.
 526  Emily Robinson            =  +1.83      263  |   +1.59  345 |   +0.24 1246 |  +15.28  553 |  Arkansas
 527  Tiara Thompson            =  +1.82       95  |   +0.14 1382 |   +1.69  193 |  +21.35  370 |  UNCW
 528  Victoria Flores           =  +1.82       77  |   +0.38 1126 |   +1.44  284 |  +22.12  350 |  Rice
 529  Jami Hill                 =  +1.81      112  |   +2.03  209 |   -0.21 1792 |  +37.05   97 |  Pittsburgh
 530  Ella Riggs                =  +1.81      120  |   +1.00  639 |   +0.81  686 |   -1.98 1571 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jaliya Davis              =  +1.81      231  |   +1.59  342 |   +0.22 1278 |   +8.90  831 |  Kansas
 532  Charnelle Hoof            =  +1.81      174  |   +0.12 1399 |   +1.69  194 |   -0.42 1455 |  Nicholls
 533  Eve Alexander             =  +1.81      119  |   +0.69  849 |   +1.12  462 |   +7.73  900 |  FGCU
 534  Savi Mi                   =  +1.80      136  |   +1.57  352 |   +0.24 1254 |  +14.41  583 |  San Francisco
 535  Mikaia Litza              =  +1.80      268  |   +2.17  177 |   -0.37 1996 |  +13.97  598 |  DePaul
 536  Kate Hollifield           =  +1.80      111  |   +1.00  640 |   +0.80  706 |  +16.04  527 |  Western Caro.
 537  Bralyah Miller            =  +1.79       72  |   +1.22  511 |   +0.58  911 |  +20.89  386 |  North Texas
 538  Leyre Urdiain             =  +1.79       86  |   +0.87  717 |   +0.92  600 |  +25.88  253 |  Georgia Tech
 539  Erica Gribble             =  +1.79       76  |   +1.67  301 |   +0.12 1401 |  +26.86  234 |  Virginia
 540  Anya McKenzie             =  +1.79      105  |   +1.12  576 |   +0.67  828 |  +18.34  461 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Whitley Rogers            =  +1.79      125  |   +1.82  259 |   -0.03 1586 |  +20.81  388 |  Arkansas
 542  Mafalda Monteiro          =  +1.78      140  |   +0.32 1184 |   +1.46  273 |  +14.34  586 |  Bowling Green
 543  Shorna Preston            =  +1.78       86  |   -0.69 2248 |   +2.47   40 |  +11.68  695 |  FIU
 544  Martina Borrellas         =  +1.78      177  |   +1.52  368 |   +0.26 1223 |  +12.17  667 |  Rhode Island
 545  Kinley Asp                =  +1.77      210  |   +1.24  497 |   +0.53  956 |   +7.25  931 |  Marquette
 546  Martina Boba              =  +1.77      146  |   +0.74  815 |   +1.04  517 |  +11.60  700 |  Bryant
 547  Channah Gannon            =  +1.77      114  |   +0.06 1467 |   +1.71  186 |   +3.86 1148 |  Southern Ind.
 548  Macy Spencer              =  +1.77      181  |   +0.43 1073 |   +1.34  338 |  +15.78  536 |  VCU
 549  Emma Risch                =  +1.77      146  |   +1.30  469 |   +0.47 1017 |  +21.18  379 |  Florida St.
 550  Rylie Theuerkauf          =  +1.77      174  |   +0.98  650 |   +0.79  716 |  +21.19  378 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Vivian Iwuchukwu          =  +1.77      212  |   +1.63  318 |   +0.13 1386 |   +9.74  792 |  Florida
 552  Rayna Williams            =  +1.77       99  |   +0.13 1385 |   +1.63  210 |   -3.71 1682 |  A&M-Corpus Christi
 553  Mary Ashley Stevenson     =  +1.76      178  |   +1.11  583 |   +0.64  852 |   +0.79 1372 |  Columbia
 554  Riley Grohman             =  +1.75      130  |   +1.05  608 |   +0.71  799 |  +14.79  568 |  Abilene Christian
 555  Ahrray Young              =  +1.75      108  |   +0.35 1153 |   +1.40  301 |   +7.63  907 |  UC Irvine
 556  Sophie Swanson            =  +1.74      198  |   +1.89  241 |   -0.15 1714 |   +6.85  951 |  Dayton
 557  Louis Volker              =  +1.74      227  |   +1.50  376 |   +0.24 1247 |  +15.50  545 |  DePaul
 558  Tayla Thomas              =  +1.74      151  |   +1.58  347 |   +0.16 1352 |  +20.65  393 |  Minnesota
 559  Erica Finney              =  +1.74      126  |   +1.68  298 |   +0.06 1471 |  +15.95  531 |  LMU (CA)
 560  Gigi Bower                =  +1.73       85  |   +0.85  730 |   +0.88  635 |  +13.39  619 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Anala Nelson              =  +1.73      167  |   +0.64  880 |   +1.09  482 |  +13.13  635 |  ETSU
 562  Kimora Fields             =  +1.73       97  |   +1.37  441 |   +0.36 1111 |  +27.52  217 |  Clemson
 563  Bryn Martin               =  +1.73      130  |   +1.30  465 |   +0.43 1051 |  +22.85  331 |  Ohio St.
 564  Crystal Henderson         =  +1.73      225  |   +1.20  522 |   +0.53  958 |  +19.02  436 |  Texas St.
 565  Jordan Hunter             =  +1.72      182  |   +0.91  696 |   +0.82  681 |  +11.57  703 |  Memphis
 566  Latazia Williamson        =  +1.72      143  |   +0.81  760 |   +0.91  616 |  +13.44  615 |  South Dakota
 567  Knisha Godfrey            =  +1.72      113  |   +0.82  756 |   +0.90  622 |  +24.80  274 |  Ole Miss
 568  Alaina Williams           =  +1.72      141  |   +1.06  604 |   +0.66  842 |  +15.71  538 |  UMBC
 569  Myanna Hatchette          =  +1.72      220  |   +0.42 1086 |   +1.30  352 |   +4.75 1084 |  Siena
 570  Kassidy Thompson          =  +1.72      139  |   +0.53  987 |   +1.19  408 |  +12.87  647 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Mya Moore                 =  +1.72      162  |   +0.96  659 |   +0.76  749 |   +7.77  895 |  Creighton
 572  Tierney Madigan           =  +1.72      201  |   +1.54  362 |   +0.18 1323 |   +3.15 1200 |  Milwaukee
 573  Niamya Holloway           =  +1.71      128  |   +0.26 1254 |   +1.45  275 |   +8.25  865 |  Creighton
 574  Eris Lester               =  +1.71       74  |   +1.15  548 |   +0.56  932 |  +24.27  290 |  Virginia
 575  Jaylah Lampley            =  +1.71      247  |   +0.92  685 |   +0.79  720 |  +20.06  407 |  Rutgers
 576  Maya Braxton-Young        =  +1.71      170  |   +0.95  669 |   +0.76  741 |  +11.56  704 |  New Hampshire
 577  Isabella Wesley           =  +1.70      190  |   +0.83  743 |   +0.87  642 |   +5.71 1027 |  Brown
 578  Lauren Whittaker          =  +1.70      223  |   +1.10  587 |   +0.60  887 |   +5.97 1013 |  Gonzaga
 579  Brianna McDermott         =  +1.70      158  |   +1.35  448 |   +0.35 1122 |   +1.94 1268 |  Holy Cross
 580  Brecken Snotherly         =  +1.69      249  |   +0.96  655 |   +0.73  775 |  +12.02  675 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Shakira Gresham           =  +1.69      110  |   +0.44 1061 |   +1.25  377 |   +3.65 1165 |  Longwood
 582  Vivien Nejašmić           =  +1.69      146  |   +0.01 1503 |   +1.68  197 |   +3.63 1166 |  La Salle
 583  Kylie Ray                 =  +1.68      229  |   +1.38  440 |   +0.31 1172 |   +9.28  812 |  San Diego
 584  McKinley Willardson       =  +1.68      110  |   +0.15 1364 |   +1.53  255 |  +16.89  496 |  California Baptist
 585  Deborah Davenport         =  +1.68       69  |   +0.61  912 |   +1.07  495 |  +30.38  173 |  Arizona St.
 586  Alyssa Sand               =  +1.67      102  |   +0.77  786 |   +0.90  624 |  +12.99  639 |  St. Thomas (MN)
 587  Teigh Yeast               =  +1.67      228  |   +0.44 1059 |   +1.23  386 |   +7.86  891 |  Robert Morris
 588  Caya Smith                =  +1.67      186  |   +1.71  286 |   -0.05 1602 |  +30.34  175 |  Oklahoma
 589  Celena Grant              =  +1.66      124  |   +1.42  420 |   +0.24 1244 |   +0.42 1396 |  Canisius
 590  Sarah Rambus              =  +1.65      205  |   +1.13  563 |   +0.52  969 |  +16.27  520 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Shelby Bowman             =  +1.65      105  |   +1.22  510 |   +0.43 1045 |   +9.24  815 |  Western Ill.
 592  Rachael Okokoh            =  +1.65      107  |   -0.08 1597 |   +1.73  178 |  +24.02  295 |  Ole Miss
 593  Kya Hurt                  =  +1.64       66  |   +1.63  320 |   +0.01 1533 |  +21.42  369 |  UCF
 594  Marie Outlay              =  +1.64      137  |   +0.63  890 |   +1.01  535 |   +3.61 1168 |  Detroit Mercy
 595  Camdyn Nelson             =  +1.64      233  |   +1.70  292 |   -0.05 1610 |   +6.34  983 |  Northwestern
 596  Marissa Gingrich          =  +1.64      114  |   +0.11 1415 |   +1.53  253 |  +15.62  540 |  NJIT
 597  Sa'Mya Wyatt              =  +1.64      169  |   +0.67  861 |   +0.97  569 |  +14.28  590 |  St. John's (NY)
 598  Destiny Agubata           =  +1.64      204  |   +1.39  432 |   +0.25 1237 |   +7.64  905 |  Georgetown
 599  Ainaya Williams           =  +1.64      138  |   +0.82  757 |   +0.82  680 |  +12.96  641 |  Memphis
 600  Shannon Blacher           =  +1.63      150  |   +0.49 1013 |   +1.14  448 |   +0.25 1410 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Sharni Reisinger          =  +1.63      135  |   +0.28 1233 |   +1.35  323 |  +15.41  547 |  Davidson
 602  Divine Dibula             =  +1.63      174  |   +1.19  530 |   +0.44 1038 |  +11.04  728 |  Monmouth
 603  Vanessa Harris            =  +1.63      238  |   +0.77  789 |   +0.86  653 |   +9.77  787 |  Florida
 604  Ivana Krajina             =  +1.63      105  |   +0.18 1327 |   +1.44  282 |  +21.19  377 |  LMU (CA)
 605  Jaida Civil               =  +1.63      146  |   -0.05 1567 |   +1.68  195 |  +21.21  376 |  Ole Miss
 606  Ella Uriarte              =  +1.63      131  |   +1.01  636 |   +0.62  874 |   +6.11 1001 |  Idaho
 607  Brittani Wells            =  +1.62      219  |   +1.50  375 |   +0.11 1409 |  +14.62  573 |  Louisiana Tech
 608  Elena Alvarez Castellanos =  +1.60      181  |   +0.36 1144 |   +1.25  379 |   +8.42  851 |  Davidson
 609  Serenity Lancaster        =  +1.60       66  |   +1.62  325 |   -0.02 1569 |  +21.09  381 |  St. John's (NY)
 610  Nataliyah Gray            =  +1.60      103  |   +0.26 1253 |   +1.34  328 |  +24.12  292 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Izzie Harms               =  +1.60       74  |   +0.43 1071 |   +1.17  421 |  +18.86  440 |  Boise St.
 612  Kate Amelotte             =  +1.60       81  |   -0.47 1981 |   +2.07   97 |  +13.15  634 |  Creighton
 613  Tyreona Sibley            =  +1.60      153  |   +0.63  893 |   +0.96  571 |  +19.10  433 |  Georgia
 614  Natassja Kolff            =  +1.59       67  |   +0.59  924 |   +1.00  545 |  +32.73  141 |  Rutgers
 615  Vittoria Blasigh          =  +1.59      316  |   +1.24  493 |   +0.35 1117 |   +8.44  848 |  UCF
 616  Alexis Bordas             =  +1.59       59  |   +0.43 1070 |   +1.16  432 |  +23.59  311 |  West Virginia
 617  Somto Okafor              =  +1.59       72  |   +0.83  748 |   +0.76  746 |  +29.63  182 |  UCLA
 618  Keira Lindemans           =  +1.58       92  |   +1.41  422 |   +0.17 1326 |   +9.97  777 |  Oregon St.
 619  Stefanie Ingram           =  +1.58      254  |   +1.17  540 |   +0.41 1061 |   +6.79  956 |  South Fla.
 620  Reyleigh Hess             =  +1.58      138  |   +1.11  584 |   +0.47 1014 |  +15.94  532 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Hilke Feldrappe           =  +1.58      190  |   +0.29 1216 |   +1.29  360 |   -0.65 1475 |  Columbia
 622  Paloma Garcia Rosado      =  +1.58      115  |   +0.24 1273 |   +1.34  329 |   +2.45 1237 |  Hofstra
 623  Riley Weiss               =  +1.57      220  |   +1.80  266 |   -0.23 1805 |   -0.89 1491 |  Columbia
 624  Kimora Hughes             =  +1.57      109  |   -0.88 2426 |   +2.45   47 |   -1.75 1554 |  Troy
 625  Taylor Wilson             =  +1.57      170  |   +0.20 1301 |   +1.36  313 |   +6.61  968 |  Army West Point
 626  Lala Woods                =  +1.56      170  |   +1.04  611 |   +0.52  971 |   +7.03  945 |  Maine
 627  Dasha Biriuk              =  +1.56       79  |   +0.85  727 |   +0.71  795 |  +18.79  444 |  Grand Canyon
 628  Zawadi Ogot               =  +1.55      108  |   +0.35 1151 |   +1.20  405 |  +12.73  650 |  Fresno St.
 629  Neleigh Gessert           =  +1.55      130  |   +0.23 1282 |   +1.32  345 |   +6.71  962 |  Creighton
 630  Olivia Downs              =  +1.55      161  |   +0.77  795 |   +0.78  726 |  +10.70  748 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Delaney White             =  +1.55      105  |   -0.26 1752 |   +1.81  157 |   +7.29  930 |  UC Irvine
 632  Safi Kolliegbo            =  +1.54      187  |   +1.32  461 |   +0.22 1268 |   -0.02 1432 |  Delaware
 633  Kayl Petersen             =  +1.54      212  |   +1.47  395 |   +0.06 1467 |   +6.25  989 |  Marquette
 634  Logyn Greer               =  +1.54      175  |   +0.33 1170 |   +1.20  402 |  +11.53  706 |  Colorado
 635  Maggie Hutka              =  +1.54      165  |   +0.80  772 |   +0.74  766 |   +5.34 1054 |  Idaho St.
 636  Ja'Quoia Jones-Brown      =  +1.53      138  |   +0.43 1068 |   +1.10  475 |  +11.97  681 |  James Madison
 637  Molly Rullo               =  +1.53      189  |   +0.83  745 |   +0.70  805 |   +4.43 1108 |  Drexel
 638  Aliyahna Morris           =  +1.53      191  |   +1.66  306 |   -0.13 1695 |   +0.62 1387 |  Arizona
 639  Tanyuel Welch             =  +1.53      188  |   +1.87  248 |   -0.34 1971 |  +13.39  618 |  Missouri
 640  Lucile Jerome             =  +1.53      229  |   +2.38  151 |   -0.85 2470 |   +5.95 1014 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Ines Garcia Monje         =  +1.52      130  |   +0.37 1137 |   +1.16  428 |   +9.77  789 |  Davidson
 642  Vanessa McManus           =  +1.52      180  |   +1.21  512 |   +0.31 1170 |  +11.72  692 |  Monmouth
 643  Shailyn Pinkney           =  +1.52       62  |   +0.57  937 |   +0.94  585 |  +18.30  464 |  Seton Hall
 644  Danielle Osho             =  +1.51      209  |   +0.18 1334 |   +1.34  339 |  +11.29  714 |  Auburn
 645  Malia Ruud                =  +1.51      137  |   +0.16 1360 |   +1.36  322 |   +0.07 1418 |  Washington St.
 646  Asha Sra                  =  +1.51      113  |   -0.41 1918 |   +1.92  125 |  +24.87  273 |  Tulane
 647  Sophia Gregory            =  +1.51      107  |   -0.12 1627 |   +1.62  213 |   +3.61 1169 |  Liberty
 648  Joy Egbuna                =  +1.50       85  |   +0.88  709 |   +0.62  870 |  +25.77  256 |  Florida St.
 649  Kennedy Umeh              =  +1.50       61  |   +0.57  942 |   +0.93  592 |  +10.74  746 |  Stanford
 650  Júlia Garcia Roig         =  +1.49      184  |   +0.52  997 |   +0.97  561 |   +5.15 1065 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Cassidy Geddes            =  +1.49      165  |   +0.11 1412 |   +1.38  306 |   +3.96 1138 |  William & Mary
 652  Raina Tomasicka           =  +1.49      152  |   -0.33 1835 |   +1.82  151 |   +9.17  819 |  New Mexico St.
 653  Monet Dance               =  +1.49      137  |   +0.52  996 |   +0.97  563 |   +5.71 1026 |  William & Mary
 654  Edessa Noyan              =  +1.48       76  |   +1.55  358 |   -0.07 1628 |  +35.16  111 |  Nebraska
 655  Allison Kaminski          =  +1.48       71  |   +1.31  464 |   +0.18 1321 |   -6.23 1859 |  FDU
 656  Eva Levingston            =  +1.48       72  |   +0.75  810 |   +0.74  769 |  +12.01  678 |  Robert Morris
 657  London Weaver             =  +1.48      134  |   -0.05 1561 |   +1.53  254 |  +10.75  743 |  Chattanooga
 658  Stella Szabo              =  +1.48      131  |   +1.48  391 |   -0.00 1551 |   -4.05 1711 |  Pacific
 659  MacKenzie Givens          =  +1.48      175  |   +1.33  456 |   +0.14 1369 |   +8.91  830 |  Marquette
 660  Jovi Lefotu               =  +1.48      168  |   +0.40 1098 |   +1.08  486 |   +1.12 1339 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Leia Edwards              =  +1.48      155  |   +1.15  549 |   +0.33 1145 |   +2.43 1238 |  Lehigh
 662  Aolani Woldai             =  +1.47      160  |   +0.11 1413 |   +1.36  318 |  +14.89  562 |  UTEP
 663  Lyriq Mastin              =  +1.47      104  |   +0.26 1251 |   +1.21  399 |   +2.88 1212 |  Tennessee Tech
 664  Khadee Hession            =  +1.47      134  |   +1.07  598 |   +0.40 1072 |  +22.26  346 |  Tulane
 665  Alana Reddy               =  +1.47       92  |   +0.12 1402 |   +1.35  325 |   +9.74  791 |  Lehigh
 666  Elina Aarnisalo           =  +1.46      120  |   +1.63  319 |   -0.17 1736 |  +17.52  481 |  UCLA
 667  Ja'Kahla Craft            =  +1.46      242  |   +0.17 1343 |   +1.29  358 |   +5.18 1063 |  Seton Hall
 668  Grace Ndubueze            =  +1.46       73  |   -0.03 1543 |   +1.50  261 |  +27.36  222 |  Mississippi St.
 669  Nastja Claessens          =  +1.46      238  |   +0.04 1482 |   +1.42  289 |  +12.91  644 |  Kansas St.
 670  Queen Ikhiuwu             =  +1.46      127  |   +0.04 1479 |   +1.42  293 |  +14.59  574 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Brooke Bender             =  +1.46       78  |   +0.45 1050 |   +1.01  538 |  +12.35  661 |  Villanova
 672  Addison Harris            =  +1.46      112  |   -0.43 1930 |   +1.88  137 |   -0.74 1484 |  Montana St.
 673  Madison O'Connor          =  +1.46       79  |   +0.38 1119 |   +1.07  492 |   +1.10 1343 |  Montana St.
 674  Thalia Shepard            =  +1.45      184  |   +0.00 1515 |   +1.45  279 |   +0.88 1363 |  Towson
 675  Ava Schmidt               =  +1.45      109  |   +0.85  728 |   +0.60  894 |  +16.51  507 |  Santa Clara
 676  Mallory Heyer             =  +1.45      241  |   +1.89  242 |   -0.44 2072 |  +13.77  607 |  Oregon
 677  Emerald Parker            =  +1.45      163  |   +0.34 1159 |   +1.10  472 |  +19.22  430 |  Texas A&M
 678  Alonya Waldon             =  +1.44       98  |   +2.50  121 |   -1.06 2612 |   +6.04 1007 |  North Florida
 679  Halli Poock               =  +1.44      246  |   +2.34  154 |   -0.89 2501 |   +4.20 1121 |  Murray St.
 680  Praise Egharevba          =  +1.44       94  |   +1.01  632 |   +0.43 1044 |  +10.22  770 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Meri Kanerva              =  +1.44      268  |   +0.53  977 |   +0.91  618 |   +5.63 1035 |  Xavier
 682  Ashna Tambe               =  +1.44       59  |   +1.02  624 |   +0.42 1055 |  +22.44  341 |  Penn
 683  Teagan Mallegni           =  +1.43      222  |   +0.64  879 |   +0.79  721 |  +13.94  599 |  Wisconsin
 684  Ellie Brueggemann         =  +1.43      100  |   +1.39  433 |   +0.04 1500 |  +23.65  306 |  Oklahoma St.
 685  Emilie Bessell            =  +1.43      177  |   +1.00  638 |   +0.43 1048 |   +9.80  784 |  Davidson
 686  Adaline Sheplee           =  +1.43      218  |   +1.04  609 |   +0.39 1086 |  +13.31  623 |  Wisconsin
 687  Brooke Winchester         =  +1.43       90  |   +1.26  487 |   +0.17 1329 |   +7.47  918 |  North Florida
 688  Sofia Alonso              =  +1.43      190  |   +2.33  155 |   -0.91 2514 |  +12.87  645 |  California Baptist
 689  Reychel Douglas           =  +1.43      118  |   +0.40 1097 |   +1.03  524 |  +19.46  424 |  Rice
 690  Nile Muguira Orbe         =  +1.42       88  |   +0.64  883 |   +0.78  723 |  +11.03  729 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Anna Liepina              =  +1.42      107  |   +1.14  554 |   +0.28 1205 |  +22.92  327 |  Miami (FL)
 692  Caitie Gingras            =  +1.41       78  |   +1.68  296 |   -0.27 1870 |   +7.20  934 |  Eastern Wash.
 693  TaTianna Stovall          =  +1.41      161  |   +1.12  577 |   +0.30 1181 |   +7.97  883 |  Chattanooga
 694  Jianna Morris             =  +1.41      237  |   +1.41  421 |   -0.01 1558 |  +13.69  608 |  Arkansas
 695  Trystan James             =  +1.41      169  |   +1.11  580 |   +0.29 1188 |   +2.47 1235 |  UNLV
 696  Kaylah Turner             =  +1.41      201  |   +2.40  145 |   -1.00 2576 |   +8.37  855 |  Temple
 697  Maggie Mendelson          =  +1.40      146  |   -0.88 2425 |   +2.28   68 |   +5.35 1053 |  Pepperdine
 698  Maya Foz                  =  +1.40      166  |   +0.73  823 |   +0.68  825 |   +8.28  861 |  Grand Canyon
 699  Antonicia Moultrie        =  +1.40      102  |   +0.27 1244 |   +1.13  454 |   +8.87  833 |  Ohio
 700  Ande'a Cherisier          =  +1.40       63  |   +1.01  633 |   +0.39 1082 |  +37.86   87 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Olivia Leung              =  +1.39      216  |   +1.32  458 |   +0.07 1460 |   +6.46  976 |  Dayton
 702  Taylor Young              =  +1.39      227  |   +1.38  437 |   +0.01 1532 |   +3.91 1142 |  Oregon St.
 703  Olivia Johnston           =  +1.38      117  |   +0.35 1150 |   +1.03  519 |   +7.45  920 |  Lehigh
 704  Jalynn Bristow            =  +1.38      250  |   -0.49 1997 |   +1.87  139 |  +10.92  734 |  Texas Tech
 705  Gabby Grantham-Medley     =  +1.38      177  |   +1.25  490 |   +0.14 1382 |   +8.10  874 |  Duquesne
 706  Allison Heathcock         =  +1.38      172  |   +0.30 1209 |   +1.08  484 |   +5.26 1059 |  Creighton
 707  Arianna Jackson           =  +1.37      205  |   +0.68  859 |   +0.70  806 |  +19.91  412 |  Iowa St.
 708  Grace Slaughter           =  +1.37      261  |   +1.54  360 |   -0.17 1741 |  +12.16  669 |  Missouri
 709  Grace McDonough           =  +1.37      185  |   +0.85  733 |   +0.52  968 |   +8.26  864 |  James Madison
 710  Aniya Hooker              =  +1.37      199  |   +1.71  288 |   -0.34 1968 |   +8.43  849 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ella Ryan                 =  +1.37       79  |   +0.41 1092 |   +0.96  572 |  +29.31  191 |  Arizona St.
 712  Kailyn Gilbert            =  +1.37      249  |   +0.31 1195 |   +1.05  508 |  +15.58  541 |  Texas A&M
 713  Dee Alexander             =  +1.36      145  |   +1.23  502 |   +0.14 1381 |   +5.74 1024 |  Cincinnati
 714  Baylee Lowder             =  +1.36      118  |   +1.07  595 |   +0.29 1199 |   -1.38 1527 |  Coastal Carolina
 715  Olivia Anderson           =  +1.36       86  |   +0.33 1172 |   +1.02  529 |  +12.07  673 |  UC Santa Barbara
 716  Raven Preston             =  +1.35      138  |   +1.18  532 |   +0.17 1327 |   +8.38  853 |  App State
 717  Amaia Jackson             =  +1.35       67  |   +1.11  579 |   +0.24 1250 |  +29.38  189 |  Clemson
 718  Krista Lukasevica         =  +1.35      123  |   +0.79  777 |   +0.57  921 |  +14.57  575 |  UTEP
 719  Holland Harris            =  +1.35      100  |   +0.18 1331 |   +1.17  419 |  +22.26  345 |  Clemson
 720  Ashanti Fox               =  +1.35      186  |   +0.62  903 |   +0.73  777 |   +7.07  942 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Lucia France              =  +1.34      115  |   +0.84  736 |   +0.50  991 |  +10.95  732 |  ETSU
 722  Ella Trinkaus             =  +1.34       94  |   +0.73  816 |   +0.61  882 |  +11.14  722 |  St. Bonaventure
 723  Ava Miles                 =  +1.33       89  |   +1.39  431 |   -0.06 1620 |  +32.38  145 |  Nebraska
 724  Kristen McMillan          =  +1.33      149  |   +0.57  936 |   +0.76  751 |   +8.29  860 |  Indiana St.
 725  Tateyoina Harris          =  +1.33      120  |   +1.42  419 |   -0.10 1661 |   -1.99 1573 |  Coastal Carolina
 726  Marley Bell               =  +1.32      111  |   +1.21  517 |   +0.12 1403 |   +4.37 1111 |  Bethune-Cookman
 727  Alicia Courthiau          =  +1.32      222  |   +1.28  481 |   +0.05 1492 |  +13.24  626 |  Wisconsin
 728  Mary Hollensteiner        =  +1.32      164  |   +0.50 1010 |   +0.82  675 |   +8.71  838 |  Harvard
 729  Hannah Linthacum          =  +1.32      163  |   +0.95  666 |   +0.36 1105 |  +10.69  749 |  Missouri St.
 730  Kylee Fox                 =  +1.32      188  |   +1.81  263 |   -0.50 2130 |   +8.07  878 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Aima Ofunrein             =  +1.32      153  |   +1.26  485 |   +0.05 1480 |   +6.83  953 |  Brown
 732  Libby Hutton              =  +1.31      148  |   +1.69  295 |   -0.37 1999 |  +11.88  684 |  Boise St.
 733  Naylee Cortes             =  +1.31       93  |   +0.85  731 |   +0.46 1026 |  +17.67  476 |  UNCW
 734  Martina Anyango           =  +1.31      150  |   +0.72  825 |   +0.59  900 |  +13.37  620 |  Texas Tech
 735  Jasmine Bascoe            =  +1.31      252  |   +1.61  327 |   -0.31 1918 |   -0.16 1440 |  Villanova
 736  Ava Leroux                =  +1.31      149  |   +0.96  662 |   +0.35 1121 |   +8.05  879 |  Robert Morris
 737  Zoe Brooks                =  +1.30       73  |   +0.82  751 |   +0.48 1010 |  +26.01  250 |  NC State
 738  Keira Scott               =  +1.30      171  |   +0.20 1306 |   +1.10  473 |  +15.95  530 |  Syracuse
 739  Josie Agnew               =  +1.29      161  |   +0.07 1454 |   +1.22  393 |  +12.21  665 |  California Baptist
 740  Tyi Skinner               =  +1.29      187  |   +1.16  543 |   +0.13 1389 |  +14.52  576 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Kennedy Simpson           =  +1.29      101  |   +0.92  689 |   +0.38 1096 |  +29.60  183 |  Tulane
 742  Samirah Mamoudou          =  +1.29      140  |   +1.57  350 |   -0.28 1888 |   +0.28 1408 |  Jacksonville
 743  Emilija Dakic             =  +1.29       81  |   +0.69  845 |   +0.59  899 |  +23.46  317 |  Iowa St.
 744  La'Nya Foster             =  +1.29      197  |   +1.80  268 |   -0.51 2152 |  +12.40  660 |  Georgia Tech
 745  Eva Agba                  =  +1.28      185  |   +0.71  828 |   +0.57  925 |   +7.71  901 |  New Mexico St.
 746  Marta Guilera             =  +1.28       88  |   +0.00 1512 |   +1.28  365 |   +1.38 1305 |  Winthrop
 747  Ivy Brown                 =  +1.28      128  |   +1.14  559 |   +0.14 1372 |  +10.90  735 |  Fresno St.
 748  Bonnie Deas               =  +1.28      140  |   -0.60 2148 |   +1.88  136 |  +20.46  398 |  UCLA
 749  Aniah Smith               =  +1.27      120  |   +1.81  262 |   -0.54 2177 |   +0.95 1362 |  Jacksonville
 750  Yasmeen Schmidt           =  +1.27       87  |   +1.07  603 |   +0.21 1290 |  +11.66  697 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Zara Russell              =  +1.27      130  |   +1.11  582 |   +0.16 1353 |  +18.32  463 |  California
 752  Gianna Smith              =  +1.27       62  |   +0.92  688 |   +0.35 1124 |  +16.73  503 |  Colorado St.
 753  Karina Gordon             =  +1.27      148  |   +0.52  989 |   +0.74  763 |   +2.41 1240 |  FGCU
 754  Amourie Porter            =  +1.27      211  |   +1.62  324 |   -0.36 1983 |   +6.14  999 |  South Fla.
 755  Lilly Taulelei            =  +1.26      122  |   +0.66  868 |   +0.60  893 |  +17.74  475 |  Rice
 756  Meredith Tippner          =  +1.26      248  |   +0.15 1367 |   +1.11  469 |  +11.25  717 |  High Point
 757  Ella Weaver               =  +1.25      220  |   -0.09 1605 |   +1.34  334 |   +2.21 1252 |  Toledo
 758  Claire Sheppard           =  +1.25      126  |   +0.64  881 |   +0.61  881 |   +7.33  926 |  South Dakota St.
 759  Jovana Jevtovic           =  +1.25       92  |   +0.71  831 |   +0.53  955 |  +20.80  389 |  California
 760  Ashlinn James             =  +1.24      120  |   +1.21  516 |   +0.04 1508 |  +21.90  360 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kaylah Thornton           =  +1.24      162  |   +0.42 1082 |   +0.82  673 |   -4.81 1761 |  Akron
 762  Keanna Salave'a           =  +1.24      115  |   -0.14 1641 |   +1.38  305 |   +5.88 1018 |  Idaho
 763  Maren Westin              =  +1.23       97  |   +0.44 1056 |   +0.79  719 |   +4.82 1079 |  Green Bay
 764  Zhen Craft                =  +1.23      104  |   +0.10 1422 |   +1.13  451 |  +26.20  244 |  Tennessee
 765  Kayla Greyvensteyn        =  +1.23       60  |   +1.24  494 |   -0.01 1563 |   +5.99 1011 |  American
 766  Kate Novik                =  +1.23      186  |   +0.19 1324 |   +1.04  512 |   +6.92  950 |  South Fla.
 767  Caterina Piatti           =  +1.23      201  |   +1.56  354 |   -0.33 1955 |  +13.20  631 |  Virginia
 768  Tamya Smith               =  +1.23      125  |   +1.35  447 |   -0.12 1687 |  +11.48  708 |  Memphis
 769  Jamison Philip            =  +1.22       94  |   +0.08 1445 |   +1.14  443 |   +0.34 1402 |  Montana St.
 770  Khyala Ngodu              =  +1.22      164  |   -0.22 1724 |   +1.44  281 |   +6.78  957 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Chelby Jordan             =  +1.22      240  |   +1.65  314 |   -0.43 2067 |   -9.15 2043 |  Belmont
 772  Jasleen Green             =  +1.22      186  |   +1.46  400 |   -0.25 1835 |   +0.82 1371 |  Arizona
 773  Kayla Jones               =  +1.22      184  |   +0.14 1378 |   +1.08  489 |  +13.26  625 |  LMU (CA)
 774  Georgia Simonsen          =  +1.21      128  |   +0.85  726 |   +0.36 1109 |   -2.73 1617 |  Radford
 775  Jaeden Pratt              =  +1.21      158  |   +0.84  739 |   +0.37 1097 |  +17.20  486 |  Illinois St.
 776  Gina Davorija             =  +1.21      189  |   +2.70   98 |   -1.49 2838 |  +14.74  570 |  DePaul
 777  Jordan Ode                =  +1.21      223  |   +1.02  626 |   +0.19 1308 |   +7.34  925 |  Georgia Tech
 778  Kobe Johnson              =  +1.21       70  |   +0.96  658 |   +0.25 1239 |  +18.81  443 |  UTEP
 779  Ashlynn Brooke            =  +1.21      121  |   +0.22 1288 |   +0.99  550 |   +3.07 1205 |  NIU
 780  Sophie Burrows            =  +1.21      123  |   +1.38  439 |   -0.17 1738 |  +11.40  710 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Hannah Wickstrom          =  +1.20      253  |   +1.49  389 |   -0.28 1886 |   +7.44  922 |  Purdue
 782  Addison Deal              =  +1.20      226  |   +2.01  211 |   -0.81 2431 |  +12.91  643 |  Wisconsin
 783  Jaecy Eggers              =  +1.20      139  |   +1.64  316 |   -0.44 2075 |   +2.02 1260 |  Eastern Wash.
 784  Julia Dalan               =  +1.20      119  |   +0.44 1064 |   +0.76  748 |   +9.43  806 |  Portland
 785  Marya Boiko               =  +1.19       61  |   +0.40 1099 |   +0.80  711 |  +31.47  158 |  Maryland
 786  Amaya Williams            =  +1.19       82  |   +0.77  794 |   +0.43 1053 |  +25.63  260 |  Arizona St.
 787  Natalia Martinez          =  +1.19      227  |   +0.21 1297 |   +0.98  556 |   +6.39  980 |  San Diego St.
 788  Daniele Paunksnyte        =  +1.19      231  |   +0.45 1052 |   +0.74  764 |  +10.57  754 |  Boston College
 789  Gabriela Escorial Ferrero =  +1.19      100  |   +0.46 1042 |   +0.72  783 |   +9.66  797 |  Seattle U
 790  Courtenay Lee             =  +1.19       64  |   +0.39 1111 |   +0.80  702 |   -0.63 1472 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Dally Moreno              =  +1.19       79  |   +1.13  566 |   +0.06 1472 |   +8.09  876 |  Howard
 792  Emmy Ersdala              =  +1.19       68  |   +0.38 1117 |   +0.80  699 |  +12.84  648 |  UC Davis
 793  Kayla King                =  +1.18      119  |   -0.04 1546 |   +1.22  392 |  +21.10  380 |  Houston
 794  Edie Clarke               =  +1.18      173  |   -0.69 2238 |   +1.87  140 |  +18.26  467 |  Clemson
 795  Zyanna Walker             =  +1.18      182  |   +0.29 1220 |   +0.89  631 |  +10.51  759 |  Colorado
 796  Daejah Richmond           =  +1.17      178  |   +0.40 1101 |   +0.78  734 |  +11.62  699 |  Memphis
 797  Imani Lester              =  +1.17      117  |   -0.31 1806 |   +1.48  267 |  +20.80  390 |  Rutgers
 798  Rylee Little              =  +1.17      144  |   +0.87  715 |   +0.30 1182 |  +15.84  534 |  Utah
 799  Ashley Singhateh          =  +1.17      218  |   +1.36  446 |   -0.19 1765 |   +3.30 1194 |  Indiana St.
 800  Breanna Williams          =  +1.16      118  |   +1.27  483 |   -0.11 1669 |   +6.06 1005 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Tristen Taylor            =  +1.16      172  |   +0.57  940 |   +0.59  903 |  +10.06  774 |  Temple
 802  Esther Rodellar           =  +1.16      108  |   +0.41 1091 |   +0.75  754 |   +4.71 1089 |  Sam Houston
 803  Kamari Sims               =  +1.16      154  |   +0.93  682 |   +0.23 1258 |   +5.69 1029 |  George Washington
 804  Ariadna Termis            =  +1.16      199  |   +0.61  915 |   +0.55  941 |   +7.76  897 |  Georgia Tech
 805  Brooke Nichelson          =  +1.16       98  |   +0.18 1340 |   +0.98  560 |  +10.90  736 |  Eastern Ky.
 806  Ritorya Tamilo            =  +1.15      213  |   +0.49 1017 |   +0.66  837 |   -1.84 1561 |  Hawaii
 807  Dani Carnegie             =  +1.15      203  |   +0.93  680 |   +0.22 1271 |  +16.00  528 |  Iowa
 808  Cyanne Coe                =  +1.15      161  |   +0.47 1034 |   +0.68  822 |   +6.66  965 |  Fairfield
 809  Piper Engelby             =  +1.15      212  |   +0.07 1458 |   +1.08  487 |   +6.65  966 |  NJIT
 810  Taija Sta. Maria          =  +1.15      181  |   +0.09 1433 |   +1.05  506 |   +2.48 1233 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Kaleigh Thompson          =  +1.15      147  |   +1.15  551 |   +0.00 1550 |  +14.17  592 |  Louisiana Tech
 812  Gracie Grzesk             =  +1.15      120  |   +1.60  336 |   -0.46 2092 |   +1.99 1267 |  Green Bay
 813  Trinity Moore             =  +1.15      196  |   +0.28 1236 |   +0.87  644 |   +6.53  974 |  James Madison
 814  Celeste Harper            =  +1.14      128  |   +0.28 1227 |   +0.86  651 |   +5.26 1058 |  Manhattan
 815  Alexis Cortez             =  +1.14      200  |   +0.51 1001 |   +0.63  865 |   +6.20  994 |  Air Force
 816  Ariel Little              =  +1.14      144  |   -0.18 1687 |   +1.32  346 |  +11.42  709 |  Stony Brook
 817  Caitlin Kramer            =  +1.14      210  |   +0.74  814 |   +0.41 1070 |   +9.77  790 |  Colorado St.
 818  Jyah LoVett               =  +1.14      204  |   +0.48 1026 |   +0.66  841 |   +1.36 1310 |  Toledo
 819  Raevin Washington         =  +1.14      181  |   +0.28 1228 |   +0.86  652 |   +9.64  798 |  Duquesne
 820  Jenessa Cotton            =  +1.14       81  |   +0.25 1264 |   +0.88  636 |  +18.36  458 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Paige Kohler              =  +1.13      155  |   +0.02 1499 |   +1.12  464 |   +5.43 1044 |  Fairfield
 822  Chaney Spencer            =  +1.13      152  |   +0.43 1077 |   +0.71  798 |  +18.39  455 |  Texas A&M
 823  Kennedy Harris            =  +1.13      157  |   +0.78  785 |   +0.36 1113 |   +7.24  932 |  West Virginia
 824  Erica Moon                =  +1.13      234  |   +0.81  766 |   +0.33 1147 |   +7.95  884 |  Georgia Tech
 825  Lily Zeinstra             =  +1.13      240  |   +0.88  707 |   +0.25 1234 |   -0.96 1498 |  FGCU
 826  Gabby Casey               =  +1.12      171  |   +1.12  578 |   +0.01 1544 |   +0.65 1385 |  Saint Joseph's
 827  Allie Turner              =  +1.12      263  |   +0.20 1311 |   +0.92  601 |   +3.77 1156 |  Gonzaga
 828  Clare Coyle               =  +1.12      172  |   +0.88  708 |   +0.23 1255 |   +5.59 1038 |  Furman
 829  Kendall Hendrix           =  +1.12      134  |   +0.34 1164 |   +0.78  735 |   +0.84 1369 |  Loyola Chicago
 830  McKenzie Mathurin         =  +1.11      239  |   +1.58  346 |   -0.47 2109 |  +12.41  659 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Nasi Simmons              =  +1.11       99  |   -0.03 1540 |   +1.14  442 |   +2.95 1208 |  Columbia
 832  Jordana Codio             =  +1.11      176  |   +0.02 1495 |   +1.09  480 |  +15.47  546 |  Georgia
 833  S'Mya Nichols             =  +1.11      228  |   +0.96  660 |   +0.15 1361 |   +5.33 1055 |  Kansas
 834  Kaety L'Amoreaux          =  +1.11      238  |   +1.40  427 |   -0.29 1896 |   +3.89 1145 |  Fairfield
 835  Inia Jones                =  +1.11      175  |   +1.29  470 |   -0.19 1759 |   -0.49 1465 |  Bradley
 836  Ashley Redd               =  +1.10      150  |   -0.46 1969 |   +1.56  242 |   +3.47 1179 |  Binghamton
 837  Dora Toman                =  +1.10      157  |   +0.69  847 |   +0.41 1058 |  +14.36  585 |  Tulsa
 838  Evie Bruce                =  +1.10       86  |   +0.31 1194 |   +0.79  717 |  +11.96  682 |  Chattanooga
 839  Jeanine Brandsma          =  +1.10       60  |   +0.70  840 |   +0.39 1078 |   +9.33  809 |  UMBC
 840  Angela Williams           =  +1.09      135  |   +0.75  807 |   +0.35 1123 |   +8.67  841 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Layla Hays                =  +1.09       81  |   +0.18 1336 |   +0.92  608 |  +21.93  358 |  Iowa
 842  Leah Brooks               =  +1.09      117  |   -0.09 1607 |   +1.18  415 |  +25.92  251 |  Alabama
 843  Dani Ceseretti            =  +1.09      182  |   +1.82  261 |   -0.73 2358 |   +0.43 1394 |  Villanova
 844  Awa Fane                  =  +1.08       68  |   +0.75  802 |   +0.33 1141 |  +18.41  454 |  Stony Brook
 845  Kamora Pruitt             =  +1.07      131  |   +0.87  713 |   +0.20 1298 |  +15.56  543 |  NC State
 846  Kaniya Boyd               =  +1.07      184  |   +0.20 1300 |   +0.87  643 |  +15.33  549 |  Texas A&M
 847  Jadyn Atchison            =  +1.07      134  |   +1.03  615 |   +0.04 1505 |   +6.23  990 |  App State
 848  Rylee Bess                =  +1.07      175  |   -0.34 1845 |   +1.42  292 |  +10.54  755 |  High Point
 849  Summer Bostock            =  +1.07       62  |   +0.29 1214 |   +0.77  736 |  +11.31  713 |  Northeastern
 850  Taliah Lee                =  +1.07      124  |   +1.28  478 |   -0.22 1799 |   -1.31 1521 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Jazzy Gipson              =  +1.06       79  |   +1.24  495 |   -0.18 1744 |   +1.92 1270 |  Fla. Atlantic
 852  Kierra Morrow             =  +1.06      123  |   -0.18 1688 |   +1.24  381 |   +7.69  903 |  Elon
 853  Chloe Mann                =  +1.06      181  |   +0.78  784 |   +0.28 1203 |   +5.92 1016 |  Grand Canyon
 854  Regan Williams            =  +1.06      143  |   +0.68  854 |   +0.38 1094 |   +8.17  868 |  Kansas
 855  Jelena Savic              =  +1.05      125  |   +0.08 1441 |   +0.97  565 |  +14.44  581 |  Sacramento St.
 856  Olivia Klanac             =  +1.05      148  |   +2.19  172 |   -1.14 2674 |   -3.88 1699 |  Coastal Carolina
 857  Molly Lavin               =  +1.05      151  |   +1.03  622 |   +0.03 1520 |   +4.73 1085 |  Drexel
 858  Tessa Liggio              =  +1.05      212  |   +1.23  503 |   -0.18 1749 |   +6.57  970 |  Bucknell
 859  Brooke Suttle             =  +1.05      206  |   +0.83  746 |   +0.22 1276 |  +10.09  773 |  Penn
 860  Hayleigh Breland          =  +1.05      192  |   +1.34  451 |   -0.30 1905 |   +9.85  782 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Lily Carmody              =  +1.05      229  |   +0.76  799 |   +0.29 1200 |   +5.39 1048 |  Northwestern
 862  Amanda Ajobiewe           =  +1.05      173  |   +0.57  939 |   +0.47 1013 |   +8.03  881 |  Georgetown
 863  Evyn Carrier              =  +1.05      133  |   +1.29  475 |   -0.24 1831 |  +11.13  723 |  UIC
 864  Katie Vasecka             =  +1.04      195  |   +1.71  287 |   -0.67 2307 |   +4.33 1114 |  South Dakota St.
 865  Hilary Behrens            =  +1.04       74  |   +1.45  407 |   -0.40 2037 |  +10.14  771 |  South Dakota St.
 866  Aleah Snead               =  +1.04      141  |   +0.71  829 |   +0.33 1148 |   +0.77 1376 |  Saint Joseph's
 867  Tahira Muhammad           =  +1.04       69  |   +0.87  718 |   +0.17 1331 |  +13.93  600 |  Dartmouth
 868  Saniyah King              =  +1.04      158  |   -0.69 2245 |   +1.73  177 |   +6.21  991 |  Seton Hall
 869  Kyra Anderson             =  +1.04      121  |   +0.80  770 |   +0.24 1253 |  +19.90  413 |  Texas St.
 870  J'Adore Young             =  +1.03      164  |   +1.29  474 |   -0.25 1844 |   +3.08 1204 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Sara Mangan               =  +1.03      152  |   +1.02  623 |   +0.01 1538 |   +5.82 1020 |  Portland
 872  Maddy Skorupski           =  +1.03      215  |   +1.76  281 |   -0.72 2350 |   -2.78 1620 |  Green Bay
 873  Alyssa Berry              =  +1.03       86  |   +0.38 1128 |   +0.65  845 |   +5.64 1034 |  Purdue Fort Wayne
 874  Amanda Muse               =  +1.03       76  |   +0.30 1205 |   +0.73  780 |  +22.09  351 |  UCLA
 875  Maia Jones                =  +1.03      195  |   +2.36  152 |   -1.33 2776 |   +7.12  939 |  Santa Clara
 876  Ines Zounia               =  +1.03       97  |   +0.79  778 |   +0.24 1243 |  +10.23  769 |  Grand Canyon
 877  Theresa Hagans            =  +1.03      261  |   +0.14 1380 |   +0.89  629 |  +10.95  733 |  SMU
 878  Ally Hollifield           =  +1.03      127  |   +0.07 1460 |   +0.96  573 |  +10.53  758 |  Western Caro.
 879  Hadley Thul               =  +1.02      175  |   +1.49  387 |   -0.46 2100 |   +4.15 1126 |  South Dakota St.
 880  Karma Wynn                =  +1.02      100  |   +0.64  882 |   +0.38 1092 |   -0.11 1436 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Cori Allen                =  +1.02       78  |   +0.82  758 |   +0.20 1291 |   +8.11  873 |  Dayton
 882  Claire Fraser             =  +1.02      214  |   +1.03  617 |   -0.01 1567 |   +3.19 1198 |  Seattle U
 883  Kailyn Fields             =  +1.01      136  |   +1.31  463 |   -0.29 1900 |   -3.27 1651 |  Radford
 884  Cerina Rolle              =  +1.01      214  |   +1.37  443 |   -0.35 1978 |   -0.37 1450 |  FGCU
 885  Jalayah Ingram            =  +1.01      121  |   +0.82  755 |   +0.19 1307 |  +14.92  560 |  Texas Tech
 886  Kaliyah Sain              =  +1.01      181  |   +1.43  414 |   -0.43 2063 |   +0.86 1365 |  Maine
 887  Skye Owen                 =  +1.00       82  |   +0.20 1302 |   +0.80  700 |  +12.47  658 |  Florida
 888  Ella Bobe                 =  +1.00      113  |   +0.62  902 |   +0.37 1098 |   -1.75 1553 |  Southern Ind.
 889  Devin Cosgriff            =  +0.99       58  |   +0.63  895 |   +0.36 1103 |  +34.33  119 |  Michigan
 890  Shelley Duchemin          =  +0.99      166  |   -0.32 1816 |   +1.31  350 |   +2.17 1255 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Krystal Arnason           =  +0.99      155  |   +0.03 1489 |   +0.95  579 |   +3.55 1173 |  Idaho St.
 892  Evelyn McKnight           =  +0.98      125  |   +1.30  466 |   -0.32 1934 |   +5.14 1066 |  Youngstown St.
 893  Julia Corsentino          =  +0.98      118  |   +1.40  428 |   -0.41 2045 |   +1.02 1348 |  Marist
 894  Addisen Mastriano         =  +0.98       66  |   +0.65  878 |   +0.34 1134 |   +0.07 1417 |  Detroit Mercy
 895  Aspen Caldwell            =  +0.98      209  |   +0.41 1093 |   +0.58  912 |   +2.71 1220 |  Idaho St.
 896  Mauriana Hashemian-Orr    =  +0.98       76  |   +0.59  929 |   +0.39 1080 |  +13.66  611 |  UC Santa Barbara
 897  Casey Harter              =  +0.98      246  |   +1.49  383 |   -0.51 2151 |   +3.41 1184 |  Northwestern
 898  Jillian Huerter           =  +0.98      163  |   +0.84  738 |   +0.14 1379 |   +3.93 1139 |  Fairfield
 899  Tahys Da Silva            =  +0.98      195  |   -0.28 1784 |   +1.26  372 |  +11.22  719 |  Texas Tech
 900  Kaylinn Bethea            =  +0.98      103  |   +1.07  599 |   -0.09 1655 |   +2.70 1222 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Manuella Alves            =  +0.98       66  |   +0.77  787 |   +0.20 1294 |  +31.61  157 |  Illinois
 902  Ines Noguero              =  +0.98      155  |   +0.59  925 |   +0.38 1091 |   +7.33  927 |  Georgia Tech
 903  Sina Höllerl              =  +0.97      111  |   +0.70  837 |   +0.27 1220 |  +29.81  180 |  Oklahoma
 904  Bergan Kinnebrew          =  +0.96      167  |   +0.36 1145 |   +0.61  884 |   +1.24 1325 |  UNLV
 905  Jayden McBride            =  +0.96       71  |   +0.80  768 |   +0.16 1342 |  +13.52  614 |  App State
 906  Noa Morro                 =  +0.96      110  |   +0.20 1310 |   +0.76  743 |  +37.05   96 |  LSU
 907  Chinenye Odenigbo         =  +0.96      115  |   -0.12 1626 |   +1.08  490 |   +8.60  843 |  Massachusetts
 908  Destiny Thomas            =  +0.96      143  |   +0.77  792 |   +0.19 1309 |  +11.52  707 |  Memphis
 909  Alyssa Jackson            =  +0.96      108  |   +1.02  625 |   -0.06 1623 |  +10.79  742 |  San Diego St.
 910  Alexa Kinas               =  +0.95      213  |   -0.33 1827 |   +1.28  364 |  +14.13  596 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Amiya Moses               =  +0.95      147  |   +0.12 1407 |   +0.83  666 |   -1.49 1537 |  La Salle
 912  Ayse Melek Demirer        =  +0.95       66  |   -0.41 1917 |   +1.36  321 |  +28.39  208 |  Louisville
 913  Brooke Carlson            =  +0.95      112  |   +0.87  716 |   +0.08 1456 |  +21.04  382 |  Washington
 914  Sydney Bass               =  +0.95      115  |   +0.86  721 |   +0.08 1443 |   +5.86 1019 |  Loyola Maryland
 915  Brooke McLeod             =  +0.94      158  |   +0.38 1123 |   +0.56  928 |   +5.69 1028 |  Dayton
 916  Laura Williams            =  +0.94      107  |   +0.63  891 |   +0.31 1165 |  +19.76  421 |  Southern California
 917  Isi Etute                 =  +0.94      124  |   +0.94  671 |   -0.00 1556 |  +24.93  270 |  Texas
 918  Alyssa Ervin              =  +0.94      181  |   +0.95  665 |   -0.01 1568 |   +5.94 1015 |  Furman
 919  Taryn Campbell            =  +0.94      169  |   +0.75  804 |   +0.19 1312 |   -2.31 1590 |  Central Conn. St.
 920  Lainey Spear              =  +0.94      122  |   +0.70  843 |   +0.24 1251 |   +7.29  929 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Sanaa Tripp               =  +0.94       92  |   +0.54  968 |   +0.40 1077 |  +16.94  494 |  St. John's (NY)
 922  Ava Sawi                  =  +0.94      105  |   +0.28 1238 |   +0.66  839 |   +9.80  785 |  Furman
 923  Athena Tomlinson          =  +0.93      244  |   +0.69  850 |   +0.25 1236 |   +9.15  821 |  Boston College
 924  Mia Kalich                =  +0.93      120  |   +0.52  992 |   +0.41 1065 |   +5.40 1047 |  Youngstown St.
 925  Addison Carr              =  +0.93       97  |   +0.28 1230 |   +0.65  847 |  +20.56  395 |  Texas St.
 926  Jenna Lawrence            =  +0.93       74  |   +0.76  798 |   +0.17 1330 |  +22.08  352 |  Clemson
 927  Mariyah Noel              =  +0.93      109  |   -0.23 1727 |   +1.16  426 |   +3.35 1190 |  Kansas
 928  Gabby Spink               =  +0.93      128  |   -0.48 1990 |   +1.41  297 |   +5.55 1040 |  Saint Louis
 929  Angelica Velez            =  +0.92      120  |   +0.71  834 |   +0.21 1283 |  +14.33  587 |  Syracuse
 930  Kristina Ouimette         =  +0.92      150  |   +1.19  524 |   -0.27 1874 |   -2.39 1599 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Destiny Bynum-Johnson     =  +0.92      164  |   +0.51 1006 |   +0.42 1056 |   -2.86 1627 |  Howard
 932  Anne Bair                 =  +0.92      163  |   +1.22  507 |   -0.30 1908 |   +3.90 1143 |  George Washington
 933  Constanza Aravena         =  +0.91       84  |   +0.00 1514 |   +0.91  609 |   -2.12 1581 |  Valparaiso
 934  Darrionna Howard          =  +0.91       98  |   -0.07 1590 |   +0.99  554 |   -8.78 2021 |  N.C. A&T
 935  Quanirah Montague         =  +0.91      147  |   +0.56  952 |   +0.35 1116 |   +8.70  839 |  Auburn
 936  Elisha Dykstra            =  +0.90       70  |   +0.04 1483 |   +0.87  646 |   -0.20 1443 |  Lindenwood
 937  Emmah McAmis              =  +0.90      176  |   +1.47  394 |   -0.57 2206 |   +8.69  840 |  ETSU
 938  Karsen Marshall           =  +0.90      120  |   +0.10 1429 |   +0.81  690 |   +7.12  940 |  Indiana St.
 939  Jayda McNabb              =  +0.90      239  |   -0.39 1888 |   +1.29  359 |   +5.66 1032 |  Air Force
 940  Lilli Onnela              =  +0.90      149  |   +0.21 1295 |   +0.69  813 |   +2.42 1239 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jess Ross                 =  +0.90      135  |   +0.30 1212 |   +0.60  890 |   +4.59 1095 |  Massachusetts
 942  Aniyah Ruddock            =  +0.90       83  |   +0.67  864 |   +0.23 1263 |   +9.59  802 |  Arkansas St.
 943  Rose Simpson              =  +0.89      127  |   +0.70  842 |   +0.19 1306 |  +10.75  744 |  UNC Greensboro
 944  Keslyn Secrist            =  +0.89      201  |   +1.55  356 |   -0.67 2305 |   +3.39 1186 |  Murray St.
 945  Yohana Fami               =  +0.89      104  |   -0.07 1580 |   +0.95  580 |  +16.74  502 |  St. John's (NY)
 946  Ivona Djikanovic          =  +0.89      138  |   +1.12  574 |   -0.23 1815 |   +6.07 1004 |  St. Bonaventure
 947  Makena Christian          =  +0.88       79  |   +0.25 1260 |   +0.63  866 |  +21.69  365 |  Minnesota
 948  Alayna Kraus              =  +0.88      127  |   +0.39 1108 |   +0.49 1006 |   +8.84  834 |  San Diego St.
 949  Magdalena Winter          =  +0.88      166  |   -0.31 1813 |   +1.19  410 |   +9.60  801 |  UIC
 950  Joi Williams              =  +0.87      192  |   +1.19  527 |   -0.32 1932 |   +4.18 1124 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Gabbie Grooms             =  +0.87      173  |   +0.56  949 |   +0.32 1159 |   +6.26  987 |  Chattanooga
 952  Arianna Roberson          =  +0.87      101  |   +0.39 1113 |   +0.49 1002 |  +22.00  356 |  Duke
 953  Carryn Easley             =  +0.87       68  |   +0.31 1198 |   +0.56  934 |  +14.63  571 |  Fordham
 954  Lara Alonso               =  +0.87      158  |   +0.17 1346 |   +0.70  802 |   +3.61 1170 |  Oregon St.
 955  Lauryn Swann              =  +0.87      119  |   -0.13 1637 |   +0.99  548 |  +23.02  326 |  Rutgers
 956  Kate Wernli               =  +0.87      134  |   +0.96  661 |   -0.09 1657 |   +0.97 1357 |  New Mexico
 957  Ellie McDermid            =  +0.87      222  |   -0.34 1844 |   +1.21  400 |   -3.49 1665 |  Bradley
 958  Maggie Cavanaugh          =  +0.86      237  |   +0.23 1284 |   +0.64  856 |   +7.04  943 |  New Hampshire
 959  Syvannah Dawson           =  +0.86       89  |   +0.54  969 |   +0.32 1151 |  +12.01  677 |  St. John's (NY)
 960  Carmen Morales Romero     =  +0.86      109  |   +0.91  691 |   -0.05 1606 |   +8.58  844 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Kyndall Hunter            =  +0.86      236  |   +0.39 1105 |   +0.47 1020 |   +7.45  921 |  Purdue
 962  Marley Washenitz          =  +0.86      151  |   +0.75  806 |   +0.11 1411 |   +2.00 1266 |  UNLV
 963  Rebecca Osei-Owusu        =  +0.86      173  |   +1.06  606 |   -0.20 1781 |  -12.73 2243 |  FDU
 964  Aubree Hupp               =  +0.86      135  |   -0.06 1575 |   +0.92  603 |   -2.67 1612 |  Canisius
 965  Chloe Spreen              =  +0.86       89  |   +0.09 1438 |   +0.77  738 |  +15.12  557 |  Illinois St.
 966  Kendall Perry             =  +0.86      119  |   -0.10 1617 |   +0.96  574 |  +12.17  668 |  Georgetown
 967  Amiyah Reynolds           =  +0.86      116  |   +0.69  848 |   +0.17 1332 |   +0.98 1355 |  UT Arlington
 968  Hayven Smith              =  +0.85      110  |   +1.33  457 |   -0.47 2112 |   -1.82 1558 |  Western Ky.
 969  Elsa Lemmilä              =  +0.85      171  |   -0.74 2294 |   +1.59  226 |  +12.59  654 |  Ohio St.
 970  J'Niya Weaver             =  +0.85      124  |   +1.27  484 |   -0.42 2056 |   -0.01 1431 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Mya Pauldo                =  +0.85      171  |   -0.91 2449 |   +1.76  169 |  +16.95  493 |  Rutgers
 972  Blair Baugus              =  +0.85      249  |   -0.58 2125 |   +1.43  287 |   -1.63 1547 |  Middle Tenn.
 973  Jordan Barnes             =  +0.85       68  |   +0.58  933 |   +0.26 1222 |   +4.80 1080 |  Rider
 974  Dyani Ananiev             =  +0.84      126  |   +0.06 1465 |   +0.78  728 |   +4.75 1083 |  Portland
 975  Sintija Aukštikalnytė     =  +0.84      124  |   +0.81  761 |   +0.03 1514 |  +13.89  603 |  Virginia
 976  Cyriah Griffin            =  +0.84       98  |   +0.02 1493 |   +0.82  683 |  +18.27  466 |  VCU
 977  Quinn Vice                =  +0.84      150  |   +0.88  712 |   -0.04 1594 |   +0.07 1419 |  Drake
 978  Courtney Smith            =  +0.84       91  |   +0.69  851 |   +0.15 1357 |   -5.34 1797 |  Morehead St.
 979  Kameryn Dorsey            =  +0.84      169  |   +0.36 1141 |   +0.47 1015 |   +2.62 1226 |  Binghamton
 980  Amirah Anderson           =  +0.84      224  |   +1.76  280 |   -0.93 2531 |  +19.66  423 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Kira Reynolds             =  +0.83       97  |   -0.25 1746 |   +1.08  483 |  +11.64  698 |  Colorado
 982  Jailynn Brill             =  +0.83      147  |   +0.27 1246 |   +0.56  927 |   -2.93 1635 |  East Texas A&M
 983  Harissoum Coulibaly       =  +0.83      131  |   +1.16  542 |   -0.33 1948 |  +16.17  523 |  Tennessee
 984  Kyla Bryant               =  +0.83      153  |   +0.66  869 |   +0.17 1334 |   +2.27 1248 |  Ga. Southern
 985  Jazzy Wilkerson           =  +0.83      131  |   -0.38 1885 |   +1.21  397 |   +3.20 1197 |  Idaho St.
 986  Jayci Rath                =  +0.83       76  |   -0.63 2182 |   +1.45  276 |  +11.11  724 |  St. Thomas (MN)
 987  Lauryn Madsen             =  +0.83      128  |   -0.07 1584 |   +0.90  625 |   +1.16 1335 |  UC Irvine
 988  Madison Fitzgibbon        =  +0.82      194  |   +1.07  602 |   -0.25 1836 |   +1.25 1323 |  Milwaukee
 989  Saroiya Ajomale           =  +0.82      182  |   +0.87  719 |   -0.05 1604 |   +3.98 1136 |  Indiana St.
 990  Adja Kane                 =  +0.82      211  |   +1.07  596 |   -0.26 1848 |  +12.59  655 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Elisabeth Aegisdottir     =  +0.82       93  |   +0.23 1278 |   +0.59  907 |   +0.31 1406 |  Liberty
 992  Alayna Rocco              =  +0.82       89  |   +0.32 1186 |   +0.50  993 |   +9.62  799 |  Harvard
 993  Brooklyn Hall             =  +0.82      142  |   +0.76  800 |   +0.06 1478 |   +6.16  998 |  Marquette
 994  Saniya Jones              =  +0.81       63  |   +0.83  744 |   -0.02 1575 |   +4.46 1107 |  Howard
 995  Ava Zediker               =  +0.81      191  |   -0.02 1529 |   +0.83  663 |   +4.08 1130 |  Creighton
 996  Nia Scott                 =  +0.81      174  |   -0.08 1598 |   +0.89  628 |   +6.67  963 |  Bryant
 997  Adriana Robles            =  +0.81      160  |   +0.59  928 |   +0.22 1275 |   +3.22 1196 |  UTSA
 998  Allie Ziebell             =  +0.80       86  |   +0.25 1266 |   +0.56  936 |   +8.64  842 |  UConn
 999  Indiah Hutchinson         =  +0.80       81  |   +0.61  913 |   +0.20 1302 |   +1.57 1290 |  Howard
1000  Taylor Henderson          =  +0.80      226  |   +1.65  310 |   -0.85 2471 |   +6.02 1009 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Delainey Miller           =  +0.80      172  |   +0.57  943 |   +0.24 1252 |   +5.80 1022 |  Santa Clara
1002  Audrey Shindelar          =  +0.80      153  |   +0.90  701 |   -0.10 1660 |   +4.71 1088 |  South Dakota St.
1003  Emma Schoen               =  +0.80       88  |   +1.04  613 |   -0.24 1825 |  +11.29  715 |  Richmond
1004  Mekhia Chase              =  +0.80      146  |   +1.16  546 |   -0.36 1986 |   +7.66  904 |  Fresno St.
1005  Loghan Johnson            =  +0.79      115  |   +0.50 1007 |   +0.29 1193 |  +13.22  628 |  UNCW
1006  Natalie Wetzel            =  +0.79      128  |   +0.65  877 |   +0.14 1368 |  +18.63  448 |  Miami (FL)
1007  Cortney Howell            =  +0.79       87  |   +0.14 1376 |   +0.65  848 |   +4.61 1092 |  Manhattan
1008  Madison Naro              =  +0.79      148  |   +0.32 1183 |   +0.47 1022 |   +5.08 1067 |  UC Santa Barbara
1009  Ava Gugliuzza             =  +0.79      179  |   +0.39 1110 |   +0.40 1075 |   +2.14 1256 |  SIUE
1010  Grace Kingery             =  +0.79      226  |   +0.06 1462 |   +0.72  784 |   -8.58 2005 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Talayah Walker            =  +0.79      234  |   +0.85  729 |   -0.06 1622 |   +6.66  964 |  Georgia Tech
1012  Kyraha Parnell            =  +0.79      102  |   +0.62  906 |   +0.17 1333 |   +9.77  788 |  Furman
1013  Gerda Raulusaityte        =  +0.79      152  |   +0.77  788 |   +0.01 1536 |   -1.87 1564 |  Arizona
1014  Emmy Stout                =  +0.78       93  |   +0.22 1286 |   +0.56  926 |   +0.19 1413 |  Liberty
1015  Rhian Stokes              =  +0.78       92  |   +0.03 1491 |   +0.75  757 |   +1.01 1351 |  Saint Joseph's
1016  Kortney Doman             =  +0.77      149  |   -0.18 1689 |   +0.96  575 |   -1.19 1512 |  Southern Utah
1017  Jaidyn Gunter             =  +0.77      103  |   +0.08 1444 |   +0.69  814 |   +5.31 1057 |  Cincinnati
1018  Alana Rouser              =  +0.77       83  |   +0.20 1303 |   +0.57  924 |   +4.90 1077 |  Charlotte
1019  Olivia O'Meally           =  +0.77       84  |   -0.24 1734 |   +1.01  539 |   +8.90  832 |  NJIT
1020  Reagan Bender             =  +0.77       90  |   +0.09 1431 |   +0.67  829 |  +23.74  304 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Brooke Wilson             =  +0.77      156  |   -0.25 1743 |   +1.01  534 |   +4.76 1082 |  Army West Point
1022  Ashleigh Battle           =  +0.76      146  |   -0.58 2116 |   +1.34  332 |   -8.46 2003 |  Charleston So.
1023  Grace Koepke              =  +0.76      113  |   -0.18 1686 |   +0.94  589 |   -3.00 1638 |  American
1024  Lauren Jacobs             =  +0.76       95  |   +0.29 1223 |   +0.47 1019 |  +18.45  453 |  Ole Miss
1025  Liv Collins               =  +0.76       61  |   +0.71  832 |   +0.05 1487 |   +0.69 1379 |  Portland St.
1026  Emmie Streams-Stevens     =  +0.76      111  |   +0.55  954 |   +0.20 1292 |   +0.63 1386 |  Maine
1027  Adora Nwude               =  +0.76      108  |   +0.08 1451 |   +0.68  820 |  +14.45  580 |  Wake Forest
1028  Gracyn Lovette            =  +0.76      196  |   +0.26 1259 |   +0.50  992 |   -0.49 1464 |  Lehigh
1029  Kam Herring               =  +0.75       73  |   +0.45 1048 |   +0.30 1179 |  +11.14  721 |  Marquette
1030  KaMyra Barber             =  +0.75      131  |   +0.46 1044 |   +0.29 1194 |  +10.97  731 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Emilia Coleman            =  +0.75      146  |   +0.15 1368 |   +0.60  885 |   -2.33 1592 |  La Salle
1032  Meghan Schultz            =  +0.75       98  |   +0.62  899 |   +0.13 1395 |   +0.79 1373 |  Green Bay
1033  Natalie Fox               =  +0.75      138  |   -0.51 2025 |   +1.26  374 |   +1.36 1309 |  William & Mary
1034  Ella Johnson              =  +0.75       99  |   -0.56 2099 |   +1.31  351 |   -3.77 1688 |  Montana St.
1035  Lily Graves               =  +0.74       96  |   -0.07 1583 |   +0.81  687 |   -0.42 1453 |  Southern Ind.
1036  Faith Walker              =  +0.74      129  |   +1.00  643 |   -0.26 1849 |   -5.23 1787 |  Ball St.
1037  Stella Lockhart           =  +0.74      112  |   +0.51 1004 |   +0.23 1257 |   +7.58  912 |  Georgetown
1038  Sinai Douglas             =  +0.74      228  |   +1.20  520 |   -0.46 2095 |   -1.64 1548 |  FGCU
1039  Amber Bullard             =  +0.74      153  |   +0.43 1065 |   +0.30 1176 |   +1.42 1300 |  Cincinnati
1040  Caliyah DeVillasee        =  +0.74      228  |   +0.66  871 |   +0.08 1453 |   +1.17 1333 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Michelle Ugwah            =  +0.73      114  |   -0.91 2445 |   +1.64  205 |   +8.09  875 |  Eastern Ky.
1042  Aurelie Vanderstraeten    =  +0.73       82  |   -0.09 1604 |   +0.82  674 |  +13.01  638 |  Bowling Green
1043  Filippa Tilliander        =  +0.73       68  |   -0.99 2501 |   +1.72  184 |  +11.82  685 |  Oregon
1044  Dayana Mendes             =  +0.73      115  |   +1.03  616 |   -0.30 1913 |  +22.03  355 |  Miami (FL)
1045  Angelina Hodgens          =  +0.73       94  |   +0.03 1490 |   +0.70  808 |   -8.41 1998 |  Sacred Heart
1046  Alexis Eberz              =  +0.73      152  |   +1.11  581 |   -0.39 2016 |   +2.38 1243 |  Villanova
1047  Mahli Abdouch             =  +0.72      183  |   +1.03  620 |   -0.30 1916 |   +3.72 1160 |  South Dakota St.
1048  Alden Yergey              =  +0.72      111  |   +0.65  872 |   +0.07 1463 |   +9.25  813 |  UMBC
1049  Avery Sussex              =  +0.72      234  |   +0.56  950 |   +0.16 1339 |   +2.02 1261 |  UC Davis
1050  Osadebamwen Igbinedion Om =  +0.72      122  |   -0.08 1594 |   +0.80  709 |   -6.56 1879 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Anjanae Richardson        =  +0.71      177  |   +0.93  679 |   -0.22 1797 |   +9.09  825 |  Memphis
1052  Aliyah Green              =  +0.71       82  |   +0.37 1135 |   +0.34 1131 |   +1.17 1332 |  North Dakota
1053  Lucía Martínez López      =  +0.71      136  |   +0.28 1235 |   +0.43 1052 |  +12.10  672 |  Miami (OH)
1054  Morgan Trigueiro          =  +0.70       64  |   +0.54  966 |   +0.16 1347 |   +4.35 1113 |  Southern Utah
1055  Olivia Moore              =  +0.70       91  |   +0.56  946 |   +0.14 1378 |   -7.03 1911 |  Northern Ariz.
1056  Carlota Rey Martinez      =  +0.70       59  |   -0.10 1620 |   +0.80  698 |   +2.75 1217 |  Bradley
1057  Brenna Burk               =  +0.70      157  |   +0.51  998 |   +0.18 1315 |   -4.92 1772 |  Little Rock
1058  Asha Nightingale          =  +0.69      109  |   +0.51 1003 |   +0.18 1313 |   +7.97  882 |  Davidson
1059  Ericka Huggins            =  +0.69       86  |   +1.26  488 |   -0.56 2195 |   +1.40 1303 |  Northern Colo.
1060  Dania McClain             =  +0.69       59  |   +0.48 1027 |   +0.21 1289 |   +0.15 1414 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Carolina Williams         =  +0.69      180  |   +0.47 1039 |   +0.22 1269 |   +7.57  913 |  New Hampshire
1062  JaNyla Bush               =  +0.69      148  |   -0.59 2135 |   +1.28  362 |   +6.40  979 |  Missouri St.
1063  Kayla Mount               =  +0.69       69  |   +0.11 1411 |   +0.57  913 |   +9.70  795 |  Western Caro.
1064  Savanna Creal             =  +0.69      178  |   +0.56  951 |   +0.13 1390 |   +2.94 1209 |  Vermont
1065  Bella Pucci               =  +0.69      280  |   +0.13 1386 |   +0.55  940 |   -0.10 1433 |  Binghamton
1066  T'yana Todd               =  +0.68      175  |   +0.54  965 |   +0.14 1376 |   +4.37 1110 |  Grand Canyon
1067  Mary Amoateng             =  +0.68      276  |   +0.70  841 |   -0.02 1580 |   +3.49 1178 |  George Mason
1068  Mimi Thiero               =  +0.67       63  |   +0.12 1401 |   +0.55  939 |  +22.58  338 |  Maryland
1069  Mia Mancini               =  +0.67      198  |   +0.14 1373 |   +0.53  961 |   +5.88 1017 |  Bryant
1070  Nila Giraud               =  +0.67       72  |   -0.32 1817 |   +0.99  552 |   +3.68 1162 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Juliana Rodger            =  +0.67       64  |   +1.28  480 |   -0.61 2245 |   +1.24 1324 |  Morehead St.
1072  Dionna Gray               =  +0.67       91  |   -0.53 2049 |   +1.20  403 |   +2.21 1253 |  Arizona
1073  Layla Davis               =  +0.67       66  |   +0.27 1240 |   +0.39 1081 |   -7.63 1951 |  Northern Ariz.
1074  Crislyn Rose              =  +0.67      235  |   +0.79  773 |   -0.13 1691 |   +1.66 1284 |  Arkansas St.
1075  Peyton White              =  +0.67       80  |   -0.03 1536 |   +0.70  809 |   +1.24 1327 |  Towson
1076  Isla Juffermans           =  +0.66      135  |   +0.48 1029 |   +0.18 1318 |   -2.34 1594 |  Col. of Charleston
1077  Jordan Wood               =  +0.66       61  |   +0.65  875 |   +0.01 1539 |  +23.63  307 |  Duke
1078  Summer Yancy              =  +0.66      212  |   -0.01 1520 |   +0.66  836 |   +3.36 1189 |  George Mason
1079  Jada Gay                  =  +0.66      111  |   +0.05 1474 |   +0.60  891 |   +9.67  796 |  Southern Miss.
1080  Caitlyn Kramer            =  +0.65      181  |   +0.63  894 |   +0.02 1526 |   +2.84 1214 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Laura Silva               =  +0.65      140  |   -0.61 2158 |   +1.27  370 |   -3.75 1685 |  Winthrop
1082  Laine McGurk              =  +0.65      189  |   +0.05 1477 |   +0.61  883 |   +2.05 1258 |  Drexel
1083  Lamiracle Lebon           =  +0.65       98  |   -0.13 1636 |   +0.78  731 |   -6.40 1866 |  Pacific
1084  Jeriyah Baines            =  +0.65       83  |   +0.73  819 |   -0.08 1639 |   -3.86 1697 |  East Texas A&M
1085  Hila Karsh                =  +0.65       98  |   +0.54  971 |   +0.11 1410 |   +5.63 1036 |  Xavier
1086  Naya Ojukwu               =  +0.65       91  |   +0.53  979 |   +0.12 1399 |  +16.21  522 |  California
1087  Bailey Barnhard           =  +0.65      197  |   +0.75  811 |   -0.09 1659 |   +5.17 1064 |  San Diego St.
1088  Reganne Reardon           =  +0.65      144  |   +0.46 1045 |   +0.19 1305 |   +3.87 1147 |  Army West Point
1089  Nadia Moore               =  +0.65      219  |   +0.69  846 |   -0.05 1605 |   +6.56  972 |  Duquesne
1090  Tina Njike                =  +0.64      176  |   +0.30 1206 |   +0.34 1127 |   +8.43  850 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Alexia Bujold             =  +0.64      210  |   -0.28 1775 |   +0.92  607 |   +0.54 1389 |  UAlbany
1092  Olivia Ostoni             =  +0.64      122  |   +0.44 1060 |   +0.20 1293 |   -0.68 1479 |  La Salle
1093  Sara Schmerbach           =  +0.64       94  |   +0.60  922 |   +0.05 1488 |   +3.78 1155 |  Santa Clara
1094  Stella Sakalas            =  +0.64       78  |   +0.86  723 |   -0.22 1795 |  +20.05  408 |  BYU
1095  Zaniyah Williams          =  +0.64       72  |   -0.08 1599 |   +0.72  786 |   +7.87  889 |  Auburn
1096  Hillary Dawson            =  +0.64      104  |   +0.60  920 |   +0.04 1496 |  +13.67  609 |  Louisiana Tech
1097  Nicole Steiner            =  +0.64       98  |   +0.55  959 |   +0.09 1434 |   +7.15  936 |  UC Santa Barbara
1098  Tiara Bellamy             =  +0.64      144  |   +0.26 1257 |   +0.38 1093 |  +10.37  764 |  UMBC
1099  Jada Williams             =  +0.64       65  |   +0.70  844 |   -0.06 1616 |   +1.19 1331 |  Milwaukee
1100  Kynnedi Davis             =  +0.64      163  |   +0.23 1279 |   +0.41 1067 |   +2.34 1244 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Tessa Towers              =  +0.64      159  |   +0.41 1089 |   +0.22 1267 |   -7.20 1921 |  Ball St.
1102  Macey Fegan               =  +0.64      230  |   +0.48 1032 |   +0.16 1346 |   -6.63 1884 |  Akron
1103  Morgan Maldonado          =  +0.64      146  |   +0.31 1202 |   +0.33 1146 |   +9.12  822 |  Boise St.
1104  Savannah White            =  +0.63      180  |   +0.34 1166 |   +0.29 1186 |   -6.46 1872 |  Penn St.
1105  Sienna Dauer              =  +0.63      127  |   -0.15 1647 |   +0.78  730 |  +10.88  737 |  UNCW
1106  Khloe Ford                =  +0.63      195  |   +0.90  698 |   -0.27 1876 |   +9.86  780 |  Missouri
1107  Anna Foley                =  +0.63       85  |   +0.51 1002 |   +0.12 1406 |   +1.92 1271 |  Villanova
1108  Shadasia Brackens         =  +0.63      181  |   +0.54  963 |   +0.08 1441 |   -0.55 1466 |  Old Dominion
1109  Miriley Simon             =  +0.63      141  |   +0.75  809 |   -0.12 1684 |   -2.32 1591 |  North Dakota St.
1110  Camryn Runner             =  +0.62      212  |   +0.70  838 |   -0.08 1641 |   +7.88  887 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Ada Toribio               =  +0.62      187  |   +0.31 1200 |   +0.31 1164 |  +12.00  679 |  VCU
1112  Yakiya Milton             =  +0.62       70  |   +0.03 1492 |   +0.59  898 |  +17.54  480 |  Clemson
1113  Viki Matulevicius         =  +0.62      100  |   +0.14 1377 |   +0.48 1009 |   +1.16 1336 |  Towson
1114  Isabella Casey            =  +0.62      185  |   +1.50  379 |   -0.88 2490 |   +5.19 1061 |  Bucknell
1115  Alexis Hess               =  +0.61       76  |   -0.00 1516 |   +0.61  878 |  +13.41  617 |  Sacramento St.
1116  Carletta Bennett          =  +0.61      200  |   +0.16 1363 |   +0.46 1028 |   +0.88 1364 |  Binghamton
1117  Kamie Ellis               =  +0.61       92  |   +0.94  675 |   -0.33 1947 |   +5.58 1039 |  Ohio
1118  Salma Khedr               =  +0.61      202  |   -0.46 1963 |   +1.07  498 |   +7.89  885 |  UIC
1119  Shakara McCline           =  +0.61      113  |   +0.01 1504 |   +0.60  896 |   +4.58 1096 |  Southern Ill.
1120  Winner Bartholomew        =  +0.61      128  |   +0.53  983 |   +0.08 1444 |   +7.16  935 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Fanta Kone                =  +0.61      147  |   -0.28 1780 |   +0.89  633 |   -1.05 1503 |  Sam Houston
1122  Haeli Tart                =  +0.60       59  |   +0.30 1213 |   +0.31 1169 |   +4.90 1078 |  Southern Ill.
1123  Madison Ruff              =  +0.60      124  |   -0.44 1945 |   +1.04  513 |   -2.72 1616 |  Winthrop
1124  Haven Joseph              =  +0.60       88  |   -0.55 2088 |   +1.16  427 |   -9.89 2095 |  Oral Roberts
1125  London Caldwell           =  +0.60      100  |   +0.96  656 |   -0.36 1989 |   -2.41 1600 |  Delaware
1126  Sydney Huber              =  +0.60      168  |   +2.00  214 |   -1.39 2803 |   +3.44 1183 |  Murray St.
1127  Deniya Prawl              =  +0.60      101  |   -0.38 1884 |   +0.98  558 |  +22.51  340 |  Louisville
1128  Lydia Ledford             =  +0.59      160  |   -1.33 2735 |   +1.92  126 |   +5.66 1031 |  Chattanooga
1129  Sharnecce Currie-Jelks    =  +0.59      213  |   +1.19  525 |   -0.60 2235 |   +2.47 1236 |  Murray St.
1130  Audrey Annee              =  +0.59       77  |   -0.17 1674 |   +0.76  742 |   +7.88  886 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Heather Baymon            =  +0.59      150  |   +0.86  724 |   -0.26 1861 |   -1.65 1549 |  Northern Colo.
1132  Jasmine Davis             =  +0.59      153  |   -0.08 1596 |   +0.67  833 |   -7.19 1919 |  Ark.-Pine Bluff
1133  Kierra Merchant           =  +0.59      130  |   +0.56  947 |   +0.03 1513 |   +2.39 1242 |  UTSA
1134  Opal Bird                 =  +0.59      170  |   -0.23 1729 |   +0.82  679 |  +12.63  653 |  Wake Forest
1135  Anja Djukic               =  +0.59      135  |   +0.30 1207 |   +0.29 1197 |   -4.71 1754 |  Coastal Carolina
1136  Tyonna Bailey             =  +0.59      237  |   +0.44 1058 |   +0.15 1365 |   +3.01 1206 |  Saint Louis
1137  Molly O'Riordan           =  +0.58      163  |   +0.08 1447 |   +0.51  982 |   +4.19 1123 |  Dayton
1138  Kiera Pemberton           =  +0.58      195  |   +0.79  776 |   -0.21 1786 |   +6.74  960 |  San Diego
1139  Kylie Buckley             =  +0.58       88  |   +0.60  917 |   -0.02 1576 |   +6.75  958 |  St. Bonaventure
1140  Lilah Moore               =  +0.58       69  |   +0.20 1308 |   +0.38 1090 |   +1.25 1322 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Giselle Grant             =  +0.58      120  |   -0.57 2111 |   +1.16  430 |   +0.33 1403 |  Iona
1142  Jada Kendrick             =  +0.58      141  |   -0.59 2131 |   +1.17  420 |   +1.90 1272 |  Howard
1143  CJ Wilson                 =  +0.57      209  |   +0.85  732 |   -0.27 1877 |   -4.77 1760 |  South Alabama
1144  Samara Morrow             =  +0.57      125  |   +1.54  363 |   -0.96 2556 |  +12.47  657 |  Abilene Christian
1145  Inieye Oruh               =  +0.57       92  |   -0.16 1655 |   +0.72  787 |   +4.47 1106 |  Seton Hall
1146  Camryn Collins            =  +0.56      169  |   +0.21 1296 |   +0.36 1115 |   +1.45 1297 |  Northeastern
1147  Mia Nicastro              =  +0.56      167  |   +0.19 1314 |   +0.37 1100 |   +1.58 1289 |  Western Ill.
1148  Katie Donovan             =  +0.56      212  |   +0.57  938 |   -0.01 1564 |   +0.85 1368 |  Davidson
1149  Toni Smith                =  +0.56       61  |   +0.62  908 |   -0.06 1615 |   +1.90 1273 |  American
1150  Ayala Oren                =  +0.56      227  |   +0.64  886 |   -0.08 1637 |   +6.16  997 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Chloe Oliver              =  +0.56      207  |   +0.52  990 |   +0.04 1507 |   +0.47 1392 |  Cleveland St.
1152  Doyinsola Modesayor Lijir =  +0.56      153  |   +1.28  479 |   -0.72 2349 |  +10.71  747 |  DePaul
1153  Reese Zemitis             =  +0.56      234  |   +0.75  803 |   -0.20 1771 |   +4.15 1127 |  Bucknell
1154  Harmonie Ware             =  +0.55      110  |   +0.21 1299 |   +0.35 1119 |  +15.17  555 |  Georgia
1155  Kya Smith                 =  +0.55      183  |   +0.19 1319 |   +0.36 1104 |   +3.59 1171 |  Army West Point
1156  Elizabeth Abiara          =  +0.55      110  |   +0.60  916 |   -0.05 1613 |  +11.75  689 |  Sacramento St.
1157  Prasayus Notoa            =  +0.55      156  |   +0.87  714 |   -0.33 1943 |  +18.21  468 |  BYU
1158  E'Marriha Johnson         =  +0.54       93  |   +0.96  657 |   -0.42 2053 |  +10.74  745 |  Louisiana Tech
1159  Diann Jackson             =  +0.54      110  |   +0.42 1081 |   +0.12 1405 |   -2.67 1613 |  Buffalo
1160  Heidur Karlsdottir        =  +0.54      117  |   +0.77  790 |   -0.23 1812 |   +9.22  817 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jordyn DeVaughn           =  +0.54      242  |   +0.01 1505 |   +0.53  959 |   +4.56 1101 |  Air Force
1162  Anastasija Veljovic       =  +0.53      156  |   -0.62 2175 |   +1.15  435 |   -1.50 1538 |  Fordham
1163  Maeva GAUFFRENET          =  +0.53       82  |   +0.58  935 |   -0.04 1599 |   +0.00 1428 |  Idaho St.
1164  Hayden Hearst             =  +0.53       71  |   +0.55  957 |   -0.02 1574 |  +19.09  435 |  Texas St.
1165  Simone Pelish             =  +0.53      101  |   +0.94  673 |   -0.41 2040 |   +2.39 1241 |  Villanova
1166  Lorena Awou               =  +0.53       76  |   +0.43 1069 |   +0.10 1429 |  +28.57  206 |  Baylor
1167  Paulina Hernandez         =  +0.53      102  |   +0.42 1085 |   +0.12 1408 |   +1.56 1291 |  Youngstown St.
1168  Mikayla Werner            =  +0.53      103  |   -0.25 1745 |   +0.78  729 |   +7.60  909 |  St. Thomas (MN)
1169  Khia Miller               =  +0.53      216  |   +0.40 1102 |   +0.13 1387 |   +6.54  973 |  Georgetown
1170  Hanna Medina Kajevic      =  +0.53       93  |   -1.11 2593 |   +1.64  208 |   +6.51  975 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jorey Buwalda             =  +0.53      110  |   +0.11 1414 |   +0.42 1057 |   -4.31 1729 |  Green Bay
1172  Kirstine Munk             =  +0.53      136  |   +0.45 1049 |   +0.08 1457 |   -6.42 1869 |  Portland St.
1173  Julia Coleman             =  +0.53      228  |   +1.29  472 |   -0.77 2382 |   +8.17  867 |  UIC
1174  Alyssa Koerkenmeier       =  +0.53      197  |   -0.15 1653 |   +0.68  819 |   +3.24 1195 |  Saint Louis
1175  Kiara Croskey             =  +0.52       96  |   -0.31 1814 |   +0.84  661 |   +4.49 1104 |  Austin Peay
1176  Jaleesa Molina            =  +0.52      139  |   -0.45 1953 |   +0.97  567 |  +10.58  752 |  Syracuse
1177  Feryal Defne Atli         =  +0.52      138  |   +0.81  762 |   -0.29 1897 |   +3.80 1153 |  App State
1178  Monajah Ford              =  +0.52      161  |   -0.73 2289 |   +1.25  376 |   -1.49 1536 |  South Carolina St.
1179  A'Maya Holton             =  +0.52      166  |   -0.03 1534 |   +0.54  949 |   -7.86 1965 |  UIW
1180  Maggie Warpus             =  +0.52      120  |   -0.39 1890 |   +0.90  620 |   +3.35 1191 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Abby Tuttle               =  +0.51      185  |   +0.78  779 |   -0.27 1867 |   -8.88 2027 |  UNI
1182  Nylah Wilson              =  +0.51      108  |   +0.26 1255 |   +0.25 1231 |   +5.52 1042 |  West Virginia
1183  Destinee Hooks            =  +0.51      226  |   -0.58 2121 |   +1.09  479 |   +9.04  827 |  Texas Tech
1184  Grace Nelson              =  +0.51      109  |   -0.06 1574 |   +0.57  917 |  +14.15  593 |  Illinois St.
1185  Nuria Mucongo             =  +0.51       61  |   +0.18 1330 |   +0.33 1149 |   -2.91 1634 |  ULM
1186  Sara Caetano              =  +0.51      137  |   +1.13  562 |   -0.63 2265 |   +8.72  837 |  Bowling Green
1187  SaBreya Monsanto          =  +0.51      105  |   -0.83 2379 |   +1.34  333 |   +8.46  846 |  ETSU
1188  Greta Ramon               =  +0.51       76  |   -0.03 1542 |   +0.54  953 |   -9.62 2073 |  North Ala.
1189  Maya Chocano              =  +0.50       94  |   -0.51 2020 |   +1.01  536 |   +3.75 1158 |  Arkansas St.
1190  Ava Andrews               =  +0.50      168  |   +1.01  634 |   -0.50 2145 |   -4.53 1745 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Gabby Robinson            =  +0.50       69  |   +0.04 1480 |   +0.46 1027 |   -3.69 1678 |  Cal Poly
1192  De'Naya Rippey            =  +0.50      137  |   +0.79  774 |   -0.29 1899 |   +7.87  890 |  Duquesne
1193  Alannah Nerocker          =  +0.50      117  |   -1.26 2691 |   +1.75  171 |   -5.42 1802 |  Bethune-Cookman
1194  Taylee Chirrick           =  +0.50      136  |   -0.68 2236 |   +1.18  416 |   -4.82 1763 |  Montana St.
1195  Keonni Lewis              =  +0.49       63  |   +0.28 1237 |   +0.22 1279 |   +3.79 1154 |  UNLV
1196  Vanessa Sepulveda         =  +0.49      118  |   +0.16 1356 |   +0.33 1138 |   -1.01 1502 |  Old Dominion
1197  Zuri Ransom               =  +0.49      153  |   -0.87 2407 |   +1.36  312 |   +4.38 1109 |  Western Mich.
1198  Kayla Cooper              =  +0.49      218  |   +0.33 1171 |   +0.16 1350 |   +2.26 1250 |  Southern Ill.
1199  Erica King                =  +0.49      114  |   +0.25 1261 |   +0.24 1248 |   +2.54 1228 |  Youngstown St.
1200  Eva Hamlil                =  +0.49      135  |   +0.37 1138 |   +0.13 1396 |   +5.81 1021 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Maya Anderson             =  +0.49       75  |   -0.51 2028 |   +1.00  546 |  +16.82  499 |  Ole Miss
1202  Abigail Casper            =  +0.49      126  |   +0.26 1252 |   +0.23 1265 |   -1.91 1566 |  Holy Cross
1203  Hilary Fuller             =  +0.49       91  |   -0.20 1701 |   +0.69  816 |  +11.91  683 |  Oregon
1204  Florence Dallow           =  +0.49      109  |   -0.06 1569 |   +0.54  947 |   +6.34  984 |  Portland
1205  Summah Hanson             =  +0.48       96  |   -0.04 1550 |   +0.52  967 |   +2.27 1249 |  UC Irvine
1206  Denza Allen               =  +0.48      120  |   -0.11 1623 |   +0.59  905 |   -5.85 1836 |  Valparaiso
1207  Emani Bennett             =  +0.48      236  |   +0.97  653 |   -0.50 2131 |   -5.06 1783 |  Kansas City
1208  Chelsea Bishop            =  +0.48      121  |   +0.73  818 |   -0.26 1852 |   +1.21 1330 |  UT Arlington
1209  Angelina Pelayo           =  +0.47      108  |   -0.10 1618 |   +0.57  916 |   -4.73 1756 |  Wofford
1210  Gift Ezekiel              =  +0.46       85  |   -0.23 1731 |   +0.69  810 |  +17.65  477 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Candace Kpetikou          =  +0.46      199  |   +0.53  982 |   -0.07 1630 |   +8.15  872 |  UCF
1212  Emma Haan                 =  +0.46      247  |   +1.44  411 |   -0.98 2566 |   +1.45 1298 |  Vermont
1213  Elyn Bowers               =  +0.46      140  |   +0.77  791 |   -0.32 1930 |   -0.58 1470 |  Eastern Wash.
1214  Reagan Wilson             =  +0.46      112  |   +0.02 1498 |   +0.44 1040 |   +0.79 1374 |  Toledo
1215  Amani Jenkins             =  +0.45       58  |   +0.14 1379 |   +0.32 1160 |  +23.30  320 |  Virginia Tech
1216  Yirsy Quéliz              =  +0.45      180  |   -0.58 2115 |   +1.03  520 |   +0.78 1375 |  Northeastern
1217  Pien Steenbergen          =  +0.45      105  |   -0.18 1680 |   +0.63  867 |  +13.02  637 |  Texas A&M
1218  Alyse Aby                 =  +0.45       98  |   +0.67  866 |   -0.21 1793 |   -0.01 1430 |  Eastern Wash.
1219  Julia Karpell             =  +0.45       66  |   +0.33 1176 |   +0.12 1398 |   -0.34 1449 |  Rider
1220  Luna Ueda                 =  +0.45      211  |   +0.06 1468 |   +0.39 1084 |   +6.08 1003 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Tierney Kelsey            =  +0.45      154  |   +0.52  993 |   -0.08 1634 |   +9.35  808 |  Memphis
1222  Angeliki Ziaka            =  +0.44      212  |   -0.15 1654 |   +0.60  895 |   +1.30 1317 |  UC Davis
1223  Madison Roman             =  +0.44      205  |   +0.01 1509 |   +0.44 1042 |   -0.45 1459 |  UAlbany
1224  Marta Moscarella          =  +0.44       98  |   +0.15 1371 |   +0.30 1185 |   +7.13  938 |  Xavier
1225  McKenna Murphy            =  +0.44      207  |   +1.14  558 |   -0.70 2329 |   +6.97  949 |  Colorado St.
1226  Cora Horvath              =  +0.44      160  |   +0.64  885 |   -0.20 1775 |   -4.48 1741 |  East Texas A&M
1227  Lia Anderson              =  +0.44      116  |   -0.12 1628 |   +0.56  937 |   +1.77 1277 |  Ga. Southern
1228  Kimmie Hicks              =  +0.44       94  |   +0.54  974 |   -0.10 1664 |  +12.00  680 |  UNCW
1229  Jasmynne Gibson           =  +0.43      179  |   +0.70  839 |   -0.27 1863 |   +8.07  877 |  UCF
1230  Lana McCarthy             =  +0.43      111  |   -0.08 1602 |   +0.51  974 |   +3.67 1163 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Ally Timm                 =  +0.43      229  |   +1.47  396 |   -1.04 2602 |  +10.80  740 |  DePaul
1232  Autumn McCall             =  +0.43       66  |   +0.23 1281 |   +0.20 1296 |   +9.11  823 |  St. Thomas (MN)
1233  Tyana Walker              =  +0.43      169  |   -0.39 1897 |   +0.82  678 |   +5.00 1073 |  Elon
1234  Erin Sellers              =  +0.42      108  |   +0.33 1175 |   +0.10 1431 |   +0.45 1393 |  Seattle U
1235  Brooklynn Renn            =  +0.42      153  |   +0.88  711 |   -0.46 2093 |   +3.92 1140 |  Kansas
1236  Sanai Tyler               =  +0.42       60  |   +0.29 1226 |   +0.14 1383 |   +9.33  810 |  Monmouth
1237  Mia James                 =  +0.42      144  |   +0.55  958 |   -0.13 1692 |   -4.24 1724 |  Col. of Charleston
1238  Jordin Richardson         =  +0.42       92  |   -0.51 2019 |   +0.92  605 |   -6.98 1907 |  Radford
1239  Caroline Lyles            =  +0.41      150  |   -0.26 1758 |   +0.68  824 |   -8.65 2010 |  Tarleton St.
1240  Eanae Dagons              =  +0.41      123  |   -0.26 1753 |   +0.67  830 |   +4.04 1133 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Aubrie Kierscht           =  +0.41       94  |   -0.83 2374 |   +1.24  384 |   +0.96 1359 |  USC Upstate
1242  Jasmyn Lott               =  +0.41      227  |   +0.40 1095 |   +0.00 1548 |   -0.96 1497 |  UNLV
1243  Bailey Flavell            =  +0.40      253  |   +0.15 1366 |   +0.25 1230 |   -3.80 1692 |  Hawaii
1244  Dymonique Maxie           =  +0.40       81  |   -0.07 1587 |   +0.47 1016 |   -3.39 1659 |  UC San Diego
1245  Stephie Salumu            =  +0.40      149  |   -0.49 1995 |   +0.89  634 |   -9.45 2060 |  Northwestern St.
1246  Soma Okolo                =  +0.40       64  |   +0.56  945 |   -0.17 1731 |  +23.60  310 |  Miami (FL)
1247  Tali Fa'i                 =  +0.40       91  |   +0.10 1428 |   +0.30 1178 |  +10.43  762 |  Sacramento St.
1248  Grace Booth               =  +0.40      180  |   +0.02 1494 |   +0.38 1095 |   -3.05 1642 |  USC Upstate
1249  Izela Arenas              =  +0.39       73  |   -0.33 1833 |   +0.73  778 |  +16.07  526 |  SMU
1250  Melicia Nelson            =  +0.39       69  |   +0.33 1178 |   +0.07 1461 |   -0.68 1478 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Stacy Chovino             =  +0.39      188  |   -0.39 1892 |   +0.78  725 |   +4.58 1098 |  New Mexico St.
1252  Miyah Brown               =  +0.39      230  |   +0.53  975 |   -0.15 1709 |   +7.61  908 |  UIC
1253  Olivia McGhee             =  +0.39       98  |   -0.66 2216 |   +1.05  507 |  +13.52  613 |  Virginia
1254  Kimora Jenkins            =  +0.39       93  |   +0.65  876 |   -0.26 1859 |   -0.65 1474 |  Mercer
1255  Laylah Reese              =  +0.38      121  |   +0.11 1416 |   +0.27 1206 |   -2.02 1576 |  Central Ark.
1256  Kendall Carruthers        =  +0.38      170  |   -0.55 2072 |   +0.93  594 |   -1.48 1534 |  Toledo
1257  Aurora Almón              =  +0.38       95  |   -0.35 1857 |   +0.73  773 |   +9.91  778 |  Florida
1258  Jania Akins               =  +0.38       60  |   -0.41 1913 |   +0.78  724 |   -5.12 1786 |  Canisius
1259  Brianna Byars             =  +0.38      253  |   +1.02  628 |   -0.64 2279 |   +3.46 1181 |  Georgetown
1260  Avery Wagner              =  +0.38      164  |   +0.19 1317 |   +0.19 1310 |   -0.91 1494 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Kaitlyn Duhon             =  +0.38      191  |   +0.51  999 |   -0.14 1700 |   +6.21  992 |  Auburn
1262  Milana Nenadic            =  +0.37       88  |   +0.71  833 |   -0.33 1956 |   +0.96 1358 |  Seattle U
1263  Makiah Asidanya           =  +0.37       82  |   -0.46 1971 |   +0.83  665 |   +1.63 1286 |  UC Irvine
1264  AISSATOU.KEITA            =  +0.37       61  |   -0.24 1740 |   +0.61  877 |   +7.85  892 |  New Mexico St.
1265  Veronaye Charlton         =  +0.37       81  |   +0.06 1472 |   +0.31 1163 |   +3.51 1176 |  Austin Peay
1266  Sophia Mindermann         =  +0.37      151  |   -0.32 1822 |   +0.69  812 |   -8.68 2014 |  Pacific
1267  Raiane Dos Santos         =  +0.37      106  |   +0.21 1292 |   +0.16 1354 |   +5.65 1033 |  Stony Brook
1268  Yana Karamfilova          =  +0.37      118  |   +0.01 1510 |   +0.36 1107 |   -7.72 1956 |  Pacific
1269  Olivia Olson              =  +0.37      179  |   +0.23 1277 |   +0.13 1385 |   -1.26 1515 |  Marshall
1270  Kayleigh Heckel           =  +0.36       84  |   -0.37 1870 |   +0.73  776 |   +2.51 1231 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Angela Carroll            =  +0.36      123  |   +0.34 1167 |   +0.02 1525 |   +2.01 1264 |  Arkansas St.
1272  Nevaeh Caffey             =  +0.36      259  |   +1.12  573 |   -0.76 2380 |   +9.31  811 |  Missouri
1273  Aimee Michel              =  +0.35      220  |   -0.08 1601 |   +0.44 1041 |   +4.14 1128 |  New Mexico St.
1274  Maddy Potts               =  +0.35       77  |   -0.55 2089 |   +0.90  623 |   -3.33 1656 |  Saint Joseph's
1275  Mackenzie Wright-Rawls    =  +0.35      156  |   -0.68 2235 |   +1.03  521 |   +6.11 1000 |  NJIT
1276  Amit Arieli               =  +0.35      122  |   +0.93  684 |   -0.58 2217 |   -4.55 1748 |  Campbell
1277  Maria Burliga             =  +0.34      152  |   -0.66 2210 |   +1.01  541 |   +8.28  862 |  San Francisco
1278  Caitlin Staley            =  +0.34      103  |   +0.96  663 |   -0.61 2250 |  +25.76  257 |  Alabama
1279  Taliyah Parker            =  +0.34       89  |   -0.40 1911 |   +0.75  762 |   +6.44  977 |  Florida
1280  Johlana Tatum             =  +0.34      101  |   -0.17 1675 |   +0.51  975 |   -4.44 1738 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Rory Conboy               =  +0.34       72  |   -0.17 1668 |   +0.51  979 |   +1.12 1341 |  SIUE
1282  Julia Leach               =  +0.34      148  |   -1.07 2567 |   +1.40  298 |   +3.41 1185 |  Air Force
1283  Tamia Watkins             =  +0.34      163  |   +0.53  984 |   -0.19 1761 |   +3.46 1180 |  Elon
1284  Adrianna Gonzalez         =  +0.33      213  |   +0.87  720 |   -0.53 2169 |   -0.93 1495 |  Iona
1285  Elisa Mevius              =  +0.33      200  |   +0.46 1041 |   -0.13 1693 |   -5.01 1779 |  Green Bay
1286  Haven Ford                =  +0.33      215  |   +1.58  349 |   -1.25 2739 |   +1.30 1318 |  Murray St.
1287  Stephanie Okechukwu       =  +0.33      136  |   -0.74 2293 |   +1.07  494 |  +11.27  716 |  Texas Tech
1288  MG Talle                  =  +0.33      146  |   -0.34 1846 |   +0.67  827 |   +4.29 1116 |  Dayton
1289  Luisa Vydrova             =  +0.33      130  |   -0.51 2032 |   +0.84  659 |   +4.22 1118 |  Yale
1290  Hannah Kohn               =  +0.32      233  |   +0.38 1118 |   -0.06 1618 |   +4.28 1117 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Addie Biel                =  +0.32       92  |   +0.80  771 |   -0.47 2113 |   +6.04 1008 |  App State
1292  JaKayla Thompson          =  +0.32       83  |   -0.46 1965 |   +0.78  733 |   -3.18 1647 |  Liberty
1293  Lexi Blue                 =  +0.32      215  |   +0.91  692 |   -0.59 2226 |   +2.98 1207 |  Northwestern
1294  Ari Woodard               =  +0.32      162  |   +1.30  468 |   -0.98 2565 |   +3.11 1202 |  Seton Hall
1295  Amiyah Buchanan           =  +0.32      118  |   +0.97  654 |   -0.65 2288 |   -4.73 1757 |  Southern Ind.
1296  Nyla McFadden             =  +0.32      189  |   +0.27 1249 |   +0.05 1483 |   +7.30  928 |  UCF
1297  Joanie Quinn              =  +0.32      180  |   +0.50 1012 |   -0.18 1750 |   -5.08 1785 |  La Salle
1298  Maeve McErlane            =  +0.32       62  |   +0.43 1075 |   -0.11 1679 |  +10.53  756 |  Colorado
1299  Grace O'Sullivan          =  +0.31      208  |   +1.21  514 |   -0.90 2504 |   +3.45 1182 |  Princeton
1300  Xiao Zhang                =  +0.31       98  |   +0.40 1104 |   -0.08 1645 |  +16.47  509 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Desrae Kyles              =  +0.31       86  |   -0.14 1642 |   +0.46 1030 |  +10.34  765 |  Ole Miss
1302  Johanna Flores            =  +0.31      151  |   +0.43 1076 |   -0.12 1682 |   -4.07 1715 |  Iona
1303  Amelia Pfeiffer           =  +0.31       72  |   +0.24 1274 |   +0.08 1458 |   +0.65 1384 |  Tennessee Tech
1304  Peyton Bradley            =  +0.31      100  |   -0.13 1638 |   +0.44 1039 |   -2.65 1610 |  UAB
1305  Jayla McClinton           =  +0.31       86  |   +0.58  932 |   -0.28 1878 |   -0.40 1451 |  SIUE
1306  Drew Jordon               =  +0.31      106  |   -0.77 2321 |   +1.07  491 |   -2.38 1597 |  New Mexico
1307  Cate MacDonald            =  +0.31      113  |   +0.23 1283 |   +0.08 1451 |   +5.00 1074 |  Dartmouth
1308  Chloe Vasquez             =  +0.31      224  |   +0.17 1345 |   +0.14 1380 |   -2.26 1587 |  Iona
1309  Avery Mier                =  +0.30       77  |   -0.44 1950 |   +0.75  761 |   -2.41 1601 |  Central Ark.
1310  Erin Condron              =  +0.30      110  |   -0.34 1838 |   +0.64  855 |   -8.77 2019 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Jayla Constant            =  +0.30      208  |   +0.29 1222 |   +0.01 1535 |   -1.97 1569 |  UNLV
1312  Justice Tramble           =  +0.30      138  |   +0.59  930 |   -0.29 1891 |   +1.08 1345 |  Northeastern
1313  Jocelyne Grier            =  +0.30      245  |   +0.24 1272 |   +0.06 1468 |   +7.76  896 |  Boston College
1314  Marisa Chapman            =  +0.30      137  |   -0.36 1865 |   +0.66  838 |   +3.63 1167 |  Yale
1315  Jocelyn Schiller          =  +0.30      181  |   +0.20 1305 |   +0.10 1432 |   -4.40 1734 |  North Dakota St.
1316  Karis Thomas              =  +0.30      145  |   +0.29 1215 |   +0.00 1546 |   -1.58 1545 |  Purdue Fort Wayne
1317  Jade Jones                =  +0.29      188  |   -0.51 2027 |   +0.80  696 |   +1.12 1340 |  Cincinnati
1318  Abbey Vallance            =  +0.29       70  |   -1.07 2564 |   +1.36  319 |   +6.18  996 |  St. Thomas (MN)
1319  Makayla Johnson           =  +0.29      233  |   -1.04 2548 |   +1.34  337 |   +2.01 1262 |  George Mason
1320  Nevaeh Lucious            =  +0.29      135  |   -0.51 2026 |   +0.80  703 |   +5.01 1072 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  NYA.ROBERTSON             =  +0.29       68  |   +0.13 1387 |   +0.16 1348 |  +13.66  610 |  Tennessee
1322  Belle Ratliff             =  +0.29      130  |   -0.33 1830 |   +0.62  871 |   -1.82 1559 |  North Florida
1323  Sophie Sene               =  +0.29       91  |   -0.41 1920 |   +0.70  801 |   +7.53  914 |  Colorado St.
1324  Caylee Simpson            =  +0.29      115  |   -0.55 2087 |   +0.84  658 |  -11.88 2209 |  Alabama St.
1325  Jada Hunter               =  +0.29      120  |   -0.90 2440 |   +1.19  409 |   +3.66 1164 |  Fresno St.
1326  Mackenzie Shivers         =  +0.29       82  |   +0.08 1453 |   +0.21 1288 |   +7.03  946 |  Oregon St.
1327  Madison Austin            =  +0.28       86  |   +0.51 1000 |   -0.23 1807 |  +12.11  671 |  Illinois St.
1328  Asani Ceaser              =  +0.28      102  |   +0.13 1384 |   +0.15 1360 |   +4.80 1081 |  Harvard
1329  Isabel Joao               =  +0.28      203  |   -0.38 1882 |   +0.66  834 |   +8.18  866 |  UTEP
1330  Ni'Kiah Chesterfield      =  +0.28      119  |   +0.68  857 |   -0.40 2028 |   +2.03 1259 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Kobi Barnes               =  +0.28      121  |   +1.21  518 |   -0.93 2529 |   +1.65 1285 |  West Ga.
1332  McKayla Hosley            =  +0.28      100  |   +0.53  981 |   -0.25 1842 |   -3.51 1667 |  Longwood
1333  Emma Zuniga               =  +0.28      160  |   +1.12  572 |   -0.84 2462 |   -6.53 1876 |  Portland St.
1334  Millie Pearson            =  +0.28       77  |   +0.61  910 |   -0.34 1958 |  -11.43 2182 |  Morehead St.
1335  Claudia Clement Marsan    =  +0.28       61  |   +0.23 1280 |   +0.05 1485 |   +0.05 1421 |  Marist
1336  Alli Zajac                =  +0.28       76  |   +0.82  753 |   -0.54 2185 |  -15.33 2394 |  Eastern Mich.
1337  Jessica Petrie            =  +0.28      116  |   +0.14 1372 |   +0.13 1388 |  +12.87  646 |  Indiana
1338  Kaemyn Bekemeier          =  +0.27      224  |   -0.49 2004 |   +0.77  739 |   +5.37 1050 |  Missouri St.
1339  Aicha Bah                 =  +0.27      125  |   +0.08 1446 |   +0.19 1304 |   -4.74 1758 |  Washington St.
1340  Sydney Mobley             =  +0.27       97  |   +0.32 1187 |   -0.05 1601 |  +16.81  500 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Janie Bachmann            =  +0.27      192  |   -0.61 2167 |   +0.88  637 |   -4.64 1751 |  Holy Cross
1342  Anna Kunzwiler            =  +0.27      150  |   -0.07 1588 |   +0.34 1132 |   +5.26 1060 |  Bucknell
1343  Sierra Carson             =  +0.26      108  |   -0.83 2375 |   +1.10  478 |   +4.59 1094 |  Dartmouth
1344  Keira Hudson              =  +0.26      139  |   -0.68 2231 |   +0.94  588 |   -2.85 1626 |  USC Upstate
1345  Peyton Hoblock            =  +0.26       73  |   -0.05 1558 |   +0.31 1171 |   +6.09 1002 |  Dartmouth
1346  Alexis Leyva              =  +0.26      200  |   +0.22 1289 |   +0.04 1497 |   -5.57 1814 |  Wichita St.
1347  Key Roseby                =  +0.26      242  |   +0.51 1005 |   -0.25 1840 |   +6.81  954 |  UCF
1348  TeSani Green              =  +0.26       60  |   +0.54  961 |   -0.29 1894 |  -10.07 2114 |  Lamar University
1349  Mackenzie Pettinelli      =  +0.25      114  |   +0.52  995 |   -0.27 1871 |   +4.66 1090 |  St. Bonaventure
1350  Izzy McPherson            =  +0.25      222  |   -0.26 1762 |   +0.51  977 |   +3.71 1161 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Ally Pape                 =  +0.25      107  |   -0.24 1738 |   +0.49  997 |   -2.82 1623 |  Cornell
1352  Cha Gardner               =  +0.25       73  |   -0.22 1719 |   +0.47 1021 |   -7.24 1925 |  SFA
1353  Erica Carr                =  +0.24      136  |   -0.05 1556 |   +0.29 1190 |  -10.08 2115 |  Northwestern St.
1354  Jelena Bulajic            =  +0.24      238  |   +0.71  830 |   -0.47 2110 |   +5.36 1052 |  Purdue
1355  Jestiny Dixon             =  +0.24       98  |   -0.47 1978 |   +0.70  800 |  -20.45 2647 |  Southern U.
1356  Ava Persichetti           =  +0.24      239  |   +1.19  526 |   -0.96 2550 |   +6.35  982 |  Richmond
1357  ZaRihanna Rudolph         =  +0.23      131  |   +1.03  619 |   -0.80 2412 |   -3.06 1643 |  Jacksonville
1358  Katie Reed                =  +0.23      113  |   +0.13 1391 |   +0.10 1426 |   +4.72 1086 |  Murray St.
1359  Jocelyn Tate              =  +0.23       91  |   -0.26 1754 |   +0.49 1003 |  -20.13 2631 |  Southern U.
1360  Cate Carlson              =  +0.23      134  |   +0.43 1078 |   -0.20 1777 |   -7.34 1932 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Payton Dulin              =  +0.22      118  |   +0.11 1409 |   +0.11 1416 |   -2.88 1629 |  Quinnipiac
1362  Maxine Sutisna            =  +0.22       76  |   +1.04  610 |   -0.82 2437 |   -2.15 1584 |  Cal St. Fullerton
1363  Saniya Jackson            =  +0.22      153  |   +1.14  553 |   -0.92 2523 |  -13.70 2300 |  Troy
1364  Maliyah Meeks             =  +0.22       98  |   -0.36 1861 |   +0.58  910 |   -9.29 2047 |  Troy
1365  Helena Keane              =  +0.22       93  |   +0.17 1342 |   +0.05 1491 |   +3.88 1146 |  Yale
1366  Kyndal Graham             =  +0.22      100  |   -0.32 1824 |   +0.54  946 |   +9.23  816 |  North Texas
1367  Olivia Medford            =  +0.22      149  |   -0.35 1856 |   +0.57  918 |   -8.45 2002 |  Tarleton St.
1368  Madison Howard            =  +0.22      119  |   +0.05 1475 |   +0.17 1335 |   +8.74  835 |  Syracuse
1369  Ashley Garner             =  +0.22      109  |   -0.69 2240 |   +0.90  619 |   -3.13 1646 |  UAB
1370  Daisia Mitchell           =  +0.22      174  |   -0.75 2311 |   +0.97  566 |   +2.78 1215 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Caia Rose                 =  +0.22      139  |   -0.05 1562 |   +0.27 1218 |  +11.80  687 |  Wisconsin
1372  MADDIE.LEACH              =  +0.22      118  |   -0.27 1771 |   +0.49 1001 |   +7.09  941 |  James Madison
1373  Kaiya Rain Tucker         =  +0.22      234  |   -0.01 1524 |   +0.23 1260 |   -0.19 1442 |  Siena
1374  Ja'naya Meyers            =  +0.21      110  |   +0.13 1388 |   +0.08 1445 |  -18.45 2565 |  Morgan St.
1375  Paula Lopez               =  +0.21      205  |   -0.07 1579 |   +0.27 1208 |   -3.79 1691 |  Detroit Mercy
1376  Lizzie Holder             =  +0.21      115  |   +0.01 1508 |   +0.20 1299 |   -5.82 1835 |  Navy
1377  Marisa Frost              =  +0.21      187  |   +1.12  569 |   -0.92 2521 |   -5.27 1789 |  North Dakota St.
1378  Francie Morris            =  +0.20      150  |   -0.60 2146 |   +0.81  691 |  -12.44 2230 |  Samford
1379  Hannah Coons              =  +0.20      102  |   +1.50  377 |   -1.30 2759 |  -10.62 2140 |  Oral Roberts
1380  Dorja Zaja                =  +0.20       74  |   -0.12 1630 |   +0.32 1158 |  +10.66  751 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Reagan Hurst              =  +0.19       96  |   +0.56  948 |   -0.36 1991 |   +4.71 1087 |  Massachusetts
1382  Ava Raymond               =  +0.19      155  |   +0.31 1201 |   -0.12 1681 |   +1.28 1320 |  UT Arlington
1383  Madison Lepley            =  +0.19      105  |   -0.25 1748 |   +0.44 1035 |   -3.22 1648 |  Purdue Fort Wayne
1384  Oshauna Holland           =  +0.19      148  |   +1.18  534 |   -0.99 2572 |  +11.82  686 |  Wake Forest
1385  Kennedy Lee               =  +0.19      118  |   -0.45 1955 |   +0.64  857 |   +5.18 1062 |  San Diego St.
1386  AVERY.HURST               =  +0.19      170  |   +0.71  826 |   -0.53 2165 |   -9.40 2056 |  Kansas City
1387  Aminata Sowe              =  +0.19      205  |   -0.09 1606 |   +0.27 1209 |   -0.11 1434 |  Louisiana
1388  Jadeah Marshall           =  +0.18       90  |   -0.25 1741 |   +0.43 1047 |   -0.30 1447 |  Buffalo
1389  Mya Wardle                =  +0.18      237  |   -0.74 2302 |   +0.93  595 |   -5.56 1813 |  Bradley
1390  Peris Smith               =  +0.18      101  |   -0.28 1781 |   +0.46 1023 |   -5.76 1831 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Madisyn Jordan            =  +0.18       60  |   -0.53 2051 |   +0.72  791 |  +13.33  622 |  Wake Forest
1392  Karolina Padilla          =  +0.18       78  |   -0.41 1916 |   +0.59  902 |  -15.13 2380 |  Denver
1393  Sienna Papanastasiou-Thom =  +0.18      212  |   +1.27  482 |   -1.09 2641 |   +1.12 1338 |  Vermont
1394  Keandra Koorits           =  +0.18      113  |   +0.46 1046 |   -0.28 1880 |   -0.79 1487 |  Pepperdine
1395  Madeline Leach            =  +0.18       66  |   -0.54 2071 |   +0.72  785 |   +1.69 1283 |  James Madison
1396  Laniah Davis              =  +0.18       95  |   -0.26 1750 |   +0.44 1043 |   -2.29 1588 |  NIU
1397  Keiara Curtis             =  +0.18      100  |   +0.31 1191 |   -0.14 1702 |   -2.45 1602 |  New Mexico
1398  Zoe Stewart               =  +0.17      262  |   +0.43 1066 |   -0.26 1856 |   -1.92 1567 |  Howard
1399  Blayke Brackens           =  +0.17       96  |   -0.23 1732 |   +0.41 1066 |   -6.06 1852 |  East Texas A&M
1400  Macayla Askew             =  +0.17       64  |   +0.89  702 |   -0.72 2344 |   +2.50 1232 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Sophie Hawkinson          =  +0.17      161  |   +0.49 1016 |   -0.32 1938 |   -5.43 1803 |  North Dakota St.
1402  Maggie Taylor             =  +0.17       67  |   +0.19 1322 |   -0.02 1572 |   -5.31 1794 |  Drake
1403  Believe Tshibangu         =  +0.17      117  |   +0.33 1174 |   -0.16 1724 |  -11.55 2187 |  Eastern Mich.
1404  Jasmine Timmerson         =  +0.17      104  |   -0.46 1974 |   +0.63  864 |   +6.02 1010 |  Davidson
1405  Aniya Palmer              =  +0.17       95  |   -0.89 2429 |   +1.06  505 |   -5.02 1781 |  Alabama A&M
1406  Mary Copple               =  +0.17       72  |   -0.78 2331 |   +0.95  582 |   -5.37 1800 |  Canisius
1407  Payton Rechlicz           =  +0.17      224  |   +0.13 1392 |   +0.04 1503 |   -1.63 1546 |  Milwaukee
1408  Dany Diaz                 =  +0.16      104  |   -0.47 1983 |   +0.63  860 |   -0.60 1471 |  Siena
1409  Kiyoko Proctor            =  +0.16      183  |   +0.09 1437 |   +0.08 1454 |   -0.42 1454 |  SIUE
1410  Hope Counts               =  +0.16      125  |   +0.05 1476 |   +0.11 1413 |   -7.04 1912 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jazmyne Jackson           =  +0.16      183  |   +0.62  905 |   -0.46 2098 |   -1.25 1514 |  Louisiana
1412  Izzy Adams                =  +0.16      164  |   -0.18 1682 |   +0.33 1136 |   +4.61 1093 |  Bryant
1413  NaTallia Urlacher         =  +0.16      145  |   -0.80 2350 |   +0.95  578 |   -5.43 1804 |  Saint Mary's (CA)
1414  Madison Carlton           =  +0.15      110  |   +0.35 1149 |   -0.20 1776 |  +16.41  513 |  Houston
1415  Nia Coleman               =  +0.15      178  |   +0.76  796 |   -0.61 2249 |   -7.44 1942 |  West Florida
1416  Danae Powell              =  +0.15      162  |   -1.27 2702 |   +1.42  290 |   +8.97  829 |  LMU (CA)
1417  Ella Wickstrom            =  +0.15      127  |   +0.48 1030 |   -0.33 1951 |   -1.94 1568 |  Buffalo
1418  Takeira Ramey             =  +0.15       82  |   +0.04 1481 |   +0.10 1425 |   -1.75 1552 |  Loyola Maryland
1419  Mearah Whitehead          =  +0.15      215  |   +0.59  927 |   -0.44 2083 |   -8.98 2031 |  Wofford
1420  Ana Pinheiro              =  +0.15      115  |   +0.48 1025 |   -0.34 1966 |   +0.66 1383 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Julia Wilson              =  +0.14       85  |   +0.74  813 |   -0.59 2232 |   +3.75 1157 |  Gonzaga
1422  Ava Uhrich                =  +0.14      145  |   +0.24 1269 |   -0.11 1668 |   -3.58 1669 |  Southern Utah
1423  Brooke Walker             =  +0.14       75  |   -0.15 1650 |   +0.29 1196 |   +8.38  854 |  Colorado
1424  Jorynn Ross               =  +0.14       93  |   +0.14 1381 |   -0.00 1553 |  +15.98  529 |  Houston
1425  Maya Linton               =  +0.13       78  |   +0.37 1133 |   -0.24 1827 |   +2.00 1265 |  UTSA
1426  Giana Hoddinott           =  +0.13      151  |   -0.50 2010 |   +0.63  863 |   -1.23 1513 |  Rider
1427  Trynce Taylor             =  +0.13      136  |   -0.89 2431 |   +1.03  526 |   +5.40 1046 |  James Madison
1428  Molly Mescall             =  +0.13       93  |   -0.74 2292 |   +0.86  647 |   -4.83 1764 |  Canisius
1429  Breauna Ware              =  +0.13      160  |   -0.84 2384 |   +0.96  570 |  +11.25  718 |  Wake Forest
1430  Savannah Stricker         =  +0.12      111  |   -0.01 1518 |   +0.13 1392 |   -1.86 1563 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Mackenzie Chatfield       =  +0.12      223  |   +0.81  759 |   -0.69 2323 |   -5.74 1830 |  Washington St.
1432  Grace Foster              =  +0.12      133  |   +0.16 1362 |   -0.03 1590 |   +8.16  869 |  Boise St.
1433  Anaya Karriem             =  +0.12      110  |   -0.51 2030 |   +0.63  862 |  -11.92 2211 |  N.C. A&T
1434  Carol Silva               =  +0.12      161  |   -0.14 1639 |   +0.26 1228 |   +7.64  906 |  Bowling Green
1435  Talasia Thomas            =  +0.12      128  |   +0.49 1020 |   -0.37 1997 |   -6.02 1849 |  Kansas City
1436  Zoli Khalil               =  +0.12      159  |   -0.34 1839 |   +0.46 1029 |   -4.54 1747 |  Towson
1437  Camila De Pool            =  +0.12       60  |   -0.64 2191 |   +0.76  750 |   -3.63 1672 |  Col. of Charleston
1438  Sydney-James Desroches    =  +0.11      148  |   -0.69 2243 |   +0.80  695 |   +6.81  955 |  ETSU
1439  Eleecia Carter            =  +0.11       90  |   +0.19 1318 |   -0.08 1636 |   -2.75 1618 |  UAB
1440  Ruke Ogbevire             =  +0.11       64  |   +0.37 1134 |   -0.26 1854 |   -1.35 1524 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Shirel Nahum              =  +0.11      114  |   +0.85  725 |   -0.74 2366 |   -1.30 1519 |  UC Irvine
1442  Yaiza Paredes Diaz        =  +0.11       92  |   +0.49 1014 |   -0.38 2015 |   +4.32 1115 |  Southern Ill.
1443  Anna Wypych               =  +0.11       70  |   -0.52 2036 |   +0.63  868 |  +18.85  441 |  Michigan St.
1444  E'Zaria Adams             =  +0.11      116  |   +0.37 1139 |   -0.26 1853 |   -1.67 1550 |  IU Indy
1445  Alice Veilleux            =  +0.10      203  |   +0.94  672 |   -0.84 2457 |   -6.31 1864 |  Bradley
1446  Abby Jegede               =  +0.10      121  |   -0.71 2270 |   +0.82  682 |   -2.88 1628 |  Col. of Charleston
1447  Zeryhia Aokuso            =  +0.10      170  |   +0.19 1323 |   -0.08 1651 |   +2.32 1246 |  Gonzaga
1448  Alex Couch                =  +0.10       60  |   +0.28 1239 |   -0.17 1742 |   -1.84 1562 |  Drake
1449  Laia Crespin Pastor       =  +0.10      135  |   +0.06 1469 |   +0.04 1504 |   +9.90  779 |  VCU
1450  Caitlin Frost             =  +0.10      125  |   -0.21 1711 |   +0.31 1167 |   +6.18  995 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Aaliyah Blanchard         =  +0.10      196  |   -0.75 2307 |   +0.85  657 |   -4.46 1739 |  Middle Tenn.
1452  Cherie Spencer            =  +0.10      159  |   +0.11 1417 |   -0.01 1566 |   +8.31  857 |  North Texas
1453  Jessica Ajayi             =  +0.10      134  |   +0.48 1023 |   -0.39 2018 |   +8.04  880 |  San Diego
1454  Valerie Norwood           =  +0.09       88  |   -0.25 1742 |   +0.34 1129 |   -2.82 1625 |  New Mexico
1455  Jaeda Murphy              =  +0.09      186  |   +0.12 1400 |   -0.03 1584 |   -1.31 1520 |  Milwaukee
1456  Sarah Deng                =  +0.09      144  |   -0.80 2353 |   +0.89  632 |   +7.53  915 |  LMU (CA)
1457  Mady Cartwright           =  +0.09      171  |   -0.40 1910 |   +0.49  999 |  +11.57  702 |  Tulsa
1458  Makenzie Luehring         =  +0.08      163  |   +0.89  703 |   -0.81 2423 |   -9.82 2090 |  Oakland
1459  Natalie Ramsey            =  +0.08       59  |   -0.40 1908 |   +0.48 1008 |   +4.97 1075 |  South Dakota
1460  Shanaii Gamble            =  +0.08      117  |   -0.56 2101 |   +0.64  854 |  -10.91 2159 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Dakota Nap                =  +0.08       85  |   -0.06 1572 |   +0.14 1374 |   +3.80 1152 |  Weber St.
1462  Jayla Williams            =  +0.08       79  |   -0.99 2505 |   +1.07  493 |   +1.45 1296 |  Creighton
1463  Sarah Miller              =  +0.08       99  |   -0.43 1932 |   +0.50  984 |   -0.46 1462 |  UC Irvine
1464  Jordan Thomas             =  +0.08       95  |   +0.54  970 |   -0.46 2096 |  +14.87  563 |  Georgia
1465  Ashleigh Connor           =  +0.08      192  |   +0.10 1423 |   -0.02 1578 |  +15.54  544 |  Iowa St.
1466  Tessa Grady               =  +0.08      143  |   +1.23  499 |   -1.15 2686 |   -8.15 1986 |  Coastal Carolina
1467  Lauren Johnson            =  +0.08      111  |   -0.43 1937 |   +0.51  978 |   -5.34 1798 |  Utah Valley
1468  Denver Carlton            =  +0.08      113  |   -0.07 1591 |   +0.15 1363 |   -1.30 1518 |  William & Mary
1469  Kenleigh Woods            =  +0.08      208  |   -0.85 2397 |   +0.93  596 |   +4.57 1099 |  Eastern Ky.
1470  Marta Forsline            =  +0.07      195  |   +0.41 1088 |   -0.34 1970 |   +0.40 1399 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Clara Koulibaly           =  +0.07       92  |   +0.71  835 |   -0.64 2275 |   -5.63 1819 |  Wichita St.
1472  Bella Hasan               =  +0.07       62  |   +0.24 1268 |   -0.18 1746 |   -5.63 1818 |  Southern Utah
1473  Shay Shippen              =  +0.07       85  |   +0.60  918 |   -0.54 2173 |  -12.27 2222 |  Montana
1474  Xamiya Walton             =  +0.06       95  |   +0.11 1410 |   -0.05 1603 |   +2.21 1251 |  Northwestern
1475  JoJo Nworie               =  +0.06      136  |   -0.22 1721 |   +0.29 1201 |  -11.63 2192 |  Pacific
1476  Gabby White               =  +0.06      133  |   +0.49 1015 |   -0.43 2064 |   +7.13  937 |  North Carolina
1477  Rayne Wright              =  +0.06      131  |   +1.55  357 |   -1.50 2841 |   +4.17 1125 |  Richmond
1478  Alyvia McCorkle           =  +0.05      123  |   +0.08 1440 |   -0.03 1588 |  +16.25  521 |  Houston
1479  Sa'Mahn Johnson           =  +0.05      140  |   +0.91  694 |   -0.86 2477 |   -3.76 1686 |  NIU
1480  Rylie Hite                =  +0.05       91  |   +0.67  863 |   -0.62 2257 |   -6.18 1858 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Jordyn Dyer               =  +0.05      159  |   -0.49 1998 |   +0.54  951 |   -9.07 2037 |  Pacific
1482  Jasmine Mckay             =  +0.05      125  |   -0.71 2268 |   +0.76  745 |  -13.03 2257 |  New Haven
1483  Sophi Hutchison           =  +0.05       78  |   -0.99 2504 |   +1.04  516 |   -3.10 1644 |  La Salle
1484  D'Myjah Bolds             =  +0.05      214  |   +0.60  921 |   -0.55 2190 |   +1.71 1279 |  Saint Louis
1485  Karrington Asp            =  +0.04      176  |   +0.13 1394 |   -0.08 1642 |   -5.85 1837 |  North Dakota St.
1486  Sam Wills                 =  +0.04       95  |   +0.18 1329 |   -0.14 1703 |   +0.98 1356 |  Harvard
1487  Whitney Stafford          =  +0.04      151  |   +0.02 1496 |   +0.02 1523 |   -5.31 1793 |  Kent St.
1488  Alena Fusetti             =  +0.04      143  |   -0.07 1581 |   +0.11 1417 |   -5.44 1805 |  Mercyhurst
1489  Ashlyn Rean               =  +0.04      122  |   +0.12 1396 |   -0.08 1647 |   +4.58 1097 |  Fresno St.
1490  Melissa Odom              =  +0.04       64  |   +0.53  986 |   -0.49 2124 |  +15.62  539 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Anna Shreeve              =  +0.04       91  |   -0.71 2269 |   +0.75  755 |   -2.89 1631 |  Utah Valley
1492  Madyson Elliott           =  +0.03       66  |   +0.06 1463 |   -0.03 1585 |   -4.27 1725 |  Kennesaw St.
1493  Macie Taylor              =  +0.03      214  |   +0.41 1094 |   -0.37 2000 |   -1.48 1533 |  Cleveland St.
1494  Milagros Morell           =  +0.03      127  |   +0.41 1090 |   -0.38 2009 |   -8.23 1992 |  Oakland
1495  Amber Scalia              =  +0.03      164  |   -0.56 2093 |   +0.59  908 |   +9.08  826 |  Miami (OH)
1496  Zamyra Goode              =  +0.03       60  |   +0.55  955 |   -0.52 2163 |   -6.01 1848 |  North Ala.
1497  Chauncey Andersen         =  +0.03      108  |   -0.24 1739 |   +0.27 1212 |   +3.75 1159 |  UC Santa Barbara
1498  Jing Xuan Zheng           =  +0.03      183  |   -0.52 2037 |   +0.55  945 |   -4.93 1773 |  Tennessee St.
1499  Maria Mejia               =  +0.03       66  |   +0.28 1231 |   -0.26 1850 |  -10.37 2130 |  UC Riverside
1500  Grace Minihane            =  +0.02       70  |   +0.16 1354 |   -0.14 1704 |   -6.71 1892 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aubrey Hishaw             =  +0.02      151  |   +0.18 1335 |   -0.16 1721 |  -11.69 2199 |  Oral Roberts
1502  Makayla Carter            =  +0.02       61  |   -0.01 1517 |   +0.02 1522 |  +16.87  497 |  Tulane
1503  Sania Richardson          =  +0.02      207  |   -0.89 2432 |   +0.91  613 |   +5.60 1037 |  Auburn
1504  Seleh Harmon              =  +0.02      154  |   +0.47 1040 |   -0.45 2089 |   -0.71 1483 |  Pepperdine
1505  Alanna Tatum              =  +0.02       84  |   -0.70 2254 |   +0.71  793 |   +4.00 1135 |  ETSU
1506  Silvia Gonzalez           =  +0.01      157  |   +0.43 1074 |   -0.42 2057 |   -0.11 1437 |  Cleveland St.
1507  Holly Ensoll              =  +0.01       60  |   -0.73 2279 |   +0.74  768 |   +0.67 1382 |  UC Davis
1508  Kendal Brueggen           =  +0.01      127  |   +0.15 1370 |   -0.14 1699 |   +3.34 1192 |  Missouri St.
1509  Norah Gessert             =  +0.01      113  |   -0.18 1685 |   +0.19 1311 |   +1.56 1292 |  Creighton
1510  Jasmine Jordan            =  +0.01       58  |   +0.42 1079 |   -0.42 2054 |   -0.71 1482 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Megan Hollingsworth       =  +0.00      176  |   -0.29 1795 |   +0.30 1177 |   +6.25  988 |  Boston College
1512  Kyra Bruyndoncx           =  +0.00      183  |   +0.42 1087 |   -0.41 2048 |   +0.08 1416 |  Davidson
1513  Jala Wilson               =  -0.00      130  |   -0.65 2196 |   +0.65  850 |   +0.05 1422 |  Mercer
1514  Noa Lopez Tallon          =  -0.00      139  |   +0.39 1115 |   -0.39 2017 |   -4.56 1750 |  UAlbany
1515  Anna Gooden               =  -0.00      160  |   +0.30 1210 |   -0.30 1910 |   +3.81 1150 |  Kansas
1516  Terrayah McCoy            =  -0.01      146  |   +1.22  505 |   -1.22 2728 |   -7.93 1971 |  East Texas A&M
1517  Emma Pique                =  -0.01       61  |   -0.62 2176 |   +0.62  876 |  +11.75  690 |  Texas St.
1518  Sydney White              =  -0.01      133  |   -0.13 1635 |   +0.12 1402 |   +1.79 1276 |  Weber St.
1519  Bolanle Yussuf            =  -0.01       99  |   -0.30 1798 |   +0.29 1195 |  +14.96  559 |  BYU
1520  Jacklynn Hosier           =  -0.01      232  |   +1.51  373 |   -1.52 2849 |   +0.85 1367 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Liz Freihofer             =  -0.01      240  |   -0.77 2324 |   +0.76  747 |   +4.48 1105 |  Eastern Ky.
1522  Camryn O'Neil             =  -0.01      126  |   -0.17 1676 |   +0.16 1345 |  -12.30 2226 |  Jackson St.
1523  Maiesha Washington        =  -0.01      159  |   -0.54 2063 |   +0.53  962 |   +3.31 1193 |  Missouri St.
1524  Taliah Cornish            =  -0.01       64  |   -0.19 1694 |   +0.18 1320 |   +1.17 1334 |  Charlotte
1525  Kodee Williams-Sefo       =  -0.02      120  |   -0.41 1921 |   +0.40 1076 |   +2.67 1224 |  Xavier
1526  Mahogany Chandler-Roberts =  -0.02      308  |   +0.78  782 |   -0.80 2411 |   +5.06 1070 |  UCF
1527  Micah O'Dell              =  -0.02      196  |   -1.09 2576 |   +1.07  496 |   -1.14 1508 |  Mercer
1528  Gia Vukona                =  -0.02       73  |   -0.51 2023 |   +0.49 1000 |   -4.42 1737 |  Idaho St.
1529  Skyler Walker             =  -0.02       96  |   -0.94 2477 |   +0.93  599 |  -11.33 2178 |  Stonehill
1530  Maayan Cohen              =  -0.02      113  |   -0.35 1852 |   +0.33 1142 |   -2.88 1630 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Elizaveta Filchagina      =  -0.02       77  |   +0.94  674 |   -0.96 2553 |   -5.67 1821 |  Washington St.
1532  LaReesha Cawthorn         =  -0.02      131  |   +0.32 1188 |   -0.34 1964 |  -10.14 2120 |  Tennessee Tech
1533  Xai Whitfield             =  -0.02      148  |   -0.84 2386 |   +0.82  677 |   -6.55 1878 |  Middle Tenn.
1534  Ava Markowski             =  -0.02      100  |   -0.34 1843 |   +0.32 1155 |   -3.79 1690 |  Omaha
1535  Elli Guiney               =  -0.02      205  |   -0.83 2372 |   +0.80  693 |   -1.40 1529 |  Pepperdine
1536  Malaya Jones              =  -0.03      238  |   -0.82 2371 |   +0.80  708 |   -0.70 1481 |  Louisiana
1537  Olivia Owens              =  -0.03      115  |   +0.20 1307 |   -0.23 1816 |   +4.19 1122 |  San Diego
1538  Mia Bergstrom             =  -0.03      216  |   +0.24 1275 |   -0.27 1869 |   +1.43 1299 |  Saint Louis
1539  Rieyan DeSouze            =  -0.03      106  |   -0.37 1869 |   +0.33 1137 |  +14.13  595 |  Texas A&M
1540  Leyocha Marigney          =  -0.03       83  |   -0.73 2286 |   +0.70  807 |   -6.85 1901 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Hailee Swain              =  -0.04      286  |   +0.19 1312 |   -0.23 1809 |   -5.45 1806 |  Stanford
1542  Rita Nazario              =  -0.04       82  |   +0.47 1038 |   -0.50 2144 |   -6.35 1865 |  CSUN
1543  Joy Madison-Key           =  -0.04      158  |   -0.48 1992 |   +0.45 1034 |   +8.27  863 |  Louisiana Tech
1544  Sofia Munoz               =  -0.04       89  |   +1.01  635 |   -1.04 2601 |   +9.83  783 |  Georgia Tech
1545  Tabi Clark                =  -0.04       77  |   -1.23 2681 |   +1.19  407 |   -3.28 1652 |  Utah Valley
1546  Evelyn Martyn             =  -0.04       67  |   +0.61  914 |   -0.65 2285 |   -4.21 1722 |  Pepperdine
1547  Keiara Gregory            =  -0.04      102  |   -1.12 2605 |   +1.08  485 |   -1.74 1551 |  Bethune-Cookman
1548  Skylie Barker             =  -0.04       82  |   +0.78  780 |   -0.82 2438 |   -3.45 1660 |  Idaho St.
1549  Eleonora Villa            =  -0.04      234  |   -0.44 1948 |   +0.40 1074 |   -6.75 1897 |  Washington St.
1550  Destini Craig             =  -0.04      171  |   +1.06  605 |   -1.10 2651 |   +0.02 1426 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Emma Blair                =  -0.04      117  |   -0.27 1765 |   +0.22 1270 |   -3.99 1708 |  USC Upstate
1552  Tyler Edwards             =  -0.05      122  |   +0.24 1271 |   -0.29 1892 |   +0.00 1429 |  Loyola Maryland
1553  Diamond Watters           =  -0.05      107  |   +0.11 1408 |   -0.16 1725 |   -4.17 1719 |  Towson
1554  Sophia Askew-Goncalves    =  -0.05       81  |   -0.29 1794 |   +0.25 1235 |  -11.35 2179 |  Grambling
1555  Marta Fernandez           =  -0.05      131  |   +0.16 1351 |   -0.21 1794 |   -2.97 1636 |  Cincinnati
1556  Beautiful Waheed          =  -0.05      130  |   -0.66 2214 |   +0.61  879 |  +10.41  763 |  Arkansas
1557  Amina Traore              =  -0.05      159  |   +0.42 1080 |   -0.48 2116 |   +2.30 1247 |  Marquette
1558  Madison Davis             =  -0.06      151  |   -0.16 1662 |   +0.11 1423 |   +0.74 1377 |  Western Ill.
1559  Amy Jakpa                 =  -0.06       68  |   -0.85 2392 |   +0.79  713 |   +3.51 1175 |  UNC Greensboro
1560  Promise Njoku             =  -0.06       83  |   -1.12 2603 |   +1.06  499 |   +4.36 1112 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Carla Viegas              =  -0.06      228  |   +0.22 1285 |   -0.28 1887 |   +2.74 1219 |  Duquesne
1562  Lilyana Fontcha           =  -0.06      117  |   -0.45 1954 |   +0.39 1085 |   +1.56 1293 |  New Mexico St.
1563  Kamille Brown             =  -0.06      112  |   +0.35 1154 |   -0.41 2039 |   -6.73 1895 |  Western Ky.
1564  Ariella Henigan           =  -0.06      216  |   -0.31 1811 |   +0.25 1233 |   -3.32 1655 |  Howard
1565  Deena Holmes              =  -0.06       59  |   +0.23 1276 |   -0.30 1904 |  -24.60 2782 |  Southeastern La.
1566  Deborah Orianegbena       =  -0.06      151  |   +0.53  976 |   -0.60 2233 |   -5.90 1842 |  South Alabama
1567  Nya Burns                 =  -0.06      114  |   -0.60 2149 |   +0.54  952 |   -3.86 1696 |  UAB
1568  Liz Murphy                =  -0.07       59  |   +0.29 1224 |   -0.36 1985 |   -1.29 1517 |  UT Arlington
1569  Timberlynn Yeast          =  -0.07      102  |   +0.64  884 |   -0.71 2335 |   +2.33 1245 |  Robert Morris
1570  Kennedy Henry             =  -0.07      222  |   +1.08  592 |   -1.15 2684 |   -4.34 1731 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Micaela Carter            =  -0.07      237  |   +0.52  994 |   -0.59 2227 |   -6.74 1896 |  Kansas City
1572  Shariah Gailes            =  -0.07      137  |   +1.36  444 |   -1.44 2823 |   -7.57 1947 |  Canisius
1573  Averi Aaron               =  -0.07      182  |   -0.16 1656 |   +0.08 1442 |   +5.07 1068 |  Purdue
1574  Chloe Escanillas          =  -0.08      116  |   +0.32 1189 |   -0.39 2021 |   -4.92 1771 |  Marist
1575  Ashlynn Chlarson          =  -0.08       86  |   +0.31 1203 |   -0.38 2014 |   +1.35 1311 |  Grand Canyon
1576  Monica Williams           =  -0.08      107  |   -1.36 2755 |   +1.28  363 |   +0.37 1400 |  Ohio
1577  Mackenzie Blackford       =  -0.08      167  |   -0.50 2014 |   +0.43 1049 |   +1.32 1316 |  Robert Morris
1578  Sophie Lentfer            =  -0.08      155  |   -1.10 2590 |   +1.03  525 |   -0.41 1452 |  UC Davis
1579  Samantha Serrano          =  -0.09      113  |   -0.54 2062 |   +0.45 1031 |   -9.15 2042 |  East Texas A&M
1580  Keyarah Rainey            =  -0.09       60  |   +0.19 1313 |   -0.28 1883 |   -3.55 1668 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Jalyn Brown               =  -0.09      186  |   +1.29  471 |   -1.38 2800 |   -1.52 1542 |  UT Arlington
1582  Gabby Scott               =  -0.09       70  |   +1.01  629 |   -1.10 2650 |   +3.80 1151 |  UMBC
1583  Celaine Ricco             =  -0.09      112  |   -0.59 2137 |   +0.50  988 |  +10.86  739 |  Syracuse
1584  Kiarra McElrath           =  -0.09      174  |   -1.08 2572 |   +0.98  555 |  -10.03 2111 |  Hampton
1585  D'Asia Thomas-Harris      =  -0.09      167  |   -0.01 1523 |   -0.08 1643 |  +10.68  750 |  Arkansas
1586  Amor Harris               =  -0.09      120  |   +0.27 1242 |   -0.37 1993 |   +0.33 1404 |  George Washington
1587  Yanniah Boyd              =  -0.10      248  |   +0.84  735 |   -0.94 2542 |   -2.31 1589 |  Binghamton
1588  Avery Gordon              =  -0.10      128  |   +0.38 1122 |   -0.48 2117 |   +4.05 1131 |  Purdue
1589  Clearia Peterson          =  -0.10       73  |   -0.88 2422 |   +0.78  727 |   +1.22 1329 |  Austin Peay
1590  Kaleigh Heywood           =  -0.10       78  |   +0.01 1502 |   -0.11 1674 |  -14.80 2364 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Paris Santacaterina       =  -0.10       90  |   -0.70 2258 |   +0.60  892 |   -4.29 1727 |  Central Ark.
1592  Izzy Pugh                 =  -0.10      160  |   +0.68  855 |   -0.78 2398 |   -2.52 1606 |  Milwaukee
1593  Aryelle Stevens           =  -0.10      120  |   +0.67  865 |   -0.77 2383 |   -7.28 1930 |  Georgia St.
1594  Julianna Almeida          =  -0.10      184  |   +0.98  648 |   -1.08 2627 |   -5.89 1840 |  Navy
1595  Anyla Herbert             =  -0.12      178  |   +0.45 1051 |   -0.57 2199 |   -3.96 1707 |  Iona
1596  Linda Amaning             =  -0.12       80  |   -0.08 1600 |   -0.03 1592 |   -2.65 1611 |  Central Ark.
1597  Sophia Rampulla           =  -0.12       74  |   +0.38 1121 |   -0.50 2141 |   -3.34 1657 |  Milwaukee
1598  Kylie Diaz                =  -0.12       97  |   +0.08 1448 |   -0.20 1774 |   -1.51 1540 |  UMass Lowell
1599  Maya Aguilar              =  -0.12       71  |   -0.30 1796 |   +0.17 1324 |  -13.33 2278 |  Mercyhurst
1600  Emma Briggs               =  -0.12      144  |   -0.44 1939 |   +0.31 1162 |   +3.83 1149 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Ramiah Augurson           =  -0.12      137  |   -0.61 2159 |   +0.49  998 |   +5.72 1025 |  Southern Miss.
1602  Madison Eddings           =  -0.12       96  |   -0.17 1667 |   +0.05 1494 |  -11.97 2213 |  Jackson St.
1603  Deja Evans                =  -0.12      128  |   +0.12 1405 |   -0.24 1828 |   -3.49 1664 |  Saint Joseph's
1604  Morgan Matthews           =  -0.13      166  |   -0.10 1619 |   -0.02 1581 |   -1.12 1506 |  Northeastern
1605  Mya Moore                 =  -0.13       77  |   -0.84 2387 |   +0.72  790 |   +1.69 1282 |  Xavier
1606  Nika Lokica               =  -0.13      186  |   +0.31 1199 |   -0.44 2078 |   -3.64 1675 |  Purdue Fort Wayne
1607  Jorah Eppley              =  -0.13      197  |   -0.12 1634 |   -0.01 1562 |  -13.76 2303 |  Stetson
1608  Lauren Gerken             =  -0.13      182  |   +0.14 1383 |   -0.27 1865 |   +6.56  971 |  Bowling Green
1609  Kailah Correa             =  -0.14       81  |   -0.44 1943 |   +0.30 1175 |   +2.77 1216 |  Monmouth
1610  Destiny Whitaker          =  -0.14       60  |   -0.33 1825 |   +0.18 1316 |   -9.67 2077 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Brynn Lusby               =  -0.14       74  |   +0.09 1436 |   -0.23 1811 |  -12.35 2228 |  North Ala.
1612  Evelyn Shane              =  -0.14      131  |   +0.14 1375 |   -0.29 1893 |   +0.73 1378 |  Saint Louis
1613  Emerie Bohanon            =  -0.15       58  |   +0.38 1129 |   -0.53 2166 |   +0.04 1423 |  Central Ark.
1614  London Harvey             =  -0.15       98  |   -0.54 2061 |   +0.38 1087 |   -5.76 1832 |  Longwood
1615  Elle Blatchford           =  -0.15      133  |   +0.00 1513 |   -0.15 1719 |   -3.45 1661 |  North Florida
1616  Solenne Olenga            =  -0.16      139  |   -0.45 1956 |   +0.29 1191 |  -14.68 2356 |  Lamar University
1617  Logan Luebbers Palmer     =  -0.16      105  |   -0.54 2065 |   +0.38 1089 |  -10.00 2107 |  Radford
1618  Olivia Rodrigues          =  -0.16      118  |   -0.65 2200 |   +0.50  994 |   -1.99 1572 |  Providence
1619  Alisha Murray             =  -0.16      100  |   -0.91 2444 |   +0.75  759 |   -7.74 1960 |  Alabama A&M
1620  Meghan Murray             =  -0.16      134  |   +0.34 1160 |   -0.50 2139 |   +4.21 1119 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Julia Hall                =  -0.16      174  |   +0.60  919 |   -0.76 2379 |   -2.08 1580 |  IU Indy
1622  Sophia LeGoullon          =  -0.16       63  |   -0.56 2103 |   +0.40 1073 |   -4.02 1709 |  William & Mary
1623  Ke'iara Odume             =  -0.16       61  |   -1.01 2524 |   +0.85  656 |   -1.98 1570 |  Yale
1624  Channing Williams         =  -0.17      131  |   -0.40 1902 |   +0.23 1259 |  -17.45 2511 |  Delaware St.
1625  Brynn Smith               =  -0.17       62  |   -0.56 2092 |   +0.38 1088 |   +1.39 1304 |  Portland
1626  Delaney Arredondo         =  -0.17       72  |   -0.74 2299 |   +0.57  922 |   -7.38 1935 |  Nevada
1627  Bailey Timmons            =  -0.18      171  |   -0.38 1874 |   +0.20 1297 |   -1.14 1507 |  Louisiana
1628  Gabby Mundy               =  -0.18       85  |   +0.27 1247 |   -0.44 2082 |  -15.09 2378 |  Wofford
1629  Ciniya Moore              =  -0.18      116  |   +0.33 1177 |   -0.50 2140 |   +1.38 1307 |  Yale
1630  Imani Daniel              =  -0.18      186  |   -0.29 1788 |   +0.11 1412 |   -1.36 1525 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Olivia Austin             =  -0.18      104  |   -1.42 2785 |   +1.24  380 |   +2.21 1254 |  Dartmouth
1632  Elise Hill                =  -0.18      114  |   -0.44 1951 |   +0.26 1224 |   +5.37 1051 |  SMU
1633  Anja Ekstrom              =  -0.18       80  |   +1.00  637 |   -1.19 2704 |  -14.73 2361 |  McNeese
1634  Rissi Smith               =  -0.19       79  |   +0.42 1083 |   -0.61 2246 |  -13.65 2296 |  Stonehill
1635  Grace Knutson             =  -0.19       67  |   -0.28 1778 |   +0.09 1436 |   -4.71 1755 |  Drake
1636  Ayla Habbal               =  -0.19       59  |   +0.63  892 |   -0.82 2443 |   -1.44 1531 |  George Washington
1637  Eunicia Salgado           =  -0.19      194  |   +0.45 1054 |   -0.64 2277 |   +6.73  961 |  Boston College
1638  Olivia Fleming            =  -0.19      164  |   -0.61 2152 |   +0.41 1060 |   -3.29 1654 |  Lehigh
1639  Charlotte Tuhy            =  -0.20      113  |   +0.09 1432 |   -0.29 1898 |   -5.52 1810 |  Stanford
1640  Kasey Bretones            =  -0.20      173  |   +0.53  985 |   -0.73 2353 |   -5.72 1826 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Allie Sykes               =  -0.20       71  |   -0.22 1720 |   +0.02 1528 |  -15.11 2379 |  Morehead St.
1642  Kate Schat                =  -0.20      125  |   -0.31 1810 |   +0.11 1420 |   +1.71 1281 |  Santa Clara
1643  Mary Carden               =  -0.20       58  |   -0.43 1931 |   +0.22 1272 |   -6.79 1900 |  Cincinnati
1644  Kirsten Lewis-Williams    =  -0.21      208  |   -0.61 2164 |   +0.41 1069 |   +4.05 1132 |  Eastern Ky.
1645  Shamira Morton            =  -0.21      117  |   +1.08  591 |   -1.29 2754 |   -2.79 1621 |  Seton Hall
1646  Emma Lizotte              =  -0.21       76  |   -0.56 2096 |   +0.35 1120 |   -4.85 1766 |  Holy Cross
1647  Neenah George             =  -0.21      141  |   +0.44 1062 |   -0.64 2283 |   -7.27 1927 |  Northern Colo.
1648  Nina Horvath              =  -0.21       75  |   -0.52 2038 |   +0.31 1166 |   -6.45 1871 |  East Texas A&M
1649  Olivia Shaughnessy        =  -0.21       77  |   -0.61 2163 |   +0.40 1071 |   +1.93 1269 |  Loyola Maryland
1650  Kloe Froebe               =  -0.21      207  |   +0.76  801 |   -0.97 2557 |   +6.36  981 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Destiny Thomas            =  -0.22       83  |   +0.76  797 |   -0.98 2561 |   -1.48 1535 |  Murray St.
1652  Emma Najjuma              =  -0.22      105  |   -0.57 2107 |   +0.35 1118 |   +1.33 1314 |  Santa Clara
1653  Gracie Gallegos           =  -0.22      154  |   -0.54 2064 |   +0.32 1156 |   -2.90 1632 |  UC Irvine
1654  Madilyn Dogs              =  -0.22      147  |   -1.14 2621 |   +0.92  604 |   +2.01 1263 |  NJIT
1655  Reagan Sipla              =  -0.22      192  |   +0.21 1298 |   -0.43 2062 |   -2.06 1577 |  IU Indy
1656  Grace O'Gara              =  -0.22      197  |   +0.54  973 |   -0.76 2378 |   +0.95 1361 |  West Ga.
1657  Tish Blackwood            =  -0.22       60  |   -0.36 1863 |   +0.14 1377 |   -2.00 1575 |  Austin Peay
1658  Isabella Miljkovic        =  -0.22       73  |   -0.53 2058 |   +0.31 1168 |   +0.86 1366 |  Western Mich.
1659  Alaina Dadzie             =  -0.23       83  |   +1.03  618 |   -1.26 2745 |   +2.91 1210 |  Bucknell
1660  Tatum West                =  -0.23      142  |   -0.24 1736 |   +0.01 1534 |   -5.01 1780 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Cece McNair               =  -0.23       95  |   -0.36 1862 |   +0.13 1394 |   -3.81 1693 |  Milwaukee
1662  Gabby Reynolds            =  -0.24      193  |   +0.44 1063 |   -0.67 2310 |   +0.21 1411 |  George Washington
1663  McKenna Johnson           =  -0.24      145  |   +1.01  630 |   -1.25 2742 |   -6.60 1882 |  Green Bay
1664  Jarahle Daniels           =  -0.24      154  |   -0.33 1828 |   +0.09 1438 |   -3.47 1663 |  Bethune-Cookman
1665  Destiny Macharia          =  -0.24       92  |   -0.18 1679 |   -0.07 1625 |  +14.83  565 |  Butler
1666  Molly Ladwig              =  -0.24       77  |   +0.13 1390 |   -0.37 1995 |   -2.61 1608 |  Arizona
1667  Alexandra Cummins         =  -0.24      103  |   -0.04 1549 |   -0.20 1780 |   -8.08 1982 |  UC San Diego
1668  Paris Lauro               =  -0.25       79  |   +0.63  888 |   -0.88 2489 |   +0.01 1427 |  Weber St.
1669  Jordan Jones              =  -0.25      145  |   -0.45 1957 |   +0.20 1295 |   +5.98 1012 |  Florida
1670  Dagny Slomack             =  -0.25      145  |   +0.17 1349 |   -0.41 2044 |   +7.75  898 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ofek Talker               =  -0.25       92  |   +0.13 1393 |   -0.37 1998 |   +9.10  824 |  DePaul
1672  Sara Lewis                =  -0.25      203  |   +0.06 1461 |   -0.31 1928 |   +0.05 1420 |  George Washington
1673  Joniyah Bland-Fitzpatrick =  -0.25      135  |   -0.30 1797 |   +0.05 1486 |   +6.20  993 |  Bowling Green
1674  Audreonia Benson          =  -0.25      118  |   -1.48 2805 |   +1.23  389 |   -1.42 1530 |  Arkansas St.
1675  AJ Mannering              =  -0.25       60  |   -0.29 1793 |   +0.04 1498 |   +2.58 1227 |  Air Force
1676  Deborah Ogayemi           =  -0.25      132  |   -0.78 2326 |   +0.52  963 |   -3.79 1689 |  Sam Houston
1677  Paula Pique               =  -0.25      232  |   -0.55 2080 |   +0.30 1180 |   -1.47 1532 |  Cleveland St.
1678  Dominique Nesland         =  -0.25      108  |   +0.62  904 |   -0.88 2484 |  -14.13 2326 |  Montana
1679  Nicole Torresani          =  -0.26      153  |   -0.09 1614 |   -0.16 1729 |   +9.74  793 |  VCU
1680  Alahnna Simpson           =  -0.26       91  |   +0.45 1055 |   -0.70 2331 |  -11.87 2208 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Braxcynn Baker            =  -0.26      202  |   -0.03 1538 |   -0.23 1808 |   -0.31 1448 |  Southern Ill.
1682  Ava Marr                  =  -0.26      129  |   -0.02 1530 |   -0.24 1823 |   +2.70 1221 |  Fresno St.
1683  Ryann Jennings            =  -0.26      181  |   +0.08 1452 |   -0.34 1961 |   -2.50 1604 |  Lehigh
1684  Keileen Thompson-Edwards  =  -0.26       71  |   -0.78 2334 |   +0.52  966 |  -23.71 2760 |  N.C. Central
1685  Genesis Harris            =  -0.26      103  |   -0.88 2421 |   +0.62  875 |   -4.15 1718 |  Tennessee St.
1686  Jim'Miyah Branton         =  -0.26       80  |   -0.80 2355 |   +0.54  954 |   -1.50 1539 |  Austin Peay
1687  Bojana Radnjic            =  -0.26      139  |   -1.12 2612 |   +0.86  650 |   -0.97 1499 |  Idaho St.
1688  Maria Anais Rodriguez     =  -0.27      166  |   -0.83 2380 |   +0.57  923 |   +0.41 1398 |  Xavier
1689  Cloe Vecina               =  -0.27      165  |   -0.10 1621 |   -0.17 1730 |   +1.34 1313 |  Yale
1690  Cameron McNamara          =  -0.27      167  |   -0.31 1809 |   +0.04 1502 |   +2.52 1229 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Skyla Tuthill             =  -0.27      190  |   -0.30 1803 |   +0.03 1512 |   -7.87 1967 |  Fla. Atlantic
1692  Janae Kent                =  -0.27      184  |   -0.61 2157 |   +0.34 1133 |  +11.00  730 |  Texas A&M
1693  Yahmani McKayle           =  -0.27      195  |   -0.53 2047 |   +0.26 1227 |   +0.67 1381 |  Massachusetts
1694  Bailey Breen              =  -0.28       71  |   -0.44 1941 |   +0.16 1341 |   -7.93 1972 |  Maine
1695  Grace Carstensen          =  -0.28      121  |   -1.23 2678 |   +0.96  576 |   -8.08 1981 |  Fla. Atlantic
1696  Olivia Schmitt            =  -0.28       71  |   -0.31 1812 |   +0.04 1506 |   +9.85  781 |  Syracuse
1697  Jocelyn Land              =  -0.28       89  |   +0.36 1142 |   -0.64 2278 |  -14.38 2339 |  Montana
1698  Maya Robinson             =  -0.28       60  |   -0.30 1799 |   +0.02 1527 |   -7.18 1917 |  Winthrop
1699  Olivia Flynn              =  -0.28      136  |   +0.40 1096 |   -0.68 2316 |   -0.58 1469 |  IU Indy
1700  Nicole Ogun               =  -0.28      149  |   -0.19 1695 |   -0.08 1648 |  -14.28 2335 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Emilie Sorensen           =  -0.28      177  |   -0.41 1919 |   +0.13 1384 |   -3.64 1673 |  NIU
1702  Maria Stefancova          =  -0.28       77  |   -1.09 2578 |   +0.81  689 |  -17.50 2516 |  North Ala.
1703  Michaela Fairwell         =  -0.28       58  |   +0.18 1337 |   -0.46 2090 |   -0.67 1477 |  UC San Diego
1704  Lanelle Wright            =  -0.28      117  |   -0.31 1808 |   +0.03 1516 |   +0.83 1370 |  Grand Canyon
1705  Kourtney Grossman         =  -0.28       65  |   -0.35 1853 |   +0.07 1462 |   -5.60 1816 |  Eastern Wash.
1706  Sarah Owona               =  -0.28      194  |   -0.39 1900 |   +0.11 1415 |   +1.42 1301 |  Chattanooga
1707  Casey Vyverman            =  -0.29      158  |   -1.16 2636 |   +0.87  640 |   +0.35 1401 |  Western Mich.
1708  Jenna Villa               =  -0.29      226  |   +0.31 1192 |   -0.61 2242 |   -0.67 1476 |  Oregon St.
1709  Sa'lah Hemingway          =  -0.29      120  |   +0.54  967 |   -0.83 2455 |   -3.70 1679 |  Howard
1710  Eirny Erinugha            =  -0.29       62  |   -0.61 2154 |   +0.31 1161 |   -9.55 2068 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Stanislava Kabernick      =  -0.29       75  |   +0.01 1501 |   -0.31 1919 |   -4.40 1735 |  Middle Tenn.
1712  Shariah Baynes            =  -0.29      146  |   -0.07 1586 |   -0.22 1803 |   +3.97 1137 |  UMBC
1713  Aileen Becerril Landeros  =  -0.30       68  |   -0.74 2297 |   +0.45 1033 |   +1.38 1306 |  UIC
1714  Zeynep Ozel               =  -0.30      122  |   -0.65 2203 |   +0.36 1110 |   +1.73 1278 |  Dartmouth
1715  Mya Jones                 =  -0.30      106  |   +0.72  824 |   -1.02 2588 |   -0.78 1486 |  West Ga.
1716  Aina Grane Torres         =  -0.30      121  |   -1.00 2516 |   +0.71  796 |   -4.52 1744 |  Boston U.
1717  Makayla Presser-Palmer    =  -0.30      181  |   -0.28 1783 |   -0.02 1571 |   -5.24 1788 |  Arizona
1718  Crystal Hardy             =  -0.30       68  |   -0.43 1933 |   +0.12 1397 |  -15.21 2388 |  N.C. A&T
1719  Maleyni Tolliver          =  -0.31      124  |   +0.20 1304 |   -0.51 2147 |  -15.86 2428 |  San Jose St.
1720  Anaya Harris              =  -0.31       99  |   +0.16 1355 |   -0.47 2107 |   -7.40 1936 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Georgi Buzzetti           =  -0.31       68  |   +0.31 1204 |   -0.61 2255 |   -7.04 1913 |  North Florida
1722  Sumer Lee                 =  -0.31      104  |   +0.16 1357 |   -0.47 2108 |  -20.02 2629 |  Cal Poly
1723  Leah West                 =  -0.31       65  |   +0.48 1031 |   -0.79 2405 |  -16.06 2442 |  Belmont
1724  Helena Danielewicz        =  -0.31      120  |   +0.08 1443 |   -0.39 2024 |   +7.36  924 |  Wake Forest
1725  Marina Radocaj            =  -0.32       71  |   -0.53 2044 |   +0.21 1287 |  -13.06 2259 |  Pacific
1726  Aliyah Duval              =  -0.32      122  |   -0.15 1651 |   -0.17 1733 |  -15.77 2420 |  Oral Roberts
1727  Carrington Jones          =  -0.32      183  |   +0.28 1232 |   -0.60 2237 |  -11.86 2206 |  Southeast Mo. St.
1728  Jasmine Nivar             =  -0.32      110  |   -0.38 1886 |   +0.07 1466 |   +8.35  856 |  Florida St.
1729  Stella Mavuanga           =  -0.32      104  |   -0.48 1991 |   +0.16 1343 |   +0.11 1415 |  Xavier
1730  Nadia Bernard             =  -0.32       62  |   -0.09 1603 |   -0.24 1820 |   -8.42 1999 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Tatiana Collazo           =  -0.32      100  |   -1.41 2781 |   +1.09  481 |   +4.93 1076 |  UTEP
1732  Raegan Starks             =  -0.32      140  |   +0.39 1114 |   -0.71 2337 |   -4.31 1730 |  Tennessee St.
1733  Kaylin Jackson            =  -0.33      120  |   -1.24 2685 |   +0.91  610 |   +6.05 1006 |  SMU
1734  Chanel Ndi                =  -0.33       97  |   -0.16 1666 |   -0.16 1728 |   -8.44 2000 |  Col. of Charleston
1735  Sophie Nascimento         =  -0.33      158  |   -1.23 2680 |   +0.90  621 |  -12.81 2247 |  Sacred Heart
1736  Ariana Meriedy            =  -0.33       97  |   +0.17 1347 |   -0.50 2132 |   -1.15 1509 |  Temple
1737  Averie Harding            =  -0.33      118  |   -0.08 1593 |   -0.25 1843 |   +0.99 1354 |  New Hampshire
1738  Aoibhe Gormley            =  -0.33      145  |   +0.09 1434 |   -0.42 2059 |   -4.22 1723 |  Boston U.
1739  Mya Skoff                 =  -0.33      158  |   +0.44 1057 |   -0.77 2386 |   -5.27 1790 |  Omaha
1740  Meioshe Mason             =  -0.33      106  |   -0.09 1610 |   -0.24 1833 |   -9.74 2084 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Na-kyah Williams          =  -0.33      161  |   -0.88 2424 |   +0.55  944 |   -7.94 1973 |  Central Conn. St.
1742  Enjulina Gonzalez         =  -0.33      188  |   +1.07  597 |   -1.41 2811 |  -10.63 2141 |  Penn St.
1743  Chloe Dix                 =  -0.34       92  |   -0.12 1632 |   -0.21 1791 |   -9.54 2066 |  Columbia
1744  Teryn Gardner             =  -0.34      207  |   +1.60  334 |   -1.94 2961 |   +0.19 1412 |  Gonzaga
1745  Chelsy Singleton          =  -0.34       85  |   -0.17 1671 |   -0.17 1737 |  -15.19 2387 |  A&M-Corpus Christi
1746  Kelyn Johnson             =  -0.34       63  |   -0.27 1772 |   -0.07 1627 |  -15.97 2437 |  Evansville
1747  Madison Huhn              =  -0.34       67  |   -0.06 1576 |   -0.28 1882 |  -15.48 2404 |  UTRGV
1748  Marya Hudgins             =  -0.34       74  |   -0.35 1854 |   +0.01 1542 |   +3.57 1172 |  West Virginia
1749  Klarissa Goode            =  -0.35       65  |   +0.32 1181 |   -0.68 2314 |   -4.42 1736 |  Binghamton
1750  Kiaya Davis               =  -0.35      123  |   +0.18 1333 |   -0.53 2170 |   -9.12 2039 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Laura Hauge               =  -0.36       83  |   -0.16 1664 |   -0.20 1769 |   +1.02 1349 |  St. Thomas (MN)
1752  Idara Udo                 =  -0.36      141  |   -0.33 1831 |   -0.03 1583 |   -1.78 1557 |  UTSA
1753  Lianna Baxter             =  -0.36      104  |   -0.46 1968 |   +0.09 1433 |   -6.10 1856 |  Oakland
1754  McKynnlie Dalan           =  -0.37      133  |   -0.40 1904 |   +0.03 1511 |   -0.11 1435 |  Gonzaga
1755  Niveya Henley             =  -0.37      117  |   +0.49 1021 |   -0.85 2474 |   -9.29 2048 |  Saint Mary's (CA)
1756  Ilse de Vries             =  -0.37       98  |   -0.21 1710 |   -0.16 1720 |   -8.06 1980 |  Stanford
1757  Janna Vogelaar            =  -0.37      163  |   +0.25 1263 |   -0.62 2258 |   -5.95 1846 |  Col. of Charleston
1758  Olivia Smith              =  -0.37      192  |   -0.39 1891 |   +0.02 1530 |   -2.70 1615 |  IU Indy
1759  Kali Fortson              =  -0.37       61  |   -1.32 2730 |   +0.95  584 |   -9.36 2053 |  Bradley
1760  Preslee Hartsock          =  -0.37      154  |   +0.07 1456 |   -0.44 2081 |  -11.39 2180 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Audrey Shields            =  -0.37      105  |   -0.26 1756 |   -0.11 1676 |   -1.57 1543 |  Providence
1762  Talia Maxwell             =  -0.37      120  |   +0.99  645 |   -1.36 2790 |   -6.69 1891 |  Cal St. Fullerton
1763  Hildur Gunnsteinsdóttir   =  -0.38      110  |   -0.29 1790 |   -0.08 1650 |   -3.73 1683 |  Boston U.
1764  Aniya Hubbard             =  -0.38      196  |   -0.03 1541 |   -0.35 1975 |  -12.55 2235 |  Troy
1765  Mya Cotto                 =  -0.38      167  |   -0.59 2133 |   +0.21 1285 |   -8.79 2022 |  Little Rock
1766  Rezia Castillo            =  -0.38      184  |   -0.17 1672 |   -0.21 1789 |   -6.95 1905 |  East Texas A&M
1767  Taylor Derkack            =  -0.38       85  |   -0.14 1645 |   -0.24 1824 |   -0.80 1488 |  Massachusetts
1768  Roge'Ne' Hillard          =  -0.38       66  |   -0.79 2347 |   +0.41 1063 |  -15.05 2376 |  ULM
1769  Shay Ijiwoye              =  -0.38      280  |   +0.31 1193 |   -0.70 2328 |   -5.74 1828 |  Stanford
1770  Ella Wigal                =  -0.39       93  |   -1.17 2637 |   +0.78  732 |  -10.06 2113 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Emma Deste                =  -0.39       93  |   -0.85 2395 |   +0.46 1024 |  -18.50 2571 |  North Ala.
1772  Raina McGowens            =  -0.39      171  |   -0.28 1779 |   -0.11 1673 |   +1.05 1347 |  Furman
1773  Niera Stevens             =  -0.39       63  |   -0.95 2479 |   +0.56  933 |   -6.69 1889 |  Mercyhurst
1774  Taia McMechan             =  -0.39       89  |   -0.23 1726 |   -0.16 1727 |  -11.24 2174 |  Sacred Heart
1775  Trinity Rowe              =  -0.39      139  |   +0.39 1107 |   -0.78 2397 |   -5.78 1833 |  Western Ky.
1776  Miyah Verse               =  -0.39      172  |   -0.55 2076 |   +0.15 1355 |  +10.57  753 |  Texas A&M
1777  Pahlyss Hokianga          =  -0.39       87  |   -0.76 2317 |   +0.36 1102 |   -2.37 1595 |  Portland
1778  Kadidia Toure             =  -0.40       68  |   +0.18 1332 |   -0.58 2213 |   +1.11 1342 |  Wisconsin
1779  Adama Badjie Coly         =  -0.40       90  |   -0.73 2287 |   +0.33 1139 |   -9.02 2033 |  FIU
1780  Emily Eadie               =  -0.40      132  |   -0.82 2365 |   +0.41 1059 |   -1.12 1505 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Brianna Hill              =  -0.40       68  |   -1.03 2535 |   +0.62  869 |  -15.30 2393 |  Chicago St.
1782  Khloe Miller              =  -0.40      102  |   -0.66 2209 |   +0.26 1229 |   -0.95 1496 |  Temple
1783  Lanaijha Johnson          =  -0.41      101  |   -0.83 2377 |   +0.43 1050 |   -5.34 1799 |  Sam Houston
1784  Ebony Taylor-Smith        =  -0.41      101  |   +0.39 1106 |   -0.80 2420 |  -11.18 2170 |  Long Beach St.
1785  Taylah Murtagh            =  -0.41      199  |   -0.38 1881 |   -0.03 1589 |   -2.06 1578 |  Manhattan
1786  Carmaya Bowman            =  -0.41       93  |   -0.69 2242 |   +0.27 1211 |   -9.94 2100 |  Mercyhurst
1787  Anna Stromberg            =  -0.42       71  |   -0.02 1525 |   -0.40 2033 |   -7.76 1962 |  NIU
1788  Torri James               =  -0.42      109  |   +0.56  944 |   -0.98 2568 |   -6.94 1904 |  Western Ky.
1789  Delilah Soltys            =  -0.42      202  |   -0.71 2273 |   +0.30 1183 |   +1.00 1353 |  James Madison
1790  Alli Carlson              =  -0.42      184  |   -2.00 2951 |   +1.58  234 |   +0.60 1388 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jayleen Jones             =  -0.42       69  |   -0.30 1801 |   -0.12 1685 |  -11.68 2198 |  Coppin St.
1792  Genevive Wedemeyer        =  -0.42      147  |   -0.57 2110 |   +0.15 1362 |   +1.87 1274 |  Bryant
1793  Aisha Dabo                =  -0.42       81  |   -0.69 2250 |   +0.27 1216 |   -3.62 1671 |  Drexel
1794  Jada Mills                =  -0.43      115  |   -0.75 2305 |   +0.32 1154 |  -13.18 2266 |  Saint Peter's
1795  Allison Schwertner        =  -0.43      110  |   +0.40 1100 |   -0.82 2442 |   -4.36 1732 |  Boston U.
1796  Aniss Tagayi              =  -0.43      132  |   +0.05 1478 |   -0.47 2111 |  -12.27 2223 |  Ball St.
1797  Kendall Sneed             =  -0.43      106  |   -0.61 2150 |   +0.17 1328 |   -8.41 1997 |  East Carolina
1798  Anaiah Jenkins            =  -0.44       72  |   -0.56 2091 |   +0.12 1400 |  -13.53 2287 |  Radford
1799  Kennedy Hall              =  -0.44       63  |   -0.52 2034 |   +0.08 1450 |  -14.71 2359 |  Hampton
1800  Mya Hamilton              =  -0.44       91  |   -0.11 1624 |   -0.32 1941 |   -7.98 1976 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Addison Godby             =  -0.44      169  |   -1.01 2520 |   +0.57  920 |  -14.60 2348 |  Stetson
1802  Chrysta Narcisse          =  -0.44      160  |   -0.96 2484 |   +0.52  973 |   +5.32 1056 |  Southern Miss.
1803  LAKIARA ALEXANDER         =  -0.44      163  |   +0.27 1243 |   -0.72 2341 |   -6.65 1885 |  Tennessee St.
1804  Aliya McIver              =  -0.44      181  |   -1.26 2690 |   +0.81  685 |   -5.28 1792 |  Rider
1805  Kayla Lorenz              =  -0.45      141  |   -0.37 1867 |   -0.08 1640 |  -13.51 2286 |  San Jose St.
1806  Ava Thomas                =  -0.45      121  |   +0.21 1294 |   -0.66 2297 |   -5.64 1820 |  Quinnipiac
1807  Ruth Banjoko              =  -0.45      125  |   +0.38 1116 |   -0.84 2456 |  -13.53 2288 |  Ark.-Pine Bluff
1808  Emma Hart                 =  -0.45      103  |   -0.92 2461 |   +0.47 1018 |  -18.08 2550 |  Denver
1809  Elizabeth Lavoie          =  -0.45       81  |   -0.40 1907 |   -0.05 1612 |   -0.63 1473 |  New Hampshire
1810  Da’Nae Jefferson          =  -0.45       93  |   -0.31 1807 |   -0.14 1708 |   -9.12 2040 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Amaya Redd                =  -0.46       87  |   -0.67 2225 |   +0.22 1277 |   -9.71 2080 |  Tennessee Tech
1812  Ines Bettencourt          =  -0.46      208  |   -0.96 2487 |   +0.51  983 |   -0.55 1467 |  Gonzaga
1813  Rania Curry               =  -0.46       87  |   -0.78 2333 |   +0.33 1144 |  -16.35 2457 |  N.C. A&T
1814  Mary-Kate Tshibuabua      =  -0.46      196  |   +0.19 1326 |   -0.65 2284 |   +0.33 1405 |  George Mason
1815  Alexica Murphy            =  -0.46       64  |   -0.26 1761 |   -0.20 1772 |   -9.74 2085 |  South Carolina St.
1816  Lea Vukic                 =  -0.47      124  |   -1.13 2615 |   +0.66  835 |   +1.35 1312 |  Yale
1817  Katlin Kangur             =  -0.47       65  |   -0.27 1767 |   -0.20 1770 |   -4.95 1774 |  Idaho
1818  Sumayah Sugapong          =  -0.47      192  |   +0.18 1328 |   -0.65 2290 |   -3.84 1694 |  Arizona
1819  Kailey Starks             =  -0.47      171  |   -0.61 2165 |   +0.15 1366 |   -0.46 1460 |  Western Mich.
1820  Alexa Washington          =  -0.47      135  |   -0.42 1925 |   -0.05 1608 |   -4.91 1770 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Madison Hall              =  -0.47       85  |   +0.36 1143 |   -0.83 2449 |   -4.21 1721 |  Vermont
1822  Ari Turla                 =  -0.47       72  |   +0.06 1464 |   -0.54 2172 |   -9.90 2096 |  FGCU
1823  Shy Hawkins               =  -0.47       65  |   -0.81 2359 |   +0.33 1140 |   +6.61  967 |  Syracuse
1824  Alia Cordone              =  -0.47       63  |   -0.78 2329 |   +0.31 1173 |   -0.75 1485 |  New Hampshire
1825  Sienna Wolfe              =  -0.48       98  |   +0.90  697 |   -1.38 2798 |  -11.42 2181 |  Wofford
1826  Zoe Shanahan              =  -0.48       69  |   -0.39 1898 |   -0.08 1652 |   -5.96 1847 |  Pepperdine
1827  CJ Latta                  =  -0.48       96  |   +0.13 1395 |   -0.60 2240 |   +4.56 1100 |  Boise St.
1828  Mildred Dibua             =  -0.48      129  |   -0.73 2277 |   +0.25 1238 |   -6.26 1862 |  East Carolina
1829  Karisma Flores            =  -0.48       84  |   -0.59 2128 |   +0.11 1424 |   -4.48 1740 |  UC Santa Barbara
1830  Juju Leroux               =  -0.48      162  |   -1.23 2676 |   +0.75  758 |   -9.70 2079 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Isabella Ragone           =  -0.48       71  |   -0.02 1531 |   -0.46 2094 |  +14.62  572 |  Notre Dame
1832  Brynna Pukis              =  -0.48       85  |   -0.85 2390 |   +0.36 1101 |   -3.96 1706 |  Idaho
1833  Jaidyn Elam               =  -0.48       68  |   -0.88 2418 |   +0.39 1079 |   -3.89 1700 |  Arkansas St.
1834  Siena Guttadauro          =  -0.49      124  |   +0.52  991 |   -1.01 2584 |   -2.90 1633 |  Weber St.
1835  Anna Bassett              =  -0.49      146  |   -0.17 1677 |   -0.31 1929 |   -1.84 1560 |  UC Davis
1836  Carsyn Swaney             =  -0.49      160  |   -0.32 1815 |   -0.18 1747 |   -6.60 1883 |  Middle Tenn.
1837  Mason Quinn               =  -0.49      142  |   +0.25 1265 |   -0.74 2364 |   +5.42 1045 |  Boise St.
1838  Jaida Mcdonald            =  -0.49      109  |   -1.07 2568 |   +0.57  915 |   -6.24 1860 |  Old Dominion
1839  Jaelynn Housey            =  -0.50      179  |   -0.46 1972 |   -0.04 1598 |   -8.68 2013 |  Fla. Atlantic
1840  Lucy Hood                 =  -0.50      108  |   +0.38 1125 |   -0.89 2495 |   +1.62 1287 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Comari Mitchell           =  -0.50       73  |   -0.92 2458 |   +0.41 1062 |   -7.28 1929 |  Hofstra
1842  Elyse Mitchell            =  -0.51       59  |   +0.16 1358 |   -0.67 2303 |  -13.43 2281 |  CSU Bakersfield
1843  Cherish Haywood           =  -0.51      114  |   +0.08 1450 |   -0.58 2221 |   -9.97 2103 |  Radford
1844  Erin Rodgers              =  -0.51       94  |   -0.30 1800 |   -0.21 1787 |   -9.45 2061 |  Fla. Atlantic
1845  Fatima Ibrahim            =  -0.51      106  |   +0.42 1084 |   -0.93 2530 |   +0.69 1380 |  Dayton
1846  Jade Brown                =  -0.51       61  |   -1.30 2723 |   +0.79  715 |   -6.67 1886 |  Omaha
1847  Kamryn Kitchen            =  -0.52      127  |   +0.68  858 |   -1.19 2708 |  -10.71 2147 |  Coastal Carolina
1848  Kamryn Doty               =  -0.52      127  |   -1.02 2529 |   +0.51  980 |   +0.04 1424 |  Elon
1849  Nicole Melious            =  -0.52      265  |   +0.71  827 |   -1.23 2730 |   -0.98 1500 |  Siena
1850  Taelar Felton             =  -0.52       92  |   -0.16 1660 |   -0.36 1988 |  -27.84 2851 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Tianna Knighton           =  -0.52       68  |   -0.25 1747 |   -0.27 1873 |  -20.51 2649 |  Northern Ariz.
1852  Nal'La Bennett            =  -0.52      128  |   -0.60 2147 |   +0.08 1447 |   -8.25 1994 |  Longwood
1853  Molly Joyce               =  -0.53      190  |   -0.22 1713 |   -0.31 1926 |   +3.09 1203 |  South Dakota
1854  Antil Snoddy              =  -0.53       93  |   -0.54 2066 |   +0.01 1543 |   +1.50 1294 |  Missouri St.
1855  Tegan Young               =  -0.53      122  |   -0.12 1629 |   -0.42 2051 |   -3.65 1676 |  UC Davis
1856  Alanna Neale              =  -0.53      215  |   +0.08 1449 |   -0.61 2253 |   -1.16 1510 |  Seattle U
1857  Inés Sotelo Míguez        =  -0.54      250  |   -0.38 1878 |   -0.16 1722 |   -7.07 1915 |  Stanford
1858  Adriana Blazquez          =  -0.54      166  |   -0.53 2045 |   -0.01 1565 |   -2.77 1619 |  SIUE
1859  Cire Worley               =  -0.54      145  |   -0.84 2381 |   +0.30 1184 |   -6.98 1908 |  Norfolk St.
1860  Francesca Schiro          =  -0.54      251  |   -0.49 2000 |   -0.05 1611 |   -2.39 1598 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Eva Bradshaw              =  -0.54       60  |   +0.07 1459 |   -0.61 2254 |  -10.86 2157 |  Stetson
1862  Danielle Cameron          =  -0.54      140  |   +0.19 1315 |   -0.74 2361 |   -2.25 1586 |  Youngstown St.
1863  Claudia Fiel              =  -0.55      149  |   -1.12 2602 |   +0.57  919 |   -1.99 1574 |  Iona
1864  Peyton Jones              =  -0.55      181  |   +0.16 1350 |   -0.71 2338 |   +7.59  911 |  Utah
1865  Ellie Taylor              =  -0.55       64  |   -0.37 1873 |   -0.18 1748 |  -13.65 2297 |  Utah Tech
1866  Kirston Verhulst          =  -0.55      198  |   -0.51 2029 |   -0.04 1597 |   -7.68 1953 |  Middle Tenn.
1867  Asa Wolfram               =  -0.55       71  |   -1.06 2555 |   +0.50  989 |   -5.03 1782 |  Idaho St.
1868  Ayianna Johnson           =  -0.55       98  |   -0.16 1657 |   -0.40 2027 |   +9.25  814 |  Arkansas
1869  Amina Gray                =  -0.55      209  |   -0.46 1975 |   -0.09 1656 |   -0.88 1490 |  Arkansas St.
1870  Izzy Sullivan             =  -0.55       81  |   -0.53 2056 |   -0.02 1577 |  -12.03 2215 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Meghan Gentile            =  -0.56      155  |   +0.58  931 |   -1.14 2675 |   -1.01 1501 |  West Ga.
1872  Sahnya Jah                =  -0.56      148  |   -0.58 2124 |   +0.02 1524 |   -4.89 1768 |  Cincinnati
1873  Kristina Rakotobe         =  -0.56      127  |   -0.32 1820 |   -0.24 1826 |   +2.47 1234 |  UNC Greensboro
1874  Sol Depetris              =  -0.56       84  |   +0.22 1287 |   -0.78 2394 |   +3.37 1188 |  Bowling Green
1875  Charish Thompson          =  -0.56      108  |   -0.62 2178 |   +0.06 1469 |   -3.69 1677 |  Charlotte
1876  Vera Söderblom            =  -0.56      105  |   -0.58 2120 |   +0.02 1531 |   -9.32 2051 |  USC Upstate
1877  Tylissa Henderson         =  -0.56      114  |   +0.34 1169 |   -0.90 2506 |   -8.13 1985 |  Grambling
1878  Hannah Robbins            =  -0.56      121  |   +0.50 1011 |   -1.06 2615 |   -1.31 1522 |  Weber St.
1879  Karis Finley              =  -0.56      119  |   -0.92 2463 |   +0.36 1112 |   -4.50 1742 |  Drake
1880  Mia Broom                 =  -0.57      204  |   +0.27 1245 |   -0.84 2460 |   -6.18 1857 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Chania Price              =  -0.57      158  |   +0.16 1353 |   -0.73 2357 |   +5.01 1071 |  North Texas
1882  Addison Rhodes            =  -0.57      119  |   -0.23 1728 |   -0.34 1965 |   -1.57 1544 |  Fairfield
1883  Mary Gibbons              =  -0.57      172  |   -0.57 2112 |   +0.00 1547 |   -8.12 1984 |  Navy
1884  Lexi Carnegie             =  -0.57       64  |   -0.03 1535 |   -0.54 2183 |   -3.01 1639 |  Monmouth
1885  Heloisa Carrera           =  -0.57      131  |   -0.79 2345 |   +0.22 1274 |  +10.79  741 |  Arizona St.
1886  Gloria Tony               =  -0.57      146  |   -0.73 2285 |   +0.16 1351 |   +1.00 1352 |  UNC Greensboro
1887  Kimora Berry              =  -0.57       66  |   -0.07 1592 |   -0.50 2137 |  -20.03 2630 |  Niagara
1888  Brenae Jones-Grant        =  -0.57       91  |   -0.81 2360 |   +0.23 1256 |  -16.05 2441 |  Queens (NC)
1889  Katarina Knezevic         =  -0.57       71  |   -0.74 2296 |   +0.16 1338 |   +7.00  948 |  VCU
1890  Allie Roden               =  -0.58       73  |   +0.32 1182 |   -0.90 2507 |   +1.10 1344 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jizelle James             =  -0.58       95  |   -1.17 2638 |   +0.59  904 |   -3.75 1684 |  Norfolk St.
1892  Danni Scully              =  -0.58       66  |   -0.09 1611 |   -0.48 2122 |   -3.89 1701 |  Ohio
1893  Grace Galbavy             =  -0.58      118  |   -1.64 2873 |   +1.06  500 |   +7.21  933 |  Wake Forest
1894  Taylor Smith              =  -0.58      203  |   +0.25 1262 |   -0.83 2446 |   -0.86 1489 |  Gonzaga
1895  Kyara Champagne           =  -0.58       83  |   +0.36 1148 |   -0.93 2541 |  -15.87 2430 |  Chicago St.
1896  Tyra Robinson             =  -0.58      108  |   -0.67 2220 |   +0.09 1437 |   -2.56 1607 |  SIUE
1897  Savannah Scott            =  -0.58       91  |   -0.07 1582 |   -0.52 2156 |   +1.36 1308 |  Auburn
1898  Senoj Jones               =  -0.58      172  |   -1.11 2599 |   +0.53  960 |   -9.02 2034 |  Little Rock
1899  Emily Bratton             =  -0.59      114  |   -0.04 1551 |   -0.54 2184 |   -7.81 1963 |  Marshall
1900  Amandine Amorich          =  -0.59      122  |   -0.21 1705 |   -0.38 2006 |   -2.82 1624 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Dylan Mogel               =  -0.59       68  |   -0.35 1855 |   -0.24 1819 |   +0.26 1409 |  Seattle U
1902  Ali'a Matavao             =  -0.59       84  |   -1.20 2654 |   +0.60  886 |   +3.18 1199 |  LMU (CA)
1903  Maddie Moody              =  -0.59      121  |   +0.54  962 |   -1.13 2671 |   -7.91 1969 |  Marshall
1904  Maya Thompson             =  -0.59       87  |   +1.46  402 |   -2.05 2981 |   -9.05 2035 |  New Mexico
1905  Maia Rhay                 =  -0.59       64  |   -0.29 1789 |   -0.30 1914 |  -11.18 2169 |  Utah Tech
1906  Faith McCallop            =  -0.59       66  |   -0.15 1649 |   -0.44 2077 |  -10.03 2109 |  Central Ark.
1907  Theresa Biladi            =  -0.59      166  |   +0.38 1127 |   -0.97 2558 |  -17.21 2494 |  FDU
1908  Josie Gilvin              =  -0.60      137  |   -0.46 1973 |   -0.13 1697 |   -8.89 2028 |  Western Ky.
1909  Amelia Raidaveta          =  -0.60       59  |   -0.52 2041 |   -0.08 1635 |  -13.21 2269 |  Nevada
1910  Myriam Traore             =  -0.60      193  |   -0.26 1759 |   -0.34 1962 |   +0.53 1391 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Alex Newson               =  -0.60      163  |   -0.06 1573 |   -0.54 2179 |   +3.90 1144 |  Rhode Island
1912  Lizzy Gruber              =  -0.60      173  |   +0.62  900 |   -1.23 2729 |   -3.23 1649 |  Maine
1913  Nia Chima                 =  -0.61      121  |   -0.88 2417 |   +0.27 1214 |   -2.82 1622 |  UMass Lowell
1914  Nayli Padilla             =  -0.61      150  |   -0.73 2280 |   +0.12 1404 |   +1.23 1328 |  San Diego St.
1915  Mylea Monahan             =  -0.61      189  |   -0.61 2155 |   -0.00 1555 |   -4.99 1778 |  Drake
1916  Haley Poser               =  -0.61      173  |   -0.55 2078 |   -0.06 1621 |   -7.73 1959 |  Lafayette
1917  Tasha Chudy               =  -0.61      113  |   +0.46 1043 |   -1.08 2622 |  -10.70 2146 |  Lafayette
1918  Ava Card                  =  -0.61      107  |   +0.21 1293 |   -0.82 2441 |   +0.42 1397 |  Chattanooga
1919  Ugne Sirtautaite          =  -0.62      149  |   -0.51 2031 |   -0.11 1670 |   -6.68 1887 |  Fordham
1920  Kayla Cleaveland          =  -0.62      218  |   -0.47 1979 |   -0.15 1711 |   -3.50 1666 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Emily Monson              =  -0.62      135  |   -0.33 1829 |   -0.29 1895 |   -8.67 2011 |  Jacksonville St.
1922  Kennedy Younkin           =  -0.62      105  |   -0.80 2358 |   +0.18 1314 |  -19.38 2613 |  Northern Ky.
1923  Emmanuelle Kaldjob        =  -0.62       83  |   -0.78 2330 |   +0.16 1344 |  -16.27 2450 |  Chicago St.
1924  Kaitlin Cassidy           =  -0.62       97  |   +0.38 1130 |   -1.00 2581 |   -4.13 1717 |  SIUE
1925  Mia Moore                 =  -0.62      100  |   -1.30 2720 |   +0.68  823 |  -13.76 2304 |  Queens (NC)
1926  Kayla Martin              =  -0.62      104  |   -1.43 2789 |   +0.80  697 |   -9.93 2099 |  Gardner-Webb
1927  Gabriella Morales         =  -0.62      106  |   -0.16 1659 |   -0.46 2102 |  -10.10 2117 |  Jacksonville St.
1928  Kaylee Yarbrough          =  -0.62      159  |   -0.74 2298 |   +0.12 1407 |  -16.92 2482 |  Samford
1929  Allie Daniels             =  -0.62      140  |   +0.48 1024 |   -1.11 2655 |  -17.67 2527 |  Wright St.
1930  Marley Long               =  -0.63      102  |   +0.17 1341 |   -0.80 2418 |   -6.26 1863 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Lina Falk                 =  -0.63      158  |   -1.23 2675 |   +0.60  888 |   -3.71 1681 |  Pepperdine
1932  Isobel Bunyan             =  -0.63       72  |   -0.87 2412 |   +0.24 1245 |  -12.83 2248 |  Montana St.
1933  Rita Gomes                =  -0.63       88  |   +0.20 1309 |   -0.83 2447 |   -8.18 1989 |  Milwaukee
1934  Katie Duncan              =  -0.64      142  |   -0.20 1704 |   -0.43 2069 |   -7.59 1948 |  New Mexico
1935  Mikayla Parks             =  -0.64      121  |   -0.67 2227 |   +0.03 1509 |   +5.06 1069 |  Kansas St.
1936  Olivia Brown              =  -0.64      163  |   -0.12 1633 |   -0.52 2157 |  -17.66 2526 |  Wright St.
1937  Tristan Rickenbacker      =  -0.64      111  |   -0.58 2123 |   -0.06 1619 |   -9.35 2052 |  East Carolina
1938  Teriyah McFadden          =  -0.64      187  |   -1.65 2877 |   +1.00  544 |  -16.64 2468 |  LIU
1939  Jahda Denis               =  -0.65      254  |   +0.29 1225 |   -0.93 2536 |   -0.21 1444 |  Saint Louis
1940  Maria Sánchez Pitarch     =  -0.65      175  |   -0.50 2011 |   -0.15 1716 |   -9.13 2041 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Mya Alston                =  -0.65       66  |   -0.17 1670 |   -0.48 2118 |   -6.71 1894 |  Quinnipiac
1942  Lev Feiman                =  -0.65      134  |   +0.02 1497 |   -0.67 2306 |   -5.95 1845 |  UC San Diego
1943  Alexandra Eschmeyer       =  -0.65      218  |   -0.37 1872 |   -0.28 1884 |   -7.07 1914 |  Stanford
1944  Brianne Bailey            =  -0.65       63  |   -0.56 2094 |   -0.09 1658 |  -17.61 2522 |  Montana St.
1945  Ellie Richardson          =  -0.65      102  |   -0.21 1712 |   -0.44 2073 |   +2.68 1223 |  Western Caro.
1946  Jailah Pelly              =  -0.65      200  |   +0.03 1488 |   -0.69 2320 |  -12.99 2255 |  Ark.-Pine Bluff
1947  Mariah Sain               =  -0.65      154  |   -0.54 2069 |   -0.11 1678 |   -3.76 1687 |  Charlotte
1948  Taylor Ross               =  -0.66      104  |   +0.39 1109 |   -1.05 2604 |   -4.95 1775 |  UTSA
1949  Taylor Barner             =  -0.66       64  |   -0.01 1521 |   -0.65 2289 |   -2.99 1637 |  Providence
1950  Leah Middleton            =  -0.66      205  |   +0.15 1365 |   -0.81 2433 |   -5.54 1811 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kayla Washington          =  -0.66       63  |   +0.52  988 |   -1.18 2701 |  -14.61 2350 |  Longwood
1952  Eva DeChent               =  -0.66      177  |   -0.67 2217 |   +0.01 1541 |   +1.07 1346 |  San Diego St.
1953  Gabby Wilke               =  -0.66      110  |   -0.22 1715 |   -0.44 2079 |   -8.72 2016 |  Loyola Chicago
1954  Daysha Salgado            =  -0.66       64  |   -1.21 2660 |   +0.55  943 |   -7.40 1937 |  Binghamton
1955  Cambree Blackham          =  -0.66      125  |   -0.55 2082 |   -0.11 1671 |  -11.14 2165 |  Utah Valley
1956  Charia Smith              =  -0.66      196  |   +0.25 1267 |   -0.91 2515 |   -6.54 1877 |  Bradley
1957  Alanna Benoit             =  -0.66      158  |   -0.59 2129 |   -0.07 1633 |   -5.91 1843 |  Quinnipiac
1958  Grace Sundback            =  -0.66      103  |   -0.95 2478 |   +0.28 1202 |   -6.44 1870 |  Siena
1959  Elauni Bennett            =  -0.67      189  |   -0.35 1858 |   -0.31 1927 |   -9.56 2069 |  Kansas City
1960  Kyra Perkins              =  -0.67      106  |   +0.10 1419 |   -0.77 2384 |   -4.38 1733 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Markayla Holland          =  -0.67      203  |   -0.66 2213 |   -0.00 1554 |   -3.92 1704 |  Ga. Southern
1962  Sarah Taub                =  -0.67       58  |   -1.48 2806 |   +0.81  688 |  -19.48 2617 |  McNeese
1963  Jovana Spasovski          =  -0.67       96  |   -0.75 2309 |   +0.08 1449 |  -16.33 2455 |  Tarleton St.
1964  Mydrea Moore              =  -0.67       76  |   -0.32 1819 |   -0.35 1979 |  -17.75 2533 |  CSU Bakersfield
1965  Jade Crook                =  -0.67      103  |   -0.17 1673 |   -0.50 2136 |   +2.75 1218 |  Colorado
1966  Belle Bramer              =  -0.67       78  |   -0.21 1707 |   -0.46 2099 |  -10.72 2148 |  Lehigh
1967  Morgan Hawkins            =  -0.67      147  |   +0.10 1420 |   -0.78 2390 |  -17.20 2492 |  Northern Ariz.
1968  Keelie O'Hollaren         =  -0.67      232  |   -0.70 2260 |   +0.03 1519 |   +1.01 1350 |  Air Force
1969  Grace Hintz               =  -0.68      130  |   +0.95  664 |   -1.63 2882 |   -3.64 1674 |  Weber St.
1970  Anna Campanelli           =  -0.68       80  |   -1.10 2588 |   +0.42 1054 |  -12.56 2237 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Kendall Barnes            =  -0.68       87  |   -0.42 1929 |   -0.26 1851 |   -7.47 1943 |  Milwaukee
1972  Corniya Clay              =  -0.69      111  |   -0.96 2485 |   +0.27 1207 |  -11.06 2164 |  Canisius
1973  Desireck Nieves           =  -0.69      218  |   -1.03 2534 |   +0.34 1130 |  -15.41 2399 |  Stetson
1974  Emilie Beggs              =  -0.69       76  |   +0.29 1217 |   -0.98 2567 |   -0.46 1461 |  San Francisco
1975  Shelcie LeBlanc           =  -0.69      101  |   -0.68 2234 |   -0.01 1560 |   -7.22 1924 |  Nicholls
1976  Rylie Whitehair           =  -0.69      101  |   +0.53  978 |   -1.22 2725 |  -15.85 2427 |  UTRGV
1977  April Edwards             =  -0.69      163  |   -0.05 1555 |   -0.64 2282 |   -5.74 1829 |  Howard
1978  Fabiana Poindujour        =  -0.69      163  |   -0.15 1652 |   -0.54 2178 |  -10.76 2152 |  LIU
1979  Teresa Kiewiet            =  -0.69       73  |   -0.80 2356 |   +0.11 1419 |  -15.38 2397 |  Lafayette
1980  Sophie Alexander          =  -0.69       66  |   -1.04 2541 |   +0.34 1126 |   +1.86 1275 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Sira Diarra               =  -0.69       77  |   -0.84 2385 |   +0.15 1367 |   -1.89 1565 |  Robert Morris
1982  Jessie Joaquim            =  -0.70      187  |   -0.94 2472 |   +0.24 1249 |   -9.72 2083 |  Akron
1983  Karson Martin             =  -0.70      238  |   +0.13 1389 |   -0.83 2448 |   -9.46 2062 |  Tennessee Tech
1984  Lilly Amor                =  -0.70      151  |   +1.23  500 |   -1.93 2958 |   +0.54 1390 |  San Diego
1985  Noelia Mourino            =  -0.71       95  |   -0.44 1942 |   -0.27 1868 |   +1.40 1302 |  San Francisco
1986  Jermesha Frierson         =  -0.71      165  |   -0.82 2368 |   +0.11 1414 |   -2.37 1596 |  Arkansas St.
1987  Vivian Onugha             =  -0.71      117  |   -0.76 2316 |   +0.05 1489 |  -10.98 2160 |  Fla. Atlantic
1988  Avani Tella               =  -0.71      104  |   -1.51 2825 |   +0.80  710 |   -4.52 1743 |  Mercer
1989  Daria Shishkina           =  -0.71      196  |   -0.26 1760 |   -0.45 2087 |   -4.53 1746 |  UAlbany
1990  Josefine Enander          =  -0.71       81  |   -0.69 2244 |   -0.02 1579 |  -18.13 2552 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Aaliyah Smith             =  -0.71      118  |   +0.10 1426 |   -0.81 2434 |  -17.93 2541 |  Northern Ariz.
1992  Aiyanna Culver            =  -0.72       63  |   -0.41 1922 |   -0.30 1915 |  -13.37 2279 |  ULM
1993  Rose Azmoudeh             =  -0.72      152  |   -0.05 1557 |   -0.67 2309 |   -5.48 1808 |  Boston U.
1994  Cam Ward                  =  -0.72      116  |   +0.01 1507 |   -0.73 2355 |  -10.73 2149 |  Jacksonville St.
1995  Tayla Barros              =  -0.72      119  |   -1.28 2710 |   +0.56  929 |  -16.30 2451 |  Troy
1996  Maria Messling            =  -0.72      112  |   -0.59 2132 |   -0.13 1694 |   -4.10 1716 |  Western Ill.
1997  Mylie Wilkison            =  -0.72       66  |   +0.36 1147 |   -1.08 2624 |   -6.52 1875 |  IU Indy
1998  Jayla Hearp               =  -0.72      123  |   -0.28 1774 |   -0.45 2084 |   -9.42 2059 |  East Carolina
1999  Da'Naya Ross              =  -0.72      169  |   +0.36 1146 |   -1.08 2629 |  -10.22 2125 |  Grambling
2000  Maria Serrano             =  -0.73       81  |   -0.42 1924 |   -0.31 1923 |  -22.03 2701 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Mimi Moon                 =  -0.73       75  |   -0.47 1977 |   -0.26 1857 |  -12.74 2244 |  Cal St. Fullerton
2002  Lilly Thomas              =  -0.73      155  |   +0.36 1140 |   -1.09 2642 |   -7.12 1916 |  Quinnipiac
2003  SAMIAH.PUCKETT            =  -0.73       76  |   -0.76 2315 |   +0.03 1515 |   -8.75 2018 |  South Carolina St.
2004  Nevaeh Scott              =  -0.73      152  |   -0.73 2278 |   -0.00 1557 |   -7.32 1931 |  ULM
2005  Bailey Tabeling           =  -0.73      128  |   -0.27 1764 |   -0.46 2101 |   -3.46 1662 |  Ohio
2006  Dora Kastl                =  -0.73       77  |   -0.79 2341 |   +0.06 1477 |   -2.07 1579 |  Yale
2007  Mya Kone                  =  -0.73      231  |   -0.96 2486 |   +0.23 1261 |   -6.24 1861 |  Middle Tenn.
2008  Rubi Gray                 =  -0.73      119  |   -0.23 1725 |   -0.51 2148 |   +1.32 1315 |  Fresno St.
2009  Emma Dasovich             =  -0.74      109  |   -0.39 1895 |   -0.35 1976 |  -19.17 2603 |  Northern Ariz.
2010  Caroline Mullins          =  -0.74       76  |   +0.38 1131 |   -1.12 2659 |  -18.48 2568 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Audrey Bhesania           =  -0.74       95  |   -0.49 2003 |   -0.25 1841 |   -9.56 2070 |  Saint Mary's (CA)
2012  Maggie Hartwig            =  -0.75       64  |   -0.16 1658 |   -0.59 2224 |   -6.91 1902 |  South Dakota St.
2013  Lisa Thompson             =  -0.75      142  |   -0.37 1871 |   -0.38 2003 |  -18.56 2575 |  Utah St.
2014  Colleena Bryant           =  -0.75      104  |   +1.32  460 |   -2.07 2984 |   -6.96 1906 |  Detroit Mercy
2015  Terren Coffil             =  -0.75      162  |   +0.31 1196 |   -1.06 2616 |  -10.10 2118 |  South Alabama
2016  Laila Abdurraqib          =  -0.75      139  |   +0.47 1036 |   -1.22 2724 |   -8.10 1983 |  New Mexico
2017  Jenna Van Schaik          =  -0.75       58  |   -0.55 2081 |   -0.20 1778 |   +3.12 1201 |  Illinois St.
2018  Otaifo Esenabhalu         =  -0.75      123  |   -0.32 1823 |   -0.43 2066 |   +4.65 1091 |  North Texas
2019  Janyah Bohanon            =  -0.76      209  |   +0.09 1435 |   -0.84 2465 |  -13.20 2268 |  Eastern Ill.
2020  Tatum Brown               =  -0.76      138  |   +0.28 1234 |   -1.04 2600 |   -7.85 1964 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Joi Johnson               =  -0.76       73  |   -0.04 1545 |   -0.72 2348 |  -19.29 2607 |  Jackson St.
2022  Lexi Carlsen              =  -0.76      127  |   +0.53  980 |   -1.29 2756 |   -8.16 1987 |  Drake
2023  Allison Clarke            =  -0.76      164  |   +1.09  588 |   -1.86 2940 |   +6.33  985 |  LMU (CA)
2024  Olivia Grgicevich Lassey  =  -0.76      173  |   -0.77 2322 |   +0.00 1545 |   -3.89 1702 |  Manhattan
2025  Kylee Hunt                =  -0.77      181  |   -1.71 2891 |   +0.94  587 |  -10.22 2124 |  ULM
2026  ALEX.CROUSE               =  -0.77       93  |   -0.50 2012 |   -0.27 1866 |  -15.60 2411 |  SFA
2027  Sadie Sin                 =  -0.77      138  |   -0.20 1699 |   -0.57 2208 |   -7.20 1920 |  UC San Diego
2028  Anna Habra                =  -0.77      149  |   -1.06 2556 |   +0.29 1198 |  -18.46 2566 |  Eastern Mich.
2029  Karolina Ulan             =  -0.77       71  |   -0.47 1984 |   -0.30 1911 |  -13.49 2282 |  Arizona
2030  Christina Liggio          =  -0.77      101  |   -0.44 1949 |   -0.33 1949 |   -7.99 1977 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Rosa Smith                =  -0.77       84  |   -0.38 1879 |   -0.39 2026 |  -10.60 2138 |  UC San Diego
2032  Maya Woodson              =  -0.77      127  |   -1.07 2569 |   +0.29 1189 |  -13.28 2276 |  Hampton
2033  Mikaylah Manley           =  -0.78       84  |   -0.18 1693 |   -0.59 2230 |   -6.69 1890 |  Louisiana
2034  Olivia Kulyk              =  -0.78      114  |   -0.55 2074 |   -0.23 1810 |  -10.81 2153 |  Fordham
2035  Lena Walz                 =  -0.78      192  |   -0.53 2059 |   -0.25 1837 |   -9.05 2036 |  Mercyhurst
2036  Eva Wilkerson             =  -0.78      152  |   -1.47 2801 |   +0.68  817 |   -7.55 1946 |  Towson
2037  Miya Giles-Jones          =  -0.78       86  |   -0.05 1554 |   -0.74 2362 |  -18.99 2597 |  Florida A&M
2038  Kaylen Reed               =  -0.79      185  |   -0.35 1847 |   -0.44 2076 |   -3.28 1653 |  Western Ill.
2039  Carly Sweazie             =  -0.79       82  |   -0.48 1988 |   -0.31 1922 |   -4.55 1749 |  NJIT
2040  Makayla Jackson           =  -0.79      191  |   -0.39 1901 |   -0.39 2025 |   -8.23 1993 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Alex Pirog                =  -0.79       90  |   -0.56 2095 |   -0.23 1813 |  -11.47 2184 |  Northern Colo.
2042  Ada Anamekwe              =  -0.79      178  |   -0.97 2492 |   +0.18 1322 |   -3.89 1703 |  Mercer
2043  Charlotte Abraham         =  -0.79      164  |   -0.40 1906 |   -0.39 2023 |   -9.79 2088 |  Washington St.
2044  Tiarna Chambers-Desmond   =  -0.79       95  |   -0.63 2187 |   -0.16 1723 |   -1.32 1523 |  UNC Greensboro
2045  Caydence Hadley           =  -0.79      214  |   +0.16 1352 |   -0.96 2549 |   -2.63 1609 |  Siena
2046  Sophia Dignadice          =  -0.79       91  |   +0.34 1158 |   -1.14 2672 |  -12.35 2227 |  CSUN
2047  Sophia Loden              =  -0.79      139  |   -0.42 1928 |   -0.37 1994 |  -11.74 2202 |  Southern Ind.
2048  Aeris Macon               =  -0.79      101  |   -0.44 1946 |   -0.35 1982 |   -9.76 2086 |  Grambling
2049  Neso Anisiobi             =  -0.80      141  |   +0.26 1258 |   -1.05 2609 |  -11.64 2193 |  Little Rock
2050  Riley Milausnic           =  -0.80       60  |   -0.61 2161 |   -0.18 1752 |  -19.11 2600 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Valencia Fontenelle-Posso =  -0.80      198  |   -0.05 1565 |   -0.75 2368 |  -16.39 2458 |  McNeese
2052  Sarah Baker               =  -0.80       95  |   -0.36 1860 |   -0.44 2080 |   -3.86 1695 |  Youngstown St.
2053  Ava Locklear              =  -0.80      203  |   -0.86 2401 |   +0.06 1479 |   +1.28 1319 |  NJIT
2054  Naiya Carney              =  -0.80       96  |   -1.16 2634 |   +0.36 1106 |  -22.72 2730 |  A&M-Corpus Christi
2055  Maddie Fitzpatrick        =  -0.80      243  |   -0.42 1926 |   -0.38 2012 |   -4.18 1720 |  Maine
2056  Kayla Stidham             =  -0.80       88  |   -0.48 1994 |   -0.32 1936 |   +2.87 1213 |  Bowling Green
2057  Payton Muma               =  -0.81      118  |   -0.07 1589 |   -0.73 2360 |  -13.85 2310 |  Wyoming
2058  Kayte-Madison Bjornstad   =  -0.81      149  |   -0.21 1706 |   -0.60 2234 |  -17.58 2520 |  Samford
2059  Mame Kane                 =  -0.81      110  |   -1.01 2517 |   +0.20 1301 |  -29.42 2886 |  Texas Southern
2060  Unique Horton             =  -0.81      141  |   -0.55 2079 |   -0.26 1855 |   -6.50 1873 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Ineivi Plata              =  -0.81      188  |   -0.51 2021 |   -0.31 1920 |  -15.87 2429 |  Saint Peter's
2062  Cora Olsen                =  -0.81      147  |   -0.92 2462 |   +0.11 1421 |   -6.41 1867 |  Omaha
2063  Dylande Innocent          =  -0.81       89  |   +0.34 1155 |   -1.16 2691 |  -17.50 2514 |  Presbyterian
2064  Abigail Holtman           =  -0.82      180  |   -0.67 2218 |   -0.15 1715 |   -4.30 1728 |  Mercer
2065  Lexi Sepulveda            =  -0.82      116  |   -1.11 2596 |   +0.29 1192 |   -9.82 2091 |  Southern Ind.
2066  Ana Zesati                =  -0.82      105  |   -0.63 2186 |   -0.19 1760 |   -4.98 1776 |  Manhattan
2067  Akilah Shelton            =  -0.82      160  |   -1.32 2733 |   +0.50  987 |   -7.02 1910 |  Bethune-Cookman
2068  Jenna Cook                =  -0.82       81  |   -0.59 2134 |   -0.23 1806 |  -14.29 2337 |  Central Ark.
2069  Felicia Jacobs            =  -0.82      108  |   -1.44 2790 |   +0.62  873 |  -10.24 2126 |  Hofstra
2070  Elyse MacDonough          =  -0.82      134  |   -0.21 1709 |   -0.61 2247 |   -0.90 1492 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Alex Covill               =  -0.82      135  |   -0.63 2188 |   -0.19 1758 |  -12.09 2216 |  Washington St.
2072  Kyaija Stewart            =  -0.82       84  |   -0.63 2184 |   -0.20 1768 |  -15.97 2436 |  Presbyterian
2073  Catalina Roco             =  -0.83       66  |   -0.99 2503 |   +0.16 1340 |  -18.91 2594 |  Utah St.
2074  Voldie Basana             =  -0.83       87  |   -1.42 2787 |   +0.60  897 |   -5.69 1822 |  Providence
2075  Teagan Erickson           =  -0.83       64  |   -0.14 1640 |   -0.69 2321 |  -16.91 2481 |  Montana St.
2076  Millie Perry              =  -0.83       67  |   -0.27 1766 |   -0.56 2196 |  -13.28 2274 |  Rider
2077  Ella Mahaffey             =  -0.83      131  |   -0.76 2314 |   -0.07 1632 |   -9.39 2055 |  Colgate
2078  Asianae Nicholson         =  -0.83      116  |   -0.33 1832 |   -0.50 2133 |  -18.50 2570 |  Alabama A&M
2079  Angela Le Faou            =  -0.83      118  |   -0.02 1532 |   -0.81 2428 |  -11.15 2166 |  Loyola Chicago
2080  Olivia Tredrea            =  -0.83       72  |   -0.01 1519 |   -0.83 2444 |  -15.68 2416 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Demya Porter              =  -0.83       95  |   -0.48 1987 |   -0.36 1987 |  -24.73 2785 |  Southern U.
2082  Avery Waddington          =  -0.84      131  |   +0.32 1190 |   -1.15 2688 |  -17.46 2512 |  Montana
2083  Bella Edwards             =  -0.84       69  |   +0.04 1485 |   -0.88 2485 |  -12.77 2245 |  Kansas City
2084  Catherine Gilwee          =  -0.84      254  |   +1.45  405 |   -2.29 3011 |   -1.76 1555 |  Vermont
2085  Ema Rychtecka             =  -0.84      134  |   +0.64  887 |   -1.48 2836 |  -10.42 2132 |  Delaware
2086  Noelle Anthon             =  -0.84       72  |   -0.89 2430 |   +0.05 1481 |   -0.15 1439 |  Marquette
2087  Gina Nikola Pirjak        =  -0.84      123  |   -1.07 2566 |   +0.22 1266 |   +8.15  871 |  Tulsa
2088  Liv Yergensen             =  -0.84       83  |   -1.10 2586 |   +0.26 1225 |  -15.58 2409 |  Pacific
2089  Ny'Keria Flowers          =  -0.84       65  |   -0.34 1841 |   -0.50 2143 |  -18.45 2564 |  Alabama St.
2090  Alex Brown                =  -0.84       81  |   -0.66 2207 |   -0.18 1754 |   -0.27 1446 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Talia Harris              =  -0.85      146  |   -0.51 2018 |   -0.34 1974 |   -9.18 2044 |  Kent St.
2092  Autumn Simon              =  -0.85      115  |   -1.12 2606 |   +0.27 1213 |  -22.78 2732 |  Delaware St.
2093  Kamryn Corporan           =  -0.85      138  |   -0.23 1730 |   -0.62 2256 |   -9.39 2054 |  Jacksonville St.
2094  Kiyah Lewis               =  -0.85       64  |   -0.45 1959 |   -0.40 2031 |   -9.98 2104 |  Ga. Southern
2095  Laia Izquierdo Altimira   =  -0.85      114  |   -1.34 2741 |   +0.49  996 |   -5.33 1796 |  Manhattan
2096  Eva Love                  =  -0.85      108  |   -0.71 2263 |   -0.15 1712 |   -0.90 1493 |  Air Force
2097  Morgan Borgstadt          =  -0.85      165  |   -1.56 2850 |   +0.71  797 |  -13.25 2271 |  UIW
2098  Mariah Knight             =  -0.85       62  |   -0.41 1912 |   -0.45 2086 |  -13.59 2294 |  Georgia St.
2099  Jordan Meulemans          =  -0.86      206  |   +0.99  646 |   -1.84 2931 |   -1.37 1526 |  Marquette
2100  Annsley Trivette          =  -0.86       62  |   -0.29 1792 |   -0.56 2198 |   +3.51 1177 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Claire Gregwer            =  -0.86      202  |   -0.53 2057 |   -0.32 1940 |   -5.93 1844 |  Purdue Fort Wayne
2102  Kamora Morgan             =  -0.86      182  |   +0.00 1511 |   -0.86 2480 |  -14.93 2369 |  Morehead St.
2103  Kaylee King               =  -0.86       62  |   -0.11 1622 |   -0.75 2369 |  -17.99 2543 |  Akron
2104  Maya Summerville          =  -0.86       89  |   -1.04 2544 |   +0.18 1319 |   -7.91 1968 |  Northeastern
2105  Mya Nicholson             =  -0.86      116  |   -0.95 2480 |   +0.09 1439 |  -14.03 2321 |  UNI
2106  Jade Clack                =  -0.87      159  |   -0.57 2109 |   -0.30 1902 |   +8.30  858 |  Tulsa
2107  Evelini Smith             =  -0.87      114  |   +0.91  690 |   -1.78 2911 |   -3.61 1670 |  Oregon St.
2108  Shakirah Edwards          =  -0.87      171  |   -1.35 2752 |   +0.48 1007 |  -14.95 2371 |  Troy
2109  Ashantay Noble            =  -0.87       81  |   -0.92 2460 |   +0.05 1484 |  -24.26 2776 |  Queens (NC)
2110  Morgan Sieper             =  -0.87      170  |   -0.16 1661 |   -0.71 2336 |  -11.76 2204 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Giselle Eke               =  -0.87       84  |   +0.49 1022 |   -1.36 2786 |  -15.66 2415 |  West Florida
2112  Cristina Sánchez Cerqueir =  -0.87      139  |   -0.67 2224 |   -0.20 1779 |  -16.86 2477 |  San Jose St.
2113  Va'Nyah Otey              =  -0.87      137  |   -0.29 1787 |   -0.58 2222 |  -11.67 2197 |  Central Conn. St.
2114  Mirembe Twehamye Montanan =  -0.88      159  |   +0.34 1162 |   -1.22 2723 |  -17.55 2518 |  Utah St.
2115  Azailah Funches           =  -0.88       59  |   -0.87 2413 |   -0.01 1559 |  -21.89 2694 |  Oral Roberts
2116  Mia Hammonds              =  -0.88      144  |   -0.33 1826 |   -0.55 2192 |   -3.38 1658 |  UTSA
2117  Mia Davis                 =  -0.88      199  |   -0.12 1631 |   -0.76 2376 |   -6.41 1868 |  Old Dominion
2118  Anyra Wilson              =  -0.88      225  |   -1.05 2552 |   +0.16 1336 |   -7.73 1958 |  Nicholls
2119  Ellery Minch              =  -0.88       61  |   -0.50 2016 |   -0.38 2007 |  -14.66 2353 |  Western Ky.
2120  Sanyiah Littlejohn        =  -0.89      113  |   +0.62  901 |   -1.51 2846 |  -12.03 2214 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Nora Ezike                =  -0.89      209  |   +0.01 1506 |   -0.90 2502 |   -7.73 1957 |  Stanford
2122  Laura Molnárová           =  -0.89      106  |   +0.35 1152 |   -1.24 2737 |  -20.98 2663 |  LIU
2123  Myah Hazelton             =  -0.89       99  |   -1.65 2876 |   +0.75  753 |   +8.30  859 |  Rice
2124  Ema Karim                 =  -0.90      118  |   +0.02 1500 |   -0.91 2516 |   -9.28 2046 |  Hofstra
2125  Stephany Goncalves        =  -0.90      138  |   -0.61 2166 |   -0.28 1889 |  -14.07 2322 |  Tarleton St.
2126  Hailey Smith              =  -0.90       86  |   -0.65 2199 |   -0.25 1839 |  -11.54 2186 |  IU Indy
2127  Zahara Bishop             =  -0.90       66  |   +0.19 1321 |   -1.09 2633 |   -0.44 1457 |  Auburn
2128  Wilma Tuomi               =  -0.90      141  |   -1.05 2553 |   +0.15 1364 |   -6.57 1880 |  Iona
2129  Victoria Rivera           =  -0.90      167  |   -0.94 2469 |   +0.03 1510 |  -13.92 2312 |  Pacific
2130  Da'Brya Clark             =  -0.90      115  |   -0.06 1570 |   -0.84 2463 |   -5.71 1825 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Milly Sharp               =  -0.90       95  |   +0.29 1219 |   -1.19 2709 |   +0.42 1395 |  Boise St.
2132  Camille Wiley             =  -0.90      117  |   -1.23 2682 |   +0.33 1143 |  -24.33 2777 |  LIU
2133  Aikaterini Sotiria Yfanto =  -0.90       61  |   -0.57 2105 |   -0.34 1963 |  -17.03 2486 |  Georgia St.
2134  Jessica Borders           =  -0.91       72  |   -0.07 1585 |   -0.84 2461 |  -19.48 2618 |  UTRGV
2135  Elana Weisman             =  -0.91      218  |   -0.05 1566 |   -0.86 2476 |   -0.17 1441 |  Bucknell
2136  Malvina Haziri            =  -0.91       91  |   -0.50 2007 |   -0.41 2049 |  -13.54 2289 |  Washington St.
2137  Lucia Navarro             =  -0.91       98  |   -0.65 2202 |   -0.26 1858 |  -16.87 2478 |  Tarleton St.
2138  Dianna Blake              =  -0.91       96  |   -1.09 2580 |   +0.17 1325 |  -28.02 2858 |  N.C. Central
2139  Sophia Pearl              =  -0.92      151  |   +0.14 1374 |   -1.06 2617 |   -0.21 1445 |  Furman
2140  Laura Ring                =  -0.92      137  |   -0.20 1702 |   -0.71 2339 |   -4.81 1762 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Mia Gestosani             =  -0.92      224  |   -1.60 2861 |   +0.68  818 |   +1.60 1288 |  NJIT
2142  Kylie Morris              =  -0.92      117  |   -0.70 2256 |   -0.22 1802 |  -15.17 2385 |  LIU
2143  Zyriah Price              =  -0.92       97  |   -0.44 1940 |   -0.48 2119 |   -9.71 2081 |  Hawaii
2144  Parris Parham             =  -0.92      175  |   -0.43 1934 |   -0.49 2128 |   -1.09 1504 |  West Ga.
2145  Stephanie Utomi           =  -0.92      134  |   -0.53 2053 |   -0.39 2019 |   -9.90 2097 |  Detroit Mercy
2146  Sofia Moschen             =  -0.92       71  |   -1.07 2565 |   +0.14 1370 |  -21.60 2687 |  Stetson
2147  Ashley Chea               =  -0.92      240  |   -0.11 1625 |   -0.81 2430 |   -0.47 1463 |  Princeton
2148  Alli Harness              =  -0.93       84  |   -0.84 2382 |   -0.09 1654 |   -4.06 1714 |  Western Mich.
2149  Samari Taylor             =  -0.93      140  |   -0.67 2226 |   -0.26 1846 |  -14.21 2331 |  Coppin St.
2150  Kailani Lindsey           =  -0.93      139  |   -0.44 1947 |   -0.49 2127 |   +0.96 1360 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Justine Henry             =  -0.93      218  |   +0.58  934 |   -1.51 2845 |   -8.59 2007 |  Marist
2152  Arlisha Boston            =  -0.93       87  |   -0.81 2363 |   -0.12 1683 |  -16.15 2445 |  Hampton
2153  Arissa Jenkins            =  -0.93       75  |   -0.18 1692 |   -0.75 2371 |  -13.89 2311 |  Kennesaw St.
2154  Ongolea Afu               =  -0.94       86  |   -0.33 1834 |   -0.60 2238 |   -4.98 1777 |  West Ga.
2155  Layla Gold                =  -0.94      138  |   -0.64 2189 |   -0.30 1909 |  -16.82 2475 |  Oakland
2156  Kayanna Cox               =  -0.94      142  |   +0.06 1466 |   -1.00 2577 |  -13.58 2292 |  UIW
2157  Catie Klemm               =  -0.94       70  |   -0.60 2142 |   -0.34 1960 |  -14.85 2366 |  Marist
2158  Savannah Curry            =  -0.94      123  |   -0.64 2190 |   -0.30 1907 |   -0.56 1468 |  South Fla.
2159  Norah Clark               =  -0.94      195  |   -1.35 2751 |   +0.41 1064 |  -13.12 2262 |  Wyoming
2160  Jaeda Wilson              =  -0.94      139  |   -0.63 2185 |   -0.32 1931 |   -5.06 1784 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Zia-Daye Anderson         =  -0.95      155  |   +0.46 1047 |   -1.40 2810 |   +2.08 1257 |  Boise St.
2162  Anna McCarn               =  -0.95      121  |   -1.30 2724 |   +0.36 1114 |  -15.59 2410 |  Lindenwood
2163  Anilys Rolon              =  -0.95      133  |   -0.61 2153 |   -0.34 1969 |   -8.26 1995 |  Col. of Charleston
2164  Tamara Ortiz              =  -0.95       69  |   -0.30 1804 |   -0.65 2286 |  -17.23 2496 |  Southern Ind.
2165  Isa Grant                 =  -0.95      100  |   +0.95  670 |   -1.90 2950 |  -10.90 2158 |  Navy
2166  KK Brodie                 =  -0.95      171  |   -0.78 2328 |   -0.17 1740 |  -16.82 2476 |  Belmont
2167  Tracey Bershers           =  -0.95      111  |   -0.56 2090 |   -0.40 2030 |  -11.04 2162 |  Kennesaw St.
2168  Amiyah Ferguson           =  -0.96      114  |   -1.06 2563 |   +0.11 1422 |   -5.62 1817 |  Bethune-Cookman
2169  Savannah Davis            =  -0.96      213  |   +0.61  911 |   -1.57 2859 |  -11.24 2172 |  Tennessee Tech
2170  Mylee Stiefel             =  -0.96       75  |   -1.47 2804 |   +0.51  976 |  -10.29 2127 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Quinn Boettinger          =  -0.96      108  |   -0.56 2100 |   -0.40 2034 |  -10.76 2150 |  Navy
2172  Asia Wilson               =  -0.96      218  |   -0.53 2043 |   -0.43 2068 |   -5.59 1815 |  Buffalo
2173  Angel Jones               =  -0.96      135  |   -1.15 2631 |   +0.19 1303 |  -10.11 2119 |  Hofstra
2174  Princess Moody            =  -0.96      200  |   -1.66 2878 |   +0.69  811 |   -3.26 1650 |  Providence
2175  Nuria Ausaverri           =  -0.96      103  |   -0.05 1564 |   -0.91 2518 |   -0.70 1480 |  Boston College
2176  Isis Johnson-Musah        =  -0.97       89  |   -0.66 2205 |   -0.31 1925 |   -8.62 2008 |  Charlotte
2177  Danijela Kujovic          =  -0.97       82  |   -0.22 1718 |   -0.75 2370 |  -17.60 2521 |  Long Beach St.
2178  Mariah Cross              =  -0.97      129  |   -0.20 1697 |   -0.78 2389 |   -2.48 1603 |  Temple
2179  Kennedy Herrig            =  -0.97       69  |   -0.51 2022 |   -0.47 2105 |   -9.86 2094 |  Western Ill.
2180  Jada Cook                 =  -0.97      105  |   +0.08 1442 |   -1.06 2613 |   -2.24 1585 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Kyla Hayes                =  -0.97      120  |   +0.12 1398 |   -1.10 2648 |   -3.02 1640 |  St. Bonaventure
2182  Teyahna Bond              =  -0.98      121  |   -0.21 1708 |   -0.77 2381 |  -13.54 2290 |  Hawaii
2183  Alena Cofield             =  -0.98       98  |   -0.60 2143 |   -0.38 2002 |   -9.60 2072 |  Rider
2184  Maren Schmotzer           =  -0.98      139  |   -1.02 2531 |   +0.05 1493 |  -13.25 2270 |  UNI
2185  Savannah Robinson-Holmes  =  -0.98      123  |   -1.12 2608 |   +0.14 1375 |   -1.18 1511 |  UNC Greensboro
2186  Britiya Curtis            =  -0.99      232  |   -1.03 2537 |   +0.04 1495 |   -8.04 1979 |  Nicholls
2187  Caitlyn Jones             =  -0.99      304  |   +0.08 1439 |   -1.07 2618 |   +3.38 1187 |  UCF
2188  Kiera Neal                =  -0.99       86  |   -1.13 2616 |   +0.14 1373 |  -10.09 2116 |  Bethune-Cookman
2189  Chloe Chard Peloquin      =  -0.99      113  |   -1.05 2551 |   +0.06 1475 |  -20.18 2632 |  UT Martin
2190  Meg Lucas                 =  -0.99      248  |   -0.09 1608 |   -0.90 2510 |   -5.88 1839 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Erin Edmonds              =  -0.99      158  |   -0.39 1887 |   -0.61 2243 |   +1.24 1326 |  New Hampshire
2192  Hayden Kaut               =  -0.99       59  |   +0.06 1470 |   -1.05 2608 |  -21.72 2690 |  Montana
2193  Faye Williams             =  -0.99      124  |   -0.89 2428 |   -0.10 1667 |  -18.00 2545 |  Southeast Mo. St.
2194  My'Asia Young             =  -1.00       76  |   -0.24 1737 |   -0.75 2372 |   -1.51 1541 |  Western Caro.
2195  Kelian Cedano             =  -1.00      106  |   -0.09 1612 |   -0.91 2512 |  -12.58 2240 |  Hofstra
2196  Gentry Baldwin            =  -1.00      246  |   -0.03 1533 |   -0.97 2559 |  -15.46 2402 |  Oral Roberts
2197  Kearra Jones              =  -1.00      124  |   -0.91 2451 |   -0.09 1653 |   -7.21 1923 |  Howard
2198  Dani Guedet               =  -1.00      107  |   -0.02 1527 |   -0.98 2570 |  -15.78 2422 |  Valparaiso
2199  Talia Kemp                =  -1.01      166  |   -0.22 1722 |   -0.79 2400 |  -12.58 2239 |  Little Rock
2200  Lea Bartelme              =  -1.01       81  |   -0.60 2139 |   -0.42 2050 |   +4.53 1103 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Jayda Queeley             =  -1.01       81  |   -0.39 1889 |   -0.62 2263 |   -2.15 1583 |  San Francisco
2202  Drew Alexander            =  -1.01       78  |   -0.44 1952 |   -0.57 2204 |  -22.20 2706 |  N.C. A&T
2203  Laryn Scott               =  -1.02      175  |   -0.60 2141 |   -0.42 2055 |   -6.94 1903 |  Nicholls
2204  Damara Allen              =  -1.02      134  |   -0.58 2118 |   -0.44 2074 |   -5.39 1801 |  UTSA
2205  Ashanti Dias              =  -1.02       88  |   -1.02 2525 |   +0.00 1549 |  -18.55 2573 |  Long Beach St.
2206  Kailee Beaudion-Foliaki   =  -1.02      137  |   -0.37 1868 |   -0.65 2291 |   -5.56 1812 |  Northeastern
2207  Mariyah Brown             =  -1.02       63  |   -0.03 1539 |   -0.99 2575 |  -17.76 2534 |  Jacksonville
2208  Summer Faleafa            =  -1.03      139  |   -1.11 2595 |   +0.08 1452 |  -10.61 2139 |  ULM
2209  Kennedy Holman            =  -1.03       64  |   -1.19 2652 |   +0.16 1337 |   -0.45 1458 |  Oregon
2210  Lilli Barnes              =  -1.03      189  |   +0.33 1180 |   -1.36 2787 |  -14.57 2347 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Alexis Davis              =  -1.03      111  |   -1.87 2921 |   +0.84  660 |   -9.58 2071 |  Norfolk St.
2212  Kayla Hopson              =  -1.03      161  |   -0.57 2106 |   -0.47 2106 |   -7.61 1950 |  Quinnipiac
2213  Madison Ayers             =  -1.03      174  |   +0.34 1157 |   -1.38 2796 |  -14.27 2333 |  Southeast Mo. St.
2214  Jasmine Fearne            =  -1.03      102  |   +0.33 1179 |   -1.36 2789 |  -16.04 2440 |  Wright St.
2215  Anistan Leu               =  -1.04       73  |   -0.46 1966 |   -0.58 2216 |  -11.24 2175 |  Omaha
2216  Lili Harrison             =  -1.04       72  |   -1.19 2646 |   +0.15 1356 |  -13.94 2317 |  Wichita St.
2217  Violet McNece             =  -1.04      225  |   -1.62 2867 |   +0.58  909 |  -12.19 2219 |  Lindenwood
2218  Sara Barhoum              =  -1.04      128  |   +0.12 1403 |   -1.16 2692 |  -11.60 2190 |  Portland St.
2219  Avril Smith               =  -1.04      125  |   +0.37 1136 |   -1.41 2813 |   -9.31 2050 |  Omaha
2220  Whitney Hart              =  -1.05      103  |   -0.29 1791 |   -0.75 2373 |   -2.13 1582 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Laura Frances Willis      =  -1.05      113  |   -0.27 1770 |   -0.78 2388 |  -20.38 2640 |  A&M-Corpus Christi
2222  Indya Davis               =  -1.05      161  |   -1.25 2688 |   +0.20 1300 |  -24.88 2789 |  Central Mich.
2223  Frances Ulysse            =  -1.05      153  |   +0.81  763 |   -1.86 2941 |   -9.67 2078 |  Delaware
2224  Kayla Lee                 =  -1.05       79  |   -0.82 2369 |   -0.23 1814 |  -14.14 2327 |  Bethune-Cookman
2225  Megan Campbell            =  -1.05       87  |   +0.26 1256 |   -1.31 2771 |  -15.22 2389 |  Wright St.
2226  Ana Oliveira Dias         =  -1.06      100  |   +0.34 1165 |   -1.40 2808 |  -10.42 2134 |  Georgia St.
2227  Arynn Finley              =  -1.06      145  |   -1.58 2854 |   +0.52  970 |   -8.82 2025 |  Arizona
2228  Kaila Francis             =  -1.06      123  |   -1.13 2613 |   +0.07 1464 |  -11.64 2194 |  Colgate
2229  Sydney Pettis             =  -1.06       79  |   -0.95 2482 |   -0.11 1672 |  -34.34 2958 |  Texas Southern
2230  Sana'a Garrett            =  -1.06      131  |   -0.87 2414 |   -0.19 1756 |  -11.21 2171 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Emma Bryant               =  -1.06       96  |   -1.99 2946 |   +0.93  597 |   -7.76 1961 |  Idaho St.
2232  Angelina Nice             =  -1.06      157  |   -0.55 2077 |   -0.51 2154 |  -13.73 2302 |  Radford
2233  Hailee Brennen            =  -1.06       60  |   -0.54 2060 |   -0.53 2167 |   -9.76 2087 |  IU Indy
2234  Payton Dunbar             =  -1.07      128  |   -0.18 1690 |   -0.88 2493 |   -4.89 1769 |  Providence
2235  Zoe Richardson            =  -1.07       78  |   -1.03 2536 |   -0.04 1593 |  -14.15 2328 |  USC Upstate
2236  Tessa Engelman            =  -1.07       60  |   -0.16 1665 |   -0.91 2513 |  -26.65 2832 |  Houston Christian
2237  Jacei Denley              =  -1.07      170  |   -0.73 2288 |   -0.34 1967 |  -17.23 2495 |  Lamar University
2238  Kitali Youmans            =  -1.07      110  |   -0.69 2246 |   -0.38 2011 |  -15.34 2395 |  Chicago St.
2239  Morane Dossou             =  -1.07      152  |   +0.62  898 |   -1.70 2891 |   -5.79 1834 |  UT Arlington
2240  PATIENCE JOHN             =  -1.07       64  |   -0.35 1849 |   -0.72 2352 |  -28.69 2864 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Aysia Hinton              =  -1.07       87  |   -0.76 2320 |   -0.31 1921 |  -27.98 2857 |  N.C. Central
2242  Precious Omoshola         =  -1.07       96  |   -0.75 2313 |   -0.32 1935 |  -10.30 2128 |  Fordham
2243  Jazlyn Powell             =  -1.08       70  |   -0.70 2252 |   -0.38 2010 |  -20.80 2656 |  Lindenwood
2244  Madison Ohm               =  -1.08      200  |   -0.27 1769 |   -0.81 2427 |   -8.72 2017 |  Marist
2245  Meegan Fahy               =  -1.08      126  |   -0.91 2442 |   -0.18 1745 |   -8.67 2012 |  Purdue Fort Wayne
2246  Shyla Montgomery          =  -1.08      205  |   -1.74 2894 |   +0.66  840 |   -5.28 1791 |  UAlbany
2247  Liana Salamone            =  -1.09      203  |   -0.73 2290 |   -0.35 1977 |   -9.72 2082 |  Central Conn. St.
2248  Hannah Griffin            =  -1.09      220  |   +0.06 1471 |   -1.14 2678 |   -8.17 1988 |  Holy Cross
2249  Frances Anyakudo          =  -1.09       74  |   -1.00 2515 |   -0.08 1644 |  -27.92 2856 |  Alcorn
2250  Riley Stack               =  -1.09      189  |   +1.22  508 |   -2.30 3013 |   -7.60 1949 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ify Nwaobi                =  -1.09       95  |   -0.85 2394 |   -0.24 1829 |  -10.42 2131 |  Liberty
2252  Kaylea Lacey              =  -1.09      166  |   -0.35 1851 |   -0.74 2365 |   -9.98 2106 |  Wichita St.
2253  Kendall Eddy              =  -1.10      215  |   -0.55 2075 |   -0.55 2188 |   -7.92 1970 |  Holy Cross
2254  Kelsey Langston           =  -1.10      141  |   -0.71 2265 |   -0.39 2022 |  -11.63 2191 |  Cornell
2255  Kat Righeimer             =  -1.10       91  |   +1.22  506 |   -2.32 3015 |   -5.45 1807 |  Northwestern
2256  Tkiyah Nelson             =  -1.10      188  |   -0.47 1985 |   -0.63 2268 |   -2.68 1614 |  Southern Ill.
2257  Zoe Guice                 =  -1.10      223  |   -0.40 1909 |   -0.70 2330 |  -17.86 2538 |  Eastern Mich.
2258  Breayah Jefferson         =  -1.10      108  |   -0.22 1723 |   -0.88 2491 |  -22.14 2705 |  Morehead St.
2259  Sofia Vitucci             =  -1.10      174  |   +0.81  764 |   -1.91 2953 |   -9.65 2076 |  Canisius
2260  Jadyn Fife                =  -1.11      117  |   -0.27 1768 |   -0.84 2459 |  -11.43 2183 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  N'na Konate               =  -1.11       95  |   -0.53 2050 |   -0.58 2212 |   -7.26 1926 |  George Washington
2262  Savannah Rowland          =  -1.11       94  |   -0.79 2337 |   -0.33 1944 |  -26.91 2835 |  Bellarmine
2263  Delaney Cooper            =  -1.11       65  |   -1.11 2592 |   -0.01 1561 |  -17.75 2532 |  Coppin St.
2264  Finley Kennedy            =  -1.11      192  |   -0.32 1818 |   -0.80 2410 |  -12.10 2217 |  West Florida
2265  Leila Nunez               =  -1.12      233  |   -0.74 2295 |   -0.38 2004 |  -14.90 2368 |  LIU
2266  Audrey Chen               =  -1.12      146  |   -0.62 2171 |   -0.50 2142 |   -9.02 2032 |  Cornell
2267  Samari Bankhead           =  -1.12      102  |   +0.27 1241 |   -1.39 2806 |   -7.18 1918 |  Seton Hall
2268  Carla Ramirez             =  -1.12      173  |   -0.68 2237 |   -0.44 2071 |  -14.47 2342 |  New Haven
2269  Colleen Phiri             =  -1.12      198  |   -1.28 2709 |   +0.16 1349 |   -8.20 1991 |  Holy Cross
2270  Brooklyn Fely             =  -1.13      111  |   -0.52 2039 |   -0.60 2239 |   -9.50 2064 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Mia Gaines                =  -1.13       61  |   -0.79 2342 |   -0.34 1959 |  -14.90 2367 |  Southern Ill.
2272  Nikola Zdenkova           =  -1.13       89  |   -0.50 2017 |   -0.62 2261 |  -18.89 2592 |  Saint Peter's
2273  Brooklyn Vaughn           =  -1.13      177  |   -0.10 1616 |   -1.03 2593 |  -10.17 2122 |  Loyola Chicago
2274  Mya Zaccagnini            =  -1.13       89  |   +0.73  817 |   -1.87 2943 |  -19.34 2610 |  Iona
2275  Jada Graves               =  -1.13      117  |   -1.69 2888 |   +0.56  931 |  -18.59 2579 |  Lamar University
2276  Maja Rohkohl              =  -1.14       75  |   -0.52 2033 |   -0.62 2262 |   -4.75 1759 |  Duquesne
2277  Lexi Primus               =  -1.14      143  |   +0.04 1484 |   -1.18 2698 |  -14.35 2338 |  Lipscomb
2278  Mecca Alexander           =  -1.14       72  |   +0.04 1487 |   -1.18 2699 |  -28.53 2862 |  Cal Poly
2279  Briana Rivera             =  -1.14      193  |   -0.73 2281 |   -0.41 2047 |  -16.99 2484 |  Samford
2280  Takaya Walters-Norman     =  -1.14       65  |   -0.57 2113 |   -0.57 2201 |  -24.01 2766 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Lucia Moreno              =  -1.14       79  |   -0.82 2366 |   -0.33 1946 |  -19.87 2626 |  UC Riverside
2282  Dekyra Mitchell           =  -1.14       98  |   -0.26 1749 |   -0.89 2499 |  -25.00 2791 |  Alcorn
2283  Emily VanTimmeren         =  -1.15      110  |   -0.98 2498 |   -0.17 1732 |   -4.89 1767 |  Western Mich.
2284  Amijah Price              =  -1.15      137  |   -0.54 2067 |   -0.61 2248 |   -5.71 1823 |  Louisiana
2285  Kylie Marshall            =  -1.15      120  |   -1.18 2640 |   +0.03 1521 |   +1.71 1280 |  Southern Miss.
2286  Payton Miller             =  -1.16      176  |   -0.67 2222 |   -0.48 2121 |  -16.48 2462 |  Northwestern St.
2287  Desi Taylor               =  -1.16      122  |   -1.09 2579 |   -0.07 1629 |  -25.12 2795 |  UMES
2288  Bailey Hape               =  -1.16       79  |   -0.84 2389 |   -0.32 1933 |  -24.53 2780 |  Samford
2289  Anna Hamilton             =  -1.16      106  |   -0.36 1859 |   -0.81 2424 |  -22.32 2712 |  Northern Ky.
2290  Denika Lightbourne        =  -1.16      173  |   -0.94 2474 |   -0.22 1801 |   -9.10 2038 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Chloe Parker              =  -1.17       65  |   -0.68 2233 |   -0.49 2126 |   -8.78 2020 |  Air Force
2292  McKenna Johnson           =  -1.17       70  |   -1.22 2667 |   +0.05 1490 |  -16.56 2463 |  North Dakota St.
2293  Mia Galbraith             =  -1.17       93  |   -0.98 2500 |   -0.18 1755 |  -12.51 2233 |  Northern Colo.
2294  Leyla Minor               =  -1.17      132  |   -1.04 2547 |   -0.13 1689 |   -0.15 1438 |  UNC Greensboro
2295  Dariasia Pitts            =  -1.17      140  |   -1.91 2929 |   +0.74  767 |  -13.93 2315 |  UNC Asheville
2296  Lara Langermann           =  -1.18      226  |   -1.13 2614 |   -0.05 1600 |   -5.74 1827 |  UAlbany
2297  Tiana Thompson            =  -1.18      190  |   -0.38 1876 |   -0.80 2413 |   -8.68 2015 |  La Salle
2298  Sravya Janapati           =  -1.18      135  |   -0.52 2042 |   -0.65 2293 |   -7.21 1922 |  Brown
2299  Oralye Kiefer             =  -1.18      139  |   -1.11 2601 |   -0.07 1626 |  -14.19 2330 |  Sacred Heart
2300  Haylie Lamonde            =  -1.18       61  |   -0.39 1899 |   -0.79 2402 |  -17.80 2537 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Elizabeth Archer          =  -1.18       86  |   +0.12 1397 |   -1.31 2762 |  -15.42 2401 |  American
2302  Emma Kirby                =  -1.18      145  |   -1.27 2704 |   +0.09 1435 |  -15.26 2390 |  Sacred Heart
2303  Rylie Beers               =  -1.19      105  |   -1.24 2686 |   +0.06 1476 |  -18.58 2578 |  Belmont
2304  Madison Bob               =  -1.19      169  |   -0.30 1802 |   -0.89 2494 |   -3.95 1705 |  George Mason
2305  Kendall Scott             =  -1.19      118  |   -0.62 2172 |   -0.57 2211 |  -19.08 2599 |  Delaware
2306  MELONEY.THAMES            =  -1.19      111  |   -0.04 1547 |   -1.15 2687 |   +1.49 1295 |  Southern Miss.
2307  Naomi Wilson              =  -1.19       95  |   -2.01 2955 |   +0.82  676 |  -26.01 2814 |  Merrimack
2308  Sara Menendez             =  -1.19       61  |   -0.66 2206 |   -0.54 2174 |  -16.63 2467 |  Gardner-Webb
2309  Keshia Vitalicio          =  -1.19       85  |   -0.92 2465 |   -0.27 1872 |   -9.97 2101 |  Lehigh
2310  Rachel Griffin            =  -1.19       99  |   -1.28 2708 |   +0.09 1440 |  -22.23 2709 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Katie Criswell            =  -1.19      171  |   -0.53 2046 |   -0.66 2302 |  -15.27 2391 |  Belmont
2312  Skylar Durley             =  -1.19      146  |   -0.50 2009 |   -0.70 2326 |  -12.63 2242 |  Penn St.
2313  TRINITY.BUTLER            =  -1.19      103  |   -0.53 2048 |   -0.66 2300 |   -9.55 2067 |  South Carolina St.
2314  Camri Hobbs               =  -1.20       81  |   -0.24 1735 |   -0.96 2551 |   -4.05 1712 |  Western Caro.
2315  Jayden Sonnenberg         =  -1.20       60  |   -0.39 1893 |   -0.81 2429 |  -17.32 2504 |  North Dakota
2316  Elle Snyder               =  -1.20      181  |   -1.30 2717 |   +0.10 1428 |   -7.42 1941 |  Quinnipiac
2317  Kateri Poole              =  -1.20      110  |   -0.92 2456 |   -0.28 1890 |   +6.59  969 |  Arkansas
2318  Diana Szakolczi           =  -1.20      165  |   -0.89 2434 |   -0.31 1917 |  -27.44 2845 |  Southeastern La.
2319  Zoey Rixter               =  -1.20      118  |   -1.17 2639 |   -0.03 1582 |  -17.33 2505 |  Hampton
2320  Abbie Boutilier           =  -1.20      168  |   -1.92 2930 |   +0.72  792 |  -16.69 2470 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Saniah Tyler              =  -1.21      196  |   -1.11 2594 |   -0.10 1662 |  -13.79 2306 |  Lindenwood
2322  Claudia Lazaro            =  -1.21      105  |   -1.39 2767 |   +0.18 1317 |  -16.33 2456 |  New Haven
2323  Makayla Minshall          =  -1.21      104  |   -0.55 2073 |   -0.66 2299 |  -22.60 2724 |  Queens (NC)
2324  Cristina Osazuwa          =  -1.21       71  |   -0.97 2494 |   -0.24 1821 |   -1.77 1556 |  Kansas St.
2325  Braelynn Barnett          =  -1.21       75  |   -0.74 2303 |   -0.46 2104 |   -6.79 1899 |  San Diego
2326  Mari Milton               =  -1.21      218  |   -0.72 2275 |   -0.50 2134 |   -9.92 2098 |  Wichita St.
2327  Tyja Beans                =  -1.21       87  |   +0.10 1430 |   -1.31 2767 |  -14.78 2363 |  Col. of Charleston
2328  Dylan Philip              =  -1.22       81  |   -1.26 2693 |   +0.04 1499 |  -18.53 2572 |  Montana St.
2329  Alexandra Eldredge        =  -1.22      107  |   -1.76 2898 |   +0.54  948 |   -3.05 1641 |  Dartmouth
2330  Allyson Ferguson          =  -1.22       87  |   -1.76 2901 |   +0.55  942 |   -8.45 2001 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Fernanda Ovalle           =  -1.22      174  |   -0.99 2502 |   -0.23 1817 |  -18.94 2596 |  Eastern Mich.
2332  Kensley Feltner           =  -1.22      236  |   -0.05 1563 |   -1.17 2695 |  -15.48 2405 |  Morehead St.
2333  Tiani Ellison             =  -1.22       65  |   -0.05 1553 |   -1.18 2697 |  -12.27 2224 |  Central Ark.
2334  Hannah Moss               =  -1.23       68  |   -0.43 1936 |   -0.80 2414 |   -6.02 1850 |  Western Caro.
2335  Ebba Zalamans             =  -1.23      129  |   -0.49 1999 |   -0.74 2363 |  -14.29 2336 |  West Florida
2336  Amber Howard              =  -1.24       81  |   -0.56 2102 |   -0.68 2312 |  -17.74 2531 |  Coppin St.
2337  Justus Fitzgerald         =  -1.24       73  |   -1.14 2618 |   -0.10 1666 |  -17.89 2539 |  Hampton
2338  Jamiria Jones             =  -1.24      147  |   -0.58 2114 |   -0.66 2301 |   -6.06 1851 |  Ga. Southern
2339  Naomi Benson              =  -1.24       81  |   -1.14 2619 |   -0.10 1665 |   -4.28 1726 |  Cincinnati
2340  Jasmine Matthews          =  -1.24      139  |   -0.62 2170 |   -0.63 2269 |  -10.85 2156 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Brooklin Dailey           =  -1.24      165  |   -0.64 2192 |   -0.60 2236 |   -7.37 1934 |  Drake
2342  Madison Williams          =  -1.24      104  |   -0.27 1763 |   -0.98 2563 |  -17.42 2508 |  UIW
2343  Christa Ramos             =  -1.24       65  |   -0.61 2162 |   -0.63 2273 |  -21.68 2689 |  Central Conn. St.
2344  Kamrah Banks              =  -1.25       64  |   -1.61 2863 |   +0.36 1108 |  -22.42 2716 |  Penn St.
2345  Jada Kennedy              =  -1.25       65  |   -0.62 2173 |   -0.63 2270 |   -8.02 1978 |  Portland
2346  Pearson McVay             =  -1.25       65  |   -0.79 2336 |   -0.46 2097 |  -21.78 2691 |  Little Rock
2347  Laura Di Stefano          =  -1.26       99  |   -1.53 2836 |   +0.28 1204 |   +4.01 1134 |  Tulsa
2348  Reagan Jackson            =  -1.26      112  |   -1.10 2589 |   -0.15 1718 |   -7.71 1954 |  Cincinnati
2349  Taylor Johnson            =  -1.26       81  |   -1.15 2627 |   -0.11 1675 |  -28.99 2872 |  Central Mich.
2350  Elizabeth Gentry          =  -1.26      137  |   -2.07 2965 |   +0.82  684 |  -11.16 2168 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Katelyn Field             =  -1.26       59  |   -0.75 2310 |   -0.51 2149 |  -10.18 2123 |  Oregon St.
2352  Amy Kurkowski             =  -1.26      141  |   -0.62 2168 |   -0.65 2287 |  -16.71 2471 |  North Ala.
2353  Gianna Angiolet           =  -1.26       90  |   -0.86 2400 |   -0.41 2038 |  -22.53 2721 |  UTRGV
2354  Ma'Riya Vincent           =  -1.26      154  |   -1.16 2635 |   -0.10 1663 |  -11.30 2177 |  Wichita St.
2355  Ella Corry                =  -1.26      210  |   +0.17 1348 |   -1.43 2821 |   -6.68 1888 |  Buffalo
2356  MD Ntambue                =  -1.27      205  |   -0.49 2002 |   -0.78 2393 |  -10.68 2144 |  Loyola Chicago
2357  Madisyn Moore-Nicholson   =  -1.27      126  |   -0.62 2169 |   -0.66 2296 |  -11.76 2203 |  American
2358  Aina Perez Mesquida       =  -1.27      121  |   -1.21 2661 |   -0.07 1624 |   -9.40 2057 |  Rider
2359  Diamond Fields            =  -1.28       74  |   -0.52 2040 |   -0.76 2375 |   -7.52 1945 |  St. Bonaventure
2360  Danielle Bennett          =  -1.28      105  |   -0.71 2264 |   -0.57 2209 |  -10.84 2155 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Karris Allen              =  -1.28      177  |   -0.05 1559 |   -1.23 2732 |  -15.81 2423 |  Southeast Mo. St.
2362  Trinity Vance             =  -1.28      218  |   -0.05 1560 |   -1.23 2733 |   -6.71 1893 |  Old Dominion
2363  Ashley Childers           =  -1.28       75  |   -0.72 2276 |   -0.56 2194 |  -17.67 2529 |  Cornell
2364  Nariah Nelson             =  -1.29       75  |   -1.24 2683 |   -0.05 1607 |  -10.67 2143 |  Furman
2365  Khloe Lemon               =  -1.29      111  |   -1.12 2610 |   -0.17 1734 |   -1.26 1516 |  High Point
2366  Jolie Bonderer            =  -1.29      140  |   -1.79 2904 |   +0.50  990 |  -17.37 2506 |  Southeast Mo. St.
2367  Kira-May Filemu           =  -1.29       89  |   -0.71 2271 |   -0.58 2215 |  -14.81 2365 |  CSUN
2368  Ari Mercado               =  -1.30       63  |   -1.10 2587 |   -0.19 1764 |  -16.09 2443 |  William & Mary
2369  Amaya Williams            =  -1.30       99  |   -0.35 1850 |   -0.95 2545 |   -7.27 1928 |  UT Arlington
2370  Peyton Hill               =  -1.30      213  |   -0.09 1609 |   -1.21 2716 |  -18.63 2580 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Bria Watkins              =  -1.30      150  |   -0.70 2257 |   -0.60 2241 |   -5.33 1795 |  Drexel
2372  Jameela James             =  -1.31      108  |   -0.68 2230 |   -0.63 2266 |   -8.19 1990 |  Saint Louis
2373  Matilde Motta             =  -1.31      127  |   -1.75 2896 |   +0.44 1037 |  -19.48 2619 |  McNeese
2374  Venla Ulander             =  -1.31      126  |   -1.26 2692 |   -0.05 1609 |  -18.79 2589 |  North Ala.
2375  Arionna Patterson         =  -1.31       83  |   -1.20 2655 |   -0.11 1677 |  -11.95 2212 |  Louisiana
2376  Nseije Ortiz              =  -1.31       68  |   -0.64 2194 |   -0.67 2304 |  -23.58 2758 |  CSU Bakersfield
2377  Emma Zuccon               =  -1.31       93  |   -0.79 2340 |   -0.52 2161 |  -14.11 2324 |  UAlbany
2378  Sini Luukkonen            =  -1.31      153  |   -0.24 1733 |   -1.08 2623 |   -9.65 2075 |  Kent St.
2379  Asiah Baxter              =  -1.31      113  |   -0.39 1894 |   -0.92 2525 |   -7.41 1939 |  Ohio
2380  Alma Rashelbach           =  -1.32       76  |   -1.53 2835 |   +0.22 1281 |  -29.32 2883 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ella Kreuzer              =  -1.32      172  |   -0.09 1615 |   -1.22 2727 |   -3.71 1680 |  Bucknell
2382  Kailee Bransford          =  -1.32      137  |   -0.63 2181 |   -0.69 2325 |  -14.28 2334 |  Akron
2383  Mahaila Harrison          =  -1.32      153  |   +0.16 1361 |   -1.48 2837 |  -15.88 2432 |  Nevada
2384  Kristian Hieskill         =  -1.32      111  |   -0.22 1717 |   -1.11 2652 |  -18.16 2553 |  Tarleton St.
2385  Sophie Buzzard            =  -1.33      152  |   -0.41 1915 |   -0.92 2520 |   -3.10 1645 |  Seattle U
2386  Tuana Coskun              =  -1.33      136  |   -0.97 2493 |   -0.36 1984 |   -9.86 2092 |  East Carolina
2387  Clarke Jackson            =  -1.33      150  |   -1.35 2753 |   +0.03 1517 |  -10.58 2136 |  Cornell
2388  Ysabella Von Seipler      =  -1.33       93  |   -0.45 1960 |   -0.88 2486 |  -29.96 2897 |  Cal Poly
2389  Ava Miller                =  -1.33       82  |   -1.76 2900 |   +0.43 1046 |   -7.94 1974 |  South Dakota
2390  Jalei Pillow              =  -1.33      149  |   +0.30 1208 |   -1.63 2879 |  -12.35 2229 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Ava Smith                 =  -1.33      152  |   -0.27 1773 |   -1.06 2614 |  -14.70 2357 |  Utah Tech
2392  Anica Skrivan             =  -1.34       90  |   -0.68 2232 |   -0.66 2295 |  -29.28 2882 |  Charleston So.
2393  Savanna Jones             =  -1.34       70  |   -0.86 2404 |   -0.48 2115 |   -4.66 1752 |  Seton Hall
2394  Jada Leonard              =  -1.34       79  |   -1.20 2659 |   -0.13 1698 |  -10.64 2142 |  Youngstown St.
2395  Megan Rullo               =  -1.34       66  |   -0.96 2489 |   -0.38 2013 |  -13.58 2291 |  Drexel
2396  Cristina Jones            =  -1.34      240  |   -0.19 1696 |   -1.15 2685 |   -2.34 1593 |  Seattle U
2397  Iva Medugorac             =  -1.34      153  |   -1.31 2725 |   -0.04 1595 |  -21.38 2677 |  Charleston So.
2398  Mireia Mustaros           =  -1.35      171  |   -0.54 2070 |   -0.81 2422 |  -18.05 2547 |  Evansville
2399  Madeline Gibbs            =  -1.35       70  |   +0.47 1035 |   -1.82 2924 |  -13.81 2308 |  Eastern Wash.
2400  Arly Zapata               =  -1.35       68  |   -1.22 2671 |   -0.13 1696 |  -22.39 2715 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Zanai Barnett-Gay         =  -1.35      257  |   -0.50 2008 |   -0.86 2478 |   -8.38 1996 |  Navy
2402  Cassidy Gladney           =  -1.35      132  |   -0.50 2015 |   -0.85 2472 |  -18.69 2584 |  Jackson St.
2403  Presly Samz               =  -1.36      104  |   -1.40 2771 |   +0.04 1501 |  -16.87 2479 |  Lipscomb
2404  Zahra King                =  -1.36      174  |   -1.30 2722 |   -0.06 1614 |   +2.89 1211 |  SMU
2405  Paige Lofing              =  -1.36      118  |   -0.15 1646 |   -1.21 2719 |  -20.43 2645 |  Montana
2406  Zaviyana Madison          =  -1.37      140  |   -0.48 1989 |   -0.89 2498 |  -15.65 2414 |  UIW
2407  Nalyce Dudley             =  -1.37      178  |   -1.91 2928 |   +0.54  950 |  -15.82 2425 |  Sacred Heart
2408  Ryan Oldaker              =  -1.37      152  |   -0.66 2215 |   -0.71 2332 |  -10.81 2154 |  Marist
2409  Amiyah Donaldson          =  -1.37       63  |   -1.47 2802 |   +0.10 1430 |  -20.95 2659 |  Hampton
2410  Dionne Madjo              =  -1.38      140  |   -1.10 2584 |   -0.28 1881 |   -1.39 1528 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Taryn Bond                =  -1.38      106  |   -1.03 2538 |   -0.34 1973 |  -15.16 2383 |  Hawaii
2412  Savannah Stoker           =  -1.38      150  |   +0.33 1173 |   -1.71 2896 |  -14.71 2360 |  Utah Tech
2413  Ava Stoller               =  -1.38      242  |   -1.04 2543 |   -0.34 1972 |  -14.03 2319 |  Eastern Ill.
2414  Braylee Winfrey           =  -1.39      105  |   -0.09 1613 |   -1.29 2757 |  -18.28 2558 |  SFA
2415  Eszter Turi               =  -1.39       69  |   -0.96 2490 |   -0.42 2061 |  -27.09 2837 |  Saint Peter's
2416  Simran Williams           =  -1.40       75  |   -1.21 2663 |   -0.19 1766 |  -36.26 2972 |  Morgan St.
2417  Jesstynie Scott           =  -1.40      120  |   -0.70 2253 |   -0.71 2333 |  -11.86 2207 |  Longwood
2418  Ciona Wells               =  -1.40      123  |   -1.27 2699 |   -0.14 1701 |  -10.76 2151 |  North Dakota
2419  Keiryn McGuff             =  -1.41       79  |   -0.61 2160 |   -0.79 2407 |   -5.89 1841 |  San Francisco
2420  Graecyn Parahi            =  -1.41      135  |   -0.79 2346 |   -0.61 2251 |  -17.64 2525 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Tahj-Monet Bloom          =  -1.41       63  |   -1.22 2669 |   -0.19 1757 |  -30.33 2908 |  UMES
2422  Halle Dolliver            =  -1.41      128  |   +0.10 1425 |   -1.51 2844 |  -10.00 2108 |  Omaha
2423  Ava Lamonica              =  -1.41      229  |   -0.43 1938 |   -0.98 2564 |   -7.42 1940 |  Buffalo
2424  Hayley Johnson            =  -1.41       73  |   -1.49 2813 |   +0.08 1455 |  -19.22 2605 |  Wyoming
2425  Elena Bertrand            =  -1.42       86  |   -0.86 2403 |   -0.56 2193 |  -16.62 2466 |  Lipscomb
2426  Alyssa Bartlett           =  -1.42      107  |   -1.53 2832 |   +0.11 1418 |   -6.51 1874 |  South Dakota
2427  Paris Bass                =  -1.42       67  |   -1.28 2706 |   -0.14 1706 |  -21.37 2676 |  Chicago St.
2428  Diamond Hunter            =  -1.42       69  |   -0.83 2376 |   -0.59 2223 |  -41.08 3013 |  Southern U.
2429  Tatum Woodson             =  -1.42      129  |   -1.40 2774 |   -0.02 1570 |  -19.39 2614 |  Belmont
2430  Carley Hamilton           =  -1.42      123  |   -0.20 1700 |   -1.22 2726 |  -19.99 2628 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Marckalia Celestine       =  -1.42       61  |   -0.66 2211 |   -0.76 2377 |  -22.21 2707 |  North Ala.
2432  Olivia Young              =  -1.42      248  |   -1.30 2714 |   -0.13 1690 |   -3.86 1698 |  Brown
2433  Jailyn Williams           =  -1.43      185  |   -1.05 2554 |   -0.38 2001 |   -6.77 1898 |  Ga. Southern
2434  Trinity Massenberg        =  -1.43      108  |   -0.91 2441 |   -0.52 2159 |   -8.63 2009 |  George Mason
2435  Jaida Redwine             =  -1.43      142  |   -1.51 2827 |   +0.08 1448 |  -12.86 2249 |  South Alabama
2436  Persais Williams          =  -1.44      135  |   -0.34 1840 |   -1.10 2645 |  -22.85 2737 |  Florida A&M
2437  Karen Nimo                =  -1.44      118  |   -1.19 2653 |   -0.24 1830 |  -18.57 2576 |  Coppin St.
2438  Ryiah Wilson              =  -1.44       59  |   -1.19 2648 |   -0.24 1834 |  -26.52 2829 |  Winthrop
2439  Maddie Heiss              =  -1.44      210  |   -0.50 2005 |   -0.94 2543 |  -16.48 2461 |  Wofford
2440  Emory Klatt               =  -1.44      148  |   -0.18 1684 |   -1.26 2747 |  -11.24 2173 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Maddie Rice               =  -1.44      126  |   -0.04 1552 |   -1.40 2809 |   -4.83 1765 |  UMass Lowell
2442  Anna Lassan               =  -1.44       95  |   -0.80 2354 |   -0.64 2281 |  -15.57 2408 |  Detroit Mercy
2443  Riley Smith               =  -1.45       95  |   -1.60 2860 |   +0.15 1359 |  -27.35 2844 |  Central Mich.
2444  Lakresha Edwards          =  -1.45      207  |   -0.88 2420 |   -0.57 2203 |   -7.37 1933 |  Fordham
2445  Selenay Tanik             =  -1.45      144  |   -0.34 1842 |   -1.11 2654 |  -21.46 2680 |  Charleston So.
2446  Destiny Robinson          =  -1.45      128  |   -0.64 2193 |   -0.81 2426 |   -8.91 2029 |  Toledo
2447  Natalia Williams          =  -1.45       90  |   -0.03 1537 |   -1.42 2818 |  -13.29 2277 |  Indiana St.
2448  Ana Milanovic             =  -1.46       73  |   -0.96 2483 |   -0.50 2135 |   -6.99 1909 |  LMU (CA)
2449  Ndeye Sokhna Konteye      =  -1.46       65  |   -1.06 2557 |   -0.40 2035 |  -22.88 2738 |  Bethune-Cookman
2450  Addison Melton            =  -1.46      160  |   +0.57  941 |   -2.03 2979 |   -9.98 2105 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Addison Klosterbuer       =  -1.47       89  |   -1.09 2577 |   -0.38 2008 |  -13.49 2283 |  North Dakota
2452  Amelia Hobson             =  -1.47      168  |   +0.26 1250 |   -1.73 2902 |   -9.48 2063 |  FGCU
2453  Kam'Ren Rhodes            =  -1.47       68  |   -0.18 1681 |   -1.29 2755 |  -23.46 2755 |  Akron
2454  Carley Voce               =  -1.47       84  |   -1.53 2833 |   +0.06 1474 |  -17.28 2501 |  Lafayette
2455  Shaila Forman             =  -1.47      196  |   -0.70 2251 |   -0.78 2391 |  -17.99 2544 |  Lamar University
2456  Olivia Johnson            =  -1.47       78  |   -1.08 2573 |   -0.40 2029 |  -22.80 2734 |  UNC Asheville
2457  Teagan Colvin             =  -1.48      235  |   -0.68 2228 |   -0.80 2416 |  -12.79 2246 |  Portland St.
2458  Ryan Davis                =  -1.48      100  |   -1.15 2626 |   -0.33 1953 |  -21.43 2678 |  Queens (NC)
2459  Anya George               =  -1.48      161  |   -1.50 2821 |   +0.02 1529 |  -16.61 2465 |  Coppin St.
2460  Carys Roy                 =  -1.49      178  |   -0.55 2083 |   -0.93 2537 |  -17.25 2497 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Brenna Rucker             =  -1.49      229  |   -1.32 2732 |   -0.17 1735 |  -14.22 2332 |  Lindenwood
2462  Kaylyn Lelie              =  -1.49       70  |   -1.30 2719 |   -0.19 1762 |  -32.97 2949 |  Bellarmine
2463  Tre'Miyah Berry           =  -1.49       98  |   -0.35 1848 |   -1.15 2681 |  -17.41 2507 |  UNC Asheville
2464  Denver Anderson           =  -1.49       96  |   -1.50 2823 |   +0.01 1537 |  -13.81 2307 |  Southern Utah
2465  Alexa Hocevar             =  -1.49      177  |   -0.59 2130 |   -0.90 2511 |   -7.66 1952 |  Cleveland St.
2466  Esther Kursite            =  -1.49       65  |   -0.18 1691 |   -1.31 2770 |  -19.68 2621 |  South Alabama
2467  Princess Anderson         =  -1.50      157  |   -0.81 2361 |   -0.69 2322 |  -14.61 2349 |  Grambling
2468  N'Kiyah Burge             =  -1.50      101  |   -1.34 2740 |   -0.16 1726 |  -18.70 2585 |  UIW
2469  Devyn Quigley             =  -1.50      214  |   +0.47 1033 |   -1.98 2969 |  -14.56 2345 |  Penn St.
2470  Sydne Tolbert             =  -1.50      169  |   -0.69 2239 |   -0.82 2436 |   -4.02 1710 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Riley Talbert             =  -1.50      145  |   -0.49 2001 |   -1.01 2587 |  -16.31 2453 |  Kennesaw St.
2472  Ella Averill              =  -1.51       97  |   -1.39 2766 |   -0.12 1686 |  -13.49 2284 |  Fordham
2473  Mimi Lazarevic            =  -1.51       72  |   -0.20 1703 |   -1.30 2760 |  -22.75 2731 |  UT Martin
2474  Falon Bedke               =  -1.51       72  |   -2.23 2984 |   +0.73  782 |   -9.41 2058 |  Chattanooga
2475  Naia Tanuvasa             =  -1.51      100  |   -1.33 2737 |   -0.18 1753 |  -13.06 2258 |  Utah Valley
2476  Viktoria Ranisavljevic    =  -1.51      112  |   -0.99 2508 |   -0.52 2158 |  -12.98 2254 |  UAB
2477  Jenna Hopp                =  -1.51       93  |   -0.89 2433 |   -0.62 2259 |   -7.72 1955 |  South Dakota
2478  Aaryn Battle              =  -1.52      160  |   -2.04 2959 |   +0.52  965 |  -16.22 2447 |  Hampton
2479  Haya Abdel Aal            =  -1.52       78  |   -1.10 2585 |   -0.42 2060 |  -29.12 2877 |  Bellarmine
2480  Sumayah McIntosh          =  -1.52       82  |   -1.60 2858 |   +0.07 1459 |  -22.32 2711 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Lucy Aherne               =  -1.52      132  |   -0.71 2272 |   -0.81 2432 |  -14.46 2341 |  Saint Mary's (CA)
2482  Kennedy Horton            =  -1.52      106  |   -0.25 1744 |   -1.28 2750 |  -22.94 2740 |  UT Martin
2483  Maddie Vejsicky           =  -1.52      120  |   -0.92 2457 |   -0.61 2244 |  -18.66 2581 |  Valparaiso
2484  Janavia Gage              =  -1.53       70  |   -1.42 2782 |   -0.11 1680 |  -16.25 2448 |  Charlotte
2485  Kendal Robinson           =  -1.53      108  |   -0.65 2201 |   -0.88 2488 |  -12.24 2221 |  Wichita St.
2486  Shaena Brew               =  -1.53      234  |   -0.26 1751 |   -1.28 2751 |  -13.27 2272 |  Akron
2487  Breaunna Ward             =  -1.54      116  |   -1.75 2895 |   +0.21 1286 |  -12.50 2232 |  FIU
2488  Taler Thornton            =  -1.54      140  |   -0.70 2262 |   -0.84 2458 |  -18.74 2587 |  Jackson St.
2489  Kailani Merrell           =  -1.54       84  |   -1.35 2750 |   -0.19 1763 |  -10.33 2129 |  George Mason
2490  Kendall Lacoste           =  -1.54       89  |   -0.30 1805 |   -1.24 2736 |  -19.41 2615 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Aidan Langley             =  -1.54      133  |   -0.26 1757 |   -1.28 2752 |   -7.41 1938 |  Loyola Maryland
2492  Fantasia James            =  -1.54      126  |   -1.80 2907 |   +0.26 1226 |  -15.98 2438 |  FIU
2493  Laura Martinez            =  -1.55      131  |   +0.18 1339 |   -1.72 2899 |  -24.15 2770 |  McNeese
2494  Dezuray McGill            =  -1.55      105  |   -1.37 2763 |   -0.17 1743 |  -13.13 2263 |  North Florida
2495  Mable Doumbia             =  -1.55      103  |   -1.25 2689 |   -0.30 1912 |  -14.03 2320 |  FIU
2496  Dresha Moore              =  -1.55       95  |   -0.63 2183 |   -0.92 2524 |  -20.95 2660 |  CSU Bakersfield
2497  Brooke Paquette           =  -1.56      192  |   -0.87 2408 |   -0.69 2319 |  -17.61 2524 |  Stonehill
2498  Jamaria Freeman           =  -1.56      168  |   -1.23 2673 |   -0.33 1950 |  -15.50 2406 |  UNC Asheville
2499  Yolanda Floyd             =  -1.56      143  |   -0.79 2339 |   -0.77 2385 |  -18.29 2559 |  Presbyterian
2500  Camille Nesmith           =  -1.56      111  |   -1.41 2778 |   -0.15 1717 |   +1.14 1337 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Amaya Robinson            =  -1.56      102  |   +0.29 1221 |   -1.85 2937 |   -8.58 2006 |  Duquesne
2502  Maddison Krug             =  -1.56       81  |   -1.61 2865 |   +0.05 1482 |  -15.90 2434 |  Lafayette
2503  Kylah Silver              =  -1.56      178  |   -1.23 2677 |   -0.33 1952 |   -5.50 1809 |  Providence
2504  Kaliya Perry              =  -1.56      133  |   -1.15 2628 |   -0.41 2042 |  -30.95 2920 |  UMES
2505  Karissa Antoine           =  -1.57      152  |   -0.58 2127 |   -0.98 2571 |   -7.50 1944 |  Siena
2506  Jordyn Coleman            =  -1.57       96  |   -1.00 2509 |   -0.57 2207 |  -18.83 2590 |  Delaware
2507  Norah Moo                 =  -1.57      178  |   -0.90 2438 |   -0.67 2308 |   -8.54 2004 |  UNLV
2508  Liv Blomkvist             =  -1.58      147  |   -0.85 2398 |   -0.73 2354 |  -17.11 2488 |  Wyoming
2509  Caroline Eaglin           =  -1.58       90  |   -0.48 1993 |   -1.09 2643 |  -26.03 2816 |  Northern Ky.
2510  Kayden Clark              =  -1.58      106  |   -0.63 2180 |   -0.96 2552 |  -29.06 2874 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Joya Crawford             =  -1.59      139  |   -0.74 2291 |   -0.85 2475 |   -7.87 1966 |  Cincinnati
2512  Zoie Lofton               =  -1.59       73  |   -1.34 2746 |   -0.25 1838 |  -30.74 2916 |  Stetson
2513  Maya Anderson             =  -1.59      128  |   -1.30 2718 |   -0.30 1901 |  -15.65 2413 |  Detroit Mercy
2514  Carla Baguda              =  -1.59       89  |   -1.19 2650 |   -0.40 2032 |  -26.23 2825 |  Samford
2515  Hailey Jackson            =  -1.59      121  |   -0.76 2319 |   -0.83 2450 |  -11.49 2185 |  UAB
2516  Rachel Kaus               =  -1.60      141  |   -0.38 1880 |   -1.22 2721 |  -11.05 2163 |  Cornell
2517  Rosalie Mercille          =  -1.60      185  |   +0.34 1156 |   -1.94 2960 |  -12.57 2238 |  Loyola Chicago
2518  Nandinkhusel Nyamjav      =  -1.60      159  |   -0.41 1923 |   -1.19 2702 |  -13.10 2260 |  Tennessee St.
2519  Leah Crosby               =  -1.60      217  |   -0.49 1996 |   -1.11 2657 |  -20.33 2638 |  FDU
2520  Quinn Eubank              =  -1.60      230  |   -0.57 2104 |   -1.04 2599 |  -17.01 2485 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Skylar White              =  -1.61       62  |   -1.40 2772 |   -0.21 1790 |  -35.46 2965 |  Alabama A&M
2522  Lauren Wright             =  -1.61      126  |   -1.03 2533 |   -0.58 2218 |  -13.69 2299 |  American
2523  Alanah Pooler             =  -1.62      139  |   -0.99 2506 |   -0.62 2264 |  -19.78 2624 |  Alabama St.
2524  Monet Witherspoon         =  -1.62       77  |   -0.91 2443 |   -0.71 2340 |  -11.79 2205 |  Brown
2525  Callie Levin              =  -1.63      210  |   +0.49 1018 |   -2.12 2996 |  -14.12 2325 |  UNI
2526  Page Greenburg            =  -1.63      118  |   -0.66 2212 |   -0.96 2555 |   -6.06 1853 |  Robert Morris
2527  Amerie Flowers            =  -1.63      106  |   -0.93 2467 |   -0.70 2327 |   -9.80 2089 |  Indiana St.
2528  Hannah Richardson         =  -1.63       70  |   -0.74 2300 |   -0.89 2496 |  -25.04 2793 |  Lipscomb
2529  Gemma Wichmann            =  -1.63      141  |   -1.12 2611 |   -0.51 2146 |  -15.28 2392 |  Loyola Chicago
2530  Samaria Taylor            =  -1.64       84  |   -1.22 2670 |   -0.42 2058 |  -29.18 2880 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Irene Asensio Mañosa      =  -1.64       76  |   -1.19 2649 |   -0.45 2088 |  -13.69 2298 |  Ohio
2532  Anna Becker               =  -1.65      159  |   -0.64 2195 |   -1.00 2582 |   -8.81 2024 |  Drake
2533  Chloe Donnell             =  -1.65      126  |   -0.80 2352 |   -0.85 2468 |  -26.40 2827 |  Northwestern St.
2534  KP Parr                   =  -1.65       99  |   -0.75 2308 |   -0.90 2509 |  -31.53 2929 |  Northwestern St.
2535  Maci Rhoades              =  -1.65      171  |   -0.73 2284 |   -0.92 2522 |  -15.42 2400 |  Valparaiso
2536  Madison Watts             =  -1.65      104  |   -1.02 2527 |   -0.63 2274 |  -24.80 2786 |  Northern Ariz.
2537  Rachael Chilicki          =  -1.65       95  |   -0.51 2024 |   -1.14 2680 |  -26.18 2822 |  Mount St. Mary's
2538  Johari Hall               =  -1.66      104  |   -0.42 1927 |   -1.23 2731 |  -16.95 2483 |  Lafayette
2539  Angie Smith               =  -1.66      154  |   -0.82 2370 |   -0.83 2454 |  -17.47 2513 |  Oakland
2540  Sophie Chard Peloquin     =  -1.66       79  |   +0.21 1291 |   -1.87 2944 |  -26.60 2831 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Armanda Sindalawa         =  -1.66      156  |   -0.87 2409 |   -0.79 2403 |   +0.29 1407 |  UTEP
2542  Riley Stoker              =  -1.66       72  |   -0.06 1568 |   -1.61 2868 |  -11.71 2200 |  App State
2543  Zhen Verburgt             =  -1.66      127  |   -1.12 2609 |   -0.54 2181 |  -20.95 2661 |  Ball St.
2544  Jenna Twedt               =  -1.67      130  |   -0.06 1577 |   -1.60 2864 |  -21.92 2696 |  UNI
2545  Ophir Weintraub           =  -1.67      116  |   -1.31 2726 |   -0.36 1990 |  -28.54 2863 |  FDU
2546  Tyra Taylor               =  -1.67      161  |   -0.87 2406 |   -0.80 2421 |  -16.87 2480 |  Ark.-Pine Bluff
2547  Laynee Torres-Kahapea     =  -1.67      217  |   +0.04 1486 |   -1.71 2897 |  -13.27 2273 |  Portland St.
2548  Delora Pricop             =  -1.68       68  |   -0.56 2097 |   -1.12 2660 |  -35.74 2968 |  Northwestern St.
2549  Tess Wiczek               =  -1.68      118  |   -0.18 1683 |   -1.50 2843 |  -17.31 2502 |  Lipscomb
2550  Jordanna Schrecker        =  -1.68      152  |   -2.29 2994 |   +0.60  889 |  -18.38 2562 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Anise Geiger              =  -1.69      132  |   +0.34 1168 |   -2.02 2978 |  -30.60 2914 |  Delaware St.
2552  Sophia Georgiades         =  -1.69      156  |   -0.80 2348 |   -0.89 2500 |   -8.83 2026 |  Boston U.
2553  Briana Young              =  -1.69       89  |   -0.20 1698 |   -1.50 2840 |  -11.73 2201 |  Buffalo
2554  Dru Carlton               =  -1.69      151  |   -0.07 1578 |   -1.63 2880 |  -28.70 2865 |  Morgan St.
2555  Nisaa Muhammad            =  -1.70       90  |   -1.06 2561 |   -0.64 2276 |  -12.88 2252 |  UT Arlington
2556  Chrishawn Coleman         =  -1.70      189  |   -0.57 2108 |   -1.13 2668 |  -13.62 2295 |  Kansas City
2557  Riley Rismiller           =  -1.70      114  |   -0.40 1903 |   -1.31 2764 |  -14.70 2358 |  Kent St.
2558  Sille-Liis Mölder         =  -1.71      103  |   -0.92 2464 |   -0.78 2399 |  -21.88 2693 |  A&M-Corpus Christi
2559  Aaliyah Baldwin           =  -1.71      162  |   -0.71 2266 |   -1.00 2578 |  -10.60 2137 |  Georgia St.
2560  Aaliyah Broadus           =  -1.71       98  |   -0.92 2454 |   -0.79 2406 |  -15.37 2396 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kenley McCarn             =  -1.71      242  |   -0.46 1970 |   -1.25 2741 |  -17.32 2503 |  Belmont
2562  Kamryn Wilson             =  -1.71      182  |   -1.03 2539 |   -0.68 2317 |  -19.14 2602 |  Lamar University
2563  Gia Powell                =  -1.71      212  |   -0.80 2349 |   -0.92 2519 |   -6.07 1855 |  Brown
2564  Shiloh Kalenga            =  -1.72      155  |   -0.65 2197 |   -1.07 2620 |  -14.66 2354 |  Kansas City
2565  Vanessa Wimberly          =  -1.72      143  |   -0.79 2344 |   -0.93 2534 |  -18.06 2548 |  Alabama A&M
2566  Aili Tanke                =  -1.72      166  |   -1.00 2512 |   -0.72 2347 |  -16.68 2469 |  Nevada
2567  Eve Blagrove              =  -1.72      130  |   -1.09 2581 |   -0.63 2271 |  -23.68 2759 |  San Jose St.
2568  Kate Donovan              =  -1.72      158  |   -0.94 2476 |   -0.78 2395 |   -4.66 1753 |  NJIT
2569  Lila Posthuma             =  -1.73      127  |   -0.29 1785 |   -1.44 2825 |  -13.28 2275 |  Bradley
2570  Evelyn Tounkara           =  -1.73      187  |   -1.46 2796 |   -0.27 1875 |  -11.64 2196 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Molly Driscoll            =  -1.73      164  |   -0.61 2156 |   -1.12 2662 |  -13.03 2256 |  American
2572  Emmanuelle Broude         =  -1.74      119  |   -1.10 2583 |   -0.64 2280 |  -18.75 2588 |  Wofford
2573  Chasity Wilson            =  -1.74      127  |   -0.89 2427 |   -0.85 2469 |  -29.52 2891 |  UMES
2574  Somah Kamara              =  -1.74      208  |   -0.81 2364 |   -0.93 2528 |  -11.02 2161 |  Tennessee St.
2575  Aaliyah Grant             =  -1.74      140  |   -1.50 2824 |   -0.24 1822 |  -29.97 2898 |  N.C. Central
2576  Kylani Rookstool          =  -1.74      208  |   -0.70 2255 |   -1.05 2603 |  -21.15 2668 |  Utah St.
2577  Amira Ofunniyin           =  -1.74      105  |   -1.52 2830 |   -0.23 1804 |  -15.71 2417 |  Gardner-Webb
2578  Jayci Allen               =  -1.75      175  |   +0.34 1161 |   -2.09 2988 |   -5.71 1824 |  Indiana St.
2579  Chikae Desdunes           =  -1.75       94  |   -1.49 2812 |   -0.26 1845 |   -0.43 1456 |  Rutgers
2580  Nyah Hardy                =  -1.75      101  |   -1.54 2841 |   -0.21 1788 |  -22.38 2714 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Jana Falsdottir           =  -1.75      152  |   -0.58 2122 |   -1.17 2693 |  -13.39 2280 |  Cal St. Fullerton
2582  Maya Zilbershlag          =  -1.75       95  |   -0.66 2208 |   -1.09 2640 |   -6.60 1881 |  Purdue
2583  Emma Heaney               =  -1.75      109  |   -1.22 2672 |   -0.53 2168 |  -12.55 2236 |  Lafayette
2584  Carla Subirats            =  -1.75      150  |   -1.21 2662 |   -0.55 2186 |  -10.52 2135 |  UMass Lowell
2585  Milee Smith               =  -1.76      131  |   -1.42 2784 |   -0.33 1957 |   -4.06 1713 |  Dayton
2586  Keke Butler               =  -1.76      127  |   -1.20 2658 |   -0.55 2191 |  -16.72 2472 |  Fla. Atlantic
2587  Gracie Kelsey             =  -1.76      145  |   +0.19 1325 |   -1.95 2964 |  -11.92 2210 |  New Mexico
2588  Jade Hamilton-Gill        =  -1.77      113  |   -0.46 1967 |   -1.31 2765 |  -23.44 2754 |  Chicago St.
2589  Rebecca Moors             =  -1.77      194  |   +0.11 1418 |   -1.87 2945 |  -10.70 2145 |  Hawaii
2590  Kimora Fagan              =  -1.77       74  |   -0.38 1877 |   -1.39 2801 |  -19.41 2616 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Imani Warren              =  -1.77      184  |   -1.44 2791 |   -0.33 1945 |   +2.64 1225 |  UTEP
2592  Avery Knapp               =  -1.77       68  |   -0.92 2459 |   -0.85 2473 |  -34.52 2960 |  Cal Poly
2593  Ni'Rah Clark              =  -1.77       74  |   -0.94 2473 |   -0.83 2445 |  -27.85 2852 |  Eastern Mich.
2594  Missy Nuku                =  -1.77      142  |   -2.12 2969 |   +0.34 1128 |  -17.77 2535 |  Sacred Heart
2595  Mikayla Taborn            =  -1.78       92  |   -1.50 2816 |   -0.28 1885 |  -20.20 2634 |  Campbell
2596  Abby Eller                =  -1.78       99  |   -1.46 2798 |   -0.32 1939 |  -17.50 2517 |  Wofford
2597  Charlotte Adams-Lopez     =  -1.79      197  |   -0.47 1976 |   -1.32 2774 |   -6.07 1854 |  Brown
2598  Ava Black                 =  -1.79      197  |   -0.28 1777 |   -1.51 2847 |  -14.02 2318 |  Penn St.
2599  Zoe Mesuch                =  -1.79      245  |   +0.06 1473 |   -1.84 2934 |   -9.63 2074 |  Navy
2600  Raven Sims                =  -1.80      165  |   +0.68  852 |   -2.48 3029 |  -17.44 2509 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  London Harris             =  -1.80       93  |   -1.00 2514 |   -0.80 2409 |  -15.72 2418 |  North Dakota
2602  Charlese McClendon        =  -1.80      129  |   -1.60 2862 |   -0.20 1767 |  -22.22 2708 |  Alabama St.
2603  Anja Bukvic               =  -1.80       94  |   -0.92 2455 |   -0.88 2492 |  -12.86 2250 |  Northeastern
2604  Lily Espelet              =  -1.80      158  |   -0.40 1905 |   -1.41 2812 |  -20.27 2637 |  UT Martin
2605  Sofia Wilson              =  -1.81      169  |   -0.88 2416 |   -0.93 2540 |  -14.68 2355 |  Mercyhurst
2606  Tea Cleante               =  -1.82       91  |   -2.27 2991 |   +0.45 1032 |   -2.52 1605 |  Kansas St.
2607  Malia Tharpe              =  -1.82       69  |   -0.61 2151 |   -1.21 2717 |  -21.19 2669 |  FIU
2608  Amaris Timmons            =  -1.82       77  |   -1.28 2707 |   -0.54 2176 |  -17.08 2487 |  Purdue Fort Wayne
2609  Maraja Pass               =  -1.82      105  |   -0.83 2373 |   -0.99 2574 |  -26.17 2820 |  N.C. A&T
2610  Kiara Williams            =  -1.82      146  |   -0.90 2436 |   -0.93 2533 |  -13.77 2305 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Mia Smith                 =  -1.83       87  |   +0.15 1369 |   -1.97 2967 |  -26.12 2819 |  Lipscomb
2612  Yasmyn Palmer             =  -1.83      146  |   -1.29 2711 |   -0.54 2180 |  -17.91 2540 |  Ark.-Pine Bluff
2613  Telynn Lee-Rose           =  -1.83      162  |   -1.24 2687 |   -0.58 2219 |  -23.14 2745 |  Mississippi Val.
2614  Susan Fahnbulleh          =  -1.83      136  |   -1.34 2743 |   -0.49 2123 |  -33.62 2954 |  Southeastern La.
2615  Mya Crawford              =  -1.83      151  |   -0.75 2312 |   -1.08 2621 |  -12.52 2234 |  Drake
2616  Elliott Jessup            =  -1.83      103  |   -1.61 2864 |   -0.22 1798 |  -23.47 2756 |  Alabama St.
2617  Kyra Webb                 =  -1.83      119  |   -1.69 2884 |   -0.14 1707 |  -11.15 2167 |  Hawaii
2618  Karly Fischer             =  -1.83      148  |   -1.31 2727 |   -0.52 2162 |  -13.20 2267 |  Marist
2619  Petra Bozan               =  -1.83      198  |   -0.02 1526 |   -1.82 2919 |  -13.93 2313 |  Penn St.
2620  Elise Jaeger              =  -1.84      194  |   -0.69 2247 |   -1.15 2682 |  -16.32 2454 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  McKayla Miller            =  -1.84      168  |   -0.94 2475 |   -0.90 2503 |  -15.95 2435 |  Lipscomb
2622  Kate McGinnis             =  -1.84      127  |   -0.14 1643 |   -1.70 2894 |  -18.20 2556 |  Belmont
2623  Naima Diawara             =  -1.84      118  |   -0.67 2219 |   -1.18 2696 |  -15.81 2424 |  Detroit Mercy
2624  Cristen Carter            =  -1.84      139  |   -1.47 2800 |   -0.38 2005 |  -19.04 2598 |  Penn St.
2625  Hedda Hakanson            =  -1.85      104  |   -1.64 2875 |   -0.20 1784 |  -10.15 2121 |  UMass Lowell
2626  Reneyia Pickering         =  -1.86      162  |   +0.12 1406 |   -1.97 2968 |  -11.59 2189 |  Lafayette
2627  Dejah Morris              =  -1.86       95  |   -1.20 2656 |   -0.66 2298 |  -38.05 2991 |  Texas Southern
2628  Sydney Piekny             =  -1.86      103  |   -0.98 2499 |   -0.88 2487 |  -15.47 2403 |  North Dakota
2629  Kamryn Grant              =  -1.87      137  |   -0.86 2402 |   -1.01 2583 |  -22.99 2742 |  Florida A&M
2630  Hannah Wallace            =  -1.87       86  |   -1.03 2532 |   -0.85 2467 |  -16.61 2464 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jessica Woods             =  -1.88      230  |   -0.78 2332 |   -1.10 2644 |  -14.98 2372 |  Campbell
2632  Erin Maguire              =  -1.88       95  |   -0.75 2306 |   -1.13 2669 |  -24.23 2774 |  UTRGV
2633  Teaira Kelley             =  -1.88      152  |   -0.76 2318 |   -1.12 2663 |  -22.84 2736 |  New Haven
2634  Madison Butcher           =  -1.88       95  |   -1.06 2560 |   -0.82 2440 |  -29.66 2893 |  Cal Poly
2635  Elise Horne               =  -1.88       60  |   -0.95 2481 |   -0.93 2538 |  -33.73 2955 |  UTRGV
2636  Alejandra Rioja           =  -1.88      136  |   -0.04 1548 |   -1.85 2935 |  -25.93 2811 |  Niagara
2637  Jasmine Perry             =  -1.88      110  |   -0.08 1595 |   -1.81 2916 |  -19.29 2606 |  Loyola Chicago
2638  Samiya Jones              =  -1.89      108  |   -0.55 2084 |   -1.34 2777 |  -18.84 2591 |  Belmont
2639  Jayda Maves               =  -1.89      137  |   -1.69 2885 |   -0.20 1783 |  -12.24 2220 |  North Dakota
2640  Maria Kealy               =  -1.89      103  |   -0.45 1958 |   -1.44 2827 |  -13.15 2264 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Frode Flos van der Schans =  -1.89       86  |   -1.69 2887 |   -0.20 1773 |  -23.19 2746 |  FIU
2642  Simone Lewis              =  -1.90       73  |   -1.06 2562 |   -0.83 2452 |  -21.58 2684 |  Holy Cross
2643  Tyla Heard                =  -1.90      218  |   -0.88 2423 |   -1.02 2590 |  -14.53 2344 |  Akron
2644  Anna Rodgers              =  -1.91      139  |   -1.36 2759 |   -0.55 2189 |  -26.29 2826 |  Bellarmine
2645  Zala Srot                 =  -1.91      158  |   -0.77 2323 |   -1.15 2683 |  -13.17 2265 |  Fordham
2646  Jesslynn Jalomo           =  -1.92       66  |   -1.23 2674 |   -0.69 2318 |  -29.07 2875 |  UTRGV
2647  Laila Tull                =  -1.92      126  |   -1.56 2851 |   -0.35 1981 |  -15.87 2431 |  Gardner-Webb
2648  Yasmeen Brightwell        =  -1.92       91  |   -0.62 2174 |   -1.30 2758 |  -27.13 2839 |  Presbyterian
2649  Londyn Walker             =  -1.92      156  |   -1.60 2859 |   -0.32 1937 |  -21.59 2685 |  Alabama St.
2650  Kailey Kalet              =  -1.92      129  |   -0.29 1786 |   -1.64 2884 |   -9.86 2093 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Simone Pugh-Greaves       =  -1.92       66  |   -1.66 2879 |   -0.27 1864 |  -30.34 2909 |  New Haven
2652  Taniya Lawson             =  -1.93      108  |   -1.19 2651 |   -0.73 2359 |  -37.63 2988 |  Southern U.
2653  Kennedy Moore             =  -1.93       76  |   -0.84 2383 |   -1.09 2639 |  -28.78 2867 |  Montana
2654  Jaida Helm                =  -1.93      139  |   -0.50 2013 |   -1.43 2820 |  -28.39 2861 |  Delaware St.
2655  Mallory McQuietor         =  -1.93      140  |   -1.12 2607 |   -0.81 2435 |  -20.99 2664 |  Denver
2656  Nalah Smith               =  -1.93      131  |   -1.63 2869 |   -0.31 1924 |  -12.59 2241 |  Brown
2657  Maliyah Lofton            =  -1.94      123  |   -2.04 2958 |   +0.10 1427 |   -9.25 2045 |  Mercer
2658  NiYonna Asbelle           =  -1.95      186  |   -1.76 2902 |   -0.18 1751 |  -17.96 2542 |  UNC Asheville
2659  Zoe Newland               =  -1.95      192  |   -0.58 2117 |   -1.37 2794 |  -17.26 2499 |  Southeast Mo. St.
2660  Carlotta Cocuzza          =  -1.95       61  |   -0.58 2126 |   -1.37 2791 |  -26.41 2828 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Hillary Offing            =  -1.95       95  |   -0.87 2410 |   -1.08 2630 |  -20.52 2650 |  Valparaiso
2662  Jah'Naesia Spiers         =  -1.96       81  |   -1.48 2810 |   -0.48 2114 |  -18.92 2595 |  Mercer
2663  Jakyra Jackson            =  -1.96      160  |   -1.14 2617 |   -0.82 2439 |  -18.68 2583 |  Ark.-Pine Bluff
2664  Reese Downey              =  -1.96      230  |   -1.39 2769 |   -0.57 2205 |  -20.44 2646 |  FDU
2665  Mason Borcherding         =  -1.96       81  |   -0.87 2411 |   -1.09 2634 |   -9.97 2102 |  Boise St.
2666  Karsyn Norman             =  -1.96      209  |   -0.50 2006 |   -1.47 2833 |  -18.18 2555 |  Ball St.
2667  Sidney Skrobot            =  -1.96       75  |   -1.96 2940 |   -0.00 1552 |  -18.43 2563 |  Western Ill.
2668  Raimi McCrary             =  -1.96       68  |   +0.18 1338 |   -2.14 2998 |  -12.19 2218 |  Abilene Christian
2669  Peyton Olufson            =  -1.97       93  |   -0.44 1944 |   -1.53 2852 |  -12.45 2231 |  Saint Louis
2670  Oliwia Pelka              =  -1.98      155  |   -0.14 1644 |   -1.83 2926 |  -22.68 2726 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Hailey Buckman            =  -1.98      213  |   -0.28 1782 |   -1.70 2893 |  -17.50 2515 |  Southeast Mo. St.
2672  Yonta Vaughn              =  -1.98      174  |   -1.55 2845 |   -0.43 2065 |  -31.55 2930 |  Morgan St.
2673  Janiya Murphy             =  -1.98       58  |   -0.53 2054 |   -1.45 2829 |  -50.71 3050 |  Prairie View
2674  Myka Perry                =  -1.99      119  |   -0.88 2419 |   -1.11 2653 |  -20.42 2644 |  SFA
2675  Deniya Thornton           =  -1.99      123  |   -1.31 2728 |   -0.68 2313 |  -36.50 2974 |  Southern U.
2676  Macy Wike                 =  -1.99       62  |   -0.02 1528 |   -1.97 2965 |  -23.85 2762 |  USC Upstate
2677  MADDIE.PENNEY             =  -1.99      125  |   -0.94 2471 |   -1.05 2606 |  -24.57 2781 |  UT Martin
2678  Lily Esparza              =  -1.99       61  |   -1.01 2521 |   -0.98 2569 |  -36.85 2981 |  Denver
2679  Mariah Reed-Jones         =  -2.00       89  |   -1.27 2703 |   -0.73 2356 |  -30.15 2904 |  Mississippi Val.
2680  Gabby Sweeney             =  -2.00      158  |   -1.80 2906 |   -0.20 1785 |  -11.56 2188 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Paula Acin                =  -2.01       74  |   -2.06 2962 |   +0.06 1473 |  -26.22 2824 |  FIU
2682  Olivia Hilliard           =  -2.01       88  |   -1.04 2540 |   -0.98 2562 |  -16.74 2474 |  East Carolina
2683  Lina Fimbo                =  -2.01      123  |   -1.30 2715 |   -0.72 2343 |  -25.69 2805 |  UTRGV
2684  Megan Sias                =  -2.02      149  |   -0.39 1896 |   -1.62 2876 |  -24.22 2773 |  Stonehill
2685  Rosie Akot                =  -2.02       86  |   -1.43 2788 |   -0.59 2228 |  -27.92 2855 |  Long Beach St.
2686  Dallas Pierce             =  -2.02       69  |   -0.86 2405 |   -1.16 2689 |  -32.50 2946 |  Delaware St.
2687  Kyera Thornsbury          =  -2.03      134  |   -0.69 2241 |   -1.34 2780 |  -14.98 2373 |  Jacksonville St.
2688  Lanae Riley               =  -2.03      185  |   -0.70 2259 |   -1.33 2775 |  -19.31 2608 |  Morehead St.
2689  Sophia Zufelt             =  -2.03      141  |   -0.85 2399 |   -1.18 2700 |  -18.23 2557 |  Utah Tech
2690  Maya Layton               =  -2.03      161  |   -1.70 2889 |   -0.33 1954 |  -24.88 2788 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Erika Mace                =  -2.03      203  |   -0.88 2415 |   -1.16 2690 |  -18.56 2574 |  San Jose St.
2692  Noemi Arvai               =  -2.04      141  |   -1.26 2695 |   -0.78 2387 |  -20.73 2654 |  Long Beach St.
2693  Kennedi Alexander         =  -2.04      164  |   -0.91 2448 |   -1.13 2666 |  -21.59 2686 |  Lamar University
2694  Nykira Arrington          =  -2.05       66  |   -1.30 2721 |   -0.74 2367 |  -30.10 2901 |  Queens (NC)
2695  Kinley Paterson           =  -2.05       83  |   -0.73 2283 |   -1.32 2773 |  -20.39 2642 |  USC Upstate
2696  Grace Okih                =  -2.05      100  |   -0.78 2327 |   -1.28 2749 |  -28.94 2870 |  Wright St.
2697  Tocarra Johnson           =  -2.05       61  |   -1.27 2700 |   -0.79 2404 |  -23.74 2761 |  Winthrop
2698  CC Quigley                =  -2.06       63  |   -1.54 2839 |   -0.53 2164 |  -25.26 2798 |  Lipscomb
2699  Avery Simmons             =  -2.06       93  |   -0.81 2362 |   -1.25 2743 |  -14.50 2343 |  Loyola Maryland
2700  Jailynn Clayton           =  -2.07      171  |   -1.68 2883 |   -0.39 2020 |  -27.47 2846 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jarius Powers             =  -2.07      182  |   -1.67 2880 |   -0.40 2036 |  -16.16 2446 |  Lindenwood
2702  Sidni Middleton           =  -2.08      141  |   -0.38 1883 |   -1.70 2892 |  -21.24 2671 |  UT Martin
2703  Paige Engels              =  -2.08       69  |   -1.04 2549 |   -1.04 2597 |  -28.94 2871 |  Cornell
2704  Yves Cox                  =  -2.09       76  |   -1.11 2598 |   -0.97 2560 |  -31.98 2936 |  N.C. A&T
2705  Kambili Nelson            =  -2.09       91  |   -0.96 2488 |   -1.13 2664 |  -29.01 2873 |  Mississippi Val.
2706  Mylee Guinn               =  -2.09      113  |   -1.87 2918 |   -0.22 1800 |   +1.27 1321 |  Rice
2707  Dalanna Carter            =  -2.10      216  |   -0.74 2301 |   -1.35 2785 |   -8.80 2023 |  Old Dominion
2708  Nevaeh Wingate            =  -2.10      125  |   -2.40 3005 |   +0.29 1187 |  -14.56 2346 |  NIU
2709  Amanda Baumgarte          =  -2.10      183  |   -1.54 2843 |   -0.56 2197 |   -7.98 1975 |  Manhattan
2710  Celina Vilcinskas         =  -2.10      137  |   -1.93 2933 |   -0.17 1739 |  -24.25 2775 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Keanna Coburn             =  -2.11       86  |   -1.01 2518 |   -1.10 2649 |  -32.27 2941 |  Mississippi Val.
2712  Lexi Castator             =  -2.11      125  |   -1.19 2644 |   -0.93 2532 |  -15.18 2386 |  USC Upstate
2713  Karrell Greene            =  -2.12       75  |   -0.93 2468 |   -1.19 2703 |  -31.39 2927 |  Alabama St.
2714  Asha Walker               =  -2.12       75  |   -1.29 2713 |   -0.83 2453 |  -31.92 2935 |  A&M-Corpus Christi
2715  Ella Pelletier            =  -2.13      211  |   -0.45 1961 |   -1.68 2886 |  -19.14 2601 |  Stonehill
2716  Merit Innocent            =  -2.13      167  |   -0.55 2085 |   -1.58 2860 |  -30.49 2911 |  Morgan St.
2717  Kenaya Klintman           =  -2.13      178  |   -0.69 2249 |   -1.44 2826 |  -12.97 2253 |  Georgia St.
2718  Kaila Richards            =  -2.14       70  |   -0.17 1669 |   -1.97 2966 |  -19.77 2623 |  Bucknell
2719  Claudia Crespo Sanchez    =  -2.14      160  |   -1.04 2545 |   -1.10 2646 |  -25.60 2803 |  Merrimack
2720  Shaneka Campbell          =  -2.14       73  |   -0.60 2145 |   -1.54 2853 |  -15.38 2398 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Stella Allison            =  -2.15      172  |   -1.37 2761 |   -0.78 2392 |  -24.14 2769 |  Northwestern St.
2722  Brooke Murrell            =  -2.15      148  |   -1.10 2582 |   -1.05 2607 |  -22.79 2733 |  Denver
2723  Amarah Streiff            =  -2.15      135  |   -1.45 2795 |   -0.69 2324 |  -15.02 2375 |  Colgate
2724  Yazmin Edwards            =  -2.15      111  |   -1.63 2871 |   -0.52 2160 |  -13.94 2316 |  UMass Lowell
2725  Gwendlyn McGrew           =  -2.15      173  |   -0.54 2068 |   -1.61 2871 |  -17.27 2500 |  UIW
2726  Danaeja Romero- Ah Sam    =  -2.16      149  |   -0.85 2393 |   -1.31 2766 |  -15.16 2382 |  Georgia St.
2727  Draya Wacker              =  -2.16      110  |   -0.48 1986 |   -1.69 2889 |  -11.64 2195 |  Weber St.
2728  Mariah Hardy              =  -2.16      109  |   -1.36 2760 |   -0.80 2417 |   -8.96 2030 |  Bucknell
2729  Ne'vaeh Buntley           =  -2.17      134  |   -0.17 1678 |   -1.99 2972 |  -21.90 2695 |  Jackson St.
2730  Peyton Wohlford           =  -2.17      100  |   -1.21 2666 |   -0.95 2547 |  -21.23 2670 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Jaela Smith               =  -2.17      132  |   -1.04 2546 |   -1.13 2665 |  -29.69 2894 |  Alcorn
2732  Natiah Nelson             =  -2.17      185  |   -1.54 2842 |   -0.63 2272 |  -10.05 2112 |  Toledo
2733  Jordan Jackson            =  -2.17      182  |   -0.28 1776 |   -1.89 2949 |  -27.27 2842 |  Houston Christian
2734  Amaya Harris              =  -2.18      133  |   -1.16 2633 |   -1.01 2586 |  -32.19 2938 |  N.C. Central
2735  Colleen Besachio          =  -2.18       95  |   -0.96 2491 |   -1.22 2720 |  -17.25 2498 |  Rider
2736  Olivia Alvarez            =  -2.18      223  |   -0.79 2335 |   -1.39 2807 |   -9.29 2049 |  Maine
2737  Claudia Marina Gonzalez   =  -2.18      168  |   -1.50 2822 |   -0.68 2315 |  -22.09 2703 |  Merrimack
2738  Ophelia Powell            =  -2.19       62  |   -1.53 2834 |   -0.66 2294 |  -27.47 2847 |  Wyoming
2739  Danyelle London           =  -2.19       79  |   -1.11 2591 |   -1.09 2635 |   -9.52 2065 |  UIC
2740  Nevaeh Dickman            =  -2.20      261  |   -0.80 2357 |   -1.39 2805 |  -15.54 2407 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Emerson Thompson          =  -2.20      168  |   -1.14 2620 |   -1.06 2611 |  -18.67 2582 |  Campbell
2742  Taylor Swanson            =  -2.20      120  |   -1.34 2747 |   -0.86 2479 |  -23.35 2753 |  UC Riverside
2743  Cece Bonner               =  -2.20      169  |   -0.47 1980 |   -1.73 2903 |  -18.01 2546 |  Oakland
2744  Ane Valle                 =  -2.21      158  |   -1.22 2668 |   -0.99 2573 |  -22.02 2700 |  FDU
2745  Mahogany Cottingham       =  -2.21      120  |   -2.53 3022 |   +0.32 1152 |  -29.98 2899 |  Delaware St.
2746  Rhianna Battles           =  -2.22       93  |   -1.15 2625 |   -1.07 2619 |  -27.54 2849 |  Jackson St.
2747  Bray'ana Miles            =  -2.22      179  |   -1.90 2923 |   -0.33 1942 |  -18.33 2560 |  Coppin St.
2748  Aaliyah Youngblood        =  -2.22      203  |   -0.34 1837 |   -1.89 2947 |   -5.88 1838 |  Indiana St.
2749  Jordan Brooks             =  -2.23       78  |   -1.87 2919 |   -0.37 1992 |  -25.29 2799 |  Gardner-Webb
2750  Fleur Gamal               =  -2.24      108  |   -2.10 2968 |   -0.14 1705 |  -19.82 2625 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jolie Mantz               =  -2.24      104  |   -1.23 2679 |   -1.01 2585 |  -17.44 2510 |  South Alabama
2752  Tiauna King               =  -2.24      133  |   -1.81 2908 |   -0.44 2070 |  -20.38 2641 |  Troy
2753  Lihi Azouri               =  -2.26      118  |   -0.82 2367 |   -1.44 2824 |  -17.61 2523 |  Saint Mary's (CA)
2754  Morgan Boyd               =  -2.26      114  |   -0.34 1836 |   -1.92 2955 |  -25.92 2810 |  McNeese
2755  Chloe Sisco               =  -2.27      101  |   -1.67 2881 |   -0.59 2229 |  -24.91 2790 |  Chicago St.
2756  Remy Hearn                =  -2.27      164  |   -0.83 2378 |   -1.43 2822 |  -28.06 2859 |  Houston Christian
2757  Liem Bastekar             =  -2.27       73  |   -1.34 2744 |   -0.93 2526 |  -37.01 2985 |  Niagara
2758  Olivia Borsutzki          =  -2.28      194  |   -2.03 2957 |   -0.24 1832 |  -22.95 2741 |  Merrimack
2759  Aitana Rosello Lopez      =  -2.28       63  |   -0.97 2495 |   -1.31 2768 |  -34.08 2957 |  Utah St.
2760  Arene Iyekekpolor         =  -2.29      110  |   -1.21 2664 |   -1.08 2626 |  -30.91 2919 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Kayla Solomon             =  -2.29      151  |   -2.02 2956 |   -0.26 1862 |  -11.28 2176 |  UMass Lowell
2762  Madison Johnson           =  -2.29       86  |   -1.99 2949 |   -0.30 1903 |  -27.10 2838 |  CSU Bakersfield
2763  NyAsia McKelvey           =  -2.29      128  |   -2.36 3002 |   +0.07 1465 |  -18.36 2561 |  Central Conn. St.
2764  Julia Webster             =  -2.30      127  |   -1.58 2855 |   -0.72 2346 |  -24.21 2772 |  Stonehill
2765  Jana Nogues               =  -2.30      188  |   -1.18 2642 |   -1.12 2658 |  -16.72 2473 |  Valparaiso
2766  Isys Dunphy               =  -2.30       65  |   -1.50 2819 |   -0.80 2419 |  -29.92 2896 |  Central Conn. St.
2767  Kyori Lloyd               =  -2.30      113  |   -1.73 2893 |   -0.57 2210 |  -23.35 2752 |  UC Riverside
2768  Skyla Mastronardi         =  -2.31      108  |   -1.27 2705 |   -1.03 2594 |  -15.82 2426 |  William & Mary
2769  Meja Jägerskog            =  -2.31      101  |   -0.03 1544 |   -2.27 3008 |  -12.87 2251 |  Vermont
2770  Adlee Blacklock           =  -2.31      193  |   -0.93 2466 |   -1.38 2799 |  -20.37 2639 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Annika Corcoran           =  -2.31      133  |   -1.59 2857 |   -0.72 2345 |  -12.29 2225 |  Cleveland St.
2772  Shun'teria Anumele        =  -2.31      101  |   -1.20 2657 |   -1.11 2656 |  -26.11 2818 |  Alabama A&M
2773  Kaelyn Flowers            =  -2.32      145  |   -0.52 2035 |   -1.80 2914 |  -17.12 2489 |  Kennesaw St.
2774  Aliyah Collins            =  -2.32      192  |   -0.32 1821 |   -2.00 2973 |  -32.34 2943 |  Southeastern La.
2775  Ana Conde                 =  -2.32       79  |   -0.46 1964 |   -1.86 2942 |  -32.00 2937 |  Denver
2776  Kristen Johnson           =  -2.32      131  |   -0.85 2391 |   -1.47 2835 |  -25.84 2807 |  Florida A&M
2777  Mia Jordan                =  -2.32      116  |   -1.15 2630 |   -1.17 2694 |  -18.71 2586 |  Fla. Atlantic
2778  Olivia Poulivaati         =  -2.32      134  |   -0.91 2447 |   -1.41 2815 |  -21.46 2679 |  Nevada
2779  Giselle Dogan             =  -2.33       80  |   -1.33 2738 |   -1.00 2580 |  -18.48 2567 |  SIUE
2780  Izabella Asp              =  -2.34      117  |   -0.84 2388 |   -1.50 2842 |  -14.18 2329 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Annarose Tyre             =  -2.34      215  |   -0.45 1962 |   -1.89 2948 |  -14.95 2370 |  West Florida
2782  Kenedie Haruna            =  -2.34      137  |   -1.26 2696 |   -1.08 2632 |  -24.02 2767 |  Niagara
2783  Kaylani Polk              =  -2.35      163  |   -1.15 2624 |   -1.20 2710 |  -20.39 2643 |  UC Riverside
2784  Paris Locke               =  -2.35      145  |   -1.87 2916 |   -0.48 2120 |  -23.32 2750 |  N.C. A&T
2785  Haylie Adamski            =  -2.36      183  |   -1.94 2938 |   -0.42 2052 |  -13.59 2293 |  Lafayette
2786  Azjah Reeves              =  -2.36      126  |   -1.40 2773 |   -0.96 2554 |  -24.11 2768 |  Presbyterian
2787  Jessica Wangolo           =  -2.37       63  |   -1.29 2712 |   -1.08 2631 |  -42.31 3024 |  Le Moyne
2788  Wesleigh Fergsuon         =  -2.37      100  |   -0.90 2439 |   -1.47 2834 |  -31.63 2931 |  Mount St. Mary's
2789  Makayla Roberson          =  -2.37      183  |   -1.42 2786 |   -0.95 2546 |  -21.06 2666 |  Samford
2790  Aaliyah Gayles            =  -2.37      165  |   -0.77 2325 |   -1.60 2865 |  -26.07 2817 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kayten Donley             =  -2.37      267  |   -0.62 2179 |   -1.75 2909 |  -18.09 2551 |  Oral Roberts
2792  London Gamble             =  -2.38      148  |   -1.34 2748 |   -1.04 2595 |  -20.99 2665 |  UC Riverside
2793  Mani Piljevic             =  -2.39      146  |   -1.56 2849 |   -0.83 2451 |  -17.16 2490 |  Fla. Atlantic
2794  Juliana Aragon            =  -2.39      158  |   +0.07 1457 |   -2.46 3026 |  -15.17 2384 |  Cal St. Fullerton
2795  Allia von Schlegell       =  -2.39      184  |   -1.19 2647 |   -1.20 2714 |  -17.20 2493 |  Valparaiso
2796  Cadence Dykstra           =  -2.39      275  |   -2.34 2998 |   -0.06 1617 |  -14.64 2351 |  Lindenwood
2797  Kamryn McLaurin           =  -2.40      164  |   -1.37 2762 |   -1.03 2592 |  -22.80 2735 |  UTRGV
2798  Alyssa Bowen              =  -2.41      142  |   -0.85 2396 |   -1.56 2857 |  -19.68 2622 |  Utah Tech
2799  Hannah Smith              =  -2.41      172  |   -1.06 2558 |   -1.35 2783 |  -22.01 2699 |  Troy
2800  Mya Mayberry              =  -2.41       83  |   -1.04 2542 |   -1.37 2793 |  -22.26 2710 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Dalayja Hurt-Floyd        =  -2.41      117  |   -1.63 2870 |   -0.78 2396 |  -40.58 3008 |  Southern U.
2802  Daniella Matus            =  -2.41       98  |   -0.60 2140 |   -1.82 2920 |  -23.98 2765 |  Delaware
2803  Hana Abdel Aal            =  -2.42      126  |   -1.00 2510 |   -1.42 2816 |  -32.21 2939 |  Bellarmine
2804  Mia Brockmeyer            =  -2.42       59  |   -1.55 2844 |   -0.87 2481 |  -31.91 2933 |  Colgate
2805  Lilah Turnbull            =  -2.43      138  |   -2.17 2977 |   -0.26 1847 |  -32.96 2948 |  Central Mich.
2806  Indiya Bowen              =  -2.43      202  |   -1.39 2770 |   -1.04 2596 |  -17.79 2536 |  Ark.-Pine Bluff
2807  Kayla Sullivan            =  -2.44       75  |   -1.05 2550 |   -1.39 2802 |  -29.18 2879 |  Kennesaw St.
2808  Kendall Dykstra           =  -2.44      135  |   -0.73 2282 |   -1.71 2895 |  -21.08 2667 |  Utah Tech
2809  Abby Price                =  -2.44      106  |   -1.32 2734 |   -1.12 2661 |  -20.87 2658 |  Maine
2810  Camryn Golston            =  -2.45      130  |   +0.74  812 |   -3.19 3056 |  -17.69 2530 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Shaine Parker             =  -2.45       89  |   -1.57 2852 |   -0.89 2497 |  -42.84 3028 |  Southeastern La.
2812  Myla Benton               =  -2.46       96  |   -1.50 2820 |   -0.95 2548 |  -13.93 2314 |  Temple
2813  Aretha Linger             =  -2.46      167  |   -1.33 2736 |   -1.13 2670 |  -21.99 2698 |  Presbyterian
2814  Ahmani Klabunde           =  -2.46      100  |   -0.53 2055 |   -1.93 2957 |  -27.28 2843 |  Queens (NC)
2815  Kate Allard               =  -2.46      192  |   -0.38 1875 |   -2.08 2987 |  -10.03 2110 |  Boston U.
2816  Olivia Smith              =  -2.47      228  |   -0.79 2343 |   -1.68 2888 |  -20.45 2648 |  UT Martin
2817  Helen Holley              =  -2.48      103  |   -0.41 1914 |   -2.07 2985 |  -27.82 2850 |  Ball St.
2818  Lexi Salazar              =  -2.48      138  |   -1.16 2632 |   -1.32 2772 |  -16.26 2449 |  American
2819  Iriona Gravley            =  -2.48      107  |   -0.91 2450 |   -1.57 2858 |  -35.87 2969 |  FDU
2820  Kaylynn Janes             =  -2.49      126  |   -2.40 3006 |   -0.08 1649 |  -22.68 2725 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Saoirse Smart             =  -2.50       80  |   -1.71 2892 |   -0.79 2401 |  -31.29 2926 |  Presbyterian
2822  Angel Wilkinson           =  -2.50      177  |   -2.63 3030 |   +0.13 1393 |  -15.64 2412 |  Grambling
2823  Eryn McKinzie             =  -2.51      125  |   -0.22 1716 |   -2.29 3010 |  -41.05 3012 |  Southeastern La.
2824  Saray White               =  -2.51       86  |   -0.59 2138 |   -1.92 2954 |  -25.21 2797 |  CSUN
2825  Lydia Cajuste             =  -2.51       68  |   -1.02 2526 |   -1.49 2839 |  -32.45 2945 |  SFA
2826  Elle Stone                =  -2.51       63  |   -0.47 1982 |   -2.04 2980 |  -36.80 2979 |  Delaware
2827  Alecia Doyle              =  -2.52      138  |   -1.98 2944 |   -0.53 2171 |  -14.65 2352 |  NIU
2828  Grace Lanier              =  -2.52      195  |   -0.94 2470 |   -1.58 2861 |  -13.70 2301 |  Georgia St.
2829  Cici Hernandez            =  -2.52      178  |   -0.67 2223 |   -1.85 2936 |  -16.48 2460 |  Mercyhurst
2830  Teniesha Clarke           =  -2.52      136  |   -0.74 2304 |   -1.78 2910 |  -20.23 2636 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kyleigh Brown             =  -2.52      232  |   -0.36 1866 |   -2.16 3001 |  -15.01 2374 |  Portland St.
2832  Praise Matthews           =  -2.53       81  |   -2.40 3007 |   -0.12 1688 |  -36.74 2978 |  Le Moyne
2833  ADENA.WEBSTER             =  -2.53      153  |   -1.82 2909 |   -0.71 2334 |  -17.17 2491 |  South Carolina St.
2834  Acacia Hayes              =  -2.53      149  |   -1.19 2645 |   -1.34 2781 |  -25.96 2812 |  Utah St.
2835  Ashari Cassell            =  -2.54       99  |   -0.53 2052 |   -2.01 2975 |  -23.06 2744 |  Cal St. Fullerton
2836  Payton Futch              =  -2.55      109  |   -1.61 2866 |   -0.93 2535 |  -21.52 2682 |  Little Rock
2837  Kaylee Ward               =  -2.55      137  |   -0.72 2274 |   -1.84 2927 |  -25.96 2813 |  Oral Roberts
2838  Lauren Walker             =  -2.55       99  |   -1.50 2815 |   -1.06 2610 |  -23.91 2764 |  UNI
2839  Neta Mayshar              =  -2.55      103  |   -1.41 2779 |   -1.14 2679 |  -14.08 2323 |  Vermont
2840  Julieta Ceja              =  -2.56      197  |   -1.54 2840 |   -1.02 2591 |  -14.78 2362 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kenadi Banks              =  -2.56       96  |   -1.11 2600 |   -1.45 2830 |  -40.91 3010 |  N.C. Central
2842  Dylan Swindle             =  -2.58      158  |   -0.15 1648 |   -2.42 3023 |  -16.41 2459 |  Cal St. Fullerton
2843  Reese Roggenburk          =  -2.58      180  |   -1.24 2684 |   -1.34 2779 |  -22.46 2717 |  Stonehill
2844  LeAire Nicks              =  -2.59       95  |   -1.37 2764 |   -1.22 2722 |  -22.72 2729 |  Norfolk St.
2845  Layke Fields              =  -2.59       77  |   -2.55 3025 |   -0.04 1596 |  -28.18 2860 |  Mercyhurst
2846  Candela Garcia-Escribano  =  -2.60      240  |   -2.45 3011 |   -0.15 1710 |  -20.81 2657 |  Stetson
2847  Jasmine Felton            =  -2.61      261  |   -1.01 2519 |   -1.60 2866 |  -15.75 2419 |  Campbell
2848  Amy Pateman               =  -2.62       84  |   -1.09 2575 |   -1.53 2851 |  -29.42 2885 |  UC Riverside
2849  Mihjae Hayes              =  -2.62      224  |   -1.91 2925 |   -0.72 2342 |  -30.17 2905 |  Morgan St.
2850  Janette Aarnio            =  -2.62      197  |   -0.90 2435 |   -1.73 2900 |  -22.50 2719 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Achol Agok                =  -2.63      169  |   -2.90 3046 |   +0.27 1219 |  -10.42 2133 |  UMass Lowell
2852  Ashley Buragas            =  -2.63      138  |   -1.56 2847 |   -1.08 2625 |  -30.28 2906 |  Le Moyne
2853  Chloe Gannon              =  -2.65      123  |   -1.35 2749 |   -1.30 2761 |  -21.95 2697 |  Southern Ind.
2854  Taryn Thompson            =  -2.65       72  |   -2.16 2973 |   -0.49 2129 |  -29.57 2892 |  Gardner-Webb
2855  Erica Hall                =  -2.65      202  |   -1.34 2742 |   -1.31 2763 |  -16.02 2439 |  Mercyhurst
2856  Valentina Vrcan           =  -2.65      176  |   -1.41 2776 |   -1.24 2738 |  -15.15 2381 |  Central Conn. St.
2857  Heidi Smith               =  -2.66      215  |   -1.52 2831 |   -1.14 2673 |  -20.19 2633 |  Morehead St.
2858  Taziya Harris             =  -2.66      103  |   -1.27 2701 |   -1.39 2804 |  -26.74 2833 |  Alabama A&M
2859  Avery Blue                =  -2.66       86  |   -2.07 2963 |   -0.59 2231 |  -38.09 2993 |  Wagner
2860  Mariam Alowonle           =  -2.67       64  |   -1.99 2950 |   -0.67 2311 |  -39.70 3001 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Dessirae Ulmer            =  -2.67       77  |   -0.79 2338 |   -1.88 2946 |  -41.24 3014 |  Cal Poly
2862  Avary Brewer              =  -2.67       70  |   -1.86 2915 |   -0.81 2425 |  -38.38 2994 |  Samford
2863  Nyodie Guerard            =  -2.67      152  |   -2.16 2974 |   -0.51 2155 |  -29.48 2888 |  Mount St. Mary's
2864  Tove Caesar               =  -2.68      138  |   -1.26 2698 |   -1.41 2814 |  -33.08 2950 |  Houston Christian
2865  Sara Basaran              =  -2.68      166  |   -1.02 2530 |   -1.65 2885 |  -25.91 2809 |  Northern Ky.
2866  Jawelle Daquin            =  -2.68      108  |   -2.22 2982 |   -0.46 2091 |  -38.70 2995 |  Central Mich.
2867  Hana Predojevic           =  -2.68      186  |   -0.58 2119 |   -2.10 2992 |  -20.21 2635 |  Campbell
2868  Safiyah Sugapong          =  -2.68       85  |   -1.48 2807 |   -1.20 2711 |  -30.35 2910 |  Denver
2869  Jah'Nae Stevens           =  -2.69       91  |   -0.90 2437 |   -1.79 2913 |  -25.45 2800 |  Central Conn. St.
2870  Rayne Durant              =  -2.69      163  |   -1.49 2811 |   -1.20 2713 |  -13.84 2309 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Abigail Shoff             =  -2.69      176  |   -1.14 2623 |   -1.55 2856 |  -16.11 2444 |  Saint Mary's (CA)
2872  Madison Holden            =  -2.70      178  |   -1.08 2574 |   -1.62 2872 |  -16.31 2452 |  Grambling
2873  Rylan Buschell            =  -2.70      147  |   -2.42 3009 |   -0.28 1879 |  -34.88 2961 |  Central Mich.
2874  Marley Jeffers            =  -2.70      170  |   -2.24 2985 |   -0.46 2103 |  -29.73 2895 |  UMES
2875  Joy Osigwe                =  -2.70      109  |   -0.65 2198 |   -2.06 2982 |  -23.91 2763 |  Fordham
2876  Janai Jordan              =  -2.71      155  |   -1.98 2945 |   -0.72 2351 |  -19.49 2620 |  West Florida
2877  Kailyn Berry              =  -2.72      114  |   -0.98 2496 |   -1.74 2907 |  -26.76 2834 |  Long Beach St.
2878  Sydnie Rodriguez          =  -2.72      143  |   -1.82 2910 |   -0.90 2508 |  -25.20 2796 |  San Jose St.
2879  Jada Bates                =  -2.73      154  |   -1.79 2905 |   -0.93 2539 |  -23.56 2757 |  N.C. A&T
2880  Erin Henry                =  -2.73      144  |   -1.97 2941 |   -0.76 2374 |  -21.27 2673 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Marina Artero             =  -2.74      221  |   -1.32 2731 |   -1.42 2817 |  -21.85 2692 |  Evansville
2882  Makylah Moore             =  -2.74      175  |   -1.01 2523 |   -1.73 2901 |  -30.12 2902 |  UMES
2883  Lucia Chico Fernandez     =  -2.74       67  |   -1.00 2513 |   -1.74 2908 |  -40.18 3005 |  Long Beach St.
2884  Katarina Veljovic         =  -2.75      174  |   -1.49 2814 |   -1.25 2744 |  -29.22 2881 |  Niagara
2885  Nikki Stanic              =  -2.75       89  |   -1.40 2775 |   -1.35 2782 |  -37.18 2986 |  Houston Christian
2886  Mireia Jurado             =  -2.76      207  |   -1.15 2629 |   -1.61 2869 |  -15.07 2377 |  Loyola Chicago
2887  Ebere Egbirika            =  -2.76      121  |   -1.31 2729 |   -1.45 2831 |  -29.08 2876 |  Saint Peter's
2888  Janessa Williams          =  -2.77      222  |   -1.53 2838 |   -1.24 2734 |  -19.17 2604 |  LIU
2889  JADORE.HAYES.HAYES        =  -2.77       89  |   -1.77 2903 |   -1.00 2579 |  -23.31 2748 |  South Carolina St.
2890  Tanavia Turpin            =  -2.78      168  |   -1.98 2943 |   -0.80 2415 |  -21.51 2681 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Alexis Swillis            =  -2.78      146  |   -1.91 2926 |   -0.87 2482 |  -22.52 2720 |  Nevada
2892  Avari Berry               =  -2.78      223  |   -1.41 2777 |   -1.38 2795 |  -20.97 2662 |  McNeese
2893  Raven LeXander            =  -2.78      135  |   -2.37 3003 |   -0.41 2046 |  -25.04 2794 |  Stetson
2894  Tyler Jones               =  -2.78      171  |   -1.19 2643 |   -1.60 2863 |  -25.47 2802 |  UT Martin
2895  Taliah Martin             =  -2.79       68  |   -1.99 2947 |   -0.80 2408 |  -38.88 2996 |  Troy
2896  Konstantina Mantziori     =  -2.80      188  |   -1.45 2793 |   -1.35 2784 |  -18.58 2577 |  Lindenwood
2897  Nevaeh Williams           =  -2.80      138  |   -2.26 2989 |   -0.54 2175 |  -30.76 2917 |  Central Mich.
2898  Madison Bush-Lewis        =  -2.80      136  |   -2.29 2995 |   -0.51 2150 |  -18.48 2569 |  Winthrop
2899  Kati Ollilainen           =  -2.81      207  |   -2.23 2983 |   -0.58 2220 |  -18.08 2549 |  Wyoming
2900  Laila Hankerson           =  -2.82      152  |   -1.92 2932 |   -0.90 2505 |  -17.67 2528 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Makayla Legette           =  -2.83      130  |   -1.63 2872 |   -1.19 2707 |  -19.37 2612 |  Gardner-Webb
2902  Jahzara Leamon            =  -2.83       71  |   -2.33 2997 |   -0.50 2138 |  -47.15 3041 |  Morgan St.
2903  Aliza Murray              =  -2.83      129  |   -2.25 2988 |   -0.58 2214 |  -32.26 2940 |  UMES
2904  Taylor Donaldson          =  -2.83      157  |   -1.69 2886 |   -1.14 2677 |  -22.07 2702 |  Wyoming
2905  Laura Vera Ramirez        =  -2.83      153  |   -1.99 2948 |   -0.84 2464 |  -20.68 2652 |  New Haven
2906  DeAvion Wilson            =  -2.84      223  |   -0.99 2507 |   -1.84 2933 |  -32.61 2947 |  Texas Southern
2907  Kiyla Fowler              =  -2.84      111  |   -1.11 2597 |   -1.73 2904 |  -29.50 2890 |  Mount St. Mary's
2908  Karmen McDuffie           =  -2.84       76  |   -1.21 2665 |   -1.64 2883 |  -42.46 3026 |  Mount St. Mary's
2909  Lily Deng Lual            =  -2.85       92  |   -2.19 2978 |   -0.65 2292 |  -41.43 3015 |  Niagara
2910  Tahjae Hawes              =  -2.85      122  |   -0.92 2453 |   -1.94 2959 |  -19.34 2609 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Ella Meabon               =  -2.85      182  |   -2.24 2986 |   -0.61 2252 |  -15.78 2421 |  Colgate
2912  Summer Davis              =  -2.86      201  |   -2.30 2996 |   -0.57 2200 |  -29.50 2889 |  Central Mich.
2913  Amaya Shaw                =  -2.87      112  |   -1.62 2868 |   -1.25 2740 |  -26.18 2821 |  UNC Asheville
2914  Lamaria Estridge          =  -2.88      168  |   -0.43 1935 |   -2.45 3025 |  -20.66 2651 |  Saint Peter's
2915  Lea Nadolny               =  -2.88      140  |   -2.65 3032 |   -0.23 1818 |  -21.28 2674 |  ULM
2916  CHASE.THOMAS              =  -2.88      172  |   -2.58 3028 |   -0.30 1906 |  -13.10 2261 |  South Carolina St.
2917  Gianna Nichols            =  -2.89      163  |   -1.26 2697 |   -1.62 2877 |  -29.47 2887 |  Le Moyne
2918  Breana Delaney            =  -2.89      159  |   -1.53 2837 |   -1.36 2788 |  -25.66 2804 |  Stonehill
2919  Jayden Terry              =  -2.89      183  |   -0.68 2229 |   -2.22 3005 |  -24.70 2784 |  Wright St.
2920  Jada Johnson              =  -2.92       59  |   -0.56 2098 |   -2.36 3018 |  -45.64 3036 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Nina Višnjevac            =  -2.92      148  |   -0.26 1755 |   -2.66 3040 |  -18.90 2593 |  American
2922  Shiriah Harris            =  -2.92       89  |   -2.48 3014 |   -0.45 2085 |  -24.81 2787 |  Gardner-Webb
2923  Kendal Moxey              =  -2.96      151  |   -1.06 2559 |   -1.90 2951 |  -30.51 2912 |  Le Moyne
2924  Sophia Ross               =  -2.97       70  |   -1.94 2936 |   -1.04 2598 |  -33.60 2953 |  UNC Asheville
2925  Evelyn Freeman            =  -2.98      138  |   -1.14 2622 |   -1.84 2928 |  -21.56 2683 |  Tennessee Tech
2926  Kristen Kelly             =  -3.00      229  |   -2.38 3004 |   -0.62 2260 |  -22.70 2727 |  Merrimack
2927  Gaia Castelli             =  -3.00      141  |   -0.91 2446 |   -2.09 2989 |  -29.34 2884 |  Northern Ky.
2928  Keona McGee               =  -3.01      190  |   -1.00 2511 |   -2.01 2977 |  -22.59 2722 |  Chicago St.
2929  Grecia Ferrer Leal        =  -3.02      202  |   -2.87 3044 |   -0.15 1713 |  -14.39 2340 |  FIU
2930  Favour Anyaele            =  -3.03      154  |   -2.46 3012 |   -0.57 2202 |  -26.97 2836 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Tacko Sy                  =  -3.03       70  |   -1.52 2828 |   -1.52 2848 |  -45.11 3035 |  Bellarmine
2932  Sydney Huskey             =  -3.04       83  |   -1.42 2783 |   -1.62 2873 |  -41.53 3016 |  LIU
2933  Kaitlyn Adams             =  -3.05      155  |   -1.86 2914 |   -1.19 2705 |  -38.89 2997 |  Texas Southern
2934  Bailey Burns              =  -3.06      132  |   -2.65 3033 |   -0.41 2041 |  -43.48 3031 |  Texas Southern
2935  Keelie Kronberger         =  -3.08      187  |   -1.46 2799 |   -1.62 2875 |  -21.66 2688 |  Oral Roberts
2936  Lauren Nelson             =  -3.10      125  |   -1.36 2758 |   -1.74 2906 |  -35.60 2966 |  Alcorn
2937  Avery Kelley              =  -3.10      219  |   -0.60 2144 |   -2.50 3030 |  -22.60 2723 |  Evansville
2938  Jada Landers              =  -3.10      158  |   -2.00 2952 |   -1.10 2647 |  -35.60 2967 |  Texas Southern
2939  Hannah Fields             =  -3.11      175  |   -2.57 3026 |   -0.54 2182 |  -30.77 2918 |  Houston Christian
2940  Agatha Agba               =  -3.11      110  |   -1.50 2817 |   -1.61 2870 |  -35.20 2963 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jaida Cameron             =  -3.15       98  |   -1.56 2848 |   -1.59 2862 |  -38.91 2998 |  UMES
2942  Dzenifera Rieksta         =  -3.15      126  |   -1.90 2924 |   -1.26 2746 |  -33.19 2951 |  Northern Ky.
2943  Jayla Koser               =  -3.17      150  |   -1.48 2808 |   -1.69 2890 |  -32.29 2942 |  Mount St. Mary's
2944  Cadence Johnson           =  -3.17      111  |   -1.83 2911 |   -1.34 2778 |  -25.47 2801 |  UAlbany
2945  Gabrielle Edo             =  -3.18      150  |   -1.36 2757 |   -1.82 2921 |  -40.01 3003 |  LSU New Orleans
2946  Laia Monclova             =  -3.18      209  |   -1.45 2792 |   -1.73 2905 |  -22.93 2739 |  Denver
2947  Liz Udeze                 =  -3.19      108  |   -1.18 2641 |   -2.00 2974 |  -24.62 2783 |  Hawaii
2948  Dacarra Ward              =  -3.19      175  |   -1.07 2570 |   -2.12 2995 |  -23.32 2751 |  Southeast Mo. St.
2949  Yasmine Djibril           =  -3.19      159  |   -2.60 3029 |   -0.59 2225 |  -18.18 2554 |  Canisius
2950  Triniti Ralston           =  -3.20      114  |   -2.01 2953 |   -1.19 2706 |  -36.61 2976 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Victoria Baker            =  -3.20      205  |   -1.36 2756 |   -1.84 2932 |  -23.31 2747 |  Denver
2952  Asia Keels                =  -3.22      116  |   -2.14 2972 |   -1.08 2628 |  -22.12 2704 |  Norfolk St.
2953  Janna Dauer               =  -3.22       59  |   -1.70 2890 |   -1.52 2850 |  -49.40 3047 |  Wagner
2954  Joi Williams              =  -3.24      203  |   -2.98 3048 |   -0.26 1860 |  -24.16 2771 |  Merrimack
2955  Ja'la Douglas             =  -3.25      163  |   -1.01 2522 |   -2.24 3006 |  -30.02 2900 |  Mississippi Val.
2956  Lenora Nkangwen           =  -3.25       85  |   -1.87 2920 |   -1.38 2797 |  -43.58 3032 |  Mount St. Mary's
2957  LaNicia Parker            =  -3.25      179  |   -2.70 3035 |   -0.55 2187 |  -21.32 2675 |  UNC Asheville
2958  Tajenae Gooden            =  -3.26      208  |   -0.59 2136 |   -2.66 3042 |  -37.24 2987 |  LSU New Orleans
2959  Alana Shields             =  -3.26       62  |   -0.71 2267 |   -2.55 3033 |  -62.96 3057 |  Prairie View
2960  Jadaya Branch             =  -3.26      161  |   -0.98 2497 |   -2.29 3009 |  -39.01 2999 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Shani Clark               =  -3.27       71  |   -1.85 2912 |   -1.43 2819 |  -54.12 3053 |  Morgan St.
2962  Sydney Postell            =  -3.28       70  |   -1.33 2739 |   -1.94 2962 |  -48.43 3046 |  Le Moyne
2963  Nahia Esnaola             =  -3.28      112  |   -1.68 2882 |   -1.60 2867 |  -36.23 2971 |  Wagner
2964  Ixana Winters             =  -3.28      225  |   -1.30 2716 |   -1.99 2971 |  -26.02 2815 |  Mississippi Val.
2965  Solene Jackson            =  -3.30       69  |   -2.67 3034 |   -0.63 2267 |  -36.54 2975 |  Jacksonville St.
2966  Clara Glad                =  -3.30      236  |   -2.10 2967 |   -1.21 2715 |  -19.95 2627 |  Eastern Ill.
2967  Alisha Nunley             =  -3.31      130  |   -2.79 3042 |   -0.51 2153 |  -42.09 3022 |  Southern U.
2968  Becca Milon               =  -3.31      149  |   -1.46 2797 |   -1.85 2938 |  -26.56 2830 |  Northwestern St.
2969  Nicole Willardson         =  -3.32      116  |   -1.52 2829 |   -1.80 2915 |  -17.57 2519 |  Weber St.
2970  Blessing Teamer           =  -3.33       79  |   -1.87 2917 |   -1.47 2832 |  -34.46 2959 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Zainab Olalekan           =  -3.34      109  |   -1.41 2780 |   -1.92 2956 |  -13.51 2285 |  UTEP
2972  Kalise Hill               =  -3.34      173  |   -1.48 2809 |   -1.86 2939 |  -31.91 2934 |  UMES
2973  Sophia Priestley          =  -3.37      123  |   -2.17 2976 |   -1.20 2712 |  -35.26 2964 |  Wagner
2974  Dasia Hyams               =  -3.37      196  |   -1.55 2846 |   -1.81 2918 |  -30.29 2907 |  Houston Christian
2975  Mackenzie Joseph          =  -3.39       92  |   -2.54 3023 |   -0.85 2466 |  -48.38 3045 |  LSU New Orleans
2976  Chloe Crawford            =  -3.39      123  |   -1.58 2853 |   -1.81 2917 |  -39.95 3002 |  N.C. Central
2977  Shaniyah McCarthy         =  -3.39      106  |   -0.70 2261 |   -2.69 3044 |  -36.94 2982 |  Florida A&M
2978  Natalie Huff              =  -3.40      158  |   -0.22 1714 |   -3.18 3055 |  -38.02 2990 |  Southeastern La.
2979  Kennedy Coles             =  -3.41      148  |   -1.35 2754 |   -2.06 2983 |  -30.99 2921 |  Niagara
2980  Sarah Hurley              =  -3.42      171  |   -0.67 2221 |   -2.75 3046 |  -15.89 2433 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Krystal Haddock           =  -3.48      159  |   -2.34 2999 |   -1.14 2676 |  -26.20 2823 |  Presbyterian
2982  Skylah Kemp               =  -3.50      197  |   -1.38 2765 |   -2.12 2997 |  -30.12 2903 |  Delaware St.
2983  Katie Leonard             =  -3.51      128  |   -0.92 2452 |   -2.59 3037 |  -22.46 2718 |  Cornell
2984  Yar Manyiel               =  -3.52       93  |   -2.29 2993 |   -1.24 2735 |  -36.30 2973 |  Southeast Mo. St.
2985  Jade Campbell             =  -3.55      130  |   -1.94 2935 |   -1.62 2874 |  -36.83 2980 |  Niagara
2986  Maddy Tauro               =  -3.57       85  |   -2.35 3000 |   -1.21 2718 |  -45.75 3037 |  Cal Poly
2987  Leigha Acoff              =  -3.58      105  |   -1.76 2897 |   -1.82 2923 |  -40.80 3009 |  Bellarmine
2988  Phoena Dadson             =  -3.59      103  |   -2.05 2960 |   -1.54 2854 |  -39.09 3000 |  Stonehill
2989  Corynne Hauser            =  -3.61      127  |   -1.02 2528 |   -2.59 3036 |  -22.32 2713 |  Kent St.
2990  Iva Cholakoska            =  -3.61      155  |   -1.93 2934 |   -1.68 2887 |  -33.98 2956 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Marianah Achol            =  -3.62      165  |   -2.53 3020 |   -1.09 2636 |  -43.21 3030 |  Texas Southern
2992  Lillian Merow             =  -3.62       90  |   -0.80 2351 |   -2.82 3050 |  -51.10 3051 |  Southeastern La.
2993  Shania Nichols            =  -3.65      155  |   -1.26 2694 |   -2.39 3020 |  -20.71 2653 |  Kennesaw St.
2994  Sierra Chambers           =  -3.65      172  |   -1.64 2874 |   -2.01 2976 |  -23.31 2749 |  Nevada
2995  Zara Sestan               =  -3.66      187  |   -2.75 3038 |   -0.91 2517 |  -31.05 2924 |  Charleston So.
2996  Mazzy O'Brien             =  -3.67      156  |   -2.79 3041 |   -0.88 2483 |  -27.15 2840 |  Chicago St.
2997  Kayce Hyman               =  -3.70      138  |   -1.92 2931 |   -1.78 2912 |  -36.63 2977 |  Bellarmine
2998  Anaja Hall                =  -3.73       93  |   -2.36 3001 |   -1.37 2792 |  -56.13 3056 |  Southern U.
2999  Nicora Patrick            =  -3.74      111  |   -1.91 2927 |   -1.83 2925 |  -27.86 2853 |  Central Conn. St.
3000  Fatime Seck               =  -3.75       63  |   -1.12 2604 |   -2.64 3039 |  -53.95 3052 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Maya McCorkle             =  -3.77      189  |   -2.51 3018 |   -1.26 2748 |  -31.25 2925 |  Delaware St.
3002  Eli Clark                 =  -3.77      167  |   -1.95 2939 |   -1.82 2922 |  -32.39 2944 |  Le Moyne
3003  Sophie Locatelli          =  -3.77      249  |   -2.75 3040 |   -1.02 2589 |  -23.02 2743 |  Stetson
3004  Rylee Sagester            =  -3.78      192  |   -1.07 2571 |   -2.71 3045 |  -27.23 2841 |  Wright St.
3005  Noelle Hubert             =  -3.79      160  |   -2.16 2975 |   -1.63 2881 |  -31.45 2928 |  Northern Ky.
3006  Coumba Keita              =  -3.79      108  |   -2.85 3043 |   -0.94 2544 |  -42.56 3027 |  Bellarmine
3007  Sami Mancini              =  -3.80      169  |   -1.89 2922 |   -1.91 2952 |  -31.05 2923 |  Utah St.
3008  Sierra Patricio           =  -3.81      191  |   -1.97 2942 |   -1.84 2930 |  -25.75 2806 |  Saint Peter's
3009  Jacque Giron              =  -3.86       65  |   -1.39 2768 |   -2.47 3027 |  -66.99 3059 |  Prairie View
3010  Jayden Scott              =  -3.87      220  |   -1.34 2745 |   -2.53 3032 |  -24.35 2778 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jamie Kent                =  -3.89      219  |   -1.94 2937 |   -1.95 2963 |  -25.03 2792 |  Merrimack
3012  Genesis Schneeberg        =  -3.89      191  |   -1.58 2856 |   -2.31 3014 |  -22.70 2728 |  Campbell
3013  Kaylie Carr               =  -3.96       73  |   -1.45 2794 |   -2.51 3031 |  -63.69 3058 |  Prairie View
3014  Alivia Landy              =  -4.00      136  |   -2.91 3047 |   -1.09 2637 |  -35.04 2962 |  Wagner
3015  Jazlyn Johnson            =  -4.05       84  |   -1.76 2899 |   -2.29 3012 |  -50.29 3049 |  Alcorn
3016  Niah Rhodes               =  -4.09      168  |   -0.55 2086 |   -3.53 3057 |  -30.57 2913 |  Florida A&M
3017  Kaiden Kreinhagen         =  -4.10      225  |   -2.01 2954 |   -2.09 2990 |  -24.45 2779 |  Evansville
3018  Chrishunti Walker         =  -4.11       88  |   -2.12 2970 |   -1.98 2970 |  -49.43 3048 |  Alcorn
3019  Alyssa Febres             =  -4.13      166  |   -2.05 2961 |   -2.07 2986 |  -27.89 2854 |  Presbyterian
3020  Molly Masingale           =  -4.14      239  |   -2.42 3008 |   -1.72 2898 |  -20.79 2655 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Zaria Hurston             =  -4.15      132  |   -2.52 3019 |   -1.63 2878 |  -47.29 3043 |  Southern U.
3022  Skye Pepp                 =  -4.20      216  |   -1.86 2913 |   -2.35 3016 |  -30.62 2915 |  Delaware St.
3023  Bryana Block              =  -4.24      227  |   -3.15 3051 |   -1.09 2638 |  -28.83 2868 |  Mississippi Val.
3024  Valentina Saric           =  -4.26      142  |   -2.71 3036 |   -1.55 2855 |  -37.00 2984 |  Mount St. Mary's
3025  Nihoa Dunn                =  -4.27      199  |   -1.50 2818 |   -2.77 3049 |  -21.25 2672 |  Portland St.
3026  Kayla Lindsey             =  -4.29      153  |   -3.24 3053 |   -1.05 2605 |  -27.51 2848 |  ULM
3027  Destinie Gordon           =  -4.36      186  |   -1.47 2803 |   -2.89 3053 |  -41.92 3020 |  LSU New Orleans
3028  Jillian Dingler           =  -4.37      230  |   -3.08 3049 |   -1.28 2753 |  -19.35 2611 |  Central Conn. St.
3029  Sofia Ekh                 =  -4.41      190  |   -2.27 2990 |   -2.14 2999 |  -33.50 2952 |  Charleston So.
3030  Michaela Bogans           =  -4.42      193  |   -3.49 3058 |   -0.93 2527 |  -42.35 3025 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Courtney Swider           =  -4.45      175  |   -2.08 2966 |   -2.37 3019 |  -25.87 2808 |  Wofford
3032  Kara Bartels              =  -4.46      142  |   -3.15 3052 |   -1.31 2769 |  -41.96 3021 |  Central Mich.
3033  Jalyn Moore               =  -4.50      243  |   -2.07 2964 |   -2.43 3024 |  -29.16 2878 |  Niagara
3034  Marisa Gant               =  -4.51      185  |   -2.24 2987 |   -2.27 3007 |  -28.72 2866 |  Chicago St.
3035  Natalie Barnes            =  -4.59      132  |   -2.50 3016 |   -2.10 2991 |  -37.00 2983 |  Samford
3036  Lauren Cummings           =  -4.59      158  |   -2.20 2981 |   -2.40 3021 |  -37.74 2989 |  Charleston So.
3037  Eva Andrews               =  -4.61      128  |   -2.14 2971 |   -2.48 3028 |  -40.16 3004 |  Mount St. Mary's
3038  Gianna Ericksen           =  -4.63      151  |   -2.53 3021 |   -2.10 2994 |  -47.68 3044 |  LSU New Orleans
3039  Kenya Ramsey              =  -4.68       98  |   -2.57 3027 |   -2.10 2993 |  -55.56 3055 |  Morgan St.
3040  Jailenn Green             =  -4.69      150  |   -2.50 3017 |   -2.20 3003 |  -41.65 3018 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Aunyai' Deere             =  -4.75      180  |   -2.19 2979 |   -2.56 3034 |  -28.93 2869 |  Chicago St.
3042  Violeta Rojas             =  -4.79      181  |   -2.64 3031 |   -2.15 3000 |  -36.15 2970 |  Niagara
3043  Sophia Edwin              =  -4.81      200  |   -2.20 2980 |   -2.62 3038 |  -41.70 3019 |  LSU New Orleans
3044  Maja Dilen                =  -4.82      115  |   -2.47 3013 |   -2.35 3017 |  -42.27 3023 |  Wright St.
3045  Grace Strickland          =  -4.91      203  |   -3.46 3057 |   -1.45 2828 |  -41.64 3017 |  Texas Southern
3046  Jada Morgan               =  -4.95      116  |   -2.75 3039 |   -2.20 3004 |  -46.20 3039 |  Alcorn
3047  Micah Cooper              =  -4.97      152  |   -0.66 2204 |   -4.32 3059 |  -47.24 3042 |  Southeastern La.
3048  Alana Powell              =  -5.03      161  |   -2.28 2992 |   -2.75 3047 |  -38.05 2992 |  Mount St. Mary's
3049  Mia Carter                =  -5.06      162  |   -2.90 3045 |   -2.16 3002 |  -31.78 2932 |  Chicago St.
3050  Jayla Cornelius           =  -5.08      181  |   -2.49 3015 |   -2.58 3035 |  -46.94 3040 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Sydnei Marshall           =  -5.14      243  |   -2.44 3010 |   -2.69 3043 |  -30.99 2922 |  Mississippi Val.
3052  Rhian Comery              =  -5.16      189  |   -1.51 2826 |   -3.65 3058 |  -44.49 3033 |  LSU New Orleans
3053  Eboni Clay                =  -5.16      198  |   -3.33 3055 |   -1.84 2929 |  -40.97 3011 |  N.C. Central
3054  Shrouq Amer               =  -5.31      188  |   -2.55 3024 |   -2.75 3048 |  -43.04 3029 |  N.C. Central
3055  Joyce Mulumba             =  -5.37      132  |   -2.71 3037 |   -2.66 3041 |  -44.61 3034 |  Mississippi Val.
3056  Victoria Morris           =  -5.80      231  |   -3.40 3056 |   -2.41 3022 |  -40.52 3007 |  N.C. Central
3057  Chardae Rumph             =  -5.96      120  |   -3.10 3050 |   -2.86 3051 |  -54.96 3054 |  Morgan St.
3058  Jisca Bila                =  -6.18      189  |   -3.30 3054 |   -2.88 3052 |  -40.51 3006 |  Niagara
3059  Lana Beslic               =  -6.60      147  |   -3.56 3059 |   -3.04 3054 |  -45.83 3038 |  Wagner
```
