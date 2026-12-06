# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-05. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 05 Saturday, 1538 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 76+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.1 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.37      351  |   +5.44    3 |   +3.93    4 |  +51.22    3 |  LSU
   2  JuJu Watkins              =  +8.77      287  |   +4.45   13 |   +4.32    1 |  +35.25   67 |  Southern California
   3  Ajsa Sivka                =  +8.47      228  |   +4.39   15 |   +4.08    3 |  +50.07    5 |  Kentucky
   4  Dallas Loughridge         =  +8.30      288  |   +5.64    1 |   +2.65   45 |  +42.58   20 |  Michigan
   5  Breya Cunningham          =  +7.88      223  |   +5.55    2 |   +2.33   79 |  +45.27   13 |  Texas
   6  Olivia Olson              =  +7.79      280  |   +4.73    8 |   +3.06   23 |  +42.45   21 |  Michigan
   7  Jada Williams             =  +7.70      347  |   +4.23   22 |   +3.47    8 |  +48.33    9 |  LSU
   8  Tessa Johnson             =  +7.62      305  |   +4.45   14 |   +3.17   14 |  +30.07  111 |  South Carolina
   9  Zamareya Jones            =  +7.58      297  |   +4.59   10 |   +2.99   25 |  +38.55   40 |  Louisville
  10  Aubrey Galvan             =  +7.44      318  |   +5.00    4 |   +2.44   64 |  +34.69   70 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.21      263  |   +3.79   37 |   +3.42   10 |  +53.87    1 |  LSU
  12  Bryanna Preston           =  +7.09      234  |   +4.96    5 |   +2.13  123 |  +41.49   26 |  Texas
  13  Saniyah Hall              =  +6.93      257  |   +3.79   36 |   +3.14   17 |  +34.17   74 |  Southern California
  14  ZaKiyah Johnson           =  +6.75      276  |   +3.67   46 |   +3.09   20 |  +52.11    2 |  LSU
  15  Jadyn Wooten              =  +6.73      318  |   +4.27   20 |   +2.47   61 |  +39.42   31 |  TCU
  16  Clara Strack              =  +6.71      200  |   +3.61   50 |   +3.09   19 |  +48.84    7 |  Kentucky
  17  Tianna Thompson           =  +6.63      263  |   +3.97   30 |   +2.65   47 |  +38.94   36 |  Baylor
  18  Syla Swords               =  +6.62      287  |   +3.84   33 |   +2.78   37 |  +39.46   29 |  Michigan
  19  Jaloni Cambridge          =  +6.59      326  |   +4.33   18 |   +2.27   94 |  +26.48  198 |  Ohio St.
  20  Kennedy Smith             =  +6.53      271  |   +4.16   23 |   +2.37   75 |  +31.39   96 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Joyce Edwards             =  +6.52      252  |   +3.51   52 |   +3.01   24 |  +31.14   99 |  South Carolina
  22  Sienna Betts              =  +6.49      213  |   +2.31  197 |   +4.18    2 |  +34.28   73 |  UCLA
  23  Tajianna Roberts          =  +6.47      300  |   +4.46   12 |   +2.00  149 |  +33.91   76 |  Louisville
  24  Sarah Strong              =  +6.45      321  |   +3.31   69 |   +3.14   18 |  +17.99  409 |  UConn
  25  Amiah Hargrove            =  +6.37      198  |   +2.74  119 |   +3.63    6 |  +41.50   25 |  Nebraska
  26  Yuting Deng               =  +6.26      256  |   +4.93    7 |   +1.33  420 |  +35.87   63 |  Oklahoma St.
  27  Jenica Lewis              =  +6.26      244  |   +4.93    6 |   +1.33  423 |  +33.44   79 |  Notre Dame
  28  Hannah Hidalgo            =  +6.14      305  |   +4.03   28 |   +2.11  127 |  +31.10  100 |  Notre Dame
  29  Sahara Williams           =  +6.14      322  |   +3.86   32 |   +2.28   90 |  +27.77  157 |  Oklahoma
  30  Avery Howell              =  +6.11      272  |   +4.35   17 |   +1.75  241 |  +30.04  113 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Te'Yala Delfosse          =  +6.08      270  |   +4.05   27 |   +2.03  140 |  +39.29   32 |  Michigan
  32  KK Arnold                 =  +6.07      270  |   +3.17   80 |   +2.91   29 |  +20.71  329 |  UConn
  33  Jayda Clark               =  +6.05      249  |   +3.80   35 |   +2.25   98 |  +37.39   50 |  Texas
  34  Jazzy Davidson            =  +6.05      281  |   +4.57   11 |   +1.48  337 |  +30.96  102 |  Southern California
  35  Tara Daye                 =  +6.04      354  |   +3.71   44 |   +2.33   80 |  +26.23  205 |  Rutgers
  36  Berry Wallace             =  +6.02      212  |   +4.72    9 |   +1.30  433 |  +38.34   46 |  Illinois
  37  Gal Raviv                 =  +6.01      325  |   +3.49   55 |   +2.52   58 |  +29.67  119 |  Miami (FL)
  38  Monique Bobongie          =  +6.00      233  |   +3.15   82 |   +2.85   33 |  +34.45   72 |  Michigan St.
  39  Laila Reynolds            =  +5.99      236  |   +2.67  132 |   +3.32   12 |  +48.45    8 |  LSU
  40  Donovyn Hunter            =  +5.93      248  |   +3.17   81 |   +2.77   38 |  +29.74  117 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kendall Dudley            =  +5.93      235  |   +3.76   40 |   +2.17  112 |  +40.98   27 |  Michigan
  42  Kate Koval                =  +5.91      257  |   +3.73   43 |   +2.18  109 |  +35.91   61 |  Baylor
  43  Agot Makeer               =  +5.86      245  |   +3.93   31 |   +1.94  168 |  +26.24  203 |  South Carolina
  44  Jerzy Robinson            =  +5.80      212  |   +3.68   45 |   +2.11  126 |  +31.96   90 |  South Carolina
  45  Emely Rodriguez           =  +5.80      256  |   +1.90  306 |   +3.90    5 |  +22.17  298 |  Syracuse
  46  Madison Booker            =  +5.78      256  |   +3.53   51 |   +2.25   99 |  +35.91   62 |  Texas
  47  Trinity Turner            =  +5.77      302  |   +4.10   25 |   +1.68  275 |  +33.24   82 |  Baylor
  48  Jovana Popovic            =  +5.73      320  |   +2.81  109 |   +2.93   28 |  +16.17  479 |  UConn
  49  Addi Mack                 =  +5.68      268  |   +3.09   85 |   +2.59   54 |  +25.92  208 |  Maryland
  50  Chloe Kitts               =  +5.68      212  |   +3.03   90 |   +2.65   46 |  +28.83  136 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Liv McGill                =  +5.59      234  |   +3.38   65 |   +2.21  102 |  +37.28   52 |  Oklahoma St.
  52  Ashlynn Shade             =  +5.53      294  |   +3.73   42 |   +1.80  212 |  +17.58  426 |  UConn
  53  Mikayla Blakes            =  +5.50      333  |   +3.04   89 |   +2.46   62 |  +29.85  116 |  Vanderbilt
  54  Riley Nelson              =  +5.47      197  |   +1.85  326 |   +3.62    7 |  +27.53  162 |  Duke
  55  Jessie-May Hall           =  +5.44      247  |   +4.31   19 |   +1.13  526 |  +38.23   47 |  TCU
  56  Chazadi Wright            =  +5.42      333  |   +3.27   71 |   +2.15  118 |  +23.07  275 |  Iowa
  57  LeeLee Bell               =  +5.41      276  |   +2.25  211 |   +3.15   16 |  +27.96  154 |  Oklahoma
  58  Addy Nyemchek             =  +5.40      301  |   +4.24   21 |   +1.16  505 |  +24.95  230 |  Indiana
  59  Lanie Grant               =  +5.39      259  |   +4.39   16 |   +1.00  610 |  +38.02   48 |  TCU
  60  Theryn Hallock            =  +5.38      254  |   +2.74  123 |   +2.65   48 |  +31.31   97 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Kylee Kitts               =  +5.38      263  |   +2.57  149 |   +2.81   35 |  +27.84  155 |  Ohio St.
  62  Milou van Vliet           =  +5.37      132  |   +3.23   76 |   +2.13  119 |  +30.06  112 |  Fairfield
  63  Jada Eads                 =  +5.33      249  |   +2.61  142 |   +2.72   44 |  +27.61  161 |  Tennessee
  64  MiLaysia Fulwiley         =  +5.30      228  |   +2.22  219 |   +3.07   21 |  +47.33   10 |  LSU
  65  Imari Berry               =  +5.30      260  |   +3.99   29 |   +1.31  429 |  +35.41   65 |  Louisville
  66  Clara Bielefeld           =  +5.27      203  |   +2.51  156 |   +2.76   40 |  +42.68   19 |  TCU
  67  Britt Prince              =  +5.27      255  |   +3.48   59 |   +1.79  217 |  +33.26   81 |  Nebraska
  68  Kaylene Smikle            =  +5.26      256  |   +2.97   95 |   +2.29   85 |  +27.28  167 |  Tennessee
  69  Sayvia Sellers            =  +5.24      258  |   +4.12   24 |   +1.13  527 |  +28.84  135 |  Washington
  70  Aaliyah Crump             =  +5.20      200  |   +2.46  165 |   +2.74   42 |  +27.14  169 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Clara Silva               =  +5.16      256  |   +3.08   87 |   +2.09  136 |  +38.56   39 |  TCU
  72  Asia Boone                =  +5.14      216  |   +3.02   92 |   +2.12  125 |  +41.86   23 |  Kentucky
  73  Alayna West               =  +5.13      276  |   +3.31   68 |   +1.81  202 |  +31.60   93 |  Alabama
  74  Tilda Trygger             =  +5.07      216  |   +3.49   56 |   +1.58  305 |  +30.69  104 |  Washington
  75  Madison St. Rose          =  +5.07      279  |   +3.74   41 |   +1.33  416 |  +29.94  114 |  Notre Dame
  76  Amarachi Kimpson          =  +5.05      302  |   +2.69  130 |   +2.36   76 |  +29.04  130 |  Miami (FL)
  77  Daniela Abies             =  +5.03      234  |   +2.87  100 |   +2.16  115 |  +23.43  261 |  St. John's (NY)
  78  Toby Fournier             =  +5.02      173  |   +2.58  148 |   +2.44   65 |  +28.32  148 |  Duke
  79  Gretchen Dolan            =  +4.99      175  |   +3.44   61 |   +1.55  318 |  +38.36   44 |  Illinois
  80  Diana Collins             =  +4.95      201  |   +2.15  240 |   +2.80   36 |  +42.73   18 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Gabby Minus               =  +4.90      199  |   +2.31  198 |   +2.59   55 |  +32.11   88 |  Tennessee
  82  Kate Harpring             =  +4.84      320  |   +2.67  133 |   +2.17  113 |  +14.38  539 |  North Carolina
  83  Kennedy Blair             =  +4.84      257  |   +3.09   86 |   +1.74  246 |  +29.69  118 |  Michigan St.
  84  Amari Whiting             =  +4.77      253  |   +1.87  318 |   +2.90   30 |  +25.04  229 |  Iowa
  85  Mykelle Richards          =  +4.76      183  |   +1.56  426 |   +3.21   13 |  +37.08   54 |  Alabama
  86  Libby Fandel              =  +4.73      298  |   +2.95   97 |   +1.78  224 |  +13.19  586 |  Kansas
  87  Ahnay Adams               =  +4.73      288  |   +2.62  140 |   +2.10  129 |  +28.41  146 |  Miami (FL)
  88  Solè Williams             =  +4.72      269  |   +3.50   53 |   +1.21  475 |  +25.27  224 |  Florida St.
  89  McKenna Woliczko          =  +4.71      253  |   +4.09   26 |   +0.62  915 |  +25.76  213 |  Iowa
  90  Naomi White               =  +4.70      227  |   +3.49   54 |   +1.21  478 |  +24.50  242 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Laci Steele               =  +4.70      223  |   +1.34  527 |   +3.36   11 |  +24.76  233 |  Wisconsin
  92  Grace Grocholski          =  +4.69      276  |   +2.50  158 |   +2.19  106 |  +23.45  260 |  Minnesota
  93  Uche Izoje                =  +4.67      284  |   +2.42  169 |   +2.25   97 |  +19.68  369 |  Syracuse
  94  Taylor Stremlow           =  +4.66      210  |   +3.25   74 |   +1.41  369 |  +26.97  178 |  Iowa
  95  Favour Nwaedozi           =  +4.64      240  |   +2.79  111 |   +1.85  195 |  +25.39  223 |  Mississippi St.
  96  Jacy Abii                 =  +4.60      246  |   +2.83  104 |   +1.76  235 |  +30.59  106 |  Notre Dame
  97  Shawnee Nordstrom         =  +4.59      231  |   +2.65  134 |   +1.93  170 |  +22.01  307 |  LMU (CA)
  98  Savannah Swords           =  +4.58      206  |   +2.70  127 |   +1.88  189 |  +38.68   38 |  Kentucky
  99  Zahirah Walton            =  +4.55      282  |   +2.27  208 |   +2.28   87 |  +19.50  375 |  West Virginia
 100  Brooklyn Stewart          =  +4.55      222  |   +2.62  139 |   +1.92  173 |  +29.91  115 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Zya Vann                  =  +4.48      182  |   +2.75  116 |   +1.73  249 |  +36.93   55 |  Texas
 102  KK Bransford              =  +4.48      216  |   +2.30  202 |   +2.19  108 |  +26.98  176 |  UCLA
 103  Achol Akot                =  +4.48      233  |   +2.77  112 |   +1.71  263 |  +17.57  427 |  North Carolina
 104  Oluchi Okananwa           =  +4.48      234  |   +3.44   63 |   +1.04  581 |  +23.25  268 |  Maryland
 105  Ava Heiden                =  +4.44      246  |   +1.86  320 |   +2.58   56 |  +25.09  228 |  Iowa
 106  Fadima Tall               =  +4.44      324  |   +3.09   84 |   +1.34  408 |  +10.48  699 |  Princeton
 107  Jordyn Jackson            =  +4.43      151  |   +2.74  121 |   +1.70  268 |  +32.57   83 |  Maryland
 108  Samyha Suffren            =  +4.42      228  |   +2.87  101 |   +1.56  315 |  +27.42  165 |  Virginia Tech
 109  Jess-Mine Zodia           =  +4.42      171  |   +2.47  162 |   +1.94  165 |  +34.64   71 |  Miami (FL)
 110  Destiny Jackson           =  +4.41      103  |   +2.70  128 |   +1.71  264 |  +49.45    6 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Gisella Maul              =  +4.40      263  |   +2.54  154 |   +1.86  192 |  +24.62  236 |  California
 112  Jada Richard              =  +4.40      256  |   +2.02  271 |   +2.38   73 |  +22.02  306 |  Ole Miss
 113  Mackenly Randolph         =  +4.39      184  |   +3.77   39 |   +0.62  912 |  +33.49   78 |  Louisville
 114  Vernell Atamah            =  +4.36      183  |   +2.40  179 |   +1.97  157 |  +38.98   35 |  Vanderbilt
 115  Ashlyn Watkins            =  +4.36      192  |   +2.47  163 |   +1.89  183 |  +28.98  132 |  South Carolina
 116  Blanca Quinonez           =  +4.36      239  |   +1.40  491 |   +2.96   27 |  +15.63  502 |  UConn
 117  Gia Cooke                 =  +4.34      318  |   +3.04   88 |   +1.30  434 |  +18.49  402 |  West Virginia
 118  Devin Coppinger           =  +4.34      258  |   +3.66   48 |   +0.68  863 |  +26.22  206 |  Washington
 119  Cearah Parchment          =  +4.31      166  |   +2.83  106 |   +1.49  332 |  +38.35   45 |  Illinois
 120  Allison Weidner           =  +4.31      180  |   +2.50  157 |   +1.81  209 |  +35.30   66 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Brihanna Crittendon       =  +4.29      149  |   +1.23  577 |   +3.06   22 |  +37.36   51 |  Texas
 122  Me'Arah O'Neal            =  +4.29      199  |   +1.69  382 |   +2.59   53 |  +40.73   28 |  Kentucky
 123  Lara Somfai               =  +4.28      251  |   +2.61  143 |   +1.66  281 |  +36.52   57 |  TCU
 124  Jessica Dimaro            =  +4.27      209  |   +1.85  325 |   +2.42   67 |  +28.74  138 |  Virginia Tech
 125  Nene Ndiaye               =  +4.26      294  |   +2.81  108 |   +1.45  354 |  +29.47  125 |  Oklahoma St.
 126  Camille Williams          =  +4.25      107  |   +3.19   78 |   +1.06  566 |  +50.91    4 |  TCU
 127  Courtney Ogden            =  +4.25      175  |   +1.86  323 |   +2.39   72 |  +39.44   30 |  Michigan
 128  Tamar Singer              =  +4.21      322  |   +0.79  849 |   +3.43    9 |  +28.48  144 |  Butler
 129  Anovia Sheals             =  +4.21      384  |   +3.02   91 |   +1.19  484 |  +10.17  712 |  George Mason
 130  Marta Llompart            =  +4.21      317  |   +2.97   94 |   +1.24  459 |  +24.37  245 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.17      165  |   +3.44   62 |   +0.73  820 |  +35.93   60 |  Illinois
 132  Carys Baker               =  +4.15      234  |   +2.35  187 |   +1.80  215 |  +34.00   75 |  Louisville
 133  Kiyomi McMiller           =  +4.14      282  |   +2.54  153 |   +1.60  300 |  +12.65  614 |  Florida
 134  Rashunda Jones            =  +4.14      248  |   +2.14  241 |   +1.99  154 |  +26.89  182 |  Arizona St.
 135  Sofia Ceppellotti         =  +4.13      283  |   +2.33  192 |   +1.81  206 |  +26.53  197 |  Texas St.
 136  Ashley Sofilkanich        =  +4.12      149  |   +2.40  173 |   +1.72  258 |  +43.53   15 |  Michigan
 137  Taliyah Henderson         =  +4.12      241  |   +1.99  283 |   +2.13  121 |  +22.48  290 |  Clemson
 138  Desiree Wooten            =  +4.12      332  |   +2.75  113 |   +1.36  398 |  +13.76  563 |  NC State
 139  Giselle Janowski          =  +4.11      182  |   +1.79  347 |   +2.32   82 |  +24.14  250 |  Wisconsin
 140  Sara Okeke                =  +4.10      198  |   +3.66   47 |   +0.44 1096 |  +31.87   92 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taylor Feldman            =  +4.09      157  |   +2.15  238 |   +1.94  166 |  +25.61  218 |  High Point
 142  Tianna Chambers           =  +4.08      267  |   +2.19  227 |   +1.89  179 |  +28.63  139 |  Alabama
 143  Elif Istanbulluoglu       =  +4.08      186  |   +1.80  342 |   +2.28   88 |  +34.84   69 |  Louisville
 144  Karlee White              =  +4.08      354  |   +3.34   67 |   +0.73  818 |   +8.03  852 |  Harvard
 145  Bella Hines               =  +4.07      200  |   +2.17  233 |   +1.89  180 |  +38.52   41 |  TCU
 146  Khamil Pierre             =  +4.06      307  |   +2.85  102 |   +1.21  476 |  +14.08  553 |  NC State
 147  Maddie Webber             =  +4.06      138  |   +2.60  145 |   +1.46  344 |  +38.37   43 |  Illinois
 148  Kailey Woolston           =  +4.05      291  |   +2.13  243 |   +1.91  174 |  +20.68  333 |  BYU
 149  Alex-Anne Bessette        =  +4.04      179  |   +3.48   57 |   +0.56  974 |  +27.77  156 |  Iowa St.
 150  Aaliyah Chavez            =  +4.03      254  |   +2.02  276 |   +2.01  143 |  +18.97  388 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Meredith Mayes            =  +4.03      154  |   +2.41  172 |   +1.62  292 |  +24.75  234 |  Abilene Christian
 152  Timea Gardiner            =  +4.02      195  |   +2.19  225 |   +1.83  200 |  +28.20  151 |  UCLA
 153  Delaney Thomas            =  +4.01      173  |   +1.89  310 |   +2.12  124 |  +25.59  220 |  Duke
 154  Nevaeh Jackson            =  +4.00      312  |   +1.53  434 |   +2.47   60 |  +28.54  142 |  Butler
 155  Shaila Nde                =  +4.00      335  |   +2.40  174 |   +1.60  302 |  +14.47  533 |  Kansas St.
 156  Chyra Evans               =  +3.98      234  |   +2.36  186 |   +1.62  294 |  +20.91  327 |  Utah
 157  Lucia Yenes               =  +3.97      185  |   +2.72  126 |   +1.26  451 |  +20.35  346 |  San Francisco
 158  Chloe Briggs              =  +3.96      284  |   +1.69  384 |   +2.27   92 |  +14.55  528 |  California Baptist
 159  Talaysia Cooper           =  +3.95      214  |   +1.14  631 |   +2.82   34 |  +21.91  310 |  Ole Miss
 160  Sienna Harvey             =  +3.95      285  |   +2.08  261 |   +1.88  188 |  +21.50  318 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Leah Macy                 =  +3.95      279  |   +2.18  230 |   +1.77  229 |  +26.97  180 |  Notre Dame
 162  Taliah Scott              =  +3.95      306  |   +3.29   70 |   +0.66  876 |  +29.03  131 |  Baylor
 163  Jade Tillman              =  +3.95      168  |   +2.49  160 |   +1.46  345 |  +26.97  177 |  Ole Miss
 164  Jordan Lee                =  +3.95      278  |   +2.04  266 |   +1.91  175 |  +23.34  264 |  South Carolina
 165  Leila Wells               =  +3.93      261  |   +1.68  388 |   +2.25  100 |  +24.28  248 |  Virginia Tech
 166  McKinna Brackens          =  +3.92      243  |   +2.68  131 |   +1.24  456 |  +26.76  189 |  Arizona St.
 167  Malia Samuels             =  +3.90      309  |   +2.10  251 |   +1.80  214 |  +22.16  300 |  Indiana
 168  Diawna Carter-Hartley     =  +3.89      202  |   +2.75  117 |   +1.14  514 |  +17.81  417 |  Xavier
 169  Reese Beaty               =  +3.89      284  |   +2.14  242 |   +1.75  242 |  +21.03  326 |  Mississippi St.
 170  Jana Sallman              =  +3.88      176  |   +1.55  428 |   +2.33   78 |  +16.42  471 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Brinley Cannon            =  +3.88      276  |   +2.34  190 |   +1.55  319 |  +20.71  330 |  BYU
 172  Laila Hull                =  +3.88      175  |   +1.38  505 |   +2.51   59 |  +20.29  347 |  North Carolina
 173  Adriana Díaz              =  +3.87      172  |   +3.78   38 |   +0.09 1462 |  +28.85  133 |  Ohio St.
 174  Bri McDaniel              =  +3.87      204  |   +2.16  235 |   +1.71  265 |  +19.27  381 |  Maryland
 175  Kate Sears                =  +3.87      212  |   +2.22  220 |   +1.65  284 |  +26.82  186 |  Virginia Tech
 176  Audi Crooks               =  +3.86      262  |   +2.61  144 |   +1.24  455 |  +30.07  110 |  Oklahoma St.
 177  Mia Woolfolk              =  +3.83      264  |   +2.19  229 |   +1.65  286 |  +28.84  134 |  Vanderbilt
 178  Brooklyn Meyer            =  +3.83      215  |   +3.63   49 |   +0.19 1350 |   +8.52  818 |  South Dakota St.
 179  Tatum Greene              =  +3.83      231  |   +1.88  313 |   +1.95  163 |  +26.54  196 |  Florida St.
 180  Janeya Grant              =  +3.82      231  |   +1.54  432 |   +2.28   89 |  +20.90  328 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kathy-Emma Otto           =  +3.80      160  |   +1.47  453 |   +2.33   81 |  +31.21   98 |  Michigan St.
 182  Avary Cain                =  +3.79      274  |   +3.11   83 |   +0.68  864 |  +21.50  317 |  Oregon
 183  Elodie Lutbert            =  +3.78      249  |   +2.74  122 |   +1.04  576 |  +26.97  179 |  Houston
 184  Maya Makalusky            =  +3.75      223  |   +2.75  115 |   +1.00  608 |  +26.40  199 |  Indiana
 185  Aaliyah Moore             =  +3.75      186  |   +2.02  275 |   +1.73  251 |  +24.30  247 |  Tennessee
 186  Alana Obianozie           =  +3.74      195  |   +1.78  349 |   +1.96  160 |  +21.37  321 |  Louisiana Tech
 187  Nunu Agara                =  +3.73      237  |   +1.76  355 |   +1.98  155 |  +22.08  302 |  Maryland
 188  Tjasa Turnsek             =  +3.73      251  |   +1.99  285 |   +1.74  247 |  +22.64  286 |  Iowa St.
 189  Stailee Heard             =  +3.72      311  |   +2.83  105 |   +0.90  675 |  +26.78  188 |  Oklahoma St.
 190  Rusne Augustinaite        =  +3.71      223  |   +1.55  427 |   +2.15  116 |  +23.39  262 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Trista Fayta              =  +3.70      289  |   +2.48  161 |   +1.22  468 |  +20.06  357 |  Illinois St.
 192  Mecailin Marshall         =  +3.68      205  |   +1.55  429 |   +2.13  120 |  +19.26  382 |  Colorado
 193  Filipa Barros             =  +3.68      279  |   +2.40  175 |   +1.27  444 |  +17.54  430 |  Utah
 194  Reese Ross                =  +3.66      263  |   +1.95  296 |   +1.72  259 |  +31.45   95 |  Baylor
 195  Saniya Jackson            =  +3.66      258  |   +1.39  494 |   +2.27   93 |  +29.40  128 |  Butler
 196  Meredith Venner           =  +3.66      157  |   +2.52  155 |   +1.14  517 |  +36.84   56 |  Pittsburgh
 197  Mary Moses Amaniyo        =  +3.65      224  |   +1.20  588 |   +2.45   63 |  +13.85  560 |  UTEP
 198  Tori Oehrlein             =  +3.65      165  |   +3.17   79 |   +0.48 1068 |  +27.15  168 |  Minnesota
 199  Naomi Jones               =  +3.64      227  |   +2.50  159 |   +1.15  512 |  +26.83  185 |  Alabama
 200  Jade Weathersby           =  +3.64      204  |   +2.19  226 |   +1.45  351 |  +13.36  577 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Sophia Vital              =  +3.63      270  |   +2.11  248 |   +1.52  322 |  +13.28  581 |  Rhode Island
 202  Mia Pauldo                =  +3.63      410  |   +2.91   99 |   +0.73  822 |  +19.76  365 |  Rutgers
 203  Hannah Chicken            =  +3.61      239  |   +1.60  418 |   +2.01  144 |  +21.93  309 |  Illinois St.
 204  Taryn Barbot              =  +3.59      306  |   +2.37  182 |   +1.23  467 |  +27.11  171 |  Pittsburgh
 205  Maddi Stewart             =  +3.57      133  |   +0.85  792 |   +2.72   43 |  +38.84   37 |  Nebraska
 206  Justine Loubens           =  +3.57       76  |   +1.89  309 |   +1.67  278 |  +46.99   11 |  South Carolina
 207  Ace Austin                =  +3.56      364  |   +2.23  216 |   +1.33  424 |  +23.21  270 |  Alabama
 208  Danyella Mporokoso        =  +3.55      242  |   +3.26   73 |   +0.29 1252 |  +21.96  308 |  Illinois St.
 209  Ashlyn Koupal             =  +3.55      183  |   +2.39  181 |   +1.16  503 |  +32.04   89 |  Nebraska
 210  Macie Arzner              =  +3.54      159  |   +1.85  324 |   +1.69  270 |  +33.57   77 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kennadi Williams          =  +3.53      183  |   +1.28  554 |   +2.26   95 |  +32.21   85 |  Nebraska
 212  Autumn Fleary             =  +3.52      183  |   +1.84  331 |   +1.67  276 |  +22.57  287 |  Duke
 213  Erin Woodson              =  +3.52      214  |   +2.62  141 |   +0.89  679 |  +17.56  428 |  Abilene Christian
 214  Brooke Quarles-Daniels    =  +3.51       83  |   +1.48  447 |   +2.03  141 |  +43.07   16 |  South Carolina
 215  Zakiya Stephenson         =  +3.51      288  |   +1.15  625 |   +2.36   77 |  +12.85  601 |  James Madison
 216  Sara Sambolic             =  +3.50       98  |   +2.10  253 |   +1.40  373 |  +39.14   34 |  Michigan St.
 217  Claire Johnson            =  +3.50      250  |   +1.93  300 |   +1.56  312 |  +14.72  525 |  Murray St.
 218  Alexia Weaver             =  +3.49      251  |   +1.82  336 |   +1.67  279 |  +16.31  474 |  Louisiana Tech
 219  Natalie Potts             =  +3.48      184  |   +2.40  176 |   +1.08  554 |  +32.43   84 |  Nebraska
 220  Kymora Johnson            =  +3.48      322  |   +3.24   75 |   +0.24 1301 |  +11.46  662 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Keanna Salave'a           =  +3.47      183  |   +1.19  594 |   +2.27   91 |  +20.71  332 |  Idaho
 222  Alicia Tournebize         =  +3.46       94  |   +1.17  608 |   +2.29   86 |  +42.33   22 |  South Carolina
 223  Olivia Hutcherson         =  +3.46      286  |   +1.78  350 |   +1.68  274 |   +8.58  812 |  Princeton
 224  Ari Long                  =  +3.45      333  |   +2.40  180 |   +1.06  567 |  +17.89  412 |  Oregon
 225  Lola Lampley              =  +3.45      159  |   +1.83  332 |   +1.61  295 |  +44.24   14 |  LSU
 226  Edina Strausz             =  +3.44      227  |   +1.73  366 |   +1.71  260 |  +23.20  272 |  Tulane
 227  Divine Tumba              =  +3.43      174  |   +1.98  287 |   +1.45  352 |  +23.17  273 |  West Virginia
 228  Laia Conesa               =  +3.41      238  |   +2.74  118 |   +0.67  867 |  +18.71  399 |  Utah
 229  Cassie Gallagher          =  +3.41      254  |   +2.35  188 |   +1.07  561 |   +8.07  848 |  Marshall
 230  Lena Girardi              =  +3.41      262  |   +2.40  177 |   +1.01  605 |  +18.33  403 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ava Watson                =  +3.41      290  |   +1.40  490 |   +2.01  146 |  +19.71  367 |  Ohio St.
 232  Meeyah Green              =  +3.40      136  |   +1.93  302 |   +1.48  338 |  +29.50  124 |  Clemson
 233  Keziah Lofton             =  +3.38       99  |   +1.13  634 |   +2.25   96 |  +46.59   12 |  Oklahoma
 234  Anna Minaeva              =  +3.38      174  |   +2.22  218 |   +1.15  510 |  +42.95   17 |  LSU
 235  Natalie Kussow            =  +3.37      260  |   +2.36  183 |   +1.01  604 |  +21.59  315 |  Minnesota
 236  Amori Jarrett             =  +3.36      168  |   +1.60  417 |   +1.77  230 |  +17.66  423 |  Rhode Island
 237  Ehis Etute                =  +3.36      312  |   +3.48   58 |   -0.12 1697 |  +18.80  392 |  Oregon
 238  Meghan Andersen           =  +3.36      273  |   +1.71  371 |   +1.65  287 |   +9.67  746 |  Fairfield
 239  Taissa Queiroz            =  +3.35      175  |   +1.58  422 |   +1.76  234 |  +18.08  408 |  North Carolina
 240  Rainey Welson             =  +3.35      181  |   +1.18  601 |   +2.16  114 |  +25.23  226 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ryann Bennett             =  +3.35      171  |   +2.91   98 |   +0.44 1102 |  +28.76  137 |  Southern California
 242  Ruby Whitehorn            =  +3.33      220  |   +1.97  289 |   +1.36  396 |  +26.37  200 |  Arizona St.
 243  Kenzie Hare               =  +3.31      337  |   +2.26  210 |   +1.06  570 |  +20.63  337 |  Indiana
 244  Kalysta Martin            =  +3.31      169  |   +1.67  389 |   +1.64  288 |  +14.28  545 |  North Texas
 245  Fliss Henderson           =  +3.31      273  |   +1.85  328 |   +1.46  347 |   +7.94  856 |  Columbia
 246  Shannon Dowell            =  +3.31      253  |   +1.95  295 |   +1.36  401 |  +21.68  313 |  California
 247  Madison Francis           =  +3.30      263  |   +2.73  125 |   +0.57  963 |  +20.22  348 |  Mississippi St.
 248  Jessica Peterson          =  +3.30      255  |   +1.30  544 |   +2.00  152 |  +14.53  530 |  Auburn
 249  Lourdes Da Silva Costa    =  +3.28      311  |   +1.18  600 |   +2.10  132 |  +10.46  701 |  George Mason
 250  Claire O'Connor           =  +3.28      156  |   +1.88  312 |   +1.40  376 |  +22.02  304 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Isimenme Ozzy-Momodu      =  +3.28      173  |   +2.34  189 |   +0.93  654 |  +26.63  193 |  Oklahoma
 252  Melissa Guillet           =  +3.27      207  |   +2.40  178 |   +0.88  693 |  +21.46  319 |  Mississippi St.
 253  Mailien Rolf              =  +3.27      252  |   +1.71  374 |   +1.56  311 |  +16.29  476 |  SMU
 254  Macie Phifer              =  +3.26      206  |   +1.11  644 |   +2.15  117 |  +20.12  353 |  Mississippi St.
 255  Grace Ezebilo             =  +3.25      305  |   +1.36  519 |   +1.89  181 |  +13.74  564 |  SMU
 256  Kennedy Cambridge         =  +3.25      313  |   +0.40 1147 |   +2.85   32 |  +19.31  380 |  Ohio St.
 257  Ky'She Lunan              =  +3.24      263  |   +1.39  499 |   +1.86  193 |  +16.12  482 |  NC State
 258  Fatou Diakite             =  +3.24      273  |   +2.64  137 |   +0.60  929 |  +15.02  518 |  South Fla.
 259  Anaya Hardy               =  +3.23      230  |   +1.33  532 |   +1.90  177 |  +27.01  174 |  Notre Dame
 260  Kennedy Sanders           =  +3.23      219  |   +1.40  483 |   +1.83  201 |  +17.28  436 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Ambrosia Cole             =  +3.22      328  |   +0.92  750 |   +2.31   84 |  +15.99  487 |  Texas Tech
 262  Saniya Burks              =  +3.22      279  |   +1.80  341 |   +1.42  367 |  +24.61  238 |  Texas St.
 263  Nevaeh Thomas             =  +3.21      279  |   +2.00  280 |   +1.21  474 |  +19.05  386 |  Illinois St.
 264  Ayanna-Sarai Darrington   =  +3.21      135  |   +2.09  258 |   +1.12  529 |  +32.20   86 |  Arizona St.
 265  Milena Lund               =  +3.19      125  |   +1.74  362 |   +1.45  353 |  +23.33  266 |  UMass Lowell
 266  Nya Smith                 =  +3.18      335  |   +1.77  353 |   +1.42  366 |  +16.18  478 |  Georgia
 267  Julia Scott               =  +3.17      130  |   +2.03  267 |   +1.14  519 |  +28.38  147 |  Clemson
 268  Kennedie Shuler           =  +3.17      294  |   +2.32  196 |   +0.85  721 |   +7.92  857 |  Oregon St.
 269  Olivia Vukosa             =  +3.15      160  |   +0.52 1052 |   +2.64   49 |  +16.80  455 |  UConn
 270  Taylor Barbot             =  +3.15      265  |   +2.32  193 |   +0.83  735 |  +27.44  164 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Shania James              =  +3.15      279  |   +1.31  542 |   +1.85  196 |  +14.77  523 |  SMU
 272  Jocelyn Faison            =  +3.13      168  |   +1.26  563 |   +1.88  186 |  +23.90  254 |  Iowa
 273  Katie Fiso                =  +3.12      367  |   +3.84   34 |   -0.71 2296 |  +16.43  469 |  Oregon
 274  Hope Hassmann             =  +3.12      234  |   +2.44  167 |   +0.68  865 |  +16.93  451 |  Idaho
 275  Madison Greene            =  +3.11      201  |   +1.11  642 |   +2.01  147 |  +29.67  120 |  Vanderbilt
 276  Trinity Jones             =  +3.10      202  |   +1.63  402 |   +1.47  340 |  +20.66  334 |  Maryland
 277  Elsa Lemmilä              =  +3.10      253  |   +0.35 1177 |   +2.75   41 |  +20.46  343 |  Ohio St.
 278  Skye Belker               =  +3.10      316  |   +1.40  487 |   +1.70  266 |   +8.54  815 |  Princeton
 279  Aniya Trent               =  +3.09      223  |   +1.41  478 |   +1.68  272 |  +23.29  267 |  Virginia Tech
 280  Mara Braun                =  +3.09      270  |   +2.09  257 |   +1.00  611 |  +20.14  352 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Ella Uriarte              =  +3.08      229  |   +1.91  304 |   +1.17  501 |  +16.78  456 |  Idaho
 282  Gianna Corbitt            =  +3.08      212  |   +1.40  485 |   +1.68  273 |  +27.06  173 |  Miami (FL)
 283  Aiyana Mitchell           =  +3.06      182  |   +1.67  391 |   +1.40  378 |  +28.63  140 |  Vanderbilt
 284  Journey Houston           =  +3.06      198  |   +2.12  246 |   +0.94  646 |  +22.20  295 |  Iowa
 285  Gina Garcia               =  +3.01      331  |   +2.24  214 |   +0.78  775 |  +12.78  610 |  Kansas St.
 286  Emilee Fox                =  +3.01      212  |   +3.35   66 |   -0.34 1942 |   +7.19  908 |  South Dakota St.
 287  Judit Valero              =  +3.01      273  |   +0.91  757 |   +2.10  131 |  +27.70  158 |  Butler
 288  Mackenzie Nelson          =  +3.01      306  |   +0.03 1465 |   +2.98   26 |  +17.12  443 |  Clemson
 289  Addison Bjorn             =  +2.99      128  |   +2.63  138 |   +0.36 1167 |  +36.40   58 |  Texas
 290  Kennedy Fauntleroy        =  +2.99      234  |   +2.59  147 |   +0.40 1139 |  +18.78  394 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Alisa Williams            =  +2.99      170  |   +1.91  305 |   +1.08  558 |  +25.46  222 |  Indiana
 292  Anete Adler               =  +2.98      106  |   +1.96  293 |   +1.02  592 |  +27.11  172 |  Colorado
 293  Milan Brown               =  +2.98      320  |   +0.11 1389 |   +2.87   31 |  +15.12  516 |  Georgia
 294  Lety Vasconcelos          =  +2.97       80  |   +1.20  590 |   +1.77  228 |  +41.85   24 |  Illinois
 295  Jacey Boesel              =  +2.97      166  |   +1.46  457 |   +1.51  327 |  +19.48  376 |  Idaho
 296  Mya Babbitt               =  +2.97      212  |   +2.13  244 |   +0.84  723 |  +23.21  271 |  Iowa St.
 297  Maddyn Greenway           =  +2.97      150  |   +1.72  369 |   +1.25  452 |  +38.44   42 |  Kentucky
 298  Arisa Ihara               =  +2.97      276  |   +2.19  224 |   +0.78  769 |  +15.65  499 |  Richmond
 299  Olivia Jones              =  +2.96      351  |   +2.09  259 |   +0.88  690 |   +6.62  942 |  Harvard
 300  Jayda Brown               =  +2.96      187  |   +0.19 1310 |   +2.77   39 |  +26.24  204 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Kambree Taylor            =  +2.95      199  |   +1.51  439 |   +1.44  357 |  +21.29  323 |  BYU
 302  Emily McDonald            =  +2.94      155  |   +2.16  234 |   +0.78  768 |  +35.14   68 |  Kentucky
 303  Nikki Kerstein            =  +2.94      157  |   +1.17  607 |   +1.76  233 |  +25.71  214 |  Wisconsin
 304  Zennia Thomas             =  +2.94      226  |   +2.36  184 |   +0.58  957 |  +24.50  243 |  Rutgers
 305  Aneisha Scott             =  +2.93      321  |   +2.29  204 |   +0.64  894 |  +14.08  552 |  Richmond
 306  Qadence Samuels           =  +2.93      304  |   +2.30  203 |   +0.63  905 |  +11.21  670 |  NC State
 307  Shay Bollin               =  +2.92      181  |   +1.99  286 |   +0.93  657 |  +21.19  324 |  Wisconsin
 308  Ny'Ceara Pryor            =  +2.91      271  |   +1.63  407 |   +1.28  441 |  +16.76  457 |  St. John's (NY)
 309  Lay Fantroy               =  +2.90      249  |   +1.11  641 |   +1.79  219 |  +24.54  239 |  Texas St.
 310  Tabitha Betson            =  +2.90      169  |   +1.83  333 |   +1.07  560 |  +30.34  107 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kassie Ingram             =  +2.89      215  |   +1.24  571 |   +1.65  285 |   +9.71  741 |  Marshall
 312  Lainie Douglas            =  +2.88      217  |   +1.50  441 |   +1.38  385 |  +11.60  658 |  Missouri St.
 313  Jana El Alfy              =  +2.88      118  |   +0.99  696 |   +1.89  184 |  +22.56  288 |  UConn
 314  Hilke Feldrappe           =  +2.88      274  |   +0.44 1117 |   +2.44   66 |   +6.56  943 |  Columbia
 315  Katie Collins             =  +2.87      279  |   +2.65  135 |   +0.23 1317 |  +11.16  673 |  Penn
 316  Gigi Bower                =  +2.87      123  |   +1.56  425 |   +1.31  428 |  +13.95  557 |  Ohio
 317  Grace McCallop            =  +2.86      198  |   +1.06  664 |   +1.80  211 |  +21.66  314 |  Arkansas
 318  Zoey Ward                 =  +2.86      343  |   +2.75  114 |   +0.10 1448 |  +13.19  587 |  DePaul
 319  Savannah Henderson        =  +2.84      228  |   +2.64  136 |   +0.20 1344 |  +23.48  258 |  Florida St.
 320  Kaniya Boyd               =  +2.84      255  |   +1.06  663 |   +1.79  220 |  +15.64  501 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Lulu Twidale              =  +2.84      292  |   +1.74  363 |   +1.10  542 |  +20.05  359 |  California
 322  Ruby Perkins              =  +2.83      287  |   +1.03  675 |   +1.81  208 |  +20.05  358 |  California
 323  Brynn McGaughy            =  +2.83      222  |   +2.04  265 |   +0.79  758 |  +25.17  227 |  Washington
 324  Rhyan Mogel               =  +2.83      217  |   +1.03  676 |   +1.80  210 |  +16.01  486 |  Portland
 325  Rachel Thatcher           =  +2.82      296  |   +2.32  195 |   +0.50 1040 |  +10.94  678 |  Penn
 326  Samantha Voll             =  +2.82      157  |   +1.48  450 |   +1.34  412 |  +12.56  617 |  St. Thomas (MN)
 327  Lola Donez                =  +2.82      217  |   +0.82  817 |   +1.99  153 |  +16.11  484 |  Fresno St.
 328  Tori Schlagel             =  +2.81      231  |   +1.24  572 |   +1.57  309 |  +11.80  652 |  South Dakota
 329  Bella Flemings            =  +2.81      166  |   +1.79  346 |   +1.02  596 |  +20.47  342 |  Duke
 330  Cali Smallwood            =  +2.79      136  |   +2.03  270 |   +0.76  794 |  +25.57  221 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nevaeh Foster             =  +2.79      276  |   +1.45  460 |   +1.33  419 |  +11.19  671 |  UIC
 332  Esmeralda Enriquez        =  +2.78      283  |   +2.07  262 |   +0.72  829 |  +23.22  269 |  Houston
 333  Alancia Ramsey            =  +2.78      229  |   +1.62  409 |   +1.16  507 |  +26.55  195 |  Pittsburgh
 334  Jhai Johnson              =  +2.78      164  |   +1.18  603 |   +1.60  303 |  +30.08  109 |  Vanderbilt
 335  Madalena Amaro            =  +2.76      263  |   +0.80  842 |   +1.97  156 |  +14.00  556 |  Monmouth
 336  Gracie Merkle             =  +2.76      160  |   +1.40  489 |   +1.36  399 |  +24.53  241 |  Minnesota
 337  Delaney Gibb              =  +2.75      297  |   +1.97  288 |   +0.78  776 |  +18.59  401 |  BYU
 338  Addison Baxter            =  +2.75      221  |   +0.97  712 |   +1.78  222 |  +16.91  452 |  Miami (OH)
 339  Phoenix Stotijn           =  +2.74      236  |   +1.37  507 |   +1.36  397 |  +14.90  520 |  Auburn
 340  Saniyah Craig             =  +2.74      231  |   +1.86  319 |   +0.87  699 |  +12.01  641 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Bree Robinson             =  +2.73      333  |   +0.53 1038 |   +2.20  104 |  +10.00  721 |  James Madison
 342  Kennedy Klick             =  +2.73      121  |   +1.63  403 |   +1.09  548 |  +26.90  181 |  Minnesota
 343  Khady Leye                =  +2.72      250  |   +3.48   60 |   -0.75 2335 |  +12.19  630 |  NC State
 344  Rylie Theuerkauf          =  +2.72      219  |   +1.39  497 |   +1.33  421 |  +21.53  316 |  Tennessee
 345  Jill Jekot                =  +2.71      200  |   +1.68  387 |   +1.03  588 |   +3.79 1151 |  Saint Joseph's
 346  Taylor Barnes             =  +2.71      289  |   +1.43  469 |   +1.28  439 |  +20.36  345 |  California
 347  Mafalda Monteiro          =  +2.71      174  |   +0.76  867 |   +1.95  161 |  +13.02  595 |  Bowling Green
 348  Zawadi Ogot               =  +2.70      183  |   +0.95  720 |   +1.75  243 |  +17.55  429 |  Fresno St.
 349  Camdyn Nelson             =  +2.70      337  |   +2.41  171 |   +0.29 1254 |   +6.31  961 |  Northwestern
 350  Fatmata Janneh            =  +2.70      196  |   +2.20  223 |   +0.50 1046 |  +20.19  350 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Mia Moore                 =  +2.69      291  |   +1.16  615 |   +1.52  324 |  +15.34  510 |  Clemson
 352  Logan Nissley             =  +2.68      123  |   +1.69  381 |   +0.99  618 |  +29.66  121 |  Nebraska
 353  Amiya Joyner              =  +2.66      179  |   +2.09  256 |   +0.57  965 |  +30.87  103 |  Louisville
 354  Halle Vice                =  +2.66       97  |   +1.32  534 |   +1.34  415 |  +25.94  207 |  Marquette
 355  Bralyah Miller            =  +2.65       92  |   +2.02  274 |   +0.64  899 |  +21.30  322 |  North Texas
 356  Kennedy Simpson           =  +2.65      145  |   +1.51  436 |   +1.14  516 |  +29.56  123 |  Tulane
 357  Reychel Douglas           =  +2.65      142  |   +0.93  742 |   +1.72  256 |  +22.74  283 |  Rice
 358  Crystal Henderson         =  +2.65      293  |   +1.63  405 |   +1.02  599 |  +22.86  280 |  Texas St.
 359  Addison Deal              =  +2.64      275  |   +3.27   72 |   -0.62 2204 |  +15.87  489 |  Wisconsin
 360  Ja'Mia Harris             =  +2.63      247  |   +0.52 1048 |   +2.11  128 |  +13.08  589 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Kylie Torrence            =  +2.62      215  |   +0.67  944 |   +1.96  159 |  +26.31  201 |  Alabama
 362  Madison Morson            =  +2.62      155  |   +1.17  613 |   +1.46  348 |  +24.87  231 |  Arizona St.
 363  Aaliyah Roberson          =  +2.62      250  |   +2.54  152 |   +0.08 1473 |  +24.69  235 |  Alabama
 364  Lili Krasovec             =  +2.61      229  |   +0.68  934 |   +1.94  167 |  +27.48  163 |  Butler
 365  Evelina Otto              =  +2.61      146  |   +1.90  307 |   +0.71  836 |  +20.57  339 |  Utah
 366  Ines Goryanova            =  +2.61      143  |   +1.67  390 |   +0.94  649 |  +35.73   64 |  Baylor
 367  Charnelle Hoof            =  +2.61      232  |   +0.51 1063 |   +2.10  130 |   +4.80 1069 |  Nicholls
 368  Mataya Gayle              =  +2.60      272  |   +2.54  151 |   +0.05 1497 |  +10.48  698 |  Penn
 369  Lainey Spear              =  +2.59      180  |   +1.64  401 |   +0.95  636 |  +17.41  433 |  Portland
 370  Aliyahna Morris           =  +2.59      261  |   +1.71  372 |   +0.88  695 |   +5.07 1046 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mary-Anna Asare           =  +2.58      324  |   +2.10  252 |   +0.48 1067 |   +9.68  744 |  Virginia
 372  Aurora Sørbye             =  +2.58      273  |   +2.23  217 |   +0.35 1179 |  +14.71  526 |  Wake Forest
 373  Shailyn Pinkney           =  +2.58       93  |   +0.84  799 |   +1.74  248 |  +17.88  413 |  Seton Hall
 374  Niamya Holloway           =  +2.57      209  |   +0.16 1328 |   +2.41   68 |   +8.90  794 |  Creighton
 375  Kyndal Walker             =  +2.56      118  |   +0.83  808 |   +1.73  252 |   +1.73 1303 |  Georgia Tech
 376  Reniya Kelly              =  +2.56      239  |   +2.02  273 |   +0.54  989 |   +9.69  743 |  North Carolina
 377  Laniah Wills              =  +2.56      154  |   +2.44  168 |   +0.12 1432 |  +28.30  149 |  Butler
 378  Jacy Weisbrod             =  +2.56       92  |   +0.78  854 |   +1.78  225 |  +36.04   59 |  Butler
 379  Ahrray Young              =  +2.56      201  |   +0.84  802 |   +1.72  255 |   +9.63  750 |  UC Irvine
 380  Callin Hake               =  +2.56      242  |   +0.66  948 |   +1.90  178 |  +24.61  237 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Nuria Jurjo               =  +2.56      181  |   +1.21  586 |   +1.35  405 |  +19.67  370 |  Miami (OH)
 382  Dakota Howard             =  +2.56      220  |   +0.43 1128 |   +2.13  122 |  +17.71  420 |  Georgia
 383  Maya Hernandez            =  +2.56      210  |   +1.48  452 |   +1.08  556 |  +17.38  434 |  LMU (CA)
 384  Aga Makurat               =  +2.55      285  |   +1.52  435 |   +1.04  582 |  +19.91  362 |  Florida St.
 385  Johnea Donahue            =  +2.55      275  |   +2.57  150 |   -0.01 1568 |  +10.03  720 |  Georgetown
 386  Blessing Adebanjo         =  +2.55      173  |   +0.16 1338 |   +2.40   70 |  +19.86  363 |  Georgia
 387  LA Sneed                  =  +2.55      206  |   +2.82  107 |   -0.27 1858 |  +26.98  175 |  Oklahoma St.
 388  Leah Harmon               =  +2.55      187  |   +2.01  278 |   +0.54  994 |  +22.29  293 |  Minnesota
 389  Candy Edokpaigbe          =  +2.55      277  |   +1.16  619 |   +1.39  383 |  +12.32  627 |  San Francisco
 390  Savannah Catalon          =  +2.54      349  |   +0.46 1105 |   +2.09  135 |   +2.49 1239 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Mariam Traore             =  +2.54      107  |   +1.99  284 |   +0.55  987 |  +27.99  153 |  BYU
 392  Gracie Grzesk             =  +2.54      175  |   +2.80  110 |   -0.26 1850 |  +10.29  709 |  Green Bay
 393  Lauren Olsen              =  +2.53      259  |   +2.47  164 |   +0.06 1491 |  +11.06  676 |  California Baptist
 394  Josephine Fontana         =  +2.52      239  |   +1.72  370 |   +0.80  752 |  +16.31  473 |  Richmond
 395  Sydney Benally            =  +2.52      263  |   +1.28  552 |   +1.24  460 |  +18.91  390 |  BYU
 396  Talexa Weeter             =  +2.51      151  |   +0.49 1078 |   +2.02  142 |  +28.20  150 |  Oklahoma St.
 397  Rhema Collins             =  +2.51      193  |   +1.74  359 |   +0.76  788 |  +16.07  485 |  Texas Tech
 398  Taya Ellis                =  +2.51      186  |   +0.63  975 |   +1.87  190 |  +26.67  192 |  Butler
 399  Sophie Glancey            =  +2.51      276  |   +2.73  124 |   -0.22 1804 |   +9.85  731 |  Santa Clara
 400  Zoe Best                  =  +2.51      238  |   +0.95  722 |   +1.55  317 |   +4.92 1057 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Leah Philpotts            =  +2.50      135  |   +0.11 1387 |   +2.39   71 |  +19.99  361 |  Stony Brook
 402  Zoe Borter                =  +2.50      213  |   +0.75  875 |   +1.75  244 |  +12.81  604 |  UC Santa Barbara
 403  Morgan Stewart            =  +2.49      263  |   +2.41  170 |   +0.08 1466 |  +19.75  366 |  Florida St.
 404  Johanna Potter            =  +2.48      142  |   +0.31 1217 |   +2.17  111 |  +17.58  425 |  Stony Brook
 405  Maysen Hill               =  +2.48      215  |   +1.79  348 |   +0.69  858 |  +28.48  145 |  Pittsburgh
 406  Sa'Myah Smith             =  +2.47      230  |   +1.69  383 |   +0.78  766 |  +22.98  278 |  Oklahoma
 407  Alisha Peavy              =  +2.47      229  |   +0.89  766 |   +1.57  308 |  +18.75  397 |  Tulsa
 408  Mary Carter               =  +2.46      295  |   +1.64  400 |   +0.82  744 |  +12.62  616 |  Wake Forest
 409  Kendall Bennett           =  +2.45      360  |   +1.51  438 |   +0.94  650 |   +3.06 1194 |  Binghamton
 410  Madison O'Connor          =  +2.44      104  |   +0.57 1018 |   +1.88  187 |  +11.60  659 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Taryn Sides               =  +2.44      369  |   +0.35 1178 |   +2.10  134 |  +11.09  675 |  Kansas St.
 412  Ellie Muller              =  +2.44      164  |   +2.29  206 |   +0.16 1393 |  +18.76  396 |  Missouri
 413  Evalyse Cole              =  +2.43      227  |   +0.62  985 |   +1.81  203 |   +5.69 1003 |  Toledo
 414  Natasa Tausova            =  +2.43      148  |   +2.00  281 |   +0.43 1112 |  +18.10  406 |  San Francisco
 415  Stefanie Ingram           =  +2.43      337  |   +1.85  330 |   +0.58  955 |  +12.01  640 |  South Fla.
 416  Mary Ashley Stevenson     =  +2.41      248  |   +0.66  953 |   +1.76  240 |   +6.12  974 |  Columbia
 417  Martina Anyango           =  +2.39      194  |   +1.70  379 |   +0.70  851 |  +17.10  445 |  Texas Tech
 418  Hila Karsh                =  +2.38      141  |   +2.12  245 |   +0.26 1280 |  +15.31  511 |  Xavier
 419  Pania Davis               =  +2.38      103  |   +1.81  338 |   +0.57  964 |  +31.93   91 |  Southern California
 420  Brooke Moore              =  +2.38      134  |   +0.95  724 |   +1.43  364 |  +22.74  282 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Leia Edwards              =  +2.37      180  |   +1.85  329 |   +0.52 1017 |   +6.35  957 |  Lehigh
 422  Tiffany Barbosa           =  +2.37      112  |   +2.02  272 |   +0.35 1181 |  +22.41  292 |  Portland
 423  Adaline Sheplee           =  +2.37      261  |   +2.19  228 |   +0.18 1367 |  +14.41  537 |  Wisconsin
 424  Carleigh Wenzel           =  +2.37      197  |   +1.02  680 |   +1.35  407 |  +23.61  256 |  Virginia Tech
 425  Martina Borrellas         =  +2.36      200  |   +1.80  339 |   +0.55  977 |  +11.97  647 |  Rhode Island
 426  Emily Fisher              =  +2.35      142  |   +0.50 1068 |   +1.85  194 |  +28.56  141 |  Nebraska
 427  Kathy Kersaint            =  +2.35      236  |   +0.84  803 |   +1.51  325 |  +12.27  629 |  Monmouth
 428  Olivia Tucker             =  +2.35       93  |   +1.42  476 |   +0.94  652 |  +27.68  160 |  St. John's (NY)
 429  Julianna LaMendola        =  +2.35      212  |   +1.42  474 |   +0.92  665 |  +16.58  463 |  Miami (OH)
 430  Breona Hurd               =  +2.34      257  |   +1.79  345 |   +0.55  980 |  +10.21  711 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Asha Sra                  =  +2.34      145  |   -0.03 1526 |   +2.37   74 |  +24.81  232 |  Tulane
 432  Payton Hull               =  +2.33      210  |   +1.27  557 |   +1.06  563 |  +14.85  521 |  Abilene Christian
 433  Jordan Hunter             =  +2.33      239  |   +1.27  558 |   +1.06  565 |   +7.31  896 |  Memphis
 434  Kylee Fox                 =  +2.33      249  |   +2.84  103 |   -0.51 2098 |  +10.62  694 |  Santa Clara
 435  Maggie Warpus             =  +2.32      169  |   +0.60 1001 |   +1.73  253 |  +10.68  690 |  Oregon St.
 436  Amber Tretter             =  +2.32      172  |   +0.63  979 |   +1.69  269 |  +20.07  355 |  Miami (OH)
 437  Jasmine Brown-Hagger      =  +2.32      151  |   +2.59  146 |   -0.27 1852 |  +30.31  108 |  Illinois
 438  Aryss Macktoon            =  +2.32      145  |   +0.93  739 |   +1.39  384 |  +22.18  296 |  Mississippi St.
 439  Clarence Djuela           =  +2.32       79  |   +0.65  957 |   +1.66  282 |  +28.16  152 |  Georgetown
 440  Natassja Kolff            =  +2.31       78  |   +0.78  851 |   +1.53  321 |  +37.42   49 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jamisyn Stinson           =  +2.31      191  |   +1.71  376 |   +0.61  924 |   +7.17  910 |  North Florida
 442  Mikaia Litza              =  +2.31      359  |   +2.31  199 |   -0.00 1556 |  +12.35  625 |  DePaul
 443  Adeang Ring               =  +2.31      158  |   +1.21  585 |   +1.10  545 |  +14.38  540 |  Virginia
 444  Amayah Garcia             =  +2.31      177  |   +1.94  297 |   +0.36 1169 |  +23.49  257 |  Washington
 445  Maia Jones                =  +2.30      250  |   +3.22   77 |   -0.92 2463 |  +10.22  710 |  Santa Clara
 446  Alyssa Sand               =  +2.30      183  |   +0.99  698 |   +1.31  427 |   +9.26  772 |  St. Thomas (MN)
 447  GiGi Gamble               =  +2.30      282  |   +1.16  618 |   +1.14  521 |  +11.46  663 |  Monmouth
 448  Divine Dibula             =  +2.29      225  |   +1.88  311 |   +0.41 1121 |  +12.80  606 |  Monmouth
 449  Tanja Valancic            =  +2.29      248  |   +1.06  662 |   +1.24  462 |   +0.63 1400 |  Washington St.
 450  Ariyana Cradle            =  +2.29      179  |   +0.89  768 |   +1.40  375 |  +26.87  183 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Mekhia Chase              =  +2.29      239  |   +1.80  340 |   +0.49 1054 |  +13.92  558 |  Fresno St.
 452  Albina Syla               =  +2.29      191  |   +1.43  470 |   +0.86  711 |  +23.08  274 |  California
 453  Raina Tomasicka           =  +2.29      240  |   +0.38 1158 |   +1.91  176 |  +12.79  609 |  New Mexico St.
 454  Kamora Pruitt             =  +2.29      177  |   +0.84  797 |   +1.44  355 |  +12.69  613 |  NC State
 455  Daniela López             =  +2.28      228  |   +0.56 1019 |   +1.72  257 |   +7.15  912 |  ETSU
 456  Jaylah Lampley            =  +2.27      327  |   +1.36  511 |   +0.91  671 |  +19.46  377 |  Rutgers
 457  Delanie Hill              =  +2.27      246  |   +2.09  255 |   +0.18 1362 |  +10.86  681 |  Rhode Island
 458  Jailyn Banks              =  +2.27      231  |   +0.23 1277 |   +2.04  139 |  +14.42  536 |  Georgia
 459  Tateyoina Harris          =  +2.27      172  |   +1.38  506 |   +0.89  680 |   +6.92  925 |  Coastal Carolina
 460  Dyani Ananiev             =  +2.27      196  |   +1.21  584 |   +1.06  568 |  +13.36  576 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Alyssa Latham             =  +2.27      177  |   +1.61  414 |   +0.66  877 |  +20.37  344 |  Virginia Tech
 462  Alana Reddy               =  +2.26      179  |   +0.61  988 |   +1.65  283 |   +7.38  890 |  Lehigh
 463  Gabby Spink               =  +2.26      183  |   +0.49 1080 |   +1.77  231 |  +13.05  592 |  Saint Louis
 464  Jillian Huerter           =  +2.25      217  |   +1.83  334 |   +0.42 1117 |   +7.74  868 |  Fairfield
 465  Kaelyn Hamilton           =  +2.25      220  |   +1.93  301 |   +0.32 1223 |  +22.24  294 |  Houston
 466  Dani Carnegie             =  +2.25      271  |   +1.37  510 |   +0.88  686 |  +18.79  393 |  Iowa
 467  Jordan Speiser            =  +2.23      286  |   +1.13  635 |   +1.11  539 |  +19.17  384 |  Oklahoma
 468  Dora Toman                =  +2.23      223  |   +1.17  612 |   +1.07  562 |  +17.95  411 |  Tulsa
 469  Meadow Roland             =  +2.23      248  |   +1.24  568 |   +0.99  617 |   +2.54 1235 |  UNLV
 470  Libby Hutton              =  +2.23      207  |   +2.30  201 |   -0.07 1631 |   +9.26  771 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Peyton Gerdes             =  +2.23      308  |   +0.93  740 |   +1.29  437 |  +11.68  656 |  High Point
 472  Nyla Brooks               =  +2.23      299  |   +2.31  200 |   -0.08 1637 |   +8.97  789 |  North Carolina
 473  Kayla Nelms               =  +2.23      144  |   +2.69  129 |   -0.46 2048 |  +31.10  101 |  Baylor
 474  Laura Vilcinskas          =  +2.22      117  |   +1.71  375 |   +0.52 1021 |  +37.18   53 |  TCU
 475  Inia Jones                =  +2.22      261  |   +2.29  205 |   -0.07 1625 |   +5.08 1044 |  Bradley
 476  Jadyn Donovan             =  +2.22       91  |   +0.58 1006 |   +1.64  289 |  +25.60  219 |  Duke
 477  Brooke Coffey             =  +2.22       92  |   +0.33 1198 |   +1.89  182 |  +39.21   33 |  Alabama
 478  Natalia Chavez            =  +2.21      117  |   +1.60  416 |   +0.61  918 |  +18.16  405 |  Abilene Christian
 479  Olivia Anderson           =  +2.21      116  |   +0.62  984 |   +1.59  304 |  +17.79  418 |  UC Santa Barbara
 480  Kaleo Anderson            =  +2.20      159  |   +0.43 1123 |   +1.77  232 |  +22.45  291 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Riley Weiss               =  +2.19      313  |   +2.10  250 |   +0.09 1460 |   +4.14 1125 |  Columbia
 482  Emilee Skinner            =  +2.19      163  |   +1.04  669 |   +1.15  511 |  +17.28  437 |  Duke
 483  Olivia Hamlin             =  +2.19      302  |   +2.32  194 |   -0.13 1720 |  +17.05  447 |  BYU
 484  Averie Lower              =  +2.19      152  |   +1.31  540 |   +0.88  685 |  +25.69  215 |  Arizona St.
 485  Allie Turner              =  +2.19      325  |   +0.77  857 |   +1.41  368 |   +7.61  878 |  Gonzaga
 486  Ana Pinheiro              =  +2.18      195  |   +1.40  481 |   +0.78  772 |  +16.87  454 |  Idaho
 487  Ja'Quoia Jones-Brown      =  +2.18      182  |   +1.20  593 |   +0.99  621 |  +14.62  527 |  James Madison
 488  Brooklynn Haywood         =  +2.18      241  |   +1.75  357 |   +0.43 1106 |  +15.78  490 |  Oregon
 489  Saniyah King              =  +2.18      231  |   -0.45 1939 |   +2.63   50 |   +4.71 1074 |  Seton Hall
 490  Thalia Shepard            =  +2.18      229  |   -0.02 1517 |   +2.20  105 |   +1.96 1286 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Tootie Lockett            =  +2.17      204  |   +1.25  567 |   +0.93  662 |  +17.85  414 |  Mississippi St.
 492  Maggie Mendelson          =  +2.17      183  |   -0.43 1913 |   +2.60   52 |   +8.90  795 |  Pepperdine
 493  Skylar Forbes             =  +2.17      286  |   +1.65  399 |   +0.52 1019 |  +15.03  517 |  West Virginia
 494  Emily McElmurry           =  +2.16      200  |   +1.58  421 |   +0.58  958 |   +6.19  970 |  Eastern Wash.
 495  Aubrey Beckham            =  +2.16      243  |   +0.10 1397 |   +2.06  138 |  +17.26  438 |  Georgia
 496  Raegan McCowan            =  +2.16      317  |   +2.22  221 |   -0.06 1621 |  +19.33  379 |  Houston
 497  Anya McKenzie             =  +2.16      115  |   +1.41  479 |   +0.75  803 |  +19.19  383 |  New Hampshire
 498  Sophie Swanson            =  +2.16      266  |   +2.25  212 |   -0.09 1657 |   +2.38 1250 |  Dayton
 499  Kailyn Fields             =  +2.15      233  |   +1.06  666 |   +1.10  544 |   +4.30 1114 |  Radford
 500  Kelsey Joens              =  +2.15      244  |   +0.79  850 |   +1.37  395 |   +2.17 1264 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Clare Coyle               =  +2.15      291  |   +0.73  892 |   +1.43  362 |   +8.94  791 |  Furman
 502  Kate Clarke               =  +2.15      343  |   +1.41  480 |   +0.75  808 |  +12.81  603 |  DePaul
 503  Jordin Blackmon           =  +2.15      235  |   +0.97  709 |   +1.18  491 |  +17.61  424 |  Rice
 504  Addison Harris            =  +2.14      136  |   -0.48 1971 |   +2.62   51 |   +5.89  987 |  Montana St.
 505  Latazia Williamson        =  +2.14      205  |   +1.13  636 |   +1.01  601 |  +11.32  668 |  South Dakota
 506  Victoria Flores           =  +2.13       77  |   +0.50 1070 |   +1.63  291 |  +22.02  305 |  Rice
 507  Jaeden Pratt              =  +2.12      198  |   +1.29  549 |   +0.84  729 |  +19.51  374 |  Illinois St.
 508  Emma Troxell              =  +2.12      140  |   +1.18  605 |   +0.94  639 |  +17.11  444 |  Abilene Christian
 509  Vittoria Blasigh          =  +2.12      423  |   +1.92  303 |   +0.20 1348 |   +9.06  782 |  UCF
 510  Marya Boiko               =  +2.12       90  |   +0.75  876 |   +1.37  391 |  +31.60   94 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Doneelah Washington       =  +2.11      190  |   +1.15  624 |   +0.96  631 |  +19.69  368 |  Ole Miss
 512  Hailey Adams              =  +2.11      330  |   -0.09 1592 |   +2.21  103 |  +14.04  554 |  Rice
 513  Alicia Newell             =  +2.11      282  |   +1.36  521 |   +0.75  804 |   +3.82 1149 |  George Washington
 514  Alexa Kinas               =  +2.10      291  |   +0.39 1151 |   +1.71  262 |  +17.04  450 |  Tulsa
 515  EJ Bender                 =  +2.10      137  |   +2.03  269 |   +0.07 1481 |   +6.19  971 |  Villanova
 516  Khyala Ngodu              =  +2.10      237  |   +0.52 1049 |   +1.58  307 |  +15.69  496 |  West Virginia
 517  Safi Kolliegbo            =  +2.09      253  |   +1.33  531 |   +0.76  787 |   +3.61 1168 |  Delaware
 518  Adora Nwude               =  +2.09      152  |   +0.53 1040 |   +1.56  313 |  +17.17  440 |  Wake Forest
 519  Journee Hampton           =  +2.09      211  |   +1.15  620 |   +0.93  655 |   +6.32  959 |  UT Arlington
 520  Jenessa Cotton            =  +2.07      121  |   +0.26 1245 |   +1.81  205 |  +16.31  475 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Marley Washenitz          =  +2.07      194  |   +1.94  298 |   +0.13 1424 |   +4.70 1075 |  UNLV
 522  Jamison Philip            =  +2.07      121  |   +0.46 1100 |   +1.61  298 |   +9.25  773 |  Montana St.
 523  Kristina Ouimette         =  +2.07      221  |   +2.18  232 |   -0.11 1681 |   +5.80  996 |  Green Bay
 524  Taliyah Logwood           =  +2.07      151  |   +1.85  327 |   +0.21 1329 |  +13.76  562 |  Temple
 525  Bri Robinson              =  +2.06      166  |   +1.29  551 |   +0.78  770 |  +15.15  514 |  South Dakota
 526  Nylah Wilson              =  +2.06      151  |   +0.88  780 |   +1.19  490 |  +19.00  387 |  West Virginia
 527  Aniah Alexis              =  +2.06      317  |   +0.57 1013 |   +1.48  333 |  +14.47  532 |  Rice
 528  Lilly Williams            =  +2.06      100  |   +1.41  477 |   +0.64  891 |  +30.59  105 |  Michigan St.
 529  Shayla Smith              =  +2.06      242  |   +0.94  736 |   +1.12  530 |  +10.06  719 |  Temple
 530  Brilee Price              =  +2.05      125  |   +0.81  825 |   +1.24  457 |  +17.05  448 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Jalynn Bristow            =  +2.04      310  |   +0.11 1384 |   +1.93  171 |  +12.89  599 |  Texas Tech
 532  Ellie Brueggemann         =  +2.04      153  |   +2.26  209 |   -0.22 1802 |  +26.67  191 |  Oklahoma St.
 533  Koko Akridge              =  +2.03      281  |   -0.07 1567 |   +2.10  133 |  +10.10  716 |  Sacramento St.
 534  Heidi Williams            =  +2.03      260  |   +1.17  610 |   +0.86  709 |   +8.92  792 |  UMBC
 535  Abbey Schreacke           =  +2.03      146  |   +1.59  420 |   +0.44 1099 |  +15.64  500 |  Missouri
 536  Sydney Bass               =  +2.02      175  |   +0.66  949 |   +1.37  394 |   +9.99  722 |  Loyola Maryland
 537  Sharni Reisinger          =  +2.02      160  |   +0.09 1410 |   +1.94  169 |  +16.62  462 |  Davidson
 538  Destiny Agubata           =  +2.02      275  |   +2.27  207 |   -0.25 1833 |   +8.13  841 |  Georgetown
 539  Lani Smallwood            =  +2.02       96  |   +0.79  848 |   +1.24  461 |  +27.30  166 |  Mississippi St.
 540  Paloma Garcia Rosado      =  +2.02      174  |   +0.23 1272 |   +1.78  221 |   +5.92  985 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Ally Sweeney              =  +2.02      346  |   +2.20  222 |   -0.18 1759 |  +11.78  654 |  Richmond
 542  Zania Socka-Nguemen       =  +2.02      237  |   +1.04  671 |   +0.98  626 |  +19.51  373 |  Indiana
 543  Jordan Marshall           =  +2.01      226  |   +0.34 1183 |   +1.67  280 |  +14.19  548 |  Louisiana Tech
 544  Natalie Wetzel            =  +2.01      156  |   +1.61  415 |   +0.40 1140 |  +26.75  190 |  Miami (FL)
 545  Ashley Knox               =  +2.00       88  |   +1.62  408 |   +0.37 1163 |  +21.91  311 |  Auburn
 546  Ann Zachariah             =  +2.00      226  |   +1.44  465 |   +0.56  972 |  +13.06  591 |  VCU
 547  Danielle Osho             =  +1.99      233  |   +0.72  898 |   +1.27  446 |  +12.00  643 |  Auburn
 548  Clare Valentine           =  +1.99      245  |   +0.38 1157 |   +1.61  297 |   +7.30  897 |  Idaho St.
 549  LaNae' Corbett            =  +1.99      169  |   +0.03 1462 |   +1.96  158 |  +10.12  715 |  Elon
 550  Grace Kingery             =  +1.99      329  |   +0.91  756 |   +1.08  553 |   -4.71 1838 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Tiara Thompson            =  +1.99      121  |   -0.24 1723 |   +2.23  101 |  +20.19  349 |  UNCW
 552  Maya Foz                  =  +1.98      208  |   +1.00  691 |   +0.98  622 |   +7.57  879 |  Grand Canyon
 553  Lauren Johnson            =  +1.98      200  |   -0.01 1514 |   +2.00  151 |   +4.92 1059 |  Utah Valley
 554  Mallory Heyer             =  +1.98      289  |   +2.06  264 |   -0.08 1638 |  +16.90  453 |  Oregon
 555  Carmen Richardson         =  +1.98      176  |   -1.18 2560 |   +3.16   15 |   +6.69  939 |  ETSU
 556  Dasha Biriuk              =  +1.98       79  |   +1.01  686 |   +0.96  632 |  +18.71  398 |  Grand Canyon
 557  Landon Forbes             =  +1.97      157  |   +1.47  456 |   +0.51 1036 |  +12.63  615 |  Missouri St.
 558  Kyiah Prestridge          =  +1.97      214  |   +1.63  404 |   +0.34 1202 |  +16.15  481 |  Arkansas
 559  Tutu Clayton              =  +1.97      295  |   +1.06  665 |   +0.91  669 |   +9.34  765 |  UIC
 560  Kyra Anderson             =  +1.97      163  |   +1.20  591 |   +0.77  783 |  +25.26  225 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Ella Weaver               =  +1.96      248  |   +0.66  945 |   +1.29  438 |   +4.54 1092 |  Toledo
 562  Marley Bell               =  +1.95      129  |   +1.80  344 |   +0.16 1387 |   +9.42  760 |  Bethune-Cookman
 563  Alexia Bujold             =  +1.95      269  |   +0.81  826 |   +1.14  523 |   +6.30  962 |  UAlbany
 564  Kristen McMillan          =  +1.95      190  |   +0.60  997 |   +1.34  410 |  +13.24  582 |  Indiana St.
 565  London Weaver             =  +1.95      153  |   +0.34 1180 |   +1.60  299 |  +15.68  498 |  Chattanooga
 566  Kate Hollifield           =  +1.95      218  |   +0.97  714 |   +0.98  625 |  +12.94  598 |  Western Caro.
 567  Laura Williams            =  +1.94      137  |   +0.47 1098 |   +1.48  339 |  +22.90  279 |  Southern California
 568  Aina Cargol               =  +1.94      288  |   +0.52 1051 |   +1.43  363 |  +11.33  667 |  San Francisco
 569  Allison Heathcock         =  +1.94      257  |   +0.11 1385 |   +1.83  199 |   +5.39 1019 |  Creighton
 570  Nyadieng Yiech            =  +1.94      273  |   +1.19  596 |   +0.75  807 |   +6.13  973 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Addy Brown                =  +1.94      180  |   +0.97  706 |   +0.96  633 |  +19.67  371 |  UCLA
 572  Karina Bystry             =  +1.93      187  |   +0.80  837 |   +1.13  525 |  +24.11  251 |  Butler
 573  Riley Makalusky           =  +1.93      135  |   +1.74  360 |   +0.18 1360 |  +18.69  400 |  Tennessee
 574  Yasmeen Schmidt           =  +1.93      134  |   +1.34  526 |   +0.59  938 |  +12.14  632 |  Grand Canyon
 575  Rachel Wirts              =  +1.92       81  |   +0.44 1115 |   +1.48  336 |  +13.07  590 |  Villanova
 576  Kaylah Turner             =  +1.92      236  |   +2.44  166 |   -0.52 2107 |   +9.17  776 |  Temple
 577  Jasmine Bascoe            =  +1.92      370  |   +2.16  237 |   -0.24 1822 |   +0.87 1375 |  Villanova
 578  Jaida Civil               =  +1.92      219  |   +0.76  869 |   +1.16  509 |  +17.14  441 |  Ole Miss
 579  Olivia Klanac             =  +1.91      210  |   +3.02   93 |   -1.10 2596 |   +4.36 1106 |  Coastal Carolina
 580  Cyanne Coe                =  +1.91      205  |   +0.56 1022 |   +1.36  400 |   +8.47  822 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Grace Mbugua              =  +1.91      109  |   +0.65  963 |   +1.26  449 |  +33.29   80 |  Louisville
 582  Jami Hill                 =  +1.91      145  |   +1.66  393 |   +0.25 1296 |  +28.49  143 |  Pittsburgh
 583  Savi Mi                   =  +1.91      157  |   +1.33  529 |   +0.57  961 |  +14.19  549 |  San Francisco
 584  Emilie Bessell            =  +1.91      196  |   +1.12  639 |   +0.79  759 |  +11.55  660 |  Davidson
 585  Aubrey Shaw               =  +1.91      170  |   +0.15 1346 |   +1.76  236 |   +8.51  819 |  Harvard
 586  Kendall Puryear           =  +1.91      276  |   +0.73  886 |   +1.17  497 |  +10.13  714 |  South Fla.
 587  Jianna Morris             =  +1.90      305  |   +1.88  314 |   +0.03 1530 |  +12.71  612 |  Arkansas
 588  Brianna McDermott         =  +1.90      173  |   +1.40  482 |   +0.50 1043 |   +3.60 1170 |  Holy Cross
 589  Lizzy Spaight             =  +1.90       98  |   +0.68  933 |   +1.22  470 |  +29.29  129 |  Texas
 590  Ashanti Fox               =  +1.89      256  |   +1.36  516 |   +0.53 1001 |   +5.07 1045 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Taylor Wilson             =  +1.89      263  |   +0.67  939 |   +1.22  472 |   +4.95 1055 |  Army West Point
 592  Gianna Smith              =  +1.89       85  |   +1.07  660 |   +0.82  745 |  +22.12  301 |  Colorado St.
 593  Kinley Asp                =  +1.88      273  |   +1.34  528 |   +0.54  988 |   +4.13 1126 |  Marquette
 594  Jaliya Davis              =  +1.88      266  |   +1.40  484 |   +0.47 1074 |   +8.97  790 |  Kansas
 595  Louann Battiston          =  +1.87      340  |   +0.06 1431 |   +1.81  204 |  +13.49  570 |  Rice
 596  Mariah Clayton            =  +1.86      212  |   +1.43  472 |   +0.44 1104 |  +13.36  578 |  Southern Miss.
 597  Halli Poock               =  +1.86      326  |   +2.96   96 |   -1.09 2592 |   +9.04  784 |  Murray St.
 598  Lily Zeinstra             =  +1.86      280  |   +1.45  462 |   +0.40 1134 |   -0.39 1485 |  FGCU
 599  Aniah Smith               =  +1.85      152  |   +2.03  268 |   -0.18 1753 |   +4.73 1071 |  Jacksonville
 600  Macie Mays                =  +1.85      226  |   +0.99  697 |   +0.86  707 |   +8.56  814 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  GiGi Battle               =  +1.85      132  |   +1.95  294 |   -0.11 1683 |  +23.36  263 |  Indiana
 602  Lauryn Madsen             =  +1.84      203  |   +0.83  814 |   +1.01  600 |   +6.37  954 |  UC Irvine
 603  Tyreona Sibley            =  +1.84      187  |   +1.27  559 |   +0.58  956 |  +17.04  449 |  Georgia
 604  Amaya Stewart             =  +1.84      196  |   +1.70  378 |   +0.14 1407 |  +10.56  696 |  Rhode Island
 605  Sophie Burrows            =  +1.84      160  |   +1.96  291 |   -0.12 1703 |  +13.20  585 |  North Carolina
 606  Alyssa Ervin              =  +1.84      304  |   +1.38  503 |   +0.46 1081 |   +8.67  809 |  Furman
 607  Leyre Urdiain             =  +1.84       87  |   +0.90  765 |   +0.94  642 |  +25.77  212 |  Georgia Tech
 608  Breanna Williams          =  +1.84      150  |   +1.96  290 |   -0.13 1708 |   +9.52  754 |  Arizona
 609  Queen Ikhiuwu             =  +1.84      140  |   +0.12 1364 |   +1.71  261 |  +14.44  535 |  Rhode Island
 610  Gabby Grantham-Medley     =  +1.83      210  |   +2.06  263 |   -0.24 1821 |   +7.99  855 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Riley Grohman             =  +1.82      156  |   +1.12  638 |   +0.71  838 |  +13.10  588 |  Abilene Christian
 612  Rebecca Donnelly          =  +1.82      249  |   +2.01  279 |   -0.18 1758 |   +4.67 1080 |  UC Davis
 613  Logyn Greer               =  +1.82      209  |   +0.63  977 |   +1.19  487 |  +13.59  569 |  Colorado
 614  Kinley Lewis              =  +1.82      145  |   +0.24 1263 |   +1.58  306 |  +12.79  608 |  James Madison
 615  Florence Dallow           =  +1.82      143  |   +0.52 1045 |   +1.30  435 |  +17.84  415 |  Portland
 616  Lauryn Swann              =  +1.82      143  |   +0.32 1201 |   +1.50  330 |  +26.85  184 |  Rutgers
 617  Tayla Thomas              =  +1.81      152  |   +1.76  354 |   +0.05 1504 |  +20.56  340 |  Minnesota
 618  Natalya Hodge             =  +1.81      204  |   +0.42 1133 |   +1.39  381 |  +13.64  566 |  Missouri
 619  Myanna Hatchette          =  +1.80      300  |   +0.70  908 |   +1.10  543 |   +4.88 1060 |  Siena
 620  Dymonique Maxie           =  +1.80      179  |   +1.04  672 |   +0.76  789 |   +7.91  858 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Ja'naya Meyers            =  +1.80      147  |   +1.40  486 |   +0.40 1142 |  -11.68 2304 |  Morgan St.
 622  Brooke Zartman            =  +1.80      120  |   -0.38 1855 |   +2.18  110 |  +22.72  284 |  Miami (OH)
 623  Channah Gannon            =  +1.80      148  |   +0.16 1330 |   +1.63  290 |   -3.29 1705 |  Southern Ind.
 624  Sarah Rambus              =  +1.79      244  |   +1.10  646 |   +0.69  857 |  +14.29  544 |  Syracuse
 625  Olivia Jones              =  +1.79      267  |   +1.27  556 |   +0.52 1018 |  +22.06  303 |  Vanderbilt
 626  Trynce Taylor             =  +1.79      171  |   -0.74 2217 |   +2.53   57 |  +13.82  561 |  James Madison
 627  Eva Hamlil                =  +1.78      184  |   +0.88  777 |   +0.90  672 |  +11.94  648 |  New Mexico St.
 628  Madison Naro              =  +1.78      203  |   +0.73  883 |   +1.04  579 |  +10.63  693 |  UC Santa Barbara
 629  Samirah Mamoudou          =  +1.77      165  |   +1.62  412 |   +0.16 1390 |   +3.16 1191 |  Jacksonville
 630  Jess Ross                 =  +1.77      213  |   +1.01  683 |   +0.76  796 |   +0.67 1398 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Zachara Perkins           =  +1.76      351  |   +1.43  466 |   +0.33 1213 |  +16.40  472 |  Rutgers
 632  Juliann Woodard           =  +1.76      368  |   +0.38 1156 |   +1.37  388 |   +9.45  758 |  High Point
 633  MacKenzie Givens          =  +1.76      202  |   +1.39  495 |   +0.36 1164 |   +6.32  960 |  Marquette
 634  Molly Lavin               =  +1.75      197  |   +0.99  699 |   +0.77  785 |   +5.88  989 |  Drexel
 635  Ksenija Scepanovic        =  +1.75      270  |   +0.56 1020 |   +1.19  485 |   +3.95 1141 |  Seton Hall
 636  Abigail Wright            =  +1.75      319  |   +1.24  574 |   +0.52 1027 |   +4.68 1079 |  Harvard
 637  Kennedy Austin            =  +1.75      236  |   +1.20  592 |   +0.55  982 |   +9.03  787 |  UMBC
 638  Ja'Kyah Smith             =  +1.75      224  |   +0.64  968 |   +1.10  541 |  +20.55  341 |  Tulane
 639  Kendall Hendrix           =  +1.74      185  |   +0.30 1220 |   +1.44  356 |   +2.95 1206 |  Loyola Chicago
 640  Alexis Bordas             =  +1.73      103  |   +0.35 1173 |   +1.38  387 |  +27.12  170 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Emma Broliron             =  +1.72      121  |   +0.29 1228 |   +1.44  358 |  +23.46  259 |  Michigan St.
 642  Torin Rogers              =  +1.71      186  |   +0.03 1464 |   +1.69  271 |   +7.05  919 |  App State
 643  Elisabeth Aegisdottir     =  +1.70      168  |   +0.59 1004 |   +1.12  531 |   +2.41 1248 |  Liberty
 644  Heather Baymon            =  +1.69      218  |   +1.67  392 |   +0.03 1529 |   +0.32 1427 |  Northern Colo.
 645  Deborah Davenport         =  +1.69      104  |   +0.02 1475 |   +1.67  277 |  +25.81  211 |  Arizona St.
 646  Syvannah Dawson           =  +1.69      148  |   +0.76  866 |   +0.93  656 |  +17.69  422 |  St. John's (NY)
 647  Taylor Young              =  +1.69      286  |   +1.78  351 |   -0.09 1650 |   +4.64 1085 |  Oregon St.
 648  Daejah Richmond           =  +1.69      229  |   +0.52 1044 |   +1.17  502 |   +7.76  866 |  Memphis
 649  Mya Moore                 =  +1.69      266  |   +0.79  846 |   +0.90  676 |   +5.09 1043 |  Creighton
 650  Julia Dalan               =  +1.69      171  |   +0.46 1103 |   +1.23  465 |  +15.28  512 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Maddy Skorupski           =  +1.68      319  |   +1.99  282 |   -0.31 1905 |   +3.75 1155 |  Green Bay
 652  Camryn Runner             =  +1.68      267  |   +1.29  547 |   +0.39 1148 |  +13.71  565 |  Colorado St.
 653  Alonya Waldon             =  +1.68      125  |   +2.18  231 |   -0.49 2078 |   +8.33  830 |  North Florida
 654  Emma Schoen               =  +1.68      126  |   +1.75  358 |   -0.07 1624 |  +17.43  432 |  Richmond
 655  Dani Ceseretti            =  +1.68      275  |   +1.89  308 |   -0.22 1797 |   +1.75 1302 |  Villanova
 656  Arianna Roberson          =  +1.68      141  |   +0.97  707 |   +0.70  841 |  +16.54  466 |  Duke
 657  Zyanna Walker             =  +1.68      233  |   +0.54 1032 |   +1.14  522 |  +13.43  572 |  Colorado
 658  Aleah Snead               =  +1.67      184  |   +1.14  628 |   +0.53 1000 |   +1.01 1366 |  Saint Joseph's
 659  Caitlin Kramer            =  +1.67      265  |   +0.68  930 |   +0.99  619 |  +14.32  543 |  Colorado St.
 660  Ashley Singhateh          =  +1.67      271  |   +1.87  316 |   -0.21 1782 |   +7.40  889 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Lyriq Mastin              =  +1.67      158  |   +0.20 1308 |   +1.47  342 |   +3.26 1182 |  Tennessee Tech
 662  Jasleen Green             =  +1.66      230  |   +1.94  299 |   -0.28 1867 |   +3.45 1176 |  Arizona
 663  Jasmyn Cooper-Derba       =  +1.66      336  |   +2.36  185 |   -0.70 2284 |   +4.52 1094 |  Northwestern
 664  Amy Terrian               =  +1.66      193  |   +0.22 1283 |   +1.43  360 |  +20.71  331 |  Michigan St.
 665  Jadyn Atchison            =  +1.66      167  |   +1.49  445 |   +0.17 1378 |   +7.12  915 |  App State
 666  Kaety L'Amoreaux          =  +1.65      305  |   +1.72  367 |   -0.07 1630 |   +5.14 1036 |  Fairfield
 667  Desrae Kyles              =  +1.65      124  |   +0.70  917 |   +0.95  637 |  +16.43  468 |  Ole Miss
 668  Eve Alexander             =  +1.65      135  |   +0.77  860 |   +0.88  692 |   +5.65 1006 |  FGCU
 669  Lala Woods                =  +1.65      171  |   +1.12  637 |   +0.53 1008 |   +7.00  923 |  Maine
 670  Jasia Ross                =  +1.64      102  |   -0.05 1551 |   +1.70  267 |  +15.54  506 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Sa'Mya Wyatt              =  +1.64      210  |   +1.10  648 |   +0.54  990 |  +16.16  480 |  St. John's (NY)
 672  Aniya Hooker              =  +1.64      260  |   +2.11  247 |   -0.48 2058 |   +8.62  810 |  Santa Clara
 673  Lily Carmody              =  +1.64      322  |   +1.39  496 |   +0.25 1294 |   +5.10 1041 |  Northwestern
 674  Caliyah DeVillasee        =  +1.64      288  |   +1.29  546 |   +0.34 1192 |   +5.95  982 |  Cincinnati
 675  Carmen Morales Romero     =  +1.63      144  |   +1.45  461 |   +0.18 1364 |  +14.74  524 |  Southern Ill.
 676  Alice Veilleux            =  +1.63      280  |   +1.45  463 |   +0.18 1366 |   +1.03 1365 |  Bradley
 677  Sitaya Fagan              =  +1.63      128  |   +1.48  448 |   +0.15 1404 |  +26.80  187 |  Southern California
 678  TaTianna Stovall          =  +1.63      173  |   +1.30  545 |   +0.33 1218 |  +11.98  645 |  Chattanooga
 679  Allison Kaminski          =  +1.63       83  |   +1.26  560 |   +0.36 1168 |   -4.70 1837 |  FDU
 680  Sylvie Jackson            =  +1.62       78  |   +0.35 1176 |   +1.27  443 |  +19.81  364 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Ava Uhrich                =  +1.62      257  |   +1.23  578 |   +0.39 1149 |   +3.21 1189 |  Southern Utah
 682  Dionna Gray               =  +1.62      133  |   -0.78 2244 |   +2.40   69 |   +8.35  828 |  Arizona
 683  Chelby Jordan             =  +1.61      299  |   +1.77  352 |   -0.16 1736 |   -5.22 1872 |  Belmont
 684  La'Nya Foster             =  +1.61      236  |   +2.74  120 |   -1.13 2615 |   +8.49  821 |  Georgia Tech
 685  Bonnie Deas               =  +1.61      162  |   -0.13 1617 |   +1.73  250 |  +20.04  360 |  UCLA
 686  Kimora Fields             =  +1.61      143  |   +1.25  565 |   +0.36 1175 |  +18.20  404 |  Clemson
 687  Emma Risch                =  +1.60      201  |   +1.13  632 |   +0.47 1079 |  +17.96  410 |  Florida St.
 688  Paris Gilmore             =  +1.60       85  |   +0.86  786 |   +0.74  815 |  +12.74  611 |  Marshall
 689  Olivia Downs              =  +1.60      213  |   +0.54 1028 |   +1.06  569 |   +9.33  767 |  South Dakota
 690  Ines Noguero              =  +1.60      219  |   +0.94  737 |   +0.66  875 |   +3.05 1197 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Lucile Jerome             =  +1.59      298  |   +2.11  249 |   -0.52 2100 |   +7.25  902 |  Xavier
 692  Ava Miles                 =  +1.59      112  |   +1.14  629 |   +0.45 1090 |  +29.42  127 |  Nebraska
 693  Ariel Little              =  +1.59      173  |   -0.19 1684 |   +1.78  226 |  +12.09  635 |  Stony Brook
 694  Hannah Wickstrom          =  +1.59      289  |   +1.73  365 |   -0.14 1725 |   +9.14  777 |  Purdue
 695  Ella Bobe                 =  +1.59      144  |   +1.02  679 |   +0.56  970 |   -3.89 1765 |  Southern Ind.
 696  Michaela Fairwell         =  +1.58      118  |   +1.96  292 |   -0.38 1979 |  +14.19  550 |  UC San Diego
 697  Chloe Spreen              =  +1.58      121  |   +0.61  992 |   +0.97  629 |  +17.06  446 |  Illinois St.
 698  Tyi Skinner               =  +1.58      221  |   +1.09  651 |   +0.48 1059 |  +13.36  579 |  Syracuse
 699  Emilija Dakic             =  +1.57      104  |   +0.75  877 |   +0.82  746 |  +20.63  338 |  Iowa St.
 700  Camryn Tade               =  +1.56      302  |   +1.35  522 |   +0.21 1336 |   +4.07 1130 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Edessa Noyan              =  +1.56      103  |   +1.36  518 |   +0.20 1345 |  +29.61  122 |  Nebraska
 702  Caya Smith                =  +1.56      231  |   +1.23  576 |   +0.33 1217 |  +22.17  297 |  Oklahoma
 703  Louis Volker              =  +1.55      305  |   +1.87  317 |   -0.31 1916 |  +12.45  622 |  DePaul
 704  Kyla Bryant               =  +1.55      186  |   +0.78  852 |   +0.77  781 |   +3.61 1169 |  Ga. Southern
 705  Saroiya Ajomale           =  +1.55      246  |   +1.21  583 |   +0.34 1196 |   +9.57  752 |  Indiana St.
 706  Kayla King                =  +1.55      172  |   +0.43 1126 |   +1.12  528 |  +17.37  435 |  Houston
 707  Ella Riggs                =  +1.55      122  |   +0.90  764 |   +0.65  886 |   -2.90 1679 |  Oakland
 708  Orlagh Gormley            =  +1.55      299  |   +1.51  437 |   +0.03 1521 |   -0.54 1498 |  Providence
 709  Darrionna Howard          =  +1.54      159  |   +1.10  647 |   +0.44 1095 |   -4.66 1833 |  N.C. A&T
 710  Destiny Thomas            =  +1.54      123  |   +2.09  254 |   -0.56 2141 |  +15.19  513 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Evie Bruce                =  +1.54      104  |   +0.71  904 |   +0.82  742 |  +17.69  421 |  Chattanooga
 712  Tristen Taylor            =  +1.54      210  |   +0.78  853 |   +0.75  799 |   +9.76  735 |  Temple
 713  Erica Gribble             =  +1.54       77  |   +1.48  449 |   +0.06 1494 |  +24.39  244 |  Virginia
 714  Whitley Rogers            =  +1.54      193  |   +1.39  493 |   +0.14 1408 |  +13.39  575 |  Arkansas
 715  Anisa Akinola             =  +1.53      157  |   -0.78 2248 |   +2.31   83 |   +2.49 1240 |  Queens (NC)
 716  Rhian Stokes              =  +1.53      118  |   -0.19 1689 |   +1.72  254 |   +3.79 1150 |  Saint Joseph's
 717  Emmie Streams-Stevens     =  +1.53      155  |   +1.49  444 |   +0.03 1523 |   -1.31 1560 |  Maine
 718  Tzoana Tampakou           =  +1.52      189  |   +0.24 1267 |   +1.28  440 |  +11.99  644 |  Kansas St.
 719  Lilyana Fontcha           =  +1.52      162  |   +0.05 1441 |   +1.47  343 |  +12.46  621 |  New Mexico St.
 720  Blair Baugus              =  +1.52      312  |   -0.01 1501 |   +1.52  323 |   +3.74 1157 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Elisa Mevius              =  +1.51      303  |   +1.33  533 |   +0.18 1363 |   +3.55 1173 |  Green Bay
 722  Gina Davorija             =  +1.51      262  |   +3.41   64 |   -1.90 2932 |  +12.37  623 |  DePaul
 723  Maya Braxton-Young        =  +1.51      206  |   +0.92  747 |   +0.58  949 |   +9.90  727 |  New Hampshire
 724  Lydia Chatira             =  +1.50      351  |   +1.40  488 |   +0.11 1446 |   +4.32 1110 |  Harvard
 725  Teigh Yeast               =  +1.50      332  |   +0.26 1248 |   +1.25  454 |   +4.20 1120 |  Robert Morris
 726  Sammie Wagner             =  +1.50      246  |   +1.86  322 |   -0.36 1957 |   +4.88 1061 |  San Diego
 727  Brooke Bender             =  +1.50       97  |   +0.62  982 |   +0.88  691 |  +10.81  685 |  Villanova
 728  Mady Cartwright           =  +1.50      231  |   +0.51 1060 |   +0.99  615 |  +16.62  461 |  Tulsa
 729  Kortney Doman             =  +1.50      267  |   +0.23 1279 |   +1.27  448 |   +2.86 1212 |  Southern Utah
 730  Elena Alvarez Castellanos =  +1.50      190  |   +0.28 1232 |   +1.22  471 |   +8.82  799 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Erin Condron              =  +1.49      218  |   +0.24 1269 |   +1.26  450 |   +3.75 1156 |  UC San Diego
 732  Emma Leon                 =  +1.49       88  |   +1.36  514 |   +0.13 1423 |   +7.74  867 |  Liberty
 733  Grace Oliver              =  +1.49      219  |   +1.20  589 |   +0.29 1247 |   +4.79 1070 |  Boston College
 734  Júlia Garcia Roig         =  +1.49      249  |   +0.24 1260 |   +1.25  453 |   +3.68 1165 |  Drexel
 735  Cassidy Geddes            =  +1.49      225  |   -0.46 1946 |   +1.95  164 |   +6.47  949 |  William & Mary
 736  Fiona Hastick             =  +1.49      274  |   +0.65  956 |   +0.83  731 |   +3.98 1137 |  Army West Point
 737  Jocelyn Land              =  +1.49      150  |   +1.38  504 |   +0.11 1443 |   +2.15 1269 |  Montana
 738  Shelby Bowman             =  +1.48      154  |   +1.50  440 |   -0.03 1580 |   +4.46 1099 |  Western Ill.
 739  Anna Shreeve              =  +1.48      170  |   -0.53 2013 |   +2.01  145 |   +5.97  978 |  Utah Valley
 740  Yu Han Lin                =  +1.48      243  |   +1.03  674 |   +0.45 1094 |   +2.50 1238 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Rayna Williams            =  +1.48      152  |   -0.71 2190 |   +2.19  107 |   -3.00 1688 |  A&M-Corpus Christi
 742  Alicia Courthiau          =  +1.47      265  |   +1.74  361 |   -0.27 1856 |  +11.88  651 |  Wisconsin
 743  Mary Hollensteiner        =  +1.47      165  |   +0.44 1119 |   +1.03  589 |   +8.67  808 |  Harvard
 744  Keslyn Secrist            =  +1.47      280  |   +1.68  386 |   -0.22 1798 |   +9.30  768 |  Murray St.
 745  Aniss Tagayi              =  +1.47      230  |   +1.28  553 |   +0.19 1358 |   -3.43 1719 |  Ball St.
 746  Alyssa Jackson            =  +1.47      162  |   +1.05  667 |   +0.41 1123 |   +6.65  941 |  San Diego St.
 747  Ivana Krajina             =  +1.46      105  |   +0.16 1333 |   +1.31  431 |  +21.10  325 |  LMU (CA)
 748  Erica Finney              =  +1.46      144  |   +1.66  398 |   -0.20 1772 |  +13.39  573 |  LMU (CA)
 749  Harmonie Ware             =  +1.46      140  |   +0.43 1122 |   +1.02  594 |  +16.22  477 |  Georgia
 750  Brittany Harshaw          =  +1.45      247  |   +0.69  920 |   +0.76  792 |   +9.94  724 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Marissa Gingrich          =  +1.45      114  |   +0.06 1436 |   +1.39  380 |  +15.55  505 |  NJIT
 752  Ashna Tambe               =  +1.45       77  |   +0.79  845 |   +0.66  879 |  +14.92  519 |  Penn
 753  Dominique Nesland         =  +1.44      176  |   +1.58  423 |   -0.13 1719 |   +0.45 1410 |  Montana
 754  Olivia Johnston           =  +1.44      188  |   +0.40 1145 |   +1.04  578 |   +4.86 1064 |  Lehigh
 755  Paulina Hernandez         =  +1.44      190  |   +1.09  649 |   +0.35 1186 |   +4.65 1084 |  Youngstown St.
 756  Joy Egbuna                =  +1.43       91  |   +0.87  785 |   +0.57  968 |  +24.53  240 |  Florida St.
 757  Lauren Whittaker          =  +1.43      265  |   +0.81  834 |   +0.62  907 |   +6.74  935 |  Gonzaga
 758  Awa Fane                  =  +1.43       94  |   +0.84  800 |   +0.58  944 |  +16.71  459 |  Stony Brook
 759  Kayla Cooper              =  +1.43      291  |   +0.94  733 |   +0.49 1058 |   +8.43  825 |  Southern Ill.
 760  Vivien Nejašmić           =  +1.41      181  |   -0.43 1908 |   +1.84  197 |   +1.23 1343 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Ines Garcia Monje         =  +1.41      131  |   +0.47 1099 |   +0.94  640 |   +9.73  738 |  Davidson
 762  Hayleigh Breland          =  +1.41      257  |   +1.37  509 |   +0.04 1512 |  +10.64  692 |  Southern Miss.
 763  Elina Aarnisalo           =  +1.40      151  |   +1.43  471 |   -0.02 1579 |  +15.49  507 |  UCLA
 764  Chrysta Narcisse          =  +1.40      221  |   +0.05 1442 |   +1.35  404 |  +11.12  674 |  Southern Miss.
 765  Kamie Ellis               =  +1.40      138  |   +1.46  459 |   -0.05 1611 |   +5.83  994 |  Ohio
 766  Eva Ruse                  =  +1.40      259  |   +1.88  315 |   -0.47 2055 |   +4.32 1111 |  San Diego
 767  Magdalena Winter          =  +1.40      193  |   -0.15 1638 |   +1.54  320 |   +9.66  748 |  UIC
 768  Grace Ndubueze            =  +1.40       81  |   -0.17 1656 |   +1.56  310 |  +23.86  255 |  Mississippi St.
 769  Martina Boba              =  +1.40      170  |   +0.33 1189 |   +1.06  564 |  +10.84  683 |  Bryant
 770  Lilly Taulelei            =  +1.39      160  |   +0.70  914 |   +0.69  852 |  +15.78  491 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Edie Clarke               =  +1.39      213  |   -0.45 1931 |   +1.84  198 |  +13.23  583 |  Clemson
 772  Layla Davis               =  +1.39       91  |   +1.01  687 |   +0.38 1159 |   -5.41 1884 |  Northern Ariz.
 773  Baylee Lowder             =  +1.39      170  |   +0.75  873 |   +0.64  897 |   +3.71 1161 |  Coastal Carolina
 774  Xamiya Walton             =  +1.38      179  |   +1.32  537 |   +0.07 1479 |   +5.28 1026 |  Northwestern
 775  Heidur Karlsdottir        =  +1.38      146  |   +0.93  745 |   +0.45 1084 |  +16.42  470 |  Colorado St.
 776  McKenna Murphy            =  +1.38      259  |   +1.38  501 |   -0.00 1557 |  +12.81  602 |  Colorado St.
 777  McKenna Johnson           =  +1.38      222  |   +1.39  498 |   -0.01 1561 |   +4.33 1108 |  Green Bay
 778  Nasi Simmons              =  +1.38      135  |   +0.24 1266 |   +1.14  518 |   +6.44  950 |  Columbia
 779  Taija Sta. Maria          =  +1.37      209  |   +0.00 1491 |   +1.37  389 |   +4.30 1113 |  Pepperdine
 780  Ainaya Williams           =  +1.37      174  |   +0.35 1171 |   +1.02  597 |   +7.09  917 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Cristina Parrella         =  +1.37      119  |   -0.08 1578 |   +1.45  350 |   +9.06  780 |  Princeton
 782  Jailynn Brill             =  +1.37      207  |   +0.43 1129 |   +0.94  643 |   +0.69 1392 |  East Texas A&M
 783  Raevin Washington         =  +1.36      215  |   +1.15  623 |   +0.21 1339 |   +8.54  816 |  Duquesne
 784  Molly Rullo               =  +1.36      256  |   +0.73  884 |   +0.62  908 |   +2.65 1224 |  Drexel
 785  Bryn Martin               =  +1.35      131  |   +0.97  708 |   +0.38 1157 |  +22.76  281 |  Ohio St.
 786  Maggie Hutka              =  +1.35      203  |   +0.41 1139 |   +0.94  641 |   +5.25 1027 |  Idaho St.
 787  Jaecy Eggers              =  +1.35      235  |   +1.46  458 |   -0.11 1684 |   +2.54 1234 |  Eastern Wash.
 788  Trystan James             =  +1.35      218  |   +1.70  377 |   -0.35 1952 |   +0.31 1429 |  UNLV
 789  Brittani Wells            =  +1.35      255  |   +1.24  569 |   +0.10 1449 |  +12.10  634 |  Louisiana Tech
 790  Addison Carr              =  +1.34      114  |   +0.69  919 |   +0.65  889 |  +24.21  249 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kylie Buckley             =  +1.33      135  |   +0.92  751 |   +0.42 1119 |   +8.19  838 |  St. Bonaventure
 792  Taylee Chirrick           =  +1.33      165  |   -0.15 1639 |   +1.48  335 |   +2.56 1233 |  Montana St.
 793  Anna Foley                =  +1.33      152  |   +0.81  833 |   +0.53 1014 |   +3.74 1158 |  Villanova
 794  Kayla Jones               =  +1.32      212  |   +0.24 1259 |   +1.08  551 |  +12.97  597 |  LMU (CA)
 795  Malia Ruud                =  +1.32      165  |   -0.02 1518 |   +1.34  411 |   -0.64 1506 |  Washington St.
 796  Meri Kanerva              =  +1.32      319  |   +0.41 1141 |   +0.92  667 |   +6.89  927 |  Xavier
 797  Asani Ceaser              =  +1.32      170  |   +1.25  564 |   +0.07 1487 |   +4.48 1098 |  Harvard
 798  Shelley Duchemin          =  +1.31      167  |   -0.06 1565 |   +1.38  386 |   +2.16 1268 |  Seattle U
 799  Eva Agba                  =  +1.31      245  |   +0.86  791 |   +0.46 1083 |   +9.37  762 |  New Mexico St.
 800  Jada Kendrick             =  +1.31      179  |   -0.49 1987 |   +1.80  213 |   +4.64 1086 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Destiny Thomas            =  +1.30      199  |   +1.04  670 |   +0.26 1279 |   +5.62 1008 |  Memphis
 802  Caterina Piatti           =  +1.30      253  |   +1.50  442 |   -0.19 1770 |   +9.07  779 |  Virginia
 803  Avery Wagner              =  +1.30      222  |   +0.65  965 |   +0.65  883 |   +2.25 1262 |  Purdue Fort Wayne
 804  McKinley Willardson       =  +1.29      180  |   -0.71 2177 |   +2.00  150 |   +9.66  747 |  California Baptist
 805  Amelia Pfeiffer           =  +1.29      116  |   +0.48 1089 |   +0.81  749 |   +7.13  914 |  Tennessee Tech
 806  Gabriella Kelley          =  +1.29      108  |   +0.57 1012 |   +0.72  830 |  +12.36  624 |  Penn
 807  Sienna Wolfe              =  +1.29      143  |   +1.66  396 |   -0.37 1962 |   +2.79 1214 |  Wofford
 808  Keiara Curtis             =  +1.28      158  |   +0.54 1029 |   +0.74  810 |   +1.11 1359 |  New Mexico
 809  Sara Mangan               =  +1.28      220  |   +1.62  411 |   -0.33 1931 |   +9.83  732 |  Portland
 810  Lana McCarthy             =  +1.28      130  |   +0.50 1066 |   +0.78  774 |   +7.78  861 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Ja'Kahla Craft            =  +1.28      283  |   +0.11 1379 |   +1.16  504 |   +1.92 1289 |  Seton Hall
 812  Ivona Djikanovic          =  +1.28      204  |   +1.34  525 |   -0.07 1627 |   +5.10 1040 |  St. Bonaventure
 813  Sinai Douglas             =  +1.27      229  |   +1.38  502 |   -0.11 1680 |   -1.63 1585 |  FGCU
 814  Ashlyn Rean               =  +1.27      198  |   +0.60  998 |   +0.67  871 |  +12.55  619 |  Fresno St.
 815  Kennedy Umeh              =  +1.27       94  |   +0.09 1411 |   +1.18  494 |   +3.48 1174 |  Stanford
 816  Jocelyn Schiller          =  +1.27      207  |   +0.68  925 |   +0.58  946 |   +1.47 1328 |  North Dakota St.
 817  Prasayus Notoa            =  +1.27      231  |   +1.30  543 |   -0.04 1590 |  +15.71  493 |  BYU
 818  Amber Bullard             =  +1.26      192  |   +0.50 1067 |   +0.76  790 |   +6.37  955 |  Cincinnati
 819  Ande'a Cherisier          =  +1.26       83  |   +0.65  961 |   +0.61  919 |  +27.70  159 |  Pittsburgh
 820  Kynnedi Davis             =  +1.26      212  |   +0.68  931 |   +0.58  951 |   +8.23  836 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Daniah Trammell           =  +1.26      179  |   +0.05 1447 |   +1.21  477 |  +13.89  559 |  Arkansas
 822  Viki Matulevicius         =  +1.25      133  |   +0.62  983 |   +0.63  901 |   +3.01 1200 |  Towson
 823  Katie Vasecka             =  +1.24      219  |   +1.86  321 |   -0.62 2200 |   +0.95 1369 |  South Dakota St.
 824  Diann Jackson             =  +1.24      144  |   +0.85  796 |   +0.39 1147 |   +0.17 1443 |  Buffalo
 825  Zoe Brooks                =  +1.24      154  |   +1.09  653 |   +0.15 1402 |   +8.06  849 |  NC State
 826  Blanca Thomas             =  +1.24      134  |   +0.72  902 |   +0.52 1016 |  +11.54  661 |  North Carolina
 827  Kierra Morrow             =  +1.24      175  |   -0.04 1537 |   +1.28  442 |   +4.24 1116 |  Elon
 828  Praise Egharevba          =  +1.22      107  |   +0.65  958 |   +0.57  962 |   +8.53  817 |  UTSA
 829  Jessica Petrie            =  +1.22      188  |   +0.36 1167 |   +0.86  706 |  +15.69  497 |  Indiana
 830  London Caldwell           =  +1.22      142  |   +1.06  661 |   +0.16 1389 |   +4.33 1109 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Emily Robinson            =  +1.21      344  |   +0.98  703 |   +0.24 1305 |  +11.23  669 |  Arkansas
 832  Imani Lester              =  +1.21      162  |   -0.58 2060 |   +1.79  218 |  +17.14  442 |  Rutgers
 833  Rylee Little              =  +1.20      166  |   +0.88  774 |   +0.32 1220 |  +15.92  488 |  Utah
 834  Spela Brecelj             =  +1.20      236  |   +0.86  787 |   +0.34 1199 |   +9.71  742 |  California Baptist
 835  Brooke Carlson            =  +1.20      131  |   +0.93  741 |   +0.26 1278 |  +21.40  320 |  Washington
 836  Jordan Ode                =  +1.19      284  |   +1.36  512 |   -0.17 1749 |   +2.38 1251 |  Georgia Tech
 837  Ava Schmidt               =  +1.19      109  |   +0.60  996 |   +0.59  940 |  +16.44  467 |  Santa Clara
 838  Hodaya Kabada             =  +1.19      119  |   +0.61  990 |   +0.58  948 |   +4.13 1127 |  CSUN
 839  McKenzie Mathurin         =  +1.19      299  |   +2.33  191 |   -1.15 2623 |   +8.68  807 |  Missouri
 840  Maliyah Meeks             =  +1.18      126  |   +0.70  918 |   +0.49 1056 |   -0.49 1494 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Tahira Muhammad           =  +1.18      128  |   +0.83  811 |   +0.35 1180 |   +8.88  796 |  Dartmouth
 842  Ayanna Franks             =  +1.18      251  |   +0.90  759 |   +0.28 1259 |   -1.10 1541 |  Massachusetts
 843  Kayla Mount               =  +1.18      158  |   +0.92  749 |   +0.26 1284 |  +11.35  665 |  Western Caro.
 844  Lilli Onnela              =  +1.18      170  |   -0.01 1500 |   +1.18  492 |   +4.41 1102 |  Davidson
 845  Nataliyah Gray            =  +1.17      150  |   +0.20 1303 |   +0.97  630 |  +17.73  419 |  Tulane
 846  Kyla Abraham              =  +1.17      108  |   +0.22 1288 |   +0.95  638 |  +25.86  209 |  Baylor
 847  Kanija Daniel             =  +1.17      205  |   +0.49 1082 |   +0.68  866 |  +18.77  395 |  Tulane
 848  Caitlyn Kramer            =  +1.16      263  |   +0.53 1041 |   +0.64  895 |   +1.19 1348 |  Brown
 849  Tamya Smith               =  +1.16      171  |   +1.82  335 |   -0.66 2235 |   +4.69 1076 |  Memphis
 850  Miyah Verse               =  +1.16      234  |   +0.33 1199 |   +0.84  730 |  +12.05  638 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Loghan Johnson            =  +1.16      143  |   +0.55 1027 |   +0.61  916 |  +14.34  542 |  UNCW
 852  Maria Konstantinidou      =  +1.16       91  |   +0.51 1061 |   +0.65  884 |   +6.87  928 |  San Diego St.
 853  Tierney Madigan           =  +1.16      273  |   +2.15  239 |   -0.99 2514 |   -0.44 1489 |  Milwaukee
 854  Maren Westin              =  +1.16      126  |   +0.46 1107 |   +0.70  844 |   +7.78  862 |  Green Bay
 855  Brianna Mead              =  +1.15      167  |   +0.51 1057 |   +0.64  893 |   +3.97 1139 |  North Florida
 856  Vanessa McManus           =  +1.15      189  |   +1.02  677 |   +0.13 1420 |  +10.70  689 |  Monmouth
 857  Ashlinn James             =  +1.15      135  |   +0.95  727 |   +0.21 1340 |  +20.15  351 |  Indiana
 858  Marta Guilera             =  +1.15      159  |   -0.20 1691 |   +1.35  406 |   +3.69 1164 |  Winthrop
 859  Josie Agnew               =  +1.15      247  |   -0.41 1892 |   +1.56  314 |   +7.63  877 |  California Baptist
 860  Jasmyn Lott               =  +1.14      283  |   +0.80  836 |   +0.34 1197 |   -1.03 1536 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Hadley Thul               =  +1.14      200  |   +1.73  364 |   -0.59 2174 |   +0.23 1434 |  South Dakota St.
 862  Brooke Walker             =  +1.14      105  |   +0.66  950 |   +0.48 1060 |  +16.62  460 |  Colorado
 863  Gabbie Grooms             =  +1.14      197  |   +0.69  922 |   +0.45 1091 |  +10.98  677 |  Chattanooga
 864  Kimmie Hicks              =  +1.14      114  |   +0.70  910 |   +0.44 1101 |  +15.45  508 |  UNCW
 865  Jahda Denis               =  +1.14      346  |   +1.66  394 |   -0.52 2110 |   +7.03  920 |  Saint Louis
 866  Anna Liepina              =  +1.14      124  |   +0.98  700 |   +0.15 1396 |  +22.99  277 |  Miami (FL)
 867  Amiyah Reynolds           =  +1.14      128  |   +0.80  840 |   +0.34 1200 |   +2.42 1247 |  UT Arlington
 868  Kam Herring               =  +1.14       82  |   +0.71  905 |   +0.42 1114 |  +11.89  649 |  Marquette
 869  Gift Ezekiel              =  +1.14       96  |   +0.57 1011 |   +0.56  973 |  +22.67  285 |  Iowa St.
 870  Atlee Vanesko             =  +1.14       98  |   +0.84  804 |   +0.30 1241 |  +26.61  194 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Nicole Torresani          =  +1.13      289  |   +0.13 1361 |   +1.01  603 |   +8.33  829 |  VCU
 872  Ashleigh Battle           =  +1.13      200  |   -0.38 1860 |   +1.51  326 |   -7.43 2032 |  Charleston So.
 873  Sophia Gregory            =  +1.13      179  |   -0.36 1833 |   +1.49  331 |   +0.27 1433 |  Liberty
 874  Rachael Okokoh            =  +1.13      121  |   -0.88 2336 |   +2.00  148 |  +18.94  389 |  Ole Miss
 875  Kierra Merchant           =  +1.12      150  |   +0.55 1023 |   +0.57  967 |   +5.21 1033 |  UTSA
 876  Nohealani Stores          =  +1.12       92  |   -0.10 1594 |   +1.22  469 |  +11.66  657 |  UC Irvine
 877  Kejia Ran                 =  +1.12      163  |   -0.02 1516 |   +1.14  520 |  +10.85  682 |  Xavier
 878  Kate Novik                =  +1.12      255  |   +0.19 1313 |   +0.92  664 |  +10.44  703 |  South Fla.
 879  Talayah Walker            =  +1.12      293  |   +1.19  595 |   -0.08 1636 |   +2.57 1230 |  Georgia Tech
 880  Alyssa Koerkenmeier       =  +1.11      269  |   -0.06 1563 |   +1.18  493 |   +7.77  865 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Natalie Picton            =  +1.11      286  |   -0.23 1712 |   +1.34  413 |   +8.13  842 |  Sacramento St.
 882  Karina Gordon             =  +1.11      171  |   +0.91  753 |   +0.20 1347 |   +1.14 1355 |  FGCU
 883  Kobe Johnson              =  +1.11      112  |   +0.72  893 |   +0.38 1158 |   +5.45 1013 |  UTEP
 884  Ashlynn Brooke            =  +1.10      167  |   +0.76  870 |   +0.35 1185 |   +2.47 1243 |  NIU
 885  Tish Blackwood            =  +1.10      133  |   -0.33 1808 |   +1.44  359 |  +10.46  700 |  Austin Peay
 886  Marie Outlay              =  +1.10      228  |   +0.60  999 |   +0.50 1042 |   -0.26 1475 |  Detroit Mercy
 887  Stephanie Okechukwu       =  +1.10      160  |   -0.24 1720 |   +1.34  414 |  +15.71  494 |  Texas Tech
 888  Manuella Alves            =  +1.10       79  |   +0.53 1036 |   +0.57  969 |  +29.45  126 |  Illinois
 889  Karisma Flores            =  +1.10      131  |   -0.13 1619 |   +1.23  464 |   +9.83  734 |  UC Santa Barbara
 890  Theresa Hagans            =  +1.10      332  |   -0.17 1657 |   +1.27  447 |   +9.48  757 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Emmy Ersdala              =  +1.10       80  |   +0.37 1161 |   +0.73  823 |   +9.91  725 |  UC Davis
 892  Katie Reed                =  +1.09      145  |   +0.87  782 |   +0.22 1319 |  +13.47  571 |  Murray St.
 893  Tessa Liggio              =  +1.09      267  |   +1.36  515 |   -0.27 1854 |   +2.51 1236 |  Bucknell
 894  Sintija Aukštikalnytė     =  +1.09      141  |   +0.98  704 |   +0.11 1442 |  +12.48  620 |  Virginia
 895  Mikayla Werner            =  +1.09      188  |   -0.72 2194 |   +1.81  207 |   +5.28 1025 |  St. Thomas (MN)
 896  Brooke Winchester         =  +1.09      124  |   +0.94  734 |   +0.15 1403 |   +5.77 1001 |  North Florida
 897  Kendall Carruthers        =  +1.09      195  |   -0.15 1644 |   +1.24  458 |   +1.58 1313 |  Toledo
 898  Aspen Caldwell            =  +1.08      314  |   +0.33 1188 |   +0.75  802 |   +4.31 1112 |  Idaho St.
 899  Angelica Velez            =  +1.08      142  |   +0.94  730 |   +0.14 1412 |  +13.63  567 |  Syracuse
 900  Adriana Robles            =  +1.07      184  |   +0.95  726 |   +0.13 1426 |   +4.53 1093 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Lilah Moore               =  +1.07      120  |   -0.01 1502 |   +1.08  555 |   +0.37 1423 |  Northern Colo.
 902  Isi Etute                 =  +1.07      150  |   +0.96  717 |   +0.11 1445 |  +25.64  217 |  Texas
 903  Sina Höllerl              =  +1.07      128  |   +0.73  889 |   +0.34 1193 |  +23.95  253 |  Oklahoma
 904  Ava Leroux                =  +1.07      203  |   +1.01  684 |   +0.05 1499 |   +4.33 1107 |  Robert Morris
 905  Jyah LoVett               =  +1.07      219  |   +0.23 1276 |   +0.83  734 |   +2.01 1282 |  Toledo
 906  Keira Lindemans           =  +1.06      107  |   +1.15  626 |   -0.08 1644 |   +5.24 1029 |  Oregon St.
 907  Kassidy Thompson          =  +1.06      166  |   +0.02 1473 |   +1.04  580 |   +9.55  753 |  New Hampshire
 908  Quanirah Montague         =  +1.06      168  |   +0.23 1280 |   +0.83  733 |   +8.25  835 |  Auburn
 909  Jordana Codio             =  +1.06      189  |   +0.24 1271 |   +0.83  740 |  +14.45  534 |  Georgia
 910  Haven Ford                =  +1.06      288  |   +2.24  213 |   -1.18 2653 |   +7.64  875 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Hannah Kohn               =  +1.06      312  |   +1.08  656 |   -0.02 1576 |  +10.09  717 |  South Fla.
 912  Jelena Savic              =  +1.05      187  |   +0.24 1255 |   +0.81  750 |   +9.73  739 |  Sacramento St.
 913  Aima Ofunrein             =  +1.05      222  |   +1.48  451 |   -0.42 2009 |   +2.37 1254 |  Brown
 914  Summer Yancy              =  +1.05      305  |   +0.20 1300 |   +0.85  722 |   +4.57 1090 |  George Mason
 915  Marta Moscarella          =  +1.05      138  |   +0.98  702 |   +0.07 1483 |  +10.66  691 |  Xavier
 916  Keira Scott               =  +1.04      179  |   +0.06 1428 |   +0.98  623 |  +14.79  522 |  Syracuse
 917  Kira Reynolds             =  +1.04      134  |   -0.13 1618 |   +1.17  499 |  +14.02  555 |  Colorado
 918  McKynnlie Dalan           =  +1.04      160  |   +0.29 1224 |   +0.75  801 |   +7.50  883 |  Gonzaga
 919  Aniyah Ruddock            =  +1.04      138  |   +0.32 1210 |   +0.72  826 |   +6.80  932 |  Arkansas St.
 920  Aaliyah Blanchard         =  +1.04      248  |   -0.00 1498 |   +1.05  575 |   +2.63 1228 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Jazzy Gipson              =  +1.04       79  |   +1.32  536 |   -0.28 1865 |   +1.91 1291 |  Fla. Atlantic
 922  Amanda Muse               =  +1.04       83  |   +0.42 1134 |   +0.62  913 |  +20.65  335 |  UCLA
 923  Laine McGurk              =  +1.04      255  |   -0.00 1494 |   +1.04  584 |   +2.17 1265 |  Drexel
 924  Teryn Gardner             =  +1.04      267  |   +2.16  236 |   -1.12 2610 |   +5.71 1002 |  Gonzaga
 925  Alaina Williams           =  +1.04      186  |   +0.82  821 |   +0.22 1326 |   +9.68  745 |  UMBC
 926  Naomy Zonzon-Huyghe       =  +1.03      174  |   -0.36 1841 |   +1.40  377 |   +8.33  831 |  UC Santa Barbara
 927  Reyleigh Hess             =  +1.03      199  |   +0.66  952 |   +0.38 1161 |   +9.74  736 |  California Baptist
 928  Nile Muguira Orbe         =  +1.03      108  |   +0.21 1291 |   +0.82  747 |   +2.65 1225 |  Western Mich.
 929  Camryn Collins            =  +1.03      216  |   +0.60  995 |   +0.43 1113 |   +4.46 1100 |  Northeastern
 930  Esther Rodellar           =  +1.03      135  |   +0.10 1402 |   +0.93  661 |   +4.43 1101 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Gerda Raulusaityte        =  +1.02      198  |   +0.15 1340 |   +0.87  697 |   +1.14 1354 |  Arizona
 932  Leah Brooks               =  +1.02      118  |   -0.12 1608 |   +1.15  513 |  +25.81  210 |  Alabama
 933  Kylie Ray                 =  +1.02      305  |   +1.21  587 |   -0.19 1762 |   +2.37 1253 |  San Diego
 934  De'Naya Rippey            =  +1.02      170  |   +1.26  561 |   -0.24 1831 |   +7.77  864 |  Duquesne
 935  Lydia Ledford             =  +1.02      181  |   -0.78 2241 |   +1.79  216 |  +10.92  679 |  Chattanooga
 936  Monet Dance               =  +1.01      175  |   +0.36 1165 |   +0.65  887 |   +6.25  965 |  William & Mary
 937  Jada Hunter               =  +1.01      193  |   -0.45 1932 |   +1.46  349 |   +9.94  723 |  Fresno St.
 938  Aimee Michel              =  +1.01      303  |   +0.73  888 |   +0.28 1262 |   +7.66  874 |  New Mexico St.
 939  Anala Nelson              =  +1.01      221  |   +0.14 1351 |   +0.87  701 |   +4.16 1124 |  ETSU
 940  Taylor Henderson          =  +1.01      261  |   +1.62  410 |   -0.61 2192 |   +7.51  882 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Bergan Kinnebrew          =  +1.00      221  |   +0.45 1110 |   +0.55  983 |   -1.45 1569 |  UNLV
 942  Cyriah Griffin            =  +1.00      202  |   -0.20 1698 |   +1.21  480 |   +8.88  797 |  VCU
 943  Claudia Acin              =  +1.00      104  |   +1.61  413 |   -0.62 2199 |   +1.55 1316 |  Liberty
 944  Dee Alexander             =  +1.00      184  |   +1.43  467 |   -0.44 2020 |   +6.47  948 |  Cincinnati
 945  Aiyanna Perkins           =  +0.99      233  |   -0.11 1598 |   +1.11  537 |   -0.82 1520 |  Massachusetts
 946  CJ Latta                  =  +0.99      148  |   +1.23  581 |   -0.23 1815 |   +6.22  967 |  Boise St.
 947  Amaia Jackson             =  +0.99       90  |   +1.17  609 |   -0.18 1756 |  +20.12  354 |  Clemson
 948  Brooke Wilson             =  +0.99      235  |   -0.01 1511 |   +1.00  607 |   +3.65 1167 |  Army West Point
 949  Raven Preston             =  +0.99      187  |   +1.01  682 |   -0.02 1578 |   +3.87 1147 |  App State
 950  Teagan Mallegni           =  +0.99      261  |   +0.62  981 |   +0.36 1165 |  +11.89  650 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Ella Ryan                 =  +0.99      109  |   -0.03 1527 |   +1.02  595 |  +24.10  252 |  Arizona St.
 952  Melicia Nelson            =  +0.99      131  |   +0.59 1003 |   +0.39 1146 |   +4.63 1087 |  Southern Utah
 953  Mackenzie Pettinelli      =  +0.99      172  |   +1.00  692 |   -0.01 1566 |   +5.86  991 |  St. Bonaventure
 954  Jazzy Wilkerson           =  +0.98      193  |   -0.39 1867 |   +1.37  392 |   +5.09 1042 |  Idaho St.
 955  Joanie Quinn              =  +0.98      211  |   +0.33 1197 |   +0.66  878 |   -3.01 1689 |  La Salle
 956  Trinity Holsinger         =  +0.98       79  |   +0.90  758 |   +0.08 1470 |   +6.10  976 |  Liberty
 957  Kyndall Hunter            =  +0.98      272  |   +0.84  798 |   +0.14 1411 |   +8.80  800 |  Purdue
 958  Anaiah Jenkins            =  +0.98      118  |   +0.05 1444 |   +0.93  663 |   +2.03 1281 |  Radford
 959  Ava Andrews               =  +0.98      224  |   +0.75  871 |   +0.22 1322 |   +0.17 1444 |  Delaware
 960  Maddy Potts               =  +0.97      126  |   -0.46 1948 |   +1.43  361 |   -2.65 1663 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Keonni Lewis              =  +0.97       78  |   +0.94  729 |   +0.03 1532 |   +5.62 1007 |  UNLV
 962  Terrayah McCoy            =  +0.97      197  |   +1.75  356 |   -0.78 2360 |   -2.09 1615 |  East Texas A&M
 963  Hilary Behrens            =  +0.97       88  |   +1.48  446 |   -0.51 2099 |   +4.49 1096 |  South Dakota St.
 964  Ellie McDermid            =  +0.97      314  |   +0.12 1371 |   +0.85  718 |   +0.14 1448 |  Bradley
 965  Piper Engelby             =  +0.97      266  |   -0.19 1690 |   +1.16  506 |   +5.93  984 |  NJIT
 966  Belle Ratliff             =  +0.96      157  |   +0.45 1108 |   +0.51 1033 |   +2.31 1260 |  North Florida
 967  Khia Miller               =  +0.96      281  |   +1.25  566 |   -0.29 1876 |   +7.42  888 |  Georgetown
 968  Vanessa Harris            =  +0.96      265  |   +0.47 1093 |   +0.49 1052 |   +3.94 1142 |  Florida
 969  Summer Bostock            =  +0.96       78  |   -0.34 1820 |   +1.30  432 |   +7.64  876 |  Northeastern
 970  Jayda McNabb              =  +0.96      310  |   +0.19 1311 |   +0.77  784 |   +3.58 1172 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Evyn Carrier              =  +0.96      143  |   +1.16  617 |   -0.20 1779 |   +9.87  728 |  UIC
 972  Naya Ojukwu               =  +0.96      119  |   +0.68  926 |   +0.27 1265 |  +17.46  431 |  California
 973  Princess Okafor Nweze     =  +0.96      142  |   +0.59 1002 |   +0.36 1170 |   +0.80 1380 |  CSUN
 974  Cha Gardner               =  +0.96      116  |   +0.12 1369 |   +0.84  728 |   +2.96 1204 |  SFA
 975  Dally Moreno              =  +0.95      100  |   +0.85  794 |   +0.10 1454 |   +5.23 1031 |  Howard
 976  Alexis Cortez             =  +0.95      265  |   +0.81  827 |   +0.14 1410 |   +3.74 1159 |  Air Force
 977  Tessa Grady               =  +0.94      201  |   +1.47  454 |   -0.52 2109 |   +1.59 1312 |  Coastal Carolina
 978  Stella Szabo              =  +0.94      169  |   +1.21  582 |   -0.27 1860 |   -5.30 1876 |  Pacific
 979  Jade Jones                =  +0.94      238  |   -0.45 1929 |   +1.39  382 |   +5.95  980 |  Cincinnati
 980  ZaRihanna Rudolph         =  +0.94      164  |   +1.09  654 |   -0.15 1731 |   +1.96 1288 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Tiara Bellamy             =  +0.94      197  |   +0.21 1293 |   +0.73  825 |   +8.57  813 |  UMBC
 982  Casey Harter              =  +0.94      355  |   +2.08  260 |   -1.15 2624 |   +2.46 1245 |  Northwestern
 983  Maggie Cavanaugh          =  +0.94      262  |   +0.53 1037 |   +0.40 1136 |   +6.85  931 |  New Hampshire
 984  Regan Williams            =  +0.93      144  |   +0.76  865 |   +0.17 1374 |   +8.14  840 |  Kansas
 985  Brooke McLeod             =  +0.93      221  |   -0.05 1543 |   +0.98  627 |   +0.05 1453 |  Dayton
 986  Gabriela Escorial Ferrero =  +0.93      145  |   +0.17 1327 |   +0.76  791 |   +4.67 1081 |  Seattle U
 987  Winner Bartholomew        =  +0.92      173  |   +0.98  705 |   -0.05 1607 |   +8.10  843 |  Georgetown
 988  Claire Sheppard           =  +0.92      143  |   +0.47 1094 |   +0.45 1087 |   +1.42 1330 |  South Dakota St.
 989  Shakira Gresham           =  +0.92      155  |   -0.19 1683 |   +1.11  536 |   -2.19 1622 |  Longwood
 990  Nadia Moore               =  +0.92      260  |   +1.31  541 |   -0.39 1985 |   +5.84  992 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Naylee Cortes             =  +0.92      112  |   +0.36 1166 |   +0.55  979 |  +14.27  546 |  UNCW
 992  Kate Wernli               =  +0.91      191  |   +0.90  761 |   +0.01 1536 |   -0.99 1532 |  New Mexico
 993  Candace Kpetikou          =  +0.91      286  |   +0.46 1102 |   +0.45 1092 |   +8.50  820 |  UCF
 994  Jenna Lawrence            =  +0.91       87  |   +0.85  795 |   +0.06 1492 |  +17.83  416 |  Clemson
 995  Emmy Stout                =  +0.91      175  |   -0.49 1988 |   +1.40  374 |   -0.61 1504 |  Liberty
 996  Khloe Ford                =  +0.91      233  |   +1.47  455 |   -0.56 2142 |   +7.73  871 |  Missouri
 997  Mya Pauldo                =  +0.90      208  |   -0.86 2315 |   +1.76  237 |  +16.56  465 |  Rutgers
 998  Adja Kane                 =  +0.90      270  |   +1.15  622 |   -0.25 1837 |  +10.79  688 |  SMU
 999  Hayven Smith              =  +0.90      169  |   +1.27  555 |   -0.37 1968 |   +1.19 1347 |  Western Ky.
1000  Whitney Stafford          =  +0.90      226  |   +0.02 1469 |   +0.88  688 |   -2.62 1659 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Macy Spencer              =  +0.90      314  |   -0.28 1752 |   +1.18  496 |   +7.16  911 |  VCU
1002  Zaniyah Williams          =  +0.90       85  |   +0.24 1256 |   +0.65  881 |   +9.05  783 |  Auburn
1003  Julia Coleman             =  +0.89      257  |   +1.56  424 |   -0.66 2244 |   +8.00  853 |  UIC
1004  Makena Christian          =  +0.89       92  |   +0.12 1363 |   +0.77  778 |  +20.63  336 |  Minnesota
1005  Michelle Ugwah            =  +0.89      137  |   -0.48 1969 |   +1.37  390 |   +9.83  733 |  Eastern Ky.
1006  Gabby Casey               =  +0.89      238  |   +0.83  815 |   +0.07 1486 |   -2.41 1644 |  Saint Joseph's
1007  Molly Ladwig              =  +0.89      136  |   +0.27 1234 |   +0.62  914 |   +6.71  937 |  Arizona
1008  Amaya Williams            =  +0.89      111  |   +0.30 1219 |   +0.59  939 |  +22.16  299 |  Arizona St.
1009  Kayl Petersen             =  +0.89      256  |   +0.93  744 |   -0.04 1594 |   +2.35 1256 |  Marquette
1010  Mariyah Noel              =  +0.89      126  |   -0.31 1778 |   +1.19  483 |   +3.60 1171 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Jalayah Ingram            =  +0.89      154  |   +1.19  598 |   -0.30 1895 |  +14.39  538 |  Texas Tech
1012  Kate Amelotte             =  +0.88      133  |   -0.62 2093 |   +1.50  328 |   +3.70 1162 |  Creighton
1013  Sara Caetano              =  +0.88      214  |   +1.09  655 |   -0.21 1781 |   +3.69 1163 |  Bowling Green
1014  Mia Kalich                =  +0.88      209  |   +0.39 1149 |   +0.49 1053 |   +3.71 1160 |  Youngstown St.
1015  Raiane Dos Santos         =  +0.88      118  |   +0.64  970 |   +0.24 1306 |   +8.45  823 |  Stony Brook
1016  Ella Johnson              =  +0.87      114  |   -0.40 1878 |   +1.27  445 |   +0.28 1432 |  Montana St.
1017  Caroline Dotsey           =  +0.87      229  |   +1.00  693 |   -0.13 1713 |   -1.19 1551 |  Massachusetts
1018  Ni'Kiah Chesterfield      =  +0.87      166  |   +0.69  921 |   +0.18 1368 |   +7.30  898 |  Marshall
1019  Athena Tomlinson          =  +0.86      346  |   +0.11 1386 |   +0.75  805 |   +2.67 1222 |  Boston College
1020  Moriah Murray             =  +0.86      258  |   +0.95  723 |   -0.09 1660 |   +4.06 1131 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Krista Lukasevica         =  +0.86      160  |   +0.25 1249 |   +0.60  927 |   +4.86 1065 |  UTEP
1022  Sofia Munoz               =  +0.85      118  |   +1.53  433 |   -0.68 2256 |   +8.77  802 |  Georgia Tech
1023  Laylah Reese              =  +0.85      197  |   -0.26 1744 |   +1.11  532 |   -3.04 1696 |  Central Ark.
1024  Miriley Simon             =  +0.85      160  |   +0.84  801 |   +0.01 1541 |   +1.21 1346 |  North Dakota St.
1025  Reganne Reardon           =  +0.85      215  |   +1.02  681 |   -0.17 1747 |   +2.71 1219 |  Army West Point
1026  Stella Mavuanga           =  +0.84      144  |   +0.57 1014 |   +0.27 1268 |   +8.36  826 |  Xavier
1027  Alannah Nerocker          =  +0.83      140  |   -1.04 2454 |   +1.87  191 |   -0.46 1490 |  Bethune-Cookman
1028  Kendall Perry             =  +0.83      119  |   -0.22 1707 |   +1.06  571 |  +12.12  633 |  Georgetown
1029  Grace McDonough           =  +0.83      233  |   +0.67  936 |   +0.16 1391 |   +7.46  886 |  James Madison
1030  Heloisa Carrera           =  +0.82      170  |   +0.10 1395 |   +0.72  828 |  +19.62  372 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Arianna Jackson           =  +0.82      253  |   +0.32 1214 |   +0.51 1034 |  +14.21  547 |  Iowa St.
1032  Anne Bair                 =  +0.82      237  |   +1.17  606 |   -0.35 1948 |   +1.33 1333 |  George Washington
1033  Sofia Alonso              =  +0.82      284  |   +2.01  277 |   -1.19 2662 |   +7.71  872 |  California Baptist
1034  Sarah Owona               =  +0.82      224  |   +0.61  989 |   +0.21 1337 |   +8.90  793 |  Chattanooga
1035  Shannon Blacher           =  +0.82      210  |   -0.02 1521 |   +0.84  726 |   -9.50 2169 |  Southern Ind.
1036  Taylah Murtagh            =  +0.82      200  |   +0.13 1360 |   +0.69  855 |   -2.06 1609 |  Manhattan
1037  Madisyn Jordan            =  +0.82      106  |   -0.05 1552 |   +0.87  698 |  +12.04  639 |  Wake Forest
1038  Brooklynn Renn            =  +0.81      175  |   +0.75  878 |   +0.07 1485 |   +5.96  979 |  Kansas
1039  Janessa Kelley            =  +0.81      136  |   -0.01 1512 |   +0.83  739 |   -9.19 2149 |  Alabama A&M
1040  Breauna Ware              =  +0.81      249  |   +0.12 1373 |   +0.69  853 |   +8.77  803 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Allie Ziebell             =  +0.81      137  |   +1.09  650 |   -0.28 1875 |   +9.63  749 |  UConn
1042  Jessica Ajayi             =  +0.81      135  |   +0.80  839 |   +0.01 1538 |   +8.00  854 |  San Diego
1043  Justice Tramble           =  +0.81      184  |   +1.39  492 |   -0.59 2175 |   +4.87 1063 |  Northeastern
1044  Madison Howard            =  +0.81      159  |   +0.81  832 |   -0.00 1554 |   +8.58  811 |  Syracuse
1045  Layla Hays                =  +0.80       81  |   -0.07 1566 |   +0.87  700 |  +21.84  312 |  Iowa
1046  Amiya Moses               =  +0.80      162  |   +0.10 1400 |   +0.70  847 |   -2.65 1665 |  La Salle
1047  Noa Morro                 =  +0.80      124  |   -0.14 1624 |   +0.94  651 |  +32.13   87 |  LSU
1048  Skylar Jones              =  +0.80      167  |   +1.24  573 |   -0.44 2023 |  +20.07  356 |  Baylor
1049  Kennedy Henry             =  +0.80      328  |   +1.69  385 |   -0.89 2445 |   -1.46 1570 |  Villanova
1050  Mackenzie Wright-Rawls    =  +0.80      214  |   -0.30 1773 |   +1.10  547 |   +6.67  940 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jaidyn Gunter             =  +0.80      118  |   -0.12 1602 |   +0.91  668 |   +7.28  899 |  Cincinnati
1052  Rose Simpson              =  +0.80      163  |   +0.51 1058 |   +0.29 1256 |   +4.17 1121 |  UNC Greensboro
1053  Addie Biel                =  +0.80      134  |   +0.83  810 |   -0.03 1589 |   +6.71  936 |  App State
1054  Aubree Hupp               =  +0.80      187  |   +0.06 1425 |   +0.73  819 |   +0.02 1455 |  Canisius
1055  Morgan Trigueiro          =  +0.80      139  |   +0.75  874 |   +0.05 1508 |   +4.11 1128 |  Southern Utah
1056  Amandine Amorich          =  +0.80      184  |   -0.24 1727 |   +1.04  583 |   +4.69 1078 |  Loyola Maryland
1057  Jamila Ray                =  +0.79       93  |   +0.67  943 |   +0.13 1430 |   +2.08 1277 |  Western Ky.
1058  Jovi Lefotu               =  +0.79      208  |   -0.62 2088 |   +1.41  370 |   -3.47 1726 |  Hawaii
1059  Aubrie Kierscht           =  +0.79      118  |   -0.63 2101 |   +1.42  365 |   +5.24 1028 |  USC Upstate
1060  Abby Tuttle               =  +0.79      217  |   +0.88  775 |   -0.09 1652 |   -9.27 2156 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Katie Donovan             =  +0.79      240  |   +0.19 1314 |   +0.60  928 |   +2.37 1252 |  Davidson
1062  Angela Williams           =  +0.79      195  |   +0.49 1084 |   +0.31 1234 |   +5.68 1005 |  UMBC
1063  Maggie Taylor             =  +0.79      104  |   +0.35 1170 |   +0.44 1105 |   -3.08 1699 |  Drake
1064  Jayden McBride            =  +0.79      123  |   +0.83  809 |   -0.04 1597 |   +7.20  907 |  App State
1065  Ally Hollifield           =  +0.79      239  |   -0.21 1700 |   +0.99  614 |   +9.24  774 |  Western Caro.
1066  Stella Sakalas            =  +0.78       88  |   +1.36  517 |   -0.58 2161 |  +19.13  385 |  BYU
1067  Shadasia Brackens         =  +0.78      234  |   +0.76  863 |   +0.02 1535 |   -1.49 1572 |  Old Dominion
1068  Natalie Fox               =  +0.78      188  |   -0.69 2157 |   +1.47  341 |   +4.85 1066 |  William & Mary
1069  Zara Russell              =  +0.78      149  |   +0.88  779 |   -0.10 1662 |  +15.62  503 |  California
1070  S'Mya Nichols             =  +0.78      262  |   +0.50 1071 |   +0.28 1261 |   +4.96 1054 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Olivia Olson              =  +0.78      247  |   +0.46 1106 |   +0.32 1222 |   +2.99 1201 |  Marshall
1072  Nevaeh Lucious            =  +0.78      146  |   -0.40 1876 |   +1.17  498 |   +6.35  956 |  Missouri St.
1073  Marisa Frost              =  +0.78      215  |   +1.59  419 |   -0.81 2387 |   -0.48 1492 |  North Dakota St.
1074  Mauriana Hashemian-Orr    =  +0.77       77  |   +0.52 1043 |   +0.25 1289 |  +13.60  568 |  UC Santa Barbara
1075  Savanna Creal             =  +0.77      212  |   +0.65  964 |   +0.13 1428 |   +1.91 1290 |  Vermont
1076  Key Roseby                =  +0.77      327  |   +1.55  430 |   -0.78 2359 |   +8.07  847 |  UCF
1077  Tyonna Bailey             =  +0.77      333  |   +0.57 1017 |   +0.20 1346 |   +6.48  947 |  Saint Louis
1078  Kiera Pemberton           =  +0.76      217  |   +0.54 1033 |   +0.23 1318 |   +4.22 1118 |  San Diego
1079  Kameryn Dorsey            =  +0.76      233  |   -0.02 1522 |   +0.78  764 |   +1.91 1292 |  Binghamton
1080  Ramiah Augurson           =  +0.76      166  |   -0.34 1813 |   +1.10  546 |  +10.40  705 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Lucia France              =  +0.76      130  |   +0.35 1179 |   +0.41 1130 |   +4.28 1115 |  ETSU
1082  Hannah Linthacum          =  +0.75      186  |   +0.70  909 |   +0.05 1502 |   +6.28  964 |  Missouri St.
1083  Alyssa Berry              =  +0.75      144  |   +0.94  735 |   -0.19 1763 |   +1.98 1284 |  Purdue Fort Wayne
1084  Tatum West                =  +0.75      201  |   +0.36 1163 |   +0.38 1155 |   -2.19 1624 |  Northern Colo.
1085  Neleigh Gessert           =  +0.75      206  |   +0.60  993 |   +0.14 1409 |   +1.54 1319 |  Creighton
1086  Addisen Mastriano         =  +0.74       89  |   +0.04 1456 |   +0.71  839 |   -2.49 1650 |  Detroit Mercy
1087  Lynn Peters               =  +0.74       90  |   +0.72  901 |   +0.02 1533 |   +2.70 1220 |  Liberty
1088  Kyndal Graham             =  +0.74      141  |   +0.40 1143 |   +0.34 1203 |   +6.42  951 |  North Texas
1089  Kailyn Gilbert            =  +0.74      322  |   +0.04 1450 |   +0.70  850 |  +11.45  664 |  Texas A&M
1090  Amourie Porter            =  +0.74      268  |   +0.64  972 |   +0.10 1453 |   +8.03  851 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Angeliki Ziaka            =  +0.73      268  |   -0.38 1856 |   +1.11  535 |   +1.51 1322 |  UC Davis
1092  Jayci Rath                =  +0.73      128  |   -0.31 1788 |   +1.05  574 |   +6.41  952 |  St. Thomas (MN)
1093  Erica Moon                =  +0.73      262  |   +0.32 1202 |   +0.41 1128 |   +3.91 1144 |  Georgia Tech
1094  Olivia Ostoni             =  +0.73      146  |   +0.24 1270 |   +0.50 1048 |   -0.92 1528 |  La Salle
1095  Julia Corsentino          =  +0.73      162  |   +1.42  473 |   -0.70 2278 |   -0.49 1495 |  Marist
1096  Salma Khedr               =  +0.73      221  |   -0.47 1955 |   +1.19  486 |   +7.25  901 |  UIC
1097  Izzie Harms               =  +0.72       80  |   +0.00 1489 |   +0.71  833 |  +10.36  707 |  Boise St.
1098  Anyla Herbert             =  +0.72      261  |   +0.82  822 |   -0.10 1667 |   -0.07 1461 |  Iona
1099  Gabby White               =  +0.72      176  |   +0.33 1194 |   +0.39 1152 |   +8.06  850 |  North Carolina
1100  Kaylah Thornton           =  +0.72      181  |   +0.23 1274 |   +0.48 1064 |  -10.29 2208 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Emilia Coleman            =  +0.71      175  |   -0.18 1674 |   +0.90  677 |   -2.96 1686 |  La Salle
1102  Vivian Iwuchukwu          =  +0.71      241  |   +1.34  524 |   -0.63 2213 |   +2.08 1278 |  Florida
1103  Holland Harris            =  +0.71      130  |   -0.18 1673 |   +0.89  682 |  +12.88  600 |  Clemson
1104  Reese Zemitis             =  +0.71      290  |   +0.91  755 |   -0.20 1776 |   +1.00 1367 |  Bucknell
1105  Stella Lockhart           =  +0.71      112  |   +0.29 1222 |   +0.41 1125 |   +7.54  880 |  Georgetown
1106  Brooke Suttle             =  +0.71      277  |   +0.66  946 |   +0.05 1505 |   +6.20  968 |  Penn
1107  Rebecca Osei-Owusu        =  +0.71      228  |   +0.99  695 |   -0.29 1877 |  -11.11 2270 |  FDU
1108  Mearah Whitehead          =  +0.70      271  |   +0.81  835 |   -0.10 1671 |   -3.55 1734 |  Wofford
1109  Ella Trinkaus             =  +0.70      128  |   +0.31 1218 |   +0.40 1144 |   +4.48 1097 |  St. Bonaventure
1110  Peris Smith               =  +0.70      140  |   +0.06 1432 |   +0.64  892 |   -3.46 1725 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Oshauna Holland           =  +0.70      227  |   +1.72  368 |   -1.02 2546 |   +8.76  804 |  Wake Forest
1112  Natalia Martinez          =  +0.70      320  |   +0.01 1485 |   +0.69  854 |   +1.14 1356 |  San Diego St.
1113  Emma Briggs               =  +0.70      263  |   -0.15 1642 |   +0.85  719 |   +7.37  891 |  Furman
1114  Grace Slaughter           =  +0.70      333  |   +1.63  406 |   -0.93 2472 |   +7.20  904 |  Missouri
1115  Rylie Hite                =  +0.70      166  |   +0.89  767 |   -0.19 1766 |   -4.42 1808 |  East Carolina
1116  Knisha Godfrey            =  +0.70      130  |   +0.09 1408 |   +0.61  925 |  +18.10  407 |  Ole Miss
1117  Jada Williams             =  +0.69      144  |   +1.66  397 |   -0.96 2497 |   -0.79 1517 |  Milwaukee
1118  Asha Nightingale          =  +0.69      116  |   +0.46 1104 |   +0.24 1311 |   +8.17  839 |  Davidson
1119  Millie Pearson            =  +0.69      116  |   +0.94  732 |   -0.25 1838 |   -7.24 2023 |  Morehead St.
1120  Nastja Claessens          =  +0.69      366  |   -0.33 1802 |   +1.02  598 |   +8.35  827 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kaleigh Thompson          =  +0.68      156  |   +0.88  778 |   -0.19 1767 |  +11.34  666 |  Louisiana Tech
1122  Ella Wigal                =  +0.68      136  |   -1.08 2488 |   +1.76  238 |   +0.35 1424 |  Winthrop
1123  Cerina Rolle              =  +0.68      255  |   +1.09  652 |   -0.41 2000 |   -2.21 1625 |  FGCU
1124  Delaney White             =  +0.68      160  |   -0.40 1883 |   +1.08  552 |   +4.24 1117 |  UC Irvine
1125  Reagan Bender             =  +0.68       97  |   -0.11 1600 |   +0.79  757 |  +23.34  265 |  Louisville
1126  Deniya Prawl              =  +0.68      112  |   -0.65 2125 |   +1.33  417 |  +23.07  276 |  Louisville
1127  Meghan Schultz            =  +0.68      158  |   -0.20 1693 |   +0.88  694 |   +3.90 1145 |  Green Bay
1128  Brooke Nichelson          =  +0.68      116  |   +0.26 1243 |   +0.41 1126 |   +9.13  778 |  Eastern Ky.
1129  Pien Steenbergen          =  +0.68      145  |   -0.11 1599 |   +0.79  760 |  +10.50  697 |  Texas A&M
1130  Claire Fraser             =  +0.68      278  |   +0.80  841 |   -0.12 1701 |   +0.75 1385 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Fanta Kone                =  +0.68      186  |   -0.44 1915 |   +1.11  534 |   +0.71 1391 |  Sam Houston
1132  Sanaa Tripp               =  +0.67      112  |   +0.15 1345 |   +0.53 1007 |  +15.61  504 |  St. John's (NY)
1133  Rieyan DeSouze            =  +0.67      137  |   +0.05 1449 |   +0.62  909 |  +13.39  574 |  Texas A&M
1134  JaNyla Bush               =  +0.67      163  |   -0.89 2345 |   +1.55  316 |   +5.18 1035 |  Missouri St.
1135  McKayla Hosley            =  +0.67      165  |   +0.64  973 |   +0.03 1525 |   -2.61 1658 |  Longwood
1136  Lia Anderson              =  +0.67      122  |   +0.21 1289 |   +0.45 1088 |   +3.96 1140 |  Ga. Southern
1137  Tatum Woodson             =  +0.67      173  |   -0.05 1549 |   +0.72  831 |   -6.16 1948 |  Belmont
1138  Lauren Jacobs             =  +0.66      122  |   +0.41 1136 |   +0.25 1286 |  +15.45  509 |  Ole Miss
1139  Luisa Vydrova             =  +0.66      193  |   -0.44 1924 |   +1.10  540 |   +1.33 1334 |  Yale
1140  Antonicia Moultrie        =  +0.66      143  |   -0.19 1688 |   +0.86  714 |   -0.46 1491 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Ashley Redd               =  +0.66      195  |   -0.41 1896 |   +1.08  557 |   +1.54 1318 |  Binghamton
1142  Kyara Champagne           =  +0.66      108  |   +0.97  711 |   -0.31 1902 |  -10.32 2210 |  Chicago St.
1143  Gia Vukona                =  +0.66      107  |   -0.18 1668 |   +0.84  727 |   +3.45 1177 |  Idaho St.
1144  Destiny Bynum-Johnson     =  +0.66      201  |   +0.33 1195 |   +0.33 1210 |   -2.95 1684 |  Howard
1145  Yohana Fami               =  +0.66      109  |   -0.27 1745 |   +0.93  659 |  +16.74  458 |  St. John's (NY)
1146  Aolani Woldai             =  +0.66      201  |   -0.64 2110 |   +1.30  436 |   +5.54 1012 |  UTEP
1147  Kimora Hughes             =  +0.66      157  |   -1.22 2593 |   +1.88  185 |   -2.40 1643 |  Troy
1148  Jorey Buwalda             =  +0.65      151  |   +0.65  959 |   +0.00 1548 |   +2.40 1249 |  Green Bay
1149  Indiah Hutchinson         =  +0.65       86  |   +0.79  847 |   -0.14 1723 |   +0.52 1405 |  Howard
1150  Karrington Asp            =  +0.65      200  |   +0.35 1174 |   +0.30 1238 |   -0.92 1529 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Lucía Martínez López      =  +0.65      137  |   +0.26 1244 |   +0.38 1156 |  +12.05  637 |  Miami (OH)
1152  Zeryhia Aokuso            =  +0.64      199  |   +0.87  784 |   -0.22 1803 |   +5.78  999 |  Gonzaga
1153  Justice Zimmerman         =  +0.64      100  |   -0.55 2028 |   +1.19  488 |  +12.55  618 |  Western Caro.
1154  Delilah Soltys            =  +0.64      233  |   -0.38 1859 |   +1.02  593 |   +5.87  990 |  James Madison
1155  Camryn O'Neil             =  +0.64      162  |   +0.21 1298 |   +0.43 1108 |   -6.56 1972 |  Jackson St.
1156  Lorena Awou               =  +0.64       92  |   +0.48 1091 |   +0.16 1386 |  +26.29  202 |  Baylor
1157  Saniya Jackson            =  +0.64      182  |   +1.36  513 |   -0.73 2308 |   -7.60 2042 |  Troy
1158  Aryelle Stevens           =  +0.64      151  |   +0.94  738 |   -0.30 1897 |   -8.37 2088 |  Georgia St.
1159  Milana Nenadic            =  +0.63      107  |   +1.29  550 |   -0.65 2231 |   +0.72 1389 |  Seattle U
1160  Ines Bettencourt          =  +0.63      269  |   -0.23 1709 |   +0.86  713 |   +4.51 1095 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Filippa Tilliander        =  +0.63       83  |   -1.15 2539 |   +1.78  223 |  +12.79  607 |  Oregon
1162  Autumn McCall             =  +0.63      128  |   -0.00 1496 |   +0.63  903 |   +3.86 1148 |  St. Thomas (MN)
1163  Courtney Smith            =  +0.63      129  |   +0.73  890 |   -0.10 1670 |   -5.96 1933 |  Morehead St.
1164  Shorna Preston            =  +0.63      112  |   -1.13 2523 |   +1.76  239 |   +5.79  998 |  FIU
1165  Dakota Nap                =  +0.62      151  |   -0.30 1774 |   +0.92  666 |   +6.22  966 |  Weber St.
1166  Shay Ijiwoye              =  +0.62      379  |   +0.83  807 |   -0.21 1794 |   -3.27 1704 |  Stanford
1167  Sophia Mindermann         =  +0.62      195  |   -0.08 1579 |   +0.70  845 |   -5.75 1914 |  Pacific
1168  Jada Gay                  =  +0.62      150  |   -0.38 1864 |   +1.00  612 |   +9.06  781 |  Southern Miss.
1169  Krystal Arnason           =  +0.62      217  |   -0.05 1550 |   +0.67  869 |   +2.91 1208 |  Idaho St.
1170  Mya Kone                  =  +0.62      276  |   -0.74 2213 |   +1.35  403 |   +1.16 1352 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Chauncey Andersen         =  +0.61      143  |   +0.06 1434 |   +0.55  976 |   +9.39  761 |  UC Santa Barbara
1172  Tahys Da Silva            =  +0.61      238  |   -0.37 1850 |   +0.98  624 |  +10.44  702 |  Texas Tech
1173  Destinee Hooks            =  +0.61      287  |   +0.08 1417 |   +0.53 1005 |  +10.91  680 |  Texas Tech
1174  Eanae Dagons              =  +0.61      176  |   -0.17 1660 |   +0.78  767 |   +8.87  798 |  Indiana St.
1175  Nicole Ogun               =  +0.60      224  |   -0.12 1607 |   +0.72  827 |   -9.83 2187 |  Utah St.
1176  Haeli Tart                =  +0.60       81  |   +0.20 1299 |   +0.40 1145 |   +7.54  881 |  Southern Ill.
1177  Jaleesa Molina            =  +0.60      168  |   -0.01 1507 |   +0.61  921 |   +9.00  788 |  Syracuse
1178  Angelina Hodgens          =  +0.60       95  |   -0.14 1636 |   +0.74  811 |   -8.37 2089 |  Sacred Heart
1179  Kya Hurt                  =  +0.60      102  |   +1.00  690 |   -0.41 1996 |  +10.61  695 |  UCF
1180  E'Marriha Johnson         =  +0.60      100  |   +0.95  725 |   -0.35 1951 |  +10.80  687 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Sharnecce Currie-Jelks    =  +0.59      281  |   +1.13  633 |   -0.54 2126 |   +6.70  938 |  Murray St.
1182  Isla Juffermans           =  +0.59      168  |   +0.25 1254 |   +0.35 1184 |   -1.83 1597 |  Col. of Charleston
1183  Caroline Mullins          =  +0.59      143  |   +1.23  575 |   -0.64 2222 |   +1.67 1307 |  Coastal Carolina
1184  Amit Arieli               =  +0.59      169  |   +0.73  887 |   -0.14 1724 |   -4.94 1855 |  Campbell
1185  Francie Morris            =  +0.59      177  |   -0.58 2056 |   +1.17  500 |   -7.63 2043 |  Samford
1186  Reagan Wilson             =  +0.59      133  |   +0.49 1086 |   +0.10 1450 |   +2.03 1280 |  Toledo
1187  Alex Couch                =  +0.59       81  |   +0.83  805 |   -0.25 1836 |   -0.96 1531 |  Drake
1188  Maria Sánchez Pitarch     =  +0.59      219  |   +0.00 1493 |   +0.59  943 |   -2.30 1631 |  Canisius
1189  Morgan Hawkins            =  +0.58      148  |   +0.74  881 |   -0.16 1740 |  -17.13 2574 |  Northern Ariz.
1190  Keiara Gregory            =  +0.58      112  |   -0.61 2083 |   +1.19  489 |   +3.78 1152 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Mahogany Chandler-Roberts =  +0.57      414  |   +1.35  523 |   -0.77 2354 |   +6.55  944 |  UCF
1192  Avery Sussex              =  +0.57      290  |   +0.70  915 |   -0.13 1711 |   +1.10 1360 |  UC Davis
1193  Xai Whitfield             =  +0.57      180  |   -0.41 1895 |   +0.99  620 |   +0.35 1426 |  Middle Tenn.
1194  Chelsea Bishop            =  +0.57      148  |   +0.65  955 |   -0.09 1651 |   +1.18 1349 |  UT Arlington
1195  Aicha Bah                 =  +0.56      159  |   +0.21 1294 |   +0.35 1176 |   -3.01 1690 |  Washington St.
1196  Ada Toribio               =  +0.56      305  |   +0.47 1096 |   +0.09 1457 |   +7.83  859 |  VCU
1197  Grace Galbavy             =  +0.56      193  |   -1.19 2564 |   +1.75  245 |   +9.23  775 |  Wake Forest
1198  Aurora Almón              =  +0.56       96  |   -0.27 1746 |   +0.83  732 |   +9.87  730 |  Florida
1199  Brecken Snotherly         =  +0.56      358  |   +0.16 1335 |   +0.40 1135 |   +7.73  870 |  High Point
1200  Olivia O'Meally           =  +0.56      103  |   -0.41 1893 |   +0.97  628 |   +6.50  946 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Celena Grant              =  +0.56      161  |   +0.68  928 |   -0.13 1709 |   -1.88 1601 |  Canisius
1202  Shakara McCline           =  +0.56      166  |   -0.45 1942 |   +1.01  602 |   +7.74  869 |  Southern Ill.
1203  Jordin Richardson         =  +0.56      130  |   -0.44 1923 |   +0.99  613 |   -2.27 1629 |  Radford
1204  Kloe Froebe               =  +0.55      259  |   +0.80  843 |   -0.24 1828 |  +11.98  646 |  Colorado St.
1205  Soma Okolo                =  +0.55       88  |   +0.02 1468 |   +0.53 1009 |  +24.32  246 |  Miami (FL)
1206  Emani Bennett             =  +0.55      269  |   +1.36  520 |   -0.81 2383 |   -5.31 1878 |  Kansas City
1207  Eleecia Carter            =  +0.55      145  |   +0.39 1148 |   +0.15 1395 |   +5.18 1034 |  UAB
1208  Kaylinn Bethea            =  +0.55      149  |   +1.23  580 |   -0.68 2262 |   -2.68 1666 |  Saint Joseph's
1209  Sophie Hawkinson          =  +0.54      179  |   +0.70  911 |   -0.16 1738 |   -1.33 1562 |  North Dakota St.
1210  Kennedy Harris            =  +0.54      212  |   +0.25 1250 |   +0.29 1249 |  +12.19  631 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jelena Bulajic            =  +0.54      277  |   +0.80  838 |   -0.26 1845 |   +7.35  894 |  Purdue
1212  Alayna Rocco              =  +0.54      137  |   -0.07 1571 |   +0.61  922 |   +2.98 1203 |  Harvard
1213  Jayla Hearp               =  +0.54      202  |   +0.85  793 |   -0.32 1919 |   -3.77 1755 |  East Carolina
1214  Luna Ueda                 =  +0.54      242  |   +0.05 1448 |   +0.49 1055 |   +7.20  906 |  Eastern Ky.
1215  Hanna Medina Kajevic      =  +0.54      106  |   -0.96 2402 |   +1.50  329 |   +6.75  934 |  Cleveland St.
1216  Angela Carroll            =  +0.53      165  |   +0.32 1206 |   +0.21 1327 |   +2.33 1257 |  Arkansas St.
1217  Elli Guiney               =  +0.53      240  |   -0.88 2335 |   +1.41  372 |   +1.53 1320 |  Pepperdine
1218  Samara Morrow             =  +0.53      145  |   +1.49  443 |   -0.96 2498 |  +10.82  684 |  Abilene Christian
1219  Gracyn Lovette            =  +0.53      303  |   +0.56 1021 |   -0.03 1586 |   -0.60 1503 |  Lehigh
1220  Eleonora Villa            =  +0.53      301  |   -0.07 1572 |   +0.60  930 |   -4.43 1811 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Karsen Marshall           =  +0.53      160  |   -0.25 1730 |   +0.77  777 |   +8.28  833 |  Indiana St.
1222  Jovana Jevtovic           =  +0.53      109  |   +0.32 1203 |   +0.20 1341 |  +15.73  492 |  California
1223  Alyvia McCorkle           =  +0.52      204  |   +0.86  789 |   -0.34 1933 |  +15.13  515 |  Houston
1224  Talia Maxwell             =  +0.52      180  |   +1.71  373 |   -1.18 2656 |   -0.69 1510 |  Cal St. Fullerton
1225  Elisha Dykstra            =  +0.52      105  |   -0.34 1819 |   +0.86  704 |   -3.81 1759 |  Lindenwood
1226  Ivy Brown                 =  +0.52      191  |   -0.27 1749 |   +0.79  756 |   +9.44  759 |  Fresno St.
1227  Shamira Morton            =  +0.52      155  |   +1.54  431 |   -1.02 2544 |   -1.11 1542 |  Seton Hall
1228  Hilary Fuller             =  +0.52      115  |   -0.59 2061 |   +1.11  538 |  +13.03  594 |  Oregon
1229  Evelyn Shane              =  +0.52      187  |   +0.65  967 |   -0.13 1710 |   +6.78  933 |  Saint Louis
1230  Tamia Watkins             =  +0.52      217  |   +0.52 1047 |   -0.00 1560 |   +1.49 1325 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Crislyn Rose              =  +0.52      301  |   +0.58 1007 |   -0.07 1626 |   +0.50 1407 |  Arkansas St.
1232  Hailee Swain              =  +0.52      396  |   +0.39 1155 |   +0.13 1425 |   -3.60 1741 |  Stanford
1233  Amya Moody                =  +0.51       99  |   +0.29 1223 |   +0.22 1323 |   -1.65 1586 |  CSUN
1234  Izzy Adams                =  +0.51      190  |   -0.34 1809 |   +0.85  720 |   +7.14  913 |  Bryant
1235  Danni Scully              =  +0.51      103  |   +0.98  701 |   -0.47 2050 |   +3.06 1196 |  Ohio
1236  Claudia Lazaro            =  +0.51      184  |   +0.15 1343 |   +0.36 1166 |   -4.29 1802 |  New Haven
1237  Caitlin Frost             =  +0.51      141  |   +0.16 1329 |   +0.34 1188 |   +8.33  832 |  Stony Brook
1238  Sadie Sin                 =  +0.51      212  |   +0.99  694 |   -0.49 2071 |   +4.17 1123 |  UC San Diego
1239  Keandra Koorits           =  +0.50      141  |   +0.65  962 |   -0.15 1733 |   +3.06 1195 |  Pepperdine
1240  Ericka Huggins            =  +0.50      107  |   +1.05  668 |   -0.55 2134 |   -0.75 1515 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Julia Leach               =  +0.50      192  |   -0.74 2214 |   +1.23  463 |   +2.47 1244 |  Air Force
1242  Danae Powell              =  +0.49      183  |   -1.59 2824 |   +2.08  137 |  +10.38  706 |  LMU (CA)
1243  Caitie Gingras            =  +0.49       93  |   +1.24  570 |   -0.75 2338 |   -1.76 1592 |  Eastern Wash.
1244  Ally Timm                 =  +0.49      299  |   +1.12  640 |   -0.63 2212 |   +9.62  751 |  DePaul
1245  J'Niya Weaver             =  +0.48      145  |   +1.17  611 |   -0.68 2264 |   -0.54 1499 |  Jacksonville
1246  Neenah George             =  +0.48      207  |   +1.07  659 |   -0.59 2176 |   -4.77 1842 |  Northern Colo.
1247  Avery Mier                =  +0.48       91  |   -0.55 2033 |   +1.03  586 |   -1.78 1594 |  Central Ark.
1248  Cambree Blackham          =  +0.48      229  |   -0.91 2372 |   +1.39  379 |   -1.55 1583 |  Utah Valley
1249  Komari Booker             =  +0.48       85  |   +0.83  806 |   -0.35 1949 |   +4.60 1089 |  NIU
1250  Maya Anderson             =  +0.48       81  |   -0.70 2168 |   +1.18  495 |  +14.50  531 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Carletta Bennett          =  +0.48      287  |   +0.19 1315 |   +0.29 1251 |   +0.67 1399 |  Binghamton
1252  Holly Ensoll              =  +0.48       76  |   -0.38 1861 |   +0.86  710 |   +4.02 1133 |  UC Davis
1253  Miyah Brown               =  +0.48      261  |   +0.31 1215 |   +0.17 1382 |   +6.89  926 |  UIC
1254  Alexis Leyva              =  +0.48      278  |   -0.32 1793 |   +0.80  755 |   -1.42 1567 |  Wichita St.
1255  Taliyah Parker            =  +0.47      115  |   -0.47 1953 |   +0.94  647 |   +1.73 1304 |  Florida
1256  Diamond Watters           =  +0.47      134  |   +0.78  855 |   -0.31 1906 |   -0.66 1508 |  Towson
1257  Greta Ramon               =  +0.47      122  |   -0.12 1603 |   +0.59  941 |   -4.22 1794 |  North Ala.
1258  Anna Stromberg            =  +0.47       89  |   +0.03 1460 |   +0.44 1103 |   -0.82 1519 |  NIU
1259  Bella Pucci               =  +0.47      390  |   -0.08 1582 |   +0.55  978 |   -0.38 1483 |  Binghamton
1260  Grace Sundback            =  +0.47      139  |   -0.33 1806 |   +0.80  754 |   +0.37 1422 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Trinity Moore             =  +0.47      232  |   +0.11 1392 |   +0.36 1172 |   +5.03 1049 |  James Madison
1262  Nia Scott                 =  +0.47      207  |   -0.58 2053 |   +1.04  577 |   +6.97  924 |  Bryant
1263  Jeriyah Baines            =  +0.47       88  |   +0.49 1081 |   -0.02 1577 |   -4.53 1822 |  East Texas A&M
1264  Kaemyn Bekemeier          =  +0.46      260  |   -0.75 2227 |   +1.22  473 |   +4.05 1132 |  Missouri St.
1265  Jordyn DeVaughn           =  +0.46      301  |   +0.54 1031 |   -0.08 1635 |   +2.81 1213 |  Air Force
1266  Harissoum Coulibaly       =  +0.46      159  |   +0.97  710 |   -0.51 2092 |  +11.79  653 |  Tennessee
1267  Audrey Shindelar          =  +0.46      176  |   +0.75  872 |   -0.29 1884 |   -0.91 1527 |  South Dakota St.
1268  Grace Booth               =  +0.46      210  |   -0.14 1628 |   +0.60  931 |   -0.08 1462 |  USC Upstate
1269  Ari Woodard               =  +0.46      232  |   +1.16  614 |   -0.71 2287 |   -0.28 1476 |  Seton Hall
1270  Abigail Casper            =  +0.45      150  |   +0.38 1160 |   +0.08 1468 |   -1.07 1539 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Mable Doumbia             =  +0.45      150  |   -0.12 1609 |   +0.58  960 |   +1.51 1321 |  FIU
1272  Cora Horvath              =  +0.45      208  |   +0.72  894 |   -0.27 1861 |   -2.31 1632 |  East Texas A&M
1273  Tanyuel Welch             =  +0.44      215  |   +1.18  604 |   -0.73 2318 |   +7.44  887 |  Missouri
1274  Abbey Vallance            =  +0.44      142  |   -1.50 2780 |   +1.95  162 |   +2.64 1227 |  St. Thomas (MN)
1275  Vienna Murray             =  +0.44       85  |   +0.86  788 |   -0.42 2006 |  +22.51  289 |  Oklahoma
1276  Cherie Spencer            =  +0.44      224  |   +0.17 1323 |   +0.27 1274 |   +5.81  995 |  North Texas
1277  Meredith Tippner          =  +0.44      337  |   -0.13 1615 |   +0.56  971 |   +7.02  922 |  High Point
1278  Olivia Leung              =  +0.44      292  |   +0.68  929 |   -0.25 1832 |   -0.86 1522 |  Dayton
1279  Jala Wilson               =  +0.44      179  |   -0.68 2147 |   +1.11  533 |   +5.13 1037 |  Mercer
1280  Anna Kunzwiler            =  +0.43      202  |   -0.09 1590 |   +0.53 1006 |   +0.67 1397 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Sophie Nascimento         =  +0.43      212  |   -0.42 1901 |   +0.85  716 |   -4.69 1835 |  Sacred Heart
1282  Ayala Oren                =  +0.43      261  |   +0.45 1111 |   -0.02 1572 |   +4.92 1058 |  Duquesne
1283  Kyra Bruyndoncx           =  +0.43      210  |   +0.20 1302 |   +0.23 1315 |   +2.66 1223 |  Davidson
1284  Claudia Clement Marsan    =  +0.43       82  |   +0.49 1077 |   -0.06 1614 |   +1.39 1331 |  Marist
1285  Kaliyah Sain              =  +0.43      241  |   +1.07  658 |   -0.64 2220 |   -5.84 1925 |  Maine
1286  Paris Santacaterina       =  +0.43      133  |   -0.89 2346 |   +1.32  426 |   -3.36 1710 |  Central Ark.
1287  Toni Smith                =  +0.43       79  |   +1.03  673 |   -0.60 2188 |   -2.02 1605 |  American
1288  Taryn Campbell            =  +0.43      200  |   +0.70  916 |   -0.27 1863 |   -5.73 1911 |  Central Conn. St.
1289  Nila Giraud               =  +0.42      117  |   -0.35 1822 |   +0.77  780 |   +2.79 1216 |  Siena
1290  Veronaye Charlton         =  +0.42      145  |   -0.40 1879 |   +0.82  741 |   +5.29 1023 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  AVERY.HURST               =  +0.42      203  |   +0.91  754 |   -0.49 2072 |   -8.29 2085 |  Kansas City
1292  Zhen Craft                =  +0.42      117  |   -0.30 1769 |   +0.71  834 |  +19.35  378 |  Tennessee
1293  Simone Pelish             =  +0.42      150  |   +0.72  895 |   -0.31 1904 |   +1.08 1361 |  Villanova
1294  Jing Xuan Zheng           =  +0.42      247  |   -0.17 1658 |   +0.59  936 |   -6.58 1974 |  Tennessee St.
1295  Taliah Lee                =  +0.42      162  |   +0.67  935 |   -0.26 1840 |   -6.96 2003 |  Lipscomb
1296  Chaney Spencer            =  +0.42      155  |   +0.02 1474 |   +0.40 1143 |  +16.11  483 |  Texas A&M
1297  Xiao Zhang                =  +0.42      133  |   +0.46 1101 |   -0.05 1599 |  +12.80  605 |  Iowa St.
1298  Makenzie Luehring         =  +0.41      192  |   +0.77  862 |   -0.36 1953 |   -7.06 2012 |  Oakland
1299  Opal Bird                 =  +0.41      250  |   -0.08 1583 |   +0.50 1047 |   +8.08  846 |  Wake Forest
1300  Cate Carlson              =  +0.41      216  |   +0.02 1472 |   +0.39 1150 |   -1.29 1557 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Sydney White              =  +0.41      204  |   -0.12 1611 |   +0.53  999 |   +3.99 1136 |  Weber St.
1302  Lauren Bailey             =  +0.41      101  |   -0.82 2284 |   +1.23  466 |  +10.40  704 |  Furman
1303  Sienna Dauer              =  +0.41      148  |   -0.49 1982 |   +0.90  678 |  +10.15  713 |  UNCW
1304  Lamiracle Lebon           =  +0.41      145  |   -0.12 1612 |   +0.53 1004 |   -5.00 1859 |  Pacific
1305  Mahli Abdouch             =  +0.40      211  |   +0.90  763 |   -0.49 2077 |   -1.52 1575 |  South Dakota St.
1306  Quinn Vice                =  +0.40      230  |   +0.72  900 |   -0.31 1915 |   -5.47 1890 |  Drake
1307  Evelyn McKnight           =  +0.40      203  |   +0.67  940 |   -0.27 1855 |   +1.98 1285 |  Youngstown St.
1308  Gina Nikola Pirjak        =  +0.40      194  |   -0.62 2095 |   +1.03  591 |  +14.37  541 |  Tulsa
1309  Celeste Harper            =  +0.40      185  |   +0.07 1420 |   +0.33 1219 |   -1.48 1571 |  Manhattan
1310  JaKayla Thompson          =  +0.40      150  |   -1.22 2588 |   +1.61  296 |   -2.52 1651 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Kayleigh Heckel           =  +0.40       84  |   -0.31 1780 |   +0.70  843 |   +2.50 1237 |  UConn
1312  Maria Burliga             =  +0.40      209  |   -0.69 2165 |   +1.09  549 |   +8.76  805 |  San Francisco
1313  Addy Horsley              =  +0.39       88  |   -0.38 1854 |   +0.77  782 |   -1.03 1537 |  Utah St.
1314  Elizabeth Gentry          =  +0.39      211  |   -1.53 2796 |   +1.93  172 |   +0.28 1431 |  Utah Valley
1315  Haven Joseph              =  +0.39      134  |   -0.54 2018 |   +0.93  660 |  -14.99 2480 |  Oral Roberts
1316  Emmah McAmis              =  +0.39      227  |   +0.96  719 |   -0.57 2153 |   +1.88 1296 |  ETSU
1317  Caitlin Staley            =  +0.39      103  |   +0.97  713 |   -0.58 2168 |  +25.65  216 |  Alabama
1318  Hillary Dawson            =  +0.38      132  |   +0.20 1305 |   +0.18 1361 |   +9.91  726 |  Louisiana Tech
1319  Bella Hasan               =  +0.37      128  |   +0.47 1095 |   -0.10 1663 |   -0.18 1468 |  Southern Utah
1320  Marisa Chapman            =  +0.37      190  |   -0.71 2178 |   +1.07  559 |   +1.05 1362 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Jazmyne Jackson           =  +0.37      241  |   +1.31  539 |   -0.95 2489 |   -0.26 1474 |  Louisiana
1322  Lanaijha Johnson          =  +0.37      130  |   -0.14 1630 |   +0.51 1037 |   +0.83 1378 |  Sam Houston
1323  Emilie Brzoňová           =  +0.36       97  |   +0.30 1221 |   +0.06 1489 |   +1.28 1338 |  Virginia
1324  Ines Zounia               =  +0.36      123  |   +0.66  951 |   -0.30 1891 |   +3.25 1186 |  Grand Canyon
1325  Olivia McGhee             =  +0.36      140  |   -0.37 1851 |   +0.73  821 |   +7.21  903 |  Virginia
1326  Emily Eadie               =  +0.36      169  |   -0.19 1687 |   +0.55  985 |   +1.54 1317 |  Princeton
1327  Anika Hyland              =  +0.36       94  |   -0.03 1525 |   +0.39 1154 |   +0.14 1449 |  SFA
1328  Akeelah Lafleur           =  +0.35       92  |   -0.36 1838 |   +0.71  835 |   +0.74 1386 |  Towson
1329  Giana Hoddinott           =  +0.35      151  |   -0.39 1868 |   +0.74  814 |   -1.23 1553 |  Rider
1330  Reagan Hurst              =  +0.35      165  |   +1.19  597 |   -0.84 2408 |   -1.17 1548 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Madison Fitzgibbon        =  +0.35      259  |   +0.87  783 |   -0.52 2102 |   -1.55 1580 |  Milwaukee
1332  Jim'Miyah Branton         =  +0.34      162  |   -0.75 2219 |   +1.09  550 |   +6.55  945 |  Austin Peay
1333  Raina McGowens            =  +0.34      259  |   +0.19 1317 |   +0.15 1397 |   +5.69 1004 |  Furman
1334  Kirston Verhulst          =  +0.34      258  |   +0.21 1296 |   +0.13 1418 |   +0.21 1437 |  Middle Tenn.
1335  Paige Kohler              =  +0.34      190  |   -0.62 2094 |   +0.96  634 |   +2.08 1276 |  Fairfield
1336  Julia Wilson              =  +0.33      100  |   +0.95  728 |   -0.61 2196 |   +6.39  953 |  Gonzaga
1337  Caitlyn Martin            =  +0.33       84  |   -0.36 1837 |   +0.69  859 |   +4.41 1103 |  Fordham
1338  Grace Nelson              =  +0.33      149  |   -0.09 1587 |   +0.42 1120 |  +11.70  655 |  Illinois St.
1339  Nilah Rivera              =  +0.33       90  |   +0.06 1435 |   +0.27 1270 |   -3.92 1770 |  Hampton
1340  Madison Austin            =  +0.33      110  |   +0.79  844 |   -0.47 2049 |  +12.00  642 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Ruke Ogbevire             =  +0.33       80  |   +0.44 1121 |   -0.11 1686 |   +1.90 1294 |  Sam Houston
1342  Jordan Jones              =  +0.33      145  |   -0.26 1739 |   +0.58  947 |   +5.95  981 |  Florida
1343  NYA.ROBERTSON             =  +0.33       94  |   +0.29 1225 |   +0.03 1522 |   +9.04  786 |  Tennessee
1344  Madison Eddings           =  +0.32      117  |   +0.27 1237 |   +0.05 1496 |   -6.74 1990 |  Jackson St.
1345  J'Adore Young             =  +0.32      256  |   +0.83  812 |   -0.51 2093 |   -3.04 1695 |  Providence
1346  Izzy Sullivan             =  +0.32      104  |   +0.03 1459 |   +0.29 1253 |   -5.68 1907 |  Nevada
1347  Alexandra Cummins         =  +0.32      190  |   +0.47 1092 |   -0.15 1734 |   +2.15 1271 |  UC San Diego
1348  Ellie Richardson          =  +0.32      205  |   +0.29 1227 |   +0.03 1527 |   +9.33  766 |  Western Caro.
1349  Micah O'Dell              =  +0.32      263  |   -1.14 2532 |   +1.46  346 |   +3.26 1183 |  Mercer
1350  Aubrey Hishaw             =  +0.31      167  |   +0.03 1461 |   +0.27 1264 |  -13.00 2377 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Ilse de Vries             =  +0.30      155  |   +0.18 1319 |   +0.12 1434 |   -1.94 1603 |  Stanford
1352  Gianna Angiolet           =  +0.30      179  |   +0.05 1445 |   +0.25 1292 |   -6.95 2002 |  UTRGV
1353  Shirel Nahum              =  +0.30      199  |   +0.44 1118 |   -0.14 1728 |   +3.09 1192 |  UC Irvine
1354  Taia McMechan             =  +0.29      136  |   +0.67  941 |   -0.38 1971 |   -0.88 1524 |  Sacred Heart
1355  Elyn Bowers               =  +0.29      238  |   +0.93  743 |   -0.64 2221 |   +0.16 1445 |  Eastern Wash.
1356  Macey Fegan               =  +0.29      253  |   +0.70  912 |   -0.41 2002 |  -10.77 2244 |  Akron
1357  E'Zaria Adams             =  +0.28      141  |   +1.15  627 |   -0.87 2429 |   -0.04 1460 |  IU Indy
1358  Tristan Rickenbacker      =  +0.28      143  |   +0.42 1131 |   -0.14 1727 |   -3.38 1713 |  East Carolina
1359  Olivia Rodrigues          =  +0.28      183  |   -0.48 1973 |   +0.76  793 |   -2.45 1646 |  Providence
1360  Laura Hauge               =  +0.28      142  |   -0.01 1508 |   +0.29 1246 |   +2.71 1218 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Katie Diao                =  +0.27       95  |   +0.51 1053 |   -0.24 1826 |   +0.82 1379 |  Yale
1362  Kennedy Holman            =  +0.27      105  |   -1.07 2482 |   +1.34  409 |  +12.97  596 |  Oregon
1363  Madison Roman             =  +0.27      235  |   -0.07 1569 |   +0.34 1190 |   +2.88 1209 |  UAlbany
1364  Alicia Mitchell           =  +0.27       81  |   +0.50 1069 |   -0.23 1811 |   +1.55 1315 |  Columbia
1365  Delainey Miller           =  +0.27      217  |   +0.58 1010 |   -0.30 1900 |   +3.88 1146 |  Santa Clara
1366  Mary Amoateng             =  +0.27      377  |   -0.06 1558 |   +0.33 1212 |   +3.31 1180 |  George Mason
1367  Sydney Huber              =  +0.27      237  |   +1.80  343 |   -1.53 2822 |   +7.35  892 |  Murray St.
1368  Khadee Hession            =  +0.27      185  |   +0.32 1212 |   -0.05 1601 |  +14.18  551 |  Tulane
1369  Liv Collins               =  +0.27       96  |   +0.22 1281 |   +0.04 1510 |   -8.70 2115 |  Portland St.
1370  Avory DeCoite             =  +0.26       82  |   +0.15 1342 |   +0.11 1439 |   +0.37 1420 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Ella Wickstrom            =  +0.26      173  |   +0.13 1356 |   +0.13 1419 |   -2.13 1617 |  Buffalo
1372  Adrianna Gonzalez         =  +0.26      292  |   +1.11  643 |   -0.84 2412 |   -0.38 1484 |  Iona
1373  Mia James                 =  +0.26      170  |   +0.26 1246 |   +0.00 1550 |   -3.60 1739 |  Col. of Charleston
1374  Ava Card                  =  +0.26      130  |   +0.82  820 |   -0.56 2145 |   +9.87  729 |  Chattanooga
1375  Georgia Simonsen          =  +0.26      200  |   -0.19 1681 |   +0.44 1098 |   -1.87 1600 |  Radford
1376  Adama Badjie Coly         =  +0.25      133  |   +0.22 1285 |   +0.03 1524 |   -0.26 1473 |  FIU
1377  Ariadna Termis            =  +0.25      250  |   -0.23 1714 |   +0.48 1066 |   +0.46 1409 |  Georgia Tech
1378  Rubi Gray                 =  +0.25      188  |   -0.25 1731 |   +0.50 1049 |   +9.36  764 |  Fresno St.
1379  Mackenzie Shivers         =  +0.25      106  |   +0.01 1487 |   +0.24 1300 |   +7.70  873 |  Oregon St.
1380  Laia Crespin Pastor       =  +0.24      263  |   +0.65  966 |   -0.40 1994 |   +4.88 1062 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Emerald Parker            =  +0.24      206  |   -0.09 1589 |   +0.34 1205 |  +12.32  626 |  Texas A&M
1382  Zoe Stewart               =  +0.24      322  |   -0.07 1568 |   +0.31 1231 |   -1.20 1552 |  Howard
1383  Idara Udo                 =  +0.24      167  |   -0.26 1741 |   +0.50 1041 |   +1.67 1308 |  UTSA
1384  Tkiyah Nelson             =  +0.24      253  |   +0.48 1087 |   -0.24 1827 |   +6.04  977 |  Southern Ill.
1385  Aniyah Riddell            =  +0.24       94  |   +0.82  818 |   -0.58 2163 |   +8.09  844 |  Idaho
1386  Angelina Pelayo           =  +0.24      126  |   -0.31 1782 |   +0.55  986 |   -4.02 1776 |  Wofford
1387  Mackenzie Chatfield       =  +0.24      288  |   +0.53 1035 |   -0.30 1889 |   -4.44 1813 |  Washington St.
1388  Averi Aaron               =  +0.24      205  |   +0.08 1415 |   +0.15 1394 |   +7.20  905 |  Purdue
1389  Grace Hintz               =  +0.23      203  |   +0.81  829 |   -0.58 2160 |   +1.99 1283 |  Weber St.
1390  Jordan Barnes             =  +0.23       86  |   +0.48 1090 |   -0.25 1834 |   -0.30 1477 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Grace O'Sullivan          =  +0.23      258  |   +0.95  721 |   -0.72 2300 |   +2.46 1246 |  Princeton
1392  Denza Allen               =  +0.23      159  |   -0.01 1503 |   +0.24 1307 |   -5.89 1930 |  Valparaiso
1393  D'Myjah Bolds             =  +0.23      294  |   +1.44  464 |   -1.21 2677 |   +5.58 1011 |  Saint Louis
1394  Izzy McPherson            =  +0.23      244  |   -0.34 1817 |   +0.57  966 |   +7.31  895 |  Chattanooga
1395  Maya Linton               =  +0.23       91  |   +0.29 1226 |   -0.06 1617 |   +2.99 1202 |  UTSA
1396  Ava Persichetti           =  +0.23      289  |   +1.15  621 |   -0.93 2468 |   +8.72  806 |  Richmond
1397  Johanna Flores            =  +0.22      182  |   -0.19 1682 |   +0.41 1131 |   -3.44 1721 |  Iona
1398  Shariah Gailes            =  +0.22      182  |   +1.37  508 |   -1.15 2630 |   -3.07 1697 |  Canisius
1399  Shay Shippen              =  +0.22      129  |   +0.58 1005 |   -0.36 1960 |   -4.31 1803 |  Montana
1400  Rylee Bess                =  +0.22      268  |   -1.40 2720 |   +1.62  293 |   +7.18  909 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  CJ Wilson                 =  +0.22      287  |   -0.03 1528 |   +0.25 1287 |   -4.25 1799 |  South Alabama
1402  Eva Levingston            =  +0.22      159  |   +0.36 1168 |   -0.14 1722 |   -0.23 1470 |  Robert Morris
1403  Doyinsola Modesayor Lijir =  +0.22      183  |   +1.33  530 |   -1.11 2606 |   +8.22  837 |  DePaul
1404  Trinity Rowe              =  +0.22      205  |   +0.90  760 |   -0.68 2260 |   -0.59 1502 |  Western Ky.
1405  Amirah Anderson           =  +0.22      246  |   +1.43  468 |   -1.21 2678 |  +17.22  439 |  Alabama
1406  Janae Kent                =  +0.22      254  |   -0.14 1627 |   +0.35 1178 |   +9.36  763 |  Texas A&M
1407  Emma Haan                 =  +0.22      281  |   +1.42  475 |   -1.21 2675 |   -0.15 1464 |  Vermont
1408  Allie Daniels             =  +0.22      169  |   +0.94  731 |   -0.73 2306 |  -11.84 2313 |  Wright St.
1409  Marta Forsline            =  +0.21      249  |   +0.34 1184 |   -0.13 1714 |   +0.20 1439 |  UC Davis
1410  Naia Tanuvasa             =  +0.21      184  |   -0.68 2150 |   +0.89  681 |   +0.89 1372 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Nayli Padilla             =  +0.21      222  |   -0.04 1534 |   +0.25 1295 |   +0.48 1408 |  San Diego St.
1412  Madison Carlton           =  +0.21      149  |   +0.45 1113 |   -0.24 1824 |  +14.54  529 |  Houston
1413  SaBreya Monsanto          =  +0.21      136  |   -1.27 2624 |   +1.48  334 |   +0.38 1419 |  ETSU
1414  Nicole Steiner            =  +0.21      138  |   +0.32 1205 |   -0.11 1691 |   +7.48  884 |  UC Santa Barbara
1415  Joi Williams              =  +0.20      263  |   +0.89  771 |   -0.68 2258 |   +1.23 1341 |  App State
1416  Tierney Kelsey            =  +0.20      209  |   +1.00  689 |   -0.80 2379 |   +2.87 1210 |  Memphis
1417  Imani Daniel              =  +0.20      238  |   -0.48 1979 |   +0.68  862 |   -0.33 1480 |  Louisiana
1418  Ava Raymond               =  +0.20      187  |   +0.07 1421 |   +0.13 1421 |   +1.23 1342 |  UT Arlington
1419  Ava Zediker               =  +0.20      300  |   +0.49 1085 |   -0.28 1873 |   +1.50 1323 |  Creighton
1420  Jorah Eppley              =  +0.20      223  |   -0.01 1504 |   +0.20 1342 |  -10.96 2262 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Savannah Curry            =  +0.20      176  |   -0.33 1800 |   +0.52 1015 |   +9.29  769 |  South Fla.
1422  Norah Gessert             =  +0.20      172  |   -0.36 1834 |   +0.55  981 |   +2.16 1267 |  Creighton
1423  Joniyah Bland-Fitzpatrick =  +0.20      211  |   -0.26 1738 |   +0.45 1089 |   +2.07 1279 |  Bowling Green
1424  Audrey Annee              =  +0.19       98  |   -0.41 1889 |   +0.60  926 |   +3.26 1185 |  Army West Point
1425  Jaeda Murphy              =  +0.19      272  |   -0.44 1928 |   +0.64  896 |   -2.37 1639 |  Milwaukee
1426  Ashleigh Connor           =  +0.19      236  |   +0.11 1383 |   +0.08 1472 |  +12.28  628 |  Iowa St.
1427  Yanniah Boyd              =  +0.19      339  |   +0.88  776 |   -0.69 2270 |   -1.24 1554 |  Binghamton
1428  Nyla McFadden             =  +0.19      190  |   +0.15 1344 |   +0.04 1511 |   +7.27  900 |  UCF
1429  Bailey Flavell            =  +0.19      305  |   +0.15 1341 |   +0.04 1516 |   -5.36 1881 |  Hawaii
1430  Sara Schmerbach           =  +0.19      136  |   +0.71  903 |   -0.53 2113 |   +2.65 1226 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Sania Richardson          =  +0.18      229  |   -1.01 2440 |   +1.20  482 |   +5.77 1000 |  Auburn
1432  Savannah Stricker         =  +0.18      133  |   +0.09 1406 |   +0.08 1463 |   -3.03 1694 |  New Mexico
1433  Alli Zajac                =  +0.18       91  |   +0.93  746 |   -0.75 2334 |  -17.58 2608 |  Eastern Mich.
1434  Hayden Hearst             =  +0.18       83  |   +0.61  991 |   -0.43 2015 |  +16.57  464 |  Texas St.
1435  Erica King                =  +0.18      212  |   +0.17 1326 |   +0.01 1540 |   +0.80 1381 |  Youngstown St.
1436  Isabella Wesley           =  +0.17      241  |   +0.55 1025 |   -0.38 1976 |   -1.03 1534 |  Brown
1437  Lev Feiman                =  +0.16      221  |   -0.43 1906 |   +0.59  935 |   +3.68 1166 |  UC San Diego
1438  Julianna Almeida          =  +0.16      247  |   +1.66  395 |   -1.50 2802 |   -3.56 1735 |  Navy
1439  Rayne Wright              =  +0.16      165  |   +1.69  380 |   -1.53 2826 |   +7.48  885 |  Richmond
1440  Isabella Casey            =  +0.16      207  |   +1.07  657 |   -0.91 2462 |   +1.96 1287 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Mya Nicholson             =  +0.16      148  |   -0.67 2140 |   +0.83  737 |   -9.99 2194 |  UNI
1442  Johlana Tatum             =  +0.15      126  |   -0.71 2180 |   +0.86  705 |   -7.30 2027 |  Grambling
1443  Jocelyn Tate              =  +0.15      162  |   -0.33 1807 |   +0.49 1057 |  -21.94 2756 |  Southern U.
1444  Alexandra Eschmeyer       =  +0.15      291  |   -0.06 1561 |   +0.21 1335 |   -3.87 1763 |  Stanford
1445  Pahlyss Hokianga          =  +0.14      144  |   +0.02 1467 |   +0.12 1435 |   +7.78  863 |  Portland
1446  Payton Muma               =  +0.14      144  |   +0.77  858 |   -0.63 2208 |   -6.67 1981 |  Wyoming
1447  Tina Njike                =  +0.14      234  |   -0.37 1853 |   +0.52 1023 |   +4.17 1122 |  Penn
1448  Gabby Reynolds            =  +0.14      255  |   +0.89  769 |   -0.75 2332 |   +0.15 1447 |  George Washington
1449  Monajah Ford              =  +0.14      240  |   -0.79 2256 |   +0.93  658 |   -2.18 1621 |  South Carolina St.
1450  Timberlynn Yeast          =  +0.14      103  |   +0.64  974 |   -0.50 2083 |   +2.32 1259 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Amaya Redd                =  +0.13      155  |   -0.69 2156 |   +0.82  743 |   -2.13 1618 |  Tennessee Tech
1452  Tyler Edwards             =  +0.13      154  |   +0.40 1144 |   -0.27 1857 |   +2.57 1232 |  Loyola Maryland
1453  Avery Waddington          =  +0.13      194  |   +0.88  773 |   -0.75 2333 |   -5.78 1917 |  Montana
1454  Grace Koepke              =  +0.13      131  |   -0.48 1974 |   +0.61  923 |   -7.55 2038 |  American
1455  Yana Karamfilova          =  +0.13      147  |   -0.23 1716 |   +0.36 1171 |   -6.73 1988 |  Pacific
1456  Laura Silva               =  +0.13      208  |   -0.75 2223 |   +0.88  687 |   -1.54 1579 |  Winthrop
1457  Ema Rychtecka             =  +0.13      175  |   +0.88  772 |   -0.76 2342 |   -2.06 1611 |  Delaware
1458  Kate Schat                =  +0.12      160  |   +0.61  986 |   -0.49 2073 |   +3.97 1138 |  Santa Clara
1459  Chinenye Odenigbo         =  +0.12      178  |   +0.00 1490 |   +0.12 1436 |   -2.58 1657 |  Massachusetts
1460  Chelsy Singleton          =  +0.12      139  |   -0.30 1775 |   +0.42 1118 |   -6.07 1940 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Kyraha Parnell            =  +0.12      124  |   +0.27 1241 |   -0.15 1730 |   +7.07  918 |  Furman
1462  Brianne Bailey            =  +0.11       78  |   -0.07 1573 |   +0.19 1357 |   -4.49 1817 |  Montana St.
1463  Ariana Meriedy            =  +0.11      107  |   +0.39 1150 |   -0.28 1868 |   +2.27 1261 |  Temple
1464  Taelar Felton             =  +0.11      124  |   -0.18 1671 |   +0.29 1250 |  -23.48 2802 |  Southern U.
1465  Nevaeh Scott              =  +0.11      219  |   -0.01 1509 |   +0.12 1437 |   +1.12 1358 |  ULM
1466  Amanda Ajobiewe           =  +0.11      217  |   -0.11 1601 |   +0.22 1321 |   +4.97 1053 |  Georgetown
1467  Mia Bergstrom             =  +0.11      287  |   -0.06 1564 |   +0.17 1377 |   +4.72 1073 |  Saint Louis
1468  Jayla Constant            =  +0.11      260  |   -0.05 1548 |   +0.16 1392 |   -3.73 1750 |  UNLV
1469  Jordyn Dyer               =  +0.10      216  |   -0.42 1905 |   +0.53 1013 |   -6.71 1987 |  Pacific
1470  Olivia Medford            =  +0.10      178  |   -0.79 2250 |   +0.88  683 |   -7.93 2062 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Crystal Hardy             =  +0.10      102  |   -0.72 2197 |   +0.82  748 |   -8.38 2090 |  N.C. A&T
1472  Alexis Eberz              =  +0.09      176  |   +1.14  630 |   -1.04 2562 |   -0.25 1471 |  Villanova
1473  Kaylee Yarbrough          =  +0.09      190  |   -0.46 1949 |   +0.56  975 |  -10.37 2215 |  Samford
1474  Olivia Fleming            =  +0.09      249  |   -0.32 1790 |   +0.41 1127 |   -1.54 1578 |  Lehigh
1475  Brooklyn Hall             =  +0.09      186  |   +0.09 1407 |   -0.00 1553 |   +0.87 1374 |  Marquette
1476  Braxcynn Baker            =  +0.09      239  |   -0.54 2026 |   +0.64  898 |   +4.65 1083 |  Southern Ill.
1477  Brynn Lusby               =  +0.09       96  |   +0.25 1251 |   -0.16 1741 |   -6.61 1976 |  North Ala.
1478  Anna Gooden               =  +0.09      185  |   -0.15 1643 |   +0.24 1303 |   +5.00 1051 |  Kansas
1479  Liz Freihofer             =  +0.08      276  |   -0.62 2091 |   +0.70  849 |   +5.80  997 |  Eastern Ky.
1480  Jadeah Marshall           =  +0.08      104  |   -0.05 1555 |   +0.13 1422 |   -1.84 1598 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Brianna Byars             =  +0.07      316  |   +1.00  688 |   -0.93 2471 |   +3.03 1199 |  Georgetown
1482  Zoli Khalil               =  +0.07      217  |   -0.18 1666 |   +0.25 1293 |   -3.76 1754 |  Towson
1483  PATIENCE JOHN             =  +0.07       92  |   +0.17 1322 |   -0.11 1685 |  -16.37 2544 |  UMES
1484  Jasmynne Gibson           =  +0.06      197  |   +0.21 1292 |   -0.15 1732 |   +6.87  930 |  UCF
1485  Maeva GAUFFRENET          =  +0.06      157  |   -0.23 1717 |   +0.29 1248 |   +1.49 1326 |  Idaho St.
1486  Sophia Askew-Goncalves    =  +0.06      108  |   +0.16 1334 |   -0.10 1669 |  -10.94 2261 |  Grambling
1487  Cortney Howell            =  +0.06      132  |   -0.72 2198 |   +0.78  771 |   -3.37 1711 |  Manhattan
1488  Emma Hart                 =  +0.06      127  |   -0.66 2127 |   +0.71  837 |  -14.03 2419 |  Denver
1489  Taylor Smith              =  +0.06      260  |   +0.63  978 |   -0.57 2155 |   +3.19 1190 |  Gonzaga
1490  Ritorya Tamilo            =  +0.05      264  |   -0.16 1645 |   +0.21 1330 |   -6.04 1938 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Janie Bachmann            =  +0.05      219  |   -0.40 1884 |   +0.46 1082 |   -4.04 1778 |  Holy Cross
1492  Jaelynn Housey            =  +0.05      239  |   -0.33 1801 |   +0.38 1160 |   -4.42 1809 |  Fla. Atlantic
1493  Chloe Mann                =  +0.05      232  |   +0.25 1253 |   -0.20 1773 |   +0.96 1368 |  Grand Canyon
1494  Madison Lepley            =  +0.05      128  |   -0.20 1695 |   +0.25 1288 |   -2.99 1687 |  Purdue Fort Wayne
1495  Jordan Thomas             =  +0.05      133  |   +0.06 1427 |   -0.01 1569 |  +10.30  708 |  Georgia
1496  Tyana Walker              =  +0.05      233  |   +0.04 1458 |   +0.01 1537 |   +1.29 1337 |  Elon
1497  Lara Alonso               =  +0.05      196  |   -0.02 1519 |   +0.07 1482 |   +0.88 1373 |  Oregon St.
1498  Mia Mancini               =  +0.05      232  |   -0.30 1768 |   +0.34 1194 |   +5.44 1015 |  Bryant
1499  T'yana Todd               =  +0.05      229  |   +0.75  880 |   -0.70 2281 |   +1.60 1310 |  Grand Canyon
1500  Chloe Oliver              =  +0.04      234  |   +0.28 1231 |   -0.24 1825 |   +0.84 1377 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Nevaeh Parrish            =  +0.04       93  |   +0.64  969 |   -0.60 2190 |   +0.44 1412 |  Eastern Wash.
1502  Abby Jegede               =  +0.03      152  |   -0.85 2310 |   +0.88  684 |   -2.33 1633 |  Col. of Charleston
1503  Dorja Zaja                =  +0.03      112  |   -0.29 1759 |   +0.32 1225 |   +8.43  824 |  Wisconsin
1504  Lizzy Gruber              =  +0.03      213  |   +0.89  770 |   -0.86 2424 |   -4.34 1804 |  Maine
1505  Chloe Dix                 =  +0.02      118  |   +0.02 1479 |   +0.00 1547 |   -3.31 1707 |  Columbia
1506  Solenne Olenga            =  +0.02      164  |   +0.02 1471 |   -0.00 1558 |  -11.69 2305 |  Lamar University
1507  Brynn Smith               =  +0.02      114  |   -0.29 1756 |   +0.31 1233 |   +9.50  756 |  Portland
1508  Madison Ruff              =  +0.01      190  |   -0.46 1950 |   +0.48 1071 |   -2.05 1607 |  Winthrop
1509  Mia Moore                 =  +0.01      131  |   -1.59 2823 |   +1.60  301 |   -7.71 2049 |  Queens (NC)
1510  Savannah White            =  +0.01      224  |   +0.11 1391 |   -0.10 1666 |  -10.58 2233 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Karma Wynn                =  +0.01      128  |   +0.11 1376 |   -0.10 1675 |   -9.44 2166 |  Northwestern St.
1512  KaMyra Barber             =  +0.01      190  |   +0.10 1401 |   -0.09 1658 |   +2.70 1221 |  North Texas
1513  Believe Tshibangu         =  +0.01      144  |   +0.14 1349 |   -0.14 1721 |  -14.12 2429 |  Eastern Mich.
1514  Summah Hanson             =  +0.01      157  |   -0.69 2163 |   +0.70  848 |   +2.37 1255 |  UC Irvine
1515  Marina Radocaj            =  +0.01       97  |   -0.63 2097 |   +0.63  902 |   -8.69 2114 |  Pacific
1516  Morgan Maldonado          =  +0.00      182  |   +0.20 1306 |   -0.19 1769 |   +4.22 1119 |  Boise St.
1517  Jestiny Dixon             =  +0.00      161  |   -0.93 2386 |   +0.93  653 |  -22.81 2785 |  Southern U.
1518  Aidan Langley             =  +0.00      179  |   +0.12 1368 |   -0.12 1699 |   +1.91 1293 |  Loyola Maryland
1519  Alexis Hess               =  -0.00      138  |   -0.52 2009 |   +0.52 1022 |   +5.62 1009 |  Sacramento St.
1520  Mason Quinn               =  -0.00      205  |   +0.81  828 |   -0.81 2389 |   +3.33 1179 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Daisia Mitchell           =  -0.00      193  |   -1.16 2549 |   +1.16  508 |   +1.22 1345 |  App State
1522  Anastasija Veljovic       =  -0.01      193  |   -1.14 2530 |   +1.13  524 |   -3.89 1767 |  Fordham
1523  Anjanae Richardson        =  -0.01      239  |   +0.77  859 |   -0.78 2361 |   +1.71 1306 |  Memphis
1524  Juliana Rodger            =  -0.01      132  |   +1.31  538 |   -1.32 2729 |   -4.25 1798 |  Morehead St.
1525  Sumayah Sugapong          =  -0.01      252  |   +0.05 1440 |   -0.06 1618 |   +0.19 1440 |  Arizona
1526  Teriyah McFadden          =  -0.01      219  |   -1.34 2682 |   +1.33  418 |  -11.27 2282 |  LIU
1527  Jaidyn Elam               =  -0.01       77  |   -0.68 2145 |   +0.66  873 |   -0.52 1496 |  Arkansas St.
1528  Savannah Scott            =  -0.02      104  |   +0.25 1252 |   -0.26 1848 |   +5.42 1017 |  Auburn
1529  Karolina Padilla          =  -0.02       79  |   -0.59 2064 |   +0.58  959 |  -15.07 2488 |  Denver
1530  Ave Odegard               =  -0.02      117  |   +0.51 1064 |   -0.52 2108 |   -9.00 2136 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Kamryn Doty               =  -0.02      179  |   -0.77 2239 |   +0.75  798 |   +0.17 1442 |  Elon
1532  Morgan Borgstadt          =  -0.02      227  |   -1.79 2888 |   +1.77  227 |   -6.12 1943 |  UIW
1533  Maya Chocano              =  -0.03      119  |   -0.71 2189 |   +0.69  860 |   -1.12 1545 |  Arkansas St.
1534  Amber Scalia              =  -0.03      165  |   -0.57 2043 |   +0.54  991 |   +9.04  785 |  Miami (OH)
1535  Gabby Mundy               =  -0.03      148  |   +0.27 1235 |   -0.30 1899 |   -5.41 1885 |  Wofford
1536  Cori Allen                =  -0.03      152  |   +0.39 1152 |   -0.42 2008 |   -5.91 1932 |  Dayton
1537  Keelie O'Hollaren         =  -0.04      292  |   +0.02 1477 |   -0.05 1610 |   +1.32 1335 |  Air Force
1538  Kenleigh Woods            =  -0.04      239  |   -0.92 2377 |   +0.88  689 |   +5.35 1021 |  Eastern Ky.
1539  Zuri Ransom               =  -0.04      178  |   -0.87 2326 |   +0.83  736 |   -2.14 1619 |  Western Mich.
1540  Anna Wypych               =  -0.04       91  |   -0.62 2087 |   +0.58  953 |  +15.70  495 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Maya Aguilar              =  -0.04       92  |   +0.29 1229 |   -0.33 1925 |  -12.35 2339 |  Mercyhurst
1542  Theresa Biladi            =  -0.04      223  |   +0.24 1264 |   -0.28 1870 |  -12.21 2334 |  FDU
1543  Nevaeh Caffey             =  -0.04      329  |   +1.01  685 |   -1.06 2572 |   +5.35 1020 |  Missouri
1544  Whitney Hart              =  -0.05      140  |   +0.44 1116 |   -0.49 2075 |   +5.23 1030 |  Southern Miss.
1545  Elizabeth Johnson         =  -0.05      109  |   -0.24 1726 |   +0.19 1354 |  -11.15 2272 |  CSU Bakersfield
1546  Jacklynn Hosier           =  -0.05      263  |   +1.26  562 |   -1.31 2723 |   -0.15 1466 |  Vermont
1547  Dayana Mendes             =  -0.05      136  |   +0.24 1265 |   -0.29 1880 |  +18.87  391 |  Miami (FL)
1548  Aili Tanke                =  -0.05      225  |   -0.38 1863 |   +0.33 1216 |   -8.63 2109 |  Nevada
1549  Madison Huhn              =  -0.05       94  |   +1.02  678 |   -1.08 2586 |  -11.46 2296 |  UTRGV
1550  Aliyah Green              =  -0.05      118  |   -0.33 1798 |   +0.27 1271 |   -6.48 1965 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Vera Söderblom            =  -0.05      127  |   -0.14 1623 |   +0.08 1464 |   -2.56 1655 |  USC Upstate
1552  Zamyra Goode              =  -0.06       82  |   +0.20 1301 |   -0.26 1842 |   -4.49 1816 |  North Ala.
1553  Kenley McCarn             =  -0.06      306  |   +0.32 1204 |   -0.38 1974 |   -8.96 2131 |  Belmont
1554  Erin Rodgers              =  -0.06      150  |   -0.12 1610 |   +0.06 1488 |   -4.28 1801 |  Fla. Atlantic
1555  Hope Counts               =  -0.06      165  |   +0.13 1357 |   -0.20 1771 |   -8.96 2132 |  Lipscomb
1556  Aiyanna Culver            =  -0.07      100  |   +0.51 1062 |   -0.58 2159 |   +1.17 1351 |  ULM
1557  Amy Jakpa                 =  -0.07      117  |   -1.01 2438 |   +0.94  644 |   -2.55 1654 |  UNC Greensboro
1558  Skylie Barker             =  -0.07       83  |   +0.81  824 |   -0.88 2442 |   -3.43 1720 |  Idaho St.
1559  Frances Ulysse            =  -0.07      205  |   +1.19  599 |   -1.26 2701 |   -1.75 1590 |  Delaware
1560  Cherish Haywood           =  -0.08      192  |   -0.59 2062 |   +0.51 1032 |   -1.61 1584 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Destini Craig             =  -0.08      212  |   +1.32  535 |   -1.40 2758 |   +0.41 1416 |  IU Indy
1562  Kamille Brown             =  -0.08      171  |   +0.83  813 |   -0.91 2455 |   -2.56 1656 |  Western Ky.
1563  D'Asia Thomas-Harris      =  -0.08      209  |   -0.12 1604 |   +0.04 1517 |   +9.74  737 |  Arkansas
1564  Kennedy Hall              =  -0.08       98  |   -0.29 1763 |   +0.21 1334 |   -7.13 2015 |  Hampton
1565  Kamari Sims               =  -0.08      205  |   +0.58 1008 |   -0.66 2241 |   -0.41 1487 |  George Washington
1566  Kylie Diaz                =  -0.08      138  |   -0.16 1648 |   +0.08 1469 |   +2.09 1275 |  UMass Lowell
1567  Talasia Thomas            =  -0.09      134  |   +0.31 1216 |   -0.40 1990 |   -6.64 1977 |  Kansas City
1568  Daria Shishkina           =  -0.09      241  |   -0.26 1743 |   +0.17 1370 |   +0.29 1430 |  UAlbany
1569  Nuria Mucongo             =  -0.09       79  |   -0.36 1842 |   +0.27 1267 |   -2.19 1623 |  ULM
1570  Lanelle Wright            =  -0.09      152  |   -0.09 1588 |   +0.00 1551 |   +0.93 1371 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jorynn Ross               =  -0.10      118  |   +0.11 1393 |   -0.20 1778 |  +13.03  593 |  Houston
1572  Janna Vogelaar            =  -0.10      204  |   +0.14 1353 |   -0.23 1816 |   -3.76 1753 |  Col. of Charleston
1573  Jayla McClinton           =  -0.10      126  |   +0.44 1114 |   -0.55 2132 |   -5.97 1936 |  SIUE
1574  Sophie Lentfer            =  -0.10      199  |   -0.79 2259 |   +0.69  856 |   -0.56 1501 |  UC Davis
1575  Eunicia Salgado           =  -0.10      283  |   +0.22 1287 |   -0.32 1920 |   +1.04 1364 |  Boston College
1576  Francesca Schiro          =  -0.10      362  |   +0.21 1295 |   -0.31 1914 |   +0.20 1438 |  Siena
1577  Felicia Jacobs            =  -0.11      147  |   -1.41 2732 |   +1.31  430 |   -2.06 1610 |  Hofstra
1578  Elizaveta Filchagina      =  -0.11       86  |   +0.81  823 |   -0.92 2465 |   -6.53 1967 |  Washington St.
1579  Aeris Macon               =  -0.11      131  |   -0.44 1925 |   +0.33 1209 |   -6.54 1970 |  Grambling
1580  Ariella Henigan           =  -0.11      261  |   -0.95 2396 |   +0.84  725 |   -2.74 1671 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Promise Njoku             =  -0.11       97  |   -1.46 2762 |   +1.35  402 |   +5.43 1016 |  UNCW
1582  Kayte-Madison Bjornstad   =  -0.11      176  |   +0.34 1185 |   -0.45 2034 |  -10.83 2250 |  Samford
1583  Jasmine Timmerson         =  -0.11      107  |   -0.61 2084 |   +0.50 1045 |   +4.83 1068 |  Davidson
1584  Mya Skoff                 =  -0.12      270  |   +0.83  816 |   -0.94 2484 |   -4.15 1787 |  Omaha
1585  Torri James               =  -0.12      159  |   +0.76  864 |   -0.88 2441 |   -2.01 1604 |  Western Ky.
1586  Lianna Baxter             =  -0.12      133  |   -0.39 1870 |   +0.27 1269 |   -3.23 1703 |  Oakland
1587  Carol Silva               =  -0.12      224  |   -0.04 1536 |   -0.08 1639 |   +1.89 1295 |  Bowling Green
1588  Mary Gibbons              =  -0.12      212  |   -0.29 1757 |   +0.17 1376 |   -5.18 1870 |  Navy
1589  Karis Thomas              =  -0.12      190  |   +0.04 1457 |   -0.16 1737 |   -1.86 1599 |  Purdue Fort Wayne
1590  Morgan Sieper             =  -0.12      225  |   +0.41 1135 |   -0.54 2124 |   -7.47 2034 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Kirstine Munk             =  -0.12      194  |   -0.51 1997 |   +0.39 1153 |  -12.52 2347 |  Portland St.
1592  Anja Ekstrom              =  -0.12      133  |   +0.72  899 |   -0.84 2411 |   -9.86 2189 |  McNeese
1593  Magda Freire              =  -0.13       82  |   -0.17 1653 |   +0.04 1513 |   +0.68 1396 |  Dartmouth
1594  Hannah Robbins            =  -0.13      193  |   -0.24 1724 |   +0.11 1441 |   +2.33 1258 |  Weber St.
1595  Jenna Villa               =  -0.13      286  |   +0.43 1127 |   -0.55 2139 |   +0.75 1384 |  Oregon St.
1596  Wilma Tuomi               =  -0.13      226  |   -0.45 1936 |   +0.32 1226 |   -0.93 1530 |  Iona
1597  Kobi Barnes               =  -0.13      178  |   +1.11  645 |   -1.24 2691 |   +0.45 1411 |  West Ga.
1598  Kiarra McElrath           =  -0.13      242  |   -1.54 2798 |   +1.41  371 |   -6.67 1983 |  Hampton
1599  Aliyah Duval              =  -0.14      150  |   +0.32 1211 |   -0.45 2037 |  -16.76 2558 |  Oral Roberts
1600  Kaitlyn Duhon             =  -0.14      219  |   +0.04 1455 |   -0.18 1750 |   +4.73 1072 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Camri Hobbs               =  -0.14      145  |   +0.32 1208 |   -0.46 2041 |   +7.35  893 |  Western Caro.
1602  Daniele Paunksnyte        =  -0.14      315  |   -0.14 1635 |   +0.00 1543 |   +0.68 1395 |  Boston College
1603  Seleh Harmon              =  -0.14      185  |   +0.49 1079 |   -0.63 2214 |   +0.22 1435 |  Pepperdine
1604  Maddie Rice               =  -0.14      209  |   +0.41 1137 |   -0.55 2135 |   +5.29 1024 |  UMass Lowell
1605  Shelcie LeBlanc           =  -0.14      139  |   -0.18 1675 |   +0.04 1514 |   +0.06 1452 |  Nicholls
1606  Kya Smith                 =  -0.14      265  |   -0.14 1634 |   +0.00 1549 |   +0.76 1383 |  Army West Point
1607  Anna Bassett              =  -0.14      175  |   -0.31 1785 |   +0.17 1379 |   -0.78 1516 |  UC Davis
1608  Georgi Buzzetti           =  -0.14       92  |   -0.38 1862 |   +0.24 1304 |   -2.23 1626 |  North Florida
1609  Kiaya Davis               =  -0.15      139  |   +0.57 1015 |   -0.71 2294 |   -7.74 2051 |  Campbell
1610  Sienna Papanastasiou-Thom =  -0.15      239  |   +1.23  579 |   -1.38 2752 |   -0.69 1509 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Emma Blair                =  -0.15      129  |   -0.56 2038 |   +0.41 1132 |   -2.90 1678 |  USC Upstate
1612  Dany Diaz                 =  -0.15      154  |   -0.81 2283 |   +0.67  870 |   +0.15 1446 |  Siena
1613  Sarah Taub                =  -0.15       92  |   -0.74 2216 |   +0.59  933 |  -10.12 2198 |  McNeese
1614  Lexi Carnegie             =  -0.15      110  |   -0.29 1761 |   +0.14 1414 |   +4.69 1077 |  Monmouth
1615  Norah Clark               =  -0.16      223  |   -0.67 2139 |   +0.51 1030 |   -8.96 2133 |  Wyoming
1616  Alanna Benoit             =  -0.16      159  |   -0.41 1886 |   +0.25 1291 |   -5.89 1928 |  Quinnipiac
1617  Gabby Wilke               =  -0.16      141  |   -0.38 1866 |   +0.22 1320 |   -4.55 1824 |  Loyola Chicago
1618  Braylee Winfrey           =  -0.16      169  |   +0.54 1034 |   -0.70 2276 |   -3.82 1760 |  SFA
1619  Silvia Gonzalez           =  -0.16      183  |   +0.51 1059 |   -0.67 2247 |   +1.45 1329 |  Cleveland St.
1620  Zahra King                =  -0.16      229  |   -0.48 1980 |   +0.32 1221 |   +6.10  975 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Idaysia Mercer            =  -0.16      139  |   -0.20 1694 |   +0.04 1518 |   -3.67 1745 |  Longwood
1622  Kaylea Lacey              =  -0.16      225  |   +0.08 1419 |   -0.24 1823 |   -2.47 1647 |  Wichita St.
1623  Katlin Kangur             =  -0.17       92  |   +0.36 1164 |   -0.53 2116 |   +5.61 1010 |  Idaho
1624  Emma Zuccon               =  -0.17      141  |   +0.48 1088 |   -0.65 2230 |   -3.38 1715 |  UAlbany
1625  Carla Viegas              =  -0.17      262  |   +0.49 1074 |   -0.66 2239 |   +1.83 1300 |  Duquesne
1626  Kat Righeimer             =  -0.17      144  |   +2.24  215 |   -2.40 3023 |   +0.44 1413 |  Northwestern
1627  Aoibhe Gormley            =  -0.17      146  |   +0.12 1370 |   -0.29 1879 |   -4.20 1790 |  Boston U.
1628  Nika Lokica               =  -0.18      265  |   +0.81  830 |   -0.99 2511 |   -2.38 1640 |  Purdue Fort Wayne
1629  Brynna Pukis              =  -0.18      149  |   -1.21 2582 |   +1.03  590 |   +7.03  921 |  Idaho
1630  Mylea Monahan             =  -0.18      279  |   -0.98 2418 |   +0.80  753 |   -5.80 1920 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Emily Bratton             =  -0.18      168  |   +0.23 1273 |   -0.42 2005 |   -1.03 1533 |  Marshall
1632  Kayla Washington          =  -0.18      107  |   +0.82  819 |   -1.00 2525 |   -6.99 2007 |  Longwood
1633  Milagros Morell           =  -0.19      149  |   +0.01 1484 |   -0.20 1774 |   -7.82 2057 |  Oakland
1634  Grace Foster              =  -0.19      188  |   +0.17 1324 |   -0.36 1955 |   +3.22 1188 |  Boise St.
1635  Allison Clarke            =  -0.19      192  |   +1.39  500 |   -1.57 2845 |   +8.09  845 |  LMU (CA)
1636  Mary-Kate Tshibuabua      =  -0.19      241  |   +0.58 1009 |   -0.77 2346 |   +2.12 1273 |  George Mason
1637  Desireck Nieves           =  -0.19      241  |   -0.45 1945 |   +0.27 1276 |  -12.62 2352 |  Stetson
1638  Carmaya Bowman            =  -0.19      101  |   -0.49 1983 |   +0.30 1240 |   -8.68 2113 |  Mercyhurst
1639  Kimora Jenkins            =  -0.19      105  |   +0.12 1375 |   -0.31 1908 |   -2.92 1680 |  Mercer
1640  Peyton Jones              =  -0.19      203  |   +0.11 1394 |   -0.30 1894 |   +9.72  740 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Karissa Antoine           =  -0.20      191  |   +0.23 1275 |   -0.43 2014 |   -0.54 1500 |  Siena
1642  Olivia Shaughnessy        =  -0.20      122  |   -0.95 2394 |   +0.75  800 |   +3.22 1187 |  Loyola Maryland
1643  Cate MacDonald            =  -0.20      215  |   +0.33 1190 |   -0.53 2119 |   +1.28 1339 |  Dartmouth
1644  Caia Rose                 =  -0.20      173  |   -0.49 1981 |   +0.29 1255 |   +9.51  755 |  Wisconsin
1645  Isabel Joao               =  -0.20      234  |   -0.56 2039 |   +0.36 1174 |   +1.88 1297 |  UTEP
1646  Aysia Hinton              =  -0.20      177  |   -0.36 1843 |   +0.16 1384 |  -16.64 2556 |  N.C. Central
1647  Celaine Ricco             =  -0.20      112  |   -0.65 2123 |   +0.45 1093 |  +10.81  686 |  Syracuse
1648  Deja Evans                =  -0.20      188  |   -0.02 1520 |   -0.18 1757 |   -5.55 1897 |  Saint Joseph's
1649  Ali'a Matavao             =  -0.20       97  |   -0.96 2399 |   +0.75  797 |   +5.12 1038 |  LMU (CA)
1650  Channing Williams         =  -0.21      131  |   -0.42 1899 |   +0.21 1333 |  -17.38 2592 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Clara Koulibaly           =  -0.21      134  |   -0.21 1699 |   -0.00 1559 |   -3.01 1691 |  Wichita St.
1652  Jada Graves               =  -0.21      141  |   -1.12 2510 |   +0.90  674 |  -11.46 2293 |  Lamar University
1653  Fatima Ibrahim            =  -0.21      107  |   +0.62  980 |   -0.84 2406 |   +0.68 1393 |  Dayton
1654  Trinity Massenberg        =  -0.21      173  |   -0.00 1497 |   -0.21 1787 |   -0.14 1463 |  George Mason
1655  Macie Taylor              =  -0.22      245  |   +0.37 1162 |   -0.58 2172 |   +0.00 1457 |  Cleveland St.
1656  Quinn Boettinger          =  -0.22      152  |   -0.17 1654 |   -0.05 1603 |   -4.21 1791 |  Navy
1657  Mia Nicastro              =  -0.22      235  |   +0.16 1332 |   -0.38 1973 |   -2.12 1616 |  Western Ill.
1658  Keileen Thompson-Edwards  =  -0.22       77  |   -0.70 2170 |   +0.48 1063 |  -22.96 2790 |  N.C. Central
1659  Maya Woodson              =  -0.22      159  |   -0.73 2212 |   +0.51 1028 |   -7.60 2041 |  Hampton
1660  Yirsy Quéliz              =  -0.22      242  |   -0.75 2226 |   +0.53 1002 |   +0.74 1387 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Kaitlin Cassidy           =  -0.22      141  |   +0.51 1055 |   -0.73 2319 |   -5.38 1882 |  SIUE
1662  Marya Hudgins             =  -0.23      107  |   -0.46 1947 |   +0.23 1316 |  +13.28  580 |  West Virginia
1663  Chloe Vasquez             =  -0.23      313  |   -0.38 1857 |   +0.15 1401 |   -1.72 1587 |  Iona
1664  Joi Johnson               =  -0.23       94  |   +0.04 1451 |   -0.27 1859 |  -11.31 2285 |  Jackson St.
1665  Princess Moody            =  -0.23      294  |   -1.44 2744 |   +1.20  481 |   -3.58 1736 |  Providence
1666  Feryal Defne Atli         =  -0.24      175  |   +0.68  927 |   -0.92 2464 |   -0.40 1486 |  App State
1667  Inés Sotelo Míguez        =  -0.24      352  |   -0.31 1784 |   +0.07 1476 |   -5.09 1868 |  Stanford
1668  Kaleigh Heywood           =  -0.24       78  |   -0.20 1692 |   -0.04 1595 |  -14.73 2463 |  Alabama St.
1669  Peyton White              =  -0.24       99  |   -0.72 2193 |   +0.48 1062 |   -5.51 1894 |  Towson
1670  Alanna Tatum              =  -0.24      107  |   -1.24 2603 |   +1.00  609 |   -2.35 1636 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Alana Rouser              =  -0.24      138  |   +0.07 1422 |   -0.31 1910 |   -2.92 1681 |  Charlotte
1672  Maya Thompson             =  -0.24      132  |   +1.81  337 |   -2.06 2960 |   -6.28 1953 |  New Mexico
1673  Leah West                 =  -0.25       83  |   +0.74  882 |   -0.99 2510 |  -11.03 2265 |  Belmont
1674  Rita Nazario              =  -0.25      196  |   +0.01 1482 |   -0.26 1849 |   -5.08 1867 |  CSUN
1675  Kirsten Lewis-Williams    =  -0.25      238  |   -0.77 2236 |   +0.51 1029 |   +4.99 1052 |  Eastern Ky.
1676  Lina Falk                 =  -0.25      197  |   -1.04 2453 |   +0.79  761 |   -0.26 1472 |  Pepperdine
1677  Emma Zuniga               =  -0.25      232  |   +0.87  781 |   -1.13 2613 |  -11.90 2320 |  Portland St.
1678  Fabiana Poindujour        =  -0.26      200  |   +0.11 1377 |   -0.37 1967 |   -5.74 1913 |  LIU
1679  Josie Gilvin              =  -0.26      190  |   -0.43 1907 |   +0.17 1375 |   -3.90 1768 |  Western Ky.
1680  Liv Yergensen             =  -0.26      127  |   -1.25 2610 |   +0.99  616 |   -6.91 1999 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Lizzie Holder             =  -0.26      146  |   -0.04 1532 |   -0.23 1808 |   -6.44 1962 |  Navy
1682  NaTallia Urlacher         =  -0.26      207  |   -0.85 2308 |   +0.59  942 |   -9.33 2160 |  Saint Mary's (CA)
1683  Alaina Dadzie             =  -0.26      106  |   +0.96  715 |   -1.23 2685 |   -0.36 1481 |  Bucknell
1684  ALEX.CROUSE               =  -0.26      152  |   +0.02 1478 |   -0.28 1871 |   -3.67 1746 |  SFA
1685  Caroline Lyles            =  -0.27      185  |   -0.85 2306 |   +0.58  950 |   -9.78 2185 |  Tarleton St.
1686  Eva Wilkerson             =  -0.27      202  |   -1.32 2663 |   +1.05  572 |   -4.55 1826 |  Towson
1687  Samantha Serrano          =  -0.27      145  |   -0.68 2153 |   +0.41 1122 |   -7.82 2056 |  East Texas A&M
1688  Angelina Nice             =  -0.27      249  |   -0.93 2383 |   +0.65  880 |   -4.01 1774 |  Radford
1689  Mya Moore                 =  -0.27      106  |   -1.08 2491 |   +0.80  751 |   +2.95 1205 |  Xavier
1690  Ma'Riya Vincent           =  -0.27      217  |   -0.75 2221 |   +0.48 1070 |   -2.93 1682 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Paige Engels              =  -0.28      115  |   -0.45 1937 |   +0.17 1371 |   -9.80 2186 |  Cornell
1692  Maddie Heiss              =  -0.28      279  |   +0.18 1318 |   -0.46 2042 |   -7.29 2026 |  Wofford
1693  Alden Yergey              =  -0.28      158  |   +0.22 1282 |   -0.50 2090 |   +2.79 1215 |  UMBC
1694  Sanai Tyler               =  -0.28       83  |   -0.79 2252 |   +0.51 1035 |   +3.46 1175 |  Monmouth
1695  Ava Locklear              =  -0.28      270  |   -1.01 2435 |   +0.73  824 |   +3.04 1198 |  NJIT
1696  Carolina Williams         =  -0.28      213  |   -0.05 1547 |   -0.23 1817 |   +4.66 1082 |  New Hampshire
1697  Ally Pape                 =  -0.29      134  |   -0.88 2338 |   +0.59  932 |   -6.95 2001 |  Cornell
1698  Skye Owen                 =  -0.29      105  |   -0.29 1755 |   +0.00 1552 |   -2.47 1648 |  Florida
1699  Julia Karpell             =  -0.29       99  |   +0.04 1453 |   -0.33 1924 |   -3.88 1764 |  Rider
1700  Niera Stevens             =  -0.29       76  |   -1.07 2487 |   +0.79  763 |   -5.68 1908 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Marta Fernandez           =  -0.29      166  |   +0.05 1446 |   -0.34 1936 |   +0.08 1451 |  Cincinnati
1702  Paris Lauro               =  -0.29      115  |   +0.43 1124 |   -0.73 2304 |   +1.05 1363 |  Weber St.
1703  Ashley Garner             =  -0.29      147  |   -0.91 2376 |   +0.62  910 |   -0.74 1514 |  UAB
1704  Lily Graves               =  -0.29      129  |   -0.91 2375 |   +0.62  911 |  -11.81 2311 |  Southern Ind.
1705  Brenna Burk               =  -0.30      229  |   -0.33 1804 |   +0.03 1520 |  -10.18 2201 |  Little Rock
1706  Ava Sawi                  =  -0.30      162  |   -0.82 2288 |   +0.53 1010 |   +4.37 1105 |  Furman
1707  Myriam Traore             =  -0.30      238  |   -0.59 2063 |   +0.30 1243 |   -0.23 1469 |  Robert Morris
1708  Mariah Cross              =  -0.30      146  |   -0.22 1705 |   -0.07 1633 |   +1.37 1332 |  Temple
1709  Kyra Perkins              =  -0.30      138  |   +0.00 1492 |   -0.30 1896 |   -2.68 1667 |  Ga. Southern
1710  Morgan Matthews           =  -0.30      228  |   -0.17 1655 |   -0.13 1718 |   +0.53 1404 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Rylie Whitehair           =  -0.30      121  |   +0.69  924 |   -0.99 2513 |  -10.61 2234 |  UTRGV
1712  Jade Rucker               =  -0.30      121  |   -1.33 2675 |   +1.03  587 |   +5.03 1050 |  Austin Peay
1713  Jalyn Brown               =  -0.31      222  |   +0.90  762 |   -1.20 2672 |   -1.73 1588 |  UT Arlington
1714  Kendal Brueggen           =  -0.31      140  |   -0.18 1661 |   -0.13 1717 |   +1.13 1357 |  Missouri St.
1715  Da'Brya Clark             =  -0.31      180  |   -0.03 1529 |   -0.27 1864 |   -2.36 1637 |  Charlotte
1716  Elle Blatchford           =  -0.31      168  |   +0.16 1339 |   -0.46 2045 |   -1.50 1573 |  North Florida
1717  Cece McNair               =  -0.31      158  |   -0.05 1545 |   -0.26 1846 |   -4.02 1775 |  Milwaukee
1718  Destiny Whitaker          =  -0.31       77  |   -0.48 1968 |   +0.17 1381 |   -7.63 2044 |  UIW
1719  Chikae Desdunes           =  -0.31      138  |   -1.18 2558 |   +0.86  702 |   +9.28  770 |  Rutgers
1720  Amina Gray                =  -0.31      275  |   -0.72 2192 |   +0.40 1137 |   -0.61 1505 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Finley van Bree           =  -0.31      115  |   -0.23 1715 |   -0.08 1645 |   +4.62 1088 |  Western Caro.
1722  Blayke Brackens           =  -0.31      114  |   -0.51 1996 |   +0.19 1353 |   -7.03 2011 |  East Texas A&M
1723  Anja Djukic               =  -0.32      162  |   -0.61 2085 |   +0.30 1242 |   -3.78 1756 |  Coastal Carolina
1724  Maeve McErlane            =  -0.32       83  |   -0.08 1580 |   -0.23 1818 |   +6.87  929 |  Colorado
1725  Osadebamwen Igbinedion Om =  -0.32      162  |   -0.65 2124 |   +0.34 1207 |   -9.51 2171 |  Valparaiso
1726  Mary Copple               =  -0.32       94  |   -1.26 2619 |   +0.94  645 |   -5.57 1898 |  Canisius
1727  Ofek Talker               =  -0.32      119  |   +0.28 1233 |   -0.60 2185 |   +7.78  860 |  DePaul
1728  Maria Stefancova          =  -0.32       77  |   -1.18 2563 |   +0.86  708 |  -17.43 2594 |  North Ala.
1729  Valencia Fontenelle-Posso =  -0.32      242  |   +0.02 1481 |   -0.34 1937 |  -14.09 2426 |  McNeese
1730  Mya Wardle                =  -0.32      342  |   -1.06 2477 |   +0.74  816 |   -2.34 1635 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Ella Mahaffey             =  -0.33      162  |   -0.30 1777 |   -0.02 1575 |   -3.17 1702 |  Colgate
1732  Vivian Onugha             =  -0.33      150  |   -0.54 2023 |   +0.21 1332 |   -6.48 1964 |  Fla. Atlantic
1733  Emory Klatt               =  -0.34      182  |   +0.70  907 |   -1.04 2560 |   -5.89 1929 |  Kent St.
1734  Megan Hollingsworth       =  -0.34      257  |   -1.28 2629 |   +0.94  648 |   -0.02 1459 |  Boston College
1735  Helena Danielewicz        =  -0.34      169  |   +0.24 1258 |   -0.58 2171 |   +6.34  958 |  Wake Forest
1736  Alexandra Eldredge        =  -0.34      147  |   -1.67 2852 |   +1.33  425 |   +0.37 1421 |  Dartmouth
1737  Tali Fa'i                 =  -0.34      119  |   -0.67 2144 |   +0.33 1215 |   +2.74 1217 |  Sacramento St.
1738  Katelyn Field             =  -0.34       90  |   +0.22 1284 |   -0.57 2151 |   +2.20 1263 |  Oregon St.
1739  Reagan Sipla              =  -0.35      220  |   -0.33 1799 |   -0.02 1573 |   -1.81 1595 |  IU Indy
1740  Aniya Palmer              =  -0.35      127  |   -1.40 2716 |   +1.05  573 |   -9.46 2167 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Shakirah Edwards          =  -0.35      221  |   -0.76 2233 |   +0.41 1129 |   -7.88 2061 |  Troy
1742  Tessa Towers              =  -0.35      231  |   +0.42 1130 |   -0.77 2357 |   -8.39 2092 |  Ball St.
1743  Alena Fusetti             =  -0.35      167  |   -0.12 1605 |   -0.24 1820 |   -7.54 2037 |  Mercyhurst
1744  AISSATOU.KEITA            =  -0.36       87  |   -0.66 2131 |   +0.30 1236 |   +2.63 1229 |  New Mexico St.
1745  Bailey Timmons            =  -0.36      210  |   -1.13 2525 |   +0.78  773 |   -1.44 1568 |  Louisiana
1746  Ashley Chea               =  -0.36      291  |   +0.69  923 |   -1.05 2566 |   +0.85 1376 |  Princeton
1747  Olivia Brown              =  -0.36      197  |   +0.20 1307 |   -0.56 2140 |  -13.98 2415 |  Wright St.
1748  Stacy Chovino             =  -0.36      235  |   -0.44 1917 |   +0.07 1475 |   +4.10 1129 |  New Mexico St.
1749  Khloe Lemon               =  -0.36      193  |   -0.49 1985 |   +0.13 1429 |   +4.93 1056 |  High Point
1750  Drew Jordon               =  -0.36      144  |   -1.40 2715 |   +1.03  585 |   -7.19 2019 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Alyse Aby                 =  -0.37      157  |   -0.18 1670 |   -0.19 1761 |   -2.64 1661 |  Eastern Wash.
1752  Charlotte Tuhy            =  -0.37      117  |   +0.10 1396 |   -0.47 2051 |   -5.66 1905 |  Stanford
1753  Rezia Castillo            =  -0.37      232  |   -0.32 1789 |   -0.05 1605 |   -4.52 1820 |  East Texas A&M
1754  Avery Gordon              =  -0.37      138  |   +0.11 1380 |   -0.48 2062 |   +3.78 1153 |  Purdue
1755  Claudia Fiel              =  -0.37      231  |   -0.91 2367 |   +0.54  993 |   +0.79 1382 |  Iona
1756  Molly O'Riordan           =  -0.37      226  |   -0.66 2133 |   +0.29 1245 |   -3.51 1729 |  Dayton
1757  Ryann Jennings            =  -0.37      271  |   +0.52 1042 |   -0.89 2447 |   -2.03 1606 |  Lehigh
1758  Grace Carstensen          =  -0.37      122  |   -1.23 2598 |   +0.86  712 |   -8.04 2067 |  Fla. Atlantic
1759  Grace Knutson             =  -0.38       79  |   -0.26 1740 |   -0.12 1695 |   -7.00 2008 |  Drake
1760  Eva Bradshaw              =  -0.38       76  |   -0.08 1576 |   -0.30 1893 |   -5.86 1926 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Keyarah Rainey            =  -0.38       88  |   +0.60  994 |   -0.98 2509 |   -3.68 1748 |  Towson
1762  Beautiful Waheed          =  -0.38      181  |   -0.99 2423 |   +0.61  920 |   +6.30  963 |  Arkansas
1763  MADDIE.LEACH              =  -0.38      142  |   -0.21 1703 |   -0.17 1746 |   +4.84 1067 |  James Madison
1764  Rosa Smith                =  -0.38      176  |   -0.87 2323 |   +0.48 1061 |   +0.68 1394 |  UC San Diego
1765  Maiesha Washington        =  -0.39      181  |   -0.92 2379 |   +0.53 1003 |   +0.51 1406 |  Missouri St.
1766  Mia Broom                 =  -0.39      290  |   +0.12 1362 |   -0.51 2097 |   -0.48 1493 |  Columbia
1767  Linda Amaning             =  -0.39      124  |   -0.34 1812 |   -0.05 1608 |   -5.72 1910 |  Central Ark.
1768  Emerie Bohanon            =  -0.39       85  |   +0.12 1372 |   -0.51 2094 |   -3.58 1737 |  Central Ark.
1769  Kodee Williams-Sefo       =  -0.39      142  |   -0.73 2206 |   +0.34 1204 |   +2.48 1241 |  Xavier
1770  Makayla Presser-Palmer    =  -0.39      210  |   -0.34 1811 |   -0.06 1612 |   -3.38 1714 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Kennedy Herrig            =  -0.40       84  |   -0.29 1765 |   -0.11 1682 |   -4.88 1851 |  Western Ill.
1772  Audrey Bhesania           =  -0.40      128  |   -0.52 2007 |   +0.11 1438 |  -10.40 2217 |  Saint Mary's (CA)
1773  Sydney Mobley             =  -0.40      150  |   -0.16 1646 |   -0.24 1829 |  +13.23  584 |  Ohio St.
1774  Clearia Peterson          =  -0.40      112  |   -0.92 2381 |   +0.52 1026 |   +2.15 1270 |  Austin Peay
1775  Bolanle Yussuf            =  -0.41      108  |   -0.72 2201 |   +0.32 1227 |  +11.17  672 |  BYU
1776  Klarissa Goode            =  -0.41      115  |   +0.39 1153 |   -0.80 2374 |   -3.69 1749 |  Binghamton
1777  Dionne Madjo              =  -0.41      160  |   -0.34 1810 |   -0.07 1632 |   +0.21 1436 |  San Diego St.
1778  Makayla Johnson           =  -0.41      248  |   -1.32 2661 |   +0.91  670 |   +1.29 1336 |  George Mason
1779  Caylee Simpson            =  -0.41      139  |   -1.08 2495 |   +0.67  868 |  -13.52 2403 |  Alabama St.
1780  Myka Perry                =  -0.41      188  |   -0.04 1539 |   -0.37 1964 |   -4.43 1810 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Terryauna Griffin         =  -0.41       80  |   -0.46 1951 |   +0.05 1498 |   -0.80 1518 |  UAB
1782  Logan Luebbers Palmer     =  -0.41      167  |   -0.03 1523 |   -0.38 1977 |   -5.07 1865 |  Radford
1783  Yaiza Paredes Diaz        =  -0.41      118  |   +0.09 1414 |   -0.50 2086 |   +5.06 1047 |  Southern Ill.
1784  Yahmani McKayle           =  -0.41      287  |   -0.18 1676 |   -0.23 1814 |   -5.02 1860 |  Massachusetts
1785  Asa Wolfram               =  -0.42      147  |   -0.31 1787 |   -0.10 1674 |   +1.48 1327 |  Idaho St.
1786  Aurelie Vanderstraeten    =  -0.42      151  |   -0.65 2126 |   +0.24 1302 |   -2.25 1627 |  Bowling Green
1787  Madilyn Dogs              =  -0.42      210  |   -1.17 2556 |   +0.76  795 |   +1.57 1314 |  NJIT
1788  Emma Najjuma              =  -0.42      133  |   -0.35 1831 |   -0.06 1619 |   +1.15 1353 |  Santa Clara
1789  Tamar Bargal              =  -0.42       87  |   -0.13 1613 |   -0.29 1882 |   -7.78 2054 |  San Jose St.
1790  Elise Hill                =  -0.42      143  |   -1.24 2605 |   +0.83  738 |   +3.99 1135 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Peyton Hoblock            =  -0.42      117  |   -0.88 2343 |   +0.46 1080 |   +0.62 1401 |  Dartmouth
1792  Jada Leonard              =  -0.42      142  |   -0.37 1846 |   -0.05 1609 |   -1.15 1547 |  Youngstown St.
1793  Nina Horvath              =  -0.42      109  |   -0.82 2285 |   +0.40 1141 |   -4.71 1839 |  East Texas A&M
1794  Hannah Coons              =  -0.42      148  |   +0.72  896 |   -1.14 2621 |  -17.54 2604 |  Oral Roberts
1795  Halle Dolliver            =  -0.42      254  |   +0.77  861 |   -1.19 2663 |   -6.79 1995 |  Omaha
1796  Mary Carden               =  -0.42       87  |   -0.34 1816 |   -0.08 1647 |   -2.30 1630 |  Cincinnati
1797  Charia Smith              =  -0.42      291  |   +0.68  932 |   -1.10 2600 |   -1.19 1549 |  Bradley
1798  Carsyn Swaney             =  -0.43      169  |   -0.32 1792 |   -0.11 1679 |   -3.45 1723 |  Middle Tenn.
1799  Kylee Hunt                =  -0.43      243  |   -1.38 2708 |   +0.96  635 |   -2.82 1675 |  ULM
1800  Chanel Ndi                =  -0.43       97  |   -0.08 1577 |   -0.35 1946 |   -8.40 2095 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Joy Madison-Key           =  -0.43      180  |   -0.71 2182 |   +0.28 1257 |   +5.90  986 |  Louisiana Tech
1802  Casey Vyverman            =  -0.43      172  |   -0.97 2411 |   +0.54  992 |   -3.11 1701 |  Western Mich.
1803  Tatum Brown               =  -0.43      174  |   +0.22 1286 |   -0.65 2228 |   -3.44 1722 |  Jacksonville
1804  Emma Lizotte              =  -0.43       76  |   -0.70 2169 |   +0.27 1273 |   -4.83 1846 |  Holy Cross
1805  Dagny Slomack             =  -0.43      151  |   +0.02 1476 |   -0.45 2035 |   +5.94  983 |  UMBC
1806  Cheyanne Kemp             =  -0.43      109  |   -0.21 1701 |   -0.23 1809 |   -3.54 1732 |  Central Ark.
1807  Olivia Smith              =  -0.43      233  |   -0.05 1544 |   -0.39 1984 |   -2.07 1612 |  IU Indy
1808  MG Talle                  =  -0.44      216  |   -0.70 2171 |   +0.27 1275 |   -3.41 1717 |  Dayton
1809  Maayan Cohen              =  -0.44      164  |   +0.05 1443 |   -0.49 2074 |   +1.22 1344 |  Middle Tenn.
1810  Paula Pique               =  -0.44      264  |   -0.30 1772 |   -0.14 1726 |   +0.18 1441 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Quinn Eubank              =  -0.44      288  |   -0.35 1829 |   -0.08 1648 |   -9.54 2173 |  Belmont
1812  Constanza Aravena         =  -0.44      126  |   -0.69 2166 |   +0.26 1285 |   -8.40 2094 |  Valparaiso
1813  Allie Roden               =  -0.44       87  |   +0.09 1409 |   -0.53 2120 |   +5.41 1018 |  Colorado St.
1814  JoJo Nworie               =  -0.44      164  |   -0.25 1734 |   -0.19 1765 |  -11.64 2302 |  Pacific
1815  Sara Lewis                =  -0.44      272  |   +0.27 1236 |   -0.72 2298 |   -1.30 1558 |  George Washington
1816  Larissa Hubbard           =  -0.44       78  |   -0.92 2380 |   +0.47 1072 |  -11.01 2264 |  Lamar University
1817  Layla Gold                =  -0.45      165  |   -0.43 1909 |   -0.02 1571 |  -12.14 2332 |  Oakland
1818  Madison Ohm               =  -0.45      255  |   +0.32 1200 |   -0.77 2353 |   -5.74 1912 |  Marist
1819  Reagan Jackson            =  -0.45      153  |   -0.54 2020 |   +0.09 1459 |   +0.72 1390 |  Cincinnati
1820  Abigail Holtman           =  -0.45      244  |   -0.58 2055 |   +0.13 1417 |   +1.18 1350 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Taylor Barner             =  -0.45      112  |   -0.06 1562 |   -0.39 1982 |   -3.66 1744 |  Providence
1822  Angel Jones               =  -0.45      212  |   -1.24 2600 |   +0.79  762 |   -2.48 1649 |  Hofstra
1823  Denver Carlton            =  -0.45      174  |   -0.23 1711 |   -0.22 1806 |   +1.25 1340 |  William & Mary
1824  Melissa Odom              =  -0.45      110  |   -0.28 1750 |   -0.18 1752 |  +10.08  718 |  Florida St.
1825  Inieye Oruh               =  -0.45      118  |   -1.04 2461 |   +0.59  934 |   -4.93 1854 |  Seton Hall
1826  Karis Finley              =  -0.45      159  |   -0.76 2231 |   +0.30 1235 |   -5.52 1895 |  Drake
1827  Bailey Barnhard           =  -0.46      268  |   -0.14 1637 |   -0.31 1913 |   -1.24 1555 |  San Diego St.
1828  Jada Kennedy              =  -0.46      116  |   +0.96  718 |   -1.42 2777 |   +6.18  972 |  Portland
1829  Payton Dulin              =  -0.46      144  |   -0.16 1647 |   -0.30 1901 |   -8.47 2101 |  Quinnipiac
1830  Miya Giles-Jones          =  -0.47      122  |   +0.06 1430 |   -0.53 2115 |  -12.88 2368 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Ava Gugliuzza             =  -0.47      239  |   +0.11 1378 |   -0.58 2166 |   -5.42 1887 |  SIUE
1832  Sarah Deng                =  -0.47      170  |   -1.12 2512 |   +0.65  885 |   +5.05 1048 |  LMU (CA)
1833  Sydney-James Desroches    =  -0.47      203  |   -0.94 2387 |   +0.47 1076 |   -0.86 1523 |  ETSU
1834  Anna Habra                =  -0.47      183  |   -0.93 2382 |   +0.45 1085 |  -18.18 2630 |  Eastern Mich.
1835  Maria Mejia               =  -0.47      101  |   -0.45 1940 |   -0.02 1574 |  -12.97 2376 |  UC Riverside
1836  Tegan Young               =  -0.48      122  |   -0.14 1633 |   -0.33 1930 |   -3.64 1743 |  UC Davis
1837  Deborah Ogayemi           =  -0.48      169  |   -1.01 2441 |   +0.54  995 |   -2.25 1628 |  Sam Houston
1838  Jermesha Frierson         =  -0.48      227  |   -0.81 2278 |   +0.33 1211 |   -1.19 1550 |  Arkansas St.
1839  Maria Messling            =  -0.48      172  |   +0.14 1354 |   -0.62 2197 |   -3.11 1700 |  Western Ill.
1840  Sini Luukkonen            =  -0.48      211  |   -0.06 1559 |   -0.42 2007 |   -5.90 1931 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Noa Lopez Tallon          =  -0.48      183  |   -0.37 1845 |   -0.12 1698 |   -3.62 1742 |  UAlbany
1842  Kiyoko Proctor            =  -0.49      246  |   -0.57 2050 |   +0.09 1461 |   -5.87 1927 |  SIUE
1843  Vanessa Sepulveda         =  -0.49      149  |   -0.64 2111 |   +0.15 1400 |   -6.98 2005 |  Old Dominion
1844  Kamryn Kitchen            =  -0.49      182  |   +0.71  906 |   -1.20 2667 |   -2.63 1660 |  Coastal Carolina
1845  Alayna Kraus              =  -0.49      167  |   -0.41 1885 |   -0.08 1643 |   -1.41 1566 |  San Diego St.
1846  Alex Newson               =  -0.49      190  |   -0.01 1499 |   -0.49 2070 |   +3.08 1193 |  Rhode Island
1847  Jayda Holiman             =  -0.49       77  |   -0.13 1622 |   -0.36 1956 |  -12.78 2366 |  East Carolina
1848  Sam Wills                 =  -0.49      106  |   -0.18 1664 |   -0.32 1917 |   -4.76 1841 |  Harvard
1849  Sarah Miller              =  -0.49      147  |   -0.97 2409 |   +0.47 1073 |   -1.11 1544 |  UC Irvine
1850  Markayla Holland          =  -0.49      246  |   -0.98 2421 |   +0.49 1051 |   -3.84 1761 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Stephie Salumu            =  -0.50      167  |   -1.00 2430 |   +0.51 1038 |  -14.87 2466 |  Northwestern St.
1852  Sophia LeGoullon          =  -0.50       83  |   -0.63 2106 |   +0.14 1413 |   -2.41 1645 |  William & Mary
1853  Neso Anisiobi             =  -0.50      186  |   +0.14 1347 |   -0.64 2225 |  -11.22 2277 |  Little Rock
1854  Leyocha Marigney          =  -0.50      118  |   -0.83 2297 |   +0.34 1208 |   -5.81 1921 |  Marshall
1855  Kimora Smith              =  -0.50       79  |   -0.63 2098 |   +0.13 1427 |  -10.87 2254 |  South Carolina St.
1856  Kali Fortson              =  -0.51       83  |   -1.84 2910 |   +1.33  422 |   -6.75 1991 |  Bradley
1857  Jaida Mcdonald            =  -0.51      137  |   -1.09 2502 |   +0.58  945 |   -8.28 2084 |  Old Dominion
1858  Kendall Barnes            =  -0.51      110  |   -0.45 1938 |   -0.06 1615 |   -5.50 1893 |  Milwaukee
1859  Madyson Elliott           =  -0.52       95  |   -0.43 1911 |   -0.08 1646 |   -9.55 2174 |  Kennesaw St.
1860  Alex Pirog                =  -0.52      130  |   -0.55 2036 |   +0.04 1515 |   -8.25 2079 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Elizabeth Abiara          =  -0.52      172  |   +0.33 1196 |   -0.84 2413 |   +3.35 1178 |  Sacramento St.
1862  LAKIARA ALEXANDER         =  -0.52      218  |   -0.08 1574 |   -0.44 2026 |   -9.39 2164 |  Tennessee St.
1863  Gracie Gallegos           =  -0.52      243  |   -0.49 1984 |   -0.03 1585 |   +0.31 1428 |  UC Irvine
1864  Sahnya Jah                =  -0.52      155  |   -0.51 2001 |   -0.01 1562 |   -3.07 1698 |  Cincinnati
1865  Jarahle Daniels           =  -0.52      188  |   -0.87 2327 |   +0.35 1183 |   -1.15 1546 |  Bethune-Cookman
1866  Lexi Carlsen              =  -0.52      192  |   +0.65  960 |   -1.17 2649 |   -8.24 2076 |  Drake
1867  MELONEY.THAMES            =  -0.52      165  |   +0.04 1452 |   -0.57 2148 |   +5.84  993 |  Southern Miss.
1868  Micaela Carter            =  -0.53      268  |   +0.50 1065 |   -1.03 2553 |   -8.19 2074 |  Kansas City
1869  Makayla Jackson           =  -0.53      281  |   -0.72 2196 |   +0.19 1351 |   -6.34 1955 |  Detroit Mercy
1870  Ari Turla                 =  -0.53       95  |   +0.13 1355 |   -0.66 2242 |   -8.76 2118 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Maren Schmotzer           =  -0.53      159  |   -0.87 2332 |   +0.34 1189 |  -11.61 2300 |  UNI
1872  Tatiana Collazo           =  -0.53      132  |   -1.24 2601 |   +0.71  840 |   -2.05 1608 |  UTEP
1873  Charlotte Abraham         =  -0.53      228  |   -0.44 1919 |   -0.09 1661 |   -6.53 1969 |  Washington St.
1874  Izzy Pugh                 =  -0.53      208  |   +0.34 1182 |   -0.87 2434 |   -4.64 1830 |  Milwaukee
1875  Elizabeth Lavoie          =  -0.54       94  |   -0.04 1542 |   -0.50 2082 |   -0.71 1512 |  New Hampshire
1876  Ify Nwaobi                =  -0.54      173  |   -0.80 2264 |   +0.26 1281 |   -4.94 1856 |  Liberty
1877  Paula Lopez               =  -0.54      317  |   +0.01 1486 |   -0.55 2133 |   -4.95 1857 |  Detroit Mercy
1878  Laila Abdurraqib          =  -0.54      190  |   +0.49 1076 |   -1.03 2554 |   -7.67 2047 |  New Mexico
1879  Tiani Ellison             =  -0.54      124  |   -0.14 1631 |   -0.40 1993 |   -7.40 2031 |  Central Ark.
1880  Sophia Rampulla           =  -0.54       97  |   +0.21 1290 |   -0.76 2344 |   -5.84 1924 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Erin Sellers              =  -0.55      145  |   -0.18 1669 |   -0.37 1961 |   -4.82 1845 |  Seattle U
1882  Alex Covill               =  -0.55      185  |   -0.65 2122 |   +0.11 1447 |   -7.77 2053 |  Washington St.
1883  Giselle Grant             =  -0.55      154  |   -1.43 2738 |   +0.88  696 |   -4.17 1789 |  Iona
1884  Amiyah Buchanan           =  -0.55      160  |   +0.16 1337 |   -0.71 2292 |  -14.31 2438 |  Southern Ind.
1885  Da’Nae Jefferson          =  -0.56       93  |   -0.43 1912 |   -0.12 1705 |   -9.08 2141 |  Northern Colo.
1886  Kailah Correa             =  -0.56      117  |   -0.70 2172 |   +0.15 1405 |   +2.10 1274 |  Monmouth
1887  Aaryn Battle              =  -0.56      214  |   -1.41 2727 |   +0.85  717 |   -9.08 2140 |  Hampton
1888  Roge'Ne' Hillard          =  -0.56       80  |   -1.00 2428 |   +0.44 1097 |  -12.16 2333 |  ULM
1889  Antil Snoddy              =  -0.56       94  |   -0.45 1934 |   -0.11 1688 |   +1.50 1324 |  Missouri St.
1890  Cloe Vecina               =  -0.56      228  |   +0.03 1463 |   -0.59 2179 |   -1.82 1596 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Ava Markowski             =  -0.56      198  |   -0.35 1825 |   -0.21 1793 |   -7.07 2013 |  Omaha
1892  Keke Butler               =  -0.56      158  |   -1.06 2476 |   +0.50 1044 |   -7.51 2035 |  Fla. Atlantic
1893  Alisha Murray             =  -0.56      155  |   -1.04 2457 |   +0.48 1069 |  -13.42 2396 |  Alabama A&M
1894  Shyla Montgomery          =  -0.56      270  |   -1.15 2540 |   +0.59  937 |   -0.15 1465 |  UAlbany
1895  Justine Mouyokolo         =  -0.57      102  |   +0.20 1304 |   -0.77 2350 |   +3.26 1184 |  New Mexico St.
1896  Charish Thompson          =  -0.57      160  |   -0.72 2200 |   +0.15 1399 |   -3.31 1708 |  Charlotte
1897  Cora Olsen                =  -0.57      147  |   -1.00 2432 |   +0.43 1110 |   -6.38 1959 |  Omaha
1898  Emma Deste                =  -0.57      106  |   -0.74 2218 |   +0.17 1380 |  -16.84 2562 |  North Ala.
1899  Isabella Miljkovic        =  -0.58       82  |   -0.51 2000 |   -0.07 1629 |   -5.31 1877 |  Western Mich.
1900  Britiya Curtis            =  -0.59      295  |   -0.60 2066 |   +0.01 1539 |   -2.77 1672 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Peyton Bradley            =  -0.59      156  |   -0.15 1641 |   -0.44 2024 |   -2.37 1638 |  UAB
1902  Brianna Hill              =  -0.59      102  |   -1.06 2478 |   +0.47 1075 |  -17.47 2598 |  Chicago St.
1903  Jasmine Fearne            =  -0.59      124  |   +0.72  897 |   -1.31 2725 |  -10.97 2263 |  Wright St.
1904  Carrington Jones          =  -0.59      237  |   +0.32 1207 |   -0.91 2459 |  -16.63 2554 |  Southeast Mo. St.
1905  Sophia Pearl              =  -0.59      259  |   +0.66  954 |   -1.25 2694 |   +3.91 1143 |  Furman
1906  Anya George               =  -0.59      189  |   -1.33 2668 |   +0.73  817 |  -19.08 2672 |  Coppin St.
1907  Kearra Jones              =  -0.60      161  |   -0.66 2137 |   +0.07 1484 |   -3.60 1740 |  Howard
1908  Kyaija Stewart            =  -0.60      113  |   -0.52 2005 |   -0.08 1641 |  -14.29 2437 |  Presbyterian
1909  Summer Faleafa            =  -0.60      191  |   -0.71 2191 |   +0.11 1440 |   -1.75 1589 |  ULM
1910  Meghan Murray             =  -0.60      214  |   +0.78  856 |   -1.38 2754 |   +0.40 1418 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Malaya Jones              =  -0.60      289  |   -1.14 2529 |   +0.53  998 |   -2.16 1620 |  Louisiana
1912  Olivia Moore              =  -0.60      171  |   +0.33 1193 |   -0.93 2475 |  -16.89 2565 |  Northern Ariz.
1913  Kate Holmquist            =  -0.61       86  |   -0.78 2242 |   +0.17 1373 |   -8.47 2100 |  Montana
1914  Justus Fitzgerald         =  -0.61      111  |   -0.76 2232 |   +0.15 1398 |   -7.83 2058 |  Hampton
1915  Maria Anais Rodriguez     =  -0.61      167  |   -1.09 2499 |   +0.48 1065 |   +0.41 1417 |  Xavier
1916  Kennedy Lee               =  -0.61      172  |   -1.03 2447 |   +0.42 1115 |   -2.52 1652 |  San Diego St.
1917  Mia Hammonds              =  -0.61      174  |   -0.36 1840 |   -0.25 1835 |   -1.03 1535 |  UTSA
1918  Sophie Sene               =  -0.61      103  |   -0.96 2400 |   +0.35 1182 |   +5.21 1032 |  Colorado St.
1919  Breah Franks              =  -0.61       80  |   -0.66 2132 |   +0.05 1507 |  -12.10 2325 |  Queens (NC)
1920  Noelle Anthon             =  -0.62       82  |   -0.58 2054 |   -0.04 1592 |   +0.43 1414 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Dylan Mogel               =  -0.62       83  |   -0.14 1632 |   -0.48 2057 |   -0.90 1526 |  Seattle U
1922  Madison Davis             =  -0.62      212  |   +0.18 1321 |   -0.79 2372 |   -2.33 1634 |  Western Ill.
1923  Addison Godby             =  -0.62      191  |   -1.36 2696 |   +0.75  809 |  -13.13 2381 |  Stetson
1924  Oralye Kiefer             =  -0.62      183  |   -0.32 1794 |   -0.30 1890 |   -6.36 1957 |  Sacred Heart
1925  Sofia Moschen             =  -0.62       76  |   -0.81 2275 |   +0.19 1355 |  -17.25 2585 |  Stetson
1926  London Harvey             =  -0.62      162  |   -1.46 2763 |   +0.84  724 |   -6.99 2006 |  Longwood
1927  Mia Galbraith             =  -0.62      148  |   -0.08 1575 |   -0.54 2131 |   -8.14 2072 |  Northern Colo.
1928  Brooklyn Vaughn           =  -0.62      234  |   +0.17 1325 |   -0.79 2373 |   -6.16 1947 |  Loyola Chicago
1929  Da'Naya Ross              =  -0.63      249  |   +0.26 1247 |   -0.88 2443 |  -10.79 2246 |  Grambling
1930  Caitlyn Jones             =  -0.63      399  |   +0.52 1050 |   -1.15 2626 |   +4.39 1104 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Chloe Escanillas          =  -0.63      149  |   +0.52 1046 |   -1.15 2633 |   -6.46 1963 |  Marist
1932  Myah Hazelton             =  -0.63      130  |   -1.35 2688 |   +0.72  832 |   +8.26  834 |  Rice
1933  Maia Rhay                 =  -0.64      103  |   -0.24 1729 |   -0.39 1986 |  -11.62 2301 |  Utah Tech
1934  Maria Serrano             =  -0.64      106  |   -0.86 2313 |   +0.22 1324 |  -19.35 2680 |  Evansville
1935  KK Brodie                 =  -0.64      206  |   -0.90 2360 |   +0.26 1283 |  -11.46 2294 |  Belmont
1936  Amany Lopez               =  -0.64      105  |   -0.98 2415 |   +0.34 1206 |  -11.43 2290 |  UNC Asheville
1937  Deborah Orianegbena       =  -0.64      232  |   +0.54 1030 |   -1.18 2655 |   -5.77 1916 |  South Alabama
1938  Maddie Fitzpatrick        =  -0.64      305  |   -0.55 2035 |   -0.09 1659 |   -7.18 2018 |  Maine
1939  Anaya Karriem             =  -0.64      138  |   -0.63 2100 |   -0.02 1570 |  -14.27 2436 |  N.C. A&T
1940  Sa'Mahn Johnson           =  -0.64      185  |   +0.55 1026 |   -1.20 2666 |   -4.80 1844 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Olivia Flynn              =  -0.65      155  |   +0.41 1138 |   -1.05 2570 |   -1.55 1581 |  IU Indy
1942  Alli Carlson              =  -0.65      207  |   -1.85 2914 |   +1.21  479 |   -3.89 1766 |  Western Mich.
1943  Jasmine Nivar             =  -0.65      134  |   -1.16 2550 |   +0.52 1024 |   +7.12  916 |  Florida St.
1944  Makiah Asidanya           =  -0.65      110  |   -0.88 2339 |   +0.23 1314 |   -3.59 1738 |  UC Irvine
1945  Molly Joyce               =  -0.65      260  |   -0.69 2162 |   +0.04 1509 |   +2.87 1211 |  South Dakota
1946  Kayden Clark              =  -0.65      164  |   +0.32 1213 |   -0.97 2499 |  -13.44 2398 |  Le Moyne
1947  Abbie Boutilier           =  -0.65      175  |   -2.02 2947 |   +1.37  393 |  -17.09 2573 |  Eastern Ill.
1948  McKenna Johnson           =  -0.65       89  |   -0.73 2208 |   +0.08 1467 |   -6.68 1984 |  North Dakota St.
1949  Laniah Davis              =  -0.66      114  |   -0.89 2352 |   +0.24 1308 |   -7.29 2024 |  NIU
1950  Anaya Harris              =  -0.66      129  |   -0.13 1614 |   -0.53 2118 |   -5.84 1923 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Nuria Ausaverri           =  -0.66      104  |   +0.21 1297 |   -0.86 2427 |   -0.70 1511 |  Boston College
1952  Sophia Loden              =  -0.66      193  |   +0.07 1424 |   -0.73 2303 |  -15.32 2496 |  Southern Ind.
1953  Mariah Sain               =  -0.66      237  |   -0.13 1620 |   -0.53 2121 |   -3.02 1692 |  Charlotte
1954  Avery Cooper              =  -0.67       83  |   +0.33 1192 |   -1.00 2520 |   -5.34 1879 |  Creighton
1955  Zoey Rixter               =  -0.67      164  |   -1.21 2583 |   +0.54  996 |  -10.32 2211 |  Hampton
1956  MD Ntambue                =  -0.67      271  |   -0.64 2112 |   -0.04 1591 |   -6.67 1982 |  Loyola Chicago
1957  Abby Duchscherer          =  -0.68       80  |   -0.05 1546 |   -0.63 2210 |  -11.65 2303 |  North Dakota
1958  Zaviyana Madison          =  -0.68      174  |   -0.91 2370 |   +0.23 1313 |   -8.81 2120 |  UIW
1959  Nya Burns                 =  -0.68      186  |   -0.73 2203 |   +0.05 1503 |   -1.27 1556 |  UAB
1960  Isobel Bunyan             =  -0.68       85  |   -1.15 2537 |   +0.47 1077 |   -9.02 2137 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Taylor Spencer            =  -0.69       77  |   -0.09 1586 |   -0.60 2184 |   -5.43 1888 |  Sam Houston
1962  Jocelyne Grier            =  -0.69      348  |   -0.49 1990 |   -0.19 1768 |   -0.16 1467 |  Boston College
1963  Alma Rashelbach           =  -0.69      107  |   -1.33 2674 |   +0.65  888 |  -23.17 2797 |  Northern Ky.
1964  Nia Coleman               =  -0.69      253  |   +0.27 1239 |   -0.95 2491 |  -11.89 2319 |  West Florida
1965  Rita Gomes                =  -0.69      102  |   -0.06 1560 |   -0.63 2206 |   -8.55 2105 |  Milwaukee
1966  Aisha Dabo                =  -0.69      116  |   -0.57 2046 |   -0.12 1693 |   -4.85 1850 |  Drexel
1967  Payton Rechlicz           =  -0.69      322  |   -0.07 1570 |   -0.62 2202 |   -4.36 1805 |  Milwaukee
1968  Helen Holley              =  -0.69      146  |   -0.13 1616 |   -0.56 2146 |  -13.35 2392 |  Ball St.
1969  Jaeda Wilson              =  -0.69      175  |   +0.01 1483 |   -0.71 2290 |   -4.24 1796 |  George Washington
1970  Ineivi Plata              =  -0.69      209  |   -0.41 1890 |   -0.28 1874 |  -17.74 2614 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Kaylin Jackson            =  -0.70      132  |   -1.48 2769 |   +0.78  765 |   +4.00 1134 |  SMU
1972  Jamiria Jones             =  -0.70      181  |   -0.75 2220 |   +0.05 1501 |   -4.64 1831 |  Ga. Southern
1973  Gabby Scott               =  -0.70       90  |   +0.55 1024 |   -1.25 2696 |   -1.38 1565 |  UMBC
1974  Nora Arozena              =  -0.70       77  |   -1.40 2718 |   +0.70  846 |   -5.61 1901 |  Boston College
1975  Elyse MacDonough          =  -0.70      189  |   -0.49 1989 |   -0.21 1790 |   -0.65 1507 |  St. Bonaventure
1976  A'Maya Holton             =  -0.70      199  |   -0.50 1991 |   -0.21 1785 |   -9.77 2181 |  UIW
1977  Lilli Barnes              =  -0.71      262  |   +0.45 1109 |   -1.16 2640 |   -9.62 2176 |  Ball St.
1978  N'na Konate               =  -0.71      117  |   -0.24 1722 |   -0.47 2054 |   -4.57 1827 |  George Washington
1979  Taylor Ross               =  -0.71      121  |   +0.49 1075 |   -1.20 2674 |   -3.52 1731 |  UTSA
1980  Ellery Minch              =  -0.71       82  |   -0.20 1697 |   -0.51 2095 |   -8.28 2083 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Colleena Bryant           =  -0.71      125  |   +0.86  790 |   -1.57 2844 |   -7.37 2030 |  Detroit Mercy
1982  Mildred Dibua             =  -0.71      202  |   -0.58 2059 |   -0.13 1715 |   -6.55 1971 |  East Carolina
1983  Cristina Sánchez Cerqueir =  -0.71      209  |   -1.34 2683 |   +0.63  906 |  -11.46 2295 |  San Jose St.
1984  Ella Kreuzer              =  -0.71      209  |   +0.06 1439 |   -0.77 2348 |   -3.78 1757 |  Bucknell
1985  Kasey Bretones            =  -0.71      228  |   +0.39 1154 |   -1.10 2594 |   -6.11 1942 |  Marist
1986  Amor Harris               =  -0.71      139  |   -0.28 1751 |   -0.44 2022 |   -3.74 1751 |  George Washington
1987  Destiny Macharia          =  -0.72       95  |   -0.25 1735 |   -0.46 2046 |  +12.07  636 |  Butler
1988  Jada Mills                =  -0.72      127  |   -0.91 2373 |   +0.19 1352 |  -17.91 2621 |  Saint Peter's
1989  Mackenzie Blackford       =  -0.73      259  |   -0.55 2027 |   -0.18 1755 |   -1.53 1577 |  Robert Morris
1990  Zy Thompson               =  -0.73       92  |   -0.35 1830 |   -0.37 1966 |   -5.42 1886 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Audrey Shields            =  -0.73      136  |   -0.48 1966 |   -0.26 1841 |   -5.08 1866 |  Providence
1992  Deena Holmes              =  -0.74       76  |   -0.21 1702 |   -0.53 2114 |  -25.17 2870 |  Southeastern La.
1993  Cameron McNamara          =  -0.74      199  |   -0.64 2109 |   -0.10 1672 |   +2.92 1207 |  Bryant
1994  Tia Bryant                =  -0.74       83  |   -0.03 1531 |   -0.71 2288 |  -17.77 2616 |  Gardner-Webb
1995  Angela Le Faou            =  -0.74      156  |   -0.04 1540 |   -0.70 2279 |   -8.43 2098 |  Loyola Chicago
1996  Mikayla Johnson           =  -0.74      105  |   -0.48 1972 |   -0.26 1847 |   +4.56 1091 |  UCF
1997  Colleen Phiri             =  -0.74      226  |   -0.80 2266 |   +0.06 1495 |   -5.58 1899 |  Holy Cross
1998  Jada Cook                 =  -0.74      129  |   +0.11 1390 |   -0.85 2423 |   +0.04 1454 |  Stony Brook
1999  Aubrey Cook               =  -0.75       92  |   -1.09 2500 |   +0.34 1191 |  -14.44 2445 |  Utah Tech
2000  Sira Diarra               =  -0.75       92  |   -0.98 2422 |   +0.24 1309 |   -2.82 1676 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Esther Kursite            =  -0.75      149  |   -0.80 2267 |   +0.05 1500 |   -5.82 1922 |  South Alabama
2002  Danielle Cameron          =  -0.75      249  |   -0.22 1704 |   -0.53 2117 |   -1.04 1538 |  Youngstown St.
2003  Anilys Rolon              =  -0.75      172  |   -0.67 2141 |   -0.08 1642 |   -5.70 1909 |  Col. of Charleston
2004  Kylie Marshall            =  -0.75      142  |   -0.99 2426 |   +0.24 1297 |   +5.11 1039 |  Southern Miss.
2005  Sophi Hutchison           =  -0.75       90  |   -1.16 2547 |   +0.40 1138 |   -9.08 2139 |  La Salle
2006  Alexis Riggs              =  -0.76      129  |   -0.53 2014 |   -0.22 1805 |   -2.65 1664 |  VCU
2007  Indya Davis               =  -0.76      188  |   -1.08 2496 |   +0.32 1224 |  -23.67 2810 |  Central Mich.
2008  Kelsey Langston           =  -0.76      202  |   -1.28 2630 |   +0.52 1025 |   -9.72 2179 |  Cornell
2009  Skyla Tuthill             =  -0.76      241  |   -0.44 1922 |   -0.32 1922 |   -7.09 2014 |  Fla. Atlantic
2010  Hannah Moss               =  -0.76      147  |   +0.06 1426 |   -0.83 2403 |   +3.28 1181 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alanna Neale              =  -0.77      291  |   -0.03 1530 |   -0.73 2312 |   -2.38 1641 |  Seattle U
2012  Lexi Sepulveda            =  -0.77      166  |   -0.47 1960 |   -0.29 1886 |  -14.57 2452 |  Southern Ind.
2013  Zeynep Ozel               =  -0.77      226  |   -0.68 2148 |   -0.09 1653 |   -0.42 1488 |  Dartmouth
2014  Lucia Moreno              =  -0.77       95  |   -0.87 2329 |   +0.10 1451 |  -15.91 2521 |  UC Riverside
2015  Kayla Cleaveland          =  -0.77      260  |   -0.65 2120 |   -0.13 1707 |   -4.13 1784 |  Ga. Southern
2016  Aniya Hubbard             =  -0.77      253  |   -0.29 1762 |   -0.48 2065 |   -9.26 2155 |  Troy
2017  Carla Ramirez             =  -0.78      281  |   -0.69 2155 |   -0.09 1655 |   -8.24 2077 |  New Haven
2018  Sofia Vitucci             =  -0.78      228  |   +0.63  976 |   -1.41 2766 |   -5.05 1863 |  Canisius
2019  Gabriella Morales         =  -0.78      114  |   -0.57 2044 |   -0.21 1791 |  -10.82 2249 |  Jacksonville St.
2020  Briana Rivera             =  -0.78      220  |   -0.81 2279 |   +0.03 1526 |  -12.31 2337 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Amy Kurkowski             =  -0.79      204  |   -0.81 2274 |   +0.02 1534 |   -9.05 2138 |  North Ala.
2022  Danielle Bennett          =  -0.79      126  |   -0.50 1995 |   -0.28 1869 |   -4.22 1795 |  Nicholls
2023  SAMIAH.PUCKETT            =  -0.79       99  |   -0.45 1935 |   -0.34 1934 |  -10.69 2238 |  South Carolina St.
2024  Bailey Breen              =  -0.79      110  |   -0.64 2118 |   -0.15 1729 |  -15.13 2490 |  Maine
2025  Kali Barrett              =  -0.79       78  |   -1.32 2656 |   +0.53 1011 |   -1.32 1561 |  Cincinnati
2026  Jenna Cook                =  -0.79       82  |   -0.48 1977 |   -0.31 1911 |  -14.23 2434 |  Central Ark.
2027  Jessie Joaquim            =  -0.79      205  |   -1.10 2507 |   +0.31 1228 |  -12.94 2374 |  Akron
2028  Julia Hall                =  -0.79      202  |   +0.40 1146 |   -1.19 2658 |   -3.38 1712 |  IU Indy
2029  Jailah Pelly              =  -0.79      246  |   +0.19 1312 |   -0.98 2508 |  -17.43 2595 |  Ark.-Pine Bluff
2030  Ava Marr                  =  -0.79      188  |   -0.16 1650 |   -0.63 2209 |   +5.45 1014 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Genevive Wedemeyer        =  -0.79      169  |   -0.57 2048 |   -0.22 1799 |   +1.86 1299 |  Bryant
2032  Belle Bramer              =  -0.79       79  |   -0.35 1826 |   -0.44 2027 |  -10.67 2237 |  Lehigh
2033  Skylar Durley             =  -0.79      147  |   -0.18 1677 |   -0.61 2194 |  -12.58 2351 |  Penn St.
2034  Cam Ward                  =  -0.80      170  |   +0.53 1039 |   -1.33 2734 |  -10.05 2196 |  Jacksonville St.
2035  Jasmine Mckay             =  -0.80      198  |   -0.87 2325 |   +0.07 1480 |  -11.29 2283 |  New Haven
2036  Dani Guedet               =  -0.80      168  |   +0.44 1120 |   -1.24 2690 |  -10.45 2224 |  Valparaiso
2037  Dylan Philip              =  -0.80       95  |   -1.10 2506 |   +0.30 1239 |  -11.92 2321 |  Montana St.
2038  Lea Bartelme              =  -0.80      170  |   -0.40 1875 |   -0.41 1999 |   +3.77 1154 |  Maryland
2039  Ashlynn Chlarson          =  -0.80      118  |   -0.30 1776 |   -0.50 2091 |   -2.53 1653 |  Grand Canyon
2040  Catherine Gilwee          =  -0.81      286  |   +1.29  548 |   -2.10 2971 |   -2.39 1642 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Isa Grant                 =  -0.81      109  |   +0.61  987 |   -1.42 2773 |   -9.21 2150 |  Navy
2042  Audreonia Benson          =  -0.81      143  |   -1.81 2894 |   +1.01  606 |   -4.57 1828 |  Arkansas St.
2043  Jana Falsdottir           =  -0.81      218  |   -0.05 1553 |   -0.76 2341 |   -6.43 1961 |  Cal St. Fullerton
2044  Tracey Bershers           =  -0.81      139  |   -0.48 1975 |   -0.33 1929 |  -10.49 2227 |  Kennesaw St.
2045  Jenna Twedt               =  -0.81      164  |   +0.34 1181 |   -1.16 2635 |  -16.57 2552 |  UNI
2046  Aina Grane Torres         =  -0.81      177  |   -1.17 2553 |   +0.35 1177 |   -8.75 2117 |  Boston U.
2047  Sophia Dignadice          =  -0.82       91  |   +0.40 1142 |   -1.22 2681 |  -12.30 2336 |  CSUN
2048  Averie Harding            =  -0.82      142  |   -0.42 1900 |   -0.40 1991 |   -0.37 1482 |  New Hampshire
2049  Amiyah Donaldson          =  -0.82      114  |   -1.45 2753 |   +0.63  900 |   -8.89 2127 |  Hampton
2050  Justine Henry             =  -0.82      282  |   +0.73  885 |   -1.55 2838 |   -6.76 1993 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Nalyce Dudley             =  -0.82      227  |   -1.46 2764 |   +0.65  890 |   -8.83 2122 |  Sacred Heart
2052  Mahaila Harrison          =  -0.82      214  |   +0.49 1073 |   -1.31 2726 |  -10.92 2259 |  Nevada
2053  Jayla Williams            =  -0.82      121  |   -1.13 2521 |   +0.31 1232 |   -6.03 1937 |  Creighton
2054  Denver Anderson           =  -0.82      160  |   -1.46 2757 |   +0.63  904 |   -4.25 1797 |  Southern Utah
2055  Mia Gaines                =  -0.82       81  |   -0.90 2364 |   +0.08 1471 |   -4.72 1840 |  Southern Ill.
2056  Destinee Salgado          =  -0.83       90  |   -0.04 1538 |   -0.78 2367 |   -5.80 1919 |  Charlotte
2057  Marley Long               =  -0.83      134  |   -0.29 1767 |   -0.53 2123 |   -3.02 1693 |  William & Mary
2058  Lili Harrison             =  -0.83       80  |   -1.11 2509 |   +0.28 1260 |   -9.50 2170 |  Wichita St.
2059  Takeira Ramey             =  -0.83      123  |   -1.07 2481 |   +0.24 1310 |   -3.68 1747 |  Loyola Maryland
2060  Kayanna Cox               =  -0.83      197  |   -0.24 1728 |   -0.59 2177 |   -8.27 2081 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Kiara Croskey             =  -0.83      160  |   -1.57 2814 |   +0.74  813 |   +1.79 1301 |  Austin Peay
2062  Erica Carr                =  -0.84      157  |   -0.13 1621 |   -0.70 2285 |  -16.14 2536 |  Northwestern St.
2063  Taylor Derkack            =  -0.84      117  |   -0.09 1584 |   -0.75 2337 |   -8.51 2104 |  Massachusetts
2064  Otaifo Esenabhalu         =  -0.84      183  |   -0.81 2282 |   -0.03 1581 |   +1.60 1311 |  North Texas
2065  Rose Azmoudeh             =  -0.84      231  |   -0.36 1839 |   -0.48 2064 |   -8.30 2086 |  Boston U.
2066  Kelyn Johnson             =  -0.84       90  |   -0.83 2292 |   -0.01 1567 |  -18.58 2649 |  Evansville
2067  Lexi Blue                 =  -0.84      230  |   +0.02 1470 |   -0.87 2430 |   +0.35 1425 |  Northwestern
2068  Meghan Gentile            =  -0.85      206  |   +0.67  938 |   -1.52 2814 |   -1.33 1563 |  West Ga.
2069  Carly Sweazie             =  -0.85      100  |   -0.80 2261 |   -0.05 1604 |   -3.55 1733 |  NJIT
2070  Nia Chima                 =  -0.85      203  |   -0.75 2224 |   -0.10 1664 |   +1.87 1298 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Emilie Beggs              =  -0.85       99  |   +0.49 1083 |   -1.33 2736 |   +0.41 1415 |  San Francisco
2072  Haya Abdel Aal            =  -0.85       92  |   -0.73 2210 |   -0.12 1696 |  -22.27 2765 |  Bellarmine
2073  Rory Conboy               =  -0.86       86  |   -0.41 1891 |   -0.44 2028 |  -10.70 2240 |  SIUE
2074  Chloe Parker              =  -0.86       92  |   -0.40 1880 |   -0.46 2038 |   -5.67 1906 |  Air Force
2075  Dora Kastl                =  -0.86      119  |   +0.04 1454 |   -0.90 2451 |   -5.02 1861 |  Yale
2076  Mari Milton               =  -0.86      282  |   -1.04 2452 |   +0.18 1369 |   -4.53 1821 |  Wichita St.
2077  Janyah Bohanon            =  -0.86      259  |   -0.16 1649 |   -0.70 2282 |  -16.47 2547 |  Eastern Ill.
2078  Nora Ezike                =  -0.87      278  |   +0.13 1359 |   -1.00 2517 |   -6.65 1979 |  Stanford
2079  Tiana Thompson            =  -0.87      214  |   -0.09 1585 |   -0.78 2364 |   -7.53 2036 |  La Salle
2080  Damara Allen              =  -0.88      159  |   -0.78 2240 |   -0.10 1668 |   -3.33 1709 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Zia-Daye Anderson         =  -0.88      227  |   +0.75  879 |   -1.63 2865 |   -0.71 1513 |  Boise St.
2082  Olivia Stephens           =  -0.88       83  |   -0.09 1591 |   -0.79 2369 |   -8.08 2070 |  Utah Valley
2083  Shariah Baynes            =  -0.89      179  |   -0.68 2146 |   -0.21 1786 |   +0.95 1370 |  UMBC
2084  Na-kyah Williams          =  -0.89      168  |   -1.32 2658 |   +0.43 1109 |  -10.39 2216 |  Central Conn. St.
2085  Kira-May Filemu           =  -0.89      216  |   -0.58 2057 |   -0.31 1909 |   -6.71 1986 |  CSUN
2086  Mame Kane                 =  -0.89      127  |   -1.16 2545 |   +0.27 1277 |  -29.77 2959 |  Texas Southern
2087  Meegan Fahy               =  -0.89      197  |   -0.47 1956 |   -0.43 2012 |   -4.47 1815 |  Purdue Fort Wayne
2088  Ayianna Johnson           =  -0.89      132  |   -0.39 1872 |   -0.50 2089 |   +5.31 1022 |  Arkansas
2089  Brooklyn Fely             =  -0.89      209  |   -0.26 1742 |   -0.63 2218 |   -2.83 1677 |  Southern Utah
2090  Nicole Melious            =  -0.89      355  |   +0.64  971 |   -1.54 2829 |   -0.31 1478 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jessica Wangolo           =  -0.89      104  |   -0.34 1818 |   -0.55 2138 |  -15.92 2522 |  Le Moyne
2092  Emma Bryant               =  -0.90      118  |   -2.04 2952 |   +1.14  515 |   -4.59 1829 |  Idaho St.
2093  Jayci Allen               =  -0.90      222  |   +0.92  748 |   -1.82 2909 |   +1.62 1309 |  Indiana St.
2094  Savannah McGowan          =  -0.90       93  |   -0.59 2065 |   -0.31 1903 |   -7.01 2009 |  St. Thomas (MN)
2095  Elyse Mitchell            =  -0.90      137  |   -1.44 2743 |   +0.53  997 |  -14.55 2451 |  CSU Bakersfield
2096  Sierra Carson             =  -0.90      169  |   -1.29 2638 |   +0.39 1151 |   -1.37 1564 |  Dartmouth
2097  Caydence Hadley           =  -0.91      301  |   +0.45 1112 |   -1.36 2746 |   -0.83 1521 |  Siena
2098  Ella Corry                =  -0.91      272  |   +0.43 1125 |   -1.34 2739 |   -5.61 1902 |  Buffalo
2099  Jaety Mandaquit           =  -0.91      106  |   -0.71 2176 |   -0.21 1783 |   +0.12 1450 |  Sacramento St.
2100  Kylie Morris              =  -0.92      135  |   -0.66 2136 |   -0.25 1839 |  -11.32 2286 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Maeva Fotsa               =  -0.92       99  |   -0.10 1593 |   -0.82 2393 |   -7.29 2025 |  Robert Morris
2102  Leila Nunez               =  -0.92      271  |   -0.57 2052 |   -0.34 1941 |  -10.88 2255 |  LIU
2103  Nadia Bernard             =  -0.92      155  |   -0.80 2263 |   -0.12 1700 |   -7.76 2052 |  CSUN
2104  Jadyn Fife                =  -0.92      172  |   -0.57 2047 |   -0.35 1943 |   -6.15 1946 |  East Texas A&M
2105  Atreonia Garner           =  -0.92       93  |   -1.06 2479 |   +0.15 1406 |  -16.14 2535 |  Little Rock
2106  Victoria Rivera           =  -0.92      209  |   -1.05 2469 |   +0.13 1416 |  -11.27 2280 |  Pacific
2107  Dylan Tse                 =  -0.92       82  |   -1.50 2777 |   +0.58  952 |  -15.05 2486 |  UC Riverside
2108  Savanna Jones             =  -0.92      103  |   -0.81 2273 |   -0.12 1692 |   -2.81 1674 |  Seton Hall
2109  Riley Milausnic           =  -0.93       99  |   -1.10 2505 |   +0.17 1372 |  -14.45 2447 |  UNC Asheville
2110  Kadidia Toure             =  -0.93       80  |   +0.08 1416 |   -1.01 2530 |   -1.55 1582 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  MORGAN.COCHRAN            =  -0.93      110  |   -1.78 2884 |   +0.85  715 |   -7.19 2020 |  South Carolina St.
2112  Jade Crook                =  -0.93      154  |   -0.44 1916 |   -0.49 2079 |   +5.89  988 |  Colorado
2113  Maxine Sutisna            =  -0.93       91  |   +0.10 1398 |   -1.03 2556 |   -8.39 2091 |  Cal St. Fullerton
2114  Gwendlyn McGrew           =  -0.94      227  |   -0.28 1754 |   -0.65 2234 |   -8.90 2128 |  UIW
2115  Kaiya Rain Tucker         =  -0.94      302  |   -0.88 2342 |   -0.06 1613 |   -1.53 1576 |  Siena
2116  Helena Keane              =  -0.94      118  |   -0.71 2185 |   -0.23 1810 |   -4.22 1793 |  Yale
2117  Christina Liggio          =  -0.94      135  |   -0.73 2205 |   -0.21 1789 |   -6.70 1985 |  Navy
2118  Viktoria Ranisavljevic    =  -0.94      155  |   -0.78 2247 |   -0.16 1739 |   -3.92 1769 |  UAB
2119  Kaylen Reed               =  -0.94      258  |   -0.04 1533 |   -0.91 2454 |   -3.92 1771 |  Western Ill.
2120  Kinley Paterson           =  -0.94      106  |   -0.37 1844 |   -0.58 2164 |   -6.57 1973 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Mirembe Twehamye Montanan =  -0.95      211  |   +0.36 1169 |   -1.30 2721 |  -17.77 2615 |  Utah St.
2122  Drew Alexander            =  -0.95       78  |   -0.55 2029 |   -0.40 1995 |  -22.11 2763 |  N.C. A&T
2123  Faith Walker              =  -0.95      163  |   +0.11 1388 |   -1.06 2578 |  -10.27 2207 |  Ball St.
2124  Bailey Tabeling           =  -0.96      186  |   -0.37 1848 |   -0.59 2178 |   -6.76 1992 |  Ohio
2125  Mia Davis                 =  -0.96      243  |   -0.18 1672 |   -0.78 2362 |   -6.74 1989 |  Old Dominion
2126  Lucia Navarro             =  -0.96      111  |   -0.91 2371 |   -0.05 1602 |  -15.68 2507 |  Tarleton St.
2127  Maja Rohkohl              =  -0.96       82  |   -0.50 1992 |   -0.46 2047 |   -3.43 1718 |  Duquesne
2128  Aminata Sowe              =  -0.96      250  |   -0.64 2115 |   -0.32 1921 |   -3.29 1706 |  Louisiana
2129  Ny'Keria Flowers          =  -0.96      103  |   +0.06 1438 |   -1.02 2543 |  -14.89 2471 |  Alabama St.
2130  Fernanda Ovalle           =  -0.97      211  |   -0.68 2149 |   -0.29 1878 |  -18.97 2669 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Bailey Hape               =  -0.97      100  |   -0.72 2199 |   -0.24 1830 |  -17.51 2603 |  Samford
2132  Eva DeChent               =  -0.97      258  |   -0.76 2229 |   -0.21 1788 |   -2.70 1668 |  San Diego St.
2133  Claire Gregwer            =  -0.97      291  |   -0.32 1796 |   -0.64 2226 |   -4.10 1783 |  Purdue Fort Wayne
2134  Olivia Owens              =  -0.97      177  |   +0.13 1358 |   -1.10 2598 |   -4.09 1781 |  San Diego
2135  Mia Gestosani             =  -0.97      284  |   -1.63 2842 |   +0.66  874 |   +2.14 1272 |  NJIT
2136  Amijah Price              =  -0.97      188  |   -0.18 1679 |   -0.79 2370 |   -3.50 1727 |  Louisiana
2137  Callie Levin              =  -0.97      248  |   +0.76  868 |   -1.73 2891 |  -12.75 2361 |  UNI
2138  Lena Walz                 =  -0.97      215  |   -0.80 2260 |   -0.18 1754 |   -9.77 2183 |  Mercyhurst
2139  LaReesha Cawthorn         =  -0.98      169  |   +0.07 1423 |   -1.05 2565 |  -12.12 2327 |  Tennessee Tech
2140  Teyahna Bond              =  -0.98      155  |   +0.02 1480 |   -0.99 2516 |  -12.45 2345 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Mylee Stiefel             =  -0.98      102  |   -1.40 2721 |   +0.42 1116 |   -9.24 2153 |  Western Ill.
2142  Ada Anamekwe              =  -0.98      229  |   -1.01 2437 |   +0.03 1528 |   -0.52 1497 |  Mercer
2143  Olivia Kulyk              =  -0.98      134  |   -1.07 2485 |   +0.09 1458 |  -11.32 2287 |  Fordham
2144  Zyriah Price              =  -0.98      137  |   -0.42 1897 |   -0.57 2149 |   -8.83 2123 |  Hawaii
2145  Milly Sharp               =  -0.98      111  |   -0.04 1535 |   -0.95 2488 |   -1.10 1540 |  Boise St.
2146  Laura Molnárová           =  -0.98      111  |   +0.33 1187 |   -1.32 2727 |  -19.75 2697 |  LIU
2147  Taler Thornton            =  -0.98      174  |   -0.25 1732 |   -0.73 2315 |  -12.78 2365 |  Jackson St.
2148  Hayden Kaut               =  -0.98      101  |   +0.24 1261 |   -1.22 2682 |   -9.10 2143 |  Montana
2149  Katie Fox                 =  -0.99       91  |   -0.95 2391 |   -0.04 1593 |   -9.00 2135 |  SFA
2150  Madeline Gibbs            =  -0.99      119  |   +0.73  891 |   -1.72 2885 |   -5.05 1862 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Tuana Coskun              =  -0.99      223  |   -0.82 2287 |   -0.17 1745 |   -7.15 2016 |  East Carolina
2152  Tylissa Henderson         =  -0.99      165  |   +0.14 1352 |   -1.13 2616 |  -11.45 2291 |  Grambling
2153  Juju Leroux               =  -0.99      219  |   -0.91 2368 |   -0.08 1649 |   -8.08 2069 |  Fla. Atlantic
2154  Akilah Shelton            =  -0.99      182  |   -1.41 2726 |   +0.41 1124 |   -5.06 1864 |  Bethune-Cookman
2155  Christa Ramos             =  -0.99       85  |   -0.55 2037 |   -0.44 2025 |  -16.03 2530 |  Central Conn. St.
2156  Lydia Cajuste             =  -0.99      121  |   -0.25 1737 |   -0.74 2324 |   -7.63 2045 |  SFA
2157  Madisyn Moore-Nicholson   =  -0.99      135  |   -0.54 2021 |   -0.45 2036 |  -10.86 2253 |  American
2158  Hannah Griffin            =  -0.99      250  |   +0.47 1097 |   -1.46 2792 |   -6.41 1960 |  Holy Cross
2159  Jasmine Matthews          =  -1.00      187  |   +0.03 1466 |   -1.02 2547 |   -4.43 1812 |  Nicholls
2160  Karsyn Norman             =  -1.00      301  |   +0.14 1350 |   -1.14 2620 |  -12.26 2335 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Kendall Eddy              =  -1.00      245  |   -0.45 1933 |   -0.55 2136 |   -6.13 1944 |  Holy Cross
2162  Camille Wiley             =  -1.00      118  |   -1.21 2584 |   +0.21 1338 |  -24.22 2837 |  LIU
2163  Stephany Goncalves        =  -1.00      161  |   -0.91 2374 |   -0.09 1656 |  -12.89 2371 |  Tarleton St.
2164  Jizelle James             =  -1.00      122  |   -1.66 2850 |   +0.65  882 |  -11.47 2297 |  Norfolk St.
2165  Ari Mercado               =  -1.01       96  |   -1.32 2659 |   +0.31 1230 |   -5.20 1871 |  William & Mary
2166  Mikaylah Manley           =  -1.01       99  |   -0.71 2184 |   -0.30 1888 |   -8.20 2075 |  Louisiana
2167  Elise Horne               =  -1.01       86  |   +0.14 1348 |   -1.15 2632 |  -16.32 2542 |  UTRGV
2168  Madison Hall              =  -1.01       90  |   +0.10 1404 |   -1.11 2602 |   -9.30 2158 |  Vermont
2169  Keira Hudson              =  -1.01      159  |   -1.28 2634 |   +0.27 1266 |   -6.04 1939 |  USC Upstate
2170  Samari Bankhead           =  -1.02      183  |   +0.51 1054 |   -1.53 2823 |   -7.71 2048 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Sravya Janapati           =  -1.02      154  |   -0.32 1797 |   -0.69 2274 |   -7.36 2028 |  Brown
2172  Madison Ayers             =  -1.02      215  |   +0.12 1374 |   -1.14 2618 |  -16.78 2559 |  Southeast Mo. St.
2173  Autumn Simon              =  -1.02      115  |   -1.21 2580 |   +0.19 1359 |  -22.68 2781 |  Delaware St.
2174  Genesis Harris            =  -1.03      142  |   -1.50 2776 |   +0.47 1078 |  -13.38 2394 |  Tennessee St.
2175  Nal'La Bennett            =  -1.03      225  |   -1.80 2889 |   +0.77  786 |   -8.04 2066 |  Longwood
2176  Ruth Banjoko              =  -1.05      171  |   +0.10 1399 |   -1.15 2625 |  -20.42 2726 |  Ark.-Pine Bluff
2177  Tyja Beans                =  -1.05      115  |   -0.18 1667 |   -0.87 2433 |  -10.55 2230 |  Col. of Charleston
2178  Tayla Barros              =  -1.05      181  |   -1.05 2471 |   +0.00 1546 |  -10.26 2206 |  Troy
2179  Arynn Finley              =  -1.05      173  |   -1.57 2817 |   +0.52 1020 |   -6.10 1941 |  Arizona
2180  Mimi Moon                 =  -1.06       91  |   -0.56 2041 |   -0.50 2084 |  -10.50 2228 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Addison Rhodes            =  -1.06      154  |   -0.53 2015 |   -0.52 2106 |   -2.96 1685 |  Fairfield
2182  Paulina Reichenauer       =  -1.06       78  |   -0.51 2003 |   -0.54 2130 |  -16.79 2561 |  Queens (NC)
2183  Achol Agok                =  -1.06      244  |   -1.49 2773 |   +0.43 1111 |   +0.57 1403 |  UMass Lowell
2184  Emma Kirby                =  -1.06      198  |   -1.30 2643 |   +0.23 1312 |   -8.40 2096 |  Sacred Heart
2185  Elauni Bennett            =  -1.06      211  |   -0.33 1805 |   -0.73 2313 |  -10.45 2225 |  Kansas City
2186  Maraja Pass               =  -1.07      150  |   -0.54 2025 |   -0.52 2104 |  -15.80 2515 |  N.C. A&T
2187  Jacei Denley              =  -1.07      191  |   -0.95 2393 |   -0.12 1702 |  -15.30 2495 |  Lamar University
2188  Elizabeth Archer          =  -1.07      106  |   +0.23 1278 |   -1.30 2719 |  -14.10 2427 |  American
2189  Sara Barhoum              =  -1.07      206  |   -0.37 1847 |   -0.71 2289 |  -15.33 2497 |  Portland St.
2190  Cristina Osazuwa          =  -1.08      126  |   -0.71 2188 |   -0.36 1959 |   -0.32 1479 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Amelia Hobson             =  -1.08      192  |   +0.57 1016 |   -1.64 2871 |   -8.10 2071 |  FGCU
2192  Madison Williams          =  -1.08      147  |   -0.02 1515 |   -1.07 2579 |  -10.54 2229 |  UIW
2193  Kamryn Corporan           =  -1.08      205  |   -0.25 1736 |   -0.83 2405 |   -9.21 2151 |  Jacksonville St.
2194  Yves Cox                  =  -1.09      123  |   -0.48 1967 |   -0.61 2193 |  -15.94 2524 |  N.C. A&T
2195  Alena Cofield             =  -1.09      115  |   -0.71 2183 |   -0.38 1975 |   -9.36 2162 |  Rider
2196  Tasha Chudy               =  -1.09      152  |   +0.12 1366 |   -1.21 2679 |  -11.24 2278 |  Lafayette
2197  Mya Zaccagnini            =  -1.09      119  |   +0.81  831 |   -1.90 2931 |  -14.85 2465 |  Iona
2198  Leah Middleton            =  -1.10      277  |   +0.27 1240 |   -1.36 2747 |   -4.85 1849 |  NIU
2199  Mallory McQuietor         =  -1.10      167  |   -0.68 2154 |   -0.42 2003 |  -16.63 2555 |  Denver
2200  Anna McCarn               =  -1.10      129  |   -1.23 2594 |   +0.12 1431 |  -16.33 2543 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Nikola Zdenkova           =  -1.11       91  |   -0.48 1970 |   -0.63 2215 |  -19.80 2698 |  Saint Peter's
2202  Sa'lah Hemingway          =  -1.11      158  |   -0.22 1708 |   -0.89 2444 |   -5.29 1875 |  Howard
2203  Aliya McIver              =  -1.11      215  |   -1.27 2623 |   +0.16 1388 |   -6.78 1994 |  Rider
2204  Skyler Walker             =  -1.11      131  |   -1.46 2755 |   +0.34 1195 |  -16.85 2564 |  Stonehill
2205  Rissi Smith               =  -1.12       97  |   -0.14 1625 |   -0.98 2506 |  -19.52 2687 |  Stonehill
2206  Trinity Vance             =  -1.12      270  |   +0.34 1186 |   -1.46 2789 |   -6.34 1954 |  Old Dominion
2207  Hailey Smith              =  -1.12      121  |   -0.54 2024 |   -0.58 2157 |   -8.59 2107 |  IU Indy
2208  Juliana Aragon            =  -1.12      231  |   +1.16  616 |   -2.28 3008 |   -6.38 1958 |  Cal St. Fullerton
2209  Marckalia Celestine       =  -1.12      111  |   -1.01 2439 |   -0.11 1690 |   -8.55 2106 |  North Ala.
2210  Maddie Kiper              =  -1.13       78  |   -1.26 2616 |   +0.13 1415 |  -15.87 2518 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Olivia Tredrea            =  -1.13      115  |   -0.42 1902 |   -0.71 2297 |  -10.43 2220 |  North Ala.
2212  Mikayla Parks             =  -1.13      203  |   -0.39 1873 |   -0.74 2326 |   +2.57 1231 |  Kansas St.
2213  Amaya Williams            =  -1.14      113  |   -0.48 1965 |   -0.66 2238 |   -5.65 1904 |  UT Arlington
2214  Dekyra Mitchell           =  -1.14       98  |   -0.29 1758 |   -0.85 2418 |  -24.90 2863 |  Alcorn
2215  Jade Brown                =  -1.14      163  |   -1.65 2847 |   +0.51 1031 |   -9.71 2178 |  Omaha
2216  Kailee Beaudion-Foliaki   =  -1.14      184  |   +0.28 1230 |   -1.42 2779 |   -2.77 1673 |  Northeastern
2217  Makayla Minshall          =  -1.14      144  |   -0.40 1882 |   -0.74 2325 |  -17.16 2576 |  Queens (NC)
2218  Khloe Miller              =  -1.14      110  |   -0.85 2309 |   -0.29 1885 |   -4.51 1819 |  Temple
2219  Malvina Haziri            =  -1.15      104  |   -0.79 2255 |   -0.36 1954 |  -13.32 2390 |  Washington St.
2220  Naomi Wilson              =  -1.15       95  |   -2.01 2945 |   +0.86  703 |  -25.90 2888 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Cassidy Gladney           =  -1.15      159  |   -0.38 1865 |   -0.77 2347 |  -14.33 2439 |  Jackson St.
2222  Taylor Johnson            =  -1.15      102  |   -0.81 2280 |   -0.34 1932 |  -26.54 2898 |  Central Mich.
2223  Millie Perry              =  -1.15      102  |   -0.34 1815 |   -0.81 2384 |  -10.70 2239 |  Rider
2224  Ciniya Moore              =  -1.15      150  |   -0.52 2004 |   -0.64 2219 |   -5.16 1869 |  Yale
2225  Va'Nyah Otey              =  -1.16      170  |   -0.45 1944 |   -0.70 2283 |  -12.70 2358 |  Central Conn. St.
2226  Lucy Hood                 =  -1.16      123  |   -0.19 1685 |   -0.97 2501 |   -4.92 1853 |  ETSU
2227  Lucy Aherne               =  -1.16      133  |   -0.64 2116 |   -0.52 2103 |  -14.40 2444 |  Saint Mary's (CA)
2228  Breaunna Ward             =  -1.16      131  |   -1.48 2767 |   +0.31 1229 |   -8.44 2099 |  FIU
2229  Zanai Barnett-Gay         =  -1.16      332  |   -0.31 1786 |   -0.85 2421 |   -5.97 1935 |  Navy
2230  Kelian Cedano             =  -1.17      169  |   -0.18 1662 |   -1.00 2519 |   -5.96 1934 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Chloe Chard Peloquin      =  -1.17      142  |   -0.73 2207 |   -0.44 2029 |  -19.88 2706 |  UT Martin
2232  Alex Brown                =  -1.18      100  |   -1.07 2484 |   -0.10 1676 |   -1.76 1591 |  Stony Brook
2233  Laila Tull                =  -1.18      152  |   -0.83 2296 |   -0.35 1945 |  -14.50 2449 |  Gardner-Webb
2234  Ema Karim                 =  -1.18      187  |   -0.38 1858 |   -0.80 2380 |   -4.04 1777 |  Hofstra
2235  Carley Voce               =  -1.18       87  |   -1.21 2579 |   +0.03 1531 |  -15.53 2502 |  Lafayette
2236  Arionna Patterson         =  -1.18      119  |   -0.69 2160 |   -0.49 2076 |   -7.94 2063 |  Louisiana
2237  Kendall Scott             =  -1.18      135  |   -0.55 2032 |   -0.63 2217 |  -15.71 2509 |  Delaware
2238  Jordanna Schrecker        =  -1.19      194  |   -1.93 2930 |   +0.74  812 |  -10.44 2221 |  Sacred Heart
2239  Siena Guttadauro          =  -1.19      156  |   +0.66  947 |   -1.85 2919 |   -4.10 1782 |  Weber St.
2240  Savannah Robinson-Holmes  =  -1.19      162  |   -1.47 2765 |   +0.28 1263 |   -4.39 1807 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Zoe Guice                 =  -1.20      240  |   -0.20 1696 |   -1.00 2518 |  -18.47 2642 |  Eastern Mich.
2242  Lara Langermann           =  -1.20      287  |   -1.03 2446 |   -0.17 1743 |   -2.72 1670 |  UAlbany
2243  Alyssa Bartlett           =  -1.20      149  |   -1.27 2626 |   +0.07 1474 |   -4.21 1792 |  South Dakota
2244  Allison Schwertner        =  -1.20      184  |   -0.35 1828 |   -0.85 2416 |   -9.99 2193 |  Boston U.
2245  Amiyah Ferguson           =  -1.20      137  |   -1.30 2644 |   +0.09 1455 |   -3.46 1724 |  Bethune-Cookman
2246  Hailey Jackson            =  -1.20      188  |   -0.47 1958 |   -0.73 2316 |   -2.08 1613 |  UAB
2247  Anna Campanelli           =  -1.20      127  |   -1.32 2664 |   +0.12 1433 |  -12.09 2324 |  Kent St.
2248  Madison Bob               =  -1.20      197  |   -0.31 1783 |   -0.90 2448 |   -2.70 1669 |  George Mason
2249  Corniya Clay              =  -1.20      160  |   -0.71 2181 |   -0.50 2081 |   -7.59 2040 |  Canisius
2250  Jade Clack                =  -1.21      194  |   -0.87 2333 |   -0.33 1926 |   +8.80  801 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Keshia Vitalicio          =  -1.21      113  |   -0.63 2107 |   -0.57 2156 |   -7.22 2021 |  Lehigh
2252  Destiny Robinson          =  -1.21      140  |   -0.36 1835 |   -0.85 2420 |   -6.27 1951 |  Toledo
2253  Shaine Parker             =  -1.21      128  |   -1.40 2723 |   +0.19 1356 |  -24.70 2855 |  Southeastern La.
2254  Jameela James             =  -1.21      119  |   -0.73 2204 |   -0.48 2068 |   -4.77 1843 |  Saint Louis
2255  Mylee Guinn               =  -1.21      132  |   -1.49 2775 |   +0.28 1258 |   +6.19  969 |  Rice
2256  Malia Tharpe              =  -1.21      122  |   +0.51 1056 |   -1.73 2888 |   -4.89 1852 |  FIU
2257  Teaira Kelley             =  -1.22      262  |   +0.11 1382 |   -1.33 2735 |  -12.05 2323 |  New Haven
2258  Anica Skrivan             =  -1.22       91  |   -0.64 2117 |   -0.58 2169 |  -29.15 2947 |  Charleston So.
2259  Kailani Lindsey           =  -1.22      154  |   -0.81 2277 |   -0.41 2001 |   +0.72 1388 |  Eastern Ky.
2260  Mya Jones                 =  -1.22      150  |   +0.20 1309 |   -1.42 2776 |   -3.75 1752 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Dru Carlton               =  -1.22      212  |   +1.18  602 |   -2.41 3025 |  -24.73 2856 |  Morgan St.
2262  Carys Roy                 =  -1.23      178  |   -0.30 1771 |   -0.94 2478 |  -17.17 2579 |  Saint Peter's
2263  Taryn Bond                =  -1.24      148  |   -1.21 2581 |   -0.03 1583 |  -12.40 2341 |  Hawaii
2264  Kitali Youmans            =  -1.24      130  |   -1.16 2544 |   -0.08 1640 |  -16.93 2566 |  Chicago St.
2265  Ellie Taylor              =  -1.24      126  |   -0.24 1721 |   -1.00 2522 |  -16.56 2550 |  Utah Tech
2266  Maya Robinson             =  -1.24       85  |   -1.03 2448 |   -0.20 1780 |  -10.84 2251 |  Winthrop
2267  Jasmine Davis             =  -1.24      238  |   -0.60 2068 |   -0.64 2224 |  -19.74 2696 |  Ark.-Pine Bluff
2268  Kennedy Younkin           =  -1.24      125  |   -1.12 2513 |   -0.12 1706 |  -24.23 2838 |  Northern Ky.
2269  Raven Sims                =  -1.24      232  |   +0.96  716 |   -2.21 2994 |  -13.45 2399 |  UT Martin
2270  Molly Mescall             =  -1.24      117  |   -1.82 2898 |   +0.58  954 |   -9.39 2163 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Asianae Nicholson         =  -1.25      159  |   -0.60 2070 |   -0.65 2229 |  -22.93 2789 |  Alabama A&M
2272  Teresa Kiewiet            =  -1.25      142  |   -1.19 2566 |   -0.06 1620 |  -11.17 2273 |  Lafayette
2273  Nyaluak Dak               =  -1.25      111  |   -0.71 2179 |   -0.54 2129 |  -13.75 2407 |  Omaha
2274  Kiera Neal                =  -1.26      103  |   -1.50 2778 |   +0.24 1299 |   -7.81 2055 |  Bethune-Cookman
2275  Precious Omoshola         =  -1.26      115  |   -0.67 2142 |   -0.59 2180 |  -10.77 2243 |  Fordham
2276  Bojana Radnjic            =  -1.27      220  |   -1.72 2870 |   +0.45 1086 |   -1.11 1543 |  Idaho St.
2277  Cire Worley               =  -1.27      210  |   -1.26 2618 |   -0.01 1564 |  -14.34 2440 |  Norfolk St.
2278  Violet McNece             =  -1.27      248  |   -1.71 2868 |   +0.44 1100 |  -12.43 2343 |  Lindenwood
2279  Ysabella Von Seipler      =  -1.28      106  |   -0.45 1941 |   -0.82 2396 |  -27.45 2916 |  Cal Poly
2280  Laia Izquierdo Altimira   =  -1.28      177  |   -1.46 2758 |   +0.18 1365 |   -7.88 2060 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Jenna Hopp                =  -1.28      124  |   -0.90 2359 |   -0.38 1978 |   -3.95 1772 |  South Dakota
2282  Ana Oliveira Dias         =  -1.28      138  |   +0.24 1262 |   -1.52 2819 |  -16.16 2537 |  Georgia St.
2283  Kam'Ren Rhodes            =  -1.29       83  |   +0.24 1268 |   -1.52 2817 |  -23.60 2807 |  Akron
2284  Payton Dunbar             =  -1.29      180  |   +0.06 1429 |   -1.35 2745 |   -6.53 1968 |  Providence
2285  Rosalie Mercille          =  -1.29      254  |   +0.12 1365 |   -1.41 2769 |   -8.77 2119 |  Loyola Chicago
2286  Leyla Minor               =  -1.29      195  |   -1.23 2596 |   -0.06 1616 |   -4.15 1786 |  UNC Greensboro
2287  Eve Blagrove              =  -1.29      188  |   -0.35 1827 |   -0.94 2479 |  -14.71 2462 |  San Jose St.
2288  Giselle Eke               =  -1.29      102  |   +0.41 1140 |   -1.70 2881 |  -18.81 2661 |  West Florida
2289  Preslee Hartsock          =  -1.30      216  |   -0.32 1795 |   -0.97 2503 |  -18.31 2634 |  Oral Roberts
2290  Haley Poser               =  -1.30      229  |   -0.89 2354 |   -0.41 1997 |   -8.36 2087 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Naiya Carney              =  -1.30      151  |   -1.46 2760 |   +0.16 1385 |  -17.09 2572 |  A&M-Corpus Christi
2292  Allyson Ferguson          =  -1.30      115  |   -1.83 2905 |   +0.53 1012 |   -8.24 2078 |  Arkansas St.
2293  Chloe Donnell             =  -1.30      148  |   -0.54 2022 |   -0.76 2345 |  -23.32 2800 |  Northwestern St.
2294  Maddison Krug             =  -1.31      111  |   -1.31 2654 |   +0.01 1542 |  -10.44 2222 |  Lafayette
2295  Jayda Queeley             =  -1.31       85  |   -0.61 2081 |   -0.70 2280 |   -3.51 1728 |  San Francisco
2296  My'Asia Young             =  -1.31      165  |   -0.63 2096 |   -0.68 2261 |   +2.48 1242 |  Western Caro.
2297  Kaila Francis             =  -1.31      124  |   -1.41 2733 |   +0.10 1452 |  -11.33 2288 |  Colgate
2298  Naomi Benson              =  -1.31       82  |   -1.14 2534 |   -0.17 1742 |   -4.27 1800 |  Cincinnati
2299  Ava Lamonica              =  -1.31      311  |   -0.86 2314 |   -0.46 2040 |   -6.66 1980 |  Buffalo
2300  Denika Lightbourne        =  -1.31      203  |   -0.56 2040 |   -0.76 2340 |   -9.52 2172 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Ne'vaeh Buntley           =  -1.31      169  |   +0.09 1413 |   -1.40 2760 |  -14.04 2420 |  Jackson St.
2302  Adriana Blazquez          =  -1.32      212  |   -0.93 2385 |   -0.39 1981 |   -7.98 2065 |  SIUE
2303  Rania Curry               =  -1.32      123  |   -0.25 1733 |   -1.07 2581 |  -18.46 2641 |  N.C. A&T
2304  Laura Frances Willis      =  -1.32      161  |   -1.25 2612 |   -0.07 1628 |  -15.22 2492 |  A&M-Corpus Christi
2305  Tyra Robinson             =  -1.32      128  |   -1.01 2436 |   -0.31 1912 |   -9.43 2165 |  SIUE
2306  Terren Coffil             =  -1.32      258  |   +0.06 1437 |   -1.38 2753 |   -8.51 2103 |  South Alabama
2307  Riley Smith               =  -1.33       95  |   -1.62 2838 |   +0.29 1244 |  -27.24 2910 |  Central Mich.
2308  Fantasia James            =  -1.33      163  |   -1.41 2729 |   +0.08 1465 |  -10.30 2209 |  FIU
2309  Sarah Baker               =  -1.33      160  |   -0.87 2330 |   -0.46 2044 |   -4.54 1823 |  Youngstown St.
2310  Devyn Quigley             =  -1.33      266  |   +0.50 1072 |   -1.83 2915 |  -15.36 2500 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Kristina Rakotobe         =  -1.33      180  |   -1.12 2514 |   -0.21 1792 |   -4.66 1834 |  UNC Greensboro
2312  Leah Crosby               =  -1.34      268  |   -0.60 2075 |   -0.73 2311 |  -16.73 2557 |  FDU
2313  Anna Lassan               =  -1.34      103  |   -0.84 2302 |   -0.50 2087 |  -14.64 2457 |  Detroit Mercy
2314  Kristian Hieskill         =  -1.34      116  |   -0.23 1718 |   -1.11 2604 |  -17.80 2618 |  Tarleton St.
2315  Olivia Austin             =  -1.34      166  |   -2.01 2944 |   +0.67  872 |   -2.94 1683 |  Dartmouth
2316  Tiauna King               =  -1.34      176  |   -1.12 2517 |   -0.22 1801 |  -10.81 2248 |  Troy
2317  Tiarna Chambers-Desmond   =  -1.35      130  |   -0.87 2331 |   -0.47 2053 |   -6.85 1996 |  UNC Greensboro
2318  Addison Klosterbuer       =  -1.35      141  |   -0.66 2134 |   -0.68 2263 |  -11.83 2312 |  North Dakota
2319  Amina Traore              =  -1.35      210  |   -0.06 1557 |   -1.29 2715 |   -3.97 1773 |  Marquette
2320  Hannah Richardson         =  -1.35       98  |   -0.47 1963 |   -0.88 2440 |  -19.94 2709 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Chania Price              =  -1.35      214  |   -0.35 1821 |   -1.01 2534 |   +0.02 1456 |  North Texas
2322  Dariasia Pitts            =  -1.36      165  |   -2.10 2971 |   +0.75  806 |  -14.22 2433 |  UNC Asheville
2323  Katarina Knezevic         =  -1.36       93  |   -0.78 2245 |   -0.58 2162 |   +0.57 1402 |  VCU
2324  Tabi Clark                =  -1.36      115  |   -1.60 2826 |   +0.24 1298 |   -8.48 2102 |  Utah Valley
2325  Carley Hamilton           =  -1.36      128  |   -0.04 1541 |   -1.32 2728 |  -20.99 2741 |  McNeese
2326  Riley Stack               =  -1.37      262  |   +0.91  752 |   -2.28 3007 |   -8.41 2097 |  Old Dominion
2327  Laryn Scott               =  -1.37      220  |   -0.85 2307 |   -0.52 2101 |   -4.13 1785 |  Nicholls
2328  Samiya Jones              =  -1.37      133  |   -0.33 1803 |   -1.04 2561 |  -12.11 2326 |  Belmont
2329  KP Parr                   =  -1.37       99  |   -0.60 2071 |   -0.77 2356 |  -31.39 2984 |  Northwestern St.
2330  Kimora Berry              =  -1.37       90  |   -0.30 1770 |   -1.08 2587 |  -20.06 2714 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Ava Miller                =  -1.37       98  |   -1.92 2929 |   +0.55  984 |   -6.14 1945 |  South Dakota
2332  Finley Kennedy            =  -1.37      242  |   -0.36 1832 |   -1.02 2541 |  -14.40 2443 |  West Florida
2333  Lexi Castator             =  -1.37      140  |   -0.55 2034 |   -0.82 2397 |   -8.40 2093 |  USC Upstate
2334  Matilde Motta             =  -1.38      167  |   -1.57 2816 |   +0.20 1349 |  -17.15 2575 |  McNeese
2335  Pearson McVay             =  -1.38       97  |   -1.30 2648 |   -0.08 1634 |  -19.80 2699 |  Little Rock
2336  Maya Layton               =  -1.38      162  |   -1.45 2751 |   +0.07 1478 |  -24.77 2861 |  Northern Ky.
2337  Ni'Rah Clark              =  -1.38       85  |   -0.57 2051 |   -0.81 2381 |  -24.23 2839 |  Eastern Mich.
2338  Sanyiah Littlejohn        =  -1.38      128  |   +0.11 1381 |   -1.49 2801 |  -12.54 2348 |  Delaware
2339  Rachel Kaus               =  -1.38      217  |   -0.44 1921 |   -0.94 2487 |   -9.32 2159 |  Cornell
2340  Erika Mace                =  -1.38      298  |   -0.54 2017 |   -0.85 2417 |  -11.72 2307 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Brenae Jones-Grant        =  -1.39      156  |   -1.34 2679 |   -0.05 1600 |  -13.41 2395 |  Queens (NC)
2342  Enjulina Gonzalez         =  -1.39      238  |   +0.70  913 |   -2.09 2969 |  -15.45 2501 |  Penn St.
2343  Alahnna Simpson           =  -1.39      139  |   -0.01 1506 |   -1.38 2756 |  -21.23 2745 |  Eastern Ill.
2344  Rachael Chilicki          =  -1.40      120  |   -0.44 1920 |   -0.96 2493 |  -23.66 2809 |  Mount St. Mary's
2345  April Edwards             =  -1.40      185  |   -0.29 1766 |   -1.10 2599 |   -7.45 2033 |  Howard
2346  Reese Downey              =  -1.40      301  |   -1.51 2781 |   +0.11 1444 |  -15.79 2513 |  FDU
2347  Lilly Thomas              =  -1.40      200  |   +0.42 1132 |   -1.82 2911 |  -10.94 2260 |  Quinnipiac
2348  Ugne Sirtautaite          =  -1.40      197  |   -1.34 2678 |   -0.07 1622 |   -8.66 2111 |  Fordham
2349  Ashantay Noble            =  -1.41      171  |   -1.90 2923 |   +0.49 1050 |  -14.91 2472 |  Queens (NC)
2350  Nevaeh Wingate            =  -1.41      142  |   -2.09 2965 |   +0.69  861 |  -10.89 2257 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Zoie Lofton               =  -1.41       78  |   -1.36 2693 |   -0.05 1606 |  -27.64 2921 |  Stetson
2352  Lea Vukic                 =  -1.41      140  |   -1.82 2895 |   +0.41 1133 |   -4.51 1818 |  Yale
2353  Kayla Lorenz              =  -1.41      197  |   -0.66 2129 |   -0.75 2336 |  -12.89 2370 |  San Jose St.
2354  Maliyah Lofton            =  -1.41      170  |   -1.61 2835 |   +0.20 1343 |   -0.89 1525 |  Mercer
2355  Janae Tyler               =  -1.42       79  |   -1.21 2587 |   -0.20 1777 |  -15.80 2514 |  Kent St.
2356  Liana Salamone            =  -1.42      258  |   -0.94 2388 |   -0.48 2059 |  -10.42 2218 |  Central Conn. St.
2357  London Harris             =  -1.42      130  |   -0.76 2230 |   -0.66 2240 |  -12.36 2340 |  North Dakota
2358  Mya Hamilton              =  -1.42      147  |   -0.99 2424 |   -0.43 2013 |   -6.92 2000 |  Winthrop
2359  Eva Love                  =  -1.42      136  |   -1.12 2515 |   -0.30 1898 |   -4.69 1836 |  Air Force
2360  Breayah Jefferson         =  -1.42      118  |   -0.40 1877 |   -1.03 2551 |  -24.04 2827 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Diamond Hunter            =  -1.42      101  |   -1.32 2660 |   -0.11 1677 |  -35.79 3032 |  Southern U.
2362  Gloria Tony               =  -1.43      197  |   -1.31 2651 |   -0.12 1694 |   -5.36 1880 |  UNC Greensboro
2363  Kayla Lee                 =  -1.43       89  |   -1.05 2468 |   -0.38 1972 |  -13.37 2393 |  Bethune-Cookman
2364  Unique Horton             =  -1.43      168  |   -0.85 2312 |   -0.58 2158 |   -8.85 2126 |  Ga. Southern
2365  Riley Stoker              =  -1.43       82  |   -0.06 1556 |   -1.37 2751 |   -7.87 2059 |  App State
2366  Grace O'Gara              =  -1.43      273  |   +0.09 1412 |   -1.52 2816 |   -1.51 1574 |  West Ga.
2367  Kensley Feltner           =  -1.44      308  |   -0.14 1626 |   -1.30 2718 |  -14.23 2435 |  Morehead St.
2368  Faith McCallop            =  -1.44      108  |   -0.83 2295 |   -0.60 2191 |  -14.04 2421 |  Central Ark.
2369  Alli Harness              =  -1.44      104  |   -1.15 2536 |   -0.29 1883 |  -11.17 2275 |  Western Mich.
2370  Emily Monson              =  -1.44      193  |   -0.57 2042 |   -0.87 2435 |  -10.57 2231 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Mariah Knight             =  -1.44      103  |   -0.86 2317 |   -0.58 2170 |  -23.73 2811 |  Georgia St.
2372  Sidney Skrobot            =  -1.44       96  |   -1.95 2934 |   +0.50 1039 |  -12.72 2359 |  Western Ill.
2373  Ava Thomas                =  -1.44      174  |   -0.01 1510 |   -1.43 2784 |  -10.81 2247 |  Quinnipiac
2374  Elana Weisman             =  -1.45      266  |   -0.66 2135 |   -0.78 2366 |   -4.08 1780 |  Bucknell
2375  Hillary Offing            =  -1.46      130  |   -0.48 1978 |   -0.97 2504 |  -13.20 2382 |  Valparaiso
2376  Diana Szakolczi           =  -1.46      197  |   -0.83 2294 |   -0.63 2205 |  -23.74 2814 |  Southeastern La.
2377  Kamrah Banks              =  -1.46      102  |   -1.79 2886 |   +0.33 1214 |  -20.67 2732 |  Penn St.
2378  McKenna Hoyt              =  -1.47       86  |   -0.48 1976 |   -0.99 2512 |  -16.20 2539 |  Longwood
2379  Shaila Forman             =  -1.47      220  |   -0.53 2016 |   -0.93 2474 |  -16.11 2533 |  Lamar University
2380  Paris Bass                =  -1.47      111  |   -1.68 2855 |   +0.21 1331 |  -20.01 2713 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Yolanda Floyd             =  -1.47      204  |   -0.51 1999 |   -0.96 2496 |  -16.57 2551 |  Presbyterian
2382  Malohni Warren            =  -1.47      131  |   -0.62 2089 |   -0.85 2422 |  -19.02 2670 |  CSU Bakersfield
2383  Jazlyn Powell             =  -1.48       88  |   -0.60 2072 |   -0.87 2437 |  -21.44 2750 |  Lindenwood
2384  Makennah Alexis           =  -1.48       77  |   -0.86 2319 |   -0.62 2198 |  -24.99 2865 |  Georgia St.
2385  Voldie Basana             =  -1.48      122  |   -1.57 2815 |   +0.09 1456 |  -10.73 2241 |  Providence
2386  Jolie Bonderer            =  -1.48      173  |   -2.25 2996 |   +0.77  779 |  -20.87 2739 |  Southeast Mo. St.
2387  Monica Williams           =  -1.48      160  |   -2.38 3024 |   +0.90  673 |   -8.98 2134 |  Ohio
2388  Reneyia Pickering         =  -1.48      203  |   -0.05 1554 |   -1.43 2782 |   -8.82 2121 |  Lafayette
2389  Katie Duncan              =  -1.48      184  |   -0.64 2114 |   -0.85 2415 |  -11.14 2271 |  New Mexico
2390  Emilie Sorensen           =  -1.49      241  |   -0.96 2403 |   -0.52 2105 |   -5.38 1883 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Morane Dossou             =  -1.49      175  |   -0.17 1652 |   -1.32 2731 |   -6.60 1975 |  UT Arlington
2392  Tess Wiczek               =  -1.49      165  |   +0.16 1336 |   -1.64 2872 |  -15.05 2487 |  Lipscomb
2393  Ryan Oldaker              =  -1.49      190  |   -1.20 2576 |   -0.29 1881 |   -9.16 2147 |  Marist
2394  Milee Smith               =  -1.49      132  |   -1.23 2599 |   -0.26 1844 |   -4.04 1779 |  Dayton
2395  Hildur Gunnsteinsdóttir   =  -1.49      185  |   -0.69 2164 |   -0.80 2378 |  -10.65 2235 |  Boston U.
2396  Amaya Robinson            =  -1.49      111  |   +0.60 1000 |   -2.09 2970 |   -7.96 2064 |  Duquesne
2397  Alejandra Rioja           =  -1.50      145  |   +0.12 1367 |   -1.62 2860 |  -22.87 2787 |  Niagara
2398  Evelyn Freeman            =  -1.50      176  |   -0.24 1725 |   -1.26 2700 |  -10.77 2242 |  Tennessee Tech
2399  Mya Alston                =  -1.50       98  |   -0.41 1894 |   -1.09 2588 |  -13.83 2410 |  Quinnipiac
2400  Alexica Murphy            =  -1.50      177  |   -0.31 1779 |   -1.20 2669 |  -10.45 2223 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ella Averill              =  -1.51      131  |   -1.34 2677 |   -0.17 1744 |  -11.43 2289 |  Fordham
2402  Presly Samz               =  -1.51      123  |   -1.18 2561 |   -0.33 1923 |  -18.32 2635 |  Lipscomb
2403  Kendall Lacoste           =  -1.51      116  |   -0.95 2397 |   -0.56 2144 |  -17.90 2620 |  West Florida
2404  Dianna Blake              =  -1.52      138  |   -1.28 2631 |   -0.24 1819 |  -27.74 2922 |  N.C. Central
2405  Valerie Norwood           =  -1.52      114  |   -1.25 2608 |   -0.27 1853 |  -13.43 2397 |  New Mexico
2406  Arissa Jenkins            =  -1.52       82  |   -0.45 1930 |   -1.07 2584 |  -18.50 2647 |  Kennesaw St.
2407  Natiah Nelson             =  -1.52      200  |   -1.29 2639 |   -0.23 1813 |   -6.50 1966 |  Toledo
2408  Braelynn Barnett          =  -1.52       93  |   -0.84 2304 |   -0.68 2255 |   -9.77 2182 |  San Diego
2409  Anyra Wilson              =  -1.53      285  |   -1.10 2504 |   -0.43 2011 |   -4.83 1847 |  Nicholls
2410  Arly Zapata               =  -1.53      114  |   -0.91 2369 |   -0.62 2201 |  -24.38 2845 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Clarke Jackson            =  -1.53      215  |   -1.13 2527 |   -0.39 1987 |  -10.18 2200 |  Cornell
2412  Kamryn Wilson             =  -1.53      215  |   -0.85 2305 |   -0.69 2266 |  -15.63 2505 |  Lamar University
2413  Carlotta Cocuzza          =  -1.53      163  |   -0.64 2119 |   -0.89 2446 |   -9.78 2184 |  CSUN
2414  Graecyn Parahi            =  -1.53      205  |   -1.18 2559 |   -0.35 1950 |  -14.93 2474 |  UC Riverside
2415  Kaylyn Lelie              =  -1.53       78  |   -1.16 2548 |   -0.37 1969 |  -31.58 2988 |  Bellarmine
2416  Takaya Walters-Norman     =  -1.53       80  |   -0.84 2301 |   -0.70 2275 |  -23.76 2818 |  Alabama St.
2417  Bria Watkins              =  -1.53      215  |   -1.09 2498 |   -0.45 2032 |   -4.84 1848 |  Drexel
2418  Peyton Hill               =  -1.54      246  |   -0.14 1629 |   -1.40 2759 |  -19.90 2708 |  Eastern Mich.
2419  Meioshe Mason             =  -1.54      141  |   -0.37 1852 |   -1.17 2646 |  -19.43 2683 |  Eastern Ill.
2420  Lana Korićanac            =  -1.54       90  |   -0.82 2286 |   -0.72 2301 |  -18.83 2662 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Kendall Sneed             =  -1.54      180  |   -0.80 2265 |   -0.74 2330 |  -11.80 2309 |  East Carolina
2422  Kailey Starks             =  -1.55      200  |   -0.43 1914 |   -1.11 2605 |   -7.73 2050 |  Western Mich.
2423  Shanaii Gamble            =  -1.55      179  |   -1.21 2578 |   -0.34 1938 |  -23.54 2804 |  Coppin St.
2424  Lisa Thompson             =  -1.55      210  |   -0.42 1904 |   -1.13 2612 |  -17.24 2584 |  Utah St.
2425  Jaida Redwine             =  -1.55      216  |   -1.50 2779 |   -0.05 1598 |   -9.10 2142 |  South Alabama
2426  Ashari Cassell            =  -1.55      148  |   -0.47 1962 |   -1.08 2585 |  -11.04 2266 |  Cal St. Fullerton
2427  Elise Jaeger              =  -1.55      214  |   -0.53 2012 |   -1.02 2548 |  -15.92 2523 |  UNI
2428  Savannah Stoker           =  -1.56      222  |   +0.67  937 |   -2.23 2999 |  -14.93 2475 |  Utah Tech
2429  Carla Baguda              =  -1.56      104  |   -1.26 2621 |   -0.30 1892 |  -21.40 2749 |  Samford
2430  Kayla Stidham             =  -1.56      119  |   -0.87 2334 |   -0.69 2269 |   -5.64 1903 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Lauren Wright             =  -1.57      129  |   -1.06 2480 |   -0.50 2088 |  -14.14 2430 |  American
2432  Ana Zesati                =  -1.57      178  |   -0.60 2069 |   -0.97 2500 |  -10.19 2202 |  Manhattan
2433  Jessica Borders           =  -1.57       94  |   -0.80 2270 |   -0.77 2351 |  -21.39 2748 |  UTRGV
2434  Ari Mason                 =  -1.58       97  |   -1.09 2501 |   -0.48 2066 |  -23.79 2819 |  LSU New Orleans
2435  Comari Mitchell           =  -1.58      110  |   -1.92 2928 |   +0.34 1187 |   -8.16 2073 |  Hofstra
2436  Angie Smith               =  -1.58      181  |   -0.90 2365 |   -0.68 2252 |  -14.66 2459 |  Oakland
2437  Mya Cotto                 =  -1.58      252  |   -1.55 2801 |   -0.03 1587 |  -13.47 2400 |  Little Rock
2438  Kylah Silver              =  -1.58      178  |   -1.22 2590 |   -0.36 1958 |   -5.48 1892 |  Providence
2439  Jovana Spasovski          =  -1.58      118  |   -1.54 2799 |   -0.04 1596 |  -19.60 2690 |  Tarleton St.
2440  Ana Conde                 =  -1.58      104  |   -0.01 1505 |   -1.58 2849 |  -23.06 2793 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Meg Lucas                 =  -1.59      312  |   -0.60 2074 |   -0.98 2507 |   -6.91 1998 |  Buffalo
2442  Norah Moo                 =  -1.59      228  |   -0.78 2246 |   -0.81 2382 |   -8.93 2129 |  UNLV
2443  Dresha Moore              =  -1.59      199  |   -0.52 2011 |   -1.07 2580 |  -17.22 2582 |  CSU Bakersfield
2444  Chazlyn Dettor            =  -1.59      139  |   -1.03 2451 |   -0.56 2143 |  -15.03 2484 |  UTRGV
2445  Kendall Mosley            =  -1.60       79  |   -0.86 2318 |   -0.74 2321 |   -9.96 2192 |  North Texas
2446  Laynee Torres-Kahapea     =  -1.60      298  |   -0.88 2337 |   -0.73 2302 |  -15.79 2512 |  Portland St.
2447  Emmanuelle Kaldjob        =  -1.60      125  |   -0.90 2361 |   -0.71 2286 |  -21.67 2752 |  Chicago St.
2448  Mydrea Moore              =  -1.61      182  |   -1.05 2472 |   -0.55 2137 |  -17.97 2625 |  CSU Bakersfield
2449  Shaneka Campbell          =  -1.61       85  |   -0.12 1606 |   -1.49 2800 |   -7.03 2010 |  Richmond
2450  Mani Piljevic             =  -1.62      200  |   -1.00 2429 |   -0.61 2195 |   -9.58 2175 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Kiara Williams            =  -1.62      175  |   -1.17 2554 |   -0.45 2031 |  -11.46 2292 |  La Salle
2452  Karson Martin             =  -1.62      314  |   -0.41 1887 |   -1.21 2676 |   -8.83 2125 |  Tennessee Tech
2453  Grecia Ferrer Leal        =  -1.62      266  |   -2.32 3014 |   +0.70  842 |   -5.59 1900 |  FIU
2454  Maleyni Tolliver          =  -1.62      162  |   -0.61 2077 |   -1.01 2537 |  -17.58 2607 |  San Jose St.
2455  Shiloh Kalenga            =  -1.62      176  |   -0.47 1959 |   -1.15 2628 |  -14.07 2423 |  Kansas City
2456  Anna Hamilton             =  -1.62      164  |   -0.52 2008 |   -1.10 2597 |  -24.25 2840 |  Northern Ky.
2457  NyAsia McKelvey           =  -1.63      182  |   -2.06 2956 |   +0.43 1107 |  -12.77 2363 |  Central Conn. St.
2458  Olivia Grgicevich Lassey  =  -1.63      257  |   -1.13 2524 |   -0.50 2085 |   -8.72 2116 |  Manhattan
2459  Hayley Johnson            =  -1.63       78  |   -1.60 2829 |   -0.03 1582 |  -19.13 2675 |  Wyoming
2460  Ryiah Wilson              =  -1.64      120  |   -1.51 2782 |   -0.13 1716 |  -11.06 2268 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Kaylani Polk              =  -1.64      195  |   -0.69 2159 |   -0.95 2490 |  -16.01 2527 |  UC Riverside
2462  Anistan Leu               =  -1.64      147  |   -0.94 2390 |   -0.70 2277 |  -12.75 2362 |  Omaha
2463  Gia Powell                =  -1.64      264  |   -1.13 2526 |   -0.51 2096 |   -6.64 1978 |  Brown
2464  Jana Nogues               =  -1.64      245  |   -0.93 2384 |   -0.71 2295 |  -11.84 2314 |  Valparaiso
2465  Stephanie Utomi           =  -1.65      223  |   -1.21 2586 |   -0.43 2019 |   -9.17 2148 |  Detroit Mercy
2466  Emma Heaney               =  -1.65      124  |   -1.33 2676 |   -0.32 1918 |  -10.89 2256 |  Lafayette
2467  Sydnie Rodriguez          =  -1.65      230  |   -0.78 2243 |   -0.87 2436 |  -13.04 2380 |  San Jose St.
2468  N'Kiyah Burge             =  -1.65      107  |   -0.96 2406 |   -0.69 2271 |  -18.07 2626 |  UIW
2469  Caroline Thiel            =  -1.66       83  |   -0.72 2195 |   -0.94 2485 |  -15.05 2485 |  Charlotte
2470  Sidni Middleton           =  -1.66      194  |   -0.89 2350 |   -0.77 2355 |  -16.02 2528 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jesstynie Scott           =  -1.66      215  |   -1.19 2565 |   -0.48 2060 |   -9.14 2146 |  Longwood
2472  Chelsea Dike              =  -1.67       83  |   -0.98 2419 |   -0.68 2257 |  -18.39 2639 |  East Carolina
2473  Mireia Mustaros           =  -1.67      217  |   -0.52 2006 |   -1.15 2629 |  -18.67 2654 |  Evansville
2474  Jolie Mantz               =  -1.68      155  |   -1.73 2871 |   +0.05 1506 |  -10.33 2212 |  South Alabama
2475  Niveya Henley             =  -1.68      145  |   +0.08 1418 |   -1.76 2895 |  -17.71 2613 |  Saint Mary's (CA)
2476  Hannah Wallace            =  -1.69      102  |   -0.97 2414 |   -0.72 2299 |  -12.51 2346 |  Sam Houston
2477  MADDIE.PENNEY             =  -1.69      194  |   -0.40 1881 |   -1.29 2714 |  -17.96 2624 |  UT Martin
2478  Delora Pricop             =  -1.69       81  |   -0.65 2121 |   -1.04 2559 |  -32.08 2992 |  Northwestern St.
2479  Maya Zilbershlag          =  -1.69      111  |   -0.77 2237 |   -0.92 2466 |   -3.85 1762 |  Purdue
2480  Maya Anderson             =  -1.69      195  |   -0.96 2405 |   -0.73 2309 |  -11.80 2310 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Aina Perez Mesquida       =  -1.70      151  |   -1.33 2671 |   -0.37 1963 |   -9.73 2180 |  Rider
2482  Cristina Jones            =  -1.70      322  |   -0.27 1748 |   -1.43 2781 |   -3.51 1730 |  Seattle U
2483  Maci Rhoades              =  -1.70      172  |   -0.86 2321 |   -0.84 2407 |  -15.35 2498 |  Valparaiso
2484  Jordan Meulemans          =  -1.70      272  |   +0.18 1320 |   -1.88 2928 |   -4.98 1858 |  Marquette
2485  Kyla Hayes                =  -1.71      160  |   +0.35 1175 |   -2.06 2961 |   -5.76 1915 |  St. Bonaventure
2486  Evelini Smith             =  -1.71      145  |   +0.35 1172 |   -2.06 2962 |   -6.35 1956 |  Oregon St.
2487  Delaney Arredondo         =  -1.71       95  |   -1.49 2774 |   -0.21 1796 |  -16.54 2549 |  Nevada
2488  Skylar White              =  -1.71       81  |   -1.23 2595 |   -0.48 2063 |  -31.77 2989 |  Alabama A&M
2489  Amerie Flowers            =  -1.71      140  |   -0.51 1998 |   -1.20 2671 |   -4.55 1825 |  Indiana St.
2490  Aaliyah Grant             =  -1.71      219  |   -1.68 2856 |   -0.03 1584 |  -22.67 2780 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Amarah Streiff            =  -1.71      166  |   -1.02 2443 |   -0.69 2272 |   -8.67 2112 |  Colgate
2492  Savannah Rowland          =  -1.72      114  |   -1.53 2793 |   -0.19 1764 |  -29.52 2952 |  Bellarmine
2493  Dylan Swindle             =  -1.72      239  |   +0.24 1257 |   -1.96 2941 |   -8.05 2068 |  Cal St. Fullerton
2494  Kyra Taylor               =  -1.72       88  |   -1.72 2869 |   +0.00 1545 |  -13.54 2404 |  Winthrop
2495  Ongolea Afu               =  -1.72      131  |   -0.18 1663 |   -1.54 2832 |   -5.47 1891 |  West Ga.
2496  Kamryn Grant              =  -1.72      171  |   -0.89 2353 |   -0.83 2404 |  -18.25 2632 |  Florida A&M
2497  Alanah Pooler             =  -1.72      161  |   -1.05 2464 |   -0.67 2251 |  -17.66 2612 |  Alabama St.
2498  Kendal Moxey              =  -1.72      194  |   -0.36 1836 |   -1.37 2748 |  -17.78 2617 |  Le Moyne
2499  Camille Nesmith           =  -1.72      117  |   -1.42 2735 |   -0.31 1907 |   +0.00 1458 |  SMU
2500  Lily Espelet              =  -1.73      210  |   -0.46 1952 |   -1.26 2703 |  -16.95 2568 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Lilah Turnbull            =  -1.73      159  |   -1.99 2937 |   +0.26 1282 |  -28.71 2938 |  Central Mich.
2502  Megan Campbell            =  -1.73      102  |   +0.10 1403 |   -1.83 2914 |  -17.19 2581 |  Wright St.
2503  Kourtney Grossman         =  -1.73      151  |   -0.92 2378 |   -0.82 2392 |   -6.27 1952 |  Eastern Wash.
2504  Aaliyah Gayles            =  -1.73      264  |   -0.23 1713 |   -1.51 2806 |  -19.05 2671 |  Utah St.
2505  Sara Menendez             =  -1.74       95  |   -0.54 2019 |   -1.20 2668 |  -20.00 2712 |  Gardner-Webb
2506  Shaena Brew               =  -1.74      258  |   -0.27 1747 |   -1.46 2791 |  -16.51 2548 |  Akron
2507  Zoe Richardson            =  -1.74      100  |   -1.71 2867 |   -0.03 1588 |  -13.99 2416 |  USC Upstate
2508  Jayden Sonnenberg         =  -1.75       80  |   -0.79 2251 |   -0.96 2494 |  -20.54 2729 |  North Dakota
2509  Yonta Vaughn              =  -1.75      243  |   -0.44 1918 |   -1.31 2724 |  -27.75 2924 |  Morgan St.
2510  Jesslynn Jalomo           =  -1.75      145  |   -0.63 2103 |   -1.12 2607 |  -12.68 2357 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Ciona Wells               =  -1.75      159  |   -1.41 2730 |   -0.34 1935 |  -12.89 2369 |  North Dakota
2512  Parris Parham             =  -1.75      237  |   -1.32 2657 |   -0.43 2017 |   -2.64 1662 |  West Ga.
2513  Ane Valle                 =  -1.76      228  |   -1.31 2652 |   -0.45 2033 |  -15.81 2516 |  FDU
2514  Talia Kemp                =  -1.76      239  |   -0.86 2320 |   -0.90 2450 |  -14.93 2476 |  Little Rock
2515  Simone Lewis              =  -1.76       94  |   -1.01 2434 |   -0.75 2339 |  -16.37 2545 |  Holy Cross
2516  Lilly Amor                =  -1.76      207  |   +0.67  942 |   -2.43 3030 |   -5.80 1918 |  San Diego
2517  Ashley Childers           =  -1.76      136  |   -0.79 2249 |   -0.98 2505 |  -14.92 2473 |  Cornell
2518  Saniah Tyler              =  -1.77      225  |   -1.65 2849 |   -0.11 1689 |  -14.45 2446 |  Lindenwood
2519  Faith Acker               =  -1.77       97  |   -0.50 1994 |   -1.27 2706 |  -14.98 2477 |  SFA
2520  Audrey Chen               =  -1.77      178  |   -0.87 2328 |   -0.90 2452 |  -11.85 2315 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Alexa Washington          =  -1.77      193  |   -1.25 2607 |   -0.53 2112 |   -5.23 1874 |  North Florida
2522  Venla Ulander             =  -1.78      167  |   -1.43 2742 |   -0.34 1940 |  -14.88 2468 |  North Ala.
2523  Emmanuelle Broude         =  -1.78      141  |   -1.43 2739 |   -0.35 1944 |  -14.71 2461 |  Wofford
2524  Maddie Vejsicky           =  -1.78      162  |   -0.98 2420 |   -0.80 2375 |  -15.62 2504 |  Valparaiso
2525  Janavia Gage              =  -1.78      104  |   -1.78 2881 |   -0.01 1563 |  -13.52 2402 |  Charlotte
2526  Summer Henderson          =  -1.79       80  |   -2.00 2942 |   +0.21 1328 |  -17.25 2586 |  Winthrop
2527  Monet Witherspoon         =  -1.79       87  |   -1.02 2442 |   -0.77 2352 |  -14.69 2460 |  Brown
2528  Imani Warren              =  -1.80      224  |   -1.69 2858 |   -0.11 1678 |   -2.08 1614 |  UTEP
2529  Janette Aarnio            =  -1.80      295  |   +0.32 1209 |   -2.12 2978 |  -13.94 2413 |  UTRGV
2530  Mimi Lazarevic            =  -1.80       78  |   -0.61 2078 |   -1.19 2664 |  -23.55 2805 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Keiryn McGuff             =  -1.81       84  |   -0.80 2262 |   -1.01 2533 |   -6.96 2004 |  San Francisco
2532  Sumer Lee                 =  -1.81      135  |   -0.70 2173 |   -1.10 2595 |  -23.51 2803 |  Cal Poly
2533  Avery Knapp               =  -1.81       83  |   -1.13 2528 |   -0.67 2249 |  -30.09 2966 |  Cal Poly
2534  Carlota Rey Martinez      =  -1.81       92  |   -1.46 2759 |   -0.35 1947 |  -12.65 2353 |  Bradley
2535  Danijela Kujovic          =  -1.81      142  |   -0.37 1849 |   -1.44 2786 |  -22.66 2779 |  Long Beach St.
2536  Fleur Gamal               =  -1.81      143  |   -1.53 2795 |   -0.28 1872 |  -11.07 2269 |  Colgate
2537  Oliwia Pelka              =  -1.81      179  |   -0.19 1680 |   -1.63 2867 |  -22.04 2760 |  Eastern Mich.
2538  NiYonna Asbelle           =  -1.82      264  |   -1.69 2860 |   -0.12 1704 |  -14.54 2450 |  UNC Asheville
2539  Nykira Arrington          =  -1.82      104  |   -1.42 2736 |   -0.39 1988 |  -18.49 2645 |  Queens (NC)
2540  Rachel Griffin            =  -1.82      111  |   -1.49 2771 |   -0.33 1928 |  -23.65 2808 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Sophie Chard Peloquin     =  -1.82       84  |   -0.00 1495 |   -1.82 2910 |  -26.61 2899 |  UT Martin
2542  Kamora Morgan             =  -1.82      205  |   -0.60 2067 |   -1.23 2684 |  -18.28 2633 |  Morehead St.
2543  Desi Taylor               =  -1.82      176  |   -1.33 2670 |   -0.49 2080 |  -23.94 2823 |  UMES
2544  Rebecca Moors             =  -1.83      231  |   -0.35 1823 |   -1.48 2796 |  -11.25 2279 |  Hawaii
2545  Arlisha Boston            =  -1.83       99  |   -1.15 2543 |   -0.67 2250 |  -18.35 2636 |  Hampton
2546  Kayla Solomon             =  -1.83      236  |   -1.17 2555 |   -0.66 2236 |   -1.91 1602 |  UMass Lowell
2547  Aaliyah Broadus           =  -1.83      138  |   -1.18 2557 |   -0.66 2237 |   -9.13 2145 |  Wichita St.
2548  Emily VanTimmeren         =  -1.83      136  |   -1.05 2466 |   -0.79 2368 |  -12.01 2322 |  Western Mich.
2549  Anise Geiger              =  -1.84      133  |   +0.27 1238 |   -2.10 2973 |  -30.47 2972 |  Delaware St.
2550  Riley Rismiller           =  -1.84      159  |   -0.98 2416 |   -0.86 2425 |  -13.23 2384 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Anna Rodgers              =  -1.84      155  |   -1.40 2725 |   -0.44 2021 |  -25.76 2886 |  Bellarmine
2552  Amber Furch               =  -1.84      113  |   -0.75 2225 |   -1.09 2589 |  -24.77 2860 |  Long Beach St.
2553  Rhianna Battles           =  -1.84      110  |   -1.30 2645 |   -0.54 2128 |  -20.83 2736 |  Jackson St.
2554  Gemma Wichmann            =  -1.84      183  |   -1.46 2756 |   -0.39 1980 |  -12.56 2349 |  Loyola Chicago
2555  Maya Summerville          =  -1.85      120  |   -1.75 2876 |   -0.10 1665 |  -10.15 2199 |  Northeastern
2556  Sydney Pettis             =  -1.85       96  |   -1.38 2704 |   -0.47 2056 |  -38.56 3044 |  Texas Southern
2557  Page Greenburg            =  -1.85      148  |   -0.68 2152 |   -1.17 2643 |   -7.17 2017 |  Robert Morris
2558  Kate McGinnis             =  -1.85      155  |   +0.10 1405 |   -1.95 2939 |  -14.16 2431 |  Belmont
2559  Kennedy Horton            =  -1.85      126  |   -0.32 1791 |   -1.53 2828 |  -23.12 2794 |  UT Martin
2560  Noelia Mourino            =  -1.86      125  |   -1.01 2433 |   -0.85 2419 |   -3.80 1758 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Acacia Hayes              =  -1.86      204  |   -1.13 2522 |   -0.73 2307 |  -22.46 2773 |  Utah St.
2562  Kailani Merrell           =  -1.86      109  |   -1.44 2747 |   -0.42 2004 |   -9.84 2188 |  George Mason
2563  Brenna Rucker             =  -1.86      260  |   -1.64 2843 |   -0.22 1800 |  -14.35 2441 |  Lindenwood
2564  Ava Sollenne              =  -1.86       84  |   -1.12 2516 |   -0.74 2323 |  -17.09 2571 |  Quinnipiac
2565  Kailey Kalet              =  -1.86      157  |   -0.71 2186 |   -1.15 2631 |   -5.55 1896 |  Loyola Maryland
2566  Maddie Moody              =  -1.87      148  |   -0.19 1686 |   -1.67 2878 |  -10.78 2245 |  Marshall
2567  Alexis Davis              =  -1.87      148  |   -2.13 2977 |   +0.27 1272 |  -17.56 2606 |  Norfolk St.
2568  Ashley Buragas            =  -1.87      192  |   -0.80 2272 |   -1.06 2577 |  -17.48 2601 |  Le Moyne
2569  Olivia Young              =  -1.87      343  |   -1.78 2882 |   -0.09 1654 |   -5.47 1889 |  Brown
2570  Mason Borcherding         =  -1.87      104  |   -0.69 2158 |   -1.18 2652 |   -9.66 2177 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  McKayla Miller            =  -1.87      223  |   -1.08 2494 |   -0.79 2371 |  -15.66 2506 |  Lipscomb
2572  Chrishawn Coleman         =  -1.87      224  |   -0.71 2187 |   -1.16 2639 |  -13.60 2406 |  Kansas City
2573  Raegan Starks             =  -1.87      181  |   -0.17 1659 |   -1.70 2882 |  -13.24 2386 |  Tennessee St.
2574  Senoj Jones               =  -1.88      260  |   -1.88 2918 |   -0.00 1555 |  -13.50 2401 |  Little Rock
2575  Amaris Timmons            =  -1.88       86  |   -1.59 2821 |   -0.29 1887 |  -16.04 2531 |  Purdue Fort Wayne
2576  Ella Wedin                =  -1.88      145  |   -0.88 2340 |   -1.00 2523 |  -18.90 2666 |  Saint Mary's (CA)
2577  Ryan Davis                =  -1.89      153  |   -1.02 2444 |   -0.87 2431 |  -17.08 2570 |  Queens (NC)
2578  Niylia Wilkins            =  -1.89       95  |   -1.05 2465 |   -0.84 2414 |  -25.14 2869 |  Norfolk St.
2579  Rylie Beers               =  -1.90      116  |   -1.69 2857 |   -0.21 1784 |  -19.35 2679 |  Belmont
2580  Zoe Mesuch                =  -1.90      320  |   +0.26 1242 |   -2.17 2985 |   -7.37 2029 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Zala Srot                 =  -1.90      189  |   -0.57 2045 |   -1.33 2738 |  -11.87 2317 |  Fordham
2582  Liv Blomkvist             =  -1.91      169  |   -0.97 2412 |   -0.94 2480 |  -15.85 2517 |  Wyoming
2583  Samaria Taylor            =  -1.91       94  |   -1.45 2754 |   -0.46 2039 |  -29.30 2949 |  Morehead St.
2584  Giselle Dogan             =  -1.91      109  |   -0.63 2105 |   -1.28 2712 |  -15.27 2494 |  SIUE
2585  Mya Crawford              =  -1.91      235  |   -1.00 2431 |   -0.91 2456 |  -13.01 2378 |  Drake
2586  Dylande Innocent          =  -1.91      106  |   -0.11 1597 |   -1.80 2904 |  -23.83 2821 |  Presbyterian
2587  Avani Tella               =  -1.92      138  |   -2.53 3042 |   +0.61  917 |   -6.23 1950 |  Mercer
2588  Londyn Walker             =  -1.92      186  |   -1.34 2681 |   -0.58 2165 |  -18.93 2668 |  Alabama St.
2589  Isis Johnson-Musah        =  -1.92      148  |   -1.19 2567 |   -0.73 2314 |  -10.06 2197 |  Charlotte
2590  Katie Criswell            =  -1.92      218  |   -1.14 2531 |   -0.78 2363 |  -13.01 2379 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Raimi McCrary             =  -1.92       84  |   +0.19 1316 |   -2.11 2977 |   -9.49 2168 |  Abilene Christian
2592  Molly Driscoll            =  -1.92      196  |   -0.83 2290 |   -1.10 2593 |  -13.77 2408 |  American
2593  Olivia Johnson            =  -1.93      128  |   -1.70 2863 |   -0.23 1807 |  -18.65 2653 |  UNC Asheville
2594  Alondra Lizama            =  -1.93       90  |   -0.31 1781 |   -1.62 2863 |  -29.33 2950 |  Northern Ariz.
2595  Trista Whitney            =  -1.93       89  |   -0.41 1888 |   -1.52 2815 |  -25.53 2880 |  UMES
2596  Brooklin Dailey           =  -1.93      231  |   -1.45 2749 |   -0.49 2069 |  -10.43 2219 |  Drake
2597  Princess Anderson         =  -1.93      224  |   -1.37 2702 |   -0.56 2147 |  -15.60 2503 |  Grambling
2598  Annika Corcoran           =  -1.94      144  |   -1.37 2697 |   -0.57 2152 |   -8.94 2130 |  Cleveland St.
2599  London Gamble             =  -1.94      194  |   -1.25 2613 |   -0.68 2265 |  -16.78 2560 |  UC Riverside
2600  Ebba Zalamans             =  -1.94      162  |   -0.75 2222 |   -1.19 2659 |  -18.63 2651 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Shayla Cordis             =  -1.94      124  |   -1.13 2519 |   -0.81 2386 |  -25.01 2866 |  Northern Ariz.
2602  Taliah Martin             =  -1.94       87  |   -1.57 2813 |   -0.37 1970 |  -23.74 2815 |  Troy
2603  Jaida Helm                =  -1.94      140  |   -0.49 1986 |   -1.45 2788 |  -28.27 2932 |  Delaware St.
2604  Kylani Rookstool          =  -1.95      300  |   -0.44 1926 |   -1.51 2808 |  -18.78 2659 |  Utah St.
2605  Hannah Smith              =  -1.96      224  |   -0.44 1927 |   -1.52 2812 |  -14.05 2422 |  Troy
2606  Kateri Poole              =  -1.96      138  |   -1.22 2592 |   -0.74 2320 |   +1.72 1305 |  Arkansas
2607  Kenaya Klintman           =  -1.96      231  |   -0.80 2269 |   -1.16 2638 |  -16.17 2538 |  Georgia St.
2608  Kennedy Moore             =  -1.97       96  |   -0.97 2407 |   -1.00 2521 |  -22.30 2767 |  Montana
2609  Anna Becker               =  -1.97      252  |   -1.33 2665 |   -0.64 2227 |  -10.46 2226 |  Drake
2610  Jade Hamilton-Gill        =  -1.97      122  |   -0.80 2268 |   -1.17 2647 |  -25.34 2873 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jalei Pillow              =  -1.98      164  |   +0.06 1433 |   -2.03 2957 |  -15.36 2499 |  FGCU
2612  Wesleigh Fergsuon         =  -1.98      122  |   -0.75 2228 |   -1.22 2683 |  -25.97 2889 |  Mount St. Mary's
2613  Dalanna Carter            =  -1.98      289  |   -0.47 1957 |   -1.51 2810 |   -8.65 2110 |  Old Dominion
2614  Elliott Jessup            =  -1.98      130  |   -1.36 2694 |   -0.62 2203 |  -20.39 2724 |  Alabama St.
2615  Joya Crawford             =  -1.98      192  |   -0.51 2002 |   -1.47 2794 |   -4.17 1788 |  Cincinnati
2616  Azjah Reeves              =  -1.98      175  |   -0.84 2298 |   -1.14 2622 |  -19.86 2705 |  Presbyterian
2617  Jailyn Williams           =  -1.98      207  |   -1.25 2609 |   -0.73 2310 |   -8.28 2082 |  Ga. Southern
2618  Hana Predojevic           =  -1.98      249  |   +0.33 1191 |   -2.31 3013 |  -15.71 2510 |  Campbell
2619  Jarius Powers             =  -1.98      211  |   -1.86 2916 |   -0.13 1712 |  -14.61 2455 |  Lindenwood
2620  Ava Stoller               =  -1.98      292  |   -0.94 2389 |   -1.04 2563 |  -18.48 2643 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Angel Wilkinson           =  -1.99      224  |   -2.20 2991 |   +0.22 1325 |  -13.22 2383 |  Grambling
2622  Kimora Fagan              =  -1.99       81  |   -0.45 1943 |   -1.53 2827 |  -20.40 2725 |  Kansas City
2623  Abby Eller                =  -1.99      100  |   -1.55 2806 |   -0.43 2018 |  -17.23 2583 |  Wofford
2624  Lea Nadolny               =  -1.99      194  |   -2.06 2957 |   +0.07 1477 |   -9.24 2152 |  ULM
2625  Kailee Bransford          =  -1.99      151  |   -0.96 2398 |   -1.03 2555 |  -19.58 2688 |  Akron
2626  Yasmeen Brightwell        =  -2.00      119  |   -0.97 2410 |   -1.03 2552 |  -24.09 2828 |  Presbyterian
2627  Madison Johnson           =  -2.00      173  |   -2.34 3018 |   +0.34 1198 |  -19.81 2701 |  CSU Bakersfield
2628  Brooke Paquette           =  -2.00      247  |   -1.04 2460 |   -0.96 2492 |  -18.59 2650 |  Stonehill
2629  Sol Depetris              =  -2.01      138  |   -0.18 1678 |   -1.82 2912 |   -9.29 2157 |  Bowling Green
2630  Claudia Crespo Sanchez    =  -2.01      161  |   -1.05 2463 |   -0.96 2495 |  -25.49 2879 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Ophir Weintraub           =  -2.01      134  |   -1.61 2834 |   -0.40 1992 |  -27.75 2923 |  FDU
2632  Brooke Murrell            =  -2.02      180  |   -1.19 2570 |   -0.82 2398 |  -20.84 2737 |  Denver
2633  Jessica Woods             =  -2.02      297  |   -0.76 2234 |   -1.26 2698 |  -14.03 2418 |  Campbell
2634  Kamryn McLaurin           =  -2.02      200  |   -1.84 2909 |   -0.19 1760 |  -19.26 2678 |  UTRGV
2635  Julia Webster             =  -2.02      178  |   -1.20 2575 |   -0.82 2399 |  -20.31 2721 |  Stonehill
2636  Paige Lofing              =  -2.02      166  |   -0.61 2079 |   -1.41 2770 |  -13.78 2409 |  Montana
2637  Briana Young              =  -2.03      138  |   -1.35 2691 |   -0.67 2248 |  -11.27 2281 |  Buffalo
2638  Mariah Reed-Jones         =  -2.03      139  |   -1.34 2684 |   -0.69 2267 |  -25.84 2887 |  Mississippi Val.
2639  Petra Bozan               =  -2.03      239  |   -0.24 1719 |   -1.79 2901 |  -15.87 2519 |  Penn St.
2640  Celina Vilcinskas         =  -2.03      152  |   -2.34 3017 |   +0.30 1237 |  -24.54 2850 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jah'Naesia Spiers         =  -2.03       82  |   -1.51 2784 |   -0.53 2111 |  -18.85 2663 |  Mercer
2642  Zhen Verburgt             =  -2.04      201  |   -1.35 2689 |   -0.69 2273 |  -16.02 2529 |  Ball St.
2643  Karly Fischer             =  -2.05      185  |   -1.68 2854 |   -0.37 1965 |  -11.86 2316 |  Marist
2644  Kayla Hopson              =  -2.05      214  |   -0.90 2357 |   -1.15 2634 |  -11.73 2308 |  Quinnipiac
2645  Lexi Primus               =  -2.05      205  |   -0.85 2311 |   -1.20 2665 |  -16.44 2546 |  Lipscomb
2646  Mecca Alexander           =  -2.05       94  |   -0.43 1910 |   -1.62 2862 |  -29.01 2945 |  Cal Poly
2647  Makayla Roberson          =  -2.06      212  |   -1.15 2538 |   -0.90 2453 |  -15.77 2511 |  Samford
2648  Persais Williams          =  -2.06      163  |   -1.38 2705 |   -0.68 2259 |  -21.58 2751 |  Florida A&M
2649  Riley Talbert             =  -2.06      178  |   -0.74 2215 |   -1.32 2730 |  -17.16 2577 |  Kennesaw St.
2650  Josefine Enander          =  -2.06      157  |   -1.07 2483 |   -0.99 2515 |  -14.88 2469 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Gentry Baldwin            =  -2.07      320  |   -0.47 1954 |   -1.60 2854 |  -20.18 2719 |  Oral Roberts
2652  Paula Acin                =  -2.07      126  |   -2.07 2958 |   +0.00 1544 |  -12.74 2360 |  FIU
2653  Shun'teria Anumele        =  -2.07      117  |   -1.33 2672 |   -0.74 2322 |  -24.63 2853 |  Alabama A&M
2654  Erin Edmonds              =  -2.08      189  |   -0.97 2408 |   -1.11 2603 |   -1.76 1593 |  New Hampshire
2655  Skyla Mastronardi         =  -2.08      127  |   -1.22 2589 |   -0.87 2432 |  -10.04 2195 |  William & Mary
2656  Isys Dunphy               =  -2.09       93  |   -1.33 2666 |   -0.76 2343 |  -22.61 2778 |  Central Conn. St.
2657  Cece Bonner               =  -2.09      195  |   -0.42 1903 |   -1.67 2876 |  -15.01 2483 |  Oakland
2658  Elle Snyder               =  -2.09      231  |   -2.02 2949 |   -0.07 1623 |  -10.90 2258 |  Quinnipiac
2659  Asia Wilson               =  -2.09      260  |   -1.03 2450 |   -1.06 2574 |   -8.25 2080 |  Buffalo
2660  Colleen Besachio          =  -2.09      107  |   -0.96 2404 |   -1.13 2614 |  -16.14 2534 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Olivia Poulivaati         =  -2.09      197  |   -0.60 2073 |   -1.49 2799 |  -14.98 2478 |  Nevada
2662  Jasmine Perry             =  -2.10      165  |   -0.18 1665 |   -1.93 2937 |  -14.09 2425 |  Loyola Chicago
2663  Claudia Marina Gonzalez   =  -2.11      193  |   -1.29 2640 |   -0.81 2388 |  -20.86 2738 |  Merrimack
2664  Draya Wacker              =  -2.11      111  |   -0.23 1710 |   -1.88 2929 |  -11.59 2299 |  Weber St.
2665  Haylie Adamski            =  -2.11      252  |   -1.83 2907 |   -0.28 1866 |  -10.20 2203 |  Lafayette
2666  Madison Bush-Lewis        =  -2.11      218  |   -2.45 3030 |   +0.34 1201 |   -7.65 2046 |  Winthrop
2667  Charlese McClendon        =  -2.11      167  |   -1.37 2700 |   -0.74 2329 |  -19.65 2692 |  Alabama St.
2668  Mallory Daly              =  -2.12       76  |   -1.73 2872 |   -0.39 1983 |  -16.29 2540 |  Robert Morris
2669  Evangelia Paulk           =  -2.12       89  |   -0.62 2090 |   -1.50 2803 |   -7.24 2022 |  Iowa St.
2670  Tanavia Turpin            =  -2.12      251  |   -1.59 2822 |   -0.53 2122 |  -12.56 2350 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Saoirse Smart             =  -2.13       99  |   -1.40 2722 |   -0.73 2305 |  -25.38 2875 |  Presbyterian
2672  Kristen Johnson           =  -2.13      147  |   -0.61 2076 |   -1.52 2820 |  -21.81 2753 |  Florida A&M
2673  Missy Nuku                =  -2.14      173  |   -2.51 3040 |   +0.38 1162 |  -14.00 2417 |  Sacred Heart
2674  Susan Fahnbulleh          =  -2.14      166  |   -1.30 2642 |   -0.84 2410 |  -29.02 2946 |  Southeastern La.
2675  Audia Young               =  -2.14       77  |   -0.52 2010 |   -1.62 2861 |  -21.33 2746 |  Charlotte
2676  Merit Innocent            =  -2.14      209  |   -0.29 1764 |   -1.85 2921 |  -28.24 2929 |  Morgan St.
2677  Nisaa Muhammad            =  -2.14      100  |   -1.56 2808 |   -0.59 2173 |  -14.63 2456 |  UT Arlington
2678  Sidney Smith              =  -2.15       97  |   -0.89 2351 |   -1.25 2697 |  -17.46 2597 |  Elon
2679  Jaela Smith               =  -2.15      133  |   -1.06 2475 |   -1.09 2590 |  -29.57 2954 |  Alcorn
2680  Alexa Hocevar             =  -2.16      207  |   -0.81 2276 |   -1.35 2742 |   -6.18 1949 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Mya Mayberry              =  -2.16       98  |   -0.63 2108 |   -1.52 2818 |  -16.31 2541 |  North Florida
2682  Dezuray McGill            =  -2.16      142  |   -1.36 2695 |   -0.80 2376 |  -11.05 2267 |  North Florida
2683  Lauren Gerken             =  -2.16      275  |   -0.73 2211 |   -1.42 2780 |   -3.39 1716 |  Bowling Green
2684  Aitana Rosello Lopez      =  -2.16       76  |   -1.14 2535 |   -1.02 2545 |  -31.48 2987 |  Utah St.
2685  Falon Bedke               =  -2.17       82  |   -2.53 3041 |   +0.36 1173 |   -9.11 2144 |  Chattanooga
2686  Erin Henry                =  -2.17      197  |   -1.35 2686 |   -0.83 2401 |  -10.22 2205 |  ULM
2687  Meja Jägerskog            =  -2.18      101  |   +0.01 1488 |   -2.18 2989 |  -12.82 2367 |  Vermont
2688  Kyera Thornsbury          =  -2.18      201  |   -0.63 2099 |   -1.55 2837 |  -12.77 2364 |  Jacksonville St.
2689  Jordyn Coleman            =  -2.19      112  |   -1.44 2748 |   -0.74 2327 |  -18.81 2660 |  Delaware
2690  Laura Di Stefano          =  -2.19      132  |   -2.01 2946 |   -0.17 1748 |   +2.16 1266 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Charlotte Adams-Lopez     =  -2.19      288  |   -0.66 2130 |   -1.53 2824 |   -6.88 1997 |  Brown
2692  Janiya Murphy             =  -2.19       99  |   -1.33 2667 |   -0.86 2426 |  -33.60 3009 |  Prairie View
2693  Natalia Williams          =  -2.19      121  |   -0.16 1651 |   -2.03 2955 |   -9.92 2190 |  Indiana St.
2694  Liem Bastekar             =  -2.19       79  |   -1.26 2620 |   -0.93 2469 |  -33.43 3006 |  Niagara
2695  Kayla Sullivan            =  -2.20       80  |   -0.66 2128 |   -1.54 2831 |  -26.63 2901 |  Kennesaw St.
2696  Kyra Webb                 =  -2.20      152  |   -1.86 2917 |   -0.34 1939 |  -12.41 2342 |  Hawaii
2697  Lily Esparza              =  -2.20       77  |   -1.04 2459 |   -1.16 2636 |  -33.66 3012 |  Denver
2698  Frode Flos van der Schans =  -2.20      109  |   -1.93 2931 |   -0.27 1862 |  -18.86 2665 |  FIU
2699  Nalah Smith               =  -2.21      176  |   -2.27 3000 |   +0.06 1490 |  -12.91 2372 |  Brown
2700  Asiah Baxter              =  -2.21      160  |   -1.27 2622 |   -0.94 2481 |  -12.66 2355 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Yasmine Djibril           =  -2.21      195  |   -2.37 3022 |   +0.16 1383 |  -10.65 2236 |  Canisius
2702  Alyssa Bowen              =  -2.21      143  |   -0.68 2151 |   -1.53 2821 |  -19.60 2689 |  Utah Tech
2703  Selenay Tanik             =  -2.21      258  |   -0.10 1596 |   -2.11 2975 |  -19.25 2677 |  Charleston So.
2704  Payton Miller             =  -2.21      205  |   -1.24 2604 |   -0.97 2502 |  -20.37 2722 |  Northwestern St.
2705  Kate Donovan              =  -2.21      195  |   -1.35 2687 |   -0.87 2428 |   -4.64 1832 |  NJIT
2706  Cadence Dykstra           =  -2.21      277  |   -2.10 2970 |   -0.11 1687 |  -14.58 2453 |  Lindenwood
2707  TRINITY.BUTLER            =  -2.22      158  |   -1.08 2490 |   -1.14 2619 |  -11.30 2284 |  South Carolina St.
2708  Sumayah McIntosh          =  -2.22      116  |   -2.05 2953 |   -0.18 1751 |  -24.00 2825 |  Alabama A&M
2709  Macy Wike                 =  -2.22       78  |   -0.22 1706 |   -2.00 2951 |  -18.45 2640 |  USC Upstate
2710  Nyah Hardy                =  -2.22      121  |   -1.79 2887 |   -0.43 2016 |  -25.74 2884 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Jakyra Jackson            =  -2.23      208  |   -0.81 2281 |   -1.42 2775 |  -24.18 2835 |  Ark.-Pine Bluff
2712  Mariah Hardy              =  -2.23      154  |   -1.58 2819 |   -0.65 2232 |  -10.85 2252 |  Bucknell
2713  Ashanti Dias              =  -2.24      163  |   -1.22 2591 |   -1.01 2538 |  -23.83 2820 |  Long Beach St.
2714  Gianna Nichols            =  -2.24      223  |   -0.61 2082 |   -1.63 2868 |  -17.95 2623 |  Le Moyne
2715  Miracle Akpotayobo        =  -2.24       87  |   -1.71 2866 |   -0.54 2125 |  -31.22 2983 |  Alabama A&M
2716  Lakresha Edwards          =  -2.24      263  |   -1.24 2602 |   -1.01 2527 |   -8.83 2124 |  Fordham
2717  Avery Simmons             =  -2.25      103  |   -1.08 2492 |   -1.17 2641 |  -12.66 2354 |  Loyola Maryland
2718  Kendall Dykstra           =  -2.25      166  |   -1.06 2473 |   -1.19 2660 |  -19.12 2673 |  Utah Tech
2719  Arene Iyekekpolor         =  -2.25      110  |   -1.19 2569 |   -1.05 2571 |  -30.78 2976 |  Alcorn
2720  Kennedi Alexander         =  -2.25      178  |   -0.83 2293 |   -1.42 2771 |  -20.78 2735 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Sophie Alexander          =  -2.25       91  |   -1.85 2913 |   -0.40 1989 |  -13.25 2388 |  Bowling Green
2722  Lanae Riley               =  -2.25      237  |   -0.64 2113 |   -1.61 2859 |  -18.13 2629 |  Morehead St.
2723  Simran Williams           =  -2.25       92  |   -1.83 2901 |   -0.42 2010 |  -39.15 3049 |  Morgan St.
2724  Sofia Wilson              =  -2.25      189  |   -1.31 2653 |   -0.94 2482 |  -15.95 2525 |  Mercyhurst
2725  Yazmin Edwards            =  -2.25      127  |   -2.04 2951 |   -0.21 1795 |  -11.17 2274 |  UMass Lowell
2726  Aliyah Collins            =  -2.25      257  |   -0.79 2253 |   -1.46 2793 |  -24.66 2854 |  Southeastern La.
2727  Allia von Schlegell       =  -2.26      247  |   -0.96 2401 |   -1.30 2717 |  -13.25 2387 |  Valparaiso
2728  Naima Diawara             =  -2.26      196  |   -0.55 2031 |   -1.71 2884 |  -12.13 2328 |  Detroit Mercy
2729  Amber Howard              =  -2.26      143  |   -1.02 2445 |   -1.23 2688 |  -24.61 2852 |  Coppin St.
2730  Jayden Terry              =  -2.26      218  |   -0.08 1581 |   -2.18 2987 |  -19.45 2684 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Kyori Lloyd               =  -2.26      113  |   -1.48 2770 |   -0.78 2365 |  -23.25 2799 |  UC Riverside
2732  Karris Allen              =  -2.27      234  |   -0.39 1871 |   -1.88 2925 |  -20.68 2733 |  Southeast Mo. St.
2733  Madison Watts             =  -2.27      195  |   -1.60 2828 |   -0.66 2243 |  -24.36 2843 |  Northern Ariz.
2734  Kaitlyn Adams             =  -2.27      214  |   -1.39 2713 |   -0.88 2438 |  -34.21 3017 |  Texas Southern
2735  Maren McKenna             =  -2.27       90  |   -1.62 2837 |   -0.65 2233 |  -19.12 2674 |  Utah Valley
2736  Sophie Buzzard            =  -2.28      236  |   -1.21 2585 |   -1.06 2576 |   -5.23 1873 |  Seattle U
2737  Kenedie Haruna            =  -2.28      168  |   -1.28 2628 |   -1.00 2524 |  -20.39 2723 |  Niagara
2738  Nevaeh Williams           =  -2.28      160  |   -2.09 2962 |   -0.20 1775 |  -26.97 2907 |  Central Mich.
2739  Tre'Miyah Berry           =  -2.29      119  |   -1.45 2750 |   -0.84 2409 |  -19.62 2691 |  UNC Asheville
2740  Sille-Liis Mölder         =  -2.29      152  |   -1.52 2790 |   -0.77 2349 |  -17.92 2622 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Faye Williams             =  -2.29      159  |   -1.62 2836 |   -0.68 2254 |  -26.35 2893 |  Southeast Mo. St.
2742  Johari Hall               =  -2.30      112  |   -0.89 2355 |   -1.40 2764 |  -19.46 2685 |  Lafayette
2743  Jayda Maves               =  -2.30      197  |   -1.70 2861 |   -0.60 2189 |  -13.34 2391 |  North Dakota
2744  Emma Dasovich             =  -2.31      192  |   -1.30 2647 |   -1.01 2528 |  -25.05 2867 |  Northern Ariz.
2745  Danyelle London           =  -2.31       88  |   -1.30 2646 |   -1.01 2536 |   -9.34 2161 |  UIC
2746  Eszter Turi               =  -2.32       98  |   -1.38 2707 |   -0.93 2477 |  -35.42 3025 |  Saint Peter's
2747  Mahogany Cottingham       =  -2.32      121  |   -2.57 3046 |   +0.25 1290 |  -29.85 2961 |  Delaware St.
2748  Taniya Lawson             =  -2.32      168  |   -1.78 2883 |   -0.54 2127 |  -33.87 3013 |  Southern U.
2749  Savannah Davis            =  -2.32      269  |   -0.03 1524 |   -2.30 3010 |  -12.32 2338 |  Tennessee Tech
2750  Avary Brewer              =  -2.33       81  |   -1.51 2785 |   -0.81 2385 |  -29.72 2958 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kaila Richards            =  -2.33       76  |   -0.15 1640 |   -2.18 2988 |  -20.18 2718 |  Bucknell
2752  Chasity Wilson            =  -2.34      188  |   -1.33 2673 |   -1.01 2531 |  -26.07 2891 |  UMES
2753  Nyodie Guerard            =  -2.34      200  |   -2.24 2993 |   -0.10 1673 |  -26.52 2897 |  Mount St. Mary's
2754  Kyleigh Brown             =  -2.35      326  |   -0.39 1874 |   -1.96 2940 |  -17.17 2578 |  Portland St.
2755  Aloni Oliver              =  -2.35      124  |   -0.63 2104 |   -1.72 2886 |  -23.75 2816 |  CSU Bakersfield
2756  Remy Hearn                =  -2.36      185  |   -1.03 2449 |   -1.32 2732 |  -26.63 2900 |  Houston Christian
2757  Sydne Tolbert             =  -2.36      243  |   -0.77 2238 |   -1.59 2852 |   -4.45 1814 |  West Ga.
2758  Julieta Ceja              =  -2.36      296  |   -2.35 3020 |   -0.01 1565 |  -10.21 2204 |  South Alabama
2759  Ava Smith                 =  -2.36      204  |   -0.98 2417 |   -1.38 2755 |  -17.48 2599 |  Utah Tech
2760  Nevaeh Dickman            =  -2.37      312  |   -0.79 2254 |   -1.58 2848 |  -18.85 2664 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Ana Milanovic             =  -2.37       86  |   -1.36 2692 |   -1.01 2540 |  -11.89 2318 |  LMU (CA)
2762  Iva Medugorac             =  -2.37      281  |   -1.54 2800 |   -0.83 2400 |  -19.81 2702 |  Charleston So.
2763  Irene Asensio Mañosa      =  -2.37      116  |   -1.44 2746 |   -0.93 2473 |  -17.59 2609 |  Ohio
2764  Caroline Eaglin           =  -2.37      130  |   -1.35 2685 |   -1.03 2550 |  -28.09 2928 |  Northern Ky.
2765  Janessa Williams          =  -2.38      260  |   -1.25 2614 |   -1.12 2609 |  -14.35 2442 |  LIU
2766  Makylah Moore             =  -2.38      253  |   -0.79 2258 |   -1.59 2851 |  -22.61 2776 |  UMES
2767  Kaliya Perry              =  -2.38      233  |   -1.21 2577 |   -1.18 2651 |  -24.13 2833 |  UMES
2768  Tea Cleante               =  -2.39      130  |   -2.45 3031 |   +0.06 1493 |   -4.36 1806 |  Kansas St.
2769  Sana'a Garrett            =  -2.39      183  |   -1.39 2710 |   -1.01 2529 |  -19.94 2710 |  Norfolk St.
2770  Hailey Buckman            =  -2.39      265  |   -0.76 2235 |   -1.63 2866 |  -21.34 2747 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Evelyn Tounkara           =  -2.40      275  |   -1.33 2669 |   -1.07 2582 |  -15.08 2489 |  Saint Mary's (CA)
2772  Jailynn Clayton           =  -2.40      249  |   -1.83 2900 |   -0.57 2154 |  -22.70 2782 |  UMES
2773  Aretha Linger             =  -2.40      226  |   -0.89 2356 |   -1.51 2809 |  -20.07 2715 |  Presbyterian
2774  Liz Udeze                 =  -2.41      138  |   -0.10 1595 |   -2.31 3012 |  -17.37 2591 |  Hawaii
2775  Tove Caesar               =  -2.41      198  |   -1.04 2455 |   -1.37 2750 |  -24.18 2836 |  Houston Christian
2776  Cici Hernandez            =  -2.41      205  |   -0.28 1753 |   -2.13 2981 |  -15.26 2493 |  Mercyhurst
2777  Kendal Robinson           =  -2.42      145  |   -1.25 2606 |   -1.17 2645 |  -12.14 2331 |  Wichita St.
2778  Kayla Martin              =  -2.42      185  |   -1.97 2936 |   -0.45 2030 |  -17.84 2619 |  Gardner-Webb
2779  Gracie Kelsey             =  -2.42      204  |   -0.01 1513 |   -2.41 3026 |  -12.97 2375 |  New Mexico
2780  Kaylee Ward               =  -2.42      155  |   -0.58 2058 |   -1.84 2917 |  -26.52 2896 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Avery Blue                =  -2.43       95  |   -1.61 2832 |   -0.82 2395 |  -34.92 3024 |  Wagner
2782  Tyla Heard                =  -2.43      243  |   -1.16 2546 |   -1.27 2710 |  -18.65 2652 |  Akron
2783  Jamaria Freeman           =  -2.43      232  |   -1.83 2908 |   -0.60 2186 |  -15.71 2508 |  UNC Asheville
2784  Laura Vera Ramirez        =  -2.44      256  |   -1.42 2737 |   -1.02 2542 |  -11.69 2306 |  New Haven
2785  Dalayja Hurt-Floyd        =  -2.45      147  |   -1.63 2840 |   -0.83 2402 |  -37.97 3043 |  Southern U.
2786  Mia Jordan                =  -2.46      150  |   -1.83 2903 |   -0.63 2207 |  -14.98 2479 |  Fla. Atlantic
2787  Taylor Swanson            =  -2.46      173  |   -1.77 2880 |   -0.69 2268 |  -19.71 2695 |  UC Riverside
2788  Karen Nimo                =  -2.46      220  |   -1.04 2458 |   -1.42 2774 |  -24.41 2847 |  Coppin St.
2789  Tyra Taylor               =  -2.47      222  |   -1.37 2699 |   -1.10 2601 |  -23.37 2801 |  Ark.-Pine Bluff
2790  Amira Ofunniyin           =  -2.49      145  |   -1.81 2893 |   -0.68 2253 |  -19.39 2681 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Deniya Thornton           =  -2.49      174  |   -1.90 2921 |   -0.59 2182 |  -34.82 3023 |  Southern U.
2792  Tahjae Hawes              =  -2.50      141  |   -0.89 2349 |   -1.61 2856 |  -13.26 2389 |  Bethune-Cookman
2793  Layke Fields              =  -2.51       94  |   -2.25 2997 |   -0.26 1843 |  -24.10 2831 |  Mercyhurst
2794  Kaelyn Flowers            =  -2.51      180  |   -0.84 2300 |   -1.67 2879 |  -16.61 2553 |  Kennesaw St.
2795  Amaya Harris              =  -2.51      227  |   -1.34 2680 |   -1.17 2644 |  -24.40 2846 |  N.C. Central
2796  Sydney Piekny             =  -2.51      166  |   -0.67 2143 |   -1.84 2916 |  -15.97 2526 |  North Dakota
2797  Armanda Sindalawa         =  -2.53      204  |   -1.48 2768 |   -1.05 2567 |   -7.58 2039 |  UTEP
2798  Addison Melton            =  -2.53      227  |   +0.38 1159 |   -2.90 3067 |  -15.01 2482 |  Tennessee St.
2799  Rayne Durant              =  -2.53      216  |   -1.65 2846 |   -0.88 2439 |   -9.96 2191 |  Howard
2800  JADORE.HAYES.HAYES        =  -2.53      163  |   -1.05 2462 |   -1.49 2797 |  -13.92 2412 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Simone Pugh-Greaves       =  -2.54       84  |   -2.38 3023 |   -0.16 1735 |  -28.25 2930 |  New Haven
2802  Nandinkhusel Nyamjav      =  -2.54      230  |   -0.73 2209 |   -1.81 2906 |  -17.38 2593 |  Tennessee St.
2803  Adlee Blacklock           =  -2.54      288  |   -0.79 2257 |   -1.75 2894 |  -14.48 2448 |  San Jose St.
2804  Ebony Taylor-Smith        =  -2.54      179  |   -0.47 1961 |   -2.07 2964 |  -24.11 2832 |  Long Beach St.
2805  Amaya Shaw                =  -2.55      160  |   -1.61 2833 |   -0.94 2486 |  -19.82 2704 |  UNC Asheville
2806  Kenadi Banks              =  -2.55      119  |   -0.90 2362 |   -1.65 2873 |  -37.43 3039 |  N.C. Central
2807  Ella Meabon               =  -2.56      215  |   -1.76 2879 |   -0.80 2377 |  -10.58 2232 |  Colgate
2808  Nikki Stanic              =  -2.56      146  |   -0.95 2395 |   -1.61 2855 |  -24.01 2826 |  Houston Christian
2809  Dejah Morris              =  -2.57      133  |   -1.66 2851 |   -0.91 2460 |  -39.15 3048 |  Texas Southern
2810  Talia Harris              =  -2.57      180  |   -1.76 2877 |   -0.82 2391 |  -14.21 2432 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Olivia Alvarez            =  -2.57      291  |   -1.07 2486 |   -1.50 2804 |  -12.91 2373 |  Maine
2812  Jayla Koser               =  -2.58      180  |   -1.27 2627 |   -1.31 2722 |  -28.80 2940 |  Mount St. Mary's
2813  Olivia Smith              =  -2.58      295  |   -0.50 1993 |   -2.09 2967 |  -18.22 2631 |  UT Martin
2814  Heidi Smith               =  -2.58      282  |   -1.53 2794 |   -1.06 2573 |  -17.29 2589 |  Morehead St.
2815  Myla Benton               =  -2.58      105  |   -1.41 2731 |   -1.17 2648 |  -13.24 2385 |  Temple
2816  Samari Taylor             =  -2.59      228  |   -1.41 2734 |   -1.18 2650 |  -25.56 2881 |  Coppin St.
2817  Avril Smith               =  -2.59      216  |   -0.34 1814 |   -2.26 3003 |  -14.09 2424 |  Omaha
2818  Jayleen Jones             =  -2.60      148  |   -1.05 2467 |   -1.55 2836 |  -27.23 2909 |  Coppin St.
2819  Taylor Donaldson          =  -2.60      188  |   -1.23 2597 |   -1.37 2749 |  -17.45 2596 |  Wyoming
2820  Anja Bukvic               =  -2.60      135  |   -1.06 2474 |   -1.55 2835 |  -11.20 2276 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Dasia Hyams               =  -2.61      255  |   -1.28 2633 |   -1.33 2733 |  -23.20 2798 |  Houston Christian
2822  Madison Butcher           =  -2.61      116  |   -1.60 2827 |   -1.01 2535 |  -29.85 2960 |  Cal Poly
2823  Peyton Wohlford           =  -2.62      108  |   -1.69 2859 |   -0.93 2467 |  -21.99 2759 |  Wyoming
2824  Peyton Olufson            =  -2.62      116  |   -0.69 2161 |   -1.93 2938 |  -10.36 2214 |  Saint Louis
2825  Teagan Colvin             =  -2.62      318  |   -1.32 2662 |   -1.30 2720 |  -18.11 2628 |  Portland St.
2826  Cristen Carter            =  -2.62      178  |   -2.29 3004 |   -0.33 1927 |  -21.85 2755 |  Penn St.
2827  Chloe Sisco               =  -2.63      143  |   -1.61 2830 |   -1.03 2549 |  -24.36 2842 |  Chicago St.
2828  Aaliyah Youngblood        =  -2.64      265  |   -0.61 2080 |   -2.03 2956 |   -1.30 1559 |  Indiana St.
2829  Carla Subirats            =  -2.64      201  |   -1.83 2899 |   -0.82 2394 |   -8.60 2108 |  UMass Lowell
2830  Teniesha Clarke           =  -2.65      153  |   -0.55 2030 |   -2.10 2972 |  -22.97 2791 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Eryn McKinzie             =  -2.65      179  |   -0.87 2324 |   -1.79 2899 |  -30.10 2967 |  Southeastern La.
2832  Grace Okih                =  -2.66      112  |   -0.89 2348 |   -1.77 2898 |  -29.90 2962 |  Wright St.
2833  Tocarra Johnson           =  -2.66       96  |   -1.76 2878 |   -0.91 2457 |  -18.49 2646 |  Winthrop
2834  Lauren Walker             =  -2.67      106  |   -1.52 2789 |   -1.15 2627 |  -25.08 2868 |  UNI
2835  Katarina Veljovic         =  -2.67      192  |   -1.51 2786 |   -1.16 2637 |  -27.51 2918 |  Niagara
2836  Mariam Alowonle           =  -2.67       92  |   -2.11 2973 |   -0.57 2150 |  -32.98 3002 |  Grambling
2837  Kati Ollilainen           =  -2.69      243  |   -2.02 2948 |   -0.67 2246 |  -14.59 2454 |  Wyoming
2838  Lina Fimbo                =  -2.69      196  |   -1.14 2533 |   -1.55 2834 |  -20.51 2727 |  UTRGV
2839  Eli Clark                 =  -2.69      226  |   -1.29 2635 |   -1.40 2762 |  -19.20 2676 |  Le Moyne
2840  Victoria Baker            =  -2.69      234  |   -0.89 2347 |   -1.81 2905 |  -20.58 2731 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Laura Martinez            =  -2.69      196  |   -0.29 1760 |   -2.40 3022 |  -22.09 2762 |  McNeese
2842  Sophia Georgiades         =  -2.70      247  |   -1.28 2632 |   -1.42 2772 |  -12.67 2356 |  Boston U.
2843  Camryn Golston            =  -2.70      203  |   +0.16 1331 |   -2.86 3064 |  -12.45 2344 |  South Alabama
2844  Stella Allison            =  -2.70      198  |   -1.65 2848 |   -1.05 2569 |  -25.33 2872 |  Northwestern St.
2845  Jawelle Daquin            =  -2.71      122  |   -1.99 2939 |   -0.71 2293 |  -36.76 3035 |  Central Mich.
2846  Ava Black                 =  -2.71      246  |   -1.26 2617 |   -1.45 2787 |  -17.48 2600 |  Penn St.
2847  Keanna Coburn             =  -2.71      137  |   -1.60 2825 |   -1.12 2608 |  -29.53 2953 |  Mississippi Val.
2848  ADENA.WEBSTER             =  -2.71      307  |   -1.52 2791 |   -1.19 2661 |  -11.49 2298 |  South Carolina St.
2849  Lily Deng Lual            =  -2.71       96  |   -2.05 2955 |   -0.67 2245 |  -38.97 3046 |  Niagara
2850  Rylan Buschell            =  -2.73      166  |   -2.10 2967 |   -0.63 2211 |  -34.26 3019 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Tyler Jones               =  -2.73      172  |   -1.27 2625 |   -1.46 2790 |  -25.36 2874 |  UT Martin
2852  Konstantina Mantziori     =  -2.73      189  |   -1.39 2709 |   -1.35 2743 |  -18.50 2648 |  Lindenwood
2853  Kambili Nelson            =  -2.74      115  |   -1.52 2787 |   -1.22 2680 |  -29.95 2963 |  Mississippi Val.
2854  Iriona Gravley            =  -2.74      126  |   -1.57 2812 |   -1.17 2642 |  -33.25 3004 |  FDU
2855  Alexis Swillis            =  -2.75      200  |   -1.74 2873 |   -1.01 2539 |  -17.36 2590 |  Nevada
2856  Abby Price                =  -2.76      145  |   -1.55 2804 |   -1.20 2673 |  -22.45 2772 |  Maine
2857  Olivia Borsutzki          =  -2.76      217  |   -2.29 3006 |   -0.46 2043 |  -23.59 2806 |  Merrimack
2858  Laia Monclova             =  -2.76      248  |   -1.20 2574 |   -1.57 2843 |  -20.28 2720 |  Denver
2859  Sara Basaran              =  -2.77      217  |   -0.97 2413 |   -1.80 2902 |  -26.76 2903 |  Northern Ky.
2860  Erica Hall                =  -2.78      213  |   -1.15 2541 |   -1.62 2864 |  -16.85 2563 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Jada Bates                =  -2.79      212  |   -1.35 2690 |   -1.44 2785 |  -18.91 2667 |  N.C. A&T
2862  Demya Porter              =  -2.79      152  |   -1.52 2788 |   -1.27 2709 |  -32.69 2999 |  Southern U.
2863  Candela Garcia-Escribano  =  -2.79      265  |   -2.83 3055 |   +0.04 1519 |  -19.49 2686 |  Stetson
2864  Chloe Gannon              =  -2.82      163  |   -1.09 2497 |   -1.73 2892 |  -23.73 2812 |  Southern Ind.
2865  Aaliyah Baldwin           =  -2.82      213  |   -1.55 2805 |   -1.27 2705 |  -19.81 2703 |  Georgia St.
2866  Lexi Salazar              =  -2.82      162  |   -0.84 2299 |   -1.98 2949 |  -17.08 2569 |  American
2867  Kaylynn Janes             =  -2.83      134  |   -2.60 3047 |   -0.23 1812 |  -24.15 2834 |  UNI
2868  Aaliyah Smith             =  -2.83      219  |   -0.70 2175 |   -2.13 2980 |  -24.35 2841 |  Northern Ariz.
2869  Lila Posthuma             =  -2.83      174  |   -1.26 2615 |   -1.57 2847 |  -12.13 2329 |  Bradley
2870  Danaeja Romero- Ah Sam    =  -2.84      222  |   -1.51 2783 |   -1.33 2737 |  -22.61 2777 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  LeAire Nicks              =  -2.85      125  |   -2.15 2982 |   -0.71 2291 |  -25.71 2883 |  Norfolk St.
2872  Diamond Fields            =  -2.87      109  |   -1.74 2875 |   -1.13 2617 |  -15.89 2520 |  St. Bonaventure
2873  Yasmyn Palmer             =  -2.87      221  |   -1.37 2698 |   -1.51 2805 |  -24.44 2848 |  Ark.-Pine Bluff
2874  Alecia Doyle              =  -2.88      182  |   -2.10 2969 |   -0.78 2358 |  -12.14 2330 |  NIU
2875  Praise Matthews           =  -2.89      108  |   -2.62 3050 |   -0.27 1851 |  -28.96 2943 |  Le Moyne
2876  Gabby Sweeney             =  -2.89      169  |   -2.30 3009 |   -0.59 2181 |  -14.79 2464 |  Rider
2877  Noemi Arvai               =  -2.89      234  |   -1.37 2703 |   -1.52 2813 |  -23.74 2813 |  Long Beach St.
2878  Paris Locke               =  -2.89      200  |   -1.55 2803 |   -1.34 2741 |  -20.17 2717 |  N.C. A&T
2879  CC Quigley                =  -2.89       87  |   -2.30 3008 |   -0.60 2183 |  -29.01 2944 |  Lipscomb
2880  Kayten Donley             =  -2.90      347  |   -0.90 2358 |   -2.01 2953 |  -21.21 2744 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Anaja Hall                =  -2.91      105  |   -2.00 2943 |   -0.91 2461 |  -47.92 3072 |  Southern U.
2882  Aliza Murray              =  -2.92      150  |   -2.51 3039 |   -0.41 1998 |  -29.64 2955 |  UMES
2883  Nseije Ortiz              =  -2.92      169  |   -1.29 2637 |   -1.63 2869 |  -22.72 2783 |  CSU Bakersfield
2884  Mikayla Taborn            =  -2.92      130  |   -1.91 2925 |   -1.01 2532 |  -22.89 2788 |  Campbell
2885  Olivia Hilliard           =  -2.93      126  |   -1.39 2711 |   -1.54 2830 |  -19.90 2707 |  East Carolina
2886  Jaida Cameron             =  -2.93      163  |   -1.52 2792 |   -1.40 2761 |  -27.04 2908 |  UMES
2887  Mireia Jurado             =  -2.95      207  |   -1.10 2503 |   -1.85 2920 |  -15.00 2481 |  Loyola Chicago
2888  Safiyah Sugapong          =  -2.95       94  |   -1.94 2932 |   -1.00 2526 |  -30.51 2975 |  Denver
2889  Emerson Thompson          =  -2.95      215  |   -1.08 2489 |   -1.88 2927 |  -18.67 2655 |  Campbell
2890  Maria Kealy               =  -2.96      149  |   -0.86 2316 |   -2.10 2974 |  -17.18 2580 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Mihjae Hayes              =  -2.97      284  |   -1.56 2807 |   -1.41 2768 |  -28.62 2935 |  Morgan St.
2892  Jasmine Felton            =  -2.98      334  |   -0.84 2303 |   -2.13 2982 |  -15.17 2491 |  Campbell
2893  Zoe Newland               =  -2.98      250  |   -1.00 2427 |   -1.98 2947 |  -22.58 2775 |  Southeast Mo. St.
2894  Solene Jackson            =  -2.98      119  |   -2.35 3019 |   -0.63 2216 |  -22.21 2764 |  Jacksonville St.
2895  Karrell Greene            =  -3.00       82  |   -1.39 2714 |   -1.61 2858 |  -35.72 3031 |  Alabama St.
2896  Kiyla Fowler              =  -3.01      157  |   -1.58 2818 |   -1.43 2783 |  -28.37 2933 |  Mount St. Mary's
2897  Hana Abdel Aal            =  -3.04      144  |   -1.43 2740 |   -1.61 2857 |  -34.28 3020 |  Bellarmine
2898  Favour Anyaele            =  -3.04      182  |   -2.56 3044 |   -0.48 2061 |  -23.13 2795 |  Stetson
2899  Sydney Postell            =  -3.05       81  |   -1.31 2655 |   -1.73 2890 |  -39.09 3047 |  Le Moyne
2900  Grace Lanier              =  -3.05      270  |   -1.19 2571 |   -1.86 2923 |  -19.81 2700 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Jah'Nae Stevens           =  -3.05      100  |   -0.88 2341 |   -2.17 2986 |  -26.47 2894 |  Central Conn. St.
2902  Lauren Nelson             =  -3.05      125  |   -1.37 2701 |   -1.68 2880 |  -35.45 3026 |  Alcorn
2903  Ebere Egbirika            =  -3.07      138  |   -1.43 2741 |   -1.63 2870 |  -31.05 2979 |  Saint Peter's
2904  Ella Pelletier            =  -3.07      268  |   -0.83 2289 |   -2.25 3001 |  -21.05 2743 |  Stonehill
2905  Marley Jeffers            =  -3.10      214  |   -2.62 3049 |   -0.48 2067 |  -28.82 2941 |  UMES
2906  Phoena Dadson             =  -3.10      111  |   -1.83 2906 |   -1.27 2707 |  -35.71 3029 |  Stonehill
2907  Blessing Teamer           =  -3.11      116  |   -1.85 2915 |   -1.26 2699 |  -27.26 2911 |  Little Rock
2908  Asha Walker               =  -3.12      101  |   -2.08 2960 |   -1.04 2557 |  -30.85 2977 |  A&M-Corpus Christi
2909  Daniella Matus            =  -3.12      130  |   -1.17 2552 |   -1.96 2942 |  -20.52 2728 |  Delaware
2910  Alana Shields             =  -3.13       87  |   -0.62 2092 |   -2.51 3036 |  -46.07 3070 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Taryn Thompson            =  -3.13      133  |   -2.20 2989 |   -0.93 2476 |  -23.88 2822 |  Gardner-Webb
2912  Nicole Willardson         =  -3.14      179  |   -1.56 2811 |   -1.57 2846 |   -9.25 2154 |  Weber St.
2913  Agatha Agba               =  -3.14      127  |   -1.58 2820 |   -1.56 2841 |  -32.98 3003 |  Wagner
2914  Valentina Vrcan           =  -3.15      228  |   -1.29 2641 |   -1.85 2922 |  -14.89 2470 |  Central Conn. St.
2915  Lamaria Estridge          =  -3.16      193  |   -0.63 2102 |   -2.53 3039 |  -24.09 2830 |  Saint Peter's
2916  Megan Sias                =  -3.16      185  |   -0.62 2086 |   -2.54 3043 |  -27.28 2912 |  Stonehill
2917  Leah Bullard              =  -3.16      127  |   -2.12 2976 |   -1.04 2564 |  -30.87 2978 |  Northern Ariz.
2918  CHASE.THOMAS              =  -3.16      313  |   -2.10 2968 |   -1.06 2575 |  -10.35 2213 |  South Carolina St.
2919  Amy Pateman               =  -3.16       98  |   -1.56 2810 |   -1.60 2853 |  -30.49 2973 |  UC Riverside
2920  Ruzgar Christina Boyle    =  -3.16      112  |   -1.88 2919 |   -1.28 2713 |  -20.92 2740 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Delaney Cooper            =  -3.18      138  |   -1.91 2924 |   -1.27 2708 |  -31.08 2980 |  Coppin St.
2922  Makayla Legette           =  -3.19      220  |   -1.63 2841 |   -1.55 2839 |  -18.37 2638 |  Gardner-Webb
2923  Lihi Azouri               =  -3.19      169  |   -0.99 2425 |   -2.20 2993 |  -20.71 2734 |  Saint Mary's (CA)
2924  Hannah Fields             =  -3.20      217  |   -2.47 3032 |   -0.73 2317 |  -26.66 2902 |  Houston Christian
2925  Hedda Hakanson            =  -3.20      121  |   -2.16 2984 |   -1.04 2558 |  -14.66 2458 |  UMass Lowell
2926  Natalie Huff              =  -3.21      217  |   -0.47 1964 |   -2.73 3059 |  -27.47 2917 |  Southeastern La.
2927  Summer Davis              =  -3.22      226  |   -1.99 2938 |   -1.23 2687 |  -30.15 2968 |  Central Mich.
2928  Sophia Zufelt             =  -3.23      200  |   -1.31 2649 |   -1.92 2934 |  -20.56 2730 |  Utah Tech
2929  Reese Roggenburk          =  -3.23      202  |   -2.05 2954 |   -1.18 2654 |  -24.74 2858 |  Stonehill
2930  Jada Landers              =  -3.23      179  |   -2.48 3034 |   -0.75 2331 |  -35.55 3027 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Raven LeXander            =  -3.23      149  |   -2.49 3035 |   -0.74 2328 |  -24.55 2851 |  Stetson
2932  Avery Kelley              =  -3.23      286  |   -1.11 2508 |   -2.12 2979 |  -21.00 2742 |  Evansville
2933  Somah Kamara              =  -3.24      282  |   -0.70 2174 |   -2.53 3040 |  -17.63 2611 |  Tennessee St.
2934  Kayla Lindsey             =  -3.24      195  |   -2.60 3048 |   -0.64 2223 |  -14.87 2467 |  ULM
2935  Mia Smith                 =  -3.24      125  |   -0.90 2366 |   -2.34 3015 |  -29.16 2948 |  Lipscomb
2936  Laila Hankerson           =  -3.25      153  |   -2.32 3013 |   -0.93 2470 |  -17.60 2610 |  Colgate
2937  Jordan Jackson            =  -3.26      243  |   -1.04 2456 |   -2.21 2996 |  -24.74 2859 |  Houston Christian
2938  Madison Holden            =  -3.26      245  |   -0.83 2291 |   -2.43 3028 |  -16.94 2567 |  Grambling
2939  Nina Višnjevac            =  -3.27      166  |   -0.35 1824 |   -2.92 3068 |  -19.99 2711 |  American
2940  Morgan Boyd               =  -3.27      140  |   -0.86 2322 |   -2.40 3021 |  -27.58 2919 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Maddy Tauro               =  -3.27       85  |   -2.14 2981 |   -1.12 2611 |  -45.55 3068 |  Cal Poly
2942  Lucia Chico Fernandez     =  -3.28       91  |   -1.31 2650 |   -1.98 2946 |  -41.65 3062 |  Long Beach St.
2943  Bailey Burns              =  -3.28      174  |   -2.70 3053 |   -0.58 2167 |  -41.22 3058 |  Texas Southern
2944  Gaia Castelli             =  -3.29      198  |   -0.88 2344 |   -2.41 3024 |  -29.36 2951 |  Northern Ky.
2945  Marianah Achol            =  -3.30      210  |   -2.12 2975 |   -1.19 2657 |  -39.39 3050 |  Texas Southern
2946  Telynn Lee-Rose           =  -3.30      259  |   -1.90 2922 |   -1.40 2763 |  -26.12 2892 |  Mississippi Val.
2947  LaNicia Parker            =  -3.31      237  |   -1.96 2935 |   -1.35 2744 |  -18.48 2644 |  UNC Asheville
2948  Gabrielle Edo             =  -3.32      190  |   -1.83 2902 |   -1.49 2798 |  -34.22 3018 |  LSU New Orleans
2949  Sophia Ross               =  -3.33       96  |   -1.92 2926 |   -1.41 2765 |  -28.90 2942 |  UNC Asheville
2950  Kristen Kelly             =  -3.33      254  |   -2.42 3027 |   -0.91 2458 |  -22.83 2786 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Payton Futch              =  -3.33      168  |   -2.09 2963 |   -1.25 2693 |  -21.84 2754 |  Little Rock
2952  Avari Berry               =  -3.33      317  |   -1.44 2745 |   -1.90 2930 |  -17.26 2587 |  McNeese
2953  Elena Bertrand            =  -3.34      138  |   -2.11 2974 |   -1.24 2689 |  -22.79 2784 |  Lipscomb
2954  Sydney Huskey             =  -3.35       83  |   -1.56 2809 |   -1.79 2900 |  -41.36 3061 |  LIU
2955  Jordan Brooks             =  -3.35      150  |   -1.85 2912 |   -1.51 2807 |  -24.09 2829 |  Gardner-Webb
2956  Krystal Haddock           =  -3.35      227  |   -2.09 2964 |   -1.26 2704 |  -22.37 2769 |  Presbyterian
2957  Kennedy Coles             =  -3.36      170  |   -1.40 2724 |   -1.96 2943 |  -27.97 2926 |  Niagara
2958  Neta Mayshar              =  -3.37      111  |   -1.65 2845 |   -1.72 2887 |  -18.78 2658 |  Vermont
2959  Karmen McDuffie           =  -3.37       88  |   -1.39 2712 |   -1.98 2948 |  -42.59 3064 |  Mount St. Mary's
2960  Joy Osigwe                =  -3.37      123  |   -1.12 2518 |   -2.25 3002 |  -25.44 2876 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Annarose Tyre             =  -3.37      290  |   -0.57 2049 |   -2.80 3061 |  -17.56 2605 |  West Florida
2962  Shania Nichols            =  -3.38      182  |   -1.41 2728 |   -1.97 2944 |  -18.69 2657 |  Kennesaw St.
2963  Jade Campbell             =  -3.38      130  |   -1.85 2911 |   -1.53 2825 |  -36.67 3034 |  Niagara
2964  Tajenae Gooden            =  -3.38      238  |   -0.42 1898 |   -2.96 3071 |  -34.57 3022 |  LSU New Orleans
2965  Jadaya Branch             =  -3.39      248  |   -0.80 2271 |   -2.58 3045 |  -29.72 2957 |  LSU New Orleans
2966  Erin Maguire              =  -3.39      121  |   -1.18 2562 |   -2.21 2995 |  -28.07 2927 |  UTRGV
2967  Marina Artero             =  -3.41      272  |   -2.02 2950 |   -1.39 2757 |  -21.99 2758 |  Evansville
2968  Lillian Merow             =  -3.42       94  |   -0.70 2167 |   -2.72 3056 |  -47.41 3071 |  Southeastern La.
2969  Sarah Hurley              =  -3.42      183  |   -0.73 2202 |   -2.69 3054 |  -13.98 2414 |  Cleveland St.
2970  Clara Glad                =  -3.43      293  |   -2.20 2987 |   -1.24 2692 |  -22.33 2768 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Dessirae Ulmer            =  -3.45       89  |   -1.08 2493 |   -2.37 3016 |  -42.86 3065 |  Cal Poly
2972  Taziya Harris             =  -3.46      140  |   -1.15 2542 |   -2.30 3011 |  -28.63 2936 |  Alabama A&M
2973  Vanessa Wimberly          =  -3.47      222  |   -1.70 2864 |   -1.76 2897 |  -22.41 2770 |  Alabama A&M
2974  Nicora Patrick            =  -3.47      132  |   -2.00 2940 |   -1.48 2795 |  -22.42 2771 |  Central Conn. St.
2975  Breana Delaney            =  -3.48      215  |   -1.67 2853 |   -1.80 2903 |  -24.82 2862 |  Stonehill
2976  Iva Cholakoska            =  -3.48      213  |   -1.82 2897 |   -1.66 2874 |  -28.42 2934 |  Charleston So.
2977  Nahia Esnaola             =  -3.48      132  |   -1.81 2891 |   -1.67 2877 |  -34.20 3016 |  Wagner
2978  Yar Manyiel               =  -3.49      112  |   -2.44 3029 |   -1.05 2568 |  -33.90 3014 |  Southeast Mo. St.
2979  Asia Keels                =  -3.52      172  |   -2.27 3002 |   -1.25 2695 |  -23.94 2824 |  Norfolk St.
2980  Leigha Acoff              =  -3.52      126  |   -1.70 2865 |   -1.82 2908 |  -37.14 3036 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Kailyn Berry              =  -3.53      196  |   -1.49 2772 |   -2.04 2958 |  -27.33 2914 |  Long Beach St.
2982  Katie Leonard             =  -3.57      182  |   -1.29 2636 |   -2.28 3009 |  -18.36 2637 |  Cornell
2983  Dacarra Ward              =  -3.57      231  |   -1.46 2761 |   -2.11 2976 |  -25.29 2871 |  Southeast Mo. St.
2984  Sophia Priestley          =  -3.59      155  |   -2.32 3015 |   -1.26 2702 |  -31.90 2990 |  Wagner
2985  Chloe Crawford            =  -3.59      148  |   -1.89 2920 |   -1.71 2883 |  -37.31 3038 |  N.C. Central
2986  Kate Allard               =  -3.62      280  |   -0.66 2138 |   -2.95 3070 |  -13.59 2405 |  Boston U.
2987  Ahmani Klabunde           =  -3.62      184  |   -1.19 2573 |   -2.43 3029 |  -20.08 2716 |  Queens (NC)
2988  Kalise Hill               =  -3.63      226  |   -0.90 2363 |   -2.73 3057 |  -28.26 2931 |  UMES
2989  Shaniyah McCarthy         =  -3.65      127  |   -1.19 2568 |   -2.46 3033 |  -32.75 3000 |  Florida A&M
2990  Keelie Kronberger         =  -3.66      231  |   -1.38 2706 |   -2.28 3006 |  -24.97 2864 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Lenora Nkangwen           =  -3.66      119  |   -1.92 2927 |   -1.74 2893 |  -40.18 3052 |  Mount St. Mary's
2992  Skylah Kemp               =  -3.66      198  |   -1.45 2752 |   -2.21 2997 |  -29.99 2964 |  Delaware St.
2993  Sophie Locatelli          =  -3.69      287  |   -3.09 3065 |   -0.60 2187 |  -19.69 2693 |  Stetson
2994  Indiya Bowen              =  -3.70      281  |   -1.62 2839 |   -2.07 2966 |  -24.73 2857 |  Ark.-Pine Bluff
2995  Corynne Hauser            =  -3.70      156  |   -1.12 2511 |   -2.59 3046 |  -18.67 2656 |  Kent St.
2996  DeAvion Wilson            =  -3.70      284  |   -1.17 2551 |   -2.54 3041 |  -34.47 3021 |  Texas Southern
2997  Gianna Ericksen           =  -3.71      203  |   -2.29 3005 |   -1.41 2767 |  -35.57 3028 |  LSU New Orleans
2998  Michaela Bogans           =  -3.73      245  |   -3.26 3069 |   -0.47 2052 |  -37.91 3042 |  Texas Southern
2999  Sierra Chambers           =  -3.73      248  |   -1.64 2844 |   -2.09 2968 |  -17.26 2588 |  Nevada
3000  Jamie Kent                =  -3.73      249  |   -1.53 2797 |   -2.19 2992 |  -23.75 2817 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Molly Masingale           =  -3.74      287  |   -2.20 2988 |   -1.54 2833 |  -14.11 2428 |  Wofford
3002  Cadence Johnson           =  -3.74      144  |   -1.82 2896 |   -1.92 2936 |  -22.05 2761 |  UAlbany
3003  Keona McGee               =  -3.74      255  |   -1.19 2572 |   -2.55 3044 |  -24.36 2844 |  Chicago St.
3004  Rosie Akot                =  -3.77      127  |   -2.69 3052 |   -1.07 2583 |  -35.83 3033 |  Long Beach St.
3005  Laura Ring                =  -3.77      197  |   -1.25 2611 |   -2.52 3038 |  -16.07 2532 |  Manhattan
3006  Kaylie Carr               =  -3.79      117  |   -2.20 2990 |   -1.58 2850 |  -41.21 3057 |  Prairie View
3007  Natalie Barnes            =  -3.81      159  |   -1.74 2874 |   -2.07 2963 |  -26.78 2904 |  Samford
3008  Aunyai' Deere             =  -3.81      231  |   -2.00 2941 |   -1.81 2907 |  -24.48 2849 |  Chicago St.
3009  Triniti Ralston           =  -3.83      138  |   -2.41 3026 |   -1.42 2778 |  -37.14 3037 |  Bellarmine
3010  Mackenzie Joseph          =  -3.83      116  |   -2.56 3043 |   -1.27 2711 |  -42.99 3066 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Maya McCorkle             =  -3.85      190  |   -2.50 3038 |   -1.34 2740 |  -31.12 2981 |  Delaware St.
3012  Jayden Scott              =  -3.85      280  |   -1.47 2766 |   -2.38 3019 |  -22.29 2766 |  Evansville
3013  Abigail Shoff             =  -3.92      255  |   -2.16 2983 |   -1.76 2896 |  -19.70 2694 |  Saint Mary's (CA)
3014  Joi Williams              =  -3.96      226  |   -3.15 3066 |   -0.81 2390 |  -25.48 2877 |  Merrimack
3015  Zaria Hurston             =  -3.99      193  |   -2.43 3028 |   -1.56 2842 |  -40.29 3054 |  Southern U.
3016  Dzenifera Rieksta         =  -4.00      175  |   -2.27 2999 |   -1.73 2889 |  -33.57 3007 |  Northern Ky.
3017  Zainab Olalekan           =  -4.02      143  |   -1.55 2802 |   -2.48 3034 |  -19.42 2682 |  UTEP
3018  Jazlyn Johnson            =  -4.03       84  |   -1.78 2885 |   -2.24 3000 |  -50.07 3076 |  Alcorn
3019  Nihoa Dunn                =  -4.05      268  |   -1.05 2470 |   -3.00 3072 |  -21.95 2757 |  Portland St.
3020  Izabella Asp              =  -4.05      147  |   -1.40 2717 |   -2.66 3049 |  -17.51 2602 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jacque Giron              =  -4.06       96  |   -2.50 3037 |   -1.56 2840 |  -49.35 3074 |  Prairie View
3022  Chrishunti Walker         =  -4.07       88  |   -2.14 2979 |   -1.92 2935 |  -49.23 3073 |  Alcorn
3023  Janai Jordan              =  -4.07      217  |   -2.24 2995 |   -1.83 2913 |  -22.49 2774 |  West Florida
3024  Amanda Baumgarte          =  -4.10      269  |   -2.23 2992 |   -1.87 2924 |  -13.91 2411 |  Manhattan
3025  Mazzy O'Brien             =  -4.10      178  |   -2.90 3057 |   -1.20 2670 |  -28.68 2937 |  Chicago St.
3026  Alivia Landy              =  -4.18      166  |   -3.24 3068 |   -0.94 2483 |  -32.29 2994 |  Wagner
3027  Shiriah Harris            =  -4.19      138  |   -2.31 3012 |   -1.88 2926 |  -27.39 2915 |  Gardner-Webb
3028  Rylee Sagester            =  -4.20      220  |   -1.13 2520 |   -3.07 3073 |  -25.49 2878 |  Wright St.
3029  Niah Rhodes               =  -4.21      203  |   -0.39 1869 |   -3.82 3078 |  -26.03 2890 |  Florida A&M
3030  Kara Bartels              =  -4.25      163  |   -3.02 3061 |   -1.23 2686 |  -38.86 3045 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ja'la Douglas             =  -4.26      231  |   -1.81 2892 |   -2.45 3032 |  -30.33 2971 |  Mississippi Val.
3032  Jailenn Green             =  -4.26      178  |   -2.08 2959 |   -2.18 2990 |  -37.48 3040 |  Central Mich.
3033  Genesis Schneeberg        =  -4.27      214  |   -2.08 2961 |   -2.19 2991 |  -23.14 2796 |  Campbell
3034  Becca Milon               =  -4.29      172  |   -1.80 2890 |   -2.49 3035 |  -29.71 2956 |  Northwestern St.
3035  Noelle Hubert             =  -4.30      221  |   -2.39 3025 |   -1.91 2933 |  -31.21 2982 |  Northern Ky.
3036  Alisha Nunley             =  -4.36      186  |   -3.27 3072 |   -1.09 2591 |  -41.31 3060 |  Southern U.
3037  Jalyn Moore               =  -4.36      272  |   -2.31 3011 |   -2.06 2959 |  -26.51 2895 |  Niagara
3038  Coumba Keita              =  -4.36      129  |   -3.47 3075 |   -0.90 2449 |  -41.98 3063 |  Bellarmine
3039  Skye Pepp                 =  -4.37      217  |   -1.94 2933 |   -2.43 3027 |  -30.49 2974 |  Delaware St.
3040  Maja Dilen                =  -4.40      145  |   -2.14 2980 |   -2.26 3004 |  -32.64 2998 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Kayce Hyman               =  -4.42      161  |   -2.35 3021 |   -2.07 2965 |  -37.57 3041 |  Bellarmine
3042  Kaiden Kreinhagen         =  -4.49      291  |   -2.27 3001 |   -2.22 2998 |  -23.00 2792 |  Evansville
3043  Violeta Rojas             =  -4.49      201  |   -2.47 3033 |   -2.02 2954 |  -32.47 2997 |  Niagara
3044  Jayla Cornelius           =  -4.49      235  |   -2.49 3036 |   -2.00 2950 |  -41.31 3059 |  Texas Southern
3045  Sydnei Marshall           =  -4.52      271  |   -1.83 2904 |   -2.69 3053 |  -30.05 2965 |  Mississippi Val.
3046  Micah Cooper              =  -4.52      211  |   -0.95 2392 |   -3.57 3076 |  -33.60 3010 |  Southeastern La.
3047  Taylor Crawford           =  -4.53      110  |   -1.70 2862 |   -2.82 3062 |  -41.18 3056 |  Mississippi Val.
3048  Destinie Gordon           =  -4.56      276  |   -1.61 2831 |   -2.95 3069 |  -32.27 2993 |  LSU New Orleans
3049  Jahzara Leamon            =  -4.58      104  |   -2.17 2985 |   -2.40 3020 |  -49.85 3075 |  Morgan St.
3050  Valentina Saric           =  -4.59      203  |   -3.08 3063 |   -1.51 2811 |  -32.94 3001 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Ixana Winters             =  -4.61      319  |   -2.30 3007 |   -2.32 3014 |  -27.31 2913 |  Mississippi Val.
3052  Zara Sestan               =  -4.64      313  |   -3.35 3073 |   -1.29 2716 |  -25.62 2882 |  Charleston So.
3053  Bray'ana Miles            =  -4.67      320  |   -2.30 3010 |   -2.38 3018 |  -26.93 2905 |  Coppin St.
3054  Lauren Cummings           =  -4.75      202  |   -2.14 2978 |   -2.61 3048 |  -33.64 3011 |  Charleston So.
3055  Alyssa Febres             =  -4.77      218  |   -2.09 2966 |   -2.67 3052 |  -26.96 2906 |  Presbyterian
3056  Eva Andrews               =  -4.78      191  |   -2.26 2998 |   -2.52 3037 |  -34.01 3015 |  Mount St. Mary's
3057  Alana Powell              =  -4.84      217  |   -2.24 2994 |   -2.60 3047 |  -32.38 2995 |  Mount St. Mary's
3058  Sierra Patricio           =  -4.86      222  |   -2.85 3056 |   -2.01 2952 |  -30.18 2969 |  Saint Peter's
3059  Courtney Swider           =  -4.87      176  |   -2.33 3016 |   -2.54 3042 |  -25.76 2885 |  Wofford
3060  Jada Morgan               =  -4.89      116  |   -2.74 3054 |   -2.15 2984 |  -46.01 3069 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Shrouq Amer               =  -4.89      297  |   -2.18 2986 |   -2.72 3055 |  -31.39 2985 |  N.C. Central
3062  Jillian Dingler           =  -4.93      302  |   -3.26 3071 |   -1.66 2875 |  -18.10 2627 |  Central Conn. St.
3063  Sami Mancini              =  -5.02      202  |   -2.29 3003 |   -2.73 3058 |  -33.35 3005 |  Utah St.
3064  Kenya Ramsey              =  -5.06      104  |   -2.92 3058 |   -2.14 2983 |  -55.55 3078 |  Morgan St.
3065  Rhian Comery              =  -5.14      283  |   -1.40 2719 |   -3.74 3077 |  -33.59 3008 |  LSU New Orleans
3066  Victoria Morris           =  -5.19      353  |   -2.93 3059 |   -2.26 3005 |  -30.28 2970 |  N.C. Central
3067  Saray White               =  -5.20      153  |   -2.10 2972 |   -3.09 3075 |  -27.94 2925 |  CSUN
3068  Bryana Block              =  -5.21      325  |   -3.24 3067 |   -1.97 2945 |  -28.73 2939 |  Mississippi Val.
3069  Sophia Edwin              =  -5.23      309  |   -2.57 3045 |   -2.66 3051 |  -31.97 2991 |  LSU New Orleans
3070  Sofia Ekh                 =  -5.42      317  |   -2.64 3051 |   -2.78 3060 |  -27.60 2920 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Chardae Rumph             =  -5.75      133  |   -3.09 3064 |   -2.66 3050 |  -50.99 3077 |  Morgan St.
3072  Mia Carter                =  -5.76      217  |   -3.39 3074 |   -2.37 3017 |  -31.40 2986 |  Chicago St.
3073  Marisa Gant               =  -5.92      227  |   -3.06 3062 |   -2.86 3065 |  -32.39 2996 |  Chicago St.
3074  Eboni Clay                =  -5.98      279  |   -4.13 3078 |   -1.84 2918 |  -35.72 3030 |  N.C. Central
3075  Joyce Mulumba             =  -6.08      188  |   -2.99 3060 |   -3.09 3074 |  -40.48 3055 |  Mississippi Val.
3076  Jisca Bila                =  -6.09      190  |   -3.26 3070 |   -2.83 3063 |  -40.22 3053 |  Niagara
3077  Grace Strickland          =  -6.12      232  |   -3.69 3077 |   -2.44 3031 |  -43.78 3067 |  Texas Southern
3078  Lana Beslic               =  -6.41      178  |   -3.55 3076 |   -2.87 3066 |  -40.14 3051 |  Wagner
```
