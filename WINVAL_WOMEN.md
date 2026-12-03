# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-02. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 02 Wednesday, 1394 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 76+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.2 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.29      350  |   +5.37    3 |   +3.92    2 |  +51.28    4 |  LSU
   2  JuJu Watkins              =  +8.05      250  |   +4.30   16 |   +3.75    3 |  +37.01   73 |  Southern California
   3  Dallas Loughridge         =  +7.96      245  |   +5.40    2 |   +2.57   49 |  +45.17   18 |  Michigan
   4  Tessa Johnson             =  +7.83      264  |   +4.58   11 |   +3.25   13 |  +34.03  103 |  South Carolina
   5  Breya Cunningham          =  +7.80      223  |   +5.48    1 |   +2.32   79 |  +45.32   16 |  Texas
   6  Jada Williams             =  +7.64      347  |   +4.18   19 |   +3.47    8 |  +48.39    9 |  LSU
   7  Zamareya Jones            =  +7.58      296  |   +4.61    9 |   +2.97   24 |  +38.60   58 |  Louisville
   8  Ajsa Sivka                =  +7.57      201  |   +3.95   32 |   +3.63    4 |  +49.56    6 |  Kentucky
   9  Aubrey Galvan             =  +7.48      280  |   +4.88    6 |   +2.60   47 |  +40.73   42 |  Vanderbilt
  10  Jadyn Wooten              =  +7.26      287  |   +4.58   10 |   +2.67   42 |  +43.08   30 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.15      263  |   +3.73   39 |   +3.43    9 |  +53.94    2 |  LSU
  12  Bryanna Preston           =  +7.01      234  |   +4.90    5 |   +2.11  105 |  +41.54   36 |  Texas
  13  ZaKiyah Johnson           =  +6.70      276  |   +3.61   46 |   +3.09   19 |  +52.17    3 |  LSU
  14  Amiah Hargrove            =  +6.64      175  |   +3.10   80 |   +3.54    7 |  +49.44    7 |  Nebraska
  15  Olivia Olson              =  +6.64      241  |   +4.13   20 |   +2.50   54 |  +42.27   35 |  Michigan
  16  Tianna Thompson           =  +6.62      263  |   +3.88   34 |   +2.75   37 |  +38.98   55 |  Baylor
  17  KK Arnold                 =  +6.61      233  |   +3.68   42 |   +2.93   25 |  +24.52  275 |  UConn
  18  Avery Howell              =  +6.58      231  |   +4.66    7 |   +1.92  161 |  +38.46   59 |  Washington
  19  Jaloni Cambridge          =  +6.53      289  |   +4.46   13 |   +2.07  114 |  +29.21  167 |  Ohio St.
  20  Sahara Williams           =  +6.52      248  |   +3.34   62 |   +3.18   17 |  +39.84   48 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Sienna Betts              =  +6.49      213  |   +2.30  192 |   +4.19    1 |  +34.32   98 |  UCLA
  22  Joyce Edwards             =  +6.47      213  |   +3.65   43 |   +2.82   31 |  +35.33   91 |  South Carolina
  23  Tajianna Roberts          =  +6.46      299  |   +4.47   12 |   +1.99  143 |  +33.95  104 |  Louisville
  24  Kennedy Smith             =  +6.40      239  |   +4.06   24 |   +2.34   77 |  +33.40  111 |  Southern California
  25  Jerzy Robinson            =  +6.40      192  |   +3.99   30 |   +2.40   68 |  +36.66   76 |  South Carolina
  26  Yuting Deng               =  +6.32      256  |   +4.96    4 |   +1.35  367 |  +35.91   84 |  Oklahoma St.
  27  Monique Bobongie          =  +6.30      215  |   +3.50   49 |   +2.80   33 |  +35.43   89 |  Michigan St.
  28  Sarah Strong              =  +6.30      275  |   +3.11   79 |   +3.19   16 |  +19.66  384 |  UConn
  29  Berry Wallace             =  +6.24      180  |   +4.62    8 |   +1.62  273 |  +44.43   20 |  Illinois
  30  Tara Daye                 =  +6.14      326  |   +4.10   22 |   +2.05  126 |  +29.07  171 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Saniyah Hall              =  +6.13      222  |   +3.30   64 |   +2.83   29 |  +35.37   90 |  Southern California
  32  Hannah Hidalgo            =  +6.05      265  |   +4.04   25 |   +2.01  137 |  +34.44   97 |  Notre Dame
  33  Jayda Clark               =  +5.99      249  |   +3.73   40 |   +2.26   85 |  +37.43   66 |  Texas
  34  Donovyn Hunter            =  +5.98      247  |   +3.18   71 |   +2.80   34 |  +29.78  153 |  UCLA
  35  Laila Reynolds            =  +5.95      236  |   +2.64  130 |   +3.31   12 |  +48.50    8 |  LSU
  36  Gal Raviv                 =  +5.93      325  |   +3.47   51 |   +2.46   64 |  +29.71  155 |  Miami (FL)
  37  Te'Yala Delfosse          =  +5.92      234  |   +4.10   21 |   +1.81  196 |  +41.06   39 |  Michigan
  38  Mikayla Blakes            =  +5.90      291  |   +3.15   77 |   +2.76   36 |  +36.20   80 |  Vanderbilt
  39  Addi Mack                 =  +5.90      238  |   +3.21   69 |   +2.69   39 |  +30.94  141 |  Maryland
  40  Syla Swords               =  +5.89      245  |   +3.33   63 |   +2.56   50 |  +40.18   46 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kate Koval                =  +5.86      257  |   +3.64   45 |   +2.22   89 |  +35.96   82 |  Baylor
  42  Addy Nyemchek             =  +5.77      268  |   +4.06   23 |   +1.71  236 |  +29.33  162 |  Indiana
  43  Jovana Popovic            =  +5.76      277  |   +2.76  108 |   +2.99   23 |  +17.80  432 |  UConn
  44  Sayvia Sellers            =  +5.74      217  |   +4.43   14 |   +1.30  403 |  +37.55   63 |  Washington
  45  Agot Makeer               =  +5.73      215  |   +4.00   29 |   +1.73  227 |  +28.43  181 |  South Carolina
  46  Britt Prince              =  +5.73      223  |   +3.65   44 |   +2.07  112 |  +41.15   38 |  Nebraska
  47  Trinity Turner            =  +5.72      302  |   +4.01   26 |   +1.70  239 |  +33.28  114 |  Baylor
  48  Brooklyn Stewart          =  +5.69      168  |   +3.38   58 |   +2.32   80 |  +46.77   13 |  Oklahoma
  49  Riley Nelson              =  +5.68      168  |   +2.13  221 |   +3.55    6 |  +34.54   95 |  Duke
  50  Madison Booker            =  +5.67      256  |   +3.43   55 |   +2.24   88 |  +35.96   83 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Clara Strack              =  +5.60      172  |   +3.15   76 |   +2.45   65 |  +47.75   10 |  Kentucky
  52  Jazzy Davidson            =  +5.55      242  |   +4.29   17 |   +1.26  423 |  +33.06  115 |  Southern California
  53  Liv McGill                =  +5.54      234  |   +3.37   60 |   +2.17   99 |  +37.33   69 |  Oklahoma St.
  54  Emely Rodriguez           =  +5.47      212  |   +1.89  285 |   +3.58    5 |  +25.42  257 |  Syracuse
  55  Jada Eads                 =  +5.35      222  |   +2.66  125 |   +2.69   40 |  +31.73  129 |  Tennessee
  56  Kendall Dudley            =  +5.33      200  |   +3.29   65 |   +2.04  129 |  +42.45   33 |  Michigan
  57  Jessie-May Hall           =  +5.32      220  |   +4.43   15 |   +0.88  663 |  +40.74   41 |  TCU
  58  Imari Berry               =  +5.31      260  |   +4.00   28 |   +1.30  402 |  +35.45   88 |  Louisville
  59  Tilda Trygger             =  +5.30      178  |   +3.70   41 |   +1.60  275 |  +39.83   49 |  Washington
  60  Gabby Minus               =  +5.30      181  |   +2.49  151 |   +2.81   32 |  +37.24   70 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  MiLaysia Fulwiley         =  +5.26      227  |   +2.16  211 |   +3.11   18 |  +47.39   11 |  LSU
  62  Kaylene Smikle            =  +5.25      235  |   +3.09   81 |   +2.15  101 |  +30.19  148 |  Tennessee
  63  LeeLee Bell               =  +5.22      215  |   +1.98  251 |   +3.25   14 |  +38.40   60 |  Oklahoma
  64  Ashlynn Shade             =  +5.21      253  |   +3.46   52 |   +1.75  218 |  +18.52  413 |  UConn
  65  Theryn Hallock            =  +5.17      229  |   +2.70  119 |   +2.47   61 |  +30.91  142 |  Michigan St.
  66  Clara Silva               =  +5.12      226  |   +3.27   66 |   +1.85  184 |  +41.52   37 |  TCU
  67  Gisella Maul              =  +5.11      235  |   +3.24   68 |   +1.87  177 |  +28.66  174 |  California
  68  Toby Fournier             =  +5.08      145  |   +2.56  142 |   +2.52   52 |  +35.69   87 |  Duke
  69  Lanie Grant               =  +5.08      227  |   +4.25   18 |   +0.83  710 |  +40.39   44 |  TCU
  70  Asia Boone                =  +5.07      188  |   +3.18   70 |   +1.89  169 |  +43.37   24 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jenica Lewis              =  +5.06      210  |   +3.98   31 |   +1.08  535 |  +34.29   99 |  Notre Dame
  72  Chloe Kitts               =  +5.05      175  |   +2.78  105 |   +2.27   84 |  +31.22  138 |  South Carolina
  73  Kylee Kitts               =  +5.04      242  |   +2.51  147 |   +2.53   51 |  +28.73  173 |  Ohio St.
  74  Madison St. Rose          =  +5.03      242  |   +3.73   38 |   +1.30  400 |  +33.34  112 |  Notre Dame
  75  Mykelle Richards          =  +4.99      173  |   +1.59  400 |   +3.41   10 |  +39.64   51 |  Alabama
  76  Kate Harpring             =  +4.98      319  |   +2.78  106 |   +2.20   96 |  +14.40  546 |  North Carolina
  77  Amarachi Kimpson          =  +4.97      302  |   +2.65  126 |   +2.32   78 |  +29.08  170 |  Miami (FL)
  78  Diana Collins             =  +4.95      175  |   +2.08  232 |   +2.87   28 |  +44.62   19 |  Kentucky
  79  Chazadi Wright            =  +4.91      296  |   +3.39   57 |   +1.51  303 |  +22.95  301 |  Iowa
  80  Devin Coppinger           =  +4.87      217  |   +4.00   27 |   +0.86  682 |  +34.46   96 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  McKenna Woliczko          =  +4.86      236  |   +3.91   33 |   +0.95  616 |  +26.50  227 |  Iowa
  82  Gretchen Dolan            =  +4.85      144  |   +3.35   61 |   +1.50  313 |  +44.18   23 |  Illinois
  83  Nevaeh Jackson            =  +4.83      280  |   +2.15  212 |   +2.68   41 |  +32.38  120 |  Butler
  84  Favour Nwaedozi           =  +4.83      211  |   +2.63  133 |   +2.20   95 |  +27.97  187 |  Mississippi St.
  85  Courtney Ogden            =  +4.75      153  |   +2.50  148 |   +2.25   87 |  +44.25   22 |  Michigan
  86  Allison Weidner           =  +4.75      152  |   +2.87   96 |   +1.88  175 |  +45.17   17 |  Nebraska
  87  Lara Somfai               =  +4.74      227  |   +2.98   89 |   +1.76  211 |  +40.23   45 |  TCU
  88  Daniela Abies             =  +4.73      202  |   +2.67  123 |   +2.05  123 |  +22.62  315 |  St. John's (NY)
  89  Clara Bielefeld           =  +4.72      192  |   +2.13  218 |   +2.58   48 |  +42.42   34 |  TCU
  90  Mia Woolfolk              =  +4.71      227  |   +2.64  128 |   +2.06  117 |  +37.12   71 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Aaliyah Crump             =  +4.71      172  |   +2.31  190 |   +2.40   71 |  +31.30  137 |  Duke
  92  Alayna West               =  +4.70      246  |   +2.96   92 |   +1.74  224 |  +32.90  116 |  Alabama
  93  Ahnay Adams               =  +4.66      288  |   +2.60  137 |   +2.06  118 |  +28.45  180 |  Miami (FL)
  94  Grace Grocholski          =  +4.66      276  |   +2.45  158 |   +2.21   91 |  +23.48  290 |  Minnesota
  95  Jacy Abii                 =  +4.65      216  |   +2.66  124 |   +1.99  144 |  +33.95  105 |  Notre Dame
  96  Savannah Swords           =  +4.65      180  |   +2.90   95 |   +1.74  222 |  +40.81   40 |  Kentucky
  97  Aaliyah Chavez            =  +4.62      166  |   +2.62  135 |   +2.00  139 |  +36.66   77 |  Oklahoma
  98  Ava Heiden                =  +4.59      231  |   +1.96  262 |   +2.64   45 |  +25.27  260 |  Iowa
  99  Achol Akot                =  +4.57      232  |   +2.84  101 |   +1.73  228 |  +17.59  439 |  North Carolina
 100  Shawnee Nordstrom         =  +4.57      231  |   +2.63  134 |   +1.94  157 |  +22.03  328 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tianna Chambers           =  +4.55      240  |   +2.59  138 |   +1.97  149 |  +32.15  125 |  Alabama
 102  KK Bransford              =  +4.50      216  |   +2.29  195 |   +2.22   90 |  +27.01  205 |  UCLA
 103  Oluchi Okananwa           =  +4.48      197  |   +3.55   47 |   +0.93  627 |  +29.60  159 |  Maryland
 104  Samyha Suffren            =  +4.48      196  |   +2.91   94 |   +1.57  284 |  +31.30  136 |  Virginia Tech
 105  Delaney Thomas            =  +4.45      148  |   +1.94  268 |   +2.50   55 |  +33.54  109 |  Duke
 106  Jordyn Jackson            =  +4.44      151  |   +2.78  107 |   +1.66  258 |  +32.61  117 |  Maryland
 107  Zya Vann                  =  +4.42      182  |   +2.74  110 |   +1.68  247 |  +36.97   74 |  Texas
 108  Kennedy Blair             =  +4.42      234  |   +2.98   90 |   +1.44  332 |  +28.48  179 |  Michigan St.
 109  Ashlyn Watkins            =  +4.41      177  |   +2.44  160 |   +1.97  146 |  +31.21  139 |  South Carolina
 110  Jada Richard              =  +4.39      256  |   +1.99  248 |   +2.40   70 |  +22.04  327 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jess-Mine Zodia           =  +4.39      170  |   +2.47  152 |   +1.92  162 |  +34.68   94 |  Miami (FL)
 112  Cearah Parchment          =  +4.39      142  |   +2.73  112 |   +1.66  257 |  +43.32   26 |  Illinois
 113  Mackenly Randolph         =  +4.38      183  |   +3.77   37 |   +0.61  899 |  +33.53  110 |  Louisville
 114  Marta Llompart            =  +4.38      280  |   +3.15   75 |   +1.22  448 |  +23.76  287 |  Houston
 115  Malia Samuels             =  +4.35      275  |   +2.15  215 |   +2.21   92 |  +26.45  229 |  Indiana
 116  Giselle Janowski          =  +4.31      168  |   +1.90  280 |   +2.41   67 |  +28.15  185 |  Wisconsin
 117  Amari Whiting             =  +4.31      223  |   +1.83  311 |   +2.48   59 |  +25.44  256 |  Iowa
 118  Ashlyn Koupal             =  +4.30      168  |   +2.97   91 |   +1.33  387 |  +39.44   52 |  Nebraska
 119  Uche Izoje                =  +4.29      255  |   +2.36  174 |   +1.93  160 |  +20.26  368 |  Syracuse
 120  Nene Ndiaye               =  +4.29      294  |   +2.84  102 |   +1.45  331 |  +29.50  161 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Camille Williams          =  +4.28      107  |   +3.16   73 |   +1.12  507 |  +50.97    5 |  TCU
 122  Taylor Feldman            =  +4.26      157  |   +2.19  206 |   +2.07  115 |  +25.64  252 |  High Point
 123  Brihanna Crittendon       =  +4.24      149  |   +1.19  575 |   +3.04   22 |  +37.40   68 |  Texas
 124  Sofia Ceppellotti         =  +4.21      283  |   +2.29  193 |   +1.92  163 |  +26.56  226 |  Texas St.
 125  Solè Williams             =  +4.18      239  |   +3.02   87 |   +1.16  481 |  +24.56  274 |  Florida St.
 126  Jessica Dimaro            =  +4.18      198  |   +1.57  406 |   +2.62   46 |  +29.70  156 |  Virginia Tech
 127  Carys Baker               =  +4.17      233  |   +2.38  172 |   +1.79  203 |  +34.05  102 |  Louisville
 128  Maddie Webber             =  +4.14      119  |   +2.38  169 |   +1.75  219 |  +43.14   28 |  Illinois
 129  Taliyah Henderson         =  +4.13      219  |   +2.06  235 |   +2.07  116 |  +27.95  188 |  Clemson
 130  Libby Fandel              =  +4.12      267  |   +2.56  143 |   +1.56  287 |  +12.17  638 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Rashunda Jones            =  +4.12      248  |   +2.15  214 |   +1.97  147 |  +26.92  209 |  Arizona St.
 132  Chloe Briggs              =  +4.11      224  |   +2.58  140 |   +1.53  299 |  +18.03  424 |  California Baptist
 133  Taylor Stremlow           =  +4.09      184  |   +2.85   99 |   +1.24  435 |  +26.91  210 |  Iowa
 134  Laci Steele               =  +4.09      204  |   +1.01  667 |   +3.08   20 |  +26.11  235 |  Wisconsin
 135  Desiree Wooten            =  +4.08      331  |   +2.73  111 |   +1.35  366 |  +13.77  567 |  NC State
 136  Elif Istanbulluoglu       =  +4.07      186  |   +1.79  329 |   +2.29   82 |  +34.88   92 |  Louisville
 137  Destiny Jackson           =  +4.07       80  |   +2.35  178 |   +1.72  232 |  +59.04    1 |  Illinois
 138  Leila Wells               =  +4.06      218  |   +1.86  300 |   +2.20   94 |  +28.53  175 |  Virginia Tech
 139  Meredith Mayes            =  +4.04      153  |   +2.44  159 |   +1.60  277 |  +24.78  267 |  Abilene Christian
 140  Sara Okeke                =  +4.04      176  |   +3.41   56 |   +0.63  884 |  +33.83  106 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Naomi White               =  +4.04      197  |   +3.15   74 |   +0.88  665 |  +26.61  222 |  Tennessee
 142  Khamil Pierre             =  +4.03      307  |   +2.82  104 |   +1.20  455 |  +14.10  561 |  NC State
 143  Naomi Jones               =  +4.02      195  |   +2.08  230 |   +1.94  158 |  +30.75  144 |  Alabama
 144  Zakiya Stephenson         =  +4.02      262  |   +1.50  429 |   +2.52   53 |  +14.55  537 |  James Madison
 145  Timea Gardiner            =  +4.02      195  |   +2.19  207 |   +1.83  192 |  +28.23  184 |  UCLA
 146  Alex-Anne Bessette        =  +3.99      178  |   +3.44   54 |   +0.55  954 |  +27.80  189 |  Iowa St.
 147  Blanca Quinonez           =  +3.99      217  |   +1.08  627 |   +2.91   26 |  +15.59  503 |  UConn
 148  Adriana Díaz              =  +3.96      170  |   +3.78   36 |   +0.18 1326 |  +29.69  157 |  Ohio St.
 149  Kiyomi McMiller           =  +3.96      282  |   +2.49  150 |   +1.47  324 |  +12.67  616 |  Florida
 150  Chyra Evans               =  +3.95      233  |   +2.31  188 |   +1.64  268 |  +20.93  355 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jade Tillman              =  +3.94      168  |   +2.47  153 |   +1.47  323 |  +27.01  206 |  Ole Miss
 152  Talaysia Cooper           =  +3.93      213  |   +1.10  622 |   +2.83   30 |  +21.93  330 |  Ole Miss
 153  Reese Beaty               =  +3.93      247  |   +2.08  231 |   +1.85  187 |  +22.78  308 |  Mississippi St.
 154  McKinna Brackens          =  +3.92      242  |   +2.68  122 |   +1.24  437 |  +26.79  216 |  Arizona St.
 155  Taliah Scott              =  +3.89      306  |   +3.16   72 |   +0.73  791 |  +29.06  172 |  Baylor
 156  Vernell Atamah            =  +3.89      181  |   +2.01  243 |   +1.89  171 |  +38.78   56 |  Vanderbilt
 157  Audi Crooks               =  +3.89      262  |   +2.64  131 |   +1.26  426 |  +30.11  149 |  Oklahoma St.
 158  Tamar Singer              =  +3.89      285  |   +0.84  788 |   +3.05   21 |  +30.05  150 |  Butler
 159  Laila Hull                =  +3.87      175  |   +1.38  475 |   +2.49   58 |  +20.31  367 |  North Carolina
 160  Saniya Jackson            =  +3.87      239  |   +1.47  440 |   +2.40   69 |  +31.67  130 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Bri McDaniel              =  +3.87      171  |   +1.81  324 |   +2.06  119 |  +24.79  266 |  Maryland
 162  Ashley Sofilkanich        =  +3.85      128  |   +1.95  264 |   +1.90  168 |  +45.54   15 |  Michigan
 163  Sienna Harvey             =  +3.85      284  |   +2.00  245 |   +1.85  185 |  +21.52  341 |  Iowa St.
 164  Zahirah Walton            =  +3.84      233  |   +1.89  288 |   +1.96  153 |  +16.39  476 |  West Virginia
 165  Alana Obianozie           =  +3.84      195  |   +1.83  312 |   +2.00  138 |  +21.40  344 |  Louisiana Tech
 166  Fadima Tall               =  +3.83      290  |   +2.71  117 |   +1.12  511 |   +9.63  754 |  Princeton
 167  Amori Jarrett             =  +3.82      146  |   +2.15  213 |   +1.67  252 |  +22.30  318 |  Rhode Island
 168  Logan Nissley             =  +3.80      106  |   +1.94  271 |   +1.86  181 |  +43.29   27 |  Nebraska
 169  Ryann Bennett             =  +3.79      158  |   +3.37   59 |   +0.42 1069 |  +32.08  126 |  Southern California
 170  Kenzie Hare               =  +3.79      301  |   +2.14  216 |   +1.65  264 |  +24.61  271 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Stailee Heard             =  +3.77      310  |   +2.84  100 |   +0.93  628 |  +26.81  215 |  Oklahoma St.
 172  Jana Sallman              =  +3.77      162  |   +1.30  524 |   +2.47   63 |  +16.02  493 |  Grand Canyon
 173  Avary Cain                =  +3.74      273  |   +3.08   82 |   +0.66  856 |  +21.53  340 |  Oregon
 174  Bella Hines               =  +3.74      182  |   +1.99  247 |   +1.75  220 |  +39.76   50 |  TCU
 175  Aaliyah Guyton            =  +3.74      147  |   +3.06   83 |   +0.68  839 |  +37.10   72 |  Illinois
 176  Melissa Guillet           =  +3.74      184  |   +2.69  120 |   +1.04  546 |  +24.42  277 |  Mississippi St.
 177  Brynn McGaughy            =  +3.73      191  |   +2.45  156 |   +1.27  415 |  +34.09  101 |  Washington
 178  Brooklyn Meyer            =  +3.73      215  |   +3.53   48 |   +0.20 1301 |   +8.53  807 |  South Dakota St.
 179  Fatou Diakite             =  +3.72      243  |   +2.72  115 |   +1.00  585 |  +16.38  477 |  South Fla.
 180  Kate Sears                =  +3.71      172  |   +2.12  222 |   +1.59  278 |  +31.54  134 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Meredith Venner           =  +3.70      157  |   +2.56  141 |   +1.14  494 |  +36.89   75 |  Pittsburgh
 182  Taryn Barbot              =  +3.69      305  |   +2.42  163 |   +1.27  416 |  +27.14  201 |  Pittsburgh
 183  Milou van Vliet           =  +3.67      103  |   +2.43  161 |   +1.25  431 |  +25.34  258 |  Fairfield
 184  Tjasa Turnsek             =  +3.67      251  |   +1.94  269 |   +1.73  229 |  +22.66  312 |  Iowa St.
 185  Karlee White              =  +3.67      324  |   +2.85   97 |   +0.81  721 |   +9.38  768 |  Harvard
 186  Olivia Jones              =  +3.65      330  |   +2.46  155 |   +1.19  462 |   +9.60  756 |  Harvard
 187  Mia Pauldo                =  +3.64      375  |   +2.98   88 |   +0.66  855 |  +22.21  321 |  Rutgers
 188  Tori Oehrlein             =  +3.64      165  |   +3.14   78 |   +0.50 1007 |  +27.18  200 |  Minnesota
 189  Filipa Barros             =  +3.63      279  |   +2.33  183 |   +1.30  408 |  +17.56  442 |  Utah
 190  Macie Arzner              =  +3.62      159  |   +1.89  286 |   +1.73  230 |  +33.61  107 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Maya Makalusky            =  +3.61      209  |   +2.37  173 |   +1.24  436 |  +28.51  178 |  Indiana
 192  Reese Ross                =  +3.61      263  |   +1.85  306 |   +1.76  210 |  +31.49  135 |  Baylor
 193  Maddi Stewart             =  +3.61      127  |   +0.95  705 |   +2.66   43 |  +42.81   32 |  Nebraska
 194  Jordan Lee                =  +3.61      240  |   +1.77  334 |   +1.84  190 |  +25.03  262 |  South Carolina
 195  Mackenzie Nelson          =  +3.60      280  |   +0.25 1232 |   +3.35   11 |  +23.01  300 |  Clemson
 196  Elodie Lutbert            =  +3.60      221  |   +2.73  113 |   +0.87  674 |  +25.87  241 |  Houston
 197  Natalie Potts             =  +3.59      161  |   +1.93  275 |   +1.66  253 |  +39.39   53 |  Nebraska
 198  Julia Scott               =  +3.59      118  |   +2.27  197 |   +1.32  394 |  +35.87   85 |  Clemson
 199  Sophia Vital              =  +3.59      235  |   +2.20  204 |   +1.38  353 |  +15.26  517 |  Rhode Island
 200  Alexia Weaver             =  +3.59      250  |   +1.86  297 |   +1.72  231 |  +16.33  480 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kambree Taylor            =  +3.58      182  |   +2.11  227 |   +1.47  321 |  +26.11  236 |  BYU
 202  Justine Loubens           =  +3.58       76  |   +1.89  287 |   +1.69  244 |  +47.05   12 |  South Carolina
 203  Kennedy Sanders           =  +3.57      196  |   +1.52  422 |   +2.05  125 |  +19.27  392 |  Colorado
 204  Shaila Nde                =  +3.56      302  |   +2.24  201 |   +1.32  392 |  +13.84  565 |  Kansas St.
 205  Me'Arah O'Neal            =  +3.56      178  |   +1.06  636 |   +2.50   56 |  +39.36   54 |  Kentucky
 206  Brooke Quarles-Daniels    =  +3.53       83  |   +1.47  439 |   +2.06  121 |  +43.12   29 |  South Carolina
 207  Shannon Dowell            =  +3.53      229  |   +1.82  321 |   +1.70  240 |  +23.77  286 |  California
 208  Kathy-Emma Otto           =  +3.52      143  |   +1.57  404 |   +1.95  156 |  +29.93  151 |  Michigan St.
 209  Kennadi Williams          =  +3.51      160  |   +1.61  394 |   +1.90  165 |  +38.62   57 |  Nebraska
 210  Nunu Agara                =  +3.51      202  |   +1.51  425 |   +2.00  140 |  +26.99  207 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Diawna Carter-Hartley     =  +3.51      181  |   +2.64  127 |   +0.86  683 |  +17.43  445 |  Xavier
 212  Divine Tumba              =  +3.51      141  |   +1.85  302 |   +1.65  260 |  +22.81  305 |  West Virginia
 213  Erin Woodson              =  +3.49      214  |   +2.64  129 |   +0.85  692 |  +17.58  440 |  Abilene Christian
 214  Edina Strausz             =  +3.49      227  |   +1.77  335 |   +1.72  234 |  +23.23  295 |  Tulane
 215  Gia Cooke                 =  +3.47      260  |   +2.51  146 |   +0.96  615 |  +14.78  532 |  West Virginia
 216  Jade Weathersby           =  +3.46      204  |   +2.11  226 |   +1.36  365 |  +13.38  578 |  Florida
 217  Leah Macy                 =  +3.46      238  |   +1.83  316 |   +1.63  270 |  +29.24  165 |  Notre Dame
 218  Emily McDonald            =  +3.45      147  |   +2.38  170 |   +1.06  542 |  +37.45   65 |  Kentucky
 219  Lourdes Da Silva Costa    =  +3.43      243  |   +1.76  342 |   +1.67  251 |  +12.56  620 |  George Mason
 220  Kailey Woolston           =  +3.42      265  |   +1.85  303 |   +1.57  282 |  +21.06  353 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jordan Speiser            =  +3.42      220  |   +1.93  274 |   +1.48  317 |  +31.91  128 |  Oklahoma
 222  Tatum Greene              =  +3.41      197  |   +0.97  691 |   +2.44   66 |  +26.79  217 |  Florida St.
 223  Brinley Cannon            =  +3.41      250  |   +1.77  337 |   +1.64  266 |  +21.25  348 |  BYU
 224  Lola Lampley              =  +3.40      159  |   +1.80  325 |   +1.60  276 |  +44.29   21 |  LSU
 225  Autumn Fleary             =  +3.40      155  |   +1.90  281 |   +1.51  306 |  +27.42  196 |  Duke
 226  Ari Long                  =  +3.39      333  |   +2.35  177 |   +1.04  548 |  +17.91  428 |  Oregon
 227  Laia Conesa               =  +3.37      237  |   +2.70  118 |   +0.68  843 |  +18.73  406 |  Utah
 228  Mia Moore                 =  +3.37      257  |   +1.39  474 |   +1.98  145 |  +22.81  306 |  Clemson
 229  Taissa Queiroz            =  +3.37      175  |   +1.59  401 |   +1.78  207 |  +18.11  422 |  North Carolina
 230  Lena Girardi              =  +3.35      262  |   +2.33  184 |   +1.02  565 |  +18.35  416 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Fliss Henderson           =  +3.34      246  |   +1.66  375 |   +1.68  248 |   +6.72  926 |  Columbia
 232  Aaliyah Moore             =  +3.34      159  |   +1.88  289 |   +1.46  328 |  +27.49  194 |  Tennessee
 233  Anna Minaeva              =  +3.34      174  |   +2.20  205 |   +1.14  490 |  +43.00   31 |  LSU
 234  Lucia Yenes               =  +3.33      158  |   +2.38  171 |   +0.95  617 |  +19.30  391 |  San Francisco
 235  Ava Watson                =  +3.33      253  |   +1.54  414 |   +1.78  206 |  +21.84  335 |  Ohio St.
 236  Natalie Kussow            =  +3.33      259  |   +2.31  187 |   +1.01  577 |  +21.61  339 |  Minnesota
 237  Ruby Whitehorn            =  +3.32      220  |   +1.96  258 |   +1.36  363 |  +26.40  230 |  Arizona St.
 238  Janeya Grant              =  +3.32      201  |   +1.21  566 |   +2.10  106 |  +19.01  396 |  St. John's (NY)
 239  Ace Austin                =  +3.31      324  |   +1.88  290 |   +1.43  336 |  +24.52  276 |  Alabama
 240  Aiyana Mitchell           =  +3.31      153  |   +1.61  392 |   +1.71  238 |  +36.17   81 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sara Sambolic             =  +3.30       87  |   +1.85  305 |   +1.46  327 |  +39.92   47 |  Michigan St.
 242  Ehis Etute                =  +3.30      312  |   +3.45   53 |   -0.15 1680 |  +18.82  401 |  Oregon
 243  Alicia Tournebize         =  +3.30       89  |   +1.18  582 |   +2.12  104 |  +43.34   25 |  South Carolina
 244  Anovia Sheals             =  +3.29      313  |   +2.62  136 |   +0.67  846 |   +9.51  761 |  George Mason
 245  Mecailin Marshall         =  +3.29      178  |   +1.52  421 |   +1.76  212 |  +19.32  390 |  Colorado
 246  Rachel Thatcher           =  +3.29      259  |   +2.45  157 |   +0.84  702 |  +12.36  629 |  Penn
 247  Lulu Twidale              =  +3.28      251  |   +1.86  296 |   +1.42  340 |  +23.01  299 |  California
 248  Saniya Burks              =  +3.28      279  |   +1.78  333 |   +1.50  307 |  +24.64  270 |  Texas St.
 249  Mailien Rolf              =  +3.28      252  |   +1.71  355 |   +1.57  286 |  +16.31  481 |  SMU
 250  Gina Garcia               =  +3.27      309  |   +2.53  144 |   +0.74  784 |  +13.41  575 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Madison Francis           =  +3.26      229  |   +2.41  164 |   +0.84  698 |  +21.68  338 |  Mississippi St.
 252  Grace Ezebilo             =  +3.25      304  |   +1.35  502 |   +1.90  167 |  +13.76  568 |  SMU
 253  Rusne Augustinaite        =  +3.25      210  |   +1.36  489 |   +1.88  174 |  +25.49  254 |  Clemson
 254  Olivia Vukosa             =  +3.24      155  |   +0.54  990 |   +2.70   38 |  +18.07  423 |  UConn
 255  Ayanna-Sarai Darrington   =  +3.24      135  |   +2.12  224 |   +1.12  506 |  +32.24  122 |  Arizona St.
 256  Jessica Peterson          =  +3.24      255  |   +1.27  534 |   +1.96  151 |  +14.55  536 |  Auburn
 257  Claire O'Connor           =  +3.23      136  |   +1.95  263 |   +1.28  413 |  +23.52  289 |  Colorado
 258  Trista Fayta              =  +3.23      265  |   +2.32  185 |   +0.91  642 |  +17.32  448 |  Illinois St.
 259  Mary Moses Amaniyo        =  +3.23      202  |   +1.22  564 |   +2.01  135 |  +16.13  488 |  UTEP
 260  Taylor Barbot             =  +3.21      265  |   +2.35  176 |   +0.85  691 |  +27.48  195 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Ky'She Lunan              =  +3.20      263  |   +1.38  481 |   +1.82  194 |  +16.14  486 |  NC State
 262  Keziah Lofton             =  +3.19       99  |   +1.07  631 |   +2.12  103 |  +46.65   14 |  Oklahoma
 263  Sydney Benally            =  +3.18      251  |   +1.64  379 |   +1.54  294 |  +22.08  325 |  BYU
 264  Kymora Johnson            =  +3.17      290  |   +2.72  114 |   +0.45 1044 |  +12.61  618 |  Virginia
 265  Kennedy Cambridge         =  +3.17      276  |   +0.53 1000 |   +2.64   44 |  +21.19  351 |  Ohio St.
 266  Ambrosia Cole             =  +3.17      328  |   +0.87  765 |   +2.29   81 |  +16.01  494 |  Texas Tech
 267  Lili Krasovec             =  +3.16      202  |   +0.96  701 |   +2.21   93 |  +31.64  132 |  Butler
 268  Shania James              =  +3.16      279  |   +1.33  509 |   +1.83  191 |  +14.79  530 |  SMU
 269  Keanna Salave'a           =  +3.15      142  |   +1.11  617 |   +2.05  127 |  +18.64  410 |  Idaho
 270  Nya Smith                 =  +3.13      334  |   +1.73  347 |   +1.40  346 |  +16.20  485 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Trinity Jones             =  +3.13      174  |   +1.85  304 |   +1.28  414 |  +25.90  239 |  Maryland
 272  Rylie Theuerkauf          =  +3.12      204  |   +1.76  339 |   +1.36  364 |  +24.85  264 |  Tennessee
 273  Madison Greene            =  +3.12      190  |   +1.26  542 |   +1.86  182 |  +32.29  121 |  Vanderbilt
 274  Macie Phifer              =  +3.11      175  |   +1.02  661 |   +2.09  108 |  +21.20  350 |  Mississippi St.
 275  Claire Johnson            =  +3.09      236  |   +1.98  253 |   +1.12  512 |  +12.54  622 |  Murray St.
 276  Hope Hassmann             =  +3.09      168  |   +2.16  210 |   +0.93  629 |  +15.20  518 |  Idaho
 277  Grace McCallop            =  +3.09      194  |   +1.08  628 |   +2.01  136 |  +23.36  292 |  Arkansas
 278  Katie Fiso                =  +3.09      366  |   +3.81   35 |   -0.72 2231 |  +16.45  474 |  Oregon
 279  Rhyan Mogel               =  +3.09      181  |   +1.23  555 |   +1.86  183 |  +20.24  369 |  Portland
 280  Shay Bollin               =  +3.08      170  |   +1.97  257 |   +1.11  515 |  +23.99  283 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Bella Flemings            =  +3.07      140  |   +1.94  270 |   +1.13  499 |  +27.24  199 |  Duke
 282  Hannah Chicken            =  +3.07      216  |   +1.37  482 |   +1.69  243 |  +18.74  403 |  Illinois St.
 283  Danyella Mporokoso        =  +3.06      224  |   +2.85   98 |   +0.21 1291 |  +18.74  404 |  Illinois St.
 284  Mara Braun                =  +3.05      269  |   +2.03  242 |   +1.02  566 |  +20.17  370 |  Minnesota
 285  Meeyah Green              =  +3.05      130  |   +1.83  315 |   +1.22  449 |  +30.58  145 |  Clemson
 286  Gianna Corbitt            =  +3.04      211  |   +1.40  471 |   +1.64  267 |  +27.09  203 |  Miami (FL)
 287  Sa'Myah Smith             =  +3.01      195  |   +1.95  267 |   +1.06  543 |  +31.64  131 |  Oklahoma
 288  Cassie Gallagher          =  +3.01      214  |   +2.26  198 |   +0.74  782 |   +7.36  879 |  Marshall
 289  Jayda Brown               =  +3.00      187  |   +0.20 1280 |   +2.79   35 |  +26.27  233 |  Tulane
 290  Cali Smallwood            =  +2.99      115  |   +1.83  317 |   +1.17  475 |  +29.84  152 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Katie Collins             =  +2.99      241  |   +2.40  166 |   +0.59  916 |  +11.78  654 |  Penn
 292  Arisa Ihara               =  +2.97      276  |   +2.17  209 |   +0.80  733 |  +15.67  501 |  Richmond
 293  Milan Brown               =  +2.97      319  |   +0.08 1416 |   +2.89   27 |  +15.14  519 |  Georgia
 294  Kennedie Shuler           =  +2.97      265  |   +2.05  236 |   +0.92  640 |   +8.65  802 |  Oregon St.
 295  Addison Bjorn             =  +2.96      128  |   +2.58  139 |   +0.38 1115 |  +36.45   79 |  Texas
 296  Lauren Olsen              =  +2.96      227  |   +2.30  191 |   +0.66  858 |  +14.95  523 |  California Baptist
 297  Olivia Hutcherson         =  +2.96      258  |   +1.28  530 |   +1.68  250 |   +7.34  880 |  Princeton
 298  Lay Fantroy               =  +2.95      249  |   +1.10  624 |   +1.85  186 |  +24.57  272 |  Texas St.
 299  Isimenme Ozzy-Momodu      =  +2.95      141  |   +1.93  276 |   +1.02  570 |  +34.82   93 |  Oklahoma
 300  Anete Adler               =  +2.94      106  |   +1.96  259 |   +0.98  602 |  +27.14  202 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Emilee Fox                =  +2.94      212  |   +3.26   67 |   -0.32 1867 |   +7.20  892 |  South Dakota St.
 302  Qadence Samuels           =  +2.93      304  |   +2.29  194 |   +0.64  868 |  +11.22  676 |  NC State
 303  Mya Babbitt               =  +2.92      212  |   +2.09  229 |   +0.83  704 |  +23.24  294 |  Iowa St.
 304  Candy Edokpaigbe          =  +2.92      234  |   +1.05  641 |   +1.87  178 |  +14.09  562 |  San Francisco
 305  Aneisha Scott             =  +2.92      321  |   +2.28  196 |   +0.63  875 |  +14.10  560 |  Richmond
 306  Aaliyah Roberson          =  +2.90      220  |   +2.51  145 |   +0.39 1110 |  +27.71  191 |  Alabama
 307  Nikki Kerstein            =  +2.90      156  |   +1.19  576 |   +1.71  237 |  +25.64  251 |  Wisconsin
 308  Zennia Thomas             =  +2.88      219  |   +2.34  179 |   +0.53  978 |  +25.65  250 |  Rutgers
 309  Alancia Ramsey            =  +2.87      228  |   +1.68  369 |   +1.19  465 |  +26.58  224 |  Pittsburgh
 310  Natasa Tausova            =  +2.86      122  |   +1.82  320 |   +1.04  554 |  +22.01  329 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Mafalda Monteiro          =  +2.83      167  |   +0.82  797 |   +2.01  134 |  +15.06  521 |  Bowling Green
 312  Bree Robinson             =  +2.83      301  |   +0.84  781 |   +1.99  142 |  +10.26  724 |  James Madison
 313  Albina Syla               =  +2.80      163  |   +1.71  358 |   +1.10  522 |  +27.65  193 |  California
 314  Morgan Stewart            =  +2.80      236  |   +2.39  168 |   +0.41 1087 |  +20.63  359 |  Florida St.
 315  Jocelyn Faison            =  +2.80      147  |   +1.15  592 |   +1.65  263 |  +23.96  284 |  Iowa
 316  Elsa Lemmilä              =  +2.80      216  |   +0.40 1108 |   +2.39   73 |  +22.27  319 |  Ohio St.
 317  Kassie Ingram             =  +2.80      180  |   +1.26  543 |   +1.54  293 |   +9.85  744 |  Marshall
 318  Ny'Ceara Pryor            =  +2.80      239  |   +1.40  467 |   +1.39  350 |  +15.53  506 |  St. John's (NY)
 319  Skye Belker               =  +2.79      290  |   +1.25  547 |   +1.54  295 |   +7.79  850 |  Princeton
 320  Taylor Barnes             =  +2.79      258  |   +1.41  461 |   +1.38  356 |  +22.22  320 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Fatmata Janneh            =  +2.78      185  |   +2.22  203 |   +0.56  950 |  +21.86  333 |  Tennessee
 322  Halle Vice                =  +2.77       97  |   +1.36  495 |   +1.42  341 |  +25.98  238 |  Marquette
 323  Alana Reddy               =  +2.76      144  |   +0.68  886 |   +2.08  109 |  +13.41  574 |  Lehigh
 324  Nevaeh Foster             =  +2.76      248  |   +1.83  314 |   +0.93  630 |  +12.22  635 |  UIC
 325  Addison Baxter            =  +2.75      221  |   +0.96  695 |   +1.79  204 |  +16.93  459 |  Miami (OH)
 326  Adeang Ring               =  +2.74      142  |   +1.56  409 |   +1.18  466 |  +18.57  411 |  Virginia
 327  Zoey Ward                 =  +2.74      306  |   +2.75  109 |   -0.02 1522 |  +15.44  509 |  DePaul
 328  Madalena Amaro            =  +2.74      263  |   +0.78  823 |   +1.96  152 |  +14.01  563 |  Monmouth
 329  Judit Valero              =  +2.73      243  |   +0.76  833 |   +1.97  148 |  +29.20  168 |  Butler
 330  Aniya Trent               =  +2.73      183  |   +1.40  472 |   +1.34  379 |  +26.21  234 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Crystal Henderson         =  +2.73      292  |   +1.62  388 |   +1.11  516 |  +22.89  302 |  Texas St.
 332  Kennedy Klick             =  +2.72      121  |   +1.59  399 |   +1.12  504 |  +26.94  208 |  Minnesota
 333  Rainey Welson             =  +2.72      155  |   +0.98  687 |   +1.74  221 |  +28.31  182 |  Maryland
 334  Gracie Merkle             =  +2.72      160  |   +1.37  488 |   +1.35  369 |  +24.56  273 |  Minnesota
 335  Samantha Voll             =  +2.72      157  |   +1.36  494 |   +1.36  362 |  +12.58  619 |  St. Thomas (MN)
 336  Shailyn Pinkney           =  +2.70       84  |   +1.22  565 |   +1.48  319 |  +22.10  324 |  Seton Hall
 337  Sophie Glancey            =  +2.70      245  |   +3.06   84 |   -0.36 1913 |   +9.63  755 |  Santa Clara
 338  Nevaeh Thomas             =  +2.70      256  |   +1.61  389 |   +1.08  533 |  +16.06  491 |  Illinois St.
 339  Khady Leye                =  +2.69      249  |   +3.47   50 |   -0.78 2282 |  +12.21  636 |  NC State
 340  Kennedy Simpson           =  +2.69      144  |   +1.51  424 |   +1.17  474 |  +29.59  160 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Amiya Joyner              =  +2.69      179  |   +2.11  225 |   +0.57  934 |  +30.91  143 |  Louisville
 342  Phoenix Stotijn           =  +2.68      236  |   +1.35  497 |   +1.32  391 |  +14.92  524 |  Auburn
 343  Zania Socka-Nguemen       =  +2.67      216  |   +1.48  434 |   +1.20  460 |  +24.28  280 |  Indiana
 344  Pania Davis               =  +2.66      100  |   +1.80  326 |   +0.87  680 |  +34.16  100 |  Southern California
 345  Saniyah Craig             =  +2.66      230  |   +1.82  319 |   +0.84  703 |  +12.02  648 |  Temple
 346  Jhai Johnson              =  +2.66      156  |   +1.22  560 |   +1.43  335 |  +32.18  123 |  Vanderbilt
 347  Ines Goryanova            =  +2.65      143  |   +1.61  390 |   +1.03  558 |  +35.78   86 |  Baylor
 348  Reniya Kelly              =  +2.64      239  |   +2.04  237 |   +0.60  911 |   +9.71  752 |  North Carolina
 349  Raegan McCowan            =  +2.63      291  |   +2.47  154 |   +0.17 1340 |  +19.36  389 |  Houston
 350  Tori Schlagel             =  +2.63      205  |   +0.97  692 |   +1.66  254 |  +11.36  671 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Emily Fisher              =  +2.63      123  |   +0.84  783 |   +1.79  205 |  +36.48   78 |  Nebraska
 352  Kalysta Martin            =  +2.61      139  |   +1.57  403 |   +1.04  549 |  +13.30  581 |  North Texas
 353  Johnea Donahue            =  +2.61      248  |   +2.09  228 |   +0.51  996 |   +8.22  830 |  Georgetown
 354  Savannah Henderson        =  +2.60      212  |   +1.94  273 |   +0.66  852 |  +22.63  313 |  Florida St.
 355  Stefanie Ingram           =  +2.60      303  |   +1.82  322 |   +0.78  752 |  +12.17  637 |  South Fla.
 356  Callin Hake               =  +2.60      241  |   +0.66  909 |   +1.94  159 |  +24.64  269 |  Oklahoma St.
 357  Alisa Williams            =  +2.59      154  |   +1.24  553 |   +1.35  371 |  +26.58  225 |  Indiana
 358  Evelina Otto              =  +2.58      146  |   +1.87  293 |   +0.72  801 |  +20.60  360 |  Utah
 359  Ja'Mia Harris             =  +2.58      246  |   +0.53 1006 |   +2.06  120 |  +13.10  592 |  Auburn
 360  Adaline Sheplee           =  +2.58      234  |   +1.96  261 |   +0.63  883 |  +17.95  427 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Hailey Adams              =  +2.58      294  |   +0.11 1389 |   +2.47   60 |  +17.87  429 |  Rice
 362  LA Sneed                  =  +2.57      206  |   +2.83  103 |   -0.26 1793 |  +27.02  204 |  Oklahoma St.
 363  Madison Morson            =  +2.57      155  |   +1.14  599 |   +1.43  337 |  +24.90  263 |  Arizona St.
 364  Talexa Weeter             =  +2.56      151  |   +0.54  988 |   +2.02  132 |  +28.24  183 |  Oklahoma St.
 365  Jordin Blackmon           =  +2.56      200  |   +1.06  638 |   +1.50  312 |  +22.86  303 |  Rice
 366  Alyssa Latham             =  +2.55      141  |   +1.83  313 |   +0.72  799 |  +25.80  244 |  Virginia Tech
 367  Josephine Fontana         =  +2.55      238  |   +1.73  349 |   +0.82  716 |  +16.33  479 |  Richmond
 368  Ellie Muller              =  +2.55      154  |   +2.04  240 |   +0.51  997 |  +21.24  349 |  Missouri
 369  Jana El Alfy              =  +2.55      106  |   +0.89  753 |   +1.66  255 |  +22.82  304 |  UConn
 370  Kennedy Fauntleroy        =  +2.54      204  |   +2.33  182 |   +0.21 1292 |  +20.59  361 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Leah Harmon               =  +2.53      187  |   +2.00  244 |   +0.54  976 |  +22.31  317 |  Minnesota
 372  Blessing Adebanjo         =  +2.53      173  |   +0.14 1358 |   +2.39   72 |  +19.89  377 |  Georgia
 373  Dakota Howard             =  +2.53      220  |   +0.41 1106 |   +2.12  102 |  +17.73  436 |  Georgia
 374  Alisha Peavy              =  +2.53      200  |   +1.15  591 |   +1.38  357 |  +18.68  407 |  Tulsa
 375  Maysen Hill               =  +2.53      215  |   +1.81  323 |   +0.71  805 |  +28.52  177 |  Pittsburgh
 376  Nuria Jurjo               =  +2.53      181  |   +1.19  580 |   +1.34  378 |  +19.70  381 |  Miami (OH)
 377  Mataya Gayle              =  +2.53      235  |   +2.34  181 |   +0.19 1319 |  +10.58  702 |  Penn
 378  Jill Jekot                =  +2.52      172  |   +1.64  381 |   +0.88  664 |   +3.93 1099 |  Saint Joseph's
 379  Aryss Macktoon            =  +2.52      143  |   +1.26  544 |   +1.27  418 |  +23.31  293 |  Mississippi St.
 380  Maya Hernandez            =  +2.52      210  |   +1.45  445 |   +1.06  539 |  +17.40  446 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Meghan Andersen           =  +2.51      245  |   +1.25  548 |   +1.26  424 |   +6.89  915 |  Fairfield
 382  Esmeralda Enriquez        =  +2.51      245  |   +2.04  241 |   +0.47 1028 |  +21.26  347 |  Houston
 383  Johanna Potter            =  +2.51      142  |   +0.33 1161 |   +2.17   97 |  +17.60  438 |  Stony Brook
 384  Mary Ashley Stevenson     =  +2.51      225  |   +0.63  926 |   +1.88  176 |   +5.00 1026 |  Columbia
 385  Leah Philpotts            =  +2.50      134  |   +0.12 1373 |   +2.38   75 |  +20.02  375 |  Stony Brook
 386  Brooke Moore              =  +2.50      134  |   +1.03  658 |   +1.47  325 |  +22.77  309 |  St. John's (NY)
 387  Ruby Perkins              =  +2.49      251  |   +0.83  790 |   +1.66  256 |  +20.97  354 |  California
 388  Rhema Collins             =  +2.49      193  |   +1.72  353 |   +0.77  769 |  +16.09  489 |  Texas Tech
 389  Kylie Torrence            =  +2.47      198  |   +0.39 1123 |   +2.08  111 |  +27.27  198 |  Alabama
 390  Zoe Best                  =  +2.46      237  |   +0.88  757 |   +1.57  283 |   +4.93 1031 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Anaya Hardy               =  +2.45      204  |   +1.13  609 |   +1.33  388 |  +27.36  197 |  Notre Dame
 392  Tabitha Betson            =  +2.44      152  |   +1.63  385 |   +0.81  722 |  +29.28  164 |  Michigan St.
 393  Jaylah Lampley            =  +2.44      300  |   +1.48  432 |   +0.96  612 |  +22.12  323 |  Rutgers
 394  Lola Donez                =  +2.43      166  |   +0.93  717 |   +1.50  311 |  +13.30  580 |  Fresno St.
 395  Carleigh Wenzel           =  +2.43      196  |   +0.90  742 |   +1.53  298 |  +23.64  288 |  Virginia Tech
 396  Delaney Gibb              =  +2.42      268  |   +1.84  308 |   +0.58  931 |  +19.59  387 |  BYU
 397  Jacey Boesel              =  +2.42      117  |   +0.91  730 |   +1.50  309 |  +15.64  502 |  Idaho
 398  Bralyah Miller            =  +2.40       86  |   +1.72  354 |   +0.69  830 |  +20.45  365 |  North Texas
 399  Aniah Alexis              =  +2.40      279  |   +0.66  907 |   +1.74  223 |  +18.22  419 |  Rice
 400  Kyndal Walker             =  +2.40       80  |   +0.33 1165 |   +2.07  113 |   +6.92  910 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Mary-Anna Asare           =  +2.40      285  |   +1.62  387 |   +0.78  759 |  +11.44  668 |  Virginia
 402  Maddyn Greenway           =  +2.39      133  |   +1.24  550 |   +1.15  484 |  +37.80   62 |  Kentucky
 403  Olivia Tucker             =  +2.39       93  |   +1.41  462 |   +0.98  601 |  +27.71  192 |  St. John's (NY)
 404  Tiffany Barbosa           =  +2.38       94  |   +1.97  254 |   +0.41 1090 |  +26.47  228 |  Portland
 405  Aliyahna Morris           =  +2.38      227  |   +1.64  380 |   +0.74  789 |   +3.68 1127 |  Arizona
 406  Jadyn Donovan             =  +2.38       85  |   +0.88  756 |   +1.49  315 |  +29.18  169 |  Duke
 407  Martina Anyango           =  +2.37      194  |   +1.67  372 |   +0.70  819 |  +17.12  455 |  Texas Tech
 408  Emily McElmurry           =  +2.36      145  |   +1.69  364 |   +0.67  847 |   +6.88  916 |  Eastern Wash.
 409  Journey Houston           =  +2.36      177  |   +1.57  405 |   +0.79  745 |  +20.40  366 |  Iowa
 410  Zoe Borter                =  +2.36      190  |   +0.36 1140 |   +1.99  141 |  +10.33  719 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Lainey Spear              =  +2.35      159  |   +1.45  446 |   +0.90  649 |  +18.99  397 |  Portland
 412  Ja'Quoia Jones-Brown      =  +2.35      156  |   +1.34  505 |   +1.02  569 |  +15.74  498 |  James Madison
 413  Channah Gannon            =  +2.35      134  |   +0.26 1221 |   +2.08  110 |   +0.42 1354 |  Southern Ind.
 414  Asha Sra                  =  +2.34      145  |   -0.03 1499 |   +2.37   76 |  +24.84  265 |  Tulane
 415  Evalyse Cole              =  +2.34      227  |   +0.58  955 |   +1.76  215 |   +5.70  977 |  Toledo
 416  Ella Uriarte              =  +2.33      163  |   +1.35  500 |   +0.98  598 |  +12.70  615 |  Idaho
 417  Kathy Kersaint            =  +2.32      236  |   +0.81  807 |   +1.52  301 |  +12.28  632 |  Monmouth
 418  Payton Hull               =  +2.32      210  |   +1.30  523 |   +1.02  573 |  +14.87  525 |  Abilene Christian
 419  Julianna LaMendola        =  +2.32      212  |   +1.38  478 |   +0.93  626 |  +16.60  467 |  Miami (OH)
 420  Nyla Brooks               =  +2.32      299  |   +2.36  175 |   -0.04 1559 |   +8.98  783 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Ariyana Cradle            =  +2.31      178  |   +0.90  740 |   +1.41  345 |  +26.90  211 |  Louisville
 422  Gigi Bower                =  +2.31      101  |   +1.32  512 |   +0.99  593 |  +13.60  570 |  Ohio
 423  Clare Valentine           =  +2.30      194  |   +0.49 1033 |   +1.81  197 |   +8.04  841 |  Idaho St.
 424  Amber Tretter             =  +2.30      171  |   +0.61  940 |   +1.69  246 |  +20.10  371 |  Miami (OH)
 425  Daniela López             =  +2.30      227  |   +0.54  991 |   +1.76  216 |   +7.16  893 |  ETSU
 426  Koko Akridge              =  +2.28      206  |   +0.33 1159 |   +1.95  155 |  +12.46  627 |  Sacramento St.
 427  Lani Smallwood            =  +2.28       92  |   +0.81  804 |   +1.47  322 |  +29.62  158 |  Mississippi St.
 428  Julia Dalan               =  +2.28      153  |   +0.95  703 |   +1.32  390 |  +19.67  383 |  Portland
 429  Jamisyn Stinson           =  +2.28      164  |   +1.83  310 |   +0.44 1052 |   +8.06  840 |  North Florida
 430  Kendall Bennett           =  +2.28      330  |   +1.31  518 |   +0.96  609 |   +2.61 1193 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Aubrey Shaw               =  +2.27      163  |   +0.49 1030 |   +1.78  208 |  +11.57  660 |  Harvard
 432  Kamora Pruitt             =  +2.27      177  |   +0.83  791 |   +1.44  334 |  +12.70  613 |  NC State
 433  Lainie Douglas            =  +2.27      186  |   +1.25  545 |   +1.02  571 |  +12.89  605 |  Missouri St.
 434  Divine Dibula             =  +2.27      225  |   +1.86  298 |   +0.41 1079 |  +12.81  609 |  Monmouth
 435  Landon Forbes             =  +2.27      144  |   +1.48  433 |   +0.79  743 |  +16.04  492 |  Missouri St.
 436  Natassja Kolff            =  +2.27       78  |   +0.69  878 |   +1.58  280 |  +37.47   64 |  Rutgers
 437  Tateyoina Harris          =  +2.27      172  |   +1.38  479 |   +0.89  660 |   +6.93  909 |  Coastal Carolina
 438  GiGi Gamble               =  +2.27      282  |   +1.13  604 |   +1.14  491 |  +11.48  664 |  Monmouth
 439  Ann Zachariah             =  +2.27      205  |   +1.71  356 |   +0.56  951 |  +14.26  551 |  VCU
 440  Kate Clarke               =  +2.26      309  |   +1.47  438 |   +0.79  746 |  +15.29  515 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Mikaia Litza              =  +2.26      321  |   +2.34  180 |   -0.08 1600 |  +14.56  535 |  DePaul
 442  Alyssa Sand               =  +2.26      183  |   +0.92  722 |   +1.33  381 |   +9.27  769 |  St. Thomas (MN)
 443  Emilee Skinner            =  +2.25      140  |   +0.92  720 |   +1.33  385 |  +21.88  332 |  Duke
 444  Laniah Wills              =  +2.25      144  |   +2.31  189 |   -0.06 1574 |  +27.99  186 |  Butler
 445  Louis Volker              =  +2.25      273  |   +2.14  217 |   +0.11 1402 |  +16.40  475 |  DePaul
 446  Tanja Valancic            =  +2.25      208  |   +1.10  620 |   +1.14  488 |   +0.77 1331 |  Washington St.
 447  Kayla Nelms               =  +2.24      144  |   +2.63  132 |   -0.38 1938 |  +31.13  140 |  Baylor
 448  Jailyn Banks              =  +2.23      231  |   +0.20 1283 |   +2.03  130 |  +14.44  543 |  Georgia
 449  Taya Ellis                =  +2.22      170  |   +0.52 1012 |   +1.70  242 |  +26.82  214 |  Butler
 450  Anya McKenzie             =  +2.22      115  |   +1.44  451 |   +0.78  755 |  +19.21  393 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Lyriq Mastin              =  +2.21      131  |   +0.41 1105 |   +1.81  198 |   +7.52  869 |  Tennessee Tech
 452  Averie Lower              =  +2.21      151  |   +1.33  507 |   +0.88  667 |  +25.72  246 |  Arizona St.
 453  Kaleo Anderson            =  +2.21      137  |   +0.57  963 |   +1.64  265 |  +25.47  255 |  Virginia Tech
 454  Natalia Chavez            =  +2.19      117  |   +1.61  395 |   +0.59  922 |  +18.18  420 |  Abilene Christian
 455  Clare Coyle               =  +2.19      246  |   +0.88  762 |   +1.32  396 |   +9.57  758 |  Furman
 456  Aina Cargol               =  +2.19      245  |   +0.56  969 |   +1.64  269 |  +12.63  617 |  San Francisco
 457  Brooke Coffey             =  +2.19       91  |   +0.31 1180 |   +1.88  172 |  +40.45   43 |  Alabama
 458  Reychel Douglas           =  +2.19      136  |   +0.69  882 |   +1.50  308 |  +22.62  314 |  Rice
 459  Kelsey Joens              =  +2.18      226  |   +0.94  713 |   +1.25  432 |   +1.81 1251 |  Villanova
 460  Anisa Akinola             =  +2.18      130  |   -0.32 1743 |   +2.50   57 |   +8.31  823 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jasmine Brown-Hagger      =  +2.18      134  |   +2.49  149 |   -0.31 1853 |  +32.53  119 |  Illinois
 462  Hilke Feldrappe           =  +2.17      239  |   +0.26 1227 |   +1.91  164 |   +3.03 1161 |  Columbia
 463  Tootie Lockett            =  +2.17      184  |   +0.91  735 |   +1.27  421 |  +18.66  408 |  Mississippi St.
 464  Laura Vilcinskas          =  +2.17      111  |   +1.53  419 |   +0.64  866 |  +38.21   61 |  TCU
 465  Brooklynn Haywood         =  +2.15      241  |   +1.72  352 |   +0.43 1062 |  +15.80  497 |  Oregon
 466  Aurora Sørbye             =  +2.15      243  |   +2.06  233 |   +0.09 1416 |  +14.70  534 |  Wake Forest
 467  Emma Troxell              =  +2.15      140  |   +1.22  563 |   +0.93  633 |  +17.13  454 |  Abilene Christian
 468  Aubrey Beckham            =  +2.14      243  |   +0.09 1402 |   +2.05  124 |  +17.28  451 |  Georgia
 469  Kennedy Austin            =  +2.14      215  |   +1.37  485 |   +0.77  764 |  +11.05  682 |  UMBC
 470  Louann Battiston          =  +2.14      301  |   +0.12 1375 |   +2.03  131 |  +16.84  461 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Skylar Forbes             =  +2.14      243  |   +1.72  351 |   +0.42 1074 |  +12.54  621 |  West Virginia
 472  Ahrray Young              =  +2.14      139  |   +0.79  812 |   +1.34  377 |  +11.03  683 |  UC Irvine
 473  Libby Hutton              =  +2.14      169  |   +1.96  260 |   +0.18 1329 |  +12.77  612 |  Boise St.
 474  Taylor Wilson             =  +2.13      236  |   +0.54  984 |   +1.59  279 |   +7.53  868 |  Army West Point
 475  Jordan Marshall           =  +2.13      226  |   +0.40 1112 |   +1.73  226 |  +14.21  554 |  Louisiana Tech
 476  Amaya Stewart             =  +2.13      168  |   +1.92  277 |   +0.21 1285 |  +13.57  572 |  Rhode Island
 477  Mary Carter               =  +2.13      257  |   +1.37  487 |   +0.77  771 |  +13.12  590 |  Wake Forest
 478  Logyn Greer               =  +2.13      193  |   +0.79  816 |   +1.34  376 |  +15.29  516 |  Colorado
 479  Addison Deal              =  +2.13      255  |   +2.92   93 |   -0.79 2294 |  +16.62  466 |  Wisconsin
 480  Kaelyn Hamilton           =  +2.13      207  |   +1.84  309 |   +0.28 1212 |  +21.42  343 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Emmie Streams-Stevens     =  +2.13      134  |   +1.73  348 |   +0.39 1108 |   +5.04 1022 |  Maine
 482  Naomy Zonzon-Huyghe       =  +2.12      163  |   +0.26 1222 |   +1.86  180 |  +10.54  705 |  UC Santa Barbara
 483  Ellie Brueggemann         =  +2.12      153  |   +2.32  186 |   -0.20 1729 |  +26.71  219 |  Oklahoma St.
 484  Amayah Garcia             =  +2.11      164  |   +1.94  272 |   +0.18 1327 |  +25.56  253 |  Washington
 485  Gracie Grzesk             =  +2.11      136  |   +2.41  165 |   -0.30 1845 |   +9.38  767 |  Green Bay
 486  Doneelah Washington       =  +2.11      190  |   +1.13  608 |   +0.98  600 |  +19.71  380 |  Ole Miss
 487  Camryn Tade               =  +2.10      271  |   +1.38  476 |   +0.71  806 |   +7.03  904 |  Army West Point
 488  Safi Kolliegbo            =  +2.09      218  |   +1.60  398 |   +0.50 1009 |   +4.21 1074 |  Delaware
 489  Taryn Sides               =  +2.09      335  |   +0.28 1200 |   +1.82  195 |  +10.47  708 |  Kansas St.
 490  Breona Hurd               =  +2.09      225  |   +1.30  527 |   +0.79  747 |  +11.70  656 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Vittoria Blasigh          =  +2.08      422  |   +1.86  299 |   +0.22 1278 |   +9.07  779 |  UCF
 492  Fiona Hastick             =  +2.08      243  |   +1.01  664 |   +1.06  540 |   +7.24  885 |  Army West Point
 493  Camdyn Nelson             =  +2.07      304  |   +1.90  283 |   +0.18 1330 |   +5.40  997 |  Northwestern
 494  Marya Boiko               =  +2.07       90  |   +0.77  830 |   +1.30  401 |  +31.64  133 |  Maryland
 495  Bri Robinson              =  +2.07      139  |   +1.43  455 |   +0.64  870 |  +16.07  490 |  South Dakota
 496  Cyanne Coe                =  +2.06      187  |   +0.82  798 |   +1.24  439 |   +8.21  832 |  Fairfield
 497  Savannah Catalon          =  +2.04      316  |   +0.39 1121 |   +1.66  259 |   +3.24 1155 |  Seton Hall
 498  Niamya Holloway           =  +2.04      178  |   +0.18 1313 |   +1.87  179 |   +5.45  993 |  Creighton
 499  Sitaya Fagan              =  +2.04      120  |   +1.70  362 |   +0.34 1153 |  +30.39  146 |  Southern California
 500  Natalya Hodge             =  +2.04      179  |   +0.52 1011 |   +1.52  302 |  +17.98  426 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Maren Westin              =  +2.04      118  |   +1.17  584 |   +0.87  681 |  +12.47  626 |  Green Bay
 502  Heidi Williams            =  +2.04      233  |   +1.13  602 |   +0.90  651 |  +10.01  733 |  UMBC
 503  Tutu Clayton              =  +2.04      264  |   +1.02  662 |   +1.02  572 |  +10.42  712 |  UIC
 504  Whitley Rogers            =  +2.03      161  |   +1.91  279 |   +0.12 1376 |  +17.85  431 |  Arkansas
 505  Alexis Bordas             =  +2.03       77  |   +0.70  871 |   +1.33  383 |  +29.24  166 |  West Virginia
 506  Brittany Harshaw          =  +2.02      222  |   +0.66  898 |   +1.35  368 |  +11.74  655 |  Kansas
 507  Kyra Anderson             =  +2.02      163  |   +1.20  574 |   +0.82  715 |  +25.29  259 |  Texas St.
 508  Taliyah Logwood           =  +2.02      151  |   +1.76  340 |   +0.26 1247 |  +13.78  566 |  Temple
 509  Edessa Noyan              =  +2.02       93  |   +1.67  370 |   +0.34 1151 |  +37.40   67 |  Nebraska
 510  Delanie Hill              =  +2.02      219  |   +1.87  294 |   +0.15 1353 |  +11.67  657 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Leia Edwards              =  +2.01      180  |   +1.73  350 |   +0.28 1211 |   +6.36  941 |  Lehigh
 512  Journee Hampton           =  +2.01      211  |   +1.10  621 |   +0.91  646 |   +6.33  942 |  UT Arlington
 513  Ally Sweeney              =  +2.01      346  |   +2.17  208 |   -0.16 1691 |  +11.80  653 |  Richmond
 514  Olivia Hamlin             =  +2.01      269  |   +1.95  266 |   +0.07 1442 |  +18.44  415 |  BYU
 515  Elisabeth Aegisdottir     =  +2.01      140  |   +0.66  896 |   +1.35  373 |   +4.91 1034 |  Liberty
 516  Saniyah King              =  +2.00      209  |   -0.38 1795 |   +2.38   74 |   +5.96  963 |  Seton Hall
 517  Sophie Swanson            =  +2.00      224  |   +2.13  220 |   -0.13 1663 |   +3.91 1102 |  Dayton
 518  Shayla Smith              =  +2.00      241  |   +0.92  725 |   +1.08  530 |  +10.07  730 |  Temple
 519  Mariam Traore             =  +2.00       98  |   +1.70  360 |   +0.29 1198 |  +26.66  220 |  BYU
 520  Brooke Winchester         =  +1.99      111  |   +1.76  341 |   +0.23 1267 |  +11.55  662 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Ashley Knox               =  +1.99       88  |   +1.65  378 |   +0.34 1156 |  +21.93  331 |  Auburn
 522  Rachel Wirts              =  +1.99       81  |   +0.45 1070 |   +1.54  297 |  +13.08  593 |  Villanova
 523  Savi Mi                   =  +1.99      145  |   +1.67  374 |   +0.32 1175 |  +15.40  511 |  San Francisco
 524  Marley Bell               =  +1.98      129  |   +1.79  330 |   +0.20 1300 |   +9.44  765 |  Bethune-Cookman
 525  Jalynn Bristow            =  +1.98      310  |   +0.10 1398 |   +1.88  173 |  +12.91  604 |  Texas Tech
 526  LaNae' Corbett            =  +1.98      169  |   +0.01 1464 |   +1.97  150 |  +10.13  729 |  Elon
 527  Nyadieng Yiech            =  +1.98      244  |   +1.14  595 |   +0.83  705 |   +5.39  998 |  Grand Canyon
 528  Jami Hill                 =  +1.97      144  |   +1.69  365 |   +0.28 1218 |  +28.53  176 |  Pittsburgh
 529  Carmen Richardson         =  +1.97      176  |   -1.24 2522 |   +3.21   15 |   +6.70  929 |  ETSU
 530  GiGi Battle               =  +1.97      120  |   +1.55  411 |   +0.41 1075 |  +26.61  223 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Natalie Wetzel            =  +1.97      156  |   +1.58  402 |   +0.38 1114 |  +26.78  218 |  Miami (FL)
 532  Addy Brown                =  +1.96      180  |   +0.98  682 |   +0.99  594 |  +19.70  382 |  UCLA
 533  Kristen McMillan          =  +1.96      190  |   +0.61  937 |   +1.35  375 |  +13.25  583 |  Indiana St.
 534  Latazia Williamson        =  +1.96      177  |   +1.27  538 |   +0.69  825 |  +11.05  681 |  South Dakota
 535  Danielle Osho             =  +1.96      233  |   +0.72  857 |   +1.24  440 |  +12.01  649 |  Auburn
 536  Victoria Flores           =  +1.95       77  |   +0.45 1068 |   +1.50  310 |  +22.05  326 |  Rice
 537  Brianna McDermott         =  +1.95      173  |   +1.42  458 |   +0.53  980 |   +3.60 1133 |  Holy Cross
 538  Daniah Trammell           =  +1.95      166  |   +0.61  936 |   +1.33  384 |  +18.28  417 |  Arkansas
 539  Lilly Williams            =  +1.94       88  |   +1.24  551 |   +0.70  813 |  +31.98  127 |  Michigan St.
 540  Mallory Heyer             =  +1.94      288  |   +2.04  238 |   -0.10 1623 |  +16.92  460 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Orlagh Gormley            =  +1.94      266  |   +1.91  278 |   +0.02 1475 |   +2.81 1179 |  Providence
 542  Macie Mays                =  +1.94      202  |   +0.85  777 |   +1.08  529 |  +11.02  684 |  Missouri St.
 543  Ashanti Fox               =  +1.93      255  |   +1.36  490 |   +0.57  940 |   +5.08 1017 |  Elon
 544  Grace Mbugua              =  +1.93      108  |   +0.66  910 |   +1.27  417 |  +33.33  113 |  Louisville
 545  Mariah Clayton            =  +1.93      212  |   +1.45  447 |   +0.48 1022 |  +13.37  579 |  Southern Miss.
 546  Martina Borrellas         =  +1.92      178  |   +1.60  397 |   +0.33 1168 |  +12.14  639 |  Rhode Island
 547  Olivia Klanac             =  +1.92      209  |   +3.02   86 |   -1.10 2527 |   +4.37 1066 |  Coastal Carolina
 548  Edie Clarke               =  +1.91      188  |   -0.26 1689 |   +2.16  100 |  +20.45  364 |  Clemson
 549  Jaida Civil               =  +1.90      219  |   +0.72  854 |   +1.18  467 |  +17.16  452 |  Ole Miss
 550  Dasha Biriuk              =  +1.90       79  |   +1.01  663 |   +0.89  659 |  +18.74  405 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Riley Weiss               =  +1.90      282  |   +2.23  202 |   -0.33 1881 |   +1.88 1242 |  Columbia
 552  Meadow Roland             =  +1.90      227  |   +1.22  562 |   +0.68  835 |   -0.92 1470 |  UNLV
 553  Sophie Burrows            =  +1.90      160  |   +1.99  246 |   -0.09 1617 |  +13.21  585 |  North Carolina
 554  Dyani Ananiev             =  +1.90      160  |   +1.13  606 |   +0.77  763 |  +15.13  520 |  Portland
 555  Ella Weaver               =  +1.90      248  |   +0.63  927 |   +1.27  419 |   +4.55 1055 |  Toledo
 556  Aga Makurat               =  +1.89      255  |   +1.00  669 |   +0.90  656 |  +18.23  418 |  Florida St.
 557  Tiara Thompson            =  +1.88       95  |   +0.13 1365 |   +1.76  214 |  +21.28  345 |  UNCW
 558  Camryn Runner             =  +1.88      239  |   +1.21  571 |   +0.67  844 |  +14.33  549 |  Colorado St.
 559  Jacy Weisbrod             =  +1.88       81  |   +0.49 1035 |   +1.39  351 |  +33.57  108 |  Butler
 560  MacKenzie Givens          =  +1.88      176  |   +1.54  415 |   +0.34 1157 |   +8.88  785 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Karina Bystry             =  +1.88      176  |   +0.75  841 |   +1.13  501 |  +24.70  268 |  Butler
 562  Cristina Parrella         =  +1.88      116  |   +0.08 1411 |   +1.79  202 |  +11.50  663 |  Princeton
 563  Ainaya Williams           =  +1.87      157  |   +0.90  743 |   +0.97  604 |  +11.45  665 |  Memphis
 564  Kinley Lewis              =  +1.87      130  |   +0.16 1327 |   +1.70  241 |  +13.16  588 |  James Madison
 565  Leyre Urdiain             =  +1.86       87  |   +0.96  697 |   +0.90  653 |  +25.80  245 |  Georgia Tech
 566  Olivia Jones              =  +1.85      232  |   +1.36  492 |   +0.49 1014 |  +26.83  213 |  Vanderbilt
 567  Alonya Waldon             =  +1.85      112  |   +2.43  162 |   -0.58 2104 |   +9.98  736 |  North Florida
 568  Kyiah Prestridge          =  +1.85      190  |   +1.60  396 |   +0.24 1256 |  +17.58  441 |  Arkansas
 569  Caitlin Kramer            =  +1.85      232  |   +0.89  751 |   +0.96  613 |  +14.85  526 |  Colorado St.
 570  Riley Makalusky           =  +1.84      117  |   +1.70  359 |   +0.14 1359 |  +21.79  336 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kimora Fields             =  +1.84      124  |   +1.31  522 |   +0.53  977 |  +26.08  237 |  Clemson
 572  Brianna Mead              =  +1.84      141  |   +0.97  690 |   +0.87  675 |   +7.70  859 |  North Florida
 573  Tyreona Sibley            =  +1.84      187  |   +1.24  552 |   +0.60  905 |  +17.06  457 |  Georgia
 574  Alexa Kinas               =  +1.84      247  |   +0.30 1185 |   +1.54  292 |  +16.21  484 |  Tulsa
 575  Myanna Hatchette          =  +1.84      274  |   +0.66  897 |   +1.18  472 |   +5.48  992 |  Siena
 576  Lizzy Spaight             =  +1.83       98  |   +0.63  925 |   +1.20  458 |  +29.32  163 |  Texas
 577  Kaylah Turner             =  +1.83      235  |   +2.39  167 |   -0.56 2101 |   +9.18  772 |  Temple
 578  Gabby Grantham-Medley     =  +1.83      210  |   +2.04  239 |   -0.21 1741 |   +8.00  844 |  Duquesne
 579  Ella Riggs                =  +1.82      120  |   +0.97  693 |   +0.86  685 |   -1.98 1552 |  Oakland
 580  Tayla Thomas              =  +1.82      151  |   +1.74  346 |   +0.09 1418 |  +20.59  362 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Riley Grohman             =  +1.82      156  |   +1.14  596 |   +0.68  840 |  +13.11  591 |  Abilene Christian
 582  Rayna Williams            =  +1.82       99  |   +0.10 1394 |   +1.72  235 |   -3.70 1682 |  A&M-Corpus Christi
 583  Emerald Parker            =  +1.81      188  |   +0.64  919 |   +1.17  476 |  +19.48  388 |  Texas A&M
 584  Ja'Kyah Smith             =  +1.80      224  |   +0.69  880 |   +1.11  514 |  +20.57  363 |  Tulane
 585  Olivia Downs              =  +1.80      190  |   +1.00  673 |   +0.80  728 |   +9.49  764 |  South Dakota
 586  Olivia Johnston           =  +1.80      163  |   +0.63  929 |   +1.18  473 |   +8.70  799 |  Lehigh
 587  Hila Karsh                =  +1.80      125  |   +1.97  255 |   -0.17 1701 |  +13.15  589 |  Xavier
 588  Ja'Kahla Craft            =  +1.80      259  |   +0.23 1254 |   +1.57  285 |   +4.39 1064 |  Seton Hall
 589  Lily Zeinstra             =  +1.79      280  |   +1.41  463 |   +0.38 1116 |   -0.39 1421 |  FGCU
 590  Brooke Zartman            =  +1.79      120  |   -0.38 1796 |   +2.17   98 |  +22.74  310 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Rebecca Donnelly          =  +1.79      249  |   +1.97  256 |   -0.18 1710 |   +4.68 1046 |  UC Davis
 592  Dee Alexander             =  +1.79      163  |   +1.67  371 |   +0.11 1386 |  +10.30  723 |  Cincinnati
 593  Prasayus Notoa            =  +1.79      204  |   +1.51  423 |   +0.27 1226 |  +19.77  378 |  BYU
 594  Jordan Hunter             =  +1.78      209  |   +1.34  504 |   +0.45 1047 |   +9.17  773 |  Memphis
 595  Charnelle Hoof            =  +1.78      174  |   +0.17 1320 |   +1.61  274 |   -0.42 1424 |  Nicholls
 596  Vivien Nejašmić           =  +1.78      146  |   +0.13 1364 |   +1.65  262 |   +3.62 1129 |  La Salle
 597  Maya Foz                  =  +1.78      195  |   +0.86  774 |   +0.92  641 |   +6.65  931 |  Grand Canyon
 598  Jaliya Davis              =  +1.78      231  |   +1.56  408 |   +0.22 1280 |   +8.88  787 |  Kansas
 599  Amy Terrian               =  +1.77      169  |   +0.38 1128 |   +1.39  349 |  +21.26  346 |  Michigan St.
 600  Lauryn Swann              =  +1.77      143  |   +0.23 1258 |   +1.54  296 |  +26.88  212 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Zyanna Walker             =  +1.77      201  |   +0.54  993 |   +1.23  444 |  +14.35  548 |  Colorado
 602  Juliann Woodard           =  +1.76      336  |   +0.39 1119 |   +1.37  358 |   +6.91  912 |  High Point
 603  Abbey Schreacke           =  +1.76      131  |   +1.51  427 |   +0.25 1254 |  +17.74  435 |  Missouri
 604  Molly Lavin               =  +1.75      197  |   +0.98  683 |   +0.77  766 |   +5.88  968 |  Drexel
 605  Kendall Hendrix           =  +1.73      185  |   +0.32 1175 |   +1.42  342 |   +2.95 1169 |  Loyola Chicago
 606  Raina Tomasicka           =  +1.73      207  |   +0.15 1346 |   +1.58  281 |   +9.76  749 |  New Mexico St.
 607  Florence Dallow           =  +1.72      143  |   +0.39 1124 |   +1.33  380 |  +17.87  430 |  Portland
 608  Zachara Perkins           =  +1.72      314  |   +1.63  384 |   +0.08 1422 |  +18.97  398 |  Rutgers
 609  Emma Schoen               =  +1.72      126  |   +1.76  343 |   -0.04 1552 |  +17.45  444 |  Richmond
 610  Halli Poock               =  +1.72      307  |   +2.68  121 |   -0.97 2422 |   +7.39  877 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Deborah Davenport         =  +1.71      104  |   +0.03 1450 |   +1.68  249 |  +25.84  243 |  Arizona St.
 612  Addison Harris            =  +1.71      113  |   -0.34 1764 |   +2.06  122 |   -0.74 1452 |  Montana St.
 613  Yasmeen Schmidt           =  +1.71      110  |   +1.30  526 |   +0.41 1092 |  +10.00  734 |  Grand Canyon
 614  Ashley Singhateh          =  +1.71      270  |   +1.90  282 |   -0.19 1722 |   +7.41  876 |  Indiana St.
 615  Adora Nwude               =  +1.70      142  |   +0.51 1017 |   +1.19  464 |  +16.13  487 |  Wake Forest
 616  Emma Risch                =  +1.70      180  |   +1.11  616 |   +0.59  914 |  +18.52  414 |  Florida St.
 617  EJ Bender                 =  +1.70      119  |   +1.77  338 |   -0.07 1583 |   +4.77 1040 |  Villanova
 618  Inia Jones                =  +1.70      234  |   +1.80  327 |   -0.10 1620 |   +3.07 1159 |  Bradley
 619  Kylee Fox                 =  +1.70      214  |   +2.26  199 |   -0.56 2096 |   +8.21  831 |  Santa Clara
 620  Sammie Wagner             =  +1.70      221  |   +1.79  328 |   -0.09 1614 |   +7.26  883 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Jianna Morris             =  +1.69      265  |   +1.61  391 |   +0.08 1424 |  +14.20  555 |  Arkansas
 622  Zawadi Ogot               =  +1.68      126  |   +0.38 1125 |   +1.30  405 |  +12.28  633 |  Fresno St.
 623  Lilly Taulelei            =  +1.68      144  |   +1.04  651 |   +0.64  864 |  +19.72  379 |  Rice
 624  Dionna Gray               =  +1.68      128  |   -0.60 2017 |   +2.27   83 |   +7.75  854 |  Arizona
 625  Maya Braxton-Young        =  +1.68      205  |   +0.99  675 |   +0.68  833 |   +9.91  740 |  New Hampshire
 626  Olivia Anderson           =  +1.68      103  |   +0.35 1152 |   +1.33  386 |  +12.97  601 |  UC Santa Barbara
 627  Alaina Williams           =  +1.67      166  |   +0.98  681 |   +0.69  820 |  +13.29  582 |  UMBC
 628  Peyton Gerdes             =  +1.67      277  |   +0.59  951 |   +1.08  532 |   +7.79  851 |  High Point
 629  Allie Turner              =  +1.66      297  |   +0.53 1001 |   +1.13  498 |   +4.80 1037 |  Gonzaga
 630  Abigail Wright            =  +1.66      293  |   +0.87  764 |   +0.78  751 |   +6.21  948 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Lydia Chatira             =  +1.65      327  |   +1.47  441 |   +0.18 1324 |   +6.23  947 |  Harvard
 632  Maggie Hutka              =  +1.65      165  |   +1.04  649 |   +0.61  898 |   +5.32 1002 |  Idaho St.
 633  Torin Rogers              =  +1.65      186  |   +0.03 1455 |   +1.62  272 |   +7.06  902 |  App State
 634  Emma Broliron             =  +1.65      103  |   +0.28 1197 |   +1.37  361 |  +23.82  285 |  Michigan St.
 635  Syvannah Dawson           =  +1.65      120  |   +0.85  776 |   +0.79  738 |  +16.63  465 |  St. John's (NY)
 636  Kayla King                =  +1.65      158  |   +0.41 1104 |   +1.23  442 |  +16.94  458 |  Houston
 637  Desrae Kyles              =  +1.65      124  |   +0.66  900 |   +0.98  596 |  +16.45  472 |  Ole Miss
 638  Caya Smith                =  +1.64      187  |   +1.67  373 |   -0.02 1529 |  +30.25  147 |  Oklahoma
 639  Madison O'Connor          =  +1.64       79  |   +0.43 1082 |   +1.21  454 |   +1.10 1311 |  Montana St.
 640  Bonnie Deas               =  +1.64      162  |   -0.12 1582 |   +1.76  213 |  +20.06  374 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Darrionna Howard          =  +1.64      159  |   +1.07  632 |   +0.57  942 |   -4.66 1758 |  N.C. A&T
 642  Carmen Morales Romero     =  +1.63      144  |   +1.46  444 |   +0.17 1332 |  +14.76  533 |  Southern Ill.
 643  Grace Ndubueze            =  +1.63       78  |   +0.09 1406 |   +1.54  291 |  +26.28  232 |  Mississippi St.
 644  Saroiya Ajomale           =  +1.63      246  |   +1.23  556 |   +0.40 1095 |   +9.58  757 |  Indiana St.
 645  Taylor Young              =  +1.63      255  |   +1.66  376 |   -0.03 1534 |   +5.54  990 |  Oregon St.
 646  Sarah Rambus              =  +1.63      205  |   +1.11  615 |   +0.52  992 |  +16.22  483 |  Syracuse
 647  Allison Kaminski          =  +1.62       83  |   +1.26  541 |   +0.36 1133 |   -4.70 1760 |  FDU
 648  Eva Ruse                  =  +1.62      234  |   +1.95  265 |   -0.33 1877 |   +6.67  930 |  San Diego
 649  Dora Toman                =  +1.62      188  |   +0.70  869 |   +0.92  634 |  +15.70  500 |  Tulsa
 650  Eve Alexander             =  +1.61      134  |   +0.76  837 |   +0.85  689 |   +5.66  981 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Lauren Whittaker          =  +1.61      245  |   +1.12  611 |   +0.50 1010 |   +5.63  983 |  Gonzaga
 652  Jadyn Atchison            =  +1.61      167  |   +1.46  442 |   +0.15 1349 |   +7.13  895 |  App State
 653  Alicia Newell             =  +1.61      254  |   +1.03  655 |   +0.58  925 |   +3.77 1116 |  George Washington
 654  Amber Bullard             =  +1.61      176  |   +0.68  883 |   +0.92  636 |   +8.34  820 |  Cincinnati
 655  Aleah Snead               =  +1.60      160  |   +1.06  634 |   +0.54  970 |   +1.15 1304 |  Saint Joseph's
 656  Marissa Gingrich          =  +1.60      114  |   +0.12 1379 |   +1.48  318 |  +15.57  505 |  NJIT
 657  Kinley Asp                =  +1.60      239  |   +1.32  513 |   +0.28 1217 |   +5.20 1009 |  Marquette
 658  Sara Mangan               =  +1.60      185  |   +1.85  301 |   -0.26 1790 |  +12.78  611 |  Portland
 659  Kendall Puryear           =  +1.59      276  |   +0.67  890 |   +0.92  637 |  +10.14  728 |  South Fla.
 660  Lala Woods                =  +1.59      171  |   +0.96  696 |   +0.63  879 |   +7.01  905 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Teigh Yeast               =  +1.59      261  |   +0.48 1038 |   +1.11  519 |   +6.12  952 |  Robert Morris
 662  Joy Egbuna                =  +1.57       88  |   +0.85  779 |   +0.72  798 |  +25.71  247 |  Florida St.
 663  Paris Gilmore             =  +1.57       77  |   +0.90  736 |   +0.66  851 |  +13.00  596 |  Marshall
 664  Reyleigh Hess             =  +1.56      151  |   +0.93  719 |   +0.63  880 |  +13.94  564 |  California Baptist
 665  Grace Oliver              =  +1.56      219  |   +1.28  533 |   +0.28 1219 |   +4.80 1036 |  Boston College
 666  Chloe Spreen              =  +1.55      104  |   +0.71  866 |   +0.85  694 |  +17.16  453 |  Illinois St.
 667  Erica Gribble             =  +1.55       77  |   +1.53  418 |   +0.02 1481 |  +24.42  278 |  Virginia
 668  Kira Reynolds             =  +1.55      113  |   +0.20 1289 |   +1.35  372 |  +17.32  449 |  Colorado
 669  Maddy Skorupski           =  +1.54      248  |   +1.85  307 |   -0.30 1847 |   +2.26 1215 |  Green Bay
 670  Ariel Little              =  +1.54      173  |   -0.19 1634 |   +1.74  225 |  +12.11  642 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Kyla Bryant               =  +1.54      186  |   +0.75  840 |   +0.79  742 |   +3.61 1131 |  Ga. Southern
 672  Emilija Dakic             =  +1.54      104  |   +0.72  859 |   +0.82  714 |  +20.65  358 |  Iowa St.
 673  Gabriella Kelley          =  +1.54      100  |   +0.88  759 |   +0.66  857 |  +14.41  544 |  Penn
 674  Sa'Mya Wyatt              =  +1.53      189  |   +0.84  787 |   +0.70  817 |  +14.81  528 |  St. John's (NY)
 675  Elena Alvarez Castellanos =  +1.53      182  |   +0.30 1183 |   +1.23  446 |   +8.40  813 |  Davidson
 676  Tzoana Tampakou           =  +1.53      177  |   +0.31 1176 |   +1.22  450 |  +11.62  659 |  Kansas St.
 677  Mya Moore                 =  +1.53      231  |   +1.11  613 |   +0.42 1071 |   +3.02 1163 |  Creighton
 678  Aniya Hooker              =  +1.53      229  |   +1.98  252 |   -0.44 1985 |   +7.70  858 |  Santa Clara
 679  Lucile Jerome             =  +1.53      259  |   +2.25  200 |   -0.73 2244 |   +7.11  898 |  Xavier
 680  Queen Ikhiuwu             =  +1.52      127  |   +0.08 1410 |   +1.44  333 |  +14.55  538 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Samirah Mamoudou          =  +1.52      140  |   +1.69  366 |   -0.17 1694 |   +0.28 1370 |  Jacksonville
 682  Sharni Reisinger          =  +1.52      136  |   +0.20 1282 |   +1.32  397 |  +15.36  512 |  Davidson
 683  Thalia Shepard            =  +1.52      213  |   -0.37 1790 |   +1.89  170 |   -1.81 1541 |  Towson
 684  Kaniya Boyd               =  +1.52      221  |   +0.47 1049 |   +1.05  545 |  +15.41  510 |  Texas A&M
 685  Aima Ofunrein             =  +1.52      176  |   +1.56  407 |   -0.05 1563 |   +3.89 1104 |  Brown
 686  Martina Boba              =  +1.51      170  |   +0.39 1115 |   +1.12  508 |  +10.86  688 |  Bryant
 687  Allison Heathcock         =  +1.51      227  |   +0.27 1204 |   +1.24  438 |   +2.56 1195 |  Creighton
 688  Ava Miles                 =  +1.51      105  |   +1.22  558 |   +0.28 1215 |  +32.54  118 |  Nebraska
 689  Ines Garcia Monje         =  +1.50      130  |   +0.34 1154 |   +1.16  482 |   +9.74  750 |  Davidson
 690  Hannah Wickstrom          =  +1.50      289  |   +1.70  361 |   -0.20 1730 |   +9.15  774 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Alicia Courthiau          =  +1.50      236  |   +1.47  436 |   +0.03 1473 |  +14.84  527 |  Wisconsin
 692  Brooke Wilson             =  +1.50      211  |   -0.06 1538 |   +1.56  289 |   +6.91  911 |  Army West Point
 693  Hayleigh Breland          =  +1.50      256  |   +1.41  465 |   +0.09 1415 |  +10.65  698 |  Southern Miss.
 694  Kate Hollifield           =  +1.49      200  |   +0.89  747 |   +0.60  906 |  +10.55  704 |  Western Caro.
 695  Júlia Garcia Roig         =  +1.49      248  |   +0.24 1247 |   +1.26  425 |   +3.68 1124 |  Drexel
 696  Ivana Krajina             =  +1.49      105  |   +0.16 1329 |   +1.33  389 |  +21.13  352 |  LMU (CA)
 697  Sophia Gregory            =  +1.49      150  |   -0.32 1744 |   +1.80  199 |   +2.26 1214 |  Liberty
 698  Jaeden Pratt              =  +1.48      180  |   +0.89  752 |   +0.59  913 |  +15.29  514 |  Illinois St.
 699  Heidur Karlsdottir        =  +1.48      131  |   +1.13  603 |   +0.35 1142 |  +17.10  456 |  Colorado St.
 700  Jenessa Cotton            =  +1.48      101  |   +0.23 1257 |   +1.25  429 |  +15.32  513 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Brittani Wells            =  +1.48      254  |   +1.30  525 |   +0.17 1331 |  +12.11  641 |  Louisiana Tech
 702  Chrysta Narcisse          =  +1.47      221  |   +0.07 1423 |   +1.39  348 |  +11.13  679 |  Southern Miss.
 703  Jasmine Bascoe            =  +1.47      329  |   +1.78  332 |   -0.32 1859 |   -0.35 1418 |  Villanova
 704  Lily Carmody              =  +1.46      289  |   +0.92  727 |   +0.55  958 |   +4.97 1029 |  Northwestern
 705  Kejia Ran                 =  +1.46      139  |   +0.30 1186 |   +1.16  480 |  +13.08  594 |  Xavier
 706  Emily Robinson            =  +1.46      298  |   +1.16  587 |   +0.30 1195 |  +13.60  571 |  Arkansas
 707  Harmonie Ware             =  +1.46      140  |   +0.43 1087 |   +1.03  563 |  +16.24  482 |  Georgia
 708  Kailyn Fields             =  +1.45      198  |   +0.92  724 |   +0.53  986 |   +1.95 1236 |  Radford
 709  Aniah Smith               =  +1.45      121  |   +1.89  284 |   -0.45 1988 |   +0.95 1322 |  Jacksonville
 710  Daejah Richmond           =  +1.44      200  |   +0.38 1132 |   +1.07  536 |  +10.50  707 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ava Andrews               =  +1.44      193  |   +1.38  480 |   +0.06 1445 |   +1.85 1244 |  Delaware
 712  Maggie Mendelson          =  +1.44      147  |   -0.82 2220 |   +2.26   86 |   +5.33 1001 |  Pepperdine
 713  Jamison Philip            =  +1.44       95  |   +0.16 1332 |   +1.28  412 |   +0.34 1364 |  Montana St.
 714  Holland Harris            =  +1.44      117  |   +0.23 1259 |   +1.21  453 |  +21.74  337 |  Clemson
 715  McKenna Murphy            =  +1.44      231  |   +1.54  416 |   -0.10 1622 |  +12.86  606 |  Colorado St.
 716  Tristen Taylor            =  +1.44      209  |   +0.73  853 |   +0.70  814 |   +9.77  748 |  Temple
 717  Spela Brecelj             =  +1.44      187  |   +1.41  460 |   +0.02 1478 |  +12.48  625 |  California Baptist
 718  Grace Kingery             =  +1.44      297  |   +0.35 1151 |   +1.09  528 |   -5.87 1841 |  Ball St.
 719  Monet Dance               =  +1.43      158  |   +0.20 1285 |   +1.23  443 |   +6.90  913 |  William & Mary
 720  Kortney Doman             =  +1.43      188  |   +0.44 1076 |   +0.99  589 |   +3.78 1115 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Asani Ceaser              =  +1.43      150  |   +1.19  577 |   +0.24 1261 |   +7.22  887 |  Harvard
 722  Kayla Cooper              =  +1.43      290  |   +0.96  698 |   +0.47 1032 |   +8.44  811 |  Southern Ill.
 723  Erica Finney              =  +1.43      144  |   +1.64  382 |   -0.21 1742 |  +13.41  576 |  LMU (CA)
 724  Yu Han Lin                =  +1.43      213  |   +0.82  795 |   +0.61  901 |   +3.98 1091 |  Marquette
 725  Kate Novik                =  +1.43      230  |   +0.22 1262 |   +1.20  457 |  +10.91  687 |  South Fla.
 726  Gina Davorija             =  +1.43      233  |   +3.02   85 |   -1.59 2752 |  +14.36  547 |  DePaul
 727  Kaety L'Amoreaux          =  +1.43      274  |   +1.44  449 |   -0.02 1520 |   +3.55 1136 |  Fairfield
 728  Emmy Stout                =  +1.43      142  |   +0.02 1462 |   +1.41  343 |   +2.12 1225 |  Liberty
 729  Breanna Williams          =  +1.42      131  |   +1.64  383 |   -0.21 1744 |   +7.56  865 |  Arizona
 730  Natalie Picton            =  +1.42      212  |   -0.06 1530 |   +1.48  320 |   +9.99  735 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Kailyn Gilbert            =  +1.42      287  |   +0.33 1163 |   +1.09  527 |  +15.04  522 |  Texas A&M
 732  Jillian Huerter           =  +1.42      192  |   +1.13  601 |   +0.29 1206 |   +4.17 1077 |  Fairfield
 733  Kate Amelotte             =  +1.42      120  |   -0.27 1708 |   +1.69  245 |   +5.75  975 |  Creighton
 734  McKinley Willardson       =  +1.42      138  |   -0.00 1477 |   +1.42  339 |  +12.86  607 |  California Baptist
 735  Kamie Ellis               =  +1.42      112  |   +1.42  457 |   -0.00 1503 |   +7.43  875 |  Ohio
 736  Shorna Preston            =  +1.42      106  |   -0.62 2045 |   +2.04  128 |  +10.36  717 |  FIU
 737  Sydney Bass               =  +1.41      142  |   +0.76  832 |   +0.65  861 |   +9.39  766 |  Loyola Maryland
 738  Paloma Garcia Rosado      =  +1.41      151  |   +0.29 1188 |   +1.12  505 |   +2.88 1173 |  Hofstra
 739  Awa Fane                  =  +1.41       94  |   +0.83  792 |   +0.58  928 |  +16.73  464 |  Stony Brook
 740  Baylee Lowder             =  +1.41      170  |   +0.78  821 |   +0.63  878 |   +3.72 1121 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Emma Leon                 =  +1.41       79  |   +1.31  517 |   +0.09 1408 |   +8.17  833 |  Liberty
 742  Elina Aarnisalo           =  +1.40      151  |   +1.44  450 |   -0.04 1550 |  +15.51  507 |  UCLA
 743  McKenzie Mathurin         =  +1.40      265  |   +1.87  292 |   -0.47 2008 |  +12.52  623 |  Missouri
 744  Emilie Bessell            =  +1.40      178  |   +0.99  674 |   +0.41 1091 |   +9.77  747 |  Davidson
 745  Shelby Bowman             =  +1.39      137  |   +1.31  515 |   +0.08 1431 |   +5.89  967 |  Western Ill.
 746  Naylee Cortes             =  +1.38       93  |   +0.83  793 |   +0.55  959 |  +17.61  437 |  UNCW
 747  London Weaver             =  +1.38      134  |   -0.08 1548 |   +1.45  330 |  +10.72  694 |  Chattanooga
 748  Hannah Kohn               =  +1.38      284  |   +1.15  588 |   +0.22 1277 |  +10.42  711 |  South Fla.
 749  Cyriah Griffin            =  +1.37      176  |   +0.26 1225 |   +1.11  517 |  +10.65  699 |  VCU
 750  Alexia Bujold             =  +1.37      240  |   +0.12 1376 |   +1.25  427 |   +5.55  989 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Blair Baugus              =  +1.37      277  |   -0.35 1767 |   +1.72  233 |   +2.74 1183 |  Middle Tenn.
 752  Raevin Washington         =  +1.37      215  |   +1.13  605 |   +0.24 1260 |   +8.55  805 |  Duquesne
 753  Ksenija Scepanovic        =  +1.37      242  |   +0.51 1020 |   +0.86  686 |   +4.89 1035 |  Seton Hall
 754  Michaela Fairwell         =  +1.36       84  |   +1.40  468 |   -0.04 1558 |  +14.23  552 |  UC San Diego
 755  Destiny Agubata           =  +1.36      244  |   +1.35  499 |   +0.01 1498 |   +4.09 1082 |  Georgetown
 756  Ayanna Franks             =  +1.36      222  |   +0.95  706 |   +0.41 1089 |   -0.54 1432 |  Massachusetts
 757  Addison Carr              =  +1.36      114  |   +0.66  895 |   +0.69  822 |  +24.24  281 |  Texas St.
 758  Molly Rullo               =  +1.36      256  |   +0.74  848 |   +0.62  888 |   +2.66 1189 |  Drexel
 759  Maia Jones                =  +1.35      223  |   +2.72  116 |   -1.37 2668 |   +6.94  908 |  Santa Clara
 760  Marta Moscarella          =  +1.35      125  |   +1.27  536 |   +0.08 1420 |  +12.70  614 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  TaTianna Stovall          =  +1.35      161  |   +1.09  626 |   +0.26 1243 |   +7.94  847 |  Chattanooga
 762  Ella Bobe                 =  +1.35      130  |   +0.91  732 |   +0.44 1053 |   -4.59 1755 |  Southern Ind.
 763  Jasmyn Cooper-Derba       =  +1.35      301  |   +1.71  357 |   -0.36 1906 |   +4.13 1080 |  Northwestern
 764  Meri Kanerva              =  +1.35      282  |   +0.48 1044 |   +0.87  673 |   +6.81  921 |  Xavier
 765  Bryn Martin               =  +1.35      130  |   +0.89  746 |   +0.45 1040 |  +22.78  307 |  Ohio St.
 766  Ava Schmidt               =  +1.35      109  |   +0.66  903 |   +0.69  826 |  +16.46  471 |  Santa Clara
 767  Isabella Wesley           =  +1.34      208  |   +0.94  710 |   +0.40 1096 |   +1.83 1247 |  Brown
 768  Trystan James             =  +1.34      198  |   +1.41  459 |   -0.07 1588 |   -2.53 1597 |  UNLV
 769  Ana Pinheiro              =  +1.34      141  |   +0.91  731 |   +0.42 1065 |  +11.31  673 |  Idaho
 770  Krista Lukasevica         =  +1.34      132  |   +0.75  843 |   +0.59  920 |  +11.44  669 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Tanyuel Welch             =  +1.33      201  |   +1.69  363 |   -0.36 1902 |  +12.34  630 |  Missouri
 772  Nylah Wilson              =  +1.33      124  |   +0.56  966 |   +0.77  765 |  +14.17  559 |  West Virginia
 773  Malia Ruud                =  +1.33      151  |   -0.05 1518 |   +1.38  355 |   -0.99 1474 |  Washington St.
 774  Alice Veilleux            =  +1.33      255  |   +1.10  625 |   +0.23 1269 |   -0.62 1441 |  Bradley
 775  Destiny Thomas            =  +1.32      112  |   +2.06  234 |   -0.74 2249 |  +12.91  602 |  Murray St.
 776  Tyi Skinner               =  +1.32      188  |   +1.14  598 |   +0.18 1321 |  +14.48  541 |  Syracuse
 777  Dani Carnegie             =  +1.32      236  |   +1.21  567 |   +0.11 1393 |  +17.38  447 |  Iowa
 778  Caliyah DeVillasee        =  +1.32      253  |   +0.86  771 |   +0.46 1035 |   +5.67  978 |  Cincinnati
 779  Melicia Nelson            =  +1.32       95  |   +1.15  590 |   +0.16 1342 |   +8.39  815 |  Southern Utah
 780  Brooke Bender             =  +1.31       87  |   +0.28 1201 |   +1.04  552 |  +10.31  722 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Anna Foley                =  +1.31      135  |   +0.46 1055 |   +0.85  693 |   +3.37 1148 |  Villanova
 782  Hannah Linthacum          =  +1.31      163  |   +0.97  694 |   +0.34 1149 |  +10.66  697 |  Missouri St.
 783  Kayla Jones               =  +1.31      212  |   +0.22 1273 |   +1.09  525 |  +12.99  598 |  LMU (CA)
 784  Shelley Duchemin          =  +1.30      167  |   -0.25 1687 |   +1.55  290 |   +2.16 1220 |  Seattle U
 785  Jordan Ode                =  +1.29      247  |   +1.36  493 |   -0.06 1577 |   +4.67 1048 |  Georgia Tech
 786  Chelby Jordan             =  +1.29      264  |   +1.83  318 |   -0.54 2080 |   -7.57 1948 |  Belmont
 787  Mekhia Chase              =  +1.29      176  |   +1.00  672 |   +0.29 1200 |   +8.62  803 |  Fresno St.
 788  Diann Jackson             =  +1.29      144  |   +0.88  758 |   +0.40 1094 |   +0.17 1377 |  Buffalo
 789  Keira Scott               =  +1.29      172  |   +0.19 1301 |   +1.10  521 |  +15.90  496 |  Syracuse
 790  Mary Hollensteiner        =  +1.28      165  |   +0.45 1066 |   +0.83  706 |   +8.68  801 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Caterina Piatti           =  +1.28      224  |   +1.39  473 |   -0.11 1629 |  +10.98  685 |  Virginia
 792  Kameryn Dorsey            =  +1.28      208  |   +0.15 1344 |   +1.13  497 |   +3.43 1141 |  Binghamton
 793  Milena Lund               =  +1.28       83  |   +0.89  748 |   +0.39 1113 |  +14.53  539 |  UMass Lowell
 794  Ande'a Cherisier          =  +1.27       83  |   +0.66  905 |   +0.61  894 |  +27.73  190 |  Pittsburgh
 795  Kennedy Umeh              =  +1.27       94  |   +0.09 1404 |   +1.18  468 |   +3.48 1138 |  Stanford
 796  Blanca Thomas             =  +1.27      134  |   +0.74  852 |   +0.53  984 |  +11.55  661 |  North Carolina
 797  Anne Bair                 =  +1.26      205  |   +1.86  295 |   -0.60 2117 |   +3.72 1120 |  George Washington
 798  Jailynn Brill             =  +1.26      182  |   +0.29 1189 |   +0.97  605 |   +0.44 1353 |  East Texas A&M
 799  Kynnedi Davis             =  +1.26      212  |   +0.70  872 |   +0.56  945 |   +8.24  828 |  Southern Ill.
 800  Mady Cartwright           =  +1.26      199  |   +0.45 1065 |   +0.80  732 |  +15.58  504 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Eva Hamlil                =  +1.25      161  |   +0.71  861 |   +0.54  969 |   +8.73  795 |  New Mexico St.
 802  Kierra Morrow             =  +1.25      175  |   -0.04 1512 |   +1.30  409 |   +4.25 1071 |  Elon
 803  Kobe Johnson              =  +1.25       89  |   +1.13  607 |   +0.12 1378 |  +11.27  675 |  UTEP
 804  Delaney White             =  +1.24      129  |   -0.08 1549 |   +1.32  393 |   +7.67  862 |  UC Irvine
 805  Ellie McDermid            =  +1.24      291  |   -0.13 1588 |   +1.37  360 |   -0.15 1407 |  Bradley
 806  Hodaya Kabada             =  +1.24       86  |   +0.64  918 |   +0.59  912 |   +1.44 1281 |  CSUN
 807  Katie Reed                =  +1.23      137  |   +0.74  849 |   +0.49 1013 |  +13.22  584 |  Murray St.
 808  Alyssa Jackson            =  +1.23      141  |   +0.82  796 |   +0.41 1088 |   +8.84  788 |  San Diego St.
 809  Sienna Wolfe              =  +1.23      126  |   +1.98  250 |   -0.75 2259 |   +1.59 1269 |  Wofford
 810  Nataliyah Gray            =  +1.23      149  |   +0.24 1246 |   +0.99  590 |  +17.75  434 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jessica Petrie            =  +1.23      167  |   +0.54  987 |   +0.69  828 |  +18.01  425 |  Indiana
 812  Kassidy Thompson          =  +1.22      166  |   +0.09 1405 |   +1.13  500 |   +9.56  760 |  New Hampshire
 813  Brooke Suttle             =  +1.21      243  |   +0.81  801 |   +0.40 1102 |   +7.24  886 |  Penn
 814  Kanija Daniel             =  +1.21      205  |   +0.51 1019 |   +0.70  816 |  +18.79  402 |  Tulane
 815  Ashlynn Brooke            =  +1.21      150  |   +0.64  920 |   +0.57  941 |   +3.30 1154 |  NIU
 816  Ava Leroux                =  +1.20      177  |   +0.93  718 |   +0.27 1229 |   +5.66  979 |  Robert Morris
 817  Tahira Muhammad           =  +1.20      102  |   +0.88  760 |   +0.32 1172 |  +10.50  706 |  Dartmouth
 818  Dani Ceseretti            =  +1.20      238  |   +1.75  344 |   -0.55 2088 |   +0.18 1374 |  Villanova
 819  Grace McDonough           =  +1.19      207  |   +0.86  769 |   +0.33 1163 |   +8.75  792 |  James Madison
 820  Sinai Douglas             =  +1.19      229  |   +1.37  483 |   -0.18 1713 |   -1.63 1525 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Evelyn Shane              =  +1.19      148  |   +1.06  635 |   +0.13 1371 |   +7.97  845 |  Saint Louis
 822  Maggie Warpus             =  +1.19      142  |   +0.01 1470 |   +1.18  470 |   +7.91  848 |  Oregon St.
 823  Taija Sta. Maria          =  +1.19      181  |   +0.15 1340 |   +1.03  557 |   +2.47 1199 |  Pepperdine
 824  Jocelyn Schiller          =  +1.19      206  |   +0.64  916 |   +0.54  968 |   +1.47 1280 |  North Dakota St.
 825  Zoe Brooks                =  +1.18      154  |   +1.04  647 |   +0.14 1358 |   +8.07  838 |  NC State
 826  Gracyn Lovette            =  +1.17      266  |   +0.80  810 |   +0.37 1127 |   +2.47 1198 |  Lehigh
 827  Kylie Ray                 =  +1.17      268  |   +1.41  464 |   -0.24 1772 |   +4.62 1051 |  San Diego
 828  Katie Vasecka             =  +1.17      219  |   +1.77  336 |   -0.60 2122 |   +0.95 1321 |  South Dakota St.
 829  Jorey Buwalda             =  +1.16      132  |   +0.74  850 |   +0.43 1064 |   +3.68 1126 |  Green Bay
 830  Praise Egharevba          =  +1.16      107  |   +0.60  943 |   +0.56  949 |   +8.54  806 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Tierney Madigan           =  +1.16      220  |   +1.40  466 |   -0.25 1775 |   +0.34 1365 |  Milwaukee
 832  Kyla Abraham              =  +1.16      108  |   +0.15 1347 |   +1.01  579 |  +25.89  240 |  Baylor
 833  Rylee Little              =  +1.16      165  |   +0.84  782 |   +0.32 1177 |  +15.94  495 |  Utah
 834  Kimora Hughes             =  +1.15      128  |   -1.31 2571 |   +2.47   62 |   -3.29 1646 |  Troy
 835  Maggie Cavanaugh          =  +1.15      262  |   +0.63  924 |   +0.52  991 |   +6.86  918 |  New Hampshire
 836  Winner Bartholomew        =  +1.15      154  |   +1.11  618 |   +0.05 1461 |   +6.74  924 |  Georgetown
 837  Kam Herring               =  +1.15       82  |   +0.70  868 |   +0.46 1037 |  +11.91  652 |  Marquette
 838  Cassidy Geddes            =  +1.15      200  |   -0.64 2063 |   +1.80  200 |   +4.34 1068 |  William & Mary
 839  Amiyah Reynolds           =  +1.15      128  |   +0.78  819 |   +0.37 1128 |   +2.42 1203 |  UT Arlington
 840  Vanessa McManus           =  +1.15      189  |   +1.02  659 |   +0.13 1375 |  +10.71  695 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kayla Mount               =  +1.14      134  |   +0.52 1014 |   +0.63  885 |  +10.39  716 |  Western Caro.
 842  Gift Ezekiel              =  +1.13       96  |   +0.57  960 |   +0.56  947 |  +22.70  311 |  Iowa St.
 843  J'Adore Young             =  +1.13      224  |   +1.22  561 |   -0.09 1606 |   +1.68 1261 |  Providence
 844  Josie Agnew               =  +1.13      188  |   -0.01 1483 |   +1.14  489 |   +9.89  741 |  California Baptist
 845  Rachael Okokoh            =  +1.13      121  |   -0.89 2276 |   +2.02  133 |  +18.96  399 |  Ole Miss
 846  Atlee Vanesko             =  +1.13       98  |   +0.77  826 |   +0.35 1140 |  +26.65  221 |  Ohio St.
 847  Caroline Dotsey           =  +1.12      202  |   +0.63  923 |   +0.49 1016 |   -0.12 1401 |  Massachusetts
 848  Aolani Woldai             =  +1.12      180  |   -0.38 1799 |   +1.51  305 |   +9.65  753 |  UTEP
 849  Jenna Lawrence            =  +1.12       82  |   +0.91  733 |   +0.21 1283 |  +22.36  316 |  Clemson
 850  Anna Shreeve              =  +1.11      121  |   -0.54 1957 |   +1.65  261 |   +2.34 1206 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Destiny Thomas            =  +1.11      170  |   +1.10  619 |   +0.01 1499 |   +8.73  797 |  Memphis
 852  Alyssa Ervin              =  +1.11      262  |   +0.98  685 |   +0.13 1367 |   +7.33  881 |  Furman
 853  Neleigh Gessert           =  +1.11      180  |   +0.69  875 |   +0.41 1078 |   +1.11 1309 |  Creighton
 854  Kristina Ouimette         =  +1.10      169  |   +1.17  586 |   -0.07 1584 |   +1.63 1266 |  Green Bay
 855  Laura Williams            =  +1.10      123  |   +0.36 1142 |   +0.74  790 |  +20.09  373 |  Southern California
 856  La'Nya Foster             =  +1.09      215  |   +1.88  291 |   -0.78 2288 |   +8.76  791 |  Georgia Tech
 857  Amanda Muse               =  +1.09       83  |   +0.43 1085 |   +0.66  854 |  +20.68  356 |  UCLA
 858  S'Mya Nichols             =  +1.09      229  |   +0.96  700 |   +0.14 1363 |   +5.31 1004 |  Kansas
 859  Theresa Hagans            =  +1.09      331  |   -0.16 1601 |   +1.25  428 |   +9.49  762 |  SMU
 860  Sofia Alonso              =  +1.09      220  |   +2.12  223 |   -1.03 2483 |  +10.17  726 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Karina Gordon             =  +1.08      170  |   +0.88  755 |   +0.20 1298 |   +1.15 1306 |  FGCU
 862  Taliah Lee                =  +1.08      144  |   +1.03  654 |   +0.05 1456 |   -3.96 1707 |  Lipscomb
 863  Nicole Torresani          =  +1.08      247  |   +0.21 1278 |   +0.88  669 |   +8.43  812 |  VCU
 864  Anna Liepina              =  +1.08      124  |   +0.96  699 |   +0.12 1377 |  +23.02  298 |  Miami (FL)
 865  Gabby Casey               =  +1.08      207  |   +1.07  633 |   +0.01 1487 |   -1.99 1553 |  Saint Joseph's
 866  Keslyn Secrist            =  +1.08      261  |   +1.54  413 |   -0.46 2006 |   +6.90  914 |  Murray St.
 867  Jess Ross                 =  +1.08      183  |   +0.67  894 |   +0.41 1077 |   -1.64 1526 |  Massachusetts
 868  Kierra Merchant           =  +1.08      150  |   +0.54  989 |   +0.54  971 |   +5.21 1008 |  UTSA
 869  Kiera Pemberton           =  +1.08      196  |   +0.79  815 |   +0.29 1203 |   +6.72  927 |  San Diego
 870  Macy Spencer              =  +1.07      271  |   +0.04 1446 |   +1.03  555 |   +7.71  857 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Hadley Thul               =  +1.07      200  |   +1.65  377 |   -0.58 2108 |   +0.23 1372 |  South Dakota St.
 872  Stephanie Okechukwu       =  +1.07      160  |   -0.26 1700 |   +1.33  382 |  +15.73  499 |  Texas Tech
 873  Gerda Raulusaityte        =  +1.07      177  |   +0.27 1202 |   +0.79  739 |   +0.13 1380 |  Arizona
 874  Shannon Blacher           =  +1.07      180  |   -0.04 1509 |   +1.10  520 |   -8.13 1986 |  Southern Ind.
 875  Brooke Carlson            =  +1.07      131  |   +0.82  794 |   +0.24 1257 |  +21.42  342 |  Washington
 876  Khyala Ngodu              =  +1.06      183  |   -0.18 1624 |   +1.25  434 |  +10.02  732 |  West Virginia
 877  Ella Ryan                 =  +1.06      109  |   -0.00 1478 |   +1.07  538 |  +24.13  282 |  Arizona St.
 878  Evyn Carrier              =  +1.06      134  |   +1.28  532 |   -0.22 1753 |  +11.09  680 |  UIC
 879  Jordana Codio             =  +1.05      189  |   +0.23 1261 |   +0.83  712 |  +14.47  542 |  Georgia
 880  Madison Naro              =  +1.05      182  |   +0.19 1304 |   +0.87  678 |   +6.09  954 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Ines Noguero              =  +1.05      180  |   +0.48 1045 |   +0.58  932 |   +4.10 1081 |  Georgia Tech
 882  Eva Agba                  =  +1.05      228  |   +0.87  767 |   +0.18 1322 |   +6.96  907 |  New Mexico St.
 883  Tamya Smith               =  +1.05      149  |   +1.51  426 |   -0.46 2005 |   +7.22  888 |  Memphis
 884  Marley Washenitz          =  +1.05      171  |   +1.08  629 |   -0.03 1541 |   -1.51 1515 |  UNLV
 885  Amaia Jackson             =  +1.04       81  |   +1.21  573 |   -0.16 1690 |  +25.23  261 |  Clemson
 886  Morgan Trigueiro          =  +1.04       85  |   +1.05  642 |   -0.00 1504 |   +8.95  784 |  Southern Utah
 887  Emmy Ersdala              =  +1.04       80  |   +0.32 1169 |   +0.72  800 |   +9.92  738 |  UC Davis
 888  Cha Gardner               =  +1.04       92  |   +0.36 1147 |   +0.68  837 |   +3.76 1117 |  SFA
 889  Aiyanna Perkins           =  +1.04      212  |   -0.17 1613 |   +1.20  456 |   -0.73 1451 |  Massachusetts
 890  Keira Lindemans           =  +1.04       98  |   +1.21  569 |   -0.17 1704 |   +6.15  950 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  De'Naya Rippey            =  +1.04      170  |   +1.23  554 |   -0.20 1728 |   +7.78  852 |  Duquesne
 892  Nile Muguira Orbe         =  +1.03      108  |   +0.20 1281 |   +0.83  709 |   +2.65 1190 |  Western Mich.
 893  Layla Davis               =  +1.03       91  |   +0.72  858 |   +0.32 1179 |   -5.41 1808 |  Northern Ariz.
 894  Laine McGurk              =  +1.03      255  |   +0.00 1474 |   +1.03  559 |   +2.17 1219 |  Drexel
 895  Kendall Carruthers        =  +1.03      195  |   -0.21 1645 |   +1.24  441 |   +1.59 1270 |  Toledo
 896  Mikayla Werner            =  +1.03      188  |   -0.80 2202 |   +1.83  193 |   +5.29 1006 |  St. Thomas (MN)
 897  Amiya Moses               =  +1.03      147  |   +0.18 1305 |   +0.85  695 |   -1.49 1512 |  La Salle
 898  Regan Williams            =  +1.03      144  |   +0.69  881 |   +0.34 1154 |   +8.15  835 |  Kansas
 899  Lauren Johnson            =  +1.03      146  |   -0.37 1786 |   +1.40  347 |   -1.08 1482 |  Utah Valley
 900  Aniyah Ruddock            =  +1.02      138  |   +0.26 1229 |   +0.77  768 |   +6.81  920 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jazzy Gipson              =  +1.02       79  |   +1.34  503 |   -0.32 1864 |   +1.92 1238 |  Fla. Atlantic
 902  Evie Bruce                =  +1.02       86  |   +0.28 1198 |   +0.74  785 |  +11.92  651 |  Chattanooga
 903  Rhian Stokes              =  +1.02      103  |   -0.21 1643 |   +1.23  447 |   +1.04 1314 |  Saint Joseph's
 904  Isi Etute                 =  +1.02      150  |   +0.91  728 |   +0.11 1399 |  +25.67  249 |  Texas
 905  Belle Ratliff             =  +1.02      149  |   +0.61  939 |   +0.41 1080 |   +3.41 1144 |  North Florida
 906  Magdalena Winter          =  +1.02      166  |   -0.27 1701 |   +1.28  411 |   +9.57  759 |  UIC
 907  Chaney Spencer            =  +1.01      152  |   +0.27 1211 |   +0.74  786 |  +18.53  412 |  Texas A&M
 908  J'Niya Weaver             =  +1.01      125  |   +1.37  484 |   -0.36 1909 |   -0.01 1396 |  Jacksonville
 909  Anala Nelson              =  +1.01      221  |   +0.10 1395 |   +0.91  645 |   +4.17 1078 |  ETSU
 910  Stella Szabo              =  +1.01      169  |   +1.22  559 |   -0.22 1750 |   -5.31 1802 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jasleen Green             =  +1.01      197  |   +1.68  367 |   -0.68 2187 |   +0.57 1342 |  Arizona
 912  Adriana Robles            =  +1.01      184  |   +0.90  744 |   +0.11 1398 |   +4.53 1056 |  UTSA
 913  Leah Brooks               =  +1.01      118  |   -0.10 1567 |   +1.11  518 |  +25.84  242 |  Alabama
 914  Camryn Collins            =  +1.00      195  |   +0.46 1056 |   +0.54  967 |   +5.57  988 |  Northeastern
 915  Kaliyah Sain              =  +1.00      213  |   +1.48  431 |   -0.48 2027 |   -1.34 1503 |  Maine
 916  Ivy Brown                 =  +1.00      158  |   +0.45 1072 |   +0.55  953 |   +8.38  817 |  Fresno St.
 917  Quanirah Montague         =  +1.00      168  |   +0.19 1303 |   +0.82  719 |   +8.26  826 |  Auburn
 918  Ella Johnson              =  +1.00      100  |   -0.49 1915 |   +1.50  314 |   -3.76 1686 |  Montana St.
 919  Ivona Djikanovic          =  +1.00      170  |   +1.04  648 |   -0.04 1555 |   +5.43  995 |  St. Bonaventure
 920  Layla Hays                =  +0.99       81  |   +0.01 1469 |   +0.98  597 |  +21.86  334 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Jyah LoVett               =  +0.99      218  |   +0.20 1291 |   +0.79  740 |   +2.01 1233 |  Toledo
 922  Dymonique Maxie           =  +0.99      105  |   +0.57  962 |   +0.42 1070 |   +3.09 1157 |  UC San Diego
 923  Kaylinn Bethea            =  +0.98      129  |   +1.35  501 |   -0.37 1923 |   -0.60 1437 |  Saint Joseph's
 924  Mya Pauldo                =  +0.97      193  |   -0.81 2212 |   +1.78  209 |  +18.66  409 |  Rutgers
 925  Claudia Acin              =  +0.97       92  |   +1.33  508 |   -0.36 1904 |   +1.76 1256 |  Liberty
 926  Kyndal Graham             =  +0.96      130  |   +0.48 1039 |   +0.48 1021 |   +7.58  864 |  North Texas
 927  Tessa Grady               =  +0.96      200  |   +1.49  430 |   -0.53 2074 |   +1.59 1268 |  Coastal Carolina
 928  Maliyah Meeks             =  +0.95      117  |   +0.41 1100 |   +0.54  972 |   -3.28 1644 |  Troy
 929  London Caldwell           =  +0.95      118  |   +1.04  650 |   -0.08 1603 |   +2.74 1184 |  Delaware
 930  Erin Condron              =  +0.95      141  |   +0.08 1418 |   +0.87  676 |   -1.10 1483 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Grace Slaughter           =  +0.94      296  |   +1.36  491 |   -0.42 1969 |  +10.69  696 |  Missouri
 932  Mauriana Hashemian-Orr    =  +0.94       77  |   +0.61  938 |   +0.33 1166 |  +13.61  569 |  UC Santa Barbara
 933  Kyndall Hunter            =  +0.94      272  |   +0.86  772 |   +0.07 1433 |   +8.81  790 |  Purdue
 934  Amaya Williams            =  +0.94      111  |   +0.33 1164 |   +0.61  902 |  +22.19  322 |  Arizona St.
 935  Hilary Behrens            =  +0.93       88  |   +1.45  448 |   -0.51 2058 |   +4.50 1057 |  South Dakota St.
 936  Sina Höllerl              =  +0.93      112  |   +0.67  893 |   +0.27 1234 |  +29.72  154 |  Oklahoma
 937  Jade Jones                =  +0.93      210  |   -0.37 1785 |   +1.30  406 |   +6.31  944 |  Cincinnati
 938  Lauryn Madsen             =  +0.93      144  |   +0.28 1195 |   +0.65  862 |   +3.49 1137 |  UC Irvine
 939  Delainey Miller           =  +0.93      198  |   +1.00  668 |   -0.07 1581 |   +5.04 1025 |  Santa Clara
 940  Raven Preston             =  +0.93      187  |   +0.98  686 |   -0.05 1561 |   +3.87 1105 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Ashlinn James             =  +0.93      132  |   +0.84  784 |   +0.09 1419 |  +19.93  376 |  Indiana
 942  Adja Kane                 =  +0.92      269  |   +1.18  581 |   -0.26 1785 |  +10.81  693 |  SMU
 943  Mariyah Noel              =  +0.92      109  |   -0.21 1657 |   +1.13  495 |   +3.34 1149 |  Kansas
 944  Trinity Moore             =  +0.92      221  |   +0.04 1440 |   +0.88  671 |   +7.05  903 |  James Madison
 945  Kendall Perry             =  +0.92      119  |   -0.05 1528 |   +0.97  606 |  +12.14  640 |  Georgetown
 946  Aspen Caldwell            =  +0.92      247  |   -0.01 1482 |   +0.93  632 |   +2.93 1170 |  Idaho St.
 947  Natalia Martinez          =  +0.92      291  |   -0.15 1594 |   +1.06  541 |   +3.59 1134 |  San Diego St.
 948  Elisa Mevius              =  +0.92      231  |   +0.81  806 |   +0.11 1397 |   +0.67 1340 |  Green Bay
 949  Alayna Rocco              =  +0.91      120  |   +0.08 1413 |   +0.83  708 |   +7.11  896 |  Harvard
 950  Khloe Ford                =  +0.91      216  |   +1.33  510 |   -0.41 1962 |  +10.22  725 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Nadia Moore               =  +0.91      260  |   +1.27  537 |   -0.36 1905 |   +5.85  970 |  Duquesne
 952  Whitney Stafford          =  +0.91      226  |   +0.05 1435 |   +0.86  688 |   -2.62 1603 |  Kent St.
 953  Makena Christian          =  +0.91       92  |   +0.11 1382 |   +0.79  741 |  +20.66  357 |  Minnesota
 954  Claire Sheppard           =  +0.90      143  |   +0.43 1084 |   +0.47 1029 |   +1.42 1282 |  South Dakota St.
 955  Taylor Henderson          =  +0.90      261  |   +1.61  393 |   -0.70 2216 |   +7.52  870 |  Purdue
 956  Aaliyah Blanchard         =  +0.90      213  |   -0.40 1822 |   +1.30  404 |   +1.16 1303 |  Middle Tenn.
 957  Jelena Savic              =  +0.90      147  |   -0.11 1570 |   +1.01  582 |  +10.46  709 |  Sacramento St.
 958  Jazzy Wilkerson           =  +0.89      148  |   -0.87 2262 |   +1.76  217 |   +3.74 1119 |  Idaho St.
 959  Athena Tomlinson          =  +0.89      345  |   +0.15 1348 |   +0.74  783 |   +2.68 1188 |  Boston College
 960  Kylie Buckley             =  +0.89      108  |   +0.66  901 |   +0.23 1268 |   +7.67  861 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Izzie Harms               =  +0.89       79  |   +0.17 1318 |   +0.72  803 |  +12.05  644 |  Boise St.
 962  Dally Moreno              =  +0.89       89  |   +0.78  825 |   +0.11 1392 |   +4.58 1053 |  Howard
 963  Raiane Dos Santos         =  +0.88      118  |   +0.66  906 |   +0.22 1273 |   +8.46  810 |  Stony Brook
 964  Indiah Hutchinson         =  +0.88       81  |   +0.68  884 |   +0.20 1299 |   +1.57 1271 |  Howard
 965  Claire Fraser             =  +0.88      252  |   +1.25  546 |   -0.37 1932 |   +1.77 1255 |  Seattle U
 966  Michelle Ugwah            =  +0.88      137  |   -0.49 1916 |   +1.37  359 |   +9.84  746 |  Eastern Ky.
 967  Khia Miller               =  +0.88      252  |   +0.52 1008 |   +0.35 1138 |   +5.13 1013 |  Georgetown
 968  Candace Kpetikou          =  +0.88      286  |   +0.35 1148 |   +0.53  989 |   +8.51  808 |  UCF
 969  Sanaa Tripp               =  +0.88      100  |   +0.53 1002 |   +0.35 1143 |  +16.45  473 |  St. John's (NY)
 970  Zara Russell              =  +0.87      146  |   +0.75  842 |   +0.13 1373 |  +16.76  462 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Esther Rodellar           =  +0.87      134  |   +0.05 1433 |   +0.82  718 |   +4.43 1060 |  Sam Houston
 972  Hayven Smith              =  +0.87      168  |   +1.30  528 |   -0.43 1972 |   +1.19 1300 |  Western Ky.
 973  Mia Kalich                =  +0.87      152  |   +0.62  934 |   +0.25 1252 |   +4.78 1038 |  Youngstown St.
 974  Kamari Sims               =  +0.87      178  |   +1.29  529 |   -0.42 1971 |   +3.81 1109 |  George Washington
 975  Ella Trinkaus             =  +0.87      120  |   +0.18 1308 |   +0.69  829 |   +6.14  951 |  St. Bonaventure
 976  Zaniyah Williams          =  +0.87       84  |   +0.22 1266 |   +0.64  865 |   +9.06  780 |  Auburn
 977  Angelica Velez            =  +0.87      121  |   +0.70  870 |   +0.17 1336 |  +14.28  550 |  Syracuse
 978  Alyssa Berry              =  +0.86      111  |   +0.72  855 |   +0.14 1357 |   +4.02 1088 |  Purdue Fort Wayne
 979  Jalayah Ingram            =  +0.86      153  |   +1.15  589 |   -0.29 1831 |  +14.41  545 |  Texas Tech
 980  Erica Moon                =  +0.86      262  |   +0.53  996 |   +0.32 1171 |   +3.91 1100 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Loghan Johnson            =  +0.85      116  |   +0.46 1059 |   +0.39 1107 |  +13.18  587 |  UNCW
 982  Destiny Bynum-Johnson     =  +0.85      183  |   +0.14 1351 |   +0.71  811 |   -3.44 1658 |  Howard
 983  Ramiah Augurson           =  +0.85      165  |   -0.28 1723 |   +1.13  496 |  +10.41  713 |  Southern Miss.
 984  Arianna Roberson          =  +0.85      115  |   +0.56  968 |   +0.29 1208 |  +17.45  443 |  Duke
 985  Taylee Chirrick           =  +0.85      136  |   -0.56 1974 |   +1.41  344 |   -4.81 1768 |  Montana St.
 986  Alexandra Cummins         =  +0.84      134  |   +0.76  831 |   +0.08 1427 |   +1.52 1275 |  UC San Diego
 987  Mackenzie Pettinelli      =  +0.84      139  |   +0.65  913 |   +0.19 1313 |   +6.75  922 |  St. Bonaventure
 988  Sintija Aukštikalnytė     =  +0.84      134  |   +1.04  644 |   -0.20 1732 |  +12.25  634 |  Virginia
 989  Viki Matulevicius         =  +0.84      126  |   +0.48 1041 |   +0.36 1135 |   -0.60 1439 |  Towson
 990  Alyvia McCorkle           =  +0.84      178  |   +1.03  657 |   -0.19 1719 |  +14.18  558 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Angelina Hodgens          =  +0.84       95  |   +0.01 1465 |   +0.83  713 |   -8.38 2002 |  Sacred Heart
 992  Natalie Fox               =  +0.84      160  |   -0.47 1895 |   +1.32  398 |   +3.42 1143 |  William & Mary
 993  Lilli Onnela              =  +0.84      149  |   +0.15 1337 |   +0.68  831 |   +2.41 1204 |  Davidson
 994  Laylah Reese              =  +0.84      197  |   -0.30 1735 |   +1.14  492 |   -3.05 1629 |  Central Ark.
 995  Janessa Kelley            =  +0.83      136  |   -0.02 1496 |   +0.86  687 |   -9.20 2048 |  Alabama A&M
 996  Rose Simpson              =  +0.83      163  |   +0.55  978 |   +0.28 1214 |   +4.18 1076 |  UNC Greensboro
 997  Dorja Zaja                =  +0.83       94  |   +0.42 1095 |   +0.41 1082 |  +17.30  450 |  Wisconsin
 998  Heloisa Carrera           =  +0.83      170  |   +0.10 1393 |   +0.73  792 |  +19.65  385 |  Arizona St.
 999  Nasi Simmons              =  +0.83      112  |   -0.18 1619 |   +1.00  583 |   +1.52 1274 |  Columbia
1000  Alannah Nerocker          =  +0.83      140  |   -1.07 2417 |   +1.90  166 |   -0.46 1427 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Carletta Bennett          =  +0.83      248  |   -0.07 1542 |   +0.90  655 |   +1.13 1307 |  Binghamton
1002  Luisa Vydrova             =  +0.82      164  |   -0.20 1638 |   +1.02  567 |   +6.25  945 |  Yale
1003  Emilia Coleman            =  +0.82      146  |   +0.19 1296 |   +0.63  877 |   -2.33 1583 |  La Salle
1004  Sara Caetano              =  +0.82      191  |   +1.19  578 |   -0.37 1924 |   +5.83  972 |  Bowling Green
1005  Kate Wernli               =  +0.82      161  |   +0.90  741 |   -0.08 1601 |   +0.08 1382 |  New Mexico
1006  Vanessa Harris            =  +0.81      265  |   +0.42 1098 |   +0.40 1103 |   +3.94 1098 |  Florida
1007  Paulina Hernandez         =  +0.81      130  |   +0.18 1309 |   +0.63  882 |   +3.39 1147 |  Youngstown St.
1008  Trynce Taylor             =  +0.81      153  |   -0.72 2137 |   +1.52  300 |   +9.85  743 |  James Madison
1009  Jovi Lefotu               =  +0.80      207  |   -0.62 2042 |   +1.43  338 |   -3.47 1664 |  Hawaii
1010  Lucia France              =  +0.80      130  |   +0.36 1146 |   +0.45 1049 |   +4.29 1069 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Grace Sundback            =  +0.80      135  |   +0.07 1421 |   +0.73  794 |   +2.15 1221 |  Siena
1012  Skylar Jones              =  +0.80      167  |   +1.12  610 |   -0.32 1874 |  +20.10  372 |  Baylor
1013  Piper Engelby             =  +0.80      239  |   -0.19 1632 |   +0.99  592 |   +4.68 1047 |  NJIT
1014  Haven Ford                =  +0.80      272  |   +1.98  249 |   -1.18 2575 |   +5.60  985 |  Murray St.
1015  Stella Lockhart           =  +0.79      112  |   +0.47 1046 |   +0.32 1173 |   +7.55  866 |  Georgetown
1016  Maddy Potts               =  +0.78      104  |   -0.23 1668 |   +1.02  575 |   -4.09 1715 |  Saint Joseph's
1017  Miriley Simon             =  +0.78      160  |   +0.82  799 |   -0.04 1548 |   +1.21 1299 |  North Dakota St.
1018  Grace Koepke              =  +0.78      114  |   -0.16 1607 |   +0.94  622 |   -2.99 1624 |  American
1019  Dominique Nesland         =  +0.78      147  |   +1.14  594 |   -0.37 1917 |   -6.25 1867 |  Montana
1020  Jovana Jevtovic           =  +0.78      108  |   +0.49 1036 |   +0.29 1205 |  +17.78  433 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Aubree Hupp               =  +0.78      187  |   +0.04 1445 |   +0.74  787 |   +0.02 1388 |  Canisius
1022  Tina Njike                =  +0.77      208  |   -0.02 1485 |   +0.79  744 |   +5.66  980 |  Penn
1023  Teagan Mallegni           =  +0.77      238  |   +0.24 1242 |   +0.53  981 |  +13.54  573 |  Wisconsin
1024  Jamila Ray                =  +0.77       93  |   +0.66  902 |   +0.11 1395 |   +2.08 1228 |  Western Ky.
1025  Gabriela Escorial Ferrero =  +0.77      116  |   +0.23 1253 |   +0.54  975 |   +5.57  987 |  Seattle U
1026  Addie Biel                =  +0.77      134  |   +0.80  811 |   -0.03 1533 |   +6.72  925 |  App State
1027  Summer Yancy              =  +0.77      240  |   +0.47 1051 |   +0.30 1190 |   +4.05 1085 |  George Mason
1028  Gabby White               =  +0.77      176  |   +0.37 1138 |   +0.40 1100 |   +8.07  839 |  North Carolina
1029  Gabbie Grooms             =  +0.77      174  |   +0.52 1009 |   +0.24 1259 |   +6.24  946 |  Chattanooga
1030  Jayden McBride            =  +0.77      122  |   +0.81  805 |   -0.04 1560 |   +7.21  891 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Key Roseby                =  +0.76      327  |   +1.54  417 |   -0.77 2276 |   +8.08  837 |  UCF
1032  Nastja Claessens          =  +0.76      331  |   -0.14 1591 |   +0.90  652 |   +8.23  829 |  Kansas St.
1033  Justice Tramble           =  +0.76      160  |   +1.18  583 |   -0.41 1964 |   +5.86  969 |  Northeastern
1034  Angela Williams           =  +0.76      164  |   +0.55  972 |   +0.21 1290 |   +6.45  937 |  UMBC
1035  Olivia Leung              =  +0.76      253  |   +1.04  653 |   -0.28 1814 |   +1.08 1313 |  Dayton
1036  Jaecy Eggers              =  +0.76      172  |   +1.47  435 |   -0.72 2225 |   -0.92 1469 |  Eastern Wash.
1037  Moriah Murray             =  +0.76      258  |   +0.92  726 |   -0.16 1688 |   +4.06 1084 |  Florida
1038  Imani Lester              =  +0.75      135  |   -0.74 2153 |   +1.49  316 |  +19.08  395 |  Rutgers
1039  Zhen Craft                =  +0.75      110  |   -0.02 1490 |   +0.77  762 |  +23.10  296 |  Tennessee
1040  Georgia Simonsen          =  +0.75      173  |   +0.59  952 |   +0.16 1344 |   -0.88 1465 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Anjanae Richardson        =  +0.75      213  |   +1.34  506 |   -0.59 2113 |   +6.03  958 |  Memphis
1042  Addisen Mastriano         =  +0.74       88  |   +0.17 1319 |   +0.57  937 |   -2.12 1568 |  Detroit Mercy
1043  Alexis Eberz              =  +0.74      169  |   +1.43  452 |   -0.69 2200 |   +2.12 1224 |  Villanova
1044  Ashleigh Battle           =  +0.74      199  |   -0.48 1898 |   +1.22  452 |   -7.44 1941 |  Charleston So.
1045  Isabella Casey            =  +0.74      197  |   +1.46  443 |   -0.72 2233 |   +4.07 1083 |  Bucknell
1046  Tessa Liggio              =  +0.74      237  |   +1.21  568 |   -0.48 2020 |   +3.02 1164 |  Bucknell
1047  Veronaye Charlton         =  +0.74       96  |   +0.15 1339 |   +0.58  926 |   +9.21  770 |  Austin Peay
1048  Amirah Anderson           =  +0.74      225  |   +1.75  345 |   -1.01 2468 |  +19.60  386 |  Alabama
1049  Arianna Jackson           =  +0.74      253  |   +0.24 1244 |   +0.50 1008 |  +14.22  553 |  Iowa St.
1050  Noa Morro                 =  +0.73      124  |   -0.16 1603 |   +0.89  657 |  +32.16  124 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Ava Uhrich                =  +0.73      181  |   +1.10  623 |   -0.37 1922 |   +1.55 1272 |  Southern Utah
1052  Savanna Creal             =  +0.73      211  |   +0.58  957 |   +0.15 1351 |   +1.92 1237 |  Vermont
1053  Rebecca Osei-Owusu        =  +0.73      227  |   +1.00  671 |   -0.27 1807 |  -11.13 2160 |  FDU
1054  Greta Ramon               =  +0.72       96  |   +0.12 1369 |   +0.60  907 |   -3.73 1685 |  North Ala.
1055  Kaleigh Thompson          =  +0.72      156  |   +0.89  750 |   -0.17 1696 |  +11.35  672 |  Louisiana Tech
1056  Olivia Ostoni             =  +0.72      122  |   +0.50 1026 |   +0.22 1279 |   -0.68 1444 |  La Salle
1057  Salma Khedr               =  +0.72      203  |   -0.43 1846 |   +1.15  487 |   +7.87  849 |  UIC
1058  Kaylah Thornton           =  +0.72      181  |   +0.21 1274 |   +0.50 1001 |  -10.30 2109 |  Akron
1059  Haven Joseph              =  +0.72      102  |   -0.32 1746 |   +1.04  550 |  -12.66 2235 |  Oral Roberts
1060  Eanae Dagons              =  +0.72      176  |   -0.14 1592 |   +0.86  684 |   +8.88  786 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Knisha Godfrey            =  +0.71      130  |   +0.10 1392 |   +0.61  900 |  +18.12  421 |  Ole Miss
1062  Marisa Frost              =  +0.71      215  |   +1.55  412 |   -0.84 2324 |   -0.48 1429 |  North Dakota St.
1063  Amelia Pfeiffer           =  +0.71       98  |   +0.56  970 |   +0.16 1348 |   +5.04 1023 |  Tennessee Tech
1064  Asha Nightingale          =  +0.71      110  |   +0.53 1003 |   +0.18 1323 |   +7.95  846 |  Davidson
1065  Ericka Huggins            =  +0.71       86  |   +1.27  535 |   -0.56 2099 |   +1.40 1284 |  Northern Colo.
1066  Shakira Gresham           =  +0.71      155  |   -0.37 1789 |   +1.08  534 |   -2.19 1575 |  Longwood
1067  Eva Levingston            =  +0.70       94  |   +0.33 1156 |   +0.37 1123 |   +3.40 1146 |  Robert Morris
1068  Abby Tuttle               =  +0.70      186  |   +0.89  754 |   -0.18 1711 |   -8.85 2028 |  UNI
1069  Peris Smith               =  +0.70      140  |   +0.02 1461 |   +0.68  836 |   -3.46 1663 |  Campbell
1070  Chinenye Odenigbo         =  +0.70      151  |   +0.15 1342 |   +0.55  961 |   -0.18 1411 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Angeliki Ziaka            =  +0.70      268  |   -0.39 1812 |   +1.09  526 |   +1.51 1276 |  UC Davis
1072  Ariadna Termis            =  +0.70      226  |   +0.19 1295 |   +0.50 1005 |   +2.95 1168 |  Georgia Tech
1073  Heather Baymon            =  +0.70      151  |   +0.90  737 |   -0.21 1740 |   -1.64 1527 |  Northern Colo.
1074  Deniya Prawl              =  +0.70      112  |   -0.65 2070 |   +1.35  374 |  +23.10  297 |  Louisville
1075  Rylie Hite                =  +0.69      166  |   +0.87  766 |   -0.18 1706 |   -4.42 1740 |  East Carolina
1076  Brooke Nichelson          =  +0.69      116  |   +0.27 1214 |   +0.42 1066 |   +9.14  776 |  Eastern Ky.
1077  Xamiya Walton             =  +0.69      149  |   +0.59  954 |   +0.11 1400 |   +3.75 1118 |  Northwestern
1078  Sienna Dauer              =  +0.69      127  |   -0.19 1633 |   +0.88  666 |  +10.84  689 |  UNCW
1079  Yohana Fami               =  +0.69      108  |   -0.27 1709 |   +0.96  610 |  +16.56  470 |  St. John's (NY)
1080  Stella Sakalas            =  +0.69       88  |   +1.31  519 |   -0.62 2139 |  +19.15  394 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jayci Rath                =  +0.69      128  |   -0.36 1779 |   +1.05  544 |   +6.42  939 |  St. Thomas (MN)
1082  Keiara Curtis             =  +0.69      134  |   +0.33 1157 |   +0.35 1139 |   -0.40 1422 |  New Mexico
1083  Millie Pearson            =  +0.69      116  |   +0.94  714 |   -0.25 1780 |   -7.25 1931 |  Morehead St.
1084  Alexis Cortez             =  +0.68      234  |   +0.41 1101 |   +0.27 1230 |   +2.23 1217 |  Air Force
1085  Jocelyn Land              =  +0.68      123  |   +0.74  851 |   -0.06 1570 |   -5.81 1838 |  Montana
1086  Lara Alonso               =  +0.68      173  |   +0.14 1357 |   +0.54  962 |   +3.98 1094 |  Oregon St.
1087  Reagan Bender             =  +0.68       96  |   -0.12 1580 |   +0.80  734 |  +23.37  291 |  Louisville
1088  Kennedy Harris            =  +0.68      173  |   +0.38 1127 |   +0.30 1197 |   +9.14  777 |  West Virginia
1089  Lynn Peters               =  +0.68       83  |   +0.66  899 |   +0.02 1485 |   +2.43 1201 |  Liberty
1090  Lia Anderson              =  +0.68      122  |   +0.18 1316 |   +0.50 1006 |   +3.97 1095 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jaidyn Gunter             =  +0.67      115  |   -0.00 1476 |   +0.67  845 |   +6.74  923 |  Cincinnati
1092  Lana McCarthy             =  +0.67      117  |   +0.23 1250 |   +0.43 1059 |   +3.87 1106 |  Fairfield
1093  Lauren Jacobs             =  +0.67      122  |   +0.39 1122 |   +0.28 1223 |  +15.47  508 |  Ole Miss
1094  NYA.ROBERTSON             =  +0.66       84  |   +0.60  947 |   +0.07 1439 |  +13.40  577 |  Tennessee
1095  Evelyn McKnight           =  +0.66      152  |   +1.06  640 |   -0.39 1948 |   +3.70 1123 |  Youngstown St.
1096  Jada Gay                  =  +0.66      150  |   -0.37 1781 |   +1.03  564 |   +9.07  778 |  Southern Miss.
1097  Camryn O'Neil             =  +0.66      161  |   +0.22 1272 |   +0.45 1051 |   -6.57 1884 |  Jackson St.
1098  Sophia Mindermann         =  +0.66      195  |   -0.12 1579 |   +0.78  756 |   -5.76 1834 |  Pacific
1099  Lucía Martínez López      =  +0.66      137  |   +0.27 1208 |   +0.39 1111 |  +12.06  643 |  Miami (OH)
1100  Aimee Michel              =  +0.66      273  |   +0.46 1052 |   +0.19 1307 |   +5.04 1024 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Aniss Tagayi              =  +0.66      195  |   +0.75  839 |   -0.09 1618 |   -6.11 1858 |  Ball St.
1102  Lorena Awou               =  +0.65       91  |   +0.46 1060 |   +0.19 1305 |  +26.32  231 |  Baylor
1103  Cora Horvath              =  +0.65      178  |   +0.78  824 |   -0.12 1654 |   -2.00 1555 |  East Texas A&M
1104  Julia Coleman             =  +0.65      229  |   +1.31  520 |   -0.66 2175 |   +8.15  834 |  UIC
1105  Isla Juffermans           =  +0.65      168  |   +0.26 1230 |   +0.39 1109 |   -1.83 1543 |  Col. of Charleston
1106  Erica King                =  +0.65      154  |   +0.22 1269 |   +0.43 1061 |   +3.42 1142 |  Youngstown St.
1107  JaNyla Bush               =  +0.65      148  |   -0.60 2021 |   +1.25  433 |   +6.38  940 |  Missouri St.
1108  A'Maya Holton             =  +0.65      166  |   +0.06 1432 |   +0.59  919 |   -7.84 1965 |  UIW
1109  E'Marriha Johnson         =  +0.64      100  |   +0.97  688 |   -0.33 1879 |  +10.81  692 |  Louisiana Tech
1110  Marie Outlay              =  +0.64      199  |   -0.13 1587 |   +0.77  767 |   -1.97 1550 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Breauna Ware              =  +0.64      208  |   -0.14 1590 |   +0.78  750 |   +9.49  763 |  Wake Forest
1112  Izzy Adams                =  +0.64      190  |   -0.28 1719 |   +0.92  635 |   +7.15  894 |  Bryant
1113  Nia Scott                 =  +0.64      207  |   -0.48 1903 |   +1.12  503 |   +6.98  906 |  Bryant
1114  Jordin Richardson         =  +0.64      112  |   -0.56 1975 |   +1.20  459 |   -2.15 1573 |  Radford
1115  Shay Shippen              =  +0.64      111  |   +0.91  729 |   -0.27 1810 |   -6.12 1860 |  Montana
1116  Filippa Tilliander        =  +0.64       83  |   -1.16 2472 |   +1.79  201 |  +12.80  610 |  Oregon
1117  Naya Ojukwu               =  +0.64      107  |   +0.37 1136 |   +0.27 1232 |  +16.74  463 |  California
1118  Mearah Whitehead          =  +0.63      244  |   +0.74  847 |   -0.11 1630 |   -4.64 1756 |  Wofford
1119  Olivia McGhee             =  +0.63      120  |   -0.29 1725 |   +0.92  638 |  +11.43  670 |  Virginia
1120  Marta Guilera             =  +0.63      103  |   -0.21 1648 |   +0.84  700 |   -3.52 1668 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kloe Froebe               =  +0.63      228  |   +0.92  721 |   -0.30 1834 |  +12.02  647 |  Colorado St.
1122  Courtney Smith            =  +0.63      129  |   +0.75  845 |   -0.12 1645 |   -5.97 1850 |  Morehead St.
1123  Keiara Gregory            =  +0.63      112  |   -0.62 2041 |   +1.25  430 |   +3.79 1112 |  Bethune-Cookman
1124  Taylah Murtagh            =  +0.62      200  |   -0.05 1527 |   +0.68  841 |   -2.06 1559 |  Manhattan
1125  Chloe Mann                =  +0.62      213  |   +0.42 1097 |   +0.20 1294 |   +1.79 1252 |  Grand Canyon
1126  Caroline Mullins          =  +0.61      143  |   +1.26  540 |   -0.65 2165 |   +1.67 1262 |  Coastal Carolina
1127  Francie Morris            =  +0.61      177  |   -0.58 1999 |   +1.19  463 |   -7.63 1951 |  Samford
1128  Kayl Petersen             =  +0.61      237  |   +0.97  689 |   -0.36 1907 |   +2.36 1205 |  Marquette
1129  Ally Timm                 =  +0.61      275  |   +1.43  453 |   -0.82 2315 |  +11.45  666 |  DePaul
1130  Paige Kohler              =  +0.61      172  |   -0.36 1772 |   +0.97  608 |   +2.10 1227 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Haeli Tart                =  +0.61       81  |   +0.21 1276 |   +0.40 1101 |   +7.55  867 |  Southern Ill.
1132  Jayla Hearp               =  +0.60      202  |   +0.86  773 |   -0.26 1791 |   -3.78 1690 |  East Carolina
1133  Meghan Schultz            =  +0.60      110  |   +0.25 1237 |   +0.35 1141 |   +2.46 1200 |  Green Bay
1134  Ari Woodard               =  +0.59      208  |   +1.37  486 |   -0.78 2285 |   +1.82 1249 |  Seton Hall
1135  Amit Arieli               =  +0.59      169  |   +0.69  876 |   -0.10 1628 |   -4.94 1777 |  Campbell
1136  Autumn McCall             =  +0.59      128  |   -0.05 1522 |   +0.64  871 |   +3.87 1107 |  St. Thomas (MN)
1137  Cerina Rolle              =  +0.59      254  |   +1.03  656 |   -0.44 1983 |   -2.21 1578 |  FGCU
1138  Hanna Medina Kajevic      =  +0.59       93  |   -1.04 2394 |   +1.63  271 |   +6.49  936 |  Cleveland St.
1139  Brynn Smith               =  +0.58      102  |   +0.22 1268 |   +0.37 1131 |  +14.18  557 |  Portland
1140  Madison Austin            =  +0.58       96  |   +0.90  739 |   -0.32 1862 |  +12.97  600 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Reagan Wilson             =  +0.58      133  |   +0.49 1037 |   +0.10 1406 |   +2.03 1231 |  Toledo
1142  Julia Leach               =  +0.58      176  |   -0.88 2273 |   +1.47  326 |   +1.74 1257 |  Air Force
1143  Shadasia Brackens         =  +0.58      211  |   +0.56  965 |   +0.02 1483 |   -0.14 1403 |  Old Dominion
1144  Yirsy Quéliz              =  +0.58      206  |   -0.46 1878 |   +1.04  547 |   +3.96 1096 |  Northeastern
1145  Karsen Marshall           =  +0.58      160  |   -0.22 1660 |   +0.80  735 |   +8.29  824 |  Indiana St.
1146  Sara Schmerbach           =  +0.58      108  |   +0.70  867 |   -0.12 1655 |   +2.61 1194 |  Santa Clara
1147  Shay Ijiwoye              =  +0.58      379  |   +0.78  818 |   -0.21 1738 |   -3.28 1643 |  Stanford
1148  Amourie Porter            =  +0.58      246  |   +0.48 1043 |   +0.10 1405 |   +7.11  899 |  South Fla.
1149  Terrayah McCoy            =  +0.57      174  |   +1.47  437 |   -0.90 2374 |   -3.72 1684 |  East Texas A&M
1150  Bella Pucci               =  +0.57      350  |   -0.19 1626 |   +0.76  775 |   -0.64 1443 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Olivia Olson              =  +0.57      209  |   +0.53  998 |   +0.04 1467 |   +1.81 1250 |  Marshall
1152  Shakara McCline           =  +0.57      166  |   -0.44 1858 |   +1.01  581 |   +7.75  855 |  Southern Ill.
1153  Destinee Hooks            =  +0.57      287  |   +0.05 1438 |   +0.52  993 |  +10.92  686 |  Texas Tech
1154  Brooke McLeod             =  +0.57      189  |   +0.23 1255 |   +0.34 1159 |   +0.31 1367 |  Dayton
1155  Anastasija Veljovic       =  +0.57      175  |   -0.75 2166 |   +1.32  395 |   -1.07 1481 |  Fordham
1156  Gabby Spink               =  +0.56      144  |   -0.25 1684 |   +0.81  725 |   +4.92 1033 |  Saint Louis
1157  Tyonna Bailey             =  +0.56      265  |   +0.45 1073 |   +0.11 1387 |   +4.37 1065 |  Saint Louis
1158  Maria Sánchez Pitarch     =  +0.56      219  |   -0.03 1506 |   +0.59  917 |   -2.31 1582 |  Canisius
1159  Soma Okolo                =  +0.56       88  |   +0.02 1457 |   +0.53  979 |  +24.35  279 |  Miami (FL)
1160  Jada Kendrick             =  +0.55      157  |   -0.54 1960 |   +1.09  523 |   +0.98 1318 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Tahys Da Silva            =  +0.55      238  |   -0.39 1809 |   +0.94  621 |  +10.45  710 |  Texas Tech
1162  Maggie Taylor             =  +0.55       86  |   +0.48 1042 |   +0.07 1434 |   -2.82 1615 |  Drake
1163  Karrington Asp            =  +0.55      199  |   +0.29 1190 |   +0.26 1238 |   -0.92 1471 |  North Dakota St.
1164  Eleecia Carter            =  +0.55      145  |   +0.36 1141 |   +0.19 1315 |   +5.18 1011 |  UAB
1165  Celena Grant              =  +0.55      161  |   +0.66  904 |   -0.11 1636 |   -1.88 1545 |  Canisius
1166  Kiarra McElrath           =  +0.55      209  |   -0.91 2288 |   +1.45  329 |   -4.43 1741 |  Hampton
1167  Jayda McNabb              =  +0.55      275  |   -0.33 1752 |   +0.88  668 |   +2.02 1232 |  Air Force
1168  Tamia Watkins             =  +0.55      216  |   +0.53 1007 |   +0.02 1480 |   +1.49 1278 |  Elon
1169  Caia Rose                 =  +0.55      157  |   +0.23 1256 |   +0.32 1180 |  +14.80  529 |  Wisconsin
1170  Nicole Steiner            =  +0.54      116  |   +0.40 1113 |   +0.15 1354 |   +6.43  938 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jessica Ajayi             =  +0.54      134  |   +0.55  975 |   -0.01 1513 |   +8.01  843 |  San Diego
1172  Tish Blackwood            =  +0.54       84  |   -0.31 1739 |   +0.85  690 |  +10.15  727 |  Austin Peay
1173  CJ Wilson                 =  +0.54      266  |   +0.50 1025 |   +0.04 1470 |   -4.31 1732 |  South Alabama
1174  Avery Sussex              =  +0.54      289  |   +0.67  891 |   -0.13 1666 |   +1.11 1310 |  UC Davis
1175  Vivian Iwuchukwu          =  +0.54      241  |   +1.26  539 |   -0.72 2239 |   +2.08 1229 |  Florida
1176  Bergan Kinnebrew          =  +0.54      199  |   +0.38 1130 |   +0.16 1346 |   -5.77 1836 |  UNLV
1177  Tiara Bellamy             =  +0.53      167  |   +0.28 1199 |   +0.26 1245 |   +8.48  809 |  UMBC
1178  Angela Carroll            =  +0.53      165  |   +0.30 1184 |   +0.23 1265 |   +2.34 1208 |  Arkansas St.
1179  Aurora Almón              =  +0.53       96  |   -0.28 1722 |   +0.81  723 |   +9.88  742 |  Florida
1180  Kimmie Hicks              =  +0.53       94  |   +0.52 1010 |   +0.01 1497 |  +11.96  650 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Anika Hyland              =  +0.53       77  |   +0.26 1223 |   +0.27 1236 |   +1.17 1302 |  SFA
1182  Krystal Arnason           =  +0.53      190  |   -0.41 1828 |   +0.94  625 |   +2.25 1216 |  Idaho St.
1183  Casey Harter              =  +0.52      317  |   +1.43  454 |   -0.90 2378 |   +1.63 1265 |  Northwestern
1184  Samara Morrow             =  +0.52      144  |   +1.52  420 |   -1.00 2461 |  +10.83  690 |  Abilene Christian
1185  Julia Corsentino          =  +0.52      138  |   +1.62  386 |   -1.10 2524 |   -1.74 1532 |  Marist
1186  Kya Hurt                  =  +0.52      102  |   +0.94  708 |   -0.42 1968 |  +10.62  700 |  UCF
1187  Mahogany Chandler-Roberts =  +0.52      414  |   +1.28  531 |   -0.76 2264 |   +6.56  935 |  UCF
1188  Marisa Chapman            =  +0.52      165  |   -0.43 1854 |   +0.95  620 |   +5.31 1005 |  Yale
1189  Chelsea Bishop            =  +0.52      148  |   +0.62  935 |   -0.10 1625 |   +1.19 1301 |  UT Arlington
1190  Hilary Fuller             =  +0.51      115  |   -0.60 2024 |   +1.12  513 |  +13.04  595 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Luna Ueda                 =  +0.51      242  |   +0.01 1468 |   +0.50 1003 |   +7.21  890 |  Eastern Ky.
1192  Celeste Harper            =  +0.51      155  |   +0.16 1326 |   +0.35 1144 |   -0.22 1413 |  Manhattan
1193  Katie Donovan             =  +0.51      212  |   +0.51 1015 |   -0.01 1511 |   +0.85 1328 |  Davidson
1194  Madison Roman             =  +0.51      234  |   +0.07 1427 |   +0.44 1056 |   +2.88 1174 |  UAlbany
1195  Fanta Kone                =  +0.50      186  |   -0.49 1904 |   +0.99  591 |   +0.71 1336 |  Sam Houston
1196  Emma Briggs               =  +0.50      217  |   -0.10 1566 |   +0.60  909 |   +7.25  884 |  Furman
1197  Kiara Croskey             =  +0.50      119  |   -0.42 1839 |   +0.92  639 |   +8.24  827 |  Austin Peay
1198  Isabel Joao               =  +0.50      223  |   -0.41 1826 |   +0.91  647 |   +5.92  965 |  UTEP
1199  Madisyn Jordan            =  +0.50       84  |   -0.05 1514 |   +0.54  963 |  +12.91  603 |  Wake Forest
1200  Aicha Bah                 =  +0.49      135  |   +0.15 1338 |   +0.34 1152 |   -3.83 1694 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Jaleesa Molina            =  +0.49      140  |   -0.47 1883 |   +0.96  611 |  +10.55  703 |  Syracuse
1202  Talayah Walker            =  +0.49      259  |   +0.71  865 |   -0.21 1748 |   +2.91 1172 |  Georgia Tech
1203  Sophie Hawkinson          =  +0.49      179  |   +0.67  889 |   -0.18 1714 |   -1.33 1501 |  North Dakota St.
1204  Alexis Leyva              =  +0.49      277  |   -0.38 1801 |   +0.88  672 |   -1.42 1507 |  Wichita St.
1205  Meredith Tippner          =  +0.49      320  |   -0.26 1692 |   +0.75  781 |   +5.16 1012 |  High Point
1206  Hailee Swain              =  +0.49      395  |   +0.36 1145 |   +0.13 1364 |   -3.61 1675 |  Stanford
1207  Grace Nelson              =  +0.48      133  |   +0.12 1370 |   +0.36 1136 |  +11.65  658 |  Illinois St.
1208  Brooke Walker             =  +0.48       92  |   +0.42 1092 |   +0.06 1443 |  +13.20  586 |  Colorado
1209  Xai Whitfield             =  +0.48      161  |   -0.79 2193 |   +1.27  420 |   -1.46 1509 |  Middle Tenn.
1210  Morgan Maldonado          =  +0.48      166  |   +0.47 1047 |   +0.01 1496 |   +6.81  919 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Mary Amoateng             =  +0.48      307  |   +0.69  879 |   -0.21 1745 |   +3.31 1152 |  George Mason
1212  Olivia Fleming            =  +0.48      215  |   -0.15 1599 |   +0.63  876 |   +0.98 1317 |  Lehigh
1213  Drew Jordon               =  +0.48      129  |   -0.69 2112 |   +1.17  477 |   -1.78 1539 |  New Mexico
1214  Crislyn Rose              =  +0.48      301  |   +0.53 1005 |   -0.05 1566 |   +0.50 1349 |  Arkansas St.
1215  Lydia Ledford             =  +0.47      160  |   -1.36 2609 |   +1.84  189 |   +5.64  982 |  Chattanooga
1216  Jelena Bulajic            =  +0.47      277  |   +0.79  817 |   -0.31 1854 |   +7.36  878 |  Purdue
1217  Danae Powell              =  +0.47      182  |   -1.62 2748 |   +2.10  107 |  +10.40  715 |  LMU (CA)
1218  Teryn Gardner             =  +0.47      242  |   +2.13  219 |   -1.66 2773 |   +2.31 1211 |  Gonzaga
1219  Lamiracle Lebon           =  +0.47      144  |   -0.13 1589 |   +0.60  908 |   -5.01 1781 |  Pacific
1220  Milana Nenadic            =  +0.47      107  |   +1.11  612 |   -0.65 2162 |   +0.72 1334 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Hillary Dawson            =  +0.47      132  |   +0.23 1251 |   +0.23 1264 |   +9.92  739 |  Louisiana Tech
1222  Jing Xuan Zheng           =  +0.47      247  |   -0.18 1620 |   +0.64  867 |   -6.59 1885 |  Tennessee St.
1223  Madison Fitzgibbon        =  +0.46      208  |   +1.23  557 |   -0.76 2269 |   -0.77 1456 |  Milwaukee
1224  Holly Ensoll              =  +0.46       76  |   -0.38 1798 |   +0.85  696 |   +4.02 1087 |  UC Davis
1225  Maya Anderson             =  +0.46       81  |   -0.70 2127 |   +1.17  478 |  +14.52  540 |  Ole Miss
1226  Justice Zimmerman         =  +0.46       88  |   -0.45 1870 |   +0.91  643 |  +10.31  721 |  Western Caro.
1227  Caitlin Frost             =  +0.46      141  |   +0.16 1335 |   +0.31 1185 |   +8.34  822 |  Stony Brook
1228  Miyah Brown               =  +0.46      230  |   +0.54  986 |   -0.08 1598 |   +7.59  863 |  UIC
1229  Avery Wagner              =  +0.46      190  |   +0.13 1363 |   +0.33 1160 |   -0.15 1406 |  Purdue Fort Wayne
1230  Antonicia Moultrie        =  +0.46      120  |   -0.05 1526 |   +0.51  999 |   -0.18 1410 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Abigail Casper            =  +0.45      150  |   +0.37 1135 |   +0.08 1425 |   -1.07 1480 |  Holy Cross
1232  Kyara Champagne           =  +0.45      108  |   +0.81  800 |   -0.36 1915 |  -10.33 2112 |  Chicago St.
1233  Giana Hoddinott           =  +0.45      151  |   -0.34 1756 |   +0.78  753 |   -1.23 1494 |  Rider
1234  Stella Mavuanga           =  +0.45      124  |   +0.32 1174 |   +0.13 1365 |   +6.20  949 |  Xavier
1235  Tatum Woodson             =  +0.44      151  |   -0.49 1913 |   +0.94  624 |   -8.71 2019 |  Belmont
1236  Ada Toribio               =  +0.44      262  |   +0.68  887 |   -0.24 1766 |   +7.74  856 |  VCU
1237  Joanie Quinn              =  +0.44      181  |   +0.58  958 |   -0.14 1676 |   -5.06 1787 |  La Salle
1238  Anaiah Jenkins            =  +0.44      102  |   -0.57 1987 |   +1.01  580 |   -1.57 1522 |  Radford
1239  Maria Burliga             =  +0.43      177  |   -0.59 2015 |   +1.03  562 |   +8.75  793 |  San Francisco
1240  Quinn Vice                =  +0.43      207  |   +0.69  877 |   -0.26 1792 |   -3.96 1705 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Oshauna Holland           =  +0.43      200  |   +1.40  469 |   -0.97 2425 |   +8.55  804 |  Wake Forest
1242  JaKayla Thompson          =  +0.43      121  |   -0.86 2256 |   +1.29  410 |   -2.11 1565 |  Liberty
1243  Avery Mier                =  +0.43       91  |   -0.57 1985 |   +1.00  584 |   -1.78 1538 |  Central Ark.
1244  Ava Sawi                  =  +0.43      147  |   -0.02 1497 |   +0.45 1042 |   +7.46  874 |  Furman
1245  Emani Bennett             =  +0.43      237  |   +1.04  646 |   -0.62 2131 |   -5.05 1783 |  Kansas City
1246  Brooklynn Renn            =  +0.42      154  |   +0.86  775 |   -0.43 1975 |   +3.91 1101 |  Kansas
1247  Ayala Oren                =  +0.42      260  |   +0.42 1096 |   +0.01 1501 |   +4.93 1032 |  Duquesne
1248  Caitie Gingras            =  +0.42       93  |   +1.14  593 |   -0.72 2235 |   -1.76 1534 |  Eastern Wash.
1249  Emmah McAmis              =  +0.42      227  |   +0.93  715 |   -0.52 2064 |   +1.89 1240 |  ETSU
1250  Olivia O'Meally           =  +0.42       96  |   -0.49 1907 |   +0.90  650 |   +5.19 1010 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Audrey Shindelar          =  +0.42      176  |   +0.71  862 |   -0.29 1832 |   -0.91 1468 |  South Dakota St.
1252  Harissoum Coulibaly       =  +0.41      145  |   +0.88  761 |   -0.46 2002 |  +12.98  599 |  Tennessee
1253  Zeryhia Aokuso            =  +0.41      185  |   +0.58  959 |   -0.16 1693 |   +3.44 1140 |  Gonzaga
1254  Chloe Oliver              =  +0.41      207  |   +0.50 1029 |   -0.09 1608 |   +0.46 1351 |  Cleveland St.
1255  Taliyah Parker            =  +0.40      115  |   -0.51 1930 |   +0.91  644 |   +1.73 1258 |  Florida
1256  Alyse Aby                 =  +0.39      124  |   +0.41 1103 |   -0.02 1523 |   -1.03 1476 |  Eastern Wash.
1257  Jasmyn Lott               =  +0.39      259  |   +0.18 1310 |   +0.21 1286 |   -5.61 1822 |  UNLV
1258  Jim'Miyah Branton         =  +0.39      103  |   -0.77 2183 |   +1.17  479 |   +8.02  842 |  Austin Peay
1259  Grace Galbavy             =  +0.39      163  |   -1.45 2664 |   +1.84  188 |   +9.94  737 |  Wake Forest
1260  Allie Ziebell             =  +0.39      114  |   +0.44 1075 |   -0.05 1568 |   +8.34  819 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Summah Hanson             =  +0.39      117  |   -0.21 1647 |   +0.60  910 |   +4.13 1079 |  UC Irvine
1262  Paris Santacaterina       =  +0.39      133  |   -0.92 2298 |   +1.30  399 |   -3.36 1653 |  Central Ark.
1263  Alexis Hess               =  +0.38       90  |   -0.34 1762 |   +0.73  793 |   +8.40  814 |  Sacramento St.
1264  Jayla McClinton           =  +0.38      116  |   +0.66  912 |   -0.27 1812 |   -1.66 1529 |  SIUE
1265  Jada Williams             =  +0.38       91  |   +0.90  745 |   -0.51 2059 |   -0.88 1464 |  Milwaukee
1266  Taryn Campbell            =  +0.38      181  |   +0.42 1088 |   -0.04 1557 |   -3.91 1702 |  Central Conn. St.
1267  Jazmyne Jackson           =  +0.38      241  |   +1.31  516 |   -0.93 2398 |   -0.26 1414 |  Louisiana
1268  Abbey Vallance            =  +0.38      142  |   -1.58 2729 |   +1.95  154 |   +2.65 1191 |  St. Thomas (MN)
1269  Mackenzie Wright-Rawls    =  +0.38      186  |   -0.60 2022 |   +0.98  603 |   +4.61 1052 |  NJIT
1270  Opal Bird                 =  +0.37      220  |   -0.11 1573 |   +0.48 1019 |   +8.39  816 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kennedy Henry             =  +0.37      289  |   +1.40  470 |   -1.03 2477 |   -3.05 1632 |  Villanova
1272  Lauren Bailey             =  +0.37       77  |   -0.38 1797 |   +0.75  776 |  +12.48  624 |  Furman
1273  McKynnlie Dalan           =  +0.37      149  |   -0.21 1649 |   +0.57  935 |   +3.04 1160 |  Gonzaga
1274  Anyla Herbert             =  +0.37      226  |   +0.45 1063 |   -0.09 1609 |   -0.98 1473 |  Iona
1275  Lilyana Fontcha           =  +0.37      136  |   -0.29 1728 |   +0.66  859 |   +5.71  976 |  New Mexico St.
1276  Amanda Ajobiewe           =  +0.36      197  |   -0.09 1557 |   +0.45 1048 |   +3.64 1128 |  Georgetown
1277  Alyssa Koerkenmeier       =  +0.36      220  |   -0.21 1644 |   +0.56  943 |   +4.22 1073 |  Saint Louis
1278  ZaRihanna Rudolph         =  +0.36      131  |   +1.08  630 |   -0.72 2226 |   -3.05 1631 |  Jacksonville
1279  Xiao Zhang                =  +0.36      133  |   +0.41 1102 |   -0.06 1571 |  +12.82  608 |  Iowa St.
1280  Marta Fernandez           =  +0.35      152  |   +0.39 1116 |   -0.04 1554 |   +3.01 1165 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Erin Sellers              =  +0.35      118  |   +0.13 1361 |   +0.21 1282 |   -0.60 1438 |  Seattle U
1282  Aubrey Hishaw             =  +0.34      159  |   +0.12 1380 |   +0.23 1270 |  -12.68 2237 |  Oral Roberts
1283  Kirstine Munk             =  +0.34      160  |   -0.00 1480 |   +0.34 1145 |   -7.93 1971 |  Portland St.
1284  Olivia Shaughnessy        =  +0.34       93  |   -0.38 1794 |   +0.72  802 |   +7.69  860 |  Loyola Maryland
1285  Caitlin Staley            =  +0.34      103  |   +0.95  704 |   -0.62 2136 |  +25.68  248 |  Alabama
1286  Mia James                 =  +0.34      170  |   +0.27 1215 |   +0.07 1438 |   -3.60 1673 |  Col. of Charleston
1287  Mahli Abdouch             =  +0.33      210  |   +0.81  803 |   -0.48 2024 |   -1.52 1516 |  South Dakota St.
1288  Reganne Reardon           =  +0.33      191  |   +0.43 1083 |   -0.10 1626 |   +2.55 1196 |  Army West Point
1289  Madison Eddings           =  +0.33      117  |   +0.27 1207 |   +0.06 1453 |   -6.75 1901 |  Jackson St.
1290  Khadee Hession            =  +0.33      185  |   +0.35 1150 |   -0.02 1527 |  +14.19  556 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Beautiful Waheed          =  +0.32      152  |   -0.82 2221 |   +1.14  493 |  +11.20  677 |  Arkansas
1292  Reese Zemitis             =  +0.31      260  |   +0.71  864 |   -0.39 1952 |   +1.11 1308 |  Bucknell
1293  Ella Wickstrom            =  +0.31      172  |   +0.18 1317 |   +0.14 1361 |   -2.13 1570 |  Buffalo
1294  Rose Azmoudeh             =  +0.31      175  |   +0.33 1162 |   -0.02 1525 |   -1.38 1504 |  Boston U.
1295  Jeriyah Baines            =  +0.31       86  |   +0.51 1018 |   -0.20 1733 |   -5.17 1793 |  East Texas A&M
1296  Aysia Hinton              =  +0.31      158  |   -0.09 1565 |   +0.41 1093 |  -12.77 2238 |  N.C. Central
1297  Ilse de Vries             =  +0.31      155  |   +0.18 1306 |   +0.13 1374 |   -1.94 1548 |  Stanford
1298  Tristan Rickenbacker      =  +0.30      143  |   +0.40 1109 |   -0.10 1624 |   -3.38 1654 |  East Carolina
1299  Caitlyn Kramer            =  +0.30      213  |   +0.55  983 |   -0.24 1774 |   -2.11 1564 |  Brown
1300  Aubrie Kierscht           =  +0.30       94  |   -0.92 2297 |   +1.22  451 |   +0.96 1320 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Adama Badjie Coly         =  +0.29      105  |   -0.11 1574 |   +0.40 1098 |   -1.25 1496 |  FIU
1302  Yanniah Boyd              =  +0.29      308  |   +1.11  614 |   -0.82 2316 |   -1.61 1523 |  Binghamton
1303  Chauncey Andersen         =  +0.29      124  |   -0.08 1552 |   +0.37 1130 |   +5.12 1015 |  UC Santa Barbara
1304  Elyn Bowers               =  +0.28      173  |   +0.84  785 |   -0.56 2093 |   -2.08 1562 |  Eastern Wash.
1305  Makiah Asidanya           =  +0.28       92  |   -0.75 2169 |   +1.03  556 |   +2.34 1207 |  UC Irvine
1306  Ja'naya Meyers            =  +0.28      111  |   +0.19 1298 |   +0.09 1414 |  -18.40 2526 |  Morgan St.
1307  Kayleigh Heckel           =  +0.28       84  |   -0.36 1769 |   +0.63  872 |   +2.50 1197 |  UConn
1308  Olivia Rodrigues          =  +0.28      169  |   -0.30 1731 |   +0.58  930 |   -0.83 1462 |  Providence
1309  Tierney Kelsey            =  +0.28      186  |   +0.65  914 |   -0.37 1930 |   +5.58  986 |  Memphis
1310  Sharnecce Currie-Jelks    =  +0.28      264  |   +0.98  680 |   -0.71 2218 |   +4.41 1061 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Kayla Washington          =  +0.27       89  |   +0.96  702 |   -0.68 2191 |   -4.41 1739 |  Longwood
1312  Jordan Barnes             =  +0.27       86  |   +0.49 1034 |   -0.21 1749 |   -0.30 1416 |  Rider
1313  Mia Nicastro              =  +0.27      205  |   +0.26 1219 |   +0.01 1493 |   +0.30 1369 |  Western Ill.
1314  Nevaeh Lucious            =  +0.27      135  |   -0.49 1914 |   +0.76  772 |   +4.99 1028 |  Missouri St.
1315  Kennedy Holman            =  +0.27      105  |   -1.08 2422 |   +1.35  370 |  +12.99  597 |  Oregon
1316  Ally Hollifield           =  +0.27      220  |   -0.53 1952 |   +0.81  727 |   +6.61  933 |  Western Caro.
1317  Delilah Soltys            =  +0.27      221  |   -0.54 1953 |   +0.80  731 |   +4.73 1042 |  James Madison
1318  Nina Horvath              =  +0.27      100  |   -0.50 1924 |   +0.77  770 |   -0.46 1428 |  East Texas A&M
1319  Jordan Jones              =  +0.27      145  |   -0.24 1677 |   +0.51 1000 |   +5.96  962 |  Florida
1320  Bailey Flavell            =  +0.27      304  |   +0.19 1294 |   +0.07 1436 |   -5.37 1805 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Kaemyn Bekemeier          =  +0.26      225  |   -0.49 1906 |   +0.75  777 |   +5.36 1000 |  Missouri St.
1322  Ruke Ogbevire             =  +0.26       80  |   +0.41 1099 |   -0.15 1685 |   +1.90 1239 |  Sam Houston
1323  Laura Hauge               =  +0.26      141  |   -0.04 1511 |   +0.30 1188 |   +2.71 1186 |  St. Thomas (MN)
1324  Ava Zediker               =  +0.26      263  |   +0.32 1171 |   -0.07 1578 |   -0.38 1420 |  Creighton
1325  Sofia Munoz               =  +0.26      101  |   +0.98  678 |   -0.73 2242 |   +8.74  794 |  Georgia Tech
1326  Samantha Serrano          =  +0.25      135  |   -0.74 2163 |   +1.00  586 |   -5.41 1807 |  East Texas A&M
1327  Stacy Chovino             =  +0.25      221  |   -0.38 1793 |   +0.63  881 |   +4.18 1075 |  New Mexico St.
1328  Madison Lepley            =  +0.25      123  |   +0.05 1434 |   +0.19 1309 |   -2.10 1563 |  Purdue Fort Wayne
1329  Angelina Pelayo           =  +0.24      108  |   -0.23 1669 |   +0.48 1025 |   -4.71 1762 |  Wofford
1330  Maxine Sutisna            =  +0.24       76  |   +1.06  639 |   -0.81 2310 |   -2.14 1572 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Pahlyss Hokianga          =  +0.24      129  |   +0.28 1196 |   -0.04 1556 |   +9.04  782 |  Portland
1332  Tkiyah Nelson             =  +0.24      253  |   +0.51 1023 |   -0.26 1798 |   +6.05  957 |  Southern Ill.
1333  Elle Blatchford           =  +0.24      152  |   +0.18 1315 |   +0.06 1449 |   +0.71 1337 |  North Florida
1334  Lanaijha Johnson          =  +0.24      130  |   -0.17 1618 |   +0.41 1081 |   +0.83 1329 |  Sam Houston
1335  Macey Fegan               =  +0.24      253  |   +0.60  945 |   -0.36 1914 |  -10.79 2134 |  Akron
1336  Kirston Verhulst          =  +0.24      224  |   -0.18 1621 |   +0.41 1076 |   -1.56 1521 |  Middle Tenn.
1337  Denza Allen               =  +0.24      159  |   +0.02 1460 |   +0.22 1281 |   -5.90 1844 |  Valparaiso
1338  Maayan Cohen              =  +0.23      139  |   +0.04 1439 |   +0.19 1312 |   +2.85 1176 |  Middle Tenn.
1339  Emily Eadie               =  +0.23      151  |   -0.48 1896 |   +0.71  809 |   +0.89 1327 |  Princeton
1340  Madison Howard            =  +0.23      119  |   +0.05 1437 |   +0.19 1320 |   +8.72  798 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Lev Feiman                =  +0.23      165  |   +0.62  933 |   -0.39 1942 |   +1.48 1279 |  UC San Diego
1342  CJ Latta                  =  +0.23      115  |   +0.69  874 |   -0.46 2003 |   +6.59  934 |  Boise St.
1343  Hayden Hearst             =  +0.23       83  |   +0.60  944 |   -0.37 1926 |  +16.59  468 |  Texas St.
1344  Jahda Denis               =  +0.23      284  |   +0.84  786 |   -0.61 2126 |   +3.34 1150 |  Saint Louis
1345  Jorah Eppley              =  +0.23      223  |   +0.02 1459 |   +0.21 1288 |  -10.97 2157 |  Stetson
1346  Izzy Sullivan             =  +0.23      104  |   -0.03 1504 |   +0.26 1241 |   -5.68 1829 |  Nevada
1347  Brianna Byars             =  +0.23      293  |   +0.89  749 |   -0.67 2178 |   +1.35 1288 |  Georgetown
1348  SaBreya Monsanto          =  +0.23      136  |   -1.29 2554 |   +1.51  304 |   +0.38 1358 |  ETSU
1349  Ines Bettencourt          =  +0.22      243  |   -0.50 1921 |   +0.72  796 |   +1.53 1273 |  Gonzaga
1350  Peyton White              =  +0.22       91  |   -0.45 1867 |   +0.67  848 |   -4.51 1747 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Aryelle Stevens           =  +0.22      132  |   +0.60  948 |   -0.37 1928 |   -8.98 2038 |  Georgia St.
1352  Ava Persichetti           =  +0.22      289  |   +1.14  597 |   -0.92 2388 |   +8.73  796 |  Richmond
1353  McKenna Johnson           =  +0.22      167  |   +1.01  665 |   -0.79 2291 |   -1.19 1490 |  Green Bay
1354  Tessa Towers              =  +0.22      203  |   +0.60  946 |   -0.38 1936 |   -7.00 1911 |  Ball St.
1355  Grace O'Sullivan          =  +0.22      236  |   +1.17  585 |   -0.95 2413 |   +1.85 1245 |  Princeton
1356  McKayla Hosley            =  +0.21      138  |   +0.04 1447 |   +0.18 1328 |   -3.98 1708 |  Longwood
1357  Mia Mancini               =  +0.21      232  |   -0.21 1651 |   +0.42 1068 |   +5.45  994 |  Bryant
1358  Johanna Flores            =  +0.21      182  |   -0.12 1585 |   +0.34 1158 |   -3.44 1661 |  Iona
1359  Joniyah Bland-Fitzpatrick =  +0.21      187  |   -0.05 1516 |   +0.26 1242 |   +4.48 1058 |  Bowling Green
1360  Averi Aaron               =  +0.21      204  |   +0.08 1417 |   +0.13 1368 |   +7.21  889 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Finley van Bree           =  +0.20       95  |   -0.21 1656 |   +0.42 1073 |   +6.32  943 |  Western Caro.
1362  Nyla McFadden             =  +0.20      189  |   +0.10 1397 |   +0.11 1401 |   +7.28  882 |  UCF
1363  Maya Linton               =  +0.20       91  |   +0.27 1210 |   -0.07 1591 |   +2.99 1167 |  UTSA
1364  Emma Zuniga               =  +0.20      182  |   +0.98  684 |   -0.78 2286 |   -7.48 1942 |  Portland St.
1365  Jordyn DeVaughn           =  +0.19      274  |   +0.19 1302 |   +0.01 1494 |   +1.36 1287 |  Air Force
1366  Shariah Gailes            =  +0.19      182  |   +1.35  496 |   -1.16 2560 |   -3.07 1634 |  Canisius
1367  Nila Giraud               =  +0.19      100  |   -0.37 1784 |   +0.56  948 |   +1.15 1305 |  Siena
1368  Cori Allen                =  +0.19      113  |   +0.53  999 |   -0.34 1891 |   -4.35 1734 |  Dayton
1369  Idara Udo                 =  +0.19      167  |   -0.29 1726 |   +0.48 1023 |   +1.67 1263 |  UTSA
1370  Emma Haan                 =  +0.19      281  |   +1.38  477 |   -1.20 2580 |   -0.15 1404 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Grace Booth               =  +0.18      181  |   -0.22 1659 |   +0.40 1099 |   -3.04 1628 |  USC Upstate
1372  Idaysia Mercer            =  +0.18      100  |   +0.32 1172 |   -0.13 1672 |   -1.04 1478 |  Longwood
1373  Adrianna Gonzalez         =  +0.18      265  |   +1.04  645 |   -0.86 2347 |   -0.74 1455 |  Iona
1374  Ify Nwaobi                =  +0.18      143  |   -0.62 2033 |   +0.80  736 |   -2.33 1585 |  Liberty
1375  Mackenzie Chatfield       =  +0.18      256  |   +0.81  802 |   -0.63 2148 |   -5.18 1795 |  Washington St.
1376  Kyraha Parnell            =  +0.18      124  |   +0.27 1205 |   -0.09 1616 |   +7.08  901 |  Furman
1377  Imani Daniel              =  +0.17      238  |   -0.52 1944 |   +0.69  821 |   -0.33 1417 |  Louisiana
1378  Audrey Annee              =  +0.17       91  |   -0.70 2120 |   +0.87  677 |   +4.40 1062 |  Army West Point
1379  Rayne Wright              =  +0.17      165  |   +1.68  368 |   -1.51 2722 |   +7.49  872 |  Richmond
1380  Yana Karamfilova          =  +0.17      146  |   -0.26 1695 |   +0.43 1063 |   -6.73 1900 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Dora Kastl                =  +0.17       96  |   +0.20 1292 |   -0.03 1538 |   +5.06 1020 |  Yale
1382  Marta Forsline            =  +0.16      249  |   +0.31 1179 |   -0.14 1679 |   +0.20 1373 |  UC Davis
1383  Alli Zajac                =  +0.16       91  |   +0.91  734 |   -0.74 2253 |  -17.60 2491 |  Eastern Mich.
1384  Payton Muma               =  +0.16      144  |   +0.77  828 |   -0.60 2123 |   -6.67 1891 |  Wyoming
1385  Cate MacDonald            =  +0.16      187  |   +0.25 1238 |   -0.09 1607 |   +2.78 1180 |  Dartmouth
1386  Reagan Hurst              =  +0.16      127  |   +0.79  814 |   -0.63 2144 |   -1.81 1540 |  Massachusetts
1387  Johlana Tatum             =  +0.16      125  |   -0.73 2143 |   +0.89  662 |   -7.30 1932 |  Grambling
1388  Ava Gugliuzza             =  +0.16      216  |   +0.39 1117 |   -0.24 1769 |   -1.53 1517 |  SIUE
1389  Jasmine Timmerson         =  +0.15      105  |   -0.48 1900 |   +0.63  873 |   +6.00  960 |  Davidson
1390  Diamond Watters           =  +0.15      118  |   +0.18 1314 |   -0.02 1531 |   -5.16 1792 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Olivia Medford            =  +0.15      178  |   -0.74 2151 |   +0.89  661 |   -7.94 1972 |  Tarleton St.
1392  Keandra Koorits           =  +0.15      113  |   +0.44 1078 |   -0.29 1829 |   -0.79 1458 |  Pepperdine
1393  Hope Counts               =  +0.15      136  |   +0.29 1193 |   -0.14 1675 |   -8.57 2013 |  Lipscomb
1394  Trinity Rowe              =  +0.15      205  |   +0.90  738 |   -0.76 2260 |   -0.59 1436 |  Western Ky.
1395  Braylee Winfrey           =  +0.15      129  |   +0.74  846 |   -0.60 2116 |   -3.76 1687 |  SFA
1396  Gina Nikola Pirjak        =  +0.14      152  |   -0.67 2084 |   +0.81  726 |  +12.45  628 |  Tulsa
1397  Kiyoko Proctor            =  +0.14      224  |   -0.07 1543 |   +0.21 1284 |   -2.11 1566 |  SIUE
1398  Laniah Davis              =  +0.14      103  |   -0.30 1733 |   +0.44 1055 |   -3.35 1652 |  NIU
1399  Sania Richardson          =  +0.14      229  |   -1.04 2391 |   +1.18  469 |   +5.78  974 |  Auburn
1400  Crystal Hardy             =  +0.14      102  |   -0.74 2156 |   +0.88  670 |   -8.39 2003 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Chloe Dix                 =  +0.13      109  |   +0.21 1275 |   -0.08 1595 |   -3.99 1710 |  Columbia
1402  Simone Pelish             =  +0.13      120  |   +0.62  931 |   -0.49 2034 |   -0.63 1442 |  Villanova
1403  Alexandra Eschmeyer       =  +0.13      291  |   -0.09 1559 |   +0.22 1272 |   -3.87 1697 |  Stanford
1404  Ava Raymond               =  +0.13      187  |   +0.03 1453 |   +0.10 1403 |   +1.23 1296 |  UT Arlington
1405  Grace Foster              =  +0.13      162  |   +0.20 1288 |   -0.07 1585 |   +5.99  961 |  Boise St.
1406  AVERY.HURST               =  +0.13      171  |   +0.68  885 |   -0.55 2089 |   -9.37 2059 |  Kansas City
1407  Kaylee Yarbrough          =  +0.13      190  |   -0.43 1850 |   +0.55  952 |  -10.39 2114 |  Samford
1408  Madison Davis             =  +0.12      187  |   +0.16 1328 |   -0.04 1549 |   +1.02 1316 |  Western Ill.
1409  Dakota Nap                =  +0.12       85  |   -0.03 1507 |   +0.16 1347 |   +3.79 1113 |  Weber St.
1410  Gia Vukona                =  +0.12       84  |   -0.67 2090 |   +0.79  737 |   -2.50 1595 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jordyn Dyer               =  +0.12      216  |   -0.45 1868 |   +0.57  939 |   -6.72 1899 |  Pacific
1412  Ni'Kiah Chesterfield      =  +0.12      134  |   +0.45 1067 |   -0.33 1882 |   +3.61 1132 |  Marshall
1413  Cate Carlson              =  +0.12      188  |   +0.23 1249 |   -0.12 1642 |   -3.25 1642 |  Radford
1414  Joi Williams              =  +0.12      263  |   +0.86  770 |   -0.75 2257 |   +1.24 1295 |  App State
1415  Carol Silva               =  +0.12      205  |   +0.14 1356 |   -0.02 1526 |   +4.23 1072 |  Bowling Green
1416  Neso Anisiobi             =  +0.12      166  |   +0.64  917 |   -0.53 2077 |   -9.20 2049 |  Little Rock
1417  Laila Abdurraqib          =  +0.11      163  |   +1.01  666 |   -0.90 2368 |   -4.47 1743 |  New Mexico
1418  Ashleigh Connor           =  +0.11      235  |   +0.03 1449 |   +0.08 1426 |  +12.29  631 |  Iowa St.
1419  NaTallia Urlacher         =  +0.11      187  |   -0.67 2082 |   +0.78  758 |   -5.49 1816 |  Saint Mary's (CA)
1420  Daria Shishkina           =  +0.11      217  |   -0.19 1631 |   +0.30 1187 |   +0.90 1325 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Sadie Sin                 =  +0.11      165  |   +0.60  942 |   -0.49 2035 |   +0.01 1394 |  UC San Diego
1422  MADDIE.LEACH              =  +0.11      135  |   +0.12 1371 |   -0.01 1512 |   +7.77  853 |  James Madison
1423  Izzy McPherson            =  +0.11      223  |   -0.30 1732 |   +0.41 1085 |   +3.70 1122 |  Chattanooga
1424  Keira Hudson              =  +0.11      139  |   -0.83 2231 |   +0.94  623 |   -2.84 1616 |  USC Upstate
1425  Ema Rychtecka             =  +0.10      154  |   +0.94  712 |   -0.84 2325 |   -2.60 1602 |  Delaware
1426  Elizabeth Abiara          =  +0.10      135  |   +0.54  985 |   -0.44 1984 |   +6.02  959 |  Sacramento St.
1427  Braxcynn Baker            =  +0.10      239  |   -0.52 1936 |   +0.61  892 |   +4.66 1050 |  Southern Ill.
1428  Ariana Meriedy            =  +0.10      107  |   +0.37 1139 |   -0.27 1804 |   +2.28 1213 |  Temple
1429  Rylee Bess                =  +0.10      233  |   -1.47 2673 |   +1.56  288 |   +3.08 1158 |  High Point
1430  Kennedy Hall              =  +0.09       79  |   -0.48 1901 |   +0.58  933 |   -5.94 1847 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Jadeah Marshall           =  +0.09      104  |   -0.08 1550 |   +0.17 1339 |   -1.84 1544 |  Buffalo
1432  Sophi Hutchison           =  +0.09       78  |   -0.95 2320 |   +1.04  553 |   -3.09 1636 |  La Salle
1433  Kya Smith                 =  +0.09      238  |   -0.02 1493 |   +0.11 1394 |   +2.85 1177 |  Army West Point
1434  Tyana Walker              =  +0.09      233  |   +0.04 1448 |   +0.05 1458 |   +1.29 1292 |  Elon
1435  Ritorya Tamilo            =  +0.08      264  |   -0.15 1597 |   +0.24 1263 |   -6.04 1853 |  Hawaii
1436  Ashley Redd               =  +0.08      173  |   -1.07 2412 |   +1.15  485 |   -1.01 1475 |  Binghamton
1437  Karolina Padilla          =  +0.08       79  |   -0.50 1917 |   +0.57  936 |  -15.08 2351 |  Denver
1438  Mackenzie Shivers         =  +0.08      104  |   -0.01 1484 |   +0.09 1410 |   +7.11  897 |  Oregon St.
1439  Jasmynne Gibson           =  +0.08      197  |   +0.19 1300 |   -0.11 1637 |   +6.87  917 |  UCF
1440  Meghan Murray             =  +0.08      159  |   +0.78  820 |   -0.70 2213 |   +3.55 1135 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Talasia Thomas            =  +0.07      128  |   +0.55  974 |   -0.48 2023 |   -6.00 1851 |  Kansas City
1442  Sophia Askew-Goncalves    =  +0.07      108  |   +0.15 1345 |   -0.08 1596 |  -10.96 2156 |  Grambling
1443  Emily Bratton             =  +0.07      138  |   +0.34 1155 |   -0.27 1799 |   -1.24 1495 |  Marshall
1444  Saniya Jackson            =  +0.07      154  |   +1.06  637 |   -0.99 2447 |  -13.66 2285 |  Troy
1445  Seleh Harmon              =  +0.07      154  |   +0.54  994 |   -0.47 2012 |   -0.71 1450 |  Pepperdine
1446  Makenzie Luehring         =  +0.07      164  |   +0.84  789 |   -0.77 2272 |   -9.79 2093 |  Oakland
1447  E'Zaria Adams             =  +0.07      117  |   +0.33 1166 |   -0.26 1787 |   -1.66 1530 |  IU Indy
1448  Eleonora Villa            =  +0.07      266  |   -0.54 1962 |   +0.61  893 |   -6.07 1855 |  Washington St.
1449  Micah O'Dell              =  +0.07      229  |   -1.06 2407 |   +1.13  502 |   +0.71 1335 |  Mercer
1450  Ines Zounia               =  +0.07      117  |   +0.46 1054 |   -0.39 1953 |   +1.69 1260 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Nevaeh Caffey             =  +0.07      293  |   +0.87  763 |   -0.81 2304 |   +8.36  818 |  Missouri
1452  Janie Bachmann            =  +0.06      219  |   -0.41 1829 |   +0.47 1030 |   -4.04 1711 |  Holy Cross
1453  Caylee Simpson            =  +0.06      115  |   -0.71 2133 |   +0.78  760 |  -11.84 2198 |  Alabama St.
1454  Liz Freihofer             =  +0.06      276  |   -0.64 2065 |   +0.71  812 |   +5.80  973 |  Eastern Ky.
1455  Elli Guiney               =  +0.06      205  |   -0.75 2164 |   +0.80  729 |   -1.40 1506 |  Pepperdine
1456  Savannah White            =  +0.05      224  |   +0.11 1390 |   -0.06 1572 |  -10.59 2124 |  Penn St.
1457  Abby Jegede               =  +0.04      152  |   -0.86 2252 |   +0.90  654 |   -2.33 1584 |  Col. of Charleston
1458  Madison Carlton           =  +0.04      134  |   +0.46 1062 |   -0.42 1966 |  +12.03  646 |  Houston
1459  Cortney Howell            =  +0.04      121  |   -0.65 2073 |   +0.69  824 |   -3.02 1626 |  Manhattan
1460  Sam Wills                 =  +0.04       95  |   +0.17 1322 |   -0.13 1664 |   +0.98 1319 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Shamira Morton            =  +0.04      144  |   +1.32  514 |   -1.28 2627 |   -2.27 1580 |  Seton Hall
1462  Deja Evans                =  +0.03      163  |   +0.17 1323 |   -0.13 1671 |   -5.21 1797 |  Saint Joseph's
1463  Pien Steenbergen          =  +0.03      124  |   -0.25 1683 |   +0.28 1224 |  +10.05  731 |  Texas A&M
1464  Allison Schwertner        =  +0.03      132  |   +0.46 1053 |   -0.43 1974 |   -1.56 1520 |  Boston U.
1465  Ryann Jennings            =  +0.03      241  |   +0.51 1024 |   -0.48 2018 |   +0.56 1343 |  Lehigh
1466  Sarah Miller              =  +0.03      115  |   -0.67 2093 |   +0.70  815 |   +1.37 1286 |  UC Irvine
1467  Marya Hudgins             =  +0.02       85  |   -0.26 1690 |   +0.28 1216 |  +10.60  701 |  West Virginia
1468  Teriyah McFadden          =  +0.02      219  |   -1.36 2603 |   +1.38  354 |  -11.29 2171 |  LIU
1469  Karis Thomas              =  +0.02      165  |   -0.03 1501 |   +0.05 1455 |   -1.63 1524 |  Purdue Fort Wayne
1470  Shirel Nahum              =  +0.02      143  |   +0.53 1004 |   -0.50 2048 |   +1.79 1253 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Mya Moore                 =  +0.02       90  |   -0.97 2338 |   +1.00  587 |   +4.71 1043 |  Xavier
1472  Nal'La Bennett            =  +0.02      191  |   -1.21 2506 |   +1.23  445 |   -4.83 1769 |  Longwood
1473  Timberlynn Yeast          =  +0.02      103  |   +0.55  976 |   -0.53 2076 |   +2.32 1210 |  Robert Morris
1474  Sydney Huber              =  +0.02      219  |   +1.50  428 |   -1.48 2711 |   +5.07 1018 |  Murray St.
1475  Brooklyn Hall             =  +0.02      165  |   +0.42 1089 |   -0.40 1958 |   +1.70 1259 |  Marquette
1476  Kamryn Doty               =  +0.02      179  |   -0.76 2175 |   +0.78  754 |   +0.17 1376 |  Elon
1477  Jordan Thomas             =  +0.01      133  |   +0.04 1441 |   -0.03 1532 |  +10.32  720 |  Georgia
1478  Amy Jakpa                 =  +0.01      117  |   -1.01 2371 |   +1.03  561 |   -2.55 1599 |  UNC Greensboro
1479  D'Myjah Bolds             =  +0.01      242  |   +0.62  932 |   -0.61 2128 |   +3.00 1166 |  Saint Louis
1480  Lanelle Wright            =  +0.01      141  |   +0.00 1473 |   +0.01 1500 |   +0.73 1332 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Nayli Padilla             =  +0.01      196  |   -0.29 1729 |   +0.30 1194 |   +2.21 1218 |  San Diego St.
1482  Milagros Morell           =  +0.00      127  |   +0.36 1143 |   -0.35 1900 |   -8.20 1992 |  Oakland
1483  Sydney White              =  +0.00      134  |   -0.12 1583 |   +0.13 1370 |   +1.78 1254 |  Weber St.
1484  Molly Ladwig              =  +0.00      106  |   -0.36 1778 |   +0.36 1134 |   +1.08 1312 |  Arizona
1485  Karma Wynn                =  +0.00      128  |   +0.12 1381 |   -0.11 1640 |   -9.46 2066 |  Northwestern St.
1486  T'yana Todd               =  -0.00      204  |   +0.56  967 |   -0.56 2098 |   +0.03 1386 |  Grand Canyon
1487  Jala Wilson               =  -0.00      159  |   -0.83 2237 |   +0.83  707 |   +1.95 1235 |  Mercer
1488  Marina Radocaj            =  -0.00       97  |   -0.62 2036 |   +0.61  890 |   -8.70 2018 |  Pacific
1489  Alayna Kraus              =  -0.00      149  |   -0.07 1545 |   +0.07 1435 |   +2.68 1187 |  San Diego St.
1490  Maeva GAUFFRENET          =  -0.00      105  |   +0.32 1173 |   -0.32 1870 |   -1.82 1542 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Amandine Amorich          =  -0.01      149  |   -0.21 1642 |   +0.20 1296 |   +2.33 1209 |  Loyola Maryland
1492  Kayla Lorenz              =  -0.01      162  |   +0.11 1386 |   -0.12 1643 |   -9.01 2041 |  San Jose St.
1493  Savannah Scott            =  -0.01      104  |   +0.27 1213 |   -0.28 1813 |   +5.42  996 |  Auburn
1494  Tali Fa'i                 =  -0.01      105  |   -0.39 1808 |   +0.38 1117 |   +5.31 1003 |  Sacramento St.
1495  Cloe Vecina               =  -0.01      199  |   +0.22 1265 |   -0.23 1760 |   +3.13 1156 |  Yale
1496  Juliana Rodger            =  -0.01      132  |   +1.31  521 |   -1.32 2641 |   -4.26 1728 |  Morehead St.
1497  Brecken Snotherly         =  -0.01      324  |   +0.16 1334 |   -0.17 1700 |   +3.79 1111 |  High Point
1498  Jaidyn Elam               =  -0.01       77  |   -0.68 2103 |   +0.67  849 |   -0.52 1431 |  Arkansas St.
1499  Alanna Benoit             =  -0.01      159  |   -0.34 1760 |   +0.33 1167 |   -5.89 1842 |  Quinnipiac
1500  Morgan Matthews           =  -0.01      193  |   +0.25 1231 |   -0.27 1800 |   +2.30 1212 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Skylie Barker             =  -0.02       83  |   +0.87  768 |   -0.88 2362 |   -3.44 1657 |  Idaho St.
1502  Katlin Kangur             =  -0.02       92  |   +0.42 1094 |   -0.44 1981 |   +5.62  984 |  Idaho
1503  Whitney Hart              =  -0.02      139  |   +0.45 1071 |   -0.47 2015 |   +5.24 1007 |  Southern Miss.
1504  Laura Silva               =  -0.02      156  |   -0.73 2142 |   +0.71  810 |   -7.11 1917 |  Winthrop
1505  Morgan Hawkins            =  -0.02      148  |   +0.27 1203 |   -0.30 1837 |  -17.15 2455 |  Northern Ariz.
1506  Theresa Biladi            =  -0.02      223  |   +0.23 1248 |   -0.26 1789 |  -12.22 2214 |  FDU
1507  Mia Bergstrom             =  -0.02      240  |   +0.20 1286 |   -0.22 1756 |   +2.81 1178 |  Saint Louis
1508  Amber Scalia              =  -0.02      165  |   -0.57 1977 |   +0.54  964 |   +9.05  781 |  Miami (OH)
1509  Takeira Ramey             =  -0.03      105  |   -0.61 2030 |   +0.59  923 |   -0.13 1402 |  Loyola Maryland
1510  Taylor Barner             =  -0.03      103  |   +0.22 1267 |   -0.25 1776 |   +0.30 1368 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Zoe Stewart               =  -0.03      295  |   +0.09 1409 |   -0.12 1641 |   -2.80 1612 |  Howard
1512  Sydney Mobley             =  -0.03      134  |   -0.00 1475 |   -0.03 1535 |  +16.57  469 |  Ohio St.
1513  Believe Tshibangu         =  -0.03      144  |   +0.09 1408 |   -0.12 1644 |  -14.14 2304 |  Eastern Mich.
1514  Anna Wypych               =  -0.03       78  |   -0.68 2104 |   +0.65  860 |  +16.36  478 |  Michigan St.
1515  Gabby Mundy               =  -0.03      113  |   +0.32 1168 |   -0.36 1901 |   -7.42 1940 |  Wofford
1516  Janae Kent                =  -0.03      221  |   -0.44 1863 |   +0.41 1086 |  +11.30  674 |  Texas A&M
1517  Maya Chocano              =  -0.03      119  |   -0.73 2144 |   +0.70  818 |   -1.12 1485 |  Arkansas St.
1518  Nicole Ogun               =  -0.03      192  |   -0.21 1646 |   +0.17 1334 |  -14.39 2319 |  Utah St.
1519  Anna Gooden               =  -0.04      160  |   +0.27 1212 |   -0.31 1849 |   +3.80 1110 |  Kansas
1520  Silvia Gonzalez           =  -0.04      157  |   +0.44 1079 |   -0.48 2021 |   -0.11 1399 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Eunicia Salgado           =  -0.04      282  |   +0.24 1239 |   -0.28 1816 |   +1.04 1315 |  Boston College
1522  Madison Huhn              =  -0.04       83  |   +0.76  835 |   -0.80 2297 |  -12.02 2206 |  UTRGV
1523  Jayla Constant            =  -0.04      235  |   -0.22 1662 |   +0.19 1318 |   -7.39 1937 |  UNLV
1524  Aliyah Green              =  -0.04      118  |   -0.30 1734 |   +0.26 1237 |   -6.49 1876 |  North Dakota
1525  Janna Vogelaar            =  -0.04      204  |   +0.14 1354 |   -0.18 1715 |   -3.76 1689 |  Col. of Charleston
1526  Amaya Redd                =  -0.04      122  |   -0.66 2079 |   +0.62  887 |   -2.67 1606 |  Tennessee Tech
1527  Zuri Ransom               =  -0.04      178  |   -0.87 2265 |   +0.83  711 |   -2.14 1571 |  Western Mich.
1528  Amor Harris               =  -0.04      126  |   +0.24 1241 |   -0.29 1822 |   -0.02 1397 |  George Washington
1529  Francesca Schiro          =  -0.04      328  |   +0.16 1336 |   -0.20 1731 |   +0.34 1363 |  Siena
1530  Carolina Williams         =  -0.05      212  |   +0.06 1431 |   -0.11 1633 |   +4.67 1049 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Promise Njoku             =  -0.05       83  |   -1.16 2477 |   +1.12  510 |   +4.35 1067 |  UNCW
1532  Kenleigh Woods            =  -0.05      239  |   -0.94 2317 |   +0.89  658 |   +5.36  999 |  Eastern Ky.
1533  Makayla Johnson           =  -0.05      248  |   -1.44 2661 |   +1.39  352 |   +1.29 1291 |  George Mason
1534  Maya Aguilar              =  -0.06       91  |   +0.25 1233 |   -0.31 1850 |  -12.36 2220 |  Mercyhurst
1535  Doyinsola Modesayor Lijir =  -0.06      173  |   +0.98  677 |   -1.04 2487 |   +8.27  825 |  DePaul
1536  Kendal Brueggen           =  -0.06      127  |   +0.13 1362 |   -0.19 1721 |   +3.33 1151 |  Missouri St.
1537  Maiesha Washington        =  -0.06      159  |   -0.54 1958 |   +0.48 1020 |   +3.30 1153 |  Missouri St.
1538  Aliyah Duval              =  -0.06      139  |   +0.16 1330 |   -0.22 1754 |  -16.73 2436 |  Oral Roberts
1539  Karisma Flores            =  -0.06      105  |   -0.63 2051 |   +0.57  938 |   -0.19 1412 |  UC Santa Barbara
1540  Ashlyn Rean               =  -0.06      149  |   -0.23 1666 |   +0.16 1341 |   +4.03 1086 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Monajah Ford              =  -0.07      209  |   -0.65 2074 |   +0.58  927 |   -4.50 1745 |  South Carolina St.
1542  Jacklynn Hosier           =  -0.07      262  |   +1.21  570 |   -1.28 2629 |   -0.15 1408 |  Vermont
1543  Micaela Carter            =  -0.07      238  |   +0.60  949 |   -0.67 2181 |   -6.72 1898 |  Kansas City
1544  Daisia Mitchell           =  -0.07      193  |   -1.22 2511 |   +1.15  486 |   +1.22 1297 |  App State
1545  Mya Wardle                =  -0.08      307  |   -1.03 2386 |   +0.96  614 |   -3.16 1640 |  Bradley
1546  Taylor Smith              =  -0.08      237  |   +0.49 1031 |   -0.57 2103 |   +0.78 1330 |  Gonzaga
1547  Cristina Sánchez Cerqueir =  -0.08      155  |   -0.54 1955 |   +0.46 1036 |  -10.79 2135 |  San Jose St.
1548  Kobi Barnes               =  -0.08      178  |   +1.13  600 |   -1.21 2590 |   +0.45 1352 |  West Ga.
1549  Dayana Mendes             =  -0.08      135  |   +0.22 1270 |   -0.30 1842 |  +18.89  400 |  Miami (FL)
1550  Julia Wilson              =  -0.08       88  |   +0.60  941 |   -0.69 2199 |   +1.83 1246 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Neenah George             =  -0.08      142  |   +0.49 1032 |   -0.58 2106 |   -7.25 1929 |  Northern Colo.
1552  Ellie Richardson          =  -0.09      178  |   -0.28 1713 |   +0.19 1311 |   +6.71  928 |  Western Caro.
1553  Brynn Lusby               =  -0.09       89  |   +0.07 1422 |   -0.16 1689 |   -8.50 2010 |  North Ala.
1554  Kayte-Madison Bjornstad   =  -0.09      175  |   +0.37 1137 |   -0.45 1994 |  -10.84 2143 |  Samford
1555  Cambree Blackham          =  -0.09      165  |   -0.80 2207 |   +0.71  808 |   -7.51 1943 |  Utah Valley
1556  Helena Danielewicz        =  -0.09      155  |   +0.58  956 |   -0.67 2184 |   +7.48  873 |  Wake Forest
1557  Olivia Owens              =  -0.10      149  |   +0.52 1013 |   -0.62 2138 |   +0.53 1346 |  San Diego
1558  Solenne Olenga            =  -0.10      139  |   -0.41 1834 |   +0.31 1184 |  -14.63 2329 |  Lamar University
1559  Sophie Nascimento         =  -0.11      185  |   -0.95 2318 |   +0.84  701 |  -10.32 2111 |  Sacred Heart
1560  Tatiana Collazo           =  -0.11      121  |   -1.37 2611 |   +1.26  422 |   +2.14 1222 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kyra Bruyndoncx           =  -0.11      184  |   +0.35 1153 |   -0.45 1993 |   +0.08 1383 |  Davidson
1562  Kimora Jenkins            =  -0.11      100  |   +0.18 1307 |   -0.29 1828 |   -3.10 1637 |  Mercer
1563  Jaeda Murphy              =  -0.11      210  |   -0.16 1605 |   +0.05 1460 |   -2.68 1608 |  Milwaukee
1564  Norah Gessert             =  -0.11      157  |   -0.43 1851 |   +0.32 1174 |   -0.69 1447 |  Creighton
1565  Macie Taylor              =  -0.11      214  |   +0.40 1107 |   -0.52 2061 |   -1.48 1511 |  Cleveland St.
1566  Lily Graves               =  -0.11      118  |   -0.46 1875 |   +0.34 1146 |  -10.91 2153 |  Southern Ind.
1567  Tatum West                =  -0.12      143  |   -0.20 1635 |   +0.08 1428 |   -5.00 1780 |  Northern Colo.
1568  Destini Craig             =  -0.12      171  |   +1.02  660 |   -1.14 2550 |   +0.02 1391 |  IU Indy
1569  Ave Odegard               =  -0.12       95  |   +0.79  813 |   -0.91 2380 |   -5.93 1846 |  Saint Mary's (CA)
1570  Mya Skoff                 =  -0.12      226  |   +0.95  707 |   -1.07 2509 |   -4.41 1738 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Celaine Ricco             =  -0.12      112  |   -0.58 1996 |   +0.45 1038 |  +10.82  691 |  Syracuse
1572  Sophie Sene               =  -0.12       91  |   -0.55 1972 |   +0.43 1060 |   +7.51  871 |  Colorado St.
1573  Mackenzie Blackford       =  -0.12      196  |   -0.43 1857 |   +0.31 1181 |   +0.36 1361 |  Robert Morris
1574  Clearia Peterson          =  -0.13       86  |   -1.11 2443 |   +0.98  595 |   +4.78 1039 |  Austin Peay
1575  Sophie Lentfer            =  -0.13      199  |   -0.81 2216 |   +0.68  838 |   -0.56 1433 |  UC Davis
1576  Daniele Paunksnyte        =  -0.13      315  |   -0.11 1577 |   -0.01 1517 |   +0.68 1339 |  Boston College
1577  Aeris Macon               =  -0.13      131  |   -0.50 1920 |   +0.37 1129 |   -6.55 1882 |  Grambling
1578  Bailey Barnhard           =  -0.13      253  |   -0.02 1492 |   -0.11 1635 |   +1.22 1298 |  San Diego St.
1579  Gabby Reynolds            =  -0.13      227  |   +0.75  838 |   -0.89 2365 |   +0.18 1375 |  George Washington
1580  Lizzy Gruber              =  -0.13      197  |   +0.94  711 |   -1.07 2516 |   -3.05 1630 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Kat Righeimer             =  -0.13      128  |   +1.79  331 |   -1.92 2836 |   +0.56 1344 |  Northwestern
1582  Cherie Spencer            =  -0.13      180  |   +0.17 1325 |   -0.30 1846 |   +4.26 1070 |  North Texas
1583  Valerie Norwood           =  -0.14      101  |   -0.55 1964 |   +0.41 1084 |   -4.88 1775 |  New Mexico
1584  Kaiya Rain Tucker         =  -0.14      282  |   -0.43 1848 |   +0.29 1201 |   +0.51 1347 |  Siena
1585  Kamille Brown             =  -0.14      171  |   +0.85  778 |   -0.99 2446 |   -2.57 1601 |  Western Ky.
1586  Kodee Williams-Sefo       =  -0.14      132  |   -0.43 1844 |   +0.29 1210 |   +3.61 1130 |  Xavier
1587  KaMyra Barber             =  -0.14      164  |   +0.11 1385 |   -0.25 1782 |   +1.67 1264 |  North Texas
1588  Ava Marr                  =  -0.14      147  |   +0.03 1452 |   -0.17 1702 |   +3.68 1125 |  Fresno St.
1589  Amiyah Buchanan           =  -0.14      142  |   +0.50 1028 |   -0.64 2155 |  -12.43 2223 |  Southern Ind.
1590  Norah Clark               =  -0.14      223  |   -0.67 2094 |   +0.53  982 |   -8.97 2036 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Kaylea Lacey              =  -0.15      225  |   +0.04 1443 |   -0.19 1718 |   -2.47 1593 |  Wichita St.
1592  Ally Pape                 =  -0.15      130  |   -0.83 2229 |   +0.68  842 |   -6.45 1875 |  Cornell
1593  Torri James               =  -0.15      159  |   +0.78  822 |   -0.93 2393 |   -2.01 1556 |  Western Ky.
1594  Sienna Papanastasiou-Thom =  -0.15      238  |   +1.21  572 |   -1.36 2663 |   -0.69 1445 |  Vermont
1595  Aili Tanke                =  -0.15      225  |   -0.45 1871 |   +0.30 1196 |   -8.64 2014 |  Nevada
1596  Angelina Nice             =  -0.16      219  |   -0.82 2226 |   +0.66  853 |   -4.87 1774 |  Radford
1597  Ariella Henigan           =  -0.17      242  |   -0.69 2113 |   +0.53  990 |   -3.93 1704 |  Howard
1598  Sumayah Sugapong          =  -0.17      219  |   -0.09 1563 |   -0.07 1594 |   -1.77 1537 |  Arizona
1599  Denver Carlton            =  -0.17      147  |   -0.39 1810 |   +0.22 1271 |   +0.11 1381 |  William & Mary
1600  Channing Williams         =  -0.17      131  |   -0.40 1824 |   +0.24 1262 |  -17.40 2474 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Jenna Villa               =  -0.17      257  |   +0.43 1081 |   -0.60 2119 |   +1.30 1290 |  Oregon St.
1602  Dylan Mogel               =  -0.17       76  |   -0.05 1519 |   -0.12 1653 |   +2.76 1182 |  Seattle U
1603  Desireck Nieves           =  -0.17      241  |   -0.42 1841 |   +0.25 1253 |  -12.64 2233 |  Stetson
1604  Danni Scully              =  -0.17       83  |   +0.32 1170 |   -0.50 2041 |   -1.53 1518 |  Ohio
1605  ALEX.CROUSE               =  -0.18      117  |   -0.20 1637 |   +0.02 1476 |   -4.55 1750 |  SFA
1606  Zahra King                =  -0.18      229  |   -0.48 1899 |   +0.30 1189 |   +6.11  953 |  SMU
1607  Carla Viegas              =  -0.18      262  |   +0.46 1058 |   -0.64 2151 |   +1.83 1248 |  Duquesne
1608  Kiaya Davis               =  -0.18      139  |   +0.51 1022 |   -0.68 2192 |   -7.75 1961 |  Campbell
1609  Raina McGowens            =  -0.18      233  |   -0.43 1852 |   +0.25 1251 |   +3.95 1097 |  Furman
1610  Rezia Castillo            =  -0.18      210  |   -0.23 1664 |   +0.04 1464 |   -4.16 1721 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Peyton Jones              =  -0.18      203  |   +0.08 1419 |   -0.26 1794 |   +9.73  751 |  Utah
1612  Emma Blair                =  -0.18      118  |   -0.44 1861 |   +0.26 1246 |   -3.98 1709 |  USC Upstate
1613  Tyler Edwards             =  -0.19      135  |   +0.22 1264 |   -0.41 1959 |   +0.89 1326 |  Loyola Maryland
1614  Miyah Verse               =  -0.19      197  |   -0.47 1892 |   +0.28 1213 |  +11.44  667 |  Texas A&M
1615  Carmaya Bowman            =  -0.19      101  |   -0.51 1928 |   +0.32 1178 |   -8.69 2017 |  Mercyhurst
1616  Paris Lauro               =  -0.19       79  |   +0.66  908 |   -0.85 2335 |   +0.01 1392 |  Weber St.
1617  Anna Bassett              =  -0.20      175  |   -0.37 1787 |   +0.17 1335 |   -0.78 1457 |  UC Davis
1618  Gabby Wilke               =  -0.20      141  |   -0.39 1807 |   +0.19 1314 |   -4.55 1752 |  Loyola Chicago
1619  Allison Clarke            =  -0.20      192  |   +1.35  498 |   -1.55 2735 |   +8.10  836 |  LMU (CA)
1620  Emma Najjuma              =  -0.20      118  |   -0.57 1981 |   +0.36 1132 |   +0.91 1324 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  AISSATOU.KEITA            =  -0.20       87  |   -0.57 1992 |   +0.37 1124 |   +2.63 1192 |  New Mexico St.
1622  Savannah Curry            =  -0.21      156  |   -0.47 1891 |   +0.27 1233 |   +6.65  932 |  South Fla.
1623  Alanna Tatum              =  -0.21      107  |   -1.24 2525 |   +1.04  551 |   -2.35 1587 |  ETSU
1624  Anja Ekstrom              =  -0.21      100  |   +0.76  836 |   -0.97 2423 |  -14.79 2340 |  McNeese
1625  Fabiana Poindujour        =  -0.21      200  |   +0.11 1384 |   -0.32 1871 |   -5.75 1833 |  LIU
1626  D'Asia Thomas-Harris      =  -0.21      183  |   +0.02 1458 |   -0.23 1758 |  +10.40  714 |  Arkansas
1627  Nika Lokica               =  -0.21      224  |   +0.44 1077 |   -0.65 2167 |   -2.81 1614 |  Purdue Fort Wayne
1628  Julia Hall                =  -0.21      174  |   +0.55  973 |   -0.76 2270 |   -2.07 1560 |  IU Indy
1629  Caroline Lyles            =  -0.21      185  |   -0.80 2210 |   +0.59  915 |   -9.79 2095 |  Tarleton St.
1630  Clara Koulibaly           =  -0.21      134  |   -0.24 1675 |   +0.03 1474 |   -3.02 1625 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Brenna Burk               =  -0.21      206  |   -0.16 1610 |   -0.05 1565 |   -9.96 2098 |  Little Rock
1632  Kaitlyn Duhon             =  -0.21      218  |   -0.02 1487 |   -0.20 1726 |   +4.74 1041 |  Auburn
1633  Ofek Talker               =  -0.21      113  |   +0.24 1243 |   -0.45 1992 |   +9.18  771 |  DePaul
1634  Joi Johnson               =  -0.22       94  |   +0.05 1436 |   -0.27 1802 |  -11.32 2172 |  Jackson St.
1635  Shariah Baynes            =  -0.22      161  |   -0.04 1510 |   -0.18 1716 |   +3.85 1108 |  UMBC
1636  Jada Hunter               =  -0.22      152  |   -1.34 2589 |   +1.12  509 |   +1.27 1293 |  Fresno St.
1637  Carsyn Swaney             =  -0.22      169  |   -0.17 1617 |   -0.05 1569 |   -2.96 1623 |  Middle Tenn.
1638  Ali'a Matavao             =  -0.23       96  |   -0.98 2342 |   +0.75  779 |   +5.13 1014 |  LMU (CA)
1639  Anna Kunzwiler            =  -0.23      175  |   -0.32 1745 |   +0.09 1417 |   -0.27 1415 |  Bucknell
1640  Lexi Carnegie             =  -0.23      110  |   -0.34 1763 |   +0.11 1396 |   +4.69 1045 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Blayke Brackens           =  -0.24       98  |   -0.49 1909 |   +0.25 1249 |   -7.18 1922 |  East Texas A&M
1642  Ma'Riya Vincent           =  -0.24      216  |   -0.79 2194 |   +0.55  955 |   -2.93 1620 |  Wichita St.
1643  Kaleigh Heywood           =  -0.24       78  |   -0.11 1575 |   -0.13 1658 |  -14.75 2336 |  Alabama St.
1644  Makayla Presser-Palmer    =  -0.24      199  |   +0.08 1414 |   -0.32 1873 |   -3.96 1706 |  Arizona
1645  Inés Sotelo Míguez        =  -0.24      352  |   -0.33 1755 |   +0.09 1411 |   -5.10 1789 |  Stanford
1646  Elizaveta Filchagina      =  -0.24       79  |   +0.77  827 |   -1.02 2472 |   -8.04 1981 |  Washington St.
1647  Mia Moore                 =  -0.24      120  |   -1.54 2715 |   +1.30  407 |   -8.78 2021 |  Queens (NC)
1648  Erin Rodgers              =  -0.25      122  |   -0.64 2061 |   +0.39 1105 |   -5.59 1821 |  Fla. Atlantic
1649  Sara Lewis                =  -0.25      247  |   +0.63  928 |   -0.88 2357 |   -0.15 1405 |  George Washington
1650  Julia Karpell             =  -0.25       99  |   +0.07 1425 |   -0.32 1868 |   -3.88 1698 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Ella Mahaffey             =  -0.25      162  |   -0.26 1693 |   +0.01 1495 |   -3.18 1641 |  Colgate
1652  Savannah Stricker         =  -0.25      119  |   -0.24 1674 |   -0.01 1518 |   -4.38 1735 |  New Mexico
1653  Avery Waddington          =  -0.25      168  |   +0.76  834 |   -1.02 2469 |  -11.42 2177 |  Montana
1654  LaReesha Cawthorn         =  -0.25      141  |   +0.31 1182 |   -0.56 2097 |   -9.97 2099 |  Tennessee Tech
1655  Felicia Jacobs            =  -0.26      124  |   -0.79 2199 |   +0.54  973 |   -4.26 1729 |  Hofstra
1656  Kirsten Lewis-Williams    =  -0.26      237  |   -0.79 2195 |   +0.53  985 |   +5.00 1027 |  Eastern Ky.
1657  Ella Wigal                =  -0.26      105  |   -1.35 2602 |   +1.09  524 |   -9.50 2072 |  Winthrop
1658  Taia McMechan             =  -0.26      111  |   +0.20 1293 |   -0.46 1998 |   -7.99 1976 |  Sacred Heart
1659  Liv Yergensen             =  -0.26      127  |   -1.26 2529 |   +0.99  588 |   -6.92 1908 |  Pacific
1660  Alana Rouser              =  -0.27      138  |   +0.03 1451 |   -0.31 1848 |   -2.92 1619 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jocelyn Tate              =  -0.27      139  |   -0.48 1902 |   +0.21 1287 |  -24.34 2734 |  Southern U.
1662  Niera Stevens             =  -0.27       76  |   -1.06 2406 |   +0.79  748 |   -5.69 1830 |  Mercyhurst
1663  Cece McNair               =  -0.28      113  |   -0.16 1604 |   -0.12 1646 |   -3.81 1693 |  Milwaukee
1664  Mya Kone                  =  -0.28      251  |   -1.02 2373 |   +0.74  788 |   -1.91 1547 |  Middle Tenn.
1665  Princess Okafor Nweze     =  -0.28       97  |   -0.53 1948 |   +0.24 1255 |  -12.15 2212 |  CSUN
1666  Zoli Khalil               =  -0.28      189  |   -0.47 1885 |   +0.18 1325 |   -8.30 2000 |  Towson
1667  Mariah Cross              =  -0.28      146  |   -0.24 1673 |   -0.05 1564 |   +1.37 1285 |  Temple
1668  Kourtney Grossman         =  -0.28       95  |   -0.28 1718 |   -0.01 1509 |   -4.19 1725 |  Eastern Wash.
1669  Kaitlin Cassidy           =  -0.29      125  |   +0.25 1234 |   -0.54 2085 |   -3.50 1666 |  SIUE
1670  Logan Luebbers Palmer     =  -0.29      141  |   -0.02 1488 |   -0.27 1808 |   -5.42 1809 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Nevaeh Scott              =  -0.30      191  |   -0.26 1699 |   -0.03 1537 |   -4.76 1764 |  ULM
1672  Sumer Lee                 =  -0.30      105  |   +0.17 1321 |   -0.47 2007 |  -19.96 2598 |  Cal Poly
1673  Destiny Macharia          =  -0.30       92  |   -0.24 1676 |   -0.06 1573 |  +14.78  531 |  Butler
1674  Feryal Defne Atli         =  -0.30      175  |   +0.67  892 |   -0.97 2424 |   -0.40 1423 |  App State
1675  Ashley Garner             =  -0.30      146  |   -0.94 2315 |   +0.64  869 |   -0.74 1453 |  UAB
1676  Faith Walker              =  -0.30      152  |   +0.66  911 |   -0.96 2419 |   -7.84 1966 |  Ball St.
1677  Anja Djukic               =  -0.30      162  |   -0.61 2027 |   +0.30 1186 |   -3.78 1691 |  Coastal Carolina
1678  Reagan Sipla              =  -0.30      193  |   +0.13 1360 |   -0.44 1977 |   -2.06 1558 |  IU Indy
1679  Sanai Tyler               =  -0.31       83  |   -0.81 2218 |   +0.50 1002 |   +3.47 1139 |  Monmouth
1680  Osadebamwen Igbinedion Om =  -0.31      162  |   -0.64 2057 |   +0.33 1162 |   -9.52 2075 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Taelar Felton             =  -0.31      117  |   -0.32 1747 |   +0.01 1490 |  -26.23 2778 |  Southern U.
1682  Georgi Buzzetti           =  -0.31       78  |   +0.16 1333 |   -0.47 2016 |   -4.10 1716 |  North Florida
1683  Aniya Palmer              =  -0.31      127  |   -1.40 2633 |   +1.08  531 |   -9.47 2068 |  Alabama A&M
1684  Chloe Vasquez             =  -0.31      285  |   -0.73 2145 |   +0.42 1072 |   -2.19 1576 |  Iona
1685  Khloe Lemon               =  -0.32      167  |   -0.31 1738 |   -0.00 1505 |   +0.93 1323 |  High Point
1686  Megan Hollingsworth       =  -0.32      256  |   -1.25 2526 |   +0.93  631 |   -0.02 1398 |  Boston College
1687  Frances Ulysse            =  -0.32      178  |   +1.04  643 |   -1.36 2664 |   -3.16 1639 |  Delaware
1688  Rory Conboy               =  -0.32       79  |   -0.28 1720 |   -0.04 1551 |   -5.05 1784 |  SIUE
1689  Kyra Perkins              =  -0.32      138  |   -0.05 1515 |   -0.27 1805 |   -2.69 1609 |  Ga. Southern
1690  Alaina Dadzie             =  -0.32       95  |   +1.00  670 |   -1.32 2643 |   +0.02 1389 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Josie Gilvin              =  -0.33      190  |   -0.42 1840 |   +0.09 1407 |   -3.90 1701 |  Western Ky.
1692  Julianna Almeida          =  -0.33      214  |   +1.32  511 |   -1.65 2770 |   -5.62 1824 |  Navy
1693  Molly O'Riordan           =  -0.33      191  |   -0.73 2140 |   +0.40 1104 |   -2.51 1596 |  Dayton
1694  Mary Copple               =  -0.33       94  |   -1.28 2549 |   +0.95  619 |   -5.58 1819 |  Canisius
1695  Maria Stefancova          =  -0.33       77  |   -1.15 2470 |   +0.82  717 |  -17.45 2477 |  North Ala.
1696  Chelsy Singleton          =  -0.33       86  |   -0.21 1655 |   -0.12 1648 |  -15.14 2354 |  A&M-Corpus Christi
1697  Fatima Ibrahim            =  -0.33      107  |   +0.51 1021 |   -0.84 2326 |   +0.69 1338 |  Dayton
1698  Skyla Tuthill             =  -0.34      215  |   -0.38 1800 |   +0.05 1462 |   -6.21 1866 |  Fla. Atlantic
1699  Sa'Mahn Johnson           =  -0.34      168  |   +0.92  723 |   -1.26 2614 |   -4.06 1714 |  NIU
1700  Bailey Timmons            =  -0.34      210  |   -1.15 2469 |   +0.81  724 |   -1.44 1508 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Da'Brya Clark             =  -0.34      180  |   -0.09 1562 |   -0.25 1779 |   -2.36 1589 |  Charlotte
1702  Alena Fusetti             =  -0.34      167  |   -0.13 1586 |   -0.22 1752 |   -7.55 1946 |  Mercyhurst
1703  Amina Gray                =  -0.35      275  |   -0.77 2179 |   +0.42 1067 |   -0.61 1440 |  Arkansas St.
1704  Olivia Flynn              =  -0.35      137  |   +0.38 1133 |   -0.72 2237 |   -0.58 1434 |  IU Indy
1705  Joy Madison-Key           =  -0.35      180  |   -0.69 2108 |   +0.34 1155 |   +5.90  966 |  Louisiana Tech
1706  Terryauna Griffin         =  -0.35       80  |   -0.43 1853 |   +0.08 1429 |   -0.81 1460 |  UAB
1707  Emory Klatt               =  -0.36      181  |   +0.71  860 |   -1.07 2510 |   -5.90 1843 |  Kent St.
1708  Da’Nae Jefferson          =  -0.36       93  |   -0.26 1698 |   -0.09 1615 |   -9.10 2043 |  Northern Colo.
1709  Talia Maxwell             =  -0.36      120  |   +1.04  652 |   -1.39 2678 |   -6.67 1892 |  Cal St. Fullerton
1710  Alden Yergey              =  -0.36      130  |   +0.15 1341 |   -0.51 2056 |   +2.72 1185 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Yahmani McKayle           =  -0.36      253  |   -0.45 1869 |   +0.09 1412 |   -5.21 1796 |  Massachusetts
1712  Kenley McCarn             =  -0.36      271  |   +0.22 1263 |   -0.59 2112 |  -11.75 2195 |  Belmont
1713  Cheyanne Kemp             =  -0.36      108  |   -0.21 1658 |   -0.15 1682 |   -3.54 1670 |  Central Ark.
1714  Inieye Oruh               =  -0.36      114  |   -1.05 2401 |   +0.69  827 |   -4.33 1733 |  Seton Hall
1715  JoJo Nworie               =  -0.37      163  |   -0.24 1680 |   -0.12 1649 |  -11.66 2191 |  Pacific
1716  Sarah Owona               =  -0.37      194  |   -0.42 1842 |   +0.06 1454 |   +1.42 1283 |  Chattanooga
1717  Skye Owen                 =  -0.37      105  |   -0.34 1759 |   -0.03 1545 |   -2.48 1594 |  Florida
1718  Chloe Escanillas          =  -0.37      133  |   +0.39 1120 |   -0.76 2268 |   -6.35 1871 |  Marist
1719  Emerie Bohanon            =  -0.37       84  |   +0.12 1368 |   -0.50 2039 |   -3.59 1672 |  Central Ark.
1720  Dany Diaz                 =  -0.37      127  |   -0.70 2119 |   +0.32 1169 |   -2.56 1600 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Kennedy Lee               =  -0.37      158  |   -0.84 2238 |   +0.46 1033 |   +0.54 1345 |  San Diego St.
1722  Chikae Desdunes           =  -0.38      127  |   -1.07 2415 |   +0.69  823 |  +10.34  718 |  Rutgers
1723  Charia Smith              =  -0.38      259  |   +0.65  915 |   -1.03 2475 |   -2.29 1581 |  Bradley
1724  Elise Hill                =  -0.38      143  |   -1.22 2510 |   +0.84  699 |   +4.00 1090 |  SMU
1725  Charlotte Tuhy            =  -0.38      117  |   +0.08 1415 |   -0.46 2000 |   -5.67 1828 |  Stanford
1726  Eva Bradshaw              =  -0.38       76  |   -0.07 1539 |   -0.32 1856 |   -5.87 1840 |  Stetson
1727  Vanessa Sepulveda         =  -0.38      133  |   -0.32 1741 |   -0.06 1576 |   -5.14 1790 |  Old Dominion
1728  Yaiza Paredes Diaz        =  -0.38      118  |   +0.11 1388 |   -0.49 2036 |   +5.06 1019 |  Southern Ill.
1729  Grace Carstensen          =  -0.38      122  |   -1.14 2466 |   +0.76  774 |   -8.05 1982 |  Fla. Atlantic
1730  Olivia Moore              =  -0.39      115  |   +0.27 1206 |   -0.66 2173 |  -13.53 2280 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Princess Moody            =  -0.39      266  |   -1.41 2645 |   +1.03  560 |   -2.11 1567 |  Providence
1732  Linda Amaning             =  -0.39      124  |   -0.36 1771 |   -0.03 1536 |   -5.72 1832 |  Central Ark.
1733  Helena Keane              =  -0.39      106  |   -0.60 2018 |   +0.20 1293 |   +1.24 1294 |  Yale
1734  Bolanle Yussuf            =  -0.39      108  |   -0.70 2116 |   +0.30 1191 |  +11.18  678 |  BYU
1735  Chanel Ndi                =  -0.40       97  |   -0.06 1537 |   -0.33 1883 |   -8.41 2006 |  Col. of Charleston
1736  Jalyn Brown               =  -0.40      222  |   +0.84  780 |   -1.24 2604 |   -1.73 1531 |  UT Arlington
1737  Mable Doumbia             =  -0.40      121  |   -0.71 2129 |   +0.31 1182 |   -3.58 1671 |  FIU
1738  Roge'Ne' Hillard          =  -0.40       78  |   -0.91 2294 |   +0.51  995 |  -12.94 2246 |  ULM
1739  Emma Lizotte              =  -0.40       76  |   -0.69 2109 |   +0.29 1207 |   -4.83 1770 |  Holy Cross
1740  Avery Gordon              =  -0.40      138  |   +0.14 1355 |   -0.54 2084 |   +3.78 1114 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Mia Davis                 =  -0.40      226  |   +0.20 1287 |   -0.60 2121 |   -4.06 1713 |  Old Dominion
1742  Kylie Diaz                =  -0.41      111  |   +0.23 1252 |   -0.64 2154 |   -2.05 1557 |  UMass Lowell
1743  Mason Quinn               =  -0.41      173  |   +0.44 1080 |   -0.84 2329 |   +3.98 1093 |  Boise St.
1744  Lizzie Holder             =  -0.41      130  |   -0.06 1533 |   -0.35 1895 |   -8.17 1990 |  Navy
1745  Zoey Rixter               =  -0.41      136  |   -0.68 2097 |   +0.27 1235 |   -9.71 2087 |  Hampton
1746  Sophia Pearl              =  -0.41      226  |   +0.63  930 |   -1.04 2486 |   +3.98 1092 |  Furman
1747  Kate Schat                =  -0.42      139  |   -0.01 1481 |   -0.41 1960 |   +0.50 1350 |  Santa Clara
1748  Constanza Aravena         =  -0.42      126  |   -0.64 2058 |   +0.22 1276 |   -8.41 2005 |  Valparaiso
1749  Jasmine Mckay             =  -0.42      185  |   -0.67 2091 |   +0.25 1248 |  -11.45 2179 |  New Haven
1750  Paula Pique               =  -0.42      233  |   -0.59 2005 |   +0.16 1343 |   -1.47 1510 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Olivia Smith              =  -0.43      193  |   -0.42 1836 |   -0.01 1515 |   -2.70 1610 |  IU Indy
1752  Cherish Haywood           =  -0.43      165  |   -0.51 1931 |   +0.08 1421 |   -4.17 1723 |  Radford
1753  Niveya Henley             =  -0.43      118  |   +0.42 1093 |   -0.85 2331 |   -9.26 2052 |  Saint Mary's (CA)
1754  Rieyan DeSouze            =  -0.43      113  |   -0.61 2031 |   +0.19 1317 |  +12.03  645 |  Texas A&M
1755  Jayla Williams            =  -0.43      117  |   -1.21 2503 |   +0.78  761 |   -4.15 1719 |  Creighton
1756  Emma Hart                 =  -0.43      103  |   -0.90 2285 |   +0.47 1027 |  -18.03 2512 |  Denver
1757  Mylea Monahan             =  -0.43      248  |   -0.91 2290 |   +0.48 1024 |   -5.23 1799 |  Drake
1758  Payton Dulin              =  -0.44      144  |   -0.15 1595 |   -0.29 1823 |   -8.48 2009 |  Quinnipiac
1759  Laia Crespin Pastor       =  -0.44      244  |   -0.07 1546 |   -0.36 1912 |   +2.85 1175 |  VCU
1760  Sophia Rampulla           =  -0.44       81  |   +0.48 1040 |   -0.92 2387 |   -5.45 1812 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Alexandra Eldredge        =  -0.44      147  |   -1.62 2743 |   +1.18  471 |   +0.37 1360 |  Dartmouth
1762  Karis Finley              =  -0.44      148  |   -0.73 2146 |   +0.29 1202 |   -4.85 1772 |  Drake
1763  Sophia Dignadice          =  -0.44       91  |   +0.55  971 |   -1.00 2454 |  -12.31 2217 |  CSUN
1764  Casey Vyverman            =  -0.44      172  |   -0.97 2339 |   +0.53  983 |   -3.11 1638 |  Western Mich.
1765  Jestiny Dixon             =  -0.45      134  |   -0.78 2188 |   +0.33 1161 |  -25.80 2770 |  Southern U.
1766  Siena Guttadauro          =  -0.45      124  |   +0.54  992 |   -0.99 2445 |   -2.89 1618 |  Weber St.
1767  Jaida Mcdonald            =  -0.45      116  |   -0.91 2291 |   +0.46 1034 |   -5.84 1839 |  Old Dominion
1768  Stephie Salumu            =  -0.45      167  |   -0.98 2347 |   +0.53  987 |  -14.88 2343 |  Northwestern St.
1769  Mia Broom                 =  -0.45      258  |   +0.55  981 |   -1.00 2463 |   -2.95 1622 |  Columbia
1770  Cristina Osazuwa          =  -0.46      114  |   -0.22 1663 |   -0.23 1763 |   +2.42 1202 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Bailey Breen              =  -0.46       85  |   -0.45 1872 |   -0.00 1506 |   -9.82 2096 |  Maine
1772  LAKIARA ALEXANDER         =  -0.46      217  |   -0.07 1540 |   -0.39 1949 |   -9.40 2064 |  Tennessee St.
1773  Monica Williams           =  -0.46      133  |   -1.44 2659 |   +0.98  599 |   -4.41 1737 |  Ohio
1774  Karissa Antoine           =  -0.46      176  |   +0.18 1311 |   -0.64 2157 |   -1.95 1549 |  Siena
1775  Noa Lopez Tallon          =  -0.46      161  |   +0.24 1245 |   -0.70 2211 |   -3.61 1674 |  UAlbany
1776  MELONEY.THAMES            =  -0.47      165  |   +0.06 1429 |   -0.53 2075 |   +5.84  971 |  Southern Miss.
1777  Sydney-James Desroches    =  -0.47      202  |   -0.97 2334 |   +0.50 1004 |   -0.86 1463 |  ETSU
1778  Lianna Baxter             =  -0.47      105  |   -0.51 1935 |   +0.04 1465 |   -6.09 1857 |  Oakland
1779  Colleena Bryant           =  -0.48      119  |   +1.19  579 |   -1.66 2775 |   -6.05 1854 |  Detroit Mercy
1780  Jailah Pelly              =  -0.48      216  |   +0.42 1090 |   -0.90 2375 |  -15.05 2349 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Klarissa Goode            =  -0.48      105  |   +0.31 1181 |   -0.78 2289 |   -4.80 1767 |  Binghamton
1782  Sarah Deng                =  -0.48      170  |   -1.13 2453 |   +0.65  863 |   +5.05 1021 |  LMU (CA)
1783  Payton Rechlicz           =  -0.48      247  |   -0.20 1636 |   -0.28 1821 |   -3.89 1699 |  Milwaukee
1784  Hannah Robbins            =  -0.48      122  |   +0.55  982 |   -1.03 2480 |   -1.31 1500 |  Weber St.
1785  Jermesha Frierson         =  -0.49      227  |   -0.86 2260 |   +0.38 1120 |   -1.19 1492 |  Arkansas St.
1786  Kamryn Kitchen            =  -0.49      182  |   +0.71  863 |   -1.19 2579 |   -2.64 1604 |  Coastal Carolina
1787  Elizabeth Lavoie          =  -0.49       93  |   -0.03 1500 |   -0.46 1997 |   -0.71 1449 |  New Hampshire
1788  Melissa Odom              =  -0.49       86  |   -0.26 1691 |   -0.23 1761 |   +9.15  775 |  Florida St.
1789  Miya Giles-Jones          =  -0.49      122  |   +0.06 1430 |   -0.55 2090 |  -12.90 2243 |  Florida A&M
1790  Jarahle Daniels           =  -0.49      188  |   -0.87 2266 |   +0.38 1118 |   -1.15 1487 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Alex Newson               =  -0.49      163  |   +0.01 1472 |   -0.50 2043 |   +3.89 1103 |  Rhode Island
1792  Jayda Holiman             =  -0.49       77  |   -0.16 1606 |   -0.33 1885 |  -12.80 2241 |  East Carolina
1793  Lexi Blue                 =  -0.50      230  |   +0.56  964 |   -1.06 2502 |   +0.35 1362 |  Northwestern
1794  Peyton Hoblock            =  -0.50       99  |   -0.80 2205 |   +0.30 1192 |   +0.02 1390 |  Dartmouth
1795  Madyson Elliott           =  -0.50       95  |   -0.41 1831 |   -0.09 1612 |   -9.56 2079 |  Kennesaw St.
1796  Anna Habra                =  -0.50      183  |   -0.97 2340 |   +0.47 1026 |  -18.20 2517 |  Eastern Mich.
1797  Sini Luukkonen            =  -0.50      210  |   -0.03 1508 |   -0.47 2013 |   -5.91 1845 |  Kent St.
1798  Rylie Whitehair           =  -0.50      108  |   +0.53  997 |   -1.04 2484 |  -14.47 2324 |  UTRGV
1799  Alex Covill               =  -0.51      163  |   -0.64 2060 |   +0.14 1362 |   -8.83 2026 |  Washington St.
1800  Markayla Holland          =  -0.51      246  |   -1.03 2388 |   +0.53  988 |   -3.85 1695 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alisha Murray             =  -0.51      155  |   -1.03 2383 |   +0.52  994 |  -13.44 2276 |  Alabama A&M
1802  Danielle Cameron          =  -0.51      178  |   -0.06 1534 |   -0.45 1991 |   -0.88 1466 |  Youngstown St.
1803  Allie Daniels             =  -0.52      141  |   +0.55  979 |   -1.06 2505 |  -17.62 2493 |  Wright St.
1804  Madilyn Dogs              =  -0.52      177  |   -1.20 2499 |   +0.68  834 |   +0.01 1393 |  NJIT
1805  London Harvey             =  -0.52      147  |   -1.13 2459 |   +0.61  895 |   -6.08 1856 |  Longwood
1806  Molly Joyce               =  -0.52      226  |   -0.43 1856 |   -0.09 1613 |   +2.07 1230 |  South Dakota
1807  Emmanuelle Kaldjob        =  -0.52       97  |   -0.71 2135 |   +0.19 1310 |  -15.71 2385 |  Chicago St.
1808  Claudia Lazaro            =  -0.53      156  |   -0.57 1993 |   +0.05 1459 |   -9.73 2089 |  New Haven
1809  Keelie O'Hollaren         =  -0.53      260  |   -0.40 1823 |   -0.12 1651 |   -0.80 1459 |  Air Force
1810  Tegan Young               =  -0.53      122  |   -0.15 1600 |   -0.38 1935 |   -3.64 1679 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Rita Gomes                =  -0.53       94  |   +0.15 1343 |   -0.68 2193 |   -7.63 1950 |  Milwaukee
1812  Sahnya Jah                =  -0.54      154  |   -0.43 1849 |   -0.11 1638 |   -3.07 1635 |  Cincinnati
1813  Lina Falk                 =  -0.54      159  |   -1.15 2468 |   +0.61  903 |   -3.70 1681 |  Pepperdine
1814  Elizabeth Gentry          =  -0.55      158  |   -1.62 2744 |   +1.07  537 |   -7.14 1919 |  Utah Valley
1815  Dagny Slomack             =  -0.55      151  |   -0.02 1495 |   -0.53 2073 |   +5.95  964 |  UMBC
1816  Giselle Grant             =  -0.55      137  |   -1.31 2572 |   +0.76  773 |   -4.71 1761 |  Iona
1817  Elyse Mitchell            =  -0.55      101  |   -0.75 2168 |   +0.20 1297 |  -13.16 2256 |  CSU Bakersfield
1818  Aurelie Vanderstraeten    =  -0.55      128  |   -0.57 1994 |   +0.02 1479 |   -1.14 1486 |  Bowling Green
1819  Naia Tanuvasa             =  -0.55      130  |   -0.93 2303 |   +0.37 1121 |   -6.13 1861 |  Utah Valley
1820  Antil Snoddy              =  -0.56       94  |   -0.53 1947 |   -0.03 1540 |   +1.50 1277 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Claudia Fiel              =  -0.56      207  |   -1.11 2441 |   +0.55  957 |   +0.08 1384 |  Iona
1822  Zeynep Ozel               =  -0.56      190  |   -0.69 2107 |   +0.13 1369 |   +0.37 1359 |  Dartmouth
1823  Shyla Montgomery          =  -0.56      237  |   -1.40 2638 |   +0.84  697 |   +0.03 1387 |  UAlbany
1824  Tiani Ellison             =  -0.56      124  |   -0.16 1611 |   -0.39 1954 |   -7.41 1939 |  Central Ark.
1825  Olivia Brown              =  -0.56      163  |   -0.05 1529 |   -0.51 2053 |  -17.61 2492 |  Wright St.
1826  Aniya Hubbard             =  -0.56      234  |   -0.19 1628 |   -0.37 1929 |  -10.49 2118 |  Troy
1827  Ayianna Johnson           =  -0.56      123  |   -0.56 1973 |   -0.01 1508 |   +8.34  821 |  Arkansas
1828  Christina Liggio          =  -0.56      120  |   -0.36 1775 |   -0.21 1736 |   -5.43 1810 |  Navy
1829  Morgan Sieper             =  -0.56      185  |   +0.29 1192 |   -0.85 2337 |   -9.29 2054 |  Tennessee Tech
1830  Ava Markowski             =  -0.57      165  |   -0.41 1832 |   -0.16 1686 |   -8.08 1984 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Tatum Brown               =  -0.57      138  |   +0.38 1129 |   -0.95 2412 |   -7.82 1963 |  Jacksonville
1832  Vivian Onugha             =  -0.57      126  |   -0.95 2324 |   +0.38 1119 |   -8.26 1996 |  Fla. Atlantic
1833  Deborah Orianegbena       =  -0.58      210  |   +0.33 1160 |   -0.91 2381 |   -6.33 1870 |  South Alabama
1834  Angel Jones               =  -0.58      171  |   -0.95 2321 |   +0.37 1126 |   -4.98 1779 |  Hofstra
1835  Leyocha Marigney          =  -0.58      102  |   -0.77 2184 |   +0.19 1308 |   -6.94 1909 |  Marshall
1836  Quinn Boettinger          =  -0.58      130  |   -0.27 1705 |   -0.32 1861 |   -6.71 1897 |  Navy
1837  Brianna Hill              =  -0.59       80  |   -1.18 2483 |   +0.59  918 |  -17.45 2478 |  Chicago St.
1838  Ashlynn Chlarson          =  -0.59       98  |   -0.27 1707 |   -0.32 1858 |   -4.21 1726 |  Grand Canyon
1839  Da'Naya Ross              =  -0.59      249  |   +0.24 1240 |   -0.83 2320 |  -10.80 2136 |  Grambling
1840  Tayla Barros              =  -0.59      163  |   -0.88 2271 |   +0.29 1199 |  -10.90 2150 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Cameron McNamara          =  -0.59      198  |   -0.55 1969 |   -0.04 1547 |   +2.93 1171 |  Bryant
1842  Lexi Carlsen              =  -0.59      171  |   +0.64  922 |   -1.23 2596 |   -7.65 1953 |  Drake
1843  Ari Turla                 =  -0.59       95  |   +0.12 1378 |   -0.71 2219 |   -8.77 2020 |  FGCU
1844  Isabella Miljkovic        =  -0.59       82  |   -0.52 1945 |   -0.07 1589 |   -5.31 1803 |  Western Mich.
1845  Mary Gibbons              =  -0.60      193  |   -0.67 2089 |   +0.07 1432 |   -7.36 1935 |  Navy
1846  Addison Godby             =  -0.60      191  |   -1.35 2595 |   +0.75  778 |  -13.14 2255 |  Stetson
1847  Kailah Correa             =  -0.60      117  |   -0.74 2157 |   +0.14 1360 |   +2.10 1226 |  Monmouth
1848  Paula Lopez               =  -0.60      277  |   -0.28 1714 |   -0.33 1876 |   -5.97 1849 |  Detroit Mercy
1849  Na-kyah Williams          =  -0.60      162  |   -1.11 2444 |   +0.51  998 |   -7.91 1969 |  Central Conn. St.
1850  Kasey Bretones            =  -0.61      198  |   +0.26 1220 |   -0.87 2352 |   -6.83 1904 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Aidan Langley             =  -0.61      153  |   -0.03 1498 |   -0.58 2110 |   -0.89 1467 |  Loyola Maryland
1852  Kayden Clark              =  -0.61      164  |   +0.32 1167 |   -0.93 2397 |  -13.46 2277 |  Le Moyne
1853  Emilie Beggs              =  -0.61       96  |   +0.38 1131 |   -0.99 2443 |   +2.13 1223 |  San Francisco
1854  Brooklyn Vaughn           =  -0.61      234  |   +0.20 1290 |   -0.81 2307 |   -6.16 1864 |  Loyola Chicago
1855  Myka Perry                =  -0.61      148  |   -0.11 1572 |   -0.50 2047 |   -6.66 1888 |  SFA
1856  Sarah Taub                =  -0.61       78  |   -1.48 2681 |   +0.87  679 |  -16.84 2444 |  McNeese
1857  Charish Thompson          =  -0.61      159  |   -0.76 2176 |   +0.15 1352 |   -3.32 1649 |  Charlotte
1858  Deborah Ogayemi           =  -0.61      169  |   -1.07 2413 |   +0.45 1041 |   -2.25 1579 |  Sam Houston
1859  Jaelynn Housey            =  -0.62      209  |   -0.70 2121 |   +0.08 1423 |   -6.62 1887 |  Fla. Atlantic
1860  Dresha Moore              =  -0.62      146  |   -0.38 1802 |   -0.23 1762 |  -13.91 2293 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Grace Hintz               =  -0.62      130  |   +0.98  679 |   -1.60 2756 |   -3.63 1677 |  Weber St.
1862  Abby Duchscherer          =  -0.62       80  |   +0.01 1467 |   -0.63 2143 |  -11.66 2192 |  North Dakota
1863  Sofia Moschen             =  -0.62       76  |   -0.81 2214 |   +0.19 1316 |  -17.27 2464 |  Stetson
1864  Aaryn Battle              =  -0.62      180  |   -1.57 2728 |   +0.95  618 |   -9.64 2084 |  Hampton
1865  Justus Fitzgerald         =  -0.63       99  |   -1.07 2418 |   +0.45 1046 |   -7.52 1944 |  Hampton
1866  Kendall Barnes            =  -0.63      100  |   -0.18 1623 |   -0.45 1986 |   -6.49 1877 |  Milwaukee
1867  Maria Serrano             =  -0.63      105  |   -0.86 2254 |   +0.23 1266 |  -19.37 2570 |  Evansville
1868  Avani Tella               =  -0.63      124  |   -1.64 2759 |   +1.01  576 |   -2.00 1554 |  Mercer
1869  Alexis Riggs              =  -0.63      114  |   -0.24 1679 |   -0.39 1939 |   -3.06 1633 |  VCU
1870  Malaya Jones              =  -0.63      289  |   -1.20 2496 |   +0.56  944 |   -2.17 1574 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Izzy Pugh                 =  -0.63      171  |   +0.43 1086 |   -1.06 2506 |   -5.15 1791 |  Milwaukee
1872  Jocelyne Grier            =  -0.63      348  |   -0.45 1865 |   -0.19 1720 |   -0.16 1409 |  Boston College
1873  Marley Long               =  -0.63      125  |   -0.10 1569 |   -0.53 2078 |   -3.51 1667 |  William & Mary
1874  Vera Söderblom            =  -0.64      105  |   -0.67 2092 |   +0.04 1469 |   -9.29 2055 |  USC Upstate
1875  Jorynn Ross               =  -0.64      108  |   -0.34 1758 |   -0.30 1841 |   +8.70  800 |  Houston
1876  Ella Kreuzer              =  -0.64      190  |   +0.08 1420 |   -0.72 2224 |   -2.94 1621 |  Bucknell
1877  Lilli Barnes              =  -0.64      239  |   +0.64  921 |   -1.28 2624 |  -10.01 2101 |  Ball St.
1878  Peyton Bradley            =  -0.64      156  |   -0.19 1630 |   -0.46 1995 |   -2.37 1590 |  UAB
1879  Maria Anais Rodriguez     =  -0.65      167  |   -1.19 2495 |   +0.55  960 |   +0.41 1356 |  Xavier
1880  Madison Ruff              =  -0.65      153  |   -1.02 2372 |   +0.37 1122 |   -8.30 1999 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Anaya Karriem             =  -0.65      137  |   -0.66 2076 |   +0.01 1491 |  -14.29 2313 |  N.C. A&T
1882  Sira Diarra               =  -0.65       79  |   -0.84 2243 |   +0.19 1306 |   -1.76 1536 |  Robert Morris
1883  Jasmine Davis             =  -0.65      204  |   -0.51 1929 |   -0.14 1677 |  -17.02 2449 |  Ark.-Pine Bluff
1884  Carrington Jones          =  -0.65      237  |   +0.29 1187 |   -0.94 2407 |  -16.65 2432 |  Southeast Mo. St.
1885  Charlotte Abraham         =  -0.65      191  |   -0.36 1776 |   -0.29 1826 |   -8.19 1991 |  Washington St.
1886  Nicole Melious            =  -0.65      325  |   +0.59  950 |   -1.24 2602 |   +0.17 1378 |  Siena
1887  Mirembe Twehamye Montanan =  -0.65      203  |   +0.67  888 |   -1.32 2644 |  -17.28 2466 |  Utah St.
1888  Mildred Dibua             =  -0.65      201  |   -0.57 1991 |   -0.08 1597 |   -6.56 1883 |  East Carolina
1889  Skyler Walker             =  -0.66      115  |   -1.14 2464 |   +0.48 1018 |  -15.93 2405 |  Stonehill
1890  Mia Hammonds              =  -0.66      174  |   -0.40 1817 |   -0.26 1795 |   -1.03 1477 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Alli Carlson              =  -0.66      207  |   -1.85 2818 |   +1.19  461 |   -3.90 1700 |  Western Mich.
1892  Hannah Coons              =  -0.66      119  |   +0.94  709 |   -1.60 2757 |  -19.23 2563 |  Oral Roberts
1893  Keke Butler               =  -0.66      151  |   -1.10 2438 |   +0.44 1057 |   -8.06 1983 |  Fla. Atlantic
1894  Maria Messling            =  -0.66      149  |   -0.32 1742 |   -0.34 1892 |   -2.80 1613 |  Western Ill.
1895  Naiya Carney              =  -0.66       96  |   -1.16 2473 |   +0.49 1015 |  -22.65 2677 |  A&M-Corpus Christi
1896  Amy Kurkowski             =  -0.67      173  |   -0.67 2087 |   +0.01 1502 |  -10.24 2108 |  North Ala.
1897  Averie Harding            =  -0.67      141  |   -0.35 1768 |   -0.31 1855 |   -0.38 1419 |  New Hampshire
1898  Halle Dolliver            =  -0.67      208  |   +0.81  808 |   -1.47 2709 |   -8.48 2008 |  Omaha
1899  Kelian Cedano             =  -0.67      138  |   +0.26 1228 |   -0.93 2395 |   -6.78 1902 |  Hofstra
1900  Maya Thompson             =  -0.67      105  |   +1.42  456 |   -2.10 2880 |   -9.06 2042 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Nuria Ausaverri           =  -0.68      103  |   +0.19 1299 |   -0.86 2349 |   -0.70 1448 |  Boston College
1902  Hildur Gunnsteinsdóttir   =  -0.68      129  |   -0.50 1922 |   -0.18 1708 |   -5.28 1801 |  Boston U.
1903  Abbie Boutilier           =  -0.68      171  |   -1.84 2813 |   +1.16  483 |  -16.11 2414 |  Eastern Ill.
1904  Brynna Pukis              =  -0.68      108  |   -1.41 2639 |   +0.73  795 |   -0.11 1400 |  Idaho
1905  Wilma Tuomi               =  -0.68      198  |   -1.03 2380 |   +0.34 1148 |   -2.89 1617 |  Iona
1906  Hannah Moss               =  -0.68      125  |   -0.24 1671 |   -0.45 1989 |   +1.89 1241 |  Western Caro.
1907  Mikayla Parks             =  -0.68      176  |   -0.35 1766 |   -0.33 1887 |   +3.41 1145 |  Kansas St.
1908  McKenna Johnson           =  -0.68       89  |   -0.75 2167 |   +0.07 1440 |   -6.69 1896 |  North Dakota St.
1909  Taylor Derkack            =  -0.68      113  |   -0.05 1517 |   -0.64 2152 |   -8.41 2004 |  Massachusetts
1910  Genevive Wedemeyer        =  -0.69      169  |   -0.52 1942 |   -0.17 1698 |   +1.86 1243 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kaylin Jackson            =  -0.69      132  |   -1.50 2693 |   +0.80  730 |   +4.01 1089 |  SMU
1912  Cora Olsen                =  -0.69      147  |   -1.13 2458 |   +0.44 1054 |   -6.39 1872 |  Omaha
1913  Alex Pirog                =  -0.69       90  |   -0.52 1940 |   -0.17 1705 |  -11.43 2178 |  Northern Colo.
1914  Nora Arozena              =  -0.69       77  |   -1.41 2641 |   +0.72  804 |   -5.62 1825 |  Boston College
1915  Nya Burns                 =  -0.70      185  |   -0.75 2171 |   +0.06 1452 |   -1.27 1497 |  UAB
1916  Ineivi Plata              =  -0.70      209  |   -0.41 1835 |   -0.28 1819 |  -17.76 2501 |  Saint Peter's
1917  KK Brodie                 =  -0.70      184  |   -0.77 2177 |   +0.07 1437 |  -13.70 2286 |  Belmont
1918  Aisha Dabo                =  -0.70      115  |   -0.58 2004 |   -0.11 1639 |   -4.86 1773 |  Drexel
1919  Ava Card                  =  -0.70      107  |   +0.10 1391 |   -0.80 2299 |   +0.41 1355 |  Chattanooga
1920  Aoibhe Gormley            =  -0.70      146  |   -0.06 1531 |   -0.65 2161 |   -4.21 1727 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  SAMIAH.PUCKETT            =  -0.70       99  |   -0.47 1887 |   -0.23 1764 |  -10.71 2128 |  South Carolina St.
1922  Morgan Borgstadt          =  -0.70      166  |   -1.48 2685 |   +0.78  757 |  -13.21 2259 |  UIW
1923  Shelcie LeBlanc           =  -0.71      101  |   -0.67 2085 |   -0.04 1553 |   -7.20 1923 |  Nicholls
1924  Nia Coleman               =  -0.71      253  |   +0.27 1217 |   -0.97 2428 |  -11.90 2202 |  West Florida
1925  MD Ntambue                =  -0.71      271  |   -0.65 2066 |   -0.06 1575 |   -6.68 1894 |  Loyola Chicago
1926  Caitlyn Jones             =  -0.71      398  |   +0.44 1074 |   -1.15 2554 |   +4.39 1063 |  UCF
1927  Paige Engels              =  -0.71       97  |   -0.55 1965 |   -0.16 1692 |  -15.44 2368 |  Cornell
1928  Anilys Rolon              =  -0.71      172  |   -0.66 2080 |   -0.05 1567 |   -5.71 1831 |  Col. of Charleston
1929  Jamiria Jones             =  -0.72      181  |   -0.78 2190 |   +0.06 1444 |   -4.65 1757 |  Ga. Southern
1930  Lea Vukic                 =  -0.72      125  |   -1.27 2539 |   +0.55  956 |   +1.34 1289 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Emma Deste                =  -0.72       98  |   -0.98 2351 |   +0.26 1239 |  -19.14 2561 |  North Ala.
1932  Taylor Spencer            =  -0.72       77  |   -0.09 1561 |   -0.63 2145 |   -5.44 1811 |  Sam Houston
1933  Makayla Minshall          =  -0.72      131  |   -0.24 1682 |   -0.48 2025 |  -15.74 2387 |  Queens (NC)
1934  Mariah Sain               =  -0.73      237  |   -0.21 1650 |   -0.52 2062 |   -3.03 1627 |  Charlotte
1935  Madison Ohm               =  -0.73      225  |   -0.03 1505 |   -0.69 2204 |   -7.40 1938 |  Marist
1936  Amany Lopez               =  -0.73       80  |   -0.62 2046 |   -0.11 1631 |  -14.27 2312 |  UNC Asheville
1937  Kylie Marshall            =  -0.73      142  |   -1.01 2367 |   +0.28 1220 |   +5.11 1016 |  Southern Miss.
1938  Myah Hazelton             =  -0.73      114  |   -1.64 2755 |   +0.90  648 |   +9.85  745 |  Rice
1939  Mikayla Johnson           =  -0.73      105  |   -0.46 1877 |   -0.27 1806 |   +4.56 1054 |  UCF
1940  Lexi Sepulveda            =  -0.73      143  |   -1.00 2363 |   +0.27 1227 |  -14.72 2334 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Maya Woodson              =  -0.73      142  |   -0.85 2249 |   +0.12 1384 |   -9.63 2083 |  Hampton
1942  Jada Cook                 =  -0.74      129  |   +0.14 1359 |   -0.87 2351 |   +0.04 1385 |  Stony Brook
1943  Gabriella Morales         =  -0.74      114  |   -0.57 1978 |   -0.17 1703 |  -10.83 2142 |  Jacksonville St.
1944  Meghan Gentile            =  -0.74      205  |   +0.75  844 |   -1.49 2712 |   -1.33 1502 |  West Ga.
1945  Ellery Minch              =  -0.74       82  |   -0.20 1640 |   -0.54 2082 |   -8.29 1998 |  Western Ky.
1946  Camri Hobbs               =  -0.74      124  |   -0.27 1704 |   -0.48 2022 |   +3.03 1162 |  Western Caro.
1947  Jada Mills                =  -0.75      127  |   -0.94 2313 |   +0.20 1302 |  -17.93 2508 |  Saint Peter's
1948  Colleen Phiri             =  -0.75      226  |   -0.81 2215 |   +0.06 1450 |   -5.59 1820 |  Holy Cross
1949  Gracie Gallegos           =  -0.75      187  |   -0.65 2068 |   -0.10 1627 |   -1.31 1499 |  UC Irvine
1950  Taylor Ross               =  -0.75      121  |   +0.47 1048 |   -1.22 2594 |   -3.53 1669 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  MG Talle                  =  -0.75      178  |   -0.98 2341 |   +0.22 1274 |   -3.66 1680 |  Dayton
1952  Elauni Bennett            =  -0.75      190  |   -0.37 1782 |   -0.39 1940 |   -9.53 2076 |  Kansas City
1953  Erica Carr                =  -0.76      157  |   -0.07 1541 |   -0.69 2197 |  -16.16 2416 |  Northwestern St.
1954  Briana Rivera             =  -0.76      220  |   -0.79 2196 |   +0.03 1472 |  -12.33 2218 |  Samford
1955  Fantasia James            =  -0.76      146  |   -1.48 2684 |   +0.72  797 |   -9.39 2061 |  FIU
1956  Jasmine Nivar             =  -0.76      131  |   -1.05 2399 |   +0.29 1204 |   +6.06  956 |  Florida St.
1957  Alexica Murphy            =  -0.76      150  |   +0.25 1235 |   -1.01 2467 |  -10.71 2130 |  South Carolina St.
1958  Maddie Heiss              =  -0.76      244  |   -0.03 1502 |   -0.73 2248 |  -10.04 2102 |  Wofford
1959  Tia Bryant                =  -0.77       83  |   -0.02 1491 |   -0.74 2252 |  -17.79 2502 |  Gardner-Webb
1960  Kendall Scott             =  -0.77      130  |   -0.26 1696 |   -0.50 2051 |  -13.52 2278 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Cam Ward                  =  -0.77      170  |   +0.51 1016 |   -1.28 2628 |  -10.06 2103 |  Jacksonville St.
1962  Mya Nicholson             =  -0.78      116  |   -0.98 2349 |   +0.20 1295 |  -13.99 2295 |  UNI
1963  Noelle Anthon             =  -0.78       76  |   -0.67 2088 |   -0.11 1634 |   -0.59 1435 |  Marquette
1964  Kayla Cleaveland          =  -0.78      260  |   -0.69 2111 |   -0.09 1611 |   -4.13 1718 |  Ga. Southern
1965  Rissi Smith               =  -0.78       87  |   +0.10 1396 |   -0.88 2358 |  -18.43 2530 |  Stonehill
1966  Dani Guedet               =  -0.78      168  |   +0.46 1061 |   -1.24 2606 |  -10.46 2116 |  Valparaiso
1967  Mari Milton               =  -0.78      282  |   -1.04 2393 |   +0.26 1240 |   -4.53 1749 |  Wichita St.
1968  Mary-Kate Tshibuabua      =  -0.79      205  |   +0.19 1297 |   -0.98 2434 |   -0.44 1426 |  George Mason
1969  Skylar Durley             =  -0.79      147  |   -0.21 1654 |   -0.58 2105 |  -12.59 2231 |  Penn St.
1970  Anya George               =  -0.79      189  |   -1.38 2617 |   +0.59  924 |  -19.11 2560 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Audrey Bhesania           =  -0.79      116  |   -0.97 2333 |   +0.17 1333 |  -10.50 2119 |  Saint Mary's (CA)
1972  Allie Roden               =  -0.79       83  |   +0.02 1463 |   -0.81 2306 |   +2.78 1181 |  Colorado St.
1973  Valencia Fontenelle-Posso =  -0.80      208  |   +0.09 1407 |   -0.88 2364 |  -17.73 2499 |  McNeese
1974  Angela Le Faou            =  -0.80      156  |   -0.08 1551 |   -0.72 2228 |   -8.44 2007 |  Loyola Chicago
1975  Addison Rhodes            =  -0.80      139  |   -0.44 1859 |   -0.36 1916 |   -3.29 1645 |  Fairfield
1976  Malia Tharpe              =  -0.80       95  |   +0.12 1367 |   -0.93 2394 |   -4.95 1778 |  FIU
1977  Olivia Kulyk              =  -0.81      114  |   -0.60 2020 |   -0.21 1739 |  -10.78 2132 |  Fordham
1978  Mia Gaines                =  -0.81       81  |   -0.87 2264 |   +0.06 1446 |   -4.73 1763 |  Southern Ill.
1979  Victoria Rivera           =  -0.81      209  |   -1.05 2403 |   +0.24 1258 |  -11.28 2169 |  Pacific
1980  Amiyah Donaldson          =  -0.81       84  |   -1.14 2463 |   +0.33 1165 |   -9.73 2088 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Jenna Cook                =  -0.81       81  |   -0.51 1933 |   -0.30 1840 |  -14.25 2310 |  Central Ark.
1982  Alanna Neale              =  -0.82      262  |   -0.05 1513 |   -0.77 2275 |   -2.20 1577 |  Seattle U
1983  Indya Davis               =  -0.82      188  |   -1.15 2467 |   +0.33 1164 |  -23.70 2710 |  Central Mich.
1984  Audreonia Benson          =  -0.82      143  |   -1.84 2814 |   +1.02  574 |   -4.58 1754 |  Arkansas St.
1985  Sofia Vitucci             =  -0.82      227  |   +0.59  953 |   -1.41 2686 |   -5.06 1785 |  Canisius
1986  Asa Wolfram               =  -0.82       99  |   -1.23 2516 |   +0.40 1097 |   -3.63 1678 |  Idaho St.
1987  Quinn Eubank              =  -0.82      255  |   -0.33 1750 |   -0.50 2038 |  -12.65 2234 |  Belmont
1988  Kelyn Johnson             =  -0.83       89  |   -0.85 2247 |   +0.02 1477 |  -18.60 2537 |  Evansville
1989  Ella Wedin                =  -0.83      114  |   -0.66 2075 |   -0.17 1699 |  -11.25 2166 |  Saint Mary's (CA)
1990  Emilie Sorensen           =  -0.83      213  |   -0.53 1951 |   -0.30 1838 |   -4.18 1724 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Mylee Stiefel             =  -0.84       82  |   -1.47 2672 |   +0.63  874 |   -9.11 2045 |  Western Ill.
1992  Mya Zaccagnini            =  -0.84      101  |   +0.99  676 |   -1.83 2821 |  -15.56 2377 |  Iona
1993  Lili Harrison             =  -0.84       80  |   -1.14 2461 |   +0.30 1193 |   -9.51 2074 |  Wichita St.
1994  Aiyanna Culver            =  -0.84       76  |   -0.21 1653 |   -0.63 2141 |  -12.15 2210 |  ULM
1995  Nia Chima                 =  -0.84      152  |   -0.78 2185 |   -0.07 1579 |   -1.66 1528 |  UMass Lowell
1996  Jessie Joaquim            =  -0.84      205  |   -1.18 2492 |   +0.34 1147 |  -12.95 2247 |  Akron
1997  Maren Schmotzer           =  -0.84      140  |   -0.95 2329 |   +0.11 1390 |  -13.21 2258 |  UNI
1998  Eva Wilkerson             =  -0.84      179  |   -1.56 2719 |   +0.71  807 |   -9.58 2081 |  Towson
1999  Elyse MacDonough          =  -0.84      162  |   -0.35 1765 |   -0.50 2042 |   -0.74 1454 |  St. Bonaventure
2000  Destinee Salgado          =  -0.84       90  |   -0.06 1535 |   -0.78 2287 |   -5.81 1837 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Catherine Gilwee          =  -0.84      286  |   +1.25  549 |   -2.09 2879 |   -2.39 1592 |  Vermont
2002  Leila Nunez               =  -0.85      271  |   -0.58 1995 |   -0.27 1801 |  -10.89 2147 |  LIU
2003  Haya Abdel Aal            =  -0.85       92  |   -0.74 2159 |   -0.11 1632 |  -22.30 2666 |  Bellarmine
2004  Tracey Bershers           =  -0.85      139  |   -0.52 1938 |   -0.33 1886 |  -10.50 2120 |  Kennesaw St.
2005  Mame Kane                 =  -0.85      121  |   -0.92 2296 |   +0.07 1441 |  -29.86 2837 |  Texas Southern
2006  Audrey Shields            =  -0.85      125  |   -0.59 2009 |   -0.26 1797 |   -4.28 1731 |  Providence
2007  Jayci Allen               =  -0.85      222  |   +0.93  716 |   -1.79 2814 |   +1.62 1267 |  Indiana St.
2008  Dianna Blake              =  -0.86      112  |   -0.98 2350 |   +0.12 1379 |  -24.03 2719 |  N.C. Central
2009  Kayanna Cox               =  -0.86      142  |   +0.11 1383 |   -0.97 2431 |  -13.54 2281 |  UIW
2010  Shakirah Edwards          =  -0.86      190  |   -1.31 2570 |   +0.45 1045 |  -12.99 2251 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Kyaija Stewart            =  -0.86      101  |   -0.62 2039 |   -0.24 1771 |  -15.75 2388 |  Presbyterian
2012  Katelyn Field             =  -0.87       76  |   -0.36 1780 |   -0.50 2045 |   -1.11 1484 |  Oregon St.
2013  Jessica Wangolo           =  -0.87      103  |   -0.34 1761 |   -0.52 2072 |  -15.94 2406 |  Le Moyne
2014  Marckalia Celestine       =  -0.87       85  |   -0.74 2161 |   -0.12 1652 |   -9.57 2080 |  North Ala.
2015  Kylie Morris              =  -0.87      135  |   -0.66 2081 |   -0.21 1735 |  -11.33 2174 |  LIU
2016  Kailee Beaudion-Foliaki   =  -0.87      160  |   -0.10 1568 |   -0.77 2273 |   -1.23 1493 |  Northeastern
2017  Tabi Clark                =  -0.87       88  |   -1.49 2688 |   +0.62  886 |   -9.60 2082 |  Utah Valley
2018  Comari Mitchell           =  -0.88       86  |   -1.37 2616 |   +0.50 1012 |   -6.25 1868 |  Hofstra
2019  Alexa Washington          =  -0.88      152  |   -0.25 1686 |   -0.63 2142 |   -4.17 1722 |  North Florida
2020  Sarah Baker               =  -0.88      120  |   -0.47 1886 |   -0.41 1963 |   -2.73 1611 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Abigail Holtman           =  -0.88      211  |   -0.80 2203 |   -0.09 1605 |   -2.33 1586 |  Mercer
2022  Leah Middleton            =  -0.89      243  |   +0.38 1126 |   -1.27 2619 |   -5.01 1782 |  NIU
2023  Kelsey Langston           =  -0.89      180  |   -1.03 2387 |   +0.15 1355 |  -11.77 2196 |  Cornell
2024  Jade Clack                =  -0.89      171  |   -0.61 2032 |   -0.27 1809 |   +8.84  789 |  Tulsa
2025  Jessica Borders           =  -0.89       86  |   -0.33 1754 |   -0.56 2095 |  -17.70 2498 |  UTRGV
2026  Ruth Banjoko              =  -0.89      159  |   +0.14 1350 |   -1.04 2485 |  -19.03 2557 |  Ark.-Pine Bluff
2027  Ciniya Moore              =  -0.89      127  |   -0.16 1609 |   -0.73 2245 |   -0.94 1472 |  Yale
2028  Hailey Smith              =  -0.89       86  |   -0.68 2099 |   -0.22 1751 |  -11.51 2184 |  IU Indy
2029  Carly Sweazie             =  -0.89       92  |   -0.77 2181 |   -0.12 1650 |   -5.08 1788 |  NJIT
2030  Madison Bob               =  -0.90      181  |   -0.03 1503 |   -0.87 2350 |   -2.35 1588 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Nora Ezike                =  -0.90      278  |   +0.09 1403 |   -0.99 2451 |   -6.66 1889 |  Stanford
2032  Sara Barhoum              =  -0.90      149  |   -0.08 1554 |   -0.82 2314 |  -11.55 2186 |  Portland St.
2033  Belle Bramer              =  -0.90       79  |   -0.40 1816 |   -0.51 2055 |  -10.68 2127 |  Lehigh
2034  MORGAN.COCHRAN            =  -0.91       98  |   -1.88 2823 |   +0.97  607 |   -9.43 2065 |  South Carolina St.
2035  Lucia Navarro             =  -0.91      111  |   -0.89 2274 |   -0.02 1530 |  -15.70 2384 |  Tarleton St.
2036  Ella Corry                =  -0.91      272  |   +0.45 1069 |   -1.36 2665 |   -5.62 1826 |  Buffalo
2037  Jada Kennedy              =  -0.91       99  |   +0.26 1224 |   -1.17 2568 |   +4.44 1059 |  Portland
2038  Claire Gregwer            =  -0.92      247  |   -0.50 1926 |   -0.41 1961 |   -4.50 1746 |  Purdue Fort Wayne
2039  Malvina Haziri            =  -0.92      100  |   -0.59 2007 |   -0.33 1878 |  -12.60 2232 |  Washington St.
2040  Mahaila Harrison          =  -0.92      214  |   +0.42 1091 |   -1.34 2651 |  -10.93 2154 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Anna McCarn               =  -0.92      122  |   -1.28 2548 |   +0.36 1137 |  -15.55 2374 |  Lindenwood
2042  Riley Stack               =  -0.92      227  |   +1.55  410 |   -2.48 2936 |   -5.61 1823 |  Old Dominion
2043  Jadyn Fife                =  -0.92      143  |   -0.42 1838 |   -0.50 2050 |   -7.39 1936 |  East Texas A&M
2044  Emma Zuccon               =  -0.93      111  |   -0.12 1578 |   -0.81 2301 |   -7.56 1947 |  UAlbany
2045  Sophia Loden              =  -0.93      166  |   -0.42 1843 |   -0.50 2046 |  -16.81 2442 |  Southern Ind.
2046  Tuana Coskun              =  -0.93      223  |   -0.80 2209 |   -0.12 1656 |   -7.16 1920 |  East Carolina
2047  Jade Brown                =  -0.93      135  |   -1.38 2625 |   +0.45 1039 |  -10.62 2125 |  Omaha
2048  Myriam Traore             =  -0.93      226  |   -0.57 1979 |   -0.36 1908 |   -1.15 1488 |  Robert Morris
2049  Noelia Mourino            =  -0.94      108  |   -0.80 2208 |   -0.13 1669 |   +0.41 1357 |  San Francisco
2050  Caydence Hadley           =  -0.94      273  |   +0.27 1216 |   -1.21 2586 |   -1.19 1491 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Zyriah Price              =  -0.95      137  |   -0.40 1818 |   -0.55 2087 |   -8.84 2027 |  Hawaii
2052  Isa Grant                 =  -0.95      100  |   +0.80  809 |   -1.75 2803 |  -10.86 2144 |  Navy
2053  Lena Walz                 =  -0.95      214  |   -0.80 2201 |   -0.15 1683 |   -9.79 2094 |  Mercyhurst
2054  Stephany Goncalves        =  -0.95      161  |   -0.88 2268 |   -0.07 1593 |  -12.91 2245 |  Tarleton St.
2055  Viktoria Ranisavljevic    =  -0.95      155  |   -0.79 2197 |   -0.16 1687 |   -3.92 1703 |  UAB
2056  Teyahna Bond              =  -0.95      154  |   +0.03 1454 |   -0.98 2436 |  -12.46 2225 |  Hawaii
2057  Bailey Hape               =  -0.95      100  |   -0.70 2124 |   -0.25 1778 |  -17.54 2486 |  Samford
2058  Savannah McGowan          =  -0.95       93  |   -0.61 2028 |   -0.34 1893 |   -7.02 1913 |  St. Thomas (MN)
2059  Shayla Cordis             =  -0.95       87  |   -0.28 1721 |   -0.67 2183 |  -17.60 2490 |  Northern Ariz.
2060  Sa'lah Hemingway          =  -0.96      138  |   +0.18 1312 |   -1.13 2545 |   -6.68 1893 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Anyra Wilson              =  -0.96      226  |   -1.00 2364 |   +0.04 1463 |   -7.70 1954 |  Nicholls
2062  Tylissa Henderson         =  -0.96      164  |   +0.09 1400 |   -1.06 2495 |  -11.46 2180 |  Grambling
2063  Drew Alexander            =  -0.96       78  |   -0.57 1982 |   -0.39 1950 |  -22.13 2656 |  N.C. A&T
2064  Taler Thornton            =  -0.96      173  |   -0.24 1681 |   -0.72 2227 |  -12.79 2240 |  Jackson St.
2065  Oralye Kiefer             =  -0.96      159  |   -0.71 2134 |   -0.25 1777 |  -11.60 2187 |  Sacred Heart
2066  Va'Nyah Otey              =  -0.96      155  |   -0.57 1988 |   -0.39 1951 |  -10.87 2145 |  Central Conn. St.
2067  Jasmine Fearne            =  -0.97      103  |   +0.35 1149 |   -1.32 2640 |  -15.99 2411 |  Wright St.
2068  Jada Leonard              =  -0.97       94  |   -1.06 2405 |   +0.09 1413 |   -6.02 1852 |  Youngstown St.
2069  Akilah Shelton            =  -0.97      182  |   -1.41 2642 |   +0.45 1050 |   -5.06 1786 |  Bethune-Cookman
2070  Amijah Price              =  -0.97      188  |   -0.23 1665 |   -0.74 2251 |   -3.50 1665 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Damara Allen              =  -0.97      159  |   -0.83 2235 |   -0.14 1673 |   -3.33 1650 |  UTSA
2072  Laura Molnárová           =  -0.97      111  |   +0.31 1178 |   -1.28 2631 |  -19.78 2589 |  LIU
2073  Aminata Sowe              =  -0.97      250  |   -0.68 2098 |   -0.29 1833 |   -3.30 1647 |  Louisiana
2074  Ava Locklear              =  -0.97      236  |   -1.29 2557 |   +0.32 1176 |   +0.15 1379 |  NJIT
2075  Kaylen Reed               =  -0.97      224  |   -0.24 1678 |   -0.73 2247 |   -3.44 1660 |  Western Ill.
2076  Olivia Austin             =  -0.97      149  |   -1.99 2840 |   +1.01  578 |   -1.55 1519 |  Dartmouth
2077  Amina Traore              =  -0.98      187  |   -0.07 1544 |   -0.90 2377 |   -1.91 1546 |  Marquette
2078  Sanyiah Littlejohn        =  -0.98      123  |   +0.40 1111 |   -1.38 2673 |  -10.11 2106 |  Delaware
2079  Maja Rohkohl              =  -0.98       82  |   -0.51 1932 |   -0.46 2001 |   -3.43 1656 |  Duquesne
2080  Gianna Angiolet           =  -0.98      120  |   -1.09 2432 |   +0.11 1391 |  -18.27 2520 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  My'Asia Young             =  -0.98      145  |   -0.62 2038 |   -0.36 1910 |   +2.00 1234 |  Western Caro.
2082  Layla Gold                =  -0.98      139  |   -0.70 2122 |   -0.28 1820 |  -16.77 2438 |  Oakland
2083  Katie Fox                 =  -0.98       79  |   -0.62 2037 |   -0.37 1918 |  -10.82 2140 |  SFA
2084  Danijela Kujovic          =  -0.99      100  |   -0.05 1520 |   -0.94 2400 |  -20.89 2623 |  Long Beach St.
2085  Hannah Griffin            =  -0.99      249  |   +0.47 1050 |   -1.46 2701 |   -6.42 1874 |  Holy Cross
2086  Kendall Eddy              =  -0.99      245  |   -0.46 1874 |   -0.54 2081 |   -6.14 1863 |  Holy Cross
2087  Jacei Denley              =  -0.99      171  |   -0.68 2095 |   -0.32 1866 |  -17.18 2456 |  Lamar University
2088  Otaifo Esenabhalu         =  -0.99      144  |   -0.69 2114 |   -0.30 1843 |   +0.33 1366 |  North Texas
2089  Yves Cox                  =  -1.00      123  |   -0.50 1918 |   -0.50 2044 |  -15.96 2407 |  N.C. A&T
2090  Lea Bartelme              =  -1.00      130  |   -0.54 1963 |   -0.46 1996 |   +7.08  900 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Camille Wiley             =  -1.00      117  |   -1.22 2512 |   +0.22 1275 |  -24.25 2730 |  LIU
2092  Jizelle James             =  -1.01      122  |   -1.68 2776 |   +0.67  850 |  -11.48 2181 |  Norfolk St.
2093  Fernanda Ovalle           =  -1.01      210  |   -0.73 2149 |   -0.28 1818 |  -18.99 2555 |  Eastern Mich.
2094  Tyja Beans                =  -1.02      115  |   -0.17 1612 |   -0.85 2334 |  -10.57 2121 |  Col. of Charleston
2095  Dylan Philip              =  -1.02       81  |   -1.21 2507 |   +0.20 1303 |  -18.48 2531 |  Montana St.
2096  Autumn Simon              =  -1.02      115  |   -1.19 2493 |   +0.17 1338 |  -22.71 2678 |  Delaware St.
2097  Laura Frances Willis      =  -1.02      113  |   -0.32 1748 |   -0.70 2207 |  -20.31 2608 |  A&M-Corpus Christi
2098  Anaya Harris              =  -1.02      112  |   -0.17 1614 |   -0.86 2341 |   -9.10 2044 |  Marshall
2099  Maddie Moody              =  -1.02      135  |   +0.15 1349 |   -1.17 2562 |   -7.92 1970 |  Marshall
2100  Bailey Tabeling           =  -1.02      155  |   -0.08 1555 |   -0.94 2405 |   -6.99 1910 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Madison Hall              =  -1.03       90  |   +0.07 1426 |   -1.10 2523 |   -9.32 2057 |  Vermont
2102  Genesis Harris            =  -1.03      142  |   -1.50 2695 |   +0.47 1031 |  -13.40 2275 |  Tennessee St.
2103  Kylee Hunt                =  -1.03      212  |   -1.78 2801 |   +0.75  780 |   -9.51 2073 |  ULM
2104  Maraja Pass               =  -1.03      150  |   -0.58 2002 |   -0.45 1987 |  -15.82 2395 |  N.C. A&T
2105  Jada Graves               =  -1.03      117  |   -1.64 2758 |   +0.61  896 |  -18.54 2536 |  Lamar University
2106  Trinity Massenberg        =  -1.03      129  |   -0.40 1820 |   -0.63 2146 |   -4.55 1751 |  George Mason
2107  Juju Leroux               =  -1.03      190  |   -1.58 2730 |   +0.54  965 |   -8.83 2025 |  Fla. Atlantic
2108  Janyah Bohanon            =  -1.03      231  |   +0.04 1442 |   -1.07 2515 |  -15.80 2390 |  Eastern Ill.
2109  Dylande Innocent          =  -1.03       96  |   +0.22 1271 |   -1.25 2610 |  -18.42 2529 |  Presbyterian
2110  Savanna Jones             =  -1.03       88  |   -0.70 2126 |   -0.33 1880 |   -1.06 1479 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Sravya Janapati           =  -1.04      146  |   -0.69 2110 |   -0.35 1894 |   -8.04 1980 |  Brown
2112  Preslee Hartsock          =  -1.04      180  |   -0.06 1536 |   -0.98 2432 |  -17.53 2485 |  Oral Roberts
2113  Kamryn Corporan           =  -1.04      204  |   -0.27 1702 |   -0.77 2280 |   -9.22 2050 |  Jacksonville St.
2114  Aliya McIver              =  -1.04      215  |   -1.25 2527 |   +0.21 1289 |   -6.79 1903 |  Rider
2115  Aina Grane Torres         =  -1.05      144  |   -1.43 2658 |   +0.39 1112 |   -7.75 1960 |  Boston U.
2116  Maleyni Tolliver          =  -1.05      139  |   -0.15 1596 |   -0.90 2370 |  -16.80 2440 |  San Jose St.
2117  Bojana Radnjic            =  -1.05      156  |   -1.50 2698 |   +0.45 1043 |   -3.80 1692 |  Idaho St.
2118  Mikaylah Manley           =  -1.05       99  |   -0.74 2155 |   -0.31 1852 |   -8.21 1993 |  Louisiana
2119  Madison Ayers             =  -1.05      215  |   +0.08 1412 |   -1.13 2547 |  -16.80 2439 |  Southeast Mo. St.
2120  Jayda Queeley             =  -1.05       82  |   -0.39 1803 |   -0.67 2180 |   -2.13 1569 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Tiana Thompson            =  -1.05      190  |   -0.28 1715 |   -0.78 2283 |   -8.66 2015 |  La Salle
2122  Malohni Warren            =  -1.06       76  |   -0.80 2204 |   -0.26 1786 |  -19.37 2571 |  CSU Bakersfield
2123  Jaeda Wilson              =  -1.06      156  |   -0.41 1833 |   -0.64 2160 |   -5.52 1817 |  George Washington
2124  Jade Crook                =  -1.06      129  |   -0.52 1946 |   -0.53 2079 |   +4.70 1044 |  Colorado
2125  Sierra Carson             =  -1.06      139  |   -1.47 2674 |   +0.41 1083 |   -2.53 1598 |  Dartmouth
2126  Violet McNece             =  -1.06      226  |   -1.60 2739 |   +0.54  966 |  -12.16 2213 |  Lindenwood
2127  Alena Cofield             =  -1.06      115  |   -0.70 2125 |   -0.36 1903 |   -9.37 2060 |  Rider
2128  Britiya Curtis            =  -1.06      232  |   -0.99 2359 |   -0.07 1580 |   -8.02 1978 |  Nicholls
2129  Ada Anamekwe              =  -1.06      195  |   -1.10 2436 |   +0.04 1468 |   -3.62 1676 |  Mercer
2130  Laryn Scott               =  -1.07      176  |   -0.55 1968 |   -0.52 2060 |   -6.91 1907 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Kearra Jones              =  -1.07      136  |   -1.08 2420 |   +0.01 1492 |   -7.70 1955 |  Howard
2132  Chloe Chard Peloquin      =  -1.08      142  |   -0.70 2117 |   -0.38 1937 |  -19.91 2594 |  UT Martin
2133  Megan Campbell            =  -1.08       87  |   +0.29 1191 |   -1.37 2670 |  -15.18 2355 |  Wright St.
2134  Maddie Fitzpatrick        =  -1.08      274  |   -0.60 2023 |   -0.48 2026 |   -5.76 1835 |  Maine
2135  Arynn Finley              =  -1.09      156  |   -1.70 2784 |   +0.61  891 |   -7.74 1958 |  Arizona
2136  Zhen Verburgt             =  -1.10      176  |   -1.21 2509 |   +0.11 1385 |  -14.21 2308 |  Ball St.
2137  Mia Galbraith             =  -1.11       93  |   -0.95 2328 |   -0.15 1684 |  -12.47 2226 |  Northern Colo.
2138  Elizabeth Archer          =  -1.11       86  |   +0.17 1324 |   -1.28 2622 |  -15.37 2364 |  American
2139  Emma Bryant               =  -1.11      102  |   -2.13 2862 |   +1.02  568 |   -7.98 1975 |  Idaho St.
2140  Milly Sharp               =  -1.11      100  |   +0.07 1428 |   -1.18 2571 |   -0.81 1461 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Tasha Chudy               =  -1.12      151  |   +0.12 1377 |   -1.23 2599 |  -11.26 2167 |  Lafayette
2142  Lucy Hood                 =  -1.12      123  |   -0.18 1622 |   -0.94 2402 |   -4.93 1776 |  ETSU
2143  Precious Omoshola         =  -1.12      111  |   -0.64 2053 |   -0.48 2029 |   -9.36 2058 |  Fordham
2144  Tyra Robinson             =  -1.12      117  |   -0.94 2314 |   -0.18 1707 |   -6.51 1878 |  SIUE
2145  Zoe Richardson            =  -1.12       79  |   -1.08 2424 |   -0.03 1543 |  -14.11 2301 |  USC Upstate
2146  Lucia Moreno              =  -1.12       80  |   -0.75 2165 |   -0.37 1925 |  -19.81 2590 |  UC Riverside
2147  N'na Konate               =  -1.12      106  |   -0.47 1889 |   -0.65 2164 |   -7.17 1921 |  George Washington
2148  Kitali Youmans            =  -1.12      111  |   -0.80 2211 |   -0.32 1860 |  -15.86 2398 |  Chicago St.
2149  Maddie Kiper              =  -1.13       78  |   -1.26 2528 |   +0.13 1366 |  -15.89 2401 |  Kent St.
2150  Savannah Robinson-Holmes  =  -1.13      162  |   -1.43 2657 |   +0.31 1183 |   -4.40 1736 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Rosa Smith                =  -1.13      105  |   -0.86 2259 |   -0.27 1803 |   -7.75 1962 |  UC San Diego
2152  Denver Anderson           =  -1.13      117  |   -1.63 2751 |   +0.50 1011 |   -7.21 1926 |  Southern Utah
2153  Amaya Williams            =  -1.13      113  |   -0.49 1905 |   -0.65 2163 |   -5.65 1827 |  UT Arlington
2154  Summer Faleafa            =  -1.13      163  |   -1.23 2520 |   +0.10 1404 |   -9.48 2069 |  ULM
2155  Mia Gestosani             =  -1.13      252  |   -1.74 2791 |   +0.61  904 |   +0.51 1348 |  NJIT
2156  Cassidy Gladney           =  -1.13      159  |   -0.38 1792 |   -0.76 2263 |  -14.35 2315 |  Jackson St.
2157  Amelia Hobson             =  -1.13      192  |   +0.55  977 |   -1.68 2781 |   -8.11 1985 |  FGCU
2158  Dariasia Pitts            =  -1.14      145  |   -1.75 2797 |   +0.61  897 |  -14.11 2303 |  UNC Asheville
2159  Lara Langermann           =  -1.14      250  |   -1.07 2419 |   -0.07 1586 |   -2.67 1607 |  UAlbany
2160  Nikola Zdenkova           =  -1.14       91  |   -0.49 1912 |   -0.65 2171 |  -19.82 2591 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Laynee Torres-Kahapea     =  -1.15      241  |   -0.05 1523 |   -1.10 2522 |  -12.08 2208 |  Portland St.
2162  Ema Karim                 =  -1.15      146  |   +0.12 1374 |   -1.27 2615 |   -6.69 1895 |  Hofstra
2163  Brooklyn Fely             =  -1.15      141  |   -0.47 1890 |   -0.68 2188 |   -5.21 1798 |  Southern Utah
2164  Nyaluak Dak               =  -1.15       97  |   -0.67 2083 |   -0.48 2030 |  -14.76 2338 |  Omaha
2165  Carlota Rey Martinez      =  -1.15       80  |   -1.20 2501 |   +0.05 1457 |  -10.33 2113 |  Bradley
2166  Eva DeChent               =  -1.16      233  |   -1.03 2384 |   -0.13 1668 |   -1.49 1513 |  San Diego St.
2167  Diana Szakolczi           =  -1.16      165  |   -0.93 2302 |   -0.24 1770 |  -27.35 2797 |  Southeastern La.
2168  Stephanie Utomi           =  -1.16      188  |   -1.18 2486 |   +0.01 1488 |   -9.46 2067 |  Detroit Mercy
2169  Clarke Jackson            =  -1.17      191  |   -1.14 2465 |   -0.02 1528 |  -10.82 2139 |  Cornell
2170  Taylor Johnson            =  -1.17      101  |   -0.82 2228 |   -0.34 1890 |  -26.57 2781 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  April Edwards             =  -1.17      173  |   -0.45 1873 |   -0.71 2221 |   -7.72 1957 |  Howard
2172  Millie Perry              =  -1.17      102  |   -0.36 1777 |   -0.81 2303 |  -10.71 2129 |  Rider
2173  Madison Williams          =  -1.17      105  |   -0.23 1667 |   -0.94 2401 |  -17.37 2471 |  UIW
2174  Dekyra Mitchell           =  -1.17       98  |   -0.31 1737 |   -0.86 2348 |  -24.93 2745 |  Alcorn
2175  Kennedy Younkin           =  -1.17      125  |   -1.04 2392 |   -0.13 1670 |  -24.26 2731 |  Northern Ky.
2176  Hailey Jackson            =  -1.18      188  |   -0.47 1894 |   -0.70 2214 |   -2.08 1561 |  UAB
2177  Rubi Gray                 =  -1.18      149  |   -0.86 2253 |   -0.32 1872 |   -0.44 1425 |  Fresno St.
2178  Khloe Miller              =  -1.18      110  |   -0.93 2305 |   -0.25 1783 |   -4.52 1748 |  Temple
2179  Amiyah Ferguson           =  -1.18      137  |   -1.30 2562 |   +0.11 1389 |   -3.46 1662 |  Bethune-Cookman
2180  Anna Campanelli           =  -1.18      127  |   -1.30 2564 |   +0.12 1383 |  -12.10 2209 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Meioshe Mason             =  -1.18      123  |   -0.41 1830 |   -0.77 2279 |  -16.82 2443 |  Eastern Ill.
2182  Mya Jones                 =  -1.18      150  |   +0.20 1284 |   -1.39 2675 |   -3.76 1688 |  West Ga.
2183  Zia-Daye Anderson         =  -1.19      186  |   +0.25 1236 |   -1.43 2693 |   +0.24 1371 |  Boise St.
2184  Naomi Wilson              =  -1.19       95  |   -2.00 2844 |   +0.81  720 |  -25.93 2773 |  Merrimack
2185  Chloe Donnell             =  -1.19      147  |   -0.50 1927 |   -0.69 2196 |  -23.35 2701 |  Northwestern St.
2186  Carla Ramirez             =  -1.19      240  |   -0.90 2283 |   -0.29 1830 |  -11.49 2183 |  New Haven
2187  Carley Voce               =  -1.19       86  |   -1.23 2515 |   +0.03 1471 |  -15.55 2375 |  Lafayette
2188  Laila Tull                =  -1.20      151  |   -0.84 2240 |   -0.37 1919 |  -14.52 2325 |  Gardner-Webb
2189  Meegan Fahy               =  -1.20      160  |   -0.91 2289 |   -0.30 1839 |   -6.52 1880 |  Purdue Fort Wayne
2190  Alex Brown                =  -1.21      100  |   -1.08 2421 |   -0.13 1662 |   -1.76 1533 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Teresa Kiewiet            =  -1.22      142  |   -1.17 2480 |   -0.05 1562 |  -11.18 2161 |  Lafayette
2192  Samari Bankhead           =  -1.22      157  |   +0.29 1194 |   -1.50 2720 |   -7.20 1924 |  Seton Hall
2193  Mya Hamilton              =  -1.22      112  |   -0.57 1986 |   -0.65 2166 |  -11.94 2205 |  Winthrop
2194  Asianae Nicholson         =  -1.22      159  |   -0.58 2001 |   -0.64 2156 |  -22.96 2688 |  Alabama A&M
2195  Maddie Rice               =  -1.22      160  |   -0.02 1486 |   -1.21 2585 |   -1.97 1551 |  UMass Lowell
2196  Kailani Lindsey           =  -1.23      154  |   -0.83 2230 |   -0.40 1955 |   +0.72 1333 |  Eastern Ky.
2197  Arionna Patterson         =  -1.23      119  |   -0.71 2136 |   -0.51 2057 |   -7.95 1973 |  Louisiana
2198  Erika Mace                =  -1.23      233  |   -0.40 1814 |   -0.83 2322 |  -13.10 2254 |  San Jose St.
2199  Corniya Clay              =  -1.23      160  |   -0.73 2141 |   -0.50 2052 |   -7.60 1949 |  Canisius
2200  Trinity Vance             =  -1.23      254  |   +0.13 1366 |   -1.36 2661 |   -5.48 1813 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Leyla Minor               =  -1.24      194  |   -1.20 2500 |   -0.03 1539 |   -4.15 1720 |  UNC Greensboro
2202  Pearson McVay             =  -1.24       91  |   -1.32 2574 |   +0.08 1430 |  -19.27 2565 |  Little Rock
2203  Destiny Robinson          =  -1.24      140  |   -0.36 1773 |   -0.88 2363 |   -6.28 1869 |  Toledo
2204  Atreonia Garner           =  -1.24       81  |   -1.05 2396 |   -0.20 1727 |  -19.31 2567 |  Little Rock
2205  Madisyn Moore-Nicholson   =  -1.24      126  |   -0.59 2012 |   -0.65 2169 |  -11.72 2193 |  American
2206  Molly Mescall             =  -1.24      117  |   -1.83 2810 |   +0.59  921 |   -9.40 2063 |  Canisius
2207  Rania Curry               =  -1.25      123  |   -0.25 1688 |   -0.99 2450 |  -18.48 2532 |  N.C. A&T
2208  Adriana Blazquez          =  -1.25      198  |   -1.02 2376 |   -0.23 1757 |   -6.11 1859 |  SIUE
2209  Makayla Jackson           =  -1.25      251  |   -1.03 2382 |   -0.22 1755 |   -9.00 2040 |  Detroit Mercy
2210  Riley Milausnic           =  -1.25       80  |   -1.29 2560 |   +0.04 1466 |  -19.35 2569 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Saniah Tyler              =  -1.25      197  |   -1.13 2451 |   -0.13 1657 |  -13.74 2289 |  Lindenwood
2212  Carys Roy                 =  -1.26      178  |   -0.28 1724 |   -0.97 2427 |  -17.19 2458 |  Saint Peter's
2213  Kiera Neal                =  -1.26      103  |   -1.51 2699 |   +0.25 1250 |   -7.82 1964 |  Bethune-Cookman
2214  Nalyce Dudley             =  -1.26      210  |   -1.74 2794 |   +0.49 1017 |  -13.24 2263 |  Sacred Heart
2215  Terren Coffil             =  -1.26      229  |   +0.37 1134 |   -1.63 2763 |   -9.54 2078 |  South Alabama
2216  Cire Worley               =  -1.26      210  |   -1.28 2546 |   +0.02 1484 |  -14.36 2316 |  Norfolk St.
2217  Kaila Francis             =  -1.26      124  |   -1.38 2621 |   +0.12 1381 |  -11.34 2175 |  Colgate
2218  Zoe Guice                 =  -1.26      239  |   -0.27 1710 |   -0.99 2444 |  -18.49 2533 |  Eastern Mich.
2219  Emma Kirby                =  -1.26      175  |   -1.18 2485 |   -0.09 1604 |  -13.21 2260 |  Sacred Heart
2220  Isys Dunphy               =  -1.26       81  |   -0.77 2182 |   -0.49 2037 |  -16.69 2435 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ugne Sirtautaite          =  -1.27      176  |   -0.92 2295 |   -0.35 1897 |   -7.86 1967 |  Fordham
2222  Jasmine Matthews          =  -1.27      139  |   -0.59 2006 |   -0.68 2195 |  -10.82 2138 |  Nicholls
2223  Taryn Bond                =  -1.27      148  |   -1.24 2521 |   -0.03 1546 |  -12.41 2222 |  Hawaii
2224  Helen Holley              =  -1.27      133  |   -0.47 1882 |   -0.81 2300 |  -17.31 2467 |  Ball St.
2225  Justine Henry             =  -1.27      251  |   +0.39 1118 |   -1.66 2776 |   -8.87 2030 |  Marist
2226  Kyla Hayes                =  -1.27      136  |   +0.26 1226 |   -1.53 2732 |   -4.11 1717 |  St. Bonaventure
2227  Selenay Tanik             =  -1.28      232  |   -0.16 1608 |   -1.12 2540 |  -14.91 2344 |  Charleston So.
2228  NyAsia McKelvey           =  -1.28      158  |   -1.71 2788 |   +0.43 1058 |  -10.49 2117 |  Central Conn. St.
2229  Kristina Rakotobe         =  -1.28      180  |   -1.10 2437 |   -0.18 1712 |   -4.66 1759 |  UNC Greensboro
2230  Ava Lamonica              =  -1.28      311  |   -0.82 2222 |   -0.47 2010 |   -6.67 1890 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Ella Averill              =  -1.29      118  |   -0.98 2343 |   -0.31 1851 |   -9.98 2100 |  Fordham
2232  Addison Klosterbuer       =  -1.29      141  |   -0.60 2019 |   -0.69 2198 |  -11.84 2199 |  North Dakota
2233  Rachel Griffin            =  -1.29       99  |   -1.38 2623 |   +0.09 1409 |  -22.17 2659 |  Alabama St.
2234  Elana Weisman             =  -1.29      243  |   -0.24 1672 |   -1.05 2493 |   -3.30 1648 |  Bucknell
2235  Dionne Madjo              =  -1.29      141  |   -0.94 2310 |   -0.35 1899 |   -1.38 1505 |  San Diego St.
2236  Olivia Tredrea            =  -1.29       86  |   -0.44 1864 |   -0.85 2330 |  -15.27 2359 |  North Ala.
2237  Tiarna Chambers-Desmond   =  -1.29      130  |   -0.85 2250 |   -0.44 1982 |   -6.85 1905 |  UNC Greensboro
2238  Riley Smith               =  -1.29       95  |   -1.66 2764 |   +0.37 1125 |  -27.27 2795 |  Central Mich.
2239  Laura Di Stefano          =  -1.29      114  |   -1.62 2745 |   +0.32 1170 |   +4.94 1030 |  Tulsa
2240  Kristian Hieskill         =  -1.29      116  |   -0.20 1641 |   -1.09 2520 |  -17.82 2504 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Ne'vaeh Buntley           =  -1.29      169  |   +0.09 1399 |   -1.39 2676 |  -14.06 2297 |  Jackson St.
2242  Ysabella Von Seipler      =  -1.29       93  |   -0.42 1837 |   -0.88 2356 |  -29.87 2839 |  Cal Poly
2243  Esther Kursite            =  -1.29      125  |   -0.52 1943 |   -0.77 2278 |   -8.83 2023 |  South Alabama
2244  Chania Price              =  -1.30      179  |   -0.27 1703 |   -1.03 2479 |   -0.69 1446 |  North Texas
2245  Ashantay Noble            =  -1.30      147  |   -1.49 2690 |   +0.20 1304 |  -15.26 2358 |  Queens (NC)
2246  Giselle Eke               =  -1.30      102  |   +0.40 1110 |   -1.70 2786 |  -18.84 2550 |  West Florida
2247  Ryan Oldaker              =  -1.30      175  |   -0.78 2187 |   -0.52 2069 |   -9.64 2085 |  Marist
2248  Katie Duncan              =  -1.30      164  |   -0.49 1911 |   -0.81 2308 |   -9.74 2090 |  New Mexico
2249  Ana Zesati                =  -1.30      155  |   -0.57 1984 |   -0.73 2246 |   -9.15 2047 |  Manhattan
2250  Kam'Ren Rhodes            =  -1.30       83  |   +0.23 1260 |   -1.53 2728 |  -23.63 2709 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Liana Salamone            =  -1.30      235  |   -0.91 2292 |   -0.39 1944 |   -8.87 2031 |  Central Conn. St.
2252  Sophia Georgiades         =  -1.31      186  |   -0.78 2191 |   -0.52 2070 |   -6.52 1881 |  Boston U.
2253  Maddison Krug             =  -1.31      111  |   -1.33 2582 |   +0.02 1486 |  -10.46 2115 |  Lafayette
2254  Devyn Quigley             =  -1.31      265  |   +0.50 1027 |   -1.81 2819 |  -15.38 2366 |  Penn St.
2255  Haley Poser               =  -1.32      229  |   -0.90 2282 |   -0.42 1965 |   -8.37 2001 |  Lafayette
2256  KP Parr                   =  -1.32       99  |   -0.59 2008 |   -0.73 2243 |  -31.43 2869 |  Northwestern St.
2257  Naomi Benson              =  -1.32       81  |   -1.11 2439 |   -0.21 1746 |   -4.27 1730 |  Cincinnati
2258  Katarina Knezevic         =  -1.32       93  |   -0.74 2158 |   -0.58 2107 |   +0.57 1341 |  VCU
2259  Lisa Thompson             =  -1.32      173  |   -0.59 2013 |   -0.73 2241 |  -20.95 2628 |  Utah St.
2260  Allyson Ferguson          =  -1.32      115  |   -1.86 2820 |   +0.54  974 |   -8.25 1994 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Grace O'Gara              =  -1.32      273  |   +0.14 1353 |   -1.47 2708 |   -1.51 1514 |  West Ga.
2262  Mya Cotto                 =  -1.32      219  |   -1.18 2487 |   -0.14 1678 |  -13.30 2270 |  Little Rock
2263  Rosalie Mercille          =  -1.32      254  |   +0.12 1372 |   -1.44 2699 |   -8.78 2022 |  Loyola Chicago
2264  Denika Lightbourne        =  -1.33      202  |   -0.57 1983 |   -0.76 2261 |   -9.53 2077 |  FGCU
2265  Leah Crosby               =  -1.33      268  |   -0.62 2035 |   -0.71 2220 |  -16.75 2437 |  FDU
2266  Alyssa Bartlett           =  -1.33      138  |   -1.39 2629 |   +0.06 1447 |   -5.95 1848 |  South Dakota
2267  Danielle Bennett          =  -1.33      105  |   -0.71 2131 |   -0.61 2130 |  -10.80 2137 |  Nicholls
2268  Lilly Thomas              =  -1.33      199  |   +0.45 1064 |   -1.78 2813 |  -10.96 2155 |  Quinnipiac
2269  Maya Anderson             =  -1.34      174  |   -1.01 2365 |   -0.33 1884 |  -11.91 2203 |  Detroit Mercy
2270  Shaila Forman             =  -1.34      196  |   -0.62 2043 |   -0.72 2236 |  -17.93 2507 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Zaviyana Madison          =  -1.35      140  |   -0.46 1880 |   -0.88 2361 |  -15.61 2378 |  UIW
2272  Rita Nazario              =  -1.35      145  |   -0.40 1813 |   -0.95 2414 |  -16.19 2417 |  CSUN
2273  Yolanda Floyd             =  -1.35      174  |   -0.70 2123 |   -0.65 2172 |  -16.68 2434 |  Presbyterian
2274  Lina Fimbo                =  -1.35      153  |   -0.63 2052 |   -0.72 2232 |  -19.83 2592 |  UTRGV
2275  Finley Kennedy            =  -1.36      242  |   -0.38 1791 |   -0.98 2440 |  -14.41 2320 |  West Florida
2276  Gloria Tony               =  -1.36      196  |   -1.28 2545 |   -0.08 1602 |   -5.37 1804 |  UNC Greensboro
2277  Ava Smith                 =  -1.36      152  |   -0.27 1711 |   -1.09 2518 |  -14.66 2331 |  Utah Tech
2278  Keshia Vitalicio          =  -1.36      113  |   -0.69 2115 |   -0.67 2182 |   -7.23 1928 |  Lehigh
2279  Enjulina Gonzalez         =  -1.37      238  |   +0.70  873 |   -2.06 2866 |  -15.47 2371 |  Penn St.
2280  Ava Miller                =  -1.37       87  |   -2.05 2853 |   +0.68  832 |   -8.13 1987 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Shanaii Gamble            =  -1.37      166  |   -1.27 2538 |   -0.10 1621 |  -23.12 2694 |  Coppin St.
2282  Janae Tyler               =  -1.37       79  |   -1.17 2479 |   -0.20 1734 |  -15.82 2394 |  Kent St.
2283  Reagan Jackson            =  -1.37      127  |   -1.18 2490 |   -0.19 1723 |   -4.78 1765 |  Cincinnati
2284  Carley Hamilton           =  -1.38      128  |   -0.08 1556 |   -1.29 2635 |  -21.01 2630 |  McNeese
2285  Ni'Rah Clark              =  -1.38       85  |   -0.59 2011 |   -0.79 2292 |  -24.26 2733 |  Eastern Mich.
2286  Alahnna Simpson           =  -1.39      120  |   +0.07 1424 |   -1.46 2702 |  -20.66 2618 |  Eastern Ill.
2287  Venla Ulander             =  -1.39      152  |   -1.50 2697 |   +0.11 1388 |  -14.77 2339 |  North Ala.
2288  Olivia Grgicevich Lassey  =  -1.39      221  |   -0.99 2358 |   -0.39 1947 |   -8.15 1988 |  Manhattan
2289  Zoie Lofton               =  -1.39       78  |   -1.35 2600 |   -0.03 1544 |  -27.67 2802 |  Stetson
2290  Olivia Young              =  -1.39      281  |   -1.19 2494 |   -0.20 1725 |   -6.41 1873 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Ava Thomas                =  -1.39      174  |   +0.02 1456 |   -1.41 2687 |  -10.82 2141 |  Quinnipiac
2292  Voldie Basana             =  -1.39      101  |   -1.51 2700 |   +0.12 1380 |   -8.93 2035 |  Providence
2293  Zanai Barnett-Gay         =  -1.39      294  |   -0.39 1806 |   -1.00 2460 |   -7.31 1934 |  Navy
2294  Graecyn Parahi            =  -1.39      136  |   -0.75 2170 |   -0.64 2153 |  -17.58 2488 |  UC Riverside
2295  Reese Downey              =  -1.39      300  |   -1.52 2703 |   +0.13 1372 |  -15.81 2391 |  FDU
2296  Maya Layton               =  -1.39      162  |   -1.39 2628 |   -0.01 1507 |  -24.80 2741 |  Northern Ky.
2297  Savannah Stoker           =  -1.40      150  |   +0.33 1158 |   -1.73 2797 |  -14.67 2332 |  Utah Tech
2298  London Harris             =  -1.40      130  |   -0.73 2150 |   -0.66 2177 |  -12.38 2221 |  North Dakota
2299  Anica Skrivan             =  -1.40       91  |   -0.68 2101 |   -0.72 2229 |  -29.19 2826 |  Charleston So.
2300  Anna Lassan               =  -1.40      100  |   -0.71 2130 |   -0.69 2201 |  -15.47 2370 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Braelynn Barnett          =  -1.41       77  |   -0.93 2304 |   -0.48 2028 |   -9.22 2051 |  San Diego
2302  Emily Monson              =  -1.41      193  |   -0.58 1998 |   -0.83 2321 |  -10.58 2122 |  Jacksonville St.
2303  Arlisha Boston            =  -1.41       95  |   -1.04 2390 |   -0.38 1934 |  -15.63 2380 |  Hampton
2304  Maya Summerville          =  -1.41      102  |   -1.33 2585 |   -0.08 1599 |   -8.04 1979 |  Northeastern
2305  Karson Martin             =  -1.42      269  |   -0.05 1525 |   -1.36 2666 |   -8.98 2039 |  Tennessee Tech
2306  Ashley Chea               =  -1.42      265  |   -0.12 1584 |   -1.29 2636 |   -2.39 1591 |  Princeton
2307  Brenae Jones-Grant        =  -1.42      138  |   -1.59 2736 |   +0.17 1337 |  -13.92 2294 |  Queens (NC)
2308  N'Kiyah Burge             =  -1.42      101  |   -1.30 2563 |   -0.13 1660 |  -18.64 2538 |  UIW
2309  Unique Horton             =  -1.43      168  |   -0.86 2257 |   -0.57 2102 |   -8.86 2029 |  Ga. Southern
2310  Breayah Jefferson         =  -1.43      118  |   -0.37 1788 |   -1.06 2498 |  -24.07 2721 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Jameela James             =  -1.43      111  |   -0.78 2189 |   -0.65 2170 |   -8.00 1977 |  Saint Louis
2312  Alli Harness              =  -1.44      104  |   -1.16 2475 |   -0.28 1815 |  -11.19 2162 |  Western Mich.
2313  Ana Oliveira Dias         =  -1.44      119  |   +0.09 1401 |   -1.53 2731 |  -17.08 2452 |  Georgia St.
2314  Evelini Smith             =  -1.44      126  |   +0.54  995 |   -1.98 2851 |   -4.78 1766 |  Oregon St.
2315  Callie Levin              =  -1.44      210  |   +0.55  980 |   -1.99 2855 |  -14.08 2299 |  UNI
2316  Hillary Offing            =  -1.44      129  |   -0.45 1866 |   -1.00 2458 |  -13.22 2261 |  Valparaiso
2317  Kayla Lee                 =  -1.44       89  |   -1.07 2416 |   -0.37 1931 |  -13.38 2274 |  Bethune-Cookman
2318  Karsyn Norman             =  -1.45      262  |   -0.31 1740 |   -1.13 2544 |  -14.37 2318 |  Ball St.
2319  Mya Alston                =  -1.46       98  |   -0.40 1819 |   -1.06 2497 |  -13.85 2290 |  Quinnipiac
2320  Riley Stoker              =  -1.46       81  |   -0.06 1532 |   -1.40 2679 |   -7.88 1968 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Sydney Pettis             =  -1.46       91  |   -1.03 2381 |   -0.44 1980 |  -36.57 2916 |  Texas Southern
2322  Faith McCallop            =  -1.47      108  |   -0.85 2245 |   -0.62 2135 |  -14.06 2298 |  Central Ark.
2323  Kamrah Banks              =  -1.47      102  |   -1.81 2807 |   +0.34 1150 |  -20.70 2619 |  Penn St.
2324  Page Greenburg            =  -1.47      126  |   -0.62 2034 |   -0.85 2340 |   -5.26 1800 |  Robert Morris
2325  Diamond Hunter            =  -1.47      100  |   -1.28 2547 |   -0.19 1724 |  -36.47 2915 |  Southern U.
2326  Jolie Bonderer            =  -1.47      173  |   -2.26 2892 |   +0.78  749 |  -20.90 2625 |  Southeast Mo. St.
2327  Jordan Meulemans          =  -1.47      237  |   +0.46 1057 |   -1.93 2841 |   -3.72 1683 |  Marquette
2328  Paris Bass                =  -1.48       95  |   -1.35 2601 |   -0.13 1661 |  -20.97 2629 |  Chicago St.
2329  Kensley Feltner           =  -1.48      307  |   -0.14 1593 |   -1.34 2652 |  -14.25 2311 |  Morehead St.
2330  Brenna Rucker             =  -1.48      230  |   -1.30 2565 |   -0.18 1717 |  -14.17 2305 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Emma Dasovich             =  -1.49      126  |   -0.54 1956 |   -0.95 2409 |  -22.86 2682 |  Northern Ariz.
2332  Kateri Poole              =  -1.50      117  |   -1.28 2553 |   -0.21 1743 |   +5.51  991 |  Arkansas
2333  Matilde Motta             =  -1.50      147  |   -1.78 2800 |   +0.28 1221 |  -20.43 2613 |  McNeese
2334  Senoj Jones               =  -1.50      226  |   -1.49 2687 |   -0.01 1516 |  -13.05 2253 |  Little Rock
2335  Kendall Lacoste           =  -1.50      116  |   -0.95 2319 |   -0.56 2092 |  -17.92 2506 |  West Florida
2336  Rachael Chilicki          =  -1.51      108  |   -0.49 1910 |   -1.02 2470 |  -22.99 2689 |  Mount St. Mary's
2337  Evelyn Freeman            =  -1.51      175  |   -0.29 1727 |   -1.22 2593 |  -10.78 2133 |  Tennessee Tech
2338  Mylee Guinn               =  -1.51      129  |   -1.67 2774 |   +0.16 1345 |   +6.07  955 |  Rice
2339  Amaya Robinson            =  -1.51      110  |   +0.57  961 |   -2.09 2876 |   -7.97 1974 |  Duquesne
2340  Nykira Arrington          =  -1.51       88  |   -1.38 2626 |   -0.13 1665 |  -18.14 2513 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Kendall Sneed             =  -1.51      180  |   -0.82 2224 |   -0.69 2203 |  -11.82 2197 |  East Carolina
2342  Kaylyn Lelie              =  -1.51       78  |   -1.16 2476 |   -0.35 1898 |  -31.62 2873 |  Bellarmine
2343  Reneyia Pickering         =  -1.52      202  |   -0.08 1547 |   -1.44 2698 |   -8.83 2024 |  Lafayette
2344  Morane Dossou             =  -1.52      175  |   -0.19 1629 |   -1.33 2645 |   -6.61 1886 |  UT Arlington
2345  Mani Piljevic             =  -1.52      176  |   -1.46 2667 |   -0.07 1582 |  -10.09 2105 |  Fla. Atlantic
2346  Sophie Chard Peloquin     =  -1.53       81  |   +0.14 1352 |   -1.68 2780 |  -25.50 2757 |  UT Martin
2347  Nevaeh Wingate            =  -1.54      142  |   -2.15 2868 |   +0.62  889 |  -10.90 2149 |  NIU
2348  Nadia Bernard             =  -1.55      100  |   -0.59 2010 |   -0.96 2417 |  -19.99 2599 |  CSUN
2349  Meg Lucas                 =  -1.55      312  |   -0.55 1971 |   -1.00 2459 |   -6.91 1906 |  Buffalo
2350  Arissa Jenkins            =  -1.55       82  |   -0.49 1908 |   -1.07 2507 |  -18.52 2534 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Nseije Ortiz              =  -1.55      122  |   -0.83 2232 |   -0.73 2240 |  -18.75 2546 |  CSU Bakersfield
2352  Jesstynie Scott           =  -1.56      178  |   -0.92 2301 |   -0.64 2150 |   -9.31 2056 |  Longwood
2353  Lucy Aherne               =  -1.56      132  |   -0.80 2206 |   -0.76 2267 |  -14.42 2322 |  Saint Mary's (CA)
2354  Carla Baguda              =  -1.56      103  |   -1.24 2524 |   -0.32 1875 |  -21.43 2639 |  Samford
2355  Kailey Starks             =  -1.57      200  |   -0.44 1860 |   -1.13 2541 |   -7.74 1959 |  Western Mich.
2356  Hayden Kaut               =  -1.57       81  |   -0.00 1479 |   -1.57 2740 |  -20.28 2606 |  Montana
2357  Anistan Leu               =  -1.57      115  |   -0.62 2040 |   -0.95 2416 |  -15.89 2403 |  Omaha
2358  Jordyn Coleman            =  -1.58      106  |   -1.11 2442 |   -0.47 2011 |  -15.33 2362 |  Delaware
2359  Peyton Hill               =  -1.58      246  |   -0.20 1639 |   -1.37 2672 |  -19.92 2596 |  Eastern Mich.
2360  Zoe Mesuch                =  -1.58      285  |   +0.36 1144 |   -1.94 2842 |   -7.71 1956 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Bria Watkins              =  -1.58      215  |   -1.11 2440 |   -0.47 2017 |   -4.84 1771 |  Drexel
2362  Desi Taylor               =  -1.58      158  |   -1.45 2663 |   -0.13 1667 |  -24.08 2722 |  UMES
2363  Milee Smith               =  -1.58      132  |   -1.35 2597 |   -0.23 1765 |   -4.05 1712 |  Dayton
2364  Presly Samz               =  -1.59      120  |   -1.35 2599 |   -0.24 1768 |  -18.85 2552 |  Lipscomb
2365  Kylah Silver              =  -1.60      178  |   -1.28 2551 |   -0.32 1865 |   -5.48 1815 |  Providence
2366  Shaneka Campbell          =  -1.60       85  |   -0.11 1576 |   -1.49 2714 |   -7.04 1914 |  Richmond
2367  Olivia Johnson            =  -1.60      103  |   -1.40 2636 |   -0.21 1737 |  -19.49 2575 |  UNC Asheville
2368  Jenna Twedt               =  -1.60      130  |   -0.05 1521 |   -1.55 2736 |  -21.85 2649 |  UNI
2369  Lauren Wright             =  -1.61      127  |   -1.01 2368 |   -0.59 2115 |  -13.65 2284 |  American
2370  Maliyah Lofton            =  -1.61      140  |   -1.67 2772 |   +0.06 1448 |   -5.38 1806 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Breaunna Ward             =  -1.61      122  |   -1.89 2826 |   +0.28 1222 |  -11.33 2173 |  FIU
2372  Delora Pricop             =  -1.61       81  |   -0.63 2050 |   -0.98 2438 |  -32.11 2878 |  Northwestern St.
2373  Natiah Nelson             =  -1.61      200  |   -1.33 2586 |   -0.28 1817 |   -6.51 1879 |  Toledo
2374  Jana Nogues               =  -1.62      244  |   -0.89 2277 |   -0.72 2238 |  -11.86 2200 |  Valparaiso
2375  Ari Mercado               =  -1.62       78  |   -1.37 2610 |   -0.25 1784 |  -14.21 2307 |  William & Mary
2376  Gentry Baldwin            =  -1.63      280  |   -0.17 1616 |   -1.46 2703 |  -19.77 2588 |  Oral Roberts
2377  Ongolea Afu               =  -1.63      130  |   -0.17 1615 |   -1.46 2704 |   -5.48 1814 |  West Ga.
2378  Hayley Johnson            =  -1.63       78  |   -1.61 2742 |   -0.02 1521 |  -19.15 2562 |  Wyoming
2379  Acacia Hayes              =  -1.63      200  |   -1.11 2445 |   -0.52 2063 |  -21.66 2644 |  Utah St.
2380  Elise Jaeger              =  -1.63      194  |   -0.62 2044 |   -1.01 2466 |  -16.27 2420 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Chelsea Dike              =  -1.63       83  |   -0.97 2336 |   -0.66 2176 |  -18.42 2527 |  East Carolina
2382  Ryan Davis                =  -1.64      138  |   -1.00 2362 |   -0.63 2147 |  -16.35 2422 |  Queens (NC)
2383  Amerie Flowers            =  -1.64      140  |   -0.48 1897 |   -1.16 2561 |   -4.55 1753 |  Indiana St.
2384  Alexa Hocevar             =  -1.64      178  |   -0.66 2078 |   -0.98 2435 |   -7.64 1952 |  Cleveland St.
2385  Mireia Mustaros           =  -1.64      217  |   -0.52 1941 |   -1.12 2539 |  -18.70 2541 |  Evansville
2386  Rylie Beers               =  -1.64      111  |   -1.57 2726 |   -0.07 1587 |  -19.06 2558 |  Belmont
2387  Brooklin Dailey           =  -1.64      214  |   -1.35 2596 |   -0.30 1836 |   -8.91 2033 |  Drake
2388  Kate McGinnis             =  -1.64      142  |   +0.16 1331 |   -1.80 2816 |  -14.86 2342 |  Belmont
2389  Parris Parham             =  -1.65      237  |   -1.26 2531 |   -0.39 1943 |   -2.65 1605 |  West Ga.
2390  Jovana Spasovski          =  -1.65      118  |   -1.56 2720 |   -0.09 1610 |  -19.63 2583 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Kamryn Wilson             =  -1.65      183  |   -0.98 2345 |   -0.67 2185 |  -19.09 2559 |  Lamar University
2392  Jenna Hopp                =  -1.65      105  |   -1.13 2456 |   -0.52 2071 |   -8.15 1989 |  South Dakota
2393  Aina Perez Mesquida       =  -1.66      151  |   -1.32 2578 |   -0.34 1889 |   -9.74 2091 |  Rider
2394  Eva Love                  =  -1.66      123  |   -1.17 2482 |   -0.49 2033 |   -7.31 1933 |  Air Force
2395  Angie Smith               =  -1.67      155  |   -0.87 2263 |   -0.80 2298 |  -17.41 2476 |  Oakland
2396  Amarah Streiff            =  -1.67      165  |   -0.99 2357 |   -0.68 2189 |   -8.68 2016 |  Colgate
2397  Madison Watts             =  -1.67      128  |   -0.74 2154 |   -0.93 2396 |  -22.88 2685 |  Northern Ariz.
2398  Molly Driscoll            =  -1.67      164  |   -0.57 1980 |   -1.10 2529 |  -12.99 2250 |  American
2399  Caroline Thiel            =  -1.67       83  |   -0.73 2148 |   -0.94 2404 |  -15.06 2350 |  Charlotte
2400  Raven Sims                =  -1.68      199  |   +0.77  829 |   -2.44 2930 |  -17.26 2463 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jade Hamilton-Gill        =  -1.68      113  |   -0.43 1847 |   -1.25 2611 |  -23.37 2702 |  Chicago St.
2402  Josefine Enander          =  -1.68       95  |   -0.84 2241 |   -0.84 2327 |  -24.26 2732 |  McNeese
2403  Emma Heaney               =  -1.68      124  |   -1.36 2606 |   -0.32 1869 |  -10.90 2148 |  Lafayette
2404  Audrey Chen               =  -1.69      173  |   -0.84 2242 |   -0.85 2333 |  -11.93 2204 |  Cornell
2405  Shiloh Kalenga            =  -1.69      156  |   -0.58 2003 |   -1.10 2530 |  -14.61 2328 |  Kansas City
2406  Lily Espelet              =  -1.69      184  |   -0.46 1876 |   -1.23 2598 |  -19.60 2579 |  UT Martin
2407  Skylar White              =  -1.69       81  |   -1.21 2504 |   -0.48 2031 |  -31.81 2874 |  Alabama A&M
2408  Aaliyah Grant             =  -1.69      205  |   -1.62 2749 |   -0.07 1590 |  -22.18 2660 |  N.C. Central
2409  Camille Nesmith           =  -1.70      117  |   -1.41 2640 |   -0.29 1824 |   +0.00 1395 |  SMU
2410  Hannah Smith              =  -1.70      201  |   -0.55 1966 |   -1.15 2552 |  -16.29 2421 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Evelyn Tounkara           =  -1.70      242  |   -1.14 2460 |   -0.56 2100 |  -10.91 2152 |  Saint Mary's (CA)
2412  Savannah Rowland          =  -1.70      113  |   -1.52 2704 |   -0.18 1709 |  -29.55 2829 |  Bellarmine
2413  Kamryn Grant              =  -1.70      170  |   -0.88 2270 |   -0.82 2317 |  -18.27 2521 |  Florida A&M
2414  Chrishawn Coleman         =  -1.71      190  |   -0.55 1970 |   -1.16 2556 |  -13.58 2282 |  Kansas City
2415  Aloni Oliver              =  -1.71       89  |   -0.93 2308 |   -0.78 2284 |  -22.84 2680 |  CSU Bakersfield
2416  Kiara Williams            =  -1.71      146  |   -0.82 2223 |   -0.89 2367 |  -13.73 2288 |  La Salle
2417  Dru Carlton               =  -1.71      151  |   -0.08 1553 |   -1.63 2762 |  -28.62 2815 |  Morgan St.
2418  Maci Rhoades              =  -1.71      171  |   -0.88 2269 |   -0.84 2323 |  -15.37 2363 |  Valparaiso
2419  Laia Izquierdo Altimira   =  -1.72      158  |   -2.00 2842 |   +0.28 1225 |   -9.76 2092 |  Manhattan
2420  Kailani Merrell           =  -1.72       88  |   -1.27 2542 |   -0.45 1990 |  -11.23 2165 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Sara Menendez             =  -1.72       95  |   -0.52 1939 |   -1.20 2583 |  -20.03 2600 |  Gardner-Webb
2422  Kendal Moxey              =  -1.72      194  |   -0.39 1805 |   -1.33 2647 |  -17.80 2503 |  Le Moyne
2423  Peyton Olufson            =  -1.72      102  |   -0.26 1697 |   -1.46 2705 |   -8.56 2012 |  Saint Louis
2424  Maya Zilbershlag          =  -1.73      111  |   -0.78 2186 |   -0.96 2418 |   -3.86 1696 |  Purdue
2425  Cristina Jones            =  -1.73      287  |   -0.39 1804 |   -1.35 2655 |   -3.35 1651 |  Seattle U
2426  Payton Dunbar             =  -1.74      167  |   -0.40 1821 |   -1.34 2650 |   -7.07 1916 |  Providence
2427  Sille-Liis Mölder         =  -1.74      103  |   -1.00 2360 |   -0.74 2250 |  -21.81 2645 |  A&M-Corpus Christi
2428  Tess Wiczek               =  -1.74      137  |   +0.21 1277 |   -1.95 2845 |  -18.42 2528 |  Lipscomb
2429  Ciona Wells               =  -1.75      159  |   -1.37 2612 |   -0.38 1933 |  -12.91 2244 |  North Dakota
2430  Anna Hamilton             =  -1.75      141  |   -0.79 2198 |   -0.95 2415 |  -26.48 2780 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Lilly Amor                =  -1.75      178  |   +0.72  856 |   -2.47 2934 |   -5.17 1794 |  San Diego
2432  Fleur Gamal               =  -1.75      142  |   -1.49 2686 |   -0.26 1796 |  -11.09 2158 |  Colgate
2433  Jayden Sonnenberg         =  -1.75       80  |   -0.77 2180 |   -0.98 2437 |  -20.57 2616 |  North Dakota
2434  Ane Valle                 =  -1.75      227  |   -1.32 2573 |   -0.44 1976 |  -15.82 2396 |  FDU
2435  Jana Falsdottir           =  -1.75      153  |   -0.55 1967 |   -1.20 2581 |  -13.35 2271 |  Cal St. Fullerton
2436  Lilah Turnbull            =  -1.76      159  |   -2.03 2850 |   +0.27 1231 |  -28.75 2817 |  Central Mich.
2437  Raegan Starks             =  -1.76      181  |   -0.16 1602 |   -1.60 2758 |  -13.26 2266 |  Tennessee St.
2438  Maddie Vejsicky           =  -1.77      161  |   -0.98 2346 |   -0.79 2290 |  -15.64 2381 |  Valparaiso
2439  Lydia Cajuste             =  -1.77       88  |   -0.66 2077 |   -1.12 2535 |  -15.93 2404 |  SFA
2440  Ava Stoller               =  -1.77      264  |   -1.16 2474 |   -0.62 2133 |  -16.80 2441 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ebony Taylor-Smith        =  -1.77      139  |   -0.02 1494 |   -1.75 2802 |  -22.19 2661 |  Long Beach St.
2442  Susan Fahnbulleh          =  -1.78      136  |   -1.36 2604 |   -0.42 1970 |  -33.52 2894 |  Southeastern La.
2443  Shaena Brew               =  -1.78      258  |   -0.36 1774 |   -1.42 2690 |  -16.53 2427 |  Akron
2444  Keiryn McGuff             =  -1.78       82  |   -0.63 2049 |   -1.16 2555 |   -7.13 1918 |  San Francisco
2445  Asiah Baxter              =  -1.78      133  |   -0.67 2086 |   -1.11 2534 |  -11.41 2176 |  Ohio
2446  Rachel Kaus               =  -1.78      190  |   -0.61 2029 |   -1.17 2567 |  -12.54 2228 |  Cornell
2447  Arly Zapata               =  -1.78      102  |   -1.13 2450 |   -0.66 2174 |  -27.34 2796 |  Coppin St.
2448  Aaliyah Broadus           =  -1.79      138  |   -1.18 2488 |   -0.61 2125 |   -9.14 2046 |  Wichita St.
2449  Kennedy Horton            =  -1.79      123  |   -0.37 1783 |   -1.42 2689 |  -23.71 2711 |  UT Martin
2450  Ava Sollenne              =  -1.79       84  |   -1.09 2425 |   -0.71 2217 |  -17.11 2454 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Simone Lewis              =  -1.79       94  |   -1.02 2377 |   -0.77 2277 |  -16.39 2424 |  Holy Cross
2452  Hannah Wallace            =  -1.79      101  |   -1.02 2375 |   -0.77 2281 |  -12.53 2227 |  Sam Houston
2453  Anna Rodgers              =  -1.80      154  |   -1.39 2631 |   -0.40 1957 |  -25.80 2769 |  Bellarmine
2454  Rebecca Moors             =  -1.80      231  |   -0.33 1753 |   -1.47 2707 |  -11.26 2168 |  Hawaii
2455  Delaney Arredondo         =  -1.80       95  |   -1.54 2714 |   -0.26 1788 |  -16.56 2430 |  Nevada
2456  Lakresha Edwards          =  -1.80      245  |   -0.95 2322 |   -0.85 2338 |   -7.21 1925 |  Fordham
2457  Lauren Gerken             =  -1.80      248  |   -0.40 1815 |   -1.41 2685 |   -1.18 1489 |  Bowling Green
2458  Anise Geiger              =  -1.80      132  |   +0.27 1209 |   -2.08 2873 |  -30.51 2855 |  Delaware St.
2459  Mariah Knight             =  -1.81       84  |   -1.00 2361 |   -0.81 2305 |  -27.65 2800 |  Georgia St.
2460  Kennedy Moore             =  -1.81       96  |   -0.93 2309 |   -0.87 2353 |  -22.33 2668 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Alma Rashelbach           =  -1.81       90  |   -1.69 2780 |   -0.12 1647 |  -32.35 2882 |  Northern Ky.
2462  Monet Witherspoon         =  -1.81       86  |   -1.07 2411 |   -0.74 2254 |  -14.71 2333 |  Brown
2463  Madeline Gibbs            =  -1.81       80  |   +0.31 1177 |   -2.12 2885 |  -17.04 2450 |  Eastern Wash.
2464  Brooke Paquette           =  -1.81      222  |   -0.83 2234 |   -0.98 2439 |  -18.70 2542 |  Stonehill
2465  Mallory McQuietor         =  -1.82      140  |   -1.06 2408 |   -0.76 2266 |  -20.92 2626 |  Denver
2466  Iva Medugorac             =  -1.82      251  |   -1.43 2655 |   -0.39 1941 |  -16.65 2433 |  Charleston So.
2467  Janavia Gage              =  -1.82      104  |   -1.82 2809 |   -0.01 1510 |  -13.53 2279 |  Charlotte
2468  Adlee Blacklock           =  -1.83      225  |   -0.54 1961 |   -1.29 2633 |  -15.20 2357 |  San Jose St.
2469  Rhianna Battles           =  -1.83      110  |   -1.29 2559 |   -0.54 2083 |  -20.86 2622 |  Jackson St.
2470  Hannah Richardson         =  -1.83       86  |   -0.70 2118 |   -1.13 2546 |  -25.79 2767 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Dezuray McGill            =  -1.83      123  |   -1.35 2594 |   -0.49 2032 |  -10.89 2146 |  North Florida
2472  Emily VanTimmeren         =  -1.84      135  |   -1.04 2395 |   -0.79 2293 |  -12.03 2207 |  Western Mich.
2473  Gemma Wichmann            =  -1.84      183  |   -1.43 2656 |   -0.40 1956 |  -12.57 2230 |  Loyola Chicago
2474  Diamond Fields            =  -1.84       84  |   -0.81 2213 |   -1.03 2482 |  -11.48 2182 |  St. Bonaventure
2475  NiYonna Asbelle           =  -1.84      227  |   -1.53 2711 |   -0.32 1857 |  -15.87 2400 |  UNC Asheville
2476  Alexis Davis              =  -1.85      148  |   -2.13 2863 |   +0.29 1209 |  -17.59 2489 |  Norfolk St.
2477  Grecia Ferrer Leal        =  -1.85      232  |   -2.43 2917 |   +0.58  929 |   -7.54 1945 |  FIU
2478  Riley Rismiller           =  -1.86      159  |   -0.95 2325 |   -0.90 2379 |  -13.25 2264 |  Kent St.
2479  Mason Borcherding         =  -1.86       87  |   -0.68 2105 |   -1.18 2569 |   -9.28 2053 |  Boise St.
2480  Alejandra Rioja           =  -1.86      136  |   -0.05 1524 |   -1.81 2817 |  -25.85 2772 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ashley Buragas            =  -1.86      192  |   -0.83 2236 |   -1.03 2481 |  -17.51 2483 |  Le Moyne
2482  Teaira Kelley             =  -1.86      224  |   -0.28 1717 |   -1.58 2749 |  -16.55 2429 |  New Haven
2483  Aaliyah Gayles            =  -1.87      228  |   -0.43 1845 |   -1.44 2697 |  -22.92 2687 |  Utah St.
2484  Madison Butcher           =  -1.87       95  |   -1.05 2398 |   -0.82 2313 |  -29.57 2831 |  Cal Poly
2485  Anna Becker               =  -1.87      218  |   -1.01 2366 |   -0.86 2344 |   -9.39 2062 |  Drake
2486  Kamora Morgan             =  -1.87      205  |   -0.60 2025 |   -1.27 2616 |  -18.31 2523 |  Morehead St.
2487  Lexi Primus               =  -1.87      167  |   -0.60 2026 |   -1.27 2620 |  -18.24 2518 |  Lipscomb
2488  Teagan Colvin             =  -1.87      259  |   -0.99 2356 |   -0.88 2359 |  -14.18 2306 |  Portland St.
2489  Sophie Buzzard            =  -1.88      194  |   -0.64 2055 |   -1.24 2605 |   -4.49 1744 |  Seattle U
2490  Oliwia Pelka              =  -1.88      179  |   -0.25 1685 |   -1.63 2764 |  -22.06 2655 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Tre'Miyah Berry           =  -1.88      111  |   -1.18 2491 |   -0.70 2210 |  -18.26 2519 |  UNC Asheville
2492  Yasmeen Brightwell        =  -1.89      105  |   -1.13 2448 |   -0.76 2265 |  -24.73 2740 |  Presbyterian
2493  Kylani Rookstool          =  -1.89      265  |   -0.28 1716 |   -1.61 2760 |  -21.40 2638 |  Utah St.
2494  Emmanuelle Broude         =  -1.89      126  |   -1.21 2502 |   -0.68 2190 |  -17.32 2469 |  Wofford
2495  Samaria Taylor            =  -1.89       94  |   -1.42 2648 |   -0.47 2009 |  -29.34 2828 |  Morehead St.
2496  Amaris Timmons            =  -1.89       86  |   -1.53 2709 |   -0.36 1911 |  -16.06 2412 |  Purdue Fort Wayne
2497  Liv Blomkvist             =  -1.89      169  |   -0.96 2332 |   -0.93 2392 |  -15.87 2399 |  Wyoming
2498  Armanda Sindalawa         =  -1.90      178  |   -1.21 2508 |   -0.68 2194 |   -3.43 1655 |  UTEP
2499  Princess Anderson         =  -1.90      224  |   -1.38 2620 |   -0.52 2065 |  -15.62 2379 |  Grambling
2500  Alanah Pooler             =  -1.91      139  |   -1.21 2505 |   -0.70 2208 |  -19.72 2586 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Imani Warren              =  -1.91      204  |   -1.45 2662 |   -0.46 1999 |   -0.48 1430 |  UTEP
2502  Kayla Hopson              =  -1.91      214  |   -0.82 2227 |   -1.09 2519 |  -11.74 2194 |  Quinnipiac
2503  Abby Eller                =  -1.91      100  |   -1.52 2705 |   -0.39 1946 |  -17.26 2462 |  Wofford
2504  Amaya Harris              =  -1.91      208  |   -0.86 2261 |   -1.05 2491 |  -21.82 2647 |  N.C. Central
2505  Elle Snyder               =  -1.91      231  |   -1.93 2831 |   +0.01 1489 |  -10.91 2151 |  Quinnipiac
2506  Talia Kemp                =  -1.91      218  |   -0.74 2160 |   -1.17 2563 |  -15.81 2393 |  Little Rock
2507  Justine Mouyokolo         =  -1.92       79  |   -0.51 1934 |   -1.40 2682 |  -10.72 2131 |  New Mexico St.
2508  Mydrea Moore              =  -1.92      126  |   -1.41 2643 |   -0.51 2054 |  -20.64 2617 |  CSU Bakersfield
2509  Raimi McCrary             =  -1.93       84  |   +0.20 1279 |   -2.13 2888 |   -9.50 2071 |  Abilene Christian
2510  Niylia Wilkins            =  -1.93       95  |   -1.10 2434 |   -0.83 2319 |  -25.17 2749 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Samiya Jones              =  -1.93      121  |   -0.50 1919 |   -1.43 2694 |  -16.91 2446 |  Belmont
2512  Amber Howard              =  -1.93      116  |   -1.28 2550 |   -0.65 2168 |  -25.85 2771 |  Coppin St.
2513  Kayla Stidham             =  -1.94      113  |   -0.94 2312 |   -1.00 2462 |   -7.04 1915 |  Bowling Green
2514  Nyah Hardy                =  -1.94      115  |   -1.67 2770 |   -0.27 1811 |  -24.14 2726 |  Eastern Ill.
2515  Sidni Middleton           =  -1.95      163  |   -0.95 2326 |   -0.99 2449 |  -20.26 2605 |  UT Martin
2516  Isis Johnson-Musah        =  -1.95      148  |   -1.23 2519 |   -0.71 2223 |  -10.08 2104 |  Charlotte
2517  Ebba Zalamans             =  -1.95      161  |   -0.76 2174 |   -1.19 2576 |  -18.65 2539 |  West Florida
2518  Sidney Skrobot            =  -1.95       79  |   -2.09 2858 |   +0.14 1356 |  -18.32 2524 |  Western Ill.
2519  Yonta Vaughn              =  -1.95      175  |   -1.53 2712 |   -0.42 1967 |  -31.45 2870 |  Morgan St.
2520  Kennedi Alexander         =  -1.96      164  |   -0.89 2280 |   -1.06 2501 |  -21.52 2641 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Erin Edmonds              =  -1.96      189  |   -0.91 2293 |   -1.05 2488 |   -1.76 1535 |  New Hampshire
2522  Dalanna Carter            =  -1.96      250  |   -0.29 1730 |   -1.67 2777 |   -7.01 1912 |  Old Dominion
2523  Mariah Reed-Jones         =  -1.96       90  |   -1.27 2536 |   -0.70 2206 |  -30.06 2844 |  Mississippi Val.
2524  Jaida Helm                =  -1.97      140  |   -0.52 1937 |   -1.45 2700 |  -28.31 2811 |  Delaware St.
2525  Joya Crawford             =  -1.97      160  |   -0.90 2284 |   -1.07 2512 |   -5.53 1818 |  Cincinnati
2526  Jailyn Williams           =  -1.98      207  |   -1.28 2552 |   -0.70 2205 |   -8.29 1997 |  Ga. Southern
2527  Petra Bozan               =  -1.98      239  |   -0.23 1670 |   -1.75 2800 |  -15.89 2402 |  Penn St.
2528  Gia Powell                =  -1.98      230  |   -1.38 2622 |   -0.60 2118 |   -8.88 2032 |  Brown
2529  Sol Depetris              =  -1.98      130  |   -0.12 1581 |   -1.86 2828 |   -8.56 2011 |  Bowling Green
2530  McKayla Miller            =  -1.99      190  |   -1.05 2400 |   -0.94 2403 |  -17.70 2497 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Katie Criswell            =  -1.99      192  |   -0.94 2316 |   -1.05 2489 |  -15.67 2382 |  Belmont
2532  Jaida Redwine             =  -1.99      197  |   -1.96 2837 |   -0.03 1542 |  -11.54 2185 |  South Alabama
2533  Sophie Alexander          =  -1.99       87  |   -1.74 2790 |   -0.25 1781 |  -11.21 2164 |  Bowling Green
2534  Karly Fischer             =  -1.99      166  |   -1.68 2775 |   -0.32 1863 |  -12.99 2249 |  Marist
2535  Kamryn McLaurin           =  -2.00      200  |   -1.53 2708 |   -0.47 2014 |  -19.28 2566 |  UTRGV
2536  Angel Wilkinson           =  -2.00      224  |   -2.25 2889 |   +0.26 1244 |  -13.23 2262 |  Grambling
2537  MADDIE.PENNEY             =  -2.00      162  |   -0.64 2054 |   -1.36 2660 |  -23.02 2692 |  UT Martin
2538  Tea Cleante               =  -2.00      116  |   -2.56 2931 |   +0.56  946 |   -3.44 1659 |  Kansas St.
2539  Jah'Naesia Spiers         =  -2.00       81  |   -1.49 2692 |   -0.50 2049 |  -18.87 2553 |  Mercer
2540  Grace Okih                =  -2.00      100  |   -0.73 2147 |   -1.27 2617 |  -28.85 2818 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Charlotte Adams-Lopez     =  -2.01      222  |   -0.33 1751 |   -1.68 2779 |   -8.97 2037 |  Brown
2542  Aretha Linger             =  -2.01      195  |   -1.01 2370 |   -0.99 2452 |  -19.31 2568 |  Presbyterian
2543  Ophir Weintraub           =  -2.01      134  |   -1.62 2747 |   -0.39 1945 |  -27.78 2807 |  FDU
2544  Ashley Childers           =  -2.02      111  |   -0.99 2354 |   -1.02 2473 |  -20.49 2614 |  Cornell
2545  Kenaya Klintman           =  -2.02      201  |   -0.86 2255 |   -1.16 2558 |  -15.97 2409 |  Georgia St.
2546  Shun'teria Anumele        =  -2.03      117  |   -1.30 2568 |   -0.72 2234 |  -24.66 2737 |  Alabama A&M
2547  Kailee Bransford          =  -2.03      151  |   -1.03 2385 |   -0.99 2453 |  -19.60 2580 |  Akron
2548  Brooke Murrell            =  -2.03      148  |   -1.02 2378 |   -1.00 2464 |  -22.72 2679 |  Denver
2549  Hana Predojevic           =  -2.03      249  |   +0.27 1218 |   -2.29 2919 |  -15.73 2386 |  Campbell
2550  Charlese McClendon        =  -2.03      129  |   -1.78 2804 |   -0.24 1773 |  -22.16 2658 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Elliott Jessup            =  -2.03      103  |   -1.74 2792 |   -0.29 1825 |  -23.40 2703 |  Alabama St.
2552  Aaliyah Smith             =  -2.04      149  |   -0.26 1694 |   -1.78 2812 |  -22.30 2665 |  Northern Ariz.
2553  Gwendlyn McGrew           =  -2.04      174  |   -0.47 1884 |   -1.57 2743 |  -17.21 2460 |  UIW
2554  Jessica Woods             =  -2.04      297  |   -0.83 2233 |   -1.21 2587 |  -14.04 2296 |  Campbell
2555  Briana Young              =  -2.04      138  |   -1.34 2590 |   -0.70 2212 |  -11.28 2170 |  Buffalo
2556  Persais Williams          =  -2.05      163  |   -1.35 2598 |   -0.70 2209 |  -21.60 2643 |  Florida A&M
2557  Sophia Zufelt             =  -2.05      141  |   -0.85 2246 |   -1.20 2584 |  -18.17 2516 |  Utah Tech
2558  Jalei Pillow              =  -2.05      164  |   +0.01 1466 |   -2.07 2869 |  -15.37 2365 |  FGCU
2559  Makayla Roberson          =  -2.06      211  |   -1.14 2462 |   -0.92 2386 |  -15.79 2389 |  Samford
2560  Paula Acin                =  -2.06      103  |   -2.18 2876 |   +0.12 1382 |  -16.43 2425 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Asia Wilson               =  -2.07      259  |   -1.01 2369 |   -1.05 2494 |   -8.26 1995 |  Buffalo
2562  Claudia Marina Gonzalez   =  -2.07      193  |   -1.30 2566 |   -0.77 2274 |  -20.89 2624 |  Merrimack
2563  Draya Wacker              =  -2.08      110  |   -0.43 1855 |   -1.65 2769 |  -11.60 2188 |  Weber St.
2564  Claudia Crespo Sanchez    =  -2.08      161  |   -1.06 2409 |   -1.02 2471 |  -25.53 2759 |  Merrimack
2565  Riley Talbert             =  -2.09      177  |   -0.76 2173 |   -1.34 2648 |  -17.18 2457 |  Kennesaw St.
2566  Trista Whitney            =  -2.10       81  |   -0.57 1989 |   -1.53 2726 |  -28.57 2814 |  UMES
2567  Colleen Besachio          =  -2.11      107  |   -0.99 2353 |   -1.12 2536 |  -16.16 2415 |  Rider
2568  Norah Moo                 =  -2.11      207  |   -0.99 2355 |   -1.12 2538 |  -14.08 2300 |  UNLV
2569  Kambili Nelson            =  -2.11       91  |   -0.98 2352 |   -1.13 2542 |  -28.92 2819 |  Mississippi Val.
2570  Jasmine Perry             =  -2.12      164  |   -0.18 1625 |   -1.93 2840 |  -14.11 2302 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Natalia Williams          =  -2.12      121  |   -0.15 1598 |   -1.96 2846 |   -9.93 2097 |  Indiana St.
2572  Jordanna Schrecker        =  -2.12      167  |   -2.51 2925 |   +0.39 1106 |  -18.78 2547 |  Sacred Heart
2573  Merit Innocent            =  -2.12      168  |   -0.53 1950 |   -1.59 2753 |  -30.40 2854 |  Morgan St.
2574  Payton Miller             =  -2.13      205  |   -1.20 2497 |   -0.93 2390 |  -20.40 2612 |  Northwestern St.
2575  Tyra Taylor               =  -2.13      195  |   -1.23 2517 |   -0.90 2372 |  -21.57 2642 |  Ark.-Pine Bluff
2576  Jarius Powers             =  -2.13      183  |   -1.69 2779 |   -0.44 1979 |  -16.11 2413 |  Lindenwood
2577  Jamaria Freeman           =  -2.13      204  |   -1.51 2701 |   -0.62 2132 |  -15.69 2383 |  UNC Asheville
2578  Savannah Davis            =  -2.13      236  |   +0.01 1471 |   -2.14 2893 |  -12.55 2229 |  Tennessee Tech
2579  Kristen Johnson           =  -2.14      146  |   -0.57 1990 |   -1.56 2739 |  -21.84 2648 |  Florida A&M
2580  Ashanti Dias              =  -2.14      117  |   -1.27 2534 |   -0.87 2354 |  -27.67 2801 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Kyera Thornsbury          =  -2.14      200  |   -0.64 2064 |   -1.50 2717 |  -12.79 2239 |  Jacksonville St.
2582  Kinley Paterson           =  -2.14       84  |   -0.84 2239 |   -1.31 2639 |  -20.32 2609 |  USC Upstate
2583  Jolie Mantz               =  -2.15      129  |   -1.63 2750 |   -0.52 2067 |  -13.88 2291 |  South Alabama
2584  Giselle Dogan             =  -2.15       97  |   -1.15 2471 |   -0.99 2448 |  -15.81 2392 |  SIUE
2585  Haylie Adamski            =  -2.15      251  |   -1.86 2819 |   -0.29 1827 |  -10.21 2107 |  Lafayette
2586  Sidney Smith              =  -2.15       97  |   -0.89 2278 |   -1.26 2612 |  -17.48 2481 |  Elon
2587  Wesleigh Fergsuon         =  -2.15      122  |   -0.94 2311 |   -1.21 2588 |  -26.00 2775 |  Mount St. Mary's
2588  Meja Jägerskog            =  -2.15      101  |   +0.04 1444 |   -2.19 2903 |  -12.83 2242 |  Vermont
2589  Londyn Walker             =  -2.15      156  |   -1.78 2803 |   -0.37 1921 |  -21.52 2640 |  Alabama St.
2590  Nisaa Muhammad            =  -2.15      100  |   -1.57 2723 |   -0.59 2114 |  -14.65 2330 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Eve Blagrove              =  -2.16      135  |   -1.30 2567 |   -0.86 2346 |  -23.62 2708 |  San Jose St.
2592  Danyelle London           =  -2.17       79  |   -1.09 2433 |   -1.07 2514 |   -9.49 2070 |  UIC
2593  Jordan Jackson            =  -2.17      183  |   -0.33 1749 |   -1.84 2824 |  -27.19 2793 |  Houston Christian
2594  Kayla Solomon             =  -2.17      188  |   -1.62 2746 |   -0.55 2091 |   -7.22 1927 |  UMass Lowell
2595  Evangelia Paulk           =  -2.18       89  |   -0.65 2069 |   -1.53 2727 |   -7.25 1930 |  Iowa St.
2596  Ella Pelletier            =  -2.18      242  |   -0.41 1825 |   -1.77 2808 |  -19.51 2576 |  Stonehill
2597  Audia Young               =  -2.18       77  |   -0.54 1954 |   -1.64 2767 |  -21.36 2636 |  Charlotte
2598  Kate Donovan              =  -2.18      177  |   -1.36 2605 |   -0.82 2318 |   -6.18 1865 |  NJIT
2599  Sumayah McIntosh          =  -2.18      116  |   -2.04 2851 |   -0.15 1681 |  -24.03 2720 |  Alabama A&M
2600  Olivia Poulivaati         =  -2.19      197  |   -0.65 2067 |   -1.54 2733 |  -15.00 2345 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Jaela Smith               =  -2.19      133  |   -1.09 2426 |   -1.10 2528 |  -29.60 2832 |  Alcorn
2602  Taylor Swanson            =  -2.19      120  |   -1.33 2584 |   -0.86 2345 |  -23.28 2700 |  UC Riverside
2603  Achol Agok                =  -2.19      203  |   -2.18 2874 |   -0.02 1524 |   -6.14 1862 |  UMass Lowell
2604  Samari Taylor             =  -2.20      215  |   -0.98 2344 |   -1.22 2592 |  -24.17 2728 |  Coppin St.
2605  Mya Crawford              =  -2.20      202  |   -0.92 2299 |   -1.28 2623 |  -13.38 2273 |  Drake
2606  Lila Posthuma             =  -2.20      158  |   -0.69 2106 |   -1.51 2723 |  -11.62 2189 |  Bradley
2607  Azjah Reeves              =  -2.20      150  |   -1.18 2484 |   -1.03 2476 |  -21.88 2651 |  Presbyterian
2608  Miracle Akpotayobo        =  -2.21       87  |   -1.69 2781 |   -0.52 2068 |  -31.26 2868 |  Alabama A&M
2609  Janette Aarnio            =  -2.21      228  |   -0.44 1862 |   -1.77 2809 |  -19.51 2577 |  UTRGV
2610  Yazmin Edwards            =  -2.22      112  |   -1.78 2802 |   -0.44 1978 |  -13.89 2292 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Taliah Martin             =  -2.22       81  |   -2.00 2845 |   -0.21 1747 |  -28.42 2812 |  Troy
2612  Yasmyn Palmer             =  -2.22      187  |   -1.06 2410 |   -1.16 2559 |  -22.23 2663 |  Ark.-Pine Bluff
2613  Laura Martinez            =  -2.22      160  |   -0.09 1564 |   -2.13 2889 |  -25.47 2756 |  McNeese
2614  Chazlyn Dettor            =  -2.23       87  |   -1.48 2682 |   -0.75 2258 |  -28.97 2821 |  UTRGV
2615  Aaliyah Baldwin           =  -2.23      197  |   -1.26 2533 |   -0.97 2426 |  -18.00 2511 |  Georgia St.
2616  Aitana Rosello Lopez      =  -2.23       76  |   -1.17 2481 |   -1.06 2503 |  -31.52 2872 |  Utah St.
2617  Lea Nadolny               =  -2.23      172  |   -1.94 2833 |   -0.30 1835 |  -15.39 2367 |  ULM
2618  Kayla Sullivan            =  -2.24       79  |   -0.68 2102 |   -1.56 2737 |  -26.66 2783 |  Kennesaw St.
2619  Gianna Nichols            =  -2.24      223  |   -0.64 2062 |   -1.60 2754 |  -17.97 2510 |  Le Moyne
2620  Remy Hearn                =  -2.24      164  |   -0.88 2272 |   -1.36 2659 |  -27.97 2808 |  Houston Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Sofia Wilson              =  -2.24      188  |   -1.33 2583 |   -0.91 2383 |  -15.96 2408 |  Mercyhurst
2622  Nevaeh Dickman            =  -2.24      289  |   -0.96 2330 |   -1.28 2632 |  -17.33 2470 |  Eastern Ill.
2623  Karen Nimo                =  -2.24      190  |   -1.36 2607 |   -0.88 2360 |  -25.14 2748 |  Coppin St.
2624  Ana Conde                 =  -2.24       79  |   -0.41 1827 |   -1.84 2823 |  -31.91 2875 |  Denver
2625  Tiauna King               =  -2.25      158  |   -1.67 2771 |   -0.58 2109 |  -17.23 2461 |  Troy
2626  Jayda Maves               =  -2.25      197  |   -1.63 2754 |   -0.62 2140 |  -13.36 2272 |  North Dakota
2627  Kaila Richards            =  -2.26       76  |   -0.19 1627 |   -2.07 2872 |  -20.20 2602 |  Bucknell
2628  Kyra Webb                 =  -2.26      151  |   -1.89 2827 |   -0.37 1927 |  -12.43 2224 |  Hawaii
2629  Allia von Schlegell       =  -2.26      246  |   -0.93 2307 |   -1.34 2649 |  -13.26 2267 |  Valparaiso
2630  Cece Bonner               =  -2.27      170  |   -0.54 1959 |   -1.73 2796 |  -17.96 2509 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Aliyah Collins            =  -2.27      192  |   -0.34 1757 |   -1.93 2839 |  -32.24 2880 |  Southeastern La.
2632  Lexi Castator             =  -2.28      125  |   -1.33 2580 |   -0.95 2410 |  -15.14 2353 |  USC Upstate
2633  Karris Allen              =  -2.28      234  |   -0.39 1811 |   -1.89 2831 |  -20.70 2620 |  Southeast Mo. St.
2634  Avery Simmons             =  -2.28       99  |   -1.07 2414 |   -1.21 2589 |  -14.41 2321 |  Loyola Maryland
2635  Avril Smith               =  -2.28      192  |   -0.02 1489 |   -2.26 2914 |  -14.35 2314 |  Omaha
2636  Mahogany Cottingham       =  -2.28      121  |   -2.55 2930 |   +0.27 1228 |  -29.89 2840 |  Delaware St.
2637  Yasmine Djibril           =  -2.28      194  |   -2.44 2918 |   +0.15 1350 |  -10.66 2126 |  Canisius
2638  Nevaeh Williams           =  -2.29      159  |   -2.12 2860 |   -0.17 1695 |  -27.00 2788 |  Central Mich.
2639  Kenedie Haruna            =  -2.29      137  |   -1.32 2577 |   -0.96 2421 |  -23.95 2716 |  Niagara
2640  Arene Iyekekpolor         =  -2.29      110  |   -1.22 2514 |   -1.06 2504 |  -30.82 2861 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Kyori Lloyd               =  -2.29      113  |   -1.69 2778 |   -0.61 2124 |  -23.28 2699 |  UC Riverside
2642  Telynn Lee-Rose           =  -2.29      197  |   -1.50 2694 |   -0.80 2296 |  -23.82 2713 |  Mississippi Val.
2643  Sydne Tolbert             =  -2.30      243  |   -0.72 2139 |   -1.58 2746 |   -4.45 1742 |  West Ga.
2644  Johari Hall               =  -2.30      112  |   -0.90 2287 |   -1.40 2680 |  -19.48 2574 |  Lafayette
2645  Celina Vilcinskas         =  -2.31      142  |   -2.24 2886 |   -0.07 1592 |  -24.91 2744 |  Charleston So.
2646  Chasity Wilson            =  -2.31      176  |   -1.57 2724 |   -0.75 2256 |  -27.05 2791 |  UMES
2647  Lanae Riley               =  -2.32      237  |   -0.65 2071 |   -1.66 2774 |  -18.15 2514 |  Morehead St.
2648  Paige Lofing              =  -2.32      139  |   -0.62 2048 |   -1.70 2784 |  -21.24 2633 |  Montana
2649  Janessa Williams          =  -2.32      260  |   -1.27 2540 |   -1.05 2492 |  -14.37 2317 |  LIU
2650  Naima Diawara             =  -2.32      162  |   -0.82 2225 |   -1.50 2721 |  -15.03 2348 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Kira-May Filemu           =  -2.33      153  |   -1.52 2702 |   -0.81 2302 |  -19.83 2593 |  CSUN
2652  Frode Flos van der Schans =  -2.33       96  |   -2.19 2878 |   -0.14 1674 |  -22.36 2669 |  FIU
2653  Kaylani Polk              =  -2.33      163  |   -1.09 2431 |   -1.24 2600 |  -20.33 2611 |  UC Riverside
2654  Kailey Kalet              =  -2.33      147  |   -0.96 2331 |   -1.37 2669 |   -8.91 2034 |  Loyola Maryland
2655  Eszter Turi               =  -2.33       98  |   -1.42 2646 |   -0.91 2384 |  -35.46 2907 |  Saint Peter's
2656  Olivia Alvarez            =  -2.33      255  |   -0.92 2300 |   -1.41 2684 |  -10.31 2110 |  Maine
2657  Faye Williams             =  -2.33      159  |   -1.64 2756 |   -0.69 2202 |  -26.38 2779 |  Southeast Mo. St.
2658  Jesslynn Jalomo           =  -2.33       76  |   -1.77 2799 |   -0.56 2094 |  -29.87 2838 |  UTRGV
2659  Taniya Lawson             =  -2.33      149  |   -1.98 2838 |   -0.35 1896 |  -36.19 2914 |  Southern U.
2660  Avary Brewer              =  -2.33       81  |   -1.48 2680 |   -0.86 2342 |  -29.76 2836 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Rayne Durant              =  -2.33      188  |   -1.43 2651 |   -0.91 2382 |  -11.63 2190 |  Howard
2662  Erin Maguire              =  -2.34      107  |   -1.27 2541 |   -1.07 2511 |  -25.43 2755 |  UTRGV
2663  Megan Sias                =  -2.34      165  |   -0.47 1888 |   -1.87 2830 |  -25.22 2750 |  Stonehill
2664  Jayleen Jones             =  -2.35      127  |   -1.09 2428 |   -1.26 2613 |  -28.03 2809 |  Coppin St.
2665  Anja Bukvic               =  -2.35      112  |   -0.93 2306 |   -1.42 2691 |  -11.12 2159 |  Northeastern
2666  Caroline Eaglin           =  -2.36      109  |   -1.09 2427 |   -1.27 2618 |  -30.88 2864 |  Northern Ky.
2667  Kyleigh Brown             =  -2.36      265  |   -0.46 1879 |   -1.89 2832 |  -14.47 2323 |  Portland St.
2668  Shaine Parker             =  -2.36       90  |   -1.55 2717 |   -0.81 2309 |  -42.71 2953 |  Southeastern La.
2669  Gracie Kelsey             =  -2.36      172  |   -0.09 1560 |   -2.27 2916 |  -13.01 2252 |  New Mexico
2670  Sana'a Garrett            =  -2.37      183  |   -1.40 2635 |   -0.97 2429 |  -19.96 2597 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  London Gamble             =  -2.38      149  |   -1.29 2561 |   -1.08 2517 |  -20.92 2627 |  UC Riverside
2672  Juliana Aragon            =  -2.38      158  |   +0.11 1387 |   -2.49 2939 |  -15.12 2352 |  Cal St. Fullerton
2673  Ana Milanovic             =  -2.38       86  |   -1.38 2618 |   -1.00 2465 |  -11.90 2201 |  LMU (CA)
2674  Liz Udeze                 =  -2.39      138  |   -0.09 1558 |   -2.30 2920 |  -17.39 2473 |  Hawaii
2675  Kiyla Fowler              =  -2.39      129  |   -0.98 2348 |   -1.41 2688 |  -24.16 2727 |  Mount St. Mary's
2676  Cici Hernandez            =  -2.40      205  |   -0.31 1736 |   -2.09 2878 |  -15.28 2360 |  Mercyhurst
2677  Annika Corcoran           =  -2.40      134  |   -1.61 2741 |   -0.79 2295 |  -12.26 2215 |  Cleveland St.
2678  Daniella Matus            =  -2.41      115  |   -0.64 2059 |   -1.77 2806 |  -18.82 2549 |  Delaware
2679  Cadence Dykstra           =  -2.41      276  |   -2.32 2903 |   -0.09 1619 |  -14.60 2326 |  Lindenwood
2680  Lexi Salazar              =  -2.42      138  |   -1.12 2446 |   -1.30 2637 |  -16.21 2418 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Lauren Walker             =  -2.42      100  |   -1.47 2675 |   -0.95 2411 |  -23.84 2714 |  UNI
2682  Kaylynn Janes             =  -2.42      126  |   -2.41 2915 |   -0.01 1514 |  -22.61 2675 |  UNI
2683  Kendall Dykstra           =  -2.42      135  |   -0.70 2128 |   -1.72 2792 |  -21.01 2631 |  Utah Tech
2684  Hailey Buckman            =  -2.43      264  |   -0.79 2192 |   -1.64 2766 |  -21.37 2637 |  Southeast Mo. St.
2685  Kayla Martin              =  -2.43      185  |   -2.00 2843 |   -0.43 1973 |  -17.86 2505 |  Gardner-Webb
2686  Sydnie Rodriguez          =  -2.43      169  |   -1.36 2608 |   -1.07 2508 |  -19.64 2584 |  San Jose St.
2687  Irene Asensio Mañosa      =  -2.44       93  |   -1.54 2713 |   -0.90 2376 |  -20.24 2604 |  Ohio
2688  Rosie Akot                =  -2.44      100  |   -1.47 2669 |   -0.98 2433 |  -32.67 2884 |  Long Beach St.
2689  Zala Srot                 =  -2.44      185  |   -0.95 2327 |   -1.49 2713 |  -13.18 2257 |  Fordham
2690  Carla Subirats            =  -2.44      166  |   -1.27 2535 |   -1.18 2570 |  -11.20 2163 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Avery Blue                =  -2.45       95  |   -1.63 2753 |   -0.82 2312 |  -34.97 2903 |  Wagner
2692  Alyssa Bowen              =  -2.45      142  |   -0.87 2267 |   -1.58 2745 |  -19.63 2582 |  Utah Tech
2693  Amira Ofunniyin           =  -2.45      145  |   -1.84 2816 |   -0.61 2127 |  -19.41 2573 |  Gardner-Webb
2694  Noemi Arvai               =  -2.46      176  |   -1.28 2544 |   -1.18 2573 |  -24.95 2746 |  Long Beach St.
2695  Eryn McKinzie             =  -2.46      125  |   -0.28 1712 |   -2.18 2902 |  -40.93 2940 |  Southeastern La.
2696  Ella Meabon               =  -2.46      215  |   -1.70 2783 |   -0.76 2271 |  -10.59 2123 |  Colgate
2697  Kaitlyn Adams             =  -2.47      183  |   -1.47 2676 |   -1.00 2457 |  -35.78 2910 |  Texas Southern
2698  Addison Melton            =  -2.47      226  |   +0.40 1114 |   -2.87 2954 |  -15.02 2347 |  Tennessee St.
2699  Skyla Mastronardi         =  -2.48      114  |   -1.34 2593 |   -1.13 2543 |  -14.75 2337 |  William & Mary
2700  Sydney Piekny             =  -2.48      166  |   -0.62 2047 |   -1.86 2827 |  -15.99 2410 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kendal Robinson           =  -2.49      145  |   -1.39 2627 |   -1.10 2525 |  -12.15 2211 |  Wichita St.
2702  Kaylee Ward               =  -2.49      147  |   -0.58 2000 |   -1.91 2835 |  -27.24 2794 |  Oral Roberts
2703  Tahjae Hawes              =  -2.49      141  |   -0.89 2279 |   -1.60 2755 |  -13.28 2268 |  Bethune-Cookman
2704  Madison Johnson           =  -2.50      146  |   -2.48 2924 |   -0.02 1519 |  -21.26 2634 |  CSU Bakersfield
2705  Layke Fields              =  -2.50       94  |   -2.27 2896 |   -0.23 1759 |  -24.13 2725 |  Mercyhurst
2706  Tyla Heard                =  -2.51      242  |   -1.28 2543 |   -1.24 2603 |  -18.67 2540 |  Akron
2707  Katarina Veljovic         =  -2.51      174  |   -1.42 2649 |   -1.09 2521 |  -29.13 2825 |  Niagara
2708  Tanavia Turpin            =  -2.52      217  |   -1.91 2830 |   -0.60 2120 |  -16.54 2428 |  New Haven
2709  Nandinkhusel Nyamjav      =  -2.52      230  |   -0.74 2162 |   -1.77 2811 |  -17.40 2475 |  Tennessee St.
2710  Morgan Boyd               =  -2.52      120  |   -0.47 1881 |   -2.05 2864 |  -28.18 2810 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Olivia Smith              =  -2.52      267  |   -0.47 1893 |   -2.05 2863 |  -20.31 2607 |  UT Martin
2712  Ashari Cassell            =  -2.53       99  |   -0.50 1923 |   -2.03 2859 |  -22.99 2690 |  Cal St. Fullerton
2713  Missy Nuku                =  -2.54      157  |   -2.60 2932 |   +0.06 1451 |  -19.38 2572 |  Sacred Heart
2714  Nyodie Guerard            =  -2.54      174  |   -2.24 2887 |   -0.30 1844 |  -25.95 2774 |  Mount St. Mary's
2715  Kaelyn Flowers            =  -2.55      180  |   -0.85 2251 |   -1.69 2783 |  -16.63 2431 |  Kennesaw St.
2716  Aaliyah Youngblood        =  -2.56      265  |   -0.57 1976 |   -1.99 2854 |   -1.30 1498 |  Indiana St.
2717  Mia Jordan                =  -2.56      134  |   -1.56 2722 |   -1.00 2456 |  -16.52 2426 |  Fla. Atlantic
2718  Abby Price                =  -2.56      130  |   -1.37 2613 |   -1.19 2578 |  -20.33 2610 |  Maine
2719  Demya Porter              =  -2.57      141  |   -1.42 2647 |   -1.14 2551 |  -32.79 2886 |  Southern U.
2720  Nalah Smith               =  -2.57      149  |   -2.20 2880 |   -0.37 1920 |  -17.46 2479 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Dalayja Hurt-Floyd        =  -2.57      136  |   -1.59 2737 |   -0.99 2441 |  -40.16 2935 |  Southern U.
2722  Dylan Swindle             =  -2.58      159  |   -0.11 1571 |   -2.47 2935 |  -16.36 2423 |  Cal St. Fullerton
2723  Mihjae Hayes              =  -2.59      225  |   -1.89 2825 |   -0.70 2215 |  -30.08 2845 |  Morgan St.
2724  Tocarra Johnson           =  -2.59       84  |   -1.84 2812 |   -0.76 2262 |  -22.50 2672 |  Winthrop
2725  Talia Harris              =  -2.60      180  |   -1.74 2793 |   -0.85 2339 |  -14.23 2309 |  Kent St.
2726  Taylor Donaldson          =  -2.60      187  |   -1.24 2523 |   -1.36 2658 |  -17.47 2480 |  Wyoming
2727  Peyton Wohlford           =  -2.60      108  |   -1.68 2777 |   -0.92 2385 |  -22.02 2653 |  Wyoming
2728  Mariah Hardy              =  -2.60      131  |   -1.66 2767 |   -0.94 2399 |  -12.67 2236 |  Bucknell
2729  Laura Vera Ramirez        =  -2.60      219  |   -1.53 2710 |   -1.07 2513 |  -14.74 2335 |  New Haven
2730  Stella Allison            =  -2.60      198  |   -1.63 2752 |   -0.97 2430 |  -25.36 2753 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Myla Benton               =  -2.60      105  |   -1.47 2670 |   -1.14 2548 |  -13.26 2265 |  Temple
2732  Hedda Hakanson            =  -2.61      110  |   -1.89 2828 |   -0.71 2222 |  -13.63 2283 |  UMass Lowell
2733  Amy Pateman               =  -2.61       85  |   -1.05 2397 |   -1.56 2738 |  -29.33 2827 |  UC Riverside
2734  Elena Bertrand            =  -2.62      110  |   -1.33 2581 |   -1.29 2634 |  -23.48 2705 |  Lipscomb
2735  JADORE.HAYES.HAYES        =  -2.62      131  |   -1.09 2430 |   -1.53 2729 |  -19.02 2556 |  South Carolina St.
2736  Dessirae Ulmer            =  -2.63       77  |   -0.77 2178 |   -1.86 2829 |  -41.11 2941 |  Cal Poly
2737  Kenadi Banks              =  -2.63       96  |   -1.13 2455 |   -1.50 2719 |  -40.78 2938 |  N.C. Central
2738  Cristen Carter            =  -2.65      178  |   -2.31 2901 |   -0.34 1888 |  -21.88 2650 |  Penn St.
2739  Safiyah Sugapong          =  -2.65       85  |   -1.47 2678 |   -1.18 2574 |  -30.26 2852 |  Denver
2740  Ruzgar Christina Boyle    =  -2.66       84  |   -1.54 2716 |   -1.11 2533 |  -22.14 2657 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Mariam Alowonle           =  -2.66       92  |   -2.07 2856 |   -0.59 2111 |  -33.02 2888 |  Grambling
2742  Kati Ollilainen           =  -2.66      243  |   -2.02 2848 |   -0.64 2158 |  -14.60 2327 |  Wyoming
2743  Tyler Jones               =  -2.66      172  |   -1.22 2513 |   -1.44 2695 |  -25.39 2754 |  UT Martin
2744  Tove Caesar               =  -2.66      139  |   -1.27 2537 |   -1.39 2677 |  -32.98 2887 |  Houston Christian
2745  Saoirse Smart             =  -2.67       87  |   -1.61 2740 |   -1.06 2500 |  -30.85 2862 |  Presbyterian
2746  Marley Jeffers            =  -2.68      200  |   -2.52 2926 |   -0.17 1697 |  -28.51 2813 |  UMES
2747  Ava Black                 =  -2.69      245  |   -1.26 2532 |   -1.43 2692 |  -17.51 2482 |  Penn St.
2748  Heidi Smith               =  -2.69      281  |   -1.57 2725 |   -1.12 2537 |  -17.32 2468 |  Morehead St.
2749  Leah Bullard              =  -2.69       80  |   -1.34 2591 |   -1.35 2657 |  -33.03 2890 |  Northern Ariz.
2750  Deniya Thornton           =  -2.70      157  |   -1.85 2817 |   -0.84 2328 |  -37.59 2926 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Eli Clark                 =  -2.71      225  |   -1.33 2587 |   -1.37 2671 |  -19.23 2564 |  Le Moyne
2752  Kate Allard               =  -2.71      220  |   -0.68 2096 |   -2.03 2860 |   -9.65 2086 |  Boston U.
2753  Julia Webster             =  -2.71      156  |   -1.43 2653 |   -1.28 2630 |  -24.68 2739 |  Stonehill
2754  Teniesha Clarke           =  -2.72      152  |   -0.64 2056 |   -2.08 2875 |  -23.00 2691 |  Akron
2755  Jada Bates                =  -2.73      211  |   -1.38 2619 |   -1.35 2656 |  -18.93 2554 |  N.C. A&T
2756  Dejah Morris              =  -2.73      113  |   -1.49 2689 |   -1.24 2601 |  -41.60 2945 |  Texas Southern
2757  Carlotta Cocuzza          =  -2.73      110  |   -1.23 2518 |   -1.50 2718 |  -26.04 2776 |  CSUN
2758  Jakyra Jackson            =  -2.73      208  |   -0.97 2335 |   -1.76 2805 |  -24.21 2729 |  Ark.-Pine Bluff
2759  Amaya Shaw                =  -2.74      128  |   -1.39 2630 |   -1.34 2653 |  -23.99 2718 |  UNC Asheville
2760  Jawelle Daquin            =  -2.74      122  |   -2.02 2849 |   -0.72 2230 |  -36.80 2918 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Keanna Coburn             =  -2.74      107  |   -1.50 2696 |   -1.25 2607 |  -33.09 2891 |  Mississippi Val.
2762  Nikki Stanic              =  -2.75       89  |   -1.42 2650 |   -1.32 2642 |  -37.07 2919 |  Houston Christian
2763  Erin Henry                =  -2.75      173  |   -1.65 2760 |   -1.10 2526 |  -18.30 2522 |  ULM
2764  Iriona Gravley            =  -2.75      126  |   -1.58 2732 |   -1.17 2564 |  -33.29 2892 |  FDU
2765  Jayden Terry              =  -2.76      183  |   -0.58 1997 |   -2.18 2901 |  -24.63 2736 |  Wright St.
2766  Karmen McDuffie           =  -2.76       80  |   -1.05 2402 |   -1.71 2789 |  -39.58 2933 |  Mount St. Mary's
2767  Mia Smith                 =  -2.76      107  |   -0.53 1949 |   -2.24 2909 |  -30.28 2853 |  Lipscomb
2768  Olivia Borsutzki          =  -2.77      217  |   -2.31 2900 |   -0.46 2004 |  -23.61 2707 |  Merrimack
2769  Candela Garcia-Escribano  =  -2.78      265  |   -2.80 2943 |   +0.02 1482 |  -19.51 2578 |  Stetson
2770  Rylan Buschell            =  -2.79      166  |   -2.15 2867 |   -0.63 2149 |  -34.30 2898 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Aliza Murray              =  -2.80      149  |   -2.32 2905 |   -0.48 2019 |  -29.63 2833 |  UMES
2772  Erica Hall                =  -2.80      213  |   -1.20 2498 |   -1.59 2751 |  -16.87 2445 |  Mercyhurst
2773  Lihi Azouri               =  -2.80      154  |   -0.74 2152 |   -2.06 2867 |  -17.75 2500 |  Saint Mary's (CA)
2774  Kaliya Perry              =  -2.80      195  |   -1.52 2706 |   -1.28 2626 |  -27.75 2805 |  UMES
2775  Lily Deng Lual            =  -2.81       92  |   -2.17 2872 |   -0.64 2159 |  -41.30 2942 |  Niagara
2776  Mya Mayberry              =  -2.81       93  |   -0.84 2244 |   -1.97 2847 |  -20.55 2615 |  North Florida
2777  Gabby Sweeney             =  -2.82      169  |   -2.27 2897 |   -0.55 2086 |  -14.81 2341 |  Rider
2778  Paris Locke               =  -2.83      200  |   -1.58 2733 |   -1.25 2608 |  -20.19 2601 |  N.C. A&T
2779  LeAire Nicks              =  -2.84      125  |   -2.16 2871 |   -0.67 2186 |  -25.74 2765 |  Norfolk St.
2780  Konstantina Mantziori     =  -2.84      189  |   -1.48 2683 |   -1.36 2662 |  -18.53 2535 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Maria Kealy               =  -2.84      149  |   -0.81 2217 |   -2.03 2861 |  -17.20 2459 |  Quinnipiac
2782  Alexis Swillis            =  -2.85      200  |   -1.81 2806 |   -1.05 2490 |  -17.39 2472 |  Nevada
2783  Nina Višnjevac            =  -2.86      149  |   -0.22 1661 |   -2.64 2946 |  -18.84 2551 |  American
2784  Madison Bush-Lewis        =  -2.86      158  |   -2.74 2940 |   -0.13 1659 |  -17.70 2496 |  Winthrop
2785  Chloe Sisco               =  -2.87      120  |   -1.66 2765 |   -1.20 2582 |  -26.83 2786 |  Chicago St.
2786  Laura Ring                =  -2.87      183  |   -0.59 2014 |   -2.28 2918 |  -12.97 2248 |  Manhattan
2787  Praise Matthews           =  -2.88      108  |   -2.64 2936 |   -0.24 1767 |  -28.99 2823 |  Le Moyne
2788  Olivia Hilliard           =  -2.89      126  |   -1.40 2634 |   -1.50 2716 |  -19.92 2595 |  East Carolina
2789  Jailynn Clayton           =  -2.89      216  |   -1.87 2822 |   -1.03 2478 |  -25.76 2766 |  UMES
2790  Kayten Donley             =  -2.89      302  |   -0.76 2172 |   -2.14 2892 |  -21.81 2646 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Valentina Vrcan           =  -2.90      207  |   -1.26 2530 |   -1.64 2765 |  -13.30 2269 |  Central Conn. St.
2792  CC Quigley                =  -2.90       81  |   -2.23 2884 |   -0.67 2179 |  -30.56 2857 |  Lipscomb
2793  TRINITY.BUTLER            =  -2.91      141  |   -1.34 2592 |   -1.57 2741 |  -17.07 2451 |  South Carolina St.
2794  Jayla Koser               =  -2.93      161  |   -1.29 2555 |   -1.64 2768 |  -29.69 2834 |  Mount St. Mary's
2795  Mikayla Taborn            =  -2.94      130  |   -1.96 2836 |   -0.99 2442 |  -22.92 2686 |  Campbell
2796  Jah'Nae Stevens           =  -2.94       94  |   -1.13 2457 |   -1.81 2818 |  -25.62 2761 |  Central Conn. St.
2797  Makylah Moore             =  -2.95      230  |   -0.90 2286 |   -2.04 2862 |  -25.53 2760 |  UMES
2798  Blessing Teamer           =  -2.95      105  |   -2.02 2847 |   -0.93 2391 |  -27.75 2806 |  Little Rock
2799  Ahmani Klabunde           =  -2.96      166  |   -0.79 2200 |   -2.16 2895 |  -18.16 2515 |  Queens (NC)
2800  Emerson Thompson          =  -2.97      215  |   -1.12 2447 |   -1.85 2825 |  -18.70 2543 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Solene Jackson            =  -2.99      119  |   -2.37 2912 |   -0.61 2129 |  -22.24 2664 |  Jacksonville St.
2802  Keona McGee               =  -2.99      231  |   -0.89 2275 |   -2.10 2881 |  -22.03 2654 |  Chicago St.
2803  Mireia Jurado             =  -2.99      207  |   -1.09 2429 |   -1.90 2834 |  -15.02 2346 |  Loyola Chicago
2804  Zoe Newland               =  -3.00      250  |   -1.02 2374 |   -1.98 2850 |  -22.61 2676 |  Southeast Mo. St.
2805  Danaeja Romero- Ah Sam    =  -3.00      191  |   -1.65 2762 |   -1.34 2654 |  -23.47 2704 |  Georgia St.
2806  Hana Abdel Aal            =  -3.01      144  |   -1.41 2644 |   -1.59 2750 |  -34.32 2899 |  Bellarmine
2807  CHASE.THOMAS              =  -3.02      279  |   -2.05 2855 |   -0.96 2420 |  -12.36 2219 |  South Carolina St.
2808  Phoena Dadson             =  -3.02      106  |   -1.75 2796 |   -1.27 2621 |  -35.48 2908 |  Stonehill
2809  Jasmine Felton            =  -3.02      334  |   -0.95 2323 |   -2.07 2871 |  -15.19 2356 |  Campbell
2810  Jada Landers              =  -3.04      169  |   -2.18 2877 |   -0.86 2343 |  -35.44 2906 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Favour Anyaele            =  -3.04      181  |   -2.54 2928 |   -0.50 2040 |  -23.15 2695 |  Stetson
2812  Kalise Hill               =  -3.04      216  |   -1.03 2389 |   -2.01 2856 |  -27.52 2799 |  UMES
2813  Sydney Postell            =  -3.04       81  |   -1.32 2575 |   -1.72 2794 |  -39.14 2931 |  Le Moyne
2814  Sara Basaran              =  -3.06      194  |   -1.32 2576 |   -1.74 2798 |  -28.93 2820 |  Northern Ky.
2815  Chloe Gannon              =  -3.06      142  |   -1.48 2679 |   -1.58 2748 |  -26.69 2784 |  Southern Ind.
2816  Laia Monclova             =  -3.06      209  |   -1.38 2624 |   -1.68 2778 |  -22.86 2683 |  Denver
2817  Kailyn Berry              =  -3.06      144  |   -0.86 2258 |   -2.20 2906 |  -29.98 2841 |  Long Beach St.
2818  Alecia Doyle              =  -3.08      155  |   -2.23 2883 |   -0.85 2336 |  -15.28 2361 |  NIU
2819  Ebere Egbirika            =  -3.08      138  |   -1.43 2654 |   -1.65 2771 |  -31.09 2866 |  Saint Peter's
2820  Taryn Thompson            =  -3.09      133  |   -2.21 2882 |   -0.89 2366 |  -23.91 2715 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Victoria Baker            =  -3.09      206  |   -1.31 2569 |   -1.79 2815 |  -23.24 2697 |  Denver
2822  Lauren Nelson             =  -3.10      125  |   -1.39 2632 |   -1.70 2787 |  -35.49 2909 |  Alcorn
2823  Payton Futch              =  -3.10      145  |   -2.04 2852 |   -1.06 2496 |  -22.47 2671 |  Little Rock
2824  Delaney Cooper            =  -3.10      121  |   -1.94 2834 |   -1.16 2557 |  -32.67 2883 |  Coppin St.
2825  Gabrielle Edo             =  -3.11      163  |   -1.58 2734 |   -1.53 2725 |  -37.31 2923 |  LSU New Orleans
2826  Izabella Asp              =  -3.11      129  |   -1.13 2449 |   -1.98 2853 |  -16.23 2419 |  UMass Lowell
2827  Jadaya Branch             =  -3.12      189  |   -0.90 2281 |   -2.22 2907 |  -34.45 2901 |  LSU New Orleans
2828  Hannah Fields             =  -3.12      175  |   -2.60 2934 |   -0.52 2066 |  -30.67 2860 |  Houston Christian
2829  Grace Lanier              =  -3.13      237  |   -1.55 2718 |   -1.58 2747 |  -20.23 2603 |  Georgia St.
2830  Laila Hankerson           =  -3.14      152  |   -2.25 2888 |   -0.90 2371 |  -17.62 2494 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Agatha Agba               =  -3.17      127  |   -1.60 2738 |   -1.57 2742 |  -33.02 2889 |  Wagner
2832  Makayla Legette           =  -3.18      219  |   -1.65 2763 |   -1.53 2730 |  -18.39 2525 |  Gardner-Webb
2833  Avery Kelley              =  -3.19      285  |   -1.10 2435 |   -2.09 2877 |  -21.03 2632 |  Evansville
2834  Somah Kamara              =  -3.20      282  |   -0.71 2132 |   -2.49 2938 |  -17.65 2495 |  Tennessee St.
2835  Lamaria Estridge          =  -3.20      192  |   -0.65 2072 |   -2.55 2943 |  -24.12 2724 |  Saint Peter's
2836  Raven LeXander            =  -3.20      149  |   -2.46 2921 |   -0.75 2255 |  -24.58 2735 |  Stetson
2837  Kennedy Coles             =  -3.22      148  |   -1.29 2558 |   -1.93 2837 |  -30.89 2865 |  Niagara
2838  Avari Berry               =  -3.22      247  |   -1.32 2579 |   -1.90 2833 |  -22.57 2674 |  McNeese
2839  Nicole Willardson         =  -3.23      116  |   -1.47 2671 |   -1.77 2807 |  -17.52 2484 |  Weber St.
2840  Joy Osigwe                =  -3.24      117  |   -1.06 2404 |   -2.18 2900 |  -24.98 2747 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Jaida Cameron             =  -3.24      141  |   -1.52 2707 |   -1.71 2790 |  -30.66 2858 |  UMES
2842  Madison Holden            =  -3.24      244  |   -0.85 2248 |   -2.39 2928 |  -16.96 2447 |  Grambling
2843  Lucia Chico Fernandez     =  -3.27       84  |   -1.29 2556 |   -1.98 2852 |  -42.31 2950 |  Long Beach St.
2844  Sophia Ross               =  -3.27       92  |   -1.86 2821 |   -1.40 2683 |  -29.57 2830 |  UNC Asheville
2845  Summer Davis              =  -3.27      225  |   -2.05 2854 |   -1.22 2595 |  -30.19 2849 |  Central Mich.
2846  Camryn Golston            =  -3.28      191  |   -0.21 1652 |   -3.07 2961 |  -15.51 2372 |  South Alabama
2847  LaNicia Parker            =  -3.29      211  |   -2.11 2859 |   -1.18 2572 |  -19.61 2581 |  UNC Asheville
2848  Indiya Bowen              =  -3.31      248  |   -1.59 2735 |   -1.72 2793 |  -23.24 2698 |  Ark.-Pine Bluff
2849  Dasia Hyams               =  -3.32      197  |   -1.57 2727 |   -1.75 2799 |  -30.19 2850 |  Houston Christian
2850  Julieta Ceja              =  -3.32      260  |   -2.42 2916 |   -0.90 2373 |  -13.72 2287 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Krystal Haddock           =  -3.32      192  |   -2.26 2894 |   -1.06 2499 |  -23.51 2706 |  Presbyterian
2852  Sydney Huskey             =  -3.33       83  |   -1.58 2731 |   -1.75 2801 |  -41.41 2944 |  LIU
2853  Jordan Brooks             =  -3.33      150  |   -1.84 2815 |   -1.49 2715 |  -24.12 2723 |  Gardner-Webb
2854  Clara Glad                =  -3.34      265  |   -2.20 2879 |   -1.14 2549 |  -21.27 2635 |  Eastern Ill.
2855  Kristen Kelly             =  -3.34      254  |   -2.44 2919 |   -0.90 2369 |  -22.86 2684 |  Merrimack
2856  Reese Roggenburk          =  -3.35      193  |   -1.88 2824 |   -1.48 2710 |  -25.35 2752 |  Stonehill
2857  Marina Artero             =  -3.36      271  |   -1.99 2841 |   -1.36 2667 |  -22.02 2652 |  Evansville
2858  Neta Mayshar              =  -3.37      111  |   -1.67 2768 |   -1.70 2785 |  -18.80 2548 |  Vermont
2859  ADENA.WEBSTER             =  -3.37      268  |   -1.65 2761 |   -1.72 2791 |  -15.51 2373 |  South Carolina St.
2860  Annarose Tyre             =  -3.37      289  |   -0.60 2016 |   -2.78 2950 |  -17.58 2487 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Vanessa Wimberly          =  -3.38      222  |   -1.67 2773 |   -1.71 2788 |  -22.44 2670 |  Alabama A&M
2862  Tajenae Gooden            =  -3.39      238  |   -0.50 1925 |   -2.89 2957 |  -34.61 2902 |  LSU New Orleans
2863  Taziya Harris             =  -3.40      140  |   -1.13 2452 |   -2.27 2917 |  -28.66 2816 |  Alabama A&M
2864  Gaia Castelli             =  -3.41      169  |   -1.08 2423 |   -2.33 2923 |  -32.12 2879 |  Northern Ky.
2865  Breana Delaney            =  -3.42      187  |   -1.49 2691 |   -1.93 2838 |  -26.61 2782 |  Stonehill
2866  Lenora Nkangwen           =  -3.42       98  |   -1.77 2798 |   -1.65 2772 |  -39.51 2932 |  Mount St. Mary's
2867  Amanda Baumgarte          =  -3.42      246  |   -1.66 2766 |   -1.76 2804 |  -12.27 2216 |  Manhattan
2868  Shania Nichols            =  -3.43      181  |   -1.45 2665 |   -1.97 2848 |  -18.72 2545 |  Kennesaw St.
2869  Natalie Huff              =  -3.43      158  |   -0.27 1706 |   -3.16 2962 |  -37.90 2928 |  Southeastern La.
2870  Ja'la Douglas             =  -3.44      191  |   -1.18 2489 |   -2.26 2915 |  -28.99 2822 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  DeAvion Wilson            =  -3.45      254  |   -1.03 2379 |   -2.42 2929 |  -34.38 2900 |  Texas Southern
2872  Iva Cholakoska            =  -3.45      200  |   -2.23 2885 |   -1.22 2591 |  -27.72 2804 |  Charleston So.
2873  Jade Campbell             =  -3.47      130  |   -1.95 2835 |   -1.52 2724 |  -36.71 2917 |  Niagara
2874  Nicora Patrick            =  -3.48      125  |   -2.01 2846 |   -1.46 2706 |  -22.23 2662 |  Central Conn. St.
2875  Yar Manyiel               =  -3.48      112  |   -2.45 2920 |   -1.03 2474 |  -33.95 2896 |  Southeast Mo. St.
2876  Maddy Tauro               =  -3.50       85  |   -2.33 2906 |   -1.17 2565 |  -45.61 2957 |  Cal Poly
2877  Leigha Acoff              =  -3.52      126  |   -1.70 2782 |   -1.82 2820 |  -37.19 2920 |  Bellarmine
2878  Nahia Esnaola             =  -3.52      132  |   -1.83 2811 |   -1.68 2782 |  -34.24 2897 |  Wagner
2879  Dzenifera Rieksta         =  -3.52      147  |   -2.14 2866 |   -1.38 2674 |  -35.02 2904 |  Northern Ky.
2880  Anaja Hall                =  -3.54       93  |   -2.20 2881 |   -1.33 2646 |  -55.96 2966 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Asia Keels                =  -3.54      171  |   -2.31 2902 |   -1.23 2597 |  -23.97 2717 |  Norfolk St.
2882  Sarah Hurley              =  -3.56      171  |   -0.72 2138 |   -2.84 2953 |  -15.84 2397 |  Cleveland St.
2883  Cadence Johnson           =  -3.56      119  |   -1.73 2789 |   -1.83 2822 |  -24.67 2738 |  UAlbany
2884  Dacarra Ward              =  -3.60      231  |   -1.47 2677 |   -2.13 2887 |  -25.32 2751 |  Southeast Mo. St.
2885  Lillian Merow             =  -3.61       90  |   -0.81 2219 |   -2.79 2951 |  -50.94 2963 |  Southeastern La.
2886  Rylee Sagester            =  -3.63      193  |   -0.97 2337 |   -2.65 2947 |  -27.15 2792 |  Wright St.
2887  Sophia Priestley          =  -3.63      154  |   -2.35 2909 |   -1.28 2625 |  -31.94 2876 |  Wagner
2888  Skylah Kemp               =  -3.63      197  |   -1.44 2660 |   -2.19 2904 |  -30.03 2843 |  Delaware St.
2889  Marianah Achol            =  -3.65      178  |   -2.48 2923 |   -1.17 2566 |  -42.58 2952 |  Texas Southern
2890  Abigail Shoff             =  -3.66      228  |   -1.71 2786 |   -1.95 2844 |  -17.01 2448 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Shaniyah McCarthy         =  -3.66      127  |   -1.17 2478 |   -2.50 2941 |  -32.79 2885 |  Florida A&M
2892  Mazzy O'Brien             =  -3.67      161  |   -2.82 2946 |   -0.85 2332 |  -27.04 2790 |  Chicago St.
2893  Sophie Locatelli          =  -3.68      286  |   -3.06 2954 |   -0.62 2137 |  -19.72 2585 |  Stetson
2894  Bailey Burns              =  -3.69      156  |   -2.76 2941 |   -0.92 2389 |  -44.29 2956 |  Texas Southern
2895  Chloe Crawford            =  -3.70      134  |   -2.13 2861 |   -1.57 2744 |  -38.38 2929 |  N.C. Central
2896  Keelie Kronberger         =  -3.73      214  |   -1.43 2652 |   -2.30 2921 |  -25.70 2764 |  Oral Roberts
2897  Zainab Olalekan           =  -3.74      128  |   -1.67 2769 |   -2.07 2868 |  -17.08 2453 |  UTEP
2898  Katie Leonard             =  -3.74      168  |   -1.37 2614 |   -2.37 2927 |  -20.85 2621 |  Cornell
2899  Corynne Hauser            =  -3.75      156  |   -1.13 2454 |   -2.62 2945 |  -18.70 2544 |  Kent St.
2900  Jamie Kent                =  -3.76      249  |   -1.56 2721 |   -2.20 2905 |  -23.78 2712 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Mackenzie Joseph          =  -3.77      102  |   -2.82 2947 |   -0.94 2408 |  -47.03 2959 |  LSU New Orleans
2902  Aunyai' Deere             =  -3.77      203  |   -1.64 2757 |   -2.13 2890 |  -24.85 2743 |  Chicago St.
2903  Molly Masingale           =  -3.78      270  |   -2.17 2873 |   -1.61 2759 |  -15.56 2376 |  Wofford
2904  Triniti Ralston           =  -3.79      137  |   -2.39 2913 |   -1.40 2681 |  -37.19 2921 |  Bellarmine
2905  Jayden Scott              =  -3.81      280  |   -1.46 2668 |   -2.35 2926 |  -22.32 2667 |  Evansville
2906  Natalie Barnes            =  -3.82      158  |   -1.70 2785 |   -2.11 2882 |  -26.82 2785 |  Samford
2907  Michaela Bogans           =  -3.84      213  |   -3.23 2959 |   -0.62 2134 |  -39.63 2934 |  Texas Southern
2908  Sierra Chambers           =  -3.85      248  |   -1.71 2787 |   -2.13 2891 |  -17.28 2465 |  Nevada
2909  Maya McCorkle             =  -3.85      190  |   -2.55 2929 |   -1.30 2638 |  -31.15 2867 |  Delaware St.
2910  Nihoa Dunn                =  -3.90      224  |   -1.40 2637 |   -2.50 2942 |  -19.75 2587 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Zaria Hurston             =  -3.91      177  |   -2.36 2911 |   -1.54 2734 |  -41.91 2947 |  Southern U.
2912  Eva Andrews               =  -3.93      165  |   -1.82 2808 |   -2.12 2883 |  -30.13 2847 |  Mount St. Mary's
2913  Zara Sestan               =  -3.97      289  |   -2.82 2945 |   -1.15 2553 |  -22.85 2681 |  Charleston So.
2914  Joi Williams              =  -3.98      226  |   -3.17 2958 |   -0.82 2311 |  -25.51 2758 |  Merrimack
2915  Jillian Dingler           =  -3.99      272  |   -2.88 2950 |   -1.11 2532 |  -15.46 2369 |  Central Conn. St.
2916  Bryana Block              =  -4.01      260  |   -2.90 2951 |   -1.11 2531 |  -27.03 2789 |  Mississippi Val.
2917  Jazlyn Johnson            =  -4.05       84  |   -1.80 2805 |   -2.25 2911 |  -50.13 2962 |  Alcorn
2918  Janai Jordan              =  -4.05      217  |   -2.28 2898 |   -1.77 2810 |  -22.51 2673 |  West Florida
2919  Ixana Winters             =  -4.07      260  |   -1.90 2829 |   -2.18 2899 |  -26.88 2787 |  Mississippi Val.
2920  Gianna Ericksen           =  -4.09      159  |   -2.36 2910 |   -1.72 2795 |  -43.85 2954 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Chrishunti Walker         =  -4.10       88  |   -2.16 2869 |   -1.94 2843 |  -49.29 2961 |  Alcorn
2922  Alyssa Febres             =  -4.11      195  |   -1.98 2839 |   -2.13 2886 |  -25.64 2762 |  Presbyterian
2923  Valentina Saric           =  -4.15      174  |   -2.71 2939 |   -1.44 2696 |  -30.85 2863 |  Mount St. Mary's
2924  Jayla Cornelius           =  -4.15      211  |   -2.14 2864 |   -2.02 2857 |  -41.83 2946 |  Texas Southern
2925  Shiriah Harris            =  -4.17      138  |   -2.32 2904 |   -1.85 2826 |  -27.43 2798 |  Gardner-Webb
2926  Becca Milon               =  -4.19      172  |   -1.75 2795 |   -2.45 2932 |  -29.74 2835 |  Northwestern St.
2927  Niah Rhodes               =  -4.21      203  |   -0.36 1770 |   -3.86 2964 |  -26.06 2777 |  Florida A&M
2928  Alivia Landy              =  -4.22      166  |   -3.28 2960 |   -0.94 2406 |  -32.32 2881 |  Wagner
2929  Alisha Nunley             =  -4.28      174  |   -3.09 2956 |   -1.19 2577 |  -42.50 2951 |  Southern U.
2930  Genesis Schneeberg        =  -4.32      214  |   -2.16 2870 |   -2.16 2894 |  -23.17 2696 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jailenn Green             =  -4.32      178  |   -2.14 2865 |   -2.18 2898 |  -37.53 2925 |  Central Mich.
2932  Kara Bartels              =  -4.32      163  |   -3.07 2955 |   -1.25 2609 |  -38.90 2930 |  Central Mich.
2933  Kayla Lindsey             =  -4.32      172  |   -3.32 2962 |   -1.00 2455 |  -24.84 2742 |  ULM
2934  Coumba Keita              =  -4.36      129  |   -3.48 2963 |   -0.88 2355 |  -42.03 2948 |  Bellarmine
2935  Skye Pepp                 =  -4.38      217  |   -1.94 2832 |   -2.45 2931 |  -30.53 2856 |  Delaware St.
2936  Kayce Hyman               =  -4.40      161  |   -2.34 2907 |   -2.06 2865 |  -37.61 2927 |  Bellarmine
2937  Destinie Gordon           =  -4.42      219  |   -1.37 2615 |   -3.05 2960 |  -37.45 2924 |  LSU New Orleans
2938  Jalyn Moore               =  -4.42      244  |   -2.09 2857 |   -2.33 2924 |  -29.07 2824 |  Niagara
2939  Kaiden Kreinhagen         =  -4.43      291  |   -2.25 2890 |   -2.17 2897 |  -23.03 2693 |  Evansville
2940  Bray'ana Miles            =  -4.49      285  |   -2.52 2927 |   -1.98 2849 |  -27.68 2803 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kenya Ramsey              =  -4.68       98  |   -2.60 2933 |   -2.08 2874 |  -55.39 2965 |  Morgan St.
2942  Violeta Rojas             =  -4.73      182  |   -2.66 2938 |   -2.07 2870 |  -36.04 2912 |  Niagara
2943  Maja Dilen                =  -4.74      115  |   -2.41 2914 |   -2.32 2922 |  -42.14 2949 |  Wright St.
2944  Sami Mancini              =  -4.76      193  |   -2.26 2895 |   -2.49 2940 |  -33.42 2893 |  Utah St.
2945  Lauren Cummings           =  -4.78      188  |   -2.65 2937 |   -2.12 2884 |  -33.60 2895 |  Charleston So.
2946  Courtney Swider           =  -4.80      175  |   -2.34 2908 |   -2.46 2933 |  -25.80 2768 |  Wofford
2947  Alana Powell              =  -4.84      198  |   -2.18 2875 |   -2.67 2948 |  -31.52 2871 |  Mount St. Mary's
2948  Sophia Edwin              =  -4.86      237  |   -2.25 2891 |   -2.61 2944 |  -37.30 2922 |  LSU New Orleans
2949  Sierra Patricio           =  -4.87      222  |   -2.85 2949 |   -2.02 2858 |  -30.22 2851 |  Saint Peter's
2950  Noelle Hubert             =  -4.88      188  |   -2.62 2935 |   -2.26 2912 |  -35.83 2911 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Micah Cooper              =  -4.90      153  |   -0.68 2100 |   -4.22 2966 |  -47.10 2960 |  Southeastern La.
2952  Jada Morgan               =  -4.94      116  |   -2.77 2942 |   -2.17 2896 |  -46.06 2958 |  Alcorn
2953  Sofia Ekh                 =  -4.95      284  |   -2.47 2922 |   -2.48 2937 |  -25.66 2763 |  Charleston So.
2954  Saray White               =  -4.97      124  |   -1.34 2588 |   -3.63 2963 |  -36.19 2913 |  CSUN
2955  Mia Carter                =  -5.16      193  |   -2.91 2952 |   -2.24 2910 |  -30.14 2848 |  Chicago St.
2956  Joyce Mulumba             =  -5.17      147  |   -2.83 2948 |   -2.33 2925 |  -40.83 2939 |  Mississippi Val.
2957  Victoria Morris           =  -5.19      314  |   -2.96 2953 |   -2.22 2908 |  -30.03 2842 |  N.C. Central
2958  Shrouq Amer               =  -5.20      265  |   -2.28 2899 |   -2.91 2958 |  -32.02 2877 |  N.C. Central
2959  Sydnei Marshall           =  -5.29      271  |   -2.26 2893 |   -3.03 2959 |  -30.09 2846 |  Mississippi Val.
2960  Rhian Comery              =  -5.45      216  |   -1.45 2666 |   -4.00 2965 |  -41.40 2943 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 02
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Marisa Gant               =  -5.51      216  |   -2.80 2944 |   -2.70 2949 |  -30.67 2859 |  Chicago St.
2962  Eboni Clay                =  -5.53      244  |   -3.90 2966 |   -1.63 2761 |  -35.34 2905 |  N.C. Central
2963  Chardae Rumph             =  -5.97      120  |   -3.10 2957 |   -2.87 2955 |  -54.79 2964 |  Morgan St.
2964  Grace Strickland          =  -5.97      223  |   -3.71 2965 |   -2.26 2913 |  -44.15 2955 |  Texas Southern
2965  Jisca Bila                =  -6.11      189  |   -3.31 2961 |   -2.81 2952 |  -40.38 2937 |  Niagara
2966  Lana Beslic               =  -6.46      178  |   -3.58 2964 |   -2.88 2956 |  -40.19 2936 |  Wagner
```
