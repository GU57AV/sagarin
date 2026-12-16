# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-15. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 15 Tuesday, 1889 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 87+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.7 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.38      436  |   +6.02    2 |   +4.36    2 |  +53.27    2 |  LSU
   2  Jada Williams             =  +9.59      435  |   +5.30    8 |   +4.29    3 |  +51.82    4 |  LSU
   3  JuJu Watkins              =  +9.48      350  |   +4.94   17 |   +4.54    1 |  +37.76   49 |  Southern California
   4  Syla Swords               =  +9.09      350  |   +5.47    5 |   +3.62   15 |  +44.56   18 |  Michigan
   5  Ajsa Sivka                =  +8.99      315  |   +5.16   12 |   +3.83    8 |  +45.57   14 |  Kentucky
   6  Olivia Olson              =  +8.74      341  |   +5.09   14 |   +3.64   14 |  +44.66   17 |  Michigan
   7  Zamareya Jones            =  +8.40      394  |   +5.21   10 |   +3.19   31 |  +34.61   72 |  Louisville
   8  Te'Yala Delfosse          =  +8.21      332  |   +5.35    6 |   +2.85   57 |  +43.57   24 |  Michigan
   9  Grace Knox                =  +8.13      336  |   +4.23   34 |   +3.90    6 |  +55.40    1 |  LSU
  10  Jayda Clark               =  +8.09      333  |   +4.93   19 |   +3.16   32 |  +40.62   33 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.03      272  |   +6.08    1 |   +1.95  225 |  +46.67   10 |  Texas
  12  Tessa Johnson             =  +7.99      355  |   +5.10   13 |   +2.89   50 |  +31.41  109 |  South Carolina
  13  Aubrey Galvan             =  +7.84      384  |   +5.31    7 |   +2.54   85 |  +34.16   79 |  Vanderbilt
  14  Hannah Hidalgo            =  +7.71      411  |   +5.22    9 |   +2.49   93 |  +30.84  119 |  Notre Dame
  15  Madison Booker            =  +7.48      353  |   +4.94   18 |   +2.53   86 |  +38.50   45 |  Texas
  16  Saniyah Hall              =  +7.38      309  |   +4.41   33 |   +2.97   46 |  +36.90   57 |  Southern California
  17  Kendall Dudley            =  +7.36      295  |   +4.59   26 |   +2.77   65 |  +43.69   23 |  Michigan
  18  Jaloni Cambridge          =  +7.19      356  |   +5.17   11 |   +2.02  203 |  +29.05  146 |  Ohio St.
  19  Dallas Loughridge         =  +7.19      304  |   +4.93   20 |   +2.26  137 |  +44.15   22 |  Michigan
  20  Joyce Edwards             =  +7.16      299  |   +4.44   31 |   +2.72   69 |  +32.79   89 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Yuting Deng               =  +7.11      344  |   +5.68    3 |   +1.43  427 |  +28.72  154 |  Oklahoma St.
  22  Clara Strack              =  +7.08      277  |   +3.34   88 |   +3.73   11 |  +45.19   15 |  Kentucky
  23  Berry Wallace             =  +7.03      295  |   +5.57    4 |   +1.46  412 |  +40.69   32 |  Illinois
  24  Donovyn Hunter            =  +6.99      311  |   +3.61   68 |   +3.38   23 |  +30.79  120 |  UCLA
  25  Bryanna Preston           =  +6.94      266  |   +4.72   24 |   +2.21  153 |  +39.06   41 |  Texas
  26  Tajianna Roberts          =  +6.93      397  |   +4.62   25 |   +2.31  125 |  +30.37  127 |  Louisville
  27  Jazzy Davidson            =  +6.88      339  |   +5.00   15 |   +1.88  251 |  +34.51   74 |  Southern California
  28  Chloe Kitts               =  +6.87      259  |   +3.82   53 |   +3.05   36 |  +32.57   93 |  South Carolina
  29  Jadyn Wooten              =  +6.87      403  |   +4.42   32 |   +2.45   97 |  +33.84   82 |  TCU
  30  MiLaysia Fulwiley         =  +6.82      303  |   +3.04  109 |   +3.78   10 |  +51.22    6 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jenica Lewis              =  +6.81      330  |   +4.94   16 |   +1.86  262 |  +31.22  111 |  Notre Dame
  32  Tianna Thompson           =  +6.76      306  |   +4.47   30 |   +2.30  130 |  +39.42   39 |  Baylor
  33  Sarah Strong              =  +6.72      408  |   +3.50   74 |   +3.23   28 |  +14.50  536 |  UConn
  34  Grace Grocholski          =  +6.67      380  |   +3.80   54 |   +2.87   54 |  +28.10  164 |  Minnesota
  35  Kylee Kitts               =  +6.55      286  |   +3.73   59 |   +2.82   60 |  +31.78  102 |  Ohio St.
  36  Agot Makeer               =  +6.46      302  |   +4.80   22 |   +1.65  328 |  +28.33  160 |  South Carolina
  37  Samyha Suffren            =  +6.41      311  |   +3.97   42 |   +2.44   98 |  +31.21  112 |  Virginia Tech
  38  Gal Raviv                 =  +6.39      396  |   +3.75   58 |   +2.64   78 |  +24.89  232 |  Miami (FL)
  39  Avery Howell              =  +6.36      331  |   +4.22   35 |   +2.14  168 |  +30.07  132 |  Washington
  40  Imari Berry               =  +6.35      333  |   +4.50   29 |   +1.85  266 |  +34.01   81 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Sienna Betts              =  +6.35      266  |   +2.79  142 |   +3.56   16 |  +31.69  104 |  UCLA
  42  Ashlynn Shade             =  +6.34      359  |   +4.58   27 |   +1.76  291 |  +15.85  495 |  UConn
  43  ZaKiyah Johnson           =  +6.22      334  |   +3.58   70 |   +2.64   77 |  +52.53    3 |  LSU
  44  Monique Bobongie          =  +6.21      299  |   +3.00  112 |   +3.20   30 |  +34.46   75 |  Michigan St.
  45  Kathy-Emma Otto           =  +6.20      231  |   +2.79  143 |   +3.41   22 |  +37.07   55 |  Michigan St.
  46  KK Arnold                 =  +6.18      345  |   +3.15  100 |   +3.03   38 |  +16.43  477 |  UConn
  47  Kaylene Smikle            =  +6.15      363  |   +3.90   48 |   +2.25  142 |  +29.69  135 |  Tennessee
  48  Trinity Turner            =  +6.10      354  |   +3.99   41 |   +2.11  177 |  +34.54   73 |  Baylor
  49  Mikayla Blakes            =  +6.10      402  |   +3.67   65 |   +2.43   99 |  +30.29  129 |  Vanderbilt
  50  Gabby Minus               =  +6.06      290  |   +3.25   94 |   +2.81   61 |  +34.41   76 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kate Koval                =  +6.05      309  |   +4.05   38 |   +2.00  212 |  +36.59   58 |  Baylor
  52  LeeLee Bell               =  +6.01      339  |   +2.89  126 |   +3.12   34 |  +26.96  189 |  Oklahoma
  53  Addy Nyemchek             =  +6.00      363  |   +4.00   40 |   +2.00  213 |  +25.65  210 |  Indiana
  54  Jerzy Robinson            =  +6.00      244  |   +3.69   63 |   +2.31  122 |  +32.76   91 |  South Carolina
  55  Kennedy Blair             =  +5.94      347  |   +3.52   73 |   +2.42  100 |  +31.29  110 |  Michigan St.
  56  Diana Collins             =  +5.92      276  |   +2.42  213 |   +3.50   18 |  +41.20   29 |  Kentucky
  57  Liv McGill                =  +5.92      338  |   +4.13   37 |   +1.79  281 |  +27.20  184 |  Oklahoma St.
  58  Destiny Jackson           =  +5.91      180  |   +3.65   66 |   +2.26  139 |  +49.71    7 |  Illinois
  59  Laila Reynolds            =  +5.90      299  |   +2.22  263 |   +3.68   12 |  +46.70    9 |  LSU
  60  Kennedy Smith             =  +5.89      326  |   +3.69   64 |   +2.20  157 |  +32.02   99 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Zya Vann                  =  +5.86      253  |   +3.55   72 |   +2.32  119 |  +40.53   36 |  Texas
  62  Amiah Hargrove            =  +5.83      228  |   +2.03  317 |   +3.81    9 |  +40.53   35 |  Nebraska
  63  Mackenly Randolph         =  +5.83      255  |   +4.91   21 |   +0.92  717 |  +32.48   95 |  Louisville
  64  Jade Tillman              =  +5.81      221  |   +3.77   56 |   +2.04  198 |  +34.90   68 |  Ole Miss
  65  Jovana Popovic            =  +5.80      398  |   +3.01  110 |   +2.79   62 |  +12.98  585 |  UConn
  66  Clara Bielefeld           =  +5.73      261  |   +2.19  271 |   +3.54   17 |  +37.50   53 |  TCU
  67  Jordyn Jackson            =  +5.72      227  |   +3.83   52 |   +1.89  245 |  +32.23   98 |  Maryland
  68  Addi Mack                 =  +5.69      337  |   +2.80  139 |   +2.89   51 |  +24.20  253 |  Maryland
  69  Zahirah Walton            =  +5.69      343  |   +3.00  111 |   +2.68   72 |  +21.72  322 |  West Virginia
  70  Jacy Abii                 =  +5.68      337  |   +3.47   78 |   +2.21  154 |  +30.04  133 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Sahara Williams           =  +5.67      376  |   +3.38   84 |   +2.29  131 |  +25.77  207 |  Oklahoma
  72  Elif Istanbulluoglu       =  +5.65      273  |   +2.45  206 |   +3.20   29 |  +33.41   86 |  Louisville
  73  Emely Rodriguez           =  +5.65      269  |   +1.79  393 |   +3.86    7 |  +21.23  342 |  Syracuse
  74  Chazadi Wright            =  +5.64      396  |   +3.37   86 |   +2.28  134 |  +23.05  284 |  Iowa
  75  Leila Wells               =  +5.63      343  |   +2.73  151 |   +2.90   49 |  +28.46  158 |  Virginia Tech
  76  Sayvia Sellers            =  +5.60      316  |   +4.02   39 |   +1.58  359 |  +29.28  142 |  Washington
  77  Solè Williams             =  +5.59      327  |   +3.69   62 |   +1.90  243 |  +23.88  263 |  Florida St.
  78  Favour Nwaedozi           =  +5.59      289  |   +3.37   85 |   +2.22  152 |  +27.79  172 |  Mississippi St.
  79  Asia Boone                =  +5.57      302  |   +3.11  105 |   +2.46   96 |  +39.22   40 |  Kentucky
  80  Britt Prince              =  +5.56      300  |   +3.34   89 |   +2.22  149 |  +35.24   65 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Taylor Stremlow           =  +5.48      256  |   +3.69   60 |   +1.78  283 |  +27.66  176 |  Iowa
  82  Gretchen Dolan            =  +5.47      243  |   +3.46   80 |   +2.01  208 |  +40.25   37 |  Illinois
  83  Riley Nelson              =  +5.44      211  |   +1.95  346 |   +3.50   19 |  +24.19  255 |  Duke
  84  Milou van Vliet           =  +5.43      181  |   +3.24   95 |   +2.20  159 |  +27.22  183 |  Fairfield
  85  Aaliyah Crump             =  +5.42      227  |   +2.45  204 |   +2.97   45 |  +23.22  280 |  Duke
  86  Courtney Ogden            =  +5.38      220  |   +2.01  323 |   +3.37   24 |  +42.36   27 |  Michigan
  87  Fadima Tall               =  +5.31      408  |   +3.94   44 |   +1.37  450 |  +12.32  614 |  Princeton
  88  Taliyah Henderson         =  +5.29      308  |   +2.13  286 |   +3.16   33 |  +26.39  198 |  Clemson
  89  Talaysia Cooper           =  +5.29      308  |   +1.85  376 |   +3.44   20 |  +28.72  153 |  Ole Miss
  90  Gia Cooke                 =  +5.29      371  |   +3.80   55 |   +1.50  394 |  +20.59  358 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Madison St. Rose          =  +5.29      351  |   +4.73   23 |   +0.56 1027 |  +28.96  149 |  Notre Dame
  92  Tilda Trygger             =  +5.27      271  |   +2.94  117 |   +2.34  116 |  +30.57  122 |  Washington
  93  Jessie-May Hall           =  +5.27      279  |   +4.55   28 |   +0.72  875 |  +31.83  100 |  TCU
  94  Tamar Singer              =  +5.25      428  |   +1.29  612 |   +3.96    5 |  +26.47  197 |  Butler
  95  Allison Weidner           =  +5.24      219  |   +2.87  129 |   +2.36  111 |  +38.78   42 |  Nebraska
  96  Jessica Dimaro            =  +5.20      260  |   +2.21  266 |   +2.99   42 |  +30.47  124 |  Virginia Tech
  97  KK Bransford              =  +5.18      272  |   +2.34  229 |   +2.83   59 |  +27.94  166 |  UCLA
  98  Aaliyah Moore             =  +5.15      261  |   +2.65  165 |   +2.49   92 |  +28.94  150 |  Tennessee
  99  Alayna West               =  +5.11      317  |   +3.15  101 |   +1.96  218 |  +31.49  108 |  Alabama
 100  Sara Sambolic             =  +5.11      163  |   +2.80  140 |   +2.30  126 |  +40.74   31 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Theryn Hallock            =  +5.07      276  |   +2.55  189 |   +2.53   88 |  +31.81  101 |  Michigan St.
 102  Jordan Lee                =  +5.07      338  |   +2.81  138 |   +2.26  138 |  +27.00  188 |  South Carolina
 103  Lizzy Spaight             =  +5.06      157  |   +2.73  153 |   +2.33  117 |  +45.99   13 |  Texas
 104  McKinna Brackens          =  +5.05      355  |   +3.49   76 |   +1.56  369 |  +26.55  196 |  Arizona St.
 105  Uche Izoje                =  +5.03      321  |   +2.36  225 |   +2.67   73 |  +19.23  395 |  Syracuse
 106  Laila Hull                =  +5.02      230  |   +2.71  154 |   +2.31  121 |  +22.87  288 |  North Carolina
 107  Clara Silva               =  +5.01      339  |   +2.85  133 |   +2.16  166 |  +31.70  103 |  TCU
 108  Amari Whiting             =  +5.01      298  |   +1.69  429 |   +3.31   25 |  +24.88  234 |  Iowa
 109  Ahnay Adams               =  +5.00      353  |   +2.69  157 |   +2.31  123 |  +23.71  266 |  Miami (FL)
 110  Libby Fandel              =  +5.00      394  |   +3.13  103 |   +1.87  259 |  +12.88  588 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Naomi White               =  +4.99      324  |   +2.92  119 |   +2.07  190 |  +25.93  203 |  Tennessee
 112  Timea Gardiner            =  +4.94      253  |   +2.94  116 |   +2.00  211 |  +29.46  140 |  UCLA
 113  Gisella Maul              =  +4.93      308  |   +3.12  104 |   +1.81  275 |  +25.15  229 |  California
 114  Tara Daye                 =  +4.91      395  |   +3.26   92 |   +1.65  329 |  +23.43  274 |  Rutgers
 115  Jada Eads                 =  +4.90      308  |   +2.37  222 |   +2.52   90 |  +26.27  201 |  Tennessee
 116  Savannah Swords           =  +4.90      271  |   +3.20   97 |   +1.69  314 |  +36.07   62 |  Kentucky
 117  McKenna Woliczko          =  +4.88      309  |   +4.15   36 |   +0.74  860 |  +25.35  218 |  Iowa
 118  Amarachi Kimpson          =  +4.88      365  |   +2.63  170 |   +2.26  140 |  +23.41  275 |  Miami (FL)
 119  Ava Heiden                =  +4.86      293  |   +1.87  373 |   +2.99   44 |  +25.18  226 |  Iowa
 120  Zakiya Stephenson         =  +4.85      341  |   +1.92  351 |   +2.93   47 |  +16.95  457 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Brooklyn Stewart          =  +4.82      278  |   +2.89  127 |   +1.93  231 |  +27.90  168 |  Oklahoma
 122  Natalie Kussow            =  +4.79      371  |   +3.69   61 |   +1.10  595 |  +25.67  209 |  Minnesota
 123  Daniela Abies             =  +4.76      330  |   +3.05  108 |   +1.71  304 |  +19.76  378 |  St. John's (NY)
 124  Me'Arah O'Neal            =  +4.75      266  |   +1.89  367 |   +2.87   55 |  +40.58   34 |  Kentucky
 125  Laci Steele               =  +4.75      241  |   +1.33  594 |   +3.42   21 |  +24.61  247 |  Wisconsin
 126  Shaila Nde                =  +4.74      410  |   +2.44  209 |   +2.30  128 |  +18.37  421 |  Kansas St.
 127  Brihanna Crittendon       =  +4.73      186  |   +1.06  725 |   +3.67   13 |  +39.49   38 |  Texas
 128  Anovia Sheals             =  +4.71      420  |   +2.92  118 |   +1.79  282 |  +10.61  693 |  George Mason
 129  Aaliyah Chavez            =  +4.70      326  |   +2.32  234 |   +2.38  107 |  +18.93  404 |  Oklahoma
 130  Toby Fournier             =  +4.70      198  |   +2.40  220 |   +2.30  127 |  +22.38  306 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.69      231  |   +3.96   43 |   +0.73  864 |  +37.64   51 |  Illinois
 132  Jada Richard              =  +4.69      332  |   +2.40  218 |   +2.29  133 |  +26.34  199 |  Ole Miss
 133  Kate Harpring             =  +4.64      348  |   +2.53  193 |   +2.11  180 |  +14.46  537 |  North Carolina
 134  Alicia Tournebize         =  +4.64      126  |   +2.17  277 |   +2.47   95 |  +44.21   21 |  South Carolina
 135  Natalie Potts             =  +4.62      231  |   +3.13  102 |   +1.49  404 |  +36.47   59 |  Nebraska
 136  Madison Morson            =  +4.61      272  |   +1.62  449 |   +2.99   43 |  +27.04  187 |  Arizona St.
 137  Desiree Wooten            =  +4.60      425  |   +2.62  172 |   +1.98  216 |  +12.46  603 |  NC State
 138  Lena Girardi              =  +4.60      356  |   +2.80  141 |   +1.80  277 |  +20.79  353 |  Utah
 139  Ava Watson                =  +4.58      323  |   +2.18  274 |   +2.40  106 |  +23.89  262 |  Ohio St.
 140  Ayla McDowell             =  +4.54       93  |   +2.20  269 |   +2.34  115 |  +51.41    5 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Karlee White              =  +4.54      386  |   +3.35   87 |   +1.18  548 |   +8.30  826 |  Harvard
 142  Taissa Queiroz            =  +4.52      255  |   +1.67  435 |   +2.85   58 |  +20.09  369 |  North Carolina
 143  Maya Makalusky            =  +4.52      289  |   +2.91  124 |   +1.61  346 |  +27.69  175 |  Indiana
 144  Anna Minaeva              =  +4.49      231  |   +2.12  288 |   +2.37  110 |  +44.37   19 |  LSU
 145  Aniya Trent               =  +4.48      293  |   +2.65  166 |   +1.83  272 |  +27.81  170 |  Virginia Tech
 146  Kate Sears                =  +4.46      300  |   +2.61  179 |   +1.85  268 |  +27.50  178 |  Virginia Tech
 147  Devin Coppinger           =  +4.46      310  |   +3.45   81 |   +1.00  657 |  +26.73  193 |  Washington
 148  Skye Belker               =  +4.46      402  |   +1.69  428 |   +2.76   66 |  +11.59  641 |  Princeton
 149  Rashunda Jones            =  +4.44      366  |   +2.73  152 |   +1.71  303 |  +25.01  231 |  Arizona St.
 150  Lanie Grant               =  +4.43      349  |   +3.88   50 |   +0.54 1039 |  +29.53  139 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Mykelle Richards          =  +4.41      183  |   +1.40  553 |   +3.01   40 |  +37.03   56 |  Alabama
 152  Lety Vasconcelos          =  +4.40      154  |   +1.52  496 |   +2.88   53 |  +44.94   16 |  Illinois
 153  Reese Beaty               =  +4.39      339  |   +2.87  130 |   +1.53  377 |  +22.78  292 |  Mississippi St.
 154  Edina Strausz             =  +4.36      288  |   +2.14  285 |   +2.22  151 |  +24.08  256 |  Tulane
 155  Naomi Jones               =  +4.31      243  |   +2.73  149 |   +1.58  363 |  +28.96  147 |  Alabama
 156  Sophia Vital              =  +4.31      365  |   +2.29  238 |   +2.01  205 |  +13.85  554 |  Rhode Island
 157  Meredith Venner           =  +4.29      190  |   +3.18   98 |   +1.11  585 |  +35.40   64 |  Pittsburgh
 158  Maddie Webber             =  +4.27      209  |   +3.26   93 |   +1.01  653 |  +37.61   52 |  Illinois
 159  Mackenzie Nelson          =  +4.26      386  |   +0.24 1345 |   +4.02    4 |  +21.84  317 |  Clemson
 160  Ashlyn Watkins            =  +4.24      231  |   +2.45  207 |   +1.80  278 |  +28.49  157 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Nunu Agara                =  +4.24      307  |   +1.48  514 |   +2.76   67 |  +21.12  345 |  Maryland
 162  Blanca Quinonez           =  +4.24      284  |   +1.23  643 |   +3.01   41 |  +12.42  606 |  UConn
 163  Chyra Evans               =  +4.22      306  |   +2.16  280 |   +2.06  193 |  +21.55  326 |  Utah
 164  Reese Ross                =  +4.21      305  |   +2.29  237 |   +1.91  238 |  +34.02   80 |  Baylor
 165  Mia Woolfolk              =  +4.20      315  |   +2.09  298 |   +2.11  175 |  +29.37  141 |  Vanderbilt
 166  Alana Obianozie           =  +4.18      280  |   +1.57  473 |   +2.61   80 |  +21.17  344 |  Louisiana Tech
 167  Taylor Feldman            =  +4.18      158  |   +2.08  301 |   +2.09  184 |  +25.57  211 |  High Point
 168  Kailey Woolston           =  +4.16      378  |   +2.65  167 |   +1.51  383 |  +20.78  354 |  BYU
 169  Jess-Mine Zodia           =  +4.16      209  |   +1.99  329 |   +2.17  165 |  +26.86  191 |  Miami (FL)
 170  Sara Okeke                =  +4.13      245  |   +3.89   49 |   +0.24 1354 |  +34.21   77 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Ashley Sofilkanich        =  +4.13      184  |   +1.89  364 |   +2.23  146 |  +42.82   25 |  Michigan
 172  Kennedy Cambridge         =  +4.12      343  |   +0.81  889 |   +3.31   26 |  +22.91  286 |  Ohio St.
 173  Rylie Theuerkauf          =  +4.12      294  |   +2.41  216 |   +1.71  307 |  +27.07  185 |  Tennessee
 174  Brooklyn Meyer            =  +4.09      278  |   +3.93   45 |   +0.16 1431 |   +5.44 1029 |  South Dakota St.
 175  Lara Somfai               =  +4.08      311  |   +2.09  297 |   +1.98  215 |  +31.65  105 |  TCU
 176  Leah Macy                 =  +4.07      382  |   +2.42  212 |   +1.65  331 |  +25.42  215 |  Notre Dame
 177  Brinley Cannon            =  +4.06      337  |   +2.45  208 |   +1.62  342 |  +21.45  331 |  BYU
 178  Lucia Yenes               =  +4.06      245  |   +3.10  106 |   +0.96  689 |  +16.14  487 |  San Francisco
 179  Judit Valero              =  +4.05      350  |   +0.82  878 |   +3.23   27 |  +26.90  190 |  Butler
 180  Malia Samuels             =  +4.04      368  |   +1.97  335 |   +2.07  191 |  +22.52  300 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Delaney Thomas            =  +4.02      195  |   +1.81  389 |   +2.21  156 |  +21.53  327 |  Duke
 182  Qadence Samuels           =  +4.01      386  |   +2.67  162 |   +1.34  465 |  +11.43  650 |  NC State
 183  Madison Greene            =  +4.01      249  |   +1.93  348 |   +2.08  189 |  +31.10  114 |  Vanderbilt
 184  Julia Scott               =  +4.00      194  |   +2.62  174 |   +1.38  444 |  +29.57  137 |  Clemson
 185  Bri McDaniel              =  +4.00      256  |   +1.83  383 |   +2.17  164 |  +18.91  406 |  Maryland
 186  Kennadi Williams          =  +3.99      214  |   +1.21  651 |   +2.78   63 |  +34.98   67 |  Nebraska
 187  Adriana Díaz              =  +3.99      194  |   +3.86   51 |   +0.13 1464 |  +28.09  165 |  Ohio St.
 188  Isimenme Ozzy-Momodu      =  +3.99      202  |   +2.66  164 |   +1.33  468 |  +28.75  152 |  Oklahoma
 189  Claire Johnson            =  +3.97      298  |   +2.02  319 |   +1.94  227 |  +16.61  473 |  Murray St.
 190  Audi Crooks               =  +3.96      348  |   +2.50  198 |   +1.46  410 |  +22.87  289 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kiyomi McMiller           =  +3.96      283  |   +2.28  243 |   +1.68  319 |  +12.63  596 |  Florida
 192  Sienna Harvey             =  +3.94      374  |   +1.91  355 |   +2.03  202 |  +19.05  401 |  Iowa St.
 193  Taryn Barbot              =  +3.93      380  |   +2.63  171 |   +1.31  478 |  +24.45  251 |  Pittsburgh
 194  Taliah Scott              =  +3.93      357  |   +3.22   96 |   +0.71  884 |  +30.28  130 |  Baylor
 195  Elsa Lemmilä              =  +3.92      275  |   +1.03  744 |   +2.89   52 |  +24.70  242 |  Ohio St.
 196  Diawna Carter-Hartley     =  +3.91      245  |   +2.68  159 |   +1.24  514 |  +12.99  584 |  Xavier
 197  Tzoana Tampakou           =  +3.89      239  |   +1.78  399 |   +2.11  176 |  +21.80  319 |  Kansas St.
 198  Madison Francis           =  +3.88      312  |   +3.09  107 |   +0.79  812 |  +22.40  304 |  Mississippi St.
 199  Logan Nissley             =  +3.87      162  |   +2.92  120 |   +0.95  696 |  +34.21   78 |  Nebraska
 200  Saniya Jackson            =  +3.87      377  |   +1.74  409 |   +2.13  170 |  +25.16  228 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Olivia Hutcherson         =  +3.87      373  |   +1.61  451 |   +2.25  141 |   +9.93  733 |  Princeton
 202  Jordan Marshall           =  +3.86      319  |   +1.10  706 |   +2.76   68 |  +18.92  405 |  Louisiana Tech
 203  Macie Phifer              =  +3.86      246  |   +1.50  504 |   +2.36  113 |  +22.13  312 |  Mississippi St.
 204  Bella Hines               =  +3.85      259  |   +1.77  400 |   +2.08  188 |  +33.25   87 |  TCU
 205  Autumn Fleary             =  +3.85      210  |   +1.90  359 |   +1.95  224 |  +19.45  387 |  Duke
 206  Kennedy Simpson           =  +3.84      198  |   +2.22  260 |   +1.62  340 |  +30.86  118 |  Tulane
 207  Sydney Benally            =  +3.84      345  |   +2.23  253 |   +1.61  349 |  +22.23  310 |  BYU
 208  Tatum Greene              =  +3.84      282  |   +1.42  537 |   +2.41  101 |  +23.56  272 |  Florida St.
 209  Tjasa Turnsek             =  +3.84      325  |   +1.73  413 |   +2.11  179 |  +19.73  380 |  Iowa St.
 210  Kennedy Fauntleroy        =  +3.83      344  |   +2.63  169 |   +1.20  540 |  +23.15  282 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Justine Loubens           =  +3.83       89  |   +1.78  395 |   +2.05  196 |  +46.15   12 |  South Carolina
 212  Caliyah DeVillasee        =  +3.83      390  |   +2.53  192 |   +1.30  486 |  +11.31  652 |  Cincinnati
 213  Alexia Weaver             =  +3.82      342  |   +1.92  353 |   +1.90  244 |  +17.16  453 |  Louisiana Tech
 214  Lola Lampley              =  +3.79      210  |   +1.77  402 |   +2.02  204 |  +42.81   26 |  LSU
 215  Alex-Anne Bessette        =  +3.79      234  |   +2.82  136 |   +0.97  677 |  +22.55  298 |  Iowa St.
 216  Meredith Mayes            =  +3.78      154  |   +2.21  267 |   +1.56  365 |  +24.71  240 |  Abilene Christian
 217  Shawnee Nordstrom         =  +3.78      311  |   +2.56  187 |   +1.21  533 |  +13.56  563 |  LMU (CA)
 218  Mara Braun                =  +3.77      381  |   +2.85  132 |   +0.92  718 |  +23.60  269 |  Minnesota
 219  Nya Smith                 =  +3.76      359  |   +2.28  244 |   +1.49  401 |  +19.08  399 |  Georgia
 220  Jana Sallman              =  +3.76      217  |   +1.82  384 |   +1.93  232 |  +14.87  520 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Giselle Janowski          =  +3.76      196  |   +1.53  493 |   +2.22  150 |  +22.86  290 |  Wisconsin
 222  Mecailin Marshall         =  +3.76      266  |   +2.22  261 |   +1.53  376 |  +18.80  411 |  Colorado
 223  Mia Pauldo                =  +3.75      480  |   +2.78  144 |   +0.97  676 |  +19.37  393 |  Rutgers
 224  Ryann Bennett             =  +3.75      205  |   +2.88  128 |   +0.87  749 |  +31.08  115 |  Southern California
 225  Tianna Chambers           =  +3.75      311  |   +1.99  327 |   +1.76  292 |  +27.79  171 |  Alabama
 226  Ace Austin                =  +3.73      436  |   +2.62  175 |   +1.12  582 |  +24.19  254 |  Alabama
 227  Cearah Parchment          =  +3.72      166  |   +2.61  177 |   +1.11  589 |  +38.29   46 |  Illinois
 228  Ny'Ceara Pryor            =  +3.70      381  |   +2.26  247 |   +1.44  424 |  +16.73  468 |  St. John's (NY)
 229  Ayanna-Sarai Darrington   =  +3.69      182  |   +2.11  293 |   +1.58  360 |  +30.57  121 |  Arizona St.
 230  Chloe Briggs              =  +3.69      350  |   +1.80  390 |   +1.88  252 |  +10.09  725 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Laia Conesa               =  +3.68      310  |   +2.58  184 |   +1.11  592 |  +19.88  375 |  Utah
 232  Lola Donez                =  +3.68      275  |   +1.37  567 |   +2.31  124 |  +19.38  391 |  Fresno St.
 233  Hannah Chicken            =  +3.67      301  |   +1.72  417 |   +1.96  220 |  +17.06  454 |  Illinois St.
 234  Claire O'Connor           =  +3.67      193  |   +2.22  264 |   +1.45  414 |  +22.33  308 |  Colorado
 235  Camille Williams          =  +3.67      128  |   +2.82  135 |   +0.85  767 |  +44.33   20 |  TCU
 236  Kennedy Klick             =  +3.67      191  |   +2.96  114 |   +0.71  883 |  +28.50  156 |  Minnesota
 237  Amori Jarrett             =  +3.66      231  |   +1.90  360 |   +1.76  288 |  +16.88  460 |  Rhode Island
 238  Vernell Atamah            =  +3.65      193  |   +1.95  345 |   +1.70  311 |  +37.66   50 |  Vanderbilt
 239  Fatou Diakite             =  +3.65      299  |   +2.76  146 |   +0.89  739 |  +17.47  447 |  South Fla.
 240  Brooke Quarles-Daniels    =  +3.64       98  |   +1.76  406 |   +1.89  246 |  +41.88   28 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Melissa Guillet           =  +3.64      251  |   +2.98  113 |   +0.66  928 |  +23.27  277 |  Mississippi St.
 242  Danyella Mporokoso        =  +3.63      306  |   +3.65   67 |   -0.02 1626 |  +17.36  449 |  Illinois St.
 243  Gina Garcia               =  +3.63      404  |   +2.73  150 |   +0.90  734 |  +16.69  469 |  Kansas St.
 244  Tori Oehrlein             =  +3.62      231  |   +3.38   82 |   +0.24 1349 |  +26.56  195 |  Minnesota
 245  Maddi Stewart             =  +3.62      163  |   +0.97  779 |   +2.66   76 |  +37.89   47 |  Nebraska
 246  Trinity Jones             =  +3.62      277  |   +1.07  723 |   +2.56   84 |  +20.33  365 |  Maryland
 247  Avary Cain                =  +3.62      342  |   +2.91  121 |   +0.71  882 |  +16.02  489 |  Oregon
 248  Hilke Feldrappe           =  +3.62      355  |   +0.91  816 |   +2.71   70 |   +9.85  737 |  Columbia
 249  Kennedy Sanders           =  +3.62      280  |   +2.12  290 |   +1.50  390 |  +18.31  425 |  Colorado
 250  Nevaeh Jackson            =  +3.61      402  |   +1.49  507 |   +2.12  174 |  +24.68  243 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kymora Johnson            =  +3.60      420  |   +3.56   71 |   +0.04 1569 |  +11.34  651 |  Virginia
 252  Lyla Coogen               =  +3.59       91  |   +1.54  489 |   +2.05  195 |  +33.12   88 |  Virginia
 253  Ashlyn Koupal             =  +3.59      219  |   +2.60  182 |   +0.99  663 |  +32.26   97 |  Nebraska
 254  Khamil Pierre             =  +3.58      397  |   +2.68  158 |   +0.90  729 |  +11.01  673 |  NC State
 255  Ari Long                  =  +3.58      392  |   +2.53  194 |   +1.05  625 |  +14.60  535 |  Oregon
 256  Rachael Okokoh            =  +3.57      176  |   +0.86  850 |   +2.71   71 |  +32.76   90 |  Ole Miss
 257  Sofia Ceppellotti         =  +3.56      348  |   +2.32  233 |   +1.24  511 |  +24.68  244 |  Texas St.
 258  Mary Moses Amaniyo        =  +3.56      273  |   +1.20  658 |   +2.36  112 |   +9.95  732 |  UTEP
 259  Ambrosia Cole             =  +3.56      364  |   +1.29  611 |   +2.27  135 |  +13.18  575 |  Texas Tech
 260  Savannah Catalon          =  +3.56      439  |   +1.36  573 |   +2.19  160 |   +2.79 1266 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Nikki Kerstein            =  +3.56      173  |   +1.50  506 |   +2.06  192 |  +27.88  169 |  Wisconsin
 262  Kenzie Hare               =  +3.54      385  |   +2.22  262 |   +1.32  469 |  +21.41  332 |  Indiana
 263  Evalyse Cole              =  +3.54      287  |   +0.92  806 |   +2.62   79 |   +7.86  853 |  Toledo
 264  Kylie Torrence            =  +3.52      269  |   +1.21  656 |   +2.32  120 |  +28.96  148 |  Alabama
 265  Cassie Gallagher          =  +3.52      327  |   +2.44  210 |   +1.08  610 |   +7.15  901 |  Marshall
 266  Divine Tumba              =  +3.51      202  |   +1.95  344 |   +1.56  366 |  +22.91  287 |  West Virginia
 267  Olivia Vukosa             =  +3.51      185  |   +0.47 1153 |   +3.04   37 |  +15.20  513 |  UConn
 268  Ruby Perkins              =  +3.48      342  |   +1.02  752 |   +2.47   94 |  +21.11  347 |  California
 269  Marta Llompart            =  +3.48      405  |   +2.25  251 |   +1.23  522 |  +13.20  573 |  Houston
 270  Jade Weathersby           =  +3.48      205  |   +1.98  332 |   +1.50  393 |  +13.34  570 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Stailee Heard             =  +3.48      400  |   +2.61  176 |   +0.86  755 |  +20.58  359 |  Oklahoma St.
 272  Nevaeh Foster             =  +3.47      329  |   +1.37  571 |   +2.11  183 |  +12.59  597 |  UIC
 273  Carys Baker               =  +3.47      292  |   +1.69  426 |   +1.78  284 |  +28.78  151 |  Louisville
 274  Tanja Valancic            =  +3.46      324  |   +2.13  287 |   +1.33  467 |   +2.43 1286 |  Washington St.
 275  Ja'Mia Harris             =  +3.46      276  |   +1.17  674 |   +2.29  132 |  +14.63  532 |  Auburn
 276  Jasmine Brown-Hagger      =  +3.45      217  |   +2.14  284 |   +1.31  479 |  +36.43   60 |  Illinois
 277  Gianna Corbitt            =  +3.43      255  |   +1.56  479 |   +1.87  257 |  +23.60  270 |  Miami (FL)
 278  Filipa Barros             =  +3.43      363  |   +2.50  199 |   +0.93  710 |  +17.64  439 |  Utah
 279  Rusne Augustinaite        =  +3.42      248  |   +1.17  673 |   +2.25  145 |  +24.80  235 |  Clemson
 280  Kennedie Shuler           =  +3.41      332  |   +2.52  195 |   +0.88  744 |   +7.02  908 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Lay Fantroy               =  +3.38      295  |   +1.19  668 |   +2.19  161 |  +25.28  222 |  Texas St.
 282  Achol Akot                =  +3.36      269  |   +2.04  313 |   +1.32  471 |  +14.71  526 |  North Carolina
 283  Nevaeh Thomas             =  +3.36      342  |   +2.26  246 |   +1.10  598 |  +15.55  501 |  Illinois St.
 284  Jana El Alfy              =  +3.35      141  |   +1.40  558 |   +1.95  223 |  +21.31  337 |  UConn
 285  Zennia Thomas             =  +3.33      271  |   +2.43  211 |   +0.90  730 |  +24.73  238 |  Rutgers
 286  Elodie Lutbert            =  +3.33      335  |   +2.23  258 |   +1.10  597 |  +14.68  527 |  Houston
 287  Blessing Adebanjo         =  +3.32      193  |   +0.79  904 |   +2.53   87 |  +24.60  248 |  Georgia
 288  Addison Baxter            =  +3.31      279  |   +1.08  717 |   +2.23  147 |  +16.98  455 |  Miami (OH)
 289  Anaya Hardy               =  +3.31      304  |   +1.59  465 |   +1.72  300 |  +25.53  212 |  Notre Dame
 290  Jessica Peterson          =  +3.30      281  |   +0.89  824 |   +2.41  103 |  +14.22  544 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Lainey Spear              =  +3.29      203  |   +1.98  331 |   +1.31  477 |  +16.60  474 |  Portland
 292  Janeya Grant              =  +3.29      302  |   +0.77  921 |   +2.52   91 |  +18.07  431 |  St. John's (NY)
 293  Erica Gribble             =  +3.29       99  |   +2.18  276 |   +1.11  588 |  +33.52   85 |  Virginia
 294  Taryn Sides               =  +3.29      457  |   +0.70  973 |   +2.59   81 |  +15.43  508 |  Kansas St.
 295  Oluchi Okananwa           =  +3.28      302  |   +2.95  115 |   +0.33 1244 |  +18.17  428 |  Maryland
 296  Chloe Sotell              =  +3.28      118  |   +1.87  370 |   +1.40  435 |  +41.09   30 |  Maryland
 297  Talexa Weeter             =  +3.27      176  |   +1.26  625 |   +2.01  206 |  +28.34  159 |  Oklahoma St.
 298  Madison O'Connor          =  +3.25      145  |   +0.59 1052 |   +2.67   74 |  +14.86  521 |  Montana St.
 299  Jordin Blackmon           =  +3.25      261  |   +1.54  490 |   +1.71  308 |  +20.67  356 |  Rice
 300  Trista Fayta              =  +3.24      352  |   +2.05  312 |   +1.19  543 |  +14.65  529 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Fliss Henderson           =  +3.24      321  |   +1.72  414 |   +1.52  381 |   +8.02  844 |  Columbia
 302  Destiny Agubata           =  +3.24      381  |   +2.86  131 |   +0.38 1197 |  +10.19  717 |  Georgetown
 303  Meghan Andersen           =  +3.23      320  |   +1.55  487 |   +1.68  318 |  +10.76  685 |  Fairfield
 304  Keziah Lofton             =  +3.22      100  |   +0.97  776 |   +2.25  144 |  +46.52   11 |  Oklahoma
 305  Ehis Etute                =  +3.21      383  |   +3.59   69 |   -0.38 2009 |  +14.39  541 |  Oregon
 306  Olivia Jones              =  +3.21      379  |   +2.41  215 |   +0.80  810 |   +6.98  912 |  Harvard
 307  Marya Boiko               =  +3.21      131  |   +1.20  657 |   +2.01  209 |  +36.15   61 |  Maryland
 308  Ellie Brueggemann         =  +3.21      212  |   +3.93   46 |   -0.72 2319 |  +23.26  278 |  Oklahoma St.
 309  Jordan Speiser            =  +3.19      343  |   +2.08  304 |   +1.11  587 |  +20.57  360 |  Oklahoma
 310  Aneisha Scott             =  +3.19      385  |   +2.81  137 |   +0.37 1210 |  +15.28  511 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Savannah Henderson        =  +3.18      273  |   +2.48  202 |   +0.71  885 |  +22.12  313 |  Florida St.
 312  Hope Hassmann             =  +3.18      282  |   +2.41  217 |   +0.77  830 |  +15.96  490 |  Idaho
 313  Nuria Jurjo               =  +3.18      240  |   +1.51  503 |   +1.67  323 |  +19.51  386 |  Miami (OH)
 314  Shania James              =  +3.17      326  |   +1.03  742 |   +2.13  172 |  +10.91  675 |  SMU
 315  Katie Collins             =  +3.16      311  |   +2.60  180 |   +0.55 1032 |  +10.28  712 |  Penn
 316  Meeyah Green              =  +3.15      179  |   +2.15  281 |   +1.00  660 |  +27.29  182 |  Clemson
 317  Adaline Sheplee           =  +3.14      286  |   +2.47  203 |   +0.67  918 |  +16.97  456 |  Wisconsin
 318  Anya McKenzie             =  +3.14      190  |   +1.73  411 |   +1.41  433 |  +16.67  470 |  New Hampshire
 319  Khyala Ngodu              =  +3.14      287  |   +1.55  488 |   +1.59  358 |  +18.64  413 |  West Virginia
 320  Arisa Ihara               =  +3.13      330  |   +2.66  163 |   +0.47 1112 |  +16.58  475 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Rainey Welson             =  +3.13      229  |   +1.19  664 |   +1.94  229 |  +20.11  368 |  Maryland
 322  Rachel Thatcher           =  +3.12      315  |   +2.16  278 |   +0.96  683 |  +10.52  700 |  Penn
 323  Payton Hull               =  +3.12      240  |   +1.84  381 |   +1.28  490 |  +18.34  423 |  Abilene Christian
 324  Erin Woodson              =  +3.12      214  |   +2.32  232 |   +0.80  811 |  +17.53  445 |  Abilene Christian
 325  Keanna Salave'a           =  +3.11      222  |   +1.20  660 |   +1.91  237 |  +18.38  420 |  Idaho
 326  Olivia Hamlin             =  +3.11      385  |   +2.71  155 |   +0.41 1173 |  +19.43  389 |  BYU
 327  Alisa Williams            =  +3.10      213  |   +1.60  455 |   +1.50  387 |  +24.64  246 |  Indiana
 328  Emilee Fox                =  +3.09      277  |   +3.75   57 |   -0.66 2268 |   +4.09 1155 |  South Dakota St.
 329  Taylor Barbot             =  +3.08      336  |   +2.39  221 |   +0.70  901 |  +23.94  259 |  Pittsburgh
 330  Dakota Howard             =  +3.07      244  |   +0.86  854 |   +2.21  155 |  +21.23  341 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Candy Edokpaigbe          =  +3.07      356  |   +1.40  554 |   +1.67  325 |  +10.81  681 |  San Francisco
 332  Rylee Little              =  +3.07      227  |   +1.91  358 |   +1.16  564 |  +23.23  279 |  Utah
 333  Sophie Burrows            =  +3.07      242  |   +2.83  134 |   +0.24 1357 |  +16.87  462 |  North Carolina
 334  Gigi Bower                =  +3.06      143  |   +1.49  509 |   +1.58  362 |  +12.82  590 |  Ohio
 335  Emma Broliron             =  +3.05      171  |   +1.41  546 |   +1.64  333 |  +28.22  161 |  Michigan St.
 336  Macie Arzner              =  +3.05      191  |   +1.51  500 |   +1.54  375 |  +27.74  173 |  Pittsburgh
 337  Ariyana Cradle            =  +3.05      201  |   +1.32  599 |   +1.73  299 |  +28.22  162 |  Louisville
 338  Edie Clarke               =  +3.04      272  |   +0.82  880 |   +2.23  148 |  +19.37  392 |  Clemson
 339  Bralyah Miller            =  +3.04      107  |   +2.09  300 |   +0.96  688 |  +17.87  436 |  North Texas
 340  Ciara Byars               =  +3.04       89  |   +1.78  396 |   +1.26  503 |  +47.08    8 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Grace Oliver              =  +3.03      293  |   +2.23  257 |   +0.81  801 |  +10.69  688 |  Boston College
 342  Addison Harris            =  +3.03      180  |   -0.06 1598 |   +3.09   35 |  +10.73  686 |  Montana St.
 343  Milan Brown               =  +3.03      336  |   +0.17 1400 |   +2.86   56 |  +16.63  472 |  Georgia
 344  Aliyahna Morris           =  +3.03      316  |   +2.11  294 |   +0.92  714 |   +9.75  742 |  Arizona
 345  Ellie Muller              =  +3.01      242  |   +3.27   90 |   -0.26 1871 |  +16.36  479 |  Missouri
 346  Cali Smallwood            =  +3.00      178  |   +2.57  185 |   +0.43 1151 |  +25.79  206 |  Mississippi St.
 347  Reniya Kelly              =  +2.99      323  |   +1.70  425 |   +1.30  484 |  +11.11  665 |  North Carolina
 348  Katie Fiso                =  +2.99      447  |   +3.93   47 |   -0.94 2501 |  +12.49  601 |  Oregon
 349  Jamison Philip            =  +2.98      176  |   +0.68  984 |   +2.30  129 |  +12.47  602 |  Montana St.
 350  Ruby Whitehorn            =  +2.97      340  |   +1.79  394 |   +1.18  549 |  +23.14  283 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Aiyana Mitchell           =  +2.97      223  |   +1.52  495 |   +1.45  420 |  +28.15  163 |  Vanderbilt
 352  Ahrray Young              =  +2.97      246  |   +1.10  713 |   +1.87  256 |  +10.76  684 |  UC Irvine
 353  Lili Krasovec             =  +2.97      309  |   +0.81  890 |   +2.16  167 |  +25.35  217 |  Butler
 354  Josephine Fontana         =  +2.95      287  |   +1.58  469 |   +1.37  449 |  +18.02  432 |  Richmond
 355  Jill Jekot                =  +2.95      263  |   +2.21  268 |   +0.74  856 |   +1.81 1334 |  Saint Joseph's
 356  Jailyn Banks              =  +2.95      256  |   +0.84  869 |   +2.11  178 |  +18.32  424 |  Georgia
 357  Stefanie Ingram           =  +2.94      365  |   +2.20  270 |   +0.74  858 |  +14.61  534 |  South Fla.
 358  Jayda Brown               =  +2.94      240  |   +0.28 1306 |   +2.66   75 |  +24.57  249 |  Tulane
 359  Lainie Douglas            =  +2.94      274  |   +1.91  357 |   +1.03  641 |   +9.81  739 |  Missouri St.
 360  Taylor Barnes             =  +2.94      357  |   +1.44  529 |   +1.49  395 |  +20.28  366 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Clare Coyle               =  +2.93      369  |   +1.01  757 |   +1.93  233 |  +12.77  591 |  Furman
 362  Aga Makurat               =  +2.93      340  |   +1.48  511 |   +1.45  419 |  +18.68  412 |  Florida St.
 363  Shannon Dowell            =  +2.93      304  |   +1.22  644 |   +1.71  306 |  +19.53  384 |  California
 364  Rhyan Mogel               =  +2.93      250  |   +1.22  650 |   +1.71  302 |  +12.76  592 |  Portland
 365  Albina Syla               =  +2.92      235  |   +1.85  377 |   +1.08  611 |  +24.65  245 |  California
 366  Journey Houston           =  +2.92      227  |   +2.28  242 |   +0.64  936 |  +21.36  334 |  Iowa
 367  Milena Lund               =  +2.92      174  |   +1.89  363 |   +1.03  645 |  +16.33  480 |  UMass Lowell
 368  Nene Ndiaye               =  +2.91      393  |   +2.42  214 |   +0.49 1084 |  +20.07  370 |  Oklahoma St.
 369  Leah Harmon               =  +2.91      275  |   +1.91  354 |   +0.99  664 |  +25.28  221 |  Minnesota
 370  Jacey Boesel              =  +2.90      207  |   +1.67  433 |   +1.23  524 |  +17.57  444 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Mailien Rolf              =  +2.90      306  |   +1.67  434 |   +1.23  527 |  +10.60  696 |  SMU
 372  Shay Bollin               =  +2.90      200  |   +1.65  439 |   +1.25  507 |  +21.10  348 |  Wisconsin
 373  Addison Deal              =  +2.90      295  |   +3.18   99 |   -0.28 1903 |  +17.36  450 |  Wisconsin
 374  Fatmata Janneh            =  +2.88      296  |   +2.18  272 |   +0.70  898 |  +23.70  267 |  Tennessee
 375  Sophie Glancey            =  +2.88      309  |   +2.89  125 |   -0.01 1620 |  +10.21  715 |  Santa Clara
 376  Bree Robinson             =  +2.88      386  |   +0.54 1097 |   +2.33  118 |  +11.83  630 |  James Madison
 377  Pania Davis               =  +2.87      131  |   +1.89  365 |   +0.99  667 |  +34.79   69 |  Southern California
 378  Riley Makalusky           =  +2.87      185  |   +1.42  542 |   +1.45  416 |  +26.57  194 |  Tennessee
 379  Grace McCallop            =  +2.86      199  |   +0.81  891 |   +2.05  194 |  +21.63  323 |  Arkansas
 380  Addison Bjorn             =  +2.86      177  |   +2.68  160 |   +0.18 1406 |  +33.82   84 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Kassie Ingram             =  +2.86      262  |   +1.12  697 |   +1.74  298 |   +8.52  813 |  Marshall
 382  Kendall Puryear           =  +2.85      297  |   +1.37  570 |   +1.48  406 |  +13.74  557 |  South Fla.
 383  Phoenix Stotijn           =  +2.84      259  |   +1.04  737 |   +1.80  280 |  +14.67  528 |  Auburn
 384  Maya Hernandez            =  +2.83      293  |   +1.28  614 |   +1.55  371 |  +11.68  636 |  LMU (CA)
 385  Mya Babbitt               =  +2.83      279  |   +2.10  295 |   +0.73  866 |  +19.56  383 |  Iowa St.
 386  Maddyn Greenway           =  +2.83      190  |   +1.56  483 |   +1.28  493 |  +35.80   63 |  Kentucky
 387  Mia Moore                 =  +2.83      370  |   +1.33  593 |   +1.50  392 |  +18.51  417 |  Clemson
 388  Natasa Tausova            =  +2.83      207  |   +2.12  289 |   +0.71  888 |  +14.44  538 |  San Francisco
 389  Samantha Voll             =  +2.82      258  |   +1.37  572 |   +1.45  415 |   +7.40  887 |  St. Thomas (MN)
 390  Anete Adler               =  +2.82      107  |   +1.79  391 |   +1.03  648 |  +27.07  186 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Lulu Twidale              =  +2.81      365  |   +1.85  375 |   +0.95  694 |  +19.32  394 |  California
 392  Emily Fisher              =  +2.80      167  |   +0.85  861 |   +1.96  221 |  +30.92  117 |  Nebraska
 393  Dionna Gray               =  +2.80      181  |   -0.22 1751 |   +3.02   39 |  +16.22  484 |  Arizona
 394  Gracie Merkle             =  +2.80      231  |   +2.05  310 |   +0.75  847 |  +25.27  224 |  Minnesota
 395  Maggie Mendelson          =  +2.80      256  |   +0.28 1313 |   +2.53   89 |   +9.43  762 |  Pepperdine
 396  Syvannah Dawson           =  +2.80      238  |   +2.35  228 |   +0.45 1132 |  +18.42  419 |  St. John's (NY)
 397  Camdyn Nelson             =  +2.79      372  |   +2.54  190 |   +0.24 1344 |   +5.94  997 |  Northwestern
 398  Prasayus Notoa            =  +2.78      305  |   +1.72  415 |   +1.06  620 |  +20.19  367 |  BYU
 399  Emma Risch                =  +2.76      252  |   +1.96  338 |   +0.80  808 |  +19.51  385 |  Florida St.
 400  Kyndal Walker             =  +2.76      172  |   +1.14  685 |   +1.62  344 |   +4.85 1076 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Breanna Williams          =  +2.76      183  |   +2.91  122 |   -0.15 1741 |  +15.75  498 |  Arizona
 402  Zoe Best                  =  +2.75      278  |   +0.86  847 |   +1.88  249 |   +4.09 1152 |  Charlotte
 403  Ally Sweeney              =  +2.73      414  |   +2.68  161 |   +0.06 1558 |  +14.02  550 |  Richmond
 404  EJ Bender                 =  +2.72      179  |   +2.65  168 |   +0.08 1539 |   +6.98  913 |  Villanova
 405  Brynn McGaughy            =  +2.72      269  |   +1.91  356 |   +0.81  797 |  +25.29  220 |  Washington
 406  Aniah Alexis              =  +2.72      352  |   +0.71  963 |   +2.01  207 |  +16.15  486 |  Rice
 407  Skylar Forbes             =  +2.71      342  |   +2.18  275 |   +0.53 1048 |  +16.49  476 |  West Virginia
 408  Johnea Donahue            =  +2.70      368  |   +2.75  147 |   -0.05 1645 |   +9.23  774 |  Georgetown
 409  Maya Foz                  =  +2.70      267  |   +1.48  515 |   +1.22  529 |   +9.41  763 |  Grand Canyon
 410  Bonnie Deas               =  +2.69      219  |   +0.83  872 |   +1.86  263 |  +23.94  260 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Grace Ezebilo             =  +2.69      365  |   +0.78  916 |   +1.91  239 |   +8.25  829 |  SMU
 412  Emily McElmurry           =  +2.68      262  |   +2.10  296 |   +0.59  991 |   +8.24  831 |  Eastern Wash.
 413  Halle Vice                =  +2.68       98  |   +1.23  642 |   +1.45  418 |  +25.91  204 |  Marquette
 414  Maysen Hill               =  +2.68      250  |   +1.95  341 |   +0.73  868 |  +27.91  167 |  Pittsburgh
 415  Callin Hake               =  +2.68      312  |   +1.60  459 |   +1.08  609 |  +19.22  397 |  Oklahoma St.
 416  Alexia Bujold             =  +2.67      335  |   +1.22  645 |   +1.45  417 |   +7.81  856 |  UAlbany
 417  Dora Toman                =  +2.67      274  |   +1.51  499 |   +1.16  565 |  +19.08  400 |  Tulsa
 418  Caitlin Kramer            =  +2.67      367  |   +1.41  550 |   +1.26  499 |  +15.07  516 |  Colorado St.
 419  Isi Etute                 =  +2.67      214  |   +1.56  478 |   +1.10  593 |  +30.31  128 |  Texas
 420  Alicia Newell             =  +2.65      322  |   +1.61  452 |   +1.03  640 |   +7.72  863 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Reychel Douglas           =  +2.64      152  |   +0.82  883 |   +1.82  273 |  +22.78  291 |  Rice
 422  Lourdes Da Silva Costa    =  +2.63      339  |   +0.76  928 |   +1.88  254 |   +9.20  775 |  George Mason
 423  Jocelyn Faison            =  +2.63      196  |   +0.78  914 |   +1.85  267 |  +21.56  325 |  Iowa
 424  Kaylah Turner             =  +2.63      335  |   +2.59  183 |   +0.04 1572 |   +6.21  975 |  Temple
 425  Tori Schlagel             =  +2.63      295  |   +1.51  502 |   +1.12  579 |   +8.79  797 |  South Dakota
 426  BO.FROST                  =  +2.63       88  |   +1.42  538 |   +1.21  536 |  +29.61  136 |  Georgetown
 427  Ella Uriarte              =  +2.62      281  |   +1.40  555 |   +1.22  528 |  +14.84  523 |  Idaho
 428  Zoe Borter                =  +2.62      280  |   +1.01  755 |   +1.61  347 |  +11.22  657 |  UC Santa Barbara
 429  Mekhia Chase              =  +2.62      307  |   +2.24  252 |   +0.38 1199 |  +16.27  482 |  Fresno St.
 430  Olivia Jones              =  +2.61      315  |   +1.64  441 |   +0.97  675 |  +25.03  230 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Vittoria Blasigh          =  +2.61      482  |   +2.09  299 |   +0.53 1051 |  +11.44  649 |  UCF
 432  Sophie Swanson            =  +2.61      335  |   +2.61  178 |   +0.00 1599 |   +7.63  866 |  Dayton
 433  Jhai Johnson              =  +2.61      192  |   +1.26  627 |   +1.35  458 |  +30.39  126 |  Vanderbilt
 434  Khady Leye                =  +2.61      314  |   +3.26   91 |   -0.65 2263 |   +9.68  747 |  NC State
 435  Emilee Skinner            =  +2.60      164  |   +1.24  636 |   +1.37  454 |  +17.25  451 |  Duke
 436  Bella Flemings            =  +2.60      193  |   +1.48  510 |   +1.12  580 |  +15.80  497 |  Duke
 437  Sitaya Fagan              =  +2.60      171  |   +1.72  416 |   +0.88  745 |  +31.65  106 |  Southern California
 438  Julianna LaMendola        =  +2.60      260  |   +1.51  501 |   +1.09  607 |  +16.26  483 |  Miami (OH)
 439  Laura Williams            =  +2.60      171  |   +0.51 1115 |   +2.08  187 |  +27.45  179 |  Southern California
 440  Maya Anderson             =  +2.59      117  |   +0.45 1163 |   +2.14  169 |  +32.53   94 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Adeang Ring               =  +2.59      180  |   +1.39  560 |   +1.20  539 |  +14.81  525 |  Virginia
 442  Saniyah Craig             =  +2.59      321  |   +2.01  321 |   +0.58 1001 |   +6.88  920 |  Temple
 443  Charnelle Hoof            =  +2.59      232  |   +0.48 1145 |   +2.11  182 |   +4.79 1085 |  Nicholls
 444  Ines Noguero              =  +2.58      277  |   +1.77  403 |   +0.81  796 |   +6.47  953 |  Georgia Tech
 445  Kalysta Martin            =  +2.57      194  |   +1.19  669 |   +1.38  442 |   +6.47  954 |  North Texas
 446  Ines Goryanova            =  +2.57      169  |   +1.98  333 |   +0.59  987 |  +34.74   70 |  Baylor
 447  Jaylah Lampley            =  +2.57      371  |   +1.44  531 |   +1.13  572 |  +19.64  382 |  Rutgers
 448  Hailey Adams              =  +2.57      361  |   +0.00 1545 |   +2.56   83 |  +15.52  503 |  Rice
 449  Chrysta Narcisse          =  +2.56      288  |   +0.15 1420 |   +2.41  102 |  +12.46  604 |  Southern Miss.
 450  Brooke Moore              =  +2.56      179  |   +1.05  734 |   +1.51  385 |  +21.48  329 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Heather Baymon            =  +2.56      280  |   +1.99  328 |   +0.57 1008 |   +2.83 1262 |  Northern Colo.
 452  Emma Troxell              =  +2.55      174  |   +1.70  424 |   +0.86  762 |  +19.77  377 |  Abilene Christian
 453  Mataya Gayle              =  +2.55      308  |   +2.57  186 |   -0.02 1629 |   +9.00  784 |  Penn
 454  Kimora Fields             =  +2.53      210  |   +1.95  340 |   +0.58 1000 |  +22.99  285 |  Clemson
 455  Zawadi Ogot               =  +2.53      224  |   +0.91  811 |   +1.62  341 |  +17.95  434 |  Fresno St.
 456  Louann Battiston          =  +2.53      377  |   +0.15 1421 |   +2.38  108 |  +15.28  510 |  Rice
 457  Natassja Kolff            =  +2.52       89  |   +0.68  979 |   +1.84  271 |  +37.16   54 |  Rutgers
 458  Kristina Ouimette         =  +2.52      260  |   +2.15  283 |   +0.37 1207 |   +6.14  979 |  Green Bay
 459  Jadyn Donovan             =  +2.52       95  |   +0.61 1028 |   +1.90  241 |  +25.52  213 |  Duke
 460  Crystal Henderson         =  +2.51      360  |   +1.44  530 |   +1.07  613 |  +22.46  301 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  McKenzie Mathurin         =  +2.50      383  |   +3.49   75 |   -0.99 2551 |  +10.77  683 |  Missouri
 462  Tayla Thomas              =  +2.50      219  |   +2.00  325 |   +0.50 1081 |  +24.88  233 |  Minnesota
 463  Ksenija Scepanovic        =  +2.49      330  |   +0.53 1104 |   +1.96  219 |   +4.46 1117 |  Seton Hall
 464  Ja'Quoia Jones-Brown      =  +2.49      228  |   +1.70  419 |   +0.79  814 |  +15.86  493 |  James Madison
 465  Kierra Morrow             =  +2.49      226  |   +0.29 1297 |   +2.20  158 |   +6.95  915 |  Elon
 466  Amber Tretter             =  +2.48      228  |   +0.71  962 |   +1.77  285 |  +18.46  418 |  Miami (OH)
 467  Lilly Williams            =  +2.48      119  |   +1.38  564 |   +1.10  596 |  +32.37   96 |  Michigan St.
 468  Mary Ashley Stevenson     =  +2.47      326  |   +0.82  881 |   +1.66  327 |   +8.02  843 |  Columbia
 469  Mafalda Monteiro          =  +2.47      222  |   +0.70  968 |   +1.77  287 |   +7.47  880 |  Bowling Green
 470  Addy Brown                =  +2.47      229  |   +1.29  610 |   +1.18  552 |  +21.20  343 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Amiya Joyner              =  +2.47      191  |   +1.92  352 |   +0.55 1037 |  +28.65  155 |  Louisville
 472  Kayla Nelms               =  +2.47      176  |   +2.51  197 |   -0.04 1639 |  +31.17  113 |  Baylor
 473  Dee Alexander             =  +2.47      247  |   +2.28  240 |   +0.18 1411 |  +12.22  619 |  Cincinnati
 474  LA Sneed                  =  +2.46      216  |   +2.29  239 |   +0.18 1421 |  +26.12  202 |  Oklahoma St.
 475  Moriah Murray             =  +2.46      316  |   +2.03  315 |   +0.43 1149 |   +9.13  777 |  Florida
 476  Aurora Sørbye             =  +2.46      306  |   +2.26  249 |   +0.20 1394 |  +11.27  654 |  Wake Forest
 477  Maggie Warpus             =  +2.46      201  |   +0.65 1001 |   +1.81  276 |   +8.77  798 |  Oregon St.
 478  Lauren Whittaker          =  +2.46      319  |   +1.25  630 |   +1.20  537 |   +6.76  930 |  Gonzaga
 479  Marie Outlay              =  +2.46      318  |   +0.74  937 |   +1.71  305 |   +4.67 1096 |  Detroit Mercy
 480  Queen Ikhiuwu             =  +2.45      192  |   +0.55 1086 |   +1.90  242 |  +15.92  491 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Mariam Traore             =  +2.45      155  |   +2.23  255 |   +0.22 1373 |  +24.79  236 |  BYU
 482  Taylor Henderson          =  +2.44      362  |   +2.37  223 |   +0.07 1547 |  +10.72  687 |  Purdue
 483  Tiara Thompson            =  +2.44      191  |   +0.40 1201 |   +2.04  199 |  +15.45  506 |  UNCW
 484  Alancia Ramsey            =  +2.42      290  |   +1.41  549 |   +1.01  652 |  +22.19  311 |  Pittsburgh
 485  Ines Garcia Monje         =  +2.42      171  |   +1.07  722 |   +1.35  460 |  +12.43  605 |  Davidson
 486  Kambree Taylor            =  +2.42      261  |   +0.96  788 |   +1.46  411 |  +19.93  374 |  BYU
 487  Kelsey Joens              =  +2.42      341  |   +1.32  596 |   +1.09  604 |   +1.63 1350 |  Villanova
 488  Kylee Fox                 =  +2.41      283  |   +2.75  148 |   -0.33 1968 |  +10.33  710 |  Santa Clara
 489  Delanie Hill              =  +2.41      335  |   +2.01  322 |   +0.40 1179 |  +11.21  659 |  Rhode Island
 490  Ky'She Lunan              =  +2.41      321  |   +0.87  845 |   +1.54  374 |  +11.80  632 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Grace Kingery             =  +2.41      364  |   +1.06  724 |   +1.35  461 |   -1.93 1635 |  Ball St.
 492  Saniyah King              =  +2.40      307  |   +0.22 1363 |   +2.18  162 |   +3.28 1221 |  Seton Hall
 493  Emily McDonald            =  +2.40      192  |   +2.05  311 |   +0.35 1232 |  +33.83   83 |  Kentucky
 494  Alicia Courthiau          =  +2.39      288  |   +2.07  309 |   +0.32 1263 |  +14.84  522 |  Wisconsin
 495  Gabby Grantham-Medley     =  +2.38      276  |   +2.30  236 |   +0.09 1530 |  +11.16  662 |  Duquesne
 496  Caya Smith                =  +2.38      276  |   +1.82  386 |   +0.57 1009 |  +23.86  264 |  Oklahoma
 497  Marley Washenitz          =  +2.38      217  |   +2.18  273 |   +0.20 1392 |   +5.48 1028 |  UNLV
 498  Zoey Ward                 =  +2.38      457  |   +2.28  241 |   +0.10 1517 |   +6.05  986 |  DePaul
 499  Olivia Anderson           =  +2.38      159  |   +0.79  906 |   +1.59  356 |  +15.87  492 |  UC Santa Barbara
 500  Martina Borrellas         =  +2.37      278  |   +1.88  369 |   +0.49 1086 |  +12.14  622 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Johanna Potter            =  +2.37      191  |   +0.03 1526 |   +2.34  114 |  +10.84  679 |  Stony Brook
 502  Lily Carmody              =  +2.36      357  |   +1.75  407 |   +0.61  974 |   +5.96  996 |  Northwestern
 503  Journee Hampton           =  +2.36      236  |   +1.32  597 |   +1.04  637 |   +7.54  876 |  UT Arlington
 504  Kendall Bennett           =  +2.35      401  |   +1.66  436 |   +0.70  900 |   +1.83 1329 |  Binghamton
 505  Lauren Olsen              =  +2.35      320  |   +2.62  173 |   -0.27 1884 |   +7.60  871 |  California Baptist
 506  Jasmine Bascoe            =  +2.35      432  |   +1.95  343 |   +0.40 1178 |   +1.21 1384 |  Villanova
 507  Cyanne Coe                =  +2.35      232  |   +0.57 1064 |   +1.77  286 |  +10.88  677 |  Fairfield
 508  Knisha Godfrey            =  +2.35      191  |   +1.11  703 |   +1.24  516 |  +29.22  143 |  Ole Miss
 509  Jordan Hunter             =  +2.34      297  |   +1.16  678 |   +1.18  551 |   +5.33 1037 |  Memphis
 510  JBionna Robinson          =  +2.34       87  |   +0.60 1031 |   +1.74  295 |  +24.74  237 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Ella Bobe                 =  +2.34      161  |   +1.87  372 |   +0.47 1115 |   -0.04 1501 |  Southern Ind.
 512  Tutu Clayton              =  +2.34      355  |   +1.52  498 |   +0.82  788 |  +10.33  711 |  UIC
 513  Maia Jones                =  +2.33      280  |   +3.38   83 |   -1.05 2596 |   +9.91  735 |  Santa Clara
 514  Mary-Anna Asare           =  +2.33      383  |   +2.02  320 |   +0.31 1273 |   +8.70  801 |  Virginia
 515  Amayah Garcia             =  +2.32      202  |   +1.59  460 |   +0.72  871 |  +24.07  257 |  Washington
 516  Deb Okechukwu             =  +2.31       95  |   +1.56  475 |   +0.75  851 |  +19.95  373 |  Stony Brook
 517  Carter McCray             =  +2.31      127  |   +1.59  462 |   +0.72  876 |  +30.94  116 |  Michigan St.
 518  Meadow Roland             =  +2.31      249  |   +1.19  665 |   +1.11  583 |   +2.54 1279 |  UNLV
 519  Saniya Burks              =  +2.30      325  |   +1.45  525 |   +0.86  761 |  +22.26  309 |  Texas St.
 520  Lily Zeinstra             =  +2.30      352  |   +1.60  454 |   +0.70  897 |   +0.70 1432 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Rhema Collins             =  +2.30      226  |   +1.67  432 |   +0.62  955 |  +11.07  670 |  Texas Tech
 522  MacKenzie Givens          =  +2.30      300  |   +1.84  378 |   +0.46 1126 |   +8.12  837 |  Marquette
 523  Danielle Osho             =  +2.30      263  |   +1.11  700 |   +1.18  550 |  +12.34  610 |  Auburn
 524  Logyn Greer               =  +2.29      288  |   +1.02  748 |   +1.27  495 |  +15.27  512 |  Colorado
 525  Lauryn Madsen             =  +2.29      256  |   +1.04  741 |   +1.26  501 |   +8.18  834 |  UC Irvine
 526  Brooke Coffey             =  +2.29      113  |   +0.54 1098 |   +1.75  293 |  +37.80   48 |  Alabama
 527  Sa'Mya Wyatt              =  +2.29      290  |   +1.77  404 |   +0.52 1060 |  +16.85  463 |  St. John's (NY)
 528  Alexa Kinas               =  +2.29      355  |   +0.30 1286 |   +1.99  214 |  +17.79  437 |  Tulsa
 529  Aryss Macktoon            =  +2.28      166  |   +0.89  820 |   +1.39  441 |  +22.39  305 |  Mississippi St.
 530  Madalena Amaro            =  +2.28      323  |   +0.40 1208 |   +1.88  250 |  +10.16  720 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Sara Caetano              =  +2.28      269  |   +1.65  438 |   +0.63  952 |   +4.26 1135 |  Bowling Green
 532  Brooke Walker             =  +2.27      150  |   +1.46  519 |   +0.81  799 |  +21.82  318 |  Colorado
 533  Lilah Moore               =  +2.26      182  |   +0.31 1283 |   +1.95  222 |   +3.76 1181 |  Northern Colo.
 534  Katie Vasecka             =  +2.26      276  |   +1.99  330 |   +0.27 1308 |   +1.32 1373 |  South Dakota St.
 535  Ja'Kyah Smith             =  +2.24      269  |   +0.50 1130 |   +1.74  296 |  +21.30  338 |  Tulane
 536  Bergan Kinnebrew          =  +2.24      247  |   +1.36  579 |   +0.88  742 |   +2.12 1312 |  UNLV
 537  Martina Anyango           =  +2.24      208  |   +1.49  508 |   +0.75  852 |  +14.23  543 |  Texas Tech
 538  Taylee Chirrick           =  +2.23      236  |   +0.79  901 |   +1.44  425 |   +6.43  956 |  Montana St.
 539  Ana Pinheiro              =  +2.23      230  |   +0.99  758 |   +1.23  521 |  +16.04  488 |  Idaho
 540  Alexis Bordas             =  +2.23      121  |   +0.83  876 |   +1.40  436 |  +29.21  144 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Hannah Wickstrom          =  +2.22      403  |   +2.07  306 |   +0.15 1446 |  +10.24  713 |  Purdue
 542  Tatum West                =  +2.20      259  |   +1.10  709 |   +1.09  603 |   +1.87 1325 |  Northern Colo.
 543  Allison Heathcock         =  +2.19      287  |   +0.59 1045 |   +1.60  354 |   +5.09 1055 |  Creighton
 544  Mallory Heyer             =  +2.19      357  |   +1.96  339 |   +0.23 1363 |  +13.33  571 |  Oregon
 545  Jalynn Bristow            =  +2.19      337  |   +0.24 1347 |   +1.95  226 |  +10.58  699 |  Texas Tech
 546  Kennedy Austin            =  +2.18      255  |   +1.45  522 |   +0.73  863 |  +11.68  637 |  UMBC
 547  Gabby Spink               =  +2.18      210  |   +0.56 1072 |   +1.62  339 |   +9.99  729 |  Saint Louis
 548  Allie Turner              =  +2.18      387  |   +0.79  905 |   +1.40  438 |   +5.29 1040 |  Gonzaga
 549  Aniah Smith               =  +2.18      179  |   +2.56  188 |   -0.37 2004 |   +2.21 1300 |  Jacksonville
 550  Divine Dibula             =  +2.18      252  |   +1.47  518 |   +0.71  880 |   +9.73  744 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Jess Ross                 =  +2.18      228  |   +1.25  632 |   +0.93  711 |   +2.75 1269 |  Massachusetts
 552  Gracie Grzesk             =  +2.17      183  |   +2.76  145 |   -0.59 2210 |   +8.94  787 |  Green Bay
 553  Cristina Parrella         =  +2.17      140  |   +0.61 1030 |   +1.56  368 |  +13.66  559 |  Princeton
 554  Ella Weaver               =  +2.17      311  |   +0.68  982 |   +1.49  399 |   +5.12 1051 |  Toledo
 555  Lucía Martínez López      =  +2.16      177  |   +0.80  899 |   +1.37  453 |  +17.64  440 |  Miami (OH)
 556  Aina Cargol               =  +2.16      370  |   +0.67  986 |   +1.49  398 |   +9.53  757 |  San Francisco
 557  Kaleo Anderson            =  +2.15      220  |   +0.63 1016 |   +1.53  378 |  +22.71  294 |  Virginia Tech
 558  Brittani Wells            =  +2.15      338  |   +1.12  698 |   +1.04  636 |  +15.07  517 |  Louisiana Tech
 559  Mady Cartwright           =  +2.15      295  |   +0.78  913 |   +1.37  451 |  +18.09  429 |  Tulsa
 560  Riley Weiss               =  +2.15      402  |   +2.27  245 |   -0.12 1708 |   +6.50  950 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Thalia Shepard            =  +2.15      230  |   +0.02 1532 |   +2.13  171 |   +1.96 1320 |  Towson
 562  Divine Bourrage           =  +2.15      106  |   +1.16  680 |   +0.99  665 |  +38.71   43 |  Illinois
 563  Delaney Gibb              =  +2.15      298  |   +1.64  442 |   +0.51 1074 |  +18.56  415 |  BYU
 564  Kamora Pruitt             =  +2.15      220  |   +0.46 1157 |   +1.68  317 |  +10.23  714 |  NC State
 565  Raina Tomasicka           =  +2.14      269  |   +0.57 1068 |   +1.58  361 |  +11.60  640 |  New Mexico St.
 566  Sharni Reisinger          =  +2.14      248  |   +0.50 1134 |   +1.65  330 |   +9.30  768 |  Davidson
 567  Shayla Smith              =  +2.14      335  |   +1.18  670 |   +0.95  695 |   +6.06  984 |  Temple
 568  Maya Braxton-Young        =  +2.14      298  |   +0.84  866 |   +1.30  483 |   +9.35  764 |  New Hampshire
 569  Jacy Weisbrod             =  +2.14      147  |   +0.92  808 |   +1.22  530 |  +25.17  227 |  Butler
 570  Nylah Wilson              =  +2.13      194  |   +0.51 1123 |   +1.63  338 |  +18.07  430 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Mariah Clayton            =  +2.13      258  |   +1.70  423 |   +0.44 1148 |  +13.14  579 |  Southern Miss.
 572  Shailyn Pinkney           =  +2.13      124  |   +0.39 1212 |   +1.74  297 |  +10.10  722 |  Seton Hall
 573  Alisha Peavy              =  +2.13      260  |   +0.82  882 |   +1.31  476 |  +18.35  422 |  Tulsa
 574  Zania Socka-Nguemen       =  +2.12      267  |   +1.08  719 |   +1.05  626 |  +20.95  350 |  Indiana
 575  S'Mya Nichols             =  +2.12      352  |   +1.30  602 |   +0.82  792 |   +8.56  809 |  Kansas
 576  Leia Edwards              =  +2.12      207  |   +1.57  474 |   +0.55 1036 |   +1.07 1397 |  Lehigh
 577  Clarence Djuela           =  +2.12      102  |   +0.60 1039 |   +1.52  379 |  +22.63  296 |  Georgetown
 578  Halli Poock               =  +2.12      383  |   +3.47   77 |   -1.36 2780 |  +10.83  680 |  Murray St.
 579  Leah Brooks               =  +2.11      159  |   +0.60 1036 |   +1.51  384 |  +30.49  123 |  Alabama
 580  Malia Ruud                =  +2.11      235  |   +0.24 1341 |   +1.87  260 |   +1.33 1370 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Tyreona Sibley            =  +2.10      204  |   +1.25  631 |   +0.85  764 |  +19.44  388 |  Georgia
 582  Trystan James             =  +2.10      253  |   +2.26  248 |   -0.16 1746 |   +2.48 1283 |  UNLV
 583  Dani Carnegie             =  +2.09      313  |   +1.45  523 |   +0.64  940 |  +19.00  402 |  Iowa
 584  Leah Philpotts            =  +2.09      198  |   -0.82 2319 |   +2.90   48 |  +10.66  690 |  Stony Brook
 585  Jaida Civil               =  +2.09      287  |   +1.10  708 |   +0.98  670 |  +22.52  299 |  Ole Miss
 586  Adja Kane                 =  +2.09      327  |   +1.56  481 |   +0.53 1050 |   +9.26  770 |  SMU
 587  Kaety L'Amoreaux          =  +2.08      370  |   +1.84  379 |   +0.24 1347 |   +8.04  842 |  Fairfield
 588  Libby Hutton              =  +2.08      301  |   +2.49  200 |   -0.41 2041 |   +4.25 1137 |  Boise St.
 589  Joy Egbuna                =  +2.07      100  |   +1.45  524 |   +0.62  959 |  +29.13  145 |  Florida St.
 590  Brooklynn Haywood         =  +2.07      273  |   +1.71  418 |   +0.35 1224 |  +12.74  593 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Jianna Morris             =  +2.06      385  |   +2.60  181 |   -0.54 2156 |  +12.15  621 |  Arkansas
 592  Jaecy Eggers              =  +2.06      301  |   +2.22  259 |   -0.16 1749 |   +5.71 1010 |  Eastern Wash.
 593  Dymonique Maxie           =  +2.06      216  |   +1.50  505 |   +0.56 1022 |   +9.13  778 |  UC San Diego
 594  Doneelah Washington       =  +2.06      262  |   +0.93  797 |   +1.13  573 |  +23.93  261 |  Ole Miss
 595  Ashley Knox               =  +2.05       89  |   +1.62  448 |   +0.43 1156 |  +21.24  340 |  Auburn
 596  Abigail Wright            =  +2.05      350  |   +1.07  720 |   +0.98  671 |   +5.08 1058 |  Harvard
 597  Nyadieng Yiech            =  +2.05      340  |   +1.33  590 |   +0.72  878 |   +6.72  932 |  Grand Canyon
 598  Taylor Young              =  +2.04      327  |   +1.94  347 |   +0.10 1510 |   +4.20 1142 |  Oregon St.
 599  Katie Reed                =  +2.04      168  |   +1.60  457 |   +0.44 1140 |  +18.54  416 |  Murray St.
 600  Alyssa Ervin              =  +2.04      364  |   +1.53  494 |   +0.51 1070 |  +11.50  646 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Olivia Tucker             =  +2.03       93  |   +1.20  661 |   +0.84  778 |  +27.64  177 |  St. John's (NY)
 602  Maddy Skorupski           =  +2.03      360  |   +2.07  307 |   -0.04 1641 |   +3.98 1164 |  Green Bay
 603  Koko Akridge              =  +2.03      357  |   -0.06 1600 |   +2.09  185 |   +7.61  869 |  Sacramento St.
 604  Edessa Noyan              =  +2.03      138  |   +2.22  265 |   -0.19 1787 |  +31.51  107 |  Nebraska
 605  Heidi Williams            =  +2.02      286  |   +0.91  810 |   +1.11  586 |  +10.39  706 |  UMBC
 606  GiGi Battle               =  +2.02      179  |   +1.55  486 |   +0.47 1111 |  +23.78  265 |  Indiana
 607  Safi Kolliegbo            =  +2.02      253  |   +1.35  583 |   +0.67  916 |   +3.61 1193 |  Delaware
 608  Keira Lindemans           =  +2.02      130  |   +1.76  405 |   +0.26 1323 |   +7.99  846 |  Oregon St.
 609  LaNae' Corbett            =  +2.02      217  |   -0.25 1780 |   +2.27  136 |   +7.28  895 |  Elon
 610  Molly Lavin               =  +2.02      235  |   +0.86  849 |   +1.15  568 |   +6.92  918 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Aaliyah Roberson          =  +2.01      308  |   +2.49  201 |   -0.47 2099 |  +23.67  268 |  Alabama
 612  Blanca Thomas             =  +2.00      169  |   +0.40 1206 |   +1.60  351 |  +13.74  558 |  North Carolina
 613  Nyla Brooks               =  +2.00      397  |   +1.97  336 |   +0.03 1576 |   +9.58  752 |  North Carolina
 614  Jillian Huerter           =  +2.00      259  |   +1.40  556 |   +0.60  975 |   +8.84  795 |  Fairfield
 615  Yu Han Lin                =  +1.99      321  |   +1.21  652 |   +0.78  821 |   +5.04 1063 |  Marquette
 616  Caitlyn Martin            =  +1.99      172  |   -0.12 1651 |   +2.11  181 |  +15.85  494 |  Fordham
 617  Júlia Garcia Roig         =  +1.99      313  |   +0.36 1244 |   +1.63  336 |   +4.98 1065 |  Drexel
 618  Aubrey Beckham            =  +1.99      263  |   -0.10 1635 |   +2.09  186 |  +18.02  433 |  Georgia
 619  Daejah Richmond           =  +1.98      294  |   +0.86  846 |   +1.12  578 |   +6.03  989 |  Memphis
 620  Lilyana Fontcha           =  +1.98      189  |   +0.28 1307 |   +1.70  310 |  +12.41  607 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Yohana Fami               =  +1.98      161  |   -0.42 1957 |   +2.40  105 |  +19.79  376 |  St. John's (NY)
 622  Sa'Myah Smith             =  +1.96      249  |   +1.57  472 |   +0.39 1191 |  +20.77  355 |  Oklahoma
 623  Kailyn Fields             =  +1.96      246  |   +0.86  858 |   +1.10  594 |   +1.77 1341 |  Radford
 624  Dally Moreno              =  +1.95      141  |   +1.44  527 |   +0.51 1075 |   +8.23  832 |  Howard
 625  Laniah Wills              =  +1.95      186  |   +2.54  191 |   -0.59 2208 |  +22.60  297 |  Butler
 626  Alyssa Latham             =  +1.95      236  |   +1.59  466 |   +0.36 1220 |  +20.91  352 |  Virginia Tech
 627  McKenna Johnson           =  +1.95      251  |   +1.61  453 |   +0.34 1240 |   +5.26 1042 |  Green Bay
 628  Alyssa Jackson            =  +1.94      209  |   +1.11  705 |   +0.83  781 |   +9.08  781 |  San Diego St.
 629  Jamisyn Stinson           =  +1.93      205  |   +1.78  397 |   +0.15 1441 |   +4.13 1148 |  North Florida
 630  Sina Höllerl              =  +1.93      163  |   +1.02  749 |   +0.91  725 |  +26.77  192 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Maddie Cox                =  +1.92       92  |   +0.47 1150 |   +1.45  413 |  +21.36  333 |  NC State
 632  Ayanna Franks             =  +1.92      279  |   +1.34  587 |   +0.59  989 |   +2.04 1318 |  Massachusetts
 633  Tateyoina Harris          =  +1.92      233  |   +1.12  695 |   +0.80  809 |   +4.73 1089 |  Coastal Carolina
 634  Lani Smallwood            =  +1.92      115  |   +0.65  999 |   +1.26  496 |  +25.29  219 |  Mississippi St.
 635  Jaeden Pratt              =  +1.91      243  |   +0.85  859 |   +1.06  621 |  +14.62  533 |  Illinois St.
 636  Magdalena Winter          =  +1.91      241  |   -0.26 1798 |   +2.17  163 |  +11.10  667 |  UIC
 637  Laura Vilcinskas          =  +1.91      137  |   +1.52  497 |   +0.39 1190 |  +32.65   92 |  TCU
 638  Ashanti Fox               =  +1.90      337  |   +1.45  521 |   +0.44 1138 |   +3.64 1192 |  Elon
 639  Dyani Ananiev             =  +1.90      230  |   +1.26  622 |   +0.63  946 |   +8.83  796 |  Portland
 640  Brooke Zartman            =  +1.89      148  |   +0.03 1520 |   +1.86  261 |  +21.62  324 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Lauryn Swann              =  +1.89      153  |   +0.13 1442 |   +1.76  290 |  +27.40  180 |  Rutgers
 642  Lilly Taulelei            =  +1.89      182  |   +0.71  959 |   +1.18  554 |  +17.63  442 |  Rice
 643  Asha Sra                  =  +1.89      182  |   +0.02 1533 |   +1.87  258 |  +21.26  339 |  Tulane
 644  Clare Valentine           =  +1.89      245  |   +0.34 1261 |   +1.55  372 |   +7.29  894 |  Idaho St.
 645  Riley Grohman             =  +1.88      192  |   +1.16  679 |   +0.73  867 |  +15.16  514 |  Abilene Christian
 646  Camryn Runner             =  +1.88      356  |   +1.59  464 |   +0.29 1286 |  +13.31  572 |  Colorado St.
 647  Natalie Wetzel            =  +1.88      183  |   +1.58  470 |   +0.31 1274 |  +22.33  307 |  Miami (FL)
 648  Lala Woods                =  +1.88      171  |   +1.42  543 |   +0.46 1121 |   +6.99  910 |  Maine
 649  Kaylinn Bethea            =  +1.88      198  |   +2.11  292 |   -0.24 1846 |   +0.43 1459 |  Saint Joseph's
 650  Daniah Trammell           =  +1.88      212  |   +0.39 1219 |   +1.49  402 |  +15.45  507 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Maliyah Meeks             =  +1.88      153  |   +1.21  653 |   +0.67  921 |   +2.20 1302 |  Troy
 652  Manuella Alves            =  +1.88      129  |   +0.93  798 |   +0.95  700 |  +35.06   66 |  Illinois
 653  Michelle Ugwah            =  +1.87      177  |   +0.26 1323 |   +1.60  350 |   +8.37  822 |  Eastern Ky.
 654  Karina Bystry             =  +1.87      223  |   +0.91  817 |   +0.96  685 |  +21.32  335 |  Butler
 655  Sintija Aukštikalnytė     =  +1.87      196  |   +1.77  401 |   +0.09 1519 |  +15.51  504 |  Virginia
 656  McKenna Murphy            =  +1.86      332  |   +1.41  545 |   +0.45 1135 |  +13.86  553 |  Colorado St.
 657  Natalia Chavez            =  +1.86      139  |   +2.03  318 |   -0.17 1754 |  +17.53  446 |  Abilene Christian
 658  Asani Ceaser              =  +1.86      205  |   +1.34  584 |   +0.52 1062 |   +6.08  983 |  Harvard
 659  Elisa Mevius              =  +1.85      344  |   +1.41  547 |   +0.44 1141 |   +3.82 1176 |  Green Bay
 660  Key Roseby                =  +1.85      390  |   +2.07  308 |   -0.23 1829 |  +11.81  631 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Lauren Jacobs             =  +1.84      173  |   +0.73  947 |   +1.12  581 |  +25.47  214 |  Ole Miss
 662  Niamya Holloway           =  +1.84      224  |   -0.10 1632 |   +1.94  228 |   +5.96  995 |  Creighton
 663  Kaniya Boyd               =  +1.84      339  |   +0.68  985 |   +1.16  562 |   +7.73  861 |  Texas A&M
 664  Lydia Chatira             =  +1.84      375  |   +1.45  526 |   +0.39 1187 |   +4.80 1084 |  Harvard
 665  Tiffany Barbosa           =  +1.84      124  |   +1.70  421 |   +0.13 1463 |  +16.76  467 |  Portland
 666  Tabitha Betson            =  +1.83      194  |   +0.92  801 |   +0.91  724 |  +27.73  174 |  Michigan St.
 667  Kinley Asp                =  +1.83      373  |   +1.75  408 |   +0.08 1540 |   +4.84 1077 |  Marquette
 668  Grace McDonough           =  +1.83      278  |   +1.56  477 |   +0.26 1315 |  +12.12  623 |  James Madison
 669  Ella Riggs                =  +1.82      133  |   +0.86  853 |   +0.96  679 |   -2.02 1642 |  Oakland
 670  Morgan Stewart            =  +1.82      279  |   +1.69  430 |   +0.13 1466 |  +17.19  452 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Ashlyn Rean               =  +1.82      266  |   +0.75  931 |   +1.07  615 |  +15.33  509 |  Fresno St.
 672  Sarah Rambus              =  +1.81      270  |   +0.95  791 |   +0.86  753 |  +13.64  560 |  Syracuse
 673  Caitlyn Kramer            =  +1.81      285  |   +0.96  782 |   +0.85  765 |   +1.80 1335 |  Brown
 674  Allison Kaminski          =  +1.81       96  |   +1.56  476 |   +0.24 1341 |   -2.01 1641 |  FDU
 675  Leyre Urdiain             =  +1.81       87  |   +0.88  836 |   +0.93  713 |  +25.73  208 |  Georgia Tech
 676  Raegan McCowan            =  +1.81      418  |   +2.35  227 |   -0.54 2162 |   +9.55  755 |  Houston
 677  Ella Johnson              =  +1.80      160  |   -0.24 1773 |   +2.05  197 |   +6.63  938 |  Montana St.
 678  Eva Ruse                  =  +1.80      331  |   +1.89  368 |   -0.08 1681 |   +4.70 1094 |  San Diego
 679  Jasia Ross                =  +1.80      151  |   -0.20 1736 |   +2.01  210 |  +13.35  569 |  Austin Peay
 680  Breona Hurd               =  +1.79      341  |   +1.69  427 |   +0.09 1520 |   +8.93  789 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Alana Reddy               =  +1.79      218  |   +0.09 1473 |   +1.70  313 |   -0.37 1522 |  Lehigh
 682  Chelby Jordan             =  +1.77      330  |   +1.78  398 |   -0.00 1615 |   -3.86 1792 |  Belmont
 683  Louis Volker              =  +1.77      386  |   +1.98  334 |   -0.21 1804 |   +7.56  874 |  DePaul
 684  Taylor Wilson             =  +1.77      291  |   +0.51 1120 |   +1.26  498 |   +4.90 1072 |  Army West Point
 685  Kate Novik                =  +1.77      278  |   +0.40 1205 |   +1.37  452 |  +13.87  552 |  South Fla.
 686  Brianna McDermott         =  +1.77      193  |   +0.98  769 |   +0.79  813 |   +0.72 1427 |  Holy Cross
 687  Blair Baugus              =  +1.77      386  |   +0.10 1463 |   +1.67  326 |   +3.72 1184 |  Middle Tenn.
 688  Trynce Taylor             =  +1.77      206  |   -0.48 2020 |   +2.25  143 |  +14.42  539 |  James Madison
 689  Kyla Abraham              =  +1.77      127  |   +0.56 1069 |   +1.20  538 |  +29.53  138 |  Baylor
 690  Mya Pauldo                =  +1.77      257  |   -0.36 1897 |   +2.13  173 |  +18.86  409 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Averie Lower              =  +1.77      178  |   +0.96  784 |   +0.81  803 |  +23.38  276 |  Arizona St.
 692  Addison Carr              =  +1.76      122  |   +0.92  802 |   +0.84  770 |  +26.30  200 |  Texas St.
 693  Ivana Krajina             =  +1.76      105  |   +0.27 1316 |   +1.49  400 |  +21.07  349 |  LMU (CA)
 694  Ayanna Patterson          =  +1.76       94  |   +1.28  617 |   +0.48 1099 |  +38.71   44 |  Kentucky
 695  Alyssa Sand               =  +1.76      278  |   +0.51 1122 |   +1.25  506 |   +4.71 1092 |  St. Thomas (MN)
 696  Kathy Kersaint            =  +1.76      301  |   +0.51 1116 |   +1.25  508 |   +7.87  852 |  Monmouth
 697  TaTianna Stovall          =  +1.75      197  |   +1.26  626 |   +0.49 1089 |  +12.33  612 |  Chattanooga
 698  Dani Ceseretti            =  +1.75      372  |   +2.04  314 |   -0.29 1911 |   +1.18 1388 |  Villanova
 699  Eve Alexander             =  +1.74      150  |   +0.80  897 |   +0.94  701 |   +5.30 1039 |  FGCU
 700  Kyra Bruyndoncx           =  +1.74      285  |   +0.91  815 |   +0.84  777 |   +4.30 1132 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Evelina Otto              =  +1.74      186  |   +1.39  559 |   +0.35 1235 |  +16.19  485 |  Utah
 702  Alice Veilleux            =  +1.74      351  |   +1.42  541 |   +0.32 1257 |   +0.85 1414 |  Bradley
 703  Avery Wagner              =  +1.73      284  |   +0.51 1127 |   +1.23  523 |   +3.99 1163 |  Purdue Fort Wayne
 704  Izzie Harms               =  +1.73      122  |   +0.05 1498 |   +1.68  321 |  +11.03  671 |  Boise St.
 705  Amber Bullard             =  +1.72      257  |   +0.55 1085 |   +1.17  555 |   +9.65  749 |  Cincinnati
 706  Kayla King                =  +1.72      180  |   +0.83  873 |   +0.89  740 |  +14.63  530 |  Houston
 707  Keslyn Secrist            =  +1.71      327  |   +2.03  316 |   -0.32 1944 |  +11.26  655 |  Murray St.
 708  Rhian Stokes              =  +1.71      127  |   -0.03 1583 |   +1.74  294 |   +2.27 1294 |  Saint Joseph's
 709  Inia Jones                =  +1.71      262  |   +2.08  303 |   -0.37 2003 |   +5.07 1059 |  Bradley
 710  Gabby White               =  +1.70      251  |   +1.42  540 |   +0.28 1295 |  +12.84  589 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Brooke Carlson            =  +1.70      165  |   +1.02  750 |   +0.68  909 |  +24.01  258 |  Washington
 712  Ann Zachariah             =  +1.70      256  |   +1.22  648 |   +0.48 1106 |  +11.19  661 |  VCU
 713  Hayleigh Breland          =  +1.70      331  |   +1.57  471 |   +0.12 1480 |  +10.09  724 |  Southern Miss.
 714  Taliyah Parker            =  +1.70      165  |   +0.11 1457 |   +1.59  357 |  +10.20  716 |  Florida
 715  Jaleesa Molina            =  +1.69      200  |   +0.38 1225 |   +1.32  474 |  +12.59  598 |  Syracuse
 716  Vanessa McManus           =  +1.69      190  |   +1.30  605 |   +0.40 1185 |  +10.68  689 |  Monmouth
 717  Gift Ezekiel              =  +1.69      130  |   +1.33  588 |   +0.36 1223 |  +23.44  273 |  Iowa St.
 718  Desrae Kyles              =  +1.69      186  |   +0.35 1253 |   +1.34  463 |  +21.94  315 |  Ole Miss
 719  Whitley Rogers            =  +1.69      261  |   +1.89  361 |   -0.21 1805 |  +12.09  626 |  Arkansas
 720  Kierra Merchant           =  +1.68      195  |   +0.52 1110 |   +1.16  560 |   +0.75 1423 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Nadia Moore               =  +1.68      340  |   +1.36  574 |   +0.32 1255 |  +10.01  728 |  Duquesne
 722  Hila Karsh                =  +1.68      178  |   +1.15  684 |   +0.53 1046 |   +8.21  833 |  Xavier
 723  Candace Kpetikou          =  +1.68      333  |   +1.07  721 |   +0.61  965 |  +12.33  613 |  UCF
 724  Daniela López             =  +1.68      274  |   +0.11 1452 |   +1.57  364 |   +4.38 1124 |  ETSU
 725  Harissoum Coulibaly       =  +1.67      232  |   +0.88  830 |   +0.79  817 |  +19.22  396 |  Tennessee
 726  Karisma Flores            =  +1.67      192  |   +0.55 1094 |   +1.12  576 |  +10.42  704 |  UC Santa Barbara
 727  Landon Forbes             =  +1.67      181  |   +1.13  690 |   +0.53 1047 |   +9.57  753 |  Missouri St.
 728  Mary Hollensteiner        =  +1.66      165  |   +0.56 1079 |   +1.11  590 |   +8.66  805 |  Harvard
 729  Destiny Thomas            =  +1.66      155  |   +2.23  254 |   -0.57 2190 |  +16.77  466 |  Murray St.
 730  Gina Davorija             =  +1.66      341  |   +3.47   79 |   -1.81 2978 |   +6.82  926 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Rebecca Donnelly          =  +1.66      286  |   +1.95  342 |   -0.29 1918 |   +4.07 1156 |  UC Davis
 732  Tyi Skinner               =  +1.66      242  |   +1.15  682 |   +0.51 1076 |  +13.02  582 |  Syracuse
 733  Ja'Kahla Craft            =  +1.65      384  |   +0.97  774 |   +0.68  911 |   +1.21 1383 |  Seton Hall
 734  Alaina Williams           =  +1.65      197  |   +1.05  732 |   +0.61  973 |  +12.99  583 |  UMBC
 735  Julia Dalan               =  +1.65      193  |   +0.65 1005 |   +1.01  655 |  +12.10  624 |  Portland
 736  Teigh Yeast               =  +1.65      366  |   +0.21 1379 |   +1.44  423 |   +1.52 1355 |  Robert Morris
 737  Ainaya Williams           =  +1.64      223  |   +0.32 1269 |   +1.31  475 |   +5.54 1024 |  Memphis
 738  Orlagh Gormley            =  +1.63      394  |   +1.59  463 |   +0.04 1571 |   -2.82 1704 |  Providence
 739  Alonya Waldon             =  +1.62      136  |   +2.08  302 |   -0.46 2085 |   +5.87 1002 |  North Florida
 740  Kam Herring               =  +1.62      124  |   +1.41  551 |   +0.21 1378 |  +14.29  542 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Skylar Jones              =  +1.62      209  |   +1.82  385 |   -0.20 1792 |  +24.48  250 |  Baylor
 742  Ariel Little              =  +1.62      228  |   +0.23 1362 |   +1.39  440 |   +7.88  851 |  Stony Brook
 743  Taliyah Logwood           =  +1.62      193  |   +1.36  577 |   +0.26 1319 |   +7.62  868 |  Temple
 744  Zyanna Walker             =  +1.62      303  |   +0.22 1368 |   +1.39  439 |  +13.84  555 |  Colorado
 745  Michaela Fairwell         =  +1.62      133  |   +1.93  349 |   -0.31 1942 |  +14.42  540 |  UC San Diego
 746  Daniele Paunksnyte        =  +1.62      389  |   +1.31  600 |   +0.30 1276 |   +6.93  916 |  Boston College
 747  Layla Davis               =  +1.62       91  |   +1.05  733 |   +0.57 1007 |   -5.40 1903 |  Northern Ariz.
 748  Jordana Codio             =  +1.61      206  |   +0.21 1380 |   +1.41  434 |  +17.41  448 |  Georgia
 749  Latazia Williamson        =  +1.61      260  |   +0.66  998 |   +0.95  698 |   +7.53  877 |  South Dakota
 750  Gianna Smith              =  +1.61      113  |   +1.27  620 |   +0.34 1238 |  +18.25  427 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Ava Uhrich                =  +1.60      331  |   +0.96  783 |   +0.64  937 |   +1.25 1380 |  Southern Utah
 752  Bella Toomey              =  +1.60      103  |   +0.18 1395 |   +1.43  429 |  +18.61  414 |  UNCW
 753  Khia Miller               =  +1.60      383  |   +1.54  492 |   +0.06 1555 |   +8.05  841 |  Georgetown
 754  De'Naya Rippey            =  +1.60      228  |   +2.00  324 |   -0.40 2032 |  +11.73  635 |  Duquesne
 755  Emma Schoen               =  +1.60      150  |   +1.58  468 |   +0.02 1587 |  +17.59  443 |  Richmond
 756  Nastja Claessens          =  +1.60      449  |   -0.02 1569 |   +1.62  343 |  +13.06  580 |  Kansas St.
 757  Natalya Hodge             =  +1.60      257  |   +0.38 1227 |   +1.22  531 |  +12.04  628 |  Missouri
 758  Lilli Onnela              =  +1.59      250  |   +0.56 1075 |   +1.03  639 |   +2.17 1303 |  Davidson
 759  Lauren Johnson            =  +1.59      244  |   +0.10 1459 |   +1.49  403 |   +2.07 1316 |  Utah Valley
 760  Kylie Buckley             =  +1.59      196  |   +0.94  794 |   +0.66  927 |   +7.85  855 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Paloma Garcia Rosado      =  +1.59      227  |   +0.11 1453 |   +1.48  405 |   +2.64 1274 |  Hofstra
 762  Neenah George             =  +1.59      259  |   +1.56  482 |   +0.03 1579 |   -0.88 1553 |  Northern Colo.
 763  Amandine Amorich          =  +1.59      201  |   -0.21 1743 |   +1.80  279 |   +3.66 1191 |  Loyola Maryland
 764  Jayda McNabb              =  +1.59      340  |   +0.69  977 |   +0.90  735 |   +5.24 1045 |  Air Force
 765  Athena Tomlinson          =  +1.59      441  |   +0.55 1090 |   +1.04  635 |   +7.07  906 |  Boston College
 766  Meghan Schultz            =  +1.58      182  |   -0.09 1629 |   +1.68  322 |   +6.57  943 |  Green Bay
 767  Rachel Wirts              =  +1.58      111  |   +0.46 1155 |   +1.12  575 |   +6.30  965 |  Villanova
 768  Jasleen Green             =  +1.58      280  |   +2.51  196 |   -0.93 2489 |   +7.42  886 |  Arizona
 769  Kate Clarke               =  +1.58      448  |   +0.94  792 |   +0.64  938 |   +5.89 1001 |  DePaul
 770  Eva Hamlil                =  +1.58      192  |   +0.74  935 |   +0.84  776 |  +11.22  658 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jenessa Cotton            =  +1.58      142  |   -0.11 1643 |   +1.69  315 |  +11.51  643 |  Sacramento St.
 772  Amy Terrian               =  +1.58      231  |   -0.18 1716 |   +1.76  289 |  +22.43  302 |  Michigan St.
 773  Natalie Picton            =  +1.57      358  |   -0.03 1576 |   +1.60  355 |   +6.95  914 |  Sacramento St.
 774  GiGi Gamble               =  +1.57      347  |   +1.48  513 |   +0.09 1524 |   +7.45  882 |  Monmouth
 775  Addie Biel                =  +1.57      174  |   +1.21  655 |   +0.36 1217 |   +5.62 1019 |  App State
 776  La'Nya Foster             =  +1.57      291  |   +2.33  230 |   -0.77 2361 |   +8.37  823 |  Georgia Tech
 777  Samirah Mamoudou          =  +1.56      198  |   +1.70  422 |   -0.14 1728 |   -1.42 1589 |  Jacksonville
 778  Mary Carter               =  +1.56      356  |   +1.24  635 |   +0.32 1260 |   +6.72  933 |  Wake Forest
 779  Mimi Thiero               =  +1.56       98  |   +0.73  946 |   +0.82  784 |  +30.27  131 |  Maryland
 780  Amaya Stewart             =  +1.56      256  |   +1.43  536 |   +0.13 1468 |   +9.47  760 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Julia Coleman             =  +1.55      327  |   +1.54  491 |   +0.01 1594 |   +9.68  748 |  UIC
 782  Kennedy Henry             =  +1.55      420  |   +2.45  205 |   -0.90 2472 |   -0.37 1523 |  Villanova
 783  Myanna Hatchette          =  +1.55      317  |   +0.45 1162 |   +1.09  605 |   +5.63 1017 |  Siena
 784  Nasi Simmons              =  +1.55      175  |   +0.54 1103 |   +1.01  654 |   +8.65  806 |  Columbia
 785  Mikaia Litza              =  +1.54      470  |   +2.37  224 |   -0.83 2406 |   +5.24 1044 |  DePaul
 786  Kaelyn Hamilton           =  +1.54      313  |   +1.73  412 |   -0.19 1782 |  +10.14  721 |  Houston
 787  Awa Fane                  =  +1.54      133  |   +0.36 1242 |   +1.18  553 |  +10.88  676 |  Stony Brook
 788  Mya Moore                 =  +1.53      292  |   +0.80  896 |   +0.73  861 |   +4.21 1140 |  Creighton
 789  Savi Mi                   =  +1.53      178  |   +1.26  623 |   +0.27 1311 |  +11.67  638 |  San Francisco
 790  Marisa Frost              =  +1.52      281  |   +2.40  219 |   -0.88 2455 |   +0.20 1475 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Kendall Hendrix           =  +1.52      229  |   +0.28 1302 |   +1.23  518 |   -0.83 1550 |  Loyola Chicago
 792  Erica Moon                =  +1.52      287  |   +0.63 1014 |   +0.89  741 |   +5.21 1047 |  Georgia Tech
 793  Idara Udo                 =  +1.51      227  |   +0.16 1406 |   +1.35  459 |   -0.81 1546 |  UTSA
 794  Kendall Carruthers        =  +1.51      247  |   +0.55 1088 |   +0.96  678 |   +3.21 1230 |  Toledo
 795  Kloe Froebe               =  +1.51      358  |   +1.64  444 |   -0.13 1723 |  +13.36  568 |  Colorado St.
 796  Paulina Hernandez         =  +1.51      222  |   +0.93  800 |   +0.58  993 |   -0.54 1532 |  Youngstown St.
 797  Bryn Martin               =  +1.51      131  |   +0.89  827 |   +0.62  960 |  +22.72  293 |  Ohio St.
 798  Florence Dallow           =  +1.51      170  |   +0.62 1027 |   +0.89  737 |  +12.28  617 |  Portland
 799  Darrionna Howard          =  +1.50      187  |   +0.98  766 |   +0.52 1055 |   -2.25 1657 |  N.C. A&T
 800  Channah Gannon            =  +1.50      162  |   +0.14 1438 |   +1.36  456 |   -4.44 1834 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Natalia Martinez          =  +1.50      381  |   +0.66  996 |   +0.83  779 |   +4.26 1136 |  San Diego St.
 802  Emilija Dakic             =  +1.49      136  |   +0.71  958 |   +0.78  823 |  +21.31  336 |  Iowa St.
 803  Kennedy Umeh              =  +1.49      120  |   +0.46 1159 |   +1.04  638 |   +0.82 1416 |  Stanford
 804  Brooke Bender             =  +1.49       97  |   +0.55 1081 |   +0.93  708 |  +10.80  682 |  Villanova
 805  Arianna Roberson          =  +1.48      156  |   +0.73  944 |   +0.75  848 |  +12.91  586 |  Duke
 806  Ella Trinkaus             =  +1.48      175  |   +0.22 1369 |   +1.26  497 |   +7.13  903 |  St. Bonaventure
 807  Ja'naya Meyers            =  +1.48      176  |   +1.40  552 |   +0.07 1545 |  -12.68 2427 |  Morgan St.
 808  Grace Slaughter           =  +1.47      429  |   +2.70  156 |   -1.23 2717 |   +8.43  820 |  Missouri
 809  Macie Mays                =  +1.47      262  |   +0.77  918 |   +0.70  899 |   +6.51  948 |  Missouri St.
 810  Angelica Velez            =  +1.47      165  |   +0.84  870 |   +0.63  943 |  +14.63  531 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Baylee Lowder             =  +1.47      179  |   +0.84  867 |   +0.63  949 |   +4.22 1139 |  Coastal Carolina
 812  Olivia Klanac             =  +1.47      262  |   +2.91  123 |   -1.44 2825 |   +2.91 1254 |  Coastal Carolina
 813  Anna Liepina              =  +1.47      140  |   +0.91  813 |   +0.56 1023 |  +22.42  303 |  Miami (FL)
 814  Kayla Cooper              =  +1.47      379  |   +1.34  586 |   +0.12 1478 |   +7.97  848 |  Southern Ill.
 815  Cassidy Geddes            =  +1.46      225  |   -0.46 2000 |   +1.92  235 |   +6.46  955 |  William & Mary
 816  Peyton Gerdes             =  +1.46      340  |   +0.59 1041 |   +0.87  750 |   +6.80  929 |  High Point
 817  Ashlinn James             =  +1.46      153  |   +0.88  833 |   +0.58  995 |  +22.68  295 |  Indiana
 818  Maddy Potts               =  +1.46      174  |   +0.25 1336 |   +1.21  534 |   -1.80 1622 |  Saint Joseph's
 819  TeSani Green              =  +1.46      100  |   +0.40 1210 |   +1.06  619 |   +6.18  976 |  Lamar University
 820  Tatum Woodson             =  +1.45      204  |   +0.17 1397 |   +1.28  491 |   -2.24 1655 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jade Jones                =  +1.44      290  |   -0.58 2109 |   +2.03  201 |   +9.08  779 |  Cincinnati
 822  Esmeralda Enriquez        =  +1.44      382  |   +1.25  629 |   +0.18 1404 |  +11.09  669 |  Houston
 823  Haven Ford                =  +1.44      336  |   +2.30  235 |   -0.86 2444 |   +9.99  730 |  Murray St.
 824  Lea Bartelme              =  +1.44      244  |   +0.57 1065 |   +0.86  754 |  +14.15  546 |  Maryland
 825  Noa Morro                 =  +1.43      172  |   -0.44 1976 |   +1.87  255 |  +34.64   71 |  LSU
 826  Maya Aguilar              =  +1.43      182  |   +0.78  915 |   +0.65  930 |   -1.65 1616 |  Mercyhurst
 827  Makayla Presser-Palmer    =  +1.43      267  |   +0.36 1240 |   +1.06  617 |   +6.84  924 |  Arizona
 828  Chloe Dix                 =  +1.42      150  |   +0.82  877 |   +0.60  978 |   +7.56  873 |  Columbia
 829  Janessa Kelley            =  +1.42      153  |   +0.22 1364 |   +1.20  541 |   -9.50 2232 |  Alabama A&M
 830  KLEIGHONNA.GRABLE         =  +1.42       98  |   -0.43 1965 |   +1.85  269 |   -2.84 1706 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Sinai Douglas             =  +1.41      229  |   +1.47  517 |   -0.06 1663 |   -1.63 1613 |  FGCU
 832  Payton Muma               =  +1.40      193  |   +1.55  485 |   -0.15 1737 |   -4.39 1831 |  Wyoming
 833  Aniya Hooker              =  +1.40      294  |   +1.97  337 |   -0.57 2185 |   +7.90  850 |  Santa Clara
 834  Chloe Spreen              =  +1.40      152  |   +0.42 1190 |   +0.98  669 |  +11.21  660 |  Illinois St.
 835  Cate MacDonald            =  +1.40      273  |   +1.28  616 |   +0.12 1476 |   +6.04  988 |  Dartmouth
 836  Saroiya Ajomale           =  +1.40      307  |   +1.47  516 |   -0.08 1675 |   +3.88 1172 |  Indiana St.
 837  Shelley Duchemin          =  +1.39      167  |   -0.05 1593 |   +1.44  422 |   +2.15 1307 |  Seattle U
 838  Tahira Muhammad           =  +1.39      155  |   +1.14  686 |   +0.25 1325 |   +9.73  745 |  Dartmouth
 839  Savanna Creal             =  +1.39      235  |   +1.11  702 |   +0.28 1297 |   +4.61 1102 |  Vermont
 840  London Weaver             =  +1.39      171  |   +0.16 1409 |   +1.23  520 |  +12.36  609 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Amanda Muse               =  +1.39      108  |   +0.81  885 |   +0.58  999 |  +24.71  241 |  UCLA
 842  Kira Reynolds             =  +1.39      180  |   +0.09 1471 |   +1.30  482 |  +16.83  464 |  Colorado
 843  Jaliya Davis              =  +1.39      362  |   +1.48  512 |   -0.10 1693 |   +8.44  818 |  Kansas
 844  Emma Briggs               =  +1.38      336  |   +0.28 1301 |   +1.10  599 |  +11.76  634 |  Furman
 845  Harmonie Ware             =  +1.38      159  |   +0.41 1195 |   +0.96  682 |  +16.89  459 |  Georgia
 846  Brooklynn Renn            =  +1.37      229  |   +1.04  736 |   +0.33 1249 |   +8.93  790 |  Kansas
 847  Kamie Ellis               =  +1.37      155  |   +1.13  694 |   +0.24 1343 |   +4.92 1070 |  Ohio
 848  Elyn Bowers               =  +1.36      302  |   +2.08  305 |   -0.71 2311 |   +4.63 1101 |  Eastern Wash.
 849  Gina Nikola Pirjak        =  +1.36      249  |   -0.49 2025 |   +1.85  270 |  +17.64  441 |  Tulsa
 850  Chelsea Bishop            =  +1.36      167  |   +1.43  532 |   -0.07 1668 |   +5.44 1030 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Ally Hollifield           =  +1.36      290  |   +0.26 1321 |   +1.09  602 |   +6.86  923 |  Western Caro.
 852  Kyla Bryant               =  +1.36      250  |   +0.34 1257 |   +1.02  651 |   +6.53  946 |  Ga. Southern
 853  Yakiya Milton             =  +1.36      108  |   +0.58 1063 |   +0.78  820 |  +20.95  351 |  Clemson
 854  Xamiya Walton             =  +1.36      207  |   +1.56  484 |   -0.20 1791 |   +4.17 1145 |  Northwestern
 855  Jelena Bulajic            =  +1.35      363  |   +1.38  565 |   -0.03 1630 |   +9.25  772 |  Purdue
 856  Elli Guiney               =  +1.35      340  |   -0.18 1708 |   +1.52  380 |   +3.85 1175 |  Pepperdine
 857  Izzy Sullivan             =  +1.34      144  |   +0.99  761 |   +0.35 1233 |   -0.28 1515 |  Nevada
 858  Carleigh Wenzel           =  +1.34      197  |   +0.34 1259 |   +1.00  661 |  +23.58  271 |  Virginia Tech
 859  Camryn Tade               =  +1.34      337  |   +1.10  707 |   +0.23 1360 |   +3.94 1170 |  Army West Point
 860  Carmen Morales Romero     =  +1.34      201  |   +1.84  380 |   -0.50 2122 |  +11.57  642 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Grace Ndubueze            =  +1.33      107  |   -0.30 1835 |   +1.63  334 |  +21.98  314 |  Mississippi St.
 862  Tahys Da Silva            =  +1.33      250  |   +0.01 1540 |   +1.32  470 |  +10.60  695 |  Texas Tech
 863  Marissa Gingrich          =  +1.33      114  |   +0.01 1535 |   +1.32  473 |  +15.53  502 |  NJIT
 864  Aubrey Shaw               =  +1.33      173  |   +0.04 1503 |   +1.29  488 |   +6.48  952 |  Harvard
 865  Emily Eadie               =  +1.33      222  |   +0.71  964 |   +0.62  958 |   +6.59  941 |  Princeton
 866  Neleigh Gessert           =  +1.33      233  |   +0.85  860 |   +0.47 1110 |   +3.03 1241 |  Creighton
 867  Mackenzie Pettinelli      =  +1.32      247  |   +0.67  991 |   +0.66  926 |   +6.18  977 |  St. Bonaventure
 868  Stella Lockhart           =  +1.32      156  |   +0.55 1092 |   +0.78  824 |   +8.05  840 |  Georgetown
 869  Keiara Curtis             =  +1.32      158  |   +0.50 1128 |   +0.82  789 |   +1.11 1395 |  New Mexico
 870  Lana McCarthy             =  +1.32      167  |   +0.69  976 |   +0.63  950 |   +9.84  738 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Hannah Kohn               =  +1.32      341  |   +1.37  566 |   -0.05 1656 |  +12.39  608 |  South Fla.
 872  Aaliyah Blanchard         =  +1.32      326  |   +0.04 1514 |   +1.28  489 |   +2.84 1261 |  Middle Tenn.
 873  Mikayla Werner            =  +1.32      286  |   -0.57 2089 |   +1.88  248 |   +3.54 1200 |  St. Thomas (MN)
 874  Miriley Simon             =  +1.32      207  |   +1.01  756 |   +0.31 1270 |   +1.54 1354 |  North Dakota St.
 875  Loghan Johnson            =  +1.32      171  |   +0.51 1124 |   +0.81  800 |  +12.73  594 |  UNCW
 876  Cerina Rolle              =  +1.31      323  |   +1.05  735 |   +0.27 1310 |   -0.15 1508 |  FGCU
 877  Reganne Reardon           =  +1.31      234  |   +1.20  659 |   +0.11 1493 |   +4.17 1146 |  Army West Point
 878  Lauren Bailey             =  +1.31      153  |   -0.38 1911 |   +1.69  316 |  +16.81  465 |  Furman
 879  Sarah Owona               =  +1.31      250  |   +0.85  862 |   +0.46 1123 |  +10.35  709 |  Chattanooga
 880  Taija Sta. Maria          =  +1.31      284  |   -0.19 1722 |   +1.50  389 |   +4.80 1083 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Anastasija Veljovic       =  +1.31      282  |   -1.10 2529 |   +2.41  104 |   +6.43  957 |  Fordham
 882  Kortney Doman             =  +1.31      337  |   +0.14 1434 |   +1.17  556 |   +0.58 1443 |  Southern Utah
 883  Adora Nwude               =  +1.31      192  |   +0.38 1228 |   +0.93  709 |   +8.93  788 |  Wake Forest
 884  Kristen McMillan          =  +1.31      259  |   +0.07 1482 |   +1.23  519 |   +4.19 1143 |  Indiana St.
 885  Courtenay Lee             =  +1.30      107  |   +0.01 1541 |   +1.30  485 |   -6.98 2029 |  Southeast Mo. St.
 886  Tish Blackwood            =  +1.29      179  |   -0.09 1625 |   +1.38  446 |  +10.48  701 |  Austin Peay
 887  Elena Alvarez Castellanos =  +1.29      266  |   +0.14 1435 |   +1.15  569 |   +5.10 1053 |  Davidson
 888  Danae Powell              =  +1.28      267  |   -1.49 2776 |   +2.77   64 |   +8.24  830 |  LMU (CA)
 889  Ramiah Augurson           =  +1.28      195  |   -0.58 2100 |   +1.85  265 |  +12.17  620 |  Southern Miss.
 890  Viki Matulevicius         =  +1.27      133  |   +0.69  975 |   +0.58  994 |   +3.01 1244 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Aimee Michel              =  +1.27      338  |   +1.04  738 |   +0.23 1359 |   +7.59  872 |  New Mexico St.
 892  Caitlin Staley            =  +1.27      128  |   +0.99  759 |   +0.28 1300 |  +29.98  134 |  Alabama
 893  Gabbie Grooms             =  +1.27      234  |   +0.84  868 |   +0.43 1150 |  +11.11  666 |  Chattanooga
 894  Kinley Lewis              =  +1.27      171  |   +0.24 1342 |   +1.03  646 |  +10.87  678 |  James Madison
 895  Jessica Petrie            =  +1.27      188  |   +0.50 1133 |   +0.77  834 |  +15.66  500 |  Indiana
 896  Kobe Johnson              =  +1.26      126  |   +0.56 1078 |   +0.71  886 |   +4.18 1144 |  UTEP
 897  Imani Lester              =  +1.26      196  |   -0.14 1670 |   +1.40  437 |  +16.88  461 |  Rutgers
 898  Kate Hollifield           =  +1.26      265  |   +1.11  704 |   +0.15 1447 |   +7.74  860 |  Western Caro.
 899  Juliann Woodard           =  +1.25      404  |   +0.39 1217 |   +0.87  752 |   +5.56 1021 |  High Point
 900  Maggie Hutka              =  +1.25      204  |   +0.37 1230 |   +0.88  747 |   +5.24 1043 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Ashley Singhateh          =  +1.25      351  |   +1.05  728 |   +0.19 1399 |   +0.70 1430 |  Indiana St.
 902  Aniss Tagayi              =  +1.24      253  |   +0.91  809 |   +0.33 1251 |   -2.33 1665 |  Ball St.
 903  Raevin Washington         =  +1.24      249  |   +1.36  575 |   -0.12 1709 |   +9.97  731 |  Duquesne
 904  Naomy Zonzon-Huyghe       =  +1.24      174  |   -0.43 1966 |   +1.67  324 |   +8.32  825 |  UC Santa Barbara
 905  Taya Ellis                =  +1.24      224  |   -0.25 1784 |   +1.49  396 |  +19.74  379 |  Butler
 906  Kate Amelotte             =  +1.23      154  |   -0.01 1559 |   +1.24  510 |   +5.04 1064 |  Creighton
 907  Spela Brecelj             =  +1.23      283  |   +0.78  911 |   +0.45 1136 |   +7.50  878 |  California Baptist
 908  Alicia Mitchell           =  +1.23      112  |   +0.98  768 |   +0.25 1332 |  +11.50  645 |  Columbia
 909  Kejia Ran                 =  +1.23      205  |   +0.25 1337 |   +0.98  672 |   +7.31  893 |  Xavier
 910  Zara Russell              =  +1.22      170  |   +1.06  726 |   +0.16 1435 |  +16.31  481 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  London Caldwell           =  +1.21      142  |   +1.09  714 |   +0.12 1475 |   +4.32 1127 |  Delaware
 912  Molly Rullo               =  +1.21      319  |   +0.99  764 |   +0.22 1366 |   +2.88 1257 |  Drexel
 913  Vivian Iwuchukwu          =  +1.21      302  |   +1.63  447 |   -0.43 2060 |   +5.74 1008 |  Florida
 914  Shannon Blacher           =  +1.20      235  |   +0.35 1246 |   +0.85  763 |   -7.49 2067 |  Southern Ind.
 915  Kynnedi Davis             =  +1.20      299  |   +1.29  609 |   -0.09 1689 |   +7.73  862 |  Southern Ill.
 916  Vanessa Harris            =  +1.20      316  |   +0.71  957 |   +0.48 1105 |   +6.01  990 |  Florida
 917  Anne Bair                 =  +1.19      284  |   +0.99  762 |   +0.20 1388 |   +5.20 1048 |  George Washington
 918  Marley Bell               =  +1.19      146  |   +1.27  619 |   -0.08 1677 |   +3.57 1198 |  Bethune-Cookman
 919  Jailynn Brill             =  +1.19      229  |   +0.42 1192 |   +0.77  832 |   -1.82 1626 |  East Texas A&M
 920  Mia Broom                 =  +1.19      379  |   +0.98  770 |   +0.21 1382 |   +5.55 1022 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Hodaya Kabada             =  +1.19      119  |   +0.63 1019 |   +0.56 1020 |   +4.12 1150 |  CSUN
 922  Deniya Prawl              =  +1.19      132  |   -0.45 1982 |   +1.63  335 |  +23.20  281 |  Louisville
 923  Destiny Bynum-Johnson     =  +1.18      287  |   +0.99  763 |   +0.19 1401 |   -0.84 1551 |  Howard
 924  Trinity Moore             =  +1.18      280  |   +0.53 1105 |   +0.65  934 |   +9.30  767 |  James Madison
 925  Marta Guilera             =  +1.17      179  |   -0.04 1587 |   +1.21  535 |   +0.36 1466 |  Winthrop
 926  Theresa Hagans            =  +1.16      402  |   -0.06 1602 |   +1.23  525 |   +5.80 1005 |  SMU
 927  Toby Nweke                =  +1.16       95  |   -0.22 1746 |   +1.38  447 |  +12.08  627 |  Princeton
 928  Anna Shreeve              =  +1.16      231  |   -1.21 2615 |   +2.37  109 |   +2.75 1270 |  Utah Valley
 929  Laylah Reese              =  +1.16      261  |   -0.35 1881 |   +1.51  386 |   -3.19 1731 |  Central Ark.
 930  E'Marriha Johnson         =  +1.16      170  |   +1.83  382 |   -0.67 2275 |  +13.63  561 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Ayala Oren                =  +1.16      360  |   +0.60 1033 |   +0.56 1029 |   +9.25  771 |  Duquesne
 932  Bri Robinson              =  +1.16      214  |   +0.53 1106 |   +0.63  951 |   +9.26  769 |  South Dakota
 933  Brooke Wilson             =  +1.15      266  |   -0.15 1676 |   +1.30  481 |   +4.41 1120 |  Army West Point
 934  Elisabeth Aegisdottir     =  +1.15      198  |   +0.55 1091 |   +0.61  971 |   -1.93 1636 |  Liberty
 935  Laine McGurk              =  +1.15      317  |   -0.10 1639 |   +1.26  502 |   +3.02 1243 |  Drexel
 936  Alannah Nerocker          =  +1.15      195  |   -1.41 2730 |   +2.56   82 |   +2.16 1306 |  Bethune-Cookman
 937  Teryn Gardner             =  +1.15      316  |   +2.12  291 |   -0.97 2530 |   +3.95 1167 |  Gonzaga
 938  Sophia Gregory            =  +1.15      226  |   -0.45 1990 |   +1.60  352 |   -2.13 1649 |  Liberty
 939  Camila De Pool            =  +1.15      100  |   +0.12 1446 |   +1.03  643 |   +4.31 1130 |  Col. of Charleston
 940  Cori Allen                =  +1.14      212  |   +0.98  771 |   +0.17 1428 |   +5.80 1006 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Katie Donovan             =  +1.14      276  |   +0.14 1437 |   +1.00  658 |   +1.37 1364 |  Davidson
 942  Jada Kendrick             =  +1.14      205  |   -0.75 2258 |   +1.88  247 |   +3.12 1235 |  Howard
 943  Kyiah Prestridge          =  +1.14      260  |   +1.59  467 |   -0.45 2077 |  +12.71  595 |  Arkansas
 944  Gerda Raulusaityte        =  +1.14      240  |   +0.58 1060 |   +0.56 1030 |   +5.64 1015 |  Arizona
 945  McKynnlie Dalan           =  +1.14      184  |   +0.60 1034 |   +0.53 1045 |   +6.34  963 |  Gonzaga
 946  Trinity Holsinger         =  +1.13       94  |   +1.26  621 |   -0.13 1724 |   +5.93 1000 |  Liberty
 947  Alyssa Berry              =  +1.13      176  |   +1.03  746 |   +0.10 1508 |   +4.31 1129 |  Purdue Fort Wayne
 948  Sofia Munoz               =  +1.13      155  |   +1.41  548 |   -0.28 1906 |  +10.59  697 |  Georgia Tech
 949  Heloisa Carrera           =  +1.13      266  |   +0.18 1390 |   +0.94  703 |  +19.96  372 |  Arizona St.
 950  Sammie Wagner             =  +1.12      276  |   +1.64  445 |   -0.51 2139 |   +3.48 1205 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Emily Robinson            =  +1.12      418  |   +1.39  561 |   -0.27 1878 |  +10.59  698 |  Arkansas
 952  Tessa Liggio              =  +1.12      267  |   +1.37  568 |   -0.25 1864 |   +2.50 1281 |  Bucknell
 953  Tootie Lockett            =  +1.12      248  |   +0.74  940 |   +0.38 1198 |  +15.50  505 |  Mississippi St.
 954  Reyleigh Hess             =  +1.12      252  |   +1.18  672 |   -0.06 1662 |   +6.92  917 |  California Baptist
 955  Skye Owen                 =  +1.12      171  |   +0.51 1126 |   +0.61  968 |   +8.47  817 |  Florida
 956  Summer Yancy              =  +1.12      335  |   +0.25 1332 |   +0.86  757 |   +4.86 1075 |  George Mason
 957  Ivona Djikanovic          =  +1.11      281  |   +0.76  924 |   +0.35 1228 |   +4.84 1079 |  St. Bonaventure
 958  Sylvie Jackson            =  +1.11      110  |   +0.15 1419 |   +0.96  684 |   +9.70  746 |  Davidson
 959  Gabriella Kelley          =  +1.11      127  |   +0.60 1037 |   +0.51 1069 |   +9.53  756 |  Penn
 960  McKayla Hosley            =  +1.11      165  |   +0.77  920 |   +0.34 1241 |   -2.61 1687 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Marta Fernandez           =  +1.11      228  |   +0.99  760 |   +0.12 1487 |   +7.76  859 |  Cincinnati
 962  Olivia Johnston           =  +1.11      217  |   -0.11 1646 |   +1.22  532 |   -0.92 1557 |  Lehigh
 963  Karolina Padilla          =  +1.10      170  |   -0.82 2320 |   +1.93  234 |   -5.92 1948 |  Denver
 964  Talayah Walker            =  +1.10      361  |   +1.28  613 |   -0.19 1777 |   +3.76 1180 |  Georgia Tech
 965  Elina Aarnisalo           =  +1.10      183  |   +1.37  569 |   -0.27 1894 |  +13.18  574 |  UCLA
 966  Erin Condron              =  +1.10      236  |   +0.26 1329 |   +0.84  771 |   +3.60 1196 |  UC San Diego
 967  Regan Williams            =  +1.10      144  |   +0.64 1009 |   +0.45 1127 |   +8.13  836 |  Kansas
 968  Caterina Piatti           =  +1.09      322  |   +1.70  420 |   -0.61 2229 |   +8.58  808 |  Virginia
 969  Kennedy Langham           =  +1.09      136  |   -0.59 2112 |   +1.68  320 |   +1.77 1340 |  Southern Miss.
 970  Raiane Dos Santos         =  +1.09      158  |   +0.83  871 |   +0.26 1320 |   +4.87 1074 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kayl Petersen             =  +1.09      307  |   +0.72  956 |   +0.37 1213 |   +5.34 1035 |  Marquette
 972  Rylie Hite                =  +1.09      208  |   +1.14  687 |   -0.06 1657 |   -1.46 1592 |  East Carolina
 973  Mia Kalich                =  +1.08      236  |   +0.41 1199 |   +0.68  913 |   +0.55 1444 |  Youngstown St.
 974  Casey Harter              =  +1.08      394  |   +2.25  250 |   -1.16 2679 |   +2.52 1280 |  Northwestern
 975  Zoe Brooks                =  +1.08      259  |   +0.59 1049 |   +0.49 1085 |   +6.23  973 |  NC State
 976  Oshauna Holland           =  +1.08      272  |   +2.15  282 |   -1.07 2609 |   +6.01  991 |  Wake Forest
 977  Meredith Tippner          =  +1.08      337  |   -0.18 1710 |   +1.26  500 |   +7.01  909 |  High Point
 978  Alayna Rocco              =  +1.08      151  |   +0.31 1281 |   +0.77  837 |   +5.35 1034 |  Harvard
 979  McKinley Willardson       =  +1.07      206  |   -0.85 2347 |   +1.92  236 |   +5.62 1018 |  California Baptist
 980  Jocelyne Grier            =  +1.07      454  |   +0.71  961 |   +0.36 1219 |   +6.10  981 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jasmyn Cooper-Derba       =  +1.07      367  |   +2.16  279 |   -1.09 2629 |   +3.27 1222 |  Northwestern
 982  Jessica Ajayi             =  +1.07      135  |   +0.86  857 |   +0.21 1384 |   +7.99  847 |  San Diego
 983  Quinn Vice                =  +1.06      273  |   +0.92  807 |   +0.15 1449 |   -2.13 1650 |  Drake
 984  Aima Ofunrein             =  +1.06      246  |   +1.33  589 |   -0.27 1890 |   +1.34 1368 |  Brown
 985  Sara Mangan               =  +1.06      248  |   +1.60  456 |   -0.54 2161 |   +6.64  937 |  Portland
 986  Savannah Curry            =  +1.06      201  |   +0.24 1355 |   +0.82  793 |  +13.81  556 |  South Fla.
 987  Kaliyah Sain              =  +1.05      328  |   +1.10  712 |   -0.04 1642 |   -5.61 1920 |  Maine
 988  Quanirah Montague         =  +1.05      191  |   +0.23 1358 |   +0.82  787 |   +8.00  845 |  Auburn
 989  Angelina Hodgens          =  +1.05      101  |   +0.12 1447 |   +0.93  707 |   -5.23 1888 |  Sacred Heart
 990  Kaitlin Cassidy           =  +1.04      175  |   +0.94  793 |   +0.11 1501 |   -2.06 1645 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Monet Dance               =  +1.04      175  |   +0.39 1214 |   +0.65  931 |   +6.24  972 |  William & Mary
 992  Maren Westin              =  +1.04      126  |   +0.44 1168 |   +0.60  981 |   +7.77  858 |  Green Bay
 993  Nicole Torresani          =  +1.04      369  |   +0.12 1445 |   +0.92  721 |   +6.87  922 |  VCU
 994  Winner Bartholomew        =  +1.04      221  |   +0.86  856 |   +0.18 1414 |   +8.87  793 |  Georgetown
 995  Delilah Soltys            =  +1.04      272  |   -0.01 1554 |   +1.05  628 |   +8.53  812 |  James Madison
 996  Pinja Paananen            =  +1.04      101  |   +0.34 1256 |   +0.69  902 |  +10.65  691 |  Sacramento St.
 997  Alexis Cortez             =  +1.03      302  |   +0.79  902 |   +0.24 1348 |   +4.58 1104 |  Air Force
 998  Eris Lester               =  +1.03      125  |   +1.13  692 |   -0.10 1695 |  +16.65  471 |  Virginia
 999  Rieyan DeSouze            =  +1.03      199  |   +0.39 1213 |   +0.64  939 |   +9.50  758 |  Texas A&M
1000  Tierney Madigan           =  +1.03      314  |   +1.65  437 |   -0.62 2243 |   -3.21 1732 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Atlee Vanesko             =  +1.03      122  |   +0.87  840 |   +0.16 1439 |  +25.28  223 |  Ohio St.
1002  Terrayah McCoy            =  +1.03      219  |   +1.79  392 |   -0.76 2357 |   -3.74 1780 |  East Texas A&M
1003  Yasmeen Schmidt           =  +1.03      178  |   +0.73  949 |   +0.30 1280 |   +8.55  810 |  Grand Canyon
1004  Meri Kanerva              =  +1.02      393  |   +0.43 1186 |   +0.60  983 |   +3.26 1223 |  Xavier
1005  Kyra Anderson             =  +1.02      221  |   +0.62 1025 |   +0.41 1175 |  +21.92  316 |  Texas St.
1006  Piper Engelby             =  +1.02      330  |   -0.32 1856 |   +1.35  462 |   +6.26  968 |  NJIT
1007  Isaline Alexander         =  +1.02      117  |   +0.46 1158 |   +0.56 1016 |  +27.34  181 |  Michigan St.
1008  Carmen Richardson         =  +1.02      237  |   -0.80 2307 |   +1.82  274 |   +3.40 1211 |  ETSU
1009  Fiona Hastick             =  +1.02      307  |   +0.39 1215 |   +0.63  953 |   +3.30 1218 |  Army West Point
1010  Tiara Bellamy             =  +1.02      212  |   +0.45 1166 |   +0.57 1006 |  +10.10  723 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Lucile Jerome             =  +1.01      376  |   +1.99  326 |   -0.98 2540 |   +2.87 1260 |  Xavier
1012  Torin Rogers              =  +1.01      247  |   -0.22 1756 |   +1.24  515 |   -0.34 1520 |  App State
1013  Zachara Perkins           =  +1.01      412  |   +1.04  739 |   -0.03 1631 |  +14.84  524 |  Rutgers
1014  Jasmyn Lott               =  +1.01      310  |   +0.86  852 |   +0.15 1448 |   -1.22 1575 |  UNLV
1015  Amaya Williams            =  +1.00      153  |   +0.09 1470 |   +0.92  719 |  +20.61  357 |  Arizona St.
1016  Ellie McDermid            =  +1.00      386  |   -0.03 1574 |   +1.03  642 |   +0.12 1486 |  Bradley
1017  Jordan Ode                =  +1.00      330  |   +1.34  585 |   -0.34 1972 |   +3.51 1203 |  Georgia Tech
1018  Evie Bruce                =  +1.00      117  |   +0.48 1142 |   +0.52 1058 |  +13.15  577 |  Chattanooga
1019  Shay Ijiwoye              =  +1.00      420  |   +0.88  837 |   +0.12 1479 |   -3.81 1787 |  Stanford
1020  Anaiah Jenkins            =  +1.00      134  |   +0.15 1418 |   +0.85  766 |   -0.05 1502 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Jayden McBride            =  +1.00      163  |   +1.17  675 |   -0.17 1764 |   +2.70 1271 |  App State
1022  Ava Schmidt               =  +1.00      109  |   +0.47 1146 |   +0.52 1057 |  +16.42  478 |  Santa Clara
1023  Alyssa Koerkenmeier       =  +0.99      281  |   -0.48 2012 |   +1.47  408 |   +6.75  931 |  Saint Louis
1024  Angela Williams           =  +0.99      220  |   +0.70  972 |   +0.30 1282 |   +8.48  816 |  UMBC
1025  Emmy Ersdala              =  +0.99       88  |   +0.51 1119 |   +0.48 1100 |   +8.44  819 |  UC Davis
1026  Kate Wernli               =  +0.99      191  |   +0.88  834 |   +0.11 1499 |   -0.98 1561 |  New Mexico
1027  Morgan Hawkins            =  +0.99      148  |   +0.86  851 |   +0.13 1471 |  -17.10 2662 |  Northern Ariz.
1028  Brilee Price              =  +0.99      149  |   +0.44 1173 |   +0.55 1035 |   +9.74  743 |  Austin Peay
1029  Ni'Kiah Chesterfield      =  +0.98      212  |   +1.35  582 |   -0.36 1992 |   +6.60  939 |  Marshall
1030  Ava Andrews               =  +0.98      224  |   +0.80  894 |   +0.18 1413 |   +0.17 1480 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Nicole Ogun               =  +0.98      289  |   +0.47 1152 |   +0.51 1068 |   -7.75 2090 |  Utah St.
1032  Martina Boba              =  +0.98      252  |   +0.20 1383 |   +0.78  827 |   +9.00  785 |  Bryant
1033  Hadley Thul               =  +0.98      253  |   +1.86  374 |   -0.88 2456 |   -2.30 1661 |  South Dakota St.
1034  Rubi Gray                 =  +0.98      246  |   -0.19 1723 |   +1.17  557 |  +13.50  565 |  Fresno St.
1035  Olivia Schmitt            =  +0.98       97  |   +0.25 1334 |   +0.72  870 |  +17.93  435 |  Syracuse
1036  Ashleigh Connor           =  +0.98      322  |   +0.66  994 |   +0.31 1266 |  +13.61  562 |  Iowa St.
1037  Brianne Bailey            =  +0.98      116  |   +0.75  929 |   +0.22 1368 |   +2.16 1304 |  Montana St.
1038  Jami Hill                 =  +0.97      175  |   +1.23  639 |   -0.26 1870 |  +21.73  321 |  Pittsburgh
1039  Paris Gilmore             =  +0.97      123  |   +0.44 1169 |   +0.53 1049 |   +6.22  974 |  Marshall
1040  Nia Scott                 =  +0.97      308  |   +0.26 1328 |   +0.71  881 |   +8.70  800 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Seleh Harmon              =  +0.96      267  |   +1.43  534 |   -0.47 2093 |   +4.71 1093 |  Pepperdine
1042  Amor Harris               =  +0.96      172  |   +0.59 1044 |   +0.37 1211 |   +7.43  884 |  George Washington
1043  Kaylea Lacey              =  +0.96      286  |   +0.86  848 |   +0.10 1518 |   +3.11 1236 |  Wichita St.
1044  Abbey Schreacke           =  +0.96      175  |   +1.21  654 |   -0.25 1858 |  +10.05  726 |  Missouri
1045  Believe Tshibangu         =  +0.95      188  |   +0.49 1137 |   +0.46 1125 |   -5.45 1907 |  Eastern Mich.
1046  J'Niya Weaver             =  +0.95      167  |   +1.22  649 |   -0.27 1889 |   -1.41 1588 |  Jacksonville
1047  Ashleigh Battle           =  +0.95      200  |   -0.42 1956 |   +1.37  455 |   -7.42 2061 |  Charleston So.
1048  Allie Ziebell             =  +0.94      157  |   +0.81  884 |   +0.13 1470 |   +7.78  857 |  UConn
1049  Anyla Herbert             =  +0.94      297  |   +0.88  838 |   +0.07 1551 |   +1.43 1361 |  Iona
1050  Jenna Lawrence            =  +0.94       96  |   +0.93  799 |   +0.01 1595 |  +19.18  398 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Trinity Rowe              =  +0.93      269  |   +1.40  557 |   -0.46 2090 |   +1.78 1338 |  Western Ky.
1052  Caroline Mullins          =  +0.93      206  |   +1.36  580 |   -0.42 2055 |   +2.90 1255 |  Coastal Carolina
1053  Aspen Caldwell            =  +0.93      314  |   +0.26 1326 |   +0.67  919 |   +4.30 1131 |  Idaho St.
1054  Jyah LoVett               =  +0.93      265  |   +0.39 1222 |   +0.54 1040 |   +1.69 1345 |  Toledo
1055  Avory DeCoite             =  +0.93      110  |   +0.25 1338 |   +0.68  910 |   +1.24 1381 |  Montana
1056  Sophie Hawkinson          =  +0.92      229  |   +0.97  778 |   -0.05 1646 |   -0.83 1549 |  North Dakota St.
1057  Kennedy Harris            =  +0.92      252  |   +0.44 1172 |   +0.48 1103 |  +13.93  551 |  West Virginia
1058  Dany Diaz                 =  +0.92      185  |   -0.18 1706 |   +1.10  601 |   +8.67  804 |  Siena
1059  Alyse Aby                 =  +0.92      191  |   -0.04 1591 |   +0.96  681 |   +4.49 1114 |  Eastern Wash.
1060  Grace Mbugua              =  +0.92      126  |   +0.70  965 |   +0.21 1383 |  +25.25  225 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jazzy Wilkerson           =  +0.91      193  |   -0.44 1978 |   +1.36  457 |   +5.09 1056 |  Idaho St.
1062  Emilie Bessell            =  +0.91      253  |   +0.47 1149 |   +0.44 1144 |   +5.66 1013 |  Davidson
1063  Lucia France              =  +0.91      159  |   +0.63 1020 |   +0.28 1301 |   +4.98 1066 |  ETSU
1064  Shirel Nahum              =  +0.90      243  |   +0.48 1143 |   +0.42 1166 |   +6.05  987 |  UC Irvine
1065  Evyn Carrier              =  +0.90      171  |   +1.33  592 |   -0.43 2065 |   +9.44  761 |  UIC
1066  Kiera Pemberton           =  +0.90      283  |   +1.01  754 |   -0.11 1703 |   +4.36 1126 |  San Diego
1067  Francie Morris            =  +0.90      243  |   +0.15 1426 |   +0.75  850 |   -5.46 1908 |  Samford
1068  Deborah Davenport         =  +0.90      145  |   -0.81 2309 |   +1.70  309 |  +18.87  408 |  Arizona St.
1069  Madison Howard            =  +0.90      185  |   +1.13  691 |   -0.24 1843 |   +9.08  780 |  Syracuse
1070  Shariah Gailes            =  +0.89      217  |   +1.31  601 |   -0.42 2045 |   -1.44 1591 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Brianna Mead              =  +0.89      190  |   +0.91  814 |   -0.02 1623 |   +1.12 1393 |  North Florida
1072  Ajong Lual                =  +0.89      100  |   +0.03 1519 |   +0.86  759 |   +9.32  765 |  Sacramento St.
1073  Ava Leroux                =  +0.89      213  |   +1.16  676 |   -0.28 1896 |   +1.51 1356 |  Robert Morris
1074  Madison Naro              =  +0.89      264  |   +0.43 1176 |   +0.45 1129 |   +7.25  896 |  UC Santa Barbara
1075  Chaney Spencer            =  +0.89      185  |   +0.52 1107 |   +0.36 1218 |  +13.17  576 |  Texas A&M
1076  Lynn Peters               =  +0.89      116  |   +0.69  978 |   +0.20 1393 |   +1.36 1367 |  Liberty
1077  Princess Okafor Nweze     =  +0.88      142  |   +0.59 1053 |   +0.30 1285 |   +0.80 1418 |  CSUN
1078  Jaelynn Scott             =  +0.88       99  |   +0.28 1305 |   +0.60  982 |  +21.12  346 |  Tulsa
1079  Ines Bettencourt          =  +0.88      332  |   -0.13 1658 |   +1.01  656 |   +3.04 1240 |  Gonzaga
1080  Arianna Jackson           =  +0.87      304  |   +0.16 1411 |   +0.72  879 |  +12.34  611 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Macy Spencer              =  +0.87      397  |   -0.32 1852 |   +1.20  542 |   +6.05  985 |  VCU
1082  Praise Egharevba          =  +0.87      126  |   +0.36 1245 |   +0.51 1066 |   +2.92 1251 |  UTSA
1083  Gabriela Escorial Ferrero =  +0.87      145  |   +0.14 1430 |   +0.72  872 |   +4.66 1098 |  Seattle U
1084  NYA.ROBERTSON             =  +0.86      181  |   +0.49 1140 |   +0.38 1204 |  +20.45  361 |  Tennessee
1085  Nila Giraud               =  +0.86      134  |   +0.31 1278 |   +0.55 1038 |   +8.30  827 |  Siena
1086  Brooke McLeod             =  +0.86      279  |   -0.20 1735 |   +1.06  622 |   +4.81 1082 |  Dayton
1087  Alli Zajac                =  +0.86      156  |   +1.65  440 |   -0.79 2375 |   -6.14 1964 |  Eastern Mich.
1088  Francesca Baldassarre     =  +0.85       99  |   +0.24 1350 |   +0.61  963 |  +25.87  205 |  Virginia Tech
1089  Karrington Asp            =  +0.85      264  |   +0.72  955 |   +0.14 1458 |   -1.28 1578 |  North Dakota St.
1090  Ashley Redd               =  +0.85      208  |   -0.58 2101 |   +1.43  428 |   +1.61 1353 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Jalayah Ingram            =  +0.85      168  |   +1.11  701 |   -0.26 1874 |  +11.23  656 |  Texas Tech
1092  Natalie Fox               =  +0.84      189  |   -0.65 2169 |   +1.49  397 |   +4.84 1078 |  William & Mary
1093  Alex Couch                =  +0.84       91  |   +1.13  689 |   -0.29 1912 |   +1.34 1369 |  Drake
1094  Amelia Pfeiffer           =  +0.84      143  |   +0.32 1275 |   +0.52 1054 |   +4.09 1153 |  Tennessee Tech
1095  Shadasia Brackens         =  +0.84      235  |   +0.78  908 |   +0.06 1559 |   -1.49 1597 |  Old Dominion
1096  Adama Badjie Coly         =  +0.84      161  |   +0.62 1024 |   +0.22 1371 |   +2.09 1314 |  FIU
1097  Amirah Anderson           =  +0.83      310  |   +1.59  461 |   -0.76 2349 |  +20.41  362 |  Alabama
1098  Jovi Lefotu               =  +0.83      208  |   -0.62 2135 |   +1.45  421 |   -3.46 1754 |  Hawaii
1099  Amaia Jackson             =  +0.83       94  |   +1.15  683 |   -0.32 1954 |  +20.05  371 |  Clemson
1100  Stephanie Okechukwu       =  +0.82      171  |   -0.45 1980 |   +1.27  494 |  +12.29  616 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jocelyn Land              =  +0.82      206  |   +1.24  633 |   -0.42 2051 |   -4.05 1806 |  Montana
1102  Mia Mancini               =  +0.82      337  |   +0.24 1353 |   +0.59  990 |   +8.07  839 |  Bryant
1103  Mauriana Hashemian-Orr    =  +0.82       95  |   -0.08 1617 |   +0.90  733 |  +12.90  587 |  UC Santa Barbara
1104  Destinee Hooks            =  +0.82      317  |   +0.44 1175 |   +0.38 1194 |   +8.60  807 |  Texas Tech
1105  Tamya Smith               =  +0.82      216  |   +1.89  366 |   -1.07 2607 |   +1.86 1327 |  Memphis
1106  Brooke Winchester         =  +0.82      145  |   +0.43 1177 |   +0.38 1192 |   +1.36 1366 |  North Florida
1107  Adriana Robles            =  +0.82      249  |   +0.09 1466 |   +0.72  869 |   -2.59 1685 |  UTSA
1108  Amani Jenkins             =  +0.81       93  |   -0.01 1564 |   +0.83  782 |  +24.30  252 |  Virginia Tech
1109  Brittany Harshaw          =  +0.81      335  |   +0.72  952 |   +0.09 1523 |   +8.85  794 |  Kansas
1110  Belle Ratliff             =  +0.81      172  |   +0.44 1170 |   +0.37 1212 |   -0.23 1512 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Olivia Leung              =  +0.81      356  |   +0.74  938 |   +0.07 1552 |   +4.05 1160 |  Dayton
1112  Izzy McPherson            =  +0.81      274  |   -0.03 1579 |   +0.84  775 |   +8.70  802 |  Chattanooga
1113  Jania Akins               =  +0.81      104  |   +0.37 1234 |   +0.44 1147 |   -4.16 1819 |  Canisius
1114  Jada Gay                  =  +0.80      182  |   -0.44 1973 |   +1.24  513 |   +9.62  750 |  Southern Miss.
1115  Adrianna Gonzalez         =  +0.80      327  |   +1.16  677 |   -0.37 1994 |   +1.64 1349 |  Iona
1116  Millie Pearson            =  +0.80      123  |   +0.68  980 |   +0.11 1496 |   -7.48 2066 |  Morehead St.
1117  Krista Lukasevica         =  +0.80      167  |   +0.11 1456 |   +0.69  904 |   +3.47 1206 |  UTEP
1118  Anala Nelson              =  +0.79      273  |   +0.03 1515 |   +0.76  844 |   +3.42 1210 |  ETSU
1119  Anna Foley                =  +0.79      201  |   +0.55 1089 |   +0.24 1352 |   +1.00 1403 |  Villanova
1120  Olivia Downs              =  +0.79      256  |   +0.30 1289 |   +0.49 1092 |   +5.42 1031 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Larissa Hubbard           =  +0.78      125  |   -1.10 2522 |   +1.88  253 |   +5.49 1027 |  Lamar University
1122  Ava Card                  =  +0.78      153  |   +1.08  718 |   -0.30 1923 |  +12.26  618 |  Chattanooga
1123  Solenne Olenga            =  +0.78      207  |   +0.67  988 |   +0.11 1494 |   -2.49 1678 |  Lamar University
1124  Grace Galbavy             =  +0.78      235  |   -1.25 2642 |   +2.03  200 |   +6.10  982 |  Wake Forest
1125  Eva Agba                  =  +0.78      252  |   +0.29 1294 |   +0.49 1091 |   +8.40  821 |  New Mexico St.
1126  Lara Alonso               =  +0.78      217  |   +0.26 1330 |   +0.52 1056 |   +2.48 1284 |  Oregon St.
1127  JaNyla Bush               =  +0.77      216  |   -0.57 2095 |   +1.34  464 |   +5.39 1033 |  Missouri St.
1128  J'Adore Young             =  +0.77      344  |   +1.01  753 |   -0.24 1845 |   -3.70 1775 |  Providence
1129  Mable Doumbia             =  +0.77      182  |   -0.18 1712 |   +0.96  691 |   +2.16 1305 |  FIU
1130  Sharnecce Currie-Jelks    =  +0.77      330  |   +1.26  628 |   -0.48 2109 |   +8.49  815 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Whitney Hart              =  +0.76      195  |   +0.88  832 |   -0.12 1711 |   +7.48  879 |  Southern Miss.
1132  Devin Cosgriff            =  +0.76       88  |   +0.75  933 |   +0.01 1593 |  +30.44  125 |  Michigan
1133  Stella Sakalas            =  +0.76      116  |   +1.05  730 |   -0.29 1915 |  +18.89  407 |  BYU
1134  Raven Preston             =  +0.76      196  |   +0.88  835 |   -0.12 1716 |   -0.17 1509 |  App State
1135  Gabby Casey               =  +0.75      302  |   +0.99  765 |   -0.24 1842 |   -3.86 1791 |  Saint Joseph's
1136  Kailyn Gilbert            =  +0.75      391  |   -0.63 2155 |   +1.38  445 |   +7.86  854 |  Texas A&M
1137  Bella Hasan               =  +0.75      169  |   +0.74  936 |   +0.00 1605 |   +1.30 1375 |  Southern Utah
1138  Jasmine Timmerson         =  +0.75      152  |   +0.03 1522 |   +0.72  877 |   +6.00  992 |  Davidson
1139  Claire Fraser             =  +0.75      278  |   +0.81  886 |   -0.07 1666 |   +0.75 1424 |  Seattle U
1140  Cora Horvath              =  +0.74      236  |   +0.49 1135 |   +0.25 1336 |   -3.68 1770 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Salma Khedr               =  +0.74      269  |   -0.41 1941 |   +1.15  570 |   +7.35  891 |  UIC
1142  Cail Jahnke               =  +0.74      107  |   -0.16 1694 |   +0.90  732 |  +18.26  426 |  Colorado
1143  Soma Okolo                =  +0.74      111  |   +0.67  990 |   +0.07 1548 |  +20.40  363 |  Miami (FL)
1144  Sara Lewis                =  +0.74      312  |   +0.80  893 |   -0.07 1665 |   +4.66 1097 |  George Washington
1145  Rebecca Osei-Owusu        =  +0.73      273  |   +0.50 1132 |   +0.24 1355 |   -7.93 2103 |  FDU
1146  Kamari Sims               =  +0.73      239  |   +0.78  917 |   -0.05 1651 |   +5.50 1026 |  George Washington
1147  Tessa Grady               =  +0.72      259  |   +1.29  606 |   -0.57 2193 |   +1.11 1394 |  Coastal Carolina
1148  Delainey Miller           =  +0.72      249  |   +1.03  747 |   -0.30 1929 |   +5.30 1038 |  Santa Clara
1149  Kylie Ray                 =  +0.71      398  |   +1.19  666 |   -0.48 2106 |   +1.82 1332 |  San Diego
1150  Marisa Chapman            =  +0.71      273  |   -0.91 2381 |   +1.61  345 |   +4.55 1108 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jazmyne Jackson           =  +0.71      294  |   +1.43  535 |   -0.72 2316 |   +0.18 1478 |  Louisiana
1152  Sofia Alonso              =  +0.71      346  |   +2.33  231 |   -1.62 2915 |   +4.95 1069 |  California Baptist
1153  Morgan Trigueiro          =  +0.71      158  |   +0.24 1348 |   +0.47 1117 |   +3.19 1232 |  Southern Utah
1154  Nile Muguira Orbe         =  +0.71      130  |   -0.10 1633 |   +0.80  804 |   -1.81 1623 |  Western Mich.
1155  Samara Morrow             =  +0.70      161  |   +1.36  581 |   -0.65 2260 |  +13.15  578 |  Abilene Christian
1156  Jeriyah Baines            =  +0.70       94  |   +0.36 1238 |   +0.33 1245 |   -3.05 1717 |  East Texas A&M
1157  Olivia Ostoni             =  +0.69      188  |   -0.11 1641 |   +0.80  806 |   -2.88 1709 |  La Salle
1158  Reese Zemitis             =  +0.69      290  |   +0.87  842 |   -0.18 1776 |   +1.00 1402 |  Bucknell
1159  Indiah Hutchinson         =  +0.68      103  |   +0.60 1038 |   +0.08 1532 |   +0.84 1415 |  Howard
1160  Naya Ojukwu               =  +0.67      145  |   +0.52 1113 |   +0.16 1436 |  +15.06  518 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Emmah McAmis              =  +0.67      280  |   +1.24  637 |   -0.56 2180 |   +2.41 1288 |  ETSU
1162  Mariyah Noel              =  +0.67      200  |   -1.30 2669 |   +1.97  217 |   +4.91 1071 |  Kansas
1163  Aryelle Stevens           =  +0.67      197  |   +0.89  825 |   -0.22 1816 |  -10.44 2288 |  Georgia St.
1164  Amiyah Buchanan           =  +0.67      185  |   +1.09  716 |   -0.42 2048 |   -8.27 2141 |  Southern Ind.
1165  Ava Sawi                  =  +0.67      194  |   -0.24 1768 |   +0.91  723 |  +10.44  703 |  Furman
1166  Asha Nightingale          =  +0.67      149  |   +0.20 1385 |   +0.47 1116 |   +6.25  970 |  Davidson
1167  Emma Leon                 =  +0.67      129  |   +0.96  787 |   -0.29 1910 |   -2.13 1648 |  Liberty
1168  Ivy Brown                 =  +0.67      243  |   -0.37 1909 |   +1.04  631 |  +12.29  615 |  Fresno St.
1169  Joanie Quinn              =  +0.67      266  |   +0.27 1315 |   +0.39 1188 |   -5.84 1941 |  La Salle
1170  Aicha Bah                 =  +0.67      250  |   +0.31 1280 |   +0.35 1226 |   -2.47 1677 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Laia Crespin Pastor       =  +0.66      330  |   +0.89  822 |   -0.23 1837 |   +5.09 1054 |  VCU
1172  CJ Latta                  =  +0.66      198  |   +0.87  841 |   -0.21 1808 |   +1.81 1333 |  Boise St.
1173  Milana Nenadic            =  +0.65      108  |   +1.27  618 |   -0.62 2240 |   +0.72 1428 |  Seattle U
1174  Nevaeh Caffey             =  +0.65      427  |   +1.93  350 |   -1.27 2735 |   +6.41  960 |  Missouri
1175  Shakira Gresham           =  +0.65      175  |   -0.12 1650 |   +0.77  829 |   -5.90 1946 |  Longwood
1176  Maria Konstantinidou      =  +0.65      107  |   +0.16 1408 |   +0.49 1088 |   +4.31 1128 |  San Diego St.
1177  Hilary Behrens            =  +0.65      110  |   +1.64  443 |   -0.99 2552 |   +0.06 1491 |  South Dakota St.
1178  Greta Ramon               =  +0.65      143  |   -0.41 1947 |   +1.06  618 |   -2.37 1670 |  North Ala.
1179  Kirston Verhulst          =  +0.65      290  |   +0.28 1304 |   +0.37 1214 |   +0.33 1471 |  Middle Tenn.
1180  Nevaeh Parrish            =  +0.65      127  |   +0.92  804 |   -0.27 1888 |   +5.33 1036 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jordin Richardson         =  +0.65      148  |   -0.29 1822 |   +0.93  706 |   -4.01 1803 |  Radford
1182  Emmie Streams-Stevens     =  +0.65      228  |   +0.59 1051 |   +0.06 1557 |   -6.64 2006 |  Maine
1183  Avery Sussex              =  +0.65      326  |   +0.59 1043 |   +0.05 1560 |   +1.23 1382 |  UC Davis
1184  Kenley McCarn             =  +0.64      337  |   +0.58 1061 |   +0.06 1554 |   -6.22 1969 |  Belmont
1185  Amiyah Reynolds           =  +0.64      148  |   +0.38 1226 |   +0.26 1316 |   +1.26 1378 |  UT Arlington
1186  Ava Miles                 =  +0.64      141  |   +0.72  953 |   -0.08 1676 |  +25.36  216 |  Nebraska
1187  Jayla Constant            =  +0.64      288  |   +0.19 1388 |   +0.44 1139 |   -2.40 1673 |  UNLV
1188  Lyriq Mastin              =  +0.64      193  |   -0.24 1766 |   +0.88  748 |   -0.44 1527 |  Tennessee Tech
1189  Vivien Nejašmić           =  +0.64      232  |   -0.80 2299 |   +1.43  426 |   -3.34 1741 |  La Salle
1190  Amiya Moses               =  +0.63      200  |   -0.10 1631 |   +0.73  865 |   -4.73 1855 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Shorna Preston            =  +0.63      115  |   -1.09 2515 |   +1.72  301 |   +5.98  993 |  FIU
1192  Kendall Perry             =  +0.63      119  |   -0.34 1879 |   +0.97  674 |  +12.10  625 |  Georgetown
1193  Melicia Nelson            =  +0.63      169  |   -0.03 1577 |   +0.66  925 |   +0.16 1483 |  Southern Utah
1194  Paige Kohler              =  +0.63      221  |   -0.78 2279 |   +1.41  432 |   +4.84 1080 |  Fairfield
1195  Tamia Watkins             =  +0.62      283  |   +0.37 1232 |   +0.25 1327 |   +0.90 1411 |  Elon
1196  Jocelyn Schiller          =  +0.62      259  |   +0.95  790 |   -0.32 1955 |   -1.08 1567 |  North Dakota St.
1197  Tristan Rickenbacker      =  +0.62      143  |   +0.59 1055 |   +0.04 1573 |   -3.37 1745 |  East Carolina
1198  Sanaa Tripp               =  +0.62      149  |   -0.62 2136 |   +1.24  517 |  +14.03  549 |  St. John's (NY)
1199  Molly Ladwig              =  +0.62      189  |   +0.01 1543 |   +0.61  964 |  +10.37  707 |  Arizona
1200  Olivia O'Meally           =  +0.62      123  |   -0.64 2157 |   +1.25  505 |   +6.49  951 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Veronaye Charlton         =  +0.62      194  |   +0.20 1387 |   +0.42 1163 |   +4.97 1067 |  Austin Peay
1202  Bailey Timmons            =  +0.62      252  |   -0.14 1669 |   +0.75  846 |   +0.45 1457 |  Louisiana
1203  Jim'Miyah Branton         =  +0.61      216  |   -0.34 1878 |   +0.96  692 |   +7.13  902 |  Austin Peay
1204  Chloe Mann                =  +0.61      281  |   +0.19 1389 |   +0.42 1165 |   +3.24 1227 |  Grand Canyon
1205  Sadie Sin                 =  +0.61      247  |   +1.29  608 |   -0.68 2283 |   +5.68 1012 |  UC San Diego
1206  Gia Vukona                =  +0.61      107  |   -0.22 1747 |   +0.82  785 |   +3.44 1208 |  Idaho St.
1207  Jada Hunter               =  +0.61      244  |   -1.25 2643 |   +1.86  264 |  +10.63  692 |  Fresno St.
1208  Sienna Wolfe              =  +0.60      168  |   +1.30  603 |   -0.69 2296 |   -5.25 1892 |  Wofford
1209  Reagan Hurst              =  +0.60      188  |   +1.20  662 |   -0.60 2216 |   +1.32 1372 |  Massachusetts
1210  Macey Fegan               =  +0.60      295  |   +0.96  781 |   -0.36 1990 |   -7.22 2044 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Lizzy Gruber              =  +0.60      297  |   +0.96  786 |   -0.36 1988 |   -4.05 1807 |  Maine
1212  Jaeda Murphy              =  +0.60      318  |   -0.09 1626 |   +0.69  903 |   -3.42 1749 |  Milwaukee
1213  Breauna Ware              =  +0.60      300  |   -0.09 1624 |   +0.68  906 |   +4.57 1106 |  Wake Forest
1214  Caroline Dotsey           =  +0.59      245  |   +0.89  828 |   -0.29 1919 |   -0.94 1559 |  Massachusetts
1215  Kimmie Hicks              =  +0.59      162  |   +0.47 1148 |   +0.12 1485 |  +10.46  702 |  UNCW
1216  Dominique Nesland         =  +0.59      227  |   +1.44  528 |   -0.85 2435 |   -5.28 1895 |  Montana
1217  Tyonna Bailey             =  +0.59      361  |   +0.65 1004 |   -0.06 1659 |   +4.63 1100 |  Saint Louis
1218  Vienna Murray             =  +0.59      102  |   +0.70  967 |   -0.11 1704 |  +24.72  239 |  Oklahoma
1219  Keiara Gregory            =  +0.59      112  |   -0.61 2129 |   +1.19  544 |   +3.78 1179 |  Bethune-Cookman
1220  Journee Harris            =  +0.58       88  |   +0.32 1273 |   +0.26 1314 |   -3.36 1744 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Aiyanna Perkins           =  +0.58      254  |   -0.38 1915 |   +0.96  686 |   -0.71 1538 |  Massachusetts
1222  Jamila Ray                =  +0.58      117  |   +0.66  997 |   -0.08 1674 |   +0.64 1438 |  Western Ky.
1223  Cherie Spencer            =  +0.58      257  |   +0.28 1311 |   +0.30 1275 |   +2.14 1309 |  North Texas
1224  Allie Daniels             =  +0.58      213  |   +1.56  480 |   -0.98 2544 |   -9.56 2235 |  Wright St.
1225  Claudia Acin              =  +0.57      133  |   +1.89  362 |   -1.32 2761 |   -3.02 1713 |  Liberty
1226  Kayla Cleaveland          =  +0.57      349  |   +0.07 1479 |   +0.50 1082 |   +3.03 1242 |  Ga. Southern
1227  Rayna Williams            =  +0.57      174  |   -1.36 2702 |   +1.94  230 |   -7.86 2101 |  A&M-Corpus Christi
1228  Dayana Mendes             =  +0.57      156  |   +0.59 1040 |   -0.03 1633 |  +19.69  381 |  Miami (FL)
1229  Aniya' Foy                =  +0.56       91  |   +0.52 1111 |   +0.04 1566 |  +16.91  458 |  Colorado
1230  Ariadna Termis            =  +0.56      278  |   +0.07 1481 |   +0.49 1090 |   +2.13 1311 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Sophia Askew-Goncalves    =  +0.56      115  |   +0.65 1006 |   -0.09 1685 |  -11.00 2327 |  Grambling
1232  Aniyah Ruddock            =  +0.56      223  |   +0.78  912 |   -0.22 1821 |   +1.78 1336 |  Arkansas St.
1233  Rose Simpson              =  +0.56      185  |   +0.72  951 |   -0.16 1751 |   +0.19 1476 |  UNC Greensboro
1234  Bella Pucci               =  +0.56      424  |   +0.05 1495 |   +0.50 1079 |   -0.94 1558 |  Binghamton
1235  PATIENCE JOHN             =  +0.56      113  |   +0.38 1224 |   +0.17 1424 |  -11.17 2342 |  UMES
1236  Cyriah Griffin            =  +0.55      236  |   -0.63 2154 |   +1.19  547 |   +6.26  969 |  VCU
1237  Ma'Riya Vincent           =  +0.55      314  |   +0.41 1198 |   +0.14 1452 |   +1.91 1323 |  Wichita St.
1238  Imani Daniel              =  +0.55      298  |   +0.43 1183 |   +0.12 1483 |   +0.12 1487 |  Louisiana
1239  Naylee Cortes             =  +0.55      173  |   +0.06 1490 |   +0.49 1094 |   +8.90  791 |  UNCW
1240  Peris Smith               =  +0.55      153  |   -0.07 1605 |   +0.62  961 |   -6.87 2022 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Taliah Cornish            =  +0.55       87  |   +0.31 1284 |   +0.24 1351 |   +3.15 1234 |  Charlotte
1242  Pien Steenbergen          =  +0.54      182  |   -0.16 1695 |   +0.71  887 |   +6.24  971 |  Texas A&M
1243  Aili Tanke                =  +0.54      323  |   -0.33 1860 |   +0.87  751 |   -6.25 1972 |  Nevada
1244  Emmy Stout                =  +0.54      224  |   -0.36 1890 |   +0.90  731 |   -4.38 1828 |  Liberty
1245  Theresa Biladi            =  +0.54      269  |   +0.62 1022 |   -0.08 1682 |   -7.28 2047 |  FDU
1246  Amourie Porter            =  +0.54      285  |   +0.58 1056 |   -0.05 1647 |   +8.98  786 |  South Fla.
1247  Kaitlyn Duhon             =  +0.54      245  |   +0.60 1032 |   -0.07 1664 |   +7.39  888 |  Auburn
1248  Brooke Nichelson          =  +0.53      140  |   -0.03 1581 |   +0.57 1010 |   +4.53 1109 |  Eastern Ky.
1249  Karina Gordon             =  +0.53      217  |   +0.70  966 |   -0.17 1758 |   -0.77 1541 |  FGCU
1250  Reagan Wilson             =  +0.53      171  |   +0.70  970 |   -0.16 1750 |   +2.77 1267 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Lia Anderson              =  +0.53      142  |   +0.23 1360 |   +0.30 1277 |   +5.52 1025 |  Ga. Southern
1252  Kameryn Dorsey            =  +0.53      253  |   -0.26 1790 |   +0.79  815 |   +0.60 1440 |  Binghamton
1253  Ande'a Cherisier          =  +0.52       92  |   +0.26 1325 |   +0.26 1317 |  +21.48  328 |  Pittsburgh
1254  Sydney Huber              =  +0.52      278  |   +2.23  256 |   -1.71 2940 |   +9.56  754 |  Murray St.
1255  Yana Karamfilova          =  +0.52      167  |   +0.29 1295 |   +0.23 1365 |   -5.22 1886 |  Pacific
1256  Erica Carr                =  +0.52      204  |   +0.42 1191 |   +0.10 1509 |  -11.82 2377 |  Northwestern St.
1257  Julia Corsentino          =  +0.52      196  |   +0.96  785 |   -0.44 2071 |   -1.43 1590 |  Marist
1258  Sumayah Sugapong          =  +0.52      323  |   +0.52 1114 |   +0.00 1608 |   +6.37  962 |  Arizona
1259  Addisen Mastriano         =  +0.52       97  |   +0.20 1382 |   +0.31 1265 |   -2.75 1697 |  Detroit Mercy
1260  Ariella Henigan           =  +0.52      342  |   -0.43 1961 |   +0.94  704 |   -1.87 1632 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Dorja Zaja                =  +0.52      125  |   -0.16 1698 |   +0.68  908 |  +11.46  648 |  Wisconsin
1262  Vivian Onugha             =  +0.51      198  |   +0.03 1517 |   +0.48 1102 |   -3.90 1795 |  Fla. Atlantic
1263  Haeli Tart                =  +0.51      126  |   -0.51 2050 |   +1.03  644 |   +6.65  936 |  Southern Ill.
1264  Hillary Dawson            =  +0.51      171  |   -0.01 1562 |   +0.52 1053 |  +13.04  581 |  Louisiana Tech
1265  Mackenzie Chatfield       =  +0.51      392  |   +0.50 1129 |   +0.01 1597 |   -3.67 1769 |  Washington St.
1266  Aurora Almón              =  +0.51       96  |   -0.35 1887 |   +0.86  760 |   +9.85  736 |  Florida
1267  Caitie Gingras            =  +0.51      105  |   +1.05  731 |   -0.54 2164 |   +1.51 1357 |  Eastern Wash.
1268  Kyndall Hunter            =  +0.51      378  |   +0.90  818 |   -0.39 2024 |   +8.68  803 |  Purdue
1269  Destiny Thomas            =  +0.50      238  |   +0.72  950 |   -0.22 1818 |   +2.33 1291 |  Memphis
1270  Alexandra Eschmeyer       =  +0.50      329  |   +0.10 1464 |   +0.41 1176 |   -4.38 1829 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Mahli Abdouch             =  +0.50      261  |   +0.73  948 |   -0.23 1833 |   -3.07 1721 |  South Dakota St.
1272  Dora Kastl                =  +0.50      196  |   +0.85  863 |   -0.35 1977 |   +4.88 1073 |  Yale
1273  Jadyn Atchison            =  +0.50      221  |   +1.36  576 |   -0.86 2438 |   -2.36 1667 |  App State
1274  Mia Bergstrom             =  +0.50      320  |   +0.32 1272 |   +0.18 1420 |   +4.14 1147 |  Saint Louis
1275  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  772 |   -0.48 2105 |   -4.15 1818 |  American
1276  Zoe Stewart               =  +0.49      413  |   +0.30 1287 |   +0.20 1396 |   -1.08 1568 |  Howard
1277  Akeelah Lafleur           =  +0.49       92  |   -0.26 1785 |   +0.75  849 |   +0.74 1425 |  Towson
1278  Shakara McCline           =  +0.49      224  |   -0.26 1789 |   +0.75  853 |   +7.25  897 |  Southern Ill.
1279  Tierney Kelsey            =  +0.49      282  |   +1.41  544 |   -0.93 2493 |   +1.83 1331 |  Memphis
1280  Madisyn Jordan            =  +0.48      123  |   -0.30 1831 |   +0.78  822 |   +7.12  904 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Summer Bostock            =  +0.48       89  |   -0.14 1674 |   +0.63  954 |   +2.29 1293 |  Northeastern
1282  Amit Arieli               =  +0.48      185  |   +0.79  903 |   -0.31 1930 |   -8.22 2135 |  Campbell
1283  Delaney White             =  +0.48      195  |   -0.66 2181 |   +1.14  571 |   +4.61 1103 |  UC Irvine
1284  Grace Hintz               =  +0.48      258  |   +1.39  562 |   -0.91 2474 |   +0.17 1482 |  Weber St.
1285  Kayla Mount               =  +0.48      206  |   +1.32  598 |   -0.84 2427 |   +4.05 1159 |  Western Caro.
1286  Layla-J Cameron           =  +0.47      124  |   +0.32 1276 |   +0.16 1434 |   -4.11 1813 |  Central Ark.
1287  Morgan Maldonado          =  +0.47      260  |   +1.03  745 |   -0.56 2174 |   +2.62 1276 |  Boise St.
1288  Eleonora Villa            =  +0.47      301  |   -0.12 1652 |   +0.59  986 |   -4.43 1832 |  Washington St.
1289  Gracyn Lovette            =  +0.47      343  |   +0.35 1250 |   +0.12 1489 |   -4.62 1846 |  Lehigh
1290  Cortney Howell            =  +0.46      150  |   -0.17 1701 |   +0.63  947 |   +0.17 1479 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Kennedy Holman            =  +0.46      117  |   -0.96 2422 |   +1.42  431 |  +11.63  639 |  Oregon
1292  Jayci Rath                =  +0.46      196  |   -0.24 1770 |   +0.70  896 |   +3.30 1219 |  St. Thomas (MN)
1293  Danni Scully              =  +0.46      124  |   +0.85  865 |   -0.39 2017 |   +1.90 1324 |  Ohio
1294  Angela Carroll            =  +0.46      217  |   +0.56 1073 |   -0.10 1698 |   +1.16 1390 |  Arkansas St.
1295  Krystal Arnason           =  +0.46      217  |   -0.14 1675 |   +0.60  979 |   +2.91 1253 |  Idaho St.
1296  Stanislava Kabernick      =  +0.46       90  |   +0.30 1288 |   +0.16 1433 |   +3.80 1177 |  Middle Tenn.
1297  Raina McGowens            =  +0.45      318  |   -0.02 1570 |   +0.48 1107 |   +8.88  792 |  Furman
1298  Chikae Desdunes           =  +0.45      172  |   -0.82 2321 |   +1.28  492 |  +14.16  545 |  Rutgers
1299  Janae Kent                =  +0.45      313  |   +0.63 1018 |   -0.18 1769 |   +5.06 1062 |  Texas A&M
1300  Mallory Miller            =  +0.45       90  |   +0.21 1378 |   +0.24 1345 |   +9.32  766 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Vera Söderblom            =  +0.45      172  |   +0.04 1511 |   +0.41 1171 |   +1.30 1376 |  USC Upstate
1302  Abby Krzewinski           =  +0.44      114  |   -0.62 2146 |   +1.07  616 |   -0.81 1547 |  North Dakota St.
1303  Abby Tuttle               =  +0.44      262  |   +0.58 1062 |   -0.14 1726 |  -13.76 2484 |  UNI
1304  Addy Horsley              =  +0.44      146  |   +0.56 1074 |   -0.12 1710 |   -2.18 1652 |  Utah St.
1305  Juliana Rodger            =  +0.44      199  |   +1.28  615 |   -0.84 2425 |   -2.81 1703 |  Morehead St.
1306  Isabella Wesley           =  +0.44      266  |   +0.54 1096 |   -0.10 1699 |   -0.90 1556 |  Brown
1307  Miyah Verse               =  +0.44      321  |   -0.08 1616 |   +0.51 1072 |   +5.83 1003 |  Texas A&M
1308  Luisa Vydrova             =  +0.43      275  |   -0.58 2108 |   +1.02  649 |   +3.98 1165 |  Yale
1309  Khloe Ford                =  +0.43      295  |   +1.22  647 |   -0.79 2374 |   +5.68 1011 |  Missouri
1310  Kayla Jones               =  +0.43      287  |   +0.39 1211 |   +0.03 1574 |   +6.29  966 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Mary-Kate Tshibuabua      =  +0.43      262  |   +0.70  971 |   -0.27 1887 |   +4.13 1149 |  George Mason
1312  Layla Hays                =  +0.43       96  |   -0.51 2046 |   +0.94  705 |  +20.38  364 |  Iowa
1313  Diamond Watters           =  +0.42      134  |   +0.78  910 |   -0.36 1989 |   -0.66 1536 |  Towson
1314  Nataliyah Gray            =  +0.42      179  |   -0.39 1935 |   +0.82  794 |  +14.94  519 |  Tulane
1315  Mya Kone                  =  +0.42      333  |   -1.14 2554 |   +1.56  367 |   +0.50 1451 |  Middle Tenn.
1316  Xiao Zhang                =  +0.42      173  |   +0.17 1404 |   +0.25 1331 |  +13.40  567 |  Iowa St.
1317  Marta Forsline            =  +0.41      276  |   +0.45 1165 |   -0.04 1638 |   +0.62 1439 |  UC Davis
1318  Dakota Nap                =  +0.41      209  |   -0.35 1886 |   +0.76  839 |   +0.97 1404 |  Weber St.
1319  Kaemyn Bekemeier          =  +0.41      326  |   -0.71 2230 |   +1.12  577 |   +3.45 1207 |  Missouri St.
1320  Anna Wypych               =  +0.41      127  |   +0.30 1290 |   +0.12 1492 |  +19.41  390 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Camryn Collins            =  +0.41      250  |   +0.55 1084 |   -0.14 1730 |   +0.48 1456 |  Northeastern
1322  Ada Toribio               =  +0.41      381  |   +0.36 1239 |   +0.04 1567 |   +6.58  942 |  VCU
1323  Jordyn DeVaughn           =  +0.41      302  |   +0.55 1087 |   -0.14 1733 |   +2.81 1264 |  Air Force
1324  Timberlynn Yeast          =  +0.41      103  |   +0.72  954 |   -0.31 1940 |   +2.31 1292 |  Robert Morris
1325  Ava Persichetti           =  +0.40      351  |   +1.24  634 |   -0.84 2424 |  +10.61  694 |  Richmond
1326  Sara Schmerbach           =  +0.40      148  |   +0.83  875 |   -0.42 2057 |   +3.52 1202 |  Santa Clara
1327  Ilse de Vries             =  +0.40      156  |   +0.16 1412 |   +0.24 1346 |   -1.68 1617 |  Stanford
1328  KK Brodie                 =  +0.40      228  |   -0.20 1737 |   +0.60  980 |   -6.67 2009 |  Belmont
1329  Amya Moody                =  +0.39       99  |   +0.27 1319 |   +0.12 1477 |   -1.64 1615 |  CSUN
1330  Ofir Parpara              =  +0.39       95  |   +0.24 1343 |   +0.15 1443 |   -3.33 1740 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Aubrey Hishaw             =  +0.39      192  |   -0.33 1870 |   +0.72  874 |  -10.67 2307 |  Oral Roberts
1332  Ariana Meriedy            =  +0.39      157  |   +0.21 1375 |   +0.18 1418 |   +1.78 1337 |  Temple
1333  Nevaeh Lucious            =  +0.38      176  |   -0.52 2053 |   +0.90  728 |   +4.37 1125 |  Missouri St.
1334  Marina Radocaj            =  +0.38      136  |   -0.52 2054 |   +0.90  727 |   -6.03 1956 |  Pacific
1335  Elisha Dykstra            =  +0.38      105  |   -0.39 1932 |   +0.78  825 |   -3.81 1786 |  Lindenwood
1336  Anna Kunzwiler            =  +0.38      203  |   -0.13 1661 |   +0.51 1067 |   +0.67 1436 |  Bucknell
1337  Stella Mavuanga           =  +0.38      157  |   +0.41 1197 |   -0.03 1632 |   +3.85 1174 |  Xavier
1338  Diann Jackson             =  +0.38      198  |   +0.51 1125 |   -0.13 1721 |   -5.70 1931 |  Buffalo
1339  Jahda Denis               =  +0.38      384  |   +1.81  387 |   -1.44 2824 |   +3.95 1166 |  Saint Louis
1340  Shamira Morton            =  +0.37      162  |   +1.18  671 |   -0.81 2396 |   -1.54 1604 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Jaeda Wilson              =  +0.37      208  |   +0.29 1296 |   +0.08 1531 |   +3.49 1204 |  George Washington
1342  Magda Freire              =  +0.37      141  |   +0.47 1147 |   -0.10 1696 |   +4.47 1116 |  Dartmouth
1343  Tristen Taylor            =  +0.37      288  |   +0.42 1189 |   -0.05 1649 |   +2.95 1249 |  Temple
1344  Teagan Mallegni           =  +0.37      280  |   +0.37 1236 |   +0.00 1607 |  +11.28  653 |  Wisconsin
1345  Fanta Kone                =  +0.37      198  |   -0.47 2011 |   +0.85  768 |   -2.75 1698 |  Sam Houston
1346  SaBreya Monsanto          =  +0.37      145  |   -1.13 2551 |   +1.50  388 |   -0.05 1503 |  ETSU
1347  Abbey Vallance            =  +0.37      178  |   -1.53 2806 |   +1.90  240 |   +1.04 1399 |  St. Thomas (MN)
1348  Anisa Akinola             =  +0.37      216  |   -1.19 2592 |   +1.55  370 |   -3.23 1735 |  Queens (NC)
1349  Lydia Ledford             =  +0.37      199  |   -0.87 2363 |   +1.24  512 |   +8.08  838 |  Chattanooga
1350  Chauncey Andersen         =  +0.37      180  |   -0.07 1611 |   +0.44 1145 |   +7.67  865 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Simone Pelish             =  +0.37      216  |   +0.97  775 |   -0.61 2225 |   +0.36 1465 |  Villanova
1352  Anjanae Richardson        =  +0.36      292  |   +0.87  839 |   -0.51 2134 |   +1.12 1392 |  Memphis
1353  Jacklynn Hosier           =  +0.36      293  |   +1.32  595 |   -0.96 2518 |   +1.78 1339 |  Vermont
1354  Esther Rodellar           =  +0.36      166  |   +0.18 1391 |   +0.18 1417 |   -3.71 1776 |  Sam Houston
1355  Eva Levingston            =  +0.36      188  |   +0.65 1000 |   -0.29 1917 |   -3.61 1766 |  Robert Morris
1356  Quinn Boettinger          =  +0.36      192  |   +0.08 1475 |   +0.28 1302 |   -3.55 1760 |  Navy
1357  D'Myjah Bolds             =  +0.36      330  |   +1.87  371 |   -1.51 2864 |   +4.25 1138 |  Saint Louis
1358  Kaylah Thornton           =  +0.36      205  |   -0.25 1779 |   +0.61  972 |   -9.67 2242 |  Akron
1359  Lev Feiman                =  +0.36      230  |   -0.31 1845 |   +0.67  920 |   +4.76 1088 |  UC San Diego
1360  Caroline Lyles            =  +0.35      256  |   -0.45 1991 |   +0.80  805 |   -4.56 1842 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Olivia Olson              =  +0.35      301  |   +0.17 1401 |   +0.18 1410 |   +2.15 1308 |  Marshall
1362  Ella Wigal                =  +0.35      162  |   -1.17 2580 |   +1.52  382 |   -5.20 1881 |  Winthrop
1363  Kayleigh Heckel           =  +0.35      100  |   -0.30 1837 |   +0.65  933 |   +0.80 1419 |  UConn
1364  Grace Sundback            =  +0.35      165  |   -0.21 1745 |   +0.56 1019 |   +4.41 1121 |  Siena
1365  Teagan Erickson           =  +0.35      112  |   +0.71  960 |   -0.37 2000 |   -1.46 1593 |  Montana St.
1366  Sahnya Jah                =  +0.34      193  |   -0.25 1776 |   +0.59  985 |   +4.42 1119 |  Cincinnati
1367  Alexis Leyva              =  +0.34      320  |   -0.70 2220 |   +1.04  632 |   -0.02 1498 |  Wichita St.
1368  Ashlynn Brooke            =  +0.34      242  |   +0.26 1324 |   +0.08 1534 |   -3.08 1722 |  NIU
1369  Brooke Suttle             =  +0.34      311  |   +0.51 1118 |   -0.17 1756 |   +4.49 1113 |  Penn
1370  Katie Diao                =  +0.34      140  |   +0.67  987 |   -0.33 1962 |   +4.48 1115 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Izzy Adams                =  +0.33      286  |   +0.22 1366 |   +0.11 1495 |   +7.47  881 |  Bryant
1372  Claudia Clement Marsan    =  +0.33      100  |   +0.58 1059 |   -0.25 1857 |   +0.35 1467 |  Marist
1373  Ava Zediker               =  +0.33      335  |   +0.78  909 |   -0.45 2078 |   +1.46 1360 |  Creighton
1374  Sarah Miller              =  +0.33      186  |   -0.76 2267 |   +1.09  606 |   +3.67 1190 |  UC Irvine
1375  Brynna Pukis              =  +0.33      188  |   -1.06 2496 |   +1.38  443 |   +9.50  759 |  Idaho
1376  Justice Tramble           =  +0.33      212  |   +1.12  696 |   -0.80 2384 |   +1.20 1386 |  Northeastern
1377  Reagan Bender             =  +0.33      113  |   +0.17 1405 |   +0.16 1432 |  +18.96  403 |  Louisville
1378  Ava Raymond               =  +0.33      212  |   +0.17 1398 |   +0.16 1438 |   +2.80 1265 |  UT Arlington
1379  Kearra Jones              =  +0.33      204  |   -0.05 1595 |   +0.38 1200 |   -0.10 1506 |  Howard
1380  Luna Ueda                 =  +0.33      315  |   -0.28 1807 |   +0.60  977 |   +1.33 1371 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Emerie Bohanon            =  +0.32      122  |   +0.54 1095 |   -0.22 1819 |   +0.17 1481 |  Central Ark.
1382  Talia Maxwell             =  +0.32      205  |   +1.23  641 |   -0.91 2475 |   -0.97 1560 |  Cal St. Fullerton
1383  Carmaya Bowman            =  +0.32      137  |   -0.05 1596 |   +0.38 1201 |   -4.46 1837 |  Mercyhurst
1384  Camryn O'Neil             =  +0.32      178  |   +0.09 1468 |   +0.23 1362 |   -8.67 2173 |  Jackson St.
1385  Chinenye Odenigbo         =  +0.32      200  |   +0.24 1349 |   +0.08 1533 |   -0.09 1505 |  Massachusetts
1386  Emma Zuccon               =  +0.32      160  |   +0.85  864 |   -0.53 2149 |   -0.90 1555 |  UAlbany
1387  Ashley Chea               =  +0.32      382  |   +1.73  410 |   -1.41 2806 |   +4.50 1111 |  Princeton
1388  Heidur Karlsdottir        =  +0.32      162  |   +0.64 1011 |   -0.32 1950 |  +13.53  564 |  Colorado St.
1389  Hailee Swain              =  +0.32      396  |   +0.40 1204 |   -0.08 1683 |   -3.60 1765 |  Stanford
1390  Reagan Jackson            =  +0.32      211  |   -0.26 1793 |   +0.58  997 |   +6.53  947 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Tanyuel Welch             =  +0.31      274  |   +1.23  640 |   -0.92 2485 |   +5.82 1004 |  Missouri
1392  Antonicia Moultrie        =  +0.31      165  |   -0.18 1709 |   +0.49 1087 |   -3.11 1724 |  Ohio
1393  Abigail Casper            =  +0.31      163  |   +0.03 1525 |   +0.28 1293 |   -3.21 1733 |  Holy Cross
1394  Alanna Benoit             =  +0.31      159  |   -0.33 1862 |   +0.63  942 |   -5.88 1943 |  Quinnipiac
1395  Maria Burliga             =  +0.30      253  |   -0.56 2082 |   +0.86  756 |   +7.36  890 |  San Francisco
1396  Makayla Jackson           =  +0.30      387  |   -0.65 2176 |   +0.96  690 |   -1.59 1609 |  Detroit Mercy
1397  Kylie Diaz                =  +0.30      184  |   -0.25 1781 |   +0.55 1034 |   +2.42 1287 |  UMass Lowell
1398  Aolani Woldai             =  +0.30      235  |   -0.93 2396 |   +1.23  526 |   +2.88 1259 |  UTEP
1399  Hilary Fuller             =  +0.29      122  |   -0.76 2263 |   +1.05  624 |   +9.92  734 |  Oregon
1400  Giana Hoddinott           =  +0.29      152  |   -0.39 1931 |   +0.68  905 |   -1.23 1576 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Mia James                 =  +0.29      232  |   -0.06 1599 |   +0.35 1231 |   -3.98 1800 |  Col. of Charleston
1402  Avery Mier                =  +0.29      108  |   -0.69 2208 |   +0.98  673 |   -2.50 1680 |  Central Ark.
1403  AVERY.HURST               =  +0.29      278  |   +0.61 1029 |   -0.32 1951 |  -11.94 2386 |  Kansas City
1404  Grace Booth               =  +0.29      273  |   +0.79  900 |   -0.51 2130 |   +0.80 1417 |  USC Upstate
1405  Ines Zounia               =  +0.29      123  |   +0.64 1007 |   -0.36 1985 |   +3.24 1226 |  Grand Canyon
1406  Alexandra Cummins         =  +0.29      222  |   +0.74  941 |   -0.45 2081 |   +3.25 1225 |  UC San Diego
1407  Karissa Antoine           =  +0.28      209  |   +0.40 1202 |   -0.12 1713 |   +3.68 1187 |  Siena
1408  Taylah Murtagh            =  +0.28      225  |   -0.49 2027 |   +0.77  836 |   -2.37 1668 |  Manhattan
1409  Komari Booker             =  +0.28       96  |   +0.77  919 |   -0.50 2121 |   +0.70 1431 |  NIU
1410  Hanna Medina Kajevic      =  +0.28      134  |   -1.36 2700 |   +1.64  332 |   +3.67 1189 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Jing Xuan Zheng           =  +0.28      342  |   -0.48 2022 |   +0.76  842 |   -8.30 2144 |  Tennessee St.
1412  Emma Haan                 =  +0.28      310  |   +1.36  578 |   -1.08 2619 |   +1.03 1400 |  Vermont
1413  Jaidyn Gunter             =  +0.28      138  |   -0.43 1964 |   +0.70  892 |   +7.08  905 |  Cincinnati
1414  Keira Scott               =  +0.28      190  |   -0.37 1910 |   +0.65  932 |  +12.01  629 |  Syracuse
1415  Emma Blair                =  +0.27      172  |   -0.14 1672 |   +0.42 1168 |   +0.32 1472 |  USC Upstate
1416  Nayli Padilla             =  +0.27      260  |   +0.02 1530 |   +0.25 1337 |   +2.26 1295 |  San Diego St.
1417  NaTallia Urlacher         =  +0.27      227  |   -0.53 2059 |   +0.80  807 |   -9.09 2203 |  Saint Mary's (CA)
1418  Carrington Jones          =  +0.27      291  |   +0.44 1174 |   -0.17 1763 |  -14.97 2553 |  Southeast Mo. St.
1419  Liv Collins               =  +0.27       96  |   +0.23 1356 |   +0.03 1575 |   -8.68 2174 |  Portland St.
1420  Zoe Shaw                  =  +0.27      107  |   +0.51 1121 |   -0.24 1852 |  +11.50  644 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Crislyn Rose              =  +0.27      390  |   +1.15  681 |   -0.89 2464 |   -0.72 1539 |  Arkansas St.
1422  Zhen Craft                =  +0.27      142  |   +0.08 1476 |   +0.19 1402 |  +21.45  330 |  Tennessee
1423  Savannah Stricker         =  +0.27      133  |   +0.09 1472 |   +0.18 1419 |   -3.02 1715 |  New Mexico
1424  Olivia Kulyk              =  +0.26      220  |   -0.81 2312 |   +1.07  612 |   +3.95 1168 |  Fordham
1425  Dionne Madjo              =  +0.26      211  |   +0.25 1333 |   +0.01 1598 |   +4.72 1090 |  San Diego St.
1426  Taia McMechan             =  +0.25      176  |   +0.48 1141 |   -0.23 1828 |   -3.15 1728 |  Sacred Heart
1427  Taelar Felton             =  +0.25      141  |   +0.04 1506 |   +0.21 1381 |  -24.35 2937 |  Southern U.
1428  Jayla Hearp               =  +0.25      263  |   +0.58 1058 |   -0.33 1963 |   -2.71 1696 |  East Carolina
1429  Mackenzie Shivers         =  +0.25      106  |   +0.10 1465 |   +0.16 1437 |   +7.69  864 |  Oregon St.
1430  Stella Szabo              =  +0.25      232  |   +1.46  520 |   -1.20 2702 |   -7.31 2054 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Erica King                =  +0.25      235  |   +0.22 1365 |   +0.03 1580 |   -2.54 1682 |  Youngstown St.
1432  Joy Madison-Key           =  +0.25      266  |   -0.20 1739 |   +0.45 1134 |  +10.01  727 |  Louisiana Tech
1433  Bailey Flavell            =  +0.25      305  |   +0.15 1425 |   +0.10 1516 |   -5.35 1900 |  Hawaii
1434  Jorey Buwalda             =  +0.25      158  |   +0.54 1101 |   -0.30 1920 |   +0.52 1450 |  Green Bay
1435  Zaniyah Williams          =  +0.24       97  |   -0.16 1692 |   +0.41 1174 |   +4.38 1122 |  Auburn
1436  Beautiful Waheed          =  +0.24      221  |   -0.67 2194 |   +0.92  720 |   +8.76  799 |  Arkansas
1437  Maya Kovacic              =  +0.24       88  |   +0.22 1372 |   +0.02 1585 |   +2.62 1275 |  St. Thomas (MN)
1438  Ally Timm                 =  +0.24      393  |   +1.14  688 |   -0.90 2473 |   +3.94 1169 |  DePaul
1439  Ari Woodard               =  +0.24      275  |   +0.68  983 |   -0.44 2067 |   -1.54 1603 |  Seton Hall
1440  Nohealani Stores          =  +0.24      112  |   -0.89 2368 |   +1.12  574 |   +6.67  935 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Carla Viegas              =  +0.24      347  |   +0.67  989 |   -0.43 2064 |   +6.10  980 |  Duquesne
1442  Aurelie Vanderstraeten    =  +0.24      201  |   -0.16 1687 |   +0.39 1186 |   -2.70 1695 |  Bowling Green
1443  Lanaijha Johnson          =  +0.23      165  |   -0.19 1726 |   +0.43 1157 |   -4.73 1853 |  Sam Houston
1444  Mackenzie Wright-Rawls    =  +0.23      258  |   -0.72 2236 |   +0.95  699 |   +5.22 1046 |  NJIT
1445  Maya Linton               =  +0.23      117  |   +0.03 1516 |   +0.20 1395 |   -2.69 1694 |  UTSA
1446  Hannah Linthacum          =  +0.23      208  |   +0.50 1131 |   -0.27 1892 |   +3.71 1185 |  Missouri St.
1447  Taryn Campbell            =  +0.23      275  |   +0.69  974 |   -0.47 2097 |   -8.29 2143 |  Central Conn. St.
1448  Ella Ryan                 =  +0.23      142  |   -0.44 1974 |   +0.67  922 |  +17.69  438 |  Arizona St.
1449  Kamille Brown             =  +0.22      220  |   +1.11  699 |   -0.89 2463 |   -0.18 1510 |  Western Ky.
1450  Avery Waddington          =  +0.22      249  |   +0.37 1237 |   -0.14 1729 |   -7.74 2088 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Alden Yergey              =  +0.22      179  |   +0.59 1046 |   -0.37 1995 |   +6.91  919 |  UMBC
1452  Mia Galbraith             =  +0.22      204  |   +0.46 1156 |   -0.24 1853 |   -3.57 1761 |  Northern Colo.
1453  Nilah Rivera              =  +0.22       90  |   -0.03 1578 |   +0.25 1335 |   -3.91 1797 |  Hampton
1454  Noelle Anthon             =  +0.22       97  |   -0.16 1688 |   +0.38 1202 |  +11.01  672 |  Marquette
1455  Mariah Cross              =  +0.21      200  |   +0.44 1171 |   -0.23 1832 |   +1.20 1385 |  Temple
1456  Kanija Daniel             =  +0.21      247  |   +0.15 1427 |   +0.07 1550 |  +15.70  499 |  Tulane
1457  Jordan Jones              =  +0.21      145  |   -0.41 1946 |   +0.62  956 |   +5.94  998 |  Florida
1458  Natalie Ramsey            =  +0.21      105  |   -0.53 2061 |   +0.75  854 |   +5.15 1050 |  South Dakota
1459  Zoli Khalil               =  +0.21      217  |   -0.08 1614 |   +0.28 1294 |   -3.76 1782 |  Towson
1460  Maggie Cavanaugh          =  +0.21      369  |   -0.30 1839 |   +0.51 1071 |   +4.57 1107 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Evelyn McKnight           =  +0.20      237  |   +0.30 1291 |   -0.09 1690 |   -2.91 1711 |  Youngstown St.
1462  Yanniah Boyd              =  +0.20      379  |   +0.96  780 |   -0.76 2360 |   -1.95 1639 |  Binghamton
1463  Sidney Quinn              =  +0.20       93  |   -0.15 1681 |   +0.35 1227 |   -2.65 1690 |  Navy
1464  Lina Falk                 =  +0.20      302  |   -0.42 1953 |   +0.62  962 |   +2.24 1297 |  Pepperdine
1465  Shelby Bowman             =  +0.19      189  |   +0.01 1537 |   +0.18 1412 |   -2.49 1679 |  Western Ill.
1466  Rayne Wright              =  +0.19      197  |   +1.64  446 |   -1.44 2827 |   +9.13  776 |  Richmond
1467  Jacei Denley              =  +0.19      253  |   -0.38 1923 |   +0.57 1002 |   -3.23 1736 |  Lamar University
1468  Jade Rucker               =  +0.19      165  |   -0.85 2343 |   +1.04  634 |   +7.39  889 |  Austin Peay
1469  Daisia Mitchell           =  +0.19      236  |   -1.44 2747 |   +1.63  337 |   -1.40 1586 |  App State
1470  Olivia Rodrigues          =  +0.19      254  |   -0.27 1805 |   +0.46 1122 |   -4.11 1814 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Isabella Casey            =  +0.19      207  |   +1.13  693 |   -0.94 2503 |   +1.96 1321 |  Bucknell
1472  Brynn Lusby               =  +0.18      119  |   -0.24 1763 |   +0.42 1164 |   -3.99 1802 |  North Ala.
1473  Melissa Odom              =  +0.18      143  |   +0.43 1181 |   -0.25 1863 |  +12.52  600 |  Florida St.
1474  Angeliki Ziaka            =  +0.18      305  |   -0.61 2126 |   +0.78  818 |   +0.29 1473 |  UC Davis
1475  Sienna Dauer              =  +0.18      196  |   -0.64 2163 |   +0.82  790 |   +7.60  870 |  UNCW
1476  Anna Gooden               =  +0.18      262  |   +0.49 1138 |   -0.31 1943 |   +6.42  959 |  Kansas
1477  Brooklyn Hall             =  +0.17      275  |   +0.35 1249 |   -0.17 1766 |   +3.35 1215 |  Marquette
1478  Alisha Murray             =  +0.17      190  |   -0.99 2441 |   +1.16  563 |  -13.96 2496 |  Alabama A&M
1479  Makena Christian          =  +0.17      157  |   +0.29 1300 |   -0.11 1702 |  +18.82  410 |  Minnesota
1480  Saniya Jones              =  +0.17       90  |   +0.34 1258 |   -0.17 1760 |   -0.86 1552 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Gabby Mundy               =  +0.17      148  |   +0.34 1255 |   -0.17 1765 |   -5.40 1904 |  Wofford
1482  Blayke Brackens           =  +0.16      134  |   -0.38 1914 |   +0.54 1041 |   -6.48 1993 |  East Texas A&M
1483  Maggie Taylor             =  +0.16      121  |   -0.16 1685 |   +0.32 1262 |   -5.50 1914 |  Drake
1484  Megan Hollingsworth       =  +0.16      329  |   -0.63 2148 |   +0.79  816 |   +4.20 1141 |  Boston College
1485  Lilli Barnes              =  +0.16      294  |   +0.80  895 |   -0.64 2257 |   -5.16 1878 |  Ball St.
1486  Brynn Smith               =  +0.16      117  |   -0.15 1682 |   +0.31 1267 |   +9.24  773 |  Portland
1487  Pahlyss Hokianga          =  +0.16      150  |   -0.08 1619 |   +0.24 1358 |   +6.68  934 |  Portland
1488  Julia Wilson              =  +0.16      114  |   +1.22  646 |   -1.07 2605 |   +4.58 1105 |  Gonzaga
1489  Whitney Stafford          =  +0.15      287  |   +0.03 1527 |   +0.13 1473 |  -11.30 2348 |  Kent St.
1490  Zeryhia Aokuso            =  +0.15      232  |   +0.51 1117 |   -0.36 1984 |   +2.40 1289 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Emma Lizotte              =  +0.15       90  |   -0.55 2077 |   +0.70  894 |   -1.94 1637 |  Holy Cross
1492  KaMyra Barber             =  +0.15      204  |   -0.26 1794 |   +0.41 1170 |   +0.76 1422 |  North Texas
1493  Paula Tirado              =  +0.15       96  |   +0.01 1539 |   +0.14 1457 |   +8.37  824 |  San Francisco
1494  Myriam Traore             =  +0.15      238  |   -0.46 1993 |   +0.60  976 |   -0.23 1513 |  Robert Morris
1495  Mari Milton               =  +0.14      388  |   +0.04 1502 |   +0.10 1511 |   +0.14 1484 |  Wichita St.
1496  Lily Graves               =  +0.14      141  |   -0.62 2137 |   +0.76  841 |   -9.08 2202 |  Southern Ind.
1497  Apostolia Zormpala        =  +0.14       98  |   +1.09  715 |   -0.95 2510 |   -3.59 1764 |  UTEP
1498  Sydney Bass               =  +0.14      230  |   -0.44 1971 |   +0.58  996 |   -2.63 1689 |  Loyola Maryland
1499  Kiara Croskey             =  +0.14      215  |   -1.15 2563 |   +1.29  487 |   +5.65 1014 |  Austin Peay
1500  Jahzara Green             =  +0.14       93  |   -0.62 2145 |   +0.76  840 |   -5.28 1897 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ruke Ogbevire             =  +0.13      100  |   +0.03 1521 |   +0.10 1506 |   -3.65 1768 |  Sam Houston
1502  Aleah Snead               =  +0.13      233  |   +0.24 1340 |   -0.11 1701 |   -5.20 1882 |  Saint Joseph's
1503  Madison Huhn              =  +0.13      114  |   +0.74  943 |   -0.61 2221 |  -13.64 2478 |  UTRGV
1504  Macie Taylor              =  +0.13      335  |   +0.74  939 |   -0.61 2233 |   -0.07 1504 |  Cleveland St.
1505  Makenzie Luehring         =  +0.13      225  |   +0.73  945 |   -0.61 2223 |   -6.74 2015 |  Oakland
1506  Aliyah Green              =  +0.13      156  |   -0.44 1972 |   +0.56 1012 |   -8.66 2172 |  North Dakota
1507  Ritorya Tamilo            =  +0.12      265  |   -0.15 1677 |   +0.27 1305 |   -6.03 1955 |  Hawaii
1508  Clearia Peterson          =  +0.12      145  |   -0.89 2371 |   +1.02  650 |   +5.98  994 |  Austin Peay
1509  Ema Rychtecka             =  +0.12      175  |   +0.90  819 |   -0.77 2367 |   -2.06 1644 |  Delaware
1510  Sania Richardson          =  +0.12      247  |   -0.99 2443 |   +1.11  591 |   +5.54 1023 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Mary Amoateng             =  +0.12      413  |   -0.13 1660 |   +0.25 1339 |   +3.38 1213 |  George Mason
1512  Cloe Vecina               =  +0.11      314  |   +0.65 1002 |   -0.54 2163 |   +3.67 1188 |  Yale
1513  Filippa Tilliander        =  +0.11       96  |   -1.35 2696 |   +1.46  409 |   +6.60  940 |  Oregon
1514  Aniyah Riddell            =  +0.11      113  |   +0.43 1180 |   -0.32 1956 |   +7.44  883 |  Idaho
1515  Johanna Flores            =  +0.11      182  |   -0.16 1691 |   +0.27 1312 |   -3.43 1751 |  Iona
1516  Ellery Minch              =  +0.10      109  |   +0.27 1320 |   -0.16 1748 |   -1.51 1600 |  Western Ky.
1517  Neso Anisiobi             =  +0.10      205  |   +0.30 1285 |   -0.20 1797 |   -8.97 2195 |  Little Rock
1518  Hannah Robbins            =  +0.10      264  |   -0.04 1590 |   +0.14 1453 |   -0.52 1531 |  Weber St.
1519  Destiny Lewis             =  +0.10      101  |   -0.37 1907 |   +0.47 1114 |  -19.27 2746 |  Grambling
1520  Kennedy Lee               =  +0.10      192  |   -0.58 2105 |   +0.68  912 |   +2.08 1315 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Kennedy Younkin           =  +0.09      176  |   -1.38 2714 |   +1.48  407 |  -14.87 2545 |  Northern Ky.
1522  Kamryn Doty               =  +0.09      255  |   -0.79 2286 |   +0.88  743 |   -0.51 1529 |  Elon
1523  Julia Leach               =  +0.09      216  |   -1.00 2453 |   +1.10  600 |   +2.25 1296 |  Air Force
1524  Madison Eddings           =  +0.09      130  |   -0.20 1733 |   +0.29 1288 |   -8.50 2162 |  Jackson St.
1525  Claudia Lazaro            =  +0.09      235  |   -0.33 1868 |   +0.42 1162 |   -5.24 1891 |  New Haven
1526  Miriam Diala              =  +0.09      108  |   +1.43  533 |   -1.34 2771 |   -1.86 1630 |  Toledo
1527  Mahogany Chandler-Roberts =  +0.09      460  |   +1.26  624 |   -1.18 2687 |   +7.55  875 |  UCF
1528  Jada Graves               =  +0.09      162  |   -1.11 2531 |   +1.19  545 |   -5.65 1926 |  Lamar University
1529  Lizzie Holder             =  +0.08      208  |   +0.24 1351 |   -0.15 1742 |   -6.60 2002 |  Navy
1530  Kyndal Graham             =  +0.08      161  |   +0.18 1393 |   -0.10 1697 |   -0.13 1507 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Marta Moscarella          =  +0.08      161  |   +0.80  892 |   -0.73 2323 |   +3.72 1183 |  Xavier
1532  Elise Horne               =  +0.07      106  |   +0.48 1144 |   -0.40 2038 |  -13.15 2459 |  UTRGV
1533  Mari Miller               =  +0.07       91  |   -0.26 1786 |   +0.33 1247 |   +2.96 1247 |  UAB
1534  Elizabeth Lavoie          =  +0.07      172  |   +0.09 1467 |   -0.02 1625 |   +2.76 1268 |  New Hampshire
1535  Tiani Ellison             =  +0.07      171  |   +0.16 1410 |   -0.09 1686 |   -4.71 1851 |  Central Ark.
1536  Julianna Almeida          =  +0.07      312  |   +1.68  431 |   -1.61 2910 |   -5.12 1876 |  Navy
1537  Jestiny Dixon             =  +0.07      195  |   -1.43 2743 |   +1.50  391 |  -26.72 3001 |  Southern U.
1538  Maren Schmotzer           =  +0.07      179  |   -0.76 2266 |   +0.83  780 |  -11.31 2351 |  UNI
1539  Justice Zimmerman         =  +0.07      122  |   -0.60 2125 |   +0.67  914 |   +5.73 1009 |  Western Caro.
1540  Kya Smith                 =  +0.07      297  |   -0.22 1750 |   +0.29 1289 |   +1.64 1348 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jorah Eppley              =  +0.07      274  |   +0.55 1082 |   -0.49 2110 |  -12.61 2424 |  Stetson
1542  Olivia Brown              =  +0.06      248  |   +0.80  898 |   -0.73 2331 |  -11.30 2350 |  Wright St.
1543  Kylee Hunt                =  +0.06      253  |   -1.10 2524 |   +1.16  566 |   -4.28 1827 |  ULM
1544  Carletta Bennett          =  +0.06      316  |   +0.39 1220 |   -0.33 1961 |   -1.18 1574 |  Binghamton
1545  Desireck Nieves           =  +0.06      301  |   -0.42 1954 |   +0.48 1108 |  -12.82 2434 |  Stetson
1546  Amani Williams            =  +0.06       92  |   -0.04 1592 |   +0.10 1512 |   -6.74 2014 |  ULM
1547  Riana Callihan            =  +0.05       93  |   -0.11 1648 |   +0.17 1427 |   -8.37 2152 |  Troy
1548  Jala Wilson               =  +0.05      206  |   -0.77 2271 |   +0.82  786 |   +4.06 1157 |  Mercer
1549  Inés Sotelo Míguez        =  +0.05      391  |   -0.20 1740 |   +0.26 1321 |   -5.51 1915 |  Stanford
1550  Chloe Vasquez             =  +0.05      348  |   -0.09 1627 |   +0.14 1454 |   -0.04 1500 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Kassidy Thompson          =  +0.04      210  |   -0.25 1778 |   +0.29 1287 |   +5.10 1052 |  New Hampshire
1552  Madison Roman             =  +0.04      305  |   +0.04 1510 |   +0.00 1601 |   +3.26 1224 |  UAlbany
1553  Ellie Richardson          =  +0.04      259  |   +0.39 1221 |   -0.35 1978 |   +5.08 1057 |  Western Caro.
1554  Quinn Eubank              =  +0.04      321  |   -0.13 1662 |   +0.17 1425 |   -6.91 2024 |  Belmont
1555  D'Asia Thomas-Harris      =  +0.04      231  |   -0.34 1874 |   +0.38 1205 |   +9.77  740 |  Arkansas
1556  Savannah Scott            =  +0.04      104  |   +0.28 1310 |   -0.24 1851 |   +5.41 1032 |  Auburn
1557  Taja Bennett              =  +0.04      108  |   +0.05 1496 |   -0.02 1624 |   -2.33 1664 |  SFA
1558  Brecken Snotherly         =  +0.04      394  |   +0.29 1299 |   -0.25 1861 |   +3.90 1171 |  High Point
1559  Jordan Barnes             =  +0.04      104  |   +0.43 1178 |   -0.40 2027 |   -1.06 1566 |  Rider
1560  Summah Hanson             =  +0.03      184  |   -0.93 2394 |   +0.96  687 |   +3.99 1162 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Da'Brya Clark             =  +0.03      196  |   -0.24 1772 |   +0.27 1306 |   -1.34 1581 |  Charlotte
1562  Talasia Thomas            =  +0.03      165  |   -0.13 1664 |   +0.16 1429 |   -8.84 2185 |  Kansas City
1563  Kya Hurt                  =  +0.03      131  |   +0.64 1010 |   -0.61 2230 |   +9.77  741 |  UCF
1564  Camiah Muldrow            =  +0.03       96  |   +0.64 1012 |   -0.61 2227 |   -0.82 1548 |  App State
1565  Kat Righeimer             =  +0.03      150  |   +2.36  226 |   -2.33 3095 |   +1.83 1330 |  Northwestern
1566  Justine Mouyokolo         =  +0.02      130  |   +0.28 1312 |   -0.25 1860 |   +5.06 1060 |  New Mexico St.
1567  Emma Pique                =  +0.02       99  |   -0.94 2406 |   +0.96  680 |  +15.80  496 |  Texas St.
1568  Opal Bird                 =  +0.02      303  |   -0.18 1705 |   +0.20 1398 |   +3.59 1197 |  Wake Forest
1569  Aubrie Kierscht           =  +0.02      174  |   -0.38 1920 |   +0.40 1181 |   +2.21 1299 |  USC Upstate
1570  Jasmine Nivar             =  +0.02      172  |   -0.33 1865 |   +0.35 1234 |   +9.05  782 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Joniyah Bland-Fitzpatrick =  +0.02      274  |   +0.54 1102 |   -0.52 2146 |   -1.34 1582 |  Bowling Green
1572  Jaidyn Harper             =  +0.02      103  |   -0.60 2118 |   +0.61  966 |   +0.97 1405 |  ETSU
1573  Hayven Smith              =  +0.01      205  |   +0.89  823 |   -0.88 2453 |   -0.77 1542 |  Western Ky.
1574  Jasmynne Gibson           =  +0.01      227  |   +0.33 1266 |   -0.32 1953 |   +9.02  783 |  UCF
1575  Mary Copple               =  +0.01      111  |   -1.31 2673 |   +1.32  472 |   -6.07 1961 |  Canisius
1576  Nyla McFadden             =  +0.01      212  |   +0.09 1469 |   -0.08 1679 |   +7.62  867 |  UCF
1577  Denza Allen               =  +0.01      235  |   +0.23 1361 |   -0.22 1815 |   -7.44 2063 |  Valparaiso
1578  Eanae Dagons              =  +0.01      279  |   -0.51 2044 |   +0.52 1059 |   -1.03 1565 |  Indiana St.
1579  Lexi Carlsen              =  +0.01      236  |   +0.89  821 |   -0.89 2462 |   -4.46 1836 |  Drake
1580  Helen Holley              =  +0.01      166  |   -0.02 1568 |   +0.03 1584 |   -7.41 2059 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Kate Holmquist            =  +0.01      112  |   -0.70 2221 |   +0.70  893 |   -6.29 1977 |  Montana
1582  Jaety Mandaquit           =  +0.00      153  |   -0.25 1777 |   +0.25 1330 |   +3.70 1186 |  Sacramento St.
1583  Chloe Oliver              =  +0.00      304  |   +0.98  773 |   -0.97 2533 |   -0.32 1517 |  Cleveland St.
1584  Izzy Pugh                 =  +0.00      250  |   +0.63 1017 |   -0.62 2244 |   -4.51 1839 |  Milwaukee
1585  Isla Juffermans           =  +0.00      234  |   -0.17 1703 |   +0.18 1423 |   -4.63 1847 |  Col. of Charleston
1586  Rosa Smith                =  +0.00      211  |   -0.56 2087 |   +0.56 1013 |   +3.61 1194 |  UC San Diego
1587  Maria Sánchez Pitarch     =  +0.00      299  |   -0.03 1573 |   +0.03 1583 |   -6.26 1973 |  Canisius
1588  Markayla Holland          =  -0.00      345  |   -0.76 2264 |   +0.76  845 |   +2.04 1317 |  Ga. Southern
1589  Frances Ulysse            =  -0.01      205  |   +1.24  638 |   -1.25 2728 |   -1.75 1620 |  Delaware
1590  Evelyn Shane              =  -0.01      222  |   +1.05  729 |   -1.06 2603 |   +2.50 1282 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  CJ Wilson                 =  -0.01      305  |   -0.44 1975 |   +0.43 1153 |   -8.98 2196 |  South Alabama
1592  Rezia Castillo            =  -0.01      263  |   -0.34 1872 |   +0.32 1254 |   -5.47 1911 |  East Texas A&M
1593  Ave Odegard               =  -0.01      142  |   +0.34 1264 |   -0.35 1979 |  -10.23 2276 |  Saint Mary's (CA)
1594  Wilma Tuomi               =  -0.02      259  |   -0.20 1738 |   +0.19 1403 |   +0.74 1426 |  Iona
1595  Haven Joseph              =  -0.02      185  |   -0.62 2144 |   +0.61  970 |  -13.71 2480 |  Oral Roberts
1596  Madison Lepley            =  -0.02      136  |   -0.37 1903 |   +0.35 1230 |   -3.46 1753 |  Purdue Fort Wayne
1597  Yirsy Quéliz              =  -0.02      271  |   -0.66 2178 |   +0.63  945 |   -0.77 1543 |  Northeastern
1598  Shay Shippen              =  -0.02      178  |   +0.16 1416 |   -0.18 1774 |   -7.61 2081 |  Montana
1599  Celeste Harper            =  -0.03      216  |   -0.14 1668 |   +0.11 1497 |   -1.64 1614 |  Manhattan
1600  Lili Harrison             =  -0.03      125  |   -0.68 2203 |   +0.65  929 |   -0.34 1519 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Maeva GAUFFRENET          =  -0.03      157  |   -0.28 1816 |   +0.25 1329 |   +1.49 1358 |  Idaho St.
1602  Antil Snoddy              =  -0.03      127  |   -0.28 1817 |   +0.25 1328 |   +4.78 1087 |  Missouri St.
1603  Maja Rohkohl              =  -0.04      142  |   +0.08 1477 |   -0.11 1705 |   +7.35  892 |  Duquesne
1604  Zoe Shanahan              =  -0.04      112  |   -0.15 1684 |   +0.12 1491 |   +0.54 1447 |  Pepperdine
1605  Savannah White            =  -0.04      281  |   -0.28 1810 |   +0.24 1356 |  -13.75 2483 |  Penn St.
1606  Miyah Brown               =  -0.04      307  |   +0.25 1335 |   -0.29 1916 |   +6.43  958 |  UIC
1607  Yahmani McKayle           =  -0.04      311  |   -0.16 1690 |   +0.12 1488 |   -2.83 1705 |  Massachusetts
1608  Ciniya Moore              =  -0.05      249  |   +0.75  932 |   -0.80 2382 |   +3.53 1201 |  Yale
1609  Logan Luebbers Palmer     =  -0.05      193  |   +0.12 1444 |   -0.17 1759 |   -5.43 1905 |  Radford
1610  Kaylee Yarbrough          =  -0.05      250  |   -0.38 1913 |   +0.33 1252 |   -9.01 2197 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Josie Gilvin              =  -0.05      262  |   -0.12 1653 |   +0.07 1546 |   -1.58 1608 |  Western Ky.
1612  Mason Quinn               =  -0.06      290  |   +1.02  751 |   -1.08 2616 |   +0.55 1445 |  Boise St.
1613  Silvia Gonzalez           =  -0.06      270  |   +0.87  843 |   -0.93 2491 |   +0.71 1429 |  Cleveland St.
1614  Aidan Langley             =  -0.06      226  |   -0.20 1732 |   +0.13 1460 |   -3.40 1747 |  Loyola Maryland
1615  Abby Jegede               =  -0.06      228  |   -0.94 2408 |   +0.88  746 |   -3.43 1750 |  Col. of Charleston
1616  Brianna Byars             =  -0.06      424  |   +0.81  888 |   -0.88 2452 |   +3.20 1231 |  Georgetown
1617  Sarah Taub                =  -0.07       92  |   -0.80 2297 |   +0.73  862 |  -10.10 2268 |  McNeese
1618  Elizabeth Gentry          =  -0.07      259  |   -1.67 2869 |   +1.61  348 |   -2.28 1659 |  Utah Valley
1619  Gabby Reynolds            =  -0.07      298  |   +0.35 1248 |   -0.42 2049 |   +3.24 1228 |  George Washington
1620  Anja Ekstrom              =  -0.07      162  |   +1.03  743 |   -1.10 2636 |   -9.12 2205 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Caia Rose                 =  -0.07      184  |   -0.32 1855 |   +0.25 1324 |  +10.94  674 |  Wisconsin
1622  Mia Hammonds              =  -0.07      239  |   -0.45 1983 |   +0.38 1203 |   -4.99 1870 |  UTSA
1623  Sophia Loden              =  -0.07      223  |   +0.59 1047 |   -0.66 2266 |  -11.68 2371 |  Southern Ind.
1624  N'na Konate               =  -0.08      148  |   -0.06 1601 |   -0.01 1621 |   +3.18 1233 |  George Washington
1625  Stacy Chovino             =  -0.08      256  |   -0.29 1829 |   +0.22 1372 |   +4.71 1091 |  New Mexico St.
1626  Francesca Schiro          =  -0.08      363  |   +0.11 1451 |   -0.19 1779 |   +0.20 1474 |  Siena
1627  Gabby Wilke               =  -0.08      170  |   -0.49 2026 |   +0.41 1172 |   -5.60 1918 |  Loyola Chicago
1628  Brenna Burk               =  -0.08      251  |   -0.53 2058 |   +0.45 1133 |   -9.44 2226 |  Little Rock
1629  Amina Gray                =  -0.08      375  |   -0.62 2138 |   +0.54 1044 |   -1.10 1570 |  Arkansas St.
1630  Karma Wynn                =  -0.08      181  |   -0.32 1853 |   +0.24 1353 |  -12.19 2397 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Cambree Blackham          =  -0.08      297  |   -0.98 2437 |   +0.90  736 |   -3.69 1773 |  Utah Valley
1632  Damara Allen              =  -0.08      199  |   -0.50 2037 |   +0.42 1167 |   -4.27 1825 |  UTSA
1633  Lucia Navarro             =  -0.08      155  |   -0.54 2066 |   +0.45 1128 |   -7.51 2070 |  Tarleton St.
1634  Caylee Simpson            =  -0.09      153  |   -0.66 2182 |   +0.57 1003 |  -10.40 2284 |  Alabama St.
1635  Maria Messling            =  -0.09      188  |   +0.12 1448 |   -0.21 1810 |   -1.82 1625 |  Western Ill.
1636  Mikayla Johnson           =  -0.10      150  |   +0.70  969 |   -0.80 2380 |  +10.40  705 |  UCF
1637  Madilyn Dogs              =  -0.10      271  |   -1.13 2543 |   +1.03  647 |   +3.39 1212 |  NJIT
1638  Jada Kennedy              =  -0.10      127  |   +1.04  740 |   -1.14 2669 |   +6.29  967 |  Portland
1639  Avery Watkins             =  -0.10       87  |   -0.53 2060 |   +0.43 1152 |  +10.18  719 |  Pittsburgh
1640  Naia Tanuvasa             =  -0.11      211  |   -0.37 1905 |   +0.26 1313 |   -1.86 1629 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kirstine Munk             =  -0.11      195  |   -0.55 2074 |   +0.44 1143 |  -12.50 2413 |  Portland St.
1642  Emma Najjuma              =  -0.11      146  |   -0.06 1597 |   -0.05 1655 |   +2.69 1272 |  Santa Clara
1643  Anna Habra                =  -0.11      289  |   -0.89 2370 |   +0.78  819 |   -9.30 2220 |  Eastern Mich.
1644  Toni Smith                =  -0.11       95  |   +0.56 1071 |   -0.68 2279 |   -5.94 1949 |  American
1645  Deja Evans                =  -0.12      241  |   +0.15 1423 |   -0.27 1880 |   -5.86 1942 |  Saint Joseph's
1646  Elyse Mitchell            =  -0.12      186  |   -0.40 1938 |   +0.28 1292 |  -11.36 2354 |  CSU Bakersfield
1647  Mary Gibbons              =  -0.12      278  |   -0.22 1754 |   +0.10 1507 |   -6.40 1986 |  Navy
1648  Miya Giles-Jones          =  -0.12      156  |   -0.00 1552 |   -0.12 1715 |  -10.03 2263 |  Florida A&M
1649  Isabel Joao               =  -0.12      288  |   -0.97 2428 |   +0.84  769 |   +0.79 1420 |  UTEP
1650  Liz Freihofer             =  -0.12      356  |   -0.44 1979 |   +0.32 1259 |   +0.39 1463 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Morgan Borgstadt          =  -0.13      228  |   -1.82 2946 |   +1.70  312 |   -6.11 1962 |  UIW
1652  Jaelynn Housey            =  -0.13      275  |   -0.61 2133 |   +0.48 1101 |   -5.28 1896 |  Fla. Atlantic
1653  Layla Gold                =  -0.13      195  |   -0.45 1992 |   +0.33 1253 |   -8.80 2183 |  Oakland
1654  Skyla Tuthill             =  -0.13      310  |   +0.32 1271 |   -0.45 2080 |   -6.15 1965 |  Fla. Atlantic
1655  Emma Hart                 =  -0.14      173  |   -0.81 2310 |   +0.67  915 |  -13.83 2490 |  Denver
1656  Jada Williams             =  -0.14      193  |   +0.26 1322 |   -0.40 2035 |   -7.90 2102 |  Milwaukee
1657  Peyton Hill               =  -0.14      346  |   +0.74  942 |   -0.87 2451 |  -10.67 2305 |  Eastern Mich.
1658  Kimora Jenkins            =  -0.14      105  |   +0.16 1415 |   -0.30 1921 |   -2.91 1712 |  Mercer
1659  Valencia Fontenelle-Posso =  -0.14      251  |   -0.28 1812 |   +0.14 1456 |  -13.57 2475 |  McNeese
1660  Claire Sheppard           =  -0.14      176  |   -0.14 1671 |   -0.01 1616 |   -4.72 1852 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Olivia McGhee             =  -0.15      173  |   -0.29 1825 |   +0.14 1451 |   +6.31  964 |  Virginia
1662  Ny'Keria Flowers          =  -0.15      133  |   +0.27 1318 |   -0.42 2052 |   -7.57 2075 |  Alabama St.
1663  Khadee Hession            =  -0.15      231  |   -0.13 1657 |   -0.02 1628 |  +14.03  548 |  Tulane
1664  Courtney Smith            =  -0.15      175  |   +0.13 1443 |   -0.28 1897 |   -9.24 2216 |  Morehead St.
1665  Kamryn Mafua              =  -0.15       92  |   +0.55 1093 |   -0.70 2304 |   +6.51  949 |  Utah
1666  Nia Chima                 =  -0.15      240  |   -0.75 2257 |   +0.59  984 |   +3.07 1238 |  UMass Lowell
1667  Audrey Shindelar          =  -0.15      223  |   +0.43 1184 |   -0.58 2205 |   -4.85 1862 |  South Dakota St.
1668  Mar'Cyah Willis           =  -0.16       89  |   +0.07 1486 |   -0.22 1826 |  -10.50 2292 |  Sam Houston
1669  Maya Thompson             =  -0.16      133  |   +1.81  388 |   -1.97 3020 |   -6.27 1975 |  New Mexico
1670  Nevaeh Scott              =  -0.16      244  |   -0.12 1656 |   -0.03 1637 |   -3.89 1794 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Georgia Simonsen          =  -0.16      224  |   -0.59 2110 |   +0.43 1154 |   -5.47 1910 |  Radford
1672  Carsyn Swaney             =  -0.16      170  |   -0.16 1697 |   +0.00 1604 |   -3.45 1752 |  Middle Tenn.
1673  Crystal Hardy             =  -0.16      112  |   -0.97 2429 |   +0.81  798 |   -7.81 2095 |  N.C. A&T
1674  Paula Lopez               =  -0.16      432  |   +0.07 1485 |   -0.23 1834 |   -1.32 1579 |  Detroit Mercy
1675  Angel Jones               =  -0.16      279  |   -1.50 2783 |   +1.34  466 |   -2.19 1653 |  Hofstra
1676  Cheyanne Kemp             =  -0.16      168  |   +0.15 1422 |   -0.31 1937 |   -3.94 1798 |  Central Ark.
1677  Aubree Hupp               =  -0.17      269  |   +0.11 1455 |   -0.28 1899 |   -6.34 1981 |  Canisius
1678  Eleecia Carter            =  -0.17      226  |   +0.38 1223 |   -0.55 2171 |   +0.33 1468 |  UAB
1679  Jenna Villa               =  -0.17      321  |   +0.29 1293 |   -0.46 2087 |   +0.05 1492 |  Oregon St.
1680  Myah Hazelton             =  -0.17      145  |   -1.09 2517 |   +0.92  715 |  +11.47  647 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Nicole Steiner            =  -0.17      174  |   +0.16 1413 |   -0.33 1964 |   +4.97 1068 |  UC Santa Barbara
1682  Alexis Eberz              =  -0.17      211  |   +0.86  855 |   -1.03 2587 |   -1.72 1619 |  Villanova
1683  Oralye Kiefer             =  -0.17      240  |   -0.09 1628 |   -0.08 1680 |   -6.69 2010 |  Sacred Heart
1684  Felicia Jacobs            =  -0.17      182  |   -1.42 2736 |   +1.24  509 |   -2.41 1674 |  Hofstra
1685  Chelsy Singleton          =  -0.18      160  |   -0.74 2251 |   +0.56 1021 |   -8.59 2166 |  A&M-Corpus Christi
1686  Meghan Gentile            =  -0.18      264  |   +0.44 1167 |   -0.62 2242 |   +0.66 1437 |  West Ga.
1687  Aliya McIver              =  -0.18      269  |   -0.73 2247 |   +0.55 1031 |   -3.50 1758 |  Rider
1688  Katlin Kangur             =  -0.18       93  |   +0.40 1203 |   -0.58 2201 |   +5.60 1020 |  Idaho
1689  Shelcie LeBlanc           =  -0.19      139  |   -0.19 1718 |   +0.00 1610 |   +0.06 1490 |  Nicholls
1690  Mallory McQuietor         =  -0.19      239  |   +0.07 1487 |   -0.25 1866 |  -11.16 2341 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Angelina Nice             =  -0.19      274  |   -1.13 2550 |   +0.94  702 |   -5.89 1945 |  Radford
1692  Samantha Serrano          =  -0.19      158  |   -0.75 2261 |   +0.56 1026 |   -8.70 2175 |  East Texas A&M
1693  Kobi Barnes               =  -0.19      214  |   +1.29  607 |   -1.49 2850 |   +0.93 1408 |  West Ga.
1694  Kayte-Madison Bjornstad   =  -0.19      239  |   +0.21 1376 |   -0.40 2033 |   -8.95 2194 |  Samford
1695  Norah Clark               =  -0.19      287  |   -0.56 2080 |   +0.36 1216 |  -10.47 2290 |  Wyoming
1696  Princess Moody            =  -0.19      349  |   -1.80 2927 |   +1.60  353 |   -5.04 1873 |  Providence
1697  Klarissa Goode            =  -0.20      135  |   +0.76  925 |   -0.96 2516 |   -3.35 1743 |  Binghamton
1698  Katka Sediva              =  -0.20       97  |   -0.41 1945 |   +0.21 1380 |   +8.54  811 |  Purdue
1699  Kyraha Parnell            =  -0.20      125  |   +0.15 1417 |   -0.35 1981 |   +7.06  907 |  Furman
1700  Maayan Cohen              =  -0.20      221  |   -0.01 1555 |   -0.19 1780 |   +2.92 1250 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Xai Whitfield             =  -0.20      239  |   -0.29 1820 |   +0.09 1528 |   -1.61 1612 |  Middle Tenn.
1702  Georgi Buzzetti           =  -0.20      101  |   -0.00 1553 |   -0.20 1793 |   -3.99 1801 |  North Florida
1703  Precious Omoshola         =  -0.20      184  |   -0.02 1572 |   -0.18 1773 |   +2.96 1248 |  Fordham
1704  Kennedy Hall              =  -0.20       98  |   -0.38 1925 |   +0.18 1415 |   -7.12 2037 |  Hampton
1705  Eva Bradshaw              =  -0.21      108  |   +0.24 1354 |   -0.44 2073 |   -7.15 2039 |  Stetson
1706  Anja Djukic               =  -0.21      204  |   -0.51 2040 |   +0.30 1284 |   -2.51 1681 |  Coastal Carolina
1707  Kiaya Davis               =  -0.21      156  |   +0.62 1026 |   -0.83 2413 |  -10.98 2324 |  Campbell
1708  Caitlin Frost             =  -0.22      191  |   -0.10 1638 |   -0.12 1707 |   +1.86 1326 |  Stony Brook
1709  Kyra Perkins              =  -0.22      215  |   +0.17 1399 |   -0.39 2016 |   +2.67 1273 |  Ga. Southern
1710  Emma Zuniga               =  -0.22      232  |   +0.87  844 |   -1.09 2624 |  -11.88 2381 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Averi Aaron               =  -0.22      287  |   -0.02 1565 |   -0.20 1798 |   +6.82  925 |  Purdue
1712  Keelie O'Hollaren         =  -0.23      326  |   -0.07 1607 |   -0.16 1744 |   +1.65 1347 |  Air Force
1713  Daria Shishkina           =  -0.23      293  |   -0.33 1861 |   +0.10 1513 |   +0.96 1406 |  UAlbany
1714  Sophia Mindermann         =  -0.23      261  |   -0.14 1673 |   -0.08 1684 |   -8.15 2128 |  Pacific
1715  Mary Carden               =  -0.23       92  |   -0.18 1707 |   -0.05 1653 |   +1.67 1346 |  Cincinnati
1716  Amaya Redd                =  -0.23      218  |   -1.28 2657 |   +1.05  627 |   -1.47 1595 |  Tennessee Tech
1717  Braxcynn Baker            =  -0.23      318  |   -0.68 2201 |   +0.45 1131 |   +4.42 1118 |  Southern Ill.
1718  Naomi Benson              =  -0.23      126  |   -0.38 1918 |   +0.15 1445 |   +5.79 1007 |  Cincinnati
1719  Tamar Bargal              =  -0.24      105  |   -0.33 1858 |   +0.09 1525 |   -5.27 1893 |  San Jose St.
1720  Emily Bratton             =  -0.24      214  |   +0.49 1139 |   -0.73 2322 |   -0.26 1514 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Makayla Johnson           =  -0.24      249  |   -1.19 2598 |   +0.95  697 |   +1.29 1377 |  George Mason
1722  Gianna Angiolet           =  -0.24      221  |   +0.10 1462 |   -0.34 1975 |  -14.33 2515 |  UTRGV
1723  Eva Wilkerson             =  -0.24      202  |   -1.25 2638 |   +1.00  659 |   -4.54 1841 |  Towson
1724  Madyson Elliott           =  -0.24      148  |   -0.08 1623 |   -0.16 1745 |   -7.59 2079 |  Kennesaw St.
1725  Peyton White              =  -0.25       99  |   -0.69 2215 |   +0.45 1137 |   -5.50 1913 |  Towson
1726  Alayna Kraus              =  -0.25      188  |   -0.05 1594 |   -0.19 1790 |   +0.91 1410 |  San Diego St.
1727  Destini Craig             =  -0.25      279  |   +0.97  777 |   -1.22 2711 |   -3.77 1783 |  IU Indy
1728  Briana Rivera             =  -0.25      292  |   -0.47 2007 |   +0.22 1376 |   -8.89 2188 |  Samford
1729  Charia Smith              =  -0.25      358  |   +0.88  831 |   -1.14 2668 |   -0.52 1530 |  Bradley
1730  Cora Olsen                =  -0.25      186  |   -1.21 2614 |   +0.96  693 |   -7.75 2091 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Celena Grant              =  -0.26      212  |   +0.40 1207 |   -0.66 2265 |   -8.59 2165 |  Canisius
1732  Holland Harris            =  -0.26      145  |   -0.77 2272 |   +0.51 1073 |  +10.35  708 |  Clemson
1733  Sam Wills                 =  -0.26      110  |   +0.04 1513 |   -0.30 1924 |   -4.68 1849 |  Harvard
1734  Kate Schat                =  -0.26      181  |   +0.59 1042 |   -0.85 2436 |   +2.88 1258 |  Santa Clara
1735  Autumn McCall             =  -0.26      205  |   -0.57 2093 |   +0.30 1278 |   -1.16 1573 |  St. Thomas (MN)
1736  Lanelle Wright            =  -0.26      188  |   -0.07 1610 |   -0.19 1789 |   +1.05 1398 |  Grand Canyon
1737  ZaRihanna Rudolph         =  -0.27      184  |   +0.47 1151 |   -0.73 2330 |   -4.80 1856 |  Jacksonville
1738  Addison Rhodes            =  -0.27      189  |   -0.65 2170 |   +0.38 1196 |   +2.98 1246 |  Fairfield
1739  Jovana Jevtovic           =  -0.27      119  |   +0.15 1424 |   -0.41 2044 |  +11.09  668 |  California
1740  Emma Deste                =  -0.27      113  |   -0.83 2330 |   +0.56 1014 |  -15.25 2571 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Allyson Ferguson          =  -0.27      161  |   -0.97 2430 |   +0.70  895 |   -3.05 1718 |  Arkansas St.
1742  Alana Rouser              =  -0.27      150  |   -0.04 1584 |   -0.23 1840 |   -3.17 1730 |  Charlotte
1743  Audrey Annee              =  -0.28      108  |   -0.48 2016 |   +0.20 1391 |   +0.69 1434 |  Army West Point
1744  Abbie Boutilier           =  -0.28      211  |   -1.82 2942 |   +1.55  373 |  -15.04 2559 |  Eastern Ill.
1745  Maya Woodson              =  -0.28      159  |   -0.80 2303 |   +0.52 1052 |   -7.59 2078 |  Hampton
1746  E'Zaria Adams             =  -0.28      185  |   +1.62  450 |   -1.89 2999 |   -5.03 1872 |  IU Indy
1747  Bailey Hape               =  -0.28      125  |   -0.98 2440 |   +0.70  891 |  -11.57 2367 |  Samford
1748  Alaina Dadzie             =  -0.28      106  |   +0.95  789 |   -1.24 2722 |   -0.36 1521 |  Bucknell
1749  Ella Wickstrom            =  -0.28      225  |   +0.01 1536 |   -0.30 1922 |   -6.21 1967 |  Buffalo
1750  Olivia Medford            =  -0.28      229  |   -0.47 2005 |   +0.18 1408 |   -6.05 1959 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Ava Locklear              =  -0.28      328  |   -1.13 2542 |   +0.84  772 |   +3.78 1178 |  NJIT
1752  Leah West                 =  -0.29       92  |   +0.64 1013 |   -0.92 2486 |  -10.46 2289 |  Belmont
1753  Marya Hudgins             =  -0.29      126  |   -0.54 2062 |   +0.25 1333 |  +12.58  599 |  West Virginia
1754  Tatum Boettjer            =  -0.29       97  |   +0.03 1523 |   -0.32 1947 |   -2.15 1651 |  Western Ky.
1755  Saniya Jackson            =  -0.29      256  |   +1.10  711 |   -1.39 2792 |   -9.48 2229 |  Troy
1756  Kiarra McElrath           =  -0.29      243  |   -1.67 2864 |   +1.38  448 |   -6.66 2008 |  Hampton
1757  Olivia Fleming            =  -0.29      271  |   -0.57 2090 |   +0.27 1307 |   -5.70 1933 |  Lehigh
1758  Emilia Dannebauer         =  -0.29       89  |   +0.04 1509 |   -0.33 1966 |   -1.83 1627 |  UAB
1759  Celaine Ricco             =  -0.29      115  |   -0.83 2326 |   +0.54 1043 |  +11.11  664 |  Syracuse
1760  Jayla McClinton           =  -0.29      174  |   +0.59 1048 |   -0.88 2457 |   -8.27 2140 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Alexis Hess               =  -0.29      163  |   -0.85 2352 |   +0.56 1024 |   +3.54 1199 |  Sacramento St.
1762  Rita Nazario              =  -0.30      197  |   -0.02 1571 |   -0.28 1895 |   -5.07 1874 |  CSUN
1763  Drew Jordon               =  -0.30      144  |   -1.38 2715 |   +1.09  608 |   -7.18 2040 |  New Mexico
1764  Tina Njike                =  -0.30      262  |   -0.48 2023 |   +0.18 1409 |   +2.37 1290 |  Penn
1765  Rita Gomes                =  -0.30      116  |   +0.66  995 |   -0.96 2522 |   -7.56 2074 |  Milwaukee
1766  Kendal Brueggen           =  -0.30      176  |   -0.31 1840 |   +0.00 1600 |   +1.73 1342 |  Missouri St.
1767  Maiesha Washington        =  -0.30      205  |   -1.23 2628 |   +0.93  712 |   +0.58 1441 |  Missouri St.
1768  Ariana Williams           =  -0.30       95  |   -0.07 1609 |   -0.23 1839 |   -7.96 2107 |  IU Indy
1769  Morgan Sieper             =  -0.31      292  |   -0.08 1621 |   -0.22 1824 |   -5.80 1938 |  Tennessee Tech
1770  Malia Tharpe              =  -0.31      159  |   +0.79  907 |   -1.09 2631 |   -0.43 1526 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Zuri Ransom               =  -0.31      205  |   -0.94 2409 |   +0.63  948 |   -4.73 1854 |  Western Mich.
1772  Aliyah Duval              =  -0.32      160  |   +0.02 1534 |   -0.34 1970 |  -16.45 2633 |  Oral Roberts
1773  Emani Bennett             =  -0.32      375  |   +1.10  710 |   -1.42 2815 |  -11.30 2349 |  Kansas City
1774  Emilia Coleman            =  -0.32      232  |   -0.65 2175 |   +0.33 1248 |   -7.81 2098 |  La Salle
1775  Claudia Xaudaro           =  -0.33       87  |   +0.37 1231 |   -0.70 2299 |   -1.40 1587 |  Monmouth
1776  Norah Gessert             =  -0.33      183  |   -0.50 2039 |   +0.18 1416 |   +0.10 1489 |  Creighton
1777  Sophie Sene               =  -0.33      165  |   -0.77 2269 |   +0.44 1146 |   +7.20  899 |  Colorado St.
1778  Hope Counts               =  -0.33      207  |   +0.34 1254 |   -0.67 2276 |  -10.41 2286 |  Lipscomb
1779  Audreonia Benson          =  -0.33      199  |   -1.10 2525 |   +0.77  831 |   -3.07 1720 |  Arkansas St.
1780  Trinity Massenberg        =  -0.33      190  |   -0.01 1556 |   -0.32 1952 |   +0.05 1493 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Mylea Monahan             =  -0.33      336  |   -0.82 2317 |   +0.48 1098 |   -4.27 1826 |  Drake
1782  Chanel Ndi                =  -0.33      120  |   +0.12 1449 |   -0.45 2075 |   -6.86 2020 |  Col. of Charleston
1783  Rylee Bess                =  -0.33      301  |   -1.41 2727 |   +1.07  614 |   +2.59 1278 |  High Point
1784  Sophie Nascimento         =  -0.34      272  |   -0.34 1875 |   +0.00 1609 |   -8.45 2158 |  Sacred Heart
1785  Micah O'Dell              =  -0.34      306  |   -1.51 2794 |   +1.17  558 |   +2.46 1285 |  Mercer
1786  Brianna Hill              =  -0.34      153  |   -0.91 2380 |   +0.56 1017 |  -22.25 2873 |  Chicago St.
1787  Morgan Matthews           =  -0.35      243  |   -0.59 2117 |   +0.24 1340 |   -1.48 1596 |  Northeastern
1788  JaKayla Thompson          =  -0.35      196  |   -1.51 2787 |   +1.16  567 |   -7.30 2052 |  Liberty
1789  Lorena Awou               =  -0.35      116  |   +0.05 1497 |   -0.40 2034 |  +21.73  320 |  Baylor
1790  Fatima Ibrahim            =  -0.35      137  |   +0.10 1461 |   -0.45 2083 |   +4.79 1086 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jorynn Ross               =  -0.35      137  |   +0.00 1547 |   -0.35 1982 |   +5.06 1061 |  Houston
1792  Paige Engels              =  -0.35      156  |   -0.20 1741 |   -0.15 1736 |   -6.22 1968 |  Cornell
1793  Emory Klatt               =  -0.35      218  |   +0.76  923 |   -1.12 2652 |  -11.49 2361 |  Kent St.
1794  Dahni Suggs               =  -0.35      105  |   -0.35 1888 |   -0.00 1614 |  -11.92 2385 |  Norfolk St.
1795  Sa'Mahn Johnson           =  -0.36      256  |   +0.66  993 |   -1.02 2579 |   -5.67 1927 |  NIU
1796  Casey Vyverman            =  -0.36      172  |   -0.87 2362 |   +0.52 1063 |   -3.10 1723 |  Western Mich.
1797  Madison Austin            =  -0.36      134  |   +0.43 1185 |   -0.79 2373 |   +3.88 1173 |  Illinois St.
1798  Keyarah Rainey            =  -0.36       88  |   +0.63 1015 |   -0.99 2555 |   -3.68 1771 |  Towson
1799  Madison Hurta             =  -0.36       87  |   +0.98  767 |   -1.34 2767 |  -10.55 2297 |  Houston Christian
1800  Alyvia McCorkle           =  -0.36      275  |   +0.42 1187 |   -0.79 2372 |   +4.09 1154 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Anna Bassett              =  -0.36      197  |   -0.67 2196 |   +0.31 1269 |   -1.32 1580 |  UC Davis
1802  Katarina Knezevic         =  -0.36      113  |   -0.16 1689 |   -0.21 1799 |   +6.56  944 |  VCU
1803  Olivia Vick               =  -0.37      106  |   +1.19  667 |   -1.56 2890 |  -12.05 2388 |  Merrimack
1804  Lydia Cajuste             =  -0.37      160  |   -0.13 1659 |   -0.24 1854 |   -7.29 2051 |  SFA
1805  Cristina Osazuwa          =  -0.38      168  |   -0.31 1842 |   -0.07 1669 |   +6.99  911 |  Kansas St.
1806  Carla Ramirez             =  -0.38      339  |   -1.04 2486 |   +0.66  924 |   -6.83 2019 |  New Haven
1807  Ericka Huggins            =  -0.39      133  |   +0.67  992 |   -1.05 2599 |   -2.11 1647 |  Northern Colo.
1808  Jaida Mcdonald            =  -0.39      137  |   -1.06 2497 |   +0.67  923 |   -8.27 2139 |  Old Dominion
1809  Charlotte Tuhy            =  -0.39      118  |   +0.01 1544 |   -0.40 2029 |   -5.57 1917 |  Stanford
1810  Indya Davis               =  -0.39      247  |   -0.98 2439 |   +0.59  988 |  -19.32 2751 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Maia Rhay                 =  -0.40      122  |   -0.34 1877 |   -0.06 1658 |   -8.17 2130 |  Utah Tech
1812  Grace Carstensen          =  -0.40      122  |   -1.32 2681 |   +0.92  716 |   -8.03 2113 |  Fla. Atlantic
1813  Madison Fitzgibbon        =  -0.41      292  |   +0.37 1233 |   -0.78 2369 |   -5.76 1936 |  Milwaukee
1814  Bailey Barnhard           =  -0.41      309  |   -0.18 1715 |   -0.22 1823 |   +0.58 1442 |  San Diego St.
1815  Sydney White              =  -0.41      261  |   -0.26 1788 |   -0.15 1738 |   -1.39 1585 |  Weber St.
1816  Colleena Bryant           =  -0.41      166  |   +1.42  539 |   -1.83 2983 |   -3.61 1767 |  Detroit Mercy
1817  Fernanda Ovalle           =  -0.41      309  |   -0.20 1731 |   -0.22 1811 |  -10.61 2303 |  Eastern Mich.
1818  Cherish Haywood           =  -0.41      221  |   -0.70 2225 |   +0.28 1291 |   -4.85 1863 |  Radford
1819  Elizabeth Abiara          =  -0.41      172  |   +0.42 1193 |   -0.83 2415 |   +3.35 1216 |  Sacramento St.
1820  Laura Silva               =  -0.42      228  |   -1.22 2623 |   +0.81  802 |   -5.68 1929 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Maxine Sutisna            =  -0.42      107  |   +0.18 1394 |   -0.60 2213 |   -3.73 1778 |  Cal St. Fullerton
1822  Milagros Morell           =  -0.42      176  |   +0.35 1252 |   -0.76 2359 |   -7.06 2033 |  Oakland
1823  Joi Williams              =  -0.42      316  |   +0.31 1279 |   -0.73 2329 |   -3.15 1727 |  App State
1824  Vanessa Sepulveda         =  -0.42      149  |   -0.64 2158 |   +0.21 1379 |   -6.97 2028 |  Old Dominion
1825  Lamiracle Lebon           =  -0.42      169  |   -0.38 1921 |   -0.04 1643 |   -8.79 2180 |  Pacific
1826  Mia Moore                 =  -0.42      192  |   -1.68 2870 |   +1.25  504 |   -8.17 2129 |  Queens (NC)
1827  Denver Carlton            =  -0.43      174  |   -0.22 1753 |   -0.20 1795 |   +1.25 1379 |  William & Mary
1828  Sanai Tyler               =  -0.43      115  |   -0.68 2200 |   +0.25 1326 |   +0.70 1433 |  Monmouth
1829  Cate Carlson              =  -0.43      237  |   -0.56 2081 |   +0.13 1472 |   -5.75 1935 |  Radford
1830  Hildur Gunnsteinsdóttir   =  -0.43      230  |   -0.29 1824 |   -0.15 1734 |   -5.32 1899 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Maria Serrano             =  -0.44      185  |   -1.17 2582 |   +0.74  859 |  -19.61 2765 |  Evansville
1832  AISSATOU.KEITA            =  -0.44       87  |   -0.73 2249 |   +0.30 1281 |   +2.62 1277 |  New Mexico St.
1833  Paris Lauro               =  -0.44      148  |   +0.75  930 |   -1.19 2697 |   -2.44 1675 |  Weber St.
1834  Kenleigh Woods            =  -0.44      310  |   -0.53 2055 |   +0.09 1526 |   -0.65 1535 |  Eastern Ky.
1835  Maya Chocano              =  -0.44      162  |   -0.66 2177 |   +0.22 1375 |   -2.25 1656 |  Arkansas St.
1836  Tayla Barros              =  -0.44      197  |   -1.05 2488 |   +0.61  969 |   -8.35 2149 |  Troy
1837  Hayden Hearst             =  -0.44      107  |   +0.65 1003 |   -1.09 2627 |  +13.40  566 |  Texas St.
1838  Amaya Williams            =  -0.44      128  |   +0.28 1309 |   -0.72 2318 |   +0.03 1494 |  UT Arlington
1839  Camri Hobbs               =  -0.44      181  |   +0.14 1439 |   -0.58 2200 |   +2.11 1313 |  Western Caro.
1840  Kiyoko Proctor            =  -0.45      311  |   -0.80 2308 |   +0.36 1222 |   -7.10 2035 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kirsten Lewis-Williams    =  -0.45      310  |   -0.20 1730 |   -0.25 1862 |   -0.40 1525 |  Eastern Ky.
1842  Nora Arozena              =  -0.45      118  |   -0.95 2413 |   +0.50 1078 |   +1.84 1328 |  Boston College
1843  Aoibhe Gormley            =  -0.45      146  |   +0.07 1488 |   -0.51 2140 |   -4.20 1820 |  Boston U.
1844  Caitlyn Jones             =  -0.45      473  |   +0.82  879 |   -1.27 2734 |   +7.25  898 |  UCF
1845  Tianna Knighton           =  -0.45      108  |   +0.35 1247 |   -0.80 2389 |  -24.12 2930 |  Northern Ariz.
1846  Ongolea Afu               =  -0.45      175  |   +0.60 1035 |   -1.05 2597 |   +0.49 1453 |  West Ga.
1847  Kaleigh Thompson          =  -0.45      173  |   +0.03 1518 |   -0.48 2107 |   +7.96  849 |  Louisiana Tech
1848  Jade Crook                =  -0.45      216  |   -0.25 1775 |   -0.21 1801 |  +10.18  718 |  Colorado
1849  Destinee Salgado          =  -0.46      119  |   +0.23 1359 |   -0.68 2285 |   -3.39 1746 |  Charlotte
1850  Anika Hyland              =  -0.46      128  |   -0.62 2140 |   +0.16 1430 |   -9.84 2248 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Sienna Papanastasiou-Thom =  -0.46      258  |   +0.93  795 |   -1.39 2795 |   -0.47 1528 |  Vermont
1852  Ofek Talker               =  -0.46      129  |   +0.17 1403 |   -0.63 2246 |   +5.64 1016 |  DePaul
1853  Claudia Fiel              =  -0.46      252  |   -0.83 2334 |   +0.37 1208 |   +1.39 1363 |  Iona
1854  Denver Anderson           =  -0.46      223  |   -1.24 2632 |   +0.78  828 |   -3.58 1763 |  Southern Utah
1855  Hannah Griffin            =  -0.46      280  |   +0.83  874 |   -1.29 2746 |   -6.71 2012 |  Holy Cross
1856  Laila Abdurraqib          =  -0.46      190  |   +0.49 1136 |   -0.96 2514 |   -7.66 2082 |  New Mexico
1857  Chloe Escanillas          =  -0.46      189  |   +0.21 1381 |   -0.67 2274 |   -4.68 1850 |  Marist
1858  Olivia Stephens           =  -0.47      118  |   -0.15 1679 |   -0.32 1946 |   -3.78 1785 |  Utah Valley
1859  Emilie Brzoňová           =  -0.47      126  |   -0.33 1871 |   -0.13 1725 |   -1.53 1602 |  Virginia
1860  Jordan Thomas             =  -0.47      145  |   -0.26 1791 |   -0.21 1806 |   +9.58  751 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Karsyn Norman             =  -0.47      334  |   +0.64 1008 |   -1.11 2651 |   -8.77 2179 |  Ball St.
1862  My'Asia Young             =  -0.47      204  |   -0.38 1912 |   -0.10 1692 |   +3.30 1217 |  Western Caro.
1863  Jordyn Dyer               =  -0.47      247  |   -0.50 2038 |   +0.03 1577 |   -8.60 2168 |  Pacific
1864  Maya Layton               =  -0.47      209  |   -1.64 2847 |   +1.17  559 |  -19.33 2752 |  Northern Ky.
1865  Carolina Williams         =  -0.47      248  |   -0.58 2104 |   +0.10 1504 |   +4.03 1161 |  New Hampshire
1866  Mya Nicholson             =  -0.48      198  |   -0.99 2447 |   +0.52 1064 |  -15.56 2584 |  UNI
1867  Natalia Hall-Rosa         =  -0.48      100  |   +0.37 1229 |   -0.85 2433 |   +3.23 1229 |  Boston College
1868  Taylor Rietveld           =  -0.48       99  |   -0.11 1644 |   -0.37 2002 |   -9.94 2257 |  North Texas
1869  Charish Thompson          =  -0.48      190  |   -0.56 2086 |   +0.08 1535 |   -3.40 1748 |  Charlotte
1870  Shakirah Edwards          =  -0.49      261  |   -1.19 2602 |   +0.70  889 |   -8.04 2114 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Shaena Brew               =  -0.49      323  |   +0.59 1050 |   -1.08 2617 |   -9.87 2251 |  Akron
1872  Jessie Joaquim            =  -0.49      278  |   -0.91 2383 |   +0.42 1160 |   -7.96 2106 |  Akron
1873  Mya Moore                 =  -0.49      141  |   -0.77 2274 |   +0.28 1296 |   -1.38 1584 |  Xavier
1874  Na'Kayjah Holman          =  -0.49      101  |   -0.14 1665 |   -0.35 1983 |  -10.27 2279 |  UT Martin
1875  Julia Karpell             =  -0.49      147  |   +0.06 1493 |   -0.55 2168 |   -4.86 1864 |  Rider
1876  Alena Fusetti             =  -0.49      220  |   -0.16 1699 |   -0.33 1960 |   -6.14 1963 |  Mercyhurst
1877  Helena Danielewicz        =  -0.49      198  |   +0.07 1480 |   -0.57 2188 |   +2.91 1252 |  Wake Forest
1878  Colleen Phiri             =  -0.49      253  |   -0.72 2237 |   +0.23 1364 |   -6.44 1991 |  Holy Cross
1879  Maria Mejia               =  -0.49      101  |   -0.51 2045 |   +0.02 1588 |  -12.95 2439 |  UC Riverside
1880  Elyse MacDonough          =  -0.50      268  |   -0.85 2346 |   +0.35 1225 |   +1.12 1391 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Karis Finley              =  -0.50      190  |   -0.90 2374 |   +0.40 1180 |   -3.74 1781 |  Drake
1882  Tessa Towers              =  -0.50      251  |   +0.54 1099 |   -1.04 2591 |   -7.12 2036 |  Ball St.
1883  Karsen Marshall           =  -0.50      205  |   -0.93 2399 |   +0.43 1155 |   -0.02 1499 |  Indiana St.
1884  Amy Kurkowski             =  -0.51      235  |   -0.79 2294 |   +0.28 1299 |   -6.95 2027 |  North Ala.
1885  Zeynep Ozel               =  -0.52      290  |   -0.45 1981 |   -0.07 1667 |   +1.69 1343 |  Dartmouth
1886  SAMIAH.PUCKETT            =  -0.52      100  |   -0.39 1934 |   -0.13 1718 |  -10.68 2308 |  South Carolina St.
1887  Rosalie Esser             =  -0.52      115  |   -0.54 2068 |   +0.02 1589 |   +0.50 1452 |  San Diego
1888  Bolanle Yussuf            =  -0.53      108  |   -0.86 2358 |   +0.34 1242 |  +11.15  663 |  BYU
1889  Yaiza Paredes Diaz        =  -0.53      146  |   -0.79 2284 |   +0.26 1318 |   +4.50 1110 |  Southern Ill.
1890  Haley Walker              =  -0.53       91  |   -0.42 1959 |   -0.10 1700 |   -6.40 1987 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Mia Gaines                =  -0.53      121  |   -0.73 2245 |   +0.20 1389 |   +0.53 1448 |  Southern Ill.
1892  Myka Perry                =  -0.53      236  |   -0.37 1906 |   -0.16 1743 |   -8.75 2176 |  SFA
1893  Jada Leonard              =  -0.53      165  |   -0.56 2084 |   +0.03 1581 |   -5.81 1939 |  Youngstown St.
1894  Abigail Holtman           =  -0.53      282  |   -0.56 2088 |   +0.03 1578 |   +1.92 1322 |  Mercer
1895  Janie Bachmann            =  -0.54      247  |   -0.69 2207 |   +0.15 1442 |   -7.34 2055 |  Holy Cross
1896  Aina Grane Torres         =  -0.54      195  |   -1.09 2519 |   +0.56 1028 |   -6.59 2000 |  Boston U.
1897  Alexica Murphy            =  -0.54      201  |   +0.43 1182 |   -0.97 2531 |   -9.61 2238 |  South Carolina St.
1898  Isabella Miljkovic        =  -0.54       94  |   -0.46 1998 |   -0.08 1678 |   -6.23 1971 |  Western Mich.
1899  Sydney Mobley             =  -0.54      174  |   -0.18 1714 |   -0.36 1987 |  +14.13  547 |  Ohio St.
1900  Nalyce Dudley             =  -0.54      269  |   -1.38 2713 |   +0.84  774 |   -9.13 2206 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Erin Sellers              =  -0.54      145  |   -0.15 1683 |   -0.39 2018 |   -4.81 1859 |  Seattle U
1902  Deena Holmes              =  -0.55       88  |   -0.10 1630 |   -0.45 2082 |  -22.79 2890 |  Southeastern La.
1903  Preslee Hartsock          =  -0.55      273  |   +0.28 1303 |   -0.83 2419 |  -13.30 2467 |  Oral Roberts
1904  Kendall Barnes            =  -0.56      129  |   -0.37 1901 |   -0.19 1778 |   -6.51 1998 |  Milwaukee
1905  Elle Blatchford           =  -0.56      187  |   +0.33 1267 |   -0.88 2459 |   -3.95 1799 |  North Florida
1906  Sarah Deng                =  -0.56      224  |   -1.02 2467 |   +0.46 1124 |   +1.01 1401 |  LMU (CA)
1907  Asa Wolfram               =  -0.56      147  |   -0.39 1929 |   -0.17 1755 |   +1.48 1359 |  Idaho St.
1908  Taliah Lee                =  -0.56      200  |   +0.35 1251 |   -0.91 2477 |  -10.59 2300 |  Lipscomb
1909  Yves Cox                  =  -0.56      145  |   -0.08 1620 |   -0.48 2101 |   -9.16 2210 |  N.C. A&T
1910  Elizabeth Archer          =  -0.56      163  |   +0.52 1108 |   -1.08 2622 |   -9.87 2250 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Alexandra Eldredge        =  -0.56      148  |   -1.76 2904 |   +1.19  546 |   +0.37 1464 |  Dartmouth
1912  Josie Agnew               =  -0.57      294  |   -1.15 2561 |   +0.58  992 |   +0.88 1413 |  California Baptist
1913  Liv Yergensen             =  -0.57      182  |   -1.18 2589 |   +0.61  967 |   -7.96 2108 |  Pacific
1914  Britiya Curtis            =  -0.57      296  |   -0.62 2143 |   +0.05 1561 |   -2.77 1700 |  Nicholls
1915  Ava Markowski             =  -0.57      249  |   -0.12 1654 |   -0.45 2076 |   -9.19 2214 |  Omaha
1916  Mya Wardle                =  -0.58      420  |   -1.22 2624 |   +0.65  935 |   -2.29 1660 |  Bradley
1917  Mya Jones                 =  -0.58      187  |   +0.81  887 |   -1.39 2797 |   -0.01 1497 |  West Ga.
1918  Peyton Jones              =  -0.58      246  |   -0.19 1724 |   -0.39 2020 |   +8.50  814 |  Utah
1919  Dagny Slomack             =  -0.58      167  |   -0.02 1567 |   -0.57 2182 |   +6.81  928 |  UMBC
1920  Jadeah Marshall           =  -0.58      115  |   -0.38 1916 |   -0.21 1802 |   -7.52 2071 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Monajah Ford              =  -0.59      370  |   -1.50 2784 |   +0.91  722 |   -9.05 2199 |  South Carolina St.
1922  Anna Stromberg            =  -0.59      149  |   -0.16 1696 |   -0.43 2062 |   -9.04 2198 |  NIU
1923  Katie Fox                 =  -0.59      138  |   -0.80 2298 |   +0.20 1387 |   -8.79 2181 |  SFA
1924  Stephany Goncalves        =  -0.59      221  |   -0.66 2187 |   +0.07 1544 |   -6.50 1994 |  Tarleton St.
1925  Gabby Scott               =  -0.59      101  |   +0.77  922 |   -1.36 2783 |   +1.10 1396 |  UMBC
1926  Kaiya Rain Tucker         =  -0.60      325  |   -0.73 2243 |   +0.13 1461 |   +1.31 1374 |  Siena
1927  Sofia Vitucci             =  -0.60      307  |   +1.38  563 |   -1.98 3021 |   -6.86 2021 |  Canisius
1928  Faith McCallop            =  -0.60      161  |   -0.37 1908 |   -0.22 1827 |   -7.71 2085 |  Central Ark.
1929  Kinley Paterson           =  -0.60      146  |   +0.01 1542 |   -0.61 2224 |   -1.59 1611 |  USC Upstate
1930  Madison Ruff              =  -0.60      212  |   -0.90 2372 |   +0.30 1283 |   -6.60 2001 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Mia Gestosani             =  -0.61      337  |   -1.35 2698 |   +0.74  855 |   +3.60 1195 |  NJIT
1932  Payton Montgomery         =  -0.61      100  |   -0.33 1864 |   -0.28 1904 |   -7.68 2084 |  Pacific
1933  Amelia Hobson             =  -0.61      242  |   +0.89  826 |   -1.50 2857 |   -5.44 1906 |  FGCU
1934  Arynn Finley              =  -0.61      188  |   -1.77 2919 |   +1.16  561 |   -1.92 1634 |  Arizona
1935  Evelyn Martyn             =  -0.61      106  |   +0.34 1262 |   -0.95 2511 |   -4.09 1812 |  Pepperdine
1936  Nuria Mucongo             =  -0.61       96  |   -1.01 2464 |   +0.40 1184 |  -11.69 2372 |  ULM
1937  Tkiyah Nelson             =  -0.61      340  |   +0.25 1339 |   -0.86 2439 |   +4.65 1099 |  Southern Ill.
1938  Alanna Tatum              =  -0.62      127  |   -1.10 2528 |   +0.49 1093 |   -4.88 1865 |  ETSU
1939  MADDIE.LEACH              =  -0.62      171  |   -0.07 1604 |   -0.55 2169 |   +6.18  978 |  James Madison
1940  Maddie Rice               =  -0.62      252  |   +0.36 1243 |   -0.97 2535 |   +3.44 1209 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Channing Williams         =  -0.62      192  |   -0.96 2416 |   +0.34 1239 |  -18.18 2701 |  Delaware St.
1942  Aniya Palmer              =  -0.62      151  |   -1.67 2859 |   +1.04  629 |  -14.13 2504 |  Alabama A&M
1943  Avery Gordon              =  -0.62      179  |   -0.28 1815 |   -0.34 1971 |   +5.16 1049 |  Purdue
1944  Stephie Salumu            =  -0.62      216  |   -1.26 2648 |   +0.63  944 |  -16.32 2629 |  Northwestern St.
1945  Malvina Haziri            =  -0.63      171  |   -0.28 1818 |   -0.34 1974 |   -8.07 2119 |  Washington St.
1946  Nevaeh Wingate            =  -0.63      171  |   -2.05 3009 |   +1.42  430 |   -8.14 2126 |  NIU
1947  Gracie Gallegos           =  -0.63      282  |   -0.64 2161 |   +0.01 1590 |   +1.69 1344 |  UC Irvine
1948  Nya Burns                 =  -0.63      256  |   -0.74 2256 |   +0.11 1503 |   -3.47 1755 |  UAB
1949  Sophie Lentfer            =  -0.63      214  |   -1.11 2532 |   +0.47 1109 |   -2.37 1669 |  UC Davis
1950  Da’Nae Jefferson          =  -0.64       93  |   -0.46 1997 |   -0.18 1770 |   -9.07 2201 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Kamryn Kitchen            =  -0.64      247  |   +0.45 1161 |   -1.09 2630 |   -1.81 1624 |  Coastal Carolina
1952  T'yana Todd               =  -0.64      278  |   +0.26 1327 |   -0.90 2471 |   +1.62 1352 |  Grand Canyon
1953  Ada Anamekwe              =  -0.64      233  |   -0.85 2345 |   +0.21 1385 |   +0.54 1446 |  Mercer
1954  Keke Butler               =  -0.64      209  |   -0.86 2357 |   +0.22 1369 |   -7.44 2064 |  Fla. Atlantic
1955  Doyinsola Modesayor Lijir =  -0.64      240  |   +1.60  458 |   -2.24 3078 |   +0.53 1449 |  DePaul
1956  Malaya Jones              =  -0.64      339  |   -1.18 2588 |   +0.54 1042 |   -2.33 1663 |  Louisiana
1957  Kyaija Stewart            =  -0.64      113  |   -0.58 2107 |   -0.06 1661 |  -14.26 2511 |  Presbyterian
1958  Amy Jakpa                 =  -0.64      140  |   -1.07 2505 |   +0.42 1159 |   -8.27 2137 |  UNC Greensboro
1959  Arly Zapata               =  -0.64      141  |   -0.38 1917 |   -0.26 1876 |  -18.10 2697 |  Coppin St.
1960  Terryauna Griffin         =  -0.65       92  |   -0.76 2268 |   +0.12 1486 |   -4.80 1857 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Grace Nelson              =  -0.65      193  |   -0.92 2391 |   +0.28 1303 |   +4.28 1133 |  Illinois St.
1962  Alex Newson               =  -0.65      249  |   -0.07 1612 |   -0.58 2197 |   +4.38 1123 |  Rhode Island
1963  Kodee Williams-Sefo       =  -0.65      157  |   -0.99 2450 |   +0.34 1236 |   -0.30 1516 |  Xavier
1964  Grace Koepke              =  -0.65      149  |   -0.98 2436 |   +0.33 1246 |  -11.57 2365 |  American
1965  Cha Gardner               =  -0.65      152  |   -0.79 2283 |   +0.13 1462 |   -9.84 2249 |  SFA
1966  Madison Ohm               =  -0.65      310  |   +0.04 1508 |   -0.69 2291 |   -5.37 1901 |  Marist
1967  Lea Vukic                 =  -0.66      232  |   -1.41 2731 |   +0.76  843 |   +2.81 1263 |  Yale
1968  Justus Fitzgerald         =  -0.66      111  |   -0.80 2305 |   +0.14 1450 |   -7.81 2097 |  Hampton
1969  Johlana Tatum             =  -0.66      153  |   -1.28 2659 |   +0.62  957 |  -16.08 2621 |  Grambling
1970  Ineivi Plata              =  -0.66      209  |   -0.45 1986 |   -0.21 1807 |  -17.71 2682 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Avery Cooper              =  -0.66       91  |   -0.11 1647 |   -0.55 2167 |   -4.07 1811 |  Creighton
1972  Aniya Hubbard             =  -0.66      300  |   -0.19 1728 |   -0.47 2094 |   -8.39 2154 |  Troy
1973  Eunicia Salgado           =  -0.66      344  |   +0.14 1433 |   -0.81 2392 |   +3.29 1220 |  Boston College
1974  Kennedy Herrig            =  -0.67      117  |   +0.03 1528 |   -0.70 2298 |   -7.54 2073 |  Western Ill.
1975  Christina Liggio          =  -0.67      159  |   -0.93 2395 |   +0.26 1322 |   -5.64 1925 |  Navy
1976  Finley van Bree           =  -0.67      150  |   -0.36 1896 |   -0.31 1935 |   -0.58 1534 |  Western Caro.
1977  Rachel Kaus               =  -0.68      264  |   -0.20 1734 |   -0.48 2102 |   -5.56 1916 |  Cornell
1978  Alexis Riggs              =  -0.68      138  |   -0.63 2153 |   -0.05 1648 |   -3.11 1725 |  VCU
1979  Enjulina Gonzalez         =  -0.68      322  |   +0.55 1083 |   -1.23 2719 |  -15.88 2605 |  Penn St.
1980  Paris Santacaterina       =  -0.68      162  |   -1.45 2752 |   +0.77  838 |   -8.38 2153 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Unique Horton             =  -0.68      242  |   -0.79 2293 |   +0.11 1498 |   -0.76 1540 |  Ga. Southern
1982  Tannika Leger-Walker      =  -0.68       91  |   -0.69 2217 |   +0.01 1592 |  -15.91 2609 |  Omaha
1983  Jelena Savic              =  -0.69      213  |   -0.94 2404 |   +0.25 1334 |   +3.08 1237 |  Sacramento St.
1984  Victoria Rivera           =  -0.69      212  |   -1.24 2635 |   +0.55 1033 |  -10.96 2318 |  Pacific
1985  Grace Foster              =  -0.69      232  |   -0.26 1799 |   -0.42 2058 |   -0.34 1518 |  Boise St.
1986  Olivia Moore              =  -0.69      194  |   +0.25 1331 |   -0.94 2508 |  -18.97 2735 |  Northern Ariz.
1987  Aisha Dabo                =  -0.69      144  |   -0.53 2056 |   -0.17 1757 |   -3.34 1742 |  Drexel
1988  Trinity Jones             =  -0.70      125  |   +0.34 1265 |   -1.03 2586 |   +0.13 1485 |  Cornell
1989  Carol Silva               =  -0.70      273  |   -0.23 1758 |   -0.47 2092 |   -2.55 1684 |  Bowling Green
1990  Jocelyn Tate              =  -0.70      200  |   -0.78 2281 |   +0.09 1527 |  -28.60 3039 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Ella Kreuzer              =  -0.70      210  |   +0.05 1499 |   -0.74 2339 |   -3.78 1784 |  Bucknell
1992  Alex Pirog                =  -0.70      178  |   -1.03 2478 |   +0.33 1243 |   -7.57 2076 |  Northern Colo.
1993  McKenna Johnson           =  -0.70      102  |   -1.05 2492 |   +0.35 1229 |   -6.61 2004 |  North Dakota St.
1994  Aaryn Battle              =  -0.70      214  |   -1.52 2801 |   +0.82  795 |   -9.07 2200 |  Hampton
1995  Genevive Wedemeyer        =  -0.71      235  |   -0.41 1943 |   -0.30 1925 |   +4.06 1158 |  Bryant
1996  Kimora Hughes             =  -0.71      198  |   -1.69 2878 |   +0.98  668 |   -8.00 2111 |  Troy
1997  Drew Alexander            =  -0.71       91  |   -0.40 1939 |   -0.30 1927 |  -15.81 2601 |  N.C. A&T
1998  Sophi Hutchison           =  -0.71      115  |   -1.08 2511 |   +0.36 1215 |   -8.59 2167 |  La Salle
1999  Jaidyn Elam               =  -0.71      107  |   -0.69 2214 |   -0.02 1627 |   -3.83 1789 |  Arkansas St.
2000  Jermesha Frierson         =  -0.71      313  |   -0.81 2313 |   +0.10 1514 |   -2.22 1654 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Anaya Harris              =  -0.72      153  |   -0.07 1606 |   -0.65 2259 |   -4.98 1869 |  Marshall
2002  Erica Finney              =  -0.72      188  |   +0.93  796 |   -1.65 2921 |   +0.03 1495 |  LMU (CA)
2003  Leah Crosby               =  -0.72      326  |   -0.79 2292 |   +0.07 1542 |  -11.41 2357 |  FDU
2004  Michaela Hodge            =  -0.72       96  |   -0.25 1783 |   -0.47 2095 |   -6.27 1974 |  Hofstra
2005  Janyah Bohanon            =  -0.72      334  |   +0.39 1216 |   -1.11 2646 |  -15.54 2582 |  Eastern Ill.
2006  Sofia Wilson              =  -0.72      270  |   -0.22 1755 |   -0.50 2123 |   -7.45 2065 |  Mercyhurst
2007  Bailey Tabeling           =  -0.73      218  |   -0.32 1848 |   -0.41 2040 |   -6.38 1984 |  Ohio
2008  Amber Scalia              =  -0.73      204  |   -0.85 2348 |   +0.12 1490 |   +7.43  885 |  Miami (OH)
2009  Mearah Whitehead          =  -0.73      311  |   +0.31 1282 |   -1.04 2594 |  -11.32 2352 |  Wofford
2010  Joi Johnson               =  -0.74      112  |   -0.36 1894 |   -0.38 2007 |  -13.61 2477 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  A'Maya Holton             =  -0.74      199  |   -0.48 2018 |   -0.26 1868 |   -9.75 2246 |  UIW
2012  Kayla Washington          =  -0.74      129  |   +0.55 1080 |   -1.29 2749 |  -12.32 2404 |  Longwood
2013  Justine Henry             =  -0.74      343  |   +0.62 1021 |   -1.36 2786 |   -5.79 1937 |  Marist
2014  Tegan Young               =  -0.74      140  |   -0.45 1985 |   -0.29 1913 |   -5.19 1880 |  UC Davis
2015  Zaniah Zellous            =  -0.74      116  |   -0.37 1899 |   -0.37 2005 |   -5.92 1947 |  East Carolina
2016  Joya Crawford             =  -0.74      253  |   +0.24 1352 |   -0.98 2541 |   +2.99 1245 |  Cincinnati
2017  Torri James               =  -0.74      204  |   +0.54 1100 |   -1.29 2742 |   -2.35 1666 |  Western Ky.
2018  Nora Ezike                =  -0.75      296  |   -0.19 1727 |   -0.55 2170 |   -6.94 2025 |  Stanford
2019  Danielle Bennett          =  -0.75      127  |   -0.51 2047 |   -0.23 1841 |   -4.21 1821 |  Nicholls
2020  Promise Njoku             =  -0.75      139  |   -1.61 2831 |   +0.86  758 |   +3.05 1239 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Lianna Baxter             =  -0.75      164  |   -1.06 2500 |   +0.31 1268 |   -4.02 1805 |  Oakland
2022  Camille Wiley             =  -0.75      118  |   -1.07 2508 |   +0.32 1258 |  -24.19 2931 |  LIU
2023  Sophia Dignadice          =  -0.75       91  |   +0.40 1209 |   -1.15 2674 |  -12.28 2403 |  CSUN
2024  Cristina Sánchez Cerqueir =  -0.75      224  |   -1.52 2803 |   +0.77  835 |  -11.20 2344 |  San Jose St.
2025  Kadidia Toure             =  -0.75       93  |   +0.45 1160 |   -1.21 2707 |   +2.13 1310 |  Wisconsin
2026  Lucia Moreno              =  -0.76       96  |   -0.89 2366 |   +0.13 1467 |  -15.89 2607 |  UC Riverside
2027  Kennedi Alexander         =  -0.76      230  |   +0.04 1505 |   -0.80 2387 |   -7.28 2050 |  Lamar University
2028  Skylar Durley             =  -0.76      219  |   -0.48 2017 |   -0.28 1902 |  -15.94 2612 |  Penn St.
2029  Jamiria Jones             =  -0.76      259  |   -0.93 2393 |   +0.17 1426 |   +0.33 1469 |  Ga. Southern
2030  Alanna Neale              =  -0.76      291  |   -0.03 1575 |   -0.73 2327 |   -2.38 1671 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Shanaii Gamble            =  -0.76      275  |   -0.75 2260 |   -0.01 1619 |  -18.50 2713 |  Coppin St.
2032  Chloe Parker              =  -0.76      127  |   -0.33 1859 |   -0.44 2066 |   -1.03 1563 |  Air Force
2033  Olivia Tredrea            =  -0.76      133  |   -0.30 1838 |   -0.46 2088 |   -6.81 2018 |  North Ala.
2034  Laura Hauge               =  -0.77      211  |   -0.26 1787 |   -0.51 2133 |   -2.03 1643 |  St. Thomas (MN)
2035  Giselle Grant             =  -0.77      156  |   -1.59 2828 |   +0.83  783 |   -4.67 1848 |  Iona
2036  LaReesha Cawthorn         =  -0.77      222  |   +0.06 1492 |   -0.83 2414 |   -8.49 2161 |  Tennessee Tech
2037  Eva DeChent               =  -0.77      300  |   -0.46 2002 |   -0.31 1933 |   +0.11 1488 |  San Diego St.
2038  Akilah Shelton            =  -0.77      219  |   -1.51 2795 |   +0.74  857 |   -3.16 1729 |  Bethune-Cookman
2039  Angelina Pelayo           =  -0.78      148  |   -0.46 2003 |   -0.31 1939 |  -14.52 2526 |  Wofford
2040  Dylan Philip              =  -0.78      127  |   -0.66 2179 |   -0.12 1712 |   -8.27 2138 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Amelia Raidaveta          =  -0.78       91  |   -0.24 1771 |   -0.54 2157 |   -8.76 2177 |  Nevada
2042  Zaviyana Madison          =  -0.78      174  |   -0.93 2402 |   +0.16 1440 |   -8.79 2182 |  UIW
2043  Tyana Walker              =  -0.78      273  |   -0.50 2034 |   -0.29 1907 |   +1.17 1389 |  Elon
2044  Nicole Melious            =  -0.78      382  |   +0.92  803 |   -1.70 2937 |   +2.02 1319 |  Siena
2045  Diamond Hunter            =  -0.78      114  |   -1.35 2692 |   +0.56 1015 |  -31.58 3094 |  Southern U.
2046  Katelyn Field             =  -0.78      103  |   -0.39 1926 |   -0.40 2030 |   -1.12 1572 |  Oregon St.
2047  Grace O'Gara              =  -0.79      346  |   +0.45 1164 |   -1.24 2724 |   +0.43 1460 |  West Ga.
2048  Taylor Derkack            =  -0.79      128  |   +0.14 1428 |   -0.94 2500 |   -6.50 1996 |  Massachusetts
2049  Isabella Ragone           =  -0.79      106  |   -0.08 1615 |   -0.72 2315 |  +15.15  515 |  Notre Dame
2050  Gabriella Morales         =  -0.80      115  |   -0.62 2142 |   -0.18 1768 |  -10.70 2310 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Zoey Rixter               =  -0.80      165  |   -1.30 2668 |   +0.50 1080 |  -10.31 2281 |  Hampton
2052  Ava Marr                  =  -0.80      240  |   -0.16 1693 |   -0.64 2250 |   +8.26  828 |  Fresno St.
2053  Brooklyn Fely             =  -0.80      270  |   -0.27 1801 |   -0.54 2155 |   -3.89 1793 |  Southern Utah
2054  Catherine Gilwee          =  -0.80      315  |   +1.33  591 |   -2.14 3056 |   -1.02 1562 |  Vermont
2055  Millie Perry              =  -0.81      139  |   +0.01 1538 |   -0.82 2403 |   -6.41 1988 |  Rider
2056  Karris Allen              =  -0.81      318  |   +0.27 1314 |   -1.08 2621 |  -14.76 2540 |  Southeast Mo. St.
2057  Mirembe Twehamye Montanan =  -0.81      257  |   +0.52 1109 |   -1.33 2765 |  -15.08 2564 |  Utah St.
2058  Maeva Fotsa               =  -0.81      118  |   -0.31 1841 |   -0.50 2129 |   -9.49 2231 |  Robert Morris
2059  Taylor Smith              =  -0.82      303  |   -0.04 1589 |   -0.77 2368 |   -0.70 1537 |  Gonzaga
2060  Aysia Hinton              =  -0.82      219  |   -0.67 2190 |   -0.15 1739 |  -24.25 2933 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Laura Molnárová           =  -0.82      119  |   +0.14 1431 |   -0.96 2524 |  -18.94 2733 |  LIU
2062  Jasmine Mckay             =  -0.82      248  |   -0.95 2411 |   +0.13 1469 |   -9.96 2259 |  New Haven
2063  Sophia Pearl              =  -0.82      329  |   +0.32 1274 |   -1.14 2671 |   +6.81  927 |  Furman
2064  Lexi Blue                 =  -0.82      249  |   -0.08 1618 |   -0.75 2341 |   +0.48 1454 |  Northwestern
2065  Maeve McErlane            =  -0.83      109  |   -0.90 2373 |   +0.07 1543 |   +5.94  999 |  Colorado
2066  Tyja Beans                =  -0.83      139  |   +0.20 1384 |   -1.03 2583 |   -9.56 2234 |  Col. of Charleston
2067  Maraja Pass               =  -0.83      167  |   -0.19 1729 |   -0.63 2249 |  -11.86 2379 |  N.C. A&T
2068  Jada Cook                 =  -0.83      171  |   +0.16 1414 |   -0.99 2550 |   -2.89 1710 |  Stony Brook
2069  Reagan Sipla              =  -0.83      292  |   -0.45 1987 |   -0.38 2011 |   -6.18 1966 |  IU Indy
2070  Jayla Williams            =  -0.83      133  |   -1.51 2797 |   +0.68  907 |   -4.83 1861 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Ari Mason                 =  -0.83      141  |   -0.26 1797 |   -0.57 2192 |  -17.51 2676 |  LSU New Orleans
2072  Marley Long               =  -0.83      134  |   -0.32 1847 |   -0.52 2144 |   -3.02 1714 |  William & Mary
2073  Amiyah Donaldson          =  -0.84      114  |   -1.51 2793 |   +0.67  917 |   -8.88 2186 |  Hampton
2074  Shyla Montgomery          =  -0.84      332  |   -1.24 2631 |   +0.40 1182 |   +0.41 1462 |  UAlbany
2075  Zamyra Goode              =  -0.84       96  |   -0.32 1850 |   -0.52 2145 |   -8.08 2121 |  North Ala.
2076  Jovana Spasovski          =  -0.84      179  |   -0.85 2340 |   +0.00 1606 |   -9.25 2217 |  Tarleton St.
2077  Arionna Patterson         =  -0.84      170  |   -0.21 1742 |   -0.64 2251 |   -5.99 1952 |  Louisiana
2078  Savannah McGowan          =  -0.85      133  |   -0.35 1883 |   -0.50 2125 |   -5.62 1923 |  St. Thomas (MN)
2079  Jade Clack                =  -0.85      248  |   -0.59 2111 |   -0.26 1873 |  +11.79  633 |  Tulsa
2080  Kennedy Moore             =  -0.85      131  |   -0.65 2164 |   -0.21 1803 |  -14.93 2548 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Clara Koulibaly           =  -0.85      139  |   -0.68 2205 |   -0.17 1762 |   -3.49 1757 |  Wichita St.
2082  Destiny Robinson          =  -0.86      159  |   -0.46 2004 |   -0.39 2021 |   -4.21 1822 |  Toledo
2083  Sa'lah Hemingway          =  -0.86      233  |   -0.13 1663 |   -0.72 2321 |   -4.48 1838 |  Howard
2084  Kamryn Corporan           =  -0.86      241  |   +0.14 1432 |   -1.00 2562 |   -8.11 2125 |  Jacksonville St.
2085  Ari Turla                 =  -0.86       98  |   +0.03 1529 |   -0.88 2458 |  -10.60 2302 |  FGCU
2086  Dani Guedet               =  -0.86      259  |   -0.18 1704 |   -0.69 2286 |  -10.04 2264 |  Valparaiso
2087  Angel Wilkinson           =  -0.86      225  |   -1.85 2956 |   +0.99  666 |  -13.20 2461 |  Grambling
2088  Aiyanna Culver            =  -0.87      114  |   +0.00 1548 |   -0.87 2446 |   -8.36 2151 |  ULM
2089  Kam'Ren Rhodes            =  -0.87      120  |   +0.07 1484 |   -0.93 2499 |  -13.90 2493 |  Akron
2090  Jaida Redwine             =  -0.87      258  |   -1.24 2636 |   +0.37 1209 |  -12.59 2420 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kayden Clark              =  -0.88      203  |   +0.20 1386 |   -1.08 2614 |  -15.81 2599 |  Le Moyne
2092  Brooklyn Vaughn           =  -0.88      288  |   +0.22 1370 |   -1.10 2632 |   -8.06 2117 |  Loyola Chicago
2093  Breah Franks              =  -0.88      116  |   -0.59 2116 |   -0.29 1914 |  -11.63 2369 |  Queens (NC)
2094  MELONEY.THAMES            =  -0.89      226  |   -0.10 1637 |   -0.79 2376 |   +4.11 1151 |  Southern Miss.
2095  Leyocha Marigney          =  -0.89      137  |   -1.28 2660 |   +0.39 1189 |   -6.94 2026 |  Marshall
2096  Ema Karim                 =  -0.89      240  |   -0.28 1808 |   -0.62 2238 |   -2.76 1699 |  Hofstra
2097  Janna Vogelaar            =  -0.89      281  |   -0.45 1988 |   -0.44 2072 |   -6.04 1957 |  Col. of Charleston
2098  Nuria Ausaverri           =  -0.90      112  |   -0.28 1819 |   -0.61 2232 |   +1.18 1387 |  Boston College
2099  Madison Ayers             =  -0.90      266  |   -0.24 1761 |   -0.67 2270 |  -14.99 2555 |  Southeast Mo. St.
2100  Inieye Oruh               =  -0.90      147  |   -1.21 2612 |   +0.31 1272 |   -6.63 2005 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Teyahna Bond              =  -0.90      155  |   +0.04 1507 |   -0.94 2505 |  -12.43 2409 |  Hawaii
2102  Kylie Marshall            =  -0.90      169  |   -1.48 2771 |   +0.58  998 |   +5.27 1041 |  Southern Miss.
2103  Carly Sweazie             =  -0.90      119  |   -0.51 2043 |   -0.39 2023 |   -2.85 1707 |  NJIT
2104  Idaysia Mercer            =  -0.91      165  |   -0.37 1904 |   -0.54 2159 |  -10.50 2293 |  Longwood
2105  Lucy Aherne               =  -0.91      133  |   -0.54 2071 |   -0.37 1996 |  -14.38 2517 |  Saint Mary's (CA)
2106  Sira Diarra               =  -0.91      103  |   -0.98 2433 |   +0.07 1553 |   -6.02 1954 |  Robert Morris
2107  Teriyah McFadden          =  -0.91      287  |   -1.82 2938 |   +0.90  726 |  -12.06 2390 |  LIU
2108  LAKIARA ALEXANDER         =  -0.91      280  |   -0.65 2165 |   -0.27 1879 |  -10.16 2271 |  Tennessee St.
2109  Evangelia Paulk           =  -0.91      122  |   +0.29 1292 |   -1.21 2706 |   +6.53  945 |  Iowa St.
2110  Mariah Sain               =  -0.91      259  |   -0.51 2048 |   -0.40 2031 |   -3.48 1756 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Mia Davis                 =  -0.92      243  |   -0.18 1713 |   -0.73 2328 |   -6.73 2013 |  Old Dominion
2112  Zyriah Price              =  -0.92      137  |   -0.42 1960 |   -0.50 2120 |   -8.81 2184 |  Hawaii
2113  Kelian Cedano             =  -0.92      235  |   -0.24 1765 |   -0.68 2284 |   -4.62 1845 |  Hofstra
2114  Mame Kane                 =  -0.93      141  |   -1.05 2491 |   +0.13 1474 |  -30.23 3078 |  Texas Southern
2115  Achol Agok                =  -0.93      299  |   -1.56 2819 |   +0.63  941 |   +0.33 1470 |  UMass Lowell
2116  Colleen Besachio          =  -0.93      152  |   -0.71 2234 |   -0.22 1817 |   -7.20 2042 |  Rider
2117  Nika Lokica               =  -0.94      331  |   +0.56 1076 |   -1.49 2855 |   -2.40 1672 |  Purdue Fort Wayne
2118  Khloe Lemon               =  -0.94      221  |   -0.35 1882 |   -0.60 2214 |   -0.40 1524 |  High Point
2119  Parris Parham             =  -0.95      302  |   -1.16 2575 |   +0.22 1374 |   +0.19 1477 |  West Ga.
2120  Kailah Correa             =  -0.95      131  |   -0.71 2231 |   -0.24 1848 |   -1.50 1599 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Isobel Bunyan             =  -0.95      103  |   -1.04 2487 |   +0.09 1521 |   -8.18 2131 |  Montana St.
2122  Kayanna Cox               =  -0.95      198  |   -0.29 1828 |   -0.66 2264 |   -8.25 2136 |  UIW
2123  Anaya Karriem             =  -0.95      153  |   -1.03 2481 |   +0.08 1537 |  -13.00 2448 |  N.C. A&T
2124  Ashlynn Chlarson          =  -0.96      146  |   -0.69 2210 |   -0.27 1882 |   -0.78 1544 |  Grand Canyon
2125  Rory Conboy               =  -0.96      112  |   -0.69 2212 |   -0.27 1883 |  -12.94 2437 |  SIUE
2126  Otaifo Esenabhalu         =  -0.96      202  |   -1.04 2484 |   +0.08 1541 |   -1.47 1594 |  North Texas
2127  Mia Nicastro              =  -0.96      302  |   +0.00 1550 |   -0.96 2521 |   -5.21 1884 |  Western Ill.
2128  Emma Bryant               =  -0.96      118  |   -2.08 3021 |   +1.11  584 |   -4.58 1843 |  Idaho St.
2129  Maria Anais Rodriguez     =  -0.96      219  |   -0.72 2238 |   -0.24 1847 |   -2.68 1693 |  Xavier
2130  Alena Cofield             =  -0.96      139  |   -0.27 1803 |   -0.70 2300 |   -7.28 2048 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Zy Thompson               =  -0.97      128  |   -0.12 1655 |   -0.84 2428 |   -5.82 1940 |  McNeese
2132  Rose Azmoudeh             =  -0.97      275  |   -0.29 1827 |   -0.67 2278 |   -7.14 2038 |  Boston U.
2133  Taylor Barner             =  -0.97      200  |   -0.33 1863 |   -0.64 2252 |   -6.42 1990 |  Providence
2134  Osadebamwen Igbinedion Om =  -0.97      216  |   -1.28 2661 |   +0.32 1264 |  -11.04 2331 |  Valparaiso
2135  Addison Godby             =  -0.97      232  |   -1.75 2899 |   +0.78  826 |  -15.05 2560 |  Stetson
2136  Maddie Fitzpatrick        =  -0.97      383  |   -0.67 2189 |   -0.31 1932 |   -8.60 2169 |  Maine
2137  Va'Nyah Otey              =  -0.98      205  |   -0.60 2120 |   -0.38 2010 |  -12.62 2425 |  Central Conn. St.
2138  April Edwards             =  -0.98      208  |   -0.41 1950 |   -0.57 2187 |   -4.51 1840 |  Howard
2139  Eve Blagrove              =  -0.98      205  |   -0.29 1826 |   -0.69 2287 |  -12.74 2432 |  San Jose St.
2140  Morane Dossou             =  -0.98      198  |   +0.27 1317 |   -1.26 2731 |   -2.79 1702 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Anilys Rolon              =  -0.98      230  |   -0.67 2191 |   -0.32 1945 |   -6.80 2017 |  Col. of Charleston
2142  Hannah Coons              =  -0.98      184  |   +0.56 1077 |   -1.54 2881 |  -16.52 2635 |  Oral Roberts
2143  Keshia Vitalicio          =  -0.99      113  |   -0.42 1955 |   -0.57 2184 |   -7.21 2043 |  Lehigh
2144  Lucia Sotelo Miguez       =  -0.99      106  |   -1.19 2600 |   +0.21 1386 |   -5.60 1919 |  VCU
2145  Tiarna Chambers-Desmond   =  -0.99      142  |   -1.10 2521 |   +0.11 1500 |   -6.29 1978 |  UNC Greensboro
2146  Maci Hess                 =  -0.99       89  |   -1.11 2533 |   +0.12 1481 |  -15.97 2613 |  Utah Tech
2147  Na-kyah Williams          =  -0.99      239  |   -1.18 2585 |   +0.18 1407 |  -11.08 2336 |  Central Conn. St.
2148  Emerald Parker            =  -0.99      266  |   -1.02 2468 |   +0.03 1582 |   +4.82 1081 |  Texas A&M
2149  Audrey Shields            =  -0.99      146  |   -0.55 2075 |   -0.45 2074 |   -8.07 2118 |  Providence
2150  Cam Ward                  =  -1.00      202  |   +0.76  927 |   -1.75 2957 |  -10.26 2278 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Kira-May Filemu           =  -1.00      217  |   -0.60 2119 |   -0.40 2028 |   -6.70 2011 |  CSUN
2152  Sydne Tolbert             =  -1.00      311  |   -0.24 1760 |   -0.76 2355 |   -0.79 1545 |  West Ga.
2153  Jasmine Jordan            =  -1.00      104  |   -0.01 1563 |   -0.98 2545 |   -8.07 2120 |  Arkansas St.
2154  Ari Mercado               =  -1.00       96  |   -1.32 2675 |   +0.32 1261 |   -5.19 1879 |  William & Mary
2155  Sydney-James Desroches    =  -1.00      243  |   -1.01 2461 |   +0.01 1596 |   -2.86 1708 |  ETSU
2156  Gwendlyn McGrew           =  -1.00      228  |   -0.27 1800 |   -0.74 2334 |   -8.88 2187 |  UIW
2157  Amanda Ajobiewe           =  -1.00      258  |   -0.27 1802 |   -0.73 2332 |   +3.38 1214 |  Georgetown
2158  Jasmine Matthews          =  -1.00      187  |   +0.00 1546 |   -1.01 2566 |   -4.43 1833 |  Nicholls
2159  Nadia Bernard             =  -1.00      155  |   -0.80 2304 |   -0.20 1794 |   -7.75 2089 |  CSUN
2160  Dekyra Mitchell           =  -1.00       98  |   -0.23 1759 |   -0.77 2363 |  -24.86 2957 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Cire Worley               =  -1.01      289  |   -0.92 2386 |   -0.09 1687 |  -13.16 2460 |  Norfolk St.
2162  Lauren Wright             =  -1.01      185  |   -0.82 2315 |   -0.19 1784 |   -9.66 2240 |  American
2163  Naomi Wilson              =  -1.01       95  |   -2.01 2997 |   +1.00  662 |  -25.86 2981 |  Merrimack
2164  Rylie Whitehair           =  -1.01      141  |   +0.11 1454 |   -1.12 2658 |  -17.88 2690 |  UTRGV
2165  Camille Nesmith           =  -1.02      127  |   -0.94 2410 |   -0.07 1671 |   +2.21 1301 |  SMU
2166  Ella Mahaffey             =  -1.02      221  |   -0.14 1666 |   -0.89 2461 |  -10.00 2261 |  Colgate
2167  Ava Gugliuzza             =  -1.02      305  |   -0.19 1725 |   -0.83 2417 |   -8.08 2122 |  SIUE
2168  Emilie Beggs              =  -1.02      100  |   +0.34 1263 |   -1.36 2782 |   +0.41 1461 |  San Francisco
2169  Ally Pape                 =  -1.03      156  |   -1.16 2574 |   +0.14 1455 |   -8.46 2159 |  Cornell
2170  Peyton Hoblock            =  -1.03      154  |   -1.10 2520 |   +0.07 1549 |   -0.89 1554 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jada Mills                =  -1.03      137  |   -0.93 2400 |   -0.09 1691 |  -19.28 2747 |  Saint Peter's
2172  Anna McCarn               =  -1.03      129  |   -1.20 2607 |   +0.18 1422 |  -16.31 2628 |  Lindenwood
2173  Grace O'Sullivan          =  -1.03      318  |   +0.37 1235 |   -1.40 2799 |   +1.63 1351 |  Princeton
2174  Milee Smith               =  -1.03      165  |   -0.24 1767 |   -0.80 2378 |   +2.90 1256 |  Dayton
2175  Sravya Janapati           =  -1.03      154  |   -0.37 1902 |   -0.67 2269 |   -7.35 2056 |  Brown
2176  Nina Horvath              =  -1.04      127  |   -1.14 2553 |   +0.11 1502 |   -9.64 2239 |  East Texas A&M
2177  Ruth Banjoko              =  -1.04      195  |   +0.03 1524 |   -1.07 2610 |  -18.91 2731 |  Ark.-Pine Bluff
2178  Chloe Chard Peloquin      =  -1.05      142  |   -0.63 2151 |   -0.42 2046 |  -19.85 2773 |  UT Martin
2179  Clarke Jackson            =  -1.05      269  |   -0.45 1989 |   -0.60 2215 |   -6.02 1953 |  Cornell
2180  JoJo Nworie               =  -1.05      207  |   -0.71 2229 |   -0.35 1976 |  -13.07 2452 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Tracey Bershers           =  -1.05      179  |   +0.06 1491 |   -1.11 2650 |  -10.69 2309 |  Kennesaw St.
2182  Elizabeth Johnson         =  -1.05      185  |   -1.40 2722 |   +0.34 1237 |  -15.05 2561 |  CSU Bakersfield
2183  Jasmine Fearne            =  -1.05      150  |   +0.34 1260 |   -1.39 2796 |  -10.97 2321 |  Wright St.
2184  Kali Fortson              =  -1.06       94  |   -2.36 3099 |   +1.31  480 |   -9.27 2219 |  Bradley
2185  Sara Barhoum              =  -1.06      207  |   -0.36 1895 |   -0.69 2295 |  -15.31 2572 |  Portland St.
2186  Trinity Vance             =  -1.06      271  |   +0.36 1241 |   -1.42 2813 |   -6.33 1979 |  Old Dominion
2187  Molly Mescall             =  -1.06      157  |   -1.77 2912 |   +0.70  890 |   -9.17 2211 |  Canisius
2188  Reese Downey              =  -1.07      362  |   -1.55 2813 |   +0.48 1104 |  -11.34 2353 |  FDU
2189  Olivia Shaughnessy        =  -1.07      165  |   -2.11 3029 |   +1.04  630 |   -6.50 1995 |  Loyola Maryland
2190  Helena Keane              =  -1.07      142  |   -1.07 2506 |   -0.00 1612 |   -0.20 1511 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Kendall Scott             =  -1.07      136  |   -0.51 2049 |   -0.56 2175 |  -15.69 2592 |  Delaware
2192  Tea Cleante               =  -1.07      187  |   -1.63 2841 |   +0.56 1025 |   +6.87  921 |  Kansas St.
2193  Brooklin Dailey           =  -1.08      293  |   -0.84 2338 |   -0.23 1835 |   -5.61 1921 |  Drake
2194  Micaela Carter            =  -1.08      359  |   +0.23 1357 |   -1.31 2758 |  -12.58 2418 |  Kansas City
2195  Kali Barrett              =  -1.08       97  |   -1.46 2759 |   +0.38 1195 |   -1.49 1598 |  Cincinnati
2196  Fabiana Poindujour        =  -1.08      268  |   -0.54 2067 |   -0.54 2158 |   -8.32 2145 |  LIU
2197  Zahra King                =  -1.08      268  |   -0.66 2188 |   -0.41 2042 |   +0.93 1407 |  SMU
2198  Tatum Brown               =  -1.08      192  |   +0.10 1460 |   -1.18 2694 |   -7.51 2069 |  Jacksonville
2199  Klea Kaci                 =  -1.08      151  |   -0.62 2139 |   -0.46 2089 |   -2.26 1658 |  Wichita St.
2200  Aubrey Cook               =  -1.08      106  |   -1.52 2802 |   +0.44 1142 |  -18.06 2694 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Amijah Price              =  -1.08      237  |   -0.02 1566 |   -1.06 2604 |   -4.15 1817 |  Louisiana
2202  Lilah Turnbull            =  -1.09      208  |   -1.97 2982 |   +0.89  738 |  -22.12 2862 |  Central Mich.
2203  Tatiana Collazo           =  -1.09      178  |   -1.55 2814 |   +0.46 1119 |   -5.48 1912 |  UTEP
2204  Jasmine Davis             =  -1.09      261  |   -0.51 2041 |   -0.58 2204 |  -18.20 2703 |  Ark.-Pine Bluff
2205  Madison Williams          =  -1.09      147  |   +0.00 1551 |   -1.09 2628 |  -10.52 2295 |  UIW
2206  Nikola Zdenkova           =  -1.09      111  |   -0.30 1830 |   -0.80 2383 |  -19.36 2755 |  Saint Peter's
2207  Kelyn Johnson             =  -1.09      115  |   -0.19 1720 |   -0.91 2476 |  -18.77 2723 |  Evansville
2208  Savannah Robinson-Holmes  =  -1.10      184  |   -1.38 2716 |   +0.29 1290 |   -6.04 1958 |  UNC Greensboro
2209  Cameron McNamara          =  -1.10      276  |   -0.67 2193 |   -0.43 2061 |   +4.28 1134 |  Bryant
2210  Raven Sims                =  -1.10      232  |   +1.19  663 |   -2.30 3088 |  -13.43 2473 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Isa Grant                 =  -1.10      128  |   +0.57 1066 |   -1.67 2925 |  -11.24 2346 |  Navy
2212  Karis Thomas              =  -1.10      234  |   -0.26 1796 |   -0.84 2426 |   -3.22 1734 |  Purdue Fort Wayne
2213  Madison Hall              =  -1.11       91  |   -0.04 1588 |   -1.07 2606 |   -9.18 2213 |  Vermont
2214  Tyler Edwards             =  -1.11      202  |   -0.65 2173 |   -0.46 2084 |   -7.05 2032 |  Loyola Maryland
2215  Ayianna Johnson           =  -1.11      157  |   -0.22 1752 |   -0.89 2466 |   +4.69 1095 |  Arkansas
2216  Angela Le Faou            =  -1.12      199  |   -0.28 1811 |   -0.84 2423 |  -11.01 2329 |  Loyola Chicago
2217  Rissi Smith               =  -1.12      101  |   -0.01 1557 |   -1.11 2638 |  -21.74 2850 |  Stonehill
2218  Mackenzie Blackford       =  -1.12      290  |   -0.43 1962 |   -0.69 2292 |   -5.21 1883 |  Robert Morris
2219  Jayda Holiman             =  -1.12       95  |   -0.70 2226 |   -0.42 2056 |  -14.43 2523 |  East Carolina
2220  Kyara Champagne           =  -1.13      161  |   +0.06 1494 |   -1.18 2693 |  -25.75 2978 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Skyler Walker             =  -1.13      152  |   -1.40 2719 |   +0.27 1309 |  -21.57 2840 |  Stonehill
2222  Ryann Jennings            =  -1.13      307  |   +0.11 1450 |   -1.24 2723 |   -7.28 2049 |  Lehigh
2223  Ify Nwaobi                =  -1.13      217  |   -1.13 2549 |   +0.00 1602 |   -8.33 2146 |  Liberty
2224  Maddison Krug             =  -1.13      116  |   -1.49 2773 |   +0.36 1221 |  -10.54 2296 |  Lafayette
2225  NiYonna Asbelle           =  -1.13      321  |   -0.99 2444 |   -0.14 1731 |  -13.00 2446 |  UNC Asheville
2226  Ali'a Matavao             =  -1.13      121  |   -1.51 2791 |   +0.37 1206 |   -4.25 1824 |  LMU (CA)
2227  Molly O'Riordan           =  -1.13      270  |   -0.73 2244 |   -0.40 2036 |   -1.09 1569 |  Dayton
2228  Jana Falsdottir           =  -1.13      250  |   -0.49 2030 |   -0.64 2254 |   -6.23 1970 |  Cal St. Fullerton
2229  Jordanna Schrecker        =  -1.13      243  |   -1.64 2846 |   +0.50 1077 |  -10.49 2291 |  Sacred Heart
2230  Jenna Hopp                =  -1.13      162  |   -1.10 2527 |   -0.03 1636 |   -2.55 1683 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Sierra Carson             =  -1.14      170  |   -1.44 2748 |   +0.30 1279 |   -1.37 1583 |  Dartmouth
2232  Delaney Arredondo         =  -1.14      141  |   -1.19 2599 |   +0.05 1563 |  -10.59 2301 |  Nevada
2233  Zanai Barnett-Gay         =  -1.14      333  |   -0.38 1922 |   -0.76 2352 |   -5.96 1951 |  Navy
2234  Aikaterini Sotiria Yfanto =  -1.14      108  |   -0.95 2412 |   -0.19 1783 |  -24.78 2954 |  Georgia St.
2235  MORGAN.COCHRAN            =  -1.14      169  |   -1.98 2987 |   +0.84  773 |  -14.58 2528 |  South Carolina St.
2236  Deborah Ogayemi           =  -1.14      200  |   -1.38 2710 |   +0.23 1361 |   -7.75 2092 |  Sam Houston
2237  Taylor Ross               =  -1.14      157  |   +0.58 1057 |   -1.73 2950 |   -9.37 2223 |  UTSA
2238  Olivia Grgicevich Lassey  =  -1.15      279  |   -0.43 1968 |   -0.71 2312 |   -6.07 1960 |  Manhattan
2239  MG Talle                  =  -1.15      280  |   -0.87 2361 |   -0.28 1898 |   +0.90 1412 |  Dayton
2240  Jayda Queeley             =  -1.15      102  |   -0.78 2278 |   -0.37 2001 |   -1.91 1633 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  London Harvey             =  -1.15      177  |   -1.72 2888 |   +0.57 1004 |  -11.06 2333 |  Longwood
2242  Maliyah Lofton            =  -1.15      209  |   -1.35 2693 |   +0.20 1397 |   +1.39 1362 |  Mercer
2243  Anica Skrivan             =  -1.15       91  |   -0.58 2106 |   -0.57 2194 |  -29.11 3054 |  Charleston So.
2244  Kaylen Reed               =  -1.15      326  |   -0.03 1582 |   -1.12 2656 |   -5.68 1928 |  Western Ill.
2245  Shaila Forman             =  -1.16      250  |   -0.59 2113 |   -0.57 2181 |  -10.15 2270 |  Lamar University
2246  Samari Bankhead           =  -1.16      236  |   +1.30  604 |   -2.45 3111 |   -7.81 2096 |  Seton Hall
2247  Elauni Bennett            =  -1.16      285  |   -0.07 1613 |   -1.08 2623 |  -13.60 2476 |  Kansas City
2248  MD Ntambue                =  -1.16      339  |   -0.85 2351 |   -0.31 1934 |   -9.36 2222 |  Loyola Chicago
2249  Shaneka Campbell          =  -1.16      100  |   +0.31 1277 |   -1.47 2845 |   -1.55 1605 |  Richmond
2250  Lisa Thompson             =  -1.16      212  |   -0.28 1813 |   -0.88 2454 |  -16.53 2636 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Bria Watkins              =  -1.16      276  |   -0.86 2354 |   -0.31 1931 |   -1.86 1631 |  Drexel
2252  Keileen Thompson-Edwards  =  -1.16      105  |   -1.38 2711 |   +0.22 1377 |  -33.73 3112 |  N.C. Central
2253  Anna Hamilton             =  -1.16      255  |   -0.83 2329 |   -0.33 1965 |  -18.51 2715 |  Northern Ky.
2254  Ryiah Wilson              =  -1.17      136  |   -1.36 2699 |   +0.19 1400 |  -10.96 2320 |  Winthrop
2255  Mya Hamilton              =  -1.17      167  |   -0.68 2206 |   -0.49 2112 |   -7.85 2100 |  Winthrop
2256  Tess Wiczek               =  -1.17      216  |   +0.24 1344 |   -1.41 2805 |  -12.80 2433 |  Lipscomb
2257  Carys Roy                 =  -1.17      179  |   -0.32 1854 |   -0.85 2432 |  -17.15 2665 |  Saint Peter's
2258  Tia Bryant                =  -1.18      100  |   -0.48 2014 |   -0.70 2305 |  -22.70 2888 |  Gardner-Webb
2259  Christa Ramos             =  -1.18      100  |   -0.79 2285 |   -0.39 2022 |  -17.58 2678 |  Central Conn. St.
2260  Cici Hernandez            =  -1.18      293  |   +0.16 1407 |   -1.34 2770 |   -7.04 2031 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Kasey Bretones            =  -1.18      280  |   -0.01 1560 |   -1.17 2684 |   -6.37 1983 |  Marist
2262  Charlotte Abraham         =  -1.19      318  |   -1.06 2498 |   -0.13 1722 |   -6.99 2030 |  Washington St.
2263  Alli Carlson              =  -1.19      235  |   -2.23 3064 |   +1.04  633 |   -6.60 2003 |  Western Mich.
2264  Kendall Eddy              =  -1.19      279  |   -0.46 1994 |   -0.74 2333 |   -8.01 2112 |  Holy Cross
2265  Tiana Thompson            =  -1.20      263  |   -0.48 2013 |   -0.72 2317 |   -9.51 2233 |  La Salle
2266  Madison Carlton           =  -1.20      200  |   -0.17 1700 |   -1.03 2582 |   +2.23 1298 |  Houston
2267  Maya Robinson             =  -1.20       97  |   -0.83 2325 |   -0.37 1993 |  -12.41 2407 |  Winthrop
2268  Lara Langermann           =  -1.20      358  |   -0.70 2222 |   -0.50 2124 |   -1.03 1564 |  UAlbany
2269  Kristian Hieskill         =  -1.20      142  |   -0.50 2035 |   -0.70 2303 |  -13.08 2454 |  Tarleton St.
2270  Lexi Sepulveda            =  -1.20      186  |   -0.46 1996 |   -0.74 2337 |  -14.69 2537 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Tiauna King               =  -1.20      207  |   -0.80 2306 |   -0.40 2026 |   -9.67 2241 |  Troy
2272  Jailah Pelly              =  -1.20      274  |   +0.00 1549 |   -1.20 2701 |  -16.86 2653 |  Ark.-Pine Bluff
2273  Milly Sharp               =  -1.20      150  |   -0.33 1869 |   -0.87 2448 |   -2.67 1692 |  Boise St.
2274  Ella Corry                =  -1.20      306  |   +0.14 1429 |   -1.35 2773 |   -8.93 2192 |  Buffalo
2275  Alyssa Bartlett           =  -1.21      182  |   -1.15 2568 |   -0.05 1652 |   -3.83 1790 |  South Dakota
2276  Jadyn Fife                =  -1.22      186  |   -0.51 2042 |   -0.70 2306 |   -8.49 2160 |  East Texas A&M
2277  Savanna Jones             =  -1.22      165  |   -0.70 2223 |   -0.52 2142 |   -3.73 1779 |  Seton Hall
2278  Maddie Moody              =  -1.22      192  |   +0.04 1501 |   -1.26 2732 |   -5.63 1924 |  Marshall
2279  Ni'Rah Clark              =  -1.22      168  |   -0.74 2250 |   -0.48 2104 |  -11.10 2338 |  Eastern Mich.
2280  Jarahle Daniels           =  -1.22      256  |   -1.34 2689 |   +0.12 1482 |   -1.94 1638 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Viktoria Ranisavljevic    =  -1.22      232  |   -0.80 2301 |   -0.42 2054 |   -5.46 1909 |  UAB
2282  Mahaila Harrison          =  -1.22      302  |   -0.01 1561 |   -1.21 2708 |   -8.93 2193 |  Nevada
2283  Shaine Parker             =  -1.23      169  |   -2.05 3005 |   +0.82  791 |  -22.81 2892 |  Southeastern La.
2284  Jalyn Brown               =  -1.23      253  |   +0.39 1218 |   -1.61 2914 |   -2.60 1686 |  UT Arlington
2285  Amany Lopez               =  -1.23      157  |   -1.74 2897 |   +0.52 1065 |  -13.69 2479 |  UNC Asheville
2286  Ellie Taylor              =  -1.23      170  |   -0.10 1636 |   -1.13 2663 |  -15.55 2583 |  Utah Tech
2287  Kitali Youmans            =  -1.23      140  |   -1.23 2630 |   +0.00 1603 |  -17.83 2688 |  Chicago St.
2288  Rachael Chilicki          =  -1.23      189  |   -0.15 1678 |   -1.08 2620 |  -24.11 2929 |  Mount St. Mary's
2289  Taryn Bond                =  -1.23      149  |   -1.22 2620 |   -0.01 1622 |  -12.38 2405 |  Hawaii
2290  KP Parr                   =  -1.23       99  |   -0.47 2010 |   -0.76 2354 |  -31.35 3089 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Faith Acker               =  -1.24      145  |   -0.34 1876 |   -0.90 2470 |  -12.20 2399 |  SFA
2292  Danielle Cameron          =  -1.24      271  |   -0.57 2094 |   -0.68 2280 |   -4.93 1868 |  Youngstown St.
2293  Ugne Sirtautaite          =  -1.25      231  |   -1.25 2639 |   -0.00 1611 |   -3.26 1738 |  Fordham
2294  Breaunna Ward             =  -1.25      131  |   -1.45 2755 |   +0.20 1390 |   -8.42 2157 |  FIU
2295  Laila Tull                =  -1.25      177  |   -1.17 2583 |   -0.08 1673 |  -17.36 2670 |  Gardner-Webb
2296  Gracyn Gilliard           =  -1.25       92  |   -1.06 2499 |   -0.19 1788 |  -19.43 2758 |  Stanford
2297  Molly Driscoll            =  -1.25      258  |   -0.29 1823 |   -0.96 2525 |  -10.44 2287 |  American
2298  Maddie Heiss              =  -1.26      314  |   -0.11 1645 |   -1.15 2675 |  -13.11 2457 |  Wofford
2299  Linda Amaning             =  -1.26      155  |   -1.02 2470 |   -0.24 1849 |   -9.72 2244 |  Central Ark.
2300  Lucy Hood                 =  -1.26      135  |   -0.26 1795 |   -1.00 2560 |   -5.38 1902 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Brooke Murrell            =  -1.26      269  |   -1.10 2523 |   -0.17 1753 |  -14.35 2516 |  Denver
2302  Keandra Koorits           =  -1.27      185  |   -0.25 1782 |   -1.01 2572 |   -1.99 1640 |  Pepperdine
2303  Alejandra Rioja           =  -1.27      146  |   +0.32 1270 |   -1.59 2903 |  -22.83 2893 |  Niagara
2304  Faith Walker              =  -1.27      174  |   -0.25 1774 |   -1.02 2580 |   -9.90 2254 |  Ball St.
2305  Liz Murphy                =  -1.27       88  |   -0.18 1711 |   -1.09 2625 |   -7.59 2080 |  UT Arlington
2306  Asianae Nicholson         =  -1.27      189  |   -1.01 2456 |   -0.27 1881 |  -25.00 2958 |  Alabama A&M
2307  Takeira Ramey             =  -1.27      172  |   -1.56 2816 |   +0.28 1298 |  -10.06 2266 |  Loyola Maryland
2308  Laryn Scott               =  -1.27      220  |   -0.83 2335 |   -0.44 2070 |   -4.12 1816 |  Nicholls
2309  Niylia Wilkins            =  -1.28      147  |   -0.63 2156 |   -0.64 2256 |  -16.87 2654 |  Norfolk St.
2310  Alex Covill               =  -1.28      206  |   -0.54 2073 |   -0.74 2338 |   -9.14 2207 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Chania Price              =  -1.29      238  |   -0.42 1958 |   -0.87 2447 |   -2.63 1688 |  North Texas
2312  Lexi Carnegie             =  -1.29      166  |   -0.71 2227 |   -0.59 2209 |   -1.70 1618 |  Monmouth
2313  Ashley Garner             =  -1.30      238  |   -1.17 2579 |   -0.13 1719 |   -5.03 1871 |  UAB
2314  Rylie Beers               =  -1.30      126  |   -1.12 2535 |   -0.18 1772 |  -14.42 2520 |  Belmont
2315  Sidni Middleton           =  -1.30      247  |   -1.00 2452 |   -0.30 1926 |  -13.02 2450 |  UT Martin
2316  Deborah Orianegbena       =  -1.30      281  |   +0.22 1371 |   -1.52 2866 |  -14.02 2499 |  South Alabama
2317  Destiny Macharia          =  -1.30      116  |   -0.59 2114 |   -0.71 2310 |   +7.15  900 |  Butler
2318  Erin Rodgers              =  -1.30      209  |   -0.81 2311 |   -0.49 2116 |   -9.36 2221 |  Fla. Atlantic
2319  Mani Piljevic             =  -1.30      244  |   -0.49 2028 |   -0.81 2398 |   -8.20 2133 |  Fla. Atlantic
2320  Violet McNece             =  -1.30      249  |   -1.76 2905 |   +0.45 1130 |  -12.41 2408 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Juju Leroux               =  -1.31      273  |   -1.05 2490 |   -0.25 1867 |   -8.91 2189 |  Fla. Atlantic
2322  Callie Levin              =  -1.31      294  |   +0.76  926 |   -2.06 3037 |  -16.75 2646 |  UNI
2323  Allison Clarke            =  -1.31      289  |   +0.59 1054 |   -1.89 2998 |   +1.36 1365 |  LMU (CA)
2324  Caydence Hadley           =  -1.31      326  |   +0.47 1154 |   -1.78 2971 |   +0.48 1455 |  Siena
2325  Jasmine Perry             =  -1.31      210  |   +0.29 1298 |   -1.60 2905 |  -11.40 2356 |  Loyola Chicago
2326  Meghan Murray             =  -1.31      235  |   +0.89  829 |   -2.20 3073 |   -4.07 1810 |  Robert Morris
2327  Allie Roden               =  -1.31       92  |   -0.24 1762 |   -1.08 2615 |   +0.78 1421 |  Colorado St.
2328  Autumn Simon              =  -1.31      132  |   -1.73 2892 |   +0.42 1161 |  -24.27 2935 |  Delaware St.
2329  Rania Curry               =  -1.31      146  |   -0.54 2072 |   -0.77 2365 |  -13.76 2486 |  N.C. A&T
2330  Sanyiah Littlejohn        =  -1.32      128  |   +0.13 1441 |   -1.45 2833 |  -12.52 2415 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Amaya Robinson            =  -1.32      143  |   +0.91  812 |   -2.23 3077 |   -3.05 1719 |  Duquesne
2332  Kimora Smith              =  -1.32      124  |   -1.01 2459 |   -0.31 1938 |  -16.76 2648 |  South Carolina St.
2333  Payton Dulin              =  -1.32      195  |   -0.31 1843 |   -1.01 2570 |  -12.61 2423 |  Quinnipiac
2334  Riley Stack               =  -1.33      262  |   +0.92  805 |   -2.24 3082 |   -8.40 2155 |  Old Dominion
2335  Uliana Doronina           =  -1.33       91  |   -0.22 1749 |   -1.11 2639 |  -18.00 2692 |  Quinnipiac
2336  Nina Klep                 =  -1.33       98  |   -0.70 2219 |   -0.63 2248 |  -16.76 2650 |  Saint Mary's (CA)
2337  Kiyah Lewis               =  -1.33      118  |   -0.83 2324 |   -0.50 2128 |   -3.03 1716 |  Ga. Southern
2338  Evelyn Freeman            =  -1.33      176  |   -0.22 1748 |   -1.11 2648 |  -10.75 2313 |  Tennessee Tech
2339  Averie Harding            =  -1.33      160  |   +0.08 1478 |   -1.41 2803 |   -2.08 1646 |  New Hampshire
2340  Raimi McCrary             =  -1.33      101  |   +0.17 1402 |   -1.50 2860 |   +0.01 1496 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Alahnna Simpson           =  -1.34      207  |   -0.54 2065 |   -0.80 2391 |  -18.27 2705 |  Eastern Ill.
2342  Allison Schwertner        =  -1.34      244  |   -0.64 2159 |   -0.70 2307 |   -7.82 2099 |  Boston U.
2343  Azalia Hoover             =  -1.34      103  |   -0.57 2092 |   -0.78 2370 |  -24.50 2941 |  Grambling
2344  Olivia Owens              =  -1.35      247  |   -0.29 1821 |   -1.06 2602 |   -3.12 1726 |  San Diego
2345  Zhen Verburgt             =  -1.35      226  |   -0.96 2424 |   -0.38 2013 |  -10.72 2312 |  Ball St.
2346  Kourtney Grossman         =  -1.35      217  |   -0.43 1967 |   -0.91 2481 |   -1.24 1577 |  Eastern Wash.
2347  Bojana Radnjic            =  -1.35      221  |   -1.77 2917 |   +0.43 1158 |   -1.11 1571 |  Idaho St.
2348  Taylor Spencer            =  -1.35       90  |   -0.07 1608 |   -1.28 2738 |  -13.22 2462 |  Sam Houston
2349  Teaira Kelley             =  -1.35      327  |   -0.41 1948 |   -0.94 2502 |  -10.72 2311 |  New Haven
2350  Esther Kursite            =  -1.35      191  |   -1.08 2512 |   -0.28 1901 |  -15.06 2562 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Khloe Miller              =  -1.35      163  |   -0.54 2064 |   -0.82 2401 |   -5.94 1950 |  Temple
2352  Emma Heaney               =  -1.36      129  |   -1.40 2726 |   +0.05 1564 |  -10.17 2272 |  Lafayette
2353  Kaylyn Lelie              =  -1.36      137  |   -1.01 2457 |   -0.35 1980 |  -25.85 2980 |  Bellarmine
2354  Halle Dolliver            =  -1.37      318  |   +0.02 1531 |   -1.39 2793 |  -10.97 2322 |  Omaha
2355  Skylar White              =  -1.37       88  |   -1.19 2601 |   -0.18 1767 |  -29.90 3070 |  Alabama A&M
2356  Ta'Niyah Davis            =  -1.37      120  |   +0.21 1377 |   -1.58 2898 |  -10.96 2319 |  Arkansas St.
2357  Norah Moo                 =  -1.37      260  |   -0.55 2078 |   -0.82 2404 |   -7.23 2045 |  UNLV
2358  Giselle Eke               =  -1.38      113  |   +0.07 1483 |   -1.45 2830 |  -16.69 2645 |  West Florida
2359  Nia Coleman               =  -1.38      291  |   -0.40 1936 |   -0.98 2546 |  -11.03 2330 |  West Florida
2360  Makiah Asidanya           =  -1.38      132  |   -1.19 2596 |   -0.19 1785 |   -4.81 1858 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Elana Weisman             =  -1.38      267  |   -0.61 2134 |   -0.77 2364 |   -4.07 1808 |  Bucknell
2362  Samiya Jones              =  -1.39      142  |   -0.56 2083 |   -0.83 2409 |  -11.30 2347 |  Belmont
2363  Mylee Guinn               =  -1.39      132  |   -1.63 2839 |   +0.24 1342 |   +6.41  961 |  Rice
2364  Noa Lopez Tallon          =  -1.39      217  |   -0.68 2199 |   -0.71 2309 |   -5.23 1889 |  UAlbany
2365  Alex Brown                =  -1.39      121  |   -1.22 2618 |   -0.17 1761 |   -5.24 1890 |  Stony Brook
2366  Presly Samz               =  -1.39      151  |   -1.08 2513 |   -0.31 1936 |  -16.37 2630 |  Lipscomb
2367  Paula Pique               =  -1.39      362  |   -0.41 1951 |   -0.98 2536 |   -2.30 1662 |  Cleveland St.
2368  Katie Duncan              =  -1.39      184  |   -0.63 2149 |   -0.76 2358 |  -11.12 2339 |  New Mexico
2369  Rhianna Battles           =  -1.39      142  |   -1.17 2577 |   -0.23 1831 |  -15.64 2590 |  Jackson St.
2370  Tabi Clark                =  -1.39      150  |   -1.86 2958 |   +0.46 1120 |   -8.14 2127 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Olivia Flynn              =  -1.40      215  |   -0.15 1680 |   -1.25 2726 |   -7.41 2060 |  IU Indy
2372  Matilde Motta             =  -1.40      185  |   -1.49 2774 |   +0.09 1529 |  -16.10 2622 |  McNeese
2373  Susan Fahnbulleh          =  -1.40      207  |   -0.91 2385 |   -0.49 2115 |  -22.88 2895 |  Southeastern La.
2374  Riley Smith               =  -1.41       96  |   -1.68 2874 |   +0.28 1304 |  -27.19 3011 |  Central Mich.
2375  Wesleigh Fergsuon         =  -1.41      147  |   -0.12 1649 |   -1.29 2745 |  -21.49 2838 |  Mount St. Mary's
2376  Aminata Sowe              =  -1.41      277  |   -0.85 2344 |   -0.56 2178 |   -3.70 1774 |  Louisiana
2377  Maci Rhoades              =  -1.41      172  |   -0.66 2185 |   -0.75 2342 |  -15.33 2573 |  Valparaiso
2378  Jessica Wangolo           =  -1.42      135  |   -0.65 2166 |   -0.77 2362 |  -20.31 2788 |  Le Moyne
2379  Mylee Stiefel             =  -1.42      147  |   -0.82 2318 |   -0.61 2220 |  -11.09 2337 |  Western Ill.
2380  Gloria Tony               =  -1.42      216  |   -1.20 2605 |   -0.22 1822 |   -6.89 2023 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ella Averill              =  -1.43      174  |   -1.42 2738 |   -0.00 1613 |   -3.83 1788 |  Fordham
2382  Jalei Pillow              =  -1.43      230  |   +0.18 1392 |   -1.61 2912 |   -9.43 2225 |  FGCU
2383  Amerie Flowers            =  -1.43      199  |   -0.47 2006 |   -0.97 2526 |   -7.66 2083 |  Indiana St.
2384  Siena Guttadauro          =  -1.44      215  |   +0.68  981 |   -2.12 3051 |   -6.51 1997 |  Weber St.
2385  Kenaya Klintman           =  -1.44      290  |   -0.90 2375 |   -0.54 2160 |  -16.00 2616 |  Georgia St.
2386  Erika Mace                =  -1.44      331  |   -0.83 2332 |   -0.61 2226 |  -11.00 2326 |  San Jose St.
2387  Valerie Norwood           =  -1.44      114  |   -1.25 2640 |   -0.19 1786 |  -13.41 2470 |  New Mexico
2388  Kaila Francis             =  -1.44      135  |   -1.66 2858 |   +0.22 1367 |  -13.46 2474 |  Colgate
2389  Nal'La Bennett            =  -1.45      261  |   -1.77 2911 |   +0.32 1256 |  -11.67 2370 |  Longwood
2390  Tali Fa'i                 =  -1.45      132  |   -1.37 2707 |   -0.07 1672 |   -2.79 1701 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Laura Di Stefano          =  -1.45      158  |   -1.58 2824 |   +0.13 1465 |   +8.16  835 |  Tulsa
2392  Mya Zaccagnini            =  -1.46      148  |   +0.22 1373 |   -1.68 2927 |  -12.14 2394 |  Iona
2393  Constanza Aravena         =  -1.47      179  |   -1.15 2567 |   -0.31 1941 |  -12.69 2429 |  Valparaiso
2394  Kendall Lacoste           =  -1.47      130  |   -0.82 2314 |   -0.65 2261 |  -15.40 2575 |  West Florida
2395  Jazlyn Powell             =  -1.47       88  |   -0.60 2123 |   -0.87 2445 |  -21.41 2833 |  Lindenwood
2396  Chelsea Dike              =  -1.47       93  |   -1.14 2556 |   -0.33 1958 |  -15.65 2591 |  East Carolina
2397  Carley Hamilton           =  -1.47      132  |   -0.11 1642 |   -1.37 2787 |  -21.52 2839 |  McNeese
2398  Maleyni Tolliver          =  -1.48      180  |   -0.49 2031 |   -0.98 2543 |  -15.82 2602 |  San Jose St.
2399  Ebba Zalamans             =  -1.48      178  |   -0.30 1836 |   -1.17 2685 |  -14.61 2531 |  West Florida
2400  Jessica Borders           =  -1.48      100  |   -0.79 2282 |   -0.69 2293 |  -21.70 2849 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Nevaeh Williams           =  -1.48      190  |   -1.54 2811 |   +0.06 1556 |  -20.91 2810 |  Central Mich.
2402  Lexi Primus               =  -1.49      257  |   -0.37 1900 |   -1.12 2655 |  -14.00 2497 |  Lipscomb
2403  Tamia King                =  -1.49       89  |   -0.17 1702 |   -1.32 2760 |   +0.44 1458 |  Houston
2404  Alanah Pooler             =  -1.49      189  |   -0.96 2421 |   -0.53 2153 |  -13.91 2494 |  Alabama St.
2405  Macy Wike                 =  -1.49      113  |   +0.04 1512 |   -1.53 2876 |   -7.23 2046 |  USC Upstate
2406  Tasha Chudy               =  -1.49      164  |   +0.28 1308 |   -1.77 2969 |  -14.05 2500 |  Lafayette
2407  Talia Kemp                =  -1.50      262  |   -0.83 2322 |   -0.67 2273 |  -13.73 2482 |  Little Rock
2408  Leyla Minor               =  -1.50      216  |   -1.24 2633 |   -0.26 1869 |   -6.66 2007 |  UNC Greensboro
2409  Alondra Lizama            =  -1.50      102  |   -0.14 1667 |   -1.36 2784 |  -26.54 2994 |  Northern Ariz.
2410  Mya Cotto                 =  -1.50      280  |   -1.63 2843 |   +0.14 1459 |  -13.00 2447 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Mimi Moon                 =  -1.50      104  |   -0.99 2445 |   -0.51 2137 |  -11.86 2378 |  Cal St. Fullerton
2412  Shariah Baynes            =  -1.50      199  |   -0.93 2401 |   -0.57 2186 |   +0.68 1435 |  UMBC
2413  Summer Faleafa            =  -1.50      226  |   -1.55 2815 |   +0.05 1562 |  -10.08 2267 |  ULM
2414  Malohni Warren            =  -1.50      167  |   -1.09 2518 |   -0.41 2043 |  -17.16 2666 |  CSU Bakersfield
2415  Anyra Wilson              =  -1.51      286  |   -1.13 2544 |   -0.38 2008 |   -4.82 1860 |  Nicholls
2416  Londyn Walker             =  -1.51      219  |   -1.39 2718 |   -0.12 1714 |  -14.14 2505 |  Alabama St.
2417  Mya Skoff                 =  -1.51      353  |   -0.19 1721 |   -1.32 2764 |   -9.22 2215 |  Omaha
2418  Noelia Mourino            =  -1.51      145  |   -0.97 2432 |   -0.54 2165 |   -1.84 1628 |  San Francisco
2419  Meg Lucas                 =  -1.52      347  |   -0.55 2076 |   -0.97 2527 |   -9.25 2218 |  Buffalo
2420  Emma Kirby                =  -1.52      242  |   -1.30 2672 |   -0.22 1812 |  -10.76 2315 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Grecia Ferrer Leal        =  -1.53      311  |   -2.58 3122 |   +1.05  623 |   -4.60 1844 |  FIU
2422  Sydnie Rodriguez          =  -1.53      255  |   -0.79 2289 |   -0.74 2335 |  -11.61 2368 |  San Jose St.
2423  Tyra Robinson             =  -1.53      151  |   -1.32 2676 |   -0.21 1809 |  -11.48 2360 |  SIUE
2424  Inés Monteagudo           =  -1.53      133  |   +0.06 1489 |   -1.59 2904 |  -12.61 2422 |  Boston U.
2425  Alma Rashelbach           =  -1.53      132  |   -2.09 3024 |   +0.56 1018 |  -24.30 2936 |  Northern Ky.
2426  Finley Kennedy            =  -1.53      268  |   -0.78 2276 |   -0.75 2346 |  -12.58 2419 |  West Florida
2427  Yolanda Floyd             =  -1.53      204  |   -0.62 2141 |   -0.92 2483 |  -16.54 2637 |  Presbyterian
2428  Lauren Gerken             =  -1.53      331  |   -0.04 1585 |   -1.50 2856 |   -3.29 1739 |  Bowling Green
2429  Zia-Daye Anderson         =  -1.53      311  |   +0.22 1367 |   -1.76 2962 |   -3.72 1777 |  Boise St.
2430  Graecyn Parahi            =  -1.54      205  |   -1.21 2613 |   -0.33 1957 |  -14.91 2547 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Amiyah Ferguson           =  -1.54      186  |   -2.31 3083 |   +0.77  833 |   -2.45 1676 |  Bethune-Cookman
2432  Devyn Quigley             =  -1.54      360  |   +0.33 1268 |   -1.87 2994 |  -17.78 2684 |  Penn St.
2433  Emmanuelle Kaldjob        =  -1.54      158  |   -0.85 2349 |   -0.69 2288 |  -24.56 2944 |  Chicago St.
2434  Mackenzie Mori            =  -1.55       94  |   -1.02 2474 |   -0.53 2150 |  -20.74 2801 |  Maine
2435  Mecca Alexander           =  -1.55      121  |   -0.99 2448 |   -0.56 2176 |  -23.80 2922 |  Cal Poly
2436  Laia Izquierdo Altimira   =  -1.55      204  |   -1.77 2914 |   +0.22 1370 |   -6.33 1980 |  Manhattan
2437  Braylee Winfrey           =  -1.56      232  |   -0.52 2051 |   -1.04 2593 |  -11.72 2375 |  SFA
2438  Kristina Rakotobe         =  -1.56      202  |   -1.00 2451 |   -0.56 2177 |   -7.37 2058 |  UNC Greensboro
2439  Olivia Austin             =  -1.56      213  |   -2.28 3079 |   +0.72  873 |   -1.77 1621 |  Dartmouth
2440  Ryan Oldaker              =  -1.56      218  |   -1.36 2701 |   -0.20 1796 |   -8.51 2163 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Anna Lassan               =  -1.57      136  |   -0.71 2235 |   -0.85 2437 |  -10.66 2304 |  Detroit Mercy
2442  Amina Traore              =  -1.57      292  |   -0.57 2097 |   -1.00 2563 |   -1.58 1606 |  Marquette
2443  Elise Hill                =  -1.57      183  |   -2.07 3017 |   +0.50 1083 |   -3.57 1762 |  SMU
2444  Jenna Twedt               =  -1.57      209  |   +0.24 1346 |   -1.81 2979 |  -21.21 2824 |  UNI
2445  Jayci Allen               =  -1.57      303  |   -0.61 2132 |   -0.96 2520 |   -4.25 1823 |  Indiana St.
2446  Kaylani Polk              =  -1.57      195  |   -0.65 2167 |   -0.93 2490 |  -15.99 2615 |  UC Riverside
2447  Madison Davis             =  -1.58      282  |   -0.35 1884 |   -1.23 2716 |   -5.88 1944 |  Western Ill.
2448  Fantasia James            =  -1.58      178  |   -1.52 2800 |   -0.06 1660 |  -10.26 2277 |  FIU
2449  Desi Taylor               =  -1.58      205  |   -1.00 2455 |   -0.57 2196 |  -20.40 2791 |  UMES
2450  Laniah Davis              =  -1.58      141  |   -1.32 2678 |   -0.26 1872 |  -12.26 2402 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Madison Bob               =  -1.58      212  |   -0.24 1769 |   -1.34 2768 |   -3.68 1772 |  George Mason
2452  Abby Duchscherer          =  -1.58      120  |   -0.48 2024 |   -1.10 2635 |  -19.12 2741 |  North Dakota
2453  Audrey Bhesania           =  -1.58      186  |   -1.25 2641 |   -0.33 1967 |  -14.83 2543 |  Saint Mary's (CA)
2454  Mathis Dritz              =  -1.59       92  |   -0.92 2389 |   -0.66 2267 |  -10.41 2285 |  Columbia
2455  Brenae Jones-Grant        =  -1.59      215  |   -1.35 2695 |   -0.23 1838 |  -12.98 2443 |  Queens (NC)
2456  Gentry Baldwin            =  -1.59      383  |   -0.23 1757 |   -1.36 2779 |  -16.62 2639 |  Oral Roberts
2457  Carley Voce               =  -1.59       95  |   -1.37 2705 |   -0.22 1820 |  -17.81 2685 |  Lafayette
2458  Sini Luukkonen            =  -1.59      277  |   -0.31 1844 |   -1.28 2737 |  -15.01 2557 |  Kent St.
2459  Erin Edmonds              =  -1.59      280  |   -1.01 2465 |   -0.58 2198 |   +0.91 1409 |  New Hampshire
2460  Audrey Chen               =  -1.59      196  |   -0.66 2186 |   -0.93 2495 |   -9.98 2260 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Petra Bozan               =  -1.59      323  |   -0.32 1851 |   -1.27 2736 |  -17.04 2659 |  Penn St.
2462  Cassidy Gladney           =  -1.60      189  |   -0.47 2009 |   -1.12 2660 |  -15.07 2563 |  Jackson St.
2463  Liv Blomkvist             =  -1.60      192  |   -1.13 2545 |   -0.47 2100 |  -14.81 2542 |  Wyoming
2464  Diana Szakolczi           =  -1.60      227  |   -0.69 2209 |   -0.92 2482 |  -22.30 2875 |  Southeastern La.
2465  Emily Monson              =  -1.61      232  |   -0.48 2021 |   -1.13 2664 |  -10.20 2274 |  Jacksonville St.
2466  Keira Hudson              =  -1.61      206  |   -1.45 2753 |   -0.16 1747 |   -5.70 1932 |  USC Upstate
2467  Lena Walz                 =  -1.61      285  |   -1.43 2744 |   -0.18 1771 |   -7.77 2094 |  Mercyhurst
2468  Anya George               =  -1.61      272  |   -1.69 2880 |   +0.08 1538 |  -20.02 2777 |  Coppin St.
2469  Kayla Lee                 =  -1.61      117  |   -0.78 2277 |   -0.83 2421 |  -10.29 2280 |  Bethune-Cookman
2470  Lilly Thomas              =  -1.61      240  |   +0.42 1194 |   -2.03 3029 |  -12.96 2442 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Juliana Aragon            =  -1.62      269  |   +0.57 1067 |   -2.18 3071 |   -6.40 1985 |  Cal St. Fullerton
2472  Riley Milausnic           =  -1.62      113  |   -1.61 2834 |   -0.01 1617 |  -18.15 2699 |  UNC Asheville
2473  Kayla Solomon             =  -1.62      299  |   -1.24 2634 |   -0.38 2015 |   -1.58 1607 |  UMass Lowell
2474  Taylor Johnson            =  -1.62      134  |   -1.01 2463 |   -0.61 2236 |  -23.77 2921 |  Central Mich.
2475  Denika Lightbourne        =  -1.63      256  |   -0.65 2171 |   -0.98 2537 |   -8.19 2132 |  FGCU
2476  Addison Klosterbuer       =  -1.63      174  |   -1.02 2473 |   -0.60 2219 |  -14.90 2546 |  North Dakota
2477  Anna Campanelli           =  -1.63      176  |   -2.10 3026 |   +0.47 1113 |  -18.76 2722 |  Kent St.
2478  Kamora Morgan             =  -1.63      244  |   -1.03 2476 |   -0.61 2228 |  -15.84 2603 |  Morehead St.
2479  Anna Becker               =  -1.64      314  |   -1.05 2493 |   -0.58 2199 |   -7.31 2053 |  Drake
2480  Erica Hall                =  -1.64      254  |   -0.04 1586 |   -1.60 2906 |  -11.01 2328 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kimora Berry              =  -1.64      122  |   -0.64 2160 |   -1.00 2561 |  -20.88 2808 |  Niagara
2482  Laynee Torres-Kahapea     =  -1.64      299  |   -0.88 2365 |   -0.75 2348 |  -15.76 2596 |  Portland St.
2483  Hannah Moss               =  -1.64      179  |   -0.44 1977 |   -1.20 2698 |   -2.66 1691 |  Western Caro.
2484  Hailey Jackson            =  -1.64      302  |   -0.21 1744 |   -1.43 2819 |   -4.45 1835 |  UAB
2485  Hailee Brennen            =  -1.65       99  |   -0.83 2331 |   -0.81 2400 |  -13.11 2456 |  IU Indy
2486  Dakota Alston             =  -1.65       96  |   -1.16 2573 |   -0.49 2114 |  -29.48 3062 |  Morgan St.
2487  Jameela James             =  -1.65      125  |   -0.96 2420 |   -0.69 2290 |   -7.76 2093 |  Saint Louis
2488  N'Kiyah Burge             =  -1.65      108  |   -0.94 2407 |   -0.71 2308 |  -18.05 2693 |  UIW
2489  Hana Abdel Aal            =  -1.65      204  |   -0.63 2152 |   -1.02 2578 |  -24.56 2942 |  Bellarmine
2490  Eva Love                  =  -1.65      152  |   -1.19 2591 |   -0.47 2096 |   -4.39 1830 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Nykira Arrington          =  -1.66      126  |   -1.42 2740 |   -0.23 1836 |  -16.63 2643 |  Queens (NC)
2492  Makayla Minshall          =  -1.66      189  |   -0.68 2204 |   -0.97 2534 |  -16.88 2655 |  Queens (NC)
2493  Carlotta Cocuzza          =  -1.66      164  |   -0.65 2174 |   -1.01 2569 |   -9.76 2247 |  CSUN
2494  Kiera Neal                =  -1.66      143  |   -1.16 2576 |   -0.50 2126 |   -7.19 2041 |  Bethune-Cookman
2495  Olivia Smith              =  -1.67      308  |   -1.26 2651 |   -0.40 2037 |   -8.09 2123 |  IU Indy
2496  Megan Campbell            =  -1.67      140  |   +0.43 1179 |   -2.10 3046 |  -13.42 2471 |  Wright St.
2497  Mason Borcherding         =  -1.67      134  |   -0.84 2337 |   -0.83 2405 |   -8.34 2148 |  Boise St.
2498  Senoj Jones               =  -1.68      280  |   -1.77 2916 |   +0.10 1515 |  -12.52 2416 |  Little Rock
2499  Kate McGinnis             =  -1.68      169  |   +0.04 1504 |   -1.72 2944 |  -12.18 2396 |  Belmont
2500  Jolie Bonderer            =  -1.68      203  |   -1.86 2959 |   +0.18 1405 |  -20.55 2796 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Zoe Mesuch                =  -1.68      393  |   +0.41 1196 |   -2.10 3045 |   -7.52 2072 |  Navy
2502  Jizelle James             =  -1.68      130  |   -2.07 3016 |   +0.38 1193 |  -13.77 2487 |  Norfolk St.
2503  Paula Acin                =  -1.68      144  |   -2.17 3047 |   +0.49 1096 |  -10.05 2265 |  FIU
2504  Charlese McClendon        =  -1.69      200  |   -1.15 2566 |   -0.53 2154 |  -14.58 2529 |  Alabama St.
2505  Nyaluak Dak               =  -1.69      157  |   -0.83 2327 |   -0.86 2440 |  -15.23 2570 |  Omaha
2506  Payton Rechlicz           =  -1.69      379  |   -0.69 2216 |   -1.00 2564 |   -7.94 2104 |  Milwaukee
2507  Missy Nuku                =  -1.69      221  |   -2.26 3075 |   +0.56 1011 |  -12.51 2414 |  Sacred Heart
2508  Cristina Jones            =  -1.69      322  |   -0.28 1809 |   -1.42 2808 |   -3.51 1759 |  Seattle U
2509  Haya Abdel Aal            =  -1.70      122  |   -1.45 2754 |   -0.25 1856 |  -28.66 3042 |  Bellarmine
2510  Ashari Cassell            =  -1.70      164  |   -0.41 1944 |   -1.29 2750 |  -10.98 2323 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Julia Hall                =  -1.70      270  |   -0.46 1995 |   -1.25 2727 |   -8.62 2170 |  IU Indy
2512  Rosalie Mercille          =  -1.71      314  |   -0.19 1719 |   -1.52 2868 |  -10.91 2317 |  Loyola Chicago
2513  Elizaveta Filchagina      =  -1.71      106  |   -0.50 2036 |   -1.21 2705 |  -16.05 2618 |  Washington St.
2514  Kailey Starks             =  -1.71      230  |   -0.54 2070 |   -1.17 2681 |   -9.10 2204 |  Western Mich.
2515  Stephanie Utomi           =  -1.71      299  |   -1.46 2761 |   -0.25 1859 |   -5.28 1894 |  Detroit Mercy
2516  Kayla Stidham             =  -1.71      133  |   -1.22 2621 |   -0.49 2119 |   -6.56 1999 |  Bowling Green
2517  Meegan Fahy               =  -1.72      266  |   -0.76 2265 |   -0.95 2513 |   -3.91 1796 |  Purdue Fort Wayne
2518  Dylan Swindle             =  -1.72      264  |   +0.21 1374 |   -1.93 3009 |   -7.43 2062 |  Cal St. Fullerton
2519  Kamrah Banks              =  -1.72      129  |   -1.51 2789 |   -0.22 1814 |  -23.56 2915 |  Penn St.
2520  Leila Nunez               =  -1.73      342  |   -1.16 2571 |   -0.57 2191 |  -11.90 2382 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Madeline Gibbs            =  -1.73      148  |   +0.05 1500 |   -1.77 2968 |   -5.12 1875 |  Eastern Wash.
2522  Carla Baguda              =  -1.73      116  |   -1.54 2808 |   -0.19 1781 |  -20.74 2800 |  Samford
2523  Mya Crawford              =  -1.73      282  |   -1.13 2547 |   -0.61 2222 |   -9.59 2236 |  Drake
2524  Liana Salamone            =  -1.74      326  |   -1.36 2703 |   -0.37 2006 |  -12.23 2401 |  Central Conn. St.
2525  Aaliyah Gayles            =  -1.74      278  |   -0.34 1873 |   -1.40 2800 |  -19.26 2743 |  Utah St.
2526  Zoe Richardson            =  -1.74      113  |   -1.76 2907 |   +0.02 1586 |  -12.48 2410 |  USC Upstate
2527  Ashley Buragas            =  -1.74      249  |   -0.83 2323 |   -0.91 2480 |  -18.51 2714 |  Le Moyne
2528  Mildred Dibua             =  -1.74      262  |   -0.93 2403 |   -0.81 2395 |   -6.75 2016 |  East Carolina
2529  Kendall Mosley            =  -1.74       94  |   -1.06 2502 |   -0.68 2281 |  -12.96 2440 |  North Texas
2530  Makylah Moore             =  -1.74      289  |   -0.37 1898 |   -1.38 2790 |  -18.85 2727 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Monica Williams           =  -1.75      179  |   -2.26 3076 |   +0.52 1061 |  -10.11 2269 |  Ohio
2532  Taler Thornton            =  -1.75      201  |   -1.15 2559 |   -0.60 2217 |  -15.00 2556 |  Jackson St.
2533  Meioshe Mason             =  -1.75      192  |   -0.69 2213 |   -1.06 2600 |  -18.50 2712 |  Eastern Ill.
2534  Ashanti Dias              =  -1.75      189  |   -0.67 2197 |   -1.07 2611 |  -21.02 2817 |  Long Beach St.
2535  Jordan Meulemans          =  -1.75      301  |   -0.01 1558 |   -1.74 2953 |   -5.31 1898 |  Marquette
2536  Taliah Martin             =  -1.75      106  |   -1.06 2495 |   -0.70 2301 |  -19.95 2776 |  Troy
2537  Peyton Bradley            =  -1.75      247  |   -0.30 1833 |   -1.46 2838 |   -6.47 1992 |  UAB
2538  Genesis Harris            =  -1.76      195  |   -2.24 3068 |   +0.49 1097 |  -15.18 2568 |  Tennessee St.
2539  Sophie Alexander          =  -1.76      104  |   -1.86 2960 |   +0.10 1505 |   -9.94 2256 |  Bowling Green
2540  Aina Perez Mesquida       =  -1.76      198  |   -1.32 2679 |   -0.44 2069 |   -8.06 2116 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Kateri Poole              =  -1.77      172  |   -0.97 2431 |   -0.80 2379 |   +3.74 1182 |  Arkansas
2542  Karly Fischer             =  -1.77      213  |   -1.45 2756 |   -0.32 1949 |   -9.88 2252 |  Marist
2543  Samaria Taylor            =  -1.77       94  |   -1.39 2717 |   -0.38 2014 |  -29.26 3058 |  Morehead St.
2544  Maya Zilbershlag          =  -1.78      148  |   -1.03 2477 |   -0.75 2343 |   -1.52 1601 |  Purdue
2545  Lily Espelet              =  -1.78      267  |   -0.80 2295 |   -0.98 2547 |  -14.69 2538 |  UT Martin
2546  Paulina Reichenauer       =  -1.78      102  |   -1.26 2647 |   -0.53 2148 |  -18.86 2728 |  Queens (NC)
2547  Anise Geiger              =  -1.78      155  |   +0.56 1070 |   -2.35 3102 |  -30.62 3081 |  Delaware St.
2548  Yonta Vaughn              =  -1.79      280  |   -0.44 1970 |   -1.35 2775 |  -29.05 3052 |  Morgan St.
2549  Zoie Lofton               =  -1.79       94  |   -1.30 2666 |   -0.49 2117 |  -28.26 3034 |  Stetson
2550  Rebecca Moors             =  -1.79      231  |   -0.34 1880 |   -1.45 2829 |  -11.23 2345 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Somah Kamara              =  -1.80      379  |   -0.67 2195 |   -1.12 2659 |  -13.40 2469 |  Tennessee St.
2552  Page Greenburg            =  -1.80      168  |   -0.79 2291 |   -1.01 2567 |   -9.18 2212 |  Robert Morris
2553  Charlotte Adams-Lopez     =  -1.80      323  |   -0.32 1849 |   -1.48 2847 |   -6.35 1982 |  Brown
2554  Liem Bastekar             =  -1.80       88  |   -1.19 2594 |   -0.61 2234 |  -29.75 3065 |  Niagara
2555  Keiryn McGuff             =  -1.80       93  |   -0.99 2449 |   -0.81 2394 |   -6.28 1976 |  San Francisco
2556  Naiya Carney              =  -1.80      174  |   -2.29 3080 |   +0.49 1095 |  -18.91 2729 |  A&M-Corpus Christi
2557  Dru Carlton               =  -1.80      265  |   +1.05  727 |   -2.86 3145 |  -23.07 2898 |  Morgan St.
2558  Monet Witherspoon         =  -1.80       87  |   -1.08 2514 |   -0.72 2314 |  -14.67 2535 |  Brown
2559  Pearson McVay             =  -1.81      114  |   -1.76 2908 |   -0.05 1644 |  -22.22 2871 |  Little Rock
2560  Ava Lamonica              =  -1.81      379  |   -1.49 2778 |   -0.32 1948 |   -9.73 2245 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Mikaylah Manley           =  -1.82      120  |   -0.78 2280 |   -1.03 2589 |  -11.71 2374 |  Louisiana
2562  Feryal Defne Atli         =  -1.82      223  |   +0.17 1396 |   -1.99 3022 |   -9.46 2228 |  App State
2563  Jana Nogues               =  -1.82      343  |   -1.40 2724 |   -0.42 2053 |  -11.36 2355 |  Valparaiso
2564  Trista Whitney            =  -1.82       96  |   -0.28 1814 |   -1.54 2879 |  -23.29 2908 |  UMES
2565  Bailey Breen              =  -1.82      133  |   -1.25 2646 |   -0.57 2189 |  -21.36 2830 |  Maine
2566  Ana Conde                 =  -1.82      150  |   -0.83 2328 |   -0.99 2553 |  -20.59 2798 |  Denver
2567  Marckalia Celestine       =  -1.82      145  |   -1.67 2867 |   -0.15 1740 |   -7.98 2110 |  North Ala.
2568  Kensley Feltner           =  -1.82      372  |   -0.36 1893 |   -1.46 2840 |  -13.72 2481 |  Morehead St.
2569  Chrishawn Coleman         =  -1.83      295  |   -0.48 2015 |   -1.35 2777 |  -15.74 2594 |  Kansas City
2570  Breayah Jefferson         =  -1.83      139  |   -0.86 2356 |   -0.97 2532 |  -22.35 2879 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Ophir Weintraub           =  -1.83      145  |   -1.82 2945 |   -0.01 1618 |  -25.04 2961 |  FDU
2572  MADDIE.PENNEY             =  -1.83      255  |   -0.85 2353 |   -0.98 2539 |  -15.62 2588 |  UT Martin
2573  Eszter Turi               =  -1.84      127  |   -0.86 2355 |   -0.98 2542 |  -28.94 3049 |  Saint Peter's
2574  Kayla Lorenz              =  -1.84      221  |   -0.87 2360 |   -0.97 2529 |  -13.14 2458 |  San Jose St.
2575  Janette Aarnio            =  -1.84      363  |   +0.40 1200 |   -2.24 3079 |  -18.54 2717 |  UTRGV
2576  Riley Stoker              =  -1.84      106  |   -0.33 1867 |   -1.51 2862 |  -12.14 2395 |  App State
2577  Olivia Young              =  -1.84      376  |   -1.58 2823 |   -0.26 1875 |   -5.69 1930 |  Brown
2578  Chloe Gannon              =  -1.84      183  |   -0.39 1930 |   -1.45 2831 |  -17.92 2691 |  Southern Ind.
2579  Claudia Crespo Sanchez    =  -1.85      161  |   -1.12 2534 |   -0.73 2325 |  -25.46 2973 |  Merrimack
2580  Dalayja Hurt-Floyd        =  -1.85      174  |   -1.77 2915 |   -0.07 1670 |  -35.56 3128 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Lexi Castator             =  -1.85      210  |   -0.38 1919 |   -1.47 2842 |   -5.62 1922 |  USC Upstate
2582  Kaylin Jackson            =  -1.85      168  |   -1.72 2887 |   -0.13 1717 |   -4.12 1815 |  SMU
2583  Aeris Macon               =  -1.85      198  |   -0.96 2425 |   -0.88 2460 |  -20.22 2785 |  Grambling
2584  Saniah Tyler              =  -1.85      225  |   -1.74 2894 |   -0.12 1706 |  -14.42 2522 |  Lindenwood
2585  Kaylee Ward               =  -1.87      181  |   -0.16 1686 |   -1.71 2942 |  -20.94 2812 |  Oral Roberts
2586  Danijela Kujovic          =  -1.87      176  |   -0.56 2085 |   -1.31 2757 |  -21.38 2831 |  Long Beach St.
2587  Angie Smith               =  -1.87      205  |   -1.46 2758 |   -0.41 2039 |  -13.88 2491 |  Oakland
2588  Riley Rismiller           =  -1.87      202  |   -0.74 2252 |   -1.13 2666 |  -18.80 2726 |  Kent St.
2589  Kailani Merrell           =  -1.87      120  |   -1.72 2890 |   -0.15 1735 |   -8.92 2191 |  George Mason
2590  Dalanna Carter            =  -1.87      290  |   -0.42 1952 |   -1.46 2836 |   -8.64 2171 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Alli Harness              =  -1.88      117  |   -1.49 2777 |   -0.39 2019 |  -13.78 2488 |  Western Mich.
2592  Alexis Davis              =  -1.88      204  |   -1.79 2924 |   -0.10 1694 |  -16.14 2623 |  Norfolk St.
2593  NyAsia McKelvey           =  -1.89      261  |   -2.35 3095 |   +0.46 1118 |  -13.79 2489 |  Central Conn. St.
2594  Kamryn Wilson             =  -1.89      251  |   -0.96 2418 |   -0.93 2496 |   -9.15 2208 |  Lamar University
2595  Cece Bonner               =  -1.89      228  |   -0.49 2033 |   -1.40 2798 |  -12.12 2393 |  Oakland
2596  Sophia Rampulla           =  -1.89      125  |   -0.76 2262 |   -1.14 2670 |  -15.85 2604 |  Milwaukee
2597  Avery Knapp               =  -1.90      126  |   -0.88 2364 |   -1.01 2571 |  -25.00 2959 |  Cal Poly
2598  Ana Zesati                =  -1.90      182  |   -0.79 2290 |   -1.11 2647 |  -10.75 2314 |  Manhattan
2599  Amaya Harris              =  -1.91      227  |   -0.95 2414 |   -0.96 2515 |  -24.36 2938 |  N.C. Central
2600  Brenna Rucker             =  -1.91      260  |   -1.75 2898 |   -0.16 1752 |  -14.33 2514 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Katie Ledden              =  -1.91       95  |   -1.67 2868 |   -0.24 1844 |  -18.70 2721 |  Sacred Heart
2602  Layke Fields              =  -1.91      144  |   -2.31 3085 |   +0.40 1183 |  -10.52 2294 |  Mercyhurst
2603  Chloe Donnell             =  -1.92      200  |   -0.46 2001 |   -1.45 2835 |  -23.96 2926 |  Northwestern St.
2604  Lana Korićanac            =  -1.92      133  |   -1.16 2572 |   -0.76 2356 |  -19.18 2742 |  Eastern Ill.
2605  Jessica Woods             =  -1.92      337  |   -0.53 2057 |   -1.39 2794 |  -16.62 2640 |  Campbell
2606  Kamryn Grant              =  -1.92      205  |   -1.40 2720 |   -0.52 2147 |  -16.83 2652 |  Florida A&M
2607  Tylissa Henderson         =  -1.92      247  |   -0.57 2096 |   -1.35 2778 |  -19.86 2774 |  Grambling
2608  Amber Furch               =  -1.93      159  |   -0.63 2150 |   -1.30 2752 |  -22.54 2885 |  Long Beach St.
2609  Zoe Guice                 =  -1.93      240  |   -0.61 2128 |   -1.32 2763 |  -18.44 2708 |  Eastern Mich.
2610  Molly Joyce               =  -1.93      318  |   -1.42 2739 |   -0.51 2132 |   -0.55 1533 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Alyssa Bowen              =  -1.93      143  |   -0.73 2241 |   -1.20 2700 |  -19.57 2762 |  Utah Tech
2612  Savannah Rowland          =  -1.93      159  |   -1.57 2820 |   -0.37 1998 |  -31.40 3090 |  Bellarmine
2613  Mikayla Parks             =  -1.94      268  |   -0.08 1622 |   -1.86 2990 |   +4.50 1112 |  Kansas St.
2614  Arlisha Boston            =  -1.94       99  |   -1.22 2622 |   -0.72 2320 |  -18.32 2707 |  Hampton
2615  Elliott Jessup            =  -1.95      149  |   -1.31 2674 |   -0.64 2253 |  -16.76 2649 |  Alabama St.
2616  Hayden Kaut               =  -1.95      117  |   +0.14 1436 |   -2.09 3042 |  -15.77 2597 |  Montana
2617  Mydrea Moore              =  -1.95      253  |   -1.61 2832 |   -0.34 1973 |  -17.03 2658 |  CSU Bakersfield
2618  London Gamble             =  -1.95      194  |   -1.30 2667 |   -0.65 2262 |  -16.76 2647 |  UC Riverside
2619  Isis Johnson-Musah        =  -1.95      175  |   -1.12 2539 |   -0.83 2416 |   -9.89 2253 |  Charlotte
2620  Atreonia Garner           =  -1.96      110  |   -1.63 2840 |   -0.33 1959 |  -22.14 2863 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Rayne Durant              =  -1.96      274  |   -1.27 2654 |   -0.69 2294 |   -7.72 2087 |  Howard
2622  Kylie Morris              =  -1.96      162  |   -0.73 2239 |   -1.23 2720 |  -16.52 2634 |  LIU
2623  Avery Simmons             =  -1.97      122  |   -0.68 2202 |   -1.29 2741 |  -14.17 2507 |  Loyola Maryland
2624  Kyra Taylor               =  -1.97       98  |   -1.94 2975 |   -0.03 1635 |  -16.55 2638 |  Winthrop
2625  Cece McNair               =  -1.97      182  |   -0.61 2131 |   -1.36 2781 |  -12.71 2430 |  Milwaukee
2626  Kennedy Horton            =  -1.98      154  |   -0.96 2419 |   -1.02 2574 |  -21.59 2841 |  UT Martin
2627  Sarah Baker               =  -1.98      178  |   -1.37 2704 |   -0.61 2231 |   -9.91 2255 |  Youngstown St.
2628  Lexi Salazar              =  -1.98      221  |   -0.41 1942 |   -1.57 2893 |  -11.45 2358 |  American
2629  Jaela Smith               =  -1.98      133  |   -0.98 2435 |   -1.00 2559 |  -29.52 3063 |  Alcorn
2630  Acacia Hayes              =  -1.98      218  |   -1.51 2788 |   -0.48 2103 |  -22.48 2884 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Emily VanTimmeren         =  -1.99      164  |   -1.14 2552 |   -0.85 2430 |  -13.07 2453 |  Western Mich.
2632  Kelsey Langston           =  -1.99      230  |   -2.23 3066 |   +0.25 1338 |  -11.69 2373 |  Cornell
2633  Sara Menendez             =  -1.99      103  |   -0.69 2218 |   -1.29 2748 |  -22.79 2891 |  Gardner-Webb
2634  Dylande Innocent          =  -1.99      106  |   -0.19 1717 |   -1.81 2976 |  -23.80 2923 |  Presbyterian
2635  Tuana Coskun              =  -1.99      266  |   -1.58 2822 |   -0.42 2050 |   -8.40 2156 |  East Carolina
2636  Katie Criswell            =  -2.00      218  |   -1.13 2541 |   -0.87 2450 |  -12.99 2445 |  Belmont
2637  Jayden Sonnenberg         =  -2.00       93  |   -0.92 2390 |   -1.07 2612 |  -23.67 2920 |  North Dakota
2638  Jayden Terry              =  -2.00      279  |   +0.62 1023 |   -2.62 3128 |  -15.93 2610 |  Wright St.
2639  McKenna Hoyt              =  -2.00       96  |   -0.79 2288 |   -1.21 2709 |  -21.45 2836 |  Longwood
2640  Elle Snyder               =  -2.00      253  |   -2.25 3070 |   +0.24 1350 |  -12.19 2398 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Maggie Hartwig            =  -2.00       92  |   -0.84 2336 |   -1.17 2682 |  -19.26 2745 |  South Dakota St.
2642  Jesslynn Jalomo           =  -2.01      172  |   -0.91 2384 |   -1.10 2634 |  -17.05 2660 |  UTRGV
2643  Jayleen Jones             =  -2.01      261  |   -0.59 2115 |   -1.42 2812 |  -21.13 2821 |  Coppin St.
2644  Olivia Poulivaati         =  -2.01      265  |   -0.46 1999 |   -1.55 2887 |  -13.25 2464 |  Nevada
2645  Tyla Heard                =  -2.01      314  |   -1.17 2578 |   -0.84 2429 |  -12.71 2431 |  Akron
2646  Azjah Reeves              =  -2.01      175  |   -0.90 2379 |   -1.11 2645 |  -19.83 2772 |  Presbyterian
2647  Ava Stoller               =  -2.02      377  |   -1.02 2475 |   -0.99 2556 |  -17.58 2679 |  Eastern Ill.
2648  Ava Miller                =  -2.02      120  |   -2.43 3103 |   +0.41 1169 |   -8.36 2150 |  South Dakota
2649  Nalah Smith               =  -2.02      189  |   -1.75 2902 |   -0.27 1877 |  -12.05 2389 |  Brown
2650  Reneyia Pickering         =  -2.02      223  |   -0.58 2099 |   -1.44 2826 |  -11.20 2343 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jawelle Daquin            =  -2.02      155  |   -1.84 2951 |   -0.18 1775 |  -27.37 3015 |  Central Mich.
2652  Evelini Smith             =  -2.02      151  |   +0.09 1474 |   -2.11 3049 |   -8.21 2134 |  Oregon St.
2653  Brooke Paquette           =  -2.03      277  |   -1.44 2750 |   -0.58 2203 |  -22.19 2869 |  Stonehill
2654  Comari Mitchell           =  -2.03      149  |   -2.36 3098 |   +0.33 1250 |   -9.39 2224 |  Hofstra
2655  Ciona Wells               =  -2.03      199  |   -1.81 2935 |   -0.23 1830 |  -15.42 2577 |  North Dakota
2656  Deniya Thornton           =  -2.04      210  |   -1.77 2910 |   -0.27 1891 |  -33.38 3108 |  Southern U.
2657  Da'Naya Ross              =  -2.04      351  |   +0.14 1440 |   -2.18 3070 |  -20.06 2781 |  Grambling
2658  Skyla Mastronardi         =  -2.04      127  |   -1.18 2587 |   -0.86 2443 |  -10.02 2262 |  William & Mary
2659  Kimora Fagan              =  -2.05      101  |   -0.41 1949 |   -1.63 2919 |  -21.39 2832 |  Kansas City
2660  Ndeye Sokhna Konteye      =  -2.05       96  |   -1.54 2809 |   -0.51 2138 |  -17.72 2683 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Hayley Johnson            =  -2.05       88  |   -1.67 2863 |   -0.38 2012 |  -22.48 2883 |  Wyoming
2662  Gia Powell                =  -2.05      284  |   -1.32 2680 |   -0.73 2326 |   -7.72 2086 |  Brown
2663  Karson Martin             =  -2.05      391  |   -0.71 2228 |   -1.35 2772 |   -7.59 2077 |  Tennessee Tech
2664  Hannah Smith              =  -2.05      284  |   -0.32 1857 |   -1.73 2949 |  -12.91 2436 |  Troy
2665  Kyra Webb                 =  -2.06      152  |   -1.80 2932 |   -0.25 1865 |  -12.40 2406 |  Hawaii
2666  Yasmeen Brightwell        =  -2.06      119  |   -1.03 2482 |   -1.02 2577 |  -24.05 2928 |  Presbyterian
2667  Janavia Gage              =  -2.06      119  |   -2.00 2995 |   -0.05 1654 |  -14.17 2508 |  Charlotte
2668  Karen Nimo                =  -2.06      311  |   -1.30 2671 |   -0.76 2353 |  -20.78 2804 |  Coppin St.
2669  Nandinkhusel Nyamjav      =  -2.07      294  |   +0.11 1458 |   -2.17 3067 |  -14.85 2544 |  Tennessee St.
2670  Draya Wacker              =  -2.07      111  |   -0.36 1891 |   -1.71 2941 |  -11.57 2366 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Tove Caesar               =  -2.07      259  |   -0.49 2029 |   -1.58 2897 |  -20.58 2797 |  Houston Christian
2672  Jarius Powers             =  -2.07      211  |   -1.94 2974 |   -0.14 1727 |  -14.59 2530 |  Lindenwood
2673  Adriana Blazquez          =  -2.08      271  |   -0.85 2350 |   -1.23 2713 |  -10.55 2298 |  SIUE
2674  Fleur Gamal               =  -2.08      195  |   -1.52 2799 |   -0.56 2179 |  -15.02 2558 |  Colgate
2675  Abby Eller                =  -2.08      119  |   -1.67 2861 |   -0.42 2047 |  -21.44 2834 |  Wofford
2676  Hannah Wallace            =  -2.09      127  |   -1.46 2762 |   -0.63 2247 |  -16.66 2644 |  Sam Houston
2677  Kenedie Haruna            =  -2.09      196  |   -1.43 2742 |   -0.67 2271 |  -19.72 2769 |  Niagara
2678  Aaliyah Grant             =  -2.09      241  |   -1.74 2893 |   -0.36 1986 |  -26.63 2998 |  N.C. Central
2679  Maddie Kiper              =  -2.10      105  |   -2.22 3062 |   +0.12 1484 |  -24.26 2934 |  Kent St.
2680  Saoirse Smart             =  -2.10       99  |   -1.41 2728 |   -0.69 2289 |  -25.34 2970 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kristen Johnson           =  -2.10      183  |   -0.86 2359 |   -1.24 2725 |  -18.77 2724 |  Florida A&M
2682  Shiloh Kalenga            =  -2.11      240  |   -0.33 1866 |   -1.78 2972 |  -18.31 2706 |  Kansas City
2683  Ashley Childers           =  -2.11      175  |   -1.01 2462 |   -1.10 2633 |  -11.07 2334 |  Cornell
2684  Ashantay Noble            =  -2.11      193  |   -2.26 3074 |   +0.15 1444 |  -17.47 2673 |  Queens (NC)
2685  Taniya Lawson             =  -2.12      210  |   -1.89 2967 |   -0.22 1825 |  -33.04 3107 |  Southern U.
2686  Arene Iyekekpolor         =  -2.12      110  |   -1.12 2538 |   -1.00 2558 |  -30.73 3082 |  Alcorn
2687  Lily Esparza              =  -2.12      108  |   -1.18 2590 |   -0.94 2504 |  -26.98 3009 |  Denver
2688  Jesstynie Scott           =  -2.13      246  |   -1.33 2686 |   -0.80 2390 |  -12.96 2441 |  Longwood
2689  Maddy Rendall             =  -2.13       97  |   -0.11 1640 |   -2.03 3028 |  -17.39 2671 |  West Florida
2690  Nevaeh Dickman            =  -2.13      407  |   -0.99 2442 |   -1.15 2672 |  -17.49 2674 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Elise Jaeger              =  -2.13      268  |   -0.58 2102 |   -1.56 2889 |  -19.60 2763 |  UNI
2692  Mallory Daly              =  -2.14       87  |   -1.87 2965 |   -0.27 1886 |  -17.35 2669 |  Robert Morris
2693  Sidney Smith              =  -2.14      142  |   -0.57 2091 |   -1.57 2896 |  -14.80 2541 |  Elon
2694  Cadence Dykstra           =  -2.14      277  |   -2.11 3030 |   -0.03 1634 |  -14.56 2527 |  Lindenwood
2695  Ava Black                 =  -2.14      316  |   -1.01 2466 |   -1.13 2667 |  -17.51 2675 |  Penn St.
2696  Riley Talbert             =  -2.15      249  |   -0.63 2147 |   -1.52 2869 |  -14.68 2536 |  Kennesaw St.
2697  Kristen Kelly             =  -2.15      312  |   -1.56 2817 |   -0.59 2211 |  -19.30 2748 |  Merrimack
2698  Summer Henderson          =  -2.15       96  |   -1.68 2871 |   -0.47 2098 |  -20.85 2807 |  Winthrop
2699  McKayla Miller            =  -2.16      289  |   -1.21 2616 |   -0.95 2509 |  -15.47 2578 |  Lipscomb
2700  Rachel Griffin            =  -2.16      132  |   -1.73 2891 |   -0.43 2063 |  -21.01 2815 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Maddie Vejsicky           =  -2.16      242  |   -0.77 2273 |   -1.38 2791 |  -14.42 2521 |  Valparaiso
2702  Anistan Leu               =  -2.16      186  |   -1.57 2821 |   -0.59 2212 |  -15.79 2598 |  Omaha
2703  Carla Subirats            =  -2.16      226  |   -2.24 3069 |   +0.08 1536 |   -7.07 2034 |  UMass Lowell
2704  Mya Alston                =  -2.16      162  |   -0.57 2098 |   -1.59 2902 |  -15.69 2593 |  Quinnipiac
2705  Falon Bedke               =  -2.16       92  |   -2.47 3106 |   +0.31 1271 |   -8.29 2142 |  Chattanooga
2706  Adlee Blacklock           =  -2.16      321  |   -0.73 2242 |   -1.43 2822 |  -12.63 2426 |  San Jose St.
2707  Savannah Stoker           =  -2.17      284  |   +0.75  934 |   -2.91 3148 |  -16.04 2617 |  Utah Tech
2708  Raegan Starks             =  -2.17      268  |   -1.05 2489 |   -1.12 2653 |  -13.09 2455 |  Tennessee St.
2709  Olivia Smith              =  -2.17      358  |   -0.65 2172 |   -1.52 2865 |  -15.76 2595 |  UT Martin
2710  Ne'vaeh Buntley           =  -2.18      204  |   -0.49 2032 |   -1.68 2929 |  -15.98 2614 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kyera Thornsbury          =  -2.18      235  |   -0.32 1846 |   -1.86 2992 |  -11.92 2384 |  Jacksonville St.
2712  LeAire Nicks              =  -2.18      149  |   -1.81 2937 |   -0.37 1997 |  -21.61 2843 |  Norfolk St.
2713  Madisyn Moore-Nicholson   =  -2.19      158  |   -1.29 2665 |   -0.89 2467 |  -15.10 2566 |  American
2714  Anna Rodgers              =  -2.19      250  |   -1.91 2970 |   -0.28 1905 |  -24.70 2952 |  Bellarmine
2715  Olivia Johnson            =  -2.19      148  |   -2.24 3067 |   +0.05 1565 |  -18.49 2711 |  UNC Asheville
2716  Jordyn Coleman            =  -2.19      113  |   -1.44 2746 |   -0.75 2347 |  -18.78 2725 |  Delaware
2717  Regan Juenemann           =  -2.20       94  |   -1.63 2838 |   -0.57 2195 |  -23.11 2900 |  Omaha
2718  Nicole Willardson         =  -2.20      236  |   -0.98 2434 |   -1.22 2712 |   -7.36 2057 |  Weber St.
2719  Chasity Wilson            =  -2.20      191  |   -1.37 2706 |   -0.84 2422 |  -25.14 2965 |  UMES
2720  Kaliya Perry              =  -2.21      266  |   -0.92 2388 |   -1.29 2744 |  -20.93 2811 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kamryn McLaurin           =  -2.21      215  |   -1.82 2939 |   -0.40 2025 |  -22.01 2858 |  UTRGV
2722  Laura Vera Ramirez        =  -2.21      321  |   -1.53 2807 |   -0.68 2282 |   -9.69 2243 |  New Haven
2723  Makayla Roberson          =  -2.21      264  |   -1.25 2645 |   -0.96 2519 |  -13.89 2492 |  Samford
2724  Alia Cordone              =  -2.22      101  |   -2.08 3020 |   -0.14 1732 |  -10.21 2275 |  New Hampshire
2725  Voldie Basana             =  -2.22      143  |   -1.94 2976 |   -0.29 1908 |  -15.50 2580 |  Providence
2726  Ane Valle                 =  -2.22      284  |   -1.86 2957 |   -0.37 1999 |  -12.08 2391 |  FDU
2727  Lakresha Edwards          =  -2.22      357  |   -1.40 2723 |   -0.83 2407 |   -1.59 1610 |  Fordham
2728  Hailey Smith              =  -2.23      218  |   -1.44 2751 |   -0.78 2371 |  -13.76 2485 |  IU Indy
2729  Laura Frances Willis      =  -2.23      185  |   -1.65 2852 |   -0.58 2202 |  -18.55 2718 |  A&M-Corpus Christi
2730  Maya Summerville          =  -2.24      128  |   -1.75 2900 |   -0.48 2108 |  -13.43 2472 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Mariah Jones              =  -2.24      125  |   -0.89 2369 |   -1.35 2774 |  -27.28 3013 |  Delaware St.
2732  Mariah Hardy              =  -2.24      154  |   -1.59 2826 |   -0.65 2258 |  -10.83 2316 |  Bucknell
2733  Persais Williams          =  -2.24      182  |   -1.47 2767 |   -0.77 2366 |  -20.46 2793 |  Florida A&M
2734  Simran Williams           =  -2.25      108  |   -1.75 2903 |   -0.49 2118 |  -37.43 3143 |  Morgan St.
2735  Jaida Cameron             =  -2.25      181  |   -1.02 2471 |   -1.23 2714 |  -22.63 2887 |  UMES
2736  Emilie Sorensen           =  -2.25      316  |   -1.38 2709 |   -0.87 2449 |   -8.77 2178 |  NIU
2737  Ana Oliveira Dias         =  -2.25      204  |   -0.67 2198 |   -1.57 2895 |  -20.13 2783 |  Georgia St.
2738  Paris Bass                =  -2.25      125  |   -2.01 2996 |   -0.25 1855 |  -24.58 2945 |  Chicago St.
2739  Kyori Lloyd               =  -2.25      113  |   -1.50 2782 |   -0.75 2344 |  -23.22 2904 |  UC Riverside
2740  Kiara Williams            =  -2.26      215  |   -1.27 2655 |   -0.99 2549 |  -14.09 2503 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Venla Ulander             =  -2.26      186  |   -1.66 2855 |   -0.60 2218 |  -15.10 2565 |  North Ala.
2742  Arissa Jenkins            =  -2.27       97  |   -1.03 2483 |   -1.23 2718 |  -22.14 2864 |  Kennesaw St.
2743  Jayda Maves               =  -2.27      261  |   -1.80 2930 |   -0.46 2091 |  -14.67 2534 |  North Dakota
2744  Julia Webster             =  -2.27      206  |   -1.41 2733 |   -0.85 2434 |  -25.70 2975 |  Stonehill
2745  Josefine Enander          =  -2.27      197  |   -0.91 2382 |   -1.36 2785 |  -13.26 2465 |  McNeese
2746  Jada Bates                =  -2.27      238  |   -1.16 2570 |   -1.12 2654 |  -14.14 2506 |  N.C. A&T
2747  ALEX.CROUSE               =  -2.28      202  |   -0.80 2296 |   -1.48 2846 |  -14.40 2519 |  SFA
2748  Imani Warren              =  -2.28      266  |   -1.84 2950 |   -0.44 2068 |   -4.02 1804 |  UTEP
2749  Dezuray McGill            =  -2.28      157  |   -1.64 2844 |   -0.64 2255 |  -12.20 2400 |  North Florida
2750  Teresa Kiewiet            =  -2.28      170  |   -1.70 2882 |   -0.59 2207 |  -15.18 2569 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Hana Predojevic           =  -2.29      282  |   +0.42 1188 |   -2.71 3137 |  -19.01 2738 |  Campbell
2752  Stella Sgro               =  -2.29      128  |   -1.86 2962 |   -0.42 2059 |  -33.41 3109 |  Wagner
2753  Jakyra Jackson            =  -2.29      244  |   -0.60 2124 |   -1.68 2928 |  -21.61 2842 |  Ark.-Pine Bluff
2754  Kailee Beaudion-Foliaki   =  -2.30      201  |   -0.27 1804 |   -2.02 3027 |   -8.10 2124 |  Northeastern
2755  Kailani Lindsey           =  -2.30      197  |   -1.29 2664 |   -1.01 2568 |   -7.50 2068 |  Eastern Ky.
2756  Molly Corcoran            =  -2.30      105  |   -0.58 2103 |   -1.72 2947 |  -20.04 2779 |  Colgate
2757  Dresha Moore              =  -2.31      291  |   -1.13 2548 |   -1.18 2686 |  -17.82 2686 |  CSU Bakersfield
2758  Mariah Knight             =  -2.31      152  |   -1.40 2721 |   -0.91 2479 |  -27.35 3014 |  Georgia St.
2759  Jailyn Williams           =  -2.31      288  |   -1.72 2889 |   -0.59 2206 |   -3.24 1737 |  Ga. Southern
2760  Stella Allison            =  -2.31      257  |   -2.18 3051 |   -0.13 1720 |  -21.95 2856 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Cristen Carter            =  -2.31      230  |   -1.82 2943 |   -0.49 2111 |  -22.05 2860 |  Penn St.
2762  Kylani Rookstool          =  -2.32      370  |   -0.26 1792 |   -2.05 3033 |  -16.96 2656 |  Utah St.
2763  Miracle Akpotayobo        =  -2.32       92  |   -1.51 2790 |   -0.81 2397 |  -31.79 3096 |  Alabama A&M
2764  Jade Hamilton-Gill        =  -2.32      160  |   -1.06 2501 |   -1.25 2730 |  -30.08 3074 |  Chicago St.
2765  Madison Watts             =  -2.32      236  |   -1.34 2688 |   -0.98 2548 |  -25.36 2971 |  Northern Ariz.
2766  Tanavia Turpin            =  -2.33      303  |   -2.00 2989 |   -0.33 1969 |  -11.78 2376 |  New Haven
2767  Alexa Washington          =  -2.33      213  |   -1.30 2670 |   -1.03 2588 |   -7.96 2109 |  North Florida
2768  Iriona Gravley            =  -2.33      157  |   -0.93 2392 |   -1.41 2802 |  -24.68 2950 |  FDU
2769  Gianna Nichols            =  -2.34      275  |   -0.55 2079 |   -1.78 2974 |  -19.52 2761 |  Le Moyne
2770  Kendall Sneed             =  -2.34      248  |   -1.23 2627 |   -1.11 2640 |   -9.60 2237 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Madison Butcher           =  -2.34      116  |   -1.38 2708 |   -0.96 2523 |  -29.80 3067 |  Cal Poly
2772  Natiah Nelson             =  -2.34      233  |   -1.51 2792 |   -0.83 2412 |   -7.95 2105 |  Toledo
2773  Simone Lewis              =  -2.34      118  |   -1.02 2472 |   -1.32 2759 |  -19.12 2740 |  Holy Cross
2774  Gemma Wichmann            =  -2.34      208  |   -1.79 2925 |   -0.56 2173 |  -14.71 2539 |  Loyola Chicago
2775  Candela Garcia-Escribano  =  -2.34      329  |   -2.75 3132 |   +0.40 1177 |  -18.14 2698 |  Stetson
2776  Liz Udeze                 =  -2.35      138  |   -0.10 1634 |   -2.25 3083 |  -17.34 2668 |  Hawaii
2777  Kyleigh Brown             =  -2.35      327  |   -0.43 1963 |   -1.92 3008 |  -17.14 2664 |  Portland St.
2778  Oliwia Pelka              =  -2.35      268  |   -0.66 2180 |   -1.70 2933 |  -15.49 2579 |  Eastern Mich.
2779  Yasmine Djibril           =  -2.36      269  |   -1.56 2818 |   -0.80 2381 |  -12.60 2421 |  Canisius
2780  Tahjae Hawes              =  -2.36      141  |   -0.75 2259 |   -1.61 2911 |  -13.24 2463 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Braelynn Barnett          =  -2.36      125  |   -1.42 2734 |   -0.94 2507 |  -11.06 2332 |  San Diego
2782  Peyton Wohlford           =  -2.36      140  |   -1.46 2763 |   -0.90 2469 |  -19.26 2744 |  Wyoming
2783  Dianna Blake              =  -2.36      169  |   -1.85 2954 |   -0.51 2135 |  -34.95 3125 |  N.C. Central
2784  Avani Tella               =  -2.36      179  |   -2.94 3150 |   +0.57 1005 |   -4.91 1866 |  Mercer
2785  Lily Deng Lual            =  -2.37      104  |   -1.91 2973 |   -0.46 2086 |  -36.57 3137 |  Niagara
2786  Suzane Wembandjonga       =  -2.37       92  |   -1.46 2765 |   -0.91 2478 |  -26.03 2986 |  Canisius
2787  Sophie Buzzard            =  -2.37      237  |   -1.22 2619 |   -1.16 2676 |   -5.22 1887 |  Seattle U
2788  Ysabella Von Seipler      =  -2.38      148  |   -0.84 2339 |   -1.53 2875 |  -28.65 3041 |  Cal Poly
2789  Dariasia Pitts            =  -2.38      212  |   -2.08 3022 |   -0.30 1928 |  -17.40 2672 |  UNC Asheville
2790  Kate Donovan              =  -2.38      216  |   -1.45 2757 |   -0.93 2494 |   -4.07 1809 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Hannah Richardson         =  -2.38      119  |   -0.73 2246 |   -1.65 2920 |  -24.37 2939 |  Lipscomb
2792  Gracie Kelsey             =  -2.38      204  |   -0.06 1603 |   -2.32 3093 |  -12.95 2438 |  New Mexico
2793  Sumer Lee                 =  -2.38      199  |   -1.21 2610 |   -1.18 2689 |  -22.18 2868 |  Cal Poly
2794  Ryan Davis                =  -2.39      174  |   -1.26 2649 |   -1.13 2665 |  -19.12 2739 |  Queens (NC)
2795  Delora Pricop             =  -2.39      102  |   -0.70 2224 |   -1.69 2932 |  -35.57 3129 |  Northwestern St.
2796  Claire Gregwer            =  -2.40      358  |   -0.89 2367 |   -1.51 2863 |   -4.92 1867 |  Purdue Fort Wayne
2797  Bella Edwards             =  -2.40       91  |   -0.90 2378 |   -1.49 2854 |  -25.01 2960 |  Kansas City
2798  Madison Johnson           =  -2.40      231  |   -2.35 3094 |   -0.05 1650 |  -20.79 2805 |  CSU Bakersfield
2799  Amarah Streiff            =  -2.40      225  |   -0.90 2376 |   -1.50 2858 |  -14.31 2513 |  Colgate
2800  Haylie Adamski            =  -2.41      272  |   -1.79 2926 |   -0.62 2237 |  -11.96 2387 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Kyla Hayes                =  -2.41      230  |   -0.40 1937 |   -2.01 3026 |   -5.22 1885 |  St. Bonaventure
2802  Sana'a Garrett            =  -2.41      254  |   -1.14 2557 |   -1.26 2733 |  -18.16 2700 |  Norfolk St.
2803  Asiah Baxter              =  -2.41      181  |   -1.29 2662 |   -1.13 2661 |  -13.29 2466 |  Ohio
2804  Amaris Timmons            =  -2.41      107  |   -1.49 2775 |   -0.92 2488 |  -15.54 2581 |  Purdue Fort Wayne
2805  Kaitlyn Adams             =  -2.42      258  |   -1.47 2768 |   -0.94 2506 |  -34.08 3118 |  Texas Southern
2806  Kayla Hopson              =  -2.43      260  |   -0.66 2183 |   -1.77 2967 |  -13.93 2495 |  Quinnipiac
2807  Haley Poser               =  -2.43      251  |   -1.25 2644 |   -1.18 2688 |  -12.09 2392 |  Lafayette
2808  Victoria Baker            =  -2.43      342  |   -0.74 2254 |   -1.69 2931 |  -15.89 2608 |  Denver
2809  Avary Brewer              =  -2.44       99  |   -1.71 2885 |   -0.73 2324 |  -26.70 3000 |  Samford
2810  Taylor Swanson            =  -2.45      174  |   -1.77 2913 |   -0.67 2277 |  -19.68 2768 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Taylor Donaldson          =  -2.45      241  |   -1.20 2606 |   -1.25 2729 |  -16.63 2642 |  Wyoming
2812  Irene Asensio Mañosa      =  -2.45      132  |   -1.40 2725 |   -1.05 2598 |  -17.34 2667 |  Ohio
2813  Mia Jordan                =  -2.46      179  |   -1.83 2948 |   -0.63 2245 |  -14.26 2510 |  Fla. Atlantic
2814  Mariah Reed-Jones         =  -2.46      191  |   -1.33 2685 |   -1.13 2662 |  -24.78 2955 |  Mississippi Val.
2815  Mireia Mustaros           =  -2.46      297  |   -1.47 2766 |   -0.99 2554 |  -21.45 2835 |  Evansville
2816  Celina Vilcinskas         =  -2.47      172  |   -2.51 3112 |   +0.04 1568 |  -26.10 2988 |  Charleston So.
2817  Lanae Riley               =  -2.47      289  |   -0.39 1928 |   -2.08 3040 |  -17.07 2661 |  Morehead St.
2818  Yazmin Edwards            =  -2.47      148  |   -2.51 3113 |   +0.04 1570 |  -10.99 2325 |  UMass Lowell
2819  Shayla Cordis             =  -2.47      139  |   -1.15 2562 |   -1.32 2762 |  -28.44 3037 |  Northern Ariz.
2820  Lilly Amor                =  -2.48      279  |   +0.52 1112 |   -3.00 3156 |   -5.16 1877 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Lauren Hillesheim         =  -2.48       96  |   -0.39 1927 |   -2.09 3043 |  -25.72 2976 |  North Dakota
2822  Payton Dunbar             =  -2.48      214  |   -0.64 2162 |   -1.83 2984 |  -11.87 2380 |  Providence
2823  Lila Posthuma             =  -2.48      228  |   -0.77 2275 |   -1.70 2939 |   -8.57 2164 |  Bradley
2824  Chazlyn Dettor            =  -2.48      183  |   -1.03 2479 |   -1.45 2834 |  -23.59 2916 |  UTRGV
2825  Sara Basaran              =  -2.49      274  |   -1.03 2480 |   -1.46 2837 |  -22.43 2881 |  Northern Ky.
2826  Aretha Linger             =  -2.49      226  |   -1.02 2469 |   -1.47 2843 |  -20.04 2780 |  Presbyterian
2827  Myla Benton               =  -2.49      138  |   -0.97 2426 |   -1.52 2871 |  -11.54 2364 |  Temple
2828  Nyodie Guerard            =  -2.49      294  |   -2.51 3111 |   +0.01 1591 |  -26.54 2993 |  Mount St. Mary's
2829  Lina Fimbo                =  -2.50      253  |   -1.15 2560 |   -1.35 2776 |  -23.67 2919 |  UTRGV
2830  Sydney Pettis             =  -2.50      109  |   -1.71 2884 |   -0.80 2386 |  -42.82 3163 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jolie Mantz               =  -2.51      208  |   -2.00 2990 |   -0.51 2141 |  -19.36 2756 |  South Alabama
2832  Tyra Taylor               =  -2.51      239  |   -1.21 2617 |   -1.30 2755 |  -21.92 2854 |  Ark.-Pine Bluff
2833  Keanna Coburn             =  -2.52      154  |   -1.51 2796 |   -1.00 2565 |  -26.60 2997 |  Mississippi Val.
2834  Remy Hearn                =  -2.52      195  |   -1.69 2881 |   -0.83 2410 |  -26.74 3002 |  Houston Christian
2835  Kylah Silver              =  -2.52      222  |   -1.98 2983 |   -0.54 2166 |   -9.96 2258 |  Providence
2836  Tre'Miyah Berry           =  -2.53      152  |   -1.91 2972 |   -0.62 2239 |  -19.51 2760 |  UNC Asheville
2837  Kailee Bransford          =  -2.53      169  |   -1.69 2875 |   -0.85 2431 |  -19.31 2749 |  Akron
2838  Hillary Offing            =  -2.53      170  |   -1.11 2530 |   -1.43 2816 |  -16.81 2651 |  Valparaiso
2839  Emmanuelle Broude         =  -2.53      153  |   -1.42 2741 |   -1.11 2642 |  -21.09 2819 |  Wofford
2840  Danyelle London           =  -2.54      106  |   -1.80 2934 |   -0.74 2336 |   -8.05 2115 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  London Harris             =  -2.54      167  |   -1.50 2780 |   -1.05 2595 |  -17.64 2680 |  North Dakota
2842  Yasmyn Palmer             =  -2.54      252  |   -1.13 2546 |   -1.42 2807 |  -21.46 2837 |  Ark.-Pine Bluff
2843  Simone Pugh-Greaves       =  -2.55      100  |   -2.33 3090 |   -0.22 1813 |  -24.61 2946 |  New Haven
2844  Giselle Dogan             =  -2.55      132  |   -1.07 2507 |   -1.48 2848 |  -19.34 2753 |  SIUE
2845  Teagan Colvin             =  -2.56      319  |   -1.35 2697 |   -1.20 2703 |  -18.08 2695 |  Portland St.
2846  Frode Flos van der Schans =  -2.56      116  |   -2.20 3055 |   -0.36 1991 |  -19.61 2764 |  FIU
2847  Laia Monclova             =  -2.56      354  |   -1.51 2786 |   -1.06 2601 |  -16.05 2619 |  Denver
2848  Alexa Hocevar             =  -2.56      300  |   -0.74 2255 |   -1.82 2982 |   -5.71 1934 |  Cleveland St.
2849  Peyton Olufson            =  -2.57      116  |   -0.79 2287 |   -1.78 2973 |  -10.35 2282 |  Saint Louis
2850  Ana Milanovic             =  -2.57      138  |   -1.81 2936 |   -0.76 2350 |  -11.07 2335 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Nisaa Muhammad            =  -2.57      119  |   -1.53 2805 |   -1.04 2592 |  -13.03 2451 |  UT Arlington
2852  Summer Davis              =  -2.58      289  |   -1.76 2906 |   -0.82 2402 |  -23.80 2924 |  Central Mich.
2853  Aitana Rosello Lopez      =  -2.58       91  |   -1.42 2735 |   -1.16 2678 |  -30.11 3075 |  Utah St.
2854  CC Quigley                =  -2.58      109  |   -2.06 3014 |   -0.52 2143 |  -23.11 2901 |  Lipscomb
2855  Paige Lofing              =  -2.59      213  |   -0.65 2168 |   -1.95 3013 |  -16.17 2627 |  Montana
2856  Leah Middleton            =  -2.60      375  |   -0.94 2405 |   -1.66 2922 |   -9.16 2209 |  NIU
2857  Hannah Fields             =  -2.60      262  |   -1.67 2862 |   -0.93 2498 |  -22.96 2896 |  Houston Christian
2858  Mya Mayberry              =  -2.60      110  |   -1.17 2584 |   -1.43 2818 |  -19.42 2757 |  North Florida
2859  Niveya Henley             =  -2.61      202  |   -0.30 1832 |   -2.31 3090 |  -19.63 2766 |  Saint Mary's (CA)
2860  Kambili Nelson            =  -2.61      142  |   -1.33 2684 |   -1.28 2739 |  -26.92 3008 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Sydney Piekny             =  -2.62      231  |   -0.85 2342 |   -1.78 2970 |  -17.13 2663 |  North Dakota
2862  Ruzgar Christina Boyle    =  -2.63      125  |   -2.14 3034 |   -0.49 2113 |  -15.40 2576 |  Manhattan
2863  Carlota Rey Martinez      =  -2.63      108  |   -2.10 3025 |   -0.53 2151 |  -15.61 2586 |  Bradley
2864  Lauren Walker             =  -2.63      134  |   -1.15 2564 |   -1.48 2849 |  -25.16 2966 |  UNI
2865  Caroline Eaglin           =  -2.66      183  |   -1.62 2837 |   -1.03 2585 |  -24.66 2949 |  Northern Ky.
2866  Johari Hall               =  -2.66      127  |   -0.96 2423 |   -1.70 2935 |  -20.60 2799 |  Lafayette
2867  Maria Kealy               =  -2.66      197  |   -0.28 1806 |   -2.38 3106 |  -15.81 2600 |  Quinnipiac
2868  Amira Ofunniyin           =  -2.66      154  |   -2.16 3041 |   -0.50 2127 |  -21.32 2829 |  Gardner-Webb
2869  Rylan Buschell            =  -2.67      224  |   -2.40 3101 |   -0.27 1885 |  -27.43 3018 |  Central Mich.
2870  Ava Thomas                =  -2.67      209  |   -0.80 2302 |   -1.87 2997 |  -15.60 2585 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Sol Depetris              =  -2.68      172  |   -0.24 1764 |   -2.44 3109 |  -14.00 2498 |  Bowling Green
2872  Allia von Schlegell       =  -2.68      348  |   -0.98 2438 |   -1.70 2934 |  -12.54 2417 |  Valparaiso
2873  Amber Howard              =  -2.68      231  |   -1.18 2586 |   -1.51 2861 |  -21.88 2852 |  Coppin St.
2874  Kailey Kalet              =  -2.68      194  |   -0.95 2415 |   -1.73 2951 |  -11.91 2383 |  Loyola Maryland
2875  Ella Pelletier            =  -2.68      295  |   -0.77 2270 |   -1.92 3006 |  -23.46 2911 |  Stonehill
2876  Avril Smith               =  -2.70      273  |   -0.38 1924 |   -2.32 3094 |  -15.14 2567 |  Omaha
2877  Claudia Marina Gonzalez   =  -2.71      230  |   -1.15 2558 |   -1.56 2891 |  -22.16 2867 |  Merrimack
2878  Paris Locke               =  -2.71      235  |   -1.59 2827 |   -1.11 2649 |  -14.96 2552 |  N.C. A&T
2879  Eryn McKinzie             =  -2.71      234  |   -1.34 2690 |   -1.37 2788 |  -26.90 3006 |  Southeastern La.
2880  Konstantina Mantziori     =  -2.71      189  |   -1.41 2729 |   -1.30 2753 |  -18.48 2710 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Mimi Lazarevic            =  -2.72       99  |   -0.93 2397 |   -1.79 2975 |  -28.09 3030 |  UT Martin
2882  Kayla Martin              =  -2.72      205  |   -2.22 3061 |   -0.51 2131 |  -20.34 2789 |  Gardner-Webb
2883  Madison Bush-Lewis        =  -2.73      246  |   -2.64 3126 |   -0.09 1688 |  -11.47 2359 |  Winthrop
2884  Natalia Williams          =  -2.73      172  |   -0.36 1889 |   -2.37 3105 |  -13.01 2449 |  Indiana St.
2885  Meja Jägerskog            =  -2.73      111  |   -0.54 2069 |   -2.19 3072 |  -14.08 2501 |  Vermont
2886  Safiyah Sugapong          =  -2.73       96  |   -1.78 2920 |   -0.96 2517 |  -28.79 3045 |  Denver
2887  Iva Medugorac             =  -2.74      302  |   -1.70 2883 |   -1.03 2590 |  -21.27 2827 |  Charleston So.
2888  Shun'teria Anumele        =  -2.75      144  |   -1.82 2944 |   -0.93 2492 |  -29.34 3059 |  Alabama A&M
2889  Maya Anderson             =  -2.76      245  |   -1.65 2853 |   -1.11 2641 |  -11.14 2340 |  Detroit Mercy
2890  Alexis Swillis            =  -2.76      282  |   -1.74 2896 |   -1.02 2575 |  -14.30 2512 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Katarina Veljovic         =  -2.77      216  |   -1.47 2769 |   -1.29 2751 |  -27.39 3016 |  Niagara
2892  Merit Innocent            =  -2.77      266  |   -0.30 1834 |   -2.48 3115 |  -25.87 2982 |  Morgan St.
2893  Favour Anyaele            =  -2.78      232  |   -2.74 3130 |   -0.04 1640 |  -21.01 2816 |  Stetson
2894  Olivia Borsutzki          =  -2.78      252  |   -2.33 3089 |   -0.45 2079 |  -23.14 2902 |  Merrimack
2895  Avery Blue                =  -2.78      130  |   -1.98 2984 |   -0.80 2388 |  -36.13 3134 |  Wagner
2896  Laura Martinez            =  -2.78      206  |   -0.43 1969 |   -2.35 3101 |  -22.15 2865 |  McNeese
2897  Evelyn Tounkara           =  -2.78      334  |   -1.23 2625 |   -1.55 2888 |  -16.40 2631 |  Saint Mary's (CA)
2898  Lily Ba                   =  -2.79      106  |   -1.64 2850 |   -1.15 2673 |  -20.24 2786 |  Wichita St.
2899  Naima Diawara             =  -2.79      285  |   -1.24 2637 |   -1.55 2885 |   -8.33 2147 |  Detroit Mercy
2900  Selenay Tanik             =  -2.80      299  |   -0.66 2184 |   -2.13 3055 |  -21.08 2818 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aliyah Collins            =  -2.80      306  |   -0.93 2398 |   -1.87 2995 |  -23.40 2909 |  Southeastern La.
2902  Zala Srot                 =  -2.80      223  |   -1.38 2712 |   -1.42 2810 |   -9.49 2230 |  Fordham
2903  Jamaria Freeman           =  -2.81      298  |   -2.05 3008 |   -0.76 2351 |  -15.88 2606 |  UNC Asheville
2904  Nyah Hardy                =  -2.81      167  |   -2.01 2999 |   -0.79 2377 |  -24.61 2947 |  Eastern Ill.
2905  Payton Miller             =  -2.81      261  |   -1.74 2895 |   -1.07 2608 |  -21.67 2846 |  Northwestern St.
2906  Anja Bukvic               =  -2.81      154  |   -1.01 2458 |   -1.81 2977 |  -12.49 2412 |  Northeastern
2907  Maren McKenna             =  -2.82      107  |   -1.82 2940 |   -0.99 2557 |  -20.97 2814 |  Utah Valley
2908  Kellyn Hunter             =  -2.82      159  |   -1.33 2683 |   -1.49 2852 |  -28.99 3051 |  Bellarmine
2909  Kendall Dykstra           =  -2.82      217  |   -0.71 2232 |   -2.11 3050 |  -19.79 2771 |  Utah Tech
2910  Ebere Egbirika            =  -2.83      165  |   -1.23 2629 |   -1.60 2909 |  -27.61 3023 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kalise Hill               =  -2.85      255  |   -0.41 1940 |   -2.44 3110 |  -23.55 2913 |  UMES
2912  Sydney Postell            =  -2.85      101  |   -1.35 2691 |   -1.50 2859 |  -34.44 3120 |  Le Moyne
2913  Janiya Murphy             =  -2.85      132  |   -1.68 2873 |   -1.17 2683 |  -33.77 3113 |  Prairie View
2914  Grace Okih                =  -2.86      141  |   -1.10 2526 |   -1.76 2961 |  -25.84 2979 |  Wright St.
2915  Morgan Boyd               =  -2.87      152  |   -0.36 1892 |   -2.51 3120 |  -24.79 2956 |  McNeese
2916  Kaelyn Flowers            =  -2.87      254  |   -0.73 2248 |   -2.14 3057 |  -14.94 2550 |  Kennesaw St.
2917  Ebony Taylor-Smith        =  -2.88      226  |   -0.54 2063 |   -2.34 3097 |  -23.00 2897 |  Long Beach St.
2918  Lauren Nelson             =  -2.88      125  |   -1.28 2658 |   -1.60 2908 |  -35.39 3126 |  Alcorn
2919  Kayla Sullivan            =  -2.88      120  |   -0.92 2387 |   -1.96 3019 |  -23.93 2925 |  Kennesaw St.
2920  Raven LeXander            =  -2.88      175  |   -1.99 2988 |   -0.90 2468 |  -22.21 2870 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Mireia Jurado             =  -2.89      208  |   -1.19 2593 |   -1.70 2936 |  -14.98 2554 |  Loyola Chicago
2922  Kendal Moxey              =  -2.89      237  |   -0.83 2333 |   -2.05 3032 |  -22.84 2894 |  Le Moyne
2923  Erin Maguire              =  -2.89      178  |   -1.15 2565 |   -1.74 2954 |  -28.12 3031 |  UTRGV
2924  Mikayla Taborn            =  -2.90      148  |   -1.77 2918 |   -1.12 2657 |  -24.22 2932 |  Campbell
2925  Lea Nadolny               =  -2.90      227  |   -2.66 3129 |   -0.24 1850 |  -16.16 2626 |  ULM
2926  Leekaya Burke Perryman    =  -2.91      111  |   -1.20 2608 |   -1.70 2938 |  -28.75 3044 |  Omaha
2927  Hailey Buckman            =  -2.91      344  |   -0.82 2316 |   -2.09 3044 |  -21.17 2823 |  Southeast Mo. St.
2928  Samari Taylor             =  -2.91      318  |   -1.49 2772 |   -1.43 2817 |  -24.02 2927 |  Coppin St.
2929  Aaliyah Broadus           =  -2.92      175  |   -1.90 2969 |   -1.02 2576 |  -10.67 2306 |  Wichita St.
2930  Solene Jackson            =  -2.92      146  |   -1.95 2978 |   -0.98 2538 |  -18.91 2730 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  ADENA.WEBSTER             =  -2.92      445  |   -1.44 2745 |   -1.49 2851 |  -14.43 2525 |  South Carolina St.
2932  Mercy Lasu                =  -2.93      110  |   -2.00 2994 |   -0.92 2487 |  -38.29 3147 |  Morgan St.
2933  Aloni Oliver              =  -2.93      148  |   -0.69 2211 |   -2.24 3080 |  -26.09 2987 |  CSU Bakersfield
2934  Sophia Priestley          =  -2.93      155  |   -1.85 2953 |   -1.08 2618 |  -31.85 3098 |  Wagner
2935  Tyler Jones               =  -2.94      203  |   -1.27 2656 |   -1.66 2923 |  -25.27 2968 |  UT Martin
2936  Dasia Hyams               =  -2.95      315  |   -1.26 2650 |   -1.69 2930 |  -21.64 2845 |  Houston Christian
2937  Abby Price                =  -2.97      221  |   -2.02 3000 |   -0.95 2512 |  -19.44 2759 |  Maine
2938  Anaja Hall                =  -2.97      117  |   -2.17 3048 |   -0.80 2385 |  -47.35 3171 |  Southern U.
2939  Savannah Davis            =  -2.97      349  |   -0.39 1933 |   -2.58 3125 |  -10.40 2283 |  Tennessee Tech
2940  Teniesha Clarke           =  -2.98      200  |   -1.12 2537 |   -1.86 2988 |  -18.09 2696 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kayten Donley             =  -2.98      415  |   -0.67 2192 |   -2.32 3091 |  -18.20 2702 |  Oral Roberts
2942  Ella Meabon               =  -3.00      273  |   -2.19 3053 |   -0.81 2399 |  -14.67 2533 |  Colgate
2943  Aaliyah Smith             =  -3.01      256  |   -0.61 2127 |   -2.40 3107 |  -25.50 2974 |  Northern Ariz.
2944  Kiyla Fowler              =  -3.01      208  |   -1.05 2494 |   -1.96 3017 |  -27.23 3012 |  Mount St. Mary's
2945  Ella Wedin                =  -3.02      190  |   -1.48 2770 |   -1.54 2880 |  -22.29 2874 |  Saint Mary's (CA)
2946  Emma Dasovich             =  -3.02      223  |   -1.53 2804 |   -1.49 2853 |  -27.90 3026 |  Northern Ariz.
2947  Annika Corcoran           =  -3.02      173  |   -2.19 3054 |   -0.83 2411 |  -12.68 2428 |  Cleveland St.
2948  Avery Kelley              =  -3.03      319  |   -1.07 2509 |   -1.96 3016 |  -19.65 2767 |  Evansville
2949  Noemi Arvai               =  -3.04      296  |   -1.67 2865 |   -1.37 2789 |  -22.45 2882 |  Long Beach St.
2950  Phoena Dadson             =  -3.05      111  |   -1.77 2909 |   -1.28 2740 |  -35.66 3130 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Isys Dunphy               =  -3.05      133  |   -1.62 2836 |   -1.42 2814 |  -25.08 2963 |  Central Conn. St.
2952  Corynne Hauser            =  -3.05      156  |   -0.90 2377 |   -2.15 3059 |  -18.65 2719 |  Kent St.
2953  Jade Campbell             =  -3.05      131  |   -1.60 2829 |   -1.45 2832 |  -36.61 3138 |  Niagara
2954  Kati Ollilainen           =  -3.06      301  |   -2.78 3136 |   -0.28 1900 |  -15.62 2587 |  Wyoming
2955  Jailynn Clayton           =  -3.06      265  |   -2.25 3072 |   -0.81 2393 |  -23.18 2903 |  UMES
2956  Sophie Chard Peloquin     =  -3.06      114  |   -0.47 2008 |   -2.59 3127 |  -29.79 3066 |  UT Martin
2957  Corniya Clay              =  -3.07      219  |   -1.33 2687 |   -1.73 2952 |  -15.93 2611 |  Canisius
2958  Emerson Thompson          =  -3.07      241  |   -1.15 2569 |   -1.91 3003 |  -21.16 2822 |  Campbell
2959  Marley Jeffers            =  -3.07      216  |   -2.78 3135 |   -0.29 1909 |  -28.67 3043 |  UMES
2960  Noelle Hubert             =  -3.07      307  |   -2.05 3007 |   -1.02 2573 |  -23.23 2906 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Sille-Liis Mölder         =  -3.07      177  |   -2.15 3040 |   -0.92 2484 |  -20.52 2795 |  A&M-Corpus Christi
2962  Olivia Alvarez            =  -3.08      386  |   -2.00 2991 |   -1.08 2613 |  -12.99 2444 |  Maine
2963  Aliza Murray              =  -3.08      152  |   -2.52 3116 |   -0.55 2172 |  -29.90 3069 |  UMES
2964  Marianah Achol            =  -3.08      248  |   -1.54 2810 |   -1.54 2878 |  -36.91 3139 |  Texas Southern
2965  Lillian Merow             =  -3.08      125  |   -0.45 1984 |   -2.63 3129 |  -35.93 3133 |  Southeastern La.
2966  Daniella Matus            =  -3.09      130  |   -1.12 2540 |   -1.96 3018 |  -20.49 2794 |  Delaware
2967  Praise Matthews           =  -3.09      131  |   -2.58 3123 |   -0.51 2136 |  -29.24 3056 |  Le Moyne
2968  Kendal Robinson           =  -3.09      191  |   -1.50 2781 |   -1.59 2900 |   -8.92 2190 |  Wichita St.
2969  Sophia Georgiades         =  -3.09      315  |   -1.80 2929 |   -1.29 2743 |  -10.56 2299 |  Boston U.
2970  Elena Bertrand            =  -3.09      163  |   -2.23 3065 |   -0.86 2442 |  -20.40 2790 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Terren Coffil             =  -3.10      307  |   -1.04 2485 |   -2.06 3036 |  -18.53 2716 |  South Alabama
2972  Keelie Kronberger         =  -3.11      266  |   -0.99 2446 |   -2.12 3053 |  -20.80 2806 |  Oral Roberts
2973  Janessa Williams          =  -3.11      321  |   -1.64 2848 |   -1.47 2844 |  -14.94 2551 |  LIU
2974  Kara Bartels              =  -3.12      215  |   -2.50 3110 |   -0.62 2241 |  -28.19 3032 |  Central Mich.
2975  Mahogany Cottingham       =  -3.13      211  |   -3.22 3162 |   +0.09 1522 |  -27.02 3010 |  Delaware St.
2976  Heidi Smith               =  -3.13      348  |   -1.91 2971 |   -1.22 2710 |  -16.42 2632 |  Morehead St.
2977  Reese Roggenburk          =  -3.13      219  |   -2.27 3078 |   -0.86 2441 |  -26.53 2992 |  Stonehill
2978  Tocarra Johnson           =  -3.14      105  |   -2.05 3006 |   -1.09 2626 |  -22.23 2872 |  Winthrop
2979  Jayla Koser               =  -3.14      257  |   -1.98 2985 |   -1.16 2677 |  -29.85 3068 |  Mount St. Mary's
2980  Jade Brown                =  -3.15      217  |   -2.94 3151 |   -0.21 1800 |  -17.68 2681 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Michaela Bogans           =  -3.15      295  |   -2.62 3125 |   -0.53 2152 |  -34.66 3123 |  Texas Southern
2982  Kenadi Banks              =  -3.16      137  |   -1.26 2652 |   -1.90 3001 |  -41.99 3161 |  N.C. Central
2983  Hedda Hakanson            =  -3.16      121  |   -2.06 3011 |   -1.11 2637 |  -14.63 2532 |  UMass Lowell
2984  Amaya Shaw                =  -3.16      218  |   -1.83 2947 |   -1.34 2766 |  -20.03 2778 |  UNC Asheville
2985  Molly Masingale           =  -3.16      287  |   -1.97 2981 |   -1.19 2696 |  -14.09 2502 |  Wofford
2986  Indiya Bowen              =  -3.17      313  |   -1.07 2504 |   -2.10 3047 |  -21.69 2847 |  Ark.-Pine Bluff
2987  Leah Bullard              =  -3.17      149  |   -2.34 3092 |   -0.83 2408 |  -30.79 3083 |  Northern Ariz.
2988  Talia Zurinskas           =  -3.17       93  |   -1.41 2732 |   -1.76 2963 |  -26.57 2995 |  Lafayette
2989  Bray'ana Miles            =  -3.19      426  |   -1.75 2901 |   -1.43 2823 |  -21.62 2844 |  Coppin St.
2990  Asia Keels                =  -3.19      230  |   -1.67 2860 |   -1.53 2874 |  -20.06 2782 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Taziya Harris             =  -3.20      172  |   -1.14 2555 |   -2.06 3035 |  -28.62 3040 |  Alabama A&M
2992  Dallas Pierce             =  -3.20      106  |   -2.02 3001 |   -1.18 2692 |  -33.44 3111 |  Delaware St.
2993  Amy Pateman               =  -3.20       98  |   -1.61 2830 |   -1.59 2901 |  -30.44 3079 |  UC Riverside
2994  Neta Mayshar              =  -3.22      116  |   -1.63 2842 |   -1.59 2899 |  -16.63 2641 |  Vermont
2995  Jasmine Felton            =  -3.23      365  |   -1.01 2460 |   -2.22 3076 |  -17.84 2689 |  Campbell
2996  Grace Lanier              =  -3.23      340  |   -1.23 2626 |   -2.00 3024 |  -20.46 2792 |  Georgia St.
2997  Chloe Sisco               =  -3.24      181  |   -2.06 3012 |   -1.18 2691 |  -28.85 3046 |  Chicago St.
2998  Yar Manyiel               =  -3.24      164  |   -2.55 3120 |   -0.70 2297 |  -25.04 2962 |  Southeast Mo. St.
2999  Sumayah McIntosh          =  -3.24      126  |   -2.55 3119 |   -0.70 2302 |  -30.17 3077 |  Alabama A&M
3000  Shania Nichols            =  -3.25      182  |   -1.50 2785 |   -1.74 2955 |  -18.67 2720 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Gianna Ericksen           =  -3.25      228  |   -2.06 3013 |   -1.19 2695 |  -31.87 3099 |  LSU New Orleans
3002  Megan Sias                =  -3.25      215  |   -0.61 2130 |   -2.64 3131 |  -31.27 3088 |  Stonehill
3003  Alecia Doyle              =  -3.26      268  |   -2.51 3114 |   -0.74 2340 |  -12.49 2411 |  NIU
3004  Tajenae Gooden            =  -3.26      295  |   -0.03 1580 |   -3.24 3165 |  -31.13 3086 |  LSU New Orleans
3005  Nikki Stanic              =  -3.28      184  |   -1.46 2760 |   -1.81 2980 |  -23.59 2918 |  Houston Christian
3006  Aaliyah Baldwin           =  -3.28      278  |   -2.05 3010 |   -1.23 2715 |  -22.36 2880 |  Georgia St.
3007  Addison Melton            =  -3.32      300  |   -0.74 2253 |   -2.58 3124 |  -16.07 2620 |  Tennessee St.
3008  Kate Allard               =  -3.32      346  |   -0.48 2019 |   -2.84 3143 |  -10.19 2273 |  Boston U.
3009  Jamie Kent                =  -3.32      316  |   -1.00 2454 |   -2.32 3092 |  -21.29 2828 |  Merrimack
3010  Shaniyah McCarthy         =  -3.33      152  |   -0.85 2341 |   -2.49 3117 |  -27.67 3024 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Nahia Esnaola             =  -3.35      174  |   -1.79 2923 |   -1.57 2892 |  -34.77 3124 |  Wagner
3012  Armanda Sindalawa         =  -3.38      262  |   -2.18 3050 |   -1.20 2699 |   -9.46 2227 |  UTEP
3013  Katie Leonard             =  -3.38      223  |   -1.62 2835 |   -1.77 2966 |  -14.19 2509 |  Cornell
3014  Diamond Fields            =  -3.39      158  |   -1.86 2963 |   -1.53 2873 |  -12.83 2435 |  St. Bonaventure
3015  Janae Tyler               =  -3.39      136  |   -1.86 2964 |   -1.52 2872 |  -30.57 3080 |  Kent St.
3016  Krystal Haddock           =  -3.39      227  |   -2.18 3052 |   -1.20 2704 |  -22.34 2876 |  Presbyterian
3017  Avari Berry               =  -3.39      356  |   -1.12 2536 |   -2.28 3086 |  -16.15 2625 |  McNeese
3018  Olivia Hilliard           =  -3.40      172  |   -1.65 2851 |   -1.75 2959 |  -15.33 2574 |  East Carolina
3019  Eli Clark                 =  -3.41      285  |   -1.69 2879 |   -1.72 2946 |  -21.83 2851 |  Le Moyne
3020  Princess Anderson         =  -3.42      318  |   -2.11 3028 |   -1.31 2756 |  -24.41 2940 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Lihi Azouri               =  -3.43      193  |   -1.09 2516 |   -2.34 3099 |  -21.99 2857 |  Saint Mary's (CA)
3022  Zoe Newland               =  -3.45      308  |   -1.69 2876 |   -1.76 2964 |  -22.34 2878 |  Southeast Mo. St.
3023  Ava Sollenne              =  -3.45      135  |   -1.49 2779 |   -1.96 3015 |  -22.76 2889 |  Quinnipiac
3024  Mackenzie Joseph          =  -3.45      140  |   -2.21 3060 |   -1.24 2721 |  -35.91 3132 |  LSU New Orleans
3025  Mia Brockmeyer            =  -3.45       94  |   -1.58 2825 |   -1.87 2996 |  -31.72 3095 |  Colgate
3026  Maya McCorkle             =  -3.46      296  |   -2.74 3131 |   -0.72 2313 |  -25.39 2972 |  Delaware St.
3027  Dessirae Ulmer            =  -3.50      119  |   -1.78 2922 |   -1.73 2948 |  -36.40 3135 |  Cal Poly
3028  Joy Osigwe                =  -3.51      136  |   -1.27 2653 |   -2.24 3081 |  -21.21 2825 |  Fordham
3029  Laila Hankerson           =  -3.52      214  |   -1.98 2986 |   -1.54 2877 |  -18.96 2734 |  Colgate
3030  Jaida Helm                =  -3.53      219  |   -1.35 2694 |   -2.18 3069 |  -28.87 3047 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Alana Shields             =  -3.54      154  |   -1.21 2611 |   -2.33 3096 |  -38.03 3146 |  Prairie View
3032  Asia Wilson               =  -3.54      305  |   -1.32 2677 |   -2.22 3075 |  -13.32 2468 |  Buffalo
3033  Makayla Legette           =  -3.55      249  |   -2.00 2992 |   -1.55 2883 |  -21.13 2820 |  Gardner-Webb
3034  Erin Henry                =  -3.56      232  |   -2.26 3073 |   -1.30 2754 |  -18.45 2709 |  ULM
3035  Mariam Alowonle           =  -3.57      135  |   -1.95 2979 |   -1.63 2917 |  -39.67 3154 |  Grambling
3036  Cadence Johnson           =  -3.58      154  |   -2.16 3045 |   -1.42 2811 |  -20.74 2802 |  UAlbany
3037  Kennedy Coles             =  -3.59      188  |   -1.88 2966 |   -1.71 2943 |  -28.42 3036 |  Niagara
3038  Demya Porter              =  -3.61      183  |   -2.15 3038 |   -1.46 2839 |  -37.33 3141 |  Southern U.
3039  Dejah Morris              =  -3.61      190  |   -1.44 2749 |   -2.16 3066 |  -39.18 3151 |  Texas Southern
3040  Taryn Thompson            =  -3.61      143  |   -2.32 3088 |   -1.29 2747 |  -27.47 3020 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Laura Ring                =  -3.61      235  |   -1.46 2764 |   -2.15 3060 |  -11.50 2362 |  Manhattan
3042  Jordan Brooks             =  -3.61      158  |   -2.00 2993 |   -1.61 2913 |  -25.97 2983 |  Gardner-Webb
3043  Kaylynn Janes             =  -3.62      160  |   -3.00 3153 |   -0.61 2235 |  -27.46 3019 |  UNI
3044  Faye Williams             =  -3.62      235  |   -2.59 3124 |   -1.03 2584 |  -26.78 3003 |  Southeast Mo. St.
3045  Lenora Nkangwen           =  -3.62      169  |   -2.21 3058 |   -1.42 2809 |  -35.90 3131 |  Mount St. Mary's
3046  Sophia Ross               =  -3.63      125  |   -2.80 3137 |   -0.83 2418 |  -26.86 3004 |  UNC Asheville
3047  Danaeja Romero- Ah Sam    =  -3.64      258  |   -1.69 2877 |   -1.95 3014 |  -26.87 3005 |  Georgia St.
3048  Julieta Ceja              =  -3.64      349  |   -3.37 3165 |   -0.27 1893 |  -17.82 2687 |  South Alabama
3049  Karmen McDuffie           =  -3.66      101  |   -1.80 2931 |   -1.86 2989 |  -43.48 3165 |  Mount St. Mary's
3050  Annarose Tyre             =  -3.67      333  |   -0.60 2122 |   -3.06 3159 |  -14.93 2549 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Camryn Golston            =  -3.67      261  |   -0.52 2052 |   -3.15 3161 |  -20.89 2809 |  South Alabama
3052  Briana Young              =  -3.67      181  |   -2.23 3063 |   -1.44 2828 |  -18.20 2704 |  Buffalo
3053  Zaria Hurston             =  -3.68      246  |   -2.51 3115 |   -1.16 2680 |  -39.00 3149 |  Southern U.
3054  Keona McGee               =  -3.68      312  |   -1.20 2604 |   -2.48 3116 |  -26.37 2991 |  Chicago St.
3055  Aaliyah Youngblood        =  -3.69      335  |   -0.73 2240 |   -2.96 3153 |   -6.41 1989 |  Indiana St.
3056  Marina Artero             =  -3.69      373  |   -2.35 3093 |   -1.34 2769 |  -22.16 2866 |  Evansville
3057  Ava Smith                 =  -3.71      269  |   -1.85 2952 |   -1.86 2993 |  -19.77 2770 |  Utah Tech
3058  Vanessa Wimberly          =  -3.72      260  |   -1.82 2941 |   -1.89 3000 |  -24.62 2948 |  Alabama A&M
3059  Delaney Cooper            =  -3.72      184  |   -2.20 3056 |   -1.52 2867 |  -29.48 3061 |  Coppin St.
3060  Natalie Huff              =  -3.72      268  |   -1.07 2510 |   -2.65 3132 |  -26.59 2996 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Natalie Barnes            =  -3.74      213  |   -1.80 2928 |   -1.94 3011 |  -21.23 2826 |  Samford
3062  Blessing Teamer           =  -3.75      131  |   -2.31 3087 |   -1.43 2820 |  -29.35 3060 |  Little Rock
3063  Sarah Hurley              =  -3.75      216  |   -1.29 2663 |   -2.46 3113 |  -14.43 2524 |  Cleveland St.
3064  Aunyai' Deere             =  -3.76      269  |   -1.89 2968 |   -1.86 2991 |  -26.02 2985 |  Chicago St.
3065  Rosie Akot                =  -3.76      143  |   -3.01 3154 |   -0.75 2345 |  -33.92 3114 |  Long Beach St.
3066  Kailyn Berry              =  -3.76      236  |   -1.64 2849 |   -2.12 3052 |  -26.25 2990 |  Long Beach St.
3067  Triniti Ralston           =  -3.77      252  |   -2.30 3081 |   -1.47 2841 |  -29.05 3053 |  Bellarmine
3068  Bailey Burns              =  -3.77      190  |   -2.66 3128 |   -1.11 2643 |  -43.77 3166 |  Texas Southern
3069  Layla Mapp                =  -3.78      113  |   -1.52 2798 |   -2.26 3084 |  -42.30 3162 |  Wagner
3070  Sidney Skrobot            =  -3.79      134  |   -3.22 3161 |   -0.57 2183 |  -25.25 2967 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Leigha Acoff              =  -3.79      192  |   -2.05 3004 |   -1.75 2956 |  -34.08 3117 |  Bellarmine
3072  Ixana Winters             =  -3.80      357  |   -2.25 3071 |   -1.55 2886 |  -25.10 2964 |  Mississippi Val.
3073  Nicora Patrick            =  -3.80      143  |   -2.03 3002 |   -1.76 2965 |  -24.56 2943 |  Central Conn. St.
3074  Lucia Chico Fernandez     =  -3.81      128  |   -1.66 2856 |   -2.15 3058 |  -36.49 3136 |  Long Beach St.
3075  Maja Dilen                =  -3.82      201  |   -1.66 2857 |   -2.16 3065 |  -23.45 2910 |  Wright St.
3076  Jada Landers              =  -3.83      194  |   -2.90 3147 |   -0.93 2497 |  -37.82 3145 |  Texas Southern
3077  Izabella Asp              =  -3.83      150  |   -1.32 2682 |   -2.51 3119 |  -16.15 2624 |  UMass Lowell
3078  Niah Rhodes               =  -3.87      243  |   -0.35 1885 |   -3.52 3171 |  -22.01 2859 |  Florida A&M
3079  Talia Harris              =  -3.88      248  |   -1.94 2977 |   -1.94 3010 |  -23.08 2899 |  Kent St.
3080  Clara Glad                =  -3.88      387  |   -2.16 3042 |   -1.72 2945 |  -20.94 2813 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Mihjae Hayes              =  -3.90      354  |   -1.61 2833 |   -2.29 3087 |  -27.40 3017 |  Morgan St.
3082  Jah'Nae Stevens           =  -3.90      131  |   -1.55 2812 |   -2.35 3103 |  -28.25 3033 |  Central Conn. St.
3083  Payton Futch              =  -3.91      188  |   -2.31 3084 |   -1.60 2907 |  -23.59 2917 |  Little Rock
3084  Chrishunti Walker         =  -3.92       89  |   -2.08 3023 |   -1.84 2985 |  -49.15 3173 |  Alcorn
3085  Jayden Scott              =  -3.93      349  |   -1.21 2609 |   -2.72 3139 |  -20.24 2787 |  Evansville
3086  Asha Walker               =  -3.93      122  |   -2.36 3096 |   -1.57 2894 |  -32.29 3103 |  A&M-Corpus Christi
3087  Kayla Lindsey             =  -3.93      214  |   -2.76 3133 |   -1.18 2690 |  -20.14 2784 |  ULM
3088  Nina Višnjevac            =  -3.96      181  |   -0.60 2121 |   -3.36 3167 |  -22.11 2861 |  American
3089  Gabrielle Edo             =  -3.96      213  |   -2.55 3121 |   -1.41 2804 |  -34.61 3122 |  LSU New Orleans
3090  Breana Delaney            =  -3.97      237  |   -1.86 2961 |   -2.11 3048 |  -29.25 3057 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Valentina Vrcan           =  -3.98      295  |   -2.06 3015 |   -1.92 3004 |  -17.00 2657 |  Central Conn. St.
3092  LaNicia Parker            =  -3.99      290  |   -2.36 3100 |   -1.62 2916 |  -19.35 2754 |  UNC Asheville
3093  Jordan Jackson            =  -4.00      310  |   -0.80 2300 |   -3.20 3163 |  -23.26 2907 |  Houston Christian
3094  Lamaria Estridge          =  -4.02      213  |   -1.19 2595 |   -2.83 3142 |  -26.10 2989 |  Saint Peter's
3095  Coumba Keita              =  -4.02      204  |   -3.13 3159 |   -0.89 2465 |  -32.92 3106 |  Bellarmine
3096  Nihoa Dunn                =  -4.03      268  |   -1.06 2503 |   -2.96 3154 |  -21.92 2853 |  Portland St.
3097  Sophie Locatelli          =  -4.03      353  |   -3.01 3155 |   -1.03 2581 |  -19.92 2775 |  Stetson
3098  Mia Smith                 =  -4.04      142  |   -1.78 2921 |   -2.26 3085 |  -32.11 3101 |  Lipscomb
3099  Janai Jordan              =  -4.07      245  |   -2.07 3018 |   -2.00 3025 |  -18.98 2737 |  West Florida
3100  Sophia Zufelt             =  -4.09      256  |   -1.42 2737 |   -2.66 3134 |  -21.70 2848 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jacque Giron              =  -4.09      155  |   -2.99 3152 |   -1.11 2644 |  -40.62 3158 |  Prairie View
3102  Madison Holden            =  -4.10      322  |   -0.96 2417 |   -3.14 3160 |  -23.56 2914 |  Grambling
3103  Amanda Baumgarte          =  -4.11      299  |   -2.36 3097 |   -1.75 2958 |  -11.51 2363 |  Manhattan
3104  Tacko Sy                  =  -4.11      130  |   -2.07 3019 |   -2.04 3030 |  -43.13 3164 |  Bellarmine
3105  TRINITY.BUTLER            =  -4.12      250  |   -2.30 3082 |   -1.82 2981 |  -19.32 2750 |  South Carolina St.
3106  CHASE.THOMAS              =  -4.12      460  |   -2.17 3049 |   -1.95 3012 |  -15.63 2589 |  South Carolina St.
3107  Dacarra Ward              =  -4.12      270  |   -1.97 2980 |   -2.15 3061 |  -24.68 2951 |  Southeast Mo. St.
3108  Rhian Comery              =  -4.16      340  |   -0.71 2233 |   -3.45 3168 |  -28.26 3035 |  LSU New Orleans
3109  Chloe Crawford            =  -4.17      164  |   -2.01 2998 |   -2.16 3064 |  -41.20 3159 |  N.C. Central
3110  Jadaya Branch             =  -4.18      316  |   -2.11 3027 |   -2.07 3038 |  -28.07 3029 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Gaia Castelli             =  -4.20      261  |   -1.85 2955 |   -2.35 3100 |  -27.49 3021 |  Northern Ky.
3112  Kayce Hyman               =  -4.21      268  |   -2.54 3117 |   -1.67 2924 |  -30.13 3076 |  Bellarmine
3113  Lena Most                 =  -4.21      105  |   -1.20 2603 |   -3.01 3157 |  -40.09 3155 |  Cal Poly
3114  Genesis Schneeberg        =  -4.22      237  |   -2.16 3044 |   -2.05 3034 |  -24.76 2953 |  Campbell
3115  Ahmani Klabunde           =  -4.22      207  |   -1.64 2845 |   -2.58 3126 |  -21.94 2855 |  Queens (NC)
3116  Sierra Chambers           =  -4.25      314  |   -2.34 3091 |   -1.92 3007 |  -14.38 2518 |  Nevada
3117  Jailenn Green             =  -4.27      216  |   -1.80 2933 |   -2.47 3114 |  -31.88 3100 |  Central Mich.
3118  Mazzy O'Brien             =  -4.29      204  |   -2.89 3145 |   -1.40 2801 |  -30.02 3073 |  Chicago St.
3119  Nseije Ortiz              =  -4.30      247  |   -2.54 3118 |   -1.76 2960 |  -22.55 2886 |  CSU Bakersfield
3120  Jahzara Leamon            =  -4.30      112  |   -2.13 3032 |   -2.17 3068 |  -48.23 3172 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Zara Sestan               =  -4.34      342  |   -3.50 3167 |   -0.83 2420 |  -25.29 2969 |  Charleston So.
3122  Skye Pepp                 =  -4.34      322  |   -2.90 3149 |   -1.43 2821 |  -26.66 2999 |  Delaware St.
3123  Becca Milon               =  -4.36      225  |   -2.27 3077 |   -2.09 3041 |  -27.97 3027 |  Northwestern St.
3124  Alana Powell              =  -4.36      321  |   -2.46 3104 |   -1.91 3002 |  -28.91 3048 |  Mount St. Mary's
3125  Jayla Cornelius           =  -4.38      287  |   -1.83 2949 |   -2.55 3123 |  -38.66 3148 |  Texas Southern
3126  DeAvion Wilson            =  -4.38      322  |   -2.04 3003 |   -2.34 3098 |  -35.53 3127 |  Texas Southern
3127  Micah Cooper              =  -4.39      240  |   -1.17 2581 |   -3.22 3164 |  -32.74 3104 |  Southeastern La.
3128  Gabby Sweeney             =  -4.39      184  |   -2.84 3140 |   -1.55 2884 |  -18.92 2732 |  Rider
3129  Violeta Rojas             =  -4.45      227  |   -2.82 3139 |   -1.63 2918 |  -31.50 3092 |  Niagara
3130  Courtney Swider           =  -4.47      176  |   -2.17 3046 |   -2.30 3089 |  -25.73 2977 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Abigail Shoff             =  -4.47      308  |   -2.48 3107 |   -2.00 3023 |  -20.77 2803 |  Saint Mary's (CA)
3132  Zainab Olalekan           =  -4.50      186  |   -1.65 2854 |   -2.85 3144 |  -18.98 2736 |  UTEP
3133  Taylor Crawford           =  -4.61      134  |   -1.67 2866 |   -2.94 3151 |  -37.76 3144 |  Mississippi Val.
3134  Shiriah Harris            =  -4.62      157  |   -2.76 3134 |   -1.85 2987 |  -29.96 3072 |  Gardner-Webb
3135  Rylee Sagester            =  -4.66      279  |   -1.19 2597 |   -3.47 3169 |  -22.34 2877 |  Wright St.
3136  Valentina Saric           =  -4.67      283  |   -3.71 3171 |   -0.97 2528 |  -30.88 3085 |  Mount St. Mary's
3137  Dzenifera Rieksta         =  -4.68      231  |   -2.16 3043 |   -2.52 3121 |  -31.47 3091 |  Northern Ky.
3138  Iva Cholakoska            =  -4.68      226  |   -2.31 3086 |   -2.37 3104 |  -32.24 3102 |  Charleston So.
3139  Jada Johnson              =  -4.72      102  |   -0.97 2427 |   -3.75 3173 |  -49.93 3174 |  Wagner
3140  Kaylie Carr               =  -4.73      193  |   -2.89 3146 |   -1.84 2986 |  -37.35 3142 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Jada Morgan               =  -4.74      117  |   -2.66 3127 |   -2.08 3039 |  -45.94 3168 |  Alcorn
3142  Lauren Cummings           =  -4.80      215  |   -2.14 3035 |   -2.66 3133 |  -33.95 3115 |  Charleston So.
3143  Alivia Landy              =  -4.82      248  |   -4.15 3173 |   -0.67 2272 |  -34.36 3119 |  Wagner
3144  Alyssa Febres             =  -4.84      218  |   -2.21 3059 |   -2.63 3130 |  -26.92 3007 |  Presbyterian
3145  Eva Andrews               =  -4.86      277  |   -2.14 3036 |   -2.72 3138 |  -31.18 3087 |  Mount St. Mary's
3146  Shrouq Amer               =  -4.88      332  |   -2.47 3105 |   -2.41 3108 |  -34.07 3116 |  N.C. Central
3147  Jalyn Moore               =  -4.96      301  |   -2.42 3102 |   -2.54 3122 |  -27.57 3022 |  Niagara
3148  Agatha Agba               =  -4.99      185  |   -2.48 3108 |   -2.51 3118 |  -39.28 3152 |  Wagner
3149  Janna Dauer               =  -5.00      136  |   -2.87 3143 |   -2.13 3054 |  -46.57 3169 |  Wagner
3150  Sophia Edwin              =  -5.03      382  |   -2.87 3144 |   -2.15 3062 |  -28.06 3028 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Alisha Nunley             =  -5.06      213  |   -3.52 3168 |   -1.54 2882 |  -44.04 3167 |  Southern U.
3152  Telynn Lee-Rose           =  -5.07      332  |   -2.86 3142 |   -2.21 3074 |  -28.95 3050 |  Mississippi Val.
3153  Ja'la Douglas             =  -5.08      287  |   -2.11 3031 |   -2.96 3155 |  -31.56 3093 |  Mississippi Val.
3154  Jillian Dingler           =  -5.08      411  |   -3.41 3166 |   -1.68 2926 |  -17.54 2677 |  Central Conn. St.
3155  JADORE.HAYES.HAYES        =  -5.08      272  |   -2.15 3039 |   -2.93 3149 |  -23.22 2905 |  South Carolina St.
3156  Destinie Gordon           =  -5.11      348  |   -2.20 3057 |   -2.90 3147 |  -29.67 3064 |  LSU New Orleans
3157  Joi Williams              =  -5.17      288  |   -3.65 3170 |   -1.52 2870 |  -26.01 2984 |  Merrimack
3158  Sami Mancini              =  -5.20      225  |   -1.68 2872 |   -3.52 3170 |  -31.84 3097 |  Utah St.
3159  Kenya Ramsey              =  -5.24      114  |   -3.08 3157 |   -2.16 3063 |  -55.68 3175 |  Morgan St.
3160  Kaiden Kreinhagen         =  -5.25      404  |   -2.49 3109 |   -2.76 3141 |  -23.51 2912 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Saray White               =  -5.29      153  |   -2.14 3033 |   -3.15 3162 |  -27.90 3025 |  CSUN
3162  Bryana Block              =  -5.45      377  |   -3.53 3169 |   -1.92 3005 |  -29.17 3055 |  Mississippi Val.
3163  Sierra Patricio           =  -5.48      253  |   -2.81 3138 |   -2.67 3135 |  -29.96 3071 |  Saint Peter's
3164  Skylah Kemp               =  -5.55      253  |   -1.72 2886 |   -3.83 3175 |  -33.43 3110 |  Delaware St.
3165  Grace Strickland          =  -5.56      262  |   -3.10 3158 |   -2.46 3112 |  -41.58 3160 |  Texas Southern
3166  Sydnei Marshall           =  -5.81      352  |   -2.15 3037 |   -3.67 3172 |  -30.85 3084 |  Mississippi Val.
3167  Sofia Ekh                 =  -5.94      360  |   -3.01 3156 |   -2.93 3150 |  -28.46 3038 |  Charleston So.
3168  Jisca Bila                =  -5.96      193  |   -2.90 3148 |   -3.06 3158 |  -40.57 3156 |  Niagara
3169  Mia Carter                =  -6.05      246  |   -3.32 3164 |   -2.72 3140 |  -32.91 3105 |  Chicago St.
3170  Chardae Rumph             =  -6.09      161  |   -3.14 3160 |   -2.95 3152 |  -46.96 3170 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Victoria Morris           =  -6.11      396  |   -3.24 3163 |   -2.87 3146 |  -34.57 3121 |  N.C. Central
3172  Eboni Clay                =  -6.57      314  |   -4.53 3175 |   -2.04 3031 |  -39.04 3150 |  N.C. Central
3173  Joyce Mulumba             =  -6.62      223  |   -2.86 3141 |   -3.76 3174 |  -40.61 3157 |  Mississippi Val.
3174  Lana Beslic               =  -6.95      266  |   -4.25 3174 |   -2.70 3136 |  -39.45 3153 |  Wagner
3175  Marisa Gant               =  -7.41      265  |   -4.06 3172 |   -3.35 3166 |  -37.24 3140 |  Chicago St.
```
