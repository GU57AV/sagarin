# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-08. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 08 Tuesday, 1655 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 81+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.81      374  |   +5.79    1 |   +4.02    2 |  +53.24    4 |  LSU
   2  JuJu Watkins              =  +9.35      316  |   +4.84   15 |   +4.51    1 |  +37.92   47 |  Southern California
   3  Jada Williams             =  +8.40      371  |   +4.89   14 |   +3.51   12 |  +50.56    6 |  LSU
   4  Ajsa Sivka                =  +8.31      256  |   +4.73   16 |   +3.58    8 |  +49.21    9 |  Kentucky
   5  Olivia Olson              =  +8.26      306  |   +4.91   12 |   +3.35   15 |  +45.56   14 |  Michigan
   6  Syla Swords               =  +8.12      313  |   +5.03    9 |   +3.09   23 |  +44.64   15 |  Michigan
   7  Dallas Loughridge         =  +7.99      304  |   +5.45    3 |   +2.54   67 |  +44.22   17 |  Michigan
   8  Zamareya Jones            =  +7.96      322  |   +4.90   13 |   +3.06   26 |  +40.20   37 |  Louisville
   9  Aubrey Galvan             =  +7.89      346  |   +5.03   10 |   +2.86   42 |  +36.39   58 |  Vanderbilt
  10  Bryanna Preston           =  +7.83      265  |   +5.36    4 |   +2.48   74 |  +39.12   40 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.77      286  |   +4.00   35 |   +3.77    5 |  +56.17    1 |  LSU
  12  Breya Cunningham          =  +7.50      229  |   +5.53    2 |   +1.97  189 |  +43.87   20 |  Texas
  13  Tessa Johnson             =  +7.48      337  |   +4.57   18 |   +2.91   38 |  +28.80  147 |  South Carolina
  14  ZaKiyah Johnson           =  +7.11      296  |   +3.92   39 |   +3.19   19 |  +54.23    3 |  LSU
  15  Jadyn Wooten              =  +7.09      347  |   +4.35   23 |   +2.74   55 |  +35.86   60 |  TCU
  16  Te'Yala Delfosse          =  +7.08      292  |   +4.94   11 |   +2.14  132 |  +43.71   23 |  Michigan
  17  Jayda Clark               =  +7.03      282  |   +4.21   28 |   +2.82   47 |  +35.93   59 |  Texas
  18  Berry Wallace             =  +6.94      238  |   +5.31    5 |   +1.63  316 |  +42.89   26 |  Illinois
  19  Jenica Lewis              =  +6.89      275  |   +5.29    6 |   +1.60  324 |  +33.27   85 |  Notre Dame
  20  Saniyah Hall              =  +6.89      285  |   +4.03   33 |   +2.86   43 |  +35.75   61 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaloni Cambridge          =  +6.76      326  |   +4.43   21 |   +2.33  102 |  +26.49  196 |  Ohio St.
  22  Hannah Hidalgo            =  +6.74      342  |   +4.39   22 |   +2.35   98 |  +31.03  110 |  Notre Dame
  23  Jazzy Davidson            =  +6.71      310  |   +5.21    8 |   +1.50  361 |  +34.08   76 |  Southern California
  24  Tajianna Roberts          =  +6.69      322  |   +4.58   17 |   +2.12  140 |  +35.72   62 |  Louisville
  25  Joyce Edwards             =  +6.66      283  |   +3.92   37 |   +2.74   56 |  +30.07  124 |  South Carolina
  26  Clara Strack              =  +6.62      229  |   +3.43   62 |   +3.19   18 |  +48.09   11 |  Kentucky
  27  Sarah Strong              =  +6.61      321  |   +3.38   68 |   +3.23   17 |  +17.99  421 |  UConn
  28  Laila Reynolds            =  +6.61      262  |   +3.05   97 |   +3.56   10 |  +49.85    8 |  LSU
  29  Tianna Thompson           =  +6.59      283  |   +4.15   30 |   +2.44   80 |  +37.63   51 |  Baylor
  30  Gal Raviv                 =  +6.54      358  |   +3.76   49 |   +2.78   52 |  +29.56  137 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Yuting Deng               =  +6.53      292  |   +5.27    7 |   +1.26  461 |  +30.10  123 |  Oklahoma St.
  32  Sienna Betts              =  +6.29      243  |   +2.54  166 |   +3.75    6 |  +30.46  117 |  UCLA
  33  Kendall Dudley            =  +6.25      258  |   +3.87   42 |   +2.38   91 |  +43.87   19 |  Michigan
  34  KK Arnold                 =  +6.24      270  |   +3.26   80 |   +2.98   31 |  +20.72  342 |  UConn
  35  Gabby Minus               =  +6.24      248  |   +3.35   72 |   +2.89   40 |  +38.21   46 |  Tennessee
  36  Donovyn Hunter            =  +6.22      277  |   +3.21   86 |   +3.01   30 |  +28.00  156 |  UCLA
  37  Amiah Hargrove            =  +6.21      215  |   +2.35  203 |   +3.87    3 |  +41.17   34 |  Nebraska
  38  Imari Berry               =  +6.20      284  |   +4.30   25 |   +1.91  211 |  +38.73   43 |  Louisville
  39  Agot Makeer               =  +6.17      280  |   +4.51   20 |   +1.66  304 |  +25.72  213 |  South Carolina
  40  Avery Howell              =  +6.15      272  |   +4.33   24 |   +1.82  243 |  +30.05  129 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kaylene Smikle            =  +6.15      308  |   +3.73   50 |   +2.42   85 |  +32.60   94 |  Tennessee
  42  Sahara Williams           =  +6.14      322  |   +3.84   43 |   +2.30  106 |  +27.77  161 |  Oklahoma
  43  Madison Booker            =  +6.06      289  |   +3.80   47 |   +2.26  114 |  +33.26   86 |  Texas
  44  Chloe Kitts               =  +6.03      239  |   +3.22   85 |   +2.81   49 |  +28.59  150 |  South Carolina
  45  Kennedy Smith             =  +5.92      298  |   +3.94   36 |   +1.98  181 |  +31.98   97 |  Southern California
  46  Jovana Popovic            =  +5.88      320  |   +2.86  118 |   +3.03   28 |  +16.17  474 |  UConn
  47  Mikayla Blakes            =  +5.87      362  |   +3.31   75 |   +2.56   65 |  +31.70  103 |  Vanderbilt
  48  Kate Koval                =  +5.86      284  |   +3.60   55 |   +2.25  115 |  +34.51   73 |  Baylor
  49  Monique Bobongie          =  +5.84      259  |   +3.13   94 |   +2.71   58 |  +33.67   81 |  Michigan St.
  50  Asia Boone                =  +5.82      243  |   +3.31   74 |   +2.51   69 |  +43.88   18 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  MiLaysia Fulwiley         =  +5.71      248  |   +2.31  216 |   +3.40   13 |  +49.96    7 |  LSU
  52  Theryn Hallock            =  +5.70      276  |   +2.62  148 |   +3.08   24 |  +31.87  100 |  Michigan St.
  53  Ashlynn Shade             =  +5.68      294  |   +3.79   48 |   +1.88  219 |  +17.58  432 |  UConn
  54  Grace Grocholski          =  +5.64      311  |   +3.25   82 |   +2.39   89 |  +23.52  264 |  Minnesota
  55  Gretchen Dolan            =  +5.63      196  |   +3.92   38 |   +1.71  293 |  +42.49   27 |  Illinois
  56  Trinity Turner            =  +5.60      330  |   +3.62   53 |   +1.98  183 |  +31.90   99 |  Baylor
  57  Mackenly Randolph         =  +5.58      201  |   +4.51   19 |   +1.07  574 |  +38.97   41 |  Louisville
  58  Jerzy Robinson            =  +5.57      221  |   +3.55   56 |   +2.01  172 |  +30.77  113 |  South Carolina
  59  Emely Rodriguez           =  +5.56      268  |   +1.78  362 |   +3.78    4 |  +21.26  329 |  Syracuse
  60  Chazadi Wright            =  +5.56      333  |   +3.36   71 |   +2.20  123 |  +23.07  280 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Britt Prince              =  +5.56      280  |   +3.30   76 |   +2.25  116 |  +34.53   72 |  Nebraska
  62  Tara Daye                 =  +5.55      373  |   +3.81   46 |   +1.74  278 |  +24.23  249 |  Rutgers
  63  Jade Tillman              =  +5.55      194  |   +3.51   58 |   +2.04  165 |  +33.60   83 |  Ole Miss
  64  Kylee Kitts               =  +5.52      263  |   +2.68  138 |   +2.84   44 |  +27.84  159 |  Ohio St.
  65  Addy Nyemchek             =  +5.52      301  |   +4.27   26 |   +1.25  474 |  +24.96  236 |  Indiana
  66  Destiny Jackson           =  +5.51      128  |   +3.41   64 |   +2.10  145 |  +54.76    2 |  Illinois
  67  Diana Collins             =  +5.49      222  |   +2.47  180 |   +3.02   29 |  +44.60   16 |  Kentucky
  68  Jordyn Jackson            =  +5.44      179  |   +3.13   95 |   +2.31  104 |  +35.19   68 |  Maryland
  69  LeeLee Bell               =  +5.41      276  |   +2.23  229 |   +3.18   20 |  +27.97  158 |  Oklahoma
  70  Favour Nwaedozi           =  +5.40      262  |   +3.34   73 |   +2.06  157 |  +28.59  149 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Kate Harpring             =  +5.39      348  |   +2.73  134 |   +2.66   60 |  +14.48  528 |  North Carolina
  72  Talaysia Cooper           =  +5.31      250  |   +1.63  428 |   +3.68    7 |  +27.62  165 |  Ole Miss
  73  Liv McGill                =  +5.29      265  |   +3.20   90 |   +2.09  150 |  +30.36  120 |  Oklahoma St.
  74  Sayvia Sellers            =  +5.29      258  |   +4.09   32 |   +1.20  501 |  +28.84  146 |  Washington
  75  Taliyah Henderson         =  +5.29      262  |   +2.22  234 |   +3.07   25 |  +27.08  179 |  Clemson
  76  Milou van Vliet           =  +5.27      132  |   +3.21   87 |   +2.06  158 |  +30.06  126 |  Fairfield
  77  Riley Nelson              =  +5.27      211  |   +1.92  316 |   +3.35   16 |  +24.23  250 |  Duke
  78  Naomi White               =  +5.22      279  |   +3.40   67 |   +1.82  242 |  +29.40  140 |  Tennessee
  79  Aaliyah Crump             =  +5.19      227  |   +2.39  192 |   +2.80   51 |  +23.26  274 |  Duke
  80  Addi Mack                 =  +5.16      290  |   +2.74  132 |   +2.42   83 |  +25.50  222 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Tilda Trygger             =  +5.11      216  |   +3.47   60 |   +1.64  308 |  +30.69  115 |  Washington
  82  Amarachi Kimpson          =  +5.11      328  |   +2.56  163 |   +2.54   66 |  +28.35  153 |  Miami (FL)
  83  Gisella Maul              =  +5.09      282  |   +2.80  123 |   +2.28  109 |  +26.43  197 |  California
  84  Alayna West               =  +5.08      300  |   +3.00  100 |   +2.07  155 |  +32.63   93 |  Alabama
  85  Elif Istanbulluoglu       =  +5.06      211  |   +2.13  255 |   +2.93   36 |  +39.52   38 |  Louisville
  86  Clara Bielefeld           =  +5.06      221  |   +2.22  233 |   +2.83   45 |  +37.84   49 |  TCU
  87  Courtney Ogden            =  +5.02      194  |   +1.91  322 |   +3.11   21 |  +43.81   22 |  Michigan
  88  Uche Izoje                =  +5.01      321  |   +2.38  194 |   +2.63   64 |  +19.26  382 |  Syracuse
  89  Shaila Nde                =  +5.01      382  |   +2.65  142 |   +2.36   96 |  +19.90  362 |  Kansas St.
  90  Oluchi Okananwa           =  +4.99      255  |   +3.41   65 |   +1.59  327 |  +25.28  228 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Clara Silva               =  +4.96      289  |   +3.00  101 |   +1.96  194 |  +32.79   90 |  TCU
  92  Rashunda Jones            =  +4.96      308  |   +2.86  117 |   +2.10  146 |  +28.43  152 |  Arizona St.
  93  Kennedy Blair             =  +4.95      286  |   +3.26   81 |   +1.69  300 |  +29.91  133 |  Michigan St.
  94  Lanie Grant               =  +4.92      293  |   +4.18   29 |   +0.75  812 |  +31.66  104 |  TCU
  95  Jacy Abii                 =  +4.91      279  |   +2.93  106 |   +1.98  185 |  +29.97  131 |  Notre Dame
  96  Samyha Suffren            =  +4.91      258  |   +3.07   96 |   +1.84  235 |  +26.04  207 |  Virginia Tech
  97  Madison St. Rose          =  +4.91      297  |   +3.84   44 |   +1.07  573 |  +29.35  141 |  Notre Dame
  98  Amari Whiting             =  +4.87      253  |   +1.92  315 |   +2.95   33 |  +25.04  234 |  Iowa
  99  Libby Fandel              =  +4.85      329  |   +3.21   88 |   +1.64  312 |  +14.47  531 |  Kansas
 100  Daniela Abies             =  +4.83      272  |   +2.78  126 |   +2.05  162 |  +19.98  359 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Ahnay Adams               =  +4.81      319  |   +2.52  172 |   +2.29  107 |  +27.58  167 |  Miami (FL)
 102  McKenna Woliczko          =  +4.79      253  |   +4.12   31 |   +0.67  883 |  +25.76  212 |  Iowa
 103  Jessie-May Hall           =  +4.77      276  |   +4.23   27 |   +0.54 1013 |  +31.71  102 |  TCU
 104  Laci Steele               =  +4.73      223  |   +1.35  545 |   +3.38   14 |  +24.76  239 |  Wisconsin
 105  Taylor Stremlow           =  +4.73      210  |   +3.28   78 |   +1.44  384 |  +26.98  181 |  Iowa
 106  Fadima Tall               =  +4.70      347  |   +3.40   66 |   +1.30  448 |  +11.60  648 |  Princeton
 107  Anovia Sheals             =  +4.69      420  |   +2.95  105 |   +1.74  281 |  +10.63  699 |  George Mason
 108  Zahirah Walton            =  +4.69      282  |   +2.35  202 |   +2.34   99 |  +19.50  373 |  West Virginia
 109  KK Bransford              =  +4.66      243  |   +2.16  247 |   +2.50   71 |  +25.11  231 |  UCLA
 110  Savannah Swords           =  +4.64      226  |   +2.73  135 |   +1.91  207 |  +38.73   42 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Solè Williams             =  +4.64      304  |   +3.15   92 |   +1.49  362 |  +20.11  357 |  Florida St.
 112  Alex-Anne Bessette        =  +4.60      195  |   +3.45   61 |   +1.15  529 |  +29.81  134 |  Iowa St.
 113  Tamar Singer              =  +4.60      360  |   +1.08  677 |   +3.51   11 |  +26.86  184 |  Butler
 114  Ava Heiden                =  +4.56      246  |   +1.91  320 |   +2.64   62 |  +25.09  232 |  Iowa
 115  Brooklyn Stewart          =  +4.55      222  |   +2.61  152 |   +1.94  199 |  +29.92  132 |  Oklahoma
 116  Jordan Lee                =  +4.53      313  |   +2.40  187 |   +2.12  138 |  +23.81  258 |  South Carolina
 117  Jess-Mine Zodia           =  +4.51      183  |   +2.43  183 |   +2.09  154 |  +34.17   75 |  Miami (FL)
 118  Jada Eads                 =  +4.51      249  |   +2.07  268 |   +2.44   81 |  +27.62  166 |  Tennessee
 119  Gia Cooke                 =  +4.51      318  |   +3.14   93 |   +1.37  417 |  +18.49  406 |  West Virginia
 120  Toby Fournier             =  +4.49      198  |   +2.39  191 |   +2.10  147 |  +22.42  296 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Blanca Quinonez           =  +4.47      239  |   +1.42  504 |   +3.04   27 |  +15.63  497 |  UConn
 122  Brooklyn Meyer            =  +4.46      250  |   +4.01   34 |   +0.45 1090 |   +8.92  798 |  South Dakota St.
 123  Jessica Dimaro            =  +4.45      234  |   +1.95  302 |   +2.50   72 |  +26.90  183 |  Virginia Tech
 124  Kathy-Emma Otto           =  +4.44      179  |   +2.12  259 |   +2.33  101 |  +33.64   82 |  Michigan St.
 125  Timea Gardiner            =  +4.44      223  |   +2.57  162 |   +1.87  224 |  +26.63  191 |  UCLA
 126  Leila Wells               =  +4.42      285  |   +2.02  283 |   +2.40   86 |  +23.85  257 |  Virginia Tech
 127  Lara Somfai               =  +4.39      266  |   +2.59  158 |   +1.80  253 |  +33.85   80 |  TCU
 128  Devin Coppinger           =  +4.37      258  |   +3.63   52 |   +0.74  819 |  +26.23  205 |  Washington
 129  McKinna Brackens          =  +4.37      288  |   +3.20   89 |   +1.17  515 |  +27.80  160 |  Arizona St.
 130  Aaliyah Guyton            =  +4.36      191  |   +3.37   69 |   +0.99  619 |  +38.50   44 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Lena Girardi              =  +4.36      292  |   +3.02   99 |   +1.34  430 |  +21.55  319 |  Utah
 132  Camille Williams          =  +4.35      107  |   +3.24   83 |   +1.11  552 |  +50.92    5 |  TCU
 133  Kate Sears                =  +4.35      241  |   +2.48  179 |   +1.87  225 |  +25.23  229 |  Virginia Tech
 134  Me'Arah O'Neal            =  +4.33      226  |   +1.79  360 |   +2.54   68 |  +41.21   33 |  Kentucky
 135  Sara Sambolic             =  +4.32      116  |   +2.54  167 |   +1.79  256 |  +42.38   28 |  Michigan St.
 136  Desiree Wooten            =  +4.31      366  |   +2.61  153 |   +1.71  292 |  +13.58  574 |  NC State
 137  Karlee White              =  +4.31      385  |   +3.29   77 |   +1.02  603 |   +8.32  828 |  Harvard
 138  Mykelle Richards          =  +4.31      183  |   +1.35  550 |   +2.96   32 |  +37.09   53 |  Alabama
 139  Aaliyah Moore             =  +4.29      208  |   +2.15  248 |   +2.14  134 |  +30.07  125 |  Tennessee
 140  Zya Vann                  =  +4.25      201  |   +2.88  113 |   +1.38  413 |  +33.22   88 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Sienna Harvey             =  +4.25      312  |   +2.32  214 |   +1.94  200 |  +22.61  292 |  Iowa St.
 142  Maddi Stewart             =  +4.25      150  |   +1.31  566 |   +2.94   35 |  +41.57   32 |  Nebraska
 143  Brihanna Crittendon       =  +4.24      153  |   +1.13  649 |   +3.11   22 |  +36.84   55 |  Texas
 144  Maddie Webber             =  +4.23      162  |   +2.52  170 |   +1.71  291 |  +40.73   35 |  Illinois
 145  Allison Weidner           =  +4.21      199  |   +2.06  275 |   +2.14  133 |  +35.41   64 |  Nebraska
 146  Reese Beaty               =  +4.20      303  |   +2.46  181 |   +1.74  279 |  +23.30  270 |  Mississippi St.
 147  Zakiya Stephenson         =  +4.20      316  |   +1.46  493 |   +2.74   54 |  +14.25  543 |  James Madison
 148  Ashlyn Watkins            =  +4.17      213  |   +2.33  210 |   +1.84  234 |  +26.94  182 |  South Carolina
 149  Kailey Woolston           =  +4.15      291  |   +2.17  243 |   +1.98  184 |  +20.68  346 |  BYU
 150  Alicia Tournebize         =  +4.14      108  |   +1.64  425 |   +2.51   70 |  +42.26   29 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Laila Hull                =  +4.12      190  |   +1.88  328 |   +2.24  120 |  +19.86  364 |  North Carolina
 152  Khamil Pierre             =  +4.11      339  |   +2.90  111 |   +1.22  490 |  +13.61  573 |  NC State
 153  Jada Richard              =  +4.11      277  |   +1.77  375 |   +2.35   97 |  +23.32  269 |  Ole Miss
 154  Sara Okeke                =  +4.11      222  |   +3.90   41 |   +0.21 1321 |  +33.91   78 |  Southern California
 155  Lucia Yenes               =  +4.10      210  |   +2.87  115 |   +1.23  479 |  +19.31  380 |  San Francisco
 156  Giselle Janowski          =  +4.10      182  |   +1.77  371 |   +2.33  100 |  +24.14  252 |  Wisconsin
 157  Tori Oehrlein             =  +4.08      176  |   +3.48   59 |   +0.60  953 |  +27.55  168 |  Minnesota
 158  Meredith Venner           =  +4.08      171  |   +2.97  104 |   +1.11  557 |  +37.87   48 |  Pittsburgh
 159  Aaliyah Chavez            =  +4.07      254  |   +2.02  284 |   +2.06  159 |  +18.97  392 |  Oklahoma
 160  Taylor Feldman            =  +4.05      157  |   +2.14  252 |   +1.91  210 |  +25.61  217 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Shawnee Nordstrom         =  +4.05      253  |   +2.70  137 |   +1.35  427 |  +17.29  437 |  LMU (CA)
 162  Malia Samuels             =  +4.04      309  |   +2.14  250 |   +1.90  214 |  +22.16  303 |  Indiana
 163  Adriana Díaz              =  +4.04      172  |   +3.91   40 |   +0.13 1418 |  +28.85  144 |  Ohio St.
 164  Rylie Theuerkauf          =  +4.03      268  |   +2.25  224 |   +1.78  260 |  +29.58  135 |  Tennessee
 165  Janeya Grant              =  +4.03      263  |   +1.76  380 |   +2.27  112 |  +19.20  383 |  St. John's (NY)
 166  Naomi Jones               =  +4.02      243  |   +2.56  164 |   +1.47  376 |  +29.01  142 |  Alabama
 167  Elodie Lutbert            =  +4.01      278  |   +2.93  107 |   +1.08  569 |  +24.71  242 |  Houston
 168  Meredith Mayes            =  +3.99      153  |   +2.38  193 |   +1.60  321 |  +24.76  240 |  Abilene Christian
 169  Jana Sallman              =  +3.97      194  |   +1.52  465 |   +2.46   76 |  +16.81  456 |  Grand Canyon
 170  Tjasa Turnsek             =  +3.97      275  |   +1.99  290 |   +1.98  182 |  +23.71  260 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Lety Vasconcelos          =  +3.97      109  |   +1.71  395 |   +2.26  113 |  +48.62   10 |  Illinois
 172  Brinley Cannon            =  +3.96      276  |   +2.37  198 |   +1.59  326 |  +20.72  343 |  BYU
 173  Taryn Barbot              =  +3.96      339  |   +2.74  130 |   +1.21  491 |  +27.19  174 |  Pittsburgh
 174  Chloe Briggs              =  +3.95      284  |   +1.69  409 |   +2.27  111 |  +14.56  526 |  California Baptist
 175  Mia Woolfolk              =  +3.95      284  |   +1.95  303 |   +2.00  176 |  +30.35  121 |  Vanderbilt
 176  Ace Austin                =  +3.95      394  |   +2.63  146 |   +1.32  440 |  +25.65  215 |  Alabama
 177  Kiyomi McMiller           =  +3.94      282  |   +2.40  190 |   +1.54  342 |  +12.65  609 |  Florida
 178  Chyra Evans               =  +3.93      257  |   +2.30  219 |   +1.64  313 |  +21.81  310 |  Utah
 179  Reese Ross                =  +3.92      282  |   +2.12  258 |   +1.80  252 |  +31.47  105 |  Baylor
 180  Julia Scott               =  +3.91      150  |   +2.05  278 |   +1.87  226 |  +33.23   87 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Marta Llompart            =  +3.91      342  |   +2.53  169 |   +1.38  407 |  +21.74  313 |  Houston
 182  Vernell Atamah            =  +3.89      193  |   +2.17  242 |   +1.71  289 |  +37.72   50 |  Vanderbilt
 183  Lola Lampley              =  +3.88      187  |   +1.78  367 |   +2.11  142 |  +43.85   21 |  LSU
 184  Nunu Agara                =  +3.87      253  |   +1.70  399 |   +2.17  127 |  +23.27  272 |  Maryland
 185  Leah Macy                 =  +3.86      315  |   +1.93  312 |   +1.93  202 |  +25.93  209 |  Notre Dame
 186  Tianna Chambers           =  +3.85      284  |   +2.09  263 |   +1.76  265 |  +29.56  136 |  Alabama
 187  Aniya Trent               =  +3.83      246  |   +1.86  337 |   +1.97  186 |  +23.67  262 |  Virginia Tech
 188  Delaney Thomas            =  +3.83      195  |   +1.78  365 |   +2.05  160 |  +21.57  318 |  Duke
 189  Rainey Welson             =  +3.83      198  |   +1.38  524 |   +2.44   79 |  +27.72  163 |  Maryland
 190  Taliah Scott              =  +3.82      332  |   +2.88  114 |   +0.95  649 |  +28.07  155 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Nene Ndiaye               =  +3.82      332  |   +2.83  121 |   +1.00  617 |  +23.22  276 |  Oklahoma St.
 192  Cearah Parchment          =  +3.82      166  |   +2.59  156 |   +1.22  486 |  +38.35   45 |  Illinois
 193  Mackenzie Nelson          =  +3.80      334  |   +0.23 1302 |   +3.57    9 |  +20.73  340 |  Clemson
 194  Ashlyn Koupal             =  +3.79      204  |   +2.56  165 |   +1.24  477 |  +33.36   84 |  Nebraska
 195  Natalie Potts             =  +3.79      205  |   +2.34  205 |   +1.45  383 |  +34.06   77 |  Nebraska
 196  Taryn Sides               =  +3.79      425  |   +1.03  714 |   +2.75   53 |  +17.15  444 |  Kansas St.
 197  Maya Makalusky            =  +3.79      223  |   +2.76  127 |   +1.03  600 |  +26.40  198 |  Indiana
 198  Audi Crooks               =  +3.76      296  |   +2.59  159 |   +1.17  516 |  +24.50  244 |  Oklahoma St.
 199  Madison Francis           =  +3.75      281  |   +2.74  133 |   +1.01  607 |  +22.90  287 |  Mississippi St.
 200  Sophia Vital              =  +3.72      301  |   +2.25  227 |   +1.47  372 |  +14.53  527 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Bella Hines               =  +3.69      212  |   +2.08  267 |   +1.62  318 |  +34.32   74 |  TCU
 202  Ashley Sofilkanich        =  +3.68      166  |   +1.89  325 |   +1.79  254 |  +43.09   25 |  Michigan
 203  Ryann Bennett             =  +3.68      186  |   +2.98  103 |   +0.70  852 |  +31.26  108 |  Southern California
 204  Avary Cain                =  +3.68      308  |   +3.02   98 |   +0.66  894 |  +18.04  419 |  Oregon
 205  Melissa Guillet           =  +3.68      220  |   +2.91  109 |   +0.77  794 |  +24.50  245 |  Mississippi St.
 206  Qadence Samuels           =  +3.65      333  |   +2.65  143 |   +1.01  609 |  +12.28  624 |  NC State
 207  Trinity Jones             =  +3.65      226  |   +1.69  402 |   +1.96  197 |  +22.91  286 |  Maryland
 208  Achol Akot                =  +3.65      264  |   +2.11  260 |   +1.54  344 |  +14.26  542 |  North Carolina
 209  Autumn Fleary             =  +3.65      210  |   +1.89  326 |   +1.76  267 |  +19.48  375 |  Duke
 210  Mary Moses Amaniyo        =  +3.64      224  |   +1.19  616 |   +2.45   77 |  +13.85  562 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Edina Strausz             =  +3.63      227  |   +1.80  352 |   +1.84  236 |  +23.21  277 |  Tulane
 212  Anaya Hardy               =  +3.62      251  |   +1.37  531 |   +2.25  119 |  +27.51  169 |  Notre Dame
 213  Ari Long                  =  +3.61      368  |   +2.52  171 |   +1.09  566 |  +15.77  490 |  Oregon
 214  Carys Baker               =  +3.60      251  |   +1.98  297 |   +1.63  315 |  +32.92   89 |  Louisville
 215  Kennedy Sanders           =  +3.59      236  |   +1.77  370 |   +1.83  240 |  +18.81  395 |  Colorado
 216  Diawna Carter-Hartley     =  +3.59      232  |   +2.60  155 |   +0.99  621 |  +14.41  536 |  Xavier
 217  Kennedy Fauntleroy        =  +3.58      290  |   +2.76  128 |   +0.82  754 |  +25.31  227 |  Tennessee
 218  Ava Watson                =  +3.58      290  |   +1.48  485 |   +2.10  143 |  +19.72  370 |  Ohio St.
 219  Ruby Whitehorn            =  +3.57      281  |   +1.78  363 |   +1.79  255 |  +26.66  188 |  Arizona St.
 220  Emilee Fox                =  +3.55      244  |   +3.72   51 |   -0.16 1745 |   +7.71  869 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Addison Bjorn             =  +3.55      143  |   +2.86  116 |   +0.69  863 |  +35.71   63 |  Texas
 222  Kylie Torrence            =  +3.55      242  |   +1.30  572 |   +2.25  118 |  +30.44  118 |  Alabama
 223  Divine Tumba              =  +3.54      174  |   +2.07  273 |   +1.47  370 |  +23.18  278 |  West Virginia
 224  Trista Fayta              =  +3.53      315  |   +2.32  211 |   +1.21  494 |  +18.39  411 |  Illinois St.
 225  Filipa Barros             =  +3.53      308  |   +2.28  220 |   +1.25  473 |  +18.31  412 |  Utah
 226  Judit Valero              =  +3.51      296  |   +0.85  822 |   +2.65   61 |  +27.10  178 |  Butler
 227  Claire O'Connor           =  +3.51      176  |   +1.93  311 |   +1.57  330 |  +22.75  289 |  Colorado
 228  Mia Pauldo                =  +3.50      444  |   +2.89  112 |   +0.60  943 |  +18.42  408 |  Rutgers
 229  Olivia Hutcherson         =  +3.50      307  |   +1.56  448 |   +1.94  201 |   +9.45  768 |  Princeton
 230  Anna Minaeva              =  +3.49      198  |   +1.99  291 |   +1.50  360 |  +42.08   30 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Laia Conesa               =  +3.49      261  |   +2.62  149 |   +0.87  716 |  +20.07  358 |  Utah
 232  Nevaeh Jackson            =  +3.47      341  |   +1.67  415 |   +1.80  250 |  +25.57  218 |  Butler
 233  Kenzie Hare               =  +3.47      337  |   +2.31  217 |   +1.16  520 |  +20.63  350 |  Indiana
 234  Ja'Mia Harris             =  +3.45      276  |   +1.15  638 |   +2.31  105 |  +14.65  524 |  Auburn
 235  Addison Baxter            =  +3.45      245  |   +0.99  741 |   +2.47   75 |  +19.19  384 |  Miami (OH)
 236  Jade Weathersby           =  +3.45      204  |   +2.07  270 |   +1.38  410 |  +13.36  582 |  Florida
 237  Erin Woodson              =  +3.45      214  |   +2.58  160 |   +0.86  718 |  +17.56  433 |  Abilene Christian
 238  Keanna Salave'a           =  +3.45      183  |   +1.16  633 |   +2.28  110 |  +20.71  344 |  Idaho
 239  Sofia Ceppellotti         =  +3.44      318  |   +2.09  264 |   +1.35  425 |  +23.40  266 |  Texas St.
 240  Claire Johnson            =  +3.43      250  |   +1.87  332 |   +1.56  333 |  +14.73  520 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Alana Obianozie           =  +3.41      224  |   +1.64  422 |   +1.76  264 |  +19.73  369 |  Louisiana Tech
 242  Aiyana Mitchell           =  +3.40      202  |   +1.76  381 |   +1.64  309 |  +31.07  109 |  Vanderbilt
 243  Natalie Kussow            =  +3.40      297  |   +2.67  139 |   +0.72  834 |  +19.83  367 |  Minnesota
 244  Kennedy Cambridge         =  +3.39      313  |   +0.46 1115 |   +2.93   37 |  +19.31  379 |  Ohio St.
 245  Rusne Augustinaite        =  +3.39      236  |   +1.36  539 |   +2.03  169 |  +23.71  259 |  Clemson
 246  Hilke Feldrappe           =  +3.39      299  |   +0.44 1129 |   +2.94   34 |   +9.87  734 |  Columbia
 247  Kennedy Klick             =  +3.37      138  |   +2.48  177 |   +0.89  691 |  +27.48  171 |  Minnesota
 248  Meeyah Green              =  +3.37      151  |   +1.85  341 |   +1.52  356 |  +30.06  127 |  Clemson
 249  Macie Phifer              =  +3.35      222  |   +1.20  613 |   +2.15  130 |  +21.60  317 |  Mississippi St.
 250  Taissa Queiroz            =  +3.35      209  |   +1.17  626 |   +2.18  125 |  +16.67  462 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Lulu Twidale              =  +3.34      330  |   +2.08  266 |   +1.26  463 |  +20.64  348 |  California
 252  Nuria Jurjo               =  +3.34      214  |   +1.38  526 |   +1.96  193 |  +21.98  307 |  Miami (OH)
 253  Meghan Andersen           =  +3.34      273  |   +1.69  404 |   +1.65  306 |   +9.67  749 |  Fairfield
 254  Alexia Weaver             =  +3.34      283  |   +1.79  353 |   +1.55  340 |  +15.86  487 |  Louisiana Tech
 255  Tatum Greene              =  +3.34      256  |   +1.46  490 |   +1.88  222 |  +20.64  349 |  Florida St.
 256  Tzoana Tampakou           =  +3.33      218  |   +1.34  554 |   +2.00  178 |  +21.74  314 |  Kansas St.
 257  Keziah Lofton             =  +3.33       99  |   +1.11  659 |   +2.22  122 |  +46.60   13 |  Oklahoma
 258  Bri McDaniel              =  +3.33      218  |   +1.98  293 |   +1.34  429 |  +18.39  410 |  Maryland
 259  Kennadi Williams          =  +3.33      198  |   +0.83  840 |   +2.50   73 |  +32.25   96 |  Nebraska
 260  Ambrosia Cole             =  +3.32      328  |   +0.95  761 |   +2.37   94 |  +16.00  484 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Mya Babbitt               =  +3.31      232  |   +2.58  161 |   +0.74  826 |  +24.72  241 |  Iowa St.
 262  Danyella Mporokoso        =  +3.31      281  |   +3.54   57 |   -0.23 1815 |  +18.94  393 |  Illinois St.
 263  Jessica Peterson          =  +3.31      280  |   +0.87  807 |   +2.43   82 |  +14.24  544 |  Auburn
 264  Gina Garcia               =  +3.30      374  |   +2.36  201 |   +0.94  651 |  +17.14  445 |  Kansas St.
 265  Ehis Etute                =  +3.30      349  |   +3.61   54 |   -0.31 1905 |  +16.01  483 |  Oregon
 266  Isimenme Ozzy-Momodu      =  +3.30      173  |   +2.33  208 |   +0.96  637 |  +26.63  190 |  Oklahoma
 267  Kalysta Martin            =  +3.29      169  |   +1.65  418 |   +1.64  310 |  +14.28  541 |  North Texas
 268  Kennedie Shuler           =  +3.28      294  |   +2.37  196 |   +0.90  683 |   +7.92  852 |  Oregon St.
 269  Ruby Perkins              =  +3.28      316  |   +1.09  675 |   +2.19  124 |  +21.06  334 |  California
 270  Lainie Douglas            =  +3.28      245  |   +1.70  400 |   +1.58  328 |  +12.15  627 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Fatou Diakite             =  +3.28      273  |   +2.61  151 |   +0.67  881 |  +15.02  509 |  South Fla.
 272  Jacy Weisbrod             =  +3.26      104  |   +1.10  668 |   +2.16  129 |  +36.95   54 |  Butler
 273  Brooke Quarles-Daniels    =  +3.25       86  |   +1.37  532 |   +1.88  223 |  +40.47   36 |  South Carolina
 274  Madison Greene            =  +3.24      222  |   +1.24  596 |   +2.00  177 |  +30.67  116 |  Vanderbilt
 275  Gianna Corbitt            =  +3.24      234  |   +1.51  469 |   +1.72  285 |  +26.61  194 |  Miami (FL)
 276  Saniya Jackson            =  +3.23      296  |   +1.36  538 |   +1.86  227 |  +25.55  220 |  Butler
 277  Nya Smith                 =  +3.23      335  |   +1.76  378 |   +1.46  378 |  +16.18  473 |  Georgia
 278  Olivia Vukosa             =  +3.22      160  |   +0.52 1077 |   +2.70   59 |  +16.80  457 |  UConn
 279  Madison Morson            =  +3.22      209  |   +1.26  587 |   +1.96  191 |  +26.62  192 |  Arizona St.
 280  Amori Jarrett             =  +3.21      189  |   +1.48  483 |   +1.73  283 |  +17.76  426 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Elsa Lemmilä              =  +3.21      253  |   +0.39 1161 |   +2.81   48 |  +20.47  354 |  Ohio St.
 282  Skye Belker               =  +3.20      341  |   +1.16  631 |   +2.04  167 |   +9.54  759 |  Princeton
 283  Katie Collins             =  +3.19      311  |   +2.63  147 |   +0.56  994 |  +10.30  712 |  Penn
 284  Jocelyn Faison            =  +3.18      168  |   +1.29  573 |   +1.89  218 |  +23.90  255 |  Iowa
 285  Ayanna-Sarai Darrington   =  +3.17      165  |   +1.91  321 |   +1.26  464 |  +30.24  122 |  Arizona St.
 286  Mecailin Marshall         =  +3.17      219  |   +1.38  522 |   +1.79  258 |  +18.12  416 |  Colorado
 287  EJ Bender                 =  +3.16      157  |   +2.78  125 |   +0.38 1149 |  +10.72  695 |  Villanova
 288  Rachel Thatcher           =  +3.15      315  |   +2.18  240 |   +0.97  633 |  +10.54  704 |  Penn
 289  Macie Arzner              =  +3.14      174  |   +1.67  413 |   +1.47  374 |  +30.71  114 |  Pittsburgh
 290  Milena Lund               =  +3.14      125  |   +1.77  376 |   +1.37  415 |  +23.33  268 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Journey Houston           =  +3.14      198  |   +2.16  245 |   +0.98  626 |  +22.21  300 |  Iowa
 292  Ellie Muller              =  +3.11      190  |   +2.81  122 |   +0.30 1234 |  +21.96  308 |  Missouri
 293  Cali Smallwood            =  +3.11      164  |   +2.63  144 |   +0.48 1075 |  +27.25  173 |  Mississippi St.
 294  Logan Nissley             =  +3.11      144  |   +2.23  231 |   +0.88  704 |  +31.77  101 |  Nebraska
 295  Hope Hassmann             =  +3.11      234  |   +2.41  186 |   +0.70  851 |  +16.93  452 |  Idaho
 296  Olivia Jones              =  +3.10      378  |   +2.37  197 |   +0.73  830 |   +6.99  917 |  Harvard
 297  Pania Davis               =  +3.09      117  |   +2.28  221 |   +0.81  758 |  +36.68   57 |  Southern California
 298  Fatmata Janneh            =  +3.09      244  |   +2.17  244 |   +0.92  674 |  +26.31  202 |  Tennessee
 299  Hannah Chicken            =  +3.08      273  |   +1.19  620 |   +1.89  217 |  +18.48  407 |  Illinois St.
 300  Shannon Dowell            =  +3.07      281  |   +1.86  338 |   +1.22  489 |  +20.39  355 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Saniyah Craig             =  +3.07      292  |   +1.84  345 |   +1.23  478 |  +11.13  672 |  Temple
 302  Ella Uriarte              =  +3.06      229  |   +1.88  329 |   +1.18  510 |  +16.78  458 |  Idaho
 303  Mara Braun                =  +3.06      304  |   +2.14  253 |   +0.92  669 |  +18.68  401 |  Minnesota
 304  Taylor Barbot             =  +3.04      297  |   +2.32  213 |   +0.72  837 |  +26.69  187 |  Pittsburgh
 305  Jayda Brown               =  +3.04      187  |   +0.21 1321 |   +2.83   46 |  +26.24  203 |  Tulane
 306  Alisa Williams            =  +3.04      170  |   +1.93  314 |   +1.11  555 |  +25.47  223 |  Indiana
 307  Albina Syla               =  +3.03      211  |   +1.73  390 |   +1.30  447 |  +25.64  216 |  California
 308  Kambree Taylor            =  +3.01      199  |   +1.54  455 |   +1.48  368 |  +21.29  327 |  BYU
 309  Fliss Henderson           =  +3.01      273  |   +1.79  354 |   +1.22  487 |   +7.94  851 |  Columbia
 310  Cassie Gallagher          =  +3.01      287  |   +2.25  226 |   +0.76  806 |   +5.46 1019 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Mailien Rolf              =  +3.00      275  |   +1.67  414 |   +1.33  435 |  +12.93  599 |  SMU
 312  Milan Brown               =  +2.99      320  |   +0.09 1421 |   +2.91   39 |  +15.13  507 |  Georgia
 313  Clare Coyle               =  +2.98      328  |   +1.23  600 |   +1.75  269 |  +13.16  587 |  Furman
 314  Lay Fantroy               =  +2.97      269  |   +1.16  634 |   +1.81  247 |  +23.25  275 |  Texas St.
 315  Jasmine Bascoe            =  +2.97      400  |   +2.42  184 |   +0.55 1007 |   +2.91 1218 |  Villanova
 316  Jacey Boesel              =  +2.97      166  |   +1.44  500 |   +1.53  353 |  +19.48  376 |  Idaho
 317  Nevaeh Thomas             =  +2.97      319  |   +2.07  274 |   +0.90  686 |  +16.69  461 |  Illinois St.
 318  Amber Tretter             =  +2.96      196  |   +0.92  773 |   +2.03  168 |  +22.32  298 |  Miami (OH)
 319  Arisa Ihara               =  +2.95      298  |   +2.30  218 |   +0.65  905 |  +16.54  465 |  Richmond
 320  Jhai Johnson              =  +2.94      184  |   +1.39  516 |   +1.55  338 |  +31.95   98 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Shay Bollin               =  +2.94      181  |   +1.98  294 |   +0.96  640 |  +21.19  332 |  Wisconsin
 322  Anete Adler               =  +2.93      106  |   +1.93  313 |   +1.00  613 |  +27.11  177 |  Colorado
 323  Zennia Thomas             =  +2.92      243  |   +2.26  223 |   +0.66  890 |  +23.26  273 |  Rutgers
 324  Martina Borrellas         =  +2.92      229  |   +2.34  207 |   +0.59  965 |  +14.84  513 |  Rhode Island
 325  Shania James              =  +2.91      310  |   +1.00  732 |   +1.92  206 |  +11.66  646 |  SMU
 326  Stailee Heard             =  +2.91      339  |   +2.34  204 |   +0.56  990 |  +21.21  331 |  Oklahoma St.
 327  Zoe Borter                =  +2.91      246  |   +1.23  602 |   +1.68  302 |  +14.05  551 |  UC Santa Barbara
 328  Madalena Amaro            =  +2.90      291  |   +0.61 1009 |   +2.29  108 |  +11.94  637 |  Monmouth
 329  Ariyana Cradle            =  +2.90      196  |   +1.18  623 |   +1.72  286 |  +28.58  151 |  Louisville
 330  Marya Boiko               =  +2.90      108  |   +1.13  645 |   +1.77  262 |  +35.27   66 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Clarence Djuela           =  +2.88       94  |   +1.08  681 |   +1.81  248 |  +28.84  145 |  Georgetown
 332  Brynn McGaughy            =  +2.88      222  |   +2.05  277 |   +0.82  749 |  +25.17  230 |  Washington
 333  Maya Hernandez            =  +2.87      239  |   +1.48  481 |   +1.39  403 |  +14.40  537 |  LMU (CA)
 334  Savannah Catalon          =  +2.87      378  |   +0.75  903 |   +2.13  136 |   +2.16 1281 |  Seton Hall
 335  Nikki Kerstein            =  +2.87      157  |   +1.12  653 |   +1.75  272 |  +25.71  214 |  Wisconsin
 336  Zoe Best                  =  +2.87      277  |   +0.99  738 |   +1.88  220 |   +4.10 1125 |  Charlotte
 337  Josephine Fontana         =  +2.87      264  |   +1.78  364 |   +1.09  567 |  +18.10  417 |  Richmond
 338  Rhyan Mogel               =  +2.87      217  |   +1.01  728 |   +1.86  230 |  +16.01  482 |  Portland
 339  Kaylah Turner             =  +2.87      303  |   +2.75  129 |   +0.11 1433 |  +10.03  723 |  Temple
 340  Jana El Alfy              =  +2.86      118  |   +0.97  750 |   +1.90  215 |  +22.57  293 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Ciara Byars               =  +2.86       83  |   +1.44  501 |   +1.42  392 |  +47.42   12 |  Michigan
 342  Gigi Bower                =  +2.85      123  |   +1.55  453 |   +1.31  444 |  +13.95  556 |  Ohio
 343  Katie Fiso                =  +2.85      407  |   +3.83   45 |   -0.98 2515 |  +13.63  571 |  Oregon
 344  Phoenix Stotijn           =  +2.85      259  |   +1.02  724 |   +1.83  238 |  +14.70  521 |  Auburn
 345  Taylor Barnes             =  +2.85      319  |   +1.56  447 |   +1.29  453 |  +20.67  347 |  California
 346  Mary Ashley Stevenson     =  +2.84      270  |   +1.03  719 |   +1.81  244 |   +9.34  776 |  Columbia
 347  Samantha Voll             =  +2.84      157  |   +1.47  486 |   +1.37  416 |  +12.56  615 |  St. Thomas (MN)
 348  Aga Makurat               =  +2.83      320  |   +1.85  340 |   +0.98  628 |  +16.49  466 |  Florida St.
 349  Ny'Ceara Pryor            =  +2.83      311  |   +1.68  412 |   +1.15  530 |  +14.74  517 |  St. John's (NY)
 350  Savannah Henderson        =  +2.82      254  |   +2.65  141 |   +0.17 1365 |  +19.53  371 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Destiny Agubata           =  +2.81      318  |   +2.67  140 |   +0.14 1402 |   +9.32  778 |  Georgetown
 352  Saniya Burks              =  +2.80      313  |   +1.69  403 |   +1.11  553 |  +22.23  299 |  Texas St.
 353  Nevaeh Foster             =  +2.80      276  |   +1.47  487 |   +1.33  434 |  +11.19  669 |  UIC
 354  Jasmine Brown-Hagger      =  +2.80      175  |   +2.61  150 |   +0.19 1349 |  +34.97   70 |  Illinois
 355  Mafalda Monteiro          =  +2.80      174  |   +0.79  869 |   +2.01  174 |  +13.02  594 |  Bowling Green
 356  Lola Donez                =  +2.79      217  |   +0.82  846 |   +1.97  187 |  +16.11  477 |  Fresno St.
 357  Natassja Kolff            =  +2.79       83  |   +1.09  672 |   +1.70  295 |  +39.18   39 |  Rutgers
 358  Kyndal Walker             =  +2.79      143  |   +1.45  495 |   +1.33  437 |   +6.41  954 |  Georgia Tech
 359  Kymora Johnson            =  +2.77      352  |   +3.00  102 |   -0.23 1818 |   +8.19  835 |  Virginia
 360  Candy Edokpaigbe          =  +2.75      316  |   +1.05  704 |   +1.70  294 |  +11.92  639 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Emily Fisher              =  +2.75      150  |   +0.71  931 |   +2.04  166 |  +31.33  107 |  Nebraska
 362  Aurora Sørbye             =  +2.73      287  |   +2.44  182 |   +0.30 1241 |  +13.68  569 |  Wake Forest
 363  Grace McCallop            =  +2.73      198  |   +0.80  856 |   +1.92  204 |  +21.66  315 |  Arkansas
 364  Kelsey Joens              =  +2.72      277  |   +1.29  574 |   +1.43  389 |   +3.77 1152 |  Villanova
 365  Camdyn Nelson             =  +2.72      337  |   +2.40  189 |   +0.32 1219 |   +6.31  961 |  Northwestern
 366  Aneisha Scott             =  +2.71      349  |   +2.51  175 |   +0.20 1336 |  +14.65  523 |  Richmond
 367  Delaney Gibb              =  +2.70      297  |   +1.98  296 |   +0.73  833 |  +18.59  403 |  BYU
 368  Jordan Marshall           =  +2.70      253  |   +0.55 1056 |   +2.15  131 |  +16.17  475 |  Louisiana Tech
 369  Kennedy Simpson           =  +2.70      145  |   +1.51  468 |   +1.18  508 |  +29.56  138 |  Tulane
 370  Zawadi Ogot               =  +2.69      183  |   +0.95  758 |   +1.74  280 |  +17.55  435 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Maysen Hill               =  +2.68      239  |   +2.10  262 |   +0.58  968 |  +28.60  148 |  Pittsburgh
 372  Kassie Ingram             =  +2.68      234  |   +0.72  918 |   +1.95  198 |   +7.48  884 |  Marshall
 373  Natasa Tausova            =  +2.67      172  |   +1.87  333 |   +0.81  766 |  +17.18  443 |  San Francisco
 374  Delanie Hill              =  +2.67      275  |   +2.33  209 |   +0.34 1198 |  +13.08  590 |  Rhode Island
 375  Addison Deal              =  +2.67      275  |   +3.28   79 |   -0.61 2196 |  +15.88  485 |  Wisconsin
 376  Ellie Brueggemann         =  +2.66      174  |   +3.15   91 |   -0.49 2070 |  +24.23  251 |  Oklahoma St.
 377  Halle Vice                =  +2.66       97  |   +1.26  586 |   +1.40  398 |  +25.95  208 |  Marquette
 378  Lourdes Da Silva Costa    =  +2.66      339  |   +0.80  863 |   +1.86  229 |   +9.22  786 |  George Mason
 379  Tori Schlagel             =  +2.66      262  |   +1.22  605 |   +1.44  387 |   +9.92  729 |  South Dakota
 380  Laura Williams            =  +2.65      154  |   +0.85  825 |   +1.81  249 |  +27.76  162 |  Southern California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Bree Robinson             =  +2.65      364  |   +0.55 1060 |   +2.10  148 |   +9.80  739 |  James Madison
 382  Aliyahna Morris           =  +2.65      261  |   +1.77  374 |   +0.88  703 |   +5.07 1050 |  Arizona
 383  Zoey Ward                 =  +2.64      379  |   +2.38  195 |   +0.26 1265 |  +10.97  681 |  DePaul
 384  Ines Goryanova            =  +2.63      153  |   +1.86  336 |   +0.77  787 |  +34.62   71 |  Baylor
 385  Sitaya Fagan              =  +2.63      149  |   +2.15  249 |   +0.48 1066 |  +32.50   95 |  Southern California
 386  Evalyse Cole              =  +2.63      259  |   +0.54 1064 |   +2.09  151 |   +5.21 1040 |  Toledo
 387  Reychel Douglas           =  +2.63      142  |   +0.92  774 |   +1.71  287 |  +22.74  291 |  Rice
 388  Maggie Mendelson          =  +2.63      212  |   -0.18 1660 |   +2.80   50 |   +9.87  731 |  Pepperdine
 389  Kaniya Boyd               =  +2.63      277  |   +0.93  769 |   +1.69  299 |  +14.81  516 |  Texas A&M
 390  Sydney Benally            =  +2.62      263  |   +1.32  560 |   +1.30  446 |  +18.91  394 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Lainey Spear              =  +2.62      180  |   +1.64  424 |   +0.98  625 |  +17.42  436 |  Portland
 392  Maddyn Greenway           =  +2.62      162  |   +1.41  509 |   +1.21  495 |  +36.81   56 |  Kentucky
 393  Bralyah Miller            =  +2.62       92  |   +1.95  301 |   +0.66  887 |  +21.31  326 |  North Texas
 394  Dakota Howard             =  +2.62      220  |   +0.46 1120 |   +2.16  128 |  +17.71  428 |  Georgia
 395  LA Sneed                  =  +2.62      206  |   +2.70  136 |   -0.08 1654 |  +26.99  180 |  Oklahoma St.
 396  Aaliyah Roberson          =  +2.62      277  |   +2.49  176 |   +0.13 1417 |  +26.32  201 |  Alabama
 397  Charnelle Hoof            =  +2.61      232  |   +0.53 1073 |   +2.09  152 |   +4.80 1075 |  Nicholls
 398  Khady Leye                =  +2.61      267  |   +3.41   63 |   -0.80 2372 |  +11.42  655 |  NC State
 399  Addison Harris            =  +2.61      158  |   -0.12 1607 |   +2.72   57 |   +7.26  901 |  Montana St.
 400  Mataya Gayle              =  +2.60      308  |   +2.59  157 |   +0.01 1540 |   +9.02  794 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Ky'She Lunan              =  +2.60      277  |   +1.00  731 |   +1.60  323 |  +13.92  559 |  NC State
 402  Brooke Coffey             =  +2.60      103  |   +0.48 1098 |   +2.11  141 |  +41.72   31 |  Alabama
 403  Niamya Holloway           =  +2.59      209  |   +0.19 1339 |   +2.40   87 |   +8.90  800 |  Creighton
 404  Mariam Traore             =  +2.59      107  |   +2.01  286 |   +0.58  976 |  +27.99  157 |  BYU
 405  Blessing Adebanjo         =  +2.58      173  |   +0.19 1345 |   +2.39   88 |  +19.87  363 |  Georgia
 406  Riley Makalusky           =  +2.58      167  |   +1.45  498 |   +1.13  542 |  +26.17  206 |  Tennessee
 407  Ahrray Young              =  +2.57      201  |   +0.84  832 |   +1.73  284 |   +9.63  754 |  UC Irvine
 408  Bonnie Deas               =  +2.56      186  |   +0.59 1025 |   +1.97  190 |  +21.26  330 |  UCLA
 409  Lauren Olsen              =  +2.55      259  |   +2.48  178 |   +0.07 1474 |  +11.06  676 |  California Baptist
 410  Emily McDonald            =  +2.55      168  |   +2.31  215 |   +0.24 1298 |  +33.88   79 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Mia Moore                 =  +2.55      317  |   +1.02  723 |   +1.53  349 |  +17.20  442 |  Clemson
 412  Grace Oliver              =  +2.55      250  |   +1.93  310 |   +0.61  929 |   +7.88  856 |  Boston College
 413  Esmeralda Enriquez        =  +2.54      327  |   +2.16  246 |   +0.38 1152 |  +19.85  365 |  Houston
 414  Ines Noguero              =  +2.54      241  |   +1.71  397 |   +0.83  743 |   +7.76  865 |  Georgia Tech
 415  Sophie Glancey            =  +2.53      276  |   +2.74  131 |   -0.21 1787 |   +9.85  735 |  Santa Clara
 416  Callin Hake               =  +2.53      263  |   +0.94  768 |   +1.59  325 |  +20.94  337 |  Oklahoma St.
 417  Ally Sweeney              =  +2.51      376  |   +2.51  173 |   -0.00 1559 |  +13.74  566 |  Richmond
 418  Alyssa Ervin              =  +2.50      332  |   +1.82  348 |   +0.69  864 |  +12.40  622 |  Furman
 419  Olivia Anderson           =  +2.50      139  |   +0.60 1020 |   +1.90  213 |  +18.70  400 |  UC Santa Barbara
 420  Gracie Grzesk             =  +2.50      175  |   +2.78  124 |   -0.28 1861 |  +10.29  713 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Emilee Skinner            =  +2.49      163  |   +1.21  608 |   +1.28  455 |  +17.28  438 |  Duke
 422  Rhema Collins             =  +2.49      193  |   +1.72  391 |   +0.77  790 |  +16.07  478 |  Texas Tech
 423  Stefanie Ingram           =  +2.49      337  |   +1.84  344 |   +0.65  901 |  +12.01  632 |  South Fla.
 424  Vittoria Blasigh          =  +2.48      449  |   +2.12  257 |   +0.36 1175 |  +11.19  668 |  UCF
 425  Mikaia Litza              =  +2.48      398  |   +2.61  154 |   -0.13 1709 |  +10.82  690 |  DePaul
 426  Alancia Ramsey            =  +2.47      251  |   +1.69  401 |   +0.78  780 |  +25.51  221 |  Pittsburgh
 427  Jadyn Donovan             =  +2.47       95  |   +0.59 1024 |   +1.88  221 |  +25.56  219 |  Duke
 428  Jamison Philip            =  +2.47      153  |   +0.64  984 |   +1.83  237 |   +8.69  811 |  Montana St.
 429  Asha Sra                  =  +2.47      145  |   +0.02 1488 |   +2.45   78 |  +24.82  238 |  Tulane
 430  Kimora Fields             =  +2.46      166  |   +1.34  555 |   +1.13  545 |  +24.24  248 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Grace Ezebilo             =  +2.46      338  |   +0.65  980 |   +1.81  246 |   +9.37  773 |  SMU
 432  Martina Anyango           =  +2.44      194  |   +1.71  394 |   +0.73  832 |  +17.10  447 |  Texas Tech
 433  Tiara Thompson            =  +2.44      153  |   +0.21 1319 |   +2.23  121 |  +17.83  425 |  UNCW
 434  Shayla Smith              =  +2.43      306  |   +1.07  685 |   +1.36  422 |   +9.81  737 |  Temple
 435  Mary Carter               =  +2.43      329  |   +1.53  457 |   +0.90  688 |  +10.20  716 |  Wake Forest
 436  Alicia Newell             =  +2.43      302  |   +1.52  462 |   +0.90  684 |   +5.96  988 |  George Washington
 437  Amiya Joyner              =  +2.42      179  |   +1.94  307 |   +0.48 1067 |  +30.88  111 |  Louisville
 438  Bella Flemings            =  +2.42      193  |   +1.47  488 |   +0.95  646 |  +15.82  488 |  Duke
 439  Logyn Greer               =  +2.42      229  |   +1.09  673 |   +1.33  438 |  +16.05  480 |  Colorado
 440  Alisha Peavy              =  +2.41      229  |   +0.88  800 |   +1.53  348 |  +18.75  398 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Laniah Wills              =  +2.41      165  |   +2.63  145 |   -0.22 1804 |  +26.24  204 |  Butler
 442  Shailyn Pinkney           =  +2.41      105  |   +1.02  725 |   +1.39  405 |  +13.55  576 |  Seton Hall
 443  Sa'Myah Smith             =  +2.40      230  |   +1.65  421 |   +0.76  804 |  +22.98  284 |  Oklahoma
 444  Adaline Sheplee           =  +2.40      261  |   +2.20  235 |   +0.20 1339 |  +14.41  535 |  Wisconsin
 445  Talexa Weeter             =  +2.40      152  |   +0.42 1145 |   +1.97  188 |  +27.49  170 |  Oklahoma St.
 446  Maggie Warpus             =  +2.39      169  |   +0.64  985 |   +1.75  268 |  +10.68  698 |  Oregon St.
 447  Jill Jekot                =  +2.39      234  |   +1.59  435 |   +0.79  774 |   +1.01 1373 |  Saint Joseph's
 448  LaNae' Corbett            =  +2.38      200  |   +0.01 1499 |   +2.37   93 |   +8.99  797 |  Elon
 449  Kendall Bennett           =  +2.38      400  |   +1.65  420 |   +0.73  829 |   +1.84 1311 |  Binghamton
 450  Maya Anderson             =  +2.38      102  |   +0.28 1269 |   +2.10  144 |  +30.05  128 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Kierra Morrow             =  +2.38      200  |   +0.33 1213 |   +2.05  164 |   +6.75  927 |  Elon
 452  Saniyah King              =  +2.37      256  |   -0.06 1558 |   +2.42   84 |   +3.73 1157 |  Seton Hall
 453  Tiffany Barbosa           =  +2.36      112  |   +2.02  282 |   +0.35 1189 |  +22.41  297 |  Portland
 454  Kate Clarke               =  +2.35      375  |   +1.52  464 |   +0.83  739 |  +11.60  649 |  DePaul
 455  Chloe Sotell              =  +2.35       95  |   +1.53  460 |   +0.83  747 |  +35.21   67 |  Maryland
 456  Addy Brown                =  +2.35      206  |   +1.32  562 |   +1.03  598 |  +19.09  387 |  UCLA
 457  Emily McElmurry           =  +2.34      238  |   +1.74  389 |   +0.60  948 |   +6.56  941 |  Eastern Wash.
 458  Kylee Fox                 =  +2.34      249  |   +2.85  119 |   -0.50 2086 |  +10.62  700 |  Santa Clara
 459  Jailyn Banks              =  +2.34      231  |   +0.26 1285 |   +2.09  153 |  +14.42  534 |  Georgia
 460  Adeang Ring               =  +2.34      164  |   +1.41  511 |   +0.93  660 |  +12.63  610 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Taya Ellis                =  +2.34      194  |   +0.58 1032 |   +1.76  266 |  +25.43  225 |  Butler
 462  Johanna Potter            =  +2.34      190  |   +0.02 1486 |   +2.32  103 |  +10.86  689 |  Stony Brook
 463  Tayla Thomas              =  +2.34      170  |   +1.91  318 |   +0.42 1110 |  +21.39  324 |  Minnesota
 464  Maia Jones                =  +2.33      250  |   +3.23   84 |   -0.90 2445 |  +10.22  714 |  Santa Clara
 465  Chrysta Narcisse          =  +2.33      251  |   +0.35 1200 |   +1.98  180 |  +14.06  550 |  Southern Miss.
 466  Dani Carnegie             =  +2.33      271  |   +1.41  510 |   +0.92  671 |  +18.79  396 |  Iowa
 467  Olivia Jones              =  +2.33      293  |   +1.52  463 |   +0.81  765 |  +25.02  235 |  Vanderbilt
 468  Morgan Stewart            =  +2.33      279  |   +1.85  342 |   +0.48 1074 |  +17.22  441 |  Florida St.
 469  Meadow Roland             =  +2.32      248  |   +1.28  578 |   +1.04  591 |   +2.54 1248 |  UNLV
 470  Gracie Merkle             =  +2.32      177  |   +1.43  502 |   +0.89  697 |  +21.05  336 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Amayah Garcia             =  +2.32      177  |   +1.94  308 |   +0.38 1154 |  +23.50  265 |  Washington
 472  Skylar Forbes             =  +2.32      286  |   +1.75  384 |   +0.57  988 |  +15.03  508 |  West Virginia
 473  Jaliya Davis              =  +2.32      296  |   +1.75  385 |   +0.57  985 |  +11.29  660 |  Kansas
 474  Raina Tomasicka           =  +2.31      240  |   +0.39 1162 |   +1.92  205 |  +12.79  605 |  New Mexico St.
 475  Alyssa Sand               =  +2.31      183  |   +0.98  743 |   +1.33  439 |   +9.26  784 |  St. Thomas (MN)
 476  Kamora Pruitt             =  +2.31      184  |   +0.78  876 |   +1.53  351 |  +12.41  621 |  NC State
 477  Jaeden Pratt              =  +2.30      217  |   +1.20  615 |   +1.11  558 |  +18.56  404 |  Illinois St.
 478  Karina Bystry             =  +2.30      202  |   +1.14  639 |   +1.15  525 |  +24.02  253 |  Butler
 479  Aina Cargol               =  +2.29      328  |   +0.61 1010 |   +1.68  303 |  +11.37  656 |  San Francisco
 480  Olivia Hamlin             =  +2.29      302  |   +2.37  199 |   -0.07 1639 |  +17.05  448 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Danielle Osho             =  +2.29      263  |   +1.11  662 |   +1.18  506 |  +12.36  623 |  Auburn
 482  Deb Okechukwu             =  +2.28       95  |   +1.57  444 |   +0.72  839 |  +19.98  360 |  Stony Brook
 483  Brooke Moore              =  +2.28      134  |   +0.80  857 |   +1.48  366 |  +22.75  290 |  St. John's (NY)
 484  Tabitha Betson            =  +2.28      183  |   +1.28  581 |   +1.00  614 |  +28.22  154 |  Michigan St.
 485  Gabby Spink               =  +2.28      183  |   +0.53 1072 |   +1.75  270 |  +13.05  591 |  Saint Louis
 486  Dyani Ananiev             =  +2.28      196  |   +1.17  624 |   +1.10  560 |  +13.36  581 |  Portland
 487  Yu Han Lin                =  +2.28      267  |   +1.64  423 |   +0.64  911 |   +3.47 1175 |  Marquette
 488  Payton Hull               =  +2.27      210  |   +1.24  595 |   +1.04  593 |  +14.85  512 |  Abilene Christian
 489  Aryss Macktoon            =  +2.27      158  |   +0.82  849 |   +1.46  379 |  +22.52  294 |  Mississippi St.
 490  Olivia Tucker             =  +2.27       93  |   +1.35  551 |   +0.92  667 |  +27.68  164 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Kayla Nelms               =  +2.26      163  |   +2.40  188 |   -0.14 1721 |  +29.50  139 |  Baylor
 492  Crystal Henderson         =  +2.26      329  |   +1.59  438 |   +0.67  875 |  +20.73  341 |  Texas St.
 493  Jordan Speiser            =  +2.25      286  |   +1.12  656 |   +1.13  539 |  +19.18  385 |  Oklahoma
 494  Evelina Otto              =  +2.25      158  |   +1.78  366 |   +0.47 1076 |  +19.30  381 |  Utah
 495  Ayanna Patterson          =  +2.24       83  |   +1.58  440 |   +0.67  884 |  +43.13   24 |  Kentucky
 496  Leah Brooks               =  +2.24      144  |   +0.44 1130 |   +1.80  251 |  +32.67   92 |  Alabama
 497  Lilly Williams            =  +2.24      104  |   +1.55  451 |   +0.69  858 |  +31.36  106 |  Michigan St.
 498  Mekhia Chase              =  +2.24      239  |   +1.79  356 |   +0.45 1086 |  +13.93  558 |  Fresno St.
 499  Maya Foz                  =  +2.24      232  |   +1.16  632 |   +1.07  571 |   +9.40  771 |  Grand Canyon
 500  Ja'Quoia Jones-Brown      =  +2.23      202  |   +1.35  546 |   +0.88  705 |  +13.80  565 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jaylah Lampley            =  +2.23      343  |   +1.10  666 |   +1.13  540 |  +18.53  405 |  Rutgers
 502  Jillian Huerter           =  +2.22      217  |   +1.81  351 |   +0.41 1123 |   +7.74  866 |  Fairfield
 503  Aubrey Beckham            =  +2.22      243  |   +0.13 1389 |   +2.09  149 |  +17.26  440 |  Georgia
 504  Madison O'Connor          =  +2.22      124  |   +0.26 1278 |   +1.96  192 |   +8.52  817 |  Montana St.
 505  Sharni Reisinger          =  +2.22      191  |   +0.17 1361 |   +2.05  163 |  +12.58  614 |  Davidson
 506  Peyton Gerdes             =  +2.21      308  |   +0.89  797 |   +1.32  442 |  +11.68  645 |  High Point
 507  Brittani Wells            =  +2.21      280  |   +1.39  521 |   +0.82  752 |  +14.47  530 |  Louisiana Tech
 508  Khyala Ngodu              =  +2.20      237  |   +0.56 1051 |   +1.64  314 |  +15.69  493 |  West Virginia
 509  Dora Toman                =  +2.19      223  |   +1.16  635 |   +1.03  595 |  +17.95  423 |  Tulsa
 510  Tanja Valancic            =  +2.19      272  |   +1.50  475 |   +0.69  860 |   -0.47 1503 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Johnea Donahue            =  +2.19      306  |   +2.53  168 |   -0.34 1931 |   +8.75  808 |  Georgetown
 512  Doneelah Washington       =  +2.18      212  |   +0.91  777 |   +1.27  458 |  +21.77  312 |  Ole Miss
 513  Ana Pinheiro              =  +2.18      195  |   +1.38  527 |   +0.80  771 |  +16.87  454 |  Idaho
 514  Caliyah DeVillasee        =  +2.18      326  |   +1.50  472 |   +0.68  872 |   +6.35  959 |  Cincinnati
 515  Sophie Swanson            =  +2.18      304  |   +2.34  206 |   -0.16 1744 |   +4.31 1103 |  Dayton
 516  Jordin Blackmon           =  +2.17      235  |   +0.98  748 |   +1.20  497 |  +17.61  431 |  Rice
 517  Hila Karsh                =  +2.17      157  |   +1.49  479 |   +0.68  869 |  +12.62  611 |  Xavier
 518  Riley Weiss               =  +2.17      341  |   +2.06  276 |   +0.11 1440 |   +6.48  948 |  Columbia
 519  Kennedy Austin            =  +2.16      254  |   +1.43  503 |   +0.74  822 |  +11.70  644 |  UMBC
 520  Breona Hurd               =  +2.16      283  |   +1.89  327 |   +0.27 1256 |   +7.54  881 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Leah Harmon               =  +2.16      209  |   +1.46  491 |   +0.70  850 |  +19.93  361 |  Minnesota
 522  Natalia Chavez            =  +2.16      117  |   +1.57  443 |   +0.58  973 |  +18.16  415 |  Abilene Christian
 523  Kailyn Fields             =  +2.15      233  |   +1.04  708 |   +1.11  556 |   +4.30 1105 |  Radford
 524  Thalia Shepard            =  +2.15      229  |   +0.02 1493 |   +2.14  135 |   +1.96 1299 |  Towson
 525  Anya McKenzie             =  +2.14      131  |   +1.40  514 |   +0.75  811 |  +17.27  439 |  New Hampshire
 526  Nylah Wilson              =  +2.14      151  |   +0.92  775 |   +1.23  483 |  +19.00  389 |  West Virginia
 527  Hailey Adams              =  +2.14      330  |   -0.11 1601 |   +2.25  117 |  +14.04  552 |  Rice
 528  Mariah Clayton            =  +2.14      235  |   +1.64  426 |   +0.50 1049 |  +14.45  533 |  Southern Miss.
 529  Rylee Little              =  +2.13      189  |   +1.39  518 |   +0.75  815 |  +20.94  338 |  Utah
 530  Jalynn Bristow            =  +2.13      310  |   +0.14 1382 |   +1.99  179 |  +12.89  602 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Rachael Okokoh            =  +2.12      141  |   -0.24 1731 |   +2.37   95 |  +25.79  210 |  Ole Miss
 532  Marley Washenitz          =  +2.12      194  |   +1.96  300 |   +0.16 1373 |   +4.70 1080 |  UNLV
 533  Laura Vilcinskas          =  +2.12      119  |   +1.62  429 |   +0.49 1058 |  +35.39   65 |  TCU
 534  Jess Ross                 =  +2.12      227  |   +1.21  607 |   +0.91  680 |   +2.76 1229 |  Massachusetts
 535  Alyssa Latham             =  +2.12      193  |   +1.36  542 |   +0.76  805 |  +18.29  413 |  Virginia Tech
 536  Eve Alexander             =  +2.11      143  |   +0.91  776 |   +1.20  502 |   +7.52  882 |  FGCU
 537  Grace Kingery             =  +2.11      328  |   +0.95  757 |   +1.15  523 |   -4.71 1836 |  Ball St.
 538  Leia Edwards              =  +2.11      207  |   +1.59  437 |   +0.52 1034 |   +1.07 1368 |  Lehigh
 539  Kaelyn Hamilton           =  +2.11      260  |   +2.08  265 |   +0.02 1522 |  +18.98  391 |  Houston
 540  Zania Socka-Nguemen       =  +2.11      237  |   +1.06  692 |   +1.04  590 |  +19.52  372 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Safi Kolliegbo            =  +2.11      253  |   +1.38  530 |   +0.73  831 |   +3.61 1169 |  Delaware
 542  Emma Troxell              =  +2.11      140  |   +1.17  627 |   +0.94  655 |  +17.11  446 |  Abilene Christian
 543  Natalie Wetzel            =  +2.10      170  |   +1.57  445 |   +0.53 1025 |  +26.50  195 |  Miami (FL)
 544  Aniah Alexis              =  +2.09      317  |   +0.56 1052 |   +1.53  346 |  +14.47  529 |  Rice
 545  Jenessa Cotton            =  +2.09      130  |   +0.07 1438 |   +2.02  170 |  +14.74  518 |  Sacramento St.
 546  Libby Hutton              =  +2.08      238  |   +2.51  174 |   -0.43 2027 |   +7.05  911 |  Boise St.
 547  Alexa Kinas               =  +2.07      291  |   +0.39 1165 |   +1.68  301 |  +17.04  451 |  Tulsa
 548  Leah Philpotts            =  +2.07      198  |   -0.81 2275 |   +2.88   41 |  +10.68  697 |  Stony Brook
 549  Khia Miller               =  +2.07      318  |   +1.95  306 |   +0.12 1428 |   +9.55  758 |  Georgetown
 550  Elisabeth Aegisdottir     =  +2.07      182  |   +0.94  764 |   +1.12  546 |   +2.71 1234 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Nyadieng Yiech            =  +2.06      299  |   +1.31  569 |   +0.76  807 |   +7.49  883 |  Grand Canyon
 552  Journee Hampton           =  +2.05      211  |   +1.13  650 |   +0.93  661 |   +6.33  960 |  UT Arlington
 553  Alexia Bujold             =  +2.05      304  |   +1.19  619 |   +0.86  717 |   +7.41  888 |  UAlbany
 554  Kaleo Anderson            =  +2.05      172  |   +0.19 1338 |   +1.85  231 |  +20.47  353 |  Virginia Tech
 555  Heidi Williams            =  +2.04      286  |   +0.90  789 |   +1.15  532 |  +10.40  710 |  UMBC
 556  Brilee Price              =  +2.04      125  |   +0.79  873 |   +1.25  469 |  +17.05  449 |  Austin Peay
 557  Ashanti Fox               =  +2.04      295  |   +1.53  456 |   +0.50 1043 |   +3.86 1144 |  Elon
 558  Averie Lower              =  +2.04      164  |   +1.12  652 |   +0.91  676 |  +24.84  237 |  Arizona St.
 559  Ashley Knox               =  +2.03       88  |   +1.58  442 |   +0.46 1085 |  +21.28  328 |  Auburn
 560  Kendall Puryear           =  +2.02      276  |   +0.76  892 |   +1.25  468 |  +10.13  717 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Jianna Morris             =  +2.02      346  |   +2.42  185 |   -0.40 1996 |  +12.61  613 |  Arkansas
 562  Kristina Ouimette         =  +2.01      221  |   +2.14  251 |   -0.13 1702 |   +5.80 1001 |  Green Bay
 563  Channah Gannon            =  +2.01      148  |   +0.27 1272 |   +1.75  275 |   -3.29 1722 |  Southern Ind.
 564  Lauren Johnson            =  +2.01      200  |   -0.00 1512 |   +2.02  171 |   +4.92 1062 |  Utah Valley
 565  Tutu Clayton              =  +2.01      295  |   +1.09  674 |   +0.93  665 |   +9.34  775 |  UIC
 566  Alice Veilleux            =  +2.01      319  |   +1.46  489 |   +0.55 1008 |   +2.17 1278 |  Bradley
 567  Júlia Garcia Roig         =  +2.01      282  |   +0.50 1092 |   +1.51  357 |   +6.50  945 |  Drexel
 568  Adora Nwude               =  +2.01      178  |   +0.48 1105 |   +1.53  350 |  +13.01  596 |  Wake Forest
 569  Natalya Hodge             =  +2.01      220  |   +0.45 1127 |   +1.56  336 |  +15.34  501 |  Missouri
 570  Lili Krasovec             =  +2.00      254  |   +0.09 1419 |   +1.91  208 |  +23.88  256 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kinley Asp                =  +1.99      311  |   +1.49  480 |   +0.50 1044 |   +2.86 1222 |  Marquette
 572  Brooklynn Haywood         =  +1.99      249  |   +1.82  349 |   +0.17 1360 |  +13.98  554 |  Oregon
 573  Divine Dibula             =  +1.99      252  |   +1.37  535 |   +0.62  926 |   +9.75  743 |  Monmouth
 574  Blair Baugus              =  +1.98      348  |   +0.33 1218 |   +1.66  305 |   +6.11  978 |  Middle Tenn.
 575  Knisha Godfrey            =  +1.98      153  |   +0.76  896 |   +1.23  482 |  +26.66  189 |  Ole Miss
 576  Brooke Zartman            =  +1.98      137  |   -0.09 1581 |   +2.07  156 |  +23.17  279 |  Miami (OH)
 577  Kejia Ran                 =  +1.98      181  |   +0.28 1266 |   +1.69  296 |  +12.69  608 |  Xavier
 578  Tootie Lockett            =  +1.98      228  |   +1.06  693 |   +0.92  673 |  +18.06  418 |  Mississippi St.
 579  Sylvie Jackson            =  +1.97       87  |   +0.12 1397 |   +1.84  233 |  +19.08  388 |  Davidson
 580  Katie Vasecka             =  +1.95      253  |   +2.18  238 |   -0.23 1816 |   +2.55 1247 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Addison Carr              =  +1.95      118  |   +1.06  696 |   +0.90  690 |  +26.84  186 |  Texas St.
 582  Jamisyn Stinson           =  +1.95      205  |   +1.77  373 |   +0.18 1357 |   +4.14 1119 |  North Florida
 583  Allison Heathcock         =  +1.95      257  |   +0.13 1390 |   +1.81  245 |   +5.39 1027 |  Creighton
 584  Mary-Anna Asare           =  +1.94      354  |   +1.95  304 |   -0.01 1562 |   +6.59  939 |  Virginia
 585  Lani Smallwood            =  +1.94      115  |   +0.69  942 |   +1.25  472 |  +25.33  226 |  Mississippi St.
 586  Daniela López             =  +1.94      246  |   +0.20 1333 |   +1.75  274 |   +6.19  972 |  ETSU
 587  Clare Valentine           =  +1.94      244  |   +0.37 1186 |   +1.57  331 |   +7.30  898 |  Idaho St.
 588  Marley Bell               =  +1.94      129  |   +1.77  368 |   +0.16 1374 |   +9.43  770 |  Bethune-Cookman
 589  Allie Turner              =  +1.93      355  |   +0.82  847 |   +1.11  551 |   +4.27 1108 |  Gonzaga
 590  Cyanne Coe                =  +1.93      205  |   +0.55 1058 |   +1.38  411 |   +8.47  820 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Carleigh Wenzel           =  +1.93      196  |   +0.80  859 |   +1.13  543 |  +23.62  263 |  Virginia Tech
 592  Molly Lavin               =  +1.93      216  |   +0.98  747 |   +0.95  648 |   +8.07  840 |  Drexel
 593  Manuella Alves            =  +1.92       97  |   +0.73  917 |   +1.20  498 |  +37.13   52 |  Illinois
 594  Florence Dallow           =  +1.92      143  |   +0.57 1045 |   +1.36  424 |  +17.85  424 |  Portland
 595  Madison Naro              =  +1.92      235  |   +0.79  872 |   +1.13  541 |  +11.54  650 |  UC Santa Barbara
 596  Taylee Chirrick           =  +1.92      207  |   +0.53 1075 |   +1.39  402 |   +3.21 1197 |  Montana St.
 597  Tateyoina Harris          =  +1.91      204  |   +1.33  559 |   +0.58  969 |   +4.83 1071 |  Coastal Carolina
 598  Orlagh Gormley            =  +1.90      329  |   +1.66  417 |   +0.24 1299 |   -1.93 1623 |  Providence
 599  Jordan Hunter             =  +1.90      266  |   +1.13  646 |   +0.77  791 |   +3.85 1145 |  Memphis
 600  Latazia Williamson        =  +1.90      239  |   +0.99  735 |   +0.90  682 |   +9.01  795 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ja'Kyah Smith             =  +1.90      224  |   +0.70  937 |   +1.20  500 |  +20.55  352 |  Tulane
 602  Emilie Bessell            =  +1.89      205  |   +0.91  782 |   +0.99  623 |  +10.43  709 |  Davidson
 603  Emma Briggs               =  +1.89      303  |   +0.70  935 |   +1.19  503 |  +12.83  603 |  Furman
 604  Louann Battiston          =  +1.89      340  |   +0.05 1463 |   +1.84  232 |  +13.49  577 |  Rice
 605  London Weaver             =  +1.89      153  |   +0.32 1226 |   +1.57  332 |  +15.68  495 |  Chattanooga
 606  Breanna Williams          =  +1.89      150  |   +2.00  287 |   -0.12 1691 |   +9.53  762 |  Arizona
 607  Taylor Wilson             =  +1.89      263  |   +0.66  975 |   +1.23  481 |   +4.95 1058 |  Army West Point
 608  Gianna Smith              =  +1.88       85  |   +1.06  697 |   +0.82  748 |  +22.13  305 |  Colorado St.
 609  Eva Ruse                  =  +1.88      280  |   +2.18  239 |   -0.30 1886 |   +6.57  940 |  San Diego
 610  Abigail Wright            =  +1.88      349  |   +1.01  729 |   +0.87  711 |   +5.09 1048 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kate Hollifield           =  +1.88      218  |   +0.93  771 |   +0.95  650 |  +12.94  598 |  Western Caro.
 612  Gabby Grantham-Medley     =  +1.88      227  |   +2.32  212 |   -0.44 2032 |   +9.53  760 |  Duquesne
 613  Julianna LaMendola        =  +1.88      231  |   +1.50  474 |   +0.38 1159 |  +16.04  481 |  Miami (OH)
 614  Ayanna Franks             =  +1.88      278  |   +1.32  561 |   +0.55 1002 |   +2.04 1294 |  Massachusetts
 615  Ella Weaver               =  +1.87      282  |   +0.46 1118 |   +1.41  395 |   +3.63 1167 |  Toledo
 616  Emma Broliron             =  +1.87      124  |   +0.43 1137 |   +1.44  385 |  +24.34  247 |  Michigan St.
 617  Abbey Schreacke           =  +1.87      153  |   +1.68  410 |   +0.19 1352 |  +15.44  500 |  Missouri
 618  Aniah Smith               =  +1.87      152  |   +2.03  280 |   -0.17 1754 |   +4.73 1077 |  Jacksonville
 619  Tyreona Sibley            =  +1.86      187  |   +1.28  582 |   +0.58  971 |  +17.04  450 |  Georgia
 620  Isi Etute                 =  +1.86      179  |   +1.26  591 |   +0.60  947 |  +25.08  233 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Lauryn Madsen             =  +1.85      203  |   +0.82  842 |   +1.03  596 |   +6.37  958 |  UC Irvine
 622  Emma Risch                =  +1.85      228  |   +1.69  406 |   +0.16 1377 |  +14.58  525 |  Florida St.
 623  MacKenzie Givens          =  +1.85      237  |   +1.77  372 |   +0.08 1469 |   +4.71 1079 |  Marquette
 624  Myanna Hatchette          =  +1.84      300  |   +0.72  924 |   +1.12  547 |   +4.88 1063 |  Siena
 625  Ksenija Scepanovic        =  +1.84      284  |   +0.57 1041 |   +1.27  459 |   +3.65 1165 |  Seton Hall
 626  GiGi Battle               =  +1.84      132  |   +1.96  299 |   -0.12 1697 |  +23.36  267 |  Indiana
 627  Dymonique Maxie           =  +1.84      179  |   +1.07  691 |   +0.77  789 |   +7.91  853 |  UC San Diego
 628  Nyla Brooks               =  +1.84      331  |   +2.19  236 |   -0.35 1944 |   +7.62  878 |  North Carolina
 629  Rebecca Donnelly          =  +1.84      249  |   +2.00  288 |   -0.17 1755 |   +4.67 1081 |  UC Davis
 630  Yasmeen Schmidt           =  +1.83      160  |   +1.28  580 |   +0.55 1003 |  +12.44  620 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  McKenzie Mathurin         =  +1.83      326  |   +2.93  108 |   -1.10 2605 |  +11.15  671 |  Missouri
 632  Taylor Young              =  +1.82      286  |   +1.84  343 |   -0.02 1580 |   +4.64 1085 |  Oregon St.
 633  Lauryn Swann              =  +1.82      143  |   +0.26 1276 |   +1.56  334 |  +26.85  185 |  Rutgers
 634  Queen Ikhiuwu             =  +1.81      157  |   +0.05 1462 |   +1.77  263 |  +15.24  504 |  Rhode Island
 635  Halli Poock               =  +1.81      326  |   +2.90  110 |   -1.08 2590 |   +9.05  793 |  Murray St.
 636  Reniya Kelly              =  +1.81      272  |   +1.56  446 |   +0.25 1286 |   +7.35  895 |  North Carolina
 637  Eva Hamlil                =  +1.80      184  |   +0.88  799 |   +0.92  670 |  +11.94  638 |  New Mexico St.
 638  Brooklynn Renn            =  +1.80      201  |   +1.50  476 |   +0.30 1229 |  +10.96  682 |  Kansas
 639  Asani Ceaser              =  +1.80      204  |   +1.34  553 |   +0.46 1084 |   +6.09  979 |  Harvard
 640  Whitley Rogers            =  +1.79      231  |   +1.88  330 |   -0.09 1660 |  +13.46  580 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Alexis Bordas             =  +1.78      103  |   +0.40 1157 |   +1.38  412 |  +27.12  176 |  West Virginia
 642  Samirah Mamoudou          =  +1.78      165  |   +1.62  431 |   +0.16 1382 |   +3.16 1200 |  Jacksonville
 643  Mallory Heyer             =  +1.78      319  |   +1.87  334 |   -0.09 1661 |  +14.17  548 |  Oregon
 644  Leyre Urdiain             =  +1.78       87  |   +0.86  817 |   +0.92  672 |  +25.77  211 |  Georgia Tech
 645  Sarah Rambus              =  +1.77      270  |   +0.95  759 |   +0.82  753 |  +13.67  570 |  Syracuse
 646  Chelby Jordan             =  +1.77      299  |   +1.87  335 |   -0.10 1670 |   -5.22 1870 |  Belmont
 647  Juliann Woodard           =  +1.77      368  |   +0.35 1198 |   +1.41  396 |   +9.46  767 |  High Point
 648  Lily Zeinstra             =  +1.76      320  |   +1.38  525 |   +0.38 1151 |   -0.22 1479 |  FGCU
 649  Riley Grohman             =  +1.76      156  |   +1.09  676 |   +0.67  874 |  +13.10  589 |  Abilene Christian
 650  Gina Davorija             =  +1.75      278  |   +3.36   70 |   -1.61 2865 |  +11.98  636 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  GiGi Gamble               =  +1.74      316  |   +1.36  543 |   +0.38 1153 |   +8.06  842 |  Monmouth
 652  Daejah Richmond           =  +1.74      261  |   +0.66  973 |   +1.08  570 |   +5.13 1044 |  Memphis
 653  Edessa Noyan              =  +1.74      121  |   +1.79  357 |   -0.05 1616 |  +30.83  112 |  Nebraska
 654  Alana Reddy               =  +1.73      218  |   +0.04 1468 |   +1.69  298 |   -0.37 1494 |  Lehigh
 655  Chloe Spreen              =  +1.73      135  |   +0.52 1079 |   +1.21  493 |  +16.43  468 |  Illinois St.
 656  Paloma Garcia Rosado      =  +1.73      199  |   +0.17 1355 |   +1.56  335 |   +2.82 1224 |  Hofstra
 657  Julia Dalan               =  +1.73      171  |   +0.47 1113 |   +1.27  460 |  +15.28  503 |  Portland
 658  Olivia Klanac             =  +1.73      232  |   +2.83  120 |   -1.10 2600 |   +3.44 1179 |  Coastal Carolina
 659  Harissoum Coulibaly       =  +1.73      197  |   +1.24  597 |   +0.49 1054 |  +22.13  304 |  Tennessee
 660  Jasleen Green             =  +1.72      230  |   +1.98  295 |   -0.26 1837 |   +3.45 1176 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Torin Rogers              =  +1.72      186  |   +0.03 1483 |   +1.69  297 |   +7.05  910 |  App State
 662  Dally Moreno              =  +1.71      114  |   +1.14  640 |   +0.57  980 |   +9.79  741 |  Howard
 663  Savi Mi                   =  +1.71      166  |   +1.46  492 |   +0.25 1279 |  +13.23  584 |  San Francisco
 664  Ella Riggs                =  +1.70      132  |   +0.80  860 |   +0.90  685 |   -2.02 1629 |  Oakland
 665  Carmen Morales Romero     =  +1.70      159  |   +1.69  408 |   +0.02 1537 |  +13.15  588 |  Southern Ill.
 666  Taija Sta. Maria          =  +1.70      243  |   +0.18 1354 |   +1.52  354 |   +5.31 1031 |  Pepperdine
 667  Emilija Dakic             =  +1.70      114  |   +0.76  894 |   +0.94  654 |  +21.99  306 |  Iowa St.
 668  Kylie Buckley             =  +1.70      181  |   +1.07  686 |   +0.63  917 |   +8.28  829 |  St. Bonaventure
 669  Camryn Runner             =  +1.70      267  |   +1.29  575 |   +0.41 1131 |  +13.71  567 |  Colorado St.
 670  Laine McGurk              =  +1.69      288  |   +0.44 1131 |   +1.25  471 |   +5.39 1026 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Brianna McDermott         =  +1.69      193  |   +0.97  751 |   +0.72  838 |   +0.73 1398 |  Holy Cross
 672  Mya Moore                 =  +1.68      266  |   +0.83  841 |   +0.86  725 |   +5.09 1047 |  Creighton
 673  Elena Alvarez Castellanos =  +1.68      212  |   +0.20 1327 |   +1.48  365 |   +7.04  912 |  Davidson
 674  Jasmyn Cooper-Derba       =  +1.68      336  |   +2.36  200 |   -0.68 2261 |   +4.52 1091 |  Northwestern
 675  Ja'Kahla Craft            =  +1.68      320  |   +0.64  995 |   +1.05  588 |   +1.44 1341 |  Seton Hall
 676  Ivana Krajina             =  +1.68      105  |   +0.21 1326 |   +1.48  367 |  +21.10  333 |  LMU (CA)
 677  Heather Baymon            =  +1.68      218  |   +1.61  433 |   +0.07 1476 |   +0.32 1439 |  Northern Colo.
 678  Hayleigh Breland          =  +1.68      292  |   +1.55  450 |   +0.13 1420 |  +11.81  642 |  Southern Miss.
 679  Mya Pauldo                =  +1.68      238  |   +0.04 1471 |   +1.64  311 |  +17.70  429 |  Rutgers
 680  Emma Schoen               =  +1.67      145  |   +1.71  396 |   -0.04 1595 |  +18.26  414 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Sophie Burrows            =  +1.67      182  |   +2.24  228 |   -0.57 2162 |  +12.07  629 |  North Carolina
 682  Lauren Whittaker          =  +1.67      288  |   +0.80  866 |   +0.87  713 |   +4.56 1090 |  Gonzaga
 683  Jadyn Atchison            =  +1.67      167  |   +1.49  478 |   +0.17 1361 |   +7.12  907 |  App State
 684  Ella Bobe                 =  +1.67      144  |   +1.07  687 |   +0.60  956 |   -3.89 1776 |  Southern Ind.
 685  Dionna Gray               =  +1.66      133  |   -0.72 2206 |   +2.39   90 |   +8.35  826 |  Arizona
 686  Moriah Murray             =  +1.66      286  |   +1.66  416 |   -0.00 1554 |   +6.73  928 |  Florida
 687  Jaleesa Molina            =  +1.66      199  |   +0.38 1172 |   +1.28  454 |  +12.62  612 |  Syracuse
 688  NYA.ROBERTSON             =  +1.66      145  |   +1.14  641 |   +0.52 1033 |  +26.35  200 |  Tennessee
 689  Aniya Hooker              =  +1.66      260  |   +2.12  256 |   -0.46 2053 |   +8.62  814 |  Santa Clara
 690  Alaina Williams           =  +1.66      196  |   +1.05  706 |   +0.61  930 |  +13.02  595 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Lily Carmody              =  +1.66      322  |   +1.39  520 |   +0.27 1257 |   +5.10 1045 |  Northwestern
 692  Landon Forbes             =  +1.65      166  |   +1.35  548 |   +0.30 1230 |  +11.23  666 |  Missouri St.
 693  Cristina Parrella         =  +1.65      125  |   +0.26 1282 |   +1.39  400 |  +10.78  693 |  Princeton
 694  Jasia Ross                =  +1.65      102  |   -0.06 1563 |   +1.71  288 |  +15.54  499 |  Austin Peay
 695  Maddy Skorupski           =  +1.65      319  |   +1.95  305 |   -0.30 1892 |   +3.75 1153 |  Green Bay
 696  Desrae Kyles              =  +1.64      143  |   +0.51 1085 |   +1.13  544 |  +18.98  390 |  Ole Miss
 697  Amaya Stewart             =  +1.64      216  |   +1.51  470 |   +0.13 1413 |  +11.26  664 |  Rhode Island
 698  Lizzy Spaight             =  +1.64      101  |   +0.59 1030 |   +1.05  586 |  +27.29  172 |  Texas
 699  Kayla King                =  +1.64      174  |   +0.49 1096 |   +1.15  533 |  +16.75  459 |  Houston
 700  S'Mya Nichols             =  +1.63      291  |   +0.93  770 |   +0.70  849 |   +8.46  821 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  TaTianna Stovall          =  +1.63      173  |   +1.31  565 |   +0.32 1218 |  +11.98  634 |  Chattanooga
 702  Koko Akridge              =  +1.63      320  |   -0.28 1764 |   +1.91  209 |   +7.38  892 |  Sacramento St.
 703  Adja Kane                 =  +1.63      301  |   +1.51  467 |   +0.11 1436 |   +9.92  728 |  SMU
 704  Lucile Jerome             =  +1.63      338  |   +2.27  222 |   -0.65 2234 |   +6.27  964 |  Xavier
 705  Kaety L'Amoreaux          =  +1.63      305  |   +1.69  407 |   -0.06 1631 |   +5.15 1042 |  Fairfield
 706  Taliyah Logwood           =  +1.62      171  |   +1.75  383 |   -0.13 1704 |  +11.70  643 |  Temple
 707  Caitlin Kramer            =  +1.62      265  |   +0.64  988 |   +0.98  624 |  +14.32  540 |  Colorado St.
 708  Ava Uhrich                =  +1.62      257  |   +1.20  611 |   +0.42 1118 |   +3.21 1196 |  Southern Utah
 709  Lydia Chatira             =  +1.62      375  |   +1.38  529 |   +0.24 1294 |   +4.81 1074 |  Harvard
 710  Inia Jones                =  +1.62      261  |   +2.03  281 |   -0.41 2002 |   +5.08 1049 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ja'naya Meyers            =  +1.62      159  |   +1.26  588 |   +0.35 1179 |  -13.36 2407 |  Morgan St.
 712  Alonya Waldon             =  +1.61      136  |   +2.07  272 |   -0.46 2046 |   +5.88  993 |  North Florida
 713  Kyla Bryant               =  +1.61      213  |   +0.66  969 |   +0.95  647 |   +7.38  891 |  Ga. Southern
 714  Kyiah Prestridge          =  +1.61      231  |   +1.79  355 |   -0.18 1761 |  +14.84  514 |  Arkansas
 715  Michaela Fairwell         =  +1.61      118  |   +1.98  298 |   -0.37 1964 |  +14.19  546 |  UC San Diego
 716  Molly Rullo               =  +1.60      290  |   +1.05  702 |   +0.55 1001 |   +4.95 1057 |  Drexel
 717  Kathy Kersaint            =  +1.60      278  |   +0.67  964 |   +0.93  658 |   +7.82  858 |  Monmouth
 718  Courtenay Lee             =  +1.60       97  |   +0.49 1094 |   +1.11  554 |   -4.68 1831 |  Southeast Mo. St.
 719  Tyi Skinner               =  +1.60      242  |   +1.16  630 |   +0.44 1101 |  +13.04  592 |  Syracuse
 720  Ann Zachariah             =  +1.60      256  |   +1.18  622 |   +0.42 1120 |  +11.21  667 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Baylee Lowder             =  +1.59      178  |   +0.84  829 |   +0.75  813 |   +4.23 1115 |  Coastal Carolina
 722  Allison Kaminski          =  +1.59       89  |   +1.40  513 |   +0.19 1345 |   -3.06 1709 |  FDU
 723  Zoe Brooks                =  +1.59      190  |   +1.06  699 |   +0.53 1024 |   +9.30  779 |  NC State
 724  Hannah Wickstrom          =  +1.58      327  |   +1.89  324 |   -0.31 1904 |   +6.60  938 |  Purdue
 725  Teigh Yeast               =  +1.57      332  |   +0.34 1203 |   +1.23  480 |   +4.20 1116 |  Robert Morris
 726  Deborah Davenport         =  +1.56      134  |   -0.56 2060 |   +2.13  137 |  +23.70  261 |  Arizona St.
 727  Daniah Trammell           =  +1.56      193  |   +0.16 1370 |   +1.40  397 |  +15.16  506 |  Arkansas
 728  Carter McCray             =  +1.56       87  |   +0.91  780 |   +0.65  900 |  +30.00  130 |  Michigan St.
 729  Camryn Tade               =  +1.56      302  |   +1.33  557 |   +0.23 1308 |   +4.07 1128 |  Army West Point
 730  Aaliyah Blanchard         =  +1.56      288  |   +0.25 1290 |   +1.31  445 |   +5.61 1009 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Macie Mays                =  +1.56      249  |   +0.75  902 |   +0.81  757 |   +7.64  875 |  Missouri St.
 732  Ramiah Augurson           =  +1.56      184  |   -0.06 1559 |   +1.61  320 |  +13.82  564 |  Southern Miss.
 733  Aniss Tagayi              =  +1.56      230  |   +1.32  563 |   +0.24 1303 |   -3.43 1740 |  Ball St.
 734  Joy Egbuna                =  +1.55       91  |   +0.91  781 |   +0.65  906 |  +24.54  243 |  Florida St.
 735  De'Naya Rippey            =  +1.55      184  |   +1.53  459 |   +0.02 1533 |  +11.29  662 |  Duquesne
 736  Erin Condron              =  +1.54      218  |   +0.27 1273 |   +1.28  456 |   +3.75 1154 |  UC San Diego
 737  Nasi Simmons              =  +1.54      149  |   +0.29 1260 |   +1.25  470 |   +9.28  783 |  Columbia
 738  Ariel Little              =  +1.54      227  |   +0.20 1329 |   +1.34  431 |   +7.89  855 |  Stony Brook
 739  Alicia Courthiau          =  +1.54      265  |   +1.76  377 |   -0.22 1810 |  +11.88  641 |  Wisconsin
 740  Taliyah Parker            =  +1.53      140  |   +0.29 1255 |   +1.24  476 |   +8.26  831 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Jami Hill                 =  +1.53      156  |   +1.55  452 |   -0.02 1570 |  +26.36  199 |  Pittsburgh
 742  Erica Gribble             =  +1.53       81  |   +1.58  439 |   -0.05 1623 |  +22.17  302 |  Virginia
 743  Lilyana Fontcha           =  +1.52      162  |   +0.06 1450 |   +1.47  377 |  +12.46  619 |  New Mexico St.
 744  Vanessa McManus           =  +1.52      189  |   +1.22  606 |   +0.31 1226 |  +10.70  696 |  Monmouth
 745  Avery Wagner              =  +1.52      251  |   +0.56 1050 |   +0.96  639 |   +3.39 1181 |  Purdue Fort Wayne
 746  Mady Cartwright           =  +1.52      231  |   +0.52 1078 |   +1.00  615 |  +16.62  464 |  Tulsa
 747  Caya Smith                =  +1.52      231  |   +1.21  610 |   +0.32 1220 |  +22.17  301 |  Oklahoma
 748  Harmonie Ware             =  +1.52      140  |   +0.45 1122 |   +1.06  575 |  +16.22  472 |  Georgia
 749  Bryn Martin               =  +1.52      131  |   +1.09  671 |   +0.43 1106 |  +22.76  288 |  Ohio St.
 750  Karisma Flores            =  +1.51      163  |   +0.24 1296 |   +1.27  457 |  +11.99  633 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Raegan McCowan            =  +1.51      356  |   +2.04  279 |   -0.52 2109 |  +16.06  479 |  Houston
 752  Miyah Verse               =  +1.51      265  |   +0.50 1093 |   +1.01  606 |  +12.93  601 |  Texas A&M
 753  Kortney Doman             =  +1.51      267  |   +0.22 1316 |   +1.29  450 |   +2.86 1221 |  Southern Utah
 754  Awa Fane                  =  +1.51      133  |   +0.36 1194 |   +1.15  534 |  +10.90  687 |  Stony Brook
 755  Saroiya Ajomale           =  +1.50      275  |   +1.14  642 |   +0.37 1168 |   +6.23  968 |  Indiana St.
 756  Destiny Thomas            =  +1.50      123  |   +2.07  269 |   -0.57 2156 |  +15.19  505 |  Murray St.
 757  Zachara Perkins           =  +1.50      385  |   +1.51  471 |   -0.00 1555 |  +14.99  510 |  Rutgers
 758  Kierra Merchant           =  +1.50      166  |   +0.64  981 |   +0.86  724 |   +4.24 1113 |  UTSA
 759  Alyssa Jackson            =  +1.50      162  |   +1.08  678 |   +0.42 1112 |   +6.65  935 |  San Diego St.
 760  Mary Hollensteiner        =  +1.50      165  |   +0.48 1100 |   +1.02  605 |   +8.67  812 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jocelyn Land              =  +1.50      150  |   +1.36  540 |   +0.14 1404 |   +2.16 1284 |  Montana
 762  Malia Ruud                =  +1.50      185  |   -0.04 1547 |   +1.54  343 |   -0.49 1507 |  Washington St.
 763  Sa'Mya Wyatt              =  +1.50      227  |   +1.32  564 |   +0.18 1354 |  +14.84  515 |  St. John's (NY)
 764  Emmie Streams-Stevens     =  +1.50      179  |   +1.62  432 |   -0.12 1695 |   +0.66 1405 |  Maine
 765  Lala Woods                =  +1.49      171  |   +0.96  753 |   +0.53 1017 |   +7.00  916 |  Maine
 766  Darrionna Howard          =  +1.49      159  |   +1.08  680 |   +0.41 1129 |   -4.66 1829 |  N.C. A&T
 767  Marissa Gingrich          =  +1.49      114  |   +0.07 1437 |   +1.42  393 |  +15.55  498 |  NJIT
 768  Evie Bruce                =  +1.48      104  |   +0.70  932 |   +0.78  782 |  +17.69  430 |  Chattanooga
 769  Fiona Hastick             =  +1.48      274  |   +0.63 1003 |   +0.85  731 |   +3.98 1133 |  Army West Point
 770  Jordan Ode                =  +1.48      312  |   +1.69  405 |   -0.22 1799 |   +4.99 1056 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ainaya Williams           =  +1.47      198  |   +0.42 1148 |   +1.05  581 |   +4.82 1072 |  Memphis
 772  Anna Shreeve              =  +1.47      170  |   -0.53 2028 |   +2.01  173 |   +5.97  987 |  Utah Valley
 773  Elisa Mevius              =  +1.47      303  |   +1.28  579 |   +0.18 1356 |   +3.55 1172 |  Green Bay
 774  Angelica Velez            =  +1.47      165  |   +0.86  821 |   +0.61  940 |  +14.65  522 |  Syracuse
 775  Jaecy Eggers              =  +1.46      272  |   +1.85  339 |   -0.39 1982 |   +3.38 1184 |  Eastern Wash.
 776  Rhian Stokes              =  +1.46      121  |   -0.25 1736 |   +1.71  290 |   +1.77 1316 |  Saint Joseph's
 777  Marie Outlay              =  +1.46      262  |   +0.89  793 |   +0.56  992 |   +1.74 1317 |  Detroit Mercy
 778  Layla Davis               =  +1.45       91  |   +1.04  713 |   +0.42 1113 |   -5.41 1884 |  Northern Ariz.
 779  Sinai Douglas             =  +1.44      229  |   +1.52  461 |   -0.08 1648 |   -1.63 1604 |  FGCU
 780  Brooke Bender             =  +1.44       97  |   +0.56 1047 |   +0.88  710 |  +10.81  692 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Dominique Nesland         =  +1.44      176  |   +1.55  449 |   -0.12 1687 |   +0.45 1424 |  Montana
 782  Kristen McMillan          =  +1.43      210  |   +0.52 1082 |   +0.91  675 |   +8.22  832 |  Indiana St.
 783  Brooke Walker             =  +1.43      117  |   +0.67  968 |   +0.76  799 |  +18.75  399 |  Colorado
 784  Cassidy Geddes            =  +1.43      225  |   -0.50 1996 |   +1.93  203 |   +6.47  951 |  William & Mary
 785  Magdalena Winter          =  +1.42      193  |   -0.13 1617 |   +1.55  339 |   +9.66  751 |  UIC
 786  Anne Bair                 =  +1.42      263  |   +1.03  716 |   +0.39 1141 |   +4.39 1099 |  George Washington
 787  Ivona Djikanovic          =  +1.42      254  |   +1.06  695 |   +0.36 1171 |   +5.51 1016 |  St. Bonaventure
 788  Key Roseby                =  +1.42      349  |   +1.77  369 |   -0.35 1943 |  +11.10  675 |  UCF
 789  Meri Kanerva              =  +1.42      359  |   +0.56 1048 |   +0.85  727 |   +6.13  975 |  Xavier
 790  Blanca Thomas             =  +1.42      134  |   +0.82  845 |   +0.60  954 |  +11.54  651 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Caitlyn Martin            =  +1.42      145  |   -0.41 1904 |   +1.83  239 |  +11.44  654 |  Fordham
 792  Trystan James             =  +1.41      218  |   +1.72  392 |   -0.31 1895 |   +0.31 1443 |  UNLV
 793  Xamiya Walton             =  +1.40      179  |   +1.34  556 |   +0.07 1480 |   +5.28 1036 |  Northwestern
 794  Dani Ceseretti            =  +1.40      308  |   +1.82  350 |   -0.41 2004 |   +1.56 1327 |  Villanova
 795  Hadley Thul               =  +1.40      230  |   +2.18  241 |   -0.77 2342 |   +0.74 1394 |  South Dakota St.
 796  Keslyn Secrist            =  +1.40      280  |   +1.62  430 |   -0.22 1807 |   +9.30  780 |  Murray St.
 797  Candace Kpetikou          =  +1.40      313  |   +0.91  779 |   +0.49 1062 |  +11.46  652 |  UCF
 798  La'Nya Foster             =  +1.40      258  |   +2.25  225 |   -0.85 2409 |   +9.28  782 |  Georgia Tech
 799  Lilly Taulelei            =  +1.40      160  |   +0.68  955 |   +0.72  840 |  +15.78  489 |  Rice
 800  McKenna Johnson           =  +1.40      222  |   +1.38  523 |   +0.01 1538 |   +4.33 1101 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Sammie Wagner             =  +1.39      259  |   +1.99  289 |   -0.60 2187 |   +5.40 1024 |  San Diego
 802  Raevin Washington         =  +1.39      229  |   +1.42  506 |   -0.03 1588 |   +9.94  726 |  Duquesne
 803  Ava Miles                 =  +1.39      129  |   +1.04  711 |   +0.35 1191 |  +28.97  143 |  Nebraska
 804  Paris Gilmore             =  +1.38      105  |   +0.68  958 |   +0.71  845 |   +8.05  843 |  Marshall
 805  Ines Garcia Monje         =  +1.38      131  |   +0.50 1091 |   +0.88  700 |   +9.73  745 |  Davidson
 806  Rayna Williams            =  +1.38      152  |   -0.79 2260 |   +2.17  126 |   -3.00 1705 |  A&M-Corpus Christi
 807  Bri Robinson              =  +1.38      194  |   +0.77  879 |   +0.60  946 |  +10.87  688 |  South Dakota
 808  Kamie Ellis               =  +1.37      138  |   +1.45  497 |   -0.08 1647 |   +5.83  997 |  Ohio
 809  Paulina Hernandez         =  +1.37      190  |   +1.06  694 |   +0.31 1223 |   +4.65 1084 |  Youngstown St.
 810  Martina Boba              =  +1.37      195  |   +0.61 1014 |   +0.76  802 |  +11.45  653 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jailynn Brill             =  +1.36      207  |   +0.44 1135 |   +0.92  666 |   +0.69 1400 |  East Texas A&M
 812  McKenna Murphy            =  +1.36      259  |   +1.35  549 |   +0.01 1546 |  +12.81  604 |  Colorado St.
 813  Dee Alexander             =  +1.35      208  |   +1.45  496 |   -0.10 1672 |   +7.30  899 |  Cincinnati
 814  Lucía Martínez López      =  +1.35      159  |   +0.71  930 |   +0.64  908 |  +15.65  496 |  Miami (OH)
 815  Jessica Petrie            =  +1.35      188  |   +0.38 1168 |   +0.96  635 |  +15.69  494 |  Indiana
 816  Heidur Karlsdottir        =  +1.34      146  |   +0.89  794 |   +0.45 1091 |  +16.42  469 |  Colorado St.
 817  Jada Kendrick             =  +1.34      183  |   -0.56 2061 |   +1.90  212 |   +5.62 1007 |  Howard
 818  Gift Ezekiel              =  +1.34      108  |   +0.99  742 |   +0.35 1180 |  +24.46  246 |  Iowa St.
 819  Olivia Downs              =  +1.34      232  |   +0.55 1062 |   +0.79  772 |   +7.56  880 |  South Dakota
 820  Theresa Hagans            =  +1.33      363  |   -0.15 1636 |   +1.48  364 |   +7.80  859 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Loghan Johnson            =  +1.33      171  |   +0.64  991 |   +0.70  856 |  +12.75  606 |  UNCW
 822  Ni'Kiah Chesterfield      =  +1.33      192  |   +1.19  621 |   +0.15 1389 |   +7.10  908 |  Marshall
 823  Arianna Roberson          =  +1.33      156  |   +0.71  929 |   +0.62  919 |  +12.93  600 |  Duke
 824  Destiny Bynum-Johnson     =  +1.33      236  |   +1.01  730 |   +0.32 1212 |   +0.20 1450 |  Howard
 825  Kendall Hendrix           =  +1.33      209  |   +0.17 1356 |   +1.15  524 |   -1.84 1616 |  Loyola Chicago
 826  Michelle Ugwah            =  +1.33      161  |   -0.05 1552 |   +1.38  414 |   +5.83  999 |  Eastern Ky.
 827  Prasayus Notoa            =  +1.33      231  |   +1.33  558 |   -0.01 1564 |  +15.71  491 |  BYU
 828  Syvannah Dawson           =  +1.32      178  |   +1.00  733 |   +0.33 1211 |  +13.94  557 |  St. John's (NY)
 829  Taylor Henderson          =  +1.32      294  |   +1.99  292 |   -0.66 2249 |   +5.98  984 |  Purdue
 830  Ashley Singhateh          =  +1.31      294  |   +1.07  684 |   +0.24 1297 |   +4.10 1124 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Louis Volker              =  +1.31      332  |   +1.94  309 |   -0.62 2211 |  +10.44  706 |  DePaul
 832  Sara Mangan               =  +1.31      220  |   +1.61  434 |   -0.30 1881 |   +9.84  736 |  Portland
 833  Kanija Daniel             =  +1.31      205  |   +0.54 1066 |   +0.77  792 |  +18.77  397 |  Tulane
 834  Eva Agba                  =  +1.30      245  |   +0.84  833 |   +0.47 1078 |   +9.37  772 |  New Mexico St.
 835  McKinley Willardson       =  +1.30      180  |   -0.70 2185 |   +2.01  175 |   +9.67  750 |  California Baptist
 836  Kennedy Umeh              =  +1.30       94  |   +0.11 1403 |   +1.19  504 |   +3.48 1173 |  Stanford
 837  Shelley Duchemin          =  +1.30      167  |   -0.06 1565 |   +1.36  419 |   +2.16 1283 |  Seattle U
 838  Lauren Bailey             =  +1.30      128  |   +0.04 1469 |   +1.26  466 |  +17.55  434 |  Furman
 839  Kinley Lewis              =  +1.29      156  |   -0.07 1573 |   +1.37  418 |   +9.61  755 |  James Madison
 840  Elina Aarnisalo           =  +1.28      183  |   +1.52  466 |   -0.23 1820 |  +13.21  586 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kaylinn Bethea            =  +1.28      172  |   +1.87  331 |   -0.59 2172 |   -0.88 1540 |  Saint Joseph's
 842  Anna Liepina              =  +1.28      135  |   +0.93  772 |   +0.35 1185 |  +23.29  271 |  Miami (FL)
 843  Carmen Richardson         =  +1.28      211  |   -1.36 2665 |   +2.64   63 |   +5.01 1055 |  ETSU
 844  Devin Cosgriff            =  +1.28       82  |   +0.99  740 |   +0.29 1243 |  +35.10   69 |  Michigan
 845  Kayla Cooper              =  +1.28      325  |   +1.04  709 |   +0.23 1305 |   +6.80  925 |  Southern Ill.
 846  Viki Matulevicius         =  +1.27      133  |   +0.69  950 |   +0.58  972 |   +3.01 1211 |  Towson
 847  Aubrey Shaw               =  +1.27      172  |   +0.01 1496 |   +1.25  467 |   +6.49  947 |  Harvard
 848  Skylar Jones              =  +1.27      191  |   +1.55  454 |   -0.28 1859 |  +21.41  322 |  Baylor
 849  Karina Gordon             =  +1.26      193  |   +0.90  783 |   +0.36 1169 |   +1.62 1323 |  FGCU
 850  Grace Slaughter           =  +1.26      366  |   +2.10  261 |   -0.84 2391 |   +9.60  756 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Nataliyah Gray            =  +1.26      150  |   +0.22 1314 |   +1.04  592 |  +17.74  427 |  Tulane
 852  Adriana Robles            =  +1.26      220  |   +0.71  928 |   +0.55 1004 |   +1.22 1353 |  UTSA
 853  Lana McCarthy             =  +1.26      130  |   +0.48 1101 |   +0.78  783 |   +7.78  860 |  Fairfield
 854  Emily Robinson            =  +1.25      378  |   +1.27  584 |   -0.01 1568 |  +11.29  661 |  Arkansas
 855  Kylie Ray                 =  +1.25      340  |   +1.42  505 |   -0.17 1752 |   +4.25 1110 |  San Diego
 856  Natalie Picton            =  +1.25      323  |   -0.09 1587 |   +1.35  428 |   +6.70  933 |  Sacramento St.
 857  Maggie Hutka              =  +1.25      203  |   +0.37 1188 |   +0.88  699 |   +5.25 1038 |  Idaho St.
 858  Ayala Oren                =  +1.25      288  |   +0.82  843 |   +0.43 1107 |   +8.51  818 |  Duquesne
 859  Stella Lockhart           =  +1.25      124  |   +0.74  910 |   +0.51 1037 |   +9.79  740 |  Georgetown
 860  Ashlyn Rean               =  +1.25      198  |   +0.60 1022 |   +0.65  903 |  +12.55  617 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jocelyn Schiller          =  +1.25      207  |   +0.69  946 |   +0.55  999 |   +1.47 1337 |  North Dakota St.
 862  McKynnlie Dalan           =  +1.24      171  |   +0.34 1205 |   +0.91  681 |   +6.13  976 |  Gonzaga
 863  Ashleigh Battle           =  +1.24      200  |   -0.29 1775 |   +1.53  352 |   -7.44 2037 |  Charleston So.
 864  Amanda Muse               =  +1.24       88  |   +0.54 1063 |   +0.70  854 |  +21.61  316 |  UCLA
 865  Lynn Peters               =  +1.24      102  |   +1.03  720 |   +0.21 1326 |   +5.88  994 |  Liberty
 866  Caitlyn Kramer            =  +1.24      263  |   +0.58 1034 |   +0.66  897 |   +1.19 1357 |  Brown
 867  Trinity Moore             =  +1.23      256  |   +0.55 1057 |   +0.68  867 |   +7.69  872 |  James Madison
 868  Amandine Amorich          =  +1.23      200  |   -0.42 1922 |   +1.65  307 |   +3.66 1164 |  Loyola Maryland
 869  Jasmyn Lott               =  +1.23      283  |   +0.84  834 |   +0.39 1145 |   -1.03 1558 |  UNLV
 870  Katie Donovan             =  +1.22      274  |   +0.37 1180 |   +0.85  730 |   +1.23 1352 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Lyriq Mastin              =  +1.22      174  |   +0.07 1440 |   +1.15  527 |   +2.30 1271 |  Tennessee Tech
 872  Sienna Wolfe              =  +1.22      143  |   +1.65  419 |   -0.43 2025 |   +2.79 1226 |  Wofford
 873  Amber Bullard             =  +1.22      221  |   +0.36 1193 |   +0.86  723 |   +5.52 1015 |  Cincinnati
 874  Keiara Curtis             =  +1.22      158  |   +0.48 1097 |   +0.73  828 |   +1.11 1365 |  New Mexico
 875  London Caldwell           =  +1.22      142  |   +1.10  664 |   +0.11 1435 |   +4.33 1102 |  Delaware
 876  Zara Russell              =  +1.22      164  |   +0.99  739 |   +0.23 1307 |  +16.89  453 |  California
 877  Claudia Acin              =  +1.21      113  |   +1.92  317 |   -0.71 2283 |   +2.47 1254 |  Liberty
 878  Kyla Abraham              =  +1.21      117  |   +0.28 1267 |   +0.93  664 |  +25.44  224 |  Baylor
 879  Maria Konstantinidou      =  +1.20       91  |   +0.54 1067 |   +0.66  886 |   +6.87  922 |  San Diego St.
 880  Brooke Carlson            =  +1.20      131  |   +0.94  767 |   +0.26 1268 |  +21.40  323 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Tahira Muhammad           =  +1.20      128  |   +0.86  818 |   +0.34 1195 |   +8.88  801 |  Dartmouth
 882  Spela Brecelj             =  +1.20      236  |   +0.86  816 |   +0.34 1200 |   +9.71  748 |  California Baptist
 883  Talayah Walker            =  +1.20      323  |   +1.30  570 |   -0.10 1674 |   +4.82 1073 |  Georgia Tech
 884  Yohana Fami               =  +1.20      133  |   -0.38 1866 |   +1.57  329 |  +16.65  463 |  St. John's (NY)
 885  Maya Braxton-Young        =  +1.20      236  |   +0.63  999 |   +0.56  993 |   +8.10  838 |  New Hampshire
 886  Grace Ndubueze            =  +1.19      105  |   -0.35 1832 |   +1.53  347 |  +21.34  325 |  Mississippi St.
 887  Ella Johnson              =  +1.19      140  |   -0.32 1802 |   +1.50  359 |   +1.54 1329 |  Montana St.
 888  Hodaya Kabada             =  +1.18      119  |   +0.63 1004 |   +0.56  998 |   +4.13 1121 |  CSUN
 889  Amy Terrian               =  +1.18      203  |   -0.00 1510 |   +1.18  509 |  +19.50  374 |  Michigan St.
 890  Ashlynn Brooke            =  +1.18      191  |   +0.97  749 |   +0.21 1328 |   +1.93 1302 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Sintija Aukštikalnytė     =  +1.18      148  |   +1.17  629 |   +0.01 1541 |  +11.34  658 |  Virginia
 892  Oshauna Holland           =  +1.18      240  |   +1.91  319 |   -0.74 2311 |   +8.79  807 |  Wake Forest
 893  E'Marriha Johnson         =  +1.17      127  |   +1.41  512 |   -0.24 1821 |  +13.56  575 |  Louisiana Tech
 894  Maliyah Meeks             =  +1.17      126  |   +0.68  959 |   +0.49 1060 |   -0.49 1506 |  Troy
 895  Trynce Taylor             =  +1.17      188  |   -0.95 2384 |   +2.12  139 |  +11.02  678 |  James Madison
 896  Atlee Vanesko             =  +1.16       98  |   +0.90  790 |   +0.27 1261 |  +26.62  193 |  Ohio St.
 897  Ava Schmidt               =  +1.15      109  |   +0.58 1031 |   +0.57  982 |  +16.44  467 |  Santa Clara
 898  Stephanie Okechukwu       =  +1.15      160  |   -0.20 1685 |   +1.35  426 |  +15.71  492 |  Texas Tech
 899  Grace McDonough           =  +1.15      253  |   +0.88  804 |   +0.27 1258 |   +8.71  810 |  James Madison
 900  Jordana Codio             =  +1.15      189  |   +0.26 1277 |   +0.89  698 |  +14.45  532 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Kam Herring               =  +1.15       92  |   +1.13  651 |   +0.02 1525 |   +9.66  752 |  Marquette
 902  Jahda Denis               =  +1.14      346  |   +1.68  411 |   -0.53 2118 |   +7.03  913 |  Saint Louis
 903  Gabriella Kelley          =  +1.14      127  |   +0.63 1000 |   +0.51 1036 |   +9.55  757 |  Penn
 904  Amiya Moses               =  +1.14      183  |   +0.38 1169 |   +0.76  803 |   -2.61 1677 |  La Salle
 905  Laylah Reese              =  +1.14      232  |   -0.22 1703 |   +1.36  421 |   -2.59 1675 |  Central Ark.
 906  Ella Trinkaus             =  +1.14      159  |   +0.07 1436 |   +1.07  572 |   +6.12  977 |  St. Bonaventure
 907  Ashlinn James             =  +1.14      135  |   +0.94  762 |   +0.19 1343 |  +20.16  356 |  Indiana
 908  Josie Agnew               =  +1.14      247  |   -0.42 1915 |   +1.55  337 |   +7.63  877 |  California Baptist
 909  Summer Yancy              =  +1.13      335  |   +0.30 1240 |   +0.83  742 |   +4.87 1065 |  George Mason
 910  Kailyn Gilbert            =  +1.13      352  |   +0.08 1427 |   +1.06  576 |  +12.19  625 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Erica Finney              =  +1.13      156  |   +1.48  482 |   -0.35 1940 |   +9.00  796 |  LMU (CA)
 912  Kate Novik                =  +1.13      255  |   +0.17 1357 |   +0.96  638 |  +10.44  708 |  South Fla.
 913  Imani Lester              =  +1.13      183  |   -0.30 1789 |   +1.44  386 |  +15.86  486 |  Rutgers
 914  Tessa Grady               =  +1.13      231  |   +1.50  473 |   -0.37 1962 |   +1.92 1303 |  Coastal Carolina
 915  Grace Mbugua              =  +1.13      123  |   +0.71  926 |   +0.42 1116 |  +27.16  175 |  Louisville
 916  Ellie McDermid            =  +1.13      351  |   +0.03 1480 |   +1.10  561 |   +1.04 1371 |  Bradley
 917  Rylie Hite                =  +1.13      185  |   +1.27  585 |   -0.14 1715 |   -2.01 1628 |  East Carolina
 918  Alyssa Koerkenmeier       =  +1.13      269  |   -0.01 1524 |   +1.14  537 |   +7.77  864 |  Saint Louis
 919  Marta Guilera             =  +1.13      159  |   -0.21 1698 |   +1.34  433 |   +3.69 1162 |  Winthrop
 920  Ava Leroux                =  +1.13      203  |   +1.07  690 |   +0.06 1490 |   +4.33 1100 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Keira Lindemans           =  +1.12      107  |   +1.17  625 |   -0.05 1609 |   +5.24 1039 |  Oregon St.
 922  Nohealani Stores          =  +1.12       92  |   -0.10 1589 |   +1.22  488 |  +11.66  647 |  UC Irvine
 923  Tish Blackwood            =  +1.12      133  |   -0.35 1836 |   +1.47  375 |  +10.46  705 |  Austin Peay
 924  Amelia Pfeiffer           =  +1.12      124  |   +0.38 1171 |   +0.74  825 |   +6.29  963 |  Tennessee Tech
 925  Aima Ofunrein             =  +1.12      222  |   +1.53  458 |   -0.41 2006 |   +2.37 1265 |  Brown
 926  Hannah Kohn               =  +1.12      312  |   +1.07  683 |   +0.04 1503 |  +10.09  720 |  South Fla.
 927  Emma Leon                 =  +1.11      107  |   +0.98  746 |   +0.13 1422 |   +3.43 1180 |  Liberty
 928  Kendall Carruthers        =  +1.11      222  |   +0.01 1501 |   +1.10  563 |   +0.99 1376 |  Toledo
 929  Tierney Madigan           =  +1.11      273  |   +2.13  254 |   -1.02 2551 |   -0.44 1499 |  Milwaukee
 930  Katie Reed                =  +1.11      145  |   +0.87  812 |   +0.24 1300 |  +13.47  579 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Mikayla Werner            =  +1.10      188  |   -0.72 2204 |   +1.82  241 |   +5.28 1035 |  St. Thomas (MN)
 932  Camryn Collins            =  +1.10      216  |   +0.57 1043 |   +0.53 1019 |   +4.46 1094 |  Northeastern
 933  Maren Westin              =  +1.10      126  |   +0.42 1146 |   +0.68  868 |   +7.78  861 |  Green Bay
 934  Heloisa Carrera           =  +1.10      212  |   +0.29 1265 |   +0.81  760 |  +21.77  311 |  Arizona St.
 935  Amiyah Reynolds           =  +1.10      128  |   +0.77  883 |   +0.32 1213 |   +2.42 1261 |  UT Arlington
 936  Tessa Liggio              =  +1.10      267  |   +1.39  519 |   -0.29 1879 |   +2.51 1250 |  Bucknell
 937  Gabbie Grooms             =  +1.09      197  |   +0.69  948 |   +0.40 1135 |  +10.98  679 |  Chattanooga
 938  Quanirah Montague         =  +1.09      190  |   +0.24 1297 |   +0.85  729 |   +8.01  847 |  Auburn
 939  Teryn Gardner             =  +1.09      293  |   +2.22  232 |   -1.14 2625 |   +3.02 1210 |  Gonzaga
 940  Praise Egharevba          =  +1.08      117  |   +0.56 1055 |   +0.53 1026 |   +5.87  995 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Jade Jones                =  +1.08      255  |   -0.52 2013 |   +1.60  322 |   +6.26  965 |  Cincinnati
 942  Sophia Gregory            =  +1.08      200  |   -0.71 2186 |   +1.79  257 |   -0.61 1519 |  Liberty
 943  Izzie Harms               =  +1.08       88  |   -0.15 1630 |   +1.22  484 |  +11.25  665 |  Boise St.
 944  Lilah Moore               =  +1.08      120  |   -0.02 1528 |   +1.09  565 |   +0.37 1434 |  Northern Colo.
 945  Brooke McLeod             =  +1.08      248  |   -0.10 1591 |   +1.17  514 |   +2.31 1270 |  Dayton
 946  Gerda Raulusaityte        =  +1.08      198  |   +0.19 1337 |   +0.88  701 |   +1.14 1362 |  Arizona
 947  Trinity Holsinger         =  +1.07       94  |   +1.23  601 |   -0.16 1742 |   +5.94  990 |  Liberty
 948  Raiane Dos Santos         =  +1.07      157  |   +0.83  838 |   +0.24 1302 |   +4.88 1064 |  Stony Brook
 949  Kobe Johnson              =  +1.06      112  |   +0.69  947 |   +0.37 1165 |   +5.45 1020 |  UTEP
 950  Olivia Johnston           =  +1.06      217  |   -0.15 1642 |   +1.21  492 |   -0.92 1544 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Nile Muguira Orbe         =  +1.06      108  |   +0.25 1294 |   +0.81  759 |   +2.65 1240 |  Western Mich.
 952  Caterina Piatti           =  +1.05      271  |   +1.27  583 |   -0.21 1795 |   +6.41  957 |  Virginia
 953  Zyanna Walker             =  +1.05      249  |   +0.08 1426 |   +0.97  629 |  +12.48  618 |  Colorado
 954  Teagan Mallegni           =  +1.04      261  |   +0.66  974 |   +0.38 1157 |  +11.89  640 |  Wisconsin
 955  Noa Morro                 =  +1.04      149  |   -0.35 1845 |   +1.39  401 |  +32.73   91 |  LSU
 956  Bergan Kinnebrew          =  +1.04      220  |   +0.47 1111 |   +0.57  986 |   -1.45 1590 |  UNLV
 957  Olivia Schmitt            =  +1.04       97  |   +0.30 1245 |   +0.74  824 |  +17.96  422 |  Syracuse
 958  Maddy Potts               =  +1.03      147  |   -0.48 1972 |   +1.51  358 |   -3.51 1750 |  Saint Joseph's
 959  Elyn Bowers               =  +1.03      270  |   +1.72  393 |   -0.68 2266 |   +2.67 1239 |  Eastern Wash.
 960  Kayla Mount               =  +1.03      158  |   +0.86  819 |   +0.17 1364 |  +11.35  657 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Eleonora Villa            =  +1.03      301  |   -0.06 1567 |   +1.10  564 |   -4.43 1811 |  Washington St.
 962  Nicole Torresani          =  +1.03      327  |   +0.12 1398 |   +0.91  678 |   +7.86  857 |  VCU
 963  Tiara Bellamy             =  +1.03      211  |   +0.44 1132 |   +0.59  964 |  +10.12  718 |  UMBC
 964  Shannon Blacher           =  +1.02      210  |   +0.07 1434 |   +0.95  643 |   -9.50 2185 |  Southern Ind.
 965  Aspen Caldwell            =  +1.02      314  |   +0.31 1233 |   +0.71  843 |   +4.31 1104 |  Idaho St.
 966  Sina Höllerl              =  +1.02      128  |   +0.70  938 |   +0.32 1216 |  +23.95  254 |  Oklahoma
 967  Kaliyah Sain              =  +1.02      275  |   +1.35  547 |   -0.33 1924 |   -1.90 1619 |  Maine
 968  Reyleigh Hess             =  +1.02      199  |   +0.65  979 |   +0.37 1164 |   +9.74  744 |  California Baptist
 969  Aimee Michel              =  +1.01      303  |   +0.72  919 |   +0.29 1244 |   +7.66  873 |  New Mexico St.
 970  Jaida Civil               =  +1.01      236  |   +0.15 1378 |   +0.87  714 |  +16.73  460 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Nastja Claessens          =  +1.01      417  |   -0.37 1859 |   +1.38  406 |  +13.00  597 |  Kansas St.
 972  Anaiah Jenkins            =  +1.01      118  |   +0.06 1448 |   +0.95  645 |   +2.03 1295 |  Radford
 973  Jada Hunter               =  +1.01      193  |   -0.44 1938 |   +1.45  382 |   +9.94  727 |  Fresno St.
 974  Haven Ford                =  +1.01      288  |   +2.19  237 |   -1.18 2643 |   +7.64  876 |  Murray St.
 975  Vanessa Harris            =  +1.01      289  |   +0.32 1224 |   +0.69  862 |   +4.84 1069 |  Florida
 976  Lauren Jacobs             =  +1.01      146  |   +0.33 1209 |   +0.67  873 |  +19.84  366 |  Ole Miss
 977  Angela Williams           =  +1.00      220  |   +0.68  957 |   +0.33 1209 |   +8.49  819 |  UMBC
 978  Caitlin Staley            =  +1.00      116  |   +1.13  644 |   -0.13 1711 |  +30.37  119 |  Alabama
 979  Raven Preston             =  +1.00      187  |   +1.02  726 |   -0.02 1579 |   +3.87 1142 |  App State
 980  Melicia Nelson            =  +1.00      131  |   +0.59 1029 |   +0.41 1132 |   +4.63 1086 |  Southern Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Francie Morris            =  +0.99      212  |   +0.25 1288 |   +0.74  821 |   -5.84 1922 |  Samford
 982  Edie Clarke               =  +0.99      224  |   -0.55 2047 |   +1.55  341 |  +13.48  578 |  Clemson
 983  Anala Nelson              =  +0.99      250  |   +0.15 1375 |   +0.84  738 |   +4.66 1083 |  ETSU
 984  Rieyan DeSouze            =  +0.99      154  |   +0.09 1416 |   +0.90  689 |  +14.74  519 |  Texas A&M
 985  Terrayah McCoy            =  +0.99      197  |   +1.78  361 |   -0.80 2361 |   -2.09 1637 |  East Texas A&M
 986  Naomy Zonzon-Huyghe       =  +0.99      174  |   -0.40 1899 |   +1.39  404 |   +8.33  827 |  UC Santa Barbara
 987  Brooke Wilson             =  +0.99      235  |   -0.02 1537 |   +1.01  608 |   +3.65 1166 |  Army West Point
 988  Ava Andrews               =  +0.98      224  |   +0.79  867 |   +0.19 1347 |   +0.17 1454 |  Delaware
 989  Nadia Moore               =  +0.98      278  |   +1.37  534 |   -0.39 1983 |   +7.78  863 |  Duquesne
 990  Alayna Rocco              =  +0.98      151  |   +0.29 1262 |   +0.69  861 |   +5.36 1029 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jayda McNabb              =  +0.98      310  |   +0.22 1312 |   +0.76  809 |   +3.58 1171 |  Air Force
 992  Jada Gay                  =  +0.97      170  |   -0.22 1702 |   +1.19  505 |  +10.97  680 |  Southern Miss.
 993  Alexis Cortez             =  +0.97      265  |   +0.85  827 |   +0.12 1426 |   +3.74 1155 |  Air Force
 994  Aleah Snead               =  +0.96      217  |   +0.80  858 |   +0.16 1380 |   -2.63 1679 |  Saint Joseph's
 995  Princess Okafor Nweze     =  +0.96      142  |   +0.62 1006 |   +0.34 1192 |   +0.80 1387 |  CSUN
 996  Amaia Jackson             =  +0.96       91  |   +1.19  618 |   -0.23 1813 |  +20.63  351 |  Clemson
 997  Lydia Ledford             =  +0.96      181  |   -0.78 2252 |   +1.74  276 |  +10.92  684 |  Chattanooga
 998  Jalayah Ingram            =  +0.96      153  |   +1.24  594 |   -0.28 1856 |  +14.40  538 |  Texas Tech
 999  ZaRihanna Rudolph         =  +0.95      164  |   +1.09  669 |   -0.14 1719 |   +1.96 1301 |  Jacksonville
1000  Evyn Carrier              =  +0.95      143  |   +1.17  628 |   -0.22 1797 |   +9.88  730 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Jazzy Wilkerson           =  +0.95      193  |   -0.41 1902 |   +1.36  423 |   +5.09 1046 |  Idaho St.
1002  Casey Harter              =  +0.95      355  |   +2.07  271 |   -1.12 2618 |   +2.46 1257 |  Northwestern
1003  Sara Caetano              =  +0.95      214  |   +1.11  658 |   -0.16 1748 |   +3.69 1161 |  Bowling Green
1004  Monet Dance               =  +0.95      175  |   +0.32 1229 |   +0.63  915 |   +6.25  967 |  William & Mary
1005  Vivian Iwuchukwu          =  +0.94      269  |   +1.39  515 |   -0.45 2044 |   +3.94 1136 |  Florida
1006  Sydney Bass               =  +0.94      199  |   +0.10 1409 |   +0.84  736 |   +3.10 1204 |  Loyola Maryland
1007  Kynnedi Davis             =  +0.94      241  |   +1.04  710 |   -0.10 1673 |   +6.06  981 |  Southern Ill.
1008  Deniya Prawl              =  +0.94      126  |   -0.35 1833 |   +1.29  452 |  +22.93  285 |  Louisville
1009  Eris Lester               =  +0.94       86  |   +0.88  798 |   +0.05 1497 |  +14.95  511 |  Virginia
1010  Abby Tuttle               =  +0.93      217  |   +0.95  760 |   -0.02 1584 |   -9.27 2176 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Julia Coleman             =  +0.93      257  |   +1.58  441 |   -0.65 2243 |   +8.00  848 |  UIC
1012  Ella Ryan                 =  +0.92      128  |   -0.16 1649 |   +1.08  568 |  +23.03  282 |  Arizona St.
1013  Brianna Mead              =  +0.92      189  |   +0.89  791 |   +0.03 1511 |   +1.12 1364 |  North Florida
1014  Lilli Onnela              =  +0.92      200  |   -0.01 1519 |   +0.93  659 |   +0.90 1380 |  Davidson
1015  Vivien Nejašmić           =  +0.92      210  |   -0.56 2050 |   +1.47  371 |   -2.38 1656 |  La Salle
1016  Kennedy Henry             =  +0.92      358  |   +1.90  323 |   -0.98 2517 |   -0.56 1514 |  Villanova
1017  Elli Guiney               =  +0.92      271  |   -0.70 2179 |   +1.62  317 |   +2.75 1231 |  Pepperdine
1018  Kennedy Langham           =  +0.92      105  |   -0.42 1924 |   +1.34  432 |   +3.03 1209 |  Southern Miss.
1019  Gabriela Escorial Ferrero =  +0.92      145  |   +0.17 1358 |   +0.75  814 |   +4.67 1082 |  Seattle U
1020  Stella Szabo              =  +0.91      169  |   +1.21  609 |   -0.30 1883 |   -5.31 1875 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Hayven Smith              =  +0.91      191  |   +1.26  589 |   -0.35 1938 |   +3.14 1203 |  Western Ky.
1022  Cerina Rolle              =  +0.90      293  |   +0.94  766 |   -0.04 1604 |   -1.11 1567 |  FGCU
1023  Sofia Munoz               =  +0.90      140  |   +1.11  661 |   -0.21 1791 |  +11.11  674 |  Georgia Tech
1024  Gabby Casey               =  +0.89      271  |   +0.87  808 |   +0.02 1531 |   -3.43 1739 |  Saint Joseph's
1025  Molly Ladwig              =  +0.89      136  |   +0.30 1246 |   +0.59  959 |   +6.71  930 |  Arizona
1026  Kiera Pemberton           =  +0.89      244  |   +0.74  909 |   +0.15 1390 |   +5.73 1003 |  San Diego
1027  Jelena Bulajic            =  +0.88      311  |   +1.12  655 |   -0.24 1824 |   +5.90  992 |  Purdue
1028  Daniele Paunksnyte        =  +0.87      341  |   +0.61 1013 |   +0.27 1262 |   +3.79 1148 |  Boston College
1029  Katie Diao                =  +0.87      117  |   +0.58 1035 |   +0.30 1239 |   +3.77 1151 |  Yale
1030  Tamya Smith               =  +0.87      196  |   +1.76  382 |   -0.89 2440 |   +1.22 1354 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Allie Ziebell             =  +0.87      137  |   +1.13  648 |   -0.26 1839 |   +9.63  753 |  UConn
1032  Joanie Quinn              =  +0.87      237  |   +0.32 1225 |   +0.55 1006 |   -5.20 1867 |  La Salle
1033  Kate Wernli               =  +0.87      191  |   +0.84  830 |   +0.02 1519 |   -0.99 1550 |  New Mexico
1034  Regan Williams            =  +0.87      144  |   +0.70  934 |   +0.17 1371 |   +8.14  836 |  Kansas
1035  Ashley Redd               =  +0.86      208  |   -0.57 2066 |   +1.43  388 |   +1.61 1324 |  Binghamton
1036  Hilary Behrens            =  +0.86       95  |   +1.39  517 |   -0.53 2111 |   +3.37 1185 |  South Dakota St.
1037  Mauriana Hashemian-Orr    =  +0.86       90  |   +0.23 1308 |   +0.63  914 |  +14.04  553 |  UC Santa Barbara
1038  Krista Lukasevica         =  +0.86      160  |   +0.25 1287 |   +0.60  949 |   +4.86 1067 |  UTEP
1039  Miriley Simon             =  +0.85      160  |   +0.87  811 |   -0.02 1574 |   +1.21 1356 |  North Dakota St.
1040  Courtney Smith            =  +0.85      156  |   +1.03  717 |   -0.18 1760 |   -5.18 1864 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Jenna Lawrence            =  +0.85       89  |   +0.87  813 |   -0.02 1571 |  +18.40  409 |  Clemson
1042  Justice Tramble           =  +0.85      184  |   +1.37  536 |   -0.52 2103 |   +4.87 1066 |  Northeastern
1043  Kate Amelotte             =  +0.85      133  |   -0.62 2112 |   +1.47  369 |   +3.70 1160 |  Creighton
1044  Reganne Reardon           =  +0.84      215  |   +1.01  727 |   -0.17 1753 |   +2.71 1236 |  Army West Point
1045  Idara Udo                 =  +0.84      196  |   +0.04 1475 |   +0.81  770 |   +0.27 1445 |  UTSA
1046  Piper Engelby             =  +0.84      266  |   -0.21 1697 |   +1.05  584 |   +5.93  991 |  NJIT
1047  Amirah Anderson           =  +0.83      278  |   +1.79  358 |   -0.96 2493 |  +21.05  335 |  Alabama
1048  Anna Gooden               =  +0.83      210  |   +0.23 1304 |   +0.60  952 |   +9.20  787 |  Kansas
1049  Makena Christian          =  +0.83      101  |   +0.18 1353 |   +0.65  898 |  +19.35  377 |  Minnesota
1050  Shakira Gresham           =  +0.83      155  |   -0.22 1710 |   +1.05  583 |   -2.19 1641 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Maggie Taylor             =  +0.83      104  |   +0.38 1170 |   +0.44 1097 |   -3.08 1713 |  Drake
1052  Kendall Perry             =  +0.82      119  |   -0.20 1684 |   +1.02  604 |  +12.12  628 |  Georgetown
1053  Pien Steenbergen          =  +0.82      156  |   -0.02 1538 |   +0.84  735 |  +11.28  663 |  Texas A&M
1054  Kya Hurt                  =  +0.82      119  |   +1.12  654 |   -0.30 1893 |  +13.82  563 |  UCF
1055  Naya Ojukwu               =  +0.82      133  |   +0.70  939 |   +0.12 1427 |  +16.14  476 |  California
1056  Sofia Alonso              =  +0.82      284  |   +2.01  285 |   -1.19 2654 |   +7.71  870 |  California Baptist
1057  Jovi Lefotu               =  +0.82      208  |   -0.61 2101 |   +1.43  390 |   -3.47 1747 |  Hawaii
1058  CJ Latta                  =  +0.82      173  |   +0.99  736 |   -0.17 1757 |   +3.47 1174 |  Boise St.
1059  Stella Sakalas            =  +0.82       88  |   +1.38  528 |   -0.56 2150 |  +19.13  386 |  BYU
1060  Madison Howard            =  +0.82      185  |   +1.10  665 |   -0.28 1865 |   +9.09  791 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Alannah Nerocker          =  +0.81      140  |   -1.05 2453 |   +1.86  228 |   -0.46 1501 |  Bethune-Cookman
1062  Delilah Soltys            =  +0.81      253  |   -0.34 1828 |   +1.15  528 |   +6.51  944 |  James Madison
1063  Amourie Porter            =  +0.81      268  |   +0.64  983 |   +0.16 1375 |   +8.03  844 |  South Fla.
1064  Gabby White               =  +0.80      198  |   +0.88  806 |   -0.07 1641 |   +8.40  825 |  North Carolina
1065  Morgan Trigueiro          =  +0.80      139  |   +0.74  908 |   +0.06 1486 |   +4.11 1122 |  Southern Utah
1066  Tyonna Bailey             =  +0.80      333  |   +0.60 1017 |   +0.20 1340 |   +6.48  949 |  Saint Louis
1067  Janessa Kelley            =  +0.80      136  |   -0.02 1536 |   +0.82  751 |   -9.19 2171 |  Alabama A&M
1068  Kyra Anderson             =  +0.80      193  |   +0.79  870 |   +0.01 1545 |  +19.32  378 |  Texas St.
1069  Natalie Fox               =  +0.80      188  |   -0.69 2170 |   +1.49  363 |   +4.85 1068 |  William & Mary
1070  Taylah Murtagh            =  +0.80      200  |   +0.13 1391 |   +0.67  879 |   -2.06 1633 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Danae Powell              =  +0.80      207  |   -1.58 2803 |   +2.38   92 |   +8.60  816 |  LMU (CA)
1072  Lizzy Gruber              =  +0.79      247  |   +1.30  571 |   -0.51 2089 |   +0.32 1438 |  Maine
1073  Chloe Dix                 =  +0.79      138  |   +0.84  835 |   -0.05 1607 |   +4.42 1096 |  Columbia
1074  Layla Hays                =  +0.79       81  |   -0.09 1584 |   +0.88  709 |  +21.84  309 |  Iowa
1075  Brooke Winchester         =  +0.78      145  |   +0.42 1149 |   +0.36 1172 |   +1.36 1343 |  North Florida
1076  Brianne Bailey            =  +0.78      100  |   +0.40 1159 |   +0.38 1155 |   -0.67 1525 |  Montana St.
1077  Tristen Taylor            =  +0.77      264  |   +0.48 1107 |   +0.30 1235 |   +6.85  923 |  Temple
1078  Jayden McBride            =  +0.77      123  |   +0.80  861 |   -0.03 1587 |   +7.20  904 |  App State
1079  Reagan Wilson             =  +0.77      150  |   +0.66  977 |   +0.12 1432 |   +2.59 1245 |  Toledo
1080  Jessica Ajayi             =  +0.77      135  |   +0.74  912 |   +0.04 1505 |   +8.00  849 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Juliana Rodger            =  +0.77      166  |   +1.83  346 |   -1.07 2579 |   -1.93 1622 |  Morehead St.
1082  Tatum Woodson             =  +0.77      173  |   +0.00 1508 |   +0.77  796 |   -6.17 1948 |  Belmont
1083  Sarah Owona               =  +0.77      224  |   +0.61 1016 |   +0.16 1383 |   +8.90  799 |  Chattanooga
1084  Allie Daniels             =  +0.76      196  |   +1.37  533 |   -0.61 2191 |   -8.79 2136 |  Wright St.
1085  Macy Spencer              =  +0.76      359  |   -0.40 1896 |   +1.16  518 |   +6.70  932 |  VCU
1086  Arianna Jackson           =  +0.76      277  |   -0.05 1553 |   +0.81  761 |  +15.29  502 |  Iowa St.
1087  Addie Biel                =  +0.76      134  |   +0.80  862 |   -0.04 1593 |   +6.72  929 |  App State
1088  Mia Kalich                =  +0.76      209  |   +0.33 1210 |   +0.43 1109 |   +3.71 1159 |  Youngstown St.
1089  Marisa Frost              =  +0.76      215  |   +1.59  436 |   -0.84 2390 |   -0.48 1505 |  North Dakota St.
1090  JaNyla Bush               =  +0.76      192  |   -0.99 2409 |   +1.75  273 |   +5.68 1005 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Angeliki Ziaka            =  +0.76      268  |   -0.39 1877 |   +1.14  535 |   +1.51 1332 |  UC Davis
1092  Savanna Creal             =  +0.75      212  |   +0.66  976 |   +0.10 1455 |   +1.91 1304 |  Vermont
1093  Ashna Tambe               =  +0.75       82  |   +0.34 1204 |   +0.41 1122 |   +8.21  833 |  Penn
1094  Yakiya Milton             =  +0.75       89  |   +0.43 1142 |   +0.32 1214 |  +18.03  420 |  Clemson
1095  Jayci Rath                =  +0.75      128  |   -0.30 1790 |   +1.06  579 |   +6.41  955 |  St. Thomas (MN)
1096  Neleigh Gessert           =  +0.75      206  |   +0.61 1012 |   +0.14 1403 |   +1.54 1328 |  Creighton
1097  McKayla Hosley            =  +0.75      165  |   +0.68  952 |   +0.06 1482 |   -2.61 1676 |  Longwood
1098  Natalia Martinez          =  +0.74      320  |   +0.04 1473 |   +0.71  844 |   +1.14 1363 |  San Diego St.
1099  Shadasia Brackens         =  +0.74      234  |   +0.73  913 |   +0.00 1548 |   -1.49 1595 |  Old Dominion
1100  Mackenzie Wright-Rawls    =  +0.74      214  |   -0.29 1780 |   +1.03  599 |   +6.67  934 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Salma Khedr               =  +0.74      221  |   -0.45 1942 |   +1.18  507 |   +7.25  902 |  UIC
1102  Kayla Jones               =  +0.74      239  |   +0.44 1134 |   +0.30 1236 |   +8.61  815 |  LMU (CA)
1103  Brittany Harshaw          =  +0.74      275  |   +0.36 1195 |   +0.38 1158 |   +9.47  766 |  Kansas
1104  Belle Ratliff             =  +0.73      171  |   +0.37 1178 |   +0.36 1176 |   -0.23 1480 |  North Florida
1105  Payton Muma               =  +0.73      165  |   +1.35  552 |   -0.62 2207 |   -6.32 1957 |  Wyoming
1106  Kyndal Graham             =  +0.72      141  |   +0.37 1183 |   +0.35 1181 |   +6.42  953 |  North Texas
1107  Peris Smith               =  +0.72      140  |   +0.08 1429 |   +0.65  904 |   -3.46 1746 |  Campbell
1108  Lia Anderson              =  +0.72      131  |   +0.31 1235 |   +0.41 1126 |   +6.41  956 |  Ga. Southern
1109  Maria Burliga             =  +0.72      234  |   -0.54 2030 |   +1.26  465 |   +9.49  765 |  San Francisco
1110  J'Adore Young             =  +0.72      284  |   +1.12  657 |   -0.40 1995 |   -3.87 1775 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  TeSani Green              =  +0.71       85  |   +0.13 1395 |   +0.59  966 |   -0.67 1524 |  Lamar University
1112  Mariyah Noel              =  +0.71      151  |   -0.70 2184 |   +1.41  394 |   +5.04 1053 |  Kansas
1113  Kaemyn Bekemeier          =  +0.71      293  |   -0.72 2199 |   +1.43  391 |   +4.83 1070 |  Missouri St.
1114  Tatum West                =  +0.71      201  |   +0.29 1257 |   +0.42 1115 |   -2.19 1642 |  Northern Colo.
1115  Delaney White             =  +0.71      160  |   -0.40 1891 |   +1.10  559 |   +4.24 1111 |  UC Irvine
1116  Claire Fraser             =  +0.70      278  |   +0.82  844 |   -0.12 1690 |   +0.75 1393 |  Seattle U
1117  Reese Zemitis             =  +0.70      290  |   +0.90  788 |   -0.20 1773 |   +1.00 1375 |  Bucknell
1118  Shelby Bowman             =  +0.70      170  |   +0.69  943 |   +0.01 1547 |   -2.53 1670 |  Western Ill.
1119  Jordan Barnes             =  +0.70       96  |   +0.85  824 |   -0.15 1735 |   +5.53 1014 |  Rider
1120  Janae Kent                =  +0.69      285  |   +0.02 1485 |   +0.67  876 |  +10.59  703 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Emmah McAmis              =  +0.69      254  |   +1.10  663 |   -0.41 2001 |   +3.29 1189 |  ETSU
1122  Anyla Herbert             =  +0.69      261  |   +0.81  852 |   -0.12 1694 |   -0.07 1469 |  Iona
1123  Shamira Morton            =  +0.69      157  |   +1.42  508 |   -0.73 2305 |   -0.33 1492 |  Seton Hall
1124  Aniyah Ruddock            =  +0.69      170  |   +0.54 1065 |   +0.14 1395 |   +2.20 1276 |  Arkansas St.
1125  Ally Hollifield           =  +0.68      239  |   -0.26 1747 |   +0.94  652 |   +9.24  785 |  Western Caro.
1126  Kimora Hughes             =  +0.68      157  |   -1.21 2558 |   +1.89  216 |   -2.40 1661 |  Troy
1127  Sanaa Tripp               =  +0.68      131  |   -0.14 1625 |   +0.83  746 |  +13.88  560 |  St. John's (NY)
1128  Olivia Olson              =  +0.68      267  |   +0.33 1219 |   +0.36 1177 |   +1.68 1321 |  Marshall
1129  Nia Scott                 =  +0.68      242  |   -0.25 1742 |   +0.93  657 |   +8.74  809 |  Bryant
1130  Destinee Hooks            =  +0.68      287  |   +0.10 1412 |   +0.58  975 |  +10.91  686 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Saniya Jackson            =  +0.67      182  |   +1.36  537 |   -0.69 2272 |   -7.61 2046 |  Troy
1132  Mya Kone                  =  +0.67      299  |   -0.80 2269 |   +1.47  373 |   +2.45 1259 |  Middle Tenn.
1133  Marta Moscarella          =  +0.67      142  |   +0.82  848 |   -0.15 1728 |   +8.41  824 |  Xavier
1134  Shay Ijiwoye              =  +0.67      379  |   +0.86  820 |   -0.19 1772 |   -3.27 1721 |  Stanford
1135  Ariella Henigan           =  +0.66      291  |   -0.49 1984 |   +1.15  522 |   -0.16 1475 |  Howard
1136  Anastasija Veljovic       =  +0.66      260  |   -1.39 2682 |   +2.05  161 |   +1.91 1305 |  Fordham
1137  Xai Whitfield             =  +0.66      206  |   -0.00 1509 |   +0.66  891 |   +2.44 1260 |  Middle Tenn.
1138  Ella Wigal                =  +0.66      136  |   -1.08 2473 |   +1.74  277 |   +0.35 1435 |  Winthrop
1139  Isla Juffermans           =  +0.66      168  |   +0.27 1275 |   +0.39 1142 |   -1.83 1615 |  Col. of Charleston
1140  Julia Corsentino          =  +0.66      186  |   +1.02  721 |   -0.37 1960 |   -1.05 1562 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Jada Williams             =  +0.66      144  |   +1.63  427 |   -0.97 2504 |   -0.79 1536 |  Milwaukee
1142  Tahys Da Silva            =  +0.66      238  |   -0.38 1867 |   +1.03  594 |  +10.44  707 |  Texas Tech
1143  Morgan Hawkins            =  +0.65      148  |   +0.76  890 |   -0.11 1684 |  -17.13 2578 |  Northern Ariz.
1144  Nevaeh Parrish            =  +0.65      109  |   +1.06  698 |   -0.40 1998 |   +4.41 1097 |  Eastern Wash.
1145  Meghan Schultz            =  +0.65      158  |   -0.22 1700 |   +0.87  715 |   +3.90 1139 |  Green Bay
1146  Macey Fegan               =  +0.65      272  |   +1.04  707 |   -0.39 1985 |   -8.56 2119 |  Akron
1147  Millie Pearson            =  +0.65      121  |   +0.64  990 |   +0.01 1542 |   -6.97 2002 |  Morehead St.
1148  Autumn McCall             =  +0.65      128  |   -0.01 1514 |   +0.65  899 |   +3.86 1143 |  St. Thomas (MN)
1149  Kennedy Harris            =  +0.64      212  |   +0.32 1223 |   +0.32 1215 |  +12.19  626 |  West Virginia
1150  Gia Vukona                =  +0.64      107  |   -0.19 1673 |   +0.83  744 |   +3.45 1177 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Averi Aaron               =  +0.64      234  |   +0.69  944 |   -0.05 1615 |   +5.98  985 |  Purdue
1152  Kirston Verhulst          =  +0.64      273  |   +0.23 1300 |   +0.41 1128 |   +1.67 1322 |  Middle Tenn.
1153  Antonicia Moultrie        =  +0.64      143  |   -0.21 1699 |   +0.86  726 |   -0.46 1502 |  Ohio
1154  Jordin Richardson         =  +0.64      129  |   -0.42 1914 |   +1.06  580 |   -2.27 1649 |  Radford
1155  Rebecca Osei-Owusu        =  +0.64      253  |   +0.61 1011 |   +0.03 1512 |   -8.45 2110 |  FDU
1156  Milana Nenadic            =  +0.64      107  |   +1.29  576 |   -0.65 2240 |   +0.72 1399 |  Seattle U
1157  Amit Arieli               =  +0.64      169  |   +0.75  899 |   -0.12 1685 |   -4.94 1852 |  Campbell
1158  Shorna Preston            =  +0.64      112  |   -1.11 2501 |   +1.75  271 |   +5.79 1002 |  FIU
1159  Camryn O'Neil             =  +0.63      162  |   +0.19 1340 |   +0.44 1098 |   -6.56 1969 |  Jackson St.
1160  Aubree Hupp               =  +0.63      216  |   -0.19 1675 |   +0.82  755 |   -1.41 1588 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Izzy Sullivan             =  +0.63      121  |   +0.53 1071 |   +0.09 1458 |   -4.91 1850 |  Nevada
1162  Aolani Woldai             =  +0.62      201  |   -0.66 2151 |   +1.29  451 |   +5.54 1013 |  UTEP
1163  Kassidy Thompson          =  +0.62      171  |   +0.00 1507 |   +0.62  922 |   +7.73  868 |  New Hampshire
1164  Karrington Asp            =  +0.62      200  |   +0.34 1202 |   +0.28 1249 |   -0.92 1545 |  North Dakota St.
1165  Dakota Nap                =  +0.62      151  |   -0.31 1791 |   +0.93  663 |   +6.22  970 |  Weber St.
1166  Taliah Cornish            =  +0.62       87  |   +0.37 1179 |   +0.24 1290 |   +3.16 1202 |  Charlotte
1167  Jorey Buwalda             =  +0.62      151  |   +0.62 1008 |   -0.00 1553 |   +2.40 1263 |  Green Bay
1168  Mahli Abdouch             =  +0.62      242  |   +1.11  660 |   -0.49 2072 |   -1.00 1551 |  South Dakota St.
1169  Trinity Rowe              =  +0.62      236  |   +1.22  604 |   -0.61 2194 |   +2.54 1249 |  Western Ky.
1170  Jaidyn Gunter             =  +0.61      124  |   -0.16 1647 |   +0.77  788 |   +6.25  966 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Mearah Whitehead          =  +0.61      271  |   +0.79  868 |   -0.18 1765 |   -3.55 1754 |  Wofford
1172  Nicole Ogun               =  +0.61      224  |   -0.13 1621 |   +0.74  818 |   -9.83 2204 |  Utah St.
1173  Ava Sawi                  =  +0.61      182  |   -0.27 1758 |   +0.88  702 |  +10.21  715 |  Furman
1174  Kamryn Doty               =  +0.60      220  |   -0.55 2042 |   +1.15  526 |   +0.32 1440 |  Elon
1175  Kameryn Dorsey            =  +0.60      253  |   -0.24 1730 |   +0.85  734 |   +0.60 1411 |  Binghamton
1176  Justice Zimmerman         =  +0.60      100  |   -0.57 2070 |   +1.18  512 |  +12.56  616 |  Western Caro.
1177  Aryelle Stevens           =  +0.60      165  |   +0.90  784 |   -0.30 1884 |  -11.09 2280 |  Georgia St.
1178  Tanyuel Welch             =  +0.60      232  |   +1.25  592 |   -0.65 2239 |   +8.62  813 |  Missouri
1179  Avery Sussex              =  +0.60      290  |   +0.69  949 |   -0.09 1662 |   +1.10 1366 |  UC Davis
1180  PATIENCE JOHN             =  +0.59      113  |   +0.37 1181 |   +0.22 1312 |  -11.19 2285 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Alex Couch                =  +0.59       81  |   +0.86  814 |   -0.27 1851 |   -0.96 1549 |  Drake
1182  Jocelyne Grier            =  +0.59      380  |   +0.25 1291 |   +0.34 1196 |   +3.19 1198 |  Boston College
1183  Kimmie Hicks              =  +0.59      131  |   +0.56 1054 |   +0.03 1507 |  +11.34  659 |  UNCW
1184  Mason Quinn               =  +0.59      229  |   +1.44  499 |   -0.86 2412 |   +4.19 1117 |  Boise St.
1185  Sienna Dauer              =  +0.59      181  |   -0.39 1879 |   +0.98  627 |   +9.07  792 |  UNCW
1186  Sadie Sin                 =  +0.58      212  |   +1.05  705 |   -0.46 2055 |   +4.17 1118 |  UC San Diego
1187  Sophia Mindermann         =  +0.58      195  |   -0.09 1588 |   +0.68  870 |   -5.75 1917 |  Pacific
1188  Madisyn Jordan            =  +0.58      113  |   -0.08 1576 |   +0.66  892 |   +9.15  789 |  Wake Forest
1189  Whitney Hart              =  +0.57      165  |   +0.85  823 |   -0.28 1854 |   +8.81  804 |  Southern Miss.
1190  Kaitlyn Duhon             =  +0.57      245  |   +0.64  993 |   -0.07 1638 |   +7.40  889 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Aili Tanke                =  +0.57      256  |   +0.06 1446 |   +0.51 1040 |   -7.79 2058 |  Nevada
1192  Aiyanna Perkins           =  +0.57      254  |   -0.40 1901 |   +0.97  630 |   -0.71 1529 |  Massachusetts
1193  Maya Aguilar              =  +0.57      121  |   +0.32 1228 |   +0.25 1284 |   -1.65 1606 |  Mercyhurst
1194  Addisen Mastriano         =  +0.57       92  |   +0.10 1408 |   +0.46 1081 |   -3.32 1725 |  Detroit Mercy
1195  Sharnecce Currie-Jelks    =  +0.57      281  |   +1.09  670 |   -0.52 2106 |   +6.70  931 |  Murray St.
1196  Kamille Brown             =  +0.56      200  |   +1.50  477 |   -0.93 2472 |   +1.79 1313 |  Western Ky.
1197  Mackenzie Pettinelli      =  +0.56      226  |   +0.37 1177 |   +0.19 1351 |   +4.10 1126 |  St. Bonaventure
1198  Angelina Hodgens          =  +0.56       95  |   -0.25 1738 |   +0.81  764 |   -8.37 2101 |  Sacred Heart
1199  Anna Foley                =  +0.56      170  |   +0.29 1264 |   +0.27 1259 |   +0.74 1397 |  Villanova
1200  Reagan Hurst              =  +0.56      187  |   +1.20  612 |   -0.65 2235 |   +1.33 1344 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Alicia Mitchell           =  +0.56       95  |   +0.32 1232 |   +0.24 1291 |   +7.24  903 |  Columbia
1202  Mahogany Chandler-Roberts =  +0.56      432  |   +1.35  544 |   -0.80 2368 |   +8.03  845 |  UCF
1203  Erica Moon                =  +0.56      262  |   +0.13 1392 |   +0.43 1108 |   +3.91 1138 |  Georgia Tech
1204  Zoe Shaw                  =  +0.56       85  |   +0.26 1283 |   +0.30 1233 |  +16.40  471 |  UC Santa Barbara
1205  Soma Okolo                =  +0.56      100  |   +0.18 1347 |   +0.37 1166 |  +23.05  281 |  Miami (FL)
1206  Taja Bennett              =  +0.55       86  |   +0.26 1281 |   +0.30 1238 |   +3.16 1201 |  SFA
1207  Caroline Dotsey           =  +0.55      244  |   +0.88  803 |   -0.33 1921 |   -0.94 1548 |  Massachusetts
1208  Evelyn Shane              =  +0.55      187  |   +0.70  940 |   -0.15 1726 |   +6.79  926 |  Saint Louis
1209  Emma Hart                 =  +0.55      153  |   -0.22 1708 |   +0.77  786 |  -14.17 2439 |  Denver
1210  Ariana Meriedy            =  +0.55      142  |   +0.77  880 |   -0.23 1812 |   +5.06 1052 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Bella Pucci               =  +0.55      423  |   +0.04 1474 |   +0.51 1039 |   -0.94 1547 |  Binghamton
1212  Ande'a Cherisier          =  +0.54       92  |   +0.29 1261 |   +0.25 1275 |  +21.52  320 |  Pittsburgh
1213  Athena Tomlinson          =  +0.54      371  |   -0.23 1717 |   +0.77  795 |   +3.35 1187 |  Boston College
1214  Chaney Spencer            =  +0.54      167  |   +0.05 1454 |   +0.48 1069 |  +16.41  470 |  Texas A&M
1215  Sophie Hawkinson          =  +0.54      179  |   +0.72  925 |   -0.18 1763 |   -1.33 1584 |  North Dakota St.
1216  Laia Crespin Pastor       =  +0.53      295  |   +0.77  885 |   -0.23 1819 |   +5.71 1004 |  VCU
1217  Kloe Froebe               =  +0.53      259  |   +0.77  882 |   -0.24 1822 |  +11.98  635 |  Colorado St.
1218  Keiara Gregory            =  +0.53      112  |   -0.65 2126 |   +1.18  511 |   +3.79 1149 |  Bethune-Cookman
1219  Ada Toribio               =  +0.53      349  |   +0.48 1102 |   +0.05 1494 |   +7.43  886 |  VCU
1220  Hailee Swain              =  +0.53      395  |   +0.39 1164 |   +0.14 1397 |   -3.60 1759 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Krystal Arnason           =  +0.53      217  |   -0.08 1579 |   +0.62  927 |   +2.91 1217 |  Idaho St.
1222  Brecken Snotherly         =  +0.53      358  |   +0.12 1400 |   +0.41 1124 |   +7.73  867 |  High Point
1223  Chelsea Bishop            =  +0.53      148  |   +0.64  996 |   -0.10 1676 |   +1.18 1358 |  UT Arlington
1224  E'Zaria Adams             =  +0.53      162  |   +1.75  386 |   -1.22 2674 |   +1.17 1360 |  IU Indy
1225  Olivia O'Meally           =  +0.53      103  |   -0.44 1935 |   +0.97  634 |   +6.50  946 |  NJIT
1226  Kira Reynolds             =  +0.53      145  |   -0.40 1893 |   +0.93  662 |  +12.05  630 |  Colorado
1227  Alyse Aby                 =  +0.53      174  |   -0.02 1530 |   +0.54 1009 |   +1.98 1298 |  Eastern Wash.
1228  Greta Ramon               =  +0.52      122  |   -0.10 1595 |   +0.62  920 |   -4.22 1799 |  North Ala.
1229  Naylee Cortes             =  +0.52      140  |   -0.10 1598 |   +0.62  918 |   +9.73  746 |  UNCW
1230  Aurora Almón              =  +0.52       96  |   -0.32 1809 |   +0.85  732 |   +9.87  733 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jyah LoVett               =  +0.52      253  |   +0.07 1442 |   +0.45 1087 |   +0.05 1464 |  Toledo
1232  Lea Bartelme              =  +0.52      191  |   +0.11 1405 |   +0.41 1127 |  +10.61  701 |  Maryland
1233  Khloe Ford                =  +0.51      249  |   +1.31  567 |   -0.79 2358 |   +7.39  890 |  Missouri
1234  Julia Leach               =  +0.51      192  |   -0.71 2192 |   +1.22  485 |   +2.47 1256 |  Air Force
1235  Komari Booker             =  +0.51       90  |   +0.73  915 |   -0.22 1803 |   +4.29 1106 |  NIU
1236  Talia Maxwell             =  +0.50      180  |   +1.70  398 |   -1.20 2660 |   -0.69 1527 |  Cal St. Fullerton
1237  Amya Moody                =  +0.50       99  |   +0.30 1248 |   +0.21 1333 |   -1.65 1605 |  CSUN
1238  Samara Morrow             =  +0.50      145  |   +1.48  484 |   -0.98 2516 |  +10.82  691 |  Abilene Christian
1239  Chloe Oliver              =  +0.50      262  |   +0.72  922 |   -0.22 1806 |   +2.86 1220 |  Cleveland St.
1240  Neenah George             =  +0.49      207  |   +1.03  718 |   -0.53 2119 |   -4.77 1844 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Maggie Cavanaugh          =  +0.49      294  |   -0.10 1590 |   +0.59  962 |   +5.47 1018 |  New Hampshire
1242  Destiny Thomas            =  +0.49      217  |   +0.58 1037 |   -0.08 1652 |   +1.47 1338 |  Memphis
1243  Miyah Brown               =  +0.49      261  |   +0.32 1220 |   +0.17 1369 |   +6.89  921 |  UIC
1244  Raina McGowens            =  +0.49      289  |   +0.00 1504 |   +0.49 1063 |   +8.84  803 |  Furman
1245  Danni Scully              =  +0.49      103  |   +0.98  745 |   -0.49 2071 |   +3.06 1206 |  Ohio
1246  Angela Carroll            =  +0.49      179  |   +0.47 1112 |   +0.02 1524 |   +1.01 1374 |  Arkansas St.
1247  Zoe Stewart               =  +0.49      352  |   +0.09 1418 |   +0.40 1137 |   +0.14 1459 |  Howard
1248  Alli Zajac                =  +0.49      116  |   +1.10  667 |   -0.61 2195 |  -10.40 2240 |  Eastern Mich.
1249  Cate Carlson              =  +0.48      216  |   +0.06 1445 |   +0.42 1111 |   -1.29 1582 |  Radford
1250  Rose Simpson              =  +0.48      185  |   +0.71  927 |   -0.23 1814 |   +0.19 1452 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Ashleigh Connor           =  +0.48      256  |   +0.46 1119 |   +0.03 1514 |  +14.14  549 |  Iowa St.
1252  Kyra Bruyndoncx           =  +0.48      239  |   +0.39 1166 |   +0.09 1457 |   +0.89 1381 |  Davidson
1253  Anna Stromberg            =  +0.48      110  |   +0.56 1053 |   -0.08 1645 |   -1.81 1614 |  NIU
1254  Alexis Leyva              =  +0.48      303  |   -0.28 1760 |   +0.76  808 |   -2.92 1698 |  Wichita St.
1255  Marta Fernandez           =  +0.48      191  |   +0.31 1237 |   +0.17 1366 |   +2.95 1215 |  Cincinnati
1256  Ivy Brown                 =  +0.48      191  |   -0.29 1773 |   +0.76  797 |   +9.44  769 |  Fresno St.
1257  Carmaya Bowman            =  +0.48      117  |   -0.22 1704 |   +0.70  853 |   -1.03 1556 |  Mercyhurst
1258  Jala Wilson               =  +0.48      179  |   -0.64 2120 |   +1.11  550 |   +5.14 1043 |  Mercer
1259  Jordyn DeVaughn           =  +0.48      301  |   +0.58 1033 |   -0.10 1677 |   +2.81 1225 |  Air Force
1260  Megan Hollingsworth       =  +0.48      282  |   -0.53 2022 |   +1.01  610 |   +2.77 1228 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Cambree Blackham          =  +0.47      229  |   -0.91 2345 |   +1.38  409 |   -1.55 1600 |  Utah Valley
1262  Cyriah Griffin            =  +0.47      216  |   -0.56 2052 |   +1.03  597 |   +6.95  919 |  VCU
1263  Kyra Perkins              =  +0.47      162  |   +0.53 1070 |   -0.06 1630 |   +4.93 1061 |  Ga. Southern
1264  Opal Bird                 =  +0.47      282  |   -0.19 1681 |   +0.66  885 |   +6.13  974 |  Wake Forest
1265  Kayleigh Heckel           =  +0.47       84  |   -0.28 1768 |   +0.75  810 |   +2.50 1251 |  UConn
1266  Quinn Vice                =  +0.47      230  |   +0.74  911 |   -0.27 1847 |   -5.47 1892 |  Drake
1267  Claire Sheppard           =  +0.47      157  |   -0.06 1561 |   +0.53 1028 |   -0.72 1531 |  South Dakota St.
1268  Taia McMechan             =  +0.47      153  |   +0.83  839 |   -0.36 1958 |   -1.81 1613 |  Sacred Heart
1269  Brianna Byars             =  +0.47      361  |   +1.19  617 |   -0.72 2302 |   +3.88 1140 |  Georgetown
1270  Cora Horvath              =  +0.46      208  |   +0.75  898 |   -0.29 1873 |   -2.31 1650 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Meredith Tippner          =  +0.46      337  |   -0.15 1634 |   +0.61  933 |   +7.02  915 |  High Point
1272  Ericka Huggins            =  +0.46      107  |   +1.02  722 |   -0.56 2147 |   -0.75 1533 |  Northern Colo.
1273  Elisha Dykstra            =  +0.46      105  |   -0.36 1852 |   +0.83  745 |   -3.81 1773 |  Lindenwood
1274  Grace Galbavy             =  +0.46      222  |   -1.32 2635 |   +1.78  259 |   +6.47  950 |  Wake Forest
1275  Hannah Linthacum          =  +0.46      195  |   +0.48 1104 |   -0.02 1581 |   +5.37 1028 |  Missouri St.
1276  Kamari Sims               =  +0.46      225  |   +0.74  907 |   -0.28 1866 |   +3.18 1199 |  George Washington
1277  Carla Viegas              =  +0.46      289  |   +0.74  905 |   -0.28 1869 |   +5.27 1037 |  Duquesne
1278  Mable Doumbia             =  +0.46      150  |   -0.08 1575 |   +0.53 1022 |   +1.51 1331 |  FIU
1279  Nila Giraud               =  +0.45      117  |   -0.33 1817 |   +0.79  778 |   +2.79 1227 |  Siena
1280  J'Niya Weaver             =  +0.45      145  |   +1.15  637 |   -0.69 2273 |   -0.54 1511 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jeriyah Baines            =  +0.45       88  |   +0.50 1087 |   -0.05 1617 |   -4.54 1818 |  East Texas A&M
1282  Stella Mavuanga           =  +0.45      148  |   +0.24 1295 |   +0.21 1327 |   +5.98  986 |  Xavier
1283  Veronaye Charlton         =  +0.45      145  |   -0.40 1894 |   +0.85  728 |   +5.29 1033 |  Austin Peay
1284  Mia Broom                 =  +0.45      319  |   +0.22 1317 |   +0.23 1304 |   +4.01 1131 |  Columbia
1285  Vienna Murray             =  +0.45       85  |   +0.86  815 |   -0.41 2007 |  +22.51  295 |  Oklahoma
1286  Kaitlin Cassidy           =  +0.45      158  |   +0.94  763 |   -0.49 2074 |   -1.02 1554 |  SIUE
1287  Abbey Vallance            =  +0.45      142  |   -1.51 2755 |   +1.96  195 |   +2.65 1242 |  St. Thomas (MN)
1288  Elizabeth Gentry          =  +0.45      211  |   -1.51 2756 |   +1.96  196 |   +0.28 1444 |  Utah Valley
1289  Saniya Jones              =  +0.45       85  |   +0.32 1227 |   +0.13 1414 |   +1.45 1340 |  Howard
1290  Ines Zounia               =  +0.45      123  |   +0.76  893 |   -0.31 1900 |   +3.25 1194 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jayla Hearp               =  +0.45      228  |   +0.78  875 |   -0.34 1928 |   -3.21 1719 |  East Carolina
1292  Markayla Holland          =  +0.45      274  |   -0.43 1927 |   +0.87  712 |   +2.25 1272 |  Ga. Southern
1293  Grace Sundback            =  +0.45      139  |   -0.34 1830 |   +0.79  776 |   +0.37 1433 |  Siena
1294  Theresa Biladi            =  +0.44      251  |   +0.51 1086 |   -0.07 1637 |   -7.77 2056 |  FDU
1295  Vera Söderblom            =  +0.44      147  |   -0.11 1600 |   +0.55 1005 |   +1.46 1339 |  USC Upstate
1296  Mary-Kate Tshibuabua      =  +0.44      261  |   +0.72  920 |   -0.28 1867 |   +4.13 1120 |  George Mason
1297  Ariadna Termis            =  +0.44      264  |   +0.16 1364 |   +0.28 1253 |   +2.41 1262 |  Georgia Tech
1298  Jaelynn Housey            =  +0.44      254  |   -0.45 1951 |   +0.89  695 |   -3.35 1727 |  Fla. Atlantic
1299  Zeryhia Aokuso            =  +0.44      217  |   +0.88  805 |   -0.44 2031 |   +2.56 1246 |  Gonzaga
1300  Tristan Rickenbacker      =  +0.43      143  |   +0.43 1139 |   -0.00 1557 |   -3.38 1732 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Kyndall Hunter            =  +0.43      304  |   +0.85  826 |   -0.42 2016 |   +5.40 1025 |  Purdue
1302  Asha Nightingale          =  +0.42      124  |   +0.06 1453 |   +0.36 1170 |   +5.31 1032 |  Davidson
1303  Diamond Watters           =  +0.42      134  |   +0.78  878 |   -0.36 1953 |   -0.66 1522 |  Towson
1304  Celeste Harper            =  +0.42      185  |   +0.09 1422 |   +0.33 1207 |   -1.48 1593 |  Manhattan
1305  Akeelah Lafleur           =  +0.41       92  |   -0.31 1793 |   +0.72  836 |   +0.74 1395 |  Towson
1306  Caroline Mullins          =  +0.41      170  |   +0.98  744 |   -0.57 2157 |   +0.94 1377 |  Coastal Carolina
1307  Anna Kunzwiler            =  +0.41      202  |   -0.08 1578 |   +0.50 1053 |   +0.67 1404 |  Bucknell
1308  Khadee Hession            =  +0.41      185  |   +0.37 1184 |   +0.04 1499 |  +14.18  547 |  Tulane
1309  Layla-J Cameron           =  +0.41       94  |   +0.16 1367 |   +0.25 1271 |   -4.09 1789 |  Central Ark.
1310  Natalie Ramsey            =  +0.41       85  |   -0.22 1706 |   +0.63  912 |   +7.30  897 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Breauna Ware              =  +0.41      273  |   -0.10 1597 |   +0.51 1035 |   +6.03  982 |  Wake Forest
1312  Kayl Petersen             =  +0.41      263  |   +0.81  853 |   -0.40 1989 |   +0.92 1379 |  Marquette
1313  Dayana Mendes             =  +0.41      149  |   +0.66  972 |   -0.26 1835 |  +20.70  345 |  Miami (FL)
1314  Xiao Zhang                =  +0.40      149  |   +0.18 1349 |   +0.22 1313 |  +13.95  555 |  Iowa St.
1315  Addy Horsley              =  +0.40       88  |   -0.37 1863 |   +0.78  784 |   -1.03 1559 |  Utah St.
1316  Cherie Spencer            =  +0.40      224  |   +0.12 1399 |   +0.28 1250 |   +5.81 1000 |  North Texas
1317  Gracyn Lovette            =  +0.40      343  |   +0.29 1251 |   +0.10 1449 |   -4.63 1826 |  Lehigh
1318  Solenne Olenga            =  +0.40      187  |   +0.52 1076 |   -0.13 1706 |   -6.02 1935 |  Lamar University
1319  Sydney White              =  +0.39      204  |   -0.15 1644 |   +0.54 1010 |   +3.99 1132 |  Weber St.
1320  AVERY.HURST               =  +0.39      231  |   +0.77  886 |   -0.38 1976 |   -9.89 2209 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Diann Jackson             =  +0.38      172  |   +0.64  987 |   -0.26 1841 |   -5.18 1863 |  Buffalo
1322  Kaylah Thornton           =  +0.38      205  |   -0.10 1596 |   +0.48 1071 |   -9.69 2195 |  Akron
1323  Believe Tshibangu         =  +0.38      157  |   +0.20 1332 |   +0.18 1355 |  -10.12 2223 |  Eastern Mich.
1324  Reagan Bender             =  +0.38      112  |   +0.17 1360 |   +0.21 1324 |  +19.80  368 |  Louisville
1325  Gina Nikola Pirjak        =  +0.38      194  |   -0.61 2105 |   +0.99  620 |  +14.37  539 |  Tulsa
1326  Sophia Askew-Goncalves    =  +0.38      115  |   +0.57 1039 |   -0.20 1776 |  -11.02 2274 |  Grambling
1327  Alexandra Cummins         =  +0.37      190  |   +0.51 1084 |   -0.14 1717 |   +2.15 1286 |  UC San Diego
1328  Lamiracle Lebon           =  +0.37      145  |   -0.13 1622 |   +0.51 1038 |   -5.00 1853 |  Pacific
1329  Taryn Campbell            =  +0.37      226  |   +0.57 1040 |   -0.20 1779 |   -6.71 1981 |  Central Conn. St.
1330  Emma Blair                =  +0.37      159  |   -0.25 1740 |   +0.62  925 |   +0.87 1384 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Haven Joseph              =  +0.37      134  |   -0.57 2068 |   +0.94  656 |  -15.00 2492 |  Oral Roberts
1332  Grace Koepke              =  +0.36      136  |   -0.45 1946 |   +0.81  762 |   -4.38 1809 |  American
1333  Winner Bartholomew        =  +0.36      187  |   +0.78  877 |   -0.42 2015 |   +5.99  983 |  Georgetown
1334  Morgan Maldonado          =  +0.36      207  |   +0.64  992 |   -0.28 1860 |   +4.29 1107 |  Boise St.
1335  Jim'Miyah Branton         =  +0.36      162  |   -0.76 2233 |   +1.12  548 |   +6.55  942 |  Austin Peay
1336  Macie Taylor              =  +0.36      280  |   +0.67  965 |   -0.31 1903 |   +2.47 1255 |  Cleveland St.
1337  Grace Foster              =  +0.35      208  |   +0.39 1167 |   -0.03 1592 |   +4.24 1114 |  Boise St.
1338  Micah O'Dell              =  +0.35      263  |   -1.10 2485 |   +1.45  381 |   +3.26 1191 |  Mercer
1339  Chauncey Andersen         =  +0.35      160  |   -0.48 1970 |   +0.82  750 |   +8.87  802 |  UC Santa Barbara
1340  Lucia France              =  +0.34      153  |   +0.21 1325 |   +0.14 1406 |   +3.04 1207 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Indiah Hutchinson         =  +0.34       89  |   +0.59 1026 |   -0.25 1830 |   -0.86 1539 |  Howard
1342  Madison Lepley            =  +0.34      131  |   -0.20 1693 |   +0.54 1011 |   -2.02 1630 |  Purdue Fort Wayne
1343  Brooke Suttle             =  +0.34      311  |   +0.54 1069 |   -0.20 1774 |   +4.50 1092 |  Penn
1344  Doyinsola Modesayor Lijir =  +0.33      203  |   +1.74  387 |   -1.41 2771 |   +6.99  918 |  DePaul
1345  Hilary Fuller             =  +0.33      118  |   -0.69 2172 |   +1.02  601 |  +11.02  677 |  Oregon
1346  Ari Woodard               =  +0.33      244  |   +1.03  715 |   -0.70 2277 |   -1.07 1563 |  Seton Hall
1347  Luisa Vydrova             =  +0.33      231  |   -0.77 2241 |   +1.10  562 |   +0.04 1466 |  Yale
1348  Caitie Gingras            =  +0.33       93  |   +1.05  701 |   -0.72 2301 |   -1.76 1611 |  Eastern Wash.
1349  Ilse de Vries             =  +0.33      155  |   +0.20 1330 |   +0.13 1421 |   -1.94 1624 |  Stanford
1350  Jaidyn Harper             =  +0.33       87  |   -0.73 2213 |   +1.06  578 |   +4.24 1112 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Fanta Kone                =  +0.32      197  |   -0.46 1956 |   +0.79  777 |   -2.76 1686 |  Sam Houston
1352  Lorena Awou               =  +0.32      101  |   +0.38 1175 |   -0.05 1620 |  +22.99  283 |  Baylor
1353  Paige Kohler              =  +0.32      190  |   -0.65 2127 |   +0.97  632 |   +2.08 1291 |  Fairfield
1354  Georgia Simonsen          =  +0.32      200  |   -0.17 1659 |   +0.49 1059 |   -1.87 1618 |  Radford
1355  Chinenye Odenigbo         =  +0.32      200  |   +0.22 1318 |   +0.11 1444 |   -0.09 1470 |  Massachusetts
1356  Haeli Tart                =  +0.32       94  |   -0.39 1881 |   +0.71  842 |   +3.72 1158 |  Southern Ill.
1357  Keira Scott               =  +0.32      190  |   -0.35 1831 |   +0.67  880 |  +12.03  631 |  Syracuse
1358  Jasmynne Gibson           =  +0.32      221  |   +0.52 1080 |   -0.20 1778 |   +9.98  725 |  UCF
1359  Emmy Stout                =  +0.32      199  |   -0.68 2162 |   +1.00  616 |   -3.61 1760 |  Liberty
1360  Claudia Clement Marsan    =  +0.32       86  |   +0.70  936 |   -0.38 1975 |   -0.06 1468 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Angelina Pelayo           =  +0.32      126  |   -0.25 1743 |   +0.57  984 |   -4.03 1785 |  Wofford
1362  Anisa Akinola             =  +0.31      181  |   -1.46 2729 |   +1.77  261 |   -2.97 1704 |  Queens (NC)
1363  Shirel Nahum              =  +0.31      199  |   +0.44 1128 |   -0.13 1712 |   +3.09 1205 |  UC Irvine
1364  Nilah Rivera              =  +0.31       90  |   +0.04 1472 |   +0.27 1260 |   -3.92 1779 |  Hampton
1365  Jazmyne Jackson           =  +0.31      241  |   +1.31  568 |   -1.00 2533 |   -0.26 1486 |  Louisiana
1366  Amor Harris               =  +0.31      155  |   +0.31 1236 |   -0.00 1556 |   +2.88 1219 |  George Washington
1367  Shakara McCline           =  +0.31      191  |   -0.38 1871 |   +0.68  866 |   +5.56 1011 |  Southern Ill.
1368  Silvia Gonzalez           =  +0.31      220  |   +1.08  682 |   -0.77 2341 |   +3.77 1150 |  Cleveland St.
1369  Bella Hasan               =  +0.30      128  |   +0.43 1138 |   -0.13 1707 |   -0.18 1477 |  Southern Utah
1370  Avery Mier                =  +0.30       99  |   -0.70 2177 |   +1.00  611 |   -1.87 1617 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Alexis Hess               =  +0.30      156  |   -0.47 1967 |   +0.77  785 |   +5.50 1017 |  Sacramento St.
1372  Esther Rodellar           =  +0.30      166  |   +0.19 1341 |   +0.11 1441 |   -3.72 1768 |  Sam Houston
1373  Amaya Williams            =  +0.30      129  |   -0.29 1778 |   +0.59  963 |  +18.62  402 |  Arizona St.
1374  Evelyn McKnight           =  +0.30      203  |   +0.63 1005 |   -0.33 1922 |   +1.98 1297 |  Youngstown St.
1375  Madison Eddings           =  +0.30      117  |   +0.23 1298 |   +0.06 1483 |   -6.74 1987 |  Jackson St.
1376  Olivia Leung              =  +0.30      329  |   +0.42 1147 |   -0.13 1703 |   +0.84 1386 |  Dayton
1377  Laura Hauge               =  +0.29      141  |   -0.01 1522 |   +0.31 1227 |   +2.71 1235 |  St. Thomas (MN)
1378  Delainey Miller           =  +0.29      217  |   +0.58 1036 |   -0.28 1862 |   +3.88 1141 |  Santa Clara
1379  Madison Fitzgibbon        =  +0.29      259  |   +0.83  836 |   -0.54 2131 |   -1.55 1599 |  Milwaukee
1380  Stanislava Kabernick      =  +0.29       90  |   +0.26 1284 |   +0.03 1508 |   +3.80 1147 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Tamia Watkins             =  +0.29      251  |   +0.40 1160 |   -0.11 1681 |   -0.31 1489 |  Elon
1382  Adrianna Gonzalez         =  +0.29      292  |   +1.14  643 |   -0.85 2404 |   -0.38 1495 |  Iona
1383  Alyvia McCorkle           =  +0.29      230  |   +1.07  689 |   -0.78 2345 |  +12.70  607 |  Houston
1384  Eanae Dagons              =  +0.28      209  |   -0.36 1849 |   +0.64  909 |   +3.62 1168 |  Indiana St.
1385  Mia James                 =  +0.28      170  |   +0.26 1280 |   +0.02 1521 |   -3.60 1758 |  Col. of Charleston
1386  Grace Booth               =  +0.28      247  |   +0.33 1216 |   -0.05 1611 |   +0.86 1385 |  USC Upstate
1387  Whitney Stafford          =  +0.28      255  |   -0.18 1667 |   +0.46 1082 |  -11.04 2276 |  Kent St.
1388  Maja Rohkohl              =  +0.28      108  |   -0.00 1511 |   +0.28 1247 |   +7.43  887 |  Duquesne
1389  Mackenzie Shivers         =  +0.28      106  |   +0.03 1482 |   +0.25 1273 |   +7.70  871 |  Oregon St.
1390  Mya Nicholson             =  +0.28      148  |   -0.62 2108 |   +0.90  687 |   -9.99 2214 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Anjanae Richardson        =  +0.28      272  |   +0.89  796 |   -0.62 2201 |   +0.31 1441 |  Memphis
1392  Abigail Casper            =  +0.27      163  |   +0.02 1487 |   +0.25 1274 |   -3.22 1720 |  Holy Cross
1393  Jovana Jevtovic           =  +0.26      115  |   +0.44 1133 |   -0.17 1758 |  +14.22  545 |  California
1394  Zaniyah Williams          =  +0.26       97  |   -0.15 1641 |   +0.41 1125 |   +4.39 1098 |  Auburn
1395  Adama Badjie Coly         =  +0.26      133  |   +0.27 1271 |   -0.01 1567 |   -0.26 1485 |  FIU
1396  Jorah Eppley              =  +0.26      223  |   +0.01 1494 |   +0.24 1293 |  -10.96 2271 |  Stetson
1397  Aniyah Riddell            =  +0.26       94  |   +0.81  851 |   -0.56 2145 |   +8.09  839 |  Idaho
1398  Rayne Wright              =  +0.25      184  |   +1.83  347 |   -1.57 2847 |   +9.13  790 |  Richmond
1399  Nayli Padilla             =  +0.25      222  |   +0.01 1503 |   +0.25 1289 |   +0.48 1422 |  San Diego St.
1400  Nevaeh Lucious            =  +0.25      153  |   -0.64 2122 |   +0.89  694 |   +4.01 1130 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Aubrey Hishaw             =  +0.25      167  |   -0.01 1515 |   +0.26 1270 |  -13.00 2389 |  Oral Roberts
1402  Timberlynn Yeast          =  +0.25      103  |   +0.67  963 |   -0.42 2017 |   +2.32 1268 |  Robert Morris
1403  Liv Collins               =  +0.25       96  |   +0.22 1311 |   +0.03 1515 |   -8.70 2126 |  Portland St.
1404  Paris Santacaterina       =  +0.25      149  |   -0.80 2271 |   +1.05  587 |   -4.10 1791 |  Central Ark.
1405  Avory DeCoite             =  +0.24       82  |   +0.14 1385 |   +0.11 1443 |   +0.37 1430 |  Montana
1406  Ava Card                  =  +0.24      130  |   +0.80  864 |   -0.55 2143 |   +9.87  732 |  Chattanooga
1407  Lanaijha Johnson          =  +0.24      165  |   -0.16 1648 |   +0.40 1136 |   -4.74 1841 |  Sam Houston
1408  Larissa Hubbard           =  +0.24      102  |   -1.14 2522 |   +1.38  408 |   +0.56 1416 |  Lamar University
1409  Eva Levingston            =  +0.24      159  |   +0.37 1182 |   -0.13 1708 |   -0.23 1482 |  Robert Morris
1410  Lev Feiman                =  +0.24      221  |   -0.38 1872 |   +0.62  928 |   +3.68 1163 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Joniyah Bland-Fitzpatrick =  +0.24      211  |   -0.25 1734 |   +0.48 1070 |   +2.07 1293 |  Bowling Green
1412  Bailey Flavell            =  +0.23      305  |   +0.17 1362 |   +0.07 1479 |   -5.36 1881 |  Hawaii
1413  Crislyn Rose              =  +0.23      335  |   +0.64  989 |   -0.40 1999 |   -1.09 1564 |  Arkansas St.
1414  Emily Eadie               =  +0.23      183  |   +0.10 1410 |   +0.13 1408 |   +2.31 1269 |  Princeton
1415  Sydney Huber              =  +0.23      237  |   +1.76  379 |   -1.53 2832 |   +7.35  893 |  Murray St.
1416  Skye Owen                 =  +0.23      133  |   +0.11 1404 |   +0.12 1424 |   +2.76 1230 |  Florida
1417  Joi Williams              =  +0.23      263  |   +0.90  786 |   -0.67 2254 |   +1.23 1350 |  App State
1418  Braxcynn Baker            =  +0.23      262  |   -0.45 1944 |   +0.68  871 |   +4.09 1127 |  Southern Ill.
1419  Shay Shippen              =  +0.23      129  |   +0.57 1042 |   -0.34 1933 |   -4.31 1804 |  Montana
1420  Jordan Jones              =  +0.23      145  |   -0.34 1825 |   +0.57  987 |   +5.95  989 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Ayse Melek Demirer        =  +0.22       84  |   -0.38 1873 |   +0.60  945 |  +20.87  339 |  Louisville
1422  Naia Tanuvasa             =  +0.22      184  |   -0.67 2158 |   +0.89  693 |   +0.89 1382 |  Utah Valley
1423  Savannah Curry            =  +0.22      176  |   -0.35 1844 |   +0.57  978 |   +9.29  781 |  South Fla.
1424  Izzy McPherson            =  +0.22      244  |   -0.31 1792 |   +0.53 1027 |   +7.31  896 |  Chattanooga
1425  Julia Karpell             =  +0.22      118  |   +0.43 1143 |   -0.21 1789 |   +2.07 1292 |  Rider
1426  Kaleigh Thompson          =  +0.22      160  |   +0.69  945 |   -0.47 2061 |  +10.06  721 |  Louisiana Tech
1427  Kennedy Holman            =  +0.22      114  |   -1.14 2521 |   +1.36  420 |  +10.92  683 |  Oregon
1428  Grace Hintz               =  +0.22      203  |   +0.80  865 |   -0.58 2165 |   +1.99 1296 |  Weber St.
1429  Marta Forsline            =  +0.22      249  |   +0.33 1208 |   -0.12 1686 |   +0.20 1451 |  UC Davis
1430  Isabella Wesley           =  +0.22      241  |   +0.57 1044 |   -0.35 1942 |   -1.03 1557 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Madison Austin            =  +0.22      117  |   +0.96  755 |   -0.74 2317 |  +10.60  702 |  Illinois St.
1432  Sara Schmerbach           =  +0.21      136  |   +0.72  921 |   -0.51 2091 |   +2.65 1241 |  Santa Clara
1433  Madison Roman             =  +0.21      272  |   +0.19 1344 |   +0.02 1523 |   +4.25 1109 |  UAlbany
1434  Izzy Adams                =  +0.21      223  |   -0.19 1672 |   +0.40 1139 |   +7.61  879 |  Bryant
1435  D'Myjah Bolds             =  +0.21      294  |   +1.46  494 |   -1.25 2689 |   +5.58 1010 |  Saint Louis
1436  Taelar Felton             =  +0.20      124  |   -0.13 1619 |   +0.34 1203 |  -23.49 2816 |  Southern U.
1437  Ashley Chea               =  +0.20      316  |   +1.36  541 |   -1.16 2637 |   +3.30 1188 |  Princeton
1438  Johanna Flores            =  +0.20      182  |   -0.17 1653 |   +0.37 1167 |   -3.44 1742 |  Iona
1439  Cori Allen                =  +0.20      191  |   +0.30 1244 |   -0.10 1678 |   -0.11 1472 |  Dayton
1440  Jayla Constant            =  +0.20      260  |   -0.02 1534 |   +0.22 1318 |   -3.74 1769 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Avery Waddington          =  +0.20      194  |   +0.89  792 |   -0.70 2276 |   -5.78 1918 |  Montana
1442  Audrey Annee              =  +0.20       98  |   -0.41 1913 |   +0.61  935 |   +3.26 1193 |  Army West Point
1443  Alden Yergey              =  +0.19      179  |   +0.59 1027 |   -0.40 1992 |   +6.93  920 |  UMBC
1444  Marisa Chapman            =  +0.19      230  |   -1.11 2500 |   +1.31  443 |   +0.20 1448 |  Yale
1445  Imani Daniel              =  +0.19      238  |   -0.47 1963 |   +0.66  888 |   -0.33 1490 |  Louisiana
1446  Jocelyn Tate              =  +0.19      162  |   -0.30 1788 |   +0.49 1056 |  -21.95 2772 |  Southern U.
1447  Norah Gessert             =  +0.19      172  |   -0.34 1824 |   +0.53 1021 |   +2.16 1282 |  Creighton
1448  Rylee Bess                =  +0.19      268  |   -1.42 2703 |   +1.61  319 |   +7.18  905 |  High Point
1449  Audrey Shindelar          =  +0.19      197  |   +0.41 1156 |   -0.22 1800 |   -2.24 1644 |  South Dakota St.
1450  Maria Sánchez Pitarch     =  +0.19      248  |   -0.15 1637 |   +0.34 1201 |   -4.18 1797 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Yanniah Boyd              =  +0.19      378  |   +0.96  752 |   -0.78 2343 |   -1.96 1626 |  Binghamton
1452  Ava Zediker               =  +0.18      300  |   +0.49 1095 |   -0.31 1899 |   +1.50 1333 |  Creighton
1453  Simone Pelish             =  +0.18      171  |   +0.76  895 |   -0.57 2163 |   +0.93 1378 |  Villanova
1454  Ellie Richardson          =  +0.18      205  |   +0.23 1310 |   -0.04 1605 |   +9.33  777 |  Western Caro.
1455  Zhen Craft                =  +0.18      140  |   -0.04 1549 |   +0.22 1309 |  +21.44  321 |  Tennessee
1456  SaBreya Monsanto          =  +0.18      141  |   -1.27 2605 |   +1.45  380 |   -0.29 1487 |  ETSU
1457  Amaya Redd                =  +0.18      183  |   -0.43 1928 |   +0.61  938 |   -0.47 1504 |  Tennessee Tech
1458  Savannah White            =  +0.18      251  |   +0.16 1368 |   +0.02 1530 |  -12.30 2354 |  Penn St.
1459  Filippa Tilliander        =  +0.18       88  |   -1.36 2658 |   +1.53  345 |   +8.10  837 |  Oregon
1460  Isabella Casey            =  +0.18      207  |   +1.13  647 |   -0.95 2487 |   +1.96 1300 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Torri James               =  +0.17      188  |   +0.91  778 |   -0.74 2313 |   +1.70 1319 |  Western Ky.
1462  Savannah Stricker         =  +0.17      133  |   +0.07 1439 |   +0.10 1447 |   -3.03 1708 |  New Mexico
1463  Alexandra Eschmeyer       =  +0.17      291  |   -0.05 1551 |   +0.22 1315 |   -3.87 1774 |  Stanford
1464  Rubi Gray                 =  +0.17      188  |   -0.28 1763 |   +0.45 1093 |   +9.36  774 |  Fresno St.
1465  Pahlyss Hokianga          =  +0.17      144  |   +0.02 1489 |   +0.15 1394 |   +7.78  862 |  Portland
1466  Alyssa Berry              =  +0.17      158  |   +0.68  953 |   -0.52 2105 |   -0.25 1483 |  Purdue Fort Wayne
1467  Emma Haan                 =  +0.16      281  |   +1.42  507 |   -1.26 2694 |   -0.15 1473 |  Vermont
1468  Aubrie Kierscht           =  +0.16      147  |   -0.74 2220 |   +0.91  679 |   +3.44 1178 |  USC Upstate
1469  Ines Bettencourt          =  +0.16      299  |   -0.37 1860 |   +0.53 1029 |   +0.56 1418 |  Gonzaga
1470  Daria Shishkina           =  +0.15      268  |   -0.20 1683 |   +0.35 1188 |   +2.24 1273 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jaeda Murphy              =  +0.15      272  |   -0.47 1961 |   +0.62  923 |   -2.37 1655 |  Milwaukee
1472  Sania Richardson          =  +0.15      246  |   -1.01 2424 |   +1.16  521 |   +5.55 1012 |  Auburn
1473  Ruke Ogbevire             =  +0.15      100  |   +0.06 1452 |   +0.09 1461 |   -3.66 1764 |  Sam Houston
1474  Mia Bergstrom             =  +0.15      287  |   -0.01 1517 |   +0.16 1386 |   +4.72 1078 |  Saint Louis
1475  Ava Raymond               =  +0.15      187  |   +0.03 1477 |   +0.11 1438 |   +1.23 1351 |  UT Arlington
1476  Madison Huhn              =  +0.15      106  |   +0.77  888 |   -0.62 2206 |  -11.23 2291 |  UTRGV
1477  Toni Smith                =  +0.14       85  |   +0.77  889 |   -0.62 2208 |   -1.46 1592 |  American
1478  Ava Persichetti           =  +0.14      314  |   +1.06  700 |   -0.91 2458 |   +9.80  738 |  Richmond
1479  Deja Evans                =  +0.14      216  |   +0.15 1374 |   -0.01 1569 |   -5.20 1868 |  Saint Joseph's
1480  Mariah Cross              =  +0.14      178  |   +0.56 1049 |   -0.43 2022 |   +3.59 1170 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Nicole Steiner            =  +0.14      154  |   +0.45 1124 |   -0.32 1907 |   +7.66  874 |  UC Santa Barbara
1482  Claudia Lazaro            =  +0.13      206  |   -0.27 1755 |   +0.40 1134 |   -5.38 1882 |  New Haven
1483  Olivia Ostoni             =  +0.13      164  |   -0.08 1577 |   +0.21 1320 |   -4.70 1835 |  La Salle
1484  Brynn Lusby               =  +0.13       96  |   +0.27 1274 |   -0.14 1718 |   -6.61 1972 |  North Ala.
1485  Cail Jahnke               =  +0.12       84  |   -0.29 1774 |   +0.41 1130 |  +13.87  561 |  Colorado
1486  Makenzie Luehring         =  +0.12      224  |   +0.66  978 |   -0.54 2121 |   -6.75 1990 |  Oakland
1487  Kate Schat                =  +0.12      160  |   +0.60 1021 |   -0.48 2068 |   +3.97 1134 |  Santa Clara
1488  Emilia Coleman            =  +0.11      201  |   -0.48 1969 |   +0.59  961 |   -6.44 1966 |  La Salle
1489  Tierney Kelsey            =  +0.11      247  |   +1.04  712 |   -0.92 2467 |   +0.15 1458 |  Memphis
1490  Carrington Jones          =  +0.11      263  |   +0.32 1230 |   -0.21 1784 |  -14.88 2483 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Lara Alonso               =  +0.11      196  |   +0.00 1505 |   +0.11 1442 |   +0.88 1383 |  Oregon St.
1492  Kayla Cleaveland          =  +0.11      287  |   -0.22 1712 |   +0.33 1206 |   +1.53 1330 |  Ga. Southern
1493  Lizzie Holder             =  +0.11      177  |   +0.02 1490 |   +0.09 1462 |   -5.09 1860 |  Navy
1494  Jamila Ray                =  +0.11       98  |   +0.18 1346 |   -0.08 1646 |   -1.72 1607 |  Western Ky.
1495  Zoli Khalil               =  +0.11      217  |   -0.14 1627 |   +0.25 1278 |   -3.76 1771 |  Towson
1496  Maria Messling            =  +0.11      172  |   +0.37 1191 |   -0.26 1844 |   -3.11 1715 |  Western Ill.
1497  Yana Karamfilova          =  +0.10      147  |   -0.23 1721 |   +0.33 1204 |   -6.73 1985 |  Pacific
1498  Elizabeth Johnson         =  +0.10      136  |   -0.66 2152 |   +0.76  801 |   -8.17 2082 |  CSU Bakersfield
1499  Ritorya Tamilo            =  +0.10      264  |   -0.14 1626 |   +0.24 1295 |   -6.04 1939 |  Hawaii
1500  Ema Rychtecka             =  +0.10      175  |   +0.89  795 |   -0.80 2363 |   -2.06 1635 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Eleecia Carter            =  +0.10      170  |   +0.16 1366 |   -0.06 1633 |   +0.45 1425 |  UAB
1502  Laura Silva               =  +0.09      208  |   -0.77 2236 |   +0.86  721 |   -1.54 1598 |  Winthrop
1503  Emma Lizotte              =  +0.09       90  |   -0.55 2046 |   +0.64  907 |   -1.94 1625 |  Holy Cross
1504  Kenley McCarn             =  +0.09      306  |   +0.40 1158 |   -0.31 1901 |   -8.96 2152 |  Belmont
1505  Olivia Medford            =  +0.09      178  |   -0.80 2272 |   +0.89  696 |   -7.93 2069 |  Tarleton St.
1506  Jasmine Timmerson         =  +0.09      119  |   -0.47 1964 |   +0.56  997 |   +3.97 1135 |  Davidson
1507  Jordan Thomas             =  +0.08      133  |   +0.07 1441 |   +0.02 1536 |  +10.31  711 |  Georgia
1508  Crystal Hardy             =  +0.08      102  |   -0.73 2212 |   +0.81  763 |   -8.38 2102 |  N.C. A&T
1509  Maya Chocano              =  +0.08      131  |   -0.61 2098 |   +0.68  865 |   -1.01 1553 |  Arkansas St.
1510  Gabby Reynolds            =  +0.07      277  |   +0.54 1068 |   -0.46 2054 |   +1.87 1308 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Monajah Ford              =  +0.07      240  |   -0.82 2283 |   +0.89  692 |   -2.18 1640 |  South Carolina St.
1512  Mary Amoateng             =  +0.07      413  |   -0.13 1614 |   +0.20 1337 |   +3.39 1183 |  George Mason
1513  Sumayah Sugapong          =  +0.07      252  |   +0.13 1393 |   -0.05 1624 |   +0.19 1453 |  Arizona
1514  Dorja Zaja                =  +0.07      112  |   -0.28 1762 |   +0.35 1186 |   +8.44  823 |  Wisconsin
1515  Kylee Hunt                =  +0.07      253  |   -1.10 2483 |   +1.17  517 |   -4.29 1803 |  ULM
1516  Da'Brya Clark             =  +0.07      196  |   -0.17 1657 |   +0.24 1292 |   -1.34 1585 |  Charlotte
1517  Sara Lewis                =  +0.07      292  |   +0.43 1141 |   -0.36 1951 |   +1.69 1320 |  George Washington
1518  Sophie Nascimento         =  +0.06      243  |   -0.19 1674 |   +0.25 1280 |   -7.53 2042 |  Sacred Heart
1519  Abby Jegede               =  +0.06      152  |   -0.86 2314 |   +0.92  668 |   -2.33 1653 |  Col. of Charleston
1520  Olivia Rodrigues          =  +0.06      203  |   -0.53 2023 |   +0.59  960 |   -4.93 1851 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Olivia Brown              =  +0.06      227  |   +0.63  998 |   -0.58 2166 |  -11.43 2299 |  Wright St.
1522  Holland Harris            =  +0.06      135  |   -0.44 1939 |   +0.50 1051 |  +10.91  685 |  Clemson
1523  Grace Nelson              =  +0.06      174  |   -0.14 1624 |   +0.19 1342 |   +9.53  761 |  Illinois St.
1524  Maeva GAUFFRENET          =  +0.06      157  |   -0.24 1728 |   +0.30 1237 |   +1.49 1334 |  Idaho St.
1525  Karsen Marshall           =  +0.05      183  |   -0.55 2038 |   +0.60  951 |   +2.67 1238 |  Indiana St.
1526  Brynn Smith               =  +0.05      114  |   -0.28 1765 |   +0.33 1205 |   +9.50  764 |  Portland
1527  Chelsy Singleton          =  +0.05      139  |   -0.35 1835 |   +0.40 1138 |   -6.07 1942 |  A&M-Corpus Christi
1528  Erica King                =  +0.05      212  |   +0.10 1411 |   -0.05 1621 |   +0.80 1389 |  Youngstown St.
1529  Olivia McGhee             =  +0.05      152  |   -0.60 2090 |   +0.65  902 |   +4.57 1089 |  Virginia
1530  Anna Wypych               =  +0.05       92  |   -0.49 1983 |   +0.54 1014 |  +16.82  455 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Kayte-Madison Bjornstad   =  +0.05      212  |   +0.70  933 |   -0.65 2245 |   -9.34 2181 |  Samford
1532  Julianna Almeida          =  +0.05      280  |   +1.74  388 |   -1.69 2891 |   -4.14 1794 |  Navy
1533  Morgan Sieper             =  +0.04      255  |   +0.30 1239 |   -0.26 1845 |   -5.46 1890 |  Tennessee Tech
1534  Carletta Bennett          =  +0.04      315  |   +0.37 1185 |   -0.33 1923 |   -1.18 1573 |  Binghamton
1535  Maya Linton               =  +0.04      110  |   +0.03 1481 |   +0.01 1543 |   -2.77 1688 |  UTSA
1536  Jestiny Dixon             =  +0.04      161  |   -0.92 2354 |   +0.95  642 |  -22.81 2797 |  Southern U.
1537  Savannah Scott            =  +0.04      104  |   +0.25 1289 |   -0.22 1801 |   +5.42 1022 |  Auburn
1538  Mackenzie Chatfield       =  +0.04      327  |   +0.68  956 |   -0.64 2230 |   -5.13 1861 |  Washington St.
1539  Cortney Howell            =  +0.04      132  |   -0.71 2190 |   +0.75  816 |   -3.37 1729 |  Manhattan
1540  Jorynn Ross               =  +0.03      118  |   +0.13 1396 |   -0.09 1664 |  +13.03  593 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Norah Clark               =  +0.03      252  |   -0.58 2072 |   +0.61  936 |  -10.18 2226 |  Wyoming
1542  Taliah Lee                =  +0.03      176  |   +0.60 1018 |   -0.57 2164 |   -9.77 2200 |  Lipscomb
1543  Summah Hanson             =  +0.03      157  |   -0.69 2171 |   +0.72  841 |   +2.37 1266 |  UC Irvine
1544  Jordyn Dyer               =  +0.02      216  |   -0.46 1957 |   +0.49 1064 |   -6.72 1982 |  Pacific
1545  Emani Bennett             =  +0.02      310  |   +1.23  603 |   -1.21 2666 |   -8.22 2086 |  Kansas City
1546  Oralye Kiefer             =  +0.01      212  |   +0.20 1334 |   -0.18 1762 |   -6.08 1943 |  Sacred Heart
1547  Keelie O'Hollaren         =  +0.01      292  |   +0.06 1444 |   -0.05 1613 |   +1.32 1345 |  Air Force
1548  Cha Gardner               =  +0.01      138  |   -0.55 2044 |   +0.56  991 |   -5.62 1906 |  SFA
1549  Madison Ruff              =  +0.01      190  |   -0.47 1959 |   +0.48 1073 |   -2.05 1631 |  Winthrop
1550  Amani Williams            =  +0.01       92  |   -0.03 1543 |   +0.04 1502 |   -6.75 1989 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Julia Wilson              =  +0.01      106  |   +0.79  874 |   -0.78 2344 |   +2.64 1243 |  Gonzaga
1552  Halle Dolliver            =  +0.01      280  |   +0.77  887 |   -0.76 2334 |   -4.74 1842 |  Omaha
1553  Emma Zuccon               =  +0.00      150  |   +0.52 1081 |   -0.52 2104 |   -1.77 1612 |  UAlbany
1554  Mya Moore                 =  +0.00      123  |   -0.67 2155 |   +0.67  877 |   +3.39 1182 |  Xavier
1555  Aliyah Green              =  +0.00      137  |   -0.50 1994 |   +0.50 1052 |  -10.05 2220 |  North Dakota
1556  Francesca Schiro          =  -0.01      362  |   +0.29 1256 |   -0.30 1882 |   +0.20 1449 |  Siena
1557  Anna Habra                =  -0.01      214  |   -0.89 2328 |   +0.88  706 |  -12.59 2371 |  Eastern Mich.
1558  Kylie Diaz                =  -0.02      138  |   -0.16 1645 |   +0.14 1400 |   +2.09 1290 |  UMass Lowell
1559  Jenna Villa               =  -0.02      286  |   +0.48 1103 |   -0.50 2076 |   +0.75 1392 |  Oregon St.
1560  Joy Madison-Key           =  -0.02      207  |   -0.18 1668 |   +0.16 1384 |   +8.07  841 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Carol Silva               =  -0.03      224  |   -0.01 1518 |   -0.02 1582 |   +1.89 1306 |  Bowling Green
1562  Daisia Mitchell           =  -0.03      193  |   -1.17 2537 |   +1.14  536 |   +1.22 1355 |  App State
1563  Zuri Ransom               =  -0.03      178  |   -0.86 2316 |   +0.83  741 |   -2.14 1638 |  Western Mich.
1564  Anika Hyland              =  -0.03      112  |   -0.37 1853 |   +0.34 1202 |   -5.95 1931 |  SFA
1565  Idaysia Mercer            =  -0.03      139  |   -0.17 1658 |   +0.14 1399 |   -3.67 1765 |  Longwood
1566  Destini Craig             =  -0.03      241  |   +1.24  593 |   -1.27 2703 |   +0.49 1421 |  IU Indy
1567  Ave Odegard               =  -0.03      117  |   +0.50 1088 |   -0.54 2124 |   -9.00 2155 |  Saint Mary's (CA)
1568  Teagan Erickson           =  -0.04       96  |   +0.37 1190 |   -0.40 1997 |   -5.84 1925 |  Montana St.
1569  Karolina Padilla          =  -0.04      101  |   -1.00 2420 |   +0.96  636 |  -18.32 2633 |  Denver
1570  KaMyra Barber             =  -0.04      190  |   +0.05 1461 |   -0.08 1655 |   +2.70 1237 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Alanna Benoit             =  -0.04      159  |   -0.42 1925 |   +0.38 1150 |   -5.89 1927 |  Quinnipiac
1572  Janna Vogelaar            =  -0.04      204  |   +0.15 1377 |   -0.19 1770 |   -3.76 1770 |  Col. of Charleston
1573  Beautiful Waheed          =  -0.04      209  |   -0.74 2216 |   +0.70  855 |   +7.96  850 |  Arkansas
1574  Zamyra Goode              =  -0.04       82  |   +0.21 1320 |   -0.26 1838 |   -4.49 1813 |  North Ala.
1575  Eunicia Salgado           =  -0.05      311  |   +0.32 1222 |   -0.37 1961 |   +2.22 1274 |  Boston College
1576  Frances Ulysse            =  -0.05      205  |   +1.24  598 |   -1.28 2710 |   -1.75 1610 |  Delaware
1577  Luna Ueda                 =  -0.05      275  |   -0.56 2051 |   +0.51 1042 |   +0.27 1446 |  Eastern Ky.
1578  Anja Ekstrom              =  -0.05      133  |   +0.75  897 |   -0.81 2376 |   -9.86 2206 |  McNeese
1579  Aicha Bah                 =  -0.05      192  |   -0.20 1690 |   +0.15 1393 |   -5.21 1869 |  Washington St.
1580  Cherish Haywood           =  -0.06      192  |   -0.59 2078 |   +0.53 1023 |   -1.61 1603 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  T'yana Todd               =  -0.06      258  |   +0.74  904 |   -0.80 2371 |   +2.99 1212 |  Grand Canyon
1582  Gianna Angiolet           =  -0.06      198  |   +0.05 1464 |   -0.11 1679 |   -9.72 2197 |  UTRGV
1583  Layla Gold                =  -0.06      194  |   -0.45 1945 |   +0.39 1146 |   -8.82 2138 |  Oakland
1584  Marina Radocaj            =  -0.06       97  |   -0.67 2157 |   +0.61  939 |   -8.69 2125 |  Pacific
1585  Ally Timm                 =  -0.07      340  |   +0.96  756 |   -1.02 2547 |   +6.45  952 |  DePaul
1586  Sophie Lentfer            =  -0.07      199  |   -0.79 2265 |   +0.72  835 |   -0.56 1513 |  UC Davis
1587  Alex Newson               =  -0.07      210  |   +0.37 1176 |   -0.44 2037 |   +6.23  969 |  Rhode Island
1588  Karis Thomas              =  -0.07      212  |   +0.23 1307 |   -0.30 1888 |   -0.53 1509 |  Purdue Fort Wayne
1589  Nevaeh Caffey             =  -0.08      356  |   +0.90  785 |   -0.98 2521 |   +6.62  937 |  Missouri
1590  Lucia Sotelo Miguez       =  -0.08       87  |   -0.65 2137 |   +0.57  983 |   +0.62 1409 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Kirstine Munk             =  -0.09      194  |   -0.51 2001 |   +0.42 1114 |  -12.53 2368 |  Portland St.
1592  Giana Hoddinott           =  -0.09      151  |   -0.53 2025 |   +0.44 1096 |   -1.23 1577 |  Rider
1593  Magda Freire              =  -0.09       82  |   -0.11 1603 |   +0.02 1520 |   +0.68 1403 |  Dartmouth
1594  Jacklynn Hosier           =  -0.09      263  |   +1.26  590 |   -1.35 2741 |   -0.15 1474 |  Vermont
1595  Morgan Borgstadt          =  -0.09      227  |   -1.83 2902 |   +1.73  282 |   -6.12 1945 |  UIW
1596  Madyson Elliott           =  -0.09      125  |   +0.16 1371 |   -0.25 1829 |   -7.00 2007 |  Kennesaw St.
1597  Nyla McFadden             =  -0.10      190  |   -0.05 1554 |   -0.05 1618 |   +7.27  900 |  UCF
1598  Kennedy Hall              =  -0.10       98  |   -0.31 1796 |   +0.21 1330 |   -7.13 2015 |  Hampton
1599  Dany Diaz                 =  -0.10      154  |   -0.84 2304 |   +0.74  823 |   +0.15 1457 |  Siena
1600  Chikae Desdunes           =  -0.11      152  |   -1.11 2493 |   +1.00  612 |  +10.03  724 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Yahmani McKayle           =  -0.12      311  |   -0.19 1679 |   +0.08 1470 |   -2.83 1695 |  Massachusetts
1602  Mylea Monahan             =  -0.12      279  |   -0.96 2390 |   +0.85  733 |   -5.80 1919 |  Drake
1603  Mar'Cyah Willis           =  -0.12       88  |   +0.09 1423 |   -0.21 1788 |  -10.52 2250 |  Sam Houston
1604  Alexis Eberz              =  -0.12      181  |   +0.90  787 |   -1.02 2549 |   -0.45 1500 |  Villanova
1605  Kiaya Davis               =  -0.13      139  |   +0.59 1023 |   -0.72 2297 |   -7.74 2053 |  Campbell
1606  Anna Bassett              =  -0.13      175  |   -0.32 1806 |   +0.19 1344 |   -0.78 1534 |  UC Davis
1607  Brooke Nichelson          =  -0.13      132  |   -0.07 1571 |   -0.06 1627 |   +0.37 1432 |  Eastern Ky.
1608  Desireck Nieves           =  -0.13      241  |   -0.43 1933 |   +0.30 1232 |  -12.62 2372 |  Stetson
1609  Charia Smith              =  -0.13      326  |   +0.82  850 |   -0.95 2482 |   +0.16 1455 |  Bradley
1610  Kya Smith                 =  -0.13      265  |   -0.15 1632 |   +0.01 1539 |   +0.76 1391 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Maayan Cohen              =  -0.13      199  |   +0.15 1373 |   -0.29 1872 |   +5.06 1051 |  Middle Tenn.
1612  Clara Koulibaly           =  -0.14      134  |   -0.22 1716 |   +0.09 1463 |   -3.01 1706 |  Wichita St.
1613  Josie Gilvin              =  -0.14      226  |   -0.20 1688 |   +0.06 1484 |   -0.78 1535 |  Western Ky.
1614  Aliyah Duval              =  -0.14      150  |   +0.30 1249 |   -0.44 2028 |  -16.76 2566 |  Oral Roberts
1615  Mia Mancini               =  -0.14      266  |   -0.19 1682 |   +0.05 1496 |   +6.31  962 |  Bryant
1616  Kaylee Yarbrough          =  -0.14      219  |   -0.36 1851 |   +0.22 1314 |  -10.25 2230 |  Samford
1617  Shelcie LeBlanc           =  -0.14      139  |   -0.17 1654 |   +0.02 1526 |   +0.06 1463 |  Nicholls
1618  Sidney Quinn              =  -0.15       85  |   -0.41 1903 |   +0.26 1269 |   -4.25 1802 |  Navy
1619  Hannah Robbins            =  -0.15      193  |   -0.26 1751 |   +0.12 1431 |   +2.33 1267 |  Weber St.
1620  Yirsy Quéliz              =  -0.15      242  |   -0.77 2237 |   +0.62  924 |   +0.74 1396 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Kat Righeimer             =  -0.15      144  |   +2.23  230 |   -2.38 3041 |   +0.44 1426 |  Northwestern
1622  Kayla Washington          =  -0.15      107  |   +0.83  837 |   -0.98 2520 |   -6.99 2006 |  Longwood
1623  Marya Hudgins             =  -0.15      107  |   -0.39 1880 |   +0.24 1296 |  +13.29  583 |  West Virginia
1624  Hanna Medina Kajevic      =  -0.15      117  |   -1.29 2615 |   +1.14  538 |   +3.25 1195 |  Cleveland St.
1625  Leah West                 =  -0.15       83  |   +0.79  871 |   -0.94 2478 |  -11.03 2275 |  Belmont
1626  Gabby Mundy               =  -0.16      148  |   +0.23 1303 |   -0.39 1980 |   -5.41 1886 |  Wofford
1627  Kamryn Mafua              =  -0.16       82  |   +0.47 1110 |   -0.63 2214 |   +5.87  996 |  Utah
1628  Sarah Taub                =  -0.16       92  |   -0.76 2230 |   +0.60  950 |  -10.12 2222 |  McNeese
1629  Lily Graves               =  -0.16      129  |   -0.85 2308 |   +0.69  857 |  -11.81 2324 |  Southern Ind.
1630  Kobi Barnes               =  -0.16      193  |   +1.07  688 |   -1.23 2678 |   +2.48 1253 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Tiani Ellison             =  -0.16      141  |   -0.11 1604 |   -0.05 1606 |   -5.50 1894 |  Central Ark.
1632  Destiny Lewis             =  -0.16       87  |   -0.95 2381 |   +0.79  773 |  -19.26 2679 |  Grambling
1633  Aliya McIver              =  -0.16      246  |   -0.79 2258 |   +0.63  916 |   -1.11 1568 |  Rider
1634  Miya Giles-Jones          =  -0.17      156  |   -0.02 1529 |   -0.15 1731 |  -10.05 2219 |  Florida A&M
1635  Caia Rose                 =  -0.17      173  |   -0.47 1965 |   +0.30 1231 |   +9.52  763 |  Wisconsin
1636  Quinn Boettinger          =  -0.17      174  |   -0.04 1548 |   -0.13 1705 |   -4.59 1824 |  Navy
1637  Maddie Rice               =  -0.17      209  |   +0.41 1155 |   -0.58 2168 |   +5.29 1034 |  UMass Lowell
1638  Kimora Jenkins            =  -0.17      105  |   +0.14 1380 |   -0.32 1908 |   -2.92 1697 |  Mercer
1639  Hope Counts               =  -0.17      184  |   +0.21 1324 |   -0.38 1974 |  -10.85 2268 |  Lipscomb
1640  Kiarra McElrath           =  -0.17      242  |   -1.57 2795 |   +1.40  399 |   -6.67 1977 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Katlin Kangur             =  -0.17       92  |   +0.34 1207 |   -0.51 2092 |   +5.61 1008 |  Idaho
1642  Shariah Gailes            =  -0.17      190  |   +1.08  679 |   -1.26 2693 |   -5.25 1873 |  Canisius
1643  Camri Hobbs               =  -0.18      145  |   +0.30 1242 |   -0.48 2066 |   +7.35  894 |  Western Caro.
1644  Celena Grant              =  -0.18      173  |   +0.36 1192 |   -0.54 2127 |   -5.39 1883 |  Canisius
1645  Mary Copple               =  -0.18       98  |   -1.24 2580 |   +1.06  577 |   -5.01 1854 |  Canisius
1646  Wilma Tuomi               =  -0.18      226  |   -0.47 1958 |   +0.29 1245 |   -0.93 1546 |  Iona
1647  Princess Moody            =  -0.18      309  |   -1.42 2702 |   +1.24  475 |   -4.76 1843 |  Providence
1648  Nevaeh Scott              =  -0.18      243  |   -0.13 1615 |   -0.05 1619 |   -3.90 1778 |  ULM
1649  Jelena Savic              =  -0.18      205  |   -0.59 2083 |   +0.41 1121 |   +4.57 1088 |  Sacramento St.
1650  Brynna Pukis              =  -0.18      149  |   -1.23 2576 |   +1.05  585 |   +7.03  914 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Karissa Antoine           =  -0.19      191  |   +0.21 1323 |   -0.40 1991 |   -0.54 1512 |  Siena
1652  Alana Rouser              =  -0.19      150  |   +0.04 1467 |   -0.23 1817 |   -3.18 1718 |  Charlotte
1653  Kendal Brueggen           =  -0.19      164  |   -0.22 1707 |   +0.03 1510 |   +2.14 1288 |  Missouri St.
1654  Cate MacDonald            =  -0.19      215  |   +0.37 1189 |   -0.56 2148 |   +1.28 1348 |  Dartmouth
1655  Angelina Nice             =  -0.19      249  |   -0.89 2334 |   +0.70  846 |   -4.01 1783 |  Radford
1656  Peyton Jones              =  -0.19      203  |   +0.08 1424 |   -0.28 1852 |   +9.72  747 |  Utah
1657  Denza Allen               =  -0.19      181  |   -0.30 1784 |   +0.10 1445 |   -6.72 1983 |  Valparaiso
1658  Kiyoko Proctor            =  -0.19      282  |   -0.31 1795 |   +0.11 1434 |   -3.57 1755 |  SIUE
1659  Skylie Barker             =  -0.20       83  |   +0.75  900 |   -0.95 2481 |   -3.43 1741 |  Idaho St.
1660  Amber Scalia              =  -0.20      187  |   -0.70 2180 |   +0.50 1045 |   +9.79  742 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Sienna Papanastasiou-Thom =  -0.20      239  |   +1.23  599 |   -1.43 2782 |   -0.69 1526 |  Vermont
1662  Aoibhe Gormley            =  -0.20      146  |   +0.16 1369 |   -0.36 1954 |   -4.20 1798 |  Boston U.
1663  Kyraha Parnell            =  -0.20      124  |   +0.07 1433 |   -0.28 1853 |   +7.07  909 |  Furman
1664  Emma Zuniga               =  -0.21      232  |   +0.87  809 |   -1.08 2587 |  -11.90 2330 |  Portland St.
1665  Grace O'Sullivan          =  -0.21      276  |   +0.67  966 |   -0.88 2430 |   +2.45 1258 |  Princeton
1666  Fatima Ibrahim            =  -0.21      136  |   +0.29 1259 |   -0.50 2083 |   +4.79 1076 |  Dayton
1667  Feryal Defne Atli         =  -0.21      175  |   +0.69  941 |   -0.91 2451 |   -0.40 1497 |  App State
1668  Myriam Traore             =  -0.21      238  |   -0.51 2007 |   +0.30 1240 |   -0.23 1481 |  Robert Morris
1669  Inés Sotelo Míguez        =  -0.22      352  |   -0.30 1787 |   +0.08 1466 |   -5.09 1859 |  Stanford
1670  Maria Serrano             =  -0.22      125  |   -0.71 2193 |   +0.49 1055 |  -15.71 2519 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Georgi Buzzetti           =  -0.22      101  |   -0.03 1541 |   -0.19 1769 |   -4.00 1781 |  North Florida
1672  Mary Carden               =  -0.22       90  |   -0.24 1732 |   +0.03 1516 |   -0.54 1510 |  Cincinnati
1673  Isabel Joao               =  -0.22      234  |   -0.57 2071 |   +0.35 1183 |   +1.88 1307 |  UTEP
1674  Rita Nazario              =  -0.22      196  |   +0.04 1476 |   -0.26 1842 |   -5.08 1858 |  CSUN
1675  Klarissa Goode            =  -0.22      135  |   +0.75  901 |   -0.97 2506 |   -3.35 1728 |  Binghamton
1676  Morgan Matthews           =  -0.23      228  |   -0.18 1669 |   -0.05 1614 |   +0.53 1419 |  Northeastern
1677  Caitlin Frost             =  -0.23      191  |   -0.10 1594 |   -0.13 1710 |   +1.87 1309 |  Stony Brook
1678  Jahzara Green             =  -0.23       85  |   -0.84 2302 |   +0.61  937 |   -8.23 2087 |  Saint Joseph's
1679  Jaidyn Elam               =  -0.24       82  |   -0.81 2273 |   +0.57  981 |   -2.92 1699 |  Arkansas St.
1680  Hillary Dawson            =  -0.24      141  |   -0.09 1583 |   -0.15 1730 |   +7.91  854 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Valencia Fontenelle-Posso =  -0.24      242  |   +0.06 1443 |   -0.30 1891 |  -14.09 2435 |  McNeese
1682  Maya Woodson              =  -0.24      159  |   -0.74 2219 |   +0.50 1047 |   -7.61 2045 |  Hampton
1683  Talasia Thomas            =  -0.24      143  |   +0.05 1460 |   -0.29 1877 |   -8.47 2111 |  Kansas City
1684  Angel Jones               =  -0.24      246  |   -1.51 2754 |   +1.26  462 |   -3.39 1736 |  Hofstra
1685  Mya Wardle                =  -0.24      382  |   -1.10 2486 |   +0.86  722 |   -1.27 1581 |  Bradley
1686  Taylor Smith              =  -0.25      286  |   +0.64  997 |   -0.89 2441 |   -0.18 1476 |  Gonzaga
1687  Tessa Towers              =  -0.25      231  |   +0.45 1123 |   -0.70 2281 |   -8.39 2104 |  Ball St.
1688  Jing Xuan Zheng           =  -0.25      284  |   -0.57 2063 |   +0.31 1221 |  -11.82 2325 |  Tennessee St.
1689  Jayla McClinton           =  -0.25      152  |   +0.66  970 |   -0.92 2461 |   -4.72 1838 |  SIUE
1690  Cristina Osazuwa          =  -0.26      162  |   -0.17 1655 |   -0.09 1659 |   +8.45  822 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Joi Johnson               =  -0.26       94  |   +0.03 1479 |   -0.29 1876 |  -11.31 2297 |  Jackson St.
1692  Peyton White              =  -0.26       99  |   -0.71 2196 |   +0.45 1089 |   -5.51 1896 |  Towson
1693  Maya Thompson             =  -0.26      132  |   +1.79  359 |   -2.05 2984 |   -6.28 1955 |  New Mexico
1694  Caroline Lyles            =  -0.27      185  |   -0.86 2315 |   +0.59  958 |   -9.78 2202 |  Tarleton St.
1695  Kenleigh Woods            =  -0.27      276  |   -0.68 2164 |   +0.42 1119 |   -0.73 1532 |  Eastern Ky.
1696  Emerie Bohanon            =  -0.27       96  |   -0.01 1523 |   -0.26 1836 |   -2.26 1648 |  Central Ark.
1697  Carla Ramirez             =  -0.27      308  |   -0.83 2293 |   +0.56  989 |   -6.75 1988 |  New Haven
1698  Gabby Wilke               =  -0.27      157  |   -0.56 2049 |   +0.29 1246 |   -7.33 2032 |  Loyola Chicago
1699  Celaine Ricco             =  -0.27      115  |   -0.80 2268 |   +0.52 1032 |  +11.13  673 |  Syracuse
1700  Seleh Harmon              =  -0.27      217  |   +0.48 1106 |   -0.75 2326 |   +0.58 1413 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Reagan Sipla              =  -0.27      245  |   -0.18 1664 |   -0.10 1669 |   -1.32 1583 |  IU Indy
1702  Makayla Jackson           =  -0.27      315  |   -0.65 2132 |   +0.38 1161 |   -4.14 1795 |  Detroit Mercy
1703  Liv Yergensen             =  -0.27      127  |   -1.24 2591 |   +0.97  631 |   -6.91 1999 |  Pacific
1704  Hayden Hearst             =  -0.28       99  |   +0.51 1083 |   -0.79 2353 |  +13.61  572 |  Texas St.
1705  Mya Skoff                 =  -0.28      303  |   +0.46 1121 |   -0.73 2306 |   -3.58 1756 |  Omaha
1706  NaTallia Urlacher         =  -0.28      207  |   -0.85 2310 |   +0.58  977 |   -9.34 2179 |  Saint Mary's (CA)
1707  Samantha Serrano          =  -0.28      145  |   -0.67 2156 |   +0.39 1144 |   -7.82 2060 |  East Texas A&M
1708  Chloe Mann                =  -0.28      248  |   -0.42 1920 |   +0.14 1398 |   +1.07 1369 |  Grand Canyon
1709  Yaiza Paredes Diaz        =  -0.28      129  |   -0.31 1794 |   +0.02 1517 |   +4.94 1059 |  Southern Ill.
1710  Alaina Dadzie             =  -0.29      105  |   +0.99  737 |   -1.28 2706 |   -0.36 1493 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Tina Njike                =  -0.29      262  |   -0.46 1954 |   +0.17 1359 |   +2.37 1264 |  Penn
1712  Chloe Vasquez             =  -0.29      313  |   -0.39 1882 |   +0.10 1446 |   -1.72 1608 |  Iona
1713  JaKayla Thompson          =  -0.30      173  |   -1.47 2736 |   +1.17  513 |   -6.01 1934 |  Liberty
1714  Shakirah Edwards          =  -0.30      221  |   -0.75 2222 |   +0.45 1088 |   -7.88 2065 |  Troy
1715  Sydney-James Desroches    =  -0.30      215  |   -0.91 2349 |   +0.61  931 |   -0.20 1478 |  ETSU
1716  Makayla Presser-Palmer    =  -0.30      210  |   -0.28 1767 |   -0.02 1577 |   -3.38 1733 |  Arizona
1717  Eva Wilkerson             =  -0.30      202  |   -1.29 2620 |   +0.99  618 |   -4.55 1821 |  Towson
1718  Jade Rucker               =  -0.30      121  |   -1.36 2661 |   +1.05  582 |   +5.03 1054 |  Austin Peay
1719  Paris Lauro               =  -0.30      115  |   +0.41 1154 |   -0.72 2294 |   +1.05 1370 |  Weber St.
1720  Isobel Bunyan             =  -0.31      100  |   -0.84 2303 |   +0.54 1015 |   -5.92 1929 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Quinn Eubank              =  -0.31      288  |   -0.27 1754 |   -0.04 1599 |   -9.54 2187 |  Belmont
1722  Paige Engels              =  -0.32      155  |   -0.20 1687 |   -0.12 1693 |   -6.23 1952 |  Cornell
1723  Trinity Massenberg        =  -0.32      190  |   +0.00 1506 |   -0.32 1919 |   +0.05 1465 |  George Mason
1724  Blayke Brackens           =  -0.32      114  |   -0.49 1981 |   +0.17 1372 |   -7.03 2009 |  East Texas A&M
1725  Cece McNair               =  -0.32      158  |   -0.05 1555 |   -0.27 1850 |   -4.02 1784 |  Milwaukee
1726  Johlana Tatum             =  -0.33      143  |   -0.94 2374 |   +0.61  932 |  -13.16 2399 |  Grambling
1727  Rosa Smith                =  -0.33      176  |   -0.84 2299 |   +0.50 1046 |   +0.68 1401 |  UC San Diego
1728  Jalyn Brown               =  -0.34      222  |   +0.87  810 |   -1.21 2665 |   -1.73 1609 |  UT Arlington
1729  Katelyn Field             =  -0.34       90  |   +0.23 1309 |   -0.56 2152 |   +2.20 1277 |  Oregon St.
1730  Paula Pique               =  -0.34      303  |   -0.05 1556 |   -0.28 1870 |   +1.48 1336 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Makayla Johnson           =  -0.34      248  |   -1.22 2567 |   +0.88  707 |   +1.29 1346 |  George Mason
1732  Maddie Heiss              =  -0.34      279  |   +0.19 1343 |   -0.53 2114 |   -7.29 2028 |  Wofford
1733  Brenna Burk               =  -0.34      229  |   -0.41 1908 |   +0.07 1475 |  -10.19 2228 |  Little Rock
1734  Sydney Mobley             =  -0.34      150  |   -0.12 1606 |   -0.23 1811 |  +13.23  585 |  Ohio St.
1735  Khloe Lemon               =  -0.35      193  |   -0.50 1995 |   +0.15 1387 |   +4.93 1060 |  High Point
1736  Olivia Fleming            =  -0.35      271  |   -0.60 2085 |   +0.25 1276 |   -5.71 1915 |  Lehigh
1737  Alexandra Eldredge        =  -0.35      147  |   -1.64 2828 |   +1.29  449 |   +0.37 1431 |  Dartmouth
1738  Carolina Williams         =  -0.35      248  |   -0.49 1988 |   +0.14 1396 |   +4.04 1129 |  New Hampshire
1739  Emilie Brzoňová           =  -0.35      114  |   -0.03 1542 |   -0.32 1913 |   -3.07 1711 |  Virginia
1740  Stacy Chovino             =  -0.35      235  |   -0.44 1937 |   +0.09 1464 |   +4.10 1123 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Claudia Fiel              =  -0.35      231  |   -0.88 2323 |   +0.52 1031 |   +0.79 1390 |  Iona
1742  Shyla Montgomery          =  -0.35      300  |   -0.93 2365 |   +0.57  979 |   +1.77 1315 |  UAlbany
1743  Elizabeth Archer          =  -0.36      134  |   +0.48 1099 |   -0.84 2396 |   -5.52 1897 |  American
1744  Destinee Salgado          =  -0.36      119  |   +0.29 1263 |   -0.65 2237 |   -3.40 1737 |  Charlotte
1745  Rezia Castillo            =  -0.36      232  |   -0.29 1779 |   -0.07 1634 |   -4.52 1817 |  East Texas A&M
1746  Sanai Tyler               =  -0.36      100  |   -0.33 1815 |   -0.03 1590 |   +0.80 1388 |  Monmouth
1747  Mary Gibbons              =  -0.36      243  |   -0.61 2106 |   +0.25 1282 |   -5.86 1926 |  Navy
1748  Jamiria Jones             =  -0.36      205  |   -0.90 2339 |   +0.54 1016 |   +0.48 1423 |  Ga. Southern
1749  Sofia Vitucci             =  -0.36      252  |   +1.05  703 |   -1.42 2777 |   -4.54 1820 |  Canisius
1750  Ava Locklear              =  -0.37      270  |   -1.03 2434 |   +0.66  893 |   +3.04 1208 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  AISSATOU.KEITA            =  -0.37       87  |   -0.68 2161 |   +0.31 1225 |   +2.63 1244 |  New Mexico St.
1752  Charlotte Tuhy            =  -0.37      117  |   +0.10 1413 |   -0.47 2057 |   -5.66 1911 |  Stanford
1753  Olivia Shaughnessy        =  -0.37      143  |   -1.71 2852 |   +1.33  436 |   -0.58 1516 |  Loyola Maryland
1754  Grace Carstensen          =  -0.37      122  |   -1.24 2581 |   +0.86  719 |   -8.04 2076 |  Fla. Atlantic
1755  Mikayla Johnson           =  -0.38      127  |   +0.16 1363 |   -0.54 2129 |   +9.16  788 |  UCF
1756  Milagros Morell           =  -0.38      176  |   +0.33 1217 |   -0.71 2284 |   -7.07 2012 |  Oakland
1757  Tyana Walker              =  -0.38      233  |   -0.16 1650 |   -0.22 1805 |   +1.29 1347 |  Elon
1758  Drew Jordon               =  -0.38      144  |   -1.41 2693 |   +1.02  602 |   -7.19 2019 |  New Mexico
1759  Emily Bratton             =  -0.39      189  |   +0.25 1292 |   -0.64 2219 |   -2.41 1662 |  Marshall
1760  Olivia Kulyk              =  -0.39      191  |   -1.33 2642 |   +0.94  653 |   -2.39 1658 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Ava Gugliuzza             =  -0.39      274  |   +0.45 1125 |   -0.84 2393 |   -3.55 1752 |  SIUE
1762  Jadeah Marshall           =  -0.39      113  |   -0.34 1826 |   -0.05 1612 |   -5.91 1928 |  Buffalo
1763  Chloe Escanillas          =  -0.39      170  |   +0.42 1151 |   -0.81 2375 |   -5.19 1865 |  Marist
1764  Madison Ayers             =  -0.39      230  |   +0.57 1038 |   -0.96 2497 |  -14.49 2464 |  Southeast Mo. St.
1765  Bailey Timmons            =  -0.39      210  |   -1.13 2515 |   +0.74  817 |   -1.44 1589 |  Louisiana
1766  Keyarah Rainey            =  -0.39       88  |   +0.62 1007 |   -1.01 2541 |   -3.68 1766 |  Towson
1767  Aidan Langley             =  -0.39      201  |   -0.28 1759 |   -0.12 1689 |   -1.49 1594 |  Loyola Maryland
1768  Elizabeth Abiara          =  -0.39      172  |   +0.43 1144 |   -0.82 2382 |   +3.35 1186 |  Sacramento St.
1769  Clearia Peterson          =  -0.40      112  |   -0.93 2367 |   +0.53 1020 |   +2.15 1285 |  Austin Peay
1770  Logan Luebbers Palmer     =  -0.40      167  |   -0.04 1545 |   -0.36 1950 |   -5.07 1857 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Carsyn Swaney             =  -0.40      169  |   -0.38 1868 |   -0.02 1586 |   -3.45 1744 |  Middle Tenn.
1772  Aurelie Vanderstraeten    =  -0.40      151  |   -0.65 2135 |   +0.25 1277 |   -2.25 1646 |  Bowling Green
1773  Fernanda Ovalle           =  -0.40      235  |   -0.09 1582 |   -0.31 1902 |  -14.11 2436 |  Eastern Mich.
1774  Janyah Bohanon            =  -0.40      285  |   +0.47 1109 |   -0.87 2428 |  -16.23 2544 |  Eastern Ill.
1775  Bolanle Yussuf            =  -0.40      108  |   -0.71 2197 |   +0.31 1222 |  +11.17  670 |  BYU
1776  Alma Rashelbach           =  -0.41      122  |   -1.45 2725 |   +1.04  589 |  -19.68 2695 |  Northern Ky.
1777  Tamar Bargal              =  -0.41       87  |   -0.12 1611 |   -0.28 1868 |   -7.79 2057 |  San Jose St.
1778  Karis Finley              =  -0.41      159  |   -0.75 2226 |   +0.35 1190 |   -5.52 1898 |  Drake
1779  Dionne Madjo              =  -0.41      160  |   -0.32 1810 |   -0.08 1653 |   +0.21 1447 |  San Diego St.
1780  Ella Mahaffey             =  -0.41      198  |   +0.09 1417 |   -0.50 2081 |   -5.51 1895 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Caylee Simpson            =  -0.41      139  |   -1.07 2462 |   +0.66  896 |  -13.53 2417 |  Alabama St.
1782  Bailey Barnhard           =  -0.41      268  |   -0.11 1602 |   -0.30 1885 |   -1.24 1578 |  San Diego St.
1783  Emma Najjuma              =  -0.41      133  |   -0.35 1839 |   -0.06 1628 |   +1.15 1361 |  Santa Clara
1784  Emma Deste                =  -0.41      106  |   -0.65 2134 |   +0.24 1301 |  -16.84 2569 |  North Ala.
1785  Asa Wolfram               =  -0.42      147  |   -0.31 1798 |   -0.11 1680 |   +1.49 1335 |  Idaho St.
1786  Peyton Hoblock            =  -0.42      117  |   -0.86 2312 |   +0.44 1099 |   +0.62 1408 |  Dartmouth
1787  Jaeda Wilson              =  -0.42      192  |   -0.15 1631 |   -0.28 1855 |   -1.19 1574 |  George Washington
1788  Aisha Dabo                =  -0.42      133  |   -0.52 2017 |   +0.10 1450 |   -1.45 1591 |  Drexel
1789  Audrey Bhesania           =  -0.43      128  |   -0.53 2018 |   +0.10 1453 |  -10.40 2239 |  Saint Mary's (CA)
1790  Tatum Brown               =  -0.43      174  |   +0.22 1313 |   -0.65 2241 |   -3.45 1743 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Tegan Young               =  -0.43      122  |   -0.15 1639 |   -0.28 1864 |   -3.64 1762 |  UC Davis
1792  Sam Wills                 =  -0.43      110  |   -0.02 1535 |   -0.41 2003 |   -4.69 1832 |  Harvard
1793  Briana Rivera             =  -0.43      261  |   -0.60 2093 |   +0.17 1367 |  -10.37 2237 |  Samford
1794  D'Asia Thomas-Harris      =  -0.43      221  |   -0.25 1737 |   -0.19 1768 |   +8.79  806 |  Arkansas
1795  Amiyah Buchanan           =  -0.43      160  |   +0.22 1315 |   -0.65 2244 |  -14.31 2449 |  Southern Ind.
1796  Finley van Bree           =  -0.44      115  |   -0.28 1770 |   -0.15 1734 |   +4.62 1087 |  Western Caro.
1797  Nina Horvath              =  -0.44      109  |   -0.82 2285 |   +0.39 1147 |   -4.71 1837 |  East Texas A&M
1798  Jada Kennedy              =  -0.44      116  |   +0.96  754 |   -1.40 2768 |   +6.18  973 |  Portland
1799  Maren Schmotzer           =  -0.44      159  |   -0.83 2294 |   +0.39 1143 |  -11.62 2310 |  UNI
1800  Lina Falk                 =  -0.45      236  |   -1.14 2517 |   +0.69  859 |   +0.11 1462 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Kodee Williams-Sefo       =  -0.45      148  |   -0.56 2056 |   +0.11 1437 |   +2.12 1289 |  Xavier
1802  Denver Carlton            =  -0.45      174  |   -0.24 1726 |   -0.21 1790 |   +1.25 1349 |  William & Mary
1803  Alayna Kraus              =  -0.45      167  |   -0.37 1864 |   -0.08 1642 |   -1.41 1587 |  San Diego St.
1804  Charish Thompson          =  -0.45      190  |   -0.51 2010 |   +0.06 1481 |   -3.41 1738 |  Charlotte
1805  Audreonia Benson          =  -0.45      158  |   -1.22 2564 |   +0.76  798 |   -3.37 1731 |  Arkansas St.
1806  Chanel Ndi                =  -0.46       97  |   -0.10 1593 |   -0.36 1952 |   -8.40 2105 |  Col. of Charleston
1807  Sarah Miller              =  -0.46      147  |   -0.96 2386 |   +0.50 1048 |   -1.11 1569 |  UC Irvine
1808  Aniya Palmer              =  -0.46      127  |   -1.45 2724 |   +0.99  622 |   -9.46 2182 |  Alabama A&M
1809  Antil Snoddy              =  -0.46      109  |   -0.51 2005 |   +0.05 1498 |   +2.74 1232 |  Missouri St.
1810  Lexi Carlsen              =  -0.47      192  |   +0.68  954 |   -1.15 2633 |   -8.24 2088 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Ofek Talker               =  -0.47      128  |   +0.18 1352 |   -0.65 2238 |   +5.65 1006 |  DePaul
1812  Liz Freihofer             =  -0.47      316  |   -0.69 2168 |   +0.22 1317 |   -0.66 1523 |  Eastern Ky.
1813  Abigail Holtman           =  -0.47      244  |   -0.57 2065 |   +0.10 1451 |   +1.18 1359 |  Mercer
1814  Madilyn Dogs              =  -0.47      210  |   -1.25 2595 |   +0.78  781 |   +1.57 1326 |  NJIT
1815  Maria Mejia               =  -0.47      101  |   -0.46 1953 |   -0.02 1575 |  -12.97 2388 |  UC Riverside
1816  Jaida Mcdonald            =  -0.47      137  |   -1.08 2470 |   +0.61  941 |   -8.28 2092 |  Old Dominion
1817  Emerald Parker            =  -0.47      222  |   -0.59 2076 |   +0.11 1439 |  +10.09  719 |  Texas A&M
1818  Sophia Loden              =  -0.48      193  |   +0.16 1365 |   -0.64 2222 |  -15.32 2507 |  Southern Ind.
1819  Madison Carlton           =  -0.48      176  |   +0.14 1383 |   -0.62 2203 |  +10.04  722 |  Houston
1820  Zaniah Zellous            =  -0.48       86  |   -0.39 1884 |   -0.09 1657 |   -8.84 2142 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Anya George               =  -0.48      212  |   -1.08 2471 |   +0.60  955 |  -18.91 2667 |  Coppin St.
1822  Allie Roden               =  -0.49       87  |   +0.05 1455 |   -0.54 2126 |   +5.41 1023 |  Colorado St.
1823  Jada Graves               =  -0.49      141  |   -1.27 2606 |   +0.79  779 |  -11.46 2302 |  Lamar University
1824  Ella Wickstrom            =  -0.49      198  |   -0.07 1570 |   -0.42 2012 |   -6.26 1954 |  Buffalo
1825  Helena Danielewicz        =  -0.49      181  |   -0.02 1527 |   -0.47 2064 |   +4.49 1093 |  Wake Forest
1826  Emory Klatt               =  -0.49      202  |   +0.67  962 |   -1.16 2639 |  -11.82 2326 |  Kent St.
1827  Hannah Coons              =  -0.49      148  |   +0.67  960 |   -1.16 2640 |  -17.54 2596 |  Oral Roberts
1828  Zahra King                =  -0.49      247  |   -0.51 2011 |   +0.02 1528 |   +3.73 1156 |  SMU
1829  Gracie Gallegos           =  -0.49      243  |   -0.49 1977 |   -0.01 1565 |   +0.31 1442 |  UC Irvine
1830  Linda Amaning             =  -0.49      144  |   -0.52 2012 |   +0.02 1527 |   -6.12 1946 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Precious Omoshola         =  -0.50      159  |   -0.48 1973 |   -0.02 1585 |   -1.26 1580 |  Fordham
1832  Jada Leonard              =  -0.50      142  |   -0.42 1917 |   -0.09 1656 |   -1.15 1571 |  Youngstown St.
1833  Casey Vyverman            =  -0.51      172  |   -1.00 2418 |   +0.49 1057 |   -3.11 1716 |  Western Mich.
1834  JoJo Nworie               =  -0.51      164  |   -0.28 1769 |   -0.22 1809 |  -11.64 2314 |  Pacific
1835  Jacei Denley              =  -0.51      226  |   -0.64 2121 |   +0.13 1410 |   -7.89 2066 |  Lamar University
1836  Nalyce Dudley             =  -0.51      253  |   -1.21 2560 |   +0.70  848 |   -9.05 2158 |  Sacred Heart
1837  Ava Markowski             =  -0.51      215  |   -0.37 1854 |   -0.14 1725 |   -5.94 1930 |  Omaha
1838  Paula Lopez               =  -0.51      354  |   -0.06 1557 |   -0.46 2050 |   -3.32 1726 |  Detroit Mercy
1839  Millie Perry              =  -0.52      121  |   +0.07 1435 |   -0.59 2174 |   -2.73 1685 |  Rider
1840  Constanza Aravena         =  -0.52      145  |   -0.52 2014 |   -0.00 1558 |   -7.31 2031 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Sophia LeGoullon          =  -0.53       83  |   -0.65 2141 |   +0.13 1415 |   -2.41 1663 |  William & Mary
1842  Kirsten Lewis-Williams    =  -0.53      272  |   -0.38 1865 |   -0.15 1732 |   -1.01 1552 |  Eastern Ky.
1843  Esther Kursite            =  -0.53      171  |   -0.66 2144 |   +0.13 1411 |   -8.66 2124 |  South Alabama
1844  Olivia Moore              =  -0.53      171  |   +0.35 1201 |   -0.87 2426 |  -16.89 2572 |  Northern Ariz.
1845  Alex Pirog                =  -0.53      130  |   -0.60 2091 |   +0.07 1473 |   -8.25 2089 |  Northern Colo.
1846  Elise Horne               =  -0.53       97  |   +0.07 1432 |   -0.60 2188 |  -14.00 2430 |  UTRGV
1847  Kendall Barnes            =  -0.53      110  |   -0.48 1971 |   -0.05 1622 |   -5.50 1893 |  Milwaukee
1848  Dagny Slomack             =  -0.53      167  |   +0.01 1497 |   -0.54 2130 |   +6.82  924 |  UMBC
1849  Jarahle Daniels           =  -0.53      188  |   -0.90 2343 |   +0.37 1163 |   -1.15 1570 |  Bethune-Cookman
1850  Neso Anisiobi             =  -0.53      186  |   +0.06 1447 |   -0.59 2182 |  -11.22 2289 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Kylie Marshall            =  -0.54      158  |   -1.12 2502 |   +0.58  974 |   +7.14  906 |  Southern Miss.
1852  Elizabeth Lavoie          =  -0.54      117  |   -0.39 1887 |   -0.14 1722 |   -0.33 1491 |  New Hampshire
1853  Vanessa Sepulveda         =  -0.54      149  |   -0.67 2159 |   +0.13 1407 |   -6.98 2004 |  Old Dominion
1854  Vivian Onugha             =  -0.54      175  |   -0.66 2148 |   +0.12 1425 |   -7.12 2014 |  Fla. Atlantic
1855  Dora Kastl                =  -0.54      157  |   -0.20 1691 |   -0.34 1932 |   -2.63 1680 |  Yale
1856  Brooklyn Hall             =  -0.55      215  |   -0.22 1715 |   -0.32 1916 |   -2.24 1645 |  Marquette
1857  Giselle Grant             =  -0.55      153  |   -1.41 2692 |   +0.86  720 |   -4.17 1796 |  Iona
1858  Sophi Hutchison           =  -0.55      104  |   -1.09 2478 |   +0.54 1012 |   -7.90 2068 |  La Salle
1859  Justine Mouyokolo         =  -0.55      102  |   +0.20 1328 |   -0.75 2330 |   +3.26 1192 |  New Mexico St.
1860  Erin Sellers              =  -0.55      145  |   -0.18 1662 |   -0.38 1969 |   -4.82 1847 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Tatiana Collazo           =  -0.55      132  |   -1.26 2599 |   +0.70  847 |   -2.05 1632 |  UTEP
1862  Hannah Griffin            =  -0.56      280  |   +0.81  855 |   -1.36 2751 |   -6.72 1984 |  Holy Cross
1863  Addison Godby             =  -0.56      191  |   -1.36 2664 |   +0.81  767 |  -13.13 2397 |  Stetson
1864  Isabella Miljkovic        =  -0.56       82  |   -0.49 1989 |   -0.07 1636 |   -5.31 1876 |  Western Mich.
1865  Lianna Baxter             =  -0.56      164  |   -1.00 2412 |   +0.43 1103 |   -4.03 1786 |  Oakland
1866  Izzy Pugh                 =  -0.57      208  |   +0.32 1231 |   -0.88 2435 |   -4.64 1827 |  Milwaukee
1867  KK Brodie                 =  -0.57      206  |   -0.84 2301 |   +0.28 1254 |  -11.46 2303 |  Belmont
1868  Laila Abdurraqib          =  -0.57      190  |   +0.47 1114 |   -1.03 2556 |   -7.67 2050 |  New Mexico
1869  Britiya Curtis            =  -0.57      295  |   -0.57 2067 |   +0.00 1550 |   -2.77 1689 |  Nicholls
1870  Kate Holmquist            =  -0.57       86  |   -0.78 2245 |   +0.21 1334 |   -8.47 2113 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Meghan Murray             =  -0.57      214  |   +0.84  831 |   -1.41 2773 |   +0.40 1429 |  Robert Morris
1872  Deborah Orianegbena       =  -0.57      258  |   +0.61 1015 |   -1.18 2645 |   -9.08 2160 |  South Alabama
1873  Ma'Riya Vincent           =  -0.57      250  |   -0.49 1993 |   -0.08 1650 |   -5.61 1905 |  Wichita St.
1874  Elyse MacDonough          =  -0.58      241  |   -0.91 2353 |   +0.34 1197 |   +0.59 1412 |  St. Bonaventure
1875  Keandra Koorits           =  -0.58      157  |   -0.01 1513 |   -0.57 2159 |   -0.79 1537 |  Pepperdine
1876  Caitlyn Jones             =  -0.58      433  |   +0.60 1019 |   -1.18 2644 |   +6.63  936 |  UCF
1877  Elyse Mitchell            =  -0.58      151  |   -0.93 2371 |   +0.36 1174 |  -12.00 2335 |  CSU Bakersfield
1878  Da’Nae Jefferson          =  -0.58       93  |   -0.45 1949 |   -0.12 1699 |   -9.09 2162 |  Northern Colo.
1879  Elle Blatchford           =  -0.58      187  |   +0.30 1247 |   -0.87 2427 |   -3.96 1780 |  North Florida
1880  Teriyah McFadden          =  -0.58      248  |   -1.73 2861 |   +1.15  531 |  -13.66 2421 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Alena Fusetti             =  -0.58      177  |   -0.32 1803 |   -0.26 1840 |   -6.22 1951 |  Mercyhurst
1882  Gabby Scott               =  -0.58      101  |   +0.77  881 |   -1.35 2742 |   +1.10 1367 |  UMBC
1883  Lilli Barnes              =  -0.58      262  |   +0.50 1090 |   -1.08 2588 |   -9.62 2192 |  Ball St.
1884  Helen Holley              =  -0.59      146  |   -0.06 1562 |   -0.52 2107 |  -13.35 2406 |  Ball St.
1885  Kyaija Stewart            =  -0.59      113  |   -0.54 2029 |   -0.05 1608 |  -14.29 2447 |  Presbyterian
1886  Colleen Phiri             =  -0.59      253  |   -0.76 2227 |   +0.17 1368 |   -6.45 1967 |  Holy Cross
1887  Erin Rodgers              =  -0.59      178  |   -0.57 2069 |   -0.02 1573 |   -6.40 1962 |  Fla. Atlantic
1888  Felicia Jacobs            =  -0.59      163  |   -1.54 2778 |   +0.95  644 |   -5.05 1855 |  Hofstra
1889  Kennedy Lee               =  -0.59      172  |   -1.02 2433 |   +0.43 1104 |   -2.52 1669 |  San Diego St.
1890  Sophia Rampulla           =  -0.59       97  |   +0.19 1335 |   -0.79 2352 |   -5.84 1923 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Promise Njoku             =  -0.60      103  |   -1.79 2885 |   +1.20  499 |   +2.72 1233 |  UNCW
1892  Aaryn Battle              =  -0.60      214  |   -1.44 2716 |   +0.84  737 |   -9.08 2161 |  Hampton
1893  Mia Hammonds              =  -0.60      208  |   -0.59 2081 |   -0.01 1563 |   -4.01 1782 |  UTSA
1894  Dylan Philip              =  -0.60      111  |   -0.75 2221 |   +0.15 1388 |  -10.16 2225 |  Montana St.
1895  Trinity Jones             =  -0.60      124  |   +0.35 1197 |   -0.96 2492 |   +0.13 1461 |  Cornell
1896  Cora Olsen                =  -0.60      158  |   -1.16 2534 |   +0.56  996 |   -5.43 1888 |  Omaha
1897  Leah Crosby               =  -0.60      301  |   -0.80 2270 |   +0.20 1341 |  -11.68 2315 |  FDU
1898  Osadebamwen Igbinedion Om =  -0.60      182  |   -0.83 2297 |   +0.23 1306 |   -9.54 2188 |  Valparaiso
1899  Sophie Sene               =  -0.61      103  |   -0.97 2393 |   +0.36 1173 |   +5.21 1041 |  Colorado St.
1900  Jessie Joaquim            =  -0.61      251  |   -1.09 2481 |   +0.49 1065 |   -9.62 2191 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Noa Lopez Tallon          =  -0.61      201  |   -0.36 1848 |   -0.25 1833 |   -2.49 1668 |  UAlbany
1902  Anja Djukic               =  -0.61      181  |   -0.65 2139 |   +0.04 1504 |   -4.50 1815 |  Coastal Carolina
1903  Alanna Tatum              =  -0.61      115  |   -1.42 2701 |   +0.81  769 |   -4.37 1807 |  ETSU
1904  Jaety Mandaquit           =  -0.61      121  |   -0.69 2173 |   +0.08 1468 |   +0.66 1406 |  Sacramento St.
1905  Cheyanne Kemp             =  -0.62      139  |   -0.34 1823 |   -0.28 1857 |   -5.16 1862 |  Central Ark.
1906  Noelle Anthon             =  -0.62       82  |   -0.63 2113 |   +0.01 1544 |   +0.43 1427 |  Marquette
1907  Malaya Jones              =  -0.62      289  |   -1.11 2495 |   +0.49 1061 |   -2.16 1639 |  Louisiana
1908  Jenna Twedt               =  -0.62      164  |   +0.43 1140 |   -1.05 2567 |  -16.57 2561 |  UNI
1909  Tyler Edwards             =  -0.62      172  |   -0.33 1820 |   -0.29 1871 |   -2.44 1665 |  Loyola Maryland
1910  Janie Bachmann            =  -0.62      246  |   -0.72 2203 |   +0.10 1452 |   -7.35 2033 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Madison Ohm               =  -0.62      283  |   +0.14 1386 |   -0.76 2332 |   -6.05 1940 |  Marist
1912  Makiah Asidanya           =  -0.62      110  |   -0.87 2320 |   +0.25 1288 |   -3.59 1757 |  UC Irvine
1913  Kyara Champagne           =  -0.63      141  |   +0.11 1406 |   -0.73 2307 |  -23.79 2828 |  Chicago St.
1914  Lexi Sepulveda            =  -0.63      166  |   -0.42 1921 |   -0.21 1783 |  -14.57 2466 |  Southern Ind.
1915  Nuria Mucongo             =  -0.63       96  |   -0.97 2396 |   +0.34 1194 |  -11.70 2319 |  ULM
1916  London Harvey             =  -0.63      162  |   -1.46 2732 |   +0.83  740 |   -6.99 2005 |  Longwood
1917  Justus Fitzgerald         =  -0.63      111  |   -0.77 2235 |   +0.14 1405 |   -7.83 2061 |  Hampton
1918  Myah Hazelton             =  -0.63      130  |   -1.37 2667 |   +0.73  827 |   +8.26  830 |  Rice
1919  Jasmine Nivar             =  -0.63      155  |   -0.70 2181 |   +0.07 1477 |   +3.84 1146 |  Florida St.
1920  Mia Moore                 =  -0.63      158  |   -2.15 2995 |   +1.52  355 |   -9.88 2207 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Lanelle Wright            =  -0.64      163  |   -0.21 1695 |   -0.43 2024 |   -0.59 1518 |  Grand Canyon
1922  Mia Galbraith             =  -0.64      148  |   -0.14 1623 |   -0.50 2085 |   -8.14 2079 |  Northern Colo.
1923  Dylan Mogel               =  -0.64       83  |   -0.15 1633 |   -0.49 2073 |   -0.90 1542 |  Seattle U
1924  Keke Butler               =  -0.64      184  |   -0.81 2276 |   +0.17 1370 |   -7.30 2030 |  Fla. Atlantic
1925  Kearra Jones              =  -0.64      172  |   -0.51 2003 |   -0.14 1716 |   -2.66 1682 |  Howard
1926  Sa'lah Hemingway          =  -0.64      188  |   -0.04 1544 |   -0.61 2192 |   -2.35 1654 |  Howard
1927  Alli Carlson              =  -0.64      207  |   -1.85 2908 |   +1.20  496 |   -3.89 1777 |  Western Mich.
1928  Melissa Odom              =  -0.65      125  |   -0.30 1783 |   -0.35 1937 |   +5.36 1030 |  Florida St.
1929  Maia Rhay                 =  -0.65      103  |   -0.23 1720 |   -0.41 2009 |  -11.62 2311 |  Utah Tech
1930  Rachel Kaus               =  -0.65      264  |   -0.15 1643 |   -0.50 2078 |   -5.57 1901 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ni'Rah Clark              =  -0.65      119  |   -0.23 1718 |   -0.42 2018 |  -11.68 2317 |  Eastern Mich.
1932  Anilys Rolon              =  -0.65      172  |   -0.65 2128 |   -0.00 1560 |   -5.70 1914 |  Col. of Charleston
1933  McKenna Johnson           =  -0.65       89  |   -0.73 2214 |   +0.08 1467 |   -6.68 1979 |  North Dakota St.
1934  Channing Williams         =  -0.65      187  |   -0.90 2340 |   +0.25 1287 |  -17.19 2582 |  Delaware St.
1935  Kali Barrett              =  -0.66       93  |   -1.18 2546 |   +0.53 1030 |   -1.04 1561 |  Cincinnati
1936  Sahnya Jah                =  -0.66      155  |   -0.62 2107 |   -0.04 1600 |   -3.07 1710 |  Cincinnati
1937  Kayden Clark              =  -0.66      187  |   +0.23 1301 |   -0.90 2447 |  -12.42 2360 |  Le Moyne
1938  Meghan Gentile            =  -0.67      232  |   +0.44 1136 |   -1.10 2601 |   +1.43 1342 |  West Ga.
1939  Elizaveta Filchagina      =  -0.67       91  |   +0.26 1279 |   -0.93 2468 |  -11.00 2273 |  Washington St.
1940  Erica Carr                =  -0.67      176  |   -0.17 1656 |   -0.50 2079 |  -19.56 2691 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Karma Wynn                =  -0.67      159  |   -0.31 1799 |   -0.36 1948 |  -17.91 2614 |  Northwestern St.
1942  Nia Coleman               =  -0.67      253  |   +0.29 1252 |   -0.97 2499 |  -11.89 2329 |  West Florida
1943  Anaya Karriem             =  -0.67      138  |   -0.63 2116 |   -0.04 1603 |  -14.27 2445 |  N.C. A&T
1944  Terryauna Griffin         =  -0.67       86  |   -0.51 2004 |   -0.17 1749 |   -4.51 1816 |  UAB
1945  Mackenzie Blackford       =  -0.68      259  |   -0.49 1985 |   -0.19 1771 |   -1.53 1597 |  Robert Morris
1946  Jermesha Frierson         =  -0.68      258  |   -0.67 2154 |   -0.02 1572 |   -2.97 1703 |  Arkansas St.
1947  Avery Cooper              =  -0.68       83  |   +0.32 1221 |   -1.01 2537 |   -5.34 1879 |  Creighton
1948  Cristina Sánchez Cerqueir =  -0.68      208  |   -1.31 2632 |   +0.63  913 |  -11.47 2304 |  San Jose St.
1949  Alisha Murray             =  -0.68      155  |   -1.11 2499 |   +0.43 1105 |  -13.43 2409 |  Alabama A&M
1950  Julia Hall                =  -0.69      222  |   -0.02 1533 |   -0.67 2251 |   -2.57 1672 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Isabella Ragone           =  -0.69       91  |   -0.04 1550 |   -0.64 2231 |  +13.70  568 |  Notre Dame
1952  Amina Traore              =  -0.69      244  |   +0.20 1331 |   -0.89 2442 |   -2.59 1674 |  Marquette
1953  Grace O'Gara              =  -0.69      308  |   +0.41 1153 |   -1.10 2604 |   +2.16 1279 |  West Ga.
1954  Isa Grant                 =  -0.69      113  |   +0.63 1002 |   -1.32 2729 |   -8.52 2115 |  Navy
1955  Maiesha Washington        =  -0.69      195  |   -1.09 2476 |   +0.39 1140 |   -0.59 1517 |  Missouri St.
1956  Tkiyah Nelson             =  -0.69      272  |   +0.06 1449 |   -0.75 2329 |   +2.97 1213 |  Southern Ill.
1957  Kailah Correa             =  -0.70      123  |   -0.79 2266 |   +0.10 1454 |   -0.25 1484 |  Monmouth
1958  Amy Jakpa                 =  -0.70      140  |   -1.05 2450 |   +0.35 1182 |   -8.28 2091 |  UNC Greensboro
1959  Skyla Tuthill             =  -0.70      272  |   -0.15 1635 |   -0.55 2138 |   -6.84 1993 |  Fla. Atlantic
1960  Zaviyana Madison          =  -0.70      174  |   -0.91 2350 |   +0.21 1332 |   -8.81 2137 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Amy Kurkowski             =  -0.70      204  |   -0.76 2229 |   +0.05 1495 |   -9.06 2159 |  North Ala.
1962  Rita Gomes                =  -0.70      102  |   -0.07 1569 |   -0.64 2223 |   -8.55 2116 |  Milwaukee
1963  N'na Konate               =  -0.70      130  |   -0.55 2045 |   -0.15 1737 |   -2.23 1643 |  George Washington
1964  Miriam Diala              =  -0.71       88  |   +0.57 1046 |   -1.27 2704 |   -9.59 2190 |  Toledo
1965  Zoey Rixter               =  -0.71      164  |   -1.24 2587 |   +0.53 1018 |  -10.32 2234 |  Hampton
1966  Helena Keane              =  -0.71      122  |   -0.77 2240 |   +0.06 1489 |   -3.08 1712 |  Yale
1967  Ella Kreuzer              =  -0.72      209  |   +0.04 1466 |   -0.76 2335 |   -3.78 1772 |  Bucknell
1968  Kinley Paterson           =  -0.72      127  |   -0.18 1671 |   -0.54 2122 |   -2.39 1660 |  USC Upstate
1969  Kamryn Kitchen            =  -0.72      219  |   +0.64  986 |   -1.36 2752 |   -2.76 1687 |  Coastal Carolina
1970  Colleena Bryant           =  -0.72      127  |   +0.72  923 |   -1.44 2787 |   -6.89 1997 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Alena Cofield             =  -0.72      129  |   -0.28 1772 |   -0.44 2029 |   -4.37 1808 |  Rider
1972  Ashlynn Chlarson          =  -0.72      135  |   -0.22 1713 |   -0.50 2082 |   +0.15 1456 |  Grand Canyon
1973  Fabiana Poindujour        =  -0.73      236  |   -0.40 1889 |   -0.33 1925 |   -8.90 2146 |  LIU
1974  Jade Crook                =  -0.73      169  |   -0.38 1875 |   -0.35 1935 |   +8.02  846 |  Colorado
1975  Sira Diarra               =  -0.73       92  |   -0.95 2377 |   +0.21 1325 |   -2.82 1693 |  Robert Morris
1976  Lauren Wright             =  -0.73      159  |   -0.92 2355 |   +0.18 1353 |   -5.70 1913 |  American
1977  Payton Rechlicz           =  -0.73      322  |   -0.11 1599 |   -0.63 2213 |   -4.36 1806 |  Milwaukee
1978  Christa Ramos             =  -0.74       89  |   -0.35 1840 |   -0.39 1979 |  -14.42 2457 |  Central Conn. St.
1979  Elise Hill                =  -0.74      171  |   -1.69 2849 |   +0.96  641 |   +0.32 1437 |  SMU
1980  Breah Franks              =  -0.74       97  |   -1.00 2421 |   +0.26 1264 |  -12.00 2334 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Ineivi Plata              =  -0.74      209  |   -0.42 1916 |   -0.32 1918 |  -17.74 2606 |  Saint Peter's
1982  Micaela Carter            =  -0.74      301  |   +0.38 1174 |   -1.12 2615 |   -9.94 2212 |  Kansas City
1983  MELONEY.THAMES            =  -0.74      191  |   +0.05 1457 |   -0.79 2356 |   +6.08  980 |  Southern Miss.
1984  Olivia Smith              =  -0.74      251  |   -0.81 2279 |   +0.07 1478 |   -2.43 1664 |  IU Indy
1985  Lydia Cajuste             =  -0.75      142  |   -0.20 1689 |   -0.55 2136 |   -8.76 2134 |  SFA
1986  Zeynep Ozel               =  -0.75      226  |   -0.62 2109 |   -0.13 1701 |   -0.42 1498 |  Dartmouth
1987  Allyson Ferguson          =  -0.75      132  |   -1.51 2757 |   +0.76  800 |   -5.62 1907 |  Arkansas St.
1988  Sophia Pearl              =  -0.75      289  |   +0.66  971 |   -1.41 2776 |   +6.53  943 |  Furman
1989  Maeve McErlane            =  -0.75       91  |   -0.38 1870 |   -0.37 1966 |   +4.46 1095 |  Colorado
1990  SAMIAH.PUCKETT            =  -0.75       99  |   -0.43 1931 |   -0.32 1915 |  -10.69 2260 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Alanna Neale              =  -0.75      291  |   -0.01 1516 |   -0.75 2324 |   -2.38 1657 |  Seattle U
1992  Aubrey Cook               =  -0.75       92  |   -1.08 2467 |   +0.32 1217 |  -14.44 2458 |  Utah Tech
1993  Ella Corry                =  -0.76      291  |   +0.50 1089 |   -1.26 2692 |   -7.20 2021 |  Buffalo
1994  Nia Chima                 =  -0.76      203  |   -0.68 2165 |   -0.07 1640 |   +1.87 1310 |  UMass Lowell
1995  Malvina Haziri            =  -0.76      123  |   -0.40 1897 |   -0.36 1947 |   -9.90 2210 |  Washington St.
1996  A'Maya Holton             =  -0.76      199  |   -0.51 2006 |   -0.25 1828 |   -9.77 2199 |  UIW
1997  Aniya Hubbard             =  -0.76      253  |   -0.32 1801 |   -0.44 2036 |   -9.26 2175 |  Troy
1998  Molly O'Riordan           =  -0.76      251  |   -0.91 2347 |   +0.15 1392 |   -2.64 1681 |  Dayton
1999  Cam Ward                  =  -0.76      170  |   +0.55 1061 |   -1.31 2724 |  -10.05 2218 |  Jacksonville St.
2000  Zy Thompson               =  -0.77       92  |   -0.40 1898 |   -0.36 1957 |   -5.42 1887 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Rory Conboy               =  -0.77       94  |   -0.22 1701 |   -0.55 2141 |   -8.57 2121 |  SIUE
2002  Danielle Bennett          =  -0.77      126  |   -0.49 1980 |   -0.28 1858 |   -4.22 1800 |  Nicholls
2003  Mariah Sain               =  -0.77      259  |   -0.37 1862 |   -0.40 1990 |   -3.49 1748 |  Charlotte
2004  Sophia Dignadice          =  -0.77       91  |   +0.41 1152 |   -1.18 2646 |  -12.30 2353 |  CSUN
2005  Avery Gordon              =  -0.77      149  |   -0.32 1804 |   -0.45 2042 |   +0.56 1417 |  Purdue
2006  Sa'Mahn Johnson           =  -0.77      207  |   +0.67  967 |   -1.44 2784 |   -5.44 1889 |  NIU
2007  Jada Mills                =  -0.77      127  |   -0.95 2379 |   +0.17 1358 |  -17.92 2615 |  Saint Peter's
2008  Ny'Keria Flowers          =  -0.78      103  |   +0.18 1350 |   -0.96 2491 |  -14.89 2487 |  Alabama St.
2009  Braylee Winfrey           =  -0.78      198  |   +0.03 1478 |   -0.81 2379 |   -8.74 2130 |  SFA
2010  Alexis Riggs              =  -0.78      136  |   -0.62 2110 |   -0.16 1740 |   -2.58 1673 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Laura Molnárová           =  -0.78      115  |   +0.33 1212 |   -1.11 2611 |  -18.98 2669 |  LIU
2012  Amiyah Donaldson          =  -0.78      114  |   -1.44 2718 |   +0.66  895 |   -8.89 2144 |  Hampton
2013  Amina Gray                =  -0.79      311  |   -0.66 2149 |   -0.12 1698 |   -2.62 1678 |  Arkansas St.
2014  Callie Levin              =  -0.79      248  |   +0.84  828 |   -1.63 2874 |  -12.75 2376 |  UNI
2015  Kali Fortson              =  -0.79       89  |   -2.11 2981 |   +1.32  441 |   -7.17 2017 |  Bradley
2016  Gabriella Morales         =  -0.79      114  |   -0.54 2031 |   -0.25 1832 |  -10.82 2265 |  Jacksonville St.
2017  Maria Anais Rodriguez     =  -0.80      197  |   -0.69 2167 |   -0.11 1683 |   -0.39 1496 |  Xavier
2018  Nora Ezike                =  -0.80      278  |   +0.18 1351 |   -0.97 2510 |   -6.65 1975 |  Stanford
2019  Kaylea Lacey              =  -0.80      238  |   -0.23 1722 |   -0.57 2158 |   -5.35 1880 |  Wichita St.
2020  Lucia Moreno              =  -0.80       95  |   -0.90 2335 |   +0.09 1459 |  -15.92 2524 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Indya Davis               =  -0.81      215  |   -1.21 2561 |   +0.41 1133 |  -20.91 2742 |  Central Mich.
2022  Cloe Vecina               =  -0.81      258  |   +0.01 1502 |   -0.82 2381 |   -2.45 1666 |  Yale
2023  Tracey Bershers           =  -0.81      158  |   -0.13 1613 |   -0.68 2263 |  -10.03 2216 |  Kennesaw St.
2024  Rylie Whitehair           =  -0.81      133  |   +0.30 1241 |   -1.11 2612 |  -14.48 2462 |  UTRGV
2025  Colleen Besachio          =  -0.81      131  |   -0.37 1855 |   -0.44 2035 |   -4.57 1822 |  Rider
2026  LaReesha Cawthorn         =  -0.81      198  |   +0.29 1258 |   -1.10 2602 |   -8.91 2148 |  Tennessee Tech
2027  Nika Lokica               =  -0.81      298  |   +0.76  891 |   -1.57 2850 |   -2.80 1692 |  Purdue Fort Wayne
2028  Aysia Hinton              =  -0.81      219  |   -0.72 2202 |   -0.09 1665 |  -24.29 2846 |  N.C. Central
2029  Hannah Moss               =  -0.81      147  |   +0.05 1465 |   -0.86 2415 |   +3.28 1190 |  Western Caro.
2030  Kiara Croskey             =  -0.82      160  |   -1.58 2806 |   +0.77  793 |   +1.79 1314 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aina Grane Torres         =  -0.82      177  |   -1.19 2549 |   +0.38 1160 |   -8.75 2132 |  Boston U.
2032  Jaida Redwine             =  -0.82      240  |   -1.26 2602 |   +0.45 1095 |   -9.56 2189 |  South Alabama
2033  Taylor Derkack            =  -0.82      128  |   +0.13 1394 |   -0.95 2480 |   -6.52 1968 |  Massachusetts
2034  Ava Marr                  =  -0.82      188  |   -0.16 1651 |   -0.66 2247 |   +5.45 1021 |  Fresno St.
2035  Mackenzie Mori            =  -0.82       81  |   -0.83 2287 |   +0.00 1551 |  -14.22 2443 |  Maine
2036  CJ Wilson                 =  -0.83      305  |   -0.85 2306 |   +0.02 1529 |   -9.00 2154 |  South Alabama
2037  Rose Azmoudeh             =  -0.83      231  |   -0.33 1819 |   -0.49 2075 |   -8.30 2095 |  Boston U.
2038  Denver Anderson           =  -0.83      160  |   -1.47 2739 |   +0.64  910 |   -4.25 1801 |  Southern Utah
2039  Peyton Hill               =  -0.84      278  |   +0.29 1253 |   -1.13 2624 |  -14.64 2470 |  Eastern Mich.
2040  Samari Bankhead           =  -0.84      209  |   +0.99  734 |   -1.83 2926 |   -7.52 2041 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Destiny Macharia          =  -0.84      103  |   -0.52 2016 |   -0.32 1910 |  +10.76  694 |  Butler
2042  Genevive Wedemeyer        =  -0.84      188  |   -0.63 2117 |   -0.21 1785 |   +2.93 1216 |  Bryant
2043  Jayla Williams            =  -0.84      121  |   -1.12 2507 |   +0.28 1248 |   -6.03 1937 |  Creighton
2044  Lexi Blue                 =  -0.84      230  |   +0.01 1495 |   -0.86 2411 |   +0.35 1436 |  Northwestern
2045  Reagan Jackson            =  -0.84      166  |   -0.70 2174 |   -0.15 1727 |   -1.02 1555 |  Cincinnati
2046  Karsyn Norman             =  -0.84      301  |   +0.23 1305 |   -1.07 2584 |  -12.26 2349 |  Ball St.
2047  Chloe Parker              =  -0.85       92  |   -0.38 1874 |   -0.46 2052 |   -5.67 1912 |  Air Force
2048  Jana Falsdottir           =  -0.85      218  |   -0.06 1566 |   -0.78 2347 |   -6.43 1965 |  Cal St. Fullerton
2049  Brooklyn Fely             =  -0.85      209  |   -0.27 1752 |   -0.59 2171 |   -2.83 1694 |  Southern Utah
2050  Olivia Stephens           =  -0.85       83  |   -0.09 1585 |   -0.76 2336 |   -8.08 2078 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Olivia Flynn              =  -0.86      172  |   +0.21 1322 |   -1.07 2578 |   -2.32 1651 |  IU Indy
2052  Nicole Melious            =  -0.86      355  |   +0.64  994 |   -1.49 2813 |   -0.31 1488 |  Siena
2053  Aiyanna Culver            =  -0.86      114  |   +0.01 1498 |   -0.87 2423 |   -8.37 2100 |  ULM
2054  Leyocha Marigney          =  -0.86      126  |   -1.34 2648 |   +0.48 1072 |   -8.29 2093 |  Marshall
2055  Otaifo Esenabhalu         =  -0.86      183  |   -0.83 2291 |   -0.03 1589 |   +1.60 1325 |  North Texas
2056  Caydence Hadley           =  -0.86      301  |   +0.46 1116 |   -1.32 2727 |   -0.83 1538 |  Siena
2057  Abbie Boutilier           =  -0.86      190  |   -2.02 2957 |   +1.16  519 |  -18.45 2636 |  Eastern Ill.
2058  Jada Cook                 =  -0.86      170  |   +0.14 1381 |   -1.01 2536 |   -2.89 1696 |  Stony Brook
2059  Catherine Gilwee          =  -0.86      286  |   +1.29  577 |   -2.15 3004 |   -2.39 1659 |  Vermont
2060  Kayanna Cox               =  -0.87      197  |   -0.24 1733 |   -0.62 2212 |   -8.27 2090 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Marley Long               =  -0.87      134  |   -0.33 1818 |   -0.54 2125 |   -3.02 1707 |  William & Mary
2062  Ari Turla                 =  -0.87       97  |   +0.02 1484 |   -0.90 2446 |  -10.62 2256 |  FGCU
2063  Nyaluak Dak               =  -0.87      128  |   -0.47 1966 |   -0.40 1993 |   -9.75 2198 |  Omaha
2064  Mame Kane                 =  -0.87      127  |   -1.15 2525 |   +0.28 1252 |  -29.78 2976 |  Texas Southern
2065  Myka Perry                =  -0.88      214  |   -0.48 1974 |   -0.39 1984 |   -8.73 2129 |  SFA
2066  Parris Parham             =  -0.88      271  |   -0.90 2342 |   +0.02 1518 |   +1.83 1312 |  West Ga.
2067  Danielle Cameron          =  -0.88      249  |   -0.28 1766 |   -0.60 2185 |   -1.04 1560 |  Youngstown St.
2068  Kira-May Filemu           =  -0.88      216  |   -0.54 2032 |   -0.34 1929 |   -6.71 1980 |  CSUN
2069  Stephie Salumu            =  -0.88      195  |   -1.13 2510 |   +0.25 1283 |  -20.38 2725 |  Northwestern St.
2070  Faith Walker              =  -0.88      163  |   +0.11 1402 |   -0.99 2528 |  -10.27 2232 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Anaya Harris              =  -0.88      141  |   -0.02 1531 |   -0.87 2421 |   -7.05 2011 |  Marshall
2072  Haya Abdel Aal            =  -0.88      107  |   -0.84 2305 |   -0.04 1602 |  -25.00 2873 |  Bellarmine
2073  Kaiya Rain Tucker         =  -0.89      302  |   -0.83 2290 |   -0.06 1626 |   -1.53 1596 |  Siena
2074  Allison Clarke            =  -0.89      222  |   +0.73  916 |   -1.61 2868 |   +2.85 1223 |  LMU (CA)
2075  Savannah McGowan          =  -0.89       93  |   -0.60 2088 |   -0.29 1878 |   -7.01 2008 |  St. Thomas (MN)
2076  Jailah Pelly              =  -0.89      246  |   +0.14 1384 |   -1.03 2553 |  -17.43 2589 |  Ark.-Pine Bluff
2077  Jadyn Fife                =  -0.89      172  |   -0.54 2034 |   -0.35 1934 |   -6.15 1947 |  East Texas A&M
2078  Viktoria Ranisavljevic    =  -0.89      189  |   -0.82 2286 |   -0.07 1635 |   -5.53 1899 |  UAB
2079  Carly Sweazie             =  -0.90      100  |   -0.81 2281 |   -0.08 1649 |   -3.55 1753 |  NJIT
2080  Camille Wiley             =  -0.90      117  |   -1.16 2529 |   +0.26 1266 |  -24.23 2845 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Christina Liggio          =  -0.90      152  |   -1.02 2428 |   +0.12 1430 |   -6.41 1963 |  Navy
2082  Inieye Oruh               =  -0.90      130  |   -1.15 2526 |   +0.25 1285 |   -7.72 2051 |  Seton Hall
2083  Sierra Carson             =  -0.91      169  |   -1.28 2612 |   +0.37 1162 |   -1.37 1586 |  Dartmouth
2084  Ayianna Johnson           =  -0.91      148  |   -0.22 1705 |   -0.69 2271 |   +5.83  998 |  Arkansas
2085  Dylan Tse                 =  -0.91       82  |   -1.50 2749 |   +0.59  967 |  -15.05 2495 |  UC Riverside
2086  Amaya Robinson            =  -0.91      128  |   +0.94  765 |   -1.86 2932 |   -2.47 1667 |  Duquesne
2087  Teyahna Bond              =  -0.91      155  |   +0.05 1456 |   -0.97 2500 |  -12.45 2366 |  Hawaii
2088  Maeva Fotsa               =  -0.92       99  |   -0.09 1586 |   -0.83 2388 |   -7.29 2027 |  Robert Morris
2089  Nuria Ausaverri           =  -0.92      104  |   +0.02 1491 |   -0.94 2474 |   -0.70 1528 |  Boston College
2090  Brianna Hill              =  -0.92      124  |   -1.26 2600 |   +0.34 1199 |  -24.64 2856 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Mallory McQuietor         =  -0.93      192  |   -0.53 2019 |   -0.40 1994 |  -17.79 2610 |  Denver
2092  Nadia Bernard             =  -0.93      155  |   -0.78 2254 |   -0.15 1729 |   -7.76 2054 |  CSUN
2093  Emma Bryant               =  -0.93      118  |   -2.05 2965 |   +1.12  549 |   -4.59 1825 |  Idaho St.
2094  Breasia Coit              =  -0.93       86  |   -0.06 1560 |   -0.88 2429 |  -18.15 2628 |  Florida A&M
2095  Alex Covill               =  -0.93      206  |   -0.51 2000 |   -0.43 2023 |   -9.16 2168 |  Washington St.
2096  Tali Fa'i                 =  -0.94      127  |   -1.08 2472 |   +0.15 1391 |   -0.58 1515 |  Sacramento St.
2097  Maxine Sutisna            =  -0.94       91  |   +0.11 1407 |   -1.04 2561 |   -8.39 2103 |  Cal St. Fullerton
2098  Atreonia Garner           =  -0.94       93  |   -1.11 2488 |   +0.16 1376 |  -16.14 2539 |  Little Rock
2099  Hayden Kaut               =  -0.94      101  |   +0.25 1293 |   -1.19 2652 |   -9.10 2163 |  Montana
2100  Aminata Sowe              =  -0.94      250  |   -0.61 2097 |   -0.34 1927 |   -3.29 1723 |  Louisiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Eva DeChent               =  -0.94      258  |   -0.74 2217 |   -0.20 1782 |   -2.70 1683 |  San Diego St.
2102  Reese Downey              =  -0.95      334  |   -1.50 2751 |   +0.55 1000 |  -11.70 2318 |  FDU
2103  Kennedy Herrig            =  -0.95      102  |   -0.20 1692 |   -0.74 2321 |  -12.59 2370 |  Western Ill.
2104  Mirembe Twehamye Montanan =  -0.95      211  |   +0.34 1206 |   -1.28 2712 |  -17.77 2608 |  Utah St.
2105  Zyriah Price              =  -0.95      137  |   -0.40 1890 |   -0.55 2140 |   -8.83 2139 |  Hawaii
2106  Emilie Beggs              =  -0.95       99  |   +0.45 1126 |   -1.40 2769 |   +0.41 1428 |  San Francisco
2107  Keshia Vitalicio          =  -0.95      113  |   -0.39 1888 |   -0.56 2144 |   -7.22 2024 |  Lehigh
2108  Ada Anamekwe              =  -0.95      229  |   -0.97 2399 |   +0.02 1532 |   -0.52 1508 |  Mercer
2109  Unique Horton             =  -0.95      183  |   -0.70 2182 |   -0.25 1831 |   -3.37 1730 |  Ga. Southern
2110  Achol Agok                =  -0.96      244  |   -1.42 2699 |   +0.46 1080 |   +0.57 1415 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Azalia Hoover             =  -0.96       89  |   -0.60 2094 |   -0.35 1946 |  -21.63 2766 |  Grambling
2112  Ellery Minch              =  -0.96       89  |   -0.21 1696 |   -0.75 2331 |   -8.55 2117 |  Western Ky.
2113  Maddie Fitzpatrick        =  -0.96      333  |   -0.55 2043 |   -0.41 2008 |   -5.72 1916 |  Maine
2114  Takeira Ramey             =  -0.97      143  |   -1.26 2601 |   +0.29 1242 |   -5.82 1920 |  Loyola Maryland
2115  Jasmine Matthews          =  -0.97      187  |   +0.05 1458 |   -1.02 2544 |   -4.43 1812 |  Nicholls
2116  Tiarna Chambers-Desmond   =  -0.97      142  |   -1.04 2446 |   +0.08 1472 |   -6.30 1956 |  UNC Greensboro
2117  Taylor Barner             =  -0.97      136  |   -0.23 1724 |   -0.73 2308 |   -8.56 2120 |  Providence
2118  Arynn Finley              =  -0.97      172  |   -1.53 2772 |   +0.56  995 |   -6.10 1944 |  Arizona
2119  Tyra Robinson             =  -0.97      136  |   -0.92 2362 |   -0.05 1610 |   -6.17 1949 |  SIUE
2120  Cameron McNamara          =  -0.97      227  |   -0.51 2009 |   -0.46 2051 |   +3.93 1137 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Tayla Barros              =  -0.97      181  |   -1.03 2435 |   +0.05 1492 |  -10.27 2231 |  Troy
2122  Taler Thornton            =  -0.97      174  |   -0.27 1753 |   -0.70 2282 |  -12.78 2378 |  Jackson St.
2123  Nal'La Bennett            =  -0.97      225  |   -1.78 2883 |   +0.81  768 |   -8.04 2075 |  Longwood
2124  Amijah Price              =  -0.97      188  |   -0.18 1665 |   -0.80 2367 |   -3.50 1749 |  Louisiana
2125  Jenna Cook                =  -0.98       81  |   -0.53 2027 |   -0.44 2034 |  -14.23 2444 |  Central Ark.
2126  Justine Henry             =  -0.98      313  |   +0.33 1215 |   -1.31 2720 |   -6.97 2003 |  Marist
2127  Tyja Beans                =  -0.98      115  |   -0.16 1646 |   -0.82 2386 |  -10.56 2254 |  Col. of Charleston
2128  Jessica Wangolo           =  -0.98      119  |   -0.37 1858 |   -0.61 2197 |  -15.22 2499 |  Le Moyne
2129  Ally Pape                 =  -0.98      156  |   -1.14 2524 |   +0.16 1381 |   -8.47 2112 |  Cornell
2130  Jizelle James             =  -0.98      122  |   -1.65 2830 |   +0.67  878 |  -11.47 2305 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Bailey Tabeling           =  -0.98      186  |   -0.39 1886 |   -0.59 2177 |   -6.76 1991 |  Ohio
2132  Ema Karim                 =  -0.98      205  |   -0.27 1756 |   -0.71 2292 |   -4.13 1792 |  Hofstra
2133  Lucia Navarro             =  -0.98      111  |   -0.93 2369 |   -0.06 1625 |  -15.68 2518 |  Tarleton St.
2134  Hailey Smith              =  -0.99      157  |   -0.78 2251 |   -0.20 1781 |   -6.38 1960 |  IU Indy
2135  Mikaylah Manley           =  -0.99       99  |   -0.70 2175 |   -0.29 1874 |   -8.20 2085 |  Louisiana
2136  Ari Mercado               =  -0.99       96  |   -1.32 2633 |   +0.33 1208 |   -5.20 1866 |  William & Mary
2137  Jasmine Fearne            =  -0.99      136  |   +0.64  982 |   -1.63 2873 |  -11.49 2306 |  Wright St.
2138  Gwendlyn McGrew           =  -0.99      227  |   -0.29 1777 |   -0.70 2278 |   -8.90 2145 |  UIW
2139  Delaney Arredondo         =  -0.99      115  |   -0.82 2282 |   -0.18 1759 |  -12.25 2348 |  Nevada
2140  Tea Cleante               =  -1.00      177  |   -1.44 2722 |   +0.45 1094 |   +8.21  834 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Akilah Shelton            =  -1.00      182  |   -1.43 2711 |   +0.43 1102 |   -5.06 1856 |  Bethune-Cookman
2142  Molly Driscoll            =  -1.00      227  |   -0.33 1813 |   -0.67 2255 |   -6.94 2001 |  American
2143  Sravya Janapati           =  -1.00      154  |   -0.33 1821 |   -0.67 2253 |   -7.36 2034 |  Brown
2144  Bria Watkins              =  -1.00      247  |   -0.56 2059 |   -0.44 2033 |   -0.65 1521 |  Drexel
2145  Teaira Kelley             =  -1.00      291  |   -0.14 1628 |   -0.86 2416 |  -10.62 2257 |  New Haven
2146  Mikayla Parks             =  -1.00      246  |   +0.31 1234 |   -1.31 2725 |   +7.48  885 |  Kansas St.
2147  April Edwards             =  -1.00      206  |   -0.33 1812 |   -0.68 2259 |   -4.73 1839 |  Howard
2148  Mia Davis                 =  -1.01      243  |   -0.22 1714 |   -0.78 2346 |   -6.74 1986 |  Old Dominion
2149  MORGAN.COCHRAN            =  -1.01      110  |   -1.80 2888 |   +0.79  775 |   -7.19 2020 |  South Carolina St.
2150  Mahaila Harrison          =  -1.01      234  |   +0.29 1254 |   -1.30 2719 |  -11.23 2290 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Clarke Jackson            =  -1.01      269  |   -0.42 1923 |   -0.59 2173 |   -6.03 1936 |  Cornell
2152  Naomi Benson              =  -1.01       90  |   -0.87 2318 |   -0.14 1723 |   -1.60 1602 |  Cincinnati
2153  Jayda Holiman             =  -1.01       88  |   -0.41 1912 |   -0.60 2183 |  -14.81 2479 |  East Carolina
2154  Jasmine Mckay             =  -1.01      228  |   -1.18 2547 |   +0.17 1363 |  -10.66 2259 |  New Haven
2155  Stephany Goncalves        =  -1.02      161  |   -0.93 2366 |   -0.09 1658 |  -12.90 2384 |  Tarleton St.
2156  Madisyn Moore-Nicholson   =  -1.03      146  |   -0.65 2130 |   -0.38 1972 |   -8.15 2080 |  American
2157  Audrey Shields            =  -1.03      141  |   -0.66 2150 |   -0.37 1959 |   -7.47 2039 |  Providence
2158  Milly Sharp               =  -1.03      119  |   -0.12 1609 |   -0.91 2452 |   -2.01 1627 |  Boise St.
2159  Victoria Rivera           =  -1.03      209  |   -1.12 2505 |   +0.09 1465 |  -11.27 2295 |  Pacific
2160  Jayci Allen               =  -1.03      242  |   +0.42 1150 |   -1.45 2792 |   -0.62 1520 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Khloe Miller              =  -1.04      142  |   -0.65 2138 |   -0.38 1978 |   -2.32 1652 |  Temple
2162  Alyssa Bartlett           =  -1.04      162  |   -1.13 2509 |   +0.09 1456 |   -3.31 1724 |  South Dakota
2163  Dani Guedet               =  -1.04      202  |   -0.15 1640 |   -0.89 2439 |   -9.13 2166 |  Valparaiso
2164  Mya Jones                 =  -1.04      171  |   +0.27 1270 |   -1.31 2721 |   -0.71 1530 |  West Ga.
2165  Ruth Banjoko              =  -1.04      171  |   +0.09 1415 |   -1.13 2623 |  -20.42 2727 |  Ark.-Pine Bluff
2166  Madison Hall              =  -1.04       90  |   +0.08 1425 |   -1.12 2617 |   -9.31 2178 |  Vermont
2167  Averie Harding            =  -1.04      145  |   -0.24 1725 |   -0.81 2373 |   -1.19 1576 |  New Hampshire
2168  Zia-Daye Anderson         =  -1.05      253  |   +0.53 1074 |   -1.57 2849 |   -1.57 1601 |  Boise St.
2169  Shaena Brew               =  -1.05      296  |   +0.28 1268 |   -1.33 2731 |  -12.50 2367 |  Akron
2170  Savanna Jones             =  -1.05      124  |   -0.81 2274 |   -0.25 1826 |   -4.39 1810 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Lilly Thomas              =  -1.06      211  |   +0.77  884 |   -1.82 2925 |  -10.38 2238 |  Quinnipiac
2172  Mia Gestosani             =  -1.06      284  |   -1.65 2833 |   +0.59  957 |   +2.14 1287 |  NJIT
2173  Mimi Moon                 =  -1.06       91  |   -0.56 2054 |   -0.50 2080 |  -10.50 2247 |  Cal St. Fullerton
2174  Aina Perez Mesquida       =  -1.06      174  |   -0.91 2344 |   -0.15 1733 |   -3.63 1761 |  Rider
2175  Sara Barhoum              =  -1.06      206  |   -0.38 1869 |   -0.68 2265 |  -15.33 2508 |  Portland St.
2176  Jayda Queeley             =  -1.06       98  |   -0.65 2140 |   -0.41 2000 |   -1.17 1572 |  San Francisco
2177  Camille Nesmith           =  -1.07      127  |   -0.95 2380 |   -0.12 1692 |   +2.21 1275 |  SMU
2178  Zanai Barnett-Gay         =  -1.07      332  |   -0.18 1663 |   -0.89 2444 |   -5.97 1932 |  Navy
2179  Va'Nyah Otey              =  -1.07      181  |   -0.48 1975 |   -0.59 2178 |  -12.33 2355 |  Central Conn. St.
2180  Maraja Pass               =  -1.08      150  |   -0.54 2033 |   -0.53 2116 |  -15.81 2523 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Rissi Smith               =  -1.08       97  |   -0.13 1612 |   -0.95 2484 |  -19.52 2690 |  Stonehill
2182  Jolie Bonderer            =  -1.08      184  |   -1.68 2846 |   +0.60  944 |  -18.79 2654 |  Southeast Mo. St.
2183  Addison Rhodes            =  -1.08      154  |   -0.56 2048 |   -0.52 2108 |   -2.96 1702 |  Fairfield
2184  Mia Gaines                =  -1.08       99  |   -0.95 2378 |   -0.14 1713 |   -6.18 1950 |  Southern Ill.
2185  Amelia Hobson             =  -1.08      211  |   +0.47 1108 |   -1.56 2844 |   -7.18 2018 |  FGCU
2186  Kamryn Corporan           =  -1.08      205  |   -0.23 1723 |   -0.85 2407 |   -9.21 2172 |  Jacksonville St.
2187  Angela Le Faou            =  -1.08      173  |   -0.44 1940 |   -0.64 2226 |  -11.99 2333 |  Loyola Chicago
2188  Dekyra Mitchell           =  -1.08       98  |   -0.25 1741 |   -0.83 2389 |  -24.90 2868 |  Alcorn
2189  Maddison Krug             =  -1.09      116  |   -1.46 2733 |   +0.38 1156 |  -10.55 2253 |  Lafayette
2190  Skyler Walker             =  -1.09      131  |   -1.47 2740 |   +0.38 1148 |  -16.85 2570 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mari Milton               =  -1.09      319  |   -1.07 2465 |   -0.02 1576 |   -6.64 1973 |  Wichita St.
2192  Bailey Hape               =  -1.09      110  |   -1.21 2556 |   +0.12 1429 |  -18.09 2625 |  Samford
2193  Kailee Beaudion-Foliaki   =  -1.09      184  |   +0.26 1286 |   -1.35 2740 |   -2.77 1690 |  Northeastern
2194  Damara Allen              =  -1.09      181  |   -0.91 2351 |   -0.18 1764 |   -6.01 1933 |  UTSA
2195  Madison Williams          =  -1.10      147  |   -0.01 1521 |   -1.09 2592 |  -10.54 2252 |  UIW
2196  Taylor Ross               =  -1.10      139  |   +0.19 1342 |   -1.29 2716 |   -7.40 2036 |  UTSA
2197  Nikola Zdenkova           =  -1.10       91  |   -0.47 1962 |   -0.63 2217 |  -19.80 2704 |  Saint Peter's
2198  Savannah Robinson-Holmes  =  -1.11      184  |   -1.36 2660 |   +0.25 1281 |   -6.05 1941 |  UNC Greensboro
2199  Anna McCarn               =  -1.11      129  |   -1.24 2586 |   +0.13 1412 |  -16.33 2550 |  Lindenwood
2200  Olivia Tredrea            =  -1.11      115  |   -0.40 1895 |   -0.71 2289 |  -10.44 2243 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Brooklyn Vaughn           =  -1.11      258  |   +0.11 1401 |   -1.22 2676 |   -9.49 2183 |  Loyola Chicago
2202  KP Parr                   =  -1.11       99  |   -0.49 1986 |   -0.62 2209 |  -31.40 2997 |  Northwestern St.
2203  Sarah Deng                =  -1.12      196  |   -1.18 2540 |   +0.06 1488 |   +0.13 1460 |  LMU (CA)
2204  Elauni Bennett            =  -1.12      226  |   -0.14 1629 |   -0.97 2505 |  -11.50 2308 |  Kansas City
2205  Ali'a Matavao             =  -1.12      110  |   -1.33 2644 |   +0.22 1319 |   -3.39 1735 |  LMU (CA)
2206  Yves Cox                  =  -1.12      123  |   -0.49 1982 |   -0.63 2216 |  -15.95 2526 |  N.C. A&T
2207  Olivia Owens              =  -1.13      199  |   -0.28 1771 |   -0.84 2397 |   -2.25 1647 |  San Diego
2208  Anica Skrivan             =  -1.13       91  |   -0.59 2082 |   -0.54 2123 |  -29.16 2967 |  Charleston So.
2209  Enjulina Gonzalez         =  -1.13      264  |   +0.81  854 |   -1.94 2951 |  -16.51 2556 |  Penn St.
2210  Breaunna Ward             =  -1.13      131  |   -1.44 2719 |   +0.31 1224 |   -8.44 2109 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Deborah Ogayemi           =  -1.13      200  |   -1.33 2647 |   +0.20 1338 |   -7.77 2055 |  Sam Houston
2212  Molly Mescall             =  -1.14      127  |   -1.62 2821 |   +0.48 1068 |   -8.84 2141 |  Canisius
2213  Mia Nicastro              =  -1.14      263  |   +0.07 1430 |   -1.21 2670 |   -8.42 2107 |  Western Ill.
2214  MADDIE.LEACH              =  -1.15      149  |   -0.60 2096 |   -0.54 2132 |   +1.70 1318 |  James Madison
2215  Juliana Aragon            =  -1.15      231  |   +1.15  636 |   -2.30 3029 |   -6.38 1961 |  Cal St. Fullerton
2216  Ify Nwaobi                =  -1.15      201  |   -1.01 2427 |   -0.14 1720 |   -7.26 2025 |  Liberty
2217  Aikaterini Sotiria Yfanto =  -1.15       97  |   -0.71 2188 |   -0.45 2040 |  -26.59 2919 |  Georgia St.
2218  Kam'Ren Rhodes            =  -1.15      104  |   -0.01 1520 |   -1.14 2630 |  -18.04 2623 |  Akron
2219  Emilie Sorensen           =  -1.15      256  |   -0.83 2295 |   -0.32 1914 |   -4.74 1840 |  NIU
2220  Adriana Blazquez          =  -1.16      246  |   -0.70 2176 |   -0.46 2049 |   -5.60 1903 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Marckalia Celestine       =  -1.16      111  |   -1.03 2439 |   -0.12 1700 |   -8.56 2118 |  North Ala.
2222  Kendall Scott             =  -1.16      135  |   -0.55 2040 |   -0.61 2193 |  -15.72 2520 |  Delaware
2223  Cassidy Gladney           =  -1.16      159  |   -0.42 1918 |   -0.74 2319 |  -14.33 2451 |  Jackson St.
2224  Ryann Jennings            =  -1.16      307  |   +0.08 1428 |   -1.24 2683 |   -7.29 2029 |  Lehigh
2225  Keileen Thompson-Edwards  =  -1.17      105  |   -1.37 2670 |   +0.21 1331 |  -33.78 3023 |  N.C. Central
2226  Kamryn Wilson             =  -1.17      250  |   -0.79 2257 |   -0.38 1973 |   -9.16 2169 |  Lamar University
2227  Jameela James             =  -1.17      119  |   -0.73 2215 |   -0.43 2026 |   -4.77 1845 |  Saint Louis
2228  Meegan Fahy               =  -1.17      230  |   -0.42 1926 |   -0.74 2320 |   -3.66 1763 |  Purdue Fort Wayne
2229  Destiny Robinson          =  -1.17      145  |   -0.42 1919 |   -0.75 2327 |   -6.85 1994 |  Toledo
2230  Shanaii Gamble            =  -1.17      194  |   -1.05 2455 |   -0.12 1688 |  -22.20 2782 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Tia Bryant                =  -1.17      100  |   -0.44 1934 |   -0.73 2310 |  -22.73 2796 |  Gardner-Webb
2232  Tiana Thompson            =  -1.17      235  |   -0.20 1686 |   -0.97 2503 |   -9.79 2203 |  La Salle
2233  Naomi Wilson              =  -1.17       95  |   -2.08 2972 |   +0.91  677 |  -25.90 2905 |  Merrimack
2234  Bailey Breen              =  -1.17      112  |   -0.78 2250 |   -0.39 1986 |  -16.55 2557 |  Maine
2235  Lucy Aherne               =  -1.17      133  |   -0.65 2131 |   -0.52 2110 |  -14.40 2456 |  Saint Mary's (CA)
2236  Mildred Dibua             =  -1.18      227  |   -0.49 1991 |   -0.68 2267 |   -6.88 1996 |  East Carolina
2237  Trinity Vance             =  -1.18      270  |   +0.30 1250 |   -1.47 2806 |   -6.34 1958 |  Old Dominion
2238  Lucy Hood                 =  -1.18      131  |   -0.18 1666 |   -1.00 2534 |   -4.34 1805 |  ETSU
2239  Alia Cordone              =  -1.18       91  |   -1.48 2745 |   +0.30 1228 |   -4.69 1833 |  New Hampshire
2240  Amaya Williams            =  -1.18      113  |   -0.50 1999 |   -0.68 2260 |   -5.65 1909 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Kelyn Johnson             =  -1.18      114  |   -0.31 1797 |   -0.87 2425 |  -18.80 2656 |  Evansville
2242  Chloe Chard Peloquin      =  -1.19      142  |   -0.77 2238 |   -0.42 2011 |  -19.89 2713 |  UT Martin
2243  Tess Wiczek               =  -1.19      185  |   +0.37 1187 |   -1.55 2843 |  -14.74 2477 |  Lipscomb
2244  Amiyah Ferguson           =  -1.19      137  |   -1.32 2637 |   +0.13 1416 |   -3.46 1745 |  Bethune-Cookman
2245  Allison Schwertner        =  -1.20      184  |   -0.34 1822 |   -0.87 2419 |   -9.99 2213 |  Boston U.
2246  Mya Zaccagnini            =  -1.20      119  |   +0.74  906 |   -1.95 2953 |  -14.86 2480 |  Iona
2247  Faith McCallop            =  -1.21      130  |   -0.99 2408 |   -0.22 1802 |  -11.26 2294 |  Central Ark.
2248  Sydne Tolbert             =  -1.21      274  |   -0.29 1781 |   -0.91 2456 |   +0.60 1410 |  West Ga.
2249  Shaine Parker             =  -1.21      128  |   -1.42 2700 |   +0.21 1329 |  -24.70 2860 |  Southeastern La.
2250  Asianae Nicholson         =  -1.21      159  |   -0.59 2080 |   -0.62 2210 |  -22.93 2803 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Ashley Garner             =  -1.21      184  |   -1.40 2688 |   +0.19 1348 |   -6.60 1970 |  UAB
2252  Malia Tharpe              =  -1.22      122  |   +0.55 1059 |   -1.77 2912 |   -4.89 1849 |  FIU
2253  Kaylin Jackson            =  -1.22      143  |   -1.82 2898 |   +0.60  942 |   -0.10 1471 |  SMU
2254  Arionna Patterson         =  -1.22      119  |   -0.71 2189 |   -0.51 2094 |   -7.94 2070 |  Louisiana
2255  Kiyah Lewis               =  -1.22       84  |   -0.78 2246 |   -0.45 2039 |   -4.58 1823 |  Ga. Southern
2256  Dru Carlton               =  -1.22      228  |   +1.20  614 |   -2.42 3046 |  -25.22 2886 |  Morgan St.
2257  Siena Guttadauro          =  -1.23      156  |   +0.63 1001 |   -1.86 2934 |   -4.10 1790 |  Weber St.
2258  Mylee Guinn               =  -1.23      132  |   -1.51 2753 |   +0.28 1251 |   +6.19  971 |  Rice
2259  Lili Harrison             =  -1.23      101  |   -1.70 2850 |   +0.46 1079 |  -13.46 2412 |  Wichita St.
2260  Jasmine Davis             =  -1.24      238  |   -0.60 2089 |   -0.64 2221 |  -19.75 2699 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  ALEX.CROUSE               =  -1.24      176  |   -0.30 1782 |   -0.94 2477 |  -10.43 2242 |  SFA
2262  Lexi Carnegie             =  -1.24      143  |   -0.65 2136 |   -0.59 2175 |   -2.56 1671 |  Monmouth
2263  Kensley Feltner           =  -1.24      342  |   +0.05 1459 |   -1.29 2714 |  -12.80 2379 |  Morehead St.
2264  Taryn Bond                =  -1.24      148  |   -1.22 2569 |   -0.02 1583 |  -12.40 2359 |  Hawaii
2265  Ellie Taylor              =  -1.24      126  |   -0.22 1711 |   -1.02 2550 |  -16.56 2558 |  Utah Tech
2266  Cire Worley               =  -1.25      210  |   -1.24 2583 |   -0.01 1561 |  -14.35 2452 |  Norfolk St.
2267  Kiera Neal                =  -1.25      103  |   -1.52 2761 |   +0.26 1267 |   -7.82 2059 |  Bethune-Cookman
2268  Shiloh Kalenga            =  -1.26      197  |   -0.06 1564 |   -1.19 2655 |  -13.59 2420 |  Kansas City
2269  Maya Robinson             =  -1.26       85  |   -1.05 2449 |   -0.21 1793 |  -10.84 2266 |  Winthrop
2270  Erin Edmonds              =  -1.26      214  |   -0.99 2410 |   -0.27 1846 |   +1.02 1372 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Maya Anderson             =  -1.26      214  |   -1.11 2489 |   -0.16 1739 |   -8.74 2131 |  Detroit Mercy
2272  Nya Burns                 =  -1.26      214  |   -1.05 2451 |   -0.21 1796 |   -5.60 1904 |  UAB
2273  Charlotte Abraham         =  -1.27      261  |   -0.77 2242 |   -0.50 2077 |   -8.29 2094 |  Washington St.
2274  Lena Walz                 =  -1.27      239  |   -1.43 2710 |   +0.16 1378 |   -7.08 2013 |  Mercyhurst
2275  Jade Clack                =  -1.27      194  |   -0.90 2336 |   -0.38 1968 |   +8.80  805 |  Tulsa
2276  Alejandra Rioja           =  -1.28      145  |   +0.31 1238 |   -1.58 2852 |  -22.87 2800 |  Niagara
2277  Sofia Wilson              =  -1.28      217  |   -0.81 2278 |   -0.47 2056 |   -8.15 2081 |  Mercyhurst
2278  Ne'vaeh Buntley           =  -1.28      169  |   +0.10 1414 |   -1.37 2756 |  -14.04 2432 |  Jackson St.
2279  Tylissa Henderson         =  -1.28      220  |   -0.07 1568 |   -1.21 2671 |  -16.42 2554 |  Grambling
2280  Evelyn Martyn             =  -1.28       81  |   -0.15 1638 |   -1.13 2622 |  -12.27 2350 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Samiya Jones              =  -1.28      133  |   -0.28 1761 |   -1.00 2535 |  -12.11 2341 |  Belmont
2282  Katie Fox                 =  -1.28      112  |   -1.12 2503 |   -0.16 1746 |  -12.28 2351 |  SFA
2283  Raven Sims                =  -1.28      232  |   +0.88  801 |   -2.16 3005 |  -13.46 2411 |  UT Martin
2284  Kendall Eddy              =  -1.28      279  |   -0.49 1979 |   -0.80 2364 |   -8.02 2073 |  Holy Cross
2285  Fantasia James            =  -1.29      163  |   -1.38 2674 |   +0.09 1460 |  -10.30 2233 |  FIU
2286  Malohni Warren            =  -1.29      159  |   -0.91 2348 |   -0.38 1971 |  -14.89 2486 |  CSU Bakersfield
2287  Lara Langermann           =  -1.29      325  |   -0.75 2223 |   -0.54 2128 |   -0.90 1543 |  UAlbany
2288  Eve Blagrove              =  -1.29      188  |   -0.33 1814 |   -0.96 2495 |  -14.72 2475 |  San Jose St.
2289  Bojana Radnjic            =  -1.29      220  |   -1.73 2862 |   +0.44 1100 |   -1.11 1566 |  Idaho St.
2290  Angel Wilkinson           =  -1.29      224  |   -2.03 2958 |   +0.74  820 |  -13.22 2401 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Carys Roy                 =  -1.29      178  |   -0.32 1805 |   -0.97 2509 |  -17.18 2581 |  Saint Peter's
2292  Jenna Hopp                =  -1.30      149  |   -1.09 2474 |   -0.21 1792 |   -3.08 1714 |  South Dakota
2293  Leah Middleton            =  -1.30      307  |   +0.30 1243 |   -1.60 2862 |   -5.41 1885 |  NIU
2294  Carley Hamilton           =  -1.30      128  |   -0.02 1532 |   -1.28 2708 |  -20.99 2747 |  McNeese
2295  Abby Duchscherer          =  -1.30      102  |   -0.41 1906 |   -0.89 2443 |  -19.87 2711 |  North Dakota
2296  Laila Tull                =  -1.30      176  |   -1.14 2519 |   -0.17 1750 |  -17.39 2588 |  Gardner-Webb
2297  Kennedy Younkin           =  -1.31      143  |   -1.66 2841 |   +0.36 1178 |  -21.93 2771 |  Northern Ky.
2298  Violet McNece             =  -1.31      248  |   -1.76 2878 |   +0.45 1092 |  -12.43 2364 |  Lindenwood
2299  Kourtney Grossman         =  -1.31      188  |   -0.35 1847 |   -0.96 2494 |   -2.94 1700 |  Eastern Wash.
2300  Payton Dulin              =  -1.32      173  |   -0.13 1618 |   -1.19 2648 |  -12.42 2362 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Laia Izquierdo Altimira   =  -1.32      177  |   -1.53 2774 |   +0.21 1322 |   -7.88 2064 |  Manhattan
2302  Emma Heaney               =  -1.32      128  |   -1.37 2671 |   +0.06 1491 |  -10.18 2227 |  Lafayette
2303  Tabi Clark                =  -1.32      115  |   -1.58 2809 |   +0.26 1263 |   -8.48 2114 |  Utah Valley
2304  Kaylen Reed               =  -1.32      285  |   +0.04 1470 |   -1.36 2750 |   -8.73 2128 |  Western Ill.
2305  Taylor Spencer            =  -1.32       90  |   -0.02 1539 |   -1.30 2718 |  -13.24 2402 |  Sam Houston
2306  NyAsia McKelvey           =  -1.33      205  |   -1.99 2949 |   +0.66  889 |  -11.68 2316 |  Central Conn. St.
2307  Kitali Youmans            =  -1.33      133  |   -1.23 2577 |   -0.10 1668 |  -18.46 2638 |  Chicago St.
2308  Sanyiah Littlejohn        =  -1.33      128  |   +0.13 1388 |   -1.46 2803 |  -12.54 2369 |  Delaware
2309  Olivia Austin             =  -1.33      166  |   -1.95 2938 |   +0.62  921 |   -2.94 1701 |  Dartmouth
2310  Kasey Bretones            =  -1.33      254  |   -0.21 1694 |   -1.13 2620 |   -7.54 2043 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Giselle Eke               =  -1.33      102  |   +0.39 1163 |   -1.73 2900 |  -18.82 2659 |  West Florida
2312  Laryn Scott               =  -1.34      220  |   -0.83 2288 |   -0.51 2097 |   -4.13 1793 |  Nicholls
2313  MD Ntambue                =  -1.34      305  |   -1.25 2594 |   -0.09 1667 |  -10.51 2249 |  Loyola Chicago
2314  Nevaeh Wingate            =  -1.34      142  |   -2.16 3000 |   +0.81  756 |  -10.89 2269 |  NIU
2315  Erika Mace                =  -1.35      298  |   -0.51 2002 |   -0.84 2402 |  -11.72 2321 |  San Jose St.
2316  Kristian Hieskill         =  -1.35      116  |   -0.24 1727 |   -1.11 2613 |  -17.80 2611 |  Tarleton St.
2317  Matilde Motta             =  -1.36      167  |   -1.58 2804 |   +0.22 1311 |  -17.15 2579 |  McNeese
2318  Katarina Knezevic         =  -1.36       93  |   -0.77 2244 |   -0.58 2170 |   +0.57 1414 |  VCU
2319  Ongolea Afu               =  -1.36      151  |   -0.03 1540 |   -1.33 2733 |   -1.25 1579 |  West Ga.
2320  Jordanna Schrecker        =  -1.36      217  |   -1.95 2933 |   +0.58  970 |  -11.75 2322 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Rania Curry               =  -1.37      123  |   -0.26 1749 |   -1.10 2603 |  -18.46 2637 |  N.C. A&T
2322  Milee Smith               =  -1.37      132  |   -1.11 2494 |   -0.26 1834 |   -4.04 1787 |  Dayton
2323  Maliyah Lofton            =  -1.37      170  |   -1.57 2797 |   +0.20 1335 |   -0.89 1541 |  Mercer
2324  Rachael Chilicki          =  -1.37      141  |   -0.53 2026 |   -0.84 2392 |  -22.73 2795 |  Mount St. Mary's
2325  Preslee Hartsock          =  -1.37      216  |   -0.40 1892 |   -0.98 2514 |  -18.31 2632 |  Oral Roberts
2326  Taylor Johnson            =  -1.38      121  |   -0.79 2256 |   -0.59 2179 |  -23.60 2820 |  Central Mich.
2327  Tiauna King               =  -1.38      176  |   -1.16 2528 |   -0.22 1808 |  -10.81 2264 |  Troy
2328  Pearson McVay             =  -1.38       97  |   -1.34 2649 |   -0.04 1598 |  -19.81 2705 |  Little Rock
2329  Amanda Ajobiewe           =  -1.38      237  |   -0.79 2262 |   -0.59 2180 |   +0.66 1407 |  Georgetown
2330  Kayla Lorenz              =  -1.38      197  |   -0.64 2119 |   -0.75 2323 |  -12.90 2383 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Naiya Carney              =  -1.38      151  |   -1.52 2762 |   +0.13 1409 |  -17.09 2577 |  A&M-Corpus Christi
2332  My'Asia Young             =  -1.39      165  |   -0.66 2153 |   -0.72 2295 |   +2.48 1252 |  Western Caro.
2333  Joya Crawford             =  -1.39      214  |   +0.15 1379 |   -1.54 2836 |   -2.06 1634 |  Cincinnati
2334  Mya Alston                =  -1.39      128  |   -0.53 2021 |   -0.86 2417 |  -13.16 2398 |  Quinnipiac
2335  LAKIARA ALEXANDER         =  -1.39      234  |   -0.70 2183 |   -0.69 2269 |  -13.90 2426 |  Tennessee St.
2336  Leila Nunez               =  -1.39      304  |   -0.97 2397 |   -0.42 2020 |  -13.01 2392 |  LIU
2337  Chania Price              =  -1.39      214  |   -0.41 1905 |   -0.98 2519 |   +0.02 1467 |  North Texas
2338  Riley Milausnic           =  -1.39      113  |   -1.53 2776 |   +0.14 1401 |  -18.18 2629 |  UNC Asheville
2339  Laura Frances Willis      =  -1.40      161  |   -1.30 2624 |   -0.09 1666 |  -15.23 2500 |  A&M-Corpus Christi
2340  Olivia Poulivaati         =  -1.40      226  |   -0.18 1661 |   -1.22 2677 |  -13.12 2396 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Diamond Hunter            =  -1.41      101  |   -1.33 2639 |   -0.08 1651 |  -35.79 3049 |  Southern U.
2342  Noelia Mourino            =  -1.41      137  |   -0.72 2201 |   -0.70 2275 |   -1.09 1565 |  San Francisco
2343  McKenna Hoyt              =  -1.41       86  |   -0.45 1947 |   -0.96 2496 |  -16.20 2543 |  Longwood
2344  Juju Leroux               =  -1.42      238  |   -1.25 2593 |   -0.17 1756 |   -8.93 2151 |  Fla. Atlantic
2345  Elana Weisman             =  -1.42      266  |   -0.63 2114 |   -0.79 2357 |   -4.08 1788 |  Bucknell
2346  Riley Smith               =  -1.42       95  |   -1.67 2845 |   +0.25 1272 |  -27.24 2931 |  Central Mich.
2347  Eva Love                  =  -1.42      136  |   -1.11 2492 |   -0.32 1906 |   -4.69 1834 |  Air Force
2348  Finley Kennedy            =  -1.43      242  |   -0.37 1861 |   -1.05 2572 |  -14.40 2455 |  West Florida
2349  Maya Layton               =  -1.43      162  |   -1.44 2721 |   +0.02 1535 |  -24.78 2864 |  Northern Ky.
2350  Kayla Lee                 =  -1.43       89  |   -1.05 2456 |   -0.37 1967 |  -13.37 2408 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Riley Stack               =  -1.43      262  |   +0.88  802 |   -2.31 3031 |   -8.41 2106 |  Old Dominion
2352  Aeris Macon               =  -1.43      173  |   -1.13 2508 |   -0.30 1889 |  -17.57 2599 |  Grambling
2353  Maddie Moody              =  -1.43      167  |   +0.15 1372 |   -1.59 2856 |   -8.86 2143 |  Marshall
2354  Alex Brown                =  -1.44      121  |   -1.24 2584 |   -0.20 1777 |   -5.25 1872 |  Stony Brook
2355  Emmanuelle Kaldjob        =  -1.45      147  |   -0.84 2300 |   -0.61 2190 |  -24.50 2852 |  Chicago St.
2356  Emily Monson              =  -1.45      193  |   -0.55 2041 |   -0.90 2448 |  -10.57 2255 |  Jacksonville St.
2357  Elise Jaeger              =  -1.45      214  |   -0.47 1968 |   -0.98 2513 |  -15.93 2525 |  UNI
2358  Keira Hudson              =  -1.46      187  |   -1.56 2791 |   +0.10 1448 |   -5.56 1900 |  USC Upstate
2359  Sarah Baker               =  -1.46      160  |   -0.94 2376 |   -0.52 2102 |   -4.54 1819 |  Youngstown St.
2360  Mya Hamilton              =  -1.46      147  |   -1.01 2426 |   -0.45 2045 |   -6.93 2000 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Kelian Cedano             =  -1.46      204  |   -0.43 1932 |   -1.03 2555 |   -7.87 2063 |  Hofstra
2362  Riley Stoker              =  -1.47       81  |   -0.07 1572 |   -1.39 2767 |   -7.87 2062 |  App State
2363  Kaylyn Lelie              =  -1.47       91  |   -1.08 2468 |   -0.39 1981 |  -32.35 3016 |  Bellarmine
2364  Alli Harness              =  -1.47      104  |   -1.17 2535 |   -0.31 1896 |  -11.17 2283 |  Western Mich.
2365  Skylar Durley             =  -1.47      169  |   -0.57 2064 |   -0.90 2449 |  -17.61 2602 |  Penn St.
2366  Gloria Tony               =  -1.47      215  |   -1.16 2527 |   -0.32 1911 |   -6.91 1998 |  UNC Greensboro
2367  Addison Klosterbuer       =  -1.47      160  |   -0.81 2280 |   -0.66 2246 |  -15.23 2502 |  North Dakota
2368  Jolie Mantz               =  -1.48      174  |   -1.38 2673 |   -0.10 1671 |  -12.42 2363 |  South Alabama
2369  Liana Salamone            =  -1.48      287  |   -1.02 2432 |   -0.46 2048 |  -10.74 2261 |  Central Conn. St.
2370  Emma Kirby                =  -1.48      226  |   -1.12 2506 |   -0.36 1949 |  -10.96 2270 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Kaila Francis             =  -1.48      126  |   -1.65 2835 |   +0.17 1362 |  -12.08 2338 |  Colgate
2372  Autumn Simon              =  -1.48      131  |   -1.67 2844 |   +0.19 1350 |  -24.31 2847 |  Delaware St.
2373  Janette Aarnio            =  -1.49      325  |   +0.33 1211 |   -1.82 2924 |  -14.30 2448 |  UTRGV
2374  Shariah Baynes            =  -1.49      199  |   -0.93 2364 |   -0.56 2153 |   +0.68 1402 |  UMBC
2375  Hildur Gunnsteinsdóttir   =  -1.49      185  |   -0.73 2209 |   -0.77 2338 |  -10.65 2258 |  Boston U.
2376  Yolanda Floyd             =  -1.49      204  |   -0.56 2058 |   -0.93 2470 |  -16.57 2560 |  Presbyterian
2377  Kendall Lacoste           =  -1.49      116  |   -0.93 2368 |   -0.57 2154 |  -17.90 2613 |  West Florida
2378  Leyla Minor               =  -1.50      216  |   -1.18 2543 |   -0.32 1912 |   -6.67 1976 |  UNC Greensboro
2379  Breayah Jefferson         =  -1.50      118  |   -0.43 1929 |   -1.07 2583 |  -24.05 2838 |  Morehead St.
2380  Hillary Offing            =  -1.50      141  |   -0.41 1911 |   -1.09 2593 |  -12.15 2344 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Anna Lassan               =  -1.50      110  |   -1.20 2550 |   -0.31 1897 |  -14.18 2440 |  Detroit Mercy
2382  Da'Naya Ross              =  -1.50      313  |   +0.59 1028 |   -2.09 2994 |  -17.48 2590 |  Grambling
2383  Kayla Stidham             =  -1.51      119  |   -0.87 2319 |   -0.65 2236 |   -5.65 1908 |  Bowling Green
2384  Laniah Davis              =  -1.51      133  |   -1.24 2590 |   -0.27 1848 |  -11.44 2301 |  NIU
2385  Diana Szakolczi           =  -1.52      197  |   -0.88 2322 |   -0.64 2225 |  -23.74 2824 |  Southeastern La.
2386  Jazlyn Powell             =  -1.52       88  |   -0.63 2118 |   -0.88 2434 |  -21.45 2761 |  Lindenwood
2387  Anyra Wilson              =  -1.52      285  |   -1.08 2469 |   -0.44 2030 |   -4.83 1848 |  Nicholls
2388  Evelyn Freeman            =  -1.52      176  |   -0.41 1909 |   -1.10 2606 |  -10.77 2262 |  Tennessee Tech
2389  Katie Duncan              =  -1.52      184  |   -0.68 2163 |   -0.84 2395 |  -11.14 2281 |  New Mexico
2390  Tasha Chudy               =  -1.52      163  |   +0.23 1299 |   -1.76 2909 |  -14.08 2434 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Meioshe Mason             =  -1.52      160  |   -0.18 1670 |   -1.34 2737 |  -19.87 2709 |  Eastern Ill.
2392  Amany Lopez               =  -1.53      130  |   -1.56 2790 |   +0.04 1506 |  -17.53 2595 |  UNC Asheville
2393  Paris Bass                =  -1.53      112  |   -1.75 2876 |   +0.22 1310 |  -20.76 2736 |  Chicago St.
2394  Mariah Knight             =  -1.53      129  |   -0.91 2352 |   -0.61 2199 |  -26.62 2923 |  Georgia St.
2395  Monica Williams           =  -1.53      160  |   -2.41 3037 |   +0.88  708 |   -8.98 2153 |  Ohio
2396  Morane Dossou             =  -1.53      175  |   -0.19 1680 |   -1.34 2735 |   -6.60 1971 |  UT Arlington
2397  Maci Rhoades              =  -1.53      172  |   -0.79 2259 |   -0.75 2322 |  -15.36 2509 |  Valparaiso
2398  Kylie Morris              =  -1.53      155  |   -0.79 2264 |   -0.74 2318 |  -14.99 2491 |  LIU
2399  Summer Faleafa            =  -1.53      226  |   -1.54 2777 |   +0.00 1549 |  -10.09 2221 |  ULM
2400  Makayla Minshall          =  -1.54      162  |   -0.56 2053 |   -0.98 2518 |  -18.23 2631 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Carlotta Cocuzza          =  -1.54      163  |   -0.61 2100 |   -0.93 2471 |   -9.78 2201 |  CSUN
2402  Ella Averill              =  -1.54      161  |   -1.59 2810 |   +0.04 1500 |   -6.81 1992 |  Fordham
2403  Chelsea Dike              =  -1.54       83  |   -0.96 2392 |   -0.58 2167 |  -18.40 2635 |  East Carolina
2404  Kennedi Alexander         =  -1.55      205  |   -0.26 1750 |   -1.29 2713 |  -12.80 2380 |  Lamar University
2405  Graecyn Parahi            =  -1.55      205  |   -1.20 2553 |   -0.35 1939 |  -14.93 2488 |  UC Riverside
2406  Savannah Stoker           =  -1.55      222  |   +0.67  961 |   -2.23 3016 |  -14.93 2489 |  Utah Tech
2407  Meg Lucas                 =  -1.56      328  |   -0.60 2092 |   -0.95 2488 |   -8.77 2135 |  Buffalo
2408  Valerie Norwood           =  -1.56      114  |   -1.29 2614 |   -0.27 1849 |  -13.43 2410 |  New Mexico
2409  Brenae Jones-Grant        =  -1.56      175  |   -1.55 2781 |   -0.01 1566 |  -14.47 2461 |  Queens (NC)
2410  Norah Moo                 =  -1.56      228  |   -0.77 2243 |   -0.79 2354 |   -8.93 2149 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  NiYonna Asbelle           =  -1.56      282  |   -1.03 2438 |   -0.54 2120 |  -15.63 2517 |  UNC Asheville
2412  Lisa Thompson             =  -1.57      210  |   -0.45 1943 |   -1.12 2616 |  -17.25 2584 |  Utah St.
2413  Lea Vukic                 =  -1.57      181  |   -2.04 2962 |   +0.47 1077 |   -4.82 1846 |  Yale
2414  Klea Kaci                 =  -1.57      102  |   -1.33 2641 |   -0.24 1823 |  -13.11 2395 |  Wichita St.
2415  Jesstynie Scott           =  -1.57      215  |   -1.16 2532 |   -0.41 2005 |   -9.14 2167 |  Longwood
2416  Amerie Flowers            =  -1.58      159  |   -0.60 2095 |   -0.97 2508 |   -6.04 1938 |  Indiana St.
2417  Avery Knapp               =  -1.58      100  |   -0.98 2406 |   -0.60 2186 |  -26.22 2914 |  Cal Poly
2418  Ashari Cassell            =  -1.58      148  |   -0.48 1976 |   -1.09 2597 |  -11.04 2277 |  Cal St. Fullerton
2419  Molly Joyce               =  -1.58      296  |   -1.21 2555 |   -0.37 1965 |   +0.51 1420 |  South Dakota
2420  Desi Taylor               =  -1.58      204  |   -1.02 2431 |   -0.56 2151 |  -20.44 2729 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Carley Voce               =  -1.59       95  |   -1.38 2676 |   -0.20 1780 |  -17.84 2612 |  Lafayette
2422  Anise Geiger              =  -1.59      133  |   +0.68  951 |   -2.27 3021 |  -30.48 2988 |  Delaware St.
2423  Grecia Ferrer Leal        =  -1.59      266  |   -2.25 3015 |   +0.67  882 |   -5.59 1902 |  FIU
2424  Ana Zesati                =  -1.59      178  |   -0.60 2086 |   -0.99 2525 |  -10.19 2229 |  Manhattan
2425  Ashley Buragas            =  -1.59      223  |   -0.64 2123 |   -0.95 2479 |  -15.23 2501 |  Le Moyne
2426  Kailey Starks             =  -1.59      200  |   -0.45 1950 |   -1.14 2628 |   -7.73 2052 |  Western Mich.
2427  Jovana Spasovski          =  -1.59      118  |   -1.56 2787 |   -0.04 1594 |  -19.61 2693 |  Tarleton St.
2428  Laynee Torres-Kahapea     =  -1.59      298  |   -0.88 2326 |   -0.71 2286 |  -15.79 2522 |  Portland St.
2429  Lana Korićanac            =  -1.60      102  |   -0.89 2329 |   -0.71 2285 |  -19.75 2701 |  Eastern Ill.
2430  Maleyni Tolliver          =  -1.60      162  |   -0.59 2079 |   -1.01 2539 |  -17.58 2600 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Gia Powell                =  -1.60      264  |   -1.11 2496 |   -0.49 2069 |   -6.64 1974 |  Brown
2432  Audrey Chen               =  -1.60      196  |   -0.62 2111 |   -0.97 2512 |  -10.00 2215 |  Cornell
2433  Na-kyah Williams          =  -1.60      188  |   -1.95 2937 |   +0.35 1187 |  -13.11 2394 |  Central Conn. St.
2434  Presly Samz               =  -1.60      138  |   -1.30 2622 |   -0.30 1894 |  -18.85 2661 |  Lipscomb
2435  Mani Piljevic             =  -1.60      222  |   -0.89 2332 |   -0.71 2287 |   -9.01 2156 |  Fla. Atlantic
2436  Ari Mason                 =  -1.60       97  |   -1.09 2477 |   -0.51 2095 |  -23.80 2829 |  LSU New Orleans
2437  Kristina Rakotobe         =  -1.60      201  |   -0.97 2394 |   -0.63 2218 |   -7.38 2035 |  UNC Greensboro
2438  Lilly Amor                =  -1.60      235  |   +0.73  914 |   -2.34 3033 |   -2.72 1684 |  San Diego
2439  Mya Cotto                 =  -1.60      252  |   -1.63 2824 |   +0.03 1513 |  -13.48 2414 |  Little Rock
2440  Jenna Van Schaik          =  -1.61       82  |   -0.82 2284 |   -0.79 2350 |   -1.91 1620 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ysabella Von Seipler      =  -1.61      121  |   -0.52 2015 |   -1.09 2595 |  -27.79 2948 |  Cal Poly
2442  Macy Wike                 =  -1.61      102  |   -0.02 1526 |   -1.60 2860 |   -8.42 2108 |  USC Upstate
2443  Alexica Murphy            =  -1.61      177  |   -0.35 1846 |   -1.26 2695 |  -10.45 2244 |  South Carolina St.
2444  Savannah Rowland          =  -1.61      136  |   -1.37 2666 |   -0.25 1827 |  -31.69 3003 |  Bellarmine
2445  Madison Bob               =  -1.62      211  |   -0.26 1745 |   -1.36 2754 |   -3.69 1767 |  George Mason
2446  Peyton Bradley            =  -1.62      186  |   -0.53 2020 |   -1.09 2594 |   -8.03 2074 |  UAB
2447  Lexi Primus               =  -1.62      224  |   -0.35 1843 |   -1.27 2701 |  -16.07 2534 |  Lipscomb
2448  Amarah Streiff            =  -1.62      204  |   -0.63 2115 |   -0.99 2529 |   -9.64 2193 |  Colgate
2449  MG Talle                  =  -1.63      243  |   -1.55 2783 |   -0.08 1644 |   -4.49 1814 |  Dayton
2450  Sidni Middleton           =  -1.63      194  |   -0.92 2356 |   -0.71 2291 |  -16.02 2529 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Sydnie Rodriguez          =  -1.64      230  |   -0.75 2225 |   -0.88 2437 |  -13.04 2393 |  San Jose St.
2452  MADDIE.PENNEY             =  -1.64      194  |   -0.41 1907 |   -1.23 2680 |  -17.96 2618 |  UT Martin
2453  Faith Acker               =  -1.65      116  |   -0.37 1856 |   -1.28 2707 |  -15.24 2504 |  SFA
2454  Caroline Thiel            =  -1.65       83  |   -0.71 2194 |   -0.94 2475 |  -15.05 2494 |  Charlotte
2455  Shaneka Campbell          =  -1.65       91  |   -0.13 1620 |   -1.52 2821 |   -5.65 1910 |  Richmond
2456  Ava Miller                =  -1.65      104  |   -2.16 2999 |   +0.51 1041 |   -7.21 2023 |  South Dakota
2457  Ryan Oldaker              =  -1.65      199  |   -1.52 2760 |   -0.14 1714 |   -9.72 2196 |  Marist
2458  Olivia Grgicevich Lassey  =  -1.65      257  |   -1.14 2523 |   -0.51 2093 |   -8.72 2127 |  Manhattan
2459  Evelini Smith             =  -1.66      145  |   +0.38 1173 |   -2.04 2979 |   -6.35 1959 |  Oregon St.
2460  Anna Hamilton             =  -1.66      198  |   -0.66 2142 |   -1.01 2538 |  -21.45 2760 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Ryiah Wilson              =  -1.67      120  |   -1.53 2767 |   -0.14 1724 |  -11.06 2278 |  Winthrop
2462  Alanah Pooler             =  -1.67      161  |   -0.99 2411 |   -0.68 2262 |  -17.67 2603 |  Alabama St.
2463  Jessica Borders           =  -1.68       98  |   -0.83 2292 |   -0.84 2401 |  -22.39 2786 |  UTRGV
2464  Aaliyah Gayles            =  -1.68      264  |   -0.22 1709 |   -1.46 2799 |  -19.06 2671 |  Utah St.
2465  Kayla Solomon             =  -1.68      236  |   -1.06 2461 |   -0.62 2205 |   -1.91 1621 |  UMass Lowell
2466  Venla Ulander             =  -1.68      167  |   -1.39 2680 |   -0.30 1880 |  -14.88 2482 |  North Ala.
2467  Kamrah Banks              =  -1.68      114  |   -1.74 2870 |   +0.06 1485 |  -22.83 2798 |  Penn St.
2468  Lily Espelet              =  -1.69      210  |   -0.49 1987 |   -1.20 2658 |  -16.95 2574 |  UT Martin
2469  N'Kiyah Burge             =  -1.69      107  |   -0.97 2400 |   -0.71 2293 |  -18.08 2624 |  UIW
2470  Denika Lightbourne        =  -1.69      233  |   -0.58 2075 |   -1.11 2609 |   -9.18 2170 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Maddie Kiper              =  -1.69       89  |   -1.53 2773 |   -0.16 1743 |  -23.29 2812 |  Kent St.
2472  Jordan Meulemans          =  -1.69      300  |   -0.09 1580 |   -1.61 2864 |   -5.32 1878 |  Marquette
2473  Cristina Jones            =  -1.69      322  |   -0.26 1746 |   -1.44 2783 |   -3.51 1751 |  Seattle U
2474  Kaylani Polk              =  -1.70      195  |   -0.74 2218 |   -0.96 2490 |  -16.02 2528 |  UC Riverside
2475  Zoe Guice                 =  -1.70      240  |   -0.49 1990 |   -1.21 2664 |  -18.47 2639 |  Eastern Mich.
2476  Niveya Henley             =  -1.71      145  |   +0.06 1451 |   -1.77 2911 |  -17.72 2605 |  Saint Mary's (CA)
2477  Skylar White              =  -1.71       81  |   -1.23 2578 |   -0.47 2065 |  -31.78 3005 |  Alabama A&M
2478  Lexi Castator             =  -1.71      181  |   -0.67 2160 |   -1.04 2559 |   -5.84 1924 |  USC Upstate
2479  Karson Martin             =  -1.72      349  |   -0.36 1850 |   -1.36 2747 |   -7.48 2040 |  Tennessee Tech
2480  Ava Lamonica              =  -1.72      342  |   -0.92 2360 |   -0.80 2360 |   -9.10 2164 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kimora Berry              =  -1.72      121  |   -0.66 2146 |   -1.06 2575 |  -20.92 2743 |  Niagara
2482  Sini Luukkonen            =  -1.72      238  |   -0.31 1800 |   -1.41 2772 |  -15.62 2516 |  Kent St.
2483  Evangelia Paulk           =  -1.73      102  |   -0.35 1838 |   -1.38 2760 |   -1.19 1575 |  Iowa St.
2484  Kylah Silver              =  -1.73      187  |   -1.21 2562 |   -0.51 2098 |   -7.63 2047 |  Providence
2485  Alexa Hocevar             =  -1.73      243  |   -0.39 1876 |   -1.35 2739 |   -2.79 1691 |  Cleveland St.
2486  Petra Bozan               =  -1.74      272  |   -0.01 1525 |   -1.72 2896 |  -17.08 2576 |  Penn St.
2487  Kenaya Klintman           =  -1.75      255  |   -0.75 2224 |   -0.99 2527 |  -17.76 2607 |  Georgia St.
2488  Kate McGinnis             =  -1.75      155  |   +0.15 1376 |   -1.90 2943 |  -14.16 2438 |  Belmont
2489  Lexi Salazar              =  -1.75      192  |   -0.25 1735 |   -1.50 2817 |   -8.18 2083 |  American
2490  Kyra Taylor               =  -1.75       88  |   -1.73 2864 |   -0.02 1578 |  -13.54 2418 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Paulina Reichenauer       =  -1.75       95  |   -1.10 2487 |   -0.65 2232 |  -19.24 2678 |  Queens (NC)
2492  Emmanuelle Broude         =  -1.76      141  |   -1.40 2689 |   -0.35 1941 |  -14.71 2474 |  Wofford
2493  Dylan Swindle             =  -1.76      239  |   +0.23 1306 |   -1.98 2962 |   -8.05 2077 |  Cal St. Fullerton
2494  Ciniya Moore              =  -1.76      187  |   -0.46 1955 |   -1.30 2717 |   -6.68 1978 |  Yale
2495  Tuana Coskun              =  -1.76      248  |   -1.18 2539 |   -0.58 2169 |   -8.19 2084 |  East Carolina
2496  Arly Zapata               =  -1.76      120  |   -1.04 2445 |   -0.72 2300 |  -25.92 2906 |  Coppin St.
2497  Kendall Sneed             =  -1.77      215  |   -1.00 2417 |   -0.77 2340 |   -9.88 2208 |  East Carolina
2498  Makylah Moore             =  -1.77      288  |   -0.39 1883 |   -1.38 2761 |  -18.88 2663 |  UMES
2499  Maya Summerville          =  -1.78      120  |   -1.74 2871 |   -0.04 1597 |  -10.15 2224 |  Northeastern
2500  Zoe Richardson            =  -1.79      100  |   -1.75 2872 |   -0.04 1601 |  -13.99 2429 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Amber Furch               =  -1.79      113  |   -0.73 2210 |   -1.06 2576 |  -24.77 2863 |  Long Beach St.
2502  Yasmine Djibril           =  -1.79      224  |   -1.91 2926 |   +0.12 1423 |   -9.05 2157 |  Canisius
2503  Monet Witherspoon         =  -1.79       87  |   -1.05 2452 |   -0.74 2314 |  -14.69 2473 |  Brown
2504  Chazlyn Dettor            =  -1.79      158  |   -1.10 2484 |   -0.69 2274 |  -16.57 2559 |  UTRGV
2505  Jayden Terry              =  -1.79      252  |   +0.46 1117 |   -2.25 3018 |  -16.05 2532 |  Wright St.
2506  Devyn Quigley             =  -1.79      296  |   +0.19 1336 |   -1.99 2966 |  -18.10 2626 |  Penn St.
2507  Rebecca Moors             =  -1.80      231  |   -0.34 1829 |   -1.45 2793 |  -11.25 2293 |  Hawaii
2508  Olivia Young              =  -1.80      343  |   -1.72 2858 |   -0.08 1643 |   -5.47 1891 |  Brown
2509  Saniah Tyler              =  -1.80      225  |   -1.70 2851 |   -0.10 1675 |  -14.45 2459 |  Lindenwood
2510  Katie Ledden              =  -1.80       81  |   -1.65 2834 |   -0.15 1736 |  -20.03 2715 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Talia Kemp                =  -1.81      239  |   -0.94 2375 |   -0.86 2418 |  -14.94 2490 |  Little Rock
2512  Katie Criswell            =  -1.81      218  |   -1.06 2458 |   -0.75 2325 |  -13.01 2391 |  Belmont
2513  Rylie Beers               =  -1.81      116  |   -1.62 2822 |   -0.19 1767 |  -19.35 2682 |  Belmont
2514  Danijela Kujovic          =  -1.81      141  |   -0.37 1857 |   -1.44 2786 |  -22.67 2792 |  Long Beach St.
2515  Anistan Leu               =  -1.81      157  |   -1.24 2582 |   -0.57 2161 |  -12.34 2357 |  Omaha
2516  Rosalie Mercille          =  -1.81      287  |   -0.12 1610 |   -1.69 2890 |  -12.09 2339 |  Loyola Chicago
2517  Imani Warren              =  -1.81      224  |   -1.71 2853 |   -0.11 1682 |   -2.08 1636 |  UTEP
2518  Liv Blomkvist             =  -1.82      180  |   -0.90 2338 |   -0.92 2463 |  -16.25 2547 |  Wyoming
2519  Arissa Jenkins            =  -1.82       88  |   -0.71 2195 |   -1.11 2608 |  -19.87 2708 |  Kennesaw St.
2520  Rachel Griffin            =  -1.82      111  |   -1.48 2742 |   -0.34 1930 |  -23.65 2821 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Ana Conde                 =  -1.82      124  |   -0.35 1834 |   -1.48 2808 |  -25.15 2882 |  Denver
2522  Missy Nuku                =  -1.83      196  |   -2.28 3029 |   +0.46 1083 |  -13.66 2422 |  Sacred Heart
2523  Rhianna Battles           =  -1.83      110  |   -1.30 2623 |   -0.53 2113 |  -20.83 2739 |  Jackson St.
2524  Trista Whitney            =  -1.83       96  |   -0.30 1785 |   -1.53 2831 |  -23.33 2813 |  UMES
2525  Braelynn Barnett          =  -1.83      109  |   -1.28 2613 |   -0.55 2135 |   -8.34 2098 |  San Diego
2526  Karris Allen              =  -1.83      262  |   -0.33 1816 |   -1.50 2815 |  -18.49 2641 |  Southeast Mo. St.
2527  Madison Davis             =  -1.83      241  |   -0.34 1827 |   -1.49 2812 |   -9.51 2186 |  Western Ill.
2528  Sophie Chard Peloquin     =  -1.83       84  |   -0.04 1546 |   -1.79 2918 |  -26.61 2920 |  UT Martin
2529  Cici Hernandez            =  -1.84      236  |   -0.24 1729 |   -1.60 2861 |   -8.84 2140 |  Mercyhurst
2530  Alexis Davis              =  -1.84      148  |   -2.12 2983 |   +0.27 1255 |  -17.57 2598 |  Norfolk St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Cece Bonner               =  -1.85      228  |   -0.49 1992 |   -1.35 2745 |  -12.14 2343 |  Oakland
2532  Brooke Murrell            =  -1.85      202  |   -1.24 2589 |   -0.60 2189 |  -21.72 2767 |  Denver
2533  Angie Smith               =  -1.85      205  |   -1.47 2738 |   -0.38 1970 |  -13.90 2425 |  Oakland
2534  Jade Brown                =  -1.85      184  |   -2.20 3009 |   +0.35 1184 |  -10.99 2272 |  Omaha
2535  Nykira Arrington          =  -1.85      115  |   -1.43 2709 |   -0.42 2014 |  -18.79 2655 |  Queens (NC)
2536  Sydney Pettis             =  -1.85       96  |   -1.38 2678 |   -0.47 2060 |  -38.56 3063 |  Texas Southern
2537  Acacia Hayes              =  -1.86      204  |   -1.14 2516 |   -0.72 2298 |  -22.46 2788 |  Utah St.
2538  Ugne Sirtautaite          =  -1.86      214  |   -1.22 2566 |   -0.64 2227 |   -8.01 2072 |  Fordham
2539  Liem Bastekar             =  -1.86       88  |   -1.22 2563 |   -0.64 2229 |  -29.80 2977 |  Niagara
2540  Mya Crawford              =  -1.86      235  |   -1.00 2414 |   -0.87 2420 |  -13.01 2390 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Page Greenburg            =  -1.87      148  |   -0.65 2133 |   -1.21 2672 |   -7.17 2016 |  Robert Morris
2542  Fleur Gamal               =  -1.87      166  |   -1.47 2741 |   -0.39 1987 |  -11.96 2331 |  Colgate
2543  Emily VanTimmeren         =  -1.87      136  |   -1.06 2460 |   -0.81 2374 |  -12.01 2336 |  Western Mich.
2544  Zoe Mesuch                =  -1.87      357  |   +0.14 1387 |   -2.01 2967 |   -7.27 2026 |  Navy
2545  Brooklin Dailey           =  -1.87      231  |   -1.42 2696 |   -0.46 2047 |  -10.43 2241 |  Drake
2546  Nevaeh Williams           =  -1.87      174  |   -1.57 2798 |   -0.30 1887 |  -23.05 2805 |  Central Mich.
2547  Hayley Johnson            =  -1.88       86  |   -1.46 2728 |   -0.42 2013 |  -21.55 2763 |  Wyoming
2548  Alondra Lizama            =  -1.88       90  |   -0.29 1776 |   -1.59 2857 |  -29.34 2971 |  Northern Ariz.
2549  Niylia Wilkins            =  -1.88       95  |   -1.03 2440 |   -0.84 2400 |  -25.14 2881 |  Norfolk St.
2550  Karly Fischer             =  -1.88      196  |   -1.55 2785 |   -0.32 1920 |  -11.18 2284 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Hannah Smith              =  -1.88      224  |   -0.43 1930 |   -1.45 2791 |  -14.05 2433 |  Troy
2552  Ciona Wells               =  -1.88      179  |   -1.91 2928 |   +0.03 1509 |  -16.10 2536 |  North Dakota
2553  Kateri Poole              =  -1.88      151  |   -1.35 2651 |   -0.53 2117 |   +2.97 1214 |  Arkansas
2554  Arlisha Boston            =  -1.88       99  |   -1.18 2542 |   -0.70 2279 |  -18.35 2634 |  Hampton
2555  Bella Edwards             =  -1.88       86  |   -0.69 2169 |   -1.19 2649 |  -20.81 2738 |  Kansas City
2556  Carla Baguda              =  -1.88      113  |   -1.85 2906 |   -0.03 1591 |  -22.47 2789 |  Samford
2557  Madeline Gibbs            =  -1.88      129  |   +0.33 1214 |   -2.21 3015 |   -8.34 2099 |  Eastern Wash.
2558  Hailey Jackson            =  -1.88      228  |   -0.71 2191 |   -1.17 2642 |   -6.42 1964 |  UAB
2559  Madison Johnson           =  -1.89      173  |   -2.08 2970 |   +0.19 1346 |  -19.81 2706 |  CSU Bakersfield
2560  Avani Tella               =  -1.89      138  |   -2.50 3048 |   +0.61  934 |   -6.23 1953 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kamryn Grant              =  -1.89      205  |   -1.35 2653 |   -0.55 2133 |  -16.86 2571 |  Florida A&M
2562  Brenna Rucker             =  -1.90      260  |   -1.69 2848 |   -0.21 1786 |  -14.35 2453 |  Lindenwood
2563  Taliah Martin             =  -1.90       87  |   -1.55 2784 |   -0.35 1936 |  -23.75 2825 |  Troy
2564  Ella Wedin                =  -1.90      145  |   -0.88 2327 |   -1.02 2546 |  -18.90 2664 |  Saint Mary's (CA)
2565  Kennedy Moore             =  -1.91       96  |   -0.95 2383 |   -0.95 2489 |  -22.31 2784 |  Montana
2566  Kennedy Horton            =  -1.91      126  |   -0.39 1878 |   -1.52 2822 |  -23.12 2806 |  UT Martin
2567  Ophir Weintraub           =  -1.91      139  |   -1.66 2843 |   -0.24 1825 |  -25.60 2895 |  FDU
2568  Mydrea Moore              =  -1.91      210  |   -1.65 2831 |   -0.26 1843 |  -16.63 2562 |  CSU Bakersfield
2569  Kailani Merrell           =  -1.91      119  |   -1.75 2874 |   -0.17 1751 |   -8.93 2150 |  George Mason
2570  Kylani Rookstool          =  -1.92      300  |   -0.46 1952 |   -1.46 2801 |  -18.78 2653 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Isis Johnson-Musah        =  -1.92      175  |   -1.07 2464 |   -0.85 2403 |   -9.90 2211 |  Charlotte
2572  Abby Eller                =  -1.92      100  |   -1.50 2752 |   -0.41 2010 |  -17.24 2583 |  Wofford
2573  Senoj Jones               =  -1.92      260  |   -1.97 2942 |   +0.04 1501 |  -13.50 2416 |  Little Rock
2574  Anna Becker               =  -1.93      252  |   -1.33 2646 |   -0.59 2181 |  -10.46 2246 |  Drake
2575  Dylande Innocent          =  -1.93      106  |   -0.13 1616 |   -1.80 2919 |  -23.84 2831 |  Presbyterian
2576  Chrishawn Coleman         =  -1.93      238  |   -0.78 2249 |   -1.15 2634 |  -14.51 2465 |  Kansas City
2577  Megan Campbell            =  -1.93      115  |   +0.09 1420 |   -2.02 2973 |  -16.41 2553 |  Wright St.
2578  Hana Predojevic           =  -1.93      249  |   +0.36 1196 |   -2.29 3025 |  -15.72 2521 |  Campbell
2579  Alahnna Simpson           =  -1.93      154  |   -0.19 1678 |   -1.74 2905 |  -23.85 2832 |  Eastern Ill.
2580  Shayla Cordis             =  -1.94      124  |   -1.14 2520 |   -0.80 2369 |  -25.01 2874 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Keiryn McGuff             =  -1.94       87  |   -0.98 2402 |   -0.96 2498 |   -7.64 2048 |  San Francisco
2582  Makayla Roberson          =  -1.94      238  |   -1.28 2607 |   -0.67 2252 |  -14.37 2454 |  Samford
2583  Dresha Moore              =  -1.94      226  |   -0.89 2330 |   -1.05 2573 |  -16.24 2546 |  CSU Bakersfield
2584  Olivia Johnson            =  -1.95      133  |   -1.65 2836 |   -0.29 1875 |  -19.78 2702 |  UNC Asheville
2585  Lilah Turnbull            =  -1.95      178  |   -2.45 3039 |   +0.50 1050 |  -26.50 2916 |  Central Mich.
2586  Jessica Woods             =  -1.95      297  |   -0.71 2187 |   -1.25 2687 |  -14.03 2431 |  Campbell
2587  Mariah Jones              =  -1.95       96  |   -1.40 2691 |   -0.55 2139 |  -25.98 2908 |  Delaware St.
2588  Zhen Verburgt             =  -1.96      201  |   -1.31 2628 |   -0.65 2242 |  -16.03 2530 |  Ball St.
2589  Samaria Taylor            =  -1.96       94  |   -1.45 2723 |   -0.51 2096 |  -29.30 2969 |  Morehead St.
2590  Kayla Hopson              =  -1.96      234  |   -0.92 2361 |   -1.04 2557 |  -11.80 2323 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Ava Black                 =  -1.96      265  |   -0.72 2200 |   -1.24 2684 |  -16.80 2568 |  Penn St.
2592  Raimi McCrary             =  -1.96       84  |   +0.17 1359 |   -2.13 3001 |   -9.49 2184 |  Abilene Christian
2593  Sol Depetris              =  -1.96      138  |   -0.16 1652 |   -1.80 2920 |   -9.29 2177 |  Bowling Green
2594  Paige Lofing              =  -1.96      166  |   -0.60 2087 |   -1.36 2753 |  -13.78 2423 |  Montana
2595  Shaila Forman             =  -1.97      220  |   -0.81 2277 |   -1.15 2635 |  -16.11 2537 |  Lamar University
2596  Hannah Richardson         =  -1.97      110  |   -0.44 1936 |   -1.53 2829 |  -23.87 2833 |  Lipscomb
2597  Anna Rodgers              =  -1.97      178  |   -1.35 2656 |   -0.62 2200 |  -28.37 2955 |  Bellarmine
2598  Ebba Zalamans             =  -1.97      162  |   -0.76 2231 |   -1.21 2668 |  -18.63 2645 |  West Florida
2599  Kelsey Langston           =  -1.97      230  |   -2.19 3008 |   +0.22 1316 |  -11.71 2320 |  Cornell
2600  Lila Posthuma             =  -1.98      204  |   -0.78 2247 |   -1.20 2661 |   -7.44 2038 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  London Gamble             =  -1.98      194  |   -1.29 2617 |   -0.69 2268 |  -16.79 2567 |  UC Riverside
2602  Azjah Reeves              =  -1.98      175  |   -0.87 2321 |   -1.11 2607 |  -19.87 2707 |  Presbyterian
2603  Maddie Vejsicky           =  -1.98      193  |   -0.98 2404 |   -1.00 2532 |  -13.46 2413 |  Valparaiso
2604  Londyn Walker             =  -1.98      186  |   -1.35 2654 |   -0.63 2215 |  -18.94 2668 |  Alabama St.
2605  Amaris Timmons            =  -1.98       97  |   -1.25 2598 |   -0.73 2303 |  -14.28 2446 |  Purdue Fort Wayne
2606  Audia Young               =  -1.98       86  |   -0.45 1948 |   -1.53 2834 |  -19.17 2675 |  Charlotte
2607  Sara Menendez             =  -1.98      102  |   -0.65 2125 |   -1.34 2736 |  -22.83 2799 |  Gardner-Webb
2608  Ana Oliveira Dias         =  -1.99      166  |   -0.35 1842 |   -1.63 2875 |  -21.72 2768 |  Georgia St.
2609  Dalanna Carter            =  -1.99      289  |   -0.47 1960 |   -1.52 2824 |   -8.65 2123 |  Old Dominion
2610  Jah'Naesia Spiers         =  -1.99       81  |   -1.46 2730 |   -0.53 2115 |  -18.85 2660 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Amaya Harris              =  -1.99      227  |   -1.06 2457 |   -0.93 2469 |  -24.40 2850 |  N.C. Central
2612  Jesslynn Jalomo           =  -1.99      164  |   -0.94 2373 |   -1.05 2568 |  -14.86 2481 |  UTRGV
2613  Payton Dunbar             =  -1.99      192  |   -0.32 1808 |   -1.67 2886 |  -10.46 2245 |  Providence
2614  Kyla Hayes                =  -1.99      207  |   +0.02 1492 |   -2.01 2971 |   -4.67 1830 |  St. Bonaventure
2615  Reneyia Pickering         =  -1.99      223  |   -0.56 2062 |   -1.43 2781 |  -11.21 2288 |  Lafayette
2616  Lanae Riley               =  -2.00      269  |   -0.26 1748 |   -1.73 2902 |  -15.97 2527 |  Morehead St.
2617  Brooke Paquette           =  -2.00      247  |   -1.09 2475 |   -0.91 2454 |  -18.59 2644 |  Stonehill
2618  Kailani Lindsey           =  -2.00      173  |   -1.13 2512 |   -0.87 2422 |   -7.20 2022 |  Eastern Ky.
2619  Janavia Gage              =  -2.01      118  |   -1.95 2939 |   -0.06 1629 |  -14.20 2441 |  Charlotte
2620  Yasmeen Brightwell        =  -2.01      119  |   -1.00 2416 |   -1.02 2545 |  -24.09 2839 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Charlese McClendon        =  -2.02      167  |   -1.31 2631 |   -0.71 2290 |  -19.65 2694 |  Alabama St.
2622  Riley Rismiller           =  -2.03      181  |   -1.29 2616 |   -0.74 2312 |  -20.08 2718 |  Kent St.
2623  Jarius Powers             =  -2.03      211  |   -1.90 2924 |   -0.12 1696 |  -14.61 2468 |  Lindenwood
2624  Ashley Childers           =  -2.03      175  |   -0.96 2385 |   -1.07 2582 |  -11.09 2279 |  Cornell
2625  Ava Sollenne              =  -2.03      103  |   -1.18 2544 |   -0.85 2408 |  -17.52 2594 |  Quinnipiac
2626  Paula Acin                =  -2.03      126  |   -2.05 2966 |   +0.02 1534 |  -12.74 2375 |  FIU
2627  Natiah Nelson             =  -2.03      218  |   -1.53 2771 |   -0.50 2088 |   -8.33 2097 |  Toledo
2628  Julia Webster             =  -2.04      178  |   -1.25 2596 |   -0.79 2348 |  -20.31 2723 |  Stonehill
2629  Claudia Crespo Sanchez    =  -2.04      161  |   -1.20 2551 |   -0.84 2399 |  -25.50 2893 |  Merrimack
2630  Ane Valle                 =  -2.04      260  |   -1.66 2838 |   -0.38 1977 |  -12.45 2365 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Anna Campanelli           =  -2.04      153  |   -2.01 2953 |   -0.04 1596 |  -21.51 2762 |  Kent St.
2632  Elliott Jessup            =  -2.05      130  |   -1.38 2677 |   -0.66 2250 |  -20.39 2726 |  Alabama St.
2633  Jalei Pillow              =  -2.05      196  |   -0.19 1676 |   -1.86 2935 |  -12.89 2382 |  FGCU
2634  Sidney Smith              =  -2.05      128  |   -0.25 1739 |   -1.80 2921 |  -16.16 2540 |  Elon
2635  Naima Diawara             =  -2.05      228  |   -0.59 2084 |   -1.46 2796 |   -8.90 2147 |  Detroit Mercy
2636  Stephanie Utomi           =  -2.06      246  |   -1.30 2621 |   -0.76 2333 |   -8.32 2096 |  Detroit Mercy
2637  Shun'teria Anumele        =  -2.06      117  |   -1.33 2643 |   -0.73 2309 |  -24.64 2855 |  Alabama A&M
2638  Hannah Wallace            =  -2.07      127  |   -1.43 2707 |   -0.65 2233 |  -16.69 2565 |  Sam Houston
2639  Jasmine Perry             =  -2.07      186  |   -0.23 1719 |   -1.84 2930 |  -15.23 2503 |  Loyola Chicago
2640  Laura Vera Ramirez        =  -2.07      288  |   -1.39 2684 |   -0.68 2264 |   -9.86 2205 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Kimora Fagan              =  -2.08       91  |   -0.35 1837 |   -1.73 2898 |  -21.20 2754 |  Kansas City
2642  Wesleigh Fergsuon         =  -2.08      122  |   -0.73 2208 |   -1.35 2744 |  -25.97 2907 |  Mount St. Mary's
2643  Giselle Dogan             =  -2.08      109  |   -0.79 2263 |   -1.29 2715 |  -15.27 2505 |  SIUE
2644  Saoirse Smart             =  -2.08       99  |   -1.41 2694 |   -0.67 2257 |  -25.38 2892 |  Presbyterian
2645  Aaliyah Broadus           =  -2.09      160  |   -1.19 2548 |   -0.90 2450 |  -11.21 2287 |  Wichita St.
2646  Lauren Gerken             =  -2.09      275  |   -0.72 2198 |   -1.38 2759 |   -3.39 1734 |  Bowling Green
2647  Kenedie Haruna            =  -2.09      196  |   -1.42 2698 |   -0.68 2258 |  -19.75 2700 |  Niagara
2648  Kamryn McLaurin           =  -2.09      200  |   -1.73 2863 |   -0.36 1956 |  -19.26 2680 |  UTRGV
2649  Terren Coffil             =  -2.10      283  |   -0.45 1941 |   -1.65 2879 |  -13.29 2405 |  South Alabama
2650  Jaela Smith               =  -2.10      133  |   -1.02 2430 |   -1.08 2585 |  -29.57 2974 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Josefine Enander          =  -2.10      157  |   -1.13 2511 |   -0.97 2501 |  -14.88 2484 |  McNeese
2652  Mylee Stiefel             =  -2.10      124  |   -1.30 2626 |   -0.80 2365 |  -18.75 2651 |  Western Ill.
2653  Sumer Lee                 =  -2.10      168  |   -0.91 2346 |   -1.19 2656 |  -22.88 2801 |  Cal Poly
2654  London Harris             =  -2.10      145  |   -1.22 2573 |   -0.88 2432 |  -17.98 2619 |  North Dakota
2655  Gemma Wichmann            =  -2.11      207  |   -1.63 2823 |   -0.48 2067 |  -14.74 2476 |  Loyola Chicago
2656  Maya Zilbershlag          =  -2.11      123  |   -1.10 2482 |   -1.01 2542 |   -7.05 2010 |  Purdue
2657  Jayden Sonnenberg         =  -2.11       90  |   -1.02 2429 |   -1.09 2596 |  -24.80 2866 |  North Dakota
2658  Claire Gregwer            =  -2.11      322  |   -0.66 2143 |   -1.46 2797 |   -5.32 1877 |  Purdue Fort Wayne
2659  Nandinkhusel Nyamjav      =  -2.12      247  |   -0.12 1605 |   -2.01 2968 |  -17.99 2621 |  Tennessee St.
2660  Jana Nogues               =  -2.13      277  |   -1.39 2681 |   -0.74 2315 |  -11.64 2313 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Ava Thomas                =  -2.13      199  |   -0.55 2036 |   -1.58 2855 |  -13.50 2415 |  Quinnipiac
2662  Gianna Nichols            =  -2.13      254  |   -0.32 1807 |   -1.81 2922 |  -16.39 2552 |  Le Moyne
2663  Ashantay Noble            =  -2.13      193  |   -2.19 3007 |   +0.05 1493 |  -17.50 2592 |  Queens (NC)
2664  Charlotte Adams-Lopez     =  -2.13      287  |   -0.59 2077 |   -1.55 2841 |   -6.88 1995 |  Brown
2665  Kamora Morgan             =  -2.14      222  |   -1.11 2498 |   -1.02 2552 |  -17.78 2609 |  Morehead St.
2666  Kristen Johnson           =  -2.14      183  |   -0.89 2331 |   -1.25 2688 |  -18.80 2657 |  Florida A&M
2667  Madison Bush-Lewis        =  -2.15      218  |   -2.47 3043 |   +0.33 1210 |   -7.65 2049 |  Winthrop
2668  Skyla Mastronardi         =  -2.15      127  |   -1.27 2604 |   -0.88 2431 |  -10.04 2217 |  William & Mary
2669  Merit Innocent            =  -2.15      230  |   -0.12 1608 |   -2.03 2977 |  -28.17 2953 |  Morgan St.
2670  Aaliyah Grant             =  -2.15      240  |   -1.83 2901 |   -0.32 1917 |  -26.67 2924 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Susan Fahnbulleh          =  -2.15      166  |   -1.29 2619 |   -0.86 2414 |  -29.02 2964 |  Southeastern La.
2672  Yazmin Edwards            =  -2.15      127  |   -2.00 2950 |   -0.15 1738 |  -11.17 2282 |  UMass Lowell
2673  Draya Wacker              =  -2.16      111  |   -0.27 1757 |   -1.88 2941 |  -11.59 2309 |  Weber St.
2674  Gentry Baldwin            =  -2.16      320  |   -0.54 2035 |   -1.61 2866 |  -20.19 2721 |  Oral Roberts
2675  Riley Talbert             =  -2.16      214  |   -0.50 1998 |   -1.65 2882 |  -15.57 2514 |  Kennesaw St.
2676  Kyera Thornsbury          =  -2.16      201  |   -0.61 2103 |   -1.55 2840 |  -12.78 2377 |  Jacksonville St.
2677  Teresa Kiewiet            =  -2.16      170  |   -1.63 2825 |   -0.53 2112 |  -15.21 2498 |  Lafayette
2678  Alyssa Bowen              =  -2.16      143  |   -0.66 2147 |   -1.50 2818 |  -19.60 2692 |  Utah Tech
2679  Mathis Dritz              =  -2.16       85  |   -1.24 2585 |   -0.92 2465 |  -16.03 2531 |  Columbia
2680  Ava Stoller               =  -2.17      322  |   -0.90 2341 |   -1.27 2699 |  -19.50 2689 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Voldie Basana             =  -2.17      128  |   -1.99 2948 |   -0.18 1766 |  -15.52 2513 |  Providence
2682  Jayla Koser               =  -2.17      213  |   -1.12 2504 |   -1.06 2574 |  -25.78 2899 |  Mount St. Mary's
2683  Zala Srot                 =  -2.18      214  |   -0.83 2296 |   -1.34 2738 |   -9.64 2194 |  Fordham
2684  Jordyn Coleman            =  -2.18      112  |   -1.44 2715 |   -0.74 2316 |  -18.81 2658 |  Delaware
2685  Frode Flos van der Schans =  -2.18      109  |   -1.90 2922 |   -0.28 1863 |  -18.87 2662 |  FIU
2686  Laura Di Stefano          =  -2.18      132  |   -2.02 2955 |   -0.16 1747 |   +2.16 1280 |  Tulsa
2687  Madison Watts             =  -2.18      195  |   -1.58 2808 |   -0.60 2184 |  -24.37 2849 |  Northern Ariz.
2688  Nisaa Muhammad            =  -2.18      100  |   -1.57 2794 |   -0.61 2198 |  -14.63 2469 |  UT Arlington
2689  Corniya Clay              =  -2.18      183  |   -1.20 2552 |   -0.99 2522 |  -11.24 2292 |  Canisius
2690  Kyra Webb                 =  -2.18      152  |   -1.87 2912 |   -0.32 1909 |  -12.42 2361 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Meja Jägerskog            =  -2.19      101  |   +0.01 1500 |   -2.20 3011 |  -12.82 2381 |  Vermont
2692  Mecca Alexander           =  -2.19      109  |   -0.92 2359 |   -1.27 2705 |  -28.12 2952 |  Cal Poly
2693  Asiah Baxter              =  -2.20      160  |   -1.28 2611 |   -0.92 2459 |  -12.66 2373 |  Ohio
2694  Falon Bedke               =  -2.20       81  |   -2.54 3053 |   +0.34 1193 |   -9.11 2165 |  Chattanooga
2695  Nalah Smith               =  -2.20      176  |   -2.26 3020 |   +0.06 1487 |  -12.91 2385 |  Brown
2696  Kaliya Perry              =  -2.20      266  |   -0.92 2357 |   -1.28 2711 |  -20.96 2745 |  UMES
2697  Cadence Dykstra           =  -2.20      277  |   -2.14 2989 |   -0.06 1632 |  -14.58 2467 |  Lindenwood
2698  Delora Pricop             =  -2.21       97  |   -0.79 2267 |   -1.41 2775 |  -36.13 3053 |  Northwestern St.
2699  Sophie Alexander          =  -2.21       91  |   -1.85 2907 |   -0.36 1955 |  -13.25 2403 |  Bowling Green
2700  Nyodie Guerard            =  -2.21      234  |   -2.21 3011 |   -0.00 1552 |  -24.94 2869 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kendall Dykstra           =  -2.21      166  |   -1.03 2437 |   -1.19 2647 |  -19.12 2672 |  Utah Tech
2702  Arene Iyekekpolor         =  -2.22      110  |   -1.17 2536 |   -1.05 2566 |  -30.78 2990 |  Alcorn
2703  Persais Williams          =  -2.22      182  |   -1.46 2726 |   -0.77 2339 |  -20.49 2730 |  Florida A&M
2704  Mason Borcherding         =  -2.22      119  |   -1.25 2597 |   -0.97 2502 |  -11.39 2298 |  Boise St.
2705  Emma Dasovich             =  -2.23      192  |   -1.28 2608 |   -0.95 2483 |  -25.06 2877 |  Northern Ariz.
2706  Ashanti Dias              =  -2.23      163  |   -1.22 2568 |   -1.01 2543 |  -23.83 2830 |  Long Beach St.
2707  Mia Jordan                =  -2.24      167  |   -1.81 2893 |   -0.43 2021 |  -13.17 2400 |  Fla. Atlantic
2708  Maren McKenna             =  -2.24       90  |   -1.60 2817 |   -0.64 2220 |  -19.13 2673 |  Utah Valley
2709  Mariah Hardy              =  -2.24      154  |   -1.57 2793 |   -0.67 2256 |  -10.85 2267 |  Bucknell
2710  Mireia Mustaros           =  -2.25      234  |   -1.04 2443 |   -1.21 2667 |  -19.88 2712 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Tanavia Turpin            =  -2.25      276  |   -1.74 2868 |   -0.51 2090 |  -12.07 2337 |  New Haven
2712  Claudia Marina Gonzalez   =  -2.25      218  |   -0.92 2358 |   -1.33 2730 |  -20.79 2737 |  Merrimack
2713  Nyah Hardy                =  -2.25      131  |   -1.91 2929 |   -0.34 1926 |  -25.82 2900 |  Eastern Ill.
2714  Lina Fimbo                =  -2.25      222  |   -1.23 2575 |   -1.02 2548 |  -19.43 2684 |  UTRGV
2715  Mariah Reed-Jones         =  -2.26      139  |   -1.44 2717 |   -0.82 2385 |  -25.84 2903 |  Mississippi Val.
2716  Kayla Sullivan            =  -2.26       96  |   -0.72 2205 |   -1.54 2839 |  -23.75 2826 |  Kennesaw St.
2717  Sumayah McIntosh          =  -2.27      116  |   -2.05 2967 |   -0.21 1794 |  -24.01 2837 |  Alabama A&M
2718  Miracle Akpotayobo        =  -2.27       87  |   -1.72 2859 |   -0.55 2134 |  -31.22 2996 |  Alabama A&M
2719  Kate Donovan              =  -2.27      195  |   -1.35 2657 |   -0.92 2462 |   -4.65 1828 |  NJIT
2720  Kendal Robinson           =  -2.28      145  |   -1.21 2559 |   -1.07 2580 |  -12.14 2342 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Genesis Harris            =  -2.28      159  |   -2.09 2974 |   -0.20 1775 |  -20.62 2733 |  Tennessee St.
2722  McKayla Miller            =  -2.29      251  |   -1.23 2579 |   -1.05 2569 |  -17.70 2604 |  Lipscomb
2723  Rayne Durant              =  -2.29      233  |   -1.33 2645 |   -0.95 2486 |   -7.89 2067 |  Howard
2724  Comari Mitchell           =  -2.29      132  |   -2.50 3049 |   +0.21 1323 |  -12.33 2356 |  Hofstra
2725  TRINITY.BUTLER            =  -2.29      158  |   -1.09 2479 |   -1.20 2659 |  -11.30 2296 |  South Carolina St.
2726  Jayda Maves               =  -2.29      227  |   -1.82 2896 |   -0.47 2062 |  -16.29 2548 |  North Dakota
2727  Chasity Wilson            =  -2.29      191  |   -1.41 2695 |   -0.88 2433 |  -25.18 2885 |  UMES
2728  Ryan Davis                =  -2.29      164  |   -0.94 2372 |   -1.36 2748 |  -19.38 2683 |  Queens (NC)
2729  Alexa Washington          =  -2.30      212  |   -1.30 2625 |   -0.99 2524 |   -7.98 2071 |  North Florida
2730  Kyleigh Brown             =  -2.30      326  |   -0.39 1885 |   -1.90 2944 |  -17.17 2580 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Jakyra Jackson            =  -2.30      208  |   -0.83 2289 |   -1.47 2805 |  -24.18 2844 |  Ark.-Pine Bluff
2732  Dezuray McGill            =  -2.30      157  |   -1.68 2847 |   -0.62 2202 |  -12.22 2347 |  North Florida
2733  Jawelle Daquin            =  -2.30      141  |   -1.71 2855 |   -0.59 2176 |  -30.12 2984 |  Central Mich.
2734  Sophie Buzzard            =  -2.31      236  |   -1.21 2557 |   -1.10 2598 |   -5.23 1871 |  Seattle U
2735  Aliyah Collins            =  -2.31      256  |   -0.85 2307 |   -1.46 2795 |  -24.66 2858 |  Southeastern La.
2736  Kyori Lloyd               =  -2.31      113  |   -1.51 2758 |   -0.80 2366 |  -23.26 2811 |  UC Riverside
2737  Simone Pugh-Greaves       =  -2.31       89  |   -2.15 2997 |   -0.16 1741 |  -25.33 2890 |  New Haven
2738  Celina Vilcinskas         =  -2.31      171  |   -2.47 3044 |   +0.16 1385 |  -26.14 2912 |  Charleston So.
2739  Taniya Lawson             =  -2.31      168  |   -1.80 2890 |   -0.51 2099 |  -33.87 3025 |  Southern U.
2740  Kaitlyn Adams             =  -2.32      214  |   -1.44 2714 |   -0.89 2438 |  -34.21 3033 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Avery Simmons             =  -2.32      105  |   -0.76 2228 |   -1.57 2846 |  -14.33 2450 |  Loyola Maryland
2742  Avril Smith               =  -2.33      241  |   -0.30 1786 |   -2.03 2976 |  -11.63 2312 |  Omaha
2743  Erica Hall                =  -2.33      225  |   -0.41 1910 |   -1.92 2947 |  -12.95 2386 |  Mercyhurst
2744  Eszter Turi               =  -2.33       98  |   -1.40 2686 |   -0.94 2476 |  -35.42 3043 |  Saint Peter's
2745  Danyelle London           =  -2.34       88  |   -1.31 2629 |   -1.03 2554 |   -9.34 2180 |  UIC
2746  Haley Poser               =  -2.34      250  |   -1.22 2571 |   -1.12 2614 |  -12.11 2340 |  Lafayette
2747  Sille-Liis Mölder         =  -2.35      152  |   -1.56 2789 |   -0.79 2351 |  -17.92 2616 |  A&M-Corpus Christi
2748  Dianna Blake              =  -2.35      169  |   -1.79 2886 |   -0.56 2146 |  -35.00 3042 |  N.C. Central
2749  Dariasia Pitts            =  -2.35      192  |   -2.51 3051 |   +0.16 1379 |  -19.19 2676 |  UNC Asheville
2750  Haylie Adamski            =  -2.35      271  |   -1.78 2882 |   -0.57 2160 |  -11.98 2332 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jaida Cameron             =  -2.35      180  |   -1.07 2463 |   -1.28 2709 |  -22.67 2793 |  UMES
2752  Ava Smith                 =  -2.35      204  |   -0.97 2395 |   -1.38 2763 |  -17.48 2591 |  Utah Tech
2753  Kailey Kalet              =  -2.35      171  |   -0.98 2407 |   -1.37 2755 |   -8.76 2133 |  Loyola Maryland
2754  Olivia Alvarez            =  -2.36      328  |   -0.97 2398 |   -1.38 2762 |   -9.23 2173 |  Maine
2755  Lily Esparza              =  -2.36       91  |   -0.85 2311 |   -1.50 2819 |  -33.89 3027 |  Denver
2756  Simone Lewis              =  -2.36      118  |   -1.05 2447 |   -1.31 2723 |  -19.15 2674 |  Holy Cross
2757  Jaida Helm                =  -2.36      193  |   -1.22 2570 |   -1.14 2626 |  -24.66 2859 |  Delaware St.
2758  Heidi Smith               =  -2.37      316  |   -1.52 2764 |   -0.85 2406 |  -15.41 2510 |  Morehead St.
2759  Irene Asensio Mañosa      =  -2.37      116  |   -1.46 2727 |   -0.91 2453 |  -17.59 2601 |  Ohio
2760  Dalayja Hurt-Floyd        =  -2.38      147  |   -1.59 2813 |   -0.79 2349 |  -37.97 3059 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Liz Udeze                 =  -2.38      138  |   -0.10 1592 |   -2.29 3023 |  -17.37 2587 |  Hawaii
2762  Sana'a Garrett            =  -2.39      183  |   -1.38 2672 |   -1.01 2540 |  -19.94 2714 |  Norfolk St.
2763  Yonta Vaughn              =  -2.40      280  |   -0.53 2024 |   -1.87 2940 |  -29.09 2965 |  Morgan St.
2764  Tyla Heard                =  -2.40      284  |   -1.53 2775 |   -0.87 2424 |  -15.46 2512 |  Akron
2765  Elle Snyder               =  -2.41      253  |   -2.32 3032 |   -0.09 1663 |  -12.21 2346 |  Quinnipiac
2766  Abby Price                =  -2.41      169  |   -1.37 2669 |   -1.04 2562 |  -16.24 2545 |  Maine
2767  Faye Williams             =  -2.42      184  |   -1.61 2818 |   -0.80 2370 |  -25.90 2904 |  Southeast Mo. St.
2768  Mercy Lasu                =  -2.42       92  |   -1.87 2913 |   -0.55 2137 |  -42.24 3086 |  Morgan St.
2769  Samari Taylor             =  -2.43      256  |   -1.16 2531 |   -1.27 2700 |  -24.79 2865 |  Coppin St.
2770  Chloe Donnell             =  -2.43      174  |   -0.96 2387 |   -1.47 2804 |  -30.13 2985 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Oliwia Pelka              =  -2.43      202  |   -0.65 2129 |   -1.78 2916 |  -20.43 2728 |  Eastern Mich.
2772  Aretha Linger             =  -2.43      226  |   -0.95 2382 |   -1.48 2809 |  -20.08 2717 |  Presbyterian
2773  Evelyn Tounkara           =  -2.43      275  |   -1.35 2652 |   -1.09 2591 |  -15.09 2496 |  Saint Mary's (CA)
2774  Sydney Piekny             =  -2.44      199  |   -0.90 2337 |   -1.54 2837 |  -18.67 2646 |  North Dakota
2775  Peyton Wohlford           =  -2.44      120  |   -1.62 2820 |   -0.82 2383 |  -20.99 2746 |  Wyoming
2776  Simran Williams           =  -2.44      106  |   -1.80 2887 |   -0.64 2228 |  -38.44 3061 |  Morgan St.
2777  Natalia Williams          =  -2.45      137  |   -0.19 1677 |   -2.25 3019 |  -12.28 2352 |  Indiana St.
2778  Kaylee Ward               =  -2.45      155  |   -0.61 2102 |   -1.84 2929 |  -26.52 2917 |  Oral Roberts
2779  Carlota Rey Martinez      =  -2.45      103  |   -1.94 2932 |   -0.51 2100 |  -14.45 2460 |  Bradley
2780  Lily Deng Lual            =  -2.46      104  |   -1.95 2940 |   -0.50 2084 |  -36.63 3054 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Kiara Williams            =  -2.46      191  |   -1.61 2819 |   -0.84 2398 |  -15.46 2511 |  La Salle
2782  Deniya Thornton           =  -2.46      174  |   -1.90 2923 |   -0.56 2149 |  -34.82 3040 |  Southern U.
2783  Savannah Davis            =  -2.46      304  |   +0.18 1348 |   -2.65 3067 |  -10.50 2248 |  Tennessee Tech
2784  Tre'Miyah Berry           =  -2.47      139  |   -1.75 2875 |   -0.72 2296 |  -21.18 2753 |  UNC Asheville
2785  Carla Subirats            =  -2.48      201  |   -1.78 2881 |   -0.70 2280 |   -8.60 2122 |  UMass Lowell
2786  Olivia Borsutzki          =  -2.48      240  |   -2.12 2986 |   -0.35 1945 |  -22.09 2776 |  Merrimack
2787  Layke Fields              =  -2.48      116  |   -2.61 3062 |   +0.13 1419 |  -16.06 2533 |  Mercyhurst
2788  Gracie Kelsey             =  -2.48      204  |   -0.07 1574 |   -2.41 3043 |  -12.97 2387 |  New Mexico
2789  Tahjae Hawes              =  -2.49      141  |   -0.89 2333 |   -1.59 2858 |  -13.26 2404 |  Bethune-Cookman
2790  Taylor Swanson            =  -2.49      173  |   -1.80 2889 |   -0.69 2270 |  -19.72 2698 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kaelyn Flowers            =  -2.49      217  |   -0.56 2057 |   -1.93 2950 |  -14.89 2485 |  Kennesaw St.
2792  Madison Butcher           =  -2.50      116  |   -1.53 2766 |   -0.97 2507 |  -29.85 2978 |  Cal Poly
2793  Isys Dunphy               =  -2.51      114  |   -1.44 2720 |   -1.06 2577 |  -22.98 2804 |  Central Conn. St.
2794  Alexis Swillis            =  -2.51      230  |   -1.38 2675 |   -1.13 2619 |  -16.18 2541 |  Nevada
2795  Kailee Bransford          =  -2.51      169  |   -1.60 2816 |   -0.91 2455 |  -19.35 2681 |  Akron
2796  Amber Howard              =  -2.52      165  |   -1.00 2422 |   -1.51 2820 |  -25.33 2888 |  Coppin St.
2797  Adlee Blacklock           =  -2.52      288  |   -0.76 2232 |   -1.76 2910 |  -14.48 2463 |  San Jose St.
2798  Addison Melton            =  -2.53      251  |   +0.35 1199 |   -2.88 3082 |  -17.37 2586 |  Tennessee St.
2799  Ana Milanovic             =  -2.53      103  |   -1.72 2857 |   -0.81 2377 |  -13.80 2424 |  LMU (CA)
2800  Jailyn Williams           =  -2.53      230  |   -1.74 2869 |   -0.79 2355 |   -5.82 1921 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Anja Bukvic               =  -2.53      135  |   -1.04 2441 |   -1.50 2814 |  -11.20 2286 |  Northeastern
2802  Raegan Starks             =  -2.53      205  |   -0.55 2039 |   -1.99 2964 |  -18.01 2622 |  Tennessee St.
2803  Tove Caesar               =  -2.55      229  |   -0.93 2363 |   -1.62 2871 |  -23.97 2836 |  Houston Christian
2804  Tyra Taylor               =  -2.55      222  |   -1.40 2687 |   -1.15 2632 |  -23.37 2814 |  Ark.-Pine Bluff
2805  Armanda Sindalawa         =  -2.55      204  |   -1.50 2750 |   -1.05 2571 |   -7.58 2044 |  UTEP
2806  Iriona Gravley            =  -2.56      142  |   -1.11 2490 |   -1.45 2794 |  -27.54 2941 |  FDU
2807  Allia von Schlegell       =  -2.56      289  |   -0.98 2403 |   -1.58 2853 |  -11.85 2327 |  Valparaiso
2808  Ebony Taylor-Smith        =  -2.56      179  |   -0.49 1978 |   -2.08 2991 |  -24.11 2841 |  Long Beach St.
2809  Myla Benton               =  -2.56      124  |   -0.96 2389 |   -1.60 2863 |  -10.54 2251 |  Temple
2810  Teagan Colvin             =  -2.57      318  |   -1.32 2638 |   -1.24 2686 |  -18.11 2627 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Olivia Smith              =  -2.57      295  |   -0.56 2055 |   -2.01 2970 |  -18.22 2630 |  UT Martin
2812  Eryn McKinzie             =  -2.58      179  |   -0.84 2298 |   -1.74 2903 |  -30.10 2983 |  Southeastern La.
2813  Dejah Morris              =  -2.58      133  |   -1.66 2840 |   -0.92 2466 |  -39.15 3068 |  Texas Southern
2814  Laura Martinez            =  -2.60      196  |   -0.26 1744 |   -2.34 3034 |  -22.09 2777 |  McNeese
2815  Peyton Olufson            =  -2.60      116  |   -0.68 2166 |   -1.92 2948 |  -10.36 2236 |  Saint Louis
2816  Teniesha Clarke           =  -2.62      181  |   -1.05 2448 |   -1.57 2848 |  -19.04 2670 |  Akron
2817  Selenay Tanik             =  -2.62      298  |   -0.58 2073 |   -2.04 2983 |  -21.12 2751 |  Charleston So.
2818  JADORE.HAYES.HAYES        =  -2.62      163  |   -1.09 2480 |   -1.53 2828 |  -13.92 2428 |  South Carolina St.
2819  Kendal Moxey              =  -2.62      214  |   -0.77 2239 |   -1.85 2931 |  -19.44 2686 |  Le Moyne
2820  CC Quigley                =  -2.63       99  |   -2.18 3004 |   -0.45 2041 |  -26.05 2910 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Hailey Buckman            =  -2.63      295  |   -1.14 2518 |   -1.49 2811 |  -21.23 2756 |  Southeast Mo. St.
2822  Ella Meabon               =  -2.63      253  |   -1.82 2894 |   -0.81 2380 |  -11.43 2300 |  Colgate
2823  Iva Medugorac             =  -2.63      302  |   -1.63 2827 |   -0.99 2531 |  -21.30 2758 |  Charleston So.
2824  Lakresha Edwards          =  -2.63      330  |   -1.72 2856 |   -0.92 2460 |   -5.26 1874 |  Fordham
2825  Safiyah Sugapong          =  -2.63       96  |   -1.84 2904 |   -0.80 2362 |  -28.84 2963 |  Denver
2826  Praise Matthews           =  -2.64      120  |   -2.27 3024 |   -0.37 1963 |  -25.56 2894 |  Le Moyne
2827  Remy Hearn                =  -2.64      193  |   -1.49 2747 |   -1.15 2631 |  -27.49 2939 |  Houston Christian
2828  Johari Hall               =  -2.65      127  |   -0.96 2391 |   -1.68 2889 |  -20.64 2734 |  Lafayette
2829  Chloe Gannon              =  -2.65      163  |   -1.00 2415 |   -1.65 2880 |  -23.74 2822 |  Southern Ind.
2830  Lauren Walker             =  -2.66      106  |   -1.52 2763 |   -1.14 2629 |  -25.09 2879 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Mireia Jurado             =  -2.66      207  |   -1.00 2423 |   -1.66 2884 |  -15.01 2493 |  Loyola Chicago
2832  Nevaeh Dickman            =  -2.66      345  |   -0.96 2388 |   -1.70 2893 |  -20.06 2716 |  Eastern Ill.
2833  Kayla Martin              =  -2.67      205  |   -2.15 2996 |   -0.51 2101 |  -20.37 2724 |  Gardner-Webb
2834  Amira Ofunniyin           =  -2.67      154  |   -2.16 3001 |   -0.50 2087 |  -21.35 2759 |  Gardner-Webb
2835  Avery Blue                =  -2.67      105  |   -1.85 2909 |   -0.82 2384 |  -35.80 3050 |  Wagner
2836  Tocarra Johnson           =  -2.68       96  |   -1.76 2879 |   -0.91 2457 |  -18.50 2642 |  Winthrop
2837  Diamond Fields            =  -2.68      145  |   -1.49 2746 |   -1.19 2653 |  -10.79 2263 |  St. Bonaventure
2838  Aloni Oliver              =  -2.69      126  |   -0.58 2074 |   -2.11 2995 |  -25.15 2883 |  CSU Bakersfield
2839  Mya Mayberry              =  -2.69      110  |   -1.25 2592 |   -1.44 2785 |  -19.45 2687 |  North Florida
2840  Sophia Georgiades         =  -2.70      247  |   -1.28 2610 |   -1.42 2779 |  -12.67 2374 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Keanna Coburn             =  -2.70      137  |   -1.60 2814 |   -1.11 2610 |  -29.53 2973 |  Mississippi Val.
2842  Candela Garcia-Escribano  =  -2.72      265  |   -2.80 3070 |   +0.08 1471 |  -19.49 2688 |  Stetson
2843  Summer Davis              =  -2.73      259  |   -1.91 2925 |   -0.82 2387 |  -24.97 2870 |  Central Mich.
2844  Demya Porter              =  -2.73      152  |   -1.48 2743 |   -1.25 2690 |  -32.70 3018 |  Southern U.
2845  Karen Nimo                =  -2.73      241  |   -1.36 2662 |   -1.37 2758 |  -25.05 2876 |  Coppin St.
2846  Konstantina Mantziori     =  -2.74      189  |   -1.43 2704 |   -1.32 2726 |  -18.51 2643 |  Lindenwood
2847  Tyler Jones               =  -2.75      172  |   -1.32 2634 |   -1.43 2780 |  -25.36 2891 |  UT Martin
2848  Aaliyah Youngblood        =  -2.76      277  |   -0.32 1811 |   -2.43 3047 |   -3.14 1717 |  Indiana St.
2849  Hannah Fields             =  -2.76      241  |   -2.04 2963 |   -0.72 2299 |  -25.03 2875 |  Houston Christian
2850  Aaliyah Smith             =  -2.77      219  |   -0.70 2178 |   -2.07 2988 |  -24.35 2848 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Rylan Buschell            =  -2.77      196  |   -2.46 3042 |   -0.31 1898 |  -29.32 2970 |  Central Mich.
2852  Dallas Pierce             =  -2.77       98  |   -1.55 2782 |   -1.22 2675 |  -30.86 2992 |  Delaware St.
2853  Chloe Sisco               =  -2.78      165  |   -1.84 2905 |   -0.93 2473 |  -27.61 2945 |  Chicago St.
2854  Hana Abdel Aal            =  -2.78      148  |   -1.36 2663 |   -1.42 2778 |  -33.88 3026 |  Bellarmine
2855  Kyla Cantey               =  -2.78       81  |   -1.43 2708 |   -1.35 2743 |  -27.68 2946 |  UNC Greensboro
2856  Kristen Kelly             =  -2.79      284  |   -2.00 2951 |   -0.79 2359 |  -20.84 2740 |  Merrimack
2857  Kaylynn Janes             =  -2.80      134  |   -2.58 3059 |   -0.22 1798 |  -24.15 2843 |  UNI
2858  Avary Brewer              =  -2.81       92  |   -1.86 2910 |   -0.95 2485 |  -31.02 2994 |  Samford
2859  Jada Bates                =  -2.83      212  |   -1.37 2668 |   -1.46 2800 |  -18.91 2665 |  N.C. A&T
2860  ADENA.WEBSTER             =  -2.83      307  |   -1.59 2811 |   -1.24 2685 |  -11.50 2307 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Eli Clark                 =  -2.83      259  |   -1.11 2491 |   -1.73 2899 |  -17.98 2620 |  Le Moyne
2862  Anaja Hall                =  -2.84      105  |   -1.99 2947 |   -0.86 2410 |  -47.92 3096 |  Southern U.
2863  Kambili Nelson            =  -2.84      115  |   -1.57 2796 |   -1.27 2702 |  -29.95 2980 |  Mississippi Val.
2864  Janessa Williams          =  -2.84      287  |   -1.52 2765 |   -1.32 2728 |  -16.32 2549 |  LIU
2865  Noemi Arvai               =  -2.85      234  |   -1.35 2655 |   -1.50 2816 |  -23.74 2823 |  Long Beach St.
2866  Nseije Ortiz              =  -2.85      201  |   -1.66 2839 |   -1.19 2651 |  -18.91 2666 |  CSU Bakersfield
2867  Katarina Veljovic         =  -2.86      215  |   -1.53 2770 |   -1.33 2732 |  -27.44 2937 |  Niagara
2868  Sydney Postell            =  -2.87       93  |   -1.23 2574 |   -1.64 2876 |  -34.15 3031 |  Le Moyne
2869  Yasmyn Palmer             =  -2.88      221  |   -1.36 2659 |   -1.52 2826 |  -24.45 2851 |  Ark.-Pine Bluff
2870  Mikayla Taborn            =  -2.88      130  |   -1.89 2916 |   -0.99 2526 |  -22.89 2802 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  LeAire Nicks              =  -2.89      125  |   -2.16 2998 |   -0.73 2304 |  -25.71 2896 |  Norfolk St.
2872  Jasmine Felton            =  -2.90      334  |   -0.78 2253 |   -2.12 2996 |  -15.17 2497 |  Campbell
2873  Dasia Hyams               =  -2.90      283  |   -1.13 2513 |   -1.77 2913 |  -23.52 2817 |  Houston Christian
2874  Emerson Thompson          =  -2.90      215  |   -1.04 2442 |   -1.87 2939 |  -18.68 2647 |  Campbell
2875  Maria Kealy               =  -2.91      170  |   -0.61 2104 |   -2.30 3028 |  -16.48 2555 |  Quinnipiac
2876  Caroline Eaglin           =  -2.92      158  |   -1.88 2915 |   -1.04 2563 |  -26.46 2915 |  Northern Ky.
2877  Princess Anderson         =  -2.92      291  |   -1.87 2914 |   -1.05 2570 |  -22.15 2778 |  Grambling
2878  Jayleen Jones             =  -2.94      177  |   -0.79 2261 |   -2.15 3003 |  -27.13 2929 |  Coppin St.
2879  Kiyla Fowler              =  -2.94      171  |   -1.49 2748 |   -1.45 2789 |  -26.98 2928 |  Mount St. Mary's
2880  Briana Young              =  -2.94      157  |   -1.74 2867 |   -1.20 2662 |  -16.12 2538 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Lea Nadolny               =  -2.96      227  |   -2.66 3063 |   -0.30 1890 |  -16.19 2542 |  ULM
2882  Paris Locke               =  -2.96      200  |   -1.58 2800 |   -1.39 2766 |  -20.17 2719 |  N.C. A&T
2883  Janiya Murphy             =  -2.97      132  |   -1.93 2930 |   -1.04 2560 |  -33.83 3024 |  Prairie View
2884  Grace Okih                =  -2.97      122  |   -0.98 2405 |   -1.99 2965 |  -29.13 2966 |  Wright St.
2885  Payton Miller             =  -2.97      235  |   -1.63 2826 |   -1.34 2734 |  -25.78 2898 |  Northwestern St.
2886  Favour Anyaele            =  -2.97      182  |   -2.53 3052 |   -0.44 2038 |  -23.13 2807 |  Stetson
2887  Tacko Sy                  =  -2.98       95  |   -1.46 2731 |   -1.52 2825 |  -44.61 3090 |  Bellarmine
2888  Solene Jackson            =  -2.98      119  |   -2.35 3034 |   -0.64 2224 |  -22.21 2783 |  Jacksonville St.
2889  Elena Bertrand            =  -2.99      153  |   -2.13 2987 |   -0.86 2413 |  -21.25 2757 |  Lipscomb
2890  Kalise Hill               =  -2.99      255  |   -0.50 1997 |   -2.49 3053 |  -23.59 2819 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Nikki Stanic              =  -2.99      162  |   -1.47 2734 |   -1.53 2827 |  -25.17 2884 |  Houston Christian
2892  Annika Corcoran           =  -3.00      151  |   -1.96 2941 |   -1.04 2558 |  -12.16 2345 |  Cleveland St.
2893  Lauren Nelson             =  -3.00      125  |   -1.33 2640 |   -1.67 2888 |  -35.45 3044 |  Alcorn
2894  Camryn Golston            =  -3.01      231  |   +0.07 1431 |   -3.08 3091 |  -16.65 2564 |  South Alabama
2895  Karrell Greene            =  -3.03       81  |   -1.40 2690 |   -1.62 2872 |  -35.73 3048 |  Alabama St.
2896  Kayten Donley             =  -3.03      347  |   -1.00 2419 |   -2.03 2978 |  -21.21 2755 |  Oral Roberts
2897  Somah Kamara              =  -3.04      306  |   -0.76 2234 |   -2.28 3022 |  -19.23 2677 |  Tennessee St.
2898  Stella Allison            =  -3.04      222  |   -2.20 3010 |   -0.84 2394 |  -28.54 2959 |  Northwestern St.
2899  Erin Maguire              =  -3.05      149  |   -1.52 2759 |   -1.54 2838 |  -25.84 2901 |  UTRGV
2900  Ella Pelletier            =  -3.06      268  |   -0.87 2317 |   -2.19 3010 |  -21.05 2750 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Corynne Hauser            =  -3.06      156  |   -0.88 2324 |   -2.18 3008 |  -18.68 2648 |  Kent St.
2902  Phoena Dadson             =  -3.07      111  |   -1.80 2891 |   -1.27 2698 |  -35.72 3047 |  Stonehill
2903  Daniella Matus            =  -3.07      130  |   -1.11 2497 |   -1.96 2955 |  -20.53 2731 |  Delaware
2904  Talia Zurinskas           =  -3.08       93  |   -1.38 2679 |   -1.70 2892 |  -26.61 2922 |  Lafayette
2905  Ebere Egbirika            =  -3.08      138  |   -1.43 2713 |   -1.65 2878 |  -31.05 2995 |  Saint Peter's
2906  Kati Ollilainen           =  -3.09      275  |   -2.25 3014 |   -0.85 2405 |  -16.39 2551 |  Wyoming
2907  Alecia Doyle              =  -3.09      216  |   -1.89 2917 |   -1.21 2663 |  -11.88 2328 |  NIU
2908  Nahia Esnaola             =  -3.10      132  |   -1.58 2802 |   -1.52 2823 |  -34.20 3032 |  Wagner
2909  Leah Bullard              =  -3.10      127  |   -2.11 2979 |   -0.99 2530 |  -30.88 2993 |  Northern Ariz.
2910  Hedda Hakanson            =  -3.11      121  |   -2.12 2982 |   -0.99 2523 |  -14.66 2471 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Lenora Nkangwen           =  -3.11      138  |   -1.56 2792 |   -1.55 2842 |  -34.76 3039 |  Mount St. Mary's
2912  Jade Campbell             =  -3.12      130  |   -1.66 2837 |   -1.46 2798 |  -36.67 3055 |  Niagara
2913  Valentina Vrcan           =  -3.12      245  |   -1.26 2603 |   -1.86 2933 |  -14.69 2472 |  Central Conn. St.
2914  Megan Sias                =  -3.12      185  |   -0.61 2099 |   -2.52 3054 |  -27.29 2933 |  Stonehill
2915  Blessing Teamer           =  -3.13      116  |   -1.90 2921 |   -1.24 2682 |  -27.26 2932 |  Little Rock
2916  Nicole Willardson         =  -3.15      179  |   -1.58 2805 |   -1.56 2845 |   -9.25 2174 |  Weber St.
2917  Sydney Huskey             =  -3.16       83  |   -1.43 2706 |   -1.73 2901 |  -41.36 3079 |  LIU
2918  Jailynn Clayton           =  -3.16      264  |   -2.28 3026 |   -0.88 2436 |  -23.22 2810 |  UMES
2919  Sara Basaran              =  -3.17      232  |   -1.18 2545 |   -1.98 2961 |  -26.58 2918 |  Northern Ky.
2920  Asha Walker               =  -3.17      101  |   -2.12 2984 |   -1.05 2564 |  -30.86 2991 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Ruzgar Christina Boyle    =  -3.17      112  |   -1.91 2927 |   -1.26 2696 |  -20.93 2744 |  Manhattan
2922  Amaya Shaw                =  -3.18      192  |   -1.94 2931 |   -1.24 2681 |  -22.59 2791 |  UNC Asheville
2923  Avery Kelley              =  -3.18      286  |   -1.21 2554 |   -1.97 2956 |  -21.00 2748 |  Evansville
2924  Jamie Kent                =  -3.18      283  |   -1.05 2454 |   -2.13 2998 |  -21.56 2764 |  Merrimack
2925  Jade Hamilton-Gill        =  -3.18      143  |   -1.47 2735 |   -1.71 2894 |  -34.86 3041 |  Chicago St.
2926  Maddy Tauro               =  -3.18       85  |   -2.08 2973 |   -1.10 2599 |  -45.56 3092 |  Cal Poly
2927  Jamaria Freeman           =  -3.19      262  |   -2.27 3021 |   -0.92 2464 |  -18.70 2650 |  UNC Asheville
2928  Raven LeXander            =  -3.19      149  |   -2.48 3046 |   -0.71 2288 |  -24.55 2853 |  Stetson
2929  Reese Roggenburk          =  -3.19      202  |   -2.03 2959 |   -1.16 2636 |  -24.75 2862 |  Stonehill
2930  Kenadi Banks              =  -3.19      137  |   -1.22 2565 |   -1.97 2959 |  -42.06 3084 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Taylor Donaldson          =  -3.19      212  |   -1.42 2697 |   -1.77 2914 |  -19.80 2703 |  Wyoming
2932  Aliza Murray              =  -3.20      152  |   -2.58 3060 |   -0.62 2204 |  -29.95 2979 |  UMES
2933  Lihi Azouri               =  -3.21      169  |   -1.00 2413 |   -2.21 3014 |  -20.71 2735 |  Saint Mary's (CA)
2934  Amy Pateman               =  -3.21       98  |   -1.60 2815 |   -1.61 2867 |  -30.49 2989 |  UC Riverside
2935  Olivia Hilliard           =  -3.21      153  |   -1.17 2538 |   -2.04 2982 |  -16.64 2563 |  East Carolina
2936  Sophia Zufelt             =  -3.22      200  |   -1.31 2630 |   -1.91 2946 |  -20.56 2732 |  Utah Tech
2937  Asia Wilson               =  -3.22      283  |   -1.57 2799 |   -1.65 2877 |  -12.37 2358 |  Buffalo
2938  Morgan Boyd               =  -3.22      140  |   -0.85 2309 |   -2.37 3038 |  -27.58 2943 |  McNeese
2939  Grace Lanier              =  -3.22      296  |   -0.93 2370 |   -2.29 3024 |  -22.17 2781 |  Georgia St.
2940  Lucia Chico Fernandez     =  -3.23       91  |   -1.28 2609 |   -1.95 2954 |  -41.65 3081 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Lamaria Estridge          =  -3.23      193  |   -0.64 2124 |   -2.59 3062 |  -24.09 2840 |  Saint Peter's
2942  Natalie Huff              =  -3.23      217  |   -0.51 2008 |   -2.72 3075 |  -27.48 2938 |  Southeastern La.
2943  Cristen Carter            =  -3.24      191  |   -2.57 3058 |   -0.66 2248 |  -24.98 2872 |  Penn St.
2944  Laia Monclova             =  -3.25      281  |   -1.31 2627 |   -1.94 2952 |  -22.69 2794 |  Denver
2945  Lena Most                 =  -3.26       87  |   -0.78 2248 |   -2.48 3052 |  -38.48 3062 |  Cal Poly
2946  Bailey Burns              =  -3.26      174  |   -2.69 3065 |   -0.57 2155 |  -41.22 3075 |  Texas Southern
2947  Sophia Priestley          =  -3.26      155  |   -2.09 2976 |   -1.17 2641 |  -31.90 3007 |  Wagner
2948  Avari Berry               =  -3.27      317  |   -1.43 2712 |   -1.83 2927 |  -17.26 2585 |  McNeese
2949  Jada Landers              =  -3.27      179  |   -2.50 3050 |   -0.76 2337 |  -35.55 3045 |  Texas Southern
2950  CHASE.THOMAS              =  -3.28      313  |   -2.15 2994 |   -1.13 2621 |  -10.35 2235 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Laila Hankerson           =  -3.28      190  |   -1.89 2919 |   -1.39 2765 |  -16.92 2573 |  Colgate
2952  Gabrielle Edo             =  -3.29      190  |   -1.81 2892 |   -1.48 2807 |  -34.22 3034 |  LSU New Orleans
2953  Marley Jeffers            =  -3.30      216  |   -2.88 3072 |   -0.42 2019 |  -28.71 2961 |  UMES
2954  Mariam Alowonle           =  -3.31      123  |   -2.17 3002 |   -1.14 2627 |  -38.19 3060 |  Grambling
2955  Marianah Achol            =  -3.31      210  |   -2.12 2985 |   -1.19 2650 |  -39.40 3069 |  Texas Southern
2956  Katie Leonard             =  -3.33      223  |   -1.58 2807 |   -1.75 2908 |  -14.22 2442 |  Cornell
2957  Janae Tyler               =  -3.33      105  |   -1.95 2934 |   -1.39 2764 |  -35.97 3052 |  Kent St.
2958  Telynn Lee-Rose           =  -3.33      259  |   -1.89 2918 |   -1.44 2788 |  -26.12 2911 |  Mississippi Val.
2959  Victoria Baker            =  -3.34      267  |   -1.03 2436 |   -2.31 3030 |  -23.40 2815 |  Denver
2960  Payton Futch              =  -3.34      168  |   -2.14 2991 |   -1.19 2657 |  -21.84 2770 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Tajenae Gooden            =  -3.34      238  |   -0.40 1900 |   -2.94 3084 |  -34.57 3036 |  LSU New Orleans
2962  Mihjae Hayes              =  -3.35      316  |   -1.53 2768 |   -1.82 2923 |  -29.27 2968 |  Morgan St.
2963  Marina Artero             =  -3.35      302  |   -1.98 2946 |   -1.37 2757 |  -20.85 2741 |  Evansville
2964  Krystal Haddock           =  -3.35      227  |   -2.14 2988 |   -1.22 2673 |  -22.37 2785 |  Presbyterian
2965  Annarose Tyre             =  -3.36      290  |   -0.55 2037 |   -2.82 3079 |  -17.56 2597 |  West Florida
2966  Cadence Johnson           =  -3.37      147  |   -1.78 2884 |   -1.58 2854 |  -19.87 2710 |  UAlbany
2967  Jah'Nae Stevens           =  -3.37      107  |   -1.07 2466 |   -2.30 3026 |  -28.04 2951 |  Central Conn. St.
2968  Shaniyah McCarthy         =  -3.38      152  |   -0.86 2313 |   -2.52 3055 |  -27.71 2947 |  Florida A&M
2969  Mahogany Cottingham       =  -3.38      178  |   -3.80 3098 |   +0.42 1117 |  -27.86 2949 |  Delaware St.
2970  Jadaya Branch             =  -3.38      248  |   -0.78 2255 |   -2.60 3063 |  -29.72 2975 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Karmen McDuffie           =  -3.39       92  |   -1.55 2780 |   -1.84 2928 |  -41.59 3080 |  Mount St. Mary's
2972  Julieta Ceja              =  -3.40      318  |   -2.95 3077 |   -0.45 2043 |  -14.77 2478 |  South Alabama
2973  Neta Mayshar              =  -3.41      111  |   -1.66 2842 |   -1.74 2906 |  -18.78 2652 |  Vermont
2974  Shania Nichols            =  -3.41      182  |   -1.55 2779 |   -1.87 2938 |  -18.70 2649 |  Kennesaw St.
2975  Gaia Castelli             =  -3.41      224  |   -1.32 2636 |   -2.09 2993 |  -27.19 2930 |  Northern Ky.
2976  Yar Manyiel               =  -3.43      121  |   -2.27 3025 |   -1.16 2638 |  -31.94 3008 |  Southeast Mo. St.
2977  Lillian Merow             =  -3.45       94  |   -0.72 2207 |   -2.72 3076 |  -47.42 3095 |  Southeastern La.
2978  Breana Delaney            =  -3.45      215  |   -1.71 2854 |   -1.74 2907 |  -24.82 2867 |  Stonehill
2979  Taziya Harris             =  -3.46      140  |   -1.16 2530 |   -2.30 3027 |  -28.63 2960 |  Alabama A&M
2980  Triniti Ralston           =  -3.47      158  |   -2.01 2954 |   -1.46 2802 |  -37.14 3056 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Maya McCorkle             =  -3.48      265  |   -3.01 3079 |   -0.47 2063 |  -24.59 2854 |  Delaware St.
2982  Kailyn Berry              =  -3.50      196  |   -1.47 2737 |   -2.03 2975 |  -27.33 2935 |  Long Beach St.
2983  Asia Keels                =  -3.51      172  |   -2.26 3019 |   -1.25 2691 |  -23.95 2835 |  Norfolk St.
2984  Vanessa Wimberly          =  -3.53      222  |   -1.75 2877 |   -1.78 2915 |  -22.41 2787 |  Alabama A&M
2985  Delaney Cooper            =  -3.53      149  |   -2.00 2952 |   -1.53 2835 |  -32.11 3011 |  Coppin St.
2986  Makayla Legette           =  -3.55      249  |   -1.97 2944 |   -1.58 2851 |  -21.16 2752 |  Gardner-Webb
2987  Danaeja Romero- Ah Sam    =  -3.55      258  |   -1.83 2903 |   -1.71 2895 |  -26.92 2926 |  Georgia St.
2988  Zoe Newland               =  -3.55      262  |   -1.48 2744 |   -2.07 2990 |  -23.87 2834 |  Southeast Mo. St.
2989  Sidney Skrobot            =  -3.56      124  |   -3.16 3084 |   -0.40 1988 |  -27.56 2942 |  Western Ill.
2990  Dessirae Ulmer            =  -3.57       97  |   -1.56 2788 |   -2.01 2969 |  -41.71 3082 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Talia Harris              =  -3.57      211  |   -2.05 2964 |   -1.53 2830 |  -23.75 2827 |  Kent St.
2992  Jordan Brooks             =  -3.59      158  |   -1.97 2945 |   -1.62 2870 |  -26.01 2909 |  Gardner-Webb
2993  Joy Osigwe                =  -3.59      126  |   -1.22 2572 |   -2.37 3037 |  -25.11 2880 |  Fordham
2994  Kara Bartels              =  -3.61      188  |   -2.86 3071 |   -0.75 2328 |  -31.68 3002 |  Central Mich.
2995  Erin Henry                =  -3.61      231  |   -2.25 3018 |   -1.35 2746 |  -18.48 2640 |  ULM
2996  Sophie Locatelli          =  -3.61      287  |   -3.06 3081 |   -0.55 2142 |  -19.70 2696 |  Stetson
2997  Nicora Patrick            =  -3.61      135  |   -1.95 2935 |   -1.67 2885 |  -23.16 2809 |  Central Conn. St.
2998  Kennedy Coles             =  -3.62      188  |   -1.89 2920 |   -1.72 2897 |  -28.47 2956 |  Niagara
2999  Kate Allard               =  -3.63      280  |   -0.66 2145 |   -2.97 3089 |  -13.59 2419 |  Boston U.
3000  Aaliyah Baldwin           =  -3.63      253  |   -2.04 2960 |   -1.59 2859 |  -24.66 2857 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Taryn Thompson            =  -3.66      143  |   -2.35 3035 |   -1.31 2722 |  -27.51 2940 |  Gardner-Webb
3002  Alana Shields             =  -3.67      119  |   -0.98 2401 |   -2.69 3072 |  -41.84 3083 |  Prairie View
3003  Gianna Ericksen           =  -3.67      203  |   -2.27 3022 |   -1.40 2770 |  -35.57 3046 |  LSU New Orleans
3004  Keelie Kronberger         =  -3.70      231  |   -1.43 2705 |   -2.27 3020 |  -24.97 2871 |  Oral Roberts
3005  DeAvion Wilson            =  -3.70      284  |   -1.18 2541 |   -2.52 3056 |  -34.47 3035 |  Texas Southern
3006  Leigha Acoff              =  -3.70      144  |   -1.73 2860 |   -1.97 2960 |  -39.00 3065 |  Bellarmine
3007  Jordan Jackson            =  -3.70      275  |   -1.04 2444 |   -2.66 3068 |  -25.06 2878 |  Houston Christian
3008  Janna Dauer               =  -3.71       91  |   -2.06 2968 |   -1.65 2881 |  -44.53 3089 |  Wagner
3009  Rosie Akot                =  -3.72      127  |   -2.67 3064 |   -1.05 2565 |  -35.83 3051 |  Long Beach St.
3010  Michaela Bogans           =  -3.72      245  |   -3.26 3088 |   -0.47 2059 |  -37.92 3058 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Gabby Sweeney             =  -3.76      174  |   -2.79 3069 |   -0.97 2511 |  -15.58 2515 |  Rider
3012  Indiya Bowen              =  -3.78      281  |   -1.65 2829 |   -2.13 3000 |  -24.73 2861 |  Ark.-Pine Bluff
3013  Molly Masingale           =  -3.80      287  |   -2.18 3006 |   -1.62 2869 |  -14.11 2437 |  Wofford
3014  Agatha Agba               =  -3.80      155  |   -1.83 2900 |   -1.97 2958 |  -34.72 3038 |  Wagner
3015  Jayden Scott              =  -3.81      314  |   -1.24 2588 |   -2.57 3061 |  -21.03 2749 |  Evansville
3016  Maja Dilen                =  -3.81      171  |   -1.75 2873 |   -2.07 2989 |  -26.14 2913 |  Wright St.
3017  Laura Ring                =  -3.82      197  |   -1.29 2618 |   -2.53 3058 |  -16.07 2535 |  Manhattan
3018  Mackenzie Joseph          =  -3.83      116  |   -2.57 3056 |   -1.26 2697 |  -43.00 3087 |  LSU New Orleans
3019  Layla Mapp                =  -3.89       86  |   -1.87 2911 |   -2.02 2974 |  -46.05 3094 |  Wagner
3020  Niah Rhodes               =  -3.91      243  |   -0.35 1841 |   -3.55 3099 |  -22.05 2775 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Mia Smith                 =  -3.91      136  |   -1.53 2769 |   -2.38 3040 |  -32.32 3015 |  Lipscomb
3022  Clara Glad                =  -3.92      323  |   -2.18 3005 |   -1.74 2904 |  -23.58 2818 |  Eastern Ill.
3023  Nina Višnjevac            =  -3.94      170  |   -0.73 2211 |   -3.21 3097 |  -20.23 2722 |  American
3024  Jazlyn Johnson            =  -3.94       84  |   -1.74 2865 |   -2.21 3013 |  -50.08 3099 |  Alcorn
3025  Sophia Ross               =  -3.94      107  |   -2.45 3040 |   -1.49 2810 |  -32.24 3012 |  UNC Asheville
3026  Abigail Shoff             =  -3.95      255  |   -2.17 3003 |   -1.78 2917 |  -19.70 2697 |  Saint Mary's (CA)
3027  Zaria Hurston             =  -3.96      193  |   -2.42 3038 |   -1.53 2833 |  -40.30 3070 |  Southern U.
3028  Kayla Lindsey             =  -3.97      214  |   -2.76 3068 |   -1.21 2669 |  -20.18 2720 |  ULM
3029  Madison Holden            =  -3.98      286  |   -1.16 2533 |   -2.82 3078 |  -22.17 2780 |  Grambling
3030  Chrishunti Walker         =  -4.00       88  |   -2.10 2977 |   -1.91 2945 |  -49.23 3097 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Izabella Asp              =  -4.02      147  |   -1.39 2683 |   -2.63 3064 |  -17.51 2593 |  UMass Lowell
3032  Nihoa Dunn                =  -4.02      268  |   -1.06 2459 |   -2.96 3086 |  -21.95 2773 |  Portland St.
3033  Rylee Sagester            =  -4.02      251  |   -0.88 2325 |   -3.14 3096 |  -22.16 2779 |  Wright St.
3034  Zainab Olalekan           =  -4.04      143  |   -1.55 2786 |   -2.48 3051 |  -19.43 2685 |  UTEP
3035  Ahmani Klabunde           =  -4.06      199  |   -1.34 2650 |   -2.71 3074 |  -21.76 2769 |  Queens (NC)
3036  Natalie Barnes            =  -4.08      197  |   -1.95 2936 |   -2.13 2999 |  -24.12 2842 |  Samford
3037  Sarah Hurley              =  -4.09      188  |   -1.13 2514 |   -2.96 3088 |  -15.30 2506 |  Cleveland St.
3038  Aunyai' Deere             =  -4.10      248  |   -2.02 2956 |   -2.09 2992 |  -27.34 2936 |  Chicago St.
3039  LaNicia Parker            =  -4.11      266  |   -2.07 2969 |   -2.04 2980 |  -21.57 2765 |  UNC Asheville
3040  Janai Jordan              =  -4.11      217  |   -2.25 3017 |   -1.86 2936 |  -22.49 2790 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jailenn Green             =  -4.13      209  |   -1.65 2832 |   -2.48 3050 |  -31.87 3006 |  Central Mich.
3042  Amanda Baumgarte          =  -4.13      269  |   -2.27 3023 |   -1.86 2937 |  -13.91 2427 |  Manhattan
3043  Chloe Crawford            =  -4.14      164  |   -1.97 2943 |   -2.17 3006 |  -41.27 3076 |  N.C. Central
3044  Dzenifera Rieksta         =  -4.19      196  |   -2.08 2971 |   -2.12 2997 |  -31.72 3004 |  Northern Ky.
3045  Zara Sestan               =  -4.20      342  |   -3.39 3093 |   -0.81 2378 |  -25.33 2889 |  Charleston So.
3046  Genesis Schneeberg        =  -4.21      214  |   -2.04 2961 |   -2.18 3007 |  -23.14 2808 |  Campbell
3047  Jacque Giron              =  -4.23      118  |   -2.57 3057 |   -1.66 2883 |  -45.38 3091 |  Prairie View
3048  Dacarra Ward              =  -4.24      243  |   -1.83 2899 |   -2.42 3045 |  -26.68 2925 |  Southeast Mo. St.
3049  Noelle Hubert             =  -4.25      253  |   -2.24 3013 |   -2.02 2972 |  -28.26 2954 |  Northern Ky.
3050  Skye Pepp                 =  -4.26      288  |   -2.90 3074 |   -1.36 2749 |  -25.84 2902 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Sierra Chambers           =  -4.29      257  |   -2.10 2978 |   -2.19 3009 |  -17.94 2617 |  Nevada
3052  Coumba Keita              =  -4.29      144  |   -3.21 3086 |   -1.08 2589 |  -42.07 3085 |  Bellarmine
3053  Ja'la Douglas             =  -4.30      231  |   -1.82 2897 |   -2.48 3049 |  -30.34 2987 |  Mississippi Val.
3054  Alisha Nunley             =  -4.33      186  |   -3.26 3089 |   -1.07 2581 |  -41.32 3078 |  Southern U.
3055  Keona McGee               =  -4.36      280  |   -1.58 2801 |   -2.79 3077 |  -28.52 2958 |  Chicago St.
3056  Bray'ana Miles            =  -4.37      336  |   -2.40 3036 |   -1.97 2957 |  -26.61 2921 |  Coppin St.
3057  Joi Williams              =  -4.39      255  |   -3.31 3092 |   -1.08 2586 |  -25.29 2887 |  Merrimack
3058  Alivia Landy              =  -4.45      189  |   -3.98 3100 |   -0.47 2058 |  -33.30 3019 |  Wagner
3059  Alana Powell              =  -4.46      255  |   -2.25 3016 |   -2.20 3012 |  -29.48 2972 |  Mount St. Mary's
3060  Jayla Cornelius           =  -4.47      235  |   -2.48 3047 |   -1.99 2963 |  -41.31 3077 |  Texas Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Sydnei Marshall           =  -4.50      271  |   -1.82 2895 |   -2.69 3071 |  -30.06 2982 |  Mississippi Val.
3062  Kaylie Carr               =  -4.51      153  |   -2.48 3045 |   -2.04 2981 |  -39.04 3066 |  Prairie View
3063  Kayce Hyman               =  -4.52      181  |   -2.59 3061 |   -1.92 2949 |  -38.91 3064 |  Bellarmine
3064  Mazzy O'Brien             =  -4.52      189  |   -3.11 3083 |   -1.41 2774 |  -31.43 2998 |  Chicago St.
3065  Destinie Gordon           =  -4.53      276  |   -1.59 2812 |   -2.95 3085 |  -32.28 3013 |  LSU New Orleans
3066  Violeta Rojas             =  -4.56      227  |   -2.89 3073 |   -1.67 2887 |  -31.55 3000 |  Niagara
3067  Kaiden Kreinhagen         =  -4.57      324  |   -2.11 2980 |   -2.46 3048 |  -22.00 2774 |  Evansville
3068  Micah Cooper              =  -4.57      211  |   -1.01 2425 |   -3.57 3100 |  -33.60 3022 |  Southeastern La.
3069  Taylor Crawford           =  -4.60      110  |   -1.74 2866 |   -2.86 3080 |  -41.19 3074 |  Mississippi Val.
3070  Shiriah Harris            =  -4.63      157  |   -2.74 3067 |   -1.90 2942 |  -30.01 2981 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Eva Andrews               =  -4.66      222  |   -2.32 3030 |   -2.34 3035 |  -31.57 3001 |  Mount St. Mary's
3072  Iva Cholakoska            =  -4.66      226  |   -2.28 3027 |   -2.38 3039 |  -32.29 3014 |  Charleston So.
3073  Jillian Dingler           =  -4.67      342  |   -3.22 3087 |   -1.45 2790 |  -16.97 2575 |  Central Conn. St.
3074  Ixana Winters             =  -4.68      319  |   -2.32 3033 |   -2.36 3036 |  -27.31 2934 |  Mississippi Val.
3075  Valentina Saric           =  -4.73      232  |   -3.50 3095 |   -1.23 2679 |  -31.51 2999 |  Mount St. Mary's
3076  Jahzara Leamon            =  -4.75      109  |   -2.23 3012 |   -2.52 3057 |  -50.49 3100 |  Morgan St.
3077  Alyssa Febres             =  -4.78      218  |   -2.15 2992 |   -2.63 3065 |  -26.96 2927 |  Presbyterian
3078  Lauren Cummings           =  -4.79      215  |   -2.14 2990 |   -2.64 3066 |  -34.01 3029 |  Charleston So.
3079  Courtney Swider           =  -4.81      176  |   -2.28 3028 |   -2.53 3059 |  -25.77 2897 |  Wofford
3080  Becca Milon               =  -4.81      201  |   -2.15 2993 |   -2.66 3069 |  -33.94 3028 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Skylah Kemp               =  -4.83      223  |   -1.77 2880 |   -3.06 3090 |  -32.08 3010 |  Delaware St.
3082  Jada Morgan               =  -4.84      116  |   -2.71 3066 |   -2.13 3002 |  -46.01 3093 |  Alcorn
3083  Sierra Patricio           =  -4.96      222  |   -2.91 3075 |   -2.05 2985 |  -30.19 2986 |  Saint Peter's
3084  Shrouq Amer               =  -4.97      332  |   -2.56 3054 |   -2.41 3044 |  -34.13 3030 |  N.C. Central
3085  Sami Mancini              =  -5.03      202  |   -2.32 3031 |   -2.71 3073 |  -33.35 3020 |  Utah St.
3086  Jalyn Moore               =  -5.03      300  |   -2.46 3041 |   -2.57 3060 |  -27.61 2944 |  Niagara
3087  Rhian Comery              =  -5.12      283  |   -1.39 2685 |   -3.73 3101 |  -33.60 3021 |  LSU New Orleans
3088  Saray White               =  -5.18      153  |   -2.09 2975 |   -3.09 3093 |  -27.95 2950 |  CSUN
3089  Sophia Edwin              =  -5.23      309  |   -2.56 3055 |   -2.67 3070 |  -31.97 3009 |  LSU New Orleans
3090  Bryana Block              =  -5.35      325  |   -3.30 3091 |   -2.05 2986 |  -28.73 2962 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Kenya Ramsey              =  -5.42      114  |   -3.10 3082 |   -2.32 3032 |  -55.77 3101 |  Morgan St.
3092  Mia Carter                =  -5.67      234  |   -3.44 3094 |   -2.23 3017 |  -32.40 3017 |  Chicago St.
3093  Sofia Ekh                 =  -5.82      359  |   -2.95 3076 |   -2.87 3081 |  -28.50 2957 |  Charleston So.
3094  Grace Strickland          =  -6.04      232  |   -3.64 3096 |   -2.40 3042 |  -43.79 3088 |  Texas Southern
3095  Jisca Bila                =  -6.04      193  |   -2.96 3078 |   -3.08 3092 |  -40.64 3072 |  Niagara
3096  Chardae Rumph             =  -6.15      152  |   -3.19 3085 |   -2.96 3087 |  -49.73 3098 |  Morgan St.
3097  Joyce Mulumba             =  -6.16      188  |   -3.02 3080 |   -3.14 3095 |  -40.49 3071 |  Mississippi Val.
3098  Victoria Morris           =  -6.18      395  |   -3.30 3090 |   -2.89 3083 |  -34.63 3037 |  N.C. Central
3099  Eboni Clay                =  -6.59      314  |   -4.53 3101 |   -2.06 2987 |  -39.10 3067 |  N.C. Central
3100  Marisa Gant               =  -7.04      251  |   -3.69 3097 |   -3.35 3098 |  -37.39 3057 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Lana Beslic               =  -7.07      208  |   -3.95 3099 |   -3.12 3094 |  -40.98 3073 |  Wagner
```
