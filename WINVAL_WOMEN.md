# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-13. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 13 Sunday, 1830 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 86+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.05      411  |   +5.77    2 |   +4.28    2 |  +52.06    2 |  LSU
   2  JuJu Watkins              =  +9.47      350  |   +4.95   14 |   +4.52    1 |  +37.76   47 |  Southern California
   3  Jada Williams             =  +9.40      408  |   +5.16   10 |   +4.24    3 |  +50.83    5 |  LSU
   4  Syla Swords               =  +9.09      350  |   +5.48    5 |   +3.61   13 |  +44.57   17 |  Michigan
   5  Olivia Olson              =  +8.74      341  |   +5.10   11 |   +3.63   11 |  +44.67   16 |  Michigan
   6  Te'Yala Delfosse          =  +8.21      331  |   +5.37    6 |   +2.84   53 |  +43.57   24 |  Michigan
   7  Ajsa Sivka                =  +8.17      293  |   +4.70   22 |   +3.47   17 |  +43.08   26 |  Kentucky
   8  Zamareya Jones            =  +8.06      359  |   +4.93   17 |   +3.13   28 |  +35.75   65 |  Louisville
   9  Jayda Clark               =  +8.03      333  |   +4.91   19 |   +3.11   29 |  +40.63   33 |  Texas
  10  Tessa Johnson             =  +7.95      355  |   +5.07   12 |   +2.87   50 |  +31.41  113 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +7.94      272  |   +6.04    1 |   +1.90  238 |  +46.68   10 |  Texas
  12  Aubrey Galvan             =  +7.81      384  |   +5.28    7 |   +2.53   86 |  +34.16   81 |  Vanderbilt
  13  Grace Knox                =  +7.79      314  |   +3.82   49 |   +3.98    5 |  +53.91    1 |  LSU
  14  Hannah Hidalgo            =  +7.65      411  |   +5.21    8 |   +2.43   95 |  +30.85  122 |  Notre Dame
  15  Madison Booker            =  +7.39      353  |   +4.94   16 |   +2.45   92 |  +38.51   43 |  Texas
  16  Saniyah Hall              =  +7.37      309  |   +4.42   31 |   +2.95   42 |  +36.90   55 |  Southern California
  17  Kendall Dudley            =  +7.36      295  |   +4.61   24 |   +2.75   64 |  +43.69   23 |  Michigan
  18  Dallas Loughridge         =  +7.19      304  |   +4.94   15 |   +2.25  130 |  +44.16   22 |  Michigan
  19  Jaloni Cambridge          =  +7.15      356  |   +5.17    9 |   +1.98  210 |  +29.06  152 |  Ohio St.
  20  Joyce Edwards             =  +7.11      299  |   +4.40   32 |   +2.70   67 |  +32.80   93 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Berry Wallace             =  +7.03      295  |   +5.57    3 |   +1.46  401 |  +40.70   32 |  Illinois
  22  Donovyn Hunter            =  +6.97      311  |   +3.59   66 |   +3.38   20 |  +30.80  124 |  UCLA
  23  Bryanna Preston           =  +6.91      266  |   +4.70   23 |   +2.21  147 |  +39.06   40 |  Texas
  24  Jazzy Davidson            =  +6.85      339  |   +5.00   13 |   +1.85  254 |  +34.52   78 |  Southern California
  25  Chloe Kitts               =  +6.84      259  |   +3.80   51 |   +3.04   34 |  +32.57   98 |  South Carolina
  26  Jadyn Wooten              =  +6.83      403  |   +4.40   33 |   +2.43   96 |  +33.85   84 |  TCU
  27  Tianna Thompson           =  +6.81      306  |   +4.46   30 |   +2.35  109 |  +39.43   39 |  Baylor
  28  Yuting Deng               =  +6.81      317  |   +5.49    4 |   +1.32  456 |  +28.06  167 |  Oklahoma St.
  29  Gabby Minus               =  +6.78      272  |   +3.75   54 |   +3.03   35 |  +36.49   58 |  Tennessee
  30  Jenica Lewis              =  +6.74      330  |   +4.93   18 |   +1.81  270 |  +31.22  115 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tajianna Roberts          =  +6.72      359  |   +4.46   29 |   +2.25  129 |  +31.54  110 |  Louisville
  32  Sarah Strong              =  +6.67      408  |   +3.47   73 |   +3.20   27 |  +14.51  530 |  UConn
  33  MiLaysia Fulwiley         =  +6.64      281  |   +2.83  129 |   +3.81    8 |  +49.97    6 |  LSU
  34  Monique Bobongie          =  +6.64      282  |   +3.32   89 |   +3.32   22 |  +36.23   62 |  Michigan St.
  35  Clara Strack              =  +6.55      256  |   +3.33   88 |   +3.22   26 |  +43.14   25 |  Kentucky
  36  Gal Raviv                 =  +6.55      358  |   +3.77   53 |   +2.78   57 |  +29.52  144 |  Miami (FL)
  37  Imari Berry               =  +6.50      316  |   +4.52   27 |   +1.99  207 |  +35.00   71 |  Louisville
  38  Kylee Kitts               =  +6.49      286  |   +3.72   55 |   +2.77   62 |  +31.79  105 |  Ohio St.
  39  Agot Makeer               =  +6.40      302  |   +4.77   20 |   +1.63  326 |  +28.34  162 |  South Carolina
  40  Laila Reynolds            =  +6.38      283  |   +2.79  134 |   +3.59   14 |  +47.82    8 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Sienna Betts              =  +6.34      266  |   +2.79  135 |   +3.55   15 |  +31.69  107 |  UCLA
  42  Kaylene Smikle            =  +6.30      337  |   +3.90   43 |   +2.40   99 |  +29.95  139 |  Tennessee
  43  Grace Grocholski          =  +6.28      354  |   +3.51   69 |   +2.77   60 |  +27.00  187 |  Minnesota
  44  Avery Howell              =  +6.28      331  |   +4.21   34 |   +2.07  187 |  +30.07  137 |  Washington
  45  Ashlynn Shade             =  +6.27      359  |   +4.56   25 |   +1.70  301 |  +15.85  485 |  UConn
  46  KK Arnold                 =  +6.15      345  |   +3.14  103 |   +3.01   38 |  +16.44  461 |  UConn
  47  Trinity Turner            =  +6.10      354  |   +3.97   39 |   +2.13  166 |  +34.55   77 |  Baylor
  48  Kate Koval                =  +6.08      309  |   +4.04   37 |   +2.04  195 |  +36.59   57 |  Baylor
  49  Mikayla Blakes            =  +6.05      402  |   +3.64   62 |   +2.42   97 |  +30.30  134 |  Vanderbilt
  50  LeeLee Bell               =  +5.98      339  |   +2.88  122 |   +3.10   30 |  +26.97  190 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jerzy Robinson            =  +5.98      244  |   +3.67   60 |   +2.31  115 |  +32.77   94 |  South Carolina
  52  ZaKiyah Johnson           =  +5.94      311  |   +3.33   87 |   +2.61   75 |  +50.98    4 |  LSU
  53  Destiny Jackson           =  +5.92      180  |   +3.66   61 |   +2.26  127 |  +49.72    7 |  Illinois
  54  Talaysia Cooper           =  +5.89      278  |   +1.85  363 |   +4.03    4 |  +30.81  123 |  Ole Miss
  55  Kennedy Smith             =  +5.87      326  |   +3.70   57 |   +2.18  151 |  +32.03  102 |  Southern California
  56  Amiah Hargrove            =  +5.84      228  |   +2.04  303 |   +3.81    9 |  +40.54   34 |  Nebraska
  57  Addy Nyemchek             =  +5.83      327  |   +4.09   36 |   +1.74  284 |  +26.65  199 |  Indiana
  58  Samyha Suffren            =  +5.79      285  |   +3.81   50 |   +1.98  208 |  +29.20  150 |  Virginia Tech
  59  Jovana Popovic            =  +5.77      398  |   +2.99  108 |   +2.78   59 |  +12.98  578 |  UConn
  60  Zya Vann                  =  +5.74      253  |   +3.51   70 |   +2.23  140 |  +40.54   35 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Mackenly Randolph         =  +5.72      229  |   +4.50   28 |   +1.21  527 |  +33.83   86 |  Louisville
  62  Clara Bielefeld           =  +5.71      261  |   +2.17  266 |   +3.54   16 |  +37.51   51 |  TCU
  63  Jordyn Jackson            =  +5.71      227  |   +3.83   48 |   +1.88  241 |  +32.24  100 |  Maryland
  64  Addi Mack                 =  +5.67      337  |   +2.79  132 |   +2.87   51 |  +24.21  252 |  Maryland
  65  Sahara Williams           =  +5.65      376  |   +3.37   80 |   +2.28  123 |  +25.77  210 |  Oklahoma
  66  Diana Collins             =  +5.65      255  |   +2.60  175 |   +3.05   33 |  +39.55   37 |  Kentucky
  67  Emely Rodriguez           =  +5.63      269  |   +1.79  387 |   +3.84    7 |  +21.23  331 |  Syracuse
  68  Jacy Abii                 =  +5.62      337  |   +3.46   75 |   +2.16  157 |  +30.04  138 |  Notre Dame
  69  Britt Prince              =  +5.57      300  |   +3.35   85 |   +2.22  141 |  +35.25   68 |  Nebraska
  70  Chazadi Wright            =  +5.57      395  |   +3.34   86 |   +2.23  139 |  +23.05  278 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Solè Williams             =  +5.57      326  |   +3.69   59 |   +1.88  244 |  +23.89  263 |  Florida St.
  72  Kennedy Blair             =  +5.54      310  |   +3.24   95 |   +2.30  117 |  +32.10  101 |  Michigan St.
  73  Sayvia Sellers            =  +5.54      316  |   +4.01   38 |   +1.53  360 |  +29.28  148 |  Washington
  74  Asia Boone                =  +5.52      278  |   +3.31   91 |   +2.22  145 |  +38.11   45 |  Kentucky
  75  Jade Tillman              =  +5.52      203  |   +3.60   64 |   +1.92  229 |  +34.99   72 |  Ole Miss
  76  Liv McGill                =  +5.50      307  |   +3.77   52 |   +1.73  289 |  +26.33  204 |  Oklahoma St.
  77  Milou van Vliet           =  +5.49      156  |   +2.88  124 |   +2.61   76 |  +29.24  149 |  Fairfield
  78  Gretchen Dolan            =  +5.48      243  |   +3.47   74 |   +2.01  201 |  +40.26   36 |  Illinois
  79  Taylor Stremlow           =  +5.46      256  |   +3.69   58 |   +1.77  278 |  +27.66  176 |  Iowa
  80  Riley Nelson              =  +5.42      211  |   +1.96  321 |   +3.46   18 |  +24.20  253 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Favour Nwaedozi           =  +5.40      262  |   +3.37   81 |   +2.03  197 |  +28.55  159 |  Mississippi St.
  82  Aaliyah Crump             =  +5.39      227  |   +2.46  203 |   +2.92   47 |  +23.23  276 |  Duke
  83  Jessica Dimaro            =  +5.38      260  |   +2.41  217 |   +2.98   39 |  +30.48  126 |  Virginia Tech
  84  Courtney Ogden            =  +5.38      220  |   +2.02  309 |   +3.37   21 |  +42.37   28 |  Michigan
  85  Zahirah Walton            =  +5.28      315  |   +2.72  145 |   +2.56   81 |  +19.98  360 |  West Virginia
  86  Kathy-Emma Otto           =  +5.28      200  |   +2.35  228 |   +2.93   46 |  +36.90   56 |  Michigan St.
  87  Fadima Tall               =  +5.28      408  |   +3.92   41 |   +1.36  441 |  +12.33  610 |  Princeton
  88  Madison St. Rose          =  +5.26      351  |   +4.74   21 |   +0.52 1049 |  +28.96  154 |  Notre Dame
  89  Tamar Singer              =  +5.25      428  |   +1.30  588 |   +3.95    6 |  +26.48  201 |  Butler
  90  Allison Weidner           =  +5.24      219  |   +2.88  123 |   +2.36  106 |  +38.79   41 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jessie-May Hall           =  +5.24      279  |   +4.54   26 |   +0.70  881 |  +31.84  103 |  TCU
  92  Savannah Swords           =  +5.23      257  |   +3.31   90 |   +1.92  227 |  +36.27   61 |  Kentucky
  93  Tilda Trygger             =  +5.20      271  |   +2.91  118 |   +2.28  121 |  +30.58  125 |  Washington
  94  Taliyah Henderson         =  +5.18      289  |   +2.08  290 |   +3.10   31 |  +25.65  212 |  Clemson
  95  KK Bransford              =  +5.17      272  |   +2.34  229 |   +2.82   56 |  +27.95  169 |  UCLA
  96  Alayna West               =  +5.15      300  |   +3.08  106 |   +2.07  189 |  +32.58   97 |  Alabama
  97  Elif Istanbulluoglu       =  +5.14      238  |   +2.20  259 |   +2.94   45 |  +34.59   76 |  Louisville
  98  Amarachi Kimpson          =  +5.14      328  |   +2.59  180 |   +2.55   82 |  +28.31  164 |  Miami (FL)
  99  Leila Wells               =  +5.14      316  |   +2.37  221 |   +2.76   63 |  +26.69  198 |  Virginia Tech
 100  Jada Eads                 =  +5.13      278  |   +2.49  198 |   +2.65   71 |  +26.22  207 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Theryn Hallock            =  +5.11      276  |   +2.60  176 |   +2.51   87 |  +31.82  104 |  Michigan St.
 102  Kate Sears                =  +5.09      271  |   +2.84  128 |   +2.25  128 |  +28.04  168 |  Virginia Tech
 103  Sara Sambolic             =  +5.04      138  |   +2.60  177 |   +2.45   93 |  +44.55   18 |  Michigan St.
 104  Jordan Lee                =  +5.02      338  |   +2.78  137 |   +2.24  137 |  +27.00  188 |  South Carolina
 105  Laila Hull                =  +5.00      230  |   +2.72  146 |   +2.28  122 |  +22.88  282 |  North Carolina
 106  Uche Izoje                =  +5.00      321  |   +2.36  226 |   +2.64   73 |  +19.23  379 |  Syracuse
 107  Gia Cooke                 =  +5.00      346  |   +3.35   83 |   +1.64  323 |  +19.11  381 |  West Virginia
 108  Clara Silva               =  +4.99      339  |   +2.84  126 |   +2.15  163 |  +31.71  106 |  TCU
 109  Amari Whiting             =  +4.99      298  |   +1.69  426 |   +3.30   23 |  +24.88  235 |  Iowa
 110  Libby Fandel              =  +4.96      394  |   +3.12  104 |   +1.84  259 |  +12.88  581 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Gisella Maul              =  +4.96      308  |   +3.14  101 |   +1.82  267 |  +25.15  231 |  California
 112  Timea Gardiner            =  +4.94      253  |   +2.94  112 |   +1.99  204 |  +29.46  146 |  UCLA
 113  Lizzy Spaight             =  +4.94      157  |   +2.69  150 |   +2.25  132 |  +46.00   13 |  Texas
 114  Zakiya Stephenson         =  +4.86      341  |   +1.94  330 |   +2.92   48 |  +16.95  444 |  James Madison
 115  Tara Daye                 =  +4.86      395  |   +3.23   97 |   +1.63  327 |  +23.43  270 |  Rutgers
 116  Ahnay Adams               =  +4.82      319  |   +2.52  190 |   +2.29  119 |  +27.54  178 |  Miami (FL)
 117  Naomi White               =  +4.81      303  |   +3.08  107 |   +1.74  286 |  +24.80  236 |  Tennessee
 118  McKenna Woliczko          =  +4.81      309  |   +4.12   35 |   +0.69  891 |  +25.36  221 |  Iowa
 119  Ava Heiden                =  +4.79      293  |   +1.85  365 |   +2.94   44 |  +25.19  227 |  Iowa
 120  Brooklyn Stewart          =  +4.79      278  |   +2.88  125 |   +1.91  232 |  +27.90  171 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Anna Minaeva              =  +4.76      215  |   +2.78  136 |   +1.97  212 |  +45.65   14 |  LSU
 122  McKinna Brackens          =  +4.75      319  |   +3.44   76 |   +1.31  463 |  +27.71  175 |  Arizona St.
 123  Laci Steele               =  +4.74      241  |   +1.33  578 |   +3.41   19 |  +24.61  244 |  Wisconsin
 124  Anovia Sheals             =  +4.74      420  |   +2.97  110 |   +1.78  277 |  +10.61  692 |  George Mason
 125  Shaila Nde                =  +4.73      409  |   +2.46  206 |   +2.27  125 |  +18.37  406 |  Kansas St.
 126  Aaliyah Guyton            =  +4.69      231  |   +3.96   40 |   +0.73  859 |  +37.65   49 |  Illinois
 127  Aaliyah Chavez            =  +4.68      326  |   +2.31  234 |   +2.36  107 |  +18.93  384 |  Oklahoma
 128  Toby Fournier             =  +4.67      198  |   +2.41  213 |   +2.25  131 |  +22.39  295 |  Duke
 129  Kate Harpring             =  +4.65      348  |   +2.55  185 |   +2.10  178 |  +14.46  531 |  North Carolina
 130  Natalie Potts             =  +4.64      231  |   +3.14  102 |   +1.50  374 |  +36.47   59 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brihanna Crittendon       =  +4.63      186  |   +1.02  739 |   +3.62   12 |  +39.50   38 |  Texas
 132  Alicia Tournebize         =  +4.60      126  |   +2.15  271 |   +2.45   91 |  +44.22   21 |  South Carolina
 133  Desiree Wooten            =  +4.54      425  |   +2.61  171 |   +1.94  222 |  +12.46  601 |  NC State
 134  Ayla McDowell             =  +4.54       93  |   +2.20  261 |   +2.34  111 |  +51.42    3 |  South Carolina
 135  Ava Watson                =  +4.54      323  |   +2.19  264 |   +2.35  110 |  +23.89  262 |  Ohio St.
 136  Daniela Abies             =  +4.53      301  |   +2.62  167 |   +1.91  234 |  +18.47  399 |  St. John's (NY)
 137  Rashunda Jones            =  +4.52      330  |   +2.65  158 |   +1.87  249 |  +26.85  193 |  Arizona St.
 138  Jess-Mine Zodia           =  +4.51      184  |   +2.44  208 |   +2.07  188 |  +34.12   82 |  Miami (FL)
 139  Aniya Trent               =  +4.51      269  |   +2.32  231 |   +2.19  149 |  +26.82  194 |  Virginia Tech
 140  Taissa Queiroz            =  +4.50      255  |   +1.66  434 |   +2.84   54 |  +20.09  357 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Kailey Woolston           =  +4.48      350  |   +2.49  199 |   +2.00  203 |  +21.17  334 |  BYU
 142  Karlee White              =  +4.48      386  |   +3.35   84 |   +1.13  574 |   +8.30  825 |  Harvard
 143  Skye Belker               =  +4.42      402  |   +1.69  428 |   +2.73   66 |  +11.60  646 |  Princeton
 144  Devin Coppinger           =  +4.40      310  |   +3.43   77 |   +0.97  674 |  +26.74  197 |  Washington
 145  Lety Vasconcelos          =  +4.40      154  |   +1.53  488 |   +2.87   52 |  +44.95   15 |  Illinois
 146  Lanie Grant               =  +4.39      349  |   +3.87   46 |   +0.53 1038 |  +29.54  142 |  TCU
 147  Aaliyah Moore             =  +4.39      237  |   +2.22  255 |   +2.18  154 |  +26.31  205 |  Tennessee
 148  Edina Strausz             =  +4.38      288  |   +2.16  269 |   +2.22  144 |  +24.08  255 |  Tulane
 149  Brinley Cannon            =  +4.36      318  |   +2.51  193 |   +1.85  255 |  +21.91  305 |  BYU
 150  Jada Richard              =  +4.32      301  |   +1.85  364 |   +2.46   90 |  +25.93  208 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Mykelle Richards          =  +4.30      183  |   +1.33  575 |   +2.97   41 |  +37.03   54 |  Alabama
 152  Meredith Venner           =  +4.29      190  |   +3.17  100 |   +1.11  581 |  +35.40   66 |  Pittsburgh
 153  Kennedy Klick             =  +4.27      178  |   +3.24   96 |   +1.04  630 |  +31.40  114 |  Minnesota
 154  Natalie Kussow            =  +4.27      343  |   +3.38   79 |   +0.89  725 |  +24.15  254 |  Minnesota
 155  Maddie Webber             =  +4.27      209  |   +3.26   93 |   +1.01  647 |  +37.61   50 |  Illinois
 156  Sophia Vital              =  +4.24      365  |   +2.28  242 |   +1.96  214 |  +13.85  553 |  Rhode Island
 157  Madison Morson            =  +4.23      237  |   +1.59  457 |   +2.64   74 |  +28.42  161 |  Arizona St.
 158  Reese Ross                =  +4.23      305  |   +2.29  238 |   +1.94  220 |  +34.03   83 |  Baylor
 159  Reese Beaty               =  +4.22      303  |   +2.52  191 |   +1.70  303 |  +23.27  274 |  Mississippi St.
 160  Nunu Agara                =  +4.22      307  |   +1.47  511 |   +2.75   65 |  +21.13  336 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Ashlyn Watkins            =  +4.21      231  |   +2.43  210 |   +1.78  276 |  +28.50  160 |  South Carolina
 162  Taylor Feldman            =  +4.21      158  |   +2.10  282 |   +2.10  177 |  +25.57  214 |  High Point
 163  Blanca Quinonez           =  +4.20      284  |   +1.22  635 |   +2.98   40 |  +12.43  605 |  UConn
 164  Lena Girardi              =  +4.19      329  |   +2.76  142 |   +1.43  413 |  +18.61  394 |  Utah
 165  Mia Woolfolk              =  +4.16      315  |   +2.07  295 |   +2.09  180 |  +29.38  147 |  Vanderbilt
 166  Ashley Sofilkanich        =  +4.13      184  |   +1.90  344 |   +2.24  138 |  +42.82   27 |  Michigan
 167  Sara Okeke                =  +4.11      245  |   +3.90   45 |   +0.21 1339 |  +34.22   79 |  Southern California
 168  Kennedy Cambridge         =  +4.06      343  |   +0.80  891 |   +3.26   24 |  +22.91  280 |  Ohio St.
 169  Lara Somfai               =  +4.06      311  |   +2.08  289 |   +1.98  211 |  +31.66  108 |  TCU
 170  Judit Valero              =  +4.05      350  |   +0.83  866 |   +3.22   25 |  +26.91  192 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Naomi Jones               =  +4.05      243  |   +2.61  170 |   +1.44  404 |  +28.97  153 |  Alabama
 172  Brooklyn Meyer            =  +4.04      278  |   +3.90   44 |   +0.14 1423 |   +5.44 1021 |  South Dakota St.
 173  Maya Makalusky            =  +4.04      254  |   +2.56  183 |   +1.48  386 |  +28.33  163 |  Indiana
 174  Rylie Theuerkauf          =  +4.04      294  |   +2.37  222 |   +1.67  313 |  +27.07  185 |  Tennessee
 175  Lucia Yenes               =  +4.04      245  |   +3.10  105 |   +0.94  695 |  +16.15  474 |  San Francisco
 176  Alexia Weaver             =  +4.04      308  |   +2.00  312 |   +2.04  196 |  +17.66  423 |  Louisiana Tech
 177  Kiyomi McMiller           =  +4.03      283  |   +2.43  209 |   +1.60  341 |  +12.64  591 |  Florida
 178  Leah Macy                 =  +4.02      382  |   +2.42  211 |   +1.60  342 |  +25.42  217 |  Notre Dame
 179  Ace Austin                =  +4.02      394  |   +2.70  148 |   +1.32  455 |  +25.61  213 |  Alabama
 180  Malia Samuels             =  +4.01      332  |   +2.13  275 |   +1.88  242 |  +23.40  271 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Lola Lampley              =  +4.01      200  |   +2.03  305 |   +1.98  209 |  +44.25   20 |  LSU
 182  Alana Obianozie           =  +4.01      256  |   +1.91  337 |   +2.10  179 |  +21.15  335 |  Louisiana Tech
 183  Madison Greene            =  +4.00      248  |   +1.92  334 |   +2.07  185 |  +31.10  118 |  Vanderbilt
 184  Kennadi Williams          =  +4.00      214  |   +1.22  636 |   +2.78   58 |  +34.98   73 |  Nebraska
 185  Meredith Mayes            =  +4.00      154  |   +2.39  218 |   +1.61  333 |  +24.72  239 |  Abilene Christian
 186  Delaney Thomas            =  +3.99      195  |   +1.83  374 |   +2.17  155 |  +21.54  314 |  Duke
 187  Isimenme Ozzy-Momodu      =  +3.98      202  |   +2.66  152 |   +1.32  452 |  +28.75  156 |  Oklahoma
 188  Bri McDaniel              =  +3.98      256  |   +1.82  376 |   +2.16  158 |  +18.91  386 |  Maryland
 189  Taliah Scott              =  +3.97      357  |   +3.21   98 |   +0.76  836 |  +30.29  135 |  Baylor
 190  Adriana Díaz              =  +3.96      194  |   +3.86   47 |   +0.10 1471 |  +28.09  166 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Julia Scott               =  +3.95      177  |   +2.46  205 |   +1.49  379 |  +29.76  140 |  Clemson
 192  Qadence Samuels           =  +3.95      386  |   +2.65  161 |   +1.30  468 |  +11.43  654 |  NC State
 193  Janeya Grant              =  +3.95      285  |   +1.36  563 |   +2.59   79 |  +18.44  402 |  St. John's (NY)
 194  Stailee Heard             =  +3.94      371  |   +2.91  117 |   +1.03  636 |  +20.91  343 |  Oklahoma St.
 195  Tianna Chambers           =  +3.92      285  |   +2.17  268 |   +1.75  281 |  +29.52  143 |  Alabama
 196  Taryn Barbot              =  +3.91      380  |   +2.62  166 |   +1.28  476 |  +24.46  249 |  Pittsburgh
 197  Claire O'Connor           =  +3.90      193  |   +2.32  232 |   +1.58  347 |  +22.34  296 |  Colorado
 198  Saniya Jackson            =  +3.88      376  |   +1.76  401 |   +2.13  167 |  +25.17  229 |  Butler
 199  Elsa Lemmilä              =  +3.88      274  |   +1.05  721 |   +2.83   55 |  +24.70  241 |  Ohio St.
 200  Logan Nissley             =  +3.88      162  |   +2.92  116 |   +0.96  680 |  +34.22   80 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Sienna Harvey             =  +3.87      374  |   +1.88  357 |   +1.99  205 |  +19.05  382 |  Iowa St.
 202  Tzoana Tampakou           =  +3.84      239  |   +1.77  394 |   +2.08  182 |  +21.81  306 |  Kansas St.
 203  Kennedy Simpson           =  +3.84      198  |   +2.23  253 |   +1.61  334 |  +30.87  121 |  Tulane
 204  Jordan Marshall           =  +3.84      284  |   +1.24  620 |   +2.60   77 |  +19.16  380 |  Louisiana Tech
 205  Me'Arah O'Neal            =  +3.83      242  |   +1.45  517 |   +2.38  104 |  +37.24   52 |  Kentucky
 206  Bella Hines               =  +3.83      259  |   +1.76  399 |   +2.07  191 |  +33.26   92 |  TCU
 207  Olivia Hutcherson         =  +3.83      373  |   +1.61  453 |   +2.22  142 |   +9.93  731 |  Princeton
 208  Autumn Fleary             =  +3.81      210  |   +1.93  333 |   +1.89  240 |  +19.46  372 |  Duke
 209  Justine Loubens           =  +3.81       89  |   +1.77  395 |   +2.04  194 |  +46.16   12 |  South Carolina
 210  Tatum Greene              =  +3.80      282  |   +1.41  538 |   +2.39  100 |  +23.57  268 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Mackenzie Nelson          =  +3.79      357  |   +0.14 1388 |   +3.64   10 |  +20.38  352 |  Clemson
 212  Tjasa Turnsek             =  +3.78      325  |   +1.70  422 |   +2.08  184 |  +19.73  365 |  Iowa St.
 213  Alex-Anne Bessette        =  +3.77      234  |   +2.84  127 |   +0.93  697 |  +22.56  291 |  Iowa St.
 214  Jana Sallman              =  +3.77      217  |   +1.83  372 |   +1.94  221 |  +14.87  513 |  Grand Canyon
 215  Tori Oehrlein             =  +3.77      215  |   +3.36   82 |   +0.41 1152 |  +27.53  179 |  Minnesota
 216  Shawnee Nordstrom         =  +3.77      311  |   +2.57  182 |   +1.20  532 |  +13.56  560 |  LMU (CA)
 217  Ryann Bennett             =  +3.76      205  |   +2.90  120 |   +0.86  759 |  +31.09  119 |  Southern California
 218  Madison Francis           =  +3.75      281  |   +2.78  138 |   +0.98  669 |  +22.87  283 |  Mississippi St.
 219  Giselle Janowski          =  +3.75      196  |   +1.54  482 |   +2.22  146 |  +22.86  284 |  Wisconsin
 220  Ayanna-Sarai Darrington   =  +3.74      177  |   +2.27  244 |   +1.47  390 |  +31.45  112 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Cearah Parchment          =  +3.73      166  |   +2.61  169 |   +1.12  578 |  +38.29   44 |  Illinois
 222  Kymora Johnson            =  +3.73      386  |   +3.53   68 |   +0.20 1357 |  +11.62  645 |  Virginia
 223  Mia Pauldo                =  +3.70      480  |   +2.76  143 |   +0.95  684 |  +19.37  375 |  Rutgers
 224  Chloe Briggs              =  +3.70      350  |   +1.84  369 |   +1.87  250 |  +10.09  722 |  California Baptist
 225  Melissa Guillet           =  +3.69      221  |   +2.95  111 |   +0.75  848 |  +24.46  248 |  Mississippi St.
 226  Vernell Atamah            =  +3.67      193  |   +1.97  319 |   +1.71  297 |  +37.66   48 |  Vanderbilt
 227  Camille Williams          =  +3.67      128  |   +2.81  131 |   +0.86  752 |  +44.34   19 |  TCU
 228  Lola Donez                =  +3.66      274  |   +1.36  564 |   +2.31  116 |  +19.38  374 |  Fresno St.
 229  Gina Garcia               =  +3.64      404  |   +2.75  144 |   +0.89  730 |  +16.70  452 |  Kansas St.
 230  Maddi Stewart             =  +3.63      163  |   +0.97  768 |   +2.66   70 |  +37.90   46 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Brooke Quarles-Daniels    =  +3.62       98  |   +1.75  403 |   +1.88  243 |  +41.89   29 |  South Carolina
 232  Sydney Benally            =  +3.61      318  |   +1.88  356 |   +1.73  287 |  +21.45  318 |  BYU
 233  Diawna Carter-Hartley     =  +3.61      233  |   +2.60  174 |   +1.01  648 |  +14.39  537 |  Xavier
 234  Nevaeh Jackson            =  +3.61      402  |   +1.50  500 |   +2.11  172 |  +24.69  242 |  Butler
 235  Amori Jarrett             =  +3.61      231  |   +1.88  355 |   +1.73  290 |  +16.88  446 |  Rhode Island
 236  Trinity Jones             =  +3.60      277  |   +1.06  717 |   +2.55   83 |  +20.34  353 |  Maryland
 237  Kylie Torrence            =  +3.59      243  |   +1.35  570 |   +2.25  133 |  +30.40  131 |  Alabama
 238  Ashlyn Koupal             =  +3.59      219  |   +2.60  173 |   +0.99  659 |  +32.26   99 |  Nebraska
 239  Kenzie Hare               =  +3.59      357  |   +2.26  249 |   +1.33  447 |  +22.04  303 |  Indiana
 240  Hilke Feldrappe           =  +3.59      355  |   +0.89  820 |   +2.70   68 |   +9.85  738 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Avary Cain                =  +3.57      342  |   +2.90  121 |   +0.68  902 |  +16.02  478 |  Oregon
 242  Trista Fayta              =  +3.57      316  |   +2.28  240 |   +1.28  477 |  +18.36  407 |  Illinois St.
 243  Nikki Kerstein            =  +3.55      173  |   +1.50  498 |   +2.06  192 |  +27.89  172 |  Wisconsin
 244  Chyra Evans               =  +3.55      287  |   +1.88  354 |   +1.67  311 |  +18.55  396 |  Utah
 245  Meeyah Green              =  +3.55      167  |   +2.30  236 |   +1.25  501 |  +28.93  155 |  Clemson
 246  Claire Johnson            =  +3.53      250  |   +1.95  329 |   +1.58  349 |  +14.70  521 |  Murray St.
 247  Marta Llompart            =  +3.52      405  |   +2.26  245 |   +1.26  492 |  +13.20  569 |  Houston
 248  Savannah Catalon          =  +3.52      439  |   +1.37  558 |   +2.15  162 |   +2.79 1249 |  Seton Hall
 249  Jade Weathersby           =  +3.52      205  |   +2.09  288 |   +1.43  411 |  +13.34  567 |  Florida
 250  Khamil Pierre             =  +3.51      397  |   +2.65  159 |   +0.86  749 |  +11.01  673 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Ari Long                  =  +3.51      392  |   +2.53  188 |   +0.99  661 |  +14.61  529 |  Oregon
 252  Ruby Perkins              =  +3.51      342  |   +1.04  731 |   +2.48   89 |  +21.11  337 |  California
 253  Carys Baker               =  +3.50      265  |   +1.89  351 |   +1.62  329 |  +30.43  128 |  Louisville
 254  Audi Crooks               =  +3.50      324  |   +2.44  207 |   +1.06  609 |  +21.48  317 |  Oklahoma St.
 255  Evalyse Cole              =  +3.49      287  |   +0.90  814 |   +2.59   78 |   +7.86  855 |  Toledo
 256  Cassie Gallagher          =  +3.49      326  |   +2.42  212 |   +1.07  603 |   +7.15  898 |  Marshall
 257  Ruby Whitehorn            =  +3.48      315  |   +2.02  306 |   +1.46  395 |  +25.35  222 |  Arizona St.
 258  Mara Braun                =  +3.48      349  |   +2.68  151 |   +0.80  801 |  +22.33  297 |  Minnesota
 259  Olivia Vukosa             =  +3.46      185  |   +0.45 1154 |   +3.01   37 |  +15.20  502 |  UConn
 260  Erin Woodson              =  +3.46      214  |   +2.59  179 |   +0.87  745 |  +17.54  428 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jasmine Brown-Hagger      =  +3.45      217  |   +2.14  272 |   +1.31  461 |  +36.44   60 |  Illinois
 262  Tanja Valancic            =  +3.45      324  |   +2.13  277 |   +1.32  451 |   +2.43 1277 |  Washington St.
 263  Ja'Mia Harris             =  +3.44      276  |   +1.16  662 |   +2.28  124 |  +14.63  528 |  Auburn
 264  Divine Tumba              =  +3.42      185  |   +2.13  276 |   +1.29  474 |  +22.23  298 |  West Virginia
 265  Kennedy Fauntleroy        =  +3.42      319  |   +2.52  192 |   +0.90  722 |  +21.04  340 |  Tennessee
 266  Mecailin Marshall         =  +3.39      249  |   +1.95  328 |   +1.44  408 |  +16.53  459 |  Colorado
 267  Kennedy Sanders           =  +3.38      262  |   +2.02  308 |   +1.37  437 |  +16.48  460 |  Colorado
 268  Kennedie Shuler           =  +3.38      331  |   +2.53  189 |   +0.86  761 |   +7.02  903 |  Oregon St.
 269  Achol Akot                =  +3.37      269  |   +2.06  298 |   +1.31  460 |  +14.71  520 |  North Carolina
 270  Sofia Ceppellotti         =  +3.36      318  |   +2.06  299 |   +1.30  471 |  +23.37  272 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Macie Phifer              =  +3.36      222  |   +1.24  619 |   +2.12  170 |  +21.57  313 |  Mississippi St.
 272  Rusne Augustinaite        =  +3.35      241  |   +1.11  683 |   +2.24  134 |  +23.84  265 |  Clemson
 273  Ambrosia Cole             =  +3.35      328  |   +0.96  775 |   +2.39  101 |  +15.97  479 |  Texas Tech
 274  Kalysta Martin            =  +3.34      169  |   +1.64  442 |   +1.70  304 |  +14.26  542 |  North Texas
 275  Jana El Alfy              =  +3.33      141  |   +1.38  550 |   +1.95  217 |  +21.31  325 |  UConn
 276  Lainey Spear              =  +3.33      203  |   +2.03  304 |   +1.30  467 |  +16.60  456 |  Portland
 277  Filipa Barros             =  +3.33      339  |   +2.19  262 |   +1.14  568 |  +16.05  475 |  Utah
 278  Elodie Lutbert            =  +3.33      335  |   +2.20  260 |   +1.13  572 |  +14.68  524 |  Houston
 279  Danyella Mporokoso        =  +3.30      281  |   +3.50   72 |   -0.19 1774 |  +18.91  385 |  Illinois St.
 280  Zennia Thomas             =  +3.30      271  |   +2.41  214 |   +0.89  733 |  +24.73  237 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jessica Peterson          =  +3.28      281  |   +0.88  830 |   +2.40   98 |  +14.22  543 |  Auburn
 282  Fatou Diakite             =  +3.28      273  |   +2.62  168 |   +0.66  913 |  +15.00  509 |  South Fla.
 283  Ny'Ceara Pryor            =  +3.27      348  |   +1.82  378 |   +1.46  400 |  +14.98  510 |  St. John's (NY)
 284  Addison Baxter            =  +3.27      279  |   +1.07  707 |   +2.21  148 |  +16.98  442 |  Miami (OH)
 285  Taryn Sides               =  +3.27      457  |   +0.71  952 |   +2.56   80 |  +15.43  498 |  Kansas St.
 286  Chloe Sotell              =  +3.27      118  |   +1.87  358 |   +1.40  423 |  +41.10   31 |  Maryland
 287  Oluchi Okananwa           =  +3.26      302  |   +2.94  113 |   +0.32 1231 |  +18.17  409 |  Maryland
 288  Nya Smith                 =  +3.26      335  |   +1.77  391 |   +1.48  384 |  +16.15  473 |  Georgia
 289  Anaya Hardy               =  +3.25      304  |   +1.58  463 |   +1.68  308 |  +25.54  215 |  Notre Dame
 290  Gianna Corbitt            =  +3.25      234  |   +1.53  487 |   +1.73  291 |  +26.57  200 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Madison O'Connor          =  +3.25      145  |   +0.59 1048 |   +2.66   69 |  +14.86  514 |  Montana St.
 292  Ahrray Young              =  +3.24      218  |   +1.07  710 |   +2.18  152 |  +13.09  573 |  UC Irvine
 293  Meghan Andersen           =  +3.22      289  |   +1.67  430 |   +1.55  354 |  +10.52  698 |  Fairfield
 294  Mary Moses Amaniyo        =  +3.21      251  |   +1.08  701 |   +2.13  165 |   +9.39  761 |  UTEP
 295  Fliss Henderson           =  +3.21      321  |   +1.70  421 |   +1.50  370 |   +8.02  845 |  Columbia
 296  Katie Collins             =  +3.21      311  |   +2.66  154 |   +0.55 1021 |  +10.28  710 |  Penn
 297  Laia Conesa               =  +3.21      288  |   +2.32  233 |   +0.89  726 |  +17.23  434 |  Utah
 298  Keziah Lofton             =  +3.21      100  |   +0.97  773 |   +2.24  136 |  +46.53   11 |  Oklahoma
 299  Marya Boiko               =  +3.20      131  |   +1.20  642 |   +2.00  202 |  +36.16   63 |  Maryland
 300  Jordin Blackmon           =  +3.20      261  |   +1.53  486 |   +1.67  310 |  +20.68  346 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jordan Speiser            =  +3.17      343  |   +2.08  292 |   +1.10  587 |  +20.58  349 |  Oklahoma
 302  Olivia Jones              =  +3.17      378  |   +2.41  216 |   +0.76  833 |   +6.98  907 |  Harvard
 303  Ehis Etute                =  +3.16      383  |   +3.60   65 |   -0.44 2048 |  +14.39  538 |  Oregon
 304  Rachel Thatcher           =  +3.16      315  |   +2.21  256 |   +0.94  686 |  +10.52  697 |  Penn
 305  Savannah Henderson        =  +3.16      273  |   +2.46  204 |   +0.69  886 |  +22.13  302 |  Florida St.
 306  Adaline Sheplee           =  +3.14      286  |   +2.48  201 |   +0.66  910 |  +16.97  443 |  Wisconsin
 307  Aneisha Scott             =  +3.14      385  |   +2.79  133 |   +0.35 1209 |  +15.28  501 |  Richmond
 308  Shania James              =  +3.14      326  |   +1.02  741 |   +2.12  169 |  +10.91  675 |  SMU
 309  Fatmata Janneh            =  +3.14      267  |   +2.20  258 |   +0.93  696 |  +22.70  288 |  Tennessee
 310  Anya McKenzie             =  +3.13      190  |   +1.73  410 |   +1.40  422 |  +16.67  453 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Hope Hassmann             =  +3.13      281  |   +2.38  220 |   +0.74  850 |  +15.96  480 |  Idaho
 312  Cali Smallwood            =  +3.13      165  |   +2.66  155 |   +0.47 1099 |  +27.21  182 |  Mississippi St.
 313  Nuria Jurjo               =  +3.12      240  |   +1.49  501 |   +1.63  325 |  +19.51  371 |  Miami (OH)
 314  Arisa Ihara               =  +3.11      330  |   +2.66  156 |   +0.45 1111 |  +16.59  457 |  Richmond
 315  Rainey Welson             =  +3.10      229  |   +1.18  651 |   +1.92  226 |  +20.11  356 |  Maryland
 316  Hannah Chicken            =  +3.10      273  |   +1.18  647 |   +1.91  231 |  +18.45  401 |  Illinois St.
 317  Keanna Salave'a           =  +3.09      222  |   +1.19  643 |   +1.90  235 |  +18.38  404 |  Idaho
 318  Saniyah Craig             =  +3.08      293  |   +1.84  368 |   +1.24  507 |  +11.12  664 |  Temple
 319  Ariyana Cradle            =  +3.06      198  |   +1.28  596 |   +1.78  275 |  +28.56  158 |  Louisville
 320  Taylor Barbot             =  +3.06      336  |   +2.38  219 |   +0.68  897 |  +23.95  259 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Erica Gribble             =  +3.05       92  |   +2.21  257 |   +0.84  769 |  +33.38   90 |  Virginia
 322  Emilee Fox                =  +3.05      277  |   +3.72   56 |   -0.67 2258 |   +4.09 1145 |  South Dakota St.
 323  Ciara Byars               =  +3.04       89  |   +1.79  384 |   +1.25  502 |  +47.09    9 |  Michigan
 324  Candy Edokpaigbe          =  +3.04      356  |   +1.41  540 |   +1.63  324 |  +10.81  682 |  San Francisco
 325  Macie Arzner              =  +3.04      191  |   +1.51  490 |   +1.52  362 |  +27.74  173 |  Pittsburgh
 326  Milan Brown               =  +3.03      320  |   +0.09 1443 |   +2.95   43 |  +15.10  506 |  Georgia
 327  Sophie Burrows            =  +3.03      241  |   +2.82  130 |   +0.21 1340 |  +16.87  448 |  North Carolina
 328  Addison Harris            =  +3.03      180  |   -0.06 1581 |   +3.08   32 |  +10.73  686 |  Montana St.
 329  Ellie Muller              =  +3.02      242  |   +3.28   92 |   -0.26 1853 |  +16.36  464 |  Missouri
 330  Aliyahna Morris           =  +3.01      316  |   +2.10  283 |   +0.91  710 |   +9.75  741 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nevaeh Thomas             =  +2.99      319  |   +2.04  301 |   +0.94  687 |  +16.66  454 |  Illinois St.
 332  Reniya Kelly              =  +2.98      323  |   +1.69  424 |   +1.29  473 |  +11.11  666 |  North Carolina
 333  Clare Coyle               =  +2.98      369  |   +1.06  716 |   +1.92  228 |  +12.77  585 |  Furman
 334  Jamison Philip            =  +2.98      176  |   +0.68  971 |   +2.30  118 |  +12.47  600 |  Montana St.
 335  Lili Krasovec             =  +2.97      309  |   +0.81  879 |   +2.15  160 |  +25.36  220 |  Butler
 336  Taylor Barnes             =  +2.96      357  |   +1.46  513 |   +1.50  373 |  +20.28  354 |  California
 337  Rhyan Mogel               =  +2.96      250  |   +1.25  608 |   +1.70  300 |  +12.76  587 |  Portland
 338  Josephine Fontana         =  +2.95      287  |   +1.58  461 |   +1.37  434 |  +18.03  413 |  Richmond
 339  Albina Syla               =  +2.95      235  |   +1.86  361 |   +1.10  588 |  +24.66  243 |  California
 340  Shannon Dowell            =  +2.95      304  |   +1.25  615 |   +1.70  302 |  +19.53  369 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Olivia Hamlin             =  +2.95      357  |   +2.69  149 |   +0.26 1282 |  +18.78  390 |  BYU
 342  Aiyana Mitchell           =  +2.95      223  |   +1.50  496 |   +1.44  405 |  +28.16  165 |  Vanderbilt
 343  Samantha Voll             =  +2.93      195  |   +1.42  534 |   +1.51  367 |  +10.40  703 |  St. Thomas (MN)
 344  Caliyah DeVillasee        =  +2.93      352  |   +1.93  332 |   +1.00  653 |   +9.27  769 |  Cincinnati
 345  Katie Fiso                =  +2.93      447  |   +3.92   42 |   -0.99 2519 |  +12.49  599 |  Oregon
 346  Jayda Brown               =  +2.93      240  |   +0.28 1280 |   +2.64   72 |  +24.57  246 |  Tulane
 347  Lainie Douglas            =  +2.92      274  |   +1.92  336 |   +1.00  654 |   +9.81  739 |  Missouri St.
 348  Kaylah Turner             =  +2.92      304  |   +2.76  141 |   +0.16 1403 |  +10.02  726 |  Temple
 349  Anete Adler               =  +2.92      106  |   +1.84  367 |   +1.07  598 |  +27.07  186 |  Colorado
 350  Jill Jekot                =  +2.91      263  |   +2.19  263 |   +0.72  865 |   +1.81 1328 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Milena Lund               =  +2.91      174  |   +1.89  348 |   +1.02  641 |  +16.33  465 |  UMass Lowell
 352  Leah Harmon               =  +2.91      252  |   +1.74  405 |   +1.17  548 |  +24.59  245 |  Minnesota
 353  Aga Makurat               =  +2.91      340  |   +1.47  510 |   +1.43  412 |  +18.68  391 |  Florida St.
 354  Bree Robinson             =  +2.90      386  |   +0.57 1057 |   +2.33  113 |  +11.83  631 |  James Madison
 355  Sophie Glancey            =  +2.90      309  |   +2.92  115 |   -0.02 1605 |  +10.21  713 |  Santa Clara
 356  Journey Houston           =  +2.90      227  |   +2.27  243 |   +0.62  940 |  +21.36  322 |  Iowa
 357  Shay Bollin               =  +2.89      200  |   +1.65  439 |   +1.24  505 |  +21.10  338 |  Wisconsin
 358  Addison Deal              =  +2.89      295  |   +3.18   99 |   -0.29 1892 |  +17.36  431 |  Wisconsin
 359  Zoe Borter                =  +2.88      246  |   +1.16  659 |   +1.72  293 |  +14.03  549 |  UC Santa Barbara
 360  Lay Fantroy               =  +2.88      270  |   +1.13  675 |   +1.75  280 |  +23.22  277 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Pania Davis               =  +2.87      131  |   +1.90  341 |   +0.97  675 |  +34.79   74 |  Southern California
 362  Nene Ndiaye               =  +2.86      362  |   +2.60  172 |   +0.26 1284 |  +19.33  376 |  Oklahoma St.
 363  Gigi Bower                =  +2.86      123  |   +1.56  475 |   +1.30  466 |  +13.93  552 |  Ohio
 364  Lulu Twidale              =  +2.86      365  |   +1.89  347 |   +0.97  678 |  +19.33  377 |  California
 365  Grace McCallop            =  +2.86      199  |   +0.90  810 |   +1.95  216 |  +21.63  310 |  Arkansas
 366  Mailien Rolf              =  +2.85      306  |   +1.63  447 |   +1.22  519 |  +10.60  694 |  SMU
 367  Kassie Ingram             =  +2.84      262  |   +1.12  678 |   +1.72  292 |   +8.53  813 |  Marshall
 368  Jacey Boesel              =  +2.84      207  |   +1.65  440 |   +1.19  536 |  +17.58  427 |  Idaho
 369  Rachael Okokoh            =  +2.83      160  |   +0.29 1276 |   +2.54   84 |  +30.42  129 |  Ole Miss
 370  Maya Hernandez            =  +2.82      293  |   +1.29  594 |   +1.53  358 |  +11.68  639 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Maggie Mendelson          =  +2.82      256  |   +0.29 1273 |   +2.53   85 |   +9.43  758 |  Pepperdine
 372  Talexa Weeter             =  +2.81      164  |   +0.82  869 |   +1.99  206 |  +26.99  189 |  Oklahoma St.
 373  Phoenix Stotijn           =  +2.81      259  |   +1.03  736 |   +1.78  274 |  +14.67  525 |  Auburn
 374  Emily Fisher              =  +2.81      167  |   +0.85  855 |   +1.96  215 |  +30.92  120 |  Nebraska
 375  Gracie Merkle             =  +2.81      212  |   +1.97  318 |   +0.84  776 |  +25.24  226 |  Minnesota
 376  Mya Babbitt               =  +2.80      279  |   +2.10  284 |   +0.70  876 |  +19.56  367 |  Iowa St.
 377  Addison Bjorn             =  +2.80      177  |   +2.65  160 |   +0.15 1408 |  +33.82   88 |  Texas
 378  Natasa Tausova            =  +2.80      207  |   +2.11  280 |   +0.69  889 |  +14.45  532 |  San Francisco
 379  Camdyn Nelson             =  +2.80      372  |   +2.55  184 |   +0.24 1305 |   +5.94  990 |  Northwestern
 380  Dionna Gray               =  +2.79      181  |   -0.23 1736 |   +3.02   36 |  +16.22  470 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Skylar Forbes             =  +2.78      321  |   +1.91  339 |   +0.87  743 |  +15.48  497 |  West Virginia
 382  Emma Broliron             =  +2.78      145  |   +0.70  955 |   +2.08  183 |  +29.46  145 |  Michigan St.
 383  Adeang Ring               =  +2.78      174  |   +1.65  437 |   +1.12  576 |  +15.86  483 |  Virginia
 384  Maya Anderson             =  +2.77      116  |   +0.61 1026 |   +2.16  156 |  +33.69   89 |  Ole Miss
 385  Kyndal Walker             =  +2.77      172  |   +1.15  665 |   +1.62  330 |   +4.85 1071 |  Georgia Tech
 386  Zoe Best                  =  +2.76      278  |   +0.89  819 |   +1.87  247 |   +4.09 1142 |  Charlotte
 387  Ellie Brueggemann         =  +2.76      193  |   +3.60   63 |   -0.84 2400 |  +21.39  320 |  Oklahoma St.
 388  Emma Risch                =  +2.75      252  |   +1.96  323 |   +0.80  804 |  +19.52  370 |  Florida St.
 389  Breanna Williams          =  +2.75      183  |   +2.91  119 |   -0.15 1731 |  +15.75  487 |  Arizona
 390  Khyala Ngodu              =  +2.73      265  |   +0.91  807 |   +1.82  268 |  +16.56  458 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Caitlin Kramer            =  +2.73      327  |   +1.53  484 |   +1.20  535 |  +18.15  410 |  Colorado St.
 392  Maya Foz                  =  +2.72      267  |   +1.49  504 |   +1.23  512 |   +9.41  760 |  Grand Canyon
 393  Saniya Burks              =  +2.71      314  |   +1.67  431 |   +1.05  620 |  +22.19  301 |  Texas St.
 394  Nevaeh Foster             =  +2.71      295  |   +1.13  673 |   +1.58  348 |  +10.05  725 |  UIC
 395  EJ Bender                 =  +2.70      179  |   +2.64  162 |   +0.07 1510 |   +6.98  908 |  Villanova
 396  Alexia Bujold             =  +2.70      335  |   +1.23  629 |   +1.47  392 |   +7.81  857 |  UAlbany
 397  Halle Vice                =  +2.69       98  |   +1.28  602 |   +1.42  416 |  +25.91  209 |  Marquette
 398  Mariam Traore             =  +2.69      138  |   +2.47  202 |   +0.23 1327 |  +26.47  202 |  BYU
 399  Aaliyah Roberson          =  +2.69      278  |   +2.60  178 |   +0.09 1474 |  +26.28  206 |  Alabama
 400  Ally Sweeney              =  +2.69      414  |   +2.66  157 |   +0.03 1547 |  +14.02  550 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Bonnie Deas               =  +2.68      219  |   +0.80  888 |   +1.88  245 |  +23.94  260 |  UCLA
 402  Lourdes Da Silva Costa    =  +2.67      339  |   +0.81  884 |   +1.87  252 |   +9.20  774 |  George Mason
 403  Riley Makalusky           =  +2.66      172  |   +1.50  499 |   +1.17  551 |  +24.97  234 |  Tennessee
 404  Maysen Hill               =  +2.66      250  |   +1.96  324 |   +0.71  871 |  +27.92  170 |  Pittsburgh
 405  Lilly Williams            =  +2.66      116  |   +1.63  449 |   +1.03  631 |  +33.83   85 |  Michigan St.
 406  Knisha Godfrey            =  +2.66      171  |   +1.28  599 |   +1.38  429 |  +31.15  117 |  Ole Miss
 407  Brynn McGaughy            =  +2.66      269  |   +1.90  343 |   +0.76  834 |  +25.29  224 |  Washington
 408  Cyanne Coe                =  +2.66      222  |   +0.83  864 |   +1.82  266 |  +11.91  630 |  Fairfield
 409  LA Sneed                  =  +2.65      207  |   +2.53  186 |   +0.12 1448 |  +26.95  191 |  Oklahoma St.
 410  Zoey Ward                 =  +2.65      420  |   +2.12  279 |   +0.53 1033 |   +8.57  808 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Tori Schlagel             =  +2.64      263  |   +1.18  649 |   +1.46  393 |   +9.90  735 |  South Dakota
 412  Grace Ezebilo             =  +2.63      365  |   +0.74  930 |   +1.89  239 |   +8.25  828 |  SMU
 413  Emily McElmurry           =  +2.63      262  |   +2.07  297 |   +0.56 1005 |   +8.24  830 |  Eastern Wash.
 414  Aniah Alexis              =  +2.63      352  |   +0.68  973 |   +1.95  218 |  +16.16  472 |  Rice
 415  Sophie Swanson            =  +2.63      335  |   +2.63  165 |   -0.00 1589 |   +7.63  864 |  Dayton
 416  Alicia Newell             =  +2.62      322  |   +1.64  441 |   +0.98  667 |   +7.72  860 |  George Washington
 417  Brooke Coffey             =  +2.62      103  |   +0.51 1116 |   +2.11  173 |  +41.66   30 |  Alabama
 418  Maddyn Greenway           =  +2.62      172  |   +1.33  576 |   +1.29  475 |  +35.27   67 |  Kentucky
 419  Jhai Johnson              =  +2.61      192  |   +1.25  609 |   +1.36  440 |  +30.40  130 |  Vanderbilt
 420  Mekhia Chase              =  +2.61      307  |   +2.23  252 |   +0.38 1174 |  +16.27  468 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Olivia Jones              =  +2.60      315  |   +1.64  443 |   +0.96  679 |  +25.04  232 |  Vanderbilt
 422  Dakota Howard             =  +2.60      221  |   +0.45 1150 |   +2.15  159 |  +17.68  421 |  Georgia
 423  Mataya Gayle              =  +2.60      308  |   +2.63  164 |   -0.03 1613 |   +9.00  784 |  Penn
 424  Emilee Skinner            =  +2.60      164  |   +1.23  631 |   +1.37  435 |  +17.26  432 |  Duke
 425  Destiny Agubata           =  +2.60      344  |   +2.63  163 |   -0.03 1616 |   +7.44  881 |  Georgetown
 426  Chrysta Narcisse          =  +2.60      288  |   +0.22 1328 |   +2.38  102 |  +12.46  602 |  Southern Miss.
 427  Isi Etute                 =  +2.59      214  |   +1.53  485 |   +1.07  604 |  +30.32  133 |  Texas
 428  Alisa Williams            =  +2.59      182  |   +1.71  420 |   +0.88  737 |  +24.39  250 |  Indiana
 429  Jocelyn Faison            =  +2.59      196  |   +0.77  915 |   +1.82  265 |  +21.57  312 |  Iowa
 430  Charnelle Hoof            =  +2.59      232  |   +0.48 1136 |   +2.11  174 |   +4.80 1080 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Reychel Douglas           =  +2.59      152  |   +0.80  890 |   +1.79  273 |  +22.79  286 |  Rice
 432  Laura Williams            =  +2.59      171  |   +0.52 1105 |   +2.07  190 |  +27.45  180 |  Southern California
 433  Blessing Adebanjo         =  +2.58      173  |   +0.20 1339 |   +2.38  103 |  +19.84  362 |  Georgia
 434  Clarence Djuela           =  +2.57      100  |   +0.72  944 |   +1.85  256 |  +25.15  230 |  Georgetown
 435  Sitaya Fagan              =  +2.57      170  |   +1.72  417 |   +0.85  764 |  +31.65  109 |  Southern California
 436  Ines Goryanova            =  +2.57      169  |   +1.95  327 |   +0.61  953 |  +34.74   75 |  Baylor
 437  Ines Noguero              =  +2.56      277  |   +1.77  390 |   +0.79  811 |   +6.47  951 |  Georgia Tech
 438  Bella Flemings            =  +2.56      193  |   +1.51  492 |   +1.06  608 |  +15.80  486 |  Duke
 439  Doneelah Washington       =  +2.56      240  |   +1.09  692 |   +1.47  389 |  +25.42  218 |  Ole Miss
 440  Ella Uriarte              =  +2.56      281  |   +1.37  559 |   +1.19  538 |  +14.85  516 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Julianna LaMendola        =  +2.55      260  |   +1.50  497 |   +1.05  617 |  +16.26  469 |  Miami (OH)
 442  Khady Leye                =  +2.54      314  |   +3.24   94 |   -0.70 2277 |   +9.69  745 |  NC State
 443  Callin Hake               =  +2.54      294  |   +1.34  572 |   +1.19  537 |  +18.49  398 |  Oklahoma St.
 444  Jaylah Lampley            =  +2.53      371  |   +1.42  535 |   +1.11  580 |  +19.64  366 |  Rutgers
 445  Rhema Collins             =  +2.53      193  |   +1.73  409 |   +0.80  803 |  +16.05  476 |  Texas Tech
 446  Natassja Kolff            =  +2.53       89  |   +0.69  965 |   +1.84  261 |  +37.17   53 |  Rutgers
 447  Amiya Joyner              =  +2.52      191  |   +1.97  317 |   +0.55 1020 |  +28.65  157 |  Louisville
 448  Ja'Quoia Jones-Brown      =  +2.52      228  |   +1.71  419 |   +0.80  799 |  +15.86  482 |  James Madison
 449  Jadyn Donovan             =  +2.51       95  |   +0.61 1023 |   +1.90  237 |  +25.53  216 |  Duke
 450  Stefanie Ingram           =  +2.51      337  |   +1.87  359 |   +0.64  930 |  +12.00  627 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  McKenzie Mathurin         =  +2.51      383  |   +3.50   71 |   -0.99 2521 |  +10.77  685 |  Missouri
 452  Zawadi Ogot               =  +2.51      224  |   +0.90  812 |   +1.61  335 |  +17.96  415 |  Fresno St.
 453  Lauryn Madsen             =  +2.50      222  |   +1.04  726 |   +1.46  394 |  +10.11  718 |  UC Irvine
 454  Vittoria Blasigh          =  +2.50      450  |   +2.13  274 |   +0.37 1185 |  +11.18  661 |  UCF
 455  Edie Clarke               =  +2.50      251  |   +0.53 1088 |   +1.96  213 |  +17.10  437 |  Clemson
 456  Bralyah Miller            =  +2.50       92  |   +1.89  349 |   +0.61  961 |  +21.28  328 |  North Texas
 457  Kristina Ouimette         =  +2.49      260  |   +2.14  273 |   +0.34 1210 |   +6.14  976 |  Green Bay
 458  Kierra Morrow             =  +2.48      226  |   +0.31 1259 |   +2.18  153 |   +6.95  910 |  Elon
 459  Lauren Whittaker          =  +2.48      319  |   +1.27  605 |   +1.21  529 |   +6.76  924 |  Gonzaga
 460  Aurora Sørbye             =  +2.48      306  |   +2.29  239 |   +0.19 1370 |  +11.27  657 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Olivia Anderson           =  +2.48      139  |   +0.57 1058 |   +1.90  236 |  +18.67  392 |  UC Santa Barbara
 462  Martina Anyango           =  +2.48      194  |   +1.72  416 |   +0.76  840 |  +17.07  439 |  Texas Tech
 463  Kayla Nelms               =  +2.47      176  |   +2.49  196 |   -0.01 1603 |  +31.17  116 |  Baylor
 464  Meadow Roland             =  +2.47      248  |   +1.39  547 |   +1.08  595 |   +2.54 1267 |  UNLV
 465  Shayla Smith              =  +2.47      306  |   +1.08  697 |   +1.38  428 |   +9.80  740 |  Temple
 466  Nylah Wilson              =  +2.46      176  |   +0.97  771 |   +1.50  375 |  +18.62  393 |  West Virginia
 467  Hailey Adams              =  +2.46      361  |   -0.03 1553 |   +2.49   88 |  +15.52  495 |  Rice
 468  Ksenija Scepanovic        =  +2.46      330  |   +0.55 1074 |   +1.92  230 |   +4.46 1106 |  Seton Hall
 469  Zania Socka-Nguemen       =  +2.46      259  |   +0.98  763 |   +1.48  383 |  +22.20  300 |  Indiana
 470  Mia Moore                 =  +2.46      342  |   +1.04  727 |   +1.42  417 |  +16.93  445 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Addy Brown                =  +2.46      229  |   +1.28  600 |   +1.18  543 |  +21.21  332 |  UCLA
 472  Mary Ashley Stevenson     =  +2.46      326  |   +0.81  882 |   +1.64  321 |   +8.02  842 |  Columbia
 473  Louann Battiston          =  +2.45      376  |   +0.14 1389 |   +2.31  114 |  +15.28  500 |  Rice
 474  Kylee Fox                 =  +2.44      283  |   +2.77  139 |   -0.33 1935 |  +10.33  708 |  Santa Clara
 475  Amber Tretter             =  +2.44      228  |   +0.70  958 |   +1.74  283 |  +18.46  400 |  Miami (OH)
 476  Maggie Warpus             =  +2.43      201  |   +0.64 1002 |   +1.80  271 |   +8.77  798 |  Oregon St.
 477  Kimora Fields             =  +2.43      191  |   +1.91  338 |   +0.52 1045 |  +22.51  293 |  Clemson
 478  Queen Ikhiuwu             =  +2.42      192  |   +0.54 1078 |   +1.87  246 |  +15.92  481 |  Rhode Island
 479  Kelsey Joens              =  +2.42      341  |   +1.35  569 |   +1.07  605 |   +1.63 1343 |  Villanova
 480  Alancia Ramsey            =  +2.41      290  |   +1.40  544 |   +1.00  652 |  +22.20  299 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Tiara Thompson            =  +2.40      154  |   +0.18 1351 |   +2.22  143 |  +17.80  419 |  UNCW
 482  Ky'She Lunan              =  +2.39      321  |   +0.86  843 |   +1.53  359 |  +11.80  633 |  NC State
 483  Emily McDonald            =  +2.39      168  |   +2.28  241 |   +0.11 1456 |  +33.83   87 |  Kentucky
 484  Johanna Potter            =  +2.39      191  |   +0.06 1465 |   +2.33  112 |  +10.84  681 |  Stony Brook
 485  Alicia Courthiau          =  +2.38      288  |   +2.08  294 |   +0.31 1243 |  +14.85  515 |  Wisconsin
 486  Jailyn Banks              =  +2.38      231  |   +0.26 1303 |   +2.12  168 |  +14.40  536 |  Georgia
 487  Kendall Bennett           =  +2.38      401  |   +1.69  425 |   +0.69  885 |   +1.83 1322 |  Binghamton
 488  Saniyah King              =  +2.38      307  |   +0.23 1325 |   +2.15  161 |   +3.28 1209 |  Seton Hall
 489  Tayla Thomas              =  +2.38      201  |   +1.77  392 |   +0.61  960 |  +23.89  261 |  Minnesota
 490  Gabby Grantham-Medley     =  +2.37      276  |   +2.30  237 |   +0.07 1505 |  +11.16  662 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Taylor Henderson          =  +2.36      362  |   +2.36  224 |   +0.00 1586 |  +10.72  687 |  Purdue
 492  Maia Jones                =  +2.36      280  |   +3.41   78 |   -1.05 2561 |   +9.91  733 |  Santa Clara
 493  Lily Carmody              =  +2.36      357  |   +1.74  404 |   +0.62  943 |   +5.96  989 |  Northwestern
 494  Caya Smith                =  +2.36      276  |   +1.81  381 |   +0.55 1018 |  +23.87  264 |  Oklahoma
 495  Lauren Olsen              =  +2.36      320  |   +2.66  153 |   -0.31 1905 |   +7.60  867 |  California Baptist
 496  Jasmine Bascoe            =  +2.35      432  |   +1.98  315 |   +0.37 1192 |   +1.21 1377 |  Villanova
 497  Jillian Huerter           =  +2.35      235  |   +1.51  491 |   +0.84  777 |   +9.37  762 |  Fairfield
 498  Grace Kingery             =  +2.34      364  |   +1.07  708 |   +1.28  480 |   -1.93 1627 |  Ball St.
 499  Delanie Hill              =  +2.34      335  |   +2.00  311 |   +0.34 1218 |  +11.21  659 |  Rhode Island
 500  Jordan Hunter             =  +2.34      297  |   +1.16  658 |   +1.18  545 |   +5.33 1034 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Journee Hampton           =  +2.33      236  |   +1.31  582 |   +1.02  640 |   +7.54  872 |  UT Arlington
 502  MacKenzie Givens          =  +2.33      300  |   +1.88  352 |   +0.45 1116 |   +8.12  837 |  Marquette
 503  Amayah Garcia             =  +2.33      202  |   +1.63  448 |   +0.70  878 |  +24.07  256 |  Washington
 504  Jaeden Pratt              =  +2.32      217  |   +1.19  645 |   +1.13  571 |  +18.53  397 |  Illinois St.
 505  Martina Borrellas         =  +2.31      278  |   +1.86  360 |   +0.45 1115 |  +12.14  619 |  Rhode Island
 506  Deb Okechukwu             =  +2.31       95  |   +1.58  462 |   +0.73  858 |  +19.95  361 |  Stony Brook
 507  Dora Toman                =  +2.30      254  |   +1.30  585 |   +1.00  650 |  +17.44  430 |  Tulsa
 508  Evelina Otto              =  +2.30      171  |   +1.95  325 |   +0.35 1207 |  +17.77  420 |  Utah
 509  Ella Bobe                 =  +2.30      161  |   +1.86  362 |   +0.45 1117 |   -0.04 1492 |  Southern Ind.
 510  Alexa Kinas               =  +2.30      330  |   +0.63 1009 |   +1.67  312 |  +16.83  449 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Payton Hull               =  +2.29      210  |   +1.23  625 |   +1.05  614 |  +14.83  518 |  Abilene Christian
 512  Sintija Aukštikalnytė     =  +2.28      165  |   +1.66  432 |   +0.62  949 |  +17.68  422 |  Virginia
 513  Leah Brooks               =  +2.28      144  |   +0.51 1113 |   +1.77  279 |  +32.63   96 |  Alabama
 514  Madalena Amaro            =  +2.27      323  |   +0.40 1186 |   +1.87  251 |  +10.16  715 |  Monmouth
 515  Mafalda Monteiro          =  +2.27      197  |   +0.78  905 |   +1.49  382 |   +6.25  969 |  Bowling Green
 516  Danielle Osho             =  +2.26      263  |   +1.09  693 |   +1.17  547 |  +12.34  607 |  Auburn
 517  Dally Moreno              =  +2.26      125  |   +1.26  607 |   +1.00  649 |  +12.19  616 |  Howard
 518  Delaney Gibb              =  +2.25      298  |   +1.74  408 |   +0.52 1056 |  +18.56  395 |  BYU
 519  Ja'Kyah Smith             =  +2.25      269  |   +0.51 1111 |   +1.74  285 |  +21.31  326 |  Tulane
 520  Logyn Greer               =  +2.24      266  |   +1.17  652 |   +1.07  601 |  +13.55  561 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Aryss Macktoon            =  +2.24      158  |   +0.82  870 |   +1.41  418 |  +22.49  294 |  Mississippi St.
 522  Taylee Chirrick           =  +2.23      236  |   +0.80  892 |   +1.43  410 |   +6.44  953 |  Montana St.
 523  Lily Zeinstra             =  +2.22      352  |   +1.59  460 |   +0.63  936 |   +0.70 1419 |  FGCU
 524  Grace Oliver              =  +2.22      272  |   +1.55  478 |   +0.67  907 |   +7.36  887 |  Boston College
 525  Allison Heathcock         =  +2.21      287  |   +0.61 1028 |   +1.61  336 |   +5.09 1053 |  Creighton
 526  Hila Karsh                =  +2.21      158  |   +1.49  503 |   +0.72  867 |  +12.60  592 |  Xavier
 527  Jalynn Bristow            =  +2.21      311  |   +0.19 1345 |   +2.02  198 |  +12.87  583 |  Texas Tech
 528  Katie Vasecka             =  +2.21      276  |   +1.96  322 |   +0.25 1297 |   +1.32 1366 |  South Dakota St.
 529  Aniah Smith               =  +2.20      179  |   +2.58  181 |   -0.37 1986 |   +2.21 1295 |  Jacksonville
 530  Kambree Taylor            =  +2.20      237  |   +1.12  679 |   +1.08  591 |  +18.88  387 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Allie Turner              =  +2.20      387  |   +0.80  894 |   +1.40  421 |   +5.29 1038 |  Gonzaga
 532  Aubrey Beckham            =  +2.20      244  |   +0.13 1397 |   +2.07  186 |  +17.23  433 |  Georgia
 533  Desrae Kyles              =  +2.20      168  |   +0.65  993 |   +1.55  356 |  +24.06  257 |  Ole Miss
 534  Olivia Tucker             =  +2.20       93  |   +1.29  591 |   +0.90  719 |  +27.64  177 |  St. John's (NY)
 535  Breona Hurd               =  +2.19      312  |   +1.95  326 |   +0.24 1309 |   +9.63  746 |  Virginia
 536  Kennedy Austin            =  +2.19      255  |   +1.46  514 |   +0.73  857 |  +11.68  641 |  UMBC
 537  Maya Braxton-Young        =  +2.19      298  |   +0.86  846 |   +1.33  449 |   +9.36  764 |  New Hampshire
 538  Ana Pinheiro              =  +2.19      230  |   +0.97  767 |   +1.21  528 |  +16.04  477 |  Idaho
 539  Gabby Spink               =  +2.18      210  |   +0.57 1063 |   +1.62  332 |   +9.99  728 |  Saint Louis
 540  Kailyn Fields             =  +2.18      233  |   +1.03  735 |   +1.15  561 |   +4.29 1121 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Mariah Clayton            =  +2.18      258  |   +1.76  397 |   +0.42 1140 |  +13.14  572 |  Southern Miss.
 542  Tutu Clayton              =  +2.18      328  |   +1.42  532 |   +0.76  832 |   +8.76  799 |  UIC
 543  Thalia Shepard            =  +2.18      230  |   +0.03 1494 |   +2.15  164 |   +1.96 1315 |  Towson
 544  Gracie Grzesk             =  +2.18      183  |   +2.76  140 |   -0.58 2178 |   +8.94  786 |  Green Bay
 545  Mallory Heyer             =  +2.16      357  |   +1.96  320 |   +0.20 1350 |  +13.33  568 |  Oregon
 546  Marley Washenitz          =  +2.16      194  |   +2.02  307 |   +0.14 1422 |   +4.69 1088 |  UNLV
 547  Jacy Weisbrod             =  +2.16      147  |   +0.93  801 |   +1.24  509 |  +25.17  228 |  Butler
 548  Divine Dibula             =  +2.16      252  |   +1.47  512 |   +0.69  887 |   +9.73  742 |  Monmouth
 549  Crystal Henderson         =  +2.16      329  |   +1.56  470 |   +0.60  973 |  +20.70  345 |  Texas St.
 550  Cristina Parrella         =  +2.16      140  |   +0.61 1030 |   +1.55  355 |  +13.66  556 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Natalia Chavez            =  +2.15      117  |   +1.56  471 |   +0.59  977 |  +18.13  411 |  Abilene Christian
 552  Divine Bourrage           =  +2.15      106  |   +1.16  660 |   +0.99  657 |  +38.72   42 |  Illinois
 553  Jess Ross                 =  +2.15      228  |   +1.24  621 |   +0.91  709 |   +2.76 1252 |  Massachusetts
 554  Aina Cargol               =  +2.15      370  |   +0.67  977 |   +1.47  388 |   +9.53  753 |  San Francisco
 555  Johnea Donahue            =  +2.15      340  |   +2.49  197 |   -0.34 1948 |   +6.71  929 |  Georgetown
 556  Hannah Wickstrom          =  +2.14      402  |   +2.08  293 |   +0.07 1507 |  +10.25  711 |  Purdue
 557  Shailyn Pinkney           =  +2.14      124  |   +0.41 1175 |   +1.73  288 |  +10.11  719 |  Seton Hall
 558  Lucía Martínez López      =  +2.14      177  |   +0.79  901 |   +1.35  442 |  +17.64  424 |  Miami (OH)
 559  Kamora Pruitt             =  +2.14      220  |   +0.46 1145 |   +1.68  307 |  +10.23  712 |  NC State
 560  Riley Weiss               =  +2.13      402  |   +2.26  250 |   -0.13 1708 |   +6.50  947 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Leia Edwards              =  +2.12      207  |   +1.57  466 |   +0.55 1017 |   +1.07 1389 |  Lehigh
 562  Raina Tomasicka           =  +2.12      240  |   +0.33 1242 |   +1.79  272 |  +12.77  586 |  New Mexico St.
 563  Brooke Moore              =  +2.12      160  |   +0.86  847 |   +1.26  488 |  +20.07  359 |  St. John's (NY)
 564  Emma Troxell              =  +2.11      140  |   +1.17  653 |   +0.94  691 |  +17.08  438 |  Abilene Christian
 565  Malia Ruud                =  +2.11      235  |   +0.24 1315 |   +1.87  248 |   +1.34 1363 |  Washington St.
 566  Leah Philpotts            =  +2.11      198  |   -0.78 2258 |   +2.89   49 |  +10.66  689 |  Stony Brook
 567  Ella Weaver               =  +2.11      311  |   +0.65  998 |   +1.46  398 |   +5.13 1050 |  Toledo
 568  Jasia Ross                =  +2.10      131  |   -0.19 1704 |   +2.29  120 |  +18.29  408 |  Austin Peay
 569  Alisha Peavy              =  +2.10      252  |   +0.82  876 |   +1.28  478 |  +17.45  429 |  Tulsa
 570  Natalie Wetzel            =  +2.10      170  |   +1.55  476 |   +0.54 1025 |  +26.46  203 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  S'Mya Nichols             =  +2.09      352  |   +1.30  587 |   +0.80  805 |   +8.56  809 |  Kansas
 572  Kendall Puryear           =  +2.09      277  |   +0.83  865 |   +1.26  489 |  +10.12  717 |  South Fla.
 573  Carter McCray             =  +2.09      103  |   +1.04  725 |   +1.05  619 |  +33.34   91 |  Michigan St.
 574  Libby Hutton              =  +2.09      301  |   +2.50  194 |   -0.41 2033 |   +4.25 1123 |  Boise St.
 575  Sharni Reisinger          =  +2.09      224  |   +0.44 1161 |   +1.65  320 |   +8.07  840 |  Davidson
 576  Alyssa Ervin              =  +2.08      364  |   +1.58  465 |   +0.51 1060 |  +11.50  650 |  Furman
 577  Mary-Anna Asare           =  +2.08      383  |   +2.08  291 |   +0.00 1578 |   +8.70  801 |  Virginia
 578  Nyadieng Yiech            =  +2.08      340  |   +1.35  567 |   +0.72  864 |   +6.73  926 |  Grand Canyon
 579  Brittani Wells            =  +2.07      311  |   +1.29  595 |   +0.79  814 |  +14.69  523 |  Louisiana Tech
 580  Safi Kolliegbo            =  +2.07      253  |   +1.36  561 |   +0.70  875 |   +3.61 1185 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Heather Baymon            =  +2.06      248  |   +1.59  456 |   +0.47 1097 |   -1.31 1569 |  Northern Colo.
 582  Joy Egbuna                =  +2.06      100  |   +1.45  520 |   +0.61  957 |  +29.14  151 |  Florida St.
 583  Rylee Little              =  +2.06      208  |   +1.11  682 |   +0.94  688 |  +18.40  403 |  Utah
 584  Heidi Williams            =  +2.05      286  |   +0.93  795 |   +1.11  579 |  +10.39  705 |  UMBC
 585  Ashley Knox               =  +2.04       89  |   +1.61  452 |   +0.43 1127 |  +21.25  330 |  Auburn
 586  Edessa Noyan              =  +2.04      138  |   +2.22  254 |   -0.18 1758 |  +31.52  111 |  Nebraska
 587  Molly Lavin               =  +2.04      235  |   +0.88  836 |   +1.16  557 |   +6.92  912 |  Drexel
 588  Kaety L'Amoreaux          =  +2.04      336  |   +1.59  458 |   +0.44 1118 |   +7.54  871 |  Fairfield
 589  Koko Akridge              =  +2.03      357  |   -0.05 1568 |   +2.08  181 |   +7.61  866 |  Sacramento St.
 590  Adja Kane                 =  +2.03      327  |   +1.53  483 |   +0.50 1067 |   +9.26  770 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Prasayus Notoa            =  +2.03      282  |   +1.49  505 |   +0.54 1027 |  +17.99  414 |  BYU
 592  Yu Han Lin                =  +2.02      321  |   +1.25  611 |   +0.77  824 |   +5.04 1060 |  Marquette
 593  Brooklynn Haywood         =  +2.02      273  |   +1.72  415 |   +0.30 1249 |  +12.74  588 |  Oregon
 594  Júlia Garcia Roig         =  +2.02      313  |   +0.37 1212 |   +1.64  322 |   +4.98 1062 |  Drexel
 595  Dani Carnegie             =  +2.02      313  |   +1.43  526 |   +0.59  982 |  +19.01  383 |  Iowa
 596  Taylor Young              =  +2.02      326  |   +1.93  331 |   +0.08 1491 |   +4.20 1127 |  Oregon St.
 597  LaNae' Corbett            =  +2.01      217  |   -0.25 1752 |   +2.26  126 |   +7.28  892 |  Elon
 598  Kaniya Boyd               =  +2.01      306  |   +0.93  794 |   +1.08  594 |   +8.85  791 |  Texas A&M
 599  Keira Lindemans           =  +2.00      130  |   +1.76  398 |   +0.24 1307 |   +7.99  847 |  Oregon St.
 600  Gina Davorija             =  +2.00      312  |   +3.58   67 |   -1.58 2872 |   +9.87  736 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Blanca Thomas             =  +2.00      169  |   +0.40 1182 |   +1.59  343 |  +13.74  555 |  North Carolina
 602  Kate Hollifield           =  +2.00      247  |   +1.50  494 |   +0.49 1071 |  +12.54  596 |  Western Caro.
 603  Maddy Skorupski           =  +2.00      360  |   +2.06  300 |   -0.06 1640 |   +3.98 1153 |  Green Bay
 604  Caitlyn Martin            =  +1.99      172  |   -0.11 1623 |   +2.10  175 |  +15.85  484 |  Fordham
 605  Gianna Smith              =  +1.98      109  |   +1.63  446 |   +0.35 1201 |  +21.52  315 |  Colorado St.
 606  Nyla Brooks               =  +1.98      397  |   +1.98  316 |   +0.00 1583 |   +9.59  749 |  North Carolina
 607  Abigail Wright            =  +1.98      350  |   +1.05  723 |   +0.93  701 |   +5.08 1055 |  Harvard
 608  Daejah Richmond           =  +1.98      294  |   +0.85  852 |   +1.13  575 |   +6.03  984 |  Memphis
 609  Jaecy Eggers              =  +1.97      301  |   +2.19  265 |   -0.21 1799 |   +5.71 1003 |  Eastern Wash.
 610  Tootie Lockett            =  +1.96      229  |   +1.08  700 |   +0.89  731 |  +18.03  412 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Alyssa Jackson            =  +1.96      209  |   +1.14  671 |   +0.82  789 |   +9.08  779 |  San Diego St.
 612  Tateyoina Harris          =  +1.95      233  |   +1.17  657 |   +0.79  813 |   +4.73 1084 |  Coastal Carolina
 613  Sa'Myah Smith             =  +1.94      249  |   +1.58  464 |   +0.37 1190 |  +20.77  344 |  Oklahoma
 614  Kejia Ran                 =  +1.94      181  |   +0.27 1285 |   +1.67  314 |  +12.67  590 |  Xavier
 615  Clare Valentine           =  +1.94      245  |   +0.37 1214 |   +1.57  352 |   +7.29  891 |  Idaho St.
 616  Jamisyn Stinson           =  +1.94      205  |   +1.79  385 |   +0.15 1415 |   +4.13 1137 |  North Florida
 617  Laniah Wills              =  +1.94      186  |   +2.53  187 |   -0.59 2187 |  +22.60  290 |  Butler
 618  GiGi Battle               =  +1.94      160  |   +1.73  411 |   +0.21 1345 |  +25.03  233 |  Indiana
 619  Jianna Morris             =  +1.92      346  |   +2.33  230 |   -0.41 2027 |  +12.59  594 |  Arkansas
 620  McKenna Johnson           =  +1.92      251  |   +1.60  454 |   +0.32 1238 |   +5.26 1040 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Sina Höllerl              =  +1.92      163  |   +1.02  737 |   +0.89  727 |  +26.77  196 |  Oklahoma
 622  Addison Carr              =  +1.91      119  |   +1.02  738 |   +0.89  724 |  +26.80  195 |  Texas St.
 623  Dyani Ananiev             =  +1.91      229  |   +1.29  592 |   +0.63  939 |   +8.83  794 |  Portland
 624  Maliyah Meeks             =  +1.91      153  |   +1.24  618 |   +0.67  905 |   +2.20 1297 |  Troy
 625  Madison Naro              =  +1.90      236  |   +0.74  931 |   +1.17  555 |  +11.52  647 |  UC Santa Barbara
 626  Lani Smallwood            =  +1.90      115  |   +0.67  979 |   +1.23  516 |  +25.30  223 |  Mississippi St.
 627  Khia Miller               =  +1.90      356  |   +1.83  371 |   +0.07 1508 |   +7.19  895 |  Georgetown
 628  Halli Poock               =  +1.90      326  |   +2.97  109 |   -1.07 2572 |   +9.03  783 |  Murray St.
 629  Maddie Cox                =  +1.90       92  |   +0.45 1149 |   +1.45  403 |  +21.37  321 |  NC State
 630  Ashanti Fox               =  +1.89      337  |   +1.49  506 |   +0.41 1149 |   +3.64 1184 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Michelle Ugwah            =  +1.89      177  |   +0.28 1284 |   +1.62  331 |   +8.38  820 |  Eastern Ky.
 632  Laura Vilcinskas          =  +1.89      137  |   +1.50  493 |   +0.39 1165 |  +32.65   95 |  TCU
 633  Jocelyn Land              =  +1.89      183  |   +1.77  393 |   +0.12 1443 |   +3.09 1224 |  Montana
 634  Asha Sra                  =  +1.89      182  |   +0.03 1497 |   +1.86  253 |  +21.26  329 |  Tulane
 635  Ayanna Franks             =  +1.88      279  |   +1.32  580 |   +0.56 1012 |   +2.04 1311 |  Massachusetts
 636  Kinley Asp                =  +1.88      373  |   +1.80  383 |   +0.07 1503 |   +4.85 1072 |  Marquette
 637  Manuella Alves            =  +1.88      129  |   +0.93  793 |   +0.94  689 |  +35.06   69 |  Illinois
 638  Lauryn Swann              =  +1.87      153  |   +0.13 1400 |   +1.75  282 |  +27.41  181 |  Rutgers
 639  Karina Bystry             =  +1.87      223  |   +0.91  808 |   +0.96  681 |  +21.32  323 |  Butler
 640  Kaylinn Bethea            =  +1.86      198  |   +2.11  281 |   -0.24 1836 |   +0.43 1452 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Tabitha Betson            =  +1.86      194  |   +0.98  757 |   +0.88  740 |  +27.73  174 |  Michigan St.
 642  Asani Ceaser              =  +1.85      205  |   +1.36  565 |   +0.50 1068 |   +6.08  981 |  Harvard
 643  Marie Outlay              =  +1.85      288  |   +0.71  948 |   +1.14  570 |   +4.19 1130 |  Detroit Mercy
 644  Raegan McCowan            =  +1.85      418  |   +2.36  227 |   -0.51 2105 |   +9.55  751 |  Houston
 645  Tiffany Barbosa           =  +1.85      124  |   +1.72  414 |   +0.12 1441 |  +16.76  451 |  Portland
 646  Latazia Williamson        =  +1.85      240  |   +0.94  788 |   +0.91  711 |   +9.00  785 |  South Dakota
 647  Dymonique Maxie           =  +1.85      179  |   +1.08  698 |   +0.77  828 |   +7.90  851 |  UC San Diego
 648  Lala Woods                =  +1.85      171  |   +1.39  549 |   +0.46 1106 |   +6.99  905 |  Maine
 649  Lilly Taulelei            =  +1.84      182  |   +0.69  961 |   +1.15  562 |  +17.63  425 |  Rice
 650  Grace McDonough           =  +1.84      278  |   +1.59  459 |   +0.25 1288 |  +12.12  620 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Brooke Zartman            =  +1.84      148  |   +0.00 1526 |   +1.84  260 |  +21.62  311 |  Miami (OH)
 652  Niamya Holloway           =  +1.83      224  |   -0.10 1614 |   +1.93  223 |   +5.96  988 |  Creighton
 653  Camryn Runner             =  +1.83      323  |   +1.60  455 |   +0.23 1321 |  +15.56  493 |  Colorado St.
 654  Whitley Rogers            =  +1.82      232  |   +1.90  340 |   -0.08 1658 |  +13.44  565 |  Arkansas
 655  Tyreona Sibley            =  +1.82      187  |   +1.24  617 |   +0.58  991 |  +17.02  441 |  Georgia
 656  Elisa Mevius              =  +1.82      344  |   +1.40  546 |   +0.42 1135 |   +3.83 1167 |  Green Bay
 657  Avery Wagner              =  +1.81      284  |   +0.57 1064 |   +1.25  503 |   +3.99 1152 |  Purdue Fort Wayne
 658  Ashlyn Rean               =  +1.81      266  |   +0.74  928 |   +1.07  602 |  +15.33  499 |  Fresno St.
 659  Eva Ruse                  =  +1.81      331  |   +1.90  342 |   -0.09 1671 |   +4.70 1087 |  San Diego
 660  Allison Kaminski          =  +1.81       96  |   +1.57  469 |   +0.24 1310 |   -2.01 1632 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Alyssa Sand               =  +1.81      217  |   +0.59 1044 |   +1.22  525 |   +6.52  945 |  St. Thomas (MN)
 662  Ella Johnson              =  +1.80      160  |   -0.24 1751 |   +2.04  193 |   +6.63  935 |  Montana St.
 663  Caitlyn Kramer            =  +1.80      285  |   +0.96  779 |   +0.84  773 |   +1.80 1329 |  Brown
 664  Ella Riggs                =  +1.79      132  |   +0.86  848 |   +0.94  693 |   -2.02 1634 |  Oakland
 665  Amber Bullard             =  +1.79      241  |   +0.62 1010 |   +1.17  554 |   +8.84  793 |  Cincinnati
 666  Morgan Stewart            =  +1.79      279  |   +1.68  429 |   +0.11 1463 |  +17.20  435 |  Florida St.
 667  Sarah Rambus              =  +1.79      270  |   +0.95  784 |   +0.84  774 |  +13.65  557 |  Syracuse
 668  Taylor Wilson             =  +1.78      291  |   +0.51 1108 |   +1.27  483 |   +4.90 1066 |  Army West Point
 669  Kyla Abraham              =  +1.78      127  |   +0.55 1071 |   +1.23  511 |  +29.54  141 |  Baylor
 670  Marley Bell               =  +1.78      129  |   +1.81  380 |   -0.03 1618 |   +9.41  759 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Trynce Taylor             =  +1.78      206  |   -0.46 1973 |   +2.24  135 |  +14.43  535 |  James Madison
 672  Alexis Bordas             =  +1.78      105  |   +0.42 1171 |   +1.36  439 |  +27.19  183 |  West Virginia
 673  Ivana Krajina             =  +1.78      105  |   +0.27 1294 |   +1.51  368 |  +21.07  339 |  LMU (CA)
 674  Alana Reddy               =  +1.78      218  |   +0.10 1427 |   +1.67  309 |   -0.37 1510 |  Lehigh
 675  Kayla King                =  +1.78      180  |   +0.85  854 |   +0.92  703 |  +14.64  526 |  Houston
 676  Mady Cartwright           =  +1.77      267  |   +0.74  929 |   +1.03  632 |  +16.32  466 |  Tulsa
 677  Averie Lower              =  +1.77      172  |   +0.93  792 |   +0.84  775 |  +23.70  266 |  Arizona St.
 678  Leyre Urdiain             =  +1.77       87  |   +0.87  839 |   +0.90  723 |  +25.73  211 |  Georgia Tech
 679  Lydia Chatira             =  +1.77      375  |   +1.43  527 |   +0.34 1217 |   +4.80 1079 |  Harvard
 680  Blair Baugus              =  +1.76      386  |   +0.11 1414 |   +1.65  319 |   +3.72 1174 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Alice Veilleux            =  +1.76      351  |   +1.43  528 |   +0.33 1226 |   +0.85 1406 |  Bradley
 682  Eva Hamlil                =  +1.75      184  |   +0.89  821 |   +0.86  750 |  +11.93  629 |  New Mexico St.
 683  Mya Pauldo                =  +1.75      257  |   -0.36 1877 |   +2.12  171 |  +18.86  388 |  Rutgers
 684  Kathy Kersaint            =  +1.75      300  |   +0.53 1096 |   +1.23  518 |   +7.87  854 |  Monmouth
 685  Brianna McDermott         =  +1.75      193  |   +0.97  766 |   +0.77  823 |   +0.73 1416 |  Holy Cross
 686  Jaida Civil               =  +1.75      264  |   +0.69  959 |   +1.06  610 |  +21.63  309 |  Ole Miss
 687  Riley Grohman             =  +1.75      156  |   +1.07  706 |   +0.68  899 |  +13.08  574 |  Abilene Christian
 688  Izzie Harms               =  +1.75      122  |   +0.06 1461 |   +1.68  305 |  +11.03  671 |  Boise St.
 689  Chelby Jordan             =  +1.74      330  |   +1.76  400 |   -0.02 1612 |   -3.87 1769 |  Belmont
 690  Dani Ceseretti            =  +1.73      372  |   +2.07  296 |   -0.33 1939 |   +1.18 1379 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Moriah Murray             =  +1.73      286  |   +1.70  423 |   +0.04 1540 |   +6.72  928 |  Florida
 692  Brilee Price              =  +1.73      125  |   +0.69  967 |   +1.05  621 |  +17.02  440 |  Austin Peay
 693  TaTianna Stovall          =  +1.73      197  |   +1.28  597 |   +0.45 1113 |  +12.33  609 |  Chattanooga
 694  Hayleigh Breland          =  +1.73      331  |   +1.65  438 |   +0.08 1493 |  +10.09  721 |  Southern Miss.
 695  Inia Jones                =  +1.72      262  |   +2.09  286 |   -0.37 1978 |   +5.07 1056 |  Bradley
 696  Amy Terrian               =  +1.71      224  |   +0.19 1346 |   +1.52  363 |  +22.80  285 |  Michigan St.
 697  Ann Zachariah             =  +1.70      256  |   +1.23  632 |   +0.47 1092 |  +11.19  660 |  VCU
 698  Chloe Spreen              =  +1.70      135  |   +0.48 1133 |   +1.21  526 |  +16.40  463 |  Illinois St.
 699  Rebecca Donnelly          =  +1.70      286  |   +1.99  314 |   -0.29 1894 |   +4.07 1146 |  UC Davis
 700  Eve Alexander             =  +1.70      150  |   +0.79  900 |   +0.91  714 |   +5.30 1036 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Daniela López             =  +1.69      274  |   +0.12 1409 |   +1.58  351 |   +4.38 1111 |  ETSU
 702  Sa'Mya Wyatt              =  +1.69      259  |   +1.55  479 |   +0.14 1426 |  +14.70  522 |  St. John's (NY)
 703  Julia Dalan               =  +1.68      193  |   +0.68  972 |   +1.00  651 |  +12.11  621 |  Portland
 704  Lucile Jerome             =  +1.68      338  |   +2.26  248 |   -0.58 2170 |   +6.26  967 |  Xavier
 705  Jaleesa Molina            =  +1.68      200  |   +0.38 1210 |   +1.30  465 |  +12.60  593 |  Syracuse
 706  Gabby White               =  +1.68      251  |   +1.41  543 |   +0.27 1269 |  +12.84  584 |  North Carolina
 707  Isaline Alexander         =  +1.67       91  |   +0.83  861 |   +0.84  772 |  +35.05   70 |  Michigan St.
 708  Taliyah Logwood           =  +1.67      171  |   +1.78  388 |   -0.11 1683 |  +11.68  640 |  Temple
 709  Kierra Merchant           =  +1.67      195  |   +0.53 1089 |   +1.14  567 |   +0.75 1412 |  UTSA
 710  Nadia Moore               =  +1.67      340  |   +1.36  562 |   +0.31 1242 |  +10.01  727 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Syvannah Dawson           =  +1.67      205  |   +1.55  477 |   +0.12 1446 |  +14.43  533 |  St. John's (NY)
 712  Landon Forbes             =  +1.67      181  |   +1.15  669 |   +0.52 1048 |   +9.57  750 |  Missouri St.
 713  Vanessa McManus           =  +1.67      190  |   +1.28  601 |   +0.39 1162 |  +10.68  688 |  Monmouth
 714  Skylar Jones              =  +1.67      209  |   +1.83  370 |   -0.17 1743 |  +24.48  247 |  Baylor
 715  Gift Ezekiel              =  +1.67      130  |   +1.34  574 |   +0.33 1223 |  +23.44  269 |  Iowa St.
 716  Alaina Williams           =  +1.67      197  |   +1.06  712 |   +0.60  969 |  +13.00  577 |  UMBC
 717  Brooke Carlson            =  +1.66      165  |   +1.02  742 |   +0.64  927 |  +24.01  258 |  Washington
 718  Kaleo Anderson            =  +1.66      192  |   +0.15 1385 |   +1.52  366 |  +19.56  368 |  Virginia Tech
 719  Noa Morro                 =  +1.66      162  |   -0.17 1686 |   +1.83  262 |  +35.78   64 |  LSU
 720  Rhian Stokes              =  +1.66      127  |   -0.05 1570 |   +1.70  299 |   +2.27 1289 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Sylvie Jackson            =  +1.65      101  |   +0.16 1371 |   +1.49  380 |  +12.43  604 |  Davidson
 722  Yohana Fami               =  +1.65      146  |   -0.07 1595 |   +1.71  296 |  +17.82  418 |  St. John's (NY)
 723  Mikaia Litza              =  +1.64      431  |   +2.24  251 |   -0.59 2184 |   +7.49  876 |  DePaul
 724  Tyi Skinner               =  +1.64      242  |   +1.15  667 |   +0.49 1074 |  +13.02  576 |  Syracuse
 725  Ainaya Williams           =  +1.64      223  |   +0.32 1246 |   +1.31  458 |   +5.54 1016 |  Memphis
 726  Kyiah Prestridge          =  +1.64      231  |   +1.80  382 |   -0.17 1745 |  +14.82  519 |  Arkansas
 727  Katie Donovan             =  +1.63      276  |   +0.40 1187 |   +1.23  517 |   +1.37 1358 |  Davidson
 728  Alyssa Latham             =  +1.63      206  |   +1.10  688 |   +0.52 1044 |  +17.87  417 |  Virginia Tech
 729  Natalya Hodge             =  +1.62      257  |   +0.40 1189 |   +1.22  520 |  +12.04  625 |  Missouri
 730  Alonya Waldon             =  +1.62      136  |   +2.09  287 |   -0.47 2071 |   +5.87  993 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jayda McNabb              =  +1.62      340  |   +0.73  941 |   +0.89  728 |   +5.24 1044 |  Air Force
 732  Paloma Garcia Rosado      =  +1.61      227  |   +0.11 1417 |   +1.50  371 |   +2.64 1260 |  Hofstra
 733  Maya Aguilar              =  +1.61      152  |   +0.77  917 |   +0.85  766 |   +3.71 1176 |  Mercyhurst
 734  Ava Uhrich                =  +1.61      331  |   +0.98  760 |   +0.63  933 |   +1.25 1373 |  Southern Utah
 735  Mary Hollensteiner        =  +1.61      165  |   +0.53 1090 |   +1.08  597 |   +8.66  805 |  Harvard
 736  De'Naya Rippey            =  +1.60      228  |   +2.01  310 |   -0.41 2026 |  +11.73  636 |  Duquesne
 737  Ja'Kahla Craft            =  +1.60      384  |   +0.98  765 |   +0.63  938 |   +1.22 1376 |  Seton Hall
 738  Layla Davis               =  +1.60       91  |   +1.07  709 |   +0.54 1029 |   -5.40 1885 |  Northern Ariz.
 739  Ariel Little              =  +1.60      228  |   +0.24 1316 |   +1.36  438 |   +7.88  853 |  Stony Brook
 740  Kam Herring               =  +1.60      124  |   +1.39  548 |   +0.21 1347 |  +14.29  541 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Daniah Trammell           =  +1.59      193  |   +0.17 1362 |   +1.42  414 |  +15.14  505 |  Arkansas
 742  Kylie Buckley             =  +1.59      196  |   +0.94  786 |   +0.65  920 |   +7.85  856 |  St. Bonaventure
 743  Nastja Claessens          =  +1.59      449  |   +0.01 1522 |   +1.58  346 |  +13.06  575 |  Kansas St.
 744  Emma Schoen               =  +1.59      150  |   +1.57  468 |   +0.02 1560 |  +17.59  426 |  Richmond
 745  McKenna Murphy            =  +1.59      309  |   +1.54  480 |   +0.04 1528 |  +15.07  507 |  Colorado St.
 746  Jenessa Cotton            =  +1.59      142  |   -0.10 1615 |   +1.68  306 |  +11.51  648 |  Sacramento St.
 747  Kaelyn Hamilton           =  +1.59      313  |   +1.74  407 |   -0.15 1727 |  +10.14  716 |  Houston
 748  Addie Biel                =  +1.58      174  |   +1.22  634 |   +0.36 1195 |   +5.62 1009 |  App State
 749  Natalie Picton            =  +1.58      358  |   -0.01 1544 |   +1.59  345 |   +6.96  909 |  Sacramento St.
 750  Teigh Yeast               =  +1.57      333  |   +0.34 1233 |   +1.23  515 |   +4.19 1129 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Lauren Jacobs             =  +1.57      166  |   +0.53 1094 |   +1.04  624 |  +24.33  251 |  Ole Miss
 752  Samirah Mamoudou          =  +1.57      198  |   +1.71  418 |   -0.15 1721 |   -1.42 1577 |  Jacksonville
 753  Lauren Johnson            =  +1.56      244  |   +0.10 1429 |   +1.46  397 |   +2.07 1310 |  Utah Valley
 754  Jasleen Green             =  +1.56      280  |   +2.50  195 |   -0.94 2466 |   +7.42  884 |  Arizona
 755  Kyla Bryant               =  +1.56      233  |   +0.50 1119 |   +1.05  611 |   +6.65  932 |  Ga. Southern
 756  Mary Carter               =  +1.56      356  |   +1.25  610 |   +0.30 1246 |   +6.72  927 |  Wake Forest
 757  GiGi Gamble               =  +1.56      347  |   +1.49  507 |   +0.07 1506 |   +7.46  879 |  Monmouth
 758  Rachel Wirts              =  +1.56      111  |   +0.45 1148 |   +1.10  586 |   +6.30  962 |  Villanova
 759  Meghan Schultz            =  +1.55      182  |   -0.10 1616 |   +1.65  317 |   +6.57  942 |  Green Bay
 760  Jada Kendrick             =  +1.55      193  |   -0.63 2136 |   +2.18  150 |   +5.51 1017 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Kennedy Henry             =  +1.55      420  |   +2.48  200 |   -0.93 2457 |   -0.37 1511 |  Villanova
 762  Awa Fane                  =  +1.55      133  |   +0.39 1202 |   +1.16  556 |  +10.89  677 |  Stony Brook
 763  Yakiya Milton             =  +1.55       97  |   +0.78  908 |   +0.78  822 |  +22.01  304 |  Clemson
 764  Mimi Thiero               =  +1.55       98  |   +0.73  938 |   +0.82  788 |  +30.27  136 |  Maryland
 765  Myanna Hatchette          =  +1.55      317  |   +0.47 1141 |   +1.08  593 |   +5.63 1007 |  Siena
 766  Taliyah Parker            =  +1.55      141  |   +0.29 1274 |   +1.26  491 |   +8.24  831 |  Florida
 767  Michaela Fairwell         =  +1.54      119  |   +1.90  345 |   -0.36 1968 |  +14.17  544 |  UC San Diego
 768  Mya Moore                 =  +1.53      292  |   +0.80  889 |   +0.73  856 |   +4.21 1126 |  Creighton
 769  Savi Mi                   =  +1.53      178  |   +1.28  598 |   +0.25 1292 |  +11.67  643 |  San Francisco
 770  Marisa Frost              =  +1.53      281  |   +2.41  215 |   -0.88 2428 |   +0.20 1468 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Florence Dallow           =  +1.53      170  |   +0.65  997 |   +0.88  738 |  +12.28  612 |  Portland
 772  La'Nya Foster             =  +1.52      291  |   +2.31  235 |   -0.79 2354 |   +8.37  821 |  Georgia Tech
 773  Orlagh Gormley            =  +1.52      394  |   +1.56  472 |   -0.04 1619 |   -2.82 1689 |  Providence
 774  Cassidy Geddes            =  +1.52      225  |   -0.41 1931 |   +1.93  224 |   +6.46  952 |  William & Mary
 775  Nasi Simmons              =  +1.51      175  |   +0.52 1097 |   +0.99  658 |   +8.65  806 |  Columbia
 776  Carleigh Wenzel           =  +1.51      197  |   +0.52 1102 |   +0.99  656 |  +23.58  267 |  Virginia Tech
 777  Stella Lockhart           =  +1.51      146  |   +0.56 1067 |   +0.95  682 |   +8.04  841 |  Georgetown
 778  Idara Udo                 =  +1.51      227  |   +0.18 1354 |   +1.33  450 |   -0.81 1537 |  UTSA
 779  Ashlinn James             =  +1.50      153  |   +0.85  851 |   +0.65  922 |  +22.68  289 |  Indiana
 780  Daniele Paunksnyte        =  +1.50      367  |   +0.94  787 |   +0.56 1002 |   +5.47 1020 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Destiny Thomas            =  +1.50      124  |   +2.10  285 |   -0.60 2190 |  +15.17  503 |  Murray St.
 782  Olivia Klanac             =  +1.50      262  |   +2.94  114 |   -1.44 2795 |   +2.91 1238 |  Coastal Carolina
 783  Kennedy Umeh              =  +1.50      120  |   +0.46 1143 |   +1.04  629 |   +0.82 1407 |  Stanford
 784  Amaya Stewart             =  +1.50      256  |   +1.41  537 |   +0.09 1490 |   +9.48  756 |  Rhode Island
 785  Key Roseby                =  +1.50      350  |   +1.82  375 |   -0.33 1931 |  +11.09  670 |  UCF
 786  Natalia Martinez          =  +1.49      381  |   +0.68  974 |   +0.82  791 |   +4.26 1122 |  San Diego St.
 787  Brooke Bender             =  +1.49       97  |   +0.56 1069 |   +0.93  699 |  +10.80  684 |  Villanova
 788  Keslyn Secrist            =  +1.49      280  |   +1.69  427 |   -0.20 1777 |   +9.28  767 |  Murray St.
 789  Emma Briggs               =  +1.49      336  |   +0.35 1229 |   +1.14  569 |  +11.76  634 |  Furman
 790  Kate Clarke               =  +1.48      411  |   +1.00  750 |   +0.49 1075 |   +7.88  852 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Esmeralda Enriquez        =  +1.48      382  |   +1.28  603 |   +0.21 1344 |  +11.09  669 |  Houston
 792  Emilija Dakic             =  +1.48      136  |   +0.71  953 |   +0.77  827 |  +21.31  324 |  Iowa St.
 793  Harmonie Ware             =  +1.48      141  |   +0.42 1168 |   +1.05  612 |  +16.20  471 |  Georgia
 794  Ella Trinkaus             =  +1.48      175  |   +0.23 1324 |   +1.24  504 |   +7.13  899 |  St. Bonaventure
 795  Peyton Gerdes             =  +1.47      340  |   +0.61 1024 |   +0.86  748 |   +6.80  922 |  High Point
 796  Ja'naya Meyers            =  +1.47      176  |   +1.41  542 |   +0.07 1511 |  -12.68 2403 |  Morgan St.
 797  Grace Slaughter           =  +1.47      429  |   +2.71  147 |   -1.23 2683 |   +8.44  817 |  Missouri
 798  Paulina Hernandez         =  +1.47      222  |   +0.91  806 |   +0.56 1003 |   -0.54 1524 |  Youngstown St.
 799  Kendall Hendrix           =  +1.47      229  |   +0.28 1281 |   +1.19  539 |   -0.83 1541 |  Loyola Chicago
 800  Bryn Martin               =  +1.47      131  |   +0.89  822 |   +0.58  989 |  +22.72  287 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Erin Condron              =  +1.47      218  |   +0.24 1321 |   +1.23  510 |   +3.74 1173 |  UC San Diego
 802  Macie Mays                =  +1.47      262  |   +0.80  893 |   +0.67  906 |   +6.51  946 |  Missouri St.
 803  Channah Gannon            =  +1.47      162  |   +0.14 1391 |   +1.33  448 |   -4.44 1813 |  Southern Ind.
 804  Trystan James             =  +1.47      218  |   +1.78  389 |   -0.31 1911 |   +0.31 1464 |  UNLV
 805  Baylee Lowder             =  +1.46      179  |   +0.83  862 |   +0.63  937 |   +4.22 1125 |  Coastal Carolina
 806  Karisma Flores            =  +1.46      163  |   +0.21 1334 |   +1.25  494 |  +11.98  628 |  UC Santa Barbara
 807  Arianna Roberson          =  +1.46      156  |   +0.75  925 |   +0.71  873 |  +12.91  580 |  Duke
 808  Meri Kanerva              =  +1.45      359  |   +0.55 1072 |   +0.91  717 |   +6.12  978 |  Xavier
 809  Dee Alexander             =  +1.45      221  |   +1.57  467 |   -0.12 1692 |   +8.83  795 |  Cincinnati
 810  Angelica Velez            =  +1.45      165  |   +0.84  859 |   +0.61  954 |  +14.63  527 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Sara Caetano              =  +1.45      241  |   +1.17  656 |   +0.29 1260 |   +0.96 1397 |  Bowling Green
 812  Lilyana Fontcha           =  +1.45      162  |   +0.01 1516 |   +1.44  407 |  +12.44  603 |  New Mexico St.
 813  Ally Hollifield           =  +1.45      262  |   +0.15 1378 |   +1.30  472 |  +10.84  680 |  Western Caro.
 814  Saroiya Ajomale           =  +1.45      307  |   +1.49  502 |   -0.05 1628 |   +3.88 1164 |  Indiana St.
 815  Darrionna Howard          =  +1.44      187  |   +0.97  770 |   +0.47 1093 |   -2.25 1648 |  N.C. A&T
 816  Maddy Potts               =  +1.44      174  |   +0.24 1313 |   +1.20  533 |   -1.80 1614 |  Saint Joseph's
 817  Kloe Froebe               =  +1.44      323  |   +1.44  522 |   -0.00 1594 |  +15.71  488 |  Colorado St.
 818  Kendall Carruthers        =  +1.44      247  |   +0.50 1118 |   +0.93  700 |   +3.21 1217 |  Toledo
 819  Tatum Woodson             =  +1.43      204  |   +0.16 1375 |   +1.27  484 |   -2.24 1647 |  Belmont
 820  Aniya Hooker              =  +1.43      294  |   +2.00  313 |   -0.57 2164 |   +7.90  850 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Brooke Walker             =  +1.43      134  |   +0.73  937 |   +0.69  883 |  +16.65  455 |  Colorado
 822  Lea Bartelme              =  +1.42      244  |   +0.57 1061 |   +0.86  760 |  +14.15  546 |  Maryland
 823  Rieyan DeSouze            =  +1.42      174  |   +0.67  981 |   +0.75  845 |  +11.68  642 |  Texas A&M
 824  Harissoum Coulibaly       =  +1.42      219  |   +0.93  791 |   +0.49 1081 |  +17.13  436 |  Tennessee
 825  Erica Moon                =  +1.42      287  |   +0.61 1027 |   +0.81  793 |   +5.21 1047 |  Georgia Tech
 826  Chloe Dix                 =  +1.42      150  |   +0.82  873 |   +0.60  974 |   +7.56  869 |  Columbia
 827  London Weaver             =  +1.41      170  |   +0.18 1353 |   +1.24  508 |  +12.36  606 |  Chattanooga
 828  Makayla Presser-Palmer    =  +1.41      267  |   +0.36 1226 |   +1.05  613 |   +6.85  916 |  Arizona
 829  Savanna Creal             =  +1.40      235  |   +1.11  685 |   +0.30 1251 |   +4.61 1093 |  Vermont
 830  Jailynn Brill             =  +1.40      207  |   +0.40 1181 |   +1.00  655 |   +0.69 1422 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Amanda Muse               =  +1.40      108  |   +0.81  885 |   +0.59  976 |  +24.71  240 |  UCLA
 832  Lauren Bailey             =  +1.39      153  |   -0.33 1840 |   +1.72  294 |  +16.81  450 |  Furman
 833  Cate MacDonald            =  +1.39      273  |   +1.27  604 |   +0.11 1455 |   +6.04  983 |  Dartmouth
 834  Kamie Ellis               =  +1.39      138  |   +1.46  515 |   -0.07 1650 |   +5.82  994 |  Ohio
 835  Tahira Muhammad           =  +1.38      155  |   +1.14  672 |   +0.25 1300 |   +9.73  743 |  Dartmouth
 836  Jasmyn Lott               =  +1.37      283  |   +0.95  783 |   +0.42 1132 |   -1.03 1554 |  UNLV
 837  Bri Robinson              =  +1.37      195  |   +0.75  924 |   +0.62  942 |  +10.85  679 |  South Dakota
 838  Payton Muma               =  +1.37      193  |   +1.56  473 |   -0.19 1767 |   -4.39 1810 |  Wyoming
 839  Jaliya Davis              =  +1.36      362  |   +1.48  509 |   -0.11 1689 |   +8.45  815 |  Kansas
 840  Brooklynn Renn            =  +1.36      229  |   +1.04  729 |   +0.32 1230 |   +8.93  788 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Elli Guiney               =  +1.36      340  |   -0.16 1670 |   +1.52  364 |   +3.85 1165 |  Pepperdine
 842  Alannah Nerocker          =  +1.36      170  |   -0.99 2419 |   +2.35  108 |   +5.74 1001 |  Bethune-Cookman
 843  Zyanna Walker             =  +1.35      283  |   +0.15 1382 |   +1.21  531 |  +11.69  638 |  Colorado
 844  Anastasija Veljovic       =  +1.35      282  |   -1.09 2487 |   +2.44   94 |   +6.43  954 |  Fordham
 845  Shelley Duchemin          =  +1.35      167  |   -0.06 1584 |   +1.41  420 |   +2.15 1301 |  Seattle U
 846  Camryn Tade               =  +1.35      337  |   +1.11  684 |   +0.24 1313 |   +3.94 1159 |  Army West Point
 847  Chelsea Bishop            =  +1.34      167  |   +1.43  523 |   -0.09 1675 |   +5.44 1022 |  UT Arlington
 848  Kristen McMillan          =  +1.34      259  |   +0.09 1442 |   +1.25  498 |   +4.19 1128 |  Indiana St.
 849  Rayna Williams            =  +1.34      152  |   -0.77 2248 |   +2.10  176 |   -3.00 1700 |  A&M-Corpus Christi
 850  Xamiya Walton             =  +1.33      207  |   +1.54  481 |   -0.21 1793 |   +4.17 1132 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Taija Sta. Maria          =  +1.33      284  |   -0.16 1677 |   +1.50  376 |   +4.80 1078 |  Pepperdine
 852  Olivia Downs              =  +1.33      232  |   +0.52 1099 |   +0.81  795 |   +7.55  870 |  South Dakota
 853  Marissa Gingrich          =  +1.33      114  |   +0.02 1507 |   +1.31  462 |  +15.53  494 |  NJIT
 854  Miriley Simon             =  +1.33      207  |   +1.02  740 |   +0.31 1241 |   +1.54 1349 |  North Dakota St.
 855  Maggie Hutka              =  +1.33      204  |   +0.41 1178 |   +0.92  708 |   +5.24 1043 |  Idaho St.
 856  Reganne Reardon           =  +1.32      234  |   +1.21  640 |   +0.12 1449 |   +4.17 1133 |  Army West Point
 857  Emily Eadie               =  +1.32      222  |   +0.70  954 |   +0.62  948 |   +6.59  940 |  Princeton
 858  Tish Blackwood            =  +1.32      159  |   -0.33 1845 |   +1.65  318 |  +12.97  579 |  Austin Peay
 859  Magdalena Winter          =  +1.32      220  |   -0.12 1632 |   +1.44  409 |   +8.24  833 |  UIC
 860  Aubrey Shaw               =  +1.32      173  |   +0.04 1478 |   +1.27  481 |   +6.48  950 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Kortney Doman             =  +1.32      337  |   +0.16 1374 |   +1.16  560 |   +0.58 1436 |  Southern Utah
 862  Adora Nwude               =  +1.32      192  |   +0.39 1200 |   +0.93  702 |   +8.93  787 |  Wake Forest
 863  Ramiah Augurson           =  +1.32      195  |   -0.51 2024 |   +1.82  264 |  +12.17  617 |  Southern Miss.
 864  Neleigh Gessert           =  +1.32      233  |   +0.85  850 |   +0.46 1104 |   +3.03 1229 |  Creighton
 865  Mackenzie Pettinelli      =  +1.31      247  |   +0.68  970 |   +0.63  934 |   +6.18  973 |  St. Bonaventure
 866  Emilie Bessell            =  +1.31      233  |   +0.82  871 |   +0.49 1076 |   +5.43 1024 |  Davidson
 867  Izzy Sullivan             =  +1.31      144  |   +0.97  769 |   +0.34 1215 |   -0.28 1505 |  Nevada
 868  Courtenay Lee             =  +1.31      107  |   +0.01 1517 |   +1.30  469 |   -6.98 2006 |  Southeast Mo. St.
 869  Viki Matulevicius         =  +1.31      133  |   +0.71  950 |   +0.60  975 |   +3.01 1231 |  Towson
 870  Aaliyah Blanchard         =  +1.31      326  |   +0.05 1466 |   +1.25  495 |   +2.84 1244 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Anna Liepina              =  +1.31      135  |   +0.94  789 |   +0.37 1188 |  +23.26  275 |  Miami (FL)
 872  Carmen Morales Romero     =  +1.30      175  |   +1.52  489 |   -0.22 1809 |  +11.73  637 |  Southern Ill.
 873  Louis Volker              =  +1.30      361  |   +1.75  402 |   -0.46 2064 |   +8.41  818 |  DePaul
 874  Candace Kpetikou          =  +1.29      313  |   +0.85  849 |   +0.44 1123 |  +11.44  653 |  UCF
 875  Danae Powell              =  +1.29      267  |   -1.48 2757 |   +2.77   61 |   +8.25  829 |  LMU (CA)
 876  Sarah Owona               =  +1.29      250  |   +0.87  842 |   +0.42 1133 |  +10.35  707 |  Chattanooga
 877  Sinai Douglas             =  +1.28      229  |   +1.46  516 |   -0.18 1754 |   -1.63 1603 |  FGCU
 878  Elyn Bowers               =  +1.28      302  |   +2.04  302 |   -0.76 2328 |   +4.63 1092 |  Eastern Wash.
 879  Jelena Bulajic            =  +1.28      363  |   +1.36  560 |   -0.09 1666 |   +9.25  772 |  Purdue
 880  Kinley Lewis              =  +1.28      171  |   +0.25 1305 |   +1.02  637 |  +10.88  678 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Keiara Curtis             =  +1.28      158  |   +0.48 1134 |   +0.79  808 |   +1.11 1387 |  New Mexico
 882  Gabbie Grooms             =  +1.28      234  |   +0.88  837 |   +0.40 1159 |  +11.11  667 |  Chattanooga
 883  Juliann Woodard           =  +1.27      404  |   +0.41 1176 |   +0.86  754 |   +5.56 1013 |  High Point
 884  Delaney White             =  +1.27      181  |   -0.05 1567 |   +1.32  454 |   +8.32  823 |  UC Irvine
 885  Destiny Bynum-Johnson     =  +1.27      265  |   +1.07  704 |   +0.20 1351 |   +0.15 1474 |  Howard
 886  Kobe Johnson              =  +1.26      125  |   +0.54 1081 |   +0.72  866 |   +4.19 1131 |  UTEP
 887  Spela Brecelj             =  +1.26      283  |   +0.82  874 |   +0.44 1121 |   +7.50  874 |  California Baptist
 888  Emily Robinson            =  +1.26      378  |   +1.25  613 |   +0.01 1572 |  +11.27  658 |  Arkansas
 889  Imani Lester              =  +1.25      196  |   -0.14 1646 |   +1.40  424 |  +16.88  447 |  Rutgers
 890  Ashley Singhateh          =  +1.25      351  |   +1.06  713 |   +0.19 1364 |   +0.70 1418 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Cerina Rolle              =  +1.25      323  |   +1.03  733 |   +0.22 1334 |   -0.15 1497 |  FGCU
 892  Raevin Washington         =  +1.24      248  |   +1.38  553 |   -0.13 1711 |   +9.97  729 |  Duquesne
 893  Molly Rullo               =  +1.24      319  |   +1.01  746 |   +0.24 1316 |   +2.88 1241 |  Drexel
 894  Loghan Johnson            =  +1.24      171  |   +0.58 1054 |   +0.66  911 |  +12.73  589 |  UNCW
 895  Jessica Petrie            =  +1.24      188  |   +0.44 1160 |   +0.80  800 |  +15.67  491 |  Indiana
 896  NYA.ROBERTSON             =  +1.24      161  |   +0.80  896 |   +0.44 1122 |  +20.53  350 |  Tennessee
 897  Kayla Mount               =  +1.24      184  |   +1.43  525 |   -0.20 1778 |  +10.39  704 |  Western Caro.
 898  Kate Amelotte             =  +1.23      154  |   -0.01 1540 |   +1.24  506 |   +5.04 1061 |  Creighton
 899  Taya Ellis                =  +1.23      224  |   -0.25 1757 |   +1.48  385 |  +19.74  364 |  Butler
 900  Alicia Mitchell           =  +1.23      112  |   +0.98  759 |   +0.25 1291 |  +11.50  649 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Amandine Amorich          =  +1.23      201  |   -0.43 1940 |   +1.66  316 |   +3.66 1182 |  Loyola Maryland
 902  Zara Russell              =  +1.22      170  |   +1.08  699 |   +0.15 1417 |  +16.31  467 |  California
 903  London Caldwell           =  +1.22      142  |   +1.10  691 |   +0.13 1436 |   +4.32 1117 |  Delaware
 904  Hodaya Kabada             =  +1.22      119  |   +0.64  999 |   +0.57  995 |   +4.12 1139 |  CSUN
 905  Eva Agba                  =  +1.22      245  |   +0.80  887 |   +0.41 1146 |   +9.36  763 |  New Mexico St.
 906  Elena Alvarez Castellanos =  +1.22      240  |   +0.17 1359 |   +1.04  622 |   +3.29 1208 |  Davidson
 907  Aniss Tagayi              =  +1.21      253  |   +0.94  790 |   +0.27 1271 |   -2.34 1658 |  Ball St.
 908  Kynnedi Davis             =  +1.20      267  |   +1.38  551 |   -0.18 1760 |   +7.58  868 |  Southern Ill.
 909  Kayla Cooper              =  +1.20      354  |   +1.10  690 |   +0.09 1476 |   +7.38  886 |  Southern Ill.
 910  Anne Bair                 =  +1.19      284  |   +0.98  762 |   +0.22 1336 |   +5.20 1048 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Trinity Moore             =  +1.19      280  |   +0.54 1077 |   +0.65  926 |   +9.30  766 |  James Madison
 912  Shannon Blacher           =  +1.18      235  |   +0.35 1228 |   +0.83  784 |   -7.50 2050 |  Southern Ind.
 913  Laine McGurk              =  +1.18      317  |   -0.09 1609 |   +1.27  485 |   +3.02 1230 |  Drexel
 914  Anna Shreeve              =  +1.17      231  |   -1.20 2580 |   +2.37  105 |   +2.75 1254 |  Utah Valley
 915  Grace Mbugua              =  +1.17      123  |   +0.76  921 |   +0.42 1143 |  +27.12  184 |  Louisville
 916  Summer Yancy              =  +1.17      335  |   +0.31 1256 |   +0.86  757 |   +4.87 1069 |  George Mason
 917  Lilah Moore               =  +1.17      153  |   -0.05 1573 |   +1.22  522 |   -3.88 1770 |  Northern Colo.
 918  Dominique Nesland         =  +1.17      208  |   +1.42  536 |   -0.25 1848 |   -0.38 1512 |  Montana
 919  Kate Novik                =  +1.17      256  |   +0.20 1340 |   +0.97  677 |  +10.42  702 |  South Fla.
 920  Jordana Codio             =  +1.16      189  |   +0.26 1301 |   +0.91  716 |  +14.43  534 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Ava Leroux                =  +1.16      203  |   +1.07  703 |   +0.09 1483 |   +4.32 1116 |  Robert Morris
 922  Grace Ndubueze            =  +1.16      105  |   -0.34 1857 |   +1.50  372 |  +21.31  327 |  Mississippi St.
 923  Marta Guilera             =  +1.16      179  |   -0.04 1560 |   +1.20  534 |   +0.36 1459 |  Winthrop
 924  Brooke Wilson             =  +1.16      266  |   -0.14 1648 |   +1.30  464 |   +4.41 1107 |  Army West Point
 925  Toby Nweke                =  +1.16       95  |   -0.22 1733 |   +1.38  431 |  +12.08  624 |  Princeton
 926  Mia Broom                 =  +1.16      379  |   +0.96  776 |   +0.19 1365 |   +5.55 1014 |  Columbia
 927  Teryn Gardner             =  +1.16      316  |   +2.13  278 |   -0.97 2496 |   +3.95 1157 |  Gonzaga
 928  Sammie Wagner             =  +1.15      276  |   +1.65  436 |   -0.50 2097 |   +3.49 1194 |  San Diego
 929  Tatum West                =  +1.15      237  |   +0.51 1112 |   +0.64  929 |   -3.89 1772 |  Northern Colo.
 930  McKynnlie Dalan           =  +1.15      184  |   +0.61 1022 |   +0.54 1026 |   +6.34  961 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Elisabeth Aegisdottir     =  +1.15      198  |   +0.54 1076 |   +0.61  962 |   -1.93 1628 |  Liberty
 932  Cori Allen                =  +1.15      212  |   +1.00  747 |   +0.15 1421 |   +5.80  999 |  Dayton
 933  Sophia Gregory            =  +1.15      226  |   -0.46 1967 |   +1.60  338 |   -2.13 1642 |  Liberty
 934  Reyleigh Hess             =  +1.15      252  |   +1.22  637 |   -0.07 1648 |   +6.93  911 |  California Baptist
 935  Alyssa Berry              =  +1.14      176  |   +1.03  732 |   +0.11 1460 |   +4.31 1119 |  Purdue Fort Wayne
 936  Ayala Oren                =  +1.14      360  |   +0.61 1033 |   +0.54 1028 |   +9.25  771 |  Duquesne
 937  Stella Sakalas            =  +1.14      108  |   +1.50  495 |   -0.36 1975 |  +21.04  341 |  BYU
 938  Gabriella Kelley          =  +1.14      127  |   +0.64 1001 |   +0.50 1066 |   +9.54  752 |  Penn
 939  Tessa Liggio              =  +1.14      267  |   +1.38  552 |   -0.24 1835 |   +2.50 1269 |  Bucknell
 940  Stephanie Okechukwu       =  +1.14      160  |   -0.20 1716 |   +1.33  446 |  +15.69  490 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Bergan Kinnebrew          =  +1.13      221  |   +0.55 1070 |   +0.58  987 |   -1.45 1580 |  UNLV
 942  Trinity Holsinger         =  +1.13       94  |   +1.26  606 |   -0.13 1706 |   +5.93  992 |  Liberty
 943  Sofia Munoz               =  +1.13      155  |   +1.41  541 |   -0.28 1881 |  +10.59  695 |  Georgia Tech
 944  Hannah Kohn               =  +1.13      313  |   +1.11  681 |   +0.02 1562 |  +10.07  723 |  South Fla.
 945  Karolina Padilla          =  +1.12      170  |   -0.80 2279 |   +1.93  225 |   -5.92 1924 |  Denver
 946  Deborah Davenport         =  +1.12      140  |   -0.71 2206 |   +1.83  263 |  +20.62  348 |  Arizona St.
 947  Theresa Hagans            =  +1.12      402  |   -0.10 1613 |   +1.22  523 |   +5.80  998 |  SMU
 948  Gerda Raulusaityte        =  +1.12      240  |   +0.57 1059 |   +0.54 1024 |   +5.64 1005 |  Arizona
 949  Haven Ford                =  +1.12      288  |   +2.26  247 |   -1.15 2631 |   +7.63  865 |  Murray St.
 950  Rylie Hite                =  +1.11      208  |   +1.16  661 |   -0.05 1631 |   -1.46 1581 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Meredith Tippner          =  +1.11      337  |   -0.14 1647 |   +1.25  497 |   +7.01  904 |  High Point
 952  Ashleigh Battle           =  +1.11      200  |   -0.30 1812 |   +1.41  419 |   -7.42 2045 |  Charleston So.
 953  Olivia Johnston           =  +1.11      217  |   -0.10 1619 |   +1.21  530 |   -0.92 1545 |  Lehigh
 954  Kayl Petersen             =  +1.11      307  |   +0.75  923 |   +0.35 1200 |   +5.35 1030 |  Marquette
 955  Ivona Djikanovic          =  +1.10      281  |   +0.77  914 |   +0.33 1227 |   +4.84 1074 |  St. Bonaventure
 956  Vanessa Harris            =  +1.09      289  |   +0.37 1216 |   +0.73  860 |   +4.83 1075 |  Florida
 957  Katie Reed                =  +1.09      146  |   +0.89  816 |   +0.20 1354 |  +13.45  564 |  Murray St.
 958  Regan Williams            =  +1.09      144  |   +0.65  991 |   +0.44 1124 |   +8.13  836 |  Kansas
 959  Raiane Dos Santos         =  +1.09      158  |   +0.85  856 |   +0.24 1303 |   +4.87 1068 |  Stony Brook
 960  McKinley Willardson       =  +1.09      206  |   -0.82 2290 |   +1.91  233 |   +5.62 1008 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Kennedy Langham           =  +1.09      136  |   -0.58 2095 |   +1.67  315 |   +1.77 1332 |  Southern Miss.
 962  Casey Harter              =  +1.08      394  |   +2.26  246 |   -1.18 2657 |   +2.52 1268 |  Northwestern
 963  Sara Mangan               =  +1.08      248  |   +1.63  444 |   -0.55 2145 |   +6.65  933 |  Portland
 964  Laylah Reese              =  +1.07      232  |   -0.29 1797 |   +1.37  436 |   -2.59 1674 |  Central Ark.
 965  Jasmyn Cooper-Derba       =  +1.07      367  |   +2.17  267 |   -1.10 2596 |   +3.27 1210 |  Northwestern
 966  Talayah Walker            =  +1.07      361  |   +1.29  593 |   -0.22 1804 |   +3.76 1172 |  Georgia Tech
 967  Zoe Brooks                =  +1.07      259  |   +0.62 1016 |   +0.45 1112 |   +6.23  971 |  NC State
 968  Alayna Rocco              =  +1.06      151  |   +0.32 1255 |   +0.75  846 |   +5.36 1028 |  Harvard
 969  Monet Dance               =  +1.06      175  |   +0.41 1177 |   +0.65  921 |   +6.24  970 |  William & Mary
 970  Carmen Richardson         =  +1.06      237  |   -0.79 2268 |   +1.85  257 |   +3.40 1200 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Elina Aarnisalo           =  +1.06      183  |   +1.36  566 |   -0.29 1899 |  +13.19  570 |  UCLA
 972  Alexis Cortez             =  +1.06      302  |   +0.82  872 |   +0.24 1312 |   +4.59 1094 |  Air Force
 973  Oshauna Holland           =  +1.06      272  |   +2.15  270 |   -1.09 2591 |   +6.01  985 |  Wake Forest
 974  Jade Jones                =  +1.06      263  |   -0.56 2070 |   +1.62  328 |   +7.46  878 |  Cincinnati
 975  Quanirah Montague         =  +1.06      191  |   +0.24 1320 |   +0.82  787 |   +8.00  846 |  Auburn
 976  Kaliyah Sain              =  +1.06      328  |   +1.12  677 |   -0.07 1645 |   -5.61 1898 |  Maine
 977  Delilah Soltys            =  +1.05      272  |   +0.01 1514 |   +1.04  628 |   +8.54  812 |  James Madison
 978  Mia Kalich                =  +1.05      236  |   +0.40 1188 |   +0.65  917 |   +0.55 1438 |  Youngstown St.
 979  Aima Ofunrein             =  +1.05      246  |   +1.33  577 |   -0.28 1884 |   +1.34 1362 |  Brown
 980  Kaitlin Cassidy           =  +1.05      175  |   +0.94  785 |   +0.10 1466 |   -2.06 1637 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Pinja Paananen            =  +1.04      101  |   +0.35 1232 |   +0.70  880 |  +10.66  690 |  Sacramento St.
 982  Maren Westin              =  +1.04      126  |   +0.43 1165 |   +0.61  963 |   +7.77  859 |  Green Bay
 983  Yasmeen Schmidt           =  +1.04      178  |   +0.74  932 |   +0.30 1248 |   +8.55  810 |  Grand Canyon
 984  Caitlin Staley            =  +1.04      116  |   +1.19  646 |   -0.15 1725 |  +30.32  132 |  Alabama
 985  Francie Morris            =  +1.04      212  |   +0.27 1295 |   +0.77  829 |   -5.83 1916 |  Samford
 986  Ines Garcia Monje         =  +1.03      145  |   +0.26 1302 |   +0.78  821 |   +5.43 1025 |  Davidson
 987  Evie Bruce                =  +1.03      117  |   +0.50 1122 |   +0.53 1032 |  +13.16  571 |  Chattanooga
 988  Nicole Torresani          =  +1.03      369  |   +0.13 1398 |   +0.91  718 |   +6.87  915 |  VCU
 989  Terrayah McCoy            =  +1.03      197  |   +1.74  406 |   -0.71 2282 |   -2.08 1639 |  East Texas A&M
 990  Tierney Madigan           =  +1.03      314  |   +1.66  433 |   -0.63 2218 |   -3.21 1715 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Naomy Zonzon-Huyghe       =  +1.03      174  |   -0.45 1955 |   +1.47  387 |   +8.32  824 |  UC Santa Barbara
 992  Fiona Hastick             =  +1.03      307  |   +0.40 1194 |   +0.63  932 |   +3.30 1207 |  Army West Point
 993  Jessica Ajayi             =  +1.03      135  |   +0.87  838 |   +0.15 1405 |   +7.99  848 |  San Diego
 994  Atlee Vanesko             =  +1.02      122  |   +0.88  829 |   +0.14 1425 |  +25.28  225 |  Ohio St.
 995  Vivian Iwuchukwu          =  +1.02      269  |   +1.42  533 |   -0.40 2010 |   +3.93 1161 |  Florida
 996  Ava Andrews               =  +1.02      224  |   +0.82  877 |   +0.20 1348 |   +0.17 1471 |  Delaware
 997  Piper Engelby             =  +1.02      330  |   -0.32 1829 |   +1.34  444 |   +6.26  966 |  NJIT
 998  Angelina Hodgens          =  +1.02      101  |   +0.11 1419 |   +0.91  712 |   -5.23 1872 |  Sacred Heart
 999  Anaiah Jenkins            =  +1.01      119  |   +0.04 1479 |   +0.97  673 |   +2.03 1312 |  Radford
1000  Heloisa Carrera           =  +1.01      232  |   +0.09 1441 |   +0.92  705 |  +21.20  333 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Nicole Ogun               =  +1.01      289  |   +0.49 1125 |   +0.52 1046 |   -7.75 2073 |  Utah St.
1002  Angela Williams           =  +1.01      220  |   +0.72  947 |   +0.30 1250 |   +8.48  814 |  UMBC
1003  Ellie McDermid            =  +1.01      386  |   -0.02 1546 |   +1.03  634 |   +0.12 1476 |  Bradley
1004  Pien Steenbergen          =  +1.01      169  |   +0.05 1473 |   +0.97  676 |   +8.70  800 |  Texas A&M
1005  Morgan Hawkins            =  +1.01      148  |   +0.86  845 |   +0.15 1409 |  -17.10 2631 |  Northern Ariz.
1006  Torin Rogers              =  +1.01      247  |   -0.22 1734 |   +1.23  514 |   -0.34 1508 |  App State
1007  Shay Ijiwoye              =  +1.01      420  |   +0.88  827 |   +0.12 1440 |   -3.81 1766 |  Stanford
1008  Tiara Bellamy             =  +1.01      212  |   +0.45 1151 |   +0.56 1011 |  +10.10  720 |  UMBC
1009  Ni'Kiah Chesterfield      =  +1.00      212  |   +1.37  557 |   -0.37 1980 |   +6.61  937 |  Marshall
1010  Asha Nightingale          =  +1.00      130  |   +0.42 1172 |   +0.58  988 |   +6.63  934 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Salma Khedr               =  +0.99      246  |   -0.17 1685 |   +1.17  553 |   +7.25  894 |  UIC
1012  Caroline Mullins          =  +0.99      206  |   +1.41  539 |   -0.42 2038 |   +2.90 1239 |  Coastal Carolina
1013  Aspen Caldwell            =  +0.99      314  |   +0.29 1271 |   +0.70  882 |   +4.30 1120 |  Idaho St.
1014  Ava Schmidt               =  +0.98      109  |   +0.46 1142 |   +0.52 1052 |  +16.42  462 |  Santa Clara
1015  Seleh Harmon              =  +0.98      267  |   +1.45  519 |   -0.47 2069 |   +4.71 1086 |  Pepperdine
1016  Makena Christian          =  +0.98      140  |   +0.32 1253 |   +0.66  912 |  +22.51  292 |  Minnesota
1017  Evyn Carrier              =  +0.98      154  |   +1.15  670 |   -0.17 1742 |   +9.17  775 |  UIC
1018  Jazzy Wilkerson           =  +0.98      193  |   -0.40 1921 |   +1.38  430 |   +5.09 1054 |  Idaho St.
1019  Gina Nikola Pirjak        =  +0.98      224  |   -0.62 2128 |   +1.60  340 |  +15.62  492 |  Tulsa
1020  Alyssa Koerkenmeier       =  +0.98      281  |   -0.47 1986 |   +1.45  402 |   +6.75  925 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Deniya Prawl              =  +0.98      127  |   -0.34 1851 |   +1.31  457 |  +22.90  281 |  Louisville
1022  Rubi Gray                 =  +0.97      246  |   -0.20 1719 |   +1.18  546 |  +13.51  563 |  Fresno St.
1023  Brianne Bailey            =  +0.97      116  |   +0.76  922 |   +0.22 1335 |   +2.16 1298 |  Montana St.
1024  Zachara Perkins           =  +0.97      412  |   +1.02  743 |   -0.04 1623 |  +14.84  517 |  Rutgers
1025  Amor Harris               =  +0.97      172  |   +0.62 1014 |   +0.35 1204 |   +7.43  882 |  George Washington
1026  Jayden McBride            =  +0.97      163  |   +1.16  663 |   -0.18 1761 |   +2.70 1256 |  App State
1027  Paris Gilmore             =  +0.97      123  |   +0.44 1159 |   +0.53 1035 |   +6.22  972 |  Marshall
1028  Kailyn Gilbert            =  +0.97      369  |   -0.30 1800 |   +1.26  486 |   +9.06  780 |  Texas A&M
1029  Jami Hill                 =  +0.97      175  |   +1.23  624 |   -0.26 1864 |  +21.73  308 |  Pittsburgh
1030  Olivia Schmitt            =  +0.97       97  |   +0.26 1299 |   +0.71  872 |  +17.94  416 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Kate Wernli               =  +0.97      191  |   +0.88  834 |   +0.09 1484 |   -0.98 1550 |  New Mexico
1032  J'Niya Weaver             =  +0.96      167  |   +1.23  623 |   -0.27 1875 |   -1.41 1576 |  Jacksonville
1033  Believe Tshibangu         =  +0.96      188  |   +0.52 1106 |   +0.45 1114 |   -5.46 1888 |  Eastern Mich.
1034  Ashlynn Brooke            =  +0.96      216  |   +0.89  817 |   +0.07 1509 |   +0.62 1430 |  NIU
1035  Emmy Ersdala              =  +0.96       88  |   +0.49 1130 |   +0.48 1089 |   +8.44  816 |  UC Davis
1036  Jordan Ode                =  +0.96      330  |   +1.35  571 |   -0.38 1997 |   +3.51 1192 |  Georgia Tech
1037  Abbey Schreacke           =  +0.96      175  |   +1.21  639 |   -0.25 1846 |  +10.06  724 |  Missouri
1038  Jalayah Ingram            =  +0.95      154  |   +1.22  633 |   -0.27 1871 |  +14.37  540 |  Texas Tech
1039  Trinity Rowe              =  +0.95      269  |   +1.43  524 |   -0.48 2082 |   +1.78 1330 |  Western Ky.
1040  Lana McCarthy             =  +0.95      146  |   +0.06 1463 |   +0.89  729 |   +7.51  873 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Anyla Herbert             =  +0.95      297  |   +0.88  828 |   +0.06 1515 |   +1.43 1354 |  Iona
1042  Janessa Kelley            =  +0.94      136  |   +0.02 1510 |   +0.92  704 |   -9.18 2191 |  Alabama A&M
1043  Avory DeCoite             =  +0.93       98  |   +0.37 1211 |   +0.56 1001 |   +4.34 1115 |  Montana
1044  Sophie Hawkinson          =  +0.93      229  |   +0.98  758 |   -0.05 1634 |   -0.83 1540 |  North Dakota St.
1045  Aimee Michel              =  +0.93      304  |   +0.69  960 |   +0.23 1320 |   +7.65  862 |  New Mexico St.
1046  Sydney Bass               =  +0.92      200  |   +0.09 1438 |   +0.83  782 |   +3.09 1223 |  Loyola Maryland
1047  Athena Tomlinson          =  +0.92      406  |   +0.30 1263 |   +0.62  946 |   +4.73 1083 |  Boston College
1048  Dany Diaz                 =  +0.92      184  |   -0.17 1682 |   +1.09  589 |   +8.67  804 |  Siena
1049  Marta Fernandez           =  +0.92      210  |   +0.54 1082 |   +0.38 1176 |   +6.14  977 |  Cincinnati
1050  Caterina Piatti           =  +0.92      298  |   +1.33  579 |   -0.41 2022 |   +8.10  838 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Nohealani Stores          =  +0.92      103  |   -0.36 1868 |   +1.27  482 |  +11.80  632 |  UC Irvine
1052  Gabriela Escorial Ferrero =  +0.92      145  |   +0.16 1373 |   +0.75  842 |   +4.66 1090 |  Seattle U
1053  Brianna Mead              =  +0.91      190  |   +0.93  802 |   -0.01 1602 |   +1.12 1384 |  North Florida
1054  Ashleigh Connor           =  +0.91      322  |   +0.63 1008 |   +0.29 1259 |  +13.62  558 |  Iowa St.
1055  Kiera Pemberton           =  +0.91      283  |   +1.00  749 |   -0.09 1673 |   +4.36 1113 |  San Diego
1056  Princess Okafor Nweze     =  +0.91      142  |   +0.60 1035 |   +0.31 1244 |   +0.80 1409 |  CSUN
1057  Ines Bettencourt          =  +0.91      332  |   -0.11 1621 |   +1.01  644 |   +3.04 1228 |  Gonzaga
1058  Hadley Thul               =  +0.91      253  |   +1.82  379 |   -0.91 2445 |   -2.30 1653 |  South Dakota St.
1059  Mikayla Werner            =  +0.90      221  |   -0.70 2203 |   +1.61  337 |   +3.82 1168 |  St. Thomas (MN)
1060  Chaney Spencer            =  +0.90      179  |   +0.29 1272 |   +0.61  956 |  +14.38  539 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Allie Ziebell             =  +0.90      157  |   +0.81  883 |   +0.10 1473 |   +7.78  858 |  UConn
1062  Ajong Lual                =  +0.89      100  |   +0.04 1487 |   +0.86  758 |   +9.33  765 |  Sacramento St.
1063  Lynn Peters               =  +0.89      116  |   +0.69  968 |   +0.20 1353 |   +1.36 1361 |  Liberty
1064  Madison Howard            =  +0.88      185  |   +1.13  676 |   -0.25 1841 |   +9.08  778 |  Syracuse
1065  Martina Boba              =  +0.88      229  |   +0.42 1173 |   +0.46 1102 |   +6.82  918 |  Bryant
1066  E'Marriha Johnson         =  +0.88      149  |   +1.56  474 |   -0.68 2260 |  +12.11  623 |  Louisiana Tech
1067  Alyse Aby                 =  +0.88      191  |   -0.06 1590 |   +0.94  690 |   +4.49 1103 |  Eastern Wash.
1068  Brooke McLeod             =  +0.88      279  |   -0.17 1687 |   +1.05  618 |   +4.81 1077 |  Dayton
1069  Lucia France              =  +0.88      159  |   +0.62 1019 |   +0.26 1280 |   +4.98 1063 |  ETSU
1070  Haeli Tart                =  +0.87      108  |   -0.18 1689 |   +1.04  625 |   +8.81  796 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Natalie Fox               =  +0.86      189  |   -0.63 2130 |   +1.49  381 |   +4.84 1073 |  William & Mary
1072  Nila Giraud               =  +0.86      134  |   +0.32 1249 |   +0.54 1022 |   +8.30  826 |  Siena
1073  Jyah LoVett               =  +0.86      265  |   +0.36 1224 |   +0.50 1062 |   +1.69 1337 |  Toledo
1074  Karrington Asp            =  +0.86      264  |   +0.73  934 |   +0.13 1435 |   -1.28 1567 |  North Dakota St.
1075  Macy Spencer              =  +0.86      397  |   -0.32 1828 |   +1.18  544 |   +6.05  982 |  VCU
1076  Alli Zajac                =  +0.86      156  |   +1.66  435 |   -0.80 2362 |   -6.15 1942 |  Eastern Mich.
1077  Amourie Porter            =  +0.85      268  |   +0.68  969 |   +0.16 1397 |   +8.02  843 |  South Fla.
1078  Amirah Anderson           =  +0.85      278  |   +1.85  366 |   -1.00 2525 |  +21.02  342 |  Alabama
1079  Praise Egharevba          =  +0.85      126  |   +0.36 1223 |   +0.49 1079 |   +2.92 1235 |  UTSA
1080  Mauriana Hashemian-Orr    =  +0.84       90  |   +0.23 1322 |   +0.61  955 |  +14.02  551 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Ashley Redd               =  +0.84      208  |   -0.58 2092 |   +1.42  415 |   +1.61 1347 |  Binghamton
1082  Amaia Jackson             =  +0.84       92  |   +1.12  680 |   -0.28 1882 |  +20.07  358 |  Clemson
1083  Shakira Gresham           =  +0.83      156  |   -0.24 1748 |   +1.07  600 |   -2.19 1645 |  Longwood
1084  Amelia Pfeiffer           =  +0.83      143  |   +0.31 1257 |   +0.52 1054 |   +4.09 1143 |  Tennessee Tech
1085  Jenna Lawrence            =  +0.83       89  |   +0.79  903 |   +0.04 1530 |  +18.38  405 |  Clemson
1086  Shakara McCline           =  +0.83      211  |   -0.12 1636 |   +0.95  683 |   +8.24  832 |  Southern Ill.
1087  Jovi Lefotu               =  +0.83      208  |   -0.62 2122 |   +1.44  406 |   -3.46 1739 |  Hawaii
1088  Adama Badjie Coly         =  +0.82      161  |   +0.65  996 |   +0.18 1386 |   +2.10 1307 |  FIU
1089  Shadasia Brackens         =  +0.82      235  |   +0.79  902 |   +0.04 1538 |   -1.49 1587 |  Old Dominion
1090  Jada Gay                  =  +0.82      182  |   -0.40 1916 |   +1.22  521 |   +9.62  747 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Anna Foley                =  +0.81      201  |   +0.58 1049 |   +0.23 1322 |   +1.00 1394 |  Villanova
1092  Tamya Smith               =  +0.81      215  |   +1.89  350 |   -1.08 2579 |   +1.86 1321 |  Memphis
1093  Arianna Jackson           =  +0.81      304  |   +0.12 1403 |   +0.69  890 |  +12.34  608 |  Iowa St.
1094  Brittany Harshaw          =  +0.81      335  |   +0.72  945 |   +0.09 1482 |   +8.85  792 |  Kansas
1095  Belle Ratliff             =  +0.81      172  |   +0.44 1157 |   +0.36 1193 |   -0.23 1501 |  North Florida
1096  Allie Daniels             =  +0.81      196  |   +1.42  531 |   -0.62 2211 |   -8.78 2158 |  Wright St.
1097  Anala Nelson              =  +0.81      273  |   +0.04 1476 |   +0.76  831 |   +3.43 1199 |  ETSU
1098  Adriana Robles            =  +0.80      248  |   +0.10 1420 |   +0.70  879 |   -2.59 1675 |  UTSA
1099  Lilli Onnela              =  +0.80      228  |   +0.24 1312 |   +0.56 1006 |   -1.84 1618 |  Davidson
1100  Krista Lukasevica         =  +0.80      167  |   +0.11 1418 |   +0.69  888 |   +3.47 1195 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Brooke Winchester         =  +0.80      145  |   +0.45 1156 |   +0.35 1202 |   +1.36 1360 |  North Florida
1102  Adrianna Gonzalez         =  +0.80      327  |   +1.17  655 |   -0.37 1987 |   +1.64 1342 |  Iona
1103  Grace Galbavy             =  +0.80      235  |   -1.21 2593 |   +2.01  200 |   +6.10  980 |  Wake Forest
1104  Izzy McPherson            =  +0.79      274  |   +0.00 1529 |   +0.79  809 |   +8.70  802 |  Chattanooga
1105  Tristen Taylor            =  +0.79      265  |   +0.47 1139 |   +0.32 1235 |   +6.83  917 |  Temple
1106  Claire Fraser             =  +0.79      278  |   +0.85  857 |   -0.06 1639 |   +0.75 1413 |  Seattle U
1107  Devin Cosgriff            =  +0.78       88  |   +0.77  911 |   +0.01 1574 |  +30.45  127 |  Michigan
1108  Millie Pearson            =  +0.78      123  |   +0.68  976 |   +0.11 1465 |   -7.48 2049 |  Morehead St.
1109  Whitney Hart              =  +0.78      195  |   +0.93  797 |   -0.15 1726 |   +7.48  877 |  Southern Miss.
1110  Olivia Leung              =  +0.78      356  |   +0.74  933 |   +0.04 1537 |   +4.05 1148 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Ava Card                  =  +0.78      153  |   +1.08  695 |   -0.31 1907 |  +12.26  613 |  Chattanooga
1112  Kya Hurt                  =  +0.77      119  |   +1.08  696 |   -0.32 1913 |  +13.80  554 |  UCF
1113  Lara Alonso               =  +0.77      217  |   +0.25 1307 |   +0.52 1051 |   +2.48 1271 |  Oregon St.
1114  Bella Hasan               =  +0.76      169  |   +0.76  919 |   +0.00 1582 |   +1.30 1368 |  Southern Utah
1115  Kendall Perry             =  +0.76      119  |   -0.26 1762 |   +1.01  646 |  +12.11  622 |  Georgetown
1116  Peris Smith               =  +0.75      140  |   +0.10 1426 |   +0.65  918 |   -3.46 1737 |  Campbell
1117  Raven Preston             =  +0.75      196  |   +0.87  841 |   -0.12 1693 |   -0.17 1498 |  App State
1118  Kyra Anderson             =  +0.75      193  |   +0.80  895 |   -0.05 1627 |  +19.29  378 |  Texas St.
1119  Delainey Miller           =  +0.75      249  |   +1.05  720 |   -0.31 1906 |   +5.30 1035 |  Santa Clara
1120  Morgan Trigueiro          =  +0.75      158  |   +0.26 1300 |   +0.49 1078 |   +3.20 1219 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  JaNyla Bush               =  +0.74      215  |   -0.57 2080 |   +1.31  459 |   +5.39 1027 |  Missouri St.
1122  Jim'Miyah Branton         =  +0.74      187  |   -0.52 2035 |   +1.26  493 |   +9.90  734 |  Austin Peay
1123  Kamari Sims               =  +0.74      239  |   +0.81  881 |   -0.07 1651 |   +5.50 1018 |  George Washington
1124  Tahys Da Silva            =  +0.74      238  |   -0.33 1847 |   +1.07  599 |  +10.43  701 |  Texas Tech
1125  Sara Lewis                =  +0.74      312  |   +0.83  863 |   -0.10 1677 |   +4.66 1089 |  George Washington
1126  Marisa Chapman            =  +0.74      273  |   -0.87 2332 |   +1.60  339 |   +4.55 1098 |  Yale
1127  Tessa Grady               =  +0.73      259  |   +1.31  581 |   -0.58 2172 |   +1.11 1386 |  Coastal Carolina
1128  Sofia Alonso              =  +0.73      346  |   +2.37  223 |   -1.64 2896 |   +4.95 1064 |  California Baptist
1129  Rebecca Osei-Owusu        =  +0.73      273  |   +0.50 1124 |   +0.23 1319 |   -7.93 2088 |  FDU
1130  Olivia Ostoni             =  +0.73      188  |   -0.09 1610 |   +0.82  790 |   -2.88 1693 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Amani Jenkins             =  +0.72       89  |   +0.15 1384 |   +0.58  992 |  +23.32  273 |  Virginia Tech
1132  J'Adore Young             =  +0.72      344  |   +0.99  752 |   -0.28 1879 |   -3.70 1755 |  Providence
1133  McKayla Hosley            =  +0.72      165  |   +0.67  982 |   +0.05 1526 |   -2.61 1677 |  Longwood
1134  Jazmyne Jackson           =  +0.71      294  |   +1.43  530 |   -0.72 2292 |   +0.18 1470 |  Louisiana
1135  Neenah George             =  +0.71      236  |   +1.24  622 |   -0.53 2117 |   -6.24 1950 |  Northern Colo.
1136  Reese Zemitis             =  +0.71      290  |   +0.88  833 |   -0.17 1744 |   +1.00 1393 |  Bucknell
1137  CJ Latta                  =  +0.71      198  |   +0.90  813 |   -0.19 1772 |   +1.81 1327 |  Boise St.
1138  Mable Doumbia             =  +0.70      182  |   -0.17 1679 |   +0.87  742 |   +2.16 1299 |  FIU
1139  Taylah Murtagh            =  +0.70      200  |   +0.08 1449 |   +0.62  945 |   -2.05 1635 |  Manhattan
1140  Nile Muguira Orbe         =  +0.70      130  |   -0.09 1612 |   +0.79  812 |   -1.81 1615 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Destinee Hooks            =  +0.69      287  |   +0.09 1440 |   +0.60  967 |  +10.89  676 |  Texas Tech
1142  Sharnecce Currie-Jelks    =  +0.69      281  |   +1.17  654 |   -0.48 2077 |   +6.69  930 |  Murray St.
1143  Gabby Casey               =  +0.69      302  |   +0.96  774 |   -0.27 1878 |   -3.86 1768 |  Saint Joseph's
1144  Jayci Rath                =  +0.69      147  |   -0.23 1740 |   +0.92  707 |   +5.56 1012 |  St. Thomas (MN)
1145  Joanie Quinn              =  +0.69      266  |   +0.29 1270 |   +0.40 1161 |   -5.84 1918 |  La Salle
1146  Vivien Nejašmić           =  +0.69      232  |   -0.77 2253 |   +1.46  396 |   -3.34 1721 |  La Salle
1147  Greta Ramon               =  +0.69      143  |   -0.35 1864 |   +1.04  626 |   -2.38 1662 |  North Ala.
1148  Marta Moscarella          =  +0.69      142  |   +0.81  880 |   -0.13 1703 |   +8.40  819 |  Xavier
1149  Emmah McAmis              =  +0.68      280  |   +1.24  616 |   -0.56 2150 |   +2.41 1280 |  ETSU
1150  Jania Akins               =  +0.68       96  |   -0.02 1551 |   +0.70  877 |   -6.18 1943 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jordin Richardson         =  +0.68      130  |   -0.40 1918 |   +1.08  592 |   -2.27 1650 |  Radford
1152  Milana Nenadic            =  +0.68      108  |   +1.29  589 |   -0.61 2208 |   +0.72 1417 |  Seattle U
1153  Julia Coleman             =  +0.68      293  |   +1.44  521 |   -0.77 2335 |   +6.60  939 |  UIC
1154  Aryelle Stevens           =  +0.68      197  |   +0.89  823 |   -0.21 1795 |  -10.44 2258 |  Georgia St.
1155  Kyndal Graham             =  +0.68      141  |   +0.31 1262 |   +0.37 1182 |   +6.41  958 |  North Texas
1156  Macey Fegan               =  +0.67      273  |   +1.07  711 |   -0.39 2006 |   -8.54 2140 |  Akron
1157  Naya Ojukwu               =  +0.67      145  |   +0.52 1101 |   +0.15 1404 |  +15.06  508 |  California
1158  Ava Sawi                  =  +0.67      194  |   -0.21 1727 |   +0.89  732 |  +10.44  700 |  Furman
1159  Kylie Ray                 =  +0.67      398  |   +1.18  648 |   -0.51 2110 |   +1.82 1326 |  San Diego
1160  Avery Sussex              =  +0.67      326  |   +0.62 1017 |   +0.05 1525 |   +1.23 1374 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Emmie Streams-Stevens     =  +0.67      228  |   +0.62 1011 |   +0.04 1531 |   -6.64 1978 |  Maine
1162  Emma Leon                 =  +0.67      129  |   +0.96  780 |   -0.29 1895 |   -2.13 1641 |  Liberty
1163  Kyra Bruyndoncx           =  +0.66      256  |   +0.15 1386 |   +0.52 1055 |   -0.11 1496 |  Davidson
1164  Amiya Moses               =  +0.66      200  |   -0.08 1600 |   +0.74  854 |   -4.74 1838 |  La Salle
1165  Antonicia Moultrie        =  +0.66      143  |   -0.21 1722 |   +0.86  753 |   -0.46 1519 |  Ohio
1166  Ivy Brown                 =  +0.65      243  |   -0.38 1901 |   +1.04  627 |  +12.30  611 |  Fresno St.
1167  Aicha Bah                 =  +0.65      250  |   +0.31 1260 |   +0.35 1208 |   -2.47 1667 |  Washington St.
1168  Kirston Verhulst          =  +0.65      290  |   +0.27 1290 |   +0.38 1173 |   +0.33 1462 |  Middle Tenn.
1169  Nevaeh Parrish            =  +0.65      127  |   +0.92  805 |   -0.27 1872 |   +5.34 1033 |  Eastern Wash.
1170  Gia Vukona                =  +0.65      107  |   -0.20 1715 |   +0.84  767 |   +3.44 1197 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Laia Crespin Pastor       =  +0.65      330  |   +0.90  815 |   -0.25 1845 |   +5.09 1052 |  VCU
1172  Nevaeh Caffey             =  +0.64      427  |   +1.92  335 |   -1.28 2709 |   +6.41  956 |  Missouri
1173  Ava Miles                 =  +0.64      141  |   +0.73  939 |   -0.08 1665 |  +25.37  219 |  Nebraska
1174  Maria Konstantinidou      =  +0.64      107  |   +0.16 1367 |   +0.48 1087 |   +4.31 1118 |  San Diego St.
1175  Chloe Mann                =  +0.64      281  |   +0.21 1331 |   +0.43 1130 |   +3.24 1214 |  Grand Canyon
1176  Kennedy Harris            =  +0.64      235  |   +0.50 1121 |   +0.14 1424 |  +12.17  618 |  West Virginia
1177  Kaylea Lacey              =  +0.64      264  |   +0.56 1068 |   +0.08 1495 |   +1.86 1320 |  Wichita St.
1178  Hilary Behrens            =  +0.64      110  |   +1.63  445 |   -0.99 2522 |   +0.06 1482 |  South Dakota St.
1179  Lyriq Mastin              =  +0.64      193  |   -0.24 1743 |   +0.87  741 |   -0.44 1518 |  Tennessee Tech
1180  Tristan Rickenbacker      =  +0.63      143  |   +0.60 1037 |   +0.03 1544 |   -3.37 1730 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jocelyn Schiller          =  +0.63      259  |   +0.96  781 |   -0.32 1928 |   -1.08 1559 |  North Dakota St.
1182  Amit Arieli               =  +0.63      169  |   +0.77  912 |   -0.14 1713 |   -4.93 1852 |  Campbell
1183  Melicia Nelson            =  +0.63      169  |   -0.02 1545 |   +0.65  924 |   +0.16 1472 |  Southern Utah
1184  Mariyah Noel              =  +0.63      200  |   -1.31 2660 |   +1.94  219 |   +4.91 1065 |  Kansas
1185  Amiyah Buchanan           =  +0.63      184  |   +1.08  694 |   -0.45 2059 |   -8.27 2120 |  Southern Ind.
1186  Eris Lester               =  +0.63      100  |   +0.82  875 |   -0.19 1768 |  +14.87  512 |  Virginia
1187  Dakota Nap                =  +0.63      182  |   -0.34 1854 |   +0.97  672 |   +5.30 1037 |  Weber St.
1188  Molly Ladwig              =  +0.63      189  |   +0.01 1521 |   +0.62  947 |  +10.37  706 |  Arizona
1189  Olivia O'Meally           =  +0.62      123  |   -0.63 2137 |   +1.25  500 |   +6.49  949 |  NJIT
1190  Jaeda Murphy              =  +0.62      318  |   -0.06 1589 |   +0.68  895 |   -3.42 1733 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Tamia Watkins             =  +0.62      283  |   +0.40 1196 |   +0.22 1329 |   +0.90 1403 |  Elon
1192  Amiyah Reynolds           =  +0.62      148  |   +0.36 1221 |   +0.26 1283 |   +1.26 1371 |  UT Arlington
1193  Lizzy Gruber              =  +0.62      297  |   +0.98  755 |   -0.37 1979 |   -4.05 1782 |  Maine
1194  Sienna Wolfe              =  +0.61      168  |   +1.30  584 |   -0.69 2267 |   -5.25 1877 |  Wofford
1195  Megan Hollingsworth       =  +0.61      314  |   -0.37 1891 |   +0.98  663 |   +4.02 1150 |  Boston College
1196  Kenley McCarn             =  +0.60      337  |   +0.56 1065 |   +0.04 1541 |   -6.22 1947 |  Belmont
1197  Shorna Preston            =  +0.60      115  |   -1.11 2502 |   +1.71  298 |   +5.98  986 |  FIU
1198  Reagan Hurst              =  +0.60      188  |   +1.20  641 |   -0.61 2203 |   +1.32 1365 |  Massachusetts
1199  Journee Harris            =  +0.59       88  |   +0.33 1243 |   +0.26 1275 |   -3.36 1727 |  Southeast Mo. St.
1200  Mahogany Chandler-Roberts =  +0.59      433  |   +1.37  556 |   -0.78 2347 |   +8.02  844 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Bailey Timmons            =  +0.59      252  |   -0.16 1674 |   +0.75  843 |   +0.45 1450 |  Louisiana
1202  Addisen Mastriano         =  +0.59       94  |   +0.18 1356 |   +0.41 1145 |   -2.02 1633 |  Detroit Mercy
1203  Jamila Ray                =  +0.58      117  |   +0.66  986 |   -0.08 1663 |   +0.64 1427 |  Western Ky.
1204  Vienna Murray             =  +0.58      102  |   +0.70  956 |   -0.12 1694 |  +24.72  238 |  Oklahoma
1205  Brooke Nichelson          =  +0.58      140  |   -0.01 1538 |   +0.59  981 |   +4.53 1099 |  Eastern Ky.
1206  Jada Hunter               =  +0.58      244  |   -1.27 2630 |   +1.85  258 |  +10.64  691 |  Fresno St.
1207  Breauna Ware              =  +0.58      300  |   -0.08 1602 |   +0.66  916 |   +4.58 1096 |  Wake Forest
1208  Claudia Acin              =  +0.58      133  |   +1.89  346 |   -1.32 2733 |   -3.02 1701 |  Liberty
1209  Taliah Cornish            =  +0.58       87  |   +0.34 1240 |   +0.24 1311 |   +3.15 1221 |  Charlotte
1210  Tyonna Bailey             =  +0.57      361  |   +0.66  990 |   -0.08 1662 |   +4.63 1091 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Justice Zimmerman         =  +0.57      109  |   -0.60 2112 |   +1.17  549 |  +12.26  614 |  Western Caro.
1212  Amaya Williams            =  +0.57      144  |   +0.00 1524 |   +0.56 1000 |  +19.45  373 |  Arizona St.
1213  Ariana Meriedy            =  +0.57      143  |   +0.78  904 |   -0.22 1806 |   +5.05 1059 |  Temple
1214  Caroline Dotsey           =  +0.56      245  |   +0.88  826 |   -0.32 1922 |   -0.94 1547 |  Massachusetts
1215  Sophia Askew-Goncalves    =  +0.56      115  |   +0.65  995 |   -0.09 1674 |  -11.00 2293 |  Grambling
1216  Macie Taylor              =  +0.55      306  |   +0.66  988 |   -0.10 1679 |   +1.74 1334 |  Cleveland St.
1217  PATIENCE JOHN             =  +0.55      113  |   +0.38 1204 |   +0.17 1391 |  -11.17 2307 |  UMES
1218  Cyriah Griffin            =  +0.55      236  |   -0.63 2135 |   +1.18  541 |   +6.26  968 |  VCU
1219  Jocelyne Grier            =  +0.55      417  |   +0.36 1225 |   +0.19 1361 |   +3.95 1156 |  Boston College
1220  Soma Okolo                =  +0.55      100  |   +0.17 1361 |   +0.38 1168 |  +23.02  279 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Kameryn Dorsey            =  +0.55      253  |   -0.24 1749 |   +0.79  806 |   +0.60 1433 |  Binghamton
1222  Lia Anderson              =  +0.55      140  |   +0.18 1349 |   +0.37 1191 |   +5.34 1032 |  Ga. Southern
1223  Aiyanna Perkins           =  +0.55      254  |   -0.38 1900 |   +0.93  698 |   -0.71 1531 |  Massachusetts
1224  Rose Simpson              =  +0.55      185  |   +0.73  940 |   -0.18 1753 |   +0.19 1469 |  UNC Greensboro
1225  Isla Juffermans           =  +0.55      201  |   +0.17 1363 |   +0.38 1175 |   -2.10 1640 |  Col. of Charleston
1226  Imani Daniel              =  +0.55      298  |   +0.41 1174 |   +0.13 1431 |   +0.12 1477 |  Louisiana
1227  Bella Pucci               =  +0.54      424  |   +0.07 1457 |   +0.48 1088 |   -0.94 1546 |  Binghamton
1228  Emmy Stout                =  +0.54      224  |   -0.36 1872 |   +0.90  721 |   -4.38 1807 |  Liberty
1229  Jaidyn Gunter             =  +0.54      136  |   -0.29 1790 |   +0.83  780 |   +7.17  896 |  Cincinnati
1230  Aurora Almón              =  +0.54       96  |   -0.31 1819 |   +0.85  763 |   +9.85  737 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Theresa Biladi            =  +0.54      269  |   +0.62 1021 |   -0.08 1655 |   -7.28 2030 |  FDU
1232  Kira Reynolds             =  +0.54      153  |   -0.32 1830 |   +0.86  756 |  +11.74  635 |  Colorado
1233  Paige Kohler              =  +0.54      209  |   -0.80 2276 |   +1.34  445 |   +4.35 1114 |  Fairfield
1234  Cail Jahnke               =  +0.53       93  |   -0.18 1696 |   +0.71  874 |  +15.52  496 |  Colorado
1235  Stella Szabo              =  +0.52      203  |   +1.00  748 |   -0.48 2085 |   -5.83 1917 |  Pacific
1236  Ariadna Termis            =  +0.52      278  |   +0.08 1451 |   +0.44 1120 |   +2.13 1305 |  Georgia Tech
1237  Mia Bergstrom             =  +0.52      319  |   +0.33 1244 |   +0.19 1368 |   +4.14 1136 |  Saint Louis
1238  Cora Horvath              =  +0.52      208  |   +0.76  918 |   -0.24 1832 |   -2.31 1654 |  East Texas A&M
1239  Samara Morrow             =  +0.52      145  |   +1.48  508 |   -0.97 2493 |  +10.80  683 |  Abilene Christian
1240  Julia Corsentino          =  +0.52      196  |   +0.96  777 |   -0.45 2054 |   -1.43 1579 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Kimmie Hicks              =  +0.52      131  |   +0.51 1115 |   +0.01 1570 |  +11.32  655 |  UNCW
1242  Kaitlyn Duhon             =  +0.52      245  |   +0.61 1029 |   -0.09 1672 |   +7.39  885 |  Auburn
1243  Caitie Gingras            =  +0.51      105  |   +1.06  715 |   -0.55 2137 |   +1.51 1350 |  Eastern Wash.
1244  Alexandra Eschmeyer       =  +0.51      329  |   +0.10 1425 |   +0.41 1148 |   -4.38 1808 |  Stanford
1245  Indiah Hutchinson         =  +0.51       99  |   +0.50 1120 |   +0.01 1569 |   +0.08 1480 |  Howard
1246  Dorja Zaja                =  +0.51      125  |   -0.16 1675 |   +0.67  904 |  +11.46  652 |  Wisconsin
1247  Summer Bostock            =  +0.51       89  |   -0.13 1642 |   +0.64  928 |   +2.29 1288 |  Northeastern
1248  Ande'a Cherisier          =  +0.51       92  |   +0.26 1296 |   +0.25 1290 |  +21.48  316 |  Pittsburgh
1249  Dora Kastl                =  +0.51      196  |   +0.86  844 |   -0.35 1962 |   +4.88 1067 |  Yale
1250  Reagan Wilson             =  +0.51      171  |   +0.68  975 |   -0.17 1747 |   +2.77 1250 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Sienna Dauer              =  +0.51      181  |   -0.43 1945 |   +0.94  692 |   +9.05  781 |  UNCW
1252  Sumayah Sugapong          =  +0.51      323  |   +0.51 1109 |   -0.01 1598 |   +6.37  959 |  Arizona
1253  Aili Tanke                =  +0.50      323  |   -0.35 1863 |   +0.85  762 |   -6.25 1951 |  Nevada
1254  Raina McGowens            =  +0.50      318  |   +0.01 1515 |   +0.49 1077 |   +8.89  789 |  Furman
1255  Destiny Thomas            =  +0.50      238  |   +0.73  935 |   -0.23 1824 |   +2.33 1284 |  Memphis
1256  Madisyn Jordan            =  +0.50      123  |   -0.27 1776 |   +0.77  826 |   +7.13  900 |  Wake Forest
1257  Danni Scully              =  +0.50      103  |   +0.98  754 |   -0.49 2088 |   +3.05 1227 |  Ohio
1258  Ma'Riya Vincent           =  +0.50      281  |   +0.12 1402 |   +0.37 1180 |   +0.99 1395 |  Wichita St.
1259  Maggie Taylor             =  +0.50      113  |   +0.11 1410 |   +0.38 1169 |   -4.17 1796 |  Drake
1260  Morgan Maldonado          =  +0.50      260  |   +1.05  724 |   -0.55 2142 |   +2.62 1262 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Hillary Dawson            =  +0.50      159  |   -0.00 1536 |   +0.50 1063 |  +12.49  598 |  Louisiana Tech
1262  Akeelah Lafleur           =  +0.50       92  |   -0.25 1760 |   +0.75  847 |   +0.74 1414 |  Towson
1263  Juliana Rodger            =  +0.49      199  |   +1.29  590 |   -0.80 2363 |   -2.81 1687 |  Morehead St.
1264  Miyah Verse               =  +0.49      288  |   +0.10 1424 |   +0.39 1164 |   +6.50  948 |  Texas A&M
1265  Kaylah Thornton           =  +0.49      205  |   -0.07 1593 |   +0.56 1009 |   -9.67 2217 |  Akron
1266  Jadyn Atchison            =  +0.48      221  |   +1.38  555 |   -0.90 2435 |   -2.36 1660 |  App State
1267  Kayla Greyvensteyn        =  +0.48       97  |   +0.98  764 |   -0.49 2095 |   -4.15 1795 |  American
1268  Mackenzie Chatfield       =  +0.48      392  |   +0.49 1132 |   -0.00 1596 |   -3.67 1750 |  Washington St.
1269  Erica Carr                =  +0.48      203  |   +0.40 1191 |   +0.08 1492 |  -11.83 2347 |  Northwestern St.
1270  Krystal Arnason           =  +0.48      217  |   -0.12 1638 |   +0.60  971 |   +2.91 1237 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kyndall Hunter            =  +0.48      378  |   +0.88  825 |   -0.41 2025 |   +8.68  803 |  Purdue
1272  Quinn Vice                =  +0.48      246  |   +0.73  936 |   -0.25 1850 |   -4.31 1805 |  Drake
1273  Cate Carlson              =  +0.48      216  |   +0.04 1484 |   +0.44 1126 |   -1.29 1568 |  Radford
1274  Stella Mavuanga           =  +0.47      148  |   +0.24 1319 |   +0.24 1317 |   +5.97  987 |  Xavier
1275  Keiara Gregory            =  +0.47      112  |   -0.65 2157 |   +1.12  577 |   +3.78 1171 |  Bethune-Cookman
1276  Naylee Cortes             =  +0.47      141  |   -0.14 1644 |   +0.61  964 |   +9.71  744 |  UNCW
1277  Luisa Vydrova             =  +0.47      275  |   -0.56 2066 |   +1.03  635 |   +3.98 1154 |  Yale
1278  Mary-Kate Tshibuabua      =  +0.47      262  |   +0.74  926 |   -0.28 1880 |   +4.13 1138 |  George Mason
1279  Grace Hintz               =  +0.47      232  |   +1.30  586 |   -0.83 2387 |   +2.60 1264 |  Weber St.
1280  Gracyn Lovette            =  +0.47      343  |   +0.36 1219 |   +0.10 1468 |   -4.62 1827 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Vera Söderblom            =  +0.46      172  |   +0.05 1468 |   +0.41 1144 |   +1.30 1369 |  USC Upstate
1282  Eleonora Villa            =  +0.46      301  |   -0.12 1639 |   +0.59  980 |   -4.43 1811 |  Washington St.
1283  Tierney Kelsey            =  +0.46      281  |   +1.40  545 |   -0.94 2465 |   +1.83 1325 |  Memphis
1284  Stanislava Kabernick      =  +0.46       90  |   +0.31 1261 |   +0.15 1410 |   +3.80 1169 |  Middle Tenn.
1285  Karina Gordon             =  +0.45      217  |   +0.67  980 |   -0.22 1802 |   -0.77 1533 |  FGCU
1286  Jordyn DeVaughn           =  +0.45      302  |   +0.60 1040 |   -0.15 1723 |   +2.81 1246 |  Air Force
1287  Sadie Sin                 =  +0.45      212  |   +0.96  778 |   -0.51 2109 |   +4.16 1135 |  UC San Diego
1288  Abbey Vallance            =  +0.45      153  |   -1.56 2794 |   +2.01  199 |   +2.32 1285 |  St. Thomas (MN)
1289  Abby Krzewinski           =  +0.44      114  |   -0.61 2116 |   +1.05  616 |   -0.81 1538 |  North Dakota St.
1290  Diamond Watters           =  +0.44      134  |   +0.79  897 |   -0.35 1965 |   -0.66 1527 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Mahli Abdouch             =  +0.44      260  |   +0.69  963 |   -0.25 1847 |   -3.07 1707 |  South Dakota St.
1292  Addy Horsley              =  +0.44      146  |   +0.56 1066 |   -0.12 1698 |   -2.18 1644 |  Utah St.
1293  Autumn McCall             =  +0.44      163  |   -0.07 1591 |   +0.50 1061 |   +1.97 1314 |  St. Thomas (MN)
1294  Nia Scott                 =  +0.44      279  |   -0.15 1657 |   +0.59  979 |   +5.59 1011 |  Bryant
1295  Chikae Desdunes           =  +0.44      172  |   -0.83 2294 |   +1.26  490 |  +14.16  545 |  Rutgers
1296  Brianna Byars             =  +0.44      399  |   +1.19  644 |   -0.75 2324 |   +2.40 1282 |  Georgetown
1297  Sara Schmerbach           =  +0.44      148  |   +0.85  853 |   -0.42 2036 |   +3.52 1191 |  Santa Clara
1298  Avery Waddington          =  +0.43      225  |   +0.63 1004 |   -0.20 1781 |   -4.29 1804 |  Montana
1299  Kennedy Holman            =  +0.43      117  |   -0.96 2393 |   +1.39  425 |  +11.63  644 |  Oregon
1300  Jaelynn Housey            =  +0.43      254  |   -0.43 1942 |   +0.86  751 |   -3.35 1723 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Isabella Wesley           =  +0.43      266  |   +0.54 1079 |   -0.11 1687 |   -0.90 1544 |  Brown
1302  Abby Tuttle               =  +0.43      262  |   +0.59 1047 |   -0.16 1734 |  -13.76 2462 |  UNI
1303  Celeste Harper            =  +0.43      185  |   +0.11 1411 |   +0.32 1237 |   -1.48 1585 |  Manhattan
1304  Khloe Ford                =  +0.43      295  |   +1.22  638 |   -0.79 2351 |   +5.68 1004 |  Missouri
1305  Layla Hays                =  +0.43       96  |   -0.51 2028 |   +0.94  694 |  +20.38  351 |  Iowa
1306  Kayla Jones               =  +0.42      287  |   +0.40 1193 |   +0.03 1548 |   +6.29  964 |  LMU (CA)
1307  Reagan Bender             =  +0.42      113  |   +0.20 1338 |   +0.22 1330 |  +19.77  363 |  Louisville
1308  Jeriyah Baines            =  +0.42       88  |   +0.46 1144 |   -0.04 1620 |   -4.53 1820 |  East Texas A&M
1309  Marta Forsline            =  +0.42      276  |   +0.47 1138 |   -0.05 1632 |   +0.62 1429 |  UC Davis
1310  Anna Kunzwiler            =  +0.42      203  |   -0.11 1625 |   +0.53 1039 |   +0.67 1425 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Mya Kone                  =  +0.41      333  |   -1.15 2533 |   +1.56  353 |   +0.50 1445 |  Middle Tenn.
1312  Nataliyah Gray            =  +0.41      179  |   -0.39 1905 |   +0.80  802 |  +14.94  511 |  Tulane
1313  Amya Moody                =  +0.41       99  |   +0.28 1283 |   +0.13 1433 |   -1.64 1605 |  CSUN
1314  Shay Shippen              =  +0.41      156  |   +0.40 1192 |   +0.01 1573 |   -2.77 1684 |  Montana
1315  Ada Toribio               =  +0.41      381  |   +0.37 1213 |   +0.04 1542 |   +6.58  941 |  VCU
1316  Elisha Dykstra            =  +0.41      105  |   -0.40 1913 |   +0.80  797 |   -3.81 1765 |  Lindenwood
1317  Xiao Zhang                =  +0.40      173  |   +0.17 1360 |   +0.23 1324 |  +13.40  566 |  Iowa St.
1318  Aubrey Hishaw             =  +0.40      192  |   -0.31 1818 |   +0.71  870 |  -10.68 2276 |  Oral Roberts
1319  Taryn Campbell            =  +0.40      227  |   +0.60 1039 |   -0.20 1785 |   -6.70 1985 |  Central Conn. St.
1320  Ilse de Vries             =  +0.40      156  |   +0.16 1376 |   +0.24 1314 |   -1.68 1609 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Jaeda Wilson              =  +0.39      208  |   +0.32 1252 |   +0.07 1499 |   +3.49 1193 |  George Washington
1322  Nevaeh Lucious            =  +0.39      176  |   -0.51 2029 |   +0.90  720 |   +4.38 1112 |  Missouri St.
1323  Jacklynn Hosier           =  +0.39      293  |   +1.34  573 |   -0.95 2478 |   +1.78 1331 |  Vermont
1324  Kaemyn Bekemeier          =  +0.39      326  |   -0.70 2199 |   +1.08  590 |   +3.45 1196 |  Missouri St.
1325  Diann Jackson             =  +0.38      198  |   +0.52 1104 |   -0.13 1710 |   -5.70 1906 |  Buffalo
1326  Zoe Stewart               =  +0.38      383  |   +0.19 1347 |   +0.20 1356 |   -0.42 1516 |  Howard
1327  Brooke Suttle             =  +0.38      311  |   +0.57 1062 |   -0.18 1763 |   +4.49 1102 |  Penn
1328  Luna Ueda                 =  +0.38      315  |   -0.25 1756 |   +0.63  935 |   +1.33 1364 |  Eastern Ky.
1329  Dayana Mendes             =  +0.38      149  |   +0.63 1007 |   -0.25 1842 |  +20.67  347 |  Miami (FL)
1330  Solenne Olenga            =  +0.38      187  |   +0.50 1123 |   -0.12 1690 |   -6.01 1931 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Alexandra Cummins         =  +0.38      190  |   +0.52 1103 |   -0.14 1719 |   +2.14 1303 |  UC San Diego
1332  Sanaa Tripp               =  +0.37      135  |   -0.45 1966 |   +0.83  785 |  +12.24  615 |  St. John's (NY)
1333  Lydia Ledford             =  +0.37      199  |   -0.86 2325 |   +1.23  513 |   +8.08  839 |  Chattanooga
1334  Layla-J Cameron           =  +0.37       94  |   +0.10 1421 |   +0.27 1273 |   -4.08 1786 |  Central Ark.
1335  Magda Freire              =  +0.37      141  |   +0.47 1137 |   -0.10 1681 |   +4.47 1105 |  Dartmouth
1336  KK Brodie                 =  +0.37      228  |   -0.21 1726 |   +0.58  983 |   -6.67 1982 |  Belmont
1337  D'Myjah Bolds             =  +0.37      330  |   +1.88  353 |   -1.51 2837 |   +4.25 1124 |  Saint Louis
1338  Simone Pelish             =  +0.37      216  |   +0.99  753 |   -0.62 2212 |   +0.36 1458 |  Villanova
1339  Jahda Denis               =  +0.37      384  |   +1.83  373 |   -1.46 2808 |   +3.95 1155 |  Saint Louis
1340  Ava Persichetti           =  +0.37      351  |   +1.23  630 |   -0.86 2414 |  +10.61  693 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Jayla Constant            =  +0.37      260  |   +0.10 1430 |   +0.27 1272 |   -3.73 1759 |  UNLV
1342  Camryn Collins            =  +0.37      250  |   +0.54 1083 |   -0.17 1751 |   +0.48 1449 |  Northeastern
1343  Teagan Mallegni           =  +0.37      280  |   +0.37 1215 |   -0.00 1593 |  +11.28  656 |  Wisconsin
1344  Cherie Spencer            =  +0.37      224  |   +0.07 1455 |   +0.30 1253 |   +5.80  997 |  North Texas
1345  Giana Hoddinott           =  +0.36      151  |   -0.36 1876 |   +0.72  863 |   -1.23 1564 |  Rider
1346  Ella Wigal                =  +0.36      162  |   -1.16 2551 |   +1.52  361 |   -5.20 1866 |  Winthrop
1347  Ava Zediker               =  +0.36      335  |   +0.80  886 |   -0.44 2053 |   +1.46 1353 |  Creighton
1348  SaBreya Monsanto          =  +0.36      145  |   -1.13 2520 |   +1.49  377 |   -0.05 1493 |  ETSU
1349  Grace Sundback            =  +0.36      165  |   -0.20 1721 |   +0.56  999 |   +4.41 1108 |  Siena
1350  Alexis Leyva              =  +0.36      320  |   -0.51 2026 |   +0.87  746 |   -0.02 1488 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Komari Booker             =  +0.35       93  |   +0.71  951 |   -0.36 1967 |   +2.44 1275 |  NIU
1352  Shamira Morton            =  +0.35      162  |   +1.18  650 |   -0.83 2384 |   -1.54 1594 |  Seton Hall
1353  Georgia Simonsen          =  +0.35      200  |   -0.16 1672 |   +0.51 1058 |   -1.87 1624 |  Radford
1354  Anjanae Richardson        =  +0.35      292  |   +0.88  832 |   -0.53 2123 |   +1.12 1383 |  Memphis
1355  Teagan Erickson           =  +0.35      112  |   +0.72  946 |   -0.37 1982 |   -1.46 1582 |  Montana St.
1356  Anisa Akinola             =  +0.34      181  |   -1.47 2749 |   +1.82  269 |   -2.97 1699 |  Queens (NC)
1357  Brynna Pukis              =  +0.34      188  |   -1.05 2460 |   +1.39  426 |   +9.50  755 |  Idaho
1358  Talia Maxwell             =  +0.34      205  |   +1.25  612 |   -0.91 2448 |   -0.97 1549 |  Cal St. Fullerton
1359  Kayleigh Heckel           =  +0.34      100  |   -0.31 1816 |   +0.65  925 |   +0.80 1410 |  UConn
1360  Jasmynne Gibson           =  +0.34      221  |   +0.52 1100 |   -0.18 1757 |   +9.96  730 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Shirel Nahum              =  +0.34      218  |   +0.30 1267 |   +0.04 1534 |   +5.23 1045 |  UC Irvine
1362  Anna Wypych               =  +0.34      103  |   -0.19 1703 |   +0.53 1037 |  +20.22  355 |  Michigan St.
1363  Jing Xuan Zheng           =  +0.34      342  |   -0.44 1952 |   +0.78  818 |   -8.30 2122 |  Tennessee St.
1364  Emma Zuccon               =  +0.34      160  |   +0.87  840 |   -0.53 2128 |   -0.90 1543 |  UAlbany
1365  Olivia Olson              =  +0.33      301  |   +0.16 1369 |   +0.17 1392 |   +2.15 1302 |  Marshall
1366  Esther Rodellar           =  +0.33      166  |   +0.17 1357 |   +0.16 1401 |   -3.72 1756 |  Sam Houston
1367  Heidur Karlsdottir        =  +0.33      162  |   +0.60 1038 |   -0.27 1870 |  +13.54  562 |  Colorado St.
1368  Grace Booth               =  +0.33      273  |   +0.83  868 |   -0.49 2094 |   +0.80 1408 |  USC Upstate
1369  Olivia Kulyk              =  +0.33      220  |   -0.78 2261 |   +1.11  583 |   +3.95 1158 |  Fordham
1370  Katie Diao                =  +0.32      140  |   +0.67  984 |   -0.34 1954 |   +4.48 1104 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Mia James                 =  +0.32      204  |   -0.03 1557 |   +0.35 1203 |   -3.05 1705 |  Col. of Charleston
1372  Ava Raymond               =  +0.32      212  |   +0.17 1358 |   +0.15 1419 |   +2.80 1247 |  UT Arlington
1373  Chauncey Andersen         =  +0.32      160  |   -0.52 2034 |   +0.83  778 |   +8.86  790 |  UC Santa Barbara
1374  Claudia Clement Marsan    =  +0.32      100  |   +0.58 1052 |   -0.26 1863 |   +0.35 1460 |  Marist
1375  Hailee Swain              =  +0.31      396  |   +0.40 1184 |   -0.09 1667 |   -3.60 1747 |  Stanford
1376  Chinenye Odenigbo         =  +0.31      200  |   +0.24 1318 |   +0.07 1502 |   -0.09 1494 |  Massachusetts
1377  Fanta Kone                =  +0.31      198  |   -0.50 2014 |   +0.81  792 |   -2.75 1681 |  Sam Houston
1378  Tanyuel Welch             =  +0.31      274  |   +1.23  626 |   -0.93 2455 |   +5.82  996 |  Missouri
1379  Emma Haan                 =  +0.31      310  |   +1.38  554 |   -1.07 2576 |   +1.03 1391 |  Vermont
1380  Taia McMechan             =  +0.30      176  |   +0.51 1117 |   -0.20 1783 |   -3.15 1713 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Avery Mier                =  +0.30       99  |   -0.73 2217 |   +1.03  633 |   -1.86 1622 |  Central Ark.
1382  Camryn O'Neil             =  +0.30      178  |   +0.09 1437 |   +0.21 1341 |   -8.67 2150 |  Jackson St.
1383  Jasmine Timmerson         =  +0.30      134  |   +0.06 1459 |   +0.24 1318 |   +2.59 1266 |  Davidson
1384  Maria Burliga             =  +0.30      253  |   -0.54 2057 |   +0.84  770 |   +7.36  888 |  San Francisco
1385  Nayli Padilla             =  +0.30      260  |   +0.04 1480 |   +0.25 1287 |   +2.26 1290 |  San Diego St.
1386  Carmaya Bowman            =  +0.29      117  |   -0.33 1838 |   +0.62  944 |   -1.03 1552 |  Mercyhurst
1387  Eva Levingston            =  +0.29      160  |   +0.45 1153 |   -0.16 1736 |   -0.23 1503 |  Robert Morris
1388  Emma Blair                =  +0.29      172  |   -0.13 1640 |   +0.42 1137 |   +0.32 1463 |  USC Upstate
1389  Ashley Chea               =  +0.29      382  |   +1.73  412 |   -1.44 2796 |   +4.50 1100 |  Princeton
1390  Sydney Huber              =  +0.29      238  |   +1.82  377 |   -1.53 2846 |   +7.34  890 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Marina Radocaj            =  +0.28      117  |   -0.70 2204 |   +0.98  662 |   -5.52 1893 |  Pacific
1392  Dionne Madjo              =  +0.28      211  |   +0.28 1279 |   -0.00 1591 |   +4.72 1085 |  San Diego St.
1393  AVERY.HURST               =  +0.28      278  |   +0.63 1006 |   -0.35 1963 |  -11.94 2355 |  Kansas City
1394  Ines Zounia               =  +0.28      123  |   +0.64 1003 |   -0.36 1974 |   +3.24 1213 |  Grand Canyon
1395  Liv Collins               =  +0.28       96  |   +0.25 1308 |   +0.03 1550 |   -8.69 2151 |  Portland St.
1396  Hannah Robbins            =  +0.28      229  |   -0.03 1555 |   +0.30 1245 |   +3.20 1218 |  Weber St.
1397  NaTallia Urlacher         =  +0.27      227  |   -0.53 2042 |   +0.80  798 |   -9.09 2182 |  Saint Mary's (CA)
1398  Abigail Casper            =  +0.27      163  |   +0.01 1513 |   +0.26 1276 |   -3.22 1716 |  Holy Cross
1399  Keira Scott               =  +0.27      190  |   -0.37 1882 |   +0.64  931 |  +12.01  626 |  Syracuse
1400  Karissa Antoine           =  +0.27      209  |   +0.39 1198 |   -0.12 1699 |   +3.68 1179 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Justice Tramble           =  +0.27      212  |   +1.10  689 |   -0.83 2390 |   +1.20 1378 |  Northeastern
1402  Ayla Habbal               =  +0.26       87  |   +0.65  994 |   -0.39 2001 |   +7.03  902 |  George Washington
1403  Timberlynn Yeast          =  +0.26      103  |   +0.67  983 |   -0.40 2019 |   +2.31 1286 |  Robert Morris
1404  Jordan Jones              =  +0.26      145  |   -0.32 1835 |   +0.58  984 |   +5.94  991 |  Florida
1405  Mackenzie Shivers         =  +0.26      106  |   +0.11 1413 |   +0.15 1413 |   +7.69  861 |  Oregon St.
1406  Taelar Felton             =  +0.26      141  |   +0.05 1467 |   +0.21 1343 |  -24.35 2904 |  Southern U.
1407  Jayla Hearp               =  +0.26      263  |   +0.59 1045 |   -0.33 1936 |   -2.71 1680 |  East Carolina
1408  Skye Owen                 =  +0.26      133  |   +0.11 1415 |   +0.15 1416 |   +2.76 1253 |  Florida
1409  Kylie Diaz                =  +0.25      184  |   -0.26 1766 |   +0.52 1050 |   +2.42 1278 |  UMass Lowell
1410  Savannah Stricker         =  +0.25      133  |   +0.08 1447 |   +0.17 1393 |   -3.03 1703 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Carrington Jones          =  +0.25      291  |   +0.44 1162 |   -0.18 1762 |  -14.98 2530 |  Southeast Mo. St.
1412  Veronaye Charlton         =  +0.25      160  |   -0.51 2022 |   +0.76  837 |   +6.34  960 |  Austin Peay
1413  Ella Ryan                 =  +0.25      133  |   -0.29 1784 |   +0.54 1031 |  +18.80  389 |  Arizona St.
1414  Hilary Fuller             =  +0.25      122  |   -0.77 2252 |   +1.02  639 |   +9.92  732 |  Oregon
1415  Noelle Anthon             =  +0.25       97  |   -0.12 1637 |   +0.37 1183 |  +11.02  672 |  Marquette
1416  Zaniyah Williams          =  +0.25       97  |   -0.16 1668 |   +0.40 1155 |   +4.39 1109 |  Auburn
1417  Larissa Hubbard           =  +0.25      102  |   -1.14 2526 |   +1.39  427 |   +0.56 1437 |  Lamar University
1418  Kamille Brown             =  +0.24      220  |   +1.15  666 |   -0.91 2443 |   -0.18 1499 |  Western Ky.
1419  Bailey Flavell            =  +0.24      305  |   +0.15 1383 |   +0.09 1481 |   -5.36 1882 |  Hawaii
1420  Jorey Buwalda             =  +0.24      158  |   +0.53 1091 |   -0.29 1896 |   +0.52 1443 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Carla Viegas              =  +0.23      347  |   +0.67  978 |   -0.44 2051 |   +6.11  979 |  Duquesne
1422  Nilah Rivera              =  +0.23       90  |   -0.02 1548 |   +0.25 1294 |   -3.91 1776 |  Hampton
1423  Summah Hanson             =  +0.23      171  |   -0.66 2160 |   +0.89  734 |   +5.35 1029 |  UC Irvine
1424  Hannah Linthacum          =  +0.23      208  |   +0.52 1107 |   -0.29 1888 |   +3.71 1175 |  Missouri St.
1425  Alden Yergey              =  +0.23      179  |   +0.60 1034 |   -0.38 1989 |   +6.92  913 |  UMBC
1426  Savannah Curry            =  +0.22      177  |   -0.34 1856 |   +0.57  998 |   +9.28  768 |  South Fla.
1427  Maya Linton               =  +0.22      117  |   +0.04 1477 |   +0.18 1381 |   -2.69 1679 |  UTSA
1428  Yana Karamfilova          =  +0.22      159  |   +0.03 1501 |   +0.20 1358 |   -5.97 1928 |  Pacific
1429  Ari Woodard               =  +0.22      275  |   +0.69  962 |   -0.47 2072 |   -1.54 1593 |  Seton Hall
1430  Mackenzie Wright-Rawls    =  +0.22      258  |   -0.73 2218 |   +0.95  685 |   +5.22 1046 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Erica King                =  +0.22      235  |   +0.21 1332 |   +0.00 1579 |   -2.54 1671 |  Youngstown St.
1432  Kanija Daniel             =  +0.22      247  |   +0.16 1377 |   +0.06 1517 |  +15.70  489 |  Tulane
1433  Shelby Bowman             =  +0.22      189  |   +0.02 1506 |   +0.20 1360 |   -2.49 1669 |  Western Ill.
1434  Paris Santacaterina       =  +0.21      149  |   -0.85 2314 |   +1.06  606 |   -4.10 1788 |  Central Ark.
1435  Lanaijha Johnson          =  +0.21      165  |   -0.19 1709 |   +0.41 1151 |   -4.73 1836 |  Sam Houston
1436  Shariah Gailes            =  +0.21      190  |   +1.07  705 |   -0.86 2413 |   -5.25 1876 |  Canisius
1437  Lina Falk                 =  +0.21      302  |   -0.41 1927 |   +0.61  951 |   +2.24 1292 |  Pepperdine
1438  Gabby Mundy               =  +0.21      148  |   +0.35 1230 |   -0.14 1717 |   -5.40 1886 |  Wofford
1439  Madison Austin            =  +0.20      117  |   +0.93  799 |   -0.73 2300 |  +10.59  696 |  Illinois St.
1440  Aolani Woldai             =  +0.20      217  |   -1.05 2458 |   +1.25  499 |   +2.42 1279 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Brooklyn Hall             =  +0.20      275  |   +0.36 1220 |   -0.17 1740 |   +3.35 1205 |  Marquette
1442  Angeliki Ziaka            =  +0.20      305  |   -0.58 2090 |   +0.77  825 |   +0.29 1465 |  UC Davis
1443  Brynn Lusby               =  +0.20      119  |   -0.21 1723 |   +0.40 1154 |   -3.99 1779 |  North Ala.
1444  Sophie Sene               =  +0.20      140  |   -0.48 1993 |   +0.68  903 |  +12.88  582 |  Colorado St.
1445  Maggie Cavanaugh          =  +0.19      369  |   -0.31 1813 |   +0.50 1064 |   +4.57 1097 |  New Hampshire
1446  Ally Timm                 =  +0.19      371  |   +1.05  722 |   -0.86 2410 |   +5.26 1041 |  DePaul
1447  Isabella Casey            =  +0.19      207  |   +1.13  674 |   -0.94 2468 |   +1.96 1316 |  Bucknell
1448  Zoli Khalil               =  +0.19      217  |   -0.08 1607 |   +0.27 1268 |   -3.76 1761 |  Towson
1449  Yanniah Boyd              =  +0.18      378  |   +0.98  756 |   -0.80 2364 |   -1.95 1630 |  Binghamton
1450  Melissa Odom              =  +0.18      143  |   +0.43 1163 |   -0.26 1855 |  +12.52  597 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Pahlyss Hokianga          =  +0.17      150  |   -0.05 1577 |   +0.23 1325 |   +6.68  931 |  Portland
1452  Daisia Mitchell           =  +0.17      236  |   -1.42 2716 |   +1.59  344 |   -1.40 1574 |  App State
1453  Julia Wilson              =  +0.17      114  |   +1.23  628 |   -1.06 2568 |   +4.58 1095 |  Gonzaga
1454  Rayne Wright              =  +0.17      197  |   +1.62  450 |   -1.45 2805 |   +9.13  777 |  Richmond
1455  Lizzie Holder             =  +0.17      177  |   +0.03 1490 |   +0.14 1428 |   -5.09 1859 |  Navy
1456  Mariah Cross              =  +0.17      178  |   +0.58 1053 |   -0.41 2030 |   +3.59 1187 |  Temple
1457  Zeryhia Aokuso            =  +0.17      232  |   +0.52 1098 |   -0.36 1966 |   +2.40 1281 |  Gonzaga
1458  Anna Gooden               =  +0.16      262  |   +0.49 1128 |   -0.32 1926 |   +6.42  955 |  Kansas
1459  Evelyn McKnight           =  +0.16      237  |   +0.28 1278 |   -0.12 1696 |   -2.91 1695 |  Youngstown St.
1460  Lev Feiman                =  +0.16      221  |   -0.45 1959 |   +0.61  958 |   +3.67 1180 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Cloe Vecina               =  +0.16      314  |   +0.69  964 |   -0.53 2121 |   +3.67 1181 |  Yale
1462  Makayla Jackson           =  +0.16      348  |   -0.68 2181 |   +0.83  781 |   -1.34 1572 |  Detroit Mercy
1463  Brynn Smith               =  +0.15      117  |   -0.15 1651 |   +0.30 1247 |   +9.24  773 |  Portland
1464  Whitney Stafford          =  +0.15      287  |   +0.03 1495 |   +0.12 1442 |  -11.30 2316 |  Kent St.
1465  Ruke Ogbevire             =  +0.15      100  |   +0.04 1482 |   +0.11 1462 |   -3.65 1748 |  Sam Houston
1466  Jade Rucker               =  +0.15      142  |   -1.13 2516 |   +1.28  479 |   +9.47  757 |  Austin Peay
1467  Ariella Henigan           =  +0.15      310  |   -0.66 2169 |   +0.81  794 |   -1.68 1608 |  Howard
1468  Mary Amoateng             =  +0.14      413  |   -0.09 1608 |   +0.23 1323 |   +3.38 1203 |  George Mason
1469  Julia Leach               =  +0.14      216  |   -0.97 2399 |   +1.11  584 |   +2.25 1291 |  Air Force
1470  Olivia Rodrigues          =  +0.14      254  |   -0.29 1794 |   +0.43 1129 |   -4.11 1789 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Olivia Brown              =  +0.13      228  |   +0.71  949 |   -0.58 2171 |  -11.41 2324 |  Wright St.
1472  Makenzie Luehring         =  +0.13      225  |   +0.72  943 |   -0.59 2181 |   -6.74 1990 |  Oakland
1473  Miyah Brown               =  +0.13      281  |   +0.44 1158 |   -0.31 1909 |   +5.34 1031 |  UIC
1474  Ema Rychtecka             =  +0.13      175  |   +0.90  811 |   -0.77 2342 |   -2.06 1636 |  Delaware
1475  Paula Tirado              =  +0.13       96  |   -0.01 1541 |   +0.14 1429 |   +8.37  822 |  San Francisco
1476  Aliyah Green              =  +0.12      156  |   -0.43 1943 |   +0.55 1014 |   -8.66 2149 |  North Dakota
1477  Madison Huhn              =  +0.12      114  |   +0.72  942 |   -0.60 2197 |  -13.64 2455 |  UTRGV
1478  Emma Lizotte              =  +0.12       90  |   -0.56 2069 |   +0.68  898 |   -1.94 1629 |  Holy Cross
1479  Lily Graves               =  +0.12      141  |   -0.62 2127 |   +0.74  851 |   -9.09 2181 |  Southern Ind.
1480  Mari Milton               =  +0.12      351  |   -0.29 1783 |   +0.40 1156 |   -0.67 1529 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Ritorya Tamilo            =  +0.12      265  |   -0.15 1660 |   +0.27 1270 |   -6.03 1934 |  Hawaii
1482  Zhen Craft                =  +0.12      141  |   -0.06 1587 |   +0.18 1383 |  +21.41  319 |  Tennessee
1483  Jahzara Green             =  +0.11       93  |   -0.63 2140 |   +0.75  849 |   -5.28 1879 |  Saint Joseph's
1484  Julianna Almeida          =  +0.11      281  |   +1.77  396 |   -1.65 2901 |   -4.13 1792 |  Navy
1485  Sania Richardson          =  +0.11      247  |   -1.00 2421 |   +1.11  582 |   +5.54 1015 |  Auburn
1486  Johanna Flores            =  +0.11      182  |   -0.16 1667 |   +0.26 1274 |   -3.43 1735 |  Iona
1487  Kylee Hunt                =  +0.10      253  |   -1.05 2454 |   +1.15  564 |   -4.28 1803 |  ULM
1488  Anna Stromberg            =  +0.10      125  |   +0.45 1155 |   -0.34 1955 |   -4.15 1793 |  NIU
1489  Alanna Benoit             =  +0.10      159  |   -0.37 1881 |   +0.47 1096 |   -5.88 1921 |  Quinnipiac
1490  Kassidy Thompson          =  +0.10      210  |   -0.23 1741 |   +0.33 1219 |   +5.10 1051 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Kamryn Doty               =  +0.10      255  |   -0.75 2235 |   +0.85  765 |   -0.51 1522 |  Elon
1492  Ellery Minch              =  +0.10      109  |   +0.27 1291 |   -0.17 1746 |   -1.51 1589 |  Western Ky.
1493  Filippa Tilliander        =  +0.10       96  |   -1.36 2682 |   +1.46  399 |   +6.60  938 |  Oregon
1494  Elizabeth Lavoie          =  +0.10      172  |   +0.10 1428 |   -0.00 1595 |   +2.76 1251 |  New Hampshire
1495  Destiny Lewis             =  +0.09      101  |   -0.37 1890 |   +0.47 1098 |  -19.27 2717 |  Grambling
1496  Ericka Huggins            =  +0.09      109  |   +0.83  867 |   -0.74 2307 |   -2.94 1697 |  Northern Colo.
1497  Ellie Richardson          =  +0.09      238  |   +0.38 1208 |   -0.29 1891 |   +8.22  834 |  Western Caro.
1498  Kayte-Madison Bjornstad   =  +0.09      212  |   +0.70  957 |   -0.61 2204 |   -9.33 2198 |  Samford
1499  Aniyah Riddell            =  +0.09      113  |   +0.42 1170 |   -0.33 1943 |   +7.45  880 |  Idaho
1500  Jala Wilson               =  +0.09      206  |   -0.71 2208 |   +0.79  807 |   +4.07 1147 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aleah Snead               =  +0.09      233  |   +0.23 1326 |   -0.14 1718 |   -5.20 1867 |  Saint Joseph's
1502  Claudia Lazaro            =  +0.08      235  |   -0.33 1844 |   +0.42 1141 |   -5.24 1875 |  New Haven
1503  Eleecia Carter            =  +0.08      188  |   +0.19 1342 |   -0.11 1686 |   -0.46 1520 |  UAB
1504  Kennedy Lee               =  +0.08      192  |   -0.60 2110 |   +0.68  900 |   +2.08 1309 |  San Diego St.
1505  Nicole Steiner            =  +0.08      155  |   +0.40 1185 |   -0.32 1917 |   +7.65  863 |  UC Santa Barbara
1506  Elise Horne               =  +0.08      106  |   +0.49 1131 |   -0.40 2021 |  -13.15 2434 |  UTRGV
1507  Maren Schmotzer           =  +0.08      179  |   -0.75 2240 |   +0.83  783 |  -11.31 2319 |  UNI
1508  Amani Williams            =  +0.08       92  |   +0.00 1527 |   +0.07 1504 |   -6.74 1989 |  ULM
1509  Kya Smith                 =  +0.07      297  |   -0.22 1730 |   +0.29 1255 |   +1.64 1340 |  Army West Point
1510  Chelsy Singleton          =  +0.07      139  |   -0.31 1815 |   +0.38 1177 |   -6.06 1936 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Sahnya Jah                =  +0.07      178  |   -0.45 1956 |   +0.52 1047 |   +2.66 1259 |  Cincinnati
1512  Kate Holmquist            =  +0.07       99  |   -0.37 1887 |   +0.44 1119 |   -3.36 1726 |  Montana
1513  Lilli Barnes              =  +0.07      293  |   +0.77  909 |   -0.71 2284 |   -5.16 1863 |  Ball St.
1514  Inés Sotelo Míguez        =  +0.06      391  |   -0.20 1711 |   +0.26 1279 |   -5.51 1892 |  Stanford
1515  Jestiny Dixon             =  +0.06      195  |   -1.43 2722 |   +1.49  378 |  -26.73 2968 |  Southern U.
1516  Grace Nelson              =  +0.06      174  |   -0.16 1671 |   +0.22 1331 |   +9.51  754 |  Illinois St.
1517  Eanae Dagons              =  +0.06      279  |   -0.50 2012 |   +0.56 1007 |   -1.03 1556 |  Indiana St.
1518  Kennedy Younkin           =  +0.06      176  |   -1.41 2709 |   +1.47  391 |  -14.87 2522 |  Northern Ky.
1519  Kat Righeimer             =  +0.06      150  |   +2.36  225 |   -2.30 3056 |   +1.83 1324 |  Northwestern
1520  Mya Moore                 =  +0.06      123  |   -0.67 2172 |   +0.73  862 |   +3.38 1202 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Madison Roman             =  +0.05      305  |   +0.05 1470 |   +0.00 1580 |   +3.26 1211 |  UAlbany
1522  Brecken Snotherly         =  +0.05      394  |   +0.31 1258 |   -0.26 1856 |   +3.90 1162 |  High Point
1523  Jordan Thomas             =  +0.05      133  |   +0.04 1481 |   +0.01 1577 |  +10.29  709 |  Georgia
1524  Madison Eddings           =  +0.05      130  |   -0.20 1717 |   +0.25 1296 |   -8.50 2137 |  Jackson St.
1525  Madison Lepley            =  +0.05      136  |   -0.31 1822 |   +0.36 1194 |   -3.46 1738 |  Purdue Fort Wayne
1526  Chloe Vasquez             =  +0.05      348  |   -0.08 1606 |   +0.13 1432 |   -0.04 1491 |  Iona
1527  Carletta Bennett          =  +0.05      316  |   +0.40 1195 |   -0.35 1960 |   -1.18 1563 |  Binghamton
1528  Miriam Diala              =  +0.04      108  |   +1.43  529 |   -1.39 2770 |   -1.86 1621 |  Toledo
1529  Cortney Howell            =  +0.04      132  |   -0.68 2185 |   +0.73  861 |   -3.36 1728 |  Manhattan
1530  Janae Kent                =  +0.04      313  |   +0.27 1292 |   -0.23 1815 |   +5.06 1058 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Neso Anisiobi             =  +0.04      205  |   +0.30 1266 |   -0.26 1854 |   -8.97 2172 |  Little Rock
1532  Hayven Smith              =  +0.04      205  |   +0.93  796 |   -0.89 2434 |   -0.77 1534 |  Western Ky.
1533  Talasia Thomas            =  +0.03      165  |   -0.11 1630 |   +0.15 1418 |   -8.84 2164 |  Kansas City
1534  Reagan Jackson            =  +0.03      195  |   -0.45 1963 |   +0.48 1084 |   +4.86 1070 |  Cincinnati
1535  Jordan Barnes             =  +0.03      104  |   +0.43 1164 |   -0.40 2016 |   -1.06 1558 |  Rider
1536  Camiah Muldrow            =  +0.03       96  |   +0.65  992 |   -0.62 2216 |   -0.82 1539 |  App State
1537  Riana Callihan            =  +0.03       93  |   -0.14 1645 |   +0.17 1389 |   -8.37 2128 |  Troy
1538  Savannah Scott            =  +0.03      104  |   +0.27 1288 |   -0.24 1833 |   +5.41 1026 |  Auburn
1539  Lamiracle Lebon           =  +0.03      152  |   -0.26 1767 |   +0.29 1258 |   -6.35 1960 |  Pacific
1540  Monajah Ford              =  +0.02      338  |   -1.13 2512 |   +1.15  563 |   -5.62 1899 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Kayla Cleaveland          =  +0.02      319  |   -0.36 1870 |   +0.38 1167 |   +1.11 1385 |  Ga. Southern
1542  Da'Brya Clark             =  +0.02      196  |   -0.22 1732 |   +0.25 1302 |   -1.34 1571 |  Charlotte
1543  Denza Allen               =  +0.02      235  |   +0.25 1310 |   -0.22 1810 |   -7.44 2047 |  Valparaiso
1544  Aubrie Kierscht           =  +0.02      174  |   -0.39 1906 |   +0.41 1147 |   +2.21 1294 |  USC Upstate
1545  Maeva GAUFFRENET          =  +0.02      157  |   -0.27 1771 |   +0.29 1257 |   +1.49 1351 |  Idaho St.
1546  Izzy Pugh                 =  +0.02      250  |   +0.66  989 |   -0.63 2222 |   -4.51 1817 |  Milwaukee
1547  Jaidyn Harper             =  +0.01      103  |   -0.59 2104 |   +0.60  972 |   +0.97 1396 |  ETSU
1548  Jaety Mandaquit           =  +0.01      153  |   -0.24 1750 |   +0.25 1293 |   +3.70 1177 |  Sacramento St.
1549  CJ Wilson                 =  +0.01      305  |   -0.38 1893 |   +0.38 1172 |   -8.98 2176 |  South Alabama
1550  Taliah Lee                =  +0.00      177  |   +0.62 1015 |   -0.62 2210 |   -9.76 2221 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Opal Bird                 =  +0.00      303  |   -0.17 1678 |   +0.17 1390 |   +3.59 1188 |  Wake Forest
1552  Joy Madison-Key           =  +0.00      236  |   -0.16 1669 |   +0.16 1399 |   +8.59  807 |  Louisiana Tech
1553  Taja Bennett              =  -0.00      108  |   +0.03 1491 |   -0.03 1617 |   -2.33 1657 |  SFA
1554  Quinn Eubank              =  -0.00      321  |   -0.15 1653 |   +0.15 1414 |   -6.91 1999 |  Belmont
1555  Kyra Perkins              =  -0.00      196  |   +0.20 1336 |   -0.21 1792 |   +2.86 1243 |  Ga. Southern
1556  Frances Ulysse            =  -0.00      205  |   +1.25  614 |   -1.25 2694 |   -1.75 1612 |  Delaware
1557  Jasmine Nivar             =  -0.01      172  |   -0.34 1860 |   +0.34 1216 |   +9.05  782 |  Florida St.
1558  Wilma Tuomi               =  -0.01      259  |   -0.20 1712 |   +0.18 1375 |   +0.74 1415 |  Iona
1559  Evelyn Shane              =  -0.01      222  |   +1.06  714 |   -1.07 2575 |   +2.50 1270 |  Saint Louis
1560  Olivia McGhee             =  -0.02      160  |   -0.39 1908 |   +0.37 1186 |   +6.30  963 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Desireck Nieves           =  -0.02      273  |   -0.51 2019 |   +0.48 1083 |  -11.77 2344 |  Stetson
1562  Sophia Mindermann         =  -0.03      225  |   -0.30 1810 |   +0.27 1265 |   -6.98 2010 |  Pacific
1563  Mason Quinn               =  -0.03      290  |   +1.04  728 |   -1.07 2573 |   +0.55 1439 |  Boise St.
1564  Ciniya Moore              =  -0.03      249  |   +0.78  906 |   -0.81 2370 |   +3.53 1190 |  Yale
1565  Sydney White              =  -0.03      228  |   -0.11 1629 |   +0.08 1494 |   +2.62 1261 |  Weber St.
1566  Ave Odegard               =  -0.04      142  |   +0.33 1241 |   -0.37 1981 |  -10.23 2249 |  Saint Mary's (CA)
1567  Nyla McFadden             =  -0.04      190  |   -0.02 1549 |   -0.02 1606 |   +7.26  893 |  UCF
1568  Helen Holley              =  -0.04      166  |   -0.04 1562 |   -0.00 1590 |   -7.41 2043 |  Ball St.
1569  Zoe Shanahan              =  -0.04      112  |   -0.15 1661 |   +0.11 1454 |   +0.54 1441 |  Pepperdine
1570  Maja Rohkohl              =  -0.04      142  |   +0.07 1452 |   -0.11 1688 |   +7.35  889 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Antil Snoddy              =  -0.04      127  |   -0.27 1773 |   +0.23 1326 |   +4.78 1082 |  Missouri St.
1572  KaMyra Barber             =  -0.04      191  |   -0.00 1531 |   -0.04 1624 |   +2.69 1258 |  North Texas
1573  Mary Carden               =  -0.05       92  |   -0.04 1559 |   -0.01 1600 |   +1.67 1338 |  Cincinnati
1574  Haven Joseph              =  -0.05      185  |   -0.65 2154 |   +0.60  966 |  -13.71 2458 |  Oral Roberts
1575  Idaysia Mercer            =  -0.05      139  |   -0.13 1643 |   +0.09 1487 |   -3.66 1749 |  Longwood
1576  Josie Gilvin              =  -0.05      262  |   -0.10 1620 |   +0.05 1519 |   -1.58 1598 |  Western Ky.
1577  Holland Harris            =  -0.05      140  |   -0.54 2054 |   +0.49 1082 |  +10.50  699 |  Clemson
1578  Gabby Reynolds            =  -0.05      298  |   +0.38 1206 |   -0.44 2046 |   +3.24 1215 |  George Washington
1579  N'na Konate               =  -0.05      148  |   -0.05 1576 |   -0.00 1588 |   +3.18 1220 |  George Washington
1580  Celena Grant              =  -0.06      201  |   +0.54 1080 |   -0.60 2194 |   -8.84 2163 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Abby Jegede               =  -0.06      191  |   -1.16 2555 |   +1.10  585 |   -2.47 1668 |  Col. of Charleston
1582  Maria Messling            =  -0.06      188  |   +0.13 1394 |   -0.19 1771 |   -1.82 1617 |  Western Ill.
1583  Paula Lopez               =  -0.06      392  |   +0.15 1379 |   -0.22 1805 |   -0.66 1528 |  Detroit Mercy
1584  Laura Hauge               =  -0.07      175  |   -0.21 1724 |   +0.15 1420 |   +0.96 1398 |  St. Thomas (MN)
1585  Cherish Haywood           =  -0.07      193  |   -0.62 2125 |   +0.55 1015 |   -1.61 1602 |  Radford
1586  Sarah Miller              =  -0.07      167  |   -0.75 2233 |   +0.68  896 |   +2.79 1248 |  UC Irvine
1587  Sarah Taub                =  -0.07       92  |   -0.81 2283 |   +0.74  853 |  -10.10 2241 |  McNeese
1588  Caia Rose                 =  -0.07      184  |   -0.32 1832 |   +0.25 1295 |  +10.95  674 |  Wisconsin
1589  Kaylee Yarbrough          =  -0.08      220  |   -0.33 1841 |   +0.25 1289 |  -10.23 2248 |  Samford
1590  Francesca Schiro          =  -0.08      363  |   +0.13 1399 |   -0.20 1788 |   +0.20 1467 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Anja Ekstrom              =  -0.08      162  |   +1.02  744 |   -1.10 2595 |   -9.12 2184 |  McNeese
1592  Beautiful Waheed          =  -0.08      209  |   -0.77 2249 |   +0.69  893 |   +7.95  849 |  Arkansas
1593  Kiaya Davis               =  -0.08      139  |   +0.62 1013 |   -0.71 2280 |   -7.73 2069 |  Campbell
1594  Hanna Medina Kajevic      =  -0.08      129  |   -1.34 2670 |   +1.25  496 |   +2.48 1272 |  Cleveland St.
1595  Colleena Bryant           =  -0.09      145  |   +1.45  518 |   -1.54 2851 |   -1.65 1606 |  Detroit Mercy
1596  Silvia Gonzalez           =  -0.09      240  |   +0.88  835 |   -0.96 2490 |   +1.62 1346 |  Cleveland St.
1597  Mia Hammonds              =  -0.09      239  |   -0.43 1946 |   +0.34 1211 |   -4.99 1854 |  UTSA
1598  Liz Freihofer             =  -0.09      356  |   -0.42 1933 |   +0.33 1224 |   +0.39 1456 |  Eastern Ky.
1599  Jada Kennedy              =  -0.09      127  |   +1.05  719 |   -1.15 2632 |   +6.29  965 |  Portland
1600  Toni Smith                =  -0.09       95  |   +0.58 1056 |   -0.67 2254 |   -5.94 1925 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Cambree Blackham          =  -0.09      297  |   -0.97 2406 |   +0.88  739 |   -3.69 1753 |  Utah Valley
1602  Kirstine Munk             =  -0.10      195  |   -0.52 2033 |   +0.42 1134 |  -12.51 2391 |  Portland St.
1603  Damara Allen              =  -0.10      199  |   -0.49 1999 |   +0.39 1163 |   -4.27 1802 |  UTSA
1604  Isabel Joao               =  -0.10      251  |   -0.78 2257 |   +0.68  901 |   +0.61 1431 |  UTEP
1605  Gabby Wilke               =  -0.10      170  |   -0.47 1984 |   +0.37 1181 |   -5.60 1896 |  Loyola Chicago
1606  Yirsy Quéliz              =  -0.10      271  |   -0.68 2183 |   +0.58  990 |   -0.77 1535 |  Northeastern
1607  Yahmani McKayle           =  -0.10      311  |   -0.18 1691 |   +0.08 1498 |   -2.83 1690 |  Massachusetts
1608  Layla Gold                =  -0.10      195  |   -0.45 1962 |   +0.35 1205 |   -8.80 2161 |  Oakland
1609  Miya Giles-Jones          =  -0.10      156  |   +0.02 1508 |   -0.12 1697 |  -10.03 2237 |  Florida A&M
1610  Madilyn Dogs              =  -0.11      271  |   -1.13 2515 |   +1.02  638 |   +3.39 1201 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Naia Tanuvasa             =  -0.11      211  |   -0.36 1871 |   +0.25 1286 |   -1.86 1620 |  Utah Valley
1612  Emma Najjuma              =  -0.11      146  |   -0.05 1574 |   -0.06 1636 |   +2.69 1257 |  Santa Clara
1613  Sophia Loden              =  -0.11      223  |   +0.58 1050 |   -0.69 2262 |  -11.68 2338 |  Southern Ind.
1614  Avery Watkins             =  -0.11       87  |   -0.53 2051 |   +0.43 1131 |  +10.18  714 |  Pittsburgh
1615  Caroline Lyles            =  -0.11      219  |   -0.49 2005 |   +0.38 1171 |   -6.28 1956 |  Tarleton St.
1616  Elizabeth Gentry          =  -0.11      259  |   -1.69 2839 |   +1.58  350 |   -2.28 1651 |  Utah Valley
1617  Lexi Carlsen              =  -0.11      214  |   +1.04  730 |   -1.15 2634 |   -5.71 1909 |  Drake
1618  Kamryn Mafua              =  -0.11       87  |   +0.60 1036 |   -0.72 2295 |   +5.49 1019 |  Utah
1619  Quinn Boettinger          =  -0.12      174  |   -0.03 1554 |   -0.09 1670 |   -4.58 1823 |  Navy
1620  Mary Copple               =  -0.12      109  |   -1.30 2658 |   +1.19  540 |   -7.40 2042 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Winner Bartholomew        =  -0.12      199  |   +0.55 1073 |   -0.67 2250 |   +3.21 1216 |  Georgetown
1622  Anna Habra                =  -0.12      289  |   -0.88 2344 |   +0.76  835 |   -9.31 2197 |  Eastern Mich.
1623  Karma Wynn                =  -0.12      181  |   -0.34 1855 |   +0.22 1332 |  -12.19 2374 |  Northwestern St.
1624  Jorah Eppley              =  -0.12      245  |   +0.16 1370 |   -0.29 1889 |  -11.85 2348 |  Stetson
1625  Valencia Fontenelle-Posso =  -0.13      251  |   -0.28 1778 |   +0.15 1412 |  -13.57 2452 |  McNeese
1626  Hope Counts               =  -0.13      185  |   +0.25 1306 |   -0.38 1993 |  -10.84 2287 |  Lipscomb
1627  Jada Williams             =  -0.13      193  |   +0.29 1275 |   -0.42 2037 |   -7.90 2087 |  Milwaukee
1628  Savannah White            =  -0.13      281  |   -0.30 1806 |   +0.17 1396 |  -13.75 2461 |  Penn St.
1629  Aubree Hupp               =  -0.13      244  |   +0.03 1500 |   -0.16 1737 |   -7.66 2064 |  Canisius
1630  Brenna Burk               =  -0.14      251  |   -0.54 2053 |   +0.40 1160 |   -9.45 2204 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Aliya McIver              =  -0.14      269  |   -0.71 2210 |   +0.57  993 |   -3.51 1742 |  Rider
1632  Angel Jones               =  -0.14      279  |   -1.52 2775 |   +1.38  432 |   -2.19 1646 |  Hofstra
1633  Khadee Hession            =  -0.14      231  |   -0.12 1633 |   -0.02 1610 |  +14.04  548 |  Tulane
1634  Nevaeh Scott              =  -0.14      244  |   -0.07 1596 |   -0.07 1647 |   -3.89 1773 |  ULM
1635  Morgan Borgstadt          =  -0.14      228  |   -1.85 2922 |   +1.72  295 |   -6.11 1939 |  UIW
1636  Emma Hart                 =  -0.14      173  |   -0.81 2280 |   +0.67  908 |  -13.83 2467 |  Denver
1637  Peyton Hill               =  -0.14      346  |   +0.74  927 |   -0.88 2430 |  -10.67 2275 |  Eastern Mich.
1638  Carol Silva               =  -0.14      256  |   +0.12 1407 |   -0.26 1858 |   -2.56 1672 |  Bowling Green
1639  Myriam Traore             =  -0.14      238  |   -0.52 2041 |   +0.38 1170 |   -0.23 1502 |  Robert Morris
1640  Angelina Nice             =  -0.14      249  |   -0.90 2354 |   +0.76  839 |   -4.01 1780 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Alena Fusetti             =  -0.15      200  |   -0.23 1735 |   +0.08 1496 |   -2.94 1698 |  Mercyhurst
1642  Katlin Kangur             =  -0.15       93  |   +0.42 1169 |   -0.57 2159 |   +5.60 1010 |  Idaho
1643  Carsyn Swaney             =  -0.15      170  |   -0.17 1683 |   +0.03 1552 |   -3.45 1736 |  Middle Tenn.
1644  Kimora Jenkins            =  -0.15      105  |   +0.16 1372 |   -0.31 1910 |   -2.91 1696 |  Mercer
1645  Shelcie LeBlanc           =  -0.15      139  |   -0.19 1706 |   +0.04 1533 |   +0.06 1481 |  Nicholls
1646  Kayla Washington          =  -0.15      107  |   +0.84  858 |   -0.99 2517 |   -6.98 2009 |  Longwood
1647  Oralye Kiefer             =  -0.15      240  |   -0.08 1601 |   -0.07 1654 |   -6.69 1983 |  Sacred Heart
1648  Dahni Suggs               =  -0.15       89  |   -0.41 1932 |   +0.26 1277 |   -8.65 2147 |  Norfolk St.
1649  Mar'Cyah Willis           =  -0.15       89  |   +0.08 1450 |   -0.23 1818 |  -10.50 2262 |  Sam Houston
1650  Deja Evans                =  -0.16      241  |   +0.13 1392 |   -0.29 1893 |   -5.86 1920 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Felicia Jacobs            =  -0.16      182  |   -1.43 2720 |   +1.26  487 |   -2.41 1665 |  Hofstra
1652  Precious Omoshola         =  -0.17      184  |   -0.01 1537 |   -0.16 1739 |   +2.96 1233 |  Fordham
1653  Nia Chima                 =  -0.17      240  |   -0.76 2243 |   +0.59  978 |   +3.07 1226 |  UMass Lowell
1654  Courtney Smith            =  -0.17      175  |   +0.13 1396 |   -0.30 1903 |   -9.24 2194 |  Morehead St.
1655  Claire Sheppard           =  -0.18      176  |   -0.16 1666 |   -0.02 1608 |   -4.72 1834 |  South Dakota St.
1656  Alexis Eberz              =  -0.18      211  |   +0.84  860 |   -1.02 2535 |   -1.72 1611 |  Villanova
1657  Kobi Barnes               =  -0.18      194  |   +1.07  702 |   -1.26 2696 |   +2.47 1273 |  West Ga.
1658  Karis Finley              =  -0.19      178  |   -0.47 1983 |   +0.29 1261 |   -3.36 1725 |  Drake
1659  Jenna Villa               =  -0.19      321  |   +0.29 1268 |   -0.48 2080 |   +0.05 1483 |  Oregon St.
1660  Makayla Johnson           =  -0.19      248  |   -1.16 2547 |   +0.97  671 |   +1.29 1370 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Myah Hazelton             =  -0.19      145  |   -1.10 2494 |   +0.91  715 |  +11.47  651 |  Rice
1662  Xai Whitfield             =  -0.19      239  |   -0.27 1769 |   +0.08 1497 |   -1.61 1601 |  Middle Tenn.
1663  Maya Thompson             =  -0.19      132  |   +1.79  386 |   -1.98 2986 |   -6.27 1954 |  New Mexico
1664  Samantha Serrano          =  -0.20      145  |   -0.66 2162 |   +0.46 1105 |   -7.81 2077 |  East Texas A&M
1665  Caitlin Frost             =  -0.20      191  |   -0.07 1598 |   -0.12 1701 |   +1.86 1319 |  Stony Brook
1666  Kyraha Parnell            =  -0.20      125  |   +0.17 1364 |   -0.36 1976 |   +7.06  901 |  Furman
1667  Kennedy Hall              =  -0.20       98  |   -0.38 1894 |   +0.18 1384 |   -7.12 2021 |  Hampton
1668  Crislyn Rose              =  -0.20      362  |   +0.88  831 |   -1.08 2583 |   -5.64 1902 |  Arkansas St.
1669  Crystal Hardy             =  -0.20      112  |   -0.98 2409 |   +0.78  819 |   -7.81 2076 |  N.C. A&T
1670  Georgi Buzzetti           =  -0.20      101  |   -0.00 1533 |   -0.20 1780 |   -3.99 1778 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Audrey Shindelar          =  -0.20      222  |   +0.41 1180 |   -0.61 2206 |   -4.85 1845 |  South Dakota St.
1672  Charia Smith              =  -0.21      358  |   +0.92  804 |   -1.13 2624 |   -0.52 1523 |  Bradley
1673  Daria Shishkina           =  -0.21      293  |   -0.32 1823 |   +0.11 1461 |   +0.96 1399 |  UAlbany
1674  Maayan Cohen              =  -0.21      221  |   +0.01 1512 |   -0.22 1807 |   +2.92 1234 |  Middle Tenn.
1675  Katka Sediva              =  -0.21       97  |   -0.41 1924 |   +0.20 1355 |   +8.54  811 |  Purdue
1676  Emma Zuniga               =  -0.21      232  |   +0.89  818 |   -1.10 2601 |  -11.89 2352 |  Portland St.
1677  Anja Djukic               =  -0.21      204  |   -0.50 2017 |   +0.29 1254 |   -2.51 1670 |  Coastal Carolina
1678  Marya Hudgins             =  -0.21      114  |   -0.28 1780 |   +0.07 1512 |  +12.57  595 |  West Virginia
1679  Gianna Angiolet           =  -0.22      221  |   +0.12 1404 |   -0.34 1947 |  -14.33 2485 |  UTRGV
1680  Madyson Elliott           =  -0.22      148  |   -0.07 1592 |   -0.15 1729 |   -7.59 2060 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Eva Wilkerson             =  -0.22      202  |   -1.23 2610 |   +1.01  645 |   -4.55 1821 |  Towson
1682  Norah Clark               =  -0.22      287  |   -0.56 2063 |   +0.33 1221 |  -10.47 2260 |  Wyoming
1683  Klarissa Goode            =  -0.23      135  |   +0.76  920 |   -0.98 2508 |   -3.35 1724 |  Binghamton
1684  Keelie O'Hollaren         =  -0.23      326  |   -0.04 1566 |   -0.18 1759 |   +1.65 1339 |  Air Force
1685  Chloe Oliver              =  -0.23      281  |   +0.53 1093 |   -0.76 2329 |   -0.03 1490 |  Cleveland St.
1686  Elizabeth Johnson         =  -0.23      160  |   -0.76 2245 |   +0.53 1034 |  -13.67 2456 |  CSU Bakersfield
1687  Peyton White              =  -0.23       99  |   -0.69 2189 |   +0.45 1109 |   -5.50 1891 |  Towson
1688  Amaya Redd                =  -0.23      218  |   -1.28 2640 |   +1.04  623 |   -1.47 1583 |  Tennessee Tech
1689  Tamar Bargal              =  -0.24      105  |   -0.33 1839 |   +0.09 1479 |   -5.27 1878 |  San Jose St.
1690  Lanelle Wright            =  -0.24      188  |   -0.05 1572 |   -0.19 1765 |   +1.05 1390 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Kate Schat                =  -0.24      181  |   +0.61 1032 |   -0.85 2403 |   +2.88 1242 |  Santa Clara
1692  Paris Lauro               =  -0.24      131  |   +0.54 1085 |   -0.78 2343 |   +1.22 1375 |  Weber St.
1693  ZaRihanna Rudolph         =  -0.25      184  |   +0.49 1126 |   -0.74 2306 |   -4.80 1840 |  Jacksonville
1694  Tina Njike                =  -0.25      262  |   -0.43 1941 |   +0.18 1378 |   +2.37 1283 |  Penn
1695  Markayla Holland          =  -0.25      307  |   -0.83 2299 |   +0.58  986 |   +0.63 1428 |  Ga. Southern
1696  Emma Deste                =  -0.25      113  |   -0.78 2260 |   +0.53 1036 |  -15.26 2548 |  North Ala.
1697  Alana Rouser              =  -0.25      150  |   -0.01 1543 |   -0.24 1834 |   -3.17 1714 |  Charlotte
1698  Clearia Peterson          =  -0.26      131  |   -1.06 2472 |   +0.81  796 |   +5.25 1042 |  Austin Peay
1699  Tiani Ellison             =  -0.26      141  |   -0.18 1693 |   -0.08 1660 |   -5.49 1890 |  Central Ark.
1700  Averi Aaron               =  -0.26      287  |   -0.02 1547 |   -0.24 1831 |   +6.82  919 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Destini Craig             =  -0.26      279  |   +0.98  761 |   -1.24 2690 |   -3.77 1762 |  IU Indy
1702  Ella Wickstrom            =  -0.26      225  |   +0.05 1471 |   -0.31 1908 |   -6.21 1945 |  Buffalo
1703  Jovana Jevtovic           =  -0.27      119  |   +0.16 1365 |   -0.43 2045 |  +11.09  668 |  California
1704  Rita Nazario              =  -0.27      196  |   -0.00 1532 |   -0.26 1866 |   -5.07 1858 |  CSUN
1705  Jordyn Dyer               =  -0.27      226  |   -0.51 2030 |   +0.25 1298 |   -7.47 2048 |  Pacific
1706  Maya Woodson              =  -0.27      159  |   -0.77 2251 |   +0.50 1065 |   -7.59 2059 |  Hampton
1707  Alaina Dadzie             =  -0.27      106  |   +0.97  772 |   -1.24 2688 |   -0.36 1509 |  Bucknell
1708  Gracie Gallegos           =  -0.27      262  |   -0.57 2081 |   +0.30 1252 |   +3.10 1222 |  UC Irvine
1709  Emily Bratton             =  -0.27      214  |   +0.47 1140 |   -0.74 2314 |   -0.26 1504 |  Marshall
1710  Alayna Kraus              =  -0.28      188  |   -0.06 1585 |   -0.21 1801 |   +0.91 1402 |  San Diego St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Audrey Annee              =  -0.28      108  |   -0.48 1992 |   +0.20 1352 |   +0.69 1421 |  Army West Point
1712  Blayke Brackens           =  -0.28      114  |   -0.46 1976 |   +0.18 1376 |   -7.02 2013 |  East Texas A&M
1713  Princess Moody            =  -0.28      349  |   -1.83 2904 |   +1.55  357 |   -5.05 1856 |  Providence
1714  Kiarra McElrath           =  -0.28      243  |   -1.63 2814 |   +1.34  443 |   -6.66 1981 |  Hampton
1715  Hayden Hearst             =  -0.28      100  |   +0.51 1110 |   -0.79 2356 |  +13.59  559 |  Texas St.
1716  Mia Mancini               =  -0.28      302  |   -0.29 1788 |   +0.01 1576 |   +3.84 1166 |  Bryant
1717  Tatum Boettjer            =  -0.28       97  |   +0.03 1492 |   -0.32 1914 |   -2.15 1643 |  Western Ky.
1718  Jayla McClinton           =  -0.28      174  |   +0.59 1043 |   -0.88 2424 |   -8.27 2119 |  SIUE
1719  Saniya Jackson            =  -0.29      256  |   +1.10  687 |   -1.39 2775 |   -9.48 2207 |  Troy
1720  Janna Vogelaar            =  -0.29      245  |   -0.06 1586 |   -0.23 1814 |   -3.91 1775 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Maiesha Washington        =  -0.29      205  |   -1.21 2589 |   +0.92  706 |   +0.58 1434 |  Missouri St.
1722  Peyton Jones              =  -0.29      231  |   +0.04 1475 |   -0.33 1942 |   +8.17  835 |  Utah
1723  Ava Locklear              =  -0.29      328  |   -1.13 2518 |   +0.84  771 |   +3.78 1170 |  NJIT
1724  Braxcynn Baker            =  -0.29      284  |   -0.77 2247 |   +0.48 1090 |   +3.66 1183 |  Southern Ill.
1725  Jorynn Ross               =  -0.29      137  |   +0.03 1489 |   -0.33 1930 |   +5.06 1057 |  Houston
1726  Olivia Fleming            =  -0.29      271  |   -0.55 2061 |   +0.26 1281 |   -5.70 1908 |  Lehigh
1727  Emilia Coleman            =  -0.29      232  |   -0.63 2131 |   +0.33 1220 |   -7.82 2080 |  La Salle
1728  E'Zaria Adams             =  -0.29      185  |   +1.62  451 |   -1.92 2971 |   -5.03 1855 |  IU Indy
1729  Micah O'Dell              =  -0.29      306  |   -1.44 2729 |   +1.15  565 |   +2.46 1274 |  Mercer
1730  Mia Galbraith             =  -0.29      181  |   +0.01 1518 |   -0.30 1904 |   -9.13 2186 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Leah West                 =  -0.30       92  |   +0.63 1005 |   -0.93 2454 |  -10.47 2259 |  Belmont
1732  Norah Gessert             =  -0.30      183  |   -0.49 2003 |   +0.19 1367 |   +0.10 1479 |  Creighton
1733  Madison Hurta             =  -0.30       87  |   +1.01  745 |   -1.31 2725 |  -10.55 2268 |  Houston Christian
1734  Mallory McQuietor         =  -0.30      239  |   +0.03 1499 |   -0.33 1932 |  -11.16 2306 |  Denver
1735  Eva Bradshaw              =  -0.30       94  |   +0.19 1343 |   -0.49 2093 |   -6.00 1930 |  Stetson
1736  Alexis Hess               =  -0.30      163  |   -0.85 2316 |   +0.55 1019 |   +3.55 1189 |  Sacramento St.
1737  Rita Gomes                =  -0.30      116  |   +0.66  987 |   -0.96 2484 |   -7.56 2057 |  Milwaukee
1738  Kearra Jones              =  -0.30      188  |   -0.25 1754 |   -0.05 1635 |   -1.42 1578 |  Howard
1739  Celaine Ricco             =  -0.30      115  |   -0.82 2288 |   +0.52 1053 |  +11.12  665 |  Syracuse
1740  Morgan Sieper             =  -0.30      292  |   -0.08 1604 |   -0.22 1811 |   -5.80 1912 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Ariana Williams           =  -0.30       95  |   -0.06 1579 |   -0.25 1840 |   -7.96 2092 |  IU Indy
1742  Sophie Nascimento         =  -0.30      272  |   -0.32 1836 |   +0.02 1558 |   -8.45 2133 |  Sacred Heart
1743  Sam Wills                 =  -0.31      110  |   +0.05 1472 |   -0.35 1961 |   -4.68 1831 |  Harvard
1744  Kendal Brueggen           =  -0.31      176  |   -0.29 1785 |   -0.02 1609 |   +1.73 1335 |  Missouri St.
1745  Abbie Boutilier           =  -0.31      211  |   -1.81 2900 |   +1.50  369 |  -15.04 2536 |  Eastern Ill.
1746  Mary Gibbons              =  -0.31      243  |   -0.58 2100 |   +0.27 1267 |   -5.86 1919 |  Navy
1747  Paige Engels              =  -0.31      156  |   -0.19 1710 |   -0.12 1695 |   -6.22 1946 |  Cornell
1748  Rezia Castillo            =  -0.32      232  |   -0.33 1843 |   +0.01 1567 |   -4.52 1819 |  East Texas A&M
1749  Olivia Medford            =  -0.32      203  |   -0.41 1923 |   +0.09 1489 |   -7.03 2014 |  Tarleton St.
1750  Aliyah Duval              =  -0.32      160  |   +0.02 1509 |   -0.34 1946 |  -16.46 2605 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Emani Bennett             =  -0.32      375  |   +1.15  668 |   -1.47 2817 |  -11.30 2317 |  Kansas City
1752  Izzy Adams                =  -0.32      257  |   -0.35 1867 |   +0.03 1546 |   +3.93 1160 |  Bryant
1753  Claudia Xaudaro           =  -0.32       87  |   +0.39 1203 |   -0.71 2286 |   -1.40 1575 |  Monmouth
1754  Rylee Bess                =  -0.33      301  |   -1.40 2704 |   +1.08  596 |   +2.59 1265 |  High Point
1755  Halle Dolliver            =  -0.33      296  |   +0.69  966 |   -1.02 2540 |   -7.32 2037 |  Omaha
1756  Olivia Shaughnessy        =  -0.33      143  |   -1.71 2851 |   +1.38  433 |   -0.58 1525 |  Loyola Maryland
1757  Zuri Ransom               =  -0.33      205  |   -0.94 2375 |   +0.61  965 |   -4.73 1837 |  Western Mich.
1758  Trinity Massenberg        =  -0.33      190  |   -0.00 1530 |   -0.33 1940 |   +0.05 1484 |  George Mason
1759  Emerie Bohanon            =  -0.34       96  |   -0.06 1578 |   -0.28 1885 |   -2.26 1649 |  Central Ark.
1760  Lorena Awou               =  -0.34      116  |   +0.07 1453 |   -0.41 2029 |  +21.73  307 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Anna Bassett              =  -0.34      196  |   -0.66 2164 |   +0.32 1232 |   -1.32 1570 |  UC Davis
1762  Aniyah Ruddock            =  -0.34      194  |   +0.09 1433 |   -0.44 2047 |   -6.97 2005 |  Arkansas St.
1763  Brianna Hill              =  -0.34      153  |   -0.91 2361 |   +0.57  994 |  -22.25 2836 |  Chicago St.
1764  Keyarah Rainey            =  -0.34       88  |   +0.64 1000 |   -0.98 2506 |   -3.68 1751 |  Towson
1765  Aidan Langley             =  -0.35      201  |   -0.27 1774 |   -0.07 1653 |   -1.49 1586 |  Loyola Maryland
1766  Drew Jordon               =  -0.35      144  |   -1.40 2703 |   +1.05  615 |   -7.18 2024 |  New Mexico
1767  Malia Tharpe              =  -0.35      158  |   +0.79  898 |   -1.14 2629 |   -0.43 1517 |  FIU
1768  JaKayla Thompson          =  -0.35      196  |   -1.51 2773 |   +1.16  558 |   -7.30 2036 |  Liberty
1769  Lili Harrison             =  -0.35      117  |   -1.13 2521 |   +0.78  817 |   -3.03 1704 |  Wichita St.
1770  Emory Klatt               =  -0.35      218  |   +0.77  916 |   -1.12 2612 |  -11.49 2332 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Addison Rhodes            =  -0.35      176  |   -0.53 2043 |   +0.18 1385 |   +2.44 1276 |  Fairfield
1772  Audreonia Benson          =  -0.36      180  |   -1.42 2712 |   +1.06  607 |   -7.63 2062 |  Arkansas St.
1773  Katarina Knezevic         =  -0.36      113  |   -0.15 1663 |   -0.21 1791 |   +6.56  943 |  VCU
1774  Maria Sánchez Pitarch     =  -0.36      272  |   -0.38 1895 |   +0.02 1565 |   -8.66 2148 |  Canisius
1775  Grace Carstensen          =  -0.36      122  |   -1.23 2609 |   +0.87  744 |   -8.03 2099 |  Fla. Atlantic
1776  Casey Vyverman            =  -0.36      172  |   -0.88 2340 |   +0.51 1059 |   -3.10 1709 |  Western Mich.
1777  Logan Luebbers Palmer     =  -0.36      167  |   -0.04 1565 |   -0.32 1916 |   -5.07 1857 |  Radford
1778  Briana Rivera             =  -0.37      262  |   -0.57 2086 |   +0.21 1346 |  -10.36 2253 |  Samford
1779  Denver Carlton            =  -0.37      174  |   -0.17 1681 |   -0.20 1779 |   +1.25 1372 |  William & Mary
1780  Alyvia McCorkle           =  -0.37      275  |   +0.41 1179 |   -0.78 2344 |   +4.09 1144 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Doyinsola Modesayor Lijir =  -0.37      219  |   +1.73  413 |   -2.10 3013 |   +3.35 1204 |  DePaul
1782  AISSATOU.KEITA            =  -0.38       87  |   -0.70 2200 |   +0.32 1233 |   +2.62 1263 |  New Mexico St.
1783  Lydia Cajuste             =  -0.38      160  |   -0.15 1658 |   -0.23 1816 |   -7.29 2035 |  SFA
1784  Cristina Osazuwa          =  -0.38      168  |   -0.30 1801 |   -0.09 1669 |   +6.99  906 |  Kansas St.
1785  Rosa Smith                =  -0.38      176  |   -0.87 2338 |   +0.49 1073 |   +0.68 1423 |  UC San Diego
1786  Mikayla Johnson           =  -0.39      127  |   +0.16 1366 |   -0.56 2147 |   +9.14  776 |  UCF
1787  Jaida Mcdonald            =  -0.39      137  |   -1.05 2467 |   +0.66  909 |   -8.27 2118 |  Old Dominion
1788  Aoibhe Gormley            =  -0.39      146  |   +0.09 1439 |   -0.48 2083 |   -4.20 1797 |  Boston U.
1789  Carla Ramirez             =  -0.40      339  |   -1.05 2455 |   +0.65  919 |   -6.83 1997 |  New Haven
1790  Angela Carroll            =  -0.40      196  |   +0.06 1464 |   -0.45 2062 |   -6.66 1980 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Fatima Ibrahim            =  -0.40      137  |   +0.07 1456 |   -0.47 2070 |   +4.79 1081 |  Dayton
1792  Charlotte Tuhy            =  -0.40      118  |   +0.00 1528 |   -0.40 2014 |   -5.57 1895 |  Stanford
1793  Stacy Chovino             =  -0.40      235  |   -0.48 1990 |   +0.07 1501 |   +4.10 1141 |  New Mexico St.
1794  Milagros Morell           =  -0.41      176  |   +0.34 1237 |   -0.75 2316 |   -7.06 2015 |  Oakland
1795  Madison Fitzgibbon        =  -0.41      292  |   +0.38 1205 |   -0.79 2352 |   -5.76 1910 |  Milwaukee
1796  Carolina Williams         =  -0.41      248  |   -0.56 2067 |   +0.15 1411 |   +4.03 1149 |  New Hampshire
1797  Kiara Croskey             =  -0.41      189  |   -1.55 2790 |   +1.14  566 |   +5.73 1002 |  Austin Peay
1798  Maxine Sutisna            =  -0.41      106  |   +0.18 1348 |   -0.59 2185 |   -3.73 1758 |  Cal St. Fullerton
1799  Elizabeth Abiara          =  -0.41      172  |   +0.43 1166 |   -0.84 2394 |   +3.35 1206 |  Sacramento St.
1800  Joi Williams              =  -0.41      316  |   +0.34 1234 |   -0.75 2325 |   -3.15 1712 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Fernanda Ovalle           =  -0.41      309  |   -0.19 1698 |   -0.23 1812 |  -10.61 2274 |  Eastern Mich.
1802  Nina Horvath              =  -0.42      109  |   -0.85 2317 |   +0.44 1125 |   -4.70 1833 |  East Texas A&M
1803  Kirsten Lewis-Williams    =  -0.42      310  |   -0.18 1695 |   -0.24 1829 |   -0.40 1515 |  Eastern Ky.
1804  Bailey Barnhard           =  -0.42      309  |   -0.17 1684 |   -0.24 1837 |   +0.58 1435 |  San Diego St.
1805  Laura Silva               =  -0.42      228  |   -1.20 2583 |   +0.78  815 |   -5.69 1904 |  Winthrop
1806  Kenleigh Woods            =  -0.42      310  |   -0.52 2038 |   +0.10 1469 |   -0.65 1526 |  Eastern Ky.
1807  Tayla Barros              =  -0.42      197  |   -1.03 2438 |   +0.60  968 |   -8.35 2126 |  Troy
1808  D'Asia Thomas-Harris      =  -0.42      221  |   -0.25 1759 |   -0.17 1749 |   +8.78  797 |  Arkansas
1809  Morgan Matthews           =  -0.42      243  |   -0.62 2124 |   +0.19 1362 |   -1.48 1584 |  Northeastern
1810  Yaiza Paredes Diaz        =  -0.43      138  |   -0.56 2071 |   +0.13 1430 |   +4.82 1076 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Destinee Salgado          =  -0.43      119  |   +0.24 1311 |   -0.67 2256 |   -3.39 1731 |  Charlotte
1812  Sanai Tyler               =  -0.43      115  |   -0.67 2178 |   +0.25 1301 |   +0.70 1420 |  Monmouth
1813  Akilah Shelton            =  -0.43      203  |   -1.30 2655 |   +0.87  747 |   -0.29 1506 |  Bethune-Cookman
1814  Aniya Palmer              =  -0.43      127  |   -1.45 2735 |   +1.02  643 |   -9.45 2205 |  Alabama A&M
1815  Sienna Papanastasiou-Thom =  -0.44      258  |   +0.95  782 |   -1.39 2773 |   -0.47 1521 |  Vermont
1816  Maria Serrano             =  -0.44      185  |   -1.19 2576 |   +0.76  838 |  -19.62 2738 |  Evansville
1817  Olivia Vick               =  -0.44      106  |   +1.16  664 |   -1.59 2881 |  -12.05 2362 |  Merrimack
1818  Indya Davis               =  -0.44      247  |   -1.00 2423 |   +0.56 1008 |  -19.33 2721 |  Central Mich.
1819  Vanessa Sepulveda         =  -0.44      149  |   -0.63 2142 |   +0.19 1366 |   -6.97 2004 |  Old Dominion
1820  Kiyoko Proctor            =  -0.44      311  |   -0.80 2275 |   +0.36 1197 |   -7.10 2018 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Amaya Williams            =  -0.44      128  |   +0.28 1277 |   -0.73 2301 |   +0.03 1485 |  UT Arlington
1822  Kodee Williams-Sefo       =  -0.44      148  |   -0.56 2074 |   +0.12 1445 |   +2.12 1306 |  Xavier
1823  Jessie Joaquim            =  -0.45      251  |   -1.06 2470 |   +0.61  959 |   -9.60 2212 |  Akron
1824  Tianna Knighton           =  -0.45      108  |   +0.34 1235 |   -0.80 2357 |  -24.12 2895 |  Northern Ariz.
1825  Julia Karpell             =  -0.45      147  |   +0.08 1448 |   -0.54 2129 |   -4.86 1846 |  Rider
1826  Kaleigh Thompson          =  -0.45      167  |   +0.24 1314 |   -0.70 2271 |   +7.49  875 |  Louisiana Tech
1827  Claudia Fiel              =  -0.46      252  |   -0.82 2293 |   +0.37 1189 |   +1.39 1357 |  Iona
1828  Caylee Simpson            =  -0.46      139  |   -1.07 2481 |   +0.61  952 |  -13.51 2451 |  Alabama St.
1829  Viktoria Ranisavljevic    =  -0.46      210  |   -0.32 1831 |   -0.14 1714 |   -4.49 1815 |  UAB
1830  Abigail Holtman           =  -0.46      281  |   -0.50 2009 |   +0.03 1545 |   +1.92 1318 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Anika Hyland              =  -0.46      128  |   -0.63 2139 |   +0.17 1395 |   -9.84 2223 |  SFA
1832  Addison Godby             =  -0.47      211  |   -1.45 2733 |   +0.98  664 |  -12.45 2387 |  Stetson
1833  Hildur Gunnsteinsdóttir   =  -0.47      230  |   -0.30 1805 |   -0.17 1748 |   -5.32 1881 |  Boston U.
1834  Maeve McErlane            =  -0.47       97  |   -0.44 1949 |   -0.04 1621 |   +6.17  975 |  Colorado
1835  Denver Anderson           =  -0.48      223  |   -1.23 2606 |   +0.75  844 |   -3.58 1746 |  Southern Utah
1836  Shakirah Edwards          =  -0.48      261  |   -1.19 2572 |   +0.71  869 |   -8.04 2100 |  Troy
1837  Chloe Escanillas          =  -0.48      189  |   +0.20 1341 |   -0.68 2259 |   -4.68 1832 |  Marist
1838  Amy Kurkowski             =  -0.48      235  |   -0.73 2224 |   +0.25 1285 |   -6.95 2003 |  North Ala.
1839  Ofek Talker               =  -0.48      129  |   +0.18 1350 |   -0.66 2246 |   +5.64 1006 |  DePaul
1840  Maya Chocano              =  -0.48      145  |   -0.67 2173 |   +0.19 1374 |   -6.98 2007 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Helena Danielewicz        =  -0.49      198  |   +0.09 1436 |   -0.58 2176 |   +2.91 1236 |  Wake Forest
1842  Olivia Stephens           =  -0.49      118  |   -0.15 1662 |   -0.34 1944 |   -3.78 1764 |  Utah Valley
1843  Da’Nae Jefferson          =  -0.49       93  |   -0.39 1904 |   -0.10 1680 |   -9.07 2180 |  Northern Colo.
1844  Maria Mejia               =  -0.49      101  |   -0.51 2021 |   +0.02 1564 |  -12.95 2416 |  UC Riverside
1845  Alex Pirog                =  -0.49      158  |   -0.48 1987 |   -0.02 1607 |  -10.54 2267 |  Northern Colo.
1846  Camri Hobbs               =  -0.49      160  |   +0.40 1183 |   -0.90 2436 |   +5.43 1023 |  Western Caro.
1847  Laila Abdurraqib          =  -0.50      190  |   +0.48 1135 |   -0.98 2500 |   -7.66 2065 |  New Mexico
1848  Mya Nicholson             =  -0.50      198  |   -0.99 2415 |   +0.49 1069 |  -15.57 2562 |  UNI
1849  Rosalie Esser             =  -0.50      115  |   -0.53 2045 |   +0.03 1551 |   +0.50 1446 |  San Diego
1850  Allyson Ferguson          =  -0.51      148  |   -1.16 2550 |   +0.66  915 |   -7.95 2090 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Charish Thompson          =  -0.51      190  |   -0.57 2076 |   +0.06 1518 |   -3.40 1732 |  Charlotte
1852  Hannah Griffin            =  -0.51      280  |   +0.82  878 |   -1.32 2737 |   -6.71 1986 |  Holy Cross
1853  Vivian Onugha             =  -0.51      175  |   -0.63 2133 |   +0.12 1444 |   -7.11 2019 |  Fla. Atlantic
1854  Jacei Denley              =  -0.51      227  |   -0.66 2166 |   +0.15 1406 |   -7.88 2086 |  Lamar University
1855  Asa Wolfram               =  -0.51      147  |   -0.37 1888 |   -0.14 1715 |   +1.48 1352 |  Idaho St.
1856  Amiyah Ferguson           =  -0.51      164  |   -1.83 2908 |   +1.32  453 |   +3.89 1163 |  Bethune-Cookman
1857  Karsen Marshall           =  -0.52      205  |   -0.94 2374 |   +0.42 1136 |   -0.02 1489 |  Indiana St.
1858  Mylea Monahan             =  -0.52      307  |   -1.20 2585 |   +0.69  892 |   -5.47 1889 |  Drake
1859  Elyse MacDonough          =  -0.52      268  |   -0.84 2302 |   +0.32 1234 |   +1.12 1382 |  St. Bonaventure
1860  Chanel Ndi                =  -0.52      107  |   -0.19 1700 |   -0.33 1937 |   -7.98 2094 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Elyse Mitchell            =  -0.52      168  |   -0.71 2211 |   +0.19 1372 |  -14.59 2503 |  CSU Bakersfield
1862  Tyja Beans                =  -0.52      125  |   +0.32 1248 |   -0.85 2404 |   -7.74 2071 |  Col. of Charleston
1863  Savannah McGowan          =  -0.53      106  |   -0.29 1798 |   -0.23 1822 |   -4.37 1806 |  St. Thomas (MN)
1864  Maya Layton               =  -0.53      209  |   -1.70 2847 |   +1.17  550 |  -19.33 2722 |  Northern Ky.
1865  Jada Graves               =  -0.53      141  |   -1.31 2659 |   +0.78  820 |  -11.44 2327 |  Lamar University
1866  Zeynep Ozel               =  -0.53      290  |   -0.45 1957 |   -0.08 1664 |   +1.69 1336 |  Dartmouth
1867  Nalyce Dudley             =  -0.54      269  |   -1.38 2692 |   +0.84  768 |   -9.13 2185 |  Sacred Heart
1868  Linda Amaning             =  -0.54      144  |   -0.56 2072 |   +0.02 1554 |   -6.11 1940 |  Central Ark.
1869  Emilie Brzoňová           =  -0.54      126  |   -0.29 1791 |   -0.25 1843 |   -1.53 1592 |  Virginia
1870  Erin Sellers              =  -0.54      145  |   -0.16 1665 |   -0.39 2004 |   -4.82 1842 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Karsyn Norman             =  -0.55      334  |   +0.62 1020 |   -1.16 2646 |   -8.77 2157 |  Ball St.
1872  Dagny Slomack             =  -0.55      167  |   +0.01 1511 |   -0.56 2151 |   +6.81  921 |  UMBC
1873  Elizabeth Archer          =  -0.55      163  |   +0.54 1084 |   -1.09 2587 |   -9.87 2226 |  American
1874  Kendall Barnes            =  -0.55      129  |   -0.37 1883 |   -0.18 1756 |   -6.51 1970 |  Milwaukee
1875  Elle Blatchford           =  -0.55      187  |   +0.34 1239 |   -0.89 2432 |   -3.95 1777 |  North Florida
1876  Josie Agnew               =  -0.55      294  |   -1.11 2504 |   +0.56 1004 |   +0.88 1405 |  California Baptist
1877  Sarah Deng                =  -0.55      224  |   -1.02 2432 |   +0.46 1103 |   +1.01 1392 |  LMU (CA)
1878  Colleen Phiri             =  -0.55      253  |   -0.75 2232 |   +0.20 1359 |   -6.44 1968 |  Holy Cross
1879  Sydney Mobley             =  -0.55      174  |   -0.19 1702 |   -0.36 1977 |  +14.13  547 |  Ohio St.
1880  Eunicia Salgado           =  -0.55      323  |   +0.04 1486 |   -0.59 2186 |   +1.76 1333 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Jada Leonard              =  -0.56      165  |   -0.57 2082 |   +0.01 1566 |   -5.81 1913 |  Youngstown St.
1882  Isabella Miljkovic        =  -0.56       94  |   -0.46 1971 |   -0.10 1678 |   -6.23 1949 |  Western Mich.
1883  Mya Wardle                =  -0.56      420  |   -1.22 2601 |   +0.66  914 |   -2.29 1652 |  Bradley
1884  Jadeah Marshall           =  -0.57      115  |   -0.37 1878 |   -0.21 1790 |   -7.52 2054 |  Buffalo
1885  Ada Anamekwe              =  -0.57      233  |   -0.78 2262 |   +0.21 1342 |   +0.54 1440 |  Mercer
1886  Alexandra Eldredge        =  -0.57      148  |   -1.76 2872 |   +1.18  542 |   +0.37 1457 |  Dartmouth
1887  Kinley Paterson           =  -0.58      146  |   +0.02 1503 |   -0.61 2200 |   -1.59 1600 |  USC Upstate
1888  Nuria Mucongo             =  -0.58       96  |   -0.96 2388 |   +0.37 1179 |  -11.69 2339 |  ULM
1889  Kaiya Rain Tucker         =  -0.58      325  |   -0.71 2205 |   +0.12 1439 |   +1.31 1367 |  Siena
1890  Caitlyn Jones             =  -0.58      434  |   +0.58 1051 |   -1.16 2645 |   +6.62  936 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Bolanle Yussuf            =  -0.58      108  |   -0.84 2309 |   +0.26 1278 |  +11.15  663 |  BYU
1892  Joniyah Bland-Fitzpatrick =  -0.58      242  |   -0.00 1534 |   -0.58 2173 |   -4.50 1816 |  Bowling Green
1893  Preslee Hartsock          =  -0.59      273  |   +0.26 1297 |   -0.85 2405 |  -13.30 2440 |  Oral Roberts
1894  Maddie Rice               =  -0.59      252  |   +0.38 1209 |   -0.96 2489 |   +3.44 1198 |  UMass Lowell
1895  Yves Cox                  =  -0.59      145  |   -0.09 1611 |   -0.50 2096 |   -9.17 2190 |  N.C. A&T
1896  Aina Grane Torres         =  -0.59      195  |   -1.11 2498 |   +0.52 1057 |   -6.59 1971 |  Boston U.
1897  Britiya Curtis            =  -0.59      296  |   -0.64 2148 |   +0.05 1523 |   -2.77 1683 |  Nicholls
1898  Janie Bachmann            =  -0.59      247  |   -0.71 2207 |   +0.11 1452 |   -7.34 2039 |  Holy Cross
1899  Madison Ruff              =  -0.59      212  |   -0.87 2336 |   +0.28 1263 |   -6.60 1972 |  Winthrop
1900  Tessa Towers              =  -0.60      251  |   +0.51 1114 |   -1.11 2603 |   -7.12 2020 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Gabby Scott               =  -0.60      101  |   +0.77  910 |   -1.37 2759 |   +1.10 1388 |  UMBC
1902  SAMIAH.PUCKETT            =  -0.60      100  |   -0.39 1909 |   -0.21 1797 |  -10.68 2277 |  South Carolina St.
1903  Myka Perry                =  -0.61      236  |   -0.41 1928 |   -0.20 1776 |   -8.75 2155 |  SFA
1904  Erin Rodgers              =  -0.61      178  |   -0.57 2079 |   -0.04 1622 |   -6.39 1962 |  Fla. Atlantic
1905  Nora Arozena              =  -0.61       94  |   -0.92 2367 |   +0.32 1236 |   -1.64 1604 |  Boston College
1906  Jaidyn Elam               =  -0.61       91  |   -1.04 2449 |   +0.43 1128 |   -8.98 2175 |  Arkansas St.
1907  Justine Mouyokolo         =  -0.61      102  |   +0.20 1335 |   -0.81 2376 |   +3.25 1212 |  New Mexico St.
1908  Tkiyah Nelson             =  -0.61      301  |   +0.23 1323 |   -0.84 2396 |   +4.17 1134 |  Southern Ill.
1909  Mia Gestosani             =  -0.61      337  |   -1.35 2678 |   +0.74  852 |   +3.61 1186 |  NJIT
1910  Evelyn Martyn             =  -0.61      106  |   +0.34 1238 |   -0.95 2479 |   -4.09 1787 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Arynn Finley              =  -0.61      188  |   -1.77 2877 |   +1.16  559 |   -1.92 1626 |  Arizona
1912  Tyler Edwards             =  -0.62      172  |   -0.35 1865 |   -0.26 1865 |   -2.44 1666 |  Loyola Maryland
1913  Kennedy Herrig            =  -0.62      117  |   +0.03 1493 |   -0.65 2236 |   -7.54 2056 |  Western Ill.
1914  Amy Jakpa                 =  -0.62      140  |   -1.03 2439 |   +0.41 1150 |   -8.27 2116 |  UNC Greensboro
1915  Channing Williams         =  -0.62      192  |   -0.95 2383 |   +0.33 1225 |  -18.18 2672 |  Delaware St.
1916  Kamryn Kitchen            =  -0.62      247  |   +0.49 1127 |   -1.11 2607 |   -1.81 1616 |  Coastal Carolina
1917  Cora Olsen                =  -0.63      167  |   -1.15 2541 |   +0.52 1040 |   -7.50 2052 |  Omaha
1918  Sophie Lentfer            =  -0.63      214  |   -1.09 2490 |   +0.47 1100 |   -2.37 1661 |  UC Davis
1919  MADDIE.LEACH              =  -0.63      171  |   -0.06 1583 |   -0.57 2160 |   +6.18  974 |  James Madison
1920  Kyaija Stewart            =  -0.63      113  |   -0.57 2077 |   -0.06 1641 |  -14.27 2480 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Terryauna Griffin         =  -0.63       92  |   -0.63 2143 |   +0.00 1581 |   -4.81 1841 |  UAB
1922  London Harvey             =  -0.63      163  |   -1.46 2744 |   +0.83  779 |   -6.98 2008 |  Longwood
1923  Trinity Jones             =  -0.63      125  |   +0.34 1236 |   -0.97 2498 |   +0.13 1475 |  Cornell
1924  Mia Gaines                =  -0.63      116  |   -0.65 2151 |   +0.02 1561 |   -0.11 1495 |  Southern Ill.
1925  Alanna Tatum              =  -0.63      127  |   -1.11 2500 |   +0.48 1091 |   -4.88 1847 |  ETSU
1926  Arly Zapata               =  -0.63      141  |   -0.37 1889 |   -0.26 1861 |  -18.11 2670 |  Coppin St.
1927  Katie Fox                 =  -0.64      138  |   -0.83 2295 |   +0.19 1369 |   -8.79 2159 |  SFA
1928  Stephany Goncalves        =  -0.64      196  |   -0.59 2103 |   -0.05 1630 |   -7.54 2055 |  Tarleton St.
1929  Mackenzie Blackford       =  -0.64      260  |   -0.45 1954 |   -0.19 1773 |   -1.53 1591 |  Robert Morris
1930  Malaya Jones              =  -0.64      339  |   -1.19 2575 |   +0.55 1016 |   -2.33 1656 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Olivia Moore              =  -0.64      194  |   +0.29 1269 |   -0.93 2460 |  -18.98 2706 |  Northern Ariz.
1932  Aniya Hubbard             =  -0.64      300  |   -0.16 1676 |   -0.47 2074 |   -8.39 2129 |  Troy
1933  Keke Butler               =  -0.64      184  |   -0.80 2273 |   +0.16 1402 |   -7.29 2034 |  Fla. Atlantic
1934  Mia Moore                 =  -0.64      158  |   -2.16 3013 |   +1.52  365 |   -9.86 2225 |  Queens (NC)
1935  Meghan Murray             =  -0.64      214  |   +0.79  899 |   -1.43 2788 |   +0.40 1455 |  Robert Morris
1936  Malvina Haziri            =  -0.64      171  |   -0.30 1803 |   -0.35 1957 |   -8.07 2105 |  Washington St.
1937  T'yana Todd               =  -0.64      278  |   +0.26 1298 |   -0.90 2442 |   +1.62 1345 |  Grand Canyon
1938  Lea Vukic                 =  -0.65      232  |   -1.39 2696 |   +0.74  855 |   +2.81 1245 |  Yale
1939  Justus Fitzgerald         =  -0.65      111  |   -0.78 2256 |   +0.12 1438 |   -7.82 2079 |  Hampton
1940  Maia Rhay                 =  -0.65      122  |   -0.49 2008 |   -0.16 1738 |   -8.17 2111 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Amelia Hobson             =  -0.66      242  |   +0.89  824 |   -1.54 2857 |   -5.44 1887 |  FGCU
1942  Avery Cooper              =  -0.66       91  |   -0.11 1627 |   -0.55 2139 |   -4.08 1785 |  Creighton
1943  Rachel Kaus               =  -0.66      264  |   -0.18 1690 |   -0.48 2086 |   -5.57 1894 |  Cornell
1944  Grace Koepke              =  -0.66      149  |   -0.99 2417 |   +0.33 1222 |  -11.57 2334 |  American
1945  Ineivi Plata              =  -0.66      209  |   -0.45 1958 |   -0.21 1800 |  -17.71 2655 |  Saint Peter's
1946  Alisha Murray             =  -0.66      156  |   -1.13 2519 |   +0.47 1094 |  -13.41 2444 |  Alabama A&M
1947  Aisha Dabo                =  -0.66      144  |   -0.51 2027 |   -0.15 1730 |   -3.34 1722 |  Drexel
1948  Grace Foster              =  -0.66      232  |   -0.24 1747 |   -0.42 2042 |   -0.34 1507 |  Boise St.
1949  Stephie Salumu            =  -0.66      216  |   -1.29 2647 |   +0.62  941 |  -16.32 2600 |  Northwestern St.
1950  Nuria Ausaverri           =  -0.66      107  |   +0.09 1446 |   -0.75 2319 |   +1.94 1317 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Avery Gordon              =  -0.67      179  |   -0.29 1786 |   -0.38 1990 |   +5.16 1049 |  Purdue
1952  Johlana Tatum             =  -0.67      153  |   -1.27 2634 |   +0.60  970 |  -16.09 2592 |  Grambling
1953  Alanna Neale              =  -0.67      291  |   +0.03 1502 |   -0.70 2272 |   -2.38 1663 |  Seattle U
1954  Ella Kreuzer              =  -0.67      210  |   +0.06 1462 |   -0.73 2302 |   -3.78 1763 |  Bucknell
1955  Kayden Clark              =  -0.68      188  |   +0.23 1327 |   -0.90 2440 |  -12.40 2381 |  Le Moyne
1956  Promise Njoku             =  -0.68      103  |   -1.84 2913 |   +1.17  552 |   +2.71 1255 |  UNCW
1957  Cha Gardner               =  -0.68      152  |   -0.79 2269 |   +0.11 1453 |   -9.85 2224 |  SFA
1958  Alex Newson               =  -0.68      249  |   -0.08 1603 |   -0.60 2193 |   +4.38 1110 |  Rhode Island
1959  Madison Ohm               =  -0.68      310  |   +0.03 1496 |   -0.71 2283 |   -5.37 1883 |  Marist
1960  Meghan Gentile            =  -0.68      232  |   +0.45 1152 |   -1.13 2622 |   +1.43 1355 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Jelena Savic              =  -0.68      213  |   -0.93 2369 |   +0.24 1308 |   +3.08 1225 |  Sacramento St.
1962  Jasmine Jordan            =  -0.69       89  |   -0.11 1624 |   -0.58 2169 |  -12.08 2365 |  Arkansas St.
1963  Sophi Hutchison           =  -0.69      115  |   -1.06 2468 |   +0.37 1187 |   -8.59 2143 |  La Salle
1964  Drew Alexander            =  -0.69       91  |   -0.39 1912 |   -0.29 1898 |  -15.81 2572 |  N.C. A&T
1965  Shaine Parker             =  -0.69      151  |   -1.55 2787 |   +0.86  755 |  -22.79 2851 |  Southeastern La.
1966  Isa Grant                 =  -0.70      113  |   +0.62 1012 |   -1.32 2734 |   -8.51 2138 |  Navy
1967  Aaryn Battle              =  -0.70      214  |   -1.49 2764 |   +0.79  810 |   -9.07 2179 |  Hampton
1968  McKenna Johnson           =  -0.70      102  |   -1.04 2450 |   +0.34 1212 |   -6.61 1975 |  North Dakota St.
1969  Grace O'Gara              =  -0.70      309  |   +0.45 1147 |   -1.16 2639 |   +2.16 1300 |  West Ga.
1970  Christa Ramos             =  -0.70       89  |   -0.35 1866 |   -0.35 1958 |  -14.40 2491 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Alexis Riggs              =  -0.71      138  |   -0.64 2144 |   -0.07 1646 |   -3.12 1710 |  VCU
1972  Lianna Baxter             =  -0.71      164  |   -1.07 2476 |   +0.35 1198 |   -4.02 1781 |  Oakland
1973  Aurelie Vanderstraeten    =  -0.71      177  |   -0.81 2284 |   +0.10 1472 |   -7.82 2081 |  Bowling Green
1974  Michaela Hodge            =  -0.72       96  |   -0.26 1765 |   -0.45 2060 |   -6.27 1953 |  Hofstra
1975  Anaya Harris              =  -0.72      153  |   -0.06 1582 |   -0.66 2241 |   -4.98 1853 |  Marshall
1976  Breah Franks              =  -0.72       97  |   -0.96 2396 |   +0.24 1304 |  -11.98 2358 |  Queens (NC)
1977  Jarahle Daniels           =  -0.72      221  |   -1.27 2635 |   +0.56 1013 |   +2.09 1308 |  Bethune-Cookman
1978  Liv Yergensen             =  -0.72      154  |   -1.48 2752 |   +0.75  841 |   -7.87 2084 |  Pacific
1979  Skyla Tuthill             =  -0.72      273  |   -0.15 1659 |   -0.57 2162 |   -6.83 1996 |  Fla. Atlantic
1980  Jocelyn Tate              =  -0.72      200  |   -0.80 2274 |   +0.07 1500 |  -28.60 3010 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Mearah Whitehead          =  -0.73      311  |   +0.32 1254 |   -1.04 2553 |  -11.32 2320 |  Wofford
1982  Alexica Murphy            =  -0.73      201  |   +0.42 1167 |   -1.15 2638 |   -9.61 2213 |  South Carolina St.
1983  Leah Crosby               =  -0.73      326  |   -0.80 2272 |   +0.06 1513 |  -11.41 2325 |  FDU
1984  Torri James               =  -0.73      204  |   +0.57 1060 |   -1.30 2723 |   -2.35 1659 |  Western Ky.
1985  Cam Ward                  =  -0.73      170  |   +0.61 1031 |   -1.34 2745 |  -10.03 2236 |  Jacksonville St.
1986  Zaniah Zellous            =  -0.74      116  |   -0.36 1875 |   -0.37 1988 |   -5.92 1923 |  East Carolina
1987  Erica Finney              =  -0.74      188  |   +0.93  800 |   -1.66 2903 |   +0.03 1486 |  LMU (CA)
1988  Enjulina Gonzalez         =  -0.74      322  |   +0.54 1086 |   -1.27 2708 |  -15.88 2576 |  Penn St.
1989  Joi Johnson               =  -0.74      112  |   -0.36 1869 |   -0.38 1992 |  -13.61 2454 |  Jackson St.
1990  Janyah Bohanon            =  -0.74      334  |   +0.39 1199 |   -1.13 2625 |  -15.54 2561 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sofia Vitucci             =  -0.74      278  |   +1.23  627 |   -1.97 2984 |   -8.74 2153 |  Canisius
1992  Kimora Hughes             =  -0.74      198  |   -1.72 2853 |   +0.97  670 |   -8.00 2096 |  Troy
1993  Olivia Tredrea            =  -0.74      132  |   -0.30 1804 |   -0.45 2056 |   -6.81 1993 |  North Ala.
1994  Aubrey Cook               =  -0.75       92  |   -1.16 2554 |   +0.42 1138 |  -14.42 2494 |  Utah Tech
1995  Nora Ezike                =  -0.75      296  |   -0.19 1707 |   -0.55 2146 |   -6.94 2001 |  Stanford
1996  Shanaii Gamble            =  -0.75      274  |   -0.75 2231 |   -0.00 1592 |  -18.51 2684 |  Coppin St.
1997  Lucia Moreno              =  -0.75       96  |   -0.88 2339 |   +0.13 1437 |  -15.89 2578 |  UC Riverside
1998  Sira Diarra               =  -0.75       92  |   -0.97 2401 |   +0.22 1333 |   -2.82 1688 |  Robert Morris
1999  Cristina Sánchez Cerqueir =  -0.76      224  |   -1.52 2781 |   +0.77  830 |  -11.20 2310 |  San Jose St.
2000  Kadidia Toure             =  -0.76       93  |   +0.46 1146 |   -1.21 2675 |   +2.13 1304 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Kimora Smith              =  -0.76      110  |   -0.84 2310 |   +0.09 1488 |  -11.71 2342 |  South Carolina St.
2002  Chloe Parker              =  -0.76      127  |   -0.34 1850 |   -0.42 2041 |   -1.03 1553 |  Air Force
2003  Tegan Young               =  -0.76      140  |   -0.46 1975 |   -0.30 1901 |   -5.20 1865 |  UC Davis
2004  Maria Anais Rodriguez     =  -0.76      197  |   -0.71 2209 |   -0.05 1633 |   -0.39 1513 |  Xavier
2005  Sophia Dignadice          =  -0.76       91  |   +0.39 1201 |   -1.15 2636 |  -12.28 2378 |  CSUN
2006  LaReesha Cawthorn         =  -0.76      222  |   +0.07 1458 |   -0.83 2385 |   -8.49 2136 |  Tennessee Tech
2007  Cheyanne Kemp             =  -0.76      139  |   -0.43 1944 |   -0.33 1934 |   -5.15 1861 |  Central Ark.
2008  Camille Wiley             =  -0.77      118  |   -1.08 2483 |   +0.31 1239 |  -24.19 2897 |  LIU
2009  Justine Henry             =  -0.77      343  |   +0.61 1025 |   -1.38 2762 |   -5.79 1911 |  Marist
2010  Amber Scalia              =  -0.77      203  |   -0.86 2322 |   +0.09 1486 |   +7.43  883 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Giselle Grant             =  -0.77      156  |   -1.59 2804 |   +0.82  786 |   -4.67 1829 |  Iona
2012  Danielle Bennett          =  -0.77      127  |   -0.52 2032 |   -0.25 1851 |   -4.21 1798 |  Nicholls
2013  A'Maya Holton             =  -0.77      199  |   -0.52 2036 |   -0.25 1849 |   -9.75 2220 |  UIW
2014  Nicole Melious            =  -0.77      382  |   +0.93  798 |   -1.71 2916 |   +2.02 1313 |  Siena
2015  Jade Crook                =  -0.78      194  |   -0.42 1935 |   -0.35 1964 |   +6.80  923 |  Colorado
2016  Catherine Gilwee          =  -0.78      315  |   +1.35  568 |   -2.13 3019 |   -1.02 1551 |  Vermont
2017  Gabriella Morales         =  -0.78      114  |   -0.51 2020 |   -0.27 1874 |  -10.81 2285 |  Jacksonville St.
2018  Amelia Raidaveta          =  -0.78       91  |   -0.24 1746 |   -0.54 2131 |   -8.76 2156 |  Nevada
2019  Eva DeChent               =  -0.78      300  |   -0.46 1977 |   -0.32 1915 |   +0.11 1478 |  San Diego St.
2020  Dylan Philip              =  -0.78      127  |   -0.66 2163 |   -0.13 1702 |   -8.27 2117 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Zaviyana Madison          =  -0.78      174  |   -0.95 2385 |   +0.17 1394 |   -8.80 2160 |  UIW
2022  Taylor Derkack            =  -0.79      128  |   +0.14 1387 |   -0.93 2459 |   -6.51 1969 |  Massachusetts
2023  Tyana Walker              =  -0.79      273  |   -0.46 1972 |   -0.33 1938 |   +1.17 1380 |  Elon
2024  Zoey Rixter               =  -0.79      165  |   -1.28 2639 |   +0.48 1085 |  -10.31 2251 |  Hampton
2025  Diamond Hunter            =  -0.79      114  |   -1.35 2676 |   +0.56 1010 |  -31.58 3057 |  Southern U.
2026  Marley Long               =  -0.79      134  |   -0.28 1781 |   -0.51 2108 |   -3.02 1702 |  William & Mary
2027  Lucia Navarro             =  -0.79      124  |   -0.89 2347 |   +0.09 1478 |  -12.03 2361 |  Tarleton St.
2028  Brooklyn Fely             =  -0.80      270  |   -0.26 1761 |   -0.54 2132 |   -3.89 1771 |  Southern Utah
2029  Isabella Ragone           =  -0.80      106  |   -0.06 1588 |   -0.73 2305 |  +15.16  504 |  Notre Dame
2030  Mirembe Twehamye Montanan =  -0.80      257  |   +0.53 1087 |   -1.33 2742 |  -15.08 2539 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Arionna Patterson         =  -0.80      170  |   -0.18 1692 |   -0.62 2217 |   -5.99 1929 |  Louisiana
2032  Jayla Williams            =  -0.80      132  |   -1.50 2768 |   +0.69  884 |   -4.83 1844 |  Creighton
2033  Katelyn Field             =  -0.80      103  |   -0.40 1914 |   -0.40 2020 |   -1.12 1562 |  Oregon St.
2034  Taylor Smith              =  -0.81      303  |   -0.04 1561 |   -0.77 2339 |   -0.70 1530 |  Gonzaga
2035  Karris Allen              =  -0.81      318  |   +0.28 1282 |   -1.09 2588 |  -14.77 2515 |  Southeast Mo. St.
2036  Millie Perry              =  -0.81      139  |   +0.01 1519 |   -0.82 2379 |   -6.41 1965 |  Rider
2037  Jada Cook                 =  -0.81      170  |   +0.18 1355 |   -0.99 2512 |   -2.89 1694 |  Stony Brook
2038  Skylar Durley             =  -0.81      219  |   -0.49 2006 |   -0.32 1919 |  -15.95 2580 |  Penn St.
2039  Angelina Pelayo           =  -0.81      148  |   -0.46 1974 |   -0.35 1959 |  -14.52 2499 |  Wofford
2040  Ari Mason                 =  -0.81      141  |   -0.27 1770 |   -0.55 2136 |  -17.51 2648 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Sophia Pearl              =  -0.82      329  |   +0.35 1231 |   -1.16 2642 |   +6.81  920 |  Furman
2042  Lexi Blue                 =  -0.82      249  |   -0.05 1569 |   -0.77 2340 |   +0.48 1447 |  Northwestern
2043  Takeira Ramey             =  -0.82      143  |   -1.21 2586 |   +0.38 1166 |   -5.81 1914 |  Loyola Maryland
2044  Ava Marr                  =  -0.82      240  |   -0.18 1694 |   -0.64 2232 |   +8.26  827 |  Fresno St.
2045  Emerald Parker            =  -0.82      237  |   -0.77 2250 |   -0.06 1638 |   +5.77 1000 |  Texas A&M
2046  Shyla Montgomery          =  -0.83      332  |   -1.23 2605 |   +0.40 1157 |   +0.41 1454 |  UAlbany
2047  Jasmine Mckay             =  -0.83      248  |   -0.95 2387 |   +0.13 1434 |   -9.97 2232 |  New Haven
2048  Aiyanna Culver            =  -0.83      114  |   +0.05 1474 |   -0.87 2420 |   -8.36 2127 |  ULM
2049  Laura Molnárová           =  -0.84      119  |   +0.13 1395 |   -0.96 2491 |  -18.94 2704 |  LIU
2050  Amiyah Donaldson          =  -0.84      114  |   -1.49 2761 |   +0.65  923 |   -8.88 2165 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Aysia Hinton              =  -0.84      219  |   -0.68 2184 |   -0.16 1733 |  -24.25 2898 |  N.C. Central
2052  Zamyra Goode              =  -0.84       96  |   -0.32 1826 |   -0.52 2116 |   -8.08 2106 |  North Ala.
2053  Destiny Robinson          =  -0.84      158  |   -0.46 1970 |   -0.38 1996 |   -4.21 1799 |  Toledo
2054  Otaifo Esenabhalu         =  -0.85      184  |   -0.87 2329 |   +0.02 1563 |   +1.60 1348 |  North Texas
2055  Kali Barrett              =  -0.85       94  |   -1.25 2621 |   +0.40 1158 |   -1.04 1557 |  Cincinnati
2056  Maraja Pass               =  -0.86      167  |   -0.19 1708 |   -0.66 2244 |  -11.87 2350 |  N.C. A&T
2057  MELONEY.THAMES            =  -0.86      226  |   -0.04 1563 |   -0.82 2377 |   +4.11 1140 |  Southern Miss.
2058  Dani Guedet               =  -0.86      259  |   -0.16 1673 |   -0.70 2275 |  -10.04 2238 |  Valparaiso
2059  Nika Lokica               =  -0.86      331  |   +0.62 1018 |   -1.48 2823 |   -2.40 1664 |  Purdue Fort Wayne
2060  Reagan Sipla              =  -0.86      292  |   -0.45 1961 |   -0.41 2034 |   -6.18 1944 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Clara Koulibaly           =  -0.86      139  |   -0.63 2132 |   -0.24 1830 |   -3.49 1741 |  Wichita St.
2062  Angel Wilkinson           =  -0.87      225  |   -1.85 2919 |   +0.98  666 |  -13.20 2435 |  Grambling
2063  LAKIARA ALEXANDER         =  -0.87      280  |   -0.60 2114 |   -0.27 1867 |  -10.16 2243 |  Tennessee St.
2064  Jaida Redwine             =  -0.87      258  |   -1.21 2588 |   +0.34 1214 |  -12.59 2399 |  South Alabama
2065  Ny'Keria Flowers          =  -0.87      103  |   +0.10 1431 |   -0.97 2492 |  -14.87 2523 |  Alabama St.
2066  Kylie Marshall            =  -0.87      169  |   -1.44 2728 |   +0.57  997 |   +5.28 1039 |  Southern Miss.
2067  Naomi Benson              =  -0.87      104  |   -0.86 2324 |   -0.01 1604 |   +1.64 1341 |  Cincinnati
2068  Lucy Aherne               =  -0.88      133  |   -0.54 2052 |   -0.34 1951 |  -14.38 2488 |  Saint Mary's (CA)
2069  Ari Turla                 =  -0.88       98  |   +0.02 1505 |   -0.90 2438 |  -10.61 2273 |  FGCU
2070  Maeva Fotsa               =  -0.88       99  |   -0.06 1580 |   -0.82 2382 |   -7.28 2031 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jailah Pelly              =  -0.88      247  |   +0.11 1412 |   -0.99 2518 |  -17.41 2643 |  Ark.-Pine Bluff
2072  Ayianna Johnson           =  -0.88      148  |   -0.19 1701 |   -0.69 2265 |   +5.82  995 |  Arkansas
2073  Ema Karim                 =  -0.88      240  |   -0.30 1802 |   -0.59 2179 |   -2.76 1682 |  Hofstra
2074  Sa'lah Hemingway          =  -0.88      212  |   -0.34 1852 |   -0.54 2135 |   -3.42 1734 |  Howard
2075  Mariah Sain               =  -0.88      259  |   -0.48 1998 |   -0.40 2015 |   -3.48 1740 |  Charlotte
2076  Jadyn Fife                =  -0.88      172  |   -0.60 2113 |   -0.28 1886 |   -6.14 1941 |  East Texas A&M
2077  Mia Nicastro              =  -0.89      302  |   +0.01 1523 |   -0.90 2437 |   -5.21 1869 |  Western Ill.
2078  Amina Gray                =  -0.89      344  |   -0.93 2373 |   +0.04 1532 |   -6.99 2012 |  Arkansas St.
2079  Parris Parham             =  -0.89      272  |   -0.87 2328 |   -0.03 1614 |   +1.83 1323 |  West Ga.
2080  Kelian Cedano             =  -0.89      235  |   -0.25 1755 |   -0.65 2235 |   -4.62 1826 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Christina Liggio          =  -0.90      153  |   -1.01 2431 |   +0.12 1451 |   -6.40 1963 |  Navy
2082  Madison Ayers             =  -0.90      266  |   -0.23 1739 |   -0.67 2252 |  -15.00 2532 |  Southeast Mo. St.
2083  JoJo Nworie               =  -0.90      178  |   -0.58 2099 |   -0.32 1918 |  -12.71 2405 |  Pacific
2084  Carly Sweazie             =  -0.90      119  |   -0.51 2025 |   -0.39 2007 |   -2.85 1691 |  NJIT
2085  Teyahna Bond              =  -0.90      155  |   +0.04 1483 |   -0.95 2471 |  -12.43 2386 |  Hawaii
2086  Evangelia Paulk           =  -0.91      122  |   +0.32 1250 |   -1.22 2680 |   +6.53  944 |  Iowa St.
2087  Shaena Brew               =  -0.91      297  |   +0.33 1245 |   -1.23 2685 |  -12.48 2388 |  Akron
2088  Genevive Wedemeyer        =  -0.91      212  |   -0.43 1938 |   -0.49 2091 |   +1.13 1381 |  Bryant
2089  Brooklyn Vaughn           =  -0.92      288  |   +0.20 1337 |   -1.12 2615 |   -8.07 2103 |  Loyola Chicago
2090  Teriyah McFadden          =  -0.92      287  |   -1.83 2901 |   +0.91  713 |  -12.06 2364 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Rory Conboy               =  -0.92      112  |   -0.68 2182 |   -0.24 1838 |  -12.94 2413 |  SIUE
2092  Kayanna Cox               =  -0.92      198  |   -0.29 1795 |   -0.63 2220 |   -8.25 2115 |  UIW
2093  Mia Davis                 =  -0.93      243  |   -0.17 1688 |   -0.75 2321 |   -6.73 1988 |  Old Dominion
2094  Emma Bryant               =  -0.93      118  |   -2.06 2990 |   +1.13  573 |   -4.59 1824 |  Idaho St.
2095  Zyriah Price              =  -0.93      137  |   -0.43 1939 |   -0.50 2103 |   -8.81 2162 |  Hawaii
2096  Victoria Rivera           =  -0.93      209  |   -1.09 2485 |   +0.15 1407 |  -11.25 2314 |  Pacific
2097  Inieye Oruh               =  -0.93      147  |   -1.21 2587 |   +0.27 1266 |   -6.64 1977 |  Seton Hall
2098  Taylor Barner             =  -0.94      200  |   -0.33 1846 |   -0.60 2195 |   -6.42 1967 |  Providence
2099  Zy Thompson               =  -0.94      128  |   -0.08 1605 |   -0.85 2409 |   -5.83 1915 |  McNeese
2100  Ella Mahaffey             =  -0.94      221  |   -0.07 1594 |   -0.87 2419 |  -10.00 2234 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Achol Agok                =  -0.94      299  |   -1.56 2791 |   +0.62  950 |   +0.33 1461 |  UMass Lowell
2102  Khloe Lemon               =  -0.94      221  |   -0.33 1842 |   -0.61 2205 |   -0.40 1514 |  High Point
2103  Kaylyn Lelie              =  -0.94      108  |   -0.97 2402 |   +0.03 1549 |  -25.97 2949 |  Bellarmine
2104  Mame Kane                 =  -0.94      141  |   -1.05 2459 |   +0.11 1464 |  -30.24 3040 |  Texas Southern
2105  Ava Markowski             =  -0.94      231  |   -0.47 1985 |   -0.47 2073 |   -9.01 2178 |  Omaha
2106  Cameron McNamara          =  -0.95      251  |   -0.44 1951 |   -0.50 2102 |   +2.30 1287 |  Bryant
2107  Isobel Bunyan             =  -0.95      103  |   -1.04 2448 |   +0.09 1475 |   -8.18 2112 |  Montana St.
2108  Colleen Besachio          =  -0.95      152  |   -0.72 2214 |   -0.23 1823 |   -7.20 2026 |  Rider
2109  Osadebamwen Igbinedion Om =  -0.95      215  |   -1.27 2637 |   +0.32 1229 |  -11.04 2297 |  Valparaiso
2110  Alena Cofield             =  -0.95      139  |   -0.26 1763 |   -0.70 2274 |   -7.28 2032 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kira-May Filemu           =  -0.95      217  |   -0.57 2089 |   -0.38 1991 |   -6.70 1984 |  CSUN
2112  Tiarna Chambers-Desmond   =  -0.95      142  |   -1.07 2475 |   +0.11 1457 |   -6.29 1957 |  UNC Greensboro
2113  Leyocha Marigney          =  -0.95      137  |   -1.33 2667 |   +0.38 1178 |   -6.94 2002 |  Marshall
2114  Ashlynn Chlarson          =  -0.96      146  |   -0.69 2191 |   -0.27 1873 |   -0.78 1536 |  Grand Canyon
2115  Kailah Correa             =  -0.96      131  |   -0.71 2212 |   -0.24 1839 |   -1.50 1588 |  Monmouth
2116  Anilys Rolon              =  -0.96      202  |   -0.88 2346 |   -0.08 1657 |   -6.01 1932 |  Col. of Charleston
2117  Ari Mercado               =  -0.97       96  |   -1.29 2651 |   +0.32 1228 |   -5.19 1864 |  William & Mary
2118  Bailey Tabeling           =  -0.97      187  |   -0.39 1907 |   -0.58 2168 |   -6.75 1991 |  Ohio
2119  MORGAN.COCHRAN            =  -0.97      155  |   -1.95 2944 |   +0.98  668 |  -12.08 2366 |  South Carolina St.
2120  Eve Blagrove              =  -0.98      205  |   -0.29 1789 |   -0.69 2261 |  -12.74 2408 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Sidni Middleton           =  -0.98      229  |   -0.75 2236 |   -0.23 1817 |  -10.76 2283 |  UT Martin
2122  Nadia Bernard             =  -0.98      155  |   -0.79 2270 |   -0.19 1766 |   -7.75 2072 |  CSUN
2123  Jessica Wangolo           =  -0.98      119  |   -0.37 1879 |   -0.61 2209 |  -15.20 2545 |  Le Moyne
2124  Sydney-James Desroches    =  -0.98      243  |   -1.00 2426 |   +0.02 1557 |   -2.86 1692 |  ETSU
2125  Zanai Barnett-Gay         =  -0.98      333  |   -0.15 1655 |   -0.83 2386 |   -5.96 1927 |  Navy
2126  Keshia Vitalicio          =  -0.99      113  |   -0.42 1936 |   -0.56 2153 |   -7.21 2027 |  Lehigh
2127  Camille Nesmith           =  -0.99      127  |   -0.95 2378 |   -0.04 1625 |   +2.21 1296 |  SMU
2128  Siena Guttadauro          =  -0.99      187  |   +1.11  686 |   -2.10 3012 |   -2.56 1673 |  Weber St.
2129  Jasmine Matthews          =  -0.99      187  |   -0.00 1535 |   -0.99 2511 |   -4.43 1812 |  Nicholls
2130  Ruth Banjoko              =  -0.99      171  |   +0.11 1416 |   -1.10 2600 |  -20.39 2765 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  April Edwards             =  -0.99      208  |   -0.34 1849 |   -0.66 2240 |   -4.51 1818 |  Howard
2132  Anaya Karriem             =  -0.99      153  |   -1.03 2443 |   +0.04 1536 |  -13.00 2421 |  N.C. A&T
2133  Dekyra Mitchell           =  -0.99       98  |   -0.20 1713 |   -0.80 2360 |  -24.86 2924 |  Alcorn
2134  Nal'La Bennett            =  -0.99      226  |   -1.78 2883 |   +0.78  816 |   -8.02 2098 |  Longwood
2135  Milee Smith               =  -1.00      165  |   -0.22 1728 |   -0.78 2345 |   +2.90 1240 |  Dayton
2136  Emilie Beggs              =  -1.00      100  |   +0.35 1227 |   -1.35 2749 |   +0.41 1453 |  San Francisco
2137  Lucia Sotelo Miguez       =  -1.00      106  |   -1.20 2579 |   +0.20 1349 |   -5.60 1897 |  VCU
2138  Maddie Fitzpatrick        =  -1.00      383  |   -0.68 2179 |   -0.32 1927 |   -8.60 2144 |  Maine
2139  Morane Dossou             =  -1.00      198  |   +0.27 1293 |   -1.27 2703 |   -2.79 1686 |  UT Arlington
2140  Jade Clack                =  -1.00      220  |   -0.50 2015 |   -0.50 2099 |   +9.61  748 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Cici Hernandez            =  -1.00      267  |   +0.12 1405 |   -1.12 2619 |   -4.68 1830 |  Mercyhurst
2142  Rylie Whitehair           =  -1.01      141  |   +0.10 1423 |   -1.11 2606 |  -17.88 2662 |  UTRGV
2143  Lilly Thomas              =  -1.01      211  |   +0.77  913 |   -1.78 2945 |  -10.36 2254 |  Quinnipiac
2144  Ally Pape                 =  -1.01      156  |   -1.15 2538 |   +0.14 1427 |   -8.46 2134 |  Cornell
2145  Mya Skoff                 =  -1.01      323  |   +0.15 1380 |   -1.16 2647 |   -6.83 1995 |  Omaha
2146  Rose Azmoudeh             =  -1.01      274  |   -0.30 1808 |   -0.71 2285 |   -7.14 2022 |  Boston U.
2147  Naomi Wilson              =  -1.01       95  |   -2.00 2964 |   +0.99  660 |  -25.86 2947 |  Merrimack
2148  Gwendlyn McGrew           =  -1.01      228  |   -0.30 1807 |   -0.72 2294 |   -8.89 2166 |  UIW
2149  Hannah Coons              =  -1.02      184  |   +0.53 1092 |   -1.55 2859 |  -16.53 2608 |  Oral Roberts
2150  My'Asia Young             =  -1.02      188  |   -0.40 1920 |   -0.62 2213 |   +4.02 1151 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Cire Worley               =  -1.02      253  |   -1.18 2565 |   +0.16 1398 |  -11.96 2356 |  Norfolk St.
2152  Clarke Jackson            =  -1.02      269  |   -0.44 1950 |   -0.59 2180 |   -6.02 1933 |  Cornell
2153  Lauren Wright             =  -1.03      184  |   -0.82 2289 |   -0.20 1789 |   -9.66 2215 |  American
2154  Ava Gugliuzza             =  -1.03      305  |   -0.19 1705 |   -0.84 2393 |   -8.09 2107 |  SIUE
2155  Peyton Hoblock            =  -1.03      154  |   -1.10 2493 |   +0.06 1516 |   -0.90 1542 |  Dartmouth
2156  Jada Mills                =  -1.04      137  |   -0.93 2371 |   -0.11 1685 |  -19.28 2718 |  Saint Peter's
2157  Jasmine Fearne            =  -1.04      136  |   +0.67  985 |   -1.70 2915 |  -11.47 2330 |  Wright St.
2158  Alyssa Bartlett           =  -1.04      162  |   -1.15 2535 |   +0.11 1459 |   -3.30 1720 |  South Dakota
2159  Sravya Janapati           =  -1.04      154  |   -0.37 1884 |   -0.67 2251 |   -7.35 2040 |  Brown
2160  Khloe Miller              =  -1.04      143  |   -0.65 2159 |   -0.39 2000 |   -2.32 1655 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Va'Nyah Otey              =  -1.04      181  |   -0.45 1960 |   -0.59 2188 |  -12.31 2379 |  Central Conn. St.
2162  Anna McCarn               =  -1.05      129  |   -1.22 2599 |   +0.17 1388 |  -16.31 2599 |  Lindenwood
2163  Tracey Bershers           =  -1.05      179  |   +0.07 1454 |   -1.12 2617 |  -10.69 2278 |  Kennesaw St.
2164  Helena Keane              =  -1.05      142  |   -1.05 2461 |   +0.00 1584 |   -0.20 1500 |  Yale
2165  Unique Horton             =  -1.05      209  |   -1.02 2436 |   -0.03 1615 |   -3.36 1729 |  Ga. Southern
2166  Audrey Shields            =  -1.05      146  |   -0.58 2091 |   -0.48 2078 |   -8.07 2104 |  Providence
2167  Kam'Ren Rhodes            =  -1.05      104  |   +0.00 1525 |   -1.06 2565 |  -18.01 2666 |  Akron
2168  Sara Barhoum              =  -1.06      207  |   -0.33 1848 |   -0.72 2298 |  -15.31 2549 |  Portland St.
2169  Mya Jones                 =  -1.06      171  |   +0.30 1264 |   -1.36 2753 |   -0.71 1532 |  West Ga.
2170  Rissi Smith               =  -1.07       97  |   -0.12 1631 |   -0.95 2475 |  -19.49 2732 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Micaela Carter            =  -1.07      359  |   +0.27 1289 |   -1.34 2744 |  -12.58 2397 |  Kansas City
2172  Fabiana Poindujour        =  -1.07      267  |   -0.53 2050 |   -0.53 2127 |   -8.32 2123 |  LIU
2173  Tatum Brown               =  -1.07      192  |   +0.12 1406 |   -1.18 2659 |   -7.51 2053 |  Jacksonville
2174  Bailey Hape               =  -1.07      110  |   -1.18 2570 |   +0.12 1450 |  -18.06 2668 |  Samford
2175  Tea Cleante               =  -1.07      187  |   -1.61 2809 |   +0.54 1030 |   +6.88  914 |  Kansas St.
2176  Kali Fortson              =  -1.07       94  |   -2.37 3066 |   +1.30  470 |   -9.27 2196 |  Bradley
2177  Reese Downey              =  -1.07      362  |   -1.55 2789 |   +0.48 1086 |  -11.34 2321 |  FDU
2178  Grace O'Sullivan          =  -1.07      318  |   +0.36 1222 |   -1.43 2791 |   +1.63 1344 |  Princeton
2179  Paula Pique               =  -1.07      332  |   -0.40 1917 |   -0.67 2255 |   -0.95 1548 |  Cleveland St.
2180  Trinity Vance             =  -1.08      271  |   +0.37 1217 |   -1.44 2800 |   -6.33 1958 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Savannah Robinson-Holmes  =  -1.08      184  |   -1.36 2679 |   +0.28 1264 |   -6.05 1935 |  UNC Greensboro
2182  Karis Thomas              =  -1.08      234  |   -0.24 1745 |   -0.84 2401 |   -3.22 1717 |  Purdue Fort Wayne
2183  Madison Williams          =  -1.08      147  |   -0.01 1542 |   -1.08 2578 |  -10.53 2265 |  UIW
2184  Kelyn Johnson             =  -1.09      115  |   -0.15 1664 |   -0.93 2458 |  -18.77 2695 |  Evansville
2185  Kendall Scott             =  -1.09      136  |   -0.51 2018 |   -0.58 2174 |  -15.69 2568 |  Delaware
2186  Nevaeh Wingate            =  -1.09      155  |   -2.30 3054 |   +1.22  524 |   -9.50 2209 |  NIU
2187  Kaylen Reed               =  -1.09      326  |   -0.02 1552 |   -1.06 2571 |   -5.68 1903 |  Western Ill.
2188  Kyara Champagne           =  -1.09      161  |   +0.09 1445 |   -1.18 2656 |  -25.76 2943 |  Chicago St.
2189  NiYonna Asbelle           =  -1.09      321  |   -0.95 2380 |   -0.14 1720 |  -13.00 2419 |  UNC Asheville
2190  Kamryn Corporan           =  -1.09      205  |   -0.20 1714 |   -0.90 2439 |   -9.20 2193 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Zahra King                =  -1.10      268  |   -0.65 2152 |   -0.45 2057 |   +0.93 1400 |  SMU
2192  Sofia Wilson              =  -1.10      237  |   -0.85 2313 |   -0.25 1844 |   -6.08 1937 |  Mercyhurst
2193  Lilah Turnbull            =  -1.10      208  |   -1.98 2955 |   +0.88  736 |  -22.12 2825 |  Central Mich.
2194  Nikola Zdenkova           =  -1.10      111  |   -0.29 1799 |   -0.80 2367 |  -19.36 2726 |  Saint Peter's
2195  Jamiria Jones             =  -1.10      232  |   -1.26 2625 |   +0.16 1400 |   -1.67 1607 |  Ga. Southern
2196  Maliyah Lofton            =  -1.10      209  |   -1.28 2645 |   +0.18 1380 |   +1.39 1356 |  Mercer
2197  Amijah Price              =  -1.10      236  |   -0.04 1564 |   -1.06 2566 |   -4.15 1794 |  Louisiana
2198  Jordanna Schrecker        =  -1.11      243  |   -1.63 2816 |   +0.52 1043 |  -10.49 2261 |  Sacred Heart
2199  Madison Hall              =  -1.11       91  |   -0.03 1558 |   -1.07 2577 |   -9.18 2192 |  Vermont
2200  Skyler Walker             =  -1.11      131  |   -1.48 2755 |   +0.37 1184 |  -16.83 2622 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Jayda Holiman             =  -1.12       95  |   -0.69 2196 |   -0.43 2043 |  -14.43 2497 |  East Carolina
2202  Jana Falsdottir           =  -1.12      250  |   -0.47 1982 |   -0.65 2237 |   -6.23 1948 |  Cal St. Fullerton
2203  Ify Nwaobi                =  -1.13      217  |   -1.13 2523 |   +0.01 1575 |   -8.33 2124 |  Liberty
2204  Ryann Jennings            =  -1.13      307  |   +0.12 1401 |   -1.25 2695 |   -7.28 2033 |  Lehigh
2205  Lena Walz                 =  -1.13      263  |   -1.18 2564 |   +0.05 1524 |   -4.91 1848 |  Mercyhurst
2206  Maddison Krug             =  -1.13      116  |   -1.49 2762 |   +0.36 1196 |  -10.54 2266 |  Lafayette
2207  Molly O'Riordan           =  -1.13      270  |   -0.72 2215 |   -0.42 2035 |   -1.09 1560 |  Dayton
2208  Mya Hamilton              =  -1.13      167  |   -0.66 2165 |   -0.47 2075 |   -7.85 2083 |  Winthrop
2209  Asianae Nicholson         =  -1.13      160  |   -0.57 2084 |   -0.56 2155 |  -22.90 2855 |  Alabama A&M
2210  Aikaterini Sotiria Yfanto =  -1.13      108  |   -0.96 2389 |   -0.18 1755 |  -24.78 2920 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Bria Watkins              =  -1.14      276  |   -0.84 2308 |   -0.29 1897 |   -1.87 1623 |  Drexel
2212  Anica Skrivan             =  -1.14       91  |   -0.59 2102 |   -0.55 2141 |  -29.11 3023 |  Charleston So.
2213  Tiana Thompson            =  -1.14      263  |   -0.43 1947 |   -0.71 2279 |   -9.51 2210 |  La Salle
2214  Kitali Youmans            =  -1.14      140  |   -1.20 2578 |   +0.05 1522 |  -17.84 2661 |  Chicago St.
2215  Deborah Ogayemi           =  -1.14      200  |   -1.37 2686 |   +0.23 1328 |   -7.76 2074 |  Sam Houston
2216  Makiah Asidanya           =  -1.15      128  |   -1.21 2591 |   +0.06 1514 |   -3.28 1719 |  UC Irvine
2217  Tess Wiczek               =  -1.15      185  |   +0.39 1197 |   -1.54 2853 |  -14.72 2514 |  Lipscomb
2218  Jayda Queeley             =  -1.15      102  |   -0.76 2244 |   -0.39 1999 |   -1.91 1625 |  San Francisco
2219  Sierra Carson             =  -1.15      170  |   -1.44 2730 |   +0.29 1256 |   -1.37 1573 |  Dartmouth
2220  Lisa Thompson             =  -1.15      212  |   -0.27 1775 |   -0.88 2422 |  -16.53 2609 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kamryn Wilson             =  -1.15      251  |   -0.79 2271 |   -0.36 1969 |   -9.15 2189 |  Lamar University
2222  Klea Kaci                 =  -1.15      126  |   -0.94 2377 |   -0.21 1796 |   -4.62 1828 |  Wichita St.
2223  Finley van Bree           =  -1.15      132  |   -0.59 2101 |   -0.57 2158 |   +0.53 1442 |  Western Caro.
2224  Samari Bankhead           =  -1.15      236  |   +1.30  583 |   -2.46 3077 |   -7.81 2078 |  Seton Hall
2225  Taylor Ross               =  -1.15      157  |   +0.59 1041 |   -1.75 2935 |   -9.37 2200 |  UTSA
2226  Ali'a Matavao             =  -1.16      121  |   -1.51 2774 |   +0.35 1199 |   -4.25 1801 |  LMU (CA)
2227  Anna Hamilton             =  -1.16      255  |   -0.82 2287 |   -0.34 1949 |  -18.52 2685 |  Northern Ky.
2228  MG Talle                  =  -1.16      280  |   -0.86 2327 |   -0.30 1902 |   +0.90 1404 |  Dayton
2229  Tia Bryant                =  -1.16      100  |   -0.46 1978 |   -0.70 2273 |  -22.70 2850 |  Gardner-Webb
2230  Madison Carlton           =  -1.16      200  |   -0.15 1649 |   -1.02 2536 |   +2.23 1293 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Delaney Arredondo         =  -1.16      141  |   -1.21 2590 |   +0.05 1527 |  -10.59 2272 |  Nevada
2232  Keileen Thompson-Edwards  =  -1.17      105  |   -1.38 2694 |   +0.22 1337 |  -33.73 3074 |  N.C. Central
2233  Elauni Bennett            =  -1.17      285  |   -0.05 1571 |   -1.12 2611 |  -13.60 2453 |  Kansas City
2234  Jermesha Frierson         =  -1.17      284  |   -1.35 2677 |   +0.18 1377 |   -8.06 2101 |  Arkansas St.
2235  Angela Le Faou            =  -1.17      199  |   -0.31 1820 |   -0.86 2411 |  -11.01 2294 |  Loyola Chicago
2236  Sa'Mahn Johnson           =  -1.17      236  |   +0.21 1333 |   -1.39 2772 |   -6.83 1994 |  NIU
2237  Amany Lopez               =  -1.18      157  |   -1.70 2850 |   +0.52 1042 |  -13.69 2457 |  UNC Asheville
2238  Maya Robinson             =  -1.18       97  |   -0.81 2281 |   -0.37 1985 |  -12.41 2384 |  Winthrop
2239  Carys Roy                 =  -1.18      179  |   -0.33 1837 |   -0.86 2412 |  -17.15 2635 |  Saint Peter's
2240  Milly Sharp               =  -1.18      150  |   -0.32 1824 |   -0.87 2418 |   -2.67 1678 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Ryiah Wilson              =  -1.19      136  |   -1.37 2685 |   +0.18 1379 |  -10.97 2289 |  Winthrop
2242  Shaneka Campbell          =  -1.19      100  |   +0.30 1265 |   -1.49 2827 |   -1.55 1595 |  Richmond
2243  Lara Langermann           =  -1.19      358  |   -0.69 2194 |   -0.50 2104 |   -1.03 1555 |  UAlbany
2244  Charlotte Abraham         =  -1.20      318  |   -1.07 2479 |   -0.13 1709 |   -6.99 2011 |  Washington St.
2245  Chloe Chard Peloquin      =  -1.20      142  |   -0.75 2230 |   -0.46 2066 |  -19.86 2746 |  UT Martin
2246  Tiauna King               =  -1.21      207  |   -0.80 2278 |   -0.41 2024 |   -9.67 2216 |  Troy
2247  Alli Carlson              =  -1.21      235  |   -2.23 3041 |   +1.02  642 |   -6.61 1974 |  Western Mich.
2248  Nya Burns                 =  -1.21      237  |   -1.20 2582 |   -0.01 1597 |   -5.95 1926 |  UAB
2249  Savanna Jones             =  -1.22      165  |   -0.70 2201 |   -0.52 2111 |   -3.74 1760 |  Seton Hall
2250  Ni'Rah Clark              =  -1.22      168  |   -0.73 2221 |   -0.49 2092 |  -11.10 2303 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Kasey Bretones            =  -1.22      280  |   -0.03 1556 |   -1.19 2661 |   -6.38 1961 |  Marist
2252  Ugne Sirtautaite          =  -1.22      231  |   -1.23 2607 |   +0.01 1571 |   -3.26 1718 |  Fordham
2253  Lexi Sepulveda            =  -1.22      186  |   -0.46 1969 |   -0.77 2336 |  -14.69 2511 |  Southern Ind.
2254  Rachael Chilicki          =  -1.23      189  |   -0.15 1656 |   -1.08 2580 |  -24.12 2894 |  Mount St. Mary's
2255  Sydne Tolbert             =  -1.23      274  |   -0.27 1768 |   -0.96 2486 |   +0.60 1432 |  West Ga.
2256  Molly Mescall             =  -1.23      139  |   -1.72 2855 |   +0.49 1070 |  -12.00 2359 |  Canisius
2257  Ella Corry                =  -1.23      306  |   +0.15 1381 |   -1.38 2766 |   -8.93 2170 |  Buffalo
2258  Jasmine Davis             =  -1.23      239  |   -0.65 2153 |   -0.58 2177 |  -19.72 2743 |  Ark.-Pine Bluff
2259  Susan Fahnbulleh          =  -1.23      186  |   -0.84 2303 |   -0.40 2011 |  -24.80 2923 |  Southeastern La.
2260  Laila Tull                =  -1.24      177  |   -1.16 2546 |   -0.08 1659 |  -17.36 2640 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Mahaila Harrison          =  -1.24      302  |   -0.02 1550 |   -1.22 2677 |   -8.93 2171 |  Nevada
2262  MD Ntambue                =  -1.24      338  |   -0.88 2345 |   -0.36 1971 |   -9.36 2199 |  Loyola Chicago
2263  Maddie Moody              =  -1.24      192  |   +0.03 1498 |   -1.27 2702 |   -5.63 1901 |  Marshall
2264  Jalyn Brown               =  -1.24      253  |   +0.38 1207 |   -1.62 2890 |   -2.60 1676 |  UT Arlington
2265  Gracyn Gilliard           =  -1.24       92  |   -1.05 2464 |   -0.19 1769 |  -19.43 2730 |  Stanford
2266  Taryn Bond                =  -1.24      149  |   -1.22 2602 |   -0.02 1611 |  -12.38 2380 |  Hawaii
2267  Faith McCallop            =  -1.25      131  |   -1.04 2446 |   -0.21 1794 |  -11.25 2313 |  Central Ark.
2268  Ashley Garner             =  -1.25      208  |   -1.19 2574 |   -0.06 1637 |   -6.94 2000 |  UAB
2269  Breaunna Ward             =  -1.25      131  |   -1.44 2726 |   +0.19 1373 |   -8.42 2132 |  FIU
2270  KP Parr                   =  -1.25       99  |   -0.50 2013 |   -0.75 2323 |  -31.35 3053 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Kendall Eddy              =  -1.26      279  |   -0.49 2000 |   -0.77 2341 |   -8.01 2097 |  Holy Cross
2272  NyAsia McKelvey           =  -1.26      205  |   -1.94 2942 |   +0.69  894 |  -11.66 2337 |  Central Conn. St.
2273  Alejandra Rioja           =  -1.26      146  |   +0.32 1251 |   -1.58 2871 |  -22.84 2853 |  Niagara
2274  Molly Driscoll            =  -1.26      258  |   -0.29 1792 |   -0.97 2497 |  -10.44 2257 |  American
2275  Faith Acker               =  -1.26      145  |   -0.37 1892 |   -0.89 2433 |  -12.20 2376 |  SFA
2276  Jizelle James             =  -1.27      124  |   -1.72 2854 |   +0.45 1108 |  -11.56 2333 |  Norfolk St.
2277  Maddie Heiss              =  -1.27      314  |   -0.10 1617 |   -1.17 2651 |  -13.12 2429 |  Wofford
2278  Kiyah Lewis               =  -1.28      104  |   -0.79 2267 |   -0.49 2090 |   -3.53 1744 |  Ga. Southern
2279  Keandra Koorits           =  -1.28      185  |   -0.26 1764 |   -1.02 2537 |   -1.99 1631 |  Pepperdine
2280  Bojana Radnjic            =  -1.28      221  |   -1.75 2863 |   +0.47 1101 |   -1.11 1561 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Liz Murphy                =  -1.29       88  |   -0.19 1699 |   -1.10 2598 |   -7.60 2061 |  UT Arlington
2282  Danielle Cameron          =  -1.29      271  |   -0.58 2098 |   -0.71 2281 |   -4.93 1851 |  Youngstown St.
2283  Averie Harding            =  -1.29      160  |   +0.09 1435 |   -1.38 2769 |   -2.08 1638 |  New Hampshire
2284  Deborah Orianegbena       =  -1.29      281  |   +0.25 1309 |   -1.54 2850 |  -14.02 2472 |  South Alabama
2285  Faith Walker              =  -1.29      174  |   -0.22 1729 |   -1.08 2582 |   -9.90 2229 |  Ball St.
2286  Lexi Carnegie             =  -1.29      166  |   -0.69 2193 |   -0.60 2199 |   -1.70 1610 |  Monmouth
2287  Destiny Macharia          =  -1.29      116  |   -0.58 2097 |   -0.71 2290 |   +7.15  897 |  Butler
2288  Caydence Hadley           =  -1.30      326  |   +0.49 1129 |   -1.79 2948 |   +0.48 1448 |  Siena
2289  Alex Covill               =  -1.30      206  |   -0.55 2060 |   -0.75 2320 |   -9.14 2188 |  Washington St.
2290  Lucy Hood                 =  -1.30      135  |   -0.28 1777 |   -1.03 2543 |   -5.38 1884 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Violet McNece             =  -1.31      248  |   -1.76 2874 |   +0.46 1107 |  -12.42 2385 |  Lindenwood
2292  Callie Levin              =  -1.31      294  |   +0.78  907 |   -2.08 3005 |  -16.75 2618 |  UNI
2293  Autumn Simon              =  -1.31      132  |   -1.72 2856 |   +0.42 1142 |  -24.28 2901 |  Delaware St.
2294  Jenna Hopp                =  -1.31      149  |   -1.10 2495 |   -0.21 1798 |   -3.08 1708 |  South Dakota
2295  Olivia Owens              =  -1.32      247  |   -0.25 1758 |   -1.06 2569 |   -3.12 1711 |  San Diego
2296  Amaya Robinson            =  -1.32      143  |   +0.91  809 |   -2.22 3040 |   -3.06 1706 |  Duquesne
2297  Rylie Beers               =  -1.32      125  |   -1.13 2517 |   -0.19 1764 |  -14.42 2493 |  Belmont
2298  Allison Clarke            =  -1.32      289  |   +0.59 1046 |   -1.91 2969 |   +1.36 1359 |  LMU (CA)
2299  Evelyn Freeman            =  -1.32      176  |   -0.21 1725 |   -1.11 2605 |  -10.75 2282 |  Tennessee Tech
2300  Allie Roden               =  -1.32       92  |   -0.27 1772 |   -1.05 2560 |   +0.78 1411 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Amanda Ajobiewe           =  -1.33      238  |   -0.75 2237 |   -0.57 2167 |   +0.66 1426 |  Georgetown
2302  Nina Klep                 =  -1.33       98  |   -0.69 2197 |   -0.63 2225 |  -16.76 2620 |  Saint Mary's (CA)
2303  Jasmine Perry             =  -1.33      210  |   +0.27 1286 |   -1.60 2883 |  -11.40 2323 |  Loyola Chicago
2304  Esther Kursite            =  -1.33      191  |   -1.06 2471 |   -0.27 1876 |  -15.06 2537 |  South Alabama
2305  Joya Crawford             =  -1.33      232  |   -0.13 1641 |   -1.20 2670 |   +0.16 1473 |  Cincinnati
2306  Sanyiah Littlejohn        =  -1.33      128  |   +0.13 1393 |   -1.47 2815 |  -12.52 2393 |  Delaware
2307  Giselle Eke               =  -1.34      113  |   +0.10 1432 |   -1.43 2789 |  -16.69 2617 |  West Florida
2308  Laryn Scott               =  -1.34      220  |   -0.87 2333 |   -0.47 2068 |   -4.12 1791 |  Nicholls
2309  Riley Stack               =  -1.34      262  |   +0.92  803 |   -2.27 3049 |   -8.40 2130 |  Old Dominion
2310  Azalia Hoover             =  -1.34      103  |   -0.56 2073 |   -0.78 2346 |  -24.50 2909 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Rania Curry               =  -1.34      146  |   -0.55 2058 |   -0.80 2361 |  -13.77 2464 |  N.C. A&T
2312  Alahnna Simpson           =  -1.35      207  |   -0.53 2048 |   -0.81 2375 |  -18.27 2676 |  Eastern Ill.
2313  Raven Sims                =  -1.35      232  |   +0.99  751 |   -2.34 3063 |  -13.44 2448 |  UT Martin
2314  Zhen Verburgt             =  -1.35      226  |   -0.96 2397 |   -0.39 2002 |  -10.73 2281 |  Ball St.
2315  Brooke Murrell            =  -1.36      269  |   -1.16 2544 |   -0.20 1786 |  -14.35 2487 |  Denver
2316  Laia Izquierdo Altimira   =  -1.36      177  |   -1.53 2783 |   +0.17 1387 |   -7.87 2085 |  Manhattan
2317  Ongolea Afu               =  -1.37      151  |   +0.01 1520 |   -1.38 2761 |   -1.25 1566 |  West Ga.
2318  Taylor Spencer            =  -1.37       90  |   -0.07 1597 |   -1.29 2718 |  -13.22 2436 |  Sam Houston
2319  Teaira Kelley             =  -1.37      326  |   -0.42 1934 |   -0.94 2469 |  -10.72 2280 |  New Haven
2320  Emma Heaney               =  -1.37      129  |   -1.40 2706 |   +0.03 1543 |  -10.17 2244 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Elana Weisman             =  -1.37      267  |   -0.60 2115 |   -0.77 2337 |   -4.07 1783 |  Bucknell
2322  Maci Rhoades              =  -1.37      172  |   -0.64 2145 |   -0.73 2304 |  -15.33 2551 |  Valparaiso
2323  Tatiana Collazo           =  -1.37      155  |   -1.57 2796 |   +0.19 1363 |   -7.74 2070 |  UTEP
2324  Noa Lopez Tallon          =  -1.38      217  |   -0.67 2175 |   -0.70 2278 |   -5.23 1873 |  UAlbany
2325  Jovana Spasovski          =  -1.38      149  |   -1.22 2598 |   -0.16 1735 |  -12.94 2414 |  Tarleton St.
2326  Mylee Stiefel             =  -1.38      147  |   -0.81 2282 |   -0.57 2163 |  -11.09 2302 |  Western Ill.
2327  Nia Coleman               =  -1.38      291  |   -0.39 1910 |   -0.99 2515 |  -11.03 2296 |  West Florida
2328  Allison Schwertner        =  -1.38      244  |   -0.65 2155 |   -0.73 2303 |   -7.83 2082 |  Boston U.
2329  Matilde Motta             =  -1.38      185  |   -1.48 2759 |   +0.10 1470 |  -16.10 2594 |  McNeese
2330  Naiya Carney              =  -1.39      151  |   -1.50 2769 |   +0.11 1458 |  -17.07 2628 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Alex Brown                =  -1.39      121  |   -1.21 2594 |   -0.18 1752 |   -5.24 1874 |  Stony Brook
2332  Payton Dulin              =  -1.39      173  |   -0.12 1634 |   -1.27 2705 |  -12.40 2383 |  Quinnipiac
2333  Ellie Taylor              =  -1.39      148  |   -0.20 1720 |   -1.19 2662 |  -13.81 2466 |  Utah Tech
2334  Gloria Tony               =  -1.40      215  |   -1.16 2552 |   -0.24 1826 |   -6.90 1998 |  UNC Greensboro
2335  Amerie Flowers            =  -1.40      199  |   -0.46 1968 |   -0.94 2470 |   -7.67 2066 |  Indiana St.
2336  Wesleigh Fergsuon         =  -1.40      147  |   -0.11 1626 |   -1.29 2719 |  -21.49 2808 |  Mount St. Mary's
2337  Laura Frances Willis      =  -1.41      161  |   -1.29 2653 |   -0.12 1691 |  -15.20 2546 |  A&M-Corpus Christi
2338  Samiya Jones              =  -1.41      142  |   -0.57 2075 |   -0.84 2399 |  -11.30 2315 |  Belmont
2339  Olivia Flynn              =  -1.41      215  |   -0.15 1654 |   -1.26 2697 |   -7.42 2044 |  IU Indy
2340  Riley Smith               =  -1.41       96  |   -1.69 2844 |   +0.28 1262 |  -27.20 2977 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Kaila Francis             =  -1.41      135  |   -1.65 2826 |   +0.24 1315 |  -13.46 2449 |  Colgate
2342  Tabi Clark                =  -1.41      150  |   -1.87 2927 |   +0.45 1110 |   -8.14 2110 |  Utah Valley
2343  Ella Averill              =  -1.42      174  |   -1.42 2714 |   -0.00 1587 |   -3.83 1767 |  Fordham
2344  Rhianna Battles           =  -1.42      142  |   -1.16 2549 |   -0.26 1859 |  -15.64 2566 |  Jackson St.
2345  Aminata Sowe              =  -1.42      277  |   -0.87 2337 |   -0.55 2138 |   -3.70 1754 |  Louisiana
2346  Kristian Hieskill         =  -1.42      129  |   -0.47 1980 |   -0.96 2482 |  -15.39 2554 |  Tarleton St.
2347  Katie Duncan              =  -1.43      184  |   -0.64 2147 |   -0.79 2350 |  -11.12 2305 |  New Mexico
2348  Mylee Guinn               =  -1.43      132  |   -1.64 2823 |   +0.22 1338 |   +6.41  957 |  Rice
2349  Chania Price              =  -1.43      214  |   -0.45 1964 |   -0.98 2502 |   +0.02 1487 |  North Texas
2350  Anna Lassan               =  -1.43      127  |   -0.61 2119 |   -0.82 2381 |  -10.14 2242 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Emily Monson              =  -1.43      194  |   -0.50 2010 |   -0.94 2461 |  -10.55 2270 |  Jacksonville St.
2352  Jalei Pillow              =  -1.43      230  |   +0.18 1352 |   -1.61 2888 |   -9.43 2202 |  FGCU
2353  Norah Moo                 =  -1.44      228  |   -0.67 2176 |   -0.76 2334 |   -8.91 2167 |  UNLV
2354  Juju Leroux               =  -1.44      238  |   -1.23 2611 |   -0.20 1784 |   -8.92 2169 |  Fla. Atlantic
2355  Ebba Zalamans             =  -1.44      178  |   -0.29 1793 |   -1.14 2630 |  -14.62 2504 |  West Florida
2356  Kenaya Klintman           =  -1.44      290  |   -0.90 2356 |   -0.53 2126 |  -16.00 2583 |  Georgia St.
2357  Liana Salamone            =  -1.44      287  |   -0.98 2410 |   -0.45 2063 |  -10.72 2279 |  Central Conn. St.
2358  Erika Mace                =  -1.44      331  |   -0.83 2300 |   -0.61 2201 |  -11.00 2292 |  San Jose St.
2359  Tali Fa'i                 =  -1.44      132  |   -1.36 2681 |   -0.08 1656 |   -2.79 1685 |  Sacramento St.
2360  Niylia Wilkins            =  -1.44      135  |   -0.73 2222 |   -0.71 2287 |  -17.15 2634 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Leyla Minor               =  -1.44      216  |   -1.18 2568 |   -0.26 1860 |   -6.66 1979 |  UNC Greensboro
2362  Jazlyn Powell             =  -1.44       88  |   -0.60 2108 |   -0.85 2406 |  -21.41 2805 |  Lindenwood
2363  Hayden Kaut               =  -1.45      103  |   +0.09 1444 |   -1.53 2848 |  -11.21 2311 |  Montana
2364  Kourtney Grossman         =  -1.45      217  |   -0.48 1989 |   -0.97 2499 |   -1.24 1565 |  Eastern Wash.
2365  Chelsea Dike              =  -1.46       93  |   -1.14 2525 |   -0.32 1925 |  -15.65 2567 |  East Carolina
2366  Kendall Lacoste           =  -1.46      130  |   -0.82 2286 |   -0.64 2231 |  -15.40 2555 |  West Florida
2367  Summer Faleafa            =  -1.46      226  |   -1.48 2756 |   +0.02 1556 |  -10.08 2240 |  ULM
2368  Mya Zaccagnini            =  -1.46      148  |   +0.22 1330 |   -1.68 2907 |  -12.14 2370 |  Iona
2369  Constanza Aravena         =  -1.47      179  |   -1.15 2531 |   -0.32 1921 |  -12.69 2404 |  Valparaiso
2370  Finley Kennedy            =  -1.47      268  |   -0.75 2239 |   -0.71 2291 |  -12.58 2398 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Malohni Warren            =  -1.47      167  |   -1.08 2484 |   -0.39 1998 |  -17.16 2636 |  CSU Bakersfield
2372  Alondra Lizama            =  -1.47      102  |   -0.11 1628 |   -1.36 2751 |  -26.54 2962 |  Northern Ariz.
2373  Maleyni Tolliver          =  -1.48      180  |   -0.49 2007 |   -0.98 2507 |  -15.82 2573 |  San Jose St.
2374  Kennedy Moore             =  -1.48      118  |   -0.73 2219 |   -0.75 2317 |  -16.54 2610 |  Montana
2375  Tamia King                =  -1.48       89  |   -0.18 1697 |   -1.29 2717 |   +0.44 1451 |  Houston
2376  Carley Hamilton           =  -1.48      132  |   -0.12 1635 |   -1.36 2754 |  -21.52 2809 |  McNeese
2377  Macy Wike                 =  -1.48      113  |   +0.05 1469 |   -1.53 2847 |   -7.23 2028 |  USC Upstate
2378  Emma Kirby                =  -1.49      241  |   -1.29 2654 |   -0.19 1775 |  -10.76 2284 |  Sacred Heart
2379  Shariah Baynes            =  -1.49      199  |   -0.91 2360 |   -0.57 2166 |   +0.68 1424 |  UMBC
2380  Nevaeh Williams           =  -1.49      190  |   -1.53 2782 |   +0.04 1535 |  -20.91 2784 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Tasha Chudy               =  -1.49      164  |   +0.27 1287 |   -1.76 2940 |  -14.06 2473 |  Lafayette
2382  Emmanuelle Kaldjob        =  -1.49      158  |   -0.83 2301 |   -0.66 2242 |  -24.57 2910 |  Chicago St.
2383  Mimi Moon                 =  -1.49      104  |   -0.98 2411 |   -0.51 2106 |  -11.86 2349 |  Cal St. Fullerton
2384  Alma Rashelbach           =  -1.50      132  |   -2.06 2993 |   +0.57  996 |  -24.31 2902 |  Northern Ky.
2385  Valerie Norwood           =  -1.50      114  |   -1.27 2632 |   -0.23 1813 |  -13.41 2445 |  New Mexico
2386  Madison Davis             =  -1.50      282  |   -0.35 1861 |   -1.16 2640 |   -5.88 1922 |  Western Ill.
2387  Makayla Minshall          =  -1.50      162  |   -0.55 2062 |   -0.95 2473 |  -18.20 2674 |  Queens (NC)
2388  Yolanda Floyd             =  -1.50      204  |   -0.60 2109 |   -0.91 2446 |  -16.55 2611 |  Presbyterian
2389  Graecyn Parahi            =  -1.51      205  |   -1.19 2573 |   -0.32 1912 |  -14.91 2525 |  UC Riverside
2390  Jessica Borders           =  -1.51      100  |   -0.80 2277 |   -0.71 2288 |  -21.71 2813 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Monica Williams           =  -1.51      160  |   -2.39 3070 |   +0.88  735 |   -8.97 2173 |  Ohio
2392  Jayci Allen               =  -1.52      303  |   -0.59 2105 |   -0.93 2456 |   -4.25 1800 |  Indiana St.
2393  Noelia Mourino            =  -1.52      145  |   -0.96 2394 |   -0.56 2149 |   -1.84 1619 |  San Francisco
2394  Meg Lucas                 =  -1.52      347  |   -0.52 2040 |   -1.00 2526 |   -9.26 2195 |  Buffalo
2395  Sydnie Rodriguez          =  -1.52      255  |   -0.79 2265 |   -0.74 2308 |  -11.61 2336 |  San Jose St.
2396  Savannah Stoker           =  -1.52      253  |   +1.06  718 |   -2.58 3093 |  -12.02 2360 |  Utah Tech
2397  Tyra Robinson             =  -1.52      151  |   -1.32 2662 |   -0.20 1787 |  -11.49 2331 |  SIUE
2398  Brooklin Dailey           =  -1.52      261  |   -1.26 2628 |   -0.26 1862 |   -7.66 2063 |  Drake
2399  Catalina Roco             =  -1.53       87  |   -1.45 2732 |   -0.08 1661 |  -21.89 2816 |  Utah St.
2400  Mecca Alexander           =  -1.53      121  |   -0.97 2400 |   -0.56 2152 |  -23.80 2882 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Kaylani Polk              =  -1.53      195  |   -0.61 2120 |   -0.92 2450 |  -15.99 2582 |  UC Riverside
2402  Brenae Jones-Grant        =  -1.53      176  |   -1.55 2786 |   +0.02 1559 |  -14.45 2498 |  Queens (NC)
2403  Kristina Rakotobe         =  -1.53      202  |   -0.96 2395 |   -0.57 2161 |   -7.37 2041 |  UNC Greensboro
2404  Stephanie Utomi           =  -1.53      276  |   -1.38 2693 |   -0.15 1728 |   -4.55 1822 |  Detroit Mercy
2405  Laniah Davis              =  -1.53      134  |   -1.13 2522 |   -0.40 2013 |  -11.42 2326 |  NIU
2406  Kiera Neal                =  -1.54      122  |   -1.34 2671 |   -0.20 1782 |   -4.48 1814 |  Bethune-Cookman
2407  Mackenzie Mori            =  -1.54       94  |   -1.02 2433 |   -0.52 2115 |  -20.75 2774 |  Maine
2408  Hannah Moss               =  -1.54      163  |   -0.15 1652 |   -1.40 2777 |   +0.26 1466 |  Western Caro.
2409  Anyra Wilson              =  -1.55      286  |   -1.15 2537 |   -0.40 2009 |   -4.82 1843 |  Nicholls
2410  Erin Edmonds              =  -1.55      280  |   -1.00 2422 |   -0.55 2143 |   +0.91 1401 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Ana Zesati                =  -1.55      178  |   -0.53 2044 |   -1.02 2541 |  -10.18 2245 |  Manhattan
2412  Kennedi Alexander         =  -1.55      205  |   -0.28 1779 |   -1.27 2706 |  -12.78 2410 |  Lamar University
2413  Amina Traore              =  -1.55      292  |   -0.56 2068 |   -0.99 2520 |   -1.58 1596 |  Marquette
2414  Mya Cotto                 =  -1.55      280  |   -1.65 2824 |   +0.09 1477 |  -13.00 2420 |  Little Rock
2415  Zia-Daye Anderson         =  -1.57      311  |   +0.22 1329 |   -1.78 2947 |   -3.72 1757 |  Boise St.
2416  Talia Kemp                =  -1.57      262  |   -0.85 2315 |   -0.72 2296 |  -13.73 2460 |  Little Rock
2417  Olivia Austin             =  -1.57      213  |   -2.28 3050 |   +0.71  868 |   -1.77 1613 |  Dartmouth
2418  Elise Hill                =  -1.57      183  |   -2.06 2991 |   +0.49 1080 |   -3.57 1745 |  SMU
2419  Jenna Twedt               =  -1.58      209  |   +0.26 1304 |   -1.83 2956 |  -21.21 2796 |  UNI
2420  Madison Bob               =  -1.58      212  |   -0.23 1742 |   -1.35 2747 |   -3.68 1752 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Grecia Ferrer Leal        =  -1.58      311  |   -2.56 3088 |   +0.98  665 |   -4.60 1825 |  FIU
2422  Mya Alston                =  -1.58      128  |   -0.57 2085 |   -1.01 2531 |  -13.14 2432 |  Quinnipiac
2423  Devyn Quigley             =  -1.59      360  |   +0.32 1247 |   -1.91 2970 |  -17.79 2658 |  Penn St.
2424  Sini Luukkonen            =  -1.59      277  |   -0.30 1809 |   -1.29 2711 |  -15.01 2534 |  Kent St.
2425  Anya George               =  -1.59      272  |   -1.69 2843 |   +0.10 1467 |  -20.02 2749 |  Coppin St.
2426  Abby Duchscherer          =  -1.59      120  |   -0.50 2016 |   -1.09 2589 |  -19.13 2711 |  North Dakota
2427  Audrey Bhesania           =  -1.59      186  |   -1.25 2620 |   -0.34 1950 |  -14.84 2519 |  Saint Mary's (CA)
2428  Mathis Dritz              =  -1.59       92  |   -0.92 2365 |   -0.67 2253 |  -10.41 2256 |  Columbia
2429  Jesstynie Scott           =  -1.59      215  |   -1.15 2539 |   -0.44 2052 |   -9.13 2187 |  Longwood
2430  Riley Milausnic           =  -1.59      113  |   -1.58 2802 |   -0.01 1601 |  -18.15 2671 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ashley Buragas            =  -1.60      224  |   -0.64 2150 |   -0.95 2477 |  -15.21 2547 |  Le Moyne
2432  Emilie Sorensen           =  -1.60      285  |   -1.07 2474 |   -0.53 2122 |   -6.09 1938 |  NIU
2433  Addison Klosterbuer       =  -1.60      174  |   -1.02 2434 |   -0.58 2175 |  -14.90 2524 |  North Dakota
2434  Inés Monteagudo           =  -1.60      133  |   +0.04 1485 |   -1.64 2897 |  -12.61 2400 |  Boston U.
2435  Molly Joyce               =  -1.60      296  |   -1.25 2622 |   -0.35 1956 |   +0.51 1444 |  South Dakota
2436  Audrey Chen               =  -1.60      196  |   -0.64 2149 |   -0.96 2483 |   -9.98 2233 |  Cornell
2437  Liv Blomkvist             =  -1.60      192  |   -1.12 2509 |   -0.48 2081 |  -14.81 2518 |  Wyoming
2438  Ryan Oldaker              =  -1.60      218  |   -1.38 2695 |   -0.22 1808 |   -8.51 2139 |  Marist
2439  Fantasia James            =  -1.60      178  |   -1.52 2778 |   -0.09 1668 |  -10.26 2250 |  FIU
2440  Keira Hudson              =  -1.60      206  |   -1.44 2723 |   -0.17 1741 |   -5.70 1907 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Juliana Aragon            =  -1.60      269  |   +0.59 1042 |   -2.20 3036 |   -6.40 1964 |  Cal St. Fullerton
2442  Cristina Jones            =  -1.61      322  |   -0.23 1737 |   -1.38 2765 |   -3.51 1743 |  Seattle U
2443  Braylee Winfrey           =  -1.61      232  |   -0.57 2078 |   -1.04 2554 |  -11.73 2343 |  SFA
2444  Desi Taylor               =  -1.61      205  |   -1.02 2435 |   -0.59 2183 |  -20.41 2766 |  UMES
2445  Na-kyah Williams          =  -1.61      188  |   -1.95 2947 |   +0.34 1213 |  -13.09 2425 |  Central Conn. St.
2446  Gentry Baldwin            =  -1.62      383  |   -0.24 1744 |   -1.38 2763 |  -16.62 2613 |  Oral Roberts
2447  Carlotta Cocuzza          =  -1.62      164  |   -0.63 2134 |   -0.99 2514 |   -9.77 2222 |  CSUN
2448  Mani Piljevic             =  -1.62      223  |   -0.88 2343 |   -0.74 2313 |   -9.00 2177 |  Fla. Atlantic
2449  Carley Voce               =  -1.63       95  |   -1.39 2699 |   -0.24 1825 |  -17.82 2659 |  Lafayette
2450  Kimora Berry              =  -1.63      122  |   -0.60 2111 |   -1.03 2545 |  -20.88 2781 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Laynee Torres-Kahapea     =  -1.63      299  |   -0.87 2335 |   -0.76 2331 |  -15.77 2571 |  Portland St.
2452  Lexi Primus               =  -1.63      225  |   -0.31 1821 |   -1.32 2729 |  -16.04 2585 |  Lipscomb
2453  Taylor Johnson            =  -1.63      134  |   -1.00 2424 |   -0.63 2219 |  -23.78 2880 |  Central Mich.
2454  Ava Miller                =  -1.63      104  |   -2.16 3015 |   +0.52 1041 |   -7.20 2025 |  South Dakota
2455  Anna Campanelli           =  -1.63      176  |   -2.10 2997 |   +0.47 1095 |  -18.77 2694 |  Kent St.
2456  Presly Samz               =  -1.64      138  |   -1.28 2644 |   -0.36 1970 |  -18.83 2700 |  Lipscomb
2457  Jameela James             =  -1.65      125  |   -0.96 2392 |   -0.69 2263 |   -7.76 2075 |  Saint Louis
2458  Cassidy Gladney           =  -1.65      189  |   -0.48 1991 |   -1.17 2653 |  -15.07 2538 |  Jackson St.
2459  Hailee Brennen            =  -1.65       99  |   -0.84 2304 |   -0.81 2372 |  -13.11 2427 |  IU Indy
2460  Dakota Alston             =  -1.65       96  |   -1.15 2536 |   -0.50 2098 |  -29.49 3028 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Eva Love                  =  -1.65      152  |   -1.17 2560 |   -0.48 2079 |   -4.39 1809 |  Air Force
2462  Payton Rechlicz           =  -1.66      379  |   -0.66 2161 |   -1.00 2528 |   -7.94 2089 |  Milwaukee
2463  Kayla Solomon             =  -1.66      299  |   -1.24 2616 |   -0.42 2040 |   -1.58 1597 |  UMass Lowell
2464  Missy Nuku                =  -1.66      221  |   -2.25 3042 |   +0.58  985 |  -12.52 2392 |  Sacred Heart
2465  Alanah Pooler             =  -1.67      161  |   -0.97 2404 |   -0.70 2270 |  -17.64 2651 |  Alabama St.
2466  Jordan Meulemans          =  -1.67      300  |   +0.06 1460 |   -1.74 2930 |   -5.31 1880 |  Marquette
2467  Nyaluak Dak               =  -1.68      146  |   -0.74 2227 |   -0.94 2464 |  -14.81 2517 |  Omaha
2468  Petra Bozan               =  -1.68      323  |   -0.34 1859 |   -1.33 2741 |  -17.05 2626 |  Penn St.
2469  Zoie Lofton               =  -1.68       91  |   -1.11 2505 |   -0.56 2156 |  -27.52 2991 |  Stetson
2470  Mason Borcherding         =  -1.68      134  |   -0.84 2305 |   -0.84 2395 |   -8.35 2125 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Ashari Cassell            =  -1.68      164  |   -0.38 1898 |   -1.30 2721 |  -10.98 2290 |  Cal St. Fullerton
2472  Lily Espelet              =  -1.69      248  |   -0.58 2094 |   -1.11 2602 |  -13.42 2446 |  UT Martin
2473  Kate McGinnis             =  -1.69      169  |   +0.03 1488 |   -1.72 2922 |  -12.18 2373 |  Belmont
2474  Olivia Grgicevich Lassey  =  -1.69      257  |   -1.12 2511 |   -0.56 2154 |   -8.71 2152 |  Manhattan
2475  Olivia Smith              =  -1.69      308  |   -1.26 2624 |   -0.43 2044 |   -8.09 2108 |  IU Indy
2476  Mariah Reed-Jones         =  -1.69      159  |   -1.28 2643 |   -0.41 2028 |  -20.88 2780 |  Mississippi Val.
2477  Meegan Fahy               =  -1.69      266  |   -0.74 2226 |   -0.96 2485 |   -3.91 1774 |  Purdue Fort Wayne
2478  N'Kiyah Burge             =  -1.69      108  |   -0.98 2408 |   -0.72 2293 |  -18.05 2667 |  UIW
2479  Jolie Bonderer            =  -1.70      203  |   -1.87 2928 |   +0.18 1382 |  -20.55 2770 |  Southeast Mo. St.
2480  Denika Lightbourne        =  -1.70      256  |   -0.67 2170 |   -1.03 2546 |   -8.19 2113 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kamora Morgan             =  -1.70      244  |   -1.04 2447 |   -0.66 2247 |  -15.85 2574 |  Morehead St.
2482  Dylan Swindle             =  -1.70      264  |   +0.24 1317 |   -1.94 2979 |   -7.43 2046 |  Cal St. Fullerton
2483  Elizaveta Filchagina      =  -1.71      106  |   -0.51 2023 |   -1.21 2674 |  -16.05 2588 |  Washington St.
2484  Aina Perez Mesquida       =  -1.72      198  |   -1.30 2657 |   -0.41 2032 |   -8.06 2102 |  Rider
2485  Kailey Starks             =  -1.72      230  |   -0.54 2055 |   -1.18 2655 |   -9.10 2183 |  Western Mich.
2486  Kayla Stidham             =  -1.72      124  |   -1.14 2528 |   -0.57 2165 |   -7.72 2067 |  Bowling Green
2487  Genesis Harris            =  -1.72      195  |   -2.21 3037 |   +0.49 1072 |  -15.18 2543 |  Tennessee St.
2488  Julia Hall                =  -1.73      270  |   -0.45 1965 |   -1.27 2704 |   -8.62 2145 |  IU Indy
2489  Zoe Richardson            =  -1.73      113  |   -1.74 2862 |   +0.01 1568 |  -12.48 2389 |  USC Upstate
2490  Paulina Reichenauer       =  -1.73       95  |   -1.12 2510 |   -0.61 2207 |  -19.22 2713 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Leila Nunez               =  -1.74      342  |   -1.17 2559 |   -0.57 2157 |  -11.90 2353 |  LIU
2492  Mildred Dibua             =  -1.74      262  |   -0.93 2370 |   -0.81 2371 |   -6.76 1992 |  East Carolina
2493  Ashanti Dias              =  -1.74      189  |   -0.67 2171 |   -1.07 2574 |  -21.02 2790 |  Long Beach St.
2494  Senoj Jones               =  -1.74      280  |   -1.79 2886 |   +0.04 1529 |  -12.52 2394 |  Little Rock
2495  Taliah Martin             =  -1.75      106  |   -1.05 2466 |   -0.69 2266 |  -19.95 2748 |  Troy
2496  MADDIE.PENNEY             =  -1.75      231  |   -0.65 2156 |   -1.09 2594 |  -14.40 2490 |  UT Martin
2497  Diana Szakolczi           =  -1.75      210  |   -0.88 2341 |   -0.87 2421 |  -24.32 2903 |  Southeastern La.
2498  Aaliyah Gayles            =  -1.75      278  |   -0.34 1853 |   -1.41 2780 |  -19.26 2714 |  Utah St.
2499  Meioshe Mason             =  -1.75      192  |   -0.69 2192 |   -1.06 2570 |  -18.50 2683 |  Eastern Ill.
2500  Kamrah Banks              =  -1.75      129  |   -1.52 2777 |   -0.24 1828 |  -23.57 2873 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Kennedy Horton            =  -1.75      137  |   -0.52 2039 |   -1.23 2682 |  -20.10 2754 |  UT Martin
2502  Rosalie Mercille          =  -1.76      314  |   -0.20 1718 |   -1.56 2862 |  -10.91 2288 |  Loyola Chicago
2503  Somah Kamara              =  -1.76      378  |   -0.64 2146 |   -1.12 2616 |  -13.40 2443 |  Tennessee St.
2504  Jayden Terry              =  -1.76      252  |   +0.53 1095 |   -2.29 3054 |  -16.03 2584 |  Wright St.
2505  Anise Geiger              =  -1.77      155  |   +0.58 1055 |   -2.35 3066 |  -30.63 3043 |  Delaware St.
2506  Paula Acin                =  -1.77      144  |   -2.19 3028 |   +0.42 1139 |  -10.05 2239 |  FIU
2507  Madeline Gibbs            =  -1.77      148  |   +0.02 1504 |   -1.79 2950 |   -5.12 1860 |  Eastern Wash.
2508  Samaria Taylor            =  -1.77       94  |   -1.37 2688 |   -0.40 2012 |  -29.26 3025 |  Morehead St.
2509  Jana Nogues               =  -1.78      343  |   -1.37 2690 |   -0.41 2023 |  -11.37 2322 |  Valparaiso
2510  Peyton Bradley            =  -1.79      217  |   -0.47 1981 |   -1.32 2731 |   -8.48 2135 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Taler Thornton            =  -1.79      201  |   -1.15 2542 |   -0.64 2228 |  -15.01 2533 |  Jackson St.
2512  Makylah Moore             =  -1.79      289  |   -0.38 1899 |   -1.41 2779 |  -18.85 2701 |  UMES
2513  Rebecca Moors             =  -1.79      231  |   -0.34 1858 |   -1.45 2803 |  -11.24 2312 |  Hawaii
2514  Kellyn Hunter             =  -1.79      128  |   -1.00 2428 |   -0.79 2353 |  -25.81 2946 |  Bellarmine
2515  Ava Lamonica              =  -1.80      378  |   -1.46 2743 |   -0.34 1953 |   -9.73 2219 |  Buffalo
2516  Liem Bastekar             =  -1.80       88  |   -1.18 2566 |   -0.62 2214 |  -29.76 3031 |  Niagara
2517  Karly Fischer             =  -1.80      213  |   -1.47 2747 |   -0.34 1945 |   -9.88 2227 |  Marist
2518  Mikaylah Manley           =  -1.81      120  |   -0.79 2266 |   -1.02 2538 |  -11.71 2341 |  Louisiana
2519  Haya Abdel Aal            =  -1.81      122  |   -1.49 2760 |   -0.32 1923 |  -28.66 3013 |  Bellarmine
2520  Keiryn McGuff             =  -1.81       93  |   -1.00 2425 |   -0.80 2368 |   -6.28 1955 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Marckalia Celestine       =  -1.81      145  |   -1.66 2829 |   -0.15 1722 |   -7.98 2095 |  North Ala.
2522  Charlotte Adams-Lopez     =  -1.81      323  |   -0.32 1827 |   -1.49 2828 |   -6.35 1959 |  Brown
2523  Maya Zilbershlag          =  -1.81      148  |   -1.03 2442 |   -0.78 2349 |   -1.52 1590 |  Purdue
2524  Zoe Mesuch                =  -1.81      358  |   +0.16 1368 |   -1.97 2985 |   -7.26 2029 |  Navy
2525  Monet Witherspoon         =  -1.81       87  |   -1.09 2486 |   -0.72 2299 |  -14.68 2509 |  Brown
2526  Lexi Castator             =  -1.82      210  |   -0.36 1873 |   -1.47 2811 |   -5.62 1900 |  USC Upstate
2527  Pearson McVay             =  -1.83      114  |   -1.76 2873 |   -0.06 1642 |  -22.22 2834 |  Little Rock
2528  Trista Whitney            =  -1.83       96  |   -0.28 1782 |   -1.55 2858 |  -23.30 2868 |  UMES
2529  Rachel Griffin            =  -1.83      111  |   -1.47 2748 |   -0.36 1973 |  -23.61 2877 |  Alabama St.
2530  Chrishawn Coleman         =  -1.83      295  |   -0.43 1948 |   -1.40 2776 |  -15.75 2570 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Riley Stoker              =  -1.83      106  |   -0.31 1817 |   -1.52 2841 |  -12.14 2371 |  App State
2532  Kayla Lorenz              =  -1.83      221  |   -0.87 2331 |   -0.97 2494 |  -13.14 2431 |  San Jose St.
2533  Aeris Macon               =  -1.84      198  |   -0.96 2391 |   -0.88 2425 |  -20.23 2757 |  Grambling
2534  Nykira Arrington          =  -1.84      115  |   -1.44 2724 |   -0.40 2017 |  -18.76 2693 |  Queens (NC)
2535  Carla Baguda              =  -1.84      113  |   -1.80 2889 |   -0.04 1626 |  -22.43 2843 |  Samford
2536  Ophir Weintraub           =  -1.84      145  |   -1.83 2907 |   -0.01 1599 |  -25.04 2927 |  FDU
2537  Janette Aarnio            =  -1.84      363  |   +0.40 1190 |   -2.24 3045 |  -18.54 2687 |  UTRGV
2538  Feryal Defne Atli         =  -1.84      223  |   +0.19 1344 |   -2.03 2995 |   -9.46 2206 |  App State
2539  Leah Middleton            =  -1.84      342  |   -0.35 1862 |   -1.50 2832 |   -6.63 1976 |  NIU
2540  Saniah Tyler              =  -1.84      225  |   -1.74 2860 |   -0.11 1684 |  -14.43 2496 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Eszter Turi               =  -1.85      127  |   -0.85 2320 |   -0.99 2516 |  -28.95 3019 |  Saint Peter's
2542  Mya Crawford              =  -1.85      263  |   -1.04 2451 |   -0.80 2366 |  -11.03 2295 |  Drake
2543  Dru Carlton               =  -1.85      265  |   +1.03  734 |   -2.88 3112 |  -23.07 2859 |  Morgan St.
2544  Claudia Crespo Sanchez    =  -1.85      161  |   -1.11 2499 |   -0.75 2315 |  -25.46 2937 |  Merrimack
2545  Olivia Young              =  -1.85      376  |   -1.58 2799 |   -0.27 1877 |   -5.69 1905 |  Brown
2546  Kensley Feltner           =  -1.85      372  |   -0.37 1885 |   -1.48 2824 |  -13.72 2459 |  Morehead St.
2547  Angie Smith               =  -1.85      205  |   -1.46 2742 |   -0.40 2008 |  -13.88 2468 |  Oakland
2548  Bailey Breen              =  -1.86      133  |   -1.26 2627 |   -0.59 2189 |  -21.36 2802 |  Maine
2549  Kaylee Ward               =  -1.86      181  |   -0.15 1650 |   -1.72 2920 |  -20.94 2786 |  Oral Roberts
2550  Danijela Kujovic          =  -1.87      176  |   -0.56 2064 |   -1.31 2726 |  -21.38 2803 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Makayla Roberson          =  -1.87      238  |   -1.21 2595 |   -0.65 2239 |  -14.35 2486 |  Samford
2552  Riley Rismiller           =  -1.87      202  |   -0.73 2225 |   -1.14 2626 |  -18.80 2699 |  Kent St.
2553  Dalayja Hurt-Floyd        =  -1.87      174  |   -1.78 2882 |   -0.09 1676 |  -35.57 3089 |  Southern U.
2554  Kailani Merrell           =  -1.87      120  |   -1.72 2857 |   -0.15 1724 |   -8.92 2168 |  George Mason
2555  Layke Fields              =  -1.87      139  |   -2.28 3049 |   +0.40 1153 |   -9.44 2203 |  Mercyhurst
2556  Cece Bonner               =  -1.87      228  |   -0.49 2002 |   -1.39 2771 |  -12.12 2369 |  Oakland
2557  Kamryn Grant              =  -1.87      205  |   -1.35 2674 |   -0.53 2118 |  -16.83 2623 |  Florida A&M
2558  Alli Harness              =  -1.87      117  |   -1.49 2767 |   -0.38 1995 |  -13.78 2465 |  Western Mich.
2559  Chloe Gannon              =  -1.88      183  |   -0.40 1922 |   -1.47 2818 |  -17.92 2664 |  Southern Ind.
2560  Dalanna Carter            =  -1.88      290  |   -0.41 1929 |   -1.47 2814 |   -8.64 2146 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kaylin Jackson            =  -1.88      168  |   -1.75 2865 |   -0.13 1705 |   -4.12 1790 |  SMU
2562  Yonta Vaughn              =  -1.88      280  |   -0.47 1979 |   -1.41 2782 |  -29.05 3020 |  Morgan St.
2563  Page Greenburg            =  -1.88      148  |   -0.69 2186 |   -1.19 2668 |   -7.16 2023 |  Robert Morris
2564  Kateri Poole              =  -1.88      151  |   -1.33 2665 |   -0.55 2144 |   +2.97 1232 |  Arkansas
2565  Avery Knapp               =  -1.89      126  |   -0.87 2330 |   -1.02 2542 |  -25.01 2925 |  Cal Poly
2566  Brenna Rucker             =  -1.90      260  |   -1.74 2861 |   -0.16 1732 |  -14.33 2484 |  Lindenwood
2567  Amaya Harris              =  -1.90      227  |   -0.95 2381 |   -0.95 2474 |  -24.37 2905 |  N.C. Central
2568  Breayah Jefferson         =  -1.90      139  |   -0.88 2342 |   -1.02 2539 |  -22.35 2840 |  Morehead St.
2569  Katie Ledden              =  -1.90       95  |   -1.67 2833 |   -0.23 1821 |  -18.70 2692 |  Sacred Heart
2570  Ana Conde                 =  -1.90      150  |   -0.87 2334 |   -1.03 2550 |  -20.59 2772 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Megan Campbell            =  -1.90      115  |   +0.09 1434 |   -2.00 2989 |  -16.39 2602 |  Wright St.
2572  Sophia Rampulla           =  -1.90      125  |   -0.75 2238 |   -1.15 2637 |  -15.85 2575 |  Milwaukee
2573  Kayla Lee                 =  -1.91      105  |   -0.85 2319 |   -1.05 2556 |  -11.10 2304 |  Bethune-Cookman
2574  Lana Korićanac            =  -1.91      133  |   -1.15 2540 |   -0.76 2326 |  -19.18 2712 |  Eastern Ill.
2575  Mikayla Parks             =  -1.91      268  |   -0.05 1575 |   -1.86 2961 |   +4.50 1101 |  Kansas St.
2576  Kayla Hopson              =  -1.92      234  |   -0.91 2358 |   -1.01 2530 |  -11.79 2346 |  Quinnipiac
2577  London Gamble             =  -1.92      194  |   -1.28 2638 |   -0.65 2233 |  -16.76 2619 |  UC Riverside
2578  Jessica Woods             =  -1.92      297  |   -0.68 2180 |   -1.25 2693 |  -14.01 2471 |  Campbell
2579  Yasmine Djibril           =  -1.93      252  |   -1.64 2822 |   -0.29 1887 |  -12.73 2407 |  Canisius
2580  Maya Anderson             =  -1.93      236  |   -1.26 2629 |   -0.66 2248 |   -8.57 2142 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Chloe Donnell             =  -1.93      200  |   -0.50 2011 |   -1.43 2790 |  -23.97 2889 |  Northwestern St.
2582  Ndeye Sokhna Konteye      =  -1.93       87  |   -1.34 2669 |   -0.60 2191 |  -16.16 2598 |  Bethune-Cookman
2583  Hana Predojevic           =  -1.93      250  |   +0.37 1218 |   -2.30 3055 |  -15.69 2569 |  Campbell
2584  Hailey Jackson            =  -1.94      269  |   -0.66 2167 |   -1.27 2707 |   -6.60 1973 |  UAB
2585  Amber Furch               =  -1.94      159  |   -0.63 2141 |   -1.30 2722 |  -22.54 2848 |  Long Beach St.
2586  Hannah Richardson         =  -1.94      110  |   -0.41 1930 |   -1.53 2843 |  -23.83 2885 |  Lipscomb
2587  Tylissa Henderson         =  -1.94      247  |   -0.57 2083 |   -1.37 2757 |  -19.86 2747 |  Grambling
2588  Alexis Davis              =  -1.94      180  |   -2.13 3003 |   +0.19 1371 |  -15.57 2563 |  Norfolk St.
2589  Isis Johnson-Musah        =  -1.94      175  |   -1.11 2501 |   -0.83 2391 |   -9.89 2228 |  Charlotte
2590  Arlisha Boston            =  -1.95       99  |   -1.20 2584 |   -0.74 2312 |  -18.33 2678 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Zoe Guice                 =  -1.95      240  |   -0.63 2138 |   -1.32 2730 |  -18.44 2679 |  Eastern Mich.
2592  Lexi Salazar              =  -1.95      221  |   -0.38 1897 |   -1.57 2868 |  -11.45 2328 |  American
2593  Kylie Morris              =  -1.96      162  |   -0.74 2228 |   -1.22 2679 |  -16.52 2607 |  LIU
2594  Kelsey Langston           =  -1.96      230  |   -2.21 3036 |   +0.24 1306 |  -11.69 2340 |  Cornell
2595  Sara Menendez             =  -1.96      103  |   -0.67 2174 |   -1.29 2716 |  -22.80 2852 |  Gardner-Webb
2596  Rayne Durant              =  -1.97      248  |   -1.43 2721 |   -0.54 2130 |   -7.09 2017 |  Howard
2597  Ta'Niyah Davis            =  -1.97       98  |   -0.52 2031 |   -1.46 2806 |  -23.79 2881 |  Arkansas St.
2598  Cece McNair               =  -1.97      182  |   -0.61 2117 |   -1.36 2756 |  -12.71 2406 |  Milwaukee
2599  Jayden Sonnenberg         =  -1.97       93  |   -0.92 2362 |   -1.06 2564 |  -23.68 2879 |  North Dakota
2600  Anna Becker               =  -1.98      283  |   -1.37 2689 |   -0.60 2198 |   -8.98 2174 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Jaela Smith               =  -1.98      133  |   -0.95 2379 |   -1.03 2548 |  -29.53 3029 |  Alcorn
2602  Tuana Coskun              =  -1.98      266  |   -1.57 2795 |   -0.41 2031 |   -8.40 2131 |  East Carolina
2603  Dylande Innocent          =  -1.98      106  |   -0.17 1680 |   -1.81 2951 |  -23.80 2883 |  Presbyterian
2604  Londyn Walker             =  -1.98      186  |   -1.32 2663 |   -0.66 2243 |  -18.91 2702 |  Alabama St.
2605  Emily VanTimmeren         =  -1.98      164  |   -1.14 2524 |   -0.85 2407 |  -13.07 2424 |  Western Mich.
2606  Kyra Taylor               =  -1.99       98  |   -1.92 2938 |   -0.06 1643 |  -16.55 2612 |  Winthrop
2607  Azjah Reeves              =  -1.99      175  |   -0.89 2350 |   -1.09 2592 |  -19.84 2745 |  Presbyterian
2608  Shaila Forman             =  -1.99      221  |   -0.85 2311 |   -1.15 2633 |  -16.08 2591 |  Lamar University
2609  Acacia Hayes              =  -2.00      218  |   -1.52 2776 |   -0.49 2087 |  -22.48 2847 |  Utah St.
2610  Sarah Baker               =  -2.01      178  |   -1.37 2687 |   -0.63 2223 |   -9.91 2230 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Maggie Hartwig            =  -2.01       92  |   -0.84 2307 |   -1.17 2649 |  -19.27 2716 |  South Dakota St.
2612  Atreonia Garner           =  -2.01      110  |   -1.64 2821 |   -0.37 1983 |  -22.14 2827 |  Little Rock
2613  Ciona Wells               =  -2.01      199  |   -1.78 2884 |   -0.23 1820 |  -15.42 2556 |  North Dakota
2614  Comari Mitchell           =  -2.01      149  |   -2.36 3065 |   +0.35 1206 |   -9.39 2201 |  Hofstra
2615  Laura Di Stefano          =  -2.02      141  |   -2.04 2976 |   +0.02 1555 |   +3.68 1178 |  Tulsa
2616  Nalah Smith               =  -2.02      189  |   -1.75 2866 |   -0.27 1869 |  -12.06 2363 |  Brown
2617  Jesslynn Jalomo           =  -2.02      172  |   -0.92 2364 |   -1.10 2597 |  -17.05 2627 |  UTRGV
2618  Karen Nimo                =  -2.02      311  |   -1.28 2646 |   -0.74 2310 |  -20.78 2777 |  Coppin St.
2619  Jawelle Daquin            =  -2.03      155  |   -1.84 2909 |   -0.19 1770 |  -27.37 2983 |  Central Mich.
2620  Fleur Gamal               =  -2.03      195  |   -1.47 2750 |   -0.56 2148 |  -15.02 2535 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Katie Criswell            =  -2.03      218  |   -1.15 2529 |   -0.88 2429 |  -12.99 2418 |  Belmont
2622  Evelini Smith             =  -2.03      151  |   +0.10 1422 |   -2.13 3020 |   -8.21 2114 |  Oregon St.
2623  Jayleen Jones             =  -2.04      260  |   -0.59 2107 |   -1.45 2802 |  -21.13 2794 |  Coppin St.
2624  Olivia Poulivaati         =  -2.04      265  |   -0.48 1995 |   -1.56 2864 |  -13.26 2438 |  Nevada
2625  Yasmeen Brightwell        =  -2.04      119  |   -1.03 2444 |   -1.01 2529 |  -24.06 2892 |  Presbyterian
2626  Skyla Mastronardi         =  -2.04      127  |   -1.18 2563 |   -0.86 2417 |  -10.02 2235 |  William & Mary
2627  Kimora Fagan              =  -2.04      101  |   -0.41 1925 |   -1.64 2895 |  -21.39 2804 |  Kansas City
2628  Karson Martin             =  -2.04      390  |   -0.70 2202 |   -1.34 2746 |   -7.59 2058 |  Tennessee Tech
2629  Ashley Childers           =  -2.05      175  |   -0.99 2416 |   -1.05 2563 |  -11.07 2299 |  Cornell
2630  Paige Lofing              =  -2.05      191  |   -0.52 2037 |   -1.53 2845 |  -12.17 2372 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Tove Caesar               =  -2.05      259  |   -0.48 1994 |   -1.57 2869 |  -20.58 2771 |  Houston Christian
2632  Adriana Blazquez          =  -2.05      271  |   -0.85 2312 |   -1.21 2673 |  -10.55 2269 |  SIUE
2633  Reneyia Pickering         =  -2.06      223  |   -0.58 2093 |   -1.48 2821 |  -11.20 2309 |  Lafayette
2634  Deniya Thornton           =  -2.06      210  |   -1.77 2876 |   -0.29 1890 |  -33.39 3070 |  Southern U.
2635  Da'Naya Ross              =  -2.06      351  |   +0.14 1390 |   -2.20 3037 |  -20.06 2753 |  Grambling
2636  Kenedie Haruna            =  -2.06      196  |   -1.40 2702 |   -0.66 2245 |  -19.72 2744 |  Niagara
2637  Elliott Jessup            =  -2.06      131  |   -1.36 2680 |   -0.70 2276 |  -20.36 2764 |  Alabama St.
2638  Kyra Webb                 =  -2.06      152  |   -1.80 2893 |   -0.26 1857 |  -12.40 2382 |  Hawaii
2639  Hannah Smith              =  -2.06      284  |   -0.32 1833 |   -1.74 2929 |  -12.91 2412 |  Troy
2640  Hayley Johnson            =  -2.06       88  |   -1.67 2835 |   -0.39 2003 |  -22.48 2846 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Jarius Powers             =  -2.06      211  |   -1.93 2939 |   -0.13 1704 |  -14.59 2502 |  Lindenwood
2642  Ava Stoller               =  -2.06      377  |   -1.02 2437 |   -1.04 2552 |  -17.59 2650 |  Eastern Ill.
2643  Gia Powell                =  -2.06      284  |   -1.32 2664 |   -0.74 2309 |   -7.72 2068 |  Brown
2644  Janavia Gage              =  -2.06      119  |   -2.00 2963 |   -0.07 1644 |  -14.18 2478 |  Charlotte
2645  Nandinkhusel Nyamjav      =  -2.07      294  |   +0.12 1408 |   -2.18 3031 |  -14.85 2520 |  Tennessee St.
2646  Olivia Smith              =  -2.07      333  |   -0.48 1996 |   -1.59 2880 |  -14.59 2501 |  UT Martin
2647  Shun'teria Anumele        =  -2.08      117  |   -1.34 2672 |   -0.74 2311 |  -24.60 2912 |  Alabama A&M
2648  Hannah Wallace            =  -2.08      127  |   -1.45 2737 |   -0.63 2221 |  -16.67 2616 |  Sam Houston
2649  Aaliyah Grant             =  -2.09      241  |   -1.75 2868 |   -0.33 1941 |  -26.63 2965 |  N.C. Central
2650  Julia Webster             =  -2.09      178  |   -1.27 2633 |   -0.82 2378 |  -20.28 2760 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Brooke Paquette           =  -2.09      247  |   -1.10 2497 |   -0.99 2509 |  -18.57 2688 |  Stonehill
2652  Ashantay Noble            =  -2.09      193  |   -2.18 3024 |   +0.09 1480 |  -17.47 2644 |  Queens (NC)
2653  Maddie Kiper              =  -2.09      105  |   -2.21 3040 |   +0.12 1447 |  -24.27 2900 |  Kent St.
2654  Kristen Johnson           =  -2.09      183  |   -0.86 2321 |   -1.24 2689 |  -18.78 2696 |  Florida A&M
2655  Saoirse Smart             =  -2.10       99  |   -1.41 2708 |   -0.69 2269 |  -25.34 2934 |  Presbyterian
2656  Avril Smith               =  -2.10      255  |   -0.40 1919 |   -1.70 2913 |  -12.55 2396 |  Omaha
2657  Savannah Rowland          =  -2.10      158  |   -1.62 2813 |   -0.48 2076 |  -31.41 3054 |  Bellarmine
2658  Charlese McClendon        =  -2.10      167  |   -1.35 2675 |   -0.76 2327 |  -19.62 2739 |  Alabama St.
2659  Abby Eller                =  -2.10      119  |   -1.66 2831 |   -0.44 2049 |  -21.45 2806 |  Wofford
2660  Arene Iyekekpolor         =  -2.11      110  |   -1.09 2488 |   -1.01 2532 |  -30.74 3045 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Raegan Starks             =  -2.11      268  |   -0.99 2418 |   -1.12 2614 |  -13.09 2426 |  Tennessee St.
2662  Shiloh Kalenga            =  -2.11      240  |   -0.30 1811 |   -1.81 2952 |  -18.31 2677 |  Kansas City
2663  Taniya Lawson             =  -2.13      210  |   -1.90 2933 |   -0.23 1819 |  -33.05 3069 |  Southern U.
2664  Kyera Thornsbury          =  -2.13      201  |   -0.55 2059 |   -1.59 2876 |  -12.76 2409 |  Jacksonville St.
2665  Olivia Johnson            =  -2.13      148  |   -2.19 3029 |   +0.05 1520 |  -18.49 2682 |  UNC Asheville
2666  Lauren Gerken             =  -2.14      302  |   -0.39 1903 |   -1.75 2936 |   -6.26 1952 |  Bowling Green
2667  Maddy Rendall             =  -2.14       97  |   -0.11 1622 |   -2.03 2997 |  -17.40 2641 |  West Florida
2668  Maddie Vejsicky           =  -2.14      242  |   -0.76 2246 |   -1.38 2764 |  -14.42 2495 |  Valparaiso
2669  Gianna Nichols            =  -2.14      254  |   -0.32 1834 |   -1.82 2955 |  -16.37 2601 |  Le Moyne
2670  Sidney Smith              =  -2.15      142  |   -0.56 2065 |   -1.59 2879 |  -14.80 2516 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Falon Bedke               =  -2.15       92  |   -2.46 3075 |   +0.31 1240 |   -8.29 2121 |  Chattanooga
2672  Draya Wacker              =  -2.15      111  |   -0.41 1926 |   -1.74 2931 |  -11.57 2335 |  Weber St.
2673  Elise Jaeger              =  -2.16      268  |   -0.57 2087 |   -1.58 2875 |  -19.61 2736 |  UNI
2674  Mydrea Moore              =  -2.16      228  |   -1.84 2910 |   -0.32 1920 |  -19.56 2734 |  CSU Bakersfield
2675  Lakresha Edwards          =  -2.16      357  |   -1.37 2683 |   -0.80 2359 |   -1.59 1599 |  Fordham
2676  Adlee Blacklock           =  -2.17      321  |   -0.73 2223 |   -1.43 2793 |  -12.63 2401 |  San Jose St.
2677  Riley Talbert             =  -2.17      248  |   -0.62 2126 |   -1.54 2855 |  -14.68 2510 |  Kennesaw St.
2678  Summer Henderson          =  -2.17       96  |   -1.69 2840 |   -0.48 2084 |  -20.85 2779 |  Winthrop
2679  Lily Esparza              =  -2.17      108  |   -1.21 2596 |   -0.96 2488 |  -26.99 2974 |  Denver
2680  Madisyn Moore-Nicholson   =  -2.17      158  |   -1.29 2652 |   -0.88 2431 |  -15.11 2541 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Nevaeh Dickman            =  -2.18      407  |   -0.99 2414 |   -1.19 2665 |  -17.49 2645 |  Eastern Ill.
2682  Sophie Alexander          =  -2.18       94  |   -2.04 2975 |   -0.14 1716 |  -13.89 2469 |  Bowling Green
2683  Ava Sollenne              =  -2.18      103  |   -1.24 2614 |   -0.94 2467 |  -17.49 2646 |  Quinnipiac
2684  Asiah Baxter              =  -2.18      160  |   -1.27 2636 |   -0.91 2447 |  -12.65 2402 |  Ohio
2685  Ne'vaeh Buntley           =  -2.19      204  |   -0.49 2001 |   -1.70 2912 |  -15.98 2581 |  Jackson St.
2686  Cadence Dykstra           =  -2.19      277  |   -2.14 3006 |   -0.05 1629 |  -14.56 2500 |  Lindenwood
2687  Jordyn Coleman            =  -2.19      113  |   -1.44 2725 |   -0.75 2322 |  -18.78 2697 |  Delaware
2688  Persais Williams          =  -2.21      182  |   -1.44 2727 |   -0.77 2338 |  -20.46 2768 |  Florida A&M
2689  Kaliya Perry              =  -2.21      266  |   -0.92 2363 |   -1.29 2714 |  -20.93 2785 |  UMES
2690  Sumayah McIntosh          =  -2.21      117  |   -2.04 2980 |   -0.17 1750 |  -23.97 2890 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Alia Cordone              =  -2.21      101  |   -2.08 2994 |   -0.14 1712 |  -10.21 2247 |  New Hampshire
2692  Teresa Kiewiet            =  -2.21      170  |   -1.67 2834 |   -0.54 2134 |  -15.19 2544 |  Lafayette
2693  Carla Subirats            =  -2.21      226  |   -2.25 3044 |   +0.04 1539 |   -7.07 2016 |  UMass Lowell
2694  Kristen Kelly             =  -2.22      312  |   -1.58 2798 |   -0.64 2230 |  -19.30 2719 |  Merrimack
2695  Favour Anyaele            =  -2.22      207  |   -2.15 3010 |   -0.07 1652 |  -18.80 2698 |  Stetson
2696  Ane Valle                 =  -2.22      284  |   -1.85 2920 |   -0.37 1984 |  -12.08 2367 |  FDU
2697  Laura Vera Ramirez        =  -2.22      321  |   -1.53 2784 |   -0.69 2264 |   -9.69 2218 |  New Haven
2698  Mariah Hardy              =  -2.23      154  |   -1.58 2800 |   -0.65 2234 |  -10.83 2286 |  Bucknell
2699  Paris Bass                =  -2.23      125  |   -1.99 2961 |   -0.24 1827 |  -24.59 2911 |  Chicago St.
2700  Kiara Williams            =  -2.23      215  |   -1.24 2615 |   -0.99 2513 |  -14.09 2476 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Ana Oliveira Dias         =  -2.23      204  |   -0.67 2177 |   -1.56 2863 |  -20.14 2755 |  Georgia St.
2702  Kyori Lloyd               =  -2.24      113  |   -1.48 2754 |   -0.76 2330 |  -23.22 2865 |  UC Riverside
2703  Mariah Jones              =  -2.24      125  |   -0.89 2349 |   -1.35 2748 |  -27.28 2981 |  Delaware St.
2704  Ava Black                 =  -2.24      316  |   -1.04 2445 |   -1.20 2671 |  -17.51 2647 |  Penn St.
2705  Kamryn McLaurin           =  -2.24      215  |   -1.84 2912 |   -0.40 2018 |  -22.01 2820 |  UTRGV
2706  Venla Ulander             =  -2.25      186  |   -1.61 2810 |   -0.64 2227 |  -15.10 2540 |  North Ala.
2707  Sophie Chard Peloquin     =  -2.25       93  |   -0.23 1738 |   -2.02 2993 |  -26.32 2959 |  UT Martin
2708  Chasity Wilson            =  -2.25      191  |   -1.39 2697 |   -0.86 2415 |  -25.14 2930 |  UMES
2709  Sana'a Garrett            =  -2.25      218  |   -1.42 2713 |   -0.84 2392 |  -17.17 2637 |  Norfolk St.
2710  Mia Jordan                =  -2.26      167  |   -1.80 2894 |   -0.45 2061 |  -13.15 2433 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Jakyra Jackson            =  -2.26      209  |   -0.79 2264 |   -1.47 2819 |  -24.14 2896 |  Ark.-Pine Bluff
2712  Ava Thomas                =  -2.26      200  |   -0.59 2106 |   -1.67 2905 |  -13.48 2450 |  Quinnipiac
2713  Jayda Maves               =  -2.26      261  |   -1.80 2890 |   -0.46 2067 |  -14.67 2508 |  North Dakota
2714  Dezuray McGill            =  -2.26      157  |   -1.63 2815 |   -0.63 2224 |  -12.20 2377 |  North Florida
2715  Miracle Akpotayobo        =  -2.26       87  |   -1.73 2859 |   -0.53 2125 |  -31.18 3051 |  Alabama A&M
2716  McKayla Miller            =  -2.26      252  |   -1.18 2569 |   -1.08 2584 |  -17.67 2653 |  Lipscomb
2717  Avery Simmons             =  -2.27      105  |   -0.74 2229 |   -1.53 2844 |  -14.31 2482 |  Loyola Maryland
2718  Alexa Hocevar             =  -2.27      270  |   -0.69 2187 |   -1.58 2874 |   -4.73 1835 |  Cleveland St.
2719  Maya Summerville          =  -2.27      128  |   -1.76 2871 |   -0.51 2107 |  -13.43 2447 |  Northeastern
2720  Ryan Davis                =  -2.27      164  |   -0.97 2403 |   -1.30 2720 |  -19.35 2724 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Imani Warren              =  -2.27      238  |   -1.83 2902 |   -0.45 2055 |   -4.78 1839 |  UTEP
2722  Kailey Kalet              =  -2.27      172  |   -0.96 2390 |   -1.31 2728 |   -8.75 2154 |  Loyola Maryland
2723  Madison Watts             =  -2.27      236  |   -1.29 2649 |   -0.99 2510 |  -25.37 2935 |  Northern Ariz.
2724  Sophie Buzzard            =  -2.27      237  |   -1.17 2556 |   -1.11 2604 |   -5.22 1871 |  Seattle U
2725  Voldie Basana             =  -2.28      143  |   -1.95 2946 |   -0.33 1929 |  -15.50 2559 |  Providence
2726  Stella Sgro               =  -2.28      128  |   -1.86 2923 |   -0.42 2039 |  -33.41 3071 |  Wagner
2727  Kailani Lindsey           =  -2.28      197  |   -1.28 2642 |   -1.00 2524 |   -7.50 2051 |  Eastern Ky.
2728  Hailey Smith              =  -2.28      218  |   -1.45 2739 |   -0.82 2383 |  -13.77 2463 |  IU Indy
2729  Molly Corcoran            =  -2.28      105  |   -0.54 2056 |   -1.74 2927 |  -20.04 2751 |  Colgate
2730  Josefine Enander          =  -2.28      197  |   -0.90 2352 |   -1.38 2767 |  -13.26 2439 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Tyla Heard                =  -2.28      284  |   -1.50 2770 |   -0.78 2348 |  -15.44 2557 |  Akron
2732  Arissa Jenkins            =  -2.29       97  |   -1.05 2456 |   -1.24 2692 |  -22.14 2828 |  Kennesaw St.
2733  Simran Williams           =  -2.29      108  |   -1.77 2879 |   -0.52 2112 |  -37.44 3103 |  Morgan St.
2734  Mariah Knight             =  -2.30      151  |   -1.39 2701 |   -0.90 2441 |  -27.35 2982 |  Georgia St.
2735  Kylani Rookstool          =  -2.30      370  |   -0.25 1753 |   -2.05 3001 |  -16.96 2625 |  Utah St.
2736  Jade Hamilton-Gill        =  -2.30      160  |   -1.07 2480 |   -1.23 2686 |  -30.09 3038 |  Chicago St.
2737  Madison Johnson           =  -2.30      197  |   -2.05 2983 |   -0.26 1852 |  -23.92 2887 |  CSU Bakersfield
2738  Jaida Cameron             =  -2.32      181  |   -1.05 2465 |   -1.26 2701 |  -22.64 2849 |  UMES
2739  ALEX.CROUSE               =  -2.32      202  |   -0.82 2291 |   -1.50 2835 |  -14.40 2492 |  SFA
2740  Stella Allison            =  -2.32      257  |   -2.20 3033 |   -0.12 1700 |  -21.96 2818 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Alyssa Bowen              =  -2.33      143  |   -0.91 2357 |   -1.42 2785 |  -19.58 2735 |  Utah Tech
2742  Madison Butcher           =  -2.33      116  |   -1.38 2691 |   -0.95 2480 |  -29.81 3032 |  Cal Poly
2743  Kendall Sneed             =  -2.33      248  |   -1.22 2603 |   -1.11 2608 |   -9.60 2211 |  East Carolina
2744  Eryn McKinzie             =  -2.34      204  |   -1.08 2482 |   -1.26 2698 |  -29.19 3024 |  Southeastern La.
2745  Kyleigh Brown             =  -2.34      326  |   -0.39 1911 |   -1.94 2978 |  -17.15 2633 |  Portland St.
2746  Jada Bates                =  -2.34      238  |   -1.17 2557 |   -1.17 2652 |  -14.14 2477 |  N.C. A&T
2747  Gemma Wichmann            =  -2.34      208  |   -1.75 2864 |   -0.59 2182 |  -14.71 2512 |  Loyola Chicago
2748  Iriona Gravley            =  -2.34      157  |   -0.93 2372 |   -1.41 2778 |  -24.68 2916 |  FDU
2749  Tanavia Turpin            =  -2.34      303  |   -2.00 2966 |   -0.34 1952 |  -11.78 2345 |  New Haven
2750  Sille-Liis Mölder         =  -2.34      152  |   -1.55 2788 |   -0.79 2355 |  -17.89 2663 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Braelynn Barnett          =  -2.34      125  |   -1.41 2710 |   -0.94 2462 |  -11.06 2298 |  San Diego
2752  Kendall Dykstra           =  -2.34      190  |   -0.78 2259 |   -1.56 2867 |  -16.05 2586 |  Utah Tech
2753  Naima Diawara             =  -2.34      255  |   -1.14 2527 |   -1.20 2669 |   -7.34 2038 |  Detroit Mercy
2754  Simone Lewis              =  -2.35      118  |   -1.03 2440 |   -1.32 2735 |  -19.12 2710 |  Holy Cross
2755  Sumer Lee                 =  -2.35      199  |   -1.16 2545 |   -1.19 2667 |  -22.18 2833 |  Cal Poly
2756  Alexa Washington          =  -2.35      213  |   -1.30 2656 |   -1.05 2557 |   -7.96 2093 |  North Florida
2757  Cristen Carter            =  -2.35      229  |   -1.83 2906 |   -0.52 2114 |  -22.05 2822 |  Penn St.
2758  Claire Gregwer            =  -2.35      357  |   -0.84 2306 |   -1.51 2838 |   -4.92 1850 |  Purdue Fort Wayne
2759  Dariasia Pitts            =  -2.35      212  |   -2.06 2989 |   -0.30 1900 |  -17.41 2642 |  UNC Asheville
2760  Natiah Nelson             =  -2.36      233  |   -1.52 2780 |   -0.83 2389 |   -7.95 2091 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Liz Udeze                 =  -2.36      138  |   -0.10 1618 |   -2.25 3046 |  -17.34 2639 |  Hawaii
2762  Irene Asensio Mañosa      =  -2.36      116  |   -1.45 2736 |   -0.91 2444 |  -17.57 2649 |  Ohio
2763  Amarah Streiff            =  -2.36      225  |   -0.85 2318 |   -1.51 2836 |  -14.31 2483 |  Colgate
2764  Elle Snyder               =  -2.36      253  |   -2.29 3053 |   -0.07 1649 |  -12.20 2375 |  Quinnipiac
2765  Anistan Leu               =  -2.36      170  |   -1.41 2711 |   -0.95 2476 |  -16.09 2593 |  Omaha
2766  Lily Deng Lual            =  -2.37      104  |   -1.91 2934 |   -0.46 2065 |  -36.58 3098 |  Niagara
2767  Kambili Nelson            =  -2.37      122  |   -1.07 2478 |   -1.30 2724 |  -25.77 2944 |  Mississippi Val.
2768  Ysabella Von Seipler      =  -2.37      148  |   -0.83 2298 |   -1.54 2852 |  -28.66 3012 |  Cal Poly
2769  Dianna Blake              =  -2.38      169  |   -1.85 2915 |   -0.53 2120 |  -34.95 3086 |  N.C. Central
2770  Avani Tella               =  -2.38      179  |   -2.92 3116 |   +0.54 1023 |   -4.91 1849 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Suzane Wembandjonga       =  -2.38       91  |   -1.29 2648 |   -1.09 2590 |  -26.72 2967 |  Canisius
2772  Oliwia Pelka              =  -2.38      268  |   -0.65 2158 |   -1.72 2923 |  -15.49 2558 |  Eastern Mich.
2773  Kailee Beaudion-Foliaki   =  -2.38      201  |   -0.31 1814 |   -2.07 3002 |   -8.10 2109 |  Northeastern
2774  Kate Donovan              =  -2.38      216  |   -1.45 2741 |   -0.92 2453 |   -4.07 1784 |  NJIT
2775  Peyton Wohlford           =  -2.38      140  |   -1.47 2751 |   -0.91 2449 |  -19.26 2715 |  Wyoming
2776  Delora Pricop             =  -2.39      102  |   -0.71 2213 |   -1.67 2906 |  -35.57 3090 |  Northwestern St.
2777  Amaris Timmons            =  -2.39      107  |   -1.47 2745 |   -0.92 2452 |  -15.54 2560 |  Purdue Fort Wayne
2778  Hana Abdel Aal            =  -2.39      176  |   -0.91 2359 |   -1.48 2822 |  -28.64 3011 |  Bellarmine
2779  Haylie Adamski            =  -2.40      272  |   -1.79 2887 |   -0.61 2202 |  -11.96 2357 |  Lafayette
2780  Bella Edwards             =  -2.40       91  |   -0.90 2353 |   -1.50 2834 |  -25.02 2926 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Haley Poser               =  -2.40      251  |   -1.25 2618 |   -1.15 2635 |  -12.09 2368 |  Lafayette
2782  Gracie Kelsey             =  -2.41      204  |   -0.08 1599 |   -2.33 3060 |  -12.95 2415 |  New Mexico
2783  Kyla Hayes                =  -2.41      229  |   -0.38 1896 |   -2.03 2996 |   -5.22 1870 |  St. Bonaventure
2784  Dresha Moore              =  -2.42      256  |   -1.19 2577 |   -1.22 2678 |  -20.31 2762 |  CSU Bakersfield
2785  Taylor Swanson            =  -2.42      174  |   -1.75 2870 |   -0.66 2249 |  -19.69 2742 |  UC Riverside
2786  Isys Dunphy               =  -2.42      114  |   -1.40 2707 |   -1.01 2534 |  -22.94 2856 |  Central Conn. St.
2787  Erica Hall                =  -2.42      234  |   -0.49 2004 |   -1.94 2974 |  -11.93 2354 |  Mercyhurst
2788  Lila Posthuma             =  -2.43      228  |   -0.75 2234 |   -1.68 2908 |   -8.57 2141 |  Bradley
2789  Celina Vilcinskas         =  -2.44      172  |   -2.49 3080 |   +0.05 1521 |  -26.11 2954 |  Charleston So.
2790  Mireia Mustaros           =  -2.45      297  |   -1.45 2740 |   -1.00 2523 |  -21.46 2807 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Lilly Amor                =  -2.45      279  |   +0.55 1075 |   -3.00 3119 |   -5.16 1862 |  San Diego
2792  Aretha Linger             =  -2.46      226  |   -0.99 2420 |   -1.46 2809 |  -20.05 2752 |  Presbyterian
2793  Kailee Bransford          =  -2.46      169  |   -1.59 2803 |   -0.88 2423 |  -19.32 2720 |  Akron
2794  Kaitlyn Adams             =  -2.47      258  |   -1.49 2763 |   -0.98 2505 |  -34.09 3079 |  Texas Southern
2795  Shayla Cordis             =  -2.47      139  |   -1.11 2503 |   -1.36 2752 |  -28.45 3006 |  Northern Ariz.
2796  Lina Fimbo                =  -2.48      253  |   -1.13 2513 |   -1.35 2750 |  -23.67 2878 |  UTRGV
2797  Yazmin Edwards            =  -2.48      148  |   -2.51 3083 |   +0.02 1553 |  -11.00 2291 |  UMass Lowell
2798  Taylor Donaldson          =  -2.49      241  |   -1.20 2581 |   -1.29 2713 |  -16.63 2615 |  Wyoming
2799  Lauren Hillesheim         =  -2.49       96  |   -0.37 1886 |   -2.12 3017 |  -25.72 2941 |  North Dakota
2800  Candela Garcia-Escribano  =  -2.50      301  |   -2.75 3099 |   +0.25 1299 |  -17.73 2656 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Nyodie Guerard            =  -2.50      294  |   -2.50 3081 |   +0.00 1585 |  -26.54 2961 |  Mount St. Mary's
2802  Hillary Offing            =  -2.50      170  |   -1.09 2489 |   -1.41 2781 |  -16.82 2621 |  Valparaiso
2803  Jolie Mantz               =  -2.51      208  |   -1.97 2953 |   -0.53 2124 |  -19.36 2727 |  South Alabama
2804  Lanae Riley               =  -2.51      289  |   -0.40 1915 |   -2.11 3015 |  -17.08 2629 |  Morehead St.
2805  Payton Dunbar             =  -2.51      214  |   -0.66 2168 |   -1.85 2959 |  -11.87 2351 |  Providence
2806  Giselle Dogan             =  -2.51      132  |   -1.05 2457 |   -1.47 2813 |  -19.34 2723 |  SIUE
2807  Jade Brown                =  -2.52      201  |   -2.38 3068 |   -0.13 1707 |  -14.87 2521 |  Omaha
2808  Chazlyn Dettor            =  -2.52      183  |   -1.07 2477 |   -1.45 2804 |  -23.59 2874 |  UTRGV
2809  Victoria Baker            =  -2.52      342  |   -0.78 2255 |   -1.74 2933 |  -15.90 2579 |  Denver
2810  Sydney Pettis             =  -2.53      109  |   -1.71 2852 |   -0.82 2380 |  -42.82 3124 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Emmanuelle Broude         =  -2.53      153  |   -1.42 2715 |   -1.12 2609 |  -21.09 2792 |  Wofford
2812  Tyler Jones               =  -2.54      175  |   -1.05 2462 |   -1.49 2825 |  -24.26 2899 |  UT Martin
2813  Teniesha Clarke           =  -2.54      182  |   -1.05 2453 |   -1.50 2831 |  -19.01 2708 |  Akron
2814  London Harris             =  -2.54      167  |   -1.49 2765 |   -1.05 2562 |  -17.64 2652 |  North Dakota
2815  Sara Basaran              =  -2.54      274  |   -1.05 2463 |   -1.49 2830 |  -22.44 2844 |  Northern Ky.
2816  Myla Benton               =  -2.55      125  |   -0.95 2386 |   -1.60 2882 |  -10.53 2264 |  Temple
2817  Danyelle London           =  -2.55       94  |   -1.63 2817 |   -0.92 2451 |  -10.51 2263 |  UIC
2818  Tre'Miyah Berry           =  -2.55      152  |   -1.91 2935 |   -0.64 2229 |  -19.52 2733 |  UNC Asheville
2819  Simone Pugh-Greaves       =  -2.55      100  |   -2.34 3059 |   -0.22 1803 |  -24.61 2913 |  New Haven
2820  Jailyn Williams           =  -2.56      260  |   -2.10 2998 |   -0.45 2058 |   -5.21 1868 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Tyra Taylor               =  -2.56      222  |   -1.44 2731 |   -1.12 2610 |  -23.34 2869 |  Ark.-Pine Bluff
2822  Aitana Rosello Lopez      =  -2.56       91  |   -1.42 2718 |   -1.14 2628 |  -30.12 3039 |  Utah St.
2823  Remy Hearn                =  -2.56      195  |   -1.70 2849 |   -0.86 2416 |  -26.74 2969 |  Houston Christian
2824  Ana Milanovic             =  -2.57      138  |   -1.80 2896 |   -0.76 2332 |  -11.07 2300 |  LMU (CA)
2825  Teagan Colvin             =  -2.57      319  |   -1.33 2668 |   -1.23 2684 |  -18.08 2669 |  Portland St.
2826  Peyton Olufson            =  -2.57      116  |   -0.78 2263 |   -1.79 2949 |  -10.35 2252 |  Saint Louis
2827  Niveya Henley             =  -2.58      202  |   -0.29 1787 |   -2.29 3052 |  -19.63 2740 |  Saint Mary's (CA)
2828  Hannah Fields             =  -2.59      262  |   -1.65 2825 |   -0.94 2463 |  -22.97 2857 |  Houston Christian
2829  Frode Flos van der Schans =  -2.59      116  |   -2.20 3032 |   -0.39 2005 |  -19.61 2737 |  FIU
2830  Nisaa Muhammad            =  -2.59      119  |   -1.54 2785 |   -1.05 2558 |  -13.03 2423 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Tahjae Hawes              =  -2.59      141  |   -0.86 2326 |   -1.73 2925 |  -13.25 2437 |  Bethune-Cookman
2832  Sol Depetris              =  -2.60      162  |   -0.22 1731 |   -2.39 3070 |  -15.31 2550 |  Bowling Green
2833  Mya Mayberry              =  -2.61      110  |   -1.17 2562 |   -1.43 2792 |  -19.42 2729 |  North Florida
2834  Sydney Piekny             =  -2.61      231  |   -0.86 2323 |   -1.75 2937 |  -17.13 2632 |  North Dakota
2835  Summer Davis              =  -2.62      289  |   -1.77 2880 |   -0.84 2398 |  -23.80 2884 |  Central Mich.
2836  Carlota Rey Martinez      =  -2.63      108  |   -2.10 2995 |   -0.53 2119 |  -15.61 2564 |  Bradley
2837  Kendal Moxey              =  -2.63      215  |   -0.77 2254 |   -1.86 2963 |  -19.41 2728 |  Le Moyne
2838  Lauren Walker             =  -2.64      134  |   -1.15 2530 |   -1.49 2829 |  -25.16 2931 |  UNI
2839  Kylah Silver              =  -2.64      222  |   -2.03 2974 |   -0.60 2196 |   -9.96 2231 |  Providence
2840  Allia von Schlegell       =  -2.64      348  |   -0.95 2382 |   -1.69 2910 |  -12.55 2395 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Caroline Eaglin           =  -2.65      183  |   -1.62 2811 |   -1.03 2547 |  -24.66 2915 |  Northern Ky.
2842  Aliyah Collins            =  -2.65      270  |   -0.83 2297 |   -1.82 2954 |  -25.77 2945 |  Southeastern La.
2843  Amber Howard              =  -2.65      231  |   -1.17 2558 |   -1.49 2826 |  -21.88 2815 |  Coppin St.
2844  Praise Matthews           =  -2.66      120  |   -2.28 3048 |   -0.38 1994 |  -25.52 2939 |  Le Moyne
2845  Anna Rodgers              =  -2.66      234  |   -1.95 2945 |   -0.71 2289 |  -26.25 2957 |  Bellarmine
2846  CC Quigley                =  -2.67       99  |   -2.17 3019 |   -0.50 2101 |  -26.01 2951 |  Lipscomb
2847  Amira Ofunniyin           =  -2.68      154  |   -2.16 3014 |   -0.52 2113 |  -21.32 2801 |  Gardner-Webb
2848  Nicole Willardson         =  -2.68      206  |   -0.90 2351 |   -1.78 2946 |   -6.72 1987 |  Weber St.
2849  Johari Hall               =  -2.68      127  |   -0.97 2407 |   -1.71 2917 |  -20.60 2773 |  Lafayette
2850  Rylan Buschell            =  -2.68      224  |   -2.40 3071 |   -0.28 1883 |  -27.43 2986 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Iva Medugorac             =  -2.69      302  |   -1.66 2830 |   -1.03 2544 |  -21.27 2799 |  Charleston So.
2852  Laia Monclova             =  -2.69      354  |   -1.56 2793 |   -1.13 2620 |  -16.05 2589 |  Denver
2853  Aaliyah Broadus           =  -2.70      160  |   -1.58 2801 |   -1.12 2618 |  -11.20 2308 |  Wichita St.
2854  Kayla Martin              =  -2.71      205  |   -2.21 3035 |   -0.50 2100 |  -20.34 2763 |  Gardner-Webb
2855  Keanna Coburn             =  -2.71      154  |   -1.51 2772 |   -1.20 2672 |  -26.61 2964 |  Mississippi Val.
2856  Madison Bush-Lewis        =  -2.71      246  |   -2.61 3092 |   -0.10 1682 |  -11.47 2329 |  Winthrop
2857  Natalia Williams          =  -2.72      172  |   -0.36 1874 |   -2.36 3067 |  -13.01 2422 |  Indiana St.
2858  Meja Jägerskog            =  -2.72      111  |   -0.53 2047 |   -2.19 3035 |  -14.09 2474 |  Vermont
2859  Katarina Veljovic         =  -2.73      216  |   -1.45 2734 |   -1.28 2710 |  -27.40 2984 |  Niagara
2860  Konstantina Mantziori     =  -2.73      189  |   -1.42 2717 |   -1.31 2727 |  -18.48 2681 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Selenay Tanik             =  -2.75      299  |   -0.62 2121 |   -2.13 3021 |  -21.09 2791 |  Charleston So.
2862  Avary Brewer              =  -2.75       92  |   -1.80 2891 |   -0.96 2481 |  -30.98 3049 |  Samford
2863  Aloni Oliver              =  -2.76      137  |   -0.57 2088 |   -2.18 3033 |  -27.26 2980 |  CSU Bakersfield
2864  Zala Srot                 =  -2.76      222  |   -1.37 2684 |   -1.39 2774 |   -9.49 2208 |  Fordham
2865  Paris Locke               =  -2.76      235  |   -1.60 2806 |   -1.16 2644 |  -14.96 2529 |  N.C. A&T
2866  Laura Martinez            =  -2.76      206  |   -0.43 1937 |   -2.34 3061 |  -22.16 2829 |  McNeese
2867  Claudia Marina Gonzalez   =  -2.77      230  |   -1.16 2553 |   -1.60 2884 |  -22.16 2831 |  Merrimack
2868  Jamaria Freeman           =  -2.78      298  |   -2.01 2969 |   -0.76 2333 |  -15.89 2577 |  UNC Asheville
2869  Kendal Robinson           =  -2.78      168  |   -1.25 2617 |   -1.54 2849 |   -9.64 2214 |  Wichita St.
2870  Merit Innocent            =  -2.78      266  |   -0.29 1796 |   -2.49 3079 |  -25.87 2948 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Safiyah Sugapong          =  -2.79       96  |   -1.81 2898 |   -0.98 2503 |  -28.79 3015 |  Denver
2872  Nyah Hardy                =  -2.80      167  |   -2.00 2965 |   -0.80 2358 |  -24.62 2914 |  Eastern Ill.
2873  Avery Blue                =  -2.80      130  |   -1.98 2957 |   -0.81 2374 |  -36.13 3094 |  Wagner
2874  Evelyn Tounkara           =  -2.80      333  |   -1.24 2613 |   -1.56 2865 |  -16.40 2603 |  Saint Mary's (CA)
2875  Alexis Swillis            =  -2.81      282  |   -1.77 2878 |   -1.04 2551 |  -14.31 2481 |  Nevada
2876  Ava Smith                 =  -2.81      235  |   -1.19 2571 |   -1.63 2893 |  -15.35 2553 |  Utah Tech
2877  Anja Bukvic               =  -2.82      154  |   -1.00 2429 |   -1.82 2953 |  -12.49 2390 |  Northeastern
2878  Olivia Borsutzki          =  -2.83      252  |   -2.34 3062 |   -0.49 2089 |  -23.15 2863 |  Merrimack
2879  Eli Clark                 =  -2.83      259  |   -1.10 2496 |   -1.73 2926 |  -17.95 2665 |  Le Moyne
2880  Ebere Egbirika            =  -2.84      165  |   -1.23 2612 |   -1.61 2887 |  -27.62 2993 |  Saint Peter's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Maren McKenna             =  -2.84      106  |   -1.83 2905 |   -1.01 2533 |  -20.98 2788 |  Utah Valley
2882  Payton Miller             =  -2.86      261  |   -1.77 2875 |   -1.09 2586 |  -21.67 2812 |  Northwestern St.
2883  Mireia Jurado             =  -2.86      208  |   -1.12 2508 |   -1.74 2932 |  -14.98 2531 |  Loyola Chicago
2884  Jasmine Felton            =  -2.87      335  |   -0.76 2241 |   -2.11 3014 |  -15.15 2542 |  Campbell
2885  Sydney Postell            =  -2.87       93  |   -1.22 2600 |   -1.65 2899 |  -34.10 3080 |  Le Moyne
2886  Emerson Thompson          =  -2.87      215  |   -1.00 2427 |   -1.87 2965 |  -18.65 2689 |  Campbell
2887  Ebony Taylor-Smith        =  -2.87      226  |   -0.53 2049 |   -2.34 3062 |  -23.00 2858 |  Long Beach St.
2888  Lea Nadolny               =  -2.87      227  |   -2.61 3091 |   -0.27 1868 |  -16.16 2597 |  ULM
2889  Lauren Nelson             =  -2.87      125  |   -1.25 2619 |   -1.62 2892 |  -35.40 3087 |  Alcorn
2890  Yasmyn Palmer             =  -2.88      221  |   -1.40 2705 |   -1.47 2820 |  -24.41 2907 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Kaelyn Flowers            =  -2.88      254  |   -0.73 2220 |   -2.15 3025 |  -14.94 2527 |  Kennesaw St.
2892  Mikayla Taborn            =  -2.88      130  |   -1.88 2930 |   -1.00 2527 |  -22.86 2854 |  Campbell
2893  Morgan Boyd               =  -2.89      151  |   -0.37 1880 |   -2.52 3084 |  -24.79 2922 |  McNeese
2894  Erin Maguire              =  -2.89      178  |   -1.15 2543 |   -1.74 2928 |  -28.13 3002 |  UTRGV
2895  Samari Taylor             =  -2.90      318  |   -1.48 2753 |   -1.42 2784 |  -24.02 2891 |  Coppin St.
2896  Maria Kealy               =  -2.90      170  |   -0.61 2118 |   -2.29 3053 |  -16.46 2606 |  Quinnipiac
2897  Hailey Buckman            =  -2.91      344  |   -0.81 2285 |   -2.09 3010 |  -21.18 2795 |  Southeast Mo. St.
2898  Kayla Sullivan            =  -2.91      120  |   -0.92 2366 |   -1.99 2988 |  -23.94 2888 |  Kennesaw St.
2899  Dasia Hyams               =  -2.91      315  |   -1.23 2608 |   -1.68 2909 |  -21.65 2811 |  Houston Christian
2900  Emma Dasovich             =  -2.92      223  |   -1.45 2738 |   -1.46 2810 |  -27.91 2996 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aaliyah Smith             =  -2.92      256  |   -0.53 2046 |   -2.39 3073 |  -25.50 2938 |  Northern Ariz.
2902  Ella Meabon               =  -2.93      273  |   -2.13 3000 |   -0.80 2365 |  -14.67 2507 |  Colgate
2903  Asia Keels                =  -2.94      203  |   -1.88 2931 |   -1.05 2559 |  -19.04 2709 |  Norfolk St.
2904  Kalise Hill               =  -2.94      255  |   -0.45 1953 |   -2.49 3081 |  -23.55 2871 |  UMES
2905  Grace Okih                =  -2.94      122  |   -0.94 2376 |   -2.00 2990 |  -29.09 3021 |  Wright St.
2906  Sophia Priestley          =  -2.95      155  |   -1.85 2921 |   -1.10 2599 |  -31.85 3060 |  Wagner
2907  Janiya Murphy             =  -2.96      132  |   -1.91 2936 |   -1.05 2555 |  -33.78 3075 |  Prairie View
2908  Savannah Davis            =  -2.96      349  |   -0.38 1902 |   -2.58 3091 |  -10.40 2255 |  Tennessee Tech
2909  Solene Jackson            =  -2.97      119  |   -2.31 3056 |   -0.65 2238 |  -22.18 2832 |  Jacksonville St.
2910  Corniya Clay              =  -2.97      204  |   -1.13 2514 |   -1.85 2957 |  -17.21 2638 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Anaja Hall                =  -2.99      117  |   -2.18 3022 |   -0.81 2373 |  -47.36 3133 |  Southern U.
2912  LeAire Nicks              =  -2.99      125  |   -2.19 3026 |   -0.81 2369 |  -25.67 2940 |  Norfolk St.
2913  Mercy Lasu                =  -3.00      110  |   -2.03 2973 |   -0.97 2495 |  -38.29 3106 |  Morgan St.
2914  Abby Price                =  -3.00      221  |   -2.02 2971 |   -0.98 2501 |  -19.45 2731 |  Maine
2915  Elena Bertrand            =  -3.02      153  |   -2.13 3004 |   -0.88 2427 |  -21.22 2798 |  Lipscomb
2916  Tacko Sy                  =  -3.02      114  |   -1.69 2845 |   -1.33 2739 |  -39.88 3116 |  Bellarmine
2917  Jade Campbell             =  -3.02      131  |   -1.60 2807 |   -1.42 2786 |  -36.62 3099 |  Niagara
2918  Kayten Donley             =  -3.03      415  |   -0.69 2188 |   -2.34 3064 |  -18.20 2673 |  Oral Roberts
2919  Avery Kelley              =  -3.03      319  |   -1.06 2469 |   -1.97 2983 |  -19.65 2741 |  Evansville
2920  Kiyla Fowler              =  -3.03      208  |   -1.06 2473 |   -1.97 2982 |  -27.23 2978 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Noemi Arvai               =  -3.04      296  |   -1.67 2832 |   -1.37 2760 |  -22.45 2845 |  Long Beach St.
2922  Corynne Hauser            =  -3.05      156  |   -0.90 2355 |   -2.15 3026 |  -18.65 2690 |  Kent St.
2923  Phoena Dadson             =  -3.06      111  |   -1.83 2903 |   -1.23 2687 |  -35.66 3091 |  Stonehill
2924  Ella Wedin                =  -3.06      190  |   -1.48 2758 |   -1.58 2873 |  -22.29 2837 |  Saint Mary's (CA)
2925  Daniella Matus            =  -3.07      130  |   -1.11 2507 |   -1.96 2981 |  -20.50 2769 |  Delaware
2926  Olivia Alvarez            =  -3.08      386  |   -1.99 2958 |   -1.09 2593 |  -12.99 2417 |  Maine
2927  Leekaya Burke Perryman    =  -3.09      103  |   -1.39 2698 |   -1.70 2914 |  -30.66 3044 |  Omaha
2928  Kati Ollilainen           =  -3.10      301  |   -2.78 3102 |   -0.32 1924 |  -15.63 2565 |  Wyoming
2929  Terren Coffil             =  -3.10      307  |   -1.01 2430 |   -2.09 3009 |  -18.53 2686 |  South Alabama
2930  Valentina Vrcan           =  -3.10      245  |   -1.22 2597 |   -1.88 2967 |  -14.67 2506 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Marianah Achol            =  -3.10      248  |   -1.56 2792 |   -1.54 2856 |  -36.92 3100 |  Texas Southern
2932  Alecia Doyle              =  -3.10      245  |   -1.98 2954 |   -1.13 2623 |  -11.30 2318 |  NIU
2933  Ruzgar Christina Boyle    =  -3.10      113  |   -1.84 2911 |   -1.26 2700 |  -20.90 2782 |  Manhattan
2934  Noelle Hubert             =  -3.11      307  |   -2.05 2982 |   -1.06 2567 |  -23.23 2866 |  Northern Ky.
2935  Tocarra Johnson           =  -3.11      105  |   -2.02 2972 |   -1.08 2585 |  -22.23 2835 |  Winthrop
2936  Talia Zurinskas           =  -3.11       93  |   -1.39 2700 |   -1.71 2919 |  -26.57 2963 |  Lafayette
2937  Mahogany Cottingham       =  -3.11      211  |   -3.20 3124 |   +0.09 1485 |  -27.03 2976 |  Delaware St.
2938  Ella Pelletier            =  -3.12      268  |   -0.89 2348 |   -2.23 3042 |  -21.02 2789 |  Stonehill
2939  Leah Bullard              =  -3.12      149  |   -2.27 3047 |   -0.85 2402 |  -30.79 3046 |  Northern Ariz.
2940  Amaya Shaw                =  -3.13      218  |   -1.79 2888 |   -1.33 2740 |  -20.03 2750 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Janessa Williams          =  -3.13      321  |   -1.65 2827 |   -1.47 2816 |  -14.94 2528 |  LIU
2942  Jailynn Clayton           =  -3.13      265  |   -2.27 3046 |   -0.85 2408 |  -23.19 2864 |  UMES
2943  Aliza Murray              =  -3.13      152  |   -2.53 3085 |   -0.60 2192 |  -29.90 3034 |  UMES
2944  Keelie Kronberger         =  -3.13      266  |   -0.99 2412 |   -2.14 3023 |  -20.81 2778 |  Oral Roberts
2945  Megan Sias                =  -3.13      185  |   -0.62 2129 |   -2.51 3083 |  -27.25 2979 |  Stonehill
2946  Jayla Koser               =  -3.14      257  |   -1.97 2952 |   -1.16 2643 |  -29.85 3033 |  Mount St. Mary's
2947  Sophia Georgiades         =  -3.14      315  |   -1.81 2899 |   -1.33 2738 |  -10.56 2271 |  Boston U.
2948  Kara Bartels              =  -3.14      215  |   -2.51 3082 |   -0.63 2226 |  -28.20 3003 |  Central Mich.
2949  Molly Masingale           =  -3.16      287  |   -1.97 2951 |   -1.19 2664 |  -14.09 2475 |  Wofford
2950  Kenadi Banks              =  -3.16      137  |   -1.25 2623 |   -1.91 2968 |  -42.00 3122 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Hedda Hakanson            =  -3.17      121  |   -2.05 2986 |   -1.12 2613 |  -14.64 2505 |  UMass Lowell
2952  Marley Jeffers            =  -3.17      216  |   -2.81 3107 |   -0.36 1972 |  -28.67 3014 |  UMES
2953  Annika Corcoran           =  -3.18      164  |   -1.89 2932 |   -1.29 2712 |  -13.14 2430 |  Cleveland St.
2954  Amy Pateman               =  -3.18       98  |   -1.60 2805 |   -1.59 2877 |  -30.45 3041 |  UC Riverside
2955  Bray'ana Miles            =  -3.19      426  |   -1.75 2867 |   -1.43 2794 |  -21.63 2810 |  Coppin St.
2956  Dallas Pierce             =  -3.19      106  |   -2.01 2967 |   -1.18 2658 |  -33.45 3073 |  Delaware St.
2957  Nikki Stanic              =  -3.19      184  |   -1.42 2719 |   -1.77 2943 |  -23.60 2876 |  Houston Christian
2958  Michaela Bogans           =  -3.19      295  |   -2.65 3094 |   -0.54 2133 |  -34.66 3084 |  Texas Southern
2959  Heidi Smith               =  -3.19      348  |   -1.93 2940 |   -1.26 2699 |  -16.42 2604 |  Morehead St.
2960  Asha Walker               =  -3.20      101  |   -2.12 2999 |   -1.08 2581 |  -30.81 3047 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Reese Roggenburk          =  -3.20      202  |   -2.04 2981 |   -1.16 2641 |  -24.71 2919 |  Stonehill
2962  Chloe Sisco               =  -3.21      181  |   -2.04 2977 |   -1.17 2650 |  -28.86 3016 |  Chicago St.
2963  ADENA.WEBSTER             =  -3.21      415  |   -1.85 2916 |   -1.36 2755 |  -13.31 2441 |  South Carolina St.
2964  Neta Mayshar              =  -3.21      116  |   -1.62 2812 |   -1.59 2878 |  -16.63 2614 |  Vermont
2965  Grace Lanier              =  -3.22      340  |   -1.22 2604 |   -2.00 2991 |  -20.46 2767 |  Georgia St.
2966  Gianna Ericksen           =  -3.23      228  |   -2.04 2979 |   -1.19 2663 |  -31.88 3061 |  LSU New Orleans
2967  Yar Manyiel               =  -3.24      164  |   -2.54 3087 |   -0.69 2268 |  -25.05 2928 |  Southeast Mo. St.
2968  Nseije Ortiz              =  -3.26      219  |   -1.80 2895 |   -1.46 2807 |  -22.09 2823 |  CSU Bakersfield
2969  Tajenae Gooden            =  -3.26      295  |   -0.01 1539 |   -3.26 3128 |  -31.14 3050 |  LSU New Orleans
2970  Aaliyah Baldwin           =  -3.26      278  |   -2.05 2984 |   -1.21 2676 |  -22.36 2841 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Addison Melton            =  -3.27      300  |   -0.69 2198 |   -2.57 3090 |  -16.08 2590 |  Tennessee St.
2972  Shania Nichols            =  -3.27      182  |   -1.50 2771 |   -1.77 2944 |  -18.67 2691 |  Kennesaw St.
2973  Sophie Locatelli          =  -3.27      323  |   -2.83 3109 |   -0.44 2050 |  -17.78 2657 |  Stetson
2974  Shaniyah McCarthy         =  -3.32      152  |   -0.83 2296 |   -2.49 3080 |  -27.67 2994 |  Florida A&M
2975  Raven LeXander            =  -3.32      162  |   -2.37 3067 |   -0.95 2472 |  -23.85 2886 |  Stetson
2976  Kate Allard               =  -3.34      345  |   -0.48 1997 |   -2.86 3109 |  -10.19 2246 |  Boston U.
2977  Armanda Sindalawa         =  -3.34      228  |   -2.18 3023 |   -1.17 2648 |  -11.08 2301 |  UTEP
2978  Sophia Zufelt             =  -3.35      226  |   -1.15 2534 |   -2.21 3038 |  -17.71 2654 |  Utah Tech
2979  Krystal Haddock           =  -3.36      227  |   -2.17 3017 |   -1.19 2666 |  -22.34 2838 |  Presbyterian
2980  Nahia Esnaola             =  -3.36      174  |   -1.78 2885 |   -1.58 2870 |  -34.78 3085 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Katie Leonard             =  -3.37      223  |   -1.60 2808 |   -1.76 2939 |  -14.20 2479 |  Cornell
2982  Avari Berry               =  -3.38      356  |   -1.11 2506 |   -2.26 3047 |  -16.16 2596 |  McNeese
2983  Jah'Nae Stevens           =  -3.38      107  |   -1.09 2491 |   -2.28 3051 |  -28.00 2998 |  Central Conn. St.
2984  Janae Tyler               =  -3.39      136  |   -1.86 2926 |   -1.53 2842 |  -30.57 3042 |  Kent St.
2985  Diamond Fields            =  -3.39      158  |   -1.85 2917 |   -1.54 2854 |  -12.84 2411 |  St. Bonaventure
2986  Jamie Kent                =  -3.39      316  |   -1.03 2441 |   -2.36 3068 |  -21.30 2800 |  Merrimack
2987  Triniti Ralston           =  -3.39      223  |   -2.25 3043 |   -1.14 2627 |  -29.11 3022 |  Bellarmine
2988  Taziya Harris             =  -3.40      140  |   -1.16 2548 |   -2.23 3044 |  -28.59 3009 |  Alabama A&M
2989  Olivia Hilliard           =  -3.40      172  |   -1.64 2819 |   -1.77 2941 |  -15.34 2552 |  East Carolina
2990  Princess Anderson         =  -3.42      318  |   -2.10 2996 |   -1.32 2736 |  -24.42 2908 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Mia Brockmeyer            =  -3.44       94  |   -1.57 2797 |   -1.86 2964 |  -31.72 3058 |  Colgate
2992  Lihi Azouri               =  -3.44      193  |   -1.10 2492 |   -2.34 3065 |  -21.99 2819 |  Saint Mary's (CA)
2993  Maya McCorkle             =  -3.44      296  |   -2.72 3097 |   -0.72 2297 |  -25.40 2936 |  Delaware St.
2994  Breana Delaney            =  -3.45      215  |   -1.73 2858 |   -1.72 2921 |  -24.78 2921 |  Stonehill
2995  Mackenzie Joseph          =  -3.45      140  |   -2.21 3039 |   -1.24 2691 |  -35.91 3093 |  LSU New Orleans
2996  Vanessa Wimberly          =  -3.46      223  |   -1.75 2869 |   -1.71 2918 |  -22.38 2842 |  Alabama A&M
2997  Zoe Newland               =  -3.46      308  |   -1.69 2846 |   -1.77 2942 |  -22.35 2839 |  Southeast Mo. St.
2998  Laila Hankerson           =  -3.46      214  |   -1.96 2949 |   -1.50 2833 |  -18.97 2705 |  Colgate
2999  Joy Osigwe                =  -3.50      136  |   -1.26 2626 |   -2.23 3043 |  -21.22 2797 |  Fordham
3000  Dessirae Ulmer            =  -3.50      119  |   -1.78 2881 |   -1.73 2924 |  -36.40 3095 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Erin Henry                =  -3.51      232  |   -2.19 3025 |   -1.32 2732 |  -18.45 2680 |  ULM
3002  Asia Wilson               =  -3.52      305  |   -1.29 2650 |   -2.23 3041 |  -13.32 2442 |  Buffalo
3003  Jaida Helm                =  -3.53      219  |   -1.34 2673 |   -2.19 3034 |  -28.88 3017 |  Delaware St.
3004  Makayla Legette           =  -3.55      249  |   -1.99 2959 |   -1.55 2861 |  -21.13 2793 |  Gardner-Webb
3005  Kennedy Coles             =  -3.55      188  |   -1.86 2924 |   -1.69 2911 |  -28.43 3005 |  Niagara
3006  Mariam Alowonle           =  -3.57      135  |   -1.95 2943 |   -1.62 2891 |  -39.68 3115 |  Grambling
3007  Cadence Johnson           =  -3.57      154  |   -2.14 3009 |   -1.42 2787 |  -20.75 2775 |  UAlbany
3008  Telynn Lee-Rose           =  -3.57      295  |   -2.35 3063 |   -1.23 2681 |  -24.39 2906 |  Mississippi Val.
3009  Lillian Merow             =  -3.57      103  |   -0.69 2195 |   -2.88 3113 |  -46.24 3130 |  Southeastern La.
3010  Jordan Brooks             =  -3.60      158  |   -1.99 2960 |   -1.61 2885 |  -25.97 2950 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Taryn Thompson            =  -3.61      143  |   -2.31 3057 |   -1.29 2715 |  -27.47 2989 |  Gardner-Webb
3012  Demya Porter              =  -3.61      183  |   -2.14 3008 |   -1.47 2812 |  -37.33 3102 |  Southern U.
3013  Annarose Tyre             =  -3.61      333  |   -0.58 2096 |   -3.03 3121 |  -14.93 2526 |  West Florida
3014  Faye Williams             =  -3.62      235  |   -2.59 3090 |   -1.03 2549 |  -26.78 2970 |  Southeast Mo. St.
3015  Keona McGee               =  -3.63      312  |   -1.17 2561 |   -2.45 3076 |  -26.38 2960 |  Chicago St.
3016  Danaeja Romero- Ah Sam    =  -3.63      258  |   -1.69 2842 |   -1.94 2976 |  -26.88 2972 |  Georgia St.
3017  Kaylynn Janes             =  -3.63      160  |   -3.00 3119 |   -0.62 2215 |  -27.46 2988 |  UNI
3018  Nicora Patrick            =  -3.63      135  |   -1.96 2948 |   -1.67 2904 |  -23.12 2862 |  Central Conn. St.
3019  Julieta Ceja              =  -3.63      349  |   -3.30 3128 |   -0.33 1933 |  -17.83 2660 |  South Alabama
3020  Dejah Morris              =  -3.63      190  |   -1.47 2746 |   -2.16 3028 |  -39.18 3112 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Sophia Ross               =  -3.63      125  |   -2.80 3104 |   -0.83 2388 |  -26.87 2971 |  UNC Asheville
3022  Aaliyah Youngblood        =  -3.64      335  |   -0.72 2216 |   -2.93 3114 |   -6.41 1966 |  Indiana St.
3023  Lenora Nkangwen           =  -3.65      169  |   -2.20 3034 |   -1.44 2798 |  -35.91 3092 |  Mount St. Mary's
3024  Briana Young              =  -3.66      181  |   -2.21 3038 |   -1.45 2801 |  -18.21 2675 |  Buffalo
3025  Karmen McDuffie           =  -3.66      101  |   -1.81 2897 |   -1.85 2960 |  -43.49 3125 |  Mount St. Mary's
3026  Natalie Huff              =  -3.66      244  |   -0.96 2398 |   -2.70 3100 |  -28.54 3008 |  Southeastern La.
3027  Camryn Golston            =  -3.66      260  |   -0.48 1988 |   -3.19 3127 |  -20.90 2783 |  South Alabama
3028  CHASE.THOMAS              =  -3.66      419  |   -2.05 2988 |   -1.61 2886 |  -13.12 2428 |  South Carolina St.
3029  Alana Shields             =  -3.68      120  |   -0.99 2413 |   -2.70 3101 |  -41.78 3121 |  Prairie View
3030  Aunyai' Deere             =  -3.69      269  |   -1.85 2918 |   -1.85 2958 |  -26.02 2953 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Marina Artero             =  -3.70      373  |   -2.36 3064 |   -1.34 2743 |  -22.16 2830 |  Evansville
3032  Zaria Hurston             =  -3.70      246  |   -2.52 3084 |   -1.18 2654 |  -39.01 3110 |  Southern U.
3033  Delaney Cooper            =  -3.71      184  |   -2.19 3031 |   -1.52 2840 |  -29.49 3027 |  Coppin St.
3034  Indiya Bowen              =  -3.75      281  |   -1.67 2836 |   -2.07 3003 |  -24.69 2918 |  Ark.-Pine Bluff
3035  Rosie Akot                =  -3.75      143  |   -3.00 3118 |   -0.75 2318 |  -33.93 3076 |  Long Beach St.
3036  Kailyn Berry              =  -3.76      236  |   -1.64 2820 |   -2.12 3016 |  -26.26 2958 |  Long Beach St.
3037  Blessing Teamer           =  -3.77      131  |   -2.32 3058 |   -1.44 2799 |  -29.36 3026 |  Little Rock
3038  Sidney Skrobot            =  -3.77      134  |   -3.22 3125 |   -0.55 2140 |  -25.26 2932 |  Western Ill.
3039  Maja Dilen                =  -3.78      172  |   -1.69 2838 |   -2.09 3008 |  -26.11 2955 |  Wright St.
3040  Bailey Burns              =  -3.78      190  |   -2.65 3095 |   -1.13 2621 |  -43.78 3126 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Layla Mapp                =  -3.78      113  |   -1.52 2779 |   -2.26 3048 |  -42.31 3123 |  Wagner
3042  Coumba Keita              =  -3.79      190  |   -2.91 3115 |   -0.88 2426 |  -32.71 3065 |  Bellarmine
3043  Lucia Chico Fernandez     =  -3.80      128  |   -1.66 2828 |   -2.14 3024 |  -36.50 3096 |  Long Beach St.
3044  Mia Smith                 =  -3.81      136  |   -1.49 2766 |   -2.32 3058 |  -32.28 3064 |  Lipscomb
3045  Niah Rhodes               =  -3.84      243  |   -0.32 1825 |   -3.52 3135 |  -22.01 2821 |  Florida A&M
3046  TRINITY.BUTLER            =  -3.84      231  |   -2.19 3027 |   -1.65 2900 |  -17.10 2630 |  South Carolina St.
3047  Izabella Asp              =  -3.84      150  |   -1.31 2661 |   -2.53 3087 |  -16.15 2595 |  UMass Lowell
3048  Laura Ring                =  -3.85      198  |   -1.27 2631 |   -2.58 3092 |  -16.05 2587 |  Manhattan
3049  Jada Landers              =  -3.87      194  |   -2.91 3114 |   -0.96 2487 |  -37.83 3104 |  Texas Southern
3050  Talia Harris              =  -3.88      248  |   -1.94 2941 |   -1.94 2977 |  -23.09 2860 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Sarah Hurley              =  -3.88      204  |   -0.92 2368 |   -2.95 3117 |  -14.72 2513 |  Cleveland St.
3052  Kayla Lindsey             =  -3.88      214  |   -2.70 3096 |   -1.19 2660 |  -20.15 2756 |  ULM
3053  Clara Glad                =  -3.90      387  |   -2.16 3016 |   -1.74 2934 |  -20.95 2787 |  Eastern Ill.
3054  Chrishunti Walker         =  -3.91       89  |   -2.05 2987 |   -1.86 2962 |  -49.16 3135 |  Alcorn
3055  Gabrielle Edo             =  -3.92      213  |   -2.54 3086 |   -1.38 2768 |  -34.62 3083 |  LSU New Orleans
3056  Leigha Acoff              =  -3.93      168  |   -2.17 3020 |   -1.76 2938 |  -36.57 3097 |  Bellarmine
3057  Jayden Scott              =  -3.93      349  |   -1.21 2592 |   -2.72 3104 |  -20.25 2758 |  Evansville
3058  Jordan Jackson            =  -3.93      310  |   -0.76 2242 |   -3.17 3125 |  -23.26 2867 |  Houston Christian
3059  Payton Futch              =  -3.95      188  |   -2.30 3055 |   -1.65 2898 |  -23.59 2875 |  Little Rock
3060  LaNicia Parker            =  -3.96      290  |   -2.34 3060 |   -1.62 2889 |  -19.36 2725 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Mihjae Hayes              =  -3.97      354  |   -1.63 2818 |   -2.33 3059 |  -27.40 2985 |  Morgan St.
3062  Nina Višnjevac            =  -3.98      181  |   -0.62 2123 |   -3.36 3132 |  -22.12 2824 |  American
3063  Rylee Sagester            =  -3.98      251  |   -0.82 2292 |   -3.16 3124 |  -22.13 2826 |  Wright St.
3064  Janai Jordan              =  -3.99      245  |   -2.04 2978 |   -1.95 2980 |  -18.98 2707 |  West Florida
3065  Ahmani Klabunde           =  -4.01      200  |   -1.33 2666 |   -2.69 3099 |  -21.73 2814 |  Queens (NC)
3066  Nihoa Dunn                =  -4.02      268  |   -1.04 2452 |   -2.97 3118 |  -21.92 2817 |  Portland St.
3067  Lamaria Estridge          =  -4.02      213  |   -1.18 2567 |   -2.84 3108 |  -26.11 2956 |  Saint Peter's
3068  Natalie Barnes            =  -4.06      197  |   -1.98 2956 |   -2.08 3004 |  -24.09 2893 |  Samford
3069  Jadaya Branch             =  -4.09      316  |   -2.06 2992 |   -2.02 2994 |  -28.07 3000 |  LSU New Orleans
3070  Rhian Comery              =  -4.11      340  |   -0.69 2190 |   -3.42 3133 |  -28.26 3004 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Madison Holden            =  -4.12      322  |   -0.95 2384 |   -3.17 3126 |  -23.57 2872 |  Grambling
3072  Dacarra Ward              =  -4.13      270  |   -1.97 2950 |   -2.16 3027 |  -24.69 2917 |  Southeast Mo. St.
3073  Chloe Crawford            =  -4.17      164  |   -2.00 2962 |   -2.17 3030 |  -41.21 3119 |  N.C. Central
3074  Lena Most                 =  -4.18      105  |   -1.15 2532 |   -3.03 3120 |  -40.09 3117 |  Cal Poly
3075  Amanda Baumgarte          =  -4.18      269  |   -2.26 3045 |   -1.92 2972 |  -13.89 2470 |  Manhattan
3076  Genesis Schneeberg        =  -4.20      215  |   -2.01 2968 |   -2.18 3032 |  -23.11 2861 |  Campbell
3077  Jacque Giron              =  -4.22      119  |   -2.56 3089 |   -1.65 2902 |  -45.31 3128 |  Prairie View
3078  Gaia Castelli             =  -4.22      261  |   -1.84 2914 |   -2.38 3069 |  -27.50 2990 |  Northern Ky.
3079  Ja'la Douglas             =  -4.24      258  |   -2.15 3012 |   -2.08 3006 |  -28.13 3001 |  Mississippi Val.
3080  Mazzy O'Brien             =  -4.25      204  |   -2.88 3111 |   -1.37 2758 |  -30.03 3037 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Sierra Chambers           =  -4.28      314  |   -2.34 3061 |   -1.94 2975 |  -14.39 2489 |  Nevada
3082  Jailenn Green             =  -4.30      216  |   -1.80 2892 |   -2.50 3082 |  -31.89 3062 |  Central Mich.
3083  Zara Sestan               =  -4.30      342  |   -3.45 3130 |   -0.84 2397 |  -25.29 2933 |  Charleston So.
3084  Gabby Sweeney             =  -4.33      184  |   -2.82 3108 |   -1.51 2839 |  -18.92 2703 |  Rider
3085  Skye Pepp                 =  -4.34      322  |   -2.89 3112 |   -1.44 2797 |  -26.67 2966 |  Delaware St.
3086  Zainab Olalekan           =  -4.34      168  |   -1.68 2837 |   -2.66 3097 |  -20.30 2761 |  UTEP
3087  Alana Powell              =  -4.37      321  |   -2.45 3073 |   -1.93 2973 |  -28.91 3018 |  Mount St. Mary's
3088  Jahzara Leamon            =  -4.39      112  |   -2.17 3018 |   -2.22 3039 |  -48.24 3134 |  Morgan St.
3089  DeAvion Wilson            =  -4.41      322  |   -2.02 2970 |   -2.39 3071 |  -35.54 3088 |  Texas Southern
3090  Becca Milon               =  -4.41      225  |   -2.29 3051 |   -2.12 3018 |  -27.98 2997 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Violeta Rojas             =  -4.42      227  |   -2.80 3103 |   -1.63 2894 |  -31.50 3056 |  Niagara
3092  Jayla Cornelius           =  -4.43      287  |   -1.86 2925 |   -2.57 3089 |  -38.67 3107 |  Texas Southern
3093  Sydnei Marshall           =  -4.46      313  |   -1.88 2929 |   -2.59 3094 |  -27.00 2975 |  Mississippi Val.
3094  Abigail Shoff             =  -4.48      307  |   -2.48 3078 |   -2.00 2992 |  -20.77 2776 |  Saint Mary's (CA)
3095  Courtney Swider           =  -4.48      176  |   -2.17 3021 |   -2.31 3057 |  -25.73 2942 |  Wofford
3096  JADORE.HAYES.HAYES        =  -4.50      243  |   -2.05 2985 |   -2.45 3075 |  -20.27 2759 |  South Carolina St.
3097  Kaylie Carr               =  -4.51      154  |   -2.46 3074 |   -2.05 2999 |  -38.98 3109 |  Prairie View
3098  Micah Cooper              =  -4.56      240  |   -1.28 2641 |   -3.28 3129 |  -32.75 3067 |  Southeastern La.
3099  Jillian Dingler           =  -4.60      342  |   -3.19 3123 |   -1.42 2783 |  -16.95 2624 |  Central Conn. St.
3100  Shiriah Harris            =  -4.63      157  |   -2.76 3101 |   -1.87 2966 |  -29.97 3036 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Dzenifera Rieksta         =  -4.67      231  |   -2.14 3005 |   -2.53 3086 |  -31.47 3055 |  Northern Ky.
3102  Iva Cholakoska            =  -4.68      226  |   -2.29 3052 |   -2.40 3074 |  -32.25 3063 |  Charleston So.
3103  Valentina Saric           =  -4.69      283  |   -3.70 3133 |   -0.98 2504 |  -30.88 3048 |  Mount St. Mary's
3104  Taylor Crawford           =  -4.69      120  |   -1.91 2937 |   -2.78 3107 |  -38.67 3108 |  Mississippi Val.
3105  Ixana Winters             =  -4.70      357  |   -2.42 3072 |   -2.28 3050 |  -25.10 2929 |  Mississippi Val.
3106  Kayce Hyman               =  -4.72      240  |   -2.73 3098 |   -1.98 2987 |  -32.73 3066 |  Bellarmine
3107  Jada Johnson              =  -4.73      102  |   -0.97 2405 |   -3.76 3136 |  -49.94 3136 |  Wagner
3108  Jada Morgan               =  -4.73      117  |   -2.64 3093 |   -2.10 3011 |  -45.95 3129 |  Alcorn
3109  Lauren Cummings           =  -4.79      215  |   -2.13 3001 |   -2.66 3096 |  -33.96 3077 |  Charleston So.
3110  Alyssa Febres             =  -4.82      218  |   -2.19 3030 |   -2.63 3095 |  -26.92 2973 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Alivia Landy              =  -4.83      248  |   -4.15 3135 |   -0.67 2257 |  -34.37 3081 |  Wagner
3112  Shrouq Amer               =  -4.87      332  |   -2.48 3077 |   -2.39 3072 |  -34.08 3078 |  N.C. Central
3113  Eva Andrews               =  -4.88      277  |   -2.15 3011 |   -2.74 3105 |  -31.19 3052 |  Mount St. Mary's
3114  Sophia Edwin              =  -4.90      382  |   -2.81 3105 |   -2.09 3007 |  -28.07 2999 |  LSU New Orleans
3115  Jalyn Moore               =  -4.93      300  |   -2.39 3069 |   -2.53 3088 |  -27.57 2992 |  Niagara
3116  Agatha Agba               =  -5.00      185  |   -2.48 3079 |   -2.52 3085 |  -39.29 3113 |  Wagner
3117  Janna Dauer               =  -5.01      136  |   -2.87 3110 |   -2.13 3022 |  -46.58 3131 |  Wagner
3118  Destinie Gordon           =  -5.01      348  |   -2.14 3007 |   -2.87 3111 |  -29.68 3030 |  LSU New Orleans
3119  Alisha Nunley             =  -5.09      213  |   -3.53 3131 |   -1.56 2866 |  -44.05 3127 |  Southern U.
3120  Sami Mancini              =  -5.20      225  |   -1.69 2841 |   -3.51 3134 |  -31.85 3059 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Joi Williams              =  -5.22      288  |   -3.67 3132 |   -1.55 2860 |  -26.01 2952 |  Merrimack
3122  Kaiden Kreinhagen         =  -5.24      404  |   -2.47 3076 |   -2.77 3106 |  -23.52 2870 |  Evansville
3123  Kenya Ramsey              =  -5.26      114  |   -3.09 3120 |   -2.17 3029 |  -55.69 3137 |  Morgan St.
3124  Saray White               =  -5.27      153  |   -2.13 3002 |   -3.15 3123 |  -27.91 2995 |  CSUN
3125  Bryana Block              =  -5.46      352  |   -3.41 3129 |   -2.05 3000 |  -27.45 2987 |  Mississippi Val.
3126  Sierra Patricio           =  -5.50      253  |   -2.81 3106 |   -2.68 3098 |  -29.96 3035 |  Saint Peter's
3127  Skylah Kemp               =  -5.53      253  |   -1.70 2848 |   -3.83 3137 |  -33.44 3072 |  Delaware St.
3128  Grace Strickland          =  -5.57      262  |   -3.10 3121 |   -2.46 3078 |  -41.59 3120 |  Texas Southern
3129  Sofia Ekh                 =  -5.94      359  |   -2.99 3117 |   -2.95 3116 |  -28.46 3007 |  Charleston So.
3130  Jisca Bila                =  -5.95      193  |   -2.90 3113 |   -3.05 3122 |  -40.58 3118 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Mia Carter                =  -6.01      246  |   -3.30 3127 |   -2.70 3102 |  -32.91 3068 |  Chicago St.
3132  Chardae Rumph             =  -6.08      161  |   -3.13 3122 |   -2.95 3115 |  -46.97 3132 |  Morgan St.
3133  Joyce Mulumba             =  -6.09      205  |   -2.75 3100 |   -3.33 3131 |  -37.94 3105 |  Mississippi Val.
3134  Victoria Morris           =  -6.10      395  |   -3.23 3126 |   -2.87 3110 |  -34.58 3082 |  N.C. Central
3135  Eboni Clay                =  -6.57      314  |   -4.53 3137 |   -2.04 2998 |  -39.05 3111 |  N.C. Central
3136  Lana Beslic               =  -6.98      266  |   -4.26 3136 |   -2.72 3103 |  -39.46 3114 |  Wagner
3137  Marisa Gant               =  -7.35      265  |   -4.04 3134 |   -3.32 3130 |  -37.25 3101 |  Chicago St.
```
