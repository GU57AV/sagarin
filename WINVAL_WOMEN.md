# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-14. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 14 Monday, 1864 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 86+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.06      411  |   +5.77    2 |   +4.28    2 |  +52.06    2 |  LSU
   2  JuJu Watkins              =  +9.47      350  |   +4.94   16 |   +4.53    1 |  +37.76   49 |  Southern California
   3  Jada Williams             =  +9.40      408  |   +5.16   11 |   +4.24    3 |  +50.83    5 |  LSU
   4  Syla Swords               =  +9.08      350  |   +5.47    5 |   +3.61   15 |  +44.56   19 |  Michigan
   5  Ajsa Sivka                =  +8.98      315  |   +5.15   12 |   +3.82    8 |  +45.57   15 |  Kentucky
   6  Olivia Olson              =  +8.73      341  |   +5.10   13 |   +3.64   14 |  +44.67   18 |  Michigan
   7  Zamareya Jones            =  +8.39      394  |   +5.21    9 |   +3.18   31 |  +34.61   73 |  Louisville
   8  Te'Yala Delfosse          =  +8.20      332  |   +5.36    6 |   +2.85   56 |  +43.57   25 |  Michigan
   9  Jayda Clark               =  +8.07      333  |   +4.91   20 |   +3.16   32 |  +40.63   33 |  Texas
  10  Breya Cunningham          =  +7.97      272  |   +6.04    1 |   +1.93  228 |  +46.68   10 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Tessa Johnson             =  +7.96      355  |   +5.08   14 |   +2.88   51 |  +31.41  108 |  South Carolina
  12  Aubrey Galvan             =  +7.83      384  |   +5.30    7 |   +2.53   88 |  +34.16   79 |  Vanderbilt
  13  Grace Knox                =  +7.79      314  |   +3.81   52 |   +3.98    5 |  +53.91    1 |  LSU
  14  Hannah Hidalgo            =  +7.67      411  |   +5.21    8 |   +2.45   95 |  +30.84  120 |  Notre Dame
  15  Madison Booker            =  +7.45      353  |   +4.94   17 |   +2.52   91 |  +38.51   45 |  Texas
  16  Saniyah Hall              =  +7.38      309  |   +4.42   31 |   +2.96   45 |  +36.90   57 |  Southern California
  17  Kendall Dudley            =  +7.36      295  |   +4.60   26 |   +2.76   65 |  +43.69   24 |  Michigan
  18  Dallas Loughridge         =  +7.19      304  |   +4.93   19 |   +2.26  134 |  +44.15   23 |  Michigan
  19  Jaloni Cambridge          =  +7.16      356  |   +5.17   10 |   +1.99  204 |  +29.05  147 |  Ohio St.
  20  Joyce Edwards             =  +7.13      299  |   +4.41   32 |   +2.72   69 |  +32.80   90 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Yuting Deng               =  +7.09      344  |   +5.67    3 |   +1.42  421 |  +28.72  154 |  Oklahoma St.
  22  Clara Strack              =  +7.06      277  |   +3.34   87 |   +3.73   11 |  +45.20   16 |  Kentucky
  23  Berry Wallace             =  +7.02      295  |   +5.57    4 |   +1.45  408 |  +40.70   32 |  Illinois
  24  Donovyn Hunter            =  +6.98      311  |   +3.60   66 |   +3.38   23 |  +30.79  122 |  UCLA
  25  Tajianna Roberts          =  +6.90      397  |   +4.61   25 |   +2.29  126 |  +30.37  130 |  Louisville
  26  Bryanna Preston           =  +6.88      266  |   +4.69   24 |   +2.19  154 |  +39.06   41 |  Texas
  27  Jazzy Davidson            =  +6.87      339  |   +5.00   15 |   +1.87  246 |  +34.51   75 |  Southern California
  28  Chloe Kitts               =  +6.85      259  |   +3.80   53 |   +3.05   36 |  +32.57   93 |  South Carolina
  29  Jadyn Wooten              =  +6.83      403  |   +4.39   33 |   +2.44   98 |  +33.84   82 |  TCU
  30  Tianna Thompson           =  +6.80      306  |   +4.47   30 |   +2.33  117 |  +39.43   39 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Gabby Minus               =  +6.77      272  |   +3.74   55 |   +3.03   38 |  +36.48   59 |  Tennessee
  32  Jenica Lewis              =  +6.77      330  |   +4.93   18 |   +1.83  264 |  +31.22  111 |  Notre Dame
  33  Sarah Strong              =  +6.70      408  |   +3.47   74 |   +3.23   28 |  +14.51  530 |  UConn
  34  MiLaysia Fulwiley         =  +6.64      281  |   +2.83  132 |   +3.81   10 |  +49.97    6 |  LSU
  35  Kylee Kitts               =  +6.50      286  |   +3.73   57 |   +2.78   64 |  +31.79  101 |  Ohio St.
  36  Agot Makeer               =  +6.43      302  |   +4.78   22 |   +1.65  326 |  +28.33  159 |  South Carolina
  37  Samyha Suffren            =  +6.40      311  |   +3.96   41 |   +2.44   97 |  +31.21  112 |  Virginia Tech
  38  Laila Reynolds            =  +6.38      283  |   +2.79  140 |   +3.60   16 |  +47.81    8 |  LSU
  39  Imari Berry               =  +6.34      333  |   +4.50   29 |   +1.85  257 |  +34.01   81 |  Louisville
  40  Sienna Betts              =  +6.34      266  |   +2.79  141 |   +3.55   17 |  +31.69  103 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Gal Raviv                 =  +6.33      396  |   +3.74   56 |   +2.60   78 |  +24.90  230 |  Miami (FL)
  42  Ashlynn Shade             =  +6.32      359  |   +4.56   27 |   +1.76  283 |  +15.85  487 |  UConn
  43  Kaylene Smikle            =  +6.30      337  |   +3.90   47 |   +2.40  105 |  +29.95  138 |  Tennessee
  44  Grace Grocholski          =  +6.30      354  |   +3.52   69 |   +2.78   63 |  +27.00  187 |  Minnesota
  45  Avery Howell              =  +6.29      331  |   +4.18   34 |   +2.11  172 |  +30.07  135 |  Washington
  46  Monique Bobongie          =  +6.20      299  |   +3.00  111 |   +3.20   29 |  +34.46   76 |  Michigan St.
  47  Kathy-Emma Otto           =  +6.19      231  |   +2.79  138 |   +3.40   22 |  +37.07   55 |  Michigan St.
  48  KK Arnold                 =  +6.17      345  |   +3.14  103 |   +3.03   39 |  +16.44  469 |  UConn
  49  Trinity Turner            =  +6.10      354  |   +3.98   39 |   +2.11  173 |  +34.55   74 |  Baylor
  50  Mikayla Blakes            =  +6.08      402  |   +3.66   62 |   +2.42  100 |  +30.29  132 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kate Koval                =  +6.07      309  |   +4.05   37 |   +2.02  194 |  +36.59   58 |  Baylor
  52  LeeLee Bell               =  +6.00      339  |   +2.89  124 |   +3.11   33 |  +26.97  189 |  Oklahoma
  53  Addy Nyemchek             =  +5.99      363  |   +4.00   38 |   +1.99  203 |  +25.65  207 |  Indiana
  54  Jerzy Robinson            =  +5.98      244  |   +3.67   61 |   +2.31  120 |  +32.76   91 |  South Carolina
  55  ZaKiyah Johnson           =  +5.95      311  |   +3.33   89 |   +2.62   76 |  +50.98    4 |  LSU
  56  Kennedy Blair             =  +5.92      347  |   +3.52   71 |   +2.41  102 |  +31.29  110 |  Michigan St.
  57  Liv McGill                =  +5.91      338  |   +4.13   35 |   +1.78  277 |  +27.20  182 |  Oklahoma St.
  58  Destiny Jackson           =  +5.91      180  |   +3.65   63 |   +2.26  135 |  +49.71    7 |  Illinois
  59  Diana Collins             =  +5.90      276  |   +2.41  215 |   +3.49   19 |  +41.21   29 |  Kentucky
  60  Kennedy Smith             =  +5.89      326  |   +3.69   58 |   +2.19  153 |  +32.03   98 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Talaysia Cooper           =  +5.87      278  |   +1.84  374 |   +4.02    4 |  +30.80  121 |  Ole Miss
  62  Amiah Hargrove            =  +5.85      228  |   +2.04  306 |   +3.81    9 |  +40.54   35 |  Nebraska
  63  Mackenly Randolph         =  +5.83      255  |   +4.91   21 |   +0.92  714 |  +32.49   94 |  Louisville
  64  Zya Vann                  =  +5.81      253  |   +3.52   70 |   +2.30  125 |  +40.54   36 |  Texas
  65  Jovana Popovic            =  +5.78      398  |   +2.99  112 |   +2.79   60 |  +12.98  580 |  UConn
  66  Jordyn Jackson            =  +5.71      227  |   +3.83   51 |   +1.89  240 |  +32.24   97 |  Maryland
  67  Clara Bielefeld           =  +5.70      261  |   +2.17  272 |   +3.53   18 |  +37.51   53 |  TCU
  68  Addi Mack                 =  +5.67      337  |   +2.80  137 |   +2.88   52 |  +24.21  251 |  Maryland
  69  Sahara Williams           =  +5.66      376  |   +3.37   81 |   +2.29  128 |  +25.77  205 |  Oklahoma
  70  Jacy Abii                 =  +5.65      337  |   +3.47   76 |   +2.18  158 |  +30.04  136 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Elif Istanbulluoglu       =  +5.65      273  |   +2.45  207 |   +3.20   30 |  +33.42   87 |  Louisville
  72  Emely Rodriguez           =  +5.63      269  |   +1.78  393 |   +3.85    7 |  +21.23  338 |  Syracuse
  73  Leila Wells               =  +5.61      343  |   +2.71  152 |   +2.90   49 |  +28.46  157 |  Virginia Tech
  74  Solè Williams             =  +5.58      326  |   +3.69   60 |   +1.89  237 |  +23.89  263 |  Florida St.
  75  Favour Nwaedozi           =  +5.58      289  |   +3.36   82 |   +2.22  146 |  +27.80  170 |  Mississippi St.
  76  Chazadi Wright            =  +5.58      396  |   +3.34   88 |   +2.24  139 |  +23.05  281 |  Iowa
  77  Britt Prince              =  +5.58      300  |   +3.35   86 |   +2.23  143 |  +35.25   67 |  Nebraska
  78  Asia Boone                =  +5.56      302  |   +3.11  106 |   +2.45   96 |  +39.22   40 |  Kentucky
  79  Sayvia Sellers            =  +5.54      316  |   +3.98   40 |   +1.56  368 |  +29.28  145 |  Washington
  80  Jade Tillman              =  +5.53      203  |   +3.61   65 |   +1.92  229 |  +34.99   69 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Taylor Stremlow           =  +5.47      256  |   +3.69   59 |   +1.78  276 |  +27.66  174 |  Iowa
  82  Gretchen Dolan            =  +5.46      243  |   +3.46   77 |   +2.01  197 |  +40.25   37 |  Illinois
  83  Milou van Vliet           =  +5.43      181  |   +3.24   94 |   +2.19  155 |  +27.22  181 |  Fairfield
  84  Riley Nelson              =  +5.43      211  |   +1.96  326 |   +3.46   20 |  +24.19  253 |  Duke
  85  Aaliyah Crump             =  +5.40      227  |   +2.46  206 |   +2.94   47 |  +23.23  278 |  Duke
  86  Courtney Ogden            =  +5.38      220  |   +2.01  311 |   +3.37   24 |  +42.37   27 |  Michigan
  87  Zahirah Walton            =  +5.30      315  |   +2.72  150 |   +2.58   80 |  +19.98  367 |  West Virginia
  88  Fadima Tall               =  +5.29      408  |   +3.92   45 |   +1.36  446 |  +12.32  609 |  Princeton
  89  Madison St. Rose          =  +5.26      351  |   +4.73   23 |   +0.52 1045 |  +28.96  150 |  Notre Dame
  90  Allison Weidner           =  +5.25      219  |   +2.88  126 |   +2.37  109 |  +38.79   42 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tamar Singer              =  +5.24      428  |   +1.29  603 |   +3.96    6 |  +26.48  195 |  Butler
  92  Jessie-May Hall           =  +5.24      279  |   +4.53   28 |   +0.71  880 |  +31.84   99 |  TCU
  93  Jessica Dimaro            =  +5.21      260  |   +2.22  258 |   +2.99   43 |  +30.48  126 |  Virginia Tech
  94  Tilda Trygger             =  +5.20      271  |   +2.89  123 |   +2.31  121 |  +30.57  124 |  Washington
  95  Taliyah Henderson         =  +5.18      289  |   +2.09  288 |   +3.08   35 |  +25.64  208 |  Clemson
  96  KK Bransford              =  +5.17      272  |   +2.33  230 |   +2.83   59 |  +27.95  164 |  UCLA
  97  Jada Eads                 =  +5.13      278  |   +2.47  201 |   +2.66   73 |  +26.22  199 |  Tennessee
  98  Alayna West               =  +5.11      317  |   +3.14  101 |   +1.97  211 |  +31.50  107 |  Alabama
  99  Sara Sambolic             =  +5.10      163  |   +2.80  136 |   +2.30  123 |  +40.74   31 |  Michigan St.
 100  Theryn Hallock            =  +5.06      276  |   +2.54  187 |   +2.52   90 |  +31.82  100 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  McKinna Brackens          =  +5.04      355  |   +3.49   73 |   +1.56  369 |  +26.55  194 |  Arizona St.
 102  Jordan Lee                =  +5.04      338  |   +2.79  139 |   +2.25  137 |  +27.00  188 |  South Carolina
 103  Gia Cooke                 =  +5.02      346  |   +3.35   85 |   +1.66  320 |  +19.11  389 |  West Virginia
 104  Lizzy Spaight             =  +5.01      157  |   +2.69  155 |   +2.32  119 |  +46.00   13 |  Texas
 105  Uche Izoje                =  +5.01      321  |   +2.35  227 |   +2.65   74 |  +19.23  387 |  Syracuse
 106  Laila Hull                =  +4.99      230  |   +2.70  153 |   +2.29  127 |  +22.87  283 |  North Carolina
 107  Clara Silva               =  +4.99      339  |   +2.84  131 |   +2.15  164 |  +31.70  102 |  TCU
 108  Amari Whiting             =  +4.99      298  |   +1.68  429 |   +3.31   25 |  +24.88  231 |  Iowa
 109  Libby Fandel              =  +4.97      394  |   +3.12  105 |   +1.85  255 |  +12.88  583 |  Kansas
 110  Gisella Maul              =  +4.95      308  |   +3.13  104 |   +1.82  268 |  +25.15  226 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ahnay Adams               =  +4.94      353  |   +2.68  160 |   +2.27  132 |  +23.71  267 |  Miami (FL)
 112  Timea Gardiner            =  +4.94      253  |   +2.94  116 |   +2.00  202 |  +29.46  143 |  UCLA
 113  Tara Daye                 =  +4.90      395  |   +3.25   93 |   +1.64  327 |  +23.43  273 |  Rutgers
 114  Savannah Swords           =  +4.88      271  |   +3.20   97 |   +1.68  312 |  +36.08   63 |  Kentucky
 115  Zakiya Stephenson         =  +4.86      341  |   +1.92  342 |   +2.93   48 |  +16.95  449 |  James Madison
 116  Amarachi Kimpson          =  +4.83      364  |   +2.61  174 |   +2.21  147 |  +23.41  274 |  Miami (FL)
 117  Naomi White               =  +4.82      303  |   +3.06  110 |   +1.76  285 |  +24.80  232 |  Tennessee
 118  McKenna Woliczko          =  +4.82      309  |   +4.12   36 |   +0.70  893 |  +25.35  216 |  Iowa
 119  Brooklyn Stewart          =  +4.81      278  |   +2.89  125 |   +1.93  226 |  +27.90  166 |  Oklahoma
 120  Daniela Abies             =  +4.81      330  |   +3.08  108 |   +1.72  294 |  +19.77  372 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Ava Heiden                =  +4.79      293  |   +1.84  375 |   +2.95   46 |  +25.19  223 |  Iowa
 122  Anna Minaeva              =  +4.77      216  |   +2.78  142 |   +1.98  207 |  +45.65   14 |  LSU
 123  Shaila Nde                =  +4.75      409  |   +2.47  204 |   +2.28  130 |  +18.37  413 |  Kansas St.
 124  Me'Arah O'Neal            =  +4.75      266  |   +1.89  357 |   +2.86   54 |  +40.59   34 |  Kentucky
 125  Laci Steele               =  +4.74      241  |   +1.32  584 |   +3.42   21 |  +24.61  243 |  Wisconsin
 126  Anovia Sheals             =  +4.74      420  |   +2.95  114 |   +1.80  271 |  +10.61  691 |  George Mason
 127  Aaliyah Chavez            =  +4.70      326  |   +2.32  233 |   +2.38  106 |  +18.93  395 |  Oklahoma
 128  Aaliyah Guyton            =  +4.68      231  |   +3.96   42 |   +0.73  868 |  +37.65   51 |  Illinois
 129  Toby Fournier             =  +4.68      198  |   +2.41  216 |   +2.27  131 |  +22.39  303 |  Duke
 130  Brihanna Crittendon       =  +4.66      186  |   +1.02  754 |   +3.65   12 |  +39.50   38 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Natalie Potts             =  +4.64      231  |   +3.14  102 |   +1.50  386 |  +36.47   60 |  Nebraska
 132  Kate Harpring             =  +4.62      348  |   +2.53  189 |   +2.10  178 |  +14.46  532 |  North Carolina
 133  Alicia Tournebize         =  +4.62      126  |   +2.15  273 |   +2.46   93 |  +44.22   22 |  South Carolina
 134  Madison Morson            =  +4.60      272  |   +1.62  448 |   +2.99   44 |  +27.04  186 |  Arizona St.
 135  Desiree Wooten            =  +4.58      425  |   +2.63  169 |   +1.95  216 |  +12.46  600 |  NC State
 136  Ayla McDowell             =  +4.54       93  |   +2.20  263 |   +2.35  113 |  +51.41    3 |  South Carolina
 137  Ava Watson                =  +4.54      323  |   +2.19  264 |   +2.34  114 |  +23.89  262 |  Ohio St.
 138  Kailey Woolston           =  +4.51      351  |   +2.47  199 |   +2.03  193 |  +21.17  341 |  BYU
 139  Maya Makalusky            =  +4.51      289  |   +2.90  121 |   +1.60  346 |  +27.69  173 |  Indiana
 140  Karlee White              =  +4.50      386  |   +3.36   83 |   +1.14  563 |   +8.30  827 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Taissa Queiroz            =  +4.50      255  |   +1.66  437 |   +2.84   57 |  +20.09  364 |  North Carolina
 142  Aniya Trent               =  +4.47      293  |   +2.64  166 |   +1.83  266 |  +27.82  168 |  Virginia Tech
 143  Kate Sears                =  +4.44      300  |   +2.59  180 |   +1.85  253 |  +27.50  177 |  Virginia Tech
 144  Rashunda Jones            =  +4.43      366  |   +2.72  149 |   +1.71  298 |  +25.02  228 |  Arizona St.
 145  Skye Belker               =  +4.42      402  |   +1.67  430 |   +2.75   67 |  +11.60  638 |  Princeton
 146  Mykelle Richards          =  +4.42      183  |   +1.40  551 |   +3.02   40 |  +37.03   56 |  Alabama
 147  Aaliyah Moore             =  +4.42      237  |   +2.21  260 |   +2.20  150 |  +26.31  197 |  Tennessee
 148  Devin Coppinger           =  +4.41      310  |   +3.43   78 |   +0.99  659 |  +26.73  193 |  Washington
 149  Lety Vasconcelos          =  +4.39      154  |   +1.52  489 |   +2.87   53 |  +44.95   17 |  Illinois
 150  Lanie Grant               =  +4.39      349  |   +3.86   50 |   +0.53 1035 |  +29.53  142 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Reese Beaty               =  +4.38      339  |   +2.86  128 |   +1.53  374 |  +22.78  287 |  Mississippi St.
 152  Brinley Cannon            =  +4.36      318  |   +2.50  197 |   +1.86  248 |  +21.91  315 |  BYU
 153  Edina Strausz             =  +4.35      288  |   +2.15  274 |   +2.20  152 |  +24.08  255 |  Tulane
 154  Jada Richard              =  +4.31      301  |   +1.85  373 |   +2.46   94 |  +25.93  201 |  Ole Miss
 155  Naomi Jones               =  +4.30      243  |   +2.72  151 |   +1.58  359 |  +28.96  148 |  Alabama
 156  Meredith Venner           =  +4.30      190  |   +3.17   99 |   +1.12  574 |  +35.40   66 |  Pittsburgh
 157  Natalie Kussow            =  +4.29      343  |   +3.38   80 |   +0.90  723 |  +24.15  254 |  Minnesota
 158  Kennedy Klick             =  +4.27      178  |   +3.23   95 |   +1.04  624 |  +31.40  109 |  Minnesota
 159  Sophia Vital              =  +4.27      365  |   +2.29  238 |   +1.98  209 |  +13.85  550 |  Rhode Island
 160  Maddie Webber             =  +4.26      209  |   +3.25   92 |   +1.01  648 |  +37.61   52 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Reese Ross                =  +4.23      305  |   +2.30  235 |   +1.93  225 |  +34.03   80 |  Baylor
 162  Ashlyn Watkins            =  +4.23      231  |   +2.44  210 |   +1.79  275 |  +28.50  156 |  South Carolina
 163  Nunu Agara                =  +4.22      307  |   +1.47  515 |   +2.75   66 |  +21.13  342 |  Maryland
 164  Blanca Quinonez           =  +4.22      284  |   +1.22  643 |   +3.00   42 |  +12.42  603 |  UConn
 165  Mia Woolfolk              =  +4.19      315  |   +2.08  291 |   +2.11  174 |  +29.37  144 |  Vanderbilt
 166  Taylor Feldman            =  +4.16      158  |   +2.07  295 |   +2.09  179 |  +25.57  209 |  High Point
 167  Lena Girardi              =  +4.16      329  |   +2.74  147 |   +1.42  424 |  +18.61  405 |  Utah
 168  Alana Obianozie           =  +4.16      280  |   +1.58  465 |   +2.58   79 |  +21.18  340 |  Louisiana Tech
 169  Ashley Sofilkanich        =  +4.13      184  |   +1.90  352 |   +2.23  141 |  +42.82   26 |  Michigan
 170  Sara Okeke                =  +4.13      245  |   +3.90   48 |   +0.23 1352 |  +34.22   77 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jess-Mine Zodia           =  +4.10      209  |   +1.97  325 |   +2.13  167 |  +26.87  191 |  Miami (FL)
 172  Brooklyn Meyer            =  +4.09      278  |   +3.93   44 |   +0.16 1430 |   +5.44 1034 |  South Dakota St.
 173  Kennedy Cambridge         =  +4.08      343  |   +0.81  889 |   +3.27   26 |  +22.91  282 |  Ohio St.
 174  Lara Somfai               =  +4.05      311  |   +2.08  292 |   +1.97  210 |  +31.65  104 |  TCU
 175  Judit Valero              =  +4.05      350  |   +0.82  875 |   +3.23   27 |  +26.91  190 |  Butler
 176  Lucia Yenes               =  +4.04      245  |   +3.09  107 |   +0.95  688 |  +16.15  478 |  San Francisco
 177  Malia Samuels             =  +4.04      368  |   +1.97  324 |   +2.07  187 |  +22.52  295 |  Indiana
 178  Leah Macy                 =  +4.03      382  |   +2.42  213 |   +1.61  342 |  +25.42  212 |  Notre Dame
 179  Rylie Theuerkauf          =  +4.02      294  |   +2.36  226 |   +1.67  318 |  +27.07  184 |  Tennessee
 180  Lola Lampley              =  +4.01      200  |   +2.03  308 |   +1.99  206 |  +44.25   21 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Delaney Thomas            =  +4.01      195  |   +1.82  384 |   +2.18  156 |  +21.54  323 |  Duke
 182  Kennadi Williams          =  +4.00      214  |   +1.22  644 |   +2.78   61 |  +34.98   70 |  Nebraska
 183  Madison Greene            =  +4.00      248  |   +1.93  340 |   +2.07  185 |  +31.10  115 |  Vanderbilt
 184  Qadence Samuels           =  +4.00      386  |   +2.68  159 |   +1.32  461 |  +11.43  647 |  NC State
 185  Bri McDaniel              =  +3.99      256  |   +1.83  382 |   +2.16  160 |  +18.91  397 |  Maryland
 186  Isimenme Ozzy-Momodu      =  +3.98      202  |   +2.66  163 |   +1.32  458 |  +28.75  153 |  Oklahoma
 187  Adriana Díaz              =  +3.97      194  |   +3.87   49 |   +0.11 1493 |  +28.09  163 |  Ohio St.
 188  Julia Scott               =  +3.97      177  |   +2.47  203 |   +1.50  388 |  +29.76  139 |  Clemson
 189  Taliah Scott              =  +3.96      357  |   +3.23   96 |   +0.73  866 |  +30.28  133 |  Baylor
 190  Audi Crooks               =  +3.95      348  |   +2.50  195 |   +1.45  410 |  +22.87  284 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Claire O'Connor           =  +3.92      193  |   +2.33  232 |   +1.59  354 |  +22.33  305 |  Colorado
 192  Taryn Barbot              =  +3.91      380  |   +2.62  172 |   +1.29  477 |  +24.46  248 |  Pittsburgh
 193  Elsa Lemmilä              =  +3.89      274  |   +1.05  727 |   +2.84   58 |  +24.70  238 |  Ohio St.
 194  Logan Nissley             =  +3.88      162  |   +2.92  118 |   +0.97  672 |  +34.21   78 |  Nebraska
 195  Sienna Harvey             =  +3.88      374  |   +1.88  361 |   +2.00  199 |  +19.05  392 |  Iowa St.
 196  Saniya Jackson            =  +3.88      377  |   +1.74  410 |   +2.14  165 |  +25.17  225 |  Butler
 197  Madison Francis           =  +3.87      312  |   +3.08  109 |   +0.79  812 |  +22.40  301 |  Mississippi St.
 198  Kiyomi McMiller           =  +3.87      283  |   +2.28  241 |   +1.59  356 |  +12.64  591 |  Florida
 199  Tzoana Tampakou           =  +3.86      239  |   +1.77  397 |   +2.09  181 |  +21.80  316 |  Kansas St.
 200  Macie Phifer              =  +3.85      246  |   +1.50  501 |   +2.35  112 |  +22.13  310 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jordan Marshall           =  +3.85      319  |   +1.12  693 |   +2.73   68 |  +18.92  396 |  Louisiana Tech
 202  Kennedy Simpson           =  +3.84      198  |   +2.23  256 |   +1.61  344 |  +30.86  119 |  Tulane
 203  Autumn Fleary             =  +3.83      210  |   +1.92  346 |   +1.91  231 |  +19.45  381 |  Duke
 204  Olivia Hutcherson         =  +3.83      373  |   +1.59  458 |   +2.24  140 |   +9.93  733 |  Princeton
 205  Bella Hines               =  +3.83      259  |   +1.76  403 |   +2.07  186 |  +33.26   88 |  TCU
 206  Tatum Greene              =  +3.82      282  |   +1.41  539 |   +2.40  104 |  +23.57  271 |  Florida St.
 207  Alexia Weaver             =  +3.81      342  |   +1.95  330 |   +1.86  251 |  +17.16  443 |  Louisiana Tech
 208  Mackenzie Nelson          =  +3.81      357  |   +0.17 1384 |   +3.64   13 |  +20.38  360 |  Clemson
 209  Justine Loubens           =  +3.81       89  |   +1.77  400 |   +2.04  192 |  +46.16   12 |  South Carolina
 210  Meredith Mayes            =  +3.80      154  |   +2.23  254 |   +1.57  362 |  +24.72  236 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Tjasa Turnsek             =  +3.79      325  |   +1.71  419 |   +2.08  183 |  +19.73  374 |  Iowa St.
 212  Shawnee Nordstrom         =  +3.79      311  |   +2.56  185 |   +1.22  516 |  +13.56  557 |  LMU (CA)
 213  Alex-Anne Bessette        =  +3.78      234  |   +2.84  130 |   +0.94  689 |  +22.56  294 |  Iowa St.
 214  Tori Oehrlein             =  +3.78      215  |   +3.36   84 |   +0.42 1150 |  +27.52  176 |  Minnesota
 215  Jana Sallman              =  +3.78      217  |   +1.84  376 |   +1.94  221 |  +14.87  514 |  Grand Canyon
 216  Ryann Bennett             =  +3.76      205  |   +2.90  122 |   +0.87  749 |  +31.08  116 |  Southern California
 217  Tianna Chambers           =  +3.76      311  |   +1.99  317 |   +1.77  279 |  +27.80  169 |  Alabama
 218  Giselle Janowski          =  +3.75      196  |   +1.53  487 |   +2.22  145 |  +22.86  285 |  Wisconsin
 219  Nya Smith                 =  +3.75      359  |   +2.27  246 |   +1.48  398 |  +19.09  390 |  Georgia
 220  Ny'Ceara Pryor            =  +3.75      381  |   +2.29  237 |   +1.45  409 |  +16.73  458 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mia Pauldo                =  +3.74      480  |   +2.77  143 |   +0.96  677 |  +19.37  385 |  Rutgers
 222  Ace Austin                =  +3.72      435  |   +2.60  176 |   +1.12  575 |  +24.19  252 |  Alabama
 223  Cearah Parchment          =  +3.72      166  |   +2.61  175 |   +1.11  583 |  +38.29   46 |  Illinois
 224  Ayanna-Sarai Darrington   =  +3.69      182  |   +2.11  283 |   +1.58  357 |  +30.58  123 |  Arizona St.
 225  Chloe Briggs              =  +3.68      350  |   +1.81  386 |   +1.87  245 |  +10.09  723 |  California Baptist
 226  Hannah Chicken            =  +3.67      300  |   +1.71  416 |   +1.96  213 |  +17.07  446 |  Illinois St.
 227  Lola Donez                =  +3.66      274  |   +1.36  569 |   +2.30  122 |  +19.38  384 |  Fresno St.
 228  Diawna Carter-Hartley     =  +3.65      233  |   +2.62  171 |   +1.03  632 |  +14.39  536 |  Xavier
 229  Gina Garcia               =  +3.65      404  |   +2.76  146 |   +0.90  729 |  +16.70  459 |  Kansas St.
 230  Sydney Benally            =  +3.64      318  |   +1.88  360 |   +1.76  280 |  +21.45  326 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Vernell Atamah            =  +3.64      193  |   +1.94  335 |   +1.70  306 |  +37.66   50 |  Vanderbilt
 232  Camille Williams          =  +3.64      128  |   +2.80  135 |   +0.84  777 |  +44.34   20 |  TCU
 233  Danyella Mporokoso        =  +3.63      306  |   +3.65   64 |   -0.01 1620 |  +17.37  438 |  Illinois St.
 234  Maddi Stewart             =  +3.63      163  |   +0.97  775 |   +2.66   72 |  +37.90   47 |  Nebraska
 235  Brooke Quarles-Daniels    =  +3.63       98  |   +1.75  407 |   +1.88  241 |  +41.89   28 |  South Carolina
 236  Melissa Guillet           =  +3.63      251  |   +2.98  113 |   +0.65  930 |  +23.27  276 |  Mississippi St.
 237  Amori Jarrett             =  +3.63      231  |   +1.89  356 |   +1.74  290 |  +16.88  452 |  Rhode Island
 238  Nevaeh Jackson            =  +3.61      402  |   +1.49  507 |   +2.12  170 |  +24.68  239 |  Butler
 239  Hilke Feldrappe           =  +3.61      355  |   +0.90  818 |   +2.71   70 |   +9.85  738 |  Columbia
 240  Trinity Jones             =  +3.61      277  |   +1.06  723 |   +2.55   83 |  +20.34  361 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Kymora Johnson            =  +3.60      420  |   +3.57   68 |   +0.03 1575 |  +11.34  648 |  Virginia
 242  Ashlyn Koupal             =  +3.60      219  |   +2.60  177 |   +0.99  656 |  +32.26   96 |  Nebraska
 243  Lyla Coogen               =  +3.59       91  |   +1.55  483 |   +2.04  191 |  +33.13   89 |  Virginia
 244  Sofia Ceppellotti         =  +3.58      348  |   +2.31  234 |   +1.27  487 |  +24.68  240 |  Texas St.
 245  Claire Johnson            =  +3.57      278  |   +1.90  351 |   +1.68  315 |  +14.22  541 |  Murray St.
 246  Khamil Pierre             =  +3.56      397  |   +2.68  157 |   +0.88  735 |  +11.01  670 |  NC State
 247  Mary Moses Amaniyo        =  +3.56      273  |   +1.20  650 |   +2.36  110 |   +9.95  732 |  UTEP
 248  Avary Cain                =  +3.56      342  |   +2.88  127 |   +0.68  905 |  +16.02  481 |  Oregon
 249  Nikki Kerstein            =  +3.56      173  |   +1.49  504 |   +2.06  189 |  +27.89  167 |  Wisconsin
 250  Kenzie Hare               =  +3.54      385  |   +2.22  259 |   +1.32  462 |  +21.42  327 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Ari Long                  =  +3.53      392  |   +2.51  194 |   +1.03  635 |  +14.61  529 |  Oregon
 252  Chyra Evans               =  +3.53      287  |   +1.87  365 |   +1.66  319 |  +18.55  407 |  Utah
 253  Cassie Gallagher          =  +3.53      326  |   +2.45  208 |   +1.08  599 |   +7.15  902 |  Marshall
 254  Savannah Catalon          =  +3.53      439  |   +1.36  567 |   +2.17  159 |   +2.79 1264 |  Seton Hall
 255  Marta Llompart            =  +3.53      405  |   +2.27  247 |   +1.26  491 |  +13.20  570 |  Houston
 256  Kylie Torrence            =  +3.53      269  |   +1.20  652 |   +2.33  118 |  +28.96  149 |  Alabama
 257  Meeyah Green              =  +3.52      167  |   +2.27  243 |   +1.25  506 |  +28.93  151 |  Clemson
 258  Evalyse Cole              =  +3.51      287  |   +0.91  812 |   +2.60   77 |   +7.86  860 |  Toledo
 259  Ruby Perkins              =  +3.50      342  |   +1.03  749 |   +2.48   92 |  +21.11  344 |  California
 260  Mara Braun                =  +3.49      349  |   +2.69  156 |   +0.81  794 |  +22.33  306 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Olivia Vukosa             =  +3.48      185  |   +0.45 1170 |   +3.04   37 |  +15.20  505 |  UConn
 262  Stailee Heard             =  +3.46      400  |   +2.61  173 |   +0.85  759 |  +20.59  354 |  Oklahoma St.
 263  Ambrosia Cole             =  +3.46      364  |   +1.24  624 |   +2.22  144 |  +13.18  572 |  Texas Tech
 264  Carys Baker               =  +3.46      292  |   +1.69  427 |   +1.77  278 |  +28.79  152 |  Louisville
 265  Tanja Valancic            =  +3.45      324  |   +2.13  279 |   +1.32  459 |   +2.43 1286 |  Washington St.
 266  Divine Tumba              =  +3.45      185  |   +2.13  278 |   +1.31  466 |  +22.23  308 |  West Virginia
 267  Jasmine Brown-Hagger      =  +3.44      217  |   +2.14  277 |   +1.30  471 |  +36.44   61 |  Illinois
 268  Ja'Mia Harris             =  +3.44      276  |   +1.16  674 |   +2.28  129 |  +14.63  527 |  Auburn
 269  Kennedy Fauntleroy        =  +3.42      319  |   +2.51  192 |   +0.91  716 |  +21.04  347 |  Tennessee
 270  Kennedy Sanders           =  +3.41      262  |   +2.02  309 |   +1.38  437 |  +16.48  468 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Mecailin Marshall         =  +3.40      249  |   +1.96  329 |   +1.45  411 |  +16.53  467 |  Colorado
 272  Jade Weathersby           =  +3.40      205  |   +1.98  321 |   +1.42  423 |  +13.34  566 |  Florida
 273  Gianna Corbitt            =  +3.40      255  |   +1.55  480 |   +1.85  256 |  +23.60  269 |  Miami (FL)
 274  Kennedie Shuler           =  +3.39      332  |   +2.52  190 |   +0.87  747 |   +7.02  911 |  Oregon St.
 275  Nevaeh Thomas             =  +3.37      342  |   +2.26  249 |   +1.10  586 |  +15.55  493 |  Illinois St.
 276  Lay Fantroy               =  +3.36      295  |   +1.16  672 |   +2.20  151 |  +25.28  219 |  Texas St.
 277  Achol Akot                =  +3.35      269  |   +2.04  303 |   +1.31  467 |  +14.71  521 |  North Carolina
 278  Rusne Augustinaite        =  +3.34      241  |   +1.11  699 |   +2.23  142 |  +23.84  265 |  Clemson
 279  Blessing Adebanjo         =  +3.34      193  |   +0.79  899 |   +2.54   84 |  +24.61  244 |  Georgia
 280  Jana El Alfy              =  +3.33      141  |   +1.39  559 |   +1.95  217 |  +21.31  333 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Janeya Grant              =  +3.33      302  |   +0.79  900 |   +2.53   86 |  +18.07  420 |  St. John's (NY)
 282  Elodie Lutbert            =  +3.32      335  |   +2.21  261 |   +1.11  579 |  +14.68  522 |  Houston
 283  Zennia Thomas             =  +3.32      271  |   +2.43  211 |   +0.89  730 |  +24.73  234 |  Rutgers
 284  Filipa Barros             =  +3.31      339  |   +2.18  269 |   +1.12  569 |  +16.05  479 |  Utah
 285  Lainey Spear              =  +3.30      203  |   +1.99  316 |   +1.31  468 |  +16.60  464 |  Portland
 286  Erica Gribble             =  +3.29       99  |   +2.18  268 |   +1.11  584 |  +33.52   86 |  Virginia
 287  Taryn Sides               =  +3.29      457  |   +0.72  956 |   +2.57   81 |  +15.43  501 |  Kansas St.
 288  Jessica Peterson          =  +3.29      281  |   +0.88  835 |   +2.41  103 |  +14.22  542 |  Auburn
 289  Fatou Diakite             =  +3.28      273  |   +2.60  178 |   +0.68  906 |  +15.00  512 |  South Fla.
 290  Anaya Hardy               =  +3.28      304  |   +1.58  462 |   +1.70  305 |  +25.54  210 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Addison Baxter            =  +3.27      279  |   +1.07  719 |   +2.21  149 |  +16.98  447 |  Miami (OH)
 292  Talexa Weeter             =  +3.27      176  |   +1.27  616 |   +2.00  201 |  +28.34  158 |  Oklahoma St.
 293  Oluchi Okananwa           =  +3.27      302  |   +2.95  115 |   +0.32 1250 |  +18.17  418 |  Maryland
 294  Chloe Sotell              =  +3.27      118  |   +1.87  364 |   +1.40  431 |  +41.09   30 |  Maryland
 295  Madison O'Connor          =  +3.25      145  |   +0.59 1052 |   +2.67   71 |  +14.86  515 |  Montana St.
 296  Trista Fayta              =  +3.25      352  |   +2.05  299 |   +1.20  532 |  +14.65  524 |  Illinois St.
 297  Fliss Henderson           =  +3.23      321  |   +1.71  415 |   +1.51  381 |   +8.02  850 |  Columbia
 298  Meghan Andersen           =  +3.22      320  |   +1.55  484 |   +1.68  316 |  +10.76  683 |  Fairfield
 299  Jordin Blackmon           =  +3.21      261  |   +1.52  490 |   +1.69  309 |  +20.68  352 |  Rice
 300  Keziah Lofton             =  +3.21      100  |   +0.96  779 |   +2.24  138 |  +46.53   11 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Destiny Agubata           =  +3.21      381  |   +2.84  129 |   +0.36 1209 |  +10.19  715 |  Georgetown
 302  Ellie Brueggemann         =  +3.21      212  |   +3.94   43 |   -0.73 2313 |  +23.27  277 |  Oklahoma St.
 303  Marya Boiko               =  +3.20      131  |   +1.20  653 |   +2.00  200 |  +36.16   62 |  Maryland
 304  Olivia Jones              =  +3.20      378  |   +2.42  212 |   +0.78  823 |   +6.98  915 |  Harvard
 305  Jordan Speiser            =  +3.18      343  |   +2.07  293 |   +1.11  582 |  +20.57  355 |  Oklahoma
 306  Ehis Etute                =  +3.18      383  |   +3.58   67 |   -0.40 2032 |  +14.39  537 |  Oregon
 307  Aneisha Scott             =  +3.18      385  |   +2.81  134 |   +0.37 1207 |  +15.28  504 |  Richmond
 308  Katie Collins             =  +3.18      311  |   +2.63  170 |   +0.55 1025 |  +10.28  710 |  Penn
 309  Savannah Henderson        =  +3.17      273  |   +2.47  202 |   +0.70  887 |  +22.13  311 |  Florida St.
 310  Erin Woodson              =  +3.17      214  |   +2.36  225 |   +0.81  793 |  +17.54  435 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Laia Conesa               =  +3.16      288  |   +2.29  239 |   +0.87  745 |  +17.23  441 |  Utah
 312  Payton Hull               =  +3.15      240  |   +1.86  367 |   +1.30  476 |  +18.35  415 |  Abilene Christian
 313  Shania James              =  +3.15      326  |   +1.03  745 |   +2.12  169 |  +10.91  672 |  SMU
 314  Rachel Thatcher           =  +3.15      315  |   +2.20  262 |   +0.95  685 |  +10.52  697 |  Penn
 315  Adaline Sheplee           =  +3.14      286  |   +2.47  200 |   +0.67  914 |  +16.97  448 |  Wisconsin
 316  Samantha Voll             =  +3.14      233  |   +1.57  469 |   +1.56  363 |  +10.35  708 |  St. Thomas (MN)
 317  Arisa Ihara               =  +3.13      330  |   +2.66  162 |   +0.47 1098 |  +16.59  465 |  Richmond
 318  Anya McKenzie             =  +3.13      190  |   +1.73  411 |   +1.40  430 |  +16.67  460 |  New Hampshire
 319  Hope Hassmann             =  +3.13      281  |   +2.38  219 |   +0.75  846 |  +15.96  482 |  Idaho
 320  Nuria Jurjo               =  +3.13      240  |   +1.49  502 |   +1.63  331 |  +19.51  380 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Gigi Bower                =  +3.11      143  |   +1.52  491 |   +1.59  352 |  +12.82  585 |  Ohio
 322  Fatmata Janneh            =  +3.11      267  |   +2.19  265 |   +0.92  709 |  +22.70  290 |  Tennessee
 323  Rainey Welson             =  +3.11      229  |   +1.18  661 |   +1.93  227 |  +20.11  363 |  Maryland
 324  Alisa Williams            =  +3.10      213  |   +1.60  454 |   +1.50  387 |  +24.64  242 |  Indiana
 325  Keanna Salave'a           =  +3.09      222  |   +1.19  656 |   +1.91  232 |  +18.38  411 |  Idaho
 326  Emilee Fox                =  +3.08      277  |   +3.75   54 |   -0.67 2260 |   +4.09 1160 |  South Dakota St.
 327  Taylor Barbot             =  +3.07      336  |   +2.38  218 |   +0.69  901 |  +23.95  259 |  Pittsburgh
 328  Dakota Howard             =  +3.06      244  |   +0.85  854 |   +2.21  148 |  +21.23  337 |  Georgia
 329  Candy Edokpaigbe          =  +3.05      356  |   +1.39  555 |   +1.66  321 |  +10.81  679 |  San Francisco
 330  Sophie Burrows            =  +3.05      242  |   +2.82  133 |   +0.23 1355 |  +16.87  454 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Emma Broliron             =  +3.05      171  |   +1.41  543 |   +1.64  328 |  +28.23  160 |  Michigan St.
 332  Grace Oliver              =  +3.05      293  |   +2.24  253 |   +0.80  803 |  +10.69  686 |  Boston College
 333  Bralyah Miller            =  +3.04      107  |   +2.08  290 |   +0.96  678 |  +17.87  426 |  North Texas
 334  Ciara Byars               =  +3.04       89  |   +1.79  391 |   +1.25  498 |  +47.09    9 |  Michigan
 335  Macie Arzner              =  +3.04      191  |   +1.51  494 |   +1.53  375 |  +27.74  171 |  Pittsburgh
 336  Ariyana Cradle            =  +3.03      201  |   +1.31  588 |   +1.72  295 |  +28.22  161 |  Louisville
 337  Addison Harris            =  +3.03      180  |   -0.06 1590 |   +3.09   34 |  +10.73  684 |  Montana St.
 338  Aliyahna Morris           =  +3.02      316  |   +2.10  285 |   +0.92  713 |   +9.75  741 |  Arizona
 339  Ellie Muller              =  +3.01      242  |   +3.27   91 |   -0.26 1889 |  +16.36  471 |  Missouri
 340  Cali Smallwood            =  +3.00      178  |   +2.57  183 |   +0.43 1138 |  +25.80  204 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Milan Brown               =  +3.00      336  |   +0.15 1410 |   +2.85   55 |  +16.63  463 |  Georgia
 342  Jamison Philip            =  +2.98      176  |   +0.68  978 |   +2.30  124 |  +12.47  599 |  Montana St.
 343  Ahrray Young              =  +2.97      246  |   +1.11  700 |   +1.86  249 |  +10.76  682 |  UC Irvine
 344  Reniya Kelly              =  +2.97      323  |   +1.68  428 |   +1.29  479 |  +11.11  662 |  North Carolina
 345  Lili Krasovec             =  +2.97      309  |   +0.81  887 |   +2.16  162 |  +25.35  215 |  Butler
 346  Ruby Whitehorn            =  +2.96      340  |   +1.79  392 |   +1.18  545 |  +23.14  280 |  Arizona St.
 347  Taylor Barnes             =  +2.96      357  |   +1.46  519 |   +1.50  383 |  +20.28  362 |  California
 348  Aiyana Mitchell           =  +2.96      223  |   +1.51  492 |   +1.45  412 |  +28.15  162 |  Vanderbilt
 349  Olivia Hamlin             =  +2.96      358  |   +2.68  158 |   +0.28 1296 |  +18.78  401 |  BYU
 350  Albina Syla               =  +2.95      235  |   +1.86  368 |   +1.10  590 |  +24.65  241 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Shannon Dowell            =  +2.95      304  |   +1.24  627 |   +1.71  297 |  +19.53  378 |  California
 352  Caliyah DeVillasee        =  +2.95      352  |   +1.94  337 |   +1.01  646 |   +9.27  764 |  Cincinnati
 353  Josephine Fontana         =  +2.95      287  |   +1.58  467 |   +1.37  443 |  +18.03  421 |  Richmond
 354  Katie Fiso                =  +2.94      447  |   +3.90   46 |   -0.96 2509 |  +12.49  598 |  Oregon
 355  Clare Coyle               =  +2.94      369  |   +1.04  733 |   +1.90  236 |  +12.77  586 |  Furman
 356  Anete Adler               =  +2.94      106  |   +1.85  372 |   +1.09  596 |  +27.07  185 |  Colorado
 357  Rhyan Mogel               =  +2.93      250  |   +1.22  645 |   +1.71  299 |  +12.76  587 |  Portland
 358  Lainie Douglas            =  +2.93      274  |   +1.92  343 |   +1.00  652 |   +9.81  740 |  Missouri St.
 359  Jayda Brown               =  +2.92      240  |   +0.29 1292 |   +2.64   75 |  +24.57  246 |  Tulane
 360  Aga Makurat               =  +2.92      340  |   +1.48  512 |   +1.44  414 |  +18.68  402 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Leah Harmon               =  +2.92      252  |   +1.75  408 |   +1.17  549 |  +24.59  245 |  Minnesota
 362  Milena Lund               =  +2.92      174  |   +1.90  350 |   +1.02  643 |  +16.33  472 |  UMass Lowell
 363  Jill Jekot                =  +2.91      263  |   +2.19  266 |   +0.72  871 |   +1.81 1332 |  Saint Joseph's
 364  Journey Houston           =  +2.91      227  |   +2.27  244 |   +0.63  942 |  +21.36  330 |  Iowa
 365  Jailyn Banks              =  +2.91      256  |   +0.81  886 |   +2.10  177 |  +18.32  416 |  Georgia
 366  Nene Ndiaye               =  +2.90      393  |   +2.42  214 |   +0.49 1078 |  +20.07  366 |  Oklahoma St.
 367  Sophie Glancey            =  +2.90      309  |   +2.91  119 |   -0.01 1614 |  +10.21  713 |  Santa Clara
 368  Addison Deal              =  +2.89      295  |   +3.18   98 |   -0.28 1909 |  +17.36  439 |  Wisconsin
 369  Shay Bollin               =  +2.89      200  |   +1.64  440 |   +1.25  505 |  +21.10  345 |  Wisconsin
 370  Mailien Rolf              =  +2.88      306  |   +1.66  434 |   +1.22  523 |  +10.60  694 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Pania Davis               =  +2.88      131  |   +1.90  349 |   +0.98  665 |  +34.79   71 |  Southern California
 372  Bree Robinson             =  +2.88      386  |   +0.54 1095 |   +2.33  116 |  +11.83  625 |  James Madison
 373  Kassie Ingram             =  +2.87      262  |   +1.14  686 |   +1.74  288 |   +8.53  815 |  Marshall
 374  Maya Hernandez            =  +2.84      293  |   +1.28  604 |   +1.56  365 |  +11.68  632 |  LMU (CA)
 375  Jacey Boesel              =  +2.84      207  |   +1.64  439 |   +1.20  534 |  +17.58  434 |  Idaho
 376  Lulu Twidale              =  +2.84      365  |   +1.87  363 |   +0.97  670 |  +19.33  386 |  California
 377  Syvannah Dawson           =  +2.83      238  |   +2.38  220 |   +0.46 1118 |  +18.43  409 |  St. John's (NY)
 378  Grace McCallop            =  +2.83      199  |   +0.90  816 |   +1.93  223 |  +21.63  320 |  Arkansas
 379  Gracie Merkle             =  +2.82      212  |   +1.98  322 |   +0.84  769 |  +25.24  222 |  Minnesota
 380  Phoenix Stotijn           =  +2.82      259  |   +1.03  748 |   +1.79  274 |  +14.67  523 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Maddyn Greenway           =  +2.82      190  |   +1.55  479 |   +1.26  489 |  +35.81   64 |  Kentucky
 382  Emily Fisher              =  +2.81      167  |   +0.85  860 |   +1.96  212 |  +30.92  118 |  Nebraska
 383  Addison Bjorn             =  +2.81      177  |   +2.64  165 |   +0.17 1417 |  +33.82   84 |  Texas
 384  Mya Babbitt               =  +2.81      279  |   +2.10  287 |   +0.71  876 |  +19.56  377 |  Iowa St.
 385  Rachael Okokoh            =  +2.81      160  |   +0.28 1306 |   +2.53   85 |  +30.42  128 |  Ole Miss
 386  Maggie Mendelson          =  +2.80      256  |   +0.28 1303 |   +2.53   89 |   +9.43  756 |  Pepperdine
 387  Camdyn Nelson             =  +2.80      372  |   +2.55  186 |   +0.25 1330 |   +5.94 1005 |  Northwestern
 388  Natasa Tausova            =  +2.80      207  |   +2.11  282 |   +0.69  896 |  +14.44  533 |  San Francisco
 389  Dionna Gray               =  +2.80      181  |   -0.23 1751 |   +3.02   41 |  +16.22  476 |  Arizona
 390  Skylar Forbes             =  +2.79      321  |   +1.91  348 |   +0.88  737 |  +15.48  499 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Zoe Best                  =  +2.78      278  |   +0.89  826 |   +1.88  242 |   +4.09 1157 |  Charlotte
 392  Kyndal Walker             =  +2.77      172  |   +1.14  681 |   +1.62  334 |   +4.85 1084 |  Georgia Tech
 393  Maya Anderson             =  +2.76      116  |   +0.60 1040 |   +2.16  161 |  +33.69   85 |  Ole Miss
 394  Emma Risch                =  +2.76      252  |   +1.96  327 |   +0.80  810 |  +19.51  379 |  Florida St.
 395  Breanna Williams          =  +2.75      183  |   +2.91  120 |   -0.15 1745 |  +15.75  490 |  Arizona
 396  Khyala Ngodu              =  +2.75      265  |   +0.91  807 |   +1.83  262 |  +16.56  466 |  West Virginia
 397  Maya Foz                  =  +2.74      267  |   +1.50  495 |   +1.24  512 |   +9.41  757 |  Grand Canyon
 398  Ally Sweeney              =  +2.73      414  |   +2.67  161 |   +0.05 1552 |  +14.02  548 |  Richmond
 399  EJ Bender                 =  +2.71      179  |   +2.63  168 |   +0.07 1532 |   +6.98  916 |  Villanova
 400  Nevaeh Foster             =  +2.71      295  |   +1.11  696 |   +1.59  353 |  +10.05  726 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Alexia Bujold             =  +2.70      335  |   +1.23  640 |   +1.47  399 |   +7.81  862 |  UAlbany
 402  Mariam Traore             =  +2.70      138  |   +2.46  205 |   +0.24 1341 |  +26.47  196 |  BYU
 403  Bonnie Deas               =  +2.68      219  |   +0.82  874 |   +1.86  250 |  +23.94  260 |  UCLA
 404  Johnea Donahue            =  +2.68      368  |   +2.73  148 |   -0.06 1656 |   +9.24  769 |  Georgetown
 405  Grace Ezebilo             =  +2.68      365  |   +0.77  918 |   +1.90  233 |   +8.25  830 |  SMU
 406  Callin Hake               =  +2.67      312  |   +1.60  455 |   +1.08  605 |  +19.22  388 |  Oklahoma St.
 407  Riley Makalusky           =  +2.67      172  |   +1.48  508 |   +1.18  542 |  +24.97  229 |  Tennessee
 408  Brynn McGaughy            =  +2.67      269  |   +1.88  358 |   +0.78  820 |  +25.29  218 |  Washington
 409  Tori Schlagel             =  +2.66      263  |   +1.18  663 |   +1.49  395 |   +9.90  736 |  South Dakota
 410  Maysen Hill               =  +2.66      250  |   +1.95  331 |   +0.71  877 |  +27.92  165 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Lourdes Da Silva Costa    =  +2.66      339  |   +0.78  914 |   +1.88  243 |   +9.20  770 |  George Mason
 412  Zoe Borter                =  +2.66      280  |   +1.03  742 |   +1.63  333 |  +11.23  653 |  UC Santa Barbara
 413  Caitlin Kramer            =  +2.66      367  |   +1.40  549 |   +1.26  496 |  +15.07  509 |  Colorado St.
 414  Sophie Swanson            =  +2.65      335  |   +2.64  167 |   +0.01 1591 |   +7.63  869 |  Dayton
 415  Knisha Godfrey            =  +2.64      171  |   +1.27  615 |   +1.37  441 |  +31.15  114 |  Ole Miss
 416  Aniah Alexis              =  +2.64      352  |   +0.66  991 |   +1.98  208 |  +16.16  477 |  Rice
 417  Halle Vice                =  +2.64       98  |   +1.23  638 |   +1.41  428 |  +25.91  202 |  Marquette
 418  Dora Toman                =  +2.63      274  |   +1.50  499 |   +1.13  564 |  +19.08  391 |  Tulsa
 419  Emily McElmurry           =  +2.62      262  |   +2.06  296 |   +0.56 1010 |   +8.24  832 |  Eastern Wash.
 420  Kaylah Turner             =  +2.62      335  |   +2.58  181 |   +0.04 1568 |   +6.21  980 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Alicia Newell             =  +2.62      322  |   +1.63  443 |   +0.99  657 |   +7.72  866 |  George Washington
 422  BO.FROST                  =  +2.62       88  |   +1.42  537 |   +1.20  533 |  +29.61  140 |  Georgetown
 423  Isi Etute                 =  +2.62      214  |   +1.53  488 |   +1.09  597 |  +30.31  131 |  Texas
 424  Charnelle Hoof            =  +2.61      232  |   +0.48 1148 |   +2.14  166 |   +4.79 1092 |  Nicholls
 425  Mekhia Chase              =  +2.61      307  |   +2.23  255 |   +0.38 1188 |  +16.27  474 |  Fresno St.
 426  Emilee Skinner            =  +2.60      164  |   +1.23  634 |   +1.37  442 |  +17.25  440 |  Duke
 427  Jhai Johnson              =  +2.60      192  |   +1.25  621 |   +1.35  453 |  +30.40  129 |  Vanderbilt
 428  Reychel Douglas           =  +2.60      152  |   +0.79  903 |   +1.81  270 |  +22.78  286 |  Rice
 429  Jocelyn Faison            =  +2.60      196  |   +0.76  923 |   +1.83  263 |  +21.57  322 |  Iowa
 430  Olivia Jones              =  +2.60      315  |   +1.63  444 |   +0.97  668 |  +25.04  227 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Sitaya Fagan              =  +2.59      171  |   +1.72  413 |   +0.87  746 |  +31.65  105 |  Southern California
 432  Khady Leye                =  +2.59      314  |   +3.28   90 |   -0.69 2279 |   +9.69  746 |  NC State
 433  Laura Williams            =  +2.59      171  |   +0.51 1116 |   +2.07  184 |  +27.45  178 |  Southern California
 434  Adeang Ring               =  +2.58      180  |   +1.39  556 |   +1.19  539 |  +14.82  520 |  Virginia
 435  Ines Goryanova            =  +2.58      169  |   +1.99  315 |   +0.59  978 |  +34.74   72 |  Baylor
 436  Bella Flemings            =  +2.58      193  |   +1.50  497 |   +1.08  604 |  +15.80  489 |  Duke
 437  Saniyah Craig             =  +2.58      321  |   +2.01  314 |   +0.57  996 |   +6.88  923 |  Temple
 438  Kalysta Martin            =  +2.58      194  |   +1.19  655 |   +1.39  436 |   +6.47  959 |  North Texas
 439  Ines Noguero              =  +2.57      277  |   +1.77  396 |   +0.80  808 |   +6.47  958 |  Georgia Tech
 440  Mataya Gayle              =  +2.57      308  |   +2.60  179 |   -0.03 1633 |   +9.00  780 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Ella Uriarte              =  +2.56      281  |   +1.37  564 |   +1.20  535 |  +14.84  517 |  Idaho
 442  Jaylah Lampley            =  +2.56      371  |   +1.43  525 |   +1.13  567 |  +19.64  376 |  Rutgers
 443  Chrysta Narcisse          =  +2.55      288  |   +0.18 1376 |   +2.37  108 |  +12.46  601 |  Southern Miss.
 444  Emma Troxell              =  +2.55      174  |   +1.70  423 |   +0.86  757 |  +19.77  371 |  Abilene Christian
 445  Julianna LaMendola        =  +2.55      260  |   +1.50  500 |   +1.05  617 |  +16.26  475 |  Miami (OH)
 446  Doneelah Washington       =  +2.54      240  |   +1.07  714 |   +1.46  401 |  +25.42  213 |  Ole Miss
 447  Natassja Kolff            =  +2.52       89  |   +0.68  976 |   +1.84  261 |  +37.17   54 |  Rutgers
 448  Edie Clarke               =  +2.52      251  |   +0.56 1078 |   +1.96  214 |  +17.10  445 |  Clemson
 449  Jadyn Donovan             =  +2.52       95  |   +0.61 1027 |   +1.90  235 |  +25.52  211 |  Duke
 450  Stefanie Ingram           =  +2.52      337  |   +1.85  371 |   +0.67  921 |  +12.00  624 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Marie Outlay              =  +2.51      318  |   +0.78  915 |   +1.74  289 |   +4.67 1101 |  Detroit Mercy
 452  Brooke Moore              =  +2.51      179  |   +1.02  753 |   +1.50  391 |  +21.48  325 |  St. John's (NY)
 453  Zawadi Ogot               =  +2.51      224  |   +0.90  817 |   +1.61  340 |  +17.96  424 |  Fresno St.
 454  Crystal Henderson         =  +2.51      360  |   +1.41  541 |   +1.10  591 |  +22.46  298 |  Texas St.
 455  Vittoria Blasigh          =  +2.50      450  |   +2.11  281 |   +0.39 1176 |  +11.18  658 |  UCF
 456  McKenzie Mathurin         =  +2.50      383  |   +3.49   72 |   -0.99 2541 |  +10.77  681 |  Missouri
 457  Kristina Ouimette         =  +2.49      260  |   +2.14  275 |   +0.35 1227 |   +6.14  984 |  Green Bay
 458  Mia Moore                 =  +2.49      342  |   +1.07  715 |   +1.42  425 |  +16.93  450 |  Clemson
 459  Ja'Quoia Jones-Brown      =  +2.49      228  |   +1.69  424 |   +0.79  813 |  +15.86  485 |  James Madison
 460  Hailey Adams              =  +2.49      361  |   -0.04 1576 |   +2.53   87 |  +15.52  495 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Kierra Morrow             =  +2.49      226  |   +0.30 1278 |   +2.18  157 |   +6.95  918 |  Elon
 462  Lauren Whittaker          =  +2.48      319  |   +1.27  611 |   +1.21  528 |   +6.76  933 |  Gonzaga
 463  Nylah Wilson              =  +2.48      176  |   +0.98  767 |   +1.50  384 |  +18.62  403 |  West Virginia
 464  Louann Battiston          =  +2.48      377  |   +0.12 1430 |   +2.36  111 |  +15.28  503 |  Rice
 465  Lilly Williams            =  +2.48      119  |   +1.38  560 |   +1.10  588 |  +32.37   95 |  Michigan St.
 466  Kayla Nelms               =  +2.48      176  |   +2.52  191 |   -0.04 1636 |  +31.17  113 |  Baylor
 467  Mary Ashley Stevenson     =  +2.46      326  |   +0.81  884 |   +1.65  323 |   +8.02  847 |  Columbia
 468  Amiya Joyner              =  +2.46      191  |   +1.92  347 |   +0.54 1031 |  +28.65  155 |  Louisville
 469  LA Sneed                  =  +2.46      216  |   +2.29  240 |   +0.17 1413 |  +26.12  200 |  Oklahoma St.
 470  Kimora Fields             =  +2.46      191  |   +1.92  344 |   +0.54 1034 |  +22.51  297 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Ksenija Scepanovic        =  +2.46      330  |   +0.54 1098 |   +1.92  230 |   +4.46 1122 |  Seton Hall
 472  Addy Brown                =  +2.46      229  |   +1.28  606 |   +1.18  547 |  +21.21  339 |  UCLA
 473  Aurora Sørbye             =  +2.45      306  |   +2.26  251 |   +0.19 1389 |  +11.27  650 |  Wake Forest
 474  Amber Tretter             =  +2.44      228  |   +0.69  965 |   +1.75  287 |  +18.46  408 |  Miami (OH)
 475  Kylee Fox                 =  +2.44      283  |   +2.76  145 |   -0.32 1958 |  +10.33  709 |  Santa Clara
 476  Queen Ikhiuwu             =  +2.44      192  |   +0.55 1088 |   +1.89  239 |  +15.92  483 |  Rhode Island
 477  Maggie Warpus             =  +2.43      201  |   +0.64 1007 |   +1.79  273 |   +8.77  798 |  Oregon St.
 478  Alancia Ramsey            =  +2.41      290  |   +1.40  548 |   +1.01  649 |  +22.20  309 |  Pittsburgh
 479  Ines Garcia Monje         =  +2.41      171  |   +1.06  722 |   +1.35  454 |  +12.43  602 |  Davidson
 480  Tiara Thompson            =  +2.40      191  |   +0.39 1213 |   +2.01  196 |  +15.46  500 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Olivia Anderson           =  +2.40      159  |   +0.80  896 |   +1.60  348 |  +15.87  484 |  UC Santa Barbara
 482  Ky'She Lunan              =  +2.40      321  |   +0.86  845 |   +1.54  372 |  +11.80  626 |  NC State
 483  Emily McDonald            =  +2.40      192  |   +2.05  298 |   +0.35 1226 |  +33.84   83 |  Kentucky
 484  Zoey Ward                 =  +2.39      456  |   +2.28  242 |   +0.11 1485 |   +6.05  993 |  DePaul
 485  Moriah Murray             =  +2.39      316  |   +2.01  310 |   +0.38 1197 |   +9.13  774 |  Florida
 486  Lauren Olsen              =  +2.39      320  |   +2.65  164 |   -0.26 1885 |   +7.60  873 |  California Baptist
 487  Saniyah King              =  +2.39      307  |   +0.23 1346 |   +2.16  163 |   +3.28 1221 |  Seton Hall
 488  Alicia Courthiau          =  +2.39      288  |   +2.07  294 |   +0.31 1257 |  +14.85  516 |  Wisconsin
 489  Kelsey Joens              =  +2.38      341  |   +1.32  586 |   +1.06  613 |   +1.63 1349 |  Villanova
 490  Tayla Thomas              =  +2.38      201  |   +1.77  399 |   +0.61  963 |  +23.89  261 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Lily Carmody              =  +2.38      357  |   +1.75  405 |   +0.62  949 |   +5.96 1004 |  Northwestern
 492  Johanna Potter            =  +2.38      191  |   +0.04 1502 |   +2.34  115 |  +10.84  678 |  Stony Brook
 493  Caya Smith                =  +2.37      276  |   +1.81  385 |   +0.56 1008 |  +23.87  264 |  Oklahoma
 494  Gabby Grantham-Medley     =  +2.37      276  |   +2.29  236 |   +0.08 1531 |  +11.16  659 |  Duquesne
 495  Taylor Henderson          =  +2.37      362  |   +2.34  229 |   +0.03 1576 |  +10.72  685 |  Purdue
 496  Delanie Hill              =  +2.37      335  |   +2.01  312 |   +0.36 1218 |  +11.21  655 |  Rhode Island
 497  Marley Washenitz          =  +2.37      217  |   +2.18  271 |   +0.19 1393 |   +5.48 1033 |  UNLV
 498  Maia Jones                =  +2.36      280  |   +3.40   79 |   -1.04 2579 |   +9.91  735 |  Santa Clara
 499  Grace Kingery             =  +2.36      364  |   +1.04  738 |   +1.32  460 |   -1.93 1632 |  Ball St.
 500  Kendall Bennett           =  +2.35      401  |   +1.66  436 |   +0.69  897 |   +1.83 1327 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Mary-Anna Asare           =  +2.34      383  |   +2.04  302 |   +0.30 1268 |   +8.70  802 |  Virginia
 502  Martina Borrellas         =  +2.34      278  |   +1.87  362 |   +0.47 1104 |  +12.14  617 |  Rhode Island
 503  JBionna Robinson          =  +2.34       87  |   +0.60 1038 |   +1.74  291 |  +24.74  233 |  Georgetown
 504  Jordan Hunter             =  +2.34      297  |   +1.17  669 |   +1.17  553 |   +5.33 1045 |  Memphis
 505  Cyanne Coe                =  +2.33      232  |   +0.57 1071 |   +1.76  281 |  +10.88  674 |  Fairfield
 506  Amayah Garcia             =  +2.33      202  |   +1.61  451 |   +0.72  869 |  +24.07  256 |  Washington
 507  Journee Hampton           =  +2.32      236  |   +1.30  597 |   +1.02  640 |   +7.54  878 |  UT Arlington
 508  Jasmine Bascoe            =  +2.32      432  |   +1.94  334 |   +0.37 1201 |   +1.21 1381 |  Villanova
 509  Ella Bobe                 =  +2.31      161  |   +1.85  370 |   +0.46 1117 |   -0.04 1501 |  Southern Ind.
 510  Lauryn Madsen             =  +2.31      255  |   +1.05  728 |   +1.26  494 |   +8.18  836 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  MacKenzie Givens          =  +2.30      300  |   +1.86  366 |   +0.44 1128 |   +8.12  840 |  Marquette
 512  Deb Okechukwu             =  +2.30       95  |   +1.57  470 |   +0.73  857 |  +19.95  369 |  Stony Brook
 513  Saniya Burks              =  +2.30      325  |   +1.42  534 |   +0.88  736 |  +22.26  307 |  Texas St.
 514  Carter McCray             =  +2.30      127  |   +1.58  461 |   +0.71  875 |  +30.95  117 |  Michigan St.
 515  Rhema Collins             =  +2.30      226  |   +1.69  425 |   +0.60  971 |  +11.07  667 |  Texas Tech
 516  Brooke Coffey             =  +2.29      113  |   +0.54 1099 |   +1.75  286 |  +37.80   48 |  Alabama
 517  Evelina Otto              =  +2.29      171  |   +1.95  332 |   +0.34 1235 |  +17.77  428 |  Utah
 518  Aryss Macktoon            =  +2.28      166  |   +0.89  825 |   +1.39  435 |  +22.39  302 |  Mississippi St.
 519  Danielle Osho             =  +2.28      263  |   +1.10  704 |   +1.18  546 |  +12.34  606 |  Auburn
 520  Logyn Greer               =  +2.27      266  |   +1.18  662 |   +1.09  593 |  +13.55  558 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Sa'Mya Wyatt              =  +2.27      290  |   +1.76  401 |   +0.51 1057 |  +16.86  455 |  St. John's (NY)
 522  Lily Zeinstra             =  +2.27      352  |   +1.59  459 |   +0.68  907 |   +0.70 1429 |  FGCU
 523  Madalena Amaro            =  +2.27      323  |   +0.40 1208 |   +1.88  244 |  +10.16  717 |  Monmouth
 524  Mafalda Monteiro          =  +2.27      197  |   +0.77  917 |   +1.50  390 |   +6.25  976 |  Bowling Green
 525  Katie Vasecka             =  +2.25      276  |   +1.99  318 |   +0.27 1303 |   +1.32 1370 |  South Dakota St.
 526  Alexa Kinas               =  +2.25      355  |   +0.29 1289 |   +1.96  215 |  +17.79  427 |  Tulsa
 527  Meadow Roland             =  +2.24      248  |   +1.17  668 |   +1.07  608 |   +2.54 1278 |  UNLV
 528  Taylee Chirrick           =  +2.23      236  |   +0.80  897 |   +1.44  417 |   +6.44  961 |  Montana St.
 529  Ja'Kyah Smith             =  +2.23      269  |   +0.50 1127 |   +1.73  293 |  +21.31  334 |  Tulane
 530  Kambree Taylor            =  +2.22      237  |   +1.11  697 |   +1.11  580 |  +18.88  398 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Allison Heathcock         =  +2.22      287  |   +0.61 1031 |   +1.61  337 |   +5.09 1063 |  Creighton
 532  Hila Karsh                =  +2.22      158  |   +1.51  493 |   +0.71  879 |  +12.60  592 |  Xavier
 533  Allie Turner              =  +2.20      387  |   +0.80  898 |   +1.41  426 |   +5.29 1049 |  Gonzaga
 534  Bergan Kinnebrew          =  +2.20      247  |   +1.34  579 |   +0.86  755 |   +2.12 1312 |  UNLV
 535  Aniah Smith               =  +2.20      179  |   +2.57  182 |   -0.37 2010 |   +2.21 1300 |  Jacksonville
 536  Martina Anyango           =  +2.19      208  |   +1.46  516 |   +0.73  864 |  +14.23  540 |  Texas Tech
 537  Gracie Grzesk             =  +2.19      183  |   +2.77  144 |   -0.58 2194 |   +8.94  783 |  Green Bay
 538  Ana Pinheiro              =  +2.19      230  |   +0.97  772 |   +1.21  526 |  +16.04  480 |  Idaho
 539  Kennedy Austin            =  +2.19      255  |   +1.45  521 |   +0.73  856 |  +11.68  633 |  UMBC
 540  Tutu Clayton              =  +2.18      328  |   +1.40  550 |   +0.78  821 |   +8.76  799 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Delaney Gibb              =  +2.18      298  |   +1.71  418 |   +0.47 1095 |  +18.56  406 |  BYU
 542  Desrae Kyles              =  +2.18      168  |   +0.64 1009 |   +1.54  371 |  +24.06  257 |  Ole Miss
 543  Gabby Spink               =  +2.17      210  |   +0.56 1075 |   +1.61  339 |   +9.99  729 |  Saint Louis
 544  Divine Dibula             =  +2.17      252  |   +1.46  517 |   +0.71  883 |   +9.73  743 |  Monmouth
 545  Jess Ross                 =  +2.17      228  |   +1.23  630 |   +0.94  698 |   +2.76 1267 |  Massachusetts
 546  Mallory Heyer             =  +2.17      357  |   +1.95  333 |   +0.22 1366 |  +13.33  567 |  Oregon
 547  Cristina Parrella         =  +2.16      140  |   +0.60 1041 |   +1.55  370 |  +13.66  553 |  Princeton
 548  Hannah Wickstrom          =  +2.15      403  |   +2.05  301 |   +0.11 1491 |  +10.25  711 |  Purdue
 549  Brittani Wells            =  +2.15      338  |   +1.15  677 |   +1.00  653 |  +15.07  510 |  Louisiana Tech
 550  Aina Cargol               =  +2.15      370  |   +0.66  989 |   +1.48  396 |   +9.53  753 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Shailyn Pinkney           =  +2.15      124  |   +0.41 1196 |   +1.74  292 |  +10.10  720 |  Seton Hall
 552  Raina Tomasicka           =  +2.15      269  |   +0.57 1070 |   +1.58  358 |  +11.60  637 |  New Mexico St.
 553  Thalia Shepard            =  +2.14      230  |   +0.02 1525 |   +2.13  168 |   +1.96 1319 |  Towson
 554  Divine Bourrage           =  +2.14      106  |   +1.15  675 |   +0.99  658 |  +38.72   43 |  Illinois
 555  Jacy Weisbrod             =  +2.14      147  |   +0.92  801 |   +1.22  520 |  +25.17  224 |  Butler
 556  Kaleo Anderson            =  +2.14      220  |   +0.62 1025 |   +1.53  376 |  +22.71  289 |  Virginia Tech
 557  Riley Weiss               =  +2.14      402  |   +2.26  250 |   -0.12 1712 |   +6.50  954 |  Columbia
 558  Mariah Clayton            =  +2.14      258  |   +1.73  412 |   +0.41 1154 |  +13.14  575 |  Southern Miss.
 559  Lucía Martínez López      =  +2.14      177  |   +0.79  906 |   +1.35  451 |  +17.64  430 |  Miami (OH)
 560  Kamora Pruitt             =  +2.13      220  |   +0.45 1163 |   +1.68  314 |  +10.23  712 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Maya Braxton-Young        =  +2.13      298  |   +0.83  871 |   +1.30  472 |   +9.36  758 |  New Hampshire
 562  Sharni Reisinger          =  +2.13      248  |   +0.48 1144 |   +1.65  325 |   +9.30  762 |  Davidson
 563  Ella Weaver               =  +2.13      311  |   +0.66  988 |   +1.46  402 |   +5.13 1059 |  Toledo
 564  Shayla Smith              =  +2.12      335  |   +1.17  665 |   +0.95  684 |   +6.06  991 |  Temple
 565  Clarence Djuela           =  +2.12      102  |   +0.60 1044 |   +1.52  377 |  +22.63  292 |  Georgetown
 566  Leia Edwards              =  +2.12      207  |   +1.58  466 |   +0.54 1026 |   +1.07 1395 |  Lehigh
 567  Mady Cartwright           =  +2.12      295  |   +0.77  920 |   +1.35  450 |  +18.10  419 |  Tulsa
 568  Zania Socka-Nguemen       =  +2.12      267  |   +1.07  716 |   +1.04  621 |  +20.95  349 |  Indiana
 569  Leah Brooks               =  +2.11      159  |   +0.60 1045 |   +1.52  380 |  +30.49  125 |  Alabama
 570  Malia Ruud                =  +2.11      235  |   +0.24 1333 |   +1.87  247 |   +1.33 1367 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  S'Mya Nichols             =  +2.10      352  |   +1.30  595 |   +0.80  798 |   +8.56  811 |  Kansas
 572  Tyreona Sibley            =  +2.10      204  |   +1.25  622 |   +0.85  761 |  +19.45  382 |  Georgia
 573  Kendall Puryear           =  +2.09      277  |   +0.81  881 |   +1.28  481 |  +10.12  719 |  South Fla.
 574  Jalynn Bristow            =  +2.09      337  |   +0.19 1368 |   +1.90  234 |  +10.58  696 |  Texas Tech
 575  Nyadieng Yiech            =  +2.09      340  |   +1.36  568 |   +0.73  862 |   +6.73  935 |  Grand Canyon
 576  Leah Philpotts            =  +2.09      198  |   -0.80 2291 |   +2.89   50 |  +10.66  688 |  Stony Brook
 577  Alisha Peavy              =  +2.08      260  |   +0.81  890 |   +1.28  482 |  +18.35  414 |  Tulsa
 578  Trystan James             =  +2.08      253  |   +2.26  252 |   -0.18 1778 |   +2.48 1282 |  UNLV
 579  Libby Hutton              =  +2.08      301  |   +2.50  196 |   -0.42 2051 |   +4.25 1141 |  Boise St.
 580  Adja Kane                 =  +2.07      327  |   +1.55  478 |   +0.52 1049 |   +9.26  765 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kaety L'Amoreaux          =  +2.07      370  |   +1.84  380 |   +0.23 1351 |   +8.04  846 |  Fairfield
 582  Joy Egbuna                =  +2.07      100  |   +1.45  520 |   +0.61  958 |  +29.13  146 |  Florida St.
 583  Heather Baymon            =  +2.06      248  |   +1.59  457 |   +0.47 1096 |   -1.31 1578 |  Northern Colo.
 584  Dymonique Maxie           =  +2.05      216  |   +1.49  503 |   +0.56 1012 |   +9.13  775 |  UC San Diego
 585  Ashley Knox               =  +2.05       89  |   +1.62  446 |   +0.43 1137 |  +21.25  336 |  Auburn
 586  Edessa Noyan              =  +2.04      138  |   +2.22  257 |   -0.18 1775 |  +31.51  106 |  Nebraska
 587  Rylee Little              =  +2.03      208  |   +1.10  706 |   +0.93  701 |  +18.40  410 |  Utah
 588  Alyssa Ervin              =  +2.03      364  |   +1.55  481 |   +0.48 1084 |  +11.50  643 |  Furman
 589  Brooklynn Haywood         =  +2.03      273  |   +1.70  422 |   +0.33 1240 |  +12.74  588 |  Oregon
 590  Koko Akridge              =  +2.02      357  |   -0.06 1596 |   +2.09  182 |   +7.61  871 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Prasayus Notoa            =  +2.02      282  |   +1.48  511 |   +0.55 1021 |  +17.99  423 |  BYU
 592  Heidi Williams            =  +2.02      286  |   +0.91  811 |   +1.11  577 |  +10.39  705 |  UMBC
 593  Yu Han Lin                =  +2.02      321  |   +1.25  623 |   +0.78  827 |   +5.04 1070 |  Marquette
 594  LaNae' Corbett            =  +2.02      217  |   -0.25 1768 |   +2.27  133 |   +7.28  894 |  Elon
 595  Safi Kolliegbo            =  +2.02      253  |   +1.35  576 |   +0.67  912 |   +3.61 1195 |  Delaware
 596  GiGi Battle               =  +2.02      179  |   +1.55  482 |   +0.47 1099 |  +23.78  266 |  Indiana
 597  Yohana Fami               =  +2.02      161  |   -0.39 1923 |   +2.41  101 |  +19.79  370 |  St. John's (NY)
 598  Olivia Tucker             =  +2.01       93  |   +1.19  658 |   +0.83  780 |  +27.64  175 |  St. John's (NY)
 599  Taylor Young              =  +2.01      326  |   +1.93  341 |   +0.09 1514 |   +4.20 1146 |  Oregon St.
 600  Abigail Wright            =  +2.01      350  |   +1.06  720 |   +0.95  686 |   +5.08 1065 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Dani Carnegie             =  +2.01      313  |   +1.42  533 |   +0.59  979 |  +19.00  393 |  Iowa
 602  Molly Lavin               =  +2.01      235  |   +0.86  848 |   +1.15  560 |   +6.92  921 |  Drexel
 603  Kaniya Boyd               =  +2.01      306  |   +0.93  796 |   +1.08  603 |   +8.85  791 |  Texas A&M
 604  Keira Lindemans           =  +2.00      130  |   +1.76  404 |   +0.25 1326 |   +7.99  852 |  Oregon St.
 605  Maddy Skorupski           =  +2.00      360  |   +2.06  297 |   -0.06 1663 |   +3.98 1169 |  Green Bay
 606  Aaliyah Roberson          =  +2.00      308  |   +2.47  198 |   -0.47 2097 |  +23.67  268 |  Alabama
 607  Kate Hollifield           =  +2.00      247  |   +1.50  496 |   +0.50 1070 |  +12.54  596 |  Western Caro.
 608  Jianna Morris             =  +2.00      346  |   +2.35  228 |   -0.35 1987 |  +12.59  594 |  Arkansas
 609  Blanca Thomas             =  +1.99      169  |   +0.39 1209 |   +1.60  350 |  +13.74  552 |  North Carolina
 610  Aubrey Beckham            =  +1.99      263  |   -0.10 1628 |   +2.09  180 |  +18.02  422 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Jillian Huerter           =  +1.99      259  |   +1.39  553 |   +0.59  976 |   +8.84  793 |  Fairfield
 612  Júlia Garcia Roig         =  +1.99      313  |   +0.35 1239 |   +1.63  330 |   +4.98 1072 |  Drexel
 613  Lilyana Fontcha           =  +1.98      189  |   +0.28 1299 |   +1.70  303 |  +12.41  604 |  New Mexico St.
 614  Caitlyn Martin            =  +1.98      172  |   -0.13 1654 |   +2.10  175 |  +15.85  486 |  Fordham
 615  Daejah Richmond           =  +1.97      294  |   +0.86  846 |   +1.11  578 |   +6.03  996 |  Memphis
 616  Nyla Brooks               =  +1.97      397  |   +1.96  328 |   +0.01 1595 |   +9.59  749 |  North Carolina
 617  Jaecy Eggers              =  +1.97      301  |   +2.18  270 |   -0.21 1823 |   +5.71 1016 |  Eastern Wash.
 618  Jamisyn Stinson           =  +1.96      205  |   +1.81  387 |   +0.15 1438 |   +4.13 1153 |  North Florida
 619  Sa'Myah Smith             =  +1.95      249  |   +1.57  473 |   +0.38 1184 |  +20.77  351 |  Oklahoma
 620  Laniah Wills              =  +1.95      186  |   +2.53  188 |   -0.59 2196 |  +22.60  293 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Dally Moreno              =  +1.95      141  |   +1.44  524 |   +0.51 1059 |   +8.23  834 |  Howard
 622  Tateyoina Harris          =  +1.94      233  |   +1.14  680 |   +0.80  804 |   +4.73 1096 |  Coastal Carolina
 623  Kejia Ran                 =  +1.94      181  |   +0.25 1327 |   +1.69  310 |  +12.67  590 |  Xavier
 624  Alyssa Jackson            =  +1.94      209  |   +1.11  698 |   +0.83  781 |   +9.08  777 |  San Diego St.
 625  Kailyn Fields             =  +1.94      246  |   +0.86  852 |   +1.08  601 |   +1.77 1339 |  Radford
 626  Clare Valentine           =  +1.93      245  |   +0.36 1232 |   +1.57  361 |   +7.29  893 |  Idaho St.
 627  Alyssa Latham             =  +1.93      236  |   +1.57  475 |   +0.36 1215 |  +20.91  350 |  Virginia Tech
 628  McKenna Johnson           =  +1.92      251  |   +1.60  452 |   +0.32 1252 |   +5.26 1051 |  Green Bay
 629  Ayanna Franks             =  +1.92      279  |   +1.33  582 |   +0.59  977 |   +2.04 1317 |  Massachusetts
 630  Sina Höllerl              =  +1.92      163  |   +1.02  752 |   +0.90  724 |  +26.77  192 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Maddie Cox                =  +1.92       92  |   +0.46 1158 |   +1.46  405 |  +21.37  329 |  NC State
 632  Alyssa Sand               =  +1.92      248  |   +0.72  951 |   +1.20  536 |   +7.03  908 |  St. Thomas (MN)
 633  Lani Smallwood            =  +1.92      115  |   +0.65  995 |   +1.27  488 |  +25.29  217 |  Mississippi St.
 634  Jaeden Pratt              =  +1.91      243  |   +0.85  861 |   +1.06  612 |  +14.62  528 |  Illinois St.
 635  Whitley Rogers            =  +1.91      232  |   +1.94  338 |   -0.02 1627 |  +13.44  561 |  Arkansas
 636  Maliyah Meeks             =  +1.91      153  |   +1.23  637 |   +0.68  904 |   +2.20 1302 |  Troy
 637  Riley Grohman             =  +1.91      192  |   +1.17  667 |   +0.74  855 |  +15.16  506 |  Abilene Christian
 638  Dyani Ananiev             =  +1.90      229  |   +1.27  612 |   +0.63  948 |   +8.83  795 |  Portland
 639  Ashanti Fox               =  +1.89      337  |   +1.48  510 |   +0.42 1151 |   +3.64 1194 |  Elon
 640  Natalia Chavez            =  +1.89      139  |   +2.05  300 |   -0.15 1748 |  +17.53  436 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Lauryn Swann              =  +1.89      153  |   +0.13 1421 |   +1.76  284 |  +27.40  179 |  Rutgers
 642  Jocelyn Land              =  +1.89      183  |   +1.77  398 |   +0.12 1470 |   +3.09 1237 |  Montana
 643  Laura Vilcinskas          =  +1.88      137  |   +1.50  498 |   +0.38 1191 |  +32.65   92 |  TCU
 644  Asha Sra                  =  +1.88      182  |   +0.02 1518 |   +1.85  252 |  +21.26  335 |  Tulane
 645  Latazia Williamson        =  +1.87      240  |   +0.94  790 |   +0.94  699 |   +9.00  781 |  South Dakota
 646  Manuella Alves            =  +1.87      129  |   +0.93  797 |   +0.94  692 |  +35.06   68 |  Illinois
 647  Karina Bystry             =  +1.87      223  |   +0.90  813 |   +0.96  675 |  +21.32  331 |  Butler
 648  Michelle Ugwah            =  +1.87      177  |   +0.26 1316 |   +1.60  347 |   +8.37  823 |  Eastern Ky.
 649  Lala Woods                =  +1.86      171  |   +1.41  544 |   +0.45 1123 |   +6.99  913 |  Maine
 650  Kaylinn Bethea            =  +1.86      198  |   +2.11  284 |   -0.24 1860 |   +0.43 1462 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Sintija Aukštikalnytė     =  +1.86      196  |   +1.78  395 |   +0.09 1517 |  +15.51  497 |  Virginia
 652  Natalie Wetzel            =  +1.86      183  |   +1.57  468 |   +0.28 1287 |  +22.34  304 |  Miami (FL)
 653  Raegan McCowan            =  +1.86      418  |   +2.36  221 |   -0.51 2125 |   +9.55  751 |  Houston
 654  Asani Ceaser              =  +1.85      205  |   +1.35  572 |   +0.50 1068 |   +6.08  990 |  Harvard
 655  Camryn Runner             =  +1.85      356  |   +1.57  474 |   +0.28 1289 |  +13.31  568 |  Colorado St.
 656  Kinley Asp                =  +1.85      373  |   +1.78  394 |   +0.07 1539 |   +4.85 1085 |  Marquette
 657  Lilly Taulelei            =  +1.85      182  |   +0.69  969 |   +1.16  558 |  +17.63  432 |  Rice
 658  Brooke Zartman            =  +1.85      148  |   +0.00 1539 |   +1.84  260 |  +21.62  321 |  Miami (OH)
 659  Niamya Holloway           =  +1.84      224  |   -0.10 1627 |   +1.94  220 |   +5.96 1003 |  Creighton
 660  Grace McDonough           =  +1.83      278  |   +1.57  472 |   +0.26 1306 |  +12.12  618 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Tiffany Barbosa           =  +1.83      124  |   +1.70  421 |   +0.13 1455 |  +16.76  457 |  Portland
 662  McKenna Murphy            =  +1.83      332  |   +1.39  554 |   +0.43 1134 |  +13.86  549 |  Colorado St.
 663  Elisa Mevius              =  +1.82      344  |   +1.41  547 |   +0.42 1146 |   +3.83 1180 |  Green Bay
 664  Tabitha Betson            =  +1.82      194  |   +0.92  804 |   +0.91  721 |  +27.73  172 |  Michigan St.
 665  Eva Ruse                  =  +1.82      331  |   +1.89  354 |   -0.07 1670 |   +4.70 1100 |  San Diego
 666  Amber Bullard             =  +1.82      241  |   +0.64 1010 |   +1.18  544 |   +8.84  794 |  Cincinnati
 667  Avery Wagner              =  +1.81      284  |   +0.56 1074 |   +1.25  500 |   +3.99 1168 |  Purdue Fort Wayne
 668  Ella Riggs                =  +1.81      132  |   +0.86  847 |   +0.95  682 |   -2.02 1639 |  Oakland
 669  Morgan Stewart            =  +1.81      279  |   +1.69  426 |   +0.12 1471 |  +17.19  442 |  Florida St.
 670  Allison Kaminski          =  +1.81       96  |   +1.56  476 |   +0.24 1333 |   -2.01 1638 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Ashlyn Rean               =  +1.81      266  |   +0.74  937 |   +1.07  610 |  +15.33  502 |  Fresno St.
 672  Lydia Chatira             =  +1.81      375  |   +1.44  522 |   +0.36 1214 |   +4.80 1091 |  Harvard
 673  Caitlyn Kramer            =  +1.80      285  |   +0.96  781 |   +0.84  768 |   +1.80 1333 |  Brown
 674  Ella Johnson              =  +1.80      160  |   -0.24 1767 |   +2.05  190 |   +6.63  942 |  Montana St.
 675  Alexis Bordas             =  +1.79      105  |   +0.43 1181 |   +1.37  444 |  +27.19  183 |  West Virginia
 676  Taylor Wilson             =  +1.79      291  |   +0.52 1113 |   +1.27  484 |   +4.90 1079 |  Army West Point
 677  Sarah Rambus              =  +1.79      270  |   +0.94  789 |   +0.85  764 |  +13.64  554 |  Syracuse
 678  Jasia Ross                =  +1.79      151  |   -0.22 1745 |   +2.00  198 |  +13.35  565 |  Austin Peay
 679  Louis Volker              =  +1.78      386  |   +1.97  323 |   -0.19 1792 |   +7.56  876 |  DePaul
 680  Kayla King                =  +1.78      180  |   +0.86  850 |   +0.92  708 |  +14.63  525 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Leyre Urdiain             =  +1.78       87  |   +0.88  840 |   +0.90  728 |  +25.73  206 |  Georgia Tech
 682  Alana Reddy               =  +1.78      218  |   +0.08 1466 |   +1.69  307 |   -0.37 1521 |  Lehigh
 683  Trynce Taylor             =  +1.77      206  |   -0.48 2010 |   +2.25  136 |  +14.42  534 |  James Madison
 684  Halli Poock               =  +1.77      363  |   +3.17  100 |   -1.40 2795 |   +8.68  805 |  Murray St.
 685  Brianna McDermott         =  +1.77      193  |   +0.98  765 |   +0.79  814 |   +0.73 1425 |  Holy Cross
 686  Addison Carr              =  +1.77      122  |   +0.90  815 |   +0.87  748 |  +26.31  198 |  Texas St.
 687  Ayanna Patterson          =  +1.77       94  |   +1.28  607 |   +0.49 1081 |  +38.72   44 |  Kentucky
 688  Kyla Abraham              =  +1.77      127  |   +0.56 1079 |   +1.21  529 |  +29.54  141 |  Baylor
 689  Alice Veilleux            =  +1.77      351  |   +1.43  530 |   +0.34 1233 |   +0.85 1412 |  Bradley
 690  Breona Hurd               =  +1.77      341  |   +1.67  432 |   +0.10 1502 |   +8.93  785 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Ivana Krajina             =  +1.77      105  |   +0.26 1319 |   +1.51  382 |  +21.07  346 |  LMU (CA)
 692  Averie Lower              =  +1.76      178  |   +0.96  783 |   +0.80  799 |  +23.38  275 |  Arizona St.
 693  Kathy Kersaint            =  +1.76      300  |   +0.51 1117 |   +1.24  509 |   +7.87  859 |  Monmouth
 694  Blair Baugus              =  +1.76      386  |   +0.11 1444 |   +1.65  324 |   +3.72 1185 |  Middle Tenn.
 695  Izzie Harms               =  +1.75      122  |   +0.06 1475 |   +1.69  311 |  +11.03  668 |  Boise St.
 696  Mya Pauldo                =  +1.75      257  |   -0.37 1896 |   +2.12  171 |  +18.86  400 |  Rutgers
 697  TaTianna Stovall          =  +1.74      197  |   +1.26  620 |   +0.47 1094 |  +12.33  608 |  Chattanooga
 698  Chelby Jordan             =  +1.73      330  |   +1.76  402 |   -0.03 1631 |   -3.86 1788 |  Belmont
 699  Jaida Civil               =  +1.73      264  |   +0.68  977 |   +1.05  619 |  +21.63  319 |  Ole Miss
 700  Kyra Bruyndoncx           =  +1.73      285  |   +0.90  821 |   +0.83  779 |   +4.30 1137 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Inia Jones                =  +1.72      262  |   +2.08  289 |   -0.36 1993 |   +5.07 1066 |  Bradley
 702  Lucile Jerome             =  +1.72      338  |   +2.27  245 |   -0.55 2162 |   +6.26  973 |  Xavier
 703  Dani Ceseretti            =  +1.72      372  |   +2.04  304 |   -0.32 1948 |   +1.18 1385 |  Villanova
 704  Eve Alexander             =  +1.71      150  |   +0.79  901 |   +0.92  712 |   +5.30 1047 |  FGCU
 705  Rebecca Donnelly          =  +1.71      286  |   +1.98  320 |   -0.27 1901 |   +4.07 1161 |  UC Davis
 706  Taliyah Parker            =  +1.70      165  |   +0.11 1443 |   +1.59  355 |  +10.20  714 |  Florida
 707  Hayleigh Breland          =  +1.69      331  |   +1.61  450 |   +0.08 1522 |  +10.09  722 |  Southern Miss.
 708  Gabby White               =  +1.69      251  |   +1.41  540 |   +0.27 1297 |  +12.84  584 |  North Carolina
 709  Ann Zachariah             =  +1.69      256  |   +1.21  649 |   +0.48 1090 |  +11.19  657 |  VCU
 710  Jaleesa Molina            =  +1.69      200  |   +0.37 1225 |   +1.31  465 |  +12.60  593 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Kierra Merchant           =  +1.68      195  |   +0.52 1112 |   +1.16  556 |   +0.75 1421 |  UTSA
 712  Gina Davorija             =  +1.67      341  |   +3.47   75 |   -1.80 2967 |   +6.82  928 |  DePaul
 713  Brooke Carlson            =  +1.67      165  |   +1.01  756 |   +0.67  919 |  +24.01  258 |  Washington
 714  Gift Ezekiel              =  +1.67      130  |   +1.34  581 |   +0.34 1236 |  +23.44  272 |  Iowa St.
 715  Nadia Moore               =  +1.67      340  |   +1.36  570 |   +0.31 1256 |  +10.01  728 |  Duquesne
 716  Vanessa McManus           =  +1.67      190  |   +1.28  605 |   +0.39 1182 |  +10.68  687 |  Monmouth
 717  Landon Forbes             =  +1.67      181  |   +1.15  679 |   +0.52 1047 |   +9.57  750 |  Missouri St.
 718  Noa Morro                 =  +1.67      162  |   -0.18 1697 |   +1.84  259 |  +35.78   65 |  LSU
 719  Daniela López             =  +1.66      274  |   +0.10 1451 |   +1.56  367 |   +4.38 1128 |  ETSU
 720  Alaina Williams           =  +1.65      197  |   +1.05  731 |   +0.61  967 |  +13.00  579 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Rhian Stokes              =  +1.65      127  |   -0.05 1585 |   +1.71  302 |   +2.27 1294 |  Saint Joseph's
 722  Skylar Jones              =  +1.65      209  |   +1.84  377 |   -0.18 1786 |  +24.48  247 |  Baylor
 723  Julia Dalan               =  +1.65      193  |   +0.65 1004 |   +1.00  651 |  +12.11  619 |  Portland
 724  Karisma Flores            =  +1.65      192  |   +0.54 1103 |   +1.11  581 |  +10.42  703 |  UC Santa Barbara
 725  Mary Hollensteiner        =  +1.65      165  |   +0.55 1091 |   +1.10  589 |   +8.66  807 |  Harvard
 726  Kyiah Prestridge          =  +1.65      231  |   +1.80  388 |   -0.16 1752 |  +14.82  519 |  Arkansas
 727  Tyi Skinner               =  +1.64      242  |   +1.15  678 |   +0.49 1072 |  +13.02  578 |  Syracuse
 728  Alonya Waldon             =  +1.64      136  |   +2.10  286 |   -0.46 2084 |   +5.87 1009 |  North Florida
 729  Ainaya Williams           =  +1.63      223  |   +0.33 1264 |   +1.31  469 |   +5.54 1030 |  Memphis
 730  Orlagh Gormley            =  +1.63      394  |   +1.59  460 |   +0.04 1565 |   -2.82 1698 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Michaela Fairwell         =  +1.62      133  |   +1.93  339 |   -0.31 1932 |  +14.42  535 |  UC San Diego
 732  Ava Uhrich                =  +1.62      331  |   +0.97  769 |   +0.64  933 |   +1.25 1377 |  Southern Utah
 733  Jayda McNabb              =  +1.62      340  |   +0.71  958 |   +0.91  720 |   +5.24 1054 |  Air Force
 734  Taliyah Logwood           =  +1.61      193  |   +1.36  571 |   +0.26 1307 |   +7.62  870 |  Temple
 735  Daniah Trammell           =  +1.61      193  |   +0.17 1382 |   +1.44  415 |  +15.13  508 |  Arkansas
 736  Ja'Kahla Craft            =  +1.61      384  |   +0.97  774 |   +0.64  936 |   +1.22 1380 |  Seton Hall
 737  Nastja Claessens          =  +1.61      449  |   +0.01 1527 |   +1.59  351 |  +13.06  576 |  Kansas St.
 738  Athena Tomlinson          =  +1.60      441  |   +0.57 1065 |   +1.03  633 |   +7.07  906 |  Boston College
 739  Paloma Garcia Rosado      =  +1.60      227  |   +0.11 1440 |   +1.49  394 |   +2.64 1272 |  Hofstra
 740  De'Naya Rippey            =  +1.60      228  |   +2.01  313 |   -0.41 2043 |  +11.73  630 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Emma Schoen               =  +1.60      150  |   +1.58  464 |   +0.02 1582 |  +17.59  433 |  Richmond
 742  Kam Herring               =  +1.60      124  |   +1.39  557 |   +0.21 1371 |  +14.29  539 |  Marquette
 743  Bella Toomey              =  +1.60      103  |   +0.17 1383 |   +1.42  420 |  +18.62  404 |  UNCW
 744  Ariel Little              =  +1.60      228  |   +0.23 1343 |   +1.37  445 |   +7.88  858 |  Stony Brook
 745  Khia Miller               =  +1.60      383  |   +1.54  485 |   +0.06 1550 |   +8.05  845 |  Georgetown
 746  Layla Davis               =  +1.60       91  |   +1.03  740 |   +0.56 1007 |   -5.40 1898 |  Northern Ariz.
 747  Daniele Paunksnyte        =  +1.59      389  |   +1.31  590 |   +0.29 1279 |   +6.93  919 |  Boston College
 748  Gianna Smith              =  +1.59      113  |   +1.26  619 |   +0.33 1244 |  +18.26  417 |  Colorado St.
 749  Natalya Hodge             =  +1.59      257  |   +0.38 1223 |   +1.22  525 |  +12.04  622 |  Missouri
 750  Kylie Buckley             =  +1.59      196  |   +0.93  791 |   +0.65  927 |   +7.85  861 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Maya Aguilar              =  +1.59      152  |   +0.74  936 |   +0.85  766 |   +3.71 1187 |  Mercyhurst
 752  Addie Biel                =  +1.59      174  |   +1.22  642 |   +0.36 1210 |   +5.62 1025 |  App State
 753  Kaelyn Hamilton           =  +1.58      313  |   +1.75  406 |   -0.17 1761 |  +10.14  718 |  Houston
 754  Jenessa Cotton            =  +1.58      142  |   -0.11 1640 |   +1.69  308 |  +11.51  640 |  Sacramento St.
 755  Eva Hamlil                =  +1.58      192  |   +0.74  933 |   +0.84  776 |  +11.23  654 |  New Mexico St.
 756  Kate Clarke               =  +1.58      448  |   +0.93  793 |   +0.65  931 |   +5.89 1008 |  DePaul
 757  Jordana Codio             =  +1.58      206  |   +0.18 1370 |   +1.40  432 |  +17.41  437 |  Georgia
 758  Amandine Amorich          =  +1.58      201  |   -0.21 1742 |   +1.79  272 |   +3.66 1193 |  Loyola Maryland
 759  Lilli Onnela              =  +1.58      250  |   +0.54 1094 |   +1.03  630 |   +2.17 1303 |  Davidson
 760  Jasleen Green             =  +1.58      280  |   +2.51  193 |   -0.93 2481 |   +7.42  888 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Teigh Yeast               =  +1.57      333  |   +0.33 1262 |   +1.24  508 |   +4.19 1148 |  Robert Morris
 762  Amy Terrian               =  +1.57      231  |   -0.19 1711 |   +1.76  282 |  +22.43  299 |  Michigan St.
 763  Natalie Picton            =  +1.57      358  |   -0.03 1567 |   +1.60  349 |   +6.95  917 |  Sacramento St.
 764  GiGi Gamble               =  +1.56      347  |   +1.48  509 |   +0.08 1521 |   +7.46  884 |  Monmouth
 765  Rachel Wirts              =  +1.56      111  |   +0.46 1160 |   +1.10  587 |   +6.30  969 |  Villanova
 766  Meghan Schultz            =  +1.56      182  |   -0.10 1626 |   +1.66  322 |   +6.57  949 |  Green Bay
 767  Samirah Mamoudou          =  +1.56      198  |   +1.70  420 |   -0.15 1741 |   -1.42 1586 |  Jacksonville
 768  Lauren Johnson            =  +1.56      244  |   +0.09 1456 |   +1.46  404 |   +2.07 1316 |  Utah Valley
 769  Lauren Jacobs             =  +1.55      166  |   +0.51 1120 |   +1.04  625 |  +24.33  249 |  Ole Miss
 770  La'Nya Foster             =  +1.55      291  |   +2.33  231 |   -0.78 2359 |   +8.37  824 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Mimi Thiero               =  +1.55       98  |   +0.73  944 |   +0.82  788 |  +30.27  134 |  Maryland
 772  Kyla Bryant               =  +1.55      233  |   +0.49 1132 |   +1.05  616 |   +6.65  939 |  Ga. Southern
 773  Myanna Hatchette          =  +1.54      317  |   +0.46 1155 |   +1.08  600 |   +5.63 1023 |  Siena
 774  Mikaia Litza              =  +1.54      470  |   +2.36  222 |   -0.82 2393 |   +5.24 1053 |  DePaul
 775  Mya Moore                 =  +1.54      292  |   +0.80  893 |   +0.74  852 |   +4.21 1144 |  Creighton
 776  Mary Carter               =  +1.54      356  |   +1.23  629 |   +0.31 1265 |   +6.72  936 |  Wake Forest
 777  Awa Fane                  =  +1.54      133  |   +0.38 1222 |   +1.16  555 |  +10.88  673 |  Stony Brook
 778  Nasi Simmons              =  +1.54      175  |   +0.53 1104 |   +1.00  650 |   +8.65  808 |  Columbia
 779  Savi Mi                   =  +1.54      178  |   +1.27  614 |   +0.27 1299 |  +11.67  635 |  San Francisco
 780  Marisa Frost              =  +1.53      281  |   +2.41  217 |   -0.87 2443 |   +0.20 1478 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Yakiya Milton             =  +1.52       97  |   +0.75  928 |   +0.77  829 |  +22.01  312 |  Clemson
 782  Kennedy Henry             =  +1.52      420  |   +2.45  209 |   -0.92 2476 |   -0.37 1522 |  Villanova
 783  Amaya Stewart             =  +1.52      256  |   +1.42  531 |   +0.10 1501 |   +9.47  755 |  Rhode Island
 784  Cassidy Geddes            =  +1.51      225  |   -0.42 1952 |   +1.93  222 |   +6.46  960 |  William & Mary
 785  Idara Udo                 =  +1.51      227  |   +0.16 1392 |   +1.35  457 |   -0.81 1545 |  UTSA
 786  Kendall Hendrix           =  +1.51      229  |   +0.28 1293 |   +1.22  517 |   -0.83 1549 |  Loyola Chicago
 787  Florence Dallow           =  +1.50      170  |   +0.62 1022 |   +0.88  733 |  +12.28  612 |  Portland
 788  Kennedy Umeh              =  +1.50      120  |   +0.46 1157 |   +1.04  627 |   +0.82 1414 |  Stanford
 789  Esmeralda Enriquez        =  +1.49      382  |   +1.29  601 |   +0.20 1380 |  +11.09  665 |  Houston
 790  Brooke Bender             =  +1.49       97  |   +0.55 1087 |   +0.94  694 |  +10.80  680 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Meri Kanerva              =  +1.49      359  |   +0.55 1084 |   +0.93  700 |   +6.12  986 |  Xavier
 792  Olivia Klanac             =  +1.49      262  |   +2.92  117 |   -1.44 2812 |   +2.91 1253 |  Coastal Carolina
 793  Kloe Froebe               =  +1.49      358  |   +1.62  445 |   -0.13 1728 |  +13.36  564 |  Colorado St.
 794  Paulina Hernandez         =  +1.48      222  |   +0.91  808 |   +0.57  997 |   -0.54 1533 |  Youngstown St.
 795  Erica Moon                =  +1.48      287  |   +0.63 1016 |   +0.85  758 |   +5.21 1056 |  Georgia Tech
 796  Natalia Martinez          =  +1.48      381  |   +0.65  994 |   +0.83  785 |   +4.26 1140 |  San Diego St.
 797  Kayla Cooper              =  +1.48      378  |   +1.35  574 |   +0.13 1456 |   +7.97  854 |  Southern Ill.
 798  Ella Trinkaus             =  +1.47      175  |   +0.23 1347 |   +1.25  501 |   +7.13  904 |  St. Bonaventure
 799  Bryn Martin               =  +1.47      131  |   +0.89  827 |   +0.58  986 |  +22.72  288 |  Ohio St.
 800  Emilija Dakic             =  +1.47      136  |   +0.70  961 |   +0.77  831 |  +21.31  332 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Key Roseby                =  +1.47      350  |   +1.79  390 |   -0.32 1946 |  +11.09  666 |  UCF
 802  Macie Mays                =  +1.47      262  |   +0.80  895 |   +0.67  909 |   +6.51  953 |  Missouri St.
 803  Kendall Carruthers        =  +1.47      247  |   +0.53 1105 |   +0.94  697 |   +3.21 1229 |  Toledo
 804  Channah Gannon            =  +1.47      162  |   +0.12 1434 |   +1.35  455 |   -4.44 1831 |  Southern Ind.
 805  Dee Alexander             =  +1.47      221  |   +1.57  471 |   -0.11 1700 |   +8.83  796 |  Cincinnati
 806  Grace Slaughter           =  +1.47      429  |   +2.70  154 |   -1.23 2710 |   +8.43  820 |  Missouri
 807  Sara Caetano              =  +1.47      241  |   +1.17  670 |   +0.30 1272 |   +0.96 1403 |  Bowling Green
 808  Anna Liepina              =  +1.47      140  |   +0.91  809 |   +0.56 1015 |  +22.42  300 |  Miami (FL)
 809  Arianna Roberson          =  +1.47      156  |   +0.74  934 |   +0.72  870 |  +12.91  581 |  Duke
 810  Peyton Gerdes             =  +1.46      340  |   +0.60 1039 |   +0.86  750 |   +6.80  931 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Darrionna Howard          =  +1.46      187  |   +0.97  778 |   +0.50 1071 |   -2.25 1654 |  N.C. A&T
 812  Angelica Velez            =  +1.46      165  |   +0.84  867 |   +0.62  950 |  +14.63  526 |  Syracuse
 813  Baylee Lowder             =  +1.46      179  |   +0.83  873 |   +0.63  945 |   +4.22 1143 |  Coastal Carolina
 814  Emma Briggs               =  +1.45      336  |   +0.33 1261 |   +1.12  573 |  +11.76  628 |  Furman
 815  Ashlinn James             =  +1.45      153  |   +0.88  837 |   +0.57  993 |  +22.68  291 |  Indiana
 816  Ally Hollifield           =  +1.45      262  |   +0.15 1405 |   +1.30  474 |  +10.84  677 |  Western Caro.
 817  Saroiya Ajomale           =  +1.45      307  |   +1.49  506 |   -0.05 1646 |   +3.88 1177 |  Indiana St.
 818  Maddy Potts               =  +1.45      174  |   +0.24 1332 |   +1.20  531 |   -1.80 1619 |  Saint Joseph's
 819  Ja'naya Meyers            =  +1.44      176  |   +1.40  552 |   +0.04 1564 |  -12.68 2418 |  Morgan St.
 820  Brooke Walker             =  +1.44      134  |   +0.73  941 |   +0.70  890 |  +16.65  462 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  KLEIGHONNA.GRABLE         =  +1.43       98  |   -0.41 1938 |   +1.84  258 |   -2.84 1700 |  South Carolina St.
 822  Lea Bartelme              =  +1.43      244  |   +0.57 1067 |   +0.86  756 |  +14.15  544 |  Maryland
 823  Aniya Hooker              =  +1.42      294  |   +1.98  319 |   -0.56 2173 |   +7.90  857 |  Santa Clara
 824  Harissoum Coulibaly       =  +1.42      219  |   +0.93  795 |   +0.49 1075 |  +17.13  444 |  Tennessee
 825  Chloe Dix                 =  +1.42      150  |   +0.82  876 |   +0.60  973 |   +7.56  875 |  Columbia
 826  Katie Reed                =  +1.42      153  |   +1.28  610 |   +0.15 1440 |  +14.49  531 |  Murray St.
 827  Makayla Presser-Palmer    =  +1.42      267  |   +0.36 1235 |   +1.06  615 |   +6.84  926 |  Arizona
 828  Rieyan DeSouze            =  +1.42      174  |   +0.66  992 |   +0.76  840 |  +11.68  634 |  Texas A&M
 829  Tatum Woodson             =  +1.42      204  |   +0.15 1404 |   +1.26  490 |   -2.24 1652 |  Belmont
 830  Kamie Ellis               =  +1.41      155  |   +1.15  676 |   +0.25 1315 |   +4.92 1077 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Chloe Spreen              =  +1.41      152  |   +0.42 1185 |   +0.98  662 |  +11.21  656 |  Illinois St.
 832  Cate MacDonald            =  +1.40      273  |   +1.28  609 |   +0.12 1469 |   +6.04  995 |  Dartmouth
 833  London Weaver             =  +1.40      171  |   +0.17 1390 |   +1.23  514 |  +12.36  605 |  Chattanooga
 834  Tahira Muhammad           =  +1.39      155  |   +1.14  684 |   +0.25 1324 |   +9.73  744 |  Dartmouth
 835  Savanna Creal             =  +1.39      235  |   +1.11  702 |   +0.28 1290 |   +4.61 1107 |  Vermont
 836  Amanda Muse               =  +1.38      108  |   +0.81  885 |   +0.57  995 |  +24.71  237 |  UCLA
 837  Keslyn Secrist            =  +1.38      305  |   +1.83  381 |   -0.44 2072 |   +8.93  786 |  Murray St.
 838  Lauren Bailey             =  +1.38      153  |   -0.33 1858 |   +1.71  296 |  +16.81  456 |  Furman
 839  Zyanna Walker             =  +1.38      283  |   +0.15 1406 |   +1.22  519 |  +11.69  631 |  Colorado
 840  Jaliya Davis              =  +1.37      362  |   +1.48  513 |   -0.10 1699 |   +8.44  818 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Brooklynn Renn            =  +1.37      229  |   +1.04  735 |   +0.33 1241 |   +8.93  787 |  Kansas
 842  Shelley Duchemin          =  +1.37      167  |   -0.07 1600 |   +1.43  418 |   +2.15 1307 |  Seattle U
 843  Payton Muma               =  +1.37      193  |   +1.55  477 |   -0.19 1789 |   -4.39 1828 |  Wyoming
 844  Bri Robinson              =  +1.37      195  |   +0.75  931 |   +0.62  952 |  +10.85  676 |  South Dakota
 845  Harmonie Ware             =  +1.36      159  |   +0.40 1200 |   +0.95  681 |  +16.89  451 |  Georgia
 846  Camryn Tade               =  +1.36      337  |   +1.12  695 |   +0.24 1338 |   +3.94 1175 |  Army West Point
 847  Haven Ford                =  +1.35      316  |   +2.57  184 |   -1.22 2703 |   +8.09  841 |  Murray St.
 848  Rayna Williams            =  +1.35      152  |   -0.75 2252 |   +2.10  176 |   -3.00 1709 |  A&M-Corpus Christi
 849  Sinai Douglas             =  +1.35      229  |   +1.48  514 |   -0.13 1722 |   -1.63 1611 |  FGCU
 850  Elli Guiney               =  +1.34      340  |   -0.18 1701 |   +1.52  378 |   +3.85 1179 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Chelsea Bishop            =  +1.34      167  |   +1.42  535 |   -0.08 1677 |   +5.44 1035 |  UT Arlington
 852  Carleigh Wenzel           =  +1.34      197  |   +0.35 1240 |   +0.99  661 |  +23.58  270 |  Virginia Tech
 853  Aubrey Shaw               =  +1.34      173  |   +0.05 1493 |   +1.29  478 |   +6.48  957 |  Harvard
 854  Olivia Downs              =  +1.34      232  |   +0.52 1115 |   +0.82  787 |   +7.55  877 |  South Dakota
 855  Carmen Morales Romero     =  +1.34      201  |   +1.84  379 |   -0.50 2114 |  +11.57  639 |  Southern Ill.
 856  Marissa Gingrich          =  +1.33      114  |   +0.02 1520 |   +1.31  464 |  +15.53  494 |  NJIT
 857  Kristen McMillan          =  +1.33      259  |   +0.09 1462 |   +1.25  503 |   +4.19 1147 |  Indiana St.
 858  Izzy Sullivan             =  +1.33      144  |   +0.99  761 |   +0.34 1232 |   -0.28 1516 |  Nevada
 859  Reganne Reardon           =  +1.33      234  |   +1.21  647 |   +0.12 1472 |   +4.17 1151 |  Army West Point
 860  Xamiya Walton             =  +1.33      207  |   +1.54  486 |   -0.21 1811 |   +4.17 1150 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Grace Ndubueze            =  +1.33      107  |   -0.30 1827 |   +1.63  329 |  +21.99  313 |  Mississippi St.
 862  Stella Lockhart           =  +1.33      156  |   +0.55 1090 |   +0.78  824 |   +8.05  844 |  Georgetown
 863  Magdalena Winter          =  +1.33      220  |   -0.14 1659 |   +1.46  403 |   +8.24  833 |  UIC
 864  Kortney Doman             =  +1.32      337  |   +0.16 1400 |   +1.17  554 |   +0.58 1443 |  Southern Utah
 865  Neleigh Gessert           =  +1.32      233  |   +0.85  853 |   +0.47 1097 |   +3.03 1242 |  Creighton
 866  Miriley Simon             =  +1.32      207  |   +1.01  755 |   +0.31 1258 |   +1.54 1354 |  North Dakota St.
 867  Mikayla Werner            =  +1.32      256  |   -0.74 2244 |   +2.06  188 |   +5.34 1042 |  St. Thomas (MN)
 868  Anastasija Veljovic       =  +1.32      282  |   -1.11 2518 |   +2.43   99 |   +6.43  962 |  Fordham
 869  Gina Nikola Pirjak        =  +1.32      249  |   -0.50 2030 |   +1.82  269 |  +17.64  431 |  Tulsa
 870  Emily Eadie               =  +1.32      222  |   +0.70  962 |   +0.62  953 |   +6.59  947 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Lana McCarthy             =  +1.32      167  |   +0.69  970 |   +0.63  946 |   +9.85  739 |  Fairfield
 872  Mackenzie Pettinelli      =  +1.31      247  |   +0.68  981 |   +0.64  937 |   +6.18  981 |  St. Bonaventure
 873  Aaliyah Blanchard         =  +1.31      326  |   +0.05 1485 |   +1.26  492 |   +2.84 1260 |  Middle Tenn.
 874  Maggie Hutka              =  +1.31      204  |   +0.40 1201 |   +0.91  719 |   +5.24 1052 |  Idaho St.
 875  Courtenay Lee             =  +1.31      107  |   +0.01 1530 |   +1.30  475 |   -6.98 2020 |  Southeast Mo. St.
 876  Candace Kpetikou          =  +1.31      313  |   +0.84  864 |   +0.46 1109 |  +11.44  646 |  UCF
 877  Taija Sta. Maria          =  +1.30      284  |   -0.19 1717 |   +1.50  389 |   +4.80 1090 |  Pepperdine
 878  Emily Robinson            =  +1.30      378  |   +1.27  617 |   +0.03 1570 |  +11.27  651 |  Arkansas
 879  Sarah Owona               =  +1.30      250  |   +0.85  855 |   +0.45 1126 |  +10.35  707 |  Chattanooga
 880  Danae Powell              =  +1.29      267  |   -1.49 2779 |   +2.78   62 |   +8.24  831 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Adora Nwude               =  +1.29      192  |   +0.36 1234 |   +0.93  704 |   +8.93  784 |  Wake Forest
 882  Jelena Bulajic            =  +1.29      363  |   +1.35  573 |   -0.06 1662 |   +9.25  767 |  Purdue
 883  Cerina Rolle              =  +1.29      323  |   +1.04  737 |   +0.25 1327 |   -0.15 1508 |  FGCU
 884  Keiara Curtis             =  +1.28      158  |   +0.48 1146 |   +0.80  807 |   +1.11 1393 |  New Mexico
 885  Aimee Michel              =  +1.28      338  |   +1.04  734 |   +0.24 1344 |   +7.59  874 |  New Mexico St.
 886  Caitlin Staley            =  +1.28      128  |   +0.99  760 |   +0.29 1282 |  +29.98  137 |  Alabama
 887  Spela Brecelj             =  +1.28      283  |   +0.81  880 |   +0.46 1110 |   +7.50  880 |  California Baptist
 888  Destiny Thomas            =  +1.28      141  |   +2.04  305 |   -0.76 2348 |  +13.27  569 |  Murray St.
 889  Elyn Bowers               =  +1.28      302  |   +2.03  307 |   -0.76 2345 |   +4.63 1106 |  Eastern Wash.
 890  Elena Alvarez Castellanos =  +1.28      266  |   +0.13 1425 |   +1.15  562 |   +5.10 1061 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Gabbie Grooms             =  +1.27      234  |   +0.86  849 |   +0.41 1162 |  +11.11  663 |  Chattanooga
 892  Ramiah Augurson           =  +1.27      195  |   -0.56 2079 |   +1.83  267 |  +12.17  615 |  Southern Miss.
 893  Viki Matulevicius         =  +1.27      133  |   +0.69  967 |   +0.58  988 |   +3.01 1244 |  Towson
 894  Naomy Zonzon-Huyghe       =  +1.27      174  |   -0.41 1940 |   +1.68  313 |   +8.32  826 |  UC Santa Barbara
 895  Loghan Johnson            =  +1.27      171  |   +0.49 1137 |   +0.77  828 |  +12.73  589 |  UNCW
 896  Kobe Johnson              =  +1.26      126  |   +0.56 1083 |   +0.71  885 |   +4.19 1149 |  UTEP
 897  Kinley Lewis              =  +1.26      171  |   +0.24 1337 |   +1.02  641 |  +10.88  675 |  James Madison
 898  Jessica Petrie            =  +1.26      188  |   +0.49 1136 |   +0.77  834 |  +15.66  492 |  Indiana
 899  Juliann Woodard           =  +1.26      404  |   +0.40 1204 |   +0.86  754 |   +5.56 1027 |  High Point
 900  Tish Blackwood            =  +1.26      179  |   -0.11 1636 |   +1.36  447 |  +10.48  699 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Ashley Singhateh          =  +1.25      351  |   +1.06  724 |   +0.20 1386 |   +0.70 1428 |  Indiana St.
 902  NYA.ROBERTSON             =  +1.25      161  |   +0.79  904 |   +0.46 1114 |  +20.53  356 |  Tennessee
 903  Tahys Da Silva            =  +1.25      250  |   -0.04 1571 |   +1.29  480 |  +10.60  693 |  Texas Tech
 904  Imani Lester              =  +1.24      196  |   -0.15 1671 |   +1.40  434 |  +16.88  453 |  Rutgers
 905  Raevin Washington         =  +1.24      248  |   +1.37  562 |   -0.13 1726 |   +9.97  730 |  Duquesne
 906  Kate Amelotte             =  +1.24      154  |   -0.01 1547 |   +1.25  504 |   +5.04 1071 |  Creighton
 907  Taya Ellis                =  +1.23      224  |   -0.26 1778 |   +1.49  393 |  +19.74  373 |  Butler
 908  Alicia Mitchell           =  +1.23      112  |   +0.98  764 |   +0.25 1321 |  +11.50  642 |  Columbia
 909  Kayla Mount               =  +1.23      184  |   +1.43  528 |   -0.20 1802 |  +10.39  704 |  Western Caro.
 910  Hodaya Kabada             =  +1.23      119  |   +0.65  999 |   +0.57  992 |   +4.12 1155 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Zara Russell              =  +1.22      170  |   +1.07  718 |   +0.15 1437 |  +16.31  473 |  California
 912  London Caldwell           =  +1.21      142  |   +1.09  711 |   +0.12 1467 |   +4.32 1133 |  Delaware
 913  Kynnedi Davis             =  +1.21      299  |   +1.30  594 |   -0.09 1683 |   +7.73  865 |  Southern Ill.
 914  Molly Rullo               =  +1.21      319  |   +0.98  763 |   +0.23 1362 |   +2.88 1256 |  Drexel
 915  Aniss Tagayi              =  +1.20      253  |   +0.92  805 |   +0.29 1283 |   -2.33 1662 |  Ball St.
 916  Cori Allen                =  +1.19      212  |   +1.01  757 |   +0.18 1398 |   +5.80 1013 |  Dayton
 917  Shannon Blacher           =  +1.18      235  |   +0.34 1255 |   +0.84  771 |   -7.50 2062 |  Southern Ind.
 918  Trinity Moore             =  +1.18      280  |   +0.52 1109 |   +0.66  926 |   +9.30  761 |  James Madison
 919  Mia Broom                 =  +1.18      379  |   +0.97  771 |   +0.21 1373 |   +5.55 1028 |  Columbia
 920  Destiny Bynum-Johnson     =  +1.18      287  |   +0.99  762 |   +0.19 1391 |   -0.84 1550 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Deniya Prawl              =  +1.18      132  |   -0.45 1977 |   +1.63  332 |  +23.21  279 |  Louisville
 922  Marley Bell               =  +1.17      146  |   +1.27  613 |   -0.09 1688 |   +3.57 1200 |  Bethune-Cookman
 923  Anna Shreeve              =  +1.17      231  |   -1.20 2597 |   +2.37  107 |   +2.75 1268 |  Utah Valley
 924  Lilah Moore               =  +1.17      153  |   -0.05 1582 |   +1.22  524 |   -3.88 1789 |  Northern Colo.
 925  Marta Guilera             =  +1.17      179  |   -0.04 1574 |   +1.21  530 |   +0.36 1470 |  Winthrop
 926  Ava Leroux                =  +1.17      203  |   +1.08  713 |   +0.09 1508 |   +4.32 1132 |  Robert Morris
 927  Brooke Wilson             =  +1.17      266  |   -0.14 1663 |   +1.31  470 |   +4.41 1124 |  Army West Point
 928  Kate Novik                =  +1.16      256  |   +0.18 1371 |   +0.98  663 |  +10.42  702 |  South Fla.
 929  Sammie Wagner             =  +1.16      276  |   +1.65  438 |   -0.49 2108 |   +3.49 1206 |  San Diego
 930  Anne Bair                 =  +1.16      284  |   +0.97  776 |   +0.19 1390 |   +5.20 1057 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Dominique Nesland         =  +1.16      208  |   +1.41  538 |   -0.25 1868 |   -0.38 1523 |  Montana
 932  Toby Nweke                =  +1.16       95  |   -0.22 1744 |   +1.38  438 |  +12.08  621 |  Princeton
 933  Summer Yancy              =  +1.16      335  |   +0.29 1290 |   +0.87  742 |   +4.86 1082 |  George Mason
 934  Laylah Reese              =  +1.16      232  |   -0.28 1802 |   +1.44  416 |   -2.59 1679 |  Central Ark.
 935  Elisabeth Aegisdottir     =  +1.16      198  |   +0.55 1092 |   +0.61  965 |   -1.93 1633 |  Liberty
 936  Tatum West                =  +1.16      237  |   +0.51 1118 |   +0.64  934 |   -3.89 1791 |  Northern Colo.
 937  Teryn Gardner             =  +1.15      316  |   +2.12  280 |   -0.97 2520 |   +3.95 1172 |  Gonzaga
 938  McKynnlie Dalan           =  +1.15      184  |   +0.61 1028 |   +0.54 1030 |   +6.34  967 |  Gonzaga
 939  Sophia Gregory            =  +1.15      226  |   -0.45 1981 |   +1.61  345 |   -2.13 1646 |  Liberty
 940  E'Marriha Johnson         =  +1.15      170  |   +1.84  378 |   -0.68 2277 |  +13.64  555 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Theresa Hagans            =  +1.15      402  |   -0.07 1604 |   +1.22  518 |   +5.80 1012 |  SMU
 942  Laine McGurk              =  +1.15      317  |   -0.11 1638 |   +1.26  493 |   +3.02 1243 |  Drexel
 943  Jayci Rath                =  +1.15      170  |   +0.02 1517 |   +1.12  568 |   +7.53  879 |  St. Thomas (MN)
 944  Reyleigh Hess             =  +1.15      252  |   +1.20  651 |   -0.05 1649 |   +6.92  920 |  California Baptist
 945  Ayala Oren                =  +1.15      360  |   +0.60 1037 |   +0.54 1028 |   +9.25  766 |  Duquesne
 946  Vivian Iwuchukwu          =  +1.14      302  |   +1.62  449 |   -0.47 2096 |   +5.74 1015 |  Florida
 947  Katie Donovan             =  +1.14      276  |   +0.13 1424 |   +1.01  647 |   +1.37 1362 |  Davidson
 948  Jada Kendrick             =  +1.14      205  |   -0.75 2255 |   +1.89  238 |   +3.12 1236 |  Howard
 949  Alyssa Berry              =  +1.13      176  |   +1.03  744 |   +0.11 1492 |   +4.31 1135 |  Purdue Fort Wayne
 950  Trinity Holsinger         =  +1.13       94  |   +1.26  618 |   -0.13 1724 |   +5.93 1007 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Alannah Nerocker          =  +1.13      195  |   -1.42 2738 |   +2.55   82 |   +2.16 1306 |  Bethune-Cookman
 952  Gerda Raulusaityte        =  +1.13      240  |   +0.58 1062 |   +0.55 1019 |   +5.64 1021 |  Arizona
 953  Hannah Kohn               =  +1.13      313  |   +1.10  705 |   +0.03 1574 |  +10.07  724 |  South Fla.
 954  Vanessa Harris            =  +1.13      316  |   +0.71  959 |   +0.42 1143 |   +6.02  997 |  Florida
 955  Stella Sakalas            =  +1.12      108  |   +1.49  505 |   -0.37 2006 |  +21.04  348 |  BYU
 956  Karolina Padilla          =  +1.12      170  |   -0.81 2300 |   +1.93  224 |   -5.92 1939 |  Denver
 957  Sofia Munoz               =  +1.12      155  |   +1.41  546 |   -0.29 1912 |  +10.59  695 |  Georgia Tech
 958  Tessa Liggio              =  +1.12      267  |   +1.37  563 |   -0.25 1872 |   +2.50 1280 |  Bucknell
 959  Heloisa Carrera           =  +1.12      266  |   +0.18 1375 |   +0.94  696 |  +19.96  368 |  Arizona St.
 960  Tootie Lockett            =  +1.11      248  |   +0.73  943 |   +0.38 1192 |  +15.50  498 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Sylvie Jackson            =  +1.11      110  |   +0.15 1412 |   +0.96  676 |   +9.71  745 |  Davidson
 962  Gabriella Kelley          =  +1.11      127  |   +0.61 1026 |   +0.49 1073 |   +9.53  752 |  Penn
 963  McKinley Willardson       =  +1.10      206  |   -0.84 2315 |   +1.94  219 |   +5.62 1024 |  California Baptist
 964  Casey Harter              =  +1.10      394  |   +2.27  248 |   -1.16 2671 |   +2.52 1279 |  Northwestern
 965  Jailynn Brill             =  +1.10      229  |   +0.37 1226 |   +0.73  867 |   -1.82 1623 |  East Texas A&M
 966  Jasmyn Cooper-Derba       =  +1.10      367  |   +2.18  267 |   -1.08 2609 |   +3.27 1222 |  Northwestern
 967  Erin Condron              =  +1.10      236  |   +0.26 1321 |   +0.84  772 |   +3.60 1198 |  UC San Diego
 968  Olivia Johnston           =  +1.10      217  |   -0.12 1647 |   +1.21  527 |   -0.92 1555 |  Lehigh
 969  Kennedy Langham           =  +1.10      136  |   -0.57 2099 |   +1.67  317 |   +1.77 1338 |  Southern Miss.
 970  Ivona Djikanovic          =  +1.10      281  |   +0.76  925 |   +0.34 1234 |   +4.84 1087 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Elina Aarnisalo           =  +1.09      183  |   +1.36  566 |   -0.27 1894 |  +13.19  571 |  UCLA
 972  Regan Williams            =  +1.09      144  |   +0.65 1001 |   +0.44 1130 |   +8.13  839 |  Kansas
 973  Rylie Hite                =  +1.09      208  |   +1.14  682 |   -0.05 1652 |   -1.46 1588 |  East Carolina
 974  Skye Owen                 =  +1.09      171  |   +0.51 1126 |   +0.58  987 |   +8.47  817 |  Florida
 975  Caterina Piatti           =  +1.09      322  |   +1.71  417 |   -0.62 2231 |   +8.58  810 |  Virginia
 976  Jocelyne Grier            =  +1.08      454  |   +0.73  946 |   +0.36 1219 |   +6.10  988 |  Boston College
 977  Meredith Tippner          =  +1.08      337  |   -0.17 1690 |   +1.25  499 |   +7.01  912 |  High Point
 978  Raiane Dos Santos         =  +1.08      158  |   +0.83  869 |   +0.25 1332 |   +4.87 1081 |  Stony Brook
 979  Kayl Petersen             =  +1.08      307  |   +0.73  948 |   +0.35 1221 |   +5.35 1040 |  Marquette
 980  Zoe Brooks                =  +1.08      259  |   +0.62 1024 |   +0.46 1113 |   +6.23  978 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jade Jones                =  +1.07      263  |   -0.55 2066 |   +1.62  336 |   +7.46  883 |  Cincinnati
 982  Talayah Walker            =  +1.07      361  |   +1.28  608 |   -0.21 1812 |   +3.76 1184 |  Georgia Tech
 983  Alexis Cortez             =  +1.07      302  |   +0.81  882 |   +0.26 1311 |   +4.58 1109 |  Air Force
 984  Alayna Rocco              =  +1.06      151  |   +0.32 1268 |   +0.75  849 |   +5.36 1039 |  Harvard
 985  Mia Kalich                =  +1.06      236  |   +0.40 1205 |   +0.67  920 |   +0.55 1445 |  Youngstown St.
 986  Monet Dance               =  +1.06      175  |   +0.40 1199 |   +0.65  928 |   +6.24  977 |  William & Mary
 987  Jessica Ajayi             =  +1.05      135  |   +0.85  857 |   +0.20 1379 |   +7.99  853 |  San Diego
 988  Aima Ofunrein             =  +1.05      246  |   +1.33  583 |   -0.28 1902 |   +1.34 1366 |  Brown
 989  Sara Mangan               =  +1.05      248  |   +1.60  453 |   -0.55 2159 |   +6.64  941 |  Portland
 990  Oshauna Holland           =  +1.05      272  |   +2.14  276 |   -1.09 2612 |   +6.01  998 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Angelina Hodgens          =  +1.05      101  |   +0.12 1435 |   +0.93  703 |   -5.23 1884 |  Sacred Heart
 992  Maren Westin              =  +1.05      126  |   +0.44 1173 |   +0.60  969 |   +7.77  864 |  Green Bay
 993  Kaliyah Sain              =  +1.04      328  |   +1.09  710 |   -0.05 1643 |   -5.61 1915 |  Maine
 994  Tierney Madigan           =  +1.04      314  |   +1.66  435 |   -0.62 2230 |   -3.21 1729 |  Milwaukee
 995  Kyra Anderson             =  +1.04      221  |   +0.63 1015 |   +0.41 1163 |  +21.92  314 |  Texas St.
 996  Kaitlin Cassidy           =  +1.04      175  |   +0.93  794 |   +0.11 1488 |   -2.06 1642 |  SIUE
 997  Yasmeen Schmidt           =  +1.04      178  |   +0.74  938 |   +0.30 1267 |   +8.55  812 |  Grand Canyon
 998  Quanirah Montague         =  +1.04      191  |   +0.22 1350 |   +0.82  789 |   +8.00  851 |  Auburn
 999  Delilah Soltys            =  +1.04      272  |   -0.01 1553 |   +1.05  618 |   +8.54  814 |  James Madison
1000  Pinja Paananen            =  +1.04      101  |   +0.34 1252 |   +0.69  895 |  +10.66  689 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Atlee Vanesko             =  +1.03      122  |   +0.88  836 |   +0.15 1433 |  +25.28  220 |  Ohio St.
1002  Ellie McDermid            =  +1.03      386  |   -0.01 1552 |   +1.04  622 |   +0.12 1486 |  Bradley
1003  Fiona Hastick             =  +1.03      307  |   +0.40 1206 |   +0.63  940 |   +3.30 1219 |  Army West Point
1004  Nicole Torresani          =  +1.03      369  |   +0.12 1438 |   +0.91  717 |   +6.87  925 |  VCU
1005  Eris Lester               =  +1.03      125  |   +1.13  692 |   -0.10 1692 |  +16.65  461 |  Virginia
1006  Torin Rogers              =  +1.03      247  |   -0.22 1750 |   +1.25  502 |   -0.34 1519 |  App State
1007  Carmen Richardson         =  +1.02      237  |   -0.80 2298 |   +1.83  265 |   +3.40 1212 |  ETSU
1008  Piper Engelby             =  +1.02      330  |   -0.32 1846 |   +1.35  456 |   +6.26  972 |  NJIT
1009  Winner Bartholomew        =  +1.01      221  |   +0.84  863 |   +0.17 1412 |   +8.87  790 |  Georgetown
1010  Jayden McBride            =  +1.01      163  |   +1.17  671 |   -0.15 1747 |   +2.70 1269 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Tiara Bellamy             =  +1.01      212  |   +0.44 1172 |   +0.57  998 |  +10.10  721 |  UMBC
1012  Isaline Alexander         =  +1.01      117  |   +0.45 1164 |   +0.56 1013 |  +27.34  180 |  Michigan St.
1013  Evie Bruce                =  +1.01      117  |   +0.49 1142 |   +0.52 1044 |  +13.15  573 |  Chattanooga
1014  Pien Steenbergen          =  +1.01      169  |   +0.05 1492 |   +0.96  673 |   +8.70  800 |  Texas A&M
1015  Shay Ijiwoye              =  +1.00      420  |   +0.88  834 |   +0.12 1465 |   -3.81 1784 |  Stanford
1016  Ashleigh Battle           =  +1.00      200  |   -0.37 1897 |   +1.38  440 |   -7.42 2058 |  Charleston So.
1017  Anaiah Jenkins            =  +1.00      134  |   +0.16 1398 |   +0.84  775 |   -0.05 1502 |  Radford
1018  Amaya Williams            =  +1.00      153  |   +0.09 1464 |   +0.91  718 |  +20.62  353 |  Arizona St.
1019  Makena Christian          =  +0.99      140  |   +0.32 1267 |   +0.67  911 |  +22.51  296 |  Minnesota
1020  Angela Williams           =  +0.99      220  |   +0.69  966 |   +0.30 1270 |   +8.48  816 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Martina Boba              =  +0.99      252  |   +0.19 1366 |   +0.80  801 |   +9.00  782 |  Bryant
1022  Zachara Perkins           =  +0.99      412  |   +1.03  746 |   -0.04 1637 |  +14.84  518 |  Rutgers
1023  Salma Khedr               =  +0.99      246  |   -0.19 1710 |   +1.18  548 |   +7.25  896 |  UIC
1024  Ni'Kiah Chesterfield      =  +0.98      212  |   +1.35  575 |   -0.36 1996 |   +6.61  944 |  Marshall
1025  Nicole Ogun               =  +0.98      289  |   +0.47 1151 |   +0.51 1055 |   -7.75 2086 |  Utah St.
1026  Nia Scott                 =  +0.98      308  |   +0.25 1329 |   +0.73  859 |   +8.70  801 |  Bryant
1027  Paris Gilmore             =  +0.98      123  |   +0.45 1166 |   +0.53 1037 |   +6.22  979 |  Marshall
1028  Ava Andrews               =  +0.98      224  |   +0.80  892 |   +0.18 1404 |   +0.17 1482 |  Delaware
1029  Kate Wernli               =  +0.98      191  |   +0.88  833 |   +0.10 1495 |   -0.98 1559 |  New Mexico
1030  Alyssa Koerkenmeier       =  +0.98      281  |   -0.48 2007 |   +1.46  406 |   +6.75  934 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Ava Schmidt               =  +0.98      109  |   +0.46 1156 |   +0.52 1050 |  +16.42  470 |  Santa Clara
1032  Brianne Bailey            =  +0.98      116  |   +0.76  926 |   +0.22 1365 |   +2.16 1304 |  Montana St.
1033  Jasmyn Lott               =  +0.98      310  |   +0.85  859 |   +0.13 1458 |   -1.22 1574 |  UNLV
1034  Emmy Ersdala              =  +0.97       88  |   +0.49 1133 |   +0.48 1089 |   +8.44  819 |  UC Davis
1035  Evyn Carrier              =  +0.97      154  |   +1.14  683 |   -0.17 1767 |   +9.17  771 |  UIC
1036  Hadley Thul               =  +0.97      253  |   +1.86  369 |   -0.88 2448 |   -2.30 1658 |  South Dakota St.
1037  Jordan Ode                =  +0.97      330  |   +1.34  580 |   -0.37 2005 |   +3.51 1204 |  Georgia Tech
1038  Caroline Mullins          =  +0.97      206  |   +1.39  558 |   -0.42 2050 |   +2.90 1254 |  Coastal Carolina
1039  Jami Hill                 =  +0.97      175  |   +1.23  632 |   -0.26 1886 |  +21.73  318 |  Pittsburgh
1040  Kailyn Gilbert            =  +0.97      369  |   -0.30 1824 |   +1.27  486 |   +9.06  778 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Aspen Caldwell            =  +0.97      314  |   +0.28 1302 |   +0.69  900 |   +4.30 1136 |  Idaho St.
1042  Rubi Gray                 =  +0.97      246  |   -0.20 1729 |   +1.17  550 |  +13.50  560 |  Fresno St.
1043  Olivia Schmitt            =  +0.97       97  |   +0.26 1324 |   +0.71  878 |  +17.94  425 |  Syracuse
1044  Seleh Harmon              =  +0.97      267  |   +1.43  527 |   -0.47 2088 |   +4.71 1099 |  Pepperdine
1045  Jazzy Wilkerson           =  +0.96      193  |   -0.41 1942 |   +1.38  439 |   +5.09 1064 |  Idaho St.
1046  Morgan Hawkins            =  +0.96      148  |   +0.84  865 |   +0.12 1476 |  -17.10 2654 |  Northern Ariz.
1047  Abbey Schreacke           =  +0.96      175  |   +1.21  648 |   -0.25 1866 |  +10.06  725 |  Missouri
1048  Believe Tshibangu         =  +0.96      188  |   +0.50 1128 |   +0.46 1120 |   -5.45 1902 |  Eastern Mich.
1049  Terrayah McCoy            =  +0.96      219  |   +1.75  409 |   -0.79 2366 |   -3.74 1778 |  East Texas A&M
1050  J'Niya Weaver             =  +0.95      167  |   +1.22  641 |   -0.27 1896 |   -1.41 1585 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Amor Harris               =  +0.95      172  |   +0.61 1033 |   +0.34 1231 |   +7.43  886 |  George Washington
1052  Ashlynn Brooke            =  +0.95      216  |   +0.87  843 |   +0.08 1525 |   +0.62 1439 |  NIU
1053  Anyla Herbert             =  +0.94      297  |   +0.88  839 |   +0.06 1547 |   +1.43 1359 |  Iona
1054  Janessa Kelley            =  +0.94      136  |   +0.01 1529 |   +0.92  706 |   -9.18 2209 |  Alabama A&M
1055  Avory DeCoite             =  +0.93       98  |   +0.37 1228 |   +0.56 1009 |   +4.34 1131 |  Montana
1056  Allie Ziebell             =  +0.93      157  |   +0.81  888 |   +0.13 1460 |   +7.78  863 |  UConn
1057  Sophie Hawkinson          =  +0.93      229  |   +0.97  770 |   -0.04 1640 |   -0.83 1548 |  North Dakota St.
1058  Marta Fernandez           =  +0.93      210  |   +0.54 1096 |   +0.39 1178 |   +6.14  985 |  Cincinnati
1059  Trinity Rowe              =  +0.93      269  |   +1.41  545 |   -0.48 2099 |   +1.78 1336 |  Western Ky.
1060  Brianna Mead              =  +0.93      190  |   +0.93  792 |   -0.01 1616 |   +1.12 1390 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Kiera Pemberton           =  +0.92      283  |   +1.02  750 |   -0.10 1697 |   +4.36 1130 |  San Diego
1062  Dany Diaz                 =  +0.92      184  |   -0.17 1692 |   +1.09  592 |   +8.67  806 |  Siena
1063  Ashleigh Connor           =  +0.92      322  |   +0.63 1017 |   +0.29 1278 |  +13.62  556 |  Iowa St.
1064  Brilee Price              =  +0.92      149  |   +0.39 1212 |   +0.53 1036 |   +9.74  742 |  Austin Peay
1065  Madison Naro              =  +0.92      264  |   +0.45 1169 |   +0.47 1108 |   +7.25  897 |  UC Santa Barbara
1066  Princess Okafor Nweze     =  +0.91      142  |   +0.61 1036 |   +0.31 1261 |   +0.80 1416 |  CSUN
1067  Ines Bettencourt          =  +0.91      332  |   -0.11 1635 |   +1.01  644 |   +3.04 1241 |  Gonzaga
1068  Shirel Nahum              =  +0.91      243  |   +0.49 1131 |   +0.41 1159 |   +6.05  994 |  UC Irvine
1069  Chaney Spencer            =  +0.90      179  |   +0.29 1288 |   +0.61  962 |  +14.37  538 |  Texas A&M
1070  Grace Mbugua              =  +0.90      126  |   +0.70  964 |   +0.21 1374 |  +25.25  221 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Emilie Bessell            =  +0.90      253  |   +0.46 1154 |   +0.44 1133 |   +5.66 1019 |  Davidson
1072  Francie Morris            =  +0.90      243  |   +0.15 1408 |   +0.75  845 |   -5.46 1903 |  Samford
1073  Brooke McLeod             =  +0.89      279  |   -0.17 1695 |   +1.07  611 |   +4.81 1089 |  Dayton
1074  Ajong Lual                =  +0.89      100  |   +0.03 1508 |   +0.86  752 |   +9.33  759 |  Sacramento St.
1075  Madison Howard            =  +0.89      185  |   +1.13  691 |   -0.24 1856 |   +9.08  776 |  Syracuse
1076  Gabriela Escorial Ferrero =  +0.89      145  |   +0.16 1402 |   +0.73  858 |   +4.66 1103 |  Seattle U
1077  Deborah Davenport         =  +0.89      145  |   -0.81 2301 |   +1.70  304 |  +18.87  399 |  Arizona St.
1078  Lynn Peters               =  +0.89      116  |   +0.69  972 |   +0.20 1381 |   +1.36 1365 |  Liberty
1079  Lucia France              =  +0.88      159  |   +0.62 1023 |   +0.27 1304 |   +4.98 1073 |  ETSU
1080  Jaelynn Scott             =  +0.88       99  |   +0.28 1295 |   +0.60  974 |  +21.12  343 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Alyse Aby                 =  +0.88      191  |   -0.07 1602 |   +0.94  691 |   +4.49 1119 |  Eastern Wash.
1082  Jyah LoVett               =  +0.87      265  |   +0.37 1229 |   +0.51 1061 |   +1.69 1343 |  Toledo
1083  Alli Zajac                =  +0.87      156  |   +1.67  433 |   -0.80 2377 |   -6.14 1956 |  Eastern Mich.
1084  Praise Egharevba          =  +0.87      126  |   +0.36 1238 |   +0.51 1056 |   +2.92 1250 |  UTSA
1085  Nila Giraud               =  +0.86      134  |   +0.32 1271 |   +0.55 1022 |   +8.30  828 |  Siena
1086  Karrington Asp            =  +0.86      264  |   +0.72  953 |   +0.14 1444 |   -1.28 1577 |  North Dakota St.
1087  Amourie Porter            =  +0.86      268  |   +0.68  980 |   +0.18 1402 |   +8.02  848 |  South Fla.
1088  Macy Spencer              =  +0.86      397  |   -0.33 1861 |   +1.19  538 |   +6.05  992 |  VCU
1089  Natalie Fox               =  +0.86      189  |   -0.63 2149 |   +1.49  392 |   +4.84 1086 |  William & Mary
1090  Francesca Baldassarre     =  +0.86       99  |   +0.24 1334 |   +0.61  960 |  +25.87  203 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Mauriana Hashemian-Orr    =  +0.85       95  |   -0.06 1599 |   +0.92  710 |  +12.90  582 |  UC Santa Barbara
1092  Mia Mancini               =  +0.84      337  |   +0.23 1344 |   +0.61  955 |   +8.07  843 |  Bryant
1093  Shadasia Brackens         =  +0.84      235  |   +0.78  909 |   +0.06 1549 |   -1.49 1594 |  Old Dominion
1094  Ashley Redd               =  +0.84      208  |   -0.58 2109 |   +1.42  422 |   +1.61 1352 |  Binghamton
1095  Amelia Pfeiffer           =  +0.84      143  |   +0.31 1274 |   +0.52 1046 |   +4.09 1158 |  Tennessee Tech
1096  Amaia Jackson             =  +0.83       92  |   +1.11  703 |   -0.27 1898 |  +20.07  365 |  Clemson
1097  Amirah Anderson           =  +0.83      310  |   +1.58  463 |   -0.75 2335 |  +20.41  357 |  Alabama
1098  Shakira Gresham           =  +0.83      156  |   -0.24 1761 |   +1.07  607 |   -2.19 1649 |  Longwood
1099  Jenna Lawrence            =  +0.83       89  |   +0.78  913 |   +0.05 1556 |  +18.37  412 |  Clemson
1100  Jovi Lefotu               =  +0.83      208  |   -0.61 2136 |   +1.44  413 |   -3.46 1753 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Sharnecce Currie-Jelks    =  +0.82      314  |   +1.29  600 |   -0.47 2091 |   +7.03  909 |  Murray St.
1102  Belle Ratliff             =  +0.82      172  |   +0.46 1159 |   +0.36 1211 |   -0.23 1512 |  North Florida
1103  Brooke Winchester         =  +0.82      145  |   +0.46 1161 |   +0.36 1212 |   +1.36 1364 |  North Florida
1104  Arianna Jackson           =  +0.82      304  |   +0.12 1429 |   +0.70  894 |  +12.34  607 |  Iowa St.
1105  Brittany Harshaw          =  +0.82      335  |   +0.72  955 |   +0.10 1498 |   +8.85  792 |  Kansas
1106  Adriana Robles            =  +0.81      248  |   +0.09 1455 |   +0.72  873 |   -2.59 1680 |  UTSA
1107  Olivia Leung              =  +0.81      356  |   +0.74  935 |   +0.07 1545 |   +4.05 1164 |  Dayton
1108  Amani Jenkins             =  +0.81       93  |   -0.02 1556 |   +0.83  784 |  +24.31  250 |  Virginia Tech
1109  Tamya Smith               =  +0.81      216  |   +1.89  355 |   -1.09 2610 |   +1.86 1325 |  Memphis
1110  Jalayah Ingram            =  +0.81      168  |   +1.09  709 |   -0.28 1906 |  +11.23  652 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Adama Badjie Coly         =  +0.81      161  |   +0.63 1018 |   +0.18 1406 |   +2.09 1314 |  FIU
1112  Jada Gay                  =  +0.80      182  |   -0.42 1955 |   +1.22  522 |   +9.62  747 |  Southern Miss.
1113  Claire Fraser             =  +0.80      278  |   +0.84  866 |   -0.04 1642 |   +0.75 1422 |  Seattle U
1114  Krista Lukasevica         =  +0.79      167  |   +0.11 1442 |   +0.68  903 |   +3.47 1207 |  UTEP
1115  Izzy McPherson            =  +0.79      274  |   -0.03 1564 |   +0.82  791 |   +8.70  803 |  Chattanooga
1116  Adrianna Gonzalez         =  +0.79      327  |   +1.16  673 |   -0.37 2009 |   +1.64 1348 |  Iona
1117  Kya Hurt                  =  +0.79      119  |   +1.10  707 |   -0.31 1934 |  +13.80  551 |  UCF
1118  Anala Nelson              =  +0.79      273  |   +0.03 1507 |   +0.75  842 |   +3.43 1211 |  ETSU
1119  Anna Foley                =  +0.78      201  |   +0.55 1089 |   +0.24 1346 |   +1.00 1400 |  Villanova
1120  Millie Pearson            =  +0.78      123  |   +0.68  982 |   +0.11 1489 |   -7.48 2061 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Taylah Murtagh            =  +0.78      200  |   +0.12 1437 |   +0.67  917 |   -2.05 1640 |  Manhattan
1122  Allie Daniels             =  +0.78      196  |   +1.41  542 |   -0.63 2239 |   -8.78 2174 |  Wright St.
1123  Eva Agba                  =  +0.78      252  |   +0.29 1286 |   +0.49 1076 |   +8.40  821 |  New Mexico St.
1124  Devin Cosgriff            =  +0.78       88  |   +0.77  919 |   +0.01 1594 |  +30.45  127 |  Michigan
1125  Grace Galbavy             =  +0.78      235  |   -1.24 2630 |   +2.02  195 |   +6.10  989 |  Wake Forest
1126  Raven Preston             =  +0.77      196  |   +0.88  838 |   -0.10 1698 |   -0.17 1509 |  App State
1127  Lara Alonso               =  +0.77      217  |   +0.25 1326 |   +0.52 1052 |   +2.48 1283 |  Oregon St.
1128  Ava Card                  =  +0.77      153  |   +1.09  712 |   -0.32 1944 |  +12.26  613 |  Chattanooga
1129  Destinee Hooks            =  +0.77      317  |   +0.42 1189 |   +0.35 1223 |   +8.61  809 |  Texas Tech
1130  Bella Hasan               =  +0.77      169  |   +0.75  929 |   +0.02 1585 |   +1.30 1372 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  J'Adore Young             =  +0.77      344  |   +1.00  759 |   -0.23 1846 |   -3.70 1773 |  Providence
1132  Whitney Hart              =  +0.76      195  |   +0.91  806 |   -0.15 1744 |   +7.48  881 |  Southern Miss.
1133  Delainey Miller           =  +0.75      249  |   +1.05  729 |   -0.30 1922 |   +5.30 1046 |  Santa Clara
1134  JaNyla Bush               =  +0.75      216  |   -0.56 2084 |   +1.31  463 |   +5.39 1038 |  Missouri St.
1135  Stephanie Okechukwu       =  +0.75      171  |   -0.49 2015 |   +1.24  513 |  +12.29  611 |  Texas Tech
1136  Sofia Alonso              =  +0.74      346  |   +2.36  223 |   -1.61 2903 |   +4.95 1076 |  California Baptist
1137  Jasmine Timmerson         =  +0.74      152  |   +0.02 1519 |   +0.72  874 |   +6.00  999 |  Davidson
1138  Jeriyah Baines            =  +0.74       94  |   +0.38 1217 |   +0.36 1220 |   -3.05 1715 |  East Texas A&M
1139  Soma Okolo                =  +0.74      111  |   +0.67  983 |   +0.07 1543 |  +20.41  358 |  Miami (FL)
1140  Morgan Trigueiro          =  +0.74      158  |   +0.26 1322 |   +0.48 1085 |   +3.20 1232 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Tessa Grady               =  +0.74      259  |   +1.31  589 |   -0.57 2185 |   +1.11 1392 |  Coastal Carolina
1142  Rebecca Osei-Owusu        =  +0.73      273  |   +0.49 1138 |   +0.24 1343 |   -7.93 2099 |  FDU
1143  Sara Lewis                =  +0.72      312  |   +0.81  879 |   -0.09 1687 |   +4.66 1102 |  George Washington
1144  Samara Morrow             =  +0.72      161  |   +1.37  565 |   -0.65 2248 |  +13.15  574 |  Abilene Christian
1145  Marisa Chapman            =  +0.72      273  |   -0.90 2369 |   +1.62  335 |   +4.55 1113 |  Yale
1146  Jazmyne Jackson           =  +0.72      294  |   +1.44  523 |   -0.72 2304 |   +0.18 1481 |  Louisiana
1147  Kamari Sims               =  +0.72      239  |   +0.78  911 |   -0.07 1665 |   +5.50 1031 |  George Washington
1148  Neenah George             =  +0.71      236  |   +1.24  626 |   -0.53 2138 |   -6.24 1964 |  Northern Colo.
1149  McKayla Hosley            =  +0.71      165  |   +0.67  987 |   +0.05 1559 |   -2.61 1682 |  Longwood
1150  CJ Latta                  =  +0.70      198  |   +0.89  828 |   -0.19 1791 |   +1.81 1331 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Nile Muguira Orbe         =  +0.70      130  |   -0.09 1622 |   +0.79  815 |   -1.81 1620 |  Western Mich.
1152  Kylie Ray                 =  +0.70      398  |   +1.19  657 |   -0.49 2107 |   +1.82 1330 |  San Diego
1153  Milana Nenadic            =  +0.69      108  |   +1.29  598 |   -0.60 2210 |   +0.72 1426 |  Seattle U
1154  Olivia Ostoni             =  +0.69      188  |   -0.11 1634 |   +0.80  806 |   -2.88 1703 |  La Salle
1155  Reese Zemitis             =  +0.69      290  |   +0.87  841 |   -0.18 1783 |   +1.00 1399 |  Bucknell
1156  Gabby Casey               =  +0.69      302  |   +0.96  780 |   -0.27 1899 |   -3.86 1787 |  Saint Joseph's
1157  Marta Moscarella          =  +0.69      142  |   +0.82  877 |   -0.13 1725 |   +8.40  822 |  Xavier
1158  Julia Coleman             =  +0.69      293  |   +1.43  526 |   -0.75 2332 |   +6.60  946 |  UIC
1159  Mable Doumbia             =  +0.68      182  |   -0.19 1712 |   +0.87  744 |   +2.16 1305 |  FIU
1160  Indiah Hutchinson         =  +0.68      103  |   +0.60 1043 |   +0.08 1520 |   +0.85 1413 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Jania Akins               =  +0.68       96  |   -0.02 1561 |   +0.70  888 |   -6.18 1957 |  Canisius
1162  Avery Sussex              =  +0.68      326  |   +0.61 1032 |   +0.07 1540 |   +1.23 1378 |  UC Davis
1163  Aryelle Stevens           =  +0.67      197  |   +0.88  832 |   -0.21 1816 |  -10.44 2278 |  Georgia St.
1164  Emma Leon                 =  +0.67      129  |   +0.96  784 |   -0.29 1916 |   -2.13 1645 |  Liberty
1165  Naya Ojukwu               =  +0.67      145  |   +0.51 1125 |   +0.16 1428 |  +15.06  511 |  California
1166  Asha Nightingale          =  +0.67      149  |   +0.20 1364 |   +0.47 1101 |   +6.25  975 |  Davidson
1167  Joanie Quinn              =  +0.67      266  |   +0.28 1308 |   +0.39 1177 |   -5.84 1933 |  La Salle
1168  Kennedy Harris            =  +0.66      235  |   +0.50 1129 |   +0.16 1424 |  +12.17  616 |  West Virginia
1169  Greta Ramon               =  +0.66      143  |   -0.37 1884 |   +1.03  636 |   -2.38 1666 |  North Ala.
1170  Emmah McAmis              =  +0.66      280  |   +1.23  631 |   -0.57 2189 |   +2.41 1288 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jordin Richardson         =  +0.66      148  |   -0.28 1800 |   +0.93  702 |   -4.01 1799 |  Radford
1172  Kaylea Lacey              =  +0.66      264  |   +0.56 1076 |   +0.09 1504 |   +1.86 1324 |  Wichita St.
1173  Chloe Mann                =  +0.65      281  |   +0.22 1349 |   +0.43 1135 |   +3.24 1226 |  Grand Canyon
1174  Aicha Bah                 =  +0.65      250  |   +0.31 1277 |   +0.35 1229 |   -2.47 1672 |  Washington St.
1175  Ivy Brown                 =  +0.65      243  |   -0.39 1912 |   +1.04  628 |  +12.29  610 |  Fresno St.
1176  Ava Sawi                  =  +0.65      194  |   -0.23 1755 |   +0.88  734 |  +10.44  701 |  Furman
1177  Laia Crespin Pastor       =  +0.65      330  |   +0.89  829 |   -0.24 1854 |   +5.09 1062 |  VCU
1178  Macey Fegan               =  +0.65      295  |   +1.02  751 |   -0.37 2008 |   -7.22 2040 |  Akron
1179  Cora Horvath              =  +0.65      236  |   +0.45 1168 |   +0.20 1383 |   -3.68 1768 |  East Texas A&M
1180  Hilary Behrens            =  +0.65      110  |   +1.64  441 |   -0.99 2537 |   +0.06 1491 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Nevaeh Parrish            =  +0.65      127  |   +0.92  802 |   -0.27 1897 |   +5.34 1044 |  Eastern Wash.
1182  Nevaeh Caffey             =  +0.65      427  |   +1.92  345 |   -1.27 2727 |   +6.41  964 |  Missouri
1183  Ava Miles                 =  +0.65      141  |   +0.73  947 |   -0.08 1675 |  +25.36  214 |  Nebraska
1184  Sanaa Tripp               =  +0.65      149  |   -0.60 2125 |   +1.24  510 |  +14.03  547 |  St. John's (NY)
1185  Maria Konstantinidou      =  +0.65      107  |   +0.16 1394 |   +0.48 1082 |   +4.31 1134 |  San Diego St.
1186  Kirston Verhulst          =  +0.64      290  |   +0.27 1313 |   +0.37 1199 |   +0.33 1473 |  Middle Tenn.
1187  Gia Vukona                =  +0.64      107  |   -0.20 1725 |   +0.84  773 |   +3.44 1209 |  Idaho St.
1188  Emmie Streams-Stevens     =  +0.64      228  |   +0.58 1059 |   +0.06 1551 |   -6.64 1995 |  Maine
1189  Mariyah Noel              =  +0.64      200  |   -1.31 2678 |   +1.95  218 |   +4.91 1078 |  Kansas
1190  Lyriq Mastin              =  +0.64      193  |   -0.24 1758 |   +0.88  740 |   -0.44 1528 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Melicia Nelson            =  +0.64      169  |   -0.02 1555 |   +0.65  929 |   +0.16 1483 |  Southern Utah
1192  Kendall Perry             =  +0.64      119  |   -0.34 1866 |   +0.98  667 |  +12.11  620 |  Georgetown
1193  Vivien Nejašmić           =  +0.63      232  |   -0.80 2290 |   +1.43  419 |   -3.34 1736 |  La Salle
1194  Amiyah Buchanan           =  +0.63      184  |   +1.07  717 |   -0.43 2063 |   -8.27 2136 |  Southern Ind.
1195  Jocelyn Schiller          =  +0.63      259  |   +0.95  788 |   -0.32 1949 |   -1.08 1567 |  North Dakota St.
1196  Amiya Moses               =  +0.63      200  |   -0.09 1624 |   +0.73  865 |   -4.73 1850 |  La Salle
1197  Tristan Rickenbacker      =  +0.62      143  |   +0.59 1055 |   +0.04 1567 |   -3.37 1745 |  East Carolina
1198  Dakota Nap                =  +0.62      182  |   -0.35 1871 |   +0.97  671 |   +5.30 1048 |  Weber St.
1199  Olivia O'Meally           =  +0.62      123  |   -0.63 2148 |   +1.25  497 |   +6.49  956 |  NJIT
1200  Molly Ladwig              =  +0.62      189  |   +0.00 1538 |   +0.61  956 |  +10.37  706 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Tamia Watkins             =  +0.62      283  |   +0.39 1215 |   +0.23 1350 |   +0.90 1409 |  Elon
1202  Jaeda Murphy              =  +0.62      318  |   -0.07 1608 |   +0.69  899 |   -3.42 1749 |  Milwaukee
1203  Paige Kohler              =  +0.61      221  |   -0.79 2282 |   +1.40  429 |   +4.84 1088 |  Fairfield
1204  Sadie Sin                 =  +0.61      247  |   +1.29  599 |   -0.68 2278 |   +5.68 1018 |  UC San Diego
1205  Sienna Wolfe              =  +0.60      168  |   +1.30  593 |   -0.70 2297 |   -5.25 1889 |  Wofford
1206  Reagan Hurst              =  +0.60      188  |   +1.18  660 |   -0.59 2195 |   +1.32 1369 |  Massachusetts
1207  Kenley McCarn             =  +0.60      337  |   +0.57 1073 |   +0.03 1571 |   -6.22 1961 |  Belmont
1208  Caroline Dotsey           =  +0.60      245  |   +0.89  830 |   -0.29 1919 |   -0.94 1557 |  Massachusetts
1209  Amiyah Reynolds           =  +0.59      148  |   +0.35 1247 |   +0.25 1329 |   +1.26 1375 |  UT Arlington
1210  Journee Harris            =  +0.59       88  |   +0.32 1266 |   +0.27 1302 |   -3.36 1742 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Jayla Constant            =  +0.59      288  |   +0.18 1379 |   +0.41 1158 |   -2.40 1669 |  UNLV
1212  Keiara Gregory            =  +0.59      112  |   -0.60 2128 |   +1.19  537 |   +3.78 1183 |  Bethune-Cookman
1213  Cherie Spencer            =  +0.59      257  |   +0.28 1300 |   +0.31 1260 |   +2.14 1309 |  North Texas
1214  Bailey Timmons            =  +0.59      252  |   -0.16 1684 |   +0.75  844 |   +0.45 1460 |  Louisiana
1215  Lizzy Gruber              =  +0.59      297  |   +0.95  787 |   -0.37 1998 |   -4.05 1802 |  Maine
1216  Shorna Preston            =  +0.59      115  |   -1.12 2525 |   +1.71  300 |   +5.98 1000 |  FIU
1217  Mahogany Chandler-Roberts =  +0.58      433  |   +1.34  578 |   -0.76 2347 |   +8.02  849 |  UCF
1218  Aiyanna Perkins           =  +0.58      254  |   -0.38 1907 |   +0.96  674 |   -0.71 1538 |  Massachusetts
1219  Vienna Murray             =  +0.58      102  |   +0.70  963 |   -0.12 1707 |  +24.72  235 |  Oklahoma
1220  Jada Hunter               =  +0.58      244  |   -1.27 2649 |   +1.85  254 |  +10.64  690 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Claudia Acin              =  +0.58      133  |   +1.89  353 |   -1.32 2752 |   -3.02 1710 |  Liberty
1222  Breauna Ware              =  +0.58      300  |   -0.08 1617 |   +0.66  923 |   +4.57 1111 |  Wake Forest
1223  Taliah Cornish            =  +0.57       87  |   +0.33 1259 |   +0.24 1337 |   +3.15 1234 |  Charlotte
1224  Isla Juffermans           =  +0.57      201  |   +0.16 1393 |   +0.41 1160 |   -2.10 1644 |  Col. of Charleston
1225  Jamila Ray                =  +0.57      117  |   +0.65 1002 |   -0.08 1673 |   +0.64 1436 |  Western Ky.
1226  Tyonna Bailey             =  +0.57      361  |   +0.65  996 |   -0.08 1680 |   +4.63 1105 |  Saint Louis
1227  Justice Zimmerman         =  +0.57      109  |   -0.60 2129 |   +1.17  551 |  +12.26  614 |  Western Caro.
1228  Dayana Mendes             =  +0.57      156  |   +0.60 1046 |   -0.03 1632 |  +19.70  375 |  Miami (FL)
1229  Kimmie Hicks              =  +0.56      162  |   +0.47 1153 |   +0.10 1497 |  +10.46  700 |  UNCW
1230  Jim'Miyah Branton         =  +0.56      216  |   -0.38 1901 |   +0.94  695 |   +7.13  903 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Sophia Askew-Goncalves    =  +0.56      115  |   +0.65  998 |   -0.09 1689 |  -11.00 2314 |  Grambling
1232  Kira Reynolds             =  +0.56      153  |   -0.32 1840 |   +0.87  743 |  +11.74  629 |  Colorado
1233  Aniyah Ruddock            =  +0.56      223  |   +0.81  883 |   -0.26 1877 |   +1.78 1334 |  Arkansas St.
1234  Rose Simpson              =  +0.55      185  |   +0.72  952 |   -0.17 1763 |   +0.19 1479 |  UNC Greensboro
1235  Jaidyn Gunter             =  +0.55      136  |   -0.29 1815 |   +0.84  774 |   +7.17  900 |  Cincinnati
1236  Lia Anderson              =  +0.55      140  |   +0.18 1374 |   +0.37 1208 |   +5.34 1043 |  Ga. Southern
1237  Peris Smith               =  +0.55      153  |   -0.07 1601 |   +0.61  959 |   -6.87 2012 |  Campbell
1238  Cyriah Griffin            =  +0.55      236  |   -0.64 2157 |   +1.18  543 |   +6.26  974 |  VCU
1239  Imani Daniel              =  +0.54      298  |   +0.42 1187 |   +0.12 1462 |   +0.12 1487 |  Louisiana
1240  Emmy Stout                =  +0.54      224  |   -0.36 1877 |   +0.90  725 |   -4.38 1825 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  PATIENCE JOHN             =  +0.54      113  |   +0.38 1221 |   +0.17 1419 |  -11.17 2327 |  UMES
1242  Kameryn Dorsey            =  +0.54      253  |   -0.25 1775 |   +0.79  811 |   +0.60 1440 |  Binghamton
1243  Theresa Biladi            =  +0.54      269  |   +0.61 1030 |   -0.07 1669 |   -7.28 2043 |  FDU
1244  Veronaye Charlton         =  +0.54      194  |   +0.14 1415 |   +0.39 1174 |   +4.97 1074 |  Austin Peay
1245  Brooke Nichelson          =  +0.53      140  |   -0.03 1568 |   +0.56 1004 |   +4.53 1114 |  Eastern Ky.
1246  Bella Pucci               =  +0.53      424  |   +0.05 1487 |   +0.48 1083 |   -0.94 1556 |  Binghamton
1247  Aili Tanke                =  +0.53      323  |   -0.33 1856 |   +0.86  753 |   -6.25 1965 |  Nevada
1248  Hillary Dawson            =  +0.53      171  |   +0.00 1544 |   +0.53 1041 |  +13.04  577 |  Louisiana Tech
1249  Yana Karamfilova          =  +0.53      167  |   +0.29 1284 |   +0.23 1348 |   -5.22 1882 |  Pacific
1250  Naylee Cortes             =  +0.52      173  |   +0.06 1482 |   +0.47 1107 |   +8.90  788 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Cail Jahnke               =  +0.52       93  |   -0.18 1703 |   +0.70  889 |  +15.52  496 |  Colorado
1252  Mia Bergstrom             =  +0.52      319  |   +0.33 1265 |   +0.20 1388 |   +4.14 1152 |  Saint Louis
1253  Ariadna Termis            =  +0.52      278  |   +0.07 1470 |   +0.45 1125 |   +2.13 1311 |  Georgia Tech
1254  Kaitlyn Duhon             =  +0.52      245  |   +0.59 1049 |   -0.07 1671 |   +7.39  889 |  Auburn
1255  Haeli Tart                =  +0.52      126  |   -0.51 2040 |   +1.03  634 |   +6.65  940 |  Southern Ill.
1256  Addisen Mastriano         =  +0.52       97  |   +0.20 1363 |   +0.32 1253 |   -2.75 1689 |  Detroit Mercy
1257  Reagan Wilson             =  +0.51      171  |   +0.69  971 |   -0.17 1770 |   +2.77 1265 |  Toledo
1258  Julia Corsentino          =  +0.51      196  |   +0.96  785 |   -0.44 2073 |   -1.43 1587 |  Marist
1259  Ande'a Cherisier          =  +0.51       92  |   +0.26 1320 |   +0.25 1318 |  +21.48  324 |  Pittsburgh
1260  Sumayah Sugapong          =  +0.51      323  |   +0.51 1122 |   -0.00 1608 |   +6.37  966 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Ariella Henigan           =  +0.51      342  |   -0.43 1961 |   +0.94  690 |   -1.87 1629 |  Howard
1262  Alexandra Eschmeyer       =  +0.51      329  |   +0.10 1452 |   +0.41 1167 |   -4.38 1826 |  Stanford
1263  Dorja Zaja                =  +0.51      125  |   -0.17 1689 |   +0.68  908 |  +11.46  645 |  Wisconsin
1264  Caitie Gingras            =  +0.51      105  |   +1.06  725 |   -0.55 2161 |   +1.51 1355 |  Eastern Wash.
1265  Karina Gordon             =  +0.51      217  |   +0.68  975 |   -0.17 1771 |   -0.77 1540 |  FGCU
1266  Dora Kastl                =  +0.51      196  |   +0.85  858 |   -0.34 1977 |   +4.88 1080 |  Yale
1267  Jadyn Atchison            =  +0.51      221  |   +1.38  561 |   -0.87 2438 |   -2.36 1664 |  App State
1268  Erica Carr                =  +0.50      203  |   +0.42 1184 |   +0.08 1524 |  -11.83 2367 |  Northwestern St.
1269  Ma'Riya Vincent           =  +0.50      281  |   +0.12 1431 |   +0.38 1195 |   +0.99 1401 |  Wichita St.
1270  Destiny Thomas            =  +0.50      238  |   +0.73  940 |   -0.24 1853 |   +2.33 1291 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kayla Greyvensteyn        =  +0.49       97  |   +0.98  766 |   -0.48 2100 |   -4.15 1814 |  American
1272  Shakara McCline           =  +0.49      224  |   -0.25 1774 |   +0.75  850 |   +7.25  898 |  Southern Ill.
1273  Mahli Abdouch             =  +0.49      261  |   +0.72  950 |   -0.23 1842 |   -3.07 1719 |  South Dakota St.
1274  Mackenzie Chatfield       =  +0.49      392  |   +0.49 1134 |   -0.00 1610 |   -3.67 1767 |  Washington St.
1275  Maggie Taylor             =  +0.49      113  |   +0.11 1447 |   +0.38 1185 |   -4.17 1815 |  Drake
1276  Akeelah Lafleur           =  +0.49       92  |   -0.26 1780 |   +0.75  847 |   +0.74 1423 |  Towson
1277  Zoe Stewart               =  +0.49      413  |   +0.29 1287 |   +0.20 1382 |   -1.08 1568 |  Howard
1278  Miyah Verse               =  +0.49      288  |   +0.09 1460 |   +0.40 1173 |   +6.50  955 |  Texas A&M
1279  Summer Bostock            =  +0.49       89  |   -0.14 1662 |   +0.63  947 |   +2.29 1293 |  Northeastern
1280  Kyndall Hunter            =  +0.48      378  |   +0.89  823 |   -0.41 2047 |   +8.68  804 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Delaney White             =  +0.48      195  |   -0.64 2159 |   +1.12  572 |   +4.61 1108 |  UC Irvine
1282  Aurora Almón              =  +0.48       96  |   -0.34 1870 |   +0.83  783 |   +9.85  737 |  Florida
1283  Morgan Maldonado          =  +0.48      260  |   +1.03  739 |   -0.55 2165 |   +2.62 1274 |  Boise St.
1284  Abbey Vallance            =  +0.48      164  |   -1.51 2793 |   +1.99  205 |   +3.15 1235 |  St. Thomas (MN)
1285  Madisyn Jordan            =  +0.48      123  |   -0.29 1816 |   +0.77  830 |   +7.13  905 |  Wake Forest
1286  Quinn Vice                =  +0.48      246  |   +0.73  942 |   -0.25 1871 |   -4.31 1824 |  Drake
1287  Stella Mavuanga           =  +0.48      148  |   +0.25 1331 |   +0.23 1357 |   +5.97 1002 |  Xavier
1288  Amit Arieli               =  +0.48      184  |   +0.79  907 |   -0.31 1931 |   -8.22 2130 |  Campbell
1289  Tierney Kelsey            =  +0.48      281  |   +1.42  532 |   -0.95 2496 |   +1.83 1329 |  Memphis
1290  Juliana Rodger            =  +0.47      199  |   +1.29  602 |   -0.82 2396 |   -2.81 1696 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Danni Scully              =  +0.47      124  |   +0.86  851 |   -0.39 2019 |   +1.90 1322 |  Ohio
1292  Krystal Arnason           =  +0.47      217  |   -0.13 1656 |   +0.60  975 |   +2.91 1252 |  Idaho St.
1293  Eleonora Villa            =  +0.46      301  |   -0.13 1655 |   +0.59  981 |   -4.43 1829 |  Washington St.
1294  Grace Hintz               =  +0.46      232  |   +1.30  596 |   -0.84 2412 |   +2.60 1276 |  Weber St.
1295  Mary-Kate Tshibuabua      =  +0.46      262  |   +0.72  954 |   -0.26 1884 |   +4.13 1154 |  George Mason
1296  Stanislava Kabernick      =  +0.46       90  |   +0.30 1279 |   +0.16 1432 |   +3.80 1181 |  Middle Tenn.
1297  Vera Söderblom            =  +0.46      172  |   +0.04 1498 |   +0.42 1149 |   +1.30 1373 |  USC Upstate
1298  Gracyn Lovette            =  +0.46      343  |   +0.35 1250 |   +0.11 1486 |   -4.62 1841 |  Lehigh
1299  Celeste Harper            =  +0.46      185  |   +0.13 1423 |   +0.33 1247 |   -1.48 1593 |  Manhattan
1300  Mallory Miller            =  +0.45       90  |   +0.20 1359 |   +0.25 1325 |   +9.32  760 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Abby Tuttle               =  +0.45      262  |   +0.59 1048 |   -0.14 1733 |  -13.76 2477 |  UNI
1302  Angela Carroll            =  +0.45      217  |   +0.57 1068 |   -0.12 1706 |   +1.16 1387 |  Arkansas St.
1303  Jordyn DeVaughn           =  +0.45      302  |   +0.58 1064 |   -0.12 1718 |   +2.81 1262 |  Air Force
1304  Chikae Desdunes           =  +0.45      172  |   -0.82 2309 |   +1.27  483 |  +14.16  543 |  Rutgers
1305  Addy Horsley              =  +0.44      146  |   +0.56 1080 |   -0.11 1705 |   -2.18 1648 |  Utah St.
1306  Jaelynn Housey            =  +0.44      254  |   -0.43 1964 |   +0.88  738 |   -3.34 1738 |  Fla. Atlantic
1307  Kennedy Holman            =  +0.44      117  |   -0.97 2419 |   +1.41  427 |  +11.63  636 |  Oregon
1308  Luisa Vydrova             =  +0.44      275  |   -0.58 2107 |   +1.02  638 |   +3.98 1170 |  Yale
1309  Raina McGowens            =  +0.44      318  |   -0.02 1558 |   +0.46 1112 |   +8.89  789 |  Furman
1310  Taryn Campbell            =  +0.44      252  |   +0.68  979 |   -0.24 1852 |   -7.94 2101 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Isabella Wesley           =  +0.44      266  |   +0.55 1093 |   -0.11 1702 |   -0.90 1554 |  Brown
1312  Abby Krzewinski           =  +0.44      114  |   -0.63 2145 |   +1.07  609 |   -0.81 1546 |  North Dakota St.
1313  Sara Schmerbach           =  +0.44      148  |   +0.85  856 |   -0.42 2049 |   +3.52 1203 |  Santa Clara
1314  Kayla Jones               =  +0.43      287  |   +0.39 1211 |   +0.04 1562 |   +6.29  970 |  LMU (CA)
1315  Avery Waddington          =  +0.43      225  |   +0.63 1013 |   -0.20 1800 |   -4.29 1823 |  Montana
1316  Layla Hays                =  +0.43       96  |   -0.51 2044 |   +0.94  693 |  +20.38  359 |  Iowa
1317  Khloe Ford                =  +0.42      295  |   +1.22  646 |   -0.79 2368 |   +5.68 1017 |  Missouri
1318  Diamond Watters           =  +0.42      134  |   +0.78  908 |   -0.36 1994 |   -0.66 1535 |  Towson
1319  Marta Forsline            =  +0.42      276  |   +0.46 1162 |   -0.04 1638 |   +0.62 1438 |  UC Davis
1320  Camryn Collins            =  +0.41      250  |   +0.56 1082 |   -0.14 1735 |   +0.48 1459 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Amya Moody                =  +0.41       99  |   +0.28 1297 |   +0.13 1452 |   -1.64 1612 |  CSUN
1322  Chauncey Andersen         =  +0.41      180  |   -0.05 1578 |   +0.46 1116 |   +7.67  868 |  UC Santa Barbara
1323  Nataliyah Gray            =  +0.41      179  |   -0.39 1919 |   +0.80  805 |  +14.94  513 |  Tulane
1324  Elisha Dykstra            =  +0.41      105  |   -0.39 1922 |   +0.80  802 |   -3.81 1783 |  Lindenwood
1325  Mya Kone                  =  +0.41      333  |   -1.15 2551 |   +1.56  364 |   +0.50 1454 |  Middle Tenn.
1326  Anna Wypych               =  +0.41      127  |   +0.30 1283 |   +0.11 1487 |  +19.41  383 |  Michigan St.
1327  Shay Shippen              =  +0.40      156  |   +0.40 1207 |   +0.01 1597 |   -2.77 1693 |  Montana
1328  Xiao Zhang                =  +0.40      173  |   +0.17 1387 |   +0.23 1347 |  +13.40  563 |  Iowa St.
1329  Layla-J Cameron           =  +0.40       94  |   +0.11 1448 |   +0.29 1277 |   -4.08 1806 |  Central Ark.
1330  Ilse de Vries             =  +0.40      156  |   +0.16 1399 |   +0.24 1340 |   -1.68 1614 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Ava Persichetti           =  +0.40      351  |   +1.24  625 |   -0.84 2414 |  +10.61  692 |  Richmond
1332  Ada Toribio               =  +0.40      381  |   +0.35 1241 |   +0.04 1563 |   +6.58  948 |  VCU
1333  Kaemyn Bekemeier          =  +0.39      326  |   -0.69 2205 |   +1.09  595 |   +3.45 1208 |  Missouri St.
1334  Kaylah Thornton           =  +0.39      205  |   -0.20 1723 |   +0.59  980 |   -9.67 2235 |  Akron
1335  Anna Kunzwiler            =  +0.39      203  |   -0.12 1652 |   +0.51 1053 |   +0.67 1434 |  Bucknell
1336  Aubrey Hishaw             =  +0.39      192  |   -0.32 1843 |   +0.71  881 |  -10.68 2297 |  Oral Roberts
1337  Anisa Akinola             =  +0.39      216  |   -1.17 2572 |   +1.56  366 |   -3.23 1732 |  Queens (NC)
1338  Nevaeh Lucious            =  +0.39      176  |   -0.51 2043 |   +0.90  726 |   +4.38 1129 |  Missouri St.
1339  Marina Radocaj            =  +0.39      136  |   -0.51 2041 |   +0.90  727 |   -6.03 1949 |  Pacific
1340  Ariana Meriedy            =  +0.39      157  |   +0.21 1356 |   +0.18 1408 |   +1.78 1335 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Ofir Parpara              =  +0.39       95  |   +0.24 1342 |   +0.15 1436 |   -3.33 1735 |  Akron
1342  Magda Freire              =  +0.38      141  |   +0.48 1149 |   -0.10 1693 |   +4.47 1121 |  Dartmouth
1343  Solenne Olenga            =  +0.38      187  |   +0.51 1119 |   -0.14 1729 |   -6.01 1945 |  Lamar University
1344  Diann Jackson             =  +0.38      198  |   +0.51 1123 |   -0.14 1730 |   -5.70 1922 |  Buffalo
1345  KK Brodie                 =  +0.37      228  |   -0.21 1741 |   +0.59  985 |   -6.67 1998 |  Belmont
1346  Olivia Olson              =  +0.37      301  |   +0.19 1369 |   +0.18 1396 |   +2.15 1308 |  Marshall
1347  Alexis Leyva              =  +0.37      320  |   -0.51 2036 |   +0.88  741 |   -0.02 1498 |  Wichita St.
1348  Ava Zediker               =  +0.37      335  |   +0.80  891 |   -0.44 2064 |   +1.46 1358 |  Creighton
1349  SaBreya Monsanto          =  +0.37      145  |   -1.13 2534 |   +1.50  385 |   -0.05 1503 |  ETSU
1350  Teagan Mallegni           =  +0.37      280  |   +0.37 1230 |   -0.00 1607 |  +11.28  649 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  D'Myjah Bolds             =  +0.37      330  |   +1.88  359 |   -1.51 2853 |   +4.25 1142 |  Saint Louis
1352  Lydia Ledford             =  +0.37      199  |   -0.88 2352 |   +1.24  511 |   +8.08  842 |  Chattanooga
1353  Jaeda Wilson              =  +0.37      208  |   +0.30 1281 |   +0.07 1541 |   +3.49 1205 |  George Washington
1354  Jahda Denis               =  +0.36      384  |   +1.83  383 |   -1.46 2829 |   +3.95 1171 |  Saint Louis
1355  Tristen Taylor            =  +0.36      288  |   +0.41 1194 |   -0.05 1653 |   +2.95 1248 |  Temple
1356  Quinn Boettinger          =  +0.36      192  |   +0.08 1465 |   +0.28 1293 |   -3.55 1759 |  Navy
1357  Simone Pelish             =  +0.36      216  |   +0.97  773 |   -0.61 2219 |   +0.36 1469 |  Villanova
1358  Lev Feiman                =  +0.36      230  |   -0.31 1836 |   +0.67  913 |   +4.76 1095 |  UC San Diego
1359  Grace Sundback            =  +0.36      165  |   -0.21 1734 |   +0.57 1003 |   +4.41 1125 |  Siena
1360  Izzy Adams                =  +0.36      286  |   +0.22 1352 |   +0.14 1443 |   +7.47  882 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Komari Booker             =  +0.35       93  |   +0.71  960 |   -0.35 1988 |   +2.44 1285 |  NIU
1362  Brooke Suttle             =  +0.35      311  |   +0.54 1097 |   -0.19 1790 |   +4.49 1118 |  Penn
1363  Jacklynn Hosier           =  +0.35      293  |   +1.31  587 |   -0.96 2514 |   +1.78 1337 |  Vermont
1364  Antonicia Moultrie        =  +0.35      165  |   -0.15 1674 |   +0.50 1064 |   -3.11 1722 |  Ohio
1365  Ella Wigal                =  +0.35      162  |   -1.17 2570 |   +1.52  379 |   -5.20 1877 |  Winthrop
1366  Shamira Morton            =  +0.35      162  |   +1.17  666 |   -0.82 2399 |   -1.54 1602 |  Seton Hall
1367  Anjanae Richardson        =  +0.35      292  |   +0.88  831 |   -0.54 2148 |   +1.12 1389 |  Memphis
1368  Teagan Erickson           =  +0.35      112  |   +0.72  957 |   -0.37 2002 |   -1.46 1589 |  Montana St.
1369  Katie Diao                =  +0.35      140  |   +0.67  984 |   -0.33 1961 |   +4.48 1120 |  Yale
1370  Brynna Pukis              =  +0.34      188  |   -1.05 2478 |   +1.40  433 |   +9.50  754 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Kayleigh Heckel           =  +0.34      100  |   -0.31 1833 |   +0.65  932 |   +0.80 1417 |  UConn
1372  Makayla Jackson           =  +0.34      387  |   -0.63 2152 |   +0.97  669 |   -1.59 1607 |  Detroit Mercy
1373  Claudia Clement Marsan    =  +0.34      100  |   +0.58 1057 |   -0.25 1865 |   +0.35 1471 |  Marist
1374  Emma Zuccon               =  +0.33      160  |   +0.87  844 |   -0.53 2147 |   -0.90 1553 |  UAlbany
1375  Camryn O'Neil             =  +0.33      178  |   +0.09 1459 |   +0.24 1342 |   -8.67 2166 |  Jackson St.
1376  Talia Maxwell             =  +0.33      205  |   +1.23  633 |   -0.90 2460 |   -0.97 1558 |  Cal St. Fullerton
1377  Sarah Miller              =  +0.33      186  |   -0.75 2250 |   +1.08  602 |   +3.67 1192 |  UC Irvine
1378  Justice Tramble           =  +0.33      212  |   +1.13  688 |   -0.80 2378 |   +1.20 1383 |  Northeastern
1379  Mia James                 =  +0.33      204  |   -0.05 1581 |   +0.38 1194 |   -3.05 1714 |  Col. of Charleston
1380  Esther Rodellar           =  +0.33      166  |   +0.16 1391 |   +0.16 1422 |   -3.72 1774 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Kearra Jones              =  +0.33      204  |   -0.06 1589 |   +0.38 1186 |   -0.10 1506 |  Howard
1382  Luna Ueda                 =  +0.33      315  |   -0.28 1797 |   +0.60  972 |   +1.33 1368 |  Eastern Ky.
1383  Reagan Bender             =  +0.32      113  |   +0.17 1389 |   +0.16 1429 |  +18.96  394 |  Louisville
1384  Chinenye Odenigbo         =  +0.32      200  |   +0.24 1339 |   +0.09 1515 |   -0.09 1505 |  Massachusetts
1385  Avery Mier                =  +0.32       99  |   -0.73 2230 |   +1.04  623 |   -1.86 1627 |  Central Ark.
1386  Hailee Swain              =  +0.32      396  |   +0.40 1202 |   -0.09 1681 |   -3.60 1763 |  Stanford
1387  Fanta Kone                =  +0.31      198  |   -0.50 2031 |   +0.82  792 |   -2.75 1690 |  Sam Houston
1388  Abigail Casper            =  +0.31      163  |   +0.03 1511 |   +0.28 1285 |   -3.21 1730 |  Holy Cross
1389  Jasmynne Gibson           =  +0.31      221  |   +0.49 1130 |   -0.18 1781 |   +9.96  731 |  UCF
1390  Kylie Diaz                =  +0.31      184  |   -0.24 1760 |   +0.55 1020 |   +2.42 1287 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Alanna Benoit             =  +0.31      159  |   -0.32 1850 |   +0.63  941 |   -5.88 1935 |  Quinnipiac
1392  Carmaya Bowman            =  +0.31      117  |   -0.33 1854 |   +0.64  938 |   -1.03 1561 |  Mercyhurst
1393  Tanyuel Welch             =  +0.31      274  |   +1.23  636 |   -0.92 2477 |   +5.82 1011 |  Missouri
1394  Ava Raymond               =  +0.31      212  |   +0.16 1397 |   +0.15 1439 |   +2.80 1263 |  UT Arlington
1395  Giana Hoddinott           =  +0.31      151  |   -0.40 1927 |   +0.71  882 |   -1.23 1575 |  Rider
1396  Aolani Woldai             =  +0.30      235  |   -0.92 2384 |   +1.23  515 |   +2.88 1258 |  UTEP
1397  Maria Burliga             =  +0.30      253  |   -0.56 2078 |   +0.86  751 |   +7.36  891 |  San Francisco
1398  Heidur Karlsdottir        =  +0.30      162  |   +0.62 1020 |   -0.32 1952 |  +13.53  559 |  Colorado St.
1399  Zoe Shaw                  =  +0.30      107  |   +0.52 1110 |   -0.22 1835 |  +11.50  641 |  UC Santa Barbara
1400  Jing Xuan Zheng           =  +0.29      342  |   -0.47 2001 |   +0.76  836 |   -8.30 2138 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ashley Chea               =  +0.29      382  |   +1.72  414 |   -1.43 2804 |   +4.50 1116 |  Princeton
1402  AVERY.HURST               =  +0.29      278  |   +0.61 1029 |   -0.32 1957 |  -11.94 2375 |  Kansas City
1403  Grace Booth               =  +0.29      273  |   +0.79  902 |   -0.51 2122 |   +0.80 1415 |  USC Upstate
1404  Alexandra Cummins         =  +0.28      222  |   +0.74  939 |   -0.45 2079 |   +3.25 1224 |  UC San Diego
1405  NaTallia Urlacher         =  +0.28      227  |   -0.53 2052 |   +0.81  796 |   -9.09 2200 |  Saint Mary's (CA)
1406  Nayli Padilla             =  +0.28      260  |   +0.03 1515 |   +0.25 1319 |   +2.26 1295 |  San Diego St.
1407  Hanna Medina Kajevic      =  +0.28      134  |   -1.33 2687 |   +1.61  338 |   +3.67 1191 |  Cleveland St.
1408  Olivia Kulyk              =  +0.28      220  |   -0.82 2306 |   +1.09  594 |   +3.95 1173 |  Fordham
1409  Ines Zounia               =  +0.27      123  |   +0.64 1008 |   -0.36 1995 |   +3.24 1225 |  Grand Canyon
1410  Karissa Antoine           =  +0.27      209  |   +0.39 1210 |   -0.12 1711 |   +3.68 1189 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Hannah Robbins            =  +0.27      229  |   -0.03 1569 |   +0.30 1266 |   +3.20 1230 |  Weber St.
1412  Eva Levingston            =  +0.27      160  |   +0.42 1182 |   -0.15 1749 |   -0.23 1514 |  Robert Morris
1413  Keira Scott               =  +0.27      190  |   -0.37 1895 |   +0.64  935 |  +12.01  623 |  Syracuse
1414  Liv Collins               =  +0.27       96  |   +0.24 1341 |   +0.03 1572 |   -8.69 2167 |  Portland St.
1415  Emma Blair                =  +0.27      172  |   -0.15 1665 |   +0.41 1155 |   +0.32 1474 |  USC Upstate
1416  Timberlynn Yeast          =  +0.27      103  |   +0.67  985 |   -0.40 2042 |   +2.31 1292 |  Robert Morris
1417  Crislyn Rose              =  +0.27      390  |   +1.18  664 |   -0.91 2469 |   -0.72 1539 |  Arkansas St.
1418  Emma Haan                 =  +0.26      310  |   +1.35  577 |   -1.08 2607 |   +1.03 1397 |  Vermont
1419  Dionne Madjo              =  +0.26      211  |   +0.25 1325 |   +0.01 1602 |   +4.72 1097 |  San Diego St.
1420  Taia McMechan             =  +0.26      176  |   +0.48 1150 |   -0.22 1825 |   -3.15 1726 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Carrington Jones          =  +0.26      291  |   +0.44 1177 |   -0.18 1773 |  -14.97 2547 |  Southeast Mo. St.
1422  Hilary Fuller             =  +0.26      122  |   -0.78 2268 |   +1.03  631 |   +9.92  734 |  Oregon
1423  Mackenzie Shivers         =  +0.25      106  |   +0.09 1458 |   +0.16 1426 |   +7.69  867 |  Oregon St.
1424  Ayla Habbal               =  +0.25       87  |   +0.64 1005 |   -0.39 2026 |   +7.03  910 |  George Washington
1425  Jayla Hearp               =  +0.25      263  |   +0.58 1058 |   -0.33 1967 |   -2.71 1688 |  East Carolina
1426  Stella Szabo              =  +0.25      232  |   +1.46  518 |   -1.21 2699 |   -7.31 2050 |  Pacific
1427  Taelar Felton             =  +0.25      141  |   +0.05 1490 |   +0.20 1378 |  -24.35 2926 |  Southern U.
1428  Savannah Stricker         =  +0.25      133  |   +0.08 1467 |   +0.17 1415 |   -3.03 1712 |  New Mexico
1429  Larissa Hubbard           =  +0.25      102  |   -1.11 2514 |   +1.36  449 |   +0.56 1444 |  Lamar University
1430  Jorey Buwalda             =  +0.24      158  |   +0.54 1102 |   -0.29 1920 |   +0.52 1452 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Nohealani Stores          =  +0.24      112  |   -0.88 2357 |   +1.12  570 |   +6.67  938 |  UC Irvine
1432  Bailey Flavell            =  +0.24      305  |   +0.15 1407 |   +0.09 1507 |   -5.35 1895 |  Hawaii
1433  Ally Timm                 =  +0.24      393  |   +1.13  689 |   -0.89 2452 |   +3.94 1174 |  DePaul
1434  Paris Santacaterina       =  +0.24      149  |   -0.85 2322 |   +1.09  598 |   -4.10 1808 |  Central Ark.
1435  Zaniyah Williams          =  +0.24       97  |   -0.17 1686 |   +0.40 1170 |   +4.39 1126 |  Auburn
1436  Joy Madison-Key           =  +0.24      266  |   -0.19 1718 |   +0.43 1136 |  +10.01  727 |  Louisiana Tech
1437  Erica King                =  +0.23      235  |   +0.21 1355 |   +0.02 1579 |   -2.54 1676 |  Youngstown St.
1438  Maya Linton               =  +0.23      117  |   +0.03 1505 |   +0.20 1385 |   -2.69 1687 |  UTSA
1439  Carla Viegas              =  +0.23      347  |   +0.67  986 |   -0.44 2067 |   +6.11  987 |  Duquesne
1440  Nilah Rivera              =  +0.23       90  |   -0.02 1559 |   +0.25 1323 |   -3.91 1795 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Hannah Linthacum          =  +0.23      208  |   +0.51 1121 |   -0.28 1910 |   +3.71 1186 |  Missouri St.
1442  Kamille Brown             =  +0.23      220  |   +1.13  687 |   -0.90 2463 |   -0.18 1510 |  Western Ky.
1443  Savannah Curry            =  +0.23      177  |   -0.34 1868 |   +0.57  999 |   +9.28  763 |  South Fla.
1444  Noelle Anthon             =  +0.22       97  |   -0.15 1670 |   +0.37 1200 |  +11.02  669 |  Marquette
1445  Mackenzie Wright-Rawls    =  +0.22      258  |   -0.73 2233 |   +0.95  683 |   +5.22 1055 |  NJIT
1446  Ari Woodard               =  +0.22      275  |   +0.68  973 |   -0.46 2085 |   -1.54 1601 |  Seton Hall
1447  Alden Yergey              =  +0.22      179  |   +0.59 1051 |   -0.37 1999 |   +6.91  922 |  UMBC
1448  Ella Ryan                 =  +0.22      142  |   -0.44 1971 |   +0.66  924 |  +17.70  429 |  Arizona St.
1449  Shelby Bowman             =  +0.21      189  |   +0.02 1524 |   +0.20 1387 |   -2.49 1674 |  Western Ill.
1450  Mariah Cross              =  +0.21      200  |   +0.44 1176 |   -0.23 1839 |   +1.20 1382 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Lanaijha Johnson          =  +0.20      165  |   -0.21 1733 |   +0.41 1161 |   -4.73 1848 |  Sam Houston
1452  Shariah Gailes            =  +0.20      190  |   +1.06  721 |   -0.86 2433 |   -5.25 1888 |  Canisius
1453  Angeliki Ziaka            =  +0.20      305  |   -0.59 2116 |   +0.79  817 |   +0.29 1475 |  UC Davis
1454  Kanija Daniel             =  +0.20      247  |   +0.15 1409 |   +0.05 1554 |  +15.70  491 |  Tulane
1455  Zoli Khalil               =  +0.20      217  |   -0.08 1613 |   +0.28 1294 |   -3.76 1779 |  Towson
1456  Maggie Cavanaugh          =  +0.20      369  |   -0.30 1828 |   +0.50 1065 |   +4.57 1112 |  New Hampshire
1457  Brooklyn Hall             =  +0.20      275  |   +0.36 1237 |   -0.16 1757 |   +3.35 1217 |  Marquette
1458  Sidney Quinn              =  +0.20       93  |   -0.15 1677 |   +0.35 1224 |   -2.66 1685 |  Navy
1459  Daisia Mitchell           =  +0.20      236  |   -1.41 2732 |   +1.61  341 |   -1.40 1583 |  App State
1460  Rayne Wright              =  +0.20      197  |   +1.64  442 |   -1.44 2815 |   +9.13  773 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Megan Hollingsworth       =  +0.20      329  |   -0.59 2122 |   +0.79  816 |   +4.20 1145 |  Boston College
1462  Lina Falk                 =  +0.20      302  |   -0.42 1949 |   +0.61  957 |   +2.24 1297 |  Pepperdine
1463  Gabby Mundy               =  +0.19      148  |   +0.35 1251 |   -0.16 1750 |   -5.40 1899 |  Wofford
1464  Brynn Lusby               =  +0.19      119  |   -0.22 1747 |   +0.41 1169 |   -3.99 1798 |  North Ala.
1465  Isabella Casey            =  +0.19      207  |   +1.13  690 |   -0.94 2491 |   +1.96 1320 |  Bucknell
1466  Olivia Rodrigues          =  +0.18      254  |   -0.27 1792 |   +0.45 1122 |   -4.11 1809 |  Providence
1467  Melissa Odom              =  +0.18      143  |   +0.44 1175 |   -0.26 1881 |  +12.52  597 |  Florida St.
1468  Evelyn McKnight           =  +0.18      237  |   +0.28 1296 |   -0.11 1703 |   -2.91 1705 |  Youngstown St.
1469  Anna Gooden               =  +0.17      262  |   +0.49 1140 |   -0.32 1947 |   +6.42  963 |  Kansas
1470  Zeryhia Aokuso            =  +0.17      232  |   +0.52 1111 |   -0.35 1989 |   +2.40 1289 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Julia Wilson              =  +0.17      114  |   +1.23  635 |   -1.06 2586 |   +4.58 1110 |  Gonzaga
1472  Saniya Jones              =  +0.17       90  |   +0.34 1254 |   -0.17 1769 |   -0.86 1551 |  Howard
1473  Jade Rucker               =  +0.16      165  |   -0.87 2347 |   +1.03  629 |   +7.39  890 |  Austin Peay
1474  Yanniah Boyd              =  +0.16      378  |   +0.96  786 |   -0.80 2373 |   -1.95 1636 |  Binghamton
1475  Whitney Stafford          =  +0.16      287  |   +0.03 1512 |   +0.13 1461 |  -11.30 2336 |  Kent St.
1476  Pahlyss Hokianga          =  +0.15      150  |   -0.08 1611 |   +0.23 1349 |   +6.68  937 |  Portland
1477  Sienna Dauer              =  +0.15      196  |   -0.65 2170 |   +0.80  800 |   +7.60  872 |  UNCW
1478  Emma Lizotte              =  +0.15       90  |   -0.55 2069 |   +0.70  891 |   -1.94 1634 |  Holy Cross
1479  Makenzie Luehring         =  +0.15      225  |   +0.73  945 |   -0.58 2193 |   -6.74 2005 |  Oakland
1480  Brynn Smith               =  +0.15      117  |   -0.16 1681 |   +0.31 1263 |   +9.24  768 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Mary Amoateng             =  +0.15      413  |   -0.10 1631 |   +0.25 1316 |   +3.38 1215 |  George Mason
1482  KaMyra Barber             =  +0.15      204  |   -0.26 1785 |   +0.41 1157 |   +0.76 1420 |  North Texas
1483  Apostolia Zormpala        =  +0.15       98  |   +1.09  708 |   -0.95 2498 |   -3.59 1762 |  UTEP
1484  Jordan Jones              =  +0.14      145  |   -0.42 1944 |   +0.56 1011 |   +5.94 1006 |  Florida
1485  Julia Leach               =  +0.14      216  |   -0.98 2425 |   +1.12  576 |   +2.25 1296 |  Air Force
1486  Autumn McCall             =  +0.14      191  |   -0.33 1860 |   +0.47 1102 |   +1.61 1353 |  St. Thomas (MN)
1487  Ruke Ogbevire             =  +0.14      100  |   +0.03 1506 |   +0.10 1494 |   -3.65 1765 |  Sam Houston
1488  Mari Milton               =  +0.13      351  |   -0.28 1804 |   +0.42 1148 |   -0.67 1536 |  Wichita St.
1489  Sydney Bass               =  +0.13      230  |   -0.44 1970 |   +0.58  990 |   -2.64 1684 |  Loyola Maryland
1490  Paula Tirado              =  +0.13       96  |   -0.00 1545 |   +0.13 1450 |   +8.37  825 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Miyah Brown               =  +0.13      281  |   +0.41 1195 |   -0.28 1907 |   +5.34 1041 |  UIC
1492  Clearia Peterson          =  +0.13      145  |   -0.89 2363 |   +1.02  639 |   +5.98 1001 |  Austin Peay
1493  Madison Huhn              =  +0.12      114  |   +0.73  949 |   -0.60 2211 |  -13.64 2471 |  UTRGV
1494  Lily Graves               =  +0.12      141  |   -0.63 2143 |   +0.75  843 |   -9.09 2199 |  Southern Ind.
1495  Ema Rychtecka             =  +0.12      175  |   +0.90  820 |   -0.77 2357 |   -2.06 1641 |  Delaware
1496  Ritorya Tamilo            =  +0.12      265  |   -0.15 1668 |   +0.27 1301 |   -6.03 1948 |  Hawaii
1497  Lilli Barnes              =  +0.12      293  |   +0.77  916 |   -0.66 2254 |   -5.16 1874 |  Ball St.
1498  Blayke Brackens           =  +0.12      134  |   -0.39 1914 |   +0.50 1062 |   -6.48 1983 |  East Texas A&M
1499  Aliyah Green              =  +0.12      156  |   -0.43 1959 |   +0.55 1023 |   -8.66 2165 |  North Dakota
1500  Cloe Vecina               =  +0.12      314  |   +0.66  993 |   -0.54 2157 |   +3.67 1190 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Jahzara Green             =  +0.11       93  |   -0.63 2153 |   +0.75  848 |   -5.28 1892 |  Saint Joseph's
1502  Kiara Croskey             =  +0.11      215  |   -1.16 2560 |   +1.27  485 |   +5.65 1020 |  Austin Peay
1503  Zhen Craft                =  +0.11      141  |   -0.07 1609 |   +0.19 1394 |  +21.41  328 |  Tennessee
1504  Maren Schmotzer           =  +0.11      179  |   -0.74 2245 |   +0.85  763 |  -11.31 2339 |  UNI
1505  Sania Richardson          =  +0.11      247  |   -1.00 2442 |   +1.11  585 |   +5.54 1029 |  Auburn
1506  Macie Taylor              =  +0.11      335  |   +0.75  932 |   -0.64 2245 |   -0.07 1504 |  Cleveland St.
1507  Johanna Flores            =  +0.11      182  |   -0.16 1682 |   +0.26 1305 |   -3.43 1750 |  Iona
1508  Madison Eddings           =  +0.10      130  |   -0.20 1721 |   +0.30 1275 |   -8.50 2155 |  Jackson St.
1509  Elise Horne               =  +0.10      106  |   +0.49 1135 |   -0.40 2030 |  -13.15 2453 |  UTRGV
1510  Filippa Tilliander        =  +0.10       96  |   -1.36 2701 |   +1.46  407 |   +6.60  945 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Ellery Minch              =  +0.10      109  |   +0.27 1315 |   -0.17 1765 |   -1.51 1597 |  Western Ky.
1512  Destiny Lewis             =  +0.09      101  |   -0.37 1894 |   +0.47 1106 |  -19.27 2738 |  Grambling
1513  Neso Anisiobi             =  +0.09      205  |   +0.30 1280 |   -0.21 1813 |   -8.97 2190 |  Little Rock
1514  Sahnya Jah                =  +0.09      178  |   -0.43 1965 |   +0.53 1038 |   +2.66 1271 |  Cincinnati
1515  Anna Stromberg            =  +0.09      125  |   +0.42 1183 |   -0.33 1966 |   -4.15 1812 |  NIU
1516  Ericka Huggins            =  +0.09      109  |   +0.83  872 |   -0.74 2319 |   -2.94 1707 |  Northern Colo.
1517  Claudia Lazaro            =  +0.09      235  |   -0.33 1857 |   +0.42 1145 |   -5.24 1887 |  New Haven
1518  Chelsy Singleton          =  +0.09      139  |   -0.29 1813 |   +0.38 1193 |   -6.06 1951 |  A&M-Corpus Christi
1519  Kennedy Younkin           =  +0.09      176  |   -1.38 2714 |   +1.47  400 |  -14.87 2540 |  Northern Ky.
1520  Lizzie Holder             =  +0.09      208  |   +0.24 1336 |   -0.15 1746 |   -6.60 1989 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Aniyah Riddell            =  +0.09      113  |   +0.42 1186 |   -0.33 1970 |   +7.45  885 |  Idaho
1522  Elizabeth Lavoie          =  +0.09      172  |   +0.10 1453 |   -0.01 1619 |   +2.76 1266 |  New Hampshire
1523  Ellie Richardson          =  +0.09      238  |   +0.38 1224 |   -0.29 1915 |   +8.22  835 |  Western Caro.
1524  Olivia Brown              =  +0.09      228  |   +0.68  974 |   -0.60 2208 |  -11.41 2345 |  Wright St.
1525  Kya Smith                 =  +0.09      297  |   -0.21 1738 |   +0.30 1274 |   +1.64 1346 |  Army West Point
1526  Kennedy Lee               =  +0.08      192  |   -0.59 2118 |   +0.67  910 |   +2.08 1315 |  San Diego St.
1527  Kamryn Doty               =  +0.08      255  |   -0.77 2262 |   +0.85  762 |   -0.51 1531 |  Elon
1528  Aleah Snead               =  +0.08      233  |   +0.22 1348 |   -0.14 1737 |   -5.20 1878 |  Saint Joseph's
1529  Kyndal Graham             =  +0.08      161  |   +0.18 1378 |   -0.10 1695 |   -0.13 1507 |  North Texas
1530  Mya Moore                 =  +0.08      123  |   -0.68 2193 |   +0.76  841 |   +3.38 1214 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Kate Holmquist            =  +0.07       99  |   -0.37 1893 |   +0.45 1127 |   -3.36 1741 |  Montana
1532  Kylee Hunt                =  +0.07      253  |   -1.08 2500 |   +1.15  561 |   -4.28 1822 |  ULM
1533  Julianna Almeida          =  +0.06      312  |   +1.67  431 |   -1.61 2902 |   -5.12 1871 |  Navy
1534  Inés Sotelo Míguez        =  +0.06      391  |   -0.20 1722 |   +0.26 1309 |   -5.51 1910 |  Stanford
1535  Riana Callihan            =  +0.06       93  |   -0.12 1648 |   +0.18 1409 |   -8.37 2145 |  Troy
1536  Taja Bennett              =  +0.06      108  |   +0.05 1484 |   +0.00 1605 |   -2.33 1661 |  SFA
1537  Jorah Eppley              =  +0.06      274  |   +0.55 1085 |   -0.50 2110 |  -12.61 2416 |  Stetson
1538  Jestiny Dixon             =  +0.06      195  |   -1.43 2740 |   +1.48  397 |  -26.73 2991 |  Southern U.
1539  Kassidy Thompson          =  +0.06      210  |   -0.25 1773 |   +0.31 1264 |   +5.10 1060 |  New Hampshire
1540  Madison Roman             =  +0.05      305  |   +0.04 1496 |   +0.01 1590 |   +3.26 1223 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Eanae Dagons              =  +0.05      279  |   -0.50 2028 |   +0.56 1016 |   -1.03 1564 |  Indiana St.
1542  Desireck Nieves           =  +0.05      300  |   -0.42 1946 |   +0.47 1100 |  -12.82 2428 |  Stetson
1543  Madison Lepley            =  +0.05      136  |   -0.32 1848 |   +0.37 1198 |   -3.46 1752 |  Purdue Fort Wayne
1544  Amani Williams            =  +0.05       92  |   -0.02 1560 |   +0.07 1534 |   -6.74 2004 |  ULM
1545  Talasia Thomas            =  +0.05      165  |   -0.10 1632 |   +0.15 1434 |   -8.84 2181 |  Kansas City
1546  Da'Brya Clark             =  +0.04      196  |   -0.21 1740 |   +0.26 1308 |   -1.34 1581 |  Charlotte
1547  Janae Kent                =  +0.04      313  |   +0.27 1311 |   -0.23 1836 |   +5.06 1069 |  Texas A&M
1548  Aubrie Kierscht           =  +0.04      174  |   -0.37 1891 |   +0.42 1152 |   +2.21 1299 |  USC Upstate
1549  Kat Righeimer             =  +0.04      150  |   +2.36  224 |   -2.31 3078 |   +1.83 1328 |  Northwestern
1550  Jala Wilson               =  +0.04      206  |   -0.74 2248 |   +0.78  819 |   +4.07 1162 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Chloe Vasquez             =  +0.04      348  |   -0.09 1620 |   +0.13 1451 |   -0.04 1500 |  Iona
1552  Jordan Barnes             =  +0.04      104  |   +0.44 1174 |   -0.40 2036 |   -1.06 1566 |  Rider
1553  Camiah Muldrow            =  +0.04       96  |   +0.65 1003 |   -0.61 2218 |   -0.82 1547 |  App State
1554  Brecken Snotherly         =  +0.04      394  |   +0.30 1282 |   -0.26 1878 |   +3.90 1176 |  High Point
1555  Eleecia Carter            =  +0.04      188  |   +0.14 1416 |   -0.10 1696 |   -0.46 1529 |  UAB
1556  Miriam Diala              =  +0.04      108  |   +1.42  536 |   -1.38 2782 |   -1.86 1626 |  Toledo
1557  Summah Hanson             =  +0.04      184  |   -0.91 2374 |   +0.95  687 |   +3.99 1167 |  UC Irvine
1558  Carletta Bennett          =  +0.03      316  |   +0.38 1219 |   -0.35 1984 |   -1.18 1573 |  Binghamton
1559  Reagan Jackson            =  +0.03      195  |   -0.44 1967 |   +0.48 1091 |   +4.86 1083 |  Cincinnati
1560  Savannah Scott            =  +0.03      104  |   +0.27 1309 |   -0.24 1858 |   +5.41 1037 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Justine Mouyokolo         =  +0.03      130  |   +0.28 1304 |   -0.25 1864 |   +5.06 1067 |  New Mexico St.
1562  Jaidyn Harper             =  +0.03      103  |   -0.59 2115 |   +0.61  954 |   +0.97 1402 |  ETSU
1563  Izzy Pugh                 =  +0.02      250  |   +0.65 1000 |   -0.63 2233 |   -4.51 1835 |  Milwaukee
1564  Sydney Huber              =  +0.02      259  |   +1.94  336 |   -1.92 2992 |   +6.55  951 |  Murray St.
1565  Hayven Smith              =  +0.02      205  |   +0.91  810 |   -0.89 2455 |   -0.77 1541 |  Western Ky.
1566  Denza Allen               =  +0.02      235  |   +0.23 1345 |   -0.21 1820 |   -7.44 2060 |  Valparaiso
1567  Kayla Cleaveland          =  +0.01      319  |   -0.38 1900 |   +0.39 1179 |   +1.11 1391 |  Ga. Southern
1568  Cortney Howell            =  +0.01      132  |   -0.70 2212 |   +0.71  884 |   -3.36 1743 |  Manhattan
1569  Maeva GAUFFRENET          =  +0.01      157  |   -0.28 1799 |   +0.28 1284 |   +1.49 1356 |  Idaho St.
1570  Emma Pique                =  +0.01       99  |   -0.95 2404 |   +0.96  679 |  +15.81  488 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Opal Bird                 =  +0.01      303  |   -0.18 1698 |   +0.18 1400 |   +3.59 1199 |  Wake Forest
1572  Jasmine Nivar             =  +0.01      172  |   -0.34 1863 |   +0.34 1230 |   +9.05  779 |  Florida St.
1573  Jaety Mandaquit           =  +0.00      153  |   -0.25 1769 |   +0.25 1320 |   +3.70 1188 |  Sacramento St.
1574  Rosa Smith                =  +0.00      211  |   -0.56 2086 |   +0.57 1000 |   +3.61 1196 |  UC San Diego
1575  Kyra Perkins              =  -0.00      196  |   +0.21 1357 |   -0.21 1818 |   +2.86 1259 |  Ga. Southern
1576  Quinn Eubank              =  -0.01      321  |   -0.15 1667 |   +0.14 1442 |   -6.91 2014 |  Belmont
1577  Haven Joseph              =  -0.01      185  |   -0.62 2140 |   +0.61  961 |  -13.71 2473 |  Oral Roberts
1578  CJ Wilson                 =  -0.01      305  |   -0.40 1925 |   +0.39 1180 |   -8.98 2192 |  South Alabama
1579  Ave Odegard               =  -0.01      142  |   +0.34 1256 |   -0.35 1986 |  -10.23 2267 |  Saint Mary's (CA)
1580  Frances Ulysse            =  -0.02      205  |   +1.24  628 |   -1.25 2718 |   -1.75 1617 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Yirsy Quéliz              =  -0.02      271  |   -0.65 2166 |   +0.63  943 |   -0.77 1542 |  Northeastern
1582  Evelyn Shane              =  -0.02      222  |   +1.05  726 |   -1.07 2593 |   +2.50 1281 |  Saint Louis
1583  Wilma Tuomi               =  -0.02      259  |   -0.20 1728 |   +0.18 1399 |   +0.74 1424 |  Iona
1584  Beautiful Waheed          =  -0.02      209  |   -0.75 2253 |   +0.73  860 |   +7.95  856 |  Arkansas
1585  Silvia Gonzalez           =  -0.02      270  |   +0.89  824 |   -0.92 2472 |   +0.71 1427 |  Cleveland St.
1586  Sydney White              =  -0.03      228  |   -0.12 1645 |   +0.08 1523 |   +2.62 1273 |  Weber St.
1587  Abby Jegede               =  -0.03      191  |   -1.16 2567 |   +1.13  565 |   -2.47 1673 |  Col. of Charleston
1588  Chloe Oliver              =  -0.03      304  |   +0.97  777 |   -1.00 2549 |   -0.32 1517 |  Cleveland St.
1589  Helen Holley              =  -0.03      166  |   -0.04 1575 |   +0.01 1601 |   -7.41 2056 |  Ball St.
1590  Antil Snoddy              =  -0.04      127  |   -0.27 1790 |   +0.23 1353 |   +4.78 1094 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Maja Rohkohl              =  -0.04      142  |   +0.07 1471 |   -0.11 1704 |   +7.35  892 |  Duquesne
1592  Zoe Shanahan              =  -0.04      112  |   -0.16 1679 |   +0.12 1480 |   +0.54 1448 |  Pepperdine
1593  Ciniya Moore              =  -0.04      249  |   +0.75  927 |   -0.79 2370 |   +3.53 1202 |  Yale
1594  Mary Carden               =  -0.04       92  |   -0.03 1570 |   -0.01 1612 |   +1.67 1344 |  Cincinnati
1595  Yahmani McKayle           =  -0.04      311  |   -0.16 1680 |   +0.12 1482 |   -2.83 1699 |  Massachusetts
1596  Mason Quinn               =  -0.04      290  |   +1.03  743 |   -1.07 2592 |   +0.55 1446 |  Boise St.
1597  Holland Harris            =  -0.05      140  |   -0.53 2051 |   +0.48 1088 |  +10.49  698 |  Clemson
1598  Kaylee Yarbrough          =  -0.05      250  |   -0.37 1898 |   +0.33 1246 |   -9.01 2195 |  Samford
1599  Logan Luebbers Palmer     =  -0.05      193  |   +0.13 1426 |   -0.18 1774 |   -5.43 1900 |  Radford
1600  Idaysia Mercer            =  -0.05      139  |   -0.14 1660 |   +0.09 1516 |   -3.66 1766 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Josie Gilvin              =  -0.05      262  |   -0.11 1644 |   +0.06 1548 |   -1.58 1606 |  Western Ky.
1602  Nyla McFadden             =  -0.06      190  |   -0.06 1588 |   -0.00 1609 |   +7.26  895 |  UCF
1603  Celena Grant              =  -0.06      201  |   +0.54 1100 |   -0.60 2209 |   -8.83 2180 |  Canisius
1604  Maria Messling            =  -0.06      188  |   +0.13 1427 |   -0.19 1793 |   -1.82 1622 |  Western Ill.
1605  Sarah Taub                =  -0.07       92  |   -0.80 2299 |   +0.74  854 |  -10.10 2260 |  McNeese
1606  Aidan Langley             =  -0.07      226  |   -0.20 1727 |   +0.13 1449 |   -3.40 1747 |  Loyola Maryland
1607  Elyse Mitchell            =  -0.07      186  |   -0.38 1905 |   +0.31 1259 |  -11.36 2342 |  CSU Bakersfield
1608  Caia Rose                 =  -0.07      184  |   -0.32 1851 |   +0.25 1317 |  +10.95  671 |  Wisconsin
1609  Stacy Chovino             =  -0.07      255  |   -0.29 1819 |   +0.22 1363 |   +4.71 1098 |  New Mexico St.
1610  Caylee Simpson            =  -0.07      153  |   -0.65 2172 |   +0.58  989 |  -10.40 2274 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Rezia Castillo            =  -0.07      263  |   -0.36 1878 |   +0.28 1288 |   -5.47 1905 |  East Texas A&M
1612  Anja Ekstrom              =  -0.08      162  |   +1.03  747 |   -1.10 2624 |   -9.12 2202 |  McNeese
1613  Mia Hammonds              =  -0.08      239  |   -0.45 1973 |   +0.37 1205 |   -4.99 1866 |  UTSA
1614  Francesca Schiro          =  -0.08      363  |   +0.12 1432 |   -0.20 1803 |   +0.20 1477 |  Siena
1615  Karma Wynn                =  -0.08      181  |   -0.33 1853 |   +0.25 1331 |  -12.19 2392 |  Northwestern St.
1616  Gabby Wilke               =  -0.08      170  |   -0.48 2008 |   +0.40 1172 |   -5.60 1913 |  Loyola Chicago
1617  Brenna Burk               =  -0.08      251  |   -0.53 2056 |   +0.45 1124 |   -9.45 2221 |  Little Rock
1618  Gabby Reynolds            =  -0.08      298  |   +0.37 1231 |   -0.45 2078 |   +3.24 1227 |  George Washington
1619  N'na Konate               =  -0.08      148  |   -0.06 1592 |   -0.02 1629 |   +3.18 1233 |  George Washington
1620  Brianna Byars             =  -0.09      424  |   +0.80  894 |   -0.89 2449 |   +3.20 1231 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Damara Allen              =  -0.09      199  |   -0.50 2032 |   +0.41 1153 |   -4.27 1821 |  UTSA
1622  Amina Gray                =  -0.09      375  |   -0.60 2126 |   +0.51 1058 |   -1.10 1570 |  Arkansas St.
1623  Sophia Loden              =  -0.09      223  |   +0.58 1063 |   -0.67 2264 |  -11.68 2361 |  Southern Ind.
1624  Layla Gold                =  -0.09      195  |   -0.45 1979 |   +0.36 1216 |   -8.80 2178 |  Oakland
1625  Jada Kennedy              =  -0.10      127  |   +1.04  736 |   -1.14 2661 |   +6.29  971 |  Portland
1626  Kirstine Munk             =  -0.10      195  |   -0.54 2065 |   +0.44 1131 |  -12.51 2404 |  Portland St.
1627  Toni Smith                =  -0.10       95  |   +0.57 1072 |   -0.67 2265 |   -5.94 1940 |  American
1628  Cambree Blackham          =  -0.10      297  |   -0.98 2431 |   +0.88  739 |   -3.69 1771 |  Utah Valley
1629  Anna Habra                =  -0.10      289  |   -0.88 2355 |   +0.78  826 |   -9.31 2215 |  Eastern Mich.
1630  Naia Tanuvasa             =  -0.11      211  |   -0.36 1882 |   +0.25 1313 |   -1.86 1625 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Emma Najjuma              =  -0.11      146  |   -0.05 1587 |   -0.05 1651 |   +2.69 1270 |  Santa Clara
1632  Madilyn Dogs              =  -0.11      271  |   -1.13 2531 |   +1.02  637 |   +3.39 1213 |  NJIT
1633  Avery Watkins             =  -0.11       87  |   -0.54 2060 |   +0.43 1140 |  +10.18  716 |  Pittsburgh
1634  Paula Lopez               =  -0.11      432  |   +0.10 1450 |   -0.21 1824 |   -1.32 1579 |  Detroit Mercy
1635  Elizabeth Gentry          =  -0.11      259  |   -1.69 2870 |   +1.58  360 |   -2.28 1656 |  Utah Valley
1636  Morgan Borgstadt          =  -0.11      228  |   -1.82 2932 |   +1.71  301 |   -6.11 1954 |  UIW
1637  Lexi Carlsen              =  -0.11      214  |   +1.03  741 |   -1.15 2664 |   -5.71 1925 |  Drake
1638  Isabel Joao               =  -0.12      288  |   -0.96 2415 |   +0.85  765 |   +0.79 1418 |  UTEP
1639  Peyton Hill               =  -0.12      346  |   +0.76  924 |   -0.88 2446 |  -10.67 2296 |  Eastern Mich.
1640  Kamryn Mafua              =  -0.12       87  |   +0.59 1050 |   -0.71 2301 |   +5.49 1032 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Mary Copple               =  -0.12      109  |   -1.31 2680 |   +1.19  540 |   -7.40 2055 |  Canisius
1642  Miya Giles-Jones          =  -0.12      156  |   +0.00 1543 |   -0.12 1713 |  -10.03 2255 |  Florida A&M
1643  Jada Williams             =  -0.12      193  |   +0.29 1291 |   -0.41 2044 |   -7.90 2098 |  Milwaukee
1644  Liz Freihofer             =  -0.12      356  |   -0.44 1966 |   +0.32 1254 |   +0.39 1467 |  Eastern Ky.
1645  Valencia Fontenelle-Posso =  -0.13      251  |   -0.27 1789 |   +0.14 1441 |  -13.57 2468 |  McNeese
1646  Mary Gibbons              =  -0.13      278  |   -0.23 1753 |   +0.10 1496 |   -6.40 1978 |  Navy
1647  Olivia McGhee             =  -0.13      173  |   -0.27 1791 |   +0.14 1445 |   +6.31  968 |  Virginia
1648  Aubree Hupp               =  -0.13      244  |   +0.03 1516 |   -0.16 1753 |   -7.66 2077 |  Canisius
1649  Caroline Lyles            =  -0.13      219  |   -0.51 2033 |   +0.37 1203 |   -6.28 1970 |  Tarleton St.
1650  Ny'Keria Flowers          =  -0.14      133  |   +0.28 1298 |   -0.42 2052 |   -7.57 2071 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Savannah White            =  -0.14      281  |   -0.31 1835 |   +0.18 1410 |  -13.75 2476 |  Penn St.
1652  Shelcie LeBlanc           =  -0.14      139  |   -0.19 1714 |   +0.05 1553 |   +0.06 1490 |  Nicholls
1653  Myriam Traore             =  -0.14      238  |   -0.53 2055 |   +0.39 1175 |   -0.23 1513 |  Robert Morris
1654  Emma Hart                 =  -0.14      173  |   -0.80 2297 |   +0.66  922 |  -13.83 2482 |  Denver
1655  Nia Chima                 =  -0.14      240  |   -0.75 2254 |   +0.61  966 |   +3.07 1239 |  UMass Lowell
1656  Katlin Kangur             =  -0.14       93  |   +0.42 1188 |   -0.56 2178 |   +5.60 1026 |  Idaho
1657  Nicole Steiner            =  -0.14      174  |   +0.17 1385 |   -0.31 1942 |   +4.97 1075 |  UC Santa Barbara
1658  Carol Silva               =  -0.15      256  |   +0.11 1449 |   -0.25 1869 |   -2.56 1677 |  Bowling Green
1659  Angel Jones               =  -0.15      279  |   -1.50 2789 |   +1.35  452 |   -2.19 1650 |  Hofstra
1660  Carsyn Swaney             =  -0.15      170  |   -0.17 1696 |   +0.02 1578 |   -3.45 1751 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Claire Sheppard           =  -0.15      176  |   -0.14 1664 |   -0.01 1617 |   -4.72 1847 |  South Dakota St.
1662  Alena Fusetti             =  -0.16      200  |   -0.24 1765 |   +0.09 1511 |   -2.94 1708 |  Mercyhurst
1663  Kayla Washington          =  -0.16      107  |   +0.84  868 |   -1.00 2543 |   -6.98 2022 |  Longwood
1664  Deja Evans                =  -0.16      241  |   +0.13 1422 |   -0.29 1917 |   -5.86 1934 |  Saint Joseph's
1665  Kimora Jenkins            =  -0.16      105  |   +0.16 1401 |   -0.32 1945 |   -2.91 1706 |  Mercer
1666  Mar'Cyah Willis           =  -0.16       89  |   +0.06 1476 |   -0.22 1833 |  -10.50 2282 |  Sam Houston
1667  Nevaeh Scott              =  -0.16      244  |   -0.09 1621 |   -0.07 1664 |   -3.89 1792 |  ULM
1668  Audrey Shindelar          =  -0.16      222  |   +0.43 1179 |   -0.59 2202 |   -4.85 1857 |  South Dakota St.
1669  Georgia Simonsen          =  -0.16      224  |   -0.58 2103 |   +0.41 1156 |   -5.47 1904 |  Radford
1670  Khadee Hession            =  -0.16      231  |   -0.12 1651 |   -0.04 1641 |  +14.04  546 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Meghan Gentile            =  -0.17      264  |   +0.44 1171 |   -0.61 2216 |   +0.66 1435 |  West Ga.
1672  Oralye Kiefer             =  -0.17      240  |   -0.09 1623 |   -0.07 1667 |   -6.69 1999 |  Sacred Heart
1673  Felicia Jacobs            =  -0.17      182  |   -1.42 2735 |   +1.25  507 |   -2.41 1670 |  Hofstra
1674  Courtney Smith            =  -0.17      175  |   +0.12 1436 |   -0.29 1914 |   -9.24 2212 |  Morehead St.
1675  Aliya McIver              =  -0.17      269  |   -0.74 2242 |   +0.57 1001 |   -3.51 1756 |  Rider
1676  Alexis Eberz              =  -0.18      211  |   +0.85  862 |   -1.02 2565 |   -1.72 1616 |  Villanova
1677  Myah Hazelton             =  -0.18      145  |   -1.10 2509 |   +0.92  711 |  +11.47  644 |  Rice
1678  Crystal Hardy             =  -0.18      112  |   -0.98 2427 |   +0.80  809 |   -7.81 2089 |  N.C. A&T
1679  Kobi Barnes               =  -0.18      214  |   +1.30  592 |   -1.48 2841 |   +0.93 1406 |  West Ga.
1680  Maya Thompson             =  -0.18      132  |   +1.79  389 |   -1.98 3012 |   -6.27 1968 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Dahni Suggs               =  -0.19       89  |   -0.43 1960 |   +0.24 1335 |   -8.65 2163 |  Norfolk St.
1682  Kayte-Madison Bjornstad   =  -0.19      239  |   +0.21 1354 |   -0.40 2035 |   -8.95 2189 |  Samford
1683  Tiani Ellison             =  -0.19      141  |   -0.16 1685 |   -0.02 1626 |   -5.49 1908 |  Central Ark.
1684  Jenna Villa               =  -0.19      321  |   +0.28 1294 |   -0.47 2093 |   +0.05 1492 |  Oregon St.
1685  Kennedy Hall              =  -0.19       98  |   -0.38 1903 |   +0.18 1397 |   -7.12 2031 |  Hampton
1686  Anja Djukic               =  -0.19      204  |   -0.50 2024 |   +0.30 1269 |   -2.51 1675 |  Coastal Carolina
1687  Precious Omoshola         =  -0.20      184  |   -0.03 1565 |   -0.17 1764 |   +2.96 1247 |  Fordham
1688  Georgi Buzzetti           =  -0.20      101  |   +0.01 1537 |   -0.20 1804 |   -3.99 1797 |  North Florida
1689  Xai Whitfield             =  -0.20      239  |   -0.27 1794 |   +0.08 1530 |   -1.61 1610 |  Middle Tenn.
1690  Princess Moody            =  -0.20      349  |   -1.81 2927 |   +1.61  343 |   -5.05 1868 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Karis Finley              =  -0.20      178  |   -0.49 2016 |   +0.29 1280 |   -3.36 1740 |  Drake
1692  Eva Bradshaw              =  -0.20      108  |   +0.25 1330 |   -0.45 2080 |   -7.15 2033 |  Stetson
1693  Daria Shishkina           =  -0.20      293  |   -0.32 1841 |   +0.11 1483 |   +0.96 1404 |  UAlbany
1694  Angelina Nice             =  -0.21      274  |   -1.13 2533 |   +0.93  705 |   -5.89 1937 |  Radford
1695  Maayan Cohen              =  -0.21      221  |   +0.02 1526 |   -0.22 1832 |   +2.92 1249 |  Middle Tenn.
1696  Caitlin Frost             =  -0.21      191  |   -0.08 1616 |   -0.12 1719 |   +1.86 1323 |  Stony Brook
1697  Makayla Johnson           =  -0.21      248  |   -1.16 2566 |   +0.96  680 |   +1.29 1374 |  George Mason
1698  Katka Sediva              =  -0.21       97  |   -0.41 1941 |   +0.20 1377 |   +8.54  813 |  Purdue
1699  Charia Smith              =  -0.21      358  |   +0.90  819 |   -1.11 2636 |   -0.52 1532 |  Bradley
1700  Gianna Angiolet           =  -0.21      221  |   +0.13 1428 |   -0.34 1975 |  -14.33 2506 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Marya Hudgins             =  -0.22      114  |   -0.28 1803 |   +0.07 1544 |  +12.57  595 |  West Virginia
1702  Kiaya Davis               =  -0.22      156  |   +0.63 1011 |   -0.85 2426 |  -10.98 2311 |  Campbell
1703  Keelie O'Hollaren         =  -0.22      326  |   -0.06 1591 |   -0.16 1754 |   +1.65 1345 |  Air Force
1704  Sophia Mindermann         =  -0.22      261  |   -0.14 1661 |   -0.08 1679 |   -8.15 2124 |  Pacific
1705  Emma Zuniga               =  -0.22      232  |   +0.87  842 |   -1.09 2613 |  -11.89 2371 |  Portland St.
1706  Braxcynn Baker            =  -0.22      318  |   -0.68 2192 |   +0.46 1119 |   +4.42 1123 |  Southern Ill.
1707  Norah Clark               =  -0.22      287  |   -0.56 2077 |   +0.33 1242 |  -10.47 2280 |  Wyoming
1708  Lanelle Wright            =  -0.23      188  |   -0.04 1577 |   -0.18 1782 |   +1.05 1396 |  Grand Canyon
1709  Madyson Elliott           =  -0.23      148  |   -0.07 1607 |   -0.16 1756 |   -7.59 2074 |  Kennesaw St.
1710  Amaya Redd                =  -0.23      218  |   -1.28 2662 |   +1.05  620 |   -1.47 1591 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Savannah McGowan          =  -0.23      123  |   -0.18 1702 |   -0.06 1657 |   -1.50 1596 |  St. Thomas (MN)
1712  Tamar Bargal              =  -0.24      105  |   -0.32 1852 |   +0.09 1509 |   -5.27 1890 |  San Jose St.
1713  Kate Schat                =  -0.24      181  |   +0.61 1035 |   -0.84 2417 |   +2.88 1257 |  Santa Clara
1714  Emily Bratton             =  -0.24      214  |   +0.49 1141 |   -0.73 2309 |   -0.26 1515 |  Marshall
1715  Paris Lauro               =  -0.24      131  |   +0.54 1101 |   -0.78 2360 |   +1.22 1379 |  Weber St.
1716  Klarissa Goode            =  -0.24      135  |   +0.75  930 |   -0.99 2540 |   -3.35 1739 |  Binghamton
1717  Samantha Serrano          =  -0.25      158  |   -0.78 2276 |   +0.54 1032 |   -8.70 2168 |  East Texas A&M
1718  Alana Rouser              =  -0.25      150  |   -0.01 1549 |   -0.24 1848 |   -3.17 1728 |  Charlotte
1719  Eva Wilkerson             =  -0.25      202  |   -1.25 2633 |   +1.00  654 |   -4.55 1837 |  Towson
1720  Averi Aaron               =  -0.25      287  |   -0.02 1562 |   -0.22 1834 |   +6.82  927 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Briana Rivera             =  -0.25      292  |   -0.46 1991 |   +0.22 1369 |   -8.89 2184 |  Samford
1722  ZaRihanna Rudolph         =  -0.25      184  |   +0.49 1139 |   -0.74 2323 |   -4.80 1851 |  Jacksonville
1723  Rita Nazario              =  -0.25      197  |   +0.01 1535 |   -0.26 1882 |   -5.07 1869 |  CSUN
1724  Peyton White              =  -0.25       99  |   -0.69 2208 |   +0.44 1129 |   -5.50 1909 |  Towson
1725  Kyraha Parnell            =  -0.25      125  |   +0.13 1420 |   -0.39 2023 |   +7.06  907 |  Furman
1726  Janna Vogelaar            =  -0.25      245  |   -0.07 1605 |   -0.18 1784 |   -3.91 1794 |  Col. of Charleston
1727  Emma Deste                =  -0.25      113  |   -0.79 2285 |   +0.54 1033 |  -15.26 2564 |  North Ala.
1728  Saniya Jackson            =  -0.26      256  |   +1.12  694 |   -1.38 2781 |   -9.48 2225 |  Troy
1729  Destini Craig             =  -0.26      279  |   +0.97  768 |   -1.24 2711 |   -3.77 1780 |  IU Indy
1730  Audrey Annee              =  -0.26      108  |   -0.47 2000 |   +0.21 1372 |   +0.69 1431 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Markayla Holland          =  -0.27      307  |   -0.85 2330 |   +0.59  984 |   +0.63 1437 |  Ga. Southern
1732  Alayna Kraus              =  -0.27      188  |   -0.06 1597 |   -0.21 1810 |   +0.91 1408 |  San Diego St.
1733  Jovana Jevtovic           =  -0.27      119  |   +0.16 1395 |   -0.43 2062 |  +11.09  664 |  California
1734  Allyson Ferguson          =  -0.27      161  |   -0.96 2411 |   +0.69  902 |   -3.05 1716 |  Arkansas St.
1735  Tina Njike                =  -0.27      262  |   -0.45 1980 |   +0.18 1405 |   +2.37 1290 |  Penn
1736  Bailey Hape               =  -0.27      125  |   -0.98 2432 |   +0.71  886 |  -11.57 2358 |  Samford
1737  Addison Rhodes            =  -0.28      189  |   -0.65 2171 |   +0.37 1202 |   +2.98 1245 |  Fairfield
1738  Alaina Dadzie             =  -0.28      106  |   +0.96  782 |   -1.24 2712 |   -0.36 1520 |  Bucknell
1739  Maya Woodson              =  -0.28      159  |   -0.78 2275 |   +0.50 1063 |   -7.59 2073 |  Hampton
1740  Sam Wills                 =  -0.28      110  |   +0.05 1489 |   -0.33 1963 |   -4.68 1845 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Ella Wickstrom            =  -0.28      225  |   +0.03 1514 |   -0.31 1933 |   -6.21 1959 |  Buffalo
1742  Kiarra McElrath           =  -0.28      243  |   -1.64 2842 |   +1.36  448 |   -6.66 1997 |  Hampton
1743  Jayla McClinton           =  -0.29      174  |   +0.58 1060 |   -0.87 2439 |   -8.27 2135 |  SIUE
1744  Norah Gessert             =  -0.29      183  |   -0.48 2014 |   +0.20 1384 |   +0.10 1489 |  Creighton
1745  Maiesha Washington        =  -0.29      205  |   -1.21 2605 |   +0.92  707 |   +0.58 1441 |  Missouri St.
1746  Jorynn Ross               =  -0.29      137  |   +0.04 1503 |   -0.33 1962 |   +5.06 1068 |  Houston
1747  Ava Locklear              =  -0.29      328  |   -1.14 2537 |   +0.84  770 |   +3.78 1182 |  NJIT
1748  E'Zaria Adams             =  -0.29      185  |   +1.62  447 |   -1.91 2989 |   -5.03 1867 |  IU Indy
1749  Leah West                 =  -0.29       92  |   +0.63 1014 |   -0.92 2479 |  -10.47 2279 |  Belmont
1750  Tatum Boettjer            =  -0.29       97  |   +0.02 1521 |   -0.32 1943 |   -2.15 1647 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Mia Galbraith             =  -0.29      181  |   +0.01 1531 |   -0.31 1927 |   -9.13 2204 |  Northern Colo.
1752  Mallory McQuietor         =  -0.30      239  |   +0.03 1510 |   -0.33 1959 |  -11.16 2326 |  Denver
1753  Rita Gomes                =  -0.30      116  |   +0.66  990 |   -0.96 2508 |   -7.56 2070 |  Milwaukee
1754  Olivia Fleming            =  -0.30      271  |   -0.57 2092 |   +0.27 1300 |   -5.70 1924 |  Lehigh
1755  Kendal Brueggen           =  -0.30      176  |   -0.28 1806 |   -0.02 1621 |   +1.73 1340 |  Missouri St.
1756  Ariana Williams           =  -0.30       95  |   -0.06 1595 |   -0.24 1857 |   -7.96 2104 |  IU Indy
1757  Alexis Hess               =  -0.30      163  |   -0.86 2337 |   +0.55 1018 |   +3.55 1201 |  Sacramento St.
1758  Abbie Boutilier           =  -0.30      211  |   -1.83 2939 |   +1.53  373 |  -15.04 2553 |  Eastern Ill.
1759  Celaine Ricco             =  -0.30      115  |   -0.82 2308 |   +0.52 1048 |  +11.11  661 |  Syracuse
1760  Morgan Sieper             =  -0.31      292  |   -0.08 1614 |   -0.22 1831 |   -5.80 1930 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Emerie Bohanon            =  -0.31       96  |   -0.05 1586 |   -0.25 1873 |   -2.26 1655 |  Central Ark.
1762  Peyton Jones              =  -0.31      231  |   +0.04 1501 |   -0.35 1983 |   +8.17  837 |  Utah
1763  Madison Hurta             =  -0.31       87  |   +1.00  758 |   -1.31 2750 |  -10.55 2287 |  Houston Christian
1764  Emani Bennett             =  -0.31      375  |   +1.14  685 |   -1.45 2822 |  -11.30 2337 |  Kansas City
1765  Aliyah Duval              =  -0.31      160  |   +0.02 1522 |   -0.33 1968 |  -16.45 2625 |  Oral Roberts
1766  Brianna Hill              =  -0.31      153  |   -0.90 2368 |   +0.59  982 |  -22.25 2859 |  Chicago St.
1767  Laura Hauge               =  -0.32      187  |   -0.23 1754 |   -0.09 1685 |   +0.69 1432 |  St. Thomas (MN)
1768  Emilia Coleman            =  -0.32      232  |   -0.65 2173 |   +0.33 1243 |   -7.82 2092 |  La Salle
1769  Lydia Cajuste             =  -0.32      160  |   -0.12 1650 |   -0.20 1806 |   -7.29 2048 |  SFA
1770  Claudia Xaudaro           =  -0.33       87  |   +0.37 1227 |   -0.70 2295 |   -1.40 1584 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Drew Jordon               =  -0.33      144  |   -1.39 2719 |   +1.06  614 |   -7.18 2035 |  New Mexico
1772  Trinity Massenberg        =  -0.33      190  |   -0.01 1548 |   -0.32 1954 |   +0.05 1493 |  George Mason
1773  Sophie Nascimento         =  -0.33      272  |   -0.34 1869 |   +0.01 1596 |   -8.45 2150 |  Sacred Heart
1774  Rylee Bess                =  -0.33      301  |   -1.41 2725 |   +1.07  606 |   +2.59 1277 |  High Point
1775  Audreonia Benson          =  -0.33      199  |   -1.10 2508 |   +0.76  838 |   -3.07 1718 |  Arkansas St.
1776  Zuri Ransom               =  -0.33      205  |   -0.94 2396 |   +0.61  968 |   -4.73 1849 |  Western Mich.
1777  Halle Dolliver            =  -0.33      296  |   +0.69  968 |   -1.03 2567 |   -7.32 2051 |  Omaha
1778  Hope Counts               =  -0.33      207  |   +0.34 1253 |   -0.68 2268 |  -10.41 2276 |  Lipscomb
1779  Olivia Medford            =  -0.33      203  |   -0.41 1943 |   +0.08 1527 |   -7.03 2024 |  Tarleton St.
1780  Lorena Awou               =  -0.34      116  |   +0.07 1474 |   -0.40 2041 |  +21.73  317 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Anna Bassett              =  -0.34      197  |   -0.66 2182 |   +0.32 1251 |   -1.32 1580 |  UC Davis
1782  Morgan Matthews           =  -0.34      243  |   -0.58 2113 |   +0.24 1334 |   -1.48 1592 |  Northeastern
1783  JaKayla Thompson          =  -0.35      196  |   -1.51 2792 |   +1.16  557 |   -7.30 2049 |  Liberty
1784  Lili Harrison             =  -0.35      117  |   -1.14 2535 |   +0.79  818 |   -3.03 1713 |  Wichita St.
1785  Sophie Sene               =  -0.35      165  |   -0.77 2267 |   +0.42 1142 |   +7.20  899 |  Colorado St.
1786  Emory Klatt               =  -0.35      218  |   +0.77  921 |   -1.12 2641 |  -11.49 2353 |  Kent St.
1787  Paige Engels              =  -0.35      156  |   -0.21 1730 |   -0.15 1740 |   -6.22 1960 |  Cornell
1788  Madison Austin            =  -0.35      134  |   +0.43 1178 |   -0.79 2364 |   +3.88 1178 |  Illinois St.
1789  Grace Carstensen          =  -0.36      122  |   -1.24 2631 |   +0.88  732 |   -8.03 2112 |  Fla. Atlantic
1790  Casey Vyverman            =  -0.36      172  |   -0.87 2349 |   +0.52 1051 |   -3.10 1721 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Keyarah Rainey            =  -0.36       88  |   +0.63 1012 |   -0.99 2538 |   -3.68 1769 |  Towson
1792  Malia Tharpe              =  -0.36      158  |   +0.78  910 |   -1.14 2663 |   -0.43 1527 |  FIU
1793  Micah O'Dell              =  -0.36      306  |   -1.49 2778 |   +1.13  566 |   +2.46 1284 |  Mercer
1794  Maria Sánchez Pitarch     =  -0.37      272  |   -0.38 1908 |   +0.02 1584 |   -8.66 2164 |  Canisius
1795  Olivia Vick               =  -0.37      106  |   +1.20  654 |   -1.56 2885 |  -12.05 2381 |  Merrimack
1796  Alyvia McCorkle           =  -0.37      275  |   +0.41 1193 |   -0.79 2365 |   +4.09 1159 |  Houston
1797  Cristina Osazuwa          =  -0.37      168  |   -0.29 1817 |   -0.08 1676 |   +6.99  914 |  Kansas St.
1798  Katarina Knezevic         =  -0.38      113  |   -0.17 1687 |   -0.21 1815 |   +6.56  950 |  VCU
1799  Denver Carlton            =  -0.38      174  |   -0.18 1704 |   -0.19 1797 |   +1.25 1376 |  William & Mary
1800  Mikayla Johnson           =  -0.38      127  |   +0.18 1381 |   -0.55 2166 |   +9.14  772 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Carla Ramirez             =  -0.39      339  |   -1.04 2468 |   +0.66  925 |   -6.83 2011 |  New Haven
1802  Jaida Mcdonald            =  -0.39      137  |   -1.06 2481 |   +0.67  916 |   -8.27 2134 |  Old Dominion
1803  Madison Fitzgibbon        =  -0.39      292  |   +0.39 1216 |   -0.77 2356 |   -5.76 1928 |  Milwaukee
1804  Joi Williams              =  -0.39      316  |   +0.35 1248 |   -0.74 2320 |   -3.15 1725 |  App State
1805  Milagros Morell           =  -0.39      176  |   +0.35 1249 |   -0.74 2325 |   -7.06 2026 |  Oakland
1806  Colleena Bryant           =  -0.40      166  |   +1.43  529 |   -1.82 2973 |   -3.61 1764 |  Detroit Mercy
1807  Charlotte Tuhy            =  -0.40      118  |   +0.00 1541 |   -0.40 2038 |   -5.57 1912 |  Stanford
1808  Fatima Ibrahim            =  -0.40      137  |   +0.07 1469 |   -0.47 2092 |   +4.79 1093 |  Dayton
1809  Fernanda Ovalle           =  -0.40      309  |   -0.18 1700 |   -0.22 1830 |  -10.61 2294 |  Eastern Mich.
1810  Mia Moore                 =  -0.40      192  |   -1.66 2854 |   +1.26  495 |   -8.17 2125 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Maxine Sutisna            =  -0.41      106  |   +0.18 1372 |   -0.59 2203 |   -3.73 1776 |  Cal St. Fullerton
1812  Tayla Barros              =  -0.41      197  |   -1.03 2458 |   +0.62  951 |   -8.35 2143 |  Troy
1813  Indya Davis               =  -0.41      247  |   -0.98 2426 |   +0.56 1005 |  -19.33 2743 |  Central Mich.
1814  Elizabeth Abiara          =  -0.41      172  |   +0.42 1192 |   -0.83 2402 |   +3.35 1218 |  Sacramento St.
1815  Laura Silva               =  -0.42      228  |   -1.22 2614 |   +0.81  797 |   -5.68 1920 |  Winthrop
1816  Cherish Haywood           =  -0.42      221  |   -0.69 2204 |   +0.27 1298 |   -4.86 1858 |  Radford
1817  Lamiracle Lebon           =  -0.42      169  |   -0.38 1902 |   -0.04 1639 |   -8.79 2175 |  Pacific
1818  D'Asia Thomas-Harris      =  -0.42      221  |   -0.24 1766 |   -0.18 1777 |   +8.78  797 |  Arkansas
1819  Vanessa Sepulveda         =  -0.42      149  |   -0.64 2156 |   +0.22 1367 |   -6.97 2019 |  Old Dominion
1820  Bailey Barnhard           =  -0.42      309  |   -0.19 1715 |   -0.23 1844 |   +0.58 1442 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Destinee Salgado          =  -0.43      119  |   +0.24 1335 |   -0.67 2262 |   -3.39 1746 |  Charlotte
1822  Hayden Hearst             =  -0.43      107  |   +0.65  997 |   -1.08 2601 |  +13.40  562 |  Texas St.
1823  Sanai Tyler               =  -0.43      115  |   -0.68 2195 |   +0.25 1322 |   +0.70 1430 |  Monmouth
1824  Aoibhe Gormley            =  -0.43      146  |   +0.06 1481 |   -0.49 2105 |   -4.20 1816 |  Boston U.
1825  Maya Chocano              =  -0.43      162  |   -0.65 2165 |   +0.22 1368 |   -2.25 1653 |  Arkansas St.
1826  Hildur Gunnsteinsdóttir   =  -0.43      230  |   -0.29 1821 |   -0.14 1732 |   -5.32 1894 |  Boston U.
1827  Ongolea Afu               =  -0.43      175  |   +0.60 1042 |   -1.03 2574 |   +0.49 1456 |  West Ga.
1828  Aniya Palmer              =  -0.43      127  |   -1.45 2749 |   +1.01  645 |   -9.45 2222 |  Alabama A&M
1829  Nora Arozena              =  -0.44      118  |   -0.94 2398 |   +0.51 1060 |   +1.84 1326 |  Boston College
1830  Maria Serrano             =  -0.44      185  |   -1.18 2578 |   +0.74  853 |  -19.62 2758 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  AISSATOU.KEITA            =  -0.44       87  |   -0.74 2239 |   +0.30 1271 |   +2.62 1275 |  New Mexico St.
1832  Kenleigh Woods            =  -0.44      310  |   -0.53 2050 |   +0.08 1518 |   -0.65 1534 |  Eastern Ky.
1833  Ofek Talker               =  -0.44      129  |   +0.17 1386 |   -0.61 2217 |   +5.64 1022 |  DePaul
1834  Anika Hyland              =  -0.44      128  |   -0.61 2133 |   +0.17 1416 |   -9.84 2240 |  SFA
1835  Cate Carlson              =  -0.44      237  |   -0.56 2087 |   +0.12 1473 |   -5.75 1927 |  Radford
1836  Kiyoko Proctor            =  -0.44      311  |   -0.81 2305 |   +0.37 1206 |   -7.10 2028 |  SIUE
1837  Kirsten Lewis-Williams    =  -0.45      310  |   -0.20 1720 |   -0.25 1870 |   -0.40 1526 |  Eastern Ky.
1838  Shakirah Edwards          =  -0.45      261  |   -1.18 2579 |   +0.73  863 |   -8.04 2113 |  Troy
1839  Amaya Williams            =  -0.45      128  |   +0.28 1305 |   -0.72 2307 |   +0.03 1494 |  UT Arlington
1840  Kodee Williams-Sefo       =  -0.45      148  |   -0.57 2101 |   +0.12 1464 |   +2.12 1313 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Shaena Brew               =  -0.46      323  |   +0.64 1006 |   -1.10 2618 |   -9.88 2243 |  Akron
1842  Kaleigh Thompson          =  -0.46      173  |   +0.06 1480 |   -0.52 2130 |   +7.96  855 |  Louisiana Tech
1843  Maeve McErlane            =  -0.46       97  |   -0.43 1962 |   -0.03 1630 |   +6.17  983 |  Colorado
1844  Emilie Brzoňová           =  -0.46      126  |   -0.31 1837 |   -0.15 1742 |   -1.53 1600 |  Virginia
1845  Claudia Fiel              =  -0.46      252  |   -0.83 2312 |   +0.37 1204 |   +1.39 1361 |  Iona
1846  Hannah Griffin            =  -0.46      280  |   +0.83  870 |   -1.29 2739 |   -6.71 2001 |  Holy Cross
1847  Jordyn Dyer               =  -0.46      247  |   -0.49 2021 |   +0.03 1573 |   -8.60 2159 |  Pacific
1848  Carolina Williams         =  -0.46      248  |   -0.58 2110 |   +0.12 1475 |   +4.03 1165 |  New Hampshire
1849  Maya Layton               =  -0.46      209  |   -1.63 2839 |   +1.17  552 |  -19.33 2744 |  Northern Ky.
1850  Denver Anderson           =  -0.46      223  |   -1.23 2620 |   +0.77  835 |   -3.58 1761 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Natalia Hall-Rosa         =  -0.47      100  |   +0.38 1218 |   -0.85 2424 |   +3.23 1228 |  Boston College
1852  Chloe Escanillas          =  -0.47      189  |   +0.20 1360 |   -0.67 2266 |   -4.68 1846 |  Marist
1853  Sienna Papanastasiou-Thom =  -0.47      258  |   +0.93  799 |   -1.39 2787 |   -0.47 1530 |  Vermont
1854  Tianna Knighton           =  -0.47      108  |   +0.34 1257 |   -0.81 2384 |  -24.12 2918 |  Northern Ariz.
1855  Taylor Rietveld           =  -0.48       99  |   -0.11 1637 |   -0.37 2004 |   -9.94 2248 |  North Texas
1856  Jessie Joaquim            =  -0.48      278  |   -0.89 2361 |   +0.41 1166 |   -7.96 2103 |  Akron
1857  Linda Amaning             =  -0.48      144  |   -0.55 2070 |   +0.07 1535 |   -6.11 1955 |  Central Ark.
1858  Myka Perry                =  -0.48      236  |   -0.36 1879 |   -0.12 1717 |   -8.75 2171 |  SFA
1859  Jordan Thomas             =  -0.48      145  |   -0.26 1783 |   -0.22 1826 |   +9.59  748 |  Georgia
1860  Laila Abdurraqib          =  -0.48      190  |   +0.49 1143 |   -0.97 2518 |   -7.66 2078 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Da’Nae Jefferson          =  -0.48       93  |   -0.38 1910 |   -0.10 1694 |   -9.07 2198 |  Northern Colo.
1862  Julia Karpell             =  -0.49      147  |   +0.05 1491 |   -0.54 2150 |   -4.86 1859 |  Rider
1863  Na'Kayjah Holman          =  -0.49      101  |   -0.14 1658 |   -0.35 1990 |  -10.27 2269 |  UT Martin
1864  Maria Mejia               =  -0.49      101  |   -0.51 2035 |   +0.02 1586 |  -12.95 2434 |  UC Riverside
1865  Alex Pirog                =  -0.49      158  |   -0.47 2003 |   -0.02 1623 |  -10.54 2286 |  Northern Colo.
1866  Olivia Stephens           =  -0.49      118  |   -0.16 1683 |   -0.33 1969 |   -3.78 1782 |  Utah Valley
1867  Mya Nicholson             =  -0.49      198  |   -0.99 2439 |   +0.50 1066 |  -15.57 2578 |  UNI
1868  Vivian Onugha             =  -0.49      175  |   -0.62 2139 |   +0.13 1454 |   -7.11 2029 |  Fla. Atlantic
1869  Tyja Beans                =  -0.49      125  |   +0.32 1269 |   -0.81 2387 |   -7.74 2084 |  Col. of Charleston
1870  Camri Hobbs               =  -0.50      160  |   +0.40 1203 |   -0.90 2458 |   +5.43 1036 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Colleen Phiri             =  -0.50      253  |   -0.72 2227 |   +0.23 1358 |   -6.44 1982 |  Holy Cross
1872  Charish Thompson          =  -0.50      190  |   -0.57 2094 |   +0.07 1533 |   -3.40 1748 |  Charlotte
1873  Viktoria Ranisavljevic    =  -0.50      210  |   -0.37 1887 |   -0.13 1723 |   -4.49 1833 |  UAB
1874  Jacei Denley              =  -0.50      227  |   -0.63 2141 |   +0.12 1468 |   -7.88 2097 |  Lamar University
1875  Amy Kurkowski             =  -0.50      235  |   -0.75 2249 |   +0.24 1336 |   -6.95 2018 |  North Ala.
1876  Rosalie Esser             =  -0.50      115  |   -0.53 2054 |   +0.03 1577 |   +0.50 1455 |  San Diego
1877  Karsen Marshall           =  -0.51      205  |   -0.93 2391 |   +0.42 1141 |   -0.02 1499 |  Indiana St.
1878  Elyse MacDonough          =  -0.51      268  |   -0.84 2319 |   +0.33 1245 |   +1.12 1388 |  St. Bonaventure
1879  Helena Danielewicz        =  -0.51      198  |   +0.06 1478 |   -0.58 2192 |   +2.91 1251 |  Wake Forest
1880  Zeynep Ozel               =  -0.52      290  |   -0.44 1972 |   -0.07 1672 |   +1.69 1341 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Jada Graves               =  -0.52      141  |   -1.30 2673 |   +0.78  825 |  -11.44 2348 |  Lamar University
1882  Mia Gaines                =  -0.52      121  |   -0.73 2229 |   +0.21 1375 |   +0.53 1449 |  Southern Ill.
1883  Asa Wolfram               =  -0.52      147  |   -0.38 1906 |   -0.14 1736 |   +1.48 1357 |  Idaho St.
1884  SAMIAH.PUCKETT            =  -0.52      100  |   -0.40 1929 |   -0.12 1715 |  -10.68 2298 |  South Carolina St.
1885  Abigail Holtman           =  -0.52      281  |   -0.54 2062 |   +0.01 1589 |   +1.92 1321 |  Mercer
1886  Yaiza Paredes Diaz        =  -0.53      146  |   -0.78 2277 |   +0.26 1310 |   +4.50 1115 |  Southern Ill.
1887  Mylea Monahan             =  -0.53      307  |   -1.22 2610 |   +0.69  898 |   -5.47 1906 |  Drake
1888  Elle Blatchford           =  -0.53      187  |   +0.35 1242 |   -0.88 2447 |   -3.95 1796 |  North Florida
1889  Aina Grane Torres         =  -0.53      195  |   -1.09 2503 |   +0.56 1014 |   -6.59 1987 |  Boston U.
1890  Nalyce Dudley             =  -0.54      269  |   -1.38 2711 |   +0.85  767 |   -9.13 2203 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Janie Bachmann            =  -0.54      247  |   -0.69 2201 |   +0.15 1435 |   -7.34 2052 |  Holy Cross
1892  Alexica Murphy            =  -0.54      201  |   +0.42 1190 |   -0.96 2507 |   -9.61 2230 |  South Carolina St.
1893  Preslee Hartsock          =  -0.54      273  |   +0.29 1285 |   -0.83 2408 |  -13.30 2460 |  Oral Roberts
1894  Deena Holmes              =  -0.54       88  |   -0.10 1630 |   -0.44 2068 |  -22.79 2876 |  Southeastern La.
1895  Mya Wardle                =  -0.54      420  |   -1.21 2604 |   +0.67  915 |   -2.29 1657 |  Bradley
1896  Josie Agnew               =  -0.54      294  |   -1.13 2530 |   +0.59  983 |   +0.88 1411 |  California Baptist
1897  Chanel Ndi                =  -0.54      107  |   -0.21 1731 |   -0.34 1974 |   -7.98 2107 |  Col. of Charleston
1898  Sydney Mobley             =  -0.55      174  |   -0.19 1706 |   -0.36 1992 |  +14.13  545 |  Ohio St.
1899  Erin Sellers              =  -0.55      145  |   -0.15 1678 |   -0.39 2029 |   -4.82 1854 |  Seattle U
1900  Sarah Deng                =  -0.55      224  |   -1.02 2456 |   +0.48 1092 |   +1.01 1398 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Jada Leonard              =  -0.55      165  |   -0.57 2093 |   +0.02 1581 |   -5.81 1931 |  Youngstown St.
1902  Kendall Barnes            =  -0.55      129  |   -0.37 1885 |   -0.18 1787 |   -6.51 1986 |  Milwaukee
1903  Tessa Towers              =  -0.55      251  |   +0.51 1124 |   -1.06 2587 |   -7.12 2030 |  Ball St.
1904  Elizabeth Archer          =  -0.55      163  |   +0.53 1108 |   -1.08 2605 |   -9.87 2242 |  American
1905  Isabella Miljkovic        =  -0.56       94  |   -0.46 1986 |   -0.10 1690 |   -6.23 1963 |  Western Mich.
1906  Britiya Curtis            =  -0.56      296  |   -0.64 2160 |   +0.08 1519 |   -2.77 1692 |  Nicholls
1907  Joniyah Bland-Fitzpatrick =  -0.56      242  |   +0.00 1540 |   -0.56 2177 |   -4.50 1834 |  Bowling Green
1908  Taliah Lee                =  -0.56      200  |   +0.35 1245 |   -0.91 2467 |  -10.59 2291 |  Lipscomb
1909  Karsyn Norman             =  -0.56      334  |   +0.59 1054 |   -1.15 2665 |   -8.77 2173 |  Ball St.
1910  Liv Yergensen             =  -0.56      182  |   -1.18 2577 |   +0.61  964 |   -7.96 2105 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Alexandra Eldredge        =  -0.57      148  |   -1.75 2901 |   +1.19  541 |   +0.37 1468 |  Dartmouth
1912  Mya Jones                 =  -0.57      187  |   +0.82  878 |   -1.39 2785 |   -0.01 1497 |  West Ga.
1913  Yves Cox                  =  -0.58      145  |   -0.09 1618 |   -0.49 2109 |   -9.16 2208 |  N.C. A&T
1914  Monajah Ford              =  -0.59      370  |   -1.50 2788 |   +0.91  715 |   -9.06 2196 |  South Carolina St.
1915  Jadeah Marshall           =  -0.59      115  |   -0.37 1899 |   -0.21 1819 |   -7.52 2066 |  Buffalo
1916  Kaiya Rain Tucker         =  -0.59      325  |   -0.71 2223 |   +0.12 1463 |   +1.31 1371 |  Siena
1917  Dagny Slomack             =  -0.59      167  |   -0.02 1557 |   -0.57 2182 |   +6.81  930 |  UMBC
1918  Katie Fox                 =  -0.59      138  |   -0.80 2292 |   +0.21 1370 |   -8.79 2176 |  SFA
1919  Bolanle Yussuf            =  -0.60      108  |   -0.85 2326 |   +0.25 1312 |  +11.15  660 |  BYU
1920  Gabby Scott               =  -0.60      101  |   +0.77  922 |   -1.36 2769 |   +1.10 1394 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kinley Paterson           =  -0.60      146  |   +0.01 1534 |   -0.61 2214 |   -1.59 1609 |  USC Upstate
1922  Madison Ruff              =  -0.60      212  |   -0.90 2366 |   +0.30 1273 |   -6.60 1988 |  Winthrop
1923  Tkiyah Nelson             =  -0.60      340  |   +0.25 1328 |   -0.85 2429 |   +4.65 1104 |  Southern Ill.
1924  Amy Jakpa                 =  -0.60      140  |   -1.03 2459 |   +0.43 1139 |   -8.27 2132 |  UNC Greensboro
1925  Nuria Mucongo             =  -0.61       96  |   -0.99 2434 |   +0.38 1190 |  -11.69 2362 |  ULM
1926  Payton Montgomery         =  -0.61      100  |   -0.33 1855 |   -0.28 1904 |   -7.68 2080 |  Pacific
1927  Caitlyn Jones             =  -0.61      434  |   +0.56 1077 |   -1.17 2673 |   +6.62  943 |  UCF
1928  Cha Gardner               =  -0.61      152  |   -0.77 2265 |   +0.16 1427 |   -9.85 2241 |  SFA
1929  Channing Williams         =  -0.61      192  |   -0.95 2401 |   +0.33 1237 |  -18.18 2695 |  Delaware St.
1930  Mia Gestosani             =  -0.61      337  |   -1.36 2699 |   +0.75  851 |   +3.61 1197 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Sophie Lentfer            =  -0.62      214  |   -1.10 2510 |   +0.48 1086 |   -2.37 1665 |  UC Davis
1932  Gracie Gallegos           =  -0.62      281  |   -0.63 2144 |   +0.01 1592 |   +1.69 1342 |  UC Irvine
1933  Keke Butler               =  -0.62      184  |   -0.78 2274 |   +0.16 1421 |   -7.28 2047 |  Fla. Atlantic
1934  Evelyn Martyn             =  -0.62      106  |   +0.33 1258 |   -0.95 2503 |   -4.09 1807 |  Pepperdine
1935  Kennedy Herrig            =  -0.62      117  |   +0.03 1509 |   -0.65 2252 |   -7.54 2069 |  Western Ill.
1936  MADDIE.LEACH              =  -0.62      171  |   -0.06 1593 |   -0.56 2174 |   +6.18  982 |  James Madison
1937  Maddie Rice               =  -0.62      252  |   +0.35 1243 |   -0.97 2519 |   +3.44 1210 |  UMass Lowell
1938  Arynn Finley              =  -0.62      188  |   -1.78 2914 |   +1.16  559 |   -1.92 1631 |  Arizona
1939  Alanna Tatum              =  -0.63      127  |   -1.11 2517 |   +0.48 1087 |   -4.88 1860 |  ETSU
1940  Stephie Salumu            =  -0.63      216  |   -1.26 2642 |   +0.63  944 |  -16.32 2620 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Amelia Hobson             =  -0.63      242  |   +0.89  822 |   -1.52 2858 |   -5.44 1901 |  FGCU
1942  Cora Olsen                =  -0.63      167  |   -1.15 2554 |   +0.53 1040 |   -7.50 2064 |  Omaha
1943  Aniya Hubbard             =  -0.63      300  |   -0.17 1691 |   -0.46 2081 |   -8.39 2146 |  Troy
1944  Mackenzie Blackford       =  -0.63      260  |   -0.44 1969 |   -0.19 1788 |   -1.53 1599 |  Robert Morris
1945  Kamryn Kitchen            =  -0.63      247  |   +0.47 1152 |   -1.10 2619 |   -1.81 1621 |  Coastal Carolina
1946  Erin Rodgers              =  -0.63      178  |   -0.58 2111 |   -0.05 1645 |   -6.39 1976 |  Fla. Atlantic
1947  Meghan Murray             =  -0.63      214  |   +0.79  905 |   -1.42 2802 |   +0.40 1466 |  Robert Morris
1948  London Harvey             =  -0.63      163  |   -1.47 2763 |   +0.83  778 |   -6.98 2021 |  Longwood
1949  Doyinsola Modesayor Lijir =  -0.63      240  |   +1.59  456 |   -2.23 3065 |   +0.53 1450 |  DePaul
1950  Malvina Haziri            =  -0.64      171  |   -0.29 1812 |   -0.35 1985 |   -8.07 2117 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kyaija Stewart            =  -0.64      113  |   -0.58 2108 |   -0.06 1658 |  -14.27 2502 |  Presbyterian
1952  T'yana Todd               =  -0.64      278  |   +0.26 1318 |   -0.90 2461 |   +1.62 1351 |  Grand Canyon
1953  Terryauna Griffin         =  -0.64       92  |   -0.65 2167 |   +0.01 1600 |   -4.81 1852 |  UAB
1954  Grace Nelson              =  -0.64      193  |   -0.92 2381 |   +0.28 1295 |   +4.28 1138 |  Illinois St.
1955  Stephany Goncalves        =  -0.65      196  |   -0.59 2123 |   -0.05 1654 |   -7.53 2068 |  Tarleton St.
1956  Eunicia Salgado           =  -0.65      344  |   +0.16 1396 |   -0.80 2382 |   +3.29 1220 |  Boston College
1957  Grace Koepke              =  -0.65      149  |   -0.98 2428 |   +0.33 1239 |  -11.57 2356 |  American
1958  Arly Zapata               =  -0.65      141  |   -0.39 1916 |   -0.26 1890 |  -18.11 2692 |  Coppin St.
1959  Lea Vukic                 =  -0.65      232  |   -1.41 2731 |   +0.76  839 |   +2.81 1261 |  Yale
1960  Malaya Jones              =  -0.65      339  |   -1.20 2595 |   +0.55 1024 |   -2.33 1660 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Alex Newson               =  -0.66      249  |   -0.07 1603 |   -0.59 2197 |   +4.38 1127 |  Rhode Island
1962  Justus Fitzgerald         =  -0.66      111  |   -0.78 2273 |   +0.13 1457 |   -7.81 2091 |  Hampton
1963  Madison Ohm               =  -0.66      310  |   +0.04 1500 |   -0.70 2289 |   -5.37 1896 |  Marist
1964  Avery Cooper              =  -0.66       91  |   -0.11 1642 |   -0.54 2158 |   -4.08 1805 |  Creighton
1965  Avery Gordon              =  -0.66      179  |   -0.31 1830 |   -0.35 1991 |   +5.16 1058 |  Purdue
1966  Maia Rhay                 =  -0.66      122  |   -0.50 2027 |   -0.16 1758 |   -8.17 2126 |  Utah Tech
1967  Ineivi Plata              =  -0.66      209  |   -0.45 1975 |   -0.21 1821 |  -17.71 2676 |  Saint Peter's
1968  Olivia Moore              =  -0.66      194  |   +0.27 1310 |   -0.93 2484 |  -18.98 2726 |  Northern Ariz.
1969  Cheyanne Kemp             =  -0.66      139  |   -0.41 1936 |   -0.25 1874 |   -5.15 1872 |  Central Ark.
1970  Johlana Tatum             =  -0.67      153  |   -1.27 2652 |   +0.60  970 |  -16.08 2613 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Alisha Murray             =  -0.67      156  |   -1.14 2536 |   +0.47 1105 |  -13.41 2463 |  Alabama A&M
1972  Victoria Rivera           =  -0.67      212  |   -1.23 2619 |   +0.56 1017 |  -10.96 2307 |  Pacific
1973  Ada Anamekwe              =  -0.67      233  |   -0.85 2333 |   +0.18 1403 |   +0.54 1447 |  Mercer
1974  Christina Liggio          =  -0.67      159  |   -0.93 2386 |   +0.25 1314 |   -5.64 1918 |  Navy
1975  Grace Foster              =  -0.68      232  |   -0.25 1772 |   -0.43 2060 |   -0.34 1518 |  Boise St.
1976  Aurelie Vanderstraeten    =  -0.68      177  |   -0.80 2295 |   +0.12 1478 |   -7.82 2093 |  Bowling Green
1977  Alexis Riggs              =  -0.68      138  |   -0.63 2150 |   -0.05 1650 |   -3.12 1723 |  VCU
1978  Bailey Tabeling           =  -0.69      218  |   -0.29 1810 |   -0.40 2034 |   -6.38 1975 |  Ohio
1979  Drew Alexander            =  -0.69       91  |   -0.39 1924 |   -0.29 1918 |  -15.81 2594 |  N.C. A&T
1980  Alanna Neale              =  -0.69      291  |   +0.01 1532 |   -0.70 2288 |   -2.38 1667 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Jelena Savic              =  -0.69      213  |   -0.94 2395 |   +0.25 1328 |   +3.08 1238 |  Sacramento St.
1982  Aisha Dabo                =  -0.69      144  |   -0.53 2049 |   -0.17 1762 |   -3.34 1737 |  Drexel
1983  Aaryn Battle              =  -0.69      214  |   -1.50 2791 |   +0.81  795 |   -9.07 2197 |  Hampton
1984  Rachel Kaus               =  -0.69      264  |   -0.19 1713 |   -0.50 2118 |   -5.56 1911 |  Cornell
1985  Ella Kreuzer              =  -0.69      210  |   +0.05 1488 |   -0.74 2329 |   -3.78 1781 |  Bucknell
1986  Genevive Wedemeyer        =  -0.70      235  |   -0.41 1937 |   -0.28 1908 |   +4.06 1163 |  Bryant
1987  McKenna Johnson           =  -0.70      102  |   -1.05 2473 |   +0.35 1222 |   -6.61 1992 |  North Dakota St.
1988  Kimora Hughes             =  -0.70      198  |   -1.68 2866 |   +0.99  660 |   -8.00 2109 |  Troy
1989  Trinity Jones             =  -0.70      125  |   +0.33 1263 |   -1.03 2568 |   +0.13 1485 |  Cornell
1990  Skyla Tuthill             =  -0.70      273  |   -0.15 1676 |   -0.55 2164 |   -6.83 2010 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sophi Hutchison           =  -0.71      115  |   -1.07 2497 |   +0.36 1213 |   -8.59 2158 |  La Salle
1992  Maria Anais Rodriguez     =  -0.71      197  |   -0.71 2219 |   -0.01 1615 |   -0.39 1524 |  Xavier
1993  Erica Finney              =  -0.71      188  |   +0.93  798 |   -1.64 2914 |   +0.03 1495 |  LMU (CA)
1994  Anaya Harris              =  -0.71      153  |   -0.06 1598 |   -0.65 2253 |   -4.98 1865 |  Marshall
1995  Jaidyn Elam               =  -0.72      107  |   -0.69 2209 |   -0.02 1628 |   -3.83 1786 |  Arkansas St.
1996  Lianna Baxter             =  -0.72      164  |   -1.07 2489 |   +0.35 1225 |   -4.02 1801 |  Oakland
1997  Jermesha Frierson         =  -0.72      313  |   -0.80 2288 |   +0.08 1529 |   -2.22 1651 |  Arkansas St.
1998  Michaela Hodge            =  -0.72       96  |   -0.26 1777 |   -0.47 2089 |   -6.27 1967 |  Hofstra
1999  Jocelyn Tate              =  -0.72      200  |   -0.79 2283 |   +0.07 1537 |  -28.60 3030 |  Southern U.
2000  A'Maya Holton             =  -0.72      199  |   -0.47 2004 |   -0.25 1867 |   -9.75 2238 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Joi Johnson               =  -0.73      112  |   -0.36 1876 |   -0.37 2007 |  -13.61 2470 |  Jackson St.
2002  Leah Crosby               =  -0.73      326  |   -0.80 2294 |   +0.07 1536 |  -11.41 2346 |  FDU
2003  Mearah Whitehead          =  -0.73      311  |   +0.31 1272 |   -1.05 2582 |  -11.32 2340 |  Wofford
2004  Justine Henry             =  -0.74      343  |   +0.63 1019 |   -1.37 2772 |   -5.79 1929 |  Marist
2005  Torri James               =  -0.74      204  |   +0.55 1086 |   -1.30 2741 |   -2.35 1663 |  Western Ky.
2006  Zaniah Zellous            =  -0.74      116  |   -0.37 1886 |   -0.38 2012 |   -5.92 1938 |  East Carolina
2007  Sofia Vitucci             =  -0.74      278  |   +1.23  639 |   -1.97 3011 |   -8.74 2170 |  Canisius
2008  Nora Ezike                =  -0.74      296  |   -0.19 1716 |   -0.55 2167 |   -6.94 2016 |  Stanford
2009  Enjulina Gonzalez         =  -0.75      322  |   +0.53 1107 |   -1.27 2726 |  -15.88 2598 |  Penn St.
2010  Camille Wiley             =  -0.75      118  |   -1.06 2484 |   +0.32 1255 |  -24.19 2920 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Janyah Bohanon            =  -0.75      334  |   +0.38 1220 |   -1.13 2653 |  -15.54 2577 |  Eastern Ill.
2012  Lucia Moreno              =  -0.75       96  |   -0.88 2350 |   +0.13 1459 |  -15.89 2600 |  UC Riverside
2013  Sira Diarra               =  -0.75       92  |   -0.98 2433 |   +0.23 1354 |   -2.82 1697 |  Robert Morris
2014  Danielle Bennett          =  -0.75      127  |   -0.52 2045 |   -0.24 1849 |   -4.21 1817 |  Nicholls
2015  Cristina Sánchez Cerqueir =  -0.75      224  |   -1.52 2801 |   +0.77  833 |  -11.20 2330 |  San Jose St.
2016  Kadidia Toure             =  -0.76       93  |   +0.45 1165 |   -1.21 2700 |   +2.13 1310 |  Wisconsin
2017  Chloe Parker              =  -0.76      127  |   -0.33 1859 |   -0.43 2059 |   -1.03 1562 |  Air Force
2018  Olivia Tredrea            =  -0.76      132  |   -0.30 1823 |   -0.46 2087 |   -6.81 2007 |  North Ala.
2019  Cam Ward                  =  -0.76      171  |   +0.59 1047 |   -1.36 2767 |  -10.03 2254 |  Jacksonville St.
2020  Shanaii Gamble            =  -0.76      274  |   -0.75 2256 |   -0.01 1618 |  -18.50 2706 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Sophia Dignadice          =  -0.76       91  |   +0.39 1214 |   -1.15 2667 |  -12.28 2396 |  CSUN
2022  Zaviyana Madison          =  -0.76      174  |   -0.93 2388 |   +0.17 1418 |   -8.80 2177 |  UIW
2023  Amber Scalia              =  -0.77      203  |   -0.86 2335 |   +0.09 1510 |   +7.43  887 |  Miami (OH)
2024  LaReesha Cawthorn         =  -0.77      222  |   +0.06 1477 |   -0.83 2404 |   -8.49 2154 |  Tennessee Tech
2025  Promise Njoku             =  -0.77      139  |   -1.62 2832 |   +0.85  760 |   +3.05 1240 |  UNCW
2026  Tegan Young               =  -0.77      140  |   -0.46 1990 |   -0.31 1928 |   -5.20 1876 |  UC Davis
2027  Jade Crook                =  -0.77      194  |   -0.42 1954 |   -0.35 1982 |   +6.80  932 |  Colorado
2028  Aubrey Cook               =  -0.77       92  |   -1.18 2582 |   +0.41 1165 |  -14.42 2512 |  Utah Tech
2029  Akilah Shelton            =  -0.77      219  |   -1.50 2787 |   +0.73  861 |   -3.16 1727 |  Bethune-Cookman
2030  Giselle Grant             =  -0.77      156  |   -1.59 2823 |   +0.82  786 |   -4.67 1843 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Grace O'Gara              =  -0.77      345  |   +0.45 1167 |   -1.23 2706 |   +0.43 1463 |  West Ga.
2032  Diamond Hunter            =  -0.78      114  |   -1.34 2691 |   +0.56 1006 |  -31.58 3082 |  Southern U.
2033  Amelia Raidaveta          =  -0.78       91  |   -0.24 1763 |   -0.54 2154 |   -8.76 2172 |  Nevada
2034  Dylan Philip              =  -0.78      127  |   -0.66 2178 |   -0.12 1716 |   -8.27 2133 |  Montana St.
2035  Eva DeChent               =  -0.78      300  |   -0.47 1998 |   -0.31 1938 |   +0.11 1488 |  San Diego St.
2036  Lexi Blue                 =  -0.78      249  |   -0.05 1584 |   -0.73 2317 |   +0.48 1457 |  Northwestern
2037  Nicole Melious            =  -0.78      382  |   +0.92  800 |   -1.71 2930 |   +2.02 1318 |  Siena
2038  Tyana Walker              =  -0.79      273  |   -0.46 1992 |   -0.32 1953 |   +1.17 1386 |  Elon
2039  Zoey Rixter               =  -0.79      165  |   -1.29 2666 |   +0.50 1069 |  -10.31 2271 |  Hampton
2040  Skylar Durley             =  -0.79      219  |   -0.49 2017 |   -0.30 1925 |  -15.95 2602 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Brooklyn Fely             =  -0.79      270  |   -0.26 1779 |   -0.54 2152 |   -3.89 1790 |  Southern Utah
2042  Marley Long               =  -0.79      134  |   -0.29 1807 |   -0.51 2126 |   -3.02 1711 |  William & Mary
2043  Ari Mason                 =  -0.79      141  |   -0.26 1784 |   -0.53 2146 |  -17.51 2671 |  LSU New Orleans
2044  Taylor Derkack            =  -0.80      128  |   +0.14 1417 |   -0.94 2487 |   -6.51 1985 |  Massachusetts
2045  Lucia Navarro             =  -0.80      124  |   -0.89 2362 |   +0.09 1505 |  -12.03 2380 |  Tarleton St.
2046  Jayla Williams            =  -0.80      132  |   -1.50 2784 |   +0.70  892 |   -4.83 1856 |  Creighton
2047  Katelyn Field             =  -0.80      103  |   -0.40 1926 |   -0.40 2039 |   -1.12 1572 |  Oregon St.
2048  Angelina Pelayo           =  -0.80      148  |   -0.46 1989 |   -0.34 1979 |  -14.52 2519 |  Wofford
2049  Karris Allen              =  -0.80      318  |   +0.28 1307 |   -1.08 2604 |  -14.77 2533 |  Southeast Mo. St.
2050  Arionna Patterson         =  -0.81      170  |   -0.19 1709 |   -0.62 2226 |   -5.99 1944 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Taylor Smith              =  -0.81      303  |   -0.04 1572 |   -0.77 2351 |   -0.70 1537 |  Gonzaga
2052  Gabriella Morales         =  -0.81      114  |   -0.52 2046 |   -0.29 1913 |  -10.81 2304 |  Jacksonville St.
2053  Millie Perry              =  -0.81      139  |   +0.01 1533 |   -0.82 2397 |   -6.41 1979 |  Rider
2054  Laura Molnárová           =  -0.82      119  |   +0.14 1414 |   -0.96 2513 |  -18.94 2724 |  LIU
2055  Catherine Gilwee          =  -0.82      315  |   +1.32  585 |   -2.14 3043 |   -1.02 1560 |  Vermont
2056  Ava Marr                  =  -0.82      240  |   -0.18 1699 |   -0.64 2247 |   +8.26  829 |  Fresno St.
2057  Jada Cook                 =  -0.82      171  |   +0.17 1388 |   -0.99 2536 |   -2.89 1704 |  Stony Brook
2058  Shyla Montgomery          =  -0.82      332  |   -1.23 2624 |   +0.41 1164 |   +0.41 1465 |  UAlbany
2059  Isabella Ragone           =  -0.82      106  |   -0.08 1615 |   -0.74 2326 |  +15.16  507 |  Notre Dame
2060  Emerald Parker            =  -0.83      237  |   -0.77 2264 |   -0.06 1660 |   +5.77 1014 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Jasmine Mckay             =  -0.83      248  |   -0.96 2409 |   +0.13 1453 |   -9.96 2250 |  New Haven
2062  Mirembe Twehamye Montanan =  -0.83      257  |   +0.52 1114 |   -1.35 2763 |  -15.08 2558 |  Utah St.
2063  Aysia Hinton              =  -0.83      219  |   -0.69 2203 |   -0.14 1731 |  -24.25 2922 |  N.C. Central
2064  Amiyah Donaldson          =  -0.83      114  |   -1.50 2785 |   +0.67  918 |   -8.88 2182 |  Hampton
2065  Destiny Robinson          =  -0.84      158  |   -0.46 1984 |   -0.38 2013 |   -4.21 1818 |  Toledo
2066  Jade Clack                =  -0.84      248  |   -0.58 2106 |   -0.26 1883 |  +11.79  627 |  Tulsa
2067  Sophia Pearl              =  -0.84      329  |   +0.33 1260 |   -1.17 2678 |   +6.81  929 |  Furman
2068  Maraja Pass               =  -0.84      167  |   -0.20 1724 |   -0.65 2249 |  -11.87 2369 |  N.C. A&T
2069  Dani Guedet               =  -0.85      259  |   -0.17 1688 |   -0.68 2274 |  -10.04 2256 |  Valparaiso
2070  Zamyra Goode              =  -0.85       96  |   -0.32 1844 |   -0.53 2140 |   -8.08 2119 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Ayianna Johnson           =  -0.85      148  |   -0.17 1694 |   -0.68 2272 |   +5.82 1010 |  Arkansas
2072  Kali Barrett              =  -0.85       94  |   -1.25 2638 |   +0.40 1171 |   -1.04 1565 |  Cincinnati
2073  Clara Koulibaly           =  -0.86      139  |   -0.62 2138 |   -0.24 1851 |   -3.49 1755 |  Wichita St.
2074  Sa'lah Hemingway          =  -0.86      233  |   -0.13 1657 |   -0.72 2308 |   -4.48 1832 |  Howard
2075  Reagan Sipla              =  -0.86      292  |   -0.45 1978 |   -0.41 2045 |   -6.18 1958 |  IU Indy
2076  Aiyanna Culver            =  -0.86      114  |   +0.01 1528 |   -0.87 2442 |   -8.36 2144 |  ULM
2077  Ari Turla                 =  -0.86       98  |   +0.03 1513 |   -0.89 2454 |  -10.60 2293 |  FGCU
2078  Mariah Sain               =  -0.86      259  |   -0.48 2013 |   -0.38 2016 |   -3.48 1754 |  Charlotte
2079  Angel Wilkinson           =  -0.87      225  |   -1.84 2943 |   +0.98  666 |  -13.20 2454 |  Grambling
2080  Nika Lokica               =  -0.87      331  |   +0.61 1034 |   -1.47 2838 |   -2.40 1668 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Breah Franks              =  -0.87      116  |   -0.58 2104 |   -0.30 1921 |  -11.63 2360 |  Queens (NC)
2082  Maeva Fotsa               =  -0.88       99  |   -0.06 1594 |   -0.82 2395 |   -7.28 2044 |  Robert Morris
2083  Jaida Redwine             =  -0.88      258  |   -1.22 2617 |   +0.35 1228 |  -12.59 2413 |  South Alabama
2084  Jailah Pelly              =  -0.88      247  |   +0.14 1419 |   -1.01 2557 |  -17.41 2667 |  Ark.-Pine Bluff
2085  Naomi Benson              =  -0.88      104  |   -0.86 2338 |   -0.02 1625 |   +1.64 1347 |  Cincinnati
2086  Lucy Aherne               =  -0.88      133  |   -0.54 2064 |   -0.34 1980 |  -14.38 2508 |  Saint Mary's (CA)
2087  Mia Nicastro              =  -0.89      302  |   +0.01 1536 |   -0.90 2457 |   -5.21 1880 |  Western Ill.
2088  Leyocha Marigney          =  -0.89      137  |   -1.28 2664 |   +0.39 1181 |   -6.94 2017 |  Marshall
2089  MELONEY.THAMES            =  -0.89      226  |   -0.08 1612 |   -0.81 2391 |   +4.11 1156 |  Southern Miss.
2090  Ema Karim                 =  -0.89      240  |   -0.28 1801 |   -0.62 2223 |   -2.76 1691 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kam'Ren Rhodes            =  -0.90      120  |   +0.05 1486 |   -0.95 2497 |  -13.90 2487 |  Akron
2092  Madison Ayers             =  -0.90      266  |   -0.24 1756 |   -0.66 2256 |  -15.00 2549 |  Southeast Mo. St.
2093  Kylie Marshall            =  -0.90      169  |   -1.46 2762 |   +0.57 1002 |   +5.27 1050 |  Southern Miss.
2094  Brooklyn Vaughn           =  -0.90      288  |   +0.20 1362 |   -1.10 2627 |   -8.07 2115 |  Loyola Chicago
2095  Carly Sweazie             =  -0.90      119  |   -0.51 2037 |   -0.39 2028 |   -2.85 1701 |  NJIT
2096  Kayden Clark              =  -0.90      203  |   +0.18 1373 |   -1.08 2608 |  -15.81 2592 |  Le Moyne
2097  Teyahna Bond              =  -0.90      155  |   +0.04 1497 |   -0.94 2495 |  -12.43 2401 |  Hawaii
2098  Kelian Cedano             =  -0.90      235  |   -0.24 1757 |   -0.67 2257 |   -4.62 1840 |  Hofstra
2099  LAKIARA ALEXANDER         =  -0.90      280  |   -0.64 2158 |   -0.26 1888 |  -10.16 2262 |  Tennessee St.
2100  Teriyah McFadden          =  -0.91      287  |   -1.81 2931 |   +0.90  722 |  -12.06 2384 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Evangelia Paulk           =  -0.91      122  |   +0.32 1270 |   -1.22 2704 |   +6.53  952 |  Iowa St.
2102  Mia Davis                 =  -0.91      243  |   -0.18 1705 |   -0.73 2314 |   -6.73 2003 |  Old Dominion
2103  Nuria Ausaverri           =  -0.92      112  |   -0.30 1826 |   -0.62 2222 |   +1.18 1384 |  Boston College
2104  Anilys Rolon              =  -0.92      202  |   -0.88 2359 |   -0.04 1635 |   -6.01 1946 |  Col. of Charleston
2105  Rory Conboy               =  -0.92      112  |   -0.68 2191 |   -0.24 1861 |  -12.94 2431 |  SIUE
2106  Kaylyn Lelie              =  -0.92      108  |   -0.96 2412 |   +0.04 1569 |  -25.97 2971 |  Bellarmine
2107  Zyriah Price              =  -0.93      137  |   -0.42 1956 |   -0.50 2117 |   -8.81 2179 |  Hawaii
2108  Zy Thompson               =  -0.93      128  |   -0.09 1619 |   -0.84 2416 |   -5.83 1932 |  McNeese
2109  Achol Agok                =  -0.93      299  |   -1.56 2815 |   +0.64  939 |   +0.33 1472 |  UMass Lowell
2110  Kayanna Cox               =  -0.93      198  |   -0.29 1811 |   -0.64 2246 |   -8.25 2131 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Inieye Oruh               =  -0.93      147  |   -1.21 2602 |   +0.28 1291 |   -6.63 1994 |  Seton Hall
2112  Parris Parham             =  -0.93      302  |   -1.16 2563 |   +0.23 1356 |   +0.19 1480 |  West Ga.
2113  Colleen Besachio          =  -0.93      152  |   -0.71 2221 |   -0.23 1837 |   -7.20 2038 |  Rider
2114  Mame Kane                 =  -0.93      141  |   -1.05 2470 |   +0.11 1484 |  -30.24 3064 |  Texas Southern
2115  Emma Bryant               =  -0.94      118  |   -2.06 3005 |   +1.12  571 |   -4.58 1838 |  Idaho St.
2116  Khloe Lemon               =  -0.94      221  |   -0.33 1862 |   -0.60 2212 |   -0.40 1525 |  High Point
2117  Osadebamwen Igbinedion Om =  -0.95      216  |   -1.27 2657 |   +0.32 1248 |  -11.04 2318 |  Valparaiso
2118  Isobel Bunyan             =  -0.95      103  |   -1.04 2467 |   +0.09 1506 |   -8.18 2127 |  Montana St.
2119  Addison Godby             =  -0.95      232  |   -1.72 2882 |   +0.77  832 |  -15.05 2554 |  Stetson
2120  Ava Markowski             =  -0.95      231  |   -0.47 2002 |   -0.48 2098 |   -9.00 2194 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Tiarna Chambers-Desmond   =  -0.95      142  |   -1.07 2493 |   +0.12 1477 |   -6.29 1971 |  UNC Greensboro
2122  Otaifo Esenabhalu         =  -0.95      202  |   -1.03 2461 |   +0.08 1526 |   -1.47 1590 |  North Texas
2123  Ashlynn Chlarson          =  -0.95      146  |   -0.69 2200 |   -0.27 1893 |   -0.78 1543 |  Grand Canyon
2124  Kira-May Filemu           =  -0.96      217  |   -0.57 2096 |   -0.39 2022 |   -6.70 2000 |  CSUN
2125  Kailah Correa             =  -0.96      131  |   -0.71 2225 |   -0.24 1862 |   -1.50 1595 |  Monmouth
2126  Alena Cofield             =  -0.96      139  |   -0.26 1786 |   -0.69 2286 |   -7.28 2045 |  Rider
2127  Anaya Karriem             =  -0.97      153  |   -1.04 2463 |   +0.07 1538 |  -13.00 2442 |  N.C. A&T
2128  Ari Mercado               =  -0.97       96  |   -1.29 2669 |   +0.32 1249 |   -5.19 1875 |  William & Mary
2129  Rose Azmoudeh             =  -0.97      274  |   -0.30 1822 |   -0.68 2269 |   -7.14 2032 |  Boston U.
2130  Taylor Barner             =  -0.98      200  |   -0.35 1872 |   -0.63 2235 |   -6.42 1981 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Eve Blagrove              =  -0.98      205  |   -0.29 1814 |   -0.69 2280 |  -12.74 2424 |  San Jose St.
2132  Hannah Coons              =  -0.98      184  |   +0.56 1081 |   -1.54 2872 |  -16.53 2627 |  Oral Roberts
2133  Jasmine Matthews          =  -0.98      187  |   -0.01 1546 |   -0.97 2522 |   -4.43 1830 |  Nicholls
2134  Sydne Tolbert             =  -0.98      311  |   -0.23 1752 |   -0.76 2344 |   -0.79 1544 |  West Ga.
2135  Maddie Fitzpatrick        =  -0.99      383  |   -0.67 2189 |   -0.31 1936 |   -8.60 2160 |  Maine
2136  Elizabeth Johnson         =  -0.99      185  |   -1.37 2704 |   +0.38 1189 |  -15.05 2555 |  CSU Bakersfield
2137  Keshia Vitalicio          =  -0.99      113  |   -0.42 1950 |   -0.57 2179 |   -7.21 2039 |  Lehigh
2138  April Edwards             =  -0.99      208  |   -0.42 1948 |   -0.57 2183 |   -4.51 1836 |  Howard
2139  Lucia Sotelo Miguez       =  -0.99      106  |   -1.19 2590 |   +0.21 1376 |   -5.60 1914 |  VCU
2140  Gwendlyn McGrew           =  -0.99      228  |   -0.26 1782 |   -0.73 2312 |   -8.89 2183 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Nadia Bernard             =  -0.99      155  |   -0.79 2284 |   -0.20 1799 |   -7.75 2085 |  CSUN
2142  Audrey Shields            =  -0.99      146  |   -0.55 2073 |   -0.44 2065 |   -8.07 2116 |  Providence
2143  Ruth Banjoko              =  -0.99      171  |   +0.12 1433 |   -1.11 2635 |  -20.39 2781 |  Ark.-Pine Bluff
2144  Siena Guttadauro          =  -1.00      187  |   +1.11  701 |   -2.10 3036 |   -2.56 1678 |  Weber St.
2145  Jasmine Jordan            =  -1.00      104  |   -0.01 1551 |   -0.98 2531 |   -8.07 2118 |  Arkansas St.
2146  Milee Smith               =  -1.00      165  |   -0.21 1735 |   -0.79 2367 |   +2.90 1255 |  Dayton
2147  Nal'La Bennett            =  -1.00      226  |   -1.78 2917 |   +0.78  822 |   -8.02 2111 |  Longwood
2148  Rylie Whitehair           =  -1.00      141  |   +0.11 1445 |   -1.11 2633 |  -17.88 2685 |  UTRGV
2149  Ella Mahaffey             =  -1.00      221  |   -0.11 1641 |   -0.89 2453 |  -10.00 2252 |  Colgate
2150  Emilie Beggs              =  -1.00      100  |   +0.35 1246 |   -1.35 2765 |   +0.41 1464 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Sydney-James Desroches    =  -1.01      243  |   -1.01 2451 |   +0.01 1599 |   -2.86 1702 |  ETSU
2152  Naomi Wilson              =  -1.01       95  |   -2.01 2987 |   +1.00  655 |  -25.86 2969 |  Merrimack
2153  Dekyra Mitchell           =  -1.01       98  |   -0.21 1739 |   -0.80 2372 |  -24.86 2948 |  Alcorn
2154  Lauren Wright             =  -1.01      184  |   -0.82 2307 |   -0.19 1796 |   -9.66 2233 |  American
2155  Morane Dossou             =  -1.01      198  |   +0.26 1323 |   -1.27 2725 |   -2.79 1695 |  UT Arlington
2156  Mya Skoff                 =  -1.01      323  |   +0.16 1403 |   -1.17 2675 |   -6.83 2009 |  Omaha
2157  Amanda Ajobiewe           =  -1.02      258  |   -0.28 1796 |   -0.74 2327 |   +3.38 1216 |  Georgetown
2158  Alyssa Bartlett           =  -1.02      162  |   -1.16 2557 |   +0.14 1446 |   -3.30 1734 |  South Dakota
2159  My'Asia Young             =  -1.02      188  |   -0.41 1934 |   -0.61 2221 |   +4.02 1166 |  Western Caro.
2160  Camille Nesmith           =  -1.03      127  |   -0.95 2400 |   -0.08 1674 |   +2.21 1301 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Cici Hernandez            =  -1.03      267  |   +0.10 1454 |   -1.12 2649 |   -4.67 1844 |  Mercyhurst
2162  Peyton Hoblock            =  -1.03      154  |   -1.09 2506 |   +0.07 1542 |   -0.89 1552 |  Dartmouth
2163  Ava Gugliuzza             =  -1.03      305  |   -0.21 1732 |   -0.82 2398 |   -8.09 2120 |  SIUE
2164  Jada Mills                =  -1.03      137  |   -0.93 2392 |   -0.10 1691 |  -19.28 2739 |  Saint Peter's
2165  Sravya Janapati           =  -1.04      154  |   -0.37 1888 |   -0.67 2259 |   -7.35 2053 |  Brown
2166  Ally Pape                 =  -1.04      156  |   -1.16 2559 |   +0.12 1479 |   -8.46 2151 |  Cornell
2167  Anna McCarn               =  -1.04      129  |   -1.22 2609 |   +0.17 1414 |  -16.31 2619 |  Lindenwood
2168  JoJo Nworie               =  -1.05      207  |   -0.70 2215 |   -0.35 1981 |  -13.07 2446 |  Pacific
2169  Rissi Smith               =  -1.05       97  |   -0.12 1646 |   -0.93 2482 |  -19.49 2752 |  Stonehill
2170  Tracey Bershers           =  -1.05      179  |   +0.07 1472 |   -1.12 2643 |  -10.69 2299 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Kali Fortson              =  -1.05       94  |   -2.35 3088 |   +1.30  473 |   -9.27 2214 |  Bradley
2172  Chloe Chard Peloquin      =  -1.05      142  |   -0.63 2151 |   -0.42 2055 |  -19.86 2765 |  UT Martin
2173  Micaela Carter            =  -1.06      359  |   +0.26 1317 |   -1.32 2753 |  -12.58 2411 |  Kansas City
2174  Trinity Vance             =  -1.06      271  |   +0.36 1236 |   -1.42 2801 |   -6.33 1972 |  Old Dominion
2175  Tea Cleante               =  -1.06      187  |   -1.60 2826 |   +0.54 1029 |   +6.88  924 |  Kansas St.
2176  Sara Barhoum              =  -1.06      207  |   -0.36 1883 |   -0.70 2294 |  -15.31 2565 |  Portland St.
2177  Unique Horton             =  -1.06      209  |   -1.04 2466 |   -0.02 1624 |   -3.36 1744 |  Ga. Southern
2178  Clarke Jackson            =  -1.07      269  |   -0.45 1974 |   -0.62 2227 |   -6.02 1947 |  Cornell
2179  Grace O'Sullivan          =  -1.07      318  |   +0.35 1244 |   -1.42 2797 |   +1.63 1350 |  Princeton
2180  Kendall Scott             =  -1.07      136  |   -0.51 2038 |   -0.56 2170 |  -15.69 2587 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Lilah Turnbull            =  -1.07      208  |   -1.95 2969 |   +0.89  731 |  -22.12 2847 |  Central Mich.
2182  Skyler Walker             =  -1.07      131  |   -1.45 2753 |   +0.38 1187 |  -16.83 2645 |  Stonehill
2183  Reese Downey              =  -1.07      362  |   -1.56 2812 |   +0.49 1080 |  -11.34 2341 |  FDU
2184  Cire Worley               =  -1.07      253  |   -1.21 2601 |   +0.14 1447 |  -11.96 2376 |  Norfolk St.
2185  Tatum Brown               =  -1.07      192  |   +0.11 1439 |   -1.18 2686 |   -7.51 2065 |  Jacksonville
2186  Savannah Robinson-Holmes  =  -1.07      184  |   -1.36 2702 |   +0.29 1281 |   -6.04 1950 |  UNC Greensboro
2187  Zahra King                =  -1.07      268  |   -0.66 2184 |   -0.41 2046 |   +0.93 1405 |  SMU
2188  Nina Horvath              =  -1.07      127  |   -1.16 2562 |   +0.09 1512 |   -9.64 2231 |  East Texas A&M
2189  Fabiana Poindujour        =  -1.08      267  |   -0.55 2067 |   -0.53 2142 |   -8.32 2139 |  LIU
2190  Helena Keane              =  -1.08      142  |   -1.07 2492 |   -0.01 1613 |   -0.20 1511 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Tatiana Collazo           =  -1.08      177  |   -1.55 2807 |   +0.47 1103 |   -5.48 1907 |  UTEP
2192  Olivia Shaughnessy        =  -1.08      165  |   -2.12 3019 |   +1.04  626 |   -6.50 1984 |  Loyola Maryland
2193  Madison Williams          =  -1.08      147  |   +0.00 1542 |   -1.08 2606 |  -10.53 2284 |  UIW
2194  Nevaeh Wingate            =  -1.09      155  |   -2.31 3078 |   +1.22  521 |   -9.50 2227 |  NIU
2195  Jasmine Fearne            =  -1.09      136  |   +0.62 1021 |   -1.71 2931 |  -11.47 2351 |  Wright St.
2196  Cameron McNamara          =  -1.09      276  |   -0.68 2194 |   -0.41 2048 |   +4.28 1139 |  Bryant
2197  Karis Thomas              =  -1.09      234  |   -0.25 1771 |   -0.84 2413 |   -3.22 1731 |  Purdue Fort Wayne
2198  Nikola Zdenkova           =  -1.09      111  |   -0.29 1818 |   -0.80 2375 |  -19.36 2747 |  Saint Peter's
2199  Kaylen Reed               =  -1.09      326  |   -0.03 1563 |   -1.07 2588 |   -5.68 1919 |  Western Ill.
2200  Kelyn Johnson             =  -1.09      115  |   -0.19 1708 |   -0.91 2466 |  -18.77 2717 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Sofia Wilson              =  -1.10      237  |   -0.86 2342 |   -0.24 1855 |   -6.08 1952 |  Mercyhurst
2202  Isa Grant                 =  -1.10      128  |   +0.57 1066 |   -1.67 2919 |  -11.24 2333 |  Navy
2203  Madison Hall              =  -1.11       91  |   -0.04 1573 |   -1.07 2590 |   -9.18 2210 |  Vermont
2204  Molly O'Riordan           =  -1.11      270  |   -0.71 2224 |   -0.40 2037 |   -1.09 1569 |  Dayton
2205  Raven Sims                =  -1.11      232  |   +1.18  659 |   -2.30 3076 |  -13.43 2466 |  UT Martin
2206  Tyler Edwards             =  -1.11      202  |   -0.66 2175 |   -0.46 2082 |   -7.05 2025 |  Loyola Maryland
2207  Jamiria Jones             =  -1.11      232  |   -1.28 2663 |   +0.16 1420 |   -1.67 1613 |  Ga. Southern
2208  Amijah Price              =  -1.12      236  |   -0.05 1579 |   -1.07 2594 |   -4.15 1813 |  Louisiana
2209  Anica Skrivan             =  -1.12       91  |   -0.57 2097 |   -0.55 2168 |  -29.11 3045 |  Charleston So.
2210  Kamryn Corporan           =  -1.13      205  |   -0.21 1737 |   -0.91 2471 |   -9.19 2211 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ify Nwaobi                =  -1.13      217  |   -1.13 2532 |   +0.01 1603 |   -8.33 2140 |  Liberty
2212  Jayda Holiman             =  -1.13       95  |   -0.70 2216 |   -0.42 2057 |  -14.43 2515 |  East Carolina
2213  Christa Ramos             =  -1.13       95  |   -0.39 1913 |   -0.74 2328 |  -17.68 2674 |  Central Conn. St.
2214  NiYonna Asbelle           =  -1.13      321  |   -0.99 2435 |   -0.14 1734 |  -13.00 2440 |  UNC Asheville
2215  Maddison Krug             =  -1.13      116  |   -1.49 2775 |   +0.36 1217 |  -10.54 2285 |  Lafayette
2216  MG Talle                  =  -1.13      280  |   -0.86 2343 |   -0.27 1895 |   +0.90 1410 |  Dayton
2217  Lena Walz                 =  -1.13      263  |   -1.20 2592 |   +0.07 1546 |   -4.91 1861 |  Mercyhurst
2218  Jana Falsdottir           =  -1.13      250  |   -0.49 2022 |   -0.64 2243 |   -6.23 1962 |  Cal St. Fullerton
2219  Jordanna Schrecker        =  -1.13      243  |   -1.65 2848 |   +0.51 1054 |  -10.49 2281 |  Sacred Heart
2220  Kyara Champagne           =  -1.13      161  |   +0.06 1483 |   -1.19 2691 |  -25.76 2967 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Aikaterini Sotiria Yfanto =  -1.13      108  |   -0.96 2408 |   -0.18 1776 |  -24.78 2944 |  Georgia St.
2222  Ryann Jennings            =  -1.13      307  |   +0.11 1446 |   -1.24 2716 |   -7.28 2046 |  Lehigh
2223  Ali'a Matavao             =  -1.14      121  |   -1.51 2794 |   +0.38 1196 |   -4.25 1820 |  LMU (CA)
2224  Jayda Queeley             =  -1.14      102  |   -0.78 2269 |   -0.37 2003 |   -1.91 1630 |  San Francisco
2225  Samari Bankhead           =  -1.15      236  |   +1.30  591 |   -2.45 3097 |   -7.81 2090 |  Seton Hall
2226  MORGAN.COCHRAN            =  -1.15      169  |   -1.97 2971 |   +0.83  782 |  -14.58 2521 |  South Carolina St.
2227  Sierra Carson             =  -1.15      170  |   -1.44 2746 |   +0.30 1276 |   -1.37 1582 |  Dartmouth
2228  Delaney Arredondo         =  -1.15      141  |   -1.19 2589 |   +0.04 1560 |  -10.59 2292 |  Nevada
2229  Taylor Ross               =  -1.15      157  |   +0.58 1056 |   -1.73 2940 |   -9.37 2217 |  UTSA
2230  Elauni Bennett            =  -1.15      285  |   -0.05 1580 |   -1.10 2622 |  -13.60 2469 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Angela Le Faou            =  -1.15      199  |   -0.31 1834 |   -0.84 2415 |  -11.01 2315 |  Loyola Chicago
2232  Asianae Nicholson         =  -1.15      160  |   -0.58 2105 |   -0.58 2191 |  -22.90 2882 |  Alabama A&M
2233  Zanai Barnett-Gay         =  -1.16      333  |   -0.39 1918 |   -0.77 2352 |   -5.96 1943 |  Navy
2234  Finley van Bree           =  -1.16      132  |   -0.59 2114 |   -0.57 2186 |   +0.53 1451 |  Western Caro.
2235  Klea Kaci                 =  -1.16      126  |   -0.95 2402 |   -0.21 1817 |   -4.62 1842 |  Wichita St.
2236  Madison Carlton           =  -1.16      200  |   -0.15 1666 |   -1.01 2551 |   +2.23 1298 |  Houston
2237  Anna Hamilton             =  -1.16      255  |   -0.83 2310 |   -0.33 1965 |  -18.52 2708 |  Northern Ky.
2238  Deborah Ogayemi           =  -1.16      200  |   -1.39 2716 |   +0.23 1359 |   -7.76 2087 |  Sam Houston
2239  Keileen Thompson-Edwards  =  -1.16      105  |   -1.38 2713 |   +0.22 1364 |  -33.73 3099 |  N.C. Central
2240  Kamryn Wilson             =  -1.16      251  |   -0.76 2261 |   -0.40 2031 |   -9.15 2207 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Tia Bryant                =  -1.16      100  |   -0.46 1993 |   -0.70 2291 |  -22.70 2874 |  Gardner-Webb
2242  Shaneka Campbell          =  -1.16      100  |   +0.31 1273 |   -1.47 2839 |   -1.55 1603 |  Richmond
2243  Bria Watkins              =  -1.16      276  |   -0.86 2339 |   -0.31 1926 |   -1.87 1628 |  Drexel
2244  Mya Hamilton              =  -1.17      167  |   -0.68 2199 |   -0.49 2104 |   -7.85 2095 |  Winthrop
2245  Ryiah Wilson              =  -1.17      136  |   -1.36 2700 |   +0.19 1392 |  -10.97 2309 |  Winthrop
2246  Maliyah Lofton            =  -1.17      209  |   -1.34 2688 |   +0.16 1423 |   +1.39 1360 |  Mercer
2247  Lisa Thompson             =  -1.17      212  |   -0.29 1809 |   -0.89 2451 |  -16.53 2628 |  Utah St.
2248  Tess Wiczek               =  -1.18      216  |   +0.24 1338 |   -1.42 2798 |  -12.80 2427 |  Lipscomb
2249  Carys Roy                 =  -1.18      179  |   -0.32 1849 |   -0.85 2428 |  -17.15 2658 |  Saint Peter's
2250  Sa'Mahn Johnson           =  -1.18      236  |   +0.19 1367 |   -1.37 2773 |   -6.83 2008 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Kasey Bretones            =  -1.18      280  |   -0.01 1550 |   -1.17 2677 |   -6.38 1974 |  Marist
2252  Milly Sharp               =  -1.19      150  |   -0.32 1847 |   -0.86 2435 |   -2.67 1686 |  Boise St.
2253  Tiauna King               =  -1.19      207  |   -0.80 2289 |   -0.39 2025 |   -9.67 2234 |  Troy
2254  Kendall Eddy              =  -1.19      279  |   -0.45 1982 |   -0.74 2321 |   -8.01 2110 |  Holy Cross
2255  MD Ntambue                =  -1.19      338  |   -0.88 2354 |   -0.31 1941 |   -9.36 2216 |  Loyola Chicago
2256  Charlotte Abraham         =  -1.20      318  |   -1.06 2486 |   -0.13 1727 |   -6.99 2023 |  Washington St.
2257  Maya Robinson             =  -1.20       97  |   -0.83 2311 |   -0.37 2000 |  -12.41 2399 |  Winthrop
2258  Tiana Thompson            =  -1.20      263  |   -0.47 2006 |   -0.72 2305 |   -9.51 2228 |  La Salle
2259  Lara Langermann           =  -1.20      358  |   -0.70 2214 |   -0.50 2116 |   -1.03 1563 |  UAlbany
2260  Faith McCallop            =  -1.20      131  |   -1.03 2460 |   -0.17 1766 |  -11.25 2334 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Savanna Jones             =  -1.20      165  |   -0.69 2210 |   -0.51 2128 |   -3.74 1777 |  Seton Hall
2262  Kitali Youmans            =  -1.21      140  |   -1.22 2615 |   +0.02 1583 |  -17.84 2683 |  Chicago St.
2263  Amany Lopez               =  -1.21      157  |   -1.73 2889 |   +0.53 1043 |  -13.69 2472 |  UNC Asheville
2264  Alli Carlson              =  -1.21      235  |   -2.23 3058 |   +1.02  642 |   -6.61 1991 |  Western Mich.
2265  Jarahle Daniels           =  -1.21      256  |   -1.33 2685 |   +0.12 1481 |   -1.94 1635 |  Bethune-Cookman
2266  Maddie Moody              =  -1.21      192  |   +0.05 1494 |   -1.26 2721 |   -5.63 1917 |  Marshall
2267  Faith Acker               =  -1.21      145  |   -0.34 1865 |   -0.88 2444 |  -12.20 2394 |  SFA
2268  Ella Corry                =  -1.22      306  |   +0.15 1411 |   -1.37 2770 |   -8.93 2187 |  Buffalo
2269  Lexi Sepulveda            =  -1.22      186  |   -0.47 1997 |   -0.76 2343 |  -14.69 2530 |  Southern Ind.
2270  KP Parr                   =  -1.23       99  |   -0.46 1987 |   -0.77 2349 |  -31.35 3077 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Shaine Parker             =  -1.23      169  |   -2.05 3000 |   +0.82  790 |  -22.81 2878 |  Southeastern La.
2272  Rachael Chilicki          =  -1.23      189  |   -0.15 1673 |   -1.08 2599 |  -24.11 2917 |  Mount St. Mary's
2273  Molly Mescall             =  -1.23      139  |   -1.73 2888 |   +0.49 1074 |  -12.00 2378 |  Canisius
2274  Mahaila Harrison          =  -1.23      302  |   -0.02 1554 |   -1.22 2702 |   -8.93 2188 |  Nevada
2275  Taryn Bond                =  -1.24      149  |   -1.22 2611 |   -0.02 1622 |  -12.38 2397 |  Hawaii
2276  Ni'Rah Clark              =  -1.24      168  |   -0.74 2247 |   -0.50 2113 |  -11.10 2323 |  Eastern Mich.
2277  Jasmine Davis             =  -1.24      239  |   -0.65 2169 |   -0.59 2205 |  -19.72 2762 |  Ark.-Pine Bluff
2278  Laila Tull                =  -1.24      177  |   -1.17 2575 |   -0.07 1666 |  -17.36 2664 |  Gardner-Webb
2279  Gracyn Gilliard           =  -1.24       92  |   -1.05 2479 |   -0.19 1794 |  -19.43 2750 |  Stanford
2280  Molly Driscoll            =  -1.24      258  |   -0.28 1805 |   -0.96 2510 |  -10.44 2277 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Ugne Sirtautaite          =  -1.24      231  |   -1.25 2639 |   +0.01 1593 |   -3.26 1733 |  Fordham
2282  Nya Burns                 =  -1.25      237  |   -1.26 2646 |   +0.02 1587 |   -5.95 1941 |  UAB
2283  Faith Walker              =  -1.27      174  |   -0.24 1759 |   -1.03 2566 |   -9.90 2246 |  Ball St.
2284  Jalyn Brown               =  -1.27      253  |   +0.36 1233 |   -1.63 2909 |   -2.60 1681 |  UT Arlington
2285  Takeira Ramey             =  -1.27      172  |   -1.56 2811 |   +0.28 1286 |  -10.06 2258 |  Loyola Maryland
2286  Danielle Cameron          =  -1.27      271  |   -0.58 2112 |   -0.69 2282 |   -4.93 1864 |  Youngstown St.
2287  Keandra Koorits           =  -1.27      185  |   -0.25 1776 |   -1.02 2561 |   -1.99 1637 |  Pepperdine
2288  Alejandra Rioja           =  -1.27      146  |   +0.31 1275 |   -1.59 2894 |  -22.83 2879 |  Niagara
2289  Breaunna Ward             =  -1.28      131  |   -1.46 2759 |   +0.19 1395 |   -8.42 2149 |  FIU
2290  Kiyah Lewis               =  -1.28      104  |   -0.79 2281 |   -0.49 2106 |   -3.53 1758 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Maddie Heiss              =  -1.28      314  |   -0.10 1633 |   -1.18 2680 |  -13.12 2450 |  Wofford
2292  Na-kyah Williams          =  -1.29      208  |   -1.44 2747 |   +0.16 1431 |  -12.56 2410 |  Central Conn. St.
2293  Chania Price              =  -1.29      238  |   -0.42 1951 |   -0.87 2437 |   -2.63 1683 |  North Texas
2294  Lucy Hood                 =  -1.29      135  |   -0.27 1795 |   -1.01 2554 |   -5.38 1897 |  ETSU
2295  Callie Levin              =  -1.29      294  |   +0.78  912 |   -2.07 3026 |  -16.75 2639 |  UNI
2296  Deborah Orianegbena       =  -1.29      281  |   +0.24 1340 |   -1.53 2865 |  -14.02 2491 |  South Alabama
2297  Bojana Radnjic            =  -1.29      221  |   -1.75 2899 |   +0.46 1111 |   -1.11 1571 |  Idaho St.
2298  Ashley Garner             =  -1.29      208  |   -1.23 2622 |   -0.06 1661 |   -6.94 2015 |  UAB
2299  Lexi Carnegie             =  -1.29      166  |   -0.70 2217 |   -0.59 2206 |   -1.70 1615 |  Monmouth
2300  Destiny Macharia          =  -1.30      116  |   -0.59 2120 |   -0.71 2300 |   +7.15  901 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Liz Murphy                =  -1.30       88  |   -0.20 1726 |   -1.10 2621 |   -7.60 2075 |  UT Arlington
2302  Jadyn Fife                =  -1.30      186  |   -0.57 2091 |   -0.73 2318 |   -8.49 2153 |  East Texas A&M
2303  Autumn Simon              =  -1.30      132  |   -1.72 2885 |   +0.42 1144 |  -24.27 2924 |  Delaware St.
2304  Jizelle James             =  -1.30      124  |   -1.74 2894 |   +0.44 1132 |  -11.56 2355 |  Norfolk St.
2305  Jenna Hopp                =  -1.30      149  |   -1.10 2513 |   -0.20 1801 |   -3.08 1720 |  South Dakota
2306  Alex Covill               =  -1.30      206  |   -0.55 2072 |   -0.75 2334 |   -9.14 2206 |  Washington St.
2307  Allison Clarke            =  -1.30      289  |   +0.59 1053 |   -1.89 2986 |   +1.36 1363 |  LMU (CA)
2308  Caydence Hadley           =  -1.30      326  |   +0.48 1145 |   -1.79 2962 |   +0.48 1458 |  Siena
2309  Sidni Middleton           =  -1.31      247  |   -1.01 2446 |   -0.30 1923 |  -13.03 2444 |  UT Martin
2310  Rylie Beers               =  -1.31      126  |   -1.13 2528 |   -0.18 1780 |  -14.42 2511 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Violet McNece             =  -1.31      248  |   -1.77 2911 |   +0.46 1115 |  -12.41 2400 |  Lindenwood
2312  Laryn Scott               =  -1.31      220  |   -0.87 2348 |   -0.44 2070 |   -4.12 1811 |  Nicholls
2313  Joya Crawford             =  -1.31      232  |   -0.13 1653 |   -1.19 2688 |   +0.16 1484 |  Cincinnati
2314  Kimora Smith              =  -1.31      124  |   -1.00 2443 |   -0.31 1935 |  -16.76 2641 |  South Carolina St.
2315  Sanyiah Littlejohn        =  -1.31      128  |   +0.14 1418 |   -1.45 2823 |  -12.52 2406 |  Delaware
2316  Olivia Owens              =  -1.32      247  |   -0.27 1793 |   -1.04 2580 |   -3.12 1724 |  San Diego
2317  Payton Dulin              =  -1.32      195  |   -0.31 1831 |   -1.01 2553 |  -12.61 2415 |  Quinnipiac
2318  Amaya Robinson            =  -1.32      143  |   +0.90  814 |   -2.22 3062 |   -3.05 1717 |  Duquesne
2319  Averie Harding            =  -1.32      160  |   +0.08 1468 |   -1.40 2791 |   -2.08 1643 |  New Hampshire
2320  Allie Roden               =  -1.32       92  |   -0.24 1762 |   -1.08 2603 |   +0.78 1419 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Raimi McCrary             =  -1.32      101  |   +0.18 1380 |   -1.50 2850 |   +0.01 1496 |  Abilene Christian
2322  Rania Curry               =  -1.33      146  |   -0.55 2068 |   -0.78 2361 |  -13.77 2479 |  N.C. A&T
2323  Riley Stack               =  -1.33      262  |   +0.92  803 |   -2.25 3070 |   -8.40 2147 |  Old Dominion
2324  Uliana Doronina           =  -1.33       91  |   -0.22 1748 |   -1.11 2628 |  -18.00 2688 |  Quinnipiac
2325  Nina Klep                 =  -1.33       98  |   -0.69 2207 |   -0.63 2241 |  -16.76 2643 |  Saint Mary's (CA)
2326  Evelyn Freeman            =  -1.33      176  |   -0.22 1746 |   -1.11 2632 |  -10.75 2302 |  Tennessee Tech
2327  Va'Nyah Otey              =  -1.33      190  |   -0.65 2164 |   -0.68 2273 |  -14.24 2501 |  Central Conn. St.
2328  Jasmine Perry             =  -1.33      210  |   +0.27 1312 |   -1.60 2897 |  -11.40 2344 |  Loyola Chicago
2329  Giselle Eke               =  -1.34      113  |   +0.09 1457 |   -1.43 2806 |  -16.69 2638 |  West Florida
2330  Esther Kursite            =  -1.34      191  |   -1.09 2502 |   -0.26 1876 |  -15.06 2556 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Allison Schwertner        =  -1.34      244  |   -0.64 2161 |   -0.70 2296 |   -7.83 2094 |  Boston U.
2332  Khloe Miller              =  -1.34      163  |   -0.53 2059 |   -0.81 2386 |   -5.95 1942 |  Temple
2333  Azalia Hoover             =  -1.34      103  |   -0.56 2088 |   -0.78 2362 |  -24.50 2932 |  Grambling
2334  Laia Izquierdo Altimira   =  -1.35      177  |   -1.52 2799 |   +0.17 1411 |   -7.87 2096 |  Manhattan
2335  Alahnna Simpson           =  -1.35      207  |   -0.54 2061 |   -0.81 2389 |  -18.27 2698 |  Eastern Ill.
2336  Emma Heaney               =  -1.35      129  |   -1.40 2724 |   +0.05 1557 |  -10.17 2263 |  Lafayette
2337  Teaira Kelley             =  -1.35      326  |   -0.42 1947 |   -0.94 2488 |  -10.72 2300 |  New Haven
2338  Brooke Murrell            =  -1.36      269  |   -1.15 2552 |   -0.20 1808 |  -14.35 2507 |  Denver
2339  Nia Coleman               =  -1.36      291  |   -0.39 1917 |   -0.97 2524 |  -11.03 2317 |  West Florida
2340  Taylor Spencer            =  -1.36       90  |   -0.08 1610 |   -1.29 2732 |  -13.22 2455 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Noa Lopez Tallon          =  -1.37      217  |   -0.67 2190 |   -0.70 2293 |   -5.23 1885 |  UAlbany
2342  Maci Rhoades              =  -1.38      172  |   -0.65 2163 |   -0.73 2315 |  -15.33 2567 |  Valparaiso
2343  Makiah Asidanya           =  -1.38      132  |   -1.17 2576 |   -0.20 1807 |   -4.81 1853 |  UC Irvine
2344  Zhen Verburgt             =  -1.38      226  |   -0.98 2430 |   -0.40 2033 |  -10.73 2301 |  Ball St.
2345  Ta'Niyah Davis            =  -1.38      120  |   +0.20 1361 |   -1.58 2891 |  -10.96 2308 |  Arkansas St.
2346  Naiya Carney              =  -1.38      151  |   -1.49 2777 |   +0.11 1490 |  -17.07 2652 |  A&M-Corpus Christi
2347  Mylee Stiefel             =  -1.38      147  |   -0.81 2302 |   -0.57 2187 |  -11.09 2322 |  Western Ill.
2348  Jovana Spasovski          =  -1.38      149  |   -1.22 2613 |   -0.16 1759 |  -12.94 2432 |  Tarleton St.
2349  Presly Samz               =  -1.38      151  |   -1.08 2498 |   -0.31 1930 |  -16.37 2621 |  Lipscomb
2350  Rhianna Battles           =  -1.39      142  |   -1.17 2568 |   -0.22 1829 |  -15.64 2585 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Elana Weisman             =  -1.39      267  |   -0.61 2135 |   -0.77 2355 |   -4.07 1803 |  Bucknell
2352  Norah Moo                 =  -1.39      260  |   -0.56 2075 |   -0.83 2403 |   -7.23 2041 |  UNLV
2353  Matilde Motta             =  -1.39      185  |   -1.49 2776 |   +0.10 1499 |  -16.10 2615 |  McNeese
2354  Susan Fahnbulleh          =  -1.39      207  |   -0.93 2385 |   -0.46 2086 |  -22.88 2881 |  Southeastern La.
2355  Laura Frances Willis      =  -1.39      161  |   -1.27 2659 |   -0.12 1709 |  -15.20 2563 |  A&M-Corpus Christi
2356  Alex Brown                =  -1.40      121  |   -1.22 2612 |   -0.18 1772 |   -5.24 1886 |  Stony Brook
2357  Gloria Tony               =  -1.40      216  |   -1.17 2574 |   -0.23 1838 |   -6.89 2013 |  UNC Greensboro
2358  Amerie Flowers            =  -1.40      199  |   -0.46 1983 |   -0.94 2494 |   -7.67 2079 |  Indiana St.
2359  Mylee Guinn               =  -1.41      132  |   -1.64 2845 |   +0.24 1345 |   +6.41  965 |  Rice
2360  Wesleigh Fergsuon         =  -1.41      147  |   -0.12 1649 |   -1.29 2735 |  -21.49 2829 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Samiya Jones              =  -1.41      142  |   -0.56 2085 |   -0.85 2418 |  -11.30 2335 |  Belmont
2362  Olivia Flynn              =  -1.41      215  |   -0.15 1675 |   -1.26 2719 |   -7.42 2057 |  IU Indy
2363  Ellie Taylor              =  -1.41      148  |   -0.22 1749 |   -1.19 2689 |  -13.81 2481 |  Utah Tech
2364  Katie Duncan              =  -1.41      184  |   -0.64 2154 |   -0.78 2358 |  -11.12 2324 |  New Mexico
2365  Tabi Clark                =  -1.41      150  |   -1.87 2952 |   +0.46 1121 |   -8.14 2123 |  Utah Valley
2366  Kristian Hieskill         =  -1.42      129  |   -0.47 1995 |   -0.95 2501 |  -15.39 2570 |  Tarleton St.
2367  Juju Leroux               =  -1.42      238  |   -1.22 2616 |   -0.20 1798 |   -8.92 2186 |  Fla. Atlantic
2368  Riley Smith               =  -1.42       96  |   -1.70 2876 |   +0.28 1292 |  -27.20 3001 |  Central Mich.
2369  Ella Averill              =  -1.42      174  |   -1.43 2741 |   +0.01 1604 |   -3.83 1785 |  Fordham
2370  Aminata Sowe              =  -1.42      277  |   -0.87 2344 |   -0.56 2172 |   -3.70 1772 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Sofia Moschen             =  -1.42       87  |   -0.90 2367 |   -0.53 2139 |  -23.41 2898 |  Stetson
2372  Leyla Minor               =  -1.43      216  |   -1.19 2587 |   -0.25 1863 |   -6.66 1996 |  UNC Greensboro
2373  Paula Pique               =  -1.43      362  |   -0.42 1953 |   -1.01 2552 |   -2.30 1659 |  Cleveland St.
2374  Jessica Wangolo           =  -1.43      135  |   -0.67 2185 |   -0.77 2353 |  -20.31 2779 |  Le Moyne
2375  Ebba Zalamans             =  -1.44      178  |   -0.29 1820 |   -1.14 2662 |  -14.62 2524 |  West Florida
2376  Jalei Pillow              =  -1.44      230  |   +0.18 1377 |   -1.62 2905 |   -9.43 2219 |  FGCU
2377  Erika Mace                =  -1.44      331  |   -0.83 2313 |   -0.61 2215 |  -11.00 2313 |  San Jose St.
2378  Kenaya Klintman           =  -1.44      290  |   -0.91 2373 |   -0.54 2149 |  -16.00 2605 |  Georgia St.
2379  Tali Fa'i                 =  -1.44      132  |   -1.37 2706 |   -0.07 1668 |   -2.79 1694 |  Sacramento St.
2380  Malohni Warren            =  -1.45      167  |   -1.07 2495 |   -0.37 2011 |  -17.16 2659 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Hayden Kaut               =  -1.45      103  |   +0.09 1461 |   -1.53 2870 |  -11.21 2331 |  Montana
2382  Jazlyn Powell             =  -1.45       88  |   -0.59 2124 |   -0.86 2431 |  -21.41 2826 |  Lindenwood
2383  Kendall Lacoste           =  -1.45      130  |   -0.81 2303 |   -0.64 2244 |  -15.40 2571 |  West Florida
2384  Kaila Francis             =  -1.45      135  |   -1.68 2864 |   +0.23 1361 |  -13.46 2467 |  Colgate
2385  Niylia Wilkins            =  -1.45      135  |   -0.73 2235 |   -0.72 2306 |  -17.15 2657 |  Norfolk St.
2386  Kourtney Grossman         =  -1.46      217  |   -0.48 2009 |   -0.98 2525 |   -1.24 1576 |  Eastern Wash.
2387  Emily Monson              =  -1.46      194  |   -0.51 2042 |   -0.95 2499 |  -10.55 2289 |  Jacksonville St.
2388  Finley Kennedy            =  -1.46      268  |   -0.76 2257 |   -0.71 2298 |  -12.58 2412 |  West Florida
2389  Constanza Aravena         =  -1.46      179  |   -1.15 2549 |   -0.31 1939 |  -12.69 2420 |  Valparaiso
2390  Alondra Lizama            =  -1.47      102  |   -0.11 1643 |   -1.35 2766 |  -26.54 2983 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Mya Zaccagnini            =  -1.47      148  |   +0.21 1353 |   -1.68 2924 |  -12.14 2388 |  Iona
2392  Chelsea Dike              =  -1.47       93  |   -1.14 2542 |   -0.33 1960 |  -15.65 2586 |  East Carolina
2393  Laura Di Stefano          =  -1.47      158  |   -1.59 2821 |   +0.12 1474 |   +8.16  838 |  Tulsa
2394  Nevaeh Williams           =  -1.47      190  |   -1.52 2798 |   +0.05 1558 |  -20.91 2802 |  Central Mich.
2395  Maleyni Tolliver          =  -1.47      180  |   -0.49 2019 |   -0.98 2528 |  -15.82 2595 |  San Jose St.
2396  Kennedy Moore             =  -1.48      118  |   -0.73 2232 |   -0.75 2333 |  -16.54 2629 |  Montana
2397  Carley Hamilton           =  -1.48      132  |   -0.11 1639 |   -1.37 2774 |  -21.52 2830 |  McNeese
2398  Alanah Pooler             =  -1.48      189  |   -0.95 2403 |   -0.53 2145 |  -13.91 2488 |  Alabama St.
2399  Liana Salamone            =  -1.48      302  |   -1.31 2679 |   -0.17 1768 |  -12.05 2382 |  Central Conn. St.
2400  Tamia King                =  -1.49       89  |   -0.17 1693 |   -1.31 2746 |   +0.44 1461 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jessica Borders           =  -1.49      100  |   -0.79 2286 |   -0.69 2285 |  -21.71 2835 |  UTRGV
2402  Valerie Norwood           =  -1.49      114  |   -1.27 2651 |   -0.22 1827 |  -13.41 2464 |  New Mexico
2403  Macy Wike                 =  -1.49      113  |   +0.04 1499 |   -1.53 2869 |   -7.23 2042 |  USC Upstate
2404  Alma Rashelbach           =  -1.49      132  |   -2.07 3010 |   +0.58  991 |  -24.31 2925 |  Northern Ky.
2405  Tasha Chudy               =  -1.49      164  |   +0.28 1301 |   -1.77 2956 |  -14.06 2492 |  Lafayette
2406  Lexi Primus               =  -1.50      257  |   -0.37 1890 |   -1.12 2650 |  -14.00 2490 |  Lipscomb
2407  Mimi Moon                 =  -1.50      104  |   -0.99 2437 |   -0.51 2123 |  -11.86 2368 |  Cal St. Fullerton
2408  Summer Faleafa            =  -1.50      226  |   -1.51 2796 |   +0.01 1588 |  -10.08 2259 |  ULM
2409  Mya Cotto                 =  -1.50      280  |   -1.63 2840 |   +0.13 1448 |  -13.00 2441 |  Little Rock
2410  Londyn Walker             =  -1.50      219  |   -1.38 2715 |   -0.12 1710 |  -14.14 2496 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Shariah Baynes            =  -1.50      199  |   -0.94 2393 |   -0.57 2181 |   +0.68 1433 |  UMBC
2412  Madison Davis             =  -1.50      282  |   -0.35 1873 |   -1.16 2668 |   -5.88 1936 |  Western Ill.
2413  Talia Kemp                =  -1.50      262  |   -0.84 2316 |   -0.67 2263 |  -13.73 2475 |  Little Rock
2414  Braylee Winfrey           =  -1.51      232  |   -0.51 2034 |   -1.00 2545 |  -11.73 2365 |  SFA
2415  Noelia Mourino            =  -1.51      145  |   -0.97 2423 |   -0.54 2156 |   -1.84 1624 |  San Francisco
2416  Emma Kirby                =  -1.51      242  |   -1.30 2675 |   -0.21 1814 |  -10.76 2303 |  Sacred Heart
2417  Meg Lucas                 =  -1.52      347  |   -0.53 2053 |   -0.99 2533 |   -9.26 2213 |  Buffalo
2418  Yolanda Floyd             =  -1.52      204  |   -0.61 2134 |   -0.90 2464 |  -16.55 2630 |  Presbyterian
2419  Anyra Wilson              =  -1.52      286  |   -1.15 2555 |   -0.36 1997 |   -4.82 1855 |  Nicholls
2420  Jayci Allen               =  -1.52      303  |   -0.59 2121 |   -0.93 2480 |   -4.25 1819 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Tyra Robinson             =  -1.52      151  |   -1.32 2682 |   -0.20 1805 |  -11.48 2352 |  SIUE
2422  Graecyn Parahi            =  -1.52      205  |   -1.20 2596 |   -0.32 1955 |  -14.91 2542 |  UC Riverside
2423  Kristina Rakotobe         =  -1.52      202  |   -0.96 2414 |   -0.56 2175 |   -7.37 2054 |  UNC Greensboro
2424  Sydnie Rodriguez          =  -1.52      255  |   -0.79 2279 |   -0.74 2322 |  -11.61 2359 |  San Jose St.
2425  Brooklin Dailey           =  -1.53      261  |   -1.27 2650 |   -0.26 1880 |   -7.66 2076 |  Drake
2426  Amiyah Ferguson           =  -1.53      186  |   -2.30 3075 |   +0.76  837 |   -2.45 1671 |  Bethune-Cookman
2427  Emmanuelle Kaldjob        =  -1.53      158  |   -0.85 2334 |   -0.68 2271 |  -24.57 2933 |  Chicago St.
2428  Inés Monteagudo           =  -1.54      133  |   +0.07 1473 |   -1.60 2899 |  -12.61 2414 |  Boston U.
2429  Savannah Stoker           =  -1.54      253  |   +1.04  732 |   -2.58 3114 |  -12.02 2379 |  Utah Tech
2430  Catalina Roco             =  -1.54       87  |   -1.45 2754 |   -0.09 1684 |  -21.89 2838 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Mecca Alexander           =  -1.55      121  |   -0.99 2436 |   -0.56 2169 |  -23.80 2909 |  Cal Poly
2432  Hannah Moss               =  -1.55      163  |   -0.15 1669 |   -1.40 2788 |   +0.26 1476 |  Western Caro.
2433  Amina Traore              =  -1.55      292  |   -0.56 2080 |   -0.99 2535 |   -1.58 1604 |  Marquette
2434  Laniah Davis              =  -1.55      134  |   -1.16 2565 |   -0.38 2017 |  -11.42 2347 |  NIU
2435  Mackenzie Mori            =  -1.55       94  |   -1.02 2457 |   -0.53 2137 |  -20.75 2792 |  Maine
2436  Jenna Twedt               =  -1.55      209  |   +0.27 1314 |   -1.82 2971 |  -21.21 2817 |  UNI
2437  Kennedi Alexander         =  -1.55      205  |   -0.26 1781 |   -1.29 2736 |  -12.78 2426 |  Lamar University
2438  Kaylani Polk              =  -1.55      195  |   -0.63 2146 |   -0.92 2478 |  -15.99 2604 |  UC Riverside
2439  Anna Lassan               =  -1.56      136  |   -0.71 2222 |   -0.85 2420 |  -10.66 2295 |  Detroit Mercy
2440  Olivia Austin             =  -1.56      213  |   -2.28 3072 |   +0.72  872 |   -1.77 1618 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ryan Oldaker              =  -1.56      218  |   -1.36 2698 |   -0.21 1809 |   -8.51 2156 |  Marist
2442  Ana Zesati                =  -1.57      178  |   -0.53 2057 |   -1.03 2575 |  -10.18 2264 |  Manhattan
2443  Elise Hill                =  -1.57      183  |   -2.07 3009 |   +0.50 1067 |   -3.57 1760 |  SMU
2444  Brenae Jones-Grant        =  -1.57      215  |   -1.34 2690 |   -0.23 1843 |  -12.98 2437 |  Queens (NC)
2445  Zia-Daye Anderson         =  -1.57      311  |   +0.21 1358 |   -1.78 2959 |   -3.72 1775 |  Boise St.
2446  Molly Joyce               =  -1.58      296  |   -1.26 2644 |   -0.32 1956 |   +0.51 1453 |  South Dakota
2447  Audrey Bhesania           =  -1.58      186  |   -1.25 2635 |   -0.33 1964 |  -14.84 2537 |  Saint Mary's (CA)
2448  Gentry Baldwin            =  -1.58      383  |   -0.22 1743 |   -1.37 2771 |  -16.62 2632 |  Oral Roberts
2449  Carley Voce               =  -1.58       95  |   -1.36 2703 |   -0.22 1828 |  -17.82 2680 |  Lafayette
2450  Sini Luukkonen            =  -1.58      277  |   -0.30 1829 |   -1.28 2728 |  -15.01 2551 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Abby Duchscherer          =  -1.58      120  |   -0.49 2018 |   -1.09 2615 |  -19.13 2733 |  North Dakota
2452  Cassidy Gladney           =  -1.59      189  |   -0.47 1999 |   -1.11 2640 |  -15.07 2557 |  Jackson St.
2453  Mathis Dritz              =  -1.59       92  |   -0.92 2382 |   -0.67 2258 |  -10.41 2275 |  Columbia
2454  Erin Edmonds              =  -1.59      280  |   -1.02 2453 |   -0.57 2188 |   +0.91 1407 |  New Hampshire
2455  Devyn Quigley             =  -1.59      360  |   +0.31 1276 |   -1.90 2988 |  -17.79 2678 |  Penn St.
2456  Madison Bob               =  -1.59      212  |   -0.25 1770 |   -1.34 2760 |   -3.68 1770 |  George Mason
2457  Taylor Johnson            =  -1.59      134  |   -0.97 2424 |   -0.62 2229 |  -23.78 2908 |  Central Mich.
2458  Emilie Sorensen           =  -1.59      285  |   -1.07 2491 |   -0.52 2134 |   -6.09 1953 |  NIU
2459  Jesstynie Scott           =  -1.60      215  |   -1.15 2550 |   -0.44 2074 |   -9.13 2205 |  Longwood
2460  Diana Szakolczi           =  -1.60      227  |   -0.70 2213 |   -0.91 2465 |  -22.31 2861 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Addison Klosterbuer       =  -1.60      174  |   -1.01 2449 |   -0.59 2207 |  -14.90 2541 |  North Dakota
2462  Anya George               =  -1.60      272  |   -1.70 2875 |   +0.10 1500 |  -20.02 2769 |  Coppin St.
2463  Liv Blomkvist             =  -1.61      192  |   -1.12 2524 |   -0.48 2103 |  -14.81 2536 |  Wyoming
2464  Desi Taylor               =  -1.61      205  |   -1.02 2454 |   -0.59 2198 |  -20.41 2783 |  UMES
2465  Audrey Chen               =  -1.61      196  |   -0.65 2162 |   -0.97 2516 |   -9.98 2251 |  Cornell
2466  Keira Hudson              =  -1.61      206  |   -1.45 2752 |   -0.16 1755 |   -5.70 1923 |  USC Upstate
2467  Grecia Ferrer Leal        =  -1.61      311  |   -2.59 3111 |   +0.98  664 |   -4.60 1839 |  FIU
2468  Lilly Thomas              =  -1.61      240  |   +0.42 1191 |   -2.03 3022 |  -12.96 2436 |  Quinnipiac
2469  Juliana Aragon            =  -1.61      269  |   +0.57 1069 |   -2.18 3055 |   -6.40 1977 |  Cal St. Fullerton
2470  Mani Piljevic             =  -1.61      223  |   -0.88 2351 |   -0.74 2324 |   -9.00 2193 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Riley Milausnic           =  -1.62      113  |   -1.62 2834 |   +0.00 1606 |  -18.15 2694 |  UNC Asheville
2472  Kayla Solomon             =  -1.62      299  |   -1.24 2627 |   -0.39 2021 |   -1.58 1605 |  UMass Lowell
2473  Carlotta Cocuzza          =  -1.62      164  |   -0.63 2142 |   -1.00 2544 |   -9.76 2239 |  CSUN
2474  Anna Campanelli           =  -1.63      176  |   -2.10 3015 |   +0.47 1093 |  -18.77 2716 |  Kent St.
2475  Cristina Jones            =  -1.63      322  |   -0.24 1764 |   -1.38 2783 |   -3.51 1757 |  Seattle U
2476  Dakota Alston             =  -1.63       96  |   -1.14 2544 |   -0.48 2102 |  -29.49 3051 |  Morgan St.
2477  Kimora Berry              =  -1.63      122  |   -0.60 2130 |   -1.02 2562 |  -20.88 2799 |  Niagara
2478  Kayla Lee                 =  -1.63      117  |   -0.78 2271 |   -0.85 2422 |  -10.30 2270 |  Bethune-Cookman
2479  Fantasia James            =  -1.63      178  |   -1.54 2806 |   -0.09 1682 |  -10.26 2268 |  FIU
2480  Ava Miller                =  -1.63      104  |   -2.16 3033 |   +0.53 1042 |   -7.20 2037 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Laynee Torres-Kahapea     =  -1.64      299  |   -0.88 2356 |   -0.76 2342 |  -15.76 2591 |  Portland St.
2482  Nykira Arrington          =  -1.64      126  |   -1.41 2726 |   -0.23 1845 |  -16.63 2636 |  Queens (NC)
2483  Eva Love                  =  -1.64      152  |   -1.18 2581 |   -0.47 2090 |   -4.39 1827 |  Air Force
2484  N'Kiyah Burge             =  -1.65      108  |   -0.94 2397 |   -0.71 2299 |  -18.05 2689 |  UIW
2485  Makayla Minshall          =  -1.65      189  |   -0.67 2186 |   -0.98 2529 |  -16.88 2647 |  Queens (NC)
2486  Hailee Brennen            =  -1.65       99  |   -0.83 2314 |   -0.81 2392 |  -13.11 2449 |  IU Indy
2487  Olivia Grgicevich Lassey  =  -1.65      257  |   -1.10 2512 |   -0.55 2163 |   -8.71 2169 |  Manhattan
2488  Jameela James             =  -1.66      125  |   -0.96 2413 |   -0.70 2290 |   -7.76 2088 |  Saint Louis
2489  Denika Lightbourne        =  -1.66      256  |   -0.66 2177 |   -1.00 2547 |   -8.19 2128 |  FGCU
2490  Kiera Neal                =  -1.66      143  |   -1.16 2558 |   -0.51 2124 |   -7.19 2036 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Payton Rechlicz           =  -1.66      379  |   -0.66 2181 |   -1.00 2546 |   -7.94 2100 |  Milwaukee
2492  Charlese McClendon        =  -1.67      200  |   -1.14 2543 |   -0.53 2143 |  -14.58 2522 |  Alabama St.
2493  Petra Bozan               =  -1.68      323  |   -0.35 1874 |   -1.33 2756 |  -17.05 2650 |  Penn St.
2494  Nyaluak Dak               =  -1.68      146  |   -0.74 2241 |   -0.94 2492 |  -14.81 2535 |  Omaha
2495  Senoj Jones               =  -1.68      280  |   -1.77 2910 |   +0.09 1513 |  -12.52 2407 |  Little Rock
2496  Kamora Morgan             =  -1.68      244  |   -1.05 2476 |   -0.63 2240 |  -15.85 2596 |  Morehead St.
2497  Missy Nuku                =  -1.68      221  |   -2.26 3068 |   +0.57  994 |  -12.51 2405 |  Sacred Heart
2498  Kate McGinnis             =  -1.68      169  |   +0.04 1504 |   -1.72 2934 |  -12.18 2391 |  Belmont
2499  Olivia Smith              =  -1.69      308  |   -1.26 2648 |   -0.42 2054 |   -8.09 2121 |  IU Indy
2500  Mason Borcherding         =  -1.69      134  |   -0.85 2327 |   -0.84 2410 |   -8.35 2142 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Zoe Mesuch                =  -1.69      393  |   +0.41 1198 |   -2.10 3034 |   -7.52 2067 |  Navy
2502  Jordan Meulemans          =  -1.69      300  |   +0.04 1495 |   -1.74 2945 |   -5.31 1893 |  Marquette
2503  Jolie Bonderer            =  -1.69      203  |   -1.87 2954 |   +0.18 1407 |  -20.55 2787 |  Southeast Mo. St.
2504  Ashari Cassell            =  -1.70      164  |   -0.40 1931 |   -1.29 2740 |  -10.98 2310 |  Cal St. Fullerton
2505  Meegan Fahy               =  -1.70      266  |   -0.74 2246 |   -0.96 2505 |   -3.91 1793 |  Purdue Fort Wayne
2506  Elizaveta Filchagina      =  -1.71      106  |   -0.50 2029 |   -1.20 2697 |  -16.05 2609 |  Washington St.
2507  Stephanie Utomi           =  -1.71      299  |   -1.45 2750 |   -0.26 1879 |   -5.28 1891 |  Detroit Mercy
2508  Kailey Starks             =  -1.71      230  |   -0.54 2063 |   -1.17 2679 |   -9.10 2201 |  Western Mich.
2509  Dylan Swindle             =  -1.71      264  |   +0.22 1351 |   -1.93 2997 |   -7.43 2059 |  Cal St. Fullerton
2510  Kayla Stidham             =  -1.72      124  |   -1.16 2556 |   -0.56 2176 |   -7.71 2081 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Monica Williams           =  -1.72      179  |   -2.24 3065 |   +0.53 1039 |  -10.12 2261 |  Ohio
2512  Julia Hall                =  -1.72      270  |   -0.46 1985 |   -1.26 2722 |   -8.62 2161 |  IU Indy
2513  Leila Nunez               =  -1.73      342  |   -1.16 2561 |   -0.57 2180 |  -11.90 2372 |  LIU
2514  Carla Baguda              =  -1.73      116  |   -1.54 2805 |   -0.19 1795 |  -20.74 2791 |  Samford
2515  Rosalie Mercille          =  -1.73      314  |   -0.21 1736 |   -1.52 2860 |  -10.91 2306 |  Loyola Chicago
2516  Taler Thornton            =  -1.74      201  |   -1.15 2547 |   -0.59 2199 |  -15.01 2550 |  Jackson St.
2517  Zoe Richardson            =  -1.74      113  |   -1.76 2904 |   +0.02 1580 |  -12.48 2402 |  USC Upstate
2518  Kendall Mosley            =  -1.74       94  |   -1.06 2485 |   -0.68 2270 |  -12.96 2435 |  North Texas
2519  Ashanti Dias              =  -1.74      189  |   -0.67 2188 |   -1.07 2596 |  -21.02 2810 |  Long Beach St.
2520  Mildred Dibua             =  -1.75      262  |   -0.94 2394 |   -0.81 2385 |   -6.76 2006 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Genesis Harris            =  -1.75      195  |   -2.24 3063 |   +0.49 1077 |  -15.18 2561 |  Tennessee St.
2522  Taliah Martin             =  -1.75      106  |   -1.06 2480 |   -0.69 2287 |  -19.95 2768 |  Troy
2523  Aina Perez Mesquida       =  -1.75      198  |   -1.33 2686 |   -0.42 2056 |   -8.06 2114 |  Rider
2524  Kamrah Banks              =  -1.75      129  |   -1.52 2797 |   -0.24 1847 |  -23.57 2902 |  Penn St.
2525  Anise Geiger              =  -1.76      155  |   +0.58 1061 |   -2.34 3087 |  -30.63 3067 |  Delaware St.
2526  Meioshe Mason             =  -1.76      192  |   -0.69 2211 |   -1.07 2589 |  -18.50 2705 |  Eastern Ill.
2527  Ashley Buragas            =  -1.77      249  |   -0.85 2323 |   -0.92 2474 |  -18.51 2707 |  Le Moyne
2528  Karly Fischer             =  -1.77      213  |   -1.45 2751 |   -0.32 1951 |   -9.88 2244 |  Marist
2529  Kellyn Hunter             =  -1.77      128  |   -1.00 2445 |   -0.77 2350 |  -25.81 2968 |  Bellarmine
2530  Madeline Gibbs            =  -1.77      148  |   +0.02 1523 |   -1.79 2966 |   -5.12 1870 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Paulina Reichenauer       =  -1.78      102  |   -1.26 2643 |   -0.52 2132 |  -18.87 2722 |  Queens (NC)
2532  Samaria Taylor            =  -1.78       94  |   -1.39 2720 |   -0.39 2024 |  -29.26 3048 |  Morehead St.
2533  Jana Nogues               =  -1.78      343  |   -1.38 2712 |   -0.40 2040 |  -11.37 2343 |  Valparaiso
2534  Makylah Moore             =  -1.78      289  |   -0.38 1911 |   -1.40 2792 |  -18.85 2721 |  UMES
2535  Lily Espelet              =  -1.79      267  |   -0.80 2296 |   -0.98 2532 |  -14.69 2531 |  UT Martin
2536  Somah Kamara              =  -1.79      378  |   -0.66 2183 |   -1.12 2647 |  -13.40 2462 |  Tennessee St.
2537  Zoie Lofton               =  -1.79       94  |   -1.29 2668 |   -0.50 2111 |  -28.26 3024 |  Stetson
2538  Aaliyah Gayles            =  -1.79      278  |   -0.36 1880 |   -1.43 2805 |  -19.26 2735 |  Utah St.
2539  Haya Abdel Aal            =  -1.79      122  |   -1.48 2771 |   -0.31 1937 |  -28.66 3033 |  Bellarmine
2540  Rebecca Moors             =  -1.79      231  |   -0.34 1867 |   -1.45 2821 |  -11.23 2332 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Paula Acin                =  -1.79      144  |   -2.21 3049 |   +0.42 1147 |  -10.05 2257 |  FIU
2542  Liem Bastekar             =  -1.80       88  |   -1.18 2586 |   -0.62 2224 |  -29.76 3054 |  Niagara
2543  Charlotte Adams-Lopez     =  -1.80      323  |   -0.32 1845 |   -1.48 2842 |   -6.35 1973 |  Brown
2544  Monet Witherspoon         =  -1.80       87  |   -1.09 2501 |   -0.72 2302 |  -14.67 2528 |  Brown
2545  Keiryn McGuff             =  -1.80       93  |   -0.99 2438 |   -0.81 2388 |   -6.28 1969 |  San Francisco
2546  Pearson McVay             =  -1.81      114  |   -1.76 2903 |   -0.05 1648 |  -22.22 2857 |  Little Rock
2547  Feryal Defne Atli         =  -1.81      223  |   +0.19 1365 |   -2.00 3017 |   -9.46 2224 |  App State
2548  Maya Zilbershlag          =  -1.81      148  |   -1.04 2464 |   -0.77 2354 |   -1.52 1598 |  Purdue
2549  Ava Lamonica              =  -1.81      378  |   -1.47 2766 |   -0.34 1972 |   -9.73 2237 |  Buffalo
2550  Peyton Bradley            =  -1.81      217  |   -0.51 2039 |   -1.30 2742 |   -8.48 2152 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Mikaylah Manley           =  -1.81      120  |   -0.79 2280 |   -1.02 2563 |  -11.71 2364 |  Louisiana
2552  Janette Aarnio            =  -1.82      363  |   +0.41 1197 |   -2.23 3063 |  -18.54 2710 |  UTRGV
2553  Jayden Terry              =  -1.82      252  |   +0.48 1147 |   -2.30 3077 |  -16.03 2606 |  Wright St.
2554  Yonta Vaughn              =  -1.82      280  |   -0.43 1963 |   -1.39 2786 |  -29.05 3042 |  Morgan St.
2555  Bailey Breen              =  -1.82      133  |   -1.26 2641 |   -0.57 2184 |  -21.36 2823 |  Maine
2556  Trista Whitney            =  -1.83       96  |   -0.29 1808 |   -1.54 2875 |  -23.30 2895 |  UMES
2557  Riley Stoker              =  -1.83      106  |   -0.31 1832 |   -1.52 2856 |  -12.14 2389 |  App State
2558  Marckalia Celestine       =  -1.83      145  |   -1.66 2858 |   -0.16 1760 |   -7.98 2108 |  North Ala.
2559  Eszter Turi               =  -1.83      127  |   -0.85 2331 |   -0.98 2527 |  -28.94 3040 |  Saint Peter's
2560  MADDIE.PENNEY             =  -1.83      255  |   -0.86 2341 |   -0.98 2526 |  -15.63 2583 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kayla Lorenz              =  -1.83      221  |   -0.87 2346 |   -0.97 2517 |  -13.14 2451 |  San Jose St.
2562  Chrishawn Coleman         =  -1.83      295  |   -0.47 1994 |   -1.37 2775 |  -15.75 2589 |  Kansas City
2563  Ophir Weintraub           =  -1.84      145  |   -1.83 2935 |   -0.01 1611 |  -25.04 2951 |  FDU
2564  Dru Carlton               =  -1.84      265  |   +1.05  730 |   -2.89 3135 |  -23.07 2886 |  Morgan St.
2565  Angie Smith               =  -1.84      205  |   -1.46 2758 |   -0.38 2014 |  -13.88 2483 |  Oakland
2566  Kensley Feltner           =  -1.84      372  |   -0.37 1892 |   -1.47 2834 |  -13.72 2474 |  Morehead St.
2567  Lexi Castator             =  -1.84      210  |   -0.38 1904 |   -1.46 2830 |   -5.62 1916 |  USC Upstate
2568  Aeris Macon               =  -1.84      198  |   -0.96 2416 |   -0.88 2445 |  -20.23 2776 |  Grambling
2569  Olivia Young              =  -1.84      376  |   -1.58 2817 |   -0.27 1892 |   -5.69 1921 |  Brown
2570  Claudia Crespo Sanchez    =  -1.85      161  |   -1.12 2521 |   -0.73 2310 |  -25.46 2962 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Saniah Tyler              =  -1.85      225  |   -1.74 2893 |   -0.11 1701 |  -14.43 2514 |  Lindenwood
2572  NyAsia McKelvey           =  -1.85      230  |   -2.33 3083 |   +0.49 1079 |  -14.44 2518 |  Central Conn. St.
2573  Kaylin Jackson            =  -1.85      168  |   -1.72 2884 |   -0.13 1721 |   -4.12 1810 |  SMU
2574  Mya Crawford              =  -1.85      263  |   -1.05 2471 |   -0.80 2379 |  -11.03 2316 |  Drake
2575  Leah Middleton            =  -1.85      342  |   -0.37 1889 |   -1.48 2840 |   -6.63 1993 |  NIU
2576  Dalayja Hurt-Floyd        =  -1.85      174  |   -1.77 2912 |   -0.08 1678 |  -35.57 3114 |  Southern U.
2577  Kateri Poole              =  -1.85      151  |   -1.32 2684 |   -0.53 2141 |   +2.97 1246 |  Arkansas
2578  Chloe Gannon              =  -1.86      183  |   -0.40 1933 |   -1.46 2828 |  -17.92 2687 |  Southern Ind.
2579  Cece Bonner               =  -1.87      228  |   -0.49 2023 |   -1.37 2779 |  -12.12 2387 |  Oakland
2580  Danijela Kujovic          =  -1.87      176  |   -0.56 2081 |   -1.31 2744 |  -21.38 2824 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Kaylee Ward               =  -1.87      181  |   -0.15 1672 |   -1.72 2933 |  -20.94 2804 |  Oral Roberts
2582  Dalanna Carter            =  -1.87      290  |   -0.42 1945 |   -1.45 2825 |   -8.64 2162 |  Old Dominion
2583  Riley Rismiller           =  -1.87      202  |   -0.74 2243 |   -1.13 2656 |  -18.80 2720 |  Kent St.
2584  Page Greenburg            =  -1.87      148  |   -0.69 2206 |   -1.18 2682 |   -7.16 2034 |  Robert Morris
2585  Kailani Merrell           =  -1.87      120  |   -1.72 2887 |   -0.15 1743 |   -8.92 2185 |  George Mason
2586  Alli Harness              =  -1.87      117  |   -1.49 2782 |   -0.38 2015 |  -13.78 2480 |  Western Mich.
2587  Breayah Jefferson         =  -1.88      139  |   -0.88 2358 |   -0.99 2539 |  -22.35 2864 |  Morehead St.
2588  Layke Fields              =  -1.89      139  |   -2.29 3074 |   +0.41 1168 |   -9.44 2220 |  Mercyhurst
2589  Sophia Rampulla           =  -1.89      125  |   -0.75 2251 |   -1.14 2660 |  -15.85 2597 |  Milwaukee
2590  Mydrea Moore              =  -1.89      253  |   -1.59 2820 |   -0.31 1929 |  -17.03 2649 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ana Conde                 =  -1.90      150  |   -0.87 2345 |   -1.03 2573 |  -20.59 2789 |  Denver
2592  Brenna Rucker             =  -1.90      260  |   -1.74 2895 |   -0.16 1751 |  -14.33 2505 |  Lindenwood
2593  Zoe Guice                 =  -1.90      240  |   -0.59 2117 |   -1.31 2749 |  -18.44 2701 |  Eastern Mich.
2594  Amaya Harris              =  -1.90      227  |   -0.95 2405 |   -0.95 2502 |  -24.37 2927 |  N.C. Central
2595  Mikayla Parks             =  -1.90      268  |   -0.05 1583 |   -1.85 2976 |   +4.50 1117 |  Kansas St.
2596  Avery Knapp               =  -1.90      126  |   -0.88 2360 |   -1.02 2560 |  -25.00 2949 |  Cal Poly
2597  Lana Korićanac            =  -1.91      133  |   -1.15 2548 |   -0.76 2346 |  -19.18 2734 |  Eastern Ill.
2598  Chloe Donnell             =  -1.91      200  |   -0.47 2005 |   -1.44 2814 |  -23.97 2913 |  Northwestern St.
2599  Katie Ledden              =  -1.91       95  |   -1.68 2865 |   -0.23 1841 |  -18.70 2715 |  Sacred Heart
2600  Kamryn Grant              =  -1.92      205  |   -1.38 2708 |   -0.54 2153 |  -16.83 2646 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Jessica Woods             =  -1.92      337  |   -0.52 2047 |   -1.40 2794 |  -16.63 2633 |  Campbell
2602  Yasmine Djibril           =  -1.93      252  |   -1.64 2847 |   -0.28 1905 |  -12.73 2423 |  Canisius
2603  Tylissa Henderson         =  -1.93      247  |   -0.56 2076 |   -1.37 2777 |  -19.86 2766 |  Grambling
2604  London Gamble             =  -1.93      194  |   -1.28 2665 |   -0.65 2251 |  -16.76 2640 |  UC Riverside
2605  Isis Johnson-Musah        =  -1.93      175  |   -1.10 2511 |   -0.83 2405 |   -9.89 2245 |  Charlotte
2606  Amber Furch               =  -1.93      159  |   -0.63 2147 |   -1.30 2743 |  -22.54 2871 |  Long Beach St.
2607  Megan Campbell            =  -1.94      115  |   +0.06 1479 |   -2.00 3014 |  -16.39 2622 |  Wright St.
2608  Elliott Jessup            =  -1.94      149  |   -1.31 2677 |   -0.63 2242 |  -16.76 2642 |  Alabama St.
2609  Arlisha Boston            =  -1.95       99  |   -1.21 2600 |   -0.75 2330 |  -18.33 2700 |  Hampton
2610  Kylie Morris              =  -1.96      162  |   -0.74 2238 |   -1.23 2705 |  -16.52 2626 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Atreonia Garner           =  -1.96      110  |   -1.63 2836 |   -0.34 1973 |  -22.14 2849 |  Little Rock
2612  Sara Menendez             =  -1.97      103  |   -0.68 2198 |   -1.28 2730 |  -22.80 2877 |  Gardner-Webb
2613  Rayne Durant              =  -1.97      274  |   -1.27 2653 |   -0.70 2292 |   -7.72 2083 |  Howard
2614  Alexis Davis              =  -1.97      180  |   -2.15 3028 |   +0.18 1401 |  -15.57 2579 |  Norfolk St.
2615  Cece McNair               =  -1.97      182  |   -0.61 2132 |   -1.36 2768 |  -12.71 2421 |  Milwaukee
2616  Kyra Taylor               =  -1.97       98  |   -1.94 2963 |   -0.03 1634 |  -16.55 2631 |  Winthrop
2617  Avery Simmons             =  -1.97      122  |   -0.68 2197 |   -1.29 2733 |  -14.17 2498 |  Loyola Maryland
2618  Lexi Salazar              =  -1.97      221  |   -0.40 1932 |   -1.57 2887 |  -11.45 2349 |  American
2619  Kennedy Horton            =  -1.98      154  |   -0.96 2406 |   -1.02 2564 |  -21.60 2831 |  UT Martin
2620  Shaila Forman             =  -1.98      221  |   -0.85 2325 |   -1.13 2657 |  -16.08 2612 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Emily VanTimmeren         =  -1.98      164  |   -1.14 2538 |   -0.85 2423 |  -13.07 2447 |  Western Mich.
2622  Jayden Sonnenberg         =  -1.99       93  |   -0.91 2376 |   -1.07 2595 |  -23.68 2907 |  North Dakota
2623  Anna Becker               =  -1.99      283  |   -1.38 2710 |   -0.61 2213 |   -8.98 2191 |  Drake
2624  Dylande Innocent          =  -1.99      106  |   -0.19 1707 |   -1.80 2969 |  -23.80 2910 |  Presbyterian
2625  Kelsey Langston           =  -1.99      230  |   -2.22 3055 |   +0.23 1360 |  -11.69 2363 |  Cornell
2626  Jaela Smith               =  -1.99      133  |   -0.96 2417 |   -1.03 2571 |  -29.52 3052 |  Alcorn
2627  Tuana Coskun              =  -1.99      266  |   -1.58 2816 |   -0.42 2053 |   -8.40 2148 |  East Carolina
2628  Sarah Baker               =  -2.00      178  |   -1.38 2707 |   -0.62 2228 |   -9.91 2247 |  Youngstown St.
2629  Hailey Jackson            =  -2.00      269  |   -0.73 2234 |   -1.27 2724 |   -6.60 1990 |  UAB
2630  Elle Snyder               =  -2.00      253  |   -2.24 3064 |   +0.24 1339 |  -12.19 2393 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Azjah Reeves              =  -2.00      175  |   -0.90 2370 |   -1.10 2620 |  -19.84 2764 |  Presbyterian
2632  Brooke Paquette           =  -2.00      247  |   -1.07 2488 |   -0.94 2489 |  -18.56 2711 |  Stonehill
2633  Jawelle Daquin            =  -2.01      155  |   -1.82 2933 |   -0.18 1785 |  -27.37 3006 |  Central Mich.
2634  Maggie Hartwig            =  -2.01       92  |   -0.84 2317 |   -1.17 2676 |  -19.27 2737 |  South Dakota St.
2635  Jesslynn Jalomo           =  -2.01      172  |   -0.91 2378 |   -1.10 2617 |  -17.05 2651 |  UTRGV
2636  Nalah Smith               =  -2.02      189  |   -1.75 2898 |   -0.26 1891 |  -12.06 2383 |  Brown
2637  Olivia Poulivaati         =  -2.02      265  |   -0.46 1988 |   -1.56 2882 |  -13.26 2457 |  Nevada
2638  Reneyia Pickering         =  -2.02      223  |   -0.57 2102 |   -1.45 2820 |  -11.20 2329 |  Lafayette
2639  Comari Mitchell           =  -2.02      149  |   -2.36 3090 |   +0.33 1238 |   -9.39 2218 |  Hofstra
2640  Jayleen Jones             =  -2.03      261  |   -0.59 2119 |   -1.44 2813 |  -21.13 2814 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Tyla Heard                =  -2.03      314  |   -1.15 2553 |   -0.87 2441 |  -12.71 2422 |  Akron
2642  Katie Criswell            =  -2.03      218  |   -1.14 2540 |   -0.89 2450 |  -12.99 2439 |  Belmont
2643  Evelini Smith             =  -2.03      151  |   +0.09 1463 |   -2.12 3038 |   -8.21 2129 |  Oregon St.
2644  Ciona Wells               =  -2.03      199  |   -1.79 2921 |   -0.24 1859 |  -15.42 2572 |  North Dakota
2645  Acacia Hayes              =  -2.04      218  |   -1.53 2803 |   -0.50 2121 |  -22.48 2870 |  Utah St.
2646  Hannah Smith              =  -2.04      284  |   -0.32 1842 |   -1.72 2936 |  -12.91 2430 |  Troy
2647  Skyla Mastronardi         =  -2.04      127  |   -1.18 2584 |   -0.86 2434 |  -10.02 2253 |  William & Mary
2648  Kimora Fagan              =  -2.05      101  |   -0.41 1939 |   -1.63 2911 |  -21.39 2825 |  Kansas City
2649  Savannah Rowland          =  -2.05      158  |   -1.60 2827 |   -0.44 2071 |  -31.41 3078 |  Bellarmine
2650  Deniya Thornton           =  -2.05      210  |   -1.76 2907 |   -0.29 1911 |  -33.38 3095 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Paige Lofing              =  -2.05      191  |   -0.52 2048 |   -1.53 2866 |  -12.17 2390 |  Montana
2652  Yasmeen Brightwell        =  -2.05      119  |   -1.04 2462 |   -1.01 2556 |  -24.06 2916 |  Presbyterian
2653  Karson Martin             =  -2.05      390  |   -0.71 2218 |   -1.35 2762 |   -7.59 2072 |  Tennessee Tech
2654  Da'Naya Ross              =  -2.05      351  |   +0.15 1413 |   -2.20 3058 |  -20.06 2773 |  Grambling
2655  Karen Nimo                =  -2.05      311  |   -1.30 2672 |   -0.75 2341 |  -20.78 2795 |  Coppin St.
2656  Julia Webster             =  -2.05      178  |   -1.25 2640 |   -0.80 2376 |  -20.28 2778 |  Stonehill
2657  Adriana Blazquez          =  -2.05      271  |   -0.85 2328 |   -1.20 2696 |  -10.55 2288 |  SIUE
2658  Gia Powell                =  -2.05      284  |   -1.32 2683 |   -0.73 2316 |   -7.72 2082 |  Brown
2659  Kyra Webb                 =  -2.06      152  |   -1.80 2925 |   -0.26 1875 |  -12.40 2398 |  Hawaii
2660  Hayley Johnson            =  -2.06       88  |   -1.67 2861 |   -0.38 2018 |  -22.48 2869 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Tove Caesar               =  -2.06      259  |   -0.48 2011 |   -1.58 2889 |  -20.58 2788 |  Houston Christian
2662  Nandinkhusel Nyamjav      =  -2.06      294  |   +0.11 1441 |   -2.17 3052 |  -14.85 2538 |  Tennessee St.
2663  Jarius Powers             =  -2.06      211  |   -1.94 2964 |   -0.13 1720 |  -14.59 2523 |  Lindenwood
2664  Ava Stoller               =  -2.06      377  |   -1.05 2469 |   -1.02 2559 |  -17.59 2672 |  Eastern Ill.
2665  Janavia Gage              =  -2.06      119  |   -2.01 2986 |   -0.06 1659 |  -14.18 2499 |  Charlotte
2666  Fleur Gamal               =  -2.07      195  |   -1.49 2783 |   -0.57 2190 |  -15.02 2552 |  Colgate
2667  Ashantay Noble            =  -2.07      193  |   -2.23 3059 |   +0.16 1425 |  -17.47 2668 |  Queens (NC)
2668  Ndeye Sokhna Konteye      =  -2.08       96  |   -1.55 2809 |   -0.52 2135 |  -17.72 2677 |  Bethune-Cookman
2669  Maddie Kiper              =  -2.09      105  |   -2.21 3051 |   +0.12 1466 |  -24.26 2923 |  Kent St.
2670  Shun'teria Anumele        =  -2.09      117  |   -1.34 2694 |   -0.75 2331 |  -24.60 2935 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Hannah Wallace            =  -2.09      127  |   -1.46 2761 |   -0.63 2236 |  -16.67 2637 |  Sam Houston
2672  Kenedie Haruna            =  -2.09      196  |   -1.41 2730 |   -0.68 2275 |  -19.72 2763 |  Niagara
2673  Aaliyah Grant             =  -2.10      241  |   -1.75 2900 |   -0.34 1978 |  -26.63 2987 |  N.C. Central
2674  Kristen Johnson           =  -2.10      183  |   -0.86 2336 |   -1.24 2714 |  -18.78 2718 |  Florida A&M
2675  Saoirse Smart             =  -2.10       99  |   -1.41 2734 |   -0.69 2284 |  -25.34 2959 |  Presbyterian
2676  Abby Eller                =  -2.10      119  |   -1.66 2857 |   -0.44 2069 |  -21.45 2827 |  Wofford
2677  Ashley Childers           =  -2.11      175  |   -1.01 2448 |   -1.10 2625 |  -11.07 2320 |  Cornell
2678  Taniya Lawson             =  -2.11      210  |   -1.89 2957 |   -0.23 1840 |  -33.05 3094 |  Southern U.
2679  Avril Smith               =  -2.11      255  |   -0.41 1935 |   -1.71 2929 |  -12.55 2409 |  Omaha
2680  Shiloh Kalenga            =  -2.11      240  |   -0.32 1839 |   -1.80 2968 |  -18.31 2699 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Maddy Rendall             =  -2.12       97  |   -0.10 1625 |   -2.02 3018 |  -17.40 2665 |  West Florida
2682  Lauren Gerken             =  -2.13      302  |   -0.39 1920 |   -1.74 2946 |   -6.26 1966 |  Bowling Green
2683  Maddie Vejsicky           =  -2.13      242  |   -0.76 2258 |   -1.37 2778 |  -14.42 2513 |  Valparaiso
2684  Arene Iyekekpolor         =  -2.13      110  |   -1.11 2519 |   -1.02 2558 |  -30.74 3069 |  Alcorn
2685  Elise Jaeger              =  -2.14      268  |   -0.57 2095 |   -1.57 2888 |  -19.61 2756 |  UNI
2686  Riley Talbert             =  -2.14      248  |   -0.61 2137 |   -1.53 2862 |  -14.68 2529 |  Kennesaw St.
2687  Kristen Kelly             =  -2.14      312  |   -1.56 2810 |   -0.59 2201 |  -19.30 2740 |  Merrimack
2688  Draya Wacker              =  -2.15      111  |   -0.40 1928 |   -1.75 2949 |  -11.57 2357 |  Weber St.
2689  Rachel Griffin            =  -2.15      132  |   -1.72 2886 |   -0.43 2061 |  -21.01 2807 |  Alabama St.
2690  Sidney Smith              =  -2.15      142  |   -0.57 2090 |   -1.59 2892 |  -14.80 2534 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Sophie Alexander          =  -2.15       94  |   -2.03 2993 |   -0.12 1714 |  -13.89 2484 |  Bowling Green
2692  Summer Henderson          =  -2.15       96  |   -1.68 2862 |   -0.47 2094 |  -20.85 2798 |  Winthrop
2693  Carla Subirats            =  -2.15      226  |   -2.23 3060 |   +0.08 1528 |   -7.07 2027 |  UMass Lowell
2694  Falon Bedke               =  -2.16       92  |   -2.47 3095 |   +0.31 1262 |   -8.29 2137 |  Chattanooga
2695  Adlee Blacklock           =  -2.16      321  |   -0.73 2231 |   -1.43 2811 |  -12.63 2417 |  San Jose St.
2696  McKayla Miller            =  -2.16      289  |   -1.21 2608 |   -0.95 2500 |  -15.47 2573 |  Lipscomb
2697  Mya Alston                =  -2.16      162  |   -0.57 2100 |   -1.59 2895 |  -15.70 2588 |  Quinnipiac
2698  Ne'vaeh Buntley           =  -2.17      204  |   -0.49 2020 |   -1.68 2921 |  -15.98 2603 |  Jackson St.
2699  Kyera Thornsbury          =  -2.17      201  |   -0.56 2083 |   -1.61 2901 |  -12.76 2425 |  Jacksonville St.
2700  Raegan Starks             =  -2.17      268  |   -1.05 2475 |   -1.12 2648 |  -13.09 2448 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Nevaeh Dickman            =  -2.17      407  |   -1.01 2447 |   -1.16 2672 |  -17.49 2669 |  Eastern Ill.
2702  Olivia Johnson            =  -2.17      148  |   -2.22 3056 |   +0.05 1555 |  -18.49 2704 |  UNC Asheville
2703  Lily Esparza              =  -2.18      108  |   -1.21 2603 |   -0.96 2515 |  -26.99 2999 |  Denver
2704  Olivia Smith              =  -2.18      358  |   -0.66 2174 |   -1.52 2857 |  -15.76 2590 |  UT Martin
2705  Madisyn Moore-Nicholson   =  -2.18      158  |   -1.29 2670 |   -0.89 2456 |  -15.11 2560 |  American
2706  Jordyn Coleman            =  -2.19      113  |   -1.44 2745 |   -0.75 2337 |  -18.78 2719 |  Delaware
2707  Cadence Dykstra           =  -2.20      277  |   -2.15 3029 |   -0.05 1644 |  -14.56 2520 |  Lindenwood
2708  Kaliya Perry              =  -2.20      266  |   -0.92 2383 |   -1.28 2729 |  -20.93 2803 |  UMES
2709  Lakresha Edwards          =  -2.21      357  |   -1.41 2728 |   -0.81 2383 |   -1.59 1608 |  Fordham
2710  Makayla Roberson          =  -2.21      264  |   -1.25 2637 |   -0.96 2511 |  -13.89 2486 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Voldie Basana             =  -2.22      143  |   -1.94 2965 |   -0.28 1903 |  -15.50 2575 |  Providence
2712  Laura Vera Ramirez        =  -2.22      321  |   -1.53 2802 |   -0.68 2276 |   -9.69 2236 |  New Haven
2713  Sumayah McIntosh          =  -2.22      117  |   -2.04 2998 |   -0.18 1779 |  -23.97 2914 |  Alabama A&M
2714  Alia Cordone              =  -2.22      101  |   -2.08 3011 |   -0.14 1739 |  -10.21 2266 |  New Hampshire
2715  Ane Valle                 =  -2.22      284  |   -1.86 2948 |   -0.37 2001 |  -12.08 2385 |  FDU
2716  Kamryn McLaurin           =  -2.23      215  |   -1.84 2941 |   -0.39 2020 |  -22.01 2843 |  UTRGV
2717  ALEX.CROUSE               =  -2.23      202  |   -0.78 2272 |   -1.45 2819 |  -14.40 2510 |  SFA
2718  Maya Summerville          =  -2.23      128  |   -1.75 2897 |   -0.48 2101 |  -13.43 2465 |  Northeastern
2719  Paris Bass                =  -2.23      125  |   -1.99 2978 |   -0.24 1850 |  -24.59 2934 |  Chicago St.
2720  Dresha Moore              =  -2.23      291  |   -1.09 2505 |   -1.14 2658 |  -17.82 2681 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kyori Lloyd               =  -2.23      113  |   -1.48 2773 |   -0.75 2340 |  -23.22 2891 |  UC Riverside
2722  Mariah Hardy              =  -2.24      154  |   -1.59 2822 |   -0.65 2250 |  -10.83 2305 |  Bucknell
2723  Persais Williams          =  -2.24      182  |   -1.46 2757 |   -0.78 2363 |  -20.46 2785 |  Florida A&M
2724  Mariah Jones              =  -2.24      125  |   -0.89 2364 |   -1.35 2764 |  -27.28 3004 |  Delaware St.
2725  Ana Oliveira Dias         =  -2.24      204  |   -0.68 2196 |   -1.56 2884 |  -20.14 2774 |  Georgia St.
2726  Chasity Wilson            =  -2.24      191  |   -1.39 2718 |   -0.85 2427 |  -25.14 2954 |  UMES
2727  Mia Jordan                =  -2.24      167  |   -1.79 2924 |   -0.45 2076 |  -13.15 2452 |  Fla. Atlantic
2728  Venla Ulander             =  -2.25      186  |   -1.62 2833 |   -0.63 2238 |  -15.10 2559 |  North Ala.
2729  Ava Black                 =  -2.25      316  |   -1.05 2474 |   -1.20 2694 |  -17.51 2670 |  Penn St.
2730  Dezuray McGill            =  -2.25      157  |   -1.63 2837 |   -0.63 2234 |  -12.20 2395 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Simran Williams           =  -2.26      108  |   -1.76 2906 |   -0.50 2112 |  -37.43 3130 |  Morgan St.
2732  Kiara Williams            =  -2.26      215  |   -1.27 2655 |   -0.99 2534 |  -14.09 2495 |  La Salle
2733  Jayda Maves               =  -2.26      261  |   -1.79 2922 |   -0.47 2095 |  -14.67 2527 |  North Dakota
2734  Imani Warren              =  -2.27      266  |   -1.83 2938 |   -0.44 2066 |   -4.02 1800 |  UTEP
2735  Madison Watts             =  -2.27      236  |   -1.30 2674 |   -0.97 2521 |  -25.36 2960 |  Northern Ariz.
2736  Jakyra Jackson            =  -2.27      209  |   -0.77 2266 |   -1.50 2851 |  -24.14 2919 |  Ark.-Pine Bluff
2737  Miracle Akpotayobo        =  -2.27       87  |   -1.74 2890 |   -0.54 2151 |  -31.17 3075 |  Alabama A&M
2738  Arissa Jenkins            =  -2.28       97  |   -1.04 2465 |   -1.24 2713 |  -22.14 2850 |  Kennesaw St.
2739  Hailey Smith              =  -2.28      218  |   -1.45 2755 |   -0.82 2400 |  -13.77 2478 |  IU Indy
2740  Josefine Enander          =  -2.28      197  |   -0.91 2375 |   -1.37 2776 |  -13.26 2458 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Sana'a Garrett            =  -2.28      218  |   -1.43 2744 |   -0.85 2425 |  -17.17 2660 |  Norfolk St.
2742  Teresa Kiewiet            =  -2.28      170  |   -1.69 2872 |   -0.59 2204 |  -15.18 2562 |  Lafayette
2743  Stella Sgro               =  -2.29      128  |   -1.86 2950 |   -0.42 2058 |  -33.41 3096 |  Wagner
2744  Molly Corcoran            =  -2.29      105  |   -0.55 2071 |   -1.74 2947 |  -20.04 2771 |  Colgate
2745  Kailee Beaudion-Foliaki   =  -2.29      201  |   -0.27 1787 |   -2.03 3019 |   -8.10 2122 |  Northeastern
2746  Stella Allison            =  -2.29      257  |   -2.18 3041 |   -0.12 1708 |  -21.96 2841 |  Northwestern St.
2747  Hana Predojevic           =  -2.30      282  |   +0.43 1180 |   -2.72 3125 |  -19.01 2729 |  Campbell
2748  Kailani Lindsey           =  -2.30      197  |   -1.29 2671 |   -1.01 2550 |   -7.50 2063 |  Eastern Ky.
2749  Mariah Knight             =  -2.30      151  |   -1.40 2723 |   -0.90 2462 |  -27.35 3005 |  Georgia St.
2750  Jada Bates                =  -2.31      238  |   -1.17 2569 |   -1.14 2659 |  -14.14 2497 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Sophie Buzzard            =  -2.31      237  |   -1.18 2583 |   -1.13 2654 |   -5.22 1883 |  Seattle U
2752  Gemma Wichmann            =  -2.31      208  |   -1.76 2902 |   -0.56 2171 |  -14.71 2532 |  Loyola Chicago
2753  Jade Hamilton-Gill        =  -2.32      160  |   -1.07 2496 |   -1.24 2717 |  -30.08 3062 |  Chicago St.
2754  Jaida Cameron             =  -2.32      181  |   -1.06 2482 |   -1.26 2720 |  -22.63 2873 |  UMES
2755  Alexa Washington          =  -2.32      213  |   -1.28 2661 |   -1.04 2578 |   -7.96 2106 |  North Florida
2756  Madison Butcher           =  -2.32      116  |   -1.37 2705 |   -0.96 2506 |  -29.80 3056 |  Cal Poly
2757  Sille-Liis Mölder         =  -2.33      152  |   -1.54 2804 |   -0.79 2369 |  -17.89 2686 |  A&M-Corpus Christi
2758  Kylani Rookstool          =  -2.33      370  |   -0.27 1788 |   -2.07 3025 |  -16.96 2648 |  Utah St.
2759  Iriona Gravley            =  -2.34      157  |   -0.93 2390 |   -1.40 2793 |  -24.68 2939 |  FDU
2760  Tanavia Turpin            =  -2.34      303  |   -2.00 2981 |   -0.33 1971 |  -11.78 2366 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Alyssa Bowen              =  -2.34      143  |   -0.92 2380 |   -1.42 2803 |  -19.57 2755 |  Utah Tech
2762  Oliwia Pelka              =  -2.34      268  |   -0.64 2155 |   -1.70 2927 |  -15.49 2574 |  Eastern Mich.
2763  Simone Lewis              =  -2.34      118  |   -1.02 2455 |   -1.32 2755 |  -19.12 2732 |  Holy Cross
2764  Kendall Sneed             =  -2.34      248  |   -1.23 2625 |   -1.11 2631 |   -9.60 2229 |  East Carolina
2765  Braelynn Barnett          =  -2.34      125  |   -1.41 2729 |   -0.93 2485 |  -11.06 2319 |  San Diego
2766  Kyleigh Brown             =  -2.35      326  |   -0.42 1957 |   -1.92 2993 |  -17.14 2656 |  Portland St.
2767  Natiah Nelson             =  -2.35      233  |   -1.51 2795 |   -0.83 2409 |   -7.95 2102 |  Toledo
2768  Cristen Carter            =  -2.35      229  |   -1.84 2940 |   -0.51 2129 |  -22.05 2845 |  Penn St.
2769  Anistan Leu               =  -2.35      171  |   -1.41 2727 |   -0.94 2493 |  -16.09 2614 |  Omaha
2770  Gianna Nichols            =  -2.35      275  |   -0.56 2089 |   -1.79 2963 |  -19.52 2754 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Claire Gregwer            =  -2.35      358  |   -0.85 2332 |   -1.50 2849 |   -4.92 1863 |  Purdue Fort Wayne
2772  Candela Garcia-Escribano  =  -2.35      329  |   -2.74 3121 |   +0.39 1183 |  -18.14 2693 |  Stetson
2773  Liz Udeze                 =  -2.35      138  |   -0.10 1629 |   -2.25 3071 |  -17.34 2663 |  Hawaii
2774  Dianna Blake              =  -2.36      169  |   -1.85 2947 |   -0.50 2120 |  -34.95 3111 |  N.C. Central
2775  Ryan Davis                =  -2.36      174  |   -1.24 2629 |   -1.12 2652 |  -19.12 2731 |  Queens (NC)
2776  Asiah Baxter              =  -2.36      181  |   -1.25 2636 |   -1.11 2637 |  -13.29 2459 |  Ohio
2777  Avani Tella               =  -2.37      179  |   -2.91 3138 |   +0.54 1027 |   -4.91 1862 |  Mercer
2778  Dariasia Pitts            =  -2.37      212  |   -2.07 3008 |   -0.30 1924 |  -17.41 2666 |  UNC Asheville
2779  Lily Deng Lual            =  -2.37      104  |   -1.91 2960 |   -0.46 2083 |  -36.57 3124 |  Niagara
2780  Suzane Wembandjonga       =  -2.37       91  |   -1.29 2667 |   -1.09 2611 |  -26.72 2990 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kate Donovan              =  -2.38      216  |   -1.46 2756 |   -0.92 2475 |   -4.07 1804 |  NJIT
2782  Kendall Dykstra           =  -2.38      190  |   -0.80 2293 |   -1.58 2890 |  -16.05 2607 |  Utah Tech
2783  Delora Pricop             =  -2.38      102  |   -0.71 2220 |   -1.67 2920 |  -35.57 3115 |  Northwestern St.
2784  Ysabella Von Seipler      =  -2.38      148  |   -0.85 2321 |   -1.53 2871 |  -28.65 3032 |  Cal Poly
2785  Hannah Richardson         =  -2.38      119  |   -0.73 2237 |   -1.65 2915 |  -24.37 2928 |  Lipscomb
2786  Peyton Wohlford           =  -2.38      140  |   -1.48 2769 |   -0.91 2468 |  -19.26 2736 |  Wyoming
2787  Sumer Lee                 =  -2.38      199  |   -1.21 2599 |   -1.18 2684 |  -22.18 2855 |  Cal Poly
2788  Tahjae Hawes              =  -2.39      141  |   -0.76 2259 |   -1.63 2910 |  -13.24 2456 |  Bethune-Cookman
2789  Amarah Streiff            =  -2.39      225  |   -0.88 2353 |   -1.51 2854 |  -14.31 2504 |  Colgate
2790  Amaris Timmons            =  -2.39      107  |   -1.48 2770 |   -0.92 2473 |  -15.54 2576 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Madison Johnson           =  -2.40      231  |   -2.34 3086 |   -0.06 1655 |  -20.79 2796 |  CSU Bakersfield
2792  Bella Edwards             =  -2.40       91  |   -0.91 2372 |   -1.49 2846 |  -25.02 2950 |  Kansas City
2793  Gracie Kelsey             =  -2.40      204  |   -0.07 1606 |   -2.33 3082 |  -12.95 2433 |  New Mexico
2794  Haylie Adamski            =  -2.40      272  |   -1.79 2919 |   -0.62 2225 |  -11.96 2377 |  Lafayette
2795  Hana Abdel Aal            =  -2.41      176  |   -0.92 2379 |   -1.49 2844 |  -28.64 3031 |  Bellarmine
2796  Erica Hall                =  -2.41      234  |   -0.50 2025 |   -1.92 2991 |  -11.93 2374 |  Mercyhurst
2797  Kyla Hayes                =  -2.41      229  |   -0.39 1915 |   -2.03 3020 |   -5.22 1881 |  St. Bonaventure
2798  Irene Asensio Mañosa      =  -2.42      132  |   -1.38 2709 |   -1.04 2581 |  -17.34 2662 |  Ohio
2799  Kayla Hopson              =  -2.42      260  |   -0.66 2179 |   -1.77 2954 |  -13.93 2489 |  Quinnipiac
2800  Haley Poser               =  -2.43      251  |   -1.25 2634 |   -1.18 2681 |  -12.09 2386 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Lila Posthuma             =  -2.43      228  |   -0.76 2260 |   -1.67 2916 |   -8.57 2157 |  Bradley
2802  Taylor Swanson            =  -2.44      174  |   -1.77 2908 |   -0.67 2267 |  -19.69 2761 |  UC Riverside
2803  Kaitlyn Adams             =  -2.44      258  |   -1.48 2772 |   -0.96 2512 |  -34.09 3104 |  Texas Southern
2804  Avary Brewer              =  -2.44       99  |   -1.72 2880 |   -0.73 2311 |  -26.70 2989 |  Samford
2805  Shayla Cordis             =  -2.44      139  |   -1.13 2527 |   -1.32 2751 |  -28.45 3027 |  Northern Ariz.
2806  Celina Vilcinskas         =  -2.45      172  |   -2.49 3099 |   +0.04 1566 |  -26.10 2976 |  Charleston So.
2807  Lilly Amor                =  -2.45      279  |   +0.53 1106 |   -2.98 3143 |   -5.16 1873 |  San Diego
2808  Mariah Reed-Jones         =  -2.45      191  |   -1.34 2693 |   -1.11 2629 |  -24.78 2946 |  Mississippi Val.
2809  Lina Fimbo                =  -2.46      253  |   -1.12 2520 |   -1.34 2761 |  -23.67 2906 |  UTRGV
2810  Mireia Mustaros           =  -2.46      297  |   -1.47 2764 |   -1.00 2542 |  -21.46 2828 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Yazmin Edwards            =  -2.47      148  |   -2.51 3102 |   +0.04 1561 |  -11.00 2312 |  UMass Lowell
2812  Aretha Linger             =  -2.47      226  |   -1.02 2452 |   -1.46 2827 |  -20.05 2772 |  Presbyterian
2813  Payton Dunbar             =  -2.47      214  |   -0.65 2168 |   -1.82 2974 |  -11.87 2370 |  Providence
2814  Lanae Riley               =  -2.49      289  |   -0.40 1930 |   -2.09 3029 |  -17.07 2653 |  Morehead St.
2815  Myla Benton               =  -2.49      138  |   -0.97 2420 |   -1.52 2859 |  -11.54 2354 |  Temple
2816  Taylor Donaldson          =  -2.49      241  |   -1.20 2594 |   -1.29 2737 |  -16.63 2635 |  Wyoming
2817  Jolie Mantz               =  -2.50      208  |   -1.98 2974 |   -0.52 2133 |  -19.36 2748 |  South Alabama
2818  Nyodie Guerard            =  -2.50      294  |   -2.51 3103 |   +0.01 1598 |  -26.54 2982 |  Mount St. Mary's
2819  Keanna Coburn             =  -2.50      154  |   -1.50 2790 |   -1.00 2548 |  -26.61 2986 |  Mississippi Val.
2820  Lauren Hillesheim         =  -2.50       96  |   -0.38 1909 |   -2.12 3039 |  -25.72 2965 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Sydney Pettis             =  -2.51      109  |   -1.70 2878 |   -0.80 2380 |  -42.82 3151 |  Texas Southern
2822  Kailee Bransford          =  -2.51      169  |   -1.66 2856 |   -0.85 2419 |  -19.32 2741 |  Akron
2823  Hillary Offing            =  -2.51      170  |   -1.09 2504 |   -1.42 2799 |  -16.82 2644 |  Valparaiso
2824  Giselle Dogan             =  -2.52      132  |   -1.05 2477 |   -1.47 2833 |  -19.34 2745 |  SIUE
2825  Alexa Hocevar             =  -2.52      300  |   -0.73 2236 |   -1.79 2961 |   -5.71 1926 |  Cleveland St.
2826  Sara Basaran              =  -2.52      274  |   -1.05 2472 |   -1.47 2837 |  -22.44 2867 |  Northern Ky.
2827  Victoria Baker            =  -2.52      342  |   -0.78 2270 |   -1.74 2948 |  -15.90 2601 |  Denver
2828  Chazlyn Dettor            =  -2.53      183  |   -1.06 2483 |   -1.46 2832 |  -23.59 2903 |  UTRGV
2829  Jade Brown                =  -2.53      201  |   -2.39 3092 |   -0.14 1738 |  -14.87 2539 |  Omaha
2830  Kylah Silver              =  -2.53      222  |   -1.99 2977 |   -0.54 2155 |   -9.96 2249 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Emmanuelle Broude         =  -2.53      153  |   -1.42 2739 |   -1.11 2634 |  -21.09 2812 |  Wofford
2832  London Harris             =  -2.54      167  |   -1.48 2774 |   -1.06 2585 |  -17.64 2673 |  North Dakota
2833  Tre'Miyah Berry           =  -2.55      152  |   -1.92 2961 |   -0.62 2232 |  -19.52 2753 |  UNC Asheville
2834  Simone Pugh-Greaves       =  -2.55      100  |   -2.34 3084 |   -0.21 1822 |  -24.61 2936 |  New Haven
2835  Danyelle London           =  -2.56       94  |   -1.64 2844 |   -0.91 2470 |  -10.51 2283 |  UIC
2836  Teagan Colvin             =  -2.56      319  |   -1.35 2697 |   -1.21 2698 |  -18.08 2690 |  Portland St.
2837  Remy Hearn                =  -2.56      195  |   -1.70 2879 |   -0.86 2432 |  -26.74 2992 |  Houston Christian
2838  Ana Milanovic             =  -2.56      138  |   -1.81 2930 |   -0.75 2339 |  -11.07 2321 |  LMU (CA)
2839  Tyra Taylor               =  -2.57      222  |   -1.45 2748 |   -1.12 2645 |  -23.34 2896 |  Ark.-Pine Bluff
2840  Jailyn Williams           =  -2.57      260  |   -2.12 3018 |   -0.45 2075 |   -5.21 1879 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Aitana Rosello Lopez      =  -2.57       91  |   -1.42 2737 |   -1.15 2666 |  -30.12 3063 |  Utah St.
2842  Summer Davis              =  -2.57      289  |   -1.74 2891 |   -0.83 2407 |  -23.80 2911 |  Central Mich.
2843  Peyton Olufson            =  -2.57      116  |   -0.79 2278 |   -1.79 2964 |  -10.35 2272 |  Saint Louis
2844  Sol Depetris              =  -2.57      162  |   -0.19 1719 |   -2.38 3092 |  -15.31 2566 |  Bowling Green
2845  CC Quigley                =  -2.58      109  |   -2.06 3006 |   -0.52 2131 |  -23.12 2888 |  Lipscomb
2846  Hannah Fields             =  -2.58      262  |   -1.65 2850 |   -0.94 2486 |  -22.97 2883 |  Houston Christian
2847  Niveya Henley             =  -2.59      202  |   -0.30 1825 |   -2.29 3075 |  -19.63 2759 |  Saint Mary's (CA)
2848  Frode Flos van der Schans =  -2.60      116  |   -2.21 3052 |   -0.39 2027 |  -19.61 2757 |  FIU
2849  Nisaa Muhammad            =  -2.60      119  |   -1.55 2808 |   -1.05 2584 |  -13.03 2445 |  UT Arlington
2850  Kambili Nelson            =  -2.61      142  |   -1.34 2689 |   -1.27 2723 |  -26.93 2998 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Sydney Piekny             =  -2.61      231  |   -0.85 2324 |   -1.77 2953 |  -17.13 2655 |  North Dakota
2852  Carlota Rey Martinez      =  -2.62      108  |   -2.09 3012 |   -0.52 2136 |  -15.61 2581 |  Bradley
2853  Mya Mayberry              =  -2.62      110  |   -1.18 2580 |   -1.44 2816 |  -19.42 2749 |  North Florida
2854  Anna Rodgers              =  -2.63      234  |   -1.94 2967 |   -0.69 2283 |  -26.24 2979 |  Bellarmine
2855  Lauren Walker             =  -2.63      134  |   -1.15 2546 |   -1.49 2843 |  -25.16 2955 |  UNI
2856  Allia von Schlegell       =  -2.64      348  |   -0.96 2418 |   -1.68 2922 |  -12.54 2408 |  Valparaiso
2857  Caroline Eaglin           =  -2.65      183  |   -1.62 2835 |   -1.03 2572 |  -24.66 2938 |  Northern Ky.
2858  Johari Hall               =  -2.66      127  |   -0.96 2410 |   -1.70 2926 |  -20.60 2790 |  Lafayette
2859  Rylan Buschell            =  -2.66      224  |   -2.38 3091 |   -0.27 1900 |  -27.43 3009 |  Central Mich.
2860  Maria Kealy               =  -2.66      197  |   -0.28 1798 |   -2.38 3094 |  -15.81 2593 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Ava Thomas                =  -2.67      209  |   -0.80 2287 |   -1.87 2984 |  -15.60 2580 |  Quinnipiac
2862  Nicole Willardson         =  -2.68      206  |   -0.90 2365 |   -1.78 2960 |   -6.72 2002 |  Weber St.
2863  Amber Howard              =  -2.68      231  |   -1.18 2585 |   -1.50 2848 |  -21.88 2837 |  Coppin St.
2864  Amira Ofunniyin           =  -2.68      154  |   -2.17 3040 |   -0.51 2127 |  -21.32 2822 |  Gardner-Webb
2865  Laia Monclova             =  -2.69      354  |   -1.56 2814 |   -1.12 2651 |  -16.05 2610 |  Denver
2866  Kailey Kalet              =  -2.69      194  |   -0.96 2407 |   -1.73 2941 |  -11.91 2373 |  Loyola Maryland
2867  Aaliyah Broadus           =  -2.70      160  |   -1.58 2819 |   -1.11 2638 |  -11.19 2328 |  Wichita St.
2868  Claudia Marina Gonzalez   =  -2.70      230  |   -1.14 2541 |   -1.56 2883 |  -22.16 2853 |  Merrimack
2869  Kayla Martin              =  -2.71      205  |   -2.21 3054 |   -0.50 2115 |  -20.34 2780 |  Gardner-Webb
2870  Mimi Lazarevic            =  -2.72       99  |   -0.93 2387 |   -1.79 2965 |  -28.09 3021 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Natalia Williams          =  -2.72      172  |   -0.36 1881 |   -2.36 3090 |  -13.01 2443 |  Indiana St.
2872  Madison Bush-Lewis        =  -2.73      246  |   -2.64 3113 |   -0.09 1686 |  -11.47 2350 |  Winthrop
2873  Eryn McKinzie             =  -2.73      234  |   -1.35 2695 |   -1.39 2784 |  -26.90 2996 |  Southeastern La.
2874  Paris Locke               =  -2.73      235  |   -1.60 2825 |   -1.13 2655 |  -14.96 2546 |  N.C. A&T
2875  Konstantina Mantziori     =  -2.74      189  |   -1.43 2743 |   -1.31 2747 |  -18.48 2703 |  Lindenwood
2876  Iva Medugorac             =  -2.74      302  |   -1.69 2873 |   -1.05 2583 |  -21.27 2820 |  Charleston So.
2877  Meja Jägerskog            =  -2.75      111  |   -0.55 2074 |   -2.20 3056 |  -14.09 2493 |  Vermont
2878  Maya Anderson             =  -2.75      245  |   -1.65 2851 |   -1.10 2626 |  -11.14 2325 |  Detroit Mercy
2879  Naima Diawara             =  -2.76      285  |   -1.21 2607 |   -1.54 2877 |   -8.33 2141 |  Detroit Mercy
2880  Laura Martinez            =  -2.77      206  |   -0.43 1958 |   -2.34 3086 |  -22.16 2851 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Katarina Veljovic         =  -2.77      216  |   -1.46 2760 |   -1.31 2745 |  -27.40 3007 |  Niagara
2882  Olivia Borsutzki          =  -2.77      252  |   -2.32 3081 |   -0.45 2077 |  -23.14 2889 |  Merrimack
2883  Evelyn Tounkara           =  -2.77      333  |   -1.23 2621 |   -1.54 2876 |  -16.40 2623 |  Saint Mary's (CA)
2884  Alexis Swillis            =  -2.78      282  |   -1.75 2896 |   -1.03 2570 |  -14.31 2503 |  Nevada
2885  Avery Blue                =  -2.78      130  |   -1.98 2975 |   -0.80 2374 |  -36.13 3120 |  Wagner
2886  Favour Anyaele            =  -2.78      232  |   -2.73 3119 |   -0.05 1647 |  -21.02 2808 |  Stetson
2887  Kendal Robinson           =  -2.78      168  |   -1.25 2632 |   -1.54 2873 |   -9.64 2232 |  Wichita St.
2888  Jamaria Freeman           =  -2.79      298  |   -2.03 2995 |   -0.75 2338 |  -15.89 2599 |  UNC Asheville
2889  Zala Srot                 =  -2.79      222  |   -1.39 2721 |   -1.40 2789 |   -9.49 2226 |  Fordham
2890  Safiyah Sugapong          =  -2.79       96  |   -1.81 2929 |   -0.98 2530 |  -28.79 3035 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Nyah Hardy                =  -2.80      167  |   -2.01 2990 |   -0.79 2371 |  -24.61 2937 |  Eastern Ill.
2892  Anja Bukvic               =  -2.81      154  |   -1.00 2444 |   -1.81 2970 |  -12.49 2403 |  Northeastern
2893  Payton Miller             =  -2.82      261  |   -1.74 2892 |   -1.08 2598 |  -21.67 2834 |  Northwestern St.
2894  Aliyah Collins            =  -2.82      306  |   -0.93 2389 |   -1.89 2985 |  -23.40 2897 |  Southeastern La.
2895  Selenay Tanik             =  -2.82      299  |   -0.66 2180 |   -2.16 3051 |  -21.09 2811 |  Charleston So.
2896  Merit Innocent            =  -2.83      266  |   -0.31 1838 |   -2.51 3107 |  -25.87 2970 |  Morgan St.
2897  Ebere Egbirika            =  -2.83      165  |   -1.23 2618 |   -1.60 2898 |  -27.61 3014 |  Saint Peter's
2898  Mireia Jurado             =  -2.83      208  |   -1.13 2526 |   -1.71 2928 |  -14.98 2548 |  Loyola Chicago
2899  Isys Dunphy               =  -2.84      130  |   -1.62 2831 |   -1.23 2707 |  -24.39 2929 |  Central Conn. St.
2900  Ava Smith                 =  -2.84      235  |   -1.21 2598 |   -1.64 2913 |  -15.35 2569 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Maren McKenna             =  -2.85      106  |   -1.83 2937 |   -1.01 2555 |  -20.98 2806 |  Utah Valley
2902  Sydney Postell            =  -2.86      101  |   -1.35 2696 |   -1.51 2852 |  -34.45 3106 |  Le Moyne
2903  Ebony Taylor-Smith        =  -2.87      226  |   -0.53 2058 |   -2.34 3085 |  -23.00 2884 |  Long Beach St.
2904  Kaelyn Flowers            =  -2.87      254  |   -0.73 2228 |   -2.15 3046 |  -14.94 2544 |  Kennesaw St.
2905  Erin Maguire              =  -2.87      178  |   -1.14 2539 |   -1.73 2944 |  -28.13 3022 |  UTRGV
2906  Raven LeXander            =  -2.88      175  |   -1.98 2976 |   -0.90 2459 |  -22.22 2856 |  Stetson
2907  Morgan Boyd               =  -2.88      151  |   -0.36 1875 |   -2.53 3109 |  -24.79 2947 |  McNeese
2908  Kayla Sullivan            =  -2.88      120  |   -0.91 2377 |   -1.97 3010 |  -23.93 2912 |  Kennesaw St.
2909  Yasmyn Palmer             =  -2.89      221  |   -1.40 2722 |   -1.49 2845 |  -24.41 2930 |  Ark.-Pine Bluff
2910  Lauren Nelson             =  -2.89      125  |   -1.26 2647 |   -1.63 2908 |  -35.40 3112 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Lea Nadolny               =  -2.89      227  |   -2.63 3112 |   -0.26 1887 |  -16.16 2618 |  ULM
2912  Aloni Oliver              =  -2.90      148  |   -0.67 2187 |   -2.23 3064 |  -26.09 2975 |  CSU Bakersfield
2913  Mikayla Taborn            =  -2.90      148  |   -1.78 2916 |   -1.12 2644 |  -24.22 2921 |  Campbell
2914  Hailey Buckman            =  -2.90      344  |   -0.81 2304 |   -2.09 3030 |  -21.18 2816 |  Southeast Mo. St.
2915  Kendal Moxey              =  -2.91      237  |   -0.84 2320 |   -2.06 3024 |  -22.85 2880 |  Le Moyne
2916  Janiya Murphy             =  -2.91      132  |   -1.72 2883 |   -1.19 2687 |  -33.78 3100 |  Prairie View
2917  ADENA.WEBSTER             =  -2.91      445  |   -1.42 2736 |   -1.50 2847 |  -14.43 2517 |  South Carolina St.
2918  Dasia Hyams               =  -2.92      315  |   -1.24 2628 |   -1.68 2923 |  -21.65 2833 |  Houston Christian
2919  Samari Taylor             =  -2.92      318  |   -1.49 2780 |   -1.43 2807 |  -24.02 2915 |  Coppin St.
2920  Kalise Hill               =  -2.93      255  |   -0.44 1968 |   -2.48 3100 |  -23.55 2900 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sophia Priestley          =  -2.93      155  |   -1.85 2944 |   -1.08 2600 |  -31.85 3085 |  Wagner
2922  Emma Dasovich             =  -2.94      223  |   -1.47 2765 |   -1.46 2831 |  -27.90 3017 |  Northern Ariz.
2923  Tyler Jones               =  -2.94      203  |   -1.27 2656 |   -1.67 2917 |  -25.28 2957 |  UT Martin
2924  Aaliyah Smith             =  -2.94      256  |   -0.56 2082 |   -2.38 3093 |  -25.50 2963 |  Northern Ariz.
2925  Mercy Lasu                =  -2.94      110  |   -2.00 2984 |   -0.94 2490 |  -38.29 3134 |  Morgan St.
2926  Teniesha Clarke           =  -2.96      200  |   -1.11 2515 |   -1.85 2978 |  -18.10 2691 |  Akron
2927  Grace Okih                =  -2.97      122  |   -0.97 2422 |   -2.00 3015 |  -29.08 3043 |  Wright St.
2928  Tacko Sy                  =  -2.97      114  |   -1.68 2863 |   -1.29 2738 |  -39.88 3142 |  Bellarmine
2929  Savannah Davis            =  -2.97      349  |   -0.39 1921 |   -2.58 3115 |  -10.40 2273 |  Tennessee Tech
2930  Corniya Clay              =  -2.97      204  |   -1.13 2529 |   -1.84 2975 |  -17.21 2661 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Abby Price                =  -2.98      221  |   -2.02 2992 |   -0.95 2504 |  -19.45 2751 |  Maine
2932  Asia Keels                =  -2.98      203  |   -1.90 2959 |   -1.07 2597 |  -19.04 2730 |  Norfolk St.
2933  Anaja Hall                =  -2.98      117  |   -2.17 3038 |   -0.81 2390 |  -47.36 3158 |  Southern U.
2934  Kayten Donley             =  -2.98      415  |   -0.66 2176 |   -2.33 3081 |  -18.20 2696 |  Oral Roberts
2935  Ella Meabon               =  -2.98      273  |   -2.17 3036 |   -0.82 2394 |  -14.67 2526 |  Colgate
2936  Solene Jackson            =  -2.98      119  |   -2.32 3082 |   -0.66 2255 |  -22.18 2854 |  Jacksonville St.
2937  Ella Wedin                =  -3.03      190  |   -1.47 2768 |   -1.55 2880 |  -22.29 2860 |  Saint Mary's (CA)
2938  Kiyla Fowler              =  -3.03      208  |   -1.07 2490 |   -1.96 3006 |  -27.23 3002 |  Mount St. Mary's
2939  Annika Corcoran           =  -3.03      173  |   -2.18 3043 |   -0.85 2421 |  -12.68 2419 |  Cleveland St.
2940  Ella Pelletier            =  -3.03      268  |   -0.85 2329 |   -2.18 3053 |  -21.02 2809 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  LeAire Nicks              =  -3.03      125  |   -2.21 3046 |   -0.83 2401 |  -25.67 2964 |  Norfolk St.
2942  Avery Kelley              =  -3.04      319  |   -1.07 2494 |   -1.96 3009 |  -19.65 2760 |  Evansville
2943  Noemi Arvai               =  -3.04      296  |   -1.67 2859 |   -1.37 2780 |  -22.45 2868 |  Long Beach St.
2944  Jade Campbell             =  -3.05      131  |   -1.61 2828 |   -1.44 2818 |  -36.62 3125 |  Niagara
2945  Corynne Hauser            =  -3.06      156  |   -0.90 2371 |   -2.15 3049 |  -18.65 2713 |  Kent St.
2946  Sophie Chard Peloquin     =  -3.06      114  |   -0.47 1996 |   -2.59 3116 |  -29.79 3055 |  UT Martin
2947  Emerson Thompson          =  -3.07      241  |   -1.14 2545 |   -1.93 2996 |  -21.16 2815 |  Campbell
2948  Phoena Dadson             =  -3.07      111  |   -1.83 2936 |   -1.24 2715 |  -35.66 3116 |  Stonehill
2949  Daniella Matus            =  -3.08      130  |   -1.12 2523 |   -1.96 3008 |  -20.50 2786 |  Delaware
2950  Leekaya Burke Perryman    =  -3.09      103  |   -1.39 2717 |   -1.70 2925 |  -30.66 3068 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Olivia Alvarez            =  -3.09      386  |   -2.01 2985 |   -1.08 2602 |  -12.99 2438 |  Maine
2952  Sophia Georgiades         =  -3.09      315  |   -1.80 2926 |   -1.28 2731 |  -10.56 2290 |  Boston U.
2953  Marianah Achol            =  -3.09      248  |   -1.56 2813 |   -1.53 2868 |  -36.91 3126 |  Texas Southern
2954  Praise Matthews           =  -3.09      131  |   -2.59 3109 |   -0.50 2119 |  -29.25 3047 |  Le Moyne
2955  Terren Coffil             =  -3.09      307  |   -1.01 2450 |   -2.08 3028 |  -18.53 2709 |  South Alabama
2956  Elena Bertrand            =  -3.10      163  |   -2.23 3061 |   -0.86 2436 |  -20.40 2782 |  Lipscomb
2957  Megan Sias                =  -3.10      185  |   -0.61 2131 |   -2.49 3102 |  -27.25 3003 |  Stonehill
2958  Noelle Hubert             =  -3.10      307  |   -2.06 3007 |   -1.03 2576 |  -23.23 2893 |  Northern Ky.
2959  Kati Ollilainen           =  -3.10      301  |   -2.78 3123 |   -0.32 1950 |  -15.62 2582 |  Wyoming
2960  Lillian Merow             =  -3.10      125  |   -0.45 1976 |   -2.65 3119 |  -35.93 3119 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Leah Bullard              =  -3.11      149  |   -2.30 3077 |   -0.80 2381 |  -30.79 3070 |  Northern Ariz.
2962  Mahogany Cottingham       =  -3.11      211  |   -3.21 3148 |   +0.10 1503 |  -27.03 3000 |  Delaware St.
2963  Jailynn Clayton           =  -3.11      265  |   -2.27 3070 |   -0.84 2411 |  -23.19 2890 |  UMES
2964  Keelie Kronberger         =  -3.11      266  |   -0.98 2429 |   -2.13 3042 |  -20.80 2797 |  Oral Roberts
2965  Janessa Williams          =  -3.11      321  |   -1.64 2846 |   -1.47 2836 |  -14.94 2545 |  LIU
2966  Alecia Doyle              =  -3.12      245  |   -2.00 2982 |   -1.11 2639 |  -11.30 2338 |  NIU
2967  Kara Bartels              =  -3.12      215  |   -2.49 3100 |   -0.63 2237 |  -28.20 3023 |  Central Mich.
2968  Reese Roggenburk          =  -3.13      202  |   -2.01 2989 |   -1.12 2646 |  -24.71 2942 |  Stonehill
2969  Aliza Murray              =  -3.13      152  |   -2.54 3106 |   -0.59 2200 |  -29.90 3058 |  UMES
2970  Jayla Koser               =  -3.14      257  |   -1.98 2973 |   -1.16 2669 |  -29.85 3057 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Tocarra Johnson           =  -3.14      105  |   -2.05 3001 |   -1.09 2614 |  -22.23 2858 |  Winthrop
2972  Kenadi Banks              =  -3.15      137  |   -1.26 2645 |   -1.89 2987 |  -41.99 3149 |  N.C. Central
2973  Amaya Shaw                =  -3.15      218  |   -1.82 2934 |   -1.33 2757 |  -20.03 2770 |  UNC Asheville
2974  Hedda Hakanson            =  -3.15      121  |   -2.06 3003 |   -1.09 2616 |  -14.64 2525 |  UMass Lowell
2975  Marley Jeffers            =  -3.16      216  |   -2.82 3127 |   -0.34 1976 |  -28.67 3034 |  UMES
2976  Heidi Smith               =  -3.16      348  |   -1.93 2962 |   -1.23 2709 |  -16.42 2624 |  Morehead St.
2977  Ruzgar Christina Boyle    =  -3.17      113  |   -1.85 2946 |   -1.31 2748 |  -20.90 2800 |  Manhattan
2978  Molly Masingale           =  -3.17      287  |   -1.97 2970 |   -1.20 2695 |  -14.09 2494 |  Wofford
2979  Talia Zurinskas           =  -3.18       93  |   -1.41 2733 |   -1.77 2955 |  -26.57 2984 |  Lafayette
2980  Amy Pateman               =  -3.18       98  |   -1.60 2824 |   -1.59 2893 |  -30.45 3065 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Michaela Bogans           =  -3.18      295  |   -2.65 3115 |   -0.53 2144 |  -34.66 3109 |  Texas Southern
2982  Asha Walker               =  -3.19      101  |   -2.12 3020 |   -1.07 2591 |  -30.81 3071 |  A&M-Corpus Christi
2983  Dallas Pierce             =  -3.19      106  |   -2.01 2991 |   -1.18 2685 |  -33.45 3098 |  Delaware St.
2984  Gianna Ericksen           =  -3.20      228  |   -2.04 2996 |   -1.16 2670 |  -31.88 3086 |  LSU New Orleans
2985  Bray'ana Miles            =  -3.21      426  |   -1.77 2909 |   -1.44 2817 |  -21.63 2832 |  Coppin St.
2986  Nikki Stanic              =  -3.21      184  |   -1.43 2742 |   -1.78 2958 |  -23.60 2905 |  Houston Christian
2987  Chloe Sisco               =  -3.23      181  |   -2.05 2999 |   -1.18 2683 |  -28.86 3036 |  Chicago St.
2988  Grace Lanier              =  -3.23      340  |   -1.23 2623 |   -2.00 3016 |  -20.46 2784 |  Georgia St.
2989  Neta Mayshar              =  -3.23      116  |   -1.64 2841 |   -1.59 2896 |  -16.63 2634 |  Vermont
2990  Yar Manyiel               =  -3.24      164  |   -2.55 3108 |   -0.69 2281 |  -25.04 2952 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jasmine Felton            =  -3.24      365  |   -1.00 2440 |   -2.24 3068 |  -17.84 2684 |  Campbell
2992  Shania Nichols            =  -3.25      182  |   -1.50 2786 |   -1.75 2950 |  -18.67 2714 |  Kennesaw St.
2993  Aaliyah Baldwin           =  -3.27      278  |   -2.06 3002 |   -1.22 2701 |  -22.36 2865 |  Georgia St.
2994  Tajenae Gooden            =  -3.29      295  |   -0.03 1566 |   -3.26 3153 |  -31.14 3074 |  LSU New Orleans
2995  Addison Melton            =  -3.31      300  |   -0.74 2240 |   -2.58 3113 |  -16.07 2611 |  Tennessee St.
2996  Kate Allard               =  -3.31      345  |   -0.48 2012 |   -2.83 3131 |  -10.19 2265 |  Boston U.
2997  Jamie Kent                =  -3.32      316  |   -1.00 2441 |   -2.32 3079 |  -21.30 2821 |  Merrimack
2998  Shaniyah McCarthy         =  -3.33      152  |   -0.84 2318 |   -2.50 3103 |  -27.67 3015 |  Florida A&M
2999  Nicora Patrick            =  -3.34      136  |   -1.89 2958 |   -1.45 2826 |  -23.02 2885 |  Central Conn. St.
3000  Nahia Esnaola             =  -3.35      174  |   -1.79 2920 |   -1.57 2886 |  -34.77 3110 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Triniti Ralston           =  -3.35      223  |   -2.25 3066 |   -1.10 2623 |  -29.11 3044 |  Bellarmine
3002  Breana Delaney            =  -3.36      215  |   -1.69 2868 |   -1.67 2918 |  -24.78 2945 |  Stonehill
3003  Armanda Sindalawa         =  -3.37      262  |   -2.17 3037 |   -1.20 2693 |   -9.46 2223 |  UTEP
3004  Krystal Haddock           =  -3.37      227  |   -2.18 3042 |   -1.19 2690 |  -22.34 2862 |  Presbyterian
3005  Sophia Zufelt             =  -3.37      226  |   -1.16 2564 |   -2.21 3060 |  -17.71 2675 |  Utah Tech
3006  Avari Berry               =  -3.37      356  |   -1.11 2516 |   -2.27 3074 |  -16.16 2617 |  McNeese
3007  Diamond Fields            =  -3.39      158  |   -1.85 2945 |   -1.54 2874 |  -12.83 2429 |  St. Bonaventure
3008  Janae Tyler               =  -3.39      136  |   -1.87 2951 |   -1.53 2861 |  -30.57 3066 |  Kent St.
3009  Katie Leonard             =  -3.39      223  |   -1.61 2830 |   -1.78 2957 |  -14.19 2500 |  Cornell
3010  Olivia Hilliard           =  -3.41      172  |   -1.65 2852 |   -1.76 2951 |  -15.33 2568 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Taziya Harris             =  -3.41      140  |   -1.17 2571 |   -2.24 3069 |  -28.59 3029 |  Alabama A&M
3012  Princess Anderson         =  -3.42      318  |   -2.10 3014 |   -1.32 2754 |  -24.41 2931 |  Grambling
3013  Lihi Azouri               =  -3.43      193  |   -1.09 2507 |   -2.33 3083 |  -21.99 2842 |  Saint Mary's (CA)
3014  Mackenzie Joseph          =  -3.43      140  |   -2.20 3045 |   -1.23 2708 |  -35.91 3118 |  LSU New Orleans
3015  Eli Clark                 =  -3.43      285  |   -1.70 2877 |   -1.73 2939 |  -21.83 2836 |  Le Moyne
3016  Maya McCorkle             =  -3.44      296  |   -2.72 3117 |   -0.72 2303 |  -25.40 2961 |  Delaware St.
3017  Ava Sollenne              =  -3.44      135  |   -1.49 2781 |   -1.95 3004 |  -22.77 2875 |  Quinnipiac
3018  Mia Brockmeyer            =  -3.45       94  |   -1.58 2818 |   -1.87 2982 |  -31.72 3083 |  Colgate
3019  Zoe Newland               =  -3.46      308  |   -1.69 2871 |   -1.76 2952 |  -22.35 2863 |  Southeast Mo. St.
3020  Vanessa Wimberly          =  -3.48      223  |   -1.76 2905 |   -1.72 2932 |  -22.38 2866 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Joy Osigwe                =  -3.50      136  |   -1.27 2654 |   -2.23 3066 |  -21.22 2818 |  Fordham
3022  Dessirae Ulmer            =  -3.51      119  |   -1.78 2915 |   -1.73 2938 |  -36.40 3121 |  Cal Poly
3023  Laila Hankerson           =  -3.51      214  |   -2.00 2980 |   -1.52 2855 |  -18.97 2725 |  Colgate
3024  Jaida Helm                =  -3.52      219  |   -1.34 2692 |   -2.18 3054 |  -28.88 3037 |  Delaware St.
3025  Asia Wilson               =  -3.54      305  |   -1.30 2676 |   -2.23 3067 |  -13.32 2461 |  Buffalo
3026  Makayla Legette           =  -3.56      249  |   -2.01 2988 |   -1.55 2878 |  -21.13 2813 |  Gardner-Webb
3027  Erin Henry                =  -3.56      232  |   -2.23 3057 |   -1.34 2758 |  -18.45 2702 |  ULM
3028  Cadence Johnson           =  -3.57      154  |   -2.15 3026 |   -1.42 2800 |  -20.75 2793 |  UAlbany
3029  Mariam Alowonle           =  -3.57      135  |   -1.95 2968 |   -1.62 2906 |  -39.67 3141 |  Grambling
3030  Alana Shields             =  -3.58      154  |   -1.23 2626 |   -2.35 3088 |  -38.04 3133 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Annarose Tyre             =  -3.59      333  |   -0.57 2098 |   -3.02 3145 |  -14.93 2543 |  West Florida
3032  Jordan Brooks             =  -3.60      158  |   -2.00 2979 |   -1.61 2900 |  -25.97 2972 |  Gardner-Webb
3033  Kennedy Coles             =  -3.60      188  |   -1.88 2955 |   -1.73 2937 |  -28.42 3026 |  Niagara
3034  Taryn Thompson            =  -3.61      143  |   -2.32 3080 |   -1.29 2734 |  -27.47 3011 |  Gardner-Webb
3035  Demya Porter              =  -3.61      183  |   -2.14 3025 |   -1.47 2835 |  -37.33 3128 |  Southern U.
3036  Kaylynn Janes             =  -3.62      160  |   -3.00 3142 |   -0.61 2220 |  -27.46 3010 |  UNI
3037  Dejah Morris              =  -3.62      190  |   -1.47 2767 |   -2.14 3044 |  -39.18 3138 |  Texas Southern
3038  Faye Williams             =  -3.62      235  |   -2.59 3110 |   -1.03 2569 |  -26.78 2993 |  Southeast Mo. St.
3039  Danaeja Romero- Ah Sam    =  -3.62      258  |   -1.69 2867 |   -1.93 2999 |  -26.87 2995 |  Georgia St.
3040  Sophia Ross               =  -3.64      125  |   -2.81 3125 |   -0.83 2406 |  -26.87 2994 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Lenora Nkangwen           =  -3.64      169  |   -2.21 3048 |   -1.43 2808 |  -35.90 3117 |  Mount St. Mary's
3042  Julieta Ceja              =  -3.64      349  |   -3.33 3153 |   -0.31 1940 |  -17.82 2682 |  South Alabama
3043  Aaliyah Youngblood        =  -3.65      335  |   -0.72 2226 |   -2.93 3136 |   -6.41 1980 |  Indiana St.
3044  Karmen McDuffie           =  -3.66      101  |   -1.81 2928 |   -1.85 2977 |  -43.48 3152 |  Mount St. Mary's
3045  Briana Young              =  -3.67      181  |   -2.21 3053 |   -1.45 2824 |  -18.20 2697 |  Buffalo
3046  Keona McGee               =  -3.67      312  |   -1.19 2591 |   -2.48 3099 |  -26.38 2981 |  Chicago St.
3047  Camryn Golston            =  -3.68      261  |   -0.50 2026 |   -3.18 3151 |  -20.90 2801 |  South Alabama
3048  Zaria Hurston             =  -3.68      246  |   -2.51 3104 |   -1.17 2674 |  -39.01 3136 |  Southern U.
3049  Marina Artero             =  -3.69      373  |   -2.35 3087 |   -1.34 2759 |  -22.16 2852 |  Evansville
3050  Natalie Barnes            =  -3.73      213  |   -1.79 2923 |   -1.94 3001 |  -21.23 2819 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Delaney Cooper            =  -3.73      184  |   -2.21 3047 |   -1.53 2863 |  -29.49 3050 |  Coppin St.
3052  Natalie Huff              =  -3.74      268  |   -1.08 2499 |   -2.66 3120 |  -26.59 2985 |  Southeastern La.
3053  Aunyai' Deere             =  -3.75      269  |   -1.88 2956 |   -1.86 2981 |  -26.02 2974 |  Chicago St.
3054  Blessing Teamer           =  -3.75      131  |   -2.32 3079 |   -1.43 2810 |  -29.35 3049 |  Little Rock
3055  Rosie Akot                =  -3.75      143  |   -3.00 3143 |   -0.75 2336 |  -33.93 3101 |  Long Beach St.
3056  Kailyn Berry              =  -3.76      236  |   -1.64 2843 |   -2.12 3040 |  -26.26 2980 |  Long Beach St.
3057  Bailey Burns              =  -3.76      190  |   -2.65 3116 |   -1.11 2630 |  -43.77 3153 |  Texas Southern
3058  Sidney Skrobot            =  -3.77      134  |   -3.22 3150 |   -0.55 2160 |  -25.26 2956 |  Western Ill.
3059  Indiya Bowen              =  -3.77      281  |   -1.67 2860 |   -2.10 3032 |  -24.69 2941 |  Ark.-Pine Bluff
3060  Coumba Keita              =  -3.78      190  |   -2.90 3137 |   -0.87 2440 |  -32.71 3090 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Sarah Hurley              =  -3.78      216  |   -1.27 2658 |   -2.50 3104 |  -14.43 2516 |  Cleveland St.
3062  Ixana Winters             =  -3.78      357  |   -2.23 3062 |   -1.55 2879 |  -25.10 2953 |  Mississippi Val.
3063  Layla Mapp                =  -3.78      113  |   -1.52 2800 |   -2.26 3072 |  -42.30 3150 |  Wagner
3064  Lucia Chico Fernandez     =  -3.80      128  |   -1.66 2853 |   -2.15 3045 |  -36.50 3122 |  Long Beach St.
3065  Maja Dilen                =  -3.82      172  |   -1.72 2881 |   -2.10 3035 |  -26.10 2977 |  Wright St.
3066  Jada Landers              =  -3.82      194  |   -2.89 3133 |   -0.93 2483 |  -37.83 3132 |  Texas Southern
3067  Izabella Asp              =  -3.84      150  |   -1.32 2681 |   -2.52 3108 |  -16.15 2616 |  UMass Lowell
3068  Jah'Nae Stevens           =  -3.85      126  |   -1.12 2522 |   -2.73 3128 |  -28.90 3038 |  Central Conn. St.
3069  Niah Rhodes               =  -3.87      243  |   -0.34 1864 |   -3.53 3158 |  -22.01 2844 |  Florida A&M
3070  Talia Harris              =  -3.87      248  |   -1.94 2966 |   -1.93 2998 |  -23.09 2887 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Laura Ring                =  -3.88      198  |   -1.27 2660 |   -2.60 3117 |  -16.05 2608 |  Manhattan
3072  Leigha Acoff              =  -3.89      168  |   -2.15 3031 |   -1.73 2942 |  -36.57 3123 |  Bellarmine
3073  Clara Glad                =  -3.90      387  |   -2.17 3035 |   -1.73 2943 |  -20.95 2805 |  Eastern Ill.
3074  Payton Futch              =  -3.91      188  |   -2.30 3076 |   -1.62 2904 |  -23.59 2904 |  Little Rock
3075  Chrishunti Walker         =  -3.93       89  |   -2.06 3004 |   -1.87 2983 |  -49.16 3160 |  Alcorn
3076  Kayla Lindsey             =  -3.93      214  |   -2.74 3120 |   -1.19 2692 |  -20.15 2775 |  ULM
3077  Jayden Scott              =  -3.94      349  |   -1.21 2606 |   -2.73 3126 |  -20.25 2777 |  Evansville
3078  Gabrielle Edo             =  -3.94      213  |   -2.55 3107 |   -1.40 2790 |  -34.62 3108 |  LSU New Orleans
3079  Jordan Jackson            =  -3.95      310  |   -0.77 2263 |   -3.18 3150 |  -23.26 2894 |  Houston Christian
3080  Nina Višnjevac            =  -3.95      181  |   -0.60 2127 |   -3.35 3155 |  -22.11 2846 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Mihjae Hayes              =  -3.97      354  |   -1.63 2838 |   -2.34 3084 |  -27.40 3008 |  Morgan St.
3082  Janai Jordan              =  -3.97      245  |   -2.03 2994 |   -1.94 3002 |  -18.98 2728 |  West Florida
3083  LaNicia Parker            =  -3.97      290  |   -2.35 3089 |   -1.62 2907 |  -19.35 2746 |  UNC Asheville
3084  Lamaria Estridge          =  -4.02      213  |   -1.19 2588 |   -2.83 3130 |  -26.11 2978 |  Saint Peter's
3085  Nihoa Dunn                =  -4.02      268  |   -1.06 2487 |   -2.96 3141 |  -21.92 2839 |  Portland St.
3086  Rylee Sagester            =  -4.03      251  |   -0.86 2340 |   -3.17 3149 |  -22.13 2848 |  Wright St.
3087  Sophie Locatelli          =  -4.03      352  |   -3.00 3141 |   -1.04 2577 |  -19.92 2767 |  Stetson
3088  Valentina Vrcan           =  -4.04      271  |   -1.84 2942 |   -2.20 3057 |  -17.82 2679 |  Central Conn. St.
3089  Mia Smith                 =  -4.04      142  |   -1.78 2913 |   -2.26 3073 |  -32.12 3088 |  Lipscomb
3090  Rhian Comery              =  -4.10      340  |   -0.69 2202 |   -3.41 3156 |  -28.26 3025 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  TRINITY.BUTLER            =  -4.10      250  |   -2.28 3073 |   -1.82 2972 |  -19.32 2742 |  South Carolina St.
3092  Jacque Giron              =  -4.10      155  |   -2.99 3140 |   -1.12 2642 |  -40.62 3146 |  Prairie View
3093  Madison Holden            =  -4.11      322  |   -0.95 2399 |   -3.17 3148 |  -23.57 2901 |  Grambling
3094  CHASE.THOMAS              =  -4.11      460  |   -2.16 3034 |   -1.95 3003 |  -15.63 2584 |  South Carolina St.
3095  Jadaya Branch             =  -4.12      316  |   -2.10 3013 |   -2.03 3021 |  -28.07 3020 |  LSU New Orleans
3096  Dacarra Ward              =  -4.12      270  |   -1.97 2972 |   -2.15 3048 |  -24.69 2940 |  Southeast Mo. St.
3097  Chloe Crawford            =  -4.16      164  |   -2.00 2983 |   -2.16 3050 |  -41.21 3147 |  N.C. Central
3098  Ahmani Klabunde           =  -4.19      207  |   -1.61 2829 |   -2.57 3112 |  -21.94 2840 |  Queens (NC)
3099  Amanda Baumgarte          =  -4.19      269  |   -2.25 3067 |   -1.94 3000 |  -13.89 2485 |  Manhattan
3100  Lena Most                 =  -4.21      105  |   -1.20 2593 |   -3.02 3144 |  -40.09 3143 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Genesis Schneeberg        =  -4.22      237  |   -2.15 3030 |   -2.07 3027 |  -24.76 2943 |  Campbell
3102  Gaia Castelli             =  -4.23      261  |   -1.87 2953 |   -2.36 3091 |  -27.50 3012 |  Northern Ky.
3103  Nseije Ortiz              =  -4.24      247  |   -2.51 3105 |   -1.72 2935 |  -22.55 2872 |  CSU Bakersfield
3104  Sierra Chambers           =  -4.27      314  |   -2.34 3085 |   -1.93 2995 |  -14.39 2509 |  Nevada
3105  Jailenn Green             =  -4.27      216  |   -1.78 2918 |   -2.49 3101 |  -31.88 3087 |  Central Mich.
3106  Mazzy O'Brien             =  -4.30      204  |   -2.89 3135 |   -1.40 2796 |  -30.02 3061 |  Chicago St.
3107  Skye Pepp                 =  -4.33      322  |   -2.89 3134 |   -1.43 2809 |  -26.67 2988 |  Delaware St.
3108  Zara Sestan               =  -4.33      342  |   -3.47 3154 |   -0.85 2430 |  -25.29 2958 |  Charleston So.
3109  Jahzara Leamon            =  -4.33      112  |   -2.13 3023 |   -2.20 3059 |  -48.24 3159 |  Morgan St.
3110  Becca Milon               =  -4.37      225  |   -2.26 3069 |   -2.11 3037 |  -27.98 3018 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Alana Powell              =  -4.37      321  |   -2.45 3094 |   -1.92 2990 |  -28.91 3039 |  Mount St. Mary's
3112  Gabby Sweeney             =  -4.38      184  |   -2.85 3130 |   -1.53 2864 |  -18.92 2723 |  Rider
3113  DeAvion Wilson            =  -4.40      322  |   -2.04 2997 |   -2.36 3089 |  -35.54 3113 |  Texas Southern
3114  Micah Cooper              =  -4.41      240  |   -1.17 2573 |   -3.24 3152 |  -32.75 3092 |  Southeastern La.
3115  Jayla Cornelius           =  -4.42      287  |   -1.86 2949 |   -2.56 3111 |  -38.66 3135 |  Texas Southern
3116  Violeta Rojas             =  -4.44      227  |   -2.80 3124 |   -1.64 2912 |  -31.50 3080 |  Niagara
3117  Abigail Shoff             =  -4.46      307  |   -2.48 3096 |   -1.99 3013 |  -20.77 2794 |  Saint Mary's (CA)
3118  Courtney Swider           =  -4.49      176  |   -2.17 3039 |   -2.32 3080 |  -25.73 2966 |  Wofford
3119  Zainab Olalekan           =  -4.50      186  |   -1.65 2849 |   -2.85 3132 |  -18.98 2727 |  UTEP
3120  Taylor Crawford           =  -4.61      134  |   -1.66 2855 |   -2.95 3139 |  -37.77 3131 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Shiriah Harris            =  -4.63      157  |   -2.77 3122 |   -1.86 2979 |  -29.97 3060 |  Gardner-Webb
3122  Iva Cholakoska            =  -4.67      226  |   -2.27 3071 |   -2.39 3096 |  -32.25 3089 |  Charleston So.
3123  Dzenifera Rieksta         =  -4.67      231  |   -2.16 3032 |   -2.51 3106 |  -31.47 3079 |  Northern Ky.
3124  Valentina Saric           =  -4.69      283  |   -3.71 3158 |   -0.97 2523 |  -30.88 3073 |  Mount St. Mary's
3125  Kayce Hyman               =  -4.69      240  |   -2.73 3118 |   -1.96 3005 |  -32.73 3091 |  Bellarmine
3126  Jada Johnson              =  -4.72      102  |   -0.97 2421 |   -3.75 3160 |  -49.93 3161 |  Wagner
3127  Jada Morgan               =  -4.75      117  |   -2.65 3114 |   -2.10 3033 |  -45.94 3155 |  Alcorn
3128  Lauren Cummings           =  -4.77      215  |   -2.11 3017 |   -2.66 3121 |  -33.96 3102 |  Charleston So.
3129  Kaylie Carr               =  -4.78      193  |   -2.92 3139 |   -1.86 2980 |  -37.35 3129 |  Prairie View
3130  Alivia Landy              =  -4.82      248  |   -4.16 3160 |   -0.67 2261 |  -34.36 3105 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Alyssa Febres             =  -4.83      218  |   -2.21 3050 |   -2.62 3118 |  -26.92 2997 |  Presbyterian
3132  Shrouq Amer               =  -4.87      332  |   -2.48 3097 |   -2.39 3095 |  -34.08 3103 |  N.C. Central
3133  Eva Andrews               =  -4.87      277  |   -2.15 3027 |   -2.73 3127 |  -31.19 3076 |  Mount St. Mary's
3134  Sophia Edwin              =  -4.94      382  |   -2.84 3128 |   -2.10 3031 |  -28.07 3019 |  LSU New Orleans
3135  Jalyn Moore               =  -4.97      300  |   -2.41 3093 |   -2.56 3110 |  -27.57 3013 |  Niagara
3136  Agatha Agba               =  -4.99      185  |   -2.48 3098 |   -2.51 3105 |  -39.28 3139 |  Wagner
3137  Janna Dauer               =  -5.00      136  |   -2.87 3132 |   -2.13 3041 |  -46.58 3156 |  Wagner
3138  Destinie Gordon           =  -5.06      348  |   -2.19 3044 |   -2.87 3134 |  -29.68 3053 |  LSU New Orleans
3139  Telynn Lee-Rose           =  -5.06      332  |   -2.85 3129 |   -2.21 3061 |  -28.96 3041 |  Mississippi Val.
3140  Alisha Nunley             =  -5.07      213  |   -3.52 3155 |   -1.55 2881 |  -44.05 3154 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Ja'la Douglas             =  -5.07      287  |   -2.10 3016 |   -2.97 3142 |  -31.56 3081 |  Mississippi Val.
3142  JADORE.HAYES.HAYES        =  -5.08      272  |   -2.14 3024 |   -2.94 3137 |  -23.23 2892 |  South Carolina St.
3143  Joi Williams              =  -5.17      288  |   -3.64 3157 |   -1.53 2867 |  -26.01 2973 |  Merrimack
3144  Jillian Dingler           =  -5.18      374  |   -3.21 3149 |   -1.96 3007 |  -18.60 2712 |  Central Conn. St.
3145  Sami Mancini              =  -5.20      225  |   -1.69 2869 |   -3.51 3157 |  -31.85 3084 |  Utah St.
3146  Kenya Ramsey              =  -5.23      114  |   -3.08 3145 |   -2.15 3047 |  -55.69 3162 |  Morgan St.
3147  Kaiden Kreinhagen         =  -5.26      404  |   -2.50 3101 |   -2.76 3129 |  -23.52 2899 |  Evansville
3148  Saray White               =  -5.27      153  |   -2.12 3021 |   -3.14 3147 |  -27.90 3016 |  CSUN
3149  Bryana Block              =  -5.45      377  |   -3.53 3156 |   -1.92 2994 |  -29.17 3046 |  Mississippi Val.
3150  Sierra Patricio           =  -5.48      253  |   -2.81 3126 |   -2.67 3122 |  -29.96 3059 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Skylah Kemp               =  -5.53      253  |   -1.70 2874 |   -3.83 3162 |  -33.44 3097 |  Delaware St.
3152  Grace Strickland          =  -5.57      262  |   -3.12 3146 |   -2.45 3098 |  -41.58 3148 |  Texas Southern
3153  Sydnei Marshall           =  -5.80      352  |   -2.13 3022 |   -3.67 3159 |  -30.86 3072 |  Mississippi Val.
3154  Sofia Ekh                 =  -5.96      359  |   -3.01 3144 |   -2.95 3138 |  -28.46 3028 |  Charleston So.
3155  Jisca Bila                =  -5.96      193  |   -2.90 3136 |   -3.06 3146 |  -40.58 3144 |  Niagara
3156  Mia Carter                =  -6.04      246  |   -3.33 3152 |   -2.71 3124 |  -32.91 3093 |  Chicago St.
3157  Chardae Rumph             =  -6.09      161  |   -3.14 3147 |   -2.95 3140 |  -46.97 3157 |  Morgan St.
3158  Victoria Morris           =  -6.10      396  |   -3.25 3151 |   -2.85 3133 |  -34.57 3107 |  N.C. Central
3159  Eboni Clay                =  -6.57      314  |   -4.53 3162 |   -2.03 3023 |  -39.04 3137 |  N.C. Central
3160  Joyce Mulumba             =  -6.62      223  |   -2.87 3131 |   -3.76 3161 |  -40.62 3145 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Lana Beslic               =  -6.95      266  |   -4.25 3161 |   -2.70 3123 |  -39.45 3140 |  Wagner
3162  Marisa Gant               =  -7.40      265  |   -4.06 3159 |   -3.33 3154 |  -37.24 3127 |  Chicago St.
```
